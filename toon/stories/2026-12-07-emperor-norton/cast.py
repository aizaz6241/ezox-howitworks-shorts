"""Emperor Norton (San Francisco, 1859-1880): original caricatures.
 - 'Norton' (historical caricature, Joshua A. Norton): short and round as a barrel, a huge lumpy potato head,
   bushy black beard + moustache, round red nose. Merchant: battered top hat, bottle-green frock coat.
   Emperor: towering beaver hat with a green-and-gold plume, periwinkle army coat, huge gold epaulettes, sabre.
 - 'the Editor' (invented): rake-thin and tall, egg head, green eyeshade visor, giant round spectacles, sharp nose.
 - 'the Patrolman' (invented): a wall of a man, tiny head-top kepi, square jaw, cream walrus moustache.
Extras: townsfolk (miner, lady, clerk, newsboy), shopkeeper, police chief.
All coordinates in 2x 'char units'."""
import math, random
import kit
from kit import stroke, outline, fill, shape, ellipse_pts, dot, tick, scatter_ticks, scatter_dots, region_sampler, clipped, svg, INK, FINE, SHARP

# ---------------------------------------------------------------- LOCKED PALETTE (5 colours)
PER = "#6b7cd4"; PERD = "#3d4894"                             # periwinkle / shade
SK = "#ee6e48"; SKD = "#bd4630"; SKL = "#f8a079"              # orange-red skin (whole cast)
CR = "#f4e6c1"; CRD = "#d4be8c"                               # cream
GO = "#e8a92f"; GOD = "#a8741a"                               # brass gold
GR = "#2f7a66"; GRD = "#1c4c40"                               # bottle green
MOUTH = "#3a0f0a"
BLUE, BLUED = PER, PERD     # names used by the shared face/hand helpers below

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




# ================================================================= shared bits
def P_(cx, cy, s=1.0, ang=0.0, f=1):
    c, si = math.cos(ang), math.sin(ang)
    return lambda x, y: (cx + f * (x * c - y * si) * s, cy + (x * si + y * c) * s)


def coin(cx, cy, r, seed, edge=False):
    E = []
    if edge:
        p = [(cx - r, cy - r * 0.25), (cx + r, cy - r * 0.25), (cx + r, cy + r * 0.25), (cx - r, cy + r * 0.25)]
        return shape(p, GO, seed, 5, parts=1) + stroke([(cx - r * 0.8, cy), (cx + r * 0.8, cy)], 3, seed + 1, GOD)
    c = ellipse_pts(cx, cy, r, r, 14, seed=seed)
    E.append(shape(c, GO, seed, 6, parts=2))
    E.append(clipped(c, fill(ellipse_pts(cx - r * 0.35, cy + r * 0.3, r * 0.9, r * 0.9, 12, seed=seed + 1), GOD, seed + 1, 0.8), seed))
    E.append(outline(ellipse_pts(cx, cy, r * 0.68, r * 0.68, 12, seed=seed + 2), 3, seed + 2, FINE))
    E.append(stroke([(cx - r * 0.2, cy - r * 0.35), (cx + r * 0.2, cy - r * 0.2), (cx - r * 0.1, cy + r * 0.3)], 3.5, seed + 3, FINE))
    E.append(sparkle(cx + r * 0.45, cy - r * 0.45, r * 0.45, seed + 4))
    return "".join(E)


def plume_hat(cx, cy, s, seed, f=1):
    """Norton's beaver hat with feather plume + gold cockade; (cx,cy) = brim centre. Faces right (f=1)."""
    P = P_(cx, cy, s, 0, f)
    E = []
    # plume (behind crown): big green feather sweeping back, gold eye, rib ticks
    pl = [P(40, -250), P(0, -330), P(-110, -400), P(-230, -390), P(-300, -330), P(-250, -350), P(-150, -340), P(-60, -280), P(-10, -220)]
    E.append(shape(pl, GR, seed, LW))
    E.append(clipped(pl, fill([P(-320, -320), P(0, -300), P(40, -230), P(-320, -300)], GRD, seed + 1)
                     + fill(ellipse_pts(*P(-170, -372), 34, 22, 10, seed=seed + 2), GO, seed + 2)
                     + fill(ellipse_pts(*P(-170, -372), 14, 10, 8, seed=seed + 3), PERD, seed + 3), seed))
    E.append(stroke([P(20, -230), P(-60, -320), P(-160, -372), P(-280, -350)], 4, seed + 4, FINE))
    for i in range(10):
        x, y = P(-40 - i * 24, -300 - (i < 5) * i * 12 - (i >= 5) * (60 - (i - 5) * 4))
        E.append(tick(x, y, (0.9 if f > 0 else 2.2), 26, 3, seed + 5 + i, GRD))
    # crown
    cr = [P(-150, -8), P(-140, -270), P(-20, -292), P(110, -276), P(140, -6)]
    E.append(shape(cr, INK, seed + 20, LW))
    E.append(fill([P(96, -268), P(118, -266), P(132, -16), P(108, -14)], PER, seed + 21, 0.85))
    E.append(fill([P(-136, -256), P(-118, -262), P(-120, -14), P(-138, -12)], GRD, seed + 22, 0.7))
    for i in range(7):
        E.append(stroke([P(-100 + i * 30, -250), P(-104 + i * 30, -40)], 2.5, seed + 23 + i, PERD, op=0.7))
    # gold band + cockade
    E.append(shape([P(-146, -70), P(138, -62), P(140, -8), P(-150, -10)], GO, seed + 31, LW * 0.8))
    for i in range(10):
        E.append(tick(*P(-130 + i * 28, -38), 1.57, 20, 3, seed + 32 + i, GOD))
    ck = ellipse_pts(*P(70, -110), 46, 46, 16, seed=seed + 45, lump=0.15)
    E.append(shape(ck, CR, seed + 45, 6, parts=2))
    E.append(shape(ellipse_pts(*P(70, -110), 24, 24, 12, seed=seed + 46), GO, seed + 46, 5, parts=1))
    for i in range(12):
        a = i * TAU / 12
        x, y = P(70 + 36 * math.cos(a), -110 + 36 * math.sin(a))
        E.append(tick(x, y, a, 10, 3, seed + 47 + i, CRD))
    E.append(sparkle(*P(84, -124), 12, seed + 60))
    # brim
    br = [P(-230, 0), P(-140, -30), P(20, -36), P(160, -28), P(250, -2), P(160, 22), P(0, 18), P(-160, 24)]
    E.append(shape(br, INK, seed + 61, LW))
    E.append(stroke([P(30, 14), P(150, 16), P(236, 2)], 6, seed + 62, PER))
    return "".join(E)


def top_hat(cx, cy, s, seed, f=1):
    """Norton's battered merchant top hat (dented, patched)."""
    P = P_(cx, cy, s, 0, f)
    E = []
    cr = [P(-130, -8), P(-150, -200), P(-60, -224), P(30, -196), P(110, -232), P(128, -6)]
    E.append(shape(cr, GRD, seed, LW))
    E.append(clipped(cr, fill([P(-170, -260), P(-90, -260), P(-100, 0), P(-170, 0)], INK, seed + 1, 0.8)
                     + fill([P(80, -240), P(140, -240), P(140, 0), P(100, 0)], GR, seed + 2, 0.9)
                     + scatter_ticks(seed + 3, region_sampler(cr), 26, 10, 3, 1.4, INK, 0.5), seed))
    patch = [P(-40, -150), P(20, -160), P(26, -100), P(-36, -96)]
    E.append(shape(patch, CRD, seed + 4, 5, parts=1))
    for i in range(5):
        E.append(tick(*P(-40 + i * 15, -154), 1.4, 12, 3, seed + 5 + i, INK))
    E.append(stroke([P(20, -196), P(30, -170), P(26, -150)], 4, seed + 11, INK))
    E.append(shape([P(-134, -60), P(126, -56), P(128, -10), P(-132, -12)], INK, seed + 12, 6))
    br = [P(-210, 4), P(-130, -22), P(20, -26), P(150, -18), P(220, 6), P(150, 24), P(0, 18), P(-150, 26)]
    E.append(shape(br, GRD, seed + 13, LW))
    E.append(stroke([P(30, 14), P(150, 16), P(210, 6)], 5, seed + 14, GR))
    return "".join(E)


# ================================================================= NORTON
NO_EX = ["neutral", "blink", "smug", "shock", "anger", "grief"]


