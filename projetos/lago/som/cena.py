# som/cena.py : sound of the lake story. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((48, 5, .4), (321, 7, .4), (478, 9, .9), (712, 10, .5), (1164, 10, .4))
CAM = -14
def agua(d, sem=0, f=(160, 2400), m=.5): t = T(d); return norm(pf(branco(d, sem), *f) * (1 - m + m * np.sin(2 * np.pi * t / 2.3 + sem) ** 2))
def estrondo(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 40, 420) * (.6 + .4 * np.sin(2 * np.pi * t * 1.7)) + .5 * pf(branco(d, sem + 1), 400, 3200))
def gota(sem=0): return estalo(900 + sem * 60, 2100, .10)
def splash(d=1.0, sem=0): t = T(d); return norm(pf(branco(d, sem), 300, 7000) * np.minimum(1, t / .012) * np.exp(-t / .22) + .8 * np.sin(2 * np.pi * np.cumsum(70 + 160 * np.exp(-t / .05)) / SR) * np.exp(-t / .12))
def passarinho(sem=0): d = .32; t = T(d); f = 3200 + 700 * np.sin(2 * np.pi * (9 + sem) * t) - 900 * t; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .12) * np.minimum(1, t / .01)
def efeitos(X):
    X.amb(estrondo(3.6, 1), 0, 97, -26, 1.6); X.amb(agua(3.6, 2), 0, 97, -27, 1.6); X(gemido(1.2, 70, .8, 3), 30, -19, .25); X(pop(420, 1100), 26, -17, -.3); X(explode(1.4, 2), 52, -15, .2); X(norm(zunido(.5, 1400, 300)), 70, -20)
    X.amb(agua(7., 4, (200, 1600), .7), 80, 268, -31); [X(passarinho(i), q, -27, p) for i, (q, p) in enumerate(((112, -.6), (124, .5), (160, .7), (168, .6), (205, -.5), (238, .4)))]; X(baque(.4, 70, 2), 105, -13); X(pop(500, 1200), 188, -17, -.4); X(norm(ronco(1.1, 3)), 228, -22, .1); X(norm(ronco(1.1, 4)), 250, -23, .1)
    X.amb(norm(motor(4., 24, 3)), 252, 366, -25); X.amb(norm(rolar(2.4, 2)), 252, 318, -24); X(pancada(150, 1., .8, 3), 321, -8, .1); X(tinido(900, .6, 2), 321, -17, .2); X(gemido(.8, 120, 1.3, 5), 324, -18); X(pancada(120, .9, .8, 4), 348, -9, .1); [X(madeira(300 + i * 40, .2, i), q, -20, .2) for i, q in enumerate((268, 280, 292, 304))]
    X.amb(norm(rolar(3., 5, (60, 420))), 352, 440, -18); X(norm(passa(1.1, .7, 200, 900, .8, 3)), 380, -20); X(baque(.6, 48, 6), 412, -10); [X(crepita(.5, 90, i), q, -26, .2 * (-1) ** i) for i, q in enumerate((374, 390, 404, 420))]
    X(pop(520, 1300), 441, -16); [X(gota(i % 4), q + 9, -11 - (i % 2) * 2, .1) for i, q in enumerate(range(474, 517, 7))]; X.amb(norm(vento(3.4, 7, (90, 300))), 426, 528, -29)
    X.amb(agua(4.4, 6, (300, 5200), .25), 512, 643, -20); X(pop(600, 1500), 537, -15, .4); X(explode(1.2, 5), 599, -11); X(estrondo(1.2, 8) * np.exp(-T(1.2) / .5), 601, -13); X(explode(1.6, 7), 620, -7); X(estrondo(1.5, 9) * np.exp(-T(1.5) / .6), 621, -10)
    X.amb(estrondo(4.6, 11), 640, 766, -19); X(gemido(1.6, 60, .7, 6, .5), 652, -11, .15); X(gemido(1.3, 88, .75, 8, .5), 676, -12, .1); X(splash(1.2, 3), 672, -11); X(splash(1.4, 5), 690, -8); X(explode(1.5, 9), 704, -8); X(pop(480, 1000), 668, -18, .5); X(norm(bolha()), 722, -16); X(baque(.4, 80, 3), 733, -13)
    X.amb(estrondo(4.8, 14), 750, 884, -15); X.amb(agua(4.8, 15, (240, 3600), .4), 750, 884, -18); [X(pop(330 + 55 * i, 800 + 95 * i), 800 + round(i * 2.6), -17, -.6 + .12 * i) for i in range(11)]; X(apitobarco(), 833, -14, -.2); X(fibra(.5, 4), 858, -13, .3); X(gemido(1.1, 76, .8, 12), 846, -17)
    X.amb(agua(5.4, 21, (200, 3800), .3), 868, 1021, -19); X(apitobarco(), 893, -16, .2); [X.amb(estrondo(2.8, 23), 940, 1021, -13)]; X(norm(passa(1.4, .8, 300, 1500, .8, 6)), 944, -15); X(pop(480, 1000), 976, -18, .5)
    [X(passo(q, 190), q, -21, -.3 + .1 * (q % 7)) for q in range(1008, 1046, 3)]; X(viva(1.9, 3), 1046, -13); X(aplauso(1.7, 4), 1050, -21); X(brilho_(), 1052, -17); X(tinido(1900, .8), 1052, -20)
    X.amb(agua(5.4, 31, (200, 1500), .7), 1086, 1336, -31); X(norm(ronco(1., 6)), 1098, -23); X(norm(bolha()), 1146, -17); X(estalo(240, 1500, .13), 1165, -4); X(splash(1.4, 41), 1165, -6); X(boing(.6, 170), 1168, -14)
    for i, q in enumerate((1180, 1186, 1192, 1199, 1205, 1211, 1217, 1223)): X(estalo(260 + 40 * i, 1200 + 110 * i, .11), q, -9, (-.6, .6, -.2, .7, -.7, .2, -.4, .6)[i]); X(splash(.8, 50 + i), q, -15, (-.6, .6, -.2, .7, -.7, .2, -.4, .6)[i])
    X(pop(500, 1200), 1271, -17, .4); X(brilho_(), 1272, -20, .3); X(pop(420, 1100), 1304, -16, .2); X(norm(zunido(.5, 500, 2200)), 1318, -19)
