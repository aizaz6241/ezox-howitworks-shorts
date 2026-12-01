"""'He Sold a Country That Didn't Exist' — Gregor MacGregor & Poyais (1822). Timed to the voice with T.W()."""
import math, os
import numpy as np
from PIL import Image, ImageOps, ImageFilter, ImageDraw
import kit, cast, sets

DUR = 76.75
SET_Z = 1.5
B_LAND = (-100, -100, 1500, 2400)
B_SEA = (-500, -100, 1900, 2400)
SEA_ORIGIN = (500, 100)

MAC_EX = ["neutral", "blink", "smug", "shock", "anger", "joy"]
SET_EX = ["neutral", "blink", "joy", "shock", "grief", "anger"]


# ------------------------------------------------------------------ assets
def build_assets(A):
    def need(n): return not os.path.exists(f"{A}/{n}.png")
    for name in ["j_sky", "j_back", "j_mid", "j_fg", "s_back", "s_mid", "s_fg", "s_shaft", "o_sky", "o_back", "o_front", "o_cliff"]:
        if need(name):
            kit.SHARP[0] = True; kit.raster(getattr(sets, name)(), f"{A}/{name}.png", SET_Z); kit.SHARP[0] = False
    for e in MAC_EX:
        if need("mh_" + e): kit.raster(kit.svg(1000, 1000, cast.mac_head(e)), f"{A}/mh_{e}.png")
    for e in SET_EX:
        if need("sh_" + e): kit.raster(kit.svg(1000, 1000, cast.set_head(e)), f"{A}/sh_{e}.png")
    for name, fn in [("mac_body", cast.mac_body), ("mac_cane", cast.mac_arm_cane), ("mac_point", cast.mac_arm_point),
                     ("mac_book", cast.mac_arm_book), ("set_body", cast.set_body), ("set_bag", cast.set_arm_bag),
                     ("set_fist", cast.set_arm_fist), ("set_note", cast.set_arm_note)]:
        if need(name): kit.raster(kit.svg(1200, 2000, fn()), f"{A}/{name}.png")
    sprites = [("map", cast.poyais_map), ("book", cast.guidebook_open), ("ship", cast.ship), ("tomb", cast.tomb),
               ("flag", cast.flag), ("bars", cast.bars), ("rain", cast.rain_tile), ("chand", sets.chandelier)]
    sprites += [(f"inv{v}", (lambda v=v: cast.investor(v))) for v in range(3)]
    sprites += [(f"nug{i}", (lambda i=i: cast.nugget(3500 + i * 10))) for i in range(3)]
    sprites += [(f"coin{i}", (lambda i=i: cast.coin(3600 + i * 10))) for i in range(2)]
    sprites += [(f"bond{i}", (lambda i=i: cast.bond(3700 + i * 50))) for i in range(2)]
    sprites += [("note", lambda: cast.banknote(3400))]
    sprites += [(f"mosq{w}", (lambda w=w: cast.mosquito(w))) for w in (0, 1)]
    sprites += [(f"bird{w}", (lambda w=w: cast.bird(w))) for w in (0, 1)]
    sprites += [(f"smoke{i}", (lambda i=i: cast.smoke_puff(3800 + i * 7))) for i in range(3)]
    for name, fn in sprites:
        if need(name): kit.raster(fn(), f"{A}/{name}.png")


