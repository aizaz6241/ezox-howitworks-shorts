# som/cena.py : sound of the soup for the man on top of the tower. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((434, 8, .5), (612, 6, .5), (903, 7, .4), (1129, 5, .4), (1144, 5, .4), (1159, 7, .4), (1608, 9, .6))
CAM = -15
def ding(f=1318., d=1.2): t = T(d); return norm((np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.0 * t) * np.exp(-t / .2) + .25 * np.sin(2 * np.pi * f * 3.01 * t) * np.exp(-t / .1)) * np.exp(-t / .38) * np.minimum(1, t / .002))
def grade(i=0): b = baque(.12, 150, i); y = .7 * tinido(760 + 60 * (i % 5), .22, i); y[:len(b)] += b[:len(y)]; return norm(y)          # step on an iron tread
def rajada(d, sem=0): t = T(d); return norm(vento(d, sem, (240, 900))[:n(d)] * (.55 + .45 * np.sin(2 * np.pi * t / 1.7 + sem) ** 2))
def chama(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 1800, 9000) * (np.random.default_rng(sem).random(n(d)) > .5) + .8 * np.sign(np.sin(2 * np.pi * 100 * t)) * np.abs(np.sin(2 * np.pi * 7 * t)))
def faisca(d=.25, sem=0): t = T(d); return norm(chama(d, sem) * np.exp(-t / .09))
def bipe(c, f=880., u=.055):
    """morse: '.' and '-' """
    y = []
    for k in c: d = u if k == '.' else 3 * u if k == '-' else 0; y += [np.sin(2 * np.pi * f * np.arange(n(d)) / SR) * np.minimum(1, np.minimum(np.arange(n(d)), n(d) - np.arange(n(d))) / 200.)] if d else []; y += [np.zeros(n(u if d else 2 * u))]
    return norm(np.concatenate(y))
