# cena2d.py : the escalator that shines shoes and then eats them, one function per scene
from escada2d import *
import cv2, os
from fx import rgb
anda, ponto_ = plano.anda, ponto; IS = plano.IS; _I = [0]
NO = lambda i, x=0., dy=0., dz=0.: (lambda q: (x, ponto(i, anda(q))[1] + dy, ponto(i, anda(q))[2] + dz))
AMARG = dict(o='anel', b='grito', s=(-.05, -16), pu=.022, bk=1.2)
def bronca(nome, K, caras, q0, q1, p=(0, 0, 0), **k): k.setdefault('U', .60); return Ator(nome, [(q0, p)] if isinstance(p, tuple) else p, K, caras, q0, q1, **k)
# ---------------------------------------------------------------- A1: the first and the last picture
def come_A(q):
    """how far the shoe is inside the machine: 0 = toe, 1 = gone"""
    return .0 + .012 * math.sin(q * 1.9) + .42 * plano.quica(q - 97, .3, .5, .22) * (q >= 97) + .55 * lisa((q - 103) / 6.)
def pe_A(q): b = ponto(IS['A1'], anda(q)); u = come_A(q); return ((.335 + .22 * u, b[1] - .02, b[2] + .045 - .02 * u), 24 + 8 * u)
@uma
def _A1():
    PU = dict(E=(-.16, .50, -1.00), D=(.34, .50, -.96)); K = {-30: dict(PU, r=6, inc=-19, ag=.14, pE=(-.24, 0))}
    for a in range(9, 94, 13): K[a] = dict(inc=-26, ramp=4, cab=-6); K[a + 6] = dict(inc=-16, ramp=4, cab=2)
    K[97] = dict(inc=9, ramp=3, E=(.62, .3, .75), D=(.55, .45, -.75)); K[108] = dict(inc=-8, ramp=5)
    return Vend((-.13, 0, 0), K, [(-30, GRITO), (30, 'furia'), (58, GRITO), (84, 'medo'), (97, 'susto'), (106, 'grita')], -30, 126, preso=pe_A, tam=.74, base=NO(IS['A1']), treme=.5, anda=False, olhar=[(-30, None), (28, lambda q: pe_A(q)[0]), (56, None), (82, lambda q: pe_A(q)[0]), (98, None)])
GRITO = dict(o='anel', b='grade', s=(-.05, -20), pu=.022, bk=1.25)
def mordida(Q, q, i, forca=1.):
    """the machine holds the toe: dark slot along the wall and black bristles over the shoe"""
    b = ponto(i, anda(q)); r = random.Random(4); X = SAIA; Y = b[1] - .02; w = proj(q, (X, Y, b[2])); k = w[2] / w[1]; f = lambda x, z: tuple(map(float, proj(q, (x, Y, b[2] + z))[0])); L = []
    sl = cur([f(X + .012, -.02), f(X - .012, .02), f(X - .006, .10), f(X + .010, .17), f(X + .022, .09)], True, .9)
    for j in range(8): z = .02 + j * .022; m = .010 * math.sin(q * 1.3 + j * 2); L.append((f(X + .012, z + .012), f(X - .03, z + .006 + m), f(X - .070 + r.uniform(-.014, .014), z - .010 + m)))
    Q.pinta(lambda c: (c.drawPath(sl, F('#0E0C14')), [(c.drawPath(cur(T_), S(k * .014, '#12101A')), c.drawPath(cur(T_), S(k * .006, '#5A5870'))) for T_ in L]))
def pingos(Q, q, P, q0, q1, seed=0):
    """drops of sweat that fly off the head"""
    if not q0 <= q < q1: return
    r = random.Random(seed); L = []
    for j in range(7):
        t = ((q + j * 5) % 24) / 24.; a = r.uniform(-.3, .75) if j % 2 else r.uniform(2.4, 3.4); p, z, f = proj(q, np.array(P, float) + [math.cos(a) * (.34 + .42 * t), 0, math.sin(a) * (.30 + .30 * t) - .25 * t * t]); L.append((p, f / z * .50, 1 - t ** 3, 90 - math.degrees(a)))
    Q.pinta(lambda c: [(c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(g), gota(c, 0, 0, k * 1., al), c.restore()) for p, k, al, g in L])
def A1(Q, q):
    _A1().desenha(Q, q); P = NO(IS['A1'], .24, -.12, .24); b = ponto(IS['A1'], anda(q))
    if q < 104: mordida(Q, q, IS['A1'])
    pingos(Q, q, (-.28, b[1], b[2] + 1.45), -5, 97, 3)
    if q < 96: cintila(Q, q, P, -20, 96, .24, 3, 5, .060)
    if q >= 97: grito_t(Q, q, (.22, b[1] - .12, b[2] + .44), 97, 126, 'CHOMP!', 150, '#FF5A4A')
# ---------------------------------------------------------------- B1: he only knows the first half
@uma
def _B1(): return Vend([(108, (-.62, -1.02, 0)), (133, (-.10, -.92, 0), 'freio')], {108: dict(E=(.44, .2, -.7), D=(.44, .2, -.7), r=60), 131: dict(r=22), 136: dict(D=(.62, .40, .0), inc=3), 149: dict(D=(.42, .35, .62), E=(.52, .3, -.5), cab=6, r=4)}, [(108, 'sorri'), (131, 'duvida'), (140, 'uau'), (149, 'esperto')], 108, 169, calcado=lambda q: ('sujo', 'sujo'), olhar=[(108, None), (127, (.45, -1.6, .2)), (145, None)])
def B1(Q, q):
    _B1().desenha(Q, q)
    if q >= 147: lampada(Q, q, (-.10, -.92, 2.12), 147, 169)
