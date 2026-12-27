# som/cena.py : sound of the soup for the man on top of the tower. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((328, 5, .3), (535, 8, .5), (846, 7, .4), (1941, 9, .6))
CAM = -15
def ding(f=1318., d=1.2): t = T(d); return norm((np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.0 * t) * np.exp(-t / .2) + .25 * np.sin(2 * np.pi * f * 3.01 * t) * np.exp(-t / .1)) * np.exp(-t / .38) * np.minimum(1, t / .002))
def grade(i=0): b = baque(.12, 150, i); y = .7 * tinido(760 + 60 * (i % 5), .22, i); y[:len(b)] += b[:len(y)]; return norm(y)          # step on an iron tread
def rajada(d, sem=0): t = T(d); return norm(vento(d, sem, (240, 900))[:n(d)] * (.55 + .45 * np.sin(2 * np.pi * t / 1.7 + sem) ** 2))
def chama(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 1800, 9000) * (np.random.default_rng(sem).random(n(d)) > .5) + .8 * np.sign(np.sin(2 * np.pi * 100 * t)) * np.abs(np.sin(2 * np.pi * 7 * t)))
def faisca(d=.25, sem=0): t = T(d); return norm(chama(d, sem) * np.exp(-t / .09))
def bipe(c, f=880., u=.055):
    """morse: '.' and '-' """
    y = []
    for k in c: d = u if k == '.' else 3 * u if k == '-' else 0; y += [np.sin(2 * np.pi * f * np.arange(n(d)) / SR) * np.minimum(1, np.minimum(np.arange(n(d)), n(d) - np.arange(n(d))) / 200.)] if d else []; y += [np.zeros(n(u if d else 2 * u))]
    return norm(np.concatenate(y))
