"""Sets: the Mosquito Coast beach (day), a London salon (interior, one warm shaft), the open Atlantic.
World units; layer canvas = world + origin."""
import math, random
from kit import stroke, outline, fill, shape, ellipse_pts, dot, tick, scatter_ticks, scatter_dots, region_sampler, clipped, svg, blur_def, INK, FINE, SHARP
from cast import BLUE, BLUED, SK, SKD, SKL, CR, CRD, GR, GRD, GO, GOD, sparkle

W, H = 1600, 2500


def wrap(body, defs="", w=W, h=H, ox=100, oy=100):
    return svg(w, h, f'<g transform="translate({ox},{oy})">{body}</g>', defs)


def cloud(cx, cy, s, seed):
    E = []
    rng = random.Random(seed)
    lobes = [(cx + rng.uniform(-1, 1) * 120 * s, cy + rng.uniform(-0.4, 0.3) * 60 * s, rng.uniform(60, 110) * s) for _ in range(6)]
    for k, (x, y, r) in enumerate(lobes):
        p = ellipse_pts(x, y, r * 1.3, r, 12, seed=seed + k, lump=0.1)
        E.append(fill(p, CR, seed + k))
        E.append(clipped(p, fill([(x - 300, y + r * 0.3), (x + 300, y + r * 0.1), (x + 300, y + 300), (x - 300, y + 300)], CRD, seed + 10 + k), seed + k))
    for k, (x, y, r) in enumerate(lobes):
        E.append(stroke([(x - r * 1.1, y - r * 0.2), (x - r * 0.4, y - r * 0.95), (x + r * 0.5, y - r * 0.9)], 5, seed + 20 + k, FINE, op=0.7))
    return "".join(E)


def palm(x, y, h, lean, seed, dark=False):
    """Trunk from (x,y) up h, leaning; fronds at the top."""
    E = []
    top = (x + lean, y - h)
    mid = (x + lean * 0.35, y - h * 0.5)
    tr = GOD if dark else CRD
    for k in range(9):
        u = k / 9
        px = x + lean * u ** 1.6; py = y - h * u
        seg = [(px - 26 + 8 * u, py), (px + 26 - 8 * u, py), (px + 24 - 8 * u + lean * 0.02, py - h / 9 - 4), (px - 24 + 8 * u, py - h / 9 - 4)]
        E.append(fill(seg, tr, seed + k))
        E.append(stroke([(px - 26 + 8 * u, py - 2), (px, py + 8), (px + 26 - 8 * u, py - 2)], 4, seed + 20 + k, FINE))
    E.append(stroke([(x - 26, y), mid, (top[0] - 18, top[1])], 6, seed + 40))
    E.append(stroke([(x + 26, y), (mid[0] + 22, mid[1]), (top[0] + 18, top[1])], 6, seed + 41))
    for j in range(7):
        a = -math.pi / 2 + (j - 3) * 0.55 + 0.2 * math.sin(seed + j)
        L = 260 + 50 * math.sin(seed * 3 + j)
        tip = (top[0] + L * math.cos(a) * 1.3, top[1] + L * math.sin(a) * 0.55 + L * 0.5)
        ctrl = (top[0] + L * 0.6 * math.cos(a) * 1.2, top[1] + L * 0.6 * math.sin(a) - 40)
        nrm = (-(tip[1] - top[1]), tip[0] - top[0]); nl = math.hypot(*nrm) + 1e-6; nrm = (nrm[0] / nl * 40, nrm[1] / nl * 40)
        leaf = [top, (ctrl[0] + nrm[0], ctrl[1] + nrm[1]), tip, (ctrl[0] - nrm[0] * 0.5, ctrl[1] - nrm[1] * 0.5)]
        c = GRD if (dark or j % 2) else GR
        E.append(fill(leaf, c, seed + 50 + j))
        E.append(stroke([top, ctrl, tip], 5, seed + 60 + j))
        for i in range(6):
            u = 0.25 + i * 0.12
            bx = top[0] + (ctrl[0] - top[0]) * u * 1.6 if u < 0.6 else ctrl[0] + (tip[0] - ctrl[0]) * (u - 0.6) * 2.5
            by = top[1] + (ctrl[1] - top[1]) * u * 1.6 if u < 0.6 else ctrl[1] + (tip[1] - ctrl[1]) * (u - 0.6) * 2.5
            E.append(tick(bx + nrm[0] * 0.6, by + nrm[1] * 0.6, math.atan2(nrm[1], nrm[0]) + 0.6, 34, 3.5, seed + 70 + j * 8 + i, FINE))
    for k in range(3):
        E.append(dot(top[0] - 20 + k * 20, top[1] + 16, 16, GOD, seed + 130 + k))
    return "".join(E)


