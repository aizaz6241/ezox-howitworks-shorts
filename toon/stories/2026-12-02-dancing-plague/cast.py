"""The Dancing Plague (Strasbourg, 1518): original caricatures.
 - 'Troffea' (historical caricature, Frau Troffea): rake-thin and tall, a towering starched cream coif with
   two stiff wings, long jutting chin, hollow cheeks, frizz of black hair, red laced bodice, cobalt skirt, clogs.
 - 'the Doktor' (invented town physician): a giant egg of a man, wide floppy red bonnet, tiny round spectacles
   on a bulb nose, forked black chin beard, cobalt robe with ochre fur trim, a glass flask.
 - 'the Ammeister' (invented mayor): short and square, bald dome, huge ears, bushy cream brows, gold chain.
Extras: neighbours who dance (baker, old man, washerwoman) and a band (drummer, piper, fiddler).
All coordinates in 2x 'char units'."""
import math, random
import kit
from kit import stroke, outline, fill, shape, ellipse_pts, dot, tick, scatter_ticks, scatter_dots, region_sampler, clipped, svg, INK, FINE, SHARP

# ---------------------------------------------------------------- LOCKED PALETTE (5 colours)
BLUE = "#3a58c0"; BLUED = "#1e2b70"                           # cobalt / shade
SK = "#f2876a"; SKD = "#c95b49"; SKL = "#fbb096"              # salmon skin (whole cast)
CR = "#f5e9ca"; CRD = "#d8c393"                               # cream
GO = "#e2aa3c"; GOD = "#a5711e"                               # ochre (timber, straw, gold)
RD = "#bb352b"; RDD = "#7a1f19"                               # brick red (bonnet, bodice, roofs, red shoes)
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


