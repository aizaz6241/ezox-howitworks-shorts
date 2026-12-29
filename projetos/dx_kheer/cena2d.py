# cena2d.py : no brakes, a future mother-in-law and a pot of kheer, one function per scene
from dx_kheer2d import *
from moeda2d import raios
NQ = plano.NQ; lisa = plano.lisa; LX_ = LX; YV = plano.YV
CLARO = (1.02, 1., .97)
def pinta2(Q, q, A):
    """far to near, counting the place that moves"""
    def d(a): i = int(np.clip(q - a.q0, 0, a.n - 1)); return proj(q, a.W[i] + (np.array(a.base(q), float) if getattr(a, 'base', None) else 0))[1]
    for a in sorted(A, key=lambda a: -d(a)): a.desenha(Q, q)
def rel(pos, p, de):
    """point of the car seen from somebody's feet (world axes)"""
    def f(q): R = R3(pos(q)[1]); pt = p(q) if callable(p) else p; o = de(q) if callable(de) else de; return R @ (np.array(pt, float) - np.array(o, float))
    return f
MAO_D, MAO_E = (VOL[0] - .10, VOL[1] + .17, VOL[2] + .04), (VOL[0] - .10, VOL[1] - .17, VOL[2] + .04)
FRENTE = (0, 3., .9)                        # the road ahead, seen from his feet
TRASPOTE = (-.95, .35, 1.0)                 # over his left shoulder to the pot
AL = lambda sg: (POTE[0], POTE[1] + sg * (RP + .085), POTE[2] + HP * .82)
def larka(pos, K, caras, q0, q1, mE=None, mD=None, **k):
    """the driver. mE = his hand near the door, mD = his hand near the levers, in car coordinates (default: on the wheel)"""
    a0 = min(K); K[a0] = dict(dict(E=(-.4, .5), D=(.4, .5), wE=1, wD=1, r=180), **K[a0]); k.setdefault('U', .62); return Ator('larka', [(q0, (0, 0, 0))], K, caras, q0, q1, sem=2, sombra=0, anda=False, base=lambda q: no_carro(pos(q), MOT), liE=rel(pos, mE or MAO_E, MOT), liD=rel(pos, mD or MAO_D, MOT), extra=k.pop('extra', dict(pernas=[])), **k)
def saas(pos, K, caras, q0, q1, onde=None, mE=None, mD=None, **k):
    """the lady behind him, both hands on the handles of the pot"""
    a0 = min(K); K[a0] = dict(dict(E=(-.4, .5), D=(.4, .5), wE=1, wD=1, r=180), **K[a0]); k.setdefault('U', .60); o = onde or (lambda q: SAAS); fr = k.pop('frente', None); return Ator('saas', [(q0, (0, 0, 0))], K, caras, q0, q1, sem=5, sombra=0, anda=False, base=lambda q: no_carro(pos(q), o(q)), liE=rel(pos, mE or AL(-1), o), liD=rel(pos, mD or AL(1), o), extra=k.pop('extra', dict(pernas=[])), frente=junta(oculos_l(cor='#C8902E'), fr), **k)
def suor2(a, b, sg=-1): return lambda c, s, q: suor(c, s, q, a, b, sg)
def fumo(Q, q, pos, a, b, n=1, tam=.5, alfa=.5, seed=0, vida=24, xs=((-XE, YE), (-XE, -YE))):
    """smoke of the hot brakes behind the wheels"""
    for i, (x, y) in enumerate(xs): poeira(Q, q, lambda k, x=x, y=y: tuple(no_carro(pos(k), (x, y, .20))), tam, a, n, cont=(a, b), vida=vida, cor=('#C8C0D0', '#ECE6EE', '#FFFFFF'), vz=.7, seed=seed + i, alfa=alfa)
def vapor_k(Q, q, pos, a, b, onde=None, seed=0):
    """steam over the kheer"""
    poeira(Q, q, lambda k: tuple(no_carro(pos(k), onde or (POTE[0], POTE[1], POTE[2] + HP + .05))), .13, a, 1, cont=(a, b), vida=22, cor=('#F4F0F4', '#FFFFFF', '#FFFFFF'), vz=.55, seed=seed, alfa=.35)