# ======================================================== JUNGLE BEACH (day)
def j_sky():
    E = [fill([(-100, -100), (1500, -100), (1500, 2400), (-100, 2400)], BLUE, 1, jit=0)]
    defs = blur_def("halo", 50)
    E.append(f'<circle cx="1120" cy="380" r="230" fill="{CR}" fill-opacity="0.35" filter="url(#halo)"/>')
    E.append(shape(ellipse_pts(1120, 380, 90, 88, 18, seed=2, lump=0.02), CR, 2, 7))
    E.append(cloud(200, 420, 1.2, 10)); E.append(cloud(800, 760, 0.9, 30)); E.append(cloud(1350, 980, 0.8, 50))
    E.append(cloud(-40, 1050, 0.7, 70))
    return wrap("".join(E), defs)


def j_back():
    E = []
    sea = [(-100, 1240), (1500, 1236), (1500, 2400), (-100, 2400)]
    E.append(fill(sea, BLUED, 100))
    inner = fill([(500, 1230), (1500, 1230), (1500, 1500), (800, 1500)], BLUE, 101, 0.55)
    rng = random.Random(102)
    for i in range(90):
        x, y = rng.uniform(-100, 1500), rng.uniform(1260, 1700)
        inner += tick(x, y, 0, 20 + (y - 1240) * 0.06, 3, 110 + i, CR if rng.random() < 0.5 else BLUE, 0.9)
    E.append(clipped(sea, inner, 100))
    E.append(stroke([(-100, 1240), (1500, 1236)], 6, 103))
    # far headland with tiny palms
    head = [(900, 1240), (980, 1150), (1100, 1110), (1260, 1080), (1400, 1100), (1500, 1120), (1500, 1250)]
    E.append(shape(head, GRD, 120, 6))
    E.append(clipped(head, fill([(1100, 1060), (1500, 1060), (1500, 1300), (1250, 1300)], GR, 121, 0.6), 120))
    for k in range(6):
        x = 1000 + k * 85; y = 1150 - (k % 3) * 20
        E.append(stroke([(x, y), (x + 6, y - 60)], 4, 130 + k))
        for j in range(4):
            a = -math.pi / 2 + (j - 1.5) * 0.8
            E.append(stroke([(x + 6, y - 60), (x + 6 + 34 * math.cos(a) * 1.3, y - 60 + 34 * math.sin(a) * 0.4 + 14)], 4, 140 + k * 4 + j, GRD))
    return wrap("".join(E))