def no_head(expr="neutral", hat="plume"):
    """Head canvas 1000x1000, neck pivot (500,900). Faces right."""
    E = []
    ch = {"shock": 42, "smug": 6, "anger": 8, "joy": 20}.get(expr, 0)
    H = [(330, 380), (440, 330), (570, 322), (670, 360), (730, 440), (752, 530), (746, 610), (738, 670),
         (728, 730 + ch * .3), (696, 800 + ch), (620, 856 + ch), (520, 872 + ch), (420, 850 + ch * .6),
         (345, 780), (298, 680), (282, 560), (296, 450)]
    E.append(shape([(430, 760), (580, 770), (590, 930), (420, 930)], SKD, 3, LW, parts=2))   # neck
    E.append(fill(H, SK, 11))
    sh = fill([(240, 300), (430, 300), (400, 500), (380, 660), (440, 920), (240, 920)], SKD, 12)
    sh += fill([(600, 560), (660, 545), (700, 580), (672, 612), (612, 606)], SKL, 15)
    sh += scatter_dots(18, region_sampler([(560, 520), (720, 520), (710, 620), (560, 620)]), 14, 2.4, FINE, 0.6)
    E.append(clipped(H, sh, 11))
    E.append(outline(H, LW, 21, parts=4))
    # curly black hair tufts at the back under the hat
    hair = [(296, 430), (360, 400), (410, 420), (390, 500), (350, 560), (330, 620), (300, 600), (286, 520)]
    E.append(fill(hair, INK, 25))
    for i in range(6):
        E.append(stroke([(300 + i * 4, 450 + i * 28), (286 + i * 3, 462 + i * 28), (292 + i * 3, 476 + i * 28)], 6, 26 + i))
    # ear
    ear = [(352, 520), (398, 512), (412, 566), (402, 620), (370, 640), (340, 610), (336, 560)]
    E.append(shape(ear, SKD, 32, LW, parts=2))
    E.append(stroke([(390, 534), (370, 548), (366, 586), (384, 612)], 5, 33, FINE))
    # BEARD: full, solid black, barbed edge, periwinkle sheen
    bd = [(392, 500), (430, 600), (486, 676), (566, 716), (650, 724), (742, 676), (760, 744 + ch * .6),
          (732, 850 + ch), (650, 924 + ch), (540, 944 + ch), (440, 908 + ch * .7), (372, 812), (346, 690), (352, 580)]
    E.append(fill(bd, INK, 40))
    for i in range(12):
        a = 0.35 + i * 0.2
        x = 560 + 190 * math.cos(a) * (1.05 if i % 2 else 0.95); y = 760 + ch * 0.8 + 170 * math.sin(a)
        E.append(tick(x, y, a, 26, 5, 41 + i, INK))
    for i in range(6):
        E.append(stroke([(430 + i * 40, 760 + ch * .5 + (i % 2) * 20), (440 + i * 40, 820 + ch * .7), (430 + i * 42, 880 + ch * .8)], 3.5, 60 + i, PER, op=0.55))
    # mouth area inside the beard (lip patch so the open mouth reads)
    mx, my = 650, 726
    E.append(fill(ellipse_pts(mx, my + 6 + ch * 0.25, 70, 24 + ch * 0.4, 12, seed=70), SKD, 70))
    E.append(mouth(mx, my, 0.85, "neutral" if expr in ("neutral", "blink") else expr, ch, 72, tilt=-0.05))
    # bushy moustache ABOVE the mouth (never covers it)
    mo = [(548, 690), (590, 662), (650, 650), (712, 654), (770, 680), (790, 706), (752, 698), (712, 688), (660, 690), (606, 702)]
    E.append(fill(mo, INK, 80, jit=0.8))
    for i in range(8):
        E.append(tick(560 + i * 28, 700 - (i > 5) * 4, 1.45, 14, 4, 81 + i, INK))
    # round red potato nose
    nose = ellipse_pts(712, 610, 58, 46, 14, seed=90, lump=0.08)
    E.append(fill(nose, SK, 90))
    E.append(clipped(nose, fill([(640, 630), (790, 630), (790, 680), (640, 680)], SKD, 91)
                     + fill(ellipse_pts(730, 592, 18, 12, 8, seed=92), SKL, 92)
                     + scatter_dots(93, (680, 590, 760, 640), 9, 2.4, FINE, 0.7), 90))
    E.append(outline(nose, LW, 94, parts=2))
    E.append(fill(ellipse_pts(728, 644, 13, 7, 10, -0.2, 95), INK, 95))
    # eyes: small hooded, stacked bags
    eexpr = {"joy": "joy"}.get(expr, expr)
    E.append(eye(600, 516, 30, 17, eexpr, 100, near=True))
    E.append(eye(712, 512, 18, 13, eexpr, 110, near=False))
    for k, (dy, op) in enumerate([(28, 1), (44, 0.8)]):
        E.append(stroke([(572, 518 + dy), (600, 524 + dy), (632, 516 + dy)], 4.5, 120 + k, FINE, op=op))
        E.append(stroke([(698, 516 + dy * .8), (714, 520 + dy * .8), (728, 514 + dy * .8)], 3.5, 122 + k, FINE, op=op))
    for i in range(3):
        E.append(tick(556, 508 + i * 11, 3.0 + i * 0.25, 16, 3.5, 125 + i, FINE))
    # bushy brows
    E.append(brow(548, 470, 636, 470, expr, 20, 130))
    E.append(brow(690, 468, 742, 474, expr, 15, 131))
    if expr == "anger":
        E.append(stroke([(650, 460), (660, 488)], 4, 132, FINE)); E.append(stroke([(668, 458), (672, 486)], 4, 133, FINE))
        E.append(stroke([(688, 628), (700, 608)], 5, 134))   # flared nostril
    if expr == "grief":
        E.append(shape([(624, 556), (636, 580), (630, 600), (618, 588)], CR, 135, 3, parts=1))   # tear
    if expr == "shock":
        E.append(stroke([(600, 360), (590, 330)], 5, 136)); E.append(stroke([(660, 356), (670, 326)], 5, 137))
    # hat
    if hat == "plume":
        E.append(plume_hat(520, 400, 1.0, 140))
    elif hat == "top":
        E.append(top_hat(520, 392, 1.0, 200))
    return "".join(E)


def _norton_legs(E, trous, trous_d, stripe=None):
    far = [(470, 1520), (580, 1520), (572, 1890), (486, 1890)]
    near = [(590, 1510), (720, 1510), (712, 1890), (610, 1892)]
    E.append(shape(far, trous_d, 300, LW))
    E.append(shape(near, trous, 301, LW))
    E.append(clipped(near, fill([(580, 1500), (632, 1500), (640, 1900), (580, 1900)], trous_d, 302), 301))
    if stripe:
        E.append(stroke([(700, 1530), (696, 1880)], 10, 303, stripe))
        E.append(stroke([(566, 1540), (562, 1880)], 8, 304, stripe, op=0.7))
    else:  # checked trousers: dash rows
        E.append(scatter_ticks(305, region_sampler(near), 30, 12, 3, 0.1, FINE, 0.6))
        E.append(scatter_ticks(306, region_sampler(near), 30, 12, 3, 1.57, FINE, 0.6))
    E.append(shape([(462, 1872), (578, 1872), (600, 1920), (592, 1954), (448, 1954)], INK, 307, LW))
    E.append(shape([(600, 1870), (716, 1866), (790, 1910), (786, 1956), (594, 1956)], INK, 308, LW))
    E.append(stroke([(714, 1888), (770, 1912)], 6, 309, PER))


TORSO = [(430, 770), (600, 742), (770, 770), (860, 880), (912, 1050), (922, 1250), (884, 1450), (804, 1566),
         (600, 1598), (400, 1566), (318, 1450), (284, 1250), (296, 1050), (340, 880)]


def no_body(kind="emp"):
    """Body canvas 1200x2000, feet pivot (600,1960), neck (600,760), shoulder (790,840)."""
    E = []
    emp = kind == "emp"
    coat, coat_d = (PER, PERD) if emp else (GR, GRD)
    _norton_legs(E, PERD if emp else GRD, INK if not emp else "#2b3370", GO if emp else None)
    if emp:   # sabre scabbard hanging at the far hip
        sc = [(372, 1350), (396, 1360), (250, 1880), (226, 1872)]
        E.append(shape(sc, INK, 310, LW * 0.8))
        E.append(stroke([(384, 1372), (244, 1860)], 4, 311, PER, op=0.8))
        E.append(shape([(220, 1860), (256, 1870), (248, 1904), (222, 1898)], GO, 312, 5, parts=1))
    # far arm (shade), hanging
    fa = [(352, 830), (440, 850), (410, 1220), (390, 1330), (320, 1330), (318, 1200)]
    E.append(shape(fa, coat_d, 320, LW))
    E.append(shape([(316, 1300), (396, 1300), (398, 1346), (314, 1348)], GO if emp else CRD, 321, 6, parts=2))
    E.append(hand_hang(356, 1386, 1.0, 322))
    # coat body
    skirt = TORSO + [] if emp else TORSO
    E.append(fill(TORSO, coat, 330))
    sh = fill([(250, 700), (470, 700), (440, 1100), (420, 1620), (250, 1620)], coat_d, 331)
    sh += fill([(600, 1380), (940, 1440), (940, 1620), (600, 1620)], coat_d, 332)
    sh += fill([(880, 900), (930, 900), (930, 1400), (890, 1400)], SKD, 333, 0.45)
    sh += scatter_ticks(334, region_sampler(TORSO), 150, 10, 3, 0.9, FINE, 0.5)
    E.append(clipped(TORSO, sh, 330))
    E.append(outline(TORSO, LW, 335, parts=5))
    if emp:
        # coat front edge, two rows of brass buttons, gold belt + buckle, high gold collar, epaulettes, medal
        E.append(stroke([(606, 790), (612, 1200), (604, 1590)], 6, 340))
        for i in range(6):
            for k, x in enumerate([548, 668]):
                y = 860 + i * 92
                E.append(shape(ellipse_pts(x + (k * 2 - 1) * i * 3, y, 13, 12, 8, seed=341 + i * 2 + k), GO, 341 + i * 2 + k, 4, parts=1))
                E.append(dot(x + (k * 2 - 1) * i * 3 + 4, y - 4, 3, CR, 360 + i * 2 + k))
        belt = [(316, 1300), (900, 1290), (896, 1370), (322, 1384)]
        E.append(clipped(TORSO, shape(belt, GO, 380, LW * 0.8) + fill([(280, 1340), (940, 1330), (940, 1400), (280, 1400)], GOD, 381, 0.8), 330))
        E.append(shape([(570, 1290), (650, 1288), (652, 1380), (568, 1382)], CR, 382, 6, parts=2))
        E.append(shape([(588, 1310), (632, 1308), (634, 1360), (586, 1362)], GO, 383, 4, parts=1))
        col = [(470, 740), (600, 724), (730, 742), (726, 800), (600, 790), (474, 804)]
        E.append(shape(col, GO, 384, LW * 0.8))
        for i in range(8):
            E.append(tick(490 + i * 32, 770, 1.57, 22, 3, 385 + i, GOD))
        for side, (ex, ey) in enumerate([(420, 806), (790, 806)]):
            ep = ellipse_pts(ex, ey, 92, 38, 14, seed=400 + side, lump=0.05)
            for j in range(11):
                x = ex - 80 + j * 16
                E.append(stroke([(x, ey + 20), (x + 2, ey + 64), (x - 1, ey + 90)], 7, 410 + side * 20 + j, GO))
                E.append(tick(x + 1, ey + 90, 1.57, 10, 4, 440 + side * 20 + j, GOD))
            E.append(shape(ep, GO, 400 + side, LW * 0.8))
            E.append(clipped(ep, fill([(ex - 100, ey + 8), (ex + 100, ey + 8), (ex + 100, ey + 50), (ex - 100, ey + 50)], GOD, 470 + side), 400 + side))
            E.append(sparkle(ex + 40, ey - 12, 14, 480 + side))
        st = [(712, 980), (726, 1010), (758, 1012), (732, 1032), (742, 1062), (712, 1044), (684, 1062), (694, 1032), (668, 1012), (700, 1010)]
        E.append(shape(st, GO, 490, 5, parts=2))
        E.append(stroke([(700, 940), (712, 980)], 8, 491, GR)); E.append(stroke([(724, 940), (712, 980)], 8, 492, "#a8322a"))
    else:
        # cream waistcoat, black cravat, watch chain, lapels, patched elbow
        wc = [(520, 780), (684, 780), (700, 1100), (660, 1300), (540, 1300), (504, 1100)]
        E.append(shape(wc, CR, 500, 6))
        E.append(clipped(wc, fill([(500, 760), (560, 760), (560, 1320), (500, 1320)], CRD, 501)
                         + scatter_dots(502, region_sampler(wc), 26, 3, CRD), 500))
        for i in range(4):
            E.append(dot(604, 860 + i * 110, 8, GOD, 503 + i))
        E.append(stroke([(560, 1000), (600, 1040), (650, 1030), (690, 1000)], 8, 510, GO))
        E.append(shape([(540, 760), (600, 790), (662, 760), (640, 830), (600, 850), (560, 830)], INK, 511, 6))
        E.append(shape([(480, 770), (522, 778), (560, 1100), (520, 1040), (470, 880)], GRD, 512, 7))
        E.append(shape([(720, 770), (680, 780), (646, 1100), (690, 1040), (736, 880)], GRD, 513, 7))
        for i in range(3):
            E.append(dot(470 + i * 8, 1450 + i * 20, 9, GRD, 520 + i))
    return "".join(E)


