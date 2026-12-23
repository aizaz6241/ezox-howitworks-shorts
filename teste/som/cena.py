from sons import *
PANCADAS = ((72, 10, .5), (258, 9, .35))
CAM = -13
def ondas(d, sem=0): t = T(d); return norm(pf(branco(d, sem), 180, 2600) * (.45 + .55 * np.sin(2 * np.pi * t / 2.6 + sem) ** 2))
def oinc(sem=0, f=1.): d = .20; t = T(d); fr = (150 + 60 * np.sin(np.pi * t / d)) * f; ph = np.cumsum(fr) / SR % 1; return norm(pf((ph < .22) - .22 + .30 * branco(d, sem), 300, 2300)) * np.sin(np.pi * t / d) ** .7
def efeitos(X):
    X.amb(norm(vento(5.0, 1)), 0, 145, -29); X.amb(ondas(4.0, 1), 127, 240, -25); X.amb(norm(vento(3.0, 4)), 224, 296, -28)
    for i, q in enumerate((2, 10, 27, 36, 50, 60)): X(oinc(i, 1. + .08 * (i % 3)), q, -19, -.35)
    for i, q in enumerate(range(5, 70, 7)): X(fibra(.12, i), q, -24, -.3)
    for q in (4, 10, 16, 21): X(passo(q), q, -20, .4)
    X(pop(500, 1300), 15, -14, .2); X(tinido(1500, .2), 47, -22, .2); X(madeira(420, .2), 48, -20, .2)
    X(tiro(2), 72, -6, .05); X(oinc(9, 1.9), 74, -13, -.3); X(baque(.4, 62, 1), 88, -12, -.2); X(boing(.4, 210), 91, -21, -.2); X(pop(300, 700), 90, -18, -.3)
    for q in range(130, 154, 6): X(passo(q, 160), q, -16, -.3); X(passo(q + 1, 180), q + 2, -19, .1)
    for i, q in enumerate((197, 202, 207, 212, 217)): X(pop(380 + 90 * i, 900 + 160 * i), q, -13, -.4 + .2 * i)
    X(sino(mid('E5'), 1.6), 188, -22, .4); X(norm(zunido(.4, 500, 1800)), 262, -20); X(brilho_(), 266, -17); X(oinc(3, 1.1), 285, -14)
def musica(Mu):
    m = Mu(13.5, 0); t = m.toca
    for i in range(10):
        c = ['C3 E4 G4 C5', 'F2 F4 A4 C5', 'G2 F4 G4 B4'][(i // 2) % 3]; t('baixo', baixo, i, c.split()[0], .6, .9, g=-12); m.ac('dedo', pizz, i + .5, c.split()[1:], .3, .8, g=-16, pan=.2); t('perc', bumbo, i, None, None, .7, g=-17)
    m.mel('sopro', assobio, 0, 'G4:.5! C5:.5 E5:.5 C5:.5 F5:.5! E5:.5 D5:.5 C5:.5 D5:.5! B4:.5', oit=1, g=-20, pan=.15, rev=-10)
    for i in range(10, 17):   # march
        c = ['A2 E4 A4 C5', 'E2 E4 G#4 B4', 'A2 E4 A4 C5', 'F2 F4 A4 C5', 'G2 G4 B4 D5', 'G2 G4 B4 D5', 'E2 E4 G#4 B4'][i - 10]; t('baixo', baixo, i, c.split()[0], .8, 1., g=-10); m.ac('cordas', arco, i, c.split()[1:], .9, .9, g=-19); t('perc', bumbo, i, None, None, 1., g=-13)
    m.rufo(136, 228, g=-21, pas=3.4, cresce=True); m.mel('sopro', metal_, 11, 'A4:.5! A4:.5 C5:.5 E5:1! D5:.5 C5:.5 F5:1! D5:.5 G5:1.2!', g=-19, pan=.1)
    m.mel('cordas', arco, 17.1, 'A3+C4+E4:2.2', g=-19); m.mel('cel', celesta, 19.9, 'C6:.25! E6:.25 G6:.25 C7:1.2!', g=-13)
    return m
