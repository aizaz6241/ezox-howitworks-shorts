"""Original caricature: 'the Count' — a 1920s Paris con man (historical type, Victor Lustig).
Signature: tall top hat, long hooked nose, pencil moustache, huge lumpy jowled head on a thin body.
All coordinates in 2x 'char units'."""
import math, random
from kit import *

LW = 8      # lead line width at 2x (~4.5 px at output)
FW = 5      # fine strokes


# ---------------------------------------------------------------- hands
def hand_grip(cx, cy, s=1.0, lit=True, seed=0, ring=False, flip=False):
    """Hand gripping an edge: palm mass + 4 padded fingers curling over, thumb, short nails, knuckle ticks."""
    f = -1 if flip else 1
    base = SK if lit else SKD
    sh = SKD if lit else COBD
    X = lambda x: cx + f * x * s
    Y = lambda y: cy + y * s
    E = []
    palm = [(X(-40), Y(-10)), (X(-10), Y(-48)), (X(40), Y(-44)), (X(58), Y(0)), (X(48), Y(48)), (X(0), Y(62)), (X(-38), Y(40))]
    E.append(shape(palm, base, seed, LW * 0.85))
    E.append(fill([(X(-38), Y(30)), (X(0), Y(55)), (X(45), Y(40)), (X(10), Y(66))], sh, seed + 1, 0.9))
    # fingers (4 padded sausages)
    for i in range(4):
        fx = -26 + i * 21
        fy = 46 + abs(i - 1.5) * 4
        fin = [(X(fx - 11), Y(fy - 30)), (X(fx + 10), Y(fy - 32)), (X(fx + 12), Y(fy)), (X(fx + 8), Y(fy + 18)),
               (X(fx), Y(fy + 24)), (X(fx - 9), Y(fy + 18)), (X(fx - 12), Y(fy))]
        E.append(shape(fin, base, seed + 10 + i, LW * 0.7, parts=2))
        # short dark nail stopping at fingertip
        E.append(fill([(X(fx - 6), Y(fy + 8)), (X(fx + 6), Y(fy + 7)), (X(fx + 5), Y(fy + 17)), (X(fx), Y(fy + 20)), (X(fx - 5), Y(fy + 16))], SKD, seed + 20 + i))
        E.append(stroke([(X(fx - 6), Y(fy + 8)), (X(fx + 6), Y(fy + 7))], 3, seed + 30 + i, FINE))
        # knuckle crease ticks
        E.append(tick(X(fx - 2), Y(fy - 8), 0.1, 10, 3, seed + 40 + i, FINE))
        E.append(tick(X(fx + 2), Y(fy - 3), -0.1, 8, 3, seed + 50 + i, FINE))
        if ring and i == 3:
            E.append(shape([(X(fx - 12), Y(fy - 18)), (X(fx + 12), Y(fy - 20)), (X(fx + 12), Y(fy - 10)), (X(fx - 12), Y(fy - 8))], GOLD, seed + 60, 4, parts=1))
            E.append(dot(X(fx + 4), Y(fy - 16), 3, LIL, seed + 61))
    # thumb
    th = [(X(-38), Y(-8)), (X(-60), Y(-38)), (X(-52), Y(-62)), (X(-30), Y(-60)), (X(-14), Y(-30))]
    E.append(shape(th, base, seed + 70, LW * 0.75, parts=2))
    E.append(fill([(X(-58), Y(-50)), (X(-48), Y(-64)), (X(-38), Y(-58)), (X(-48), Y(-48))], SKD, seed + 71))
    # knuckle bumps
    for i in range(3):
        E.append(stroke([(X(-20 + i * 22), Y(-30)), (X(-10 + i * 22), Y(-36)), (X(0 + i * 22), Y(-30))], 3.5, seed + 80 + i, FINE))
    return "".join(E)


