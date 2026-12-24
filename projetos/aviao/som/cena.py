# som/cena.py : sound of the closet on the plane. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((66, 6, .4), (264, 4, .3), (274, 4, .3), (282, 4, .3), (780, 9, .6), (838, 7, .5), (1277, 7, .5), (1326, 6, .4))
CAM = -15
def cabine(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 60, 420) + .30 * pf(branco(d, sem + 1), 700, 2600) + .10 * norm(np.sin(2 * np.pi * 110 * t) + .6 * np.sin(2 * np.pi * 165.5 * t)) * 3)
def fora(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 90, 900) * (.8 + .2 * np.sin(2 * np.pi * .3 * t)) + .35 * np.sin(2 * np.pi * 96 * t) * (1 + .3 * np.sin(2 * np.pi * 1.1 * t)))
def ding(f=(1047, 831), d=1.1): t = T(d); return norm(sum(np.where(t >= a, np.sin(2 * np.pi * h * (t - a)) * np.exp(-np.clip(t - a, 0, 9) / .32) + .3 * np.sin(4 * np.pi * h * (t - a)) * np.exp(-np.clip(t - a, 0, 9) / .12), 0) for a, h in ((0, f[0]), (.20, f[1]))))
def bip(f=1500, d=.09): t = T(d); return norm(np.sin(2 * np.pi * f * t) * np.minimum(1, t / .004) * np.clip((d - t) / .02, 0, 1))
def ronca(d=1.0, sem=0):
    t = T(d); f = 58 + 16 * np.sin(np.pi * t / d); y = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (.6 + .4 * np.sin(2 * np.pi * 23 * t)); return norm(pf(y + .5 * branco(d, sem), 120, 1300) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.4)
