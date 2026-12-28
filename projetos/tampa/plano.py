# plano.py : the mayor who hates circles and the thief who steals his square manhole covers (invented story, real geometry)
import json, os, math
import numpy as np
from mov import lisa, quica, chave as E
from tampa_medidas import *
H = os.path.dirname(os.path.abspath(__file__))
NQ = 2031
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
SOL = (-.46, .62, -.62); SOLT = (.58, .50, -.46); SOLM = (-.66, .46, -.40); SOLN = (.35, .50, -.78); SOLK = (.45, .55, -.70)
TONS = dict(csombra='#3E4A5E', esc='#7A6AA0', luz='#FFE9BE', ar=None, florada=.22, vinheta=.18)
TARDE = dict(TONS, csombra='#4A3A66', esc='#7A5CA0', luz='#FFDDB0'); NOITE = dict(TONS, csombra='#1E2250', esc='#4A4E9A', luz='#FFD79A', florada=.30); FUNDO = dict(NOITE, luz='#FFE9BE')
CORTES = dict(A1=0, A2=106, B1=171, C1=270, C2=310, D1=382, D2=462, E1=586, E2=654, F1=722, G1=796, I1=970, J1=1126, L1=1248, M1=1372, N1=1473, P1=1605, Q1=1689, R1=1792, S1=1857, T1=1964, fim=NQ)
_O = list(CORTES)
def _q(a): return (max(0, CORTES[a] - 9), min(NQ - 1, CORTES[_O[_O.index(a) + 1]] + 9))
MS, US, KI = 'main street', 'under the street', 'kitchen'
LUGARES = {c: MS for c in _O[:-1]}; LUGARES.update(J1=US, L1=US, P1=KI)
# ---------------------------------------------------------------- moving things shared by 3D and 2D
def bola_A(q):
    """the round ball rolls past the mayor and into the square hole"""
    t = max(0., q - 38.); x = -1.42 + 1.37 * min(1., (q + 4) / 42.); return (x + .012 * t, .02, .27 - .0095 * t * t), (0, (q + 4) * .12, 0)
NOITES_B = (184, 211, 237)                  # nights that run by
def dia_B(q): return 1 - max(math.exp(-((q - a) / 4.2) ** 2) for a in NOITES_B)
def lev_D(q): return (.10 + .05 * math.sin(q * .55) + .14 * lisa((q - 398) / 20.)) * (1 - lisa((q - 442) / 5.) * .97)
def tampa_D(q): z = max(.004, lev_D(q)); return (0, 0, z), (.02 * math.sin(q * .8), .05 * math.sin(q * .43 + 1) * min(1, z * 6), 0)
XCAM = 1.42                                 # middle of the garbage truck
def cam_E(q): return (XCAM + .1, (q - 621) * -.40, .0), (.008 * math.sin(q * 1.1), .006 * math.sin(q * 1.7), -math.pi / 2)
BATE = 1057                                 # the wheel hits the corner
def cam_I(q): return (XCAM + .28, 3.0 - (q - BATE) * .52, .0), (.012 * math.sin(q * 1.1), .008 * math.sin(q * 1.7), -math.pi / 2)
def tampa_I(q):
    t = q - BATE
    if t <= 0: return (0, 0, .004), (0, 0, 0)
    a = lisa(t / 9.); z = .004 + .62 * math.sin(min(1, t / 14.) * math.pi / 2) if t < 14 else .62 - .030 * (t - 14) ** 1.75; return (0, .0, z), (math.pi / 2 * a, .25 * math.sin(math.pi * min(1, t / 14.)), math.pi / 4 * lisa(t / 12.))
def pref_I(q):
    """how high the mayor is over the street after the bang"""
    t = q - BATE
    if t <= 0: return 0.
    if t < 13: return .98 * math.sin(t / 13. * math.pi / 2)
    if t < 29: return .98 + .03 * math.sin(t * .8)
    return .98 - .034 * (t - 29) ** 1.95