def hand_hang(cx, cy, s=1.0, seed=0):
    """Far hand in shade, loosely curled."""
    E = []
    X = lambda x: cx + x * s; Y = lambda y: cy + y * s
    palm = [(X(-30), Y(-40)), (X(28), Y(-42)), (X(36), Y(10)), (X(22), Y(50)), (X(-20), Y(56)), (X(-36), Y(10))]
    E.append(shape(palm, SKD, seed, LW * 0.85))
    for i in range(3):
        fx = -18 + i * 18
        fin = [(X(fx - 9), Y(40)), (X(fx + 9), Y(40)), (X(fx + 8), Y(78)), (X(fx), Y(86)), (X(fx - 8), Y(78))]
        E.append(shape(fin, SKD, seed + 5 + i, LW * 0.65, parts=2))
        E.append(fill([(X(fx - 5), Y(72)), (X(fx + 5), Y(72)), (X(fx + 3), Y(82)), (X(fx - 3), Y(82))], COBD, seed + 9 + i))
        E.append(tick(X(fx), Y(56), 0.05, 9, 3, seed + 15 + i, FINE))
    E.append(shape([(X(30), Y(-10)), (X(50), Y(20)), (X(44), Y(44)), (X(28), Y(30))], SKD, seed + 20, LW * 0.6, parts=2))
    return "".join(E)


