#!/usr/bin/env python3
"""EZOXIFY toon2d — 2D characters in a 3D world. One story.json -> a finished vertical Short.

  python3 make2d.py --project P --voice          # ElevenLabs "Jon" with word timings (needs ELEVEN_API_KEY)
  python3 make2d.py --project P --stills         # spec.json + one still per shot -> P/out/contact.jpg   (~1 min)
  python3 make2d.py --project P --render         # frames + music + sfx + voice -> P/out/short.mp4        (~0.7 s/frame)

story.json is described in TOON2D_RUNBOOK.md. Nothing here prints or stores the API key.
"""
import argparse, base64, json, math, os, pathlib, re, subprocess, sys, urllib.request
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ENGINE = HERE / "engine"
VOICE_ID = "MFZUKuGQUsGJPQjTS4wC"          # "Jon" — the channel voice
LEAD = 0.15                                 # silence before the first word
SR = 44100


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        sys.exit(f"FAILED: {' '.join(map(str, cmd))}\n{(r.stderr or r.stdout)[-2500:]}")
    return r


def say_text(story):
    return " ".join(l["say"].strip() for l in story["lines"])


# ------------------------------------------------------------------ voice
def voice(P, story):
    key = os.environ.get("ELEVEN_API_KEY")
    if not key:
        sys.exit("ELEVEN_API_KEY missing")
    body = json.dumps({"text": say_text(story), "model_id": story.get("tts_model", "eleven_v4"),
                       "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.35, "use_speaker_boost": True}}).encode()
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}/with-timestamps?output_format=mp3_44100_128",
                                 data=body, headers={"xi-api-key": key, "Content-Type": "application/json"})
    try:
        d = json.load(urllib.request.urlopen(req, timeout=120))
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs HTTP {e.code}: {e.read()[:300].decode(errors='ignore')}")
    (P / "audio").mkdir(parents=True, exist_ok=True)
    (P / "audio" / "vo.mp3").write_bytes(base64.b64decode(d["audio_base64"]))
    a = d.get("alignment") or d["normalized_alignment"]
    words, cur, s0, pe = [], "", None, None
    for ch, s, e in zip(a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]):
        if ch.isspace():
            if cur: words.append([cur, s0, pe]); cur = ""
            continue
        if not cur: s0 = s
        cur += ch; pe = e
    if cur: words.append([cur, s0, pe])
    json.dump(words, open(P / "audio" / "words.json", "w"))
    print(f"voice ok: {len(words)} words, {words[-1][2]:.2f} s")


# ------------------------------------------------------------------ spec (timeline)
def norm(w):
    return re.sub(r"[^\w']", "", w.lower())


def build_spec(P, story):
    words = json.load(open(P / "audio" / "words.json"))
    per_line = [len(l["say"].split()) for l in story["lines"]]
    if sum(per_line) != len(words):
        sys.exit(f"word count mismatch: script {sum(per_line)} vs voice {len(words)} — re-run --voice")
    idx, line_words = 0, []
    for n in per_line:
        line_words.append(words[idx: idx + n]); idx += n
    starts = [0.0] + [max(0.0, lw[0][1] + LEAD - 0.12) for lw in line_words[1:]]
    end_all = words[-1][2] + LEAD + float(story.get("tail", 0.8))
    shots, caps = [], []
    for i, (l, lw) in enumerate(zip(story["lines"], line_words)):
        sh = dict(l["shot"]); sh["start"] = round(starts[i], 3)
        sh["end"] = round(starts[i + 1] if i + 1 < len(starts) else end_all, 3)
        shots.append(sh)
        hi = {norm(h) for h in l.get("hi", [])}
        chunk = []
        def flush():
            if not chunk: return
            html = " ".join(f'<span class="hi">{w}</span>' if norm(w) in hi else w for w, _, _ in chunk)
            caps.append([round(chunk[0][1] + LEAD, 3), html.replace("…", "").replace("...", "").strip()])
            chunk.clear()
        for w in lw:
            chunk.append(w)
            if len(chunk) == 3 or re.search(r"[.,!?…:;]$", w[0]):
                flush()
        flush()
    caps.append([round(words[-1][2] + LEAD + 0.25, 3), ""])
    spec = {"duration": round(end_all, 3), "shots": shots, "captions": caps}
    if story.get("location"):
        L = story["location"]; ln = L.get("line", 1) - 1
        spec["location"] = {"text": L["text"], "start": shots[ln]["start"] + 0.2, "end": shots[ln]["end"]}
    spec["hero"] = []
    for hw in story.get("hero", []):
        ln = hw.get("line", 1) - 1; st = shots[ln]["start"] + hw.get("at", 0.25)
        spec["hero"].append({"text": hw["text"], "start": round(st, 3), "end": round(min(st + hw.get("hold", 1.4), shots[ln]["end"]), 3)})
    json.dump(spec, open(P / "spec.json", "w"), indent=1)
    return spec


