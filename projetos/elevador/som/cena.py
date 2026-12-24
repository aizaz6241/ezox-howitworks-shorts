# som/cena.py : sound of the elevator that falls up. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((44, 5, .3), (341, 3, .3), (380, 5, .4), (640, 6, .5), (738, 8, .7), (1071, 9, .8), (1236, 7, .5), (1336, 9, .8), (1448, 9, .7), (1476, 5, .4))
CAM = -15
def ding(f=1318., d=1.2): t = T(d); return norm((np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.0 * t) * np.exp(-t / .2) + .25 * np.sin(2 * np.pi * f * 3.01 * t) * np.exp(-t / .1)) * np.exp(-t / .38) * np.minimum(1, t / .002))
def corre(d, sem=0, f0=90, f1=170):
    """car racing up the shaft: low roar that climbs, joints of the rails going by"""
    t = T(d); r = pf(branco(d, sem), 60, 900) * (.75 + .25 * np.sin(2 * np.pi * 6.3 * t)); g = np.sin(2 * np.pi * np.cumsum(np.linspace(f0, f1, len(t))) / SR); return norm(norm(r) + .35 * g + .25 * norm(pf(branco(d, sem + 3), 1500, 5200)) * (np.sin(2 * np.pi * 3.1 * t) > .72))
def guincho(d, sem=0, f0=1700, f1=2300):
    """steel on steel"""
    t = T(d); f = np.linspace(f0, f1, len(t)) * (1 + .012 * np.sin(2 * np.pi * 23 * t)); p = 2 * np.pi * np.cumsum(f) / SR; return norm((np.sin(p) + .6 * np.sin(1.51 * p) + .4 * np.sin(2.23 * p)) * (.5 + .5 * np.abs(pf(branco(d, sem), 5, 40)) / .1).clip(0, 1.4) + .5 * pf(branco(d, sem + 1), 2500, 8000)) * np.minimum(1, t / .05) * np.clip((d - t) / .08, 0, 1)
