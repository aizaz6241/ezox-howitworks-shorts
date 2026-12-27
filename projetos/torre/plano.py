# plano.py : the waiter who carries soup to the top of the Eiffel Tower (invented waiter, real secret room, real reason why the tower still stands)
import json, os, math
import numpy as np
from mov import lisa, quica, chave as E
from torre_medidas import *
H = os.path.dirname(os.path.abspath(__file__))
NQ = 1995
try: BOCA = json.load(open(H + '/som/tempo.json'))['boca'] or [0] * NQ
except Exception: BOCA = [0] * NQ
SOL = (.42, .62, -.66); SOLA = (.50, -.52, -.62)
DUSK = dict(csombra='#4A2A5E', esc='#7A5AA8', luz='#FFDDB4', ar=('#F2B48C', 300, 2300, .80), florada=.24, vinheta=.18, sombra='contato')
NOITE_ = dict(csombra='#1E2050', esc='#5A5AA8', luz='#D8E0FF', ar=('#3E4590', 250, 2200, .85), florada=.28, vinheta=.20, sombra='contato')
DIA = dict(csombra='#3E4A5E', esc='#7A6AA0', luz='#FFE9BE', ar=('#DCE6EC', 200, 2200, .80), florada=.20, vinheta=.18, sombra='contato')
CASA = dict(csombra='#4A2A48', esc='#7A5A9A', luz='#FFECCB', ar=None, florada=.22, vinheta=.18, sombra='contato')
TONS = DUSK
LUGARES = dict(A1='tower stairs', D1='tower stairs', I1='tower stairs', O2='tower stairs', B1='tower from far', K2='tower from far', C1='top gallery', E1='top gallery', G1='top gallery', J1='top gallery', K1='top gallery', P1='top gallery', L2='top gallery', M1='top gallery', G2='secret room', I2='secret room', I3='secret room', H2='foot of the tower', L1='foot of the tower', O1='elevator')
CORTES = dict(A1=0, B1=82, C1=172, D1=331, E1=467, G1=576, G2=624, H2=718, I1=863, I2=920, I3=1022, J1=1135, K1=1246, K2=1319, L1=1465, P1=1531, L2=1612, M1=1711, O1=1854, O2=1962, fim=NQ)
_O = list(CORTES)
def _q(a): return (max(0, CORTES[a] - 9), min(NQ - 1, CORTES[_O[_O.index(a) + 1]] + 9))
# ---- shared motion
def lugar_A(q): return (XS + .04, .02, degrau(0.) + .0)          # first and last picture
_ANG = np.cumsum([.082 * (1 - .93 * lisa((q - 420) / 18.)) for q in range(320, 480)])
def ang_D1(q): return .9 + float(np.interp(q, range(320, 480), _ANG))      # angle on the spiral, he stops when the thing falls past him
def ang_I1(q): return .2 + .105 * (q - 854)
def cai_D1(q): t = max((q - 402) / 30., 0); a = ang_D1(440) + .30; return (2.35 * math.cos(a), 2.35 * math.sin(a), helice(ang_D1(440))[2] + 10.5 - 5. * t - 1.9 * t * t)
def aba_C1(q): return lisa((q - 217) / 5.) - lisa((q - 327) / 4.)
def aba_E1(q): return lisa((q - 478) / 4.) - lisa((q - 533) / 3.)
def abre_I2(q): return 1.12 + .42 * lisa((q - 926) / 14.)
def el_M1(q): return lisa((q - 1841) / 10.)
def s_O1(q): return .075 * (min(q, 1941) - 1845) + (.20 * math.exp(-(q - 1941) * .16) * math.sin((q - 1941) * .8) if q > 1941 else 0)
QUEDAS = ((1154, -.75, 'bola'), (1174, .15, 'cone'), (1197, -.30, 'guarda'), (1221, .55, 'melancia'))      # J1: frame, x, thing
def cai_J1(q, q0): t = (q - q0) / 30.; return .75 - 1.6 * t - 6.5 * t * t
INI = ((XS - .26, 1.95, degrau(0.) + 2.42), (XS - .02, -.12, degrau(0.) + 1.10), 1260)
def _hel(a, Rc, dz, da, alvo=.95, ra=1.05): c = helice(a); return (Rc * math.cos(a + da), Rc * math.sin(a + da), c[2] + dz), (ra * math.cos(a), ra * math.sin(a), c[2] + alvo)
def _cam_h(f, q0, q1, Rc, dz, da, lens, alvo=.95, passo=6): return [E(q, *_hel(f(q), Rc, dz, da, alvo), lens) for q in range(q0, q1 + passo, passo)]
CLIPES = dict(
    A1=dict(ab=3., chao=None, sol=SOLA, fo=[(0, 2.6), (91, 2.5)], cam=[E(0, *INI), E(40, (XS - .16, 1.92, degrau(0.) + 2.52), (XS - .02, -.10, degrau(0.) + 1.10), 1290), E(91, (XS - .0, 1.84, degrau(0.) + 2.68), (XS - .02, -.06, degrau(0.) + 1.12), 1325)]),
    B1=dict(ab=2., chao=None, fo=[(73, 330.), (181, 90.)], cam=[E(73, (-165., -360., 40.), (-6., 0., 165.), 1420), E(125, (-100., -240., 145.), (-3., 0., 232.), 1650), E(181, (-34., -74., 263.), (-1., 0., 281.), 1500)]),
    C1=dict(ab=5., fo=[(163, 3.8), (225, 2.8), (340, 1.7)], cam=[E(163, (.75, -4.3, 1.55), (.80, -.8, 1.22), 1230), E(200, (.35, -3.7, 1.5), (.45, -.5, 1.27), 1230), E(236, (-.20, -2.55, 1.44), (.30, -.1, 1.30), 1220), E(290, (-.28, -2.30, 1.42), (.34, -.1, 1.31), 1210), E(340, (-.14, -2.1, 1.42), (.38, -.1, 1.31), 1230)]),
    D1=dict(ab=4., chao=None, mac=4, tons=NOITE_, fo=[(322, 3.), (476, 3.)], cam=_cam_h(ang_D1, 322, 476, 3.8, 1.95, .66, 1050)),
    E1=dict(ab=6., tons=NOITE_, fo=[(458, 1.9), (585, 1.7)], cam=[E(458, (.50, -2.45, 1.42), (-.22, -.1, 1.31), 1180), E(520, (.36, -2.2, 1.42), (-.20, -.1, 1.31), 1210), E(585, (.20, -2.10, 1.42), (-.24, -.1, 1.31), 1220)], treme=[(536, .022, 6)]),
    G1=dict(ab=5., tons=NOITE_, fo=[(567, 2.2), (633, 1.7)], cam=[E(567, (-1.55, -1.75, 1.25), (.40, -.55, 1.02), 1060), E(602, (-1.20, -1.50, 1.12), (.40, -.45, .98), 1130), E(633, (-.75, -1.25, 1.05), (.36, -.25, .97), 1240)]),
    G2=dict(ab=3., tons=CASA, mac=5, fo=[(615, 3.6), (727, 3.8)], cam=[E(615, (-2.85, -.3, 1.45), (-2.70, 3.6, .90), 900), E(655, (-2.4, -.3, 1.45), (-2.45, 3.6, .92), 900), E(667, (-.2, -.5, 1.5), (-.05, 3.2, .98), 900), E(687, (.15, -.5, 1.5), (.08, 3.2, .98), 900), E(701, (5.30, -.3, 1.5), (5.36, 3.6, .82), 900), E(727, (5.5, -.2, 1.5), (5.45, 3.6, .82), 900)]),
    H2=dict(ab=3., tons=DIA, fo=[(709, 5.), (770, 3.1), (872, 2.6)], cam=[E(709, (.9, -2.35, .80), (.05, 2., 1.42), 1060), E(766, (.45, -2.3, .92), (.0, 1., 1.40), 1000), E(820, (.05, -2.15, 1.05), (.0, 1., 1.30), 1010), E(872, (-.35, -1.95, 1.2), (-.05, 1., 1.22), 1030)], treme=[(727, .008, 4), (738, .009, 4), (749, .010, 4), (842, .020, 6)]),
    I1=dict(ab=4., chao=None, mac=4, fo=[(854, 3.), (929, 3.)], cam=_cam_h(ang_I1, 854, 929, 3.75, 2.1, .50, 1030, 1.0)),
    I2=dict(ab=4., fo=[(911, 4.2), (1031, 3.8)], tons=dict(CASA, luz='#FFE2B4'), cam=[E(911, (-1.0, 4.5, 1.55), (.0, .3, 1.18), 1010), E(965, (-.80, 4.4, 1.5), (-.03, .4, 1.18), 1030), E(1031, (-.10, 4.2, 1.47), (-.18, .45, 1.18), 1070)]),
    I3=dict(ab=5., tons=CASA, fo=[(1013, 3.9), (1060, 3.), (1144, 2.7)], cam=[E(1013, (-1.9, .55, 1.62), (-3.35, 4.3, 1.42), 930), E(1040, (-2.35, .60, 1.56), (-3.15, 4.2, 1.42), 960), E(1066, (-3.0, .72, 1.5), (-2.25, 3.4, 1.31), 1080), E(1100, (-2.9, .75, 1.48), (-2.22, 3.4, 1.32), 1140), E(1144, (-2.68, .8, 1.46), (-2.27, 3.4, 1.34), 1195)]),
    J1=dict(ab=3., tons=DIA, chao=None, fo=[(1126, 3.6), (1255, 4.0)], cam=[E(1126, (1.35, -11.2, 2.45), (.0, -8.3, .66), 1050), E(1190, (.95, -11.3, 2.85), (.0, -8.5, .30), 1050), E(1255, (.45, -11.3, 3.35), (.0, -8.8, -.45), 1040)]),
    K1=dict(ab=3., chao=None, fo=[(1237, 3.2), (1328, 3.2)], cam=[E(1237, (-1.7, 5.7, 1.8), (.36, 8.9, .95), 980), E(1280, (-1.35, 5.6, 2.1), (.30, 8.9, .75), 980), E(1328, (-.7, 5.5, 2.6), (.28, 9.3, .15), 970)]),
    K2=dict(ab=2., chao=None, tons=NOITE_, fo=[(1310, 420.), (1474, 470.)], cam=[E(1310, (-330., -190., 26.), (10., 40., 168.), 1330), E(1392, (-362., -70., 32.), (10., 65., 165.), 1330), E(1474, (-440., 70., 60.), (10., 80., 160.), 1300)]),
    L1=dict(ab=3., tons=DIA, fo=[(1456, 3.1), (1540, 3.1)], cam=[E(1456, (.6, -2.2, 1.15), (.0, .9, 1.20), 1020), E(1500, (.1, -2.35, 1.2), (.0, .9, 1.20), 1010), E(1540, (-.40, -2.3, 1.25), (.0, .9, 1.20), 1030)]),
    P1=dict(ab=5., tons=DIA, fo=[(1522, 3.4), (1621, 3.2)], cam=[E(1522, (1.75, -4.3, 1.35), (3.10, -.7, 1.62), 1050), E(1570, (2.15, -4.3, 1.35), (3.15, -.7, 1.64), 1080), E(1621, (2.70, -4.2, 1.35), (3.20, -.7, 1.66), 1120)]),
    L2=dict(ab=4., tons=DIA, fo=[(1603, 3.8), (1720, 2.8)], cam=[E(1603, (-.6, -4.0, 1.5), (.55, -.5, 1.28), 1080), E(1660, (.1, -3.75, 1.5), (.65, -.5, 1.30), 1130), E(1720, (.85, -3.15, 1.5), (.78, -.4, 1.36), 1210)]),
    M1=dict(ab=5., mac=4, fo=[(1702, 3.4), (1808, 3.2), (1829, 3.8), (1845, 3.4), (1863, 2.8)], cam=[E(1702, (.9, -3.8, 1.5), (.36, -.5, 1.24), 1120), E(1765, (.60, -3.7, 1.5), (.34, -.5, 1.26), 1170), E(1816, (.40, -3.55, 1.5), (.32, -.5, 1.27), 1200), E(1828, (-1.25, -4.0, 1.5), (-1.46, -.2, 1.38), 1070), E(1863, (-1.35, -3.85, 1.5), (-1.54, -.2, 1.40), 1090)]),
    O1=dict(ab=5., chao=None, fo=[(1845, 3.6), (1971, 3.0)], cam=[E(1845, (-.5, -3.3, 1.45), (.0, .9, 1.22), 1060), E(1910, (.0, -3.1, 1.45), (.0, .9, 1.24), 1100), E(1971, (.3, -2.8, 1.45), (.0, .9, 1.26), 1160)], treme=[(1941, .030, 8)]),
    O2=dict(ab=3., chao=None, sol=SOLA, fo=[(1953, 2.9), (NQ, 2.6)], cam=[E(1953, (XS - .54, 1.55, degrau(0.) + 3.18), (XS + .03, -.19, degrau(0.) + .96), 1110), E(1975, (XS - .40, 1.76, degrau(0.) + 2.80), (XS + .0, -.15, degrau(0.) + 1.04), 1190), E(NQ + 1, *INI)]))