def _sleeve(E, a, b, c, coat, coat_d, cuff, seed):
    E.append(limb(a, b, 120, 100, coat, seed, shade=coat_d))
    E.append(limb(b, c, 104, 88, coat, seed + 3, shade=coat_d))
    E.append(fill(ellipse_pts(b[0], b[1], 52, 52, 12, seed=seed + 6), coat, seed + 6))
    dx, dy = c[0] - b[0], c[1] - b[1]; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    cf = [(c[0] - nx * 50 - ux * 30, c[1] - ny * 50 - uy * 30), (c[0] + nx * 50 - ux * 30, c[1] + ny * 50 - uy * 30),
          (c[0] + nx * 50 + ux * 6, c[1] + ny * 50 + uy * 6), (c[0] - nx * 50 + ux * 6, c[1] - ny * 50 + uy * 6)]
    E.append(shape(cf, cuff, seed + 7, 6, parts=2))
    E.append(scatter_ticks(seed + 8, region_sampler([a, b, c]), 14, 10, 3, 0.9, FINE, 0.5))


def proclamation(cx, cy, s, seed, ang=0.0):
    """A hand-written proclamation sheet (lines as ink ticks, red seal, big flourish)."""
    P = P_(cx, cy, s, ang)
    E = []
    SHARP[0] = True
    sheet = [P(0, -150), P(240, -140), P(232, 160), P(-6, 150)]
    E.append(shape(sheet, CR, seed, LW))
    E.append(clipped(sheet, fill([P(160, -160), P(260, -160), P(260, 170), P(140, 170)], CRD, seed + 1), seed))
    SHARP[0] = False
    E.append(stroke([P(40, -110), P(90, -124), P(140, -108), P(196, -118)], 7, seed + 2))
    for r in range(7):
        for c in range(5):
            E.append(tick(*P(30 + c * 38 + (r % 2) * 6, -70 + r * 28), ang + 0.05, 26, 3, seed + 10 + r * 7 + c, FINE, 0.9))
    E.append(shape(ellipse_pts(*P(190, 116), 24, 22, 10, seed=seed + 70), "#a8322a", seed + 70, 5, parts=2))
    E.append(stroke([P(30, 120), P(80, 104), P(130, 126)], 5, seed + 71))
    return "".join(E)


def money_bag(cx, cy, s, seed):
    P = P_(cx, cy, s)
    E = []
    bag = [P(-80, 0), P(-30, -40), P(30, -40), P(90, 10), P(110, 110), P(70, 170), P(-70, 170), P(-110, 100)]
    E.append(shape(bag, CRD, seed, LW))
    E.append(clipped(bag, fill([P(-120, 60), P(0, 40), P(-20, 190), P(-120, 190)], GOD, seed + 1, 0.6)
                     + scatter_ticks(seed + 2, region_sampler(bag), 26, 10, 3, 0.4, FINE, 0.6), seed))
    E.append(shape([P(-50, -40), P(50, -44), P(40, -70), P(-40, -66)], CRD, seed + 3, 6, parts=2))
    E.append(stroke([P(-46, -40), P(48, -42)], 9, seed + 4, "#a8322a"))
    E.append(stroke([P(-10, 60), P(20, 50), P(-10, 90), P(20, 120)], 9, seed + 5, GOD))
    E.append(stroke([P(4, 40), P(4, 140)], 6, seed + 6, GOD))
    for i in range(3):
        E.append(coin(*P(-60 + i * 50, -76 - (i == 1) * 18), 22, seed + 10 + i * 6))
    return "".join(E)


def paper_note(cx, cy, s, seed, ang=0.0):
    """Norton's own printed bank note: cream paper, green border, portrait oval, seal."""
    P = P_(cx, cy, s, ang)
    E = []
    SHARP[0] = True
    n = [P(-120, -60), P(120, -60), P(120, 60), P(-120, 60)]
    E.append(shape(n, CR, seed, 6))
    E.append(outline([P(-104, -46), P(104, -46), P(104, 46), P(-104, 46)], 4, seed + 1, GR))
    SHARP[0] = False
    E.append(shape(ellipse_pts(*P(-56, 0), 30, 36, 12, seed=seed + 2), GR, seed + 2, 4, parts=2))
    E.append(fill(ellipse_pts(*P(-56, 4), 16, 20, 10, seed=seed + 3), CR, seed + 3))
    E.append(dot(*P(64, 12), 16, "#a8322a", seed + 4))
    for r in range(3):
        E.append(stroke([P(-10, -24 + r * 18), P(84, -26 + r * 18)], 3.5, seed + 5 + r, FINE))
    return "".join(E)


def no_arm(kind="hang", coat="emp"):
    """Near arm canvas 1200x2000, shoulder pivot (790,840)."""
    E = []
    c, cd = (PER, PERD) if coat == "emp" else (GR, GRD)
    cuff = GO if coat == "emp" else CRD
    s0 = (790, 840)
    if kind == "hang":
        _sleeve(E, s0, (860, 1100), (856, 1300), c, cd, cuff, 600)
        E.append(hand_hang(856, 1360, 1.1, 610))
    elif kind == "paper":    # arm forward, fist holding a proclamation
        _sleeve(E, s0, (930, 1060), (1050, 1130), c, cd, cuff, 620)
        E.append(proclamation(1040, 1010, 0.8, 630, -0.1))
        E.append(hand_grip(1080, 1130, 1.0, True, 640))
    elif kind == "point":
        _sleeve(E, s0, (930, 680), (1050, 560), c, cd, cuff, 650)
        E.append(hand_point(1080, 530, 1.1, 660, ang=-0.8))
    elif kind == "bag":
        _sleeve(E, s0, (900, 1080), (900, 1200), c, cd, cuff, 670)
        E.append(money_bag(900, 1290, 0.9, 680))
        E.append(hand_fist(900, 1230, 1.0, 690, ring=True))
    elif kind == "note":
        _sleeve(E, s0, (940, 1040), (1060, 980), c, cd, cuff, 700)
        E.append(paper_note(1140, 930, 1.0, 710, -0.25))
        E.append(hand_grip(1090, 970, 1.0, True, 720))
    elif kind == "salute":
        _sleeve(E, s0, (1040, 600), (930, 350), c, cd, cuff, 730)
        E.append(hand_open(900, 290, 1.15, 740, ang=-2.0))
    elif kind == "sword":
        _sleeve(E, s0, (940, 650), (1000, 450), c, cd, cuff, 750)
        bl = [(988, 410), (1012, 410), (1060, -40), (1040, -60)]
        E.append(shape(bl, CR, 760, 6, parts=2))
        E.append(stroke([(1000, 400), (1046, -30)], 3, 761, CRD))
        E.append(shape([(930, 410), (1070, 404), (1072, 430), (928, 436)], GO, 762, 6, parts=1))
        E.append(sparkle(1050, -10, 30, 763))
        E.append(hand_fist(1000, 460, 1.0, 764))
    elif kind == "bow":      # sweeping bow: arm across the belly
        _sleeve(E, s0, (900, 1050), (700, 1150), c, cd, cuff, 770)
        E.append(hand_open(660, 1160, 1.0, 780, ang=3.0))
    return "".join(E)


# ================================================================= THE EDITOR
ED_EX = ["neutral", "blink", "joy", "shock", "smug"]


