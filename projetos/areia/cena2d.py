# cena2d.py : the driver who steals sand, one function per scene
from trem2d import *
NQ = plano.NQ; lisa = plano.lisa; quica = plano.quica; no_t = plano.no_t
def fx(*K):
    """number that follows keys (frame, value) smoothly"""
    def f(q):
        if q <= K[0][0]: return K[0][1]
        for (a, x), (b, y) in zip(K, K[1:]):
            if q <= b: return x + (y - x) * lisa((q - a) / float(b - a))
        return K[-1][1]
    return f
def em(pose, p): return lambda q: tuple(no_t(pose(q), p(q) if callable(p) else p))
RI = dict(o='feliz', b='dentes', s=(-.045, -8))
def maq(P, K, caras, q0, q1, U=.62, **k): return Ator('maqn', P if isinstance(P, list) or callable(P) else [(q0, P)], K, caras, q0, q1, U=U, sem=k.pop('sem', 2), **k)
# ---------------------------------------------------------------- A1: he steals sand
@uma
def _A1():
    K = {-30: dict(E=(-.52, .40), D=(.34, .96), fr=26, r=22, ag=.12)}
    for a in (6, 46): K.update({a: dict(D=(.52, 1.08), fr=34, ag=.20, ramp=6), a + 14: dict(D=(.36, .90), fr=20, ramp=6), a + 24: dict(D=(.50, .56), fr=4, ag=.02, cab=-6, ramp=7)})
    K.update({92: dict(r=60, D=(.34, .86), fr=10, ramp=7), 100: dict(r=128, D=(.30, .80), ag=.14, ramp=6), 106: dict(D=(.78, -.30), E=(-.5, .2), ag=-.02, fr=-6, ramp=5), 122: dict(D=(.66, .30), r=70), 134: dict(r=40, D=(.5, .7))})
    h = maq((-.52, 1.25, .13), K, [(-30, 'esperto'), (28, 'esperto'), (48, 'foco'), (70, 'esperto'), (108, 'sorri')], -30, 150, frente=mao_balde('D', 1.1, cheio_=lambda q: 1. if 20 < q < 48 or 62 < q < 107 else .35 if q < 107 else 0., ang=fx((0, -8), (12, -30), (24, 0), (46, -8), (54, -30), (64, 0), (100, 0), (106, 80), (114, 118), (124, 20))), olhar=[(-30, (0, .6, .1)), (30, (1.1, 0, 1.)), (46, (0, .6, .1)), (70, (1.1, 0, 1.)), (96, (1, 5, 2.5)), (126, (1.1, 0, 1.))])
    g = Ator('guria', [(-30, (.92, 1.72, .13))], {-30: dict(E=(-.40, .52, .0), D=(.40, .52, .0), r=-34, cab=4), 74: dict(E=(-.10, .30, -.42), D=(.10, .34, -.46), r=-30), 108: dict(r=-60, E=(-.5, .2), D=(.5, .2), cab=-4), 128: dict(r=-10, E=(-.42, .52, 0), D=(.42, .52, 0), inc=3)}, [(-30, 'bravo'), (108, 'susto'), (127, 'furia')], -30, 150, U=.50, sem=7, tras=marias, olhar=[(-30, (-.6, .6, 1.2)), (107, (1.4, 3.5, 2.8)), (124, None)]); return [h, g]
def A1(Q, q):
    al = tuple(plano.pt_A((-2.3, .9, 2.45))); areia_voa(Q, q, (-.10, 1.5, 1.75), al, 104, 114, 24, 40, 1.0, .34, .019, 3); ordena(Q, q, list(_A1()))
    if 100 < q: areia_voa(Q, q, (.05, 1.35, 1.6), (.3, 2.6, 1.9), 104, 111, 9, 14, .2, .10, .022, 5)
    vapor_t(Q, q, tuple(plano.pt_A((-.55, 0, 3.1))), -60, 150, .35, (-.3, 0, 1.2), ('#9AA4D8', '#C4CCF0', '#E8ECFF'), 5, 40, .55)
# ---------------------------------------------------------------- B1: the sand comes out
@uma
def _B1():
    K = {120: dict(E=(-.70, -.10), D=(.70, -.10), r=8)}; [K.update({a: dict(E=(-.78, -.42 if i % 2 else .02), D=(.78, .02 if i % 2 else -.42), inc=5 if i % 2 else -5, ramp=5)}) for i, a in enumerate(range(146, 190, 9))]
    b = dono((-.32, -2.30, .86), K, [(120, 'susto'), (144, dict(CARA_g))], 120, 201, fala=(144, 188), treme=.35)
    h = maq((1.04, -2.85, .92), {120: dict(E=(-.48, .80), D=(.48, .84), r=-34), 156: dict(E=(-.74, .16), D=(.74, .16), inc=3, cab=6), 180: dict(E=(-.5, .8))}, [(120, 'sorri'), (154, dict(o='meio', b='linha', s=(-.05, -8)))], 120, 201, frente=mao_balde('D', 1.05, cheio_=lambda q: 0.), olhar=[(120, (-.3, -2.3, 2.1))]); return [b, h]
