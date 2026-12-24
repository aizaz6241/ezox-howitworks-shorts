# som/cena.py : sound of the calmest spot on the beach. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((217, 5, .4), (249, 7, .5), (281, 5, .4), (767, 9, .6), (942, 7, .5), (1196, 7, .5))
CAM = -15
def ondas(d, sem=0, per=3.0, f=(180, 5200)):
    """surf: each wave swells, breaks and hisses away"""
    t = T(d); u = ((t + sem * .7) % per) / per; e = np.where(u < .35, (u / .35) ** 2.2, np.exp(-(u - .35) * 4.2)); return norm(pf(branco(d, sem), f[0], 900) * (.35 + .65 * e) + .55 * pf(branco(d, sem + 1), 900, f[1]) * (.12 + .88 * e))
def marola(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 220, 1500) * (.35 + .65 * np.sin(2 * np.pi * t / 1.9 + sem) ** 4) + .25 * pf(branco(d, sem + 3), 1500, 4200) * np.sin(2 * np.pi * t / 1.3 + sem) ** 8)
def splash(d=1.0, sem=0): t = T(d); return norm(pf(branco(d, sem), 300, 7000) * np.minimum(1, t / .012) * np.exp(-t / .22) + .8 * np.sin(2 * np.pi * np.cumsum(70 + 160 * np.exp(-t / .05)) / SR) * np.exp(-t / .12))
def bracada(sem=0): d = .42; t = T(d); return norm(pf(branco(d, sem), 350, 4200) * np.minimum(1, t / .03) * np.exp(-t / .10) + .5 * np.sin(2 * np.pi * np.cumsum(240 + 260 * t / d) / SR) * np.exp(-t / .07))
def gaivota(sem=0, k=3):
    """seagull: a few falling cries"""
    r = np.random.default_rng(sem); y = []
    for i in range(k): d = .30 + .10 * r.random(); t = T(d); f = (1500 + 260 * r.random()) * (1 + .22 * np.sin(np.pi * np.minimum(1, t / d * 1.4))) * (1 - .30 * t / d); ph = 2 * np.pi * np.cumsum(f) / SR; y += [(np.sin(ph) + .45 * np.sin(2 * ph) + .2 * np.sin(3 * ph)) * np.sin(np.pi * t / d) ** .7 * (1 - i * .18), np.zeros(n(.07))]
    return norm(np.concatenate(y))
def quac(sem=0, f=250): d = .26; t = T(d); g = f * (1 - .25 * t / d); ph = np.cumsum(g) / SR % 1; return norm(pf((ph < .35) - .35 + .10 * branco(d, sem), 500, 2600) * np.minimum(1, t / .012) * np.exp(-t / .11))
def apito_g(d=.55): t = T(d); return norm(np.sin(2 * np.pi * np.cumsum(2700 + 130 * np.sign(np.sin(2 * np.pi * 34 * t))) / SR) * np.minimum(1, t / .015) * np.clip((d - t) / .05, 0, 1) + .12 * pf(branco(d, 4), 2000, 8000))
def ralo(d=1.3, sem=0):
    """last water down a plug hole"""
    t = T(d); f = 150 + 120 * np.sin(2 * np.pi * (3 + 5 * t) * t) + 160 * t / d; return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * (.4 + .6 * np.sin(2 * np.pi * (7 + 6 * t) * t) ** 2) + .55 * pf(branco(d, sem), 300, 1800) * (.5 + .5 * np.sin(2 * np.pi * 9 * t))) * np.minimum(1, t / .06) * np.clip((d - t) / .12, 0, 1)
