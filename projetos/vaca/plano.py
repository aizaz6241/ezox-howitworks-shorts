# plano.py : the hiker whose compass points at a cow (invented story; cow magnets, hardware disease and the compass check are real)
import json, os, math
import numpy as np
from mov import lisa, quica, chave as E
from vaca_medidas import *
H = os.path.dirname(os.path.abspath(__file__))
NQ = 2034
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
SOL = (.55, .55, -.63); SOLP = (-.40, -.62, -.52)
TONS = dict(csombra='#4A5A66', esc='#6E6A9A', luz='#FFF0D0', ar=None, florada=.22, vinheta=.16)
NEV = dict(TONS); TARDE = dict(TONS, csombra='#4A3A5E', esc='#7A5A9A', luz='#FFD9A0', florada=.26); NOITE = dict(TONS, csombra='#2E2A5A', esc='#5C5AA0', luz='#FFDCA8', florada=.28); DENTRO = dict(TONS, csombra='#5A3A3E', esc='#80609A', luz='#FFE2B0', florada=.24); CARNE = dict(TONS, sombra='nao', csombra='#6A1A34', esc='#8A3A6A', luz='#FFE8DC'); CONTRA = dict(TARDE, amb=(.40, .30, .38))
CORTES = dict(A1=0, B1=126, C1=250, D1=346, E1=438, G1=567, H1=684, K1=841, L1=977, L2=1080, M1=1176, N1=1245, P1=1380, Q1=1525, R1=1633, S1=1760, U1=1868, fim=NQ)
_O = list(CORTES)
def _q(a): return (max(0, CORTES[a] - 9), min(NQ - 1, CORTES[_O[_O.index(a) + 1]] + 9))
CH, FA, CE, BU, ES = 'foggy moor', 'farm yard', 'barn', 'cow stomach', 'road at sunset'
LUGARES = dict(A1=CH, B1=CH, C1=CH, D1=CH, E1=CH, G1=CH, H1=CH, K1=CH, L1=ES, L2=ES, M1=FA, N1=FA, P1=CE, Q1=BU, R1=BU, S1=CE, U1=FA)
# ---------------------------------------------------------------- moments
BATE_C = 314                                    # C1: he bumps into the cow
GIRA_D = 403                                    # D1: the needle turns right back
BIP = (763, 800)                                # H1: the detector screams
ENG = (1037, 1062)                              # L1: she eats the sandwich
RX = 1272                                       # N1: the window in the belly opens
CAI_P = (1467, 1512)                            # P1: nails and wire go down
IMA_CAI = 1652                                  # R1: the magnet lands
PUXA = 1699                                     # R1: the nails jump
MORDE = 1996                                    # U1: she eats the map
# ---------------------------------------------------------------- walks
VB = (0., 4.6)
def anda_B(q): t = (q - 117) / 142.; return (.10 + .10 * math.sin(q * .02), 3.9 - 2.7 * t, 0.)
def vaca_B(q): p = anda_B(q - 14); return (p[0] - .62, p[1] + 1.55, 0.)
def lente_C(q): return .60 * max(0., q - 241) / 10. * min(1., 1.) if q < BATE_C else .60 * (BATE_C - 241) / 10.
VD_ = (0., 1.45)
def anda_D(q): a = math.pi * (1 + lisa((q - 340) / 56.)); return (VD_[0] + 1.42 * math.cos(a), VD_[1] + 1.30 * math.sin(a) * 1.05, 0.)
def corre_G(q): u = q - 579; return (-.35 + .052 * max(0., u) * lisa(u / 10.) + .0016 * max(0., q - 640) ** 1.6, .75, 0.)
def vaca_G(q):
    u = max(0., q - 624); x0 = -1.75; a = x0 + .0016 * u ** 2 * .9 + .055 * u; b = corre_G(q)[0] - 1.72; k = lisa((q - 632) / 40.); return (min(a, b) if q < 672 else b * 1. if a > b else a, .95, 0.)