# ---------------------------------------------------------------- head
def head(expr="neutral"):
    """Head canvas 1000x1000, neck pivot (480,900). expr: neutral, blink, look, smug"""
    smug = expr == "smug"
    E = []
    ch = 16 if smug else 0  # jaw drop
    H = [(300, 330), (420, 300), (570, 298), (668, 330), (712, 410), (728, 480), (722, 560), (716, 615),
         (722, 655), (716, 705 + ch * .3), (702, 770 + ch), (648, 826 + ch), (565, 852 + ch), (468, 846 + ch * .6),
         (385, 800), (330, 722), (295, 622), (266, 520), (272, 410)]
    # neck
    E.append(shape([(420, 780), (560, 790), (575, 920), (410, 920)], SKD, 3, LW, parts=2))
    E.append(fill(H, SK, 11))
    shade = ""
    shade += fill([(240, 280), (440, 280), (405, 470), (380, 640), (430, 900), (240, 900)], SKD, 12)  # back of head in shade
    shade += fill([(240, 320), (760, 320), (760, 372), (600, 395), (420, 400), (240, 385)], SKD, 13)  # brim shadow
    shade += fill([(430, 790 + ch), (560, 812 + ch), (680, 790 + ch), (700, 900), (430, 900)], SKD, 14)  # under-chin
    shade += fill([(590, 560), (640, 548), (690, 575), (665, 600), (610, 598)], SKL, 15)  # cheekbone light
    shade += fill([(620, 760 + ch), (672, 750 + ch), (690, 782 + ch), (650, 800 + ch)], SKL, 16)  # chin light
    # stubble + pores
    shade += scatter_ticks(17, region_sampler([(420, 700), (700, 690), (690, 820), (470, 840)]), 70, 9, 3, 1.3, FINE, 0.8)
    shade += scatter_dots(18, region_sampler([(560, 530), (700, 530), (690, 620), (560, 620)]), 14, 2.4, FINE, 0.6)
    shade += scatter_dots(19, region_sampler([(330, 600), (420, 560), (430, 740), (360, 720)]), 10, 2.2, FINE, 0.5)
    E.append(clipped(H, shade, 11))
    E.append(outline(H, LW, 21, parts=4))
    # ear
    ear = [(312, 548), (356, 540), (374, 592), (362, 650), (332, 672), (302, 644), (296, 592)]
    E.append(shape(ear, SKD, 22, LW, parts=2))
    E.append(stroke([(350, 560), (330, 575), (328, 610), (345, 640)], 5, 23, FINE))
    E.append(fill([(330, 590), (350, 585), (352, 620), (336, 630)], COBD, 24, 0.5))
    # slicked hair at the side, barbed edge, lamp sheen
    hair = [(272, 380), (365, 342), (430, 350), (392, 400), (352, 470), (338, 540), (318, 568), (300, 540), (276, 470)]
    E.append(fill(hair, INK, 25))
    for i in range(6):
        E.append(tick(300 + i * 8, 470 + i * 15, 2.0, 18, 4, 26 + i, INK))
    for i in range(4):
        E.append(stroke([(330 + i * 14, 380 + i * 6), (318 + i * 12, 430 + i * 10), (312 + i * 9, 480 + i * 10)], 3.5, 30 + i, COB, op=0.9))
    # folds: age as structure
    E.append(stroke([(652, 636), (612, 680), (598, 730), (606, 770)], 6, 40, FINE))       # nose-to-jowl
    E.append(stroke([(640, 660), (622, 690)], 4, 41, FINE, op=0.8))
    E.append(stroke([(420, 720), (452, 780), (500, 826)], 6, 42, FINE))                    # jowl
    E.append(stroke([(552, 818 + ch), (610, 812 + ch), (652, 796 + ch)], 5, 43, FINE))     # second chin crease
    E.append(stroke([(470, 600), (452, 650), (450, 700)], 4, 44, FINE, op=0.7))            # cheek mass
    # eyes
    E.append(eye(572, 500, 30, 16, expr, 50, near=True))
    E.append(eye(690, 497, 17, 12, expr, 60, near=False))
    # crow's feet + stacked bags
    for i in range(3):
        E.append(tick(528, 492 + i * 11, 3.0 + i * 0.25, 16, 3.5, 70 + i, FINE))
    for k, (dy, op) in enumerate([(26, 1), (40, 0.8)]):
        E.append(stroke([(546, 500 + dy), (572, 506 + dy + 4), (604, 498 + dy)], 4.5, 74 + k, FINE, op=op))
        E.append(stroke([(676, 500 + dy * .8), (692, 505 + dy * .8), (706, 499 + dy * .8)], 3.5, 76 + k, FINE, op=op))
    # brows
    if smug:
        E.append(stroke([(526, 448), (560, 420), (612, 436)], 15, 80))
        E.append(stroke([(664, 448), (690, 458), (716, 452)], 12, 81))
    elif expr == "look":
        E.append(stroke([(528, 454), (568, 442), (612, 452)], 15, 80))
        E.append(stroke([(664, 452), (690, 446), (716, 452)], 12, 81))
    else:
        E.append(stroke([(528, 456), (568, 448), (612, 454)], 15, 80))
        E.append(stroke([(664, 452), (690, 450), (716, 456)], 12, 81))
    # nose — long hook, bulbous tip
    nose = [(628, 452), (652, 520), (700, 574), (766, 598), (778, 626), (748, 648), (702, 642), (662, 650), (624, 628)]
    E.append(fill(nose, SK, 90))
    E.append(clipped(nose, fill([(600, 615), (790, 620), (790, 700), (600, 700)], SKD, 91)
                     + fill([(735, 598), (765, 600), (770, 618), (745, 616)], SKL, 92)
                     + fill([(640, 470), (652, 468), (672, 540), (660, 545)], SKL, 93)
                     + scatter_dots(94, (690, 590, 760, 630), 8, 2.3, FINE, 0.7), 90))
    E.append(stroke([(626, 455), (650, 520), (698, 574), (764, 596), (780, 624), (752, 648), (710, 644)], LW, 95))
    E.append(stroke([(664, 650), (640, 646), (628, 630)], 6, 96))
    E.append(fill(ellipse_pts(715, 632, 13, 7, 10, -0.2, 97), INK, 97))
    E.append(stroke([(690, 620), (702, 610), (722, 612)], 4, 98, FINE))
    # mouth + moustache
    E.append(mouth(expr, ch))
    my = -8 if smug else 0
    must = [(586, 664 + my * 1.6), (620, 655), (660, 652), (700, 652), (740, 642 + my), (752, 630 + my * 1.6), (742, 650 + my), (700, 662), (660, 663), (620, 666)]
    E.append(fill(must, INK, 99, jit=0.6))
    for i in range(7):  # barbed edge
        E.append(tick(600 + i * 21, 668 - (i > 4) * 6, 1.4, 9, 3, 100 + i, INK))
    # hat — tall topper, lamp rim light from the right
    crown = [(318, 330), (336, 70), (480, 52), (638, 62), (660, 326)]
    E.append(shape(crown, INK, 110, LW))
    E.append(fill([(612, 72), (636, 66), (657, 320), (632, 322)], SK, 111, 0.85))
    E.append(fill([(330, 82), (350, 78), (345, 320), (328, 322)], COB, 112, 0.6))
    E.append(shape([(326, 258), (654, 252), (660, 320), (322, 326)], RED, 113, LW * 0.8))
    for i in range(10):
        E.append(tick(346 + i * 31, 290, 1.57, 22, 3.5, 114 + i, FINE))
    brim = [(222, 348), (330, 316), (500, 310), (680, 320), (762, 344), (705, 366), (500, 356), (300, 366)]
    E.append(shape(brim, INK, 125, LW))
    E.append(stroke([(560, 350), (680, 352), (748, 345)], 6, 126, SK))
    return "".join(E)