def lampada(Q, q, P, q0, q1):
    """idea bulb"""
    p, z, f = proj(q, P); k = f / z * .17 * salta(q - q0, .9, .4, .6); r = [(math.cos(a), math.sin(a)) for a in np.arange(-3.0, .2, .48)]
    Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.scale(k, k), [(c.drawLine(a * 1.35, b * 1.35, a * 1.75, b * 1.75, S(.24)), c.drawLine(a * 1.35, b * 1.35, a * 1.75, b * 1.75, S(.12, '#FFD23E'))) for a, b in r], c.drawPath(ret(-.36, .70, .36, 1.32, .1), S(.18)), c.drawPath(ret(-.36, .70, .36, 1.32, .1), F('#A8B4C4')), [c.drawLine(-.34, y, .34, y, S(.06)) for y in (.92, 1.12)], c.drawPath(el(0, 0, .92, .92), S(.20)), c.drawPath(el(0, 0, .92, .92), F('#FFE45A', 1, gr((-.25, -.3), 1.2, ['#FFFFFF', '#FFE45A', '#FFB82E'], None))), c.drawPath(cur([(-.28, .55), (-.30, .0), (-.10, .18), (.10, .0), (.30, .18), (.28, .55)]), S(.08, '#C8781E')), c.restore()))
# ---------------------------------------------------------------- close-ups: shoe against the brushes. The lens looks to +x, uphill is on the left
SX, SU = .405, .345
def esfrega(q): return .030 * math.sin(q * .95)
def no_s(P, x, y): return (P[0], P[1] + x * SU, P[2] - y * SU)      # point of the shoe drawing in the world
def cerdas_f(Q, q, P, n=30, larg=.36, seed=1, cor='#2A2834'):
    """bristles that bend over the edge of the shoe (in front of it)"""
    r = random.Random(seed); L = []
    for i in range(n):
        y = -larg / 2 + larg * i / (n - 1) + r.uniform(-.004, .004); a = proj(q, (P[0] - .03, P[1] + y, P[2] + y * SL * .55 + .010))[0]; b = proj(q, (P[0] - .05, P[1] + y - 6 * .0016 * math.cos(q * .95) * r.uniform(.6, 1.3), P[2] + y * SL * .55 - r.uniform(.040, .058)))[0]; L.append((a, b))
    Q.pinta(lambda c: [(c.drawLine(*map(float, a), *map(float, b), S(9, '#12101A')), c.drawLine(*map(float, a), *map(float, b), S(4.5, '#5A5870'))) for a, b in L])
def C1(Q, q):
    b = ponto(IS['C1'], anda(q)); P = (SX, b[1] - .02 + esfrega(q), b[2]); u = lisa((q - 164) / 46.); grande(Q, q, P, SU, lambda c: sapatao(c, 1 - u, q, 'no', .030, True, COURO, u), -1, -2 * math.cos(q * .95)); lama_v(Q, q, lambda a: (SX - .02, ponto(IS['C1'], anda(a))[1] + .08, ponto(IS['C1'], anda(a))[2] + .08), 159, 199, 3, 3)
    if q > 184: cintila(Q, q, no_s(P, .1, -.25), 184, 189, .16, 6, 5, .045)
# ---------------------------------------------------------------- C2: steps off sparkling
@uma
def _C2(): return Vend(plano.lugar_C2, {203: dict(E=(.44, .3, -.6), D=(.44, .3, -.6), r=0), 224: dict(E=(.66, .3, .30), D=(.66, .3, .30), ag=.05, ramp=6), 236: dict(E=(.40, .35, -.40), D=(.70, .3, .55), inc=-5), 245: dict(E=(.70, .3, .40), D=(.50, .35, -.30), inc=5)}, [(203, 'orgulho'), (224, 'feliz'), (244, 'esperto')], 203, 261)
def C2(Q, q):
    P = plano.lugar_C2(q)
    _C2().desenha(Q, q); cintila(Q, q, (P[0], P[1] - .1, P[2] + .10), 214, 261, .34, 8, 2, .10); cintila(Q, q, (P[0], P[1] - .1, P[2] + .9), 227, 261, .65, 5, 9, .09)
# ---------------------------------------------------------------- D1: one dollar
@uma
def _D1(): return Vend((-.18, -1.32, 0), {243: dict(E=(.72, .30, .62), D=(.44, .2, -.7), r=-40), 273: dict(E=(.74, .30, .20), ag=.10, ramp=3), 284: dict(ag=0, E=(.50, .3, -.4), r=-14), 300: dict(E=(.78, .25, -.02), D=(.50, .3, -.4), r=-4, cab=-5), 336: dict(D=(.52, .35, .60), E=(.60, .3, -.30), cab=6, inc=3)}, [(243, 'foco'), (276, 'sorri'), (300, 'esperto'), (336, 'feliz')], 243, 367, olhar=[(243, (-1.28, -1.6, 1.3)), (298, None)])
def D1(Q, q):
    _D1().desenha(Q, q)
    if 273 <= q < 299: poeira(Q, q, (-1.28, -1.6, 1.25), .35, 273, 6, vida=22, cor=('#E8D8C0', '#F6ECDC', '#FFFFFF'))
# ---------------------------------------------------------------- E1, E2: the old shoe shiner
EV = (-.42, YT + 3.95, AH)
@uma
def _E1():
    K = {349: dict(E=(.42, .30, -.55), D=(.44, .35, -.50), r=-6), 390: dict(E=(.70, .3, -.10), r=-26), 414: dict(E=(.44, .3, -.55), r=2)}
    for i, a in enumerate(range(449, 482, 9)): K[a] = dict(K.get(a, {}), v=(.16 if i % 2 else -.16), cab=(5 if i % 2 else -5), ramp=6)
    return bronca('engra', K, [(349, 'cansado'), (390, 'orgulho'), (439, dict(o='fecho', b='triste', s=(.02, 12)))], 349, 485, EV, sem=3, olhar=[(349, None), (387, (-1.6, YT + 4., AH + 2.)), (418, None)])
def E1(Q, q):
    _E1().desenha(Q, q); titulo(Q, q, 418, 474, '$5', xy=(650, 300), t=330, cor='#FF6A5A'); teia(Q, q, (-1.90, YT + 4.22, AH + 1.9), .55)
