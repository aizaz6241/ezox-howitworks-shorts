# plano.py : the trucker with a birthday cake and no brakes (invented story, real runaway truck ramp)
import json, os, math
import numpy as np
from mov import lisa, quica, chave as E
from rampa_medidas import *
H = os.path.dirname(os.path.abspath(__file__))
NQ = 1944
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
SOL = (-.42, -.62, -.56)                   # golden evening, light from the front for a lens that looks back up the road
SOLF = (-.45, .62, -.58)                   # the same for a lens that looks down the road
SOLD = (-.45, .60, -.70)
SOLK = (.40, .62, -.62)
TONS = dict(csombra='#4A3A66', esc='#7A5CA0', luz='#FFDDB0', ar=None, florada=.24, vinheta=.18)
DIA = dict(TONS, csombra='#3E4A5E', luz='#FFE9BE')
CORTES = dict(A1=0, B1=172, C1=281, D1=370, F1=533, G1=652, H1=775, I1=882, J1=969, K1=1064, L1=1167, M1=1287, N1=1346, O1=1455, P1=1532, Q1=1605, S1=1746, T1=1868, fim=1944)
_O = list(CORTES)
def _q(a): return (max(0, CORTES[a] - 9), min(NQ - 1, CORTES[_O[_O.index(a) + 1]] + 9))
MR, RN, SP = 'mountain road', 'road to nowhere', 'under the stones'
LUGARES = dict(A1=MR, B1='birthday garden', C1=MR, D1=MR, F1=MR, G1=RN, H1=RN, I1=RN, J1=RN, K1=SP, L1=SP, M1='beach', N1=SP, O1=RN, P1=RN, Q1=RN, S1=RN, T1=MR)
# ---------------------------------------------------------------- how the truck moves
def treme_c(q, k=1.): return .010 * k * math.sin(q * 1.31) + .008 * k * math.sin(q * 2.17), .018 * k * math.sin(q * 1.7) + .012 * k * math.sin(q * 2.9)
def via(y0, v, x=LX, k=1.):
    def f(q): r, z = treme_c(q, k); return pose_v(y0 + v * q, x, r, 0., z)
    return f
VA = .78
pos_A = via(-58., VA)
def pos_T(q): return pos_A(q - NQ)
pos_C = via(-58. - 281 * VA + 40., VA)
VD = .36
pos_D = via(-20. - 370 * VD, VD)
def sirene_y(q):
    """police car: waits at the side of the road, then catches up"""
    y0 = -20. + VD * (430 - 370) - .4; t = max(0., q - 438.)
    if t <= 0: return y0
    alvo_ = -20. + VD * (q - 370) + .9; return y0 + (alvo_ - y0) * lisa(t / 24.) if t < 24 else alvo_
def pos_P(q): y = sirene_y(q); x = -5.4 + 4.35 * lisa((q - 438) / 22.); p = pose_v(y, x, .012 * math.sin(q * 1.9), -.20 * math.sin(math.pi * min(1, max(0, (q - 438) / 22.)))); return p
pos_F = lambda q: via(92. - 533 * .86, .86)(q)
VXH = -9.6
def yH(q): return 4.75 - 15. * (1 - lisa((q - 796) / 34.)) + .045 * (q - 830) + (.020 * max(0, q - 862) ** 1.9)
def pos_H(q): r, z = treme_c(q, .7); return ((VXH + LX, yH(q), -G * yH(q) + z), (r, PIT, math.pi / 2))
VJ = 1.10; YP = 31.; HIT = 990
def yI(q): return VJ * (q - HIT)
def pos_I(q):
    y = yI(q); f = lambda y: VX + LX + (0. - VX - LX) * lisa((y + 74.) / 58.); x = f(y); yaw = -math.atan((f(y + .8) - f(y - .8)) / 1.6); r, z = treme_c(q, 1.2); return ((x, y, -G * y + z), (r + .10 * math.sin(math.pi * lisa((y + 74.) / 58.)), PIT, math.pi / 2 + yaw))
def yJ(q):
    if q <= HIT: return yI(q)
    T = 2 * YP / VJ; t = min(q - HIT, T); return VJ * t - VJ * t * t / (2 * T)
