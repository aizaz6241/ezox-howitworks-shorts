# som/cena.py : sound of the bunny and the power line. Every effect lands on the frame where the picture shows it
import math
from sons import *
PANCADAS = ((31, 4, .3), (275, 9, .8), (405, 4, .3), (784, 5, .4), (867, 7, .6), (987, 6, .5), (1204, 4, .3), (1252, 7, .5), (1466, 6, .5), (1689, 7, .6))
CAM = -15
def zumbe(d, sem=0, f=60): t = T(d); return norm(sum(np.sin(2 * np.pi * f * k * t) / k for k in (1, 2, 3, 4, 6)) * (.85 + .15 * np.sin(2 * np.pi * 7.3 * t)) + .25 * pf(branco(d, sem), 100, 900))
def raio(d=.30, sem=0):
    """electric zap"""
    t = T(d); b = pf(branco(d, sem), 900, 9000) * (np.sin(2 * np.pi * 97 * t + 3 * np.sin(2 * np.pi * 31 * t)) > .1); return norm(b * np.exp(-t / (d * .35)) + .7 * crepita(d, 160, sem, d * .5, 1500, 11000) + .4 * np.sin(2 * np.pi * np.cumsum(1500 * np.exp(-t / .06) + 120) / SR) * np.exp(-t / .07))
def fogo_s(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 60, 520) * (.75 + .25 * np.sin(2 * np.pi * 1.9 * t + sem)) + .5 * crepita(d, 26, sem, d, 700, 6000))
def fuu(sem=0): return norm(explode(1.1, sem) * .5 + np.pad(norm(passa(.9, .25, 160, 1300, .9, sem)), (0, max(0, n(1.1) - n(.9))))[:n(1.1)])
def grilo(d=.5, sem=0): t = T(d); return np.sin(2 * np.pi * (4300 + 60 * sem) * t) * (np.sin(2 * np.pi * 28 * t) > 0) * np.exp(-((t - d / 2) / (d * .3)) ** 2)
def passarinho(sem=0): d = .32; t = T(d); f = 3200 + 700 * np.sin(2 * np.pi * (9 + sem) * t) - 900 * t; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .12) * np.minimum(1, t / .01)
def ding(f=1318., d=1.2): t = T(d); return norm((np.sin(2 * np.pi * f * t) + .5 * np.sin(4 * np.pi * f * t) * np.exp(-t / .2)) * np.exp(-t / .38) * np.minimum(1, t / .002))
def splash(d=1.0, sem=0): t = T(d); return norm(pf(branco(d, sem), 300, 7000) * np.minimum(1, t / .012) * np.exp(-t / .20) + .9 * np.sin(2 * np.pi * np.cumsum(90 + 420 * np.exp(-t / .04)) / SR) * np.exp(-t / .10))
def pulo(i=0): return norm(boing(.34, 210 + 14 * (i % 4), 11.) + .5 * np.pad(zunido(.18, 500, 1500, i), (0, n(.34) - n(.18))))
def cai_(i=0): return norm(baque(.22, 88 + 5 * (i % 3), i) + .4 * np.pad(passo(i, 180), (0, n(.22) - n(.12))))
def pulos(X, L_, g=-18, p=0.):
    for i, (a, b) in enumerate(L_): X(pulo(i), a, g - 3, p); X(cai_(i), b, g, p)
