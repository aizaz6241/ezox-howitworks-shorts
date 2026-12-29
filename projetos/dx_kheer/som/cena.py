# som/cena.py : sound of the car without brakes. Every effect lands on the frame where the picture shows it
import math
from sons import *
PISA = (452, 470, 484, 498, 514, 530, 546); TROCA = (913, 935, 965)
PANCADAS = ((285, 6, .5), (913, 6, .5), (935, 6, .5), (965, 6, .5), (1464, 9, .7), (1871, 10, .8))
CAM = -16; AMB = -4.5
def carro_s(d, v0=1., v1=1., sem=0):
    """old engine plus tyres on the road, v0 .. v1 = speed at the start and at the end"""
    t = T(d); u = np.linspace(v0, v1, len(t)); return norm(pb(.8 * norm(motor(d, 26, sem, [24 * v0, 24 * (v0 + v1) / 2, 24 * v1])) * (.55 + .45 * u) + .5 * norm(pf(branco(d, sem + 3), 60, 260)) * u, 240, 3))
def vento_c(d, sem=0): return norm(vento(d, sem, (120, 340)))
def panela(d=.9, f=520, sem=0): return norm(modos(d, [(f, 1, .28), (f * 1.52, .7, .34), (f * 2.41, .55, .22), (f * 3.62, .4, .16), (f * 5.1, .25, .10)], sem) + clique(d, 600, 9000, .005, sem) * 1.6)
def baque_p(sem=0): return norm(pb(baque(.24, 84, sem), 300, 3) + .10 * clique(.24, 400, 2400, .006, sem))      # shoe and pedal on the floor
def chacoalha(d=.5, sem=0): t = T(d); return norm(pf(branco(d, sem), 260, 1900) * (.5 + .5 * np.sin(2 * np.pi * 5.2 * t + sem)) ** 2 * np.minimum(1, t / .05) * np.clip((d - t) / .15, 0, 1) + .35 * np.sin(2 * np.pi * np.cumsum(230 + 90 * np.sin(2 * np.pi * 5.2 * t)) / SR) * np.exp(-t / .3))      # thick kheer moves
def catraca(n_=7, passo_=.045, sem=0):
    """handbrake: click by click"""
    x = np.zeros(n(n_ * passo_ + .12))
    for i in range(n_): c = norm(clique(.06, 1400, 8000, .006, sem + i) + .6 * modos(.06, [(1900 + 40 * i, 1, .02)], i)); k = n(i * passo_); x[k:k + len(c)] += c[:len(x) - k]
    return norm(x)
def marcha_s(sem=0): return norm(np.concatenate([clique(.05, 500, 3600, .010, sem), np.zeros(n(.03)), clique(.10, 200, 2200, .018, sem + 1) * 1.4]))
def ronca(d=.75, f0=38, f1=62, sem=0): t = T(d); return norm(motor(d, f0, sem, [f0, f1, f1 * .92, f0 * 1.1])) * np.minimum(1, t / .03) * np.clip((d - t) / .3, 0, 1)      # engine howls after a gear change
def muu(d=1.1, f=112, sem=0):
    t = T(d); fr = f * (1 + .32 * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.2); p = np.cumsum(fr) / SR % 1; x = (p < .32) - .32; a = np.sin(np.pi * np.clip(t / d, 0, 1)) ** .6; return norm(pf(x + .06 * branco(d, sem), 130, 900) + .7 * pf(x, 480, 760)) * a
