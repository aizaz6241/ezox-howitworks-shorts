#!/usr/bin/env python3
"""EZOXIFY reel maker — English-only, reel-style Shorts: 2D cartoon characters in a realistic 3D world.

  python3 make_reel.py --project P --voice        # ONE continuous narration (ElevenLabs, else Kokoro) + word timings
  python3 make_reel.py --project P --build        # story.json + words -> spec.json (shots cut on words, 1-3 word captions)
  python3 make_reel.py --project P --stills       # one still per shot -> P/out/contact.jpg (--only 3,7 for some shots)
  python3 make_reel.py --project P --render       # frames -> out/silent.mp4, then music + sfx + voice -> out/short.mp4
  python3 make_reel.py --project P --mix          # redo only the sound on out/silent.mp4
  python3 make_reel.py --project P --thumb 0.6    # clean frame (no caption) at 0.6 s -> out/clean.png

story.json: {"title","description","tags","voice": "<elevenlabs voice id>", "lines": [{"say": "...", "shots": [{"w": 0, ...shot...}]}]}
A shot starts on word "w" of its line (0-based, words split on spaces) and runs until the next shot. Shot keys are the
engine's (set, env, cam, chars, fx, trans) — see RUNBOOK.md. Captions: 1-3 words, never across a sentence end.
"""
import argparse, json, os, re, subprocess, sys, pathlib, base64, urllib.request
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ENGINE = HERE / "engine"
SR = 44100
VOICE_DEFAULT = "x0zyVzEOyBsW5ZIYSbLe"        # Nixon (Aizaz's pick) — natural settings, no audio tags
EL_SETTINGS = {"stability": 0.4, "similarity_boost": 0.8, "style": 0.3, "use_speaker_boost": True, "speed": 1.05}   # natural ups and downs, no acting
EL_MODEL = "eleven_multilingual_v2"            # the most natural narration model; no [tags], no acting


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0: print(r.stdout[-2000:], r.stderr[-2000:]); raise SystemExit(f"failed: {' '.join(map(str, cmd[:3]))}")
    return r


def words_of(line): return line["say"].split()


def full_text(story): return " ".join(l["say"] for l in story["lines"])


# ------------------------------------------------------------------ voice
CAST_VOICES = {"boss": "pqHfZKP75CvOlQylNhV4", "eng": "TX3LPaxmHKxFdv7VOQHJ", "kid": "FGY2WhTYpPnrIDTdsKH5", "worker": "cgSgspJ2msm6clMCkdW9"}   # Bill, Liam, Laura, Jessica


def pcm(path):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32).copy()


def tts_line(P, story, i, key):
    """one line through ElevenLabs with-timestamps (cached by content); neighbours of the same speaker as context"""
    import hashlib
    L = story["lines"]; line = L[i]; spk = line.get("speaker", "narrator")
    vid = story.get("voice", VOICE_DEFAULT) if spk == "narrator" else {**CAST_VOICES, **story.get("cast_voices", {})}.get(spk, VOICE_DEFAULT)
    vs = {**EL_SETTINGS, **story.get("voice_settings", {})} if spk == "narrator" else {"stability": 0.42, "similarity_boost": 0.8, "style": 0.35, "use_speaker_boost": True, "speed": 1.04}
    prev = " ".join(l["say"] for l in L[max(0, i - 2):i] if l.get("speaker", "narrator") == spk)[-300:]
    nxt = " ".join(l["say"] for l in L[i + 1:i + 3] if l.get("speaker", "narrator") == spk)[:300]
    body = {"text": line["say"], "model_id": story.get("tts_model", EL_MODEL), "voice_settings": vs, "previous_text": prev, "next_text": nxt}
    h = hashlib.sha1(json.dumps([vid, body], sort_keys=True).encode()).hexdigest()[:16]
    d = P / "audio" / "lines"; d.mkdir(parents=True, exist_ok=True); f = d / f"{i:02d}_{h}.json"
    if not f.exists():
        req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}/with-timestamps?output_format=mp3_44100_128",
                                     data=json.dumps(body).encode(), headers={"xi-api-key": key, "Content-Type": "application/json"})
        f.write_text(urllib.request.urlopen(req, timeout=180).read().decode())
    j = json.loads(f.read_text()); mp3 = d / f"{i:02d}_{h}.mp3"
    if not mp3.exists(): mp3.write_bytes(base64.b64decode(j["audio_base64"]))
    al = j["alignment"]; words, cur, s0, last = [], "", None, 0
    for c, a, b in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if c.isspace():
            if cur: words.append([cur, s0, last]); cur = ""
            continue
        if not cur: s0 = a
        cur += c; last = b
    if cur: words.append([cur, s0, last])
    return pcm(mp3), words, spk