CALMA = dict(o='dorme', b='sorriso', s=(-.03, -4), bk=1.15); GELO = dict(o='anel', b='sorriso', s=(-.06, -6), pu=.018); PANICO = dict(o='anel', b='grade', s=(-.045, -20), pu=.017)
# ---------------------------------------------------------------- A1: no brakes
@uma
def _A1():
    P = plano.pos_A; h = larka(P, {-30: dict(ag=.03), 20: dict(cab=4), 44: dict(ag=.10, ramp=4), 52: dict(ag=0, cab=-4, ramp=4), 66: dict(cab=0), 100: dict(ag=.12, inc=3, ramp=5), 120: dict(ag=.05)}, [(-30, dict(o='anel', b='grito', s=(-.05, -18), pu=.018, bk=1.3)), (22, 'medo'), (40, 'susto'), (54, 'medo'), (72, dict(o='anel', b='linha', s=(-.05, -16), pu=.022, g=(.95, .1))), (100, dict(o='anel', b='grade', s=(-.045, -20), pu=.018, g=(.95, .1))), (124, PANICO)], -30, 139, treme=.4, frente=suor2(0, 139), olhar=[(-30, FRENTE)])
    s = saas(P, {-30: dict(cab=2), 70: dict(cab=-4), 98: dict(cab=5), 122: dict(cab=0)}, [(-30, CALMA), (66, 'sorri'), (96, CALMA)], -30, 139, olhar=[(-30, FRENTE)]); return [s, h]
def A1(Q, q): fumo(Q, q, plano.pos_A, -30, 139, tam=.6); pinta2(Q, q, _A1())
# ---------------------------------------------------------------- B1, C1: the condition
@uma
def _B1():
    P = plano.pos_B; h = larka(P, {121: dict(ag=.04)}, [(121, 'medo')], 121, 248, treme=.4, frente=suor2(121, 248), olhar=[(121, FRENTE)])
    s = saas(P, {121: dict(cab=3), 150: dict(cab=-5, fr=5), 172: dict(cab=4, fr=0), 196: dict(wD=0, D=(.62, .30, .10), ramp=6), 208: dict(D=(.66, .34, .22), cab=-4), 218: dict(D=(.50, .36, .22), cab=3), 228: dict(D=(.68, .34, .22), cab=-3)}, [(121, 'sorri'), (150, CALMA), (176, 'orgulho'), (198, 'esperto'), (220, 'ordem')], 121, 248, frente=dedo_s(196, 260), olhar=[(121, FRENTE), (150, (.0, .6, .6)), (176, FRENTE), (196, (1.3, 2.0, 1.1))]); return [s, h]
def dedo_s(a, b, lado='D'):
    """raised finger of the lady"""
    def f(c, s, q):
        if not a <= q < b or s.p.costas: return
        x, y = mao_de(s, lado); c.drawLine(x, y, x + .02, y - .20, S(.115)); c.drawLine(x, y, x + .02, y - .20, S(.066, MAO)); h = el(x, y, .092, .085); c.drawPath(h, F(MAO)); c.drawPath(h, S(.028)); c.drawPath(cur([(x - .10, y + .10), (x, y + .13), (x + .10, y + .10)]), S(.055, '#FFD35A'))
    return f
def B1(Q, q): fumo(Q, q, plano.pos_B, 100, 248); pinta2(Q, q, _B1()); vapor_k(Q, q, plano.pos_B, 100, 248)
@uma
def _C1():
    P = plano.pos_C; return [saas(P, {230: dict(wD=0, D=(.56, .36, .20), fr=4), 242: dict(D=(.50, .46, .30), fr=10, ramp=4), 250: dict(D=(.62, .40, .16), cab=5), 258: dict(D=(.48, .48, .30), cab=-4, ramp=4), 270: dict(D=(.62, .42, .18), fr=12), 284: dict(D=(.44, .52, .34), fr=16, cab=0, ramp=3), 298: dict(fr=10)}, [(230, 'ordem'), (282, dict(o='anel', b='falo', s=(.035, 22), pu=.022)), (298, 'bravo')], 230, 311, U=.62, frente=dedo_s(220, 320), fala=(242, 297), olhar=[(230, (0., 2.2, 1.12))])]
def C1(Q, q): pinta2(Q, q, _C1()); vapor_k(Q, q, plano.pos_C, 210, 311)
# ---------------------------------------------------------------- D1: a buffalo on the road
def bufalo_f(Q, q, y=YV + .9, s=1.0, **k): sprite(Q, q, (LX_, y, float(alt(y))), s, lambda c: bhains_f(c, q, **k), (-1.6, 1.6, -2.3, .2))
@uma
def _D1():
    P = plano.pos_D; h = larka(P, {293: dict(ag=.03), 330: dict(cab=5), 352: dict(cab=-5)}, [(293, 'medo')], 293, 392, treme=.4, olhar=[(293, FRENTE)]); s = saas(P, {293: dict(cab=3), 330: dict(cab=-4), 360: dict(cab=4)}, [(293, CALMA)], 293, 392, olhar=[(293, FRENTE)]); return [s, h]
