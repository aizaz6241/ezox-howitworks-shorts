# plano.py : the prisoner who puts sugar into his own prison wall (invented story; sugar really keeps cement from setting)
import json, os, math
import numpy as np
from mov import lisa, quica, chave as E
from prisao_medidas import *
H = os.path.dirname(os.path.abspath(__file__))
NQ = 1913
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
SOL = (.42, .60, -.66); SOLT = (.62, .42, -.42); SOLN = (-.25, -.62, -.52); SOLM = (-.45, -.62, -.60)
SOLF = (.35, -.62, -.62)                    # morning light on the outside of the wall
TONS = dict(csombra='#4A4660', esc='#6E6A9A', luz='#FFEFCC', ar=None, florada=.22, vinheta=.16)
DIA = dict(TONS); TARDE = dict(TONS, csombra='#4A3A5E', esc='#7A5A9A', luz='#FFD9A0', florada=.26); NOITE = dict(TONS, csombra='#2A2C5E', esc='#5458A8', luz='#FFDCA8', florada=.30); SALA = dict(TONS, csombra='#4A3448', esc='#6E5478', luz='#FFE6C0')
CORTES = dict(A1=0, B1=126, C1=177, C2=253, D1=331, E1=441, F1=570, G1=674, H1=780, I1=882, J1=984, K1=1053, L1=1141, M1=1192, N1=1322, O1=1443, O2=1524, P1=1632, Q1=1719, R1=1816, fim=NQ)
_O = list(CORTES)
def _q(a): return (max(0, CORTES[a] - 9), min(NQ - 1, CORTES[_O[_O.index(a) + 1]] + 9))
YA, OF, CE, DE = 'prison yard', "warden's office", 'cell', 'inside the cement'
LUGARES = dict(A1=YA, B1=YA, C1=OF, C2=YA, D1=CE, E1=CE, F1=YA, G1=OF, H1=YA, I1=YA, J1=YA, K1=YA, L1=YA, M1=YA, N1=YA, O1=DE, O2=DE, P1=YA, Q1=OF, R1=YA)
# ---------------------------------------------------------------- moments
CAI_F = [628, 636, 643, 650, 657]           # F1: the sugar sacks hit the ground
TIRA = 742                                  # G1: the handle comes off the door
GOLPE_I = [912, 929, 946, 963]              # I1: hammer hits
GOLPE_J = 1003; QUEBRA = 1040               # J1: hits, the hammer breaks
ENTRA = (1240, 1290)                        # M1: the handle goes into the wall
GIRA_N = (1334, 1346)                       # N1: he turns it
CAI_N = 1391                                # N1: the piece hits the grass
PEDRA_O = 1500                              # O1: the grains are stone
EMB = 1556                                  # O2: the sugar wraps them
# ---------------------------------------------------------------- moving things
def queda_N(q):
    """angle of the soft piece while it falls outwards (0 .. -pi/2)"""
    a, b = 1358, CAI_N
    if q <= a: return -.010 * lisa((q - 1346) / 10.)
    if q >= b: t = q - b; return -math.pi / 2 + .10 * abs(math.sin(t * .34)) * math.exp(-t * .16)
    t = (q - a) / float(b - a); return -.010 - (math.pi / 2 - .010) * t ** 2.3
def giro_N(q): return -1.05 * lisa((q - GIRA_N[0]) / 12.) + 1.05 * lisa((q - 1352) / 10.) * .6
def mac_M(q):
    """how far the handle stands off the wall"""
    if q < ENTRA[0]: return .30 - .012 * math.sin(q * .2)
    t = lisa((q - ENTRA[0]) / float(ENTRA[1] - ENTRA[0])); return .30 * (1 - t) - .012 * t
def cama_E(q):
    """the cot walks out of the cell to the right"""
    t = max(0., q - 503) / 36.; u = lisa(t * 1.1) * .4 + .6 * min(t, 1.4) ** 1.5; return ((-1.25 + 4.4 * u, -.30, .26 * lisa(t * 6.) + .02 * abs(math.sin(q * .45)) * (t > 0)), (0, .02 * math.sin(q * .45) * (t > 0), 0))