def bolha(f=420): d = .12; t = T(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + 1.3 * t / d)) / SR) * np.sin(np.pi * t / d)
def nado(X, a, b, p, g=-14, pan=0.): [X(bracada(q % 9), q, g, pan + .15 * (-1) ** i) for i, q in enumerate(range(a, b, p))]
def efeitos(X):
    X.amb(ondas(6.9, 1), 0, 196, -29, .4); X.amb(ondas(4., 3, 1.07), 188, 290, -21); X.amb(ondas(6.2, 5), 276, 442, -29); X.amb(ondas(4.4, 7), 430, 556, -31); X.amb(marola(8.2, 9), 548, 792, -31, 1.); X.amb(ondas(3.4, 11), 784, 876, -31); X.amb(ondas(12.6, 13), 866, 1134, -30); X.amb(ondas(11.6, 17), 1180, 1520, -30); X.amb(ondas(7.2, 21), 1512, 1725, -29)
    X.amb(norm(gente_(4.4, 18, 3)), 88, 292, -33, .4); X.amb(norm(gente_(3.6, 14, 5)), 280, 440, -36); X.amb(norm(gente_(3.6, 12, 7)), 866, 972, -35)
    # A1: he swims, nothing helps
    nado(X, 6, 92, 12, -14); X(norm(zunido(.6, 900, 300)), 58, -20); X(assobio_cai(.7, 900, 420, 2), 62, -22, .2)
    # B1
    [X(passo(i, 150), q, -20, -.1) for i, q in enumerate(range(92, 196, 9))]; X(gaivota(1), 98, -25, -.5); X(quac(1), 176, -11, .2); X(quac(2, 235), 184, -13, .2); X(pop(420, 1150), 139, -17, .3)
    # C1: three slaps
    [(X(splash(1.1, 31 + i), q, g, .1), X(pancada(210, .3, .6, i), q, -13, .1), X(norm(zunido(.4, 300, 1500)), q - 11, -19)) for i, (q, g) in enumerate(((217, -11), (249, -7), (281, -10)))]
    # D1, D2: there it is
    X(norm(capim(.5, 3)), 286, -21); X(brilho_(), 304, -19); [X(tinido(1900 + 250 * i, .5, i), q, -25, .2 * (-1) ** i) for i, q in enumerate((320, 334, 348, 360))]; X(baque(.5, 62, 3), 373, -11); X(baque(.5, 58, 4), 396, -11); [X(passo(i, 160), q, -17, 0.) for i, q in enumerate(range(400, 436, 5))]; X(quac(3), 412, -14, .1); X(splash(.7, 41), 437, -12)
    # E1: by itself
    X(norm(passa(2.6, 1.2, 300, 1100, .9, 5)), 492, -22); X(gaivota(4, 2), 462, -27, .5); [X(bolha(380 + 40 * i), q, -24, .3) for i, q in enumerate((470, 506, 530))]; X(quac(5), 545, -17, .2)
    # F1: too quiet ... one eye
    X(gaivota(6, 2), 566, -31, -.7); X(tinido(1500, .8), 604, -30); X(norm(ronco(.6, 3)) * .4, 628, -30); X(estalo(500, 1300, .08), 651, -12)
    # G2, H1
    X(norm(zunido(.5, 1800, 300)), 676, -17); X(pop(500, 1200), 681, -13, .3); X(clique(.12, 1800, 9000, .01, 2), 683, -16, .3); X(espanto(.6, 3, 10), 717, -21); X(gemido(.4, 210, 1.3, 2), 744, -17); X(assobio_cai(.55, 1500, 480), 752, -15); X(splash(1.4, 51), 766, -4); X(baque(.6, 50, 7), 767, -8); [X(bolha(300 + 60 * i), 774 + i * 4, -18, -.2) for i in range(4)]; X(quac(7, 225), 786, -18, .4)
    # H2: the minutes
    nado(X, 784, 872, 10, -14); [X(madeira(700, .12, i), q, -13) for i, q in enumerate((794, 812, 823))]; [X(baque(.4, 60 - 5 * i, 9 + i), q, -11) for i, q in enumerate((794, 812, 823))]; X(norm(zunido(.9, 1300, 260)), 838, -18)
    # I1
    X(apito_g(.35), 886, -19, -.1); X(apito_g(.5), 897, -19, -.1); X(clique(.1, 1200, 7000, .01, 3), 930, -18); X(gemido(.3, 900, 1.6, 4), 932, -25); X(baque(.4, 70, 12), 941, -13)
    # J1, J2: where the water goes
    [X(norm(passa(.7, .3, 260, 1500, .8, i)), q, -17, (-.4, .4, .5, -.5)[i]) for i, q in enumerate((988, 992, 1000, 1006))]; [X(norm(passa(.8, .4, 500, 1700, .7, 6 + i)), q, -17, (-.5, .5)[i]) for i, q in enumerate((1030, 1036))]; X(norm(rolar(1.6, 5, (60, 700))), 1064, -11); X(norm(passa(1.6, .5, 200, 1700, .9, 9)), 1064, -13); X(baque(.6, 48, 13), 1068, -8); X(pop(420, 1100), 1086, -14)
    # K1, K2: plug, drain
    [X(bolha(500 + 45 * i), q, -22, .2) for i, q in enumerate((1126, 1133, 1140))]; X(estalo(200, 900, .13), 1146, -5, .1); X(norm(bolinha(.4, 2)), 1150, -18); X(ralo(1.1, 3), 1152, -12, .2); X(quac(9, 300), 1171, -12, .2); X(estalo(700, 200, .12), 1177, -9, .2)
    X(estrondo_(1.4, 3), 1192, -10); X(splash(1.3, 61), 1195, -8); X(gemido(.9, 80, .8, 6), 1196, -17); X(ralo(1.5, 8), 1200, -15); X(baque(.6, 46, 15), 1226, -7); X(tinido(980, .5), 1226, -18)
    # L1, L2
    nado(X, 1238, 1306, 8, -13); X(norm(passa(1.6, .7, 240, 1300, .9, 12)), 1254, -17, -.3); X(assobio_cai(.6, 1100, 420, 5), 1284, -18, -.3); X(pop(460, 1200), 1311, -14); X(tinido(1250, .4), 1312, -20); X(norm(zunido(.5, 400, 1800)), 1341, -14); X(pop(520, 1300), 1346, -14); X(estalo(800, 240, .10), 1355, -11, -.3)
    # M1, M2: float, wave, sideways
    X(norm(marola(1.4, 21)), 1376, -20); X(brilho_(('G5', 'C6', 'E6')), 1399, -17); [X(norm(zunido(.18, 700, 1400)), q, -23, .2) for q in (1413, 1427, 1441)]; X(pop(500, 1250), 1417, -14); nado(X, 1438, 1500, 13, -15); X(norm(zunido(.5, 500, 1700)), 1446, -17, -.2); X(splash(1.0, 71), 1486, -13); X(viva(1.0, 5), 1500, -19); X(brilho_(), 1500, -18)
    # N1, N2: alive ... the duck
    [X(norm(capim(.25, i)), q, -18) for i, q in enumerate((1520, 1528, 1536))]; X(viva(1.3, 7), 1541, -16); X(brilho_(), 1541, -18); X(norm(zunido(.3, 500, 1300)), 1566, -21); [X(tinido(2300, .7, i), q, -17, .2) for i, q in enumerate((1605, 1632, 1658))]; X(quac(11), 1607, -12, .3); X(quac(12, 235), 1614, -14, .3); X(estalo(420, 900, .08), 1643, -14); [X(passo(i, 160), q, -16) for i, q in enumerate((1665, 1669, 1673))]; X(splash(.8, 81), 1676, -11); nado(X, 1688, 1720, 12, -14)
