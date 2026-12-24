# mundo.py : one place per scene
from rua3d import *
from carro2d_num import no_carro
from plano import CLIPES
Q_ = lambda c: CLIPES[c]['q']
def fixo(farois=2.5, fio_=True, **k): v, d = carro_t(farois=farois, **k); fio_ and fio_c(); return v, d
def fogo_luz(c, forca, p=(.05, -1.25, 1.7)):
    """flickering light of the burning hood; forca(q) 0..1"""
    q0, q1 = Q_(c); L_ = luz(p, 0, '#FF8A2E', .35, True)
    for q in range(q0 - 2, q1 + 3): L_.data.energy = 210 * forca(q) * (.75 + .18 * math.sin(q * 1.7) + .12 * math.sin(q * 3.1)); L_.data.keyframe_insert('energy', frame=q)
    reta(L_.data)
def porta(d, f, c): q0, q1 = Q_(c); tomba(d['porta'], lambda q: ((.68, 0, 0), (0, 0, f(q))), q0, q1)
def A1(c='A1'): rua_t(); fixo(); fogo_luz(c, lambda q: 1.)
def Q1(): A1('Q1')
def B1(): jardim(*Q_('B1')); seis((-1.02, 1.35, 1.12), .82)
def C1():
    rua_t(tras=False, quebrado=False, y0=-80, y1=60); q0, q1 = Q_('C1'); v, d = carro_t(plano.pose_C1(q0)); tomba(v, plano.pose_C1, q0, q1); tomba(d['volante'], lambda q: ((.30, .40, .97), (0, -1.05, .16 * math.sin(q * .16))), q0, q1); [N.arvore((x, y, -.05), s, 20 + i) for i, (x, y, s) in enumerate(((-6.6, 50, 1.4), (9.8, 47, 1.4), (-7, 60, 1.6), (10, 58, 1.6)))]
def C2():
    rua_t(); q0, q1 = Q_('C2'); v, d = carro_t(plano.pose_C2(q0)); tomba(v, plano.pose_C2, q0, q1); anda_rodas(d['rodas'], lambda q: 8.6 - plano.pose_C2(q)[0][1], q0, q1); a, b = isol((POX, 3., 0), i=2), isol((POX, -19., 0), i=2); T = np.linspace(0, 1, 90); L0 = np.array([a + (b - a) * t - [0, 0, 3.2 * t * (1 - t)] for t in T]); L1 = suaviza(CAIDO, 90); L1 = L1 + (a - L1[0]) * np.exp(-T * 14)[:, None]
    def f(q):
        k = plano.solto(q); w = np.clip(k * 1.25 - .25 * (1 - T), 0, 1)[:, None]; P = L0 * (1 - w) + L1 * w; b_ = q - 275
        if q >= 254 and k < 1: P = P + np.stack([.35 * np.sin(T * 9 + q * .4) * T * (1 - k), 0 * T, .30 * np.sin(T * 7 - q * .5) * T * (1 - k)], 1)
        if b_ > 0: P = P + np.stack([0 * T, 0 * T, np.where(T < .45, .10 * np.sin(T * 16 - b_ * .9) * math.exp(-b_ * .14) * np.sin(T / .45 * np.pi), .16 * np.abs(np.sin(b_ * .45)) * math.exp(-b_ * .16) * np.clip((T - .62) * 4, 0, 1))], 1)
        return P
    cabo_vivo(f, n=90)
