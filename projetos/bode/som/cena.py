# som/cena.py : sound of the goat that knows. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((168, 5, .4), (235, 4, .3), (257, 4, .3), (273, 6, .5), (953, 9, .7), (1088, 5, .3), (1487, 13, .9), (1667, 5, .4))
CAM = -15
def _voz(f, d, form, sem=0, asp=.05):
    """buzzy voice through three formants"""
    t = T(d); ph = np.cumsum(f) / SR % 1; s = (1 - 2 * ph) + asp * branco(d, sem) * 3; return norm(sum(g * norm(pf(s, a * .82, a * 1.22)) for a, g in form))
def be(d=.55, f0=330., sem=0):
    """goat: shaky bleat"""
    t = T(d); f = f0 * (1 + .10 * np.sin(np.pi * t / d) - .12 * t / d) * (1 + .055 * np.sin(2 * np.pi * 8.5 * t)); return _voz(f, d, ((620, 1.), (1500, .75), (2700, .45)), sem, .10) * (.45 + .55 * np.sin(2 * np.pi * 8.5 * t + .5) ** 2) * np.minimum(1, t / .03) * np.clip((d - t) / .10, 0, 1)
def mu(d=1.0, f0=118., sem=0): t = T(d); f = f0 * (1 + .22 * np.sin(np.pi * np.minimum(1, t / d * 1.1)) - .10 * t / d); return _voz(f, d, ((260, 1.), (640, .6), (1900, .12)), sem, .04) * np.minimum(1, t / .08) * np.clip((d - t) / .22, 0, 1)
def arroto(d=.42): t = T(d); f = 74 + 26 * np.sin(np.pi * t / d) + 9 * np.sin(2 * np.pi * 21 * t); return _voz(f, d, ((330, 1.), (780, .8), (1700, .25)), 5, .25) * np.minimum(1, t / .02) * np.clip((d - t) / .10, 0, 1)
def casco_(i=0): return norm(passo(i, 420) + .5 * np.pad(madeira(700 + 40 * (i % 4), .08, i), (0, max(0, n(.12) - n(.08))))[:n(.12)])
def mastiga(d, sem=0): t = T(d); return norm(crepita(d, 80, sem, 9., 700, 4200)) * (np.sin(2 * np.pi * 2.4 * t) > .1)
def estrondo_e(d, sem=0, q_=.5): t = T(d); return norm(pf(branco(d, sem), 35, 380) * (.65 + .35 * np.sin(2 * np.pi * 2.3 * t)) + .4 * pf(branco(d, sem + 1), 400, 2600)) * np.minimum(1, t / .06) * (np.exp(-t / q_) if q_ else 1.)
def passarinho_e(sem=0): d = .32; t = T(d); f = 3200 + 700 * np.sin(2 * np.pi * (9 + sem) * t) - 900 * t; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .12) * np.minimum(1, t / .01)
def aguia(d=.9): t = T(d); f = 2500 - 900 * t / d + 60 * np.sin(2 * np.pi * 26 * t); return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) + .35 * pf(branco(d, 4), 1800, 4200)) * np.minimum(1, t / .05) * np.exp(-t / .4)
def pedra_rola(d, sem=0): return norm(crepita(d, 45, sem, 9., 250, 2600) + .4 * pf(branco(d, sem), 90, 500))
def raspa(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 180, 1500) * (.7 + .3 * np.sin(2 * np.pi * 11 * t)) + .5 * pf(branco(d, sem + 1), 60, 260)) * np.minimum(1, t / .04) * np.clip((d - t) / .08, 0, 1)
def nota_v(d=1.6, f0=880.):
    t = T(d); return norm(sum(np.sin(2 * np.pi * f0 * r * t + 3 * np.sin(2 * np.pi * 5 * t) * .02) * np.exp(-t / (.9 / r)) for r in (1, 1.5, 2.01, 3.02))) * np.minimum(1, t / .05)
