# som/cena.py : sound of the snow hotel. The bird sings in every scene, so that everybody hears when it stops. Effects sit in the breaths and away from the pitch of the voice
from sons import *
PANCADAS = ((880, 10, .6), (962, 7, .4), (984, 7, .4), (1004, 8, .5), (1125, 9, .6), (1592, 10, .6))
CAM = -16
AMB = -4.5
def canto(d=1.0, sem=0, v=1.):
    """small bird: quick whistled phrases, 3 to 6 kHz"""
    r = np.random.default_rng(sem); x = np.zeros(n(d)); u = 0.
    while u < d - .16:
        k = r.integers(2, 6); f0 = r.uniform(3300, 4700); up = r.choice((-1, 1))
        for i in range(k):
            l = r.uniform(.045, .085); t = T(l); f = f0 * (1 + up * .10 * i) * (1 + .22 * np.sin(np.pi * t / l) * r.choice((-1, 1))); c = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.hanning(len(t)); a = n(u); m = min(len(c), len(x) - a)
            if m > 0: x[a:a + m] += c[:m] * r.uniform(.6, 1.)
            u += l + r.uniform(.012, .035)
        u += r.uniform(.07, .20)
    return norm(x) * v
def neve_p(sem=0): d = .20; t = T(d); return norm(crepita(d, 170, sem, 9., 900, 4200)) * np.minimum(1, t / .01) * np.clip((d - t) / .06, 0, 1)
def vidro_g(sem=0): return norm(tinido(3100 + 90 * sem, .8, 2 + sem) + .8 * tinido(4300, .8, 5 + sem) + .7 * tinido(2300, .8, 9 + sem) + 1.8 * clique(.8, 2500, 14000, .03, 3 + sem) + .9 * crepita(.8, 110, 4 + sem, .3, 3000, 12000) + .5 * np.pad(baque(.4, 80, sem), (0, n(.8) - n(.4))))
def prego(sem=0): return norm(bigorna(.5, 780, sem) * .7 + madeira(240, .5, sem) + .4 * clique(.5, 1500, 8000, .006, sem))
def fogo_s(d, sem=0): return norm(crepita(d, 26, sem, 9., 700, 5000) + .10 * pf(branco(d, sem), 90, 240))
def rangido(d=.6, f=210, sem=0): return gemido(d, f, 1.5, sem, .7)
def sopro(d, sem=0, f=(90, 250)): t = T(d); return norm(pf(branco(d, sem), *f) * (.7 + .3 * np.sin(2 * np.pi * .7 * t + sem)) + .16 * pf(branco(d, sem + 1), 2600, 5200) * (.5 + .5 * np.sin(2 * np.pi * .9 * t + 1)))
def asas(d=.7): t = T(d); return norm(pf(branco(d, 3), 500, 3000) * (np.sin(2 * np.pi * 13 * t) > .2))
def efeitos(X):
    X.amb(sopro(4.6, 1), 0, 134, -20, .4); X(rangido(.55, 240, 1), 2, -24, .3); X(norm(passa(1.0, .3, 200, 1100, .9, 3)), 12, -20, .3); X(madeira(180, .3, 2), 27, -21, .5); [X(passo(q, 190), q, -25, .1) for q in (66, 74, 82, 90)]; X(rangido(.5, 260, 3), 96, -24, -.1); X(canto(.9, 3), 104, -28, -.2); X(norm(passa(.9, .25, 200, 1100, .9, 5)), 126, -18, -.1)
    X.amb(sopro(3.2, 5), 130, 222, -22, .3); X.amb(fogo_s(3.2, 2), 126, 224, -25, .1); [X(pop(520 + 70 * i, 1500), q, -23, .1 - .12 * i) for i, q in enumerate((128, 143, 158, 173, 188))]; [X(estalo(700, 1900, .06), q, -27, -.3) for q in range(130, 214, 9)]
    X.amb(sopro(3.8, 7), 219, 330, -24, .3); X.amb(gente_(1.2, 5, 4, .5), 219, 250, -30, .1); X(pop(480, 1200), 236, -19, -.3); X(canto(1.5, 8), 268, -23, .15); X(canto(.7, 9), 324, -22, .15)
    X(norm(passa(.8, .2, 150, 900, .9, 6)), 324, -20, .5); [X(passo(q, 160), q, -20, .4) for q in (326, 332, 338)]; X.amb(sopro(4.0, 9), 328, 446, -23, .3); X(espanto(.6, 3), 438, -25, .1); X(norm(vapor(.5, 4)), 400, -25, .2)
    [X(prego(i), b, -13, .2) for i, b in enumerate((462, 474, 486, 498))]; X(pancada(150, .6, .6, 3), 511, -16, .4); X.amb(sopro(2.0, 11), 510, 570, -18, .1); [X(passo(q, 170), q, -21, .3) for q in (508, 514, 522, 528, 535)]; X(norm(zunido(.4, 400, 1500, 3)), 521, -21, .3); X(baque(.4, 70, 4), 563, -14, .5)
    X.amb(sopro(4.8, 13), 564, 706, -19, .4); [X(neve_p(q), q, -20, .1 * (-1) ** i) for i, q in enumerate(range(572, 700, 11))]; X(canto(1.0, 12), 620, -29, -.3); X(canto(1.6, 13), 646, -27, -.2); X(canto(.5, 14), 694, -26, -.1)
    X.amb(fogo_s(4.2, 6), 698, 822, -27, .4); X(ronco(1.1, 2), 716, -27, -.3); X(ronco(1.1, 4), 764, -27, -.3); X(canto(1.1, 16), 742, -29, 0); X(canto(.5, 17), 813, -23, 0); [X(tinido(1900 + 120 * i, .3, i), q, -33) for i, q in enumerate((700, 730, 760))]
    X.amb(sopro(3.2, 15), 820, 915, -27, .4); X(canto(.35, 18), 822, -26); X(canto(.22, 19), 845, -32); X(norm(assobio_cai(.3, 2600, 1500, 3, 9)), 866, -28); X(baque(.3, 110, 5), 880, -16); X(tinido(2100, .7, 3), 881, -20); [X(neve_p(q + 40), q, -22, -.1) for q in (898, 903, 908, 913)]
    X.amb(sopro(3.6, 17), 916, 1024, -21, .2); [X(neve_p(q), q, -20, .3 - .005 * (q - 916)) for q in (917, 942, 950, 958, 969, 974, 980, 989, 994, 999)]; X(norm(crepita(.35, 160, 8, 9., 800, 3600)), 932, -16, .4); X(norm(zunido(.3, 500, 2200, 4)), 954, -21); [X(vidro_g(i), b, -9 - (i == 1) * 2, (.4, 0, -.4)[i]) for i, b in enumerate((962, 984, 1004))]; X(crepita(.4, 60, 9, .2, 3000, 11000), 1010, -26, -.3)
    X.amb(sopro(4.4, 19), 1018, 1150, -20, .1); X(madeira(170, .3, 4), 1016, -24); [X(passo(q, 150), q, -18, .05) for q in (1078, 1093, 1108)]; X(assobio_cai(.42, 900, 340, 4, 5), 1112, -22); X(pancada(110, .9, .6, 5), 1125, -8, .1); X(baque(.6, 46, 6), 1126, -10, .1); [X(tinido(2600 + 230 * i, .3, i), q, -25, .3 * (-1) ** i) for i, q in enumerate((1132, 1138, 1144, 1150))]
    X.amb(sopro(3.2, 21), 1147, 1236, -22, .2); X.amb(fogo_s(3.0, 9), 1147, 1236, -29, .2); [X(boing(.5, 150 + 25 * i, 9), q, -24, (-.4, .4, -.2, .3)[i]) for i, q in enumerate((1148, 1171, 1205, 1230))]; [X(baque(.3, 80, i), q, -20, (-.4, .4)[i % 2]) for i, q in enumerate((1165, 1181, 1199, 1222))]
    X.amb(sopro(3.4, 23), 1233, 1330, -21, .2); [X(neve_p(q), q, -24, .1) for q in range(1232, 1328, 12)]; [X(norm(pf(branco(.5, i), 900, 3400)) * np.hanning(n(.5)), q, -30, .2) for i, q in enumerate((1236, 1262, 1290, 1318))]; [X(rangido(.4, 170, i), q, -27, .1) for i, q in enumerate((1250, 1284))]
    X.amb(fogo_s(5.4, 12), 1327, 1492, -25, .3); X.amb(norm(pf(branco(4.4, 6), 60, 190)), 1330, 1450, -27, .6); X(norm(vapor(1.0, 6, .2, .5)), 1326, -23); X(norm(passa(1.0, .4, 1200, 260, .9, 8)), 1432, -24); [X(np.concatenate([norm(pf(branco(.09, k), 300, 2000)) * np.hanning(n(.09)), np.zeros(n(.05)), norm(pf(branco(.09, k + 1), 300, 2000)) * np.hanning(n(.09))]), q, -26, -.3) for k, q in ((3, 1466), (5, 1480))]
    X.amb(fogo_s(4.2, 14), 1490, 1618, -28, .3); X(ronco(1.1, 6), 1492, -26, -.3); X(ronco(1.1, 7), 1542, -28, -.3); X(canto(.3, 20), 1488, -26); X(canto(.2, 21), 1523, -33); X(assobio_cai(.3, 2600, 1500, 5, 9), 1582, -29); X(baque(.3, 110, 8), 1595, -16); X(tinido(2100, .7, 6), 1596, -21)
    X.amb(sopro(3.8, 25), 1616, 1728, -26, .4); X(brilho_(('E6', 'A6', 'C#7')), 1646, -21); X(asas(.8), 1668, -19, .1); X(canto(.35, 24), 1660, -24, .2); X(canto(1.7, 26), 1692, -21, -.1); X(espanto(.5, 6), 1694, -28)
    X.amb(fogo_s(3.4, 16), 1724, 1812, -25, .3); X.amb(gente_(2.4, 8, 9, .6), 1724, 1800, -33, .4); X(risada(.8, 5, 170, .15), 1782, -29, .1); X(norm(zunido(.4, 1500, 500, 6)), 1788, -24); [X(assobio_cai(.45, 2300, 1800, i, 5), q, -28, -.2) for i, q in enumerate((1806, 1832, 1858))]
    X.amb(sopro(3.2, 27), 1862, 1958, -22, .4); [X(passo(q, 190), q, -25, -.3 + .05 * i) for i, q in enumerate((1866, 1875, 1884, 1893, 1902))]; X(pop(420, 1000), 1880, -22, -.3); X(rangido(.45, 240, 1), 1912, -26, .3)
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', pizz, i + .5, c[1:], .3, .8, g=-16 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g); t('perc', ganza, i + .25, None, None, .4, g=-28 + g)
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2); t('perc', ganza, i + .5, None, None, .5, g=-27 + g)
    ME = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MA = ['A2 E4 A4 C#5', 'F#2 F#4 A4 C#5', 'D2 F#4 A4 D5', 'E2 E4 G#4 B4']
    furtivo(2, 9, ME, .8); m.mel('sopro', fagote, 2.2, 'A3:.5! C4:.5 E4:.5 C4:.5 A3:.5! C4:.25 B3:.25 A3:1 D4:.5! F4:.5 E4:.5 D4:.5', g=-16); m.mel('cel', celesta, 5.2, 'E6:.5 C6:.5 A5:1 F6:.5 D6:.5', g=-22)
    base(9, 15, ME, .9, True, -.3); m.mel('dedo', banjo, 9, 'A4:.25! B4:.25 C5:.5 E5:.5! D5:.25 C5:.25 B4:.5! A4:.5 F4:.5 A4:.5 D5:.5! C5:.25 B4:.25 A4:.5', g=-17)
    furtivo(15, 22, ME, .3); m.mel('sopro', fagote, 15.2, 'E4:.5! D4:.5 C4:.5 B3:.5 A3:1!', g=-18); m.mel('cel', celesta, 18.2, 'C6:.5 E6:.5 A6:1 G#6:.5 E6:.5 A6:1', g=-20)
    m.mel('sopro', fagote, 22, 'A3:.5! A3:.5 G#3:.5! G#3:.5 G3:.5! G3:.5 F#3:.5! F3:.5 E3:1.!', g=-16); furtivo(22, 27, ME, 0.); m.mel('sopro', metal_, 29, 'E4:.25! E4:.25 A4:.6!', g=-17)
    base(30, 37, ME, 1.05, True, .4); m.mel('sopro', metal_, 33.8, 'A4:.5! C5:.5 B4:.5 G#4:.5 A4:1.!', g=-18)
    m.mel('cordas', arco, 37.8, 'A3+C4:2 F3+C4:2 D3+A3:2 E3+B3:2.4', g=-19); m.mel('cel', celesta, 38.4, 'E5:1! C5:.5 B4:.5 A4:1.5 C5:.5 D5:1! F5:.5 E5:.5 D5:1', g=-20)
    m.mel('cordas', arco, 46.8, 'A3+C#4+E4:2 F#3+C#4:2 D3+A3+F#4:2 E3+B3:1.6', g=-22); m.mel('cel', celesta, 46.8, 'C#6:1! A5:.5 E5:.5 F#5:1 A5:1 D6:1! C#6:.5 A5:.5 B5:1.', g=-18)
    m.mel('cordas', arco, 55, 'A3+E4:2', g=-24)
    base(62, 68, ME, 1.15, True, 1.); m.rufo(926, 960, g=-19, pas=3.); m.mel('cordas', arco, 61.5, 'A3+C4:1.4 C4+D#4:1.4 D4+F4:1.4 E4+G#4:1.8', g=-17, trem=.5); m.mel('sopro', metal_, 64.4, 'A4:.5! C5:.5 E5:1.! D#5:.5 E5:1.!', g=-18)
    [t('perc', bumbo, b, None, None, .9, g=-14) for b in (68.2, 69, 70, 71, 72, 73, 74)]; m.mel('sopro', fagote, 71, 'A3:.5! C4:.5 D#4:.5 D4:.5 C#4:.5! C4:.5 B3:.5 A#3:.5 A3:.5!', g=-17)
    m.mel('sopro', fagote, 77, 'A3:.5! D#4:.5 A3:.5 D4:.5 G#3:.5! D4:.5 G#3:.5 C#4:.5 G3:.8!', g=-18); m.mel('cel', celesta, 77.2, 'D#6:.5 D6:.5 C#6:.5 C6:.5 B5:.5 A#5:.5 A5:1', g=-22)
    base(82, 88, ME, 1., True, .3); m.mel('sopro', metal_, 82.6, 'A4:1! C5:.5 D5:.5 E5:1.! D5:.5 C5:.5 D5:1.!', g=-17)
    m.mel('cordas', arco, 89, 'A2+E3:2.4 A2+D#3:2.4 G#2+D3:2.6 A2+E3:2.4', g=-18, trem=.3); m.mel('cel', celesta, 90, 'A5:1 G#5:1 D#5:1.5 E5:1.5 A5:1 C6:1', g=-22)
    m.mel('cordas', arco, 99.6, 'A3+C4:2.4 F3+C4:2.4', g=-22); m.mel('cel', celesta, 100, 'E6:.5 C6:.5 A5:1 F5:.5 A5:.5 E5:1.5', g=-21)
    m.mel('cordas', arco, 108, 'D3+A3:2 E3+B3:1.8 A3+C#4+E4:2.6', g=-19); m.mel('cel', celesta, 109.6, 'C#6:.5! E6:.5 A6:1!', g=-17); base(112, 116, MA, .9, True, -.2); m.mel('sopro', assobio, 112, 'E5:.5! A5:.5 C#6:1! B5:.5 A5:.5', g=-20, rev=-9)
    base(116, 124, MA, .8, True, -.8); m.mel('sopro', assobio, 116, 'F#5:.5! A5:.5 C#6:1! D6:.5 C#6:.5 A5:1 B5:.5! A5:.5 G#5:.5 A5:1', g=-21, rev=-9); m.mel('cel', celesta, 121, 'C#6:.5 E6:.5 A6:.5 E6:.5 C#6:1!', g=-20)
    furtivo(125, 131, ME, .8); m.mel('sopro', fagote, 125.2, 'A3:.5! C4:.5 E4:.5 C4:.5 A3:.5! C4:.25 B3:.25 A3:1', g=-16)
    m.mudo = [(0, 26), (400, 432), (856, 924), (1583, 1614), (1722, 1728)]
    return m
