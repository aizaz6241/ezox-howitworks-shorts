# som/cena.py : sound of the helicopter story. The engine is heard only while the green lamp is on; when it dies there is wind and the soft beat of the blades. Engine, rotor and wind stay under 250 Hz
from sons import *
PANCADAS = ((101, 8, .6), (739, 7, .5), (1040, 9, .6), (1152, 7, .5), (1528, 10, .6))
CAM = -16
AMB = -4.5
def rotor_s(d, f0=12., sem=0, var=None): return norm(pf(helice(d, f0, sem, var), 35, 230))
def motor_h(d, sem=0): return norm(pf(motor(d, 34, sem), 40, 250))
def vento_h(d, sem=0, f=(70, 240)): return norm(vento(d, sem, f))
def tosse(sem=0): return norm(.9 * pancada(120, .5, .6, sem) * 1. + .7 * explode(.5, sem)[:n(.5)] * np.exp(-T(.5) / .12))
def girando(d, r0=4., r1=16., sem=0):
    """paper wheel in the wind: soft flutter that gets faster"""
    t = T(d); ph = 2 * np.pi * np.cumsum(np.linspace(r0, r1, len(t))) / SR; return norm(pf(branco(d, sem), 1800, 5200) * (.5 + .5 * np.sin(ph)) ** 4) * np.hanning(n(d)) ** .3
def tranca(): return norm(tinido(1900, .35, 3) + clique(.35, 1400, 7000, .008, 4) * 1.4 + madeira(240, .35, 5) * .6)
def passarinho(sem=0): d = .30; t = T(d); f = 3300 + 700 * np.sin(2 * np.pi * (9 + sem) * t) - 900 * t; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .12) * np.minimum(1, t / .01)
def efeitos(X):
    X.amb(motor_h(3.6, 2), 0, 101, -27, .1); X.amb(rotor_s(4.4, 12, 3), 0, 130, -24, .2)
    X(tranca(), 100, -13, 0); X(norm(passa(.7, .1, 700, 160, .8, 3)), 102, -17); X(pop(620, 260), 106, -19)
    X.amb(rotor_s(6.8, 10, 5), 124, 304, -25, .2); X.amb(vento_h(6.8, 4), 104, 310, -22, .8); X(espanto(.7, 4), 126, -18, .3); X(norm(zunido(.4, 500, 1900, 3)), 214, -20, .3); X(baque(.3, 110, 3), 225, -15, .3); X(boing(.5, 210), 227, -19, .3)
    X(tranca(), 303, -16); X.amb(motor_h(3.4, 6), 304, 404, -27, .3); X.amb(rotor_s(3.4, 12, 7), 304, 404, -25, .3); X(assobio_cai(.35, 1100, 480, 3), 316, -23, .3); X(norm(fibra(.25, 4)), 327, -19, .3); X(pop(300, 520), 398, -18)
    X.amb(vento_h(3.4, 9), 400, 492, -32, .3); [X(passarinho(i), q, -29, p) for i, (q, p) in enumerate(((402, .6), (434, -.5), (489, .5), (568, -.6), (668, .6)))]; X(pop(300, 520), 488, -18); X(passo(3, 180), 487, -24)
    X(pop(520, 1200), 500, -21, .3); X(girando(1.6, 3, 7, 2), 494, -27, .3); X(moeda(.5), 548, -24); X(brilho_(('E6', 'G#6', 'B6')), 566, -20, -.1); [X(passo(q, 190), q, -25, -.3) for q in (566, 574)]
    X(madeira(520, .2, 4), 611, -17, -.1); X(girando(2.2, 3, 15, 5), 620, -25, -.1); X(pop(260, 420), 641, -22, -.2); X(brilho_(('B5', 'E6')), 668, -22)
    X.amb(vento_h(3.4, 12), 672, 767, -33, .3); X(norm(crepita(.3, 80, 5, .2, 2200, 8000)), 700, -25, .2); X(tranca(), 739, -11); X(tinido(1500, .5, 7), 745, -21); X(risada(.6, 4, 150), 764, -19, .3)
    X.amb(motor_h(6.2, 14), 767, 947, -28, .2); X.amb(rotor_s(6.2, 12, 15), 767, 947, -26, .2); [X(tinido(3000 + 200 * i, .25, i), q, -27, .4) for i, q in enumerate((772, 788, 803))]; X(norm(fibra(.2, 6)), 818, -21, .3); X(risada(.7, 5, 150), 850, -18, .3); X(norm(pf(branco(.7, 3), 700, 3200)) * np.hanning(n(.7)) ** .6, 909, -23, -.3); X(girando(1.3, 6, 20, 8), 914, -24, -.5); X(brilho_(('G#6', 'B6')), 940, -23, -.4)
    X.amb(motor_h(3.3, 18), 945, 1040, -24, .2); X.amb(rotor_s(4.4, 12, 19), 945, 1076, -24, .2); [X(tosse(i), q, g, .1) for i, (q, g) in enumerate(((1000, -15), (1010, -15), (1019, -14), (1031, -12)))]; X(norm(passa(1.0, .1, 420, 90, .8, 6)), 1040, -12); X(baque(.5, 60, 4), 1041, -12); X.amb(vento_h(2.0, 20), 1040, 1080, -25, .3)
    X.amb(vento_h(6., 22), 1072, 1250, -23, .3); X.amb(rotor_s(6., 9, 23), 1072, 1250, -27, .2); [X(norm(fibra(.10, i)), q, -25, .3) for i, q in enumerate(range(1068, 1116, 7))]; X(gemido(.4, 150, .7, 3, .5), 1148, -19); X(baque(.35, 80, 5), 1164, -11); X.amb(vento_h(3., 25, (90, 250)), 1180, 1380, -16, .6); X(assobio_cai(1.3, 1500, 420, 4), 1240, -22); X(tinido(2700, .4, 5), 1202, -24, .3)
    X.amb(rotor_s(4.6, 12, 27), 1245, 1380, -21, .3); [X(norm(passa(.16, .05, 160, 420, .8, i)), q, -21, .3 * (-1) ** i) for i, q in enumerate(range(1318, 1376, 8))]
    X.amb(rotor_s(5.4, 12, 29, (9, 13, 15, 9)), 1377, 1545, -21, .2); X.amb(vento_h(3., 30), 1377, 1455, -24, .3); X(gemido(.5, 120, 1.5, 6, .6), 1449, -18); X(norm(passa(1.4, .8, 110, 250, .9, 7)), 1456, -15); X(capim(1.2, 4), 1500, -25); X(baque(.5, 64, 6), 1527, -11); X(brilho_(), 1534, -18); X(grasnido(.5, 96, 4), 1543, -21, .5)
    X.amb(vento_h(4.8, 32), 1543, 1684, -26, .3); X(girando(4.4, 8, 12, 9), 1546, -29, -.2); X(pop(420, 1000), 1566, -21, -.2); X(norm(zunido(.6, 300, 1100, 5)), 1614, -21); X.amb(rotor_s(2.8, 10, 33), 1612, 1690, -25, .1)
    X.amb(vento_h(3.6, 35), 1684, 1795, -33, .3); [X(norm(crepita(.14, 120, i, .1, 1800, 7000)), q, -24, -.2) for i, q in enumerate((1734, 1742, 1750))]; X(espanto(.5, 6), 1785, -18, .2); [X(passarinho(i + 4), q, -30, p) for i, (q, p) in enumerate(((1690, .5), (1727, -.5), (1786, .6)))]
    X(girando(3.2, 5, 9, 12), 1797, -26, .2); X(papel(.5, 4), 1852, -27, -.3); X(viva(.9, 5, 10), 1892, -20, -.3); X(brilho_(('E6', 'A6', 'C#7')), 1893, -19)
    X.amb(motor_h(3.6, 2), 1895, 1993, -27, .2); X.amb(rotor_s(3.6, 12, 3), 1895, 1993, -24, .2); X(pop(300, 520), 1946, -21, .2)
