# som/cena.py : sound of the escalator that eats shoes. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((97, 7, .6), (1120, 8, .6), (1156, 8, .6), (1601, 9, .7))
CAM = -15
def anda_e(d, sem=0):
    """escalator: soft motor hum with the click of the steps"""
    t = T(d); y = norm(pf(branco(d, sem), 60, 420) + .5 * np.sin(2 * np.pi * 50 * t) + .3 * np.sin(2 * np.pi * 100 * t)); k = np.exp(-((t * 1.02) % 1.) / .03); return norm(y * .8 + .35 * k * pf(branco(d, sem + 1), 700, 3200))
def cerda(d=.22, sem=0, v=1.): t = T(d); return norm(pf(branco(d, sem), 1800, 8200) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .8)
def morde(sem=0): return norm(corta_(sem)[:n(.45)] + .9 * baque(.45, 60, sem)[:n(.45)] + .6 * norm(crepita(.45, 160, sem + 2, .12, 700, 5200))[:n(.45)])
def suga(d=.7, f0=420, f1=1900):
    """spaghetti slurp"""
    t = T(d); f = f0 * (f1 / f0) ** (t / d) * (1 + .06 * np.sin(2 * np.pi * 27 * t)); return norm(.7 * np.sin(2 * np.pi * np.cumsum(f) / SR) * (.6 + .4 * np.sin(2 * np.pi * 27 * t)) + .8 * pf(branco(d, 5), 900, 5200) * (.5 + .5 * np.sin(2 * np.pi * 27 * t))) * np.minimum(1, t / .04) * np.clip((d - t) / .05, 0, 1)
def gole(d=.4): t = T(d); f = np.interp(t, [0, .10, .18, d], [420, 170, 90, 210]); return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, t / .01) * np.clip((d - t) / .12, 0, 1) + .3 * pf(branco(d, 3), 200, 900) * np.exp(-t / .1))
def rasga(d=.55, sem=4): t = T(d); return norm(crepita(d, 420, sem, .5, 900, 9000) + .8 * pf(branco(d, sem), 1400, 9000) * (.4 + .6 * (np.sin(2 * np.pi * (38 + 40 * t) * t) > 0)) * np.clip((d - t) / .1, 0, 1))
def para(d=1.0): t = T(d); f = 190 * np.exp(-t / .35) + 24; return norm((np.sin(2 * np.pi * np.cumsum(f) / SR) + .5 * pf(branco(d, 8), 80, 700)) * np.exp(-t / .4))
def ding(f=1318., d=1.2): t = T(d); return norm((np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.0 * t) * np.exp(-t / .2) + .25 * np.sin(2 * np.pi * f * 3.01 * t) * np.exp(-t / .1)) * np.exp(-t / .38) * np.minimum(1, t / .002))
def caixa_reg(d=.9):
    y = np.zeros(n(d)); a = ding(2093, .8); y[n(.09):n(.09) + len(a)] += a[:len(y) - n(.09)]; b = moeda(.6, 2700, 2); y[:len(b)] += .8 * b; return norm(y)
