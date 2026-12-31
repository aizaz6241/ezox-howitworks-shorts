# som/cena.py : sound of the wedding train. Knitting clicks all through the first half; wind and wheels stay under 260 Hz, loud effects sit in the breaths
from sons import *
PANCADAS = ((829, 8, .6), (1056, 8, .5), (1080, 9, .7), (1238, 10, .7), (1707, 7, .4), (1914, 6, .3))
CAM = -16
AMB = -4.5
def trem_s(d, sem=0, passo_=.62, f=(50, 240)):
    """coaches rolling by: low rumble plus the double clack of the rail joints"""
    t = T(d); x = .55 * norm(pf(branco(d, sem), *f)) * (.8 + .2 * np.sin(2 * np.pi * 1.6 * t)); u = .05; i = 0
    while u < d - .3:
        for dt, a in ((0, 1.), (.115, .8)):
            c = norm(clique(.16, 160, 900, .018, sem + i) + .6 * barra(.16, 240, .5, .05, .8, 4, i)) * a; k = n(u + dt); l = min(len(c), len(x) - k); l > 0 and x.__setitem__(slice(k, k + l), x[k:k + l] + c[:l] * .6)
        u += passo_; i += 1
    return norm(x)
def corneta_t(d=.9, f=277., k=1.): t = T(d); x = sum(a * np.sign(np.sin(2 * np.pi * f * r * t * (1 + .002 * np.sin(2 * np.pi * 5 * t)))) for r, a in ((1, .5), (1.19, .45), (1.5, .4))); return norm(pf(x, 200, 2300) * np.minimum(1, t / .06) * np.clip((d - t) / .16, 0, 1)) * k
def agulha(sem=0): return norm(madeira(1500 + 90 * (sem % 4), .06, sem) + .4 * clique(.06, 3000, 9000, .005, sem))
def dhol_g(v=1.): t = T(.38); return norm(np.sin(2 * np.pi * np.cumsum(72 + 60 * np.exp(-t / .03)) / SR) * np.exp(-t / .11) + .15 * pf(branco(.38, 3), 100, 600) * np.exp(-t / .02)) * v
def dhol_a(sem=0): t = T(.16); return norm(np.sin(2 * np.pi * 330 * t) * np.exp(-t / .03) + .6 * pf(branco(.16, sem), 900, 4200) * np.exp(-t / .018))
def anel_s(d=.9, f=1240): return norm(tinido(f, d, 3) + .7 * tinido(f * 1.52, d, 5) + .4 * tinido(f * 2.3, d, 8))
def gira_s(d): t = T(d); return norm(pf(branco(d, 4), 500, 1800) * (.5 + .5 * np.sin(2 * np.pi * 6.5 * t)) ** 2) * np.hanning(n(d)) ** .4
def grilo(d, sem=0): t = T(d); return norm(np.sin(2 * np.pi * 4150 * t) * (np.sin(2 * np.pi * 27 * t) > .1) * (np.sin(2 * np.pi * (1.25 + .1 * sem) * t + sem) > .25))
def baraat(X, q0, q1, g=-20, p=7.5):
    """dhol pattern: dha . na dha . na dha na"""
    q = q0; i = 0
    while q < q1:
        k = i % 8
        if k in (0, 3, 6): X(dhol_g(), int(round(q)), g, -.1)
        if k in (2, 4, 5, 7): X(dhol_a(i), int(round(q)), g - 6 + (k == 4) * 2, .1)
        q += p; i += 1
