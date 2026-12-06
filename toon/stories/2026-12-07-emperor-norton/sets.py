"""Sets for Emperor Norton: newspaper office, San Francisco street (day/night), the wharf + bay, a jail cell.
World units; canvas = world + (100,100), 1600x2500. Ground line y = 1990."""
import math, random
import kit
from kit import stroke, outline, fill, shape, ellipse_pts, dot, tick, scatter_ticks, scatter_dots, region_sampler, clipped, svg, INK, FINE
from cast import PER, PERD, SK, SKD, SKL, CR, CRD, GO, GOD, GR, GRD, sparkle, sack

W, H = 1600, 2500
BRICK = SKD


def wrap(body, defs=""):
    return svg(W, H, f'<g transform="translate(100,100)">{body}</g>', defs)


def planks(x0, y0, x1, y1, seed, base, shade, vertical=False, n=10, rows=None):
    E = [fill([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], base, seed, jit=0.4)]
    rng = random.Random(seed)
    if vertical:
        k = 0
        x = x0
        while x < x1:
            w = rng.uniform(70, 110)
            E.append(stroke([(x, y0), (x + rng.uniform(-3, 3), y1)], 5, seed + 1 + k))
            for j in range(4):
                E.append(tick(x + w * rng.uniform(0.2, 0.8), rng.uniform(y0, y1), 1.57, rng.uniform(20, 50), 3, seed + 100 + k * 5 + j, FINE, 0.7))
            x += w; k += 1
    else:
        y = y0; k = 0
        while y < y1:
            h = (rows or 60) * (1 + k * 0.08)
            E.append(stroke([(x0, y), (x1, y + rng.uniform(-3, 3))], 5, seed + 1 + k))
            xs = x0 + rng.uniform(0, 200)
            while xs < x1:
                E.append(tick(xs, y + h / 2, 1.57, h * 0.8, 3.5, seed + 300 + k * 31 + int(xs), INK, 0.7))
                for j in range(2):
                    E.append(tick(xs + rng.uniform(30, 200), y + h * rng.uniform(0.3, 0.7), 0.02, rng.uniform(20, 50), 3, seed + 600 + k * 41 + int(xs) + j, FINE, 0.6))
                xs += rng.uniform(260, 420)
            y += h; k += 1
    return "".join(E)


def masonry(poly, x0, y0, x1, y1, seed, step=56):
    inner = ""
    rng = random.Random(seed)
    j = 0
    for y in range(int(y0), int(y1), step):
        segx = x0
        while segx < x1:
            ln = rng.uniform(80, 220)
            inner += stroke([(segx, y + rng.uniform(-2, 2)), (segx + ln, y + rng.uniform(-2, 2))], 4.5, seed + j * 30 + int(segx), FINE, op=0.85)
            segx += ln + rng.uniform(15, 40)
        for i in range(int((x1 - x0) / 110) + 1):
            xx = x0 + i * 110 + (j % 2) * 55 + rng.uniform(-6, 6)
            inner += tick(xx, y + step / 2, 1.57, step * 0.8, 4, seed + 800 + j * 20 + i, FINE, 0.8)
        j += 1
    for c in range(3):
        cx, cy = rng.uniform(x0 + 50, x1 - 50), rng.uniform(y0 + 50, y1 - 200)
        pts = [(cx, cy)]
        for s in range(5):
            cx += rng.uniform(-30, 30); cy += rng.uniform(20, 45); pts.append((cx, cy))
        inner += stroke(pts, 4.5, seed + 900 + c, FINE)
        inner += stroke([pts[2], (pts[2][0] + 34, pts[2][1] + 20)], 3.5, seed + 950 + c, FINE)
    return clipped(poly, inner, seed)


