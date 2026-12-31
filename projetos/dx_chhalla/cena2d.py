# cena2d.py : the driver, the ring and the wedding, one function per scene
from dx_chhalla2d import *
NQ = plano.NQ; lisa = plano.lisa
CLARO, OURO, TARDE, NOITE_ = (1.02, .98, .95), (1.05, .97, .92), (1.03, .94, .92), (1.02, .97, .98)
FOCO = dict(o='lido', b='linha', s=(-.01, 6)); PAZ = dict(o='dorme', b='sorriso', s=(-.03, -4))
BOLA = (-.44, .46, ZS + .115)
def drv(K, caras, q0, q1, u, pos=lambda q: 0., **k):
    """the driver sits on the step of his engine and knits. u(q) = how far the sweater is"""
    KK = {q0 - 30: dict(r=k.pop('r', 178), ag=.52, fr=k.pop('fr0', 2))}; 
    for a, b in K.items(): KK.setdefault(a, {}).update(b)
    fr = k.pop('frente', None) or trico(u, 1.12, BOLA); return Ator('drv', [(q0, BANCO)], KK, caras, q0, q1, U=.62, sem=2, pes='sentado', Lp=1.12, sombra=0, anda=False, frente=junta(oculos_l(), fr), **k)
def colo(c, s, u):
    """the knitting lies on his lap"""
    malha_t(c, float(s.N[0] - s.Hc[0]), float(s.N[1] - s.Hc[1]) + .50, .80, u)
