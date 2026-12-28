# cena2d.py : the man who carries his gas cylinder through the town, one function per scene
from dx_cylinder2d import *
import cv2, os
lisa = plano.lisa
FOCO = dict(o='anel', b='linha', s=(-.012, 13), pu=.027); SONHO = dict(o='dorme', b='sorriso', s=(-.03, -6))
CLARO = (1., .98, .95); NADA = lambda q: ''
def her(P, K, caras, q0, q1, **k): k.setdefault('U', .62); k.setdefault('so', NADA); return AtorH('hir', P if callable(P) else [(q0, P)] if not isinstance(P, list) else P, K, caras, q0, q1, sem=2, **k)
def pinta2(Q, q, A):
    """far to near, counting the place that moves"""
    def d(a): i = int(np.clip(q - a.q0, 0, a.n - 1)); return proj(q, a.W[i] + (np.array(a.base(q), float) if getattr(a, 'base', None) else 0))[1]
    for a in sorted(A, key=lambda a: -d(a)): a.desenha(Q, q)
def ombro_px(a, sg): n = np.array(a.N, float); return a.m.p0 + a.m.M @ np.array([n[0] + sg * .27, n[1] + .10])
def entre(q, a, b, A, B_): return np.array(A, float) + (np.array(B_, float) - np.array(A, float)) * lisa((q - a) / float(b - a))
# ---------------------------------------------------------------- A1: the code
PLACA_A = (0, -.38 + YPL, ZPL)
@uma
def _A1():
    h = her((.02, .10, 0), {-30: dict(r=4, fr=20, E=(-.30, .52, -.55), D=(.4, .6)), 40: dict(cab=-6, fr=24), 72: dict(cab=5), 92: dict(fr=6, cab=0, ramp=8), 104: dict(E=(-.62, -.35), ag=-.05, ramp=6), 126: dict(cab=-8, E=(-.60, -.10)), 150: dict(cab=6)}, [(-30, dict(o='anel', b='o', s=(-.055, -8), pu=.030)), (56, FOCO), (82, 'uau'), (104, 'feliz'), (122, SONHO), (152, 'feliz')], -20, 177, so=lambda q: 'E', olhar=[(-30, (0, -.75, .75)), (90, None), (112, (.55, -.6, 2.2)), (156, None)])
    w = Ator('biwi', [(-20, (1.02, 1.30, 0))], {-30: dict(r=52, E=(-.40, .45), D=(.52, .16)), 60: dict(D=(.48, .25), cab=4), 100: dict(r=-20, cab=-6, ramp=9), 130: dict(D=(.50, .30))}, [(-30, 'feliz'), (96, 'duvida'), (128, 'confuso')], -20, 177, U=.58, sem=5, frente=junta(roti_m('D'), belan('E', -14)), olhar=[(-30, (1.5, 2.2, 1.1)), (98, (0, -.2, 1.2))]); return h, w
def A1(Q, q):
    CTX['tons']['amb'] = CLARO; h, w = _A1(); w.desenha(Q, q); h.desenha(Q, q); u = lisa((q - 92) / 14.); P = entre(q, 92, 106, PLACA_A, (.44, -.20, .98)); z = proj(q, PLACA_A)[1]; f = proj(q, PLACA_A)[2]; R = f / z * (.185 - .055 * u)
    cintila(Q, q, (0, -.60, ZPL + .02), 62, 92, .24, 5, 3, .06); lupa_t(Q, q, P, R, 'C-25' if q < 95 else '', ombro_px(h, 1)); balao(Q, q, (690, 400), 215, 113, 166, lambda c: bau_t(c, .10, .86, .7 + .3 * math.sin(q * .3)), (.12, .0, 1.78))
# ---------------------------------------------------------------- B1: the stove dies
@uma
def _B1():
    g = lambda sg: (lambda q: (-.62 + sg * .17, .28, .80 + .10 * lisa((q - 238) / 5.)))
    h = her(lambda q: tuple(np.array(plano.her_B(q)) + [0, .16 * (1 - lisa((q - 250) / 8.)), 0]), {158: dict(r=8, wE=1, wD=1, fr=16), 214: dict(fr=30, ag=.10), 236: dict(fr=34, ag=.26, ramp=6), 243: dict(fr=-6, ag=-.04, wE=0, wD=0, E=(-.48, -.56), D=(.48, -.56), ramp=4), 256: dict(ag=.10), 264: dict(r=-158, ramp=6)}, [(158, 'feliz'), (212, 'esperto'), (236, 'furia'), (246, 'feliz')], 158, 302, so=lambda q: 'ED', liE=g(-1), liD=g(1), tras=na_cabeca(quando=lambda q: q >= 243, ang=lambda q: 4 * math.sin(q * .5)), olhar=[(158, None), (222, (-.62, .2, .7)), (244, None), (262, (-2.2, 5., 1.6))])
    w = Ator('biwi', [(158, (.62, 1.02, 0))], {158: dict(r=-6, E=(-.42, .42), D=(.52, .10)), 188: dict(D=(.56, -.10), cab=5), 208: dict(D=(.50, .16), cab=-3), 246: dict(r=-46, ag=-.05, ramp=6), 258: dict(r=40, cab=5, ramp=7), 276: dict(r=-52, E=(-.62, -.35), D=(.50, .30), ag=.08, inc=6, ramp=5)}, [(158, 'sorri'), (186, 'feliz'), (226, 'confuso'), (250, 'susto'), (274, 'grita')], 158, 302, U=.60, sem=5, frente=junta(roti_m('D'), belan('E', -10)), olhar=[(158, None), (190, (.9, .8, 1.5)), (214, None), (228, (-.62, .4, 1.)), (254, (1.5, 2.0, 1.1)), (274, (-2.2, 2.4, 1.3))]); return h, w
def B1(Q, q):
    CTX['tons']['amb'] = CLARO; h, w = _B1(); pinta2(Q, q, [h, w]); poeira(Q, q, (STOVE[0] + BOCAS[1], STOVE[1] - .1, 1.16), .30, 251, 7, vida=28, cor=('#9AA0B0', '#C8CCD8', '#F0F2F8'), vz=.8, alfa=.7)
    if 264 < q < 296: poeira(Q, q, lambda k: tuple(np.array(plano.her_B(k)) + [0, -.2, .03]), .34, 264, 1, cont=(264, 292), vida=14, cor=('#D8B8A0', '#F0DCC8', '#FFFFFF'), vz=.5, alfa=.5)
