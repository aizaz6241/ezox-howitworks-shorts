"""Poyais (1822): original caricatures.
 - 'the Cazique' (Gregor MacGregor as a historical caricature): huge barrel body, pear head with giant black
   mutton chops, tiny eyes, side-worn bicorne with a towering cream plume. Green Poyais uniform, gold epaulettes.
 - 'Angus' the settler (invented ordinary Scot): thin and tall, long neck + Adam's apple, beak nose,
   stick-out ears, tweed flat cap, patched periwinkle jacket, carpet bag.
All coordinates in 2x 'char units'."""
import math, random
import kit
from kit import stroke, outline, fill, shape, ellipse_pts, dot, tick, scatter_ticks, scatter_dots, region_sampler, clipped, svg, INK, FINE, SHARP

# ---------------------------------------------------------------- LOCKED PALETTE (5 colours)
BLUE = "#7d8fe0"; BLUED = "#3b4598"                          # periwinkle / cobalt shade
SK = "#ee774c"; SKD = "#c24c33"; SKL = "#f8a77c"              # orange-red skin (whole cast)
CR = "#f3e7c6"; CRD = "#d3bd8a"                               # cream
GR = "#3f8a5a"; GRD = "#245a3d"                               # jungle / Poyais green
GO = "#e8b13c"; GOD = "#a97520"                               # gold
MOUTH = "#3a0f0a"

LW = 8
TAU = 2 * math.pi


def poly_xy(pts, dx=0, dy=0, s=1.0, f=1):
    return [(dx + f * x * s, dy + y * s) for x, y in pts]


def sparkle(cx, cy, r, seed, color=CR):
    pts = []
    for i in range(8):
        a = math.pi / 4 * i
        rr = r if i % 2 == 0 else r * 0.22
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return fill(pts, color, seed, jit=0.2)


# ================================================================= HANDS
def hand_grip(cx, cy, s=1.0, lit=True, seed=0, ring=False, flip=False):
    f = -1 if flip else 1
    base = SK if lit else SKD
    sh = SKD if lit else BLUED
    X = lambda x: cx + f * x * s
    Y = lambda y: cy + y * s
    E = []
    palm = [(X(-40), Y(-10)), (X(-10), Y(-48)), (X(40), Y(-44)), (X(58), Y(0)), (X(48), Y(48)), (X(0), Y(62)), (X(-38), Y(40))]
    E.append(shape(palm, base, seed, LW * 0.85))
    E.append(fill([(X(-38), Y(30)), (X(0), Y(55)), (X(45), Y(40)), (X(10), Y(66))], sh, seed + 1, 0.9))
    for i in range(4):
        fx = -26 + i * 21
        fy = 46 + abs(i - 1.5) * 4
        fin = [(X(fx - 11), Y(fy - 30)), (X(fx + 10), Y(fy - 32)), (X(fx + 12), Y(fy)), (X(fx + 8), Y(fy + 18)),
               (X(fx), Y(fy + 24)), (X(fx - 9), Y(fy + 18)), (X(fx - 12), Y(fy))]
        E.append(shape(fin, base, seed + 10 + i, LW * 0.7, parts=2))
        E.append(fill([(X(fx - 6), Y(fy + 8)), (X(fx + 6), Y(fy + 7)), (X(fx + 5), Y(fy + 17)), (X(fx), Y(fy + 20)), (X(fx - 5), Y(fy + 16))], sh, seed + 20 + i))
        E.append(tick(X(fx - 2), Y(fy - 8), 0.1, 10, 3, seed + 40 + i, FINE))
        E.append(tick(X(fx + 2), Y(fy - 3), -0.1, 8, 3, seed + 50 + i, FINE))
        if ring and i == 3:
            E.append(shape([(X(fx - 12), Y(fy - 18)), (X(fx + 12), Y(fy - 20)), (X(fx + 12), Y(fy - 10)), (X(fx - 12), Y(fy - 8))], GO, seed + 60, 4, parts=1))
    th = [(X(-38), Y(-8)), (X(-60), Y(-38)), (X(-52), Y(-62)), (X(-30), Y(-60)), (X(-14), Y(-30))]
    E.append(shape(th, base, seed + 70, LW * 0.75, parts=2))
    E.append(fill([(X(-58), Y(-50)), (X(-48), Y(-64)), (X(-38), Y(-58)), (X(-48), Y(-48))], sh, seed + 71))
    for i in range(3):
        E.append(stroke([(X(-20 + i * 22), Y(-30)), (X(-10 + i * 22), Y(-36)), (X(0 + i * 22), Y(-30))], 3.5, seed + 80 + i, FINE))
    return "".join(E)


def hand_fist(cx, cy, s=1.0, seed=0, ring=False):
    """Clenched fist seen from the knuckle side: block palm, 4 curled finger rolls, thumb across, short nails."""
    X = lambda x: cx + x * s; Y = lambda y: cy + y * s
    E = []
    palm = [(X(-50), Y(-30)), (X(0), Y(-56)), (X(52), Y(-40)), (X(60), Y(20)), (X(40), Y(58)), (X(-30), Y(60)), (X(-58), Y(20))]
    E.append(shape(palm, SK, seed, LW * 0.85))
    for i in range(4):
        fx = -36 + i * 24
        roll = [(X(fx - 13), Y(-44)), (X(fx + 12), Y(-48)), (X(fx + 14), Y(-10)), (X(fx + 10), Y(6)), (X(fx - 10), Y(6)), (X(fx - 14), Y(-10))]
        E.append(shape(roll, SKL if i == 1 else SK, seed + 10 + i, LW * 0.6, parts=2))
        E.append(fill([(X(fx - 6), Y(-4)), (X(fx + 6), Y(-4)), (X(fx + 5), Y(5)), (X(fx - 5), Y(5))], SKD, seed + 20 + i))
        E.append(tick(X(fx), Y(-30), 1.57, 10, 3, seed + 30 + i, FINE))
        if ring and i == 3:
            E.append(shape([(X(fx - 13), Y(-24)), (X(fx + 13), Y(-26)), (X(fx + 13), Y(-16)), (X(fx - 13), Y(-14))], GO, seed + 35, 4, parts=1))
    th = [(X(-58), Y(10)), (X(-20), Y(4)), (X(26), Y(10)), (X(30), Y(30)), (X(-20), Y(34)), (X(-60), Y(30))]
    E.append(shape(th, SK, seed + 40, LW * 0.7, parts=2))
    E.append(fill([(X(14), Y(12)), (X(28), Y(14)), (X(28), Y(28)), (X(14), Y(28))], SKD, seed + 41))
    E.append(fill([(X(-50), Y(40)), (X(30), Y(40)), (X(38), Y(58)), (X(-30), Y(60))], SKD, seed + 42, 0.9))
    return "".join(E)


def hand_point(cx, cy, s=1.0, seed=0, ring=False, ang=0.0):
    """Pointing hand (index out along +x, rotated by ang)."""
    c, si = math.cos(ang), math.sin(ang)
    P = lambda x, y: (cx + (x * c - y * si) * s, cy + (x * si + y * c) * s)
    E = []
    palm = [P(-50, -36), P(20, -40), P(46, -20), P(40, 36), P(-10, 46), P(-52, 20)]
    E.append(shape(palm, SK, seed, LW * 0.85))
    idx = [P(30, -40), P(110, -38), P(122, -28), P(112, -16), P(34, -12)]
    E.append(shape(idx, SK, seed + 1, LW * 0.7, parts=2))
    E.append(fill([P(104, -36), P(118, -32), P(116, -22), P(104, -20)], SKD, seed + 2))
    E.append(tick(*P(70, -26), ang + 1.57, 10, 3, seed + 3, FINE))
    for i in range(3):
        y0 = -6 + i * 16
        fin = [P(20, y0 - 2), P(52, y0 - 4), P(58, y0 + 8), P(50, y0 + 16), P(20, y0 + 14)]
        E.append(shape(fin, SKL if i == 0 else SK, seed + 10 + i, LW * 0.55, parts=2))
        E.append(fill([P(46, y0 + 4), P(56, y0 + 6), P(54, y0 + 14), P(46, y0 + 13)], SKD, seed + 20 + i))
        if ring and i == 2:
            E.append(shape([P(30, y0), P(38, y0), P(38, y0 + 16), P(30, y0 + 16)], GO, seed + 25, 3, parts=1))
    th = [P(-20, -36), P(14, -60), P(36, -58), P(26, -40)]
    E.append(shape(th, SK, seed + 30, LW * 0.6, parts=2))
    return "".join(E)


