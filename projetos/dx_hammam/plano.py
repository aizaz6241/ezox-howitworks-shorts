# plano.py : the jailer who bathes his prisoners in hot water (invented story, real science: only who is used to the cold keeps his breath in cold water)
import json, os, math
import numpy as np
from mov import lisa, quica, chave as E
from dx_hammam_medidas import *
H = os.path.dirname(os.path.abspath(__file__))
NQ = 1876
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
SOL = (.52, .48, -.66)                      # bath hall
SOLN = (.34, .58, -.58)                     # night, lens looks to +y
SOLF = (-.62, -.30, -.52)                   # night, lens looks to -x
TONS = dict(csombra='#4A4A6E', esc='#6E7AA8', luz='#FFF0D0', ar=None, florada=.24, vinheta=.16)
DIA = dict(TONS); NOI = dict(TONS, csombra='#1E245A', esc='#4A58A8', luz='#CFE0FF', florada=.28, vinheta=.20); QUA = dict(TONS, csombra='#4A3048', esc='#7A5480', luz='#FFDCA8', florada=.26, vinheta=.20); CEL = dict(TONS, csombra='#4A3448', esc='#6E5478', luz='#FFE6C0')
CORTES = dict(A1=0, B1=138, D1=265, E1=365, F1=451, G1=536, I1=719, K1=855, M1=985, N1=1089, O1=1178, P1=1266, R1=1387, S1=1528, T1=1620, U1=1721, fim=NQ)
_O = list(CORTES)
def _q(a): return (max(0, CORTES[a] - 9), min(NQ - 1, CORTES[_O[_O.index(a) + 1]] + 9))
HA, CE, PR, KA = 'bath hall', 'cell', 'shore of the island', "jailer's room"
LUGARES = dict(A1=HA, B1=HA, D1=CE, E1=HA, F1=HA, G1=PR, I1=PR, K1=KA, M1=KA, N1=KA, O1=KA, P1=KA, R1=PR, S1=KA, T1=HA, U1=HA)
# ---------------------------------------------------------------- moments
PORTA_D = 300                               # the cell door slams
TOALHA_G = 604                              # towel on the rock
PEIXE_G = 684                               # the fish jumps
PULO_I, SPL_I = 818, 848                    # jump, splash
ABRE_K = 944                                # the sahab bursts in
BATE = (1179, 1184, 1222, 1229, 1254, 1260) # knocks on the door
ABRE_P = 1270
SPL_R = 1480                                # he hits the cold water
ABRE_S = 1548                               # lid of the trunk
def sirene(q): return max(0., math.sin(q * .21)) ** 1.5 * (1. if 861 <= q < 1262 else 0.) if q < 1262 else 0.
def porta_K(q): return 1.75 * quica(q - ABRE_K, .25, .40, .16) if q >= ABRE_K else 0.
def porta_O(q):
    """shakes under the knocks"""
    a = 0.
    for b in BATE:
        if q >= b: a += .045 * math.exp(-(q - b) / 2.6) * abs(math.cos((q - b) * 1.3))
    return a
def porta_P(q): return 1.72 * quica(q - ABRE_P, .18, .30, .17) if q >= ABRE_P else 0.
def abre_D(q): return 1. - lisa((q - PORTA_D + 9) / 9.) ** 2
def chor_I(q):
    """feet of the thief: on the sill, then a long jump into the sea"""
    x, y, z = JANE; z0 = z - .67
    if q < PULO_I: u = lisa((q - 742) / 24.); return (x, y - .30 + .76 * u, z0 - .42 * (1 - u) + .16 * math.sin(math.pi * u))
    t = (q - PULO_I) / (SPL_I - PULO_I + 0.); return (x + .25 * t, y + .46 + 4.28 * t, z0 + 2.6 * t - (z0 + 2.6 - ZMAR + .9) * t * t)
def chor_R(q):
    """falls out of the sky into the cold sea, shoots up, rows back"""
    if q < SPL_R: t = (SPL_R - q) / 30.; return (.0, .95, -1.0 + 1.35 * t)
    u = q - SPL_R; z = -1.9 + 1.02 * lisa((u - 5) / 7.) + .22 * math.exp(-max(0, u - 12) / 8.) * math.sin(max(0, u - 9) * .35); return (.0, .95, z + .05 * math.sin(q * .2))