def ed_head(expr="neutral"):
    """Tall egg head, visor, giant round spectacles, sharp nose. Canvas 1000x1000, neck pivot (500,900). Faces right."""
    E = []
    ch = {"shock": 50, "joy": 30, "smug": 6}.get(expr, 0)
    E.append(shape([(450, 720), (548, 730), (556, 930), (446, 930)], SKD, 803, LW, parts=2))
    E.append(stroke([(520, 800), (534, 822), (522, 846)], 5, 804, FINE))     # Adam's apple
    H = [(400, 260), (480, 180), (580, 170), (650, 220), (690, 320), (700, 440), (690, 560), (676, 640 + ch * .4),
         (650, 720 + ch), (600, 770 + ch), (530, 780 + ch), (470, 740), (420, 640), (390, 520), (380, 380)]
    E.append(fill(H, SK, 811))
    sh = fill([(330, 150), (470, 150), (450, 420), (470, 800), (330, 800)], SKD, 812)
    sh += fill([(600, 540), (650, 530), (670, 570), (630, 590)], SKL, 813)
    sh += scatter_ticks(814, region_sampler([(480, 640), (660, 620), (640, 760), (500, 760)]), 30, 8, 3, 1.3, FINE, 0.6)
    E.append(clipped(H, sh, 811))
    E.append(outline(H, LW, 815, parts=4))
    # comb-over: thin black strands across the dome
    for i in range(7):
        E.append(stroke([(400, 300 + i * 8), (480, 230 + i * 6), (580, 214 + i * 8), (640, 250 + i * 4)], 5, 820 + i))
    # big ear + pencil behind it
    ear = [(390, 440), (448, 430), (462, 500), (452, 580), (412, 600), (378, 560), (372, 490)]
    E.append(shape(ear, SKD, 830, LW, parts=2))
    E.append(stroke([(436, 454), (414, 470), (412, 520), (428, 560)], 5, 831, FINE))
    pen = [(300, 400), (520, 360), (526, 378), (306, 420)]
    E.append(shape(pen, GO, 832, 6, parts=1))
    E.append(fill([(520, 360), (560, 362), (526, 378)], CRD, 833)); E.append(dot(556, 363, 4, INK, 834))
    # eyes behind giant spectacles (magnified)
    E.append(eye(590, 440, 30, 22, expr, 840, near=True))
    E.append(eye(676, 438, 18, 16, expr, 850, near=False))
    E.append(brow(548, 376, 630, 380, expr, 12, 860))
    E.append(brow(660, 378, 700, 384, expr, 10, 861))
    for cx, cy, r, sd in [(590, 444, 66, 870), (680, 442, 40, 880)]:
        ln = ellipse_pts(cx, cy, r, r * 0.92, 18, seed=sd)
        E.append(fill(ln, CR, sd, 0.28))
        E.append(outline(ln, 7, sd + 1, parts=2))
        E.append(stroke([(cx + r * 0.2, cy - r * 0.6), (cx + r * 0.5, cy - r * 0.3)], 5, sd + 2, CR, op=0.9))
    E.append(stroke([(656, 440), (640, 436)], 6, 890))
    E.append(stroke([(524, 440), (450, 460)], 6, 891))
    # sharp long nose
    nose = [(640, 470), (690, 560), (770, 612), (720, 626), (680, 630), (650, 600)]
    E.append(fill(nose, SK, 900))
    E.append(clipped(nose, fill([(640, 590), (780, 600), (780, 640), (640, 640)], SKD, 901) + fill([(660, 500), (672, 498), (700, 560), (688, 566)], SKL, 902), 900))
    E.append(stroke([(640, 472), (690, 560), (772, 610), (720, 628), (684, 630)], LW, 903))
    E.append(fill(ellipse_pts(700, 620, 10, 5, 8, -0.2, 904), INK, 904))
    # small mouth over a receding chin
    E.append(mouth(632, 686, 0.62, expr if expr != "blink" else "neutral", ch, 910, tilt=0.05))
    E.append(stroke([(560, 740 + ch), (600, 752 + ch), (640, 742 + ch)], 4, 920, FINE))
    # green eyeshade visor (translucent) around the forehead
    band = [(380, 330), (560, 296), (700, 320), (700, 350), (560, 330), (384, 368)]
    E.append(shape(band, GRD, 930, 6, parts=2))
    vis = [(560, 310), (700, 316), (820, 360), (790, 380), (690, 356), (570, 344)]
    E.append(fill(vis, GR, 931, 0.78))
    E.append(outline(vis, 6, 932, parts=2))
    E.append(fill([(600, 344), (780, 378), (700, 420), (600, 380)], GR, 933, 0.18))
    return "".join(E)


def ed_body():
    """Tall thin. Canvas 1200x2000, feet (600,1960), neck (600,520), shoulder (700,600)."""
    E = []
    far = [(520, 1150), (590, 1150), (586, 1890), (530, 1890)]
    near = [(600, 1150), (680, 1150), (690, 1890), (614, 1892)]
    E.append(shape(far, PERD, 1000, LW)); E.append(shape(near, PER, 1001, LW))
    E.append(clipped(near, fill([(590, 1140), (630, 1140), (640, 1900), (590, 1900)], PERD, 1002), 1001))
    E.append(shape([(510, 1874), (600, 1874), (624, 1920), (618, 1954), (500, 1954)], INK, 1003, LW))
    E.append(shape([(608, 1872), (690, 1868), (760, 1910), (756, 1956), (602, 1956)], INK, 1004, LW))
    # far arm in shade (rolled shirt sleeve)
    fa = [(500, 600), (556, 616), (540, 920), (520, 1000), (468, 1000), (470, 900)]
    E.append(shape(fa, CRD, 1010, LW))
    E.append(stroke([(476, 760), (548, 770)], 12, 1011, GO))   # sleeve garter
    E.append(hand_hang(496, 1040, 0.9, 1012))
    shirt = [(500, 540), (600, 516), (700, 540), (730, 640), (716, 900), (720, 1170), (480, 1170), (480, 900), (470, 640)]
    E.append(fill(shirt, CR, 1020))
    E.append(clipped(shirt, fill([(440, 500), (560, 500), (540, 1200), (440, 1200)], CRD, 1021)
                     + "".join(stroke([(500 + i * 30, 560), (496 + i * 30, 1160)], 2.5, 1022 + i, CRD, op=0.8) for i in range(8)), 1020))
    E.append(outline(shirt, LW, 1031, parts=4))
    wc = [(520, 600), (690, 600), (712, 900), (700, 1150), (500, 1150), (500, 900)]
    E.append(fill(wc, GRD, 1032))
    E.append(clipped(wc, fill([(480, 580), (580, 580), (560, 1160), (480, 1160)], INK, 1033, 0.6)
                     + scatter_ticks(1034, region_sampler(wc), 40, 9, 3, 0.8, FINE, 0.5), 1032))
    E.append(outline(wc, 7, 1035, parts=3))
    E.append(shape([(560, 540), (640, 540), (620, 640), (600, 700), (580, 640)], CR, 1036, 6, parts=2))
    for i in range(5):
        E.append(dot(604, 720 + i * 90, 8, GO, 1040 + i))
    E.append(shape([(560, 530), (600, 548), (640, 528), (644, 566), (600, 556), (556, 568)], "#a8322a", 1046, 6, parts=2))
    E.append(stroke([(520, 1150), (700, 1150)], 14, 1047))
    return "".join(E)


def newspaper(cx, cy, s, seed, head="EMPEROR!", ang=0.0):
    """Open broadsheet with a bold headline (Bitter Black) + columns of ink ticks + a little woodcut crown."""
    P = P_(cx, cy, s, ang)
    E = []
    SHARP[0] = True
    sh = [P(-220, -300), P(220, -290), P(214, 300), P(-224, 290)]
    E.append(shape(sh, CR, seed, LW))
    E.append(clipped(sh, fill([P(-10, -320), P(240, -320), P(240, 320), P(-10, 320)], CRD, seed + 1, 0.7), seed))
    SHARP[0] = False
    E.append(stroke([P(-2, -250), P(0, 280)], 3, seed + 2, FINE))
    E.append(stroke([P(-200, -248), P(200, -244)], 4, seed + 3))
    x, y = P(0, -192)
    deg = math.degrees(ang)
    E.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="Bitter" font-weight="900" font-size="{64 * s:.1f}" fill="{INK}" '
             f'text-anchor="middle" transform="rotate({deg:.2f} {x:.1f} {y:.1f})">{head}</text>')
    x2, y2 = P(0, -270)
    E.append(f'<text x="{x2:.1f}" y="{y2:.1f}" font-family="Cardo" font-weight="700" font-size="{30 * s:.1f}" fill="{INK}" '
             f'text-anchor="middle" transform="rotate({deg:.2f} {x2:.1f} {y2:.1f})">DAILY BULLETIN</text>')
    # woodcut crown
    cr = [P(-60, -120), P(-40, -160), P(-20, -126), P(0, -170), P(20, -126), P(40, -160), P(60, -120), P(56, -90), P(-56, -90)]
    E.append(shape(cr, GO, seed + 4, 5, parts=2))
    for c in range(2):
        for r in range(11):
            E.append(tick(*P(-180 + c * 210 + 70, -60 + r * 30), ang + 0.02, 150, 3, seed + 10 + c * 20 + r, FINE, 0.85))
    return "".join(E)


def ed_arm(kind="desk"):
    """Near arm canvas 1200x2000, shoulder (700,600)."""
    E = []
    s0 = (700, 600)

    def sl(a, b, c, sd):
        E.append(limb(a, b, 80, 66, CR, sd, shade=CRD))
        E.append(limb(b, c, 66, 56, SK, sd + 3, shade=SKD))
        E.append(stroke([(a[0] + (b[0] - a[0]) * 0.55 - 34, a[1] + (b[1] - a[1]) * 0.55), (a[0] + (b[0] - a[0]) * 0.55 + 34, a[1] + (b[1] - a[1]) * 0.55 + 6)], 12, sd + 6, GO))
        E.append(scatter_ticks(sd + 7, region_sampler([b, c, (c[0] + 20, c[1])]), 8, 8, 3, 1.2, FINE, 0.5))
    if kind == "desk":
        sl(s0, (790, 900), (900, 1080), 1100)
        E.append(hand_open(930, 1100, 1.0, 1110, ang=0.4))
    elif kind == "paper":
        E.append(newspaper(640, 760, 1.05, 1120, ang=-0.04))
        sl(s0, (830, 880), (820, 680), 1130)
        E.append(hand_grip(830, 620, 1.0, True, 1140, flip=True))
    elif kind == "belly":   # laughing, hand slapping the belly
        sl(s0, (820, 860), (640, 960), 1150)
        E.append(hand_open(600, 980, 1.0, 1160, ang=3.0))
    elif kind == "throw":   # hands fly up in shock
        sl(s0, (860, 480), (900, 240), 1170)
        E.append(hand_open(910, 190, 1.0, 1180, ang=-1.4))
    return "".join(E)


# ================================================================= THE PATROLMAN
PO_EX = ["neutral", "blink", "anger", "smug", "shock"]