def bolha(d=.7): t = T(d); y = np.zeros_like(t); [y.__setitem__(slice(i, i + n(.09)), y[i:i + n(.09)] + (np.sin(2 * np.pi * np.cumsum(np.linspace(260 + 90 * k, 620 + 120 * k, n(.09))) / SR) * np.hanning(n(.09)))[:len(y) - i]) for k, i in enumerate((0, n(.14), n(.25), n(.40), n(.50)))]; return y
def apitobarco(d=.8): t = T(d); e = np.minimum(1, t / .03) * np.clip((d - t) / .10, 0, 1); return norm(sum(np.sin(2 * np.pi * f * k * t) / k for f in (233., 294.) for k in (1, 2, 3, 4)) * e)
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', pizz, i + .5, c[1:], .3, .8, g=-16 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g)
    def tenso(b0, b1, AC, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .8, 1., g=-9 + g); t('baixo', baixo, i + .5, c[0], .4, .7, g=-13 + g); m.ac('cordas', arco, i, c[1:], .9, .9, g=-19 + g); t('perc', bumbo, i, None, None, 1., g=-12 + g); t('perc', caixa_, i + .5, None, None, .7, g=-22 + g)
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['C3 E4 G4 C5', 'A2 E4 A4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4']
    tenso(0, 5, MEN); m.rufo(30, 86, g=-22, pas=3.4)
    base(6, 17, MAI, .8, False, 1.); m.mel('sopro', assobio, 6, 'E5:1! G5:.5 E5:.5 C5:1 D5:.5 E5:.5 A4:1.5 C5:.5 D5:1 E5:.5 D5:.5 C5:1.5', oit=0, g=-18, pan=.15, rev=-10)
    base(17, 24, ['A2 E4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4'], 1.); m.mel('sopro', fagote, 17, 'A3:.5! C4:.5 E4:.5 C4:.5 D4:.5! F4:.5 A4:.5 F4:.5 E4:.5!', g=-15)
    m.mel('cordas', arco, 24, 'A3+E4:2.4 G#3+E4:2.4', g=-19); m.mel('cel', celesta, 24.2, 'E6:.5 C6:.5 B5:.5 A5:.5 G#5:.5 B5:.5 E6:1', g=-17); m.mel('dedo', pizz, 29, 'A3:1! -:1 E3:1 -:1 A3:1', g=-15)
    for i in range(35, 42): c = MEN[(i - 35) // 2 % 4].split(); t('baixo', baixo, i, c[0], .8, .8 + .03 * (i - 35), g=-13 + (i - 35) * .7); t('perc', timpano, i, mid(c[0]) + 0, None, .6 + .06 * (i - 35), g=-15); m.ac('dedo', pizz, i + .5, c[1:], .3, .8, g=-15)
    m.rufo(560, 632, g=-20, pas=3.2)
    tenso(43, 50, MEN, .5); m.mel('sopro', metal_, 43, 'A4:1! C5:.5 B4:.5 A4:1 F4:1! A4:.5 G#4:.5', g=-17, pan=.1)
    tenso(51, 68, MEN, 1.); m.mel('sopro', metal_, 51, 'E5:1! C5:.5 A4:.5 F5:1! E5:.5 D5:.5 D5:1! F5:.5 A5:.5 G#5:1.5! E5:.5 A5:1! E5:.5 C5:.5 A5:1! G5:.5 F5:.5 F5:1! A5:.5 D5:.5 E5:2!', g=-16, pan=.1); m.rufo(900, 990, g=-20, pas=3.)
    base(68, 73, ['F2 F4 A4 C5', 'G2 G4 B4 D5', 'C3 E4 G4 C5'], 1.1, True, 1.5); m.mel('sopro', metal_, 68.4, 'C5:.5! D5:.5 E5:.5! F5:.5 G5:1.6! C6:1!', g=-15)
    base(73, 77, MAI, .7, False, .5); m.mel('sopro', assobio, 73.2, 'E5:1 G5:.5 E5:.5 C5:1 D5:.5', g=-19, pan=.15, rev=-10)
    base(78, 83, MAI, 1., True, 1.); m.mel('cel', celesta, 78, 'C6:.5! E6:.5 G6:.5 C6:.5 E6:.5 A6:.5 F6:.5 A6:.5 G6:1!', g=-14)
    base(83, 88, ['F2 F4 A4 C5', 'G2 F4 G4 B4', 'E2 E4 G#4 B4'], .9, True, .5); m.mel('sopro', assobio, 83, 'A5:1! G5:.5 F5:.5 G5:1! B5:.5 A5:.5 G#5:1!', g=-18, pan=.15, rev=-10)
    m.mudo = [(0, 26), (475, 512)]
    return m