def tighten(a, ws, maxp=0.3):
    """shorten pauses inside a line (the narrator stops ~0.6-0.9 s at every full stop; reels keep talking)"""
    hop = int(0.01 * SR); env = np.array([np.abs(a[k:k + hop]).max() if len(a[k:k + hop]) else 0 for k in range(0, len(a), hop)])
    quiet = env < 0.012; cuts = []; k = 0
    while k < len(quiet):
        if quiet[k]:
            j = k
            while j < len(quiet) and quiet[j]: j += 1
            dur = (j - k) * 0.01
            if dur > maxp and k > 0 and j < len(quiet): cuts.append((k * 0.01 + maxp / 2, dur - maxp))
            k = j
        else: k += 1
    if not cuts: return a, ws
    keep, last = [], 0
    for st, d in cuts: keep.append(a[int(last * SR):int(st * SR)]); last = st + d
    keep.append(a[int(last * SR):])
    def mp(x): return x - sum(d if x >= st + d else max(0, x - st) for st, d in cuts)
    return np.concatenate(keep), [[w, mp(x), mp(y)] for w, x, y in ws]


def voice_eleven(P, story):
    key = os.environ.get("ELEVEN_API_KEY", "")
    if not key: return False, "no ELEVEN_API_KEY"
    out, words, talk, t = [], [], [], 0.25
    try:
        for i, line in enumerate(story["lines"]):
            a, ws, spk = tts_line(P, story, i, key)
            nz = np.where(np.abs(a) > 0.012)[0]; s0 = max(0, nz[0] - int(0.03 * SR)) if len(nz) else 0; s1 = min(len(a), nz[-1] + int(0.06 * SR)) if len(nz) else len(a)
            a = a[s0:s1]; off = s0 / SR
            ws = [[w, max(0, x - off), max(0, y - off)] for w, x, y in ws]
            a, ws = tighten(a, ws, story.get("max_pause", 0.3))
            for w, x, y in ws: words.append([w, t + x, t + y])
            if spk != "narrator":
                fps = 30; hop = SR // fps; env = [float(np.sqrt(np.mean(a[k:k + hop] ** 2))) for k in range(0, len(a), hop)]
                p95 = np.percentile(env, 95) or 1; talk.append({"id": spk, "start": round(t, 3), "fps": fps, "env": [round(min(1, e / p95), 3) for e in env]})
            out.append((t, a)); nxt = story["lines"][i + 1] if i + 1 < len(story["lines"]) else None
            gap = line.get("gap", 0.22 if (nxt and nxt.get("speaker", "narrator") != spk) else 0.12 if line["say"].rstrip()[-1:] in ".!?…" else 0.05)
            t += len(a) / SR + gap
    except urllib.error.HTTPError as e:
        return False, f"elevenlabs {e.code}: {e.read()[:300].decode(errors='ignore')}"
    y = np.zeros(int((t + 0.5) * SR), np.float32)
    for st, a in out: i = int(st * SR); y[i:i + len(a)] += a
    import soundfile as sf
    sf.write(str(P / "audio" / "voice.wav"), y, SR)
    P.joinpath("talk.json").write_text(json.dumps(talk))
    return words, "elevenlabs:" + story.get("voice", VOICE_DEFAULT)


def voice_kokoro(P, story):
    """free fallback: Kokoro-82M (Apache-2.0) via kokoro-onnx; sentence by sentence, words timed by length inside each"""
    from kokoro_onnx import Kokoro
    import soundfile as sf
    mdir = pathlib.Path(os.environ.get("KOKORO_DIR", "/home/claude/run/kmodel"))
    k = Kokoro(str(mdir / "kokoro-v1.0.onnx"), str(mdir / "voices-v1.0.bin"))
    vname = story.get("kokoro_voice", "am_michael"); speed = story.get("kokoro_speed", 1.08)
    out, words, t = [], [], 0.0
    sents = re.findall(r"[^.!?…]+[.!?…]*", full_text(story))
    for s in sents:
        s = s.strip()
        if not s: continue
        a, sr = k.create(s.replace("…", "...").replace("%", " percent"), voice=vname, speed=speed, lang="en-us")
        a = np.asarray(a, dtype=np.float32)
        nz = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, nz[0] - int(0.02 * sr)): nz[-1] + int(0.05 * sr)] if len(nz) else a
        ws = s.split(); L = sum(len(w) + 1 for w in ws); d = len(a) / sr; c = 0
        for w in ws:
            ww = (len(w) + 1) / L * d; words.append([w, t + c, t + c + ww * 0.92]); c += ww
        gap = 0.28 if s[-1:] in ".!?…" else 0.12
        out += [a, np.zeros(int(gap * sr), np.float32)]; t += d + gap
    (P / "audio").mkdir(exist_ok=True); y = np.concatenate(out)
    sf.write(str(P / "audio" / "voice_k.wav"), y, sr)
    run(["ffmpeg", "-y", "-v", "error", "-i", str(P / "audio" / "voice_k.wav"), "-ar", str(SR), "-ac", "1", str(P / "audio" / "voice.wav")])
    return words, f"kokoro:{vname}"