def hand_hang(cx, cy, s=1.0, seed=0):
    E = []
    X = lambda x: cx + x * s; Y = lambda y: cy + y * s
    palm = [(X(-30), Y(-40)), (X(28), Y(-42)), (X(36), Y(10)), (X(22), Y(50)), (X(-20), Y(56)), (X(-36), Y(10))]
    E.append(shape(palm, SKD, seed, LW * 0.85))
    for i in range(3):
        fx = -18 + i * 18
        fin = [(X(fx - 9), Y(40)), (X(fx + 9), Y(40)), (X(fx + 8), Y(78)), (X(fx), Y(86)), (X(fx - 8), Y(78))]
        E.append(shape(fin, SKD, seed + 5 + i, LW * 0.65, parts=2))
        E.append(fill([(X(fx - 5), Y(72)), (X(fx + 5), Y(72)), (X(fx + 3), Y(82)), (X(fx - 3), Y(82))], BLUED, seed + 9 + i))
        E.append(tick(X(fx), Y(56), 0.05, 9, 3, seed + 15 + i, FINE))
    E.append(shape([(X(30), Y(-10)), (X(50), Y(20)), (X(44), Y(44)), (X(28), Y(30))], SKD, seed + 20, LW * 0.6, parts=2))
    return "".join(E)


# ================================================================= FACE PARTS
def eye(cx, cy, rx, ry, expr, seed, near=True, look=0.0):
    E = []
    w = 9 if near else 7
    if expr == "blink":
        E.append(fill(ellipse_pts(cx, cy, rx, ry, 12, seed=seed), SKD, seed))
        E.append(stroke([(cx - rx, cy - 1), (cx, cy + ry * 0.5), (cx + rx, cy - 1)], w, seed + 1))
        for i in range(3):
            E.append(tick(cx - rx * 0.5 + i * rx * 0.5, cy + ry * 0.7, 1.9, 9, 3, seed + 2 + i))
        return "".join(E)
    if expr == "joy":   # happy squint: upturned arc + pushed-up cheek
        E.append(stroke([(cx - rx, cy + ry * 0.3), (cx, cy - ry * 0.7), (cx + rx, cy + ry * 0.3)], w + 1, seed + 1))
        E.append(stroke([(cx - rx * 0.8, cy + ry * 1.0), (cx, cy + ry * 1.3), (cx + rx * 0.8, cy + ry * 1.0)], 3.5, seed + 2, FINE))
        return "".join(E)
    if expr == "shock":
        R = rx * 1.45; Ry = ry * 1.9
        white = ellipse_pts(cx, cy - ry * 0.3, R, Ry, 16, seed=seed)
        E.append(shape(white, CR, seed, w - 2, parts=2))
        E.append(dot(cx + look * R * 0.3, cy - ry * 0.3, max(2.5, ry * 0.2), INK, seed + 3))
        E.append(stroke([(cx - R * 0.7, cy - ry * 0.3 + Ry * 1.25), (cx + R * 0.6, cy - ry * 0.3 + Ry * 1.2)], 3, seed + 8, FINE))
        return "".join(E)
    white = ellipse_pts(cx, cy, rx, ry, 14, seed=seed)
    lid = {"neutral": 0.18, "smug": 0.55, "anger": 0.42, "grief": 0.4}.get(expr, 0.2)
    pr = {"anger": 0.38, "grief": 0.55}.get(expr, 0.62)
    py = {"grief": ry * 0.35}.get(expr, 2)
    px = look * rx * 0.5 + 3
    E.append(fill(white, CR, seed))
    E.append(clipped(white, dot(cx + px, cy + py, ry * pr, INK, seed + 3) + dot(cx + px + 2, cy + py - 3, 2.2, CR, seed + 4), seed))
    ly = cy - ry + 2 * ry * lid
    if expr == "anger":
        lidp = [(cx - rx - 6, cy - ry - 16), (cx + rx + 6, cy - ry - 16), (cx + rx + 4, ly - 6), (cx - rx - 4, ly + 6)]
    elif expr == "grief":
        lidp = [(cx - rx - 6, cy - ry - 16), (cx + rx + 6, cy - ry - 16), (cx + rx + 4, ly + 8), (cx - rx - 4, ly - 4)]
    else:
        lidp = [(cx - rx - 6, cy - ry - 14), (cx + rx + 6, cy - ry - 14), (cx + rx + 4, ly - 2), (cx, ly + ry * 0.15), (cx - rx - 4, ly)]
    E.append(fill(lidp, SKD, seed + 5))
    E.append(stroke([lidp[-1], (cx, (lidp[-1][1] + lidp[2][1]) / 2 + ry * 0.12), lidp[2]], w, seed + 6))
    E.append(stroke([(cx - rx * 0.8, cy + ry * 0.95), (cx + rx * 0.7, cy + ry * 0.9)], 3, seed + 8, FINE))
    return "".join(E)


def brow(x0, y0, x1, y1, expr, w, seed, inner_is_right=True):
    """inner end = end nearer the nose."""
    mid = ((x0 + x1) / 2, (y0 + y1) / 2 - 8)
    if expr == "anger":
        if inner_is_right: y1 += 22; y0 -= 8
        else: y0 += 22; y1 -= 8
        mid = ((x0 + x1) / 2, (y0 + y1) / 2 + 4)
    elif expr == "grief":
        if inner_is_right: y1 -= 18; y0 += 10
        else: y0 -= 18; y1 += 10
    elif expr == "shock":
        y0 -= 34; y1 -= 34; mid = (mid[0], mid[1] - 52)
    elif expr in ("smug",):
        if inner_is_right: y0 -= 14; mid = (mid[0], mid[1] - 22)
        else: y1 -= 14
    elif expr == "joy":
        y0 -= 14; y1 -= 14; mid = (mid[0], mid[1] - 20)
    return stroke([(x0, y0), mid, (x1, y1)], w, seed)


def mouth(mx, my, s, expr, ch, seed, tilt=0.0):
    """Mouth around (mx,my); s = scale (1 ~ 120 units wide). ch = jaw drop already applied to chin."""
    E = []
    P = lambda x, y: (mx + x * s, my + y * s + tilt * x * s)
    if expr in ("neutral", "blink"):
        E.append(stroke([P(-55, 2), P(-15, 6), P(20, 4), P(52, -4)], 7, seed))
        E.append(stroke([P(48, -2), P(58, -10)], 4, seed + 1))
        E.append(stroke([P(-30, 26), P(0, 30), P(26, 25)], 4, seed + 2, FINE))
        return "".join(E)
    if expr == "shock":
        d = ch / s
        outer = [P(-34, -14), P(0, -22), P(34, -14), P(42, 14 + d * .4), P(30, 40 + d), P(0, 50 + d), P(-30, 40 + d), P(-42, 14 + d * .4)]
        inner = [P(-27, -9), P(0, -16), P(27, -9), P(34, 14 + d * .4), P(24, 34 + d), P(0, 42 + d), P(-24, 34 + d), P(-34, 14 + d * .4)]
        inn = fill([P(-60, -30), P(60, -30), P(60, -4), P(-60, -2)], SKD, seed + 2)
        for i in range(4):
            x = -24 + i * 13
            inn += shape([P(x, -12), P(x + 12, -13), P(x + 11, 2), P(x + 6, 5), P(x + 1, 2)], CR, seed + 3 + i, 3, FINE, 1)
        inn += fill([P(-26, 28 + d), P(0, 20 + d), P(26, 28 + d), P(26, 60 + d), P(-26, 60 + d)], SK, seed + 9)
        inn += stroke([P(0, 26 + d), P(0, 40 + d)], 3, seed + 10, FINE)
        E.append(fill(outer, SKD, seed)); E.append(fill(inner, MOUTH, seed + 1))
        E.append(clipped(inner, inn, seed + 1))
        E.append(outline(outer, 7, seed + 11, parts=2))
        return "".join(E)
    if expr in ("joy", "smug"):
        k = 1.0 if expr == "joy" else 0.7
        d = ch / s
        up = -16 if expr == "joy" else -6
        outer = [P(-62, -10 + (8 if expr == "smug" else 0)), P(-20, 0), P(24, -2), P(64, up - 6), P(50, 24 * k + d * .5), P(10, 44 * k + d), P(-30, 38 * k + d * .6), P(-56, 12)]
        inner = [P(-52, -6 + (8 if expr == "smug" else 0)), P(-20, 4), P(24, 2), P(56, up - 2), P(44, 22 * k + d * .5), P(10, 36 * k + d), P(-28, 30 * k + d * .6), P(-48, 10)]
        inn = fill([P(-70, -30), P(70, -30), P(70, 6), P(-70, 10)], SKD, seed + 2)
        for i in range(6):
            x = -44 + i * 16
            y = 4 - i * 1.4 - (2 if i > 3 else 0)
            inn += shape([P(x, y - 6), P(x + 14, y - 7), P(x + 13, y + 9), P(x + 7, y + 12), P(x + 1, y + 9)], CR, seed + 3 + i, 3, FINE, 1)
        inn += fill([P(-30, 26 * k + d), P(30, 22 * k + d), P(30, 60 + d), P(-30, 60 + d)], SK, seed + 12)
        E.append(fill(outer, SKD, seed)); E.append(fill(inner, MOUTH, seed + 1))
        E.append(clipped(inner, inn, seed + 1))
        E.append(outline(outer, 7, seed + 13, parts=2))
        E.append(stroke([P(-72, -18), P(-60, -6)], 5, seed + 14))
        E.append(stroke([P(60, up - 14), P(72, up - 2)], 5, seed + 15))
        return "".join(E)
    if expr == "anger":
        outer = [P(-56, 0), P(-20, -10), P(24, -10), P(56, 0), P(50, 26), P(20, 30), P(-20, 30), P(-52, 26)]
        inner = [P(-48, 3), P(-20, -5), P(24, -5), P(48, 3), P(44, 22), P(20, 25), P(-20, 25), P(-44, 22)]
        inn = fill([P(-60, -20), P(60, -20), P(60, 2), P(-60, 2)], SKD, seed + 2)
        for i in range(6):
            x = -42 + i * 14
            inn += shape([P(x, -3), P(x + 13, -4), P(x + 13, 11), P(x, 12)], CR, seed + 3 + i, 3, FINE, 1)
            inn += shape([P(x + 3, 13), P(x + 15, 12), P(x + 15, 24), P(x + 3, 25)], CRD, seed + 20 + i, 3, FINE, 1)
        E.append(fill(outer, SKD, seed)); E.append(fill(inner, MOUTH, seed + 1))
        E.append(clipped(inner, inn, seed + 1))
        E.append(outline(outer, 7, seed + 13, parts=2))
        E.append(stroke([P(-64, 8), P(-56, 30)], 5, seed + 14)); E.append(stroke([P(64, 8), P(56, 30)], 5, seed + 15))
        return "".join(E)
    if expr == "grief":
        d = ch / s
        outer = [P(-48, 22), P(-20, -4), P(20, -6), P(48, 20), P(30, 30 + d), P(0, 34 + d), P(-30, 32 + d)]
        inner = [P(-38, 20), P(-18, 2), P(18, 0), P(38, 18), P(26, 25 + d), P(0, 28 + d), P(-26, 26 + d)]
        inn = fill([P(-40, 16 + d), P(40, 14 + d), P(40, 40 + d), P(-40, 40 + d)], SK, seed + 2)
        for i in range(3):
            x = -18 + i * 13
            inn += shape([P(x, 22 + d), P(x + 12, 21 + d), P(x + 11, 12 + d), P(x + 1, 13 + d)], CRD, seed + 3 + i, 3, FINE, 1)
        E.append(fill(outer, SKD, seed)); E.append(fill(inner, MOUTH, seed + 1))
        E.append(clipped(inner, inn, seed + 1))
        E.append(outline(outer, 7, seed + 13, parts=2))
        return "".join(E)
    return ""


