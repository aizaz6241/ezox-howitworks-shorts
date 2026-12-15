#!/usr/bin/env python3
"""EZOXIFY toon2d — 2D characters in a 3D world. One story.json -> a finished vertical Short.

  python3 make2d.py --project P --voice          # ElevenLabs "Nixon" with word timings (needs ELEVEN_API_KEY)
  python3 make2d.py --project P --stills         # spec.json + one still per shot -> P/out/contact.jpg   (~1 min)
  python3 make2d.py --project P --render         # frames + music + sfx + voice -> P/out/short.mp4        (~0.7 s/frame)

story.json is described in TOON2D_RUNBOOK.md. Nothing here prints or stores the API key.
"""
import argparse, base64, json, math, os, pathlib, re, subprocess, sys, urllib.request
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ENGINE = HERE / "engine"
VOICE_ID = "x0zyVzEOyBsW5ZIYSbLe"          # "Nixon" — the channel voice since 2026-12-16 (Aizaz's pick)
VOICE_FALLBACKS = ["sEvGe9OwdHzYMnAxOHZM", "MFZUKuGQUsGJPQjTS4wC"]   # Mike Mills, Jon — if Nixon is ever missing
VOICE_SPEED = 1.06                          # a touch quicker than natural — Shorts pacing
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
                       "voice_settings": {"stability": 0.3, "similarity_boost": 0.8, "style": 0.5, "use_speaker_boost": True, "speed": VOICE_SPEED}}).encode()
    d = None
    for vid in [VOICE_ID] + VOICE_FALLBACKS:
        req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}/with-timestamps?output_format=mp3_44100_128",
                                     data=body, headers={"xi-api-key": key, "Content-Type": "application/json"})
        try:
            d = json.load(urllib.request.urlopen(req, timeout=120)); break
        except urllib.error.HTTPError as e:
            msg = e.read()[:300].decode(errors="ignore")
            if vid != VOICE_FALLBACKS[-1] and (e.code == 404 or "voice_not_found" in msg):
                print(f"voice {vid} not found on this account -> trying the next one", file=sys.stderr); continue
            sys.exit(f"ElevenLabs HTTP {e.code}: {msg}")
    (P / "audio").mkdir(parents=True, exist_ok=True)
    json.dump({"voice": vid}, open(P / "audio" / "voice_used.json", "w"))
    (P / "audio" / "vo.mp3").write_bytes(base64.b64decode(d["audio_base64"]))
    a = d.get("alignment") or d["normalized_alignment"]
    words, cur, s0, pe, tag = [], "", None, None, False
    for ch, s, e in zip(a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]):
        if ch == "[": tag = True; continue           # audio tags ([whispers], [excited], [pause]…) are acted, not spoken
        if tag:
            tag = ch != "]"; continue
        if ch.isspace():
            if cur: words.append([cur, s0, pe]); cur = ""
            continue
        if not cur: s0 = s
        cur += ch; pe = e
    if cur: words.append([cur, s0, pe])
    json.dump(words, open(P / "audio" / "words.json", "w"))
    print(f"voice ok: {len(words)} words, {words[-1][2]:.2f} s")


# ------------------------------------------------------------------ spec (timeline)
def spoken_words(say):
    """the words that are really spoken (audio tags like [whispers] removed)"""
    return re.sub(r"\[[^\]]*\]", " ", say).split()


def norm(w):
    return re.sub(r"[^\w']", "", w.lower())


def build_spec(P, story):
    words = json.load(open(P / "audio" / "words.json"))
    per_line = [len(spoken_words(l["say"])) for l in story["lines"]]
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


# ------------------------------------------------------------------ real sound design with earshot (MIT, github.com/Leonxlnx/earshot)
# Sounds learned from public-domain recordings, rendered on the CPU: ambience per set, footsteps per ground, animal
# voices, whooshes/impacts on cuts, a riser into each hero word. Falls back to the simple sfx() when earshot is missing.
AMB = {"snow": "cold wind in snowy mountains", "desert": "dry desert wind ambience", "beach": "ocean waves on a beach ambience",
       "space": "a low deep space drone ambience", "home": "quiet room tone ambience", "classroom": "quiet room tone ambience",
       "station": "a train station platform ambience", "town": "a quiet town street ambience",
       "park": "birds singing in a park, ambience", "road": "birds singing in a field, ambience", "camp": "birds singing in a field, ambience"}
GROUND = {"snow": "snow", "desert": "sand", "beach": "sand", "home": "a wooden floor", "classroom": "a wooden floor", "space": "gravel",
          "station": "concrete", "town": "gravel", "road": "gravel", "park": "grass", "camp": "grass"}