def do_voice(P, story, force_kokoro=False):
    words, how = (False, "skipped") if force_kokoro else voice_eleven(P, story)
    if words is False:
        print(f"ElevenLabs not used ({how}) -> Kokoro fallback")
        words, how = voice_kokoro(P, story)
    want = sum(len(words_of(l)) for l in story["lines"])
    if len(words) != want: print(f"WARNING word count {len(words)} vs script {want} — timings re-mapped by order")
    json.dump({"voice": how, "words": words}, open(P / "words.json", "w"), indent=0)
    if not how.startswith("elevenlabs"): (P / "talk.json").write_text("[]")
    dur = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(P / "audio" / "voice.wav")]).stdout)
    print(f"voice {how}: {len(words)} words, {dur:.2f} s")


# ------------------------------------------------------------------ timeline -> spec.json
CAP_MAP = {"percent": "%"}


def build(P, story):
    W = json.load(open(P / "words.json"))["words"]; idx = 0; shots = []; caps = []
    end_t = W[-1][2] + 0.6
    for li, line in enumerate(story["lines"]):
        lw = words_of(line); n = len(lw); seg = W[idx: idx + n]
        if len(seg) < n: seg += [[w, seg[-1][2] if seg else end_t, end_t] for w in lw[len(seg):]]
        for s in line["shots"]:
            w = min(s.get("w", 0), n - 1); st = max(0.0, seg[w][1] - 0.08) if (li or w) else 0.0
            shots.append({**{k: v for k, v in s.items() if k != "w"}, "start": round(st, 3), "line": li + 1})
        # captions: 1-3 words, max ~16 chars, break after punctuation
        chunk = []
        for j, (w, a, b) in enumerate(seg):
            txt = lw[j]; chunk.append((txt, a, b))
            ln = len(" ".join(c[0] for c in chunk))
            if re.search(r"[.,!?…:;]$", txt) or len(chunk) == 3 or ln >= 13 or j == n - 1:
                caps.append([round(chunk[0][1] - 0.03, 3), None, " ".join(c[0] for c in chunk)]); chunk = []
        idx += n
    for i in range(len(caps)): caps[i][1] = round(caps[i + 1][0] if i + 1 < len(caps) else end_t, 3)
    for c in caps:  # strip trailing punctuation the reel style doesn't show except ? !
        c[2] = re.sub(r"[,.;:…]+$", "", c[2]).replace("…", "")
    shots.sort(key=lambda s: s["start"])
    for i, s in enumerate(shots): s["end"] = round(shots[i + 1]["start"] if i + 1 < len(shots) else end_t, 3)
    talk = json.loads((P / "talk.json").read_text()) if (P / "talk.json").exists() else []
    spec = {"duration": round(end_t, 3), "shots": shots, "captions": caps, "talk": talk, "scenes": make_scenes(story, shots)}
    json.dump(spec, open(P / "spec.json", "w"), indent=1)
    print("scenes: " + "  ".join(f"{c['n']}:{c['name']} {c['end']-c['start']:.1f}s" for c in spec["scenes"]))
    lens = [s["end"] - s["start"] for s in shots]
    print(f"spec: {len(shots)} shots, {spec['duration']:.1f} s, shot length avg {np.mean(lens):.2f} s (min {min(lens):.2f}, max {max(lens):.2f})")
    return spec


def make_scenes(story, shots):
    """split the video into scenes of ~5-10 s. A line's "scene": "<name>" starts a new named scene;
    otherwise scenes close at a line boundary once they are >= 5 s, or at any shot once >= 10 s."""
    named = any("scene" in l for l in story["lines"]); scenes, cur = [], None
    for i, s in enumerate(shots):
        line = story["lines"][s["line"] - 1]; first_of_line = i == 0 or shots[i - 1]["line"] != s["line"]
        new = cur is None
        if not new and named: new = first_of_line and "scene" in line
        if not new and not named: d = s["start"] - cur["start"]; new = (first_of_line and d >= 5) or d >= 10
        if new:
            cur = {"n": len(scenes) + 1, "name": line.get("scene", f"scene{len(scenes) + 1}"), "start": s["start"], "shots": []}; scenes.append(cur)
        cur["shots"].append(i + 1); cur["end"] = s["end"]
    return scenes