# ---------------------------------------------------------------- C1: seat C-25
PUB = [(-4, 1, 'smast'), (-3, 1, 'mu1'), (-2, 1, 'pk1'), (-1, 1, 'rap'), (0, 1, 'mu2'), (1, 1, 'pk2'), (2, 1, 'mu3'), (3, 1, 'rap2'), (-3, 2, 'pk3'), (-1, 2, 'mu3'), (0, 2, 'smast'), (2, 2, 'rap'), (-2, 2, 'mu2'), (1, 2, 'mu1'), (-1, 3, 'pk1'), (1, 3, 'rap2'), (0, 3, 'pk3')]
@uma
def _C1():
    h = her(lambda q: (plano.cin_C(q), -.50, 0), {283: dict(r=92, E=(-.4, .6), D=(.4, .6)), 338: dict(r=74, ramp=9), 366: dict(fr=8, wE=1, wD=1), 378: dict(inc=-12, ag=.12, fr=-6, ramp=4), 386: dict(inc=8, fr=14, ag=0, wE=0, wD=0, E=(-.62, -.30), D=(.66, -.22), ramp=4), 408: dict(E=(-.45, .5), D=(.50, .30), fr=22, inc=4, cab=6), 445: dict(fr=-12, inc=-8, E=(-.70, -.45), D=(.70, -.45), ramp=3), 472: dict(fr=2, inc=0, E=(-.44, .75), D=(.44, .75), ag=.12, r=14)}, [(283, FOCO), (340, 'uau'), (366, 'esperto'), (377, 'furia'), (386, 'feliz'), (410, 'uau'), (445, 'susto'), (470, dict(o='lido', b='reta', s=(.0, -12)))], 283, 502, so=lambda q: 'ED', liE=lambda q: (-.20, .14, 1.02), liD=lambda q: (.10, .10, .82), olhar=[(283, None), (344, (.2, -.55, 1.3)), (408, (.05, -.55, .85)), (474, None)], frente=lambda c, s, q: _pipoca_cabeca(c, s, q))
    T = []
    for n_, (i, j, e) in enumerate(PUB + [(-2, 0, 'pk2'), (2, 0, 'mu1')]):
        x, y, z = i * DXC, j * DYC - .02, j * DZC + .06; k0 = 384 + n_ % 6; K = {283: dict(r=6 * math.sin(n_ * 2.), E=(-.42, .52, -.4), D=(.36, .42, -.16)), k0: dict(r=float(np.clip(math.degrees(math.atan2(-.6 - x, y + .6)), -60, 60)), ag=-.05, ramp=6), 448 + n_ % 5: dict(ag=.12, inc=5)}
        T.append(Ator(e, [(283, (x, y, z))], K, [(283, ('uau', 'feliz', 'sorri', 'neutro')[n_ % 4]), (k0, ('bravo', 'confuso', 'susto', 'duvida')[n_ % 4]), (450 + n_ % 6, ('susto', 'feliz', 'bravo')[n_ % 3])], 283, 502, U=.58, sem=n_ * 3 + 1, sombra=0, extra=dict(pernas=[]), frente=_balde if n_ % 3 == 0 or j == 0 else None, olhar=[(283, (0, -6., 2.4)), (k0, (-.6, -.5, 1.3))]))
    return h, T
def _balde(c, s, q):
    """striped popcorn bucket in the hand"""
    x, y = mao_de(s); q_ = pol([(x - .20, y - .30), (x + .20, y - .30), (x + .15, y + .10), (x - .15, y + .10)]); c.drawPath(q_, F('#FFFDF4')); c.save(); c.clipPath(q_, doAntiAlias=True); [c.drawLine(x + u, y - .4, x + u * .75, y + .2, S(.05, '#E8322E')) for u in (-.15, -.05, .05, .15)]; c.restore(); c.drawPath(q_, S(.034)); [(c.drawCircle(x + u, y - .33 - v, .055, F('#FFF2C0')), c.drawCircle(x + u, y - .33 - v, .055, S(.020, '#B8903A'))) for u, v in ((-.13, 0), (0, .02), (.13, 0), (-.06, .06), (.07, .06))]; h = el(x, y - .02, .085, .070); c.drawPath(h, F(MAO)); c.drawPath(h, S(.026))
def _pip(c, x, y, k, a=0.):
    """one stale popcorn"""
    c.save(); c.translate(x, y); c.rotate(a); [(c.drawCircle(u * k, v * k, .52 * k, F('#F2DCA0')), c.drawCircle(u * k, v * k, .52 * k, S(.16 * k, '#7A5A2A'))) for u, v in ((-.45, .1), (.42, .16), (0, -.42))]; [c.drawCircle(u * k, v * k, .44 * k, F('#FFF0C0')) for u, v in ((-.45, .1), (.42, .16), (0, -.42), (0, .1))]; c.drawCircle(0, .05 * k, .16 * k, F('#C88A3A')); c.restore()
def _pipoca_cabeca(c, s, q):
    if q > 456: [_pip(c, x, y, .085, a) for i, (x, y, a) in enumerate(((-.22, -.40, 10), (.10, -.46, 60), (.36, -.24, 120), (-.46, -.06, 200))) if q > 456 + i * 5]