def ambience_for(s):
    st, tm, fx = s.get("set", "park"), s.get("time", "day"), s.get("fx", [])
    if st == "studio": return None
    if "rain" in fx: return "light rain ambience"
    if st == "snow" or "snow" in fx or tm == "snow": return AMB["snow"]
    if tm == "night" and st not in ("home", "classroom", "space"): return "crickets at night"
    return AMB.get(st)


def earshot_cues(spec, story):
    """-> list of cues {want, dur, at, gain, align ('start'|'peak'), fade}"""
    cues, shots = [], spec["shots"]
    i = 0                                                       # ambience: merge neighbouring shots with the same bed
    while i < len(shots):
        a = ambience_for(shots[i]); j = i
        while j + 1 < len(shots) and ambience_for(shots[j + 1]) == a: j += 1
        if a:
            st, en = shots[i]["start"], shots[j]["end"]
            cues.append(dict(want=a, dur=round(min(120, en - st + 0.6), 1), at=max(0, st - 0.2), gain=0.8, align="start", fade=0.35))  # beds come out ~-30 LUFS; keep them a whisper under the voice
        i = j + 1
    for k, s in enumerate(shots):
        a, b = s["start"], s["end"]; L = b - a; ground = GROUND.get(s.get("set", "park"), "gravel")
        walkers = [c for c in s.get("chars", []) if c.get("pose") in ("walk", "run", "limp")]
        if walkers:
            run = any(c.get("pose") == "run" for c in walkers)
            animal = all(c.get("kind") != "human" for c in walkers)
            cues.append(dict(want=f"{'running ' if run else ''}footsteps on {ground}", dur=round(min(L, 12), 1), at=a + 0.05,
                             gain=0.22 if animal else 0.32, align="start", fade=0.15))
        for c in s.get("chars", []):
            happy = c.get("pose") in ("happy", "jump", "cheer", "wave") or c.get("expr") == "happy"
            if c.get("kind") == "dog" and happy: cues.append(dict(want="a dog barking happily", at=a + 0.3, gain=0.42, align="start"))
            # (no "dog whimpering": earshot has none and picks a baby crying — tested 2026-12-16)
            if c.get("kind") == "cat" and happy: cues.append(dict(want="a cat meowing", at=a + 0.3, gain=0.4, align="start"))
            if c.get("kind") == "bear" and happy: cues.append(dict(want="a small bear growling playfully", at=a + 0.3, gain=0.3, align="start"))
        cheer = [c for c in s.get("chars", []) if c.get("kind") == "human" and c.get("pose") in ("cheer", "jump", "hug")]
        if len(cheer) >= 2: cues.append(dict(want="a small group of people cheering", at=a + 0.15, gain=0.32, align="start"))
        for p in s.get("props", []):
            if p.get("kind") == "car": cues.append(dict(want="an old car engine idling", dur=round(min(L, 10), 1), at=a, gain=0.16, align="start", fade=0.3))
            if p.get("kind") == "fire": cues.append(dict(want="a crackling campfire", dur=round(min(L + 0.4, 20), 1), at=a, gain=0.35, align="start", fade=0.3))
        if k > 0:
            tr = s.get("trans", "cut")
            if tr == "flash":
                cues.append(dict(want="a big cinematic whoosh", at=a, gain=0.42, align="peak"))
                cues.append(dict(want="a bright cinematic impact hit", at=a, gain=0.5, align="start"))
            elif tr == "black": cues.append(dict(want="a deep cinematic impact boom", at=a, gain=0.6, align="start"))
            else: cues.append(dict(want="a soft quick whoosh", at=a, gain=0.22, align="peak"))
        cam = s.get("cam", {})
        if cam.get("move") == "punch": cues.append(dict(want="a fast whoosh", at=a + 0.1, gain=0.3, align="peak"))
        if cam.get("shake_at") is not None: cues.append(dict(want="a deep cinematic impact boom", at=a + cam["shake_at"], gain=0.62, align="start"))
    for hw in spec.get("hero", []):
        cues.append(dict(want="a short cinematic riser", at=hw["start"], gain=0.32, align="peak"))
        cues.append(dict(want="a cinematic impact hit", at=hw["start"], gain=0.55, align="start"))
    return cues


