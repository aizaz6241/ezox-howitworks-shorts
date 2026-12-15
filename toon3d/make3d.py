"""Turn a 3D story (script.json with a "shot" per line) into a finished vertical Short.

    python3 make3d.py --project P --stills            # one still per shot -> P/out3d/contact.png (cheap check)
    python3 make3d.py --project P --render --font F   # all frames -> P/out/short.mp4 (voice + captions)

Timing comes from P/audio/timing.json (build_narration.py). Without it (dry run) each line gets
words/2.8 s. Each shot renders at FPS (default 12) in its own Blender process (resumable: finished shots
are skipped), then frames are motion-interpolated to 30 fps, upscaled to 1080x1920, voice + captions added.
"""
import argparse, json, math, pathlib, shutil, subprocess, sys, time

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent


def lines_of(script):
    out = []
    for t in script.get("takes", []):
        out += t["lines"]
    return out or script.get("lines", [])


def shot_times(proj, lines):
    tj = proj / "audio" / "timing.json"
    if tj.exists():
        tm = json.loads(tj.read_text())
        segs = {s["id"]: s for s in tm["segments"]}
        starts = [0.0] + [segs[l["id"]]["start"] for l in lines[1:]]
        ends = starts[1:] + [tm["total_duration"]]
        return list(zip(starts, ends)), tm["total_duration"]
    cur, res = 0.3, []
    for l in lines:
        d = max(1.6, len(l["spoken"].split()) / 2.8) + l.get("gap_after", 0.15)
        res.append((0 if not res else cur, cur + d)); cur += d
    res[-1] = (res[-1][0], cur + 0.8)
    return res, cur + 0.8


