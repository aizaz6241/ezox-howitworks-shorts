# som/cena.py : sound of the hotel wall that weighs 25 tons. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((38, 6, .4), (134, 5, .4), (846, 7, .6), (900, 8, .6), (1480, 5, .3))
CAM = -15
def ding(f=1318., d=1.2): t = T(d); return norm((np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.0 * t) * np.exp(-t / .2) + .25 * np.sin(2 * np.pi * f * 3.01 * t) * np.exp(-t / .1)) * np.exp(-t / .38) * np.minimum(1, t / .002))
def zumbe(d, sem=0): t = T(d); return norm(sum(np.sin(2 * np.pi * 60 * k * t) / k for k in (1, 2, 4)) + .3 * pf(branco(d, sem), 80, 500))
def chiado(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 1200, 9000) * (.8 + .2 * np.sin(2 * np.pi * 7.3 * t)) + .25 * np.sin(2 * np.pi * 120 * t))
def pesado(d, sem=0, f0=46):
    """tons of steel on a hinge: low moan, grit"""
    t = T(d); e = np.minimum(1, t / .12) * np.clip((d - t) / .25, 0, 1); return norm(norm(pf(branco(d, sem), 30, 260)) * .9 + .7 * gemido(d, f0, 1.35, sem + 1, .6)[:len(t)] + .25 * norm(pf(branco(d, sem + 2), 700, 2600)) * (.5 + .5 * np.sin(2 * np.pi * 3.3 * t))) * e
def dong(f=196., d=2.0, sem=0): return norm(modos(d, [(f * r, a, q_) for r, a, q_ in ((1, 1, .75), (2.01, .55, .5), (2.9, .5, .34), (4.2, .35, .2), (5.6, .2, .12))], sem) + .5 * baque(d, 60, sem))
def bate(sem=0): d = .16; t = T(d); return norm(np.sin(2 * np.pi * 190 * t) * np.exp(-t / .02) + .6 * pf(branco(d, sem), 300, 2400) * np.exp(-t / .012))
def marcha(X, q0, q1, passo_, g, p0=0., p1=0.):
    """fifteen pairs of boots in step"""
    qs = np.arange(q0, q1, passo_)
    for i, q in enumerate(qs): p = p0 + (p1 - p0) * i / max(1, len(qs) - 1); X(norm(passo(i, 105) + .6 * np.pad(passo(i + 7, 150), (n(.012), 0))[:n(.12)] + .5 * passo(i + 13, 85)), int(round(q)), g + (1.5 if i % 2 else 0), p)
def sirene(d): t = T(d); f = 420 + 260 * np.sin(2 * np.pi * .42 * t - 1.2); p = 2 * np.pi * np.cumsum(f) / SR; return norm(np.sin(p) + .4 * np.sin(2 * p) + .2 * np.sin(3 * p)) * np.minimum(1, t / .3) * np.clip((d - t) / .5, 0, 1)
def gota_sopa(d, sem=0):
    y = np.zeros(n(d)); r = np.random.default_rng(sem)
    for a in np.arange(.02, d - .15, .11): k = n(a + r.uniform(0, .05)); s_ = estalo(180 + r.uniform(0, 160), 420 + r.uniform(0, 200), .07); y[k:k + len(s_)] += s_ * r.uniform(.4, 1)
    return norm(y)
