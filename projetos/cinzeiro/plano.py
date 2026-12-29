# plano.py : the groom who stole the ashtray of an airplane bathroom (invented story, real law and real reason)
import json, os, math
import numpy as np
from mov import lisa, quica, chave as E
from dedo_medidas import *
from cinzeiro_medidas import *
H = os.path.dirname(os.path.abspath(__file__))
NQ = 2034
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
SOL = (.45, .62, -.64); SOLT = (.70, .45, -.40); SOLP = (-.50, .62, -.60)
TONS = dict(csombra='#3E3A5E', esc='#7A6AA0', luz='#FFECCB', ar=None, florada=.20, vinheta=.18, sombra='contato')
DIA = dict(ar=('#CFE2F2', 60, 420, .40), luz='#FFF2D8', csombra='#4A5A86', sombra='contato')
TARDE = dict(TONS, csombra='#4A3260', esc='#80589A', luz='#FFD9A8'); NOITE = dict(TONS, csombra='#2E2A5A', esc='#665CA6', luz='#FFE0B0', florada=.26)
CEU = dict(TARDE, ar=('#F0B8A8', 90, 900, .35), chao=None); PATIO = dict(csombra='#4A4A6E', esc='#7A6AA0', luz='#FFE9BE', ar=('#E6D2D8', 60, 700, .35), florada=.20, vinheta=.18)
CORTES = dict(A1=0, B1=129, C1=240, D1=350, E1=429, F1=543, G1=609, H1=742, H2=798, J1=859, K1=976, L1=1092, M1=1237, M2=1300, N1=1364, O1=1541, P1=1660, Q1=1773, R1=1872, S1=1917, fim=NQ)
_O = list(CORTES)
def _q(a): return (max(0, CORTES[a] - 9), min(NQ - 1, CORTES[_O[_O.index(a) + 1]] + 9))
CA, BA, AE, CE = 'plane cabin', 'airplane bathroom', 'airfield', 'in the sky'
LUGARES = dict(A1=CA, B1=BA, C1=CA, D1=CA, E1=CA, F1=CA, G1=CA, H1=CE, H2=CA, J1=BA, K1=BA, L1=BA, M1=BA, M2=CE, N1=BA, O1=AE, P1=BA, Q1=CA, R1=BA, S1=BA)
# ---------------------------------------------------------------- moments
HY = FIL(1)                                     # row of the couple
PEGA = 209                                      # B1: he pulls the ashtray off the door
SOBE, POE, BAIXA = 562, 580, 592                # F1: hat up, ashtray on the head, hat down
BATIDAS = (1043, 1051, 1059)                    # K1: somebody knocks
CAI = (1150, 1178)                              # L1: cigarette leaves the hand, lands on the paper
VOLTA = 1407                                    # N1: ashtray jumps back on the door
APAGA = 1450                                    # N1: he puts the cigarette out in it
DEVOLVE = 1752                                  # P1: back on the door
def brasa(q): return 0. if q < CAI[1] else .25 * lisa((q - CAI[1]) / 30.) * (.8 + .2 * math.sin(q * .6)) if q < 1237 else (.4 + 7.5 * lisa((q - 1240) / 45.)) * (.82 + .18 * math.sin(q * .9) * math.sin(q * .37 + 1))
def cig_L(q):
    """the cigarette falls through the flap onto the paper towels"""
    a, b = CAI; t = min(max((q - a) / (b - a), 0.), 1.); return (ABA[0] - .02 + .03 * t, ABA[1] + .10 - .13 * t, ABA[2] - .10 - .19 * t ** 1.8 + (.02 * abs(math.sin((q - b) * .5)) * math.exp(-(q - b) * .2) if q > b else 0.)), 40 + 330 * t
def cinz_N(q):
    """the ashtray flies in and slams against the door"""
    t = min(max((q - 1384) / (VOLTA - 1384.), 0), 1); u = 1 - t; b = math.exp(-max(q - VOLTA, 0) * .22) * math.sin(max(q - VOLTA, 0) * .9) * (q > VOLTA); return (CIN[0] + .9 * u ** 1.4, CIN[1] - 1.9 * u ** 1.2, CIN[2] + .55 * math.sin(math.pi * u) * u + .8 * u ** 2), (.0, 6.28 * u * 1.0, .10 * b)
def hora_O(q):
    """O1: 0 = noon .. 1 = night, nine hours in three seconds"""
    return min(max((q - 1541) / 100., 0), 1)