# ================================================================ NEWSPAPER OFFICE
def of_back():
    E = []
    wall = [(-100, -100), (1500, -100), (1500, 1820), (-100, 1820)]
    E.append(fill(wall, PER, 10, jit=0))
    E.append(clipped(wall, fill([(-100, -100), (1500, -100), (1500, 200), (-100, 600)], PERD, 11)
                     + scatter_dots(12, (-100, -100, 1500, 1800), 90, 2.4, PERD, 0.6), 10))
    E.append(planks(-100, 1450, 1500, 1820, 13, GRD, GR, vertical=True))
    E.append(stroke([(-100, 1450), (1500, 1450)], 12, 14))
    E.append(stroke([(-100, 1466), (1500, 1466)], 5, 15, GO, op=0.6))
    # window (left): bright day outside, mullions, sill
    win = [(20, 260), (440, 250), (446, 1120), (24, 1130)]
    E.append(shape(win, CR, 20, 10))
    E.append(clipped(win, fill([(20, 700), (450, 640), (450, 1130), (20, 1130)], GO, 21, 0.55)
                     + fill([(20, 820), (120, 760), (220, 800), (320, 730), (450, 790), (450, 900), (20, 900)], PER, 22, 0.35), 20))
    for x in (160, 300):
        E.append(stroke([(x, 254), (x + 2, 1124)], 10, 23 + x))
    for y in (540, 830):
        E.append(stroke([(22, y), (444, y - 4)], 10, 25 + y))
    E.append(shape([(0, 1120), (470, 1112), (480, 1160), (-6, 1168)], GRD, 27, 8))
    # hanging proofs on a string
    E.append(stroke([(500, 220), (900, 260), (1400, 230)], 4, 30))
    for i in range(6):
        x = 560 + i * 140; y = 236 + (i % 3) * 8
        pr = [(x, y), (x + 100, y + 4), (x + 98, y + 150), (x - 2, y + 146)]
        kit.SHARP[0] = True
        E.append(shape(pr, CR, 31 + i, 6))
        pass
        E.append(clipped(pr, "".join(tick(x + 50, y + 40 + r * 24, 0.02, 70, 3, 40 + i * 9 + r, FINE, 0.8) for r in range(4)), 31 + i))
        E.append(stroke([(x + 20, y + 16), (x + 80, y + 16)], 7, 90 + i))
    # wall clock
    ck = ellipse_pts(1180, 560, 80, 80, 18, seed=100)
    E.append(shape(ck, CR, 100, 8))
    E.append(outline(ellipse_pts(1180, 560, 96, 96, 18, seed=101), 12, 101, GOD))
    for i in range(12):
        a = i * math.pi / 6
        E.append(tick(1180 + 64 * math.cos(a), 560 + 64 * math.sin(a), a, 12, 4, 102 + i))
    E.append(stroke([(1180, 560), (1180, 500)], 7, 115)); E.append(stroke([(1180, 560), (1222, 580)], 6, 116))
    E.append(sparkle(1210, 520, 14, 117))
    # type-case cabinet (right)
    cab = [(1020, 760), (1480, 760), (1480, 1450), (1020, 1450)]
    kit.SHARP[0] = True
    E.append(shape(cab, GOD, 120, 9))
    for r in range(6):
        for c in range(4):
            x, y = 1046 + c * 108, 790 + r * 108
            d = [(x, y), (x + 92, y), (x + 92, y + 88), (x, y + 88)]
            E.append(shape(d, GO if (r + c) % 3 else CRD, 130 + r * 4 + c, 5, parts=1))
            E.append(dot(x + 46, y + 44, 7, INK, 160 + r * 4 + c))
    pass
    E.append(clipped(cab, fill([(1020, 760), (1150, 760), (1150, 1460), (1020, 1460)], GRD, 190, 0.45), 120))
    # hand printing press (centre back): iron frame, platen, big lever, a fresh sheet
    E.append(shape([(560, 760), (860, 760), (880, 1800), (540, 1800)], PERD, 200, 9))
    E.append(shape([(600, 820), (820, 820), (830, 1000), (590, 1000)], INK, 201, 8))
    E.append(shape([(520, 1300), (920, 1290), (930, 1380), (512, 1390)], INK, 202, 9))
    E.append(shape([(590, 1000), (830, 1000), (840, 1100), (580, 1100)], GRD, 203, 8))
    E.append(stroke([(830, 1050), (1000, 980), (1020, 900)], 14, 204))
    E.append(shape(ellipse_pts(1020, 892, 22, 22, 10, seed=205), GO, 205, 6, parts=1))
    kit.SHARP[0] = True
    sheet = [(600, 1240), (840, 1236), (850, 1296), (594, 1300)]
    E.append(shape(sheet, CR, 206, 6))
    pass
    E.append(fill([(860, 780), (880, 780), (900, 1800), (880, 1800)], PER, 207, 0.6))
    for i in range(14):
        E.append(tick(570 + (i % 2) * 290, 1420 + i * 26, 0.0, 22, 4, 210 + i, FINE))
    # gas bracket lamp on the wall
    E.append(stroke([(1300, 380), (1360, 380), (1360, 300)], 10, 230, GOD))
    lamp = [(1330, 200), (1390, 200), (1380, 300), (1340, 300)]
    E.append(shape(lamp, GO, 231, 8))
    E.append(fill([(1360, 210), (1384, 210), (1376, 292), (1360, 292)], SKL, 232, 0.8))
    # floor
    fl = [(-100, 1820), (1500, 1820), (1500, 2400), (-100, 2400)]
    E.append(planks(-100, 1820, 1500, 2400, 240, PERD, PER, rows=70))
    E.append(stroke([(-100, 1822), (1500, 1818)], 10, 260))
    return wrap("".join(E))


