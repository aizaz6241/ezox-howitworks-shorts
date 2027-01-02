# som/cena.py : sound of the white apple trees. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((300, 7, .7), (522, 6, .6), (716, 9, .9), (746, 9, .9), (1002, 6, .6), (1133, 12, 1.0), (1596, 10, 1.0), (1617, 7, .7))
CAM = -16
def passarinho(sem=0): d = .32; t = T(d); f = 3200 + 700 * np.sin(2 * np.pi * (9 + sem) * t) - 900 * t; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .12) * np.minimum(1, t / .01)
def pincelada(d=.34, sem=0): t = T(d); return norm(pf(branco(d, sem), 900, 5200) * np.sin(np.pi * t / d) ** 1.3 * (.75 + .25 * np.sin(2 * np.pi * 31 * t)))
def grilo(d, sem=0): t = T(d); return norm(np.sin(2 * np.pi * (4300 + 160 * sem) * t) * (np.sin(2 * np.pi * (17 + sem) * t) > .2) * (np.sin(2 * np.pi * (1.25 + .1 * sem) * t + sem) > -.2))
def neve_p(sem=0): d = .20; t = T(d); return norm(pf(branco(d, sem), 500, 3800) * np.exp(-t / .05) * (.5 + .5 * np.sin(2 * np.pi * 62 * t) ** 2) + .5 * crepita(d, 300, sem, .08, 1200, 6000))
def bang_(sem=0, longe=False):
    """a trunk that bursts in the frost: hard crack, wood fibre, echo over the snow"""
    d = 1.3; t = T(d); x = np.zeros(len(t)); a = norm(pf(branco(d, sem), 300, 9000) * np.exp(-t / .018)) * 1.3 + norm(np.sin(2 * np.pi * np.cumsum(52 + 150 * np.exp(-t / .02)) / SR) * np.exp(-t / .13)) + .5 * norm(pf(branco(d, sem + 1), 120, 1400) * np.exp(-t / .09)); x += a
    for k, (at, g) in enumerate(((.19, .30), (.37, .17), (.58, .09))): i = int(at * SR); x[i:] += g * pf(a, 120, 1500)[:len(x) - i]
    return norm(pf(x, 60, 420) + .25 * pa(x, 5800)) if longe else norm(pf(x, 30, 230) * 1.6 + .55 * pa(x, 5600) + .16 * pf(x, 230, 5600))      # the middle stays free for the narrator