FECHA = [264 + i * 7 for i in range(9)]     # C2: the courses that close the gap
HPJ = (-.02, -.03, 1.36)                    # J1: where the hammer hits
def pote_E(q): return .18 + .27 * lisa((q - 482) / 10.) + .27 * lisa((q - 522) / 10.) + .26 * lisa((q - 549) / 10.)
def pote_D(q): return .10 + .22 * lisa((q - 402) / 26.)
def saco_F(i, q):
    """sugar sack i: falls from above, squashes, lies on the pile"""
    x, y, z, r = [(-.56, .0, 0., .06), (.0, .04, 0., -.05), (.56, -.02, 0., .08), (-.29, .02, .60, -.05), (.28, .02, .60, .06)][i]; h = CAI_F[i]; t = (q - h) / 30.; al = 4.9 * max(0., -t) * 1.1 * (abs(t) + .55) if t < 0 else 0; k = .16 * math.exp(-t * 9) * math.cos(t * 26) if t >= 0 else 0; return (x, y, z + al), r, k
# ---------------------------------------------------------------- cameras
CAM_A = [E(0, (-.10, -5.0, 1.78), (.42, 0, 1.00), 1330), E(70, (.10, -4.7, 1.72), (.44, 0, 1.02), 1380), E(135, (.45, -4.35, 1.70), (.52, 0, 1.12), 1430)]
CLIPES = dict(
    A1=dict(ab=4., fo=[(0, 4.3), (135, 3.7)], cam=CAM_A),
    B1=dict(ab=4., fo=[(117, 2.7), (186, 2.5)], cam=[E(117, (2.35, -3.6, 1.66), (1.50, -.7, 1.45), 1500), E(150, (2.10, -3.45, 1.62), (1.42, -.7, 1.46), 1600), E(186, (1.80, -3.4, 1.60), (1.36, -.7, 1.46), 1640)]),
    C1=dict(ab=4., tons=SALA, fo=[(168, 3.2), (262, 3.0)], cam=[E(168, (-.55, -3.1, 1.62), (.02, .7, 1.22), 1180), E(215, (-.10, -2.95, 1.55), (.06, .7, 1.24), 1230), E(262, (.35, -2.75, 1.50), (.08, .7, 1.26), 1290)]),
    C2=dict(ab=3.4, fo=[(244, 5.), (340, 7.)], cam=[E(244, (.6, -6.6, 2.9), (1.6, .4, 1.25), 1080), E(292, (1.2, -6.2, 2.5), (1.68, .4, 1.25), 1130), E(340, (1.7, -5.2, 2.0), (1.68, .4, 1.30), 1200)]),
    D1=dict(ab=4., tons=SALA, fo=[(322, 3.0), (450, 2.7)], cam=[E(322, (-.35, -2.9, 1.45), (.10, .6, 1.08), 1230), E(390, (.10, -2.75, 1.40), (.14, .6, 1.08), 1300), E(450, (.55, -2.5, 1.36), (.22, .55, 1.05), 1380)]),
    E1=dict(ab=4., tons=SALA, fo=[(432, 4.2), (579, 3.7)], cam=[E(432, (-.65, -4.1, 1.70), (.0, .7, 1.02), 1110), E(505, (.05, -4.0, 1.62), (.12, .7, 1.00), 1130), E(579, (.55, -3.6, 1.50), (.40, .6, 1.02), 1180)]),
    F1=dict(ab=4., fo=[(561, 4.2), (683, 3.9)], cam=[E(561, (-.85, -5.0, 1.72), (-.02, 0, 1.12), 1230), E(625, (-.15, -4.9, 1.70), (.05, 0, 1.14), 1250), E(683, (.45, -4.4, 1.66), (.10, 0, 1.16), 1330)], treme=[(a, .010, 5) for a in CAI_F]),
    G1=dict(ab=4., tons=SALA, fo=[(665, 3.9), (789, 3.2)], cam=[E(665, (-.10, -2.3, 1.60), (-1.12, 1.75, 1.22), 1230), E(730, (-.50, -2.0, 1.52), (-1.14, 1.75, 1.22), 1260), E(789, (-.95, -1.5, 1.50), (-1.12, 1.75, 1.30), 1330)]),
    H1=dict(ab=4., fo=[(771, 4.6), (891, 4.0)], cam=[E(771, (.55, -5.5, 1.85), (1.55, 0, 1.25), 1200), E(835, (1.15, -5.2, 1.80), (1.60, 0, 1.25), 1230), E(891, (1.75, -4.7, 1.74), (1.62, 0, 1.24), 1290)]),
    I1=dict(ab=3.6, fo=[(873, 3.6), (993, 3.0)], cam=[E(873, (-4.6, -2.7, 1.75), (-1.8, -.45, 1.55), 1120), E(930, (-3.9, -2.8, 1.70), (-1.25, -.45, 1.50), 1140), E(993, (-3.0, -2.9, 1.64), (-.55, -.45, 1.46), 1190)], treme=[(a, .008, 5) for a in GOLPE_I]),
    J1=dict(ab=4., fo=[(975, 2.5), (1062, 2.3)], cam=[E(975, (-1.35, -2.75, 1.42), (-.42, -.25, 1.34), 1330), E(1010, (-1.05, -2.65, 1.40), (-.38, -.25, 1.34), 1400), E(1062, (-.92, -2.7, 1.40), (-.46, -.25, 1.36), 1330)], treme=[(GOLPE_J, .022, 7), (QUEBRA, .030, 8)]),
    K1=dict(ab=4., fo=[(1044, 3.8), (1150, 3.2)], cam=[E(1044, (.65, -4.7, 1.70), (1.10, 0, 1.08), 1200), E(1100, (1.10, -4.4, 1.62), (1.30, 0, 1.12), 1240), E(1150, (1.60, -3.9, 1.56), (1.42, 0, 1.18), 1400)]),
    L1=dict(ab=4., fo=[(1132, 2.5), (1201, 2.3)], cam=[E(1132, (.55, -3.75, 1.52), (.98, -.9, 1.46), 1450), E(1165, (.72, -3.6, 1.50), (1.04, -.9, 1.47), 1520), E(1201, (.95, -3.5, 1.50), (1.10, -.9, 1.48), 1560)]),
    M1=dict(ab=4., tons=NOITE, sol=SOLN, fo=[(1183, 3.6), (1250, 2.4), (1331, 2.1)], cam=[E(1183, (2.75, -3.5, 1.62), (1.35, -.2, 1.22), 1180), E(1245, (2.55, -2.75, 1.50), (1.56, -.2, 1.22), 1290), E(1331, (2.25, -2.45, 1.44), (1.62, -.2, 1.20), 1330)]),
    N1=dict(ab=3.4, tons=NOITE, sol=SOLN, fo=[(1313, 3.4), (1390, 4.4), (1452, 4.6)], cam=[E(1313, (2.35, -3.5, 1.55), (1.52, -.1, 1.15), 1200), E(1365, (2.10, -4.1, 1.60), (1.45, 0, 1.12), 1230), E(1452, (1.55, -4.5, 1.66), (1.42, .3, 1.10), 1360)], treme=[(CAI_N, .026, 9)]),
    O1=dict(ab=4., sol=(.35, .60, -.72), fo=[(1434, 4.6), (1533, 4.2)], chao=None, cam=[E(1434, (-1.3, -5.2, .35), (-.15, 0, .05), 1080), E(1485, (-.4, -4.9, .20), (0, 0, .02), 1130), E(1533, (.5, -4.6, .10), (.05, 0, .02), 1160)], treme=[(PEDRA_O, .014, 6)]),
    O2=dict(ab=4., sol=(.35, .60, -.72), fo=[(1515, 4.6), (1641, 4.2)], chao=None, cam=[E(1515, (.9, -5.0, .30), (.10, 0, .05), 1090), E(1575, (.1, -4.8, .20), (0, 0, .02), 1130), E(1641, (-.8, -4.4, .15), (-.05, 0, .02), 1180)]),
    P1=dict(ab=4., sol=SOLF, fo=[(1623, 5.2), (1728, 4.2)], cam=[E(1623, (2.55, 6.4, 2.05), (1.62, .3, .98), 1150), E(1680, (1.95, 6.0, 1.90), (1.62, .3, .98), 1190), E(1728, (1.45, 5.2, 1.75), (1.62, .3, 1.02), 1200)]),
    Q1=dict(ab=4., tons=SALA, fo=[(1710, 3.3), (1825, 3.0)], cam=[E(1710, (.55, -3.1, 1.62), (.05, .7, 1.24), 1150), E(1765, (.10, -2.95, 1.56), (.02, .7, 1.26), 1200), E(1825, (-.35, -2.7, 1.50), (.0, .7, 1.30), 1270)]),
    R1=dict(ab=4., fo=[(1807, 3.7), (NQ, 4.3)], cam=[E(1807, (-.95, -4.3, 1.66), (.40, 0, 1.08), 1410), E(1860, (-.45, -4.75, 1.74), (.42, 0, 1.02), 1350), E(NQ, (-.10, -5.0, 1.78), (.42, 0, 1.00), 1330)]))