def splat(d=.5, sem=0): t = T(d); return norm(pf(branco(d, sem), 200, 3800) * np.exp(-t / .07) + np.sin(2 * np.pi * np.cumsum(70 + 240 * np.exp(-t / .03)) / SR) * np.exp(-t / .09) * 1.3)
def notas_v(d=1.2, sem=0): return norm(papel(d, sem, 60))
def efeitos(X):
    # A1: wind and iron
    X.amb(rajada(3.0, 1), 0, 82, -22, 1.4); X(gemido(.9, 120, .85, 3), 8, -24, .3); X(norm(zunido(.7, 500, 1600)), 40, -21, -.3); X(tinido(1900, .3, 2), 27, -24, -.2); X(tinido(2100, .3, 4), 58, -25, -.2)
    # B1, B2, B3
    X.amb(rajada(2.4, 5), 73, 135, -32); X(ding(1568, 1.1), 97, -18); X(pop(420, 1200), 101, -14); [X(grade(i), q, -17 - (i % 2) * 2, -.2 + .05 * (i % 5)) for i, q in enumerate(range(133, 208, 6))]; [X(estalo(420 + 30 * i, 900 + 46 * i, .045), 149 + round(i * 2.1), -21) for i in range(18)]; X(ding(1760, .9), 187, -15); X(ronco(.6, 4), 196, -24, .2)
    [X(passo(i, 170), q, -18, .4 - .05 * i) for i, q in enumerate(range(208, 240, 7))]; X(norm(pf(branco(.5, 9), 300, 2200) * np.hanning(n(.5))), 242, -24, .3); X(brilho_(('E5', 'G5', 'C6')), 262, -20)
    # C1: hatch, cold
    X(madeira(420, .25, 3), 292, -8, -.1); X(gemido(.25, 300, 1.3, 2), 292, -22); X(tinido(2300, .3, 5), 301, -22, -.1); X(madeira(300, .3, 5), 318, -7, -.1); X(baque(.3, 90, 3), 318, -10)
    # D1: running, something falls
    X.amb(rajada(3.4, 11), 319, 415, -28); [X(grade(i + 3), q, -15 - (i % 2) * 2, -.2 + .06 * (i % 5)) for i, q in enumerate(range(322, 368, 4))]; X(assobio_cai(.8, 1900, 480, 2), 364, -14, .3); X(norm(passa(.5, .22, 300, 1800, .7, 4)), 377, -9, .3); X(tinido(1700, .4, 8), 384, -18, -.2); [X(grade(i), q, -17, .1) for i, q in enumerate(range(386, 412, 5))]
    # E1: still cold, slam
    X(madeira(420, .25, 7), 409, -9); X(crepita(.4, 60, 3), 416, -24); X(baque(.6, 60, 5), 433, -5); X(madeira(240, .45, 6), 433, -5); X(tinido(900, .5, 3), 434, -20)
    # F1, F2
    X.amb(norm(gente_(2.2, 18, 9)), 442, 508, -28); X(espanto(.9, 4), 445, -20); [X(pop(360 + 60 * i, 900 + 90 * i), q, -21, -.4 + .3 * i) for i, q in enumerate((452, 463, 474))]; X(norm(papel(.4, 5)), 446, -20); X(pop(320, 850), 484, -13)
    [X(passo(i, 230), q, -21, -.4) for i, q in enumerate((504, 511, 518))]; X(clique_m(), 533, -14, -.3); X(clique_m(), 536, -14, -.3); X(brilho_(('G5', 'C6', 'E6', 'G6')), 539, -17, -.3); X(notas_v(1.4, 3), 542, -24, -.3); X(ding(1318, .9), 566, -18); X(madeira(420, .25, 9), 598, -9); X(baque(.6, 58, 8), 612, -5); X(madeira(230, .45, 8), 612, -5); X(notas_v(.8, 6), 613, -16, -.3); X(norm(vento(.5, 6, (400, 1500))), 604, -20, -.3)
    # G1, G2, G3
    [X(passo(i, 260), q, -20, .3 - .1 * i) for i, q in enumerate((620, 626, 632))]; X(gemido(.4, 210, 1.2, 4), 634, -26, .2); X(clique_m(), 652, -20); [X(norm(zunido(.28, 700, 1900)), q, -21) for q in (672, 694, 714)]; X(pop(380, 1000), 717, -14); [X(estalo(700 + 40 * i, 1300 + 40 * i, .04), 713 + i, -24) for i in range(9)]; X(pop(300, 760), 740, -17, -.3); X(norm(fibra(.18, 5)), 752, -24, -.3); X(asa(), 758, -21, -.4)
    # H1, H2
    for i, q in enumerate(range(771, 824, 8)): X(norm(passo(i, 95) + .7 * np.pad(passo(i + 7, 130), (n(.014), 0))[:n(.12)]), q, -9 + min(3, i * .5)); X(tinido(1100 + 90 * (i % 3), .2, i), q + 2, -24, .3 * (-1) ** i)
    X(norm(papel(.5, 8)), 818, -14); X(norm(zunido(.3, 400, 1300)), 818, -20); [X(norm(estalo(700 + 20 * (i % 3), 1500, .035)), 853 + round(i * 1.55), -17) for i in range(20)]; X(ding(1174, .8), 884, -17); X(bigorna(1.3, 330, 5), 902, -9); X(baque(.6, 55, 12), 902, -9)
    # I1, I2, I3
    X.amb(rajada(1.6, 21), 908, 950, -27); [X(grade(i + 1), q, -15 - (i % 2) * 2, -.2 + .06 * (i % 5)) for i, q in enumerate(range(911, 948, 4))]; X(gemido(.7, 180, 1.4, 9), 944, -16, .1); X(norm(zunido(.4, 300, 900)), 950, -20); X.amb(chama(4., 31), 962, 1066, -40); [X(faisca(.25, i), q, -21, .4) for i, q in enumerate((966, 978, 990, 1008, 1031, 1048))]; [X(tinido(1500, .12, 3), q, -30, -.5) for q in range(960, 1066, 15)]; X(pop(420, 1250), 1000, -13); X(brilho_(), 1002, -18); X(norm(zunido(.3, 300, 900)), 1021, -21); X(brilho_(('C6', 'E6', 'G6')), 1043, -20, -.3)
    # J1, J2
    X.amb(rajada(2.2, 27), 1066, 1122, -30); [X(assobio_cai(.55, 1500 - 160 * i, 520, i), q, -21, -.4 + .25 * i) for i, q in enumerate((1078, 1090, 1101, 1111))]; [X(pop(520, 1300), q - 1, -20, -.4 + .25 * i) for i, q in enumerate((1078, 1090, 1101, 1111))]
    X(baque(.5, 58, 14), 1129, -10, -.4); X(norm(papel(.3, 14)), 1130, -20); X(assobio_cai(.35, 1700, 700, 5), 1133, -22, .4); X(baque(.4, 72, 15), 1144, -11, .4); X(boing(.5, 240), 1145, -16, .4); X(assobio_cai(.4, 1900, 600, 6), 1147, -22); X(splat(.55, 3), 1159, -10); X(tinido(1300, .3, 9), 1160, -22)
    # K1, K2, K3
    X.amb(rajada(2.4, 33), 1175, 1236, -27); X(norm(rolar(1.0, 5, (200, 900))), 1180, -22, .3); X(ding(988, .8), 1198, -14); X(gemido(.8, 150, 1.6, 12), 1206, -22, -.2); X(norm(passa(1.2, .9, 150, 900, .8, 7)), 1216, -17); X.amb(zumbe(4.4, 13), 1232, 1352, -30); X(norm(zunido(.9, 200, 2400)), 1238, -15); X(baque(.9, 40, 22), 1262, -11); [X(norm(zunido(.6, 300, 1300)), q, -21, .2) for q in (1262, 1272, 1282)]; X(bipe('.... . .-.. .-.. ---', 880), 1264, -20, .2)
    X(bipe('.... .. ', 990, .05), 1318, -21, -.4); X(bipe('.... .. ', 740, .05), 1330, -23, .5); X(bipe('.... .. ', 1180, .05), 1341, -25, -.6); [X(estalo(420 + 26 * i, 900 + 40 * i, .045), 1304 + round(i * 1.75), -20) for i in range(17)]; X(ding(1568, 1.), 1334, -15)
    # L1, L2
    X(fibra(.45, 9), 1364, -9); X(norm(papel(.4, 18)), 1365, -14); [(X(baque(.3, 80 + 6 * i, i), 1381 + i * 3, -12, (-.5, .5, -.7, .7)[i]), X(tinido(800 + 60 * i, .3, i), 1381 + i * 3, -21, (-.5, .5, -.7, .7)[i])) for i in range(4)]; X(viva(1.0, 6), 1372, -24)
    X.amb(norm(gente_(1.7, 5, 14, .2, (160, 300))), 1389, 1440, -33); X(pop(420, 1150), 1424, -15); [X(clique_m(), q, -13, .2) for q in (1424, 1436)]; X(norm(zunido(.25, 1500, 3500)), 1424, -24, .2)
    # M1: ding
    X(norm(pf(branco(.6, 19), 300, 2200) * np.hanning(n(.6))), 1444, -23, .3); X(norm(pf(branco(.6, 20), 300, 2000) * np.hanning(n(.6))), 1466, -25, .3); X(norm(zunido(.35, 300, 1500)), 1510, -22, -.2); X(ding(1318, 1.2), 1524, -15, -.3); X(ding(1046, 1.2), 1529, -17, -.3); X(norm(rolar(.4, 4, (300, 1600))), 1525, -20, -.4); X(norm(zunido(.3, 1500, 400)), 1532, -17, .2); X(norm(estalo(900, 2100, .10)), 1546, -20, .3)
    # O1, O2: up, up, clunk
    X.amb(norm(motor(2.4, 31, 5)), 1551, 1606, -31); [X(tinido(620, .15, i), q, -25, .4 * (-1) ** i) for i, q in enumerate(range(1556, 1604, 11))]; X(bigorna(1.2, 260, 9), 1608, -5); X(baque(.8, 46, 31), 1608, -4); X(faisca(.4, 12), 1609, -14, .3); X(gemido(.8, 90, .7, 14), 1611, -14); X(tinido(1900, .3, 2), 1610, -18, -.2)
    X.amb(rajada(1.0, 1), 1621, 1646, -19)