RAS = (0., .16, .84)
def C1(Q, q):
    CTX['tons']['amb'] = (.90, .88, 1.06); h, T = _C1(); pinta2(Q, q, T)
    if q >= 377:         # torn seat: dark slit with stuffing
        k = 1 - math.exp(-(q - 377) * .30); r = random.Random(4); p, z, f = proj(q, RAS); m = f / z
        def f_(c):
            c.save(); c.translate(float(p[0]), float(p[1])); c.scale(m, m); g = pol([(-.015 - .15 * k * a, y) for a, y in ((0, -.27), (.55, -.16), (.8, -.02), (.6, .12), (0, .24))] + [(.015 + .15 * k * a, y) for a, y in ((.7, .10), (.9, -.04), (.5, -.17))]); c.drawPath(g, F('#2A0E18')); c.drawPath(g, S(.020)); [(c.drawCircle(a * k, b, w, F('#FFF6E4')), c.drawCircle(a * k, b, w, S(.010, '#B8A48A'))) for a, b, w in ((-.10, -.10, .045), (.11, -.06, .050), (-.08, .08, .045), (.08, .10, .042), (.0, .17, .05))]; c.restore()
        Q.pinta(f_)
        for j in range(16):  # flying fluff
            t = (q - 377) / 30.; w = np.array(RAS) + [r.uniform(-.5, .5) * min(t, .8) * 1.4, -.15 - .4 * t, r.uniform(.3, 1.6) * t - 1.3 * t * t]
            if t < 1.6 and w[2] > .05: p_, z_, f0 = proj(q, w); k_ = f0 / z_ * r.uniform(.018, .040); Q.pinta(lambda c: (c.drawCircle(float(p_[0]), float(p_[1]), k_ * 1.15, F('#8A7A6A')), c.drawCircle(float(p_[0]), float(p_[1]), k_, F('#FFF8EA'))))
    h.desenha(Q, q)
    if q >= 443:         # old popcorn shoots out
        r = random.Random(9); L = []
        for j in range(54):
            t = (q - 443 - r.uniform(0, 16)) / 30.; vx, vy, vz = r.uniform(-1.3, 1.5), r.uniform(-1.1, -.1), r.uniform(2.2, 4.3)
            if t < 0: continue
            w = np.array(RAS) + [vx * t, vy * t - .1, vz * t - 4.9 * t * t]; w[2] = max(w[2], .04); p, z, f = proj(q, w)
            if z > .6: L.append((z, float(p[0]), float(p[1]), f / z * r.uniform(.028, .040), r.uniform(0, 360) + (q * 14 if w[2] > .05 else 0)))
        Q.pinta(lambda c: [_pip(c, x, y, k, a) for _, x, y, k, a in sorted(L, reverse=True)])
# ---------------------------------------------------------------- E1, E2: room C-25
@uma
def _E1():
    def P(q): u = lisa((q - 483) / 46.); x = -1.95 + 1.18 * u; b = lisa((q - 546) / 8.) - .4 * lisa((q - 556) / 10.); g = lisa((q - 562) / 18.); return (x + .26 * b + .72 * g, -.80 + .20 * b + .95 * g, 0)
    return her(P, {483: dict(r=92, E=(-.4, .6), D=(.4, .6)), 526: dict(r=70, cab=-6, ramp=9), 544: dict(inc=-8, ramp=5), 550: dict(inc=16, r=88, ramp=4), 560: dict(inc=0, ag=.05)}, [(483, FOCO), (524, 'uau'), (542, 'furia'), (556, 'feliz')], 483, 582, frente=abraco(), tras=abraco_t(), olhar=[(483, None), (522, (.1, -.75, 1.85)), (546, (.6, -.6, 1.2)), (560, (.3, -1.2, 1.3))])
def E1(Q, q):
    CTX['tons']['amb'] = CLARO; vapor_p(Q, q, 554); _E1().desenha(Q, q)
    if 553 <= q < 561: p = proj(q, (-.10, -.25, 1.1))[0]; Q.estrela(float(p[0]), float(p[1]), 230 * (1 - (q - 553) / 8.), '#FFE9A0', 1., 12, 6, .05)
def vapor_p(Q, q, q0): [poeira(Q, q, (x, .25, z), .75, q0, 2, cont=(q0, q0 + 60), vida=34, cor=('#E4F4F8', '#F6FCFE', '#FFFFFF'), vz=.6, seed=i, alfa=.34) for i, (x, z) in enumerate(((0, .5), (.1, 1.2), (-.1, 1.8)))]
HE2 = lambda q: (2.35 - 1.05 * lisa((q - 566) / 26.) + .22 * lisa((q - 660) / 6.), .62, 0)
@uma
def _E2():
    w = Ator('pehel', [(563, (-.12, .10, -.36))], {563: dict(r=6, E=(-.50, .10), D=(.42, -.70), ag=0), 576: dict(D=(.52, -.30), cab=7), 588: dict(D=(.42, -.70), cab=-7), 600: dict(D=(.52, -.30), cab=7), 612: dict(r=34, D=(.50, .10), cab=0, ramp=5), 626: dict(ag=-.08, r=40), 634: dict(E=(-.64, -.20), D=(.72, -.10), inc=8, ag=.05, ramp=4), 648: dict(D=(.42, -.72), inc=-10, ramp=4), 655: dict(D=(.78, -.06), inc=14, ramp=3), 668: dict(inc=4)}, [(563, SONHO), (610, 'confuso'), (622, 'susto'), (631, 'furia'), (635, 'grita'), (666, 'furia')], 563, 681, U=.76, sem=6, sombra=0, extra=dict(pernas=[]), fala=(634, 666), frente=_escova_b, olhar=[(563, None), (609, (1.35, .5, 1.3))])
    h = her(HE2, {563: dict(r=-88, E=(-.4, .6), D=(.4, .6)), 592: dict(r=-38, ag=.03), 622: dict(cab=-8, ag=-.03), 634: dict(inc=6, ag=.06, r=-24), 661: dict(inc=16, ag=.12, cab=14, ramp=3)}, [(563, 'feliz'), (600, dict(o='ponto', b='bico', s=(-.04, -8))), (626, 'medo'), (661, dict(o='fecho', b='grade', s=(.03, 14)))], 563, 681, frente=junta(abraco(), olho_roxo(-1, lambda q: lisa((q - 664) / 4.))), olhar=[(563, None), (594, (-.1, .1, 1.5))]); return w, h
