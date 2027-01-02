# plano.py : the man who gets white paint for the house and paints his apple trees (invented story; white trunks really stay cool in winter)
import json, os, math
import numpy as np
from mov import lisa, quica, chave as E
from macieira_medidas import *
H = os.path.dirname(os.path.abspath(__file__))
NQ = 1946
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
SOL = (.60, .50, -.62); SOLI = (.62, .46, -.44); SOLN = (-.35, .48, -.62); SOLT = SOL; SOLM = SOLI
TONS = dict(csombra='#4A3E5E', esc='#7A5E92', luz='#FFE9BE', ar=None, florada=.22, vinheta=.16)
OUTO = dict(TONS, csombra='#5A3E5A', esc='#8A5A8A', luz='#FFE2AE'); INV = dict(TONS, csombra='#6A7AB8', esc='#7A7EC0', luz='#FFF2DA'); NOITE = dict(TONS, csombra='#2A2F6A', esc='#4A52A8', luz='#FFDCA8', florada=.30); SALA = dict(TONS, csombra='#33265A', esc='#5A4A98', luz='#FFE0B4', florada=.26)
CORTES = dict(A1=0, B1=139, C1=184, D1=335, E1=436, F1=550, G1=664, H1=768, I1=862, J1=964, J2=1024, K1=1087, L1=1176, M1=1217, N1=1344, O1=1482, O2=1606, P1=1646, Q1=1743, R1=1813, fim=NQ)
_O = list(CORTES)
def _q(a): return (max(0, CORTES[a] - 9), min(NQ - 1, CORTES[_O[_O.index(a) + 1]] + 9))
PO, QU, VZ = 'orchard by the house', 'her bedroom', "the neighbor's farm"
LUGARES = dict(A1=PO, B1=PO, C1=PO, D1=PO, E1=PO, F1=PO, G1=QU, H1=VZ, I1=QU, J1=PO, J2=PO, K1=PO, L1=PO, M1=PO, N1=VZ, O1=VZ, O2=VZ, P1=PO, Q1=PO, R1=PO)
# ---------------------------------------------------------------- moments
TOCOS = [(.55, 4.9), (-.75, 5.9), (2.15, 4.15), (1.05, 6.3)]     # stumps of last winter
MALA = 300                                  # C1: the suitcase lands
BRANCO_D = [350, 364, 376, 388, 398, 408, 417, 425]   # D1: the trees behind him turn white
TAPA = 522                                  # E1: she slaps the brush away
BANG_G = 716; CAI_G = 746                   # G1: bang, she lands behind the bed
BANG_H = [806, 815, 824, 833]               # H1: four bangs
BANG_I = [870, 876, 881, 887, 892, 898, 903, 909, 914, 920]   # I1: a storm of bangs
POTE_J = 1002                               # J1: the pot lands on her head
BANG_K = 1133                               # K1: her own tree
RASGA_O = 1596; RASGA_O2 = 1617             # O1: the bark rips; O2: the pants rip
# ---------------------------------------------------------------- shared motion
def pulsa(q, L_, k=.16, w=1.3): return sum(math.exp(-(q - a) * k) * math.cos((q - a) * w) for a in L_ if q >= a)
def brilha(q, L_, d=3.): return sum(math.exp(-(q - a) / d) for a in L_ if q >= a)
def pint_A(q): return .56 + .0034 * q if q < 400 else -.1 + .66 * lisa((q - 1908) / 36.)      # paint height on his tree in A1 and R1 (the same at the seam)
def pint_D(q): return .66 + .46 * lisa((q - 345) / 85.)
def alt_D(i, q): return 1.12 * lisa((q - BRANCO_D[i % len(BRANCO_D)]) / 9.) - .1
def dia_F(q): return float(np.clip(1 - math.exp(-((q - 586) / 5.) ** 4) - lisa((q - 620) / 20.), 0, 1))
def racha_K(q): return 0. if q < BANG_K else .25 * quica(q - BANG_K, .5, .42, .16)
def quente_O(q): return .75 * lisa((q - 1496) / 34.) * (1 - lisa((q - 1550) / 16.))
def dia_O(q): return 1 - lisa((q - 1547) / 16.)
def gelo_O(q): return lisa((q - 1560) / 24.)
def racha_O(q): return 0. if q < RASGA_O else .17 * quica(q - RASGA_O, .5, .5, .2)
# ---------------------------------------------------------------- cameras
CAM_A = [E(0, (1.25, -4.5, 1.60), (-.55, 1.3, 1.10), 1560), E(75, (1.05, -4.35, 1.58), (-.50, 1.3, 1.11), 1600), E(148, (.70, -4.05, 1.55), (-.35, 1.3, 1.14), 1660)]
CLIPES = dict(
    A1=dict(ab=4., fo=[(0, 4.8), (148, 4.4)], cam=CAM_A),
    B1=dict(ab=4., fo=[(130, 2.6), (193, 2.4)], cam=[E(130, (-.20, .15, 1.52), (.54, 2.8, 1.20), 1330), E(160, (-.02, .20, 1.50), (.55, 2.8, 1.22), 1420), E(193, (.20, .25, 1.48), (.57, 2.8, 1.24), 1480)]),
    C1=dict(ab=4., fo=[(175, 3.0), (260, 4.1), (344, 3.9)], cam=[E(175, (.10, .9, .95), (.75, 4.6, .55), 1120), E(240, (.70, .55, 1.25), (1.25, 4.4, .82), 1180), E(290, (1.05, .45, 1.45), (1.55, 4.2, .98), 1230), E(344, (1.45, .75, 1.46), (1.62, 4.2, 1.02), 1290)], treme=[(MALA, .012, 6)]),
    D1=dict(ab=3.6, fo=[(326, 2.6), (445, 2.2)], cam=[E(326, (.95, -2.3, 1.50), (-.45, .1, 1.16), 1130), E(390, (.62, -2.25, 1.44), (-.52, .1, 1.18), 1200), E(445, (.25, -2.05, 1.40), (-.55, .1, 1.24), 1270)]),
    E1=dict(ab=4., fo=[(427, 4.6), (559, 3.9)], cam=[E(427, (3.10, .55, 1.62), (3.95, 5.5, 1.12), 1300), E(495, (3.55, .85, 1.56), (4.00, 5.5, 1.08), 1340), E(559, (4.05, 1.25, 1.52), (4.05, 5.5, 1.08), 1390)]),
    F1=dict(ab=3.2, tons=INV, fo=[(541, 4.4), (673, 4.1)], cam=[E(541, (1.90, -2.3, 1.55), (3.05, 4.0, 1.62), 1080), E(605, (2.35, -2.1, 1.52), (3.05, 4.0, 1.60), 1110), E(673, (2.85, -1.7, 1.48), (3.05, 4.0, 1.52), 1170)]),
    G1=dict(ab=4., tons=SALA, fo=[(655, 4.2), (773, 3.8)], cam=[E(655, (-.75, -3.1, 1.60), (-.35, 1.4, 1.0), 1290), E(712, (-.35, -2.95, 1.55), (-.28, 1.4, 1.02), 1330), E(773, (.20, -2.7, 1.50), (-.20, 1.4, 1.0), 1380)], treme=[(BANG_G, .024, 8), (CAI_G, .018, 7)]),
    H1=dict(ab=3.4, tons=NOITE, fo=[(759, 3.8), (871, 3.4)], cam=[E(759, (-.40, -3.1, 1.62), (-1.55, 2.2, 1.25), 1120), E(815, (-.85, -2.95, 1.55), (-1.62, 2.2, 1.24), 1160), E(871, (-1.35, -2.6, 1.50), (-1.68, 2.2, 1.24), 1210)], treme=[(a, .010, 5) for a in BANG_H]),
    I1=dict(ab=4., tons=SALA, fo=[(853, 3.1), (973, 2.6)], cam=[E(853, (.35, -1.55, 1.55), (.82, 1.5, 1.20), 1180), E(912, (.62, -1.35, 1.50), (.84, 1.5, 1.22), 1240), E(973, (1.00, -1.05, 1.48), (.84, 1.5, 1.28), 1330)], treme=[(a, .009, 4) for a in BANG_I]),
    J1=dict(ab=4., tons=NOITE, fo=[(955, 3.1), (1033, 2.7)], cam=[E(955, (1.05, 2.9, 1.48), (1.72, 6.1, 1.24), 1330), E(995, (1.35, 3.05, 1.46), (1.74, 6.1, 1.24), 1400), E(1033, (1.75, 3.25, 1.44), (1.82, 6.1, 1.22), 1430)]),
    J2=dict(ab=3.6, tons=NOITE, fo=[(1015, 3.9), (1096, 3.4)], cam=[E(1015, (3.05, 1.0, 1.50), (3.85, 5.4, 1.15), 1260), E(1055, (3.45, 1.25, 1.48), (4.08, 5.4, 1.14), 1310), E(1096, (3.80, 1.65, 1.46), (4.25, 5.4, 1.16), 1370)]),
    K1=dict(ab=4., tons=NOITE, fo=[(1078, 2.8), (1185, 3.3)], cam=[E(1078, (4.65, 2.1, 1.42), (4.28, 5.1, 1.24), 1370), E(1128, (4.40, 2.2, 1.44), (4.27, 5.1, 1.24), 1450), E(1142, (4.30, 1.9, 1.46), (4.26, 5.1, 1.26), 1270), E(1185, (4.05, 1.55, 1.48), (4.25, 5.1, 1.28), 1230)], treme=[(BANG_K, .040, 11)]),
    L1=dict(ab=4., tons=NOITE, fo=[(1167, 2.4), (1226, 2.2)], cam=[E(1167, (3.45, 1.15, 1.40), (4.02, 3.7, 1.18), 1400), E(1196, (3.66, 1.25, 1.38), (4.02, 3.7, 1.16), 1480), E(1226, (3.95, 1.35, 1.36), (4.02, 3.7, 1.10), 1500)]),
    M1=dict(ab=3.6, tons=NOITE, fo=[(1208, 4.1), (1280, 3.9), (1353, 3.7)], cam=[E(1208, (3.30, .55, 1.55), (3.95, 4.9, 1.04), 1200), E(1268, (3.44, .70, 1.50), (4.05, 4.9, 1.06), 1230), E(1310, (3.52, .90, 1.46), (4.10, 5.2, 1.13), 1250), E(1353, (3.64, 1.20, 1.43), (4.17, 5.4, 1.19), 1270)]),
    N1=dict(ab=3.4, tons=INV, fo=[(1335, 4.1), (1491, 4.0)], cam=[E(1335, (-2.35, -2.9, 1.60), (-1.75, 1.4, 1.14), 1180), E(1405, (-1.55, -2.95, 1.60), (-1.25, 1.4, 1.14), 1180), E(1446, (1.35, -2.95, 1.58), (2.05, 1.4, 1.12), 1180), E(1491, (1.95, -2.75, 1.55), (2.20, 1.4, 1.12), 1230)]),
    O1=dict(ab=4., tons=INV, fo=[(1473, 3.0), (1615, 2.6)], cam=[E(1473, (-1.95, -2.1, 1.35), (-1.30, 1.7, 1.30), 1180), E(1540, (-1.55, -1.95, 1.40), (-1.27, 1.7, 1.34), 1230), E(1590, (-1.30, -1.75, 1.44), (-1.25, 1.7, 1.38), 1290), E(1615, (-1.15, -1.95, 1.44), (-1.25, 1.7, 1.38), 1210)], treme=[(RASGA_O, .030, 8)]),
    O2=dict(ab=4., tons=INV, fo=[(1597, 3.3), (1655, 3.0)], cam=[E(1597, (-2.35, -2.7, 1.30), (-1.72, .7, .98), 1330), E(1625, (-2.05, -2.55, 1.28), (-1.72, .7, .98), 1400), E(1655, (-1.75, -2.4, 1.26), (-1.72, .7, .98), 1440)]),
    P1=dict(ab=4., tons=INV, fo=[(1637, 3.0), (1752, 2.7)], cam=[E(1637, (-1.55, -3.35, 1.38), (-.95, .25, 1.36), 1180), E(1695, (-1.15, -3.25, 1.40), (-.93, .25, 1.38), 1220), E(1752, (-.70, -3.0, 1.42), (-.90, .25, 1.38), 1260)]),
    Q1=dict(ab=4., tons=INV, fo=[(1734, 4.1), (1822, 3.7)], cam=[E(1734, (.05, -4.2, 1.55), (.48, .3, 1.10), 1270), E(1780, (.35, -4.1, 1.50), (.50, .3, 1.10), 1290), E(1822, (.70, -3.9, 1.46), (.52, .3, 1.12), 1310)]),
    R1=dict(ab=4., fo=[(1804, 3.9), (NQ, 4.8)], cam=[E(1804, (.95, -3.9, 1.50), (.18, .6, 1.10), 1440), E(1860, (1.10, -4.2, 1.55), (.02, .8, 1.10), 1480), E(1915, (1.24, -4.46, 1.60), (-.48, 1.25, 1.10), 1550), E(NQ, (1.25, -4.5, 1.60), (-.55, 1.3, 1.10), 1560)]))