def po_head(expr="neutral"):
    """Square jaw slab, tiny eyes, cream walrus moustache, kepi. Canvas 1000x1000, neck pivot (500,900)."""
    E = []
    ch = {"shock": 36, "smug": 6, "anger": 6}.get(expr, 0)
    E.append(shape([(380, 760), (640, 770), (660, 940), (360, 940)], SKD, 1203, LW, parts=2))
    H = [(330, 420), (450, 380), (600, 380), (700, 420), (740, 500), (752, 600), (760, 700), (752, 790 + ch),
         (700, 860 + ch), (560, 880 + ch), (420, 860 + ch * .6), (340, 790), (310, 680), (306, 540)]
    E.append(fill(H, SK, 1211))
    sh = fill([(250, 350), (420, 350), (400, 600), (430, 950), (250, 950)], SKD, 1212)
    sh += fill([(640, 580), (700, 570), (720, 610), (670, 630)], SKL, 1213)
    sh += scatter_ticks(1214, region_sampler([(430, 760), (740, 760), (720, 860), (450, 860)]), 60, 8, 3, 1.3, FINE, 0.7)
    E.append(clipped(H, sh, 1211))
    E.append(outline(H, LW, 1215, parts=4))
    ear = [(330, 560), (380, 552), (394, 610), (384, 660), (350, 676), (322, 640), (318, 596)]
    E.append(shape(ear, SKD, 1220, LW, parts=2))
    E.append(stroke([(370, 574), (352, 590), (350, 626), (366, 650)], 5, 1221, FINE))
    # broken boxer's nose
    nose = [(640, 520), (690, 560), (722, 620), (700, 660), (652, 664), (630, 620)]
    E.append(fill(nose, SK, 1230))
    E.append(clipped(nose, fill([(620, 630), (740, 630), (740, 680), (620, 680)], SKD, 1231), 1230))
    E.append(outline(nose, LW, 1232, parts=2))
    E.append(fill(ellipse_pts(690, 652, 12, 6, 8, -0.2, 1233), INK, 1233))
    E.append(stroke([(660, 560), (676, 574)], 4, 1234, FINE))
    # tiny eyes deep under a heavy brow ridge
    E.append(eye(590, 532, 20, 12, expr, 1240, near=True))
    E.append(eye(706, 528, 13, 9, expr, 1250, near=False))
    E.append(brow(540, 494, 630, 494, expr, 22, 1260))
    E.append(brow(680, 492, 730, 496, expr, 16, 1261))
    # mouth then the walrus moustache above it
    E.append(fill(ellipse_pts(640, 744 + ch * .3, 80, 24 + ch * .3, 12, seed=1270), SKD, 1270))
    E.append(mouth(640, 738, 0.9, "neutral" if expr in ("neutral", "blink") else expr, ch, 1271, tilt=-0.03))
    mo = [(520, 712), (560, 680), (640, 664), (720, 670), (780, 700), (790, 740), (760, 722), (720, 712), (640, 712), (560, 726), (520, 744)]
    E.append(fill(mo, CR, 1280, jit=0.8))
    E.append(clipped(mo, fill([(500, 650), (600, 650), (600, 760), (500, 760)], CRD, 1281), 1280))
    E.append(outline(mo, 5, 1282, FINE, parts=3))
    for i in range(9):
        E.append(tick(528 + i * 28, 722 - (i > 6) * 6 + (i < 2) * 10, 1.5, 16, 4, 1283 + i, CRD))
    # kepi cap sitting tiny on top, tilted forward
    cap = [(380, 420), (400, 290), (600, 270), (700, 300), (690, 420)]
    E.append(shape(cap, PERD, 1300, LW))
    E.append(clipped(cap, fill([(660, 260), (720, 260), (720, 430), (650, 430)], PER, 1301, 0.8), 1300))
    E.append(shape([(384, 390), (692, 386), (694, 424), (382, 430)], INK, 1302, 6, parts=2))
    E.append(shape([(600, 410), (780, 420), (760, 452), (620, 444)], INK, 1303, LW * 0.8, parts=2))
    st = [(540, 316), (552, 342), (580, 344), (558, 360), (566, 388), (540, 372), (514, 388), (522, 360), (500, 344), (528, 342)]
    E.append(shape(st, GO, 1304, 5, parts=2)); E.append(sparkle(556, 330, 12, 1305))
    return "".join(E)


def po_body(gold=False):
    """A wall of a man. Canvas 1200x2000, feet (600,1960), neck (600,520), shoulder (820,640)."""
    E = []
    far = [(440, 1450), (590, 1450), (580, 1890), (450, 1890)]
    near = [(600, 1440), (760, 1440), (760, 1890), (612, 1892)]
    E.append(shape(far, INK, 1400, LW)); E.append(shape(near, PERD, 1401, LW))
    E.append(shape([(430, 1872), (586, 1872), (612, 1920), (604, 1954), (414, 1954)], INK, 1403, LW))
    E.append(shape([(604, 1870), (762, 1866), (836, 1910), (832, 1956), (598, 1956)], INK, 1404, LW))
    fa = [(300, 640), (420, 660), (400, 1150), (380, 1260), (290, 1260), (280, 1100)]
    E.append(shape(fa, "#2b3370", 1410, LW))
    E.append(hand_hang(334, 1310, 1.2, 1411))
    coat = [(360, 560), (600, 510), (840, 560), (930, 700), (940, 1000), (920, 1300), (900, 1620), (300, 1620), (280, 1300), (270, 1000), (290, 700)]
    E.append(fill(coat, PERD, 1420))
    E.append(clipped(coat, fill([(240, 500), (480, 500), (460, 1650), (240, 1650)], "#2b3370", 1421)
                     + fill([(880, 600), (940, 600), (930, 1500), (890, 1500)], PER, 1422, 0.6)
                     + scatter_ticks(1423, region_sampler(coat), 160, 10, 3, 0.9, FINE, 0.5), 1420))
    E.append(outline(coat, LW, 1424, parts=5))
    E.append(stroke([(610, 540), (612, 1600)], 6, 1425))
    for i in range(7):
        E.append(shape(ellipse_pts(640, 640 + i * 120, 14, 13, 8, seed=1430 + i), GO, 1430 + i, 4, parts=1))
    # star badge with sparkle, belt + baton
    st = [(760, 760), (776, 798), (816, 800), (784, 824), (796, 864), (760, 840), (724, 864), (736, 824), (704, 800), (744, 798)]
    E.append(shape(st, GO, 1440, 6, parts=2)); E.append(sparkle(790, 770, 20, 1441))
    belt = [(280, 1250), (930, 1240), (930, 1310), (280, 1320)]
    E.append(shape(belt, INK, 1450, LW * 0.8))
    E.append(shape([(580, 1244), (660, 1242), (662, 1316), (578, 1318)], GO, 1451, 5, parts=1))
    bat = [(320, 1300), (350, 1296), (330, 1600), (300, 1600)]
    E.append(shape(bat, GRD, 1452, 6, parts=2))
    if gold:   # chief-style gold collar trim
        E.append(stroke([(420, 560), (600, 530), (780, 560)], 16, 1453, GO))
    E.append(shape([(460, 540), (600, 510), (740, 540), (720, 590), (600, 576), (480, 590)], PERD, 1454, 6, parts=2))
    return "".join(E)


def po_arm(kind="hang"):
    """Near arm canvas 1200x2000, shoulder (820,640)."""
    E = []
    s0 = (820, 640)
    if kind == "hang":
        _sleeve(E, s0, (900, 960), (890, 1220), PERD, "#2b3370", GO, 1500)
        E.append(hand_hang(890, 1290, 1.2, 1510))
    elif kind == "grab":      # arm straight out: big fist grabbing
        _sleeve(E, s0, (1000, 820), (1150, 830), PERD, "#2b3370", GO, 1520)
        E.append(hand_grip(1170, 830, 1.2, True, 1530))
    elif kind == "salute":
        _sleeve(E, s0, (1060, 300), (960, 60), PERD, "#2b3370", GO, 1540)
        E.append(hand_open(930, 0, 1.25, 1550, ang=-2.0))
        return '<g transform="translate(0,400)">' + "".join(E) + '</g>'
    return "".join(E)


# ================================================================= EXTRAS
def _xface(hx, hy, hh, seed, mood="o", f=1):
    E = []
    if mood == "laugh":
        for k, x in enumerate([0.18, 0.5]):
            E.append(stroke([(hx + f * (hh * x - 14), hy - hh * 0.1), (hx + f * hh * x, hy - hh * 0.24), (hx + f * (hh * x + 14), hy - hh * 0.1)], 6, seed + k))
    elif mood == "down":
        for k, x in enumerate([0.18, 0.5]):
            E.append(stroke([(hx + f * (hh * x - 14), hy - hh * 0.12), (hx + f * hh * x, hy - hh * 0.04), (hx + f * (hh * x + 14), hy - hh * 0.12)], 5, seed + k))
    else:
        E.append(dot(hx + f * hh * 0.18, hy - hh * 0.12, 7, INK, seed)); E.append(dot(hx + f * hh * 0.5, hy - hh * 0.14, 5, INK, seed + 1))
    for k, x in enumerate([0.18, 0.5]):
        lift = -12 if mood == "laugh" else (10 if mood == "down" else 0)
        E.append(stroke([(hx + f * (hh * x - 14), hy - hh * 0.32 + lift), (hx + f * (hh * x + 14), hy - hh * 0.36 + lift * (mood != "down"))], 5, seed + 2 + k))
    E.append(shape([(hx + f * hh * 0.4, hy - hh * 0.1), (hx + f * hh * 0.82, hy + hh * 0.2), (hx + f * hh * 0.45, hy + hh * 0.26)], SK, seed + 6, 5, parts=1))
    if mood == "laugh":
        m = [(hx + f * hh * 0.08, hy + hh * 0.36), (hx + f * hh * 0.72, hy + hh * 0.32), (hx + f * hh * 0.5, hy + hh * 0.75), (hx + f * hh * 0.2, hy + hh * 0.7)]
        E.append(shape(m, MOUTH, seed + 7, 4, parts=1))
        E.append(stroke([(hx + f * hh * 0.12, hy + hh * 0.39), (hx + f * hh * 0.68, hy + hh * 0.35)], 8, seed + 8, CR))
        E.append(fill([(hx + f * hh * 0.28, hy + hh * 0.62), (hx + f * hh * 0.48, hy + hh * 0.6), (hx + f * hh * 0.42, hy + hh * 0.72)], SK, seed + 9))
    elif mood == "down":
        E.append(stroke([(hx + f * hh * 0.2, hy + hh * 0.5), (hx + f * hh * 0.4, hy + hh * 0.44), (hx + f * hh * 0.6, hy + hh * 0.5)], 5, seed + 7))
    elif mood == "o":
        E.append(shape(ellipse_pts(hx + f * hh * 0.4, hy + hh * 0.48, 16, 22, 10, seed=seed + 7), MOUTH, seed + 7, 4, parts=1))
    else:
        m = [(hx + f * hh * 0.15, hy + hh * 0.4), (hx + f * hh * 0.65, hy + hh * 0.36), (hx + f * hh * 0.4, hy + hh * 0.62)]
        E.append(shape(m, MOUTH, seed + 7, 4, parts=1)); E.append(stroke([(hx + f * hh * 0.2, hy + hh * 0.42), (hx + f * hh * 0.6, hy + hh * 0.39)], 6, seed + 8, CR))
    return "".join(E)