CAI = 1149                                  # he lands
def pref_J(q): return 0. if q >= CAI else .036 * (CAI - q) ** 1.72
def tampa_M(q): return (0, 0, .40 + .02 * math.sin(q * .10)), (.05 * math.sin(q * .07), .05 * math.sin(q * .09 + 1), .10 * math.sin((q - 1372) * .03))
RODA_N = 1507
def cam_N(q): return (-1.95 + (q - RODA_N) * .33, 1.42, .0), (.010 * math.sin(q * 1.3), .008 * math.sin(q * 1.9), 0)
PN = 4.55                                   # depth of the floor in the cut
def tampa_N(q):
    t = q - RODA_N
    if t <= 0: return (0, 0, .004), (0, 0, 0)
    z = .004 + .55 * lisa(t / 14.); a = .35 * lisa(t / 8.) + (math.pi / 2 - .35) * lisa((q - 1522) / 18.); y = math.pi / 4 * lisa((q - 1532) / 18.) + .5 * math.sin(math.pi * lisa(t / 25.)) * .3; u = max(0., q - 1555.)
    if u > 0: z = .554 - .0062 * u ** 1.90
    f = -PN + LS / 2 + .01
    if z < f: z = f; k = lisa((q - 1590) / 10.); a = a - .25 * k
    return (0, 0, z), (a, 0, y)
BATE_P = (1640, 1657, 1672)                 # the pot lid hits the pot
def tampa_P(q):
    """pot lid in his hands: up, down, tilted another way every time"""
    i = sum(q > b for b in BATE_P); a = ([1590] + list(BATE_P))[i]; b = BATE_P[i] if i < 3 else 1706; u = np.clip((q - a) / (b - a), 0, 1); h = (.15 if i < 3 else .08) * math.sin(math.pi * u ** (1.25 if i < 3 else 1.)); inc = (0., .52, .44, 0.)[i] * math.sin(math.pi * min(1., u * 1.0)) ** .7; ang = (0., .5, -.7, 0.)[i]
    return (0, 0, .90 + .372 + h + .20 * abs(math.sin(inc))), (inc * math.cos(ang), inc * math.sin(ang), 0)
def tampa_Q(q):
    t = q - 1689; z = .30 * abs(math.cos(min(t, 40) * math.pi / 20.)) * (1 - lisa((q - 1716) / 12.)) if t >= 0 else .30; inc = .62 * math.sin(max(t, 0) * .16) * (1 - lisa((q - 1712) / 14.)); return (0, 0, .004 + z + .50 * abs(math.sin(inc))), (inc, inc * .5, .06 * (q - 1689) * (1 - .0 * t))
