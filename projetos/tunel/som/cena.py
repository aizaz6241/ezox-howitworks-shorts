# som/cena.py : sound of the cowboy story. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((370, 9, .6), (1402, 7, .6), (1462, 8, .4))
CAM = -15
def soma(d, *L):
    """adds (delay s, gain, sound) into one sound of d seconds"""
    y = np.zeros(n(d))
    for a, g, x in L: i = n(a); k = min(len(x), len(y) - i); y[i:i + k] += g * x[:k]
    return norm(y)
def espora(sem=0): return soma(.30, (0, 1., tinido(5200 + 300 * (sem % 3), .28, sem)), (.04, .7, tinido(6100, .2, sem + 1)))
def range_(d=.7, f0=210, f1=330, sem=0):
    """door hinge"""
    t = T(d); f = f0 + (f1 - f0) * (t / d) + 26 * np.sin(2 * np.pi * 5.2 * t); p = np.cumsum(f) / SR; return norm(((p % 1) - .5) * (.6 + .4 * np.sin(2 * np.pi * 23 * t)) * np.sin(np.pi * t / d) ** .7 + .10 * pf(branco(d, sem), 1500, 5000) * np.sin(np.pi * t / d))
def relincho(d=.95): t = T(d); f = 780 * np.exp(-t * .75) * (1 + .13 * np.sin(2 * np.pi * 11.5 * t)) + 90; p = 2 * np.pi * np.cumsum(f) / SR; return norm((np.sin(p) + .6 * np.sin(2 * p) + .35 * np.sin(3 * p) + .25 * pf(branco(d, 3), 900, 5000)) * np.minimum(1, t / .04) * np.clip((d - t) / .3, 0, 1))
def buzina(f=430, d=.16): t = T(d); return norm(sum(np.sin(2 * np.pi * f * k * t) / k for k in (1, 2, 3, 4, 5)) * np.minimum(1, t / .006) * np.clip((d - t) / .03, 0, 1))
def gole(d=.42, sem=0): t = T(d); return norm(pf(branco(d, sem), 500, 3200) * (.35 + .65 * np.sin(2 * np.pi * 17 * t) ** 2) * np.sin(np.pi * t / d) + .5 * np.sin(2 * np.pi * np.cumsum(240 + 420 * t / d) / SR) * np.sin(np.pi * t / d))
def mordida(sem=0): return soma(.24, (0, 1., crepita(.20, 190, sem, .09, 900, 8000)), (.08, .8, crepita(.12, 160, sem + 1, .06, 900, 7000)))
def hmpf(f=150, d=.26): t = T(d); return norm((np.sin(2 * np.pi * np.cumsum(f * (1 - .25 * t / d)) / SR) + .5 * np.sin(4 * np.pi * np.cumsum(f * (1 - .25 * t / d)) / SR) + .5 * pf(branco(d, 2), 300, 1500)) * np.sin(np.pi * t / d) ** .6)
def passos(X, L, g=-22, f=190, pan=0.): [X(passo(q, f), q, g, pan) for q in L]
def efeitos(X):
    X.amb(gente_(3.6, 30, 2), 0, 99, -33, .8); X(mordida(1), 8, -23); X(espora(1), 30, -26, .1); X(gole(.24, 1), 72, -20)
    [X(zunido(.36, 500, 1500, i), q, -21, .3 * (-1) ** i) for i, q in enumerate((100, 112, 124, 136, 146))]; X(espora(2), 132, -22)
    X(pop(420, 1000), 148, -17, -.5); X(pop(560, 1300), 163, -16, .5); [X(estalo(900 + 34 * i, 1500 + 40 * i, .05), 160 + 4 * i, -25, -.5 + .1 * i) for i in range(10)]
    [(X(passo(q, 170), q, -18), X(espora(q), q + 1, -22, -.2 + .01 * (q - 205))) for q in range(206, 250, 9)]; X.amb(gente_(1.7, 26, 4), 205, 252, -33)
    passos(X, (254, 262, 270, 278), -21, 170, .3); X(espora(1), 284, -20, .3); X(pop(500, 1250), 306, -17)
    X(brilho_(('E7', 'C7', 'G6', 'E6', 'C6'), .05, 1.2), 330, -17); X(pop(260, 140), 340, -13, -.4); X(gemido(1.0, 82, .62, 4, .6), 348, -14, .1); X(assobio_cai(.42, 900, 240, 1), 353, -22, -.3); X(baque(.22, 130, 4, .6), 366, -14, -.2); X(explode(1.3, 5), 370, -7); X(tinido(1500, .7, 3), 372, -20, .2)
    X(hmpf(170), 383, -16, .4); X(tinido(2400, .8, 1), 401, -15, .3); X(passo(3, 150), 412, -18)
    X.amb(norm(capim(1.0, 2)), 414, 446, -22, .15); [(X(passo(q, 170), q, -18), X(espora(q), q + 1, -24)) for q in (418, 424, 430, 436, 444, 450, 456, 462, 470, 476, 482)]; X.amb(norm(papel(.9, 3, 60)), 442, 470, -24, .1); X(madeira(220, .25, 2), 452, -20); X(relincho(), 474, -14, .2)
    [X(pop(360 + 90 * i, 900 + 160 * i), 497 + 4 * i, -17, (-.5, .5, .6, -.6)[i]) for i in range(4)]; X(pancada(140, .8, .8, 3), 506, -12); X(espanto(.7, 2), 507, -22)
    X.amb(norm(motor(3.4, 20, 5)), 529, 632, -31); [X(bigorna(.7, 520 + 60 * (i % 3), i), q, -24, .5 * (-1) ** i) for i, q in enumerate((536, 548, 560, 572, 600, 612, 622))]; X(papel(.5, 4), 532, -19); X(norm(zunido(.45, 400, 1900)), 588, -15); X(pop(500, 1200), 594, -15, .4); X(baque(.35, 80, 3), 606, -15)
    X(papel(.4, 5), 634, -20, -.4); X(assobio_cai(.55, 700, 1500, 2, 9.), 656, -21, .4); X(boing(.5, 210), 677, -17, .3)
    X(pop(300, 1000), 690, -13); X(viva(2.0, 4), 692, -17); X(aplauso(1.6, 5), 694, -24); X.amb(gente_(5., 34, 6), 695, 845, -31); [(X(passo(q, 180), q, -20, -.3), X(espora(q), q + 1, -25, -.3)) for q in (724, 732, 740, 748)]
    [(X(passo(q, 180), q, -20, -.4), X(espora(q), q + 1, -24, -.4)) for q in (760, 769, 778, 787, 796, 805)]; X.amb(norm(crepita(1.9, 22, 3, 1.9, 700, 5000)), 760, 816, -28); X(vapor(.5, 3, .02, .16), 812, -19); X(boing(.5, 150), 818, -17)
    [X(passo(q, 260), q, -18, -.6 + .02 * (q - 842)) for q in range(842, 867, 4)]; X(freada(.35, 3), 867, -21, -.1); X(cigarra(1.1, 2), 882, -29, .3); X(estalo(500, 420, .10), 898, -20)
    X(range_(.62, 180, 300, 2), 938, -17, -.2); X.amb(norm(vento(3.2, 5, (90, 320))), 936, 1000, -24); [X(passo(q, 120), q, -20) for q in (948, 958, 968, 978)]; X(tinido(700, 1.1, 2), 967, -21, .1)
    X.amb(gente_(3.2, 30, 9), 988, 1080, -27); X.amb(norm(motor(3.4, 26, 7)), 990, 1040, -33); X(brilho_(), 1023, -16); passos(X, range(996, 1040, 7), -26, 150, .3)
    X(gole(.40, 1), 1046, -14); X(gole(.36, 2), 1066, -15); X(tinido(1900, .4, 2), 1054, -23)
    X.amb(norm(motor(2.4, 34, 3)), 1072, 1136, -22); X(buzina(430, .13), 1078, -13, .1); X(buzina(430, .2), 1084, -12, .1); X(boing(.4, 260), 1082, -18, -.3); X(freada(.4, 5), 1120, -24, .1)
    X.amb(gente_(2.4, 20, 5), 1128, 1194, -33); X(hmpf(180), 1174, -12, -.5); X(hmpf(135), 1181, -12, .5)
    X(norm(passa(1.2, .8, 1500, 260, .8, 3)), 1200, -15); X(baque(.45, 60, 3), 1232, -12); X(pop(520, 1250), 1248, -15); X(norm(zunido(.4, 600, 2200)), 1262, -18); X.amb(gente_(5., 30, 3), 1194, 1344, -32)
    [(X(passo(q, 150), q, -19), X(espora(q), q + 1, -24)) for q in range(1282, 1342, 8)]
    X(mordida(3), 1351, -14); X(mordida(5), 1377, -14); X(hmpf(300, .18), 1387, -17); X(range_(.25, 260, 420, 3), 1395, -21); X(pancada(110, .9, .9, 2), 1402, -6); X(baque(.5, 55, 4), 1402, -8)
    X.amb(norm(rolar(2.0, 6, (50, 420))), 1426, 1472, -14, .25); X(gemido(1.3, 66, 1.35, 8, .5), 1428, -15); X(baque(.6, 46, 5), 1460, -11); X(tinido(1300, .9, 4), 1463, -19)
    X(estalo(260, 520, .08), 1506, -13, -.1); X(boing(.4, 330), 1508, -15, -.2); X(espora(2), 1500, -20, .3)
    X.amb(gente_(3.4, 30, 8), 1546, 1650, -31); passos(X, range(1546, 1586, 8), -23, 190, .2); X(range_(.5, 200, 330, 5), 1592, -18, .1); X(espora(3), 1606, -20, .2); X(brilho_(('C6', 'E6', 'G6', 'C7'), .05, 1.), 1627, -22); X(mordida(7), 1656, -20)
