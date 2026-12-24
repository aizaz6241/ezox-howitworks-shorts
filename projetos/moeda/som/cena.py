# som/cena.py : sound of the barber who shaved coins. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((60, 3, .2), (411, 6, .4), (590, 6, .5), (1088, 5, .4), (1417, 10, .7), (1594, 7, .5))
CAM = -15
def agua(d, sem=0, f=(160, 2400), m=.5): t = T(d); return norm(pf(branco(d, sem), *f) * (1 - m + m * np.sin(2 * np.pi * t / 2.3 + sem) ** 2))
def splash(d=1.0, sem=0): t = T(d); return norm(pf(branco(d, sem), 300, 7000) * np.minimum(1, t / .012) * np.exp(-t / .22) + .8 * np.sin(2 * np.pi * np.cumsum(70 + 160 * np.exp(-t / .05)) / SR) * np.exp(-t / .12))
def solda_s(d, sem=0): t = T(d); g = np.random.default_rng(sem); a = suave(np.repeat(g.uniform(.15, 1, int(d * 34) + 2), n(1 / 34.) + 1)[:n(d)], 300); return norm((pf(branco(d, sem), 1800, 9000) * a + .5 * np.sign(np.sin(2 * np.pi * 100 * t)) * pf(branco(d, sem + 1), 300, 3000) * a) + .8 * crepita(d, 70, sem, d))
def fogo_s(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 60, 520) * (.75 + .25 * np.sin(2 * np.pi * 1.9 * t + sem)) + .5 * crepita(d, 26, sem, d, 700, 6000))
def labareda(sem=0): d = .8; t = T(d); return norm(pf(branco(d, sem), 90, 1500) * np.minimum(1, t / .06) * np.exp(-t / .22))
def maquina(d, f=2.4, sem=0): t = T(d); u = (t * f) % 1; return norm((np.sin(2 * np.pi * 52 * t) * np.exp(-u * 7) * 1.4 + pf(branco(d, sem), 120, 900) * np.exp(-u * 9) + .45 * pf(branco(d, sem + 1), 1500, 5000) * np.exp(-((u + .5) % 1) * 8)))
def bolha(d=.7): t = T(d); y = np.zeros_like(t); [y.__setitem__(slice(i, i + n(.09)), y[i:i + n(.09)] + (np.sin(2 * np.pi * np.cumsum(np.linspace(260 + 90 * k, 620 + 120 * k, n(.09))) / SR) * np.hanning(n(.09)))[:len(y) - i]) for k, i in enumerate((0, n(.14), n(.25), n(.40), n(.50)))]; return y
def raspa(d=.30, sem=0, f0=2600): t = T(d); u = t / d; return norm(pf(branco(d, sem), 1800, 9500) * np.sin(np.pi * u) ** .6 * (.75 + .25 * np.sin(2 * np.pi * 62 * t)) + .28 * np.sin(2 * np.pi * np.cumsum(f0 + 900 * u) / SR) * np.sin(np.pi * u))
def fio(d=.7): t = T(d); return norm(modos(d, [(3400, 1, .30), (5120, .6, .22), (7300, .35, .14)], 3) * np.minimum(1, t / .05))
def zip_(n_=18, d=.9, sem=0):
    """thumbnail over the ridges"""
    y = np.zeros(n(d) + n(.1)); g = np.random.default_rng(sem)
    for i in range(n_ * 3): k = n(d * i / (n_ * 3.)); c = clique(.03, 1500, 7000, .004, i) * (.7 + .3 * g.random()); y[k:k + len(c)] += c
    return norm(y)
def sirene(d): t = T(d); f = 760 + 260 * np.sin(2 * np.pi * 2.05 * t); p = 2 * np.pi * np.cumsum(f) / SR; return norm(np.sin(p) + .35 * np.sin(3 * p) + .15 * np.sin(5 * p))
def descarga(d=1.5): t = T(d); return norm(pf(branco(d, 3), 200, 3200) * np.minimum(1, t / .08) * np.exp(-t / .55) * (1 + .35 * np.sin(2 * np.pi * 9 * t)) + .5 * np.sin(2 * np.pi * np.cumsum(180 - 90 * np.clip(t / d, 0, 1)) / SR) * np.exp(-t / .5))
def grilo(d=.5): t = T(d); return norm(np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 26 * t) > 0) * np.sin(np.pi * t / d) ** .5)
def sininho(sem=0): return norm(modos(.8, [(1800 + 90 * sem, 1, .25), (2700 + 90 * sem, .6, .2), (4300, .3, .12)], sem))
def moedinhas(d=1.2, dens=16, sem=0):
    y = np.zeros(n(d) + n(.6)); g = np.random.default_rng(sem)
    for i in range(int(d * dens)): k = n(g.uniform(0, d)); c = moeda(.4, g.uniform(2400, 4200), i); y[k:k + len(c)] += c * g.uniform(.3, 1)
    return norm(y)