def rola_R(q): x = -2.3 + (q - 1783) * .046; return (x, 1.35, RL + .01), (math.pi / 2, (x + 2.3) / RL, 0)
# ---------------------------------------------------------------- cameras
CLIPES = dict(
    A1=dict(ab=4., fo=[(0, 3.6), (70, 3.8), (115, 4.6)], cam=[E(0, (.95, -2.75, 2.0), (-.28, .85, .42), 1150), E(48, (.80, -2.70, 2.05), (-.22, .95, .46), 1180), E(78, (.95, -2.45, 2.25), (-.16, 1.4, .62), 1130), E(115, (1.05, -2.2, 2.5), (-.08, 1.9, .60), 1080)]),
    A2=dict(ab=3., fo=[(97, 7.), (180, 7.)], cam=[E(97, (2.1, -3.5, 3.8), (-.05, 2.6, .35), 1180), E(180, (1.0, -2.7, 4.7), (-.05, 2.9, .25), 1180)]),
    B1=dict(ab=3.4, fo=[(162, 4.6), (279, 4.)], cam=[E(162, (-1.15, -3.0, 2.35), (.40, 1.8, .18), 1090), E(220, (-.95, -2.8, 2.35), (.42, 1.8, .18), 1130), E(279, (-.62, -2.6, 2.35), (.44, 1.8, .18), 1190)]),
    C1=dict(ab=4., tons=TARDE, sol=SOLT, fo=[(261, 3.7), (319, 3.6)], cam=[E(261, (.35, -2.75, 1.45), (.0, .8, .86), 1080), E(319, (.10, -2.6, 1.42), (.0, .8, .86), 1110)]),
    C2=dict(ab=4., tons=TARDE, sol=SOLM, fo=[(301, 3.6), (391, 3.2)], cam=[E(301, (.18, -2.65, 1.50), (.0, .8, .78), 1090), E(345, (.0, -2.5, 1.55), (-.05, .8, .74), 1130), E(391, (-.25, -2.2, 1.6), (-.15, .8, .74), 1190)]),
    D1=dict(ab=4., fo=[(373, 3.6), (471, 3.2)], cam=[E(373, (.75, -3.0, 1.35), (.0, .1, .82), 1080), E(471, (-.30, -2.75, 1.25), (.0, .1, .84), 1110)]),
    D2=dict(ab=4., fo=[(453, 4.6), (540, 3.8), (595, 2.9)], cam=[E(453, (-1.1, -4.0, 1.25), (.0, .3, .88), 1090), E(535, (-.35, -3.5, 1.30), (.0, .3, .92), 1180), E(556, (-.12, -2.8, 1.42), (.0, .3, 1.14), 1330), E(595, (.10, -2.5, 1.45), (.0, .3, 1.18), 1390)]),
    E1=dict(ab=4., tons=NOITE, sol=SOLN, fo=[(577, 5.), (663, 4.6)], cam=[E(577, (3.35, -2.5, 1.75), (-.62, .10, .52), 1050), E(663, (3.30, -1.7, 1.95), (-.55, .15, .42), 1090)]),
    E2=dict(ab=3.6, tons=NOITE, sol=SOLN, fo=[(645, 4.), (731, 4.2)], cam=[E(645, (-1.7, -3.3, .95), (.08, .7, .68), 1030), E(731, (-1.2, -3.5, 1.0), (.30, .8, .98), 990)]),
    F1=dict(ab=3.6, tons=TARDE, sol=SOLM, fo=[(713, 4.2), (805, 4.)], cam=[E(713, (-1.25, -3.5, 1.05), (.26, .8, .96), 990), E(768, (-1.35, -3.3, 1.35), (.20, .8, .70), 1040), E(805, (-1.40, -3.1, 1.60), (.14, .7, .58), 1090)]),
    G1=dict(ab=4., tons=TARDE, sol=SOLT, fo=[(787, 4.2), (880, 3.7), (979, 2.8)], cam=[E(787, (1.75, -3.5, 1.9), (-.15, .6, .70), 1050), E(850, (1.35, -3.3, 1.6), (-.05, .3, .66), 1120), E(895, (.95, -3.0, 1.25), (.0, .1, .62), 1240), E(979, (.25, -2.65, 1.10), (.0, .1, .68), 1390)]),
    I1=dict(ab=4., tons=NOITE, sol=SOLN, fo=[(961, 3.), (1040, 3.3), (1135, 3.3)], cam=[E(961, (-.95, -2.7, 1.20), (.10, .2, .78), 1180), E(1030, (-1.05, -2.95, 1.30), (.10, .3, .84), 1090), E(1062, (-1.05, -3.1, 1.60), (.0, .1, .95), 1030), E(1090, (-.85, -2.9, 1.95), (.0, .05, .62), 1090), E(1135, (-.55, -2.4, 2.35), (.0, .05, .10), 1200)], treme=[(BATE, .030, 8)]),
    J1=dict(ab=4., tons=FUNDO, sol=SOL, chao=None, fo=[(1117, 3.8), (1200, 3.2), (1257, 2.5)], cam=[E(1117, (-1.15, -3.3, ZT + 1.75), (.0, .1, ZT + 1.35), 1020), E(1152, (-1.0, -3.2, ZT + 1.40), (.02, .1, ZT + .78), 1100), E(1204, (-.75, -2.7, ZT + 1.25), (-.02, .1, ZT + .80), 1240), E(1257, (-.60, -2.2, ZT + 1.15), (-.16, .2, ZT + .86), 1390)], treme=[(CAI, .022, 7)]),
    L1=dict(ab=2.8, tons=FUNDO, sol=SOL, chao=None, fo=[(1239, 3.2), (1290, 4.5), (1381, 5.)], cam=[E(1239, (-.85, -2.6, ZT + 1.35), (.05, .4, ZT + .85), 1180), E(1290, (-1.05, -2.9, ZT + 2.0), (.50, 1.6, ZT + .80), 1120), E(1381, (-.75, -2.9, ZT + 2.5), (.55, 2.0, ZT + .74), 1150)]),
    M1=dict(ab=3.4, fo=[(1363, 2.8), (1482, 2.7)], cam=[E(1363, (.95, -2.35, 2.05), (.0, .10, .28), 1150), E(1482, (.25, -2.10, 2.35), (.0, .10, .26), 1190)]),
    N1=dict(ab=3., chao=None, fo=[(1464, 5.), (1614, 4.6)], cam=[E(1464, (-1.5, -4.3, 1.35), (-.1, .0, .15), 1080), E(1520, (-1.1, -3.9, 1.20), (.0, .0, .10), 1180), E(1558, (-.75, -3.9, .75), (.0, .0, -.25), 1150), E(1590, (-.35, -4.0, -2.0), (.0, .0, -4.0), 1080), E(1614, (-.1, -3.8, -2.6), (.0, .0, -4.35), 1120)], treme=[(RODA_N, .018, 7)]),
    P1=dict(ab=4., tons=TARDE, sol=SOLK, fo=[(1596, 3.), (1698, 2.7)], cam=[E(1596, (.70, -2.6, 2.10), (.0, .35, 1.30), 1200), E(1698, (-.05, -2.3, 2.15), (.0, .35, 1.30), 1270)]),
    Q1=dict(ab=3.4, fo=[(1680, 2.8), (1801, 2.6)], cam=[E(1680, (-.75, -2.30, 2.05), (.0, .08, .18), 1150), E(1740, (-.35, -2.15, 2.25), (.0, .06, .12), 1190), E(1801, (.10, -2.0, 2.45), (.0, .04, .06), 1230)]),
    R1=dict(ab=3.6, fo=[(1783, 4.2), (1866, 4.)], cam=[E(1783, (-1.25, -3.2, 1.60), (.05, .8, .72), 1090), E(1866, (-.35, -3.0, 1.70), (.10, .8, .74), 1130)]),
    S1=dict(ab=3.6, fo=[(1848, 4.), (1973, 3.)], cam=[E(1848, (-1.5, -3.7, 1.10), (.45, .8, 1.20), 1000), E(1905, (-1.1, -3.3, 1.20), (.25, .6, 1.12), 1060), E(1973, (-.65, -2.9, 1.35), (-.22, .5, 1.20), 1210)]),
    T1=dict(ab=4., fo=[(1955, 3.), (NQ, 2.7)], cam=[E(1955, (.50, -2.9, 1.40), (.08, .3, 1.05), 1120), E(1995, (.28, -2.7, 1.40), (.03, .3, 1.05), 1200), E(NQ, (.02, -2.5, 1.42), (.0, .3, 1.06), 1300)]))