# ---------------------------------------------------------------- cameras
CLIPES = dict(
    A1=dict(ab=4., fo=[(0, 4.3), (147, 3.7)], cam=[E(0, (.20, -4.05, 1.72), (-.20, .4, .96), 1290), E(70, (.0, -3.85, 1.68), (-.20, .4, .98), 1320), E(147, (-.35, -3.45, 1.62), (-.22, .4, 1.02), 1370)]),
    B1=dict(ab=4., fo=[(129, 3.2), (274, 2.7)], cam=[E(129, (-.75, -3.95, 1.62), (.42, -.4, 1.18), 1330), E(200, (-.35, -3.75, 1.60), (.52, -.5, 1.20), 1420), E(274, (.05, -3.45, 1.58), (.62, -.5, 1.24), 1560)]),
    D1=dict(ab=4., tons=CEL, fo=[(256, 3.9), (374, 3.4)], cam=[E(256, (-.55, -3.9, 1.55), (.30, .3, 1.10), 1260), E(315, (-.10, -3.7, 1.52), (.24, .3, 1.12), 1320), E(374, (.50, -3.3, 1.48), (.40, .3, 1.14), 1350)], treme=[(PORTA_D, .012, 6)]),
    E1=dict(ab=4., fo=[(356, 3.3), (460, 2.9)], cam=[E(356, (-1.75, -2.7, 1.52), (-.36, .35, 1.02), 1290), E(410, (-1.45, -2.65, 1.50), (-.34, .35, 1.04), 1340), E(460, (-1.10, -2.45, 1.46), (-.34, .35, 1.06), 1400)]),
    F1=dict(ab=4., fo=[(442, 2.9), (545, 2.3)], cam=[E(442, (-1.7, -.25, 1.55), (-.80, 3., 1.28), 1200), E(480, (-1.05, -.25, 1.53), (-.05, 3., 1.24), 1210), E(545, (-.15, -.15, 1.48), (.46, 3., 1.20), 1270)]),
    G1=dict(ab=3.6, sol=SOLN, tons=NOI, fo=[(527, 5.0), (640, 4.6), (728, 4.8)], cam=[E(527, (.95, -3.7, 1.72), (-.25, 1.6, 1.12), 1200), E(610, (.55, -3.35, 1.62), (-.10, 1.6, 1.08), 1290), E(660, (.15, -3.5, 1.60), (.22, 1.6, 1.10), 1250), E(728, (-.30, -3.4, 1.62), (.30, 1.6, 1.14), 1280)]),
    I1=dict(ab=3., sol=SOLF, tons=NOI, fo=[(710, 9.5), (864, 9.0)], cam=[E(710, (7.2, 5.6, 4.3), (-.2, 1.1, 4.5), 1800), E(775, (7.6, 6.2, 3.6), (-.2, 1.9, 3.9), 1640), E(820, (8.2, 7.0, 2.5), (-.1, 3.1, 2.9), 1500), E(864, (8.4, 7.6, 1.7), (.0, 4.1, 1.7), 1560)]),
    K1=dict(ab=4., sol=SOLN, tons=QUA, fo=[(846, 4.6), (994, 4.2)], cam=[E(846, (-1.35, -2.3, 1.70), (-1.35, 1.6, .98), 1330), E(915, (-1.00, -2.8, 1.66), (-.95, 1.7, 1.00), 1290), E(950, (-.60, -3.3, 1.62), (-.34, 1.8, 1.04), 1180), E(994, (-.35, -3.2, 1.58), (-.30, 1.8, 1.06), 1230)], treme=[(ABRE_K, .018, 7)]),
    M1=dict(ab=4., sol=SOLN, tons=QUA, fo=[(976, 3.9), (1098, 3.4)], cam=[E(976, (.55, -2.6, 1.55), (-.55, 1.6, 1.10), 1230), E(1035, (.20, -2.4, 1.52), (-.50, 1.6, 1.14), 1300), E(1098, (-.15, -2.05, 1.50), (-.42, 1.6, 1.20), 1380)]),
    N1=dict(ab=4., sol=SOLN, tons=QUA, fo=[(1080, 3.0), (1187, 2.7)], cam=[E(1080, (-.55, -2.35, 1.54), (-.40, 1.6, 1.32), 1310), E(1130, (-.30, -2.25, 1.52), (-.36, 1.6, 1.28), 1330), E(1187, (.05, -2.15, 1.50), (-.30, 1.6, 1.24), 1370)]),
    O1=dict(ab=4., sol=SOLN, tons=QUA, fo=[(1169, 4.8), (1275, 4.2)], cam=[E(1169, (-1.05, -2.5, 1.55), (.78, 2.2, 1.14), 1300), E(1220, (-.60, -2.3, 1.50), (.88, 2.2, 1.14), 1360), E(1275, (-.10, -1.9, 1.46), (1.0, 2.3, 1.14), 1440)], treme=[(b, .007, 4) for b in BATE]),
    P1=dict(ab=4., sol=SOLN, tons=QUA, fo=[(1257, 4.7), (1396, 3.9)], cam=[E(1257, (.35, -2.0, 1.48), (1.06, 2.6, 1.12), 1330), E(1330, (.60, -1.65, 1.46), (.98, 2.6, 1.14), 1380), E(1396, (.90, -1.25, 1.44), (.98, 2.6, 1.18), 1420)]),
    R1=dict(ab=3.4, sol=SOLN, tons=NOI, chao=None, fo=[(1378, 4.6), (1480, 4.2), (1537, 3.8)], cam=[E(1378, (.85, -3.6, 1.35), (.0, .95, 2.9), 1120), E(1440, (.55, -3.4, 1.05), (.0, .95, 1.55), 1130), E(1484, (.25, -3.2, .85), (.0, .95, .70), 1180), E(1537, (-.20, -2.75, .80), (.0, .95, .62), 1290)], treme=[(SPL_R, .016, 8)]),
    S1=dict(ab=4., sol=SOLN, tons=QUA, fo=[(1519, 3.6), (1629, 3.1)], cam=[E(1519, (-.75, -2.55, 1.62), (.36, .9, .92), 1250), E(1572, (-.30, -2.45, 1.64), (.38, .9, .92), 1290), E(1629, (.15, -2.25, 1.66), (.40, .9, .92), 1340)]),
    T1=dict(ab=4., fo=[(1611, 4.5), (1730, 4.0)], cam=[E(1611, (-.95, -4.0, 1.66), (-.10, .5, 1.00), 1250), E(1670, (-.45, -3.9, 1.62), (.02, .5, 1.02), 1290), E(1730, (.10, -3.5, 1.58), (.16, .5, 1.04), 1360)]),
    U1=dict(ab=4., fo=[(1712, 4.9), (1800, 3.2), (NQ, 2.4)], cam=[E(1712, (.10, -2.9, 1.64), (-.85, 1.7, 1.06), 1240), E(1775, (-.95, -1.7, 1.60), (-1.66, 1.8, 1.00), 1290), E(NQ, (-1.66, -.62, 1.50), (-1.72, 1.8, 1.00), 1330)]))
