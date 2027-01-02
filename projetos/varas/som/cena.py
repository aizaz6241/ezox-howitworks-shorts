# som/cena.py : sound of the stolen fishing rods. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((148, 6, .6), (428, 7, .5), (447, 6, .5), (1258, 7, .6), (1311, 10, 1.0), (1984, 7, .6))
CAM = -16
def zumbe(d, f=58, sem=0): t = T(d); return norm(sum(np.sin(2 * np.pi * f * k * t + k) / k for k in (1, 2, 3, 5)) * (.8 + .2 * np.sin(2 * np.pi * .7 * t)) + .25 * pf(branco(d, sem), 90, 700))
def bipe_(f=1400, d=.09): t = T(d); return np.sin(2 * np.pi * f * t) * np.minimum(1, t / .004) * np.clip((d - t) / .02, 0, 1)
def costura(d, sem=0): t = T(d); u = (t * 13.) % 1.; return norm(pf(branco(d, sem), 500, 4200) * np.exp(-u / .16) + .7 * np.sin(2 * np.pi * 118 * t) * np.exp(-u / .3) + .25 * motor(d, 40, sem))
def pano_(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 300, 3800) * np.sin(np.pi * t / d) ** 1.4 * (.7 + .3 * np.sin(2 * np.pi * 9 * t)))
def chia(d, sem=0): t = T(d); return norm(pa(branco(d, sem), 3200) * (.6 + .4 * np.sin(2 * np.pi * 5 * t) ** 2) + .8 * crepita(d, 90, sem + 1, 9., 2500, 9000))
def splosh(sem=0): d = .24; t = T(d); r = 170 + 50 * (sem % 4); return norm(np.sin(2 * np.pi * np.cumsum(r + 380 * np.exp(-t / .025)) / SR) * np.exp(-t / .06) + .6 * pf(branco(d, sem), 400, 2600) * np.exp(-t / .05))
def splash(d=1.0, sem=0): t = T(d); return norm(pf(branco(d, sem), 300, 7000) * np.minimum(1, t / .012) * np.exp(-t / .22) + .8 * np.sin(2 * np.pi * np.cumsum(70 + 160 * np.exp(-t / .05)) / SR) * np.exp(-t / .12))
def agua(d, sem=0, f=(160, 2400), m=.5): t = T(d); return norm(pf(branco(d, sem), *f) * (1 - m + m * np.sin(2 * np.pi * t / 2.3 + sem) ** 2))
def passarinho(sem=0): d = .32; t = T(d); f = 3200 + 700 * np.sin(2 * np.pi * (9 + sem) * t) - 900 * t; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .12) * np.minimum(1, t / .01)
def soluco(sem=0): d = .42; t = T(d); f = (300 + 40 * sem) * (1 + .35 * np.sin(np.pi * t / d)); return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 1.2 * (.6 + .4 * np.sin(2 * np.pi * 11 * t)) + .2 * pf(branco(d, sem), 600, 2600) * np.sin(np.pi * t / d))
def molinete(d, sem=0): t = T(d); u = (t * (34 - 10 * t / d)) % 1.; return norm(pf(branco(d, sem), 1800, 8000) * np.exp(-u / .10))
def efeitos(X):
    X.amb(zumbe(4.8, 58, 1), 0, 142, -37, .5); [X(ronco(1.0, 2 + i), q, -25, .3) for i, q in enumerate((30, 88))]; [X(passo(i, 210), q, -24, -.3) for i, q in enumerate((14, 30, 46, 98, 112, 126))]; [X(madeira(620 + 60 * i, .12, i), q, -27, -.3) for i, q in enumerate((16, 48, 100, 128))]; [X(bipe_(1300 + 200 * i), q, -33, .4) for i, q in enumerate((40, 74, 120))]
    X.amb(zumbe(4.6, 41, 4), 126, 262, -34, .5); X(gemido(.5, 130, 1.3, 2), 138, -20, -.2); X(explode(1.3, 4), 148, -12, -.1); X(pancada(110, .9, .9, 5), 148, -11, -.1); X(norm(passa(1.0, .35, 300, 1800, .8, 6)), 150, -17, .2); X(pop(420, 1100), 197, -19, .4); X(tinido(1900, .5, 3), 212, -21, .4); X.amb(chia(2.6, 8), 184, 262, -24, .5); X(pop(300, 800), 233, -15, -.3); X(tinido(2300, .5, 5), 236, -22, -.3)
    X.amb(gente_(4.2, 18, 3, .5), 250, 372, -33, .2); [X(bipe_(880, .16), q, -25, .2) for q in range(258, 370, 18)]; X(pancada(160, .6, .7, 7), 292, -14); [X(passo(i, 170), q, -22, .5 * (-1) ** i) for i, q in enumerate(range(260, 366, 8))]; X(papel(.3, 4), 300, -25, -.3)
    X.amb(motor(.9, 34, 6), 412, 436, -23, .1); X(norm(zunido(.22, 400, 1300, 3)), 420, -21); X(pancada(125, .9, .8, 8), 428, -10, .1); X(pancada(140, .8, .8, 9), 447, -12, .1); X(tinido(1500, .4, 9), 448, -22, .1); X(bipe_(620, .12), 454, -25, -.3); X(bipe_(480, .16), 459, -25, -.3); X(tinido(2600, .7, 4), 459, -19, .3)
    X.amb(costura(3.4, 5), 482, 576, -25, .2); X(pano_(.7, 6), 540, -24, -.2); X(pano_(.6, 9), 578, -20, -.1); X(brilho_(), 590, -24)
    X(pano_(.45, 11), 600, -19); [X(pano_(.3, 12 + i), q, -25, .2 * (-1) ** i) for i, q in enumerate((616, 625, 634, 643))]; X.amb(risada(.8, 7, 118, .17), 645, 664, -19, .05)
    [X(baque(.25, 90 + 20 * i, i), q, -21, -.3) for i, q in enumerate((656, 668, 680))]; [X(papel(.25, 6 + i), q, -24, -.3) for i, q in enumerate((644, 654, 664, 674, 684))]; [X(passo(i, 160), q, -20, -.2 + .05 * i) for i, q in enumerate((692, 700, 708))]; X(pop(360, 900), 717, -18); X(assobio_cai(.5, 1300, 800, 3), 730, -26, .3)
    [X(pano_(.3, 30 + i), q, -23, .1 * (-1) ** i) for i, q in enumerate((756, 766, 776, 786))]; X(baque(.4, 80, 4), 810, -12); X(madeira(260, .3, 5), 811, -14); X.amb(rolar(2.5, 11, (50, 520)), 824, 896, -21, .3); X(explode(1.4, 9), 824, -18); X(norm(passa(1.3, .7, 200, 1200, .8, 4)), 836, -20)
    X.amb(chia(4.6, 21), 884, 1040, -33, .4); X.amb(zumbe(8.6, 50, 9), 884, 1110, -35, .4); [X(papel(.10, 40 + i), q, -27, -.3) for i, q in enumerate(range(892, 972, 10))]; X(pancada(190, .5, .8, 3), 934, -14); X(norm(bolha(0)), 996, -18, .2); [X(bolha(i % 5), q, -20, .3 * (-1) ** i) for i, q in enumerate((1002, 1009, 1015, 1020, 1027))]; X(splosh(3), 1012, -19, .2)
    [X(gemido(.35, 120 + 10 * i, 1.2, i), a - 8, -24, .2 * (-1) ** i) for i, a in enumerate((1070, 1092))]; [X(norm(passa(.32, .2, 400, 1500, .7, i)), a, -18, .1) for i, a in enumerate((1070, 1092, 1114, 1128, 1141))]; [X(clique_(i), a + 7, -13, .1) for i, a in enumerate((1070, 1092, 1114, 1128, 1141))]
    X.amb(zumbe(4.2, 58, 6), 1154, 1288, -36, .4); [X(bipe_(900 + 9 * i, .07), q, -26 + i * .25, .3) for i, q in enumerate(range(1160, 1254, 8))]; X(baque(.35, 90, 5), 1256, -13); X(papel(.3, 8), 1254, -20); X(assobio_cai(.55, 900, 380, 5), 1280, -24, -.2)
    X(norm(molinete(.7, 3)), 1309, -15, .1); X(norm(passa(.8, .25, 250, 2200, .9, 7)), 1311, -9); X(pano_(.5, 51), 1313, -9); X(baque(.9, 46, 7), 1318, -7); X(pancada(150, 1.0, .7, 12), 1318, -12); X(boing(.7, 150), 1320, -17); X(brilho_(('C5', 'E5', 'G5', 'C6', 'E6', 'G6')), 1326, -15); X(tinido(2100, .8, 8), 1344, -21, .2)
    X(norm(vapor(1.0, 5)), 1432, -24); X.amb(zumbe(3.4, 50, 12), 1424, 1538, -40, .5); [X(ronco(1.0, 11 + i), q, -24 - i, (-.4, .0, .4)[i % 3]) for i, q in enumerate((1466, 1482, 1498, 1514))]
    X(pancada(170, .5, .7, 14), 1557, -18); [X(norm(zunido(.28, 2400, 900, i)), 1590 + 5 * i, -22, -.3 + .2 * i) for i in range(4)]; X.amb(chia(1.6, 31), 1602, 1652, -29, .3); X(norm(passa(.6, .2, 250, 2000, .9, 9)), 1651, -14); X(pano_(.45, 61), 1653, -14); X(baque(.6, 60, 9), 1657, -14); [X(tinido(1700 + 260 * i, .4, i), 1664 + 3 * i, -22, -.3 + .2 * i) for i in range(4)]
    [X(soluco(i % 3), q, -22, .2) for i, q in enumerate((1712, 1724, 1735))]; X(papel(.25, 9), 1752, -22); X(brilho_(), 1768, -19, -.1); X(pop(420, 1100), 1797, -20); X(baque(.2, 120, 3), 1822, -22); [X(passo(i, 230), q, -25, -.4) for i, q in enumerate((1808, 1816, 1824, 1832))]
    [X(pop(360 + 90 * i, 900 + 160 * i), a, -14, (.3, -.3, .3, -.3)[i]) for i, a in enumerate((1846, 1857, 1868, 1879))]
    X.amb(agua(4.2, 41, (200, 1600), .7), 1908, 2029, -32, .4); [X(passarinho(i), q, -28, p) for i, (q, p) in enumerate(((1916, -.6), (1934, .5), (1962, .6), (2012, -.5)))]; [X(splosh(i), q, -22, .4) for i, q in enumerate((1970, 1975, 1980))]; X(splash(1.1, 44), 1984, -10, .3); X(norm(molinete(.6, 8)), 1984, -18, .2); X(boing(.5, 210), 1988, -19, .2); X(brilho_(), 1996, -19, .1)
