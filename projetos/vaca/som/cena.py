# som/cena.py : sound of the cow that every compass points at. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((314, 8, .6), (763, 5, .4), (1652, 7, .5), (1996, 6, .5))
CAM = -16
def soma(*A): x = np.zeros(max(map(len, A))); [x.__setitem__(slice(0, len(a)), x[:len(a)] + a) for a in A]; return norm(x)
def muu(d=1.0, f0=128, abre=.35, sem=0, cai=.86):
    """a cow: closed lips first, then the open vowel, falling at the end"""
    t = T(d); u = t / d; f = f0 * (1 + .16 * np.sin(np.pi * np.clip(u * 1.25, 0, 1))) * np.interp(u, [0, .7, 1], [1, 1, cai]) * (1 + .010 * np.sin(2 * np.pi * 5.1 * t + sem)); ph = np.cumsum(f) / SR % 1; s_ = (ph < .30) - .30 + .10 * branco(d, sem); m = np.clip((u - abre * .5) / abre, 0, 1); y = pf(s_, 90, 340) * (1 - .55 * m) + m * (pf(s_, 380, 760) * 1.1 + pf(s_, 900, 1350) * .55 + .15 * pf(s_, 2100, 2900)); return norm(y) * np.minimum(1, t / .07) * np.clip((d - t) / (.25 * d), 0, 1)
