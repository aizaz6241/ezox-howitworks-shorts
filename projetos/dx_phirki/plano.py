# plano.py : the pilot who switches his engine off in the air (invented story, real autorotation: falling air turns the rotor like a pinwheel)
import json, os, math
import numpy as np
from mov import lisa, quica, chave as E
from dx_phirki_medidas import *
H = os.path.dirname(os.path.abspath(__file__))
NQ = 1994
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
SOL = (.50, .62, -.60)                      # lens looks to +y: sun from behind the lens
SOLE = (-.45, .62, -.60)
SOLT = (.55, .55, -.38)                     # evening
TONS = dict(csombra='#4A4A86', esc='#7A72B0', luz='#FFEFC8', ar=None, florada=.20, vinheta=.16)
CHAO_ = dict(TONS, csombra='#4A3E6A', esc='#7A6AA0', luz='#FFEBC4', florada=.22)
TAR = dict(TONS, csombra='#5A326A', esc='#9A5A90', luz='#FFCF98', florada=.30, vinheta=.22)
CORTES = dict(A1=0, B1=125, C1=269, E1=400, F1=490, G1=569, H1=672, I1=767, K1=945, M1=1072, O1=1245, P1=1377, R1=1543, S1=1684, T1=1793, U1=1897, fim=1994)
_O = list(CORTES)
def _q(a): return (max(0, CORTES[a] - 9), min(NQ - 1, CORTES[_O[_O.index(a) + 1]] + 9))
AR, PAD, MT, PR = 'helicopter in the air', 'helipad', 'mountain valley', 'flower meadow'
LUGARES = dict(A1=AR, B1=AR, C1=AR, E1=PAD, F1=PAD, G1=PAD, H1=PAD, I1=AR, K1=MT, M1=AR, O1=AR, P1=PR, R1=MT, S1=PR, T1=PAD, U1=AR)
# ---------------------------------------------------------------- how the helicopter moves. pose = (place, euler); nose towards -y when the turn is 0
TB = 100                                    # he presses the button (on 'band')
TL = 303                                    # engine on again (on 'chala')
def _rampa(q, a, b, v):
    """way of something whose speed rises from 0 to v between the frames a and b"""
    if q <= a: return 0.
    t = min(q, b) - a; n = b - a; return v * t * t / (2 * n) + v * max(0, q - b)
ZA = 352.
def queda_A(q): return _rampa(q, TB + 4, TB + 50, .80) - _rampa(q, TL, TL + 34, .80)
def pose_A(q):
    """first flight, also the end of the film (q = frame - NQ there)"""
    f = lisa((q - TB - 3) / 12.) * (1 - lisa((q - TL - 4) / 26.)); return ((.05 * math.sin(q * .05), -.30 * q, ZA - queda_A(q) + .05 * math.sin(q * .11) + .03 * f * math.sin(q * 1.9)), (.045 * math.sin(q * .045) * 0, 0., 0.))
def rot_A(q): return .62 * q - .30 * _rampa(q, TB + 2, TB + 40, 1.) * 0
def liga_A(q): return not (TB <= q < TL)
def aperta(q, *T):
    """how deep the button is pressed: one dip at every frame of T"""
    return max(math.exp(-((q - t - 1) / 4.) ** 2) for t in T)
def pose_I(q): t = q - 767; return ((.05 * math.sin(q * .05), -.30 * t, 350. + .06 * math.sin(q * .09)), (0., 0., 0.))
TP, TC = 1040, 1154                         # the engine dies by itself; the lever goes down
TOSSE = (1000, 1010, 1019, 1031)            # it coughs
def pose_K(q):
    """flies to the right, in front of the peaks"""
    t = q - 945; x = -14. + .158 * t - _rampa(q, TP, TP + 60, .05); j = sum(.16 * math.exp(-(q - a) / 5.) * math.sin((q - a) * 1.1) for a in TOSSE if q >= a); return ((x, 6., 362. + .25 * math.sin(q * .07) + j - _rampa(q, TP, TP + 60, .05)), (.05, .05 * math.sin(q * .05) + .25 * j, math.pi / 2))
