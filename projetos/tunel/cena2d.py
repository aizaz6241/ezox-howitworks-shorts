# cena2d.py : the cowboy, the kid and the boring little door, one function per scene
from parque2d import *
NQ = plano.NQ; ZT = 4.2
AC = dict(E=(-.10, .46, -.40), D=(-.10, .46, -.34))             # arms crossed
def visita(nome, x, y, q0, q1, cara='feliz', r=0, U=.58, sem=0, P=None, K=None, olhar=None, **k): return Ator(nome, P or [(q0, (x, y))], K or {q0: dict(E=(-.42, .8), D=(.42, .8), r=r)}, cara if isinstance(cara, list) else [(q0, cara)], q0, q1, U=U, sem=sem, olhar=[(q0, olhar)] if olhar is not None and not isinstance(olhar, list) else olhar, **k)
# ---------------------------------------------------------------- A1 and P2: lunch in outer space
def _espaco(o, a, b, chega=False):
    B_ = (.0, 1.0, 1.55); mb = dict(E=(-.02, .50, .10), D=(.10, .50, .16))
    P = [(a, (-.05, 1.0))] if not chega else [(a, (-.55, 1.45)), (o - 16, (-.05, 1.0))]
    K = {a: dict(E=(-.42, .7), D=(.40, .40, -.18), r=20), o - 22: dict(mb, r=6, cab=0, ramp=7), o + 34: dict(cab=5), o + 46: dict(cab=-4), o + 58: dict(cab=4), o + 70: dict(D=(.36, .46, -.20), E=(-.42, .55), cab=0), o + 86: dict(E=(-.62, .12), D=(.46, .44, -.15), inc=-3)}
    c = Ator('caub', P, K, [(a, 'feliz'), (o - 13, 'susto'), (o + 34, dict(o='anel', b='linha', s=(-.05, -10), pu=.022)), (o + 72, 'medo')], a, b, U=.62, sem=2, frente=sanduba(.66, dx=-.04, dy=.02), olhar=[(a, None), (o - 10, (-1.2, -.6, 1.0)), (o + 44, (1.2, 0., 1.5)), (o + 74, None)])
    k = Ator('kid', [(a, (-.62, .34))], {a: dict(E=(-.50, .62), D=(.62, -.10), r=44, cab=-3), o + 30: dict(D=(.66, .02)), o + 48: dict(D=(.64, -.16))}, [(a, 'uau'), (o - 10, 'confuso')], a, b, U=.44, sem=3, frente=sorvete('E'), olhar=[(a, (0, 1.0, 1.5))])
    al = Ator('alien', [(a, (1.02, 1.75))], {a: dict(E=(-.60, .15), D=(.44, .7), r=-46), o + 40: dict(E=(-.44, .6), D=(.62, .1))}, [(a, 'susto')], a, b, U=.60, sem=5, frente=alien_c(), olhar=[(a, B_)], box=(-2.2, 2.2, -4.6, 2.3))
    at = Ator('astro', [(a, (-1.12, 2.25))], {a: dict(E=(-.44, .7), D=(.60, .10), r=44)}, [(a, 'susto')], a, b, U=.60, sem=7, frente=bolha_c, olhar=[(a, B_)])
    return [visita('vm0', .52, 3.5, a, b, 'uau', -10, sem=8, olhar=B_), visita('vf1', -.42, 3.9, a, b, 'susto', 10, sem=9, olhar=B_), visita('mini2', 1.55, 3.1, a, b, 'uau', -30, U=.46, sem=11, olhar=B_), at, al, c, k]