def tique_t(i=0): return norm(clique(.05, 2200 + 300 * (i % 2), 9000, .004, i))
def ovni(d, sem=0): t = T(d); return norm(np.sin(2 * np.pi * np.cumsum(420 + 60 * np.sin(2 * np.pi * 5 * t) + 90 * np.sin(2 * np.pi * .7 * t)) / SR) + .4 * pf(branco(d, sem), 700, 2600))
def efeitos(X):
    # A1, B: on the nose
    X.amb(norm(vento(6.2, 2, (160, 700))), 0, 186, -27, .4); X.amb(mastiga(2.6, 3), 2, 78, -25, .1); X(be(.42, 340, 1), 78, -19, .1); X(aguia(), 88, -27, -.5); X(gemido(.8, 150, 1.2, 4), 60, -25); X(gemido(.7, 170, 1.3, 6), 112, -24, .2); X.amb(mastiga(1.5, 8), 118, 156, -27, .1)
    X(boing(.45, 260), 167, -14, .1); X(norm(zunido(.45, 500, 1900)), 168, -17, .2); X(be(.5, 360, 3), 177, -16, .3); X(pedra_rola(.8, 5), 170, -24, .1)
    # C: the thief
    X.amb(norm(pf(branco(8., 41), 300, 1800)), 180, 290, -44); [X(passarinho_e(i), q, -27, p) for i, (q, p) in enumerate(((190, -.5), (203, .5), (398, -.6)))]
    X(norm(zunido(.25, 600, 1800)), 223, -19, .3); X(estalo(600, 1600, .10), 235, -10, .2); X(norm(papel(.25, 3)), 236, -19, .2); X(norm(zunido(.25, 1500, 500)), 243, -22, .3); X(norm(zunido(.25, 600, 1800)), 247, -19, -.3); X(estalo(700, 1750, .10), 257, -10, -.2); X(norm(papel(.35, 5)), 257, -14, -.2); X(norm(zunido(.25, 600, 1800)), 267, -18, .1); X(estalo(240, 1500, .13), 273, -7); X(boing(.5, 200), 274, -14); X(baque(.5, 62, 3), 280, -9, -.2); X(madeira(240, .3, 2), 280, -13, -.2); X(be(.35, 380, 5), 283, -17, .2)
    [X(casco_(i), q, -19 - (i % 2) * 2, -.4 + .8 * (q - 290) / 70) for i, q in enumerate(range(290, 360, 4))]; X(pedra_rola(1.0, 9), 318, -22, .3); X(be(.4, 330, 7), 334, -20, .5); X(norm(zunido(.3, 1200, 400)), 358, -20, .6); X(pop(420, 1100), 362, -14, .6)
    [X(casco_(i + 3), q, -17, .5 - .1 * i) for i, q in enumerate((370, 374, 378, 383))]; X(gemido(.35, 210, 1.4, 11), 391, -20, .2); X(arroto(), 411, -7, .2)
    # D: after it
    [X(capim(.18, i), q, -22, -.3) for i, q in enumerate((424, 431, 438))]; [X(casco_(i), q, -21, .3) for i, q in enumerate((424, 429, 434, 439))]; X(norm(papel(.3, 13)), 443, -18, -.3); X(be(.3, 320, 9), 446, -18, .3)
    X(assobio_cai(1.1, 1500, 420, 3, 5.), 462, -17); X.amb(raspa(1.4, 4), 460, 500, -21); X(boing(.4, 240), 452, -18, .3); X(norm(vento(1.4, 9, (300, 1200))), 462, -23)
    X.amb(norm(vento(1.8, 10, (160, 700))), 500, 548, -27); [X(gemido(.28, 170 + 20 * (i % 2), 1.3, 20 + i), q, -21, -.2 + .1 * i) for i, q in enumerate((506, 517, 528, 539))]; X.amb(mastiga(1.4, 12), 504, 546, -28)
    X.amb(norm(vento(3.4, 11, (120, 600))), 546, 716, -26); [X(casco_(i), q, -20) for i, q in enumerate((548, 557, 566, 575))]; X(boing(.4, 220), 578, -18); X(norm(passa(1.1, .6, 200, 1100, .8, 3)), 580, -19); [X(casco_(i), q, -26, .1) for i, q in enumerate((593, 600, 607, 614, 621, 628))]
    X(estrondo_e(1.6, 3, .8), 637, -17); [X(passo(i, 170), q, -21, -.3) for i, q in enumerate((632, 641, 650, 659))]; [X(pop(380 + 120 * i, 1000 + 200 * i), q, -14, .3) for i, q in enumerate((665, 678, 691))]
    # E, F: the tunnel
    X.amb(norm(vento(5.4, 14, (70, 320))), 716, 920, -24); [X(passo(i, 150), q, -17 - (i % 2), -.1) for i, q in enumerate(range(724, 806, 9))]; X(clique(.05, 1500, 8000, .003, 3), 718, -12, .2); [X(gota_e(i), q, -23, p) for i, (q, p) in enumerate(((745, .6), (782, -.6), (836, .5), (858, -.4)))]; X(pop(420, 1100), 738, -16); X(baque(.6, 60, 5), 817, -13); X(pop(500, 1200), 840, -17, .3)
    X(be(.45, 330, 12), 868, -15, .2); X.amb(mastiga(1.4, 15), 874, 916, -24); X(norm(zunido(.4, 500, 1700)), 892, -19); X(brilho_(('E6', 'A6')), 895, -20)
    # G: cow, lid, boxes, letter
    X(raspa(.4, 8), 921, -17, -.3); X(pop(420, 1100), 926, -16); X(assobio_cai(.5, 1700, 500, 5, 7.), 939, -15, .3); X(pancada(90, 1.0, .5, 7), 953, -6, .2); X(madeira(150, .5, 3), 953, -8, .2); X(gemido(.7, 95, .7, 31), 955, -17); X(mu(.75), 958, -10, .3); X(be(.25, 420, 15), 955, -18, -.1)
    X(raspa(.65, 11), 978, -10, .2); X(baque(.5, 50, 9), 994, -12, .3); X(gemido(.6, 240, 1.5, 33, .3), 997, -17); X(tinido(1500, .7), 1013, -15); X(pancada(260, .8, .3, 9), 1014, -17); X(gemido(.45, 160, 1.4, 35), 1032, -18); X(madeira(420, .25, 5), 1047, -15); X(brilho_(('C6', 'E6', 'G6', 'C7', 'E7'), .06, 1.6), 1048, -13); X(norm(zunido(.4, 500, 2100)), 1046, -20)
    X(norm(papel(.25, 17)), 1086, -13, .2); X(estalo(600, 1600, .10), 1086, -11, .2); X(be(.4, 300, 18), 1092, -15, .3); X(pop(460, 1200), 1108, -15); [X(pop(700, 1500), q, -24) for q in (1112, 1117)]; X.amb(mastiga(1.0, 19), 1118, 1150, -29, .3)
    # H: ten thousand years
    [X(tique_t(i), q, -15 + min(3, i * .08), .3 * (-1) ** i) for i, q in enumerate([1158, 1166, 1174, 1181] + [round(1186 + 2.6 * k) for k in range(20)])]; [X(norm(passa(.45, .22, 260, 1500, .8, 30 + i)), 1184 + round(10.4 * i), -21, .5 * (-1) ** i) for i in range(5)]; X(pop(420, 1100), 1187, -15, .3); X(nota_v(1.2, 660), 1238, -17)
    X.amb(ovni(3.6, 3), 1240, 1350, -34, .8); X(norm(passa(1.2, .6, 500, 1700, .7, 41)), 1268, -25, .5); X(nota_v(1.6, 523), 1246, -22)
    # I: photo, fear, blast
    X.amb(norm(pf(branco(2.6, 47), 100, 500)), 1345, 1416, -40); X(norm(papel(.4, 21)), 1350, -21); X(norm(zunido(.3, 500, 1500)), 1387, -17); X(norm(papel(.3, 23)), 1390, -16); X(pop(320, 760), 1398, -14)
    [X(tinido(1900 + 90 * i, .25), q, -20, .2) for i, q in enumerate((1410, 1418, 1426))]; X.amb(norm(vento(2.2, 21, (140, 600))), 1414, 1476, -26); X(gemido(.8, 100, .8, 41), 1436, -21); X(pop(420, 1100), 1435, -16, .2); X(pop(300, 700), 1416, -16)
    X(clique(.06, 700, 5000, .006, 5), 1484, -8, -.3); X(explode(2.2, 3), 1487, -1); X(estrondo_e(2.2, 13, .9), 1488, -5); X(baque(.9, 38, 15), 1487, -2); [X(baque(.25, 90 + 9 * i, i), q, -17, (-.6, .5, -.2, .7, .1)[i]) for i, q in enumerate((1504, 1509, 1514, 1520, 1527))]; X(pedra_rola(1.4, 25), 1500, -17)
    # J: scarf in the wind, the box goes down
    X.amb(norm(vento(2.4, 31, (140, 620))), 1540, 1624, -23); X(gemido(.8, 130, .8, 43), 1584, -20); X(gemido(.6, 150, .8, 45), 1602, -21); X(pancada(190, .7, .4, 11), 1618, -13); X(pop(420, 1100), 1581, -17); X(nota_v(1.4, 587), 1596, -21)
    # K: half a hat
    X.amb(norm(pf(branco(2.6, 49), 300, 1800)), 1620, 1682, -44); X(norm(zunido(.25, 600, 1500)), 1622, -20); X(pop(500, 1200), 1628, -17); X.amb(mastiga(1.4, 27), 1640, 1676, -23, .3); X(boing(.6, 170), 1667, -13); X(be(.4, 330, 21), 1674, -15, .3); X(estalo(600, 1600, .10), 1679, -13, .2)
    X.amb(norm(vento(2.6, 2, (160, 700))), 1680, 1749, -27, .1); X(gemido(.6, 170, 1.3, 47), 1692, -24, .2); X.amb(mastiga(1.0, 29), 1716, 1749, -26, .1); X(be(.42, 340, 23), 1727, -20, .1)