def D1(Q, q):
    bufalo_f(Q, q, s=1.75, olho_='meio')
    if q < 390: fumo(Q, q, plano.pos_D, 270, 380); pinta2(Q, q, _D1())
# ---------------------------------------------------------------- E1: he stamps on the pedal
@uma
def _E1():
    P = plano.pos_E; K = {436: dict(ag=.02, fr=4)}
    for a in plano.PISA: K[a] = dict(ag=-.05, fr=-4, ramp=3); K[a + 4] = dict(ag=.10, fr=10, cab=5, ramp=3); K[a + 8] = dict(cab=-3, ramp=3)
    h = larka(P, K, [(436, 'foco'), (470, 'furia'), (510, 'susto'), (526, 'medo')], 436, 570, treme=.3, frente=suor2(436, 570), olhar=[(436, FRENTE), (512, (.35, .9, .35)), (536, FRENTE)]); s = saas(P, {436: dict(cab=0), 480: dict(cab=4), 520: dict(cab=-4), 548: dict(cab=3)}, [(436, 'sorri'), (490, CALMA), (530, 'sorri')], 436, 570, olhar=[(436, FRENTE), (486, (.7, 1.2, .9)), (540, FRENTE)]); return [s, h]
def E1(Q, q):
    P = plano.pos_E; fumo(Q, q, P, 415, 570, tam=.55, xs=((XE, -YE), (-XE, -YE))); pinta2(Q, q, _E1()); u = plano.pedal_E(q); pe = np.array(PED) + (np.array(PEDF) - np.array(PED)) * u + [-.045, 0, .0]; w = lambda p: no_carro(P(q), p); perna_p(Q, q, w((-.12, -.52, .88)), w((.24 + .02 * u, -.54, 1.02 - .06 * u)), w(tuple(pe + [0, -.06, 0])))
    for a in plano.PISA:
        t = q - a - 3
        if 0 <= t < 6: p, z, f = proj(q, w(PEDF)); k = f / z; Q.pinta(lambda c: [c.drawLine(float(p[0]) + math.cos(b) * k * (.16 + .02 * t), float(p[1]) - math.sin(b) * k * (.16 + .02 * t), float(p[0]) + math.cos(b) * k * (.24 + .03 * t), float(p[1]) - math.sin(b) * k * (.24 + .03 * t), S(e, cr)) for e, cr in ((15, '#1A1420'), (7, '#FFD23E')) for b in (-.5, .1, .7)], alfa=1 - t / 7.)
# ---------------------------------------------------------------- F1: she thinks he dances
BATE = tuple(range(556, 652, 12))
@uma
def _F1():
    P = plano.pos_F; K = {552: dict(ag=.02)}; K2 = {552: dict(cab=4, inc=2)}
    for i, a in enumerate(BATE): sg = (-1) ** i; K[a] = dict(ag=.16, inc=7 * sg, cab=-6 * sg, ramp=4); K[a + 5] = dict(ag=-.06, ramp=4); K2[a + 2] = dict(inc=6 * sg, cab=8 * sg, ag=.05, ramp=6)
    h = larka(P, K, [(552, 'furia'), (580, PANICO), (612, 'furia'), (634, 'medo')], 552, 649, treme=.3, frente=suor2(552, 649), olhar=[(552, FRENTE)]); s = saas(P, K2, [(552, 'sorri'), (586, 'feliz'), (616, dict(o='feliz', b='dentes', s=(-.05, -8)))], 552, 649, olhar=[(552, FRENTE), (574, (.6, 1.4, .95)), (600, FRENTE)]); return [s, h]
def F1(Q, q): fumo(Q, q, plano.pos_F, 530, 649); pinta2(Q, q, _F1()); [nota_m(Q, q, no_carro(plano.pos_F(q), (-1.05, .62, 1.95)), a, 5, a, 34) for a in (580, 602, 624)]
# ---------------------------------------------------------------- G1: the hand on the lever
def _m(a, b, t): return np.array(a, float) + (np.array(b, float) - np.array(a, float)) * t
def mD_G(q): g = np.array(ponta_hb(plano.freio_G(q))) + [0, 0, .02]; t = lisa((q - 658) / 20.) * (1 - lisa((q - 726) / 9.)); return _m(MAO_D, g, t) + [0, 0, .10 * math.sin(math.pi * lisa((q - 726) / 14.))]
@uma
def _G1():
    P = plano.pos_G; h = larka(P, {631: dict(ag=.02), 660: dict(inc=-7, cab=-6), 684: dict(fr=4, ag=.05, ramp=4), 700: dict(inc=-4), 712: dict(ag=.06, cab=5, ramp=3), 728: dict(inc=5, cab=-3, ag=-.03, ramp=4), 746: dict(inc=0)}, [(631, 'medo'), (656, 'foco'), (684, 'furia'), (700, dict(o='anel', b='linha', s=(-.02, -6), pu=.026, g=(.95, .35))), (714, 'susto'), (742, PANICO)], 631, 771, mD=mD_G, treme=.3, frente=suor2(631, 771), olhar=[(631, FRENTE), (656, (-.42, .35, .45)), (698, (-1.0, .75, .85)), (744, FRENTE)])
    s = saas(P, {631: dict(cab=2), 690: dict(cab=-4, fr=4), 714: dict(cab=6, ag=.06, ramp=4), 736: dict(cab=-3, ag=0)}, [(631, 'sorri'), (686, 'duvida'), (712, dict(o='anel', b='linha', s=(.0, 6, -.07, -6), pu=.026)), (744, 'bravo')], 631, 771, olhar=[(631, FRENTE), (686, (.2, .55, .55)), (728, (.65, 1.1, .9))]); return [s, h]