for _c in CLIPES: CLIPES[_c]['q'] = _q(_c); CLIPES[_c].setdefault('tons', DIA); CLIPES[_c].setdefault('sol', SOL)
CLIPES['U1']['q'] = (1712, NQ - 1)
_J = dict(B1=((1, 0), 'cortina', .018), D1=((-1, 0), 'coluna', .018), E1=((1, 0), 'cortina', .018), F1=((1, 0), 'barris', .016), G1=((-1, 0), 'poste', .020), I1=((-1, 0), 'tronco2', .010), K1=((1, 0), 'coluna', .016), M1=((-1, 0), 'cortina', .016), N1=((1, 0), 'caixotes', .014), O1=((1, 0), 'cortina', .014), P1=((1, 0), 'coluna', .012), R1=((-1, 0), 'sacos', .016), S1=((1, 0), 'caixotes', .016), T1=((-1, 0), 'cortina', .018), U1=((1, 0), 'barris', .014))
EMENDAS = [(_O[_O.index(k) - 1], k, CORTES[k], *v) for k, v in _J.items()]
ZOOM = dict(A1=1.26, B1=1.1, D1=1.16, E1=1.1, G1=1.12, K1=1.0, M1=1.1, N1=1.02, O1=1.1, P1=1.1, R1=1.1, S1=1.02, T1=1.06, I1=1.2, U1=1.08)
for _c, _z in ZOOM.items(): CLIPES[_c]['cam'] = [(k[0], k[1], k[2], k[3] * _z, *k[4:]) for k in CLIPES[_c]['cam']]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
