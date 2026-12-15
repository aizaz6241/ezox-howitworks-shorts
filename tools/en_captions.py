"""Burn bold English word-by-word captions (Shorts style) onto a rendered vertical Short.

    python3 en_captions.py --project <dir> --font Poppins-ExtraBold.ttf --video in.mp4 --out out.mp4

Needs audio/timing.json (build_narration.py) and audio/word_times.json (tts_eleven.py).
Each line is shown in chunks of up to 3 words, UPPERCASE, white with a thick black outline; the word being
spoken right now turns yellow and pops slightly bigger. Every line is white; only the word being spoken is yellow.
Also writes <out>.srt (one cue per chunk).
"""
import argparse, json, pathlib, re, subprocess, sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
YELLOW, WHITE, INK = (255, 214, 46), (255, 255, 255), (12, 12, 16)
norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower())


def chunks(words, n=3):
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= n or re.search(r"[,.!?;:…—]$", w):
            out.append(cur); cur = []
    if cur: out.append(cur)
    merged = []
    for c in out:                       # never leave one lonely word on screen if it can join its neighbour
        if len(c) == 1 and merged and len(merged[-1]) <= 3 and not re.search(r"[.!?…]$", merged[-1][-1]):
            merged[-1] = merged[-1] + c
        else:
            merged.append(c)
    return merged


def render(words, active, font_path, base, max_w=W - 140):
    size = 92
    while True:
        f = ImageFont.truetype(font_path, size); fa = ImageFont.truetype(font_path, int(size * 1.12))
        space = f.getlength(" ")
        widths = [(fa if i == active else f).getlength(w) for i, w in enumerate(words)]
        total = sum(widths) + space * (len(words) - 1)
        if total <= max_w or size <= 60: break
        size -= 4
    im = Image.new("RGBA", (W, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x = (W - total) / 2
    for i, w in enumerate(words):
        ff = fa if i == active else f
        col = YELLOW if i == active else base
        d.text((x + 5, 136), w, font=ff, fill=(0, 0, 0, 140), anchor="ls", stroke_width=12, stroke_fill=(0, 0, 0, 140))
        d.text((x, 130), w, font=ff, fill=col, anchor="ls", stroke_width=10, stroke_fill=INK)
        x += widths[i] + space
    return im


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", required=True); ap.add_argument("--font", required=True)
    ap.add_argument("--video", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--y", type=int, default=1240)
    a = ap.parse_args()
    proj = pathlib.Path(a.project)
    timing = json.load(open(proj / "audio/timing.json"))
    wt = json.load(open(proj / "audio/word_times.json"))
    ev, cues = [], []          # ev: (start, end, words, active_index, is_hook)
    first_id = timing["segments"][0]["id"]
    for seg in timing["segments"]:
        L, E = seg["start"], seg["end"]
        words = re.sub(r"\[[^\]]*\]", " ", seg["vo"]).split()      # [audio tags] are acted, never captioned
        toks = wt.get(str(seg["id"]), [])
        # word start times: match tokens in order, fall back to letter share
        times, ti = [], 0
        total = max(1, sum(len(norm(w)) or 1 for w in words)); acc = 0
        for w in words:
            guess = L + (E - L) * acc / total; hit = None
            for j in range(ti, min(len(toks), ti + 4)):
                if norm(toks[j]["w"]) == norm(w):
                    hit = L + toks[j]["t"]; ti = j + 1; break
            times.append(hit if hit is not None and abs(hit - guess) < 1.5 else guess)
            acc += len(norm(w)) or 1
        times = [max(times[i - 1] + 0.05, t) if i else t for i, t in enumerate(times)]
        k = 0
        for ch in chunks([w.upper() for w in words]):
            idx = list(range(k, k + len(ch))); k += len(ch)
            c_end = times[idx[-1] + 1] if idx[-1] + 1 < len(times) else max(E + 0.15, times[idx[-1]] + 0.7)
            cues.append((times[idx[0]], c_end, " ".join(ch)))
            for n, wi in enumerate(idx):
                s = times[wi]; e = times[wi + 1] if wi + 1 < len(times) else max(E + 0.15, s + 0.7)
                ev.append([s, e, ch, n, seg["id"] == first_id])
    ev.sort(key=lambda x: x[0])
    for i in range(len(ev) - 1):
        ev[i][1] = min(ev[i][1], ev[i + 1][0])
    capdir = proj / "out/caps_en"; capdir.mkdir(parents=True, exist_ok=True)
    for i, (s, e, words, act, hook) in enumerate(ev):
        render(words, act, a.font, WHITE).save(capdir / f"c{i:03d}.png")
    # overlay in batches (ffmpeg dislikes hundreds of inputs at once)
    src, tmpfiles, B = a.video, [], 40
    for b0 in range(0, len(ev), B):
        batch = list(range(b0, min(len(ev), b0 + B)))
        inputs, chain, last = ["-i", src], [], "0:v"
        for n, i in enumerate(batch):
            s, e = ev[i][0], ev[i][1]
            inputs += ["-i", str(capdir / f"c{i:03d}.png")]
            chain.append(f"[{last}][{n + 1}:v]overlay=0:{a.y}:enable='between(t,{max(0, s):.3f},{max(0, e - 0.001):.3f})'[v{n}]")
            last = f"v{n}"
        final = b0 + B >= len(ev)
        out = a.out + ".tmp.mp4" if final else str(capdir / f"pass{b0}.mp4")
        crf = "20" if final else "14"
        r = subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(chain), "-map", f"[{last}]",
                            "-map", "0:a", "-c:v", "libx264", "-crf", crf, "-preset", "veryfast", "-pix_fmt", "yuv420p",
                            "-c:a", "copy", "-movflags", "+faststart", out])
        if r.returncode: sys.exit(r.returncode)
        src = out; tmpfiles.append(out)
    pathlib.Path(tmpfiles[-1]).rename(a.out)
    for t in tmpfiles[:-1]: pathlib.Path(t).unlink(missing_ok=True)

    def st(x):
        ms = int(round(max(0, x) * 1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
    pathlib.Path(a.out).with_suffix(".srt").write_text(
        "\n".join(f"{i+1}\n{st(s)} --> {st(e)}\n{x}\n" for i, (s, e, x) in enumerate(cues)), encoding="utf8")
    print(f"captions: {len(cues)} chunks, {len(ev)} word states -> {a.out}")


if __name__ == "__main__":
    main()