def j_mid():
    E = []
    # beach sand: lit cream, blue-violet shadow behind a hard diagonal
    sand = [(-100, 1640), (300, 1610), (800, 1600), (1500, 1590), (1500, 2400), (-100, 2400)]
    E.append(fill(sand, CR, 200))
    inner = fill([(-100, 1580), (420, 1580), (180, 2400), (-100, 2400)], BLUE, 201, 0.65)
    inner += fill([(-100, 1600), (1500, 1580), (1500, 1650), (-100, 1690)], CRD, 202)
    rng = random.Random(203)
    for i in range(120):
        x, y = rng.uniform(-100, 1500), rng.uniform(1700, 2400)
        inner += tick(x, y, rng.uniform(-0.3, 0.3), 14, 3, 210 + i, CRD if x > 300 else BLUED, 0.9)
    inner += scatter_dots(204, (-100, 1700, 1500, 2400), 70, 3, GOD, 0.6)
    for i in range(6):                                       # footprints toward the jungle
        x, y = 900 - i * 110, 2150 - i * 70
        inner += fill(ellipse_pts(x, y, 22, 11, 8, 0.3, 300 + i), CRD, 300 + i)
    E.append(clipped(sand, inner, 200))
    E.append(stroke([(-100, 1640), (300, 1612), (800, 1602), (1500, 1590)], 6, 205, BLUED))
    for i in range(10):                                      # foam line
        E.append(stroke([(-80 + i * 160, 1606 - i * 2), (0 + i * 160, 1596 - i * 2), (60 + i * 160, 1604 - i * 2)], 6, 220 + i, CR))
    # jungle wall on the left
    wall = [(-100, 520), (100, 480), (300, 560), (480, 640), (620, 760), (700, 900), (760, 1100), (740, 1300), (700, 1500),
            (640, 1680), (-100, 1720)]
    E.append(fill(wall, GRD, 240))
    jin = ""
    for k in range(26):
        x, y = rng.uniform(-80, 680), rng.uniform(560, 1650)
        lump = ellipse_pts(x, y, rng.uniform(70, 140), rng.uniform(50, 90), 12, seed=250 + k, lump=0.2)
        jin += fill(lump, GR if x > 200 else GRD, 250 + k)
        jin += stroke([(x - 60, y - 30), (x, y - 60), (x + 60, y - 30)], 4, 290 + k, INK, op=0.6)
    jin += fill([(-100, 400), (200, 400), (60, 1800), (-100, 1800)], INK, 320, 0.35)
    for k in range(10):                                      # hanging vines
        x = -40 + k * 70
        jin += stroke([(x, 500), (x + 10 * math.sin(k), 800), (x - 8, 1100 + k * 30)], 4, 330 + k, INK, op=0.8)
        for i in range(5):
            jin += fill(ellipse_pts(x + 6, 620 + i * 100, 14, 8, 8, 0.8, 345 + k * 5 + i), GR, 345 + k * 5 + i)
    jin += scatter_ticks(400, region_sampler(wall), 160, 18, 4, -0.8, INK, 0.6)
    E.append(clipped(wall, jin, 240))
    E.append(outline(wall[1:10], 7, 241, parts=3))
    for k in range(18):                                      # leaves sticking out of the jungle edge
        u = k / 17
        i0 = min(int(u * 8) + 1, 9); f = u * 8 + 1 - i0
        x = wall[i0][0] + (wall[min(i0 + 1, 10)][0] - wall[i0][0]) * f; y = wall[i0][1] + (wall[min(i0 + 1, 10)][1] - wall[i0][1]) * f
        a = -0.6 + u * 1.4 + 0.3 * math.sin(k * 2.3)
        tip = (x + 120 * math.cos(a), y + 120 * math.sin(a) - 20)
        nr = (-(tip[1] - y) * 0.3, (tip[0] - x) * 0.3)
        lf = [(x - 10, y), ((x + tip[0]) / 2 + nr[0], (y + tip[1]) / 2 + nr[1]), tip, ((x + tip[0]) / 2 - nr[0], (y + tip[1]) / 2 - nr[1])]
        E.append(shape(lf, GR if k % 3 else GRD, 4000 + k, 5, parts=2))
        E.append(stroke([(x, y), tip], 3, 4030 + k, FINE))
    E.append(palm(80, 1700, 1200, 150, 500, dark=True))
    E.append(palm(520, 1700, 980, 260, 700))
    E.append(palm(1380, 1640, 760, -160, 900))
    # rowboat pulled up on the sand
    boat = [(960, 1800), (1420, 1780), (1380, 1880), (1300, 1910), (1040, 1910), (980, 1860)]
    E.append(shape(boat, BLUED, 600, 8))
    E.append(clipped(boat, fill([(960, 1780), (1420, 1780), (1420, 1812), (960, 1830)], CR, 601) + fill([(1200, 1780), (1420, 1780), (1420, 1920), (1260, 1920)], INK, 602, 0.3)
                     + "".join(stroke([(980, 1840 + j * 20), (1390, 1820 + j * 20)], 4, 603 + j, FINE) for j in range(4)), 600))
    E.append(stroke([(1060, 1790), (1300, 1720)], 12, 610, GOD)); E.append(stroke([(1290, 1724), (1350, 1702)], 22, 611, GOD))
    return wrap("".join(E))