def musica(Mu):
    m = Mu(15, 0); t = m.toca
    def base(b0, b1, AC, bv=1., perc=True, g=0.):
        for i in range(b0, b1):
            c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .7, .9 * bv, g=-11 + g); m.ac('dedo', banjo if i % 2 else pizz, i + .5, c[1:], .3, .8, g=-17 + g, pan=.2)
            if perc: t('perc', bumbo, i, None, None, .9 if i % 2 == 0 else .55, g=-15 + g); t('perc', bloco, i + .5, None, None, .4, g=-25 + g); t('perc', ganza, i + .5, None, None, .6, g=-24 + g); t('perc', ganza, i + .25, None, None, .4, g=-27 + g)
    def furtivo(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .4, .8, g=-12 + g); m.ac('dedo', pizz, i + .5, c[1:3], .2, .7, g=-17 + g, pan=.2); t('perc', ganza, i + .5, None, None, .5, g=-27 + g)
    def tenso(b0, b1, AC, g=0.):
        for i in range(b0, b1): c = AC[((i - b0) // 2) % len(AC)].split(); t('baixo', baixo, i, c[0], .8, 1., g=-10 + g); t('baixo', baixo, i + .5, c[0], .4, .7, g=-14 + g); m.ac('cordas', arco, i, c[1:], .9, .9, g=-20 + g); t('perc', bumbo, i, None, None, 1., g=-13 + g); t('perc', caixa_, i + .5, None, None, .7, g=-23 + g)
    MA = ['D3 F#4 A4 D5', 'B2 F#4 B4 D5', 'G2 D4 G4 B4', 'A2 E4 A4 C#5']; ME = ['D3 F4 A4 D5', 'A#2 F4 A#4 D5', 'G2 D4 G4 A#4', 'A2 E4 A4 C#5']
    furtivo(2, 7, MA, .2); m.mel('sopro', assobio, 2.2, 'A5:.5! B5:.25 A5:.25 F#5:.5 A5:.5 D6:1! C#6:.5 B5:.5 A5:.7!', g=-20, rev=-9)
    m.mel('cordas', arco, 8.6, 'D3+A3:2.6 C#3+G#3:2.6 C3+G3:2.2', g=-20, trem=.5); m.mel('sopro', fagote, 9., 'D4:.5! F4:.5 E4:.5 D#4:.5 D4:1! A#3:.5 A3:1!', g=-18); m.rufo(150, 212, g=-23, pas=3.4)
    furtivo(20, 24, MA, 0.); m.mel('sopro', assobio, 20.3, 'F#5:.5 A5:.5 D6:.5! A5:.5 B5:.8!', g=-21, rev=-9)
    base(27, 32, ME, 1., True, -.2); m.mel('sopro', fagote, 27.2, 'D4:.5! D4:.5 F4:.5 E4:.5 D4:1! A#3:.5! A3:.5 D4:.8!', g=-18)
    base(33, 38, MA, .9, True, .2); m.mel('sopro', assobio, 33, 'D5:.5! F#5:.5 A5:.5 F#5:.5 B5:1! A5:.5 F#5:.5 G5:.5! B5:.5 A5:.8!', g=-18, rev=-10)
    base(38, 44, MA, .8, False, 0.); m.mel('cel', celesta, 38.4, 'A5:.5 D6:.5 F#6:1! D6:.5 B5:.5 D6:1! G5:.5 B5:.5 D6:1! C#6:1', g=-19)
    furtivo(45, 50, ME, .4); m.mel('sopro', fagote, 45.1, 'D4:.5! E4:.5 F4:.5 D4:.5 A#3:1! D4:.5 C#4:.5 D4:.6!', g=-17)
    base(51, 56, ME, 1., True, .2); m.mel('sopro', metal_, 51.2, 'D4:.5! F4:.5 A4:.5 G4:.5 F4:.5! E4:.5 D4:.5 E4:.5 F4:.7!', g=-18)
    furtivo(57, 62, MA, 0.); m.mel('sopro', assobio, 57.3, 'A5:.5! D6:.5 C#6:.5 A5:.5 F#5:1! G5:.5 A5:.5 B5:.7!', g=-21, rev=-9)
    m.mel('cordas', arco, 63.2, 'D4+A4:2 B3+F#4:1.6', g=-22); m.mel('cel', celesta, 63.4, 'A5:.5 D6:.5 F#6:.5 A6:1!', g=-21)
    tenso(72, 77, ME, -.6); m.rufo(1112, 1168, g=-21, pas=3.2)
    tenso(78, 91, ME, .8); m.mel('sopro', metal_, 78.4, 'D5:1! A#4:.5 A4:.5 D5:1! F5:.5 E5:.5 D5:1! C#5:.5 D5:.5 G5:1! F5:.5 E5:.5 F5:.5! D5:.5 A4:1! A#4:.5 A4:.5', g=-17, pan=.1)
    m.mel('cordas', arco, 92, 'D3+A3:2 A#2+F3:2 G2+D3:1.5', g=-18, trem=.6); m.rufo(1390, 1446, g=-21, pas=3.); m.mel('cordas', arco, 97.2, 'G3+B3+D4:2 A3+C#4+E4:2', g=-18); m.mel('cel', celesta, 102., 'F#5:.25 A5:.25 D6:.25 F#6:1!', g=-16)
    m.mel('cordas', arco, 103.3, 'D4+A4:2.2 B3+F#4:2.2 G3+D4:2.2 A3+E4:2', g=-22); m.mel('cel', celesta, 103.6, 'D6:.5 A5:.5 F#5:.5 A5:.5 D6:.5! B5:.5 F#5:.5 B5:.5 G5:.5! B5:.5 D6:.5 G6:.5 A5:.5! C#6:.5 E6:1', g=-19)
    furtivo(112, 118, MA, .2); m.mel('sopro', assobio, 112.4, 'F#5:.5! A5:.5 D6:.5 C#6:.5 B5:1! D6:.5 B5:.5 A5:.5! F#5:.5 A5:1!', g=-20, rev=-9)
    base(120, 126, MA, 1., True, .3); m.mel('sopro', assobio, 120, 'D5:.5! F#5:.5 A5:.5 F#5:.5 B5:1! A5:.5 F#5:.5 G5:.5! B5:.5 A5:.5 F#5:.5 D5:.8!', g=-17, rev=-10); m.mel('dedo', banjo, 120.2, 'A4:.5 D5:.5 F#5:.5 A5:.5 B4:.5 D5:.5 F#5:.5 B5:.5', g=-19)
    furtivo(127, 131, ME, .2); m.mel('sopro', fagote, 127, 'D4:.5! F4:.5 E4:.5 D#4:.5 D4:1!', g=-18); m.rufo(1950, 1986, g=-22, pas=3.)
    m.mudo = [(0, 26), (97, 122), (262, 276), (352, 404), (1036, 1076), (1372, 1380), (1526, 1532)]
    return m