def zumbe(d, sem=0): t = T(d); return norm(sum(np.sin(2 * np.pi * 60 * k * t) / k for k in (1, 2, 4)) + .3 * pf(branco(d, sem), 80, 500))
def clique_m(): return norm(estalo(1400, 2600, .03) + .6 * np.pad(estalo(900, 1500, .02), (n(.01), 0))[:n(.03)])
def asa(d=.6): t = T(d); return norm(pf(branco(d, 4), 200, 1400) * np.abs(np.sin(2 * np.pi * 7 * t)) * np.exp(-t / .3))
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def valsa(b0, b1, AC, g=0., passo=3):
        """Paris waltz: bass on one, plucked chords on two and three"""
        for i in range(b0, b1):
            c = AC[((i - b0) // 3) % len(AC)].split(); (t('baixo', baixo, i, c[0], .8, .9, g=-11 + g) if (i - b0) % 3 == 0 else (m.ac('dedo', pizz, i, c[1:], .3, .8, g=-15 + g, pan=.2), t('perc', ganza, i, None, None, .4, g=-28 + g)))
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2)
    def tenso(b0, b1, AC, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .8, 1., g=-10 + g); t('baixo', baixo, i + .5, c[0], .4, .7, g=-14 + g); m.ac('cordas', arco, i, c[1:], .9, .9, g=-20 + g); t('perc', bumbo, i, None, None, 1., g=-13 + g); t('perc', caixa_, i + .5, None, None, .7, g=-23 + g)
    def base(b0, b1, AC, bv=1., g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', pizz, i + .5, c[1:], .3, .8, g=-16 + g, pan=.2); t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g)
    MEN = ['A2 E4 A4 C5', 'F2 F4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4']; MAI = ['C3 E4 G4 C5', 'A2 E4 A4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4']
    m.mel('cordas', arco, 2, 'A3+E4:2.6', g=-21)
    valsa(5, 20, ['A2 E4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4', 'A2 E4 A4 C5', 'E2 D4 G#4 B4'], .6); m.mel('sopro', assobio, 5, 'E5:1.5! D#5:.5 E5:1 A5:2! F5:1 G#5:1! F5:1 E5:1 C5:2! B4:1 E5:1! D5:1 B4:.7', g=-17, pan=.15, rev=-10)
    tenso(22, 27, MEN, .2); m.mel('sopro', metal_, 22, 'A4:.5! C5:.5 B4:.5 A4:.5 F4:.5! A4:.5 D5:1! C5:.5 B4:.5', g=-17, pan=.1)
    valsa(30, 40, ['C3 E4 G4 C5', 'G2 F4 G4 B4', 'C3 E4 G4 C5'], .7); m.mel('sopro', assobio, 30, 'G5:1.5! E5:.5 C6:1 B5:1.5! A5:.5 F5:1 E5:1! G5:1 C6:1 D6:.8!', g=-17, pan=.15, rev=-10)
    furtivo(42, 48, ['A2 E4 A4 C5', 'D2 F4 A4 D5', 'E2 E4 G#4 B4'], .6); m.mel('cel', celesta, 44, 'A5:.5! C6:.5 E6:.5 -:.0 D6:.5! F6:.5 A6:.5 G#6:.5! E6:.5', g=-18); m.mel('sopro', fagote, 48.8, 'E3:.5! G#3:.5 B3:.5 D4:.5 C4:.5!', g=-16)
    base(52, 60, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], 1.1, .6); m.mel('sopro', fagote, 52, 'A3:.5! A3:.5 E3:.5 A3:.5 C4:.5! C4:.5 A3:.5 C4:.5 E4:.5! E4:.5 C4:.5 A3:.5 G#3:.5! B3:.5 E3:.5', g=-14)
    tenso(61, 63, ['D2 F4 A4 D5'], .3); m.mel('cordas', arco, 63.2, 'C4+E4+A4:3 F3+C4+A4:2.6 G3+D4+B4:2', g=-18); m.mel('cel', celesta, 64, 'E6:.5 C6:.5 A5:.5 E6:.5 G6:.5! E6:.5 C6:.5 A5:.5 F6:.5! C6:.5 A5:.5', g=-19)
    valsa(71, 78, ['F2 F4 A4 C5', 'C3 E4 G4 C5'], .7); m.mel('sopro', fagote, 71, 'C4:.5! F4:.5 A4:.5 C5:.5 A4:.5 F4:.5 E4:.5! G4:.5 C5:.5', g=-15)
    base(79, 90, MAI, 1., .4); m.mel('cordas', arco, 79, 'E4+G4:2 E4+A4:2 F4+A4:2 F4+B4:2 E4+C5:2', g=-19); m.mel('sopro', metal_, 82, 'G4:1! C5:.5 E5:.5 G5:1.5! E5:.5 F5:.5! G5:.5 A5:1 G5:1.5!', g=-16, pan=.1)
    valsa(90, 96, ['C3 E4 G4 C5', 'F2 F4 A4 C5'], .8); m.mel('sopro', assobio, 90, 'E5:.5! G5:.5 C6:1 G5:1 A5:1.5! F5:.5 C6:.8', g=-17, pan=.15, rev=-10)
    furtivo(96, 100, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .5); m.mel('sopro', fagote, 96.2, 'A3:.5! C4:.5 B3:.5 G#3:.5 A3:.5! E3:.5 G#3:.8', g=-17)
    valsa(103, 107, ['C3 E4 G4 C5', 'G2 F4 G4 B4'], 1.); m.mel('cel', celesta, 103.5, 'E6:.5! G6:.5 C7:.5 B6:.5! G6:.5 E6:.5 F6:.5', g=-17); m.mel('sopro', assobio, 103.5, 'E5:1! G5:.5 B5:1! A5:.5', g=-20, pan=.15, rev=-10)
    m.mudo = [(0, 27), (292, 322), (408, 446), (600, 624), (903, 912), (1510, 1551), (1606, 1646)]
    return m