def assopro(d=.7, sem=0): t = T(d); return norm(pf(branco(d, sem), 900, 4200) * np.sin(np.pi * t / d) ** 2)
def trinco(sem=0): return norm(clique(.12, 1500, 8000, .006, sem) + .7 * modos(.12, [(620, 1, .03), (1480, .6, .02)], sem))
def tosse(d=.3): return norm(pf(branco(d, 5), 300, 2400) * np.exp(-T(d) / .06))
def efeitos(X):
    X.amb(cabine(15., 1), 0, 440, -28, .3); X.amb(cabine(16., 3), 488, 970, -28); X.amb(cabine(6., 5), 1365, 1532, -28)
    # A1: steps, numbers, the door
    [X(passo(i, 170), q, -19, .5 - .035 * i) for i, q in enumerate(range(0, 58, 5))]; [X(pop(360 + 80 * i, 900 + 160 * i), q, -15, .1) for i, q in enumerate((3, 17, 31, 46))]; X(gemido(.35, 170, 1.3, 2), 57, -21, .2); X(baque(.5, 66, 3), 66, -7, .15); X(trinco(1), 68, -12, .15)
    # B1: cold, snoring neighbour, 15 hours, blanket
    [X(ronca(.8, i), q, -24, -.5) for i, q in enumerate((100, 134, 170, 204))]; [X(crepita(.3, 60, i), q, -25, .1) for i, q in enumerate((112, 146, 180))]; X(baque(.5, 58, 4), 153, -12); X(tinido(1200, .4), 153, -21); X(pop(420, 1150), 200, -14, .2); X(brilho_(), 202, -22, .2)
    # C1: call button
    X(norm(zunido(.25, 400, 1100)), 219, -22); X(trinco(2), 229, -13, .1); X(ding(), 231, -8, .1); X(assopro(.6, 3), 251, -24)
    # D1: knocks, keypad
    [X(madeira(210 + 8 * i, .2, i), q, -6, .1) for i, q in enumerate((264, 273, 282))]; X(trinco(4), 300, -13, .1); X(trinco(5), 306, -13, .1); [X(bip(1350 + 90 * i), 322 + 5 * i, -16, .4) for i in range(4)]; X(grasnido(.4, 130, 2), 343, -15, .4); X(norm(zunido(.4, 1200, 400)), 348, -22)
    # E1, F1, G1
    X(pop(380, 980), 404, -14, .3); X(norm(pf(branco(1.0, 7), 200, 1500) * np.exp(-T(1.0) / .45)), 412, -20, .3)
    X.amb(fora(2.8, 9), 428, 498, -17); [X(assobio_cai(.6, 1500 + 120 * i, 700, i), 437 + 7 * i, -21, -.5 + .33 * i) for i in range(4)]; [X(lona(i), 442 + 7 * i, -14, -.5 + .33 * i) for i in range(4)]
    X(boing(.45, 230), 497, -17, .3); X(pop(300, 800), 508, -13, -.3); [X(estalo(700, 260, .07), q, -13, -.3) for q in (514, 522, 530)]; X(risada(.5, 6, 330), 534, -19, .4)
    # H1: laugh, then snoring from above
    X(risada(.8, 3, 190), 538, -13, .1); [X(ronca(1.0, 10 + i), q, g, .1, -8) for i, (q, g) in enumerate(((572, -9), (603, -8)))]; X(assopro(.5, 5), 594, -20, .1, -8)
    # I1: ticks, no handle
    [X(pop(520 + 70 * i, 1300 + 150 * i), q, -14, -.4 + .15 * i) for i, q in enumerate((648, 656, 664, 672))]; X(norm(zunido(.4, 500, 1600)), 684, -18, .1); X(baque(.5, 60, 6), 690, -10); X(tinido(880, .5), 690, -19)
    [X(ronca(.8, 20 + i), q, -18, .1, -8) for i, q in enumerate((640, 716))]
    # J1: a crack ... silence ... bang
    X(trinco(7), 744, -10, .1); X(gemido(.6, 150, 1.5, 7, .5), 745, -13, .1); X(gemido(.5, 185, 1.5, 9, .5), 757, -13, .1); X(pancada(140, .9, .8, 4), 780, -7, .1); X(baque(.5, 60, 8), 780, -8, .1); X(boing(.6, 170), 800, -14, .1); X(espanto(.7, 4, 14), 801, -20); X(norm(zunido(.6, 700, 2000)), 814, -14); X(assobio_cai(.45, 1300, 500), 824, -19); X(baque(.5, 55, 9), 838, -7, .1); X(norm(zunido(.3, 300, 900)), 846, -21); X(brilho_(), 864, -23)
    # K1: dinner, then half of them vanish
    X.amb(norm(gente_(2.7, 14, 3)), 880, 962, -30); [X(tinido(1900 + 300 * (i % 3), .25, i), q, -23, .2 * (-1) ** i) for i, q in enumerate((890, 902, 911, 923))]; [X(estalo(900, 240, .12), q, -10, p) for q, p in ((935, -.2), (944, .3))]; X(norm(zunido(.4, 1500, 400)), 936, -18); X(pop(420, 1000), 950, -17)
    # L1, M1, N1: the plane cut open
    X.amb(fora(5.6, 11), 958, 1126, -21, .5); X(norm(passa(1.4, .8, 200, 1100, .8, 6)), 975, -18); [X(ronca(.8, 30 + i), q, -20, .1, -8) for i, q in enumerate((994, 1018))]; X(norm(rolar(1.1, 5, (80, 700))), 1034, -11); X(gemido(.8, 90, .8, 6), 1036, -17); X(baque(.6, 48, 11), 1066, -9); X(brilho_(), 1080, -17); X(pop(380, 1000), 1098, -13)
    X.amb(cabine(9., 13), 1112, 1376, -29); [X(madeira(330 + 14 * i, .12, i), q, -17, .4 - .05 * i) for i, q in enumerate(range(1122, 1172, 6))]; [X(pop(330 + 60 * i, 800 + 100 * i), 1172 + i * 3, -14, -.5 + .14 * i) for i in range(8)]; X(tinido(980, .5), 1222, -18, .2); X(pop(420, 1100), 1224, -14, .2); [X(ronca(.8, 40 + i), q, -23, .1) for i, q in enumerate((1200, 1246))]
    X(trinco(9), 1275, -10, .2); X(baque(.5, 62, 13), 1277, -7, .2); X(assobio_cai(.7, 1500, 420, 3), 1290, -16, .1); X(norm(zunido(.4, 600, 1800)), 1302, -17); X(pancada(170, .6, .7, 6), 1312, -14, .1); X(baque(.5, 55, 15), 1326, -8, .1); X(baque(.5, 58, 16), 1341, -12); X(tinido(1100, .4), 1341, -20)
    # O1, P1
    X(norm(capim(.4, 3)), 1366, -20); X(norm(capim(.6, 4)), 1411, -16); X(brilho_(), 1416, -15); [X(ronca(.7, 50 + i), q, -24, -.4) for i, q in enumerate((1424, 1446))]; X(tosse(), 1467, -20, -.4); X(norm(zunido(.25, 500, 1200)), 1469, -21, -.3); X(gemido(.5, 160, .8, 4), 1466, -23, .3)
    X(norm(capim(.5, 6)), 1507, -18); [X(passo(i, 170), q, -20, .6 - .03 * i) for i, q in enumerate(range(1506, 1531, 5))]