# ================================================================= THE CAZIQUE (MacGregor caricature)
def mac_head(expr="neutral"):
    """Canvas 1000x1000, neck pivot (500,900). Faces right."""
    ch = {"shock": 46, "joy": 18, "smug": 12, "grief": 10}.get(expr, 0)
    E = []
    H = [(330, 340), (440, 300), (590, 300), (670, 340), (700, 420), (712, 500), (742, 560), (760, 640),
         (762, 720 + ch * .4), (740, 800 + ch), (676, 862 + ch), (560, 880 + ch), (450, 866 + ch * .6), (350, 820),
         (284, 740), (262, 640), (270, 520), (292, 420)]
    E.append(shape([(420, 800), (600, 820), (606, 910), (416, 910)], SKD, 3, LW, parts=2))
    E.append(fill(H, SK, 11))
    sh = fill([(220, 280), (420, 280), (380, 520), (360, 700), (420, 960), (220, 960)], SKD, 12)
    sh += fill([(430, 830 + ch), (600, 850 + ch), (760, 810 + ch), (760, 960), (430, 960)], SKD, 14)
    sh += fill([(600, 560), (660, 545), (712, 580), (680, 610), (620, 605)], SKL, 15)
    sh += scatter_dots(18, region_sampler([(560, 600), (740, 600), (740, 700), (560, 700)]), 14, 2.4, FINE, 0.55)
    E.append(clipped(H, sh, 11))
    E.append(outline(H, LW, 21, parts=4))
    # giant black mutton chop: from under the hat brim, down past the ear, sweeping forward to the mouth corner
    chop = [(330, 380), (420, 372), (452, 450), (470, 540), (520, 620), (590, 700), (612, 740), (580, 790 + ch * .5),
            (520, 820 + ch * .4), (440, 800), (370, 740), (318, 660), (300, 540), (300, 440)]
    E.append(fill(chop, INK, 25))
    rng = random.Random(26)
    for i in range(18):                       # barbed front + bottom edge
        u = i / 17
        x = 452 + (600 - 452) * u + 10 * math.sin(u * 5); y = 450 + (780 - 450) * u
        E.append(tick(x + 12, y + 4, -0.2 + rng.uniform(-0.4, 0.4), 30, 5, 27 + i, INK))
    for i in range(7):
        E.append(tick(440 + i * 22, 812 - i * 3, 1.3 + rng.uniform(-0.3, 0.3), 26, 5, 60 + i, INK))
    for i in range(5):
        E.append(stroke([(340 + i * 18, 420 + i * 6), (370 + i * 20, 560 + i * 10), (420 + i * 22, 700 + i * 8)], 3.5, 50 + i, BLUE, op=0.85))
    # ear sits over the back of the chop
    ear = [(300, 560), (342, 552), (360, 604), (348, 662), (316, 684), (286, 656), (280, 604)]
    E.append(shape(ear, SKD, 22, LW, parts=2))
    E.append(stroke([(336, 572), (316, 590), (314, 624), (330, 652)], 5, 23, FINE))
    # far chop peeking beyond the face
    E.append(fill([(742, 600), (778, 640), (784, 720), (762, 770), (748, 700)], INK, 56))
    # folds: jowl + second chin
    E.append(stroke([(612, 740), (600, 790), (612, 840 + ch * .7)], 5, 40, FINE))
    E.append(stroke([(520, 880 + ch), (600, 890 + ch), (680, 872 + ch)], 5, 43, FINE))
    E.append(stroke([(560, 916 + ch * .8), (640, 914 + ch * .8)], 4, 44, FINE, op=0.8))
    # eyes (tiny, high)
    look = 0.4 if expr in ("smug",) else 0
    E.append(eye(588, 500, 22, 13, expr, 60, near=True, look=look))
    E.append(eye(690, 497, 14, 10, expr, 70, near=False, look=look))
    for k, (dy, op) in enumerate([(22, 1), (34, 0.75)]):
        E.append(stroke([(566, 500 + dy), (590, 506 + dy), (614, 499 + dy)], 4, 74 + k, FINE, op=op))
    E.append(brow(548, 462, 620, 458, expr, 16, 80, True))
    E.append(brow(668, 460, 712, 462, expr, 12, 81, False))
    # bulbous little nose
    nose = [(640, 512), (676, 560), (720, 590), (736, 626), (712, 650), (670, 646), (646, 620)]
    E.append(fill(nose, SKL, 90))
    E.append(clipped(nose, fill([(620, 620), (760, 615), (760, 700), (620, 700)], SK, 91) + scatter_dots(94, (680, 580, 736, 640), 8, 2.3, FINE, 0.7), 90))
    E.append(stroke([(640, 512), (676, 560), (720, 590), (738, 626), (714, 652), (680, 648)], LW, 95))
    E.append(fill(ellipse_pts(694, 634, 10, 6, 10, -0.2, 97), INK, 97))
    E.append(stroke([(664, 648), (650, 640)], 5, 96))
    E.append(mouth(668, 714, 0.9, expr, ch, 200, tilt=-0.06 if expr == "smug" else 0))
    # bicorne worn side-to-side + towering plume
    # towering ostrich plume: chain of lumpy lobes curling back, barbed edges
    spine = [(480, 270), (470, 200), (446, 140), (410, 92), (360, 60), (300, 52), (246, 70), (206, 106)]
    for k, (x, y) in enumerate(spine):
        r = 78 - k * 6
        lobe = ellipse_pts(x, y, r, r * 0.8, 12, seed=120 + k, lump=0.22)
        E.append(fill(lobe, CR, 120 + k))
        E.append(clipped(lobe, fill([(x - r, y), (x + r, y + r * 0.2), (x + r, y + r), (x - r, y + r)], CRD, 130 + k)
                         + scatter_ticks(140 + k, region_sampler(lobe), 10, 16, 3.5, 2.0, FINE, 0.7), 120 + k))
        E.append(outline(lobe, 6, 150 + k, parts=2))
        for j in range(4):
            a = 0.5 + j * 1.4 + k
            E.append(tick(x + r * math.cos(a), y + r * 0.8 * math.sin(a), a, 22, 4, 160 + k * 5 + j, INK))
    E.append(stroke(spine, 5, 199, FINE))
    hat = [(180, 380), (260, 300), (380, 220), (500, 196), (620, 220), (740, 300), (800, 372), (680, 356), (500, 344), (320, 360)]
    E.append(shape(hat, BLUED, 110, LW))
    E.append(clipped(hat, fill([(560, 180), (820, 180), (820, 400), (640, 400)], BLUE, 111, 0.7)
                     + scatter_ticks(112, region_sampler(hat), 30, 10, 3, 0.4, FINE, 0.5), 110))
    E.append(stroke([(190, 376), (320, 356), (500, 342), (680, 352), (796, 370)], 12, 113, GO))
    E.append(stroke([(196, 368), (300, 296), (390, 228)], 7, 114, GO))
    E.append(shape(ellipse_pts(500, 290, 34, 34, 12, seed=115, lump=0.08), GO, 115, 6, parts=2))  # cockade
    E.append(shape(ellipse_pts(500, 290, 16, 16, 10, seed=116), GR, 116, 4, parts=1))
    E.append(sparkle(512, 278, 12, 117))
    return "".join(E)