CARA_g = dict(o='anel', b='grito', s=(.035, 22), pu=.026, bk=1.25)
def B1(Q, q): ordena(Q, q, list(_B1())); areia_voa(Q, q, (-.32, -1.9, 2.5), (-.32, -2.2, 1.7), 131, 186, 9, 9, .10, .42, .015, 2); poeira(Q, q, (-.3, -3.1, 1.0), 1.1, 144, 14, vida=26, cor=('#D8B070', '#F0D8A0', '#FFF4D8'), alfa=.6)
# ---------------------------------------------------------------- C1: two trains, one job
@uma
def _C1():
    b = dono((4.75, 2.1, -.45), {180: dict(E=(-.46, .60), D=(.46, .60), r=90, cab=0), 204: dict(E=(-.84, .06), ramp=7), 222: dict(E=(-.46, .62)), 228: dict(D=(.84, .06), ramp=7), 250: dict(D=(.52, -.62), r=80, ramp=7), 276: dict(D=(.46, .66), r=90), 284: dict(E=(-.70, .22), ramp=5), 300: dict(E=(-.74, .08), inc=-3), 312: dict(D=(.74, .10))}, [(180, 'orgulho'), (204, 'fala'), (278, 'ordem'), (302, 'esperto')], 180, 336, frente=demissao('E', lambda q: q >= 283), sem=4)
    h = maq((4.3, .92, -.45), {180: dict(E=(-.46, .8), D=(.46, .82), r=78), 286: dict(r=70, E=(-.62, .3), cab=-5), 306: dict(E=(-.46, .8))}, [(180, 'sorri'), (286, 'duvida'), (308, 'esperto')], 180, 336, frente=mao_balde('D', 1.0), olhar=[(180, None), (290, (4.7, 1.8, 1.2)), (312, None)])
    r = Ator('riv', [(180, (4.3, 3.30, -.45))], {180: dict(E=(-.08, .34, -.36), D=(.10, .36, -.40), r=100), 240: dict(D=(.30, -.02), cab=5), 262: dict(D=(.10, .36, -.40)), 290: dict(D=(.80, .2), r=84), 312: dict(D=(.12, .36, -.40))}, [(180, 'orgulho'), (240, 'esperto'), (290, RI)], 180, 336, U=.62, sem=9); return [b, h, r]
def C1(Q, q):
    for p, sd in (((2.6, 0, 3.62), 1), ((2.6, 4.2, 3.4), 2)): vapor_t(Q, q, p, 100, 340, .55, (-.6, .2, 1.8), passo=4, seed=sd)
    ordena(Q, q, list(_C1()))
# ---------------------------------------------------------------- D1: mirrors
RD = (.35, -1.0, .74)
def _esf(q): return (RD[0] + .16 + .36 * math.cos(q * .46), RD[1] - .05, RD[2] + .16 + .34 * math.sin(q * .46))
@uma
def _D1():
    r = Ator('riv', [(300, (1.22, -1.66, -.45))], {300: dict(E=(-.6, .2), D=(.46, .60, .0), wE=1, r=-48, fr=6), 396: dict(wE=0, E=(-.62, .30), r=-10, D=(.30, -.05), fr=0, ramp=7), 420: dict(E=(-.72, -.50), D=(.72, -.50)), 440: dict(E=(-.66, -.40), D=(.66, -.40))}, [(300, 'foco'), (340, 'sorri'), (394, 'orgulho'), (418, RI)], 300, 456, U=.62, sem=9, liE=_esf, frente=pano('E'), olhar=[(300, _esf), (398, None)]); T = [r]
    for i, (n_, x, y, q_) in enumerate((('viz2', -.72, -2.15, 404), ('viz1', -1.20, -1.75, 410), ('viz6', 2.02, -2.30, 407), ('viz7', 1.98, -1.5, 414))):
        K = {300: dict(E=(-.44, .9), D=(.44, .9), r=30 if x < 0 else -30)}; [K.update({a: dict(D=(.66, -.62 if j % 2 else -.30), E=(-.5, .3), pula=.12 if j % 2 else 0, ramp=5)}) for j, a in enumerate(range(q_, 456, 7))]
        T.append(Ator(n_, [(300, (x, y, -.45))], K, [(300, 'uau' if i % 2 else 'sorri'), (q_, RI)], 300, 456, U=.58, sem=i * 3 + 2, frente=mao_notas('D', .85), olhar=[(300, (.4, -1.2, .8)), (q_ + 6, None)]))
    return T
def D1(Q, q):
    ordena(Q, q, list(_D1())); [brilho_m(Q, q, (RD[0] + dx, -.92, RD[2] + dz), a, a + 15, .62) for dx, dz, a in ((-.40, .42, 352), (.44, .36, 374), (-.30, -.42, 388), (.10, .62, 400), (-1.95, .4, 364), (-1.4, -.3, 396))]