def scene_key(spec, sc):
    import hashlib
    sh = [spec["shots"][i - 1] for i in sc["shots"]]
    caps = [c for c in spec["captions"] if c[1] > sc["start"] and c[0] < sc["end"]]
    talk = [t for t in spec.get("talk", []) if t["start"] < sc["end"] and t["start"] + len(t["env"]) / t["fps"] > sc["start"]]
    return hashlib.sha1(json.dumps([sh, caps, talk, sc["start"], sc["end"]], sort_keys=True).encode()).hexdigest()[:12]


def frames_sheet(video, times, out, cols=8, w=180):
    import cv2
    ims = []
    for t in times:
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", "-f", "image2pipe", "-vcodec", "mjpeg", "-"], capture_output=True)
        im = cv2.imdecode(np.frombuffer(r.stdout, np.uint8), 1) if r.stdout else None
        if im is None: continue
        im = cv2.resize(im, (w, int(w * 16 / 9))); cv2.putText(im, f"{t:.1f}", (5, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2); ims.append(im)
    while len(ims) % cols: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(str(out), np.vstack([np.hstack(ims[k:k + cols]) for k in range(0, len(ims), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 80])
    return out


def render_scene(P, n):
    """render ONE scene (its exact frame range) -> out/scenes/sNN.mp4 + a review sheet sNN.jpg (a frame every 0.5 s)"""
    spec = json.load(open(P / "spec.json")); sc = spec["scenes"][n - 1]; d = P / "out" / "scenes"; d.mkdir(parents=True, exist_ok=True)
    f = d / f"s{n:02d}.mp4"; tmp = d / f"s{n:02d}.part.mp4"
    r = node(["video", str(tmp), "30", str(sc["start"]), str(sc["end"])], P)
    if not tmp.exists() or tmp.stat().st_size < 1000: print(r.stdout[-800:], r.stderr[-800:]); raise SystemExit(f"scene {n} render failed")
    tmp.replace(f); (d / f"s{n:02d}.json").write_text(json.dumps({"key": scene_key(spec, sc), "start": sc["start"], "end": sc["end"]}))
    dur = sc["end"] - sc["start"]; ts = [min(dur - 0.05, k * 0.5 + 0.1) for k in range(int(dur / 0.5) + 1)]
    frames_sheet(f, ts, d / f"s{n:02d}.jpg")
    print(f"scene {n} ({sc['name']}, shots {sc['shots'][0]}-{sc['shots'][-1]}, {dur:.1f} s) -> {f}\nreview sheet -> {d / f's{n:02d}.jpg'}")


def assemble(P, story):
    """join the scene files (exact frames, so every transition baked into the frames stays seamless), add the sound,
    then the FINAL REVIEW: frames around every scene cut + audio level / peaks / gaps / length."""
    spec = json.load(open(P / "spec.json")); d = P / "out" / "scenes"; stale = []
    for sc in spec["scenes"]:
        j = d / f"s{sc['n']:02d}.json"
        if not j.exists() or json.loads(j.read_text())["key"] != scene_key(spec, sc): stale.append(sc["n"])
    if stale: raise SystemExit(f"scenes not rendered or out of date: {stale} — run --scene N for each")
    lst = d / "list.txt"; lst.write_text("".join(f"file 's{sc['n']:02d}.mp4'\n" for sc in spec["scenes"]))
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(P / "out" / "silent.mp4")])
    mix(P, story); final_review(P)


def final_review(P):
    spec = json.load(open(P / "spec.json")); v = P / "out" / "short.mp4"; problems = []
    dur = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(v)]).stdout)
    if abs(dur - spec["duration"]) > 0.25: problems.append(f"length {dur:.2f}s but the plan says {spec['duration']:.2f}s")
    nf = int(run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(v)]).stdout.strip() or 0)
    if abs(nf - round(spec["duration"] * 30)) > 2: problems.append(f"{nf} frames, expected {round(spec['duration'] * 30)} (a scene is missing or doubled)")
    e = subprocess.run(["ffmpeg", "-i", str(v), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = re.findall(r"I:\s+(-?[\d.]+) LUFS", e); TP = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)
    if I and not -17 <= float(I[-1]) <= -11: problems.append(f"loudness {I[-1]} LUFS (want about -14)")
    if TP and float(TP[-1]) > -0.5: problems.append(f"true peak {TP[-1]} dBFS (clipping risk)")
    W = json.load(open(P / "words.json"))["words"]
    for a, b in zip(W, W[1:]):
        if b[1] - a[2] > 0.8: problems.append(f"voice gap {b[1] - a[2]:.2f}s after '{a[0]}' at {a[2]:.1f}s")
    cuts = [sc["start"] for sc in spec["scenes"][1:]]
    ts = sorted(set([round(x, 2) for c in cuts for x in (c - 0.2, c + 0.05, c + 0.3)] + [k * 2.0 + 0.5 for k in range(int(dur / 2))]))
    frames_sheet(v, [t for t in ts if 0 <= t < dur - 0.05], P / "out" / "final_review.jpg", cols=10, w=150)
    print(f"final: {dur:.2f}s, {nf} frames, loudness {I[-1] if I else '?'} LUFS, true peak {TP[-1] if TP else '?'} dBFS -> {P / 'out' / 'final_review.jpg'}")
    print("REVIEW OK — numbers fine; now LOOK at final_review.jpg (every scene cut)" if not problems else "REVIEW FOUND PROBLEMS:\n  " + "\n  ".join(problems))
    return problems


# ------------------------------------------------------------------ stills / render
def node(args, P):
    env = dict(os.environ, SPEC=str(P / "spec.json"))
    return subprocess.run(["node", str(ENGINE / "render.mjs"), *args], env=env, capture_output=True, text=True, timeout=7200)


def stills(P, only=None):
    import cv2
    spec = json.load(open(P / "spec.json")); sh = spec["shots"]
    ids = only or list(range(1, len(sh) + 1)); times = [round(sh[i - 1]["start"] + 0.62 * (sh[i - 1]["end"] - sh[i - 1]["start"]), 2) for i in ids]
    out = P / "out" / "stills"; out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("*.png"): f.unlink()
    r = node(["stills", ",".join(map(str, times)), str(out)], P); print("\n".join(l for l in r.stdout.splitlines() if "pageerror" in l)[:2000])
    ims = []
    for i, t in zip(ids, times):
        im = cv2.imread(str(out / f"t_{t:.2f}.png")); im = cv2.resize(im, (270, 480))
        cv2.putText(im, f"{i}", (8, 34), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 255, 255), 3); ims.append(im)
    while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(str(P / "out" / "contact.jpg"), np.vstack([np.hstack(ims[k:k + 6]) for k in range(0, len(ims), 6)]), [cv2.IMWRITE_JPEG_QUALITY, 82])
    print("contact:", P / "out" / "contact.jpg")