def meio_G(q): return ((corre_G(q)[0] * .62 + vaca_G(q)[0] * .38), 0, 0)
def onib(q): u = max(0., q - 962); return ((-3.4 + .020 * u + .0022 * u ** 2, 7.9, .04), (0, 0, 0))
def fila(q, i): x = -4.6 + .028 * (q - 1080) - i; return (x, YR, float(crista(x)) + .0)
def bate(q, q0=1520):
    t = (q - q0) % 26; return 1. + .13 * math.exp(-((t - 3) / 2.2) ** 2) + .07 * math.exp(-((t - 9) / 2.4) ** 2)
# nails and wire in the stomach: (what, x, z where it lies, turn, frame it lands, depth)
PREGOS = (('p', -.72, .04, .20, 1541, .42), ('a', .02, .10, -.30, 1549, .38), ('p', -.36, .12, 2.8, 1557, .36), ('p', -.92, .30, -.80, 1566, .42), ('a', -.50, .24, .4, 1574, .44), ('p', .28, .36, .85, 1583, .40), ('p', -.14, .30, -.15, 1592, .46))
IMAP = (-.36, .52)                              # height of the magnet over CHAO_B when it has landed
def ima_R(q):
    u = q - IMA_CAI
    if u < 0: z = CHAO_B + IMAP[1] + 2.6 * (min(1., -u / 16.)) ** 1.6 + .0; a = .9 * (-u / 16.)
    else: z = CHAO_B + IMAP[1] + .16 * abs(math.sin(u * .38)) * math.exp(-u * .13); a = -.10 + .22 * math.exp(-u * .10) * math.sin(u * .5)
    return (IMAP[0] + .012 * math.sin(q * .1), .30, z), (0, a, 0)
PRESO = ((-.32, .21, .05), (-.16, -.22, .10), (.08, .24, 3.0), (.34, .20, -.14), (.20, -.23, .2), (.30, -.20, 3.05), (-.24, .30, .35))
def prego_q(i, q):
    """nail i: falls in Q1, lies there, jumps to the magnet in R1"""
    k, x, dz, a, q0, y = PREGOS[i]; z = CHAO_B + dz; u = q - q0
    if q < q0: t = min(1., -u / 20.); p = np.array([x + .30 * t * (1 if i % 2 else -1), y, z + 3.2 * t ** 1.5]); r = a + 5. * t
    else: p = np.array([x, y, z + .10 * abs(math.sin(u * .5)) * math.exp(-u * .16)]); r = a + .3 * math.exp(-u * .15) * math.sin(u * .6)
    b = PUXA + i * 4 - 2
    if q > b - 6:
        m, (_, g, _) = ima_R(q); dx, dy, da = PRESO[i]; alvo = np.array([m[0] + dx, m[1] - .10, m[2] + dy]); t = lisa((q - b) / 7.) if q > b else 0.; s = .03 * math.sin(q * 2.4) * (q <= b); w = lisa((q - b + 2) / 7.) ; p = p * (1 - w) + alvo * w + [0, -.25 * math.sin(math.pi * w), .20 * math.sin(math.pi * w)]; r = r * (1 - w) + (da) * w + s * 4
    return tuple(p), (0, -r, 0)