# ---------------------------------------------------------------- E1: the strange hump
def _hz(q): t = min(1., max(0., (plano.BUM - q) / 26.)); return .95 * t ** 1.6
@uma
def _E1():
    K = {420: dict(E=(-.4, .5), D=(.5, -.2), wD=1, wE=1, r=78, fr=4), 486: dict(wD=0, wE=0, D=(.70, .25), E=(-.52, .30), ag=.18, ramp=4)}
    for i, a in enumerate(range(496, 526, 6)): K[a] = dict(D=((.76, .34) if i % 2 else (.62, -.42)), fr=10 if i % 2 else 0, ramp=4)
    K.update({528: dict(r=6, D=(.0, .42, .20), E=(-.50, .52), fr=0, ag=0, wD=0, ramp=6), 552: dict(cab=7)})
    h = maq((.36, -.02, 2.45), K, [(420, 'foco'), (486, 'sorri'), (496, 'foco'), (527, dict(o='lido', b='bico', s=(-.04, -6, -.07, -4)))], 420, 579, U=.60, liE=lambda q: (.92, -.22, 2.80 + _hz(q)), liD=lambda q: (.95, .20, 2.95 + _hz(q)), frente=chave_b('D', fx((490, -10), (496, 60), (502, 100), (508, 60), (514, 100), (520, 60), (526, 20)), 1., lambda q: 489 <= q < 527), olhar=[(420, (1.4, 0, 3.)), (528, None)])
    b = dono((2.12, -1.75, .92), {420: dict(E=(-.42, .52, 0), D=(.42, .52, 0), r=-64, cab=-8), 486: dict(pula=.0, ag=.10, ramp=4), 508: dict(D=(.30, -.10), E=(-.42, .5), r=-50), 536: dict(E=(-.80, .16), D=(.80, .16), inc=-4, r=-30)}, [(420, 'duvida'), (484, 'susto'), (504, 'confuso'), (538, 'bravo')], 420, 579, olhar=[(420, (.6, 0, 3.6)), (540, None), (552, (.6, 0, 3.6))]); return [h, b]
def E1(Q, q):
    ordena(Q, q, list(_E1())); poeira(Q, q, (1.42, -.4, 2.42), .8, plano.BUM, 10, vida=22, cor=('#C8BCB4', '#EDE4DA', '#FFFFFF'), alfa=.6); [faiscas(Q, q, (.96, -.36, 2.55), a, a + 1, 7, a, (1., 2.6)) for a in (502, 514)]
    vapor_t(Q, q, (-1.12, .12, 3.0), 380, 580, .35, (-.4, .1, 1.3), passo=6)
# ---------------------------------------------------------------- F1: he buys a seat
@uma
def _F1():
    K = {555: dict(E=(-.12, .40, -.50), D=(.62, .20), r=60, fr=8)}; [K.update({a: dict(fr=16 if i % 2 else -6, cab=-8 if i % 2 else 6, ramp=5)}) for i, a in enumerate(range(572, 690, 9))]
    K[632] = dict(D=(.84, .08), E=(-.30, .50), r=-6, ramp=7); K[664] = dict(D=(.84, -.05), E=(-.62, .20), r=-10, ramp=7)
    b = dono(lambda q: plano.boss_F(q), K, [(555, RI), (600, dict(o='feliz', b='grito', s=(-.05, -8), bk=1.1)), (634, RI)], 555, 694, frente=bilhete('D', lambda q: q >= 630), olhar=[(555, None), (656, (-1., -2.6, 2.))])
    h = maq((-1.12, -1.62, .92), {555: dict(E=(-.46, .8), D=(.46, .84), r=56), 640: dict(E=(-.66, .24), r=40, cab=6), 662: dict(E=(-.46, .8))}, [(555, 'calmo'), (606, 'esperto')], 555, 694, frente=mao_balde('D', 1.05), olhar=[(555, lambda q: (*plano.boss_F(q)[:2], 2.4))]); return [b, h]
def F1(Q, q): ordena(Q, q, list(_F1())); vapor_t(Q, q, (.2, -.9, .5), 672, 694, .5, (-1.5, -.4, .6), passo=2, vida=26, adianta=0)
# ---------------------------------------------------------------- G1: three miles
@uma
def _G1(): return maq((0, 0, 0), {670: dict(E=(-.5, .7), D=(.5, .6), r=96, inc=-6), 712: dict(E=(-.72, -.10), cab=-6)}, [(670, 'foco')], 670, 758, base=em(plano.pos_G, (-2.35, -.55, CABZ)), sombra=0)
def G1(Q, q):
    vapor_t(Q, q, lambda k: plano.longe_P(k, 3. * plano.S_P, 14.), 600, 760, 3.2, (0, -5., 7.), passo=3, vida=60, alfa=.95, seed=3)
    if 706 <= q < 746: (lambda p, k: Q.pinta(lambda c: (c.save(), c.translate(float(np.clip(p[0], 330, 740)), float(p[1])), c.scale(k, k), letra(c, '3 MILES', 0, 0, 124, '#FFD23E'), c.restore())))(proj(q, plano.longe_P(q, -4, 30.))[0], salta(q - 708, .8, .38, .6) if q >= 708 else 0.)
    vapor_t(Q, q, lambda k: tuple(no_t(plano.pos_G(k), CHAM)), 620, 760, .85, (-2.2, .5, 1.9), passo=3, seed=5); _G1().desenha(Q, q)
