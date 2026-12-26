# som/cena.py : sound of the last page. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((390, 6, .3), (437, 6, .4), (474, 6, .4), (1037, 10, .8))
CAM = -16
def cabine(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 70, 520) + .35 * pf(branco(d, sem + 1), 500, 1800) + .25 * np.sin(2 * np.pi * 92 * t))
def ding(f=1318., d=1.2): t = T(d); return norm((np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.0 * t) * np.exp(-t / .2)) * np.exp(-t / .38) * np.minimum(1, t / .002))
def interruptor(sem=0, f=1500): return norm(clique(.12, 900, 9000, .004, sem) + .6 * estalo(f, f * .5, .08)[:n(.08)].sum() * 0 + .8 * np.pad(estalo(180, 90, .08), (0, n(.12) - n(.08))))
def desliga(d=.7, f0=520): t = T(d); f = f0 * np.exp(-t / .28) + 40; return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .25) + .3 * pf(branco(d, 7), 200, 1800) * np.exp(-t / .08))
def plastico(sem=0): t = T(.4); return norm(madeira(520 + 40 * sem, .4, sem) + .9 * np.sin(2 * np.pi * np.cumsum(880 + 900 * np.exp(-t / .05)) / SR) * np.exp(-t / .10) + .5 * np.sin(2 * np.pi * 1760 * t) * np.exp(-t / .12))
def chuva(d=.25, sem=0): return norm(crepita(d, 260, sem, .12, 2500, 12000))
def mu(d=1.0): t = T(d); f = 150 + 34 * np.sin(np.pi * np.clip(t / d, 0, 1)) - 26 * t; p = 2 * np.pi * np.cumsum(f) / SR; return norm((np.sin(p) + .6 * np.sin(2 * p) + .45 * np.sin(3 * p) + .3 * np.sin(4 * p) + .2 * np.sin(5 * p)) * np.minimum(1, t / .10) * np.clip((d - t) / .30, 0, 1))
def grilo(d, sem=0): t = T(d); return np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 26 * t) > 0) * (np.sin(2 * np.pi * (1.1 + .1 * sem) * t + sem) > .35)
def pneu(d=1.1): t = T(d); return norm(pf(branco(d, 4), 700, 4200) * np.exp(-t / .22) + 1.2 * baque(1.1, 44, 4) + .7 * pf(branco(d, 5), 60, 300) * np.exp(-t / .5))
def efeitos(X):
    X.amb(cabine(6., 1), 0, 900, -34, 1.2); X.amb(cabine(6., 3), 966, 1100, -33, .6)
    for i, q in enumerate((22, 50, 80, 109)): X(desliga(.6, 420 + 70 * i), q, -19 + 2 * i, .3 - .1 * i); X(baque(.35, 64 - 4 * i, i), q, -19 + 2 * i, .2)
    X(norm(papel(.3, 2)), 36, -27, -.1)
    [X(estalo(1100, 1700, .05), q, -18, .1) for q in (162, 170)]; X.amb(chuva(.4, 3), 166, 177, -24, .05); X(explode(.6, 3)[:n(.5)], 176, -17, .1); X(tinido(2100, .5, 2), 177, -20, .1); X(norm(vento(.8, 2, (300, 900))), 186, -30)
    X(norm(zunido(.4, 500, 1500)), 252, -25, -.3); X(tinido(1500, .5, 3), 318, -20, -.3); [X(norm(zunido(.25, 600, 1700, i)), q, -20, -.2) for i, q in enumerate((380, 410, 421, 428))]; X(plastico(0), 390, -11, -.2); X(brilho_(('E6', 'B6')), 391, -22, -.2); X(plastico(1), 437, -10, -.1); X(brilho_(('E6', 'B6')), 438, -22, -.1)
    for i, q in enumerate((474, 501, 527, 549)): X(norm(zunido(.22, 700, 1900, i)), q - 7, -22, -.2); X(plastico(i), q, -10, 0); X(boing(.35, 210 + 20 * i), q + 2, -17, 0)
    for i, q in enumerate((578, 590, 613, 630)): X(plastico(i + 1), q, -13, .2); X(baque(.3, 90, i), q, -15)
    X.amb(desliga(.5, 300), 640, 654, -24); X(norm(zunido(.45, 1700, 500)), 674, -17, .2); X(tinido(1700, .5, 5), 676, -20, .2); X(assobio_cai(.5, 900, 420, 2), 686, -26, -.3)
    [X(pop(360 + 60 * i, 900 + 90 * i), q, -16, p) for i, (q, p) in enumerate(((701, -.4), (710, .1), (718, .5), (726, -.6)))]
    X(estalo(1500, 2300, .05), 775, -14, -.3); X(crepita(.3, 90, 4, .1, 1200, 6000), 797, -18, .1); X(brilho_(('G6',)), 799, -22, .1); X(estalo(1600, 2400, .05), 813, -14, -.5); [X(passo(i, 170), q, -24, .4) for i, q in enumerate((770, 782, 794, 806, 818, 830))]; X(norm(papel(.3, 7)), 861, -17, .4)
    for i, (q, f) in enumerate(((868, 'G5'), (874, 'G5'), (880, 'G5'), (888, 'E6'))): X(brilho_((f,)), q, -17, .4)
    X.amb(norm(motor(3.2, 40, 5)), 886, 984, -27, .4); X.amb(norm(vento(3.4, 9, (200, 900))), 886, 984, -27, .4); X(brilho_(('C6', 'E6', 'G6', 'C7')), 930, -20)
    X(norm(papel(.35, 9)), 1012, -22); X(pneu(), 1037, -5); X(baque(.6, 50, 6), 1050, -11); X.amb(norm(rolar(2.2, 6, (50, 300))), 1038, 1100, -20, .5); X(norm(espanto(.6, 3, 4)), 1040, -20)
    for i, q in enumerate((1078, 1081, 1086, 1091)): X(desliga(.45, 480 - 60 * i), q, -13 - i * .5, .3 * (-1) ** i)
    [X(estalo(700 + 60 * i, 1000, .04), q, -23, .3 * (-1) ** i) for i, q in enumerate((1097, 1100, 1103, 1118, 1142, 1171))]; [X(passo(i, 180), q, -23, .4) for i, q in enumerate(range(1112, 1200, 8))]; X(ding(1046, 1.), 1106, -24); X(boing(.4, 160), 1158, -21)
    X.amb(norm(gente_(1.2, 10, 3)), 1196, 1250, -36, .3); [X(passo(i, 190), q, -20, .1) for i, q in enumerate((1208, 1218, 1228, 1238, 1248, 1258))]; X(gemido(.4, 260, 1.2, 4), 1250, -24); X(pancada(160, .8, .8, 4), 1264, -10); X.amb(grilo(5., 1), 1262, 1372, -36, .4); [X(estalo(700, 1000, .04), q, -24) for q in (1270, 1300, 1312)]; X(brilho_(('A5', 'E6')), 1336, -25); X(mu(), 1348, -8, .3)
    X(norm(passa(1.4, .9, 200, 1400, .8, 6)), 1376, -20); [X(tinido(2400, .12, i), q, -20) for i, q in enumerate((1396, 1405, 1414, 1423))]; X(baque(.6, 48, 3), 1396, -14)
    X.amb(cabine(4., 7), 1428, 1962, -36, .8); [X(estalo(900 + 60 * i, 700, .04), q, -20, -.2) for i, q in enumerate((1460, 1465, 1470, 1475, 1480))]; X(desliga(.9, 360), 1466, -17); [X(pop(500 + 50 * i, 1100), q, -20, -.4 + .15 * i) for i, q in enumerate((1512, 1515, 1518, 1521))]
    [X(brilho_((f,)), q, -17, .3) for q, f in ((1552, 'G5'), (1562, 'G5'), (1572, 'E6'), (1582, 'C6'))]; X(norm(helice(1.6, 7, 3)), 1552, -29)
    X(norm(zunido(.4, 400, 1300)), 1650, -21, -.2); X(norm(zunido(.2, 900, 2200)), 1722, -18, -.2); X(boing(.4, 330), 1727, -15, -.2); X(brilho_(('E6', 'G6', 'C7')), 1730, -18, -.2); X(norm(papel(.4, 11)), 1750, -20, -.2); X(baque(.4, 60, 9), 1819, -15, .1); X(gemido(.5, 220, .7, 6), 1822, -21, .1)
    X(norm(papel(.3, 13)), 1846, -24); X(gole(.35), 1906, -14, -.3); X(interruptor2(), 1922, -13); X(desliga(.6, 440), 1922, -15); X(boing(.35, 340), 1931, -15); X(brilho_(('C6', 'G6')), 1933, -19)
