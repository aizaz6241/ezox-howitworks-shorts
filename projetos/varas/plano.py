# plano.py : the man who steals his boss's fishing rods to save a hot space station (invented story; the sunshade of 1973 is real)
import json, os, math
import numpy as np
from mov import lisa, quica, chave as E
from varas_medidas import *
H = os.path.dirname(os.path.abspath(__file__))
NQ = 2030
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
SOL = (.42, .60, -.66); SOLE = (.30, .50, -.80); SOLL = (.50, .55, -.60)
TONS = dict(csombra='#4A4060', esc='#6E6A9A', luz='#FFEFCC', ar=None, florada=.22, vinheta=.16)
SALA = dict(TONS, csombra='#3E3A58', esc='#5E5A90', luz='#FFE9C8'); NOITE = dict(TONS, csombra='#3A2C4E', esc='#56508C', luz='#FFDCA0', florada=.26); ESPACO = dict(TONS, csombra='#1E2450', esc='#4A58B0', luz='#FFF2D0', florada=.24); FORNO = dict(TONS, csombra='#6A2A2E', esc='#9A3E4A', luz='#FFC08A', amb=(1.03, .92, .84)); FRIO = dict(TONS, csombra='#3A4A7A', esc='#5A74B8', luz='#E4F0FF', amb=(.92, .97, 1.05)); DIA = dict(TONS, ar=('#CFE2F2', 60, 700, .44))
CORTES = dict(A1=0, B1=133, C1=254, D1=367, E1=480, F1=601, G1=652, H1=750, H2=822, I1=887, J1=977, K1=1036, K2=1106, L1=1154, M1=1254, N1=1286, O1=1423, P1=1530, Q1=1699, R1=1790, R2=1841, S1=1911, fim=NQ)
_O = list(CORTES)
def _q(a): return (max(0, CORTES[a] - 9), min(NQ - 1, CORTES[_O[_O.index(a) + 1]] + 9))
SC, ES, OF, DE, LA = 'mission control', 'outer space', 'workshop', 'inside the station', 'lake'
LUGARES = dict(A1=SC, B1=ES, C1=SC, D1=OF, E1=OF, F1=OF, G1=OF, H1=OF, H2=ES, I1=DE, J1=DE, K1=DE, K2=ES, L1=SC, M1=SC, N1=ES, O1=DE, P1=ES, Q1=SC, R1=SC, R2=ES, S1=LA)
# ---------------------------------------------------------------- shared motion
VOA_B = 148                                                     # B1: the shield tears off
def escudo_B(q):
    """pose of the sun shield: lies on the station, shakes, flies away"""
    t = max(0., q - VOA_B) / 30.; s = .03 * math.sin(q * 2.1) * lisa((q - 136) / 10.) * (t == 0); return (1.0 * t - .9 * t * t, -3.4 * t ** 1.5, s + 5.2 * t ** 1.4), (-2.6 * t, 1.1 * t + s * .6, .8 * t)
