# som/cena.py : sound of the ship with a nose. Every effect lands on the frame where the picture shows it
from sons import *
PANCADAS = ((203, 6, .4), (606, 7, .5), (812, 5, .4), (838, 5, .4), (976, 9, .9), (1427, 14, .9))
CAM = -15
def agua(d, sem=0, f=(160, 2400), m=.5): t = T(d); return norm(pf(branco(d, sem), *f) * (1 - m + m * np.sin(2 * np.pi * t / 2.3 + sem) ** 2))
def estrondo(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 40, 420) * (.6 + .4 * np.sin(2 * np.pi * t * 1.7)) + .5 * pf(branco(d, sem + 1), 400, 3200))
def splash(d=1.0, sem=0): t = T(d); return norm(pf(branco(d, sem), 300, 7000) * np.minimum(1, t / .012) * np.exp(-t / .22) + .8 * np.sin(2 * np.pi * np.cumsum(70 + 160 * np.exp(-t / .05)) / SR) * np.exp(-t / .12))
def solda_s(d, sem=0): t = T(d); g = np.random.default_rng(sem); a = suave(np.repeat(g.uniform(.15, 1, int(d * 34) + 2), n(1 / 34.) + 1)[:n(d)], 300); return norm((pf(branco(d, sem), 1800, 9000) * a + .5 * np.sign(np.sin(2 * np.pi * 100 * t)) * pf(branco(d, sem + 1), 300, 3000) * a) + .8 * crepita(d, 70, sem, d))
def gaivota_s(d=.42, sem=0): t = T(d); f = 1500 * (1 + .22 * np.sin(np.pi * np.clip(t / d, 0, 1)) - .25 * t / d) * (1 + .02 * sem); p = 2 * np.pi * np.cumsum(f) / SR; return norm((np.sin(p) + .5 * np.sin(2 * p) + .3 * np.sin(3 * p)) * np.sin(np.pi * t / d) ** .7) * np.minimum(1, t / .02)
def buzina(d=1., f=(139., 175.), sem=0): t = T(d); e = np.minimum(1, t / .05) * np.clip((d - t) / .16, 0, 1); return norm(sum(np.sin(2 * np.pi * h * k * t * (1 - .04 * np.exp(-t / .06))) / k for h in f for k in (1, 2, 3, 4, 5)) * e + .12 * pf(branco(d, sem), 300, 2500) * e)
def atchim(): d = .75; t = T(d); a = np.where(t < .34, (t / .34) ** 2 * .35, 0); b = np.where(t >= .36, np.exp(-(t - .36) / .11), 0); return norm(pf(branco(d, 4), 700, 2600) * a + pf(branco(d, 5), 500, 6500) * b + .7 * np.sin(2 * np.pi * np.cumsum(420 - 260 * np.clip((t - .36) / .2, 0, 1)) / SR) * b)
def fogo_s(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 60, 520) * (.75 + .25 * np.sin(2 * np.pi * 1.9 * t + sem)) + .5 * crepita(d, 26, sem, d, 700, 6000))
def labareda(sem=0): d = .8; t = T(d); return norm(pf(branco(d, sem), 90, 1500) * np.minimum(1, t / .06) * np.exp(-t / .22))
def maquina(d, f=2.4, sem=0): t = T(d); u = (t * f) % 1; return norm((np.sin(2 * np.pi * 52 * t) * np.exp(-u * 7) * 1.4 + pf(branco(d, sem), 120, 900) * np.exp(-u * 9) + .45 * pf(branco(d, sem + 1), 1500, 5000) * np.exp(-((u + .5) % 1) * 8)))
def carvao_s(sem=0): d = .4; return norm(pf(branco(d, sem), 500, 5000) * np.exp(-T(d) / .07) + crepita(d, 160, sem, .1, 500, 5000))
def ronco_av(d): t = T(d); return norm(pf(branco(d, 3), 60, 900) * (.8 + .2 * np.sin(2 * np.pi * 7 * t)) + .8 * np.sin(2 * np.pi * 104 * t) + .5 * np.sin(2 * np.pi * 157 * t) * (.7 + .3 * np.sin(2 * np.pi * 3.1 * t)))
def bolha(d=.7): t = T(d); y = np.zeros_like(t); [y.__setitem__(slice(i, i + n(.09)), y[i:i + n(.09)] + (np.sin(2 * np.pi * np.cumsum(np.linspace(260 + 90 * k, 620 + 120 * k, n(.09))) / SR) * np.hanning(n(.09)))[:len(y) - i]) for k, i in enumerate((0, n(.14), n(.25), n(.40), n(.50)))]; return y
def efeitos(X):
    # A1: welding, then his grin
    X.amb(solda_s(2.8, 1), 0, 81, -21, .02); X.amb(agua(4., 2, (100, 900), .4), 0, 120, -36); X(clique(.12, 800, 7000, .01, 3), 81, -14, .3); X(boing(.45, 220), 93, -17, -.3)
    # B1, B2
    X.amb(agua(3., 3, (180, 3000)), 104, 190, -21); X(buzina(.9), 118, -17, -.3); X(buzina(.8, (185., 233.)), 136, -19, .4); [X(gaivota_s(.4, i), q, -23, p) for i, (q, p) in enumerate(((112, .5), (166, -.4)))]; X(pop(420, 1150), 149, -14)
    X.amb(solda_s(1.6, 5), 183, 226, -25); X(gemido(1., 80, .8, 3), 186, -15, .2); X(pancada(120, 1., .8, 4), 203, -8, .1); X(baque(.6, 48, 4), 203, -9)
    # C1, C2
    X.amb(agua(9., 7, (160, 1500), .7), 212, 480, -28); X(gaivota_s(.4, 3), 222, -24, -.6); X(tinido(2900, .8, 1), 236, -15, .4); X(tinido(3600, .7, 2), 248, -17, .5); X(norm(bolha()), 262, -24, .3); X(atchim(), 278, -8, .2); X(boing(.4, 150), 292, -18, .2); X(estalo(700, 240, .10), 314, -20, .4); X(estalo(700, 240, .10), 336, -20, .4)
    # D1, D2
    X.amb(norm(gente_(2.4, 18, 3, .3)), 346, 414, -25); [X(moeda(.6, 2900 + 160 * i, i), q + 12, -16, -.3) for i, q in enumerate((350, 364, 378, 392))]; X(moeda(.9, 2300, 7), 383, -10, .5)
    [X(norm(pf(branco(.26, i), 900, 4200) * np.sin(np.pi * T(.26) / .26)), q, -22, .3 - .1 * i) for i, q in enumerate(range(416, 452, 7))]; X(risada(.9, 3, 200), 428, -19, -.5); X(risada(.9, 5, 290), 440, -20, .5); X(risada(1., 8, 170), 452, -16, -.2); X(pop(380, 1000), 452, -13); X(norm(fagote(mid('C3'), .5)), 464, -14)
    # E1, E2
    X.amb(agua(4.5, 11, (180, 3400)), 470, 612, -19); X.amb(maquina(3.4, 2.6, 2), 474, 576, -25); X(pop(420, 1150), 480, -14); X(pop(460, 1250), 531, -14); X(buzina(.6), 519, -18, .4); X(gaivota_s(.4, 5), 548, -23, -.5); [X(norm(zunido(.16, 700, 1500)), q, -23, .2) for q in (580, 592)]; X(buzina(.42, (262., 330.)), 584, -20, -.2)
    # F1: the wall of water
    X.amb(estrondo(3.6, 14), 598, 698, -14, .4); X.amb(agua(3.6, 15, (240, 4200), .3), 598, 698, -17); [X(splash(.9, 20 + i), q, -13, .3) for i, q in enumerate(range(612, 700, 14))]; X(gemido(1.3, 66, .8, 9), 640, -14, .2); X(baque(.6, 46, 7), 641, -9, .3)
    # F2, G2, G3: boiler room
    X.amb(fogo_s(8.6, 3), 688, 942, -21); X.amb(maquina(4., 2.2, 5), 690, 800, -21); X.amb(maquina(3., 1.6, 6), 800, 880, -24); [X(carvao_s(i), q, -15, p) for i, (q, p) in enumerate(((690, -.4), (696, .3), (712, -.4), (718, .3), (734, -.4), (740, .3)))]; [X(labareda(i), q, -18, p) for i, (q, p) in enumerate(((705, -.2), (711, .4), (727, -.2), (733, .4)))]; X(pop(420, 1150), 738, -14); X(tinido(1100, .5, 3), 762, -17, -.4); X(baque(.5, 55, 9), 770, -10)
    X(pop(420, 1150), 788, -14); [(X(norm(zunido(.4, 500, 1500)), q, -17, p), X(labareda(5 + q % 3), q + 15, -10, p), X(madeira(240, .3, q), q + 15, -11, p)) for q, p in ((797, -.2), (810, .4), (823, -.2))]
    X(pop(420, 1150), 854, -14); X.amb(norm(rolar(1.6, 4, (90, 900))), 850, 898, -15); X(gemido(.8, 150, 1.2, 4), 862, -18, -.2); X(baque(.5, 58, 11), 897, -11, -.2); X(espanto(.6, 3, 10), 937, -26)
    # H1: the engine dies
    [X(maquina(.5, 1.9, 9), q, g, .1) for q, g in ((942, -17), (960, -20))]; X(gemido(1.2, 90, .5, 12, .3), 966, -14, .1); X(baque(.6, 44, 13), 977, -12); X.amb(agua(4., 21, (120, 700), .8), 944, 1100, -31, .8); X(pop(300, 700), 990, -17)
    # I1: a horn in the fog
    X(buzina(1.5, (98., 123.5)), 1022, -13, -.2); X.amb(agua(2.4, 23, (180, 2400)), 1046, 1100, -21, .8); X(brilho_(), 1078, -20)
    # J1, K1: the trick
    X.amb(agua(9., 25, (120, 1100), .6), 1094, 1368, -28); X(norm(bolha()), 1100, -20); X(norm(zunido(.6, 300, 1100)), 1140, -15); X(pop(420, 1150), 1150, -14); X(norm(zunido(.5, 200, 700)), 1174, -17); X(pop(500, 1200), 1208, -16, .2); X(norm(zunido(.8, 900, 260)), 1226, -15, .1)
    X(estalo(420, 1400, .14), 1289, -11, .2); X(estalo(1300, 380, .14), 1313, -11, .2); X(norm(zunido(.7, 1400, 300)), 1330, -14, .2); X(brilho_(), 1348, -13); X(pop(500, 1400), 1348, -13)
    # P1: noise ... silence
    X.amb(ronco_av(2.6), 1360, 1427, -12, .05); X(baque(.3, 90, 2), 1376, -13); X(clique(.1, 900, 6000, .01, 2), 1377, -14); X.amb(norm(vento(1.6, 4, (300, 800))), 1432, 1474, -31); X(gaivota_s(.4, 7), 1452, -26, .5); X(celesta(mid('E6'), 1.2), 1449, -16)
    # L1
    X.amb(agua(3.2, 31, (120, 1600), .6), 1464, 1562, -23); X(buzina(1.3, (87.3, 110.)), 1470, -15, -.2); X(norm(bolha()), 1506, -18); X(norm(zunido(.4, 600, 1700)), 1522, -17, .2); X(pop(420, 1150), 1532, -13)
    # M1: the rope
    X.amb(agua(2.6, 33, (120, 800), .7), 1552, 1628, -28); X(norm(zunido(.55, 500, 1800)), 1568, -13, .1); X(madeira(260, .25, 3), 1584, -11, -.4); X(gemido(.5, 190, 1.2, 5), 1588, -19, -.1); X(buzina(.5, (262., 330.)), 1612, -20, .4)
    # N1: the whole harbour
    X.amb(solda_s(3.8, 9), 1616, 1729, -24, .15); X.amb(norm(gente_(2.6, 24, 6, .5)), 1622, 1696, -22, .4); X(viva(1.4, 4), 1650, -18); X(pop(420, 1150), 1652, -14); X(norm(zunido(.7, 400, 1200)), 1690, -20)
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
    furtivo(2, 6, ['C3 E4 G4 C5', 'G2 F4 G4 B4']); m.mel('sopro', fagote, 6, 'G3:.5! A3:.5 B3:.5', g=-15)
    base(7, 14, MAI, 1., True, 1.); m.mel('sopro', assobio, 7.4, 'G5:.5! E5:.5 C5:.5 E5:.5 G5:1! A5:.5 G5:.5 F5:.5 D5:.5 E5:1', g=-18, pan=.15, rev=-10)
    furtivo(14, 24, ['A2 E4 A4 C5', 'E2 E4 G#4 B4'], .5); m.mel('sopro', fagote, 17.4, 'A3:.5! C4:.5 E4:.5 D4:.5 C4:.5! B3:.5 A3:1 -:.5 E3:.5! E3:.5 A3:1', g=-15)
    base(24, 32, MAI, .9, True, .5); m.mel('sopro', fagote, 24, 'C4:.5! E4:.5 G4:.5 E4:.5 D4:.5! F4:.5 G4:1 E4:.5! C4:.5 A3:.5 C4:.5 G3:1! -:.5 C4:.5!', g=-15)
    base(32, 40, ['C3 E4 G4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4', 'C3 E4 G4 C5'], 1.1, True, 1.5); m.mel('sopro', metal_, 32, 'C5:.5! D5:.5 E5:.5 G5:.5 F5:1! A5:.5 G5:.5 F5:.5! E5:.5 D5:.5 F5:.5', g=-17, pan=.1); m.mel('sopro', assobio, 38, 'E5:.5! G5:.5 C6:1!', g=-17, pan=.15, rev=-10)
    tenso(40, 46, MEN, .5); m.mel('sopro', metal_, 40.4, 'A4:1! C5:.5 B4:.5 F5:1! E5:.5 D5:.5 E5:1!', g=-17, pan=.1)
    tenso(46, 52, ['A2 E4 A4 C5', 'D2 F4 A4 D5'], 0.); tenso(52, 57, ['A#2 F4 A#4 D5', 'E2 E4 G#4 B4'], .8); m.mel('sopro', fagote, 49, 'A3:.5! G#3:.5 G3:.5 F#3:.5 F3:1!', g=-14); m.mel('sopro', metal_, 53, 'D5:.5! C#5:.5 D5:.5 F5:.5 E5:1!', g=-17)
    furtivo(57, 60, ['A2 E4 A4 C5'], 0.); m.mel('sopro', fagote, 62.6, 'E3:.7! D3:.7 C3:.7 B2:1.2', g=-14)
    m.mel('cordas', arco, 66.4, 'E3+B3:2.6', g=-24); m.mel('cordas', arco, 69, 'C3+G3+E4:2.2 G3+D4+B4:2', g=-17); m.mel('cel', celesta, 71.8, 'G5:.4! C6:.4 E6:.9!', g=-15)
    base(73, 80, ['F2 F4 A4 C5', 'G2 F4 G4 B4', 'C3 E4 G4 C5'], .8, True, .5); m.mel('cel', celesta, 73.4, 'C6:.5! A5:.5 F5:.5 A5:.5 B5:1! G5:.5 D6:.5 C6:1!', g=-16)
    base(80, 90, MAI, .9, True, .5); m.mel('sopro', assobio, 80.2, 'E5:.5! G5:.5 C6:1 B5:.5! G5:.5 D5:1 C5:.5! E5:.5 A5:1 F5:.5! A5:.5 C6:1.5!', g=-19, pan=.15, rev=-10); m.mel('cel', celesta, 89.8, 'C6:.3! E6:.3 G6:.6!', g=-14)
    tenso(91, 95, ['A2 E4 A4 C5'], -1.); m.mel('cel', celesta, 96.6, 'G5:.6 E6:.9', g=-17)
    base(98, 104, ['C3 E4 G4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4'], 1.1, True, 1.5); m.mel('sopro', metal_, 98, 'C5:.5! E5:.5 G5:1! A5:.5 G5:.5 C6:1! B5:.5 G5:.5', g=-16, pan=.1)
    furtivo(104, 108, ['F2 F4 A4 C5', 'G2 F4 G4 B4'], 1.); m.mel('sopro', fagote, 106.4, 'G3:.4! C4:.8!', g=-14)
    base(108, 113, ['C3 E4 G4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4'], 1.1, True, 1.); m.mel('sopro', assobio, 108.4, 'G5:.5! E5:.5 C5:.5 E5:.5 A5:1! B5:.5 G5:.5', g=-17, pan=.15, rev=-10)
    m.mudo = [(0, 26), (906, 936), (976, 1000), (1427, 1449), (1700, 1729)]
    return m