def G1(Q, q): fumo(Q, q, plano.pos_G, 610, 771); pinta2(Q, q, _G1()); vapor_k(Q, q, plano.pos_G, 610, 771)
# ---------------------------------------------------------------- H1: what he sees in his head
@uma
def _H1():
    h = Ator('larka', [(753, (LX_ - 1.35, 237.0))], {753: dict(E=(-.34, -.36), D=(.34, -.36), r=40, ag=.15, fr=6), 800: dict(cab=6), 818: dict(cab=-6), 832: dict(r=100, E=(-.4, .6), D=(.72, .05), ag=.05)}, [(753, 'susto'), (786, 'triste'), (830, 'medo')], 753, 899, U=.60, sem=2, olhar=[(753, (LX_, 235.4, .2)), (830, (LX_ + .3, 242., 1.3))])
    b = Ator('dulhan', [(753, (LX_ - .40, 239.8)), (838, (LX_ - .32, 243.4), 'ease')], {753: dict(E=(-.40, .55), D=(.44, .30), r=180), 842: dict(r=8, ramp=9), 850: dict(E=(-.62, -.55), D=(.40, .40), ramp=6), 858: dict(E=(-.74, -.40), cab=5), 866: dict(E=(-.58, -.60), cab=-3), 874: dict(E=(-.74, -.40), cab=5), 884: dict(E=(-.58, -.60))}, [(753, 'sorri'), (846, 'feliz')], 753, 899, U=.60, sem=3); g = Ator('dulha2', [(753, (LX_ + .42, 239.8)), (838, (LX_ + .46, 243.4), 'ease')], {753: dict(E=(-.44, .30), D=(.42, .7), r=180), 844: dict(r=-6, ramp=9), 854: dict(E=(-.30, .30), D=(.44, .28), inc=-3)}, [(753, 'orgulho'), (848, dict(o='lido', b='dentese', s=(.0, 6)))], 753, 899, U=.62, sem=7, frente=oculos_e); return [h, b, g]
def H1(Q, q):
    A = _H1(); pinta2(Q, q, A if q < 862 else A[1:])
    if 852 <= q: confete(Q, q, 852, (LX_, 243.2, 2.0), 50, sobe=1.4)
# ---------------------------------------------------------------- I1: gear by gear
def mD_I(q): return np.array(ponta_gear(plano.marcha_I(q))) + [0, 0, .015]
@uma
def _I1():
    P = plano.pos_I; K = {881: dict(ag=.02, inc=-3)}; K2 = {881: dict(cab=0)}
    for i, a in enumerate(plano.TROCA): K[a - 5] = dict(inc=-9, cab=5, ramp=4); K[a] = dict(fr=14, ag=.08, ramp=3); K[a + 9] = dict(fr=0, inc=-3, cab=-3, ag=0, ramp=6); K2[a] = dict(fr=16, ag=.08, ramp=3); K2[a + 10] = dict(fr=0, ag=0, cab=5 * (-1) ** i, ramp=7)
    h = larka(P, K, [(881, 'foco'), (913, 'furia'), (924, 'foco'), (935, 'furia'), (948, 'foco'), (965, 'furia'), (980, 'uau'), (1008, 'sorri')], 881, 1039, mD=mD_I, treme=.3, frente=suor2(881, 1000), olhar=[(881, (-.26, .75, .50)), (984, FRENTE)])
    s = saas(P, K2, [(881, 'duvida'), (913, 'susto'), (925, 'confuso'), (965, 'susto'), (985, 'duvida'), (1012, 'sorri')], 881, 1039, olhar=[(881, FRENTE)]); return [s, h]
