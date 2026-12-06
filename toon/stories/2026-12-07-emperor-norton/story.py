"""'A Broke Man Made Himself Emperor. The City Agreed' — Emperor Norton, San Francisco 1859-1880.
Every beat is timed to the voice with W(line, word)."""
import math, os
import numpy as np
from PIL import Image, ImageOps, ImageFilter, ImageDraw
import kit, cast, sets

DUR = 70.13
SET_Z = 1.5
B = (-100, -100, 1500, 2400)

NO_EX = cast.NO_EX
ED_EX = cast.ED_EX
PO_EX = cast.PO_EX
NA_KINDS = ["hang", "paper", "point", "bag", "note", "salute", "sword", "bow"]
EA_KINDS = ["desk", "paper", "belly", "throw"]
PA_KINDS = ["hang", "grab", "salute"]
SET_LAYERS = ["of_back", "of_shaft", "of_desk", "st_sky", "st_back", "st_mid", "st_fg",
              "wh_sky", "wh_back", "wh_mid", "wh_fg", "ce_back", "ce_bars"]


# ------------------------------------------------------------------ assets
def build_assets(A):
    def need(n): return not os.path.exists(f"{A}/{n}.png")
    for name in SET_LAYERS:
        if need(name):
            kit.SHARP[0] = True; kit.raster(getattr(sets, name)(), f"{A}/{name}.png", SET_Z); kit.SHARP[0] = False
    for hat in ("plume", "top"):
        for e in NO_EX:
            if need(f"nh_{hat}_{e}"): kit.raster(kit.svg(1000, 1000, cast.no_head(e, hat)), f"{A}/nh_{hat}_{e}.png")
    for e in ED_EX:
        if need("eh_" + e): kit.raster(kit.svg(1000, 1000, cast.ed_head(e)), f"{A}/eh_{e}.png")
    for e in PO_EX:
        if need("ph_" + e): kit.raster(kit.svg(1000, 1000, cast.po_head(e)), f"{A}/ph_{e}.png")
    big = [("no_emp", lambda: cast.no_body("emp")), ("no_merch", lambda: cast.no_body("merch")),
           ("ed_body", cast.ed_body), ("po_body", cast.po_body)]
    big += [(f"na_{k}_{c}", (lambda k=k, c=c: cast.no_arm(k, c))) for k in NA_KINDS for c in ("emp", "merch")]
    big += [(f"ea_{k}", (lambda k=k: cast.ed_arm(k))) for k in EA_KINDS]
    big += [(f"pa_{k}", (lambda k=k: cast.po_arm(k))) for k in PA_KINDS]
    for name, fn in big:
        if need(name): kit.raster(kit.svg(1200, 2000, fn()), f"{A}/{name}.png")
    sprites = [(f"tm{v}_{p}", (lambda v=v, p=p: cast.townsman(v, p))) for v in range(6) for p in range(4)]
    sprites += [("sack", lambda: cast.sack(5000)), ("grains", lambda: cast.grains(5100)), ("ship", lambda: cast.ship(5200)),
                ("board_up", lambda: cast.price_board(True)), ("board_dn", lambda: cast.price_board(False)), ("rays", cast.rays),
                ("sabre", cast.sabre_insert), ("ledger0", lambda: cast.ledger(0)), ("ledger1", lambda: cast.ledger(1)),
                ("quill", cast.quill), ("door", cast.cell_door), ("bsketch", cast.bridge_sketch), ("bbridge", cast.bay_bridge),
                ("coffin", cast.coffin), ("hat", cast.hat_alone), ("handcoins", cast.hand_coins), ("moon", cast.moon), ("glow", cast.lamp_glow)]
    sprites += [(f"bird{w}", (lambda w=w: cast.bird(w))) for w in (0, 1)]
    sprites += [(f"puff{i}", (lambda i=i: cast.puff(5300 + i * 11))) for i in range(3)]
    sprites += [(f"coin{i}", (lambda i=i: cast.coin_sprite(5400 + i * 9))) for i in range(3)]
    for name, fn in sprites:
        if need(name): kit.raster(fn(), f"{A}/{name}.png")


TT = None
SHOTS = []


def setup(L, T):
    from engine import blurred
    for k in ["of_back", "st_sky", "st_back", "st_mid", "wh_sky", "wh_back", "wh_mid", "ce_back"]:
        L[k + "_blur"] = blurred(L[k], 8)
    global TT
    TT = T
    build_shots()


def W(i, w=None, n=0):
    return TT.W(i, w, n)


def img(L, k, flip=False):
    if not flip: return L[k]
    kk = k + "_F"
    if kk not in L: L[kk] = ImageOps.mirror(L[k])
    return L[kk]


# ------------------------------------------------------------------ helpers
def kick(tau, amp, k=7.0, w=18.0):
    if tau <= 0: return 0.0
    return amp * math.exp(-tau * k) * math.sin(tau * w)


def ease(u):
    u = min(max(u, 0), 1); return u * u * (3 - 2 * u)


def sp1(E, tau, k=9, w=15):
    return min(E.spring(tau, k, w), 1.1) if tau > 0 else 0.0


def breath_of(t, k=0.0):
    return 1 + 0.006 * math.sin(2 * math.pi * t / 2.4 + k)


def expr_at(t, seq, phase=0.0, period=2.7):
    e, tc = seq[0][1], -9
    for tt, ee in seq:
        if t >= tt: e, tc = ee, tt
    if e in ("neutral", "smug", "anger", "grief") and (t + phase) % period < 0.1 and t - tc > 0.35:
        return "blink", tc
    return e, tc


def camf(t, t0, t1, c0, c1, E, punch=None, drift=1.0, sp=False):
    u = (t - t0) / max(t1 - t0, 1e-3)
    if sp: u = min(E.spring(t - t0, 6, 9), 1.05)
    else: u = ease(u) * 0.7 + min(max(u, 0), 1) * 0.3
    c = E.lerp(c0, c1, u)
    z = c[2]
    if punch:
        for tp, amt in punch:
            if t >= tp: z *= 1 + amt * min(E.spring(t - tp, 10, 14), 1.12)
    c = (c[0] + drift * 7 * math.sin(t * 0.8), c[1] + drift * 5 * math.sin(t * 0.63 + 1), z)
    return E.clamp_cam(c, B)