# the effects were written on the frames of the first, faster voice; TEMPO moves them scene by scene to the calm voice of the new rules
TEMPO = {'A1': [(0, 0), (59, 97), (66, 104), (75, 117), (84, 126)], 'B1': [(66, 108), (75, 117), (92, 133), (108, 147), (121, 160), (130, 169)], 'C1': [(112, 151), (121, 160), (150, 184), (172, 205), (179, 212), (188, 221)], 'C2': [(170, 203), (179, 212), (209, 224), (250, 252), (259, 261)], 'D1': [(241, 243), (250, 252), (259, 273), (286, 300), (311, 336), (328, 358), (337, 367)], 'E1': [(319, 349), (328, 358), (352, 390), (384, 418), (396, 449), (430, 476), (439, 485)], 'E2': [(421, 467), (430, 479), (462, 512), (470, 522), (479, 531)], 'F1': [(461, 513), (470, 522), (474, 540), (482, 583), (500, 597), (512, 604), (521, 613)], 'F2': [(503, 595), (512, 604), (556, 640), (566, 650)], 'G1': [(547, 631), (556, 640), (574, 681), (580, 691), (608, 717), (617, 726)], 'G2': [(599, 708), (608, 717), (660, 784), (669, 793)], 'H1': [(651, 775), (660, 784), (689, 824), (698, 833)], 'H2': [(680, 815), (689, 824), (699, 842), (712, 873), (736, 897), (745, 906)], 'I1': [(727, 888), (736, 897), (772, 951), (784, 976), (791, 986), (800, 995)], 'I2': [(782, 977), (791, 986), (800, 996), (826, 1026), (838, 1043), (850, 1060), (859, 1069)], 'J1': [(841, 1051), (850, 1060), (852, 1070), (864, 1088), (878, 1100), (887, 1109)], 'J2': [(869, 1091), (878, 1100), (889, 1117), (892, 1120), (906, 1136), (915, 1145)], 'J3': [(897, 1127), (906, 1136), (923, 1156), (939, 1181), (948, 1190)], 'K1': [(930, 1172), (939, 1181), (957, 1206), (967, 1218), (989, 1244), (1008, 1260), (1017, 1269)], 'K2': [(999, 1251), (1008, 1260), (1023, 1280), (1045, 1295), (1054, 1304)], 'L2': [(1060, 1286), (1069, 1295), (1098, 1335), (1114, 1352), (1118, 1356), (1142, 1388), (1151, 1397)], 'L1': [(1036, 1379), (1045, 1388), (1069, 1432), (1078, 1441)], 'L3': [(1133, 1423), (1142, 1432), (1177, 1453), (1192, 1467), (1205, 1478), (1221, 1492), (1230, 1501)], 'M1': [(1212, 1483), (1221, 1492), (1257, 1545), (1275, 1565), (1284, 1574)], 'N1': [(1266, 1556), (1275, 1565), (1286, 1582), (1301, 1599), (1303, 1601), (1318, 1616), (1328, 1636), (1337, 1645)], 'N2': [(1319, 1627), (1328, 1636), (1349, 1647), (1358, 1675), (1368, 1690), (1377, 1699)], 'P1': [(1359, 1681), (1368, 1690), (1387, 1709), (1409, 1738), (1424, 1757), (1433, 1766)], 'O1': [(1415, 1748), (1424, 1760), (1448, 1786), (1468, 1806), (1477, 1815)], 'Q1': [(1459, 1797), (1468, 1806), (1482, 1837), (1500, 1853), (1530, 1888), (1553, 1911), (1560, 1918), (1580, 1938)]}
CENAS = [('A1', 0), ('B1', 75), ('C1', 121), ('C2', 179), ('D1', 250), ('E1', 328), ('E2', 430), ('F1', 470), ('F2', 512), ('G1', 556), ('G2', 608), ('H1', 660), ('H2', 689), ('I1', 736), ('I2', 791), ('J1', 850), ('J2', 878), ('J3', 906), ('K1', 939), ('K2', 1008), ('L1', 1045), ('L2', 1069), ('L3', 1142), ('M1', 1221), ('N1', 1275), ('N2', 1328), ('P1', 1368), ('O1', 1424), ('Q1', 1468)]
def novo_q(q):
    c = [k for k, a in CENAS if a <= max(q, 0)][-1]; P = TEMPO[c]; return float(np.interp(q, [a for a, _ in P], [b for _, b in P]))
class _Relogio:
    def __init__(s, X): s.X = X
    def __call__(s, x, q, *a, **k): s.X(x, novo_q(q), *a, **k)
    def amb(s, x, q0, q1, g, fa=.3):
        a, b = novo_q(q0), novo_q(q1); m = n((b - a) / 30.) + 1; r = m // len(x) + 1; s.X.amb(np.concatenate([x] * r)[:m] if r > 1 else x, a, b, g, fa)
