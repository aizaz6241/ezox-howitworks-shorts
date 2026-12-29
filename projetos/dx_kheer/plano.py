# plano.py : the brakes fail, and behind the driver sits his future mother-in-law with a pot of kheer (invented story, real advice)
import json, os, math
import numpy as np
from mov import lisa, quica, chave as E
from dx_kheer_medidas import *
H = os.path.dirname(os.path.abspath(__file__))
NQ = 1913
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
SOL = (-.42, -.62, -.56)                    # light from the front for a lens that looks back up the road
SOLF = (-.45, .62, -.58)                    # for a lens that looks down the road (+y)
SOLK = (-.62, .30, -.58)                    # for a lens that looks to the left side of the street (-x)
TONS = dict(csombra='#5A4678', esc='#8A6AA8', luz='#FFE9BE', ar=None, florada=.22, vinheta=.16)
SONHO = dict(csombra='#6A3A78', esc='#9A5AA0', luz='#FFDCE6', ar=None, florada=.40, vinheta=.34)
TALVEZ = dict(csombra='#3A3A70', esc='#5A5AA0', luz='#E6ECFF', ar=None, florada=.26, vinheta=.30)
CORTES = dict(A1=0, B1=130, C1=239, D1=302, E1=445, F1=561, G1=640, H1=762, I1=890, J1=1030, K1=1169, L1=1267, M1=1339, N1=1438, P1=1627, R1=1781, fim=1913)
_O = list(CORTES)
def _q(a): return (max(0, CORTES[a] - 9), min(NQ - 1, CORTES[_O[_O.index(a) + 1]] + 9))
FL, ST, WE = 'flyover', 'street under the flyover', 'wedding house'
LUGARES = dict(A1=FL, B1=FL, C1=FL, D1=FL, E1=FL, F1=FL, G1=FL, H1=WE, I1=FL, J1=ST, K1=ST, L1=ST, M1=ST, N1=FL, P1=ST, R1=ST)
# ---------------------------------------------------------------- how the car moves
YV = 214.                                   # nose of the buffalo on the street
YS = YV - .045 - 1.89                       # here the car stands still: one finger before the nose
def treme_c(q, k=1.): return .010 * k * math.sin(q * 1.31) + .007 * k * math.sin(q * 2.17), .014 * k * math.sin(q * 1.7) + .010 * k * math.sin(q * 2.9)
def via(y0, v, q0, k=1.):
    def f(q): r, z = treme_c(q, k); return pose_g(y0 + v * (q - q0), LX, r, .012 * math.sin(q * .09), z)
    return f
pos_A = via(8., .50, 0); pos_B = via(30., .50, 130); pos_C = via(66., .50, 239); pos_D = via(86., .58, 302); pos_E = via(50., .50, 445); pos_F = via(80., .50, 561); pos_G = via(96., .50, 640)
def yI(q):
    """gear by gear slower"""
    t = q - 881.; v0, v1 = .44, .15; T = 120.; s = min(max(t, 0), T); return 112. + (v0 * s - (v0 - v1) * s * s / (2 * T) if t > 0 else v0 * t) + v1 * max(0, t - T)
TROCA = (913, 935, 965)                     # frames of the three gear changes (4 to 3, 3 to 2, 2 to 1)
def pos_I(q):
    k = 1. + .8 * sum(math.exp(-(q - a) * .16) for a in TROCA if q >= a); r, z = treme_c(q, k); n = .045 * sum(math.exp(-(q - a) * .13) * math.cos((q - a) * .45) for a in TROCA if q >= a); return pose_g(yI(q), LX, r, 0., z, n)
def yJ(q): t = min(max((q - 1021.) / 160., 0), 1); return YS - .95 - 10.5 * (1 - t) ** 1.7
def pos_J(q): r, z = treme_c(q, .45); return pose_g(yJ(q), LX, r, 0., z, .012 * lisa((q - 1100) / 40.))
def yK(q): t = min(max((q - 1160.) / 86., 0), 1); return YS - .95 * (1 - t) ** 1.9
def pos_K(q): b = q - 1246; return pose_g(yK(q), LX, 0., 0., 0., (.030 * lisa((q - 1200) / 30.)) if b < 0 else .030 * math.exp(-b * .12) * math.cos(b * .42))
def pos_S(q): return pose_g(YS)
def freio_G(q): return .06 * lisa((q - 684) / 6.) * (1 - lisa((q - 712) / 6.))
def freio_J(q): return .85 * lisa((q - 1096) / 70.)
def freio_N(q): return .95 * lisa((q - 1459) / 5.)
def marcha_I(q):
    """gear lever: forward / back / side, three quick moves"""
    P = [(-1., 1.), (1., 0.), (-1., 0.), (1., -1.)]; k = sum(q >= a - 5 for a in TROCA); a = P[k]
    if k: t = lisa((q - (TROCA[k - 1] - 5)) / 9.); b = P[k - 1]; return (b[0] + (a[0] - b[0]) * t, b[1] + (a[1] - b[1]) * t)
    return a
