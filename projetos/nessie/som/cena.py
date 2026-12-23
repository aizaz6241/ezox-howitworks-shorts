# som/cena.py : sound of the Loch Ness story. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((500, 6, .4), (591, 4, .3), (607, 5, .3), (724, 7, .8), (970, 9, .5), (1118, 6, .4))
CAM = -15
def agua(d, sem=0, f=(160, 2400), m=.5): t = T(d); return norm(pf(branco(d, sem), *f) * (1 - m + m * np.sin(2 * np.pi * t / 2.3 + sem) ** 2))
def fundo(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 35, 190) * (.7 + .3 * np.sin(2 * np.pi * t * .4)) + .25 * np.sin(2 * np.pi * 55 * t) + .16 * np.sin(2 * np.pi * 82.5 * t + np.sin(t * 1.3)))
def splash(d=1.0, sem=0): t = T(d); return norm(pf(branco(d, sem), 300, 7000) * np.minimum(1, t / .012) * np.exp(-t / .22) + .8 * np.sin(2 * np.pi * np.cumsum(70 + 160 * np.exp(-t / .05)) / SR) * np.exp(-t / .12))
def ping(f=1180, d=1.3): t = T(d); return norm(np.sin(2 * np.pi * f * t) * np.exp(-t / .30) * np.minimum(1, t / .004) + .35 * np.sin(2 * np.pi * f * 2.01 * t) * np.exp(-t / .12))
def passarinho(sem=0): d = .32; t = T(d); f = 3200 + 700 * np.sin(2 * np.pi * (9 + sem) * t) - 900 * t; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .12) * np.minimum(1, t / .01)
def bolha(d=.7): t = T(d); y = np.zeros_like(t); [y.__setitem__(slice(i, i + n(.09)), y[i:i + n(.09)] + (np.sin(2 * np.pi * np.cumsum(np.linspace(260 + 90 * k, 620 + 120 * k, n(.09))) / SR) * np.hanning(n(.09)))[:len(y) - i]) for k, i in enumerate((0, n(.14), n(.25), n(.40), n(.50)))]; return y
def servo(d, sem=0): t = T(d); return norm(sum(np.sin(2 * np.pi * f * t + np.sin(2 * np.pi * 5 * t + sem)) / k for k, f in enumerate((142, 284, 426), 1)) + .3 * pf(branco(d, sem), 600, 2400))
def projetor(d, sem=0):
    y = np.zeros(n(d)); c = clique(.05, 900, 6000, .006, sem)
    for i in range(int(d * 24)): a = n(i / 24.); y[a:a + len(c)] += c[:len(y) - a] * (.7 + .3 * (i % 2))
    return norm(y + .12 * pf(branco(d, sem + 1), 200, 1800))