TOWN = [  # (name, body half-width, shoulder y, head h, coat, coat shade, hat)
    ("miner", 150, 560, 150, GR, GRD, "slouch"),
    ("lady", 130, 600, 135, GO, GOD, "bonnet"),
    ("clerk", 95, 500, 140, CR, CRD, "bowler"),
    ("newsboy", 105, 700, 135, PER, PERD, "cap"),
    ("shop", 165, 560, 150, CR, CRD, "bald"),
    ("chief", 115, 520, 140, PERD, "#2b3370", "kepi"),
]


def townsman(v, pose=0, f=1):
    """Canvas 600x1300, feet (300,1280). pose: 0 stand, 1 bow/hat off (mourning), 2 laugh, 3 hand out (offer/take)."""
    name, bw, top, hh, c, cd, hat = TOWN[v]
    sd = 2000 + v * 100 + pose * 37
    E = []
    tilt = {1: 0.28, 2: -0.18}.get(pose, 0.0)
    hipx, hipy = 300, 1060
    R = lambda x, y: (hipx + (x - hipx) * math.cos(tilt) - (y - hipy) * math.sin(tilt), hipy + (x - hipx) * math.sin(tilt) + (y - hipy) * math.cos(tilt))
    legc = INK if v in (2, 5) else PERD
    if name == "lady":
        sk = [(300 - 60, 900), (300 + 60, 900), (300 + 200, 1270), (300 - 200, 1270)]
        E.append(shape(sk, c, sd, 7)); E.append(clipped(sk, fill([(60, 880), (290, 880), (260, 1290), (60, 1290)], cd, sd + 1)
                                                         + "".join(stroke([(300 - 180 + i * 60, 1150), (300 - 150 + i * 60, 1270)], 3, sd + 2 + i, FINE) for i in range(6)), sd))
    else:
        E.append(limb((300 - 40, 1040), (300 - 46, 1250), 50, 42, legc, sd))
        E.append(limb((300 + 40, 1040), (300 + 50, 1250), 50, 42, legc, sd + 3))
        E.append(shape([(300 - 90, 1236), (300 - 20, 1232), (300 - 4, 1280), (300 - 96, 1282)], INK, sd + 6, 6, parts=1))
        E.append(shape([(300 + 20, 1236), (300 + 96, 1232), (300 + 116, 1280), (300 + 16, 1282)], INK, sd + 7, 6, parts=1))
    # far arm
    if pose == 2:
        fe = R(300 - bw * 0.2, top + 360)
    else:
        fe = R(300 - bw - 30, top + 420)
    E.append(limb(R(300 - bw * 0.7, top + 40), fe, 48, 40, cd, sd + 8))
    E.append(fill(ellipse_pts(fe[0], fe[1], 24, 24, 8, seed=sd + 9), SKD, sd + 9)); E.append(outline(ellipse_pts(fe[0], fe[1], 24, 24, 8, seed=sd + 9), 5, sd + 10, parts=2))
    body = [R(300 - bw * 0.8, top), R(300 + bw * 0.8, top), R(300 + bw * 1.05, top + 260), R(300 + bw * 1.0, 1070), R(300 - bw * 1.0, 1070), R(300 - bw * 1.05, top + 260)]
    if name == "lady":
        body = [R(300 - bw * 0.7, top), R(300 + bw * 0.7, top), R(300 + bw * 0.6, 920), R(300 - bw * 0.6, 920)]
    E.append(fill(body, c, sd + 11))
    E.append(clipped(body, fill([R(300 - bw * 1.2, top - 40), R(300 - bw * 0.3, top - 40), R(300 - bw * 0.3, 1100), R(300 - bw * 1.2, 1100)], cd, sd + 12)
                     + scatter_ticks(sd + 13, region_sampler(body), 24, 10, 3, 1.2, FINE, 0.45), sd + 11))
    E.append(outline(body, 7, sd + 14, parts=3))
    if name == "miner":     # suspenders + patch
        E.append(stroke([R(300 - 50, top + 10), R(300 - 40, 1060)], 10, sd + 15, "#a8322a"))
        E.append(stroke([R(300 + 50, top + 10), R(300 + 44, 1060)], 10, sd + 16, "#a8322a"))
    if name == "shop":      # apron + sleeve garters
        ap = [R(300 - bw * 0.7, top + 140), R(300 + bw * 0.9, top + 140), R(300 + bw, 1240), R(300 - bw * 0.7, 1240)]
        E.append(shape(ap, CR, sd + 15, 6, parts=2)); E.append(clipped(ap, fill([R(100, top), R(260, top), R(260, 1260), R(100, 1260)], CRD, sd + 17), sd + 15))
    if name == "chief":
        for i in range(5):
            E.append(dot(*R(320, top + 60 + i * 90), 9, GO, sd + 15 + i))
        E.append(stroke([R(300 - bw * 0.8, top + 6), R(300 + bw * 0.8, top + 6)], 14, sd + 21, GO))
    if name == "newsboy":
        bag = [R(300 + 40, 860), R(300 + 170, 850), R(300 + 180, 1000), R(300 + 40, 1010)]
        E.append(shape(bag, CRD, sd + 15, 6, parts=2))
        for i in range(3): E.append(tick(*R(300 + 70 + i * 30, 900), 1.57, 50, 3, sd + 16 + i, FINE))
    # head
    hcx, hcy = R(300 + (14 if pose == 1 else 0), top - hh * 0.85)
    hcy += 30 if pose == 1 else 0
    head = ellipse_pts(hcx, hcy, hh * 0.72, hh, 14, seed=sd + 20, lump=0.07)
    E.append(fill(head, SK, sd + 20))
    E.append(clipped(head, fill([(hcx - hh, hcy - hh), (hcx - hh * 0.3, hcy - hh), (hcx - hh * 0.2, hcy + hh), (hcx - hh, hcy + hh)], SKD, sd + 21), sd + 20))
    E.append(outline(head, 7, sd + 22, parts=3))
    mood = {0: "o" if v in (3, 2) else "grin", 1: "down", 2: "laugh", 3: "grin"}[pose]
    E.append(_xface(hcx, hcy, hh, sd + 23, mood))
    if name == "miner":     # bushy ginger-ish beard
        bd = [(hcx - hh * 0.5, hcy + hh * 0.2), (hcx + hh * 0.75, hcy + hh * 0.3), (hcx + hh * 0.6, hcy + hh * 1.1), (hcx + hh * 0.1, hcy + hh * 1.3), (hcx - hh * 0.4, hcy + hh * 0.9)]
        E.append(fill(bd, GOD, sd + 40))
        for i in range(6): E.append(tick(hcx - hh * 0.3 + i * 22, hcy + hh * (1.0 + 0.04 * i), 1.3, 18, 3, sd + 41 + i, INK))
        E.append(_xface(hcx, hcy, hh, sd + 23, mood).split("<path")[0])
        mm = {"laugh": [(hcx + hh * 0.1, hcy + hh * 0.38), (hcx + hh * 0.7, hcy + hh * 0.34), (hcx + hh * 0.45, hcy + hh * 0.78)]}.get(mood)
        if mm: E.append(shape(mm, MOUTH, sd + 50, 4, parts=1))
    if name == "shop":      # mutton chops
        for sx in (-1, 1):
            mc = [(hcx + sx * hh * 0.55, hcy - hh * 0.2), (hcx + sx * hh * 0.75, hcy + hh * 0.1), (hcx + sx * hh * 0.6, hcy + hh * 0.6), (hcx + sx * hh * 0.4, hcy + hh * 0.3)]
            E.append(fill(mc, INK, sd + 60 + sx))
    if name == "chief":     # white side whiskers
        for sx in (-1, 1):
            mc = [(hcx + sx * hh * 0.55, hcy - hh * 0.2), (hcx + sx * hh * 0.85, hcy + hh * 0.2), (hcx + sx * hh * 0.6, hcy + hh * 0.7), (hcx + sx * hh * 0.42, hcy + hh * 0.3)]
            E.append(shape(mc, CR, sd + 60 + sx, 4, FINE, 2))
    # hats (pose 1 = hat held to chest, head bowed)
    hat_pts = None
    if hat == "slouch":
        hat_pts = [(hcx - hh * 0.9, hcy - hh * 0.55), (hcx - hh * 0.55, hcy - hh * 1.25), (hcx + hh * 0.55, hcy - hh * 1.3), (hcx + hh * 1.0, hcy - hh * 0.6)]
        hc = GRD
    elif hat == "bowler":
        hat_pts = [(hcx - hh * 0.75, hcy - hh * 0.6), (hcx - hh * 0.55, hcy - hh * 1.3), (hcx + hh * 0.55, hcy - hh * 1.3), (hcx + hh * 0.8, hcy - hh * 0.6)]
        hc = INK
    elif hat == "cap":
        hat_pts = [(hcx - hh * 0.75, hcy - hh * 0.5), (hcx - hh * 0.4, hcy - hh * 1.15), (hcx + hh * 0.5, hcy - hh * 1.1), (hcx + hh * 1.15, hcy - hh * 0.75), (hcx + hh * 0.8, hcy - hh * 0.5)]
        hc = GRD
    elif hat == "kepi":
        hat_pts = [(hcx - hh * 0.7, hcy - hh * 0.55), (hcx - hh * 0.6, hcy - hh * 1.3), (hcx + hh * 0.55, hcy - hh * 1.2), (hcx + hh * 0.7, hcy - hh * 0.55)]
        hc = PERD
    elif hat == "bonnet":
        bn = [(hcx - hh * 0.9, hcy + hh * 0.3), (hcx - hh * 0.95, hcy - hh * 0.8), (hcx, hcy - hh * 1.2), (hcx + hh * 0.85, hcy - hh * 0.9), (hcx + hh * 0.5, hcy - hh * 0.5), (hcx - hh * 0.4, hcy - hh * 0.4), (hcx - hh * 0.5, hcy + hh * 0.4)]
        E.append(shape(bn, CR, sd + 70, 6)); E.append(stroke([(hcx - hh * 0.5, hcy + hh * 0.4), (hcx + hh * 0.1, hcy + hh * 1.0)], 8, sd + 71, "#a8322a"))
    elif hat == "bald":
        E.append(stroke([(hcx - hh * 0.3, hcy - hh * 0.8), (hcx + hh * 0.2, hcy - hh * 0.9)], 6, sd + 72, SKL))
    if hat_pts:
        if pose == 1 and hat != "kepi":
            hx0, hy0 = R(300 + bw * 0.4, top + 250)
            hp2 = [(hx0 + (x - hcx) * 0.9, hy0 + (y - hcy + hh) * 0.9) for x, y in hat_pts]
            E.append(shape(hp2, hc, sd + 80, 6))
            E.append(stroke([(hx0 - hh * 0.9, hy0 + hh * 0.35), (hx0 + hh * 0.95, hy0 + hh * 0.35)], 14, sd + 81))
            E.append(stroke([(hcx - hh * 0.5, hcy - hh * 0.85), (hcx + hh * 0.3, hcy - hh * 0.95)], 8, sd + 82, INK if v != 1 else GOD))
        else:
            E.append(shape(hat_pts, hc, sd + 80, 6))
            if hat == "kepi":
                E.append(stroke([(hcx - hh * 0.05, hcy - hh * 0.55), (hcx + hh * 0.95, hcy - hh * 0.45)], 14, sd + 81))
                E.append(dot(hcx + hh * 0.1, hcy - hh * 0.95, 12, GO, sd + 83))
            elif hat != "cap":
                E.append(stroke([(hcx - hh * 1.05, hcy - hh * 0.58), (hcx + hh * 1.1, hcy - hh * 0.6)], 14, sd + 81))
    # near arm
    if pose == 2:
        ne = R(300 + bw * 0.1, top + 380)
    elif pose == 3:
        ne = R(min(300 + bw + 150, 470), top + 140)
    elif pose == 1:
        ne = R(300 + bw * 0.5, top + 280)
    else:
        ne = R(300 + bw + 30, top + 420)
    E.append(limb(R(300 + bw * 0.7, top + 40), ne, 54, 44, c, sd + 90, shade=cd))
    E.append(fill(ellipse_pts(ne[0], ne[1], 28, 26, 8, seed=sd + 91), SK, sd + 91)); E.append(outline(ellipse_pts(ne[0], ne[1], 28, 26, 8, seed=sd + 91), 5, sd + 92, parts=2))
    if pose == 3 and name == "shop":
        E.append(paper_note(ne[0] + 40, ne[1] - 70, 0.8, sd + 93, -0.2))
    if pose == 3 and name == "chief":
        for i in range(3):
            E.append(outline(ellipse_pts(ne[0] + 20 + i * 14, ne[1] + 40 + i * 10, 16, 16, 10, seed=sd + 95 + i), 5, sd + 95 + i, GO))
            E.append(stroke([(ne[0] + 30 + i * 14, ne[1] + 56 + i * 10), (ne[0] + 40 + i * 14, ne[1] + 110 + i * 10)], 7, sd + 98 + i, GO))
    return svg(600, 1300, "".join(E))


