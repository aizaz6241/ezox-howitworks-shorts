# cena2d.py : the jailer, the sahab, thief 420 and the old man with the ice, one function per scene
from dx_hammam2d import *
NQ = plano.NQ; lisa = plano.lisa; quica = plano.quica
def fx(*K):
    """number that follows keys (frame, value) smoothly"""
    def f(q):
        if q <= K[0][0]: return K[0][1]
        for (a, x), (b, y) in zip(K, K[1:]):
            if q <= b: return x + (y - x) * lisa((q - a) / float(b - a))
        return K[-1][1]
    return f
RI = dict(o='feliz', b='dentes', s=(-.045, -8)); PAZ = dict(o='dorme', b='sorriso', s=(-.03, -4)); BEM = dict(o='feliz', b='sorriso', s=(-.04, -6)); GR = dict(o='anel', b='falo', s=(.040, 22), pu=.026, bk=1.25); PASMO = dict(o='anel', b='o', s=(-.055, -8), pu=.022, bk=1.4); FRIO = dict(o='anel', b='grade', s=(-.045, -20), pu=.020)
LUZ_K, LUZ_S = (1.0, .93, .84), (1.16, .74, .70)
def luz_k(q): u = plano.sirene(q); return tuple(a + (b - a) * u * .8 for a, b in zip(LUZ_K, LUZ_S))
LUAR, LANT = (.80, .86, 1.10), (.98, .90, .96)
def gente(nome, P, K, caras, q0, q1, **k): k.setdefault('U', .62); return Gente(nome, P if isinstance(P, list) or callable(P) else [(q0, P)], K, caras, q0, q1, **k)
def riso(K, q0, q1, passo=8, amp=1., E_=(-.30, .46, -.30), D_=(.30, .46, -.30)):
    """belly laugh: the body shakes, hands on the belly"""
    for i, a in enumerate(range(q0, q1, passo)): K[a] = dict(E=(abs(E_[0]), *E_[1:]), D=D_, fr=(12 if i % 2 else -9) * amp, cab=(-8 if i % 2 else 7) * amp, ag=.07 if i % 2 else 0, ramp=5)
    return K
def esfrega(q0, q1, passo=9, a=(.62, .34, .30), b=(.62, .34, .02), lado='D', K=None):
    """arm keys of somebody who scrubs up and down"""
    K = K or {}
    for i, x in enumerate(range(q0, q1, passo)): K[x] = dict(K.get(x, {}), **{lado: a if i % 2 else b, 'cab': 3 if i % 2 else -3, 'ramp': 5})
    return K
T = TUBS
# ---------------------------------------------------------------- A1: he washes them like babies
@uma
def _A1():
    j = gente('jelar', (T['a'][0] + 1.02, T['a'][1] + .12, 0), esfrega(-20, 150, 9, (.74, .30, .42), (.70, .34, .16), 'E', {-30: dict(r=-46, E=(.70, .34, .2), D=(.42, .36, -.30), inc=-4)}), [(-30, 'feliz'), (48, 'sorri'), (84, RI), (118, 'feliz')], -30, 150, sem=4, frente=escova('E', .92, lambda q: -58 + 9 * math.sin(q * .35)), olhar=[(-30, (T['a'][0], T['a'][1], 1.1)), (76, (.3, -4., 1.6)), (108, (T['a'][0], T['a'][1], 1.1))])
    g = na_tina('gunda', 'a', {-30: dict(r=8, E=(.52, .42, -.10), D=(.52, .42, -.10), cab=-4), 40: dict(cab=7), 76: dict(cab=-7), 112: dict(cab=6)}, [(-30, BEM), (34, 'feliz'), (78, BEM)], -30, 150, frente=junta(cicatriz, espuma_c(.92)), sem=6)
    c = na_tina('chor', 'b', {-30: dict(r=-16, E=(.5, .4, -.1), D=(.5, .4, -.1)), 60: dict(cab=6)}, [(-30, 'sorri'), (50, 'esperto')], -30, 150, sem=9, olhar=[(-30, (-.3, .3, 1.2)), (70, None)])
    g2 = na_tina('gunda2', 'd', {-30: dict(r=-24, E=(.5, .4, -.1), D=(.5, .4, -.1))}, [(-30, PAZ)], -30, 150, sem=12)
    b = na_tina('baba_q', 'c', {-30: dict(r=24, E=(.4, .4, -.3), D=(.4, .4, -.3))}, [(-30, 'calmo')], -30, 150, sem=15, U=.58, frente=oculos_l()); return [j, g, c, g2, b]
def A1(Q, q):
    L = _A1(); pinta2(Q, q, L[1:] + [L[0]]); [bhaap(Q, q, (*T[k], ZAG + .15), 0, 150, .30, i * 5, .24) for i, k in enumerate('abd')]; bolhinhas(Q, q, (T['a'][0], T['a'][1] - .1, .8), -60, 150, 12, 3, .6, 1.1)