def run_shot(shot, d, nf, fps, still=False):
    d.mkdir(parents=True, exist_ok=True)
    if not still and len(list(d.glob("f_*.png"))) >= nf:
        return 0.0
    jf = d / "shot.json"; jf.write_text(json.dumps(shot))
    t0 = time.time()
    cmd = [sys.executable, str(HERE / "scene3d.py"), str(jf), str(d), str(nf), "--fps", str(fps)] + (["--still"] if still else [])
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 or "Traceback" in r.stderr + r.stdout:
        sys.exit(f"shot failed in {d}:\n{(r.stdout + r.stderr)[-2500:]}")
    return time.time() - t0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", required=True)
    ap.add_argument("--stills", action="store_true")
    ap.add_argument("--render", action="store_true")
    ap.add_argument("--fps", type=int, default=10)
    ap.add_argument("--font", default=str(REPO / "fonts" / "Poppins-ExtraBold.ttf"))
    ap.add_argument("--only", default="", help="comma list of shot numbers (1-based) to (re)render")
    ap.add_argument("--trans", type=float, default=0.35, help="seconds of smooth transition between shots (0 = hard cuts)")
    a = ap.parse_args()
    P = pathlib.Path(a.project)
    script = json.loads((P / "script.json").read_text())
    lines = lines_of(script)
    times, total = shot_times(P, lines)
    work = P / "out3d"; work.mkdir(parents=True, exist_ok=True)
    only = {int(x) for x in a.only.split(",") if x}
    style = script.get("style3d", {})

    if a.stills:
        from PIL import Image, ImageDraw
        thumbs = []
        for i, (l, (s, e)) in enumerate(zip(lines, times), 1):
            if only and i not in only:
                continue
            shot = {**style, **l["shot"]}
            nf = max(2, round((e - s) * a.fps))
            d = work / f"still{i:02d}"
            if d.exists():
                shutil.rmtree(d)
            dt = run_shot(shot, d, nf, a.fps, still=True)
            mids = sorted(d.glob("still_*.png"))
            thumbs.append((i, mids[len(mids) // 2]))
            print(f"shot {i}: {e - s:.1f}s, {nf} frames, still {dt:.0f}s", flush=True)
        tw, th = 216, 384
        cols = 5; rows = math.ceil(len(thumbs) / cols)
        sheet = Image.new("RGB", (cols * tw, rows * (th + 26)), (20, 20, 24))
        dr = ImageDraw.Draw(sheet)
        for k, (i, p) in enumerate(thumbs):
            x, y = (k % cols) * tw, (k // cols) * (th + 26)
            sheet.paste(Image.open(p).convert("RGB").resize((tw, th)), (x, y + 26))
            dr.text((x + 6, y + 6), f"{i}: {lines[i - 1]['spoken'][:30]}", fill=(255, 226, 26))
        sheet.save(work / "contact.png")
        print("contact sheet:", work / "contact.png")
        return

    if a.render:
        n, t_all = 0, time.time()
        T = max(0.0, a.trans)
        # each shot except the last renders T seconds longer: those extra frames are what the next shot
        # dissolves over, so every shot still STARTS exactly on its voice line (sync is unchanged)
        ext = [T if i < len(lines) - 1 else 0.0 for i in range(len(lines))]
        nfs = [max(2, round((e - s + x) * a.fps)) for (s, e), x in zip(times, ext)]
        total_frames = sum(nfs)
        clips = []
        for i, (l, (s, e)) in enumerate(zip(lines, times), 1):
            shot = {**style, **l["shot"], "seed": i}
            nf = nfs[i - 1]
            d = work / f"shot{i:02d}"
            if only and i in only and d.exists():
                shutil.rmtree(d)
            dt = run_shot(shot, d, nf, a.fps)
            n += nf
            # per-shot clip: motion interpolation INSIDE the shot only (no smearing across cuts),
            # exact length, upscaled + gently sharpened
            dur = e - s + ext[i - 1]
            clip = work / f"clip{i:02d}.mp4"
            seq = work / f"seq{i:02d}"
            if seq.exists():
                shutil.rmtree(seq)
            seq.mkdir()
            for k, f in enumerate(sorted(d.glob("f_*.png"))[:nf]):
                (seq / f"{k + 1:05d}.png").symlink_to(f.resolve())
            vf = ("minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,fps=30,"
                  f"tpad=stop_mode=clone:stop_duration=1,trim=duration={dur:.4f},setpts=PTS-STARTPTS,"
                  "scale=1080:1920:flags=lanczos,cas=strength=0.45,format=yuv420p")
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(a.fps), "-i", str(seq / "%05d.png"),
                            "-vf", vf, "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                            str(clip)], check=True)
            clips.append(clip)
            print(f"shot {i}/{len(lines)} done ({nf} frames, {dt:.0f}s) — {n}/{total_frames} frames, "
                  f"{(time.time() - t_all) / 60:.1f} min", flush=True)
        out = P / "out"; out.mkdir(exist_ok=True)
        silent = work / "silent.mp4"
        # smooth transitions between shots (xfade), timed so shot k+1 begins exactly at its line start
        XF = {"fade": "fade", "dissolve": "dissolve", "zoom": "zoomin", "slide": "smoothleft",
              "slideup": "smoothup", "blur": "hblur", "circle": "circleopen", "white": "fadewhite", "black": "fadeblack", "cut": "fade"}
        inputs, fc, last = [], [], "[0:v]"
        for c in clips:
            inputs += ["-i", str(c)]
        for k in range(1, len(clips)):
            nxt = lines[k]["shot"]
            name = nxt.get("trans") or ("white" if nxt.get("cam", {}).get("move") == "punch" else "fade")
            d_t = 0.04 if name == "cut" or T == 0 else T
            off = times[k][0]
            tag = f"[x{k}]"
            fc.append(f"{last}[{k}:v]xfade=transition={XF.get(name, 'fade')}:duration={d_t:.3f}:offset={off:.4f}{tag}")
            last = tag
        # grade: a touch more colour + soft vignette = cleaner, more "film" look. No fade-in from black:
        # frame 1 must already show the hero (it is the swipe-stopper and the loop point).
        fc.append(f"{last}eq=saturation=1.06,vignette=angle=PI/6,format=yuv420p[v]")
        subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(fc), "-map", "[v]",
                        "-t", f"{total:.4f}", "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                        "-pix_fmt", "yuv420p", str(silent)], check=True)
        voice = P / "audio" / "narration.m4a"
        withaudio = work / "with_audio.mp4"
        if voice.exists():
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(silent), "-i", str(voice), "-map", "0:v", "-map", "1:a",
                            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(withaudio)], check=True)
        else:
            shutil.copy(silent, withaudio)
        final = out / "short.mp4"
        wt = P / "audio" / "word_times.json"
        if voice.exists() and wt.exists() and pathlib.Path(a.font).exists():
            subprocess.run([sys.executable, str(REPO / "tools" / "en_captions.py"), "--project", str(P), "--font", a.font,
                            "--video", str(withaudio), "--out", str(final)], check=True)
        else:
            shutil.copy(withaudio, final)
        print("done:", final, f"({(time.time() - t_all) / 60:.1f} min)")
        # Hindi version (TikTok/Instagram): the SAME picture, Hindi narration + Roman Hindi captions.
        # tools/dual_sync.py already put both voices on the same line starts; check it again here.
        H = P / "hi"
        if (H / "audio/narration.m4a").exists() and (H / "audio/timing.json").exists():
            th = json.loads((H / "audio/timing.json").read_text())
            te = json.loads((P / "audio/timing.json").read_text())
            off = max(abs(x["start"] - y["start"]) for x, y in zip(te["segments"], th["segments"]))
            if off > 0.05 or len(te["segments"]) != len(th["segments"]):
                print(f"Hindi NOT made: its lines are {off:.2f}s off the picture (run tools/dual_sync.py)"); return
            hwa = work / "with_audio_hi.mp4"
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(silent), "-i", str(H / "audio/narration.m4a"), "-map", "0:v", "-map", "1:a",
                            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(hwa)], check=True)
            fh = out / "short_hi.mp4"
            if (H / "audio/word_times.json").exists() and pathlib.Path(a.font).exists():
                subprocess.run([sys.executable, str(REPO / "tools" / "en_captions.py"), "--project", str(H), "--font", a.font,
                                "--video", str(hwa), "--out", str(fh)], check=True)
            else:
                shutil.copy(hwa, fh)
            print("done (hindi):", fh, f"— line starts match English within {off:.2f}s")


if __name__ == "__main__":
    main()