def setup(L, T):
    from engine import blurred
    for k in ["j_sky", "j_back", "j_mid", "s_back", "s_mid", "o_sky", "o_back", "o_cliff"]:
        L[k + "_blur"] = blurred(L[k], 8)
    for k in ["set_body", "set_bag", "set_fist", "set_note", "mac_body", "mac_cane", "mac_point", "mac_book"] + \
             ["sh_" + e for e in SET_EX] + ["mh_" + e for e in MAC_EX]:
        L[k + "_F"] = ImageOps.mirror(L[k])
    g = Image.new("RGBA", (400, 400), (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((80, 80, 320, 320), fill=(232, 177, 60, 120))
    L["glow"] = g.filter(ImageFilter.GaussianBlur(45))
    L["rain_np"] = np.asarray(L["rain"]).copy()
    global TT
    TT = T


# ------------------------------------------------------------------ helpers
TT = None


def W(i, w=None, n=0):
    return TT.W(i, w, n)


def kick(tau, amp, k=7.0, w=18.0):
    if tau <= 0: return 0.0
    return amp * math.exp(-tau * k) * math.sin(tau * w)


def ease(u):
    u = min(max(u, 0), 1); return u * u * (3 - 2 * u)


MAC = dict(body="mac_body", head="mh_", bp=(600, 1960), neck=(560, 450), hp=(500, 900), sh=(790, 470))
SET = dict(body="set_body", head="sh_", bp=(600, 1960), neck=(540, 350), hp=(500, 980), sh=(650, 420))


def expr_at(t, seq, phase=0.0, period=2.7):
    """seq = [(time, expr)] sorted; returns (expr, time of last change). Auto-blinks on calm faces."""
    e, tc = seq[0][1], -9
    for tt, ee in seq:
        if t >= tt: e, tc = ee, tt
    if e in ("neutral", "smug", "anger", "grief") and (t + phase) % period < 0.1 and t - tc > 0.4:
        return "blink", tc
    return e, tc


def draw_char(frame, L, cam, E, C, feet, s, expr, arm, flip=False, sway=0.0, head_ang=0.0, arm_rot=0.0,
              bob=0.0, breath=1.0, head_off=(0, 0), t=0.0):
    sfx = "_F" if flip else ""
    fx = -1 if flip else 1
    P = lambda p, w: (w - p[0], p[1]) if flip else p
    sb = breath
    th = sway * fx
    feet = (feet[0], feet[1] + 0)
    body = L[C["body"] + sfx]
    E.put(frame, body, E.part_affine(cam, P(C["bp"], 1200), (feet[0], feet[1] + bob * 0.2), th, s * sb))
    nv = E.rot(((C["neck"][0] - C["bp"][0]) / 2 * s * sb * fx, (C["neck"][1] - C["bp"][1]) / 2 * s * sb), th)
    hw = (feet[0] + nv[0] + head_off[0] * fx, feet[1] + nv[1] + bob + head_off[1])
    E.put(frame, L[C["head"] + expr + sfx], E.part_affine(cam, P(C["hp"], 1000), hw, th + head_ang * fx, s))
    if arm:
        sv = E.rot(((C["sh"][0] - C["bp"][0]) / 2 * s * sb * fx, (C["sh"][1] - C["bp"][1]) / 2 * s * sb), th)
        E.put(frame, L[arm + sfx], E.part_affine(cam, P(C["sh"], 1200), (feet[0] + sv[0], feet[1] + sv[1] + bob * 0.5), th + arm_rot * fx, s * sb))


def breath_of(t, k=0.0):
    return 1 + 0.006 * math.sin(2 * math.pi * t / 2.4 + k)


def camf(t, t0, t1, c0, c1, E, bounds, punch=None, drift=1.0, sp=False):
    u = (t - t0) / max(t1 - t0, 1e-3)
    if sp: u = min(E.spring(t - t0, 6, 9), 1.05)
    else: u = ease(u) * 0.75 + min(max(u, 0), 1) * 0.25
    c = E.lerp(c0, c1, u)
    z = c[2]
    if punch:
        for tp, amt in punch:
            if t >= tp: z *= 1 + amt * min(E.spring(t - tp, 10, 14), 1.12)
    c = (c[0] + drift * 7 * math.sin(t * 0.8), c[1] + drift * 5 * math.sin(t * 0.63 + 1), z)
    return E.clamp_cam(c, bounds)


# ------------------------------------------------------------------ set backdrops
def land(frame, L, cam, E, prefix, dof=0.0, t=0.0):
    if prefix == "j":
        E.put_layer(frame, L, "j_sky", cam, 0.12, SET_Z, dof)
        for i, (t0, y0, sc) in enumerate([(-1.0, 640, 0.6), (0.2, 720, 0.5), (3.0, 560, 0.55)]):
            tt = (t - t0) % 14
            E.sprite(frame, L[f"bird{int(t * 8 + i) % 2}"], cam, 0.25, -150 + 140 * tt, y0 + 20 * math.sin(tt * 2.5) - 8 * tt, sc)
        E.put_layer(frame, L, "j_back", cam, 0.35, SET_Z, dof)
    else:
        E.put_layer(frame, L, "s_back", cam, 0.45, SET_Z, dof)
        ch = L["chand"]
        sw = 2.5 * math.sin(t * 1.1)
        E.sprite(frame, L["glow"], cam, 0.6, 700, 420, 2.2, alpha=0.6 + 0.1 * math.sin(t * 9))
        E.sprite(frame, ch, cam, 0.6, 700 + 3 * math.sin(t * 1.1), 380, 0.9, theta=sw)
        E.put_layer(frame, L, "s_mid", cam, 0.75, SET_Z, dof)


def land_fg(frame, L, cam, E, prefix, t=0.0):
    if prefix == "j":
        E.put_layer(frame, L, "j_fg", cam, 1.15, SET_Z)
    else:
        E.put(frame, L["s_shaft"], E.layer_affine(cam, 0.9, SET_Z), 0.8 + 0.12 * math.sin(t * 0.9))
        E.put_layer(frame, L, "s_fg", cam, 1.18, SET_Z)


def sea(frame, L, cam, E, t, dof=0.0, ship=None, cliff=False):
    E.put_layer(frame, L, "o_sky", cam, 0.12, SET_Z, dof, origin=SEA_ORIGIN)
    for i, (t0, y0, sc) in enumerate([(0.0, 600, 0.6), (1.0, 700, 0.5), (2.2, 520, 0.45), (0.5, 820, 0.4)]):
        tt = (t - t0) % 12
        E.sprite(frame, L[f"bird{int(t * 8 + i) % 2}"], cam, 0.3, 1700 - 170 * tt, y0 + 25 * math.sin(tt * 2.2 + i), sc)
    sh = 40 * math.sin(t * 0.7)
    E.put_layer(frame, L, "o_back", cam, 0.5, SET_Z, dof, origin=(SEA_ORIGIN[0] - sh / 1, SEA_ORIGIN[1]))
    if cliff:
        E.put_layer(frame, L, "o_cliff", cam, 0.9, SET_Z, dof, origin=SEA_ORIGIN)
    if ship:
        x, y, sc, flip = ship
        img = L["ship"] if not flip else ImageOps.mirror(L["ship"])
        E.sprite(frame, img, cam, 0.8, x, y + 14 * math.sin(t * 2.1), sc, theta=2.5 * math.sin(t * 1.7))
    return sh


def sea_front(frame, L, cam, E, t):
    sh = 70 * math.sin(t * 0.9 + 1)
    E.put_layer(frame, L, "o_front", cam, 1.2, SET_Z, origin=(SEA_ORIGIN[0] + sh, SEA_ORIGIN[1] - 20 * math.sin(t * 1.3)))


def investors(frame, L, cam, E, t, excite=0.0, xs=(160, 470, 1000, 1290)):
    for i, x in enumerate(xs):
        v = i % 3
        hop = -abs(math.sin(t * 7 + i * 1.3)) * 22 * excite
        bob = 4 * math.sin(t * 1.4 + i)
        sc = 0.62
        E.sprite(frame, L[f"inv{v}"], cam, 0.88, x, 1950 - 650 * sc + hop + bob, sc, theta=2 * math.sin(t * 1.1 + i) + excite * 3 * math.sin(t * 9 + i))


def rain(frame, L, t, amt):
    if amt <= 0.01: return
    a = L["rain_np"]
    oy = int(t * 1500) % 1920; ox = int(t * 380) % 1080
    r = np.roll(np.roll(a, oy, axis=0), -ox, axis=1).copy()
    r[..., 3] = (r[..., 3] * min(amt, 1)).astype(np.uint8)
    frame.alpha_composite(Image.fromarray(r))


def tint(frame, mul, amt=1.0):
    a = np.asarray(frame.convert("RGB"), np.float32)
    m = 1 + (np.array(mul, np.float32) - 1) * amt
    return Image.fromarray(np.clip(a * m, 0, 255).astype(np.uint8)).convert("RGBA")


def falling(frame, L, cam, E, t, t0, names, n, seed, x0=150, x1=1250, y0=300, y1=2000, sc=0.4, speed=600, flutter=0.0, d=1.05):
    if t < t0: return
    rng = np.random.default_rng(seed)
    for i in range(n):
        st = t0 + rng.uniform(0, 1.6)
        tt = t - st
        if tt < 0: continue
        x = rng.uniform(x0, x1) + flutter * 60 * math.sin(tt * 3 + i)
        y = y0 - 300 + tt * speed * rng.uniform(0.8, 1.2)
        if y > y1 + 400: continue
        E.sprite(frame, L[names[i % len(names)]], cam, d, x, y, sc * rng.uniform(0.85, 1.15),
                 theta=rng.uniform(-30, 30) + tt * rng.uniform(-90, 90) * (1 - flutter) + flutter * 25 * math.sin(tt * 4 + i))


# ------------------------------------------------------------------ shots
# Settler feet & Mac feet on the floor plane
def shot_list():
    S = []

    def add(t0, fn): S.append((t0, fn))
    add(0.0, sh_arrive)
    add(W(1, "a"), sh_arrive_close)
    add(W(2, "No"), sh_nocity)
    add(W(2, "Just"), sh_rain_close)
    add(W(3, "How"), sh_rain_med)
    add(W(3, "Rewind."), sh_salon_wide)
    add(W(4, "A"), sh_mac_intro)
    add(W(4, "a", 1), sh_mac_medals)
    add(W(4, "walks"), sh_walk_in)
    add(W(5, "The"), sh_map)
    add(W(5, "a"), sh_point_map)
    add(W(6, "He"), sh_book_up)
    add(W(6, "city."), sh_book_open)
    add(W(7, "Investors"), sh_investors)
    add(W(7, "two-hundred-thousand-pound"), sh_mac_loan)
    add(W(8, "Ordinary"), sh_families)
    add(W(8, "and"), sh_swap)
    add(W(8, "printed"), sh_note)
    add(W(9, "About"), sh_sail)
    add(W(10, "But"), sh_lie)
    add(W(10, "He"), sh_map_gone)
    add(W(11, "Fever"), sh_fever)
    add(W(11, "before"), sh_rescue)
    add(W(12, "And"), sh_twist)
    add(W(12, "Some"), sh_defend)
    add(W(12, "They"), sh_blame)
    add(W(13, "He"), sh_france)
    add(W(13, "sells"), sh_sells_again)
    add(W(13, "Jailed…"), sh_jailed)
    add(W(13, "then"), sh_free)
    add(W(14, "He"), sh_old)
    add(W(14, "buried"), sh_tomb)
    add(W(15, "Never"), sh_never)
    add(W(15, "selling"), sh_end)
    return S


SHOTS = None


# ---- jungle ------------------------------------------------------
CAM_A = (720, 1290, 0.95)


def settler_jungle(frame, L, cam, E, t, x, expr, flip=True, arm="set_bag", head_ang=0.0, s=1.0, bob=0.0, arm_rot=0.0, head_off=(0, 0)):
    draw_char(frame, L, cam, E, SET, (x, 1990), s, expr, arm, flip=flip, sway=0.8 * math.sin(t * 0.9),
              head_ang=head_ang + 1.5 * math.sin(t * 1.3), arm_rot=arm_rot + 1.5 * math.sin(t * 1.1), bob=bob,
              breath=breath_of(t), head_off=head_off)


def sh_arrive(t, t0, t1, L, E, frame):
    cam = camf(t, t0, t1, CAM_A, (700, 1230, 1.12), E, B_LAND)
    land(frame, L, cam, E, "j", t=t)
    E.sprite(frame, L["ship"], cam, 0.35, 1180 + 6 * t, 1150 + 6 * math.sin(t * 2), 0.18, theta=2 * math.sin(t * 1.6))
    E.put_layer(frame, L, "j_mid", cam, 0.72, SET_Z)
    seq = [(0, "neutral"), (W(1, "across"), "blink"), (W(1, "across") + 0.12, "neutral"), (W(1, "ocean…"), "joy"), (W(1, "to"), "neutral")]
    e, tc = expr_at(t, seq, 0.3)
    ha = -6 * ease((t - W(1, "ocean…")) / 0.4) + kick(t - tc, 4)
    settler_jungle(frame, L, cam, E, t, 760, e, head_ang=ha)
    land_fg(frame, L, cam, E, "j", t)
    return frame


def sh_arrive_close(t, t0, t1, L, E, frame):
    tp = W(1, "doesn't")
    cam = camf(t, t0, t1, (770, 1110, 1.7), (760, 1090, 1.8), E, B_LAND, punch=[(tp, 0.14)])
    land(frame, L, cam, E, "j", dof=0.8, t=t)
    E.put_layer(frame, L, "j_mid", cam, 0.72, SET_Z, 0.8)
    seq = [(0, "neutral"), (W(1, "country"), "grief"), (tp, "shock")]
    e, tc = expr_at(t, seq, 0.9)
    rec = -10 * min(E.spring(t - tp, 9, 16), 1.1) if t >= tp else 0
    settler_jungle(frame, L, cam, E, t, 760, e, head_ang=rec + kick(t - tc, 5), head_off=(8 * (t >= tp), -12 * (t >= tp)), arm_rot=-8 * (t >= tp) + kick(t - tp, 10))
    land_fg(frame, L, cam, E, "j", t)
    return frame


def sh_nocity(t, t0, t1, L, E, frame):
    cam = camf(t, t0, t1, (360, 1150, 1.15), (640, 1220, 1.0), E, B_LAND)
    land(frame, L, cam, E, "j", t=t)
    E.put_layer(frame, L, "j_mid", cam, 0.72, SET_Z)
    seq = [(0, "shock"), (W(2, "city.") + 0.2, "grief"), (W(2, "No", 1), "shock"), (W(2, "gold.") + 0.3, "grief")]
    e, tc = expr_at(t, seq)
    turn = W(2, "No", 1)
    settler_jungle(frame, L, cam, E, t, 1000, e, flip=True, head_ang=kick(t - tc, 6) + (4 if t > turn else -3))
    land_fg(frame, L, cam, E, "j", t)
    return frame


def mosquitoes(frame, L, cam, E, t, cx, cy, n, t0):
    for i in range(n):
        tt = t - t0 - i * 0.12
        if tt < 0: continue
        a = tt * (3 + i * 0.4) + i * 1.7
        r = 150 + 50 * math.sin(tt * 2 + i)
        E.sprite(frame, L[f"mosq{int(t * 30 + i) % 2}"], cam, 1.02, cx + r * math.cos(a) * 1.2, cy + r * 0.7 * math.sin(a * 1.3), 0.45, theta=15 * math.sin(a))


def sh_rain_close(t, t0, t1, L, E, frame):
    tr, tm = W(2, "rain…"), W(2, "mosquitoes.")
    cam = camf(t, t0, t1, (760, 1130, 1.75), (750, 1100, 1.95), E, B_LAND, punch=[(tm, 0.1)])
    land(frame, L, cam, E, "j", dof=0.85, t=t)
    E.put_layer(frame, L, "j_mid", cam, 0.72, SET_Z, 0.85)
    seq = [(0, "neutral"), (tr, "grief"), (tm, "shock"), (tm + 0.6, "anger"), (tm + 1.1, "shock")]
    e, tc = expr_at(t, seq, 1.4)
    swat = 6 * math.sin((t - tm) * 14) * math.exp(-(t - tm) * 1.2) if t > tm else 0
    settler_jungle(frame, L, cam, E, t, 760, e, head_ang=swat + kick(t - tc, 5) - 4 * (t > tr), bob=3 * (t > tr))
    mosquitoes(frame, L, cam, E, t, 790, 990, 6, tm - 0.1)
    land_fg(frame, L, cam, E, "j", t)
    frame = tint(frame, (0.82, 0.86, 1.0), ease((t - tr) / 0.6))
    rain(frame, L, t, 0.9 * ease((t - tr) / 0.4))
    return frame


def sh_rain_med(t, t0, t1, L, E, frame):
    cam = camf(t, t0, t1, (720, 1180, 1.35), (700, 1210, 1.2), E, B_LAND)
    land(frame, L, cam, E, "j", t=t)
    E.put_layer(frame, L, "j_mid", cam, 0.72, SET_Z)
    seq = [(0, "grief"), (W(3, "here?"), "shock"), (W(3, "here?") + 0.5, "grief")]
    e, tc = expr_at(t, seq, 0.5)
    settler_jungle(frame, L, cam, E, t, 760, e, head_ang=-9 + kick(t - tc, 5), bob=4)
    mosquitoes(frame, L, cam, E, t, 790, 990, 4, t0 - 2)
    land_fg(frame, L, cam, E, "j", t)
    frame = tint(frame, (0.82, 0.86, 1.0))
    rain(frame, L, t, 0.9)
    return frame


# ---- salon -------------------------------------------------------
def mac(frame, L, cam, E, t, x, expr, arm="mac_cane", flip=False, head_ang=0.0, arm_rot=0.0, bob=0.0, s=1.15, head_off=(0, 0)):
    draw_char(frame, L, cam, E, MAC, (x, 1990), s, expr, arm, flip=flip, sway=0.6 * math.sin(t * 0.8 + 1),
              head_ang=head_ang + 1.2 * math.sin(t * 1.2), arm_rot=arm_rot + 1.2 * math.sin(t * 1.5), bob=bob,
              breath=breath_of(t, 1), head_off=head_off)


def settler_salon(frame, L, cam, E, t, x, expr, arm="set_bag", flip=False, head_ang=0.0, arm_rot=0.0, bob=0.0, head_off=(0, 0)):
    draw_char(frame, L, cam, E, SET, (x, 1990), 1.0, expr, arm, flip=flip, sway=0.8 * math.sin(t * 0.9),
              head_ang=head_ang + 1.5 * math.sin(t * 1.3), arm_rot=arm_rot + 1.5 * math.sin(t * 1.1), bob=bob,
              breath=breath_of(t), head_off=head_off)


def chuckle(t, t0, t1, amp=7):
    return -amp * abs(math.sin((t - t0) * math.pi * 3.3)) if t0 <= t < t1 else 0


def sh_salon_wide(t, t0, t1, L, E, frame):
    cam = camf(t, t0, t1, (700, 760, 1.25), (700, 1240, 0.9), E, B_LAND, sp=True)
    land(frame, L, cam, E, "s", t=t)
    investors(frame, L, cam, E, t, excite=0.3, xs=(220, 560, 900, 1230))
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_mac_intro(t, t0, t1, L, E, frame):
    tp = W(4, "Gregor")
    cam = camf(t, t0, t1, (740, 1350, 1.0), (730, 1200, 1.2), E, B_LAND, punch=[(tp, 0.12)])
    land(frame, L, cam, E, "s", t=t)
    investors(frame, L, cam, E, t, excite=0.15, xs=(200, 1250))
    seq = [(0, "neutral"), (tp, "smug"), (W(4, "MacGregor,") + 0.3, "neutral")]
    e, tc = expr_at(t, seq, 0.2)
    mac(frame, L, cam, E, t, 720, e, head_ang=kick(t - tc, 6) - 5 * (e == "smug"))
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_mac_medals(t, t0, t1, L, E, frame):
    cam = camf(t, t0, t1, (700, 1300, 2.1), (750, 1080, 1.75), E, B_LAND)
    land(frame, L, cam, E, "s", dof=1, t=t)
    seq = [(0, "neutral"), (W(4, "wars,"), "smug")]
    e, tc = expr_at(t, seq, 0.7)
    mac(frame, L, cam, E, t, 720, e, head_ang=kick(t - tc, 5) - 6 * (e == "smug"))
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_walk_in(t, t0, t1, L, E, frame):
    tw, tp = W(4, "walks"), W(4, "prince.")
    cam = camf(t, t0, t1, (720, 1260, 0.88), (760, 1180, 1.02), E, B_LAND, punch=[(tp, 0.1)])
    land(frame, L, cam, E, "s", t=t)
    investors(frame, L, cam, E, t, excite=0.2 + 0.8 * (t > tp), xs=(500, 1330))
    u = ease((t - tw) / 1.4)
    x = 1260 - 300 * u
    step = -abs(math.sin((t - tw) * 6)) * 14 * (0 < t - tw < 1.4)
    seqm = [(0, "neutral"), (W(4, "says"), "joy"), (tp, "smug")]
    em, tcm = expr_at(t, seqm, 0.1)
    seqs = [(0, "neutral"), (W(4, "and") + 0.1, "shock"), (tp + 0.1, "joy")]
    es, tcs = expr_at(t, seqs, 1.1)
    settler_salon(frame, L, cam, E, t, 300, es, head_ang=kick(t - tcs, 5), bob=chuckle(t, tp + 0.2, tp + 0.7, 5))
    mac(frame, L, cam, E, t, x, em, flip=True, head_ang=kick(t - tcm, 6) - 9 * (t > tp) * min(E.spring(t - tp, 9, 18), 1.1), bob=step)
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_map(t, t0, t1, L, E, frame):
    cam = camf(t, t0, t1, (640, 1130, 1.08), (760, 1080, 1.22), E, B_LAND)
    land(frame, L, cam, E, "s", dof=1, t=t)
    u = min(E.spring(t - t0, 9, 14), 1.08)
    E.sprite(frame, L["map"], cam, 1.0, 700, 1000, 0.76 * (0.7 + 0.3 * u), theta=-3 + 2 * math.sin(t * 0.9))
    for k, (dx, dy) in enumerate([(-240, 40), (120, 80), (370, -10)]):     # glints on the gold rivers
        ph = (t * 1.3 + k * 0.4) % 1.6
        if ph < 0.4:
            E.sprite(frame, L["nug0"], cam, 1.0, 700 + dx, 1000 + dy + 60 * ph, 0.25, theta=ph * 200, alpha=1 - ph / 0.4)
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_point_map(t, t0, t1, L, E, frame):
    cam = camf(t, t0, t1, (760, 1220, 1.0), (900, 1180, 1.1), E, B_LAND)
    land(frame, L, cam, E, "s", t=t)
    E.sprite(frame, L["map"], cam, 0.75, 1290, 1300, 0.3, theta=-2)
    seq = [(0, "smug"), (W(5, "green"), "joy"), (W(5, "America.") , "smug")]
    e, tc = expr_at(t, seq, 0.4)
    mac(frame, L, cam, E, t, 560, e, arm="mac_point", head_ang=kick(t - tc, 5) - 4, arm_rot=-6 + kick(t - t0, 10) + 3 * math.sin(t * 3))
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_book_up(t, t0, t1, L, E, frame):
    tb = W(6, "guidebook.")
    cam = camf(t, t0, t1, (800, 1150, 1.3), (810, 1090, 1.45), E, B_LAND, punch=[(tb, 0.08)])
    land(frame, L, cam, E, "s", dof=0.7, t=t)
    arm = "mac_cane" if t < tb - 0.05 else "mac_book"
    seq = [(0, "neutral"), (tb, "joy"), (W(6, "capital"), "smug")]
    e, tc = expr_at(t, seq, 0.4)
    mac(frame, L, cam, E, t, 720, e, arm=arm, head_ang=kick(t - tc, 5) - 5 * (t > tb), arm_rot=kick(t - tb, 14) if t > tb else 0)
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_book_open(t, t0, t1, L, E, frame):
    tr = W(6, "Rivers")
    cam = camf(t, t0, t1, (700, 1110, 1.0), (700, 1060, 1.2), E, B_LAND, punch=[(tr, 0.06)])
    land(frame, L, cam, E, "s", dof=1, t=t)
    u = min(E.spring(t - t0, 9, 14), 1.08)
    E.sprite(frame, L["book"], cam, 1.0, 700, 980, 0.82 * (0.75 + 0.25 * u), theta=2 * math.sin(t * 0.8))
    falling(frame, L, cam, E, t, tr, ["nug0", "nug1", "nug2"], 16, 11, x0=250, x1=1150, y0=500, y1=1500, sc=0.75, speed=900)
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_investors(t, t0, t1, L, E, frame):
    cam = camf(t, t0, t1, (700, 1240, 0.86), (700, 1200, 0.98), E, B_LAND)
    land(frame, L, cam, E, "s", t=t)
    investors(frame, L, cam, E, t, excite=1.0, xs=(170, 470, 960, 1260))
    seq = [(0, "smug"), (W(7, "money"), "joy"), (W(7, "into"), "smug")]
    e, tc = expr_at(t, seq, 0.4)
    mac(frame, L, cam, E, t, 720, e, head_ang=kick(t - tc, 5) - 5, bob=chuckle(t, W(7, "into"), t1, 6))
    falling(frame, L, cam, E, t, W(7, "pour"), ["bond0", "bond1", "coin0", "coin1"], 22, 21, x0=100, x1=1300, y0=500, y1=2000, sc=0.45, speed=480, flutter=0.7)
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_mac_loan(t, t0, t1, L, E, frame):
    tl = W(7, "loan.")
    cam = camf(t, t0, t1, (770, 1110, 1.75), (760, 1090, 1.9), E, B_LAND, punch=[(tl, 0.12)])
    land(frame, L, cam, E, "s", dof=1, t=t)
    e, tc = expr_at(t, [(0, "joy"), (tl, "smug")], 0.6)
    mac(frame, L, cam, E, t, 720, e, head_ang=kick(t - tc, 6) - 7, bob=chuckle(t, tl + 0.15, tl + 0.9, 8))
    falling(frame, L, cam, E, t, t0 - 1.0, ["coin0", "coin1"], 10, 31, x0=250, x1=1250, y0=500, y1=1800, sc=0.42, speed=420, flutter=0.4, d=1.1)
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_families(t, t0, t1, L, E, frame):
    th = W(8, "homes,")
    cam = camf(t, t0, t1, (480, 1260, 1.05), (440, 1150, 1.4), E, B_LAND, punch=[(th, 0.08)])
    land(frame, L, cam, E, "s", t=t)
    investors(frame, L, cam, E, t, excite=0.1, xs=(980, 1300))
    seq = [(0, "neutral"), (W(8, "sell"), "grief"), (th + 0.2, "joy")]
    e, tc = expr_at(t, seq, 0.8)
    settler_salon(frame, L, cam, E, t, 420, e, head_ang=kick(t - tc, 5), arm_rot=kick(t - th, 8))
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_swap(t, t0, t1, L, E, frame):
    ts, td = W(8, "swap"), W(8, "dollars,")
    cam = camf(t, t0, t1, (700, 1260, 0.88), (700, 1180, 1.0), E, B_LAND)
    land(frame, L, cam, E, "s", t=t)
    es, tcs = expr_at(t, [(0, "neutral"), (ts, "joy"), (W(8, "savings"), "neutral"), (td, "joy")], 0.2)
    em, tcm = expr_at(t, [(0, "smug"), (ts + 0.3, "joy"), (td, "smug")], 1.0)
    settler_salon(frame, L, cam, E, t, 330, es, arm="set_bag" if t < td else "set_note", head_ang=kick(t - tcs, 5), arm_rot=kick(t - td, 12) if t >= td else 0)
    mac(frame, L, cam, E, t, 1060, em, flip=True, head_ang=kick(t - tcm, 5) - 4, bob=chuckle(t, td + 0.1, td + 0.8, 6))
    for i in range(5):                         # coins arc from settler to Mac, notes come back
        u = (t - ts - i * 0.18) / 0.8
        if 0 <= u <= 1:
            E.sprite(frame, L[f"coin{i % 2}"], cam, 1.0, 480 + 450 * u, 1500 - 380 * math.sin(math.pi * u), 0.5, theta=u * 360)
        u2 = (t - ts - 0.8 - i * 0.2) / 0.8
        if 0 <= u2 <= 1:
            E.sprite(frame, L["note"], cam, 1.0, 930 - 420 * u2, 1450 - 300 * math.sin(math.pi * u2), 0.32, theta=-20 + u2 * 40)
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_note(t, t0, t1, L, E, frame):
    cam = camf(t, t0, t1, (700, 1080, 1.0), (700, 1040, 1.25), E, B_LAND)
    land(frame, L, cam, E, "s", dof=1, t=t)
    u = min(E.spring(t - t0, 9, 14), 1.08)
    E.sprite(frame, L["note"], cam, 1.0, 700, 960, 1.6 * (0.7 + 0.3 * u), theta=-8 + 6 * math.sin(t * 1.4))
    for k in range(4):
        ph = (t * 1.5 + k * 0.37) % 1.4
        if ph < 0.5:
            E.sprite(frame, L["coin0"], cam, 1.0, 400 + k * 200, 760 + k * 60 + 200 * ph, 0.3, theta=ph * 300, alpha=1 - ph / 0.5)
    land_fg(frame, L, cam, E, "s", t)
    return frame


# ---- sea ---------------------------------------------------------
def sh_sail(t, t0, t1, L, E, frame):
    tp = W(9, "sail")
    cam = camf(t, t0, t1, (500, 1350, 0.85), (900, 1360, 1.05), E, B_SEA, punch=[(tp, 0.12)])
    x = 150 + 260 * (t - t0)
    sea(frame, L, cam, E, t, ship=(x, 1430, 0.8, False))
    sea_front(frame, L, cam, E, t)
    return frame


def sh_france(t, t0, t1, L, E, frame):
    cam = camf(t, t0, t1, (1000, 1330, 0.95), (700, 1350, 1.05), E, B_SEA)
    x = 1300 - 420 * (t - t0)
    sea(frame, L, cam, E, t, ship=(x, 1380, 0.6, True))
    sea_front(frame, L, cam, E, t)
    return frame


def sh_tomb(t, t0, t1, L, E, frame):
    tm = W(14, "military")
    cam = camf(t, t0, t1, (900, 1300, 0.95), (1000, 1250, 1.22), E, B_SEA, punch=[(tm, 0.06)])
    sea(frame, L, cam, E, t, cliff=True)
    E.sprite(frame, L["flag"], cam, 0.9, 1330, 1585, 0.9, theta=3 * math.sin(t * 2.3))
    E.sprite(frame, L["tomb"], cam, 0.9, 1000, 1395, 0.75)
    if t > tm - 0.3:                                   # cannon-salute smoke drifting in
        for i in range(6):
            age = t - tm + 0.3 - i * 0.25
            if age > 0:
                u = min(age / 3.0, 1)
                E.sprite(frame, L[f"smoke{i % 3}"], cam, 0.95, 240 + 220 * u + i * 40, 1600 - 260 * u - i * 30, 0.9 + 1.6 * u,
                         theta=u * 30, alpha=min(1, age / 0.3) * (1 - u) * 0.9)
    sea_front(frame, L, cam, E, t)
    return tint(frame, (1.08, 0.9, 0.78))


# ---- story beats -------------------------------------------------
def sh_lie(t, t0, t1, L, E, frame):
    tl = W(10, "lie.")
    cam = camf(t, t0, t1, (770, 1120, 1.6), (765, 1090, 1.85), E, B_LAND, punch=[(tl, 0.14)])
    land(frame, L, cam, E, "s", dof=1, t=t)
    seq = [(0, "neutral"), (W(10, "Poyais…"), "smug"), (tl, "blink"), (tl + 0.35, "smug")]
    e, tc = expr_at(t, seq, 0.6)
    mac(frame, L, cam, E, t, 720, e, head_ang=kick(t - tc, 5) - 8 * (t > tl), bob=chuckle(t, tl + 0.4, tl + 1.1, 8))
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_map_gone(t, t0, t1, L, E, frame):
    tu = W(10, "up.")
    cam = camf(t, t0, t1, (700, 1100, 1.05), (700, 1060, 1.15), E, B_LAND)
    land(frame, L, cam, E, "s", dof=1, t=t)
    m = np.asarray(L["map"]).copy()
    k = ease((t - W(10, "whole")) / 0.8)                       # the country crumples...
    sx = 1 - 0.55 * k
    img = Image.fromarray(m).resize((max(40, int(1500 * sx)), max(40, int(1000 * (1 - 0.7 * k)))))
    fly = max(0, t - tu)
    E.sprite(frame, img, cam, 1.0, 700 + 900 * fly ** 1.5, 1000 - 500 * fly, 0.76 * (1 - 0.4 * min(fly, 1)), theta=-3 + 25 * k + 300 * fly)
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_fever(t, t0, t1, L, E, frame):
    cam = camf(t, t0, t1, (760, 1160, 1.3), (760, 1110, 1.6), E, B_LAND)
    land(frame, L, cam, E, "j", t=t)
    E.put_layer(frame, L, "j_mid", cam, 0.72, SET_Z)
    seq = [(0, "grief"), (W(11, "half"), "shock"), (W(11, "settlers"), "grief")]
    e, tc = expr_at(t, seq, 0.5, 3.1)
    sag = 6 * ease((t - t0) / 1.5)
    settler_jungle(frame, L, cam, E, t, 760, e, head_ang=10 + kick(t - tc, 4), bob=10 + sag, head_off=(0, sag))
    mosquitoes(frame, L, cam, E, t, 790, 1000, 5, t0 - 2)
    land_fg(frame, L, cam, E, "j", t)
    frame = tint(frame, (0.55, 0.62, 0.98))
    rain(frame, L, t, 1.0)
    return frame


def sh_rescue(t, t0, t1, L, E, frame):
    ts = W(11, "ship")
    cam = camf(t, t0, t1, (820, 1250, 0.95), (880, 1220, 1.05), E, B_LAND, punch=[(ts, 0.08)])
    land(frame, L, cam, E, "j", t=t)
    x = 1600 - 130 * (t - t0)
    E.sprite(frame, ImageOps.mirror(L["ship"]), cam, 0.35, x, 1160 + 6 * math.sin(t * 2), 0.26, theta=2 * math.sin(t * 1.6))
    E.put_layer(frame, L, "j_mid", cam, 0.72, SET_Z)
    seq = [(0, "grief"), (ts, "shock"), (ts + 0.5, "joy")]
    e, tc = expr_at(t, seq, 0.5)
    settler_jungle(frame, L, cam, E, t, 620, e, flip=t < ts, head_ang=kick(t - tc, 6) - 5 * (t > ts), bob=8 * (t < ts))
    land_fg(frame, L, cam, E, "j", t)
    frame = tint(frame, (0.55, 0.62, 0.98), 1 - ease((t - t0) / 1.6) * 0.75)
    rain(frame, L, t, 1 - ease((t - t0) / 1.2))
    return frame


def sh_twist(t, t0, t1, L, E, frame):
    tw = W(12, "twist?")
    cam = camf(t, t0, t1, (760, 1150, 1.4), (760, 1100, 1.55), E, B_LAND, punch=[(tw, 0.12)])
    land(frame, L, cam, E, "s", dof=0.7, t=t)
    e, tc = expr_at(t, [(0, "neutral"), (tw, "shock")], 0.3)
    mac(frame, L, cam, E, t, 720, e, head_ang=kick(t - tc, 6) + 6 * (t > tw), head_off=(-10 * (t > tw), 0))
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_defend(t, t0, t1, L, E, frame):
    td = W(12, "defend")
    cam = camf(t, t0, t1, (700, 1250, 0.9), (620, 1180, 1.05), E, B_LAND, punch=[(td, 0.08)])
    land(frame, L, cam, E, "s", t=t)
    investors(frame, L, cam, E, t, excite=0.4, xs=(690,))
    es, tcs = expr_at(t, [(0, "neutral"), (W(12, "survivors"), "joy"), (td, "anger")], 0.3)
    em, tcm = expr_at(t, [(0, "shock"), (W(12, "him."), "smug")], 0.9)
    fist = t >= td - 0.05
    settler_salon(frame, L, cam, E, t, 330, es, arm="set_fist" if fist else "set_bag", head_ang=kick(t - tcs, 6) + (-6 if fist else 0),
                  arm_rot=(kick(t - td, 14) + 4 * math.sin(t * 9)) if fist else 0, head_off=(14 * fist, 0))
    mac(frame, L, cam, E, t, 1080, em, flip=True, head_ang=kick(t - tcm, 5), bob=chuckle(t, W(12, "him.") + 0.1, t1, 6))
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_blame(t, t0, t1, L, E, frame):
    tb = W(12, "blame")
    cam = camf(t, t0, t1, (430, 1180, 1.45), (440, 1120, 1.65), E, B_LAND, punch=[(W(12, "else."), 0.1)])
    land(frame, L, cam, E, "s", dof=0.6, t=t)
    investors(frame, L, cam, E, t, excite=0.5, xs=(900, 1200))
    e, tc = expr_at(t, [(0, "anger"), (W(12, "everyone"), "shock"), (W(12, "else."), "anger")], 0.3)
    settler_salon(frame, L, cam, E, t, 400, e, arm="set_fist", head_ang=kick(t - tc, 6) - 5 + 3 * math.sin(t * 8),
                  arm_rot=6 * math.sin(t * 10) + kick(t - tb, 10), head_off=(14, 0))
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_sells_again(t, t0, t1, L, E, frame):
    cam = camf(t, t0, t1, (760, 1220, 1.0), (840, 1160, 1.15), E, B_LAND)
    land(frame, L, cam, E, "s", t=t)
    investors(frame, L, cam, E, t, excite=0.9, xs=(180, 1300))
    E.sprite(frame, L["map"], cam, 0.75, 1290, 1300, 0.3, theta=-2)
    e, tc = expr_at(t, [(0, "joy"), (W(13, "all"), "smug")], 0.6)
    mac(frame, L, cam, E, t, 600, e, arm="mac_point", head_ang=kick(t - tc, 5) - 5, arm_rot=-6 + kick(t - t0, 10) + 3 * math.sin(t * 3),
        bob=chuckle(t, W(13, "again."), t1, 6))
    falling(frame, L, cam, E, t, t0, ["bond0", "bond1", "coin0"], 16, 41, x0=100, x1=1300, y0=500, y1=2000, sc=0.45, speed=520, flutter=0.7)
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_jailed(t, t0, t1, L, E, frame):
    tj = t0
    cam = camf(t, t0, t1, (760, 1150, 1.45), (760, 1130, 1.55), E, B_LAND)
    sh = 18 * math.exp(-(t - tj) * 6) * math.sin((t - tj) * 40)
    cam = (cam[0] + sh, cam[1] + sh * 0.6, cam[2])
    land(frame, L, cam, E, "s", dof=0.7, t=t)
    e, tc = expr_at(t, [(0, "shock"), (tj + 0.45, "anger")], 0.3)
    mac(frame, L, cam, E, t, 720, e, head_ang=kick(t - tc, 7) + 6, head_off=(-12, 4))
    drop = min(E.spring(t - tj, 12, 16), 1.06)
    E.sprite(frame, L["bars"], cam, 1.05, 760, -700 + 1800 * drop, 0.62)
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_free(t, t0, t1, L, E, frame):
    tf = W(13, "free.")
    cam = camf(t, t0, t1, (760, 1140, 1.5), (760, 1100, 1.7), E, B_LAND, punch=[(tf, 0.08)])
    land(frame, L, cam, E, "s", dof=0.7, t=t)
    e, tc = expr_at(t, [(0, "anger"), (W(13, "set"), "shock"), (tf, "joy"), (tf + 0.5, "smug")], 0.3)
    mac(frame, L, cam, E, t, 720, e, head_ang=kick(t - tc, 6) - 6 * (t > tf), bob=chuckle(t, tf + 0.5, t1, 6))
    up = ease((t - tf + 0.15) / 0.45)
    E.sprite(frame, L["bars"], cam, 1.05, 760, 1100 - 2300 * up, 0.62)
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_old(t, t0, t1, L, E, frame):
    tpn = W(14, "pension…")
    cam = camf(t, t0, t1, (720, 1260, 1.0), (740, 1130, 1.35), E, B_LAND)
    land(frame, L, cam, E, "s", t=t)
    e, tc = expr_at(t, [(0, "neutral"), (W(14, "old"), "blink"), (W(14, "old") + 0.2, "neutral"), (tpn, "joy")], 0.8, 2.2)
    mac(frame, L, cam, E, t, 720, e, head_ang=kick(t - tc, 5) + 3 * math.sin(t * 0.7), bob=3 * math.sin(t * 2))
    falling(frame, L, cam, E, t, tpn - 0.3, ["coin0", "coin1"], 10, 51, x0=400, x1=1100, y0=500, y1=1800, sc=0.55, speed=700)
    land_fg(frame, L, cam, E, "s", t)
    return tint(frame, (1.08, 0.92, 0.8), ease((t - t0) / 1.5))


def sh_never(t, t0, t1, L, E, frame):
    tc0 = W(15, "convicted…")
    cam = camf(t, t0, t1, (760, 1100, 1.75), (765, 1080, 1.95), E, B_LAND, punch=[(tc0, 0.1)])
    land(frame, L, cam, E, "s", dof=1, t=t)
    e, tc = expr_at(t, [(0, "neutral"), (tc0, "smug")], 0.5)
    mac(frame, L, cam, E, t, 720, e, head_ang=kick(t - tc, 6) - 8 * (t > tc0), bob=chuckle(t, tc0 + 0.3, t1, 8))
    land_fg(frame, L, cam, E, "s", t)
    return frame


def sh_end(t, t0, t1, L, E, frame):
    tdn = W(15, "doesn't")
    # ends on the opening frame so the Short loops
    cam = camf(t, t0, DUR, (700, 1200, 1.15), CAM_A, E, B_LAND)
    land(frame, L, cam, E, "j", t=t)
    E.sprite(frame, L["ship"], cam, 0.35, 1180 + 6 * (t - t0) * 0.3, 1150 + 6 * math.sin(t * 2), 0.18, theta=2 * math.sin(t * 1.6))
    E.put_layer(frame, L, "j_mid", cam, 0.72, SET_Z)
    e, tc = expr_at(t, [(0, "grief"), (W(15, "country"), "neutral"), (tdn, "shock"), (W(15, "exist.") + 0.4, "neutral")], 0.6)
    hold = t < tdn
    settler_jungle(frame, L, cam, E, t, 760, e, arm="set_note" if hold else "set_bag", head_ang=kick(t - tc, 6), arm_rot=kick(t - tdn, 12))
    fly = t - tdn
    if fly > 0:                                         # the worthless note blows away on the wind
        E.sprite(frame, L["note"], cam, 1.02, 640 - 700 * fly, 1150 - 380 * fly + 60 * math.sin(fly * 6), 0.33, theta=-14 + 200 * fly)
    land_fg(frame, L, cam, E, "j", t)
    return frame


# ------------------------------------------------------------------ compose
def compose(t, L, T, E):
    global SHOTS
    if SHOTS is None:
        SHOTS = shot_list()
    idx = 0
    for i, (t0, fn) in enumerate(SHOTS):
        if t >= t0: idx = i
    t0, fn = SHOTS[idx]
    t1 = SHOTS[idx + 1][0] if idx + 1 < len(SHOTS) else DUR
    frame = Image.new("RGBA", (E.FW, E.FH), (0, 0, 0, 255))
    frame = fn(t, t0, t1, L, E, frame) or frame
    img = frame.convert("RGB")
    # blur-whip across every cut (2-3 frames each side)
    d = min(t - t0 if idx > 0 else 9, t1 - t if idx + 1 < len(SHOTS) else 9)
    if d < 0.1:
        img = E.whip(img, 1 - d / 0.1, horizontal=(idx % 3 != 2))
    return img