def _escova_b(c, s, q):
    """long bath brush"""
    if 610 < q < 648 or q >= 655: return
    x, y = mao_de(s); c.save(); c.translate(x, y); c.rotate(-150 + 10 * math.sin(q * .5) if q < 610 else 20); c.drawLine(0, .25, 0, -.70, S(.085)); c.drawLine(0, .25, 0, -.70, S(.045, '#D89A5A')); g = ret(-.11, -.98, .11, -.62, .06); c.drawPath(g, F('#D89A5A')); c.drawPath(g, S(.034)); g = ret(.10, -.96, .22, -.64, .02); c.drawPath(g, F('#FFF6E4')); c.drawPath(g, S(.026)); h = el(0, 0, .085, .072); c.drawPath(h, F(MAO)); c.drawPath(h, S(.026)); c.restore()
def E2(Q, q):
    CTX['tons']['amb'] = CLARO; w, h = _E2(); h.desenha(Q, q); w.desenha(Q, q); espuma2(Q, q, (-.82, .30, -.30, .10, .80, .93), 58, 2, (.055, .12)); espuma2(Q, q, (.30, .78, -.28, .05, .78, .86), 26, 5, (.045, .09))
    for j in range(7):      # single bubbles float up
        t = ((q - 563) + j * 17) % 90; x = -.7 + j * .27 + .06 * math.sin(q * .08 + j); p, z, f = proj(q, (x, -.2 + .05 * j, .95 + t * .014)); k = f / z * (.035 + .012 * (j % 3)); Q.pinta(lambda c: (c.drawCircle(float(p[0]), float(p[1]), k, F('#EAF8FF', .35)), c.drawCircle(float(p[0]), float(p[1]), k, S(3.4, '#FFFFFF', .95)), c.drawCircle(float(p[0]) - k * .35, float(p[1]) - k * .35, k * .22, F('#FFFFFF'))), alfa=min(1, t / 8., (90 - t) / 10.))
    A_, B_ = np.array([.48, -.1, 1.55]), np.array(HE2(661)) + [-.12, -.12, 1.30]
    if 654 <= q < 680:      # flying soap hits his eye
        t = (q - 654) / 7.; P = A_ + (B_ - A_) * t + [0, 0, .5 * t * (1 - t)] if t < 1 else B_ + [-.4 * (t - 1), -.15 * (t - 1), .22 * (t - 1) - .34 * (t - 1) ** 2]; no_mundo(Q, q, P, .62, lambda c: ((lambda g: (c.drawPath(g, F('#FF9AC4', 1, gl((-.2, -.1), (.2, .1), ['#FFD0E4', '#FF8ABA', '#D85A92'], None))), c.drawPath(g, S(.040))))(ret(-.21, -.13, .21, .13, .08))), q * 38)
        if 661 <= q < 669: p = proj(q, B_)[0]; Q.estrela(float(p[0]), float(p[1]), 330 * (1 - (q - 661) / 8.), '#FFF2B0', 1., 12, 7, .05)
# ---------------------------------------------------------------- G1: black eye, still in love
@uma
def _G1(): return her(lambda q: (.04 * math.sin(q * .06), plano.y_G(q), 0), {662: dict(r=178, E=(-.4, .6), D=(.4, .6), ag=.04), 700: dict(cab=-7), 726: dict(cab=5), 748: dict(cab=12, ag=.02), 776: dict(cab=8)}, [(662, 'cansado'), (706, dict(o='meio', b='onda', s=(-.01, -24))), (738, 'sorri'), (766, SONHO)], 662, 804, frente=junta(abraco(ang=lambda q: 3 * math.sin(q * .10)), olho_roxo(-1)), olhar=[(662, None), (738, lambda q: (0, plano.y_G(q) + .6, .9)), (764, None)])
def G1(Q, q):
    CTX['tons']['amb'] = (.94, .93, 1.02); y = plano.y_G(q); cao(Q, q, (.72, y - 1.35, 0), 2, 'vem', .52); _G1().desenha(Q, q)
    [halo(Q, q, (0, yy + .15, zz), .55, '#FFD08A', .5) for yy, zz in ((-5.4, 3.35), (-9.3, 3.15), (-13.2, 3.35))]
    if 742 <= q < 800:
        for j in range(3):
            t = (q - 742 - j * 13) % 39
            if q >= 742 + j * 13: p, z, f = proj(q, (.34 + .06 * j + .05 * math.sin(t * .2), y + .15, 1.25 + t * .013)); k = f / z * .075 * min(1, t / 6.); Q.pinta(lambda c: (coracao(c, float(p[0]), float(p[1]), float(k * 1.28), '#1A1420'), coracao(c, float(p[0]), float(p[1]), float(k))), alfa=min(1, (39 - t) / 8.))
# ---------------------------------------------------------------- H1: house number C-25
@uma
def _H1(): return her(plano.her_H, {785: dict(r=180, E=(-.4, .6), D=(.4, .6)), 838: dict(cab=-5), 862: dict(r=96, ag=-.05, ramp=9), 880: dict(pula=.16, ramp=4), 885: dict(pula=0, ag=.10, ramp=4), 898: dict(pula=.14, ag=0, ramp=4), 903: dict(pula=0, ag=.08, ramp=4)}, [(785, 'cansado'), (848, 'confuso'), (866, 'uau')], 785, 929, frente=junta(abraco(sobe=lambda q: .10 * lisa((q - 872) / 8.)), olho_roxo(-1)), tras=abraco_t(), olhar=[(785, None), (848, (CASA['placa'][0], 0, 1.9)), (862, (.9, -4.1, 2.0))])
def H1(Q, q):
    CTX['tons']['amb'] = (.94, .93, 1.02); u = plano.luz_H(q); X, Y, Z = CASA['placa']; halo(Q, q, (X, -.40, Z + .46), .75, '#FFD890', .85 * u); halo(Q, q, (.06, -1.75, 3.35), .55, '#FFD08A', .5); halo(Q, q, (.06, -5.25, 3.45), .55, '#FFD08A', .5); cintila(Q, q, (X, Y - .05, Z), 868, 926, .44, 5, 3, .055); cao(Q, q, (.62, -2.9 - .9 * (1 - lisa((q - 785) / 50.)), 0), 2, 'senta', .50, g=(-.4, -.5)); _H1().desenha(Q, q)