PARA = HIT + 2 * YP / VJ                    # frame in which it stands still (1046)
def afunda(y): return -.56 * lisa((y - .5) / 9.)
def pos_J(q):
    y = yJ(q); t = q - PARA; r, z = treme_c(q, 1.6 if q < PARA else 0.); b = .055 * lisa((q - HIT) / 18.) * (1 if t < 0 else math.exp(-t * .16) * math.cos(t * .5)); p = pose_r(y, 0., r, 0., z * .8 + afunda(y)); return (p[0], (r, p[1][1] + b, p[1][2]))
def sulco_J(q): return max(yJ(q) - .2, -5.) if q >= HIT else -5.
def pos_O(q):
    """the next truck: over the hard stones and off the end"""
    v = .56; y = 66. + v * (q - 1497); t = q - 1503.; z = float(hr(min(y, FIM + 4.)))
    if t > 0: y = 66. + v * 6 + 5.6 * (1 - math.exp(-t * .10)); z = float(hr(FIM)) + .9 * (1 - math.exp(-t * .12)) - .012 * max(0, q - 1522) ** 2
    r, dz = treme_c(q, .9); return ((0., y, z + dz), (r, -math.atan(RG_) * (1 - .9 * lisa(t / 26.)) + .30 * lisa((q - 1522) / 14.), math.pi / 2))
# ---------------------------------------------------------------- the stones cut open
RS = .105
def malha_s(x0, x1, z0=-.94, seed=3, r=RS):
    """places of the stones in the cut face: x, z, radius"""
    g = np.random.default_rng(seed); L = []; k = 0; z = z0 + r
    while z < -r * .55:
        for x in np.arange(x0 + (k % 2) * r, x1, 2 * r * 1.02): L.append((x + g.normal(0, r * .20), z + g.normal(0, r * .16), r * g.uniform(.84, 1.12)))
        z += r * 1.72; k += 1
    return np.array(L)
RW = .54
def roda_L(q): t = lisa((q - 1190) / 88.); return np.array([-1.15 + .012 * (q - 1167), RW - .02 - .66 * t]), -.30 * (q - 1167)
def empurra(P, c, q, R=RW):
    """stones make room for the wheel"""
    X = P[:, :2].copy(); d = X - c; L = np.hypot(*d.T) + 1e-6; m = R + P[:, 2] * .95; u = d / L[:, None]; dentro = L < m; X[dentro] = (c + u * m[:, None])[dentro]; f = np.clip(1 - (L - m) / .45, 0, 1) * (L >= m); X += u * (.055 * f)[:, None]; tr = np.clip(1 - np.abs(L - m) / .30, 0, 1); X[:, 1] += tr * .012 * np.sin(q * 1.3 + P[:, 0] * 31); X[:, 0] += tr * .012 * np.sin(q * 1.7 + P[:, 1] * 23)
    fora = np.abs(X[:, 0] - c[0]) < R * 1.3; X[:, 1] = np.where(fora & (X[:, 1] < -.95), -.95 + (X[:, 1] + .95) * .1, X[:, 1]); return X
SL = malha_s(-3.4, 3.6)
def pedras_L(q): c, a = roda_L(q); return empurra(SL, c, q)
SN = malha_s(-2.6, 2.6, seed=5)
def pedras_N(q): t = lisa((q - 1362) / 54.); X = SN[:, :2].copy(); X[:, 1] = -.94 + (X[:, 1] + .94) * (1 - .13 * t); X[:, 0] += .010 * (1 - t) * np.sin(q * .3 + X[:, 1] * 30); return X
ROSTOS_L = [int(np.argmin(np.hypot(SL[:, 0] - x, SL[:, 1] - z))) for x, z in ((-.62, -.10), (-.22, -.13), (.20, -.09), (.62, -.14), (1.02, -.10), (-.40, -.45), (.40, -.42), (.85, -.55))]
ROSTOS_N = [int(np.argmin(np.hypot(SN[:, 0] - x, SN[:, 1] - z))) for x, z in ((-.95, -.12), (-.50, -.30), (-.08, -.12), (.42, -.28), (.88, -.12), (-.72, -.62), (.12, -.60), (.72, -.62))]
YC = -.95                                   # the cut plane goes through the middle of the near wheels
def pos_K(q): return ((0., 0., -.50 - .05 * lisa((q - 1064) / 60.)), (0, .012, 0.))
# ---------------------------------------------------------------- cameras
def dentro(pos, K, q0):
    """keys in truck coordinates -> offsets for a lens that rides with the truck"""
    R = R3((0., pos(q0)[1][1], pos(q0)[1][2])); return [E(k[0], R @ np.array(k[1], float), R @ np.array(k[2], float), *k[3:]) for k in K]
