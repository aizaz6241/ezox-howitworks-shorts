# som/cena.py : sound of the sand train. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((143, 6, .5), (484, 7, .5), (1381, 10, .9), (1752, 5, .4))
CAM = -16
def soma(*A): x = np.zeros(max(map(len, A))); [x.__setitem__(slice(0, len(a)), x[:len(a)] + a) for a in A]; return norm(x)
def areia_s(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 1800, 7500) * (.7 + .3 * np.sin(2 * np.pi * 3.1 * t + sem)) + .6 * crepita(d, 260, sem + 1, 9., 2500, 9000))
def despeja(d, sem=0): t = T(d); return areia_s(d, sem) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .7
def pa_s(sem=0): t = T(.30); return norm(pf(branco(.30, sem), 700, 4600) * np.sin(np.pi * t / .30) ** 1.4 + .4 * crepita(.30, 200, sem, 9., 2000, 7000))
def grilo(d, sem=0): t = T(d); return norm(np.sin(2 * np.pi * (4300 + 160 * sem) * t) * (np.sin(2 * np.pi * (17 + sem) * t) > .2) * (np.sin(2 * np.pi * (1.25 + .1 * sem) * t + sem) > -.2))
def asas(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 900, 5200) * (np.sin(2 * np.pi * 31 * t) > 0) * (.6 + .4 * np.sin(2 * np.pi * 1.7 * t + sem)))
def splosh(sem=0): d = .22; t = T(d); r = 220 + 60 * (sem % 4); return norm(np.sin(2 * np.pi * np.cumsum(r + 420 * np.exp(-t / .02)) / SR) * np.exp(-t / .05) + .5 * pf(branco(d, sem), 500, 3200) * np.exp(-t / .04))
def patina(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 380, 2600) * (.55 + .45 * np.sin(2 * np.pi * np.cumsum(np.linspace(7, 13, len(t))) / SR)) + .3 * np.sin(2 * np.pi * np.cumsum(620 + 90 * np.sin(2 * np.pi * 9 * t)) / SR))
def trem(X, q0, q1, passo, g, pan=0., forte=1.):
    """four beats of a steam engine, the first one stronger"""
    q = q0; i = 0
    while q < q1: X(baforada(.17, i % 7, 1.), q, g + (2.5 if i % 4 == 0 else 0), pan); q += passo; i += 1
