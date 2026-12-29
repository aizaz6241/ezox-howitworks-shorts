# cena2d.py : the hiker whose compass points at a cow, one function per scene
from vaca2d import *
NQ = plano.NQ; lisa = plano.lisa
def fx(*K):
    """number that follows keys (frame, value) smoothly"""
    def f(q):
        if q <= K[0][0]: return K[0][1]
        for (a, x), (b, y) in zip(K, K[1:]):
            if q <= b: return x + (y - x) * lisa((q - a) / float(b - a))
        return K[-1][1]
    return f
def L_(Q, q, P, **k): P = tuple(P); return (P, lambda: vaca(Q, q, P, **k))
def grade(q, L): return L((q))
# ---------------------------------------------------------------- A1: the compass points at the cow
CA = (-1.02, 1.30, 0.)
_ca = fx((0, 0.), (40, .05), (96, .08), (108, .36), (140, .36))
@uma
def _A1(): return mim([(-30, (.62, .92))], {-30: dict(E=(-.44, .78), D=(.26, .52), r=-14, cab=6), 14: dict(cab=9, inc=2), 36: dict(D=(.22, .44), r=-26, cab=2, ramp=6), 58: dict(D=(.28, .54), r=-6, cab=-4), 92: dict(r=-30, cab=0), 108: dict(r=-6, inc=7, cab=10, D=(.34, .56), E=(-.56, .2), ramp=4), 122: dict(inc=5)}, [(-30, 'confuso'), (34, 'duvida'), (56, 'cansado'), (90, 'duvida'), (107, dict(o='xis', b='onda', s=(.02, 10)))], -30, 136, alvo=(-.12, 1.3, 1.2), r=.36, lado='D', olhar=[(-30, (.2, .6, 1.2)), (32, (-.2, 1.3, 1.3)), (56, None), (90, (-.2, 1.3, 1.3)), (106, None)])
def A1(Q, q): lb = lisa((q - 106) / 7.); ordena(Q, q, [L_(Q, q, CA, anda=0, cab=(_ca(q), -.06 * lb + .03 * math.sin(q * .1)), ang=-6 * lb + 5 * math.sin(q * .06), ling=lb * (.7 + .3 * math.sin(q * .5)), mast=1. if q < 100 else 0., g=(.75, .05), olho_='anel', s=(-.03, -6), sem=1), _A1()])
# ---------------------------------------------------------------- B1: the last bus home
@uma
def _B1(): return mim(plano.anda_B, {117: dict(E=(-.46, .84), D=(.30, .50), r=0, cab=6, inc=4), 160: dict(cab=-6, inc=0), 214: dict(D=(.34, .38), cab=-3, ramp=7)}, [(117, 'cansado'), (152, 'triste'), (206, 'sorri'), (232, 'foco')], 117, 259, alvo=lambda q: tuple(np.array(plano.vaca_B(q)) + (0, 0, 1.3)), r=.38, olhar=[(117, None), (212, lambda q: (plano.anda_B(q)[0] + .2, plano.anda_B(q)[1] - .5, 1.1))])
_fB = fase(plano.vaca_B)
def bus_ic(c):
    """little red bus for the thought cloud"""
    g = ret(-.62, -.36, .62, .24, .10); c.drawPath(g, S(.10)); c.drawPath(g, F('#E8402E', 1, gl((0, -.36), (0, .24), ['#FF8A72', '#E8402E', '#B02418'], None))); c.drawPath(ret(-.60, -.04, .60, .04), F('#FFF1D2')); [(c.drawPath(z, F('#BFE8FF')), c.drawPath(z, S(.04))) for i in range(4) for z in (ret(-.54 + i * .275, -.28, -.32 + i * .275, -.08, .03),)]; [(c.drawPath(el(x, .26, .13, .13), F('#2E2834')), c.drawPath(el(x, .26, .055, .055), F('#D8DEE8'))) for x in (-.34, .34)]
def B1(Q, q):
    ordena(Q, q, [L_(Q, q, plano.vaca_B(q), modo='frente', f=_fB(q), mast=1., olho_='lido', cab=(.03 * math.sin(q * .12), 0)), _B1()]); balao(Q, q, (300, 400), 205, 160, 236, lambda c: bus_ic(c), (float(proj(q, np.array(plano.anda_B(q)) + (-.1, 0, 1.85))[0][0]), float(proj(q, np.array(plano.anda_B(q)) + (-.1, 0, 1.85))[0][1])))