def of_shaft():
    E = []
    defs = kit.blur_def("sh", 18)
    E.append(f'<path d="M20,260 L440,250 L1250,2400 L360,2400 Z" fill="{GO}" fill-opacity="0.26" filter="url(#sh)"/>')
    E.append(scatter_dots(300, region_sampler([(60, 300), (440, 290), (1100, 2300), (460, 2300)]), 40, 3, CR, 0.7))
    return wrap("".join(E), defs)


def of_desk():
    """Big editor's desk on the right; top at y 1560."""
    E = []
    top = [(560, 1540), (1500, 1530), (1500, 1600), (540, 1610)]
    E.append(shape(top, GO, 400, 10))
    E.append(stroke([(560, 1552), (1490, 1544)], 5, 401, CR, op=0.8))
    fr = [(580, 1600), (1500, 1594), (1500, 2400), (590, 2400)]
    E.append(fill(fr, GOD, 402))
    inner = fill([(560, 1590), (760, 1590), (900, 2420), (560, 2420)], GRD, 403, 0.8)
    for i in range(3):
        y = 1680 + i * 200
        d = [(900, y), (1300, y - 4), (1300, y + 160), (900, y + 164)]
        inner += outline(d, 6, 404 + i) + shape(ellipse_pts(1100, y + 80, 26, 16, 10, seed=410 + i), GO, 410 + i, 5, parts=1)
    for j in range(16):
        inner += tick(620 + j * 55, 1650 + (j * 97) % 700, 1.57, 40, 3, 420 + j, FINE, 0.7)
    E.append(clipped(fr, inner, 402))
    E.append(outline(fr, 9, 440, parts=3))
    # papers, inkwell + quill, spike
    kit.SHARP[0] = True
    for i in range(4):
        p = [(1180 + i * 6, 1500 - i * 12), (1400 + i * 4, 1496 - i * 12), (1404, 1536 - i * 12), (1176, 1540 - i * 12)]
        E.append(shape(p, CR if i % 2 else CRD, 450 + i, 5, parts=1))
    pass
    E.append(shape([(760, 1480), (840, 1480), (850, 1540), (750, 1540)], INK, 460, 6))
    E.append(stroke([(800, 1480), (760, 1320), (730, 1260)], 8, 461, CR))
    for i in range(6):
        E.append(tick(770 - i * 6, 1420 - i * 26, 2.0, 22, 3, 462 + i, CRD))
    E.append(stroke([(1450, 1530), (1452, 1360)], 6, 470))
    for i in range(4):
        E.append(shape([(1410, 1500 - i * 30), (1490, 1494 - i * 30), (1488, 1512 - i * 30), (1410, 1518 - i * 30)], CR, 471 + i, 4, parts=1))
    E.append(sparkle(800, 1488, 16, 480))
    return wrap("".join(E))