def check(P, only=None):
    """automatic test of every shot at 3 moments: characters in frame / not hidden / face not under the caption,
    no blank or flat frames, no too-short shots. Writes out/check.json + out/check.jpg (3 small frames per shot)."""
    import cv2
    spec = json.load(open(P / "spec.json")); times, owner = [], []
    for i, s in enumerate(spec["shots"]):
        if only and i + 1 not in only: continue
        d = s["end"] - s["start"]
        for f in (0.12, 0.5, 0.88): times.append(round(s["start"] + f * d, 2)); owner.append(i + 1)
    d = P / "out" / "check"; d.mkdir(parents=True, exist_ok=True)
    for f in d.glob("*.jpg"): f.unlink()
    r = node(["check", ",".join(map(str, times)), str(P / "out" / "check.json"), str(d)], P)
    if not (P / "out" / "check.json").exists(): print(r.stdout[-1500:], r.stderr[-1500:]); raise SystemExit("check failed to run")
    res = json.load(open(P / "out" / "check.json")); problems = []
    for i, s in enumerate(spec["shots"]):
        if only and i + 1 not in only: continue
        if s["end"] - s["start"] < 0.5: problems.append(f"shot {i+1}: only {s['end']-s['start']:.2f}s long")
    for r_ in res:
        tag = f"shot {r_['shot']} @{r_['t']:.2f}s"
        if r_["contrast"] < 0.035: problems.append(f"{tag}: flat/blank frame (contrast {r_['contrast']})")
        if r_["lum"] < 0.06: problems.append(f"{tag}: frame almost black (lum {r_['lum']})")
        for c in r_["chars"]:
            if not c["inFrame"]: problems.append(f"{tag}: {c['id']} head cut by the frame (x {c['x']}, y {c['y']})")
            elif c["occluded"]: problems.append(f"{tag}: {c['id']} hidden behind {c['occluded']}")
            if c["captionOnFace"]: problems.append(f"{tag}: caption covers {c['id']}'s face (y {c['y']})")
            if c["headSize"] < 0.025: problems.append(f"{tag}: {c['id']} is tiny ({c['headSize']})")
    ims = []
    for t, i in zip(times, owner):
        im = cv2.imread(str(d / f"c_{t:.2f}.jpg"));
        if im is None: continue
        im = cv2.resize(im, (180, 320)); cv2.putText(im, f"{i}", (6, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2); ims.append(im)
    per = 12
    while len(ims) % per: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(str(P / "out" / "check.jpg"), np.vstack([np.hstack(ims[k:k + per]) for k in range(0, len(ims), per)]), [cv2.IMWRITE_JPEG_QUALITY, 80])
    print(f"check: {len(res)} frames of {len(spec['shots'])} shots -> {P / 'out' / 'check.jpg'}")
    print("CHECK OK — no problems found" if not problems else "CHECK FOUND PROBLEMS:\n  " + "\n  ".join(problems))
    return problems


def preview(P, a, b):
    """render only a <=10 s window (motion test) with its voice -> out/preview.mp4"""
    b = min(b, a + 10); out = P / "out"; out.mkdir(exist_ok=True)
    node(["video", str(out / "preview_silent.mp4"), "30", str(a), str(b)], P)
    run(["ffmpeg", "-y", "-v", "error", "-i", str(out / "preview_silent.mp4"), "-ss", str(a), "-t", str(b - a), "-i", str(P / "audio" / "voice.wav"),
         "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-shortest", str(out / "preview.mp4")])
    print(f"preview: {out / 'preview.mp4'} ({b - a:.1f} s)")


def render(P, parts=1, part=None):
    spec = json.load(open(P / "spec.json")); out = P / "out"; out.mkdir(exist_ok=True)
    d = spec["duration"]
    r = node(["video", str(out / "silent.mp4"), "30"], P)
    print(r.stdout[-600:])
    if not (out / "silent.mp4").exists(): raise SystemExit("render failed")


# ------------------------------------------------------------------ music: light plucked "explainer" groove (synthesised, royalty-free)
def ks(freq, dur, sr=SR, damp=0.996, rng=None):
    n = int(dur * sr); N = max(2, int(sr / freq)); buf = (rng or np.random).uniform(-1, 1, N); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % N]; buf[i % N] = damp * 0.5 * (buf[i % N] + buf[(i + 1) % N])
    return out