# ---------------------------------------------------------------- C1: straight ahead, into the cow
VC = (.0, 3.35, 0.)
def C1(Q, q):
    b = plano.BATE_C; h = quica(q - b, .5, .5, .16) if q >= b else 0.; k = 1 + (.10 * math.exp(-(q - b) * .16) * math.cos((q - b) * .7) if q >= b else 0); vaca(Q, q, VC, modo='frente', anda=0, kx=k, mast=1. if q < b - 6 else 0., olho_='anel', g=(0, .35), s=(-.03 - .03 * h, -8), cab=(0, .02 * math.sin(q * .1) - .05 * h))
    y = 1130 + 10 * math.sin(q * .42) + (60 * math.exp(-(q - b) * .14) * math.sin((q - b) * .8) if q >= b else 0); bus_tela(Q, q, 540 + 6 * math.sin(q * .21), y, 150, tuple(np.array(VC) + (0, 0, 1.2)), extra=10 * math.sin(q * .31) * math.exp(-max(0, q - 262) * .05) + (34 * math.exp(-(q - b) * .10) * math.sin((q - b) * .9) if q >= b else 0), ang=3 * math.sin(q * .19))
    if b <= q < b + 12: Q.estrela(540, 800, 520 * (1 - (q - b) / 12.), '#FFF2B0', 1., q * 12, 9, .05)
def quica(t, amp=.35, w=.42, z=.13): return 1 - math.exp(-t * z) * math.cos(t * w) if t >= 0 else 0.
# ---------------------------------------------------------------- D1: all the way round her
@uma
def _D1(): return mim(plano.anda_D, {337: dict(E=(-.46, .84), D=(.40, .52), r=80), 340: dict(r=40, ramp=8), 352: dict(r=90, ramp=10), 384: dict(r=150, ramp=10), 394: dict(r=-30, D=(.10, .56), ramp=8), 404: dict(cab=8, D=(.14, .50)), 418: dict(inc=-4, cab=-4)}, [(337, 'foco'), (380, 'esperto'), (404, 'susto'), (422, 'bravo')], 337, 447, alvo=lambda q: (.0, 1.45, 1.1), r=.38, giro=fx((337, 0), (388, 0), (394, 150), (400, 150), (412, 0)), olhar=[(337, None), (398, lambda q: (plano.anda_D(q)[0] - .3, plano.anda_D(q)[1] - .4, 1.15)), (416, None)])
def D1(Q, q):
    a = 360; b = 384; m = 'lado' if q < a or q >= b else 'frente'; ld = -1 if q < a else 1; k = min(1., .35 + abs(q - a) / 6., .35 + abs(q - b) / 6.); x = proj(q, np.array(plano.anda_D(q)) + (0, 0, 1.))[0][0] - proj(q, (0, 1.45, 1.))[0][0]
    P = plano.VD_ if m == 'frente' else (plano.VD_[0] - .22 * ld, plano.VD_[1]); ordena(Q, q, [L_(Q, q, (*P, 0.), modo=m, lado=ld, kx=k, anda=0, g=((float(np.clip(x / 260, -.8, .8)) if m == 'frente' else .7), .1), mast=1., olho_='anel' if q > 404 else 'lido', cab=(-.10 if m == 'lado' else 0, 0)), _D1()])
# ---------------------------------------------------------------- E1: shake it, kiss it, turn it upside down
@uma
def _E1():
    K = {429: dict(E=(-.40, .62), D=(.14, .54), r=6, cab=6)}
    for i, a in enumerate(range(446, 466, 3)): K[a] = dict(D=((.34, .04) if i % 2 else (.0, .46)), cab=(-6 if i % 2 else 6), ramp=3)
    K.update({468: dict(D=(.06, -.04), cab=4, ramp=5), 474: dict(D=(.03, -.20), inc=5, ramp=4), 484: dict(D=(.14, .54), inc=0, ramp=5), 496: dict(D=(.16, .54), E=(-.02, .60), ramp=5), 520: dict(cab=-8), 534: dict(E=(-.42, .8), D=(.14, .56), cab=0, r=0, ramp=6), 548: dict(cab=4)})
    return mim([(429, (.26, .92))], K, [(429, 'bravo'), (446, 'furia'), (467, dict(o='fecho', b='bico', s=(-.03, -10))), (484, 'sorri'), (498, 'foco'), (518, 'confuso'), (531, dict(o='meio', b='falo', s=(.0, -4))), (564, dict(o='meio', b='linha', s=(.01, -4)))], 429, 576, alvo=lambda q: (-.9, 1.25, 1.25), r=.40, vira=fx((494, 0), (508, 180), (900, 180)), giro=lambda q: 26 * math.sin(q * 1.3) * (446 <= q < 470), fala=(534, 562), olhar=[(429, (.3, .4, 1.15)), (512, (-.5, 1.2, 1.3)), (531, None)])
