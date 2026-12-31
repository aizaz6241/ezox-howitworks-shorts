# plano.py : the driver who stops the wedding train for an iron ring (invented story, real rule of single lines: only the train with the token may enter)
import json, os, math
import numpy as np
from mov import lisa, quica, chave as E
from dx_chhalla_medidas import *
H = os.path.dirname(os.path.abspath(__file__))
NQ = 1982
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
SOL = (.60, .50, -.50)
SOLB = (.62, .45, -.48)                     # lens looks back along -y (nose, driver): sun from behind the lens, from the left hills
SOLF = (.60, .50, -.50)                     # lens looks ahead along +y
SOLN = (.35, .60, -.62)                     # garden
TONS = dict(csombra='#5A3A6E', esc='#8A5AA0', luz='#FFDFA8', ar=None, florada=.26, vinheta=.18)
POR = dict(TONS, csombra='#54306A', esc='#9A5890', luz='#FFCB90', florada=.30, vinheta=.22)
CAB = dict(TONS, csombra='#4A3560', esc='#7A5A90', luz='#FFE0B0', florada=.26)
NOI = dict(TONS, csombra='#2A2458', esc='#5A4A9A', luz='#FFDCA4', florada=.32, vinheta=.24)
CORTES = dict(A1=0, B1=129, C1=245, D1=351, E1=497, F1=613, G1=743, H1=846, I1=965, J1=1084, K1=1152, L1=1323, M1=1423, O1=1602, P1=1737, Q1=1877, fim=1982)
_O = list(CORTES)
def _q(a): return (max(0, CORTES[a] - 9), min(NQ - 1, CORTES[_O[_O.index(a) + 1]] + 9))
ST = 'mountain station'
LUGARES = dict(A1=ST, B1=ST, C1=ST, D1=ST, E1=ST, F1=ST, G1='engine cab', H1=ST, I1=ST, J1=ST, K1='tunnel mouth', L1='tunnel mouth', M1='hill cut open', O1='tunnel mouth', P1='wedding garden', Q1='wedding garden')
# ---------------------------------------------------------------- how things move
def pos_0(q): return 0.
def puxa_G(q): return lisa((q - 818) / 9.)
def corre_G(q): t = max(0., q - 829); return .0032 * t * t
def pos_H(q): return -12. + .125 * (q - 837)
YPAR = 20.4                                 # here the nose stops, right in front of the points
_I = dict(q0=1052, q1=1080, v=.118)
def pos_I(q):
    n = _I['q1'] - _I['q0']; v = _I['v']; d = v * n / 2
    if q <= _I['q0']: return YPAR - d - v * (_I['q0'] - q)
    t = min(q, _I['q1']) - _I['q0']; return YPAR - d + v * t - v * t * t / (2 * n) + (.05 * math.exp(-(q - _I['q1']) * .2) * math.sin((q - _I['q1']) * .6) if q > _I['q1'] else 0)
def her_I(q):
    """runs after the train, jumps onto the door step, climbs in"""
    p = pos_I(q); yd = p - 3.15; t = lisa((q - 958) / 44.); y = (p - 8.6) * (1 - t) + (yd - .15) * t; u = lisa((q - 1000) / 9.); w = lisa((q - 1026) / 12.); return (2.55 - .75 * u - 1.0 * w, y + .15 * u, ZP + .28 * u + .42 * math.sin(math.pi * min(max((q - 1000) / 10., 0), 1)))
VE = .86                                    # the other train
QE = 1236                                   # its nose is in the tunnel mouth
def pos_K(q): return YP - VE * (q - QE)
def luz_K(q): return .10 * lisa((q - 1160) / 10.) + .90 * lisa((q - 1172) / 58.) ** 1.6
VL = .40
def pos_L(q): return 30. - VL * (q - 1323)
VO = .07
def pos_O(q): return 24.7 - 1.62 - VO * (q - 1605)
# M1: positions of the noses on the cut-open hill
def xe_M(q): return 12.1 - .035 * min(max(0, q - 1505), 20) + .05 * math.sin(max(0, q - 1505) * .5) * math.exp(-max(0, q - 1505) / 14.)      # green train waits at the right mouth
def xh_M(q): t = max(0., q - 1548); return -12.3 + (.0035 * t * t if t < 30 else 3.15 + .21 * (t - 30))        # orange train gets the ring and drives in
def anel_M(q):
    """the big ring: over the middle of the hill, then it flies to the orange engine and rides on it"""
    a = np.array([.0, -3.2, 10.6]); b = np.array([xh_M(q) - 2.4, -3.2, 6.9]); t = lisa((q - 1522) / 20.); p = a + (b - a) * t; p[2] += 2.2 * math.sin(math.pi * t); return p