def tint(frame, mul, amt=1.0):
    if amt <= 0.01: return frame
    a = np.asarray(frame.convert("RGB"), np.float32)
    m = 1 + (np.array(mul, np.float32) - 1) * amt
    return Image.fromarray(np.clip(a * m, 0, 255).astype(np.uint8)).convert("RGBA")


NO = dict(bp=(600, 1960), neck=(600, 760), hp=(500, 900), sh=(790, 840))
ED = dict(bp=(600, 1960), neck=(600, 520), hp=(500, 900), sh=(700, 600))
PO = dict(bp=(600, 1960), neck=(600, 520), hp=(500, 900), sh=(820, 640))
ARM_PIV = {"pa_salute": (820, 1040)}


def draw_char(frame, L, cam, E, C, feet, s, body, head, arm, flip=False, sway=0.0, head_ang=0.0, arm_rot=0.0,
              bob=0.0, breath=1.0, only="all", d=1.0):
    fx = -1 if flip else 1
    P = lambda p, w: (w - p[0], p[1]) if flip else p
    th = sway * fx
    if d != 1.0:   # character on a parallax plane: convert camera
        cx, cy, z = cam
        cam = (700 + (cx - 700) * d, 1150 + (cy - 1150) * d, 1 + (z - 1) * d)
    if only in ("all", "bh"):
        E.put(frame, img(L, body, flip), E.part_affine(cam, P(C["bp"], 1200), (feet[0], feet[1] + bob * 0.25), th, s * breath))
        nv = E.rot(((C["neck"][0] - C["bp"][0]) / 2 * s * breath * fx, (C["neck"][1] - C["bp"][1]) / 2 * s * breath), th)
        hw = (feet[0] + nv[0], feet[1] + nv[1] + bob)
        E.put(frame, img(L, head, flip), E.part_affine(cam, P(C["hp"], 1000), hw, th + head_ang * fx, s))
    if arm and only in ("all", "arm"):
        sv = E.rot(((C["sh"][0] - C["bp"][0]) / 2 * s * breath * fx, (C["sh"][1] - C["bp"][1]) / 2 * s * breath), th)
        aw = (feet[0] + sv[0], feet[1] + sv[1] + bob * 0.6)
        piv = ARM_PIV.get(arm, C["sh"])
        E.put(frame, img(L, arm, flip), E.part_affine(cam, P(piv, 1200), aw, th + arm_rot * fx, s * breath))


def norton(frame, L, cam, E, t, x, expr, arm="hang", emp=True, hat=None, flip=False, s=1.0, head_ang=0.0, arm_rot=0.0,
           bob=0.0, sway=0.0, y=1990, d=1.0):
    hat = hat or ("plume" if emp else "top")
    coat = "emp" if emp else "merch"
    draw_char(frame, L, cam, E, NO, (x, y), s, "no_" + coat, f"nh_{hat}_{expr}", f"na_{arm}_{coat}" if arm else None, flip=flip,
              sway=sway + 0.6 * math.sin(t * 0.9), head_ang=head_ang + 1.4 * math.sin(t * 1.3),
              arm_rot=arm_rot + 1.2 * math.sin(t * 1.1), bob=bob, breath=breath_of(t), d=d)


def editor(frame, L, cam, E, t, x, expr, arm="desk", flip=True, s=0.95, head_ang=0.0, arm_rot=0.0, bob=0.0, only="all", y=1990, sway=0.0):
    draw_char(frame, L, cam, E, ED, (x, y), s, "ed_body", "eh_" + expr, "ea_" + arm if arm else None, flip=flip,
              sway=sway + 0.5 * math.sin(t * 0.7 + 1), head_ang=head_ang + 1.2 * math.sin(t * 1.2),
              arm_rot=arm_rot + 1.0 * math.sin(t * 1.5), bob=bob, breath=breath_of(t, 1), only=only)


def patrol(frame, L, cam, E, t, x, expr, arm="hang", flip=True, s=0.95, head_ang=0.0, arm_rot=0.0, bob=0.0, y=1990, d=1.0):
    draw_char(frame, L, cam, E, PO, (x, y), s, "po_body", "ph_" + expr, "pa_" + arm, flip=flip,
              sway=0.4 * math.sin(t * 0.8 + 2), head_ang=head_ang + 1.0 * math.sin(t * 1.1),
              arm_rot=arm_rot + 0.8 * math.sin(t * 1.4), bob=bob, breath=breath_of(t, 2), d=d)


def extra(frame, L, cam, E, t, v, pose, x, y=1990, sc=0.7, flip=False, d=1.0, bob=0.0, rot=0.0, alpha=1.0, k=0.0):
    b = bob + (-10 * abs(math.sin(t * 9 + k)) if pose == 2 else 0)
    r = rot + 1.2 * math.sin(t * 1.1 + k)
    E.sprite(frame, img(L, f"tm{v}_{pose}", flip), cam, d, x, y - 630 * sc + b, sc, theta=r, alpha=alpha)


def walk_bob(t, speed=5.0, amp=14):
    return -amp * abs(math.sin(t * speed))


def puffs(frame, L, cam, E, t, t0, x, y, s=1.0, d=1.0, n=5):
    tau = t - t0
    if tau < 0 or tau > 0.9: return
    u = tau / 0.9
    for i in range(n):
        a = i * 2 * math.pi / n + 0.4
        E.sprite(frame, L[f"puff{i % 3}"], cam, d, x + math.cos(a) * 260 * s * ease(u * 1.4), y + math.sin(a) * 200 * s * ease(u * 1.4),
                 1.4 * s * (0.6 + u), theta=40 * u, alpha=(1 - u) ** 1.3)


def birds(frame, L, cam, E, t, spans=((0.0, 520, 0.5), (1.3, 640, 0.42), (3.1, 460, 0.45)), d=0.25, rtl=False):
    for i, (t0, y0, sc) in enumerate(spans):
        tt = (t - t0) % 11
        x = (1600 - 170 * tt) if rtl else (-150 + 170 * tt)
        E.sprite(frame, L[f"bird{int(t * 8 + i) % 2}"], cam, d, x, y0 + 22 * math.sin(tt * 2.4) - 10 * tt, sc)