_xE = fx((429, -2.75), (506, -2.65), (532, -1.32), (576, -1.22)); _fE = fase(lambda q: (_xE(q), 1.35, 0))
def E1(Q, q):
    ordena(Q, q, [L_(Q, q, (_xE(q), 1.35, 0.), f=_fE(q), anda=1. if 508 < q < 534 else .0, mast=1., olho_='lido' if q > 540 else 'anel', g=(.8, .1), cab=(.10 * lisa((q - 526) / 12.), -.04)), _E1()])
    if 474 <= q < 486:
        s = _E1(); p = np.array(s.m.M) @ (np.array(mao_de(s, 'D')) + [0, -.62] + s.Hc) + s.m.p0; t = (q - 474) / 12.; Q.pinta(lambda c: (c.save(), c.translate(float(p[0]) + 60 * t, float(p[1]) - 120 * t), c.scale(90 * (1 - .3 * t), 90 * (1 - .3 * t)), c.drawPath(g_cor, S(.22)), c.drawPath(g_cor, F('#FF5A7A')), c.restore()))
g_cor = cur([(0, .42), (-.42, .02), (-.36, -.34), (-.12, -.36), (0, -.16), (.12, -.36), (.36, -.34), (.42, .02)], True, .7)
# ---------------------------------------------------------------- G1: she smells the sandwich
@uma
def _G1(): return mim(lambda q: plano.corre_G(q), {558: dict(E=(-.46, .84), D=(.46, .7), r=30), 572: dict(r=-60, ag=.10, ramp=5), 579: dict(r=92, ag=.16, fr=12, ramp=5), 588: dict(ag=0), 660: dict(cab=6)}, [(558, 'cansado'), (572, 'susto'), (584, 'foco'), (604, 'orgulho'), (640, 'sorri'), (662, 'medo')], 558, 693, olhar=[(558, None), (572, lambda q: (plano.vaca_G(q)[0] + .8, .95, 1.2)), (584, None), (660, lambda q: (plano.vaca_G(q)[0] + .8, .3, 1.2)), (676, None)])
_fG = fase(plano.vaca_G, 1.9)
def G1(Q, q):
    v = plano.vaca_G(q); g = lisa((q - 630) / 14.); ch = lisa((q - 608) / 8.) * (1 - lisa((q - 638) / 8.)); h = plano.corre_G(q)
    ordena(Q, q, [L_(Q, q, v, f=_fG(q), anda=min(1., g + .0), gal=g, nariz=ch * (.6 + .6 * math.sin(q * 1.1)), olho_='feliz' if 616 < q < 634 else 'anel', g=(.85, 0), s=(-.04 * ch - .03 * g, -8), ling=g, vento=-.06 * g, cab=(.05 * ch, -.10 * ch - .03 * g), ang=-9 * ch, mast=1. if q < 604 else 0), _G1()])
    cheiro(Q, q, (h[0] - .30, h[1], 1.82), (v[0] + 1.22, v[1], 1.02), 606, 646)
    if q > 634: poeira(Q, q, lambda k: (plano.vaca_G(k)[0] - .5, .95, .06), .42, 636, 1, cont=(636, 693), vida=16, cor=('#B8C09A', '#DDE2C8', '#FFFFFF'), vz=.5, alfa=.55)
    if 583 < q < 640: poeira(Q, q, lambda k: (plano.corre_G(k)[0] - .2, .75, .05), .26, 584, 1, cont=(584, 640), vida=13, cor=('#B8C09A', '#DDE2C8', '#FFFFFF'), vz=.4, alfa=.45, seed=3)
# ---------------------------------------------------------------- H1: the treasure hunter
VH = (.16, 1.50, 0.); BAR = (-.02, 1.05, .66)
_pH = fx((675, 0.), (752, 1.))
def _det(q): t = _pH(q); return (2.6 + (BAR[0] - 2.6) * t + .20 * math.sin(q * .22) * (q < 758), .95 + .05 * math.sin(q * .3), .06 + (BAR[2] - .06) * lisa((q - 736) / 20.) + (.03 * math.sin(q * 2.2) if 763 <= q < 803 else 0))
@uma
def _H1():
    h = mim([(675, (-1.42, 1.95))], {675: dict(E=(-.30, .55), D=(.30, .55), r=18, ag=.16, fr=10), 720: dict(ag=.04, fr=0), 764: dict(E=(-.50, .3), D=(.50, .3), cab=5), 806: dict(cab=-6)}, [(675, 'cansado'), (724, 'duvida'), (764, 'susto'), (808, 'uau')], 675, 850, olhar=[(675, None), (720, (1.2, 1., 1.3))])
    c = Ator('caca', [(675, (3.0, .74)), (752, (1.34, .72), 'freio')], {675: dict(E=(.10, .60), D=(.44, .7), r=-55, fr=12, cab=8), 763: dict(ag=.10, cab=0, ramp=3), 800: dict(E=(-.72, -.55), D=(.72, -.60), r=-8, fr=0, ag=0, ramp=5), 808: dict(pula=.16, ramp=4), 814: dict(pula=0, ag=.12, ramp=4), 822: dict(cab=5), 834: dict(cab=-4)}, [(675, 'foco'), (763, 'susto'), (782, 'uau'), (800, dict(o='anel', b='grito', s=(-.06, -8), pu=.040))], 675, 850, U=.62, sem=6, fala=(800, 836), frente=junta(fones, detector(_det, 'E', lambda q: q < 800)), olhar=[(675, lambda q: _det(q)), (776, (-.2, 1.5, .9)), (798, None)]); return [h, c]
