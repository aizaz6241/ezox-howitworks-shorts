# mundo.py : one place per scene
from dx_phirki3d import *
import plano
from plano import CLIPES, NQ
Q_ = lambda c: CLIPES[c]['q']
NV_A = [(-34, 60, 318, 7), (40, 90, 338, 9), (-70, 150, 300, 13), (80, 180, 262, 14), (-22, 52, 268, 6), (30, 64, 246, 7), (-46, 90, 228, 9), (18, 120, 212, 9), (-15, 70, 206, 6), (-90, 220, 372, 16), (100, 260, 384, 18), (-26, 84, 286, 7), (52, 110, 300, 9)]
def perto(seed, y, z0, z1, n):
    """small clouds close to the way down, so that they shoot upwards past the lens"""
    r = rg(seed); s = r.choice((-1, 1), n); return [(float(s[i] * r.uniform(7, 24)), float(y + r.uniform(9, 42)), float(z0 + (z1 - z0) * (i + r.random()) / n), float(r.uniform(1.6, 3.4))) for i in range(n)]
NUV = dict(B1=(3, -60, 210, 345, 22), C1=(3, -60, 210, 345, 22), M1=(5, -14, 285, 356, 16), O1=(6, -8, 175, 352, 30), R1=(7, -8, 215, 362, 26))
def voo(c, t0=0, **k):
    q0, q1 = Q_(c); vale(c, 40, NV_A + (perto(*NUV[c]) if c in NUV else [])); return q0, q1
def A1(): q0, q1 = voo('A1'); heli(q0, q1, plano.pose_A, plano.rot_A, plano.liga_A, aperta=lambda q: plano.aperta(q, plano.TB))
def B1(): q0, q1 = voo('B1'); heli(q0, q1, plano.pose_A, plano.rot_A, plano.liga_A)
def C1(): q0, q1 = voo('C1'); heli(q0, q1, plano.pose_A, plano.rot_A, plano.liga_A, aperta=lambda q: plano.aperta(q, plano.TL))
def U1():
    q0, q1 = voo('U1'); g = lambda f: (lambda q: f(q - NQ)); heli(q0, q1, g(plano.pose_A), g(plano.rot_A), g(plano.liga_A))
def _pad(c, P, **k):
    q0, q1 = Q_(c); heliporto(**k.pop('lugar', {})); return q0, q1, heli(q0, q1, plano.parado(P), lambda q: .3, **k)
def E1(): _pad('E1', plano.P_E)
def F1(): q0, q1 = Q_('F1'); heliporto(); v, _ = heli(q0, q1, plano.parado(((3.9, 8.4, .05), (0, 0, .5))), lambda q: .3); mastro((.98, 1.10, 0), q0, q1, n=28, falta=1)
def G1(): _pad('G1', plano.P_G, ph=lambda q: .30 * max(0, q - 618) * lisa((q - 618) / 20.), ph_de=612)
def H1(): q0, q1, _ = _pad('H1', ((0, 0, .05), (0, 0, 0)), cad=739, ph=lambda q: .03 * q)
def I1(): q0, q1 = voo('I1'); heli(q0, q1, plano.pose_I, lambda q: .62 * q, cad=True, ph=plano.ph_I)
def K1(): q0, q1 = voo('K1'); heli(q0, q1, plano.pose_K, plano.rot_K, lambda q: q < plano.TP, cad=True, ph=lambda q: .5 * q)
def M1(): q0, q1 = voo('M1'); heli(q0, q1, plano.pose_M, plano.rot_M, lambda q: False, plano.lev_M, cad=True, ph=plano.ph_M)
def O1(): q0, q1 = voo('O1'); heli(q0, q1, plano.pose_O, lambda q: .30 * q, lambda q: False, lambda q: 0., cad=True, ph=lambda q: .36 * q)
def P1(): q0, q1 = Q_('P1'); prado(); heli(q0, q1, plano.pose_P, plano.rot_P, lambda q: False, plano.lev_P, cad=True, ph=lambda q: .3 * q)
def R1(): q0, q1 = voo('R1'); heli(q0, q1, plano.pose_R, plano.rot_R, lambda q: False, lambda q: 0., cad=True, ph=plano.rot_R)
def S1(): q0, q1 = Q_('S1'); prado(); heli(q0, q1, plano.parado(plano.P_S), lambda q: .5, lambda q: False, cad=True, ph=lambda q: .05 * q)
def T1():
    q0, q1 = Q_('T1'); heliporto('tarde'); heli(q0, q1, plano.parado(((.2, 4.6, .05), (0, 0, .22))), lambda q: .35); mastro((-1.60, 1.3, 0), q0, q1, n=3)
