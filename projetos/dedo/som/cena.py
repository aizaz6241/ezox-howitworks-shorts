# som/cena.py : sound of the man with one finger on the window. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((727, 5, .5), (1088, 10, .9), (1345, 6, .5))
CAM = -15
def cabine(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 60, 480) + .35 * pf(branco(d, sem + 1), 480, 1500) + .12 * np.sin(2 * np.pi * 116 * t) + .08 * np.sin(2 * np.pi * 174 * t))
def ding(f=1318., d=1.2): t = T(d); return norm((np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.0 * t) * np.exp(-t / .2)) * np.exp(-t / .38) * np.minimum(1, t / .002))
def dingdong(): y = np.zeros(n(1.5)); a, b = ding(880, .9), ding(698.5, 1.0); y[:len(a)] += a; i = n(.34); y[i:i + len(b)] += b[:len(y) - i]; return norm(y)
def rangido(d=.3, f0=700, f1=1500, sem=0): t = T(d); f = f0 + (f1 - f0) * (t / d) ** 1.4 + 60 * np.sin(2 * np.pi * 34 * t); s_ = np.sin(2 * np.pi * np.cumsum(f) / SR); return norm(np.sign(s_) * np.abs(s_) ** .6 * (.7 + .3 * np.sin(2 * np.pi * 47 * t))) * np.minimum(1, t / .01) * np.clip((d - t) / .05, 0, 1)
def ventosa(): d = .12; t = T(d); return norm(np.sin(2 * np.pi * np.cumsum(900 - 5200 * t) / SR) * np.exp(-t / .03) + .5 * pf(branco(d, 4), 400, 3000) * np.exp(-t / .012))
def pianada(sem=0):
    """a grand piano slams against a wall: wooden boom and all the strings"""
    d = 2.2; t = T(d); r = np.random.default_rng(sem); y = np.zeros(len(t))
    for f in (55., 73.4, 98., 130.8, 138.6, 185., 220., 233., 311., 370., 440., 466., 587., 698.): f *= 1 + r.normal(0, .003); y += sum(np.sin(2 * np.pi * f * k * t + r.uniform(0, 6)) / k ** 1.2 for k in (1, 2, 3, 4)) * np.exp(-t / (.9 * (110 / f) ** .3)) * r.uniform(.6, 1.)
    return norm(norm(y) * .8 + .8 * np.pad(baque(.6, 48, 3), (0, len(t) - n(.6))))
def racha(): d = .5; t = T(d); y = pf(branco(d, 8), 2500, 11000) * np.exp(-t / .05); y += .7 * np.sin(2 * np.pi * 3300 * t) * np.exp(-t / .07) + .5 * np.sin(2 * np.pi * 4700 * t) * np.exp(-t / .05); k = n(.07); y[k:] += .6 * (pf(branco(d, 9), 2000, 9000) * np.exp(-t / .03))[:-k]; return norm(y)
def grilo(): 
    y = np.zeros(n(.9))
    for a in (.0, .055, .11, .46, .515, .57): s_ = np.sin(2 * np.pi * 4300 * T(.04)) * np.hanning(n(.04)); i = n(a); y[i:i + len(s_)] += s_
    return norm(y)
def clique(d=.05): return norm(estalo(900, 2200, d))
def bolha(d=.5):
    y = np.zeros(n(d))
    for k, a in enumerate((.02, .14, .27)): s_ = np.sin(2 * np.pi * np.cumsum(np.linspace(300 + 90 * k, 760 + 90 * k, n(.09))) / SR) * np.hanning(n(.09)); i = n(a); y[i:i + len(s_)] += s_
    return y
