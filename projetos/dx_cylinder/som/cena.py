# som/cena.py : sound of the man with the cylinder. Every effect lands on the frame where the picture shows it
import math
from sons import *
PANCADAS = ((250, 6, .5), (384, 8, .6), (446, 8, .6), (553, 9, .7), (661, 9, .8), (1079, 7, .5), (1540, 7, .5), (1738, 6, .5))
CAM = -16
def ferro(d=.7, f=310, sem=0): return norm(modos(d, [(f, 1, .22), (f * 1.47, .7, .30), (f * 2.23, .55, .18), (f * 3.1, .35, .12), (f * 4.6, .2, .07)], sem) + clique(d, 500, 7000, .006, sem) * 1.4)      # hollow steel cylinder
def ting(f=1250, sem=0): return norm(modos(1.0, [(f, 1, .45), (f * 1.51, .6, .32), (f * 2.37, .4, .20), (f * 3.4, .25, .10)], sem) + clique(1.0, 2500, 12000, .003, sem) * 1.2)
def gas(d=.8, sem=0): t = T(d); return norm(pf(branco(d, sem), 2600, 11000) * np.minimum(1, t / .02) * np.clip((d - t) / .25, 0, 1))
def chiado(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 1800, 7000) * (.7 + .3 * np.sin(2 * np.pi * 9 * t)) * .5 + .5 * crepita(d, 60, sem, 9., 2000, 9000)[:len(t)])
def rasga(d=.6, sem=0): t = T(d); return norm(crepita(d, 420, sem, .5, 700, 9000)[:len(t)] + .6 * pf(branco(d, sem), 900, 5200) * np.minimum(1, t / .05) * np.exp(-t / .22))
def bolha_(sem=0): t = T(.16); return np.sin(2 * np.pi * np.cumsum(np.linspace(360 + 70 * (sem % 4), 900 + 120 * (sem % 3), len(t))) / SR) * np.hanning(len(t))
def grilo(d, sem=0): t = T(d); return norm(np.sin(2 * np.pi * 4150 * t) * (np.sin(2 * np.pi * 27 * t) > .1) * (np.sin(2 * np.pi * (1.25 + .1 * sem) * t + sem) > .25))
def sineta(d=.75, f=1400.): t = T(d); return norm(sum(np.sin(2 * np.pi * f * r * t) * a for r, a in ((1, 1), (1.5, .6), (2.2, .4))) * (.55 + .45 * np.sign(np.sin(2 * np.pi * 21 * t))) * np.minimum(1, t / .01) * np.clip((d - t) / .22, 0, 1))
def late_(): t = T(.20); return norm(np.sin(2 * np.pi * np.cumsum(520 * np.exp(-t / .12) + 170) / SR) * np.hanning(len(t)) + .7 * pf(branco(.20, 3), 500, 2600) * np.hanning(len(t)))
def folha(sem=0): return norm(passa(.22, .07, 900, 5200, .8, sem))
def agua_t(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 200, 2200) * (.6 + .4 * np.sin(2 * np.pi * 1.3 * t + sem)))
def dramatico(d=1.1): t = T(d); return norm(sum(np.sin(2 * np.pi * f * t) for f in (92.5, 138.6, 146.8, 185.)) * np.exp(-t / .45) * np.minimum(1, t / .01))
def pigarro(): return norm(ronco(.4, 3))
def efeitos(X):
    X.amb(chiado(5.6, 1), 0, 167, -36, .5); X(brilho_(('E6', 'G6', 'B6')), 63, -19); X(norm(zunido(.4, 500, 1700, 2)), 94, -21, .2); X(pop(480, 1300), 113, -17, .2); X(brilho_(('C6', 'E6', 'G6', 'C7')), 117, -19, .3); [X(moeda(.6, 3000 + 170 * i, i), q, -26, .3) for i, q in enumerate((124, 133, 143))]
    X.amb(chiado(2.9, 4), 163, 250, -33, .5); [X(norm(passa(.16, .07, 500, 2200, .8, i)), q, -26, .3) for i, q in enumerate((186, 198, 209))]; X(ferro(.8, 230, 2), 238, -13, -.2); X(gemido(.35, 130, 1.5, 4, .8), 232, -20, -.2); X(gas(.7, 3), 250, -17, .3); X(assobio_cai(.45, 900, 300, 3, 4), 254, -22, .4); [X(passo(q, 210), q, -18, -.2 - .04 * i) for i, q in enumerate(range(264, 292, 5))]; X(grasnido(.3, 260, 2), 277, -21, .4)
    X.amb(gente_(6.9, 14, 3), 286, 500, -36, .2); X.amb(rolar(6.9, 3, (60, 240)), 286, 500, -34, -.1); [X(passo(q, 180), q, -20, -.5 + .04 * i) for i, q in enumerate(range(290, 342, 8))]; X(pop(420, 1150), 347, -18, .1); X(gemido(.4, 150, 1.7, 5, .8), 368, -17); X(rasga(.7, 2), 377, -8); X(espanto(.8, 4), 386, -20); X(pop(300, 760), 416, -19)
    X(explode(.7, 3) * np.exp(-T(.7) / .16)[:, None] if explode(.7, 3).ndim > 1 else explode(.7, 3) * np.exp(-T(.7) / .16), 444, -10); [X(estalo(500 + 80 * (i % 5), 1500, .06), 446 + i * 2, -19 - (i % 3), .3 * math.sin(i * 2.)) for i in range(16)]; X.amb(risada(1.2, 5, 190, .15), 468, 500, -27, .3); X(assobio_cai(.6, 700, 260, 6, 5), 472, -20)
    [X(passo(q, 190), q, -19, -.4 + .04 * i) for i, q in enumerate(range(490, 528, 7))]; X(pop(440, 1250), 531, -17); X(norm(zunido(.3, 400, 1500, 6)), 544, -19); X(pancada(120, .9, .8, 4), 553, -7); X(ferro(.7, 250, 5), 553, -13); X(gemido(.7, 210, 1.5, 6, .7), 556, -21); X.amb(vapor(1.0, 5, .05, .6), 556, 584, -19, .1)
    X.amb(agua_t(3.6, 3), 566, 672, -31); [X(np.sin(2 * np.pi * np.cumsum(np.full(n(.30), f)) / SR) * np.hanning(n(.30)), q, -25, -.1) for q, f in ((572, 196), (582, 220), (592, 247), (602, 196))]; [X(norm(passa(.14, .06, 700, 2600, .8, i)), q, -26) for i, q in enumerate((577, 589, 601))]; [X(bolha_(i), 575 + i * 13, -24, .3 * math.sin(i)) for i in range(7)]; X(np.concatenate([clique(.05, 200, 1200, .02, 2), np.zeros(n(.08))]), 614, -20); X(pop(300, 640), 616, -18); X(norm(zunido(.25, 700, 2200, 3)), 654, -15); X(baque(.4, 80, 3), 661, -8, .3); X(estalo(700, 260, .14), 661, -12, .3); X(boing(.5, 210), 663, -17, .3)
    X.amb(grilo(4.2, 2), 672, 800, -37, .4); X.amb(vento(4.4, 4, (110, 380)), 668, 800, -36); [X(passo(q, 200), q, -21, .1 * (-1) ** i) for i, q in enumerate(range(676, 796, 13))]; X(late_(), 712, -24, .5); X(late_(), 717, -25, .5); X(brilho_(('G5', 'B5', 'D6')), 742, -20); X(np.concatenate([pf(branco(.12, 3), 900, 4000) * np.hanning(n(.12)), np.zeros(n(.1))]), 700, -26)
    X.amb(grilo(4.0, 4), 798, 918, -37, -.4); [X(passo(q, 200), q, -20, -.1) for q in range(800, 842, 11)]; [X(clique(.10, 1200, 8000, .008, i), q, -20) for i, q in enumerate((838, 843, 849))]; X.amb(norm(np.sin(2 * np.pi * 100 * T(2.4)) + .4 * np.sin(2 * np.pi * 300 * T(2.4))), 849, 916, -38); X(brilho_(('D6', 'F#6', 'A6', 'D7')), 868, -14); X(baque(.2, 120, 2), 885, -20); X(baque(.2, 120, 3), 903, -20); X(late_(), 893, -22, .4)
    X.amb(grilo(5.2, 3), 918, 1112, -38, .5); X(sineta(), 931, -14, -.1); X(gemido(.9, 150, 1.6, 7, .6), 972, -17, .1); X(madeira(210, .3, 3), 996, -18, .1); X(pop(380, 980), 1012, -18, .2); [X(clique(.05, 1800, 7000, .006, i), 1049 + 3 * i, -25, .2) for i in range(9)]; X(timpano(41, 1.2), 1036, -16); X(assobio_cai(.4, 1300, 600, 4), 1040, -22, .2)
    X.amb(rolar(2.9, 6, (60, 260)), 1112, 1190, -34); [X(ting(1180 + 90 * i, i), q, -11, -.2 + .13 * i) for i, q in enumerate((1131, 1147, 1163, 1179))]
    X(pop(480, 1300), 1196, -17, -.3); X(moeda(.6, 3100, 3), 1204, -25, -.3); [X(madeira(300 + 30 * i, .15, i), q, -23) for i, q in enumerate((1218, 1230))]; X(estalo(900, 200, .14), 1245, -10, -.3); X(clique(.3, 700, 6000, .05, 2), 1245, -16, -.3); X(pop(420, 1200), 1262, -16, -.3); X(papel(.3, 3), 1264, -24, -.3)
    X(norm(passa(.8, .3, 250, 1400, .9, 5)), 1308, -21); [X(estalo(420 + 60 * i + 25 * k, 1150 + 70 * i, .08), 1345 + k * 6 + i * 2, -16, -.4 + .27 * i) for k in range(3) for i in range(4)]; X(brilho_(('E6', 'A6', 'C#7')), 1384, -17, .1)
    X(madeira(330, .2, 5), 1476, -19, .1); X(madeira(330, .2, 6), 1500, -19, .1); X(norm(passa(.35, .15, 900, 3600, .8, 5)), 1521, -21); [X(folha(i), int(1537 + i / .36), -13 - .3 * i, .3 * math.sin(i * 1.7)) for i in range(9)]; X(assobio_cai(.55, 1500, 500, 5), 1546, -20, -.3)
    X.amb(agua_t(3.9, 8), 1562, 1674, -31); X(norm(pf(branco(.7, 5), 300, 6000) * np.exp(-T(.7) / .16)), 1564, -12); X.amb(norm(motor(2.6, 24, 3)), 1572, 1650, -33); X(pop(460, 1250), 1606, -16, -.3); [X(bolha_(i), 1608 + int(i * 3.6), -19 - (i % 3), .25) for i in range(18)]; X(norm(passa(.35, .15, 700, 2600, .8, 3)), 1643, -20, .2); X(assobio_cai(.4, 900, 620, 3), 1645, -23, .2)
    [X(pop(600 + 70 * i, 1300), q, -23, .3 * (-1) ** i) for i, q in enumerate((1664, 1674, 1684, 1694))]; X(np.concatenate([pf(branco(.10, 3), 900, 3000) * np.hanning(n(.10)), np.zeros(n(.05))]), 1690, -24); X(dramatico(), 1738, -11); X(ferro(.3, 420, 4), 1746, -24, .4)
    X.amb(chiado(4.7, 7), 1753, 1896, -35, .5); X(norm(zunido(.3, 500, 1500, 5)), 1760, -22); X(brilho_(('B5', 'E6')), 1772, -21); X(pop(300, 620), 1840, -17); X(norm(passa(.3, .12, 400, 1800, .8, 6)), 1866, -18, -.2); [X(passo(q, 200), q, -18, -.2 - .06 * i) for i, q in enumerate(range(1872, 1896, 5))]; X(ferro(.5, 260, 7), 1874, -20, -.3)
    X.amb(risada(1.3, 3, 260, .15), 1906, 1950, -25, -.4); X.amb(risada(1.2, 6, 300, .14), 1914, 1952, -26, .4); X.amb(gente_(2.6, 9, 5), 1896, 1960, -35); X(norm(passa(.9, .6, 250, 1700, .9, 8)), 1952, -18)
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', banjo if i % 2 else pizz, i + .5, c[1:], .3, .8, g=-17 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .5, g=-15 + g); t('perc', bloco, i + .75, None, None, .45, g=-24 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g); t('perc', ganza, i + .25, None, None, .35, g=-27 + g)
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2); t('perc', ganza, i + .5, None, None, .5, g=-27 + g)
    EM = ['E3 G4 B4 E5', 'C3 G4 C5 E5', 'A2 E4 A4 C5', 'B2 D#4 F#4 B4']; GG = ['G2 D4 G4 B4', 'E3 G4 B4 E5', 'C3 E4 G4 C5', 'D3 F#4 A4 D5']
    furtivo(2, 7, EM); m.mel('cel', celesta, 4.2, 'B5:.5! E6:.5 G6:.5 B6:1!', g=-20); m.mel('sopro', assobio, 7.4, 'B4:.5! D5:.5 G5:.5 B5:1.2!', g=-20, rev=-9); base(7, 11, GG, .8, True, -1.)
    base(11, 19, GG, .95, True, 0.); m.mel('dedo', banjo, 11.2, 'G5:.5! A5:.25 B5:.25 D6:.5 B5:.5 A5:.5! G5:.5 E5:1! G5:.5!', g=-17); m.mel('dedo', banjo, 17.4, 'B4:.25! C5:.25 D5:.25 E5:.25 F#5:.25 G5:.5!', g=-16)
    furtivo(20, 25, EM, .3); m.mel('sopro', fagote, 20.3, 'E3:.5! G3:.5 B3:.5 G3:.5 A3:.5! C4:.5 B3:1!', g=-17); m.rufo(366, 378, g=-20, pas=3.); base(26, 29, EM, .8, False, -1.); m.mel('sopro', fagote, 31, 'B3:.5! A#3:.5 A3:.5 G#3:1.!', g=-17)
    base(33, 37, GG, .9, True, -.2); m.mel('sopro', assobio, 33.2, 'D5:.5! G5:.5 B5:.5 G5:.5 A5:.5! F#5:.5 D5:.6!', g=-21, rev=-9); m.mel('cel', celesta, 38.4, 'G5:.5! B5:.5 D6:.5 B5:.5 G5:.5 B5:.5 D6:.5!', g=-19); m.mel('cordas', arco, 41, 'E3+A#3:1.2 E3+A#3+C#4:1.4', g=-18, trem=.5)
    m.mel('cordas', arco, 45.2, 'E3+B3:2 C3+G3:2 A2+E3:1.6', g=-20); m.mel('sopro', fagote, 45.4, 'E4:.75! D4:.75 B3:1.!', g=-18); m.mel('sopro', assobio, 49.4, 'G4:.5! B4:.5 D5:1! E5:.5 D5:1.!', g=-21, rev=-8)
    m.mel('cordas', arco, 53.2, 'E3+B3:2 E3+C4:1.6', g=-21); m.mel('cel', celesta, 53.6, 'B5:1 G5:1 E5:1!', g=-22); base(57, 61, GG, 1., True, .3); m.mel('sopro', metal_, 58, 'G4:.5! B4:.5 D5:.5 G5:1.!', g=-17)
    furtivo(61, 68, GG, .2); m.mel('sopro', fagote, 62.9, 'D4:.5! G4:.5 F#4:.5 D4:.6!', g=-18); m.mel('cordas', arco, 69, 'D#3+A3:1.4 D#3+A3+C4:1.4', g=-17, trem=.6)
    base(74, 79, EM, .9, True, -.2); m.mel('dedo', banjo, 74.6, 'E5:.5! G5:.25 F#5:.25 E5:.5 B4:.5 C5:.5! E5:.5 G5:.6!', g=-17)
    furtivo(79, 83, GG, 0.); m.mel('sopro', fagote, 83.1, 'B3:.5! A3:.5 F#3:.7!', g=-17); m.mel('cel', celesta, 84.2, 'E6:.5! F#6:.5 B6:1!', g=-19)
    base(87, 94, ['A2 E4 A4 C#5', 'D3 F#4 A4 D5', 'E3 G#4 B4 E5', 'A2 E4 A4 C#5'], .85, True, -.6); m.mel('cel', celesta, 87.2, 'A5:.5! C#6:.5 E6:.5 A6:.5 F#6:.5! D6:.5 E6:1!', g=-19)
    furtivo(94, 102, ['A2 E4 A4', 'F2 C4 F4', 'D3 F4 A4', 'E3 G#4 B4'], .2); m.mel('sopro', fagote, 95.6, 'A3:.5! C4:.5 E4:1! D4:.5 C4:.5 B3:1!', g=-18); m.rufo(1536, 1560, g=-19, pas=3.)
    furtivo(104, 110, EM, .3); m.mel('cel', celesta, 105, 'E5:1 B5:1 A#5:1 G5:1!', g=-21)
    m.mel('sopro', assobio, 111.3, 'D5:.5! G5:.5 B5:.75 A5:.25 G5:.75!', g=-19, rev=-8); m.mel('cordas', arco, 111.2, 'G3+D4+B4:2 C4+E4+G4:1.2', g=-22)
    base(117, 126, GG, .95, True, 0.); m.mel('dedo', banjo, 117.3, 'G5:.5! A5:.25 B5:.25 D6:.5 B5:.5 A5:.5! G5:.5 E5:1! D5:.5! E5:.5 G5:1!', g=-17); m.mel('sopro', metal_, 124.4, 'D5:.25! D5:.25 G5:.8!', g=-17)
    base(126, 130, GG, .85, True, -.6); m.mel('sopro', assobio, 126.4, 'B5:.5! D6:.5 B5:.5 A5:.5 G5:1!', g=-20, rev=-9)
    m.mudo = [(0, 26), (240, 252), (404, 446), (548, 556), (656, 672), (838, 866), (1072, 1084), (1244, 1250), (1722, 1756), (1960, 1980)]
    return m
