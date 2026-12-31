# som/cena.py : sound of the sugar wall. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((130, 5, .5), (1003, 8, .5), (1040, 9, .8), (1391, 11, 1.0), (1500, 6, .5), (1670, 6, .5))
CAM = -16
def areia_s(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 2600, 9500) * (.7 + .3 * np.sin(2 * np.pi * 3.1 * t + sem)) + .5 * crepita(d, 260, sem + 1, 9., 3500, 10000))
def grilo(d, sem=0): t = T(d); return norm(np.sin(2 * np.pi * (4300 + 160 * sem) * t) * (np.sin(2 * np.pi * (17 + sem) * t) > .2) * (np.sin(2 * np.pi * (1.25 + .1 * sem) * t + sem) > -.2))
def passarinho(sem=0): d = .32; t = T(d); f = 3200 + 700 * np.sin(2 * np.pi * (9 + sem) * t) - 900 * t; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .12) * np.minimum(1, t / .01)
def betoneira(d, sem=0): t = T(d); return norm(motor(d, 21, sem) + .8 * rolar(d, sem + 1, (70, 420)) * (.6 + .4 * np.sin(2 * np.pi * .62 * t)) + .35 * pf(branco(d, sem + 2), 700, 2600) * (np.sin(2 * np.pi * 1.9 * t + 1) > .55))
def splosh(sem=0): d = .24; t = T(d); r = 170 + 50 * (sem % 4); return norm(np.sin(2 * np.pi * np.cumsum(r + 380 * np.exp(-t / .025)) / SR) * np.exp(-t / .06) + .6 * pf(branco(d, sem), 400, 2600) * np.exp(-t / .05))
def gole(sem=0): d = .34; t = T(d); return norm(pf(branco(d, sem), 700, 3800) * np.sin(np.pi * t / d) ** 1.5 * (.6 + .4 * np.sin(2 * np.pi * 24 * t)))
def chupa(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 500, 3000) * (.5 + .5 * np.sin(2 * np.pi * (17 + 5 * t) * t)) + .4 * np.sin(2 * np.pi * np.cumsum(260 + 120 * t + 60 * np.sin(2 * np.pi * 15 * t)) / SR))
def bolha(sem=0): d = .12; t = T(d); return norm(np.sin(2 * np.pi * np.cumsum(420 + 90 * sem + 2600 * t) / SR) * np.exp(-t / .035) * np.minimum(1, t / .004))
def rangido(d, f=210, sem=0): t = T(d); return norm(np.sign(np.sin(2 * np.pi * np.cumsum(f + 70 * np.sin(2 * np.pi * 1.7 * t + sem) + 30 * t) / SR)) * (.4 + .6 * (np.sin(2 * np.pi * 21 * t) > 0)) * np.sin(np.pi * t / d) ** .6)
def efeitos(X):
    X.amb(betoneira(6., 3), 0, 182, -33, .6); X.amb(areia_s(4.4, 5), 0, 132, -27, .4); [X(passarinho(i), q, -30, p) for i, (q, p) in enumerate(((30, -.6), (66, .6), (118, -.4)))]
    X.amb(risada(.9, 4, 118, .17), 159, 184, -17, .06); X(baque(.35, 90, 2), 158, -16)
    X(madeira(300, .25, 3), 181, -17, -.2); X(tinido(1900, .4, 5), 198, -22, .3); X(tinido(2100, .35, 8), 236, -22, .3); X(baque(.3, 110, 4), 233, -18, -.1)
    X.amb(vento(3., 4, (260, 900)), 246, 336, -36, .4); [X(pancada(120 + 7 * i, .5, .8, i), a, -15 - (i % 2) * 2, .15) for i, a in enumerate([264 + i * 7 for i in range(9)])]; [X(passo(i, 190), q, -22, -.1) for i, q in enumerate((272, 280, 288))]
    X(gole(3), 350, -17); X(pop(300, 700), 366, -20); X.amb(areia_s(1.0, 9), 404, 434, -24, .15); X(tinido(2600, .4, 7), 400, -21, .2); X(brilho_(), 430, -25, .1)
    [X(passo(i, 180), q, -20, -.3 + .1 * i) for i, q in enumerate((476, 483, 490, 497))]; X(norm(zunido(.3, 500, 1500, 3)), 470, -23); X(gemido(.5, 120, 1.2, 5), 503, -21, -.1); [X(passo(i + 4, 130), q, -17, -.2 + .15 * i) for i, q in enumerate((508, 514, 520, 526, 532))]; X(pop(380, 900), 536, -18); [X(areia_s(.35, 20 + i) * np.hanning(n(.35)), q, -21, .15) for i, q in enumerate((482, 521, 548))]; X(tinido(2200, .5, 3), 558, -21, .2)
    X.amb(risada(1.5, 7, 122, .18), 576, 622, -20, .08); [X(norm(zunido(.28, 1500, 300, i)), a - 9, -23, .2 * (-1) ** i) for i, a in enumerate((628, 636, 643, 650, 657))]; [X(baque(.45, 62 + 5 * i, i), a, -11, .15 * (-1) ** i) for i, a in enumerate((628, 636, 643, 650, 657))]; X.amb(areia_s(.8, 31), 630, 662, -27, .1); X.amb(risada(.8, 9, 118, .17), 660, 684, -21, .05)
    X.amb(risada(.8, 11, 118, .17), 672, 696, -22, .05); X(pop(420, 1000), 716, -20, -.1); X(rangido(.28, 260, 2), 731, -21); X(estalo(300, 1400, .12), 742, -11); X(tinido(1500, .6, 4), 743, -17); X.amb(risada(1.2, 13, 120, .17), 748, 786, -22, .06); X(brilho_(), 763, -18, .1)
    X.amb(gente_(3.8, 12, 5), 776, 888, -34, .3); [X.amb(risada(1.6, 15 + i, f, .16 + .02 * i), a, a + 46, -22 - i, .1) for i, (a, f) in enumerate(((786, 120), (800, 190), (826, 150), (842, 210)))]; X(madeira(420, .2, 6), 806, -18, .2); X(madeira(440, .2, 7), 846, -18, .2)
    X.amb(vento(3.6, 7, (240, 800)), 880, 990, -36, .4); [X(bigorna(.5, 520 + 40 * i, i), a, -13, .1) for i, a in enumerate((912, 929, 946, 963))]; [X(pancada(150, .5, .8, i), a, -14, .1) for i, a in enumerate((912, 929, 946, 963))]; [X(passo(i, 160), q, -22, -.1) for i, q in enumerate((920, 924, 937, 941, 954, 958))]
    X(norm(zunido(.25, 400, 1400, 7)), 995, -21); X(bigorna(1.0, 460, 9), 1003, -10, .1); X(pancada(130, .8, .8, 9), 1003, -10, .1); X(norm(zunido(.25, 400, 1400, 8)), 1032, -21); X(bigorna(1.2, 390, 11), 1040, -9, .1); X(estalo(260, 1700, .13), 1040, -8, .1); X(boing(.7, 150), 1042, -13); X(assobio_cai(.5, 1500, 700, 3), 1044, -22, .2)
    [X(passo(i, 150), q, -17, -.2 + .05 * i) for i, q in enumerate((1059, 1067, 1075, 1083))]; [X(baque(.28, 48, i), q, -13) for i, q in enumerate((1098, 1104, 1116, 1122, 1131, 1136, 1142))]; X.amb(gemido(1.4, 210, 1.25, 4), 1100, 1146, -29, .3); X(baque(.4, 80, 3), 1146, -16); X(norm(pf(branco(.55, 3), 500, 3600)) * np.hanning(n(.55)), 1187, -15, .2)
    X.amb(grilo(8.8, 0), 1192, 1452, -38, .6); [X(passo(i, 230), q, -24, -.1) for i, q in enumerate((1194, 1201, 1208))]; X.amb(rangido(.5, 90, 3), 1240, 1256, -30, .1); [X(splosh(i), q, -13 - (i % 2) * 2, .1) for i, q in enumerate((1246, 1256, 1265, 1274, 1283))]; X(pop(360, 900), 1284, -18, .2); X(boing(.35, 210), 1302, -20, .2)
    X(rangido(.42, 230, 5), 1334, -15, .1); X(clique(.12, 700, 4000, .01, 4), 1346, -12, .1); X.amb(rolar(1.1, 9, (60, 380)), 1354, 1391, -17, .2); X(gemido(1.0, 66, .7, 6), 1360, -14); X(baque(1.0, 40, 9), 1391, -5); X(explode(1.3, 6), 1391, -10); X(rolar(.8, 12, (90, 700)) * np.exp(-T(.8) / .25), 1393, -15); X(brilho_(('C5', 'G5', 'C6', 'E6', 'G6')), 1408, -18)
    X.amb(norm(pf(branco(6.6, 41), 120, 700)), 1440, 1636, -34, .5); [X.amb(chupa(1.3, i), 1454 + 6 * i, 1492, -26, .15) for i in range(2)]; [X(bolha(i % 5), q, -20, .4 * (-1) ** i) for i, q in enumerate((1450, 1457, 1466, 1475, 1483, 1532, 1545, 1578, 1590))]; X(pancada(170, .8, .9, 5), 1500, -9); [X(estalo(500 + 90 * i, 2200, .07), 1494 + i * 3, -15, .3 * (-1) ** i) for i in range(5)]
    X.amb(areia_s(1.0, 43), 1536, 1562, -22, .2); [X(tinido(2400 + 230 * i, .35, i), 1548 + 3 * i, -22, .35 * (-1) ** i) for i in range(6)]; X(pop(300, 1000), 1557, -16); X(boing(.6, 140), 1605, -14); X(splosh(6), 1604, -17)
    [X(passarinho(i), q, -27, p) for i, (q, p) in enumerate(((1636, -.6), (1644, .5), (1700, .6)))]; [X(passo(i, 160), q, -19) for i, q in enumerate((1636, 1643))]; X(espanto(.8, 3), 1668, -19); X(norm(gemido(.6, 190, 1.5, 3)), 1669, -18)
    X(papel(.3, 4), 1726, -17, .3); [X(baque(.26, 50, i), q, -17) for i, q in enumerate((1762, 1768, 1780, 1786, 1798, 1804))]; X(norm(gole(8)), 1790, -20)
    X.amb(betoneira(3.4, 7), 1812, 1912, -33, .3); X.amb(areia_s(3.4, 47), 1812, 1912, -28, .3); X.amb(risada(2.6, 17, 196, .15), 1826, 1912, -24, .1); X(passarinho(2), 1830, -30, .5)