for _c in CLIPES: CLIPES[_c]['q'] = _q(_c); CLIPES[_c].setdefault('tons', OUTO)
CLIPES['R1']['q'] = (1804, NQ - 1)
_J = dict(B1=((1, 0), 'tronco'), C1=((1, 0), 'sacos'), D1=((-1, 0), 'caixotes'), E1=((-1, 0), 'trigo'), F1=((1, 0), 'tronco2'), G1=((1, 0), 'cortina', .020), H1=((-1, 0), 'poste'), I1=((1, 0), 'cortina', .018), J1=((1, 0), 'coluna', .020), J2=((1, 0), 'tronco'), K1=((-1, 0), 'tronco2', .014), L1=((1, 0), 'sacos'), M1=((1, 0), 'barris'), N1=((1, 0), 'caixotes'), O1=((1, 0), 'tronco'), O2=((1, 0), 'trelica'), P1=((1, 0), 'tronco2'), Q1=((1, 0), 'poste'), R1=((-1, 0), 'trigo'))
EMENDAS = [(_O[_O.index(k) - 1], k, CORTES[k], *v) for k, v in _J.items()]
ZOOM = dict(D1=1.06, F1=1.22, G1=1.20, H1=1.30, I1=1.06, N1=1.20, J2=1.10, Q1=1.12, C1=1.06)
for _c, _z in ZOOM.items(): CLIPES[_c]['cam'] = [(k[0], k[1], k[2], k[3] * _z, *k[4:]) for k in CLIPES[_c]['cam']]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
def corre_M(q): t = lisa((q - 1212) / 50.); return 1.75 + 1.55 * t, 6.1 - 1.45 * t, 0.
def anda_S(q):
    """C1: she walks in with the suitcase"""
    t = lisa((q - 246) / 44.); return 3.75 - 1.72 * t, 3.95 - .55 * t, 0.
def mala_C(q):
    if q < 290: x, y, _ = anda_S(q); return (x - .46, y - .22, .42 + .03 * math.sin(q * .5))
    t = (q - 290) / float(MALA - 290); return (1.52 - .10 * min(t, 1), 3.18, .42 * max(0., 1 - t * t))
def pote_dy(q):
    """height (heads) and tilt of the soup pot over her head"""
    if q < 1020: t = lisa((q - 984) / 18.); k = q - POTE_J; return (-.62 * (1 - t) + (.06 * math.exp(-k * .3) * math.cos(k * 1.2) if k > 0 else 0), 4 * (1 - t) + (9 * math.exp(-k * .2) * math.sin(k * .9) if k > 0 else 0))
    if BANG_K <= q < 1176: k = (q - BANG_K) / 30.; return (min(0., -3.4 * k + 5.4 * k * k), 26 * math.sin(k * 9) * max(0, 1 - k * 1.4))
    return 0., 3 * math.sin(q * .2) if q < 1300 else -7.
def tinta_S(q): return .10 + .62 * lisa((q - 1740) / 62.)