def eye(cx, cy, rx, ry, expr, seed, near=True):
    E = []
    white = ellipse_pts(cx, cy, rx, ry, 14, seed=seed)
    if expr == "blink":
        E.append(fill(white, SK, seed))
        E.append(stroke([(cx - rx, cy - 1), (cx, cy + ry * 0.5), (cx + rx, cy - 1)], 9 if near else 7, seed + 1))
        for i in range(3):
            E.append(tick(cx - rx * 0.5 + i * rx * 0.5, cy + ry * 0.7, 1.9, 9, 3, seed + 2 + i))
        E.append(stroke([(cx - rx, cy - ry * .9), (cx, cy - ry * 1.4), (cx + rx, cy - ry * .9)], 4, seed + 6, FINE))
        return "".join(E)
    lid = {"neutral": 0.15, "look": 0.2, "smug": 0.55}[expr]
    px = {"neutral": 4, "look": -rx * 0.55, "smug": 3}[expr]
    E.append(fill(white, LIL, seed))
    E.append(clipped(white, dot(cx + px, cy + 2, ry * 0.62, INK, seed + 3)
                     + dot(cx + px + 2, cy - 2, 2.2, LIL, seed + 4), seed))
    # hooded upper lid (skin) covering the top of the eye
    ly = cy - ry + 2 * ry * lid
    lidp = [(cx - rx - 6, cy - ry - 14), (cx + rx + 6, cy - ry - 14), (cx + rx + 4, ly - 2), (cx, ly + ry * 0.15), (cx - rx - 4, ly)]
    E.append(fill(lidp, SKD, seed + 5))
    # thick lash line along the lid edge
    E.append(stroke([(cx - rx - 4, ly + 1), (cx, ly + ry * 0.2), (cx + rx + 3, ly - 1)], 9 if near else 7, seed + 6))
    E.append(stroke([(cx - rx, ly - ry * 0.7), (cx, ly - ry * 0.75), (cx + rx, ly - ry * 0.8)], 3.5, seed + 7, FINE))
    E.append(stroke([(cx - rx * 0.8, cy + ry * 0.95), (cx + rx * 0.7, cy + ry * 0.9)], 3, seed + 8, FINE))
    return "".join(E)


def mouth(expr, ch):
    E = []
    if expr != "smug":
        E.append(stroke([(606, 692), (640, 690), (680, 688), (708, 680)], 7, 200))
        E.append(stroke([(704, 684), (714, 676)], 4, 201))
        E.append(stroke([(628, 712), (660, 716), (688, 710)], 4, 202, FINE))
        return "".join(E)
    # smug grin: lip rim, dark interior, gums, teeth one by one, tongue
    outer = [(588, 676), (630, 690), (684, 690), (728, 664), (722, 700), (694, 728 + ch * .6), (642, 738 + ch * .6), (604, 716)]
    inner = [(600, 682), (634, 694), (684, 694), (718, 674), (712, 700), (690, 720 + ch * .6), (644, 728 + ch * .6), (610, 712)]
    E.append(fill(outer, SKD, 210))
    E.append(fill(inner, "#3a0f0a", 211))
    inn = ""
    inn += fill([(590, 676), (730, 664), (730, 692), (590, 694)], RED, 212)  # gums
    for i in range(6):  # upper teeth
        x = 612 + i * 18
        y = 690 - i * 2.6
        inn += shape([(x, y - 4), (x + 16, y - 6), (x + 15, y + 12), (x + 8, y + 15), (x + 1, y + 12)], LIL, 213 + i, 3, FINE, 1)
    inn += fill([(630, 716 + ch * .6), (700, 706 + ch * .6), (700, 740), (630, 740)], RED, 220)  # tongue
    for i in range(4):  # lower teeth
        x = 640 + i * 16
        y = 712 + ch * .5 - i * 3
        inn += shape([(x, y), (x + 14, y - 2), (x + 13, y - 13), (x + 1, y - 12)], LILD, 221 + i, 3, FINE, 1)
    E.append(clipped(inner, inn, 211))
    E.append(outline(outer, 7, 230, parts=2))
    E.append(stroke([(580, 668), (592, 680)], 5, 231))
    E.append(stroke([(722, 656), (734, 666)], 5, 232))
    return "".join(E)