def teia(Q, q, P, r):
    """cobweb in the corner of the empty chair"""
    def f(c):
        A = [math.radians(a) for a in (0, 22, 45, 68, 90)]; [c.drawLine(0, 0, r * math.cos(a), r * math.sin(a), S(.012, '#FFFFFF', .95)) for a in A]
        for k in (.35, .6, .85): c.drawPath(cur([(r * k * math.cos(a) * (1 if i % 2 == 0 else .9), r * k * math.sin(a) * (1 if i % 2 == 0 else .9)) for i, a in enumerate(np.radians(np.arange(0, 91, 11.25)))]), S(.010, '#FFFFFF', .9))
    sprite(Q, q, P, 1., f, (-.1, .8, -.1, .8), sombra=0, vol=False)
@uma
def _E2():
    return bronca('engra', {467: dict(E=(.42, .30, -.55), D=(.44, .35, -.50), r=-8), 479: dict(D=(.42, .50, .10), r=6, inc=3), 491: dict(D=(.52, .45, .28), cab=-5), 502: dict(D=(.40, .55, .02), cab=5, fr=6)}, [(467, 'cansado'), (479, dict(c='fala', o='lido', s=(.03, 14))), (514, 'bravo')], 467, 531, EV, sem=3, fala=(479, 512))
def E2(Q, q): _E2().desenha(Q, q)
# ---------------------------------------------------------------- F1, F2: everybody laughs and gets in line
@uma
def _F1():
    h = Vend((-.22, -1.30, 0), {513: dict(E=(.44, .3, -.5), D=(.44, .3, -.5), r=8), 540: dict(D=(.62, .3, .62), cab=-6, inc=-3), 592: dict(D=(.46, .45, .10), E=(.60, .3, -.15), cab=6, inc=3)}, [(513, 'esperto'), (562, 'fala'), (597, 'feliz')], 513, 613, olhar=[(513, None), (540, (.8, 4., 6.)), (589, None)])
    a = bronca('viz1', {513: dict(E=(.40, .4, -.45), D=(.40, .4, -.45), r=-40), 585: dict(ag=.10, fr=8), 592: dict(ag=0, fr=-6), 599: dict(ag=.10, fr=8)}, [(513, 'neutro'), (583, 'feliz')], 513, 613, (.62, -1.02, 0), sem=5, olhar=[(513, (-.2, -1.3, 1.5))])
    b = bronca('viz7', {513: dict(E=(.40, .3, -.5), D=(.30, .5, -.05), r=-58), 588: dict(cab=8, fr=6), 595: dict(cab=-4, fr=-4)}, [(513, 'neutro'), (586, 'feliz')], 513, 613, (.98, -1.72, 0), sem=9, U=.58, olhar=[(513, (-.2, -1.3, 1.5))]); return h, a, b
def F1(Q, q): pinta(Q, q, list(_F1()))
FILA = ('viz2', 'viz5', 'papa', 'viz6', 'viz3', 'viz8', 'lili', 'vizinho', 'viz7', 'viz1', 'corr', 'senh', 'eu', 'moderna', 'viz4', 'juiz', 'ruiva', 'riso1')
@uma
def _F2():
    T = [Vend((-.52, -.78, 0), {595: dict(E=(.62, .3, .10), D=(.50, .45, .0), r=196), 611: dict(D=(.66, .4, .2), r=172), 627: dict(E=(.70, .3, .45), D=(.70, .3, .45), r=186, ag=.06)}, [(595, 'feliz')], 595, 650, frente=mao_notas('D', .8))]
    for i, n_ in enumerate(FILA):
        y = -1.75 - i * .78; x = .10 + .10 * math.sin(i * 2.2); a = 595 + i * 1.6
        T.append(bronca(n_, {595: dict(E=(.42, .2, -.75), D=(.42, .2, -.75), r=180 if False else 178 + 10 * math.sin(i)), 611 + i * 2: dict(cab=(-1) ** i * 6), 622 + i: dict(ag=.05)}, [(595, ('sorri', 'feliz', 'uau')[i % 3])], 595, 650, [(595, (x + (1.7 if i % 2 else -1.7) * min(1., i / 2.), y - .3, 0)), (612 + int(i * 1.6), (x, y, 0), 'freio')], U=.50 if n_ in ('lili', 'viz4') else .60, sem=i * 3 + 1))
    return T
def F2(Q, q): pinta(Q, q, _F2())
# ---------------------------------------------------------------- G1: a boot, then a high heel
def G1(Q, q):
    b = ponto(IS['G1'], anda(q)); a1 = lisa((q - 681) / 11.); a2 = lisa((q - 686) / 11.); g = lambda x, fn, U, s: grande(Q, q, (SX, b[1] + x + .026 * math.sin(q * 1.05 + s), b[2] + max(0, .0)), U, fn, -1, -2 * math.cos(q * 1.05 + s))
    if a1 < .99: g(-.02 + .72 * a1, lambda c: bota_g(c, q), .36, 0)
    if a2 > .01: g(-.74 + .72 * a2, lambda c: salto_g(c, q), .36, 1.)
    lama_v(Q, q, lambda a: (SX - .02, ponto(IS['G1'], anda(a))[1] + .08, ponto(IS['G1'], anda(a))[2] + .08), 634, 681, 7, 3); cintila(Q, q, (SX - .02, b[1], b[2] + .10), 636, 681, .16, 5, 4, .045); cintila(Q, q, (SX - .02, b[1], b[2] + .10), 700, 726, .16, 6, 6, .045)
