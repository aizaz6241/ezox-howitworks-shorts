"""Reference story (10 s test): 'The man who sold the Eiffel Tower' — Paris, 1925.
Shows how a story plugs into engine.py: assets, rig, camera keys, acting beats, life in the background.
A real daily story times every beat with T.W(line_id, "word") instead of fixed seconds."""
import math, os
import kit, cast, sets

DUR = 10.0
SET_Z = 1.5                         # set raster px per world unit
BOUNDS = (-100, -100, 1500, 2400)   # world rect of the set
# Captions-only test (no voice). With a voice project, delete CAPS: the engine times captions to the words.
CAPS = [(0.15, 1.3, "PARIS, 1925."), (1.3, 2.4, "THIS MAN"), (2.4, 3.5, "IS SELLING"),
        (3.5, 4.6, "THE EIFFEL TOWER"), (4.6, 5.7, "FOR SCRAP!"), (5.7, 6.8, "THEN HE"),
        (6.8, 7.9, "CAME BACK..."), (7.9, 10.0, "TO SELL IT AGAIN!")]


def build_assets(A):
    def need(n): return not os.path.exists(f"{A}/{n}.png")
    for name, fn in [("sky", sets.sky), ("back", sets.back), ("mid", sets.mid), ("fg", sets.fg), ("glow", sets.lamp_glow)]:
        if need(name):
            kit.SHARP[0] = True; kit.raster(fn(), f"{A}/{name}.png", SET_Z); kit.SHARP[0] = False
    for e in ["neutral", "blink", "look", "smug"]:
        if need("head_" + e): kit.raster(kit.svg(1000, 1000, cast.head(e)), f"{A}/head_{e}.png")
    for name, fn in [("body", cast.body), ("arm_low", cast.arm_low), ("arm_up", cast.arm_up)]:
        if need(name): kit.raster(kit.svg(1200, 2000, fn()), f"{A}/{name}.png")
    for w in (0, 1):
        if need(f"bird{w}"): kit.raster(cast.bird(w), f"{A}/bird{w}.png")
    for i in range(3):
        if need(f"smoke{i}"): kit.raster(cast.smoke_puff(700 + i), f"{A}/smoke{i}.png")


def setup(L, T):
    from engine import blurred
    for k in ("sky", "back", "mid"):
        L[k + "_blur"] = blurred(L[k])


CA = (690, 1150, 1.0); CB = (715, 1120, 1.12); CC = (830, 1075, 1.85)
CD = (560, 1170, 1.25); CE = (668, 990, 2.0); CF = (676, 975, 2.3)


def camera(t, E):
    sp, sm, lp = E.spring, E.smooth, E.lerp
    if t < 2.35:
        c = lp(CA, CB, sm(t / 2.35) * 0.6 + t / 2.35 * 0.4)
    elif t < 4.55:                                   # punch-in on the deed
        c = lp(CB, CC, min(sp(t - 2.35, 10, 14), 1.06))
        c = (c[0] + 18 * (t - 2.35), c[1] - 6 * (t - 2.35), c[2] + 0.03 * (t - 2.35))
    elif t < 5.7:                                    # drift left: tower comes into view with parallax
        C2 = (CC[0] + 39.6, CC[1] - 13, CC[2] + 0.066)
        c = lp(C2, CD, sm((t - 4.55) / 1.15))
    elif t < 7.9:                                    # slow push-in on the face
        c = lp(CD, CE, sm((t - 5.7) / 2.2))
    else:                                            # punch-in on the smug reveal
        c = lp(CE, CF, sp(t - 7.9, 8, 15))
        c = (c[0] + 4 * math.sin(t * 1.7), c[1] - 6 * (t - 7.9), c[2] + 0.02 * (t - 7.9))
    c = (c[0] + 6 * math.sin(t * 0.8), c[1] + 4 * math.sin(t * 0.6 + 1), c[2])
    return E.clamp_cam(c, BOUNDS)


FEET = (720, 1980); BODY_P = (560, 1960); NECK = (500, 330); SHOULDER = (690, 400); HEAD_P = (480, 900)
BLINKS = [(1.0, 1.1), (3.9, 4.0), (6.5, 6.6), (9.35, 9.45)]