for _c in CLIPES: CLIPES[_c]['q'] = _q(_c); CLIPES[_c].setdefault('tons', DIA)
CLIPES['R1']['q'] = (1807, NQ - 1)
_J = dict(B1=((1, 0), 'caixotes'), C1=((1, 0), 'cortina', .020), C2=((1, 0), 'sacos'), D1=((1, 0), 'coluna', .020), E1=((-1, 0), 'cortina', .018), F1=((1, 0), 'sacos'), G1=((-1, 0), 'coluna', .020), H1=((1, 0), 'caixotes'), I1=((1, 0), 'barris'), J1=((1, 0), 'trelica'), K1=((1, 0), 'tronco2'), L1=((-1, 0), 'poste'), M1=((-1, 0), 'barris', .012), N1=((1, 0), 'caixotes'), O1=((0, -1), 'viga', .022), O2=((-1, 0), 'sacos'), P1=((-1, 0), 'trigo'), Q1=((-1, 0), 'cortina', .018), R1=((1, 0), 'sacos'))
EMENDAS = [(_O[_O.index(k) - 1], k, CORTES[k], *v) for k, v in _J.items()]
ZOOM = dict(A1=1.14, C1=1.06, C2=1.30, D1=1.08, E1=1.34, F1=1.0, G1=1.10, H1=1.12, R1=1.14, K1=1.22, P1=1.62, O1=1.14, O2=1.14, Q1=1.02)
for _c, _z in ZOOM.items(): CLIPES[_c]['cam'] = [(k[0], k[1], k[2], k[3] * _z, *k[4:]) for k in CLIPES[_c]['cam']]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
# ---------------------------------------------------------------- grains of cement (x, y, z, radius); the first six have faces
GRAOS = [(-.62, -.55, .62, .50), (.66, -.60, .58, .54), (.02, -.75, -.42, .56), (-1.22, -.10, -.40, .48), (1.24, -.15, -.48, .50), (.05, .35, 1.42, .50), (-1.45, .55, 1.30, .52), (1.55, .50, 1.40, .50), (-.62, .25, -1.42, .54), (.72, .20, -1.45, .52), (-1.9, .9, .30, .55), (1.98, .85, .38, .52), (.0, 1.0, .42, .60), (-1.75, .8, -1.40, .5), (1.85, .75, -1.45, .55), (.05, .95, 2.35, .5), (-1.1, 1.1, 2.3, .5), (1.2, 1.2, 2.4, .55), (0., .8, -2.4, .55)]
def grao_q(i, q, acucar):
    """place, turn and size of grain i: they drink and lock together, or stay loose and wobble"""
    x, y, z, R = GRAOS[i]; w = np.array([math.sin(q * .07 + i * 1.7), .3 * math.sin(q * .05 + i), math.cos(q * .06 + i * 2.1)])
    if not acucar: t = lisa((q - 1470) / 28.); solto = 1 - lisa((q - PEDRA_O + 8) / 8.); return tuple(np.array([x, y, z]) * (1.12 - .14 * t) + w * .05 * solto), .25 * i + .06 * math.sin(q * .05 + i) * solto, 1 + .13 * t
    u = max(0., q - 1604); g = .11 * math.sin(u * .42 - x * 1.2) * math.exp(-u * .035) if u > 0 else 0.; return tuple(np.array([x, y, z]) * 1.16 + w * .06 + np.array([g * 1.2, 0, g * .8 * math.cos(x * 2)])), .25 * i + .08 * math.sin(q * .06 + i), 1.
