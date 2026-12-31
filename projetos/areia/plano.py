# plano.py : the train driver who steals sand (invented story; sand on the rails, the sandbox on the boiler and slippery grasshoppers are real)
import json, os, math
import numpy as np
from mov import lisa, quica, chave as E
from trem_medidas import *
H = os.path.dirname(os.path.abspath(__file__))
NQ = 1967
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
SOL = (.42, .60, -.66)                      # day: light from behind the lens (lens looks to +y)
SOLX = (.62, .38, -.62); SOLB = (-.62, .42, -.60)      # lens looks up the line (+x) / down the line (-x)
TONS = dict(csombra='#46506A', esc='#6E6A9A', luz='#FFEFCC', ar=None, florada=.22, vinheta=.16)
DIA = dict(TONS); TARDE = dict(TONS, csombra='#4A3A5E', esc='#7A5A9A', luz='#FFD9A0', florada=.26); NOITE = dict(TONS, csombra='#2A2C5E', esc='#5458A8', luz='#FFDCA8', florada=.30)
CORTES = dict(A1=0, B1=140, C1=191, D1=326, E1=446, F1=569, G1=684, H1=748, I1=822, I2=925, J1=979, K1=1039, L1=1104, M1=1140, N1=1242, O1=1351, P1=1497, Q1=1565, R1=1696, S1=1810, fim=NQ)
_O = list(CORTES)
def _q(a): return (max(0, CORTES[a] - 9), min(NQ - 1, CORTES[_O[_O.index(a) + 1]] + 9))
PL, ES, MO = 'playground', 'station', 'mountain railway'
LUGARES = dict(A1=PL, B1=ES, C1=ES, D1=ES, E1=ES, F1=ES, G1=MO, H1=MO, I1=MO, I2=MO, J1=MO, K1=MO, L1=MO, M1=MO, N1=MO, O1=MO, P1=MO, Q1=MO, R1=ES, S1=PL)
# ---------------------------------------------------------------- moments
JOGA = 106                                  # A1: sand flies into the engine
AVAL = 143                                  # B1: the sand comes out
BUM = 484                                   # E1: the hump sits on the boiler
SENTA_F = 640                               # F1: he is on the deck
POUSA = 757                                 # H1: the first grasshopper lands
ALAVQ = 1192                                # M1: he pulls the handle
SOLTA_A = 1262                              # N1: the sand begins to run
CAI_A = 1312                                # N1: it reaches the rail
BATE = 1381                                 # O1: the shiny train hits him
SEGURA = 1468                               # O1: the old engine holds
GRAO = 1660                                 # Q1: the sand falls
ABRE_R = 1748; POPA = 1764                  # R1: the lid opens, the girl comes up
LUZ_S = 1928                                # S1: flashlight
# ---------------------------------------------------------------- trains
def parado(x, y=0., rz=0., z=0.): return lambda q: ((x, y, z), (0., 0., rz))
XA = -1.15
pos_A = lambda q: ((XA, 6.2, .28 + .006 * math.sin(q * .9)), (0., 0., math.pi))
def pt_A(p): return no_t(pos_A(0), p)
def xG(q): return -8. + .13 * (q - 684)
pos_G = lambda q: pose_t(xG(q), dz=.012 * math.sin(q * 1.4))
def xH(q): return 20. - 47. + .40 * (q - 748)           # shiny train comes up towards the lens (lens at x = 20)
XH = 20.
def xI(q):
    u = q - 822; t = min(max(u - 56, 0), 44); return 22. + .16 * min(u, 56) + .16 * (t - t * t / 88.)
def gira_I(q):
    """metres the shiny wheels have rolled: they start to slip in frame 876 and stop in 966"""
    s = 0.
    for k in range(876, int(q)): s += .36 * lisa((k - 876) / 24.) * (1 - lisa((k - 946) / 20.))
    return xI(q) + s
_gi = {}
def gI(q):
    if q not in _gi: _gi[q] = gira_I(q)
    return _gi[q]