def efeitos(X):
    X.amb(gente_(4.4, 9, 7), 0, 132, -30, .5); [X(agulha(i), q, -27, -.1) for i, q in enumerate(range(3, 128, 7))]; [X(grasnido(.22, 150 + 22 * i, i), q, -27, .5) for i, q in enumerate((10, 42, 70))]; X(pop(480, 1200), 77, -21, -.2); X.amb(motor(4.2, 13, 4) * .7, 0, 130, -30, .2); X(baque(.4, 70, 2), 124, -18)
    X.amb(vento(4., 3, (90, 240)), 129, 246, -28, .4); X.amb(grilo(3.8, 2), 134, 246, -40, .3); X(pop(420, 1000), 179, -21, .1); X(norm(crepita(.3, 90, 4, .2, 900, 5000)), 239, -19); X(assobio_cai(.4, 900, 420, 3, 4), 236, -25, .1)
    X.amb(vento(3.8, 5, (90, 240)), 245, 352, -28, .3); [X(passo(q, 170), q, -24) for q in (250, 262, 276)]; X(grasnido(.25, 330, 5), 347, -23, .6)
    X.amb(motor(5., 13, 6) * .7, 351, 500, -31, .2); [X(agulha(i), q, -24, .1) for i, q in enumerate(range(392, 498, 6))]; X(norm(passa(.5, .1, 200, 900, .9, 4)), 346, -20, -.2); X(norm(vapor(.6, 4, .05, .3)), 389, -22, -.3)
    [X(agulha(i), q, -26, .1) for i, q in enumerate(range(500, 556, 6))]; [X(passo(q, 180), q, -23, -.3) for q in (490, 496, 503)]; X(baque(.3, 90, 4), 512, -20, -.3); X(brilho_(('E6', 'A6', 'C#7')), 606, -19, .1); X.amb(vento(4., 7, (90, 240)), 497, 613, -30, .3)
    X(anel_s(.5, 2700), 634, -28); X(norm(pf(branco(.25, 5), 300, 1600)) * np.hanning(n(.25)), 656, -22); X(anel_s(.4, 3100), 662, -25); X(pop(480, 1200), 701, -21, -.2); X(pop(300, 520), 735, -17)
    X.amb(motor(3.6, 15, 8) * .8, 743, 848, -28, .3); X(rolar(.5, 6, (300, 1200)), 738, -24, -.4); [X(gemido(.25, 210 + 30 * i, 1.4, i, .8), q, -26, -.3) for i, q in enumerate((765, 775, 784))]; X(pop(260, 620), 792, -18, -.2); X(gemido(.4, 160, 1.5, 3, .7), 817, -22); X(pancada(130, .8, .8, 4), 828, -10); X(corneta_t(.7, 262), 840, -17, .1, -8)
    X.amb(trem_s(4.2, 3, .58), 838, 968, -24, .2); baraat(X, 842, 962, -20); X.amb(viva(3.6, 6, 14), 846, 962, -29, .3); X(viva(.8, 3), 957, -20)
    X.amb(trem_s(3.2, 5, .46), 962, 1056, -22, .3); [X(passo(q, 200), q, -20, -.3 + .01 * (q - 960)) for q in range(962, 1002, 5)]; X(baque(.4, 100, 3), 1008, -15, -.1); X(rolar(.4, 3, (300, 1200)), 1028, -23); X.amb(freada(1.1, 4), 1053, 1082, -18, .2); X.amb(crepita(1., 160, 6, 9., 3000, 12000), 1053, 1080, -22, .1); X(baque(.7, 48, 7), 1079, -8); X(vapor(.8, 5, .05, .4), 1081, -19)
    X.amb(motor(2.6, 13, 9) * .7, 1084, 1152, -31, .1); X(norm(zunido(.6, 300, 900, 4)), 1114, -22, .3); X.amb(rolar(3.6, 7, (35, 120)), 1112, 1240, -20, .9); X(timpano(38, 1.4), 1120, -17)
    X(corneta_t(1.0, 311), 1204, -11, .1, -9); X(explode(1.2, 6), 1238, -13); X.amb(trem_s(3.2, 9, .26, (40, 240)), 1232, 1328, -15, .2); X(norm(passa(1.0, .3, 120, 420, .9, 5)), 1252, -15, -.3); X(assobio_cai(.6, 1300, 500, 5), 1264, -26, .2); X(norm(passa(.8, .2, 150, 600, .9, 6)), 1310, -16, -.4)
    X.amb(trem_s(3.4, 11, .40), 1323, 1428, -23, .3); X.amb(vento(3.4, 9, (90, 240)), 1323, 1424, -27, .3); X(anel_s(1.0), 1412, -13, .2); X(brilho_(('B5', 'E6', 'G#6')), 1414, -19)
    X.amb(vento(6., 11, (80, 220)), 1423, 1604, -30, .4); X(norm(zunido(.7, 500, 1700, 3)), 1434, -27); X(pop(420, 1100), 1471, -20); X(anel_s(.8), 1498, -18); X(norm(passa(.8, .3, 300, 1200, .9, 8)), 1526, -26, -.2); X(anel_s(.6, 1400), 1541, -25, -.4); X.amb(trem_s(1.9, 13, .40), 1548, 1604, -26, .2); X(corneta_t(.5, 330), 1595, -18, -.3)
    X.amb(trem_s(4.4, 15, .85), 1602, 1740, -27, .4); X(norm(passa(.6, .2, 300, 1400, .9, 9)), 1642, -23, .3); X(gira_s(2.0), 1648, -26, .1); X(anel_s(1.1), 1708, -18, .1); X(viva(1.0, 4), 1729, -18, -.2); X(anel_s(.7, 1300), 1730, -18, .1)
    baraat(X, 1740, 1866, -21); X.amb(viva(4.0, 8, 18), 1740, 1866, -29, .3); X.amb(grilo(8., 3), 1737, 1980, -42, .4); X(aplauso(1.2, 4, 70), 1866, -23); X(viva(.7, 5), 1866, -21)
    [X(agulha(i), q, -21, 0) for i, q in enumerate(range(1880, 1980, 6))]; X(np.concatenate([pop(300, 600), pop(280, 540)]), 1914, -18, -.3); X(anel_s(.5, 2900), 1932, -27, .4); X(espanto(.6, 4), 1968, -21, .1); X(pop(300, 520), 1969, -19)
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', banjo if i % 2 else pizz, i + .5, c[1:], .3, .8, g=-17 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', bloco, i + .5, None, None, .4, g=-25 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g); t('perc', ganza, i + .25, None, None, .4, g=-27 + g)
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2); t('perc', ganza, i + .5, None, None, .5, g=-27 + g)
    ME = ['E3 B4 E5 G5', 'C3 G4 C5 E5', 'A2 E4 A4 C5', 'B2 F#4 B4 D#5']; MA = ['E3 G#4 B4 E5', 'C#3 G#4 C#5 E5', 'A2 E4 A4 C#5', 'B2 F#4 B4 D#5']
    base(2, 8, ME, .95, True, 0.); m.mel('dedo', banjo, 2.2, 'E5:.5! F5:.25 G#5:.25 F5:.5 E5:.5 D#5:.5! E5:.5 B4:1! C5:.5! D#5:.25 E5:.25 D#5:.5 B4:.8!', g=-17)
    m.mel('cordas', arco, 8.7, 'E3+B3:2.4 C3+G3:2.4 A2+E3:2', g=-20); m.mel('sopro', fagote, 9., 'G4:1! F#4:.5 E4:.5 C4:1.5! B3:.5 A3:1! C4:.5 B3:.8!', g=-18); m.mel('cel', celesta, 11, 'E6:1 B5:1 G5:1', g=-23)
    base(16, 23, ME, 1., True, -.2); m.mel('sopro', fagote, 16.3, 'E4:.5! E4:.5 G4:.5 F#4:.5 E4:1! C4:.5! C4:.5 E4:.5 D#4:.5 B3:1!', g=-18)
    furtivo(26, 33, MA, 0.); m.mel('sopro', assobio, 26.4, 'B5:.5! E6:.5 D#6:.5 B5:.5 G#5:1! A5:.5 B5:.5 C#6:.5! B5:.5 A5:.5 G#5:.8!', g=-21, rev=-9)
    m.mel('cordas', arco, 33.4, 'E4+G#4:2 C#4+G#4:2 A3+E4:2 B3+F#4:1.6', g=-23); m.mel('cel', celesta, 34, 'B5:.5 E6:.5 G#6:1! C#6:.5 E6:.5 G#6:1! A5:.5 C#6:.5 E6:1.!', g=-20)
    furtivo(41, 48, MA, .2); m.mel('sopro', fagote, 41.2, 'E4:.5! G#4:.5 B4:.5 G#4:.5 C#4:.5! E4:.5 G#4:1! A4:.5! G#4:.5 F#4:.5 E4:.5 D#4:.8!', g=-17)
    base(50, 55, ME, 1.1, True, .3); m.mel('sopro', metal_, 50.2, 'E4:.5! G4:.5 B4:.5 A4:.5 G4:.5! F#4:.5 E4:.5 F#4:.5 G4:.5!', g=-18); m.rufo(790, 826, g=-20, pas=3.)
    base(56, 64, MA, 1., True, .2); m.mel('sopro', metal_, 56.2, 'E5:.5! F5:.25 G#5:.25 F5:.5! E5:.5 G#5:.5! A5:.25 B5:.25 A5:.5 G#5:.5 F5:.5! G#5:.25 F5:.25 E5:.5! D#5:.5 E5:1.!', g=-18)
    m.mel('cordas', arco, 64.4, 'E3+G3:1.4 F3+G#3:1.4 F#3+A3:1.4 G3+A#3:1.6', g=-17, trem=.6); [t('perc', bumbo, b, None, None, .9, g=-13) for b in np.arange(64.5, 70, .5)]; m.rufo(1010, 1050, g=-20, pas=3.)
    m.mel('cordas', arco, 75.2, 'E3+A#3:2.6 E3+A#3+E4:2.6', g=-18, trem=.5); m.mel('cel', celesta, 75.6, 'B5:1 A#5:1 E5:1.5', g=-22)
    base(82, 87, ME, 1.15, True, 1.); m.mel('sopro', metal_, 82.6, 'E5:1! D#5:.5 E5:.5 G5:1.! F#5:.5 E5:.8!', g=-17)
    m.mel('cordas', arco, 88.4, 'C3+G3+E4:2.4 B2+F#3+D#4:2.4 E3+B3+G#4:2', g=-19); m.mel('cel', celesta, 91.4, 'G#5:.5! B5:.5 E6:.5 G#6:1.!', g=-18)
    m.mel('cordas', arco, 95.2, 'E4+G#4:3 C#4+G#4:3 A3+E4:3 B3+F#4:2.4', g=-24); m.mel('cel', celesta, 95.4, 'G#5:1! B5:.5 E6:1.5 G#5:1! C#6:.5 E6:1.5 A5:1! C#6:.5 E6:1.5 D#6:1', g=-20)
    m.mel('cordas', arco, 107., 'E4+B4:2 E4+C#5:2 F#4+D#5:2', g=-22, trem=.3); m.rufo(1662, 1706, g=-22, pas=3.); base(114, 116, MA, 1., True, 0.); m.mel('sopro', metal_, 114, 'B4:.25! E5:.25 G#5:1.!', g=-15)
    base(116, 124, MA, 1., True, .2); m.mel('sopro', metal_, 116.2, 'E5:.5! F5:.25 G#5:.25 F5:.5! E5:.5 G#5:.5! A5:.25 B5:.25 A5:.5 G#5:.5 F5:.5! G#5:.25 F5:.25 E5:.5! D#5:.5 E5:1.!', g=-18); m.mel('dedo', banjo, 116.2, 'E5:.5! B5:.5 G#5:.5 E5:.5 A5:.5! E5:.5 C#5:.5 A4:.5', g=-18)
    m.mel('sopro', fagote, 125.6, 'E4:.5! D#4:.5 D4:.5 C#4:.5 C4:.5! B3:1!', g=-18); m.mel('dedo', pizz, 129.2, 'B3:.5 C4:.5 D#4:.5', g=-18); m.mel('dedo', banjo, 131., 'E5:.25! B4:.25 E4:.7!', g=-13); t('perc', bumbo, 131., None, None, 1., g=-12)
    m.mudo = [(0, 26), (478, 498), (733, 743), (1080, 1122), (1204, 1232), (1413, 1424), (1866, 1880)]
    return m