def limb(a, b, wa, wb, color, seed, w=LW, shade=None):
    """Tapered limb/sleeve quad from point a (width wa) to b (width wb)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy) + 1e-6
    nx, ny = -dy / L, dx / L
    pts = [(a[0] + nx * wa / 2, a[1] + ny * wa / 2), (b[0] + nx * wb / 2, b[1] + ny * wb / 2),
           (b[0] - nx * wb / 2, b[1] - ny * wb / 2), (a[0] - nx * wa / 2, a[1] - ny * wa / 2)]
    E = [fill(pts, color, seed)]
    if shade:
        E.append(clipped(pts, fill([pts[2], pts[3], (a[0] - nx * wa * 0.1, a[1] - ny * wa * 0.1), (b[0] - nx * wb * 0.1, b[1] - ny * wb * 0.1)], shade, seed + 1, 0.9), seed))
    if w: E.append(outline(pts, w, seed + 2, parts=2))
    return "".join(E)


def hand_open(cx, cy, s=1.0, seed=0, ang=0.0, lit=True):
    """Open hand, fingers spread along +x (rotated by ang): palm, 4 splayed padded fingers, thumb, short nails."""
    c, si = math.cos(ang), math.sin(ang)
    P = lambda x, y: (cx + (x * c - y * si) * s, cy + (x * si + y * c) * s)
    base = SK if lit else SKD; sh = SKD if lit else BLUED
    E = []
    palm = [P(-40, -36), P(30, -40), P(48, -6), P(40, 36), P(-10, 44), P(-46, 16)]
    E.append(shape(palm, base, seed, LW * 0.85))
    for i, a in enumerate([-0.55, -0.18, 0.18, 0.5]):
        ca, sa = math.cos(a), math.sin(a)
        Q = lambda u, v: P(30 + u * ca - v * sa, (i - 1.5) * 16 + u * sa + v * ca)
        ln = [62, 74, 70, 56][i]
        fin = [Q(0, -10), Q(ln - 8, -9), Q(ln + 2, -2), Q(ln - 2, 8), Q(0, 10)]
        E.append(shape(fin, base, seed + 10 + i, LW * 0.6, parts=2))
        E.append(fill([Q(ln - 14, -6), Q(ln - 2, -5), Q(ln + 1, 0), Q(ln - 3, 6), Q(ln - 14, 5)], sh, seed + 20 + i))
        E.append(tick(*Q(ln * 0.45, 0), ang + a + 1.57, 10, 3, seed + 30 + i, FINE))
    th = [P(-30, -30), P(-10, -70), P(10, -82), P(20, -66), P(10, -34)]
    E.append(shape(th, base, seed + 40, LW * 0.6, parts=2))
    E.append(fill([P(4, -80), P(16, -74), P(12, -64), P(2, -70)], sh, seed + 41))
    E.append(fill([P(-40, 10), P(30, 20), P(36, 34), P(-8, 42)], sh, seed + 42, 0.8))
    return "".join(E)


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



# ================================================================= TROFFEA
def tro_head(expr="neutral"):
    """Canvas 1000x1000, neck pivot (500,900). Faces right. Exprs: neutral blink joy shock grief anger daze."""
    ch = {"shock": 40, "joy": 16, "grief": 12, "anger": 4}.get(expr, 0)
    eexpr = "shock" if expr == "daze" else expr
    mexpr = "neutral" if expr == "daze" else expr
    E = []
    E.append(shape([(452, 740), (548, 770), (552, 960), (446, 960)], SKD, 3, LW, parts=2))          # long thin neck
    E.append(stroke([(470, 820), (490, 900)], 4, 4, FINE, op=0.7))
    H = [(360, 330), (470, 292), (590, 300), (660, 350), (690, 440), (700, 520), (690, 600), (700, 660), (722, 740 + ch * .4),
         (732, 802 + ch), (704, 852 + ch), (642, 866 + ch), (572, 842 + ch * .6), (492, 800), (420, 740), (380, 640), (350, 520), (345, 420)]
    E.append(fill(H, SK, 11))
    sh = fill([(300, 280), (430, 280), (420, 520), (470, 760), (560, 900), (300, 900)], SKD, 12)
    sh += fill([(560, 610), (660, 628), (640, 700), (600, 740), (568, 690)], SKD, 13, 0.85)                  # hollow cheek
    sh += fill([(600, 570), (680, 560), (690, 600), (640, 612)], SKL, 14)                                    # cheekbone light
    sh += fill([(690, 800 + ch), (728, 796 + ch), (712, 840 + ch), (684, 836 + ch)], SKL, 15)                 # chin light
    sh += scatter_dots(16, region_sampler([(560, 560), (690, 560), (690, 640), (560, 640)]), 10, 2.3, FINE, 0.6)
    E.append(clipped(H, sh, 11))
    E.append(outline(H, LW, 21, parts=4))
    # frizz of black hair escaping the coif
    for i in range(9):
        x = 440 + i * 26
        E.append(stroke([(x, 340), (x + 10 + (i % 3) * 6, 300 - (i % 2) * 18), (x + 26, 312)], 8, 30 + i, INK, taper=12))
    E.append(fill([(420, 330), (650, 330), (660, 356), (600, 350), (520, 362), (430, 372)], INK, 29))
    # eyes, deep stacked bags (no sleep)
    E.append(eye(604, 500, 32, 20, eexpr, 50, near=True))
    E.append(eye(690, 496, 18, 13, eexpr, 60, near=False))
    for k, (dy, op) in enumerate([(30, 1), (46, 0.85), (60, 0.6)]):
        E.append(stroke([(572, 502 + dy), (604, 510 + dy + 4), (640, 500 + dy)], 4.5, 70 + k, FINE, op=op))
    E.append(stroke([(676, 500 + 24), (692, 506 + 24), (706, 498 + 24)], 3.5, 74, FINE))
    E.append(brow(560, 452, 640, 450, expr, 10, 80))
    E.append(brow(672, 450, 712, 452, expr, 8, 81, inner_is_right=False))
    # long thin pointed nose
    nose = [(648, 470), (680, 540), (740, 620), (786, 656), (768, 672), (720, 668), (690, 660), (664, 644)]
    E.append(fill(nose, SK, 90))
    E.append(clipped(nose, fill([(640, 640), (800, 640), (800, 700), (640, 700)], SKD, 91)
                     + fill([(684, 520), (698, 520), (750, 610), (736, 616)], SKL, 92), 90))
    E.append(stroke([(646, 472), (678, 540), (738, 620), (784, 652), (770, 672), (726, 668)], LW, 95))
    E.append(stroke([(700, 662), (676, 656), (664, 640)], 6, 96))
    E.append(fill(ellipse_pts(726, 662, 10, 5, 8, -0.2, 97), INK, 97))
    E.append(stroke([(640, 690), (620, 740)], 4, 98, FINE, op=0.8))                                          # nose-to-mouth fold
    E.append(mouth(668, 742 + ch * 0.3, 0.72, mexpr, ch, 200, tilt=-0.05))
    # the coif: hood + two tall starched wings
    hood = [(300, 330), (330, 210), (420, 160), (560, 156), (660, 210), (700, 300), (692, 352), (620, 322), (520, 312),
            (420, 330), (372, 400), (352, 520), (372, 660), (420, 780), (350, 790), (296, 640), (282, 470)]
    wingL = [(330, 250), (300, 120), (250, 20), (300, 16), (400, 110), (440, 190)]
    wingR = [(560, 180), (640, 70), (730, 0), (762, 26), (700, 140), (650, 240)]
    for k, wg in enumerate([wingL, wingR]):
        E.append(shape(wg, CR, 110 + k, LW * 0.9))
        E.append(clipped(wg, fill([(200, 0), (420, 0), (420, 300), (200, 300)] if k == 0 else [(680, 0), (800, 0), (800, 260), (680, 260)], CRD, 112 + k)
                         + scatter_ticks(114 + k, region_sampler(wg), 10, 18, 3, 1.1 if k == 0 else -1.0, FINE, 0.6), 110 + k))
    E.append(fill(hood, CR, 120))
    E.append(clipped(hood, fill([(260, 300), (380, 300), (380, 820), (260, 820)], CRD, 121)
                     + fill([(380, 600), (440, 760), (420, 820), (340, 820)], BLUE, 122, 0.25)
                     + "".join(stroke([(330 + i * 30, 240 + i * 4), (310 + i * 20, 400 + i * 30), (330 + i * 15, 600 + i * 30)], 4, 123 + i, FINE, op=0.6) for i in range(4)), 120))
    E.append(outline(hood, LW, 130, parts=4))
    E.append(stroke([(380, 210), (470, 190), (600, 196)], 5, 131, FINE))
    E.append(shape([(400, 760), (470, 790), (450, 830), (380, 806)], CR, 132, 6, parts=2))                  # tie
    return "".join(E)


def _tro_skirt(swing, seed):
    s = swing
    skirt = [(452, 960), (652, 960), (720 + 60 * s, 1240), (820 + 150 * s, 1600 - 40 * s), (900 + 120 * s, 1700 - 80 * s),
             (640 + 80 * s, 1730 - 20 * s), (420 + 60 * s, 1740 + 30 * s), (260 + 100 * s, 1700 + 60 * s), (330 + 70 * s, 1420), (400 + 20 * s, 1200)]
    E = [fill(skirt, BLUE, seed)]
    inn = fill([(200, 900), (520 + 40 * s, 900), (480 + 60 * s, 1800), (200, 1800)], BLUED, seed + 1)
    inn += fill([(200, 1600 + 60 * s), (1000, 1560 - 60 * s), (1000, 1800), (200, 1800)], GO, seed + 2)       # ochre hem band
    for i in range(14):                                                                                 # zigzag on the band
        x = 280 + 50 * i + 90 * s
        y = 1640 + 40 * s - i * (5 * s)
        inn += stroke([(x, y), (x + 25, y - 26), (x + 50, y)], 5, seed + 10 + i, RDD)
    inn += scatter_ticks(seed + 30, region_sampler(skirt), 70, 12, 3, 1.4 + 0.3 * s, FINE, 0.5)
    E.append(clipped(skirt, inn, seed))
    folds = ""
    for k in range(5):                                                                                  # folds
        x0 = 480 + k * 40
        folds += stroke([(x0, 990), (x0 + (k - 2) * 60 + 90 * s, 1350), (x0 + (k - 2) * 120 + 140 * s, 1680 - 30 * s)], 5, seed + 40 + k, FINE, op=0.85)
    E.append(clipped(skirt, folds, seed))
    E.append(outline(skirt, LW, seed + 50, parts=5))
    return "".join(E)


def _clog(x, y, ang, seed, lit=True):
    c, si = math.cos(ang), math.sin(ang)
    P = lambda u, v: (x + u * c - v * si, y + u * si + v * c)
    cl = [P(-50, -30), P(40, -34), P(96, -10), P(110, 14), P(60, 26), P(-50, 26)]
    return shape(cl, GO if lit else GOD, seed, LW * 0.9) + stroke([P(-40, 12), P(90, 14)], 4, seed + 1, GOD) + \
        "".join(tick(*P(-30 + i * 22, -10), ang + 0.2, 12, 3, seed + 2 + i, GOD) for i in range(4))


def tro_body(pose="a"):
    """Canvas 1200x2000, feet pivot (600,1960), neck (540,520), near shoulder (640,590). Pose a/b swaps the dance."""
    a = pose == "a"
    E = []
    if pose == "c":   # standing still, both clogs planted, far arm hanging
        E.append(limb((540, 1640), (535, 1910), 56, 46, CRD, 300, shade=GOD)); E.append(_clog(550, 1930, 0, 301, False))
        E.append(limb((640, 1640), (650, 1910), 58, 46, CR, 304, shade=CRD)); E.append(_clog(668, 1930, 0, 305))
        E.append(limb((470, 610), (430, 860), 70, 60, CRD, 313, shade=GOD)); E.append(limb((430, 860), (430, 1060), 60, 50, CRD, 314, shade=GOD))
        E.append(hand_hang(430, 1100, 0.95, 316))
        E.append(_tro_skirt(0, 320))
    # legs (cream stockings) + clogs
    elif a:
        E.append(limb((560, 1640), (560, 1910), 56, 46, CRD, 300, shade=GOD)); E.append(_clog(570, 1930, 0, 301, False))
        E.append(limb((700, 1600), (800, 1720), 58, 46, CR, 302, shade=CRD)); E.append(_clog(838, 1736, -0.5, 303))
    else:
        E.append(limb((640, 1640), (650, 1910), 58, 46, CR, 304, shade=CRD)); E.append(_clog(660, 1930, 0, 305))
        E.append(limb((470, 1620), (360, 1730), 56, 46, CRD, 306, shade=GOD)); E.append(_clog(330, 1748, 0.45 + math.pi, 307, False))
    # far arm (chemise sleeve, in shade)
    if pose == "c":
        pass
    elif a:
        E.append(limb((470, 610), (400, 420), 70, 60, CRD, 310, shade=GOD)); E.append(limb((400, 420), (360, 230), 60, 50, CRD, 311, shade=GOD))
        E.append(hand_open(350, 190, 0.95, 312, ang=-1.9, lit=False))
    else:
        E.append(limb((470, 610), (360, 780), 70, 60, CRD, 313, shade=GOD)); E.append(limb((360, 780), (230, 820), 60, 50, CRD, 314, shade=GOD))
        E.append(hand_open(190, 830, 0.95, 315, ang=math.pi + 0.2, lit=False))
    if pose != "c":
        E.append(_tro_skirt(1 if a else -1, 320))
    # apron
    s = 0 if pose == "c" else (1 if a else -1)
    ap = [(540, 980), (650, 976), (700 + 40 * s, 1420), (660 + 70 * s, 1520), (520 + 60 * s, 1530), (500 + 30 * s, 1300)]
    E.append(shape(ap, CR, 340, LW * 0.8))
    E.append(clipped(ap, fill([(480, 960), (560, 960), (560 + 60 * s, 1560), (480, 1560)], CRD, 341)
                     + scatter_dots(342, region_sampler(ap), 16, 3, CRD), 340))
    E.append(stroke([(560, 1460 + 10 * s), (640 + 40 * s, 1470)], 4, 343, FINE))                       # a patch seam
    # bodice: brick red, laced
    bod = [(450, 560), (640, 560), (668, 700), (650, 980), (460, 990), (440, 760)]
    E.append(fill(bod, RD, 350))
    E.append(clipped(bod, fill([(400, 540), (510, 540), (500, 1000), (400, 1000)], RDD, 351)
                     + scatter_ticks(352, region_sampler(bod), 30, 9, 3, 1.0, FINE, 0.4), 350))
    E.append(outline(bod, LW, 353, parts=3))
    for i in range(6):                                                                                   # lacing
        y = 640 + i * 52
        E.append(stroke([(560, y), (596, y + 30)], 5, 360 + i, CR)); E.append(stroke([(596, y), (560, y + 30)], 5, 370 + i, CR))
    E.append(shape([(450, 548), (540, 530), (650, 556), (630, 600), (540, 590), (466, 600)], CR, 380, 6))  # chemise collar
    E.append(stroke([(456, 980), (560, 990), (652, 976)], 10, 381, INK))                                 # waist cord
    E.append(shape([(470, 990), (500, 990), (496, 1090), (476, 1096)], GO, 382, 4, parts=1))             # little pouch
    return "".join(E)


def _tro_sleeve(a, b, c):
    return limb(a, b, 74, 62, CR, 400, shade=CRD) + limb(b, c, 62, 50, CR, 401, shade=CRD) + \
        shape(ellipse_pts(a[0], a[1], 50, 44, 10, seed=402), CR, 402, LW * 0.8, parts=2)


def tro_arm_up():
    return _tro_sleeve((640, 590), (760, 410), (820, 220)) + hand_open(830, 170, 0.95, 410, ang=-1.35)


def tro_arm_out():
    return _tro_sleeve((640, 590), (820, 650), (990, 570)) + hand_open(1030, 550, 0.95, 411, ang=-0.4)


def tro_arm_hang():
    return _tro_sleeve((640, 590), (690, 840), (700, 1060)) + hand_hang(700, 1100, 1.0, 412)


# ================================================================= THE DOKTOR
def doc_head(expr="neutral"):
    """Canvas 1000x1000, neck pivot (500,900). Faces right. Exprs: neutral blink smug joy shock anger."""
    ch = {"shock": 44, "joy": 18, "smug": 10}.get(expr, 0)
    E = []
    E.append(shape([(400, 780), (600, 800), (620, 950), (390, 950)], SKD, 3, LW, parts=2))
    H = [(330, 420), (420, 330), (560, 316), (680, 352), (746, 440), (770, 540), (776, 640), (760, 720 + ch * .4),
         (720, 800 + ch), (640, 850 + ch), (540, 870 + ch * .8), (440, 850), (360, 790), (310, 690), (296, 560)]
    E.append(fill(H, SK, 11))
    sh = fill([(250, 300), (420, 300), (400, 600), (450, 900), (250, 900)], SKD, 12)
    sh += fill([(500, 830 + ch), (700, 820 + ch), (720, 900), (480, 900)], SKD, 13)
    sh += fill([(640, 600), (720, 590), (740, 650), (680, 670)], SKL, 14)                                   # puffy cheek light
    sh += scatter_dots(15, region_sampler([(600, 620), (740, 620), (740, 700), (600, 700)]), 14, 3, RD, 0.5)  # rosy
    E.append(clipped(H, sh, 11))
    E.append(outline(H, LW, 21, parts=4))
    for k, (y, op) in enumerate([(800, 1), (830, 0.8)]):                                                    # chin folds
        E.append(stroke([(440, y - 40), (540, y + ch * .6), (660, y - 10 + ch * .6)], 5, 22 + k, FINE, op=op))
    # ear
    ear = [(330, 560), (380, 548), (398, 610), (380, 670), (340, 680), (316, 630)]
    E.append(shape(ear, SKD, 25, LW, parts=2)); E.append(stroke([(370, 570), (350, 600), (360, 650)], 5, 26, FINE))
    # grey-black curls under the bonnet
    for i in range(6):
        E.append(stroke([(300 + i * 14, 470 + i * 40), (330 + i * 12, 490 + i * 40), (310 + i * 14, 520 + i * 40)], 9, 27 + i, INK, taper=10))
    # eyes behind tiny spectacles
    E.append(eye(602, 524, 20, 13, expr, 50, near=True))
    E.append(eye(704, 520, 13, 9, expr, 60, near=False))
    for k, (cx, cy, r) in enumerate([(604, 524, 36), (706, 520, 24)]):
        E.append(outline(ellipse_pts(cx, cy, r, r * 0.9, 14, seed=65 + k), 6, 65 + k, GOD, parts=2))
        E.append(fill([(cx - r * 0.6, cy - r * 0.5), (cx - r * 0.2, cy - r * 0.7), (cx - r * 0.5, cy - r * 0.1)], CR, 67 + k, 0.55))
    E.append(stroke([(640, 520), (660, 512), (682, 518)], 5, 69, GOD))
    E.append(stroke([(568, 518), (420, 500)], 4, 70, GOD))
    E.append(brow(560, 470, 640, 466, expr, 13, 80))
    E.append(brow(684, 470, 724, 474, expr, 10, 81, inner_is_right=False))
    # bulb nose
    nose = ellipse_pts(744, 604, 58, 50, 14, seed=90, lump=0.08)
    E.append(fill(nose, SK, 90))
    E.append(clipped(nose, fill([(680, 620), (820, 610), (820, 680), (680, 680)], SKD, 91) + fill(ellipse_pts(760, 584, 18, 12, 8, seed=92), SKL, 92)
                     + scatter_dots(93, (700, 570, 800, 640), 10, 2.4, RDD, 0.6), 90))
    E.append(outline(nose, LW, 94, parts=3))
    E.append(fill(ellipse_pts(744, 640, 12, 6, 8, seed=95), INK, 95))
    E.append(stroke([(680, 640), (650, 700), (660, 740)], 5, 96, FINE))
    # forked black chin beard (below the mouth, never over it)
    by = 780 + ch
    beard = [(560, by - 10), (640, by - 4), (720, by - 16), (716, by + 60), (690, by + 130), (664, by + 70), (636, by + 140), (600, by + 70), (566, by + 40)]
    E.append(fill(beard, INK, 97, jit=0.8))
    for i in range(7):
        E.append(tick(580 + i * 20, by + 90 + (i % 2) * 30, 1.4, 14, 3, 98 + i, INK))
    E.append(stroke([(620, by + 20), (630, by + 80)], 3.5, 106, BLUE, op=0.6))
    E.append(mouth(652, 714 + ch * .2, 0.72, expr, ch, 200, tilt=-0.03))
    # the huge floppy red bonnet
    crown = ellipse_pts(470, 260, 250, 120, 16, rot=-0.1, seed=110, lump=0.08)
    brim = [(150, 380), (250, 300), (480, 286), (720, 300), (820, 350), (790, 400), (600, 392), (400, 410), (220, 440), (150, 430)]
    E.append(shape(crown, RD, 110, LW))
    E.append(clipped(crown, fill([(200, 120), (380, 120), (360, 400), (200, 400)], RDD, 111)
                     + "".join(stroke([(300 + i * 60, 180 + i * 6), (320 + i * 60, 260), (310 + i * 60, 360)], 4, 112 + i, RDD, op=0.8) for i in range(7)), 110))
    E.append(shape(brim, RD, 120, LW))
    E.append(clipped(brim, fill([(100, 380), (820, 370), (820, 460), (100, 460)], RDD, 121), 120))
    E.append(stroke([(260, 372), (480, 350), (760, 360)], 14, 122, GO))                                  # ochre band
    E.append(scatter_ticks(123, (270, 344, 760, 372), 18, 10, 3, 1.4, GOD))
    E.append(shape(ellipse_pts(690, 300, 26, 22, 10, seed=124), GO, 124, 5, parts=1))                    # badge
    E.append(sparkle(698, 292, 14, 125))
    return "".join(E)


def doc_body():
    """Canvas 1200x2000, feet pivot (600,1960), neck (560,500), near shoulder (790,600). A giant egg."""
    E = []
    for k, x in enumerate([470, 640]):                                                                   # shoes
        E.append(shape([(x - 60, 1880), (x + 70, 1874), (x + 120, 1920), (x + 110, 1958), (x - 66, 1958)], INK, 300 + k, LW))
        E.append(stroke([(x + 40, 1890), (x + 100, 1918)], 5, 302 + k, BLUE, op=0.7))
    # far arm hanging
    E.append(limb((330, 640), (290, 1000), 110, 96, BLUED, 310)); E.append(limb((290, 1000), (300, 1250), 96, 84, BLUED, 311))
    E.append(shape([(244, 1220), (350, 1214), (356, 1270), (240, 1276)], GOD, 312, 6, parts=2))
    E.append(hand_hang(300, 1310, 1.05, 313))
    robe = [(380, 520), (500, 470), (650, 470), (800, 520), (930, 700), (1030, 1000), (1060, 1300), (990, 1620), (870, 1880),
            (600, 1900), (340, 1890), (230, 1640), (200, 1300), (240, 950), (310, 700)]
    E.append(fill(robe, BLUE, 330))
    sh = fill([(200, 440), (440, 440), (400, 1000), (450, 1950), (200, 1950)], BLUED, 331)
    sh += fill([(560, 1500), (1000, 1300), (1000, 1950), (560, 1950)], BLUED, 332)
    sh += fill([(880, 640), (920, 640), (972, 1100), (940, 1100)], SKL, 333, 0.3)
    sh += scatter_ticks(334, region_sampler(robe), 170, 11, 3, 1.3, FINE, 0.45)
    E.append(clipped(robe, sh, 330))
    E.append(outline(robe, LW, 335, parts=6))
    # ochre fur trim: front edge + hem + collar (dash rows)
    front = [(600, 560), (660, 560), (700, 1200), (720, 1890), (640, 1894), (620, 1200)]
    E.append(shape(front, GO, 340, LW * 0.8))
    E.append(clipped(front, scatter_ticks(341, region_sampler(front), 80, 14, 4, 1.3, GOD, 0.9), 340))
    hem = [(360, 1820), (860, 1810), (870, 1890), (350, 1900)]
    E.append(shape(hem, GO, 342, LW * 0.8)); E.append(clipped(hem, scatter_ticks(343, (350, 1810, 870, 1900), 60, 14, 4, 1.4, GOD, 0.9), 342))
    col = [(400, 500), (520, 460), (690, 466), (800, 520), (760, 600), (600, 580), (450, 600)]
    E.append(shape(col, GO, 344, LW * 0.8)); E.append(clipped(col, scatter_ticks(345, region_sampler(col), 50, 14, 4, 1.5, GOD, 0.9), 344))
    # belt + purse + herb pouch
    E.append(shape([(205, 1190), (1055, 1160), (1060, 1230), (210, 1260)], RD, 350, LW * 0.8))
    E.append(shape([(640, 1160), (700, 1158), (700, 1232), (640, 1236)], GO, 351, 5, parts=1))
    pouch = [(760, 1220), (860, 1214), (870, 1340), (814, 1380), (760, 1340)]
    E.append(shape(pouch, RDD, 352, 6)); E.append(stroke([(770, 1250), (856, 1246)], 4, 353, GO))
    return "".join(E)


def _doc_sleeve(a, b, c):
    return limb(a, b, 120, 104, BLUE, 400, shade=BLUED) + limb(b, c, 104, 90, BLUE, 401, shade=BLUED) + \
        shape(ellipse_pts(a[0], a[1], 70, 60, 10, seed=402), BLUE, 402, LW * 0.8, parts=2)


def _cuff(x, y, ang, seed):
    c, s = math.cos(ang), math.sin(ang)
    P = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
    pts = [P(-20, -54), P(20, -54), P(20, 54), P(-20, 54)]
    return shape(pts, GO, seed, 6, parts=2) + clipped(pts, scatter_ticks(seed + 1, region_sampler(pts), 10, 10, 3, ang + 1.57, GOD), seed)


def doc_arm_belly():
    return _doc_sleeve((790, 600), (900, 900), (860, 1120)) + _cuff(850, 1130, 1.9, 410) + hand_grip(820, 1170, 1.05, True, 411, ring=True, flip=True)


def doc_arm_finger():
    return _doc_sleeve((790, 600), (930, 470), (960, 290)) + _cuff(962, 280, -1.5, 420) + hand_point(966, 230, 1.0, 421, ring=True, ang=-1.57)


def flask(cx, cy, seed=440):
    """Round glass flask, ochre liquid, sparkle."""
    E = []
    body = ellipse_pts(cx, cy, 70, 74, 16, seed=seed)
    E.append(fill(body, CR, seed, 0.85))
    E.append(clipped(body, fill([(cx - 90, cy + 4), (cx + 90, cy - 8), (cx + 90, cy + 90), (cx - 90, cy + 90)], GO, seed + 1)
                     + fill([(cx - 90, cy + 40), (cx + 90, cy + 30), (cx + 90, cy + 90), (cx - 90, cy + 90)], GOD, seed + 2), seed))
    E.append(outline(body, 6, seed + 3, parts=2))
    neck = [(cx - 18, cy - 70), (cx + 18, cy - 70), (cx + 20, cy - 150), (cx - 20, cy - 150)]
    E.append(shape(neck, CR, seed + 4, 6, parts=2))
    E.append(shape([(cx - 26, cy - 166), (cx + 26, cy - 166), (cx + 24, cy - 146), (cx - 24, cy - 146)], CRD, seed + 5, 5, parts=1))
    E.append(fill([(cx - 46, cy - 40), (cx - 30, cy - 52), (cx - 40, cy - 10)], CR, seed + 6))
    E.append(sparkle(cx - 34, cy - 30, 16, seed + 7))
    return "".join(E)


def doc_arm_flask():
    return _doc_sleeve((790, 600), (930, 760), (930, 500)) + _cuff(930, 500, -1.6, 430) + flask(950, 330) + hand_grip(930, 430, 1.0, True, 431, ring=True)


# ================================================================= THE AMMEISTER (mayor)
def may_head(expr="neutral"):
    """Canvas 1000x1000, neck pivot (500,900). Faces right. Exprs: neutral blink shock anger."""
    ch = {"shock": 40, "anger": 6}.get(expr, 0)
    E = []
    E.append(shape([(420, 800), (570, 800), (580, 950), (410, 950)], SKD, 3, LW, parts=2))
    H = [(370, 420), (420, 330), (500, 300), (620, 320), (670, 420), (700, 560), (700, 700), (670, 800 + ch), (600, 846 + ch),
         (480, 850 + ch * .5), (380, 830), (320, 760), (300, 640), (310, 520)]
    E.append(fill(H, SK, 11))
    sh = fill([(240, 280), (400, 280), (380, 600), (440, 900), (240, 900)], SKD, 12)
    sh += fill(ellipse_pts(550, 370, 70, 34, 10, 0.3, 13), SKL, 13)                                        # bald shine
    sh += scatter_dots(14, region_sampler([(540, 660), (680, 660), (680, 790), (540, 790)]), 14, 2.4, FINE, 0.7)  # stubble
    E.append(clipped(H, sh, 11))
    E.append(outline(H, LW, 21, parts=4))
    E.append(sparkle(570, 360, 16, 22, CR))
    fr = [(300, 440), (360, 430), (350, 560), (310, 640), (280, 560)]                                       # cream side fringe
    E.append(fill(fr, CR, 23))
    for i in range(6): E.append(tick(300 + (i % 2) * 14, 460 + i * 30, -0.2, 18, 4, 24 + i, CRD))
    ear = [(400, 470), (310, 440), (270, 520), (280, 620), (340, 650), (380, 600)]                         # huge ear
    E.append(shape(ear, SK, 31, LW)); E.append(clipped(ear, fill([(240, 430), (330, 430), (330, 660), (240, 660)], SKD, 32), 31))
    E.append(stroke([(350, 500), (310, 500), (300, 560), (330, 610)], 5, 33, FINE))
    E.append(eye(580, 540, 26, 17, expr, 50, near=True))
    E.append(eye(666, 536, 15, 11, expr, 60, near=False))
    for k, x0 in enumerate([540, 640]):                                                                     # bushy cream brows
        bw = 80 if k == 0 else 46
        yb = 488 - (34 if expr == "shock" else 0) + (12 if expr == "anger" else 0)
        dy = (18 if expr == "anger" else 0)
        b = [(x0, yb - (dy if k == 0 else -dy) * 0), (x0 + bw, yb + (dy if k == 0 else -dy)), (x0 + bw, yb + 24 + (dy if k == 0 else -dy)), (x0, yb + 22)]
        E.append(fill(b, CR, 40 + k))
        for i in range(5): E.append(tick(x0 + i * bw / 4, yb - 4, -1.9, 14, 3, 42 + k * 10 + i, CRD))
        E.append(outline(b, 4, 60 + k, FINE, parts=2))
    nose = [(630, 560), (680, 640), (712, 668), (690, 690), (640, 680), (612, 640)]                         # snub nose
    E.append(shape(nose, SK, 70, LW, parts=2)); E.append(fill(ellipse_pts(676, 676, 10, 6, 8, seed=71), INK, 71))
    E.append(stroke([(600, 620), (580, 690), (590, 740)], 4, 72, FINE))
    E.append(mouth(630, 748 + ch * .3, 0.6, expr, ch, 200))
    if expr in ("shock", "anger"):                                                                          # sweat
        for k, (x, y) in enumerate([(460, 420), (700, 470), (420, 700)]):
            E.append(shape([(x, y - 30), (x + 16, y), (x + 10, y + 16), (x - 10, y + 16), (x - 16, y)], CR, 80 + k, 4, parts=1))
    return "".join(E)


def may_body():
    """Canvas 1200x2000, feet pivot (600,1960), neck (560,980). Short & square, hands clasped, gold chain."""
    E = []
    for k, x in enumerate([500, 680]):
        E.append(shape([(x - 70, 1890), (x + 50, 1886), (x + 60, 1958), (x - 120, 1958)], INK, 300 + k, LW))
    robe = [(340, 1040), (460, 980), (660, 980), (790, 1040), (840, 1300), (860, 1600), (880, 1900), (320, 1900), (330, 1600), (320, 1300)]
    E.append(fill(robe, RD, 310))
    E.append(clipped(robe, fill([(620, 960), (900, 960), (900, 1950), (640, 1950)], RDD, 311)
                     + scatter_ticks(312, region_sampler(robe), 90, 11, 3, 1.4, FINE, 0.45), 310))
    E.append(outline(robe, LW, 313, parts=5))
    col = [(340, 1040), (460, 970), (660, 970), (790, 1040), (770, 1120), (560, 1100), (350, 1120)]
    E.append(shape(col, CR, 320, LW * 0.8)); E.append(clipped(col, scatter_ticks(321, region_sampler(col), 40, 12, 4, 1.5, CRD, 0.9), 320))
    E.append(stroke([(400, 1080), (480, 1220), (560, 1260), (640, 1220), (720, 1080)], 16, 322, GO))       # chain
    for i in range(9): E.append(tick(410 + i * 38, 1120 + abs(i - 4) * -28 + 110, 0.6, 12, 3, 323 + i, GOD))
    E.append(shape(ellipse_pts(560, 1300, 46, 46, 12, seed=335), GO, 335, 6, parts=2)); E.append(sparkle(566, 1290, 20, 336))
    # arms + clasped hands at the belly
    E.append(limb((380, 1080), (370, 1380), 100, 90, RDD, 340)); E.append(limb((370, 1380), (520, 1460), 90, 80, RDD, 341))
    E.append(limb((750, 1080), (770, 1380), 100, 90, RD, 342, shade=RDD)); E.append(limb((770, 1380), (620, 1470), 90, 80, RD, 343, shade=RDD))
    E.append(hand_fist(580, 1470, 0.9, 344, ring=True))
    return "".join(E)


# ================================================================= EXTRAS
def _face(hx, hy, hh, seed, mood="o", f=1):
    """Simple extra face (same line, fewer marks): eyes, nose, mouth. f=1 faces right."""
    E = []
    E.append(dot(hx + f * hh * 0.18, hy - hh * 0.12, 7, INK, seed)); E.append(dot(hx + f * hh * 0.5, hy - hh * 0.14, 5, INK, seed + 1))
    for k, x in enumerate([0.18, 0.5]):
        E.append(stroke([(hx + f * (hh * x - 14), hy - hh * 0.32), (hx + f * (hh * x + 14), hy - hh * 0.36)], 5, seed + 2 + k))
        E.append(stroke([(hx + f * (hh * x - 12), hy - hh * 0.0), (hx + f * (hh * x + 10), hy + 2)], 3, seed + 4 + k, FINE, op=0.8))
    E.append(shape([(hx + f * hh * 0.4, hy - hh * 0.1), (hx + f * hh * 0.8, hy + hh * 0.18), (hx + f * hh * 0.45, hy + hh * 0.25)], SK, seed + 6, 5, parts=1))
    if mood == "o":
        E.append(shape(ellipse_pts(hx + f * hh * 0.4, hy + hh * 0.48, 18, 24, 10, seed=seed + 7), MOUTH, seed + 7, 4, parts=1))
    else:
        m = [(hx + f * hh * 0.15, hy + hh * 0.4), (hx + f * hh * 0.65, hy + hh * 0.36), (hx + f * hh * 0.4, hy + hh * 0.62)]
        E.append(shape(m, MOUTH, seed + 7, 4, parts=1)); E.append(stroke([(hx + f * hh * 0.2, hy + hh * 0.42), (hx + f * hh * 0.6, hy + hh * 0.39)], 6, seed + 8, CR))
    return "".join(E)


NEIGH = [  # (name, body w, shoulder y, head h, coat, coat shade, hat, mood)
    ("baker", 170, 620, 150, CR, CRD, "cap", "o"),
    ("oldman", 105, 520, 140, BLUE, BLUED, "brim", "o"),
    ("washer", 140, 600, 140, RD, RDD, "coif", "grin"),
    ("lad", 115, 540, 135, GO, GOD, "redcap", "grin"),
]


def neighbour(v, pose=0, f=1):
    """Canvas 600x1300, feet at (300,1280). A dancing neighbour; pose 0/1 swaps arms + kick."""
    _, bw, top, hh, c, cd, hat, mood = NEIGH[v]
    sd = 1000 + v * 100 + pose * 40
    E = []
    k = 1 if pose == 0 else -1
    # legs
    E.append(limb((300 - 40, 1060), (300 - 40 - 10 * k, 1250), 46, 38, BLUED if v != 1 else INK, sd))
    E.append(limb((300 + 40, 1060), (300 + 40 + 90 * k * f, 1180 - 40 * (k > 0)), 46, 38, BLUED if v != 1 else INK, sd + 3))
    E.append(shape([(300 - 80 - 10 * k, 1240), (300 - 10 * k, 1236), (300 + 10 - 10 * k, 1280), (300 - 84 - 10 * k, 1282)], INK, sd + 6, 6, parts=1))
    fx, fy = 300 + 40 + 90 * k * f, 1180 - 40 * (k > 0)
    E.append(shape([(fx - 30, fy - 10), (fx + 40 * f, fy - 14), (fx + 50 * f, fy + 20), (fx - 30, fy + 24)], INK, sd + 7, 6, parts=1))
    # far arm
    far_end = (300 - bw - 60, top - 220) if pose == 0 else (300 - bw - 120, top + 160)
    E.append(limb((300 - bw * 0.7, top + 40), far_end, 50, 40, cd, sd + 8))
    E.append(fill(ellipse_pts(far_end[0], far_end[1], 26, 24, 8, seed=sd + 9), SKD, sd + 9)); E.append(outline(ellipse_pts(far_end[0], far_end[1], 26, 24, 8, seed=sd + 9), 5, sd + 10, parts=2))
    body = [(300 - bw * 0.8, top), (300 + bw * 0.8, top), (300 + bw * 1.05, top + 280), (300 + bw * 1.1, 1080), (300 - bw * 1.1, 1080), (300 - bw * 1.05, top + 280)]
    E.append(fill(body, c, sd + 11))
    E.append(clipped(body, fill([(300 - bw * 1.2, top), (300 - bw * 0.3, top), (300 - bw * 0.3, 1100), (300 - bw * 1.2, 1100)], cd, sd + 12)
                     + scatter_ticks(sd + 13, region_sampler(body), 24, 10, 3, 1.2, FINE, 0.45), sd + 11))
    E.append(outline(body, 7, sd + 14, parts=3))
    if v == 0:  # baker's apron + flour dots
        ap = [(300 - bw * 0.5, top + 120), (300 + bw * 0.9, top + 120), (300 + bw, 1070), (300 - bw * 0.4, 1070)]
        E.append(shape(ap, CRD, sd + 15, 5, parts=2)); E.append(scatter_dots(sd + 16, region_sampler(ap), 12, 4, CR))
    if v == 2:
        E.append(shape([(300 - 20, top + 140), (300 + bw, top + 140), (300 + bw * 1.05, 1060), (300 - 10, 1060)], CR, sd + 15, 5, parts=2))
    if v == 3:
        E.append(stroke([(300 - bw, top + 300), (300 + bw, top + 300)], 12, sd + 15, RD))
    # near arm
    near_end = (300 + bw + 80, top - 240) if pose == 1 else (300 + bw + 150, top + 120)
    E.append(limb((300 + bw * 0.7, top + 40), near_end, 54, 44, c, sd + 17, shade=cd))
    E.append(fill(ellipse_pts(near_end[0], near_end[1], 28, 26, 8, seed=sd + 18), SK, sd + 18)); E.append(outline(ellipse_pts(near_end[0], near_end[1], 28, 26, 8, seed=sd + 18), 5, sd + 19, parts=2))
    # head
    hy = top - hh * 0.85
    head = ellipse_pts(300, hy, hh * 0.72, hh, 14, seed=sd + 20, lump=0.07)
    E.append(fill(head, SK, sd + 20))
    E.append(clipped(head, fill([(300 - hh, hy - hh), (300 - hh * 0.3, hy - hh), (300 - hh * 0.2, hy + hh), (300 - hh, hy + hh)], SKD, sd + 21), sd + 20))
    E.append(outline(head, 7, sd + 22, parts=3))
    E.append(_face(300, hy, hh, sd + 23, mood))
    if v == 1:   # long white beard
        bd = [(300 - 10, hy + hh * 0.5), (300 + hh * 0.7, hy + hh * 0.4), (300 + hh * 0.5, hy + hh * 1.5), (300 + hh * 0.2, hy + hh * 1.8), (300, hy + hh * 1.2)]
        E.append(fill(bd, CR, sd + 40)); E.append(outline(bd, 5, sd + 41, FINE, parts=2))
        for i in range(5): E.append(tick(300 + hh * 0.1 + i * 16, hy + hh * (1.2 + 0.1 * i), 1.3, 18, 3, sd + 42 + i, CRD))
        E.append(_face(300, hy, hh, sd + 23, "o")[:0])
    if hat == "cap":
        cp = [(300 - hh * 0.7, hy - hh * 0.6), (300 - hh * 0.5, hy - hh * 1.7), (300 + hh * 0.5, hy - hh * 1.6), (300 + hh * 0.75, hy - hh * 0.6)]
        E.append(shape(cp, CR, sd + 50, 6)); E.append(clipped(cp, fill([(300 - hh, hy - 2 * hh), (300 - hh * 0.2, hy - 2 * hh), (300 - hh * 0.2, hy), (300 - hh, hy)], CRD, sd + 51), sd + 50))
    elif hat == "brim":
        E.append(shape([(300 - hh * 0.6, hy - hh * 0.6), (300 - hh * 0.5, hy - hh * 1.3), (300 + hh * 0.6, hy - hh * 1.3), (300 + hh * 0.7, hy - hh * 0.6)], INK, sd + 50, 6))
        E.append(stroke([(300 - hh, hy - hh * 0.6), (300 + hh * 1.05, hy - hh * 0.62)], 14, sd + 51))
    elif hat == "coif":
        cf = [(300 - hh * 0.8, hy + hh * 0.3), (300 - hh * 0.85, hy - hh * 0.7), (300, hy - hh * 1.15), (300 + hh * 0.7, hy - hh * 0.8), (300 + hh * 0.3, hy - hh * 0.5), (300 - hh * 0.4, hy - hh * 0.3), (300 - hh * 0.5, hy + hh * 0.4)]
        E.append(shape(cf, CR, sd + 50, 6)); E.append(clipped(cf, fill([(300 - hh, hy - hh), (300 - hh * 0.5, hy - hh), (300 - hh * 0.5, hy + hh), (300 - hh, hy + hh)], CRD, sd + 51), sd + 50))
    elif hat == "redcap":
        rc = [(300 - hh * 0.75, hy - hh * 0.5), (300 - hh * 0.4, hy - hh * 1.2), (300 + hh * 0.5, hy - hh * 1.1), (300 + hh * 1.1, hy - hh * 0.9), (300 + hh * 0.8, hy - hh * 0.5)]
        E.append(shape(rc, RD, sd + 50, 6)); E.append(clipped(rc, fill([(300 - hh, hy - 2 * hh), (300 - hh * 0.3, hy - 2 * hh), (300 - hh * 0.3, hy), (300 - hh, hy)], RDD, sd + 51), sd + 50))
    return svg(600, 1300, "".join(E))


def musician(kind, frame=0):
    """Canvas 700x1300, feet at (350,1280). kind: drum, pipe, fiddle. frame 0/1 = playing motion."""
    sd = 2000 + ["drum", "pipe", "fiddle"].index(kind) * 100 + frame * 50
    E = []
    cx = 350
    c, cd = {"drum": (BLUE, BLUED), "pipe": (GO, GOD), "fiddle": (RD, RDD)}[kind]
    bw = {"drum": 150, "pipe": 120, "fiddle": 135}[kind]; top = {"drum": 600, "pipe": 560, "fiddle": 580}[kind]; hh = 140
    for k in (-1, 1):
        E.append(limb((cx + k * 45, 1060), (cx + k * 55, 1250), 50, 40, INK if kind == "pipe" else BLUED, sd + 1 + k))
        E.append(shape([(cx + k * 55 - 50, 1236), (cx + k * 55 + 50, 1232), (cx + k * 55 + 60, 1280), (cx + k * 55 - 54, 1282)], INK, sd + 4 + k, 6, parts=1))
    body = [(cx - bw * 0.8, top), (cx + bw * 0.8, top), (cx + bw * 1.05, 1080), (cx - bw * 1.05, 1080)]
    E.append(fill(body, c, sd + 8))
    E.append(clipped(body, fill([(cx - bw * 1.2, top), (cx - bw * 0.2, top), (cx - bw * 0.2, 1100), (cx - bw * 1.2, 1100)], cd, sd + 9)
                     + "".join(stroke([(cx - bw + i * bw / 3, top + 20), (cx - bw * 1.05 + i * bw * 0.7, 1070)], 5, sd + 10 + i, CR if kind != "pipe" else RD, op=0.8) for i in range(4)), sd + 8))  # striped jerkin
    E.append(outline(body, 7, sd + 14, parts=3))
    hy = top - hh * 0.85
    head = ellipse_pts(cx, hy, hh * 0.75, hh, 14, seed=sd + 20, lump=0.07)
    E.append(fill(head, SK, sd + 20))
    E.append(clipped(head, fill([(cx - hh, hy - hh), (cx - hh * 0.3, hy - hh), (cx - hh * 0.2, hy + hh), (cx - hh, hy + hh)], SKD, sd + 21), sd + 20))
    E.append(outline(head, 7, sd + 22, parts=3))
    E.append(_face(cx, hy, hh, sd + 23, "grin" if kind == "drum" else "o"))
    if kind == "pipe":   # puffed cheek
        E.append(shape(ellipse_pts(cx + hh * 0.35, hy + hh * 0.35, 44, 38, 10, seed=sd + 30), SKL, sd + 30, 5, parts=2))
    # feathered cap
    cap = [(cx - hh * 0.8, hy - hh * 0.5), (cx - hh * 0.3, hy - hh * 1.15), (cx + hh * 0.6, hy - hh * 1.05), (cx + hh * 0.85, hy - hh * 0.55)]
    E.append(shape(cap, cd, sd + 31, 6))
    E.append(stroke([(cx - hh * 0.2, hy - hh * 1.05), (cx - hh * 0.9, hy - hh * 1.8), (cx - hh * 1.3, hy - hh * 1.9)], 16, sd + 32, CR, taper=30))
    for i in range(5): E.append(tick(cx - hh * (0.4 + i * 0.18), hy - hh * (1.25 + i * 0.12), 0.9, 14, 3, sd + 33 + i, CRD))
    if kind == "drum":
        d = [(cx - 90, 820), (cx + 170, 820), (cx + 170, 1020), (cx - 90, 1020)]
        E.append(shape(d, RD, sd + 40, LW)); E.append(clipped(d, fill([(cx + 80, 800), (cx + 200, 800), (cx + 200, 1040), (cx + 80, 1040)], RDD, sd + 41)
                                                            + "".join(stroke([(cx - 90 + i * 52, 830), (cx - 64 + i * 52, 1010)], 4, sd + 42 + i, GO) for i in range(5)), sd + 40))
        E.append(shape(ellipse_pts(cx + 40, 820, 130, 30, 14, seed=sd + 50), CR, sd + 50, 6, parts=2))
        for k, (sx, up) in enumerate([(cx - 40, frame == 0), (cx + 120, frame == 1)]):
            tip = (sx + 40, 700 if up else 800)
            E.append(stroke([(sx - 40, 860), tip], 9, sd + 51 + k, GOD))
            E.append(dot(tip[0], tip[1], 12, CR, sd + 53 + k))
            E.append(fill(ellipse_pts(sx - 40, 870, 30, 28, 8, seed=sd + 55 + k), SK, sd + 55 + k)); E.append(outline(ellipse_pts(sx - 40, 870, 30, 28, 8, seed=sd + 55 + k), 5, sd + 57 + k, parts=2))
    elif kind == "pipe":
        a = -0.15 if frame == 0 else -0.05
        p0 = (cx + hh * 0.45, hy + hh * 0.5); p1 = (p0[0] + 300 * math.cos(1.0 + a), p0[1] + 300 * math.sin(1.0 + a))
        E.append(stroke([p0, p1], 22, sd + 40, GOD)); E.append(stroke([p0, p1], 6, sd + 41, GO))
        E.append(shape(ellipse_pts(p1[0], p1[1], 30, 22, 10, seed=sd + 42), GOD, sd + 42, 5, parts=1))
        for i in range(4):
            q = (p0[0] + (p1[0] - p0[0]) * (0.3 + i * 0.13), p0[1] + (p1[1] - p0[1]) * (0.3 + i * 0.13))
            E.append(dot(q[0], q[1], 5, INK, sd + 43 + i))
        for k, u in enumerate([0.4, 0.75]):
            q = (p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u)
            E.append(limb((cx + bw * 0.6 * (1 if k else -0.2), top + 60), q, 46, 38, c, sd + 50 + k, shade=cd))
            E.append(fill(ellipse_pts(q[0], q[1] + 6, 28, 24, 8, seed=sd + 52 + k), SK, sd + 52 + k)); E.append(outline(ellipse_pts(q[0], q[1] + 6, 28, 24, 8, seed=sd + 52 + k), 5, sd + 54 + k, parts=2))
    else:  # fiddle under the chin + bow
        fb = [(cx + 20, hy + hh * 0.8), (cx + 200, hy + hh * 1.3), (cx + 230, hy + hh * 1.7), (cx + 150, hy + hh * 1.9), (cx, hy + hh * 1.5)]
        E.append(shape(fb, GOD, sd + 40, LW)); E.append(clipped(fb, fill([(cx, hy + hh), (cx + 250, hy + hh * 1.5), (cx + 250, hy + 2 * hh), (cx, hy + 2 * hh)], GO, sd + 41, 0.6), sd + 40))
        E.append(stroke([(cx + 180, hy + hh * 1.4), (cx + 340, hy + hh * 1.9)], 14, sd + 42, INK))
        for i in range(3): E.append(stroke([(cx + 60 + i * 10, hy + hh * 1.2), (cx + 330, hy + hh * 1.85 + i * 4)], 2.5, sd + 43 + i, CR))
        ang = -0.5 if frame == 0 else 0.15
        bp = (cx + 110, hy + hh * 1.45)
        E.append(stroke([(bp[0] - 260 * math.cos(ang), bp[1] - 260 * math.sin(ang) + 100), (bp[0] + 220 * math.cos(ang), bp[1] + 220 * math.sin(ang) - 60)], 7, sd + 50, GOD))
        hp = (bp[0] - 200 * math.cos(ang), bp[1] - 200 * math.sin(ang) + 90)
        E.append(limb((cx - bw * 0.6, top + 60), hp, 46, 38, c, sd + 51, shade=cd))
        E.append(fill(ellipse_pts(hp[0], hp[1], 28, 24, 8, seed=sd + 52), SK, sd + 52)); E.append(outline(ellipse_pts(hp[0], hp[1], 28, 24, 8, seed=sd + 52), 5, sd + 53, parts=2))
        E.append(limb((cx + bw * 0.6, top + 60), (cx + 260, hy + hh * 1.7), 46, 38, c, sd + 54, shade=cd))
    return svg(700, 1300, "".join(E))


# ================================================================= PROPS
def chronicle():
    """Canvas 1300x900: an open chronicle; a page of tally marks and a big '400'."""
    E = []
    SHARP[0] = True
    cover = [(40, 120), (1260, 120), (1270, 860), (30, 860)]
    E.append(shape(cover, RDD, 3000, LW))
    for k, pg in enumerate([[(80, 100), (650, 140), (650, 830), (70, 810)], [(650, 140), (1220, 100), (1230, 810), (650, 830)]]):
        E.append(shape(pg, CR, 3001 + k, LW * 0.8))
        E.append(clipped(pg, fill([(600, 100), (700, 100), (700, 860), (600, 860)], CRD, 3003 + k) + scatter_dots(3005 + k, (60, 100, 1240, 840), 30, 2, FINE, 0.3), 3001 + k))
    SHARP[0] = False
    for r in range(8):                                                                                  # tally rows
        for g in range(4):
            x0 = 130 + g * 120; y0 = 200 + r * 72
            for i in range(4):
                E.append(tick(x0 + i * 18, y0 + 20, 1.5, 44, 4, 3010 + r * 40 + g * 5 + i, INK, 0.9))
            E.append(tick(x0 + 28, y0 + 22, 2.6, 86, 4, 3200 + r * 10 + g, RDD, 0.9))
    # '400' in pen strokes on the right page
    x, y = 760, 330
    E.append(stroke([(x + 70, y), (x, y + 170), (x + 110, y + 170)], 22, 3300)); E.append(stroke([(x + 72, y + 10), (x + 78, y + 250)], 22, 3301))
    for k in range(2):
        ox = x + 150 + k * 150
        E.append(outline(ellipse_pts(ox + 50, y + 125, 52, 120, 16, seed=3302 + k), 22, 3302 + k, parts=3))
    E.append(stroke([(780, 650), (1150, 640)], 6, 3310, RDD)); E.append(stroke([(800, 690), (1100, 684)], 4, 3311, FINE))
    for r in range(3):
        for c in range(7):
            E.append(tick(780 + c * 50, 730 + r * 26, 0.05, 30, 3, 3320 + r * 10 + c, FINE, 0.8))
    E.append(stroke([(650, 140), (650, 830)], 6, 3399, FINE))
    return svg(1300, 900, "".join(E))


def note(seed, kind=0):
    E = []
    if kind == 0:
        E.append(fill(ellipse_pts(40, 120, 30, 22, 10, -0.4, seed), INK, seed)); E.append(stroke([(66, 112), (68, 10)], 8, seed + 1))
        E.append(stroke([(68, 12), (100, 40), (104, 80)], 10, seed + 2))
    else:
        for k in (0, 1):
            E.append(fill(ellipse_pts(30 + k * 70, 120 - k * 14, 26, 20, 10, -0.4, seed + k), INK, seed + k)); E.append(stroke([(52 + k * 70, 112 - k * 14), (54 + k * 70, 20 - k * 14)], 7, seed + 2 + k))
        E.append(stroke([(54, 22), (124, 8)], 16, seed + 5))
    return svg(140, 160, "".join(E))


def red_shoes():
    """Canvas 600x300: a pair of little red shoes with cream ribbons."""
    E = []
    for k, (x, y) in enumerate([(170, 170), (390, 190)]):
        sh = [(x - 120, y - 10), (x - 60, y - 50), (x + 40, y - 56), (x + 110, y - 20), (x + 130, y + 30), (x - 120, y + 40)]
        E.append(shape(sh, RD, 3500 + k, LW))
        E.append(clipped(sh, fill([(x - 140, y + 10), (x + 140, y + 10), (x + 140, y + 60), (x - 140, y + 60)], RDD, 3502 + k)
                         + fill([(x - 80, y - 44), (x + 20, y - 48), (x + 30, y - 30), (x - 80, y - 26)], MOUTH, 3504 + k), 3500 + k))
        E.append(stroke([(x - 30, y - 50), (x - 60, y - 100), (x - 20, y - 120)], 8, 3506 + k, CR)); E.append(stroke([(x - 20, y - 50), (x + 20, y - 106), (x + 50, y - 96)], 8, 3508 + k, CR))
        E.append(sparkle(x + 70, y - 14, 14, 3510 + k))
    return svg(600, 300, "".join(E))


def decree():
    """Canvas 700x900: nailed council decree - a crossed-out note and a fiddle."""
    E = []
    SHARP[0] = True
    sh = [(60, 60), (640, 40), (660, 840), (40, 860)]
    E.append(shape(sh, CR, 3600, LW))
    E.append(clipped(sh, fill([(500, 30), (680, 30), (680, 870), (460, 870)], CRD, 3601) + scatter_dots(3602, (40, 40, 660, 860), 24, 2, FINE, 0.3), 3600))
    SHARP[0] = False
    for r in range(3):
        for c in range(8): E.append(tick(120 + c * 55, 130 + r * 40, 0.03, 36, 4, 3610 + r * 10 + c, FINE))
    E.append(fill(ellipse_pts(300, 560, 70, 52, 12, -0.4, 3650), INK, 3650)); E.append(stroke([(362, 540), (366, 300)], 18, 3651)); E.append(stroke([(366, 304), (440, 360), (448, 440)], 20, 3652))
    E.append(stroke([(130, 300), (560, 740)], 34, 3660, RD)); E.append(stroke([(560, 300), (130, 740)], 34, 3661, RD))
    E.append(shape(ellipse_pts(520, 780, 60, 56, 12, seed=3670, lump=0.1), RD, 3670, 6, parts=2)); E.append(stroke([(496, 770), (544, 790)], 5, 3671, RDD))
    for k, (x, y) in enumerate([(100, 90), (600, 80)]):
        E.append(dot(x, y, 14, INK, 3680 + k)); E.append(dot(x - 3, y - 4, 4, CR, 3682 + k))
    return svg(700, 900, "".join(E))


def wagon():
    """Canvas 1100x700 wagon bed (wheels separate), axle points (300,560) and (820,560)."""
    E = []
    SHARP[0] = True
    bed = [(80, 300), (1020, 290), (980, 520), (120, 530)]
    E.append(shape(bed, GO, 3700, LW))
    E.append(clipped(bed, fill([(80, 420), (1040, 410), (1040, 540), (80, 540)], GOD, 3701)
                     + "".join(stroke([(80, 330 + i * 55), (1020, 324 + i * 55)], 4, 3702 + i, GOD) for i in range(4))
                     + scatter_ticks(3710, (80, 300, 1020, 530), 40, 14, 3, 0.02, GOD, 0.8), 3700))
    SHARP[0] = False
    E.append(stroke([(1000, 470), (1090, 430)], 16, 3720, GOD))
    E.append(stroke([(120, 300), (90, 180)], 12, 3721, GOD)); E.append(stroke([(980, 290), (1010, 170)], 12, 3722, GOD))
    E.append(stroke([(90, 190), (1010, 180)], 10, 3723, GOD))
    return svg(1100, 700, "".join(E))


def wheel(seed=3800):
    E = []
    rim = ellipse_pts(150, 150, 130, 130, 18, seed=seed)
    E.append(outline(rim, 22, seed, GOD, parts=3)); E.append(outline(rim, 6, seed + 1, INK, parts=3))
    for i in range(8):
        a = i * math.pi / 4
        E.append(stroke([(150, 150), (150 + 120 * math.cos(a), 150 + 120 * math.sin(a))], 10, seed + 2 + i, GOD))
    E.append(shape(ellipse_pts(150, 150, 28, 28, 10, seed=seed + 20), GO, seed + 20, 6, parts=1))
    return svg(300, 300, "".join(E))


def plank(seed):
    SHARP[0] = True
    p = [(10, 20), (590, 10), (592, 70), (12, 80)]
    out = shape(p, GO, seed, 7) + clipped(p, fill([(0, 50), (600, 44), (600, 90), (0, 90)], GOD, seed + 1) + scatter_ticks(seed + 2, (10, 15, 590, 75), 16, 30, 3, 0.02, GOD, 0.9), seed)
    SHARP[0] = False
    return svg(600, 90, out + dot(40, 45, 6, INK, seed + 3) + dot(560, 40, 6, INK, seed + 4))


def stage():
    """Canvas 1500x800: wooden stage with bunting; top deck at y=200."""
    E = []
    SHARP[0] = True
    deck = [(40, 200), (1460, 200), (1440, 290), (60, 290)]
    front = [(60, 290), (1440, 290), (1430, 760), (70, 760)]
    E.append(shape(front, GOD, 3900, LW))
    E.append(clipped(front, "".join(stroke([(60, 330 + i * 70), (1440, 326 + i * 70)], 5, 3901 + i, INK, op=0.7) for i in range(7))
                     + scatter_ticks(3910, (60, 290, 1440, 760), 70, 30, 3, 0.02, GO, 0.9)
                     + fill([(60, 600), (1440, 560), (1440, 770), (60, 770)], BLUED, 3911, 0.5), 3900))
    E.append(shape(deck, GO, 3920, LW))
    E.append(clipped(deck, "".join(stroke([(40 + i * 110, 200), (60 + i * 110, 290)], 4, 3921 + i, GOD) for i in range(14)), 3920))
    for k, x in enumerate([120, 750, 1380]):
        E.append(shape([(x - 26, 290), (x + 26, 290), (x + 26, 780), (x - 26, 780)], GOD, 3940 + k, 6, parts=2))
    SHARP[0] = False
    # bunting
    E.append(stroke([(40, 40), (400, 110), (750, 60), (1100, 110), (1460, 40)], 5, 3950))
    cols = [RD, CR, BLUE]
    for i in range(16):
        u = i / 15
        x = 60 + u * 1380
        y = 40 + 60 * abs(math.sin(u * math.pi * 2)) + 10
        E.append(shape([(x - 30, y), (x + 30, y + 2), (x, y + 70)], cols[i % 3], 3960 + i, 5, parts=1))
    E.append(stroke([(40, 40), (40, 210)], 14, 3990, GOD)); E.append(stroke([(1460, 40), (1460, 210)], 14, 3991, GOD))
    return svg(1500, 800, "".join(E))


def sun():
    E = []
    E.append(fill(ellipse_pts(200, 200, 110, 110, 18, seed=4000), CR, 4000))
    E.append(clipped(ellipse_pts(200, 200, 110, 110, 18, seed=4000), fill(ellipse_pts(230, 230, 100, 100, 14, seed=4001), GO, 4001, 0.5), 4000))
    for i in range(12):
        a = i * math.pi / 6
        E.append(tick(200 + 160 * math.cos(a), 200 + 160 * math.sin(a), a, 50, 9, 4010 + i, GO))
    return svg(400, 400, "".join(E))


def moon():
    E = [fill(ellipse_pts(150, 150, 120, 120, 30, seed=4100), CR, 4100, 0.12, jit=0)]
    m = ellipse_pts(150, 150, 70, 70, 16, seed=4101)
    E.append(fill(m, CR, 4101)); E.append(clipped(m, fill(ellipse_pts(180, 130, 66, 66, 14, seed=4102), CRD, 4102), 4101))
    E.append(scatter_dots(4103, (110, 120, 170, 190), 6, 6, CRD))
    return svg(300, 300, "".join(E))


def bird(wing):
    a = -0.55 if wing else 0.45
    E = [stroke([(0, 0), (-26, 22 * a - 6), (-50, 14 * a + 2)], 7, 500),
         stroke([(0, 0), (26, 22 * a - 6), (50, 14 * a + 2)], 7, 501),
         dot(0, 2, 5, INK, 502)]
    return svg(120, 80, f'<g transform="translate(60,40)">{"".join(E)}</g>')


def dust(seed):
    pts = ellipse_pts(70, 60, 54, 36, 12, seed=seed, lump=0.18)
    return svg(140, 120, shape(pts, CRD, seed, 5, FINE, 2) + fill(ellipse_pts(56, 50, 24, 14, 8, seed=seed + 1), CR, seed + 1, 0.9))


def sweat(seed):
    return svg(60, 80, shape([(30, 6), (48, 46), (40, 66), (20, 66), (12, 46)], CR, seed, 4, parts=1) + fill([(26, 30), (32, 30), (30, 50)], "#ffffff", seed + 1, 0.8))
