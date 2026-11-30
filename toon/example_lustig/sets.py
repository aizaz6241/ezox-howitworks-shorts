"""Paris embankment at night, 1925. World units; canvas = world + (100,100), 1600x2500."""
import math, random
from kit import *

W, H = 1600, 2500


def wrap(body, defs=""):
    return svg(W, H, f'<g transform="translate(100,100)">{body}</g>', defs)


def sky():
    E = [fill([(-100, -100), (1500, -100), (1500, 2400), (-100, 2400)], COB, 1, jit=0)]
    defs = blur_def("halo", 40)
    E.append(f'<circle cx="330" cy="330" r="170" fill="{LIL}" fill-opacity="0.22" filter="url(#halo)"/>')
    E.append(shape(ellipse_pts(330, 330, 82, 80, 18, seed=2, lump=0.03), LIL, 2, 7))
    E.append(fill([(285, 300), (310, 290), (318, 320), (296, 330)], LILD, 3, 0.7))
    E.append(fill([(350, 370), (372, 362), (378, 384), (356, 390)], LILD, 4, 0.6))
    rng = random.Random(5)
    for i in range(46):
        x, y = rng.uniform(-80, 1480), rng.uniform(-80, 1150)
        if (x - 330) ** 2 + (y - 330) ** 2 < 200 ** 2:
            continue
        r = rng.uniform(3, 7)
        E.append(tick(x, y, 0, r * 2, 2.5, 10 + i * 2, LIL, 0.8))
        E.append(tick(x, y, 1.57, r * 2, 2.5, 11 + i * 2, LIL, 0.8))
    return wrap("".join(E), defs)