def efeitos(X): _efeitos(_Relogio(X))
def _efeitos(X):
    X.amb(anda_e(6., 1), 0, 119, -31); [X(gemido(.35, 170 + 20 * i, 1.2, i), q, -25, .2) for i, q in enumerate((9, 31))]; X(brilho_(('E6', 'G6', 'C7')), 18, -22, .3); X(morde(2), 59, -6, .2); X(baque(.5, 46, 2), 59, -9, .2); X(gole(.35), 66, -11, .2)
    [X(passo(i, 200), q, -19, -.3) for i, q in enumerate((76, 82, 88))]; X(norm(papel(.2, 3)), 92, -28); X(ding(1760, .8), 108, -13); X(pop(500, 1300), 108, -17)
    X.amb(anda_e(4.6, 3), 112, 252, -32); [X(cerda(.16, i), 121 + round(i * 3.31), -17 + (i % 2), .15) for i in range(17)]; [X(estalo(300 + 40 * i, 200, .05), q, -27, .2) for i, q in enumerate((130, 139, 148, 158))]; X(brilho_(), 158, -17, .1)
    X(norm(zunido(.5, 500, 1700)), 178, -20); [X(passo(i, 180), q, -20, 0) for i, q in enumerate((206, 214, 222, 230, 238))]; X(brilho_(('G5', 'C6', 'E6', 'G6', 'C7')), 228, -15); X(ding(1568, .9), 209, -16)
    X.amb(norm(gente_(3.2, 9, 4)), 246, 330, -37); X(norm(zunido(.4, 1400, 400)), 247, -20, -.3); X(madeira(230, .35, 2), 259, -9, -.3); X(baque(.3, 90, 3), 259, -13, -.3); X(gemido(.4, 260, 1.1, 6), 264, -25, -.3); X(caixa_reg(), 310, -11)
    X.amb(norm(vento(4.9, 6, (200, 700))), 326, 470, -37); X(pop(360, 900), 384, -14); X(moeda(.6, 1900, 3), 384, -19); [X(norm(zunido(.25, 300, 700)), q, -28) for q in (396, 405, 414, 423)]; X(madeira(180, .3, 4), 352, -22, -.2)
    X(risada(1.0, 3, 175), 478, -20, .3); X(risada(.9, 5, 260), 486, -22, .5); X.amb(norm(gente_(3.4, 18, 7)), 466, 560, -32); [X(passo(i, 170 + 20 * (i % 3)), q, -21, -.5 + .1 * (i % 9)) for i, q in enumerate(range(504, 552, 3))]; X(caixa_reg(), 530, -18, .4)
    X.amb(anda_e(1.9, 7), 552, 610, -33); [X(cerda(.17, 30 + i), 556 + round(i * 3.0), -17 + (i % 2), .15) for i in range(17)]; X(norm(zunido(.3, 500, 1700)), 574, -20); [X(tinido(1700, .15, i), q, -26) for i, q in enumerate((588, 594))]; X(brilho_(('E6', 'G6')), 594, -20)
    for i in range(5): X.X(baque(.35, 58, i), 720 + 15 * i, -12, 0); X.X(norm(clique(.5, 3000, 14000, .10, i) + .6 * tinido(3400, .5, i)), 727.5 + 15 * i, -19, .3)
    X.amb(norm(gente_(1.9, 22, 9)), 606, 662, -34); X(caixa_reg(), 677, -14); [X(moeda(.5, 2600 + 130 * (i % 4), i), 652 + i * 4, -23, .4 * (-1) ** i) for i in range(8)]; X(risada(.8, 8, 190), 664, -22)
    # the lace: almost silence
    X.amb(anda_e(4.2, 11), 684, 852, -30); X(norm(papel(.18, 6)), 700, -24, .2); X(estalo(500, 900, .05), 705, -20, .2); X(norm(zunido(.6, 900, 300)), 712, -25, .2); X(boing(.35, 320), 724, -25, .2)
    [X(cerda(.14, 60 + i), q, -23, .2) for i, q in enumerate((744, 753, 762))]; X(norm(zunido(.5, 700, 260)), 770, -21, .2); X(estalo(200, 700, .10), 784, -10, .2); X(baque(.4, 60, 9), 784, -15, .2)
    [X(gemido(.6, 110 + 22 * i, 1.35, i, .8), q, -20 + i, .3) for i, q in enumerate((800, 816, 831))]; X(estalo(700, 250, .12), 836, -12); X(norm(espanto(.5, 3, 3)), 840, -21)
    X.amb(anda_e(3.4, 13), 848, 942, -27); X(suga(.75), 853, -9, .2); [X(gemido(.3, 180 + 25 * i, 1.3, i), q, -18, .2) for i, q in enumerate((872, 880))]; X(gole(.45), 889, -6, .2); X(baque(.7, 44, 4), 892, -7, .2); X(morde(6), 890, -13, .2)
    [X(gemido(.3, 210, 1.25, 4 + i), q, -20, .2) for i, q in enumerate((900, 911))]; X(rasga(), 918, -7, .1); X(estalo(160, 1100, .14), 923, -6); X(norm(vento(.6, 3, (300, 1400))), 925, -20)
    X.amb(anda_e(3.1, 17), 936, 1010, -27); X(norm(zunido(.4, 400, 1300)), 957, -17, -.2); X(pop(440, 1200), 967, -15, -.2); X(pancada(170, .7, .8, 3), 989, -12, .3); X(estalo(1200, 2200, .05), 990, -17, .3)
    X.amb(norm(motor(1.9, 17, 3)), 1009, 1044, -24); X.amb(norm(rolar(1.9, 5, (50, 240))), 1009, 1044, -24); [X(gemido(.5, 300, .9, i), q, -27, .3) for i, q in enumerate((1006, 1024))]; X(pancada(120, 1.1, .7, 7), 1023, -11); [X(tinido(900, .3, i), q, -25, -.4) for i, q in enumerate((1010, 1022, 1034))]
    X.amb(anda_e(1.0, 19), 1046, 1068, -31); X(cerda(.7, 9), 1048, -20, .2); X(brilho_(('E6', 'B6')), 1052, -24)
    [X(estalo(1500 + 90 * (i % 4), 2300, .03), 1066 + round(i * 1.9), -26, .5 - .02 * i) for i in range(24)]; X(norm(vento(.5, 5, (900, 2600))), 1112, -25); X(boing(.6, 260), 1117, -10); X(norm(espanto(.8, 6, 5)), 1119, -14); X(baque(.4, 70, 5), 1140, -13); X(assobio_cai(.6, 1500, 600, 2), 1120, -21, .3)
    X.amb(anda_e(3.0, 23), 1143, 1220, -32); [X(cerda(.12, 80 + i), q, -17, .2) for i, q in enumerate((1174, 1179, 1184, 1189))]; X(risada(.9, 9, 290), 1179, -15); X(norm(zunido(.3, 500, 1500)), 1192, -18)
    X.amb(anda_e(3.0, 27), 1218, 1303, -31); X.amb(norm(gente_(1.9, 14, 12)), 1218, 1275, -36); [X(cerda(.14, 90 + i), q, -23, -.1) for i, q in enumerate((1228, 1236, 1244, 1252, 1262))]; X(boing(.5, 150), 1257, -19)
    [X(passo(i, 160), q, -17, .3) for i, q in enumerate((1278, 1285, 1292))]; X(norm(zunido(.35, 300, 1500)), 1293, -16); X(estalo(240, 900, .10), 1301, -6); X(pancada(200, .9, .9, 5), 1303, -7); X(para(), 1303, -10); X(baque(.8, 42, 7), 1304, -8)
    X(pop(420, 1200), 1349, -13, -.3); X(pop(500, 1400), 1358, -13, .3)
    X.amb(anda_e(2.2, 31), 1366, 1428, -33); [X(norm(zunido(.25, 500, 1200)), q, -21, p) for q, p in ((1376, -.4), (1376, .4))]; X(ding(1318, .9), 1387, -15); X(norm(papel(.25, 12)), 1400, -19); X(ding(1760, .9), 1409, -14)
    X.amb(norm(vento(1.8, 9, (200, 700))), 1424, 1470, -38); X(madeira(200, .3, 6), 1427, -20); X(caixa_reg(), 1448, -12)
    X.amb(norm(gente_(3.0, 9, 15)), 1468, 1545, -37); X(boing(.4, 170), 1482, -24, -.3); X(norm(zunido(.9, 260, 1500)), 1530, -19); X(brilho_(('C6', 'E6', 'G6')), 1544, -22)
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
    def marcha_(b0, b1, AC, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .5, 1., g=-9 + g); m.ac('sopro', metal_, i + .5, c[1:], .25, .8, g=-18 + g); t('perc', bumbo, i, None, None, 1., g=-10 + g); [t('perc', caixa_, i + u, None, None, .8, g=-19 + g) for u in (.5, .75)]
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['C3 E4 G4 C5', 'A2 E4 A4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4']
    m.mel('cel', celesta, 2., 'E6:.5 G6:.5 C7:.5', g=-19); furtivo(2, 6, ['C3 E4 G4 C5', 'A2 E4 A4 C5'], .0); m.mel('cordas', arco, 6.5, 'A2+D#4+A4:1.', g=-17)
    furtivo(8, 11, ['C3 E4 G4 C5'], .4); m.mel('sopro', fagote, 8.2, 'C4:.5! E4:.5 G4:.5 E4:.5 C4:.5', g=-16)
    base(11, 24, MAI, .9, True, .2); m.mel('sopro', assobio, 11, 'G5:.5! E5:.5 G5:.5 A5:.5 G5:1! E5:.5 C5:.5 D5:.5! E5:.5 F5:.5 D5:.5 E5:1! G5:.5 C6:.5 E5:.5! G5:.5 C6:.5 B5:.5 A5:1! G5:.5 F5:.5 G5:1!', g=-18, pan=.15, rev=-10)
    furtivo(24, 35, ['A2 E4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4'], .4); m.mel('sopro', fagote, 24.2, 'A3:1! E4:.5 C4:.5 A3:1! -:1 D4:1! F4:.5 D4:.5 E4:1! -:1 A3:1!', g=-16)
    base(35, 47, MAI, 1., True, .4); m.mel('sopro', assobio, 35.4, 'G5:.5! A5:.5 G5:.5 E5:.5 C5:.5! D5:.5 E5:.5 G5:.5 A5:.5! G5:.5 F5:.5 E5:.5 D5:.5! E5:.5 F5:.5 G5:.5 E5:1! G5:.5 A5:.5 G5:.5! E5:.5 C5:1!', g=-18, pan=.15, rev=-10)
    marcha_(48, 55, ['C3 E4 G4 C5', 'G2 F4 G4 B4'], 1.2); m.mel('sopro', metal_, 48, 'G4:.5! C5:.5 E5:.5 G5:.5 E5:.5! C5:.5 D5:.5 B4:.5 C5:1! E5:.5 G5:.5 C5:1!', g=-13, pan=.1)
    m.mel('cel', celesta, 58.2, 'E6:.5! D#6:.5', g=-20)
    furtivo(60, 66, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .2); m.mel('dedo', pizz, 60.3, 'A4:.5! -:.5 G#4:.5! -:.5 G4:.5! -:.5 F#4:.5! -:.5 F4:.5! -:.5 E4:.5!', g=-16)
    for i in range(66, 70): c = MEN[(i - 66) // 2 % 4].split(); t('baixo', baixo, i, c[0], .8, .8, g=-12 + (i - 66) * .7); t('perc', timpano, i, mid(c[0]), None, .7 + .06 * (i - 66), g=-15); m.ac('cordas', arco, i, c[1:], .9, .8, g=-21 + (i - 66) * .8)
    tenso(71, 78, MEN, .6); m.mel('sopro', metal_, 71, 'E5:.5! C5:.5 A4:.5 F5:.5! E5:.5 D5:.5 D5:.5! F5:.5 A5:.5 G#5:.5! E5:.5 A5:.5!', g=-16, pan=.1); m.rufo(1112, 1155, g=-20, pas=3.2)
    furtivo(79, 87, ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4'], .4); m.mel('cel', celesta, 79.6, 'E6:.5! C6:.5 A5:.5 -:.5 F6:.5! C6:.5 A5:.5 -:.5 D6:.5! A5:.5 F5:.5 -:.5 E6:.5! B5:.5', g=-19)
    furtivo(87, 90, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .2); m.mel('dedo', pizz, 87.4, 'A4:.25! B4:.25 C5:.25 B4:.25 A4:.25! B4:.25 C5:.25 D5:.25 E5:.25! F5:.25 G#5:.25', g=-16)
    base(93, 99, MAI, .9, True, .2); m.mel('sopro', assobio, 93.2, 'C6:.5! B5:.5 A5:.5 G5:.5 A5:.5! C6:.5 D6:.5 E6:.5 C6:1!', g=-18, pan=.15, rev=-10)
    m.mel('sopro', fagote, 100, 'A3:.5! G#3:.5 G3:.5 F#3:.5 F3:1! E3:1!', g=-14); m.mel('cordas', arco, 100, 'A3+C4:1.5 F3+B3:1.5', g=-20)
    m.rufo(1572, 1598, g=-19, pas=2.8)
    base(109, 117, MAI, 1., True, .3); m.mel('sopro', assobio, 109, 'E5:.5! G5:.5 C6:1! B5:.5 A5:.5 G5:1! A5:.5 C6:.5 D6:.5! B5:.5 C6:1! E5:.5 G5:.5', g=-18, pan=.15, rev=-10)
    furtivo(117, 120, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .4); m.mel('sopro', fagote, 117.2, 'E4:.5! C4:.5 A3:.5 E3:.5!', g=-15)
    base(121, 127, ['F2 F4 A4 C5', 'G2 F4 G4 B4'], .8, True, 0.); m.mel('sopro', assobio, 121.2, 'A5:.5! G5:.5 F5:.5 G5:.5 A5:.5! B5:.5 C6:.5 D6:.5 E6:1.5!', g=-18, pan=.15, rev=-10)
    m.mudo = [(0, 28), (826, 872), (976, 986), (1144, 1160), (1601, 1636), (1757, 1806), (1902, 1920)]
    return m
