"""'Their Cure for a Dancing Plague? More Dancing' — Strasbourg, 1518. Every beat timed to the voice with T.W()."""
import math, os
import numpy as np
from PIL import Image, ImageOps, ImageFilter, ImageDraw
import kit, cast, sets

DUR = 69.36
SET_Z = 1.5
B = (-100, -100, 1500, 2400)

TRO_EX = ["neutral", "blink", "joy", "shock", "grief", "anger", "daze"]
DOC_EX = ["neutral", "blink", "smug", "joy", "shock", "anger"]
MAY_EX = ["neutral", "blink", "shock", "anger"]


# ------------------------------------------------------------------ assets
def build_assets(A):
    def need(n): return not os.path.exists(f"{A}/{n}.png")
    for name in ["st_sky", "st_back", "st_mid", "st_fg", "ch_back", "ch_mid", "ch_shaft", "sq_back", "sq_fg", "hl_sky", "hl_back", "hl_mid", "hl_fg"]:
        if need(name):
            kit.SHARP[0] = True; kit.raster(getattr(sets, name)(), f"{A}/{name}.png", SET_Z); kit.SHARP[0] = False
    for f, pre, exs in [(cast.tro_head, "th_", TRO_EX), (cast.doc_head, "dh_", DOC_EX), (cast.may_head, "mh_", MAY_EX)]:
        for e in exs:
            if need(pre + e): kit.raster(kit.svg(1000, 1000, f(e)), f"{A}/{pre}{e}.png")
    parts = [("tro_a", lambda: cast.tro_body("a")), ("tro_b", lambda: cast.tro_body("b")), ("tro_c", lambda: cast.tro_body("c")),
             ("tro_up", cast.tro_arm_up), ("tro_out", cast.tro_arm_out), ("tro_hang", cast.tro_arm_hang),
             ("doc_body", cast.doc_body), ("doc_belly", cast.doc_arm_belly), ("doc_finger", cast.doc_arm_finger), ("doc_flask", cast.doc_arm_flask),
             ("may_body", cast.may_body)]
    for name, fn in parts:
        if need(name): kit.raster(kit.svg(1200, 2000, fn()), f"{A}/{name}.png")
    sprites = [("chron", cast.chronicle), ("shoes", cast.red_shoes), ("decree", cast.decree), ("wagon", cast.wagon), ("wheel", cast.wheel),
               ("stage", cast.stage), ("sun", cast.sun), ("moon", cast.moon)]
    sprites += [(f"nb{v}_{p}", (lambda v=v, p=p: cast.neighbour(v, p))) for v in range(4) for p in (0, 1)]
    sprites += [(f"mu_{k}{f}", (lambda k=k, f=f: cast.musician(k, f))) for k in ("drum", "pipe", "fiddle") for f in (0, 1)]
    sprites += [(f"plank{i}", (lambda i=i: cast.plank(4200 + i * 9))) for i in range(3)]
    sprites += [(f"note{i}", (lambda i=i: cast.note(4300 + i * 7, i % 2))) for i in range(2)]
    sprites += [(f"bird{w}", (lambda w=w: cast.bird(w))) for w in (0, 1)]
    sprites += [(f"dust{i}", (lambda i=i: cast.dust(4400 + i * 7))) for i in range(3)]
    for name, fn in sprites:
        if need(name): kit.raster(fn(), f"{A}/{name}.png")


TT = None


