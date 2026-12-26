# mundo.py : one place per scene
from livro3d import *
import plano
from plano import CLIPES
Z = lambda k, q: 0.
G_ = lambda e: (lambda q: e)
def noite(c, glow=None, g0=1., guia=1.3, **k):
    """dark cabin; glow = list of (place, power function, colour)"""
    cabine_n(c, k.pop('nivel', Z), guia=G_(guia), **k); [luz_v(p, e, cor, .25) for p, e, cor in (glow or ())]
def psu_p(k, i=0): return (-1.04 + (-.30, .10)[i], FILA(k) - .01, 1.708)
def A1(): cabine_n('A1', plano.nivel_A, guia=lambda q: .5 + .8 * (1 - plano.nivel_A(2, q)))
def B1():
    noite('B1', [((-.9, -.25, 1.6), G_(2.4), '#8EA0FF'), ((-.86, 1.0, 1.5), lambda q: 5 * plano.lamp_B(q), '#FFE2A0')]); on = G_(1.)
    [feixe_l(psu_p(k, i), on) for k, i in ((1, 0), (1, 1), (0, 1))]; feixe_l(psu_p(2, 0), on, e=12.); feixe_l(psu_p(2, 1), plano.lamp_B); [feixe_l((MEIO - 1.0 + x, FILA(k), 1.708), on) for k in (0, 1, 2) for x in (-.1, .7)]
AZ = '#8AF4FF'
def C1(): noite('C1', [((-1.0, -.25, 1.6), G_(3.4), '#8EA0FF'), ((-1.25, .75, 1.55), lambda q: 13 * plano.espada(q), AZ)]); feixe_l(psu_p(2, 0), G_(.5), e=10.)
def E1(): noite('E1', [((-1.0, .72, 1.70), lambda q: 13 * plano.espada(q), AZ)]); feixe_l(psu_p(1, 0), G_(.7))
def F1():
    noite('F1', [], sem_meio=(4, 5), sem_esq=(4, 5), fe=0); P = {a: pag(.48, .54 - i * .13) for i, a in enumerate(plano.FLASH)}
    def onde(q): a = max([x for x in plano.FLASH if x <= q] or [plano.FLASH[0]]); p = P[a]; return (p[0], p[1] + .15, p[2] + .11)
    livro_g(); luz_v(onde, lambda q: 1.5 * plano.espada(q), '#DFFBFF', .05); luz((-.95, 1.05, 1.35), .42, '#7A92FF', .3)
def G1(): noite('G1', [((-.2, .55, 1.7), lambda q: 2. * (q < 700), '#9AA8FF')]); feixe_l(psu_p(0, 0), G_(.6))
def brilho_H(k=1.):
    return [((-1.0, .55, 1.30), lambda q: 15 * k * min(plano.luz_H(q), .7), '#E8F4FF'), ((-.75, 2.0, 1.62), lambda q: 9 * k * min(plano.luz_H(q), .7), '#C8F0B0'), ((-.05, .70, 1.25), lambda q: 14 * k * max(0, plano.luz_H(q) - .62), '#FFB45A'), ((.5, 2.4, 1.6), lambda q: 7 * k * plano.luz_H(q), '#FFD0A0')]
def H1(): noite('H1', brilho_H())
def I1(): q0, q1 = Q_('I1'); mundo('ceu4_noite', amb='#7A92E8', forca=.42, rot=40, chao='#2A3068'); sol((.35, .75, -.35), 1.1, '#A8C0FF'); aviao_noite(plano.voo, q0, q1, plano.VS); cidade_n(); r = rg(4); nuvens([(x, y, z, t) for x, y, z, t in zip(r.uniform(-46, 46, 16), r.uniform(30, 90, 16), r.uniform(-24, -13, 16), r.uniform(3, 6, 16))], .05, q0, q1, cor='#3A4A9A')
def J1(): noite('J1', brilho_H())
def K1(): noite('K1', [((.1, 2.2, 1.7), G_(3.), '#8AA0FF'), ((0., .3, .35), G_(3.4), '#FFC070')], guia=3.)
def L1(): jardim_n(*Q_('L1'), plano.PORTA, plano.OLHOS)
def M1(): noite('M1', [((0, 3.9, 1.9), G_(6.), '#4AFF9A'), ((0, 1.5, .3), G_(3.4), '#FFC070'), ((0, -1.2, .3), G_(3.4), '#FFC070')], guia=5., filas=range(0, 8), y0=-5., sem_meio=(), sem_esq=())
def N1():
    noite('N1', nivel=plano.nivel_N, sem_meio=(4, 5), sem_esq=(4, 5), fill=(.2, -1.2, 1.9)); painel_l((-.70, YP - .04, 1.60), plano.dial, *Q_('N1'))
def O1(): noite('O1', [((-.25, .55, 1.25), lambda q: 13 + 2.5 * math.sin(q * .42), '#FFC070')])
def P1(): noite('P1', [((-1.1, .5, 1.5), G_(3.2), '#9AB0FF'), ((-.4, 2.6, 1.5), G_(3.), '#5AFFA8')], guia=2.2)
def S1(): cabine_n('S1', plano.nivel_S, guia=lambda q: 1.4); feixe_l(psu_p(2, 1), lambda q: 1. if q < plano.APAGA_S else 0., e=22.); feixe_l(psu_p(2, 0), lambda q: 1. if q < plano.APAGA_S else 0., e=10.)