# ---------------------------------------------------------------- I1: the baba
@uma
def _I1():
    h = her((-.66, -.72, 0), {910: dict(r=90, E=(-.4, .6), D=(.4, .6)), 926: dict(wD=1, ramp=5), 948: dict(wD=0, D=(.4, .6), ramp=5), 958: dict(r=58, ramp=9), 1006: dict(ag=-.04, cab=-6), 1040: dict(cab=0), 1082: dict(ag=.06, r=44, ramp=5), 1098: dict(fr=14, cab=6)}, [(910, 'feliz'), (926, FOCO), (950, 'feliz'), (1012, 'orgulho'), (1056, 'confuso'), (1080, 'susto'), (1098, 'confuso')], 910, 1125, so=lambda q: 'D' if 918 <= q < 953 else '', liD=lambda q: (CASA['sino'][0] - .10, -.18 + .05 * (1 - lisa((q - 930) / 4.)) * -1, CASA['sino'][2]), frente=junta(abraco(maos=lambda q: 'E' if 918 <= q < 953 else 'ED', sobe=lambda q: .12 * lisa((q - 1008) / 10.) * (1 - lisa((q - 1050) / 10.))), olho_roxo(-1)), tras=abraco_t(), olhar=[(910, None), (922, (.4, -.85, 1.35)), (962, (1.0, -.85, 1.4)), (1010, (.55, .0, 1.4)), (1092, (-.5, -1.2, .6)), (1106, (.55, .2, 1.4))])
    b = Ator('baba', plano.baba_I, {960: dict(r=-20, E=(-.42, .7), D=(.44, .5)), 1012: dict(fr=18, r=-34, ramp=9), 1030: dict(D=(.34, .10, .10)), 1042: dict(fr=-8, E=(-.60, -.30), D=(.58, -.34), ag=-.05, ramp=5), 1079: dict(fr=16, E=(-.44, .40), D=(.64, .34), inc=6, ramp=4), 1092: dict(D=(.66, .52), ramp=3), 1099: dict(D=(.66, .30), ramp=3), 1106: dict(D=(.66, .52), ramp=3)}, [(960, 'sorri'), (1016, 'duvida'), (1034, 'susto'), (1052, 'medo'), (1079, 'grita'), (1112, 'medo')], 960, 1125, U=.62, sem=8, treme=.9, fala=(1079, 1110), frente=oculos_l(), olhar=[(960, (-.6, -.7, 1.4)), (1012, (-.5, -1.0, .95)), (1076, (-.6, -.7, 1.3))]); return h, b
def I1(Q, q):
    CTX['tons']['amb'] = (1., .96, .96); X, Y, Z = CASA['placa']; halo(Q, q, (X, -.40, Z + .46), .7, '#FFD890', .75); h, b = _I1(); q >= 968 and b.desenha(Q, q); h.desenha(Q, q)
    if 931 <= q < 944: p = proj(q, (CASA['sino'][0], -.16, CASA['sino'][2]))[0]; [Q.pinta(lambda c, a=a: c.drawLine(float(p[0]) + 46 * math.cos(a), float(p[1]) + 46 * math.sin(a), float(p[0]) + 84 * math.cos(a), float(p[1]) + 84 * math.sin(a), S(9, '#FFD23E')), alfa=min(1, (944 - q) / 5.)) for a in np.linspace(-2.6, -.5, 4)]
    if q >= 1048 and q < 1082: suor_m(Q, q, b)
def suor_m(Q, q, s):
    """drops of fear fly off a head"""
    m = s.m
    for j in range(4):
        t = ((q * 1.0 + j * 6) % 24) / 24.; sg = -1 if j % 2 else 1; P = m.p0 + m.M @ (s.Hc + np.array([sg * (.52 + .32 * t), -.40 - .28 * t + .5 * t * t])); k = m.D * .055 * (1 - t * .5); g = el(float(P[0]), float(P[1]), k, k * 1.35); Q.pinta(lambda c: (c.drawPath(g, F('#8AD8F6')), c.drawPath(g, S(k * .35, '#1E6A9A'))), alfa=1 - t)
# ---------------------------------------------------------------- K1: a whole life with cylinders
@uma
def _K1():
    K = {1106: dict(r=26, E=(-.44, .55), D=(.50, -.10, .20), fr=6)}
    for a in plano.BATE_K: K[a - 12] = dict(D=(.86, .10, -.16), ag=0, ramp=5); K[a - 5] = dict(D=(.52, .44, -.52), ag=.05, ramp=3)
    return Ator('baba_j', lambda q: (plano.x_K(q), .52, 0), K, [(1106, FOCO), (1133, 'orgulho'), (1150, 'sorri'), (1166, 'feliz')], 1106, 1198, U=.64, sem=8, frente=junta(oculos_l(), martelinho('D', _ang_K)), olhar=[(1106, lambda q: (plano.x_K(q) + .35, 0, .9)), (1168, None)])
def _ang_K(q): return 20 + 62 * max(0., 1 - min(abs(q - a) for a in plano.BATE_K) / 7.)
def K1(Q, q):
    CTX['tons']['amb'] = CLARO; b = _K1(); b.desenha(Q, q)
    for a in plano.BATE_K:
        if 0 <= q - a < 12: p, z, f = proj(q, (plano.x_K(a) + .32, .02, .86)); k = f / z * (.10 + .022 * (q - a)); [Q.pinta(lambda c, an=an: c.drawLine(float(p[0]) + k * .7 * math.cos(an), float(p[1]) + k * .7 * math.sin(an), float(p[0]) + k * 1.2 * math.cos(an), float(p[1]) + k * 1.2 * math.sin(an), S(8, '#FFD23E')), alfa=1 - (q - a) / 12.) for an in np.linspace(-2.9, -.25, 6)]