def j_fg():
    E = []
    for k, (x, y, s, a) in enumerate([(-60, 2380, 1.0, -0.6), (60, 2420, 0.8, -1.1), (1460, 2380, 0.9, -2.4)]):
        L = 520 * s
        tip = (x + L * math.cos(a), y + L * math.sin(a))
        nrm = (-(tip[1] - y) / L * 120 * s, (tip[0] - x) / L * 120 * s)
        mid = ((x + tip[0]) / 2, (y + tip[1]) / 2)
        leaf = [(x, y), (mid[0] + nrm[0], mid[1] + nrm[1]), tip, (mid[0] - nrm[0], mid[1] - nrm[1])]
        E.append(shape(leaf, GRD, 700 + k, 9))
        E.append(clipped(leaf, fill([(x, y), tip, (mid[0] - nrm[0] * 2, mid[1] - nrm[1] * 2)], INK, 710 + k, 0.35), 700 + k))
        E.append(stroke([(x, y), mid, tip], 6, 720 + k, FINE))
        for i in range(7):
            u = 0.15 + i * 0.11
            px, py = x + (tip[0] - x) * u, y + (tip[1] - y) * u
            E.append(stroke([(px, py), (px + nrm[0] * 0.7 + (tip[0] - x) * 0.06, py + nrm[1] * 0.7 + (tip[1] - y) * 0.06)], 4, 730 + k * 10 + i, FINE))
    for i in range(30):
        x = -100 + i * 55
        E.append(stroke([(x, 2400), (x + 10, 2330 - (i % 4) * 14)], 6, 800 + i, GRD))
    return wrap("".join(E))


# ======================================================== LONDON SALON (interior)
def s_back():
    E = []
    wall = [(-100, -100), (1500, -100), (1500, 1900), (-100, 1900)]
    E.append(fill(wall, BLUE, 1000, jit=0))
    inner = ""
    SHARP[0] = True
    for k, x in enumerate([420, 820, 1220]):              # tall panels
        pnl = [(x - 140, 300), (x + 140, 300), (x + 140, 1380), (x - 140, 1380)]
        inner += fill(pnl, BLUED, 1010 + k, 0.35) + outline(pnl, 5, 1015 + k, FINE)
        inner += outline([(x - 110, 330), (x + 110, 330), (x + 110, 1350), (x - 110, 1350)], 4, 1020 + k, BLUED)
    inner += fill([(-100, 1440), (1500, 1440), (1500, 1900), (-100, 1900)], GRD, 1030)   # wainscot
    for k in range(9):
        inner += outline([(-60 + k * 180, 1500), (70 + k * 180, 1500), (70 + k * 180, 1820), (-60 + k * 180, 1820)], 4, 1031 + k, INK)
    SHARP[0] = False
    inner += stroke([(-100, 1440), (1500, 1440)], 10, 1045, GO)
    inner += stroke([(-100, 240), (1500, 240)], 12, 1046, GO)
    inner += scatter_ticks(1047, (-100, 250, 1500, 1430), 120, 10, 3, 1.57, BLUED, 0.6)   # wallpaper ticks
    E.append(clipped(wall, inner, 1000))
    # tall window, warm daylight
    SHARP[0] = True
    win = [(20, 260), (360, 260), (360, 1360), (20, 1360)]
    E.append(shape(win, GO, 1050, 9))
    E.append(fill([(30, 270), (200, 270), (60, 1350), (30, 1350)], CR, 1051, 0.7))
    for x in (133, 246):
        E.append(stroke([(x, 262), (x, 1358)], 8, 1052 + x))
    for y in (480, 700, 920, 1140):
        E.append(stroke([(22, y), (358, y)], 8, 1060 + y))
    SHARP[0] = False
    # portraits in gold frames (anonymous ancestors)
    for k, (cx, cy) in enumerate([(820, 780), (1220, 800)]):
        SHARP[0] = True
        fr = [(cx - 130, cy - 180), (cx + 130, cy - 180), (cx + 130, cy + 180), (cx - 130, cy + 180)]
        E.append(shape(fr, GO, 1100 + k, 8))
        pic = [(cx - 100, cy - 150), (cx + 100, cy - 150), (cx + 100, cy + 150), (cx - 100, cy + 150)]
        E.append(fill(pic, GRD, 1105 + k))
        SHARP[0] = False
        E.append(fill(ellipse_pts(cx, cy - 30, 50, 66, 12, seed=1110 + k), SKD, 1110 + k))
        E.append(fill([(cx - 90, cy + 150), (cx - 70, cy + 60), (cx + 70, cy + 60), (cx + 90, cy + 150)], INK, 1115 + k))
        E.append(scatter_ticks(1120 + k, (cx - 120, cy - 170, cx + 120, cy + 170), 30, 10, 3, 0.8, GOD, 0.8))
    # checker floor
    fl = [(-100, 1880), (1500, 1880), (1500, 2400), (-100, 2400)]
    E.append(fill(fl, CR, 1200))
    fin = ""
    SHARP[0] = True
    for r in range(8):
        y0 = 1880 + r * (30 + r * 10); y1 = 1880 + (r + 1) * (30 + (r + 1) * 10)
        for c in range(-2, 14):
            if (r + c) % 2:
                x0 = 700 + (c * 140 - 700) * (1 + r * 0.12); x1 = 700 + ((c + 1) * 140 - 700) * (1 + r * 0.12)
                x2 = 700 + ((c + 1) * 140 - 700) * (1 + (r + 1) * 0.12); x3 = 700 + (c * 140 - 700) * (1 + (r + 1) * 0.12)
                fin += fill([(x0, y0), (x1, y0), (x2, y1), (x3, y1)], CRD, 1210 + r * 20 + c, jit=0.6)
    SHARP[0] = False
    fin += fill([(500, 1870), (1500, 1870), (1500, 2400), (1000, 2400)], BLUED, 1400, 0.45)   # cool shadow side
    E.append(clipped(fl, fin, 1200))
    E.append(stroke([(-100, 1882), (1500, 1880)], 9, 1401))
    return wrap("".join(E))