def quente_B(q): return .05 + 1.15 * lisa((q - 168) / 60.) * (1 + .08 * math.sin(q * .35))
TOCA_D = (432, 447)                                              # D1: the fist bumps against the little hatch
def braco_D(q): return -.62 + .60 * (quica(q - 421, .25, .5, .22) if q >= 421 else 0.) - .34 * lisa((q - 436) / 6.) + .34 * lisa((q - 443) / 4.) - .50 * lisa((q - 456) / 14.)
def pano_E(q): return .30 + .70 * lisa((q - 485) / 105.)
def roda_E(q): return -.55 * (q - 470)
EMP = [1070, 1092, 1114, 1128, 1141]                             # K1, K2: pushes, one piece at a time
def passos(q, L_): return sum(lisa((q - a) / 7.) for a in L_) / len(L_)
def caixa_K(q): return .62 * passos(q, EMP[:2]) + .02 * math.sin(q * .2)
def mastro_K(q): return -.05 + .75 * lisa((q - 1092) / 10.) + 3.0 * passos(q, EMP[2:])
ABRE_N = 1311                                                    # N1: the rods swing open
def abre_N(q): return 0. if q < ABRE_N else quica(q - ABRE_N, 1., .30, .105)
def mastro_N(q): return MASTRO - .10 * math.exp(-max(0, q - ABRE_N) * .1) * abs(math.sin((q - ABRE_N) * .5)) * (q > ABRE_N)
ABRE_P = 1651
def abre_P(q): return 0. if q < ABRE_P else quica(q - ABRE_P, 1., .32, .15)
def quente_P(q): return 1.15 * (1 - .93 * lisa((q - 1656) / 34.))
def termo_L(q): return .46 + .40 * lisa((q - 1160) / 95.) + .008 * math.sin(q * .9)
def termo_O(q): return .88 - .62 * lisa((q - 1428) / 60.)
def quente_O(q): return 1 - lisa((q - 1430) / 50.)
def cap_H(q): return ((q - 813) * .035 - 1.2, .10 * math.sin(q * .07), .02 * (q - 813) + .08 * math.sin(q * .09)), (.05 * math.sin(q * .05), -.20, .05 * math.sin(q * .06))
# ---------------------------------------------------------------- cameras
CLIPES = dict(
    A1=dict(ab=4., tons=SALA, fo=[(0, 4.0), (142, 3.6)], cam=[E(0, (-.10, -4.3, 1.62), (-.02, .4, 1.28), 1120), E(70, (.05, -4.0, 1.58), (.02, .4, 1.27), 1170), E(142, (.35, -3.6, 1.55), (.06, .4, 1.27), 1220)]),
    B1=dict(ab=3., tons=ESPACO, sol=SOLE, chao=None, fo=[(124, 13.), (263, 11.)], cam=[E(124, (-5.5, -14.0, 5.2), (1.2, 0, .3), 1080, 'pico', 14), E(190, (-4.2, -13.6, 5.6), (.2, 0, .5), 1100, 'pico', 17), E(263, (-3.0, -12.8, 5.8), (-.9, 0, .5), 1130, 'pico', 20)]),
    C1=dict(ab=4., tons=SALA, fo=[(245, 4.6), (376, 4.0)], cam=[E(245, (.55, -4.6, 1.75), (.10, .8, 1.30), 1100), E(310, (.15, -4.3, 1.66), (.04, .8, 1.28), 1130), E(376, (-.35, -3.8, 1.60), (-.02, .8, 1.28), 1200)]),
    D1=dict(ab=4., tons=NOITE, fo=[(358, 4.4), (430, 4.0), (489, 3.3)], cam=[E(358, (-.55, -3.9, 1.75), (.02, 1.2, 1.35), 1080), E(425, (.25, -3.5, 1.62), (.50, 1.2, 1.32), 1100), E(489, (1.15, -2.6, 1.55), (1.22, 1.2, 1.32), 1230)]),
    E1=dict(ab=4., tons=NOITE, fo=[(471, 3.6), (610, 3.9)], cam=[E(471, (1.15, -2.6, 1.75), (.25, 1.5, 1.05), 1120), E(540, (.55, -2.9, 1.78), (.08, 1.3, .98), 1130), E(610, (-.15, -3.3, 1.85), (-.05, 1.1, .95), 1150)]),
    F1=dict(ab=4., tons=NOITE, fo=[(592, 3.0), (661, 2.8)], cam=[E(592, (-.55, -2.9, 1.50), (-.12, .2, 1.22), 1180), E(625, (-.35, -2.75, 1.48), (-.10, .2, 1.22), 1240), E(661, (-.10, -2.6, 1.46), (-.06, .2, 1.24), 1280)]),
    G1=dict(ab=4., tons=NOITE, fo=[(643, 3.9), (759, 3.7)], cam=[E(643, (-.75, -3.6, 1.50), (-.05, .9, 1.02), 1130), E(700, (-.20, -3.5, 1.45), (.0, .9, 1.02), 1150), E(759, (.35, -3.3, 1.42), (.05, .9, 1.04), 1190)]),
    H1=dict(ab=4., tons=NOITE, fo=[(741, 3.3), (831, 3.0)], cam=[E(741, (.75, -2.5, 1.95), (.0, 1.2, 1.12), 1130), E(785, (.30, -2.4, 1.90), (.0, 1.2, 1.12), 1160), E(831, (-.25, -2.2, 1.85), (-.05, 1.2, 1.14), 1230)]),
    H2=dict(ab=3.4, tons=ESPACO, sol=SOLE, chao=None, fo=[(813, 8.5), (896, 8.)], cam=[E(813, (-3.3, -9.0, 2.2), (-.4, 0, .30), 1110, 'pico', 10), E(855, (-2.1, -8.9, 2.5), (.1, 0, .75), 1120, 'pico', 12), E(896, (-.9, -8.9, 2.6), (.45, 0, 1.15), 1120, 'pico', 13)]),
    I1=dict(ab=4., tons=FORNO, fo=[(878, 3.9), (986, 3.6)], cam=[E(878, (-.75, -3.0, 1.40), (-.05, 1.4, 1.50), 1060), E(930, (-.35, -2.9, 1.48), (-.06, 1.4, 1.52), 1090), E(986, (.15, -2.6, 1.52), (-.08, 1.4, 1.55), 1140)]),
    J1=dict(ab=4., tons=FORNO, fo=[(968, 2.3), (1045, 2.2)], cam=[E(968, (-.35, -1.9, 1.50), (.02, .4, 1.55), 1180), E(1005, (-.12, -1.85, 1.52), (.02, .4, 1.56), 1230), E(1045, (.15, -1.75, 1.52), (.02, .4, 1.57), 1270)]),
    K1=dict(ab=4., tons=FORNO, fo=[(1027, 4.0), (1115, 3.9)], cam=[E(1027, (-.55, -2.9, 1.25), (-.02, 1.4, 1.86), 1030), E(1070, (-.15, -2.75, 1.22), (0, 1.4, 1.90), 1040), E(1115, (.30, -2.5, 1.20), (.02, 1.4, 1.98), 1060)], treme=[(a, .006, 5) for a in EMP[:2]]),
    K2=dict(ab=3.4, tons=ESPACO, sol=SOLE, chao=None, fo=[(1097, 7.), (1163, 9.)], cam=[E(1097, (-2.0, -6.0, 3.4), (.0, 0, 2.9), 1080, 'pico', -5), E(1130, (-1.5, -6.8, 3.7), (.0, 0, 3.5), 1060, 'pico', -7), E(1163, (-.9, -7.8, 4.0), (.0, 0, 3.9), 1040, 'pico', -8)], treme=[(EMP[2], .005, 3)]),
    L1=dict(ab=4., tons=SALA, fo=[(1145, 3.9), (1263, 3.5)], cam=[E(1145, (-.55, -3.0, 1.66), (.02, 1.5, 1.42), 1110), E(1205, (-.15, -2.9, 1.60), (.06, 1.5, 1.42), 1150), E(1263, (.25, -2.6, 1.56), (.08, 1.5, 1.44), 1220)]),
    M1=dict(ab=4., tons=SALA, fo=[(1245, 2.9), (1295, 2.8)], cam=[E(1245, (.20, -2.3, 1.55), (.0, .8, 1.42), 1330), E(1270, (.10, -2.2, 1.52), (.0, .8, 1.42), 1400), E(1295, (.0, -2.2, 1.50), (.0, .8, 1.42), 1420)], treme=[(1262, .010, 3)]),
    N1=dict(ab=3., tons=ESPACO, sol=SOLE, chao=None, fo=[(1277, 9.), (1330, 11.), (1432, 15.)], cam=[E(1277, (-1.2, -8.6, 3.2), (.0, 0, 3.6), 1040, 'pico', -6), E(1318, (-1.6, -9.6, 3.1), (.0, 0, 3.7), 1020, 'pico', -5), E(1360, (-3.0, -11.8, 1.9), (.1, 0, 3.4), 1040, 'pico', 2), E(1432, (-5.0, -12.2, 1.1), (.2, 0, 3.0), 1060, 'pico', 7)], treme=[(ABRE_N + 7, .012, 7)]),
    O1=dict(ab=4., tons=lambda: 0, fo=[(1414, 5.2), (1539, 4.0)], cam=[E(1414, (.10, -.9, 1.62), (-.25, 4., 1.72), 1150), E(1475, (.12, -.3, 1.64), (-.02, 4., 1.74), 1180), E(1539, (.25, .45, 1.68), (.25, 4., 1.80), 1230)]),
    P1=dict(ab=3., tons=ESPACO, sol=SOLE, chao=None, fo=[(1521, 15.), (1708, 13.5)], cam=[E(1521, (-3.0, -15.4, 3.6), (.3, 0, 3.2), 1120, 'pico', 4), E(1610, (-1.0, -15.0, 3.9), (.2, 0, 3.3), 1150, 'pico', 2), E(1708, (1.4, -13.8, 4.1), (.1, 0, 3.2), 1190, 'pico', -2)]),
    Q1=dict(ab=4., tons=SALA, fo=[(1690, 3.6), (1799, 3.0)], cam=[E(1690, (-.60, -3.3, 1.60), (.0, .5, 1.28), 1180), E(1745, (-.20, -3.1, 1.56), (.02, .5, 1.28), 1230), E(1799, (.20, -2.6, 1.52), (.05, .5, 1.30), 1280)]),
    R1=dict(ab=4., tons=SALA, fo=[(1781, 2.6), (1850, 2.0)], cam=[E(1781, (.25, -2.5, 1.55), (.05, .2, 1.42), 1230), E(1815, (.12, -2.25, 1.52), (.05, .2, 1.43), 1290), E(1850, (.05, -1.8, 1.50), (.05, .2, 1.45), 1380)]),
    R2=dict(ab=4., tons=ESPACO, sol=SOLE, chao=None, fo=[(1832, 4.2), (1920, 3.9)], cam=[E(1832, (-1.6, -4.1, 3.55), (.0, 0, 4.95), 1010, 'pico', -6), E(1875, (-.5, -4.1, 3.50), (.0, 0, 4.95), 1040, 'pico', -3), E(1920, (.8, -3.9, 3.50), (.0, 0, 4.95), 1060, 'pico', 2)]),
    S1=dict(ab=4., tons=DIA, sol=SOLL, fo=[(1902, 4.3), (NQ, 4.0)], cam=[E(1902, (-.75, -2.1, 1.60), (.06, 2.4, 1.24), 1080), E(1965, (-.25, -2.1, 1.60), (.12, 2.4, 1.26), 1100), E(NQ, (.20, -1.8, 1.60), (.14, 2.4, 1.28), 1130)]))
