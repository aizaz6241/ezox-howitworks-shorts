# mundo.py : one place per scene
from vaca3d import *
import plano
from vaca_medidas import *
def A1(): charneca(1, (4.5, 26.), ((0, 1.2, 2.4),), muro_=(-9, 9, 7.5))
def B1(): charneca(2, (5., 24.), ((0, 2., 1.7), (0, 4.5, 1.7), (0, 0, 1.6)))
def C1(): charneca(3, (2.6, 12.), ((0, 1.5, 1.6), (0, 4., 1.6), (0, 6., 1.8), (0, 0, 1.4)), frente_=False)
def D1(): charneca(4, (5., 26.), ((0, 1.3, 2.9),), muro_=(-9, 9, 8.5))
def E1(): charneca(5, (3.5, 22.), ((0, 1.2, 2.2),), frente_=False)
def G1(): charneca(6, (6., 30.), tuple((x, .9, 1.7) for x in range(-4, 12)), muro_=(-9, 17, 3.0), frente_=False)
def H1(): charneca(7, (4.8, 26.), ((0, 1.2, 2.6),))
def K1(): charneca(8, (3.6, 13.), ((0, 1.2, 2.2), (.4, 4., 2.6), (.5, 7., 2.8), (.5, 11., 3.)), frente_=False)
def L1():
    q0, q1 = Q_('L1'); v = estrada(20, .80, True, q0, q1, (-.55, -.50, -.45)); solta(v, plano.onib, q0, q1); ponto_((1.62, 3.3, 0), -.1)
def L2(): crista_t()
def M1(): fazenda('tarde')
def N1(): fazenda('tarde')
def U1(): fazenda('noite')
def P1(): estabulo(); feno((0, .80, .30), 1.05, .15, 5, 900)
def S1(): estabulo(cocho_=False)
def _pregos(q0, q1):
    for i, P in enumerate(plano.PREGOS): solta(prego() if P[0] == 'p' else arame(i), lambda q, i=i: plano.prego_q(i, q), q0, q1)
def Q1(): q0, q1 = Q_('Q1'); bucho(q0, q1, plano.bate); _pregos(q0, q1)
def R1(): q0, q1 = Q_('R1'); bucho(q0, q1, plano.bate); _pregos(q0, q1); solta(ima3(), plano.ima_R, q0, q1)