def s_mid():
    """Easel for the map (right) and a side table with coins (left)."""
    E = []
    for k, (a, b) in enumerate([((1120, 2000), (1220, 1020)), ((1460, 2000), (1340, 1020)), ((1290, 2040), (1280, 1000))]):
        E.append(stroke([a, b], 22, 1500 + k, GOD))
        E.append(stroke([a, b], 5, 1503 + k, INK))
    E.append(shape([(1080, 1600), (1500, 1600), (1500, 1630), (1080, 1630)], GOD, 1506, 7))
    # side table
    SHARP[0] = True
    top = [(-40, 1660), (400, 1660), (420, 1710), (-60, 1710)]
    E.append(shape(top, GR, 1510, 8))
    cloth = [(-60, 1700), (420, 1700), (440, 1900), (-80, 1900)]
    E.append(shape(cloth, GR, 1511, 8))
    E.append(clipped(cloth, fill([(200, 1690), (460, 1690), (460, 1910), (260, 1910)], GRD, 1512) + scatter_ticks(1513, (-80, 1700, 440, 1900), 30, 10, 3, 1.57, GRD, 0.8), 1511))
    SHARP[0] = False
    for i in range(6):
        E.append(stroke([(-60 + i * 92, 1900), (-50 + i * 92, 1930), (-30 + i * 92, 1900)], 6, 1520 + i, GO))
    for s in range(3):                               # coin stacks
        x = 60 + s * 90
        for j in range(4 + s):
            E.append(shape(ellipse_pts(x, 1650 - j * 14, 34, 11, 10, seed=1530 + s * 10 + j), GO, 1530 + s * 10 + j, 4, parts=1))
    E.append(sparkle(150, 1590, 22, 1560))
    # candlestick
    E.append(shape([(330, 1660), (360, 1660), (356, 1500), (334, 1500)], GO, 1570, 6))
    E.append(shape([(324, 1500), (366, 1500), (360, 1420), (330, 1420)], CR, 1571, 6))
    E.append(fill(ellipse_pts(345, 1395, 12, 24, 10, seed=1572), GO, 1572))
    return wrap("".join(E))


