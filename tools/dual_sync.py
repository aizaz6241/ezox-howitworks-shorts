"""Put the English and the Hindi narration of one Blender Short on ONE shared timeline (replaces the plain
build_narration.py call when the script has Hindi lines).

    python3 dual_sync.py --project P [--lead 0.3] [--tail 0.7]

Needs P/audio/ (tts_eleven.py) and P/hi/audio/ (tts_eleven.py --lang hi). Without P/hi/audio it just builds
the English narration (same as build_narration.py) and says "english only".

What it does:
  1. a Hindi line much longer than its English line is sped up a little (max 1.12x, pitch kept)
  2. builds both narrations once, measures every line
  3. gives every line one slot = the longer read + the English pause; sets each language's pause so both
     line starts land on the same second, rebuilds both
  4. checks it: every line must start at the same time (±0.03 s) in both, same total length -> else exit 1
Writes P/audio/timing.json (the shots follow this) + P/hi/audio/timing.json (identical starts) and
P/sync_report.txt. make3d.py then renders the picture once and makes out/short.mp4 + out/short_hi.mp4.
"""
import argparse, json, pathlib, subprocess, sys

REPO = pathlib.Path(__file__).resolve().parent.parent
BUILD = REPO / "vendor/cinematic-skill/skills/cinematic-film/scripts/build_narration.py"
MAX_SPEEDUP = 1.12


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"FAILED: {' '.join(map(str, cmd))}\n{(r.stderr or r.stdout)[-2000:]}")
    return r


def dur(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]).stdout)


def build(proj, lead, tail):
    run([sys.executable, str(BUILD), "--project", str(proj), "--lead", f"{lead:.3f}", "--tail", f"{tail:.3f}"])
    return json.loads((proj / "audio/timing.json").read_text())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", required=True)
    ap.add_argument("--lead", type=float, default=0.3)
    ap.add_argument("--tail", type=float, default=0.7)
    a = ap.parse_args()
    P = pathlib.Path(a.project); H = P / "hi"
    if not (H / "audio/segments.json").exists():
        t = build(P, a.lead, a.tail)
        print(f"english only: {t['total_duration']:.2f}s"); return

    en_seg = json.loads((P / "audio/segments.json").read_text())
    hi_seg = json.loads((H / "audio/segments.json").read_text())
    ids = [s["id"] for s in en_seg["segments"]]
    if ids != [s["id"] for s in hi_seg["segments"]]:
        sys.exit("English and Hindi have different lines — re-run tts_eleven.py --lang hi")

    # 1. gentle speed-up of long Hindi lines (once: the original clip is kept as segNN.orig.wav)
    wt_hi = json.loads((H / "audio/word_times.json").read_text())
    tempo = {}
    for i in ids:
        src = H / f"audio/lines/seg{i:02d}.wav"; orig = src.with_suffix(".orig.wav")
        if not orig.exists(): src.rename(orig)
        k = min(MAX_SPEEDUP, max(1.0, dur(orig) / (dur(P / f"audio/lines/seg{i:02d}.wav") * 1.05)))
        tempo[i] = round(k, 3)
        run(["ffmpeg", "-y", "-v", "error", "-i", str(orig), "-af", f"atempo={k:.4f}", str(src)])
    wt_file = H / "audio/word_times.orig.json"
    if not wt_file.exists(): wt_file.write_text(json.dumps(wt_hi, ensure_ascii=False))
    wt_hi = json.loads(wt_file.read_text())
    (H / "audio/word_times.json").write_text(json.dumps(
        {k: [{"w": w["w"], "t": round(w["t"] / tempo[int(k)], 3)} for w in v] for k, v in wt_hi.items()}, ensure_ascii=False))

    # 2-3. measure, then give both the same slots
    for d_ in (en_seg, hi_seg):                     # remember the writer's pause, so a re-run starts from it again
        for s in d_["segments"]: s.setdefault("gap_base", s["gap_after"])
    base_gap = {s["id"]: s["gap_base"] for s in en_seg["segments"]}
    for _ in range(2):
        te, th = build(P, a.lead, a.tail), build(H, a.lead, a.tail)
        le = {s["id"]: s["duration"] for s in te["segments"]}; lh = {s["id"]: s["duration"] for s in th["segments"]}
        for seg_file, own, data in ((P / "audio/segments.json", le, en_seg), (H / "audio/segments.json", lh, hi_seg)):
            for s in data["segments"]:
                s["gap_after"] = round(max(le[s["id"]], lh[s["id"]]) - own[s["id"]] + base_gap[s["id"]], 3)
            seg_file.write_text(json.dumps(data, ensure_ascii=False, indent=1))
        last = ids[-1]; longest = max(le[last], lh[last])
        te = build(P, a.lead, a.tail + longest - le[last]); th = build(H, a.lead, a.tail + longest - lh[last])
        diffs = [abs(x["start"] - y["start"]) for x, y in zip(te["segments"], th["segments"])]
        if max(diffs) <= 0.03 and abs(te["total_duration"] - th["total_duration"]) <= 0.05:
            break

    # 4. proof
    rows = [f"line {x['id']:2d}  start {x['start']:6.2f}   en {x['duration']:5.2f}s   hi {y['duration']:5.2f}s"
            f"{'  (hi x' + str(tempo[x['id']]) + ')' if tempo[x['id']] > 1 else ''}"
            f"   {'ok' if abs(x['start'] - y['start']) <= 0.03 else 'OFF %.2fs' % (y['start'] - x['start'])}"
            for x, y in zip(te["segments"], th["segments"])]
    ok = max(diffs) <= 0.03 and abs(te["total_duration"] - th["total_duration"]) <= 0.05
    rows.append(f"total en {te['total_duration']:.2f}s  hi {th['total_duration']:.2f}s")
    rows.append("SYNC OK — both voices start every line at the same moment" if ok else "SYNC FAILED")
    (P / "sync_report.txt").write_text("\n".join(rows) + "\n")
    print("\n".join(rows))
    if not ok: sys.exit(1)


if __name__ == "__main__":
    main()