def splat(d=.5, sem=0): t = T(d); return norm(pf(branco(d, sem), 200, 3800) * np.exp(-t / .07) + np.sin(2 * np.pi * np.cumsum(70 + 240 * np.exp(-t / .03)) / SR) * np.exp(-t / .09) * 1.3)
def notas_v(d=1.2, sem=0): return norm(papel(d, sem, 60))
def efeitos(X):
    # A1, B1: wind, iron, one light far away
    X.amb(rajada(3.2, 1), 0, 86, -23, 1.4); X(gemido(.9, 120, .85, 3), 8, -25, .3); X(norm(zunido(.7, 500, 1600)), 40, -22, -.3); X(tinido(1900, .3, 2), 27, -25, -.2); X(tinido(2100, .3, 4), 58, -26, -.2)
    X.amb(rajada(3.2, 5), 82, 176, -30); X(ding(1568, 1.1), 134, -18)
    # C1: steps, the hatch, the spoon, "cold"
    [X(passo(i, 170), q, -18, .4 - .05 * i) for i, q in enumerate(range(174, 208, 7))]; X(madeira(420, .25, 3), 217, -10, -.1); X(gemido(.25, 300, 1.3, 2), 217, -22); X(norm(espanto(.4, 3)), 224, -24, .2); X(tinido(2300, .3, 5), 262, -21, -.1); X(gole(.35), 292, -17, -.1); X(madeira(300, .3, 5), 328, -8, -.1); X(baque(.3, 90, 3), 328, -11)
    # D1: running, something falls
    X.amb(rajada(4.4, 11), 331, 463, -28); [X(grade(i + 3), q, -15 - (i % 2) * 2, -.2 + .06 * (i % 5)) for i, q in enumerate(range(334, 424, 5))]; X(assobio_cai(1.1, 1900, 480, 2), 405, -16, -.3); X(norm(passa(.5, .22, 300, 1800, .7, 4)), 434, -9, -.3); X(tinido(1700, .4, 8), 443, -18, -.2); X(baque(.4, 60, 4), 462, -20, -.3)
    # E1: cold again, slam
    X(madeira(420, .25, 7), 478, -10); X(tinido(2300, .3, 6), 500, -21, .1); X(crepita(.4, 60, 3), 494, -24); X(baque(.6, 60, 5), 535, -5); X(madeira(240, .45, 6), 535, -5); X(tinido(900, .5, 3), 536, -20); X(norm(gemido(.4, 160, .8, 7)), 556, -22, -.3)
    # G1, G2: the keyhole
    [X(passo(i, 260), q, -20, .3 - .1 * i) for i, q in enumerate((578, 584, 590))]; X(gemido(.4, 210, 1.2, 4), 594, -26, .2); X(clique_m(), 622, -20); [X(norm(zunido(.28, 700, 1900)), q, -21) for q in (655, 688)]; X(tinido(1046, .5, 3), 672, -24); [X(estalo(700 + 40 * i, 1300 + 40 * i, .04), 700 + i, -24) for i in range(9)]; X(boing(.35, 300), 712, -20)
    # H2: boots, permit, hammers up
    for i, q in enumerate(range(719, 768, 8)): X(norm(passo(i, 95) + .7 * np.pad(passo(i + 7, 130), (n(.014), 0))[:n(.12)]), q, -10 + min(3, i * .5)); X(tinido(1100 + 90 * (i % 3), .2, i), q + 2, -24, .3 * (-1) ** i)
    X(norm(papel(.5, 8)), 768, -15); X(norm(zunido(.3, 400, 1300)), 836, -19); X(bigorna(1.3, 330, 5), 846, -11); X(baque(.6, 55, 12), 846, -10); X(viva(.8, 6), 846, -23)
    # I1, I2, I3: up again, open door, sparks
    X.amb(rajada(2.0, 21), 863, 922, -27); [X(grade(i + 1), q, -15 - (i % 2) * 2, -.2 + .06 * (i % 5)) for i, q in enumerate(range(865, 918, 4))]; X(gemido(.7, 180, 1.4, 9), 924, -16, .1); [X(passo(i, 230), q, -21) for i, q in enumerate((926, 933, 940, 947))]; X.amb(chama(5.6, 31), 940, 1130, -40); [X(faisca(.25, i), q, -21, .4) for i, q in enumerate((1024, 1036, 1052, 1066, 1096, 1120))]; [X(tinido(1500, .12, 3), q, -30, -.5) for q in range(950, 1130, 15)]; X(brilho_(('C5', 'E5', 'G5', 'C6')), 1026, -18); X(norm(zunido(.3, 300, 900)), 1080, -21); X(brilho_(('C6', 'E6', 'G6')), 1106, -20, -.3)
    # J1: things fall
    X.amb(rajada(3.6, 27), 1135, 1242, -30)
    for i, q in enumerate((1154, 1174, 1197, 1221)): X(assobio_cai(.6, 1500 - 160 * i, 520, i), q, -21, -.4 + .25 * i); X(pop(520, 1300), q - 1, -19, -.4 + .25 * i); i < 3 and X(baque(.3, 60 + 8 * i, 14 + i), q + 38, -20, -.3 + .2 * i)
    # K1, K2: the wire, the radio
    X.amb(rajada(2.4, 33), 1246, 1316, -27); X(norm(rolar(1.2, 5, (200, 900))), 1252, -22, .3); X(ding(988, .8), 1284, -16); X(gemido(.8, 150, 1.6, 12), 1290, -23, -.2); X.amb(zumbe(5., 13), 1330, 1462, -31); X(norm(zunido(.9, 200, 2400)), 1338, -16); X(baque(.9, 40, 22), 1364, -11); [X(norm(zunido(.6, 300, 1300)), q, -21, .2) for q in (1364, 1375, 1386)]; X(bipe('.... . .-.. .-.. ---', 880), 1390, -21, .2); X(bipe('.... .. ', 1180, .05), 1448, -24, -.5); [X(estalo(420 + 26 * i, 900 + 40 * i, .045), 1425 + round(i * 1.5), -21) for i in range(17)]
    # L1: permit torn, hammers down
    X(fibra(.45, 9), 1474, -11); X(norm(papel(.4, 18)), 1475, -15); [(X(baque(.3, 80 + 6 * i, i), 1491 + i * 3, -13, (-.5, .5, -.7, .7)[i]), X(tinido(800 + 60 * i, .3, i), 1491 + i * 3, -21, (-.5, .5, -.7, .7)[i])) for i in range(4)]; [X(passo(i, 200), q, -21, .4 * (-1) ** i) for i, q in enumerate(range(1508, 1530, 5))]
    # P1, L2: today
    X.amb(norm(gente_(5.6, 5, 14, .2, (160, 300))), 1533, 1704, -34); [X(pop(420 + 90 * i, 900 + 160 * i), q, -18, -.3) for i, q in enumerate((1569, 1575, 1581, 1589))]; [X(pop(520 + 90 * i, 1000 + 160 * i), q, -20, .3) for i, q in enumerate((1578, 1584, 1590, 1599))]; X(pop(420, 1150), 1656, -15); X(brilho_(('E5', 'G5', 'C6')), 1688, -20, .3)
    # M1: the question, ding
    X(norm(pf(branco(.6, 19), 300, 2200) * np.hanning(n(.6))), 1714, -23, .3); X(norm(pf(branco(.6, 20), 300, 2000) * np.hanning(n(.6))), 1740, -25, .3); X(norm(zunido(.35, 300, 1500)), 1817, -22, -.2); X(ding(1318, 1.2), 1841, -15, -.3); X(ding(1046, 1.2), 1846, -17, -.3)
    # O1, O2: up, up, clunk
    X.amb(norm(motor(3.2, 31, 5)), 1856, 1938, -31); [X(tinido(620, .15, i), q, -25, .4 * (-1) ** i) for i, q in enumerate(range(1860, 1936, 11))]; X(bigorna(1.2, 260, 9), 1941, -6); X(baque(.8, 46, 31), 1941, -5); X(faisca(.4, 12), 1942, -14, .3); X(gemido(.8, 90, .7, 14), 1945, -15); X(tinido(1900, .3, 2), 1943, -18, -.2)
    X.amb(rajada(1.2, 1), 1962, 1995, -20)