def efeitos(X):
    X.amb(grilo(5., 0), 0, 146, -39, .5); [X(pa_s(i), q, -19, -.2) for i, q in enumerate((8, 20, 48, 60))]; X.amb(vapor(4.6, 3, .4, 6.), 0, 146, -39, .5); X(norm(zunido(.4, 500, 1600, 3)), 104, -21); X.amb(despeja(1.0, 5), 106, 138, -19, .2)
    X(tinido(700, .3, 4), 141, -17, -.1); X.amb(areia_s(1.6, 7), 142, 190, -21); X(baque(.5, 66, 3), 144, -10)
    X.amb(vapor(4.6, 9, .5, 6.), 190, 328, -36, .3); X(apito(.7, (76, 79, 83), 3), 192, -21, .5); X(papel(.3, 4), 284, -17, -.3); X(baque(.35, 90, 8), 288, -17)
    X.amb(gente_(3.9, 14, 6), 328, 448, -34, .3); [X(norm(pf(branco(.22, i), 1500, 5000)) * np.hanning(n(.22)), q, -26, -.2) for i, q in enumerate(range(334, 392, 14))]; [X(tinido(2300 + 260 * i, .5, i), q, -22, .3 * (-1) ** i) for i, q in enumerate((354, 376, 402))]; X.amb(viva(1.6, 5, 18), 404, 450, -23, .1)
    X.amb(vapor(4.4, 11, .5, 6.), 448, 572, -38, .3); X(gemido(.7, 150, .8, 5), 462, -24, .2); X(bigorna(1.0, 420, 3), 484, -10, .15); X(baque(.6, 58, 4), 484, -9, .15); [X(bigorna(.35, 900 + 60 * i, i), q, -18 - (i % 2) * 5, .1) for i, q in enumerate((502, 514))]; X(pop(620, 1300), 530, -19)
    X.amb(gente_(3.9, 10, 9), 570, 686, -37, .3); X.amb(risada(2.2, 4, 118, .19), 574, 640, -19, .1); X(baque(.35, 80, 6), 638, -14, .1); X(moeda(.6, 2700), 634, -20, .2); X(apito(.8, (79, 83, 86, 91), 5), 664, -18, .2); X.amb(vapor(.7, 13, .03, .5), 673, 692, -20, .1)
    X.amb(vento(2.4, 4, (300, 900)), 684, 752, -32, .3); trem(X, 688, 750, 11, -21, -.15); X(apito(.8, (79, 83, 86, 91), 7), 703, -28, .5); X(pop(520, 1200), 708, -18, .3)
    X(boing(.25, 300), 757, -17, -.1); X(grilo(.35, 2), 762, -21, -.1); X.amb(asas(2.0, 3), 768, 826, -20, .4); X.amb(grilo(2.2, 3), 770, 826, -29, .4); [X(pop(480 + 40 * i, 1000 + 70 * i), 771 + i * 5, -23, .6 * (-1) ** i) for i in range(9)]; X.amb(rolar(2., 8, (60, 260)), 776, 826, -26, .5)
    X.amb(rolar(3.4, 12, (60, 300)), 822, 926, -24); [X(splosh(i), q, -14 - (i % 3) * 2, .3 * (-1) ** i) for i, q in enumerate((846, 851, 857, 863, 868, 875, 881, 886, 893, 899))]; trem(X, 824, 880, 10, -24); X.amb(patina(3.2, 5), 880, 976, -17, .4); [X(baforada(.12, i, 1.), q, -20) for i, q in enumerate(range(890, 958, 4))]; [X(splosh(20 + i), q, -20, .4 * (-1) ** i) for i, q in enumerate(range(904, 962, 8))]
    X(freada(.7, 4), 950, -23); X.amb(vapor(.9, 17, .03, .6), 961, 986, -16)
    X.amb(rolar(2.2, 21, (50, 280)), 988, 1044, -20, .3); X(gemido(.9, 74, .7, 3), 984, -15); X(norm(zunido(.4, 600, 1500, 7)), 1009, -22); X(tinido(1500, .5, 8), 1031, -17, .4)
    X.amb(rolar(3.4, 23, (50, 320)), 1040, 1142, -20); trem(X, 1042, 1106, 8, -23, -.2); X(apito(1.0, (74, 77, 81), 9), 1046, -19, -.2); X.amb(freada(1.2, 7), 1106, 1142, -27)
    X.amb(rolar(3.6, 25, (60, 320)), 1140, 1246, -26); trem(X, 1143, 1246, 7, -24); X(madeira(520, .3, 4), 1192, -13, .1); X(barra(.4, 330, .6, .1, .8, 5, 3), 1204, -16, .1); X(clique(.12, 900, 5000, .01, 4), 1206, -14, .1)
    X.amb(rolar(3.7, 27, (60, 320)), 1242, 1354, -28); trem(X, 1246, 1354, 7, -26); X.amb(areia_s(2.0, 31), 1262, 1318, -23, .4); X.amb(areia_s(1.6, 33), 1312, 1356, -17, .1); [X(pop(560 + 50 * i, 1100), 1306 + i * 6, -23, .4 * (-1) ** i) for i in range(5)]
    X.amb(rolar(1.1, 35, (50, 300)), 1351, 1382, -16, .1); X(explode(1.3, 6), 1381, -8); X(bigorna(1.6, 260, 7), 1381, -11, .1); X(baque(.9, 44, 9), 1381, -6); X(assobio_cai(.5, 900, 1700, 3), 1384, -20); X(boing(.6, 180), 1400, -13); X.amb(freada(2.8, 11), 1386, 1470, -18, .3); X.amb(areia_s(3., 37), 1386, 1470, -21, .3); X(gemido(1.3, 66, .7, 6), 1424, -16); X(baque(.6, 54, 11), 1468, -10); X.amb(vapor(.9, 41, .03, .5), 1470, 1498, -18)
    trem(X, 1500, 1566, 6, -21); X.amb(rolar(2.3, 43, (60, 320)), 1498, 1566, -27); X(apito(1.4, (76, 79, 83, 88), 11), 1508, -20, -.2); X.amb(viva(1.6, 9, 14), 1530, 1568, -28)
    X.amb(patina(3.2, 45), 1566, 1660, -25, .3); [X(norm(zunido(.25, 1400, 2600, i)), q, -26, .3 * (-1) ** i) for i, q in enumerate(range(1572, 1656, 14))]; X.amb(areia_s(1.5, 47), 1656, 1698, -20, .15); X(boing(.3, 230), 1666, -19); [X(passo(i, 170), q, -17, .1) for i, q in enumerate((1674, 1680, 1686, 1692))]
    X.amb(vapor(3.6, 49, .4, 6.), 1697, 1812, -37, .3); X.amb(gente_(3.7, 8, 12), 1697, 1812, -38, .3); X(gemido(.35, 260, 1.4, 8), 1746, -19, .1); X(tinido(1000, .5, 6), 1752, -16, .1); X(pop(420, 1300), 1764, -11, .1); X.amb(despeja(.7, 51), 1764, 1786, -19, .05); X(brilho_(), 1766, -17, .1); X.amb(viva(.9, 13, 3), 1768, 1796, -25, .05)
    X.amb(grilo(5.4, 0), 1810, 1966, -39, .4); [X(pa_s(9 + i), q, -20, p) for i, (q, p) in enumerate(((1832, -.4), (1843, .1), (1846, .4), (1866, -.4), (1874, .1), (1880, .4), (1902, -.3)))]; X(clique(.14, 1200, 6000, .008, 7), 1928, -9, .3); X(norm(zunido(.3, 500, 1900, 9)), 1927, -22); X(tinido(1900, .5, 9), 1942, -21, .2)
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def roca(b0, b1, AC, g=0., bv=1., perc=True):
        """banjo, bass and brushes that run like a train"""
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .6, .9 * bv, g=-11 + g)
            for k, x in enumerate((c[1], c[3], c[2], c[3])): t('dedo', banjo, i + k * .25, x, .35, (.95, .6, .75, .55)[k], g=-19 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .8 if i % 2 == 0 else .45, g=-16 + g); [t('perc', vassoura, i + k * .25, None, None, (.7, .4, .9, .45)[k], g=-25 + g) for k in range(4)]
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2); t('perc', ganza, i + .5, None, None, .5, g=-27 + g)
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['C3 G4 C5 E5', 'F2 F4 A4 C5', 'G2 G4 B4 D5', 'C3 G4 C5 E5']; TEN = ['A2 E4 A4 C5', 'A#2 F4 A#4 D5', 'A2 E4 A4 C5', 'G#2 E4 G#4 B4']
    furtivo(2, 9, MEN, .2); m.mel('sopro', fagote, 2.2, 'A3:.5! -:.5 C4:.5! -:.5 E4:.5! D#4:.5 E4:.5 C4:.5 A3:1!', g=-18)
    roca(13, 21, MAI, -.4); m.mel('sopro', assobio, 13.2, 'G5:.5! E5:.5 C5:1! D5:.5 E5:.5 F5:1! E5:.5! D5:.5 G4:1 B4:.5 D5:.5', g=-21, pan=.15, rev=-10)
    roca(22, 29, ['F2 F4 A4 C5', 'C3 G4 C5 E5', 'G2 G4 B4 D5', 'C3 G4 C5 E5'], 0., 1.); m.mel('cel', celesta, 22.4, 'A5:.5! C6:.5 F6:1! E6:.5! C6:.5 G5:1 B5:.5! D6:.5 G6:1!', g=-20)
    furtivo(30, 32, MEN, .1); furtivo(33, 37, MEN, .1); m.mel('sopro', fagote, 33.2, 'A3:.5! C4:.5 B3:.5 G#3:.5 A3:1!', g=-18)
    roca(38, 45, MAI, .1, 1.); m.mel('sopro', fagote, 38.4, 'C4:.5! E4:.5 G4:.5! E4:.5 F4:.5! A4:.5 C5:1! B4:.5 G4:.5 D4:1!', g=-17)
    roca(46, 50, ['A2 E4 A4 C5', 'F2 F4 A4 C5'], .5, 1.)
    m.mel('cordas', arco, 50.6, 'E4+G4:2 D#4+F#4:2', g=-21, trem=.6)
    furtivo(55, 62, TEN, .6); m.rufo(832, 930, g=-24, pas=3.75); m.mel('sopro', fagote, 55.4, 'A3:.5! A#3:.5 B3:.5 C4:.5 C#4:.5! D4:.5 D#4:.5 E4:.5 F4:.5! F#4:.5 G4:.5 G#4:.5', g=-17)
    m.mel('cordas', arco, 66, 'A3+D#4:2.6', g=-19, trem=.6)
    roca(70, 76, TEN, .4, 1.1); roca(76, 82, TEN, .1, 1.); m.mel('sopro', metal_, 70, 'A4:.5! A4:.5 C5:1! A#4:.5! A#4:.5 D5:1!', g=-19)
    furtivo(84, 90, ['D2 F4 A4 D5', 'E2 E4 G#4 B4'], .5); m.mel('cel', celesta, 84.2, 'D6:.5! F6:.5 A6:.5 F6:.5 E6:.5! G#6:.5 B6:1!', g=-20)
    m.mel('cordas', arco, 93.4, 'A3+E4:1.8 A#3+F4:1.4 B3+F#4:1.2', g=-19, trem=.7); m.rufo(1424, 1464, g=-20, pas=3.)
    roca(100, 104, MAI, 1.2, 1.2); m.mel('sopro', metal_, 100.2, 'C5:.5! E5:.5 G5:1! A5:.5! G5:.5 C6:1!', g=-16)
    furtivo(105, 110, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], -.1); m.mel('sopro', assobio, 105.2, 'E5:.5! D#5:.5 E5:.5 D#5:.5 E5:.5! B4:.5 D5:.5 C5:.5 A4:1!', g=-22, rev=-9); roca(110, 113, MAI, .2, 1.)
    furtivo(114, 116, MAI, .2); roca(118, 121, MAI, .4, 1.); m.mel('cel', celesta, 118, 'G5:.5! C6:.5 E6:.5 G6:1!', g=-18)
    furtivo(121, 128, MEN, .3); m.mel('sopro', fagote, 121.2, 'A3:.5! -:.5 C4:.5! -:.5 E4:.5! D#4:.5 E4:.5 C4:.5 A3:.5! -:.5 G#3:.5! B3:.5 A3:1!', g=-17)
    m.mel('dedo', banjo, 129.4, 'E4:.4! A3:.6!', g=-12); m.mel('baixo', baixo, 129.8, 'A2:.7!', g=-13)
    m.mudo = [(0, 26), (135, 146), (186, 196), (472, 492), (980, 990), (1104, 1108), (1380, 1398), (1488, 1500), (1806, 1816), (1922, 1938)]
    return m
