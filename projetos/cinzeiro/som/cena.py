# som/cena.py : sound of the stolen ashtray. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((209, 6, .5), (592, 5, .4), (1043, 6, .5), (1407, 7, .6))
CAM = -15
def soma(*A): x = np.zeros(max(map(len, A))); [x.__setitem__(slice(0, len(a)), x[:len(a)] + a) for a in A]; return norm(x)
def lata(f0=620, d=.5, sem=0): return soma(pancada(f0, d, .5, sem, .6), .7 * tinido(f0 * 3.1, .35, sem + 1))
def cabine(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 90, 520) + .35 * pf(branco(d, sem + 1), 900, 2400) + .25 * np.sin(2 * np.pi * 118 * t))
def jato_(d, sem=0): return norm(pf(branco(d, sem), 60, 700) + .5 * pf(branco(d, sem + 2), 1400, 4200))
def toque(): return norm(np.concatenate([np.sin(2 * np.pi * a * T(.30)) * np.exp(-T(.30) / .16) for a in (932, 740)]))
def bate(sem=0): return soma(baque(.16, 150, sem), .7 * madeira(230, .14, sem))
def fogo_(d, sem=0): t = T(d); return norm(crepita(d, 60, sem) + .8 * pf(branco(d, sem), 90, 700) * (.7 + .3 * np.sin(2 * np.pi * 5.3 * t)))
def chia(d=.35, sem=0): t = T(d); return norm(pf(branco(d, sem), 2800, 9000) * np.exp(-t / .10))
def rasteja(sem=0): t = T(.22); return norm(pf(branco(.22, sem), 260, 1500) * np.sin(np.pi * t / .22) ** 1.5)
def passaro(f=3000, sem=0): d = .16; t = T(d); return norm(np.sin(2 * np.pi * np.cumsum(f + 700 * np.sin(np.pi * t / d * 2)) / SR) * np.sin(np.pi * t / d))
def grilo(d, sem=0): t = T(d); return norm(np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 17 * t) > .2) * (np.sin(2 * np.pi * 1.25 * t + sem) > .1))
def gole(): return norm(estalo(260, 520, .12))
def efeitos(X):
    X.amb(cabine(4.6, 1), 0, 132, -34); X(gole(), 52, -22, .2); X(lata(700, .4, 2), 96, -21, .1); X(boing(.25, 230), 126, -24, .2)
    X.amb(cabine(3.9, 3), 129, 242, -36); [X(passo(i, 180), q, -23, -.4 + .06 * i) for i, q in enumerate((124, 131, 138, 145, 152))]; X.amb(gemido(.7, 420, 1.25, 4, .7), 186, 208, -23, .1); X(pop(420, 1300), 209, -11); X(lata(640, .6, 3), 210, -11, .1); X(brilho_(('C6', 'E6', 'G6')), 236, -23)
    X.amb(cabine(3.8, 5), 240, 352, -35); X(toque(), 236, -17, .1); X.amb(espanto(.8, 4, 6), 344, 362, -21)
    X.amb(cabine(2.8, 7), 350, 431, -36); X(pop(480, 1200), 388, -19, .3); X.amb(gemido(.5, 300, .7, 5), 426, 440, -24, .2)
    X.amb(cabine(4., 9), 429, 545, -36); [X(baque(.25, 120 - 8 * i, i), a, -13, -.3) for i, a in enumerate((463, 479, 494))]; X(gole(), 541, -19, .3)
    X.amb(cabine(2.3, 11), 543, 611, -36); X(norm(zunido(.3, 500, 1500, 3)), 562, -21, .3); X(lata(760, .3, 6), 580, -16); X(baque(.3, 140, 4), 592, -13); X(lata(520, .4, 7), 593, -17); X(boing(.3, 200), 607, -20)
    X.amb(cabine(4.6, 13), 609, 744, -35); [X(rasteja(i), 612 + i * 8, -22 - (i % 3), .5 * (-1) ** i) for i in range(16)]; [X(baque(.12, 170, i), 618 + i * 16, -25, -.3 * (-1) ** i) for i in range(8)]; X(brilho_(('E6', 'G6')), 738, -24)
    X.amb(jato_(2.1, 2), 738, 800, -25); X(norm(passa(1.4, .6, 200, 1500, .8, 6)), 740, -20, -.3); X.amb(cabine(2.2, 15), 798, 861, -34); X(tinido(2400, .5, 5), 806, -20, .3); X(clique(.12, 900, 4000, .01, 4), 812, -18, -.3); X(tinido(1900, .5, 7), 857, -18, .3)
    X.amb(cabine(4., 17), 859, 978, -37); X(norm(zunido(.4, 500, 1300, 6)), 894, -23); X(boing(.3, 250), 972, -21, -.3)
    X.amb(cabine(4., 19), 976, 1094, -36); X(chia(.4, 3), 990, -25, -.2); [X(bate(i), q, -7, .2) for i, q in enumerate((1043, 1051, 1059))]; X(espanto(.5, 8, 4), 1090, -24)
    X(norm(zunido(.3, 900, 300, 3)), 1150, -20, .1); X(assobio_cai(.45, 1700, 700, 3), 1160, -21); X(papel(.25, 4), 1178, -17); X(chia(.5, 6), 1181, -18); X.amb(fogo_(1.2, 7), 1212, 1242, -27)
    X.amb(fogo_(2.3, 8), 1237, 1304, -19); X(norm(passa(.7, .3, 120, 900, .8, 9)), 1250, -19); X.amb(jato_(2.3, 5), 1300, 1366, -24); X.amb(gemido(2.0, 130, .62, 8, .6), 1303, 1362, -23, .1)
    X.amb(cabine(6., 21), 1364, 1543, -37); X(norm(passa(.8, .6, 300, 2200, .8, 11)), 1386, -19, .3); X(lata(560, .9, 9), 1407, -9); X(baque(.35, 90, 6), 1407, -11); X(brilho_(('C6', 'E6', 'G6')), 1411, -22); X(chia(.6, 9), 1451, -16, -.1); X(pop(500, 1300), 1539, -20, .2)
    X.amb(vento(4.0, 5, (200, 700)), 1541, 1662, -33); [X(passaro(2900 + 160 * i, i), q, -27, .5 * (-1) ** i) for i, q in enumerate((1538, 1543))]; X.amb(grilo(1.6, 2), 1622, 1664, -31, .2); X.amb(ronco(.9, 3), 1642, 1666, -22, -.3)
    X.amb(cabine(3.8, 23), 1660, 1775, -37); [X(passo(i, 210), q, -26, -.4 + .05 * i) for i, q in enumerate(range(1662, 1706, 8))]; X(norm(zunido(.3, 500, 1400, 3)), 1711, -22, -.2); X(lata(720, .3, 11), 1728, -20); X(lata(600, .6, 12), 1752, -12); X(clique(.12, 900, 4000, .01, 5), 1753, -14)
    X.amb(aplauso(3.2, 4), 1774, 1874, -29); X(viva(1.2, 3), 1770, -21); X(viva(.9, 5), 1868, -22); X(brilho_(('G5', 'C6', 'E6')), 1796, -24)
    X.amb(cabine(4., 25), 1872, 2033, -37); X(boing(.35, 170), 1913, -17); X(norm(zunido(.5, 400, 1300, 7)), 1944, -23, -.1); X(vapor(.5, 8, .05, .4), 1957, -24, -.1); X.amb(espanto(.9, 9, 7), 1964, 1990, -28); X(boing(.45, 130), 2019, -13)
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', pizz, i + .5, c[1:], .3, .8, g=-17 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g); t('perc', ganza, i + .25, None, None, .4, g=-27 + g)
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2); t('perc', ganza, i + .5, None, None, .5, g=-27 + g)
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['C3 E4 G4 C5', 'A2 E4 A4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4']
    furtivo(2, 9, MEN); m.mel('sopro', fagote, 2.2, 'A3:.5! C4:.5 E4:.5 C4:.5 A3:1! G#3:.5 B3:.5 D4:1! C4:.5! B3:.5 A3:1', g=-18)
    base(9, 16, MAI, .8, True, -.4); m.mel('sopro', assobio, 9.2, 'E5:.5! G5:.5 C6:.5 G5:.5 E5:1! D5:.5! E5:.5 F5:.5 D5:.5 C5:1!', g=-20, pan=.15, rev=-10)
    furtivo(16, 24, MEN, .3); m.mel('cel', celesta, 16.3, 'A5:.5! E5:.5 C6:1 B5:.5! G#5:.5 E5:1 A5:.5! F5:.5 D5:1', g=-21)
    base(24, 29, MEN, .85, True, -.4); m.mel('sopro', fagote, 24.2, 'D4:.5! F4:.5 A3:.5 D4:.5 E4:.5! G#3:.5 B3:.5 E4:.5', g=-18)
    furtivo(29, 36, MEN, .3); m.mel('dedo', pizz, 29.4, 'A4:.5! C5:.5 E5:.5 D#5:.5 E5:1! A4:.5 G#4:.5 A4:1!', g=-17)
    furtivo(36, 40, MEN, .5); m.mel('sopro', assobio, 36.4, 'A4:.5! C5:.5 E5:.5 A5:.5 G#5:1!', g=-21, rev=-9)
    base(41, 49, MEN, .95, True, .2); m.mel('sopro', fagote, 41, 'A3:.5! C4:.5 E4:.5! C4:.5 F4:.5! E4:.5 D4:.5 C4:.5 D4:.5! F4:.5 A4:.5! F4:.5 E4:.5! D4:.5 C4:.5 B3:.5', g=-16)
    base(49, 57, MAI, .8, True, -.2); m.mel('cel', celesta, 49.4, 'G5:.5! C6:.5 E6:1! D6:.5! C6:.5 A5:1! G5:.5! B5:.5 D6:.5 C6:1!', g=-19)
    furtivo(58, 64, MEN, .1); m.mel('cordas', arco, 58, 'A4+C5:2.6 G#4+B4:2.6', g=-24)
    furtivo(65, 69, MEN, .2); m.mel('sopro', assobio, 65.2, 'E5:.5! A5:.5 G5:.5 E5:.5 C5:1!', g=-22, rev=-9); m.mel('cordas', arco, 71, 'A3+D#4:2.0', g=-19, trem=.5)
    m.mel('cordas', arco, 73.2, 'A3+E4:2.4 G#3+E4:2.4 A3+F4:2.2', g=-21, trem=.5)
    for i in range(82, 90): c = MEN[(i - 82) // 2 % 4].split(); t('baixo', baixo, i, c[0], .8, .8 + .02 * (i - 82), g=-13 + (i - 82) * .4); t('perc', timpano, i, mid(c[0]) + 0, None, .5 + .04 * (i - 82), g=-17)
    m.rufo(1290, 1356, g=-23, pas=3.2)
    base(91, 102, MAI, .8, True, -.6); m.mel('sopro', assobio, 94, 'C5:.5! E5:.5 G5:1! F5:.5! E5:.5 D5:1 E5:.5! G5:.5 C6:1! B5:.5 G5:.5', g=-20, pan=.15, rev=-10)
    base(103, 108, ['F2 F4 A4 C5', 'G2 F4 G4 B4', 'C3 E4 G4 C5'], .7, True, -.8); m.mel('cel', celesta, 107.2, 'G5:.5 E5:.5 C5:1 G4:1', g=-19)
    furtivo(111, 117, MEN, .1); m.mel('sopro', fagote, 111.2, 'A3:.5! C4:.5 E4:.5 C4:.5 D4:.5! B3:.5 C4:1!', g=-18); m.mel('cel', celesta, 117, 'C6:.5 E6:1', g=-20)
    base(118, 125, MAI, 1.05, True, .4); m.mel('sopro', metal_, 118, 'G4:.5! C5:.5 E5:.5! G5:.5 E5:.5! C5:.5 A4:.5! C5:.5 F5:1! E5:.5! D5:.5 C5:1!', g=-17, pan=.1)
    furtivo(129, 131, MEN, .2); m.mel('cordas', arco, 129.2, 'A3+D#4:2.4', g=-21, trem=.5); m.rufo(1938, 1972, g=-24, pas=3.)
    m.mel('dedo', pizz, 134.3, 'E4:.4! A3:.8!', g=-12); m.mel('sopro', fagote, 134.3, 'E3:.4! A2:.9!', g=-16)
    m.mudo = [(0, 26), (207, 214), (500, 512), (541, 549), (854, 866), (968, 980), (1040, 1066), (1238, 1246), (1354, 1366), (1652, 1664), (1868, 1930), (1995, 2012)]
    return m
