"""Sets: a Strasbourg street (hot July day; night by tint), the council chamber (one warm shaft on a cool room),
the horse-market square with the dance stage, and the hill road to the shrine at dusk.
World units; layer canvas = world + origin (100,100)."""
import math, random
from kit import stroke, outline, fill, shape, ellipse_pts, dot, tick, scatter_ticks, scatter_dots, region_sampler, clipped, svg, blur_def, INK, FINE, SHARP
from cast import BLUE, BLUED, SK, SKD, SKL, CR, CRD, GO, GOD, RD, RDD, sparkle

W, H = 1600, 2500
SKY = "#a9c3ec"; SKYL = "#cfe0f5"          # pale day sky (light tint of the cobalt)
DUSK = "#c99bc0"; DUSKL = "#efc3b4"         # dusk: lilac + salmon glow


def wrap(body, defs="", w=W, h=H, ox=100, oy=100):
    return svg(w, h, f'<g transform="translate({ox},{oy})">{body}</g>', defs)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def cloud(cx, cy, s, seed, col=CR, shade=CRD):
    E = []
    rng = random.Random(seed)
    lobes = [(cx + rng.uniform(-1, 1) * 120 * s, cy + rng.uniform(-0.4, 0.3) * 50 * s, rng.uniform(50, 95) * s) for _ in range(6)]
    for k, (x, y, r) in enumerate(lobes):
        p = ellipse_pts(x, y, r * 1.3, r, 12, seed=seed + k, lump=0.1)
        E.append(fill(p, col, seed + k))
        E.append(clipped(p, fill([(x - 300, y + r * 0.3), (x + 300, y + r * 0.1), (x + 300, y + 300), (x - 300, y + 300)], shade, seed + 10 + k), seed + k))
    for k, (x, y, r) in enumerate(lobes):
        E.append(stroke([(x - r * 1.1, y - r * 0.2), (x - r * 0.4, y - r * 0.95), (x + r * 0.5, y - r * 0.9)], 5, seed + 20 + k, FINE, op=0.6))
    return "".join(E)