# ---------------------------------------------------------------- H1: a million grasshoppers
_GH = [(0., -BIT, 757, .30, 1)] + [(-(.8 + .42 * i + (i * 7 % 5) * .13), (-BIT, BIT, -.3, .35, -1.25, 1.2)[i % 6], 770 + round(i * 2.0), .22 + .02 * (i % 3), 1 if i % 3 else -1) for i in range(17)]
def H1(Q, q):
    for i, (dx, y, a, U, l) in sorted(enumerate(_GH), key=lambda z: z[1][0]):
        t = q - a
        if t < -12: continue
        x = plano.XH - .20 + dx; z = plano.zs(x) + (0 if abs(abs(y) - BIT) < .05 else -.16); u = max(0., -t / 12.); P = (x - 1.6 * u, y - .5 * u, z + 1.7 * u ** 1.2 + (.10 * abs(math.sin(t * .4)) * math.exp(-t * .2) if t > 0 else 0)); gafa_w(Q, q, P, U, sem=i * 5, lado=l, pulo=u if t < 0 else 0, olha=((.1 if l > 0 else -.1, .1) if i == 0 and 764 < q < 786 else (.8 * l * (1 if i else -1), -.5 if i == 0 else 0)), cara='ok' if i or q < 788 else 'o', frente=.4)
    vapor_t(Q, q, lambda k: tuple(no_t(pose_t(plano.xH(k)), CHAM)), 700, 832, .9, (1.2, .5, 2.), passo=3, seed=2)
# ---------------------------------------------------------------- I1, I2: green soap
def _pI(x, z=.02): return lambda q: tuple(no_t(plano.pos_I(q), (x, -BIT - .02, z)))
def I1(Q, q):
    for i in range(7):      # some jump away in front
        a = 826 + i * 9; x = plano.xI(a) + 2.9 + (i % 3) * .3; t = (q - a) / 22.
        if -.6 < t < 1.1: u = max(0., t); gafa_w(Q, q, (x + 1.5 * u, -BIT - .1 - 1.0 * u, plano.zs(x) + 4 * 1.0 * u * (1 - min(u, 1))), .24, sem=i, pulo=min(1., u * 4) if t > 0 else 0, cara='o', olha=(-.6, 0), frente=.5)
    respinga(Q, q, _pI(BOG[0]), 840, 930, 1, 1, (.8, 2.2), (1.2, 2.9)); respinga(Q, q, _pI(EIX[0] - .10), 846, 936, 3 if q > 876 else 2, 2, (1.2, 3.8), (1.7, 3.0)); respinga(Q, q, _pI(EIX[1] - .10), 860, 936, 2, 3, (1.2, 3.8), (1.7, 3.0))
    if q > 884: poeira(Q, q, _pI(EIX[0], .1), .55, 884, 2, cont=(884, 940), vida=18, cor=('#C8E8A8', '#E8F8D8', '#FFFFFF'), alfa=.55, vz=.8)
@uma
def _I2():
    K = {905: dict(E=(-.5, .3), D=(.5, .3), r=74)}; [K.update({a: dict(E=(-.72, -.1 if i % 2 else .35), D=(.6, .35 if i % 2 else -.1), ramp=4)}) for i, a in enumerate(range(922, 956, 6))]; K[958] = dict(E=(-.62, .10), D=(.55, .3), r=30, fr=22, cab=6, ramp=6); K[974] = dict(E=(-.50, -.42), D=(.50, -.42), fr=6)
    return Ator('riv', [(905, (0, 0, 0))], K, [(905, 'confuso'), (924, 'grita'), (956, 'medo')], 905, 990, U=.60, sem=9, base=em(plano.pos_I, (-2.28, -.58, CABZ)), sombra=0, treme=.2, olhar=[(905, None), (944, lambda q: (.6, -1.4, -1.0))])
def I2(Q, q):
    _I2().desenha(Q, q); f = 968; [respinga(Q, q, _pI(x - .10), 900, f - 8, 5, 5 + i, (1.6, 4.8), (1.75, 2.9), tam=.055) for i, x in enumerate(EIX)]; respinga(Q, q, _pI(EIX[0] + .1), 900, f - 8, 1, 8, (1., 2.4), (.4, 1.4)); poeira(Q, q, _pI(-.6, .15), 1.0, 900, 2, cont=(900, f - 4), vida=20, cor=('#C8E8A8', '#E8F8D8', '#FFFFFF'), alfa=.5, vz=.9)
    vapor_t(Q, q, lambda k: tuple(no_t(plano.pos_I(k), CHAM)), 850, 990, .75, (-.5, .3, 2.2), passo=3, seed=2)
    if q > 960: vapor_t(Q, q, _pI(2.2, .8), 961, 978, .5, (.8, -1.2, .5), passo=2, vida=22, adianta=0)
