# mundo.py : one place per scene
from dx_hammam3d import *
import plano
Q_ = lambda c: plano.CLIPES[c]['q']
def A1(): hammam(*Q_('A1'))
def B1(): hammam(*Q_('B1'))
def D1():
    q0, q1 = Q_('D1'); cela(q0, q1); grade_c(q0, q1, plano.abre_D); luz((-.9, -3.4, 2.5), 60, '#FFE8C8', .8)
def E1(): hammam(*Q_('E1'), sem=('b',))
def F1(): hammam(*Q_('F1'), sem=('b',), gira=lambda q: -.10 * max(0, q - 452) if q < 480 else -2.8)
def _lanterna(p=(.42, 1.15, 0), w=46): JO.lampiao(p, s=1.15); luz((p[0], p[1] - .12, p[2] + .36), w, '#FFB85E', .12)
def G1(): kinara(*Q_('G1')); _lanterna()
def I1(): fachada_i(*Q_('I1')); _lanterna()
def _k(c, **k): kamra(*Q_(c), **k)     # K1, M1: 12:00, N1: 12:03, from O1 on: 12:05
def K1(): _k('K1', porta=plano.porta_K, sirene=plano.sirene)
def M1(): _k('M1', sirene=plano.sirene, desde=.42, chaleira_=False)
def N1(): _k('N1', hora=(12, 3), sirene=plano.sirene, desde=.42, chaleira_=False)
def O1(): _k('O1', hora=(12, 5), porta=plano.porta_O, sirene=plano.sirene, desde=.42)
def P1(): _k('P1', hora=(12, 5), porta=plano.porta_P, sirene=lambda q: 0., corpo=False)
def R1(): alto_mar(*Q_('R1'))
def S1(): _k('S1', hora=(12, 5), sirene=lambda q: 0., corpo=False, bau=lambda q: quica(q - plano.ABRE_S, .2, .3, .18) if q >= plano.ABRE_S else 0.)
def T1(): hammam(*Q_('T1'), sem=('b',))
def U1():
    hammam(*Q_('U1'), frias=('c',), sem=('b',)); x, y = TUBS['c'][0] + .80, TUBS['c'][1] - .34; balde3((x, y, 0), None, 1.5, False, (0, 0, .5), '#3E8AE0'); g = m_('gelo', '#CFF0FF', rug=.08, esp=1., emi=.30); r = rg(9); [caixa('cub', (.11,) * 3, (x + r.uniform(-.15, .15), y + r.uniform(-.15, .15), .40 + .05 * (i % 4)), g, tuple(r.uniform(-.6, .6, 3)), bis=.016) for i in range(13)]