def mac_body():
    """Canvas 1200x2000, feet pivot (600,1960), neck (560,450), near shoulder (790,470). Barrel body, short legs."""
    E = []
    # boots + cream breeches
    for k, (x0, x1, c) in enumerate([(470, 590, CRD), (600, 740, CR)]):
        leg = [(x0, 1440), (x1, 1440), (x1 - 6, 1700), (x0 + 6, 1700)]
        E.append(shape(leg, c, 300 + k, LW))
        boot = [(x0 - 4, 1690), (x1 + 4, 1690), (x1 + 2, 1900), (x1 + 70, 1920), (x1 + 72, 1958), (x0 - 8, 1958)]
        E.append(shape(boot, INK, 304 + k, LW))
        E.append(stroke([(x1 - 30, 1710), (x1 - 26, 1890)], 7, 306 + k, BLUE, op=0.8))
        E.append(shape([(x0 - 8, 1690), (x1 + 8, 1690), (x1 + 8, 1730), (x0 - 8, 1730)], INK, 308 + k, LW * 0.7, parts=1))
    # far arm (shade) hanging
    far = [(300, 520), (380, 500), (390, 900), (370, 1180), (300, 1186), (276, 900)]
    E.append(shape(far, GRD, 320, LW))
    E.append(shape([(290, 1150), (378, 1146), (382, 1196), (288, 1200)], GO, 321, 6, parts=2))
    E.append(hand_hang(334, 1240, 1.05, 322))
    # barrel coat
    coat = [(330, 470), (450, 410), (640, 405), (790, 440), (880, 560), (930, 780), (940, 1000), (900, 1240),
            (840, 1420), (720, 1470), (560, 1480), (400, 1460), (330, 1300), (300, 1000), (300, 700)]
    E.append(fill(coat, GR, 330))
    sh = fill([(250, 400), (440, 400), (420, 900), (440, 1520), (250, 1520)], GRD, 331)
    sh += fill([(500, 1300), (960, 1150), (960, 1520), (500, 1520)], GRD, 332)
    sh += fill([(860, 520), (900, 520), (940, 900), (910, 900)], SKL, 333, 0.35)
    sh += scatter_ticks(334, region_sampler(coat), 160, 11, 3, 0.9, FINE, 0.5)
    E.append(clipped(coat, sh, 330))
    E.append(outline(coat, LW, 335, parts=5))
    # cream crossbelt + gold sash
    E.append(shape([(470, 420), (530, 410), (860, 1250), (800, 1270)], CR, 340, 6))
    E.append(shape([(330, 1180), (900, 1140), (910, 1220), (336, 1262)], GO, 341, 7))
    E.append(scatter_ticks(342, (340, 1160, 900, 1240), 40, 12, 3, 1.4, GOD, 0.9))
    E.append(shape([(560, 1230), (620, 1226), (640, 1360), (600, 1372), (586, 1300)], GO, 343, 6, parts=2))
    # buttons row
    for i, y in enumerate([560, 660, 760, 860, 960, 1060]):
        E.append(shape(ellipse_pts(700 + 0.12 * (y - 560), y, 13, 12, 8, seed=350 + i), GO, 350 + i, 4, parts=1))
    # medals
    for i, (x, y) in enumerate([(560, 660), (610, 690), (520, 720)]):
        E.append(shape([(x - 14, y - 50), (x + 14, y - 50), (x + 12, y - 10), (x - 12, y - 10)], BLUE, 360 + i, 4, parts=1))
        E.append(shape(ellipse_pts(x, y + 10, 22, 22, 10, seed=365 + i, lump=0.06), GO, 365 + i, 5, parts=2))
        E.append(sparkle(x + 6, y + 4, 9, 368 + i))
    # high collar + cravat
    E.append(shape([(440, 400), (650, 396), (680, 470), (600, 500), (470, 490)], GRD, 370, LW))
    E.append(stroke([(450, 470), (600, 494), (676, 466)], 9, 371, GO))
    E.append(shape([(500, 420), (600, 416), (590, 480), (540, 500), (505, 470)], CR, 372, 6))
    # epaulettes (far + near) with fringe ticks
    for k, (cx, cy, c) in enumerate([(390, 470, GOD), (800, 470, GO)]):
        E.append(shape(ellipse_pts(cx, cy, 86, 34, 14, seed=380 + k, lump=0.05), c, 380 + k, LW * 0.8))
        for i in range(10):
            E.append(stroke([(cx - 72 + i * 16, cy + 22), (cx - 74 + i * 16, cy + 66)], 6, 383 + k * 20 + i, GOD if k else BLUED))
    return "".join(E)


def _mac_sleeve(pts, seed):
    E = [fill(pts, GR, seed)]
    E.append(clipped(pts, fill([(pts[0][0] - 200, pts[0][1] - 100), (pts[0][0] + 20, pts[0][1] - 100), (pts[0][0] + 20, pts[0][1] + 900), (pts[0][0] - 200, pts[0][1] + 900)], GRD, seed + 1, 0.8)
                     + scatter_ticks(seed + 2, region_sampler(pts), 26, 10, 3, 1.0, FINE, 0.5), seed))
    E.append(outline(pts, LW, seed + 3, parts=2))
    return "".join(E)


def mac_arm_cane():
    """Arm down, hand on a gold-knobbed cane planted on the floor."""
    E = []
    E.append(stroke([(990, 1230), (1010, 1950)], 16, 409, INK))
    E.append(stroke([(992, 1240), (1008, 1940)], 6, 410, GOD))
    sl = [(760, 440), (860, 470), (930, 780), (960, 1080), (880, 1110), (820, 820)]
    E.append(_mac_sleeve(sl, 400))
    E.append(shape([(870, 1070), (970, 1050), (980, 1110), (880, 1130)], GO, 405, 6, parts=2))
    E.append(shape(ellipse_pts(990, 1180, 30, 26, 10, seed=411), GO, 411, 6, parts=2))
    E.append(sparkle(1000, 1170, 14, 412))
    E.append(hand_grip(960, 1170, 1.05, True, 413, ring=True))
    return "".join(E)


def mac_arm_point():
    E = []
    up = [(760, 440), (860, 450), (970, 590), (920, 640)]
    E.append(_mac_sleeve(up, 420))
    fo = [(920, 640), (970, 590), (1010, 470), (960, 450)]
    E.append(_mac_sleeve(fo, 425))
    E.append(shape([(950, 470), (1016, 480), (1030, 430), (968, 418)], GO, 430, 6, parts=2))
    E.append(hand_point(1010, 420, 0.95, 431, ring=True, ang=-0.7))
    return "".join(E)


def mac_arm_book():
    """Arm raised, holding the Poyais guidebook up by his face."""
    E = []
    up = [(760, 440), (860, 450), (990, 560), (930, 620)]
    E.append(_mac_sleeve(up, 440))
    fo = [(930, 620), (990, 560), (1010, 330), (950, 320)]
    E.append(_mac_sleeve(fo, 445))
    E.append(shape([(940, 330), (1016, 330), (1012, 280), (944, 280)], GO, 450, 6, parts=2))
    E.append(book_closed(980, 175, 451))
    E.append(hand_grip(976, 270, 0.95, True, 460, ring=True))
    return "".join(E)