# ---------------------------------------------------------------- body
def body():
    """Body canvas 1200x2000, feet pivot (560,1960), neck at (500,330)."""
    E = []
    # legs with pinstripes
    far_leg = [(470, 1180), (560, 1180), (556, 1884), (490, 1884)]
    near_leg = [(556, 1170), (662, 1170), (672, 1884), (590, 1888)]
    E.append(shape(far_leg, COBD, 300, LW))
    E.append(shape(near_leg, COB, 301, LW))
    E.append(clipped(near_leg, fill([(540, 1150), (600, 1150), (612, 1900), (540, 1900)], COBD, 302), 301))
    for k, (x0, x1) in enumerate([(500, 540), (600, 640)]):
        for j in range(3):
            x = x0 + j * (x1 - x0) / 2
            for i in range(16):
                E.append(tick(x + i * 0.6, 1210 + i * 42, 1.57, 16, 2.5, 310 + k * 100 + j * 20 + i, FINE, 0.8))
    E.append(shape([(462, 1872), (560, 1872), (602, 1920), (594, 1952), (456, 1952)], INK, 303, LW))
    E.append(shape([(584, 1870), (676, 1868), (742, 1912), (738, 1956), (578, 1956)], INK, 304, LW))
    E.append(stroke([(680, 1888), (724, 1910)], 6, 305, SK))
    E.append(dot(716, 1906, 4, LIL, 306))
    # far arm (in shade)
    far_arm = [(352, 400), (430, 420), (420, 800), (408, 1000), (344, 1004), (332, 780)]
    E.append(shape(far_arm, COBD, 320, LW))
    E.append(shape([(336, 980), (410, 976), (414, 1012), (334, 1016)], LILD, 321, 6, parts=2))
    E.append(hand_hang(374, 1050, 1.0, 322))
    # frock coat
    coat = [(345, 380), (440, 335), (560, 335), (690, 360), (722, 430), (706, 700), (690, 842), (742, 1150),
            (760, 1290), (640, 1262), (560, 1242), (470, 1270), (360, 1300), (396, 1120), (420, 852), (372, 640)]
    E.append(fill(coat, COB, 330))
    sh = fill([(300, 300), (470, 300), (446, 760), (420, 1360), (300, 1360)], COBD, 331)
    sh += fill([(560, 1080), (770, 1240), (770, 1320), (560, 1320)], COBD, 332)
    sh += fill([(700, 380), (730, 380), (722, 700), (700, 700)], SKD, 333, 0.55)  # lamp rim
    # wool texture: short dash rows
    sh += scatter_ticks(334, region_sampler(coat), 120, 10, 3, 0.9, FINE, 0.55)
    E.append(clipped(coat, sh, 330))
    E.append(outline(coat, LW, 335, parts=5))
    E.append(stroke([(560, 1242), (566, 1080), (580, 900)], 6, 336))  # coat split
    # shirt front, lapels, cravat, collar
    E.append(shape([(486, 340), (560, 346), (606, 342), (588, 520), (560, 640), (520, 520)], LIL, 340, 6))
    E.append(shape([(470, 340), (500, 345), (536, 560), (562, 690), (520, 610), (470, 450)], COBD, 341, 7))
    E.append(shape([(612, 342), (640, 350), (630, 470), (566, 690), (590, 560)], COBD, 342, 7))
    E.append(shape([(498, 346), (560, 352), (602, 344), (578, 398), (546, 424), (514, 398)], RED, 343, 7))
    E.append(scatter_dots(344, (510, 356, 590, 410), 9, 3.5, GOLD))  # brocade dots on cravat
    E.append(dot(548, 380, 7, GOLD, 345))
    # watch chain + buttons + sparkle
    E.append(stroke([(538, 760), (566, 784), (600, 790), (640, 772)], 9, 350, GOLD))
    for i in range(6):
        E.append(tick(546 + i * 17, 774 + (i % 3) * 5, 0.3, 8, 3, 351 + i, FINE))
    for i, y in enumerate([720, 830, 930]):
        E.append(shape(ellipse_pts(586 - i * 3, y, 9, 8, 8, seed=360 + i), GOLD, 360 + i, 4, parts=1))
    return "".join(E)


def sparkle(cx, cy, r, seed, color=LIL):
    pts = []
    for i in range(8):
        a = math.pi / 4 * i
        rr = r if i % 2 == 0 else r * 0.22
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return fill(pts, color, seed, jit=0.2)


