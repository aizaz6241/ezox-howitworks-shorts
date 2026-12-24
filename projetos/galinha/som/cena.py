# som/cena.py : sound of the wall that ate chickens. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((49, 5, .3), (339, 7, .4), (742, 10, .5), (789, 9, .8), (997, 7, .4), (1262, 6, .3), (1430, 10, .8))
CAM = -15
def agua(d, sem=0, f=(160, 2400), m=.5): t = T(d); return norm(pf(branco(d, sem), *f) * (1 - m + m * np.sin(2 * np.pi * t / 2.3 + sem) ** 2))
def fogo_s(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 60, 520) * (.75 + .25 * np.sin(2 * np.pi * 1.9 * t + sem)) + .5 * crepita(d, 26, sem, d, 700, 6000))
def _voz_g(d, F, sem=0, br=.35):
    """hen's throat: buzzy tone with pitch curve F = [(time 0..1, Hz)] through two resonances"""
    t = T(d); f = np.interp(t / d, [a for a, _ in F], [b for _, b in F]) * (1 + .02 * np.sin(2 * np.pi * 31 * t)); p = 2 * np.pi * np.cumsum(f) / SR; s = sum(np.sin(k * p) / k ** .7 for k in range(1, 9)) + br * branco(d, sem)
    return norm(pf(s, 700, 1700) + .7 * pf(s, 2200, 3600) + .25 * pf(s, 300, 700))
def bok(sem=0, f=430): d = .085; t = T(d); return _voz_g(d, [(0, f * .9), (.3, f * 1.25), (1, f * .75)], sem) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .7
def baawk(sem=0, f=520, d=.42): t = T(d); return _voz_g(d, [(0, f * .7), (.22, f * 1.5), (.6, f * 1.75), (1, f * 1.05)], sem) * np.minimum(1, t / .03) * np.clip((d - t) / .12, 0, 1) ** .7
def cacareja(n_=3, sem=0, final=True, f=430, pas=.16):
    y = np.zeros(n(n_ * pas + .55)); g = np.random.default_rng(sem)
    for i in range(n_): k = n(i * pas + g.uniform(0, .03)); c = bok(sem + i, f * g.uniform(.92, 1.1)); y[k:k + len(c)] += c * .8
    if final: k = n(n_ * pas); c = baawk(sem, f * 1.2); y[k:k + len(c)] += c
    return norm(y)
def muu(d=1.1, sem=0):
    t = T(d); f = np.interp(t / d, [0, .15, .6, 1], [105, 150, 142, 96]); p = 2 * np.pi * np.cumsum(f) / SR; s = sum(np.sin(k * p) / k for k in range(1, 22)); return norm((pf(s, 90, 480) + .6 * pf(s, 620, 1100)) * np.minimum(1, t / .10) * np.clip((d - t) / .25, 0, 1))
