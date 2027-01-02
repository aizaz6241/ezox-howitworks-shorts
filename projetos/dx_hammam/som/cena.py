# som/cena.py : sound of the bath jail: dripping tiled hall, bubbles, kettle; sea and crickets at night; siren only loud in the breath before the sentence; knocks on the door
from sons import *
PANCADAS = ((300, 7, .6), (848, 9, .7), (944, 8, .8), (1179, 5, .5), (1184, 5, .5), (1480, 9, .8))
CAM = -16
AMB = -3.5
def agua(d, sem=0, f=(180, 900), m=.5): t = T(d); return norm(pf(branco(d, sem), *f) * (1 - m + m * np.sin(2 * np.pi * t / 2.6 + sem) ** 2))
def onda(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 90, 620) * (.25 + .75 * np.sin(np.pi * t / 3.4 + sem) ** 2))
def splash(d=1.0, sem=0): t = T(d); return norm(pf(branco(d, sem), 300, 7000) * np.minimum(1, t / .012) * np.exp(-t / .22) + .8 * np.sin(2 * np.pi * np.cumsum(70 + 160 * np.exp(-t / .05)) / SR) * np.exp(-t / .12))
def bolha(sem=0): d = .12; t = T(d); return norm(np.sin(2 * np.pi * np.cumsum(420 + 90 * sem + 2600 * t) / SR) * np.exp(-t / .035) * np.minimum(1, t / .004))
def pingo(sem=0): return norm(estalo(900 + sem * 70, 2300, .09))
def esfrega(sem=0): d = .20; t = T(d); return norm(pf(branco(d, sem), 1500, 5200) * np.sin(np.pi * t / d) ** 1.4)
def quaquo(sem=0): return norm(grasnido(.22, 210 + 20 * sem, sem) + .5 * grasnido(.22, 420, sem + 1))
def grilo(d, sem=0): t = T(d); return norm(np.sin(2 * np.pi * (4300 + 160 * sem) * t) * (np.sin(2 * np.pi * (17 + sem) * t) > .2) * (np.sin(2 * np.pi * (1.25 + .1 * sem) * t + sem) > -.2))
def sirene(d): t = T(d); f = 520 + 190 * np.sin(2 * np.pi * .9 * t - 1.5); p = 2 * np.pi * np.cumsum(f) / SR; return norm(np.sin(p) + .35 * np.sin(2 * p) + .15 * np.sin(3 * p))
def arfa(sem=0):
    """a sharp gasp for air"""
    d = .42; t = T(d); return norm(pf(branco(d, sem), 900, 4200) * np.minimum(1, t / .16) ** 1.5 * np.clip((d - t) / .05, 0, 1))
def treme_d(d, sem=0):
    """chattering teeth"""
    x = np.zeros(n(d)); [x.__setitem__(slice(i, i + n(.03)), x[i:i + n(.03)] + (madeira(1500 + 120 * (k % 3), .03, k))[:len(x) - i][:n(.03)]) for k, i in enumerate(range(0, n(d) - n(.04), n(.062)))]; return norm(x)