# ---------------------------------------------------------------- G2: the marching band
INSTR = (('banda', trompete, dict(E=(-.02, .5, .02), D=(.26, .5, .04))), ('banda3', bumbo_b, None), ('banda4', pratos, None), ('banda2', tuba, dict(E=(.2, .4, -.45), D=(.2, .4, -.35))))
@uma
def _G2():
    T = []
    for i in range(7):
        n_, inst, mao = INSTR[(1, 0, 3, 2, 1, 3, 0)[i]]; st = plano.passo_em(1.1 + i * 1.2, 750); x = (-.10, .26, -.26)[i % 3]; K = {708: dict(mao or dict(E=(.40, .5, -.55), D=(.40, .5, -.55)), r=(-1) ** i * 6)}
        for k, a in enumerate(713 + round(7.5 * u) for u in range(11)):
            d = dict(ag=.10, inc=(4 if k % 2 else -4), cab=(5 if k % 2 else -5), ramp=4)
            if inst is bumbo_b: d.update(E=(.42, .5, -.30 if k % 2 else -.75), D=(.42, .5, -.75 if k % 2 else -.30))
            if inst is pratos: w = .08 if k % 2 else .55; d.update(E=(w, .5, -.05), D=(w, .5, -.05))
            K[a] = d; K[a + 4] = dict(K.get(a + 4, {}), ag=0, ramp=4)
        T.append(bronca(n_, K, [(708, 'feliz' if inst in (bumbo_b, pratos) else 'foco')], 708, 793, (x, 0, 0), frente=inst, base=NO(st), U=.56, sem=i, anda=False))
    return T
def G2(Q, q): pinta_b(Q, q, _G2()); [nota_m(Q, q, (x, y, z), a, 4, a) for x, y, z, a in ((-.7, 2.2, 2.6, 715), (.8, 2.6, 2.7, 730), (-.6, 3., 3.2, 748), (.7, 2.2, 2.7, 763))]
def pinta_b(Q, q, T):
    """back to front, for people on moving steps"""
    [a.desenha(Q, q) for a in sorted(T, key=lambda a: -proj(q, np.array(a.W[int(np.clip(q - a.q0, 0, a.n - 1))]) + (np.array(a.base(q)) if a.base else 0))[1])]
# ---------------------------------------------------------------- H1: business is booming
@uma
def _H1():
    K = {775: dict(E=(.46, .45, -.46), D=(.34, .50, -.45), r=10, inc=5, pE=(-.18, 0), pD=(.42, 0)), 825: dict(D=(.34, .50, -.45))}
    for k, a in enumerate(range(781, 827, 7)): K[a] = dict(D=(-.02, .60, -.34) if k % 2 == 0 else (.50, .45, -.45), ramp=4, cab=(3 if k % 2 else -3))
    return Vend((-.10, 0, 0), K, [(775, 'uau'), (795, 'feliz')], 775, 833, base=NO(IS['H1']), anda=False, frente=mao_notas('E', .92), olhar=[(775, None)])
def H1(Q, q): b = ponto(IS['H1'], anda(q)); _H1().desenha(Q, q); [moedas(Q, q, a, (.9, b[1], b[2] + 2.5), (-.05, b[1] - .05, b[2] + 1.05), 7, 3, 15, .25, .055, a) for a in (772, 790, 812)]
# ---------------------------------------------------------------- the lace: H2 comes loose, I1 finds the gap, J1 is eaten
PS = lambda q: (lambda b: (SX, b[1] - .075, b[2]))(ponto(_I[0], anda(q)))
GAP = lambda q: (lambda b: (SAIA + .004, b[1] + .150, b[2] - .012))(ponto(_I[0], anda(q)))       # where the lace goes down between step and wall
def caminho(q, P, ate, onda=1.):
    """world points of the loose lace, from the knot over the toe to the gap; ate 0..1 = how much of the way it has gone"""
    G = GAP(q); K = no_s(P, -.02, -.455); W = [K, no_s(P, .12, -.44 - .05 * onda), no_s(P, .34, -.31), (P[0] - .01, P[1] + .19, P[2] + .070 + .012 * math.sin(q * .35) * onda), (P[0] + .055, P[1] + .225, P[2] + .055), (G[0] - .015, G[1] + .005, P[2] + .030), (G[0], G[1], P[2] - .030)]; W = np.array(W, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(W, axis=0), axis=1))]; s = np.linspace(0, max(.03, ate) * d[-1], 22); return [np.array([np.interp(x, d, W[:, j]) for j in range(3)]) for x in s]
def cadarco(Q, q, W, ponta=True, w0=.0085):
    L = [proj(q, w) for w in W]; w = float(np.mean([f / z for _, z, f in L])) * w0; Q.pinta(lambda c: fita_c(c, [tuple(map(float, p)) for p, _, _ in L], w, '#FFF6E0', ponta))
def H2(Q, q):
    _I[0] = IS['H2']
    _I[0] = IS['H2']
    P = PS(q); solto = q >= 873; grande(Q, q, P, SU, lambda c: sapatao(c, 0, q, 'no' if not solto else 'solto', .030), -1)
    if not solto and q >= 842: circulo(Q, q, no_s(P, -.02, -.46), .055, 842, 873, esp=11)
    if solto:
        t = q - 873; cai = lisa(t / 16.); W = caminho(q, P, .16 + .52 * cai + .03 * math.sin(q * .5) * math.exp(-t * .08)); cadarco(Q, q, W); K = no_s(P, -.02, -.455); cadarco(Q, q, [np.array(K), np.array(no_s(P, -.10, -.42 + .06 * cai)), np.array(no_s(P, -.16, -.36 + .16 * cai)), np.array(no_s(P, -.18, -.26 + .18 * cai))])
def I1(Q, q):
    _I[0] = IS['I1']
    _I[0] = IS['I1']
    P = PS(q); grande(Q, q, P, SU, lambda c: sapatao(c, 0, q, 'solto', .030), -1); u = .62 + .38 * lisa((q - 900) / 46.); u += .015 * math.sin(q * .55) * (q < 976); W = caminho(q, P, u, 1. if q < 976 else .3); cadarco(Q, q, W, q < 968); K = no_s(P, -.02, -.455); cadarco(Q, q, [np.array(K), np.array(no_s(P, -.10, -.36)), np.array(no_s(P, -.16, -.20)), np.array(no_s(P, -.18, -.08))])
    if q >= 951: circulo(Q, q, GAP(q), .040, 951, 995, esp=14)