def music(dur, rng):
    n = int(dur * SR) + SR; out = np.zeros(n); bpm = 96; beat = 60 / bpm; bar = beat * 4
    f = lambda semi: 220 * 2 ** (semi / 12)
    prog = [[0, 3, 7], [-4, 0, 3], [3, 7, 10], [-2, 2, 5]]          # Am F C G (relative to A)
    pluck_cache = {}
    def pl(semi, d=0.5):
        k = (semi, d)
        if k not in pluck_cache:
            x = ks(f(semi), d, rng=rng); x *= np.linspace(1, 0, len(x)) ** 1.5; pluck_cache[k] = x
        return pluck_cache[k]
    def add(t, x, g):
        i = int(t * SR); m = min(len(x), n - i)
        if m > 0: out[i:i + m] += g * x[:m]
    t = 0.0; b = 0
    kick = np.sin(2 * np.pi * np.cumsum(np.linspace(120, 45, int(0.25 * SR))) / SR) * np.exp(-np.arange(int(0.25 * SR)) / SR * 14)
    hat = rng.standard_normal(int(0.05 * SR)); hat = np.diff(np.concatenate([[0], hat])) * np.exp(-np.arange(len(hat)) / SR * 90)
    while t < dur:
        ch = prog[b % 4]
        for k in range(8):                                              # eighth-note arpeggio
            add(t + k * beat / 2, pl(ch[[0, 1, 2, 1, 0, 2, 1, 2][k]] + 12, 0.45), 0.16)
        add(t, pl(ch[0] - 12, 1.6), 0.22)                                # bass pluck
        for k in range(4):
            if b >= 1: add(t + k * beat, kick, 0.35 if k in (0, 2) else 0.18)
            add(t + k * beat + beat / 2, hat, 0.05)
        t += bar; b += 1
    out = out[: int(dur * SR)]
    out[: int(0.5 * SR)] *= np.linspace(0, 1, int(0.5 * SR)); out[-int(1.0 * SR):] *= np.linspace(1, 0, int(1.0 * SR))
    return out / (np.abs(out).max() + 1e-9)


SFX = {"storm": "heavy rain and strong wind storm ambience", "city": "a busy city street ambience with distant traffic",
       "office": "a quiet office room tone ambience", "damper": "a large echoing industrial hall ambience",
       "pisa": "birds singing in a quiet park with a light breeze", "pisa_cut": "a quiet soft wind ambience", "night": "crickets at night"}