def gole(d=.4): t = T(d); f = np.interp(t, [0, .10, .18, d], [420, 170, 90, 210]); return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, t / .01) * np.clip((d - t) / .12, 0, 1) + .3 * pf(branco(d, 3), 200, 900) * np.exp(-t / .1))
def zumbe(d, sem=0): t = T(d); return norm(sum(np.sin(2 * np.pi * 60 * k * t) / k for k in (1, 2, 4)) + .3 * pf(branco(d, sem), 80, 500))
def clique_m(): return norm(estalo(1400, 2600, .03) + .6 * np.pad(estalo(900, 1500, .02), (n(.01), 0))[:n(.03)])
def asa(d=.6): t = T(d); return norm(pf(branco(d, 4), 200, 1400) * np.abs(np.sin(2 * np.pi * 7 * t)) * np.exp(-t / .3))
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def valsa(b0, b1, AC, g=0., passo=3):
        """Paris waltz: bass on one, plucked chords on two and three"""
        for i in range(b0, b1):
            c = AC[((i - b0) // 3) % len(AC)].split(); (t('baixo', baixo, i, c[0], .8, .9, g=-11 + g) if (i - b0) % 3 == 0 else (m.ac('dedo', pizz, i, c[1:], .3, .8, g=-15 + g, pan=.2), t('perc', ganza, i, None, None, .4, g=-28 + g)))
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2)
    def tenso(b0, b1, AC, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .8, 1., g=-10 + g); t('baixo', baixo, i + .5, c[0], .4, .7, g=-14 + g); m.ac('cordas', arco, i, c[1:], .9, .9, g=-20 + g); t('perc', bumbo, i, None, None, 1., g=-13 + g); t('perc', caixa_, i + .5, None, None, .7, g=-23 + g)
    def base(b0, b1, AC, bv=1., g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', pizz, i + .5, c[1:], .3, .8, g=-16 + g, pan=.2); t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g)
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['C3 E4 G4 C5', 'A2 E4 A4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4']
    m.mel('cordas', arco, 2, 'A3+E4:2.8', g=-21)
    valsa(6, 21, ['A2 E4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4', 'A2 E4 A4 C5', 'E2 D4 G#4 B4'], .6); m.mel('sopro', assobio, 6, 'E5:1.5! D#5:.5 E5:1 A5:2! F5:1 G#5:1! F5:1 E5:1 C5:2! B4:1 E5:1! D5:1 B4:.7', g=-18, pan=.15, rev=-10)
    tenso(22, 30, MEN, .1); m.mel('sopro', metal_, 22, 'A4:.5! C5:.5 B4:.5 A4:.5 F4:.5! A4:.5 D5:1! C5:.5 B4:.5 E5:1! D5:.5 C5:.5 B4:.8', g=-18, pan=.1)
    furtivo(31, 35, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .3)
    furtivo(39, 47, ['A2 E4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4', 'A2 E4 A4 C5'], .6); m.mel('cel', celesta, 42, 'A5:.5! C6:.5 E6:.5 -:.5 D6:.5! F6:.5 A6:.5 -:.3 G#6:.5! E6:.5', g=-18)
    base(48, 57, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], 1.1, .5); m.mel('sopro', fagote, 48, 'A3:.5! A3:.5 E3:.5 A3:.5 C4:.5! C4:.5 A3:.5 C4:.5 E4:.5! E4:.5 C4:.5 A3:.5 G#3:.5! B3:.5 E3:.5', g=-15)
    tenso(58, 61, ['D2 F4 A4 D5'], .3); m.mel('cordas', arco, 62, 'A3+E4+A4:2.6', g=-20); m.mel('cordas', arco, 68.3, 'C4+E4+A4:2.4 F3+C4+A4:2.4 G3+D4+B4:2', g=-18); m.mel('cel', celesta, 69, 'E6:.5 C6:.5 A5:.5 E6:.5 G6:.5! E6:.5 C6:.5 A5:.5 F6:.5! C6:.5 A5:.5', g=-19)
    valsa(76, 82, ['F2 F4 A4 C5', 'C3 E4 G4 C5'], .7); m.mel('sopro', fagote, 76, 'C4:.5! F4:.5 A4:.5 C5:.5 A4:.5 F4:.5 E4:.5! G4:.5 C5:.5 G4:.5 E4:.5', g=-16)
    base(83, 97, MAI, 1., .4); m.mel('cordas', arco, 83, 'E4+G4:2 E4+A4:2 F4+A4:2 F4+B4:2 E4+C5:2 E4+A4:2 F4+A4:2', g=-19); m.mel('sopro', metal_, 89, 'G4:1! C5:.5 E5:.5 G5:1.5! E5:.5 F5:.5! G5:.5 A5:1 G5:1.5!', g=-17, pan=.1)
    valsa(98, 113, ['C3 E4 G4 C5', 'F2 F4 A4 C5', 'C3 E4 G4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4'], .7); m.mel('sopro', assobio, 98, 'E5:.5! G5:.5 C6:1 G5:1 A5:1.5! F5:.5 C6:.8 -:.2 G5:1.5! E5:.5 C6:1 B5:1.5! A5:.5 F5:1 E5:1! G5:1 C6:1', g=-18, pan=.15, rev=-10)
    furtivo(114, 120, ['A2 E4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4'], .5); m.mel('sopro', fagote, 114.2, 'A3:.5! C4:.5 B3:.5 G#3:.5 A3:.5! E3:.5 G#3:.8 -:.2 A3:.5! C4:.5 E4:.5 D4:.5 B3:.8', g=-17)
    valsa(124, 129, ['C3 E4 G4 C5', 'G2 F4 G4 B4'], .9); m.mel('cel', celesta, 124, 'E6:.5! G6:.5 C7:.5 B6:.5! G6:.5 E6:.5 F6:.5 D6:.5', g=-17); m.mel('sopro', assobio, 124, 'E5:1! G5:.5 B5:1! A5:.5 G5:1', g=-20, pan=.15, rev=-10)
    m.mudo = [(0, 27), (300, 332), (530, 580), (978, 1018), (1806, 1858), (1938, 1995)]
    return m