def I1(Q, q):
    P = plano.pos_I; fumo(Q, q, P, 860, 1039); y = plano.yI(q); pinta2(Q, q, _I1())
    if 984 <= q < 1023:                       # a boy on a bicycle is faster now
        yb = plano.yI(984) - 5.2 + .33 * (q - 984); parede(Q, q, (LX_ - 1.85, yb, float(alt(yb)) + .02), .52, lambda c: menino_todo(c, q, q * .5), (-2.0, 2.2, -4.4, .3), dirx=(0, 1, 0))
    if q >= 972: poeira(Q, q, lambda k: tuple(no_carro(P(k), (1.75, .0, .95))), .30, 972, 1, cont=(972, 1039), vida=20, cor=('#D8D2DC', '#F2EEF4', '#FFFFFF'), vz=.9, seed=9, alfa=.45)
    for a, b, t in zip(plano.TROCA, (*plano.TROCA[1:], 1000), '321'): titulo(Q, q, a + 1, b - 5, t, xy=(235, 300), t=300)
# ---------------------------------------------------------------- J1: slowly, slowly
def mD_J(q): t = lisa((q - 1078) / 16.); return _m(MAO_D, np.array(ponta_hb(plano.freio_J(q))) + [0, 0, .02], t)
@uma
def _J1():
    P = plano.pos_J; h = larka(P, {1021: dict(ag=.02), 1078: dict(inc=-6, cab=-4), 1100: dict(fr=-3), 1140: dict(fr=-10, cab=4), 1165: dict(ag=.05)}, [(1021, 'medo'), (1070, dict(o='anel', b='linha', s=(-.03, -10), pu=.022)), (1100, dict(o='anel', b='bico', s=(-.05, -14), pu=.020)), (1140, dict(o='xis', b='grade', s=(.03, 10)))], 1021, 1178, mD=mD_J, treme=.4, frente=suor2(1021, 1178), olhar=[(1021, FRENTE)]); s = saas(P, {1021: dict(cab=2), 1060: dict(cab=-4), 1110: dict(cab=4)}, [(1021, 'sorri'), (1080, CALMA)], 1021, 1178, olhar=[(1021, FRENTE)]); return [s, h]
def J1(Q, q): fumo(Q, q, plano.pos_J, 1000, 1150, tam=.45); pinta2(Q, q, _J1()); sprite(Q, q, (LX_ + .16, YV + 1.0, 0), .86, lambda c: bhains_t(c, q), (-1.7, 1.7, -2.4, .3))
# ---------------------------------------------------------------- K1: one finger
@uma
def _K1():
    P = plano.pos_K; h = larka(P, {1160: dict(fr=-6, inc=-4), 1230: dict(fr=6), 1246: dict(fr=14, ag=.06, ramp=3), 1256: dict(fr=0, ag=0)}, [(1160, dict(o='xis', b='grade', s=(.03, 10))), (1252, 'susto')], 1160, 1276, mD=lambda q: np.array(ponta_hb(.85)) + [0, 0, .02], treme=.4, olhar=[(1160, FRENTE)]); s = saas(P, {1160: dict(cab=2), 1246: dict(fr=12, ramp=3), 1257: dict(fr=0)}, [(1160, CALMA), (1246, 'uau')], 1160, 1276, olhar=[(1160, FRENTE)]); return [s, h]
def K1(Q, q):
    pinta2(Q, q, _K1()); parede(Q, q, (LX_, YV, 0), 1.0, lambda c: bhains_s(c, q, olho_='meio' if q < 1200 or q > 1256 else 'anel', g=(-.8, .2), cheira=lisa((q - 1246) / 10.), lingua=.55 * lisa((q - 1262) / 7.)), (-.6, 3.3, -2.1, .2), dirx=(0, 1, 0), ks=.42, kr=.34, frente=.55); numero(Q, q, (LX_, YV - .30, 1.52), 1224, '1 UNGLI', 132, q1=1264)
    if 1224 <= q < 1262:
        for s in (-1, 1): e = .20 + .05 * math.sin(q * .5); p, z, f = proj(q, (LX_ + .3, YV - .022 + s * .05, .74)); k = f / z; Q.pinta(lambda c: [(c.drawLine(float(p[0]) + s * k * (.05 + e), float(p[1]), float(p[0]) + s * k * .03, float(p[1]), S(w, cr)), [c.drawLine(float(p[0]) + s * k * .03, float(p[1]), float(p[0]) + s * k * .10, float(p[1]) + d * k * .06, S(w, cr)) for d in (-1, 1)]) for w, cr in ((22, '#1A1420'), (11, '#FFD23E'))], alfa=min(1, (q - 1224) / 5.))