def zumbe(d, sem=0): t = T(d); return norm(sum(np.sin(2 * np.pi * 60 * k * t) / k for k in (1, 2, 4)) + .3 * pf(branco(d, sem), 80, 500))
def plaft(sem=0): d = .5; t = T(d); return norm(pf(branco(d, sem), 200, 3000) * np.exp(-t / .05) + .8 * np.sin(2 * np.pi * np.cumsum(60 + 260 * np.exp(-t / .03)) / SR) * np.exp(-t / .09) + .5 * pf(branco(d, sem + 2), 500, 2200) * np.exp(-((t - .12) / .05) ** 2))
def clic(i=0): return norm(estalo(500 + 60 * i, 1500, .06) + np.pad(clique(.03, 1800, 9000, .003, i), (0, max(0, n(.06) - n(.03))))[:n(.06)])
def efeitos(X):
    # A1
    X.amb(corre(2.2, 1), 0, 62, -22, .5); X.amb(guincho(2.0, 2), 2, 60, -33, .4); X(gemido(1.0, 120, 1.4, 3), 20, -23, -.2); X(pop(420, 1300), 44, -14)
    # B1, B2
    X.amb(zumbe(1.6, 3), 52, 98, -36); X(clic(), 69, -9, .3); X(ding(1568), 71, -17, .3); X(pop(500, 1200), 72, -19); X(aplauso(2.2, 4), 98, -23); X(viva(1.5, 5), 104, -21); X(pop(520, 1400), 120, -15); X(brilho_(), 121, -20); X(pop(380, 1000), 143, -15, -.3); [X(passo(i, 220), q, -21) for i, q in enumerate((106, 121, 136, 151))]
    # C1
    X.amb(corre(4.4, 7, 60, 95), 160, 292, -28, .6); [X(ding(1175 * 1.06 ** i), q, -12 + i * .5, .2) for i, q in enumerate((225, 245, 268))]; [X(pop(420 + 60 * i, 1100), q + 1, -18, .3) for i, q in enumerate((225, 245, 268))]; X(gemido(.8, 90, 1.2, 8), 196, -24)
    # D1, D2
    X.amb(corre(4.6, 9, 80, 120), 286, 422, -27, .4); [X(clic(i), q, -8 + i * .8, .3) for i, q in enumerate((341, 353, 363, 372, 380))]; [X(baque(.25, 90 + 5 * i, i), q, -17 + i, .3) for i, q in enumerate((341, 353, 363, 372, 380))]; [X(norm(zunido(.12, 700, 1700)), q - 4, -24, .2) for q in (353, 363, 372, 380)]; X(baque(.4, 70, 3), 386, -15); X(baque(.4, 62, 4), 405, -13)
    # E1
    X.amb(corre(2.8, 11, 110, 210), 416, 498, -20, .3); X.amb(guincho(2.6, 12, 1800, 2700), 418, 494, -31, .3); X(gemido(1.4, 75, .7, 13, .5), 456, -16); X(fibra(.5, 4), 470, -18); [X(pop(300 - 30 * i, 700), q, -20) for i, q in enumerate((458, 466, 474))]
    # F1
    X.amb(corre(2.7, 15, 120, 160), 490, 570, -27, .4); X(norm(vento(.9, 6, (300, 900))), 500, -18, -.4); X(assobio_cai(.7, 700, 1000, 2, 6.), 501, -22, -.4); X(pop(360, 900), 501, -16, -.4); X(pop(460, 1100), 517, -16, .4); X(risada(.6, 3, 260, .13), 519, -19, .4); X(pop(300, 700), 541, -15); X(gemido(.6, 60, 1.1, 5), 543, -16)
    # G1
    X.amb(corre(3.4, 17, 130, 230), 564, 668, -21, .4); X.amb(guincho(2.6, 18, 1900, 2900), 566, 646, -32, .4); X(ding(1397), 570, -13); X(ding(1480), 586, -12); X(pancada(110, 1.2, .8, 3), 640, -7); X(gemido(1.0, 70, .7, 9, .5), 642, -14)
    # H1: quiet, then the thing goes by
    X.amb(corre(3.2, 21, 100, 110), 668, 760, -29, .4); X(pop(420, 1000), 706, -16, -.5); X(norm(passa(1.3, .85, 90, 700, .9, 6)), 716, -9, -.4); X(estrondo_e(1.2, 5), 734, -8, -.4); X(baque(.7, 44, 9), 738, -6, -.4); X(guincho(.6, 25, 2600, 1300), 736, -21, -.4)
    # I1, I2
    X.amb(estrondo_e(3.6, 7, .0), 752, 858, -18); X.amb(guincho(3.2, 27, 1500, 1100), 760, 854, -33); X(gemido(1.3, 55, .8, 10), 818, -16); X(baque(.6, 48, 12), 845, -9); X.amb(norm(vento(2.6, 8, (120, 500))), 852, 926, -25); X(norm(zunido(.7, 500, 2100)), 855, -17); X(pop(520, 1300), 860, -15, .3); X(pop(300, 760), 875, -15, -.3); X(norm(zunido(.3, 600, 1600)), 892, -21, .3); X(norm(zunido(.3, 1500, 500)), 893, -21, -.3)
    # J1, K1
    X.amb(zumbe(3.0, 13), 920, 1006, -36); X(pop(460, 1200), 916, -16, .3); X(pop(560, 1400), 945, -16, .3); X(pancada(120, .9, .7, 5), 975, -11, -.4); X(gemido(1.1, 64, .8, 11), 980, -17, -.3); X.amb(zumbe(2.4, 14), 1004, 1072, -31); X(pop(420, 1100), 1027, -16, -.3); X(gemido(1.0, 105, 1.35, 15), 1044, -15); X(gemido(.7, 150, 1.5, 16), 1058, -14)
    X(estalo(180, 1300, .14), 1071, -4); X(bigorna(1.3, 520, 3), 1071, -9); X(boing(.8, 230), 1073, -13, .2); X(tinido(1500, .6), 1090, -19, .3); X.amb(norm(rolar(1.2, 8, (80, 700))), 1084, 1112, -14, .2)
    # K2
    X(norm(passa(1.3, .5, 180, 1300, .9, 11)), 1100, -11); X(estrondo_e(1.4, 12), 1106, -11, -.3); X.amb(corre(1.8, 31, 90, 260), 1104, 1156, -17, .15); X(guincho(1.1, 33, 1500, 3000), 1112, -25, .2); X(assobio_cai(1.1, 520, 1700, 4, 5.), 1118, -20, .2)
    # L1
    X.amb(norm(pf(branco(4.2, 41), 300, 1800)), 1150, 1272, -42); [X(passarinho_e(i), q, -25, p) for i, (q, p) in enumerate(((1158, -.5), (1172, .5), (1198, .7), (1210, -.6)))]; [X(gemido(.35, 260, 1.2, 40 + i, .3), q, -24) for i, q in enumerate((1166, 1190))]; X(norm(zunido(.35, 500, 1500)), 1217, -17, .4); X(baque(.6, 50, 21), 1236, -6, .3); X(boing(.7, 200), 1237, -11); X(assobio_cai(1.1, 480, 1900, 6, 4.), 1241, -15, -.3); X(norm(zunido(.6, 400, 1900)), 1240, -16, -.3); X(risada(.7, 8, 330, .12), 1250, -21, -.2)
    # M0, M1
    X.amb(corre(2.0, 43, 150, 280), 1266, 1318, -18, .2); X.amb(guincho(1.8, 44, 2100, 3100), 1268, 1318, -28, .2); X(norm(zunido(.4, 500, 1600)), 1287, -20, .3); X.amb(norm(rolar(1.0, 9, (90, 800))), 1314, 1337, -13, .1)
    X(bigorna(1.6, 430, 5), 1336, -6); X(explode(1.0, 6), 1336, -11); X(guincho(1.15, 47, 3100, 700), 1337, -11); X(crepita(1.4, 170, 4, .5), 1337, -14); X(vapor(1.0, 5, .05, .4), 1362, -20); X(gemido(.8, 90, .6, 48, .5), 1360, -15); X(estalo(500, 200, .12), 1384, -13, -.2); X(baque(.3, 90, 23), 1384, -15, -.2); X(ding(1568, 1.0), 1396, -13, .3); X(pop(520, 1400), 1396, -17, .3)
    # N1
    X.amb(corre(.9, 51, 260, 120), 1428, 1450, -22, .1); X(baque(.7, 46, 25), 1448, -5); X(bigorna(.8, 700, 7), 1448, -15); X(norm(zunido(.4, 400, 2000)), 1461, -13); X(plaft(3), 1474, -4); [X(estalo(700 - 60 * i, 1400, .08), q, -19) for i, q in enumerate((1480, 1485))]; X(norm(zunido(.22, 1500, 500)), 1489, -17); X(plaft(9), 1496, -8); X(pop(260, 640), 1500, -15)
    # O1, P1
    X.amb(zumbe(5., 53), 1532, 1660, -36); X(bigorna(.6, 880, 9), 1533, -20, .3); X(gemido(.9, 70, .85, 55), 1546, -19); X(tinido(1900, .6), 1586, -19, .4); X(brilho_(('G5', 'C6')), 1588, -21, .3); X(ding(1175), 1606, -13); X(norm(rolar(.4, 11, (200, 1200))), 1613, -20); [X(passo(i, 130), q, -15 - i) for i, q in enumerate((1617, 1625, 1633, 1641, 1649))]; X(norm(rolar(.35, 12, (200, 1200))), 1649, -19); X(baque(.3, 95, 27), 1658, -13); X(gemido(.6, 110, 1.4, 57), 1661, -16); X.amb(corre(.9, 1, 80, 100), 1662, 1685, -20, .25)