def back():
    """Eiffel Tower + rooftops. Lit faces salmon, shadow cobalt, hard diagonal split."""
    E = []
    # Tower
    tx, top, base = 300, 430, 1560
    leg = lambda s: [(tx + s * 8, top + 40), (tx + s * 40, top + 520), (tx + s * 120, top + 870),
                     (tx + s * 250, base), (tx + s * 170, base), (tx + s * 70, top + 900), (tx + s * 12, top + 560)]
    body = [(tx - 8, top), (tx + 8, top), (tx + 40, top + 520), (tx + 120, top + 870), (tx + 250, base),
            (tx + 170, base), (tx + 60, top + 950), (tx, top + 930), (tx - 60, top + 950), (tx - 170, base),
            (tx - 250, base), (tx - 120, top + 870), (tx - 40, top + 520)]
    E.append(fill(body, COBD, 20))
    arch = [(tx - 150, base + 2), (tx - 90, top + 1010), (tx, top + 960), (tx + 90, top + 1010), (tx + 150, base + 2)]
    E.append(fill(arch, COB, 21))
    E.append(clipped(body, fill([(tx + 4, top - 10), (tx + 300, top - 10), (tx + 300, base)], SKD, 22, 0.85), 20))
    for s in (-1, 1):
        E.append(stroke(leg(s)[:4], 7, 23 + s))
    E.append(stroke([(tx - 8, top), (tx - 40, top + 520), (tx - 120, top + 870), (tx - 250, base)], 7, 25))
    # platforms
    for k, (y, hw) in enumerate([(top + 520, 60), (top + 870, 140)]):
        p = [(tx - hw, y - 14), (tx + hw, y - 14), (tx + hw + 10, y + 12), (tx - hw - 10, y + 12)]
        E.append(shape(p, COBD, 30 + k, 6))
        E.append(fill([(tx, y - 12), (tx + hw, y - 12), (tx + hw + 8, y + 10), (tx, y + 10)], SKD, 32 + k, 0.9))
    # lattice as rows of small X ticks
    rng = random.Random(40)
    mp = region_sampler(body)
    for i in range(130):
        x, y = mp(rng)
        E.append(tick(x, y, 0.8, 16, 2.5, 100 + i, COB, 0.9))
        E.append(tick(x, y, -0.8, 16, 2.5, 400 + i, COB, 0.9))
    E.append(stroke([(tx, top - 70), (tx, top + 10)], 6, 41))
    E.append(fill(ellipse_pts(tx, top - 76, 10, 10, 8, seed=42), GOLD, 42))
    # rooftops (mansards) with chimneys and lit windows
    rng = random.Random(50)
    x = -100
    k = 0
    while x < 1500:
        w = rng.uniform(170, 260)
        h0 = rng.uniform(1300, 1420)
        roof = [(x, 1720), (x, h0 + 70), (x + 30, h0), (x + w - 30, h0), (x + w, h0 + 70), (x + w, 1720)]
        E.append(fill(roof, COBD if k % 2 else "#22357f", 60 + k))
        E.append(clipped(roof, fill([(x + w * 0.45, h0 - 10), (x + w + 10, h0 - 10), (x + w + 10, 1720), (x + w * 0.85, 1720)], SKD, 61 + k, 0.8), 60 + k))
        E.append(outline(roof, 6, 62 + k, parts=2))
        for c in range(rng.randint(1, 2)):
            cx = x + rng.uniform(40, w - 70)
            ch = [(cx, h0 - 70), (cx + 34, h0 - 70), (cx + 34, h0 + 4), (cx, h0 + 4)]
            E.append(shape(ch, COBD, 70 + k * 3 + c, 5, parts=2))
            E.append(fill([(cx + 18, h0 - 70), (cx + 34, h0 - 70), (cx + 34, h0), (cx + 18, h0)], SKD, 71 + k * 3 + c, 0.9))
        for r in range(2):
            for cc in range(int(w // 70)):
                if rng.random() < 0.55:
                    wx, wy = x + 30 + cc * 70, h0 + 110 + r * 120
                    win = [(wx, wy), (wx + 30, wy), (wx + 30, wy + 46), (wx, wy + 46)]
                    E.append(shape(win, GOLD if rng.random() < 0.7 else SKD, 90 + k * 20 + r * 5 + cc, 4, parts=1))
        x += w - 4
        k += 1
    # tall smoking chimney stack (emitter at 653,1236)
    stack = [(60, 1240), (106, 1240), (110, 1440), (56, 1440)]
    E.append(shape(stack, COBD, 180, 6, parts=2))
    E.append(fill([(84, 1242), (106, 1242), (110, 1438), (84, 1438)], SKD, 181, 0.9))
    E.append(shape([(50, 1228), (116, 1228), (116, 1246), (50, 1246)], COBD, 182, 5, parts=1))
    return wrap("".join(E))


def mid():
    """Stone building on the right (lamp-lit), river parapet on the left, cobbled street."""
    E = []
    # parapet
    par = [(-100, 1660), (900, 1650), (900, 1870), (-100, 1870)]
    E.append(fill(par, COB, 200))
    E.append(clipped(par, fill([(-100, 1650), (900, 1650), (900, 1690), (-100, 1700)], SKD, 201)
                     + "".join(stroke([(-100 + i * 110 + (j % 2) * 55, 1700 + j * 56), (-100 + i * 110 + (j % 2) * 55, 1750 + j * 56)], 4, 202 + i * 3 + j, FINE)
                               for i in range(10) for j in range(3))
                     + "".join(stroke([(-100, 1700 + j * 56), (900, 1696 + j * 56)], 4, 240 + j, FINE) for j in range(4)), 200))
    E.append(outline(par, 7, 250, parts=3))
    # building
    bld = [(880, 560), (1500, 520), (1500, 1900), (880, 1900)]
    E.append(fill(bld, SK, 260))
    inner = fill([(860, 500), (1520, 500), (1520, 640), (860, 1240)], COB, 261)  # hard diagonal shadow
    # masonry: broken course lines, offset joints, branching cracks
    rng = random.Random(262)
    for j in range(24):
        y = 600 + j * 56
        segx = 880
        while segx < 1500:
            ln = rng.uniform(80, 220)
            inner += stroke([(segx, y + rng.uniform(-2, 2)), (segx + ln, y + rng.uniform(-2, 2))], 4.5, 300 + j * 30 + int(segx), FINE, op=0.85)
            segx += ln + rng.uniform(15, 40)
        for i in range(6):
            xx = 900 + (i * 110 + (j % 2) * 55) + rng.uniform(-6, 6)
            inner += tick(xx, y + 28, 1.57, 44, 4, 800 + j * 10 + i, FINE, 0.8)
    for c in range(3):
        cx, cy = rng.uniform(950, 1400), rng.uniform(1300, 1800)
        pts = [(cx, cy)]
        for s in range(5):
            cx += rng.uniform(-30, 30); cy += rng.uniform(20, 45)
            pts.append((cx, cy))
        inner += stroke(pts, 4.5, 900 + c, FINE)
        inner += stroke([pts[2], (pts[2][0] + 34, pts[2][1] + 20)], 3.5, 950 + c, FINE)
    inner += scatter_dots(960, (880, 560, 1500, 1900), 60, 2.2, FINE, 0.5)
    E.append(clipped(bld, inner, 260))
    E.append(outline(bld, 8, 270, parts=3))
    # lit window with shutters + interior warmth
    win = [(1030, 880), (1210, 876), (1214, 1170), (1032, 1172)]
    E.append(shape(win, GOLD, 280, 8))
    E.append(fill([(1040, 890), (1120, 888), (1060, 1160), (1040, 1160)], SKL, 281, 0.7))
    E.append(stroke([(1121, 880), (1123, 1170)], 7, 282))
    E.append(stroke([(1031, 1025), (1212, 1022)], 7, 283))
    for s, x0 in enumerate([970, 1214]):
        sh = [(x0, 870), (x0 + 56, 870), (x0 + 56, 1180), (x0, 1180)]
        E.append(shape(sh, COBD, 284 + s, 7))
        for i in range(9):
            E.append(stroke([(x0 + 8, 892 + i * 32), (x0 + 48, 900 + i * 32)], 4, 286 + s * 20 + i, INK))
    E.append(shape([(1010, 1170), (1236, 1168), (1244, 1196), (1004, 1198)], LIL, 330, 6, parts=2))
    # street: lit near lamp (salmon), cobalt in shadow, diagonal split; cobbles
    st = [(-100, 1860), (1500, 1860), (1500, 2400), (-100, 2400)]
    E.append(fill(st, COB, 340))
    cob = fill([(520, 1860), (1500, 1860), (1500, 2400), (900, 2400)], SK, 341)
    rng = random.Random(342)
    for r in range(14):
        y = 1880 + r * 38 + r * r * 1.6
        x = -100 + (r % 2) * 30
        while x < 1500:
            w = rng.uniform(40, 70) * (1 + r * 0.05)
            stone = ellipse_pts(x + w / 2, y, w / 2 - 4, 12 + r * 0.9, 10, seed=int(x * 7 + r), lump=0.1)
            cob += stroke(stone[5:10] + [stone[0]], 3.5, int(x * 3 + r * 1000), FINE, op=0.8)
            x += w
    E.append(clipped(st, cob, 340))
    E.append(stroke([(-100, 1862), (1500, 1858)], 7, 343))
    return wrap("".join(E))


def fg():
    """Foreground: gas lamp post on the right, dark kerb strip."""
    E = []
    defs = blur_def("glow", 30)
    post = [(1262, 920), (1290, 920), (1302, 2400), (1250, 2400)]
    E.append(shape(post, COBD, 600, 9))
    E.append(fill([(1250, 920), (1264, 920), (1262, 2400), (1250, 2400)], SKD, 601, 0.8))
    for i in range(5):
        E.append(tick(1276, 1100 + i * 260, 0, 60, 6, 602 + i, INK))
    E.append(shape([(1230, 2080), (1322, 2080), (1334, 2140), (1220, 2140)], COBD, 610, 8))
    E.append(shape([(1236, 900), (1316, 900), (1306, 940), (1246, 940)], COBD, 611, 8))
    lamp = [(1220, 760), (1334, 760), (1312, 900), (1242, 900)]
    E.append(shape(lamp, GOLD, 612, 9))
    E.append(fill([(1280, 770), (1326, 770), (1308, 892), (1280, 892)], SKL, 613, 0.7))
    E.append(stroke([(1277, 762), (1277, 898)], 6, 614))
    E.append(shape([(1206, 762), (1277, 690), (1350, 762)], COBD, 615, 9))
    E.append(shape(ellipse_pts(1277, 680, 14, 14, 8, seed=616), COBD, 616, 6, parts=1))
    kerb = [(-100, 2290), (1500, 2284), (1500, 2400), (-100, 2400)]
    E.append(shape(kerb, COBD, 620, 8))
    E.append(scatter_ticks(621, (-100, 2300, 1500, 2390), 60, 14, 3.5, 0.1, FINE, 0.8))
    return wrap("".join(E), defs)


def lamp_glow():
    defs = blur_def("g2", 46)
    return wrap(f'<circle cx="1277" cy="830" r="190" fill="{GOLD}" fill-opacity="0.35" filter="url(#g2)"/>'
                f'<circle cx="1277" cy="830" r="80" fill="{SKL}" fill-opacity="0.35" filter="url(#g2)"/>', defs)