def rot_K(q): return .62 * q - _rampa(q, TP, TP + 50, .22)
def queda_M(q): return _rampa(q, TC + 22, TC + 62, 1.0)
def pose_M(q): return ((.04 * math.sin(q * .05), -.10 * (q - 1072), 352. - .02 * (q - 1072) - queda_M(q) + .02 * math.sin(q * 1.9) * lisa((q - TC - 20) / 10.)), (0., 0., 0.))
def rot_M(q): return .40 * q + _rampa(q, TC + 10, TC + 60, .26)
def lev_M(q): return 1 - lisa((q - 1149) / 15.)
def pose_O(q): return ((.05 * math.sin(q * .06), -.10 * (q - 1245), 330. - 1.0 * (q - 1236) + .02 * math.sin(q * 1.7)), (0., 0., 0.))
TPX, TPO = 1450, 1527                       # he pulls the lever; the skids touch the grass
def pose_P(q):
    """comes down out of the sky, rises its nose, and lands like a flower"""
    z0, v = 27., .285
    if q < TPX: z = z0 - v * (q - 1368); zz = z
    else: n = TPO - TPX; a = z0 - v * (TPX - 1368); u = min(1., (q - TPX) / n); m = -v * n; zz = (2 * u ** 3 - 3 * u * u + 1) * a + (u ** 3 - 2 * u * u + u) * m * 1.0 + (u ** 3 - u * u) * 0.
    w = lisa((q - 1368) / (TPO - 1368.)); y = 30. - 24.8 * w; p = -.20 * lisa((q - TPX) / 16.) * (1 - lisa((q - TPX - 34) / 34.)); return ((-.3, y, max(0., zz)), (p, 0., .0 + .30 * (1 - w)))