def D1(): rua_t(); fixo()
def D2(): rua_t(); fixo(); luz((.1, -.9, 1.5), 10, '#FFF0DC', .3)
def fone_t(): return telefone((.02, -.50, 1.00), (0, 0, math.pi), .80)
def D3(): rua_t(tras=True, casas=(3, 7)); fixo(); fone_t(); luz((-.25, .35, 1.45), 9, '#FFF0DC', .3)
def E1(): rua_t(tras=True, casas=(0, 3)); fixo()
def E2(): rua_t(); fixo()
def F1(): rua_t(tras=True, casas=(3, 7), quebrado=True)
def F2(): rua_t(tras=True, casas=(3, 7))
def F3(): rua_t(); fixo(); luz((.1, -.9, 1.5), 10, '#FFF0DC', .3)
def F4(): F1()
def H1(): rua_t(); fixo(); fogo_luz('H1', lambda q: lisa((q - 712) / 14))
def H2(): rua_t(tras=True, casas=(0, 3)); fixo(); fogo_luz('H2', lambda q: 1.)
def I0(): rua_t(tras=True, casas=(3, 7)); fixo(); fone_t(); luz((-.25, .35, 1.45), 9, '#FFF0DC', .3); fogo_luz('I0', lambda q: 1.)
def I1(): rua_t(); v, d = fixo(); porta(d, plano.porta_I1, 'I1'); fogo_luz('I1', lambda q: 1.)
def I2(): rua_t(); v, d = fixo(); porta(d, lambda q: -1.12, 'I2'); fogo_luz('I2', lambda q: 1.)
def J1(): rua_t(); v, d = fixo(); porta(d, lambda q: -1.12, 'J1'); q0, q1 = Q_('J1'); aneis(q0, q1, plano.raio_J1, lambda q: .85 + .15 * math.sin(q * .5), lambda q: .035 * (q - 1000), centro=(.1, -.8))
def J2():
    ceu_t(60); q0, q1 = Q_('J2'); terreno(lambda X, Y: np.clip((np.hypot(X / 1.25, Y - 1.9) - 3.1 - .25 * np.sin(np.arctan2(Y - 1.9, X) * 5)) * .55, -.9, .16) + np.clip((Y - 14) / 40, 0, 1) * 3, (-120, 120, -10, 160), (170, 170), (0, 2)); lagoa(q0, q1, 1064, (0, 1.9), raio=2.); mata(34, 150, 0, 5, .1, PI - .1, c=(0, 4), t=(3., 6.)); [N.arvore((x, y, .1), s, i) for i, (x, y, s) in enumerate(((-6.2, 9, 1.6), (6.4, 9.5, 1.7), (.5, 13, 1.8)))]; r = rg(3); a = r.uniform(0, 6.28, 46); pedras('mg', np.c_[np.cos(a) * 3.35 * 1.25 + r.normal(0, .1, 46), 1.9 + np.sin(a) * 3.35 + r.normal(0, .1, 46), np.full(46, .02)], r.uniform(.12, .30, 46), 3, 2, pal=['#8E8A9A', '#B0A8B4', '#74707E'], irr=(.3, .1)); tufos((-6, 6, 5.6, 9), 160, 4, (.12, .35)); ln = mat('nenuf', '#5EA04E', rug=.5)
    al = lagoa_alt = None
    for i, (x, y, k) in enumerate(((-1.9, 3.4, .34), (-1.35, 3.9, .24), (2.1, 3.0, .30), (1.7, 3.6, .22), (-2.5, 2.0, .26), (2.7, 1.2, .24))): v = vazio('ln', (x, y, .012)); A = np.linspace(.25, 2 * np.pi - .25, 24); malha('ln', [(0, 0, 0)] + [(k * math.cos(t + i), k * math.sin(t + i), .004) for t in A], [(0, j + 1, j + 2) for j in range(23)], ln, pai=v); d_ = math.hypot(x, y - 1.9); tomba(v, lambda q, x=x, y=y, d_=d_: ((x, y, .014 + .03 * math.sin((q - 1064 - d_ / .055) * .55) * math.exp(-max(q - 1064 - d_ / .055, 0) * .03) * (q > 1064 + d_ / .055)), (.10 * math.sin((q - 1064 - d_ / .055) * .55) * (q > 1064 + d_ / .055), 0, 0)), q0, q1)
    p = pedras('pd', np.array([[0, 0, 0.]]), np.array([.19]), 5, 3, pal=['#9A94A4'], irr=(.25, .1)); tomba(p, lambda q: (plano.pedra_J2(q), (q * .1, 0, 0)), q0, q1)
def J3(): rua_t(); v, d = fixo(); porta(d, lambda q: -1.12, 'J3'); q0, q1 = Q_('J3'); aneis(q0, q1, lambda q: 12., lambda q: .9 + .1 * math.sin(q * .6), plano.fase_J3, centro=(.1, -.8))
CK = ('#FFF6C8', '#FFD23E', '#FF5A2E', '#FFB02E', '#FFE070', '#F0383E', '#B03AE0')
def chao_K(c): rua_t(tras=True, casas=(0, 3)); v, d = fixo(); porta(d, lambda q: -1.12, c); q0, q1 = Q_(c); aneis(q0, q1, lambda q: 12., lambda q: .92 + .08 * math.sin(q * .5), cores=('#FFF6C8', '#FFC22E', '#FF6A1E', '#E8303E', '#8A3AE8'), alfa=(.42, .58), alterna=('#FF4A2A', '#FFC83A'), ru=.03); fogo_luz(c, lambda q: .8)
def K1(): chao_K('K1')
def K2(): chao_K('K2')
def L1(): chao_K('L1')
def M1(): rua_t(); fixo(); luz((.1, -.9, 1.5), 10, '#FFF0DC', .3)
def M2(): rua_t(); v, d = fixo(); porta(d, plano.porta_M2, 'M2'); fogo_luz('M2', lambda q: lisa((q - 1460) / 8))
def M3(): rua_t(tras=True, casas=(0, 3)); v, d = fixo(); porta(d, lambda q: -1.12, 'M3'); q0, q1 = Q_('M3'); aneis(q0, q1, lambda q: 12., lambda q: .75, lambda q: .02 * (q - q0)); fogo_luz('M3', lambda q: 1.)
def N1(): rua_t(); v, d = fixo(); porta(d, lambda q: -1.12, 'N1'); fogo_luz('N1', lambda q: 1.)
def N2(): jardim(*Q_('N2')); seis((-1.9, 3.7, 1.55), .8)
def O1(): jardim(*Q_('O1')); seis((-1.55, 2.3, 1.35), .8)