def musica(Mu):
    m = Mu(14, 0); t = m.toca
    def oeste(b0, b1, AC, g=0., perc=True):
        """boom-chick with banjo"""
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .6, .9, g=-11 + g); [t('dedo', banjo, i + k * .25, c[1 + (k + i) % 3], .3, .75 if k else .95, g=-19 + g, pan=.25) for k in range(4)]; m.ac('dedo', pizz, i + .5, c[1:], .2, .6, g=-21 + g, pan=-.2)
            if perc: t('perc', bumbo, i, None, None, .8 if i % 2 == 0 else .5, g=-15 + g); t('perc', bloco, i + .5, None, None, .6, g=-24 + g); t('perc', ganza, i + .5, None, None, .5, g=-26 + g)
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', pizz, i + .5, c[1:], .3, .8, g=-16 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g)
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2)
    def tenso(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .8, 1., g=-9 + g); m.ac('cordas', arco, i, c[1:], .9, .9, g=-20 + g); t('perc', bumbo, i, None, None, 1., g=-12 + g); t('perc', caixa_, i + .5, None, None, .7, g=-23 + g)
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['C3 E4 G4 C5', 'G2 F4 G4 B4', 'A2 E4 A4 C5', 'F2 F4 A4 C5']; W = ['G2 D4 G4 B4', 'G2 D4 G4 B4', 'C3 E4 G4 C5', 'D3 D4 F#4 A4']
    # A, B: cowboy theme
    furtivo(2, 6, ['G2 D4 G4 B4']); oeste(7, 18, W, .6); m.mel('sopro', assobio, 7.2, 'D5:.5! G5:.5 B5:1! A5:.5 G5:.5 E5:.5! G5:.5 D5:1 E5:.5 G5:.5 A5:.5! B5:.5 G5:1.2!', g=-18, pan=.15, rev=-10)
    # C, D: the magic goes
    furtivo(18, 23, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .3); m.mel('cel', celesta, 18.2, 'E6:.5! C6:.5 A5:.5 B5:.5 C6:.7!', g=-17); m.mel('cordas', arco, 23.4, 'A3+E4:1.2 G#3+D4:1.4', g=-20)
    # E, F: hiding
    furtivo(27, 35, ['E2 E4 G4 B4', 'A2 E4 A4 C5'], 1.); m.mel('sopro', fagote, 27.4, 'E3:.5! G3:.5 E3:.5 B3:.5 A3:.5! C4:.5 A3:.5 E3:.5 E3:.5! G3:.5 A3:.5 B3:.5 C4:.5! D#4:.5', g=-14)
    # G: building
    base(38, 49, ['F2 F4 A4 C5', 'C3 E4 G4 C5', 'D2 F4 A4 D5', 'G2 F4 G4 B4'], 1., True, .8); m.mel('sopro', metal_, 38, 'C5:.5! F5:.5 A5:1! G5:.5 E5:.5 G5:1! F5:.5! A5:.5 D6:1! B5:1!', g=-17, pan=.1); m.mel('sopro', fagote, 45.4, 'A3:.5! G#3:.5 A3:.5! G#3:.5 F3:.5! E3:1', g=-14)
    # H: opening day, then gone
    base(50, 54, MAI, 1.1, True, 1.2); m.mel('sopro', metal_, 49.8, 'C5:.5! E5:.5 G5:.5! C6:1!', g=-15, pan=.1); oeste(54, 58, W, .4); m.mel('sopro', assobio, 54.2, 'D5:.5! G5:.5 B5:1! A5:.5 G5:.5', g=-18, pan=.15, rev=-10)
    # I: the door
    furtivo(60, 64, ['A2 E4 A4 C5'], .4); m.mel('dedo', pizz, 64, 'A3:1! G#3:1 A3:.6', g=-17); m.mel('cordas', arco, 67, 'E3+B3:1.4 F3+C4:1.4 G3+D4:1.2', g=-19); m.rufo(960, 988, g=-23, pas=3.)
    # K: the secret city
    base(71, 85, ['C3 E4 G4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'G2 F4 G4 B4'], 1.1, True, 1.3); m.mel('cel', celesta, 70.8, 'C6:.25! E6:.25 G6:.25 C7:1.2!', g=-14); m.mel('sopro', metal_, 72.6, 'E5:.5! G5:.5 A5:1!', g=-17, pan=.1); m.mel('sopro', fagote, 74.8, 'C3:.5! C4:.5 F3:.5! C4:.5 D3:.5!', g=-14); m.mel('sopro', assobio, 78, 'G5:.5! A5:.5 B5:.5 D6:.5!', g=-18, pan=.15, rev=-10); m.mel('sopro', fagote, 81, 'G3:.5! E3:.5 C3:.5! E3:.5 G3:.5', g=-14)
    # L: the trick
    base(87, 96, ['F2 F4 A4 C5', 'G2 F4 G4 B4', 'C3 E4 G4 C5', 'A2 E4 A4 C5'], 1., True, .8); m.mel('cel', celesta, 87.4, 'A5:.5! C6:.5 F6:1! D6:.5 B5:.5 G5:.5', g=-16); m.mel('sopro', metal_, 91, 'C5:.5! E5:.5 G5:.5 A5:.5 G5:1!', g=-17, pan=.1)
    # M: break
    furtivo(96, 100, ['F2 F4 A4 C5', 'C3 E4 G4 C5'], .5); m.mel('dedo', banjo, 96.4, 'F4:.5! A4:.5 C5:.5 A4:.5 G4:.5! E4:.5', g=-18)
    # N: it is real
    tenso(102, 107, ['F2 F4 A4 C5', 'G2 G4 B4 D5', 'C3 E4 G4 C5'], .8); m.mel('sopro', metal_, 102, 'F4:1! A4:.5 C5:.5 D5:1! G5:.5 B5:.5 C6:1.2!', g=-15, pan=.1)
    # P: back to the start
    oeste(110, 118, W, .3); m.mel('sopro', assobio, 110.3, 'D5:.5! G5:.5 B5:1! A5:.5 G5:.5 E5:.5! G5:.5 D5:1', g=-19, pan=.15, rev=-10)
    m.mudo = [(0, 26), (366, 383), (526, 531), (812, 846), (882, 900), (1172, 1194), (1396, 1426), (1504, 1548), (1650, 1666)]
    return m