def bate(sem=0): return norm(madeira(150 + 14 * (sem % 3), .45, sem) + .9 * baque(.45, 70, sem))
def gole(sem=0): d = .34; t = T(d); return norm(pf(branco(d, sem), 700, 3800) * np.sin(np.pi * t / d) ** 1.5 * (.6 + .4 * np.sin(2 * np.pi * 24 * t)))
def efeitos(X):
    for a, b in ((0, 272), (358, 542), (1612, 1876)): X.amb(agua((b - a) / 30., a + 2, (120, 420), .3), a, b, -34, .4)
    for a, b in ((6, 262), (366, 536), (1626, 1870)): [X(pingo(i % 4), q, -30, .5 * (-1) ** i) for i, q in enumerate(range(a, b, 31))]; [X(bolha(i % 5), q, -28, .4 * (-1) ** i) for i, q in enumerate(range(a + 9, b, 23))]
    [X(esfrega(i), q, -26 if q > 30 else -30, -.1) for i, q in enumerate(range(7, 132, 9))]; X(quaquo(1), 134, -14, -.2); X(bolha(2), 139, -18)
    [X(passo(i, 180), q, -25, .3) for i, q in enumerate((142, 149))]; X(espanto(.4, 3), 221, -21, .2); X(boing(.4, 220), 261, -17, .2)
    X(rolar(.35, 4, (90, 420)), 291, -18); X(bigorna(1.0, 300, 4), 300, -13, .1); X(pancada(140, .7, .8, 3), 300, -13, .1); [X(tinido(2300 + 120 * i, .3, i), q, -25, .3) for i, q in enumerate((314, 326, 338))]; X(risada(.35, 4, 150, .12), 360, -18, .2)
    X.amb(agua(1.6, 21, (500, 2600), .2), 405, 452, -25, .2); [X(bolha(i % 5), q, -21, -.1) for i, q in enumerate((408, 417, 426, 435, 444))]; X(quaquo(2), 449, -15, -.2)
    X(rangido(.3, 260, 2), 458, -23, .2); X.amb(agua(2.4, 23, (600, 3000), .2), 466, 545, -28, .2); X(pop(620, 260), 533, -15, .1)
    X.amb(onda(11., 3), 530, 858, -27, .6); X.amb(grilo(10.6, 0), 540, 858, -40, .6); [X(passo(i, 140), q, -23, -.3) for i, q in enumerate((543, 552, 561, 570))]; X(baque(.25, 90, 4), 604, -18, -.1); [X(passo(i, 160), q, -24, .3) for i, q in enumerate((614, 622, 630, 637))]; X(risada(.3, 5, 150, .11), 629, -18, .2); X.amb(risada(.9, 6, 150, .16), 648, 676, -25, .2); X(splash(.7, 4), 684, -21, .1); X(splash(.7, 5), 713, -14, .1); X(quaquo(3), 719, -20)
    X(gemido(.35, 200, 1.3, 3), 716, -17, -.1); X(norm(zunido(.45, 400, 1500, 4)), 814, -20); X(assobio_cai(.9, 1500, 480, 3), 820, -25, .1); X(splash(1.1, 7), 848, -7, .1)
    X(sirene(.42), 850, -13); X.amb(sirene(13.4), 861, 1262, -37, .2); [X(ronco(.55, i), q, -24, -.3) for i, q in enumerate((868, 898))]; X(pancada(130, .7, .9, 5), 944, -11, .3); X(baque(.4, 70, 5), 944, -11, .3); [X(passo(i, 170), q, -18, .2) for i, q in enumerate((947, 951))]
    X(tinido(2600, .4, 7), 981, -19, -.2); X(gole(3), 1086, -16, -.2); X.amb(onda(18., 8), 860, 1400, -36, .6)
    [X(madeira(900, .05, i), q, -24, 0) for i, q in enumerate(range(1095, 1180, 15))]; X(tinido(1900, .5, 4), 1141, -21, .2); X(tinido(2300, .4, 6), 1150, -23, .2)
    [X(bate(i), q, g, .25) for i, (q, g) in enumerate(((1174, -12), (1179, -7), (1184, -8), (1222, -16), (1229, -16), (1254, -15), (1260, -9)))]; X(espanto(.4, 5), 1182, -22, -.1)
    X(rangido(.45, 150, 5), 1269, -14, .2); X(tinido(1500, .6, 3), 1294, -22, -.1); X(tinido(1900, .4, 8), 1297, -24, -.1); X.amb(vento(4., 7, (90, 300)), 1270, 1392, -31, .3); X.amb(treme_d(2.2, 3), 1278, 1344, -31, .1); X(treme_d(.30, 5), 1383, -17, .1)
    X.amb(onda(5., 11), 1387, 1532, -27, .4); X(assobio_cai(1.5, 1500, 420, 4), 1432, -28); X(splash(1.1, 9), 1480, -11); [X(arfa(i), q, g) for i, (q, g) in enumerate(((1494, -20), (1510, -20), (1524, -12)))]; [X(splash(.4, 12 + i), q, -27, .3 * (-1) ** i) for i, q in enumerate((1498, 1507, 1516))]
    X(rangido(.4, 190, 7), 1546, -21); X(baque(.3, 90, 6), 1554, -20); [X(tinido(2100 + 180 * i, .35, i), q, -25, .2 * (-1) ** i) for i, q in enumerate((1562, 1568, 1574))]; X(brilho_(('G5', 'B5', 'D6')), 1615, -16)
    X(quaquo(4), 1618, -16, .1); [X(quaquo(i), q, -26, .1) for i, q in enumerate((1645, 1659, 1673, 1687))]; X(risada(.3, 7, 170, .1), 1717, -18, .1)
    [(X(tinido(1700 + 150 * i, .3, i), a + 7, -20, -.1), X(bolha(i), a + 7, -18, -.1)) for i, a in enumerate((1794, 1816, 1838, 1858))]; X(brilho_(('E6', 'G6', 'B6')), 1864, -15)