CLIPES['O1']['tons'] = dict(FRIO, amb=(.97, .95, .95))
for _c in CLIPES: CLIPES[_c]['q'] = _q(_c)
CLIPES['S1']['q'] = (1902, NQ - 1)
_J = dict(B1=((1, 0), 'caixotes', .012), C1=((1, 0), 'cortina', .018), D1=((-1, 0), 'barris', .018), E1=((1, 0), 'sacos', .018), F1=((-1, 0), 'cortina', .018), G1=((1, 0), 'caixotes', .018), H1=((1, 0), 'coluna', .018), H2=((0, -1), 'viga', .012), I1=((1, 0), 'trelica', .016), J1=((1, 0), 'sacos', .018), K1=((-1, 0), 'caixotes', .016), K2=((0, -1), 'viga', .012), L1=((1, 0), 'cortina', .018), M1=((1, 0), 'coluna', .018), N1=((-1, 0), 'trelica', .012), O1=((-1, 0), 'barris', .016), P1=((1, 0), 'caixotes', .012), Q1=((1, 0), 'cortina', .018), R1=((1, 0), 'coluna', .018), R2=((1, 0), 'trelica', .014), S1=((-1, 0), 'trigo', .020))
EMENDAS = [(_O[_O.index(k) - 1], k, CORTES[k], *v) for k, v in _J.items()]
ZOOM = dict(A1=1.30, B1=1.24, C1=1.26, D1=1.24, E1=1.34, F1=1.22, G1=1.24, H1=1.24, H2=1.28, I1=1.32, K1=1.34, L1=1.18, N1=1.1, O1=1.18, P1=1.15, Q1=1.30, R2=1.18, S1=1.12)
for _c, _z in ZOOM.items(): CLIPES[_c]['cam'] = [(k[0], k[1], k[2], k[3] * _z, *k[4:]) for k in CLIPES[_c]['cam']]
if os.environ.get('TELAS'):                                   # pictures for the big screen of mission control
    CLIPES['T1'] = dict(CLIPES['B1'], q=(235, 245), cam=[E(226, (-4., -14.0, 5.6), (1.2, 0, .6), 1000), E(254, (-3.9, -14.0, 5.6), (1.2, 0, .6), 1000)]); CLIPES['T2'] = dict(CLIPES['N1'], q=(1410, 1420), cam=[E(1401, (-5., -22.0, 6.), (1.3, 0, 1.9), 1000), E(1429, (-4.9, -22., 6.), (1.3, 0, 1.9), 1000)])
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