# ---------------------------------------------------------------- B1: the new sahab holds his head
@uma
def _B1():
    K = {120: dict(r=-30, E=(.44, .2, -.75), D=(.44, .2, -.75)), 166: dict(E=(.70, .18, -.05), D=(.70, .18, -.05), cab=-6, ramp=6), 192: dict(E=(.55, .10, .46), D=(.55, .10, .46), ag=.08, cab=8, r=-6, ramp=7)}; [K.update({a: dict(cab=-9 if i % 2 else 9, ramp=5)}) for i, a in enumerate(range(202, 222, 8))]; K[225] = dict(r=-36, E=(.82, .22, .0), D=(.84, .05, .20), fr=8, cab=0, ramp=5); K[238] = dict(E=(.80, .26, -.25), D=(.84, .05, -.10), ramp=4); K[248] = dict(E=(.84, .2, .0), D=(.86, .05, .30), ramp=4); K[262] = dict(E=(.40, .2, -.55), D=(.40, .2, -.55), fr=0)
    s = gente('sahab', (.86, -.72, 0), K, [(120, 'duvida'), (164, 'susto'), (192, dict(o='fecho', b='grade', s=(.03, 14))), (224, GR), (262, 'furia')], 120, 276, sem=5, fala=(226, 262), U=.64, olhar=[(120, (T['a'][0], T['a'][1], 1.1)), (200, None), (224, (T['a'][0] + 1., .4, 1.4))])
    j = gente('jelar', (T['a'][0] + .98, T['a'][1] + .30, 0), esfrega(112, 222, 9, (.74, .30, .42), (.70, .34, .16), 'E', {110: dict(r=-46, D=(.42, .36, -.30)), 226: dict(r=22, E=(.60, .30, .1), ramp=8)}), [(110, 'feliz'), (226, 'calmo'), (246, 'sorri')], 110, 276, sem=4, frente=escova('E', .92, lambda q: -58 + 9 * math.sin(q * .35) * (q < 224)), olhar=[(110, (T['a'][0], T['a'][1], 1.1)), (226, (.86, -.72, 1.5))])
    g = na_tina('gunda', 'a', {110: dict(r=10, E=(.52, .42, -.10), D=(.52, .42, -.10)), 228: dict(r=40, ramp=8)}, [(110, BEM), (230, 'susto')], 110, 276, frente=junta(cicatriz, espuma_c(.92)), sem=6, olhar=[(110, None), (230, (.86, -.72, 1.5))]); return [g, j, s]
def B1(Q, q):
    L = _B1(); pinta2(Q, q, L); bhaap(Q, q, (*T['a'], ZAG + .15), 120, 276, .30, 0, .24); bolhinhas(Q, q, (T['a'][0], T['a'][1] - .1, .8), 60, 276, 9, 4, .6, 1.1)
    if 226 <= q < 262: grito_r(Q, q, L[2], lados=(1,))
# ---------------------------------------------------------------- D1: if one runs, you sit in here
@uma
def _D1():
    hb = lambda s: (lambda q: (s * .18, YG - .06, 1.10))
    j = gente('jelar', [(250, (.0, .78, 0)), (300, (.0, .78, 0)), (316, (.0, .58, 0))], {250: dict(r=14, E=(.44, .3, -.5), D=(.44, .3, -.5)), 300: dict(ag=.10, ramp=4), 308: dict(wE=1, wD=1, ag=0, ramp=7), 348: dict(cab=7)}, [(250, 'confuso'), (300, 'susto'), (316, 'duvida'), (346, 'calmo')], 250, 376, sem=4, liE=hb(-1), liD=hb(1), anda=False, olhar=[(250, (.95, -.4, 1.5)), (336, None)])
    K = {250: dict(r=-38, E=(.60, .30, .0), D=(.50, .2, -.5)), 274: dict(E=(.72, .34, .35), ramp=5), 284: dict(E=(.66, .4, .05), ramp=4), 296: dict(E=(.78, .36, -.10), fr=10, ramp=4), 312: dict(E=(.40, .2, -.5), D=(.62, .34, .34), fr=0, r=-16, ramp=7), 342: dict(D=(.66, .30, .46), cab=5)}
    s = gente('sahab', (.98, -.42, 0), K, [(250, 'bravo'), (270, 'ordem'), (302, 'furia'), (326, 'orgulho'), (346, RI)], 250, 376, sem=5, U=.64, olhar=[(250, (-.1, .8, 1.4)), (330, (.2, -3.6, 1.6)), (352, (-.1, .8, 1.4))], frente=lambda c, a, q: chave_g(c, a, q)); return j, s
def chave_g(c, s, q):
    """big iron key on a ring in the right hand"""
    if q < 308: return
    x, y = mao_de(s, 'D'); c.save(); c.translate(x, y); c.rotate(12 * math.sin(q * .28)); o = el(0, .10, .10, .10); c.drawPath(o, S(.075)); c.drawPath(o, S(.036, '#FFD86A')); c.drawLine(0, .20, 0, .62, S(.105)); c.drawLine(0, .20, 0, .62, S(.060, '#FFC83E')); [(c.drawLine(0, v, .15, v, S(.095)), c.drawLine(0, v, .14, v, S(.050, '#FFC83E'))) for v in (.50, .61)]; c.restore(); punho(c, x, y)