def J1(Q, q):
    _I[0] = IS['J1']
    _I[0] = IS['J1']
    P = PS(q); u = lisa((q - 1070) / 20.); t = .8 * math.sin(q * 2.4) * (q > 1070); grande(Q, q, (P[0], P[1] + .012 * u, P[2]), SU, lambda c: sapatao(c, 0, q, 'solto' if q < 1088 else 'sem', .030), -1, t); K = np.array(no_s(P, -.02, -.455))
    if q < 1095:
        W = caminho(q, P, 1., 0.); n = len(W); k0 = int(n * lisa((q - 1085) / 10.) * .97); W = [w + np.array([0, .004 * math.sin(i * 1.7 + q * 1.6), .010 * math.sin(i * 1.3 - q * 1.5) * min(1, (n - i) / 5.)]) for i, w in enumerate(W)][k0:]
        if len(W) > 2: cadarco(Q, q, W, False)
    grito_t(Q, q, (P[0], P[1] + .06, P[2] + .26), 1076, 1102, 'SLURP!', 150, '#FFD23E')
# ---------------------------------------------------------------- I2: he does not notice
def pe_I(q): b = ponto(IS['I2'], anda(q)); u = lisa((q - 996) / 44.); return ((.17 + .15 * u + .008 * math.sin(q * 1.6) * u, b[1] - .02, b[2] + .03 * u), 10 * u)
@uma
def _I2():
    K = {977: dict(E=(.46, .45, -.46), D=(.34, .50, -.45), r=8, inc=3, pE=(-.20, 0))}
    for k, a in enumerate(range(981, 1026, 7)): K[a] = dict(D=(-.02, .60, -.34) if k % 2 == 0 else (.50, .45, -.45), ramp=4)
    K[1029] = dict(inc=10, ramp=5, D=(.55, .4, -.3)); K[1046] = dict(inc=13, fr=6, ramp=4, D=(.66, .3, .2), E=(.70, .3, -.30)); return Vend((-.10, 0, 0), K, [(977, 'feliz'), (1026, 'confuso'), (1043, 'susto'), (1060, 'medo')], 977, 1069, base=NO(IS['I2']), anda=False, preso=pe_I, laco='solto', frente=mao_notas('E', .92), olhar=[(977, None), (1037, lambda q: pe_I(q)[0])])
def linha_c(Q, q, A, B, w0=.018, mole=.05):
    """tight lace between shoe and gap, seen from the front"""
    A, B = np.array(A, float), np.array(B, float); W = [A + (B - A) * t + np.array([0, 0, -mole * 4 * t * (1 - t)]) for t in np.linspace(0, 1, 8)]; cadarco(Q, q, W, False, w0)
def I2(Q, q): _I2().desenha(Q, q); F_, a = pe_I(q); linha_c(Q, q, (F_[0] + .08, F_[1] - .06, F_[2] + .15), (SAIA - .01, F_[1] - .06, ponto(IS['I2'], anda(q))[2] + .0), .017, .05 * (1 - lisa((q - 1010) / 20.)))
# ---------------------------------------------------------------- J2: the shoe, J3: the pants
def pe_J(q): b = ponto(IS['J2'], anda(q)); u = lisa((q - 1094) / 18.) * .35 + .85 * lisa((q - 1117) / 5.); return ((.325 + .24 * u + .010 * math.sin(q * 2.2) * (q < 1118), b[1] - .02, b[2] + .045), 20 + 14 * u)
@uma
def _J2():
    K = {1091: dict(E=(-.10, .50, -1.08), D=(.42, .50, -1.0), r=6, inc=-10, ag=.14, fr=2, pE=(-.24, 0))}
    for a in range(1095, 1118, 8): K[a] = dict(inc=-18, ramp=3); K[a + 4] = dict(inc=-9, ramp=3)
    K[1119] = dict(inc=14, ramp=3); K[1128] = dict(inc=-4); return Vend((-.12, 0, 0), K, [(1091, 'grita'), (1119, 'susto')], 1091, 1145, tam=.74, base=NO(IS['J2']), anda=False, preso=pe_J, laco='sem', treme=.6, calcado=lambda q: ('limpo', 'limpo' if q < 1121 else None), olhar=[(1091, lambda q: pe_J(q)[0])])
def J2(Q, q):
    _J2().desenha(Q, q); q < 1121 and mordida(Q, q, IS['J2']); b = ponto(IS['J2'], anda(q)); grito_t(Q, q, (.20, b[1], b[2] + .52), 1120, 1145, 'GULP!', 180, '#FF5A4A'); [Q.estrela(*map(float, proj(q, (.46, b[1] - .05, b[2] + .1))[0]), 240 * (1 - (q - 1120) / 7.), '#FFE9A0', 1., 20, 6, .05) for _ in (0,) if 0 <= q - 1120 < 7]
def pe_J3(q): b = ponto(IS['J3'], anda(q)); u = lisa((q - 1127) / 24.); return ((.36 + .05 * u + .01 * math.sin(q * 2.2), b[1] - .02, b[2] + .04), 20) if q < 1156 else None
@uma
def _J3():
    K = {1127: dict(E=(.30, .45, -.78), D=(.30, .45, -.78), r=4, inc=6, ag=.10, pE=(-.22, 0), pD=(.18, 0))}
    for a in range(1131, 1154, 7): K[a] = dict(inc=-8, ramp=3); K[a + 3] = dict(inc=8, ramp=3)
    K[1156] = dict(ag=-.10, pula=.16, E=(.72, .2, .55), D=(.72, .2, .55), inc=0, ramp=3); K[1167] = dict(pula=0, ag=.10, ramp=3); K[1175] = dict(E=(.06, .45, -.95), D=(.06, .45, -.95), ag=.10, ramp=4); return Vend((-.10, 0, 0), K, [(1127, 'grita'), (1156, 'susto'), (1173, 'medo')], 1127, 1190, base=NO(IS['J3']), anda=False, preso=pe_J3, treme=.4, calcado=lambda q: ('limpo', None if q < 1156 else 'meia'), calcas=lambda q: q < 1156)