# ---------------------------------------------------------------- cameras
CLIPES = dict(
    A1=dict(ab=4., fo=[(0, 3.6), (80, 3.6), (135, 3.2)], cam=[E(0, (.55, -2.75, 1.42), (.06, 1.1, 1.08), 1330), E(60, (.30, -2.60, 1.42), (.12, 1.1, 1.10), 1390), E(135, (-.05, -2.10, 1.40), (.22, 1.1, 1.16), 1450)]),
    B1=dict(ab=4., fo=[(117, 6.2), (259, 3.9)], cam=[E(117, (-.75, -2.9, 1.30), (.0, 3.0, 1.12), 1500), E(190, (-.35, -2.9, 1.36), (-.05, 2.6, 1.20), 1400), E(259, (.12, -2.9, 1.40), (-.10, 1.6, 1.22), 1300)]),
    C1=dict(ab=4., fo=[(241, 8.), (300, 3.), (355, 1.9)], segue=lambda q: (0, lente_C(q), 0), cam=[E(241, (.16, -2.7, 1.30), (.0, 3.4, -.60), 1120), E(300, (.04, -2.7, 1.27), (.0, 3.4, -.70), 1120), E(355, (-.08, -2.60, 1.25), (.0, 3.4, -.72), 1120)], treme=[(BATE_C, .030, 7)]),
    D1=dict(ab=4., fo=[(337, 4.6), (447, 4.2)], cam=[E(337, (-.95, -3.5, 1.62), (-.34, 1.3, .98), 1230), E(392, (-.10, -3.6, 1.60), (.24, 1.3, 1.00), 1230), E(447, (.75, -3.2, 1.52), (.42, 1.3, 1.06), 1320)]),
    E1=dict(ab=4., fo=[(429, 2.9), (576, 2.6)], cam=[E(429, (-.42, -2.0, 1.40), (.04, .9, 1.16), 1400), E(500, (-.12, -1.95, 1.42), (.02, .9, 1.18), 1450), E(576, (.20, -1.72, 1.42), (-.10, .9, 1.22), 1420)]),
    G1=dict(ab=4., fo=[(558, 6.), (693, 5.2)], segue=lambda q: meio_G(q), cam=[E(558, (.9, -4.9, 1.15), (.1, .9, 1.02), 1130), E(630, (.3, -4.8, 1.22), (.0, .9, 1.02), 1130), E(693, (-.3, -4.1, 1.28), (-.05, .9, 1.05), 1200)]),
    H1=dict(ab=4., fo=[(675, 4.3), (850, 3.2)], cam=[E(675, (-.50, -3.2, 1.42), (.02, 1.2, 1.02), 1200), E(760, (-.10, -3.0, 1.38), (.14, 1.2, 1.00), 1270), E(803, (.12, -2.75, 1.36), (.30, 1.1, 1.06), 1330), E(850, (.55, -2.1, 1.36), (.78, 1.0, 1.20), 1330)]),
    K1=dict(ab=6., fo=[(832, 7.), (986, 5.)], cam=[E(832, (.55, -2.9, 2.25), (.10, 4.2, .62), 1350), E(910, (.30, -2.7, 2.25), (.22, 4.2, .58), 1420), E(986, (.05, -2.3, 2.20), (.30, 4.2, .55), 1480)]),
    L1=dict(ab=5., tons=TARDE, fo=[(968, 7.), (1020, 4.), (1089, 3.2)], cam=[E(968, (.55, -2.7, 1.50), (.35, 1.6, 1.22), 1230), E(1025, (.25, -2.55, 1.48), (.16, 1.4, 1.20), 1330), E(1089, (-.05, -2.1, 1.44), (.10, 1.2, 1.20), 1400)]),
    L2=dict(ab=3., tons=CONTRA, fo=[(1071, 16.), (1185, 16.)], cam=[E(1071, (-1.3, -2.0, 2.1), (-.9, YR, 2.55), 2900), E(1130, (-.2, -2.0, 2.0), (-.3, YR, 2.55), 2700), E(1185, (.9, -2.0, 1.9), (.3, YR, 2.55), 2500)]),
    M1=dict(ab=4., tons=TARDE, fo=[(1167, 4.4), (1254, 3.6)], cam=[E(1167, (-.55, -3.1, 1.30), (.05, 1.3, 1.10), 1230), E(1210, (-.25, -2.9, 1.32), (.05, 1.3, 1.10), 1290), E(1254, (.08, -2.5, 1.34), (.05, 1.3, 1.12), 1390)]),
    N1=dict(ab=4., tons=TARDE, fo=[(1236, 4.1), (1389, 3.5)], cam=[E(1236, (.55, -2.9, 1.36), (.14, 1.2, 1.04), 1260), E(1300, (.25, -2.75, 1.32), (.20, 1.2, 1.04), 1330), E(1389, (-.10, -2.45, 1.30), (.26, 1.2, 1.05), 1360)]),
    P1=dict(ab=4., tons=DENTRO, fo=[(1371, 2.9), (1534, 2.5)], cam=[E(1371, (-.42, -1.95, 1.12), (.0, .95, .80), 1180), E(1440, (-.12, -1.85, 1.02), (.0, .95, .84), 1200), E(1534, (.26, -1.62, .96), (.0, .95, .84), 1240)]),
    Q1=dict(ab=4., tons=CARNE, chao=None, fo=[(1516, 4.4), (1642, 3.9)], cam=[E(1516, (-.75, -3.6, 1.55), (-.22, .3, 1.12), 1420), E(1575, (-.35, -3.6, 1.60), (-.10, .3, 1.24), 1390), E(1642, (.35, -3.7, 1.80), (.04, .3, 1.42), 1330)]),
    R1=dict(ab=4., tons=CARNE, chao=None, fo=[(1624, 3.4), (1769, 3.6)], cam=[E(1624, (.10, -3.5, 1.55), (-.06, .3, 1.36), 1350), E(1695, (-.35, -3.3, 1.50), (-.08, .3, 1.28), 1360), E(1769, (-.05, -3.6, 1.70), (.05, .3, 1.42), 1330)], treme=[(IMA_CAI, .014, 6)]),
    S1=dict(ab=4., tons=DENTRO, fo=[(1751, 4.2), (1877, 3.2)], cam=[E(1751, (-.75, -2.9, 1.42), (-.30, 1.4, 1.06), 1180), E(1820, (-.25, -2.7, 1.42), (.0, 1.4, 1.08), 1230), E(1877, (.15, -2.35, 1.42), (.10, 1.2, 1.14), 1280)]),
    U1=dict(ab=4., tons=NOITE, fo=[(1859, 3.7), (NQ, 2.8)], cam=[E(1859, (.55, -2.7, 1.42), (-.20, 1.0, 1.10), 1330), E(1930, (.25, -2.5, 1.42), (-.10, 1.0, 1.12), 1390), E(1990, (.10, -2.3, 1.42), (.14, 1.0, 1.12), 1370), E(NQ, (.02, -2.1, 1.42), (.24, 1.0, 1.14), 1400)]))
