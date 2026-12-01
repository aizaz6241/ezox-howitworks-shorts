"""TOON engine — renders a hand-inked cartoon Short from a story module.

    python3 toon/engine.py --story <dir with story.py> --project <voice project dir or ''> --stills 1,5,9
    python3 toon/engine.py --story <dir> --project <P> --render --out out/short.mp4 [--workers 2]

A story module (story.py) provides:
    DUR (seconds, ignored when the voice project sets the length)
    build_assets(A)      -> rasterise every layer/part PNG into folder A (use kit.raster; skip if file exists)
    setup(L, T)          -> optional: precompute blurred layers etc. T = Timeline (word times)
    compose(t, L, T, E)  -> return an RGB PIL frame (world only, no finish, no captions). E = this module.
Captions come from the voice word times (3 words max per chunk, yellow, timed to speech) or from story.CAPS.
"""
import argparse, importlib.util, json, math, os, pathlib, re, subprocess, sys
import numpy as np
from PIL import Image, ImageFilter, ImageFont, ImageDraw

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit  # noqa

FW, FH, FPS = 1080, 1920, 30
FONT_PATH = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"


# ------------------------------------------------------------ motion helpers
def smooth(u):
    u = min(max(u, 0), 1); return u * u * (3 - 2 * u)


def spring(tau, k=9.0, w=16.0):
    """0 -> 1 with overshoot. tau = seconds since the snap."""
    if tau <= 0: return 0.0
    return 1 - math.exp(-tau * k) * math.cos(tau * w)


def lerp(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(a, b))


def rot(v, deg):
    th = math.radians(deg); c, s = math.cos(th), math.sin(th)
    return (v[0] * c - v[1] * s, v[0] * s + v[1] * c)


def clamp_cam(cam, bounds):
    """bounds = (x0,y0,x1,y1) world rect of the set: the frame never shows past it."""
    cx, cy, z = cam
    hw, hh = FW / 2 / z, FH / 2 / z
    cx = min(max(cx, bounds[0] + hw + 2), bounds[2] - hw - 2)
    cy = min(max(cy, bounds[1] + hh + 2), bounds[3] - hh - 2)
    return cx, cy, z


# ------------------------------------------------------------ compositing
def layer_affine(cam, d, r, origin=(100, 100), anchor=(700, 1150)):
    """Set layer at depth d (1 = character plane, <1 far, >1 foreground); r = raster px per world unit;
    origin = world offset of the canvas (canvas px = r*(world+origin)); anchor = world point parallax pivots on."""
    cx, cy, z = cam
    zd = 1 + (z - 1) * d
    cxd = anchor[0] + (cx - anchor[0]) * d
    cyd = anchor[1] + (cy - anchor[1]) * d
    a = r / zd
    return (a, 0, r * (cxd - FW / 2 / zd + origin[0]), 0, a, r * (cyd - FH / 2 / zd + origin[1]))


def put(frame, img, aff, alpha=1.0):
    t = img.transform((FW, FH), Image.AFFINE, aff, resample=Image.BICUBIC)
    if alpha < 0.999:
        a = np.asarray(t).copy(); a[..., 3] = (a[..., 3] * max(alpha, 0)).astype(np.uint8); t = Image.fromarray(a)
    frame.alpha_composite(t)


def put_layer(frame, L, name, cam, d, r, dof=0.0, **kw):
    """Draw a set layer; dof 0..1 crossfades to its pre-blurred twin L[name+'_blur'] (out-of-focus behind close-ups)."""
    aff = layer_affine(cam, d, r, **kw)
    if dof <= 0 or name + "_blur" not in L: put(frame, L[name], aff)
    elif dof >= 1: put(frame, L[name + "_blur"], aff)
    else:
        put(frame, L[name], aff); put(frame, L[name + "_blur"], aff, dof)