def s_fg():
    E = []
    cur = [(-100, -100), (260, -100), (220, 400), (160, 900), (200, 1500), (150, 2400), (-100, 2400)]
    E.append(shape(cur, GR, 1600, 10))
    inner = fill([(-100, -100), (90, -100), (40, 2400), (-100, 2400)], GRD, 1601)
    for i in range(6):
        x = -60 + i * 50
        inner += stroke([(x, -100), (x + 20 * math.sin(i), 1000), (x - 10, 2400)], 5, 1602 + i, GRD if i % 2 else INK, op=0.8)
    E.append(clipped(cur, inner, 1600))
    E.append(shape([(-100, 1100), (240, 1080), (250, 1160), (-100, 1180)], GO, 1610, 8))   # tie-back
    E.append(scatter_ticks(1611, (-100, 1090, 240, 1170), 20, 14, 3, 1.4, GOD))
    return wrap("".join(E))


def s_shaft():
    defs = blur_def("sb", 30)
    return wrap(f'<polygon points="40,260 360,260 1300,2300 300,2300" fill="{GO}" fill-opacity="0.22" filter="url(#sb)"/>', defs)


def chandelier():
    """Sprite 700x700, hangs from (350,0)."""
    E = [stroke([(350, 0), (350, 260)], 8, 1700)]
    E.append(shape(ellipse_pts(350, 330, 70, 80, 12, seed=1701), GO, 1701, 7))
    for k in range(5):
        a = math.pi * (0.1 + k * 0.2)
        x = 350 + 260 * math.cos(a); y = 420 + 60 * math.sin(a)
        E.append(stroke([(350, 380), ((350 + x) / 2, 470), (x, y)], 8, 1710 + k, GO))
        E.append(shape([(x - 14, y - 70), (x + 14, y - 70), (x + 14, y), (x - 14, y)], CR, 1720 + k, 5, parts=1))
        E.append(fill(ellipse_pts(x, y - 92, 9, 20, 8, seed=1730 + k), GO, 1730 + k))
        E.append(stroke([(x - 30, y + 4), (x + 30, y + 4)], 7, 1740 + k, GOD))
    for k in range(9):
        E.append(fill(ellipse_pts(240 + k * 28, 500 + 20 * math.sin(k), 6, 14, 8, seed=1750 + k), CR, 1750 + k, 0.9))
    E.append(sparkle(330, 320, 30, 1760))
    return svg(700, 700, "".join(E))


def s_glow():
    defs = blur_def("cg", 40)
    return wrap("".join(f'<circle cx="{700 + 260 * math.cos(math.pi * (0.1 + k * 0.2)):.0f}" cy="{180 + 60 * math.sin(math.pi * (0.1 + k * 0.2)) - 90:.0f}" r="60" fill="{GO}" fill-opacity="0.45" filter="url(#cg)"/>' for k in range(5)), defs)


# ======================================================== OPEN SEA (and a cliff for the tomb)
SEA_W, SEA_H, SEA_OX = 2400, 2500, 500


def sea_wrap(body, defs=""):
    return wrap(body, defs, SEA_W, SEA_H, SEA_OX, 100)


def o_sky():
    E = [fill([(-500, -100), (1900, -100), (1900, 2400), (-500, 2400)], BLUE, 1800, jit=0)]
    E.append(cloud(-200, 500, 1.4, 1810)); E.append(cloud(600, 300, 1.0, 1830)); E.append(cloud(1400, 700, 1.2, 1850)); E.append(cloud(300, 900, 0.7, 1870))
    defs = blur_def("h2", 50)
    E.append(f'<circle cx="1300" cy="1000" r="200" fill="{CR}" fill-opacity="0.4" filter="url(#h2)"/>')
    E.append(shape(ellipse_pts(1300, 1000, 80, 78, 16, seed=1890), CR, 1890, 7))
    return sea_wrap("".join(E), defs)