def H1(Q, q):
    b = 763 <= q < 804; ordena(Q, q, [L_(Q, q, VH, lado=-1, anda=0, mast=0. if b else 1., olho_='anel', g=(-.85 if b else .2, .3), s=(-.05, -10) if b else None, cab=(-.12, .02), ang=(3 * math.sin(q * 1.9) if b else 0))] + _H1()); bipe(Q, q, (BAR[0], .9, .76), 1. if 763 <= q < 802 else 0., .62)
    if q >= 800: detector_chao(Q, q)
def detector_chao(Q, q):
    """the detector lies in the grass"""
    a, z, f = proj(q, (.75, .55, .05)); k = f / z * .6; t = lisa((q - 800) / 7.); Q.pinta(lambda c: (c.save(), c.translate(float(a[0]), float(a[1]) - 160 * (1 - t)), c.scale(k, k), c.rotate(-8 - 50 * (1 - t)), c.drawLine(0, 0, 1.25, -.05, S(.105)), c.drawLine(0, 0, 1.25, -.05, S(.055, '#D8DEE8')), c.drawPath(el(-.2, 0, .30, .12), S(.15)), c.drawPath(el(-.2, 0, .30, .12), S(.085, '#F6B82E')), c.restore()))
# ---------------------------------------------------------------- K1: nine scouts
VK = (-1.42, 1.55, 0.)
PK = ((.20, 2.7), (.84, 2.55), (1.48, 2.75), (.50, 3.8), (1.18, 3.9), (1.86, 3.8), (.34, 5.0), (1.02, 5.1), (1.72, 5.0))
@uma
def _K1():
    T = []
    for i, (x, y) in enumerate(PK):
        a = 836 + (i // 3) * 7 + i % 3 * 3; b = a + 84; K = {832: dict(E=(-.42, .8), D=(.14, .34), r=0, cab=8), b + 6 + i: dict(r=-28, cab=0, ramp=7)}
        for k in range(2): K[b + 12 + i * 2 + k * 12] = dict(cab=5 * (-1) ** (i + k))
        T.append(Ator('esc%d' % i, [(a, (x * 1.15, y + 6.4)), (b, (x, y), 'freio')], K, [(832, 'foco'), (b + 4 + i, ('uau', 'confuso', 'susto')[i % 3])], 832, 986, U=(.47, .44, .49)[i % 3], sem=i * 3, frente=mao_bus((VK[0] + .7, VK[1], 1.15), .42, 'D', dy=-.12), olhar=[(832, lambda q, x=x: (x, -1., .9)), (b + 4 + i, (VK[0] + .8, VK[1], 1.2))]))
    h = mim([(832, (1.62, 1.75))], {832: dict(E=(-.46, .84), D=(.46, .84), r=196), 872: dict(r=186, cab=5), 930: dict(E=(-.60, .30), D=(.60, .30), ag=.05), 960: dict(cab=-7)}, [(832, 'confuso')], 832, 986, olhar=[(832, (.4, 6., 1.2))]); return T
def K1(Q, q): ordena(Q, q, [L_(Q, q, VK, anda=0, mast=1. if q < 926 else 0, g=(.85, 0) if q < 940 else (.2, .2), olho_='anel', s=(-.03, -6) if q > 926 else None, cab=(0, -.02))] + _K1())
# ---------------------------------------------------------------- L1: the bus is gone, the sandwich is gone
_cL = fx((968, 0.), (1018, .05), (1036, .44), (1041, .46), (1050, .06), (1074, .04)); _yL = fx((968, 0.), (1018, .0), (1036, -.42), (1041, -.40), (1050, -.08), (1074, -.02))
_sL = lambda q: 1. if q >= 1041 else 0.
_mL = fx((1041, .92), (1050, .92), (1053, .72), (1056, .70), (1059, .46), (1062, .44), (1066, .10))
@uma
def _L1(): return mim([(968, (.50, 1.30)), (984, (.58, 1.50)), (1089, (.58, 1.50))], {968: dict(E=(-.5, .5), D=(.70, -.60), r=165, ramp=4), 980: dict(D=(.62, -.75), ramp=4), 988: dict(D=(.78, -.50), ramp=4), 996: dict(D=(.62, -.75), ramp=4), 1004: dict(D=(.76, -.50), ramp=4), 1018: dict(D=(.46, .90), E=(-.46, .90), ag=.12, cab=10, ramp=8), 1048: dict(r=-32, ag=0, cab=0, ramp=7), 1072: dict(E=(-.60, .10), D=(.60, .10), ramp=5)}, [(968, 'grita'), (1052, 'susto'), (1074, 'triste')], 968, 1089, sand=_sL, sx=-1, olhar=[(968, (3., 8., 1.5)), (1050, (-.6, 1.3, 1.2)), (1078, None)])
def L1(Q, q):
    c = 1036 <= q < 1062; ordena(Q, q, [L_(Q, q, (-1.24, 1.40, 0.), anda=0, cab=(_cL(q), _yL(q)), boca_=(1. if q < 1042 else .25 + .25 * abs(math.sin(q * .5))) * (1 if c else 0), mast=1. if q >= 1062 else 0., item=(lambda c_: (c_.save(), c_.translate(0, .37), c_.rotate(-6 + 5 * math.sin(q * .9)), sandu(c_, _mL(q)), c_.restore())) if 1041 <= q < 1066 else None, olho_='feliz' if q > 1066 else 'anel', g=(.8, -.3), nariz=.6 if 1010 < q < 1036 else 0., ang=-10 * lisa((q - 1020) / 14.) * (1 - lisa((q - 1042) / 9.))), _L1()])
    if 1037 <= q < 1076:
        p = (-.28, 1.25, .86); r = random.Random(3)
        for j in range(12):
            t = (q - 1051 - j * 1.4) / 16.
            if 0 <= t < 1: w = np.array(p) + [r.uniform(-.5, .5) * t, 0, .35 * t - 1.6 * t * t]; a, z, f = proj(q, w); k = f / z * r.uniform(.015, .032); cr = r.choice(('#E8A85A', '#FFD23E', '#6CC04A')); Q.pinta(lambda c_: (c_.drawPath(el(float(a[0]), float(a[1]), k, k), F(cr)), c_.drawPath(el(float(a[0]), float(a[1]), k, k), S(4))))
            else: r.random(), r.random(), r.random()
# ---------------------------------------------------------------- L2: the parade on the hill
OFF = (0., 1.62, 2.50) + tuple(3.3 + .62 * i for i in range(9))
def _pf(o): return lambda q: (-.5 + .026 * (q - 1080) - o, plano.YR, float(plano.crista(-.5 + .026 * (q - 1080) - o)) - .02)
_fL = fase(_pf(0.))
@uma
def _L2():
    T = [mim(_pf(OFF[1]), {1071: dict(E=(-.46, .84), D=(.46, .84), r=90, cab=8, inc=4)}, [(1071, 'cansado')], 1071, 1185, sand=lambda q: 1.), Ator('caca', _pf(OFF[2]), {1071: dict(E=(-.46, .5), D=(.50, .4), r=90)}, [(1071, 'feliz')], 1071, 1185, U=.62, sem=6)]
    return T + [Ator('esc%d' % i, _pf(OFF[3 + i]), {1071: dict(E=(-.44, .8), D=(.46, .30), r=90)}, [(1071, 'sorri')], 1071, 1185, U=(.47, .44, .49)[i % 3], sem=i * 3 + 1) for i in range(9)]
def L2(Q, q): ordena(Q, q, [L_(Q, q, _pf(0.)(q), f=_fL(q), g=(.6, 0), sombra=0)] + _L2())
# ---------------------------------------------------------------- M1: the farmer laughs until he cries
def _povo(q0, q1, L, e='confuso', seed=1):
    return [Ator(n, [(q0, (x, y))], {q0: dict(E=(-.44, .85), D=(.44, .85), r=-14 * x, cab=5 * (-1) ** i), q0 + 40 + i * 5: dict(cab=-5 * (-1) ** i)}, [(q0, e if i % 2 else 'neutro')], q0, q1, U=u, sem=i * 5 + seed, olhar=[(q0, (0, 1., 1.3))]) for i, (n, x, y, u) in enumerate(L)]
@uma
def _M1():
    K = {1167: dict(E=(-.44, .66), D=(.44, .66), r=0, cab=4)}; K[1182] = dict(E=(-.22, .52), D=(.22, .52), ramp=5)
    for i, a in enumerate(range(1184, 1254, 6)): K[a] = dict(inc=(-8 if i % 2 else 5), ag=(.0 if i % 2 else .16), cab=(-10 if i % 2 else 6), ramp=4)
    K[1218] = dict(K.get(1218, {}), D=(.30, -.30)); f = Ator('fazen', [(1167, (.0, 1.22))], K, [(1167, 'duvida'), (1183, 'uau'), (1190, dict(o='feliz', b='grito', s=(-.05, -10), bk=1.15))], 1167, 1254, U=.66, sem=8, fala=(1190, 1254), frente=lambda c, s, q: q > 1204 and lagrimas(c, s, q, 1204, 1260))
    h = mim([(1167, (1.10, 1.62))], {1167: dict(E=(-.46, .88), D=(.46, .88), r=-26), 1200: dict(cab=7, ag=.05)}, [(1167, 'triste'), (1196, dict(o='meio', b='linha', s=(.01, -6)))], 1167, 1254, sand=lambda q: 1., olhar=[(1167, (0, 1.2, 1.4)), (1216, None)]); return [f, h] + _povo(1167, 1254, [('caca', 1.75, 2.7, .62), ('esc0', -.75, 3.3, .47), ('esc4', .50, 3.4, .46), ('esc7', 1.10, 3.7, .46), ('esc2', -1.5, 3.9, .48)])
def M1(Q, q): ordena(Q, q, [L_(Q, q, (-1.62, 1.75, 0.), anda=0, mast=1., g=(.7, 0), olho_='lido', cab=(-.05, 0))] + _M1())
# ---------------------------------------------------------------- N1: the magnet in her stomach
VN = (.02, 1.35, 0.)
@uma
def _N1():
    f = Ator('fazen', [(1236, (1.20, 1.12))], {1236: dict(E=(-.30, .52), D=(.44, .66), r=-20, ag=.05), 1258: dict(E=(-.72, .18), r=-26, ramp=6), 1296: dict(E=(-.40, -.30), r=-10, cab=5, ramp=6), 1316: dict(cab=-4), 1338: dict(D=(.12, .30), E=(-.44, .50), r=0, inc=-4, cab=-5, ramp=6), 1352: dict(D=(.10, .20), ramp=4), 1360: dict(D=(.12, .30), ramp=4)}, [(1236, 'feliz'), (1256, 'sorri'), (1300, 'uau'), (1340, 'orgulho')], 1236, 1389, U=.66, sem=8, frente=mao_ima('E', .52, lambda q: -78 + 6 * math.sin(q * .16), lambda q: 1294 <= q < 1500, .8), olhar=[(1236, None), (1256, (-.1, 1.3, .9)), (1294, lambda q: (.85, .9, 1.6)), (1330, None)])
    h = mim([(1236, (-1.50, 2.25))], {1236: dict(E=(-.46, .88), D=(.46, .88), r=24), 1280: dict(E=(-.56, -.10), D=(.56, -.10), ramp=5)}, [(1236, 'triste'), (1278, 'susto'), (1330, 'confuso')], 1236, 1389, sand=lambda q: 1., olhar=[(1236, (1.2, 1.1, 1.5)), (1276, (-.1, 1.3, .9))]); return [f, h]
def N1(Q, q): k = plano.RX; on = lambda q: max(0., 1 - math.exp(-(q - k) * .16) * math.cos((q - k) * .45)) if q >= k else 0.; ordena(Q, q, [L_(Q, q, VN, lado=-1, anda=0, rx=lambda c: (c.save(), c.scale(-1, 1), janela_v(on, .44)(c, q), c.restore()), mast=1., olho_='anel', g=(-.6, .5) if q > k else (.3, 0), s=(-.03, -6) if q > k + 6 else None, cab=(.02, 0))] + _N1())
# ---------------------------------------------------------------- P1: she swallows first
_yP = fx((1371, -.16), (1392, -.12), (1412, .15), (1424, .17), (1440, -.12), (1460, -.10), (1474, .12), (1504, .13), (1518, -.10)); _bP = fx((1371, 0.), (1400, 0.), (1410, 1.), (1424, .9), (1432, 0.), (1462, 0.), (1470, 1.), (1506, .9), (1514, 0.))
VP = (0., 1.52, 0.)
def _boca_P(q): return (0., 1.45, 1.05 - _yP(q) - .50)
def P1(Q, q):
    b = _bP(q); vaca(Q, q, VP, modo='frente', anda=0, cab=(.02 * math.sin(q * .1), _yP(q)), boca_=b * (.8 + .2 * math.sin(q * .7)), mast=1. if 1434 < q < 1462 or q > 1514 else 0., olho_='feliz' if 1414 < q < 1432 else 'lido' if 1440 < q < 1462 else 'anel', g=(0, .7) if b > .3 else (0, .1), s=(-.03, -6) if q > 1516 else None, frente=.75, item=(lambda c: palha_b(c, q)) if 1420 < q < 1466 or q > 1512 else None)
    for i, (a, x, fn) in enumerate(((1468, -.55, prego2), (1475, .50, prego2), (1482, -.30, arame2), (1489, .60, arame2), (1496, -.50, prego2), (1503, .30, arame2))):   # they lie in the hay
        if q <= a: p, z, f = proj(q, (x, .60 - .06 * (i % 3), .50 + .02 * (i % 2))); k = f / z * .34; Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(PX_[i][1]), fn(c, k), c.restore()))
    for i in range(22):
        r = random.Random(i); a = 1409 + i * .9; voa(Q, q, (r.uniform(-.6, .6), .85, .60), _boca_P, a, 9, lambda c, k: (c.drawLine(-k * .5, 0, k * .5, 0, S(k * .20)), c.drawLine(-k * .5, 0, k * .5, 0, S(k * .10, '#F2CC62'))), .22, .10, 200)
    for i, (a, x, fn) in enumerate(((1468, -.55, prego2), (1475, .50, prego2), (1482, -.30, arame2), (1489, .60, arame2), (1496, -.50, prego2), (1503, .30, arame2))): voa(Q, q, (x, .60, .50), _boca_P, a, 13, fn, .34, .22, 340 * (-1) ** i)