def part_affine(cam, P, Wp, theta_deg, s, res=2.0):
    """Rig part: pivot P (image px) placed at world point Wp, rotated theta (deg, clockwise), scale s.
    res = image px per world unit (cast parts are drawn at 2x)."""
    cx, cy, z = cam
    th = math.radians(theta_deg)
    c, si = math.cos(-th), math.sin(-th)
    R = np.array([[c, -si], [si, c]])
    M = (res / (s * z)) * R
    off = np.array(P) - M @ np.array([FW / 2, FH / 2]) + (res / s) * R @ (np.array([cx, cy]) - np.array(Wp))
    return (M[0, 0], M[0, 1], off[0], M[1, 0], M[1, 1], off[1])


def sprite(frame, img, cam, d, wx, wy, wscale, theta=0, alpha=1.0, anchor=(700, 1150)):
    """Sprite centred at world (wx,wy) on a depth-d layer; wscale = world units per sprite px."""
    cx, cy, z = cam
    zd = 1 + (z - 1) * d
    cxd = anchor[0] + (cx - anchor[0]) * d; cyd = anchor[1] + (cy - anchor[1]) * d
    aff = part_affine((cxd, cyd, zd), (img.width / 2, img.height / 2), (wx, wy), theta, wscale, res=1.0)
    put(frame, img, aff, alpha)


def whip(img, amount, horizontal=True):
    """Blur-whip between locations: directional smear, amount 0..1 (use over 4-6 frames)."""
    if amount <= 0.01: return img
    n = int(6 + amount * 60)
    a = np.asarray(img, np.float32)
    acc = np.zeros_like(a)
    for k in range(-3, 4):
        sh = int(k * n / 3)
        acc += np.roll(a, sh, axis=1 if horizontal else 0)
    return Image.fromarray(np.clip(acc / 7, 0, 255).astype(np.uint8))


def load_assets(A):
    L = {}
    for f in sorted(os.listdir(A)):
        if f.endswith(".png"):
            L[f[:-4]] = Image.open(f"{A}/{f}").convert("RGBA")
    return L


def blurred(img, r=7):
    return img.filter(ImageFilter.GaussianBlur(r))


# ------------------------------------------------------------ old-cartoon finish (whole frame)
def _lowfreq(seed):
    r = np.random.default_rng(seed).random((24, 14)).astype(np.float32)
    im = Image.fromarray((r * 255).astype(np.uint8)).resize((FW, FH), Image.BICUBIC).filter(ImageFilter.GaussianBlur(40))
    return np.asarray(im, np.float32) / 255 - 0.5


_MOT = None; _VIG = None


def finish(img, t, frame_no):
    global _MOT, _VIG
    if _MOT is None:
        _MOT = [_lowfreq(s) for s in (1, 2, 3)]
        yy, xx = np.mgrid[0:FH, 0:FW].astype(np.float32)
        v = 1 - 0.32 * (((xx - FW / 2) / (FW * 0.75)) ** 2 + ((yy - FH / 2) / (FH * 0.72)) ** 2)
        _VIG = np.clip(v, 0.55, 1)[..., None]
    img = img.filter(ImageFilter.GaussianBlur(0.8)).filter(ImageFilter.UnsharpMask(radius=5, percent=60, threshold=0))
    Y, Cb, Cr = img.convert("YCbCr").split()
    Cb = Cb.filter(ImageFilter.GaussianBlur(2.2)).transform(Cb.size, Image.AFFINE, (1, 0, -2, 0, 1, 0))
    Cr = Cr.filter(ImageFilter.GaussianBlur(2.2)).transform(Cr.size, Image.AFFINE, (1, 0, 2, 0, 1, 1))
    a = np.asarray(Image.merge("YCbCr", (Y, Cb, Cr)).convert("RGB"), np.float32)
    ph = t * 0.25
    m = _MOT[0] * math.cos(ph) + _MOT[1] * math.sin(ph) + 0.5 * _MOT[2]
    a *= (1 + 0.07 * m)[..., None]
    bright = np.clip(a.mean(2) - 175, 0, 255)
    bl = np.asarray(Image.fromarray(bright.astype(np.uint8)).filter(ImageFilter.GaussianBlur(22)), np.float32)
    a += bl[..., None] * np.array([0.55, 0.42, 0.28], np.float32)
    a *= np.array([1.03, 1.0, 0.94], np.float32)
    lift = np.array([30, 17, 11], np.float32)
    a = lift + a * (1 - lift / 255)
    a *= _VIG
    a += np.random.default_rng(frame_no).normal(0, 4.0, (FH, FW)).astype(np.float32)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