# ---------------------------------------------------------------- J1, K1, L1: backwards
_pJ = lambda q: pose_t(plano.xJ(q), dz=.008 * math.sin(q * 1.7)); _pK = lambda q: pose_t(plano.xK(q), dz=.010 * math.sin(q * 1.9))
@uma
def _J1(): return dono((0, 0, 0), {960: dict(E=(-.46, .62), D=(.20, .20), r=-84, cab=-4), 992: dict(D=(.34, .42), cab=8), 1002: dict(r=-60, E=(-.5, .5)), 1010: dict(r=-96, E=(-.74, -.40), D=(.74, -.40), ag=.12, ramp=4), 1026: dict(E=(-.50, -.62), D=(.50, -.62), ag=0)}, [(960, 'orgulho'), (988, 'confuso'), (1004, 'susto'), (1012, 'grita')], 960, 1050, base=em(_pJ, plano.deck(.38)), sombra=0, frente=xic('D', lambda q: q < 1009), olhar=[(960, None), (990, lambda q: (-2., -1.5, .2)), (1012, None)])
def J1(Q, q):
    _J1().desenha(Q, q)
    if 1009 <= q: voa(Q, q, lambda k: tuple(no_t(_pJ(1009), plano.deck(.2, -.3)) + np.array([0, 0, 1.5])), lambda k: tuple(no_t(_pJ(1030), plano.deck(-1.6, -1.5)) + np.array([0, 0, .2])), 1009, 24, lambda c, k: OB.caneca(c, 0, 0, k * 4.2, 0, 1.), .16, .9, 500)
@uma
def _K1(): return dono((0, 0, 0), {1020: dict(E=(-.46, .5), D=(.46, .5), r=-90), 1056: dict(E=(-.80, .02), r=-78, ramp=6), 1078: dict(E=(-.44, -.46), D=(.44, -.46), r=-92, ramp=6)}, [(1020, 'medo'), (1060, 'susto')], 1020, 1114, base=em(_pK, plano.deck(.40, .50)), sombra=0, treme=.2)
@uma
def _K1m(): return maq((0, 0, 0), {1020: dict(E=(-.6, .5), D=(.5, .6), r=90)}, [(1020, 'foco')], 1020, 1114, base=em(lambda q: pose_t(plano.xOK(q)), (-2.2, -.75, CABZ)), sombra=0)
def K1(Q, q): vapor_t(Q, q, lambda k: tuple(no_t(pose_t(plano.xOK(k)), CHAM)), 980, 1114, 1.1, (-1.6, .6, 2.6), passo=3, seed=4); _K1m().desenha(Q, q); _K1().desenha(Q, q)
@uma
def _L1():
    K = {1085: dict(E=(-.40, .36), D=(.40, .36), r=-90)}; [K.update({a: dict(E=((-.86, -.30) if i % 2 else (-.40, .20)), D=((.86, -.30) if i % 2 else (.40, .20)), fr=10 if i % 2 else 0, ramp=5)}) for i, a in enumerate(range(1104, 1150, 8))]
    return dono((0, 0, 0), K, [(1085, 'susto'), (1106, CARA_g)], 1085, 1150, base=em(_pK, plano.deck(.40)), sombra=0, fala=(1107, 1137), treme=.4)
def L1(Q, q): _L1().desenha(Q, q)
# ---------------------------------------------------------------- M1: the small handle
_pM = lambda q: pose_t(plano.xM(q), dz=.012 * math.sin(q * 1.6))
@uma
def _M1():
    a = plano.ALAVQ; return maq((0, 0, 0), {1125: dict(E=(-.62, .30), D=(.38, .86), r=74, cab=0), 1150: dict(r=36, fr=10, E=(-.60, .42)), 1160: dict(cab=-9, fr=2, ramp=4), 1165: dict(cab=9, ramp=4), 1170: dict(cab=-7, ramp=4), 1175: dict(cab=2, r=60, ramp=5), 1180: dict(wE=1, ramp=6), a + 14: dict(fr=-5), 1222: dict(r=40)}, [(1125, 'foco'), (1156, 'calmo'), (1180, 'foco'), (a + 12, 'esperto'), (1222, 'sorri')], 1125, 1252, base=em(_pM, (-2.28, -.36, CABZ)), sombra=0, liE=lambda q: tuple(no_t(_pM(q), plano.knob(q)) - no_t(_pM(q), (-2.28, -.36, CABZ))), olhar=[(1125, lambda q: (1.6, -.3, 1.4)), (1148, lambda q: (.1, -1.3, -.4)), (1176, lambda q: (.6, -.3, 1.4)), (1214, None)])
def M1(Q, q):
    vapor_t(Q, q, lambda k: tuple(no_t(_pM(k), CHAM)), 1080, 1252, .8, (-2.2, .5, 1.8), passo=3, seed=6); _M1().desenha(Q, q); a = plano.ALAVQ
    p, z, f = proj(q, no_t(_pM(q), plano.knob(q))); R_ = f / z * .088
    b_, _, _ = proj(q, no_t(_pM(q), (ALAV[0], ALAV[1], ALAV[2] - .02))); d_ = (tuple(map(float, b_)), tuple(map(float, p)))
    if q < a + 60: Q.pinta(lambda c: (c.drawLine(*d_[0], *d_[1], S(R_ * .80)), c.drawLine(*d_[0], *d_[1], S(R_ * .40, '#DCE4F0')))); Q.pinta(lambda c: (c.drawPath(el(float(p[0]), float(p[1]), R_, R_), F('#FF2E2A', 1, gr((float(p[0]) - R_ * .3, float(p[1]) - R_ * .4), R_ * 1.5, ['#FFB0A0', '#FF3A30', '#B01418'], None))), c.drawPath(el(float(p[0]), float(p[1]), R_, R_), S(R_ * .30))))