# ---------------------------------------------------------------- L1: the last drop
@uma
def _L1():
    P = plano.pos_S; de = (-.40, -.33, .30); h = Ator('larka', [(1258, (0, 0, 0))], {1258: dict(E=(.16, .52, -.55), D=(.16, .52, -.55), r=-22, fr=4, cab=3), 1286: dict(fr=10, cab=-4), 1318: dict(fr=0, cab=5)}, [(1258, 'medo')], 1258, 1348, U=.62, sem=2, sombra=0, anda=False, base=lambda q: no_carro(P(q), de), extra=dict(pernas=[], zE=-1, zD=-1))
    return [h, saas(P, {1258: dict(fr=14, cab=0), 1284: dict(fr=20, cab=5), 1316: dict(fr=8, cab=-3)}, [(1258, dict(o='anel', b='linha', s=(-.03, -8), pu=.028, g=(-.1, .9))), (1284, dict(o='anel', b='bico', s=(-.06, -10), pu=.034, g=(-.1, .95))), (1322, 'feliz')], 1258, 1348, olhar=[(1258, (.0, .42, .72)), (1322, FRENTE)])]
def L1(Q, q):
    P = plano.pos_S; pinta2(Q, q, _L1()); u = lisa((q - 1284) / 16.) * (1 - lisa((q - 1313) / 9.))
    if u > .03:
        b = no_carro(P(q), (POTE[0] + RP * 1.10, POTE[1] - .02, POTE[2] + HP + .010)); p, z, f = proj(q, b); k = f / z; r = k * .030 * u; x, y = map(float, p); x += 2.5 * math.sin(q * 1.3) * u
        def lagrima(c):
            y0 = y - k * .034; g = cur([(x - r * 2.2, y0), (x - r * 1.15, y0 + k * .016), (x - r * .85, y + r * .9), (x - r * 1.08, y + r * 2.5), (x, y + r * 3.6), (x + r * 1.08, y + r * 2.5), (x + r * .85, y + r * .9), (x + r * 1.15, y0 + k * .016), (x + r * 2.2, y0)], True, .75); c.save(); c.clipRect(skia.Rect.MakeLTRB(x - 400, y0 + k * .012, x + 400, y + 400), doAntiAlias=True); c.drawPath(g, S(r * .40, '#6E5230')); c.restore(); c.drawPath(g, F('#FFFFFF', 1, gl((x, y0), (x, y + r * 3.6), ['#FFFFFF', '#FFFDF6', '#F6E6C4'], None))); c.drawPath(el(x - r * .38, y + r * 2.3, r * .20, r * .42), F('#FFFFFF'))
        Q.pinta(lagrima)
    if 1322 <= q: cintila(Q, q, no_carro(P(q), (POTE[0] + .2, POTE[1], POTE[2] + .2)), 1322, 1348, .30, 5, 3, .06)
# ---------------------------------------------------------------- M1: the kheer saved them
@uma
def _M1():
    P = plano.pos_S; h = larka(P, {1330: dict(ag=.10, fr=10), 1346: dict(wE=0, E=(.12, .52, .62), fr=-4, ag=0), 1362: dict(E=(.40, .46, .62)), 1376: dict(wE=1, cab=5)}, [(1330, dict(o='dorme', b='o', s=(-.03, -14))), (1366, dict(o='dorme', b='sorriso', s=(-.03, -12))), (1392, 'uau')], 1330, 1447, mD=lambda q: np.array(ponta_hb(.85)) + [0, 0, .02], olhar=[(1330, FRENTE), (1388, (-1.0, .8, .85))], frente=suor2(1330, 1372)); s = saas(P, {1330: dict(cab=3), 1380: dict(cab=-3), 1410: dict(cab=4)}, [(1330, 'feliz'), (1384, 'orgulho'), (1412, 'sorri')], 1330, 1447, olhar=[(1330, FRENTE), (1384, (0, .4, .7)), (1420, FRENTE)]); return [s, h]
def M1(Q, q):
    b = no_carro(plano.pos_S(q), (POTE[0], POTE[1], POTE[2] + .16)); u = lisa((q - 1356) / 24.)
    if u > 0: g, al, z = raios(Q, q, b, 1.15, '#FFF0A8', .5); top = Q.top; Q.top = None; Q.pinta(g, alfa=.55 * u); Q.top = top; p, z, f = proj(q, b); Q.brilho(float(p[0]), float(p[1]), f / z * .55, '#FFE9A0', .45 * u)
    pinta2(Q, q, _M1()); cintila(Q, q, no_carro(plano.pos_S(q), (POTE[0] + .25, POTE[1], POTE[2] + .22)), 1366, 1447, .42, 7, 5, .075); vapor_k(Q, q, plano.pos_S, 1310, 1447)