def D1(Q, q): j, s = _D1(); j.desenha(Q, q); s.desenha(Q, q)
# ---------------------------------------------------------------- E1: more hot water
@uma
def _E1():
    j = gente('jelar', (T['a'][0] + 1.0, T['a'][1] + .22, 0), {350: dict(r=-20, E=(.50, .44, -.10), D=(.44, .2, -.55), cab=0), 372: dict(r=-46, cab=5, ramp=8), 400: dict(E=(.66, .40, .36), ramp=8), 440: dict(E=(.68, .40, .40))}, [(350, 'sorri'), (374, RI), (402, 'sorri')], 350, 462, sem=4, frente=chaleira_d('E', fx((398, 0), (410, -34), (450, -38)), 1.25), olhar=[(350, (-1.2, -2.6, 1.5)), (396, (T['a'][0], T['a'][1], .9))])
    g = na_tina('gunda', 'a', {350: dict(r=-14, E=(.52, .42, -.10), D=(.52, .42, -.10)), 414: dict(E=(.60, .12, .62), D=(.60, .12, .62), cab=-5, dz=.0, ramp=6), 432: dict(cab=6)}, [(350, 'feliz'), (412, PASMO), (424, BEM)], 350, 462, frente=junta(cicatriz, espuma_c(.92)), sem=6); return j, g