def book_closed(cx, cy, seed):
    SHARP[0] = True
    b = [(cx - 110, cy - 150), (cx + 100, cy - 160), (cx + 110, cy + 140), (cx - 100, cy + 150)]
    E = [shape(b, GR, seed, LW)]
    E.append(clipped(b, fill([(cx + 40, cy - 170), (cx + 130, cy - 170), (cx + 130, cy + 160), (cx + 60, cy + 160)], GRD, seed + 1)
                     + scatter_ticks(seed + 2, (cx - 110, cy - 150, cx + 110, cy + 150), 26, 10, 3, 0.8, FINE, 0.5), seed))
    E.append(shape([(cx - 60, cy - 70), (cx + 56, cy - 74), (cx + 60, cy + 10), (cx - 56, cy + 14)], GO, seed + 3, 5))
    E.append(shape(ellipse_pts(cx, cy - 30, 22, 22, 10, seed=seed + 4), GR, seed + 4, 4, parts=1))
    E.append(shape([(cx + 100, cy - 156), (cx + 124, cy - 150), (cx + 132, cy + 136), (cx + 110, cy + 140)], CR, seed + 5, 5))
    SHARP[0] = False
    E.append(sparkle(cx - 80, cy - 120, 16, seed + 6))
    return "".join(E)


# ================================================================= ANGUS the settler
def set_head(expr="neutral"):
    """Canvas 1000x1000, neck pivot (500,980). Long narrow head, beak nose, stick-out ears, flat cap, long neck."""
    ch = {"shock": 50, "joy": 14, "grief": 14, "anger": 0}.get(expr, 0)
    E = []
    # long neck + Adam's apple
    neck = [(440, 760), (560, 770), (566, 1000), (436, 1000)]
    E.append(shape(neck, SK, 3, LW, parts=2))
    E.append(fill([(436, 760), (480, 760), (476, 1000), (436, 1000)], SKD, 4))
    E.append(shape([(548, 860), (574, 870), (570, 905), (546, 900)], SK, 5, 5, parts=1))
    E.append(tick(520, 940, 1.4, 22, 3.5, 6, FINE))
    H = [(400, 300), (500, 270), (600, 290), (640, 360), (650, 460), (660, 560), (664, 640), (650, 720 + ch * .5),
         (610, 800 + ch), (548, 830 + ch), (480, 820 + ch * .6), (430, 760), (400, 660), (386, 540), (384, 420)]
    E.append(fill(H, SK, 11))
    sh = fill([(300, 260), (470, 260), (440, 520), (450, 900), (300, 900)], SKD, 12)
    sh += fill([(480, 800 + ch), (560, 822 + ch), (660, 780 + ch), (660, 900), (480, 900)], SKD, 13)
    sh += fill([(590, 560), (640, 548), (654, 600), (610, 610)], SKL, 14)
    sh += scatter_ticks(15, region_sampler([(470, 680), (640, 680), (620, 800 + ch), (500, 810 + ch)]), 40, 8, 3, 1.3, CRD, 0.9)  # pale stubble
    E.append(clipped(H, sh, 11))
    E.append(outline(H, LW, 21, parts=4))
    # huge stick-out ear
    ear = [(392, 500), (330, 440), (286, 470), (290, 560), (330, 620), (396, 620)]
    E.append(shape(ear, SK, 22, LW, parts=2))
    E.append(fill([(300, 480), (330, 470), (360, 520), (330, 590), (304, 560)], SKD, 23))
    E.append(stroke([(318, 470), (304, 520), (330, 590)], 5, 24, FINE))
    # cheek fold + chin dimple
    E.append(stroke([(612, 660), (590, 700), (592, 740)], 5, 40, FINE))
    E.append(stroke([(560, 800 + ch), (580, 812 + ch)], 4, 41, FINE))
    # eyes close together, droopy bags
    E.append(eye(568, 520, 24, 15, expr, 60, near=True))
    E.append(eye(644, 518, 14, 11, expr, 70, near=False))
    E.append(stroke([(546, 548), (570, 556), (594, 548)], 4, 74, FINE, op=0.8))
    E.append(brow(530, 478, 600, 474, expr, 13, 80, True))
    E.append(brow(630, 476, 664, 480, expr, 10, 81, False))
    # long beak nose
    nose = [(610, 500), (660, 560), (740, 640), (770, 680), (748, 700), (690, 690), (650, 680), (630, 660)]
    E.append(fill(nose, SK, 90))
    E.append(clipped(nose, fill([(620, 670), (790, 660), (790, 720), (620, 720)], SKD, 91) + fill([(640, 530), (652, 528), (712, 600), (700, 606)], SKL, 92), 90))
    E.append(stroke([(608, 502), (660, 560), (740, 640), (772, 680), (750, 702), (700, 694)], LW, 95))
    E.append(fill(ellipse_pts(690, 684, 10, 6, 10, -0.2, 97), INK, 97))
    E.append(stroke([(660, 690), (640, 676)], 5, 96))
    E.append(mouth(620, 742, 0.72, expr, ch, 200))
    # tweed flat cap with a peak
    cap = [(370, 380), (400, 290), (500, 236), (640, 240), (720, 290), (790, 350), (700, 372), (560, 380)]
    E.append(shape(cap, CRD, 110, LW))
    E.append(clipped(cap, fill([(360, 220), (480, 220), (460, 400), (360, 400)], GOD, 111, 0.6)
                     + scatter_ticks(112, region_sampler(cap), 60, 12, 3.5, 0.8, FINE, 0.7)
                     + scatter_ticks(113, region_sampler(cap), 40, 12, 3.5, 2.4, GRD, 0.7), 110))
    E.append(stroke([(560, 380), (680, 368), (788, 352)], 9, 114))
    E.append(dot(520, 250, 9, GOD, 115))
    # hair tuft under the cap
    E.append(fill([(384, 380), (420, 384), (414, 440), (392, 470), (380, 430)], GOD, 116))
    for i in range(4):
        E.append(tick(388 + i * 7, 440 + i * 8, 1.9, 16, 4, 117 + i, GOD))
    return "".join(E)


def set_body():
    """Canvas 1200x2000, feet pivot (600,1960), neck (540,350), near shoulder (650,420). Thin, long legs."""
    E = []
    for k, (x0, x1, c) in enumerate([(490, 570, BLUED), (580, 670, BLUE)]):
        leg = [(x0, 1180), (x1, 1180), (x1 + 4, 1860), (x0 + 4, 1860)]
        E.append(shape(leg, c, 300 + k, LW))
        boot = [(x0 - 6, 1850), (x1 + 6, 1850), (x1 + 60, 1900), (x1 + 62, 1958), (x0 - 10, 1958)]
        E.append(shape(boot, SKD if k else GRD, 304 + k, LW))
        E.append(clipped(boot, fill([(x0 - 20, 1930), (x1 + 80, 1930), (x1 + 80, 1970), (x0 - 20, 1970)], INK, 306 + k), 304 + k))
        for i in range(8):
            E.append(tick(x0 + 16 + (i % 2) * 30, 1220 + i * 80, 1.57, 22, 3, 310 + k * 10 + i, FINE, 0.7))
    # knee patch
    E.append(shape([(596, 1480), (654, 1476), (660, 1540), (598, 1546)], CRD, 330, 5, parts=2))
    for i in range(6):
        E.append(tick(596 + i * 11, 1478, 1.57, 10, 3, 331 + i, INK))
    # far arm hanging
    far = [(430, 420), (490, 410), (470, 800), (450, 1040), (404, 1040), (404, 800)]
    E.append(shape(far, BLUED, 340, LW))
    E.append(hand_hang(428, 1090, 0.9, 341))
    # jacket
    jk = [(440, 380), (520, 340), (600, 340), (670, 380), (700, 520), (706, 800), (720, 1220), (600, 1240), (500, 1236), (430, 1220), (420, 800), (424, 520)]
    E.append(fill(jk, BLUE, 350))
    sh = fill([(380, 330), (500, 330), (480, 1260), (380, 1260)], BLUED, 351)
    sh += scatter_ticks(352, region_sampler(jk), 70, 10, 3, 0.9, FINE, 0.5)
    E.append(clipped(jk, sh, 350))
    E.append(outline(jk, LW, 353, parts=4))
    # shirt + green waistcoat
    E.append(shape([(520, 350), (600, 348), (590, 520), (556, 600), (526, 520)], CR, 360, 6))
    E.append(shape([(520, 470), (556, 600), (600, 470), (640, 520), (630, 1000), (500, 1000), (500, 520)], GR, 361, 6))
    for i in range(4):
        E.append(dot(566, 660 + i * 80, 8, GO, 362 + i))
    E.append(stroke([(520, 350), (556, 380), (600, 350)], 5, 366, FINE))
    # elbow patch on jacket + stitch ticks
    E.append(shape([(640, 760), (690, 756), (694, 830), (642, 836)], CRD, 370, 5, parts=2))
    for i in range(5):
        E.append(tick(640 + i * 13, 758, 1.57, 10, 3, 371 + i, INK))
    return "".join(E)