def povo(L, q0, q1, caras, soco_=True, alvo=(.3, .5, 1.9), **k):
    """angry wedding guests: L = (name, x, y, z, size, turn)"""
    T = []
    for i, (n, x, y, z, U_, r) in enumerate(L): K = {q0 - 20: dict(r=r, E=(-.48, .30), D=(.58, -.1))}; soco_ and soco(i, q0 - 14, (q1 - q0) // 15 + 2, K, 'D' if i % 2 else 'E'); T.append(Ator(n, [(q0, (x, y, z))], K, [(a + (i * 3 if a > q0 else 0), f[i % len(f)] if isinstance(f, tuple) else f) for a, f in caras], q0, q1, U=U_, sem=i * 3 + 5, olhar=[(q0 - 20, alvo)], **k))
    return T
# ---------------------------------------------------------------- A1: a train full of wedding guests waits, he knits
@uma
def _A1():
    d = drv(maos_t(-28, 150), [(-30, FOCO), (52, PAZ)], -9, 138, .22, olhar=[(-30, (.26, 2.2, 1.6)), (84, (.2, 4.4, 2.4)), (104, (.26, 2.2, 1.6))])
    a = Ator('abba', [(-9, (1.98, .30, ZP))], soco(0, -20, 11, {-30: dict(r=-128, E=(-.62, .10), D=(.6, -.2), fr=8)}, 'E', 14), [(-30, 'grita'), (44, 'furia'), (62, 'grita')], -9, 138, U=.64, sem=4, frente=lambda c, s, q: grito_l(c, s, q, -9, 44, 1), olhar=[(-30, (.26, .5, 2.0))])
    T = povo((('dulha2', 2.72, -.45, ZP, .62, -140), ('pk1', 2.15, -1.25, ZP, .61, -150), ('mu1', 3.25, -1.55, ZP, .60, -150), ('rap', 2.55, -2.45, ZP, .62, -155), ('mu3', 3.05, -3.2, ZP, .60, -155), ('pk2', 2.2, -3.9, ZP, .61, -160), ('pk3', -1.95, .45, -.40, .61, 140), ('mu2', -2.45, -.6, -.45, .60, 150), ('mino', -.92, 1.35, -.22, .47, 150)), -9, 138, [(-30, ('triste', 'grita', 'bravo', 'furia'))]); return d, a, T
def A1(Q, q):
    amb(CLARO); d, a, T = _A1(); pinta2(Q, q, T); novelo(Q, q, BOLA, gira=q * 3); d.desenha(Q, q); a.desenha(Q, q); balao(Q, q, (780, 400), 225, 76, 134, nuvem_anel, (BANCO[0] - .10, BANCO[1], 2.60))
# ---------------------------------------------------------------- B1: the sun goes down, the bride will not wait
def coracao_p(q):
    """thought: heart with the bride, it breaks at 'toot'"""
    def f(c):
        t = lisa((q - 219) / 8.); g = skia.Path()
        for s in (-1, 1):
            c.save(); c.translate(s * .10 * t, .05 * t); c.rotate(s * 13 * t); cl = pol([(0, -1.2), (.10, -.55), (-.09, -.30), (.10, -.02), (-.08, .22), (.06, .45), (0, 1.2), (s * 1.6, 1.2), (s * 1.6, -1.2)]) if t > 0 else pol([(0, -2), (0, 2), (s * 2, 2), (s * 2, -2)]); c.save(); c.clipPath(cl, doAntiAlias=True); coracao(c, 0, .02, .64, '#1A1420'); coracao(c, 0, .0, .585, '#F0405A')
            if t < .02: pass
            c.restore(); c.restore()
        c.save(); c.translate(-.02, .02 + .7 * t * t); c.rotate(20 * t); c.scale(.42 * (1 - .4 * t), .42 * (1 - .4 * t)); p = D(ang=-4, vira=.05, sobe=0, q=0, hp=0, cara=dict(o='feliz', b='dentes', s=(-.03, -6)) if t == 0 else dict(o='lido', b='triste', s=(.03, 22)), reb=(1, 1, 0, 1)); cabeca(c, EL['dulhan'], p); c.restore()
    return f
@uma
def _B1():
    h = Ator('dulha2', [(120, (3.02, 4.95, ZP + .02))], {120: dict(r=-150, ag=.52, E=(.30, .50, -.55), D=(.30, .50, -.55)), 152: dict(D=(.62, .30, .10), ramp=8), 172: dict(D=(.30, .5, -.5), r=22, ramp=10), 208: dict(E=(.12, .50, .10), D=(.12, .50, .10), fr=10), 226: dict(fr=18)}, [(120, 'triste'), (150, 'medo'), (186, 'triste'), (218, 'susto'), (232, 'triste')], 120, 254, U=.62, sem=3, pes='sentado', Lp=1.12, anda=False, olhar=[(120, (-60, 60, 18)), (170, (4.6, 2.6, 1.7)), (206, None)], frente=lambda c, s, q: lagrimas(c, s, q, 228, 260))
    m = Ator('mino', [(120, (4.12, 5.85, ZP + .02))], {120: dict(r=30, ag=.52, E=(.30, .5, -.5), D=(.30, .5, -.5)), 196: dict(E=(.6, .1, .6), D=(.6, .1, .6), ramp=9), 226: dict(E=(.30, .5, -.5), D=(.30, .5, -.5))}, [(120, 'cansado'), (196, dict(o='fecho', b='grito', s=(-.02, -10))), (228, 'cansado')], 120, 254, U=.48, sem=8, pes='sentado', Lp=1.12, anda=False, olhar=[(120, (-60, 60, 18)), (176, (3., 5., 1.9))]); return [h, m]
def B1(Q, q):
    amb(TARDE); halo(Q, q, (-430., 414., 118.), 90., '#FFD08A', .55); pinta2(Q, q, _B1()); balao(Q, q, (640, 430), 225, 178, 248, coracao_p(q), (3.0, 4.95, ZP + 1.72))
# ---------------------------------------------------------------- C1: "the line is empty!"
@uma
def _C1():
    a = Ator('abba', [(236, (.42, 4.85, -.20))], {236: dict(r=4, E=(-.62, .30), D=(.60, .20)), 262: dict(E=(.70, .10, .60), D=(.70, .10, .60), ag=.10, ramp=5), 276: dict(ag=0, E=(-.60, .2)), 288: dict(r=26, D=(.90, -.42, -.05), E=(-.56, .10), inc=-5, ramp=6), 304: dict(D=(.86, -.46, .12)), 318: dict(D=(.92, -.42, -.08)), 334: dict(E=(.72, -.10, .10), D=(.72, .10, .10), r=0, inc=0, ag=.12, ramp=5), 346: dict(ag=0)}, [(236, 'bravo'), (258, 'grita'), (292, 'confuso'), (306, 'grita'), (334, 'furia')], 236, 360, U=.66, sem=4, olhar=[(236, (-.4, .6, 1.9)), (288, (-3., 40., 1.5)), (304, (-.2, .6, 1.9)), (320, (-3., 40., 1.5)), (333, (-.2, .6, 1.9))]); return a
def C1(Q, q): amb(CLARO); _C1().desenha(Q, q)
# ---------------------------------------------------------------- D1: "Ek chhalle ke liye!" and he only knits
@uma
def _D1():
    d = drv(maos_t(330, 520), [(330, FOCO), (353, dict(o='fecho', b='linha', s=(.0, 6))), (386, FOCO), (446, PAZ)], 342, 506, lambda q: .30 + .12 * lisa((q - 400) / 90.), treme=0., fr0=2, olhar=[(312, (.26, 2.2, 1.6)), (404, (1.8, .4, 2.6)), (430, (.26, 2.2, 1.6))])
    K = {320: dict(r=-106, fr=20, E=(-.44, -.05), D=(.44, -.05)), 353: dict(fr=30, E=(.78, .20, -.12), D=(.78, .20, -.12), ramp=4), 386: dict(fr=16), 412: dict(fr=2, E=(.20, .50, -.36), D=(.20, .50, -.30), ramp=8), 440: dict(cab=5), 470: dict(cab=-5)}
    a = Ator('abba', [(342, (1.95, .02, ZP))], K, [(320, 'furia'), (352, dict(o='anel', b='falo', s=(.045, 26), pu=.024)), (384, 'furia'), (414, 'confuso'), (440, 'bravo')], 342, 506, U=.66, sem=4, fala=(352, 383), frente=lambda c, s, q: grito_l(c, s, q, 354, 384, 1), olhar=[(320, (.26, .5, 1.95)), (416, (.3, .9, 1.55))]); return d, a
def D1(Q, q): amb(CLARO); d, a = _D1(); a.desenha(Q, q); novelo(Q, q, BOLA, gira=q * 3); d.desenha(Q, q); (Q.q if False else None)
# ---------------------------------------------------------------- E1: the golden ring, on his knees
@uma
def _E1():
    d = drv({**maos_t(470, 556), 556: dict(E=(.22, .54, -.36), D=(.22, .54, -.36)), 578: dict(D=(.55, .55, .02), ramp=8), 604: dict(D=(.50, .50, .10))}, [(470, FOCO), (556, 'duvida'), (582, 'confuso')], 488, 622, .62, frente=junta(trico(.62, .80, BOLA, quando=lambda q: q < 574), lambda c, s, q: colo(c, s, .62) if q >= 574 else None), olhar=[(460, (.26, 2.2, 1.6)), (552, (1.3, .5, 1.75))])
    h = Ator('dulha2', [(478, (3.3, .35, ZP)), (512, (1.72, .16, ZP))], {470: dict(r=-90, E=(-.5, .5), D=(.5, .5)), 512: dict(r=-118, ag=.60, E=(.10, .60, -.10), D=(.10, .60, -.10), ramp=9), 534: dict(E=(.02, .72, .12), D=(.30, .60, .0), fr=6), 566: dict(E=(.02, .74, .22), D=(.30, .62, .10), fr=10)}, [(470, 'triste'), (522, 'medo'), (548, dict(o='anel', b='sorriso', s=(-.05, -18)))], 488, 622, U=.62, sem=3, frente=tem_ouro('E', .10, quando=lambda q: 508 <= q, caixa_=True, dy=0), olhar=[(470, (.26, .5, 1.9))])
    a = Ator('abba', [(488, (2.55, -.75, ZP))], {470: dict(r=-160, E=(.20, .5, -.34), D=(.20, .5, -.30)), 540: dict(cab=6)}, [(470, 'bravo'), (546, 'duvida')], 488, 622, U=.64, sem=4, olhar=[(470, (1.3, .4, 1.7))]); return d, h, a
def E1(Q, q):
    amb(TARDE); d, h, a = _E1(); a.desenha(Q, q); novelo(Q, q, BOLA, gira=0); d.desenha(Q, q); h.desenha(Q, q)
    x, y = mao_de(h, 'E'); p = h.m.p0 + h.m.M @ (h.Hc + np.array([x, y - .30]))
    if q >= 520 and (q // 5) % 3 != 2: Q.estrela(float(p[0]), float(p[1]), h.m.D * (.30 + .08 * math.sin(q * .7)), '#FFF6C8', .95, q * 4, 6, .05)
# ---------------------------------------------------------------- F1: into the pocket, "not this one"
@uma
def _F1():
    fr = junta(lambda c, s, q: colo(c, s, .66), tem_ouro('D', .10, quando=lambda q: q < 661, dy=-.14))
    return drv({590: dict(E=(.34, .42, -.62), D=(.34, .52, .16)), 626: dict(D=(.24, .52, .20), cab=5), 645: dict(D=(-.02, .46, -.36), cab=0, ramp=6), 664: dict(D=(.0, .46, -.34)), 676: dict(D=(.62, .40, -.02), ramp=6), 690: dict(D=(.60, .40, .10)), 706: dict(D=(.58, .44, .28), cab=7, ramp=4), 713: dict(cab=-7, ramp=4), 720: dict(cab=7, D=(.50, .46, .28), ramp=4), 727: dict(cab=-7, ramp=4), 734: dict(cab=0)}, [(590, 'duvida'), (628, 'uau'), (646, PAZ), (678, dict(o='ponto', b='falo', s=(-.02, -2))), (704, dict(o='lido', b='canto', s=(-.02, 4)))], 604, 752, .66, r=196, frente=fr, olhar=[(580, (-.15, 1.4, 2.1)), (646, (-.3, 1.2, 1.4)), (672, (-.6, 3.2, 1.9)), (704, (.6, 3., 2.)), (712, (-1.8, 3., 2.)), (720, (.6, 3., 2.)), (728, (-.6, 3.2, 1.9))], fala=(678, 730))
def F1(Q, q):
    amb(TARDE); d = _F1(); d.desenha(Q, q); x, y = mao_de(d, 'D'); p = d.m.p0 + d.m.M @ (d.Hc + np.array([x, y - .30]))
    if q < 650 and (q // 5) % 3 != 2: Q.estrela(float(p[0]), float(p[1]), d.m.D * .24, '#FFF6C8', .95, q * 4, 6, .05)
    if 660 <= q < 670: p = d.m.p0 + d.m.M @ (d.Hc + np.array([x, y])); Q.estrela(float(p[0]), float(p[1]), d.m.D * .45 * (1 - (q - 660) / 10.), '#FFE27A', 1., q * 9, 6, .05)
    balao(Q, q, (300, 360), 215, 700, 748, nuvem_anel, (BANCO[0] + .15, BANCO[1], 2.66))
# ---------------------------------------------------------------- G1: the father drives
@uma
def _G1():
    def P(q): a = lisa((q - 738) / 26.); b = lisa((q - 790) / 12.); return (-2.0 + .72 * a + 1.42 * b + .02 * math.sin(q * 1.9) * (764 < q < 792), -.92 + .22 * b, .15)
    f = lambda q: ponta_l(plano.puxa_G(q))
    return Ator('abba', P, {734: dict(r=112, E=(.62, .30, -.1), D=(-.40, .5) if False else (.45, .5)), 764: dict(r=128, D=(.4, .5, -.1), E=(.78, .30, .05), inc=-6, ag=.05), 774: dict(inc=5, E=(.70, .3, .30), ramp=4), 783: dict(inc=-6, E=(.78, .3, .05), ramp=4), 792: dict(r=164, inc=0, ag=0), 803: dict(wE=1, wD=1, r=176, fr=8, ramp=6), 818: dict(fr=-12, ag=.12, ramp=5), 831: dict(fr=-22, ag=.05, ramp=3), 842: dict(fr=0)}, [(734, 'furia'), (764, dict(o='fecho', b='grade', s=(.03, 14))), (794, 'esperto'), (814, 'furia'), (830, 'uau')], 734, 855, U=.60, sem=4, anda=False, liE=lambda q: f(q) + [.07, .02, .02], liD=lambda q: f(q) + [-.07, .02, .02], olhar=[(734, (.4, .3, 1.4)), (822, (.2, 9., 1.6))])
def G1(Q, q):
    amb((1.02, .98, .96)); a = _G1(); a.desenha(Q, q)
    if q >= 804: p, z, f = proj(q, ponta_l(plano.puxa_G(q))); k = f / z * .085; Q.pinta(lambda c: [(c.drawPath(el(float(p[0]) + s * k * .95, float(p[1]) + k * .15, k * .72, k * .62), F(MAO_)), c.drawPath(el(float(p[0]) + s * k * .95, float(p[1]) + k * .15, k * .72, k * .62), S(k * .20))) for s in (-1, 1)], alfa=lisa((q - 804) / 4.))
    if 827 <= q < 836: p = proj(q, ponta_l(1.))[0]; Q.estrela(float(p[0]), float(p[1]), 260 * (1 - (q - 827) / 9.), '#FFE9A0', 1., q * 8, 7, .05)
    poeira(Q, q, (-1.15, -.6, 1.2), .5, 792, 8, vida=20, cor=('#D8C0A8', '#F2E2CC', '#FFFFFF'), alfa=.7)
# ---------------------------------------------------------------- H1: dancing towards the dark tunnel
@uma
def _H1():
    B_ = lambda q: (0, plano.pos_H(q), 0); T = []
    for i, (n, x, y, U_) in enumerate((('mu1', .62, -19.2, .60), ('pk1', -.70, -18.4, .62), ('mu3', .15, -17.5, .60), ('rap2', .85, -16.7, .62), ('pk3', -.80, -16.3, .62), ('mu2', .05, -15.4, .60), ('pk2', .80, -14.8, .62), ('mino', -.15, -20.1, .47))): T.append(Ator(n, [(837, (x, y, ZW))], danca(i, 837, 990, 38), [(830, 'feliz' if i % 3 else dict(o='feliz', b='aberta', s=(-.04, -6)))], 837, 974, U=U_, sem=i * 3 + 1, base=B_))
    T.append(Ator('rap', [(837, (-.72, -19.6, ZW))], bate(815, 990, 7, {810: dict(r=40)}), [(830, 'feliz')], 837, 974, U=.63, sem=7, base=B_, meio=dhol, frente=baquetas)); return T
def H1(Q, q):
    amb(TARDE); T = _H1(); pinta2(Q, q, T); o = plano.pos_H(q); confete(Q, q, 846, (0, o - 18., 3.1), 60, (2.6, 3.), 1.6, 3, 128); nota_m(Q, q, (-.6, o - 18.6, 3.0), 852, 5, 2, 60); nota_m(Q, q, (.4, o - 17., 3.1), 900, 5, 5, 60)
# ---------------------------------------------------------------- I1: he runs, climbs in, brakes
JW = lambda x, pos: (lambda q: [(x, pos(q) - 1.62 - .40, 2.46), (x, pos(q) - 1.62 + .40, 2.46)])
@uma
def _I1():
    p = plano.pos_I; h = Ator('drv', plano.her_I, {940: dict(r=180, E=(-.55, .45), D=(.55, .45), fr=8), 996: dict(wE=1, ramp=7, D=(.60, .2, .3)), 1026: dict(wE=0, E=(-.4, .5), ramp=5)}, [(940, 'grita'), (984, FOCO), (1012, 'furia')], 956, 1050, U=.62, sem=2, liE=lambda q: (1.60, p(q) - 2.40, 2.05), frente=oculos_l(), olhar=[(940, lambda q: (1.5, p(q) - 1.6, 2.6)), (1010, None)])
    a = AtorW('abba', lambda q: (1.60 - .34 * lisa((q - 1058) / 8.), p(q) - 1.60, 1.42), soco(0, 950, 5, {940: dict(r=132, fr=12, E=(-.50, .28), D=(.6, -.1))}) | {1034: dict(r=116, fr=8, D=(.55, .2), ramp=8), 1054: dict(r=140, fr=34, inc=6, ramp=3)}, [(940, dict(o='feliz', b='aberta', s=(-.04, -6))), (1010, 'confuso'), (1030, 'susto'), (1052, 'grita')], 956, 1093, U=.62, sem=4, sombra=0, anda=False, extra=dict(pernas=[]), peitoril=JW(1.52, p), olhar=[(940, (3., 24., 2.6)), (1008, lambda q: (3.0, p(q) - 2.2, 2.0)), (1050, (2., 26., 2.))]); return h, a
def I1(Q, q):
    amb(TARDE); h, a = _I1(); p = plano.pos_I
    if q < 1046: h.desenha(Q, q)
    if q < 1066: a.desenha(Q, q, frente=1.6)
    if q < 1000: poeira(Q, q, lambda k: tuple(np.array(plano.her_I(k)) + [0, -.25, .02]), .32, 956, 1, cont=(956, 1000), vida=14, cor=('#D8B8A8', '#F2DCCC', '#FFFFFF'), vz=.5, alfa=.55)
    for s in (-1, 1):
        for dy in (-1.9, -3.9): faiscas(Q, q, lambda k, s=s, dy=dy: (s * .80, p(k) + dy + 1.2, .08), 1052, 1080, 7, int(s * 3 + dy * 7) + 40, (1.8, 5.2), (.1, 3.0), vida=12, tam=.036)
        poeira(Q, q, lambda k, s=s: (s * 1.2, p(k) - .2, .1), 1.0, 1054, 1, cont=(1054, 1084), vida=26, cor=('#D8B8B0', '#F2DCD2', '#FFFFFF'), vz=1.1, seed=s + 5, alfa=.55)
# ---------------------------------------------------------------- J1: "Teri naukri gayi!" and then a light
PD, PA = (-.40, 21.85, -.20), (.44, 21.72, -.20)
@uma
def _J1():
    L = (-2.6, 40., 2.2); d = Ator('drv', [(1075, PD)], {1060: dict(r=128, E=(-.42, .75), D=(.42, .75)), 1086: dict(inc=-5, ag=.03, ramp=4), 1098: dict(inc=4, ramp=4), 1118: dict(inc=0), 1138: dict(r=172, ramp=10), 1150: dict(E=(.36, .4, -.1), ramp=6)}, [(1060, 'calmo'), (1084, dict(o='fecho', b='linha', s=(0, 6))), (1112, 'calmo'), (1132, FOCO)], 1075, 1161, U=.62, sem=2, frente=oculos_l(), olhar=[(1060, (.44, 21.7, 1.3)), (1130, L)])
    g = lambda s: (lambda q: (-.30 + s * .07, 21.74 + .05 * s, .98 + .03 * math.sin(q * .9) * (q < 1114)))
    a = Ator('abba', [(1075, PA)], {1060: dict(r=-126, wE=1, wD=1, fr=8), 1084: dict(fr=14, ramp=4), 1100: dict(fr=6), 1112: dict(fr=12, ramp=4), 1136: dict(r=-172, ramp=9, wE=0, wD=0, E=(.5, .2, -.1), D=(.5, .2, -.1), fr=0), 1148: dict(E=(.62, .2, .25), D=(.62, .2, .25), ag=-.05, ramp=5)}, [(1060, 'furia'), (1084, dict(o='anel', b='falo', s=(.045, 26), pu=.024)), (1113, 'furia'), (1130, 'confuso'), (1144, 'medo')], 1075, 1161, U=.65, sem=4, fala=(1084, 1113), liE=g(1), liD=g(-1), olhar=[(1060, (-.4, 21.8, 1.4)), (1128, L)]); return d, a
def J1(Q, q):
    u = lisa((q - 1124) / 24.); amb((1.03 + .22 * u, .94 + .16 * u, .92 - .02 * u)); d, a = _J1(); d.desenha(Q, q); a.desenha(Q, q)
    if u > 0: Q.brilho(1120, 820, 620, '#FFE6A0', .50 * u)
# ---------------------------------------------------------------- K1: the other train
def voa_turbante(Q, q, q0, P, V):
    t = (q - q0) / 30.
    if 0 <= t < 1.7: w = np.array(P, float) + np.array(V, float) * t + [0, 0, 1.6 * t - 2.0 * t * t]; no_mundo(Q, q, w, .64, lambda c: B.HAT['pagri_m'](c, D(vira=0, nuca=0, hp=0)), 260 * t)
@uma
def _K1():
    def P(q): t = lisa((q - 1246) / 60.); return (1.95 - 1.45 * t, 32.5 - 2.9 * t, -.42 + .2 * t)
    a = Ator('abba', P, {1130: dict(r=170, E=(-.44, .7), D=(.44, .7)), 1196: dict(E=(-.5, .4), D=(.5, .4)), 1236: dict(r=30, E=(-.70, -.5), D=(.70, -.5), ramp=6), 1300: dict(r=-10, ag=.10, E=(-.62, -.1), D=(.62, -.1))}, [(1130, 'confuso'), (1236, 'grita'), (1300, 'susto')], 1143, 1332, U=.64, sem=4, treme=.5, semchapeu=lambda q: q >= 1262, olhar=[(1130, (X2, 56., 2.6)), (1238, (1.2, 20., 1.6))])
    d = Ator('drv', [(1143, (3.05, 33.4, -.60))], {1130: dict(r=170, E=(-.44, .85), D=(.44, .85)), 1240: dict(r=-60, E=(.18, .5, -.34), D=(.18, .5, -.30), ramp=10)}, [(1130, 'calmo'), (1240, PAZ)], 1143, 1332, U=.62, sem=2, frente=oculos_l(), olhar=[(1130, (X2, 56., 2.6)), (1246, (1.8, 29., 1.6))]); return [a]
def K1(Q, q):
    amb(TARDE); u = plano.luz_K(q); y = plano.pos_K(q)
    if y > YP - 1: z = min(y, YP + 66); halo(Q, q, (X2, z, 3.1), .8 + 1.6 * u, '#FFF0C0', min(1., 1.1 * u)); farol_g(Q, q, (X2, YP + 1., 2.7), .75 * u, 1.3, (0.12, -1, -.06), 16.)
    elif y > 24: farol_g(Q, q, (X2, y - .2, 3.20), .8 * lisa((y - 24) / 10.), .9)
    pinta2(Q, q, _K1()); voa_turbante(Q, q, 1262, (1.95, 31.6, 1.25), (1.5, -5.5, 0))
    for s in (-1, 1): poeira(Q, q, (X2 + s * 2.0, YP - .8, .4), 2.6, 1235, 10, vida=44, cor=('#C8A8A8', '#EAD2CC', '#FFFFFF'), vz=1.3, seed=s + 3, alfa=.75)
    if y < 40: poeira(Q, q, lambda k: (X2 + 1.9, max(plano.pos_K(k) + 3., 27.), .1), 1.1, 1256, 1, cont=(1256, 1326), vida=24, cor=('#C8A8A8', '#EAD2CC', '#FFFFFF'), vz=.9, seed=9, alfa=.5)
# ---------------------------------------------------------------- L1: the same ring on his arm
def lenco_v(c, s, q):
    """red scarf that flies in the wind"""
    n = np.array(s.N, float) - np.array(s.Hc, float); x, y = map(float, n); L = [(x + .10, y - .02), (x + .40, y - .02 + .05 * math.sin(q * .8)), (x + .72, y - .08 + .09 * math.sin(q * .8 - 1)), (x + 1.02, y + .02 + .12 * math.sin(q * .8 - 2))]; [traco(c, L, [w * .8, w, w, w * 1.1], cr, 1, 24) for w, cr in ((.20, TR), (.145, '#E8383A'))]; g = cur([(x - .24, y - .08), (x, y - .02), (x + .24, y - .08), (x + .26, y + .04), (x, y + .12), (x - .26, y + .04)], True, .8); c.drawPath(g, F('#E8383A')); c.drawPath(g, S(E * .8))
@uma
def _L1():
    p = plano.pos_L; return AtorW('drv2', lambda q: (X2 + 1.64, p(q) + 1.62, 1.38), {1300: dict(r=38, fr=14, E=(.40, .40, -.30), D=(.74, .32, -.02)), 1352: dict(D=(.72, .34, .10)), 1372: dict(D=(.76, .36, .22), cab=5, ramp=7), 1392: dict(D=(.72, .36, .02), ramp=5), 1400: dict(D=(.74, .36, .20), ramp=5), 1412: dict(D=(.72, .36, .06), cab=-4)}, [(1300, 'sorri'), (1348, 'feliz')], 1314, 1432, U=.70, sem=6, sombra=0, anda=False, extra=dict(pernas=[]), peitoril=JW(X2 + 1.50, lambda q: p(q) + 3.24), meio=lenco_v, fora=braco_fora('D'), olhar=[(1300, (.5, 10., 2.4)), (1340, lambda q: (.6, p(q) - 1., 2.6))])
def L1(Q, q):
    amb(TARDE); a = _L1(); a.desenha(Q, q, frente=1.6); x, y = [(np.array(a.J['cD']) * .45 + np.array(a.J['D']) * .55)[i] for i in (0, 1)]; p = a.m.p0 + a.m.M @ (a.Hc + np.array([x - .20, y + .15]))
    if q > 1376 and (q // 6) % 3 != 2: Q.estrela(float(p[0]), float(p[1]), a.m.D * .32, '#FFFFFF', .95, q * 4, 6, .05)
# ---------------------------------------------------------------- M1: one line, one ring
def M1(Q, q):
    amb(TARDE); linha_ouro(Q, q, (-16.5, -.9, .1), (16.5, -.9, .1), lisa((q - 1430) / 28.) * (1 if q < 1540 else 1.)); P = plano.anel_M(q); k = salta(q - 1470, .85, .36, .55) if q >= 1470 else 0.
    if k > .02:
        halo(Q, q, tuple(P), 5.2 * k, '#FFE9A0', .55); no_mundo(Q, q, P, 2.1 * k * (1 - .28 * lisa((q - 1522) / 20.)), lambda c: anel_c(c, 0, -.2, 1., 5 * math.sin(q * .12)))
    sprite(Q, q, (-.7, -31., -.6), 1.25, lambda c: bhains_s(c, q), (-.8, 3.6, -2.4, .4), sombra=.3)
    if q >= 1540: tique(Q, q, (P[0] + 3.3, -3.2, 8.0), 1546, 1612, 1.5)
# ---------------------------------------------------------------- O1: thrown, caught
@uma
def _O1():
    p = plano.pos_O; J_, C_ = plano.JOGA, plano.PEGA
    m = AtorW('drv2', lambda q: (X2 + 1.64, p(q) + 1.62, 1.38), {1580: dict(r=60, fr=14, E=(.40, .40, -.30), D=(.74, .30, .0)), J_ - 16: dict(D=(.78, -.15, .02), inc=-5, ramp=8), J_ - 5: dict(D=(.95, .15, .40), inc=6, ramp=4), J_ + 8: dict(D=(.80, .20, .20)), J_ + 24: dict(D=(.62, .2, .62)), J_ + 34: dict(D=(.72, .2, .50)), J_ + 44: dict(D=(.62, .2, .62))}, [(1580, 'feliz'), (J_ - 8, 'uau'), (J_ + 10, 'feliz')], 1593, 1746, U=.70, sem=6, sombra=0, anda=False, extra=dict(pernas=[]), peitoril=JW(X2 + 1.50, lambda q: p(q) + 3.24), meio=lenco_v, fora=braco_fora('D', anel=lambda q: q < J_ - 5), olhar=[(1580, (0., 22.6, 1.4)), (J_ + 10, plano.anel_O)])
    h = Ator('drv', [(1593, (.02, 22.6, -.20))], {1580: dict(r=-128, E=(-.46, .4), D=(.46, .5)), 1636: dict(D=(.40, .30, .50), ag=.08), 1676: dict(D=(.34, .16, .92), r=-160, ag=.22, ramp=9), C_ - 13: dict(ag=.34, ramp=5), C_ - 7: dict(ag=-.08, pula=.52, D=(.30, .12, 1.05), E=(.62, .1, -.1), ramp=5), C_ + 9: dict(pula=0, ag=.20, ramp=6), C_ + 18: dict(ag=0, r=172, D=(.52, .12, .92), E=(.60, .2, .1))}, [(1580, FOCO), (1650, 'uau'), (C_ - 10, FOCO), (C_ + 2, 'feliz')], 1593, 1746, U=.62, sem=2, frente=junta(oculos_l(), anel_frente('D', .46, lambda q: q >= C_)), tras=anel_tras('D', .46, lambda q: q >= C_, gira=lambda q: 40 * math.exp(-(q - C_) * .07) * math.sin((q - C_) * .55)), olhar=[(1580, lambda q: (X2 + 1.6, max(p(q) + 1.6, 23.6), 2.5)), (J_, lambda q: (float(plano.anel_O(q)[0]), max(float(plano.anel_O(q)[1]), 23.6), float(plano.anel_O(q)[2]))), (C_ + 10, (.6, 26., 1.4))])
    T = povo((('abba', 1.18, 21.95, -.20, .64, 170), ('dulha2', 1.75, 21.2, -.35, .61, 172)), 1593, 1746, [(1580, 'susto'), (1650, 'uau'), (C_ + 2, 'feliz')], soco_=False, alvo=lambda q: (float(plano.anel_O(q)[0]), max(float(plano.anel_O(q)[1]), 23.4), float(plano.anel_O(q)[2]))); return m, h, T
def O1(Q, q):
    amb(TARDE); m, h, T = _O1(); m.desenha(Q, q, frente=1.6); J_, C_ = plano.JOGA, plano.PEGA; pinta2(Q, q, T)
    if J_ - 5 <= q < C_: P = plano.anel_O(q); [no_mundo(Q, q, plano.anel_O(q - 2 * j), .29, lambda c: c.drawPath(el(0, 0, 1, 1), S(.16, '#FFFFFF', .22)), 0) for j in (3, 2, 1) if q - 2 * j >= J_]; no_mundo(Q, q, P, .29, lambda c: anel_c(c, 0, 0, 1., 0, .35 + .65 * abs(math.cos((q - J_) * .10))), 9 * (q - J_)); h.desenha(Q, q)
    else: h.desenha(Q, q)
    if C_ <= q < C_ + 9: p = proj(q, plano.MAO_O)[0]; Q.estrela(float(p[0]), float(p[1]), 330 * (1 - (q - C_) / 9.), '#FFF2B0', 1., q * 6, 8, .05)
# ---------------------------------------------------------------- P1: just in time, in the new sweater
@uma
def _P1():
    def anda(x, y, d=0): return lambda q: (x * (.45 + .55 * lisa((q - 1740) / 60.)), y + 2.6 * (1 - lisa((q - 1724 - d) / 62.)), 0.)
    A = lambda n, x, y, i, U_=.62, **k: Ator(n, anda(x, y, i * 2), danca(i, 1728, 1900, 0), [(1720, 'feliz' if i % 2 else dict(o='feliz', b='aberta', s=(-.04, -6)))], 1728, 1886, U=U_, sem=i * 3 + 1, anda=False, **k)
    T = [A('abba_s', .0, -3.05, 0, .66), A('dulha2', 1.05, -2.1, 1), A('mu1', -1.75, -2.6, 2, .60), A('mu3', 1.75, -3.0, 3, .60), A('pk1', -2.2, -1.2, 4), A('mu2', 2.25, -1.2, 5, .60), A('mino', -.95, -3.7, 6, .47), A('pk3', .55, -.7, 7), A('rap2', -1.3, -.3, 8)]
    T.append(Ator('rap', anda(-.95, -1.7, 3), bate(1700, 1900, 7, {1700: dict(r=6)}), [(1720, 'feliz')], 1728, 1886, U=.63, sem=7, meio=dhol, frente=baquetas, anda=False)); return T
def P1(Q, q):
    amb(NOITE_); pinta2(Q, q, _P1()); confete(Q, q, 1752, (0, -2.4, 2.9), 90, (2.6, 2.4), 1.8, 5, 134); nota_m(Q, q, (-1.2, -2.2, 2.2), 1740, 5, 2, 60); nota_m(Q, q, (1.2, -2.2, 2.2), 1800, 5, 5, 60)
# ---------------------------------------------------------------- Q1: now the bride sits down
ROSA_ = ('#FFC0D4', '#F2709A', '#C84874', '#7E2246')
@uma
def _Q1():
    b = Ator('dulhan', [(1868, (.0, 11.28, .30))], {1850: dict(r=2, ag=.52, fr=2), **{k: v for k, v in maos_t(1852, 2000).items()}}, [(1850, FOCO), (1912, 'esperto'), (1926, FOCO), (1958, 'esperto')], 1868, NQ, U=.62, sem=9, pes='sentado', Lp=1.12, sombra=0, anda=False, frente=trico(lambda q: .20 + .10 * lisa((q - 1868) / 100.), 1.05, (.62, 11.0, .48), cor=ROSA_), olhar=[(1850, (0, 9.6, 1.2)), (1908, (-.9, 10.4, 1.7)), (1924, (0, 9.6, 1.2)), (1954, (0.2, 6., 1.6))])
    g = Ator('dulha2', [(1868, (-.92, 10.72, .36))], {1850: dict(r=40, E=(-.46, .5), D=(.46, .5)), 1880: dict(r=58, E=(.4, .5, -.2), D=(.4, .5, -.2)), 1908: dict(r=0, E=(.52, .15, -.72), D=(.52, .15, -.72), ramp=6), 1944: dict(cab=7), 1964: dict(cab=-5)}, [(1850, 'feliz'), (1890, 'confuso'), (1912, 'susto'), (1940, 'medo')], 1868, NQ, U=.62, sem=3, frente=junta(bolsos(lambda q: q >= 1914), lambda c, s, q: suor(c, s, q, 1918, NQ, 1)), olhar=[(1850, (0, 11.2, 1.5)), (1916, (-.6, 7., 1.0)), (1944, (1.25, 10.2, 1.8))])
    d = Ator('drv', [(1868, (1.16, 10.45, .36))], {1850: dict(r=-40, E=(-.42, .8), D=(.42, .8)), 1926: dict(E=(.56, .42, -.02), r=-14, ramp=7), 1946: dict(E=(.54, .44, .08))}, [(1850, 'sorri'), (1922, 'confuso'), (1938, 'susto')], 1868, NQ, U=.62, sem=2, frente=junta(oculos_l(), tem_ouro('E', .10, quando=lambda q: q >= 1930, dy=-.14)), olhar=[(1850, (0, 11.2, 1.5)), (1928, (.95, 9.8, 1.9))])
    a = Ator('abba_s', [(1868, (-1.72, 10.15, .36))], {1850: dict(r=20, E=(.55, .1, .6), D=(.55, .1, .6)), 1886: dict(E=(.5, .3, -.1), D=(.5, .3, -.1), r=50), 1920: dict(E=(.40, .10, .72), D=(.40, .10, .72), r=16, ag=.05, ramp=7), 1956: dict(cab=8)}, [(1850, 'feliz'), (1884, 'confuso'), (1920, 'grita'), (1946, 'medo')], 1868, NQ, U=.65, sem=4, olhar=[(1850, (0, 11.2, 1.5)), (1926, (-.7, 10., 1.3)), (1950, (0, 6.5, 1.6))]); return b, g, d, a
def Q1(Q, q):
    amb(NOITE_); b, g, d, a = _Q1(); novelo(Q, q, (.62, 11.0, .48), .12, ROSA_, q * 3); b.desenha(Q, q); pinta2(Q, q, [g, d, a])
    if q >= 1930 and (q // 5) % 3 != 2: x, y = mao_de(d, 'E'); p = d.m.p0 + d.m.M @ (d.Hc + np.array([x, y - .30])); Q.estrela(float(p[0]), float(p[1]), d.m.D * .30, '#FFF6C8', .95, q * 4, 6, .05)