def clique(d=.12, a=900, b=5000, dec=.01, sem=0): t = T(d); return norm(pf(branco(d, sem), a, b) * np.exp(-t / dec) + .5 * np.sin(2 * np.pi * 1800 * t) * np.exp(-t / dec))
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def gato(b0, b1, AC, g=0., bv=1., perc=True):
        """sneaky walking bass, plucked chords after the beat, brushes"""
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[(i - b0) % 2 and 1 or 0], .7, .9 * bv, g=-11 + g); m.ac('dedo', pizz, i + .5, c[1:], .22, .75, g=-17 + g, pan=.2)
            if perc: t('perc', vassoura, i, None, None, .5, g=-25 + g); t('perc', vassoura, i + .66, None, None, .35, g=-26 + g); t('perc', bumbo, i, None, None, .6 if i % 2 == 0 else .3, g=-17 + g)
    def pe(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .35, .8, g=-12 + g); m.ac('dedo', pizz, i + .5, c[1:3], .2, .65, g=-18 + g, pan=.2)
    MEN = ['D2 A3 D4 F4', 'A#1 A#3 D4 F4', 'G2 A#3 D4 G4', 'A1 A3 C#4 E4']; MAI = ['F2 A3 C4 F4', 'A#1 A#3 D4 F4', 'C2 G3 C4 E4', 'F2 A3 C4 F4']; TEN = ['D2 A3 D4 F4', 'D#2 A#3 D#4 G4', 'D2 A3 D4 F4', 'C#2 G#3 C#4 E4']
    gato(2, 8, MEN, .2); m.mel('sopro', fagote, 2.2, 'D3:.5! -:.25 F3:.25 A3:.5! G#3:.5 A3:.5 F3:.5 D3:1!', g=-18)
    gato(12, 16, ['G2 A#3 D4 G4', 'A1 A3 C#4 E4'], .1); m.mel('sopro', fagote, 12.2, 'G3:.5! A#3:.5 D4:1! C#4:.5 A3:.5', g=-19)
    m.mel('cordas', arco, 17, 'D4+F4:2 C#4+E4:3', g=-20, trem=.5)
    gato(23, 29, MEN, -.1, .8); m.mel('sopro', assobio, 23.2, 'D5:.5! F5:.5 A5:1! G#5:.5 A5:.5 F5:1! E5:.5 D5:.5', g=-22, pan=.15, rev=-10)
    gato(30, 37, MAI, .2, 1.); m.mel('sopro', fagote, 30.2, 'F3:.5! A3:.5 C4:.5 A3:.5 D4:1! C4:.5 A#3:.5 A3:.5! G3:.5 F3:1!', g=-18)
    gato(39, 44, MAI, .5, 1.1); m.mel('cel', celesta, 42, 'C6:.5! F6:.5 A6:.5 C7:1!', g=-19)
    pe(46, 51, MEN, .2); m.mel('sopro', fagote, 46.2, 'D3:.5! E3:.5 F3:.5 A3:.5 G#3:1 A3:.5', g=-18); m.mel('cel', celesta, 50.8, 'A5:.4! D6:.6!', g=-17)
    gato(52, 58, MAI, .5, 1.1); m.mel('sopro', assobio, 52.2, 'C5:.5! F5:.5 A5:1! A#5:.5 A5:.5 G5:1! F5:1!', g=-20, pan=.15, rev=-10)
    gato(59, 65, TEN, .4, 1.1); m.mel('sopro', fagote, 59.2, 'D3:.5! D3:.5 D#3:1! D3:.5! D3:.5 C#3:1! D3:.5 F3:.5', g=-17)
    pe(66, 69, TEN, .3); m.mel('cordas', arco, 71, 'D4+D#4:2.4 E4+F4:1.7', g=-20, trem=.7)
    pe(80, 88, MEN, .1); m.mel('sopro', assobio, 80.2, 'D5:.5! -:.5 F5:.5! -:.5 A5:.5! G#5:.5 A5:.5 F5:.5 D5:1! -:1 C#5:.5 D5:.5 E5:.5 F5:.5', g=-23, rev=-9)
    m.mel('cordas', arco, 89, 'A3+C#4:1.6', g=-19, trem=.7)
    m.mel('cel', celesta, 93.6, 'D5:.25! F5:.25 A5:.25 D6:.25 F6:.25 A6:1!', g=-16); m.mel('cordas', arco, 93.8, 'D4+F#4+A4:2.6', g=-17)
    pe(97, 108, ['F2 A3 C4 F4', 'C2 G3 C4 E4'], .1); m.mel('cel', celesta, 97, 'C6:.5! A5:.5 F5:.5 A5:.5 C6:.5! D6:.5', g=-21); m.mel('cel', celesta, 104, 'F6:.5! E6:.5 C6:.5 A5:.5 G5:.5 F5:1!', g=-20)
    gato(109, 114, MAI, .3); m.mel('sopro', assobio, 109.2, 'A5:.5! G5:.5 F5:1! D5:.5 E5:.5 F5:1!', g=-21, pan=.15, rev=-10)
    pe(115, 119, TEN, .4); m.mel('sopro', fagote, 115.2, 'D3:.5! D#3:.5 E3:.5 F3:.5 F#3:.5 G3:.5 G#3:1!', g=-17)
    gato(121, 128, MEN, .3); m.mel('sopro', fagote, 121.4, 'D3:.5! -:.25 F3:.25 A3:.5! G#3:.5 A3:.5 F3:.5 D3:.5! C#3:.5 D3:.5! F3:.5 E3:.5 C#3:.5', g=-18)
    m.mudo = [(0, 26), (121, 131), (172, 180), (1040, 1056), (1136, 1147), (1188, 1198), (1318, 1328), (1388, 1402), (1494, 1504), (1716, 1722), (1810, 1818)]
    return m