def _set_sleeve(pts, seed):
    E = [fill(pts, BLUE, seed)]
    E.append(clipped(pts, fill([(pts[0][0] - 220, pts[0][1] - 100), (pts[0][0] + 10, pts[0][1] - 100), (pts[0][0] + 10, pts[0][1] + 900), (pts[0][0] - 220, pts[0][1] + 900)], BLUED, seed + 1, 0.8)
                     + scatter_ticks(seed + 2, region_sampler(pts), 20, 10, 3, 1.0, FINE, 0.5), seed))
    E.append(outline(pts, LW, seed + 3, parts=2))
    return "".join(E)


def carpet_bag(cx, cy, seed):
    bag = [(cx - 130, cy - 40), (cx + 130, cy - 44), (cx + 160, cy + 200), (cx - 160, cy + 204)]
    E = [shape(bag, GR, seed, LW)]
    pat = fill([(cx + 40, cy - 60), (cx + 180, cy - 60), (cx + 180, cy + 220), (cx + 60, cy + 220)], GRD, seed + 1)
    rng = random.Random(seed)
    for r in range(4):
        for c in range(5):
            x = cx - 110 + c * 55 + (r % 2) * 26; y = cy + 10 + r * 48
            pat += fill(ellipse_pts(x, y, 14, 10, 8, seed=seed + 10 + r * 5 + c), GO, seed + 10 + r * 5 + c, 0.9)
            pat += dot(x, y, 4, SKD, seed + 40 + r * 5 + c)
    E.append(clipped(bag, pat, seed))
    E.append(shape([(cx - 140, cy - 54), (cx + 140, cy - 58), (cx + 136, cy - 26), (cx - 136, cy - 22)], GOD, seed + 2, 6, parts=2))
    E.append(stroke([(cx - 60, cy - 50), (cx - 50, cy - 130), (cx + 50, cy - 132), (cx + 60, cy - 54)], 16, seed + 3, INK))
    E.append(stroke([(cx - 56, cy - 56), (cx - 48, cy - 124), (cx + 48, cy - 126)], 5, seed + 4, SKD))
    E.append(sparkle(cx + 100, cy - 40, 12, seed + 5))
    return "".join(E)


def set_arm_bag():
    E = []
    sl = [(630, 380), (700, 400), (740, 760), (760, 1010), (700, 1020), (660, 780)]
    E.append(_set_sleeve(sl, 400))
    E.append(shape([(692, 990), (766, 984), (770, 1030), (694, 1036)], CR, 405, 6, parts=2))
    E.append(carpet_bag(760, 1220, 406))
    E.append(hand_grip(740, 1090, 0.9, True, 430))
    return "".join(E)


def set_arm_fist():
    E = []
    up = [(630, 380), (700, 400), (820, 560), (770, 610)]
    E.append(_set_sleeve(up, 440))
    fo = [(770, 610), (820, 560), (840, 300), (780, 290)]
    E.append(_set_sleeve(fo, 445))
    E.append(shape([(774, 300), (846, 304), (850, 260), (776, 256)], CR, 450, 6, parts=2))
    E.append(hand_fist(812, 196, 1.0, 451))
    return "".join(E)


def set_arm_note():
    """Forearm out, holding a Poyais dollar note up and forward."""
    E = []
    up = [(630, 380), (700, 400), (760, 700), (700, 720)]
    E.append(_set_sleeve(up, 470))
    fo = [(700, 720), (760, 700), (900, 540), (860, 500)]
    E.append(_set_sleeve(fo, 475))
    E.append(shape([(850, 494), (904, 540), (924, 512), (872, 470)], CR, 480, 6, parts=2))
    E.append(f'<g transform="translate(840,330) rotate(-14) scale(0.52)">{banknote_body(481)}</g>')
    E.append(hand_grip(900, 450, 0.85, True, 490))
    return "".join(E)


# ================================================================= EXTRAS: investors (single drawings)
def investor(v):
    """Canvas 600x1300, feet at (300,1280). v=0 round, 1 tall, 2 short with spectacles."""
    rng = random.Random(900 + v)
    E = []
    bw = [150, 110, 130][v]; top = [560, 470, 640][v]; hh = [150, 170, 140][v]
    coat_c = [BLUED, GRD, BLUED][v]
    body = [(300 - bw, top + 80), (300 - bw * 0.7, top), (300 + bw * 0.7, top), (300 + bw, top + 80), (300 + bw * 1.05, 1180), (300 - bw * 1.05, 1180)]
    E.append(shape(body, coat_c, 1000 + v, 7))
    E.append(clipped(body, fill([(300 - bw * 1.2, top), (300 - bw * 0.2, top), (300 - bw * 0.2, 1200), (300 - bw * 1.2, 1200)], INK, 1010 + v, 0.35)
                     + scatter_ticks(1020 + v, region_sampler(body), 30, 10, 3, 0.9, FINE, 0.5), 1000 + v))
    E.append(shape([(300 - 30, top), (300 + 30, top), (300 + 10, top + 120), (300 - 10, top + 120)], CR, 1030 + v, 5, parts=2))
    for k in (-1, 1):
        E.append(shape([(300 + k * bw * 0.5 - 30, 1170), (300 + k * bw * 0.5 + 30, 1170), (300 + k * bw * 0.5 + 40, 1280), (300 + k * bw * 0.5 - 40, 1280)], INK, 1040 + v * 2 + k, 6, parts=1))
    hy = top - hh * 0.9
    head = ellipse_pts(300, hy, hh * 0.7, hh, 14, seed=1050 + v, lump=0.06)
    E.append(shape(head, SK, 1050 + v, 7))
    E.append(clipped(head, fill([(180, hy - 200), (290, hy - 200), (290, hy + 200), (180, hy + 200)], SKD, 1055 + v), 1050 + v))
    E.append(fill([(300 - hh * 0.7, hy + 10), (300 - hh * 0.4, hy - 10), (300 - hh * 0.35, hy + hh * 0.7), (300 - hh * 0.66, hy + hh * 0.4)], [INK, CRD, INK][v], 1060 + v))
    E.append(dot(300 + 20, hy - 10, 7, INK, 1065 + v)); E.append(dot(300 + 70, hy - 12, 5, INK, 1066 + v))
    E.append(stroke([(300 + 50, hy - 4), (300 + 100, hy + 30), (300 + 70, hy + 44)], 6, 1067 + v))
    E.append(stroke([(300 + 20, hy + 70), (300 + 70, hy + 66)], 5, 1068 + v))
    if v == 2:
        E.append(stroke([(300 + 4, hy - 10), (300 + 36, hy - 12)], 3, 1069, GO)); E.append(outline(ellipse_pts(300 + 22, hy - 10, 16, 14, 10, seed=1070), 3.5, 1070, GOD, parts=1))
    hat = [(300 - hh * 0.6, hy - hh * 0.5), (300 - hh * 0.55, hy - hh * 1.6), (300 + hh * 0.6, hy - hh * 1.6), (300 + hh * 0.65, hy - hh * 0.5)]
    E.append(shape(hat, INK, 1075 + v, 7))
    E.append(stroke([(300 - hh * 0.95, hy - hh * 0.5), (300 + hh, hy - hh * 0.52)], 14, 1078 + v))
    E.append(stroke([(300 + hh * 0.4, hy - hh * 1.5), (300 + hh * 0.5, hy - hh * 0.6)], 5, 1080 + v, BLUE, op=0.7))
    return svg(600, 1300, "".join(E))