PX_ = ((-.55, 20), (.50, -25), (-.30, 8), (.60, 40), (-.50, -50), (.30, 15))
def palha_b(c, q): [(c.drawLine(x, .33, x + dx, .33 + L, S(.036)), c.drawLine(x, .33, x + dx, .33 + L, S(.018, '#F2CC62'))) for x, dx, L in ((-.14, -.14, .08), (-.08, -.10, .15), (.03, .02, .17), (.10, .12, .13), (.15, .16, .05))]
# ---------------------------------------------------------------- Q1, R1: in the stomach, next to her heart
def cara_cor(Q, q, medo, feliz=0.):
    """face on the heart"""
    b = plano.bate(q); x, z = plano.CC
    def f(c):
        c.save(); c.scale(b, b); o = 'feliz' if feliz > .5 else 'anel'
        for s in (-1, 1): c.save(); c.translate(s * .165, -.04); c.scale(1.05, 1.05); olho(c, o, 0, 0, s, (-.85, .35), 0, 1., .034); c.restore(); None if feliz > .5 else sobr(c, s * .165, -.20, s, -22)
        boca(c, 'dentes' if feliz > .5 else 'onda' if medo else 'linha', 0, .16, 1.25); c.restore()
    sprite(Q, q, (x + .02, -.30, z - .02), 1., f, (-.6, .6, -.6, .6), sombra=0, vol=False, frente=.3)