# ================================================================ STREET (San Francisco, 1860s)
def st_sky():
    E = [fill([(-100, -100), (1500, -100), (1500, 2400), (-100, 2400)], CR, 1, jit=0)]
    for i, (y, op) in enumerate([(300, 0.25), (520, 0.18), (760, 0.3)]):
        E.append(fill([(-100, y), (300, y - 30), (700, y + 10), (1100, y - 20), (1500, y + 10), (1500, y + 90), (-100, y + 100)], PER, 2 + i, op))
    for i in range(5):
        x, y = 100 + i * 300, 200 + (i % 3) * 120
        E.append(stroke([(x, y), (x + 120, y - 6), (x + 220, y + 4)], 4, 10 + i, PER, op=0.6))
    return wrap("".join(E))


def st_back():
    """Hills of San Francisco with tiny houses; a sliver of bay with masts on the left."""
    E = []
    hill = [(-100, 1100), (100, 960), (300, 900), (520, 980), (760, 860), (1000, 920), (1250, 840), (1500, 940), (1500, 1500), (-100, 1500)]
    E.append(fill(hill, PER, 50))
    E.append(clipped(hill, fill([(-100, 1100), (1500, 1000), (1500, 1500), (-100, 1500)], PERD, 51, 0.6), 50))
    E.append(outline(hill, 6, 52, PERD, parts=4))
    rng = random.Random(53)
    for i in range(46):
        x = rng.uniform(-80, 1480); y = 960 + rng.uniform(0, 380) + 50 * math.sin(x / 300)
        w = rng.uniform(26, 44)
        hs = [(x, y), (x + w, y), (x + w, y - w * 0.8), (x + w / 2, y - w * 1.3), (x, y - w * 0.8)]
        E.append(fill(hs, CR if i % 3 else CRD, 60 + i))
        E.append(fill([(x + w / 2, y), (x + w, y), (x + w, y - w * 0.8), (x + w / 2, y - w * 1.3)], CRD, 120 + i, 0.8))
        E.append(dot(x + w * 0.3, y - w * 0.4, 3, INK, 180 + i, 0.8))
    for i in range(4):
        x = 40 + i * 70
        E.append(stroke([(x, 1420), (x + 4, 1180 - i * 20)], 5, 240 + i, PERD))
        E.append(stroke([(x - 30, 1260), (x + 34, 1256)], 4, 250 + i, PERD))
    return wrap("".join(E))


