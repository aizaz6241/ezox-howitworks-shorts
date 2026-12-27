# som/cena.py : sound of the truck without brakes. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((990, 8, .6), (1046, 9, .8), (1416, 6, .4), (1818, 6, .4))
CAM = -15
def camin(d, sem=0, k=1.): t = T(d); f = 31 * k; ph = np.cumsum(f * (1 + .03 * np.sin(2 * np.pi * .7 * t))) / SR; return norm(np.sin(2 * np.pi * ph) + .7 * np.sin(4 * np.pi * ph) + .5 * np.sin(6 * np.pi * ph + 1) + .5 * pf(branco(d, sem), 80, 420) + .25 * pf(branco(d, sem + 1), 700, 2600))
def buzina(d=.8, f=233.): t = T(d); x = sum(np.sign(np.sin(2 * np.pi * f * r * t)) * a for r, a in ((1, .5), (1.26, .45), (1.5, .4))); return norm(pf(x, 180, 2600) * np.minimum(1, t / .03) * np.clip((d - t) / .12, 0, 1))
def sirene(d, sem=0): t = T(d); f = 720 + 330 * np.sin(2 * np.pi * 1.35 * t - 1.2); p = 2 * np.pi * np.cumsum(f) / SR; return norm(np.sin(p) + .35 * np.sin(2 * p) + .2 * np.sin(3 * p))
def mu(d=.8): t = T(d); f = 150 + 34 * np.sin(np.pi * np.clip(t / d, 0, 1)) - 26 * t; p = 2 * np.pi * np.cumsum(f) / SR; return norm((np.sin(p) + .6 * np.sin(2 * p) + .45 * np.sin(3 * p) + .3 * np.sin(4 * p) + .2 * np.sin(5 * p)) * np.minimum(1, t / .10) * np.clip((d - t) / .30, 0, 1))
def pedras_s(d, sem=0, dens=160, f=(700, 5200)): return norm(crepita(d, dens, sem, 9., *f) + .8 * pf(branco(d, sem + 3), 160, 900))
def clique_p(sem=0): r = np.random.default_rng(sem); return norm(madeira(r.uniform(900, 1700), .12, sem) + .6 * clique(.12, 1500, 7000, .004, sem))
def raspa(d=.6, sem=0): t = T(d); return norm((crepita(d, 220, sem, 9., 1200, 6000) + .8 * pf(branco(d, sem), 900, 3800)) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .8)
def lingua(d=.55): t = T(d); f = 420 + 160 * np.minimum(1, t / .12) + 12 * np.sin(2 * np.pi * 34 * t); return norm(pf(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)), 350, 3800) * np.minimum(1, t / .02) * np.clip((d - t) / .08, 0, 1))      # party blower
def onda(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 220, 2400) * (.35 + .65 * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2))
def chia(d, f=1500, sem=0): t = T(d); return norm(pf(branco(d, sem), f, f * 1.25, 3) + .7 * np.sin(2 * np.pi * np.cumsum(f * 1.12 * (1 + .012 * np.sin(2 * np.pi * 7 * t))) / SR)) * np.minimum(1, t / .05) * np.clip((d - t) / .15, 0, 1)
def radio(d, sem=0): t = T(d); return norm(crepita(d, 90, sem, 9., 900, 4200) + .8 * pf(branco(d, sem + 1), 1200, 3000) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 3.1 * t))))
def efeitos(X):
    X.amb(camin(6.4, 1), 0, 180, -30, .25); X.amb(vento(6., 2, (300, 1000)), 0, 180, -31, .3); X(chia(.9, 1650, 3), 124, -25, .3); X(buzina(.55), 150, -20)
    X.amb(gente_(3.6, 10, 4), 176, 284, -33, .4); X(lingua(.5), 230, -17, .4); X(pop(500, 1300), 230, -15); X(brilho_(('C6', 'E6', 'G6')), 238, -18); X.amb(viva(1.3, 3, 12), 228, 268, -24, .1)
    X.amb(camin(3.4, 5, 1.08), 276, 374, -28, .2); [X(baque(.35, 82, i), q, -11, -.2) for i, q in enumerate((292, 308, 324, 340))]; [X(tinido(900 - 60 * i, .3, i), q, -20, -.2) for i, q in enumerate((292, 308, 324, 340))]; X.amb(vapor(2.2, 4, .2, 1.4), 312, 374, -21, .2); X.amb(crepita(2., 120, 5, 9., 2500, 9000), 314, 372, -26, .2)
    X.amb(camin(5.6, 7), 370, 534, -30, .2); X.amb(vento(5.4, 9, (400, 1300)), 370, 534, -32, .2); [X(norm(passa(.6, .25, 300, 1500, .8, i)), q, -19, .5) for i, q in enumerate((398, 420))]; X(mu(.8), 401, -13, .4); X.amb(sirene(2.6, 1), 440, 512, -23, .15); X(clique(.12, 900, 5000, .01, 4), 454, -18, .4); X(norm(pf(branco(.35, 8), 900, 2600)) * .8, 456, -24, .4); X(norm(papel(.3, 7)), 497, -26)
    X.amb(camin(4., 11, 1.12), 534, 652, -28, .2); X.amb(vento(4., 12, (400, 1500)), 534, 652, -29, .5); X(chia(1.0, 1400, 6), 592, -23); X(buzina(.7, 233), 634, -17)
    X.amb(norm(passa(3.9, 2.4, 160, 900, 1., 14)), 654, 770, -21, .4); X.amb(vento(3.4, 15, (260, 800)), 680, 790, -28, .5); [X(assobio_cai(.22, 2500, 1700, i, 3), q, -27, .4 * (-1) ** i) for i, q in enumerate((724, 738))]; X(tinido(1250, .8, 5), 752, -20, .2)
    [X(raspa(.72, i), q, -20, .2) for i, q in enumerate((778, 822, 862))]; [X(norm(passa(.45, .22, 200, 1400, .8, i)), q, -20) for i, q in enumerate((789, 805))]; X.amb(camin(3., 17, .8), 806, 884, -30, .4); X.amb(risada(1.5, 3, 150, .17), 826, 872, -20, .05); X(buzina(.3, 262), 870, -22, -.4)
    X.amb(camin(3.4, 19, 1.15), 882, 990, -27, .2); X(norm(zunido(.4, 500, 1500, 3)), 896, -19, -.2); X(boing(.3, 260), 906, -20, -.2); X(chia(1.15, 1250, 9), 924, -17, .1); X(norm(pf(branco(.9, 6), 90, 500)), 930, -18)
    X(raspa(.6, 9), 972, -24, .4); X(explode(1.2, 4), 990, -9); X.amb(pedras_s(2.1, 5, 260), 990, 1050, -11, .05); X.amb(norm(rolar(2.0, 6, (50, 260))), 990, 1050, -14, .1); X(baque(.8, 46, 5), 1044, -7); X.amb(vapor(1., 8, .05, .5), 1048, 1070, -17, .05); [X(clique_p(i), q, -15 - i, .3 * (-1) ** i) for i, q in enumerate((1048, 1051, 1055, 1060, 1066))]
    X(norm(zunido(.5, 1200, 300, 5)), 1066, -21); [X(clique_p(20 + i), q, -23, .3 * (-1) ** i) for i, q in enumerate((1090, 1104, 1118))]; X(tinido(1700, .5, 6), 1128, -19, .3); X(pop(420, 1100), 1131, -16, .3)
    X.amb(rolar(3.6, 9, (60, 240)), 1172, 1290, -26, .4); [X(clique_p(40 + i), q, -17 - (i % 3) * 2, .5 * (-1) ** i) for i, q in enumerate(range(1192, 1286, 7))]; X.amb(pedras_s(1.7, 12, 120), 1234, 1286, -21, .3)
    X.amb(onda(2., 2), 1284, 1344, -24, .3); [X(tinido(2500, .35, i), q, -19, .1) for i, q in enumerate((1290, 1295))]; X(raspa(.5, 14), 1306, -17); X(boing(.45, 170), 1318, -15); X(gemido(.4, 230, .8, 7), 1326, -24)
    X.amb(vento(3.6, 21, (200, 620)), 1346, 1455, -25, .4); [X(barra(.25, 190 + 20 * i, .5, .06, .8, 5, i), q, -21, .2) for i, q in enumerate((1372, 1386, 1398, 1408))]; X(norm(zunido(.35, 900, 400, 6)), 1405, -22, .2); X(madeira(430, .4, 3), 1416, -9, .2); X(pancada(300, .5, .6, 3, .4), 1416, -14, .2); X(madeira(520, .3, 4), 1424, -14, .2); X(madeira(610, .3, 5), 1431, -19, .2)
    X.amb(camin(1.8, 25), 1462, 1506, -24, .3); X(buzina(.4, 277), 1470, -22, -.3); X(chia(.4, 1700, 12), 1500, -22); X(assobio_cai(.8, 1300, 380, 3), 1521, -17, .2)
    [X(raspa(.7, 30 + i), q, -18, -.1) for i, q in enumerate((1536, 1580))]; [X(clique_p(60 + i), q, -23, .2 * (-1) ** i) for i, q in enumerate(range(1542, 1600, 9))]; [X(assobio_cai(.14, 3100, 3600, i, 3), q, -28, .5) for i, q in enumerate((1548, 1553, 1577, 1582))]
    X.amb(vento(4.6, 27, (200, 600)), 1605, 1746, -30, .5); X.amb(vapor(1.4, 14, .1, .8), 1606, 1650, -31, .1); [X(passo(i, 170), q, -24, .4) for i, q in enumerate((1684, 1692, 1700, 1708))]; X(baque(.6, 50, 8), 1655, -15); [X(clique_p(80 + i), q, -20, -.2) for i, q in enumerate((1664, 1671, 1677))]
    X.amb(viva(2.2, 7, 16), 1746, 1800, -25, .1); X(lingua(.6), 1748, -19, -.4); X.amb(gente_(4., 12, 8), 1750, 1868, -34, .4); X(norm(zunido(.4, 400, 1500, 8)), 1798, -20); X(madeira(240, .4, 9), 1818, -10); X(norm(pf(branco(.3, 4), 200, 1400)) * np.exp(-T(.3) / .06), 1819, -13); X(brilho_(('C6', 'E6', 'G6', 'C7')), 1822, -17); X.amb(viva(1.7, 9, 24), 1820, 1868, -19, .05); X(lingua(.6), 1828, -17, .4); X(aplauso(1.2, 5, 80), 1826, -23)
    X.amb(camin(2.8, 31), 1864, 1944, -30, .3); X.amb(radio(2.1, 3), 1874, 1934, -25, .1); X(clique(.12, 900, 5000, .01, 4), 1874, -17); X(clique(.12, 900, 5000, .01, 5), 1934, -17); X(chia(.35, 1650, 13), 1932, -25)
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', banjo if i % 2 else pizz, i + .5, c[1:], .3, .8, g=-17 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g); t('perc', ganza, i + .25, None, None, .4, g=-27 + g)
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2); t('perc', ganza, i + .5, None, None, .5, g=-27 + g)
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['C3 E4 G4 C5', 'A2 E4 A4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4']
    base(2, 11, MEN, .9, True, -1.); m.mel('sopro', fagote, 2.2, 'A3:.5! C4:.5 E4:.5 D4:.5 C4:.5 B3:.5 A3:1! F4:.5! E4:.5 D4:.5 C4:.5 B3:1!', g=-18)
    m.mel('cel', celesta, 11.6, 'G5:.5! C6:.5 E6:.5 G6:.5 F6:.5! E6:.5 D6:.5 G5:.5 C6:1.5!', g=-18); m.mel('cordas', arco, 11.6, 'C4+E4+G4:3 F4+A4:2 G4+B4:1.5', g=-22)
    base(19, 35, MEN, 1., True, -.4); m.mel('sopro', fagote, 25, 'A3:.5! B3:.5 C4:.5 E4:.5 D4:.5! F4:.5 E4:1! A4:.5! G#4:.5 E4:1! C4:.5! B3:.5 A3:1!', g=-17)
    m.mel('cordas', arco, 36, 'A3+E4:1.8 A3+F4:1.8 G#3+E4:2.6 A3+C4+E4:1.6', g=-19, trem=.5); [t('perc', bumbo, b, None, None, .8, g=-14) for b in (36, 37, 38, 39, 40, 41, 42)]
    furtivo(44, 51, ['A2 E4 A4 C5', 'D2 F4 A4 D5'], .3); m.mel('sopro', assobio, 44.3, 'E5:.5! A5:.5 G5:.5 E5:.5 D5:.5! F5:.5 E5:1! C5:.5! D5:.5 B4:1.5!', g=-20, rev=-9)
    furtivo(52, 58, MAI, .2); m.mel('sopro', fagote, 52.2, 'C4:.5! E4:.5 G4:.5 E4:.5 A3:.5! C4:.5 E4:1! D4:.5! F4:.5 E4:.5 C4:1!', g=-17)
    base(59, 65, MEN, 1., True, .4); m.rufo(925, 988, g=-19, pas=3.)
    furtivo(71, 78, MAI, -.2); m.mel('cel', celesta, 71.4, 'E6:.5! C6:.5 A5:1 F5:.5! A5:.5 C6:1 E6:.5! D6:.5 B5:1.5!', g=-20)
    base(78, 86, MAI, .75, True, -1.2); m.mel('sopro', assobio, 78.3, 'G5:.5! E5:.5 G5:.5 A5:.5 G5:1! E5:1 F5:.5! A5:.5 G5:.5 F5:.5 E5:1!', g=-20, rev=-10)
    m.mel('dedo', pizz, 86.4, 'C5:.5! E5:.5 G5:.5 C6:.7!', g=-15); m.mel('cordas', arco, 90, 'A3+C4:3 F3+C4:2.4', g=-22); m.mel('cel', celesta, 90.6, 'A5:.5 E5:.5 C5:.5 A4:1', g=-22)
    base(97, 100, MEN, .8, True, 0.); m.mel('sopro', metal_, 102.6, 'C5:.5! E5:.5 G5:1! E5:.5! G5:.5 C6:1.5!', g=-18); base(102, 107, MAI, .8, True, -.4)
    m.mel('sopro', fagote, 107.6, 'E4:1! D#4:1 D4:1 C#4:2!', g=-19); m.mel('cordas', arco, 107.6, 'A3:3 G3:2.5', g=-24)
    base(117, 124, MAI, .9, True, .2); m.mel('sopro', assobio, 117.2, 'E5:.5! G5:.5 C6:.5! B5:.5 A5:.5! F5:.5 A5:.5 G5:.5 E5:.5! G5:.5 C6:1!', g=-19, rev=-10); m.mel('cel', celesta, 121.4, 'C6:.5 E6:.5 G6:.5 C7:1', g=-18)
    m.mel('cordas', arco, 125, 'C4+G4:2 B3+G4:2.4', g=-21); m.mel('cel', celesta, 125, 'G5:.5 E5:.5 G5:.5 B5:1', g=-21)
    m.mudo = [(0, 26), (528, 540), (986, 1064), (1452, 1458), (1500, 1536), (1700, 1750), (1934, 1944)]
    return m