def estrondo_(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 40, 420) * (.6 + .4 * np.sin(2 * np.pi * t * 1.7)) + .5 * pf(branco(d, sem + 1), 400, 3200)) * np.minimum(1, t / .05) * np.exp(-t / .5)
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
    tenso(2, 6, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], -.5)
    base(6, 13, MAI, .9, True, .5); m.mel('sopro', assobio, 6.2, 'E5:.5! G5:.5 C6:1! B5:.5 A5:.5 G5:1! E5:.5 G5:.5 A5:.5 G5:.5 E5:1', g=-17, pan=.15, rev=-10)
    base(13, 19, ['A2 E4 A4 C5', 'E2 E4 G#4 B4', 'F2 F4 A4 C5'], 1., True, .5); m.mel('sopro', fagote, 13, 'A3:.5! C4:.5 B3:.5 A3:.5 E3:1! G#3:.5 B3:.5 A3:.5! C4:.5 F3:1!', g=-15)
    m.mel('cordas', arco, 19.4, 'F3+C4+A4:2.2 G3+D4+B4:2.4', g=-19); m.mel('cel', celesta, 20.3, 'C6:.5! E6:.5 G6:.5 C7:1! B6:.5 G6:.5 E6:.5 D6:.5', g=-15)
    base(26, 29, ['C3 E4 G4 C5', 'G2 G4 B4 D5'], 1., True, 1.); m.mel('sopro', metal_, 26, 'G4:.5! C5:.5 E5:.5! G5:1.2!', g=-16, pan=.1)
    base(29, 37, MAI, .8, True, .3); m.mel('sopro', assobio, 29.2, 'G5:.5! E5:.5 C6:1! A5:.5 G5:.5 E5:1! D5:.5 E5:.5 G5:1! A5:.5 F5:.5 D5:1!', g=-17, pan=.15, rev=-10)
    m.mel('cel', celesta, 37.2, 'E6:1 C6:1 G5:1', g=-20)
    m.mel('cordas', arco, 45.4, 'A3+E4:1.8 G#3+D4:1.8', g=-18); m.mel('cel', celesta, 45.6, 'E6:.5! D#6:.5 E6:.5 C6:.5 A5:.5 G#5:1', g=-16); m.rufo(728, 762, g=-22, pas=3.2)
    tenso(52, 58, MEN, .5); m.mel('sopro', metal_, 52.4, 'A4:1! C5:.5 B4:.5 A4:1! E5:.5! D5:.5 C5:.5 B4:.5', g=-17, pan=.1)
    m.rufo(884, 938, g=-21, pas=3.2); furtivo(58, 62, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .5)
    base(65, 71, ['F2 F4 A4 C5', 'G2 F4 G4 B4', 'A2 E4 A4 C5'], .9, True, .3); m.mel('cel', celesta, 65.2, 'A5:.5! C6:.5 F6:.5 E6:.5 D6:.5! B5:.5 G5:.5 B5:.5 C6:1!', g=-17)
    tenso(71, 75, ['F2 F4 A4 C5', 'G2 G4 B4 D5'], .8); m.mel('sopro', metal_, 71, 'C5:.5! F5:.5 A5:1! G5:.5 B5:.5 D6:1!', g=-15, pan=.1)
    furtivo(75, 79, ['C3 E4 G4 C5', 'G2 F4 G4 B4'], 1.); m.mel('sopro', fagote, 75.3, 'C4:.5! E4:.5 G4:.5 E4:.5 D4:.5! F4:.5', g=-15)
    tenso(79, 83, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], 1.2); m.mel('sopro', metal_, 80, 'A4:.5! C5:.5 E5:1! A5:1.2!', g=-15, pan=.1)
    base(83, 87, ['A2 E4 A4 C5', 'D2 F4 A4 D5'], 1.1, True, 1.); m.mel('sopro', fagote, 83, 'A3:.5! A3:.5 C4:.5 A3:.5 D4:.5! C4:.5 A3:.5 F3:.5', g=-15)
    base(87, 91, ['F2 F4 A4 C5', 'G2 F4 G4 B4'], 1., True, .5); m.mel('cel', celesta, 87.4, 'C6:.5! F6:.5 A6:1! G6:.5 D6:.5 B5:.5', g=-16)
    m.mel('cordas', arco, 91.8, 'C3+G3+E4:2.6 F3+C4+A4:2.4', g=-17); base(96, 101, ['C3 E4 G4 C5', 'F2 F4 A4 C5', 'G2 G4 B4 D5'], 1., True, 1.); m.mel('sopro', assobio, 95.8, 'G5:.5! C6:.5 E6:1! D6:.5 C6:.5 A5:.5 C6:.5 D6:1!', g=-16, pan=.15, rev=-10)
    base(102, 105, ['C3 E4 G4 C5', 'G2 F4 G4 B4'], 1.1, True, 1.5); m.mel('sopro', metal_, 102.6, 'C5:.5! E5:.5 G5:.5! C6:1!', g=-15, pan=.1)
    furtivo(105, 111, ['A2 E4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4'], 1.); m.mel('sopro', fagote, 107.6, 'E3:.5! G#3:.5 B3:.5 D4:.5 C4:.5! B3:.5', g=-14); tenso(112, 114, ['A2 E4 A4 C5'], -.5)
    m.mudo = [(0, 26), (596, 680), (936, 970), (1712, 1725)]
    return m