PISA = (452, 470, 484, 498, 514, 530, 546)  # he stamps on the pedal
def pedal_E(q): return max([max(0., 1 - abs(q - a - 3) / 5.) for a in PISA] + [0.]) ** .7
def nivel(k=1., extra=None):
    """how the kheer moves: turn round x, turn round y, lift"""
    def f(q): a = k * (1 if extra is None else extra(q)); return (.075 * a * math.sin(q * .33), .085 * a * math.sin(q * .27 + 1), 0.)
    return f
def ex_G(q): return .8 + 1.6 * math.exp(-((q - 716) / 14.) ** 2)
def ex_J(q): return .7 + .5 * math.sin(q * .05) ** 2
def ex_K(q): return .8 + 1.9 * math.exp(-max(q - 1244, 0) * .035) * (q >= 1238)
def nivel_L(q):
    """the last wave climbs to the rim, waits, and goes back"""
    t = lisa((q - 1262) / 26.) * (1 - lisa((q - 1312) / 12.)); return (.02 * math.sin(q * .3) * math.exp(-max(0, q - 1318) * .1), .185 * t + .05 * math.exp(-max(0, q - 1318) * .08) * math.sin((q - 1318) * .5) * (q > 1318), .012 * t)
# N: what a sudden pull does (only imagined)
def gira_N(q): t = min(max((q - 1548) / 72., 0), 1); return 3.35 * lisa(t) ** 1.1
def yN(q): t = q - 1429.; return 52. + (.50 * t if t < 60 else 30. + 31. * (1 - math.exp(-(t - 60) * .50 / 31.)))
def xN(q): return LX - 1.5 * lisa((q - 1552) / 60.)
def pos_N(q): r, z = treme_c(q, .8 if q < 1600 else .2); return pose_g(yN(q), xN(q), r + .07 * math.sin(math.pi * lisa((q - 1545) / 70.)), gira_N(q), z)
def trava_N(q): return q >= 1464
def pote_N(q):
    """the pot leaves her lap when the car turns"""
    P = no_carro(pos_N(min(q, 1556)), POTE); t = max(0., q - 1556); return ((P[0] - .050 * t, P[1] + .34 * t * math.exp(-t * .012), P[2] + .105 * t - .0021 * t * t), (.10 * t, .07 * t, 0.))
# R: the pot goes over his head
VIRA = (1840, 1871)
CAB = (-.12, -.36, 1.50)                    # middle of the driver's head (car coordinates)
def pote_R(q):
    p = pos_S(q); t = lisa((q - VIRA[0]) / float(VIRA[1] - VIRA[0])); tr = .010 * math.sin(q * 2.3) * (1796 <= q < 1846); a = np.array(POTE, float); b = np.array([CAB[0] + .02, CAB[1], CAB[2] + .52]); c = a * (1 - t) + b * t + [0, 0, .55 * math.sin(math.pi * t) * (1 - .35 * t)]; g = 2.75 * lisa((q - VIRA[0] - 10) / 22.); return (tuple(no_carro(p, c + [tr, tr, abs(tr)])), (g, 0., math.pi / 2))
# ---------------------------------------------------------------- cameras
def dentro(pos, K, q0):
    """keys in car coordinates -> offsets for a lens that rides with the car"""
    R = R3((0., pos(q0)[1][1], math.pi / 2)); return [E(k[0], R @ np.array(k[1], float), R @ np.array(k[2], float), *k[3:]) for k in K]
def seg(pos):
    """the lens rides with the car but without its shaking"""
    def f(q): p = np.array([pos(q + d)[0] for d in (-3, -2, -1, 0, 1, 2, 3)], float).mean(0); return p
    return f
def alvo_D(q, o, f):
    """key that rides with the car (offset o in world axes) and looks at the buffalo"""
    p = pos_D(q)[0]; return E(q, (.0 + o[0], o[1], o[2]), (LX - p[0], YV + .9 - p[1], 1.05 - p[2]), f)