def liso(pos):
    """the lens rides with the truck but without its shaking"""
    def f(q): p = np.array([pos(q + d)[0] for d in (-3, -2, -1, 0, 1, 2, 3)], float).mean(0); return p
    return f
def seg(pos): return liso(pos)
r_ = lambda y, z=0.: float(hr(y)) + z
CLIPES = dict(
    A1=dict(ab=4., segue=seg(pos_A), fo=[(0, 5.6), (60, 4.0), (181, 2.8)], cam=dentro(pos_A, [(0, (6.4, -1.0, 2.95), (.1, -.02, 1.98), 1180), (70, (5.0, -.45, 2.95), (.1, -.04, 2.05), 1190), (130, (4.0, .10, 2.95), (.1, -.05, 2.14), 1180), (181, (3.5, .45, 2.95), (.1, .0, 2.18), 1160)], 0)),
    B1=dict(ab=4.5, fo=[(163, 4.2), (290, 3.0)], cam=[E(163, (1.5, -1.9, 1.55), (.05, 3.4, .92), 1130), E(225, (.6, -1.1, 1.45), (.0, 3.4, .90), 1150), E(290, (-.15, -.25, 1.36), (-.02, 3.4, .90), 1160)]),
    C1=dict(ab=4., segue=seg(pos_C), fo=[(272, 3.6), (379, 3.0)], cam=dentro(pos_C, [(272, (2.3, 4.6, 1.15), (.32, .8, 1.52), 1130), (325, (1.7, 4.3, 1.05), (.30, .8, 1.42), 1170), (379, (1.1, 3.9, .98), (.24, .8, 1.30), 1190)], 281), treme=[(304, .010, 5), (322, .008, 5)]),
    D1=dict(ab=3.4, segue=seg(pos_D), fo=[(361, 6.), (490, 5.), (507, 2.8), (542, 2.6)], cam=dentro(pos_D, [(361, (6.6, 3.2, 2.25), (0., 2.1, 1.66), 800), (440, (6.4, 3.4, 2.30), (0., 2.2, 1.70), 800), (484, (5.7, 2.7, 2.45), (.2, 1.8, 1.85), 900), (507, (3.7, 1.35, 2.85), (.0, .62, 2.26), 1180), (542, (3.1, 1.1, 2.88), (.0, .55, 2.32), 1230)], 370)),
    F1=dict(ab=2.4, segue=seg(pos_F), fo=[(524, 3.), (590, 9.), (661, 30.)], cam=dentro(pos_F, [(524, (-2.05, -.02, 3.22), (3., .04, 2.62), 1060), (585, (-1.85, .0, 3.16), (3., .06, 2.62), 1240), (661, (-1.45, .02, 3.06), (3., .16, 2.60), 1900)], 533)),
    G1=dict(ab=2.6, fo=[(643, 14.), (720, 22.), (784, 14.)], cam=[E(643, (-9.6, -30., 7.6), (-3.2, 6., 1.4), 860), E(690, (-6.4, -10., 7.4), (-1.6, 20., 4.2), 900), E(735, (-1.4, 34., r_(34., 3.4)), (1.0, 58., r_(58., 2.2)), 1020), E(784, (.9, 55.5, r_(55.5, 1.9)), (1.9, 66., r_(66., 1.75)), 1300)]),
    H1=dict(ab=3.4, sol=SOLD, tons=DIA, fo=[(766, 3.9), (815, 4.2), (891, 4.4)], cam=[E(766, (2.9, 2.5, r_(2.5, 1.25)), (-3.4, 6.7, r_(4.) + 1.28), 1230), E(828, (3.0, 3.0, r_(3.) + 1.55), (-3.4, 6.7, r_(4.) + 1.30), 1270), E(891, (2.7, 3.7, r_(3.7) + 1.6), (-3.4, 6.9, r_(4.) + 1.36), 1330)]),
    I1=dict(ab=4., segue=seg(pos_I), fo=[(873, 3.3), (978, 5.)], cam=dentro(pos_A, [(873, (3.5, -.25, 2.95), (.1, .0, 2.16), 1150), (915, (3.8, .1, 2.95), (.1, .0, 2.14), 1130), (978, (6.6, .9, 2.7), (.1, .0, 1.80), 1120)], 100)),
    J1=dict(ab=3.4, fo=[(960, 5.), (1000, 5.), (1046, 4.2), (1073, 3.8)], cam=[E(960, (-.10, 38.3, r_(38.3, .85)), (-.30, 30., r_(30., 1.75)), 960), E(1010, (-.20, 38.0, r_(38., 1.05)), (-.32, 30., r_(30., 1.75)), 980), E(1048, (-.35, 37.6, r_(37.6, 1.2)), (-.38, 30., r_(30., 1.72)), 1010), E(1073, (-.60, 37.2, r_(37.2, 1.3)), (-.52, 30., r_(30., 1.78)), 1060)], treme=[(992, .020, 8), (1012, .014, 8), (1040, .030, 7)]),
    K1=dict(ab=3.4, chao=None, fo=[(1055, 7.), (1176, 4.6)], cam=[E(1055, (3.0, -8.6, 2.3), (-.2, 0, 1.25), 1010), E(1110, (2.3, -7.0, .9), (.8, 0, .45), 1060), E(1176, (1.6, -5.4, .10), (1.05, 0, -.12), 1080)]),
    L1=dict(ab=4., chao=None, fo=[(1158, 3.0), (1296, 2.3)], cam=[E(1158, (.75, -4.1, .55), (.10, YC, -.12), 1060), E(1225, (.35, -3.7, .30), (.12, YC, -.20), 1150), E(1296, (-.05, -3.35, .08), (.10, YC, -.30), 1230)]),
    M1=dict(ab=4., fo=[(1278, 4.4), (1355, 3.6)], cam=[E(1278, (1.7, -8.4, 1.1), (.2, -3.6, .98), 1130), E(1320, (.9, -8.1, 1.2), (.25, -3.6, .92), 1180), E(1355, (.2, -7.8, 1.15), (.35, -3.6, .82), 1210)]),
    N1=dict(ab=4., chao=None, fo=[(1337, 3.2), (1464, 2.9)], cam=[E(1337, (-.95, -4.2, .50), (-.05, YC, -.10), 1040), E(1400, (-.35, -3.9, .40), (.0, YC, -.08), 1090), E(1464, (.25, -3.6, .46), (.05, YC, .0), 1130)]),
    O1=dict(ab=2.6, chao=None, fo=[(1446, 15.), (1541, 13.)], cam=[E(1446, (13.5, 58.5, r_(66, 1.4)), (0, 59.5, r_(66, 2.0)), 980), E(1480, (14.0, 61.0, r_(66, 1.8)), (0, 61.6, r_(66, 2.1)), 980), E(1512, (13.4, 69.6, r_(66, 2.4)), (0, 70.2, r_(66, 2.2)), 1080), E(1541, (13.0, 73.4, r_(66, 2.5)), (0, 74.0, r_(66, 1.9)), 1400)]),
    P1=dict(ab=3.4, sol=SOLD, tons=DIA, fo=[(1523, 3.8), (1614, 3.2)], cam=[E(1523, (-1.5, 49.6, r_(49.6, .55)), (.0, 54., r_(54., .86)), 1080), E(1614, (.2, 50.1, r_(50.1, .75)), (.05, 54., r_(54., .90)), 1150)]),
    Q1=dict(ab=3.4, fo=[(1596, 5.), (1650, 4.4), (1690, 4.0), (1755, 3.2)], cam=[E(1596, (.35, 3.0, r_(3.0, 2.15)), (.12, 9.5, r_(9.5, 1.45)), 1080), E(1645, (.40, 3.0, r_(3.0, 2.5)), (.10, 8.5, r_(8.5, 1.05)), 1070), E(1688, (.05, 3.4, r_(3.4, 2.1)), (-.05, 8., r_(8., 1.02)), 1130), E(1712, (-.30, 3.9, r_(3.9, 1.7)), (-.38, 7.4, r_(7.4, 1.10)), 1230), E(1755, (-.55, 4.2, r_(4.2, 1.5)), (-.48, 7.4, r_(7.4, 1.10)), 1290)]),
    S1=dict(ab=4., fo=[(1737, 4.6), (1877, 3.6)], cam=[E(1737, (1.4, 2.3, r_(2.3, 1.75)), (.0, 7.2, r_(7.2, 1.0)), 1010), E(1805, (.45, 2.8, r_(2.8, 1.7)), (.0, 7.2, r_(7.2, 1.02)), 1090), E(1877, (-.35, 3.2, r_(3.2, 1.62)), (.0, 7.2, r_(7.2, .98)), 1150)]),
    T1=dict(ab=4., segue=seg(pos_T), fo=[(1859, 1.7), (1905, 2.6), (1944, 5.6)], cam=dentro(pos_T, [(1859, (2.35, .30, 2.55), (.3, .03, 2.10), 1300), (1895, (2.9, .0, 2.70), (.2, .02, 2.12), 1260), (1944, (6.4, -1.0, 2.95), (.1, -.02, 1.98), 1180)], 1868)))