def Q1(Q, q): cara_cor(Q, q, q > 1548)
def R1(Q, q):
    cara_cor(Q, q, True, 1. if q >= 1738 else 0.)
    for i in range(len(plano.PREGOS)):
        a = plano.PUXA + i * 4 + 5; t = q - a
        if 0 <= t < 8: p, z, f = proj(q, plano.prego_q(i, q)[0]); Q.estrela(float(p[0]), float(p[1]), 150 * (1 - t / 8.), '#FFFFFF', 1., q * 18 + i * 30, 6, .05)
# ---------------------------------------------------------------- S1: the farmer's test
VS = ((-1.42, NATA), (.30, GIN), (2.05, PRETA))
@uma
def _S1():
    f = Ator('fazen', [(1751, (-1.75, .66)), (1828, (-.68, .66), 'freio')], {1751: dict(E=(-.46, .8), D=(.44, .54), r=24, cab=6), 1826: dict(D=(.54, .34), r=16, ramp=6), 1840: dict(cab=-5, inc=-3), 1856: dict(cab=5)}, [(1751, 'foco'), (1834, 'uau'), (1846, 'orgulho')], 1751, 1877, U=.66, sem=8, frente=mao_bus((VS[1][0], 2., 1.2), .40, 'D', extra=fx((1751, -48), (1790, -30), (1812, -52), (1828, -40), (1836, 16), (1842, -8), (1848, 0)), dy=-.14), olhar=[(1751, lambda q: (-.1, .5, 1.2)), (1840, (VS[1][0], 2., 1.2)), (1854, None)])
    h = mim([(1751, (1.02, .95))], {1751: dict(E=(-.44, .85), D=(.46, .85), r=-34), 1846: dict(E=(-.10, -.34), r=-6, cab=9, ramp=5), 1864: dict(cab=5)}, [(1751, 'duvida'), (1832, 'susto'), (1846, dict(o='fecho', b='onda', s=(.0, -14)))], 1751, 1877, sand=lambda q: 1., olhar=[(1751, lambda q: (-.1, .5, 1.2)), (1846, None)], extra=dict(zE=2)); return [f, h]