def arm_low():
    E = []
    sl = [(650, 382), (722, 402), (762, 600), (792, 820), (742, 850), (700, 620)]
    E.append(fill(sl, COB, 400))
    E.append(clipped(sl, fill([(735, 380), (800, 380), (800, 860), (770, 860)], SKD, 401, 0.6)
                     + fill([(640, 380), (690, 380), (730, 860), (690, 860)], COBD, 402)
                     + scatter_ticks(403, region_sampler(sl), 30, 10, 3, 1.1, FINE, 0.5), 400))
    E.append(outline(sl, LW, 404, parts=2))
    E.append(shape([(736, 830), (796, 812), (806, 846), (742, 864)], LIL, 405, 6, parts=2))
    # rolled deed
    E.append(shape([(706, 880), (870, 852), (880, 892), (716, 922)], LIL, 406, 7))
    E.append(shape(ellipse_pts(874, 872, 10, 20, 10, 0.2, 407), LILD, 407, 5, parts=1))
    E.append(stroke([(730, 892), (860, 868)], 3, 408, FINE))
    E.append(dot(800, 896, 10, RED, 409))
    E.append(hand_grip(790, 880, 0.95, True, 410, ring=True))
    return "".join(E)


def arm_up():
    E = []
    up = [(650, 382), (724, 404), (850, 548), (812, 600)]
    fo = [(812, 600), (850, 548), (920, 440), (876, 420)]
    for k, p in enumerate([up, fo]):
        E.append(fill(p, COB, 420 + k))
        E.append(clipped(p, fill([(820, 300), (960, 300), (960, 640), (840, 640)], SKD, 422 + k, 0.55)
                         + scatter_ticks(424 + k, region_sampler(p), 18, 10, 3, 0.6, FINE, 0.5), 420 + k))
        E.append(outline(p, LW, 426 + k, parts=2))
    E.append(shape([(866, 420), (924, 434), (918, 462), (860, 450)], LIL, 430, 6, parts=2))
    # the deed: 'sale of the Eiffel Tower for scrap'
    sheet = [(838, 54), (1112, 86), (1094, 428), (818, 400)]
    SHARP[0] = True
    E.append(shape(sheet, LIL, 431, LW))
    E.append(clipped(sheet, fill([(1000, 40), (1130, 40), (1130, 440), (960, 440)], LILD, 432)
                     + scatter_dots(433, (830, 60, 1110, 420), 26, 2, FINE, 0.35), 431))
    SHARP[0] = False
    # tower drawn on the deed
    tx, ty = 930, 120
    E.append(stroke([(tx, ty), (tx - 22, ty + 140), (tx - 56, ty + 250)], 4, 434, FINE))
    E.append(stroke([(tx, ty), (tx + 22, ty + 140), (tx + 56, ty + 250)], 4, 435, FINE))
    E.append(stroke([(tx - 30, ty + 160), (tx + 30, ty + 160)], 4, 436, FINE))
    E.append(stroke([(tx - 14, ty + 90), (tx + 14, ty + 90)], 3.5, 437, FINE))
    E.append(stroke([(tx - 28, ty + 250), (tx, ty + 205), (tx + 28, ty + 250)], 3.5, 438, FINE))
    for i in range(6):
        E.append(tick(tx + (i % 2 * 2 - 1) * (6 + i * 3), ty + 40 + i * 30, 0.8 * (i % 2 * 2 - 1), 14, 2.5, 439 + i, FINE))
    # text lines as ticks + seal + stamp 'VENDU'
    for r in range(5):
        y = 150 + r * 34 + 6
        for c in range(5):
            E.append(tick(1005 + c * 16 + r * 1.2, y + c * 0.8, 0.06, 12, 3, 450 + r * 10 + c, FINE, 0.85))
    E.append(shape(ellipse_pts(1040, 350, 28, 26, 12, seed=470, lump=0.12), RED, 470, 6, parts=2))
    E.append(stroke([(1028, 346), (1052, 354)], 4, 471, "#6e1410"))
    E.append(hand_grip(870, 402, 0.95, True, 480, ring=True))
    E.append(sparkle(1088, 112, 22, 490))
    return "".join(E)


# ---------------------------------------------------------------- props / life
def bird(wing):
    a = -0.55 if wing else 0.45
    E = [stroke([(0, 0), (-26, 22 * a - 6), (-50, 14 * a + 2)], 7, 500),
         stroke([(0, 0), (26, 22 * a - 6), (50, 14 * a + 2)], 7, 501),
         dot(0, 2, 5, INK, 502)]
    return svg(120, 80, f'<g transform="translate(60,40)">{"".join(E)}</g>')


def smoke_puff(seed):
    pts = ellipse_pts(60, 50, 44, 30, 12, seed=seed, lump=0.18)
    return svg(120, 100, shape(pts, LILD, seed, 5, FINE, 2)
               + fill(ellipse_pts(48, 42, 22, 12, 8, seed=seed + 1), LIL, seed + 1, 0.9))