# ---------------------------------------------------------------- L1: not a treasure
PL_L = (-.36, -.10, .98)
@uma
def _L1():
    h = her((-.40, .16, 0), {1179: dict(r=10, E=(-.4, .6), D=(.4, .6)), 1200: dict(cab=5), 1246: dict(cab=-8, ag=-.04, ramp=5), 1262: dict(r=28, cab=4), 1284: dict(ag=.08, fr=8)}, [(1179, 'feliz'), (1204, SONHO), (1246, 'susto'), (1262, 'confuso'), (1286, 'triste')], 1179, 1310, frente=junta(abraco(), olho_roxo(-1)), olhar=[(1179, None), (1246, (.6, .2, 1.4)), (1270, (-.35, -.4, .8)), (1290, (.6, .2, 1.4))])
    b = Ator('baba', [(1179, (.66, .34, 0))], {1179: dict(r=-46, E=(-.60, .16, .0), D=(.44, .60)), 1212: dict(D=(.56, .12), cab=4), 1231: dict(D=(.62, -.20), cab=-7, ramp=6), 1240: dict(cab=7), 1249: dict(cab=-6), 1260: dict(D=(.52, .20), cab=0, fr=10), 1282: dict(D=(.60, -.42), fr=2)}, [(1179, 'fala'), (1230, 'ordem'), (1262, 'fala'), (1284, 'esperto')], 1179, 1310, U=.62, sem=8, fala=(1194, 1296), frente=junta(oculos_l(), bengala(lambda q: np.array(PL_L) + [.19 + .02 * math.sin(q * .4), -.06, .10 + .015 * math.sin(q * .3)], 'E')), olhar=[(1179, (-.4, 0, 1.3)), (1256, (-.36, -.1, .9)), (1284, (-.4, 0, 1.3))]); return h, b
def L1(Q, q):
    CTX['tons']['amb'] = CLARO; h, b = _L1(); h.desenha(Q, q); b.desenha(Q, q); balao(Q, q, (330, 380), 205, 1196, 1246, lambda c: bau_t(c, .10, .86, .8), (-.42, .1, 1.80))
    if 1244 <= q < 1254: Q.estrela(330., 380., 330 * (1 - (q - 1244) / 10.), '#FFF2B0', 1., 12, 9, .05)
    balao(Q, q, (330, 380), 205, 1262, 1306, lambda c: folha_t(c, 'TEST', k=.98), (-.42, .1, 1.80))
# ---------------------------------------------------------------- M1: one letter = three months
MESES = (('JAN', 'FEB', 'MAR'), ('APR', 'MAY', 'JUN'), ('JUL', 'AUG', 'SEP'), ('OCT', 'NOV', 'DEC'))
def M1(Q, q):
    CTX['tons']['amb'] = CLARO; z0 = BANC[2] + HC
    for i, x in enumerate(XB4):
        for k in range(3):
            q0 = 1345 + k * 6 + i * 2
            if q < q0: continue
            s = salta(q - q0, .8, .38, .6); P = (x, BANC[1] - .10, z0 + .60 - .205 * k); p, z, f = proj(q, P); m = f / z
            def fn(c, i=i, k=k):
                c.save(); c.translate(float(p[0]), float(p[1])); c.rotate((-3, 2, -2)[k]); c.scale(m * s, m * s); g = ret(-.255, -.092, .255, .092, .02); c.drawPath(g, F('#FFFDF6')); c.save(); c.clipPath(g, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(-.3, -.1, -.185, .1), F('#E8322E')); c.restore(); c.drawPath(g, S(.018)); letra_m(c, MESES[i][k], .035, 0, .135, '#17131E', esp=0); c.restore()
            Q.pinta(fn)
    cintila(Q, q, (XB4[2] + .05, BANC[1] - .30, BANC[2] + ZPL), 1384, 1420, .20, 5, 4, .060)
# ---------------------------------------------------------------- N1: the date is long gone
PAG = (('SEPTEMBER', '2025'), ('OCTOBER', '2025'), ('NOVEMBER', '2025'), ('DECEMBER', '2025'), ('JANUARY', '2026'), ('FEBRUARY', '2026'), ('MARCH', '2026'), ('APRIL', '2026'), ('MAY', '2026'), ('JUNE', '2026'), ('JULY', '2026'), ('AUGUST', '2026'), ('SEPTEMBER', '2026'), ('OCTOBER', '2026'))
def pagina(c, m, a, marca=0.):
    """one page of the wall calendar, metres, origin = middle"""
    w, h = CALW / 2, CALH / 2; g = ret(-w, -h, w, h, .02); c.drawPath(g, F('#FFFDF6')); c.drawRect(skia.Rect.MakeLTRB(-w, -h, w, -h + .42), F('#E8322E')); c.drawPath(g, S(.014)); letra_m(c, m, 0, -h + .135, .150, '#FFFFFF', esp=0); letra_m(c, a, 0, -h + .305, .175, '#FFE9A8', esp=0)
    for j in range(5):
        for i in range(7):
            n = j * 7 + i
            if n < 30: x, y = -w + .145 + i * .135, -h + .53 + j * .150; letra_m(c, str(n + 1), x, y, .070, '#E8322E' if i == 6 else '#2A2636', esp=0)
    if marca > 0: x, y = -w + .145 + 1 * .135, -h + .53 + 4 * .150; A = np.linspace(-1.9, -1.9 + 6.7 * marca, max(4, int(40 * marca))); c.drawPath(cur([(x + .085 * math.cos(t) * (1 + .01 * i), y + .072 * math.sin(t)) for i, t in enumerate(A)]), S(.020, '#1E6ED8'))
@uma
def _N1():
    h = her((-.58, 1.50, 0), {1402: dict(r=88, E=(-.4, .6), D=(.4, .6)), 1470: dict(cab=-6), 1540: dict(ag=-.05, cab=0, ramp=4), 1549: dict(r=38, ag=.10, ramp=7)}, [(1402, 'confuso'), (1474, FOCO), (1538, 'susto'), (1552, 'medo')], 1402, 1572, U=.60, frente=junta(abraco(), olho_roxo(-1)), tras=abraco_t(), olhar=[(1402, (.8, 1.50, 2.0)), (1550, None)])
    b = Ator('baba', [(1402, (1.28, 1.60, 0))], {1402: dict(r=-84, E=(-.55, .16), D=(.44, .6)), 1470: dict(E=(-.62, .06), cab=-5), 1500: dict(cab=5), 1544: dict(r=-60, E=(-.62, -.42), D=(.58, -.38), ramp=6)}, [(1402, 'fala'), (1540, 'orgulho')], 1402, 1572, U=.60, sem=8, fala=(1418, 1556), frente=junta(oculos_l(), bengala(lambda q: (.35 + .40 - .12 * lisa((q - 1476) / 20.), 2.80, 2.06 - .70 * lisa((q - 1526) / 10.)), 'E', quando=lambda q: q < 1542)), olhar=[(1402, (-.6, 1.4, 1.4)), (1470, (.2, 1.62, 1.8)), (1545, (-.6, 1.4, 1.4))]); return h, b