def lona(sem=0): d = .3; t = T(d); return norm(pf(branco(d, sem), 120, 1800) * np.exp(-t / .05) + .8 * np.sin(2 * np.pi * 90 * t) * np.exp(-t / .06))
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', pizz, i + .5, c[1:], .3, .8, g=-16 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g)
    def furtivo(b0, b1, AC, g=0.):
        """tiptoe: plucked bass and off-beat pizzicato"""
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); (m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2), t('perc', ganza, i + .5, None, None, .5, g=-27 + g))
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['C3 E4 G4 C5', 'A2 E4 A4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4']
    furtivo(2, 6, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'])
    base(6, 14, MAI, .8, False, .5); m.mel('sopro', assobio, 6, 'E5:.5! G5:.5 E5:1 C5:.5 D5:.5 E5:1! A4:.5 C5:.5 E5:1 D5:.5 B4:.5 C5:1', g=-18, pan=.15, rev=-10)
    furtivo(14, 25, ['A2 E4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4'], 1.); m.mel('sopro', fagote, 17.5, 'A3:.5! C4:.5 E4:.5 C4:.5 D4:.5! F4:.5 E4:1 -:.5 B3:.5 C4:.5 G#3:.5 A3:1!', g=-15)
    base(25, 29, ['A2 E4 A4 C5', 'D2 F4 A4 D5'], .9, True, 0.); m.mel('sopro', fagote, 25.5, 'E4:.5! D4:.5 C4:.5 B3:.5 A3:.5! C4:.5 E4:.5', g=-16); base(29, 33, MAI, 1., True, 1.); m.mel('sopro', metal_, 29, 'G4:.5! C5:.5 E5:1! D5:.5 C5:.5 G5:1!', g=-17, pan=.1); base(33, 35, ['E2 E4 G#4 B4'], .9, True, 0.)
    base(35, 38, MAI, .7, False, 0.); m.mel('cordas', arco, 38.6, 'A3+E4:1.6 G#3+D4:1.6', g=-20)
    furtivo(42, 49, ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4'], 1.); m.mel('cel', celesta, 43, 'A5:.5! C6:.5 E6:.5 A6:.5 G#6:1! E6:.5 D6:.5 B5:1', g=-16); m.rufo(738, 778, g=-22, pas=3.4)
    base(53, 58, ['C3 E4 G4 C5', 'G2 F4 G4 B4'], 1., True, 1.); m.mel('sopro', metal_, 52, 'C5:.5! E5:.5 G5:1! E5:.5 G5:.5 C6:1!', g=-16, pan=.1)
    base(59, 64, ['F2 F4 A4 C5', 'G2 F4 G4 B4'], .9, True, .5); m.mel('sopro', assobio, 59, 'A5:.5! G5:.5 F5:.5 A5:.5 G5:1!', g=-18, pan=.15, rev=-10)
    m.mel('cordas', arco, 64, 'F3+C4+A4:3 G3+D4+B4:2', g=-17); m.rufo(1010, 1064, g=-23, pas=3.); base(69, 75, ['C3 E4 G4 C5', 'F2 F4 A4 C5', 'G2 G4 B4 D5'], 1.1, True, 1.5); m.mel('sopro', metal_, 71, 'C5:.5! E5:.5 G5:1! C6:1! B5:.5 G5:.5', g=-15, pan=.1)
    base(75, 85, MAI, 1., True, 1.); m.mel('sopro', assobio, 75, 'E5:.5! G5:.5 C6:.5 G5:.5 A5:.5! C6:.5 E6:1! D6:.5 C6:.5 A5:.5 F5:.5 G5:1!', g=-18, pan=.15, rev=-10); m.mel('cel', celesta, 81, 'G5:.5! B5:.5 D6:.5 G6:.5 F6:1!', g=-16)
    base(88, 91, ['F2 F4 A4 C5', 'G2 F4 G4 B4'], 1., True, 1.); m.mel('sopro', fagote, 88.4, 'C4:.5! E4:.5 G4:.5 E4:.5 C4:1!', g=-15)
    base(94, 99, ['C3 E4 G4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4'], .8, False, .5); m.mel('sopro', assobio, 94, 'E5:.5! G5:.5 C6:1! A5:.5 G5:.5 E5:1', g=-18, pan=.15, rev=-10); furtivo(99, 102, ['E2 E4 G#4 B4'], 1.)
    m.mudo = [(0, 26), (340, 347), (572, 622), (774, 800), (1372, 1398), (1514, 1532)]
    return m
