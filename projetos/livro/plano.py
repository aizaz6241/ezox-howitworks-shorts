# plano.py : the man who only wants to read the last page (invented story, real reason why planes go dark before landing)
import json, os, math
import numpy as np
from mov import lisa, quica, chave as E
from livro_medidas import *
H = os.path.dirname(os.path.abspath(__file__))
NQ = 1964
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
SOL = (.45, .62, -.64)
TONS = dict(csombra='#2A2350', esc='#5A4A9A', luz='#FFE4C4', ar=None, florada=.30, vinheta=.24, sombra='nao')
FORA = dict(TONS, ar=('#2A3A7E', 90, 1400, .55), florada=.40)
CORTES = dict(A1=0, B1=140, C1=250, E1=455, F1=573, G1=640, H1=751, I1=893, J1=977, K1=1106, L1=1203, M1=1366, N1=1433, O1=1549, P1=1599, S1=1834, fim=1964)
_O = list(CORTES)
def _q(a): return (max(0, CORTES[a] - 9), min(NQ - 1, CORTES[_O[_O.index(a) + 1]] + 9))
CAB = 'plane cabin at night'
LUGARES = {c: CAB for c in _O[:-1]}; LUGARES.update(I1='over the city at night', L1='front door and dark garden')
# ---- light: how bright each row is (0 = lights off .. 1 = lights on)
def ap(q, a, d=5): return 1 - lisa((q - a) / d)
def pul(q, L, d=8.): return max([math.exp(-(q - a) / d) for a in L if q >= a] or [0.])
def nivel_A(k, q): return ap(q, (22, 50, 80, 109, 118, 124)[min(k, 5)])
MORTE = 176                                                     # his little lamp dies
def lamp_B(q): return (1. if q < 158 else 0.) * 0 + (.9 * (q >= 166) * (.55 + .45 * math.sin(q * 2.3)) if q < MORTE else 0.)
TOQUE = (390, 437)                                              # sword hits a thing
BATE = (474, 501, 527, 549)                                     # sword hits his head
FLASH = (578, 590, 613, 630)                                    # one word a hit
def espada(q): return pul(q, TOQUE + BATE + FLASH, 9.)
PULOS = dict(tel1=775, glow=799, tel2=813, sueter=868)          # lights that come out in H1
def luz_H(q):
    if q >= 1091: return 0.
    v = .30 * lisa((q - 775) / 4) + .16 * lisa((q - 799) / 4) + .22 * lisa((q - 813) / 4) + .42 * lisa((q - 868) / 5)
    if q > 1076: v = .90 if q < 1081 else .52 if q < 1086 else .30
    return v
TOCA = 1037                                                     # wheels on the ground
def pisca(q, i): return .55 + .45 * math.sin(q * .42 + i * 2.1)  # bulbs on the sweater
def dial(q): return 2.0 - 3.6 * lisa((q - 1459) / 22.)
def nivel_N(k, q): return .96 * (1 - lisa((q - 1460) / 24.)) + .02
PATCH = 1727                                                    # the pirate flips up his patch
APAGA_S = 1922
def nivel_S(k, q): return .70 * ap(q, APAGA_S, 6) + .02
PORTA = lambda q: 1. - lisa((q - 1254) / 11.)                   # garden door: open, falls shut
OLHOS = lambda q: .05 + .30 * lisa((q - 1318) / 26.) + .62 * lisa((q - 1334) / 26.)
# ---- places people move through
def voo(q): u = q - 884; return ((5.2 - .055 * u, 27., 3.4 - .040 * u), (-.05, .0, -math.pi / 2 + .42))
VS = .36
def no_voo(p, q):
    """point of the plane (its own metres) in the world, frame q"""
    (x, y, z), (a, b, c) = voo(q); v = np.array(p, float) * VS; ca, sa, cc, sc = math.cos(a), math.sin(a), math.cos(c), math.sin(c); v = np.array([v[0], v[1] * ca - v[2] * sa, v[1] * sa + v[2] * ca]); return np.array([v[0] * cc - v[1] * sc + x, v[0] * sc + v[1] * cc + y, v[2] + z])