# ------------------------------------------------------------------ engine
def node_env(P):
    env = dict(os.environ, SPEC=str(P / "spec.json"), GL="swiftshader")
    if not (ENGINE / "node_modules" / "three").exists():
        run(["npm", "install", "--no-audit", "--no-fund", "--ignore-scripts", "--silent"], cwd=ENGINE)
    return env


def stills(P, spec, only=None):
    times = [round((s["start"] + s["end"]) / 2, 2) for s in spec["shots"]]
    if only: times = [times[i - 1] for i in only]
    out = P / "out" / "stills"; out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("*.png"): f.unlink()
    r = run(["node", str(ENGINE / "render.mjs"), "stills", ",".join(map(str, times)), str(out)], env=node_env(P))
    errs = [l for l in r.stdout.splitlines() if "pageerror" in l]
    if errs: print("\n".join(errs[:5]))
    import cv2
    ims = [cv2.resize(cv2.imread(str(out / f"t_{t:.2f}.png")), (240, 427)) for t in times]
    for k, im in enumerate(ims): cv2.putText(im, str((only or list(range(1, len(times) + 1)))[k]), (8, 32), 0, 1.0, (0, 255, 255), 2)
    rows = [np.hstack(ims[i:i + 5] + [np.zeros_like(ims[0])] * (5 - len(ims[i:i + 5]))) for i in range(0, len(ims), 5)]
    cv2.imwrite(str(P / "out" / "contact.jpg"), np.vstack(rows))
    print(f"contact sheet: {P / 'out' / 'contact.jpg'}  ({len(times)} shots)")


# ------------------------------------------------------------------ sound: music bed + sfx
def band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))


def music(dur, mood, rng):
    n = int(dur * SR); t = np.arange(n) / SR; out = np.zeros(n)
    if mood == "none": return out
    bpm = 84 if mood == "warm" else 70
    beat = 60 / bpm
    # I–V–vi–IV (warm) or vi–IV–I–V (sad/epic), one chord per bar (4 beats)
    roots = {"warm": [0, 7, 9, 5], "sad": [9, 5, 0, 7], "epic": [9, 5, 0, 7]}[mood if mood in ("warm", "sad", "epic") else "warm"]
    base = 261.63 / 2
    def f(semi): return base * 2 ** (semi / 12)
    bar = beat * 4
    for b in range(int(dur / bar) + 2):
        r = roots[b % 4]; minor = r in (9, 2, 4)
        chord = [r, r + (3 if minor else 4), r + 7]
        t0 = b * bar; i0 = int(t0 * SR); m = int(bar * SR * 1.1)
        if i0 >= n: break
        tt = np.arange(min(m, n - i0)) / SR
        env = np.minimum(1, tt / 0.6) * np.exp(-tt * 0.25)
        pad = sum(np.sin(2 * np.pi * f(s) * tt) + 0.3 * np.sin(2 * np.pi * 2 * f(s) * tt) for s in chord) / 3
        out[i0:i0 + len(tt)] += 0.22 * env * pad
        bass = np.sin(2 * np.pi * f(r - 12) * tt) * np.exp(-tt * 1.2); out[i0:i0 + len(tt)] += 0.25 * bass
        for k in range(8):                                    # music-box arpeggio, eighth notes
            st = t0 + k * beat / 2; j = int(st * SR)
            if j >= n: break
            note = chord[[0, 1, 2, 1, 0, 2, 1, 2][k]] + 12 + (12 if k in (2, 5) else 0)
            L = min(int(0.6 * SR), n - j); ts = np.arange(L) / SR
            pl = (np.sin(2 * np.pi * f(note) * ts) + 0.25 * np.sin(2 * np.pi * 3 * f(note) * ts)) * np.exp(-ts * 6)
            out[j:j + L] += (0.10 if mood == "warm" else 0.08) * pl
    out[: int(0.8 * SR)] *= np.linspace(0, 1, int(0.8 * SR)) ** 2
    out[-int(1.2 * SR):] *= np.linspace(1, 0, int(1.2 * SR))
    return out / (np.abs(out).max() + 1e-9)