for _c in CLIPES: CLIPES[_c]['q'] = _q(_c)
ZOOM = dict(H2=1.05, D1=1.28, G2=1.25, I1=1.12, I2=1.48, I3=1.12, O1=1.42, J1=1.25, K1=1.28, P1=1.38, L2=1.10)
for _c, _z in ZOOM.items(): CLIPES[_c]['cam'] = [(k[0], k[1], k[2], k[3] * _z, *k[4:]) for k in CLIPES[_c]['cam']]
_J = dict(B1=((-1, 0), 'cortina', .012), C1=((1, 0), 'trelica'), D1=((0, 1), 'viga'), E1=((-1, 0), 'poste'), G1=((1, 0), 'cortina'), G2=((1, 0), 'coluna'), H2=((1, 0), 'caixotes'), I1=((0, 1), 'viga'), I2=((1, 0), 'cortina'), I3=((-1, 0), 'coluna'), J1=((1, 0), 'trelica'),
          K1=((1, 0), 'poste'), K2=((-1, 0), 'cortina', .012), L1=((-1, 0), 'sacos'), P1=((1, 0), 'coluna'), L2=((1, 0), 'cortina'), M1=((-1, 0), 'poste'), O1=((1, 0), 'trelica'), O2=((0, 1), 'viga'))
EMENDAS = [(_O[_O.index(k) - 1], k, CORTES[k], *v) for k, v in _J.items()]
import camera as _CM
_CM.liga_emendas(CLIPES, EMENDAS)