def huu(d=1.2, f=300): t = T(d); f_ = np.interp(t / d, [0, .35, 1], [f, f * 1.45, f * .8]) * (1 + .02 * np.sin(2 * np.pi * 6 * t)); p = 2 * np.pi * np.cumsum(f_) / SR; return norm((np.sin(p) + .25 * np.sin(2 * p)) * np.minimum(1, t / .12) * np.clip((d - t) / .35, 0, 1))
def respira(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 180, 900) * np.sin(np.pi * t / d) ** 1.2 + .35 * pf(branco(d, sem + 1), 900, 2600) * np.sin(np.pi * t / d) ** 2 + .5 * np.sin(2 * np.pi * 58 * t) * np.sin(np.pi * t / d) ** 2)
def rola_pedra(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 35, 260) * (.7 + .3 * np.sin(2 * np.pi * 5.2 * t)) + .5 * pf(branco(d, sem + 1), 300, 1800) * (.5 + .5 * np.sin(2 * np.pi * 7.1 * t)) ** 2)
def grilo(d=.5): t = T(d); return norm(np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 26 * t) > 0) * np.sin(np.pi * t / d) ** .5)
def galo(): d = .95; t = T(d); return _voz_g(d, [(0, 520), (.12, 760), (.22, 620), (.35, 980), (.7, 1050), (1, 560)], 3, .2) * np.minimum(1, t / .02) * np.clip((d - t) / .22, 0, 1)
def passarinho(sem=0): d = .32; t = T(d); f = 3200 + 700 * np.sin(2 * np.pi * (9 + sem) * t) - 900 * t; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .12) * np.minimum(1, t / .01)
def patas(X, q0, q1, g=-24, pan=0., passo_=4): [X(passo(q, 420), q, g, pan) for q in range(q0, q1, passo_)]
def efeitos(X):
    # A1: the hen is swallowed
    X(cacareja(2, 1, True, 470), 22, -17, -.2); X(norm(zunido(.3, 1500, 300)), 43, -15, -.1); X(estalo(900, 180, .16), 48, -8, -.1); X(baque(.4, 70, 3), 49, -13); X(baawk(4, 560, .3), 50, -18, .1); patas(X, 56, 82, -27, -.3)
    # B1: twelve hens
    [X(cacareja(2 + i % 2, 10 + i, i % 3 == 0, 400 + 40 * (i % 4)), q, -23, p) for i, (q, p) in enumerate(((86, -.5), (104, .4), (121, -.1), (139, .5), (156, -.4)))]; [X(raspa_s(.22, i), q, -23, .4) for i, q in enumerate((86, 97, 108))]; [X(pop(420 + 55 * i, 900 + 80 * i), 150 + i * 1.6, -21, -.5 + .09 * i) for i in range(12)]; X(pop(420, 1150), 164, -14)
    # B2: Monday
    X.amb(norm(vento(4., 5, (200, 700))), 170, 425, -37); [X(passarinho(i), q, -28, p) for i, (q, p) in enumerate(((181, -.6), (232, .6), (306, -.5), (374, .6)))]; [X(pop(480 + 50 * i, 1000 + 70 * i), 182 + 2 * i, -20, -.4 + .08 * i) for i in range(11)]; X(norm(fagote(mid('E3'), .4)), 208, -15); X(pop(300, 700), 206, -15); X(cacareja(2, 21, True, 440), 212, -24, .3)
    # C1: Tuesday
    X(pop(260, 640), 243, -12); X(espanto(.5, 3, 6), 246, -23); X(boing(.4, 230), 252, -17, -.2); [X(estalo(500, 700, .07), q, -20, -.2) for q in (262, 267, 272)]; X(pop(500, 1200), 276, -16, -.4); X(estalo(1200, 300, .12), 285, -12, -.4)
    # D1, D3: ghost, neighbour
    [X(passo(q, 200), q, -27, -.2) for q in (302, 309)]; X(huu(1.0, 330), 339, -16, -.3); X(pop(420, 1100), 338, -16, -.3); [X(fibra(.22, i), q, -20, .4) for i, q in enumerate((366, 376, 388))]; X(tinido(900, .3, 3), 405, -17, .3); X(norm(fagote(mid('C3'), .35)), 408, -17, .3)
    # E1: night
    [X(grilo(.42), q, -25, p) for q, p in ((424, .5), (437, .4), (452, .5), (465, .4))]; X(norm(ronco(1., 3)), 426, -23, .3); X(norm(ronco(1., 4)), 455, -23, .3); X(celesta(mid('E5'), 1.), 440, -18); X.amb(fogo_s(6.6, 4), 424, 610, -38)
    # E2..E4: the last hen
    X(galo(), 470, -20, -.5); X(cacareja(1, 31, False, 420), 492, -22, -.1); X(fibra(.3, 7), 507, -17, -.1); X(baawk(9, 480, .34), 514, -17, -.1); X(pop(300, 620), 541, -14); X(norm(fagote(mid('A2'), .6)), 542, -15); patas(X, 560, 592, -17, -.2, 4); X(bok(5, 420), 570, -20, -.2); X(bok(6, 440), 582, -20, 0); X(norm(zunido(.3, 1500, 300)), 597, -14); X(estalo(900, 180, .16), 601, -9); X(baawk(14, 420, .5), 603, -24, .1)
    # F1: one chicken wide
    X(norm(zunido(.35, 600, 1800)), 636, -18); X(tinido(2200, .6, 3), 645, -17); X(pop(420, 1150), 648, -13); X(bok(8, 400), 660, -21); X(bok(9, 430), 665, -22)
    # F2, F3: breath
    X(norm(fogo_s(1.2, 6)), 686, -22); X(respira(1.5, 3), 684, -13); X.amb(norm(vento(3.2, 9, (90, 340))), 700, 790, -25); X(respira(1.5, 5), 714, -14); X(respira(1.7, 7), 738, -9); X(huu(1.5, 150), 740, -13); X(gemido(.8, 60, .8, 6), 744, -19)
    # G1: hammer
    X(norm(zunido(.3, 300, 1000)), 770, -18, .2); X(norm(zunido(.25, 500, 2200)), 782, -14, .1); X(explode(1.3, 5), 789, -7); X(pancada(120, 1., .9, 3), 789, -7); [X(madeira(200 + i * 45, .25, i), 794 + i * 4, -18 - i, (-1) ** i * .4) for i in range(6)]
    # G2..G5: room, tunnel, stairs
    X.amb(norm(vento(6.2, 11, (70, 300))), 800, 976, -28); X(cacareja(2, 41, True, 380), 806, -31, -.3); [X(passo(q, 150), q, -19, p) for q, p in ((809, .1), (819, -.1), (829, .1))]; X(pop(380, 1000), 818, -15); [X(passo(q, 150), q, -19, (-1) ** q * .1) for q in range(838, 872, 9)]; X(pop(340, 900), 859, -15); [X(passo(q, 140), q, -18, 0) for q in range(876, 914, 8)]; X(pop(300, 800), 898, -15); [X(passo(q, 175 - (q - 914) * .7), q, -16, .25 * float(np.sin(q * .08))) for q in range(916, 971, 5)]; X(pop(260, 700), 928, -15); X(pop(220, 600), 957, -15)
    # H1: eighteen floors
    X(assobio_cai(.95, 1500, 280), 972, -14); [X(estalo(1100 - 45 * i, 500 - 18 * i, .06), 974 + i * 1.3, -17) for i in range(18)]; X(baque(.6, 50, 4), 997, -8)
    # H2: kitchens, stables, church, school
    X.amb(norm(gente_(4.0, 16, 5, .15)), 1000, 1070, -29); X(agua(.6, 6, (300, 2600), .6), 1004, -24); X(tinido(1700, .4, 3), 1010, -20, .2); X(muu(.8, 2), 1023, -17, .2); X(sino_s(), 1038, -15); X(viva(.6, 4, 8), 1058, -21, -.2)
    # H3: the air shaft
    X(respira(1.9, 9), 1070, -12); X(norm(zunido(1.4, 300, 1700)), 1072, -16); X(brilho_(), 1086, -16); X(pop(480, 1250), 1083, -15); X.amb(norm(vento(2., 13, (300, 1200))), 1070, 1121, -26)
    # H4: the whole city
    X(norm(zunido(1.2, 900, 160)), 1118, -17); X.amb(norm(gente_(4.4, 40, 7, .2)), 1122, 1228, -29); X(norm(zunido(.8, 300, 1300)), 1141, -20, -.3); X(pop(420, 1150), 1187, -12); X(viva(1.1, 6, 30), 1190, -21)
    # I1: the army
    X.amb(norm(vento(3., 15, (120, 500))), 1218, 1300, -33); [X(baque(.22, 62, i), q, -14 + .06 * (q - 1254)) for i, q in enumerate(range(1230, 1290, 8))]; [X(passo(q, 120), q, -20, .1) for q in range(1230, 1290, 4)]; X(chifre(1.1), 1246, -16, .2); X(pop(500, 1300), 1262, -17, -.4)
    # I2: everybody jumps in, cows and all
    [X(passo(q, 190), q, -23, (-1) ** q * .4) for q in range(1292, 1346, 3)]; [(X(assobio_cai(.35, 1200 - 90 * i, 500 - 40 * i), t + 1, -19), X(baque(.3, 85, i), t + 10, -16)) for i, t in enumerate((1300, 1312, 1324, 1336, 1347))]; [X(madeira(170, .2, i), q, -18, -.3) for i, q in enumerate(range(1353, 1364, 3))]; X(muu(1.0, 5), 1366, -10); [X(estalo(300, 180, .08), q, -16) for q in (1370, 1375, 1380)]; X(estalo(200, 1500, .16), 1384, -9)
    # I3: the stone
    X(rola_pedra(1.1, 3), 1397, -9); X(gemido(.8, 70, 1.2, 6), 1400, -17, -.3); X(explode(1.2, 8), 1430, -10); X(baque(.9, 40, 6), 1430, -5); X(pancada(80, 1.3, .7, 5), 1430, -9)
    # J1: warm soup
    X.amb(norm(vento(4., 17, (150, 600))), 1450, 1560, -32); [X(passo(q, 130), q, -20, p) for q, p in ((1458, -.4), (1466, -.3), (1474, -.2), (1482, -.1), (1488, .3))]; [X(tinido(1500 + 200 * (i % 2), .25, i), q, -24, -.2) for i, q in enumerate((1462, 1474, 1486))]; X(norm(bolha()), 1500, -19); X(grilo(.4), 1517, -21, .4); X(pop(400, 900), 1515, -17, -.2); X(pop(440, 960), 1521, -17, .3); X(huu(.5, 260), 1530, -22); X(gole(), 1550, -13)
    # K1: the hens' new life
    X.amb(fogo_s(2.8, 9), 1552, 1640, -33); [X(cacareja(2 + i % 2, 50 + i, i % 2 == 0, 400 + 35 * (i % 5)), q, -21, p) for i, (q, p) in enumerate(((1560, -.5), (1574, .5), (1588, -.2), (1601, .4)))]; X(brilho_(), 1568, -17); X(tinido(2600, .5, 4), 1616, -14); X(baawk(77, 420, .30), 1645, -40)
    # L1: the lights go out
    [X(estalo(520 - 14 * i, 260 - 6 * i, .07), 1648 + i * 3.1, -16, (-1) ** i * .25) for i in range(18)]; X.amb(norm(vento(3., 19, (80, 380))), 1640, 1722, -27)
    # L2: until one day
    patas(X, 1714, 1734, -22, -.2); X(bok(12, 430), 1722, -18, -.1); X(cacareja(1, 91, False, 460), 1741, -19, -.1)