CLIPES = dict(
    A1=dict(ab=3.4, segue=seg(pos_A), fo=[(0, 2.9), (139, 3.4)], cam=dentro(pos_A, [(0, (2.7, -.15, 1.70), (-.20, -.16, 1.36), 1290), (60, (3.2, .10, 1.84), (-.30, -.06, 1.38), 1330), (139, (3.0, .55, 1.96), (-.55, .02, 1.38), 1370)], 0)),
    B1=dict(ab=3.4, segue=seg(pos_B), fo=[(121, 2.8), (200, 2.3), (248, 2.4)], cam=dentro(pos_B, [(121, (2.2, 1.35, 1.95), (-.80, .14, 1.32), 1130), (185, (1.35, 1.15, 1.98), (-.85, .20, 1.28), 1130), (248, (1.0, .75, 1.92), (-.95, .20, 1.36), 1090)], 130)),
    C1=dict(ab=3., segue=seg(pos_C), fo=[(230, 1.3), (311, 1.2)], cam=dentro(pos_C, [(230, (.10, .02, 1.86), (-1.05, .24, 1.60), 760), (270, (.02, .16, 1.84), (-1.05, .24, 1.60), 790), (311, (-.02, .30, 1.82), (-1.05, .24, 1.60), 820)], 239), treme=[(285, .012, 6)]),
    D1=dict(ab=2.2, segue=seg(pos_D), sol=SOLF, fo=[(293, 2.6), (340, 6.), (390, 40.), (454, 40.)], cam=[*dentro(pos_D, [(293, (-3.6, .34, 2.45), (.6, -.05, 1.45), 960), (336, (-2.7, .16, 2.80), (3., -.04, 1.72), 1060)], 302), alvo_D(368, (0, .1, 2.85), 1700), alvo_D(400, (0, 1.0, 2.15), 3300), alvo_D(454, (0, 1.6, 2.0), 5600)]),
    E1=dict(ab=3.4, segue=seg(pos_E), sol=(-.62, -.40, -.58), fo=[(436, 2.6), (570, 2.6)], cam=dentro(pos_E, [(436, (2.0, -2.35, .86), (.16, -.36, .92), 1000), (500, (1.65, -2.45, 1.05), (.10, -.36, 1.02), 1060), (570, (1.25, -2.55, 1.30), (.0, -.36, 1.14), 1090)], 445), treme=[(a + 3, .006, 4) for a in PISA]),
    F1=dict(ab=3.4, segue=seg(pos_F), fo=[(552, 2.9), (649, 3.0)], cam=dentro(pos_F, [(552, (2.6, 1.10, 1.95), (-.62, .02, 1.40), 1230), (600, (2.7, .70, 1.98), (-.66, .0, 1.40), 1280), (649, (2.6, .30, 2.0), (-.66, -.02, 1.40), 1300)], 561)),
    G1=dict(ab=3.4, segue=seg(pos_G), fo=[(631, 2.4), (690, 1.9), (771, 2.2)], cam=dentro(pos_G, [(631, (1.9, .85, 2.25), (-.20, -.12, 1.22), 1110), (684, (1.12, .62, 2.55), (-.22, -.10, 1.16), 1080), (722, (1.15, .58, 2.55), (-.36, -.04, 1.22), 1050), (771, (1.55, .40, 2.35), (-.42, -.02, 1.30), 1080)], 640)),
    H1=dict(ab=3.4, sol=SOLF, tons=SONHO, fo=[(753, 2.6), (815, 2.8), (850, 7.5), (899, 8.)], cam=[E(753, (LX - .9, 233.0, 1.05), (LX + .1, 236.2, .55), 1010), E(805, (LX - .5, 232.6, 1.35), (LX + .15, 236.6, .70), 1080), E(845, (LX + .0, 233.2, 1.62), (LX + .2, 241., 1.15), 1280), E(899, (LX + .3, 234.0, 1.66), (LX + .1, 242., 1.22), 1950)]),
    I1=dict(ab=3.4, segue=seg(pos_I), fo=[(881, 1.9), (965, 2.1), (1039, 4.)], cam=dentro(pos_I, [(881, (1.10, .66, 2.50), (-.10, -.08, 1.16), 1050), (930, (1.16, .52, 2.52), (-.12, -.08, 1.18), 1070), (966, (1.35, .42, 2.46), (-.14, -.08, 1.20), 1070), (1005, (3.9, .35, 1.55), (.1, -.02, 1.16), 1110), (1039, (4.6, .55, 1.50), (.1, .0, 1.14), 1110)], 890), treme=[(a, .010, 6) for a in TROCA]),
    J1=dict(ab=3.4, fo=[(1021, 12.), (1100, 7.), (1178, 5.)], cam=[E(1021, (LX + .75, YV + 4.6, 2.35), (LX + .10, YV - 8., -.10), 1560), E(1100, (LX + .50, YV + 4.0, 2.28), (LX + .06, YV - 7., -.10), 1680), E(1178, (LX + .28, YV + 3.4, 2.20), (LX + .04, YV - 5., -.02), 1760)]),
    K1=dict(ab=3.4, sol=SOLK, fo=[(1160, 4.4), (1240, 2.8), (1276, 2.8)], cam=[E(1160, (LX + 4.6, YV - 1.5, 1.35), (LX, YV - 1.15, 1.02), 1060), E(1215, (LX + 3.6, YV - .7, 1.10), (LX, YV - .45, .86), 1090), E(1250, (LX + 2.9, YV - .25, .98), (LX, YV - .12, .76), 1130), E(1276, (LX + 2.8, YV - .1, 1.0), (LX, YV - .1, .78), 1150)]),
    L1=dict(ab=3.6, fo=[(1258, 1.15), (1348, 1.1)], cam=dentro(pos_S, [(1258, (.46, .62, 1.84), (-.74, .23, 1.44), 960), (1300, (.36, .42, 1.82), (-.74, .23, 1.45), 1010), (1348, (.38, .12, 1.84), (-.78, .21, 1.48), 1000)], 1267), segue=seg(pos_S)),
    M1=dict(ab=3.4, segue=seg(pos_S), fo=[(1330, 2.6), (1447, 2.2)], cam=dentro(pos_S, [(1330, (2.5, .30, 1.78), (-.10, -.24, 1.36), 1200), (1385, (2.15, .80, 1.84), (-.40, -.02, 1.34), 1190), (1447, (1.65, 1.00, 1.90), (-.72, .14, 1.34), 1190)], 1339)),
    N1=dict(ab=3.0, segue=seg(pos_N), tons=TALVEZ, sol=(-.62, .10, -.64), fo=[(1429, 2.0), (1466, 2.2), (1505, 2.4), (1560, 5.), (1636, 7.)], cam=dentro(pos_N, [(1429, (1.12, .66, 2.50), (-.26, .06, 1.20), 1010), (1464, (.80, 1.35, 2.36), (-.30, .06, 1.16), 1010), (1482, (-1.0, 3.0, 2.0), (-.60, .20, 1.05), 1010), (1502, (-2.7, 2.9, 1.15), (-1.0, .50, .72), 1020), (1540, (-3.5, 2.4, 1.10), (-1.0, .40, .66), 1040), (1580, (-5.4, 2.5, 2.9), (.4, .1, .78), 1090), (1636, (-6.0, 1.6, 3.6), (1.0, .5, .78), 1160)], 1438), treme=[(1464, .016, 6), (1560, .010, 8)]),
    P1=dict(ab=3.4, segue=seg(pos_S), fo=[(1618, 2.7), (1700, 2.4), (1790, 2.3)], cam=dentro(pos_S, [(1618, (2.5, .95, 1.92), (-.55, -.06, 1.44), 1270), (1680, (2.40, .62, 1.90), (-.50, -.08, 1.44), 1270), (1735, (2.30, .50, 1.88), (-.42, -.22, 1.46), 1200), (1790, (2.12, .22, 1.92), (-.45, -.20, 1.48), 1200)], 1627)),
    R1=dict(ab=3.4, segue=seg(pos_S), fo=[(1772, 2.6), (1912, 2.4)], cam=dentro(pos_S, [(1772, (2.30, 1.00, 1.94), (-.50, -.14, 1.54), 1220), (1836, (2.40, .95, 1.98), (-.46, -.12, 1.62), 1200), (1876, (2.20, .92, 1.94), (-.34, -.14, 1.56), 1260), (1912, (1.95, .86, 1.90), (-.32, -.14, 1.52), 1330)], 1781), treme=[(1871, .020, 7)]))
for _c in CLIPES: CLIPES[_c]['q'] = _q(_c); CLIPES[_c].setdefault('sol', SOL); CLIPES[_c].setdefault('tons', TONS); CLIPES[_c].setdefault('chao', None)
ZOOM = {}
for _c, _z in ZOOM.items(): CLIPES[_c]['cam'] = [(k[0], k[1], k[2], k[3] * _z, *k[4:]) for k in CLIPES[_c]['cam']]
_J = dict(B1=((1, 0), 'poste', .016), C1=((-1, 0), 'cortina', .014), D1=((1, 0), 'coluna', .012), E1=((-1, 0), 'trelica', .016), F1=((1, 0), 'caixotes', .016), G1=((-1, 0), 'sacos', .016), H1=((1, 0), 'cortina', .018), I1=((-1, 0), 'barris', .016), J1=((1, 0), 'poste', .012), K1=((-1, 0), 'tronco', .016), L1=((1, 0), 'cortina', .014), M1=((-1, 0), 'caixotes', .016), N1=((1, 0), 'coluna', .014), P1=((-1, 0), 'trelica', .016), R1=((1, 0), 'sacos', .016))
EMENDAS = [(_O[_O.index(k) - 1], k, CORTES[k], *v) for k, v in _J.items()]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