# ------------------------------------------------------------------ backdrops
def office(frame, L, cam, E, t, dof=0.0):
    E.put_layer(frame, L, "of_back", cam, 0.7, SET_Z, dof)
    E.sprite(frame, L["glow"], cam, 0.7, 1360, 250, 0.9, alpha=0.6 + 0.2 * math.sin(t * 11) + 0.1 * math.sin(t * 23))


def office_desk(frame, L, cam, E, t, jolt=0.0):
    E.put_layer(frame, L, "of_desk", cam, 0.95, SET_Z, origin=(100, 100 + jolt))


def office_light(frame, L, cam, E, t):
    E.put(frame, L["of_shaft"], E.layer_affine(cam, 0.9, SET_Z), 0.8 + 0.15 * math.sin(t * 0.9))


def street(frame, L, cam, E, t, dof=0.0, life=True):
    E.put_layer(frame, L, "st_sky", cam, 0.12, SET_Z, dof)
    if life: birds(frame, L, cam, E, t)
    E.put_layer(frame, L, "st_back", cam, 0.35, SET_Z, dof)
    E.put_layer(frame, L, "st_mid", cam, 0.8, SET_Z, dof)


def street_fg(frame, L, cam, E):
    E.put_layer(frame, L, "st_fg", cam, 1.18, SET_Z)


def passers(frame, L, cam, E, t, d=0.86):
    """Townsfolk strolling along the boardwalk behind the action."""
    for i, (v, sp_, x0) in enumerate([(0, 60, -300), (1, -50, 1700), (2, 45, 300)]):
        x = x0 + sp_ * t
        x = (x + 300) % 2200 - 300
        extra(frame, L, cam, E, t, v, 0, x, 1880 + walk_bob(t, 6 + i, 8), 0.5, flip=sp_ < 0, d=d, k=i)


def wharf(frame, L, cam, E, t, dof=0.0, ships=None, bridge=None, sketch=None):
    E.put_layer(frame, L, "wh_sky", cam, 0.1, SET_Z, dof)
    birds(frame, L, cam, E, t, ((0.4, 560, 0.45), (2.2, 700, 0.4)), d=0.22, rtl=True)
    E.put_layer(frame, L, "wh_back", cam, 0.4, SET_Z, dof)
    if sketch: sketch_draw(frame, L, cam, E, *sketch)
    if bridge is not None:
        a, dy = bridge
        E.sprite(frame, L["bbridge"], cam, 0.4, 700, 960 + dy, 1.0, alpha=a)
    if ships:
        for (x, sc) in ships:
            E.sprite(frame, L["ship"], cam, 0.4, x, 1235 - 310 * sc + 8 * math.sin(t * 2 + x), sc, theta=1.5 * math.sin(t * 1.7 + x))
    E.put_layer(frame, L, "wh_mid", cam, 0.85, SET_Z, dof)


