# cena2d.py : the man who looks at the back of every train, one function per scene
from dx_chai2d import *
FOCO = dict(o='anel', b='linha', s=(-.012, 13), pu=.027)
NQ = plano.NQ; lisa = plano.lisa
CLARO = (1., .96, .92); NOITE = (.80, .84, 1.06)
LADO = lambda q, a, b, x, y: x + (y - x) * lisa((q - a) / float(b - a))
def her(P, K, caras, q0, q1, **k): k.setdefault('U', .62); return Ator('chacha', P if callable(P) else [(q0, P)] if not isinstance(P, list) else P, K, caras, q0, q1, sem=2, meio=cachecol(), **k)
def pinta2(Q, q, A):
    """far to near, counting the place that moves"""
    def d(a): i = int(np.clip(q - a.q0, 0, a.n - 1)); return proj(q, a.W[i] + (np.array(a.base(q), float) if getattr(a, 'base', None) else 0))[1]
    for a in sorted(A, key=lambda a: -d(a)): a.desenha(Q, q)
def rabo_luz(Q, q, y, x=0., z=1.38, forca=1.): 
    """red tail lamp that blinks"""
    halo(Q, q, (x, y - .35, z), .42, '#FF3A2A', (.85 if (q // 11) % 2 == 0 else .25) * forca)
def lampadas(Q, q, ys, x=3.7, f=.42):
    for y in ys: halo(Q, q, (x, y + 3., ZP + 2.88), .55, '#FFD08A', f)
# ---------------------------------------------------------------- A1: he drops his tea and runs
@uma
def _A1():
    h = her(plano.her_A, {-30: dict(r=180, E=(-.55, .45), D=(.55, .45)), 2: dict(cab=-5), 20: dict(cab=5), 40: dict(cab=-4), 76: dict(r=205, E=(-.50, .62), D=(.44, -.10), fr=14, ramp=7), 96: dict(ag=.10, inc=5), 116: dict(inc=-3, ag=.03)}, [(-30, 'susto'), (16, 'grita'), (44, FOCO), (84, 'uau')], -20, 142, frente=lambda c, s, q: suor(c, s, q, -9, 74, 1), olhar=[(-30, (2.2, 8., 2.2)), (70, lambda q: (0, plano.rA(q), 2.3))])
    c = Ator('chaiw', [(-20, (4.35, -5.0, ZP))], {-30: dict(r=170, E=(-.62, -.55), D=(.50, .10)), 12: dict(E=(-.70, -.30)), 24: dict(E=(-.62, -.62))}, [(-30, 'susto'), (14, 'grita')], -20, 142, U=.62, sem=4, meio=gamcha, frente=chaleira_d('D')); return [h, c]
def copo_ar(Q, q, P0, V, q0, gira=26., chao=ZP, cheio=.5):
    """tea glass thrown into the air with a tail of tea"""
    t = (q - q0) / 30.
    pt = lambda u: np.array(P0, float) + np.array(V, float) * u - np.array([0, 0, 4.9 * u * u])
    if t < 0 or pt(t)[2] < chao: return
    for j in range(9):
        u = t - .035 * j - .03
        if u > 0: w = pt(u) + [.05 * math.sin(j * 2.3), 0, .05 * math.cos(j * 3.1)]; no_mundo(Q, q, w, .62, lambda c, j=j: (c.drawPath(el(0, 0, .10 - .008 * j, .085 - .007 * j), F('#C8742E')), c.drawPath(el(0, 0, .10 - .008 * j, .085 - .007 * j), S(.024))))
    no_mundo(Q, q, pt(t), .80, lambda c: copo_c(c, 0, 0, 1.3, cheio), gira * (q - q0))
def A1(Q, q):
    CTX['tons']['amb'] = CLARO; lampadas(Q, q, (-18, -12, -6, 0, 6, 12)); T = _A1(); pinta2(Q, q, [T[1]]); copo_ar(Q, q, (3.55, -3.5, 2.05), (.30, -.25, 2.9), -8); pinta2(Q, q, [T[0]]); rabo_luz(Q, q, plano.rA(q)) if q > 84 else None
    if q < 74: poeira(Q, q, lambda k: tuple(np.array(plano.her_A(k)) + [0, -.25, .02]), .32, 0, 1, cont=(0, 74), vida=14, cor=('#C8B0B8', '#E8D8DC', '#FFFFFF'), vz=.5, alfa=.5)
# ---------------------------------------------------------------- B1: the tea is hot, the train is early
HB, CB = (5.38, .34, ZP), (7.62, .10, ZP)
@uma
def _B1():
    h = her(HB, {124: dict(r=-45, E=(-.42, .62), D=(.62, .16, -.36)), 166: dict(D=(.40, .52, -.30), E=(.36, .50, -.34), ag=.02), 178: dict(cab=-6, inc=-3), 192: dict(cab=5, D=(.26, .52, -.12), E=(.24, .50, -.16)), 203: dict(D=(.52, .40, -.36), E=(-.62, .30), ag=-.10, inc=6, r=-30, ramp=4), 224: dict(r=-52, ag=.16, inc=-5, cab=8), 246: dict(r=-20, cab=-6)}, [(124, 'sorri'), (150, 'uau'), (170, 'feliz'), (186, dict(o='dorme', b='sorriso', s=(-.03, -4))), (202, 'susto'), (226, dict(o='meio', b='triste', s=(-.01, -24))), (246, 'cansado')], 124, 266, frente=tem_copo('D', lambda q: .15 + .75 * lisa((q - 138) / 24.), ang=lambda q: (8 * math.sin(q * 2.1) if 204 < q < 226 else 0)), olhar=[(124, None), (134, (7.0, -.4, 2.3)), (164, None), (202, (.5, -14., 2.6)), (244, None)])
    c = Ator('chaiw', [(124, CB)], {124: dict(r=-62, E=(.70, .52, .32), D=(.42, .55)), 166: dict(E=(.56, .40, -.30), ramp=8), 204: dict(D=(.60, .1), ag=-.06), 226: dict(D=(.42, .55), cab=6)}, [(124, FOCO), (166, 'sorri'), (202, 'susto'), (222, 'sorri')], 124, 266, U=.64, sem=4, meio=gamcha, frente=chaleira_d('E', lambda q: -34 * (1 - lisa((q - 164) / 7.))), olhar=[(124, (HB[0], HB[1], 2.0)), (202, (.5, -14., 2.6)), (232, (HB[0], HB[1], 2.5))]); return h, c
def B1(Q, q):
    CTX['tons']['amb'] = CLARO; lampadas(Q, q, (-6, 0, 6)); halo(Q, q, (6.6, .80, ZP + 2.0), .5, '#FFD08A', .45); h, c = _B1(); c.desenha(Q, q); a = getattr(c, 'bico', None); h.desenha(Q, q)
    if q < 166 and a is not None:            # long stream of tea
        b = h.m.p0 + h.m.M @ (h.Hc + np.array(mao_de(h, 'D')) + [0, -.30]); m = (a + b) / 2 + [0, -80]; k = 1 if q > 134 else 0; P = [tuple(map(float, x)) for x in (a, (a + m) / 2 + [8, -14], m, (m + b) / 2 + [-6, 8], b)]
        if k: Q.pinta(lambda c_: (c_.drawPath(cur(P), S(19, '#3A1C10')), c_.drawPath(cur(P), S(12, '#C8742E')), c_.drawPath(cur(P), S(4, '#FFD8A0'))))
    if q >= 202:
        g = lisa((q - 202) / 40.); Q.brilho(-60, 760, 620, '#FFF0C8', .52 * g)
# ---------------------------------------------------------------- C1, H1: behind the last coach
XS_ = [((-.86, 0, -.86), (.86, 0, .86)), ((-.86, 0, .86), (.86, 0, -.86))]
@uma
def _C1(): return her(lambda q: (2.52, plano.rC(q) - 1.15 + .10 * math.sin(q * .05), ZP), {248: dict(r=180, E=(-.55, .5), D=(.55, .5)), 276: dict(D=(.52, -.05), ramp=8), 300: dict(cab=6), 318: dict(cab=-3)}, [(248, FOCO), (278, 'uau'), (312, 'feliz')], 248, 341, olhar=[(248, lambda q: (0, plano.rC(q) - .9, 2.35))])
def C1(Q, q):
    CTX['tons']['amb'] = CLARO; lampadas(Q, q, (-12, -6, 0, 6, 12, 18)); rabo_luz(Q, q, plano.rC(q)); _C1().desenha(Q, q); cintila(Q, q, (0, plano.rC(q) - .5, ZX), 300, 334, 1.1, 5, 3, .30)
@uma
def _H1():
    def P(q): y = plano.rC(q - 486) - 1.15; a = plano.rC(781 - 486) - 1.15; return (2.52 - .22 * lisa((q - 776) / 20.), y if q < 781 else a + .8 * (1 - math.exp(-(q - 781) / 8.)), ZP)
    return her(P, {734: dict(r=180, E=(-.55, .5), D=(.55, .5)), 758: dict(E=(-.62, .2), D=(.62, .2)), 786: dict(r=80, E=(-.70, .30), D=(.70, .30), ag=.10), 800: dict(r=2, E=(-.78, -.30), D=(.78, -.30), ag=-.06, ramp=6), 818: dict(ag=.08, inc=4)}, [(734, 'confuso'), (760, 'susto'), (790, 'medo'), (804, 'grita')], 734, 836, treme=.35, olhar=[(734, lambda q: (0, plano.rH(q) - .9, 2.35)), (796, (1.2, -40., 2.2))])
def H1(Q, q):
    CTX['tons']['amb'] = (.96, .97, 1.04); lampadas(Q, q, (-12, -6, 0, 6, 12), f=.5); y = plano.rH(q) - .34; fiapos(Q, q, (-3.4, 6, y - 3, y + 6), 9, 4)
    if 752 <= q < 832 and (q // 7) % 4 != 3:       # the X that is missing
        k = min(1, (q - 752) / 10.)
        for a, b in XS_:
            for w, cr in ((26, '#1A1420'), (14, '#FFD23E')):
                for i in range(6):
                    t0, t1 = i / 6. + .03, i / 6. + .115
                    if t1 <= k: a_, b_ = [proj(q, np.array([0, y, ZX]) + np.array(a) + (np.array(b) - np.array(a)) * t)[0] for t in (t0, t1)]; Q.pinta(lambda c: c.drawLine(*map(float, a_), *map(float, b_), S(w, cr)))
    _H1().desenha(Q, q)
# ---------------------------------------------------------------- D1: what people say
CD = (7.60, .0, ZP + .14)
@uma
def _D1():
    c = Ator('chaiw', [(323, CD)], {323: dict(r=-90, E=(-.44, .5), D=(.44, .5)), 340: dict(r=-84, D=(.62, .10), cab=-4), 372: dict(E=(-.58, .05), D=(.50, .45), cab=4), 404: dict(D=(.36, .40, -.10), E=(-.44, .5), cab=-5), 440: dict(E=(-.80, .10), D=(.30, .50, .30), inc=-5, ramp=5), 464: dict(E=(-.62, .30), D=(.50, .4), ag=.12), 472: dict(ag=0), 480: dict(ag=.12)}, [(323, 'sorri'), (336, 'fala'), (378, 'esperto'), (400, 'fala'), (438, dict(o='feliz', b='falo', s=(-.04, -6))), (472, 'feliz')], 323, 487, U=.72, sem=4, meio=gamcha, fala=(336, 472), olhar=[(323, (4.6, 2., 2.3)), (352, None), (376, (5.6, -1., 2.5)), (404, None), (436, (3.6, 5., 2.4)), (468, None)])
    a = Ator('pk1', [(323, (5.95, 1.04, ZP))], {323: dict(r=-30, E=(-.42, .7), D=(.40, .50, -.22)), 384: dict(cab=6), 440: dict(ag=.0), 462: dict(ag=.14, inc=5), 470: dict(ag=0), 478: dict(ag=.14)}, [(323, 'duvida'), (384, 'uau'), (452, 'feliz')], 323, 487, U=.62, sem=7, frente=tem_copo('D', .8), olhar=[(323, (4.6, 0., 2.3)), (356, (6.4, -.3, 2.5)), (440, (3.6, 4., 2.4)), (468, None)])
    b = Ator('mu1', [(323, (5.95, -1.0, ZP))], {323: dict(r=-150, E=(.36, .50, -.22), D=(.42, .7)), 390: dict(D=(.24, .48, -.10), cab=-5), 452: dict(ag=.10), 466: dict(ag=0), 476: dict(ag=.10)}, [(323, 'duvida'), (388, 'uau'), (452, 'feliz')], 323, 487, U=.60, sem=9, frente=tem_copo('E', .8), olhar=[(323, (4.6, -.5, 2.3)), (356, (6.1, .6, 2.5)), (440, (3.6, 4., 2.4)), (468, None)])
    h = her([(312, (4.75, -2.7, ZP)), (352, (4.75, 3.6, ZP), 'lin')], {312: dict(r=180, E=(-.55, .5), D=(.55, .5))}, [(312, FOCO)], 312, 487, olhar=[(312, (1., 9., 2.4))]); return c, [a, b], h
def dama(c):
    """lady at a train window, hearts round her"""
    g = ret(-.62, -.50, .62, .46, .10); c.drawPath(g, F('#2F6FB4')); c.drawPath(g, S(.07)); g = ret(-.46, -.36, .46, .30, .06); c.drawPath(g, F('#FFD890')); c.save(); c.clipPath(g, doAntiAlias=True); c.save(); c.translate(0, .02); c.scale(.62, .62); p = D(ang=5, vira=.05, sobe=0, q=0, hp=0, cara=dict(o='feliz', b='dentes', s=(-.03, -6)), reb=(1, 1, 0, 1)); q_ = cur([(-.42, 1.0), (-.36, .52), (.36, .52), (.42, 1.0)], True, .5); c.drawPath(q_, F('#E84A8A')); c.drawPath(q_, S(E)); cabeca(c, EL['mu2'], p); c.restore(); c.restore(); c.drawPath(ret(-.46, -.36, .46, .30, .06), S(.06)); [coracao(c, x, y, r) for x, y, r in ((-.70, -.42, .11), (.72, -.30, .13), (.56, -.60, .08))]
def D1(Q, q):
    CTX['tons']['amb'] = CLARO; halo(Q, q, (6.6, .80, ZP + 2.0), .5, '#FFD08A', .45); c, F_, h = _D1(); c.desenha(Q, q); pinta2(Q, q, F_); h.desenha(Q, q) if q < 353 else None
    balao(Q, q, (560, 400), 215, 380, 439, dama, (CD[0] - .2, CD[1] - .25, 3.05))
    if q >= 446:
        for j in range(5):
            t = ((q - 446) + j * 8) % 40
            if (q - 446) + j * 8 >= 8 * j and t < 34: p, z, f = proj(q, (6.2, .55 - .36 * j + .1 * math.sin(t * .2 + j), 2.9 + t * .028)); r = f / z * .10 * min(1, t / 6.); Q.pinta(lambda c_: (coracao(c_, float(p[0]), float(p[1]), float(r * 1.25), '#1A1420'), coracao(c_, float(p[0]), float(p[1]), float(r))), alfa=min(1, (34 - t) / 8.))
# ---------------------------------------------------------------- E1: cold tea, every night
HE = (8.34, 8.2, ZP)
@uma
def _E1(): return her(HE, {469: dict(r=-98, ag=.52, fr=-13, E=(-.36, .52, -.62), D=(.34, .54, -.40)), 500: dict(D=(.18, .56, .02), cab=-6, ag=.52, ramp=8), 526: dict(D=(.16, .56, .06), cab=-14, ramp=6), 540: dict(D=(.36, .54, -.36), cab=4, ramp=7)}, [(469, 'sorri'), (498, dict(o='dorme', b='bico', s=(-.03, -6))), (536, dict(o='fecho', b='onda', s=(-.02, -12))), (547, 'feliz')], 469, 559, pes='sentado', Lp=1.12, sombra=.2, anda=False, frente=tem_copo('D', lambda q: .85 - .55 * lisa((q - 508) / 26.), quente=False, frio_=True, ang=lambda q: -34 * lisa((q - 506) / 10.) * (1 - lisa((q - 536) / 6.))), olhar=[(469, None)])
def E1(Q, q):
    CTX['tons']['amb'] = CLARO; cao(Q, q, (6.95, 8.95, ZP), 2, 'senta', .52, g=(.5, -.4), ang=6 * math.sin(q * .10)); h = _E1(); h.desenha(Q, q)
    if q < 500 or q > 541: x, y = mao_de(h); p = h.m.p0 + h.m.M @ (h.Hc + np.array([x - .46, y - .30])); r = h.m.D * .17; Q.pinta(lambda c: [c.drawLine(float(p[0]) - r * math.cos(a), float(p[1]) - r * math.sin(a), float(p[0]) + r * math.cos(a), float(p[1]) + r * math.sin(a), S(w, cr)) for w, cr in ((r * .34, '#1A3A6A'), (r * .16, '#D8F2FF')) for a in (.0, 1.047, 2.094)])
    if 534 <= q: from_ = 1; frio_l(Q, q, h)
def frio_l(Q, q, s):
    m, H_ = s.m, s.Hc
    def f(c):
        for sg in (-1, 1):
            for i in (0, 1): X = sg * (.66 + .14 * i); P_ = [tuple(map(float, m.p0 + m.M @ (H_ + np.array([X + .035 * (-1) ** j * math.cos(q * 1.7), -.22 + j * .09])))) for j in range(6)]; c.drawPath(pol(P_, False), S(m.D * .045, '#1A3A6A')); c.drawPath(pol(P_, False), S(m.D * .024, '#D8F2FF'))
    Q.pinta(f)
# ---------------------------------------------------------------- F1: fog, and the glass falls
@uma
def _F1():
    C0 = plano.CAI[0]; h = her((*plano.HF, ZP), {541: dict(r=172, E=(.34, .50, -.36), D=(.34, .52, -.34)), 580: dict(D=(.24, .54, -.14), E=(.24, .52, -.18), cab=-5), 604: dict(D=(.36, .50, -.34), E=(-.46, .6), cab=4), 632: dict(r=196), 660: dict(E=(-.70, -.20), ramp=8), 676: dict(E=(-.66, .0)), 684: dict(E=(-.70, -.2)), 690: dict(E=(-.62, .30), r=186), C0 - 6: dict(D=(.52, .42, -.30), ramp=4), C0: dict(D=(.66, .40, -.30), E=(-.66, .30), ag=-.06, ramp=3), 724: dict(ag=.10, E=(-.62, -.1), D=(.62, -.1))}, [(541, 'cansado'), (578, 'feliz'), (632, FOCO), (656, 'sorri'), (691, 'confuso'), (C0 - 3, 'susto'), (722, 'medo')], 541, 752, frente=tem_copo('D', .85, quando=lambda q: q < C0), olhar=[(541, None), (600, (.0, -14., 2.4)), (640, lambda q: (0., plano.pos_F(q) - 14., 2.4)), (684, lambda q: (.2, plano.rF(q), 2.3)), (716, (1.2, 12., 2.3))])
    T = []
    for i, (n, x, y, r, U_) in enumerate((('chaiw', 5.3, -2.2, 200, .64), ('smast', 4.55, -3.3, 205, .63), ('mu2', 5.7, -4.0, 200, .60), ('pk2', 4.2, -5.2, 205, .62), ('mino', 4.95, -1.35, 205, .46))):
        K = {541: dict(r=r - 20, E=(-.42, .8), D=(.42, .8))}; 
        for k_ in range(5): a = 640 + i * 4 + k_ * 14; K[a] = dict(D=(.66, -.62), r=r, ramp=6); K[a + 7] = dict(D=(.44, -.72), ramp=6)
        K[718 + i * 2] = dict(D=(.42, .7), ramp=8); T.append(Ator(n, [(541, (x, y, ZP))], K, [(541, 'calmo'), (636 + i * 3, 'feliz'), (720 + i * 2, 'duvida')], 541, 752, U=U_, sem=i * 3 + 4, meio=gamcha if n == 'chaiw' else None, olhar=[(541, None), (630, (0., -8., 2.4)), (664, (0., 3., 2.4)), (716, (plano.HF[0], plano.HF[1], 1.6))]))
    return h, T
def vivo_F(q): u = lisa((q - 556) / 60.); return 12. - 7.5 * u, 80. - 52. * u, .55 + .42 * u
def F1(Q, q):
    CTX['tons']['amb'] = (.96, .96, 1.02); u = lisa((q - 556) / 60.); lampadas(Q, q, (-18, -12, -6, 0), f=.5); y = plano.pos_F(q)
    if y < 3.: farol_g(Q, q, (0, y + .15, 3.20), lisa((q - 566) / 30.) * (1 - .4 * lisa((y + 8) / 10.)), 1.0)
    h, T = _F1(); fiapos(Q, q, (-4, 9, -10, -2.), 11, 3, alfa=.26 * u); pinta2(Q, q, T); neblina_g(Q, '#8797C6', *vivo_F(q)); fiapos(Q, q, (-1, 8, -2.2, .6), 7, 8, alfa=.22 * u, tam=(.9, 1.7), z=(.1, .9), vx=.016); h.desenha(Q, q); C0, C1_ = plano.CAI
    if C0 <= q < C1_: P = plano.copo_F(q); no_mundo(Q, q, P, .62, lambda c: copo_c(c, 0, 0, 1.25, .5), 21 * (q - C0)); [no_mundo(Q, q, plano.copo_F(q - 1 - j) + [.06 * math.sin(j * 2), 0, .05 * j], .62, lambda c, j=j: (c.drawPath(el(0, 0, .085 - .008 * j, .075), F('#C8742E')), c.drawPath(el(0, 0, .085 - .008 * j, .075), S(.022)))) for j in range(6) if q - 1 - j >= C0]
    if q >= C1_: caco(Q, q, plano.copo_F(C1_), C1_)
def caco(Q, q, P, q0):
    """glass breaks: puddle, pieces, drops"""
    t = q - q0; P = np.array([P[0], P[1], ZP + .012]); k = 1 - math.exp(-t * .22); A = np.linspace(0, 2 * math.pi, 26, endpoint=False); L = [tuple(map(float, proj(q, P + np.array([math.cos(a), math.sin(a), 0]) * (.34 + .07 * math.sin(a * 3 + 1) + .05 * math.sin(a * 5)) * k)[0])) for a in A]; g = cur(L, True, .5); Q.pinta(lambda c: (c.drawPath(g, F('#A85A24')), c.drawPath(g, S(6, '#4A2210')))); r = random.Random(5)
    if t < 6: p, z, f = proj(q, P + [0, 0, .08]); Q.estrela(float(p[0]), float(p[1]), 210 * (1 - t / 6.), '#FFFFFF', 1., 20, 7, .05)
    for j in range(16):
        a = r.uniform(0, 6.28); v = r.uniform(.25, .85); h_ = r.uniform(1.2, 2.6); u = min(t / 30., 2 * h_ / 9.8); w = P + [math.cos(a) * v * u * 1.6, math.sin(a) * v * u * 1.6, h_ * u - 4.9 * u * u]; vid = j % 2 == 0
        no_mundo(Q, q, w, .62, lambda c: ((c.drawPath(pol([(-.07, .04), (.02, -.07), (.08, .03)]), F('#E8F6FF' if vid else '#C8742E')), c.drawPath(pol([(-.07, .04), (.02, -.07), (.08, .03)]), S(.022)))), r.uniform(0, 360) + 30 * min(t, 14))
# ---------------------------------------------------------------- I1: all his weight on the lever
def grip_I(q): return ponta_alav((LEV[0], LEV[1], ZP), math.pi, plano.puxa_I(q))
@uma
def _I1():
    f = lambda q: np.array(grip_I(q)); w = lambda q: lisa((q - 844) / 6.)
    def P(q): t = lisa((q - 818) / 27.); u = plano.puxa_I(q); return (7.6 + (4.50 - 7.6) * min(1., (q - 818) / 27.) if q < 845 else 4.50, -2.12 + .22 * u, ZP)
    return her(P, {818: dict(r=-90, E=(-.55, .5), D=(.55, .5)), 843: dict(r=180, wE=1, wD=1, ramp=5), 850: dict(fr=-12, ag=-.05, inc=0, ramp=5), 858: dict(fr=34, ag=.30, ramp=6), 871: dict(ag=.40, ramp=3), 880: dict(ag=.18, fr=20)}, [(818, FOCO), (850, 'furia'), (872, dict(o='fecho', b='grade', s=(.03, 14))), (884, 'medo')], 818, 943, treme=.4, liE=lambda q: f(q) + [.05, 0, -.10], liD=lambda q: f(q) + [-.02, 0, .04], olhar=[(818, None), (886, (2.6, -5., 7.))])
def I1(Q, q):
    CTX['tons']['amb'] = (.98, .98, 1.04); halo(Q, q, (5.4, -.6, ZP + 2.55), .6, '#FFD08A', .55); u = plano.luz_I(q); P = (plano.SI[0] + .27, plano.SI[1] + .26, plano.SI[2] + 6.26); fiapos(Q, q, (-3, 9, -9, -3), 9, 6, alfa=.22)
    if u < 1: halo(Q, q, P, .5, '#3AF08A', .55 * (1 - u))
    halo(Q, q, P, .6 + .5 * math.exp(-max(0, q - 890) / 10.), '#FF3A2A', .85 * u); _I1().desenha(Q, q)
    if 870 <= q < 878: p = proj(q, grip_I(870))[0]; Q.estrela(float(p[0]), float(p[1]), 240 * (1 - (q - 870) / 8.), '#FFE9A0', 1., 12, 6, .05)
    poeira(Q, q, (LEV[0], LEV[1], ZP + .1), .7, 870, 8, vida=22, cor=('#B8B4CC', '#DCDCEC', '#FFFFFF'), alfa=.6)
# ---------------------------------------------------------------- J1: the express screams
def J1(Q, q):
    y = plano.pos_J(q); farol_g(Q, q, (0, y + .15, 3.20), 1. - .45 * lisa((y + 9) / 8.), 1.0); v = plano.pos_J(q) - plano.pos_J(q - 1)
    halo(Q, q, (-3.03, -5.95, 5.78), .55, '#FF3A2A', .8); fiapos(Q, q, (-7, 8, y - 6, y + 6), 9, 2, alfa=.22, vx=.03)
    for s in (-1, 1):
        for dy in (-1.9, -3.9): faiscas(Q, q, lambda k, s=s, dy=dy: (s * .80, plano.pos_J(k) + dy + 1.2, .08), 950, 1012, 6 if s > 0 else 4, int(s * 3 + dy * 7) + 40, (1.8, 5.2), (.1, 3.0), vida=12, tam=.034)
        poeira(Q, q, lambda k, s=s: (s * 1.1, plano.pos_J(k) - .2, .15), 1.1, 952, 1, cont=(952, 1016), vida=26, cor=('#B4BCD8', '#DCE2F4', '#FFFFFF'), vz=1.1, seed=s + 5, alfa=.55)
# ---------------------------------------------------------------- L1: everybody shouts at him
_yw = plano.YS - 1.62
JW = [(1.52, _yw - .40, 2.46), (1.52, _yw + .40, 2.46)]
class AtorS(Ator):
    """actor who leans out of a window: nothing is drawn below the sill (two world points)"""
    def _pinta(s, c, p, Hc): A, B_ = [np.array(s.m.loc(np.array(w, float)), float) for w in JW]; u = (B_ - A) / (np.hypot(*(B_ - A)) + 1e-6); u = u * np.sign(u[0] or 1); m = (A + B_) / 2; g = pol([tuple(map(float, x)) for x in (m - u * 3, m + u * 3, m + u * 3 - [0, 6], m - u * 3 - [0, 6])]); c.save(); c.clipPath(g, doAntiAlias=True); super()._pinta(c, p, Hc); c.restore()
def soco(i, a0, n, K): 
    for k_ in range(n): a = a0 + i * 3 + k_ * 15; K[a] = dict(D=(.62, -.55), ag=.08, ramp=5); K[a + 7] = dict(D=(.60, -.15), ag=-.02, ramp=5)
    return K
@uma
def _L1():
    h = her((3.12, 2.15, -.58), {1025: dict(r=160, E=(-.40, .80), D=(.46, .72)), 1060: dict(cab=6, ag=.06), 1100: dict(cab=-5, inc=2)}, [(1025, 'medo'), (1062, 'triste'), (1096, dict(o='ponto', b='sorriso', s=(-.01, -14)))], 1025, 1167, frente=lanterna('D'), olhar=[(1025, None), (1050, (2.0, -2., 2.4)), (1086, None)])
    d = AtorS('motor', [(1025, (1.56, plano.YS - 1.62, 1.10))], soco(0, 1038, 7, {1025: dict(r=128, fr=14, E=(-.50, .28), D=(.6, -.1))}), [(1025, 'susto'), (1036, 'grita'), (1127, dict(o='anel', b='falo', s=(.045, 24), pu=.026)), (1154, 'furia')], 1025, 1167, U=.70, sem=6, sombra=0, anda=False, extra=dict(pernas=[]), fala=(1127, 1155), olhar=[(1025, (3.1, 2.2, 1.3))]); T = []
    for i, (n, x, y, U_) in enumerate((('pk1', 2.55, -.9, .61), ('mu1', 3.35, -1.7, .60), ('rap', 4.25, -1.1, .61), ('pk2', 2.75, -3.2, .61), ('mu2', 4.0, -3.4, .60), ('rap2', 4.95, -2.8, .61), ('smast', 5.3, -.4, .62))): T.append(Ator(n, [(1025, (x, y, -.60))], soco(i + 1, 1034, 8, {1025: dict(r=170 - 8 * (x - 3), E=(-.50, .25), D=(.6, -.1))}), [(1025, 'bravo'), (1036 + i, 'grita' if i % 3 != 1 else 'furia')], 1025, 1167, U=U_, sem=i * 3 + 1, olhar=[(1025, (3.1, 2.2, 1.0))]))
    return h, d, T
def L1(Q, q):
    CTX['tons']['amb'] = (.97, .97, 1.03); y = plano.YS; h, d, T = _L1(); d.desenha(Q, q, frente=1.6); pinta2(Q, q, T); neblina_g(Q, '#8797C6', 6., 30., .97); farol_g(Q, q, (0, y + .15, 3.20), .55, .8); fiapos(Q, q, (-3, 7, -3, 1.5), 8, 5, alfa=.18, z=(.0, .8)); h.desenha(Q, q)
# ---------------------------------------------------------------- M1: he walks into the fog
@uma
def _M1():
    h = her(plano.her_M, {1149: dict(r=172, E=(-.42, .85), D=(.46, .72)), 1164: dict(D=(.62, .0), ramp=8), 1186: dict(D=(.60, .22)), 1200: dict(fr=4)}, [(1149, 'triste'), (1166, FOCO), (1240, 'duvida')], 1149, 1268, frente=lanterna('D', brilho=1.2), olhar=[(1149, None), (1176, (.6, 30., 1.4))]); T = []
    for i, (n, x, y, e) in enumerate((('motor', 2.75, -.35, 'confuso'), ('pk1', -1.95, -.2, 'medo'), ('mu1', -2.7, -.9, 'medo'), ('rap', 3.55, -.9, 'susto'))): T.append(Ator(n, [(1149, (x, y, -.58))], {1149: dict(r=180 + 10 * np.sign(x), E=(-.42, .6), D=(.42, .6)), 1190 + i * 6: dict(fr=12, E=(-.36, .2), D=(.36, .2))}, [(1149, 'bravo'), (1186 + i * 5, e)], 1149, 1268, U=.61, sem=i * 4 + 2, olhar=[(1149, lambda q: tuple(np.array(plano.her_M(q)) + [0, 0, 1.4]))]))
    return h, T
def M1(Q, q):
    CTX['tons']['amb'] = (.94, .95, 1.03); y = plano.YS; h, T = _M1(); pinta2(Q, q, T); neblina_g(Q, '#8797C6', 5., 24., .97); farol_g(Q, q, (0, y + .15, 3.20), .85, 1.1); fiapos(Q, q, (-4, 6, -1, 2.6), 9, 3, alfa=.24, z=(.0, 1.2)); halo(Q, q, (-3.03, -5.95, 5.78), .5, '#FF3A2A', .6); h.desenha(Q, q); fiapos(Q, q, (-3, 5, plano.her_M(q)[1] + .5, plano.her_M(q)[1] + 1.4), 5, 9, alfa=.22, tam=(.6, 1.1), z=(-.5, .2), vx=.02)
# ---------------------------------------------------------------- N1: the X in the dark
@uma
def _N1(): return her(plano.her_N, {1250: dict(r=180, E=(-.42, .85), D=(.62, .05)), 1322: dict(D=(.72, -.45), ramp=9), 1346: dict(E=(-.62, .30), ag=-.05, ramp=5), 1356: dict(ag=.04)}, [(1250, FOCO), (1342, 'susto')], 1250, 1387, frente=lanterna('D', brilho=1.25), olhar=[(1250, (.4, 40., 1.8)), (1336, (0, plano.XN, 2.3))])
def N1(Q, q):
    CTX['tons']['amb'] = (.90, .92, 1.04); u = plano.xis_N(q); y = plano.XN
    if q > 1330: halo(Q, q, (0, y - .4, ZX), 1.35, '#FFD23E', .62 * min(u, 1.)); rabo_luz(Q, q, y, forca=lisa((q - 1334) / 14.)); cintila(Q, q, (0, y - .5, ZX), 1342, 1387, 1.15, 6, 5, .34)
    fiapos(Q, q, (-5, 6, plano.her_N(q)[1] + 1.2, y - 1.), 12, 4, '#A8B6DC', alfa=.30 * (1 - .6 * lisa((q - 1322) / 30.)), z=(.0, 2.4)); _N1().desenha(Q, q); titulo(Q, q, 1284, 1318, '10 QADAM', xy=(540, 360), t=150)
# ---------------------------------------------------------------- O1: half a train, fast asleep
@uma
def _O1(): return her([(1369, (1.55, 1.45, .92)), (1384, (1.45, 1.45, .92)), (1404, (.02, 1.30, .92), 'freio')], {1369: dict(r=0, E=(-.42, .8), D=(.52, -.12)), 1410: dict(cab=-6), 1428: dict(E=(.10, .52, .16), ramp=8, cab=5), 1462: dict(cab=-4)}, [(1369, FOCO), (1406, 'uau'), (1430, dict(o='ponto', b='bico', s=(-.04, -8))), (1466, 'sorri')], 1369, 1497, U=.60, sombra=0, frente=lanterna('D', brilho=1.1), olhar=[(1369, None), (1406, (1.4, -.5, 3.0)), (1424, (1.4, -.5, 1.8)), (1440, None)])
SONO = ((1, 2, 'pk2', '#FFFFFF'), (1, 1, 'mu1', ''), (1, 0, 'mino2', ''), (-1, 2, 'rap', ''), (-1, 1, 'vovo2', ''), (-1, 0, 'pk1', ''))
EL['mino2'] = D(EL['rap2'])
def O1(Q, q):
    CTX['tons']['amb'] = (.86, .88, 1.06); h = _O1(); h.desenha(Q, q)
    for s, i, n, _ in SONO: P = (s * .90, -.30, (.72, 1.92, 3.12)[i] + .44 + .012 * math.sin(q * .09 + i)); dorme2d(Q, q, P, .52, n, ang=-78 * s, sem=i * 2 + s, mascara=False); zzz(Q, q, (P[0] + .12 * s, P[1] - .1, P[2] + .18), 1369 + i * 5 + (3 if s < 0 else 0), 1497, 19 if s > 0 else 23, tam=.21, dx=.008, dz=.009, vida=36)
# ---------------------------------------------------------------- P1: the coupling breaks
def P1(Q, q):
    y = plano.frente_P(q); QB = plano.QB
    for z_ in (1.02,): faiscas(Q, q, lambda k: (.12, plano.frente_P(q), z_), QB - 1, QB + 7, 16, 3, (1.6, 5.0), vida=15, tam=.036)
    faiscas(Q, q, lambda k: (.3, plano.frente_P(q) + .8 - .12 * (q - k), .30), QB + 5, QB + 40, 3, 9, (1.0, 3.2), (.2, 2.9), vida=11, tam=.030)
    if QB <= q < QB + 9: p = proj(q, (.1, y, 1.05))[0]; Q.estrela(float(p[0]), float(p[1]), 420 * (1 - (q - QB) / 9.), '#FFF2B0', 1., (q - QB) * 6, 8, .05)
    halo(Q, q, (.2, y, 1.05), .7, '#FFB84A', .8 * math.exp(-max(0, q - QB) / 5.) if q >= QB else 0.)
# ---------------------------------------------------------------- Q1: X seen = the whole train is in
HQ = (4.15, 1.2, ZP)
@uma
def _Q1(): return her(HQ, {1607: dict(r=-118, E=(-.42, .8), D=(.60, .10)), 1664: dict(cab=4), 1688: dict(r=-160, ramp=9), 1700: dict(E=(-.62, -.30), ag=-.04, ramp=6), 1712: dict(r=-30, ramp=10), 1720: dict(E=(-.60, -.05, .02) if False else (-.62, -.10), cab=-6)}, [(1607, 'calmo'), (1680, FOCO), (1692, 'uau'), (1712, 'feliz')], 1607, 1754, frente=lanterna('D', ('#C8FFD8', '#3AE07A'), brilho=.9), olhar=[(1607, (0, 1.4, 2.3)), (1682, lambda q: (0, plano.rQ(q), 2.3)), (1714, None)])
def Q1(Q, q):
    CTX['tons']['amb'] = CLARO; lampadas(Q, q, (-6, 0, 6, 12, 18)); y = plano.rQ(q); rabo_luz(Q, q, y) if y > 1.5 else None; _Q1().desenha(Q, q)
    tique(Q, q, (0, y - .5, ZX + 1.95 + .06 * math.sin(q * .2)), 1698, 1746, .95)
    if q >= 1690: cintila(Q, q, (0, y - .5, ZX), 1690, 1750, 1.1, 5, 7, .30)
# ---------------------------------------------------------------- R1: a hundred teas and one train
HR = (3.72, -.30, ZP)
RODA = (('chaiw', 4.95, -.75, .64, 'E'), ('motor', 2.62, -.95, .62, 'D'), ('smast', 4.55, -1.75, .63, 'E'), ('mu1', 3.10, -1.95, .60, 'D'), ('pk1', 5.55, -1.75, .62, 'E'), ('rap', 2.35, -2.35, .61, 'D'), ('mu2', 3.85, -2.75, .61, 'D'), ('pk2', 5.0, -3.2, .62, 'E'), ('mino', 4.75, .45, .46, 'E'), ('mini2', 2.72, .30, .46, 'D'))
@uma
def _R1():
    def P(q): t = max(0., q - 1884); s = min(1., t / 34.); return (HR[0] - 1.30 * lisa(s * 1.15), HR[1] + 5.4 * s ** 1.25, ZP)
    h = her(P, {1736: dict(r=178, E=(-.52, .30), D=(.40, .50, -.30)), 1764: dict(cab=6, E=(-.60, .10)), 1784: dict(cab=-6, E=(-.52, .3)), 1806: dict(cab=0, ag=.04), 1830: dict(D=(.24, .54, -.06), E=(.20, .50, -.14), ramp=9), 1852: dict(D=(.18, .56, .04), cab=-4), 1866: dict(D=(.40, .50, -.24), E=(-.50, .30), ag=-.06, cab=0, ramp=4), 1882: dict(E=(-.55, .5), D=(.55, .5), ramp=5)}, [(1736, 'uau'), (1760, 'feliz'), (1826, dict(o='dorme', b='bico', s=(-.03, -6))), (1864, 'susto'), (1880, FOCO)], 1736, 1928, frente=junta(tem_copo('D', .9, quando=lambda q: q < 1884), lambda c, s, q: lagrimas(c, s, q, 1764, 1822)), olhar=[(1736, None), (1748, (5., -.4, 2.4)), (1772, (2.6, -.6, 2.4)), (1800, None), (1864, (.4, -20., 2.6)), (1884, (1.5, 9., 2.2))]); T = []
    for i, (n, x, y, U_, l) in enumerate(RODA):
        r = math.degrees(math.atan2(HR[0] - x, -(HR[1] - y))); r = r + (176 - r) * (.45 if y < -.4 else .0) if r > 0 else r - (176 + r) * (.45 if y < -.4 else .0); s = 1 if l == 'D' else -1; o = 'E' if l == 'D' else 'D'; K = {1736: {'r': r, l: (.42, .62, -.12), o: (s * -.44, .7)}, 1756 + i * 3: {l: (.40, .72, .02)}, 1790 + i * 2: {l: (.42, .62, -.12)}, 1866 + i % 4: {'ag': -.04}, 1892 + i: {l: (.44, .50, -.30), o: (s * -.44, .6)}, 1908 + i % 5: {'cab': 6 * (-1) ** i}}
        T.append(Ator(n, [(1736, (x, y, ZP))], K, [(1736, 'feliz'), (1866 + i % 4, 'susto' if i % 2 else 'confuso'), (1902 + i, ('confuso', 'duvida', 'susto')[i % 3] if n != 'chaiw' else 'feliz')], 1736, 1928, U=U_, sem=i * 3 + 1, meio=gamcha if n == 'chaiw' else None, frente=tem_copo(l, .85), olhar=[(1736, (HR[0], HR[1], 2.5)), (1866 + i, (0., -12., 2.6)), (1884 + i % 4, lambda q: tuple(np.array(P(min(q, 1914))) + [0, 0, 1.4]))]))
    return h, T
def R1(Q, q):
    CTX['tons']['amb'] = CLARO; lampadas(Q, q, (-18, -12, -6, 0)); y = plano.pos_R(q); g = lisa((q - 1862) / 12.)
    if q > 1860 and y < 4.: farol_g(Q, q, (0, y + .15, 3.20), g * (1 - .5 * lisa((y + 9) / 9.)), 1.0)
    h, T = _R1(); pinta2(Q, q, T + ([h] if q < 1922 else [])); copo_ar(Q, q, (HR[0] + .10, HR[1] + .35, 2.10), (.35, .30, 2.6), 1884, 24., ZP + .05, .7)