CLIPES = dict(
    A1=dict(ab=4.5, fo=[(0, 2.9), (149, 2.0)], cam=[E(0, (.34, -1.30, 1.46), (-.72, 1.25, 1.11), 1230), E(70, (.22, -1.05, 1.43), (-.80, 1.22, 1.13), 1210), E(149, (-.04, -.72, 1.38), (-.93, 1.2, 1.15), 1160)]),
    B1=dict(ab=5., fo=[(131, 2.), (259, 1.9)], cam=[E(131, (.52, -.55, .98), (-.92, 1.15, 1.38), 1030), E(196, (.34, -.52, 1.00), (-.90, 1.15, 1.40), 1070), E(259, (.10, -.50, 1.06), (-.90, 1.15, 1.36), 1090)], treme=[(MORTE, .010, 5)]),
    C1=dict(ab=5., fo=[(241, 2.0), (315, 1.65), (370, 1.65), (464, 2.0)], cam=[E(241, (.45, -.62, 1.36), (-1.00, 1.15, 1.18), 1030), E(300, (-.10, -.34, 1.42), (-1.40, 1.10, 1.33), 1190), E(362, (-.34, -.28, 1.40), (-1.46, 1.10, 1.34), 1230), E(406, (-.10, -.62, 1.36), (-1.30, 1.15, 1.24), 1130), E(464, (-.24, -.64, 1.34), (-1.24, 1.15, 1.22), 1120)], treme=[(390, .008, 5), (437, .010, 5)]),
    E1=dict(ab=5., fo=[(446, 2.0), (582, 1.9)], cam=[E(446, (.42, -.60, 1.42), (-1.08, 1.15, 1.20), 1100), E(512, (.20, -.56, 1.40), (-1.06, 1.15, 1.20), 1140), E(582, (-.08, -.56, 1.36), (-1.02, 1.15, 1.18), 1180)], treme=[(a, .013, 4) for a in BATE]),
    F1=dict(ab=6., chao=None, fo=[(564, .62), (649, .50)], cam=[E(564, (-.80, 1.27, 1.44), (-.90, .82, .945), 1650), E(606, (-.86, 1.25, 1.42), (-.925, .82, .94), 1760), E(649, (-.92, 1.22, 1.39), (-.945, .82, .935), 1880)], treme=[(a, .016, 4) for a in FLASH]),
    G1=dict(ab=4., fo=[(631, 2.4), (760, 2.6)], cam=[E(631, (.52, -.88, 1.46), (-.72, 1.15, 1.24), 1010), E(690, (.34, -.94, 1.46), (-.80, 1.2, 1.24), 1020), E(760, (.10, -.98, 1.48), (-.92, 1.3, 1.25), 1050)]),
    H1=dict(ab=4., fo=[(742, 2.5), (902, 2.1)], cam=[E(742, (.35, -1.00, 1.50), (-.78, 1.3, 1.25), 1020), E(820, (.10, -.92, 1.47), (-.74, 1.3, 1.25), 1030), E(902, (-.18, -.80, 1.42), (-.66, 1.25, 1.22), 1040)]),
    I1=dict(ab=2.6, chao=None, tons=FORA, fo=[(884, 24.), (986, 22.)], cam=[E(884, (-2.2, .0, 2.4), (.5, 26., 1.9), 1000), E(935, (-1.2, .8, 1.6), (.2, 26., 1.0), 1060), E(986, (-.4, 2.2, .7), (-.2, 26., .0), 1160)]),
    J1=dict(ab=5., fo=[(968, 1.9), (1115, 1.7)], cam=[E(968, (.18, -.62, 1.42), (-.78, 1.15, 1.18), 1130), E(1030, (.02, -.50, 1.38), (-.80, 1.15, 1.16), 1190), E(1115, (-.14, -.44, 1.36), (-.82, 1.15, 1.18), 1210)], treme=[(TOCA, .040, 9), (1050, .018, 7)]),
    K1=dict(ab=4., fo=[(1097, 2.0), (1212, 2.0)], cam=[E(1097, (-1.02, -.92, 1.42), (-.46, 1.2, 1.18), 1020), E(1150, (-1.08, -.86, 1.42), (-.50, 1.2, 1.18), 1040), E(1212, (-1.16, -.74, 1.40), (-.58, 1.2, 1.20), 1090)]),
    L1=dict(ab=3.6, chao=.3, fo=[(1194, 5.4), (1262, 3.4), (1375, 2.9)], cam=[E(1194, (1.15, -5.9, 1.62), (.05, -.4, 1.42), 1350), E(1240, (.80, -5.6, 1.5), (.10, -1.4, 1.22), 1330), E(1280, (.62, -5.3, 1.42), (.30, -2.3, 1.12), 1290), E(1330, (.50, -5.2, 1.40), (.44, -2.5, 1.06), 1240), E(1375, (.30, -5.3, 1.42), (.52, -2.6, 1.05), 1220)]),
    M1=dict(ab=3.4, fo=[(1357, 4.), (1442, 2.4)], cam=[E(1357, (.10, -3.2, 1.10), (.0, 4.5, 1.30), 940), E(1400, (.04, -1.1, 1.22), (.0, 4.5, 1.42), 960), E(1442, (-.02, .55, 1.36), (.0, 4.5, 1.56), 1000)]),
    N1=dict(ab=3.4, fo=[(1424, 3.6), (1558, 2.4)], cam=[E(1424, (.34, -1.55, 1.62), (.06, 2.4, 1.26), 1120), E(1490, (.16, -1.40, 1.56), (-.04, 2.2, 1.22), 1130), E(1558, (-.08, -1.15, 1.50), (-.14, 2.0, 1.20), 1130)]),
    O1=dict(ab=5., fo=[(1540, 1.6), (1608, 1.5)], cam=[E(1540, (.04, -.56, 1.40), (-.36, 1.1, 1.20), 1000), E(1575, (-.08, -.48, 1.38), (-.38, 1.1, 1.21), 1040), E(1608, (-.22, -.42, 1.36), (-.42, 1.1, 1.22), 1080)]),
    P1=dict(ab=5., fo=[(1590, 1.7), (1700, 1.35), (1760, 1.9), (1843, 1.9)], cam=[E(1590, (-.30, -.42, 1.40), (-1.42, 1.15, 1.28), 1130), E(1648, (-.62, -.18, 1.40), (-1.52, 1.15, 1.31), 1260), E(1702, (-.78, -.10, 1.40), (-1.54, 1.15, 1.31), 1320), E(1752, (-.36, -.44, 1.40), (-1.35, 1.15, 1.27), 1190), E(1806, (-.32, -.42, 1.39), (-1.34, 1.15, 1.28), 1230), E(1843, (-.16, -.54, 1.38), (-1.24, 1.15, 1.23), 1160)]),
    S1=dict(ab=4.5, fo=[(1825, 2.1), (1963, 2.0)], cam=[E(1825, (.55, -.80, 1.44), (-1.00, 1.18, 1.17), 1020), E(1900, (.26, -.72, 1.42), (-1.08, 1.18, 1.18), 1080), E(1973, (-.02, -.62, 1.40), (-1.10, 1.18, 1.19), 1130)]))