X_P = xI(979)
pos_I = lambda q: pose_t(xI(q), dz=.010 * math.sin(q * 2.1) * lisa((q - 880) / 20.) * (1 - lisa((q - 950) / 16.)))
def xJ(q): t = max(0, q - 984); return X_P - .0021 * t * t
def xK(q): return xJ(1039) - .25 * (q - 1039)
def xOK(q): return xK(1104) + TRAS - FRENTE - 13. - .15 * (1104 - q)
def xM(q): return 0. + .14 * (q - 1140)
def xMn(q): return xM(q) + FRENTE - TRAS + 7. + .42 * (1242 - q)     # shiny train during M1
def xN(q): return 5. + .14 * (q - 1242)
def xO(q):
    if q <= BATE: return 10. - .11 * (BATE - q)
    t = min(q - BATE, SEGURA - BATE) / float(SEGURA - BATE); u = max(0, q - 1482); return 10. - 3.1 * (1 - (1 - t) ** 2) + .0022 * u * u
def gO(q): return xO(q) + (.045 * (q - BATE) if q > BATE else 0.)
LIGA = FRENTE - TRAS                        # root of the shiny train when it touches the old one
def xOn(q): return xO(q) + LIGA + (.38 * (BATE - q) if q < BATE else 0.)
def xP(q): return 47.4 + .175 * (q - 1497)
def tranco(q): return .05 * math.exp(-(q - BATE) * .10) * math.sin((q - BATE) * .8) if q >= BATE else 0.
pos_O = lambda q: pose_t(xO(q), dz=.6 * abs(tranco(q)))
def pose_vag(X):
    """coach of a train whose engine is at X: its own angle on a round hill"""
    xc = X - 9.6; p = pose_v(xc); return (tuple(np.array(p[0]) - R3(p[1]) @ np.array([-9.6, 0, 0])), p[1])
def vapor_ch(pose, p=CHAM): return lambda q: no_t(pose(q), p)
# ---------------------------------------------------------------- people
def boss_F(q):
    """he walks along the platform and steps on the deck"""
    t = lisa((q - 575) / 44.); u = lisa((q - 622) / 16.); return (-1.25 + 1.15 * t + .55 * u, -2.15 + 1.75 * u, .92 + .24 * u + .22 * math.sin(math.pi * u))
XF = .55 - (DECK[0] + .45)                  # root of the shiny train in F1
def deck(x=.42, y=0.): return (DECK[0] + x, y, DZ)
def boss_O(q):
    """world place of the boss: deck, flight, on the hump of the old engine"""
    a = np.array(no_t(pose_t(xOn(min(q, BATE + 1))), deck(.36, -.1)), float)
    alvo = lambda k: np.array(no_t(pos_O(k), (1.42, -.60, 2.02)), float)
    if q <= BATE: return tuple(a)
    t = (q - BATE) / 19.
    if t >= 1: return tuple(alvo(q))
    b = alvo(q); return tuple(a + (b - a) * t + np.array([0, 0, 1.75 * 4 * t * (1 - t)]))
PICO = (190., 34., float(subida(60)) - 14, 92., 118.); S_P = 3.4; HQ = .20      # far mountain (x, y, z, height, radius); size of the far train; how high the wheel with shoes stands
def linha_p(y, H=92., R=118.):
    """the line on the flank of the far mountain"""
    z = 25. + .20 * y; T_ = 1 - (z / H) ** (1 / 1.12); return (-math.sqrt(max((T_ * R) ** 2 - y * y, 1.)) - 3.6, y, z)
def g_P(q): return -26. + .30 * (q - 684)
def longe_P(q, dy=0., dz=0.): p = linha_p(g_P(q) + dy); return (PICO[0] + p[0], PICO[1] + p[1], PICO[2] + p[2] + dz)
def knob(q): t = -.95 * lisa((q - ALAVQ) / 14.) - .05 + .45; return (ALAV[0] + .40 * math.sin(t), ALAV[1], ALAV[2] + .40 * math.cos(t))
def dentro(x0, K):
    """keys in train coordinates (train at x0) -> offsets for a lens that rides with it"""
    M = R3(pose_t(x0)[1]); return [E(k[0], M @ np.array(k[1], float), M @ np.array(k[2], float), *k[3:]) for k in K]