# O1: the ring in the air
JOGA, PEGA = 1646, 1707
MAO_O = np.array([-.30, 22.70, 2.02])
def anel_O(q):
    """flies in slow motion from the green train to the raised arm"""
    t = min(max((q - JOGA) / float(PEGA - JOGA), 0), 1); a = np.array([-1.35, 23.0, 2.02]); p = a + (MAO_O - a) * t; p[2] += 2.05 * 4 * t * (1 - t) * .55; return p
# ---------------------------------------------------------------- cameras
def dentro(pos): return lambda q: (0, pos(q), 0)
CLIPES = dict(
    A1=dict(ab=3.6, sol=SOLB, fo=[(0, 3.6), (138, 3.4)], cam=[E(0, (1.55, 4.55, 1.66), (.88, .2, 1.80), 1080), E(64, (1.25, 4.45, 1.68), (.76, .2, 1.82), 1100), E(138, (.62, 4.05, 1.72), (.22, .2, 1.92), 1160)]),
    B1=dict(ab=3.4, sol=SOLF, tons=POR, fo=[(120, 3.6), (254, 3.2)], cam=[E(120, (6.0, 1.9, 2.15), (2.9, 5.2, 1.95), 1010), E(190, (5.65, 1.95, 2.15), (3.0, 5.0, 2.0), 1080), E(254, (5.2, 1.95, 2.15), (3.1, 4.9, 2.02), 1160)]),
    C1=dict(ab=3.6, sol=SOLF, fo=[(236, 3.4), (300, 3.6), (360, 7.)], cam=[E(236, (-1.15, .9, 1.72), (.35, 4.6, 1.42), 1000), E(300, (-.45, .7, 1.80), (.30, 4.8, 1.50), 1040), E(360, (.15, .6, 1.95), (-.05, 5.6, 1.62), 1130)]),
    D1=dict(ab=3.6, sol=SOLB, fo=[(342, 3.0), (400, 3.1), (506, 2.6)], cam=[E(342, (1.55, 3.85, 1.80), (.98, .1, 2.02), 1130), E(400, (1.30, 3.75, 1.78), (.86, .1, 1.95), 1130), E(506, (.50, 3.25, 1.72), (.28, .3, 1.74), 1230)]),
    E1=dict(ab=3.6, sol=SOLB, tons=POR, fo=[(488, 3.6), (622, 3.1)], cam=[E(488, (1.95, 4.05, 1.72), (1.02, .2, 1.72), 1070), E(560, (1.55, 3.95, 1.70), (.90, .2, 1.70), 1130), E(622, (1.10, 3.75, 1.70), (.76, .2, 1.72), 1200)]),
    F1=dict(ab=3.4, sol=SOLB, tons=POR, fo=[(604, 2.7), (752, 2.5)], cam=[E(604, (-.75, 3.15, 1.86), (.18, .4, 1.80), 1130), E(680, (-.15, 3.15, 1.86), (.24, .4, 1.86), 1200), E(752, (.40, 3.05, 1.88), (.28, .4, 1.96), 1270)]),
    G1=dict(ab=3.6, sol=(-.35, -.55, -.60), tons=CAB, chao=None, fo=[(734, 3.1), (855, 2.7)], cam=[E(734, (.75, 2.55, 1.66), (-.42, -.6, 1.36), 1130), E(792, (.45, 2.35, 1.66), (-.12, -.5, 1.38), 1160), E(855, (.05, 2.25, 1.62), (.12, -.4, 1.42), 1250)], treme=[(829, .012, 7)]),
    H1=dict(ab=4., sol=SOLF, tons=POR, segue=dentro(pos_H), fo=[(837, 4.), (900, 5.), (974, 14.)], cam=[E(837, (3.55, -22.4, 2.95), (-.15, -17.6, 2.25), 950), E(900, (3.15, -21.8, 3.35), (-.15, -15.5, 2.40), 960), E(974, (2.75, -21.3, 3.95), (-.55, -11., 2.75), 1000)]),
    I1=dict(ab=3.6, sol=SOLB, tons=POR, segue=dentro(pos_I), fo=[(956, 5.4), (1004, 4.4), (1040, 4.4), (1093, 4.6)], cam=[E(956, (4.05, .9, 2.45), (1.75, -4.4, 2.10), 1080), E(1004, (4.15, 1.5, 2.45), (1.55, -2.4, 2.20), 1120), E(1038, (4.0, 2.7, 2.0), (1.15, -1.4, 1.95), 1080), E(1093, (2.75, 5.0, 1.15), (.55, -.4, 1.45), 1130)], treme=[(1056, .012, 9), (1080, .016, 7)]),
    J1=dict(ab=3.6, sol=SOLB, tons=POR, fo=[(1075, 3.4), (1161, 2.9)], cam=[E(1075, (.95, 25.3, 1.02), (.10, 21.6, .98), 1080), E(1112, (.45, 25.1, 1.08), (.02, 21.6, 1.04), 1180), E(1161, (-.25, 24.7, 1.14), (-.05, 21.6, 1.10), 1260)]),
    K1=dict(ab=3.4, sol=SOLF, tons=POR, fo=[(1143, 24.), (1230, 22.), (1262, 9.), (1332, 10.)], cam=[E(1143, (-2.5, 24.0, 1.85), (X2 + .15, 56, 2.75), 1420), E(1215, (-2.3, 25.6, 1.90), (X2 + .15, 56, 2.75), 1600), E(1246, (-.75, 25.4, 1.95), (X2 + 1.3, 48, 2.6), 1180), E(1270, (.35, 25.0, 2.0), (-2.2, 38, 2.6), 1080), E(1332, (.75, 24.6, 2.10), (-1.6, 35, 2.5), 1080)], treme=[(1238, .012, 9), (1268, .016, 10)]),
    L1=dict(ab=3.4, sol=SOLB, tons=POR, segue=dentro(pos_L), fo=[(1314, 3.6), (1432, 3.0)], cam=[E(1314, (.35, -2.55, 2.55), (-2.65, 1.45, 2.56), 1080), E(1375, (.55, -1.75, 2.62), (-2.45, 1.45, 2.54), 1180), E(1432, (.62, -.75, 2.72), (-2.25, 1.40, 2.52), 1250)], treme=[(1316, .006, 20)]),
    M1=dict(ab=2., sol=(-.35, .75, -.55), chao=None, fo=[(1414, 52.), (1611, 52.)], cam=[E(1414, (3.5, -52., 8.0), (.4, 0, 6.6), 1720), E(1500, (.5, -50., 7.6), (.0, 0, 6.2), 1680), E(1611, (-4.5, -48., 7.2), (-.8, 0, 5.8), 1700)]),
    O1=dict(ab=3.4, sol=SOLB, tons=POR, fo=[(1593, 5.), (1640, 4.6), (1746, 3.6)], cam=[E(1593, (2.2, 27.7, 1.30), (-1.75, 23.3, 2.15), 1000), E(1645, (1.7, 27.5, 1.25), (-1.05, 22.7, 2.25), 1000), E(1700, (.95, 26.9, 1.25), (-.15, 22.6, 1.85), 1080), E(1746, (.55, 26.3, 1.35), (.10, 22.5, 1.42), 1160)]),
    P1=dict(ab=3.4, sol=SOLN, tons=NOI, fo=[(1728, 5.4), (1800, 4.2), (1886, 3.7)], cam=[E(1728, (-1.15, -8.2, 2.00), (.0, -1.0, 2.0), 1000), E(1800, (-.45, -7.3, 1.45), (.0, -2.6, 1.42), 1060), E(1886, (.35, -6.6, 1.40), (.02, -3.0, 1.30), 1130)]),
    Q1=dict(ab=3.4, sol=SOLN, tons=NOI, fo=[(1868, 4.6), (1981, 4.0)], cam=[E(1868, (-.95, 6.3, 1.52), (-.25, 11.2, 1.36), 1050), E(1925, (-.25, 6.4, 1.52), (.0, 11.2, 1.34), 1060), E(1981, (.35, 6.8, 1.50), (.13, 11.2, 1.30), 1110)]))