def efeitos(X):
    # cabin hum under every inside scene
    for a, b in ((0, 98), (146, 366), (420, 933), (999, 1101), (1558, 1671)): X.amb(cabine((b - a) / 30 + .2, a), a, b, -33)
    X(rangido(.16, 900, 1300, 2), 62, -27, -.4); X(norm(gemido(.5, 190, 1.2, 3, .3)), 78, -27, -.3)
    # B
    X.amb(norm(motor(1.9, 34, 3) + 2. * cabine(1.9, 5)), 97, 150, -23); X(ding(1046, .9), 122, -20); X(estalo(420, 1300, .10), 160, -16, -.3); X(ventosa(), 187, -9, -.4); X(rangido(.12, 1200, 1700, 5), 192, -24, -.4)
    # C
    X(risada(1.25, 3, 150, .15), 208, -12, .35); X(norm(zunido(.3, 1500, 500)), 246, -24); X(estalo(420, 1300, .10), 274, -15, -.3); X(ventosa(), 312, -11, -.4)
    # D
    X(pop(480, 1200), 328, -14); [X(ventosa(), 339 + i * 3, -13 - .4 * i, -.6 + .15 * i) for i in range(8)]; X(pop(400, 1300), 352, -13); X.amb(norm(vento(2.1, 6, (200, 900))), 362, 424, -22); X(ding(784, .8), 379, -21); X(espanto(.6, 4), 441, -17); X(estalo(240, 900, .12), 442, -13); [X(passo(i, 180), 456 + i * 3, -14, -.4 + .09 * i) for i in range(10)]; X(gente_(.9, 12, 5), 455, -20)
    # E
    X.amb(norm(rolar(2., 4, (90, 700))), 478, 540, -27, .3); X(ding(1046, .9), 490, -17); [X(tinido(2300 + 150 * i, .25, i), q, -29, .3) for i, q in enumerate((486, 499, 512, 528))]; X(bolha(.5), 514, -20, -.3); X(pop(420, 1100), 523, -18, -.3)
    X(ding(1046, .9), 550, -17); [X(norm(fibra(.10, i)), 545 + i * 7, -23, .2 * (-1) ** i) for i in range(8)]; X(pop(380, 1000), 583, -18); X(norm(gemido(.6, 170, 1.3, 9, .4)), 566, -24, .2)
    X(ding(1046, .9), 603, -17); [X(baque(.22, 70, i), q, -17, -.3) for i, q in enumerate((622, 633, 644, 653))]; X(assobio_cai(.35, 700, 1100, 3, 5.), 645, -24)
    X(norm(zunido(.4, 300, 1100)), 656, -17); X(ventosa(), 668, -11, -.4); X(brilho_(('G5', 'C6')), 686, -23)
    # F: squeak, slip, scream, nothing
    [X(rangido(.14, 700 + 80 * i, 1000 + 120 * i, i), q, -28 + i, -.4) for i, q in enumerate((705, 712, 719))]; X(rangido(.34, 1900, 600, 9), 729, -14, -.3); X(estalo(200, 900, .12), 731, -15)
    X(viva(1.45, 5, 40), 749, -15); X(espanto(1.2, 7, 30), 750, -17); X(norm(papel(.5, 4)), 752, -24); X(grilo(), 816, -21, .3)
    # G
    [X(passo(i, 230), q, -20, .4 - .05 * i) for i, q in enumerate((826, 832, 838))]; X(norm(fibra(.12, 3)), 860, -25, -.3); X(norm(fibra(.12, 4)), 870, -25, -.3); X(tinido(2100, .3, 5), 884, -28, .2)
    # H
    X(norm(zunido(.4, 300, 1700)), 930, -17); X(pop(260, 800), 958, -13); X(boing(.5, 210), 959, -18); [X(pop(420 + 130 * i, 1000 + 260 * i), q, -14, -.3 + .3 * i) for i, q in enumerate((978, 985, 992))]
    X.amb(norm(vento(2.3, 8, (250, 1500))), 1012, 1084, -19); X(norm(zunido(.7, 1500, 260)), 1066, -15, .4); X(pianada(2), 1088, -4)
    X.amb(norm(vento(4.6, 12, (400, 2400))), 1102, 1238, -27); X(estalo(420, 1300, .10), 1108, -17); X(assobio_cai(.6, 620, 1250, 4, 4.), 1142, -23, .1); X(pop(420, 1100), 1172, -16); X(norm(gemido(1.5, 84, 1.15, 6, .5)), 1184, -17, .3); X(pop(520, 1400), 1205, -14, .3)
    # I
    X(norm(ronco(1.0, 4)), 1246, -19); X(norm(ronco(1.0, 6)), 1296, -20); X(assobio_cai(.3, 1300, 500, 5, 0.), 1277, -22); X(baque(.4, 80, 7), 1287, -10, -.2); X(boing(.4, 160), 1288, -20); X(racha(), 1345, -6, .3); X(estalo(240, 900, .12), 1346, -14); X(norm(gemido(.6, 120, 1.4, 8, .4)), 1353, -18)
    # J, K
    [X(passo(i, 210), 1362 + i * 9, -20, -.5) for i in range(4)]; [X(ventosa(), q, -14, -.2) for q in (1404, 1414, 1424, 1434, 1444)]; X(pop(420, 1200), 1409, -17); X(rangido(.5, 500, 1100, 12), 1457, -17, -.3); X(estalo(200, 260, .25), 1493, -10); X(boing(.6, 130), 1494, -17); X(clique(), 1499, -15)
    # K2, L
    X.amb(norm(motor(1.2, 34, 9) + 2. * cabine(1.2, 15)), 1527, 1561, -23); X(ventosa(), 1580, -10, -.4); X(clique(.07), 1613, -10, .1); X(norm(pf(branco(.18, 5), 900, 4200)), 1615, -21); X(dingdong(), 1630, -15); X(rangido(.12, 1000, 1400, 7), 1656, -28, -.4)
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', pizz, i + .5, c[1:], .3, .8, g=-16 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g)
    def tenso(b0, b1, AC, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .8, 1., g=-10 + g); t('baixo', baixo, i + .5, c[0], .4, .7, g=-14 + g); m.ac('cordas', arco, i, c[1:], .9, .9, g=-20 + g); t('perc', bumbo, i, None, None, 1., g=-13 + g)
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['C3 E4 G4 C5', 'A2 E4 A4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4']
    m.mel('cordas', arco, 2, 'A3+E4:4.2', g=-23); base(6, 13, MEN, .8, False); m.mel('sopro', fagote, 7, 'A3:.5 C4:.5 E4:1 D4:.5 C4:.5 B3:1.5', g=-19)
    base(14, 20, MAI, .8, True, -1.); m.mel('sopro', assobio, 14, 'E5:.5! G5:.5 E5:.5 C5:.5 D5:.5 E5:.5 A4:1', g=-20, pan=.15, rev=-10)
    m.mel('cel', celesta, 18, 'E6:.5 D#6:.5 D6:.5 C#6:1', g=-20)
    for i in range(21, 28): c = MEN[(i - 21) // 2 % 4].split(); t('baixo', baixo, i, c[0], .8, .8 + .04 * (i - 21), g=-13 + (i - 21) * .5); m.ac('dedo', pizz, i + .5, c[1:], .3, .8, g=-16); t('perc', bumbo, i, None, None, .8, g=-15)
    tenso(28, 31, MEN, 1.); m.mel('sopro', metal_, 28, 'A4:.5! C5:.5 E5:1! D5:.5 C5:.5', g=-18)
    base(32, 36, MEN, .8, False, 0.); base(36, 40, ['F2 F4 A4 C5', 'E2 E4 G#4 B4'], .8, False, 0.); base(40, 46, ['D2 F4 A4 D5', 'E2 E4 G#4 B4'], .9, True, 0.); m.mel('sopro', fagote, 32, 'A3:1! E3:1 A3:1! E3:.5 F3:.5 F3:1! C3:1 E3:1! B2:1 D3:1! A2:1 E3:1! G#3:1', g=-17)
    m.rufo(706, 727, g=-25, pas=2.6); m.mel('cordas', arco, 46.6, 'E4+A4:1.7', g=-20)
    m.mel('cordas', arco, 50, 'A4+D#5:2.6!', g=-15); m.mel('sopro', metal_, 50, 'A4+D#5:2.4!', g=-18)
    m.mel('dedo', pizz, 55.4, 'A3:.5 -:.5 G#3:.5 -:.5 A3:.5', g=-17); m.mel('sopro', fagote, 57.6, 'E3:.5 -:.5 E3:.5', g=-18)
    base(62, 72, MAI, .9, True, -.5); m.mel('cel', celesta, 62.6, 'C6:.5! E6:.5 G6:.5 C6:.5 E6:.5 A6:1 G6:.5 E6:.5 D6:1', g=-19)
    base(74, 82, MAI, .9, True, -.5); m.mel('sopro', assobio, 75, 'G5:1! E5:.5 G5:.5 A5:1 G5:.5 E5:.5 C5:1 D5:1 G5:1!', g=-20, pan=.15, rev=-10)
    m.mel('cel', celesta, 82.5, 'E6:1 G6:1 C6:1 E6:1 A5:1 C6:1', g=-20); m.mel('cordas', arco, 82.5, 'C4+G4:3 A3+E4:3', g=-22)
    tenso(89, 91, MEN, 0.); base(91, 99, MAI, .9, True, -.5); m.mel('sopro', fagote, 91.4, 'C4:.5! E4:.5 G4:.5 E4:.5 F4:.5! A4:.5 G4:.5 F4:.5 E4:1 G4:.5 E4:.5 C4:1', g=-17); m.mel('sopro', fagote, 99.4, 'C4:.5! B3:.5 A#3:.5 A3:1', g=-16)
    base(102, 108, MAI, .8, True, -1.); m.mel('sopro', assobio, 102, 'E5:1! G5:.5 E5:.5 C5:1 D5:1 G4:1', g=-20, pan=.15, rev=-10); m.mel('cel', celesta, 108.6, 'G6:.5 E6:.5 C6:.5', g=-22)
    m.mudo = [(0, 26), (790, 828)]
    return m