def buzina(d=.35, f=(415, 523)): t = T(d); return norm(pf(sum(np.sign(np.sin(2 * np.pi * g * t)) for g in f), 300, 2600) * np.minimum(1, t / .01) * np.clip((d - t) / .05, 0, 1))
def pingo(f=900): t = T(.22); return np.sin(2 * np.pi * np.cumsum(f + 900 * np.exp(-((t - .03) / .02) ** 2) - 500 * t) / SR) * np.exp(-t / .05)
def melado(d=.7, sem=0): t = T(d); return norm(pf(branco(d, sem), 180, 1500) * np.exp(-t / .13) + .7 * np.sin(2 * np.pi * np.cumsum(170 - 110 * t / d) / SR) * np.exp(-t / .10) + .5 * np.pad(crepita(d - .1, 40, sem, .4, 500, 2800), (n(.1), 0))[:len(t)])      # splat
def campainha(): t = T(.7); return norm(sum(np.sin(2 * np.pi * f * t) * a for f, a in ((2350, 1), (3520, .6), (5200, .3))) * (np.exp(-t / .10) + .8 * np.exp(-np.clip(t - .16, 0, 9) / .12) * (t > .16)))
def efeitos(X):
    X.amb(carro_s(4.7, 1.1, 1.1, 1), 0, 139, -27, .1); X.amb(vento_c(4.7, 2), 0, 139, -30, -.2); [X(baque_p(i), q, -19, -.2) for i, q in enumerate((26, 48, 98))]; X(pop(420, 1150), 66, -20, .3); X(brilho_(('E6', 'A6')), 98, -24, .3)
    X.amb(carro_s(4.2, 1., 1., 3), 130, 248, -31); X(chacoalha(.6, 2), 166, -21, .2); X(chacoalha(.5, 3), 190, -23, .2); X(pop(480, 1300), 199, -19, .2)
    X.amb(carro_s(2.6, 1., 1., 5), 240, 311, -34); X(norm(zunido(.18, 600, 2000, 2)), 245, -24); X(timpano(41, 1.1), 285, -13); X(tinido(1700, .4, 3), 286, -21)
    X.amb(carro_s(5.2, 1.1, 1.3, 7), 300, 452, -26); X.amb(vento_c(5.2, 8), 300, 452, -29); X(norm(passa(.9, .4, 300, 1600, .8, 3)), 330, -18, -.4); X(buzina(.22), 344, -26, .6); X(buzina(.22), 354, -27, .6); X(norm(zunido(.6, 300, 900, 6)), 384, -27); X(muu(.55, 108), 436, -23)
    X.amb(carro_s(4.4, 1.1, 1.2, 9), 443, 566, -28); [X(baque_p(i), a + 3, -18, .15) for i, a in enumerate(PISA)]; X(gemido(.5, 180, 1.5, 4, .8), 512, -21)
    X.amb(carro_s(3.2, 1.2, 1.2, 11), 556, 648, -31); [X(baque_p(i + 3), a, -19, -.2) for i, a in enumerate(range(568, 636, 12))]; X.amb(risada(.9, 3, 280, .15), 606, 634, -25, .4); X.amb(aplauso(1.6, 3, 14), 584, 632, -33, .3)
    X.amb(carro_s(4.4, 1.2, 1.2, 13), 636, 768, -29); X(norm(passa(.25, .1, 500, 2000, .8, 3)), 660, -25); X(catraca(2, .06), 684, -14, .1); X(chacoalha(.9, 5), 700, -13, .2); X(timpano(43, 1.0), 716, -16); X(norm(zunido(.25, 1800, 600, 2)), 728, -20)
    X(melado(.8, 3), 764, -12, -.1); X(panela(.8, 480, 3), 766, -19, -.2); [X(panela(.4, 480 + 30 * i, i), q, -26, -.2) for i, q in enumerate((778, 787, 793))]; X.amb(gente_(2.6, 9, 4), 830, 899, -36, .2); X(brilho_(('G5', 'B5', 'D6', 'G6')), 850, -19); X.amb(viva(1.3, 5, 14), 852, 886, -28, .2); X(gemido(.7, 190, .6, 6, .5), 800, -24, -.4)
    X.amb(carro_s(5.2, 1.15, .6, 15), 886, 1036, -28); [(X(marcha_s(i), a - 3, -11, .1), X(ronca(.75, 36 + 4 * i, 66 + 7 * i, i), a + 1, -13, 0)) for i, a in enumerate(TROCA)]; [X(pop(420 + 90 * i, 1100 + 150 * i), a + 1, -22, -.4) for i, a in enumerate(TROCA)]; [X(chacoalha(.4, i + 7), a + 3, -22, .3) for i, a in enumerate(TROCA)]; X.amb(vapor(1.3, 5, .1, .7), 980, 1020, -25); X(campainha(), 996, -18, .6)
    X.amb(carro_s(5., .6, .25, 17), 1024, 1180, -30); [X(catraca(1, .05, i), q, -15 + (i % 2), 0) for i, q in enumerate(range(1098, 1170, 7))]; X(gemido(1.3, 120, .85, 6, .5), 1110, -24); X(muu(.7, 100, 3), 1046, -21, .3); [X(np.concatenate([baque(.12, 62, i), np.zeros(n(.02))]), q, -19) for i, q in enumerate(range(1040, 1168, 16))]
    X.amb(carro_s(2.9, .3, .05, 19), 1162, 1248, -29); X.amb(freada(1.0, 4), 1206, 1246, -24, -.2); X(gemido(.45, 210, .6, 3, .7), 1236, -17, -.3); X(baque(.3, 60, 3), 1246, -15, -.2); X(pop(480, 1250), 1224, -18); X(norm(pf(branco(.4, 6), 300, 2200)) * np.sin(np.pi * T(.4) / .4), 1250, -22, .4); X(np.concatenate([gemido(.18, 300, 1.8, 2, .8), np.zeros(n(.02))]), 1263, -22, .4)
    X(chacoalha(.7, 12), 1264, -17); X(gemido(.8, 420, 1.7, 5, .9), 1282, -25); X(pingo(800), 1314, -15); X(brilho_(('C6', 'E6', 'G6', 'C7')), 1322, -17)
    X(norm(passa(.7, .3, 260, 1300, .9, 4)), 1340, -22, -.2); X(brilho_(('G5', 'C6', 'E6', 'G6'), .07, 1.6), 1358, -17, .3); X(tinido(2300, .7, 5), 1392, -24, .3)
    X.amb(carro_s(1.4, 1.2, 1.2, 21), 1430, 1466, -26); X(catraca(6, .022, 3), 1457, -9); X(pancada(130, .8, .8, 4), 1464, -12); X.amb(freada(1.2, 8), 1465, 1494, -10, -.1); X.amb(freada(3.6, 9), 1494, 1602, -21, -.1); X.amb(rolar(4.4, 5, (60, 320)), 1465, 1604, -24); X(norm(passa(1.2, .6, 240, 1500, .8, 5)), 1552, -14); X(melado(.7, 6), 1566, -16, .2); X(panela(.7, 560, 4), 1584, -22, .3); X.amb(freada(.8, 11), 1582, 1612, -22, -.6); X(campainha(), 1586, -24, -.6); X(baque(.4, 60, 6), 1604, -17)
    [X(baque(.14, 130, i), q, -21, .1) for i, q in enumerate((1636, 1648, 1659, 1671))]; X(brilho_(('E6', 'G6', 'B6')), 1634, -21, .2); X(norm(zunido(.2, 700, 2100, 4)), 1735, -20, -.3); X(madeira(420, .25, 3), 1740, -17, -.3); X(tinido(1500, .4, 2), 1741, -23, -.3); X(np.concatenate([clique(.04, 1500, 7000, .008, 3), np.zeros(n(.04))]), 1760, -21, .3)
    [X(panela(.12, 700 + 25 * (i % 3), i), q, -27 + .12 * i, .3) for i, q in enumerate(range(1796, 1842, 3))]; X(gemido(.8, 170, 1.8, 7, .9), 1812, -19, .3); X(norm(passa(.9, .55, 250, 1900, .8, 6)), 1842, -14); X(panela(1.3, 430, 5), 1871, -5); X(melado(.8, 9), 1872, -9); X(baque(.35, 84, 4), 1871, -11); [X(pingo(700 + 90 * (i % 3)), q, -19 - i * .6, .2 * (-1) ** i) for i, q in enumerate((1885, 1892, 1898, 1904, 1908))]
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', banjo if i % 2 else pizz, i + .5, c[1:], .3, .8, g=-17 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .5, g=-15 + g); t('perc', bloco, i + .75, None, None, .45, g=-24 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g); t('perc', ganza, i + .25, None, None, .35, g=-27 + g)
    def corre(b0, b1, AC, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); [t('baixo', baixo, i + k, c[0], .3, .9 - .3 * (k > 0), g=-12 + g) for k in (0, .5)]; [t('dedo', pizz, i + k, c[1 + int(k * 4) % 3], .2, .7, g=-18 + g, pan=.2) for k in (0, .25, .5, .75)]; t('perc', bumbo, i, None, None, .9, g=-14 + g); t('perc', caixa_, i + .5, None, None, .5, g=-24 + g); t('perc', ganza, i + .25, None, None, .4, g=-27 + g); t('perc', ganza, i + .75, None, None, .4, g=-27 + g)
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2); t('perc', ganza, i + .5, None, None, .5, g=-27 + g)
    def dhol(b0, b1, AC, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .5, 1., g=-11 + g); m.ac('dedo', banjo, i + .5, c[1:], .25, .8, g=-17 + g, pan=.2)
            for k, v in ((0, 1.), (.5, .55), (.75, .8)): t('perc', bumbo, i + k, None, None, v, g=-13 + g)
            for k, v in ((.25, .7), (.5, .9), (1 - .125, .5)): t('perc', bloco, i + k, None, None, v * .6, g=-22 + g)
    AM = ['A2 E4 A4 C5', 'F2 C4 F4 A4', 'D3 F4 A4 D5', 'E3 G#4 B4 E5']; CC = ['C3 E4 G4 C5', 'A2 E4 A4 C5', 'F2 C4 F4 A4', 'G2 D4 G4 B4']
    corre(2, 9, AM, -1.); m.mel('sopro', fagote, 4.4, 'A3:.5! C4:.5 E4:.5 D#4:.5 E4:1!', g=-18); furtivo(9, 16, CC, .2); m.mel('sopro', assobio, 9.4, 'G4:.5! C5:.5 E5:.5 G5:1! E5:.5 D5:.5 C5:1!', g=-21, rev=-9); m.mel('cordas', arco, 19, 'E3+G#3+D4:1', g=-17, trem=.5)
    corre(20, 28, AM, -2.); m.mel('sopro', metal_, 21, 'A4:.5! B4:.5 C5:1! E5:.5 D5:.5 C5:.5 B4:.8!', g=-17); m.mel('sopro', fagote, 28, 'E3:.75! D#3:.75 D3:1!', g=-20)
    corre(30, 37, AM, -2.); m.mel('cordas', arco, 30, 'A3+E4:2 A#3+E4:2 B3+F4:2 C4+F#4:1.2', g=-24, trem=.4)
    dhol(37, 42, CC, .6); m.mel('dedo', banjo, 37.5, 'G5:.25! A5:.25 G5:.25 E5:.25 G5:.5! C6:.25 B5:.25 A5:.5! G5:.25 E5:.25 D5:.25 E5:.25 G5:.5! C6:.5!', g=-15)
    furtivo(43, 47, AM, .2); m.rufo(672, 712, g=-20, pas=3.2); m.mel('cordas', arco, 47.8, 'D#3+A3+C4:1.6', g=-17, trem=.6)
    m.mel('cordas', arco, 51.4, 'A3+E4:2 F3+C4:2 D3+A3:1.6', g=-19); m.mel('sopro', assobio, 52.6, 'E5:1! D5:.5 C5:.5 B4:1 A4:1.4!', g=-20, rev=-7); base(56, 59, CC, .8, True, -.4); m.mel('cel', celesta, 56.2, 'G5:.5! C6:.5 E6:.5 G6:.5 E6:.5 C6:.5!', g=-18)
    corre(60, 66, ['D3 F4 A4 D5', 'E3 G#4 B4 E5', 'F3 A4 C5 F5', 'G3 B4 D5 G5'], .2); m.mel('sopro', metal_, 60.8, 'D4:.75! E4:.75 F4:1! G4:1 A4:1.2!', g=-17); base(66, 69, CC, .8, True, -.4); m.mel('sopro', assobio, 66.2, 'E5:.5! G5:.5 C6:1!', g=-20, rev=-8)
    m.mel('cordas', arco, 69, 'A3+C4:2 A3+D#4:2 A#3+E4:2 B3+F4:1.8', g=-19, trem=.5); m.mel('cel', celesta, 69.5, 'E6:1 -:1 F6:1 -:1 F#6:1 -:1 G6:1', g=-23); m.rufo(1190, 1244, g=-20, pas=3.)
    m.mel('sopro', fagote, 83.6, 'E3:.5! C3:.6!', g=-18); m.mel('cordas', arco, 85.4, 'E4+B4:1 F4+C5:1.', g=-22, trem=.6); base(88, 95, CC, .85, True, -.6); m.mel('cel', celesta, 88.2, 'E6:.5! G6:.5 C7:1! B6:.5 G6:.5 E6:1! F6:.5 A6:.5 G6:1!', g=-19)
    furtivo(96, 97, AM, .3); m.mel('cordas', arco, 97.8, 'E3+A#3+E4:2 F3+B3+F4:2 F#3+C4+F#4:2 G3+C#4+G4:2.6', g=-18, trem=.6); m.rufo(1470, 1560, g=-22, pas=3.)
    dhol(109, 117, CC, .4); m.mel('dedo', banjo, 109.2, 'C6:.5! B5:.25 A5:.25 G5:.5 E5:.5 G5:.5! A5:.5 C6:1! D6:.5! C6:.5 A5:.5 G5:.5 E5:.5 G5:.5!', g=-16); m.mel('sopro', metal_, 113, 'G4:.5! C5:.5 E5:1! D5:.5 E5:.5 C5:.6!', g=-18)
    m.mel('cordas', arco, 119.4, 'E3+A#3+D#4:1.6 F3+B3+E4:1.4', g=-18, trem=.7); m.mel('sopro', fagote, 125.4, 'G3:.25! G3:.25 C3:1!', g=-15); t('perc', bumbo, 125.9, None, None, 1., g=-13)
    m.mudo = [(0, 26), (281, 300), (728, 764), (1164, 1170), (1246, 1254), (1755, 1788), (1864, 1880)]
    return m
