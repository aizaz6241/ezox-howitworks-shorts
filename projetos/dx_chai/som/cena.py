# som/cena.py : sound of the little night station. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((717, 9, .7), (870, 9, .5), (1012, 7, .6), (1348, 6, .5), (1530, 11, .6), (1866, 7, .4))
CAM = -16
def trem_s(d, sem=0, passo_=.62, f=(60, 420)):
    """coaches rolling by: rumble plus the double clack of the rail joints"""
    t = T(d); x = .55 * norm(pf(branco(d, sem), *f)) * (.8 + .2 * np.sin(2 * np.pi * 1.6 * t)); u = .05; i = 0
    while u < d - .3:
        for dt, a in ((0, 1.), (.115, .8)):
            c = norm(clique(.16, 160, 1500, .018, sem + i) + .6 * barra(.16, 260, .5, .05, .8, 4, i)) * a; k = n(u + dt); l = min(len(c), len(x) - k); l > 0 and x.__setitem__(slice(k, k + l), x[k:k + l] + c[:l] * .8)
        u += passo_; i += 1
    return norm(x)
def corneta_t(d=.9, f=277., k=1.): t = T(d); x = sum(a * np.sign(np.sin(2 * np.pi * f * r * t * (1 + .002 * np.sin(2 * np.pi * 5 * t)))) for r, a in ((1, .5), (1.19, .45), (1.5, .4))); return norm(pf(x, 200, 2300) * np.minimum(1, t / .06) * np.clip((d - t) / .16, 0, 1)) * k
def grilo(d, sem=0): t = T(d); return norm(np.sin(2 * np.pi * 4150 * t) * (np.sin(2 * np.pi * 27 * t) > .1) * (np.sin(2 * np.pi * (1.25 + .1 * sem) * t + sem) > .25))
def despeja(d): t = T(d); f = 520 + 520 * (t / d); return norm(pf(branco(d, 3), 500, 3200) * (.6 + .4 * np.sin(2 * np.pi * 17 * t)) + .5 * np.sin(2 * np.pi * np.cumsum(f + 60 * np.sin(2 * np.pi * 9 * t)) / SR) * .5) * np.minimum(1, t / .05) * np.clip((d - t) / .08, 0, 1)
def gole(): t = T(.42); return norm(pf(branco(.42, 5), 1500, 5200) * np.sin(np.pi * np.clip(t / .3, 0, 1)) ** 2 + .8 * np.roll(estalo(300, 150, .42) if False else np.sin(2 * np.pi * np.cumsum(330 - 260 * t) / SR) * np.exp(-((t - .33) / .03) ** 2), 0))
def vidro_q(): return norm(tinido(3100, .5, 2) + .8 * tinido(4300, .5, 5) + .7 * tinido(2300, .5, 9) + 1.4 * clique(.5, 2500, 14000, .02, 3) + .6 * np.pad(crepita(.42, 90, 4, .15, 3000, 12000), (0, n(.5) - n(.42))))
def efeitos(X):
    X.amb(trem_s(3.1, 1, .50), 0, 92, -22, .12); [X(passo(q, 190), q, -20, -.1 + .1 * (q % 3 - 1)) for q in range(4, 80, 7)]; X(norm(passa(1.0, .35, 200, 1300, .9, 4)), 74, -17, -.3); X.amb(trem_s(1.8, 2, .52), 88, 142, -29, .1); X.amb(grilo(1.6, 1), 92, 142, -36, .3)
    X.amb(grilo(4., 2), 133, 257, -38, .4); X.amb(despeja(1.0), 134, 165, -21, .1); X(tinido(2700, .4, 3), 167, -22); X(norm(pf(branco(.5, 6), 800, 3000)) * np.sin(np.pi * T(.5) / .5) ** 2, 180, -25); X(corneta_t(.75, 262), 198, -17, -.4); X.amb(trem_s(2.0, 3, .50), 204, 262, -25, .7); X(assobio_cai(.45, 700, 330, 2, 4), 226, -24)
    X.amb(trem_s(2.9, 5, .55), 252, 338, -23, .15); [X(passo(q, 190), q, -23, .3) for q in range(256, 332, 8)]; X(brilho_(('E6', 'G6', 'B6')), 306, -18, -.2)
    X.amb(gente_(4.9, 9, 4), 336, 482, -36, .4); X(norm(zunido(.4, 500, 1800, 4)), 326, -20); X(pop(480, 1200), 380, -17); [X(pop(620 + 60 * i, 1400), q, -22, .2 * (-1) ** i) for i, q in enumerate((448, 455, 462, 470))]; X.amb(risada(1.3, 3, 170, .16), 458, 494, -21, .05)
    X.amb(grilo(2.6, 4), 480, 554, -36, .3); X(gole(), 517, -15); X(tinido(3300, .5, 6), 500, -23, -.3); X(norm(crepita(.4, 60, 3, 9., 1800, 6000)), 536, -21); X(np.concatenate([norm(pf(branco(.09, 3), 300, 2000)) * np.hanning(n(.09)), np.zeros(n(.06)), norm(pf(branco(.09, 4), 300, 2000)) * np.hanning(n(.09))]), 547, -25, -.4)
    X.amb(vento(6.6, 7, (120, 420)), 548, 746, -27, .8); X(corneta_t(1.0, 247), 590, -20, -.5, -8); X.amb(trem_s(1.6, 7, .46), 596, 642, -25, 1.0); X.amb(trem_s(2.1, 8, .40), 640, 702, -16, .1); X(norm(passa(.8, .2, 150, 1100, .9, 6)), 634, -13); X.amb(viva(1.8, 5, 12), 642, 694, -29, .3); X(norm(passa(.8, .15, 700, 120, .9, 7)), 698, -18); X(assobio_cai(.42, 1500, 600, 3), 703, -21); X(vidro_q(), 717, -9); X(baque(.3, 90, 3), 717, -15)
    X.amb(trem_s(2.9, 9, .56), 744, 830, -26, .3); [X(passo(q, 190), q, -23, .3) for q in range(748, 782, 7)]; X(pop(300, 700), 752, -18); X(timpano(38, 1.4), 785, -13); [X(madeira(210, .3, i), q, -24, -.2) for i, q in enumerate((766, 783, 801, 818))]
    X.amb(vento(4., 9, (120, 420)), 822, 940, -28, .5); [X(passo(q, 200), q, -17, .4 - .05 * i) for i, q in enumerate(range(824, 848, 5))]; X(gemido(.5, 150, 1.5, 3, .7), 853, -15); X(pancada(170, .9, .8, 4), 870, -6); X(bigorna(.8, 520, 3), 871, -13); X(norm(rolar(.4, 5, (300, 1500))), 874, -21); X(baque(.4, 70, 5), 886, -13, .2); X(clique(.12, 900, 5000, .01, 4), 889, -15, .2); X(tinido(1100, .6, 4), 889, -21, .2)
    X(corneta_t(1.3, 311), 940, -13, 0, -10); X.amb(trem_s(2.7, 11, .30), 934, 1014, -19, .8); X.amb(freada(2.0, 4), 957, 1016, -13, .25); X.amb(crepita(1.8, 160, 6, 9., 3000, 12000), 958, 1012, -20, .2); X(baque(.7, 48, 7), 1013, -8); X.amb(vapor(1.1, 5, .05, .6), 1015, 1046, -16, .05)
    X.amb(gente_(4.0, 22, 7, .9), 1034, 1158, -29, .2); X.amb(rolar(4., 7, (45, 160)), 1034, 1160, -30, .2); [X(grasnido(.25, 150 + 20 * i, i), q, -23, .4 * (-1) ** i) for i, q in enumerate((1042, 1056, 1075, 1094, 1112))]
    X.amb(vento(3.5, 12, (110, 380)), 1156, 1262, -27, .4); X(tinido(1500, .4, 8), 1178, -21, .1); [X(norm(crepita(.16, 170, i, 9., 900, 4200)), q, -20, .1 * (-1) ** i) for i, q in enumerate(range(1198, 1262, 11))]
    X.amb(vento(4.2, 14, (100, 320)), 1256, 1382, -26, .4); [X(norm(crepita(.16, 170, i + 9, 9., 900, 4200)), q, -21, .2) for i, q in enumerate(range(1264, 1342, 12))]; X(pop(420, 1100), 1284, -16); X.amb(rolar(1.6, 6, (40, 140)), 1310, 1350, -20, 1.0); X(brilho_(('B5', 'E6', 'G6', 'B6', 'E7'), .06, 1.6), 1347, -11); X(timpano(40, 1.4), 1348, -14)
    [X(ronco(1.15, i), q, -18 - (i % 2) * 3, .4 * (-1) ** i) for i, q in enumerate((1380, 1402, 1424, 1446, 1466))]; [X(assobio_cai(.5, 900, 640, i, 5), q, -27, -.3) for i, q in enumerate((1398, 1441))]; X(np.sin(2 * np.pi * 190 * T(.12)) * np.hanning(n(.12)), 1432, -24)
    X.amb(trem_s(1.6, 15, .38), 1482, 1530, -19, .15); X(gemido(.8, 130, 1.6, 5, .85), 1504, -16); X(explode(1.1, 6), 1530, -10); X(bigorna(1.2, 430, 6), 1530, -9); X.amb(crepita(1.2, 120, 8, .5, 2500, 11000), 1531, 1566, -18, .02); X.amb(trem_s(2.8, 17, .40), 1534, 1618, -23, .1); X(corneta_t(.8, 262), 1582, -23, .3, -8)
    X.amb(trem_s(2.6, 19, .52), 1612, 1690, -23, .3); X(norm(passa(.7, .2, 200, 1200, .9, 9)), 1676, -19, -.3); X.amb(trem_s(2.0, 21, .55), 1688, 1750, -29, .1); X(brilho_(('G5', 'C6', 'E6', 'G6')), 1698, -13); X(pop(520, 1300), 1698, -16); X.amb(grilo(1.8, 3), 1700, 1750, -37, .3)
    X.amb(viva(2.4, 8, 18), 1746, 1822, -26, .1); X.amb(gente_(4., 14, 9), 1746, 1866, -34, .3); X(aplauso(1.4, 4, 80), 1750, -25); [X(tinido(2500 + 170 * i, .3, i), q, -22, .3 * (-1) ** i) for i, q in enumerate((1758, 1769, 1781, 1796, 1808))]
    X(corneta_t(.9, 262), 1864, -13, .3); X.amb(trem_s(2.1, 23, .36), 1868, 1928, -19, .5); X(espanto(.7, 4), 1868, -20); [X(passo(q, 200), q, -17, .1 + .06 * i) for i, q in enumerate(range(1885, 1915, 6))]; X(assobio_cai(.4, 1500, 600, 5), 1888, -23); X(vidro_q(), 1912, -17, .1); X(norm(passa(.8, .25, 150, 1100, .9, 11)), 1900, -15, .3)
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', banjo if i % 2 else pizz, i + .5, c[1:], .3, .8, g=-17 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', bloco, i + .5, None, None, .4, g=-25 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g); t('perc', ganza, i + .25, None, None, .4, g=-27 + g)
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2); t('perc', ganza, i + .5, None, None, .5, g=-27 + g)
    ME = ['D3 A4 D5 F5', 'Bb2 F4 Bb4 D5', 'G2 G4 Bb4 D5', 'A2 E4 A4 C#5'] if False else ['D3 A4 D5 F5', 'A#2 F4 A#4 D5', 'G2 G4 A#4 D5', 'A2 E4 A4 C#5']; MA = ['D3 F#4 A4 D5', 'B2 F#4 B4 D5', 'G2 G4 B4 D5', 'A2 E4 A4 C#5']
    base(2, 9, ME, .95, True, 0.); m.mel('dedo', banjo, 2.2, 'D5:.5! F5:.25 E5:.25 D5:.5 C#5:.5 D5:.5! A4:.5 D5:1! G5:.5! F5:.25 E5:.25 D5:.5 E5:1!', g=-17)
    m.mel('sopro', fagote, 9.4, 'A3:.5! D4:.5 F#4:.5 A4:.5 G4:.5! F#4:.5 E4:.5 D4:.5', g=-17); furtivo(9, 13, MA, 0.); m.mel('sopro', fagote, 14.8, 'F4:.75! E4:.75 D4:1.2!', g=-17)
    base(17, 22, ME, .9, True, -.4); m.mel('sopro', assobio, 17.3, 'A5:.5! D6:.5 C#6:.5 A5:.5 A#5:.5! A5:.5 G5:.5 F5:.5 E5:.8!', g=-21, rev=-9)
    furtivo(22, 31, MA, .3); m.mel('sopro', fagote, 22.4, 'D4:.5! F#4:.5 A4:.5 F#4:.5 B3:.5! D4:.5 F#4:1! G4:.5! B4:.5 A4:.5 G4:.5 F#4:.5! E4:.5 C#4:1!', g=-17); m.mel('cel', celesta, 25.4, 'A5:.5 D6:.5 F#6:.5 A6:1!', g=-20); m.mel('sopro', assobio, 30, 'A5:.25! B5:.25 D6:.75!', g=-19, rev=-9)
    m.mel('cordas', arco, 32.2, 'D4+F#4:2 C#4+E4:1.6', g=-23); m.mel('dedo', pizz, 32.4, 'D5:.5! A4:.5 F#4:.5 D4:.5 A3:.7!', g=-17)
    m.mel('cordas', arco, 37, 'D3+A3:2 D3+A#3:2 D3+A3:1.6', g=-20); m.mel('cel', celesta, 37.5, 'A5:1 F5:1 E5:1 D5:1.5!', g=-22); base(42, 46, ME, .7, True, -1.5); m.mel('sopro', assobio, 42.6, 'D5:.5! F5:.5 A5:1! G5:.5 F5:.5', g=-22, rev=-9)
    m.mel('cordas', arco, 49.8, 'D3+G#3:2.6 D3+G#3+D4:2.4', g=-17, trem=.5); m.mel('sopro', fagote, 50.2, 'D3:1.5! C#3:1.5! D3:1!', g=-18)
    base(55, 58, ME, 1.1, True, .6); m.rufo(832, 868, g=-19, pas=3.); m.mel('sopro', metal_, 58.6, 'D4:.5! A4:.5 D5:1.2!', g=-17); m.mel('cordas', arco, 59, 'D3+A3+F4:2.6', g=-20)
    m.rufo(936, 1006, g=-19, pas=3.); m.mel('cordas', arco, 62.4, 'D4+F4:1.4 D#4+F#4:1.4 E4+G4:1.8', g=-17, trem=.6); [t('perc', bumbo, b, None, None, .9, g=-13) for b in (62.5, 63, 63.5, 64, 64.5, 65, 65.5, 66, 66.5)]
    m.mel('sopro', fagote, 69.4, 'D4:.5! D4:.5 C#4:.5! C#4:.5 C4:.5! C4:.5 B3:1.!', g=-18); furtivo(69, 75, ['D3 F4 A4', 'C#3 E4 A4', 'C3 D#4 A4'], .2)
    m.mel('cordas', arco, 77.4, 'D3+A3:2.4 D3+A#3:2.2 D3+A3+D4:2', g=-19); m.mel('cel', celesta, 78, 'D5:1 A5:1 G#5:1.5 E5:1', g=-21)
    m.mel('cordas', arco, 84.2, 'C#3+G3:2.4 C#3+G3+E4:2.6', g=-19, trem=.4); m.mel('cordas', arco, 89.9, 'D3+A3+F#4+A4:2.2', g=-17); m.mel('sopro', assobio, 90, 'D5:.5! F#5:.5 A5:1.1!', g=-19, rev=-8)
    m.mel('cel', celesta, 92.2, 'F#5:1! D5:.5 A5:1! F#5:.5 G5:1! E5:.5 A5:1! F#5:1', g=-19); m.mel('cordas', arco, 92.2, 'D4+F#4:3 E4+G4:3', g=-25)
    base(99, 102, ME, 1., True, .2); m.mel('sopro', metal_, 103.2, 'A4:.5! G4:.5 F4:.5 E4:.5 D4:1.2!', g=-19); furtivo(103, 107, ME, 0.)
    base(108, 116, MA, .95, True, -.2); m.mel('dedo', banjo, 108.2, 'D5:.5! F#5:.25 E5:.25 D5:.5 A4:.5 B4:.5! D5:.5 F#5:.5 D5:.5 G5:.5! F#5:.25 E5:.25 D5:.5 B4:.5', g=-17); m.mel('sopro', assobio, 113, 'A5:.5! D6:.5 F#6:1.2!', g=-18, rev=-9)
    m.mel('cordas', arco, 116.6, 'D4+F#4+A4:2 G4+B4:2 A4+C#5:1.2', g=-20); base(117, 122, MA, .8, True, -.8); m.mel('sopro', assobio, 117, 'F#5:.5! A5:.5 D6:1! B5:.5! A5:.5 G5:.5 A5:.5', g=-20, rev=-9); m.mel('cel', celesta, 122.2, 'D6:.5 E6:.5 F#6:.9!', g=-19)
    base(125, 128, ME, 1.1, True, .8); m.mel('dedo', banjo, 125, 'D5:.5! F5:.25 E5:.25 D5:.5 C#5:.5 D5:.5! A4:.25 C#5:.25 D5:.6!', g=-14); m.mel('sopro', metal_, 127.4, 'A4:.25! D5:.6!', g=-15)
    m.mudo = [(0, 26), (196, 214), (700, 740), (1006, 1034), (1246, 1262), (1500, 1532), (1864, 1872)]
    return m