def sino_v(sem=0): return norm(tinido(1180 + 60 * (sem % 3), .45, sem) * .7 + modos(.45, [(640., 1, .10), (965., .6, .08)], sem))
def mastiga(sem=0): t = T(.16); return norm(crepita(.16, 120, sem, .08, 500, 4200) + .5 * pf(branco(.16, sem), 200, 900) * np.sin(np.pi * t / .16) ** 2)
def casco_(sem=0): return soma(baque(.20, 88, sem), .5 * passo(sem, 150))
def bipe(f=1250, d=.075): t = T(d); return np.sign(np.sin(2 * np.pi * f * t)) * .35 * np.minimum(1, t / .003) * np.clip((d - t) / .01, 0, 1) + np.sin(2 * np.pi * f * t) * .6 * np.clip((d - t) / .01, 0, 1)
def passaro(f=3000, sem=0): d = .16; t = T(d); return norm(np.sin(2 * np.pi * np.cumsum(f + 700 * np.sin(np.pi * t / d * 2)) / SR) * np.sin(np.pi * t / d))
def grilo(d, sem=0): t = T(d); return norm(np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 17 * t) > .2) * (np.sin(2 * np.pi * 1.25 * t + sem) > .1))
def beijo(): t = T(.12); return norm(pf(branco(.12, 3), 1500, 6000) * np.exp(-t / .012) + .7 * estalo(900, 2600, .12))
def molhado(sem=0): t = T(.22); return norm(pf(branco(.22, sem), 200, 1400) * np.exp(-t / .06) + .8 * np.sin(2 * np.pi * np.cumsum(150 + 260 * np.exp(-t / .03)) / SR) * np.exp(-t / .07))
def pulso(): return norm(np.concatenate([baque(.18, 58, 2), baque(.30, 46, 3) * .7]))
def rasga(sem=0): x = papel(.24, sem, 160); t = np.arange(len(x)) / SR; e = np.sin(np.pi * t / t[-1]); return norm((x.T * e).T)
def ima_t(sem=0): return norm(tinido(2100 + 260 * sem, .30, sem) + .8 * clique(.30, 900, 7000, .006, sem) + .4 * baque(.30, 170, sem))
def fareja(sem=0): t = T(.13); return norm(pf(branco(.13, sem), 900, 4200) * np.sin(np.pi * t / .13) ** 1.4)
def efeitos(X):
    X.amb(vento(9.2, 5, (240, 700)), 0, 255, -30); [X(passaro(2700 + 190 * (i % 4), i), q, -27, .6 * (-1) ** i) for i, q in enumerate((33, 37, 66, 70, 121, 147, 151, 189, 230))]; [X(sino_v(i), q, -24, -.4) for i, q in enumerate((4, 24, 104))]; X(molhado(2), 111, -15, -.1); X(beijo(), 118, -22)
    [X(passo(i, 170), q, -24, .1 * (-1) ** i) for i, q in enumerate(range(128, 250, 11))]; [X(sino_v(i), q, -28, -.3) for i, q in enumerate((139, 172, 205, 238))]; X(pop(520, 1300), 160, -20, -.4); X(pop(700, 400), 234, -24, -.4)
    X.amb(vento(6.4, 7, (240, 760)), 250, 442, -30); [X(passo(i, 190), q, -21, .1 * (-1) ** i) for i, q in enumerate(range(256, 312, 8))]; X(soma(baque(.5, 74, 2), .5 * boing(.5, 150)), 314, -9); X(sino_v(3), 316, -15); X(muu(.55, 150, .3, 2), 334, -20, 0)
    [X(passo(i, 200), q, -22, -.5 + .09 * i) for i, q in enumerate(range(346, 396, 5))]; X(norm(zunido(.35, 500, 1700, 2)), 388, -23, .3); X(boing(.32, 420, 17), 404, -17, .3)
    X.amb(vento(4.4, 9, (240, 760)), 438, 570, -31); [X(clique(.06, 1400, 7000, .006, i), q, -18, .1 * (-1) ** i) for i, q in enumerate(range(448, 468, 3))]; X(beijo(), 474, -11); X(norm(zunido(.3, 400, 1200, 4)), 496, -21); [X(casco_(i), q, -21, -.5 + .06 * i) for i, q in enumerate((510, 517, 524, 531))]; X(sino_v(1), 533, -18, -.3); [X(mastiga(i), q, -24, -.3) for i, q in enumerate((564, 571))]
    X(norm(zunido(.4, 500, 1900, 6)), 580, -18, .2); [X(passo(i, 210), q, -20, .1 + .04 * i) for i, q in enumerate(range(583, 640, 5))]; [X(fareja(i), q, -17, -.4) for i, q in enumerate((609, 614, 619, 626))]; X(muu(.6, 158, .25, 4, 1.05), 638, -17, -.4); [X(casco_(i), q, -14 - (i % 2) * 3, -.35 + .02 * i) for i, q in enumerate(range(640, 692, 4))]; [X(sino_v(i), q, -21, -.3) for i, q in enumerate(range(644, 690, 9))]; [X(passo(i, 230), q, -21, .3) for i, q in enumerate(range(642, 690, 4))]
    X.amb(vento(5.6, 11, (240, 760)), 684, 845, -31); [X(passo(i, 160), q, -22, .7 - .05 * i) for i, q in enumerate(range(694, 752, 8))]; [X(bipe(820, .05), q, -27, .5) for q in (700, 714, 728, 741, 750)]; [X(bipe(1250 + 180 * (i % 2)), q, -15, .1) for i, q in enumerate(range(763, 802, 4))]; X(brilho_(('G5', 'C6', 'E6', 'G6')), 800, -18, .3); X(baque(.3, 110, 5), 814, -19, .3); X(muu(.45, 165, .3, 6), 838, -22, -.3)
    X.amb(vento(4.8, 13, (220, 700)), 841, 980, -29); [X(passo(i, 180 + 12 * (i % 5)), 846 + i * 3, -25 + min(7, i * .28), .5 * math_s(i)) for i in range(29)]; [X(clique(.05, 1800, 8000, .004, i), 938 + i * 3, -22, .1 + .06 * i) for i in range(9)]; X(sino_v(2), 964, -20, -.4)
    X.amb(norm(motor(2.7, 34, 4)), 972, 1050, -21); X(norm(passa(2.2, .7, 160, 900, .8, 5)), 974, -19, .3); X(vapor(.6, 3, .02, .3), 978, -23, .1); X(molhado(5), 1040, -13, .1); X(papel(.2, 4), 1041, -19, .1); [X(mastiga(i), q, -14, -.1) for i, q in enumerate((1050, 1055, 1060, 1065, 1070))]; X(ronco(.4, 4), 1074, -21, -.2)
    X.amb(grilo(3.4, 1), 1076, 1178, -33); [X(casco_(i), q, -26, .2) for i, q in enumerate(range(1083, 1176, 13))]; [X(passo(i, 170), q, -28, -.3) for i, q in enumerate(range(1080, 1174, 7))]; [X(sino_v(i), q, -23, .3) for i, q in enumerate(range(1086, 1174, 22))]
    X(risada(1.1, 3, 120, .16), 1186, -20); X(risada(1.0, 5, 128, .15), 1222, -14); X.amb(grilo(2.4, 3), 1176, 1248, -36)
    X(norm(zunido(.4, 300, 1700, 7)), 1262, -21); X(pop(380, 1300), 1272, -12); X(brilho_(('E6', 'G6', 'B6')), 1296, -23, .3); X(baque(.2, 150, 7), 1344, -20, .4); X(sino_v(2), 1377, -21)
    X.amb(vento(5., 15, (120, 380)), 1380, 1528, -35); X(molhado(7), 1410, -17); [X(papel(.16, i), q, -18, .1 * (-1) ** i) for i, q in enumerate((1412, 1417, 1423))]; [X(mastiga(i), q, -19) for i, q in enumerate((1438, 1446, 1454, 1462))]; [X(norm(zunido(.16, 700, 2200, i)), q, -22, .3 * (-1) ** i) for i, q in enumerate((1468, 1475, 1482, 1489, 1496, 1503))]; [X(tinido(2300 + 170 * i, .3, i), q + 12, -18, .1) for i, q in enumerate((1468, 1475, 1482, 1489, 1496, 1503))]; X(molhado(9), 1518, -12)
    X.amb(pf(branco(8.2, 21), 50, 260), 1525, 1762, -27); [X(pulso(), q + 2, -17 + (2 if q < 1640 else 0), .3) for q in range(1520, 1762, 26)]; [X(ima_t(i % 4) * .8, q, -18, -.2 + .06 * i) for i, q in enumerate((1541, 1549, 1557, 1566, 1574, 1583, 1592))]; X(espanto(.5, 7, 3), 1634, -25, .3)
    X(assobio_cai(.45, 1500, 600, 3), 1638, -21); X(soma(baque(.45, 62, 8), lata_(420)), 1652, -9); X(boing(.3, 130), 1658, -20); X.amb(norm(np.sin(2 * np.pi * np.cumsum(np.linspace(70, 190, n(1.0))) / SR)), 1672, 1702, -23); [X(ima_t(i % 5), 1704 + i * 4, -10 - (i % 3), -.3 + .1 * i) for i in range(7)]; X(brilho_(('C6', 'E6', 'G6')), 1740, -20, .3)
    X.amb(vento(4., 17, (120, 380)), 1760, 1870, -35); [X(passo(i, 170), q, -23, -.4 + .04 * i) for i, q in enumerate(range(1766, 1826, 9))]; X(boing(.32, 430, 17), 1834, -16); X(sino_v(4), 1842, -19, .1); X(baque(.2, 190, 9), 1850, -19, .4)
    X.amb(grilo(5.6, 5), 1868, 2034, -33); X(papel(.35, 3), 1904, -18); X(papel(.3, 5), 1922, -20); [X(casco_(i), q, -25 + i, .6 - .05 * i) for i, q in enumerate((1964, 1971, 1978, 1985, 1991))]; [X(rasga(i), q, -10, .1) for i, q in enumerate((1997, 2004, 2011))]; [X(mastiga(i), q, -17, .3) for i, q in enumerate((2018, 2024, 2030))]; X(sino_v(5), 2022, -20, .3)