def rangido(d, f=210, sem=0): t = T(d); return norm(np.sign(np.sin(2 * np.pi * np.cumsum(f + 70 * np.sin(2 * np.pi * 1.7 * t + sem) + 30 * t) / SR)) * (.4 + .6 * (np.sin(2 * np.pi * 21 * t) > 0)) * np.sin(np.pi * t / d) ** .6)
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def banho(b0, b1, AC, g=0., perc=True):
        """happy bath music: plucked bass and chords after the beat"""
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .6, .9, g=-11 + g); m.ac('dedo', pizz, i + .5, c[1:], .22, .8, g=-16 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .7 if i % 2 == 0 else .4, g=-17 + g); t('perc', ganza, i + .5, None, None, .6, g=-25 + g); t('perc', bloco, i + .5, None, None, .4 * (i % 2), g=-24 + g)
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2); t('perc', ganza, i + .5, None, None, .5, g=-27 + g)
    def tenso(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .8, 1., g=-10 + g); t('baixo', baixo, i + .5, c[0], .4, .7, g=-14 + g); m.ac('cordas', arco, i, c[1:], .9, .9, g=-20 + g); t('perc', bumbo, i, None, None, 1., g=-13 + g); t('perc', caixa_, i + .5, None, None, .6, g=-24 + g)
    MA = ['G2 D4 G4 B4', 'E2 E4 G4 B4', 'C3 E4 G4 C5', 'D3 D4 F#4 A4']; ME = ['E2 E4 G4 B4', 'C3 E4 G4 C5', 'A2 E4 A4 C5', 'B2 D#4 F#4 B4']
    banho(2, 9, MA, .2); m.mel('sopro', assobio, 2.2, 'D5:.5! G5:.5 B5:.5 A5:.25 G5:.25 E5:1! G5:.5 D5:.5 E5:.5! G5:.5 A5:1!', g=-19, rev=-10)
    furtivo(10, 15, ME, .1); m.mel('sopro', fagote, 10., 'E4:.5! G4:.5 F#4:.5 E4:.5 D#4:1! B3:.5 E4:.8!', g=-18)
    furtivo(18, 24, ME, .4); m.mel('sopro', fagote, 18.2, 'B3:.5! C4:.5 B3:.5 A3:.5 G3:1! F#3:.5 E3:1!', g=-17)
    banho(25, 30, MA, .2); m.mel('sopro', assobio, 25, 'B5:.5! A5:.5 G5:.5 D5:.5 E5:1! G5:.5 A5:.5 G5:.8!', g=-19, rev=-10)
    furtivo(31, 36, ME, .1); m.mel('cel', celesta, 31.2, 'E5:.5 B5:.5 G5:.5 E6:1! D#6:.5 B5:1!', g=-20)
    m.mel('cordas', arco, 36.2, 'E3+B3:2.6 C3+G3:2.6', g=-21); m.mel('cel', celesta, 36.6, 'B5:.5 E6:.5 G6:1! F#6:.5 D6:.5 B5:1!', g=-20)
    furtivo(43, 47, MA, .1); m.mel('sopro', fagote, 43.2, 'G3:.5! B3:.5 D4:.5 B3:.5 E4:.8!', g=-18)
    furtivo(48, 54, ME, .5); m.mel('sopro', assobio, 48.3, 'E5:.5! G5:.5 B5:.5 A5:.5 G5:.5 F#5:.5 E5:1!', g=-22, rev=-9); m.rufo(790, 846, g=-22, pas=3.2)
    tenso(58, 63, ME, -.3); tenso(63, 65, ['E2 E4 G4 B4'], .4)
    banho(66, 72, MA, -.1, False); m.mel('sopro', assobio, 66.3, 'D5:.5! G5:.5 B5:1! A5:.5 G5:.5 E5:.5! G5:.5 D5:1!', g=-20, rev=-10)
    furtivo(73, 77, ME, .4); m.mel('cordas', arco, 73, 'E4+B4:2 D#4+A4:2', g=-21, trem=.6)
    tenso(80, 84, ME, -.6); m.rufo(1190, 1258, g=-22, pas=3.2)
    m.mel('cel', celesta, 85.4, 'G5:.25! B5:.25 D6:.25 G6:1!', g=-17); furtivo(86, 92, MA, .2); m.mel('sopro', fagote, 86.2, 'G3:.5! A3:.5 B3:.5 D4:.5 C4:.5! B3:.5 A3:.5 G3:1!', g=-17)
    m.mel('cordas', arco, 93, 'E3+B3+G4:2.4 C3+G3+E4:2.4', g=-20); m.mel('cel', celesta, 93.2, 'B5:.5 G5:.5 E5:.5 G5:.5 B5:.5! C6:.5 G5:.5 E5:.5', g=-21)
    furtivo(99, 102, ['B2 D#4 F#4 B4'], .2)
    furtivo(102, 107, MA, .2); m.mel('cel', celesta, 102.6, 'D6:.5! B5:.5 G5:.5 A5:.5 B5:1! D6:.5 G6:1!', g=-19)
    banho(108, 114, MA, .4); m.mel('sopro', assobio, 108.3, 'D5:.5! G5:.5 B5:.5 A5:.25 G5:.25 E5:1! G5:.5 A5:.5 B5:1!', g=-18, rev=-10)
    furtivo(115, 120, ME, .2); m.mel('sopro', fagote, 115.2, 'E3:.5! -:.25 G3:.25 B3:.5! A#3:.5 B3:.5 G3:.5 E3:1!', g=-17); furtivo(120, 123, ['G2 D4 G4 B4'], .2); m.mel('cel', celesta, 123.6, 'G5:.25! B5:.25 D6:.25 G6:.6!', g=-16)
    m.mudo = [(0, 26), (262, 276), (844, 864), (1160, 1196), (1258, 1276), (1474, 1492)]
    return m
