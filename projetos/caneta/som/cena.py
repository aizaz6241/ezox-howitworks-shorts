# som/cena.py : sound of the man who whistles with every breath. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((424, 9, .5), (676, 8, .4), (1170, 9, .7), (1737, 7, .5))
CAM = -16
APITO = [(97, 12, .5), (139, 15, .8), (424, 19, 1.5), (547, 13, 1.), (669, 13, 1.), (826, 9, .6), (861, 12, .8), (884, 10, .7), (906, 11, .8), (928, 12, .8), (1100, 8, .5), (1126, 26, 1.4), (1258, 9, .4), (1344, 14, .5), (1452, 14, .3), (1512, 12, .8), (1545, 12, .8), (1574, 12, .8), (1606, 12, .5), (1640, 12, .5), (1674, 12, .6), (1703, 10, .4)]
def fiu(d=.5, f0=1850, f1=2750, sem=0, ervilha=.35, sopro_=.35):
    """whistle through a tiny hole: a thin pure tone that slides up and falls, with breath and a little flutter"""
    t = T(d); u = t / d; f = f0 + (f1 - f0) * np.sin(np.pi * np.clip(u * .92 + .04, 0, 1)) ** .8; f = f * (1 + .010 * np.sin(2 * np.pi * 27 * t) * ervilha * 2); p = 2 * np.pi * np.cumsum(f) / SR; a = np.minimum(1, t / .025) * np.clip((d - t) / .09, 0, 1) * (1 - ervilha * .45 * (1 + np.sin(2 * np.pi * 27 * t)) / 2); return norm((np.sin(p) + .16 * np.sin(2 * p) + .05 * np.sin(3 * p) + sopro_ * pf(branco(d, sem), 1500, 7000) * .5) * a)
def inspira(d=.5, sem=0): t = T(d); return norm(pf(branco(d, sem), 500, 4200) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.6 * (.4 + .6 * t / d))
def late(f=300, d=.20, sem=0):
    """dog bark"""
    t = T(d); g = f * (1.0 + .55 * np.exp(-((t - .035) / .030) ** 2) - .25 * t / d); ph = np.cumsum(g) / SR % 1; x = (2 * ph - 1) + .55 * branco(d, sem)[:len(t)]; y = sum(pf(x, c * .86, c * 1.16) * a for c, a in ((f * 2.1, 1.), (f * 3.6, .9), (f * 6.4, .45), (f * 9., .2))); return norm(y * np.minimum(1, t / .008) * np.exp(-t / (.055 + .02 * (300 / f))))