def math_s(i): return (-1) ** i * (.3 + .1 * (i % 5))
def lata_(f0=620, d=.5, sem=0): return soma(pancada(f0, d, .5, sem, .6), .7 * tinido(f0 * 3.1, .35, sem + 1))
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def roca(b0, b1, AC, g=0., bv=1., perc=True):
        """banjo and bass, country walk"""
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .6, .9 * bv, g=-11 + g)
            for k, x in enumerate((c[1], c[3], c[2], c[3])): t('dedo', banjo, i + k * .25, x, .35, (.95, .6, .75, .55)[k], g=-19 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .8 if i % 2 == 0 else .45, g=-16 + g); t('perc', ganza, i + .5, None, None, .6, g=-25 + g)
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2); t('perc', ganza, i + .5, None, None, .5, g=-27 + g)
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['G2 G4 B4 D5', 'C3 G4 C5 E5', 'G2 G4 B4 D5', 'D3 F#4 A4 D5']
    furtivo(2, 9, MEN); m.mel('sopro', fagote, 2.2, 'A3:.5! C4:.5 E4:.5 C4:.5 D#4:1! E4:.5 C4:.5 A3:1! B3:.5! G#3:.5 A3:1', g=-18)
    roca(9, 17, MAI, -.6); m.mel('sopro', assobio, 9.4, 'D5:.5! G5:.5 B5:1! A5:.5 G5:.5 E5:1! D5:.5! E5:.5 G5:.5 E5:.5 D5:1!', g=-21, pan=.15, rev=-10)
    furtivo(17, 21, MEN, .2); m.mel('sopro', fagote, 23.4, 'A3:.5! C4:.5 E4:.5 A4:.5 G#4:.5! E4:.5 B3:.5 G#3:.5', g=-18); furtivo(23, 29, MEN, .2)
    roca(30, 35, MEN, -.8, .8); m.mel('cel', celesta, 30.4, 'A5:.5! C6:.5 E6:.5 C6:.5 D6:.5! B5:.5 G#5:.5 E5:.5', g=-21)
    roca(38, 46, ['A2 E4 A4 C5', 'D3 F4 A4 D5', 'E2 E4 G#4 B4', 'A2 E4 A4 C5'], .8, 1.1); m.mel('sopro', fagote, 42.6, 'A3:.5! B3:.5 C4:.5! D4:.5 E4:.5! D4:.5', g=-16)
    furtivo(46, 51, MEN, .3); m.mel('sopro', assobio, 46.3, 'E5:.5! C5:.5 A4:1 B4:.5! G#4:.5 E4:1', g=-22, rev=-9)
    furtivo(57, 65, MEN, .3); m.mel('sopro', assobio, 57.4, 'A4:.5! A4:.5 C5:.5 E5:.5 D5:.5! C5:.5 B4:.5 G#4:.5 A4:.5! C5:.5 E5:1!', g=-21, pan=.2, rev=-9); m.rufo(850, 930, g=-26, pas=3.75, cresce=False)
    m.mel('cordas', arco, 65.4, 'A3+E4:2.4 F3+D4:2.4', g=-21); m.mel('sopro', fagote, 69, 'E3:.5! D#3:.5 D3:.5 C#3:1!', g=-17)
    roca(72, 79, MAI, -.6, .9); m.mel('sopro', assobio, 72.2, 'B4:.5! D5:.5 G5:1! E5:.5! D5:.5 B4:1 A4:.5! B4:.5 D5:1!', g=-20, pan=.15, rev=-9)
    roca(79, 83, MAI, .3, 1.); furtivo(85, 92, MEN, .1); m.mel('cel', celesta, 85, 'E6:.5! B5:.5 G5:1 A5:.5! C6:.5 E6:1! D6:.5 C6:.5 B5:1', g=-20)
    furtivo(93, 101, ['G2 G4 B4 D5', 'C3 G4 C5 E5'], .0); m.mel('sopro', fagote, 93, 'G3:.5! B3:.5 D4:.5 B3:.5 C4:.5! E4:.5 G4:.5 E4:.5 D4:.5! B3:.5 G3:1', g=-19)
    m.mel('cordas', arco, 102, 'A3+E4:2.6 A3+D#4:2.4 G#3+E4:2.4', g=-21, trem=.5)
    m.mel('cordas', arco, 110.4, 'C4+E4:1.6 C4+G4:1.6', g=-23); roca(113, 117, MAI, -.4, .9); m.mel('cel', celesta, 115.6, 'G5:.5! B5:.5 D6:1!', g=-19)
    furtivo(118, 124, MEN, .1); m.mel('sopro', assobio, 118.2, 'A4:.5! C5:.5 E5:.5 C5:.5 D5:.5! B4:.5 G#4:1', g=-22, rev=-9)
    roca(125, 132, MAI, .5, 1.); m.mel('sopro', assobio, 125, 'D5:.5! G5:.5 B5:1! A5:.5! G5:.5 E5:.5 G5:.5 D5:.5! E5:.5 G5:1! B5:1!', g=-19, pan=.15, rev=-9)
    m.mel('dedo', banjo, 134.4, 'D4:.4! G3:.6!', g=-12); m.mel('baixo', baixo, 134.8, 'G2:.7!', g=-13)
    m.mudo = [(0, 26), (308, 344), (526, 568), (760, 806), (836, 848), (1240, 1250), (1376, 1386), (1756, 1762), (1826, 1842), (1974, 2014)]
    return m