# ================================================================= PROPS
def sack(seed, mark=True):
    """Rice sack: cream burlap, tied neck, dash texture, stencilled 'RICE' + star."""
    E = []
    s = [(60, 120), (120, 80), (200, 76), (270, 120), (300, 300), (270, 380), (40, 380), (20, 290)]
    E.append(shape(s, CR, seed, LW))
    E.append(clipped(s, fill([(0, 100), (110, 100), (90, 400), (0, 400)], CRD, seed + 1)
                     + scatter_ticks(seed + 2, region_sampler(s), 60, 10, 3, 0.05, FINE, 0.45)
                     + scatter_ticks(seed + 3, region_sampler(s), 40, 10, 3, 1.57, FINE, 0.3), seed))
    E.append(shape([(110, 84), (200, 80), (210, 30), (180, 10), (130, 14), (100, 40)], CR, seed + 4, 6, parts=2))
    E.append(stroke([(100, 82), (210, 78)], 9, seed + 5, GOD))
    if mark:
        E.append(f'<text x="165" y="270" font-family="Bitter" font-weight="900" font-size="56" fill="{GR}" text-anchor="middle" fill-opacity="0.85">RICE</text>')
        E.append(stroke([(100, 300), (230, 300)], 5, seed + 6, GR, op=0.8))
    return svg(320, 400, "".join(E))


def grains(seed):
    E = []
    rng = random.Random(seed)
    for i in range(40):
        x, y = rng.uniform(20, 280), rng.uniform(20, 180)
        a = rng.uniform(0, 3.14)
        E.append(fill(ellipse_pts(x, y, 7, 3.5, 8, rot=a, seed=seed + i), CR, seed + i, jit=0.2))
        E.append(tick(x, y + 2, a, 10, 2, seed + 100 + i, FINE, 0.8))
    return svg(300, 200, "".join(E))


def ship(seed, full=True):
    """Side-view clipper (sails set), canvas 900x900, waterline at y=760. Sacks piled on deck when full."""
    E = []
    for k, (mx, mh) in enumerate([(280, 140), (480, 80), (660, 180)]):
        E.append(stroke([(mx, 760), (mx, mh)], 12, seed + k, INK))
        for j in range(3):
            y0 = mh + 40 + j * 150
            sw = 150 - j * 10
            sail = [(mx - sw, y0), (mx + sw, y0 + 6), (mx + sw - 10, y0 + 120), (mx, y0 + 140), (mx - sw + 14, y0 + 118)]
            E.append(shape(sail, CR, seed + 10 + k * 5 + j, 6, parts=2))
            E.append(clipped(sail, fill([(mx - sw - 10, y0 - 10), (mx - sw * 0.2, y0 - 10), (mx - sw * 0.3, y0 + 150), (mx - sw - 10, y0 + 150)], CRD, seed + 30 + k * 5 + j), seed + 10 + k * 5 + j))
        fl = [(mx, mh), (mx + 60, mh + 12), (mx, mh + 26)]
        E.append(shape(fl, "#a8322a", seed + 50 + k, 4, parts=1))
    E.append(stroke([(100, 700), (280, 160), (480, 100), (660, 200), (850, 640)], 3, seed + 55, FINE))
    hull = [(60, 650), (860, 640), (800, 790), (140, 800)]
    E.append(shape(hull, INK, seed + 60, LW))
    E.append(stroke([(80, 680), (850, 672)], 10, seed + 61, GO))
    E.append(fill([(500, 650), (860, 640), (820, 760), (520, 780)], GRD, seed + 62, 0.6))
    for i in range(7):
        E.append(dot(160 + i * 95, 720, 10, CR, seed + 63 + i))
    if full:
        for i in range(8):
            x = 150 + i * 80 + (i % 2) * 12; y = 620 - (i % 3) * 26
            sk = [(x - 40, y + 30), (x - 30, y - 24), (x + 30, y - 26), (x + 42, y + 30)]
            E.append(shape(sk, CR, seed + 80 + i, 5, parts=2))
            E.append(stroke([(x - 14, y - 10), (x + 14, y - 12)], 3, seed + 90 + i, GR))
    return svg(900, 900, "".join(E))


def price_board(up=True):
    """Merchant's chalk board: RICE price with a gold chalk arrow (up or crashing down)."""
    E = []
    SHARP[0] = True
    fr = [(20, 20), (680, 20), (680, 560), (20, 560)]
    E.append(shape(fr, GOD, 3000, LW))
    bd = [(56, 56), (644, 56), (644, 524), (56, 524)]
    E.append(shape(bd, GRD, 3001, 6))
    SHARP[0] = False
    E.append(clipped(bd, scatter_ticks(3002, (60, 60, 640, 520), 40, 30, 3, 0.3, CR, 0.18), 3001))
    E.append(f'<text x="350" y="150" font-family="Bitter" font-weight="900" font-size="84" fill="{CR}" text-anchor="middle">RICE</text>')
    E.append(stroke([(120, 180), (580, 176)], 5, 3003, CR, op=0.8))
    if up:
        E.append(f'<text x="210" y="300" font-family="Bitter" font-weight="900" font-size="62" fill="{CR}" text-anchor="middle" fill-opacity="0.9">36¢</text>')
        E.append(stroke([(130, 480), (260, 420), (360, 440), (460, 320), (560, 230)], 20, 3004, GO))
        E.append(fill([(520, 210), (600, 200), (580, 280)], GO, 3005))
    else:
        E.append(f'<text x="210" y="300" font-family="Bitter" font-weight="900" font-size="62" fill="{CR}" text-anchor="middle" fill-opacity="0.9">3¢</text>')
        E.append(stroke([(130, 230), (260, 260), (330, 230), (440, 380), (540, 470)], 20, 3004, "#d9452e"))
        E.append(fill([(500, 490), (590, 500), (560, 420)], "#d9452e", 3005))
    return svg(700, 580, "".join(E))


def rays():
    E = []
    for i in range(16):
        a0 = i * TAU / 16; a1 = a0 + TAU / 40
        E.append(fill([(500, 500), (500 + 520 * math.cos(a0), 500 + 520 * math.sin(a0)), (500 + 520 * math.cos(a1), 500 + 520 * math.sin(a1))], GO, 3100 + i, 0.55, jit=0.5))
    return svg(1000, 1000, "".join(E))


def sabre_insert():
    """Close insert: a big fist closes on a sabre hilt, blade up with a glint. Canvas 600x1200, grip at (300,900)."""
    E = []
    bl = [(280, 860), (320, 860), (360, 120), (330, 60), (300, 120)]
    E.append(shape(bl, CR, 3200, LW))
    E.append(clipped(bl, fill([(300, 60), (340, 60), (330, 870), (300, 870)], CRD, 3201), 3200))
    E.append(stroke([(310, 840), (330, 140)], 3, 3202, FINE))
    gd = [(170, 860), (430, 846), (440, 890), (180, 906)]
    E.append(shape(gd, GO, 3203, LW))
    E.append(stroke([(430, 870), (460, 940), (440, 1060), (360, 1100)], 14, 3204, GO))
    E.append(shape([(270, 900), (330, 900), (336, 1080), (264, 1080)], INK, 3205, 6, parts=2))
    E.append(shape(ellipse_pts(300, 1100, 30, 24, 10, seed=3206), GO, 3206, 5, parts=1))
    E.append(hand_fist(300, 980, 1.5, 3207, ring=True))
    E.append(limb((300, 1060), (310, 1240), 150, 160, PER, 3210, shade=PERD))
    E.append(shape([(220, 1060), (390, 1060), (396, 1110), (214, 1110)], GO, 3213, 6, parts=2))
    E.append(sparkle(336, 150, 46, 3214))
    return svg(600, 1200, "".join(E))


