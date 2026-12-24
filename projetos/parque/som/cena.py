# som/cena.py : sound of the man who threw his keys away. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((57, 6, .5), (273, 7, .6), (697, 8, .6), (818, 9, .9), (921, 6, .5), (968, 9, .9))
CAM = -15
def molho(sem=0, d=.55):
    """bunch of keys"""
    y = np.zeros(n(d)); r = np.random.default_rng(sem)
    for k in range(5): a = n(.05 * k + r.uniform(0, .03)); z = tinido(r.uniform(2300, 4700), .35, sem + k) * r.uniform(.4, 1.); m = min(len(z), len(y) - a); y[a:a + m] += z[:m]
    return norm(y)
def gole(sem=0): d = .34; t = T(d); return norm(np.sin(2 * np.pi * np.cumsum(120 + 420 * np.sin(np.pi * t / d) ** 2) / SR) * np.sin(np.pi * t / d) + .3 * pf(branco(d, sem), 200, 1500) * np.exp(-((t - .1) / .05) ** 2))
def sorve(d=.45, sem=0): t = T(d); return norm(pf(branco(d, sem), 900, 5200) * (.5 + .5 * np.sin(2 * np.pi * 34 * t)) * np.minimum(1, t / .06) * np.clip((d - t) / .05, 0, 1))
def tesou(sem=0): d = .14; return norm(np.pad(clique(.05, 3500, 13000, .006, sem), (0, n(d) - n(.05))) + np.pad(tinido(5200, .10, sem), (n(.035), max(0, n(d) - n(.035) - n(.10))))[:n(d)] * .6)
def zumbe(d, sem=0): t = T(d); return norm(sum(np.sin(2 * np.pi * 60 * k * t) / k for k in (1, 2, 4)) + .5 * pf(branco(d, sem), 80, 700))
def eletrico(d, f=118, sem=0): t = T(d); return norm(np.sin(2 * np.pi * f * t + .6 * np.sin(2 * np.pi * 7 * t)) + .5 * np.sin(2 * np.pi * f * 3.01 * t) + .5 * pf(branco(d, sem), 200, 1400) * (.6 + .4 * np.sin(2 * np.pi * 9 * t)))
def tubo_v(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 180, 2600) * (.65 + .35 * np.sin(2 * np.pi * 9.2 * t)) + .6 * pf(branco(d, sem + 1), 60, 260))
def estrondo(d, sem=0, q_=.5): t = T(d); return norm(pf(branco(d, sem), 35, 380) * (.65 + .35 * np.sin(2 * np.pi * 2.3 * t)) + .4 * pf(branco(d, sem + 1), 400, 2600)) * np.minimum(1, t / .06) * (np.exp(-t / q_) if q_ else 1.)
def bipe(d=.18, f=980): t = T(d); return norm(np.sign(np.sin(2 * np.pi * f * t)) * .4 + np.sin(2 * np.pi * f * t)) * np.minimum(1, t / .005) * np.clip((d - t) / .02, 0, 1)
def splash(d=1.0, sem=0): t = T(d); return norm(pf(branco(d, sem), 300, 7000) * np.minimum(1, t / .012) * np.exp(-t / .26) + .8 * np.sin(2 * np.pi * np.cumsum(70 + 160 * np.exp(-t / .05)) / SR) * np.exp(-t / .12))
def plaft(sem=0): d = .4; t = T(d); return norm(pf(branco(d, sem), 200, 3000) * np.exp(-t / .05) + .8 * np.sin(2 * np.pi * np.cumsum(60 + 260 * np.exp(-t / .03)) / SR) * np.exp(-t / .09))
def pazada(sem=0): d = .3; t = T(d); return norm(pf(branco(d, sem), 500, 5200) * np.exp(-t / .07) * np.minimum(1, t / .01) + .5 * pf(branco(d, sem + 1), 120, 500) * np.exp(-t / .05))
def tere(d=1.6, f0=520, f1=780): t = T(d); f = np.interp(t, [0, d * .4, d * .7, d], [f0, f1, f0 * 1.2, f1 * 1.1]) * (1 + .018 * np.sin(2 * np.pi * 6 * t)); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, t / .1) * np.clip((d - t) / .2, 0, 1)
def praca_s(X, a, b, g=-37): X.amb(gente_((b - a) / 30. + .2, 22, a), a, b, g, 1.2)
def efeitos(X):
    # A1: keys in the air, gulp
    praca_s(X, 0, 292); X(molho(1), 8, -15, .1); X(molho(4), 25, -17, 0); X(assobio_cai(.85, 1500, 620, 2, 6.), 32, -23, -.1); X(gole(1), 57, -5, -.3); X(baque(.35, 80, 2), 58, -14, -.3); X(molho(7, .4), 60, -21, -.3)
    # B1, C1, C2
    X(norm(zunido(.25, 600, 1500)), 84, -22, .3); X(pop(420, 1000), 103, -17, .2); X(sorve(.3, 3), 107, -23, .3); X(baque(.3, 120, 4), 119, -17); X(pop(300, 760), 148, -13); X(norm(vento(.8, 5, (200, 700))), 148, -24); [X(passo(i, 170), q, -21, .3) for i, q in enumerate((166, 176, 186, 196))]; X(norm(zunido(.3, 500, 1700)), 184, -18, .3); X(molho(9, .4), 190, -20, .4)
    # D1, E1
    [X(passo(i, 170), q, -18, -.3 + .05 * i) for i, q in enumerate((210, 220, 230, 240, 250, 260))]; X(gemido(.7, 105, 1.3, 3), 243, -17); X(baque(.7, 50, 5), 273, -5); X(pancada(130, .9, .7, 6), 273, -13); X(pop(360, 900), 285, -18, .3); X(gemido(.9, 85, 1.5, 7), 303, -12); X(madeira(210, .3, 3), 303, -14); X(pop(520, 1400), 336, -14)
    # F1, F2
    [X(passo(i, 150), q, -17 - i * .3, 0) for i, q in enumerate((348, 355, 362, 369, 376, 383))]; X.amb(zumbe(8.3, 8), 350, 594, -33, .6); X(brilho_(), 394, -17); X(pop(420, 1200), 398, -15); X.amb(gente_(2.6, 24, 5), 388, 452, -29, 1.2)
    # G1, G2, G3, H1
    X.amb(eletrico(2.0, 122, 2), 446, 496, -20, .8); X(bipe(.12, 720), 456, -17, -.3); X(bipe(.14, 720), 461, -17, -.3); X(boing(.5, 230), 466, -15, .3); X(crepita(.5, 60, 3), 473, -20, .4)
    [X(tesou(i), q, -13, .3) for i, q in enumerate((492, 498, 504, 511, 517, 524))]; [X(sorve(.42, i), q, -12, .1) for i, q in enumerate((549, 577))]; X(tinido(3100, .4, 4), 540, -20, .2); X(tinido(3300, .4, 5), 568, -20, .2); X.amb(zumbe(1.6, 9), 594, 640, -34); X(tesou(9), 600, -22, .5); X(tesou(10), 624, -20, .5); X(pop(460, 1300), 606, -16, .3); X(molho(3, .3), 588, -28)
    # I1: hatch, whoosh
    X.amb(zumbe(2.4, 11), 634, 700, -32); [X(passo(i, 190), q, -19, -.5) for i, q in enumerate((632, 639, 646, 653, 660))]; X(gemido(.5, 140, 1.5, 12), 644, -16, .1); X(papel(.5, 4), 664, -19, .1); X(molho(11, .5), 670, -16, .1); X(baque(.4, 75, 13), 681, -12, .1); X(pancada(210, .6, .8, 14), 689, -11, .1); X(norm(passa(1.1, .35, 260, 2600, .9, 3)), 696, -4, .3); X(boing(.4, 120), 697, -16, .1)
    # J1, J2
    X.amb(tubo_v(2.6, 6), 714, 780, -14, .8); [X(clique(.09, 300, 2600, .012, i), q, -21, (-.5, .5)[i % 2]) for i, q in enumerate(range(720, 778, 4))]; [X(molho(20 + i, .3), q, -18, .2) for i, q in enumerate((728, 742, 757, 770))]; X(norm(zunido(.4, 500, 2200)), 748, -16)
    X.amb(norm(motor(2., 22, 5)), 782, 832, -19); X(bipe(), 788, -21, .3); X(bipe(), 800, -20, .3); X(gemido(.6, 70, .7, 15, .5), 802, -16); X(explode(1.2, 7), 818, -7); X(baque(.8, 40, 8), 818, -4); X(crepita(.8, 130, 6, .3), 819, -13); X(fibra(.5, 5), 821, -17)
    # K1, K2: hop, hop, hop, very slowly
    [(X(norm(zunido(.25, 500, 1500)), a, -20, p), X(boing(.45, f), b, -11, p), X(baque(.25, 90, a), b, -16, p)) for a, b, f, p in ((836, 846, 210, .4), (843, 853, 170, -.4), (850, 860, 240, -.2))]; X(bipe(.12, 720), 870, -18, .2); X.amb(eletrico(1.2, 74, 5), 874, 908, -17, .5); [X(gemido(.16, 420, 1.3, i, .5), q, -23, .1) for i, q in enumerate((880, 889, 898))]; [X(passo(i, 230), q, -19, -.4 + .1 * i) for i, q in enumerate((876, 882, 888, 894, 900))]; X(pop(300, 520), 892, -14)
    # L1, L2: the bag lands, the plate comes down
    X(estalo(200, 900, .12), 908, -9, -.4); X(norm(passa(.5, .2, 500, 1600, .7, 9)), 908, -15, -.3); X(baque(.6, 55, 9), 921, -7); X(molho(13, .4), 922, -15); X.amb(estrondo(1.4, 17, 0), 936, 968, -13); [X(bipe(.14, 880), q, -19, .3) for q in (938, 948, 958)]; X(gemido(1.0, 58, .8, 18, .5), 940, -14)
    # L3: slam, silence, a hook
    X(explode(1.3, 9), 968, -9); X(baque(.9, 38, 11), 968, -4); X(bigorna(1.1, 420, 5), 968, -14); X(gemido(.7, 150, 1.4, 21, .5), 996, -19); X(tinido(2300, .9, 7), 1013, -11, .1); X(brilho_(), 1016, -18, .1); X(pop(300, 1100), 1027, -10, .1); X(molho(15), 1031, -13, .1); X(viva(1.1, 5, 14), 1036, -15); X(estalo(300, 1400, .12), 1036, -13)
    # T1: garbage truck
    X(pop(420, 1100), 1062, -20, .1); praca_s(X, 1088, 1172, -34); X.amb(norm(motor(3.1, 27, 11)), 1082, 1174, -19, .2); X(gemido(.5, 240, 1.5, 31, .4), 1122, -21, .2); X(norm(sum(np.sin(2 * np.pi * f * T(.42)) for f in (311., 392.)) * np.minimum(1, T(.42) / .02) * np.clip((.42 - T(.42)) / .06, 0, 1)), 1144, -14, .2); X(vapor(.8, 7, .04, .3), 1158, -21, .2); X(espanto(.8, 4), 1130, -24)
    # Q1, V1: pipes under the feet
    praca_s(X, 1172, 1276, -36); X.amb(tubo_v(6.4, 12), 1178, 1364, -24, .6); X(norm(passa(1.0, .5, 200, 1200, .8, 16)), 1204, -18); X(norm(zunido(.4, 500, 2300)), 1246, -14); X(pop(420, 1300), 1247, -15); [X(norm(passa(.45, .2, 500, 2200, .6, 20 + i)), q, -18, (-.5, .5)[i % 2]) for i, q in enumerate((1282, 1296, 1310, 1326, 1340, 1352))]; X(pop(380, 900), 1296, -18)
    # S1: things in the pipe
    X.amb(tubo_v(2.8, 15), 1362, 1442, -17, .6); [X(norm(passa(.5, .3, 300, 2000, .7, 30 + i)), q, -14, p) for i, (q, p) in enumerate(((1356, -.3), (1380, .3), (1404, -.3)))]; [X(pop(700 + 60 * (i % 4), 1700), q, -20, (-.4, .4)[i % 2]) for i, q in enumerate(range(1386, 1408, 3))]; X(tinido(2100, .5, 11), 1412, -20)
    # R1
    praca_s(X, 1442, 1533, -35); [X(passo(i, 200), q, -19, .3 - .04 * i) for i, q in enumerate((1446, 1453, 1460, 1467, 1474, 1480))]; X(molho(17, .4), 1467, -17, -.1); X(pop(420, 1100), 1498, -19, .3); X(norm(zunido(.22, 700, 1900)), 1516, -16); X(molho(19, .4), 1521, -18)
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', pizz, i + .5, c[1:], .3, .8, g=-16 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g)
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); (m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2), t('perc', ganza, i + .5, None, None, .5, g=-27 + g))
    def tenso(b0, b1, AC, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .8, 1., g=-10 + g); t('baixo', baixo, i + .5, c[0], .4, .7, g=-14 + g); m.ac('cordas', arco, i, c[1:], .9, .9, g=-20 + g); t('perc', bumbo, i, None, None, 1., g=-13 + g); t('perc', caixa_, i + .5, None, None, .7, g=-23 + g)
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['C3 E4 G4 C5', 'A2 E4 A4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4']
    base(4, 11, MAI, .9, True, .2); m.mel('sopro', assobio, 5.4, 'G5:.5! E5:.5 C5:.5 E5:.5 D5:1! -:.5 E5:.5 C5:.5!', g=-18, pan=.15, rev=-10)
    furtivo(11, 18, ['A2 E4 A4 C5', 'E2 E4 G#4 B4', 'F2 F4 A4 C5', 'E2 E4 G#4 B4'], .8); m.mel('sopro', fagote, 11.2, 'A3:.5! C4:.5 B3:.5 G#3:.5 A3:.5! C4:.5 E4:.5 C4:.5 B3:.5! G#3:.5 E3:.5 G#3:.5', g=-15)
    furtivo(19, 25, ['D2 F4 A4 D5', 'E2 E4 G#4 B4'], .6); m.mel('cel', celesta, 19.6, 'E6:.5! D#6:.5 E6:.5! B5:.5 -:.5 C6:.5! A5:.5', g=-18)
    m.mel('cordas', arco, 25.8, 'F4+A4+C5:1.4 G4+B4+D5:1.6', g=-18); base(27, 39, MAI, 1.1, True, 1.); m.mel('sopro', metal_, 27.2, 'C5:.5! E5:.5 G5:.5 C6:1! B5:.5 A5:.5! G5:.5 A5:1!', g=-17, pan=.1); m.mel('sopro', assobio, 32.4, 'E5:.5! G5:.5 E5:.5 C5:.5 D5:.5! F5:.5 D5:.5 B4:.5 C5:.5! E5:.5 G5:.5 E5:.5', g=-18, pan=.15, rev=-10)
    furtivo(39, 42, ['F2 F4 A4 C5', 'G2 F4 G4 B4'], .4)
    furtivo(42, 46, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], 1.); m.rufo(660, 696, g=-21, pas=3.2)
    tenso(48, 54, MEN, .8); m.mel('sopro', metal_, 48, 'E5:1! C5:.5 A4:.5 F5:1! E5:.5 D5:.5 E5:1!', g=-17, pan=.1)
    base(56, 58, ['C3 E4 G4 C5'], 1.1, True, 1.); m.mel('sopro', fagote, 58.4, 'C4:.5! G3:.5 E3:.5 C3:.7!', g=-13)
    tenso(60, 64, ['D2 F4 A4 D5', 'E2 E4 G#4 B4'], 1.); m.mel('sopro', metal_, 60, 'A4:.5! Bb4:.5 B4:.5 C5:.5 C#5:.5 D5:.5 D#5:.5 E5:.5!', g=-16, pan=.1); m.rufo(930, 967, g=-19, pas=3.)
    base(69, 71, ['C3 E4 G4 C5'], 1.1, True, 1.2); m.mel('sopro', metal_, 69, 'C5:.25! E5:.25 G5:.5 C6:.8!', g=-15)
    furtivo(73, 78, ['F2 F4 A4 C5', 'G2 F4 G4 B4', 'E2 E4 G#4 B4'], .8); m.mel('sopro', fagote, 73.2, 'C4:.5! D4:.5 E4:.5 C4:.5 F4:.5! D4:.5 B3:.5 D4:.5', g=-16)
    base(79, 91, ['F2 F4 A4 C5', 'G2 F4 G4 B4', 'C3 E4 G4 C5', 'A2 E4 A4 C5'], 1.1, True, .9); m.mel('sopro', assobio, 79.2, 'A5:.5! C6:.5 A5:.5 F5:.5 G5:.5! B5:.5 D6:.5 B5:.5 C6:1! G5:.5 E5:.5', g=-17, pan=.15, rev=-10); m.mel('cel', celesta, 85.2, 'C6:.5! F6:.5 A6:.5 G6:.5 E6:.5! C6:.5 D6:.5 B5:.5', g=-17)
    base(91, 96, ['A2 E4 A4 C5', 'E2 E4 G4 B4', 'F2 F4 A4 C5'], 1., True, .7); m.mel('dedo', pizz, 91.2, 'A4:.5! A4:.25 A4:.25 C5:.5! A4:.5 E5:.5! A4:.5 C5:.5', g=-13)
    base(96, 101, ['F2 F4 A4 C5', 'G2 F4 G4 B4', 'E2 E4 G#4 B4'], .8, True, .3); m.mel('sopro', assobio, 96.4, 'A5:.5! G5:.5 F5:.5 A5:.5 G5:.5! F5:.5 D5:.5', g=-18, pan=.15, rev=-10)
    m.mudo = [(0, 26), (57, 66), (272, 288), (690, 718), (818, 838), (968, 1034), (1060, 1086), (1515, 1533)]
    return m
