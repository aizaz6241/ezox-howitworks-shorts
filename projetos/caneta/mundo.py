# mundo.py : one place per scene
from caneta3d import *
import plano
from plano import CLIPES
def Q_(c): return CLIPES[c]['q']
def hall(c, **k): q0, q1 = Q_(c); salao_x(q0, q1, **k); return q0, q1
def A1(): hall('A1', frente_=False)
def B1(): hall('B1', frente_=False)
def C1(): hall('C1', frente_=False)
def E1(): hall('E1', filas=range(0, 3), fundo=False)
def F1(): fora(*Q_('F1'))
def G1(): q0, q1 = Q_('G1'); fora(q0, q1, gol=False, tufo=False); taxi(plano.taxi_G(q0), q0, q1, plano.taxi_G)
def H1(): hall('H1', abre=plano.porta, frente_=False, sem=((2, 0), (3, 0), (2, 1), (2, 2), (3, 1), (3, 2)))
def I1(): hall('I1', frente_=False, abre=lambda q: 1.)
def J1(): hall('J1', filas=(0,), fundo=False); mesa_prof((3.0, -6.2, 0))
def L1(): hall('L1', frente_=False, abre=lambda q: 1.)
def M1(): quarto_h(*Q_('M1'))
def M2(): traqueia(*Q_('M2'))
def N1(): hall('N1', frente_=False)
def P1(): quarto_h(*Q_('P1'), cama_=False, coberta_=False, monitor_=False)
def Q1(): q0, q1 = Q_('Q1'); fora(q0, q1, gol=False, tufo=False, longa=True); taxi(plano.taxi_Q(q0), q0, q1, plano.taxi_Q)
def R1(): quarto_h(*Q_('R1'))
def S1(): quarto_h(*Q_('S1'))
def U1(): hall('U1', frente_=False)
def V1(): hall('V1', filas=(), fundo=False, frente_=True, texto=False); mesa_prof((3.0, -6.2, 0)); moldura_f((plano.QX, plano.QY, plano.QZ), plano.QW, plano.QH)