def sobe_R(q): return -1.05 + 1.05 * quica(q - POPA, .3, .40, .17) if q >= POPA else -1.05
XQ = -.35
def xQ(q):
    """the wheel with the shoes: slips on the spot, then walks away"""
    return XQ + .05 * math.sin(q * 1.9) * (1 - lisa((q - 1655) / 14.)) + (.0021 * max(0, q - 1664) ** 2 if q < 1686 else .0021 * 22 ** 2 + .0924 * (q - 1686))
def aQ(q):
    k = min(q, 1664); s = .30 * (k - 1556) if q < 1650 else .30 * 94 + .30 * (k - 1650) * (1 - .5 * (k - 1650) / 14.); return s + (xQ(q) - xQ(1664)) / RM * (q > 1664)
# ---------------------------------------------------------------- cameras
def ride(x, y=0.): return lambda q: (x(q), y, float(subida(x(q))))
zs = lambda x: float(subida(x))
CLIPES = dict(
    A1=dict(ab=4., tons=NOITE, fo=[(0, 4.6), (100, 4.8), (149, 7.)], cam=[E(0, (.55, -3.7, 1.75), (.10, 1.2, 1.02), 1330), E(80, (.25, -3.5, 1.72), (.12, 1.4, 1.10), 1370), E(149, (-.15, -3.2, 1.80), (.30, 2.2, 1.42), 1330)]),
    B1=dict(ab=4., fo=[(131, 3.9), (200, 3.5)], cam=[E(131, (-.35, -6.1, 2.15), (.05, -2.1, 1.92), 1230), E(200, (.35, -5.6, 2.10), (.08, -2.1, 1.92), 1290)], treme=[(AVAL + 2, .012, 7)]),
    C1=dict(ab=3.4, sol=SOLB, fo=[(182, 5.), (260, 4.6), (335, 3.6)], cam=[E(182, (9.3, 1.2, 1.35), (0, 2.1, 1.35), 1000), E(255, (9.0, 2.0, 1.40), (0, 2.05, 1.30), 1040), E(335, (8.5, 2.2, 1.35), (0, 1.75, 1.05), 1090)]),
    D1=dict(ab=4., fo=[(317, 4.4), (455, 4.0)], cam=[E(317, (-.9, -5.9, .95), (.25, -1.2, .72), 1180), E(385, (.1, -5.6, .92), (.40, -1.2, .74), 1230), E(455, (1.0, -5.2, .98), (.45, -1.2, .78), 1250)]),
    E1=dict(ab=4., fo=[(437, 5.2), (578, 4.6)], cam=[E(437, (.10, -5.7, 2.75), (1.02, 0, 3.05), 1180), E(490, (.65, -5.5, 2.75), (1.05, 0, 3.02), 1230), E(578, (1.20, -5.1, 2.85), (1.02, 0, 3.06), 1240)], treme=[(BUM, .014, 6)]),
    F1=dict(ab=4., fo=[(560, 4.2), (693, 4.8)], cam=[E(560, (-1.0, -6.3, 2.0), (-.35, -1.6, 2.0), 1230), E(630, (-.3, -6.2, 2.05), (.20, -1.2, 2.05), 1230), E(693, (.5, -5.7, 2.1), (.42, -.6, 2.10), 1260)]),
    G1=dict(ab=2.4, sol=SOLX, segue=ride(xG), fo=[(675, 9.), (712, 30.), (757, 60.)], cam=[E(675, (-10.5, -3.6, 3.9), (4., .3, 1.7), 1050), E(712, (-10.9, -3.3, 4.3), (4., .5, 2.7), 1100), E(757, (-11.0, -2.8, 4.7), (4., .6, 3.5), 1190)]),
    H1=dict(ab=3.2, sol=SOLB, fo=[(739, 1.3), (775, 1.6), (805, 5.), (831, 8.)], cam=[E(739, (XH + .95, -.98, zs(XH) + .50), (XH - 4., -.30, zs(XH - 4) + .10), 1000), E(785, (XH + 1.1, -.80, zs(XH) + .66), (XH - 4., -.20, zs(XH - 4) + .35), 960), E(831, (XH + 1.4, -.55, zs(XH) + .95), (XH - 4., -.10, zs(XH - 4) + .85), 960)]),
    I1=dict(ab=4., segue=ride(xI), fo=[(813, 3.0), (934, 2.8)], cam=[E(813, (2.4, -3.8, .62), (1.55, -.7, .55), 1230), E(860, (1.5, -3.6, .60), (1.05, -.7, .66), 1300), E(934, (.2, -3.4, .72), (.35, -.7, .80), 1330)]),
    I2=dict(ab=3.6, segue=ride(xI), fo=[(916, 6.2), (988, 5.4)], cam=[E(916, (3.4, -6.6, 1.7), (-.55, -.7, 1.72), 1120), E(988, (1.6, -6.5, 1.8), (-1.0, -.7, 1.85), 1230)]),
    J1=dict(ab=3.6, sol=SOLX, fo=[(970, 6.), (1048, 3.2)], cam=[E(970, (X_P + TRAS - 5.6, -1.5, zs(X_P - 14) + 1.35), (X_P + TRAS + 1., .10, zs(X_P - 13) + 1.95), 1080), E(1015, (X_P + TRAS - 5.9, -1.2, zs(X_P - 14) + 1.45), (X_P + TRAS + .6, .05, zs(X_P - 13) + 1.95), 1120), E(1048, (X_P + TRAS - 10.6, -1.0, zs(X_P - 24) + 1.9), (X_P + TRAS - 5., 0., zs(X_P - 18) + 1.95), 1120)]),
    K1=dict(ab=2.6, sol=SOLB, segue=ride(xK), fo=[(1030, 5.), (1070, 16.), (1113, 14.)], cam=dentro(18., [(1030, (DECK[1] + 2.3, -1.15, 3.35), (DECK[0] - 5., -.05, 1.45), 1010), (1072, (DECK[1] + 2.0, -1.05, 3.30), (DECK[0] - 7., -.10, 1.25), 1080), (1113, (DECK[1] + 1.7, -.95, 3.25), (DECK[0] - 8., -.15, 1.05), 1190)])),
    L1=dict(ab=4., sol=SOLX, segue=ride(xK), fo=[(1095, 4.), (1149, 3.4)], cam=dentro(10., [(1095, (TRAS - 3.6, -.95, 2.30), (DECK[0] + .4, .0, 2.22), 1320), (1149, (TRAS - 2.8, -.55, 2.35), (DECK[0] + .4, .0, 2.30), 1380)])),
    M1=dict(ab=4., sol=SOL, segue=ride(xM), fo=[(1131, 5.2), (1190, 3.6), (1251, 3.1)], cam=[E(1131, (-6.9, -4.1, 3.0), (-1.7, -.35, 2.38), 1300), E(1184, (-3.3, -4.5, 2.62), (-2.05, -.35, 2.46), 1420), E(1251, (-1.75, -3.5, 2.55), (-1.88, -.35, 2.48), 1760)]),
    N1=dict(ab=4., segue=ride(xN), fo=[(1233, 3.8), (1300, 3.4), (1360, 2.5)], cam=[E(1233, (.85, -4.3, 3.15), (1.42, -.2, 2.90), 1430), E(1282, (1.25, -4.1, 2.95), (1.42, -.3, 2.62), 1400), E(1322, (1.75, -3.6, .95), (1.12, -.7, .72), 1400), E(1360, (1.70, -3.1, .62), (1.02, -.7, .52), 1430)]),
    O1=dict(ab=3.2, segue=lambda q: (.35 * xO(q) + .65 * 9., 0, float(subida(.35 * xO(q) + .65 * 9.))), fo=[(1342, 9.), (1420, 8.4), (1506, 6.8)], cam=[E(1342, (3.9, -9.8, 2.6), (3.7, 0, 1.85), 1110), E(1384, (2.6, -9.4, 2.5), (2.6, 0, 1.90), 1130), E(1440, (.5, -8.8, 2.5), (.95, 0, 1.95), 1200), E(1506, (-1.6, -7.2, 2.6), (-.45, 0, 2.20), 1260)], treme=[(BATE, .030, 9)]),
    P1=dict(ab=2.8, tons=TARDE, sol=(-.55, .55, -.45), fo=[(1488, 9.), (1530, 12.), (1574, 9.)], cam=[E(1488, (XT + 6.4, -7.0, zs(XT) + 1.5), (XT - 5., .6, zs(XT) + 1.8), 1120), E(1535, (XT + 5.6, -6.8, zs(XT) + 1.8), (XT - 3.4, .4, zs(XT) + 1.9), 1180), E(1574, (XT + 4.4, -6.4, zs(XT) + 2.1), (XT - .6, .2, zs(XT) + 2.1), 1260)]),
    Q1=dict(ab=4., tons=TARDE, sol=SOL, fo=[(1556, 3.0), (1705, 2.9)], cam=[E(1556, (-1.05, -3.7, .92), (-.22, -.7, .74), 1240), E(1630, (-.5, -3.6, .90), (-.12, -.7, .74), 1290), E(1668, (-.35, -3.5, .86), (-.05, -.7, .74), 1200), E(1705, (.55, -3.5, .86), (1.55, -.7, .80), 1160)]),
    R1=dict(ab=4., tons=TARDE, sol=SOL, fo=[(1687, 5.2), (1819, 4.4)], cam=[E(1687, (-.35, -6.2, 2.1), (.70, 0, 2.30), 1130), E(1745, (.75, -5.6, 3.0), (1.18, 0, 2.95), 1290), E(1819, (1.55, -4.8, 3.35), (1.34, 0, 3.12), 1430)]),
    S1=dict(ab=4., tons=NOITE, fo=[(1801, 5.0), (NQ, 4.4)], cam=[E(1801, (-.75, -4.3, 1.85), (.02, 1.1, 1.05), 1230), E(1880, (-.25, -4.0, 1.75), (.02, 1.1, 1.04), 1260), E(1935, (.10, -3.8, 1.70), (.05, 1.0, 1.02), 1280), E(NQ, (.25, -3.5, 1.68), (.06, 1.0, 1.02), 1290)]))