def carr_Q(q): return 2.7 - .0205 * (q - 1764)   # Q1: the captain walks down the aisle
def voo_H(q): u = q - 733; return ((9.5 - .16 * u, 58., 3.2 + .3 * math.sin(q * .06)), (-.06 + .02 * math.sin(q * .07), 0, -math.pi / 2 + .38))
def voo_M(q): u = q - 1291; return ((6.8 - .10 * u, 60., 5.0 - .0011 * u ** 2), (.02 + .0042 * u, .012 * math.sin(q * .5), -math.pi / 2 + .30))
# ---------------------------------------------------------------- cameras
CLIPES = dict(
    A1=dict(ab=4., fo=[(0, 2.15), (138, 1.9)], cam=[E(0, (.02, .28, 1.38), (-1.17, 2.25, .90), 1290), E(60, (-.14, .34, 1.36), (-1.17, 2.25, .91), 1330), E(138, (-.42, .44, 1.32), (-1.10, 2.25, .92), 1400)]),
    B1=dict(ab=4., fo=[(120, 2.8), (249, 2.4)], cam=[E(120, (.62, -2.75, 1.55), (-.14, 0, 1.06), 1420), E(185, (.38, -2.60, 1.50), (-.18, 0, 1.04), 1480), E(218, (.18, -2.52, 1.46), (-.34, 0, 1.01), 1500), E(249, (.05, -2.45, 1.42), (-.36, 0, 1.00), 1540)]),
    C1=dict(ab=3.4, fo=[(231, 3.3), (359, 3.3)], cam=[E(231, (-.42, -1.75, 1.58), (-.58, 2.0, .98), 1560), E(300, (-.30, -1.65, 1.56), (-.57, 2.0, .98), 1610), E(359, (-.14, -1.50, 1.52), (-.60, 2.0, .99), 1660)]),
    D1=dict(ab=4., fo=[(341, 2.4), (438, 2.2)], cam=[E(341, (-.02, .10, 1.46), (-1.00, 2.4, 1.00), 1270), E(438, (-.46, .16, 1.42), (-.94, 2.4, 1.02), 1330)]),
    E1=dict(ab=4., fo=[(420, 2.0), (500, 1.75), (552, 1.5)], cam=[E(420, (-.35, .40, 1.40), (-1.22, 2.2, .86), 1270), E(490, (-.62, .52, 1.36), (-1.30, 2.2, .89), 1370), E(552, (-.85, .62, 1.34), (-1.34, 2.2, .94), 1480)]),
    F1=dict(ab=4., fo=[(534, 1.8), (618, 1.6)], cam=[E(534, (-.10, .55, 1.42), (-.88, 2.2, 1.06), 1340), E(576, (-.28, .56, 1.44), (-.80, 2.2, 1.12), 1320), E(618, (-.52, .60, 1.44), (-.84, 2.2, 1.10), 1440)]),
    G1=dict(ab=3.4, chao=.2, tons=TARDE, fo=[(600, 1.9), (751, 1.9)], cam=[E(600, (1.75, 2.05, .78), (-.1, 1.95, .36), 1180), E(660, (1.72, .95, .72), (-.1, .90, .36), 1180), E(712, (1.66, -.60, .68), (-.1, -.62, .36), 1230), E(751, (1.50, -.02, .66), (-.1, .00, .36), 1330)]),
    H1=dict(ab=2.2, tons=CEU, chao=None, sol=SOLT, fo=[(733, 60.), (807, 55.)], cam=[E(733, (0, 0, -.5), (1.2, 60, 3.8), 1500), E(770, (0, 0, 0), (.4, 60, 3.6), 1640), E(807, (0, 0, .4), (-.9, 60, 3.4), 1780)]),
    H2=dict(ab=4., tons=TARDE, sol=SOLT, fo=[(789, 1.9), (868, 1.7)], cam=[E(789, (.36, .42, 1.42), (-.66, 2.25, .82), 1130), E(830, (.20, .50, 1.36), (-.62, 2.25, .80), 1180), E(868, (.02, .62, 1.30), (-.66, 2.22, .78), 1240)]),
    J1=dict(ab=4., fo=[(850, 2.7), (985, 2.2)], cam=[E(850, (-.65, -2.75, 1.36), (-.04, 0, 1.06), 1450), E(915, (-.40, -2.55, 1.34), (-.05, 0, 1.07), 1560), E(985, (-.10, -2.25, 1.34), (-.04, 0, 1.14), 1700)]),
    K1=dict(ab=4., fo=[(967, 2.8), (1101, 2.4)], cam=[E(967, (.62, -2.55, 1.42), (.02, .7, .88), 1180), E(1036, (.40, -2.35, 1.40), (.0, .7, .88), 1220), E(1101, (.12, -2.00, 1.38), (-.02, .7, .94), 1250)], treme=[(a, .010, 5) for a in BATIDAS]),
    L1=dict(ab=4., chao=.2, fo=[(1083, 2.4), (1150, 1.8), (1246, 1.2)], cam=[E(1083, (-.45, -2.05, 1.30), (.10, .5, .98), 1130), E(1138, (-.20, -1.75, 1.05), (.22, .5, .76), 1200), E(1180, (.10, -1.35, .72), (.45, .5, .40), 1330), E(1246, (.32, -.98, .62), (.52, .5, .34), 1420)]),
    M1=dict(ab=4., chao=.2, fo=[(1228, 1.35), (1309, 1.8)], cam=[E(1228, (.62, -.95, .56), (.50, .5, .36), 1250), E(1262, (.45, -1.15, .66), (.48, .5, .50), 1180), E(1309, (.15, -1.65, .88), (.38, .5, .74), 1120)], treme=[(1262, .010, 7)]),
    M2=dict(ab=2.2, tons=CEU, chao=None, sol=SOLT, fo=[(1291, 60.), (1373, 55.)], cam=[E(1291, (0, 0, .3), (.8, 60, 5.0), 1500), E(1332, (0, 0, .1), (.2, 60, 4.4), 1560), E(1373, (0, 0, -.2), (-.8, 60, 3.2), 1620)]),
    N1=dict(ab=4., fo=[(1355, 2.7), (1450, 2.4), (1550, 2.0)], cam=[E(1355, (.70, -2.75, 1.52), (.02, 0, 1.10), 1430), E(1420, (.42, -2.50, 1.44), (-.02, 0, 1.10), 1520), E(1490, (.10, -2.35, 1.42), (-.02, 0, 1.13), 1600), E(1550, (-.14, -2.20, 1.42), (.0, 0, 1.18), 1700)]),
    O1=dict(ab=6., tons=PATIO, fo=[(1532, 5.), (1669, 4.2)], cam=[E(1532, (-1.3, -3.4, 1.55), (.10, 34, 4.4), 1010), E(1600, (-.75, -3.1, 1.45), (.05, 34, 4.1), 1060), E(1669, (-.20, -2.7, 1.38), (.0, 34, 3.8), 1120)]),
    P1=dict(ab=4., tons=NOITE, fo=[(1651, 2.7), (1782, 2.2)], cam=[E(1651, (-.62, -2.75, 1.46), (-.16, 0, 1.12), 1420), E(1715, (-.32, -2.55, 1.44), (-.16, 0, 1.10), 1500), E(1782, (.02, -2.25, 1.40), (-.18, 0, 1.10), 1620)]),
    Q1=dict(ab=3.6, tons=NOITE, fo=[(1764, 3.4), (1881, 2.4)], cam=[E(1764, (.24, -1.75, 1.66), (.0, 2.4, 1.02), 1270), E(1825, (.10, -1.90, 1.62), (.0, 2.4, 1.00), 1270), E(1881, (-.10, -2.05, 1.56), (.0, 2.4, .98), 1260)]),
    R1=dict(ab=4., tons=NOITE, fo=[(1863, 2.3), (1926, 2.1)], cam=[E(1863, (-.56, -2.45, 1.44), (.02, 0, 1.08), 1560), E(1926, (-.26, -2.30, 1.42), (.04, 0, 1.10), 1640)]),
    S1=dict(ab=4., tons=NOITE, fo=[(1908, 2.0), (NQ, 1.75)], cam=[E(1908, (.50, -3.55, 1.46), (.06, -1.5, 1.20), 1130), E(1965, (.30, -3.45, 1.46), (.05, -1.5, 1.24), 1190), E(NQ, (.10, -3.28, 1.46), (.02, -1.5, 1.26), 1270)]))