def rot_P(q): return .66 * q - _rampa(q, TPX, TPO + 20, .50)
def lev_P(q): return lisa((q - TPX + 2) / 16.)
def pose_R(q): return ((0., -.10 * (q - 1543), 352. - .80 * (q - 1534)), (0., 0., 0.))
def rot_R(q): return .30 * q
P_S = ((.9, 2.6, 0.), (0., 0., math.pi / 2))     # on the meadow, seen from its left side (tally marks)
P_E = ((1.0, 5.4, .05), (0., 0., .16))      # on the pad
P_G = ((1.0, 2.0, .0), (0., 0., .0))
def parado(P): return lambda q: P
def segue(f): return lambda q: f(q)[0]
# ---------------------------------------------------------------- cameras (flying scenes: keys count from the skids of the helicopter)
_A = [E(-106, (-.70, -4.30, 1.72), (-.02, 0, 1.86), 1230), E(-40, (-.35, -4.18, 1.78), (.0, 0, 1.88), 1260), E(0, (-.05, -4.05, 1.80), (.02, 0, 1.92), 1290), E(70, (.25, -3.80, 1.82), (.05, 0, 1.98), 1310), E(134, (.42, -3.55, 1.84), (.06, 0, 2.02), 1330)]
CLIPES = dict(
    A1=dict(ab=3.4, viva=0., chao=None, fo=[(-106, 4.2), (0, 4.0), (134, 3.6)], segue=segue(pose_A), cam=_A),
    B1=dict(ab=3.4, chao=None, fo=[(116, 3.5), (278, 3.2)], segue=segue(pose_A), cam=[E(116, (1.35, -3.65, 1.52), (.40, 0, 1.92), 1230), E(200, (1.05, -3.45, 1.58), (.34, 0, 2.02), 1270), E(278, (.55, -3.25, 1.62), (.32, 0, 2.08), 1340)], treme=[(228, .014, 6)]),
    C1=dict(ab=3.4, chao=None, fo=[(260, 3.7), (340, 3.5), (409, 3.0)], segue=segue(pose_A), cam=[E(260, (-1.25, -3.75, 1.76), (-.02, 0, 1.96), 1230), E(330, (-1.05, -3.50, 1.80), (.04, 0, 1.96), 1300), E(362, (-.95, -3.25, 1.82), (.20, 0, 1.94), 1400), E(409, (-.85, -2.95, 1.82), (.26, 0, 1.92), 1480)]),
    E1=dict(ab=3.6, fo=[(391, 3.6), (499, 3.1)], tons=CHAO_, cam=[E(391, (-1.0, -3.15, 1.35), (.10, 1., 1.16), 1120), E(450, (-.35, -3.0, 1.42), (.08, 1., 1.20), 1180), E(499, (.20, -2.70, 1.46), (.02, 1., 1.24), 1250)]),
    F1=dict(ab=3.6, fo=[(481, 3.9), (578, 3.4)], tons=CHAO_, cam=[E(481, (1.1, -3.3, 1.15), (.10, .8, 1.10), 1100), E(530, (.55, -3.15, 1.20), (.0, .8, 1.12), 1140), E(578, (.1, -2.9, 1.26), (-.12, .8, 1.14), 1210)]),
    G1=dict(ab=3.6, fo=[(560, 3.3), (681, 2.9)], tons=CHAO_, cam=[E(560, (-2.1, -2.2, 1.45), (-.52, 1.15, 1.30), 1560), E(620, (-1.55, -2.1, 1.48), (-.48, 1.2, 1.34), 1620), E(681, (-1.1, -1.8, 1.50), (-.55, 1.2, 1.38), 1720)]),
    H1=dict(ab=3.2, fo=[(663, 2.6), (776, 2.2)], tons=CHAO_, cam=[E(663, (-1.15, -3.15, 1.92), (.12, 0, 1.98), 1260), E(725, (-.75, -2.80, 1.98), (.14, 0, 2.02), 1380), E(776, (-.45, -2.60, 2.02), (.14, 0, 2.03), 1470)]),
    I1=dict(ab=3.4, chao=None, fo=[(758, 3.9), (954, 3.4)], segue=segue(pose_I), cam=[E(758, (1.35, -3.75, 1.72), (.20, 0, 1.92), 1240), E(840, (1.05, -3.60, 1.76), (.16, 0, 1.94), 1300), E(890, (-.55, -3.45, 1.72), (-.45, 0, 1.82), 1330), E(954, (-1.25, -3.05, 1.66), (-.62, 0, 1.78), 1420)]),
    K1=dict(ab=2., chao=None, fo=[(936, 24.), (1081, 20.)], cam=[E(936, (1.5, -15., 363.6), (-14.6, 6., 364.4), 1560), E(1010, (.5, -15.5, 362.6), (-3.3, 6., 364.3), 1600), E(1081, (-.5, -15., 361.), (5.0, 6., 362.9), 1640)]),
    M1=dict(ab=3.4, chao=None, fo=[(1063, 3.7), (1254, 3.5)], segue=segue(pose_M), cam=[E(1063, (1.25, -3.45, 1.74), (.38, 0, 1.92), 1330), E(1112, (.95, -3.40, 1.74), (.30, 0, 1.92), 1330), E(1160, (-.55, -3.45, 1.70), (-.06, 0, 1.84), 1300), E(1254, (-1.05, -3.85, 1.50), (.02, 0, 2.02), 1180)], treme=[(1178, .014, 9), (1202, .010, 9), (1226, .010, 9)]),
    O1=dict(ab=3.4, chao=None, fo=[(1236, 3.3), (1310, 3.6), (1386, 5.)], segue=segue(pose_O), cam=[E(1236, (1.25, -3.20, 1.50), (.40, 0, 1.92), 1290), E(1300, (1.05, -3.10, 1.36), (.32, 0, 1.98), 1290), E(1342, (.75, -3.05, 1.02), (.12, .2, 2.66), 960), E(1386, (.45, -3.05, .88), (.05, .3, 2.86), 900)], viva=1.6),
    P1=dict(ab=2.6, fo=[(1368, 30.), (1450, 20.), (1527, 11.)], tons=CHAO_, cam=[E(1368, (-3.3, -5.0, 1.05), (-.3, 28., 23.5), 1500), E(1445, (-2.5, -5.3, 1.10), (-.3, 15., 6.0), 1820), E(1500, (-1.7, -5.3, 1.15), (.0, 8., 1.95), 1960), E(1552, (-1.1, -4.9, 1.25), (.08, 7., 1.60), 2060)], treme=[(1527, .006, 6)]),
    R1=dict(ab=3., chao=None, fo=[(1534, 2.6), (1610, 3.2), (1693, 7.)], segue=segue(pose_R), cam=[E(1534, (-.35, -2.85, 1.18), (-1.14, -.74, 1.46), 1560), E(1598, (-.55, -3.05, 1.02), (-1.12, -.74, 1.52), 1540), E(1640, (-.80, -5.9, .35), (-.20, .2, 2.00), 1130), E(1693, (-.60, -6.7, .10), (-.05, .3, 2.12), 1130)]),
    S1=dict(ab=3.4, fo=[(1675, 4.0), (1802, 3.5)], tons=CHAO_, cam=[E(1675, (-1.35, -2.3, 1.30), (-.42, 1.6, 1.30), 1050), E(1735, (-.85, -2.2, 1.34), (-.36, 1.6, 1.32), 1100), E(1802, (-.30, -1.85, 1.38), (-.30, 1.6, 1.36), 1180)]),
    T1=dict(ab=3.4, sol=SOLT, fo=[(1784, 4.4), (1906, 3.9)], tons=TAR, cam=[E(1784, (.95, -3.5, 1.15), (.0, 1., 1.25), 1040), E(1845, (.45, -3.55, 1.25), (.0, 1., 1.32), 1060), E(1906, (-.05, -3.2, 1.35), (.05, 1., 1.38), 1120)]),
    U1=dict(ab=3.4, viva=0., chao=None, fo=[(a + NQ, b) for a, b in ((-106, 4.2), (0, 4.0), (134, 3.6))], segue=lambda q: pose_A(q - NQ)[0], cam=[(k[0] + NQ, *k[1:]) for k in _A]))