for _c in CLIPES: CLIPES[_c]['q'] = _q(_c); CLIPES[_c].setdefault('tons', DIA); CLIPES[_c].setdefault('chao', None) if _c[0] in 'GHIJKLMNOPQ' else None
CLIPES['S1']['q'] = (1801, NQ - 1)
_J = dict(B1=((1, 0), 'caixotes'), C1=((-1, 0), 'poste'), D1=((1, 0), 'sacos'), E1=((0, 1), 'viga', .012), F1=((-1, 0), 'cortina'), G1=((1, 0), 'tronco', .014), H1=((-1, 0), 'trelica', .010), I1=((1, 0), 'trigo', .014), I2=((-1, 0), 'barris'), J1=((1, 0), 'tronco2', .014), K1=((-1, 0), 'poste', .010), L1=((1, 0), 'coluna', .014), M1=((1, 0), 'tronco'), N1=((-1, 0), 'caixotes'), O1=((1, 0), 'trigo', .014), P1=((-1, 0), 'tronco2', .014), Q1=((1, 0), 'barris', .014), R1=((1, 0), 'cortina'), S1=((-1, 0), 'sacos'))
EMENDAS = [(_O[_O.index(k) - 1], k, CORTES[k], *v) for k, v in _J.items()]
ZOOM = dict(A1=1.30, C1=1.20, E1=1.08, F1=1.12, I2=1.32, J1=1.25, N1=1.06, O1=1.13, S1=1.20)
for _c, _z in ZOOM.items(): CLIPES[_c]['cam'] = [(k[0], k[1], k[2], k[3] * _z, *k[4:]) for k in CLIPES[_c]['cam']]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