def efeitos(X):
    # A1
    X.amb(zumbe(3.3, 1), 0, 106, -38); X(baque(.6, 44, 2), 38, -9); X(bigorna(1.0, 380, 3), 38, -17, .2); X(norm(papel(.3, 2)), 24, -27, -.2); X(pesado(1.7, 5), 57, -13, .2); X(baque(.6, 40, 6), 101, -10, .1)
    # B1
    X.amb(chiado(2.4, 7), 100, 164, -31, .2); [X(baque(.3, 105 + 12 * i, i), q, -8 + i, .1) for i, q in enumerate((116, 125, 134))]; [X(madeira(260 + 50 * i, .25, i), q, -13, .1) for i, q in enumerate((116, 125, 134))]; X(boing(.5, 210), 135, -17, .2); X(vapor(.8, 5, .03, .3), 136, -23, .2)
    # C1, C2
    X.amb(norm(rolar(.1, 1)) * 0, 160, 164, -60); marcha(X, 158, 240, 9.2, -15, -.4, .4); [X(tinido(1500 + 90 * (i % 4), .18, i), q, -29, .3 * (-1) ** i) for i, q in enumerate(range(166, 238, 9))]; X(ding(1760, .9), 172, -21, .2); X(pop(420, 1300), 205, -13)
    X.amb(chiado(2.2, 9), 240, 296, -34, .3); marcha(X, 240, 298, 8.6, -14, -.5, -.3); [X(norm(zunido(.3, 260, 900)), q, -22, -.5) for q in (250, 268, 285)]; X(gemido(.5, 150, .7, 8, .3), 284, -21, .3)
    # D1, D2
    X.amb(cigarra_h(3.2, 3), 296, 384, -36); [X(norm(zunido(.45, 400, 1300)), 300 + j * 21, -18, -.2 + .1 * j) for j in range(4)]; [X(madeira(180 + 14 * j, .35, j + 3), 319 + j * 21, -10, .35) for j in range(4)]; [X(baque(.25, 85, j), 319 + j * 21, -14, .35) for j in range(4)]; X(pop(380, 1100), 348, -14)
    X.amb(norm(gente_(1.9, 9, 4)), 384, 434, -35); [X(tinido(2300 + 130 * i, .25, i), q, -25, (-.5, .4, -.1, .5)[i % 4]) for i, q in enumerate((386, 393, 402, 411))]; [X(estalo(500 + 45 * i, 900 + 70 * i, .05), 388 + i * 2, -19, -.4 + .07 * i) for i in range(12)]; X(pop(300, 800), 420, -13)
    # E1
    X.amb(norm(pf(branco(3.9, 21), 500, 2600)), 434, 548, -44); [X(estalo(1100, 2300, .08), q, -20, .4 * (-1) ** i) for i, q in enumerate((441, 452, 497, 531))]; [X(estalo(420 + 26 * i, 900 + 40 * i, .045), 458 + round(i * 1.75), -19, 0) for i in range(17)]; X(ding(1568, 1.0), 488, -12); X(norm(descarga(1.6, 5)), 512, -30, .3)
    # F1, F2
    X.amb(norm(gente_(3.4, 7, 9)), 548, 648, -39); X(pop(360, 900), 560, -14, -.3); X(assobio_cai(.8, 620, 980, 3, 6.), 562, -20, -.3); X(norm(vento(.8, 6, (300, 900))), 562, -23, -.3); X(pop(420, 1050), 609, -14, .3); [X(norm(fibra(.16, i)), q, -20, .3) for i, q in enumerate((616, 625, 634, 641))]; X(ding(2093, .6), 590, -24, .2)
    # G1, G2: sneaking, then boots
    [X(passo(i, 230), q, -19, -.3 + .1 * i) for i, q in enumerate((640, 645, 650, 655, 660))]; X(norm(papel(.5, 5)), 662, -14, .3); X(norm(papel(.35, 8)), 688, -20, .3); X(gemido(.3, 210, 1.2, 4), 690, -25, .3); marcha(X, 704, 782, 8.6, -13, -.1, 0.); X.amb(norm(rolar(2.8, 4, (45, 160))), 700, 782, -25)
    # H1, H2: they stop; silence; the wall opens
    marcha(X, 782, 802, 8.6, -12); X(baque(.4, 62, 8), 803, -9); [X(tinido(1700, .2, 3), 806, -26, -.2)]; X(bate(3), 842, -15, .2); X(estalo(160, 900, .14), 846, -5, .2); X(bigorna(1.2, 300, 5), 846, -11, .2); X(pesado(1.9, 11, 40), 850, -7, .1); X(vapor(1.2, 6, .05, .45), 850, -17, .3); X(baque(.9, 38, 12), 900, -5, -.3); X(dong(110., 1.6, 3), 900, -13, -.2); X(pop(380, 1000), 899, -16)
    # I1, I2
    X.amb(zumbe(5.6, 13), 918, 1046, -33); X(norm(vento(1.6, 8, (90, 420))), 916, -20); [X(estalo(380 + 30 * i, 820 + 44 * i, .045), 934 + round(i * 1.55), -18, 0) for i in range(17)]; X(ding(1318, 1.3), 961, -12); [X(ding(1046, .25), q, -25, -.4) for q in (972, 980, 988)]; [X(bate(i), q, -14, .1) for i, q in enumerate((1000, 1007, 1014))]; X(norm(splash_h()), 1020, -18, .2); X(pop(320, 820), 1022, -13)
    # J1, J2
    X.amb(sirene(3.6), 1046, 1158, -25); [X(passo(i, 190), q, -19, .5 * (-1) ** i) for i, q in enumerate(range(1048, 1106, 6))]; X(pop(300, 900), 1059, -16); X(norm(papel(.4, 9)), 1090, -20, .4); X(baque(.4, 75, 14), 1106, -12); X(boing(.5, 180), 1108, -17); X(pop(420, 1200), 1120, -13); X(baque(1.0, 34, 21), 1138, -11); X(norm(rolar(1.4, 6, (35, 140))), 1138, -16)
    X(norm(zunido(.8, 1700, 300)), 1155, -13); X(pop(420, 1100), 1166, -14); X(baque(.6, 50, 22), 1180, -11)
    # K1, K2
    X.amb(gota_sopa(2.4, 3), 1192, 1260, -23, -.2); [X(tinido(1250, .3, i), q, -23, -.2) for i, q in enumerate((1200, 1221, 1240))]; [X(passo(i, 170), q, -20, .4) for i, q in enumerate(range(1212, 1260, 9))]; X(brilho_(('G5', 'C6')), 1240, -21, -.2)
    [X(norm(papel(.35, 20 + i)), q, -15) for i, q in enumerate((1259, 1278, 1297))]; [X(norm(zunido(.3, 500, 1500)), q, -20) for q in (1258, 1277, 1296)]; [X(clic_h(i), 1268 + round(i * 1.45), -19) for i in range(22)]; X(norm(sopro(.6)), 1288, -14); X(ding(1174, 1.0), 1301, -14)
    # L1, L2, L3
    X.amb(norm(gente_(4.2, 26, 31)), 1312, 1434, -31); X(aplauso(1.6, 5), 1318, -28); X(pop(420, 1200), 1380, -13); X(viva(1.4, 8), 1384, -25); [X(tinido(2600 + 120 * i, .3, i), q, -27, .4 * (-1) ** i) for i, q in enumerate((1330, 1352, 1398))]
    X(norm(zunido(.6, 300, 1500)), 1431, -16); X(pop(480, 1300), 1433, -15, .3); X(norm(zunido(.6, 500, 1800)), 1458, -17); X(baque(.8, 42, 32), 1470, -6); X(dong(98., 1.4, 7), 1470, -14)
    # M1, N1
    X.amb(chiado(1.1, 35), 1489, 1520, -35, -.2); X(baque(.4, 70, 33), 1480, -16); X(norm(bolhas_h(.9)), 1521, -17, .2); X(norm(fibra(.14, 3)), 1532, -20, -.2); X(norm(fibra(.14, 5)), 1541, -21, -.2)
    # N2: he knocks, the wall answers like a bell
    [X(passo(i, 200), q, -19, -.3) for i, q in enumerate((1548, 1554, 1560))]; [X(bate(i), q, -9, -.1) for i, q in enumerate((1571, 1580, 1589))]; [X(dong(155. + 12 * i, 1.0, i), q, -10, .1) for i, q in enumerate((1571, 1580, 1589))]; X(passo(2, 160), 1600, -20)