def gota_e(i=0): return estalo(1100 + 90 * i, 2400, .09)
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
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['C3 E4 G4 C5', 'A2 E4 A4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4']; DO = ['C3 E4 G4 C5', 'G2 F4 G4 B4']
    base(2, 10, MAI, .8, False, .2); m.mel('sopro', fagote, 5.2, 'C3:.5! G3:.5 E3:.5 G3:.5 A3:.5! E3:.5 C4:.5 A3:.5', g=-16)
    base(12, 19, DO + ['F2 F4 A4 C5'], 1., True, .4); m.mel('sopro', assobio, 12.2, 'E5:.5! G5:.5 C6:1! B5:.5 G5:.5 A5:.5! G5:.5 F5:.5 D5:.5 E5:.5! C5:.5', g=-17, pan=.15, rev=-10)
    base(19, 25, ['C3 E4 G4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4'], 1.1, True, .9); m.mel('sopro', fagote, 19.2, 'C4:.25! D4:.25 E4:.25 F4:.25 G4:.5! E4:.5 A4:.25! G4:.25 F4:.25 E4:.25 D4:.5! F4:.5 G4:.5 B4:.5! C5:1!', g=-14)
    furtivo(25, 27, ['C3 E4 G4 C5'], .5)
    furtivo(28, 31, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], 1.); m.mel('sopro', fagote, 28.2, 'A3:.5! C4:.5 B3:.5 G#3:.5 A3:1!', g=-15)
    base(31, 36, ['A2 E4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4'], 1., True, .5); m.mel('sopro', fagote, 31., 'A3:.5! E4:.5 D4:.5 C4:.5 D4:.5! F4:.5 E4:.5 D4:.5 E4:.5! G#4:.5', g=-15)
    for i in range(36, 43): t('perc', timpano, i, mid('F2' if i < 40 else 'G2'), None, .4 + .07 * (i - 36), g=-17); t('baixo', baixo, i, 'F2' if i < 40 else 'G2', .9, .7 + .04 * (i - 36), g=-13)
    m.mel('cordas', arco, 36.6, 'C4+F4+A4:1.8 D4+F4+A4:1.7 D4+G4+B4:1.8 F4+G4+B4:1.1', g=-17); m.mel('sopro', metal_, 38.8, 'A4:1! B4:1! D5:1.4!', g=-17, pan=.1); m.rufo(590, 636, g=-23, pas=3.4)
    m.mel('cordas', arco, 42.5, 'C3+G3+C4+E4:2.4! Ab3+C4+Eb4:2.3', g=-17); m.mel('sopro', metal_, 42.5, 'C5:2! Eb5:1.6!', g=-17, pan=.1); t('perc', timpano, 42.5, mid('C2'), None, 1., g=-11)
    furtivo(48, 54, ['A2 E4 A4 C5', 'E2 E4 G#4 B4', 'F2 F4 A4 C5'], .8); m.mel('cordas', arco, 48, 'A3+E4:1.9 G#3+E4:1.9 A3+F4:1.6', g=-21); m.mel('cel', celesta, 48.6, 'E6:.5! D#6:.5 E6:1! B5:.5! A5:.5 G#5:1!', g=-18)
    m.mel('sopro', fagote, 55.3, 'E3:.5! Eb3:.5 D3:.5 C#3:1.2!', g=-14)
    furtivo(58, 61, ['A2 E4 A4 C5', 'B2 F#4 A4 D#5'], .6); m.mel('cel', celesta, 58.2, 'A5:.5! C6:.5 E6:.5! F#6:.5 G6:1!', g=-16)
    base(61, 63, ['E2 E4 G#4 B4'], .9, True, .2)
    m.mel('cordas', arco, 65.3, 'F3+C4+A4:1.9 G3+D4+B4:1.6 A3+E4+C5:1.7 G3+E4+C5:1.4', g=-18); m.mel('cel', celesta, 65.4, 'A5:.5! C6:.5 F6:.5 A6:.5 G6:.5! D6:.5 B6:.5 G6:.5 C6:.25! E6:.25 G6:.25 C7:.75! E7:1!', g=-16)
    base(71, 77, ['C3 E4 G4 C5', 'E2 E4 G#4 B4', 'F2 F4 A4 C5'], .8, True, .1); m.mel('sopro', fagote, 71.6, 'G3:.5! E3:.5 C3:.5! -:.5 G#3:.5! B3:.5 A3:1! C4:.5 A3:.5', g=-16)
    for i in range(77, 83): t('baixo', baixo, i, ('F2', 'F2', 'G2', 'G2', 'A2', 'A2')[i - 77], .8, .8, g=-12); m.ac('dedo', pizz, i + .25, ('A4', 'C5'), .15, .7, g=-18); m.ac('dedo', pizz, i + .5, ('C5', 'E5'), .15, .7, g=-18); m.ac('dedo', pizz, i + .75, ('A4', 'C5'), .15, .7, g=-18)
    m.mel('cordas', arco, 79, 'F4+A4:1 G4+B4:1 A4+C5:1 B4+D5:.8', g=-19); m.rufo(1190, 1238, g=-23, pas=3.2)
    m.mel('cordas', arco, 82.8, 'C4+E4+G4+B4:2.4 F3+C4+E4+A4:2.2', g=-19); m.mel('cel', celesta, 83., 'G6:.5! B6:.5 E6:.5 G6:.5 A6:.5! E6:.5 C6:.5 E6:.5 D6:.5', g=-17)
    m.mel('cel', celesta, 90., 'C6:.5! E6:.5 G6:.5 E6:.5 A6:.5! G6:.5 E6:.5 D6:.5', g=-17); m.mel('cordas', arco, 90., 'C4+E4:1.9 F3+A4:1.7', g=-21)
    tenso(95, 99, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .2); m.mel('sopro', metal_, 94.6, 'E4:1! F4:1! G#4:1! B4:.8!', g=-17, pan=.1); m.rufo(1450, 1484, g=-19, pas=3.4)
    m.mel('sopro', metal_, 101., 'C5:.5! E5:.5 G5:1!', g=-16, pan=.1); m.mel('cordas', arco, 101., 'C4+E4+G4:1.7', g=-18)
    m.mel('cordas', arco, 102.9, 'A3+E4+C5:2.2 F3+C4+A4:1.3 G3+D4+B4:1.3', g=-16); m.mel('sopro', assobio, 103.1, 'E5:1! C5:.75 A4:.6 A4:.5 C5:.5 D5:1.2', g=-19, rev=-8); m.mel('cel', celesta, 105.4, 'A5:.5! C6:.5 F6:.5 G6:.5 B6:1!', g=-18)
    base(108, 111, DO, 1., True, .5); m.mel('sopro', assobio, 108.2, 'E5:.5! G5:.5 C6:.5! B5:.5 G5:.5!', g=-17, pan=.15, rev=-10)
    base(112, 115, MAI, .8, False, .2); m.mel('sopro', fagote, 112.2, 'C3:.5! G3:.5 E3:.5 G3:.5 A3:.5! E3:.5', g=-16)
    m.mudo = [(0, 26), (153, 180), (404, 422), (826, 832), (850, 868), (944, 976), (1316, 1348), (1484, 1512), (1655, 1680), (1732, 1749)]
    return m