def clique_(sem=0): d = .12; t = T(d); return norm(pf(branco(d, sem), 700, 4200) * np.exp(-t / .010) + .6 * np.sin(2 * np.pi * 1500 * t) * np.exp(-t / .012))
def bolha(sem=0): d = .12; t = T(d); return norm(np.sin(2 * np.pi * np.cumsum(420 + 90 * sem + 2600 * t) / SR) * np.exp(-t / .035) * np.minimum(1, t / .004))
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def gato(b0, b1, AC, g=0., bv=1., perc=True):
        """sneaky walking bass, plucked chords after the beat, brushes"""
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[(i - b0) % 2 and 1 or 0], .7, .9 * bv, g=-11 + g); m.ac('dedo', pizz, i + .5, c[1:], .22, .75, g=-17 + g, pan=.2)
            if perc: t('perc', vassoura, i, None, None, .5, g=-25 + g); t('perc', vassoura, i + .66, None, None, .35, g=-26 + g); t('perc', bumbo, i, None, None, .6 if i % 2 == 0 else .3, g=-17 + g)
    def pe(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .35, .8, g=-12 + g); m.ac('dedo', pizz, i + .5, c[1:3], .2, .65, g=-18 + g, pan=.2)
    MEN = ['A2 E3 A3 C4', 'F2 C3 F3 A3', 'D2 A2 D3 F3', 'E2 B2 E3 G#3']; MAI = ['C2 G3 C4 E4', 'A1 E3 A3 C4', 'F2 C4 F4 A4', 'G2 G3 B3 F4']; TEN = ['A2 E3 A3 C4', 'A#2 F3 A#3 D4', 'A2 E3 A3 C4', 'G#2 D3 G#3 B3']
    gato(2, 9, MEN, .1); m.mel('sopro', fagote, 2.2, 'A3:.5! -:.25 C4:.25 E4:.5! D#4:.5 E4:.5 C4:.5 A3:1! G#3:.5 A3:.5', g=-18)
    gato(10, 17, TEN, .2, 1.1); m.mel('sopro', fagote, 10.2, 'A3:.5! A#3:.5 A3:1! C4:.5 B3:.5 A#3:.5 A3:1.5', g=-18); m.mel('cel', celesta, 15.6, 'E6:.25! C6:.25 A5:.5!', g=-18)
    pe(17, 24, TEN, .4); m.mel('cordas', arco, 17, 'A3+C4:2 A#3+D4:2 B3+E4:2.6', g=-21, trem=.6)
    gato(25, 32, MEN, .1); m.mel('sopro', fagote, 25, 'E3:.5! F3:.5 F#3:.5 G3:.5 G#3:1! -:.5 E3:.5 C4:.5! B3:.5 A#3:.5 A3:.5', g=-18)
    pe(33, 40, MAI, .1); m.mel('cel', celesta, 33, 'E6:.5! G6:.5 C6:.5 E6:.5 A5:.5! C6:.5 E6:1 F6:.5! A6:.5 C7:1!', g=-20)
    gato(43, 50, MEN, .2); m.mel('sopro', assobio, 43.6, 'E5:.5! -:.5 C5:.5! -:.5 A5:.5! G#5:.5 A5:.5 E5:.5 D5:.5! C5:.5 B4:.5', g=-22, pan=.15, rev=-10)
    gato(50, 55, MAI, .2); m.rufo(812, 826, g=-24, pas=2.6); gato(55, 59, MAI, .5, 1.1); m.mel('sopro', metal_, 55.2, 'G4:.5! C5:.5 E5:.5 G5:1.2!', g=-19, pan=.1)
    pe(60, 69, TEN, .1); m.mel('cordas', arco, 60, 'A3+C4:2.4 G#3+B3:2.4', g=-22, trem=.5); m.mel('sopro', fagote, 65.6, 'E3:.5! D#3:.5 D3:.5 C#3:1!', g=-18)
    gato(70, 77, MEN, .2, 1.1); m.mel('sopro', fagote, 70.2, 'A3:.5! A3:.5 B3:.5 C4:1! C4:.5 D4:.5 E4:1! F4:.5 G#4:.5', g=-18)
    pe(78, 83, TEN, .3); m.mel('cordas', arco, 78, 'A3+A#3:2.4 B3+C4:2.4', g=-19, trem=.7)
    m.mel('cel', celesta, 87.8, 'C5:.25! E5:.25 G5:.25 C6:.25 E6:.25 G6:1!', g=-16); m.mel('cordas', arco, 88, 'C4+E4+G4:2.8 F4+A4+C5:2. G4+B4+D5:1.8', g=-16); gato(88, 95, ['C2 G3 C4 E4', 'F2 C4 F4 A4', 'G2 G3 B3 F4'], .4, 1.1); m.mel('sopro', metal_, 89, 'G4:.5! C5:.5 E5:1! F5:.5 A5:.5 G5:1.5!', g=-18, pan=.1)
    for i in range(96, 102): c = ['C3 E4 G4', 'F2 F4 A4', 'G2 D4 F4'][(i - 96) // 2].split(); t('baixo', baixo, i, c[0], .9, .6, g=-16); m.ac('cel', celesta, i + .5, c[1:], .5, .6, g=-23)
    m.mel('cel', celesta, 96, 'E6:.75! G6:.25 E6:1 D6:.75! F6:.25 D6:1 C6:.5 B5:.5 C6:1', g=-20)
    pe(102, 110, ['C2 G3 C4 E4', 'A1 E3 A3 C4'], .1); m.mel('cel', celesta, 102.4, 'G5:.5! E5:.5 C5:.5 E5:.5 G5:.5! A5:.5', g=-22); gato(110, 113, ['F2 C4 F4 A4', 'G2 G3 B3 F4'], .3); m.mel('cel', celesta, 110.2, 'A5:.25! C6:.25 F6:.5! E6:.5 D6:.5 C6:.5!', g=-19)
    m.mel('cordas', arco, 113.4, 'F4+A4:1.8 E4+G4:1.8 D4+F4:1.2 C4+E4:1.2', g=-20, vib=1.6); pe(117, 119, ['C2 G3 C4 E4'], .1)
    pe(119, 127, TEN, .2); m.mel('sopro', fagote, 119.6, 'A3:.5! A#3:.5 B3:.5 C4:.5 C#4:.5 D4:.5', g=-18)
    gato(128, 134, MAI, .3); m.mel('sopro', assobio, 128, 'E5:.5! G5:.5 C6:1! B5:.5 A5:.5 G5:1!', g=-21, pan=.15, rev=-10); m.mel('cel', celesta, 133.2, 'C6:.25! E6:.25 G6:.25 C7:.8!', g=-16)
    m.mudo = [(0, 26), (598, 602), (645, 657), (1030, 1040), (1254, 1309), (1786, 1795), (1906, 1916)]
    return m