def ganido(d=.35, f=900, sem=0): t = T(d); g = f * (1 + .5 * np.sin(np.pi * t / d)); return norm(np.sin(2 * np.pi * np.cumsum(g) / SR) * np.sin(np.pi * t / d) ** .8 + .1 * pf(branco(d, sem), 1500, 5000) * np.sin(np.pi * t / d))
def ofega(d=1.2, sem=0): t = T(d); return norm(pf(branco(d, sem), 700, 3600) * np.clip(np.sin(2 * np.pi * 4.6 * t), 0, 1) ** 1.5)
def pata(sem=0): return norm(clique(.06, 1800, 8000, .006, sem) + .5 * passo(sem, 260)[:n(.06)])
def piu(d=.16, f=3200, sem=0): t = T(d); g = f * (1 + .35 * np.sin(np.pi * t / d * 1.5)); return norm(np.sin(2 * np.pi * np.cumsum(g) / SR) * np.sin(np.pi * t / d))
def bipe(f=880): t = T(.14); return np.sin(2 * np.pi * f * t) * np.minimum(1, t / .004) * np.clip((.14 - t) / .03, 0, 1)
def buzina(d=.34): t = T(d); return norm(sum(np.sin(2 * np.pi * f * t) + .5 * np.sin(4 * np.pi * f * t) + .3 * np.sin(6 * np.pi * f * t) for f in (415, 522)) * np.minimum(1, t / .01) * np.clip((d - t) / .04, 0, 1))
def lapis_(d=.12, sem=0): t = T(d); return norm(pf(branco(d, sem), 2600, 8200) * np.sin(np.pi * t / d) * (.6 + .4 * np.sin(2 * np.pi * 70 * t)))
def sala_v(d, sem=0): return norm(pf(branco(d, sem), 90, 420) + .25 * pf(branco(d, sem + 1), 420, 1500))
def rolha(d=.35): t = T(d); return norm(np.sin(2 * np.pi * np.cumsum(260 + 900 * np.minimum(1, t / .05)) / SR) * np.exp(-t / .045) + .8 * clique(d, 500, 6000, .010, 3) + .6 * baque(d, 90, 3))
def tique(sem=0): return norm(clique(.05, 2200, 9000, .004, sem))
def efeitos(X):
    G = {.3: -22, .4: -21, .5: -17, .6: -15, .7: -14, .8: -12, 1.: -10, 1.4: -4, 1.5: -2}
    for i, (q, d, f) in enumerate(APITO):
        if 1303 < q < 1361: X(fiu(.55, 1500, 2100, i, .2, .8), q, -17); continue
        if q == 1452: continue
        X(fiu((d + 3) / 30. * (1.3 if f > 1.3 else 1.), 1750 + 60 * (i % 4), 2550 + 90 * (i % 5) + (350 if f > 1.3 else 0), i, .55 if f > 1.3 else .35), q, G[f] - (5 if q in (547, 669) else 0), 0 if q not in (547, 669) else -.4, -10 if q in (547, 669) else -16)
    # the hall: pencils, clock, breath
    X.amb(sala_v(5., 1), 0, 150, -40, 1.); [X(tique(i), q, -26, -.3) for i, q in enumerate((36, 66, 166, 196, 226))]; X(inspira(.4, 1), 82, -24); [X(norm(espanto(.4, i, 6)), q, -26, .3) for i, q in enumerate((104,))]
    X.amb(sala_v(5., 3), 156, 424, -40, 1.); [X(lapis_(.11 + .02 * (i % 3), i), 160 + i * 6.3, -27 + (i % 3), .7 * math.sin(i * 1.7)) for i in range(18)]; [X(passo(i, 230), q, -21, .3) for i, q in enumerate(range(168, 228, 9))]; X(norm(zunido(.25, 500, 1500)), 248, -22, .4); X(norm(zunido(.2, 700, 2000)), 262, -21, .4)
    X(inspira(.55, 4), 287, -13); [X(lapis_(.10, 40 + i), 318 + i * 4.6, -21 + (i % 2), .1) for i in range(17)]; X(gemido(1.9, 130, 1.9, 3, .9), 338, -25); [X(pop(500 + 90 * i, 900 + 130 * i), 352 + i * 11, -27) for i in range(4)]; [X(baque(.2, 58, i), q, -18) for i, q in enumerate((372, 377, 388, 393, 402, 407, 415, 419))]
    X(explode(.9, 5)[:n(.7)], 424, -17); X(norm(papel(.7, 3)), 426, -11); X(norm(passa(.8, .12, 1800, 300, .8, 4)), 424, -13); X(norm(espanto(.7, 5, 14)), 430, -19)
    # window, bird
    [X(passo(i, 230), q, -17, .4 - .1 * i) for i, q in enumerate(range(444, 476, 6))]; X.amb(norm(vento(3., 3, (400, 1300))), 440, 530, -38, .3); [X(piu(.13, 3000 + 300 * (i % 2), i), q, -22, -.6) for i, q in enumerate((452, 457, 470))]; X(boing(.3, 420), 492, -19, -.5); [X(piu(.10, 4100, i), q, -18, -.6) for i, q in enumerate((494, 498, 502, 514))]; [X(norm(gente_(.30, 2, 20 + i, .8, (330, 420))), q, -17, .3) for i, q in enumerate((492, 500, 508, 516))]
    # soccer game
    X.amb(norm(gente_(2.0, 20, 6, .5)), 529, 560, -30, .1); [X(passo(i, 150), q, -22, .3 * (-1) ** i) for i, q in enumerate(range(530, 557, 3))]; X(baque(.25, 120, 3), 538, -14, -.4); X(norm(passa(.4, .08, 1500, 300, .7, 6)), 556, -20); [X(baque(.14, 170, i), q, -25, -.2 + .2 * i) for i, q in enumerate((566, 580, 592, 602))]; X(boing(.4, 170), 606, -20); X.amb(norm(vento(4., 5, (300, 900))), 529, 708, -39, .3)
    # taxi
    X.amb(norm(motor(1.6, 34, 5)), 636, 676, -22, .1); X(freada(.75, 3), 655, -15); X(baque(.5, 60, 4), 676, -14); X(buzina(.22), 688, -20); X.amb(norm(motor(1.2, 14, 6)), 678, 708, -27, .1)
    # door, first dog
    X.amb(sala_v(5., 5), 708, 930, -40, .5); X(gemido(1.15, 210, 1.5, 7, .7), 718, -14, .2); [X(pata(i), q, -17, .2) for i, q in enumerate(range(752, 792, 4))]; X(ofega(.8, 2), 774, -22, .2); X(late(330, .2, 2), 789, -13, .2)
    # more dogs
    [X(norm(zunido(.2, 600, 1500, i)), q, -25, -.4) for i, q in enumerate((798, 806, 814))]; [X(pata(20 + i), q, -20, p) for i, (q, p) in enumerate([(a, .4) for a in range(808, 838, 4)] + [(a, -.6) for a in range(860, 884, 3)] + [(a, .6) for a in range(870, 896, 3)] + [(a, 0) for a in range(904, 930, 3)])]
    for i, (q, f, p) in enumerate(((838, 420, .4), (884, 520, -.6), (896, 230, .6), (903, 760, -.2), (920, 380, .3), (924, 300, -.4))): X(late(f, .17, i), q, -15, p)
    X(baque(.25, 110, 8), 903, -16, -.2)
    # eleven in rows
    X.amb(sala_v(6., 7), 930, 1096, -39, .4); X.amb(ofega(4.6, 6), 934, 1070, -28, .3); [X(baque(.12, 190, i), 936 + i * 3, -25, -.5 + .1 * i) for i in range(11)]; [X(tique(i), q, -26, -.3) for i, q in enumerate((996, 1026))]; X(late(700, .15, 4), 1051, -17, -.4); [X(passo(i, 230), q, -21, -.4) for i, q in enumerate(range(1024, 1050, 6))]
    # he opens his mouth, they jump
    X(inspira(.3, 9), 1116, -19); X(norm(passa(.7, .1, 1600, 400, .8, 8)), 1126, -17)
    for i in range(9): q = 1157 + i * 2.6; X(norm(zunido(.34, 380 + 40 * i, 1300, i)), q, -16, -.6 * (-1) ** i); X(late(260 + 70 * (i * 5 % 7), .2, i), q + 2, -12, -.6 * (-1) ** i); X(baque(.35, 70 + 6 * i, i), q + 13, -9, .2 * (-1) ** i)
    X(madeira(170, .4, 5), 1172, -10); X(norm(papel(.5, 8)), 1174, -14)
    # hospital
    X.amb(norm(pf(branco(4., 3), 200, 900)), 1186, 1304, -42, .4); [X(bipe(880), q, -27, -.4) for q in (1194, 1216, 1238, 1260, 1282)]; X(gemido(.8, 420, .8, 4, .5), 1204, -26); X.amb(norm(rolar(2.4, 4, (120, 700))), 1212, 1268, -29, .3); X(pop(420, 1200), 1262, -13, -.3); X(late(330, .18, 6), 1187, -20, .5); X(norm(passa(.9, .7, 300, 1500, .8, 5)), 1280, -19)
    # inside
    X.amb(norm(rolar(2., 9, (60, 300))), 1304, 1362, -27, .3); X(brilho_(('E6', 'B6')), 1339, -18); X.amb(norm(pf(branco(.6, 5), 1400, 5200)), 1346, 1363, -25, .1)
    X.amb(sala_v(2.4, 11), 1361, 1428, -40, .2); [X(norm(crepita(.10, 200, i, .03, 1200, 6000)), 1364 + i * 4.3, -18 + (i % 3), .5 * math.sin(i * 2.1)) for i in range(14)]
    # straw
    X(tinido(2600, .2, 3), 1432, -26, -.2); [X(inspira(.42, 10 + i), q, -15 + i, -.2) for i, q in enumerate((1440, 1466))]; X(fiu(.4, 1300, 1700, 3, .1, 1.2), 1470, -24, -.2)
    # the race to the doctor
    X.amb(norm(motor(3.7, 46, 9)), 1482, 1594, -24, .15); X.amb(norm(vento(3.8, 7, (500, 1800))), 1482, 1594, -31, .15); [X(buzina(d), q, -20, .2) for q, d in ((1486, .16), (1493, .30), (1562, .2))]; [X(late(f, .18, i), q, -17, p) for i, (q, f, p) in enumerate(((1500, 330, -.2), (1507, 560, .3), (1532, 240, 0), (1538, 700, -.4), (1566, 420, .4), (1586, 300, -.3)))]
    # alive
    X.amb(norm(pf(branco(8., 3), 200, 900)), 1592, 1833, -42, .4); [X(bipe(990), a + 2, -24, -.4) for a in (1606, 1640, 1674)]; [X(baque(.22, 56, i), q, -17) for i, q in enumerate((1654, 1659, 1668, 1673, 1682, 1687))]; X(brilho_(('G5', 'C6', 'E6', 'G6')), 1688, -17)
    X(gemido(.8, 260, 1.7, 5, .9), 1713, -17); X(rolha(), 1737, -3); X(tinido(1900, .5, 2), 1740, -18, .4); [X(boing(.2, 330 + 60 * i), q, -20, p) for i, (q, p) in enumerate(((1760, -.3), (1766, .3)))]; X(inspira(.5, 5), 1757, -17); X(ofega(1., 9), 1800, -26); X(late(620, .16, 5), 1829, -16, .3); X(late(760, .14, 6), 1833, -17, -.3)
    # passed
    X.amb(sala_v(7., 9), 1833, 2033, -40, .5); [X(lapis_(.10, 80 + i), 1836 + i * 5, -24) for i in range(6)]; X(norm(papel(.35, 6)), 1874, -16); X(brilho_(('C6', 'E6', 'G6')), 1879, -18); [X(pop(420 + 120 * i, 1100 + 150 * i), q, -14, p) for i, (q, p) in enumerate(((1899, -.3), (1907, .3)))]; X.amb(aplauso(1.4, 3, 70), 1908, 1948, -27, .3); X(late(700, .16, 7), 1931, -14, -.3); X(late(480, .16, 8), 1935, -15, .3)
    X(tinido(900, .12, 4), 1950, -22, -.3); [X(madeira(520, .12, i), q, -19, .1) for i, q in enumerate((1957, 1969, 1981))]; X(norm(passa(1.4, 1.1, 260, 1500, .8, 9)), 1990, -18)
