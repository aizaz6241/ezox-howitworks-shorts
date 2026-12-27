# plano.py : the man who looks at the back of every train (invented story, real X on the last coach)
import json, os, math
import numpy as np
from mov import lisa, quica, chave as E
from dx_chai_medidas import *
H = os.path.dirname(os.path.abspath(__file__))
NQ = 1928
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
SOL = (.45, .60, -.62)                      # moon from the left behind the lens, for a lens that looks along +y
SOLT = (-.50, -.62, -.60)                   # for a lens that looks back along -y
SOLX = (.62, .30, -.60)                     # for a lens that looks towards +x (tea stall, bench)
TONS = dict(csombra='#1E2250', esc='#4A4E9A', luz='#FFDCA4', ar=None, florada=.30, vinheta=.24)
NEB = dict(TONS, csombra='#4A5688', esc='#6A78B0', luz='#FFE6C0', florada=.34)
CORTES = dict(A1=0, B1=133, C1=257, D1=332, E1=478, F1=550, H1=743, I1=827, J1=934, L1=1034, M1=1158, N1=1259, O1=1378, P1=1488, Q1=1616, R1=1745, fim=1928)
_O = list(CORTES)
def _q(a): return (max(0, CORTES[a] - 9), min(NQ - 1, CORTES[_O[_O.index(a) + 1]] + 9))
ST, TR_ = 'little station', 'foggy track'
LUGARES = dict(A1=ST, B1=ST, C1=ST, D1=ST, E1=ST, F1=ST, H1=ST, I1='signal levers', J1=TR_, L1=TR_, M1=TR_, N1=TR_, O1='sleeping coach', P1='open track at night', Q1=ST, R1=ST)
# ---------------------------------------------------------------- how things move
NA = 4
def rA(q): return 6.4 + .30 * (q - 80)                      # rear wall of the train in A1
def pos_A(q): return rA(q) - cauda(NA)
def her_A(q):
    """hero runs along the platform and stops at the edge"""
    t = min(max(q, -9), 74); y = -2.7 + .118 * t + (0 if q < 74 else .118 * 9 * (1 - math.exp(-(q - 74) / 9.))); return (3.05 - .80 * lisa((q - 50) / 32.), y, ZP)
VC = .125
def rC(q): return -6. + VC * (q - 257)
def pos_C(q): return rC(q) - cauda(4)
VF = .62
def pos_F(q): return 3.4 + VF * (q - 640)                    # nose; only half a train (2 coaches)
def rF(q): return pos_F(q) + cauda(2)
CAI = (701, 717)                                            # glass leaves the hand, glass breaks
HF = (3.45, -.35)
def copo_F(q):
    """falling tea glass"""
    t = (q - CAI[0]) / 30.; return np.array([HF[0] - .30 - .10 * t, HF[1] + .42 + .20 * t, max(ZP + .05, ZP + 1.17 + .25 * t - 4.6 * t * t)])
def seg_H(q): t = max(0., q - 781); return VC * (q - 743) if q < 781 else VC * 38 + VC * 9 * (1 - math.exp(-t / 9.)) + .006 * t
def rH(q): return -6. + VC * (q - 743) + .0006 * max(0, q - 775) ** 2
def pos_H(q): return rH(q) - cauda(2)
def puxa_I(q): return lisa((q - 858) / 12.) - .05 * math.exp(-max(0, q - 870) * .2) * math.sin(max(0, q - 870) * .9)
def braco_I(q): return 0. if q < 872 else float(np.clip(quica(q - 872, .30, .34, .13), 0, 1.12))
def luz_I(q): return lisa((q - 878) / 7.)
SI = (2.55, -6.6, .30)
YS = -1.0                                                   # where the express stops
def pos_J(q):
    T = 1014.; t = min(q, T); a = .98; n = T - 925.; return YS - a * (T - t) ** 2 / (2 * n) + (0 if q < T else .10 * math.exp(-(q - T) * .15) * math.sin((q - T) * .5))