def lasca(d=.6, sem=0): return norm(crepita(d, 120, sem, .16, 600, 5200) + .8 * fibra(d, sem)[:n(d)] if True else 0)
def escorre(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 200, 2400) * np.exp(-t / (d * .4)) * np.minimum(1, t / .03))
def rasgo(d=.42, sem=0): t = T(d); return norm(pf(branco(d, sem), 700, 6500) * (np.sin(2 * np.pi * np.cumsum(60 + 260 * t / d) / SR) > 0) * np.minimum(1, t / .01) * np.clip((d - t) / .08, 0, 1))
def dentes(d, sem=0): t = T(d); return norm(crepita(d, 26, sem, 9., 1800, 5000) * (.5 + .5 * np.sin(2 * np.pi * 9 * t) ** 2))
def chia(d, sem=0): t = T(d); return norm(pa(branco(d, sem), 3200) * (.6 + .4 * np.sin(2 * np.pi * 5 * t) ** 2))
def _f(x): return norm(x)
def efeitos(X):
    X.amb(vento(5., 3, (260, 900)), 0, 150, -40, .4); [X(passarinho(i), q, -31, p) for i, (q, p) in enumerate(((34, -.6), (70, .6), (112, -.4)))]; [X(pincelada(.34, i), q, -25, -.3) for i, q in enumerate(range(8, 136, 21))]
    X(norm(gemido(.4, 260, 1.3, 2)), 80, -26, .3); [X(norm(zunido(.18, 500, 1300, i)), q, -26, .1) for i, q in enumerate((142, 160, 178))]
    X.amb(vento(5., 7, (240, 800)), 184, 335, -38, .4); X(norm(zunido(.4, 700, 300, 5)), 196, -26, -.2); [X(passo(i, 180), q, -22, .4 - .05 * i) for i, q in enumerate(range(250, 290, 7))]; X(baque(.5, 62, 4), 300, -10, .1); X(madeira(240, .3, 5), 300, -14, .1); X(tinido(1500, .3, 4), 301, -24, .1); X(boing(.45, 190), 303, -21, -.1); X(norm(zunido(.2, 500, 1500, 7)), 309, -22, .3)
    [X(pincelada(.34, 20 + i), q, -24, -.2) for i, q in enumerate((338, 359, 436 - 8))]; [X(pop(420 + 50 * i, 900 + 90 * i), a, -25, -.4 + .1 * i) for i, a in enumerate((350, 364, 376, 388, 398, 408, 417, 425))]; X(brilho_(), 380, -25, -.3); [X(pincelada(.16, 30 + i), q, -23, -.2) for i, q in enumerate(range(405, 436, 6))]
    [X(passarinho(i + 3), q, -30, p) for i, (q, p) in enumerate(((446, .5), (484, -.5), (542, .6)))]; [X(pop(600 + 90 * i, 1300), 448 + 15 * i, -26, .3) for i in range(3)]; X(norm(zunido(.16, 600, 2000, 9)), 517, -20, .1); X(clique_(900), 522, -9, .1); X(assobio_cai(.6, 1300, 600, 3), 526, -23, -.3); X(baque(.2, 140, 3), 548, -24, -.5)
    X.amb(vento(4., 11, (300, 1300)), 550, 664, -31, .5); X(tinido(2400, .7, 3), 592, -24, .2); X(brilho_(('G5', 'B5', 'D6', 'G6')), 596, -24, .2); X.amb(dentes(1.3, 5), 628, 664, -25, -.2); X(norm(vapor(.7, 4)), 626, -27); [X(tinido(3100 + 300 * i, .3, i), 632 + 5 * i, -26, .3 * (-1) ** i) for i in range(5)]
    X.amb(grilo(1.7, 0), 666, 714, -41, .5); X(ronco(1.1, 3), 672, -21, -.2); X(ronco(1.0, 5), 700, -22, -.2)
    X(bang_(1), 716, -4, .3); X(tinido(1900, .5, 5), 720, -22, -.3); X(madeira(300, .25, 4), 724, -18, -.3); X(madeira(340, .25, 6), 733, -20, .3); X(assobio_cai(.42, 1100, 420, 5), 730, -19); X(baque(.8, 46, 7), 746, -7, .1); X(madeira(180, .4, 9), 746, -11, .1); [X(pop(300 + 40 * i, 600), q, -25, .1) for i, q in enumerate((754, 760))]
    X.amb(grilo(3.1, 1), 768, 862, -42, .5); [X(neve_p(i), q, -21, .3 - .1 * i) for i, q in enumerate((772, 779, 786, 793))]; [X(bang_(3 + i, True), a, -11, (-.5, .1, -.5, .4)[i]) for i, a in enumerate((806, 815, 824, 833))]; [X(escorre(.5, i), a + 5, -25, (-.5, .1, -.5, .4)[i]) for i, a in enumerate((806, 815, 824, 833))]; X.amb(dentes(.7, 8), 842, 862, -25)
    [X(bang_(8 + i % 4, True), a, -15 - (i % 3), .4 * (-1) ** i) for i, a in enumerate((870, 876, 881, 887, 892, 898, 903, 909, 914, 920))]; [X(tinido(1500 + 200 * (i % 3), .2, i), a + 2, -28, .4) for i, a in enumerate((876, 887, 898, 909))]; X(norm(zunido(.25, 400, 1500, 4)), 938, -20, .2); X(bigorna(.7, 560, 3), 946, -17, .2)
    X.amb(vento(4.2, 21, (260, 900)), 964, 1086, -37, .4); X(assobio_cai(.45, 900, 500, 8), 985, -24); X(bigorna(1.1, 420, 5), 1002, -9); X(boing(.4, 240), 1004, -20); X(tinido(1250, .6, 6), 1012, -22, .2); [X(neve_p(10 + i), q, -21, -.3 + .07 * i) for i, q in enumerate(range(1024, 1056, 6))]; X(baque(.25, 120, 4), 1056, -21, .1)
    X.amb(grilo(1.6, 2), 1087, 1130, -42, .5); [X(baque(.26, 48, i), q, -16) for i, q in enumerate((1094, 1100, 1110, 1116, 1124, 1129))]; X.amb(dentes(1., 12), 1098, 1126, -29)
    X(bang_(20), 1133, -1); X(pf(explode(1.5, 7), 30, 220), 1133, -7); X(norm(fibra(.9, 5)), 1134, -20, .1); X(norm(fibra(.5, 6)), 1174, -12, .2); X(bigorna(.9, 470, 8), 1150, -24); X(escorre(1.0, 9), 1146, -18); [X(baque(.25, 90 + 9 * i, i), q, -20, .3 * (-1) ** i) for i, q in enumerate((1154, 1159, 1165))]
    X(norm(gemido(.5, 190, .7, 3)), 1212, -21); X(neve_p(30), 1214, -19, .2); X(baque(.4, 70, 9), 1221, -13, .2)
    X.amb(vento(4.3, 31, (260, 900)), 1217, 1344, -37, .4); [X(neve_p(40 + i), q, -20, -.5 + .06 * i) for i, q in enumerate(range(1219, 1262, 6))]; X(norm(zunido(.4, 400, 900, 9)), 1282, -24); X(norm(fibra(.5, 9)), 1298, -20, .1); X(pop(300, 700), 1312, -22, .2); X(tinido(1900, .5, 7), 1290, -24, .2)
    [X(passarinho(i + 1), q, -29, p) for i, (q, p) in enumerate(((1348, -.6), (1398, .5), (1452, .6)))]; X(norm(gemido(.5, 120, .8, 6)), 1384, -23, -.4); X(norm(passa(.8, .4, 300, 1400, .8, 5)), 1420, -25); X(brilho_(), 1446, -17, .2)
    X.amb(chia(2.2, 41), 1496, 1552, -33, .3); X(pop(500, 1100), 1500, -22, -.4); X(pop(560, 1200), 1505, -22, -.4); X(norm(vapor(.9, 9)), 1549, -19); X.amb(vento(1.8, 43, (320, 1500)), 1549, 1604, -27, .4); [X(tinido(2900 + 260 * i, .35, i), 1562 + 5 * i, -24, .3 * (-1) ** i) for i in range(5)]; X.amb(dentes(1.0, 15), 1566, 1594, -23); X(norm(fibra(.5, 15)), 1584, -20)
    X(bang_(31), 1596, -3); X(norm(fibra(.5, 17)), 1597, -18); X(rasgo(.40, 5), 1617, -12); X(pop(260, 760), 1625, -17); X(assobio_cai(.4, 1500, 900, 9), 1630, -25, .2)
    X(norm(zunido(.4, 600, 1900, 11)), 1660, -23, -.3); X(tinido(2300, .7, 9), 1690, -15); X(norm(zunido(.35, 2000, 700, 12)), 1692, -20, -.2); X(pop(380, 900), 1702, -19, -.4); X(pop(300, 1000), 1717, -20)
    [X(pincelada(.24, 50 + i), q, -22, .2) for i, q in enumerate(range(1746, 1800, 15))]; X(brilho_(('E5', 'G5', 'B5', 'E6')), 1790, -20)
    X.amb(vento(4.4, 51, (260, 900)), 1813, NQ_, -40, .4); [X(passarinho(i), q, -30, p) for i, (q, p) in enumerate(((1820, -.6), (1872, .6), (1914, -.5)))]; X(tinido(1700, .4, 4), 1846, -22, .2); X(tinido(1500, .4, 5), 1862, -22); [X(passo(i, 200), q, -25, .2) for i, q in enumerate(range(1872, 1914, 8))]; X(baque(.25, 130, 4), 1894, -20, -.2); X(tinido(1300, .3, 6), 1895, -23, -.2); [X(pincelada(.34, 60 + i), q, -25, -.3) for i, q in enumerate((1922, 1936))]