def sfx_earshot(P, spec, story, seed):
    import shutil, soundfile as sf
    if not shutil.which("earshot"): return None
    cues = earshot_cues(spec, story)
    uniq = {}
    for c in cues:
        key = (c["want"], c.get("dur")); c["name"] = uniq.setdefault(key, f"s{len(uniq)}")
    d = P / "out" / "earshot"; d.mkdir(parents=True, exist_ok=True)
    json.dump({"sounds": [dict(name=n, want=w, **({"dur": du} if du else {})) for (w, du), n in uniq.items()]}, open(d / "spec.json", "w"))
    r = subprocess.run(["earshot", "make", "--spec", str(d / "spec.json"), "-o", str(d), "--format", "wav", "--seed", str(seed)], capture_output=True, text=True, timeout=600)
    (d / "earshot.log").write_text(r.stdout + r.stderr)
    if r.returncode != 0 or not (d / "manifest.json").exists(): print("earshot failed — simple sfx used"); return None
    files = {x["name"]: d / x["file"] for x in json.load(open(d / "manifest.json"))["sounds"] if x.get("file")}
    n = int(spec["duration"] * SR); out = np.zeros(n); cache = {}
    def load(name):
        if name not in cache:
            x, sr = sf.read(str(files[name]), always_2d=True); x = x.mean(1)
            if sr != SR:
                try:
                    import soxr; x = soxr.resample(x, sr, SR)
                except Exception:
                    x = np.interp(np.arange(int(len(x) * SR / sr)) * sr / SR, np.arange(len(x)), x)
            cache[name] = x
        return cache[name]
    placed = 0
    for c in cues:
        if c["name"] not in files: continue
        x = load(c["name"]).copy()
        if c.get("fade"):
            f = int(c["fade"] * SR); f = min(f, len(x) // 2)
            if f > 0: x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
        at = c["at"] - (int(np.argmax(np.abs(x))) / SR if c["align"] == "peak" else 0)
        i = int(at * SR); j0 = max(0, -i); i = max(0, i); m = min(len(x) - j0, n - i)
        if m > 0: out[i:i + m] += c["gain"] * x[j0:j0 + m]; placed += 1
    pk = np.abs(out).max()
    if pk > 0.95: out *= 0.95 / pk
    print(f"earshot: {placed} sound cues from {len(files)} designs")
    return out


def render(P, spec, story, remix=False):
    out = P / "out"; out.mkdir(parents=True, exist_ok=True)
    silent = out / "silent.mp4"
    if remix and silent.exists():
        print("remix: keeping the rendered picture, redoing the sound", flush=True)
    else:
        render_frames(P, silent)
    mix(P, spec, story, out, silent)


def render_frames(P, silent):
    env = node_env(P)
    print("rendering frames…", flush=True)
    p = subprocess.Popen(["node", str(ENGINE / "render.mjs"), "video", str(silent), "30"], env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    for line in p.stdout:
        if line.startswith("frame") or "error" in line.lower(): print(line.rstrip(), flush=True)
    if p.wait() != 0: sys.exit("render failed")


def mix(P, spec, story, out, silent):
    import soundfile as sf
    rng = np.random.default_rng(len(story["lines"]) * 97 + int(spec["duration"] * 10))
    sf.write(out / "music.wav", (0.8 * music(spec["duration"], story.get("music", "warm"), rng)).astype(np.float32), SR)
    real = sfx_earshot(P, spec, story, seed=int(spec["duration"] * 100) % 9973)
    sf.write(out / "sfx.wav", (real if real is not None else 0.8 * sfx(spec, rng)).astype(np.float32), SR)
    sfx_vol = 0.5 if real is not None else 0.3
    final = out / "short.mp4"
    d = spec["duration"]
    # voice first: clean low rumble, add presence, even out the level; music and effects sit far under it and duck
    # whenever the narrator speaks (Aizaz 2026-12-16: "the voice was hard to hear, the background was too loud")
    fc = (f"[0:v]scale=1080:1920:flags=lanczos,format=yuv420p[v];"
          f"[1:a]adelay={int(LEAD * 1000)}|{int(LEAD * 1000)},apad,atrim=0:{d},highpass=f=75,"
          f"equalizer=f=3000:t=q:w=1.2:g=3,acompressor=threshold=0.08:ratio=3:attack=8:release=120:makeup=2,"
          f"volume=1.6,asplit=3[vo][key1][key2];"
          f"[2:a]volume=0.16,highshelf=f=2500:g=-4[mu];[mu][key1]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=350[mud];"
          f"[3:a]volume={sfx_vol}[fx0];[fx0][key2]sidechaincompress=threshold=0.03:ratio=4:attack=10:release=250[fx];"
          f"[vo][mud][fx]amix=inputs=3:duration=first:normalize=0,afade=t=out:st={d - 0.35:.2f}:d=0.35,"
          f"loudnorm=I=-14:TP=-1.5:LRA=7[a]")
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
    ap.add_argument("--remix", action="store_true", help="redo only the sound (music, sfx, voice) on the existing out/silent.mp4")
    ap.add_argument("--clean-still", type=float, default=None, help="time (s): one frame without captions/words -> out/clean.png (for the thumbnail)")
    a = ap.parse_args()
    P = pathlib.Path(a.project).resolve(); story = json.load(open(P / "story.json"))
    if a.voice: voice(P, story)
    if a.stills or a.render:
        spec = build_spec(P, story)
        if a.stills: stills(P, spec, [int(x) for x in a.only.split(",") if x])
        if a.render: render(P, spec, story)
    if a.remix and not a.render:
        spec = build_spec(P, story); render(P, spec, story, remix=True)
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