def sfx(spec, rng):
    dur = spec["duration"]; n = int(dur * SR); out = np.zeros(n)
    def add(at, x, g):
        i = int(max(0, at) * SR); m = min(len(x), n - i)
        if m > 0: out[i:i + m] += g * x[:m]
    def whoosh(at, d=0.4, g=0.3, lo=500, hi=4500):
        m = int(d * SR); x = band(rng.standard_normal(m), lo, hi) * np.sin(np.linspace(0, np.pi, m)) ** 2
        add(at - d * 0.6, x / (np.abs(x).max() + 1e-9), g)
    def boom(at, g=0.8):
        tt = np.arange(int(1.3 * SR)) / SR; add(at, np.sin(2 * np.pi * (42 + 70 * np.exp(-tt * 18)) * tt) * np.exp(-tt * 3), g)
    def chirp(at, g=0.05):
        L = int(0.12 * SR); tt = np.arange(L) / SR; fr = 3200 + 1800 * np.sin(tt * 60); add(at, np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.sin(np.pi * tt / tt[-1]), g)
    for i, s in enumerate(spec["shots"]):
        a, b = s["start"], s["end"]; L = int((b - a) * SR)
        if L <= 0: continue
        tm = s.get("time", "day"); st = s.get("set", "park")
        if st == "snow" or "snow" in s.get("fx", []):
            w = band(rng.standard_normal(L), 150, 900); add(a, w / (np.abs(w).max() + 1e-9) * (0.7 + 0.3 * np.sin(np.linspace(0, 6, L))), 0.10)
        elif st in ("desert", "road") and tm != "night":
            w = band(rng.standard_normal(L), 80, 500); add(a, w / (np.abs(w).max() + 1e-9), 0.06)
        if tm == "night":
            tt = np.arange(L) / SR; add(a, np.sin(2 * np.pi * 4300 * tt) * (np.sin(2 * np.pi * 22 * tt) > 0.6) * (np.sin(2 * np.pi * 0.9 * tt) > 0), 0.01)
        elif st in ("park", "road", "town", "station", "camp"):
            for k in range(int((b - a) * 1.5)): chirp(a + rng.random() * (b - a), 0.03 + 0.03 * rng.random())
        if i > 0:
            tr = s.get("trans", "cut")
            if tr == "flash": whoosh(a, 0.45, 0.4); boom(a, 0.35)
            elif tr == "black": boom(a, 0.6)
            else: whoosh(a, 0.35, 0.16)
        cam = s.get("cam", {})
        if cam.get("shake_at") is not None: boom(a + cam["shake_at"], 0.8)
        if cam.get("move") == "punch": whoosh(a + 0.05, 0.3, 0.25, 1500, 7000)
        for c in s.get("chars", []):
            if c.get("pose") in ("walk", "run", "limp") and st == "snow":
                for k in range(int((b - a) * 2.4)):
                    m = int(0.09 * SR); x = band(rng.standard_normal(m), 300, 3000) * np.exp(-np.arange(m) / SR * 40); add(a + k / 2.4, x / (np.abs(x).max() + 1e-9), 0.05)
    for hw in spec.get("hero", []): boom(hw["start"], 0.7)
    return out / (np.abs(out).max() + 1e-9)