def o_waves(y0, rows, seed, big=False):
    E = []
    sea = [(-500, y0), (1900, y0), (1900, 2400), (-500, 2400)]
    E.append(fill(sea, BLUED, seed))
    inner = ""
    rng = random.Random(seed)
    for r in range(rows):
        y = y0 + 30 + r * (40 + r * (26 if big else 10))
        amp = 14 + r * (10 if big else 3)
        span = 160 + r * (60 if big else 20)
        n = int(2400 / span * 1.6)
        for i in range(n):
            x = rng.uniform(-560, 1900); yy = y + rng.uniform(-8, 8) * (1 + r * 0.3)
            sp = span * rng.uniform(0.5, 1.0); am = amp * rng.uniform(0.6, 1.1)
            top_c = [(x, yy), (x + sp * 0.45, yy - am), (x + sp, yy)]
            cres = top_c + [(x + sp * 0.55, yy - am * 0.35)]
            inner += fill(cres, BLUE, seed + r * 100 + i, 0.9, jit=0.6)
            inner += stroke(top_c, 3 + r * (0.9 if big else 0.35), seed + 3000 + r * 100 + i, CR if (big or rng.random() < 0.35) else FINE, op=0.9)
            if big and rng.random() < 0.5:
                inner += scatter_dots(seed + 5000 + r * 50 + i, (x + sp * 0.3, yy - am * 1.5, x + sp * 0.6, yy - am * 0.9), 4, 5, CR)
    E.append(clipped(sea, inner, seed))
    E.append(stroke([(-500, y0), (1900, y0)], 6, seed + 1))
    return sea_wrap("".join(E))


def o_back():
    return o_waves(1180, 9, 1900)


def o_front():
    """Near swell, at the bottom of the frame."""
    E = []
    wave = [(-500, 2120), (-200, 2060), (100, 2110), (400, 2040), (700, 2100), (1000, 2030), (1300, 2090), (1600, 2040), (1900, 2100), (1900, 2400), (-500, 2400)]
    E.append(fill(wave, BLUED, 1950))
    inner = fill([(-500, 2150), (1900, 2150), (1900, 2400), (-500, 2400)], INK, 1951, 0.25)
    inner += scatter_ticks(1952, (-500, 2120, 1900, 2380), 80, 24, 4, 0.1, BLUE, 0.9)
    E.append(clipped(wave, inner, 1950))
    E.append(stroke(wave[:9], 10, 1953, CR))
    for i in range(9):
        x, y = wave[i]
        E.append(scatter_dots(1960 + i, (x - 40, y - 40, x + 40, y - 6), 6, 6, CR))
    return sea_wrap("".join(E))


def o_cliff():
    """Grassy headland on the right for the tomb (tomb sits at ~ (900, 1760))."""
    E = []
    cl = [(300, 2400), (420, 1900), (560, 1800), (900, 1770), (1300, 1760), (1900, 1750), (1900, 2400)]
    E.append(fill(cl, CRD, 2000))
    inner = fill([(300, 1700), (700, 1700), (900, 2400), (300, 2400)], BLUED, 2001, 0.55)
    rng = random.Random(2002)
    for c in range(7):
        x, y = rng.uniform(450, 1800), rng.uniform(1900, 2350)
        pts = [(x, y)]
        for s in range(4):
            x += rng.uniform(-30, 30); y += rng.uniform(30, 60); pts.append((x, y))
        inner += stroke(pts, 4.5, 2010 + c, FINE)
    for j in range(8):
        inner += stroke([(400, 1900 + j * 60), (1900, 1890 + j * 60)], 4, 2020 + j, FINE, op=0.6)
    E.append(clipped(cl, inner, 2000))
    E.append(outline(cl[:6], 8, 2030, parts=3))
    grass = [(400, 1920), (560, 1790), (900, 1758), (1300, 1748), (1900, 1740), (1900, 1830), (1300, 1840), (900, 1850), (560, 1880)]
    E.append(shape(grass, GR, 2040, 7))
    for i in range(60):
        x = 450 + i * 24
        y = 1750 + (0 if x > 700 else (700 - x) * 0.45)
        E.append(stroke([(x, y + 10), (x + 6, y - 30 - (i % 3) * 10)], 5, 2050 + i, GRD))
    return sea_wrap("".join(E))