def efeitos(X):
    # A1: shaving the giant coin
    [X(raspa(.32, i, 2300 + 120 * i), q, -15, .3) for i, q in enumerate((3, 22, 41, 58))]; X(tinido(2900, .6, 1), 16, -21, -.2)
    # B1: a coin for a haircut
    X(sininho(1), 72, -22, .4); X(moeda(.8, 3000, 2), 90, -14, -.1); X(tinido(3600, .9, 3), 112, -14, -.2); X(pop(420, 1150), 119, -15); [X(passo(q, 190), q, -26, .3) for q in (118, 126, 134, 142)]
    # B2: the shave
    X(fio(.6), 144, -19, .3); X(raspa(1.15, 7, 2500), 150, -10, .2); X(moedinhas(.5, 14, 2), 170, -23, .2); X(tinido(2500, .6, 5), 188, -18, .2)
    # C1: bakery
    X(sininho(4), 192, -19, -.4); X.amb(norm(gente_(3.2, 10, 5, .1)), 196, 280, -35); [X(passo(q, 180), q, -25, -.3) for q in (190, 197, 204)]; X(moeda(.9, 2700, 4), 219, -13, .1); X(baque(.25, 90, 3), 240, -16); X(pop(420, 1150), 251, -15); X(estalo(700, 1500, .10), 258, -20, -.2)
    # C2: the heap grows
    X(moedinhas(1.2, 30, 5), 280, -17); X(norm(zunido(1.1, 300, 1700)), 280, -20); [X(tinido(2500 + 300 * i, .5, i), q, -17, -.2 + .2 * i) for i, q in enumerate((286, 296, 306, 314))]; X(risada(.7, 4, 190), 300, -22)
    # D1..D3
    X(pop(420, 1150), 322, -14); X(tinido(1900, .8, 2), 328, -14, .2); X(norm(bolha()), 334, -23, -.1); X(tinido(1500, .6, 6), 352, -17, .1)
    X(pop(460, 1250), 367, -14); X(splash(1., 4), 370, -13); [X(norm(bolha()), q, -19, p) for q, p in ((378, -.3), (392, .3))]; X.amb(agua(1.8, 6, (300, 2600), .6), 362, 410, -27)
    X(pop(500, 1350), 411, -13); X(brilho_(), 430, -14); X(descarga(1.3), 444, -13, .1)
    # E1: the coins shrink
    [(X(estalo(900 - 130 * i, 420 - 50 * i, .12), 459 + i * 9, -11, -.4 + .25 * i), X(moeda(.4, 2400 + 380 * i, i), 460 + i * 9, -20, -.4 + .25 * i)) for i in range(4)]
    # E2, E3: the king
    X.amb(norm(vento(3.2, 5, (120, 420))), 505, 620, -36); X(moeda(.6, 3000, 9), 520, -20, .2); X(norm(fagote(mid('E3'), .35)), 547, -17); X(norm(fagote(mid('D#3'), .5)), 566, -16); X(boing(.4, 160), 578, -20); X(baque(.5, 60, 4), 588, -12); [X(boing(.22, 240 + 40 * i), 592 + i * 8, -23, (-1) ** i * .4) for i in range(4)]; X(pop(380, 1000), 604, -15)
    # F1..F3: the search
    X(apito(.5, (88, 91), 3), 628, -17, .2); [X(passo(q, 170), q, -17 + .05 * (q - 630), -.4 + .16 * (q % 6)) for q in range(630, 682, 3)]; X(pop(420, 1150), 648, -15); [X(madeira(210, .3, i), q, -14, -.3) for i, q in enumerate((656, 661, 666))]
    X(gemido(.7, 130, 1.4, 4), 682, -13, -.2); X(madeira(150, .4, 5), 690, -13); X(pop(380, 1000), 688, -16)
    X(capim(.9, 4), 706, -17, .1); X(capim(.5, 6), 720, -17, .1); X(pop(300, 900), 730, -13); X(norm(fagote(mid('C3'), .45)), 739, -14)
    # G1, G2: the mint
    [X(passo(q, 170), q, -21, -.6 + (q - 756) * .022) for q in range(756, 808, 4)]; X.amb(fogo_s(4.6, 3), 756, 884, -29, .5); X(gemido(.8, 80, .8, 6), 756, -18, .2); X(pancada(150, .8, .8, 4), 774, -12, .2); X(gemido(1.1, 76, .8, 8), 790, -19, .2); X(pancada(150, .8, .8, 6), 822, -13, .2)
    X.amb(solda_s(1.9, 5), 832, 886, -20, .2); X(fio(.6), 832, -20, .2); X(celesta(mid('E6'), 1.), 864, -15); X(pop(500, 1300), 853, -17)
    # H1, H2: a shiny new coin
    X(sininho(2), 888, -21, -.3); X(moeda(.8, 3100, 5), 904, -14); X(moeda_gira(.6, 3), 914, -18); X(brilho_(), 928, -13); X(pop(420, 1150), 930, -15); X(tinido(3300, .8, 1), 968, -16, -.1); X(tinido(3900, .8, 2), 994, -17, .1); X(fio(.5), 1008, -19, .2); X(raspa(.70, 9, 2500), 1014, -9, .2); X(moedinhas(.4, 14, 7), 1026, -22, .2)
    # I1..I3: the bakery goes quiet
    X(sininho(4), 1046, -20, -.4); X.amb(norm(gente_(1.8, 14, 5, .2)), 1048, 1090, -31); X(moeda(.9, 2700, 4), 1062, -13, .1); X(norm(fagote(mid('A2'), .5)), 1077, -16); X(espanto(.6, 3, 10), 1089, -19); [X(passo(q, 220), q, -26, p) for q, p in ((1092, -.5), (1097, .4), (1103, -.2))]; X(grilo(.45), 1122, -21, .4); X(grilo(.40), 1134, -23, .4); X(norm(zunido(.2, 700, 1500)), 1143, -18); X(fio(.4), 1146, -22, .3)
    # J1, J2: the lines
    X(gemido(.6, 210, 1.2, 4), 1196, -20, .1); X(norm(zunido(.8, 300, 1200)), 1200, -17); X(tinido(2700, 1., 2), 1224, -13, .3); X(pop(500, 1400), 1230, -13); X(raspa(.72, 12, 2300), 1261, -9, .3); X(moedinhas(.4, 14, 9), 1274, -22, .3); X(norm(zunido(.25, 900, 2000)), 1287, -18, .3); X(pancada(120, 1., .8, 3), 1291, -10)
    # K1: thumb; K2: alarm
    X(zip_(24, 1.32, 3), 1320, -9, .1); X(brilho_(), 1376, -15); X(pop(460, 1250), 1374, -14); [X(passo(q, 240), q, -23, .5) for q in (1400, 1406, 1411)]; X(tinido(2300, .4, 3), 1412, -13); X.amb(sirene(1.2), 1416, 1446, -17, .1); X(baque(.6, 46, 5), 1416, -9)
    # L1
    X(assobio_cai(.9, 700, 1500), 1456, -20, .1); X(pop(420, 1150), 1453, -16); X(pop(600, 300), 1486, -15); X(clique(.12, 800, 6000, .01, 3), 1488, -13); X.amb(sirene(1.3), 1490, 1526, -25); X(pop(500, 1350), 1494, -15)
    # M1, M2: the toilet becomes money
    X.amb(fogo_s(4.2, 7), 1528, 1642, -27); [X(clique(.14, 700, 5000, .012, i), q, -21, -.2) for i, q in enumerate(range(1530, 1592, 6))]; X(gemido(1., 110, .8, 5), 1540, -19); X(pop(420, 1150), 1552, -15); X(splash(1.1, 6), 1586, -10); X(labareda(4), 1590, -11); X(descarga(1.2), 1596, -15, .1); X(moedinhas(.9, 22, 3), 1606, -16)
    X(norm(zunido(.3, 500, 1100)), 1614, -20); X(pop(300, 700), 1622, -13); X(norm(fagote(mid('G#2'), .5)), 1624, -13); X(moeda(.7, 2600, 6), 1637, -19, .2)
    # N1: back in the chair
    [X(raspa(.32, 20 + i, 2300 + 120 * i), q, -17, .3) for i, q in enumerate((1662, 1682, 1702, 1719))]; X(tinido(3400, .7, 4), 1650, -18, -.4); X(pop(420, 1150), 1660, -16)
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', pizz, i + .5, c[1:], .3, .8, g=-16 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g)
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2)
    def tenso(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .8, 1., g=-9 + g); t('baixo', baixo, i + .5, c[0], .4, .7, g=-13 + g); m.ac('cordas', arco, i, c[1:], .9, .9, g=-20 + g); t('perc', bumbo, i, None, None, 1., g=-12 + g); t('perc', caixa_, i + .5, None, None, .7, g=-23 + g)
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['C3 E4 G4 C5', 'G2 F4 G4 B4', 'A2 E4 A4 C5', 'F2 F4 A4 C5']
    # A..C: light and cheeky
    furtivo(2, 5, ['C3 E4 G4 C5']); base(5, 9, MAI, .9, True, .5); m.mel('sopro', assobio, 5.2, 'G5:.5! E5:.5 G5:.5 A5:.5 G5:1! E5:.5 C5:.5', g=-18, pan=.15, rev=-10)
    furtivo(9, 13, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .5); m.mel('sopro', fagote, 9.6, 'A3:.5! B3:.5 C4:.5 A3:.5 E4:1! D4:.5', g=-15)
    base(13, 19, MAI, 1., True, 1.); m.mel('sopro', assobio, 13.2, 'E5:.5! G5:.5 C6:1 B5:.5! G5:.5 D5:.5 F5:.5 E5:1!', g=-18, pan=.15, rev=-10)
    m.rufo(282, 318, g=-22, pas=3.); m.mel('cel', celesta, 19, 'C5:.4! E5:.4 G5:.4 C6:.4 E6:.5!', g=-16)
    # D: three months, each one richer
    base(21, 24, ['F2 F4 A4 C5'], .9, True, 0.); m.mel('sopro', metal_, 21.6, 'C5:.5! F5:.5 A5:.8!', g=-18, pan=.1); base(24, 27, ['G2 F4 G4 B4'], 1., True, .8); m.mel('sopro', metal_, 24.6, 'D5:.5! G5:.5 B5:.8!', g=-17, pan=.1); base(27, 30, ['C3 E4 G4 C5'], 1.1, True, 1.5); m.mel('sopro', metal_, 27.5, 'E5:.4! G5:.4 C6:1.4!', g=-15, pan=.1)
    # E: it shrinks; the king
    furtivo(30, 34, ['A2 E4 A4 C5', 'F2 F4 A4 C5'], .5); m.mel('cel', celesta, 30.6, 'A5:.6! F5:.6 D5:.6 B4:.6!', g=-16); m.mel('sopro', metal_, 34, 'C4+E4:.5! C4+E4:.25 C4+E4:.25 G4+C5:1!', g=-18); furtivo(36, 39, ['E2 E4 G#4 B4'], .5)
    # F: the search
    tenso(42, 50, MEN, .3); m.mel('sopro', metal_, 42.2, 'A4:.5! C5:.5 E5:.5 C5:.5 F5:1! E5:.5 D5:.5 E5:.5! G#4:.5 B4:.5 E5:.5', g=-17, pan=.1)
    # G: she has an idea
    furtivo(50, 55, ['A2 E4 A4 C5', 'D2 F4 A4 D5'], .5); m.mel('dedo', pizz, 52, 'A3:1 C4:1 E4:1', g=-16); m.mel('cel', celesta, 55.4, 'E5:.5 G#5:.5 B5:.5 E6:1!', g=-16); m.mel('cordas', arco, 55, 'E3+B3:3.6', g=-23)
    # H: easy money again
    base(59, 69, MAI, 1., True, .8); m.mel('sopro', assobio, 59.4, 'G5:.5! E5:.5 G5:.5 A5:.5 G5:1! E5:.5 C5:.5 D5:.5! E5:.5 F5:.5 D5:.5 G5:1! E5:.5 G5:.5 C6:1!', g=-18, pan=.15, rev=-10)
    furtivo(69, 72, ['C3 E4 G4 C5']); m.mel('sopro', fagote, 71.6, 'G3:.5! F#3:.5', g=-15)
    # I3..J: caught
    tenso(79, 87, ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4'], -.5); m.mel('sopro', metal_, 81.8, 'A4:.5! C5:.5 E5:1.2! D5:.5 F5:.5 E5:1!', g=-17, pan=.1)
    # K, L: in your hand
    furtivo(88, 93, ['F2 F4 A4 C5', 'G2 F4 G4 B4'], .5); m.mel('cel', celesta, 91.8, 'C6:.4! E6:.4 G6:.8!', g=-16); base(97, 101, ['F2 F4 A4 C5', 'G2 F4 G4 B4'], .8, True, .3); m.mel('sopro', assobio, 97.4, 'A5:.5! C6:.5 B5:.5 G5:.5 E5:1!', g=-19, pan=.15, rev=-10)
    # M: the toilet
    base(102, 107, ['C3 E4 G4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4'], 1., True, .8); m.mel('sopro', metal_, 102, 'C5:.5! E5:.5 G5:1! A5:.5 G5:.5 F5:.5 D5:.5', g=-16, pan=.1)
    furtivo(107, 109, ['G2 F4 G4 B4']); base(109, 114, MAI, .9, True, .3); m.mel('sopro', assobio, 110.2, 'G5:.5! E5:.5 G5:.5 A5:.5 G5:.5 E5:.5', g=-18, pan=.15, rev=-10)
    m.mudo = [(0, 26), (586, 626), (1088, 1186), (1410, 1447), (1700, 1730)]
    return m