# ------------------------------------------------------------ voice timeline + captions
class Timeline:
    """Word times from the voice project (audio/timing.json + audio/word_times.json)."""

    def __init__(self, project=None, dur=None):
        self.words = []          # [(word, t_global)]
        self.dur = dur
        self.lines = {}          # id -> (start, end)
        if project and (pathlib.Path(project) / "audio/timing.json").exists():
            P = pathlib.Path(project)
            tm = json.loads((P / "audio/timing.json").read_text())
            wt = json.loads((P / "audio/word_times.json").read_text())
            tempo = tm.get("tempo", 1.0) or 1.0
            self.dur = tm["total_duration"]
            for seg in tm["segments"]:
                self.lines[seg["id"]] = (seg["start"], seg["end"])
                for w in wt.get(str(seg["id"]), []):
                    self.words.append((w["w"], seg["start"] + w["t"] / tempo))
            self.words.sort(key=lambda x: x[1])

    def W(self, line_id, word=None, nth=0):
        """Time a word is spoken (line id, word as spoken). Falls back to the line start."""
        st, en = self.lines.get(line_id, (0, 0))
        if word is None: return st
        norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower())
        hits = [t for w, t in self.words if st - 0.01 <= t <= en + 0.01 and norm(w) == norm(word)]
        return hits[nth] if len(hits) > nth else st

    def caps(self, n=3):
        """Caption chunks [(t0, t1, TEXT)] of 1-3 words timed to the voice."""
        out, cur = [], []
        for i, (w, t) in enumerate(self.words):
            cur.append((w, t))
            if len(cur) >= n or re.search(r"[,.!?;:…—]$", w):
                out.append(cur); cur = []
        if cur: out.append(cur)
        res = []
        for i, c in enumerate(out):
            t0 = c[0][1]
            t1 = out[i + 1][0][1] if i + 1 < len(out) else min(t0 + 1.6, self.dur or t0 + 1.6)
            t1 = min(t1, c[-1][1] + 1.2)
            res.append((t0, t1, " ".join(w for w, _ in c).upper()))
        return res


_font = {}


def font(size):
    if size not in _font:
        f = ImageFont.truetype(FONT_PATH, size)
        try: f.set_variation_by_name("Black")
        except Exception: pass
        _font[size] = f
    return _font[size]


def caption(img, t, caps, y=1430):
    """Bold yellow (#ffe21a) caption with dark outline, lower middle; dim for 3 frames, then full + small pop."""
    for a, b, txt in caps:
        if a <= t < b:
            fi = int((t - a) * FPS)
            alpha = 0.45 if fi < 3 else 1.0
            pop = 1.0 + (0.08 * (1 - spring(t - a - 0.1, 14, 25)) if fi >= 3 else 0)
            size = int(104 * pop)
            d0 = ImageDraw.Draw(img)
            while d0.textlength(txt, font=font(size)) > FW - 120 and size > 60: size -= 4
            f = font(size)
            layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
            d = ImageDraw.Draw(layer)
            w = d.textlength(txt, font=f)
            x = (FW - w) / 2
            d.text((x + 5, y + 9), txt, font=f, fill=(23, 11, 8, 170), stroke_width=13, stroke_fill=(23, 11, 8, 170))
            d.text((x, y), txt, font=f, fill=(255, 226, 26, 255), stroke_width=12, stroke_fill=(23, 11, 8, 255))
            if alpha < 1:
                arr = np.asarray(layer).copy(); arr[..., 3] = (arr[..., 3] * alpha).astype(np.uint8); layer = Image.fromarray(arr)
            base = img.convert("RGBA"); base.alpha_composite(layer)
            return base.convert("RGB")
    return img