# ---------------------------------------------------------------- N1: what a sudden pull does
def mD_N(q): t = lisa((q - 1440) / 12.); return _m(MAO_D, np.array(ponta_hb(plano.freio_N(q))) + [0, 0, .02], t)
def rumo_N(q0, q1):
    return {q: dict(r=180 + math.degrees(plano.gira_N(q)), ramp=4) for q in range(1548, q1, 4)}
@uma
def _N1():
    P = plano.pos_N; K = {1429: dict(ag=.02), 1456: dict(fr=6, ag=.05), 1462: dict(fr=-14, inc=-6, ramp=3), 1480: dict(fr=6, inc=0)}; K2 = {1429: dict(cab=2), 1464: dict(fr=18, ramp=3), 1482: dict(fr=0), 1556: dict(wE=0, wD=0, E=(-.62, -.5), D=(.62, -.5), ramp=4)}
    for k, v in rumo_N(1429, 1636).items(): K.setdefault(k, {}).update(v); K2.setdefault(k, {}).update(v)
    h = larka(P, K, [(1429, 'foco'), (1459, 'furia'), (1474, 'susto'), (1550, 'grita')], 1429, 1636, mD=mD_N, treme=.5, olhar=[(1429, (-.4, .4, .4)), (1470, None)]); s = saas(P, K2, [(1429, 'sorri'), (1463, 'susto'), (1550, 'grita')], 1429, 1636, treme=.4); return [s, h]
def N1(Q, q):
    P = plano.pos_N; T = _N1(); fumo(Q, q, P, 1464, 1622, n=2, tam=.75, alfa=.65, vida=30); pinta2(Q, q, T); a = 1566; pk = plano.pote_N(a)[0]
    splash_k(Q, q, pk, a, 2.1, 38, 3, 60, (0, 5., 1.2)); splash_k(Q, q, np.array(plano.pote_N(1582)[0]), 1582, 1.6, 26, 8, 46, (-.6, 3.5, .5))
    if q >= 1548:                              # the boy slides the same way
        t = lisa((q - 1580) / 26.); fy = lambda k: 107.5 + 8.0 * (1 - math.exp(-(k - 1548) / 34.)); yb = fy(q); xb = LX_ - 2.7; poeira(Q, q, lambda k: (xb, fy(k) - .5, float(alt(112.)) + .1), .5, 1582, 2, cont=(1582, 1624), vida=22, cor=('#CFC6D6', '#EEE8F0', '#FFFFFF'), vz=.7, seed=21, alfa=.55); sprite(Q, q, (xb, yb, float(alt(yb)) + .02), .72, lambda c: (c.scale(-1, 1), c.rotate(-34 * t), menino_todo(c, q, min(q, 1580) * .5, 0, dict(o='anel', b='o', s=(-.05, -8), pu=.024) if q > 1578 else None)), (-2.6, 2.6, -4.6, .5))
# ---------------------------------------------------------------- P1: "Rishta pakka, beta!"
def onde_P(q): t = lisa((q - 1626) / 12.) * (1 - lisa((q - 1692) / 14.)); return (SAAS[0] + .34 * t, SAAS[1] - .10 * t, SAAS[2] + .05 * t)
def mE_P(q): t = lisa((q - 1626) / 10.) * (1 - lisa((q - 1690) / 12.)); b = .06 * abs(math.sin((q - 1632) * .28)) if 1632 <= q < 1688 else 0; return _m(AL(-1), (-.16, -.30, 2.02 + b), t)
@uma
def _P1():
    P = plano.pos_S; h = larka(P, {1618: dict(ag=.02), 1636: dict(ag=.10, cab=5, ramp=4), 1648: dict(ag=.02, cab=-3, ramp=4), 1659: dict(ag=.10, cab=5, ramp=4), 1671: dict(ag=.02, cab=-3, ramp=4), 1690: dict(cab=0, wE=0, E=(.70, .20, -.10)), 1706: dict(E=(.60, .30, .06), cab=5), 1722: dict(E=(.74, .22, -.06), cab=-5), 1738: dict(E=(.66, .30, .22), cab=4, ramp=5), 1756: dict(E=(.72, .26, .28), cab=-4), 1770: dict(E=(.66, .30, .24))}, [(1618, 'uau'), (1634, 'feliz'), (1698, dict(o='feliz', b='aberta', s=(-.04, -6))), (1712, 'feliz'), (1724, dict(o='feliz', b='aberta', s=(-.04, -6))), (1740, 'feliz')], 1618, 1790, mD=lambda q: np.array(ponta_hb(.85)) + [0, 0, .02], frente=pedal_solto('E', lambda q: q >= 1734), olhar=[(1618, FRENTE), (1700, (-.9, 1.4, .95)), (1742, FRENTE)])
    s = saas(P, {1618: dict(cab=2), 1634: dict(cab=-5), 1650: dict(cab=5), 1664: dict(cab=-4), 1700: dict(cab=3), 1758: dict(cab=0, ag=-.05, ramp=4)}, [(1618, 'feliz'), (1630, dict(o='feliz', b='falo', s=(-.035, -6))), (1680, 'feliz'), (1716, 'sorri'), (1744, 'confuso'), (1760, GELO)], 1618, 1790, onde=onde_P, mE=mE_P, fala=(1631, 1679), olhar=[(1618, (.6, 1.0, .9)), (1700, FRENTE), (1738, (.8, 1.0, .85))]); return [s, h]