def S1(Q, q): ordena(Q, q, [L_(Q, q, (x, 2.05, 0.), modo='frente', cor=cr, sem=i, anda=0, mast=1. if i != 1 or q < 1832 else 0., olho_=('lido', 'anel', 'lido')[i], g=((-.4, .3) if i == 1 else (0, 0)), s=(-.04, -8) if i == 1 and q > 1834 else None, frente=.3, cab=(0, -.05 * lisa((q - 1834) / 6.) if i == 1 else 0)) for i, (x, cr) in enumerate(VS)] + _S1())
# ---------------------------------------------------------------- U1: nothing can go wrong with paper
_vU = fx((1859, 3.4), (1962, 3.3), (1993, 1.74), (2014, 1.74), (2024, 1.84), (2034, 1.86)); _mU = fx((plano.MORDE, 0.), (1999, .24), (2002, .26), (2006, .55), (2009, .58), (2014, .93)); _fU = fase(lambda q: (_vU(q), 1.25, 0))
DA = 1908
_hU = fx((1988, -.05), (1996, .10), (2000, .16), (2006, .34), (2014, .56), (2024, -.04), (2034, -.06))
@uma
def _U1():
    f = Ator('fazen', [(1859, (-1.06, 1.32))], {1859: dict(E=(-.10, .42), D=(.52, .42), r=26), 1886: dict(E=(.06, .30), D=(.70, .30), r=34, ramp=6), DA: dict(E=(-.44, .8), D=(.44, .8), r=16, ramp=6), 1950: dict(cab=5), 1998: dict(E=(-.24, .5), D=(.24, .5), cab=-5), 2012: dict(cab=6)}, [(1859, 'sorri'), (1912, 'orgulho'), (1998, 'uau'), (2012, 'feliz')], 1859, NQ, U=.66, sem=8, frente=lambda c, s, q: q < DA and mapa_p()(c, s, q), olhar=[(1859, (.4, 1., 1.4)), (1996, (.9, 1.2, 1.2))])
    h = mim([(1859, (.06, 1.02))], {1859: dict(E=(-.46, .8), D=(.46, .8), r=-20), 1896: dict(E=(-.60, .30), D=(.02, .30), ramp=6), DA: dict(E=(-.36, .74), D=(.40, .74), r=0, cab=8, ramp=6), 1930: dict(E=(-.44, .66), D=(.48, .66), cab=5), 1960: dict(cab=-5), 1998: dict(cab=6, r=10, ramp=4), 2016: dict(E=(-.44, .66), D=(.44, .66), r=0, cab=0, ramp=6), 2026: dict(cab=5)}, [(1859, 'triste'), (1892, 'sorri'), (1914, 'feliz'), (1950, 'orgulho'), (1974, 'feliz'), (1997, 'susto'), (2014, dict(o='meio', b='linha', s=(.01, -6)))], 1859, NQ, sand=lambda q: 1., frente=lambda c, s, q: q >= DA and mapa_p(_mU)(c, s, q), olhar=[(1859, (-.8, 1.2, 1.4)), (DA + 4, (.35, .3, 1.1)), (1940, None), (1996, (.9, 1.0, 1.1)), (2014, None)]); return [f, h]
def papel_b(c, q): g = pol([(-.12, .30), (.14, .30), (.24, .46), (.12, .56), (.02, .50), (-.10, .58), (-.20, .46)]); c.drawPath(g, S(.040)); c.drawPath(g, F('#FFF4D2')); c.drawPath(cur([(-.12, .44), (0, .38), (.12, .46)]), S(.024, '#E8302C'))
def U1(Q, q):
    m = plano.MORDE; c = m <= q < 2016; ordena(Q, q, [L_(Q, q, (_vU(q), .90, 0.), lado=-1, f=_fU(q), anda=1. if q < 1994 else 0., boca_=(.6 + .4 * math.sin((q - m) * .9)) if c else 0., mast=1. if q >= 2016 else 0., item=(lambda c_: papel_b(c_, q)) if q >= m + 4 else None, olho_='feliz' if q > 2017 else 'anel', g=(.8, -.1), cab=(_hU(q), -.02 + .05 * c * math.sin((q - m) * .9)), sem=2)] + _U1())