def estrondo_e(d, sem=0, q_=.5): t = T(d); return norm(pf(branco(d, sem), 35, 380) * (.65 + .35 * np.sin(2 * np.pi * 2.3 * t)) + .4 * pf(branco(d, sem + 1), 400, 2600)) * np.minimum(1, t / .06) * (np.exp(-t / q_) if q_ else 1.)
def passarinho_e(sem=0): d = .32; t = T(d); f = 3200 + 700 * np.sin(2 * np.pi * (9 + sem) * t) - 900 * t; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .12) * np.minimum(1, t / .01)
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
    tenso(2, 4, ['A2 E4 A4 C5'], -1.)
    base(4, 11, MAI, .9, True, .3); m.mel('sopro', assobio, 4.2, 'G5:.5! E5:.5 C6:1! B5:.5 G5:.5 A5:.5! C6:.5 D6:.5 C6:.5 G5:1!', g=-17, pan=.15, rev=-10)
    furtivo(11, 19, ['A2 E4 A4 C5', 'E2 E4 G#4 B4', 'F2 F4 A4 C5', 'E2 E4 G#4 B4'], .8); m.mel('sopro', fagote, 11.2, 'A3:.5! C4:.5 B3:.5 G#3:.5 A3:1! -:.5 E3:.5 F3:.5! A3:.5 G#3:.5 E3:.5', g=-15)
    base(19, 25, ['A2 E4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4'], 1., True, .4); m.mel('sopro', fagote, 19.3, 'A3:.5! A3:.5 C4:.5 A3:.5 D4:.5! D4:.5 F4:.5 D4:.5 E4:.5!', g=-15)
    tenso(28, 33, MEN, .4); m.mel('sopro', metal_, 28, 'A4:1! C5:.5 B4:.5 A4:1! F4:1! E4:1', g=-17, pan=.1)
    furtivo(33, 38, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .8); m.mel('cel', celesta, 33.4, 'E6:.5! D#6:.5 E6:.5! -:.5 C6:.5! A5:.5 G#5:.5', g=-17)
    tenso(38, 43, MEN, .9); m.mel('sopro', metal_, 38, 'E5:1! F5:1! E5:.5 G#5:.5 A5:1! B5:1!', g=-16, pan=.1); m.rufo(590, 640, g=-21, pas=3.2)
    for i in range(45, 48): t('baixo', baixo, i, 'E2', .8, .7 + .1 * (i - 45), g=-13); t('perc', timpano, i, mid('E2'), None, .6, g=-16)
    m.mel('cordas', arco, 45, 'E3+B3:1.8 F3+B3:1.6', g=-19)
    tenso(51, 57, ['D2 F4 A4 D5', 'A2 E4 A4 C5', 'E2 E4 G#4 B4'], .2); m.mel('sopro', metal_, 51, 'D4:1! F4:.5 E4:.5 D4:1! A4:1! G#4:1', g=-17, pan=-.1)
    base(57, 62, ['F2 F4 A4 C5', 'C3 E4 G4 C5', 'G2 F4 G4 B4'], .8, True, .2); m.mel('cel', celesta, 57.2, 'C6:.5! F6:.5 A6:.5 G6:.5 E6:.5! C6:.5 D6:.5 B5:.5', g=-16)
    furtivo(62, 67, ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'E2 E4 G#4 B4'], .8); m.mel('sopro', fagote, 62.2, 'A3:.5! C4:.5 E4:.5 C4:.5 F3:.5! A3:.5 C4:.5 A3:.5 E3:1!', g=-15)
    furtivo(67, 71, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .8); m.mel('cordas', arco, 67, 'A3+E4:1.9 G#3+D4:1.8', g=-20)
    tenso(73, 77, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], 1.); m.mel('sopro', metal_, 73.6, 'A4:.5! C5:.5 E5:.5 A5:1.4!', g=-15, pan=.1)
    base(77, 82, MAI, .9, True, .4); m.mel('sopro', assobio, 77.2, 'E5:.5! G5:.5 E5:.5 G5:.5 A5:1! G5:.5 E5:.5 F5:.5! D5:.5', g=-17, pan=.15, rev=-10); m.mel('cel', celesta, 82.7, 'C6:.25! E6:.25 G6:.25 C7:1!', g=-15)
    tenso(84, 89, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], 1.3); m.mel('sopro', metal_, 84.6, 'E5:.5! F5:.5 G#5:.5 A5:.5 B5:1.4!', g=-15, pan=.1)
    base(91, 95, ['F2 F4 A4 C5', 'G2 F4 G4 B4'], .9, True, .2); m.mel('cel', celesta, 91.2, 'A5:.5! C6:.5 F6:1! D6:.5 B5:.5 G5:.5', g=-17)
    m.mel('sopro', fagote, 100.9, 'G3:.5! C3:1!', g=-13); base(102, 107, ['C3 E4 G4 C5', 'F2 F4 A4 C5', 'G2 G4 B4 D5'], 1.1, True, 1.); m.mel('sopro', metal_, 102.2, 'C5:.5! C5:.5 E5:.5 G5:.5 A5:.5! F5:.5 A5:.5 C6:.8!', g=-15, pan=.1)
    furtivo(107, 111, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .9); m.mel('sopro', assobio, 107.2, 'E5:.5! C5:.5 A4:1! B4:.5 G#4:.5', g=-18, pan=.15, rev=-10)
    m.mudo = [(0, 26), (650, 674), (716, 738), (1072, 1090), (1322, 1336), (1449, 1512), (1666, 1685)]
    return m