def efeitos(X):
    # A: one foot over the ground
    X.amb(fogo_s(3.2, 1), 0, 86, -27, .5); X.amb(zumbe(1.1, 2), 8, 36, -31, .2); X(raio(.22, 3), 24, -20, .3); X(raio(.30, 4), 31, -12, .3); X(pop(420, 1100), 9, -21); X(norm(zunido(.2, 700, 2200)), 33, -20); pulos(X, ((58, 67), (71, 80)), -16, .1)
    # B: the party
    X.amb(gente_(3.6, 14, 5, .6, (190, 340)), 78, 186, -35); X(brilho_(), 109, -20, .1); X(pop(500, 1300), 109, -18); X(norm(risada(.8, 4, 330, .13)), 128, -24, .3); X(pop(380, 1000), 147, -15, .4); X(brilho_(('G5', 'C6', 'E6')), 160, -20, .4)
    # C: driving, the snap
    X.amb(norm(motor(2.2, 25, 3)), 178, 240, -28); X.amb(norm(motor(1.5, 22, 5)), 236, 272, -26, .2); X(raio(.35, 7), 252, -9, -.4); X(fibra(.5, 4), 252, -9, -.4); X(norm(passa(.8, .68, 300, 2200, .8, 6)), 254, -15, -.2); X(freada(.55, 3), 258, -21, .1); X(baque(.6, 48, 6), 275, -5); X(raio(.40, 9), 275, -8); X(gemido(.6, 110, .8, 5), 276, -16); X(tinido(1700, .5), 279, -22)
    # D: silence, 911
    [X(grilo(.5, i), q, -27, p) for i, (q, p) in enumerate(((300, -.6), (314, .6), (326, -.5), (340, .6)))]; X(pop(300, 760), 301, -19); [X(ding(1050 + 130 * (i % 3), .16), q, -22, -.2) for i, q in enumerate((344, 350, 356))]; X(gemido(.9, 170, 1.3, 9), 376, -23, .4); X(pop(300, 1300), 405, -13); X(norm(zunido(.2, 1500, 500)), 419, -19, .5)
    # E, F: the crowd
    X(baque(.3, 90, 3), 446, -20); [X(passo(q, 190), q, -22, .6 * math.sin(q)) for q in range(458, 496, 4)]; X.amb(gente_(4.2, 20, 7, .8), 468, 600, -29); X(espanto(.9, 3), 508, -24); [X(risada(1.0, 10 + i, f, .15), q, -17, p) for i, (q, f, p) in enumerate(((556, 170, -.5), (560, 250, .5), (566, 330, .1), (574, 190, .6)))]; [X(pop(700, 1500), q, -21, p) for q, p in ((576, .4), (582, -.3), (588, .5))]; [X(passo(q, 170), q, -19, .1) for q in range(598, 640, 8)]; X(brilho_(('E5', 'G5')), 604, -22, .1); X(pop(420, 1300), 622, -14, .1)
    X(pop(300, 1100), 644, -15); [X(norm(zunido(.16, 500, 1500, i)), q, -20, .5 * (-1) ** i) for i, q in enumerate(range(634, 668, 8))]; X(viva(1.2, 5), 668, -22); X(pop(520, 1400), 677, -15)
    # H: fire
    X.amb(vapor(1.4, 5, .3, .9), 690, 730, -24); X(norm(pf(branco(.12, 3), 900, 5200) * np.hanning(n(.12))), 702, -19, .2); X(norm(pf(branco(.12, 4), 900, 5200) * np.hanning(n(.12))), 709, -19, .2); X(fuu(4), 716, -8); X.amb(fogo_s(6.0, 5), 716, 890, -23); [X(pop(420, 1000), q, -16, p) for q, p in ((738, -.4), (764, .4))]; X(pop(300, 1300), 784, -12); X(pop(340, 1200), 801, -15)
    # I: jump, hops, applause
    X(gemido(.5, 210, 1.3, 11), 816, -20, .3); X(norm(zunido(.5, 400, 1900)), 843, -13); X(assobio_cai(.62, 700, 1500, 2, 5.), 845, -22); X(baque(.6, 50, 9), 867, -5); X(boing(.5, 170), 868, -15); X(pop(520, 1300), 870, -17); pulos(X, [(884 + 13 * i, 893 + 13 * i) for i in range(5)], -17); X(aplauso(1.9, 4), 912, -20); X(viva(1.6, 6), 916, -22)
    # J: alive, rings, pond
    X.amb(zumbe(6.8, 11), 950, 1050, -25); X.amb(crepita(3.4, 30, 5, 3.4), 962, 1050, -27); X(raio(.5, 13), 986, -8, .2); X(explode(.9, 6), 987, -16); [X(norm(passa(.8, .4, 200, 1200 + 200 * i, .8, 20 + i)), 1004 + 14 * i, -18) for i in range(3)]; [X(ding(330 * 1.19 ** i, .9), 1010 + 8 * i, -24) for i in range(5)]
    [X(passarinho(i), q, -26, p) for i, (q, p) in enumerate(((1052, -.5), (1060, .6), (1084, .5)))]; X(norm(zunido(.25, 700, 1700)), 1053, -20); X(splash(1.1, 3), 1064, -8); X(estalo(300, 1700, .12), 1064, -14); [X(estalo(700 + 90 * i, 1500, .08), q, -23, .3 * (-1) ** i) for i, q in enumerate((1072, 1080, 1088))]
    X.amb(zumbe(2.4, 15), 1094, 1152, -26); [X(raio(.30, 30 + i), q, -14 - (i % 2) * 3, p) for i, (q, p) in enumerate(((1098, -.4), (1106, .5), (1114, .1), (1119, -.6), (1129, .3), (1138, .5), (1145, -.2)))]; X(pop(300, 1500), 1116, -12)
    # K, L: step, shock, feet together
    X.amb(zumbe(8.0, 17), 1150, 1318, -31); X(passo(3, 150), 1172, -14, .3); X(raio(.22, 41), 1172, -17, .3); X(passo(4, 150), 1203, -13, -.3); X(raio(.26, 42), 1203, -15, -.3); X(pop(420, 1100), 1219, -17, .4); X(pop(300, 800), 1225, -17, -.4); X.amb(norm(sum(raio(.3, 50 + i).repeat(1) if False else np.pad(raio(.3, 50 + i), (n(.18 * i), max(0, n(2.0) - n(.18 * i) - n(.3))))[:n(2.0)] for i in range(9))), 1252, 1306, -15); X(norm(passa(.9, .7, 200, 1600, .7, 9)), 1256, -19, .3); X(norm(passa(.8, .4, 1600, 200, .7, 10)), 1286, -19, -.3)
    pulos(X, ((1321, 1332),), -13); [X(raio(.18, 60 + i), q, -23, p) for i, (q, p) in enumerate(((1342, .5), (1350, -.5), (1362, .5), (1371, -.5)))]; X(pop(520, 1400), 1334, -17); X(ding(1568), 1352, -14, .3)
    # M: the rule
    X(pop(420, 1200), 1393, -16); X(ding(1175, .7), 1396, -18, .3); [X(ding(1050 + 130 * (i % 3), .16), q, -20) for i, q in enumerate((1418, 1424, 1430))]; X(fuu(7), 1459, -8); X.amb(fogo_s(4.4, 9), 1460, 1586, -25); X(pop(300, 1300), 1467, -15); X(gemido(.5, 210, 1.3, 13), 1475, -19, .3); X.amb(zumbe(3.2, 19), 1492, 1584, -33); pulos(X, ((1492, 1501), (1506, 1515), (1548, 1557), (1561, 1570), (1574, 1583)), -17); [X(norm(pf(branco(.12, q), 500, 3500) * np.hanning(n(.12))), q, -20) for q in range(1516, 1546, 5)]; X(norm(rolar(.9, 5, (300, 1800))), 1530, -23, .2); X(pop(520, 1300), 1531, -17)
    # N, O, Q
    pulos(X, [(1568 + 13 * i, 1577 + 13 * i) for i in range(1, 6)], -16); X(madeira(520, .3, 3), 1622, -5, .1); X(crepita(.35, 120, 7, .15, 900, 6000), 1623, -13, .1); X(espanto(.8, 5), 1624, -23, -.3); pulos(X, ((1646, 1655),), -16); X(norm(zunido(.7, 350, 1800)), 1662, -13); X(assobio_cai(.7, 600, 1500, 3, 5.), 1664, -23); X(espanto(.9, 8), 1666, -19); X(baque(.6, 52, 12), 1689, -7); X(boing(.5, 170), 1690, -17); [X(tinido(1900 + 200 * i, .3), 1690 + 5 * i, -26, -.2) for i in range(3)]
    pulos(X, ((1704, 1713), (1718, 1727), (1732, 1741)), -21, .3); X.amb(fogo_s(.9, 1), 1746, 1769, -27, .3); X(norm(zunido(.3, 600, 1500)), 1742, -20)
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', pizz, i + .5, c[1:], .3, .8, g=-16 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g)
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); (m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2), t('perc', ganza, i + .5, None, None, .5, g=-27 + g))
    def tenso(b0, b1, AC, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .8, 1., g=-10 + g); t('baixo', baixo, i + .5, c[0], .4, .7, g=-14 + g); m.ac('cordas', arco, i, c[1:], .9, .9, g=-20 + g); t('perc', bumbo, i, None, None, 1., g=-13 + g); t('perc', caixa_, i + .5, None, None, .7, g=-23 + g)
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['C3 E4 G4 C5', 'A2 E4 A4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4']
    tenso(2, 5, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], -.5)
    base(6, 12, MAI, .8, False, .4); m.mel('cel', celesta, 6.2, 'E6:.5! G6:.5 C7:.5 G6:.5 A6:.5! F6:.5 G6:.5! E6:.5 C6:.5 D6:.5 E6:.5 G6:.7!', g=-16)
    base(12, 17, MAI, 1., True, .4); m.mel('sopro', assobio, 12.4, 'G5:.5! E5:.5 C6:1! B5:.5 A5:.5 G5:.5! E5:.5', g=-17, pan=.15, rev=-10)
    m.mel('cordas', arco, 20.5, 'A3+E4:2.6 G#3+E4:2.4', g=-23)
    base(30, 37, ['A2 E4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4'], 1., True, .2); m.mel('sopro', fagote, 29.6, 'A3:.5! C4:.5 E4:.5 C4:.5 D4:.5! F4:.5 E4:.5! C4:.5 A3:.5! B3:.5 C4:.5 A3:.5 G#3:.5! E3:.5', g=-15)
    base(37, 43, MAI, 1.1, True, .6); m.mel('sopro', assobio, 37.2, 'C5:.5! E5:.5 G5:.5 E5:.5 A5:.5! G5:.5 F5:.5 D5:.5 E5:.5! C5:.5', g=-18, pan=.15, rev=-10)
    tenso(42, 44, ['E2 E4 G#4 B4'], .4); base(44, 46, ['C3 E4 G4 C5'], 1.1, True, 1.); m.mel('sopro', metal_, 44.6, 'G4:.25! C5:.25! E5:.25! G5:.7!', g=-17, pan=.1)
    furtivo(47, 48, ['A2 E4 A4 C5'], .8); tenso(48, 55, MEN, .8); m.mel('sopro', metal_, 48, 'A4:1! C5:.5 B4:.5 A4:1! F4:1! A4:.5 G#4:.5 E4:1!', g=-17, pan=.1); m.rufo(800, 842, g=-21, pas=3.)
    base(59, 63, ['C3 E4 G4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4'], 1.2, True, 1.); m.mel('sopro', metal_, 59.2, 'C5:.5! E5:.5 G5:.5! E5:.5 A5:.5! G5:.5 F5:.5 D5:.4', g=-16, pan=.1)
    furtivo(64, 70, ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'E2 E4 G#4 B4'], .6); m.mel('cel', celesta, 67.1, 'A5:.25! C6:.25 E6:.25 A6:.25 G#6:.5! E6:.5', g=-17); m.mel('cordas', arco, 64, 'A3+E4:2.2 F3+C4:1.8 E3+B3:1.8', g=-20)
    m.mel('cel', celesta, 70.3, 'E6:.5 G6:.5 -:.3 C6:.4! E6:.4 G6:.4 C7:.5', g=-18); tenso(74, 77, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .2)
    furtivo(77, 83, ['A2 E4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4'], .8); m.mel('sopro', fagote, 77.2, 'A3:.5! C4:.5 E4:.5 C4:.5 D4:.5! F4:.5 D4:.5 A3:.5 G#3:.5! E3:.5', g=-16)
    tenso(83, 87, MEN, .2)
    base(89, 92, ['C3 E4 G4 C5', 'G2 F4 G4 B4'], .8, False, .4); m.mel('cel', celesta, 89.2, 'C6:.5! E6:.5 G6:.5! E6:.5 C7:.8!', g=-16)
    base(93, 97, ['F2 F4 A4 C5', 'C3 E4 G4 C5'], .9, True, .0); tenso(97, 100, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .4); base(100, 105, ['F2 F4 A4 C5', 'G2 F4 G4 B4', 'C3 E4 G4 C5'], 1., True, .3); m.mel('sopro', assobio, 100.2, 'A5:.5! C6:.5 A5:.5 F5:.5 G5:.5! B5:.5 D6:.5 B5:.5 C6:.8!', g=-19, pan=.15, rev=-10)
    base(105, 112, MAI, 1.2, True, 1.); m.mel('sopro', metal_, 105.2, 'C5:.5! E5:.5 G5:.5! C6:.5 B5:.5! G5:.5 -:.4 A5:.5! C6:.5 F5:.5 A5:.5 G5:.4! B5:.4 D6:.4 G6:.8!', g=-16, pan=.1)
    m.mel('dedo', pizz, 113.2, 'C4:.5! -:.5 G3:.5! -:.5 C4:.5!', g=-16); tenso(115, 118, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], -.5)
    m.mudo = [(0, 26), (252, 276), (291, 300), (403, 432), (697, 706), (784, 790), (843, 867), (1048, 1064), (1250, 1254), (1691, 1698)]
    return m