def J3(Q, q):
    b = ponto(IS['J3'], anda(q)); _J3().desenha(Q, q)
    if 1156 <= q < 1173: u = (q - 1156) / 11.; sprite(Q, q, (.05 + .47 * u, b[1] - .05, b[2] + .85 - .75 * u), .55, lambda c: (c.save(), c.rotate(20 + 45 * u), c.scale(1 - .3 * u, 1 - .15 * u), calca_v(c, q), c.restore()), (-1.6, 1.6, -1.6, 2.2), sombra=0)
    grito_t(Q, q, (-.05, b[1], b[2] + 2.32), 1156, 1190, 'RIIIP!', 190, '#FF5A4A')
# ---------------------------------------------------------------- K1, K2: the reason
def seta_c(Q, q, A, B, q0, q1, cor='#6CE07A', w=.045):
    """fat arrow on the floor from A to B"""
    if not q0 <= q < q1: return
    k = min(1., plano.quica(q - q0, .2, .4, .3)); A, B = np.array(A, float), np.array(B, float); B = A + (B - A) * k; u = (B - A) / (np.linalg.norm(B - A) + 1e-6); n = np.cross(u, [0, 0, 1.]); L = np.linalg.norm(B - A); C_ = B - u * min(.12, L * .5); P_ = [A - n * w * .5, C_ - n * w * .5, C_ - n * w * 1.3, B, C_ + n * w * 1.3, C_ + n * w * .5, A + n * w * .5]; p = pol([tuple(map(float, proj(q, x)[0])) for x in P_]); Q.pinta(lambda c: (c.drawPath(p, S(20)), c.drawPath(p, F(cor))), alfa=min(1, (q1 - q) / 5.))
def K1(Q, q):
    s = anda(q) - anda(1206); seta_c(Q, q, (.22, .34, .03), (.22, .84, .06), 1206, 1253)
    if q >= 1239: cadeado(Q, q, (.52, .55, .15), 1244, 1269)
def cadeado(Q, q, P, q0, q1):
    """padlock: this thing does not move"""
    if not q0 <= q < q1: return
    p, z, f = proj(q, P); k = f / z * .055 * salta(q - q0, .9, .4, .6); Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.scale(k, k), c.drawPath(cur([(-.5, 0), (-.5, -.7), (0, -1.15), (.5, -.7), (.5, 0)]), S(.62)), c.drawPath(cur([(-.5, 0), (-.5, -.7), (0, -1.15), (.5, -.7), (.5, 0)]), S(.28, '#C8D0DE')), c.drawPath(ret(-.9, -.15, .9, 1.2, .2), S(.32)), c.drawPath(ret(-.9, -.15, .9, 1.2, .2), F('#FFC82E', 1, gl((-.9, 0), (.9, 1), ['#FFE89A', '#FFC82E', '#D8901E'], None))), c.drawPath(el(0, .42, .2, .2), F(TR)), c.drawLine(0, .42, 0, .82, S(.2)), c.restore()))
def K2(Q, q):
    b = .10 * math.sin(q * .13); sprite(Q, q, (.44, .02, -.02), .40, lambda c: (c.save(), c.rotate(4 * b * 10), calca_v(c, q), c.restore()), (-1., 1., -.3, 2.2), sombra=0)
    y = -.62; L = [proj(q, (.44, y + .02 * b * i, -.02 - .11 * i))[0] for i in range(4)]; w = proj(q, (.44, y, -.2)); fita = lambda c: fita_c(c, [tuple(map(float, p)) for p in L], w[2] / w[1] * .014, '#FFF6E0', False); Q.pinta(fita); sprite(Q, q, (.44, y + .06 * b, -.36), .42, lambda c: (c.save(), c.translate(.02, .45), c.rotate(-26 + 60 * b), sapatao(c, 0, q, 'solto', .034, False), c.restore()), (-.9, .9, -.6, 1.2), sombra=0)
    titulo(Q, q, 1280, 1295, 'GAP', xy=(470, 330), t=230, cor='#FFD23E'); cintila(Q, q, (.44, y, -.22), 1257, 1304, .16, 4, 8, .05)
def L1(Q, q): cintila(Q, q, lambda k: (SAIA - .05, ponto(IS['L1'], anda(k))[1] + .18, ponto(IS['L1'], anda(k))[2] + .17), 1394, 1441, .16, 4, 8, .035)
# ---------------------------------------------------------------- L2: the spider
def ar_L2(q): t = (q - 1356) / 22.; return 4 * .40 * t * (1 - t) if 0 < t < 1 else 0.
@uma
def _L2():
    K = {1286: dict(E=(.30, .50, -.30), D=(.40, .2, -.75), r=10), 1318: dict(cab=5), 1341: dict(cab=-6, r=14), 1352: dict(ag=.16, ramp=3), 1356: dict(ag=-.1, E=(.75, .2, .60), D=(.75, .2, .60), ramp=3), 1385: dict(ag=.14, ramp=3), 1392: dict(ag=0, E=(.62, .3, .1), D=(.62, .3, .1))}
    return Vend((0, .1, 0), K, [(1286, 'calmo'), (1327, 'duvida'), (1346, 'confuso'), (1353, 'susto'), (1361, 'grita'), (1390, 'medo')], 1286, 1397, quem=('eu', 'eu'), cor=AZUS, tam=.50, frente=lambda c, s, q: tem_caneca('E', 1.4)(c, s, q) if q < 1356 else None, olhar=[(1286, None), (1341, (.25, .0, .2)), (1364, None)], base=lambda q: (0, 0, ar_L2(q)), calcado=lambda q: ('meia', 'meia'))