# ---------------------------------------------------------------- N1: sand in front of the wheels
_pN = lambda q: pose_t(plano.xN(q), dz=.010 * math.sin(q * 1.6))
def N1(Q, q):
    a = plano.CAI_A; bico = lambda k: tuple(no_t(_pN(k), (BICO[0] - .10, -BIT - .05, .06)))
    for i in range(6):
        b = a - 8 + i * 6; x = plano.xN(b) + 1.9 + .25 * (i % 3); t = (q - b) / 20.
        if -.5 < t < 1.1: u = max(0., t); gafa_w(Q, q, (x + 1.0 * u, -BIT - .15 - 1.2 * u, plano.zs(x) + 4 * .8 * u * (1 - min(1, u))), .22, sem=i, pulo=min(1., u * 4) if t > 0 else 0, cara='o', olha=(-.6, 0), frente=.5)
    if q >= a: areia_voa(Q, q, bico, lambda k: tuple(np.array(bico(k)) + (-.35, -.30, -.05)), a, 1360, 11, 5, .13, .10, .016, 4, False); poeira(Q, q, bico, .30, a, 2, cont=(a, 1360), vida=16, cor=('#E8C688', '#F8E4B4', '#FFF6DC'), alfa=.45, vz=.6)
# ---------------------------------------------------------------- O1: slides, and holds
@uma
def _O1h(): b = plano.BATE; return maq((0, 0, 0), {1330: dict(E=(-.6, .3), D=(.5, .5), r=84), b: dict(fr=-22, E=(-.7, .0), D=(.6, .0), ramp=3), b + 12: dict(fr=14, E=(-.6, .4), D=(.5, .4)), 1424: dict(fr=18, ag=.12), 1470: dict(fr=0, ag=0, E=(-.70, -.55), r=50, ramp=6)}, [(1330, 'foco'), (b, 'susto'), (b + 14, 'furia'), (1470, 'uau')], 1330, 1508, base=em(plano.pos_O, (-2.25, -.50, CABZ)), sombra=0, treme=.15)
@uma
def _O1b(): b = plano.BATE; return dono(lambda q: plano.boss_O(q), {1330: dict(E=(-.70, -.45), D=(.70, -.45), r=-90), b: dict(E=(-.80, -.6), D=(.80, -.6), inc=0, ramp=3), b + 4: dict(inc=-150, r=-40, ramp=9), b + 15: dict(inc=0, r=0, ramp=6), b + 19: dict(E=(-.80, .02), D=(.80, .02), ag=.10, ramp=4), 1472: dict(cab=5)}, [(1330, 'grita'), (b, 'susto'), (b + 20, dict(o='anel', b='onda', s=(-.03, -20), pu=.016)), (1474, dict(o='anel', b='linha', s=(-.05, -8), pu=.028))], 1330, 1508, pes='livre', anda=False, sombra=0, U=.60)
def O1(Q, q):
    b = plano.BATE; vapor_t(Q, q, lambda k: tuple(no_t(plano.pos_O(k), CHAM)), 1290, 1508, .85, (-1.2, .5, 2.2), passo=3, seed=7); _O1h().desenha(Q, q); _O1b().desenha(Q, q, frente=.9 if q > b + 6 else 0.)
    pf = no_t(plano.pos_O(q), (FRENTE, -.6, 1.0))
    if 0 <= q - b < 10: p, z, f = proj(q, pf); Q.estrela(float(p[0]), float(p[1]), 420 * (1 - (q - b) / 10.), '#FFF2B0', 1., (q - b) * 14, 9, .05)
    roda = lambda x: (lambda k: tuple(no_t(plano.pos_O(k), (x, -BIT - .06, .04)))); [faiscas(Q, q, roda(x), b, 1462, 4 if q < 1440 else 2, i, (1.4, 3.8), (.15, 1.3), tam=.026) for i, x in enumerate((*EIX, *BOG))]
    [poeira(Q, q, roda(x), .6, b, 2, cont=(b, 1466), vida=22, cor=('#E8C688', '#F8E4B4', '#FFF6DC'), alfa=.55, vz=.8, seed=i) for i, x in enumerate((BICO[0], EIX[1]))]; areia_voa(Q, q, roda(BICO[0] - .1), lambda k: tuple(np.array(roda(BICO[0] - .1)(k)) + (.5, -.4, 0)), 1342, 1508, 12, 3, .2, .16, .022, 6, False)
# ---------------------------------------------------------------- P1: over the top
_pP = lambda q: pose_v(plano.xP(q))
@uma
def _P1():
    h = maq((0, 0, 0), {1480: dict(E=(-.74, -.50), D=(.5, .5), r=60), **{a: dict(E=(-.74, -.62 if i % 2 else -.30), ramp=5) for i, a in enumerate(range(1500, 1576, 8))}}, [(1480, RI)], 1480, 1576, base=em(_pP, (-2.2, -.62, CABZ)), sombra=0)
    b = dono((0, 0, 0), {1480: dict(E=(-.80, .0), D=(.80, .0), r=40), 1524: dict(E=(-.74, -.62), D=(.74, -.62), ramp=6), **{a: dict(E=(-.74, -.70 if i % 2 else -.42), D=(.74, -.42 if i % 2 else -.70), ramp=5) for i, a in enumerate(range(1532, 1576, 8))}}, [(1480, 'medo'), (1520, 'uau'), (1536, RI)], 1480, 1576, base=em(_pP, (1.42, -.56, 2.02)), pes='livre', sombra=0, U=.60)
    r = Ator('riv', [(1480, (0, 0, 0))], {1480: dict(E=(-.72, -.55), D=(.6, -.3), r=50)}, [(1480, RI)], 1480, 1576, U=.60, sem=9, base=em(lambda q: pose_v(plano.xP(q) + plano.LIGA), (-2.25, -.6, CABZ)), sombra=0); return h, b, r