for _c in CLIPES: CLIPES[_c]['q'] = _q(_c); CLIPES[_c].setdefault('sol', SOLF); CLIPES[_c].setdefault('tons', TONS)
ZOOM = dict(A1=1.26, B1=1.2, C1=1.42, D1=1.12, E1=1.16, F1=1.10, G1=1.24, H1=1.10, L1=1.22, O1=1.12, P1=1.24, Q1=1.24)
for _c, _z in ZOOM.items(): CLIPES[_c]['cam'] = [(k[0], k[1], k[2], k[3] * _z, *k[4:]) for k in CLIPES[_c]['cam']]
_J = dict(B1=((-1, 0), 'coluna', .020), C1=((1, 0), 'caixotes', .020), D1=((1, 0), 'cortina', .018), E1=((-1, 0), 'tronco', .020), F1=((1, 0), 'coluna', .018), G1=((-1, 0), 'cortina', .006), H1=((1, 0), 'poste', .018), I1=((-1, 0), 'trelica', .018), J1=((1, 0), 'sacos', .018), K1=((-1, 0), 'tronco2', .010), L1=((1, 0), 'poste', .012), M1=((0, -1), 'viga', .014), O1=((-1, 0), 'cortina', .016), P1=((1, 0), 'coluna', .018), Q1=((1, 0), 'cortina', .018))
EMENDAS = [(_O[_O.index(k) - 1], k, CORTES[k], *v) for k, v in _J.items()]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