def N1(Q, q):
    CTX['tons']['amb'] = CLARO; n = plano.folhas_N(q); i = int(n); u = n - i; X, Y, Z = CALP; cor = lambda k: PAG[min(k, len(PAG) - 1)]; W_ = (-CALW, CALW, -CALH, CALH)
    parede(Q, q, (X, Y - .02, Z), 1., lambda c: pagina(c, *cor(i + (1 if u > 0 else 0)), marca=lisa((q - 1520) / 16.) if n == 0 else 0), W_, vol=False)
    for k in range(max(0, i - 9), i + 1):        # pages that were torn off fly towards the lens
        t = (q - 1537 - k / .36) / 30.
        if n > 0 and 0 <= t < .9: r = random.Random(k); P = np.array([X, Y - .05, Z]) + [r.uniform(-1.5, 1.2) * t, -2.4 * t - .02, 1.1 * t - 2.6 * t * t]; p, z, f = proj(q, P); a = r.uniform(-90, 90) * t * 2; sx = math.cos(t * 5 + k) * .8 + .2; (z > .7) and Q.pinta(lambda c, k=k: (c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(a), c.scale(f / z * max(abs(sx), .15), f / z), pagina(c, *cor(k)), c.restore()))
    h, b = _N1(); pinta2(Q, q, [h, b])
# ---------------------------------------------------------------- O1: the water test
@uma
def _O1():
    b = Ator('baba', [(1553, (1.62, .42, 0))], {1553: dict(r=-52, E=(-.52, .16), D=(.44, .55)), 1600: dict(fr=16, E=(-.55, .06)), 1640: dict(D=(.62, -.45), cab=-6, ramp=6), 1656: dict(D=(.62, -.25), cab=5)}, [(1553, 'fala'), (1606, FOCO), (1640, 'ordem')], 1553, 1679, U=.62, sem=8, fala=(1568, 1664), frente=oculos_l(), olhar=[(1553, (0, 0, 1.4)), (1600, (.6, .8, 1.2))])
    h = her((-1.50, .30, 0), {1553: dict(r=58, E=(-.4, .6), D=(.4, .6)), 1604: dict(fr=14, cab=5), 1642: dict(fr=-6, ag=-.04, ramp=5)}, [(1553, 'confuso'), (1600, FOCO), (1640, 'susto')], 1553, 1679, frente=junta(abraco(), olho_roxo(-1)), tras=abraco_t(), olhar=[(1553, (0, .8, 1.3))]); return h, b
def O1(Q, q):
    CTX['tons']['amb'] = CLARO; x, y, z = TANQ; FU = (x + .62 - .20, y - .12, z + .42)
    if q < 1586: poeira(Q, q, lambda k: (x + (.62 if k % 2 else -.62), y - .3, z + 1.08), .30, 1562, 2, cont=(1562, 1580), vida=14, cor=('#BFEAF6', '#E8FAFF', '#FFFFFF'), vz=.8, alfa=.7)
    bolhas(Q, q, FU, 1606, 1690, 120, 3, .09, .62, 22, .040); h, b = _O1(); pinta2(Q, q, [h, b]); tique(Q, q, (x - .62, y - .5, z + .30), 1606, 1640, .40); circulo(Q, q, (FU[0] - .02, FU[1] - .4, FU[2] + .10), .20, 1642, 1679, esp=15)
# ---------------------------------------------------------------- P1: he has been hugging it all day
@uma
def _P1():
    b = Ator('baba', [(1660, (.66, 1.38, -.16))], {1660: dict(r=-30, E=(-.40, -.02), D=(.40, -.02)), 1700: dict(pula=-.10, ramp=8), 1722: dict(pula=.04, ramp=8), 1742: dict(pula=-.16, ramp=6)}, [(1660, 'medo'), (1724, 'susto')], 1660, 1763, U=.60, sem=8, treme=.9, frente=junta(oculos_l(), capacete_v), olhar=[(1660, (0, 0, 1.2))])
    h = her((-.04, -.06, 0), {1660: dict(r=0, E=(-.4, .6), D=(.4, .6), cab=9), 1674: dict(cab=-9, ramp=10), 1690: dict(cab=9, ramp=10), 1706: dict(cab=-7, ramp=10), 1719: dict(cab=0, ag=-.04, ramp=5), 1736: dict(fr=8, ag=0), 1746: dict(ag=.08, cab=5)}, [(1660, SONHO), (1716, 'neutro'), (1726, 'confuso'), (1738, dict(o='anel', b='onda', s=(-.050, -20), pu=.017))], 1660, 1763, frente=junta(abraco(ang=lambda q: 5 * math.sin((q - 1660) * .196) * (1 - lisa((q - 1712) / 8.))), olho_roxo(-1), lambda c, s, q: suor(c, s, q, 1732, 1763, 1)), olhar=[(1660, None), (1726, (0, -.5, .8)), (1738, None)]); return h, b
def P1(Q, q):
    CTX['tons']['amb'] = CLARO; h, b = _P1(); b.desenha(Q, q); h.desenha(Q, q)
    if q < 1716:
        for j in range(4):
            t = (q - 1664 - j * 10) % 40
            if q >= 1664 + j * 10: p, z, f = proj(q, (-.46 + .30 * j - (.0 if j < 2 else -.1), -.1, 1.42 + t * .012)); k = f / z * .075 * min(1, t / 6.); Q.pinta(lambda c: (coracao(c, float(p[0]), float(p[1]), float(k * 1.28), '#1A1420'), coracao(c, float(p[0]), float(p[1]), float(k))), alfa=min(1, (40 - t) / 8.))
