# mundo.py : one place per scene
from escada3d import *
from moeda3d import casa_b
import plano
from plano import CLIPES, anda
def base(c, macro=False, tras=True, **k):
    q0, q1 = Q_(c); predio_m(tras=tras, **{a: k.pop(a) for a in ('plantas', 'luzes', 'forca') if a in k}); escada(q0, q1, anda, escova_=.0042 if macro else .007, **k); return q0, q1
def A1(): base('A1')
def B1(): base('B1')
def C1(): base('C1', True)
def C2(): base('C2')
def D1(): q0, q1 = base('D1'); cavalete(cai=plano.placa_cai, q0=q0, q1=q1)
def E1(): base('E1'); estande()
def E2(): base('E2'); estande()
def F1(): base('F1'); cavalete()
def F2(): base('F2'); cavalete()
def G1(): base('G1', True)
def G2(): base('G2'); cavalete()
def H1(): base('H1')
def H2(): base('H2', True, folga=.030, h=.115, comp=.068)
def I1(): base('I1', True, folga=.030, h=.135, comp=.060)
def I2(): base('I2')
def J1(): base('J1', True, folga=.030)
def J2(): base('J2', True)
def J3(): base('J3')
def K1(): base('K1', True, folga=.022)
def K2(): barriga(*Q_('K2'))
def L1(): base('L1', True)
def L2(): casa_b(*Q_('L2'))
def L3(): base('L3')
def M1(): base('M1'); cavalete()
def N1(): base('N1', aperta=plano.aperta)
def N2(): base('N2'); cavalete()
def P1(): base('P1')
def O1(): base('O1'); estande()
def Q1(): base('Q1'); cartaz_p(plano.CZ, plano.CZW, plano.CZW * 16 / 9)