def L2(Q, q):
    u = lisa((q - 1292) / 40.); a = (.95 - .72 * u, -.02, .10 + .0 * u); h = .16 * lisa((q - 1335) / 12.); t = max(0, q - 1357)
    if q < 1357: P = (a[0] - .02 * lisa((q - 1335) / 12.), a[1] - .08, .16 + h)
    else: P = (.17 + .055 * t, -.10, .29 + .075 * t - .0032 * t * t)
    _L2().desenha(Q, q); sprite(Q, q, (P[0], P[1], P[2]), .23, lambda c: (c.save(), c.rotate(t * 24), aranha(c, 0, 0, 1., q, -1), c.restore()), (-1.6, 1.6, -1.6, 1.6), sombra=0, frente=.3)
    if t: grito_t(Q, q, (-.84, 0, 1.02), 1361, 1392, 'AAAH!', 125, '#FF5A4A')
# ---------------------------------------------------------------- L3: tickled back to the middle
def x_L3(q): return .20 - .30 * lisa((q - 1467) / 16.) 
@uma
def _L3():
    K = {1423: dict(E=(.44, .2, -.75), D=(.66, .3, -.30), r=4, pD=(.20, 0), pE=(-.16, 0)), 1453: dict(pD=(.14, -.22), cab=6, E=(.55, .3, -.1), inc=-5, ramp=4), 1460: dict(pD=(.18, -.05), inc=3, ramp=3), 1465: dict(pD=(.08, -.26), inc=-7, E=(.62, .3, .15), D=(.62, .3, .15), ramp=3), 1481: dict(pD=(.16, 0), inc=0, E=(.44, .2, -.75), D=(.44, .2, -.75))}
    return Vend(lambda q: (x_L3(q), 0, 0), K, [(1423, 'neutro'), (1443, 'calmo'), (1452, 'susto'), (1459, 'feliz'), (1482, 'orgulho')], 1423, 1501, quem=('viz2', 'viz2'), cor=('#7AE0C8', '#1FA383', '#0E5442'), tam=.50, base=NO(IS['L3']), anda=False, U=.60)
def L3(Q, q):
    b = ponto(IS['L3'], anda(q)); _L3().desenha(Q, q)
    if 1453 <= q < 1472: [grito_t(Q, q, (.10 + .25 * i, b[1], b[2] + 1.05 + .28 * i), 1456 + 6 * i, 1474, 'HA!', 100, '#FFD23E') for i in range(3)]
    seta_c(Q, q, (.40, b[1] - .22, b[2] + .16), (.0, b[1] - .22, b[2] + .16), 1469, 1492, '#6CE07A', .07)
# ---------------------------------------------------------------- M1: everybody leans in
@uma
def _M1():
    T = [Vend((-.12, 0, 0), {1483: dict(E=(.36, .35, .22), D=(.36, .35, .22), r=-38), 1510: dict(E=(.24, .40, .30), D=(.24, .40, .30), cab=6, ag=.08), 1545: dict(E=(.66, .3, .5), D=(.66, .3, .5), cab=0, r=-6, ramp=6)}, [(1483, 'triste'), (1508, 'medo'), (1545, 'grita')], 1483, 1574, base=lambda q: (1.04, -.70, 0), calcado=lambda q: ('limpo', 'meia'), calcas=lambda q: False, anda=False, U=.58)]
    for i, n_ in enumerate(('viz1', 'viz7', 'viz5', 'papa', 'viz3', 'viz6', 'viz8')):
        st = plano.passo_em(1.6 + i * .8, 1532); T.append(bronca(n_, {1483: dict(E=(.55, .3, -.2), D=(.62, .3, .05), r=6, inc=12, pE=(-.04, 0), pD=(.44, 0)), 1505 + i * 3: dict(inc=18), 1529 + i * 2: dict(inc=11), 1551 + i: dict(inc=18)}, [(1483, ('feliz', 'sorri')[i % 2])], 1483, 1574, (.10, 0, 0), base=NO(st), U=.58, sem=i * 2 + 1, anda=False))
    return T
def M1(Q, q): pinta_b(Q, q, _M1())
# ---------------------------------------------------------------- N1, N2: the red button
@uma
def _N1():
    P = lambda q: (-.90, YT + 1.75 - .42 * lisa((q - 1573) / 16.), AH); m = lambda q: (BOT2[0] - .02, BOT2[1] + .10 + .30 * (1 - lisa((q - 1593) / 5.)), BOT2[2] + .05 + .55 * (1 - lisa((q - 1592) / 6.)))
    return bronca('engra', {1556: dict(E=(.42, .30, -.55), D=(.44, .35, -.50), r=34, wD=0), 1582: dict(D=(.40, .5, .8), fr=-6), 1591: dict(wD=1, ramp=4), 1599: dict(fr=14, ag=.12, ramp=3), 1616: dict(fr=6)}, [(1556, 'bravo'), (1587, 'furia'), (1604, 'bravo'), (1620, 'orgulho')], 1556, 1645, P, sem=3, liD=m, anda=False, olhar=[(1556, (BOT2[0], BOT2[1], AH + .6))])
def N1(Q, q):
    _N1().desenha(Q, q)
    if q >= 1601: poeira(Q, q, (BOT2[0], BOT2[1] + .15, BOT2[2]), .25, 1601, 5, vida=16, cor=('#FFE9A0', '#FFF6DC', '#FFFFFF')); grito_t(Q, q, (-.70, YT + .35, AH + 1.95), 1602, 1645, 'STOP!', 210, '#FF4A3E')
@uma
def _N2():
    T = [Vend((-.12, 0, 0), {1627: dict(E=(.24, .40, .30), D=(.24, .40, .30), r=0)}, [(1627, 'triste')], 1627, 1699, base=lambda q: (-.10, .1, 0), calcado=lambda q: ('limpo', 'meia'), calcas=lambda q: False, anda=False, U=.58)]
    return T + [bronca(n_, {1627: dict(E=(.42, .2, -.75), D=(.42, .2, -.75), r=(-1) ** i * 20), 1638 + i: dict(cab=(-1) ** i * 7)}, [(1627, ('confuso', 'duvida')[i % 2])], 1627, 1699, (.02, 0, 0), base=NO(plano.passo_em(1.6 + i * .8, 1532)), U=.58, sem=i, anda=False) for i, n_ in enumerate(('viz1', 'viz7', 'viz5', 'papa', 'viz3', 'viz6', 'viz8'))]