for _c in CLIPES: CLIPES[_c]['q'] = _q(_c)
CLIPES['S1']['q'] = (1908, NQ - 1)
ZOOM = dict(K1=1.22, N1=.86, R1=.70, O1=1.06, J1=.86, G1=1.12, Q1=1.20, H2=1.08)
for _c, _z in ZOOM.items(): CLIPES[_c]['cam'] = [(k[0], k[1], k[2], k[3] * _z, *k[4:]) for k in CLIPES[_c]['cam']]
_J = dict(B1=((1, 0), 'cortina', .014), C1=((-1, 0), 'coluna'), D1=((1, 0), 'poste'), E1=((-1, 0), 'cortina', .014), F1=((1, 0), 'coluna', .014), G1=((0, -1), 'viga', .010), H1=((1, 0), 'caixotes', .010), H2=((-1, 0), 'cortina', .012), J1=((1, 0), 'coluna', .014), K1=((-1, 0), 'poste', .014), L1=((1, 0), 'cortina', .012), M1=((0, -1), 'tijolo', .008), M2=((-1, 0), 'coluna', .010), N1=((1, 0), 'cortina', .012), O1=((-1, 0), 'caixotes', .012), P1=((1, 0), 'poste', .014), Q1=((-1, 0), 'cortina', .014), R1=((1, 0), 'coluna', .012), S1=((-1, 0), 'poste', .012))
EMENDAS = [(_O[_O.index(k) - 1], k, CORTES[k], *v) for k, v in _J.items()]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
