# som/cena.py : sound of the sinking car. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((60, 6, .3), (239, 8, .7), (276, 4, .4), (288, 4, .4), (301, 4, .4), (316, 4, .4), (866, 5, .3), (888, 5, .3), (918, 4, .3), (946, 4, .3), (1213, 5, .4), (1295, 8, .6), (1518, 8, .6))
CAM = -15
def agua(d, sem=0, f=(160, 2400), m=.5): t = T(d); return norm(pf(branco(d, sem), *f) * (1 - m + m * np.sin(2 * np.pi * t / 2.3 + sem) ** 2))
def fundo(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 35, 190) * (.7 + .3 * np.sin(2 * np.pi * t * .4)) + .25 * np.sin(2 * np.pi * 55 * t) + .16 * np.sin(2 * np.pi * 82.5 * t + np.sin(t * 1.3)))
def splash(d=1.0, sem=0): t = T(d); return norm(pf(branco(d, sem), 300, 7000) * np.minimum(1, t / .012) * np.exp(-t / .22) + .8 * np.sin(2 * np.pi * np.cumsum(70 + 160 * np.exp(-t / .05)) / SR) * np.exp(-t / .12))
def passarinho(sem=0): d = .32; t = T(d); f = 3200 + 700 * np.sin(2 * np.pi * (9 + sem) * t) - 900 * t; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .12) * np.minimum(1, t / .01)
def bolha(d=.7): t = T(d); y = np.zeros_like(t); [y.__setitem__(slice(i, i + n(.09)), y[i:i + n(.09)] + (np.sin(2 * np.pi * np.cumsum(np.linspace(260 + 90 * k, 620 + 120 * k, n(.09))) / SR) * np.hanning(n(.09)))[:len(y) - i]) for k, i in enumerate((0, n(.14), n(.25), n(.40), n(.50)))]; return y
def tique(sem=0): return norm(clique(.06, 1800, 9000, .004, sem) + .6 * modos(.06, [(1900 + 260 * (sem % 2), 1, .012)], sem))
def aviso(f=(880, 1175)): d = .42; t = T(d); y = np.zeros_like(t); [y.__iadd__(np.where(t >= a, np.sin(2 * np.pi * h * (t - a)) * np.exp(-np.clip(t - a, 0, 9) / .11), 0)) for a, h in ((0, f[0]), (.12, f[1]))]; return norm(y)
def sirene(d): t = T(d); f = 700 + 260 * np.sign(np.sin(2 * np.pi * 1.1 * t)); return norm(pb(np.sin(2 * np.pi * np.cumsum(f) / SR) + .4 * np.sin(4 * np.pi * np.cumsum(f) / SR), 2600))
def buzina(d=.45): t = T(d); return norm(sum(np.sin(2 * np.pi * f * k * t) / k for f in (311., 392.) for k in (1, 2, 3, 4, 5)) * np.minimum(1, t / .02) * np.clip((d - t) / .06, 0, 1))
def porquinho(sem=0): d = .28; t = T(d); f = 210 + 90 * np.sin(2 * np.pi * 14 * t) + 60 * sem; return norm(pf(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) + .5 * branco(d, sem), 250, 1900) * np.sin(np.pi * t / d))
def orgao(m, d=.6, v=1.): t = T(d); f = nota(m); return norm(sum(np.sin(2 * np.pi * f * k * t + k) * a for k, a in ((.5, .5), (1, 1), (2, .6), (3, .3), (4, .25))) * np.minimum(1, t / .03) * np.clip((d - t) / .06, 0, 1)) * v
def pingo(sem=0): return estalo(1100 + sem * 120, 2300, .07)
def efeitos(X):
    X.amb(agua(2.9, 1, (200, 1900), .6), 0, 82, -25, .4); X(norm(bolha()), 22, -23, -.4); X(gemido(1.2, 66, .8, 3), 56, -17, .2); X(splash(.8, 4), 60, -16, -.3); X(pop(500, 1250), 44, -14); X(norm(bolha()), 64, -19, .3)
    X.amb(norm(motor(4.8, 30, 3)), 66, 205, -25); X.amb(norm(rolar(4.6, 2)), 66, 205, -29); [X(passarinho(i), q, -27, p) for i, (q, p) in enumerate(((84, -.6), (112, .5), (126, .7)))]; X(aviso(), 133, -14, .1); X(tinido(1500, .3), 172, -22)
    X(freada(.7, 2), 203, -15, .1); X.amb(norm(motor(1.3, 46, 5)), 198, 236, -19); [X(madeira(230 + 12 * i, .16, i), 214 + i * 2, -16, .2) for i in range(6)]; X(norm(zunido(.7, 500, 1700)), 224, -13, .1); X(assobio_cai(.5, 1500, 600), 225, -21, .1); X(splash(1.5, 5), 239, -4); X(explode(1.2, 3), 239, -11); X(splash(1.1, 6), 243, -10, .4)
    X.amb(agua(3.2, 9, (160, 1500), .6), 246, 348, -24); [X(pancada(130 + 8 * i, .7, .7, i), q, -11, .15) for i, q in enumerate((276, 288, 301, 316, 330))]; [X(gemido(.35, 140, 1.2, i), q - 3, -21, .1) for i, q in enumerate((276, 301, 330))]; [X(norm(zunido(.4, 240, 700, i)), 292 + 4 * i, -15, .5) for i in range(3)]; X(norm(bolha()), 262, -23, -.4)
    X.amb(sirene(3.6), 334, 443, -27, .5); X.amb(norm(motor(3.6, 22, 7)), 334, 443, -28); [X(porquinho(i % 3), q, -15, p) for i, (q, p) in enumerate(((352, .5), (372, .2), (398, -.2), (420, .4)))]; X(buzina(), 400, -17, .1); X(pop(420, 1100), 383, -14); X(baque(.4, 70, 2), 412, -10)
    X.amb(agua(3.9, 11, (200, 1500), .6), 430, 546, -27); X(norm(bolha()), 452, -23, .4); X(pop(460, 1200), 480, -16, -.3); X(norm(bolha()), 520, -22, .3)
    X.amb(agua(5., 13, (140, 1500), .5), 534, 688, -23); X.amb(fundo(5., 14), 560, 688, -25); X(pop(480, 1200), 566, -15, -.3); X.amb(norm(motor(1.8, 26, 9)), 566, 620, -26); X(gemido(1.9, 58, .75, 6, .5), 594, -12, -.1); X(gemido(1.3, 80, .75, 8, .5), 628, -14, .1); [X(norm(bolha()), q, -20, -.3) for q in (606, 640, 664)]; X(norm(passa(1.4, .8, 200, 900, .8, 3)), 632, -18)
    X.amb(agua(4.2, 15, (140, 800), .5), 676, 803, -29); X(brilho_(), 742, -16, .3); X(norm(zunido(.4, 500, 1700)), 744, -20, .3); X(baque(.6, 50, 4), 784, -12)
    X.amb(agua(3.8, 17, (200, 1700), .6), 790, 900, -25); X(estalo(700, 300, .08), 808, -8); X(norm(zunido(.25, 900, 2600)), 809, -14, .2); [X(madeira(520 + 20 * i, .08, i), 824 + 3 * i, -17, .1) for i in range(5)]; [X(pop(520 + 60 * i, 1200 + 120 * i), q, -14, -.4) for i, q in enumerate((814, 836, 860, 886))]; X(norm(zunido(.5, 500, 1900)), 850, -14); X(splash(1.2, 21), 864, -7, -.2); X(norm(zunido(.45, 500, 1900)), 870, -15); X(splash(1.2, 22), 886, -7, .1)
    X.amb(agua(4., 19, (160, 900), .5), 887, 1004, -29); [X(pancada(150 + 6 * i, .7, .7, i + 3), q, -10, .1) for i, q in enumerate((904, 918, 933, 946))]; [X(norm(zunido(.4, 240, 700, i)), 895 + 5 * i, -16, .5) for i in range(3)]; X(norm(zunido(.7, 1800, 500)), 961, -14, .1); X(tinido(2100, .8), 978, -13); X(brilho_(), 979, -18)
    X.amb(norm(vento(3.2, 7, (260, 900))), 992, 1090, -13, .4); [X(madeira(180 + 10 * i, .3, i), q, -12, .1) for i, q in enumerate((1014, 1032, 1049))]; [X(gemido(.6, 170, 1.25, i), q, -19, .1) for i, q in enumerate((1010, 1044))]; X(norm(passa(1.0, .6, 200, 1300, .8, 5)), 1074, -8, .4); X(splash(1.4, 25), 1084, -8, .4); X.amb(fundo(2., 26), 1086, 1138, -19); X(norm(bolha()), 1104, -17, .4); X(norm(bolha()), 1120, -19, .5)
    X.amb(fundo(3.6, 27), 1124, 1232, -17); [X(madeira(330, .09, i), q, -17, .1) for i, q in enumerate(range(1134, 1194, 6))]; [X(norm(bolha()), q, -20, p) for q, p in ((1140, -.3), (1166, .3), (1202, -.2))]; X(estalo(900, 260, .12), 1195, -6); X(tinido(1400, .4), 1196, -11); X(baque(.4, 80, 3), 1213, -10); X(boing(.4, 130), 1214, -17)
    X.amb(agua(3.6, 31, (200, 1500), .7), 1218, 1320, -30); [X(passarinho(i), q, -27, p) for i, (q, p) in enumerate(((1232, -.6), (1256, .6)))]; [X(pingo(i % 4), q, -24, -.2 + .1 * (i % 5)) for i, q in enumerate(range(1228, 1276, 7))]; [X(norm(bolha()), q, g, .3) for q, g in ((1274, -21), (1284, -17), (1294, -9), (1302, -14))]; X(splash(1.2, 33), 1295, -10, .3); X(gemido(.9, 60, .6, 9), 1284, -15, .3)
    [X(norm(passo(i, 170) + .6 * splash(.12, i)), q, -17, .1 * (-1) ** i) for i, q in enumerate(range(1322, 1412, 10))]; [X(pingo(i % 4), q, -22, -.2 + .1 * (i % 5)) for i, q in enumerate(range(1330, 1470, 11))]; X(espanto(.9, 3), 1352, -17); X(norm(splash(.2, 7)), 1382, -18, .2)
    X.amb(norm(cigarra(1.6, 4)), 1408, 1450, -30, .3); [X(norm(zunido(.12, 160, 320, i)), 1437 + 5 * i, -18, .1) for i in range(4)]; X(aviso((988, 1319)), 1460, -10, .1); X(risada(.9, 5), 1494, -24, -.3)
    X.amb(norm(motor(.9, 48, 11)), 1492, 1518, -19); X(norm(zunido(.6, 500, 1700)), 1498, -14); X(splash(1.4, 41), 1517, -6); X(explode(1.0, 7), 1517, -14); X.amb(agua(1.4, 1, (200, 1900), .6), 1520, 1556, -24, .3); X(norm(bolha()), 1538, -21, -.4)
    for a, b, k in ((254, 340, 15), (438, 540, 15), (542, 680, 15), (683, 797, 15)): [X(tique(i), q, -17 if q < 680 else -13, .3 * (-1) ** i) for i, q in enumerate(range(a + 4, b - 4, k))]
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', pizz, i + .5, c[1:], .3, .8, g=-16 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g)
    def tenso(b0, b1, AC, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .8, 1., g=-9 + g); t('baixo', baixo, i + .5, c[0], .4, .7, g=-13 + g); m.ac('cordas', arco, i, c[1:], .9, .9, g=-19 + g); t('perc', bumbo, i, None, None, 1., g=-12 + g); t('perc', caixa_, i + .5, None, None, .7, g=-22 + g)
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['C3 E4 G4 C5', 'A2 E4 A4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4']
    tenso(2, 5, MEN, -1.); base(5, 13, MAI, .9, True, 1.); m.mel('sopro', assobio, 5, 'E5:.5! G5:.5 C6:1 B5:.5 G5:.5 A5:1! G5:.5 E5:.5 F5:.5 A5:.5 G5:1', g=-18, pan=.15, rev=-10)
    m.rufo(200, 238, g=-17, pas=2.6); tenso(17, 22, MEN, 0.); m.mel('sopro', fagote, 17, 'A3:.5! C4:.5 E4:.5 C4:.5 D4:.5! F4:.5 E4:1 A3:.5!', g=-15)
    tenso(23, 29, MEN, 0.); m.mel('sopro', metal_, 23, 'A4:.5! A4:.5 C5:1 B4:.5 A4:.5 F4:1! G#4:1', g=-18, pan=.1)
    base(29, 36, ['A2 E4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4'], .9, True, 0.); m.mel('sopro', fagote, 29, 'E4:.5! D4:.5 C4:.5 B3:.5 A3:.5! C4:.5 B3:.5 G#3:.5 A3:1! E3:1', g=-15)
    tenso(36, 45, MEN, .5); m.mel('sopro', metal_, 37, 'E5:1! C5:.5 A4:.5 F5:1! E5:.5 D5:.5 D5:1! C5:.5 B4:.5 G#4:2!', g=-17, pan=.1); m.rufo(610, 676, g=-21, pas=3.2)
    m.mel('cordas', arco, 45.6, 'A3+E4:2 G#3+E4:2', g=-20); m.mel('cel', celesta, 49.5, 'E6:.5 G#6:.5 B6:1', g=-15)
    tenso(53, 60, MEN, 1.5); m.mel('sopro', metal_, 53.5, 'A4:.5! C5:.5 E5:1! F5:.5! E5:.5 D5:.5 E5:.5 A5:1.5!', g=-14, pan=.1); m.rufo(800, 846, g=-22, pas=3.4)
    base(60, 67, MAI, 1., True, 1.); m.mel('cel', celesta, 64, 'C6:.5! E6:.5 G6:1', g=-14); base(67, 72, ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'E2 E4 G#4 B4'], 1., True, .5); m.mel('sopro', fagote, 67, 'A3:.5! E4:.5 C4:.5 E4:.5 F4:.5! E4:.5 D4:.5 B3:.5', g=-16)
    tenso(73, 81, MEN, .5); m.mel('sopro', metal_, 73, 'A4:1! C5:.5 B4:.5 A4:1! G#4:1 A4:.5 B4:.5 C5:1! B4:1', g=-18, pan=.1)
    base(82, 85, MAI, .8, False, .5); m.mel('sopro', assobio, 82, 'E5:.5! G5:.5 C6:1 A5:.5', g=-19, pan=.15, rev=-10)
    m.mel('sopro', orgao, 88, 'C4+E4+G4:1! F4+A4+C5:.75! F4+A4+C5:.25 F4+A4+C5:2', g=-17, rev=-8); m.mel('sopro', orgao, 92, 'C4+E4:.5! G4+B4:.5 F4+A4:.75', g=-18, rev=-8)
    m.rufo(1498, 1516, g=-18, pas=2.4); tenso(101, 103, MEN, -.5)
    m.mudo = [(0, 26), (786, 797), (1296, 1314), (1404, 1462)]
    return m