def N2(Q, q):
    pinta_b(Q, q, _N2()); T_, B_ = (-.62, YT + .3, AH + .75), (.66, -.55, .62); botao_v(Q, q, T_, 1646, 1699, .50); botao_v(Q, q, B_, 1669, 1699, .40)
    [grito_t(Q, q, (P[0] + d, P[1], P[2] + (.15 if d < 0 else .95)), a, 1674 if x == 'TOP' else 1699, x, 120, '#FFD23E') for P, a, x, d in ((T_, 1647, 'TOP', -2.5), (B_, 1675, 'BOTTOM', 2.5))]
# ---------------------------------------------------------------- P1: how to ride
@uma
def _P1(): return Vend((0, 0, 0), {1681: dict(E=(.42, .2, -.75), D=(.42, .2, -.75), r=0, pE=(-.17, 0), pD=(.17, 0)), 1724: dict(D=(.62, .3, .45), cab=6)}, [(1681, 'neutro'), (1716, 'sorri'), (1737, 'feliz')], 1681, 1766, quem=('eu', 'eu'), cor=AZUS, tam=.56, base=NO(IS['P1']), anda=False)
def P1(Q, q):
    b = ponto(IS['P1'], anda(q)); _P1().desenha(Q, q); [seta_c(Q, q, (s * .46, b[1] - .28, b[2] + .02), (s * .24, b[1] - .28, b[2] + .02), 1698, 1721, '#6CE07A', .05) for s in (-1, 1)]; tique(Q, q, (.0, b[1] - .3, b[2] + .55), 1709, 1733, .16); cintila(Q, q, (.12, b[1] - .1, b[2] + .22), 1730, 1766, .12, 4, 3, .07); tique(Q, q, (.36, b[1], b[2] + .42), 1738, 1766, .15)
# ---------------------------------------------------------------- O1: half price
CAD = (ESTANDE[0], ESTANDE[1] + .22, AH + .66)
@uma
def _O1():
    h = Vend((CAD[0], CAD[1], CAD[2]), {1748: dict(E=(.36, .45, -.50), D=(.36, .45, -.50), r=4, ag=.52, fr=-6, pE=(-.17, 0), pD=(.17, 0)), 1777: dict(cab=8), 1790: dict(cab=-4)}, [(1748, 'triste'), (1782, 'cansado')], 1748, 1815, pes='sentado', anda=False, sombra=0, U=.56, Lp=1.0, calcado=lambda q: ('limpo', 'meia'), calcas=lambda q: False)
    v = bronca('engra', {1748: dict(E=(.44, .3, -.5), D=(.44, .35, -.50), r=-30), 1761: dict(E=(.62, .45, -.25), cab=-5, fr=6), 1781: dict(D=(.50, .4, .35), E=(.44, .3, -.5), r=-8, cab=6, fr=0)}, [(1748, 'esperto'), (1760, dict(c='fala', o='ponto')), (1803, 'feliz')], 1748, 1815, (EV[0] - .02, EV[1] - .15, AH), sem=3, fala=(1760, 1804), olhar=[(1748, (CAD[0], CAD[1] - .5, AH + .8)), (1781, None)]); return h, v
def O1(Q, q): h, v = _O1(); h.desenha(Q, q, frente=.75); v.desenha(Q, q); titulo(Q, q, 1786, 1808, '$2.50', xy=(540, 300), t=230, cor='#6CE07A')
# ---------------------------------------------------------------- Q1: the poster shows the first picture of the film, the lens goes in
ARQ = os.path.join(plano.H, 'quadro0.jpg')
@uma
def _foto(): a = cv2.imread(ARQ); return None if a is None else a[:, :, ::-1].astype(np.float32) / 255
def cartaz(Q, q):
    a = _foto()
    if a is None: return
    w, h = plano.CZW / 2, plano.CZW * 8 / 9; X, Y, Z_ = plano.CZ; C4 = [proj(q, (X + s * w, Y - .010, Z_ + t * h)) for s, t in ((-1, 1), (1, 1), (1, -1), (-1, -1))]; d = np.float32([p * Q.e for p, _, _ in C4]); e = max(np.linalg.norm(d[1] - d[0]) / a.shape[1], 1e-3); b = cv2.GaussianBlur(a, (0, 0), .45 / e) if e < .7 else a; G = cv2.getPerspectiveTransform(np.float32([(0, 0), (a.shape[1], 0), (a.shape[1], a.shape[0]), (0, a.shape[0])]), d); H_, W_ = Q.a.shape[:2]; im = cv2.warpPerspective(b, G, (W_, H_), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); m = np.zeros((H_, W_), np.float32); cv2.fillPoly(m, [np.round(np.clip(d, -20000, 20000) * 16).astype(np.int32)], 1., cv2.LINE_AA, 4); z = float(np.mean([c[1] for c in C4]))
    if Q.z is not None: m = m * np.clip((Q.z - (z - .12)) / .05, 0, 1)
    m = m[..., None]; Q.a[:] = Q.a * (1 - m) + im * m
@uma
def _Q1(): return Vend((.42, -1.25, 0), {1797: dict(E=(.06, .45, -.95), D=(.06, .45, -.95), r=30, ag=.05), 1837: dict(cab=7), 1850: dict(r=6, cab=-3)}, [(1797, 'triste'), (1849, 'cansado')], 1797, 1903, calcado=lambda q: ('limpo', 'meia'), calcas=lambda q: False, anda=False, olhar=[(1797, plano.CZ), (1850, None)])
def Q1(Q, q):
    cartaz(Q, q)
    if q < 1898: _Q1().desenha(Q, q)