for _c in CLIPES: CLIPES[_c]['q'] = _q(_c); CLIPES[_c].setdefault('chao', None)
for _c in 'F1 G1 Q1 S1 B1 M1'.split(): CLIPES[_c].setdefault('sol', SOLF)
for _c in 'K1 L1 N1'.split(): CLIPES[_c].setdefault('sol', SOLK)
CLIPES['O1']['sol'] = SOLO = (-.62, .40, -.55)
ZOOM = dict(A1=1.14, T1=1.14, B1=1.48, N1=1.18, J1=1.16, L1=1.18, D1=1.08, P1=1.30, S1=1.42)
for _c, _z in ZOOM.items(): CLIPES[_c]['cam'] = [(k[0], k[1], k[2], k[3] * _z, *k[4:]) for k in CLIPES[_c]['cam']]
_J = dict(B1=((1, 0), 'cortina'), C1=((-1, 0), 'poste'), D1=((1, 0), 'tronco'), F1=((-1, 0), 'coluna'), G1=((0, 1), 'viga', .012), H1=((1, 0), 'tronco2', .016), I1=((-1, 0), 'trelica'), J1=((1, 0), 'poste'), K1=((0, -1), 'tijolo', .016), L1=((1, 0), 'barris', .016), M1=((-1, 0), 'tronco', .020), N1=((1, 0), 'sacos', .018), O1=((-1, 0), 'poste', .012), P1=((1, 0), 'trigo'), Q1=((-1, 0), 'tronco2', .016), S1=((1, 0), 'cortina'), T1=((-1, 0), 'caixotes', .020))
EMENDAS = [(_O[_O.index(k) - 1], k, CORTES[k], *v) for k, v in _J.items()]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
# ---- small things shared by 3D and 2D
def bolo_I(q): t = lisa((q - 897) / 12.); return (BOLO[0] - .04 * t, BOLO[1] + .43 * t, BOLO[2] + .05 * math.sin(math.pi * t) + .03 * t)
def dia_H(q):
    """light of the years that run by: 1 day, 0 night"""
    v = 1.
    for a in (793, 809): v = min(v, 1 - math.exp(-((q - a) / 3.6) ** 2))
    return v
import praia_medidas as _PM
zM = float(_PM.chao(0., -3.6)) + .05
PLO = (3.9, 63.2, float(hr(63.2)) - .2)
def bolo_Q(q):
    """the cake in the trucker's hands"""
    t = lisa((q - 1596) / 54.); y = 8.7 - .6 * t - .42; return (1.75 - .20 * t - .16 - .10 * t + 1.1 * lisa((q - 1682) / 26.), y, float(hr(y)) + 1.14)
PLG = (1.75, FIM - 1.2, float(hr(FIM - 1.2)) - .1)