def E1(Q, q):
    j, g = _E1(); pinta2(Q, q, [j, g]); W = np.array([T['a'][0] + .34, T['a'][1] - .05, ZAG + .10])
    if q >= 405 and hasattr(j, 'bico'):
        p = proj(q, W)[0]; a = np.array(j.bico, float); u = lisa((q - 405) / 6.); b = a + (p - a) * u; m = (a + b) / 2 + [-16, -14]; L_ = [tuple(map(float, x)) for x in (a, m, b)]; Q.pinta(lambda c: (c.drawPath(cur(L_), S(26, '#2A6A9A')), c.drawPath(cur(L_), S(17, '#8AE0F4')), c.drawPath(cur([(x - 3, y) for x, y in L_]), S(5, '#FFFFFF'))))
        if u > .9: respingo(Q, q, tuple(W), 412 + ((q - 412) // 9) * 9, .22, 6, q // 9, 12)
    bhaap(Q, q, (*T['a'], ZAG + .15), 350, 462, .34, 3, .26); bhaap(Q, q, tuple(W + [0, 0, .1]), 440, 462, .40, 8, .40, 1.2); bolhinhas(Q, q, (T['a'][0], T['a'][1] - .1, .8), 300, 462, 10, 5, .6, 1.1)
# ---------------------------------------------------------------- F1: no cold tap
@uma
def _F1():
    tap = lambda q: (XN[3] + .02, YH - .36, ZV + .06); rol = lambda q: (XN[3] + .05, YH - .30, ZZ + .02)
    K = {436: dict(r=-62, wD=1, D=(.5, .4, .2), E=(.5, .2, -.4)), 480: dict(wD=0, D=(.66, .2, .35), cab=-6, r=-30, ramp=5), 494: dict(r=-62, D=(.5, .3, -.2), ag=.06, ramp=7), 500: dict(wD=1, ramp=7), 526: dict(wD=0, D=(.5, .2, -.4), E=(.64, .26, .44), r=-6, ag=0, ramp=7)}
    return gente('chor', (1.0, 2.44, 0), K, [(436, 'foco'), (478, FRIO), (494, 'duvida'), (512, 'confuso'), (530, 'esperto')], 436, 547, sem=7, U=.60, liD=lambda q: tap(q) if q < 490 else rol(q), olhar=[(436, (XN[3], YH, 1.55)), (492, (XN[3], YH, 1.05)), (526, (-.1, .0, 1.5))], meio=None)
def F1(Q, q):
    s = _F1(); s.desenha(Q, q)
    if 462 <= q: poeira(Q, q, (XN[1], YH - .42, ZV - .25), .30, 462, 2, cont=(462, 547), vida=24, cor=('#FFFFFF', '#F2F8FF', '#FFFFFF'), vz=.9, alfa=.45, prof=False)
    if 466 <= q: a = proj(q, (XN[1], YH - .42, ZV - .15))[0]; b = proj(q, (XN[1], YH - .42, .25))[0]; Q.pinta(lambda c: (c.drawLine(*map(float, a), *map(float, a + (b - a) * lisa((q - 466) / 7.)), S(20, '#2A7AA8')), c.drawLine(*map(float, a), *map(float, a + (b - a) * lisa((q - 466) / 7.)), S(12, '#9AE8F8'))))
# ---------------------------------------------------------------- G1: a towel for nobody
PT = (PEDRA[0], PEDRA[1] - .06, PEDRA[2])
@uma
def _G1():
    t = plano.TOALHA_G; j = gente('jelar_u', [(510, (-1.95, .42, 0)), (572, (-.86, .98, 0), 'freio')], {510: dict(E=(.20, .58, -.36), D=(.20, .58, -.36), r=60), 588: dict(r=62, fr=16, E=(.16, .66, -.50), D=(.16, .66, -.50), ramp=8), t: dict(fr=18, E=(.16, .66, -.62), D=(.16, .66, -.62)), t + 8: dict(fr=0, r=46, E=(.40, .3, -.5), D=(.40, .5, -.5), ramp=7), t + 20: dict(D=(.52, .56, -.52), fr=8, ramp=4), t + 27: dict(D=(.46, .56, -.58), ramp=3), 650: dict(r=36, fr=0, E=(.34, -.2, -.55), D=(.34, -.2, -.55), ramp=8)}, [(510, 'sorri'), (580, 'foco'), (t + 10, 'feliz'), (660, 'calmo'), (690, 'sorri')], 510, 730, sem=4, frente=tem_tauliya(.92, lambda q: q < t), olhar=[(510, None), (570, PT), (656, (1.0, .8, 1.5)), (690, (.2, -3.4, 1.5))])
    K = {600: dict(r=-50, E=(.4, .2, -.6), D=(.4, .2, -.6))}; riso(K, 648, 676, 7, 1.); K[680] = dict(r=168, D=(.80, .30, .30), E=(.66, .05, -.50), fr=0, ramp=7); K[700] = dict(r=-20, D=(.34, .44, -.30), E=(.30, .46, -.30), ramp=6); riso(K, 704, 730, 7, 1.15)
    s = gente('sahab', [(600, (2.3, .30, 0)), (640, (1.18, .72, 0), 'freio')], K, [(600, 'duvida'), (646, RI), (679, 'uau'), (700, RI)], 600, 730, sem=5, U=.64, olhar=[(600, PT), (646, None), (676, (.5, 6., .8)), (702, None)]); return j, s
def peixe_t(c, q):
    """fish with a shower cap and a brush"""
    peixe(c, q / 30., cor=ROSAP, olho_='anel', boca_='o', nada=1.6); c.save(); c.translate(.46, -.40); c.rotate(14); c.scale(.62, .62); B.HAT['touca_q'](c, D(vira=0, hp=0, q=q)); c.restore()
def G1(Q, q):
    amb(LUAR); halo(Q, q, (.42, 1.15, .22), .9, '#FFB45A', .30); t = plano.TOALHA_G; a = plano.PEIXE_G; j, s = _G1()
    if a - 4 <= q < a + 34:
        u = (q - a) / 30.; w = np.array([.95 - .75 * u, 4.6, ZMAR + 3.9 * u - 4.1 * u * u]); espirro(Q, q, (.95, 4.5, ZMAR), a, .55, 16, 3, 24); espirro(Q, q, (.20, 4.5, ZMAR), a + 28, .6, 16, 4, 24)
        if 0 <= u <= 1: sprite(Q, q, tuple(w), .46, lambda c: (c.save(), c.scale(-1, 1), c.rotate(-50 + 105 * u), peixe_t(c, q), c.restore()), (-1.5, 1.5, -1.5, 1.3), sombra=0)
    amb(LANT); pinta2(Q, q, [j] + ([s] if q >= 606 else []))
    if q >= t: tauliya_s(Q, q, PT, .58, math.exp(-(q - t) / 3.))
    zs = None
# ---------------------------------------------------------------- I1: out of the window
@uma
def _I1():
    p, h = plano.PULO_I, plano.SPL_I
    return gente('chor', plano.chor_I, {700: dict(r=100, E=(.62, .05, -.20), D=(.62, .05, -.20), ag=.55), 752: dict(r=130, ag=.35, E=(.66, .0, -.10), D=(.66, .0, -.10), ramp=10), 784: dict(r=150, ag=.30, D=(.66, -.05, -.30)), p - 12: dict(ag=.62, fr=14, E=(.5, -.35, -.25), D=(.5, -.35, -.25), ramp=7), p: dict(ag=-.1, fr=-6, E=(.66, -.05, .80), D=(.66, -.05, .80), ramp=4), p + 14: dict(fr=18, E=(.80, -.10, .50), D=(.80, -.10, .50))}, [(700, 'esperto'), (768, 'duvida'), (790, 'sorri'), (p, 'grita'), (p + 8, 'uau')], 700, h + 6, sem=7, U=.60, pes='livre', sombra=0, anda=False, olhar=[(700, (6, 4, 4.)), (748, (1., 30., 2.)), (776, (7.5, 6.5, 3.5)), (796, (0., 30., 0.))])
def I1(Q, q):
    p, h = plano.PULO_I, plano.SPL_I; amb(LUAR); tauliya_s(Q, q, PT, .58); halo(Q, q, (.42, 1.15, .22), 1.0, '#FFB45A', .36)
    if q < h + 1: amb((.98, .92, 1.02)); _I1().desenha(Q, q)
    espirro(Q, q, (.25, YF + 4.75, ZMAR), h, 1.25, 30, 5, 34); respingo(Q, q, (.25, YF + 4.75, ZMAR), h, 1.1, 14, 6, 20)
# ---------------------------------------------------------------- K1: he does not get up
CABK = (CAMA[0] - (LC / 2 - .26), CAMA[1] - .24, HC + .40)
def porta_sahab(q0=944): return [(q0 - 8, (XPD + .02, YK + 1.1, 0)), (q0 + 2, (XPD, YK + .25, 0)), (q0 + 16, (.86, 1.05, 0), 'freio')]
@uma
def _K1():
    a = plano.ABRE_K; K = {a - 8: dict(r=-6, E=(.55, .3, .2), D=(.55, .3, .2)), 955: dict(r=-20, E=(.70, .2, .52), D=(.70, .2, .52), ag=.05, ramp=5), 964: dict(E=(.74, .3, .15), D=(.74, .3, .62), ramp=4), 972: dict(E=(.74, .3, .62), D=(.74, .3, .15), ramp=4), 981: dict(E=(.70, .3, .3), D=(.70, .3, .3))}
    return gente('sahab', porta_sahab(a), K, [(a - 8, 'susto'), (954, GR), (984, 'medo')], a - 8, 996, sem=5, U=.64, fala=(955, 984), olhar=[(a - 8, CABK)])
def K1(Q, q):
    amb(luz_k(q)); c = PAZ if q < 926 else dict(o='fecho', b='onda', s=(.02, 10)) if q < 938 else PAZ if q < 958 else dict(o='lido', b='reta', s=(.0, 4))
    deitado(Q, q, CABK, 'jelar_n', 1, c, U=.62, sem=2, ang=70); zzz(Q, q, (CABK[0] + .05, CABK[1] - .2, CABK[2] + .36), 846, 940, 17, tam=.26, dx=.004)
    if q >= plano.ABRE_K - 2: amb(luz_k(q)); s = _K1(); s.desenha(Q, q); (955 <= q < 984) and grito_r(Q, q, s)
# ---------------------------------------------------------------- M1, N1: tea first
JB = (-1.42, CAMA[1] - .04, HC - .50)
def na_cama(K, caras, q0, q1, **k): return Gente('jelar_n', [(q0, JB)], K, caras, q0, q1, U=.62, sem=4, sombra=0, anda=False, extra=dict(pernas=[]), **k)
@uma
def _M1():
    K = {960: dict(r=36, E=(.34, .52, -.28), D=(.44, .54, -.02)), 1000: dict(E=(.34, .52, -.30)), 1016: dict(E=(.80, .36, -.02), r=52, D=(.40, .40, -.36), ramp=7), 1044: dict(D=(.66, .24, .46), E=(.5, .4, -.3), r=30, ramp=7), 1058: dict(D=(.66, .24, .36), ramp=5), 1066: dict(D=(.66, .24, .50), ramp=5), 1082: dict(cab=6)}
    j = na_cama(K, [(960, 'sorri'), (1012, 'feliz'), (1042, 'calmo'), (1070, 'sorri')], 960, 1100, frente=junta(chaleira_d('D', lambda q: 0 if q > 1012 else -30 * lisa((q - 982) / 8.) * (1 - lisa((q - 1006) / 6.)), .95) if False else None, tem_copo('E', 1., lambda q: q < 1046, k=1.5), mao_cinco), olhar=[(960, None), (1012, (.6, 1.1, 1.5)), (1062, (.1, -2.2, 1.5)), (1080, (.6, 1.1, 1.5))])
    Ks = {960: dict(r=-64, E=(.60, .3, .1), D=(.60, .3, .1))}; [Ks.update({a: dict(E=(.66, .3, .45 if i % 2 else .0), D=(.66, .3, .0 if i % 2 else .45), ramp=5)}) for i, a in enumerate(range(984, 1014, 9))]; Ks[1018] = dict(E=(.52, .1, .0), D=(.52, .1, .0), ramp=6); Ks[1032] = dict(D=(.52, .5, -.42), E=(.4, .2, -.5), ramp=6); Ks[1068] = dict(E=(.72, .2, .2), D=(.54, .5, -.40), cab=-6, ramp=6)
    s = gente('sahab', (.50, 1.06, 0), Ks, [(960, 'medo'), (984, 'grita'), (1018, 'confuso'), (1064, PASMO), (1082, 'furia')], 960, 1100, sem=5, U=.64, olhar=[(960, (-1.4, 1.5, 1.3))], frente=tem_copo('D', 1., lambda q: q >= 1046, k=1.25, quente=False)); return j, s
def mao_cinco(c, s, q):
    """open hand with five fingers"""
    if q < 1046: return
    x, y = mao_de(s, 'D'); k = lisa((q - 1046) / 6.)
    for i, a in enumerate((-64, -30, -6, 18, 46)): r = math.radians(a); L_ = (.17 if i else .14) * k; c.drawLine(x, y, x + math.sin(r) * L_ * 1.25, y - math.cos(r) * L_ * 1.25, S(.088)); c.drawLine(x, y, x + math.sin(r) * L_ * 1.25, y - math.cos(r) * L_ * 1.25, S(.046, MAO2))
    punho(c, x, y, .085)
def M1(Q, q): amb(luz_k(q)); pinta2(Q, q, list(_M1()))
@uma
def _N1():
    j = na_cama({1064: dict(r=34, D=(.14, .50, .06), E=(.44, .4, -.4)), 1100: dict(cab=-6), 1120: dict(cab=3), 1140: dict(D=(.14, .50, .12), cab=-8)}, [(1064, BEM), (1142, dict(o='lido', b='bico', s=(-.02, -4)))], 1064, 1189, frente=tem_copo('D', .8, k=1.5), olhar=[(1064, None), (1146, (.5, 1.1, 1.2))])
    s = gente('sahab', (.58, 1.10, 0), {1064: dict(r=-40, E=(.4, .2, -.5), D=(.5, .4, -.2)), 1096: dict(r=-150, ramp=10), 1124: dict(r=-36, D=(.40, -.25, -.55), ramp=9), 1142: dict(D=(.66, .40, .22), E=(.5, -.1, -.3), ramp=7), 1160: dict(D=(.66, .40, .30), fr=6), 1174: dict(cab=-4)}, [(1064, 'bravo'), (1094, 'duvida'), (1130, 'esperto'), (1150, dict(o='lido', b='dentes', s=(.02, 14)))], 1064, 1189, sem=5, U=.64, frente=hathkari('D', 1.15, lambda q: q >= 1139), olhar=[(1064, (-1.4, 1.5, 1.3)), (1094, (REL[0], REL[1], REL[2])), (1126, (-1.4, 1.5, 1.3))]); return j, s
def N1(Q, q): amb(luz_k(q)); pinta2(Q, q, list(_N1())); brilho_m(Q, q, (.95, .75, 1.25), 1148, 1166, .5)
# ---------------------------------------------------------------- O1: somebody knocks
@uma
def _O1():
    K = {1160: dict(r=-40, D=(.60, .40, .05), E=(.44, .2, -.4))}; [K.update({b: dict(pula=.10 if i in (0, 3) else .04, ramp=3), b + 4: dict(pula=0, ramp=3)}) for i, b in enumerate(plano.BATE)]; K[1190] = dict(r=120, E=(.66, .2, .2), ramp=8, pula=0); K[1214] = dict(r=36, ramp=9, pula=0); K[1246] = dict(r=120, ramp=9, pula=0); K[1265] = dict(r=128, D=(.5, .3, -.2), fr=-6, pula=0)
    return gente('sahab', [(1160, (.16, 1.15, 0)), (1226, (.16, 1.15, 0)), (1262, (.40, 1.52, 0))], K, [(1160, dict(o='lido', b='dentes', s=(.02, 14))), (1180, 'susto'), (1228, 'medo')], 1160, 1277, sem=5, U=.64, frente=hathkari('D', 1.15), olhar=[(1160, (-1.4, 1.5, 1.3)), (1181, (XPD, YK, 1.2)), (1216, (-1.2, -.4, 1.3)), (1246, (XPD, YK, 1.2))])
def O1(Q, q):
    amb(luz_k(q)); _O1().desenha(Q, q)
    for i, b in enumerate(plano.BATE):
        if 0 <= q - b < 6: p, z, f = proj(q, (XPD - .1 + .16 * (i % 2), YK - .1, 1.22 + .10 * (i % 3))); Q.estrela(float(p[0]), float(p[1]), 190 * (1 - (q - b) / 6.), '#FFE9A0', 1., 20 * i, 6, .05)
        poeira(Q, q, (XPD, YK - .15, HPD - .1), .35, b, 3, vida=18, cor=('#D8B890', '#F0DCC0', '#FFFFFF'), vz=-.5, alfa=.4)
# ---------------------------------------------------------------- P1: the thief himself
CP = (XPD - .02, YK + .62, -.02)
def pingo_c(c, s, q):
    """wet hair: drops that fall from the quiff, little icicles on the moustache"""
    p = s.p; c.save(); c.rotate(p.ang or 0); v = (p.vira or 0) * 1.12; [(c.drawPath(g, F('#CFF0FF')), c.drawPath(g, S(.016, '#3A6A9A'))) for g in [pol([(v + x - .026, .21), (v + x + .026, .21), (v + x, .21 + h)]) for x, h in ((-.12, .10), (.02, .07), (.13, .12))]]; c.restore(); [gota(c, x, -.30 + ((q * .045 + i * .37) % 1) * .9, .7, .9) for i, x in enumerate((-.42, .40, .47))]
@uma
def _P1():
    c = gente('chor', CP, {1240: dict(r=4, E=(.10, .40, -.20), D=(.10, .40, -.20), ag=.06), 1350: dict(fr=10, ag=.0, ramp=5), 1382: dict(fr=0)}, [(1240, FRIO), (1350, dict(o='anel', b='falo', s=(-.05, -22), pu=.022, bk=1.2)), (1383, FRIO)], 1240, 1398, sem=7, U=.60, treme=2.6, fala=(1352, 1383), frente=junta(enrolado(), nariz('#5A8AF0'), pingo_c), olhar=[(1240, None), (1290, (.5, 1.5, 1.5)), (1346, (.6, -1.6, 1.5))], anda=False)
    s = gente('sahab', [(1240, (.40, 1.52, 0)), (1274, (.40, 1.52, 0)), (1292, (.10, 1.36, 0))], {1240: dict(r=128, E=(.66, .2, .1), D=(.5, .3, -.2), fr=-6), 1276: dict(E=(.75, .1, .4), D=(.75, .1, .4), pula=.10, ramp=4), 1283: dict(pula=0, ramp=4), 1300: dict(E=(.5, .2, -.4), D=(.5, .2, -.4), fr=8, r=96, ramp=8), 1324: dict(E=(.60, .10, .62), r=-8, ramp=9)}, [(1240, 'medo'), (1274, 'susto'), (1304, PASMO), (1356, 'confuso')], 1240, 1398, sem=5, U=.64, anda=False, olhar=[(1240, (XPD, YK + .6, 1.3)), (1322, (-1.3, -.6, 1.2))], frente=hathkari('D', 1.15, lambda q: q < 1277)); return c, s
def P1(Q, q):
    c, s = _P1()
    if q >= plano.ABRE_P - 3: amb((.94, .96, 1.10)); c.desenha(Q, q); bafo(Q, q, (CP[0] - .05, CP[1] - .35, 1.28), 1276, 1398, 15, .20, -.2)
    amb(LUZ_K); s.desenha(Q, q)
    t = q - 1277
    if 0 <= t: u = min(t, 19) / 30.; w = (.55 + .5 * u, 1.2, max(.03, 1.0 + 1.2 * u - 5.2 * u * u)); ch = t >= 17; no_mundo(Q, q, w, .62, lambda c_: [(c_.drawPath(o, S(.115)), c_.drawPath(o, S(.062, '#D8E2F2'))) for o in ((el(0, 0, .14, .15), el(.26, .10, .14, .15)) if not ch else (el(0, 0, .15, .065), el(.32, .02, .15, .065)))], t * 26 if not ch else 4)
# ---------------------------------------------------------------- R1: the cold sea takes his breath
@uma
def _R1():
    h = plano.SPL_R; K = {1370: dict(r=12, E=(.62, .2, .66), D=(.62, .2, .66)), 1420: dict(E=(.70, .2, .30), D=(.70, .2, .30)), 1452: dict(E=(.62, .2, .70), D=(.62, .2, .70))}
    for i, a in enumerate(range(h + 8, 1538, 8)): K[a] = dict(E=(.66, .24, .62 if i % 2 else .05), D=(.66, .24, .05 if i % 2 else .62), fr=-8 if i % 2 else 4, cab=-5 if i % 2 else 5, ramp=4)
    return gente('chor', plano.chor_R, K, [(1370, 'sorri'), (1404, 'feliz'), (1446, 'uau'), (h, 'susto'), (h + 10, PASMO), (1503, dict(o='anel', b='grito', s=(-.06, -14), pu=.018, bk=1.5)), (1512, PASMO), (1521, dict(o='anel', b='grito', s=(-.06, -14), pu=.018, bk=1.5)), (1530, PASMO)], 1370, 1539, sem=7, U=.60, pes='livre', sombra=0, anda=False, treme=.6, roxo=fx((1490, 0), (1526, .62)), olhar=[(1370, None), (1440, (.3, -3., .2)), (h + 4, None)], frente=lambda c, s, q: pingo_c(c, s, q) if q > h + 12 else None)
def R1(Q, q):
    h = plano.SPL_R; amb((.98, .96, 1.04)) if q < h else amb((.80, .90, 1.16)); s = _R1()
    if q < h + 1: s.desenha(Q, q); bhaap(Q, q, lambda k: (plano.chor_R(k)[0], .95, plano.chor_R(k)[2] + 1.1), 1372, h, .30, 4, .34, 1.4)
    elif q >= h + 5: anel_agua(Q, q, (.0, .95, .03), .42); s.desenha(Q, q); [respingo(Q, q, (.45 * (-1) ** i, .75, .03), a, .42, 7, a, 16) for i, a in enumerate(range(h + 10, 1538, 9))]
    espirro(Q, q, (.0, .9, .0), h, .9, 24, 5, 24)
    for a in (1497, 1512, 1527): bafo(Q, q, (.10, .6, .82), a, a + 1, 30, .30, .15)
# ---------------------------------------------------------------- S1: where the cold taps are
@uma
def _S1():
    a = plano.ABRE_S; j = gente('jelar_n', (-.56, .86, 0), {1510: dict(r=34, E=(.44, .3, -.5), D=(.44, .5, -.5), fr=10), a - 6: dict(D=(.50, .62, -.55), fr=16), a + 4: dict(D=(.56, .5, -.1), fr=4, ramp=5), a + 18: dict(D=(.48, .60, -.55), fr=18, ramp=6), a + 30: dict(D=(.62, .36, .42), fr=0, r=16, ramp=7), 1606: dict(cab=7)}, [(1510, 'calmo'), (a, 'esperto'), (a + 30, RI), (1606, 'feliz')], 1510, 1631, sem=4, frente=tem_nal('D', .92, lambda q: q >= a + 22, lambda q: -8 + 5 * math.sin(q * .2)), olhar=[(1510, (1., .8, 1.5)), (a - 8, (BAU[0], BAU[1], .4)), (a + 32, (.9, .8, 1.5)), (1600, (.1, -2.3, 1.5))], anda=False)
    s = gente('sahab', (.98, .78, 0), {1510: dict(r=-46, E=(.5, .2, -.4), D=(.5, .2, -.4), fr=4), a: dict(fr=16, ramp=6), a + 20: dict(fr=-6, E=(.70, .1, .35), D=(.70, .1, .35), ramp=5), a + 40: dict(E=(.60, .08, .62), D=(.44, .2, -.4), cab=8, fr=4, ramp=7)}, [(1510, 'confuso'), (a + 8, PASMO), (a + 44, 'uau')], 1510, 1631, sem=5, U=.64, olhar=[(1510, (-.5, .8, 1.4)), (a - 4, (BAU[0], BAU[1], .4)), (a + 32, (-.2, .7, 1.4))], anda=False)
    c = gente('chor', (1.66, 1.62, 0), {1510: dict(r=-30, E=(.1, .4, -.2), D=(.1, .4, -.2))}, [(1510, FRIO), (1576, 'triste')], 1510, 1631, sem=7, U=.60, treme=1.6, frente=junta(enrolado(), nariz('#5A8AF0')), olhar=[(1510, (.1, .7, .8))], anda=False); return [j, s, c]
def S1(Q, q): amb(LUZ_K); pinta2(Q, q, _S1()); q > plano.ABRE_S + 30 and brilho_m(Q, q, (.02, .6, 1.5), 1582, 1602, .5)
# ---------------------------------------------------------------- T1: first in the line
@uma
def _T1():
    ai = lambda i: {1600: dict(r=-50, E=(.16, .44, -.40), D=(.16, .44, -.40))}
    K = {1600: dict(r=-30, E=(.18, .46, -.28), D=(.18, .46, -.28))}; [K.update({a: dict(pula=.10, cab=6 if i % 2 else -6, ramp=4), a + 5: dict(pula=0, ramp=4)}) for i, a in enumerate(range(1640, 1724, 14))]; K[1698] = dict(r=6, E=(.18, .46, -.28), D=(.66, .24, .50), ramp=7, pula=0)
    s = gente('sahab_t', (.34, .02, 0), K, [(1600, 'sorri'), (1650, 'feliz'), (1690, BEM), (1704, RI)], 1600, 1732, sem=5, U=.64, frente=boia_pato(1.42, 1.), olhar=[(1600, (T['a'][0], T['a'][1], .8)), (1696, (.1, -3.6, 1.6))])
    j = gente('jelar', (T['a'][0] + .02, T['a'][1] + .86, 0), {1600: dict(r=34, D=(.72, .34, .30), E=(.4, .3, -.5)), 1640: dict(D=(.60, .5, .0), ramp=7), 1662: dict(D=(.72, .34, .34), ramp=7), 1690: dict(D=(.60, .5, .0), ramp=7), 1710: dict(D=(.72, .34, .34), ramp=7)}, [(1600, 'feliz'), (1672, RI)], 1600, 1732, sem=4, olhar=[(1600, (.34, 0, 1.5))], frente=escova('E', .9, lambda q: -42))
    L = [s, j]
    for i, (n_, x, y, e, U_, f) in enumerate((('gunda', .98, .62, 'bravo', .62, cicatriz), ('gunda2', 1.52, 1.16, 'sorri', .60, None), ('pr4', 2.02, 1.72, 'duvida', .60, None))): L.append(gente(n_, (x, y, 0), {1600: dict(r=-46, E=(.16, .44, -.42), D=(.16, .44, -.42)), 1650 + 9 * i: dict(cab=7), 1690 + 7 * i: dict(cab=-5)}, [(1600, e), (1680 + 6 * i, 'confuso' if i == 0 else e)], 1600, 1732, sem=8 + i * 3, U=U_, frente=junta(tem_tauliya(.74), f), olhar=[(1600, (.3, 0., 1.5))]))
    L.append(na_tina('baba_q', 'c', {1600: dict(r=24, E=(.46, .42, -.18), D=(.44, .40, -.2))}, [(1600, 'calmo'), (1690, dict(o='lido', b='reta', s=(-.01, 6, -.04, -4)))], 1600, 1732, sem=15, U=.60, frente=oculos_l())); return L
def T1(Q, q): pinta2(Q, q, _T1()); bhaap(Q, q, (*T['a'], ZAG + .15), 1600, 1732, .34, 3, .28); bolhinhas(Q, q, (T['a'][0], T['a'][1] - .1, .8), 1540, 1732, 12, 7, .6, 1.1)
# ---------------------------------------------------------------- U1: the man with the ice
GELA = (1794, 1816, 1838, 1858)
@uma
def _U1():
    K = {1700: dict(r=24, E=(.46, .42, -.18), D=(.44, .40, -.2)), 1766: dict(r=6, cab=5), 1776: dict(D=(.66, .30, -.10), ramp=6)}
    for a in GELA: K[a - 9] = dict(D=(.42, .50, .12), ramp=5); K[a] = dict(D=(.40, .54, .06), ramp=3); K[a + 7] = dict(D=(.68, .30, -.14), ramp=5)
    b = na_tina('baba_q', 'c', K, [(1700, 'calmo'), (1752, dict(o='lido', b='reta', s=(-.01, 6, -.04, -4))), (1790, 'esperto'), (1842, RI)], 1700, NQ, sem=15, U=.62, dz=.10, frente=junta(oculos_l(), lambda c, s, q: tem_gelo('D', .22, lambda q: any(a - 14 <= q < a for a in GELA))(c, s, q)), olhar=[(1700, None), (1748, (.8, .6, 1.4)), (1768, (-4., 1., 1.4)), (1786, (-1.75, 1.4, .5)), (1838, (-1.2, -1.2, 1.5))])
    g = gente('gunda', (.30, 1.75, 0), {1700: dict(r=60, E=(.16, .44, -.42), D=(.16, .44, -.42))}, [(1700, 'calmo')], 1700, 1800, sem=8, frente=junta(tem_tauliya(.74), cicatriz)); return b, g
def U1(Q, q):
    b, g = _U1()
    if q < 1796: pinta2(Q, q, [b, g])
    else: b.desenha(Q, q)
    X, Y = T['c']
    for i, a in enumerate(GELA):
        t = q - a; W0 = np.array([X + .10 + .06 * i, Y - .36, 1.02]); u = t / 7.
        if 0 <= u < 1: w = W0 + [0, 0, -(1.02 - ZAG - .05) * u * u]; p, z, f = proj(q, w); k = f / z * .115; Q.pinta(lambda c: gelo_i(c, float(p[0]), float(p[1]), k, 40 * u + 20 * i))
        respingo(Q, q, tuple(W0 * [1, 1, 0] + [0, 0, ZAG + .06]), a + 7, .22, 7, i, 14)
    poeira(Q, q, (X, Y - .45, .62), .26, 1730, 2, cont=(1730, NQ), vida=34, cor=('#C8E8FF', '#DDF2FF', '#EEF9FF'), vz=-.22, alfa=.16, prof=False)