def P1(Q, q):
    h, b, r = _P1(); vapor_t(Q, q, lambda k: tuple(no_t(_pP(k), CHAM)), 1440, 1576, 1.0, (-1.8, .8, 2.4), ('#E0A8B8', '#FFD8D0', '#FFF4E4'), passo=3, seed=8); h.desenha(Q, q); b.desenha(Q, q, frente=.6); r.desenha(Q, q); vapor_t(Q, q, lambda k: tuple(no_t(pose_v(plano.xP(k) + plano.LIGA), (2.6, 0, 3.4))), 1440, 1576, 1.0, (-1.8, .8, 2.4), ('#E0A8B8', '#FFD8D0', '#FFF4E4'), passo=3, seed=9)
# ---------------------------------------------------------------- Q1: shoes on ice
def Q1(Q, q):
    xw = plano.xQ(q); C0 = np.array([xw, -BIT - .10, plano.zs(xw) + RM + plano.HQ]); p0, z, f = proj(q, C0); k = f / z; an = plano.aQ(q); g = plano.GRAO; esc = q < g + 4; n = 9; L = []
    for i in range(n):
        a = an + i * 2 * math.pi / n; w = C0 + (RM + .175) * np.array([math.sin(a), 0, math.cos(a)]); p, _, _ = proj(q, w); L.append((float(p[0]), float(p[1]), math.degrees(a) + 180, i))
    def fn(c):
        for x, y, r_, i in L: c.save(); c.translate(x, y); c.rotate(r_); tenis(c, k * .40, (('#FF9A6A', '#F2602E', '#B03A14'), ('#8AC8FF', '#3E8AE0', '#1E5AA8'), ('#FFE07A', '#FFB82E', '#C87A12'))[i % 3]); c.restore()
        r_ = k * .30; c.save(); c.translate(float(p0[0]) + (3 * math.sin(q * 2.1) if esc else 0), float(p0[1])); c.rotate(5 * math.sin(q * 1.4) if esc else 8 * lisa((q - 1670) / 12.)); d = el(0, 0, r_, r_); c.drawPath(d, F('#FFC04A', 1, gr((-r_ * .3, -r_ * .4), r_ * 1.6, ['#FFEFB0', '#FFC04A', '#D8842A'], None))); c.drawPath(d, S(r_ * .16)); cara_p(c, r_ * .82, 'medo' if esc else 'duro' if q < 1678 else 'sorri', (.8 if not esc else math.sin(q * .5), .2), q); c.restore()
    Q.pinta(fn)
    if q < g + 6: ch = (xw, -BIT - .12, plano.zs(xw) + .06); respinga(Q, q, ch, 1540, g + 2, 3, 4, (1.2, 3.4), (2.2, 3.0), 6., 16, .026, ('#E8F8FF', '#BFE8FF', '#FFFFFF'), '#5AA0C8'); poeira(Q, q, ch, .5, 1540, 2, cont=(1540, g), vida=16, cor=('#CFEAF8', '#EAF8FF', '#FFFFFF'), alfa=.5, vz=.5)
    if q >= g: areia_voa(Q, q, (.74, -BIT - .05, plano.zs(.74) + .10), (1.25, -1.0, plano.zs(1.2) + .02), g, 1706, 12, 4, .16, .16, .018, 3, False)
# ---------------------------------------------------------------- R1: a sandbox
@uma
def _R1():
    a = plano.POPA; h = maq((.44, -1.66, .92), {1675: dict(E=(-.46, .8), D=(.46, .8), r=10), 1712: dict(D=(.62, -.50), r=34, ramp=7), 1764: dict(D=(.60, -.30), E=(-.60, .3), cab=5), 1782: dict(E=(-.42, .55, 0), D=(.42, .55, 0), r=20)}, [(1675, 'sorri'), (1712, 'sorri'), (1766, RI)], 1675, 1820, olhar=[(1675, None), (1716, (1.4, 0, 3.0)), (1730, None), (1762, (1.4, 0, 3.4))], U=.60)
    K = {1675: dict(E=(-.40, .4), D=(.40, .4), r=0), a: dict(E=(-.60, -.60), D=(.60, -.60), ramp=4)}; [K.update({b: dict(E=(-.62, -.66 if i % 2 else -.36), D=(.62, -.36 if i % 2 else -.66), inc=5 if i % 2 else -5, ramp=6)}) for i, b in enumerate(range(a + 14, 1820, 10))]
    g = Ator('guria', [(1675, (0, 0, 0))], K, [(1675, 'sorri'), (a, RI)], 1675, 1820, U=.52, sem=7, tras=marias, base=lambda q: (HUMP[0], .02, HUMP[2] + .10 + plano.sobe_R(q)), sombra=0, frente=mao_balde('D', .95, ang=lambda q: 0.)); return h, g