import math
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', pizz, i + .5, c[1:], .3, .8, g=-16 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g)
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); (m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2), t('perc', ganza, i + .5, None, None, .5, g=-27 + g))
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['C3 E4 G4 C5', 'A2 E4 A4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4']
    furtivo(2, 10, ['A2 E4 A4 C5', 'D2 F4 A4 D5'], -.5); m.mel('sopro', fagote, 2.2, 'A3:.5! C4:.5 E4:.5 C4:.5 D4:1! F4:.5 D4:.5', g=-17)
    furtivo(11, 18, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], -.5); m.mel('dedo', pizz, 11.2, 'A4:.5! -:.5 C5:.5 -:.5 B4:.5! -:.5 G#4:.5 -:.5 A4:.5!', g=-16)
    for i in range(20, 28): c = MEN[(i - 20) // 2 % 4].split(); t('baixo', baixo, i, c[0], .8, .8, g=-14 + (i - 20) * .55); m.ac('cordas', arco, i, c[1:], .9, .8, g=-23 + (i - 20) * .7)
    furtivo(30, 35, MEN, .2); m.mel('sopro', fagote, 30.2, 'E4:.5! C4:.5 A3:.5 C4:.5 E4:1! D#4:.5 E4:.5', g=-16)
    base(35, 47, MAI, 1., True, .2); m.mel('sopro', fagote, 38.2, 'C4:.5! E4:.5 G4:.5 E4:.5 A4:1! G4:.5 E4:.5 F4:.5! D4:.5 B3:.5 G3:.5 C4:1!', g=-16)
    furtivo(48, 53, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .1); m.mel('cel', celesta, 50.4, 'A5:.5! C6:.5 E6:.8', g=-19)
    base(53, 62, ['C3 E4 G4 C5', 'D3 F4 A4 D5', 'E3 G4 B4 E5', 'F3 A4 C5 F5'], 1., True, .5); m.mel('sopro', metal_, 53.4, 'C5:.5! D5:.5 E5:.5 C5:.5 D5:.5! E5:.5 F5:.5 D5:.5 E5:.5! F5:.5 G5:.5 E5:.5 F5:.5! G5:.5 A5:1!', g=-18)
    furtivo(62, 70, ['C3 E4 G4 C5', 'G2 F4 G4 B4'], .2); m.mel('dedo', pizz, 62.4, 'G4:.5! -:.5 C5:.5 -:.5 E5:.5! -:.5 D5:.5 -:.5 B4:.5! -:.5 G4:.5 -:.5 C5:.7!', g=-14)
    m.mel('cordas', arco, 73, 'A3+C4+E4:2.', g=-20); m.rufo(1140, 1168, g=-19, pas=2.6)
    furtivo(80, 86, ['C3 E4 G4 C5', 'A2 E4 A4 C5', 'F2 F4 A4 C5'], -.2); m.mel('cel', celesta, 80.3, 'E6:.5! D6:.5 C6:.5 G5:.5 A5:.5! C6:.5 B5:.5 G5:.5', g=-19)
    furtivo(88, 95, ['F2 F4 A4 C5', 'G2 F4 G4 B4', 'C3 E4 G4 C5'], 0.); m.mel('cel', celesta, 90.2, 'B5:.5! E6:.5 G6:1! F6:.5 D6:.5 E6:1!', g=-18)
    m.mel('dedo', pizz, 95.5, 'C5:.5! D5:.5 E5:.5! G5:.5 E5:.5!', g=-15)
    base(99, 106, ['C3 E4 G4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4', 'C3 E4 G4 C5'], 1.1, True, .6); m.mel('sopro', metal_, 99.2, 'G4:.5! C5:.5 E5:.5 G5:.5 F5:.5! A5:.5 G5:.5 F5:.5 G5:.5! F5:.5 D5:.5 B4:.5 C5:1!', g=-16)
    m.mel('cordas', arco, 107, 'F3+A4+C5:2. G3+B4+D5:2. C4+E5+G5:2.4', g=-18); m.mel('cel', celesta, 107.3, 'A5:.5 C6:.5 F6:1 B5:.5 D6:.5 G6:1 E6:.5 G6:.5 C7:1.4', g=-18)
    furtivo(119.5 and 120, 122, ['C3 E4 G4 C5'], 0.); m.mel('dedo', pizz, 119.6, 'E5:.5! C5:.5 G4:.7!', g=-15)
    base(122, 129, MAI, 1., True, .4); m.mel('sopro', fagote, 122.8, 'C4:.5! E4:.5 G4:.5! C5:.5 B4:.5! A4:.5 F4:.5 D4:.5 G4:.5! B3:.5 C4:1!', g=-15)
    furtivo(130, 134, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .1); m.mel('sopro', fagote, 130.2, 'E4:.5! C4:.5 A3:.5 E3:.5', g=-16)
    m.mudo = [(0, 26), (394, 446), (526, 534), (1086, 1132), (1168, 1192), (1700, 1792), (2016, 2033)]
    return m