for _c in CLIPES: CLIPES[_c]['q'] = _q(_c)
CLIPES['S1']['q'] = (1825, NQ - 1)
ZOOM = dict(A1=1.12, B1=1.12, C1=1.12, E1=1.1, G1=1.12, H1=1.12, J1=1.05, K1=1.1, N1=1.25, S1=1.12, I1=1.5)
for _c, _z in ZOOM.items(): CLIPES[_c]['cam'] = [(k[0], k[1], k[2], k[3] * _z, *k[4:]) for k in CLIPES[_c]['cam']]
_J = dict(B1=((1, 0), 'coluna'), C1=((-1, 0), 'cortina'), E1=((1, 0), 'poste'), F1=((0, -1), 'viga', .012), G1=((1, 0), 'cortina', .012), H1=((-1, 0), 'coluna'), I1=((0, 1), 'viga'), J1=((-1, 0), 'poste'), K1=((1, 0), 'cortina', .010), L1=((-1, 0), 'coluna'), M1=((1, 0), 'cortina', .014), N1=((-1, 0), 'poste'), O1=((1, 0), 'coluna'), P1=((-1, 0), 'cortina'), S1=((1, 0), 'poste'))
EMENDAS = [(_O[_O.index(k) - 1], k, CORTES[k], *v) for k, v in _J.items()]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