for _c in CLIPES: CLIPES[_c]['q'] = _q(_c); CLIPES[_c].setdefault('tons', NEV)
CLIPES['U1']['q'] = (1859, NQ - 1)
ZOOM = dict(A1=1.26, B1=1.58, D1=1.12, E1=1.20, G1=1.26, H1=1.04, M1=1.12, N1=1.02, P1=1.32, S1=1.0, U1=.93)
for _c, _z in ZOOM.items(): CLIPES[_c]['cam'] = [(k[0], k[1], k[2], k[3] * _z, *k[4:]) for k in CLIPES[_c]['cam']]
_J = dict(B1=((-1, 0), 'tronco'), C1=((1, 0), 'trigo'), D1=((-1, 0), 'sacos'), E1=((1, 0), 'tronco2'), G1=((1, 0), 'poste'), H1=((1, 0), 'tronco'), K1=((-1, 0), 'trigo'), L1=((1, 0), 'tronco2'), L2=((1, 0), 'poste', .012), M1=((1, 0), 'caixotes', .012), N1=((-1, 0), 'sacos'), P1=((1, 0), 'cortina'), Q1=((0, -1), 'viga', .014), R1=((-1, 0), 'cortina', .014), S1=((1, 0), 'barris', .014), U1=((-1, 0), 'caixotes'))
EMENDAS = [(_O[_O.index(k) - 1], k, CORTES[k], *v) for k, v in _J.items()]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