ZOOM = dict(A1=1.24, A2=1.22, B1=1.36, C1=1.06, C2=1.10, D1=1.08, E1=1.18, E2=1.24, F1=1.22, G1=1.08, S1=1.26, R1=1.12, P1=1.16, T1=1.06)
for _c in CLIPES:
    CLIPES[_c]['q'] = _q(_c)
    if _c in ZOOM: CLIPES[_c]['cam'] = [(k[0], k[1], k[2], k[3] * ZOOM[_c], *k[4:]) for k in CLIPES[_c]['cam']]
_J = dict(A2=((1, 0), 'poste'), B1=((-1, 0), 'coluna'), C1=((1, 0), 'cortina'), C2=((-1, 0), 'poste'), D1=((1, 0), 'caixotes'), D2=((-1, 0), 'coluna'), E1=((1, 0), 'tronco'), E2=((-1, 0), 'poste'), F1=((1, 0), 'cortina'), G1=((-1, 0), 'tronco2'), I1=((1, 0), 'poste'), J1=((0, -1), 'tijolo', .012), L1=((1, 0), 'coluna', .012), M1=((0, 1), 'viga', .010), N1=((1, 0), 'caixotes', .016), P1=((-1, 0), 'cortina', .012), Q1=((1, 0), 'sacos'), R1=((-1, 0), 'barris'), S1=((1, 0), 'poste'), T1=((-1, 0), 'caixotes'))
EMENDAS = [(_O[_O.index(k) - 1], k, CORTES[k], *v) for k, v in _J.items()]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