def P1(Q, q):
    pinta2(Q, q, _P1())
    if 1631 <= q < 1694:                      # her hand on his hair
        t = no_carro(plano.pos_S(q), mE_P(q)); p, z, f = proj(q, t); k = f / z * .60; b, _, _ = proj(q, no_carro(plano.pos_S(q), np.array(mE_P(q)) + (-.24, .10, .03))); x, y = map(float, p); Q.pinta(lambda c: ([c.drawLine(float(b[0]), float(b[1]), x, y, S(w * k, cr)) for w, cr in ((.155, TR), (.095, '#7A1E5A'))], c.drawPath(el(x, y, .115 * k, .095 * k), F(MAO)), c.drawPath(el(x, y, .115 * k, .095 * k), S(.032 * k)), [c.drawLine(x + u * k, y + .02 * k, x + u * 1.15 * k, y + .085 * k, S(.022 * k)) for u in (-.05, 0., .05)]))
# ---------------------------------------------------------------- R1: the pot
@uma
def _R1():
    P = plano.pos_S; V0, V1 = plano.VIRA
    def mao(sg):
        def f(q):
            t = lisa((q - V0) / float(V1 - V0)); g = R3((plano.pote_R(q)[1][0], 0, 0)); c = np.array(plano.pote_R(q)[0]) - np.array(P(q)[0]); c = np.array([c[1], -c[0], c[2]]); l = np.array([0, sg * (RP + .085), HP * .82]); u = lisa((q - V1 + 2) / 8.); alvo_ = c + (l if q < V0 else g @ l); return alvo_ * (1 - u) + np.array((-.62, SAAS[1] + sg * .30, 1.75)) * u
        return f
    h = larka(P, {1772: dict(cab=5, wE=0, E=(.66, .30, .24)), 1800: dict(cab=-4), 1824: dict(cab=4), 1846: dict(cab=0, E=(.70, .26, .05)), V1: dict(ag=.34, ramp=2), V1 + 7: dict(ag=.06, ramp=5), V1 + 16: dict(E=(.66, .10, -.45), cab=5), V1 + 30: dict(cab=0)}, [(1772, 'feliz'), (1812, 'sorri'), (1838, 'duvida'), (1856, dict(o='anel', b='linha', s=(-.05, -10), pu=.026, g=(0, -.9))), (V1, dict(o='cerrado', b='grade')), (V1 + 14, dict(o='fecho', b='linha')), (V1 + 28, dict(o='ponto', b='canto'))], 1772, NQ, mD=lambda q: np.array(ponta_hb(.85)) + [0, 0, .02], meio=ombro_k(lambda q: q >= V1 + 2), frente=junta(pedal_solto('E', lambda q: q < V1 + 3), pote_chapeu(lambda q: q >= V1, lambda q: lisa((q - V1) / 26.))), olhar=[(1772, FRENTE)])
    s = saas(P, {1772: dict(ag=-.03), V0: dict(ag=-.12, fr=6, ramp=6), V1: dict(ag=.10, fr=14, ramp=4), V1 + 12: dict(ag=0, fr=0)}, [(1772, GELO), (1796, PANICO), (1822, 'medo'), (V0, 'grita'), (V1 + 4, 'susto'), (V1 + 22, dict(o='anel', b='onda', s=(-.06, -14), pu=.018))], 1772, NQ, mE=mao(-1), mD=mao(1), treme=1.2, olhar=[(1772, FRENTE), (V0 - 4, (.75, 1.0, .95))]); return [s, h]
def R1(Q, q):
    P = plano.pos_S; V1 = plano.VIRA[1]; pinta2(Q, q, _R1()); T = no_carro(P(q), (MOT[0] + .05, MOT[1], 1.95)); splash_k(Q, q, no_carro(P(q), (-.35, -.05, 2.25)), 1858, .6, 14, 5, 24); splash_k(Q, q, T, V1, 1.05, 30, 2, 34)