# ================================================================= PROPS
def poyais_map():
    """Canvas 1500x1000 parchment map: green land, gold rivers, capital, compass, ship route."""
    SHARP[0] = True
    sheet = [(60, 70), (1440, 50), (1460, 940), (40, 960)]
    E = [shape(sheet, CR, 2000, LW)]
    inner = fill([(1000, 0), (1500, 0), (1500, 1000), (800, 1000)], CRD, 2001, 0.7)
    inner += fill([(60, 60), (1460, 60), (1460, 960), (60, 960)], BLUE, 2002, 0.45)
    SHARP[0] = False
    land = [(60, 360), (300, 300), (520, 330), (700, 260), (900, 300), (1100, 240), (1300, 300), (1460, 280), (1460, 960), (60, 960)]
    inner += shape(land, GR, 2003, 7)
    inner += scatter_ticks(2004, region_sampler([(100, 480), (1400, 420), (1400, 940), (100, 940)]), 120, 16, 4, -0.9, GRD, 0.9)
    for i in range(8):     # mountains
        x = 300 + i * 130; y = 760 + (i % 3) * 40
        inner += stroke([(x - 40, y + 30), (x, y - 30), (x + 40, y + 30)], 6, 2010 + i, GRD)
    for k, x0 in enumerate([380, 860, 1180]):   # gold rivers
        pts = [(x0, 320), (x0 + 30, 450), (x0 - 20, 600), (x0 + 40, 760), (x0 + 10, 940)]
        inner += stroke(pts, 14, 2020 + k, GO)
        inner += stroke(pts, 4, 2025 + k, GOD)
        inner += scatter_dots(2030 + k, (x0 - 40, 420, x0 + 60, 900), 10, 6, GO)
    # capital: domes and towers
    cx, cy = 720, 520
    inner += shape([(cx - 120, cy + 60), (cx + 120, cy + 60), (cx + 120, cy - 10), (cx - 120, cy - 10)], CR, 2040, 6)
    inner += shape(ellipse_pts(cx, cy - 20, 50, 46, 12, seed=2041), GO, 2041, 6, parts=2)
    for k in (-1, 1):
        inner += shape([(cx + k * 90 - 14, cy - 10), (cx + k * 90 + 14, cy - 10), (cx + k * 90 + 10, cy - 100), (cx + k * 90, cy - 130), (cx + k * 90 - 10, cy - 100)], CR, 2042 + k, 5)
    inner += sparkle(cx, cy - 90, 34, 2045, GO)
    # sea waves + dotted ship route
    for i in range(14):
        inner += stroke([(100 + i * 95, 160 + (i % 3) * 30), (130 + i * 95, 145 + (i % 3) * 30), (160 + i * 95, 160 + (i % 3) * 30)], 4, 2050 + i, BLUED)
    for i in range(12):
        inner += dot(120 + i * 50, 120 + i * 18, 6, SKD, 2070 + i)
    # compass rose
    inner += sparkle(1300, 150, 70, 2090, GOD) + outline(ellipse_pts(1300, 150, 44, 44, 12, seed=2091), 4, 2091, GOD, parts=1)
    E.append(clipped(sheet, inner, 2000))
    # rolled ends
    for k, x in enumerate([60, 1440]):
        r = [(x - 34, 40), (x + 34, 34), (x + 36, 970), (x - 36, 974)]
        E.append(shape(r, CRD, 2100 + k, LW))
        E.append(stroke([(x + 10, 60), (x + 12, 950)], 5, 2102 + k, GOD))
    return svg(1500, 1000, "".join(E))