def raspa_s(d=.22, sem=0): t = T(d); u = t / d; return norm(pf(branco(d, sem), 700, 5200) * np.sin(np.pi * u) ** .6)
def bolha(d=.7): t = T(d); y = np.zeros_like(t); [y.__setitem__(slice(i, i + n(.09)), y[i:i + n(.09)] + (np.sin(2 * np.pi * np.cumsum(np.linspace(260 + 90 * k, 620 + 120 * k, n(.09))) / SR) * np.hanning(n(.09)))[:len(y) - i]) for k, i in enumerate((0, n(.14), n(.25), n(.40), n(.50)))]; return y
def sino_s(): return norm(modos(1.4, [(523, 1, .6), (1046, .5, .4), (1318, .6, .35), (2093, .3, .2)], 3))
def gole(): d = .35; t = T(d); return norm(np.sin(2 * np.pi * np.cumsum(260 + 240 * np.sin(np.pi * t / d) ** 2) / SR) * np.sin(np.pi * t / d) + .5 * pf(branco(d, 4), 1500, 6000) * np.exp(-t / .08))
def chifre(d=1.1): t = T(d); e = np.minimum(1, t / .08) * np.clip((d - t) / .25, 0, 1); f = np.interp(t / d, [0, .1, 1], [180, 220, 220]); p = 2 * np.pi * np.cumsum(f) / SR; return norm(sum(np.sin(k * p) / k ** .8 for k in range(1, 9)) * e)
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', pizz, i + .5, c[1:], .3, .8, g=-16 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g)
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2)
    def tenso(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .8, 1., g=-9 + g); t('baixo', baixo, i + .5, c[0], .4, .7, g=-13 + g); m.ac('cordas', arco, i, c[1:], .9, .9, g=-20 + g); t('perc', bumbo, i, None, None, 1., g=-12 + g); t('perc', caixa_, i + .5, None, None, .7, g=-23 + g)
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['C3 E4 G4 C5', 'G2 F4 G4 B4', 'A2 E4 A4 C5', 'F2 F4 A4 C5']
    # A..C: a cheeky mystery
    furtivo(2, 6, ['A2 E4 A4 C5', 'E2 E4 G#4 B4']); base(6, 14, MAI, .85, True, .3); m.mel('sopro', assobio, 6.2, 'E5:.5! G5:.5 C6:.5 G5:.5 A5:1! G5:.5 E5:.5 F5:.5! E5:.5 D5:.5 F5:.5 E5:1!', g=-18, pan=.15, rev=-10)
    furtivo(14, 20, ['A2 E4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4'], .8); m.mel('sopro', fagote, 14.2, 'A3:.5! C4:.5 E4:.5 C4:.5 D4:.5! F4:.5 A4:.5 F4:.5 E4:.5! D4:.5 B3:.5', g=-16)
    base(20, 28, ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'E2 E4 G#4 B4'], .8, True, 0.); m.mel('sopro', fagote, 25.6, 'E4:.4! D#4:.4 D4:.4 C#4:.9', g=-16)
    # E: the night watch
    m.mel('cel', celesta, 28.6, 'E6:.5 C6:.5 B5:.5 A5:1. G#5:.5 B5:.5 E6:1', g=-19); m.mel('cordas', arco, 28.4, 'A3+E4:3 G#3+E4:3', g=-24); furtivo(34, 40, ['A2 E4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4'], .8); m.mel('dedo', pizz, 37.2, 'A3:.5! C4:.5 E4:.5 A4:.5 G#4:.5!', g=-15)
    # F: the breath
    furtivo(41, 45, ['F2 F4 A4 C5', 'E2 E4 G#4 B4'], .3); m.mel('cordas', arco, 45.4, 'A2+E3:2 A#2+E3:3', g=-19); m.rufo(716, 760, g=-24, pas=3.)
    # G: down
    tenso(54, 64, ['A2 E4 A4 C5', 'G2 D4 G4 B4', 'F2 F4 A4 C5', 'E2 E4 G#4 B4'], -1.); m.mel('sopro', metal_, 54.6, 'A4:.5! B4:.5 C5:1! C5:.5 D5:.5 E5:1! E5:.5 D5:.5 C5:.5 B4:.5 A4:1! G#4:1!', g=-18, pan=.1); m.rufo(930, 972, g=-22, pas=3.)
    # H: the city, wide and grand
    base(66, 82, ['C3 E4 G4 C5', 'F2 F4 A4 C5', 'A2 E4 A4 C5', 'G2 F4 G4 B4'], 1.1, True, 1.2); m.mel('sopro', metal_, 66.8, 'C5:.5! E5:.5 G5:1! A5:.5 G5:.5 F5:1! E5:.5 G5:.5 C6:1.5!', g=-17, pan=.1); m.mel('cordas', arco, 74.4, 'C4+E4+G4:2 F4+A4+C5:2 G4+B4+D5:2', g=-18); m.mel('sopro', metal_, 74.6, 'G5:1! C6:1.5! B5:.5 A5:.5 G5:.5 C6:2!', g=-15, pan=.1)
    # I: the raiders
    tenso(82, 95, MEN, .3); m.mel('sopro', metal_, 82.4, 'E5:.5! C5:.5 A4:.5 E5:.5 F5:1! E5:.5 D5:.5 D5:.5! F5:.5 A5:.5 F5:.5 E5:1! G#4:.5 B4:.5 E5:1! A4:.5 C5:.5 E5:.5 A5:.5 G#5:1!', g=-17, pan=.1); m.rufo(1396, 1428, g=-21, pas=3.)
    # J: soup
    furtivo(97, 103, ['A2 E4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4'], .4); m.mel('sopro', fagote, 97.6, 'A3:.5! C4:.5 E4:.5 C4:.5 A3:.5 G#3:1!', g=-16)
    # K: holiday
    base(104, 108, ['C3 E4 G4 C5', 'F2 F4 A4 C5'], 1., True, 1.); m.mel('sopro', assobio, 104.1, 'G5:.5! E5:.5 G5:.5 A5:.5 C6:.5! A5:.5 G5:1!', g=-17, pan=.15, rev=-10)
    # L: forgotten
    m.mel('cordas', arco, 109.4, 'A3+E4:2 F3+C4:2 E3+B3:1.5', g=-19); m.mel('cel', celesta, 109.6, 'E6:.5 C6:.5 A5:.5 E5:.5 F5:.5 D5:.5 C5:.5 B4:1', g=-17)
    m.mudo = [(0, 26), (440, 462), (738, 800), (1545, 1558), (1716, 1752)]
    return m
