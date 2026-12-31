# mundo.py : one place per scene
from dx_chhalla3d import *
import plano
from plano import CLIPES
Q_ = lambda c: CLIPES[c]['q']
YN = plano.YPAR
def A1(): q0, q1 = lugar_s('A1', 60, 0.); trem_b(plano.pos_0, q0, q1); luz((1.6, 3.6, 3.2), 40, '#FFE6C0', .8)
def B1(): q0, q1 = lugar_s('B1', 20, 5.); trem_b(plano.pos_0, q0, q1, carros=0, festa=False); sol_baixo(); mala3((3.05, 5.1, ZP), (.95, .55, .46), '#8A3A5A', .45); mala3((4.15, 6.0, ZP), (.7, .4, .55), '#3E7A9A', -.3)
def C1(): lugar_s('C1', 20, 6.)
def D1(): q0, q1 = lugar_s('D1', 60, 0.); trem_b(plano.pos_0, q0, q1); luz((1.6, 3.6, 3.2), 40, '#FFE6C0', .8)
def E1(): q0, q1 = lugar_s('E1', 60, 0., forte=3.0); trem_b(plano.pos_0, q0, q1); luz((1.8, 3.8, 3.0), 44, '#FFD8A8', .8)
def F1(): q0, q1 = lugar_s('F1', 60, 0., forte=3.0); trem_b(plano.pos_0, q0, q1); luz((-1.2, 3.4, 3.0), 44, '#FFD8A8', .8)
def G1(): q0, q1 = Q_('G1'); ceu_s('G1', 60); cabine_l(q0, q1, plano.puxa_G, corre=plano.corre_G)
def H1(): q0, q1 = lugar_s('H1', 20, 0., tel=False); trem_b(plano.pos_H, q0, q1, roda=plano.pos_H)
def I1(): q0, q1 = lugar_s('I1', 60, 16.); trem_b(plano.pos_I, q0, q1, roda=lambda q: plano.pos_I(min(q, 1054)), farol=lambda q: 1.2)
def J1():
    q0, q1 = lugar_s('J1', 60, 21., est=True); trem_b(lambda q: YN, q0, q1, farol=lambda q: 1.); L_ = luz((-2.6, 27.5, 2.6), 1, '#FFE6A8', .4); PC3.EXTRA.append(lambda q: setattr(L_.data, 'energy', 520. * plano.lisa((q - 1124) / 26.)))
def K1(): q0, q1 = lugar_s('K1', 20, 30., est=False, luz_=plano.luz_K); expresso_v(plano.pos_K, q0, q1, plano.VE, 4)
def L1(): q0, q1 = lugar_s('L1', 60, 20.); expresso_v(plano.pos_L, q0, q1, plano.VL, 2); L_ = luz((0, 0, 3), 90, '#FFE6C0', .6); PC3.EXTRA.append(lambda q: setattr(L_, 'location', (-.4, plano.pos_L(q) - .4, 3.6)))
def M1(): q0, q1 = Q_('M1'); ceu_s('M1', 60, .95, 3.4); morro_c(q0, q1); trem_x(plano.xh_M, q0, q1, 'lar', 'azul', 1, 2); trem_x(plano.xe_M, q0, q1, 'verd', 'verm', -1, 2)
def O1(): q0, q1 = lugar_s('O1', 60, 22.); trem_b(lambda q: YN, q0, q1, farol=lambda q: 1.); expresso_v(plano.pos_O, q0, q1, plano.VO, 3); luz((1.4, 25.6, 3.4), 60, '#FFE2B8', .8)
def P1(): q0, q1 = Q_('P1'); noite('P1', luar=.9, rot=60); jardim_c(q0, q1, manch=False)
def Q1(): q0, q1 = Q_('Q1'); noite('Q1', luar=.9, rot=60); jardim_c(q0, q1, porta=False)