# ------------------------------------------------------------ driver
def load_story(story_dir):
    sd = str(pathlib.Path(story_dir).resolve())
    sys.path.insert(0, sd)
    spec = importlib.util.spec_from_file_location("story", f"{sd}/story.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


class Ctx:
    def __init__(self, story_dir, project):
        self.S = load_story(story_dir)
        self.A = f"{story_dir}/assets"; os.makedirs(self.A, exist_ok=True)
        self.S.build_assets(self.A)
        self.L = load_assets(self.A)
        self.T = Timeline(project, getattr(self.S, "DUR", 10.0))
        if hasattr(self.S, "setup"): self.S.setup(self.L, self.T)
        self.caps = getattr(self.S, "CAPS", None) or self.T.caps()

    def frame(self, i):
        t = i / FPS
        img = self.S.compose(t, self.L, self.T, sys.modules[__name__])
        return caption(finish(img, t, i), t, self.caps)


def _worker(args):
    story_dir, project, a, b, out = args
    C = Ctx(story_dir, project)
    tmp = out[:-4] + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{FW}x{FH}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(a, b):
        p.stdin.write(C.frame(i).tobytes())
        if (i - a) % 150 == 0: print(f"[{a}-{b}] {i}", flush=True)
    p.stdin.close()
    if p.wait() != 0: raise RuntimeError("ffmpeg failed on " + out)
    os.replace(tmp, out)
    return out


def render(story_dir, project, out, workers=2, audio=None):
    from multiprocessing import Pool
    C = Ctx(story_dir, project)            # builds assets once, before the workers start
    n = int(round(C.T.dur * FPS))
    parts_dir = pathlib.Path(out).resolve().parent / "parts"; parts_dir.mkdir(parents=True, exist_ok=True)
    k = max(1, workers * 2)
    cuts = [round(n * j / k) for j in range(k + 1)]
    jobs = [(story_dir, project, cuts[j], cuts[j + 1], str(parts_dir / f"p{j:02d}.mp4")) for j in range(k)]
    jobs = [j for j in jobs if not os.path.exists(j[4])]   # resume: finished parts are kept
    with Pool(workers) as pool:
        pool.map(_worker, jobs)
    lst = parts_dir / "list.txt"
    lst.write_text("".join(f"file '{parts_dir}/p{j:02d}.mp4'\n" for j in range(k)))
    silent = str(parts_dir / "silent.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", silent], check=True)
    if audio:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", silent, "-i", audio, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    else:
        os.replace(silent, out)
    print("wrote", out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--story", required=True)
    ap.add_argument("--project", default="")
    ap.add_argument("--stills", default="")
    ap.add_argument("--render", action="store_true")
    ap.add_argument("--out", default="")
    ap.add_argument("--audio", default="")
    ap.add_argument("--workers", type=int, default=2)
    a = ap.parse_args()
    if a.render:
        render(a.story, a.project or None, a.out, a.workers, a.audio or None)
    else:
        C = Ctx(a.story, a.project or None)
        ts = [float(x) for x in a.stills.split(",")] if a.stills else [C.T.dur * k / 5 for k in range(5)]
        ims = []
        od = pathlib.Path(a.out or f"{a.story}/stills"); od.mkdir(parents=True, exist_ok=True)
        for t in ts:
            im = C.frame(int(t * FPS)); im.save(od / f"still_{t:05.1f}.png"); ims.append(im)
        sheet = Image.new("RGB", (len(ims) * 360, 640))
        for i, im in enumerate(ims): sheet.paste(im.resize((360, 640)), (i * 360, 0))
        sheet.save(od / "contact.png"); print("contact sheet:", od / "contact.png")