# ---------------------------------------------------------------- Q1: he checks every cylinder now
def g_Q(q): t = min(max(q - 1874, 0), 40) / 26.; return tuple(np.array([-.98, .86, 0]) + (np.array([PORTA[0], 3.4, 0]) - np.array([-.98, .86, 0])) * min(1., t * t * .9))
@uma
def _Q1():
    g = AtorH('gaswala', g_Q, {1744: dict(r=26, E=(-.4, .6), D=(.4, .6)), 1800: dict(cab=5), 1852: dict(cab=-6, ag=.08), 1868: dict(r=-160, ramp=8)}, [(1744, 'sorri'), (1822, 'duvida'), (1846, 'triste')], 1744, 1906, so=NADA, U=.62, sem=11, frente=abraco('A-24', manga='#4A94E0'), tras=abraco_t('A-24'), olhar=[(1744, None), (1800, (0, .8, 1.4)), (1870, (-2.2, 5., 1.5))])
    h = her((-.02, .80, 0), {1744: dict(r=-46, E=(-.4, .6), D=(.44, .6), fr=6), 1786: dict(fr=16), 1818: dict(cab=-5), 1838: dict(fr=-2, D=(.44, .5), ramp=6), 1846: dict(cab=8, ramp=4), 1853: dict(cab=-8, ramp=4), 1860: dict(cab=6, ramp=4), 1866: dict(r=-28, E=(-.84, -.16), cab=0, ag=-.04, ramp=5), 1884: dict(E=(-.84, -.10))}, [(1744, 'esperto'), (1786, FOCO), (1838, 'bravo'), (1864, 'ordem'), (1888, 'orgulho')], 1744, 1906, so=lambda q: 'D' if q < 1842 else 'ED', olhar=[(1744, (-.98, .8, 1.0)), (1842, (-.98, .8, 1.5)), (1868, (-2.2, 2.6, 1.5))])
    w = Ator('biwi', [(1744, (.98, 1.38, 0))], {1744: dict(r=40, E=(-.42, .45), D=(.52, -.05)), 1790: dict(D=(.54, .15), cab=4), 1846: dict(r=-24, cab=-4, ramp=9)}, [(1744, 'feliz'), (1850, 'esperto')], 1744, 1906, U=.58, sem=5, frente=junta(roti_m('D'), belan('E', -12)), olhar=[(1744, (1.5, 2.1, 1.2)), (1848, (-.4, .8, 1.4))]); return g, h, w
def Q1(Q, q):
    CTX['tons']['amb'] = CLARO; g, h, w = _Q1(); pinta2(Q, q, [g, w, h]); P = entre(q, 1758, 1776, (-.36, .40, .86), (-.90, .62, 1.13)) if q < 1800 else entre(q, 1836, 1850, (-.90, .62, 1.13), (-.36, .40, .80))
    if q < 1856: p, z, f = proj(q, (-.90, .62, 1.05)); lupa_t(Q, q, P, f / z * .185, 'A-24' if 1770 <= q < 1842 else '', ombro_px(h, -1), tam=.98)
# ---------------------------------------------------------------- R1: she tells everybody, and the photo is the first frame
ARQ = os.path.join(plano.H, 'quadro0.jpg')
@uma
def _foto(): a = cv2.imread(ARQ); return None if a is None else a[:, :, ::-1].astype(np.float32) / 255
def cartaz(Q, q):
    a = _foto()
    if a is None: return
    w, h = FOTO_W / 2, FOTO_W * 8 / 9; X, Y, Z_ = FOTO; C4 = [proj(q, (X + s * w, Y, Z_ + t * h)) for s, t in ((-1, 1), (1, 1), (1, -1), (-1, -1))]; d = np.float32([p * Q.e for p, _, _ in C4]); e = max(np.linalg.norm(d[1] - d[0]) / a.shape[1], 1e-3); b = cv2.GaussianBlur(a, (0, 0), .45 / e) if e < .7 else a; G = cv2.getPerspectiveTransform(np.float32([(0, 0), (a.shape[1], 0), (a.shape[1], a.shape[0]), (0, a.shape[0])]), d); H_, L_ = Q.a.shape[:2]; im = cv2.warpPerspective(b, G, (L_, H_), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); m = np.zeros((H_, L_), np.float32); cv2.fillPoly(m, [np.round(np.clip(d, -20000, 20000) * 16).astype(np.int32)], 1., cv2.LINE_AA, 4); z = float(np.mean([c[1] for c in C4]))
    if Q.z is not None: m = m * np.clip((Q.z - (z - .12)) / .05, 0, 1)
    m = m[..., None]; Q.a[:] = Q.a * (1 - m) + im * m
@uma
def _R1():
    T = [Ator('biwi', [(1887, (-.34, 1.42, 0))], {1887: dict(r=-20, E=(-.70, -.62), D=(.44, .45), ag=0), 1908: dict(ag=.10, cab=6), 1916: dict(ag=0), 1924: dict(ag=.10, cab=-5), 1932: dict(ag=0), 1940: dict(ag=.10, cab=5)}, [(1887, 'fala'), (1922, 'feliz')], 1887, 1981, U=.58, sem=5, fala=(1900, 1978), olhar=[(1887, (-1.6, .9, 1.4))])]
    for i, (n, x, y, r) in enumerate((('mu1', -1.72, 1.20, 40), ('mu2', -1.98, .52, 60), ('mu3', .22, .72, -36))): T.append(Ator(n, [(1887, (x, y, 0))], {1887: dict(r=r + 90 * np.sign(r) * .4, E=(-.42, .5), D=(.42, .5)), 1908 + i * 4: dict(E=(-.34, .16, .0), ag=.14, inc=6, ramp=5), 1916 + i * 4: dict(ag=0), 1924 + i * 4: dict(ag=.14), 1932 + i * 4: dict(ag=0), 1940 + i * 4: dict(ag=.14)}, [(1887, 'uau'), (1908 + i * 4, 'feliz')], 1887, 1981, U=.58, sem=i * 4 + 9, olhar=[(1887, (x + 1.2 * np.sign(r), y + .10, 1.75)), (1926 + i * 3, (x + 1.2 * np.sign(r), y - .05, 1.5))]))
    return T
def R1(Q, q):
    CTX['tons']['amb'] = CLARO; cartaz(Q, q); C = np.array(cam(q)[0], float); pinta2(Q, q, [a for a in _R1() if a.W[0][1] > C[1] + 1.0])