def ledger(state=0):
    """1870 census ledger, open book. state 1 adds the hand-written word 'Emperor' (revealed in story)."""
    E = []
    SHARP[0] = True
    cov = [(20, 40), (980, 40), (980, 660), (20, 660)]
    E.append(shape(cov, GRD, 3300, LW))
    pg = [(50, 60), (490, 74), (500, 640), (50, 630)]; pg2 = [(510, 74), (950, 60), (950, 630), (500, 640)]
    E.append(shape(pg, CR, 3301, 6)); E.append(shape(pg2, CR, 3302, 6))
    SHARP[0] = False
    E.append(clipped(pg, fill([(400, 60), (500, 60), (500, 650), (420, 650)], CRD, 3303), 3301))
    E.append(f'<text x="270" y="124" font-family="Cardo" font-weight="700" font-size="32" fill="{INK}" text-anchor="middle">CENSUS · 1870</text>')
    E.append(f'<text x="730" y="124" font-family="Cardo" font-weight="700" font-size="28" fill="{INK}" text-anchor="middle">Name       Occupation</text>')
    for r in range(13):
        y = 150 + r * 36
        E.append(stroke([(70, y), (480, y + 2)], 2.5, 3310 + r, FINE, op=0.6))
        E.append(stroke([(520, y + 2), (930, y)], 2.5, 3330 + r, FINE, op=0.6))
        if r not in (8,) and r > 0:
            for c in range(3):
                E.append(tick(110 + c * 120, y - 12, 0.03, 70, 3, 3350 + r * 5 + c, INK, 0.75))
            E.append(tick(600, y - 12, 0.03, 120, 3, 3420 + r, INK, 0.75))
            E.append(tick(810, y - 12, 0.03, 110, 3, 3440 + r, INK, 0.75))
    E.append(stroke([(700, 140), (704, 620)], 3, 3460, FINE))
    y8 = 150 + 8 * 36
    E.append(f'<text x="530" y="{y8 - 8}" font-family="Crimson Text" font-style="italic" font-size="34" fill="{INK}">Norton, Joshua</text>')
    if state:
        E.append(f'<text x="716" y="{y8 - 6}" font-family="Crimson Text" font-style="italic" font-weight="700" font-size="44" fill="#a8322a">Emperor</text>')
    return svg(1000, 700, "".join(E))


def quill():
    E = []
    fe = [(20, 20), (80, 40), (180, 200), (260, 330), (250, 340), (150, 220), (40, 80)]
    E.append(shape(fe, CR, 3500, 6))
    E.append(stroke([(30, 30), (150, 200), (258, 336)], 4, 3501, FINE))
    for i in range(8):
        E.append(tick(60 + i * 18, 70 + i * 24, 2.2, 30, 3, 3502 + i, CRD))
    E.append(stroke([(250, 330), (290, 390)], 6, 3510))
    return svg(320, 420, "".join(E))


def cell_door():
    E = []
    SHARP[0] = True
    E.append(shape([(20, 20), (480, 20), (480, 60), (20, 60)], INK, 3600, 6))
    E.append(shape([(20, 1140), (480, 1140), (480, 1180), (20, 1180)], INK, 3601, 6))
    SHARP[0] = False
    for i in range(6):
        x = 50 + i * 80
        E.append(shape([(x - 14, 40), (x + 14, 40), (x + 14, 1160), (x - 14, 1160)], "#262a52", 3602 + i, 6, parts=2))
        E.append(stroke([(x + 6, 60), (x + 6, 1140)], 4, 3610 + i, PER, op=0.6))
    E.append(shape([(20, 560), (480, 560), (480, 600), (20, 600)], INK, 3620, 6))
    E.append(shape([(380, 520), (460, 520), (460, 650), (380, 650)], GOD, 3621, 6, parts=1))
    E.append(dot(420, 580, 10, INK, 3622))
    return svg(500, 1200, "".join(E))


def bridge_sketch():
    """Ink-dash 'dream' bridge drawn over the bay. Canvas 1600x500."""
    E = []
    for k, x in enumerate([420, 1180]):
        E.append(stroke([(x, 420), (x, 80)], 6, 3700 + k, INK, op=0.85))
        E.append(stroke([(x + 30, 420), (x + 30, 80)], 6, 3702 + k, INK, op=0.85))
    pts = [(0, 260), (210, 180), (420, 80), (800, 300), (1180, 80), (1390, 180), (1600, 260)]
    C = kit.catmull(pts)
    for i in range(0, len(C) - 6, 9):
        E.append(stroke([tuple(C[i]), tuple(C[i + 5])], 5, 3710 + i, INK, op=0.9))
    for i in range(0, 1600, 40):
        E.append(stroke([(i, 380), (i + 24, 380)], 6, 3800 + i, INK, op=0.9))
    for i in range(30):
        x = 40 + i * 52
        cy = float(kit.catmull(pts)[min(len(C) - 1, int(i * len(C) / 31))][1])
        E.append(stroke([(x, cy + 8), (x, 372)], 2.5, 3900 + i, FINE, op=0.7))
    return svg(1600, 500, "".join(E))


def bay_bridge():
    """The real suspension bridge (1936): steel towers, cables, deck. Canvas 1600x700, deck at y=470."""
    E = []
    for k, x in enumerate([420, 1180]):
        tw = [(x - 30, 600), (x - 22, 80), (x + 22, 80), (x + 30, 600)]
        E.append(shape(tw, PERD, 4000 + k, LW))
        E.append(clipped(tw, fill([(x, 60), (x + 40, 60), (x + 40, 620), (x, 620)], PER, 4002 + k, 0.8), 4000 + k))
        for j in range(4):
            E.append(stroke([(x - 24, 150 + j * 110), (x + 24, 210 + j * 110)], 5, 4004 + k * 10 + j))
            E.append(stroke([(x + 24, 150 + j * 110), (x - 24, 210 + j * 110)], 5, 4024 + k * 10 + j))
    pts = [(0, 330), (210, 220), (420, 86), (800, 400), (1180, 86), (1390, 220), (1600, 330)]
    E.append(stroke(pts, 9, 4050))
    C = kit.catmull(pts)
    for i in range(36):
        x = 30 + i * 44
        j = min(len(C) - 1, int(i * len(C) / 37))
        E.append(stroke([(x, float(C[j][1]) + 6), (x, 462)], 3, 4060 + i, FINE))
    deck = [(-10, 460), (1610, 460), (1610, 500), (-10, 500)]
    E.append(shape(deck, PERD, 4100, LW))
    E.append(stroke([(0, 472), (1600, 472)], 4, 4101, CR, op=0.7))
    for i in range(0, 1600, 60):
        E.append(stroke([(i, 498), (i + 30, 540)], 5, 4110 + i, INK))
    for k, x in enumerate([420, 1180]):
        E.append(shape([(x - 50, 560), (x + 50, 560), (x + 56, 700), (x - 56, 700)], CRD, 4200 + k, 6, parts=2))
    return svg(1600, 700, "".join(E))


def coffin():
    """Dark coffin with gold handles and the plumed hat resting on it. Canvas 1000x600."""
    E = []
    cf = [(60, 380), (200, 300), (840, 300), (960, 380), (900, 520), (120, 520)]
    E.append(shape(cf, GRD, 4300, LW))
    E.append(clipped(cf, fill([(40, 280), (980, 280), (980, 360), (40, 360)], GR, 4301, 0.8)
                     + scatter_ticks(4302, region_sampler(cf), 40, 16, 3, 0.05, INK, 0.5), 4300))
    for i in range(3):
        E.append(outline(ellipse_pts(260 + i * 240, 460, 30, 16, 10, seed=4310 + i), 6, 4310 + i, GO))
    E.append(stroke([(80, 390), (940, 390)], 6, 4320, GO))
    E.append(plume_hat(520, 300, 0.75, 4330))
    return svg(1000, 600, "".join(E))


def hat_alone():
    return svg(700, 600, plume_hat(380, 470, 1.0, 4400))


def hand_coins():
    """Insert: an open hand on the cobbles, a few coins + a note rolling out. Canvas 900x600."""
    E = []
    E.append(limb((-40, 260), (380, 300), 170, 140, PER, 4500, shade=PERD))
    E.append(shape([(330, 230), (390, 226), (396, 380), (334, 382)], GO, 4503, 6, parts=2))
    E.append(hand_open(470, 300, 1.7, 4504, ang=0.15, lit=True))
    E.append(paper_note(690, 470, 0.9, 4510, 0.3))
    for i, (x, y) in enumerate([(640, 330), (760, 380), (820, 280)]):
        E.append(coin(x, y, 30, 4520 + i * 7))
    return svg(900, 600, "".join(E))


def bird(wing):
    a = -0.55 if wing else 0.45
    E = [stroke([(0, 0), (-26, 22 * a - 6), (-50, 14 * a + 2)], 7, 500),
         stroke([(0, 0), (26, 22 * a - 6), (50, 14 * a + 2)], 7, 501),
         dot(0, 2, 5, INK, 502)]
    return svg(120, 80, f'<g transform="translate(60,40)">{"".join(E)}</g>')


def puff(seed):
    pts = ellipse_pts(110, 90, 90, 62, 14, seed=seed, lump=0.2)
    return svg(220, 180, shape(pts, CR, seed, 6, FINE, 3) + fill(ellipse_pts(90, 76, 40, 22, 8, seed=seed + 1), "#ffffff", seed + 1, 0.5)
               + fill(ellipse_pts(130, 120, 50, 20, 8, seed=seed + 2), CRD, seed + 2, 0.7))


def coin_sprite(seed):
    return svg(120, 120, coin(60, 60, 44, seed))


def moon():
    E = [fill(ellipse_pts(150, 150, 120, 120, 30, seed=4600), CR, 4600, 0.14, jit=0)]
    m = ellipse_pts(150, 150, 70, 70, 16, seed=4601)
    E.append(fill(m, CR, 4601)); E.append(clipped(m, fill(ellipse_pts(180, 130, 66, 66, 14, seed=4602), CRD, 4602), 4601))
    E.append(scatter_dots(4603, (110, 120, 170, 190), 6, 6, CRD))
    return svg(300, 300, "".join(E))


def lamp_glow():
    defs = kit.blur_def("lg", 40)
    return kit.svg(400, 400, f'<circle cx="200" cy="200" r="120" fill="{GO}" fill-opacity="0.45" filter="url(#lg)"/>'
                   f'<circle cx="200" cy="200" r="50" fill="{SKL}" fill-opacity="0.5" filter="url(#lg)"/>', defs)