def R1(Q, q):
    h, g = _R1(); a = plano.POPA
    if q >= a - 2: g.desenha(Q, q)
    areia_voa(Q, q, (HUMP[0], -.1, HUMP[2] + .62), lambda k: (HUMP[0] + 1.1 * math.sin(k * 2.3), -.8, HUMP[2] - .2), a - 1, a + 5, 18, 14, .85, .30, .017, 4, False); h.desenha(Q, q); vapor_t(Q, q, (-1.12, .12, 3.0), 1600, 1820, .35, (-.4, .1, 1.3), ('#E0A8B8', '#FFD8D0', '#FFF4E4'), passo=6)
# ---------------------------------------------------------------- S1: three thieves
def _cava(q0, q1, passo, f, r, vira=1):
    K = {q0: dict(E=(-.40, .55), D=(.40, .92), r=r, fr=20, ag=.10)}
    for a in range(q0 + 8 + f, 1908, passo): K.update({a: dict(D=(.50, 1.06), fr=32, ag=.18, ramp=6), a + 13: dict(D=(.44, .52), fr=4, ag=.02, ramp=7)})
    K[plano.LUZ_S] = dict(E=(-.62, -.30), D=(.52, .20), r=20 * vira, fr=-4, ag=0, ramp=4); K[plano.LUZ_S + 16] = dict(E=(-.48, .62), D=(.48, .66), r=16 * vira, fr=0); return K
SOR = dict(o='anel', b='dentes', s=(-.05, -16), pu=.024)
@uma
def _S1():
    l = plano.LUZ_S; ch = lambda f: (lambda q: 1. if q > 1850 else .5); T = [maq((-1.02, 1.42, .13), _cava(1790, NQ, 34, 0, 26), [(1790, 'esperto'), (l, 'susto'), (l + 14, SOR)], 1790, NQ, frente=mao_balde('D', 1.1, cheio_=ch(0)), olhar=[(1790, (-.4, .8, .1)), (l, (1.2, -.3, 1.0))], U=.61)]
    T.append(Ator('riv', [(1790, (1.06, 1.55, .13))], _cava(1790, NQ, 34, 12, -30, -1), [(1790, 'foco'), (l, 'susto'), (l + 16, SOR)], 1790, NQ, U=.61, sem=9, frente=mao_balde('E', 1.1, cheio_=ch(0)), olhar=[(1790, (.4, .8, .1)), (l, (1.2, -.3, 1.0))]))
    K = {1790: dict(E=(-.30, .50, -.62), D=(.30, .50, -.62), r=0, fr=20, ag=.12)}
    for a in range(1806, 1900, 30): K.update({a: dict(E=(-.30, .52, -.95), D=(.30, .52, -.95), fr=34, ag=.24, ramp=7), a + 15: dict(E=(-.30, .52, -.50), D=(.30, .52, -.50), fr=4, ag=.03, cab=-5, ramp=7)})
    K[l] = dict(E=(-.30, .52, -.36), D=(.30, .52, -.36), fr=-6, r=14, ag=0, ramp=4); T.append(dono((.02, 1.12, .12), K, [(1790, 'foco'), (1846, RI), (1890, 'esperto'), (l, 'susto'), (l + 12, SOR)], 1790, NQ, frente=chapeu_areia(lambda q: .25 if q < 1822 else .7 if q < 1852 else 1.), semchapeu=lambda q: True, olhar=[(1790, (0, .4, .1)), (l, (1.2, -.3, 1.0))], U=.62))
    T.append(Ator('guria', [(1790, (2.9, -.55)), (1896, (2.9, -.55)), (1924, (.93, -.22))], {1790: dict(E=(-.4, .9), D=(.4, .9), r=-60), 1916: dict(D=(.44, .54, -.10), r=-140, ramp=6), 1942: dict(E=(-.46, .62), D=(.44, .54, -.10), cab=5, r=-18, ramp=7)}, [(1790, 'bravo'), (1942, 'esperto')], 1790, NQ, U=.50, sem=7, tras=marias, frente=lanterna_m('E'), olhar=[(1790, (0, 1.2, 1.1)), (1940, None)])); return T
def S1(Q, q):
    l = plano.LUZ_S; T = _S1()
    if q >= l: k = min(1., (q - l) / 3.); [cone_luz(Q, q, P, r, '#FFF0B8', .50 * k) for P, r in (((.02, 1.25, 1.05), 1.7),)]
    ordena(Q, q, list(T)); [areia_voa(Q, q, (x, y - .1, .9), (x, y - .2, .25), a, a + 8, 9, 3, .05, .12, .022, i, False) for i, (x, y, f) in enumerate(((-.75, 1.4, 0), (.8, 1.5, 12), (.02, .9, 2))) for a in range(1822 + f, 1900, 34)]
    vapor_t(Q, q, tuple(plano.pt_A((-.55, 0, 3.1))), 1740, NQ, .35, (-.3, 0, 1.2), ('#9AA4D8', '#C4CCF0', '#E8ECFF'), 5, 40, .55)