def sfx(P, spec, story):
    """earshot (MIT) sound design: ambience per set, a soft whoosh on some cuts, rumble on quakes, metal creak on swings"""
    import shutil, soundfile as sf
    n = int(spec["duration"] * SR); out = np.zeros(n)
    if not shutil.which("earshot"): return out
    cues = []
    for i, s in enumerate(spec["shots"]):
        fx = s.get("fx", {}); a, b = s["start"], s["end"]
        amb = "storm" if s.get("env") == "storm" else "night" if s.get("env") == "night" else s["set"] if s["set"] in SFX else "city"
        cues.append(dict(want=SFX[amb], at=a, dur=round(b - a + 0.3, 2), gain=0.32 if amb == "storm" else 0.16, fade=0.12))
        if i and i % 2 == 0: cues.append(dict(want="a quick soft whoosh transition", at=a - 0.12, gain=0.18))
        if fx.get("quake") or fx.get("shake", 0) >= 1: cues.append(dict(want="a deep earthquake rumble", at=a, dur=round(b - a, 2), gain=0.45, fade=0.2))
        if fx.get("ball") and fx["ball"][0] > 0.03: cues.append(dict(want="a deep heavy metal creak", at=a + 0.2, gain=0.3))
        if fx.get("spill") is not None: cues.append(dict(want="liquid splash spill", at=a + fx["spill"] + 0.25, gain=0.35))
        if fx.get("beams_drop") is not None: cues.append(dict(want="heavy steel beams clanging", at=a + fx["beams_drop"] + 0.3, gain=0.4))
        if fx.get("build"): cues.append(dict(want="metal plates stacking clanks", at=a + fx.get("build_at", 0), dur=1.6, gain=0.35))
        if fx.get("lead") and fx["lead"][1] > 0: cues.append(dict(want="heavy metal blocks clanking as they stack", at=a + max(0.1, fx["lead"][0]), dur=round(min(b - a, fx["lead"][1]) - max(0.1, fx["lead"][0]), 2), gain=0.3, fade=0.05))
        if fx.get("lock") is not None: cues.append(dict(want="a padlock snapping shut", at=a + fx["lock"], gain=0.5))
        if fx.get("tubes") or (fx.get("drill") and fx["drill"][1] > 0) or (fx.get("dig") and fx["dig"][1] > 0): cues.append(dict(want="an electric drill motor running", at=a, dur=round(b - a, 2), gain=0.16, fade=0.15))
        if fx.get("anchor"): cues.append(dict(want="a metal chain rattling", at=a + 0.3, gain=0.3))
        if fx.get("bath") or fx.get("heap"): cues.append(dict(want="dirt and gravel pouring", at=a, dur=round(b - a, 2), gain=0.28, fade=0.12))
        if fx.get("creak"): cues.append(dict(want="a deep stone creak and rumble", at=a, dur=round(b - a, 2), gain=0.35, fade=0.1))
        if s.get("trans") == "flash": cues.append(dict(want="a bright magical shimmer", at=a, gain=0.25))
        if s.get("trans") == "dip": cues.append(dict(want="a deep cinematic boom", at=a, gain=0.35))
    uniq = {}
    for c in cues: c["name"] = uniq.setdefault((c["want"], c.get("dur")), f"s{len(uniq)}")
    d = P / "out" / "earshot"; d.mkdir(parents=True, exist_ok=True)
    json.dump({"sounds": [dict(name=nm, want=w, **({"dur": du} if du else {})) for (w, du), nm in uniq.items()]}, open(d / "spec.json", "w"))
    r = subprocess.run(["earshot", "make", "--spec", str(d / "spec.json"), "-o", str(d), "--format", "wav", "--seed", "7"], capture_output=True, text=True, timeout=900)
    if r.returncode != 0 or not (d / "manifest.json").exists(): print("earshot failed:", r.stderr[-300:]); return out
    files = {x["name"]: d / x["file"] for x in json.load(open(d / "manifest.json"))["sounds"] if x.get("file")}
    cache = {}
    for c in cues:
        if c["name"] not in files: continue
        if c["name"] not in cache:
            x, sr = sf.read(str(files[c["name"]]), always_2d=True); x = x.mean(1)
            if sr != SR: x = np.interp(np.arange(int(len(x) * SR / sr)) * sr / SR, np.arange(len(x)), x)
            cache[c["name"]] = x
        x = cache[c["name"]].copy()
        if c.get("fade"):
            fl = min(int(c["fade"] * SR), len(x) // 2)
            if fl > 0: x[:fl] *= np.linspace(0, 1, fl); x[-fl:] *= np.linspace(1, 0, fl)
        i = int(max(0, c["at"]) * SR); m = min(len(x), n - i)
        if m > 0: out[i:i + m] += c["gain"] * x[:m]
    pk = np.abs(out).max(); out *= (0.9 / pk) if pk > 0.9 else 1
    print(f"earshot: {len(cues)} cues"); return out


def mix(P, story):
    import soundfile as sf
    spec = json.load(open(P / "spec.json")); out = P / "out"; d = spec["duration"]; rng = np.random.default_rng(5)
    sf.write(str(out / "music.wav"), (0.8 * music(d, rng)).astype(np.float32), SR)
    sf.write(str(out / "sfx.wav"), sfx(P, spec, story).astype(np.float32), SR)
    fc = (f"[1:a]apad,atrim=0:{d},highpass=f=70,equalizer=f=3200:t=q:w=1.2:g=2,"
          f"acompressor=threshold=0.1:ratio=2.5:attack=10:release=150:makeup=1.5,asplit=3[vo][k1][k2];"
          f"[2:a]volume=0.20[mu];[mu][k1]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[mud];"
          f"[3:a]volume=0.55[fx0];[fx0][k2]sidechaincompress=threshold=0.04:ratio=3:attack=15:release=300[fx];"
          f"[vo][mud][fx]amix=inputs=3:duration=first:normalize=0,afade=t=out:st={d - 0.4:.2f}:d=0.4,loudnorm=I=-14:TP=-1.5:LRA=8[a]")
    run(["ffmpeg", "-y", "-v", "error", "-i", str(out / "silent.mp4"), "-i", str(P / "audio" / "voice.wav"), "-i", str(out / "music.wav"), "-i", str(out / "sfx.wav"),
         "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-maxrate", "10M", "-bufsize", "20M", "-preset", "slow", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", "-shortest", str(out / "short.mp4")])
    dur = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out / "short.mp4")]).stdout)
    print(f"done: {out / 'short.mp4'}  {dur:.1f} s  {os.path.getsize(out / 'short.mp4') / 1e6:.1f} MB")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--project", required=True)
    for f in ("voice", "kokoro", "build", "stills", "check", "render", "mix"): ap.add_argument(f"--{f}", action="store_true")
    ap.add_argument("--preview", default="", help="A-B seconds, max 10 s")
    ap.add_argument("--only", default=""); ap.add_argument("--thumb", type=float)
    ap.add_argument("--scene", type=int, help="render ONE scene -> out/scenes/sNN.mp4 + review sheet")
    ap.add_argument("--check-scene", type=int, help="automatic check of one scene's shots")
    ap.add_argument("--assemble", action="store_true", help="join all scenes + sound + final review")
    ap.add_argument("--review", action="store_true", help="final review of out/short.mp4 only")
    a = ap.parse_args(); P = pathlib.Path(a.project).resolve(); story = json.load(open(P / "story.json"))
    if a.voice or a.kokoro: do_voice(P, story, force_kokoro=a.kokoro)
    if a.build or a.voice or a.kokoro: build(P, story)
    if a.stills: stills(P, [int(x) for x in a.only.split(",") if x] or None)
    if a.check: check(P, [int(x) for x in a.only.split(",") if x] or None)
    if a.check_scene: check(P, json.load(open(P / "spec.json"))["scenes"][a.check_scene - 1]["shots"])
    if a.scene: render_scene(P, a.scene)
    if a.assemble: assemble(P, story)
    if a.review: final_review(P)
    if a.preview: x, y = map(float, a.preview.split("-")); preview(P, x, y)
    if a.render: render(P); mix(P, story)
    elif a.mix: mix(P, story)
    if a.thumb is not None:
        spec = json.load(open(P / "spec.json")); spec2 = dict(spec, captions=[]); json.dump(spec2, open(P / "spec_clean.json", "w"))
        env = dict(os.environ, SPEC=str(P / "spec_clean.json")); tmp = P / "out" / "clean"; tmp.mkdir(parents=True, exist_ok=True)
        for f in tmp.glob("*.png"): f.unlink()      # else an older frame could be picked
        subprocess.run(["node", str(ENGINE / "render.mjs"), "stills", str(a.thumb), str(tmp)], env=env, capture_output=True, text=True, timeout=600)
        import shutil; shutil.copy(next(tmp.glob("*.png")), P / "out" / "clean.png"); print("clean frame:", P / "out" / "clean.png")


if __name__ == "__main__":
    main()