def render(P, spec, story):
    out = P / "out"; out.mkdir(parents=True, exist_ok=True)
    silent = out / "silent.mp4"
    env = node_env(P)
    print("rendering frames…", flush=True)
    p = subprocess.Popen(["node", str(ENGINE / "render.mjs"), "video", str(silent), "30"], env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    for line in p.stdout:
        if line.startswith("frame") or "error" in line.lower(): print(line.rstrip(), flush=True)
    if p.wait() != 0: sys.exit("render failed")
    import soundfile as sf
    rng = np.random.default_rng(len(story["lines"]) * 97 + int(spec["duration"] * 10))
    sf.write(out / "music.wav", (0.8 * music(spec["duration"], story.get("music", "warm"), rng)).astype(np.float32), SR)
    sf.write(out / "sfx.wav", (0.8 * sfx(spec, rng)).astype(np.float32), SR)
    final = out / "short.mp4"
    d = spec["duration"]
    fc = (f"[0:v]scale=1080:1920:flags=lanczos,format=yuv420p[v];"
          f"[1:a]adelay={int(LEAD * 1000)}|{int(LEAD * 1000)},apad,atrim=0:{d}[vo];"
          f"[2:a]volume=0.32,highshelf=f=2500:g=-4[mu];[mu][vo]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=300[mud];"
          f"[3:a]volume=0.55[fx];[vo][mud][fx]amix=inputs=3:duration=first:normalize=0,afade=t=out:st={d - 0.35:.2f}:d=0.35,loudnorm=I=-14:TP=-1.5[a]")
    # the voice is used twice (sidechain key + mix), so split it first
    fc = fc.replace(f"apad,atrim=0:{d}[vo];", f"apad,atrim=0:{d},asplit=2[vo][key];").replace("[mu][vo]sidechaincompress", "[mu][key]sidechaincompress")
    run(["ffmpeg", "-y", "-v", "error", "-i", str(silent), "-i", str(P / "audio" / "vo.mp3"), "-i", str(out / "music.wav"), "-i", str(out / "sfx.wav"),
         "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "20", "-maxrate", "8M", "-bufsize", "16M", "-preset", "slow", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", "-shortest", str(final)])
    dur = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(final)]).stdout)
    print(f"done: {final}  {dur:.1f} s")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", required=True)
    ap.add_argument("--voice", action="store_true")
    ap.add_argument("--stills", action="store_true")
    ap.add_argument("--only", default="", help="comma list of shot numbers for --stills")
    ap.add_argument("--render", action="store_true")
    ap.add_argument("--clean-still", type=float, default=None, help="time (s): one frame without captions/words -> out/clean.png (for the thumbnail)")
    a = ap.parse_args()
    P = pathlib.Path(a.project).resolve(); story = json.load(open(P / "story.json"))
    if a.voice: voice(P, story)
    if a.stills or a.render:
        spec = build_spec(P, story)
        if a.stills: stills(P, spec, [int(x) for x in a.only.split(",") if x])
        if a.render: render(P, spec, story)
    if a.clean_still is not None:
        spec = build_spec(P, story); spec.update(captions=[], hero=[]); spec.pop("location", None)
        json.dump(spec, open(P / "spec_clean.json", "w"))
        env = dict(node_env(P), SPEC=str(P / "spec_clean.json")); tmp = P / "out" / "clean"
        run(["node", str(ENGINE / "render.mjs"), "stills", str(a.clean_still), str(tmp)], env=env)
        import cv2
        im = cv2.imread(str(tmp / f"t_{a.clean_still:.2f}.png")); cv2.imwrite(str(P / "out" / "clean.png"), cv2.resize(im, (1080, 1920), interpolation=cv2.INTER_LANCZOS4))
        print(f"clean frame: {P / 'out' / 'clean.png'}")


if __name__ == "__main__":
    main()