XN = 11.8                                                   # rear wall of the lost half
def fog_N(q): u = lisa((q - 1322) / 34.); return (2.6 + 3.6 * u, 7.0 + 19. * u, .985 - .12 * u)
def xis_N(q): return .55 * lisa((q - 1334) / 14.) + .75 * math.exp(-((q - 1354) / 9.) ** 2)
def her_M(q): return (1.75 - .55 * lisa((q - 1190) / 60.), 1.7 + .046 * max(0, q - 1196), -.24)
def her_N(q): return (1.62, 4.6 + .030 * (q - 1250) * (1 if q < 1344 else 0) + (.030 * 94 if q >= 1344 else 0), -.22)
VP = .46; QB = 1530
def frente_P(q): return VP * (q - 1488)
def gap_P(q): t = max(0., q - QB); return .0042 * t * t + .03 * (1 if t > 0 else 0)
def tras_P(q): return frente_P(q) - gap_P(q)
def rQ(q): return 1.6 + .165 * (q - 1684)
def pos_Q(q): return rQ(q) - cauda(4)
def pos_R(q): return -46. + 1.05 * (q - 1862)
# ---------------------------------------------------------------- cameras
CLIPES = dict(
    A1=dict(ab=3.6, sol=SOLT, fo=[(0, 3.2), (40, 2.6), (80, 2.8), (142, 9.)], cam=[E(0, (4.05, .20, 2.30), (3.0, -3.0, 2.12), 1150), E(34, (4.75, 3.2, 2.4), (2.9, .6, 2.1), 1000), E(62, (5.15, 5.0, 2.45), (2.6, 5.4, 2.02), 930), E(90, (5.15, 4.1, 2.45), (1.2, 8.2, 2.05), 1000), E(142, (4.55, 3.7, 2.40), (.95, 12., 2.05), 1330)]),
    B1=dict(ab=4., sol=SOLX, fo=[(124, 3.2), (266, 2.7)], cam=[E(124, (2.95, -2.05, 2.30), (6.2, .02, 2.12), 1080), E(200, (3.15, -1.85, 2.38), (6.1, .06, 2.16), 1150), E(266, (3.45, -1.55, 2.42), (5.9, .14, 2.20), 1190)]),
    C1=dict(ab=3.4, segue=lambda q: (0, rC(q), 0), fo=[(248, 5.), (341, 4.6)], cam=[E(248, (1.15, -5.9, 2.25), (1.20, 0, 2.12), 1160), E(341, (1.55, -5.3, 2.45), (1.05, 0, 2.15), 1200)]),
    D1=dict(ab=4., sol=SOLX, fo=[(323, 3.6), (487, 3.6)], cam=[E(323, (3.30, -.55, 2.55), (7.2, -.10, 2.42), 1010), E(405, (3.45, -.05, 2.55), (7.2, .0, 2.50), 1050), E(487, (3.60, .35, 2.50), (7.2, .08, 2.42), 1030)]),
    E1=dict(ab=4., sol=SOLX, fo=[(469, 2.9), (559, 2.6)], cam=[E(469, (5.75, 5.7, 2.0), (7.95, 8.40, 1.62), 1130), E(559, (6.15, 5.75, 2.05), (7.95, 8.30, 1.70), 1210)]),
    F1=dict(ab=3.4, sol=SOLT, tons=NEB, fo=[(541, 5.), (610, 3.6), (752, 3.)], cam=[E(541, (4.6, 4.6, 2.75), (3.1, -2., 2.35), 960), E(620, (3.95, 3.7, 2.50), (3.05, -.6, 2.20), 1080), E(696, (3.65, 3.2, 2.45), (3.05, -.35, 2.12), 1150), E(714, (3.45, 2.75, 2.15), (3.15, -.1, 1.30), 1170), E(752, (3.20, 2.45, 1.90), (3.15, -.0, 1.12), 1200)]),
    H1=dict(ab=3.4, tons=NEB, segue=lambda q: (0, -6. + seg_H(q), 0), fo=[(734, 5.), (790, 4.6), (836, 3.6)], cam=[E(734, (1.15, -5.9, 2.25), (1.20, 0, 2.12), 1160), E(785, (1.45, -5.4, 2.32), (1.25, 0, 2.08), 1200), E(836, (1.75, -4.8, 2.45), (1.62, 0, 2.0), 1190)]),
    I1=dict(ab=3.4, sol=SOLT, tons=NEB, chao=None, fo=[(818, 3.6), (874, 3.6), (900, 8.), (943, 8.)], cam=[E(818, (4.95, 1.7, 2.45), (4.35, -2.1, 1.36), 1170), E(862, (4.60, 1.35, 2.35), (4.25, -2.2, 1.40), 1230), E(894, (3.7, 1.6, 2.35), (3.1, -5.2, 4.2), 1180), E(943, (3.1, 1.0, 2.55), (2.85, -6.4, 5.35), 1650)], treme=[(870, .012, 6)]),
    J1=dict(ab=3.2, sol=SOLT, tons=NEB, chao=None, fo=[(925, 16.), (1000, 9.), (1043, 6.)], cam=[E(925, (2.9, 8.2, .95), (.0, -8., 1.25), 1250), E(985, (2.2, 7.2, .90), (.0, -3., 1.15), 1350), E(1043, (1.3, 5.8, 1.35), (.0, -1., 1.45), 1480)], treme=[(1012, .016, 8)]),
    L1=dict(ab=3.6, sol=SOLT, tons=NEB, chao=None, fo=[(1025, 5.), (1100, 4.6), (1130, 4.6), (1167, 4.4)], cam=[E(1025, (5.2, 6.0, 1.35), (2.45, -1.0, .72), 1180), E(1098, (5.05, 5.3, 1.6), (2.5, -1.3, .85), 1260), E(1130, (4.5, 1.7, 2.45), (1.80, -2.55, 2.30), 1480), E(1167, (4.15, 1.2, 2.50), (1.80, -2.55, 2.34), 1620)]),
    M1=dict(ab=3.2, sol=SOLT, tons=NEB, chao=None, fo=[(1149, 4.6), (1268, 3.4)], cam=[E(1149, (.6, 6.4, 1.20), (1.0, .0, .70), 1130), E(1200, (.65, 6.7, 1.15), (1.0, .4, .72), 1200), E(1268, (.80, 8.6, 1.10), (1.05, 3., .62), 1250)]),
    N1=dict(ab=3.0, tons=NEB, chao=None, fo=[(1250, 3.), (1330, 5.), (1387, 7.)], cam=[E(1250, (.75, 1.3, 1.75), (1.05, 7., .95), 1060), E(1325, (.55, 3.5, 1.90), (.75, 11., 1.35), 1130), E(1387, (.50, 5.3, 2.00), (.80, 11.8, 1.75), 1240)]),
    O1=dict(ab=4., tons=dict(TONS, csombra='#2A2E68', esc='#5A62B0'), fo=[(1369, 4.4), (1497, 4.)], cam=[E(1369, (-.15, -4.7, 2.05), (.55, 0, 1.98), 1200), E(1430, (.55, -4.5, 2.25), (.95, 0, 2.02), 1220), E(1497, (1.10, -4.2, 2.30), (1.05, 0, 2.06), 1240)]),
    P1=dict(ab=3.2, sol=(-.55, .35, -.65), chao=None, segue=lambda q: (0, frente_P(q), 0), fo=[(1479, 4.), (1545, 5.), (1625, 20.)], cam=[E(1479, (4.9, -1.2, 1.35), (0, .0, 1.35), 1010), E(1526, (4.5, -.2, 1.55), (0, .0, 1.42), 1080), E(1556, (6.0, -1.6, 2.1), (0, -.6, 1.75), 960), E(1590, (7.6, -7.5, 3.1), (0, 5., 1.9), 900), E(1625, (7.2, -12.5, 3.4), (0, 14., 2.0), 1010)], treme=[(1530, .016, 6)]),
    Q1=dict(ab=3.4, fo=[(1607, 3.4), (1690, 4.6), (1754, 7.)], cam=[E(1607, (4.7, -4.4, 2.55), (1.7, 1.6, 1.95), 1000), E(1680, (4.45, -3.5, 2.5), (2.0, 3.0, 1.95), 1100), E(1754, (4.05, -2.7, 2.45), (2.5, 6., 1.95), 1300)]),
    R1=dict(ab=3.4, sol=SOLT, fo=[(1736, 4.4), (1840, 3.6), (1928, 4.4)], cam=[E(1736, (4.55, 4.5, 2.60), (3.80, -.4, 1.80), 1200), E(1840, (3.95, 3.8, 2.50), (3.80, -.4, 1.88), 1420), E(1884, (3.90, 4.0, 2.50), (3.70, -.4, 1.85), 1330), E(1928, (4.0, 4.5, 2.60), (3.55, -.4, 1.80), 1190)], treme=[(1866, .006, 6)]))
for _c in CLIPES: CLIPES[_c]['q'] = _q(_c); CLIPES[_c].setdefault('sol', SOL); CLIPES[_c].setdefault('tons', TONS)
ZOOM = dict(E1=1.22, B1=1.08, F1=1.08)
for _c, _z in ZOOM.items(): CLIPES[_c]['cam'] = [(k[0], k[1], k[2], k[3] * _z, *k[4:]) for k in CLIPES[_c]['cam']]
_J = dict(B1=((1, 0), 'coluna'), C1=((-1, 0), 'poste'), D1=((1, 0), 'caixotes'), E1=((1, 0), 'cortina'), F1=((-1, 0), 'coluna'), H1=((1, 0), 'poste'), I1=((-1, 0), 'trelica'), J1=((1, 0), 'tronco'), L1=((-1, 0), 'poste'), M1=((1, 0), 'sacos'), N1=((-1, 0), 'tronco2'), O1=((0, -1), 'viga', .020), P1=((1, 0), 'cortina', .020), Q1=((-1, 0), 'coluna'), R1=((1, 0), 'caixotes'))
EMENDAS = [(_O[_O.index(k) - 1], k, CORTES[k], *v) for k, v in _J.items()]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
