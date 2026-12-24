# mundo.py : one place per scene
from parque3d import *
import parque3d as PQ
import plano
from plano import CLIPES
Q_ = lambda c: CLIPES[c]['q']
def esp(c, giro=25, foco=(1.6, 13.), **k): return espaco(*Q_(c), giro, foco, **k)
def A1(): esp('A1')
def P2(): esp('P2')
def B3(): esp('B3', 60, (2.4, 14.))
def C1(): esp('C1', 25, (2.2, 13.))
def D1():
    q0, q1 = Q_('D1'); f = esp('D1', 25, (1.5, 11.), livre=True); x, y, z = f.location; w = vazio('eixo', (x - 1.5, y, .35)); f.parent = w; f.location = (1.5, 0, 0); tomba(w, lambda q: ((x - 1.5, y, .35), (0, -plano.tomba_D(q), 0)), q0, q1)
def E1(): esp('E1', 80, (-1.6, 13.))
def E2(): esp('E2', 80, (1.9, 14.))
def E3(): esp('E3', 80, (-1.9, 14.))
def E4(): esp('E4', 80, (2.2, 15.))
def F1(): esp('F1', 80, (-1.4, 13.))
def B1(): faroeste()
def B2(): ilha(*Q_('B2'), None, 35, False)
def N1(): ilha(*Q_('N1'), plano.abre_N)
def G1(): obra_p()
def G2(): obra_p()
def G3(): obra_p(60)
def H1(): rua_f(); baloes((-1.75, 2.6, 1.6), 11, 1, *Q_('H1')); baloes((1.95, 3.6, 1.7), 11, 4, *Q_('H1')); pipoqueira((2.2, 8.2, 0), -.4)
def H2(): rua_f(30, (0, 44, 0), 5, 6.2, 4.2); pipoqueira((.38, 1.7, 0)); baloes((-1.75, 3.6, 1.6), 9, 2, *Q_('H2')); divisa()
def divisa():
    """the dull wall right behind the stand"""
def fundos(c, abre=None, giro=30, carrinho=True):
    q0, q1 = Q_(c); atras_do_carrinho(q0, q1, abre, giro); parede_ch(abre, q0, q1, 3., 3.4, 4.6, abre is not None, .1); [loja((s * 4.0, 2.9, 0), 4.6, 6.2, 0, i) for s, i in ((-1, 1), (1, 2))]
    if carrinho: pipoqueira((-1.95 if c == 'I1' else -2.45, .75, 0), 0)
    poda((1.35, 2.35, 0), 1.0, 1); PA.poste((-1.35, 2.5, 0), 3.4); longe(-3)
def I1(): fundos('I1')
def I2(): fundos('I2')
def I3(): fundos('I3', plano.abre_I)
def P1(): fundos('P1', plano.abre_P, 30, True)
def placas_t(L):
    """hanging signs: board under the ceiling at y"""
    for y, w, c in L: caixa('pl', (w, .08, .46), (0, y, 2.72), C_(c, .5), bis=.03); caixa('pm', (w + .08, .06, .54), (0, y + .01, 2.72), CAL(), bis=.03); [tubo('pc', [(s * w * .38, y, 2.96), (s * w * .38, y, 3.45)], .015, INOX(), 8) for s in (-1, 1)]
SIN = ((4.4, 2.5, '#F28A3A'), (10.4, 2.7, '#7A5AD8'), (16.4, 2.2, '#3EB8A8'))
def K1(): corredor(*Q_('K1')); placas_t(SIN); v = carrinho_g((1.15, 13.0, 0), 0., 1., '#8AD0F0'); caixa_l((-2.2, 1.6, 0))
def caixa_l(p): almof('lx', (.6, .6, .9), (p[0], p[1], .47), C_('#4AB86A', .5), .05); almof('lt', (.66, .66, .10), (p[0], p[1], .95), C_('#2E8A4A', .5), .04)
def K2(): cantina(*Q_('K2'))
def K3(): q0, q1 = Q_('K3'); corredor(q0, q1); placas_t(((7.4, 2.5, '#E85A8A'),)); v = carrinho_g((0, 0, 0)); tomba(v, lambda q: ((.28, plano.y_K3(q), .012 * math.sin(q * 1.1)), (0, 0, .03 * math.sin(q * .21))), q0, q1); caixa_l((2.2, 5.6, 0))
def K4():
    corredor(*Q_('K4'), y0=-6., y1=40.); placas_t(((8.4, 2.5, '#3E8AE0'),)); m = MADR_('#D8A468'); caixa('bc', (2.0, .42, .07), (0, 1.55, .47), m, bis=.02, eixo=0); caixa('be', (2.0, .06, .34), (0, 1.80, .82), m, bis=.02, eixo=0); [caixa('bp', (.07, .40, .45), (x, 1.55, .22), INOX2(), bis=.01) for x in (-.8, .8)]
def L1(): corte_p(*Q_('L1'))
def L2(): corte_p(*Q_('L2'))
def M1(): descanso(*Q_('M1'), plano.fecha_M)
def O1(): corredor(*Q_('O1')); placas_t(((6.4, 2.5, '#3EB8A8'),))