def setup(L, T):
    from engine import blurred
    for k in ["st_sky", "st_back", "st_mid", "ch_back", "sq_back", "hl_sky", "hl_back", "hl_mid"]:
        L[k + "_blur"] = blurred(L[k], 8)
    for k in ["tro_a", "tro_b", "tro_c", "tro_up", "tro_out", "tro_hang", "doc_body", "doc_belly", "doc_finger", "doc_flask", "may_body"] + \
             ["th_" + e for e in TRO_EX] + ["dh_" + e for e in DOC_EX] + ["mh_" + e for e in MAY_EX] + \
             [f"nb{v}_{p}" for v in range(4) for p in (0, 1)]:
        L[k + "_F"] = ImageOps.mirror(L[k])
    g = Image.new("RGBA", (400, 400), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((80, 80, 320, 320), fill=(232, 177, 60, 130))
    L["glow"] = g.filter(ImageFilter.GaussianBlur(45))
    global TT
    TT = T


def W(i, w=None, n=0):
    return TT.W(i, w, n)


# ------------------------------------------------------------------ helpers
def kick(tau, amp, k=7.0, w=18.0):
    if tau <= 0: return 0.0
    return amp * math.exp(-tau * k) * math.sin(tau * w)


def ease(u):
    u = min(max(u, 0), 1); return u * u * (3 - 2 * u)


def sp1(E, tau, k=9, w=15):
    return min(E.spring(tau, k, w), 1.1) if tau > 0 else 0.0


TRO = dict(body="tro_", head="th_", bp=(600, 1960), neck=(540, 520), hp=(500, 900), sh=(640, 590))
DOC = dict(body="doc_body", head="dh_", bp=(600, 1960), neck=(560, 500), hp=(500, 900), sh=(790, 600))
MAY = dict(body="may_body", head="mh_", bp=(600, 1960), neck=(560, 980), hp=(500, 900), sh=(560, 1000))


def expr_at(t, seq, phase=0.0, period=2.6):
    e, tc = seq[0][1], -9
    for tt, ee in seq:
        if t >= tt: e, tc = ee, tt
    if e in ("neutral", "smug", "anger", "grief", "daze") and (t + phase) % period < 0.1 and t - tc > 0.4:
        return "blink", tc
    return e, tc


def draw_char(frame, L, cam, E, C, feet, s, expr, arm, flip=False, sway=0.0, head_ang=0.0, arm_rot=0.0,
              bob=0.0, breath=1.0, body=None, head_off=(0, 0)):
    sfx = "_F" if flip else ""
    fx = -1 if flip else 1
    P = lambda p, w: (w - p[0], p[1]) if flip else p
    th = sway * fx
    bimg = L[(body or C["body"]) + sfx]
    E.put(frame, bimg, E.part_affine(cam, P(C["bp"], 1200), (feet[0], feet[1] + bob * 0.25), th, s * breath))
    nv = E.rot(((C["neck"][0] - C["bp"][0]) / 2 * s * breath * fx, (C["neck"][1] - C["bp"][1]) / 2 * s * breath), th)
    hw = (feet[0] + nv[0] + head_off[0] * fx, feet[1] + nv[1] + bob + head_off[1])
    if arm:
        sv = E.rot(((C["sh"][0] - C["bp"][0]) / 2 * s * breath * fx, (C["sh"][1] - C["bp"][1]) / 2 * s * breath), th)
        aw = (feet[0] + sv[0], feet[1] + sv[1] + bob * 0.6)
    E.put(frame, L[C["head"] + expr + sfx], E.part_affine(cam, P(C["hp"], 1000), hw, th + head_ang * fx, s))
    if arm:
        E.put(frame, L[arm + sfx], E.part_affine(cam, P(C["sh"], 1200), aw, th + arm_rot * fx, s * breath))


def breath_of(t, k=0.0):
    return 1 + 0.006 * math.sin(2 * math.pi * t / 2.4 + k)


BEAT = 0.42


def dance(t, energy=1.0, k0=0.0):
    """Troffea's jig: pose snaps every beat with overshoot, hop, flailing arms."""
    b = (t + k0) / BEAT
    k = int(math.floor(b)); u = b - k
    tau = u * BEAT
    sgn = 1 if k % 2 == 0 else -1
    snap = 2 * min(1 - math.exp(-tau * 14) * math.cos(tau * 22), 1.15) - 1
    st = {}
    st["body"] = "tro_a" if k % 2 == 0 else "tro_b"
    st["arm"] = "tro_up" if (k // 2) % 2 == 0 else "tro_out"
    st["sway"] = energy * 6 * sgn * snap
    st["bob"] = -energy * 34 * abs(math.sin(math.pi * u))
    st["head_ang"] = -st["sway"] * 0.9 + 3 * math.sin(t * 4.3)
    st["arm_rot"] = energy * (14 * math.sin(math.pi * u) * sgn - 4)
    return st


def troffea(frame, L, cam, E, t, x, expr, energy=1.0, flip=False, s=1.0, k0=0.0, still=False, head_ang=0.0, bob=0.0, y=1990, arm=None):
    if still or energy <= 0:
        draw_char(frame, L, cam, E, TRO, (x, y), s, expr, arm or "tro_hang", flip=flip, sway=0.6 * math.sin(t * 0.9),
                  head_ang=head_ang + 1.5 * math.sin(t * 1.3), arm_rot=1.5 * math.sin(t * 1.1), bob=bob, breath=breath_of(t), body="tro_c")
        return
    st = dance(t, energy, k0)
    draw_char(frame, L, cam, E, TRO, (x, y), s, expr, arm or st["arm"], flip=flip, sway=st["sway"], head_ang=st["head_ang"] + head_ang,
              arm_rot=st["arm_rot"], bob=st["bob"] + bob, breath=breath_of(t), body=st["body"])
    if st["bob"] > -3:      # dust puffs where the clogs land
        dust_at(frame, L, cam, E, t, x + 60 * s, y - 10, s)


def dust_at(frame, L, cam, E, t, x, y, s=1.0):
    ph = (t / BEAT) % 1
    for i in range(2):
        E.sprite(frame, L[f"dust{(int(t / BEAT) + i) % 3}"], cam, 1.0, x + (i * 2 - 1) * 70 * s * (1 + ph), y - 20 * ph, 0.6 * s * (0.8 + ph), alpha=0.7 * (1 - ph))


def doc(frame, L, cam, E, t, x, expr, arm="doc_belly", flip=False, head_ang=0.0, arm_rot=0.0, bob=0.0, s=1.05):
    draw_char(frame, L, cam, E, DOC, (x, 1990), s, expr, arm, flip=flip, sway=0.5 * math.sin(t * 0.7 + 1),
              head_ang=head_ang + 1.2 * math.sin(t * 1.2), arm_rot=arm_rot + 1.2 * math.sin(t * 1.5), bob=bob, breath=breath_of(t, 1))


def mayor(frame, L, cam, E, t, x, expr, flip=False, head_ang=0.0, bob=0.0, s=1.0, sway=0.0):
    draw_char(frame, L, cam, E, MAY, (x, 1990), s, expr, None, flip=flip, sway=sway + 0.6 * math.sin(t * 1.1),
              head_ang=head_ang + 1.5 * math.sin(t * 1.6), bob=bob, breath=breath_of(t, 2))


def neighbour(frame, L, cam, E, t, v, x, y=1990, sc=0.75, dancing=True, flip=False, d=1.0, k0=0.0, alpha=1.0):
    b = (t + k0) / BEAT
    k = int(math.floor(b)); u = b - k
    p = k % 2 if dancing else 0
    hop = -abs(math.sin(math.pi * u)) * 26 * dancing
    rot = (5 * (1 if p else -1) * dancing) + 1.5 * math.sin(t * 1.3 + v)
    img = L[f"nb{v}_{p}" + ("_F" if flip else "")]
    E.sprite(frame, img, cam, d, x, y - 650 * sc + hop, sc, theta=rot, alpha=alpha)


def camf(t, t0, t1, c0, c1, E, bounds=B, punch=None, drift=1.0, sp=False):
    u = (t - t0) / max(t1 - t0, 1e-3)
    if sp: u = min(E.spring(t - t0, 6, 9), 1.05)
    else: u = ease(u) * 0.7 + min(max(u, 0), 1) * 0.3
    c = E.lerp(c0, c1, u)
    z = c[2]
    if punch:
        for tp, amt in punch:
            if t >= tp: z *= 1 + amt * min(E.spring(t - tp, 10, 14), 1.12)
    c = (c[0] + drift * 7 * math.sin(t * 0.8), c[1] + drift * 5 * math.sin(t * 0.63 + 1), z)
    return E.clamp_cam(c, bounds)


def tint(frame, mul, amt=1.0):
    if amt <= 0.01: return frame
    a = np.asarray(frame.convert("RGB"), np.float32)
    m = 1 + (np.array(mul, np.float32) - 1) * amt
    return Image.fromarray(np.clip(a * m, 0, 255).astype(np.uint8)).convert("RGBA")


def notes(frame, L, cam, E, t, cx, cy, n=6, spread=500, d=1.02):
    for i in range(n):
        age = (t * 0.8 + i / n) % 1
        x = cx + (i - n / 2) * spread / n + 40 * math.sin(age * 6 + i)
        E.sprite(frame, L[f"note{i % 2}"], cam, d, x, cy - 420 * age, 0.8, theta=15 * math.sin(age * 8 + i), alpha=min(1, age * 5) * (1 - age))


# ------------------------------------------------------------------ backdrops
def street(frame, L, cam, E, t, dof=0.0, sun=True, birds=True):
    E.put_layer(frame, L, "st_sky", cam, 0.12, SET_Z, dof)
    if sun:
        E.sprite(frame, L["sun"], cam, 0.15, 1180, 260, 0.9, theta=t * 8)
    if birds:
        for i, (t0, y0, sc) in enumerate([(0.0, 520, 0.55), (1.3, 640, 0.45), (3.1, 460, 0.5)]):
            tt = (t - t0) % 11
            E.sprite(frame, L[f"bird{int(t * 8 + i) % 2}"], cam, 0.25, -150 + 170 * tt, y0 + 22 * math.sin(tt * 2.4) - 10 * tt, sc)
    E.put_layer(frame, L, "st_back", cam, 0.4, SET_Z, dof)
    E.put_layer(frame, L, "st_mid", cam, 0.85, SET_Z, dof)


def street_fg(frame, L, cam, E):
    E.put_layer(frame, L, "st_fg", cam, 1.18, SET_Z)


def chamber(frame, L, cam, E, t, dof=0.0, table=True):
    E.put_layer(frame, L, "ch_back", cam, 0.6, SET_Z, dof)
    if table: E.put_layer(frame, L, "ch_mid", cam, 0.85, SET_Z)
    E.sprite(frame, L["glow"], cam, 0.85, 842, 1505, 0.8, alpha=0.6 + 0.2 * math.sin(t * 11) + 0.1 * math.sin(t * 23))


def chamber_light(frame, L, cam, E, t):
    E.put(frame, L["ch_shaft"], E.layer_affine(cam, 0.9, SET_Z), 0.85 + 0.12 * math.sin(t * 0.9))


def square(frame, L, cam, E, t, dof=0.0):
    E.put_layer(frame, L, "st_sky", cam, 0.12, SET_Z, dof)
    for i, (t0, y0, sc) in enumerate([(0.5, 420, 0.5), (2.0, 560, 0.45)]):
        tt = (t - t0) % 10
        E.sprite(frame, L[f"bird{int(t * 8 + i) % 2}"], cam, 0.25, 1600 - 180 * tt, y0 + 20 * math.sin(tt * 2.2), sc)
    E.put_layer(frame, L, "sq_back", cam, 0.45, SET_Z, dof)


STAGE = (700, 1820)      # world centre of the stage sprite (deck top at y = 1820 - 400 + 200 = 1620)
DECK = 1620


def stage_sprite(frame, L, cam, E, sc=1.0, dy=0.0, rot=0.0, alpha=1.0):
    E.sprite(frame, L["stage"], cam, 1.0, STAGE[0], STAGE[1] + dy, sc, theta=rot, alpha=alpha)


def square_fg(frame, L, cam, E, t, jig=0.0):
    E.put_layer(frame, L, "sq_fg", cam, 1.15, SET_Z, origin=(100, 100 - 12 * abs(math.sin(t * 7.5)) * jig))


def hills(frame, L, cam, E, t, dof=0.0):
    E.put_layer(frame, L, "hl_sky", cam, 0.12, SET_Z, dof)
    for i, (t0, y0, sc) in enumerate([(0.0, 520, 0.45), (1.0, 620, 0.4), (2.2, 470, 0.4)]):
        tt = (t - t0) % 12
        E.sprite(frame, L[f"bird{int(t * 7 + i) % 2}"], cam, 0.25, 1600 - 150 * tt, y0 + 20 * math.sin(tt * 2.2 + i), sc)
    E.put_layer(frame, L, "hl_back", cam, 0.35, SET_Z, dof)
    E.put_layer(frame, L, "hl_mid", cam, 0.8, SET_Z, dof)


# ================================================================== SHOTS
CAM_OPEN = (700, 1240, 0.92)


def sh_open(t, t0, t1, L, E, frame):
    tc = W(1, "can't")
    cam = camf(t, t0, t1, (720, 1120, 1.12), (700, 1230, 0.95), E, sp=True)
    street(frame, L, cam, E, t)
    neighbour(frame, L, cam, E, t, 0, 200, 1880, 0.5, dancing=False, d=0.9)
    neighbour(frame, L, cam, E, t, 2, 1220, 1880, 0.5, dancing=False, flip=True, d=0.9)
    e, _ = expr_at(t, [(0, "daze"), (W(1, "woman"), "grief"), (W(1, "dancing"), "daze")], 0.4)
    troffea(frame, L, cam, E, t, 720, e, s=0.85)
    street_fg(frame, L, cam, E)
    return frame


def sh_open2(t, t0, t1, L, E, frame):
    cam = camf(t, t0, t1, (560, 1250, 1.05), (640, 1220, 1.15), E)
    street(frame, L, cam, E, t)
    neighbour(frame, L, cam, E, t, 3, 1150, 1990, 0.78, dancing=False, flip=True)
    e, tc = expr_at(t, [(0, "daze"), (W(1, "street…"), "grief")], 0.6, 1.9)
    troffea(frame, L, cam, E, t, 640, e, s=0.95, head_ang=kick(t - tc, 4))
    street_fg(frame, L, cam, E)
    return frame


def sh_cant(t, t0, t1, L, E, frame):
    tc = W(1, "can't")
    cam = camf(t, t0, t1, (740, 1150, 1.25), (750, 1100, 1.45), E, punch=[(tc, 0.12)])
    street(frame, L, cam, E, t, dof=0.5)
    e, tcx = expr_at(t, [(0, "grief"), (W(1, "and"), "daze"), (tc, "shock"), (tc + 0.7, "daze")], 0.2)
    troffea(frame, L, cam, E, t, 740, e, head_ang=kick(t - tcx, 5))
    street_fg(frame, L, cam, E)
    return frame


def sh_face(t, t0, t1, L, E, frame):
    tm, ts = W(2, "music."), W(2, "smile.")
    cam = camf(t, t0, t1, (780, 1080, 2.0), (790, 1060, 2.25), E, punch=[(ts, 0.08)])
    street(frame, L, cam, E, t, dof=1.0, birds=False)
    e, tc = expr_at(t, [(0, "daze"), (tm + 0.2, "grief"), (ts, "daze"), (ts + 0.5, "grief")], 0.7, 1.8)
    troffea(frame, L, cam, E, t, 740, e, energy=0.55, head_ang=kick(t - tc, 4))
    return frame


def sh_feet(t, t0, t1, L, E, frame):
    tq = W(2, "quit.")
    cam = camf(t, t0, t1, (720, 1880, 1.9), (760, 1860, 2.15), E, punch=[(tq, 0.1)])
    street(frame, L, cam, E, t, dof=0.8, sun=False, birds=False)
    troffea(frame, L, cam, E, t, 740, "daze", energy=1.3)
    street_fg(frame, L, cam, E)
    return frame


def sh_name(t, t0, t1, L, E, frame):
    tn = W(3, "Troffea.")
    cam = camf(t, t0, t1, (600, 1180, 1.35), (760, 1120, 1.55), E, punch=[(tn, 0.1)])
    street(frame, L, cam, E, t, dof=0.6)
    neighbour(frame, L, cam, E, t, 1, 1180, 1960, 0.62, dancing=False, flip=True, d=0.95)
    e, tc = expr_at(t, [(0, "daze"), (tn, "joy"), (tn + 0.6, "daze")], 0.3)
    troffea(frame, L, cam, E, t, 700, e, head_ang=kick(t - tc, 5))
    street_fg(frame, L, cam, E)
    return frame


def sh_days(t, t0, t1, L, E, frame):
    th = W(3, "heat.")
    cam = camf(t, t0, t1, (700, 1300, 0.9), (700, 1230, 1.02), E, punch=[(th, 0.08)])
    u = (t - t0) / max(th - t0, 0.1)
    cyc = (u * 2.0) % 1 if t < th else 0.25                    # two days and nights fly by
    night = max(0.0, -math.sin(cyc * 2 * math.pi)) if t < th else 0.0
    street(frame, L, cam, E, t, sun=False)
    sx = 100 + 1200 * ((cyc * 2) % 1); sy = 700 - 450 * math.sin(math.pi * ((cyc * 2) % 1))
    if t >= th:
        E.sprite(frame, L["sun"], cam, 0.15, 700, 300, 1.3 + 0.2 * sp1(E, t - th), theta=t * 20)
    elif cyc < 0.5: E.sprite(frame, L["sun"], cam, 0.15, sx, sy, 0.8, theta=t * 30)
    else: E.sprite(frame, L["moon"], cam, 0.15, sx, sy, 1.0)
    e, tc = expr_at(t, [(0, "daze"), (t0 + 1.0, "grief"), (t0 + 2.0, "daze"), (th, "grief")], 0.1, 1.5)
    troffea(frame, L, cam, E, t, 700, e, energy=1.0 - 0.3 * (t >= th), s=0.92)
    street_fg(frame, L, cam, E)
    frame = tint(frame, (0.45, 0.55, 0.95), night * 0.9)
    if t >= th: frame = tint(frame, (1.12, 0.95, 0.78), ease((t - th) / 0.4))
    return frame


def sh_neigh(t, t0, t1, L, E, frame):
    td = W(4, "dancing")
    cam = camf(t, t0, t1, (700, 1260, 0.95), (700, 1290, 0.88), E)
    street(frame, L, cam, E, t)
    for i, (v, x, k0) in enumerate([(0, 230, 0.1), (2, 1180, 0.25), (3, 960, 0.0)]):
        go = t > td - 0.3 + i * 0.25
        neighbour(frame, L, cam, E, t, v, x, 1980, 0.72, dancing=go, flip=(x > 700), k0=k0)
    troffea(frame, L, cam, E, t, 640, "daze", s=0.9)
    street_fg(frame, L, cam, E)
    return frame


def sh_explain(t, t0, t1, L, E, frame):
    tn = W(4, "explain")
    cam = camf(t, t0, t1, (760, 1150, 1.45), (720, 1120, 1.6), E, punch=[(tn, 0.08)])
    street(frame, L, cam, E, t, dof=0.7)
    neighbour(frame, L, cam, E, t, 1, 1080, 1990, 0.8, dancing=True, flip=True, k0=0.2)
    e, tc = expr_at(t, [(0, "grief"), (tn, "shock"), (tn + 0.6, "daze")], 0.4)
    troffea(frame, L, cam, E, t, 560, e, head_ang=kick(t - tc, 6))
    street_fg(frame, L, cam, E)
    return frame


def sh_crowd(t, t0, t1, L, E, frame):
    tt = W(5, "thirty")
    cam = camf(t, t0, t1, (700, 900, 1.1), (700, 1300, 0.86), E, punch=[(tt, 0.05)])
    street(frame, L, cam, E, t)
    rows = [(1800, 0.42, 9), (1880, 0.52, 7), (1960, 0.62, 6)]
    for r, (y, sc, n) in enumerate(rows):
        for i in range(n):
            x = 80 + i * 1240 / (n - 1) + (r % 2) * 60
            if r == 2 and 520 < x < 880: continue
            neighbour(frame, L, cam, E, t, (i + r) % 4, x, y, sc, flip=(i % 2 == 1), k0=0.13 * i + r * 0.2)
        if r == 1:
            troffea(frame, L, cam, E, t, 700, "daze", s=0.62, y=1930)
    street_fg(frame, L, cam, E)
    return frame


def sh_chron(t, t0, t1, L, E, frame):
    tf = W(6, "four")
    cam = camf(t, t0, t1, (700, 1120, 1.0), (760, 1110, 1.08), E, punch=[(tf, 0.12)])
    street(frame, L, cam, E, t, dof=1.0, birds=False)
    for i in range(5):
        neighbour(frame, L, cam, E, t, i % 4, 100 + i * 300, 1990, 0.7, flip=i % 2 == 1, k0=0.1 * i, alpha=0.9)
    frame = tint(frame, (0.75, 0.75, 0.85))
    u = sp1(E, t - t0, 8, 12)
    E.sprite(frame, L["chron"], cam, 1.0, 700, 1080 + 400 * (1 - u), 0.78, theta=-3 * (1 - u) + 1.5 * math.sin(t * 0.8))
    if t > tf:
        a = 1 - ease((t - tf) / 0.8)
        E.sprite(frame, L["glow"], cam, 1.0, 950, 1000, 1.3, alpha=0.6 * a + 0.2)
    return frame


def sh_mayor(t, t0, t1, L, E, frame):
    tp = W(7, "panics…")
    cam = camf(t, t0, t1, (700, 1500, 1.2), (690, 1460, 1.55), E, punch=[(tp, 0.12)])
    chamber(frame, L, cam, E, t)
    e, tc = expr_at(t, [(0, "neutral"), (W(7, "council"), "shock"), (tp + 0.4, "anger"), (tp + 0.8, "shock")], 0.3)
    shake = 6 * math.sin(t * 40) * (t > tp) * math.exp(-(t - tp) * 2)
    mayor(frame, L, cam, E, t, 690 + shake, e, head_ang=kick(t - tc, 7), bob=-14 * abs(math.sin(t * 9)) * (t > tp))
    chamber_light(frame, L, cam, E, t)
    return frame


def sh_doc_in(t, t0, t1, L, E, frame):
    tc0 = W(7, "doctors.")
    cam = camf(t, t0, t1, (760, 1300, 0.98), (760, 1270, 1.08), E)
    chamber(frame, L, cam, E, t)
    mayor(frame, L, cam, E, t, 330, "shock" if t < tc0 + 0.3 else "neutral", head_ang=-4)
    u = ease((t - t0) / 1.2)
    step = -abs(math.sin((t - t0) * 6)) * 14 * (t - t0 < 1.2)
    e, tc = expr_at(t, [(0, "neutral"), (tc0, "smug")], 0.6)
    doc(frame, L, cam, E, t, 1400 - 440 * u, e, flip=True, head_ang=kick(t - tc, 5), bob=step)
    chamber_light(frame, L, cam, E, t)
    return frame


def sh_flask(t, t0, t1, L, E, frame):
    tl, th = W(8, "look"), W(8, "hot")
    cam = camf(t, t0, t1, (820, 1050, 1.6), (850, 1000, 1.85), E, punch=[(th, 0.12)])
    chamber(frame, L, cam, E, t, dof=0.8)
    e, tc = expr_at(t, [(0, "neutral"), (tl, "shock"), (tl + 0.4, "neutral"), (th, "smug")], 0.5)
    lift = -60 * ease((t - t0) / 0.6)
    doc(frame, L, cam, E, t, 700, e, arm="doc_flask", head_ang=kick(t - tc, 5) - 4 * (e == "smug"), arm_rot=-6 + 4 * math.sin(t * 2.2), bob=lift * 0)
    if t > th:
        E.sprite(frame, L["glow"], cam, 1.0, 1180, 860, 1.0, alpha=0.5 + 0.3 * math.sin(t * 14))
    chamber_light(frame, L, cam, E, t)
    return frame


def sh_cure(t, t0, t1, L, E, frame):
    tm = W(9, "More")
    cam = camf(t, t0, t1, (720, 1250, 1.05), (780, 1150, 1.3), E, punch=[(tm, 0.16)])
    chamber(frame, L, cam, E, t)
    em, tcm = expr_at(t, [(0, "neutral"), (W(9, "cure"), "blink"), (W(9, "cure") + 0.15, "neutral"), (tm + 0.15, "shock")], 0.9)
    mayor(frame, L, cam, E, t, 330, em, head_ang=kick(t - tcm, 8) - 8 * (t > tm), bob=-10 * (t > tm) * sp1(E, t - tm))
    ed, tcd = expr_at(t, [(0, "smug"), (tm, "joy")], 0.2)
    arm = "doc_finger" if t > tm - 0.25 else "doc_belly"
    doc(frame, L, cam, E, t, 940, ed, arm=arm, flip=True, head_ang=kick(t - tcd, 6) - 6 * (t > tm), arm_rot=kick(t - tm + 0.25, 14))
    chamber_light(frame, L, cam, E, t)
    return frame


def sh_build(t, t0, t1, L, E, frame):
    tb, tst = W(10, "builds"), W(10, "stage,")
    cam = camf(t, t0, t1, (700, 1150, 1.0), (700, 1300, 0.9), E)
    square(frame, L, cam, E, t)
    for i in range(6):                                           # planks drop in, then the stage springs up
        td = tb + i * 0.12
        if td <= t < tst + 0.1:
            u = sp1(E, t - td, 10, 16)
            E.sprite(frame, L[f"plank{i % 3}"], cam, 1.0, 380 + i * 120, DECK - 60 - 900 * (1 - u), 0.9, theta=(i - 2.5) * 6 * (1 - u))
    if t >= tst:
        u = sp1(E, t - tst, 9, 15)
        stage_sprite(frame, L, cam, E, sc=0.6 + 0.4 * u, dy=200 * (1 - u))
        if t - tst < 0.8:
            for i in range(4):
                E.sprite(frame, L[f"dust{i % 3}"], cam, 1.0, 300 + i * 260, 2150 - 80 * (t - tst), 1.2 + t - tst, alpha=1 - (t - tst) / 0.8)
    for i, x in enumerate([150, 1250]):
        neighbour(frame, L, cam, E, t, (i * 2 + 1) % 4, x, 2050, 0.7, flip=i == 1, k0=0.2 * i)
    square_fg(frame, L, cam, E, t)
    return frame


def band(frame, L, cam, E, t, x0=380, sc=0.62, spacing=310):
    for i, k in enumerate(("drum", "pipe", "fiddle")):
        f = int(t / (BEAT / 2) + i) % 2
        E.sprite(frame, L[f"mu_{k}{f}"], cam, 1.0, x0 + i * spacing, DECK - 640 * sc - abs(math.sin(t * 7.5 + i)) * 10, sc, theta=2 * math.sin(t * 3 + i))


def sh_band(t, t0, t1, L, E, frame):
    cam = camf(t, t0, t1, (700, 1250, 0.95), (720, 1200, 1.08), E, sp=True)
    square(frame, L, cam, E, t)
    stage_sprite(frame, L, cam, E)
    u = ease((t - t0) / 0.9)
    band(frame, L, cam, E, t, x0=-300 + 700 * u)
    notes(frame, L, cam, E, t, 700, 1200, 6, 700)
    square_fg(frame, L, cam, E, t, 0.3)
    return frame


def sh_instr(t, t0, t1, L, E, frame, k="drum"):
    xs = {"drum": 380, "pipe": 690, "fiddle": 1000}
    cam = camf(t, t0, t1, (xs[k], 1130, 1.85), (xs[k] + 30, 1100, 2.05), E, punch=[(t0 + 0.05, 0.1)])
    square(frame, L, cam, E, t, dof=1.0)
    stage_sprite(frame, L, cam, E)
    band(frame, L, cam, E, t)
    notes(frame, L, cam, E, t, xs[k] + 60, 1000, 4, 300)
    return frame


def sh_drum(t, t0, t1, L, E, frame): return sh_instr(t, t0, t1, L, E, frame, "drum")
def sh_pipe(t, t0, t1, L, E, frame): return sh_instr(t, t0, t1, L, E, frame, "pipe")
def sh_fiddle(t, t0, t1, L, E, frame): return sh_instr(t, t0, t1, L, E, frame, "fiddle")


def sh_stage_dance(t, t0, t1, L, E, frame):
    cam = camf(t, t0, t1, (700, 1350, 0.86), (700, 1260, 0.98), E)
    square(frame, L, cam, E, t)
    stage_sprite(frame, L, cam, E)
    band(frame, L, cam, E, t, x0=150, sc=0.5, spacing=170)
    for i, (v, x) in enumerate([(3, 820), (0, 1230)]):
        neighbour(frame, L, cam, E, t, v, x, DECK, 0.56, flip=x > 1000, k0=0.15 * i)
    troffea(frame, L, cam, E, t, 1010, "daze", s=0.62, y=DECK)
    notes(frame, L, cam, E, t, 700, 1000, 7, 900)
    square_fg(frame, L, cam, E, t, 0.4)
    return frame


def sh_backfire(t, t0, t1, L, E, frame):
    tb = W(12, "backfires.")
    cam = camf(t, t0, t1, (880, 1080, 1.7), (880, 1060, 1.9), E, punch=[(tb, 0.12)])
    square(frame, L, cam, E, t, dof=1.0)
    stage_sprite(frame, L, cam, E)
    e, tc = expr_at(t, [(0, "smug"), (tb, "shock")], 0.4)
    doc(frame, L, cam, E, t, 760, e, arm="doc_belly", head_ang=kick(t - tc, 8) - 8 * (t > tb), bob=-12 * sp1(E, t - tb))
    return frame


def sh_join(t, t0, t1, L, E, frame):
    ts = W(12, "start")
    cam = camf(t, t0, t1, (700, 1250, 0.95), (700, 1300, 0.85), E, punch=[(ts, 0.06)])
    square(frame, L, cam, E, t)
    stage_sprite(frame, L, cam, E)
    band(frame, L, cam, E, t, x0=150, sc=0.5, spacing=170)
    troffea(frame, L, cam, E, t, 1010, "daze", s=0.62, y=DECK)
    for i in range(6):                                           # onlookers twitch, then join in
        go = t > ts + i * 0.12
        neighbour(frame, L, cam, E, t, i % 4, 80 + i * 250, 2120, 0.66, dancing=go, flip=i % 2 == 1, k0=0.1 * i)
    square_fg(frame, L, cam, E, t, 1.0 * (t > ts))
    notes(frame, L, cam, E, t, 700, 1000, 6, 900)
    return frame


def sh_flip(t, t0, t1, L, E, frame):
    tf = W(13, "flips.")
    cam = camf(t, t0, t1, (680, 1480, 1.35), (690, 1440, 1.6), E, punch=[(tf, 0.14)])
    chamber(frame, L, cam, E, t)
    e, tc = expr_at(t, [(0, "neutral"), (W(13, "council"), "anger")], 0.5)
    stomp = -30 * abs(math.sin((t - tf) * 9)) * (0 < t - tf < 0.7)
    mayor(frame, L, cam, E, t, 690, e, head_ang=kick(t - tc, 8) + 6 * (t > tf), bob=stomp, sway=4 * (t > tf))
    chamber_light(frame, L, cam, E, t)
    return frame


def sh_down(t, t0, t1, L, E, frame):
    td = W(13, "down.")
    cam = camf(t, t0, t1, (700, 1250, 1.0), (700, 1300, 0.9), E, punch=[(td, 0.06)])
    square(frame, L, cam, E, t)
    c = ease((t - td + 0.25) / 0.5)
    stage_sprite(frame, L, cam, E, dy=300 * c, rot=-9 * c, alpha=1 - 0.6 * c)
    if t < td: band(frame, L, cam, E, t, x0=150, sc=0.5, spacing=170)
    if t > td - 0.2:
        for i in range(6):
            a = (t - td + 0.2)
            E.sprite(frame, L[f"dust{i % 3}"], cam, 1.0, 150 + i * 230 + 60 * a, 1900 - 120 * a, 1.6 + 1.5 * a, alpha=max(0, 1 - a / 1.2))
        for i in range(3):
            a = (t - td + 0.2)
            E.sprite(frame, L[f"plank{i}"], cam, 1.0, 400 + i * 300 + 200 * a * (i - 1), 1500 - 600 * a + 900 * a * a, 0.8, theta=a * 200 * (i - 1))
    square_fg(frame, L, cam, E, t)
    return frame


def sh_banned(t, t0, t1, L, E, frame):
    tb = W(13, "banned.")
    cam = camf(t, t0, t1, (720, 1100, 1.1), (740, 1080, 1.22), E, punch=[(tb, 0.14)])
    street(frame, L, cam, E, t, dof=1.0, birds=False)
    frame = tint(frame, (0.8, 0.8, 0.9))
    u = sp1(E, t - t0, 12, 18)
    E.sprite(frame, L["decree"], cam, 1.0, 720, 1050, 0.95 * (2.2 - 1.2 * u), theta=-4 + 3 * (1 - u))
    if t > tb:
        E.sprite(frame, L["glow"], cam, 1.0, 720, 1050, 1.6, alpha=0.4 * (1 - ease((t - tb) / 0.6)))
    return frame


WAG = (0, 0)


def sh_wagon(t, t0, t1, L, E, frame):
    cam = camf(t, t0, t1, (820, 1500, 1.15), (720, 1420, 1.25), E)
    hills(frame, L, cam, E, t)
    u = (t - t0) / max(t1 - t0, 0.1)
    x = 1050 - 380 * u; y = 1900 - 160 * u; sc = 1.0 - 0.12 * u
    jig = 6 * math.sin(t * 9)
    troffea(frame, L, cam, E, t, x - 60 * sc, "grief" if (t * 1.3) % 2 > 0.3 else "blink", energy=0.3, s=0.6 * sc, y=y + 150 * sc + jig)
    E.sprite(frame, L["wagon"], cam, 1.0, x, y + jig * 0.5, sc, theta=1.5 * math.sin(t * 4))
    for k, ax in enumerate([300, 820]):
        wx = x + (ax - 550) * sc; wy = y + (560 - 350) * sc
        E.sprite(frame, L["wheel"], cam, 1.0, wx, wy, sc * 0.9, theta=-t * 120)
    E.put_layer(frame, L, "hl_fg", cam, 1.2, SET_Z)
    return frame


def sh_shoes(t, t0, t1, L, E, frame):
    ts = W(14, "shoes.")
    cam = camf(t, t0, t1, (720, 1150, 1.15), (720, 1120, 1.3), E, punch=[(ts, 0.12)])
    hills(frame, L, cam, E, t, dof=1.0)
    u = sp1(E, t - t0, 8, 12)
    troffea(frame, L, cam, E, t, 500, "grief" if t < ts else "neutral", energy=0.25, s=1.0, head_ang=-6)
    E.sprite(frame, L["shoes"], cam, 1.0, 960, 1230 - 600 * (1 - u), 1.35, theta=8 * (1 - u) + 2 * math.sin(t * 2))
    if t > ts: E.sprite(frame, L["glow"], cam, 1.0, 960, 1220, 1.2, alpha=0.5 * (1 - ease((t - ts) / 0.8)) + 0.15)
    return frame


def sh_over(t, t0, t1, L, E, frame):
    tn = W(15, "Nobody")
    cam = camf(t, t0, t1, (700, 1250, 0.95), (740, 1120, 1.5), E)
    street(frame, L, cam, E, t, birds=True)
    e, tc = expr_at(t, [(0, "grief"), (W(15, "over.") , "blink"), (W(15, "over.") + 0.3, "neutral"), (tn + 0.4, "daze"), (tn + 1.2, "neutral")], 0.2, 2.0)
    troffea(frame, L, cam, E, t, 700, e, still=True, head_ang=kick(t - tc, 4) - 4)
    street_fg(frame, L, cam, E)
    return tint(frame, (1.08, 0.94, 0.86), 0.6)


def sh_why(t, t0, t1, L, E, frame):
    tw = W(15, "why")
    cam = camf(t, t0, t1, (760, 1090, 1.9), (780, 1070, 2.15), E, punch=[(tw, 0.08)])
    street(frame, L, cam, E, t, dof=1.0)
    e, tc = expr_at(t, [(0, "neutral"), (tw, "daze"), (tw + 0.6, "grief")], 0.2, 2.0)
    troffea(frame, L, cam, E, t, 740, e, still=True, head_ang=kick(t - tc, 4) - 4)
    return tint(frame, (1.08, 0.94, 0.86), 0.6)


def sh_end_doc(t, t0, t1, L, E, frame):
    tsimp = W(16, "simple:")
    cam = camf(t, t0, t1, (840, 1060, 1.75), (860, 1040, 1.95), E, punch=[(tsimp, 0.1)])
    square(frame, L, cam, E, t, dof=1.0)
    e, tc = expr_at(t, [(0, "neutral"), (tsimp, "smug")], 0.3)
    doc(frame, L, cam, E, t, 720, e, arm="doc_finger" if t > tsimp else "doc_belly", head_ang=kick(t - tc, 6) - 6 * (t > tsimp),
        arm_rot=kick(t - tsimp, 12), bob=-6 * abs(math.sin((t - tsimp) * math.pi * 3.3)) * (t > tsimp + 0.3))
    return frame


def sh_end(t, t0, t1, L, E, frame):
    tk = W(16, "keep")
    cam = camf(t, t0, DUR, (740, 1120, 1.4), CAM_OPEN, E)
    street(frame, L, cam, E, t)
    go = t > tk + 0.15
    e, tc = expr_at(t, [(0, "neutral"), (tk, "shock"), (tk + 0.5, "daze")], 0.5)
    troffea(frame, L, cam, E, t, 720, e, energy=1.0 if go else 0, still=not go, s=0.85 + 0.15 * (1 - ease((t - t0) / (DUR - t0))), head_ang=kick(t - tc, 6))
    street_fg(frame, L, cam, E)
    return frame


def shot_list():
    S = []

    def add(t0, fn, hero=""): S.append((t0, fn, hero))
    add(0.0, sh_open, "wide street, Troffea dancing alone, neighbours stare")
    add(W(1, "A"), sh_open2, "medium: she spins, a lad stares")
    add(W(1, "and"), sh_cant, "medium: she can't stop, punch-in on 'can't'")
    add(W(2, "No"), sh_face, "close-up blank exhausted face")
    add(W(2, "Just"), sh_feet, "clogs hammering cobbles, dust")
    add(W(3, "Her"), sh_name, "medium, old man watches, joy flash on her name")
    add(W(3, "She"), sh_days, "days and nights fly by, sun/moon arc, then heat")
    add(W(4, "Then"), sh_neigh, "neighbours step in and start jigging")
    add(W(4, "Nobody"), sh_explain, "two-shot: Troffea shock + old man dancing")
    add(W(5, "Within"), sh_crowd, "crane down onto a street full of dancers")
    add(W(6, "By"), sh_chron, "chronicle insert, 400 glows")
    add(W(7, "The"), sh_mayor, "council chamber: mayor panics, sweat")
    add(W(7, "calls"), sh_doc_in, "the Doktor waddles in")
    add(W(8, "The"), sh_flask, "Doktor inspects flask; smug 'hot blood'")
    add(W(9, "And"), sh_cure, "finger up: MORE DANCING; mayor shock")
    add(W(10, "So"), sh_build, "square: planks drop, stage springs up")
    add(W(10, "hires"), sh_band, "band marches onto the stage")
    add(W(11, "Drums."), sh_drum, "drummer close")
    add(W(11, "Pipes."), sh_pipe, "piper close")
    add(W(11, "Fiddles."), sh_fiddle, "fiddler close")
    add(W(11, "Even"), sh_stage_dance, "stage wide: band, dancers, Troffea, crowd")
    add(W(12, "It"), sh_backfire, "Doktor smug -> shock")
    add(W(12, "Crowds"), sh_join, "onlookers start dancing")
    add(W(13, "Finally"), sh_flip, "mayor flips, stomps")
    add(W(13, "The", 1), sh_down, "stage collapses in dust")
    add(W(13, "Music"), sh_banned, "decree slams in: no music")
    add(W(14, "The"), sh_wagon, "wagon up the hill road to the shrine at dusk")
    add(W(14, "and"), sh_shoes, "little red shoes")
    add(W(15, "By"), sh_over, "quiet street, Troffea still at last")
    add(W(15, "Nobody"), sh_why, "close: her tired face, nobody knows why")
    add(W(16, "but"), sh_end_doc, "Doktor smug finger: keep dancing")
    add(W(16, "keep"), sh_end, "her clog taps... she dances again (loops)")
    return S


SHOTS = None


def compose(t, L, T, E):
    global SHOTS
    if SHOTS is None:
        SHOTS = shot_list()
    idx = 0
    for i, (t0, fn, _) in enumerate(SHOTS):
        if t >= t0: idx = i
    t0, fn, _ = SHOTS[idx]
    t1 = SHOTS[idx + 1][0] if idx + 1 < len(SHOTS) else DUR
    frame = Image.new("RGBA", (E.FW, E.FH), (0, 0, 0, 255))
    frame = fn(t, t0, t1, L, E, frame) or frame
    img = frame.convert("RGB")
    d = min(t - t0 if idx > 0 else 9, t1 - t if idx + 1 < len(SHOTS) else 9)
    if d < 0.1:
        img = E.whip(img, 1 - d / 0.1, horizontal=(idx % 3 != 2))
    return img