ZOOM = dict(A1=1.40, U1=1.40, B1=1.28, C1=1.24, I1=1.28, M1=1.26, O1=1.12, H1=1.05, E1=1.46, F1=1.66, S1=1.42, T1=1.45, K1=1.27)
for _c, _z in ZOOM.items(): CLIPES[_c]['cam'] = [(k[0], k[1], k[2], k[3] * _z, *k[4:]) for k in CLIPES[_c]['cam']]
for _c in CLIPES: CLIPES[_c]['q'] = _q(_c); CLIPES[_c].setdefault('sol', SOL); CLIPES[_c].setdefault('tons', TONS)
_J = dict(B1=((1, 0), 'cortina', .012), C1=((-1, 0), 'coluna', .012), E1=((1, 0), 'caixotes', .018), F1=((-1, 0), 'tronco', .018), G1=((1, 0), 'cortina', .016), H1=((-1, 0), 'sacos', .014), I1=((1, 0), 'coluna', .014), K1=((-1, 0), 'cortina', .006), M1=((1, 0), 'trelica', .012), O1=((0, -1), 'viga', .010), P1=((1, 0), 'tronco2', .008), R1=((-1, 0), 'cortina', .010), S1=((1, 0), 'poste', .016), T1=((-1, 0), 'caixotes', .016), U1=((1, 0), 'cortina', .012))
EMENDAS = [(_O[_O.index(k) - 1], k, CORTES[k], *v) for k, v in _J.items()]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
def ph_I(q): return .34 * q + 1.1 * lisa((q - 912) / 10.) * max(0, q - 912) * .30
def ph_M(q): return .16 * q + _rampa(q, TC + 20, TC + 60, .30)