def _building(E, x0, x1, top, base, body, shade, seed, sign=None, brick=False, awning=None):
    kit.SHARP[0] = True
    face = [(x0, top), (x1, top), (x1, base), (x0, base)]
    E.append(fill(face, body, seed))
    inner = fill([(x0 - 10, top - 10), (x0 + (x1 - x0) * 0.25, top - 10), (x0 + (x1 - x0) * 0.6, base + 10), (x0 - 10, base + 10)], shade, seed + 1, 0.85)
    if brick:
        rng = random.Random(seed)
        for j, y in enumerate(range(int(top) + 30, int(base), 34)):
            inner += stroke([(x0, y), (x1, y + rng.uniform(-2, 2))], 3, seed + 10 + j, FINE, op=0.7)
            for i in range(int((x1 - x0) / 70) + 1):
                inner += tick(x0 + i * 70 + (j % 2) * 35, y + 17, 1.57, 26, 3, seed + 400 + j * 20 + i, FINE, 0.7)
    else:
        for i in range(int((x1 - x0) / 34)):
            inner += stroke([(x0 + i * 34, top), (x0 + i * 34 + 2, base)], 2.5, seed + 10 + i, FINE, op=0.55)
    E.append(clipped(face, inner, seed))
    E.append(outline(face, 8, seed + 2))
    pass
    # false-front cornice
    E.append(shape([(x0 - 20, top - 30), (x1 + 20, top - 30), (x1 + 20, top + 10), (x0 - 20, top + 10)], shade, seed + 3, 7, parts=2))
    # windows: two rows
    for r in range(2):
        for c in range(int((x1 - x0) // 130)):
            wx = x0 + 40 + c * 130; wy = top + 130 + r * 240
            if wy + 160 > base - 280: continue
            w = [(wx, wy), (wx + 76, wy), (wx + 76, wy + 150), (wx, wy + 150)]
            kit.SHARP[0] = True
            E.append(shape(w, PERD, seed + 20 + r * 10 + c, 6))
            pass
            E.append(fill([(wx + 6, wy + 6), (wx + 40, wy + 6), (wx + 6, wy + 80)], CR, seed + 40 + r * 10 + c, 0.5))
            E.append(stroke([(wx + 38, wy), (wx + 38, wy + 150)], 5, seed + 60 + r * 10 + c))
            E.append(stroke([(wx - 10, wy + 156), (wx + 86, wy + 156)], 9, seed + 70 + r * 10 + c, CR))
    # shopfront at street level: door + big window
    d = [(x0 + 40, base - 260), (x0 + 140, base - 260), (x0 + 140, base), (x0 + 40, base)]
    E.append(shape(d, GRD, seed + 80, 7))
    E.append(dot(x0 + 124, base - 120, 7, GO, seed + 81))
    sw = [(x0 + 170, base - 240), (x1 - 40, base - 240), (x1 - 40, base - 40), (x0 + 170, base - 40)]
    if x1 - x0 > 300:
        E.append(shape(sw, PERD, seed + 82, 7))
        E.append(fill([(x0 + 180, base - 230), (x0 + 300, base - 230), (x0 + 190, base - 60)], CR, seed + 83, 0.45))
    if sign:
        sg = [(x0 + 30, top + 30), (x1 - 30, top + 30), (x1 - 30, top + 100), (x0 + 30, top + 100)]
        E.append(shape(sg, CR, seed + 90, 7))
        E.append(f'<text x="{(x0 + x1) / 2:.0f}" y="{top + 86:.0f}" font-family="Bitter" font-weight="900" font-size="54" fill="{INK}" text-anchor="middle">{sign}</text>')
    if awning:
        aw = [(x0 + 10, base - 300), (x1 - 10, base - 300), (x1 + 20, base - 220), (x0 - 20, base - 220)]
        E.append(shape(aw, awning, seed + 95, 7))
        for i in range(int((x1 - x0) / 60)):
            E.append(stroke([(x0 + 20 + i * 60, base - 296), (x0 + 6 + i * 62, base - 224)], 14, seed + 96 + i, CR, op=0.8))


def st_mid():
    E = []
    base = 1760
    specs = [(-100, 300, 520, CR, CRD, "HOTEL", False, GR), (300, 640, 640, BRICK, "#8f3324", "BANK", True, None),
             (640, 1000, 460, GO, GOD, "DRY GOODS", False, PER), (1000, 1300, 580, GR, GRD, None, False, None),
             (1300, 1600, 500, CR, CRD, "GROCER", False, GO)]
    for k, (x0, x1, top, b, s, sign, brick, aw) in enumerate(specs):
        _building(E, x0, x1, top, base, b, s, 1000 + k * 200, sign, brick, aw)
    # boardwalk + street
    E.append(planks(-100, 1760, 1500, 1850, 2000, GOD, GO, vertical=True))
    E.append(stroke([(-100, 1850), (1500, 1846)], 9, 2100))
    st = [(-100, 1850), (1500, 1850), (1500, 2400), (-100, 2400)]
    E.append(fill(st, CRD, 2101))
    inner = fill([(-100, 1850), (500, 1850), (200, 2400), (-100, 2400)], PER, 2102, 0.55)
    inner += scatter_ticks(2103, (-100, 1870, 1500, 2400), 120, 26, 3.5, 0.05, FINE, 0.6)
    inner += scatter_dots(2104, (-100, 1870, 1500, 2400), 60, 4, GOD, 0.8)
    for k, y in enumerate([2050, 2250]):
        inner += stroke([(-100, y), (500, y + 10), (1000, y - 6), (1500, y + 4)], 4, 2110 + k, GOD, op=0.8)
    E.append(clipped(st, inner, 2101))
    return wrap("".join(E))


def st_fg():
    E = []
    post = [(1262, 1000), (1292, 1000), (1304, 2400), (1250, 2400)]
    E.append(shape(post, INK, 2200, 9))
    E.append(fill([(1280, 1010), (1292, 1010), (1300, 2380), (1286, 2380)], PER, 2201, 0.7))
    lamp = [(1220, 830), (1334, 830), (1312, 990), (1242, 990)]
    E.append(shape(lamp, CR, 2202, 9))
    E.append(fill([(1280, 840), (1326, 840), (1308, 980), (1280, 980)], GO, 2203, 0.6))
    E.append(stroke([(1277, 832), (1277, 988)], 6, 2204))
    E.append(shape([(1206, 832), (1277, 760), (1350, 832)], INK, 2205, 9))
    E.append(shape([(1236, 990), (1318, 990), (1306, 1030), (1248, 1030)], INK, 2206, 8))
    E.append(shape([(1228, 2160), (1326, 2160), (1336, 2220), (1218, 2220)], INK, 2207, 8))
    # barrel + hitching post (left)
    br = [(-60, 2000), (140, 2000), (160, 2150), (140, 2400), (-60, 2400), (-80, 2150)]
    E.append(shape(br, GOD, 2210, 9))
    E.append(clipped(br, fill([(-100, 1990), (20, 1990), (10, 2420), (-100, 2420)], GRD, 2211, 0.8)
                     + "".join(stroke([(-90, y), (170, y)], 12, 2212 + i, INK) for i, y in enumerate([2060, 2260])), 2210))
    return wrap("".join(E))


# ================================================================ WHARF + BAY
def wh_sky():
    E = [fill([(-100, -100), (1500, -100), (1500, 2400), (-100, 2400)], CR, 3000, jit=0)]
    E.append(fill([(-100, 700), (400, 660), (900, 700), (1500, 650), (1500, 1100), (-100, 1100)], PER, 3001, 0.28))
    E.append(fill([(-100, 880), (500, 840), (1000, 880), (1500, 850), (1500, 1100), (-100, 1100)], PER, 3002, 0.25))
    E.append(fill(ellipse_pts(1150, 330, 90, 90, 18, seed=3003), CR, 3003))
    E.append(outline(ellipse_pts(1150, 330, 90, 90, 18, seed=3003), 6, 3004, GO))
    for i in range(12):
        a = i * math.pi / 6
        E.append(tick(1150 + 140 * math.cos(a), 330 + 140 * math.sin(a), a, 40, 7, 3010 + i, GO))
    return wrap("".join(E))


def wh_back():
    """Bay water + far Oakland hills; the bridge sprite is drawn over this layer."""
    E = []
    hill = [(-100, 1150), (200, 1060), (420, 1100), (700, 1020), (1000, 1080), (1250, 1010), (1500, 1060), (1500, 1220), (-100, 1220)]
    E.append(fill(hill, GR, 3100))
    E.append(clipped(hill, fill([(-100, 1100), (1500, 1060), (1500, 1220), (-100, 1220)], GRD, 3101, 0.7)
                     + scatter_dots(3102, (-100, 1030, 1500, 1200), 40, 4, CR, 0.7), 3100))
    E.append(outline(hill, 5, 3103, GRD, parts=4))
    water = [(-100, 1200), (1500, 1200), (1500, 2400), (-100, 2400)]
    E.append(fill(water, PER, 3110))
    inner = fill([(-100, 1200), (1500, 1200), (1500, 1260), (-100, 1290)], PERD, 3111, 0.6)
    rng = random.Random(3112)
    for i in range(110):
        y = rng.uniform(1220, 1800)
        x = rng.uniform(-100, 1500)
        ln = 20 + (y - 1200) * 0.08
        inner += tick(x, y, 0.0, ln, 3 + (y - 1200) * 0.006, 3200 + i, CR if i % 3 else PERD, 0.8)
    E.append(clipped(water, inner, 3110))
    return wrap("".join(E))


def wh_mid():
    """Wharf deck (y > 1700), pilings, a docked clipper on the right, sacks of rice stacked on the left."""
    E = []
    # docked ship hull + masts behind the wharf edge
    for k, (mx, mt) in enumerate([(1000, 200), (1300, 260)]):
        E.append(stroke([(mx, 1700), (mx, mt)], 16, 3300 + k))
        for j in range(3):
            y = mt + 100 + j * 260
            E.append(stroke([(mx - 160 + j * 20, y), (mx + 160 - j * 20, y + 6)], 10, 3310 + k * 5 + j))
            E.append(shape([(mx - 150 + j * 20, y + 6), (mx + 150 - j * 20, y + 12), (mx + 120 - j * 20, y + 44), (mx - 120 + j * 20, y + 40)], CR, 3320 + k * 5 + j, 6, parts=2))
    E.append(stroke([(860, 1500), (1000, 220), (1300, 280), (1500, 900)], 3, 3340, FINE))
    hull = [(780, 1420), (1500, 1400), (1500, 1720), (840, 1720)]
    E.append(shape(hull, INK, 3341, 10))
    E.append(stroke([(800, 1460), (1500, 1446)], 14, 3342, GO))
    E.append(fill([(1150, 1410), (1500, 1400), (1500, 1720), (1200, 1720)], GRD, 3343, 0.6))
    for i in range(6):
        E.append(dot(900 + i * 100, 1540, 13, CR, 3344 + i))
    for i in range(6):
        x = 860 + i * 100; y = 1380 - (i % 2) * 30
        sk = [(x - 50, y + 40), (x - 38, y - 30), (x + 38, y - 32), (x + 52, y + 40)]
        E.append(shape(sk, CR, 3360 + i, 6, parts=2))
        E.append(stroke([(x - 18, y - 8), (x + 18, y - 10)], 4, 3370 + i, GR))
    # wharf deck
    E.append(planks(-100, 1700, 1500, 2400, 3400, GOD, GO, rows=64))
    E.append(clipped([(-100, 1700), (1500, 1700), (1500, 2400), (-100, 2400)],
                     fill([(-100, 1700), (500, 1700), (100, 2400), (-100, 2400)], GRD, 3401, 0.5), 3402))
    E.append(stroke([(-100, 1702), (1500, 1698)], 12, 3403))
    for i in range(8):
        x = -60 + i * 210
        E.append(shape([(x, 1640), (x + 44, 1640), (x + 44, 1712), (x, 1712)], GOD, 3410 + i, 7, parts=2))
    # rice sacks stacked left
    rng = random.Random(3420)
    for r, (y, n) in enumerate([(1760, 4), (1650, 3), (1540, 2)]):
        for i in range(n):
            x = -80 + i * 150 + r * 75
            sk = [(x, y + 160), (x + 10, y + 20), (x + 70, y), (x + 140, y + 20), (x + 150, y + 160)]
            E.append(shape(sk, CR, 3430 + r * 10 + i, 7))
            E.append(clipped(sk, fill([(x - 10, y), (x + 40, y), (x + 40, y + 170), (x - 10, y + 170)], CRD, 3460 + r * 10 + i)
                             + scatter_ticks(3490 + r * 10 + i, (x, y, x + 150, y + 160), 14, 10, 3, 0.05, FINE, 0.5), 3430 + r * 10 + i))
            E.append(stroke([(x + 40, y + 90), (x + 110, y + 88)], 6, 3520 + r * 10 + i, GR, op=0.8))
    return wrap("".join(E))


def wh_fg():
    E = []
    bol = [(1240, 2160), (1360, 2160), (1376, 2400), (1224, 2400)]
    E.append(shape(bol, INK, 3600, 9))
    E.append(shape(ellipse_pts(1300, 2160, 76, 26, 14, seed=3601), INK, 3601, 7, parts=2))
    E.append(fill([(1320, 2170), (1360, 2170), (1370, 2400), (1330, 2400)], PER, 3602, 0.5))
    for i in range(4):
        E.append(outline(ellipse_pts(1300, 2250 + i * 26, 100 - i * 4, 22, 14, seed=3610 + i), 9, 3610 + i, GO))
    return wrap("".join(E))


# ================================================================ JAIL CELL
def ce_back():
    E = []
    wall = [(-100, -100), (1500, -100), (1500, 1820), (-100, 1820)]
    E.append(fill(wall, PERD, 4000, jit=0))
    E.append(masonry(wall, -100, -100, 1500, 1820, 4001, 70))
    win = [(560, 320), (860, 320), (860, 640), (560, 640)]
    kit.SHARP[0] = True
    E.append(shape(win, CR, 4010, 10))
    pass
    E.append(fill([(570, 500), (850, 470), (850, 630), (570, 630)], GO, 4011, 0.5))
    for i in range(4):
        E.append(stroke([(600 + i * 70, 322), (600 + i * 70, 638)], 14, 4012 + i))
    defs = kit.blur_def("cs", 16)
    E.append(f'<path d="M560,330 L860,330 L1260,2400 L760,2400 Z" fill="{GO}" fill-opacity="0.22" filter="url(#cs)"/>')
    bench = [(-100, 1500), (420, 1500), (420, 1560), (-100, 1560)]
    E.append(shape(bench, GOD, 4020, 8))
    E.append(shape([(20, 1560), (60, 1560), (60, 1820), (20, 1820)], GRD, 4021, 6, parts=2))
    E.append(shape([(340, 1560), (380, 1560), (380, 1820), (340, 1820)], GRD, 4022, 6, parts=2))
    fl = [(-100, 1820), (1500, 1820), (1500, 2400), (-100, 2400)]
    E.append(fill(fl, PER, 4030))
    E.append(masonry(fl, -100, 1820, 1500, 2400, 4031, 90))
    E.append(stroke([(-100, 1822), (1500, 1818)], 10, 4040))
    return wrap("".join(E), defs)


def ce_bars():
    E = []
    for i in range(14):
        x = -60 + i * 110
        if 430 < x < 990: continue
        E.append(shape([(x - 16, -100), (x + 16, -100), (x + 16, 2400), (x - 16, 2400)], "#262a52", 4100 + i, 7, parts=2))
        E.append(stroke([(x + 6, -90), (x + 6, 2390)], 4, 4120 + i, PER, op=0.6))
    for y in (300, 1300):
        E.append(shape([(-100, y), (430, y), (430, y + 40), (-100, y + 40)], INK, 4140 + y, 6))
        E.append(shape([(990, y), (1500, y), (1500, y + 40), (990, y + 40)], INK, 4150 + y, 6))
    return wrap("".join(E))