def guidebook_open():
    """Canvas 1200x800: open guidebook, city drawing left, text right."""
    E = []
    cov = [(40, 80), (600, 120), (1160, 80), (1170, 740), (600, 770), (30, 740)]
    E.append(shape(cov, GR, 2200, LW))
    SHARP[0] = True
    lp = [(80, 110), (590, 150), (592, 730), (76, 708)]
    rp = [(610, 150), (1120, 110), (1124, 708), (608, 730)]
    E.append(shape(lp, CR, 2201, 6)); E.append(shape(rp, CR, 2202, 6))
    SHARP[0] = False
    E.append(clipped(rp, fill([(600, 140), (680, 140), (680, 740), (600, 740)], CRD, 2203), 2202))
    # city drawing: opera domes, towers, harbour
    cx, cy = 330, 470
    for k, (dx, h) in enumerate([(-170, 140), (-80, 220), (60, 180), (170, 120)]):
        b = [(cx + dx - 50, cy + 120), (cx + dx + 50, cy + 120), (cx + dx + 50, cy + 120 - h), (cx + dx - 50, cy + 120 - h)]
        E.append(outline(b, 5, 2210 + k, FINE, parts=2))
        for r in range(int(h // 50)):
            E.append(tick(cx + dx, cy + 100 - r * 44, 0, 30, 4, 2215 + k * 10 + r, FINE))
    E.append(outline(ellipse_pts(cx - 80, cy - 110, 50, 50, 12, seed=2230), 5, 2230, FINE, parts=2))
    E.append(stroke([(cx - 80, cy - 160), (cx - 80, cy - 200)], 4, 2231, FINE))
    E.append(stroke([(150, 640), (520, 650)], 5, 2232, FINE))
    for i in range(6):
        E.append(stroke([(180 + i * 60, 670), (200 + i * 60, 662), (220 + i * 60, 670)], 3.5, 2233 + i, BLUED))
    for r in range(11):
        y = 200 + r * 44
        x = 660
        rng = random.Random(2240 + r)
        while x < 1060:
            ln = rng.uniform(30, 90)
            E.append(stroke([(x, y), (x + ln, y + 1)], 4, 2250 + r * 20 + int(x), FINE, op=0.8))
            x += ln + 16
    E.append(sparkle(940, 640, 40, 2290, GO))
    E.append(stroke([(600, 150), (600, 735)], 6, 2291))
    return svg(1200, 800, "".join(E))


def nugget(seed):
    pts = ellipse_pts(80, 70, 54, 40, 10, seed=seed, lump=0.25)
    E = [shape(pts, GO, seed, 7)]
    E.append(clipped(pts, fill([(20, 80), (150, 60), (150, 130), (20, 130)], GOD, seed + 1) + scatter_dots(seed + 2, (40, 40, 120, 100), 6, 4, GOD), seed))
    E.append(sparkle(64, 54, 18, seed + 3))
    return svg(160, 140, "".join(E))


def coin(seed):
    E = [shape(ellipse_pts(60, 60, 46, 46, 14, seed=seed), GO, seed, 7)]
    E.append(outline(ellipse_pts(60, 60, 32, 32, 12, seed=seed + 1), 4, seed + 1, GOD, parts=2))
    E.append(fill(ellipse_pts(60, 60, 14, 18, 10, seed=seed + 2), GOD, seed + 2))
    E.append(sparkle(46, 42, 14, seed + 3))
    return svg(120, 120, "".join(E))


def bond_body(seed):
    SHARP[0] = True
    sh = [(20, 20), (580, 16), (584, 380), (16, 384)]
    E = [shape(sh, CR, seed, 7)]
    inner = fill([(400, 0), (600, 0), (600, 400), (330, 400)], CRD, seed + 1)
    inner += outline([(50, 46), (550, 44), (552, 350), (48, 352)], 4, seed + 2, GRD)
    SHARP[0] = False
    for i in range(24):
        inner += tick(60 + i * 20, 62, 0.8, 12, 3, seed + 10 + i, GRD)
        inner += tick(60 + i * 20, 336, -0.8, 12, 3, seed + 40 + i, GRD)
    for r in range(5):
        for c in range(4):
            inner += stroke([(110 + c * 80, 110 + r * 40), (170 + c * 80, 111 + r * 40)], 4, seed + 80 + r * 4 + c, FINE, op=0.8)
    inner += shape(ellipse_pts(460, 270, 46, 46, 12, seed=seed + 5, lump=0.1), GO, seed + 5, 5, parts=2)
    inner += sparkle(460, 270, 24, seed + 6, CR)
    E.append(clipped(sh, inner, seed))
    return "".join(E)


def bond(seed):
    return svg(600, 400, bond_body(seed))


def banknote_body(seed):
    SHARP[0] = True
    sh = [(14, 20), (590, 14), (596, 300), (10, 306)]
    E = [shape(sh, GR, seed, 7)]
    inner = fill([(40, 44), (560, 40), (564, 276), (38, 280)], CR, seed + 1)
    SHARP[0] = False
    inner += fill([(420, 0), (600, 0), (600, 320), (380, 320)], CRD, seed + 2, 0.6)
    oval = ellipse_pts(300, 160, 90, 100, 16, seed=seed + 3)
    inner += shape(oval, CRD, seed + 3, 5)
    # tiny plumed-bicorne portrait inside the oval
    inner += fill(ellipse_pts(300, 180, 44, 56, 12, seed=seed + 4), SK, seed + 4) + fill([(256, 200), (290, 220), (290, 240), (262, 230)], INK, seed + 5)
    inner += shape([(240, 140), (300, 118), (362, 140), (330, 150), (270, 150)], BLUED, seed + 6, 4, parts=1)
    inner += stroke([(290, 120), (276, 80), (270, 60)], 9, seed + 7, CR)
    for k, (x, y) in enumerate([(90, 90), (510, 90), (90, 230), (510, 230)]):
        inner += sparkle(x, y, 30, seed + 10 + k, GO)
        inner += outline(ellipse_pts(x, y, 34, 34, 10, seed=seed + 15 + k), 3.5, seed + 15 + k, GRD, parts=1)
    for r in range(3):
        inner += stroke([(140, 130 + r * 34), (190, 131 + r * 34)], 4, seed + 20 + r, FINE)
        inner += stroke([(410, 130 + r * 34), (460, 131 + r * 34)], 4, seed + 25 + r, FINE)
    E.append(clipped(sh, inner, seed))
    return "".join(E)


def banknote(seed):
    return svg(610, 320, banknote_body(seed))


def ship(flag=GR):
    """Canvas 1000x1000 brig, waterline ~ y 780."""
    E = []
    for k, (x, top) in enumerate([(380, 90), (640, 130)]):
        E.append(stroke([(x, 760), (x, top)], 16, 2400 + k))
        for j, (w, y0, y1) in enumerate([(200, top + 40, top + 230), (250, top + 250, top + 470), (270, top + 490, top + 650)]):
            sail = [(x - w / 2, y0), (x + w / 2, y0), (x + w / 2 + 16, y1), (x - w / 2 + 6, y1 + 10)]
            E.append(shape(sail, CR, 2410 + k * 10 + j, 7))
            E.append(clipped(sail, fill([(x + 10, y0 - 10), (x + w, y0 - 10), (x + w, y1 + 20), (x + 20, y1 + 20)], CRD, 2420 + k * 10 + j), 2410 + k * 10 + j))
            E.append(stroke([(x - w / 2 + 10, (y0 + y1) / 2), (x, (y0 + y1) / 2 + 14), (x + w / 2, (y0 + y1) / 2)], 3.5, 2430 + k * 10 + j, FINE))
        E.append(fill([(x, top - 40), (x + 90, top - 26), (x + 4, top - 6)], flag, 2440 + k))
    E.append(stroke([(380, 100), (900, 640)], 4, 2445))
    E.append(stroke([(640, 140), (940, 620)], 4, 2446))
    hull = [(120, 640), (900, 650), (860, 780), (760, 820), (220, 820), (150, 760)]
    E.append(shape(hull, BLUED, 2450, 9))
    E.append(stroke([(140, 700), (880, 706)], 12, 2451, GO))
    for i in range(7):
        E.append(shape([(220 + i * 90, 730), (250 + i * 90, 730), (250 + i * 90, 756), (220 + i * 90, 756)], INK, 2452 + i, 3, parts=1))
    E.append(stroke([(890, 650), (990, 600)], 10, 2460))
    return svg(1000, 1000, "".join(E))


def mosquito(w):
    E = []
    a = -0.5 if w else 0.3
    E.append(fill(ellipse_pts(70, 56, 30, 9, 10, 0.2, 2500), INK, 2500))
    E.append(dot(40, 48, 9, INK, 2501))
    E.append(stroke([(34, 48), (6, 54)], 3, 2502))
    for i in range(3):
        E.append(stroke([(60 + i * 10, 60), (50 + i * 14, 84), (44 + i * 16, 96)], 2.5, 2503 + i))
    for k in (0, 1):
        wing = ellipse_pts(64 + k * 10, 40 + a * 30, 22, 9, 10, a - 0.4 * k, 2510 + k)
        E.append(fill(wing, CR, 2510 + k, 0.7))
        E.append(outline(wing, 2.5, 2512 + k, FINE, parts=1))
    return svg(140, 110, "".join(E))


def bird(wing):
    a = -0.55 if wing else 0.45
    E = [stroke([(0, 0), (-26, 22 * a - 6), (-50, 14 * a + 2)], 7, 2600),
         stroke([(0, 0), (26, 22 * a - 6), (50, 14 * a + 2)], 7, 2601), dot(0, 2, 5, INK, 2602)]
    return svg(120, 80, f'<g transform="translate(60,40)">{"".join(E)}</g>')


def rain_tile():
    rng = random.Random(2700)
    E = []
    for i in range(160):
        x, y = rng.uniform(0, 1080), rng.uniform(0, 1920)
        ln = rng.uniform(40, 90)
        E.append(stroke([(x, y), (x - ln * 0.25, y + ln)], rng.uniform(2.5, 4.5), 2700 + i, CR, taper=ln * 0.4, wob=0.1, op=0.55))
    return svg(1080, 1920, "".join(E))


def bars():
    """Canvas 1300x2100 iron cell bars (transparent between)."""
    E = []
    for i in range(7):
        x = 90 + i * 186
        b = [(x - 22, 0), (x + 22, 0), (x + 22, 2100), (x - 22, 2100)]
        E.append(shape(b, BLUED, 2800 + i, 8, parts=2))
        E.append(stroke([(x + 8, 10), (x + 8, 2090)], 6, 2810 + i, BLUE, op=0.8))
    for k, y in enumerate([200, 1250]):
        cb = [(0, y - 30), (1300, y - 30), (1300, y + 30), (0, y + 30)]
        E.append(shape(cb, BLUED, 2820 + k, 8, parts=3))
        for i in range(7):
            E.append(dot(90 + i * 186, y, 9, INK, 2830 + k * 10 + i))
    return svg(1300, 2100, "".join(E))


def tomb():
    """Canvas 1100x1100: stone tomb, bicorne + sword on top, gold plaque, laurel."""
    E = []
    SHARP[0] = True
    box = [(150, 560), (950, 560), (950, 1060), (150, 1060)]
    E.append(shape(box, CR, 2900, LW))
    inner = fill([(620, 540), (980, 540), (980, 1080), (520, 1080)], CRD, 2901)
    rng = random.Random(2902)
    for j in range(8):
        y = 620 + j * 60
        x = 150
        while x < 950:
            ln = rng.uniform(90, 220)
            inner += stroke([(x, y), (x + ln, y + rng.uniform(-2, 2))], 4, 2903 + j * 40 + int(x) % 40, FINE, op=0.8)
            x += ln + rng.uniform(20, 40)
    cx, cy = 300, 700
    pts = [(cx, cy)]
    for s in range(5):
        cx += rng.uniform(-20, 30); cy += rng.uniform(30, 60); pts.append((cx, cy))
    inner += stroke(pts, 4.5, 2990, FINE) + stroke([pts[2], (pts[2][0] + 40, pts[2][1] + 20)], 3.5, 2991, FINE)
    E.append(clipped(box, inner, 2900))
    slab = [(110, 500), (990, 500), (1000, 570), (100, 570)]
    E.append(shape(slab, CRD, 2995, LW))
    plaque = [(400, 700), (700, 700), (700, 860), (400, 860)]
    E.append(shape(plaque, GO, 2996, 6))
    SHARP[0] = False
    for r in range(3):
        E.append(stroke([(440, 740 + r * 40), (660, 741 + r * 40)], 4, 2997 + r, GOD))
    # laurel wreath
    for k in (-1, 1):
        for i in range(7):
            a = math.pi / 2 + k * (0.3 + i * 0.32)
            x, y = 550 + 160 * math.cos(a), 960 + 70 * math.sin(a) - 80
            E.append(fill(ellipse_pts(x, y, 22, 10, 8, a, 3000 + i + k * 10), GR, 3000 + i + k * 10))
    # sword lying on the slab
    E.append(stroke([(220, 470), (820, 440)], 18, 3020, CR))
    E.append(stroke([(220, 470), (820, 440)], 5, 3021, CRD))
    E.append(shape([(820, 400), (850, 400), (854, 490), (824, 490)], GO, 3022, 5, parts=1))
    E.append(stroke([(850, 445), (940, 440)], 16, 3023))
    E.append(sparkle(500, 450, 26, 3024))
    # bicorne + plume on top
    hat = [(360, 470), (420, 400), (520, 360), (620, 362), (720, 400), (780, 470), (680, 456), (520, 452)]
    E.append(shape(hat, BLUED, 3030, LW))
    E.append(stroke([(370, 466), (520, 450), (776, 466)], 10, 3031, GO))
    plume = [(520, 380), (500, 280), (470, 200), (520, 190), (556, 280), (560, 370)]
    E.append(shape(plume, CR, 3032, 7))
    E.append(scatter_ticks(3033, region_sampler(plume), 14, 14, 3, 2.2, FINE, 0.7))
    return svg(1100, 1100, "".join(E))


def flag():
    f = [(20, 20), (300, 30), (290, 200), (20, 190)]
    E = [stroke([(14, 0), (14, 400)], 10, 3100), shape(f, GR, 3101, 7)]
    E.append(clipped(f, fill([(20, 110), (300, 110), (300, 210), (20, 210)], GRD, 3102), 3101))
    E.append(sparkle(150, 100, 40, 3103, GO))
    return svg(320, 410, "".join(E))


def smoke_puff(seed):
    pts = ellipse_pts(70, 60, 54, 40, 12, seed=seed, lump=0.18)
    return svg(140, 120, shape(pts, CRD, seed, 5, FINE, 2) + fill(ellipse_pts(56, 50, 26, 14, 8, seed=seed + 1), CR, seed + 1, 0.9))


def splash(seed):
    E = []
    for i in range(7):
        a = math.pi + i * math.pi / 6
        E.append(stroke([(100, 100), (100 + 70 * math.cos(a), 100 + 70 * math.sin(a))], 7, seed + i, CR, op=0.9))
    return svg(200, 140, "".join(E))