def acting(t, E):
    sp, sm = E.spring, E.smooth
    st = {"sway": 0.7 * math.sin(t * 0.9), "breath": 1 + 0.005 * math.sin(2 * math.pi * t / 2.4)}
    if t < 2.4: st["arm"], st["arm_rot"] = "arm_low", 0
    elif t < 5.6: st["arm"], st["arm_rot"] = "arm_up", 16 * (1 - sp(t - 2.4, 11, 20)) + 1.2 * math.sin(t * 2.1)
    else: st["arm"], st["arm_rot"] = "arm_low", -12 * (1 - sp(t - 5.6, 11, 20))
    expr = "neutral"
    if 4.6 <= t < 5.65: expr = "look"
    if t >= 7.9: expr = "smug"
    if any(a <= t < b for a, b in BLINKS) and expr != "smug": expr = "blink"
    st["expr"] = expr
    ang = 1.2 * math.sin(t * 1.3)
    if 2.4 <= t < 3.2: ang += 4 * math.sin((t - 2.4) / 0.8 * math.pi) * (1 - (t - 2.4) / 0.8)
    if 4.6 <= t < 5.65: ang += -3 * sm((t - 4.6) / 0.3)
    if t >= 7.9:
        ang += -9 * sp(t - 7.9, 9, 18); st["sway"] += -1.5 * sp(t - 7.9, 9, 18)
    st["head_ang"] = ang
    st["bob"] = -7 * abs(math.sin((t - 8.35) * math.pi * 3.3)) if 8.35 <= t < 9.25 else 0   # silent chuckle
    return st


def compose(t, L, T, E):
    from PIL import Image
    cam = camera(t, E)
    dof = min(max((cam[2] - 1.55) / 0.5, 0), 1)      # set goes out of focus behind close-ups
    frame = Image.new("RGBA", (E.FW, E.FH), (0, 0, 0, 255))
    E.put_layer(frame, L, "sky", cam, 0.12, SET_Z, dof)
    for i, (t0, y0, sc) in enumerate([(0.0, 720, 0.55), (0.4, 790, 0.45), (5.2, 640, 0.5)]):   # birds
        tt = t - t0
        if 0 <= tt <= 6:
            E.sprite(frame, L[f"bird{int(t * 8 + i) % 2}"], cam, 0.25, 1550 - 330 * tt, y0 + 20 * math.sin(tt * 2.5) - 15 * tt, sc)
    E.put_layer(frame, L, "back", cam, 0.35, SET_Z, dof)
    for i in range(7):                                                                         # chimney smoke
        age = (t + i * 1.4) % 9.8; u = age / 9.8
        E.sprite(frame, L[f"smoke{i % 3}"], cam, 0.35, 83 + 120 * u + 14 * math.sin(age * 1.3 + i), 1220 - 520 * u,
                 0.4 + 1.1 * u, theta=u * 40, alpha=min(1, age / 0.6) * (1 - u) ** 1.2 * 0.8)
    E.put_layer(frame, L, "mid", cam, 0.72, SET_Z, dof)
    # jointed cut-out rig: body -> head on the neck, arm on the shoulder
    st = acting(t, E)
    sb, th, bob = st["breath"], st["sway"], st["bob"]
    E.put(frame, L["body"], E.part_affine(cam, BODY_P, FEET, th, sb))
    nv = E.rot(((NECK[0] - BODY_P[0]) / 2 * sb, (NECK[1] - BODY_P[1]) / 2 * sb), th)
    E.put(frame, L["head_" + st["expr"]], E.part_affine(cam, HEAD_P, (FEET[0] + nv[0], FEET[1] + nv[1] + bob), th + st["head_ang"], 1.0))
    sv = E.rot(((SHOULDER[0] - BODY_P[0]) / 2 * sb, (SHOULDER[1] - BODY_P[1]) / 2 * sb), th)
    E.put(frame, L[st["arm"]], E.part_affine(cam, SHOULDER, (FEET[0] + sv[0], FEET[1] + sv[1] + bob * 0.4), th + st["arm_rot"], 1.0))
    E.put_layer(frame, L, "fg", cam, 1.15, SET_Z)
    E.put(frame, L["glow"], E.layer_affine(cam, 1.15, SET_Z), 0.75 + 0.15 * math.sin(t * 11) + 0.1 * math.sin(t * 23 + 1))
    return frame.convert("RGB")