def house(x0, x1, y_base, y_eave, seed, wall=CR, timber=GOD, roof=RD, shade_side=None, windows=2, lit_side="right"):
    """Half-timbered house front with a steep gable roof."""
    SHARP[0] = True
    E = []
    wl = rect(x0, y_eave, x1, y_base)
    E.append(fill(wl, wall, seed))
    inn = ""
    mid = (x0 + x1) / 2
    for k in range(3):                                                       # storey beams
        y = y_eave + (y_base - y_eave) * k / 3
        inn += stroke([(x0, y), (x1, y)], 14, seed + 10 + k, timber)
    for k in range(5):                                                       # posts + braces
        x = x0 + (x1 - x0) * k / 4
        inn += stroke([(x, y_eave), (x, y_base)], 12, seed + 20 + k, timber)
    for k in range(3):
        ya = y_eave + (y_base - y_eave) * k / 3; yb = y_eave + (y_base - y_eave) * (k + 1) / 3
        inn += stroke([(x0, yb), (x0 + (x1 - x0) / 4, ya)], 10, seed + 30 + k, timber)
        inn += stroke([(x1, yb), (x1 - (x1 - x0) / 4, ya)], 10, seed + 33 + k, timber)
    inn += scatter_dots(seed + 40, (x0, y_eave, x1, y_base), 24, 3, CRD, 0.8)
    if shade_side == "left":
        inn += fill([(x0 - 10, y_eave - 10), (mid + 40, y_eave - 10), (x0 + 30, y_base + 10), (x0 - 10, y_base + 10)], BLUED, seed + 41, 0.35)
    elif shade_side == "all":
        inn += fill(rect(x0 - 10, y_eave - 10, x1 + 10, y_base + 10), BLUED, seed + 41, 0.38)
    E.append(clipped(wl, inn, seed))
    E.append(outline(wl, 7, seed + 42))
    # windows with shutters + flower box
    for r in range(2):
        for c in range(windows):
            wx = x0 + (x1 - x0) * (c + 0.5) / windows; wy = y_eave + (y_base - y_eave) * (r + 0.45) / 3
            ww, wh = (x1 - x0) / windows * 0.32, (y_base - y_eave) / 3 * 0.42
            win = rect(wx - ww / 2, wy - wh / 2, wx + ww / 2, wy + wh / 2)
            E.append(shape(win, BLUED, seed + 50 + r * 10 + c, 6))
            E.append(fill([(wx - ww / 2 + 6, wy - wh / 2 + 6), (wx, wy - wh / 2 + 6), (wx - ww / 2 + 6, wy + 10)], SKY, seed + 70 + r * 10 + c, 0.7))
            E.append(stroke([(wx, wy - wh / 2), (wx, wy + wh / 2)], 5, seed + 80 + r * 10 + c))
            for sx in (-1, 1):
                sh = rect(wx + sx * ww / 2, wy - wh / 2, wx + sx * (ww / 2 + ww * 0.45), wy + wh / 2)
                E.append(shape(sh, BLUE if (seed // 7) % 2 else RD, seed + 90 + r * 10 + c + sx, 5, parts=2))
            if r == 0:
                E.append(shape(rect(wx - ww * 0.6, wy + wh / 2, wx + ww * 0.6, wy + wh / 2 + 22), GOD, seed + 110 + c, 5, parts=1))
                SHARP[0] = False
                E.append(scatter_dots(seed + 115 + c, (wx - ww * 0.55, wy + wh / 2 - 18, wx + ww * 0.55, wy + wh / 2 + 2), 7, 9, RD))
                SHARP[0] = True
    # door
    if x1 - x0 > 260:
        dw = (x1 - x0) * 0.22
        door = [(mid - dw / 2, y_base), (mid - dw / 2, y_base - 200), (mid, y_base - 250), (mid + dw / 2, y_base - 200), (mid + dw / 2, y_base)]
        E.append(shape(door, RDD, seed + 120, 7))
        E.append(clipped(door, "".join(stroke([(mid - dw / 2 + i * dw / 4, y_base - 260), (mid - dw / 2 + i * dw / 4, y_base)], 4, seed + 121 + i, INK, op=0.6) for i in range(1, 4)), seed + 120))
    # gable roof
    rf = [(x0 - 30, y_eave + 10), (mid, y_eave - (x1 - x0) * 0.95), (x1 + 30, y_eave + 10)]
    E.append(fill(rf, roof, seed + 130))
    tiles = ""
    for r in range(14):
        y = y_eave - r * (x1 - x0) * 0.068
        tiles += stroke([(x0 - 40, y), (x1 + 40, y)], 4, seed + 131 + r, RDD, op=0.8)
        for c in range(10):
            tiles += tick(x0 + c * (x1 - x0) / 9 + (r % 2) * 18, y - 14, 1.57, 22, 3, seed + 200 + r * 10 + c, RDD, 0.7)
    side = [(mid, y_eave - (x1 - x0) * 0.95), (x1 + 40, y_eave + 20), (mid + 30, y_eave + 20)] if lit_side == "left" else \
        [(mid, y_eave - (x1 - x0) * 0.95), (x0 - 40, y_eave + 20), (mid - 30, y_eave + 20)]
    tiles += fill(side, RDD, seed + 140, 0.55)
    E.append(clipped(rf, tiles, seed + 130))
    E.append(outline(rf, 8, seed + 141))
    # dormer
    dy = y_eave - (x1 - x0) * 0.4
    dm = rect(mid - 40, dy - 30, mid + 40, dy + 50)
    E.append(shape(dm, CR, seed + 150, 6)); E.append(fill(rect(mid - 22, dy - 10, mid + 22, dy + 40), BLUED, seed + 151))
    E.append(shape([(mid - 60, dy - 26), (mid, dy - 80), (mid + 60, dy - 26)], RD, seed + 152, 6))
    SHARP[0] = False
    return "".join(E)


# ======================================================== STREET
def st_sky():
    E = [fill(rect(-100, -100, 1500, 2400), SKY, 5000, jit=0)]
    E.append(fill(rect(-100, 1100, 1500, 2400), SKYL, 5001, 0.8, jit=0))
    E.append(cloud(250, 420, 1.0, 5010)); E.append(cloud(1150, 260, 0.8, 5030)); E.append(cloud(800, 820, 0.6, 5050))
    return wrap("".join(E))


def cathedral(cx, base, s, seed):
    """Red-sandstone cathedral front with one tall openwork spire (Strasbourg's lone north tower)."""
    SHARP[0] = True
    E = []
    front = rect(cx - 260 * s, base - 700 * s, cx + 260 * s, base)
    E.append(shape(front, SKD, seed, 7))
    inn = fill(rect(cx, base - 720 * s, cx + 270 * s, base), RDD, seed + 1, 0.5)
    inn += scatter_ticks(seed + 2, (cx - 260 * s, base - 700 * s, cx + 260 * s, base), 60, 16 * s, 3, 1.57, RDD, 0.8)
    E.append(clipped(front, inn, seed))
    SHARP[0] = False
    rose = ellipse_pts(cx, base - 470 * s, 90 * s, 90 * s, 16, seed=seed + 3)
    E.append(shape(rose, BLUED, seed + 3, 6))
    for i in range(8):
        a = i * math.pi / 4
        E.append(stroke([(cx, base - 470 * s), (cx + 86 * s * math.cos(a), base - 470 * s + 86 * s * math.sin(a))], 4, seed + 4 + i, SKL))
    SHARP[0] = True
    for k in (-1, 1):
        dr = [(cx + k * 140 * s - 50 * s, base), (cx + k * 140 * s - 50 * s, base - 200 * s), (cx + k * 140 * s, base - 270 * s), (cx + k * 140 * s + 50 * s, base - 200 * s), (cx + k * 140 * s + 50 * s, base)]
        E.append(shape(dr, BLUED, seed + 20 + k, 5))
    tower = rect(cx - 150 * s, base - 1250 * s, cx + 10 * s, base - 690 * s)
    E.append(shape(tower, SKD, seed + 30, 7))
    E.append(clipped(tower, fill(rect(cx - 70 * s, base - 1260 * s, cx + 20 * s, base - 680 * s), RDD, seed + 31, 0.5)
                     + "".join(stroke([(cx - 130 * s + i * 30 * s, base - 1200 * s), (cx - 130 * s + i * 30 * s, base - 760 * s)], 5, seed + 32 + i, RDD) for i in range(5)), seed + 30))
    spire = [(cx - 150 * s, base - 1250 * s), (cx - 70 * s, base - 1850 * s), (cx + 10 * s, base - 1250 * s)]
    E.append(shape(spire, SKD, seed + 40, 7))
    E.append(clipped(spire, "".join(stroke([(cx - 150 * s, base - 1250 * s - i * 60 * s), (cx + 10 * s, base - 1250 * s - i * 60 * s)], 4, seed + 41 + i, RDD) for i in range(10))
                     + fill([(cx - 70 * s, base - 1860 * s), (cx + 20 * s, base - 1240 * s), (cx - 70 * s, base - 1240 * s)], RDD, seed + 55, 0.45), seed + 40))
    E.append(stroke([(cx - 70 * s, base - 1850 * s), (cx - 70 * s, base - 1920 * s)], 6, seed + 60))
    SHARP[0] = False
    return "".join(E)


def st_back():
    E = []
    E.append(cathedral(1030, 1580, 0.75, 5100))
    for k, (x0, x1, yb) in enumerate([(-100, 300, 1700), (230, 520, 1720), (980, 1260, 1720), (1200, 1520, 1700)]):
        E.append(house(x0, x1, yb, yb - 420, 5200 + k * 600, wall=CRD, roof=RDD, shade_side="all", windows=2))
    E.append(fill(rect(-100, 1700, 1500, 2400), CRD, 5190, jit=0))
    return wrap("".join(E))


def st_mid():
    E = []
    # cobbled floor (perspective) — lit stones, a cool shadow band thrown by the left houses
    fl = [(-100, 1700), (1500, 1700), (1500, 2400), (-100, 2400)]
    E.append(fill(fl, CR, 5600))
    inn = ""
    rng = random.Random(5601)
    for r in range(14):
        y = 1710 + r * (18 + r * 4.5)
        hgt = 14 + r * 4
        n = 10 + r
        for c in range(-2, n + 2):
            x = 700 + (c - n / 2 + (r % 2) * 0.5) * (1400 / n) * (1 + r * 0.06)
            w = 1400 / n * (1 + r * 0.06) * 0.8
            st = ellipse_pts(x, y, w / 2, hgt / 2, 8, seed=5602 + r * 50 + c, lump=0.12)
            inn += fill(st, CRD if rng.random() < 0.5 else GO, 5602 + r * 50 + c, 0.55)
            inn += stroke([(x - w / 2, y + hgt / 2), (x, y + hgt / 2 + 3), (x + w / 2, y + hgt / 2)], 3, 5603 + r * 50 + c, FINE, op=0.6)
    inn += fill([(-100, 1700), (500, 1700), (900, 2400), (-100, 2400)], BLUED, 5690, 0.32)
    E.append(clipped(fl, inn, 5600))
    E.append(stroke([(-100, 1702), (1500, 1700)], 6, 5691, FINE))
    # gutter down the middle
    E.append(stroke([(700, 1710), (690, 2050), (660, 2400)], 10, 5692, GOD, op=0.7))
    # near houses: left in shade, right lit
    E.append(house(-260, 260, 1760, 1060, 5700, shade_side="all", windows=2, lit_side="right"))
    E.append(house(1140, 1660, 1760, 1080, 6300, shade_side="left", windows=2, lit_side="left"))
    # hanging inn sign (glint)
    E.append(stroke([(1140, 1180), (1000, 1180)], 12, 6900, INK))
    SHARP[0] = True
    sg = rect(1010, 1196, 1110, 1310)
    E.append(shape(sg, GO, 6901, 6)); E.append(fill(ellipse_pts(1060, 1255, 26, 32, 10, seed=6902), RD, 6902))
    SHARP[0] = False
    E.append(stroke([(1020, 1182), (1022, 1198)], 4, 6903)); E.append(stroke([(1100, 1182), (1098, 1198)], 4, 6904))
    E.append(sparkle(1100, 1210, 16, 6905))
    return wrap("".join(E))


def st_fg():
    E = []
    # barrel + timber post, bottom corners
    b = [(-100, 1980), (120, 1960), (160, 2100), (150, 2400), (-100, 2400)]
    E.append(shape(b, GOD, 7000, 9))
    E.append(clipped(b, "".join(stroke([(-100 + i * 50, 1960), (-90 + i * 52, 2400)], 5, 7001 + i, INK, op=0.6) for i in range(6))
                     + stroke([(-100, 2060), (160, 2050)], 16, 7010, INK) + stroke([(-100, 2250), (160, 2240)], 16, 7011, INK)
                     + fill([(40, 1950), (200, 1950), (200, 2400), (60, 2400)], BLUED, 7012, 0.35), 7000))
    p = [(1400, 1500), (1500, 1490), (1500, 2400), (1390, 2400)]
    E.append(shape(p, GOD, 7020, 9)); E.append(clipped(p, scatter_ticks(7021, (1390, 1500, 1500, 2400), 20, 30, 3, 1.57, INK, 0.6), 7020))
    for i in range(8): E.append(tick(1360 + i * 20, 2370 - (i % 3) * 20, -1.3, 40, 5, 7030 + i, GOD))       # straw
    return wrap("".join(E))


# ======================================================== COUNCIL CHAMBER
def ch_back():
    E = []
    wall = rect(-100, -100, 1500, 1900)
    E.append(fill(wall, BLUE, 7100, jit=0))
    SHARP[0] = True
    inner = ""
    for k in range(9):                                                        # oak panels
        x = -60 + k * 180
        inner += fill(rect(x, 900, x + 150, 1820), BLUED, 7110 + k, 0.45) + outline(rect(x, 900, x + 150, 1820), 4, 7120 + k, INK)
    inner += stroke([(-100, 880), (1500, 880)], 16, 7130, GOD)
    inner += scatter_ticks(7131, (-100, -100, 1500, 870), 140, 10, 3, 1.57, BLUED, 0.55)
    E.append(clipped(wall, inner, 7100))
    # tall arched window (warm daylight)
    win = [(1060, 1300), (1060, 420), (1200, 280), (1340, 420), (1340, 1300)]
    E.append(shape(win, CR, 7140, 9))
    E.append(fill([(1070, 1290), (1070, 430), (1150, 360), (1100, 1290)], GO, 7141, 0.6))
    for x in (1153, 1246): E.append(stroke([(x, 300), (x, 1298)], 8, 7142 + x))
    for y in (560, 800, 1040): E.append(stroke([(1062, y), (1338, y)], 8, 7150 + y))
    SHARP[0] = False
    # city banner: white with a red diagonal band
    SHARP[0] = True
    bn = [(380, 160), (760, 160), (760, 640), (570, 720), (380, 640)]
    E.append(shape(bn, CR, 7160, 8))
    E.append(clipped(bn, fill([(380, 600), (720, 160), (800, 160), (460, 720)], RD, 7161) + fill(rect(380, 160, 470, 720), CRD, 7162), 7160))
    SHARP[0] = False
    E.append(stroke([(340, 150), (800, 150)], 14, 7163, GOD))
    # floor boards
    fl = rect(-100, 1820, 1500, 2400)
    E.append(fill(fl, GOD, 7170))
    E.append(clipped(fl, "".join(stroke([(-100, 1840 + i * (30 + i * 8)), (1500, 1840 + i * (30 + i * 8))], 4, 7171 + i, INK, op=0.6) for i in range(12))
                     + fill([(-100, 1820), (700, 1820), (400, 2400), (-100, 2400)], BLUED, 7190, 0.45)
                     + scatter_ticks(7191, (-100, 1830, 1500, 2400), 50, 30, 3, 0.02, GO, 0.8), 7170))
    return wrap("".join(E))


def ch_mid():
    """Long council table with a red cloth, papers, quill, candle (glint)."""
    E = []
    SHARP[0] = True
    top = [(-100, 1640), (900, 1640), (960, 1700), (-100, 1700)]
    cloth = [(-100, 1690), (960, 1690), (980, 2010), (-100, 2010)]
    E.append(shape(cloth, RD, 7200, 8))
    E.append(clipped(cloth, fill([(500, 1680), (1000, 1680), (1000, 2020), (600, 2020)], RDD, 7201) + scatter_ticks(7202, (-100, 1700, 980, 2000), 40, 12, 3, 1.57, RDD, 0.8), 7200))
    E.append(shape(top, RDD, 7203, 8))
    for k, (x, y, a) in enumerate([(100, 1600, -0.05), (300, 1606, 0.08), (560, 1600, -0.1)]):
        pg = [(x - 70, y - 30), (x + 70, y - 34), (x + 74, y + 30), (x - 66, y + 34)]
        E.append(shape(pg, CR, 7210 + k, 5, parts=2))
        for r in range(4): E.append(tick(x, y - 16 + r * 12, 0.03, 100, 3, 7220 + k * 10 + r, FINE, 0.7))
    SHARP[0] = False
    E.append(stroke([(640, 1610), (700, 1500), (730, 1440)], 6, 7240))
    E.append(stroke([(700, 1500), (730, 1440), (760, 1400)], 18, 7241, CR, taper=30))
    E.append(shape([(820, 1640), (860, 1640), (856, 1540), (824, 1540)], CR, 7250, 6, parts=2))
    E.append(fill(ellipse_pts(840, 1515, 12, 24, 10, seed=7251), GO, 7251))
    E.append(sparkle(842, 1500, 18, 7252))
    for i in range(6): E.append(stroke([(-80 + i * 170, 2010), (-60 + i * 170, 2050), (-30 + i * 170, 2010)], 6, 7260 + i, GO))
    return wrap("".join(E))


def ch_shaft():
    defs = blur_def("sb", 30)
    return wrap(f'<polygon points="1060,420 1340,420 1100,2300 -100,2300 -100,2000" fill="{GO}" fill-opacity="0.24" filter="url(#sb)"/>', defs)


# ======================================================== HORSE-MARKET SQUARE
def sq_back():
    E = []
    for k, (x0, x1, yb, roof) in enumerate([(-140, 260, 1640, RD), (200, 560, 1620, RDD), (820, 1150, 1620, RD), (1100, 1560, 1640, RDD)]):
        E.append(house(x0, x1, yb, yb - 520, 7400 + k * 600, roof=roof, shade_side="left" if k > 1 else "all", windows=2, lit_side="left" if k > 1 else "right"))
    E.append(cathedral(700, 1600, 0.55, 7350))
    # market stalls with striped awnings
    for k, x in enumerate([60, 1160]):
        aw = [(x - 120, 1500), (x + 120, 1500), (x + 150, 1580), (x - 150, 1580)]
        E.append(shape(aw, CR, 7380 + k, 6))
        E.append(clipped(aw, "".join(fill([(x - 150 + i * 60, 1490), (x - 120 + i * 60, 1490), (x - 90 + i * 60, 1590), (x - 120 + i * 60, 1590)], RD, 7385 + k * 10 + i) for i in range(5)), 7380 + k))
        E.append(stroke([(x - 130, 1580), (x - 130, 1700)], 10, 7395 + k, GOD)); E.append(stroke([(x + 130, 1580), (x + 130, 1700)], 10, 7397 + k, GOD))
        E.append(scatter_dots(7399 + k, (x - 110, 1620, x + 110, 1690), 12, 16, GO))
    fl = [(-100, 1650), (1500, 1650), (1500, 2400), (-100, 2400)]
    E.append(fill(fl, GO, 7390))
    E.append(clipped(fl, scatter_ticks(7391, (-100, 1660, 1500, 2400), 120, 22, 4, 0.05, GOD, 0.8)
                     + scatter_dots(7392, (-100, 1660, 1500, 2400), 50, 6, GOD, 0.7)
                     + fill([(800, 1650), (1500, 1650), (1500, 2400), (1150, 2400)], BLUED, 7393, 0.3), 7390))
    E.append(stroke([(-100, 1652), (1500, 1650)], 6, 7394, FINE))
    return wrap("".join(E))


def sq_fg():
    """A row of onlookers' backs (hats and shoulders) along the bottom edge."""
    E = []
    rng = random.Random(7500)
    for i in range(9):
        x = -60 + i * 190 + rng.uniform(-30, 30); y = 2240 + rng.uniform(-40, 30)
        c = [BLUED, RDD, GOD, INK][i % 4]
        sh = [(x - 150, 2400), (x - 120, y + 60), (x, y + 30), (x + 120, y + 60), (x + 150, 2400)]
        E.append(shape(sh, c, 7501 + i, 8))
        hd = ellipse_pts(x, y - 20, 70, 80, 12, seed=7520 + i, lump=0.05)
        E.append(shape(hd, SKD, 7520 + i, 7))
        hat = [(x - 80, y - 40), (x - 60, y - 110), (x + 60, y - 110), (x + 82, y - 40)]
        E.append(shape(hat, [RD, BLUE, CRD, GO][i % 4], 7540 + i, 7))
    return wrap("".join(E))


# ======================================================== HILL ROAD AT DUSK
def hl_sky():
    E = [fill(rect(-100, -100, 1500, 2400), DUSK, 7600, jit=0)]
    E.append(fill(rect(-100, 700, 1500, 2400), DUSKL, 7601, 0.9, jit=0))
    E.append(fill(rect(-100, 1150, 1500, 2400), CR, 7602, 0.7, jit=0))
    E.append(cloud(300, 500, 0.9, 7610, DUSKL, DUSK)); E.append(cloud(1100, 820, 0.7, 7630, DUSKL, DUSK))
    return wrap("".join(E))


def hl_back():
    E = []
    hill = [(-100, 1400), (200, 1200), (520, 1000), (760, 960), (1000, 1080), (1300, 1250), (1500, 1300), (1500, 2400), (-100, 2400)]
    E.append(fill(hill, BLUE, 7700))
    E.append(clipped(hill, fill([(760, 950), (1600, 1200), (1600, 2400), (900, 2400)], BLUED, 7701)
                     + scatter_ticks(7702, region_sampler(hill), 120, 14, 3, 1.4, BLUED, 0.7), 7700))
    E.append(outline(hill, 7, 7703, parts=4))
    # tiny chapel on the hilltop (the shrine)
    SHARP[0] = True
    cx = 740
    ch = rect(cx - 60, 860, cx + 60, 970)
    E.append(shape(ch, CR, 7710, 6)); E.append(fill(rect(cx, 860, cx + 60, 970), CRD, 7711))
    E.append(shape([(cx - 76, 866), (cx, 790), (cx + 76, 866)], RD, 7712, 6))
    E.append(shape(rect(cx + 20, 760, cx + 50, 866), CR, 7713, 5)); E.append(shape([(cx + 14, 764), (cx + 35, 720), (cx + 56, 764)], RD, 7714, 5))
    E.append(fill(rect(cx - 16, 910, cx + 10, 970), GO, 7715))
    SHARP[0] = False
    E.append(sparkle(cx - 3, 925, 14, 7716, CR))
    for k, (x, y) in enumerate([(380, 1120), (520, 1050), (1050, 1110), (1200, 1210)]):   # trees
        E.append(shape(ellipse_pts(x, y - 40, 40, 60, 10, seed=7720 + k, lump=0.15), BLUED, 7720 + k, 5, parts=2))
    return wrap("".join(E))


def hl_mid():
    E = []
    gr = [(-100, 1600), (400, 1560), (900, 1580), (1500, 1620), (1500, 2400), (-100, 2400)]
    E.append(fill(gr, GOD, 7800))
    road = [(500, 1580), (760, 1580), (1500, 2100), (1500, 2400), (-100, 2400), (-100, 2150)]
    inn = fill(road, CRD, 7801) + scatter_dots(7802, region_sampler(road), 60, 5, GOD, 0.8)
    inn += scatter_ticks(7803, (-100, 1600, 1500, 2400), 90, 26, 4, -1.4, GO, 0.8)
    inn += fill([(-100, 1590), (600, 1590), (200, 2400), (-100, 2400)], BLUED, 7804, 0.35)
    E.append(clipped(gr, inn, 7800))
    E.append(outline(gr, 7, 7805, parts=3))
    return wrap("".join(E))


def hl_fg():
    E = []
    for i in range(14):
        x = -80 + i * 115
        E.append(stroke([(x, 2400), (x + 20, 2230 - (i % 3) * 40), (x + 50, 2180 - (i % 2) * 50)], 16, 7900 + i, GOD if i % 2 else BLUED, taper=40))
        E.append(stroke([(x + 30, 2400), (x + 10, 2260), (x - 30, 2230)], 12, 7920 + i, GO, taper=30))
    return wrap("".join(E))
