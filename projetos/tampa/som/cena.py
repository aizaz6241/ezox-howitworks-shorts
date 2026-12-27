# som/cena.py : sound of the thief who only steals squares. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((442, 6, .5), (1057, 9, .8), (1149, 7, .6), (1507, 8, .7), (1591, 8, .6))
CAM = -15
def camin(d, sem=0, k=1.): t = T(d); f = 34 * k; ph = np.cumsum(f * (1 + .03 * np.sin(2 * np.pi * .7 * t))) / SR; return norm(np.sin(2 * np.pi * ph) + .7 * np.sin(4 * np.pi * ph) + .5 * np.sin(6 * np.pi * ph + 1) + .5 * pf(branco(d, sem), 80, 420) + .25 * pf(branco(d, sem + 1), 700, 2600))
def chega(d, pico, sem=0, k=1.): t = T(d); return camin(d, sem, k) * (np.exp(-np.abs(t - pico) / .55))
def ferro(f0=210, d=1.3, sem=0): return norm(pancada(f0, d, .75, sem, .8) + .8 * barra(d, f0 * 2.37, .8, .5, .7, 7, sem + 1))
def raspa(d=.6, sem=0): t = T(d); return norm((crepita(d, 200, sem, 9., 900, 5200) + .8 * pf(branco(d, sem), 500, 2800)) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .8)
def elos(d=.8, sem=0): r = np.random.default_rng(sem); x = np.zeros(n(d + .4)); [x.__setitem__(slice(a, a + len(y)), x[a:a + len(y)] + y * r.uniform(.4, 1.)) for a, y in ((int(r.uniform(0, d) * SR), tinido(r.uniform(2100, 3900), .25, i)) for i in range(int(d * 16)))]; return norm(x)
def grilo(d, sem=0): t = T(d); return norm(np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 17 * t) > .2) * (np.sin(2 * np.pi * 1.25 * t + sem) > .1))
def passaro(f=3000, sem=0): d = .16; t = T(d); return norm(np.sin(2 * np.pi * np.cumsum(f + 700 * np.sin(np.pi * t / d * 2)) / SR) * np.sin(np.pi * t / d))
def pinga(sem=0): return norm(estalo(700 + 90 * sem, 1700 + 120 * sem, .10))
def gole(): return norm(estalo(260, 520, .12))
def disca(): return norm(np.concatenate([np.sin(2 * np.pi * a * T(.07)) + np.sin(2 * np.pi * b * T(.07)) for a, b in ((697, 1209), (770, 1336), (852, 1477))]))
def efeitos(X):
    X.amb(vento(5.8, 2, (240, 800)), 0, 172, -34, .3); [X(passaro(2900 + 160 * i, i), q, -30, .5 * (-1) ** i) for i, q in enumerate((104, 110, 172, 178))]
    X.amb(rolar(1.3, 3, (90, 420)), 2, 40, -21, -.3); X(assobio_cai(.55, 1500, 500, 3), 40, -21); X(boing(.35, 210), 56, -23); X(tinido(2100, .6, 4), 70, -25, .3); X(norm(zunido(.35, 500, 1500, 3)), 98, -23)
    X.amb(gente_(2.2, 6, 4), 108, 172, -33, .3); [X(passo(i, 170), q, -24, -.2) for i, q in enumerate(range(108, 168, 6))]
    [(X(norm(passa(.5, .25, 200, 1300, .8, i)), q - 6, -20), X(ferro(230 + 25 * i, .7, i), q + 3, -19, .1)) for i, q in enumerate((184, 211, 237))]; X(gole(), 176, -26, .3)
    X.amb(grilo(3.4, 1), 268, 312, -36, .2); X(passo(2, 260), 278, -16, .3); X(tinido(1500, .3, 3), 281, -22, .3); X(norm(zunido(.4, 900, 300, 3)), 306, -23); [X(passaro(3000 + 120 * i, i + 4), q, -29, .4) for i, q in enumerate((316, 322))]; [X(passo(i, 170), q, -24, -.3) for i, q in enumerate(range(314, 336, 6))]; X(espanto(.7, 3, 5), 377, -23)
    X.amb(gemido(1.7, 120, 1.25, 4, .7), 392, 442, -25, .2); X.amb(raspa(1.6, 5), 394, 442, -28, .2); X(pop(500, 1300), 421, -19); X(ferro(170, 1.5, 7), 443, -8); X(baque(.6, 52, 5), 443, -9); X.amb(vapor(.8, 4, .05, .4), 446, 470, -24, .1)
    X(boing(.3, 260), 472, -23); [X(passo(i, 210), q, -22, .4 * (-1) ** i) for i, q in enumerate((468, 474, 480, 486))]; X(tinido(3100, .35, 5), 492, -13); X(tinido(2700, .35, 6), 496, -14); X.amb(risada(.8, 3, 150, .17), 582, 604, -27, .05)
    X.amb(grilo(4.6, 2), 584, 724, -35, .2); X.amb(np.concatenate([ronco(.8, i) for i in (1, 2)]), 588, 612, -27, .1); X.amb(chega(3.0, 1.15, 4), 586, 660, -17, .15); X(ferro(180, 1.2, 9), 626, -15, -.1); X(baque(.5, 50, 3), 638, -19); X(norm(zunido(.3, 500, 1700, 5)), 640, -21)
    X(elos(.9, 3), 656, -17, .1); X(elos(.7, 5), 678, -19, .1); X(clique(.12, 900, 5000, .01, 4), 700, -13); X(tinido(1900, .4, 7), 701, -17); [X(passaro(3000 + 120 * i, i + 8), q, -29, .4) for i, q in enumerate((728, 734, 792))]; [X(passo(i, 170), q, -24, -.3) for i, q in enumerate(range(726, 748, 6))]; X(espanto(.8, 6, 5), 788, -22)
    [X(passo(i, 170), q, -22, -.3 + .05 * i) for i, q in enumerate(range(802, 850, 7))]; X(baque(.35, 78, 5), 862, -16); X(ferro(260, .5, 11), 862, -21); [X(ferro(300, .35, 12 + i), q, -20) for i, q in enumerate((934, 941))]
    X.amb(grilo(2.6, 4), 972, 1040, -35, .2); [X(sino(64, 1.6), q, -22, .3) for q in (978, 996)]; X.amb(chega(4.2, 2.93, 8), 970, 1096, -13, .2); X(ferro(150, 1.6, 13), 1057, -7); X(baque(.7, 46, 5), 1057, -8); X(boing(.6, 150), 1060, -15); X(raspa(.4, 9), 1068, -20); X(assobio_cai(.9, 1500, 340, 3), 1086, -14); X(ferro(130, 1.2, 14), 1096, -20); X(assobio_cai(.35, 2100, 900, 5), 1112, -22)
    [X(pinga(i), q, -25, .5 * (-1) ** i) for i, q in enumerate((1162, 1190, 1222, 1262, 1300, 1342, 1364))]; X(assobio_cai(.5, 900, 330, 6), 1130, -17); X(baque(.8, 58, 6), 1149, -7); X(gemido(.4, 210, .8, 7), 1150, -18, -.3); X.amb(vapor(.8, 8, .05, .5), 1151, 1180, -23, .05); X(pop(420, 1000), 1184, -18, .2)
    X(norm(zunido(.6, 400, 1300, 6)), 1250, -23); X(brilho_(('C6', 'E6', 'G6')), 1312, -21); X(boing(.3, 220), 1356, -24)
    X(norm(zunido(.4, 500, 1700, 7)), 1417, -19); X(tinido(2300, .4, 8), 1440, -21); [X(passaro(2900 + 160 * i, i + 12), q, -30, .5) for i, q in enumerate((1384, 1390))]
    X.amb(chega(2.6, 1.0, 12), 1474, 1552, -17, .2); X(ferro(160, 1.4, 15), 1507, -9); X(raspa(.5, 11), 1522, -23); X(norm(zunido(.5, 700, 1500, 9)), 1536, -22); X(assobio_cai(.95, 1700, 320, 7), 1560, -15); X(ferro(120, 1.6, 16), 1591, -8); X(baque(.8, 44, 7), 1591, -9)
    [(X(ferro(420 + 60 * i, .7, 17 + i), q, -12), X(tinido(1500 + 200 * i, .4, i), q, -17)) for i, q in enumerate((1640, 1657, 1672))]; X(gemido(.35, 160, .8, 9), 1682, -23)
    [X(ferro(240 + 20 * i, .8, 20 + i), q, -16) for i, q in enumerate((1699, 1716))]; X.amb(rolar(1.8, 12, (300, 1200)), 1732, 1786, -29, .2); X(brilho_(('G5', 'C6', 'E6')), 1779, -21)
    X.amb(rolar(2.4, 14, (120, 520)), 1792, 1858, -22, .2); [(X(boing(.25, 240 + 20 * i), q, -23), X(ferro(280, .4, 24 + i), q + 10, -18)) for i, q in enumerate((1800, 1818, 1836))]
    X(disca(), 1884, -22, .2); X(pop(480, 1200), 1933, -17, .2); [X(passaro(3000 + 120 * i, i + 20), q, -29, .4) for i, q in enumerate((1862, 1868))]
    [X(passo(i, 190), q, -22, .4) for i, q in enumerate((1962, 1969, 1975))]; X(norm(papel(.3, 7)), 1992, -17, .2); X(brilho_(('C6', 'E6', 'G6')), 1999, -20, .2); X(boing(.45, 170), 2017, -17, -.2)
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', banjo if i % 2 else pizz, i + .5, c[1:], .3, .8, g=-17 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g); t('perc', ganza, i + .25, None, None, .4, g=-27 + g)
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2); t('perc', ganza, i + .5, None, None, .5, g=-27 + g)
    MEN = ['D2 F4 A4 D5', 'Bb1 F4 Bb4 D5', 'G2 G4 Bb4 D5', 'A2 E4 G4 C#5']; MAI = ['F2 F4 A4 C5', 'D2 F4 A4 D5', 'Bb1 F4 Bb4 D5', 'C2 E4 G4 Bb4']
    furtivo(2, 11, MEN, .2); m.mel('sopro', fagote, 2.2, 'D3:.5! F3:.5 A3:.5 F3:.5 D3:1! C#3:.5 E3:.5 G3:1! F3:.5! E3:.5 D3:1', g=-18)
    base(11, 18, MEN, .8, True, -.6); m.mel('dedo', pizz, 11.5, 'A4:.5! D5:.5 F5:.5 E5:.5 D5:.5! C#5:.5 A4:1! D5:.5! E5:.5 F5:1', g=-17)
    furtivo(18, 21, MEN, .3); m.mel('sopro', assobio, 18.2, 'D5:.5! F5:.5 E5:.5 D5:.5 A4:1!', g=-20, rev=-9); m.mel('cel', celesta, 21.4, 'D5:.5 C#5:.5 C5:.5 B4:1', g=-19)
    base(26, 39, MAI, .9, True, -.2); m.mel('sopro', fagote, 26.2, 'F3:.5! A3:.5 C4:.5 A3:.5 D4:1! C4:1 A#3:.5! D4:.5 C4:.5 A3:.5 G3:1!', g=-17); m.mel('sopro', metal_, 33, 'C4:.5! F4:.5 A4:1! G4:.5! A4:.5 C5:1!', g=-20)
    furtivo(40, 47, MEN, .2); m.mel('cel', celesta, 40.2, 'A5:.5! F5:.5 D5:1 A5:.5! G5:.5 E5:1', g=-21); m.mel('sopro', fagote, 43.8, 'D3:.5! F3:.5 A3:.5 G#3:.5 A3:1!', g=-18)
    m.mel('cel', celesta, 48.2, 'D5:.5 F5:.5 A5:.5 D6:.7', g=-20)
    furtivo(53, 64, MEN, .3); m.mel('sopro', assobio, 53.4, 'A4:.5! D5:.5 F5:.5 E5:.5 D5:1! A#4:.5! D5:.5 C#5:1 E5:.5! D5:.5 C#5:.5 A4:1!', g=-20, rev=-9)
    m.mel('cordas', arco, 65, 'D3+A3:2.6 D#3+A3:2.4', g=-21, trem=.5); m.rufo(1000, 1054, g=-21, pas=3.)
    furtivo(84, 91, MAI, -.2); m.mel('sopro', fagote, 84.2, 'F3:.5! A3:.5 C4:1! A3:.5! C4:.5 D4:.5 C4:.5 A3:1!', g=-18); m.mel('cordas', arco, 87.4, 'F4+A4+C5:2.6', g=-22)
    base(92, 98, MAI, .75, True, -1.); m.mel('cel', celesta, 92.3, 'C6:.5! A5:.5 F5:.5 A5:.5 C6:1! D6:.5! C6:.5 A5:.5 G5:.5', g=-20)
    base(98, 100, MAI, .7, True, -1.2); m.mel('dedo', pizz, 101.6, 'C5:.5! D5:.5 E5:.5 F5:.5 G5:.5', g=-17)
    base(107, 112, ['F2 F4 A4 C5', 'C2 E4 G4 Bb4'], .8, True, -.6); m.mel('sopro', fagote, 107.3, 'C4:.5! A3:.5 F3:.5 A3:.5 C4:.5! D4:.5 C4:1!', g=-18)
    base(113, 119, MAI, .75, True, -1.); m.mel('cel', celesta, 113.2, 'F5:.5! A5:.5 C6:.5 A5:.5 D6:.5! C6:.5 A5:.5 C6:.5 F6:1!', g=-20)
    base(119, 131, MAI, .9, True, .1); m.mel('sopro', assobio, 119.4, 'F5:.5! A5:.5 C6:.5! A#5:.5 A5:.5! G5:.5 F5:1! D5:.5! F5:.5 A5:.5 G5:.5 F5:.5! E5:.5 C5:1! F5:.5! A5:.5 C6:1!', g=-19, rev=-10)
    m.mel('dedo', pizz, 133.6, 'C5:.4! F4:.8!', g=-13); m.mel('cel', celesta, 134, 'F6:1', g=-20)
    m.mudo = [(0, 26), (372, 384), (584, 590), (780, 794), (1054, 1160), (1246, 1254), (1588, 1604), (1688, 1696), (1955, 1968)]
    return m