@uma
def _A1(): return _espaco(0, -60, 108)
def A1(Q, q): pinta(Q, q, _A1())
@uma
def _P2(): return _espaco(NQ, NQ - 60, NQ + 48, True)
def P2(Q, q): pinta(Q, q, _P2())
# ---------------------------------------------------------------- B1: the wild west
def laco(quando=lambda q: True):
    """lasso turning over the hand"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, 'D'); a = q * .55; X, Y = x + .30 + .10 * math.cos(a), y - .78 + .05 * math.sin(a); P = [(X + .74 * math.cos(t), Y + .20 * math.sin(t) + .10 * math.cos(t + a)) for t in np.linspace(0, 2 * math.pi, 26)]; g = cur(P, True); l = cur([(x, y), (x + .06, y - .30), P[int(a * 4) % 26 * 0 + 9]])
        for w, cr in ((.085, TR), (.045, '#F2D08A')): c.drawPath(l, S(w, cr)); c.drawPath(g, S(w, cr))
    return f
@uma
def _B1():
    c = Ator('caub', [(90, (.05, 1.1))], {90: dict(E=(-.34, .74), D=(.50, -.50), r=6), 118: dict(inc=4), 132: dict(inc=-4, E=(-.30, .70)), 146: dict(inc=3)}, [(90, 'feliz'), (118, 'esperto'), (138, 'feliz')], 90, 161, U=.62, sem=2, frente=laco(), box=(-2.4, 2.4, -4.6, 2.6)); T = []
    for i, (n, x, y, U) in enumerate((('mini1', .98, 2.1, .46), ('vf0', -1.05, 2.6, .58), ('vm2', 1.35, 3.4, .60))):
        K = {90: dict(E=(-.42, .6), D=(.42, .6), r=-20 * np.sign(x))}
        for a in range(98 + i * 5, 158, 14): K[a] = dict(E=(.62, .12, .70), D=(.62, .12, .70), pula=.18, ramp=4); K[a + 7] = dict(E=(-.5, .2), D=(.5, .2), pula=0, ramp=4)
        T.append(Ator(n, [(90, (x, y))], K, [(90, 'uau')], 90, 161, U=U, sem=i * 3 + 4, olhar=[(90, (.1, 1.1, 2.2))]))
    return T + [c]
def B1(Q, q): escrito(Q, q, (.2, 26.7, 6.28), 'SALOON', .95, '#8A3A24'); pinta(Q, q, _B1())
# ---------------------------------------------------------------- B2: the way to lunch
ROTA = [(-10.2 + 20.4 * t, -2.2 - 9.0 * math.sin(math.pi * t) ** .8, 1.9) for t in np.linspace(0, 1, 40)]
def B2(Q, q):
    p = pontilhado(Q, q, ROTA, 158, 42, w=9, passo=30)
    grito_t(Q, q, (-9.2, -2.0, 6.0), 148, 214, 'WORK', 92, '#FFFFFF', 0); grito_t(Q, q, (9.0, -2.6, 6.6), 163, 214, 'LUNCH', 92, '#FFD23E', 0)
    if p: Q.pinta(lambda c: (c.save(), c.translate(p[0], p[1] - 34 - 8 * abs(math.sin(q * .5))), c.scale(78, 78), B.HAT['stetson'](c, D(vira=0, hp=0)), c.restore()))
# ---------------------------------------------------------------- B3: across outer space
@uma
def _B3():
    c = Ator('caub', [(196, (-1.75, 1.15)), (259, (1.15, 1.15), 'lin')], {196: dict(E=(-.42, .7), D=(.34, .62))}, [(196, 'feliz'), (226, 'bico'), (246, 'feliz')], 196, 259, U=.62, sem=2, olhar=[(196, None)])
    B_ = lambda q: (np.interp(q, [196, 259], [-1.75, 1.15]), 1.15, 1.6)
    al = Ator('alien', [(196, (-.35, 2.35))], {196: dict(E=(.60, .2, .55), D=(.60, .2, .55), r=0), 208: dict(E=(.60, .2, .30)), 220: dict(E=(-.5, .4), D=(.5, .4), r=20)}, [(196, 'feliz')], 196, 259, U=.60, sem=5, frente=alien_c(), box=(-2.2, 2.2, -4.6, 2.3), olhar=[(196, None), (214, B_)])
    at = Ator('astro', [(196, (1.05, 2.55))], {196: dict(E=(-.42, .7), D=(.55, -.40), r=-10), 238: dict(D=(.44, .5), r=-30)}, [(196, 'feliz'), (232, 'confuso')], 196, 259, U=.60, sem=7, frente=bolha_c, olhar=[(196, None), (230, B_)])
    return [al, at, visita('vf2', .25, 4.0, 196, 259, 'feliz', 170, sem=3), visita('mini1', .85, 4.2, 196, 259, 'feliz', 170, U=.46, sem=4), c]
def B3(Q, q): pinta(Q, q, _B3())
# ---------------------------------------------------------------- C1: the kid
@uma
def _C1():
    c = Ator('caub', [(241, (-1.35, 1.75)), (284, (.60, 1.40), 'lin')], {241: dict(E=(-.42, .7), D=(.42, .7)), 285: dict(r=-14, ag=0), 298: dict(r=-24, E=(-.40, .55), D=(.40, .55), ramp=4)}, [(241, 'feliz'), (288, 'duvida'), (299, 'susto')], 241, 335, U=.62, sem=2, olhar=[(241, None), (288, (-.1, .7, 1.1))])
    k = Ator('kid', [(241, (-.12, .70))], {241: dict(E=(-.52, .60), D=(.42, .7), r=0), 280: dict(r=26, cab=-6), 295: dict(D=(.62, -.22), r=22, ramp=4), 312: dict(D=(.58, -.10))}, [(241, 'feliz'), (262, 'duvida'), (282, 'uau'), (296, 'fala')], 241, 335, U=.47, sem=3, frente=sorvete('E'), fala=(296, 322), olhar=[(241, None), (276, (.60, 1.40, 1.9)), (304, (-.95, 1.2, 1.5))])
    m = Ator('mae', [(241, (-.80, 1.30))], {241: dict(E=(-.42, .8), D=(.42, .8), r=14), 300: dict(r=20, cab=5)}, [(241, 'sorri'), (300, 'confuso')], 241, 335, U=.58, sem=6, olhar=[(241, (-.1, .7, 1.1)), (302, (.6, 1.4, 1.6))])
    return [c, m, k]
def C1(Q, q): pinta(Q, q, _C1()); titulo(Q, q, 306, 326, 'LOST?', xy=(540, 330), t=210)
# ---------------------------------------------------------------- D1: the magic is gone
@uma
def _D1():
    al = Ator('alien', [(317, (-.78, 1.35))], {317: dict(E=(-.44, .6), D=(.44, .6), r=20), 334: dict(D=(.30, .30, .55), ramp=6), 348: dict(D=(.52, .55), E=(-.30, .10, .62)), 366: dict(E=(-.44, .7))}, [(317, 'cansado')], 317, 390, U=.60, sem=5, frente=alien_c(lambda q: lisa((q - 338) / 12.)), box=(-2.2, 2.2, -4.6, 2.3), olhar=[(317, (.6, 1.3, 1.5)), (346, None)])
    k = Ator('kid', [(317, (.0, .70))], {317: dict(E=(-.52, .60), D=(.42, .7), r=0), 352: dict(ag=.10), 368: dict(cab=6, ag=.16)}, [(317, 'confuso'), (336, 'medo'), (354, 'triste')], 317, 390, U=.45, sem=3, frente=sorvete('E', lambda q: .012 * max(0, q - 352) ** 2), olhar=[(317, (-.7, 1.3, 1.6)), (350, None)])
    c = Ator('caub', [(317, (.80, 1.35))], {317: dict(E=(-.40, .55), D=(.40, .55), r=-24), 340: dict(E=(-.60, .05), D=(.60, .05), r=-10), 366: dict(E=(-.34, -.34), D=(.34, -.34), ag=.14, ramp=4)}, [(317, 'susto'), (340, 'medo'), (366, 'susto')], 317, 390, U=.62, sem=2, olhar=[(317, (0, .7, 1.)), (350, lambda q: (-2., 11., 5. - 4 * lisa((q - 350) / 20.)))])
    return [al, c, k]
def D1(Q, q):
    poeira(Q, q, (-3.4, 10.2, .3), 2.2, 369, 16, vida=34, cor=('#CFC6F0', '#EDE8FF', '#FFFFFF')); pinta(Q, q, _D1()); espalha(Q, q, (.0, 1.4, 2.35), 330, 16, .8); titulo(Q, q, 370, 390, 'CRASH!', xy=(540, 330), t=200, cor='#FF8A5A')
# ---------------------------------------------------------------- E1..F1: hiding a cowboy
@uma
def _E1():
    b = Ator('chefao', [(372, (.50, 1.12))], {372: dict(E=(-.62, .05), D=(.44, .6), r=-36, fr=8), 384: dict(E=(-.66, -.12), fr=4), 392: dict(E=(-.62, .10), fr=10), 400: dict(D=(.34, -.62), E=(-.40, .6), r=-8, fr=0, ramp=4), 412: dict(D=(.36, -.72))}, [(372, 'furia'), (382, 'grita'), (398, 'esperto')], 372, 425, U=.63, sem=4, olhar=[(372, (-.5, .5, 1.6)), (400, None)])
    c = Ator('caub', [(372, (-.52, .92))], {372: dict(E=(-.20, .52, -.42), D=(.20, .52, -.42), r=30, ag=.10, cab=8), 400: dict(cab=0, ag=.04)}, [(372, 'triste'), (400, 'duvida')], 372, 425, U=.62, sem=2, olhar=[(372, None), (380, (.5, .8, 1.7))]); return [c, b]
def E1(Q, q):
    pinta(Q, q, _E1()); numero(Q, q, (.86, .8, 2.18), 401, '!', 190)
def _segue(q0, q1, x, dy, dx, cara, y=1.0): return Ator('kid', [(q0, (x(q0) + dx, y + dy)), (q1, (x(q1) + dx, y + dy), 'lin')], {q0: dict(E=(-.52, .60), D=(.42, .7))}, [(q0, cara)], q0, q1, U=.46, sem=3, frente=sorvete('E'), olhar=[(q0, lambda q: (x(q), y, 1.1))])
XE = {c: (lambda q, a=plano.CLIPES[c]['q'][0]: plano.x_E(q, a, -.42, .017)) for c in ('E2', 'E3', 'E4')}
def _publico(q0, q1): return [visita('vm1', -1.5, 4.2, q0, q1, 'feliz', 0, sem=3, P=[(q0, (-1.5, 4.2)), (q1, (-.9, 4.2), 'lin')]), visita('vf0', 1.6, 4.6, q0, q1, 'sorri', 0, sem=6, P=[(q0, (1.6, 4.6)), (q1, (1.0, 4.6), 'lin')])]
@uma
def _E2(): q0, q1 = plano.CLIPES['E2']['q']; return _publico(q0, q1) + [_segue(q0, q1, XE['E2'], 1.0, -1.0, 'duvida')]
@uma
def _E3(): q0, q1 = plano.CLIPES['E3']['q']; return _publico(q0, q1) + [_segue(q0, q1, XE['E3'], .35, -1.08, 'duvida')]
@uma
def _E4(): q0, q1 = plano.CLIPES['E4']['q']; return _publico(q0, q1) + [_segue(q0, q1, XE['E4'], -.55, -.62, 'esperto')]
def E2(Q, q): pinta(Q, q, _E2()); sprite(Q, q, (XE['E2'](q), 1.0, 0), .64, lambda c: arbusto(c, q), (-1.5, 1.5, -3.0, .3), sombra=.5)
def E3(Q, q): pinta(Q, q, _E3()); sprite(Q, q, (XE['E3'](q), 1.0, 0), .64, lambda c: caixa_p(c, q), (-1.5, 1.5, -3.0, .3), sombra=.5)
def E4(Q, q):
    T = _E4(); pinta(Q, q, T[:2]); sprite(Q, q, (XE['E4'](q) + .12, 1.0, 0), .60, lambda c: cavalo_p(c, q), (-2.0, 2.4, -3.6, .3), sombra=.5); T[2].desenha(Q, q)
@uma
def _F1():
    H_ = (.4, 1.3, 1.5); T = []
    for i, (n, x, y, U, s) in enumerate((('kid', -.62, .58, .46, 1), ('mini1', .98, .62, .46, -1), ('mini2', 1.30, 2.2, .46, -1), ('vm3', -1.25, 2.3, .60, 1))):
        q_ = 497 + i * 4; h = 'D' if s > 0 else 'E'; T.append(Ator(n, [(480, (x, y))], {480: dict(E=(-.42, .7), D=(.42, .7), r=30 * s), q_: {h: (.62 * s, -.12), 'ramp': 4}, q_ + 14: {h: (.62 * s, .02)}}, [(480, 'duvida'), (q_, ('feliz', 'uau', 'feliz', 'uau')[i])], 480, 538, U=U, sem=i * 3 + 2, olhar=[(480, H_)]))
    return T
def F1(Q, q):
    T = _F1(); T[3].desenha(Q, q); T[2].desenha(Q, q); t = max(0, q - 504); sprite(Q, q, (-.02 + .012 * math.sin(q * 2.) * (q > 504), 1.35, 0), .52, lambda c: cavalo_p(c, 460 if q < 504 else 460 + q * .5, .0 if q < 504 else .02), (-2.0, 2.4, -3.8, .3), sombra=.5); T[0].desenha(Q, q); T[1].desenha(Q, q)
    if q >= 505: suor_h(Q, q, (.60, 1.3, 1.62)); titulo(Q, q, 506, 529, 'BUSTED!', xy=(540, 330), t=200)
def suor_h(Q, q, P):
    p, z, f = proj(q, P); k = f / z * .16
    for i in range(3): t = ((q * .06) + i / 3.) % 1; Q.pinta(lambda c, t=t, i=i: gota(c, 0, 0, 1., 1.) if 0 else (c.save(), c.translate(float(p[0]) + k * (i - 1) * 2.2 * (1 + t), float(p[1]) + k * 4 * t * t), c.scale(k, k), c.drawPath(cur([(0, -.5), (.28, .1), (0, .4), (-.28, .1)], True, .8), F('#8AD8FF')), c.drawPath(cur([(0, -.5), (.28, .1), (0, .4), (-.28, .1)], True, .8), S(.12)), c.restore()), alfa=1 - t)
# ---------------------------------------------------------------- G: one floor too high
@uma
def _G1():
    b = Ator('chefao', [(520, (.02, 1.6))], {520: dict(E=(-.46, .42), D=(.46, .42), r=0, inc=-2), 552: dict(inc=3, cab=-4), 574: dict(inc=-2, cab=4)}, [(520, 'orgulho'), (556, 'feliz')], 520, 594, U=.64, sem=4, frente=planta_b())
    o = Ator('oper', [(520, (-1.02, 2.5))], {520: dict(E=(-.42, .8), D=(.42, .8), r=30), 548: dict(D=(.20, .10, .62), cab=5)}, [(520, 'confuso')], 520, 594, U=.60, sem=5, olhar=[(520, (0, 12, 6))])
    o2 = Ator('oper2', [(520, (1.10, 2.9))], {520: dict(E=(-.42, .8), D=(.42, .8), r=-30), 560: dict(E=(-.6, .1), D=(.6, .1))}, [(520, 'duvida')], 520, 594, U=.60, sem=8, olhar=[(520, (0, 12, 6)), (562, (0, 1.6, 1.6))]); return [o2, o, b]
def G1(Q, q): pinta(Q, q, _G1())
@uma
def _G2():
    b = Ator('chefao', [(576, (-1.66, 2.2))], {576: dict(E=(-.42, .6), D=(.62, -.55), r=150), 612: dict(D=(.62, -.30)), 626: dict(D=(.62, -.60))}, [(576, 'feliz')], 576, 642, U=.66, sem=4, olhar=[(576, (0, 12, 6))]); L = [('oper', 3.0, 7.4, 200, 'susto'), ('oper2', 3.9, 7.8, 190, 'susto')]
    T = [Ator(n, [(576, (x, y))], {576: dict(E=(.34, .1, .75), D=(.34, .1, .75), r=r)}, [(576, c)], 576, 642, U=.62, sem=i * 4 + 3, olhar=[(576, (0, 12, 6))]) for i, (n, x, y, r, c) in enumerate(L)]
    D_ = [Ator(n, [(576, (x, 9.6, 4.62))], {576: dict(E=(-.42, .8), D=(.62, .1, .75), r=0), 600: dict(D=(.62, .1, .45)), 616: dict(D=(.62, .1, .8))}, [(576, 'feliz')], 576, 642, U=.62, sem=i + 9) for i, (n, x) in enumerate((('oper', -2.2), ('oper2', 2.9)))]; return D_ + T + [b]
def G2(Q, q): T = _G2(); pinta(Q, q, T[:2]); pinta(Q, q, T[2:]); medida(Q, q, (-.95, 8.7, 0), (-.95, 8.7, 4.55), 588, 640, '1 FLOOR', t=118, lado=1)
@uma
def _G3():
    a = Ator('oper', [(624, (-.50, 1.05))], {624: dict(E=(-.46, .30), D=(.46, .30), r=10), 652: dict(inc=-8, cab=-10), 672: dict(inc=8, cab=10), 690: dict(inc=0, cab=0)}, [(624, 'confuso'), (650, 'duvida'), (676, 'confuso')], 624, 703, U=.61, sem=5, frente=planta_b(180), olhar=[(624, (-.3, .6, .9)), (684, None)])
    K = {624: dict(E=(-.42, .8), D=(.42, .8), r=-14), 652: dict(D=(.40, .16, .34), ramp=5)}
    for i, z in enumerate(range(658, 700, 5)): K[z] = dict(D=((.40, .16, .42), (.48, .16, .34), (.40, .16, .26), (.32, .16, .34))[i % 4], ramp=5)
    b = Ator('oper2', [(624, (.55, 1.10))], K, [(624, 'duvida'), (652, 'esperto'), (676, 'feliz')], 624, 703, U=.61, sem=8, olhar=[(624, (-.5, 1.0, 1.2)), (652, None)])
    c = Ator('chefao', [(624, (-1.9, 3.8)), (703, (1.3, 3.8), 'lin')], {624: dict(E=(-.42, .5), D=(.55, -.35))}, [(624, 'feliz')], 624, 703, U=.64, sem=4); return [c, a, b]
def G3(Q, q):
    pinta(Q, q, _G3())
    if q >= 656: p, z, f = proj(q, (.98, 1.05, 1.86)); k = f / z * .15; g = cur([(k * (.15 + .16 * a) * math.cos(a + q * .35), k * (.15 + .16 * a) * math.sin(a + q * .35)) for a in np.linspace(0, 9, 30)]); Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.drawPath(g, S(16)), c.drawPath(g, S(8, '#FFD23E')), c.restore()))
# ---------------------------------------------------------------- H: opening day
@uma
def _H1():
    c = Ator('caub', [(686, (-1.9, 2.5)), (716, (-1.7, 2.4)), (756, (.0, 1.35)), (767, (.25, 1.32), 'lin')], {686: dict(E=(-.42, .7), D=(.42, .7)), 740: dict(D=(.12, .46, -.62), E=(-.44, .6)), 748: dict(D=(-.05, .46, -.62)), 756: dict(D=(.14, .46, -.62))}, [(686, 'feliz'), (748, 'uau')], 686, 767, U=.62, sem=2)
    k = Ator('kid', [(686, (.80, .95))], {686: dict(E=(-.52, .60), D=(.62, .1, .60), r=-6), 700: dict(D=(.62, .1, .30)), 712: dict(D=(.62, .1, .62)), 730: dict(D=(.42, .6), r=-40)}, [(686, 'uau'), (728, 'duvida')], 686, 767, U=.46, sem=3, frente=sorvete('E'), olhar=[(686, None), (728, lambda q: (np.interp(q, [716, 756], [-1.7, 0.]), 1.9, 1.5))]); T = []
    for i, (n, x, y, x2, y2) in enumerate((('vf0', .55, 3.4, .1, 6.5), ('vm2', -.45, 3.9, -.6, 7.), ('vm0', 1.15, 5.0, 1.0, 8.), ('vf2', -1.2, 5.6, -.9, 9.), ('eu', .2, 7.6, .2, 11.), ('mini2', -.1, 4.4, -.2, 8.))): T.append(visita(n, x, y, 686, 767, 'feliz', 180, U=.46 if n == 'mini2' else .58, sem=i * 3, P=[(686, (x, y)), (767, (x2, y2), 'lin')]))
    return T + [c, k]
def H1(Q, q): pinta(Q, q, _H1()); confete(Q, q, 690, (0, 2.4, 1.8), 90, esp=(2.6, 2.)); titulo(Q, q, 698, 724, 'OPENING DAY', xy=(540, 330), t=125)
XH = lambda q: float(np.interp(q, [749, 760, 800, 812], [-2.35, -2.05, -.70, .20]))
@uma
def _H2():
    c = Ator('caub', lambda q: (XH(q), 2.75, 0.), {749: dict(E=(-.42, .7), D=(.42, .7)), 768: dict(E=(-.42, .5), D=(.40, .4))}, [(749, 'feliz'), (766, 'esperto')], 749, 851, U=.62, sem=2)
    k = Ator('kid', [(749, (.86, .30)), (832, (.86, .30)), (851, (.30, .55), 'arr')], {749: dict(E=(-.52, .60), D=(.42, .7), r=-150), 818: dict(E=(-.60, .0), D=(.60, .0), ag=-.02, r=-40, ramp=4), 834: dict(r=-100)}, [(749, 'duvida'), (816, 'susto')], 749, 851, U=.47, sem=3, frente=sorvete('E'), olhar=[(749, lambda q: (XH(q), 2.7, 1.4)), (816, (-.6, -.6, 1.2)), (832, (-.5, 2.4, 1.2))])
    v = Ator('vf1', [(749, (1.80, 1.95))], {749: dict(E=(-.42, .7), D=(.42, .7), r=-10), 800: dict(E=(.10, .3, -.55), D=(.10, .3, -.55))}, [(749, 'sorri'), (812, 'bico')], 749, 851, U=.58, sem=6, olhar=[(749, None), (812, (1.5, -2., 2.6))]); return c, k, v
def H2(Q, q):
    c, k, v = _H2(); (c.desenha(Q, q) if q < 813 else None); escrito(Q, q, (.38, 1.7 - .64, 2.36), 'POPCORN', .26, '#C82A26', frente=.12); v.desenha(Q, q); k.desenha(Q, q); titulo(Q, q, 818, 842, 'GONE?!', xy=(540, 330), t=220)
# ---------------------------------------------------------------- I: the boring little door
@uma
def _I1(): return Ator('kid', [(833, (-2.7, 1.9)), (868, (-.30, 1.95), 'freio')], {833: dict(E=(-.42, .5), D=(.42, .5)), 869: dict(r=60, ag=.14, ramp=3), 878: dict(r=-60, ag=0), 886: dict(r=0, E=(-.62, .10), D=(.62, .10), ramp=4)}, [(833, 'foco'), (868, 'confuso'), (886, 'duvida')], 833, 905, U=.48, sem=3, olhar=[(833, (0, 2.2, 1.1)), (868, (1.8, 2., 1.2)), (878, (-1.8, 1.6, 1.4)), (888, None)])
def placa_n(Q, q): escrito(Q, q, (.10, 2.975, 1.655), 'NOTHING', .115, '#5A5448', frente=.05); escrito(Q, q, (.10, 2.975, 1.535), 'TO SEE HERE', .070, '#5A5448', frente=.05)
def I1(Q, q): placa_n(Q, q); _I1().desenha(Q, q); poeira(Q, q, (-.6, 1.9, .05), .30, 868, 7, vida=20, cor=('#F2D8C8', '#FFFFFF'), vz=.5)
@uma
def _I2(): return Ator('kid', [(887, (-.62, 1.75)), (912, (-.40, 2.15))], {887: dict(E=(-.42, .7), D=(.42, .7), r=140), 920: dict(cab=8, D=(.10, .30, -.02)), 936: dict(cab=-6)}, [(887, 'duvida')], 887, 946, U=.48, sem=3, olhar=[(887, (.1, 3., 1.3))])
def I2(Q, q): placa_n(Q, q); _I2().desenha(Q, q)
@uma
def _I3(): return Ator('kid', [(928, (-.38, 2.25)), (956, (-.36, 2.40)), (984, (-.22, 3.0))], {928: dict(E=(-.42, .7), D=(.60, .10), r=170), 944: dict(D=(.44, .5), fr=8), 960: dict(fr=14, r=175)}, [(928, 'uau')], 928, 999, U=.47, sem=3, olhar=[(928, (.1, 5., .2))])
def I3(Q, q):
    if q < 939: placa_n(Q, q)
    _I3().desenha(Q, q)
# ---------------------------------------------------------------- K: the secret city
def placa_t(Q, q, y, txt, cor='#FFFFFF', t=.27): escrito(Q, q, (0, y - .05, 2.72), txt, t, cor, frente=.05)
@uma
def _K1():
    q0, q1 = 981, 1051; k = Ator('kid', [(q0, (-.42, .30)), (1012, (-.34, .95))], {q0: dict(E=(-.42, .7), D=(.42, .7), r=178), 1008: dict(E=(-.58, .3), D=(.58, .3)), 1020: dict(r=205), 1036: dict(r=150)}, [(q0, 'uau')], q0, q1, U=.48, sem=3, olhar=[(q0, (0, 9, 2.4)), (1018, (-2, 5, 1.6)), (1034, (2, 5, 1.6))])
    L = [('astro', [(q0, (1.35, 5.6)), (q1, (.80, 1.7), 'lin')], bolha_c), ('drag', [(q0, (.42, 7.2)), (q1, (.36, 3.4), 'lin')], None), ('princ', [(q0, (-1.25, 6.4)), (q1, (-1.15, 3.0), 'lin')], None), ('alien', [(q0, (.75, 9.5)), (q1, (.70, 5.6), 'lin')], alien_c(lambda q: 1.)), ('caub', [(q0, (-.10, 4.0)), (q1, (-.15, 9.), 'lin')], None), ('cav1', [(q0, (-.75, 10.5)), (q1, (-.70, 6.4), 'lin')], None), ('cav2', [(q0, (-.55, 11.6)), (q1, (-.45, 7.4), 'lin')], None)]
    return sorted([Ator(n, P, {q0: dict(E=(-.42, .8), D=(.42, .7))}, [(q0, 'feliz' if i % 2 else 'sorri')], q0, q1, U=.60, sem=i * 3 + 1, frente=f, tras=asas_d if n == 'drag' else None, box=(-2.4, 2.4, -4.6, 2.3)) for i, (n, P, f) in enumerate(L)], key=lambda a: -a.W[-1][1]) + [k]
def K1(Q, q): placa_t(Q, q, 4.4, '< WILD WEST'); placa_t(Q, q, 10.4, 'OUTER SPACE >'); placa_t(Q, q, 16.4, 'LUNCH'); pinta(Q, q, _K1())
@uma
def _K2():
    q0, q1 = 1033, 1088; S0, S1 = dict(D=(.10, .52, -.30)), dict(D=(.02, .52, .20)); K = {q0: dict(E=(-.40, .55), r=0, **S0), 1046: dict(S1, ramp=6), 1056: dict(S0, ramp=6), 1066: dict(S1, ramp=6), 1078: dict(S0, ramp=8)}
    d = senta('drag', 0., 1.78, K, [(q0, 'sorri'), (1046, 'uau'), (1054, 'orgulho'), (1066, 'uau'), (1076, 'feliz')], q0, q1, U=.62, sem=2, frente=colher_s('D'), tras=asas_d, box=(-2.4, 2.4, -4.6, 2.3)); k = Ator('kid', [(q0, (-.92, .55))], {q0: dict(E=(-.42, .7), D=(.42, .7), r=130), 1060: dict(cab=8)}, [(q0, 'uau')], q0, q1, U=.47, sem=3, olhar=[(q0, (0, 1.7, 1.4))])
    a = senta('astro', -3.3, 3.8, {q0: dict(E=(-.40, .55), D=(.30, .45, -.2), r=10)}, [(q0, 'feliz')], q0, q1, U=.60, sem=5, frente=bolha_c); p = senta('caub', 3.4, 3.7, {q0: dict(E=(-.02, .5, .1), D=(.10, .5, .16), r=-10)}, [(q0, 'orgulho')], q0, q1, U=.60, sem=7, frente=sanduba(.6, dx=-.04, dy=.02)); s_ = Ator('mae', [(q0, (.2, 5.7))], {q0: dict(E=(-.42, .5), D=(.42, .5), r=0)}, [(q0, 'sorri')], q0, q1, U=.60, sem=9); return [s_, a, p], d, k
def K2(Q, q):
    T, d, k = _K2(); pinta(Q, q, T); d.desenha(Q, q); vapor2(Q, q, (0, .72, .95), 1020, 1090, .16); vapor2(Q, q, (-1.1, 5.05, 1.5), 1020, 1090, .25); escrito(Q, q, (2.35, 6.32, 2.72), 'TODAY', .24, '#FFFFFF'); escrito(Q, q, (2.35, 6.32, 2.40), 'HOT SOUP', .27, '#FFD23E'); k.desenha(Q, q)
CART = lambda q: (.28 - .30, plano.y_K3(q) + .30, .34 + .012 * math.sin(q * 1.1))
@uma
def _K3():
    q0, q1 = 1070, 1137; vol = lambda s: (lambda q: (.28 - .30 + s * .15, plano.y_K3(q) - .36, 1.12)); p = senta('princ', 0, 0, {q0: dict(E=(-.3, .4), D=(.3, .4), wE=1, wD=1, r=0), 1100: dict(inc=5), 1112: dict(inc=-5)}, [(q0, 'feliz'), (1078, 'grita'), (1090, 'feliz')], q0, q1, U=.56, sem=2, base=CART, liE=vol(-1), liD=vol(1), box=(-2.4, 2.4, -4.6, 2.4))
    a = senta('alien', 0, 0, {q0: dict(E=(-.30, .5), D=(.30, .3, .60), r=0), 1100: dict(D=(.40, .3, .75))}, [(q0, 'susto')], q0, q1, U=.56, sem=5, base=lambda q: (CART(q)[0] + .60, CART(q)[1], CART(q)[2]), frente=alien_c(), box=(-2.4, 2.4, -4.6, 2.4))
    k = Ator('kid', [(q0, (.05, 2.0)), (1080, (.02, 1.95)), (1092, (-.98, 1.55), 'freio')], {q0: dict(E=(-.42, .7), D=(.42, .7), r=175), 1079: dict(E=(-.62, -.3), D=(.62, -.3), pula=.0, ramp=3), 1083: dict(pula=.22, ramp=3), 1090: dict(pula=0, ramp=3), 1096: dict(r=40, E=(-.42, .6), D=(.42, .6))}, [(q0, 'uau'), (1079, 'susto'), (1104, 'uau')], q0, q1, U=.47, sem=3, olhar=[(q0, (.2, 6., 1.4)), (1094, lambda q: (.1, plano.y_K3(q), 1.3))]); return a, p, k
def K3(Q, q): placa_t(Q, q, 7.4, 'CASTLE >'); a, p, k = _K3(); a.desenha(Q, q); p.desenha(Q, q); k.desenha(Q, q); grito_t(Q, q, (-.6, plano.y_K3(q) - 1., 1.9), 1078, 1095, 'BEEP!', 170)
@uma
def _K4():
    q0, q1 = 1119, 1202; a = Ator('cav1', [(q0, (-.58, 1.15))], {q0: dict(AC, r=-52), 1158: dict(cab=-8, inc=-4), 1176: dict(r=-70, cab=-4, inc=-6, ramp=5)}, [(q0, 'bravo'), (1172, dict(o='fecho', b='triste', s=(.03, 20)))], q0, q1, U=.61, sem=4, box=(-2.4, 2.4, -4.6, 2.3)); b = Ator('cav2', [(q0, (.62, 1.15))], {q0: dict(AC, r=52), 1164: dict(cab=8, inc=4), 1180: dict(r=70, cab=4, inc=6, ramp=5)}, [(q0, 'bravo'), (1178, dict(o='fecho', b='triste', s=(.03, 20)))], q0, q1, U=.61, sem=6, tras=cauda_c)
    k = Ator('kid', [(q0, (.02, 2.6))], {q0: dict(E=(-.42, .7), D=(.42, .7), r=0), 1180: dict(E=(-.60, .05), D=(.60, .05))}, [(q0, 'confuso'), (1180, 'duvida')], q0, q1, U=.48, sem=3, olhar=[(q0, (-.6, 1.1, 1.5)), (1146, (.6, 1.1, 1.5)), (1166, (-.6, 1.1, 1.5)), (1182, None)]); return k, a, b
def K4(Q, q): placa_t(Q, q, 8.4, 'STABLES >'); pinta(Q, q, _K4()); grito_t(Q, q, (-.75, 1., 2.62), 1174, 1202, 'HMPH!', 105, '#FFFFFF'); grito_t(Q, q, (.80, 1., 2.30), 1181, 1202, 'HMPH!', 105, '#FFFFFF')
# ---------------------------------------------------------------- L: the park cut open
def _anda(n, y, z, x0, x1, q0, q1, sem=0, U=.60, cara='feliz', **k): return Ator(n, [(q0, (x0, y, z)), (q1, (x1, y, z), 'lin')], {q0: dict(E=(-.42, .8), D=(.42, .7))}, [(q0, cara)], q0, q1, U=U, sem=sem, box=(-2.4, 2.4, -4.6, 2.3), **k)
@uma
def _L1():
    q0, q1 = 1184, 1287; T = [_anda('vm0', 2.2, ZT, -3.0, -1.2, q0, q1, 1), _anda('vf0', 1.0, ZT, 1.6, .15, q0, q1, 2), _anda('vf1', 3., ZT, 3.6, 1.9, q0, q1, 4), _anda('vm2', 1.6, ZT, -2.4, -3.4, q0, q1, 6), _anda('mini1', .8, ZT, 2.9, 1.25, q0, q1, 7, .46), _anda('eu', 4.5, ZT, -.6, .8, q0, q1, 9)]
    B_ = [_anda('princ', 1.8, 0., -3.4, -.3, q0, q1, 3), _anda('astro', 2.3, 0., 3.4, .9, q0, q1, 5, frente=bolha_c), _anda('drag', 3.0, 0., 1.0, -2.6, q0, q1, 8, tras=asas_d), _anda('cav2', 2.6, 0., 4.8, 2.4, q0, q1, 11, tras=cauda_c)]; return T, B_
def L1(Q, q):
    solo_r(Q, q, .1, 1222); T, B_ = _L1(); pinta(Q, q, B_); pinta(Q, q, T)
    if q >= 1248: x = float(np.interp(q, [1184, 1287], [1.6, .15])); grito_t(Q, q, (x - .05, 1., ZT + 2.75), 1248, 1284, 'YOU', 130, '#FFD23E', 0); seta(Q, q, (x - .02, 1., ZT + 2.15), 1250, 1284, .42, 180, '#FFD23E', .04)
    if q >= 1262: p = proj(q, (-2.9, 0, ZT - .02))[0]; r = proj(q, (2.9, 0, ZT - .02))[0]; k = lisa((q - 1262) / 10.); e = p + (r - p) * k; Q.pinta(lambda c: (c.drawLine(float(p[0]), float(p[1]) + 26, float(e[0]), float(e[1]) + 26, S(26, '#1A1420')), c.drawLine(float(p[0]), float(p[1]) + 26, float(e[0]), float(e[1]) + 26, S(13, '#FFD23E'))))
@uma
def _L2():
    q0, q1 = 1269, 1353; X = plano.x_L2; c = Ator('caub', lambda q: (X(q), 1.5, 0), {q0: dict(E=(-.42, .5), D=(.40, .40))}, [(q0, 'feliz')], q0, q1, U=.62, sem=2)
    B_ = [_anda('alien', 2.4, 0., -1.8, -4.6, q0, q1, 5, frente=alien_c(lambda q: 1.)), _anda('princ', 3.0, 0., -6.4, -2.6, q0, q1, 3), _anda('drag', 2.6, 0., 3.6, .2, q0, q1, 8, tras=asas_d), _anda('astro', 3.1, 0., 6.8, 3.6, q0, q1, 11, frente=bolha_c), c]
    T = [_anda('vm3', 1.2, ZT, -7.6, -6.4, q0, q1, 1), _anda('vf2', 1.9, ZT, -4.6, -5.8, q0, q1, 2), _anda('mini2', 1.3, ZT, -5.9, -4.7, q0, q1, 7, .46), _anda('vm0', 1.4, ZT, -2.6, -1.4, q0, q1, 4), _anda('vf0', 2.0, ZT, .9, -.4, q0, q1, 6), _anda('vm1', 1.2, ZT, 2.2, 3.4, q0, q1, 9), _anda('mini1', 1.5, ZT, 4.8, 3.9, q0, q1, 10, .46), _anda('vf1', 2.2, ZT, 6.0, 4.9, q0, q1, 12)]; return B_, T
def solo_r(Q, q, x, q0=0):
    if q >= q0: parede(Q, q, (x, -.03, -1.30), 1., lambda c: letra_m(c, 'REAL GROUND', 0, 0, .66, '#FFE8C0', esp=0), (-3.6, 3.6, -.6, .6), vol=False, frente=.1)
def L2(Q, q): B_, T = _L2(); pinta(Q, q, B_); pinta(Q, q, T)
# ---------------------------------------------------------------- M1: her lunch break
@uma
def _M1():
    q0, q1 = 1335, 1425; mb = dict(E=(-.02, .50, .08), D=(.10, .50, .14)); ab = dict(E=(-.20, .52, -.30), D=(.20, .52, -.30)); K = {q0: dict(ab, r=0, inc=-6, fr=-10, ramp=6), 1350: dict(mb, ramp=6), 1364: dict(ab, cab=4), 1376: dict(mb, ramp=5), 1384: dict(cab=0)}
    return senta('princ', .0, 1.72, K, [(q0, 'orgulho'), (1350, 'uau'), (1364, 'cansado'), (1376, 'orgulho'), (1386, 'susto'), (1395, 'bravo')], q0, q1, U=.62, sem=2, frente=sanduba(.62, dx=-.04, dy=.02), box=(-2.4, 2.4, -4.6, 2.4), olhar=[(q0, (1.5, 0, 1.)), (1384, lambda q: (0, -3., 1.3))])
def M1(Q, q):
    _M1().desenha(Q, q)
    if q >= 1402: escrito(Q, q, (.0, -1.60, 1.60), 'ON BREAK', .135, '#FFFFFF', frente=.05); escrito(Q, q, (.0, -1.60, 1.42), 'GO AWAY', .125, '#FFE48A', frente=.05)
    grito_t(Q, q, (.0, -1.6, 2.15), 1402, 1418, 'SLAM!', 150)
# ---------------------------------------------------------------- N1: the lid
@uma
def _N1():
    T = []
    for i, n in enumerate(('caub', 'princ', 'alien', 'astro', 'drag', 'cav1', 'cav2', 'chefao', 'mae')):
        a0 = -2.75 + i * .27 + (i % 2) * .05; v = (.0052, -.0046)[i % 2]; T.append(Ator(n, lambda q, a0=a0, v=v: (9.2 * math.cos(a0 + v * (q - 1440)), 9.2 * math.sin(a0 + v * (q - 1440)), .12), {1407: dict(E=(-.42, .8), D=(.42, .7))}, [(1407, 'feliz')], 1407, 1516, U=.92, sem=i, frente={'alien': alien_c(), 'astro': bolha_c}.get(n), tras={'drag': asas_d, 'cav2': cauda_c}.get(n), box=(-2.4, 2.4, -4.6, 2.3)))
    return T
def N1(Q, q):
    if q > 1430: [a.desenha(Q, q) for a in sorted(_N1(), key=lambda a: -a.W[q - a.q0][1])]
    titulo(Q, q, 1462, 1506, '9 ACRES', xy=(540, 250), t=190)
# ---------------------------------------------------------------- O1: you lost, partner?
@uma
def _O1():
    q0, q1 = 1498, 1554; k = Ator('kid', [(q0, (-.36, .85))], {q0: dict(E=(-.42, .7), D=(.42, .7), r=-34), 1508: dict(pula=.14, E=(-.62, -.2), D=(.62, -.2), ramp=3), 1513: dict(pula=0, ramp=3), 1518: dict(r=34, E=(-.30, .30, .0), D=(.30, .30, .0))}, [(q0, 'uau'), (1507, 'susto'), (1536, 'medo')], q0, q1, U=.48, sem=3, olhar=[(q0, (-1.6, 4., 2.)), (1512, (.45, 1.1, 1.6))])
    c = Ator('caub', [(q0, (.62, 1.2)), (1508, (.44, 1.12))], {q0: dict(E=(-.52, .60), D=(.42, .42, -.15), r=-26, fr=10), 1520: dict(cab=-6), 1532: dict(cab=5)}, [(q0, 'esperto'), (1509, 'fala'), (1540, 'esperto')], q0, q1, U=.62, sem=2, fala=(1509, 1542), frente=sanduba(.60, dy=-.02), olhar=[(q0, (-.36, .85, 1.1))]); return c, k
def O1(Q, q): placa_t(Q, q, 6.4, 'LUNCH >'); c, k = _O1(); c.desenha(Q, q); k.desenha(Q, q)
# ---------------------------------------------------------------- P1: nobody looks at the door
@uma
def _P1():
    q0, q1 = 1536, 1636; T = [_anda('vm1', 1.75, 0., -1.5, 2.6, q0, 1580, 2, cara='sorri'), _anda('vf2', 2.05, 0., 1.35, -2.9, q0, 1586, 4, cara='feliz'), _anda('mini1', 1.35, 0., 2.0, -2.0, q0, 1574, 6, .46, 'feliz')]
    c = Ator('caub', [(q0, (.62, 3.75)), (1594, (.62, 3.6)), (1608, (.40, 2.94))], {q0: dict(E=(-.42, .7), D=(.42, .7), r=-20), 1608: dict(D=(.04, .52, .14), inc=10, ramp=6)}, [(q0, 'duvida'), (1606, 'esperto'), (1618, dict(o='lido', b='bico', s=(.0, 10, -.05, -4)))], q0, q1, U=.61, sem=9, olhar=[(q0, (-1.5, 0, 1.4)), (1612, None)]); return T, c
def P1(Q, q):
    T, c = _P1()
    if q < 1592: placa_n(Q, q)
    if q >= 1594: c.desenha(Q, q)
    pinta(Q, q, T)