def sketch_draw(frame, L, cam, E, u, alpha=1.0):
    """Reveal the dream bridge left to right (u 0..1)."""
    if u <= 0: return
    im = L["bsketch"]
    w = int(im.width * min(u, 1))
    if w < 4: return
    key = f"_bs{w // 8}"
    if key not in L:
        c = Image.new("RGBA", im.size, (0, 0, 0, 0)); c.paste(im.crop((0, 0, w // 8 * 8 or 8, im.height)), (0, 0)); L[key] = c
    E.sprite(frame, L[key], cam, 0.4, 700, 1000, 1.0, alpha=alpha)


def wharf_fg(frame, L, cam, E):
    E.put_layer(frame, L, "wh_fg", cam, 1.15, SET_Z)


def cell(frame, L, cam, E, t, dof=0.0):
    E.put_layer(frame, L, "ce_back", cam, 0.75, SET_Z, dof)


def bars(frame, L, cam, E):
    E.put_layer(frame, L, "ce_bars", cam, 1.1, SET_Z)


def night(frame, L, cam, E, t, amt=1.0):
    frame = tint(frame, (0.42, 0.48, 0.95), amt)
    return frame


# ================================================================== SHOTS
def sh_enter(t, t0, t1, L, E, f):
    cam = camf(t, t0, t1, (700, 1290, 1.0), (660, 1310, 1.08), E)
    office(f, L, cam, E, t)
    e2, _ = expr_at(t, [(0, "neutral")], 0.3)
    editor(f, L, cam, E, t, 1100, e2, arm=None, only="bh")
    office_desk(f, L, cam, E, t)
    editor(f, L, cam, E, t, 1100, e2, arm="paper", only="arm")
    u = ease((t - t0) / 1.7)
    x = 120 + 300 * u
    e, tc = expr_at(t, [(0, "anger"), (W(1, "newspaper"), "smug")], 0.5)
    norton(f, L, cam, E, t, x, e, arm="paper", emp=False, bob=walk_bob(t, 6, 16) * (u < 1), head_ang=kick(t - tc, 4), arm_rot=-12)
    office_light(f, L, cam, E, t)
    return f


def sh_slam(t, t0, t1, L, E, f):
    td = W(1, "declares")
    cam = camf(t, t0, t1, (700, 1360, 1.4), (690, 1340, 1.55), E, punch=[(td, 0.1)])
    office(f, L, cam, E, t, dof=0.4)
    lower = t > W(1, "himself")
    e2, tc2 = expr_at(t, [(0, "neutral"), (td, "shock")], 0.2)
    editor(f, L, cam, E, t, 1100, e2, arm=None, only="bh", head_ang=kick(t - tc2, -6), bob=kick(t - td, -12))
    jolt = kick(t - td, 10, 9, 30)
    office_desk(f, L, cam, E, t, jolt)
    editor(f, L, cam, E, t, 1100, e2, arm="desk" if lower else "paper", only="arm")
    e, tc = expr_at(t, [(0, "smug"), (td, "anger"), (td + 0.7, "smug")], 0.4)
    rot = -26 + 34 * sp1(E, t - td, 12, 20) if t >= td - 0.25 else -26 + 6 * math.sin(t * 3)
    if td - 0.25 <= t < td: rot = -26 - 14 * ease((t - td + 0.25) / 0.25)
    norton(f, L, cam, E, t, 420, e, arm="paper", emp=False, arm_rot=rot, head_ang=kick(t - tc, 6) - 3, bob=kick(t - td, 10))
    puffs(f, L, cam, E, t, td, 700, 1550, 0.5)
    office_light(f, L, cam, E, t)
    return f


def sh_edshock(t, t0, t1, L, E, f):
    te = W(1, "Emperor")
    cam = camf(t, t0, t1, (1010, 1200, 1.9), (1030, 1180, 2.05), E, punch=[(te, 0.12), (W(1, "States."), 0.05)])
    office(f, L, cam, E, t, dof=1.0)
    e2, tc = expr_at(t, [(0, "neutral"), (W(1, "of") - 0.6, "shock")], 0.3)
    editor(f, L, cam, E, t, 1080, e2, arm=None, only="bh", head_ang=kick(t - tc, -9) - 4 * (t > tc), bob=kick(t - tc, -18))
    office_desk(f, L, cam, E, t, kick(t - tc, 6))
    editor(f, L, cam, E, t, 1080, e2, arm="throw" if t > tc else "desk", only="arm", arm_rot=kick(t - tc, 10))
    norton(f, L, cam, E, t, 420, "smug", arm="paper", emp=False, arm_rot=8)
    office_light(f, L, cam, E, t)
    return f


def sh_sfwide(t, t0, t1, L, E, f):
    cam = camf(t, t0, t1, (700, 700, 0.92), (700, 1260, 0.92), E, punch=[(W(2, "eighteen"), 0.05)], sp=False)
    street(f, L, cam, E, t)
    passers(f, L, cam, E, t)
    for i, (v, x, sp_) in enumerate([(0, 200, 70), (1, 1150, -60), (3, 700, 40)]):
        xx = x + sp_ * (t - t0)
        extra(f, L, cam, E, t, v, 0, xx, 2020 + walk_bob(t, 6 + i, 10) + i * 40, 0.66, flip=sp_ < 0, k=i)
    street_fg(f, L, cam, E)
    return f


def sh_name(t, t0, t1, L, E, f):
    tj = W(2, "Joshua")
    cam = camf(t, t0, t1, (600, 1300, 1.2), (640, 1260, 1.4), E, punch=[(W(2, "Norton."), 0.1)])
    street(f, L, cam, E, t, dof=0.5)
    passers(f, L, cam, E, t)
    extra(f, L, cam, E, t, 1, 0, 1100, 2000, 0.68, flip=True, d=0.95)
    u = ease((t - t0) / 1.4)
    e, tc = expr_at(t, [(0, "neutral"), (tj, "smug")], 0.6)
    norton(f, L, cam, E, t, 380 + 200 * u, e, emp=False, bob=walk_bob(t, 6, 14) * (u < 1), head_ang=kick(t - tc, 5) - 4 * (t > tj))
    street_fg(f, L, cam, E)
    return f


def sh_rich(t, t0, t1, L, E, f):
    tr = W(3, "rich")
    cam = camf(t, t0, t1, (520, 1360, 1.3), (540, 1330, 1.45), E, punch=[(tr, 0.12)])
    wharf(f, L, cam, E, t, dof=0.4)
    e, tc = expr_at(t, [(0, "smug")], 0.5)
    norton(f, L, cam, E, t, 520, e, arm="bag", emp=False, head_ang=-5 + kick(t - tr, 5), bob=kick(t - tr, -14) - 6 * abs(math.sin((t - tr) * 9)) * (0 < t - tr < 0.8))
    if t > tr - 0.3:   # coins spring out of the bag
        for i in range(6):
            tau = t - tr + 0.3 - i * 0.06
            if tau <= 0: continue
            x = 700 + (i - 2.5) * 70 * tau * 2
            y = 1500 - 520 * tau + 650 * tau * tau
            E.sprite(f, L[f"coin{i % 3}"], cam, 1.0, x, y, 0.9, theta=tau * 400)
    wharf_fg(f, L, cam, E)
    return f


def sh_rice(t, t0, t1, L, E, f):
    tr = W(3, "rice.")
    cam = camf(t, t0, t1, (520, 1500, 1.15), (420, 1520, 1.3), E, punch=[(tr, 0.1)])
    wharf(f, L, cam, E, t, dof=0.3)
    e, tc = expr_at(t, [(0, "smug"), (W(3, "bet"), "anger"), (tr, "smug")], 0.5)
    norton(f, L, cam, E, t, 760, e, arm="point", emp=False, flip=True, arm_rot=-30 + 20 * sp1(E, t - W(3, "bet"), 10, 16), head_ang=kick(t - tc, 5))
    if t > tr:
        tau = t - tr
        for i in range(4):
            E.sprite(f, L["grains"], cam, 1.0, 230 + i * 50 + 160 * tau * (i - 1.5), 1600 - 400 * tau + 700 * tau * tau, 0.9, theta=i * 40 + tau * 90, alpha=max(0, 1 - tau / 1.5))
    wharf_fg(f, L, cam, E)
    return f


def sh_ship(t, t0, t1, L, E, f):
    ts = W(4, "ship")
    cam = camf(t, t0, t1, (980, 1450, 1.05), (1060, 1150, 0.95), E, punch=[(ts, 0.06)])
    wharf(f, L, cam, E, t)
    e, tc = expr_at(t, [(0, "smug")], 0.2)
    norton(f, L, cam, E, t, 620, e, arm="paper", emp=False, s=0.85, arm_rot=-40 + 6 * math.sin(t * 3), head_ang=-6)
    wharf_fg(f, L, cam, E)
    return f


def sh_soar(t, t0, t1, L, E, f):
    ts = W(4, "soar.")
    cam = camf(t, t0, t1, (700, 1300, 1.3), (720, 1280, 1.42), E, punch=[(ts, 0.1)])
    wharf(f, L, cam, E, t, dof=0.6)
    pop = 1 + 0.12 * kick(t - ts, 1, 6, 16)
    E.sprite(f, L["board_up"], cam, 1.0, 960, 1300, 0.85 * pop, theta=-2 + kick(t - ts, 4))
    chuck = -8 * abs(math.sin((t - t0) * 10)) if t > W(4, "sure") else 0
    norton(f, L, cam, E, t, 430, "smug", arm="point", emp=False, arm_rot=-35, head_ang=-6, bob=chuck)
    wharf_fg(f, L, cam, E)
    return f


def sh_look(t, t0, t1, L, E, f):
    ta = W(5, "arrive…")
    cam = camf(t, t0, t1, (560, 1260, 2.0), (580, 1250, 2.2), E, punch=[(ta, 0.1)])
    wharf(f, L, cam, E, t, dof=1.0)
    e, tc = expr_at(t, [(0, "smug"), (W(5, "ships"), "neutral"), (ta, "shock")], 0.4)
    norton(f, L, cam, E, t, 500, e, arm="hang", emp=False, head_ang=kick(t - tc, -8) + 3 * (t > ta), bob=kick(t - ta, -14))
    return f


def sh_arrive(t, t0, t1, L, E, f):
    cam = camf(t, t0, t1, (760, 1200, 0.95), (720, 1220, 1.02), E, punch=[(W(5, "rice."), 0.05)])
    tau = t - t0
    ships = [(1700 - 260 * tau, 0.62), (2050 - 300 * tau, 0.5), (1350 - 160 * tau, 0.42)]
    wharf(f, L, cam, E, t, ships=ships)
    norton(f, L, cam, E, t, 220, "shock", arm="hang", emp=False, s=0.95, head_ang=kick(tau, -6))
    wharf_fg(f, L, cam, E)
    return f


def sh_crash(t, t0, t1, L, E, f):
    tc_ = W(5, "crashes.")
    cam = camf(t, t0, t1, (760, 1300, 1.35), (760, 1300, 1.48), E, punch=[(tc_, 0.14)])
    wharf(f, L, cam, E, t, dof=0.6)
    shake = 14 * math.sin(t * 50) * math.exp(-(t - tc_) * 3) if t > tc_ else 0
    board = "board_dn" if t >= tc_ else "board_up"
    E.sprite(f, L[board], cam, 1.0, 980 + shake, 1300 + (40 * sp1(E, t - tc_) if t > tc_ else 0), 0.85, theta=(8 * sp1(E, t - tc_, 8, 12) if t > tc_ else -2))
    e, tc = expr_at(t, [(0, "shock"), (tc_ + 0.5, "grief")], 0.3)
    norton(f, L, cam, E, t, 450, e, arm="hang", emp=False, head_ang=kick(t - tc_, 9), bob=kick(t - tc_, -18))
    wharf_fg(f, L, cam, E)
    return f


def sh_loses(t, t0, t1, L, E, f):
    te = W(5, "everything.")
    cam = camf(t, t0, t1, (560, 1360, 1.5), (560, 1300, 1.75), E, punch=[(te, 0.08)])
    wharf(f, L, cam, E, t, dof=0.8)
    norton(f, L, cam, E, t, 520, "grief", arm="bag", emp=False, head_ang=10 + 2 * math.sin(t * 2), sway=-2, bob=8 * ease((t - t0) / 1.5))
    for i in range(8):   # coins float away from the bag
        tau = t - te + 0.5 - i * 0.12
        if tau <= 0: continue
        x = 720 + 260 * tau + 40 * math.sin(tau * 4 + i)
        y = 1480 - 300 * tau - i * 20
        E.sprite(f, L[f"coin{i % 3}"], cam, 1.0, x, y, 0.8, theta=tau * 200, alpha=max(0, 1 - tau / 1.4))
    f = tint(f, (0.82, 0.86, 1.08), ease((t - t0) / 1.2))
    return f


def sh_coat(t, t0, t1, L, E, f):
    tc_ = W(6, "coat,")
    cam = camf(t, t0, t1, (640, 1320, 1.2), (640, 1300, 1.35), E, punch=[(tc_, 0.1)])
    street(f, L, cam, E, t, dof=0.5)
    passers(f, L, cam, E, t)
    emp = t >= tc_ + 0.08
    e, tc = expr_at(t, [(0, "grief"), (W(6, "old"), "neutral"), (tc_, "smug")], 0.3)
    norton(f, L, cam, E, t, 600, e, arm="hang", emp=emp, hat="top", head_ang=kick(t - tc, 6) + (6 if t < W(6, "old") else 0),
           bob=kick(t - tc_, -16))
    puffs(f, L, cam, E, t, tc_ - 0.1, 600, 1500, 1.0)
    street_fg(f, L, cam, E)
    f = tint(f, (1.06, 0.98, 0.9), 0.6)
    return f


def sh_sword(t, t0, t1, L, E, f):
    tg, ts = W(6, "grabs"), W(6, "sword…")
    cam = camf(t, t0, t1, (700, 1250, 1.3), (700, 1230, 1.4), E, punch=[(ts, 0.08)])
    street(f, L, cam, E, t, dof=1.0, life=False)
    f = tint(f, (0.8, 0.8, 0.95))
    E.sprite(f, L["rays"], cam, 1.0, 700, 1100, 1.6, theta=t * 12, alpha=0.6)
    u = sp1(E, t - tg + 0.1, 8, 12)
    E.sprite(f, L["sabre"], cam, 1.0, 700, 1250 + 700 * (1 - u), 0.95, theta=-8 + 6 * (1 - u))
    return f


def sh_emperor(t, t0, t1, L, E, f):
    te, tf = W(6, "Emperor"), W(6, "First.")
    cam = camf(t, t0, t1, (640, 1380, 1.15), (640, 1330, 1.3), E, punch=[(te, 0.12), (tf, 0.06)])
    street(f, L, cam, E, t, dof=0.5)
    E.sprite(f, L["rays"], cam, 0.9, 640, 1050, 2.0, theta=t * 10, alpha=0.5 * ease((t - te) / 0.4))
    hat = "plume" if t >= te else "top"
    e, tc = expr_at(t, [(0, "neutral"), (te, "smug")], 0.6)
    norton(f, L, cam, E, t, 600, e, arm="sword", hat=hat, head_ang=-6 * (t > te) + kick(t - te, -7), bob=kick(t - te, -16), arm_rot=kick(t - te, 8))
    puffs(f, L, cam, E, t, te - 0.08, 600, 1150, 0.7)
    street_fg(f, L, cam, E)
    return f


def sh_joke(t, t0, t1, L, E, f):
    tj = W(7, "joke.")
    cam = camf(t, t0, t1, (1020, 1260, 1.55), (1000, 1240, 1.7), E, punch=[(tj, 0.1)])
    office(f, L, cam, E, t, dof=0.7)
    laugh = t >= tj - 0.1
    e, tc = expr_at(t, [(0, "smug"), (tj - 0.1, "joy")], 0.4)
    bob = -12 * abs(math.sin((t - tj) * 11)) if laugh else 0
    editor(f, L, cam, E, t, 1080, e, arm=None, only="bh", bob=bob, head_ang=(-8 if laugh else 0) + kick(t - tc, 6))
    office_desk(f, L, cam, E, t)
    editor(f, L, cam, E, t, 1080, e, arm="belly" if laugh else "paper", only="arm", bob=bob)
    office_light(f, L, cam, E, t)
    return f


def sh_along(t, t0, t1, L, E, f):
    tp = W(7, "plays")
    cam = camf(t, t0, t1, (700, 1330, 1.0), (700, 1300, 1.1), E, punch=[(tp, 0.06)])
    street(f, L, cam, E, t)
    for i, (v, x, fl) in enumerate([(0, 120, False), (1, 330, False), (3, 1080, True), (2, 1290, True)]):
        pose = 1 if t > tp + i * 0.08 else 0
        extra(f, L, cam, E, t, v, pose, x, 2000 - (i % 2) * 30, 0.72, flip=fl, k=i, rot=kick(t - tp - i * 0.08, 4))
    u = ease((t - t0) / 1.6)
    norton(f, L, cam, E, t, 560 + 160 * u, "smug", arm="hang", s=0.95, bob=walk_bob(t, 5, 12), head_ang=-5)
    street_fg(f, L, cam, E)
    return f


def sh_shop(t, t0, t1, L, E, f):
    tm = W(8, "money")
    cam = camf(t, t0, t1, (770, 1340, 1.3), (780, 1330, 1.42), E, punch=[(tm, 0.08)])
    street(f, L, cam, E, t, dof=0.5)
    given = t >= tm
    extra(f, L, cam, E, t, 4, 3 if given else 0, 1030, 2010, 0.8, flip=True, rot=kick(t - tm, 5), bob=kick(t - tm, -12))
    e, tc = expr_at(t, [(0, "neutral"), (W(8, "shops"), "smug")], 0.6)
    norton(f, L, cam, E, t, 500, e, arm="hang" if given else "note", arm_rot=kick(t - tm, 10) - (0 if given else 12), head_ang=-3)
    street_fg(f, L, cam, E)
    return f


def sh_census(t, t0, t1, L, E, f):
    te = W(8, "Emperor.")
    tj = W(8, "job")
    cam = camf(t, t0, t1, (700, 1250, 1.05), (720, 1230, 1.2), E, punch=[(te, 0.1)])
    office(f, L, cam, E, t, dof=1.0)
    f = tint(f, (0.75, 0.75, 0.9))
    u = sp1(E, t - t0 + 0.2, 8, 12)
    E.sprite(f, L["ledger0"], cam, 1.0, 700, 1250 + 500 * (1 - u), 1.05, theta=-3 + 1.2 * math.sin(t * 0.8))
    if t > tj:   # 'Emperor' is written in, letter by letter (crop reveal)
        r = ease((t - tj) / (te - tj + 0.25))
        im = L["ledger1"]
        x0, x1 = 716, 716 + 175
        cw = int(x0 + (x1 - x0) * r)
        key = f"_lg{cw // 6}"
        if key not in L:
            c = L["ledger0"].copy(); c.paste(im.crop((0, 0, cw, im.height)), (0, 0)); L[key] = c
        E.sprite(f, L[key], cam, 1.0, 700, 1250 + 500 * (1 - u), 1.05, theta=-3 + 1.2 * math.sin(t * 0.8))
        qx = 700 + (cw - 500) * 1.05 + 90
        E.sprite(f, L["quill"], cam, 1.0, qx, 1250 + (438 - 350) * 1.05 - 160 + 8 * math.sin(t * 25), 0.9, theta=-10 + 6 * math.sin(t * 20))
    else:
        E.sprite(f, L["quill"], cam, 1.0, 1000, 1180 - 30 * math.sin(t * 2), 0.9, theta=-14)
    return f


def sh_arrest(t, t0, t1, L, E, f):
    ta, ti = W(9, "arrests"), W(9, "insane.")
    cam = camf(t, t0, t1, (880, 1320, 1.12), (880, 1300, 1.25), E, punch=[(ta, 0.1), (ti, 0.05)])
    street(f, L, cam, E, t, dof=0.4)
    passers(f, L, cam, E, t)
    u = ease((t - t0) / 0.9)
    px = 1500 - 330 * u
    pe, ptc = expr_at(t, [(0, "neutral"), (ta - 0.2, "anger")], 0.4)
    yank = 30 * sp1(E, t - ta, 9, 14) if t > ta else 0
    ne, ntc = expr_at(t, [(0, "smug"), (ta, "shock"), (ti, "anger")], 0.2)
    norton(f, L, cam, E, t, 650 + yank, ne, arm="hang", head_ang=kick(t - ntc, 8), bob=kick(t - ta, -14), sway=3 * (t > ta))
    grab = t > ta - 0.15
    patrol(f, L, cam, E, t, px, pe, arm="grab" if grab else "hang", s=1.0, head_ang=kick(t - ptc, 5) + (6 if grab else 0),
           arm_rot=(kick(t - ta, 8) - 4) if grab else 0, bob=walk_bob(t, 5, 12) * (u < 1))
    street_fg(f, L, cam, E)
    return f


def sh_freed(t, t0, t1, L, E, f):
    tf, tm = W(10, "frees"), W(10, "morning")
    cam = camf(t, t0, t1, (760, 1320, 0.98), (760, 1290, 1.1), E, punch=[(tf, 0.06)])
    cell(f, L, cam, E, t)
    e, tc = expr_at(t, [(0, "grief"), (tf, "neutral"), (tm, "smug")], 0.5)
    norton(f, L, cam, E, t, 700, e, arm="hang", s=0.92, head_ang=kick(t - tc, 6) + (8 if t < tf else -4), y=1990)
    bars(f, L, cam, E)
    u = ease((t - tf) / 0.7)
    E.sprite(f, L["door"], cam, 1.1, 710 - 560 * u, 1990 - 660 * 1.1 * 0.95 + 20, 1.1 * 0.95, theta=0)
    extra(f, L, cam, E, t, 5, 3 if t > tf - 0.4 else 0, 1180, 2060, 0.82, flip=True, rot=kick(t - tf, 4))
    return f


def sh_salute(t, t0, t1, L, E, f):
    ts = W(10, "salute")
    cam = camf(t, t0, t1, (720, 1320, 1.02), (720, 1290, 1.12), E, punch=[(ts, 0.08)])
    street(f, L, cam, E, t)
    sal = t >= ts - 0.12
    patrol(f, L, cam, E, t, 1180, "smug" if sal else "neutral", arm="salute" if sal else "hang", s=0.9, d=1.0,
           arm_rot=kick(t - ts, 6), head_ang=-3)
    extra(f, L, cam, E, t, 5, 0, 1380, 1960, 0.66, flip=True, d=0.95)
    u = ease((t - t0) / 1.8)
    nsal = t >= ts + 0.25
    norton(f, L, cam, E, t, 260 + 300 * u, "smug", arm="salute" if nsal else "hang", s=0.95, bob=walk_bob(t, 5, 12) * (u < 1),
           arm_rot=kick(t - ts - 0.25, 7), head_ang=-5)
    street_fg(f, L, cam, E)
    return f


def sh_order(t, t0, t1, L, E, f):
    tb = W(11, "Build")
    cam = camf(t, t0, t1, (600, 1320, 1.3), (640, 1280, 1.45), E, punch=[(tb, 0.1)])
    wharf(f, L, cam, E, t, dof=0.5)
    pt = t >= tb - 0.1
    e, tc = expr_at(t, [(0, "neutral"), (W(11, "wildest"), "smug"), (tb, "anger")], 0.4)
    norton(f, L, cam, E, t, 520, e, arm="point" if pt else "hang", arm_rot=kick(t - tb, 10) - 10, head_ang=kick(t - tc, 6) - 4, bob=kick(t - tb, -12))
    wharf_fg(f, L, cam, E)
    return f


def sh_dream(t, t0, t1, L, E, f):
    tb, to = W(11, "bridge"), W(11, "Oakland.")
    cam = camf(t, t0, t1, (720, 1180, 0.95), (720, 1160, 1.0), E, punch=[(to, 0.05)])
    u = (t - tb) / max(to - tb + 0.3, 0.1)
    wharf(f, L, cam, E, t, sketch=(min(max(u, 0), 1), 1.0))
    norton(f, L, cam, E, t, 160, "smug", arm="point", s=0.9, arm_rot=-12)
    wharf_fg(f, L, cam, E)
    return f


def sh_laughs(t, t0, t1, L, E, f):
    tl = W(12, "laughs.")
    cam = camf(t, t0, t1, (700, 1330, 1.0), (700, 1310, 1.1), E, punch=[(tl, 0.08)])
    street(f, L, cam, E, t)
    for i, (v, x, y, sc, fl) in enumerate([(2, 150, 1940, 0.6, False), (0, 380, 1960, 0.66, False), (1, 1020, 1950, 0.64, True),
                                          (3, 1250, 1970, 0.6, True), (4, 1400, 1930, 0.56, True)]):
        extra(f, L, cam, E, t, v, 2, x, y, sc, flip=fl, k=i * 1.3)
    e, tc = expr_at(t, [(0, "neutral"), (tl - 0.3, "anger")], 0.5)
    norton(f, L, cam, E, t, 700, e, arm="hang", head_ang=kick(t - tc, 7), s=1.0, y=2060)
    street_fg(f, L, cam, E)
    return f


def sh_collapse(t, t0, t1, L, E, f):
    tc_ = W(13, "collapses")
    cam = camf(t, t0, t1, (620, 1450, 1.05), (680, 1560, 1.15), E, punch=[(tc_ + 0.45, 0.06)])
    street(f, L, cam, E, t, life=False)
    E.sprite(f, L["moon"], cam, 0.12, 1050, 350, 1.1)
    walking = t < tc_
    u = ease((t - t0) / (tc_ - t0 + 0.01))
    x = 250 + 200 * min(u, 1)
    if walking:
        norton(f, L, cam, E, t, x, "grief", arm="hang", bob=walk_bob(t, 3.5, 10), head_ang=8)
    else:
        tau = t - tc_
        fall = min((tau / 0.45) ** 2, 1) * 84 + kick(tau - 0.45, 4, 8, 16)
        norton(f, L, cam, E, t, x, "blink" if tau > 0.3 else "shock", arm="hang", sway=fall, head_ang=10)
    street_fg(f, L, cam, E)
    f = night(f, L, cam, E, t)
    for (lx, ly) in [(1277, 900)]:
        E.sprite(f, L["glow"], cam, 1.18, lx, ly, 1.6, alpha=0.85 + 0.1 * math.sin(t * 13))
    return f


def sh_coins(t, t0, t1, L, E, f):
    td = W(13, "dollars")
    cam = camf(t, t0, t1, (700, 2050, 1.6), (720, 2060, 1.8), E, punch=[(td, 0.08)])
    street(f, L, cam, E, t, dof=1.0, life=False)
    u = sp1(E, t - t0, 7, 10)
    E.sprite(f, L["handcoins"], cam, 1.0, 640, 2080 + 30 * (1 - u), 0.9)
    if t > td - 0.4:
        for i in range(3):
            tau = t - td + 0.4 - i * 0.15
            if tau <= 0: continue
            E.sprite(f, L[f"coin{i}"], cam, 1.0, 860 + 220 * min(tau, 0.8) + i * 40, 2120 - 40 * abs(math.sin(tau * 8)) * math.exp(-tau * 3), 0.55, theta=tau * 360)
    f = night(f, L, cam, E, t)
    E.sprite(f, L["glow"], cam, 1.0, 1150, 1800, 2.2, alpha=0.6)
    return f


def sh_crowd(t, t0, t1, L, E, f):
    tt = W(14, "ten")
    cam = camf(t, t0, t1, (700, 1780, 1.35), (700, 1360, 0.9), E, punch=[(tt, 0.05)])
    street(f, L, cam, E, t)
    rows = [(1830, 0.34, 12, 0.84), (1880, 0.4, 11, 0.87), (1935, 0.47, 9, 0.91), (1995, 0.55, 8, 0.95)]
    for r, (y, sc, n, d) in enumerate(rows):
        for i in range(n):
            x = -60 + i * 1520 / (n - 1) + (r % 2) * 60
            extra(f, L, cam, E, t, (i + r * 3) % 4, 1, x, y, sc, flip=(i % 2 == 1), d=d, k=i + r)
    u = sp1(E, t - t0, 6, 9)
    E.sprite(f, L["coffin"], cam, 1.05, 700, 2150, 0.95)
    street_fg(f, L, cam, E)
    f = tint(f, (0.8, 0.83, 0.98), 0.9)
    return f


def sh_bridgeq(t, t0, t1, L, E, f):
    tb = W(15, "bridge?")
    cam = camf(t, t0, t1, (720, 1150, 1.15), (720, 1120, 1.3), E, punch=[(tb, 0.08)])
    wharf(f, L, cam, E, t, sketch=(1.0, 0.55 + 0.35 * math.sin(t * 6) ** 2))
    return f


def sh_bridge(t, t0, t1, L, E, f):
    to, ty = W(15, "opened"), W(15, "thirty-six.")
    cam = camf(t, t0, t1, (720, 1150, 1.25), (720, 1100, 0.95), E, punch=[(ty, 0.06)])
    u = sp1(E, t - to + 0.2, 6, 10) if t > to - 0.2 else 0
    a = min(1, max(0, (t - to + 0.2) / 0.3))
    wharf(f, L, cam, E, t, sketch=(1.0, 1 - a), bridge=(a, 380 * (1 - u)))
    if t > ty:
        E.sprite(f, L["rays"], cam, 0.4, 320, 900, 0.5, theta=t * 30, alpha=0.5 * (1 - ease((t - ty) / 1.2)))
    return f


def sh_final(t, t0, t1, L, E, f):
    tn, to = W(16, "bad…"), W(16, "office.")
    cam = camf(t, t0, t1, (720, 1270, 1.2), (700, 1290, 1.0), E)
    office(f, L, cam, E, t)
    e2, tc2 = expr_at(t, [(0, "neutral"), (tn, "joy"), (to, "smug")], 0.3)
    editor(f, L, cam, E, t, 1100, e2, arm=None, only="bh", head_ang=kick(t - tc2, 5))
    office_desk(f, L, cam, E, t)
    editor(f, L, cam, E, t, 1100, e2, arm="belly" if tn <= t < to else "desk", only="arm")
    bow = t >= W(16, "for")
    sw = (-14 * sp1(E, t - W(16, "for"), 7, 12)) if bow else 0
    if t > to: sw *= max(0, 1 - (t - to) / 0.6)
    e, tc = expr_at(t, [(0, "smug")], 0.4)
    norton(f, L, cam, E, t, 430, e, arm="bow" if bow and t < to + 0.3 else "hang", sway=sw, head_ang=-4)
    office_light(f, L, cam, E, t)
    return f


# ------------------------------------------------------------------ shot table
LOC = {}


def build_shots():
    global SHOTS
    S = [
        (0.0, sh_enter, "of"), (W(1, "and") - 0.85, sh_slam, "of"), (W(1, "Emperor") - 0.12, sh_edshock, "of"),
        (W(2, "San") - 0.1, sh_sfwide, "st"), (W(2, "His") - 0.15, sh_name, "st"),
        (W(3, "Years") - 0.1, sh_rich, "wh"), (W(3, "and") - 0.05, sh_rice, "wh"),
        (W(4, "He") - 0.1, sh_ship, "wh"), (W(4, "sure") - 0.12, sh_soar, "wh"),
        (W(5, "Then") - 0.1, sh_look, "wh"), (W(5, "full") - 0.1, sh_arrive, "wh"), (W(5, "The") - 0.1, sh_crash, "wh"),
        (W(5, "He") - 0.1, sh_loses, "wh"),
        (W(6, "So") - 0.1, sh_coat, "st"), (W(6, "grabs") - 0.15, sh_sword, "st2"), (W(6, "and") - 0.1, sh_emperor, "st"),
        (W(7, "The") - 0.1, sh_joke, "of"), (W(7, "But") - 0.1, sh_along, "st"),
        (W(8, "Some") - 0.1, sh_shop, "st"), (W(8, "census") - 0.25, sh_census, "led"),
        (W(9, "Then") - 0.1, sh_arrest, "st"),
        (W(10, "The") - 0.1, sh_freed, "ce"), (W(10, "and") - 0.1, sh_salute, "st"),
        (W(11, "His") - 0.1, sh_order, "wh"), (W(11, "Build") + 0.35, sh_dream, "wh"),
        (W(12, "Everyone") - 0.1, sh_laughs, "st"),
        (W(13, "In") - 0.1, sh_collapse, "nt"), (W(13, "with") - 0.1, sh_coins, "nt2"),
        (W(14, "About") - 0.1, sh_crowd, "fu"),
        (W(15, "And") - 0.1, sh_bridgeq, "wh"), (W(15, "One") - 0.1, sh_bridge, "wh"),
        (W(16, "Not") - 0.1, sh_final, "of"),
    ]
    S.sort(key=lambda x: x[0])
    SHOTS = S


WHIP = 5 / 30.0


def compose(t, L, T, E):
    i = 0
    for k, (ts, fn, loc) in enumerate(SHOTS):
        if t >= ts: i = k
    t0, fn, loc = SHOTS[i]
    t1 = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else T.dur
    frame = Image.new("RGBA", (E.FW, E.FH), (0, 0, 0, 255))
    frame = fn(t, t0, t1, L, E, frame)
    frame = frame.convert("RGB")
    if i > 0 and SHOTS[i - 1][2] != loc and t - t0 < WHIP:
        frame = E.whip(frame, 1 - (t - t0) / WHIP)
    elif i + 1 < len(SHOTS) and SHOTS[i + 1][2] != loc and t1 - t < 2 / 30:
        frame = E.whip(frame, 0.55)
    return frame