def interruptor2(): return norm(np.pad(estalo(900, 300, .08), (0, n(.04))) + .8 * clique(.12, 900, 9000, .004, 2)[:n(.08) + n(.04)])
def gole(d=.4): t = T(d); f = np.interp(t, [0, .10, .18, d], [420, 170, 90, 210]); return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, t / .01) * np.clip((d - t) / .12, 0, 1) + .3 * pf(branco(d, 3), 200, 900) * np.exp(-t / .1))
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', pizz, i + .5, c[1:], .3, .8, g=-16 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g)
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); (m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2), t('perc', ganza, i + .5, None, None, .5, g=-27 + g))
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['C3 E4 G4 C5', 'A2 E4 A4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4']
    furtivo(2, 7, ['A2 E4 A4 C5', 'D2 F4 A4 D5'], -1.); m.mel('sopro', fagote, 3, 'A3:.5! C4:.5 E4:.5 C4:.5 D4:1!', g=-18)
    furtivo(10, 24, MEN, 0.); m.mel('sopro', fagote, 10, 'A3:.5! C4:.5 E4:1! D4:.5 F4:.5 A4:1! G#4:.5! E4:.5 B3:1!', g=-17); m.mel('cel', celesta, 17, 'E6:.5! C6:.5 A5:1 -:1 F6:.5! D6:.5 B5:1!', g=-20)
    base(24, 38, MAI, .8, True, -.5); m.mel('sopro', assobio, 24.4, 'G5:.5! E5:.5 G5:.5 A5:.5 G5:1! E5:1 F5:.5! A5:.5 G5:.5 F5:.5 E5:1! D5:1 E5:.5! G5:.5 C6:1! B5:1', g=-19, pan=.15, rev=-10)
    furtivo(43, 50, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .2); m.mel('sopro', fagote, 43.2, 'A3:.5! G#3:.5 A3:1! C4:.5! B3:.5 E4:1!', g=-17)
    base(50, 60, ['C3 E4 G4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4'], .9, True, .2); m.mel('cel', celesta, 50.4, 'G5:.5! C6:.5 E6:.5 G6:.5 F6:.5! D6:.5 B5:.5 G5:.5 E6:.5! G6:.5 C7:1!', g=-18); m.mel('sopro', metal_, 57, 'C5:.5! E5:.5 G5:.5 C6:1.2!', g=-18)
    m.mel('cordas', arco, 60, 'C4+G4+E5:2.8 F4+A4+F5:2.', g=-18); m.mel('cel', celesta, 60.3, 'C6:.5 E6:.5 G6:.5 C7:.5 E7:1', g=-19)
    for i in range(65, 69): c = MEN[(i - 65) // 2 % 4].split(); t('baixo', baixo, i, c[0], .8, .8, g=-13 + (i - 65) * .8); m.ac('cordas', arco, i, c[1:], .9, .8, g=-22 + (i - 65))
    furtivo(75, 80, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], -.5); m.mel('sopro', fagote, 75.2, 'A3:.5! G#3:.5 G3:.5 F#3:.5 F3:1!', g=-18)
    m.mel('cel', celesta, 81, 'E6:.5 D6:.5 C6:.5 A5:.5', g=-21); m.mel('cordas', arco, 86, 'A3+C4:2.', g=-22)
    m.rufo(1376, 1428, g=-22, pas=3.); 
    furtivo(96, 103, MAI, 0.); m.mel('cel', celesta, 96.3, 'G5:.5! C6:.5 E6:.5 D6:.5 C6:.5! A5:.5 G5:1!', g=-19)
    m.mel('cel', celesta, 103.6, 'E6:.33! D6:.33 C6:.33 D6:.33 E6:.33', g=-17)
    furtivo(107, 114, ['F2 F4 A4 C5', 'G2 F4 G4 B4', 'C3 E4 G4 C5'], .2); m.mel('sopro', assobio, 107.4, 'A5:.5! C6:.5 B5:.5 G5:.5 E5:1!', g=-20, pan=.15, rev=-10)
    m.mel('cordas', arco, 115.4, 'E4+A4:1.4 D#4+A4:1.6', g=-19)
    base(123, 128, ['C3 E4 G4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4'], .9, True, .2); m.mel('sopro', assobio, 123.2, 'E5:.5! G5:.5 C6:.5! B5:.5 A5:.5! F5:.5 D5:.5 G5:.5', g=-19, pan=.15, rev=-10); m.mel('dedo', pizz, 129.2, 'C5:.5! G4:.5 C4:.7!', g=-13)
    m.mudo = [(0, 26), (128, 146), (452, 460), (572, 642), (1012, 1108), (1262, 1300), (1794, 1838)]
    return m