NQ_ = 1945
def clique_(a=900, d=.12): t = T(d); return norm(pf(branco(d, 3), a, 5000) * np.exp(-t / .010) + .5 * np.sin(2 * np.pi * 1800 * t) * np.exp(-t / .010))
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def gato(b0, b1, AC, g=0., bv=1., perc=True):
        """walking bass, plucked chords after the beat, brushes"""
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[(i - b0) % 2 and 1 or 0], .7, .9 * bv, g=-11 + g); m.ac('dedo', pizz, i + .5, c[1:], .22, .75, g=-17 + g, pan=.2)
            if perc: t('perc', vassoura, i, None, None, .5, g=-25 + g); t('perc', vassoura, i + .66, None, None, .35, g=-26 + g); t('perc', bumbo, i, None, None, .6 if i % 2 == 0 else .3, g=-17 + g)
    def pe(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .35, .8, g=-12 + g); m.ac('dedo', pizz, i + .5, c[1:3], .2, .65, g=-18 + g, pan=.2)
    MAI = ['G2 D3 G3 B3', 'E2 B2 E3 G3', 'C2 G2 C3 E3', 'D2 A2 D3 F#3']; MEN = ['E2 B2 E3 G3', 'C2 G2 C3 E3', 'A2 E3 A3 C4', 'B1 F#2 B2 D#3']; TEN = ['E2 B2 E3 G3', 'F2 C3 F3 A3', 'E2 B2 E3 G3', 'D#2 A2 D#3 F#3']
    gato(2, 9, MAI, .2); m.mel('sopro', assobio, 2.2, 'D5:.5! G5:.5 B5:1! A5:.5 G5:.5 E5:.5! G5:.5 D5:1! B4:.5 D5:.5', g=-21, pan=.15, rev=-10)
    gato(12, 20, MEN, .1); m.mel('sopro', fagote, 12.4, 'E3:.5! G3:.5 B3:1! A#3:.5 B3:.5 G3:.5 E3:1! C4:.5 B3:.5 A3:.5 G3:.5', g=-18); m.mel('sopro', fagote, 20.4, 'F#3:.5! D#3:.5 B2:1!', g=-17)
    gato(22, 29, MAI, .5, 1.1); m.mel('sopro', assobio, 22.2, 'G5:.5! A5:.5 B5:.5! D6:.5 B5:.5 A5:.5 G5:.5! E5:.5 G5:.5 A5:.5 B5:1!', g=-21, pan=.15, rev=-10)
    gato(29, 34, ['C2 G2 C3 E3', 'G2 D3 G3 B3', 'A2 E3 A3 C4'], .0, .9); m.mel('cel', celesta, 29.4, 'E6:.5! G6:.5 D6:1! C6:.5 E6:.5 B5:1!', g=-20); m.mel('sopro', fagote, 35, 'E3:.5! D#3:.5 D3:.75!', g=-18)
    m.mel('cordas', arco, 36.8, 'E4+G4:2 C4+E4:2.6', g=-21); pe(39, 42, MAI, .2); m.mel('cel', celesta, 39.6, 'B5:.5! D6:.5 G6:1!', g=-19); m.mel('cordas', arco, 41.8, 'D#4+F#4:2.4', g=-21, trem=.5)
    m.mel('cordas', arco, 48.4, 'E3+A#3:1.6', g=-19, trem=.7)
    pe(51, 57, TEN, .2); m.mel('cordas', arco, 51, 'E4+F4:2.8 D#4+E4:3', g=-22, trem=.6)
    gato(58, 64, TEN, .4, 1.1); m.mel('sopro', fagote, 61.6, 'E3:.5! F3:.5 F#3:.5 G3:1!', g=-17)
    gato(64, 72, MEN, .3, 1.1); m.mel('sopro', fagote, 64.2, 'E3:.5! -:.25 G3:.25 B3:.5! A#3:.5 B3:.5 G3:.5 E3:1! D#3:.5 E3:.5 F#3:.5 G3:.5 F#3:.5 D#3:.5', g=-18); m.mel('sopro', fagote, 71.2, 'B2:.5! C3:.5', g=-19)
    m.mel('cordas', arco, 72.6, 'B3+C4:2.4', g=-24, trem=.7)
    m.mel('cordas', arco, 82.6, 'E4+G4:2 D#4+F#4:2 E4+B4:2.4', g=-21, trem=.4); pe(82, 88, MEN, -.2); m.mel('cel', celesta, 87, 'B5:.5! A5:.5 G5:.5 E5:1!', g=-20)
    pe(90, 95, MEN, .1); m.mel('sopro', fagote, 90.2, 'E3:.5! G3:.5 F#3:.5 D#3:.5 E3:1!', g=-19); gato(95, 99, ['G2 D3 G3 B3', 'C2 G2 C3 E3'], .4, 1.1); m.mel('cel', celesta, 95.6, 'D6:.25! G6:.25 B6:.5! A6:.5 B6:1!', g=-17); m.mel('cordas', arco, 95.6, 'G4+B4+D5:3', g=-19)
    pe(99, 103, ['G2 D3 G3 B3', 'C2 G2 C3 E3'], .0); m.mel('cel', celesta, 99.6, 'B5:.5! D6:.5 B5:.5 G5:.5 A5:1!', g=-22); m.mel('cordas', arco, 103.4, 'E4+F4:2.8', g=-20, trem=.8)
    m.mel('sopro', fagote, 108.2, 'E3:.3! D#3:.3 B2:.6!', g=-17)
    pe(110, 116, MAI, .2); m.mel('cel', celesta, 110.2, 'G5:.5! B5:.5 D6:.5 B5:.5 G6:.5! E6:.5 D6:1!', g=-20)
    gato(116, 120, ['C2 G2 C3 E3', 'D2 A2 D3 F#3'], .4, 1.1); m.mel('sopro', assobio, 116.4, 'E5:.5! G5:.5 C6:.5! B5:.5 A5:1!', g=-20, pan=.15, rev=-10)
    gato(121, 129, MAI, .3); m.mel('sopro', assobio, 121.2, 'D5:.5! G5:.5 B5:1! A5:.5 G5:.5 E5:.5! G5:.5 D5:1! B4:.5 D5:.5 F#5:1!', g=-21, pan=.15, rev=-10)
    m.mudo = [(0, 26), (136, 146), (176, 186), (664, 726), (1078, 1088), (1118, 1214), (1586, 1606), (1612, 1624), (1940, 1946)]
    return m