def cigarra_h(d, sem=0): return norm(cigarra(d, sem, 4300))
def clic_h(i=0): return norm(estalo(700 + 20 * (i % 3), 1500, .035))
def sopro(d): t = T(d); return norm(pf(branco(d, 3), 400, 3600) * np.minimum(1, t / .03) * np.exp(-t / .16))
def descarga(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 300, 3000) * np.minimum(1, t / .2) * np.exp(-t / .7))
def splash_h(d=.4): t = T(d); return norm(pf(branco(d, 9), 300, 5000) * np.exp(-t / .06) + .6 * np.sin(2 * np.pi * np.cumsum(90 + 260 * np.exp(-t / .04)) / SR) * np.exp(-t / .08))
def bolhas_h(d=.9):
    y = np.zeros(n(d))
    for k, a in enumerate((.02, .16, .27, .43, .55, .68)): s_ = np.sin(2 * np.pi * np.cumsum(np.linspace(300 + 70 * k, 720 + 90 * k, n(.09))) / SR) * np.hanning(n(.09)); i = n(a); y[i:i + len(s_)] += s_
    return y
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
    def valsa(b0, b1, AC, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 3) % len(AC)].split(); (t('baixo', baixo, i, c[0], .7, .9, g=-12 + g) if (i - b0) % 3 == 0 else m.ac('dedo', pizz, i, c[1:], .3, .8, g=-16 + g, pan=.2))
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['C3 E4 G4 C5', 'A2 E4 A4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4']
    furtivo(3, 7, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .4); m.mel('sopro', fagote, 3.2, 'A3:.5! C4:.5 E4:.5 C4:.5 E3:.5! G#3:.5 B3:.5', g=-16)
    base(7, 11, MAI, .9, True, .2); m.mel('sopro', assobio, 7, 'G5:.5! E5:.5 G5:.5 A5:.5 G5:1! E5:.5 C5:.5', g=-18, pan=.15, rev=-10)
    base(11, 20, ['A2 E4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4', 'A2 E4 A4 C5'], 1., True, .3); m.mel('sopro', fagote, 11, 'A3:.5! A3:.5 C4:.5 A3:.5 D4:.5! D4:.5 F4:.5 D4:.5 E4:.5! E4:.5 G#4:.5 E4:.5 A4:1! E4:.5 C4:.5 A3:1!', g=-15)
    furtivo(20, 29, ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4'], .8); m.mel('cel', celesta, 20.2, 'E6:.5! C6:.5 A5:.5 -:.5 F6:.5! C6:.5 A5:.5 -:.5 D6:.5! A5:.5 F5:.5 -:.5 E6:.5! B5:.5 G#5:.5', g=-18)
    furtivo(29, 36, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .8); m.mel('sopro', fagote, 29.2, 'A3:.5! C4:.5 B3:.5 G#3:.5 A3:1! E3:.5 F3:.5 G#3:1!', g=-16)
    base(36, 43, MAI, .8, False, 0.); m.mel('sopro', assobio, 36.3, 'E5:.5! D#5:.5 E5:.5 C5:.5 A4:1! C5:.5 D5:.5 E5:.5! C5:.5', g=-19, pan=.15, rev=-10)
    furtivo(43, 47, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .9); m.mel('dedo', pizz, 43, 'A4:.5! -:.5 G#4:.5! -:.5 G4:.5! -:.5 F#4:.5!', g=-15)
    tenso(47, 53, MEN, -.2); m.mel('sopro', metal_, 47, 'A3:1! C4:.5 B3:.5 A3:1! F3:1! G#3:1!', g=-17, pan=.1); m.rufo(800, 842, g=-22, pas=3.2)
    tenso(57, 60, ['D2 F4 A4 D5', 'E2 E4 G#4 B4'], .3); m.mel('sopro', metal_, 57, 'D4:.5! F4:.5 A4:.5 D5:1!', g=-16, pan=.1)
    m.mel('cordas', arco, 61.2, 'A3+E4+A4:2.4 F3+C4+A4:2.', g=-18); m.mel('cel', celesta, 62, 'E6:.5 C6:.5 A5:.5 E6:.5 F6:1', g=-18)
    furtivo(65, 69, ['F2 F4 A4 C5', 'E2 E4 G#4 B4'], .6); m.mel('cel', celesta, 65.2, 'A5:.5! C6:.5 F6:.5 -:.5 E6:.5! B5:.5', g=-18)
    tenso(70, 77, MEN, .4); m.mel('sopro', metal_, 70, 'E4:1! F4:.5 E4:.5 A4:1! G#4:.5 F4:.5 E4:1! D4:.5 E4:1!', g=-17, pan=.1)
    base(79, 87, MAI, .9, True, .2); m.mel('sopro', assobio, 79.4, 'E5:.5! G5:.5 C6:1! B5:.5 A5:.5 G5:1! A5:.5 C6:.5 D6:.5 B5:.5 C6:1!', g=-18, pan=.15, rev=-10)
    valsa(87, 96, ['C3 E4 G4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4'], 1.); m.mel('cordas', arco, 87, 'E5:2! G5:1 A5:2! C6:1 B5:1! A5:1 G5:1', g=-17); m.mel('cel', celesta, 87, 'C6:1! E6:1 G6:1 F6:1! A6:1 C7:1', g=-21)
    m.mel('cordas', arco, 98, 'E3+B3+G#4:1.3', g=-17)
    base(101, 103, ['C3 E4 G4 C5'], .8, True, 0.); m.mel('sopro', assobio, 101.3, 'G5:.5! E5:.5 C5:.5!', g=-18, pan=.15, rev=-10)
    furtivo(103, 107, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .6)
    m.mudo = [(0, 28), (838, 856), (1440, 1470), (1488, 1518), (1600, 1617)]
    return m