def foto(sem=0): return norm(np.r_[clique(.05, 1500, 9000, .006, sem), clique(.10, 700, 7000, .014, sem + 1)])
def efeitos(X):
    X.amb(fundo(3.4, 1), 0, 86, -25, .5); X.amb(servo(3.2, 2), 0, 86, -35, .6); X(ping(), 27, -22, .3); X(ping(), 57, -22, -.2); X(norm(bolha()), 46, -24, -.5)
    X.amb(agua(1.9, 4, (200, 1600), .7), 68, 116, -27, .2); [X(passarinho(i), q, -26, p) for i, (q, p) in enumerate(((86, -.6), (97, .5), (106, .7)))]; X(pop(500, 1200), 82, -16); X.amb(norm(rolar(1.2, 2)), 92, 121, -25, .1); X(splash(1.1, 3), 123, -8, -.3); X.amb(fundo(3.2, 5), 124, 213, -22, .3); [X(norm(bolha()), q, -22, -.2) for q in (130, 146, 170)]; X(pop(480, 1000), 127, -19, .3); X(norm(zunido(1.6, 900, 260)), 128, -23, .2); X(pop(420, 1100), 188, -13, .3); X(norm(vapor(.5, 3)), 191, -28, .3)
    X.amb(fundo(5.6, 7), 195, 360, -20); X.amb(servo(5.4, 8), 195, 360, -33); [X(ping(), q, -21, .2 * (-1) ** i) for i, q in enumerate((210, 244, 280, 310))]; [X(norm(bolha()), q, -24, -.3) for q in (224, 266, 300)]; X(gemido(1.5, 52, .8, 4), 236, -20); X(pop(520, 1300), 262, -18); X(ping(1560, 1.1), 337, -13); X(baque(.6, 46, 6), 338, -10)
    X.amb(agua(3.6, 9, (120, 700), .4), 342, 466, -33); [X(ping(940, .5), q, -23, .1) for q in (352, 375, 418)]; X(pop(500, 1250), 357, -16); X(norm(zunido(.4, 500, 1700)), 401, -19, .3); X(pop(560, 1400), 404, -17, .3); X(tinido(1300, .4), 429, -22, -.2)
    [X(madeira(250, .3, i), q, -8, -.1) for i, q in enumerate((474, 486))]; X(pancada(160, .8, .8, 3), 500, -9); X.amb(aplauso(1.9, 4), 502, 546, -21, .15); [X(foto(i), q, -13, p) for i, (q, p) in enumerate(((513, -.5), (515, .7), (517, .5), (520, -.7), (525, -.4), (528, .6), (531, .4), (535, -.6), (541, .7)))]; X(tinido(2300, .5), 514, -14); X(boing(.4, 240), 515, -20); X(brilho_(), 518, -20)
    X.amb(agua(3.8, 11, (200, 1300), .7), 528, 659, -33); [X(madeira(420 + 30 * (i % 3), .2, i), q, -15, -.45) for i, q in enumerate(range(541, 655, 13))]; X(pop(500, 1200), 543, -16); X(assobio_cai(.42, 1500, 500), 578, -23, -.2); X(assobio_cai(.42, 1700, 560), 594, -23); X(baque(.5, 62, 2), 591, -7, -.2); X(boing(.45, 160), 592, -16, -.2); X(baque(.5, 54, 3), 607, -6); X(boing(.45, 140), 608, -15); X(madeira(640, .25, 5), 632, -4, -.3); X(clique(.12, 900, 9000, .008, 4), 632, -8, -.3)
    X.amb(agua(3.8, 13, (200, 1300), .7), 641, 766, -32); [X(pop(520 + 90 * i, 1200 + 150 * i), 654 + 3 * i, -17, -.4) for i in range(3)]; [X(norm(zunido(.32, 500, 1500, i)), 704 + 5 * i, -16, .1 + .2 * i) for i in range(2)]; X(gemido(.35, 900, 1.5, 3), 713, -27, -.3)
    X.amb(agua(2.8, 15, (180, 1500), .7), 748, 835, -31); [X(estalo(300, 1400, .12), q, -10, p) for q, p in ((782, -.3), (791, .1))]; [X(norm(zunido(.5, 500, 2200, i)), q, -17, p) for i, (q, p) in enumerate(((783, -.4), (792, .2)))]; X(pop(460, 1150), 787, -15); [X(pop(420 + 90 * i, 1000 + 120 * i), 795 + 3 * i, -17, -.3 + .3 * i) for i in range(3)]
    X.amb(agua(4.0, 17, (200, 1700), .6), 817, 943, -28); [X(estalo(260, 1500, .13), q, -5, p) for q, p in ((834, -.2), (842, .2))]; [X(norm(zunido(.6, 400, 1900, i)), q + 1, -15, p) for i, (q, p) in enumerate(((834, -.2), (842, .2)))]; X.amb(norm(motor(2.6, 30, 3)), 866, 943, -21); X(norm(zunido(.4, 500, 1700)), 886, -18, .3); X(gemido(.8, 150, 1.2, 5), 870, -21, .2); [X(splash(.5, i), q, -22, .4) for i, q in enumerate(range(872, 936, 13))]
    X.amb(agua(2.9, 19, (200, 1900), .6), 925, 1012, -27); X(gemido(1.1, 68, .75, 6, .5), 942, -11, .1); X(splash(.9, 3), 952, -14, .4); X(splash(1.0, 4), 960, -12, -.1); X(splash(1.4, 5), 970, -6, .1); X(explode(1.1, 9), 970, -13); X(splash(1.2, 6), 979, -11, .3); [X(norm(bolha()), q, g, .2) for q, g in ((984, -15), (993, -19))]
    X.amb(agua(3., 21, (300, 1600), .6), 994, 1086, -32); X(pancada(190, .5, .6, 3), 1004, -18); X(aplauso(.8, 6), 1012, -25); [X(norm(bolha()), q, -25, .1) for q in (1022, 1054)]; X(boing(.4, 200), 1064, -20, -.3)
    X.amb(projetor(1.8, 2), 1068, 1118, -23, .1); X(norm(zunido(.8, 1600, 300)), 1110, -15); X(baque(.6, 48, 5), 1130, -9); X.amb(norm(motor(1.7, 18, 5)), 1120, 1175, -25); X(tinido(1500, .7), 1133, -15); X(tinido(1500, .7), 1139, -16); [X(norm(bolha()), q, -21, -.4) for q in (1126, 1150)]
    X.amb(fundo(3.9, 23), 1157, 1274, -21, .3); X(norm(ronco(1., 6)), 1172, -25, -.3); [X(madeira(700 + 14 * i, .10, i), 1207 + i * 3.4, -21, .1) for i in range(12)]; X(tinido(1900, .8), 1249, -14); X(norm(bolha()), 1257, -20, -.4); X.amb(servo(.8, 2), 1250, 1274, -29, .3); X(ping(), 1260, -19, .4)
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', pizz, i + .5, c[1:], .3, .8, g=-16 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g)
    def tenso(b0, b1, AC, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .8, 1., g=-9 + g); t('baixo', baixo, i + .5, c[0], .4, .7, g=-13 + g); m.ac('cordas', arco, i, c[1:], .9, .9, g=-19 + g); t('perc', bumbo, i, None, None, 1., g=-12 + g); t('perc', caixa_, i + .5, None, None, .7, g=-22 + g)
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['C3 E4 G4 C5', 'A2 E4 A4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4']; ESP = ['A2 E4 A4 C5', 'A2 E4 G#4 C5', 'A2 E4 G4 C5', 'A2 D4 F#4 C5']
    tenso(2, 5, MEN, -2.); m.mel('cel', celesta, 2, 'E6:.5 C6:.5 B5:.5 A5:.5 G#5:1', g=-18)
    base(5, 14, MAI, .8, False, 1.); m.mel('sopro', assobio, 5.2, 'E5:1! G5:.5 A5:.5 G5:1 E5:.5 D5:.5 C5:1.5 D5:.5 E5:1! D5:.5 C5:.5 A4:1', oit=0, g=-18, pan=.15, rev=-10)
    for i in range(14, 23): c = ESP[(i - 14) // 2 % 4].split(); t('baixo', baixo, i, c[0], .9, .8, g=-13 + .35 * (i - 14)); m.ac('dedo', pizz, i + .5, c[1:], .3, .7, g=-17)
    m.mel('cel', celesta, 14.2, 'A5:.5 C6:.5 E6:1 D#6:.5 C6:.5 A5:1 A5:.5 C6:.5 F#6:1 E6:.5 C6:.5 G#5:1', g=-18); m.rufo(300, 336, g=-22, pas=3.)
    base(23, 29, ['F2 F4 A4 C5', 'G2 G4 B4 D5', 'E2 E4 G#4 B4'], .9, True, 0.); m.mel('sopro', fagote, 23.5, 'A3:.5! C4:.5 E4:.5 C4:.5 D4:.5! F4:.5 A4:.5 B4:.5 C5:1!', g=-16)
    m.mel('dedo', pizz, 30.6, 'A3:.5 -:.5 E3:.5 -:.5 A3:.5 -:.5', g=-16)
    base(33, 36, ['C3 E4 G4 C5', 'G2 F4 G4 B4'], 1.2, True, 2.); m.mel('sopro', metal_, 33.35, 'G4:.25! C5:.25 E5:.5! G5:1! E5:.25 G5:.65!', g=-14); m.prato(500, 1.2, .2, -17)
    base(36, 43, MAI, 1., True, 1.); m.mel('sopro', assobio, 36, 'G5:.5! E5:.5 C5:.5 E5:.5 G5:.5! A5:.5 G5:1 F5:.5! D5:.5 B4:.5 D5:.5 G5:1!', g=-18, pan=.15, rev=-10)
    base(43, 45, ['C3 E4 G4 C5'], .8, False, 0.); m.mel('cel', celesta, 43.6, 'G5:.25 C6:.25 E6:.25 G6:.75', g=-17); base(45, 48, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], 1.1, True, .5); m.mel('sopro', fagote, 45, 'A3:.5! G#3:.5 A3:.5 C4:.5 B3:.5! A3:.5', g=-15)
    base(51, 55, ['D2 F4 A4 D5', 'E2 E4 G#4 B4'], .9, False, .5); m.mel('sopro', fagote, 51, 'D4:.5! F4:.5 A4:.5 F4:.5 E4:.5! G#4:.5 B4:.75', g=-16)
    base(55, 62, ['F2 F4 A4 C5', 'G2 G4 B4 D5', 'C3 E4 G4 C5', 'G2 F4 G4 B4'], 1.1, True, 1.); m.mel('sopro', assobio, 57.6, 'C5:.5! E5:.5 G5:.5 E5:.5 A5:.5! G5:.5 E5:.5 G5:.75', g=-18, pan=.15, rev=-10)
    tenso(62, 65, MEN, .5); m.mel('sopro', metal_, 62.4, 'A5:.5! G#5:.5 G5:.5 F#5:.5 F5:.5! E5:1.', g=-16, pan=.1); m.mel('sopro', fagote, 65.6, 'E3:.25 D#3:.25 D3:.8!', g=-15)
    base(67, 71, MAI, 1., True, 1.); m.mel('sopro', fagote, 67.2, 'C4:.5! E4:.5 G4:.5 E4:.5 A4:.5! G4:.5 E4:.5 C4:.5', g=-16)
    tenso(72, 74, ESP, -1.); base(74, 78, ESP, 1.2, True, 1.5); m.mel('sopro', metal_, 74.4, 'A4:.25! C5:.25 E5:.5! D#5:.5 E5:.5 G#5:1.2!', g=-16, pan=.1)
    for i in range(78, 85): c = ESP[(i - 78) // 2 % 4].split(); t('baixo', baixo, i, c[0], .9, .7, g=-14 + .4 * (i - 78))
    m.mel('cel', celesta, 78.1, 'A5:1 C6:.5 E6:.5 D#6:1 C6:.5 A5:.5 G5:.5 C6:.5 E6:1 F#6:.5', g=-17); m.ac('cordas', arco, 82, 'A3 E4 A4', 2.6, .8, g=-20)
    m.mudo = [(0, 26), (432, 459), (722, 759)]
    return m
