# cena2d.py : the watchman, his bird and the windows, one function per scene
from dx_khirki2d import *
from moeda2d import raios
NQ = plano.NQ; lisa = plano.lisa
FOCO = dict(o='anel', b='linha', s=(-.012, 13), pu=.027)
PAZ = dict(o='dorme', b='sorriso', s=(-.03, -4))
TONTO = dict(o='meio', b='onda', s=(.01, -18), pu=.020)
FRIA, QUEN, LUAR, AURORA = (.92, .95, 1.06), (1.04, .99, .93), (.86, .91, 1.10), (1.05, .98, .98)
def amb(t): CTX['tons']['amb'] = t
def pinta2(Q, q, A, **k):
    """far to near, counting the place that moves"""
    def d(a): i = int(np.clip(q - a.q0, 0, a.n - 1)); return proj(q, a.W[i] + (np.array(a.base(q), float) if getattr(a, 'base', None) else 0))[1]
    for a in sorted(A, key=lambda a: -d(a)): a.desenha(Q, q, **k)
def her(P, K, caras, q0, q1, **k): k.setdefault('U', .62); k.setdefault('meio', cachecol(('#3E7AC8', '#8AC0F4', '#22488A'), '#FFE6B8')); return Ator('chowk', P if callable(P) else P if isinstance(P, list) else [(q0, P)], K, caras, q0, q1, sem=2, **k)
def dormem(Q, q, L):
    """heads in beds: L = [(bed, name, face, shivers)]"""
    for i, n, cara, fr in L: P, l = cab_cama(i); deitado(Q, q, P, n, l, cara, sem=i * 2 + 1, frio_=fr(q) if callable(fr) else fr)
FORA = (-6.5, 7.5, 3.9, 9.)
def neva(Q, q, n=240, area=FORA, **k): neve_cai(Q, q, area, n, **k)
# ---------------------------------------------------------------- A1: he opens the windows (frame 0 = last frame of the film)
def mao_fl(x, lado, f, u=.55, z=.62): return lambda q: folha(x, lado, f(q), u, z)
@uma
def _A1():
    return her(plano.her_A, {-30: dict(r=66, wE=1, wD=1, ag=.02), 20: dict(wE=0, wD=0, E=(-.46, .55), D=(.46, .55), ramp=6), 34: dict(r=8, ramp=9), 52: dict(r=-20), 92: dict(r=-64, wE=1, wD=1, ramp=7), 116: dict(wE=0, wD=0, E=(-.46, .6), D=(.46, .6))}, [(-30, 'calmo'), (24, 'sorri'), (60, 'calmo'), (118, 'sorri')], -20, 139,
        liE=lambda q: folha(XJ[2], -1, plano.abre_A2(q), .60, .55) if q < 50 else folha(XJ[1], 1, plano.abre_A1(q), .55, .80), liD=lambda q: folha(XJ[2], -1, plano.abre_A2(q), .85, .85) if q < 50 else folha(XJ[1], 1, plano.abre_A1(q), .80, .55), olhar=[(-30, (2.5, 3.0, 1.55)), (26, (2.2, -2.5, 1.5)), (56, (.2, .6, 1.4)), (88, (-.3, 2.0, 1.5)), (118, (.6, -2., 1.5))])
def A1(Q, q):
    amb(FRIA); neva(Q, q); _A1().desenha(Q, q); fr = .5 + .8 * lisa((q - 18) / 8.)
    dormem(Q, q, [(1, 'mu1', None if q < 112 else 'medo', .4 if q < 112 else 1.2), (2, 'gu1', None if q < 26 else 'medo', fr)])
    rajada(Q, q, XJ[2], -12, 139, 100, 1., 1); rajada(Q, q, XJ[1], 105, 139, 90, 1., 2)
    if q > 40: P = (GANCHO[0], GANCHO[1], GANCHO[2]); gaiola(Q, q, P, 'canta', ang=7 * math.sin(q * .17) * lisa((q - 100) / 10.))
    P, l = cab_cama(2); bafo(Q, q, (P[0] + .30, P[1] - .1, P[2] + .1), 2, 139, 30, .22)
# ---------------------------------------------------------------- B1: the heat runs away
def cam_B(u): K = np.array([(ANG[0], ANG[1] + .1, .62), (ANG[0] - .05, .75, .72), (-1.75, 1.35, 1.05), (-2.35, 2.35, 1.12), (-2.70, 3.25, 1.02), (-2.80, 4.9, 1.0), (-2.9, 7.0, .4)]); v = np.linspace(0, 1, len(K)); return [float(np.interp(u, v, K[:, j])) for j in range(3)]
@uma
def _B1():
    a = Ator('gu2', [(121, (-2.02, .22, 0))], {121: dict(r=62, ag=.80, E=(.10, .62, -.20), D=(.30, .66, -.16)), 148: dict(cab=6), 172: dict(E=(-.10, .55, .25), D=(.62, .45, .55), ramp=5, r=74), 190: dict(D=(.55, .5, .15), ramp=4), 200: dict(D=(.62, .45, .60), ramp=4)}, [(121, 'medo'), (160, 'confuso'), (174, 'grita'), (206, 'triste')], 121, 228, U=.60, sem=3, treme=.9, meio=coberto('gu2', .56, ate=.62), frente=nariz(), olhar=[(121, (ANG[0], ANG[1], .6)), (158, (-1.35, .15, 1.35)), (196, (-1.1, -2.3, 1.1))])
    b = Ator('mino', [(121, (-.62, .52, 0))], {121: dict(r=-58, ag=.74, E=(.30, .62, -.18), D=(.10, .62, -.20)), 180: dict(E=(-.62, .3, .5), ramp=5)}, [(121, 'medo'), (166, 'uau'), (200, 'triste')], 121, 228, U=.50, sem=8, treme=.9, meio=coberto('mino', .56, ate=.62), frente=nariz(), olhar=[(121, (ANG[0], ANG[1], .6)), (162, (-1.35, .35, 1.2)), (200, (-.7, -2.2, 1.1))]); return a, b
def B1(Q, q):
    amb(QUEN); neva(Q, q); dormem(Q, q, [(1, 'mu1', 'medo', 1.2)]); T = _B1(); pinta2(Q, q, T); chamas(Q, q, (ANG[0], ANG[1], .03), 1., 1. - .35 * lisa((q - 150) / 70.)); foguinhos(Q, q, cam_B, 104, 218, 15, 62, .34); rajada(Q, q, XJ[0], 60, 240, 34, .7, 4)
# ---------------------------------------------------------------- C1: everybody asks, he listens to the bird
HC1 = (1.60, .74, 0.)
@uma
def _C1():
    h = her(HC1, {210: dict(r=4, D=(.60, .20, .72), E=(-.46, .6)), 262: dict(cab=0), 282: dict(cab=9, r=14, ramp=10), 306: dict(cab=5), 322: dict(cab=10)}, [(210, 'calmo'), (276, PAZ)], 210, 337, frente=mao_pinjra('D', lambda q: 'canta', 1.22, -1), olhar=[(210, (.7, .3, 1.4)), (244, (2.5, .2, 1.4)), (270, None)])
    a = Ator('gu3', [(210, (.52, .50, 0))], {210: dict(r=58, E=(.30, .60, -.10), D=(.44, .6)), 232: dict(E=(.55, .60, .05), ramp=5), 246: dict(E=(.30, .55, -.30)), 268: dict(E=(-.62, .42, -.1), D=(.62, .42, -.1), ramp=6), 300: dict(E=(-.4, .4, -.5), D=(.4, .4, -.5))}, [(210, 'bravo'), (264, 'confuso'), (300, 'triste')], 210, 337, U=.61, sem=6, treme=.8, meio=coberto('gu3'), frente=nariz(), olhar=[(180, (1.5, .05, 1.5))])
    b = Ator('mu1', [(210, (2.66, .46, 0))], {210: dict(r=-58, E=(-.42, .6), D=(-.10, .55, -.3)), 240: dict(D=(.55, .55, .0), ramp=5), 256: dict(D=(.30, .5, -.3)), 270: dict(E=(-.6, .4, .0), D=(.6, .4, .0), ramp=6)}, [(210, 'medo'), (238, 'bravo'), (268, 'confuso')], 210, 337, U=.60, sem=9, treme=.8, meio=coberto('mu1'), frente=nariz(), olhar=[(210, (1.6, .74, 1.5))])
    d = Ator('gu2', [(210, (.98, 1.02, 0))], {210: dict(r=30, E=(-.4, .5), D=(.4, .5))}, [(210, 'medo')], 210, 337, U=.60, sem=12, treme=1., meio=coberto('gu2'), frente=nariz(), olhar=[(210, (1.6, .74, 1.5))])
    return h, [a, b, d]
def C1(Q, q):
    amb(FRIA); neva(Q, q); rajada(Q, q, XJ[1], 150, 340, 34, .75, 5); rajada(Q, q, XJ[2], 150, 340, 34, .75, 6); h, T = _C1(); pinta2(Q, q, T + [h]); exclama(Q, q, (.55, .4, 2.15), 236, '#FFD23E', '?', 1.1, 34)
    if hasattr(h, 'gai'): g = h.gai; notas_c(Q, q, lambda a: g, 278, 330, 12, 36, 34.)
    [bafo(Q, q, (x, .2, 1.32), 214 + i * 9, 337, 36, .16) for i, x in enumerate((.75, 2.45))]
# ---------------------------------------------------------------- D1: the owner shouts
SD = (3.02, .72, 0.)
def gelo_b(c, s, q):
    """icicles on the big moustache, snow on the bald head"""
    g = s._p; a = g.ang or 0; v = (g.vira or 0) * 1.12; c.save(); c.rotate(a)
    for x, h in ((-.23, .20), (-.13, .13), (.13, .15), (.24, .22)): t = pol([(v + x - .032, .185), (v + x + .032, .185), (v + x, .185 + h)]); c.drawPath(t, F('#D6F0FF')); c.drawPath(t, S(.018, '#3A6A9A'))
    k = cur([(-.30, -.36), (-.18, -.54), (.02, -.60), (.22, -.54), (.32, -.37), (.16, -.42), (0, -.46), (-.16, -.42)], True, .8); c.drawPath(k, F('#FFFFFF')); c.drawPath(k, S(.034, '#6A8AC8')); c.restore()
@uma
def _D1():
    s = Ator('seth', [(306, (4.3, .90, 0)), (340, SD, 'freio')], {306: dict(r=-52, E=(-.55, .4), D=(.55, .4)), 344: dict(D=(.66, .40, .60), ramp=5), 354: dict(D=(.62, .45, .30), ramp=4), 364: dict(D=(.66, .40, .62), ramp=4), 376: dict(D=(.60, .5, .2), E=(-.62, .30, .3), ramp=5), 388: dict(D=(.66, .4, .6), ramp=4), 401: dict(E=(-.82, .10, .42), D=(.50, .4, -.3), r=-26, ag=.06, ramp=5), 416: dict(E=(-.70, .30, .10), ramp=4), 424: dict(E=(-.84, .10, .46), D=(.84, .10, .30), ag=-.04, ramp=4)}, [(306, 'bravo'), (342, 'grita'), (403, dict(o='anel', b='falo', s=(.045, 24), pu=.026, bk=1.25)), (438, 'furia')], 306, 451, U=.66, sem=4, fala=(403, 438), frente=gelo_b, olhar=[(306, (1.5, .7, 1.5)), (400, (2.2, -2.2, 1.6))])
    h = her((1.62, .72, 0), {319: dict(r=52, E=(-.60, .25, .70), D=(.44, .7)), 350: dict(inc=-4), 402: dict(cab=5, inc=-6, ramp=5)}, [(319, 'calmo'), (346, dict(o='ponto', b='reta', s=(-.03, -10))), (404, 'calmo')], 319, 451, frente=mao_pinjra('E', lambda q: 'canta' if q < 342 else 'senta', 1.15, 1), olhar=[(319, (3., .7, 1.6))])
    g = Ator('mu1', [(319, (4.02, 1.00, 0))], {319: dict(r=-20, E=(-.3, .4), D=(.3, .4))}, [(319, 'medo')], 319, 451, U=.60, sem=9, treme=1.2, meio=coberto('mu1'), frente=nariz(), olhar=[(319, SD)]); return s, h, g
def D1(Q, q):
    amb(FRIA); neva(Q, q); rajada(Q, q, XJ[2], 250, 460, 40, .75, 8, (.9, -2.6, -.5)); s, h, g = _D1(); pinta2(Q, q, [g, h, s]); bafo(Q, q, (2.72, .3, 1.42), 346, 451, 22, .22, -.3)
    if 404 <= q < 440: raio_v(Q, q, s)
def raio_v(Q, q, s):
    """shout lines beside the head"""
    m, H_ = s.m, s.Hc
    def f(c):
        for sg in (-1, 1):
            for a in (-.42, 0, .42): k = .70 + .05 * math.sin(q * 1.4 + a * 5); d = np.array([sg * math.cos(a), math.sin(a)]); p0, p1 = [m.p0 + m.M @ (H_ + d * r + np.array([0, .10])) for r in (k, k + .24)]; c.drawLine(*map(float, p0), *map(float, p1), S(m.D * .070)); c.drawLine(*map(float, p0), *map(float, p1), S(m.D * .038, '#FFD23E'))
    Q.pinta(f)
# ---------------------------------------------------------------- E1: nails, and out of the door
BAT = (462, 474, 486, 498)
def martelo_q(q):
    """hammer hand: up and down on the four hits"""
    k = 0.
    for b in BAT: k = max(k, lisa((q - (b - 9)) / 5.) * (1 - lisa((q - (b - 3)) / 3.)))
    i = 0 if q < 480 else 1; P = np.array((XJ[2] + .66, YW - .22, ZS + (.42, 1.06)[i] + (.02 if i == 0 else .06))); return P + np.array([.16, -.16, .52]) * k + np.array([.10, -.10, .06])
def P_seth_E(q): t = lisa((q - 504) / 18.); u = lisa((q - 522) / 16.); return (3.72 + .30 * t + .22 * u, 2.62 - .06 * t - .25 * u, 0.)
@uma
def _E1():
    s = Ator('seth', P_seth_E, {433: dict(r=-66, wE=1, D=(.10, .6, -.05), E=(.4, .6, .2)), 503: dict(wE=0, E=(.5, .4, .1), D=(.5, .4, .1), ramp=5), 518: dict(r=62, E=(-.30, .75, .02), D=(.30, .75, .02), ramp=5), 530: dict(E=(-.2, .55, -.1), D=(.3, .55, -.1)), 540: dict(r=40, D=(.80, .35, .22), E=(-.42, .6), ramp=5), 552: dict(D=(.72, .4, .0), ramp=4), 560: dict(D=(.82, .35, .25), ramp=4)}, [(433, 'furia'), (508, 'bravo'), (538, 'grita'), (566, 'orgulho')], 433, 576, U=.66, sem=4, liE=martelo_q, frente=lambda c, a, q: martelo_m('E')(c, a, q) if q < 512 else None, olhar=[(433, (XJ[2] + .3, YW - .5, 1.5)), (506, (4.7, 1.7, 1.4)), (538, (5.4, .9, 1.5))])
    def P(q): u = lisa((q - 521) / 9.); v = lisa((q - 528) / 26.); return (4.62 + .16 * u + .26 * v, 2.30 + .25 * u + 2.5 * v, 0.)
    h = her(P, {433: dict(r=-46, E=(-.40, .6), D=(.40, .6)), 470: dict(cab=5), 521: dict(E=(-.7, .1, .3), D=(.7, .1, .3), ag=.08, inc=6, ramp=4), 540: dict(E=(-.45, .5), D=(.45, .5), inc=0)}, [(433, 'triste'), (478, 'medo'), (520, 'susto')], 433, 576, olhar=[(433, (2.7, 2.9, 1.6)), (504, (3.9, 2.3, 1.6)), (536, None)]); return s, h
def E1(Q, q):
    amb(QUEN); neva(Q, q, 170); dormem(Q, q, [(2, 'gu1', 'uau' if q > 460 else 'confuso', 0)]); s, h = _E1(); pinta2(Q, q, [h, s])
    for i, b in enumerate(BAT):
        if 0 <= q - b < 7: p, z, f = proj(q, (XJ[2] + .66, YW - .2, ZS + (.36 if i < 2 else 1.10))); Q.estrela(float(p[0]), float(p[1]), 210 * (1 - (q - b) / 7.), '#FFE9A0', 1., 20 * i, 6, .05)
    if q > 512: rajada(Q, q, XP, 512, 580, 44, .7, 3, (-.6, -3.0, -.4))
# ---------------------------------------------------------------- F1: out in the snow, the bird stays inside
@uma
def _F1(): return her(plano.her_F, {558: dict(r=195, E=(.16, .42, -.30), D=(.10, .44, -.42), fr=6), 640: dict(cab=0)}, [(558, 'triste'), (628, 'medo'), (664, 'triste')], 558, 707, frente=nariz(), treme=.4, olhar=[(558, (1.5, 13., .8)), (630, (0., 3.5, 1.9)), (672, (.6, 14., 1.0))])
def pegadas(Q, q, P, q0, passo=11, lado=.13):
    """footprints in the snow behind somebody"""
    for j, a in enumerate(range(q0, q - 5, passo)):
        x, y, _ = P(a); s = 1 if j % 2 else -1; p, z, f = proj(q, (x + s * lado, y + .1 * s * 0, .015)); k = f / z
        if z > .5: Q.pinta(lambda c: (c.drawPath(el(float(p[0]), float(p[1]), k * .085, k * .045), F('#7A8AD0', .55)), c.drawPath(el(float(p[0]), float(p[1]) + k * .012, k * .070, k * .030), F('#5A68B4', .55))))
def F1(Q, q):
    amb(LUAR); [halo(Q, q, (x, YF + .1, ZS + .75), 1.0, '#FFB45A', .30) for x in XJ]; amb((1.12, 1.04, .92)); gaiola(Q, q, (GANCHO[0], GANCHO[1], GANCHO[2]), 'canta', frente=.30, l=-1); amb(LUAR); pegadas(Q, q, plano.her_F, 560); _F1().desenha(Q, q); neva(Q, q, 170, (-8, 9, 4., 11.6), z=(0., 5.))
    if q > 626: p = proj(q, (GANCHO[0], GANCHO[1], 2.05))[0]; notas_c(Q, q, p, 634, 700, 12, 36, 30., -1)
# ---------------------------------------------------------------- G1: warm at last
@uma
def _G1():
    a = Ator('gu2', [(689, (.62, .46, 0))], {689: dict(r=26, ag=.86, E=(-.3, .4, -.5), D=(.3, .4, -.5), cab=-10)}, [(689, dict(o='dorme', b='sorriso', s=(-.02, -4)))], 689, 829, U=.60, sem=3, meio=coberto('gu2', .56, ate=.62), pisca=False); b = Ator('mino', [(689, (1.20, .42, 0))], {689: dict(r=-24, ag=.80, E=(-.3, .4, -.5), D=(.3, .4, -.5), cab=-16)}, [(689, dict(o='dorme', b='sorriso', s=(-.02, -4)))], 689, 829, U=.50, sem=8, meio=coberto('mino', .56, ate=.62), pisca=False); return a, b
SONO = dict(o='dorme', b='sorriso', s=(-.03, -5))
def G1(Q, q):
    amb(QUEN); neva(Q, q, 170); dormem(Q, q, [(0, 'mu1', SONO, 0), (1, 'seth', SONO, 0), (2, 'gu1', SONO, 0)]); pinta2(Q, q, _G1()); P, l = cab_cama(1); zzz(Q, q, (P[0] - .1, P[1] - .2, P[2] + .30), 712, 800, 18, tam=.24, dx=-.006); gaiola(Q, q, GANCHO, 'canta' if q < 792 else 'tonta', ang=2 * math.sin(q * .08))
# ---------------------------------------------------------------- H1: the song stops
@uma
def _H1(): return her(plano.her_H, {811: dict(r=180, E=(-.4, .7), D=(.4, .7)), 836: dict(r=168, ag=.05), 846: dict(r=6, ramp=10, E=(-.44, .7), D=(.44, .7)), 896: dict(E=(-.6, .1), D=(.6, .1), ramp=5)}, [(811, 'triste'), (838, 'duvida'), (852, 'confuso'), (884, 'susto')], 811, 924, frente=nariz(), olhar=[(811, None), (846, (0, 3., 2.0))], anda=False)
def H1(Q, q):
    a, b = plano.CAI; amb(LUAR); _H1().desenha(Q, q); neva(Q, q, 130, (-6, 6, 4., 12.)); amb(QUEN); u = lisa((q - a) / (b - a)) ** 1.6; m = 'canta' if q < 828 else 'senta' if q < 846 else 'tonta' if q < b - 1 else 'cai'
    gaiola(Q, q, GANCHO, m, ang=2 * math.sin(q * .1) + (6 * math.exp(-(q - b) / 9.) * math.sin((q - b) * .7) if q >= b else 0), cai=u)
    if q < 846: p = proj(q, (GANCHO[0] + .12, GANCHO[1], 1.98))[0]; notas_c(Q, q, p, 806, 826, 10, 30, 36.)
# ---------------------------------------------------------------- I1: shovel against glass
def pa_I(q):
    """grip and blade of the shovel in the world"""
    x, y, _ = plano.her_I(q); H0 = np.array([x, y, 0.]); r = lisa((q - 928) / 9.); s = lisa((q - 940) / 10.); up, hit = plano.golpe(q); G0, B0 = np.array([4.38, 4.62, 1.24]), np.array([4.38, 4.66, -.02]); G1_, B1_ = H0 + [.34, .22, 1.02], H0 + [-.42, .26, .55]; Gu, Bu = H0 + [.24, .30, 1.02], H0 + [.34, .42, 2.02]; Gh, Bh = H0 + [-.05, -.02, 1.18], H0 + [-.36, -1.02, 1.72]
    if q < 940: k = lisa((q - 930) / 10.); return G0 + [0, .10 * k, .30 * k], B0 + [0, .12 * k, .38 * k]
    G, B_ = G0 + [0, .10, .30] + (G1_ - G0 - [0, .10, .30]) * s, B0 + [0, .12, .38] + (B1_ - B0 - [0, .12, .38]) * s; G, B_ = G + (Gu - G) * up, B_ + (Bu - B_) * up; return G + (Gh - G) * hit, B_ + (Bh - B_) * hit
@uma
def _I1():
    f = lambda k: (lambda q: tuple(pa_I(q)[0] + (pa_I(q)[1] - pa_I(q)[0]) * k)); return her(plano.her_I, {906: dict(r=150, wE=0, wD=0, E=(-.6, .2), D=(.6, .2)), 920: dict(wE=1, wD=1, ramp=6), 944: dict(r=196), 1012: dict(r=170)}, [(906, 'medo'), (922, FOCO), (944, 'furia'), (1014, 'medo')], 906, 1030, liE=f(.12), liD=f(.42), anda=False, frente=nariz(), olhar=[(906, (4.4, 4.6, 1.)), (944, lambda q: (plano.her_I(q)[0] - .5, 3.4, 1.8))])
def I1(Q, q):
    amb(LUAR); [halo(Q, q, (x, YF + .1, ZS + .75), 1.0, '#FFB45A', .30) for x in XJ]; h = _I1(); atras = plano.golpe(q)[1] > .4
    if atras: belcha(Q, q, *pa_I(q))
    h.desenha(Q, q)
    if not atras: belcha(Q, q, *pa_I(q)); [no_mundo(Q, q, tuple(pa_I(q)[0] + (pa_I(q)[1] - pa_I(q)[0]) * k), .62, lambda c: (c.drawPath(el(0, 0, .085, .075), F('#FBF4F2')), c.drawPath(el(0, 0, .085, .075), S(.026)))) for k in (.12, .42)] if q > 924 else None
    for i in (0, 1, 2):
        b = plano.QB[i]; estilhaco(Q, q, XJ[i], b, 38, 1, i); poeira(Q, q, (XJ[i], YF + .5, ZS + .8), .8, b, 9, vida=26, cor=('#CFE0FF', '#EAF2FF', '#FFFFFF'), alfa=.55)
    poeira(Q, q, (4.38, 4.7, .1), .45, 934, 8, vida=24, cor=('#CFE0FF', '#EAF2FF', '#FFFFFF'), alfa=.7); neva(Q, q, 160, (-7, 8, 4., 8.4), z=(0., 5.))
# ---------------------------------------------------------------- J1: catch him! and he falls
QF = 1125                                   # the seth hits the floor
def P_J(q): t = lisa((q - 1066) / 13.); a = lisa((q - 1084) / 14.); b = lisa((q - 1102) / 14.); return (-.12 + .10 * t + .16 * a + .16 * b, 1.10 - .10 * t - .38 * a - .32 * b, 0.)
@uma
def _J1():
    s = Ator('seth', [(1012, (-.34, YC - .06, HC - .46))], {1012: dict(r=0, E=(-.5, .5), D=(.5, .5), fr=-46), 1020: dict(fr=0, ramp=6), 1026: dict(D=(.70, .35, .72), E=(-.6, .3, .1), ramp=4), 1036: dict(D=(.62, .45, .45), ramp=3), 1044: dict(D=(.72, .35, .75), ramp=3), 1058: dict(E=(-.5, .4), D=(.5, .4))}, [(1012, 'susto'), (1024, dict(o='anel', b='falo', s=(.045, 24), pu=.024, bk=1.25)), (1056, 'furia')], 1012, 1072, U=.66, sem=4, sombra=0, anda=False, extra=dict(pernas=[]), fala=(1024, 1056), olhar=[(1012, None), (1026, (.6, -2.5, 1.7))])
    f = Ator('seth', P_J, {1060: dict(r=8, E=(-.55, .4), D=(.55, .4)), 1084: dict(D=(.70, .3, .5), inc=5), 1096: dict(inc=-13, E=(-.75, .2, .1), D=(.75, .2, .1), ramp=8), 1108: dict(inc=15, cab=14, ag=.12, ramp=7), 1117: dict(fr=62, ag=.55, E=(-.5, .5, .2), D=(.5, .5, .2), ramp=8)}, [(1060, 'furia'), (1088, 'confuso'), (1098, TONTO), (1116, dict(o='xis', b='onda', s=(0, -18)))], 1060, 1130, U=.66, sem=4, olhar=[(1060, (.6, -2.5, 1.7)), (1096, None)])
    h = her((.52, 4.55, 0), {1012: dict(r=0, E=(.2, .6, -.1), D=(.3, .6, .1))}, [(1012, FOCO), (1100, 'medo')], 1012, 1156, frente=nariz(), olhar=[(1012, (-.2, 1.7, 1.2)), (1100, lambda q: P_J(q))]); return s, f, h
def J1(Q, q):
    neva(Q, q, 170); amb(LUAR); s, f, h = _J1(); h.desenha(Q, q); amb(FRIA); dormem(Q, q, [(0, 'mu1', TONTO if q > 1030 else SONO, 0), (2, 'gu1', TONTO if q > 1040 else SONO, 0)])
    if q < 1068: s.desenha(Q, q)
    elif q < QF: f.desenha(Q, q); tontura(Q, q, f, 1098, QF)
    else:
        x, y, _ = P_J(q); k = 1 - .10 * math.exp(-(q - QF) * .3) * math.cos((q - QF) * .8); caido(Q, q, (x + .06, y - .05, 0.), 'seth', k); poeira(Q, q, (x - .3, y + .15, .05), .5, QF, 9, vida=18, cor=('#B89C8C', '#D8C4B8', '#EADCD2'), alfa=.45)
        p, z, fo = proj(q, (x + .85, y - .1, .55))
        for j in range(4): a = q * .16 + j * 1.571; r = fo / z * .055; X, Y = float(p[0]) + fo / z * .30 * math.cos(a), float(p[1]) + fo / z * .10 * math.sin(a); Q.pinta(lambda c: (c.save(), c.translate(X, Y), c.rotate(q * 7 + j * 40), [c.drawPath(pol([(math.cos(i * .6283 - 1.5708) * r * (1.7 if i % 2 == 0 else .78), math.sin(i * .6283 - 1.5708) * r * (1.7 if i % 2 == 0 else .78)) for i in range(10)]), pt) for pt in (S(r * .55), F('#FFD23E'))], c.restore()))
    if q > 1026: [rajada(Q, q, XJ[i], 1000, 1160, 30, .7, 11 + i) for i in (0, 1, 2)]
def caido(Q, q, P, nome, k=1., l=1, cara=None):
    """somebody flat on his belly on the floor, seen from the side, head towards +x * l"""
    ch = EL[nome]; h, w = ch.h, ch.w; p = D(ang=(74 + 2 * math.sin(q * .08)) * l, vira=.06 * l, sobe=0, q=q, cara=dict(cara or dict(o='xis', b='onda', s=(0, -18, 0, -18), g=(0, 0))), reb=(1, 1, 0, 1)); Hd = np.array([1.02 * l, -.50])
    def fn(c):
        c.save(); c.scale(1, k)
        for dy in (-.10, .02): perna(c, (-.42 * l, -.30 + dy), (-1.36 * l, -.10 + dy), 0, -l, .062, TR, (-.90 * l, -.22 + dy), 0., B.pano(ch)[1])
        B.membro(c, (.42 * l, -.44), (1.30 * l, -.06), 0, .060, .060, joelho=(.92 * l, -.20), ab=.8, manga=B.pano(ch)[0]); c.save(); c.translate(.56 * l, -.34); c.rotate(90 * l + (0 if l > 0 else 0)); c.scale(1, 1) ; f = B.forma(w, h, bool(ch.sino)); c.save(); c.clipPath(f, doAntiAlias=True); ch.roupa(c, w, h, .0, None); c.restore(); c.drawPath(f, S(E)); c.restore()
        c.save(); c.translate(*map(float, Hd)); cabeca(c, ch, p); c.restore(); B.membro(c, (.44 * l, -.30), (.70 * l, -.03), 0, .060, .060, joelho=(.40 * l, -.06), ab=.8, manga=B.pano(ch)[0]); c.restore()
    return sprite(Q, q, P, .66 if nome == 'seth' else .61, fn, (-1.9, 1.9, -1.5, .3), sombra=.4, frente=.45)
# ---------------------------------------------------------------- L1: nobody can stand
def queda_k(a, r, ex=0.):
    """keys: gets up, knees give way, again"""
    K = {1138: dict(r=r, ag=.95, E=(-.5, .5, -.4), D=(.5, .5, -.4))}
    for j in range(3): b = a + j * 34; K[b] = dict(ag=.10, inc=ex, E=(-.72, .2, .25), D=(.72, .2, .25), ramp=13); K[b + 13] = dict(inc=-ex * 1.4, ramp=5); K[b + 17] = dict(ag=1., inc=ex * .5, E=(-.55, .45, -.3), D=(.55, .45, -.3), ramp=6)
    return K
@uma
def _L1():
    a = Ator('gu2', [(1138, (-1.98, .12, 0))], queda_k(1142, 20, 12), [(1138, TONTO), (1160, 'susto'), (1174, TONTO), (1196, 'medo'), (1210, TONTO)], 1138, 1242, U=.61, sem=3, treme=.6)
    b = Ator('mu1', [(1138, (-.30, .66, 0))], {1138: dict(r=-12, E=(-.70, .15, .52), D=(.70, .15, .52), ag=.30, inc=8), 1158: dict(inc=-12, ramp=12), 1178: dict(inc=13, ag=.45, ramp=12), 1198: dict(inc=-10, ag=.8, ramp=10), 1216: dict(inc=6, ag=1.)}, [(1138, TONTO)], 1138, 1242, U=.60, sem=9)
    d = Ator('mino', [(1138, (.38, .10, 0))], queda_k(1156, -24, -10), [(1138, TONTO)], 1138, 1242, U=.50, sem=12, treme=.6)
    e = Ator('gu1', [(1138, (-2.55, .88, 0))], queda_k(1150, 30, -9), [(1138, TONTO)], 1138, 1242, U=.61, sem=15, treme=.5); return [a, b, d, e]
def L1(Q, q):
    neva(Q, q, 170); amb(FRIA); [rajada(Q, q, XJ[i], 1100, 1250, 34, .75, 21 + i) for i in (0, 1)]; T = _L1(); chamas(Q, q, (ANG[0], ANG[1], .03), 1., .7); pinta2(Q, q, T); [tontura(Q, q, a, 1138, 1250) for a in (T[1], T[0])]
    engat(Q, q, (-1.02 + .0022 * (q - 1138), -.52, 0), .61, 'gu3', (q - 1138) / 46., 1, TONTO, ang=8 * math.sin(q * .13))
# ---------------------------------------------------------------- M1: out into the fresh air
MONTE = (('seth', .10, .42, .10, .66, -170), ('gu1', -.42, -.28, .10, .60, 160), ('mu1', .52, -.22, .10, .59, -165), ('mino', .06, -.10, .52, .48, 178), ('gu2', -.02, -.62, .10, .60, 175))
@uma
def _M1():
    h = her(plano.her_M, {1224: dict(r=150, E=(.10, .10, .02), D=(.30, .12, .06), fr=26, ag=.12), 1250: dict(ag=.24, fr=32), 1262: dict(ag=.10, fr=24), 1284: dict(ag=.24, fr=32), 1298: dict(ag=.10, fr=24), 1318: dict(ag=.24, fr=32)}, [(1224, dict(o='fecho', b='grade', s=(.03, 14))), (1262, 'furia'), (1290, dict(o='fecho', b='grade', s=(.03, 14)))], 1224, 1336, treme=.5, frente=nariz(), olhar=[(1224, (1.2, 13., .9))]); T = []
    for i, (n, dx, dy, dz, U_, r) in enumerate(MONTE): T.append(Ator(n, [(1224, (0, 0, 0))], {1224: dict(r=r, ag=.95, E=(-.5, .4, -.5), D=(.5, .4, -.5), inc=(-1) ** i * 6, cab=(-1) ** i * 9)}, [(1224, TONTO if i % 2 == 0 else dict(o='xis', b='onda', s=(0, -18)))], 1224, 1336, U=U_, sem=i * 3 + 2, sombra=0, anda=False, base=lambda q, a=dx, b=dy, c_=dz: tuple(np.array(plano.pilha_M(q)) + [a, b, c_ - .16]), treme=.5))
    return h, T
def M1(Q, q):
    amb(LUAR); [halo(Q, q, (x, YF + .1, ZS + .75), 1.0, '#FFB45A', .22) for x in XJ]; h, T = _M1(); P = np.array(plano.pilha_M(q))
    for i in range(12):                                     # track in the snow
        a = max(1200, q - 6 - i * 7); W = np.array(plano.pilha_M(a)); u = min(max((a - 1200) / 24., 0), 1)
        if a > 1200:
            for s in (-.7, .7): p, z, f = proj(q, (W[0] + s * .74 + .5, W[1] - .8 + s * .67, .02)); k = f / max(z, .5); Q.pinta(lambda c: c.drawPath(el(float(p[0]), float(p[1]), k * .16, k * .05), F('#8A98DC', .45)))
    pinta2(Q, q, T); h.desenha(Q, q); m = h.m.p0 + h.m.M @ (h.Hc + np.array(mao_de(h, 'D')))
    for s in (-.55, .55): p = proj(q, P + [-.62 + s * .45, .75 + s * .75, .12])[0]; g = cur([tuple(map(float, m)), tuple(map(float, (m + p) / 2 + [0, 26])), tuple(map(float, p))]); Q.pinta(lambda c: (c.drawPath(g, S(15)), c.drawPath(g, S(8, '#E8C48A'))))
    tontura(Q, q, T[0], 1224, 1340); poeira(Q, q, lambda k: tuple(np.array(plano.pilha_M(k)) + [-.6, .7, .05]), .5, 1226, 2, cont=(1226, 1336), vida=20, cor=('#CFE0FF', '#EAF2FF', '#FFFFFF'), alfa=.6); neva(Q, q, 170, (-5, 9, 4., 11.), z=(0., 5.))
# ---------------------------------------------------------------- N1: what the coal makes
def fn_gas_N(q):
    v = 1 - .86 * lisa((q - 1434) / 26.)
    def f(j, r):
        a0 = r.uniform(0, 120); t = ((q - 1300 + a0) % 150) / 150.; k = min(1., (q - 1318 + 20) / 60.); a = r.uniform(0, 6.28); d = 2.6 * t ** 1.2 * r.uniform(.5, 1.); return (ANG[0] + math.cos(a) * d * .9 + .1 * math.sin(q * .04 + j), ANG[1] + .35 + abs(math.sin(a)) * d * .75, .62 + 1.05 * min(1, t * 2.2) - .30 * t + .06 * math.sin(q * .05 + j)), .20 + .42 * t, v * k * min(1, t * 7) * min(1, (1 - t) * 3)
    return f
def N1(Q, q):
    amb(QUEN); neva(Q, q, 170); ch = dict(o='dorme', b='bico', s=(-.05, -6)) if 1462 <= q < 1484 and (q // 6) % 2 == 0 else SONO; dormem(Q, q, [(0, 'mu1', ch, 0), (1, 'seth', SONO, 0)]); chamas(Q, q, (ANG[0], ANG[1], .03)); gas_k(Q, q, fn_gas_N(q), 40, 2, .42)
# ---------------------------------------------------------------- O1: the bird falls first
def fn_gas_O(q):
    def f(j, r): x = r.uniform(-1.9, 1.7) + .25 * math.sin(q * .018 + j); y = r.uniform(.9, 2.6); z = r.uniform(.55, 1.35 + .9 * lisa((q - 1500) / 70.)) + .06 * math.sin(q * .05 + j * 2); return (x, y, z), r.uniform(.30, .55), .62 * (.7 + .3 * math.sin(q * .04 + j)) * lisa((q - 1470) / 30.)
    return f
def O1(Q, q):
    a, b = plano.CAI_O; amb(QUEN); neva(Q, q, 170); dormem(Q, q, [(1, 'seth', SONO, 0)]); gas_k(Q, q, fn_gas_O(q), 26, 5, .34); P, l = cab_cama(1); zzz(Q, q, (P[0] - .1, P[1] - .2, P[2] + .30), 1494, 1560, 18, tam=.24, dx=-.006); u = lisa((q - a) / (b - a)) ** 1.6; m = 'senta' if q < 1530 else 'tonta' if q < b - 1 else 'cai'
    gaiola(Q, q, GANCHO, m, ang=2 * math.sin(q * .1) + (6 * math.exp(-(q - b) / 9.) * math.sin((q - b) * .7) if q >= b else 0), cai=u)
# ---------------------------------------------------------------- P1: she opens her eyes
HP1 = (1.62, 7.02, 0.)
@uma
def _P1():
    h = her(HP1, {1606: dict(r=170, ag=.82, E=(.16, .62, -.50), D=(.16, .62, -.50)), 1650: dict(E=(.18, .66, -.42), D=(.18, .66, -.42)), 1668: dict(E=(-.44, .62, .22), D=(.44, .62, .22), ramp=5), 1692: dict(E=(-.4, .5, -.3), D=(.4, .5, -.3))}, [(1606, 'triste'), (1636, 'medo'), (1650, 'uau'), (1690, 'feliz')], 1606, 1733, frente=nariz(), olhar=[(1606, (1.62, 7.9, .75)), (1670, lambda q: ave_P(q)), (1696, (.3, 5.9, 1.4))])
    s = Ator('seth', [(1606, (.30, 5.72, 0))], {1606: dict(r=172, ag=.90, E=(-.4, .4, -.5), D=(.4, .4, -.5), cab=8), 1692: dict(cab=0), 1700: dict(E=(-.62, .3, .0), D=(.62, .3, .0), ramp=6)}, [(1606, TONTO), (1690, 'susto'), (1702, dict(o='anel', b='sorriso', s=(-.05, -6), pu=.034))], 1606, 1733, U=.66, sem=4, meio=coberto('seth', .58, ate=.66), pisca=False, olhar=[(1606, None), (1676, lambda q: ave_P(q)), (1696, (.4, 10., 2.2))]); T = []
    for i, (n, x, y, U_, r) in enumerate((('mu1', -.78, 5.30, .60, 190), ('gu1', 1.28, 5.05, .61, 168), ('mino', -.30, 6.35, .48, 200), ('gu2', 2.45, 5.25, .61, 160))): T.append(Ator(n, [(1606, (x, y, 0))], {1606: dict(r=r, ag=.86, E=(-.4, .4, -.5), D=(.4, .4, -.5)), 1694 + i * 2: dict(cab=6)}, [(1606, TONTO if i % 2 else 'cansado'), (1660 + i * 4, 'uau'), (1694 + i * 2, 'feliz')], 1606, 1733, U=U_, sem=i * 3 + 6, meio=coberto(n, .56, ate=.62), olhar=[(1606, None), (1650 + i * 3, lambda q: ave_P(q))]))
    return h, s, T
def ave_P(q):
    """the bird in the world: in the mittens, then to the bald head"""
    a, b = plano.VOA; t = lisa((q - a) / (b - a)); A, B_ = np.array([1.60, 7.46, .98]), np.array([.30, 5.86, 1.46]); return tuple(A + (B_ - A) * t + [0, 0, .62 * math.sin(math.pi * t)])
def P1(Q, q):
    a, b = plano.VOA; amb(AURORA); h, s, T = _P1(); pinta2(Q, q, T + [s]); voo = a <= q < b
    if q >= b: p = no_sar(s, -.47); na_tela_c(Q, p, s.m.D * .52, lambda c: chiriya(c, q, 'canta', -1), 3 * math.sin(q * .2)); notas_c(Q, q, p - [60, 190], 1700, 1730, 9, 34, 34., -1)
    if voo: p, z, f = proj(q, ave_P(q)); na_tela_c(Q, p, f / z * .34, lambda c: chiriya(c, q, 'voa', 1 if proj(q, ave_P(q + 1))[0][0] > p[0] else -1), 0)
    h.desenha(Q, q)
    if q < a:
        e, d = [h.m.p0 + h.m.M @ (h.Hc + np.array(mao_de(h, l))) for l in 'ED']; p = (e + d) / 2 + [0, h.m.D * .02]; k = h.m.D * .62; olho_ = q >= 1646 and not 1650 <= q < 1653; na_tela_c(Q, p, k, lambda c: chiriya(c, q, 'olha' if olho_ else 'cai', 1)) if q < 1658 else na_tela_c(Q, p, k, lambda c: chiriya(c, q, 'senta', 1), 5 * math.sin(q * .4)); Q.pinta(lambda c: [(c.drawPath(el(float(x[0]), float(x[1]) + h.m.D * .05, h.m.D * .17, h.m.D * .11), pt)) for x in (e, d) for pt in (S(h.m.D * .05), F('#C8443A'))])
    bafo(Q, q, (.30, 6.1, 1.12), 1612, 1690, 30, .20); neva(Q, q, 60, (-6, 8, 4., 9.), z=(0., 5.), alfa=.8)
# ---------------------------------------------------------------- Q1: fire outside, bird inside
AQ = (-.12, 6.15, .12)
@uma
def _Q1():
    T = []
    for i, (n, x, y, U_, r) in enumerate((('seth', .78, 6.35, .66, -62), ('mu1', -.98, 6.35, .60, 62), ('gu1', -.62, 7.05, .61, 30), ('gu2', .42, 7.10, .61, -28), ('mino', -.70, 5.72, .48, 120))): T.append(Ator(n, [(1715, (x, y, 0))], {1715: dict(r=r, ag=.30 if i < 4 else .1, E=(.05, .60, -.12), D=(.25, .62, -.12)), 1740 + i * 5: dict(cab=6), 1762 + i * 4: dict(cab=-4)}, [(1715, 'feliz' if i % 2 else 'sorri')], 1715, 1875, U=U_, sem=i * 3 + 2, meio=coberto(n), olhar=[(1715, (AQ[0], AQ[1], .8))]))
    return T
def Q1(Q, q):
    amb((1.04, .94, .90)); T = _Q1(); D_ = [a for a in T if a.W[0][1] >= AQ[1]]; pinta2(Q, q, D_); halo(Q, q, (AQ[0], AQ[1], .9), .9, '#FF9A3A', .35)
    if q < 1812: chamas_v(Q, q)
    pinta2(Q, q, [a for a in T if a not in D_]); neva(Q, q, 220, (-6, 6, 4., 9.)); amb(FRIA); dormem(Q, q, [])
    if q > 1776:
        P = (-.56, YC + .02, HC + .07); sprite(Q, q, P, .50, lambda c: (c.save(), c.rotate(-20 + 1.5 * math.sin(q * .09)), chiriya(c, q, 'dorme', 1), gorrinho(c, q), c.restore()), (-1., 1., -1.7, .3), sombra=0)
        zzz(Q, q, (P[0] - .18, P[1] - .1, P[2] + .60), 1800, 1872, 18, tam=.17, dx=-.006)
def chamas_v(Q, q):
    p, z, f = proj(q, (AQ[0], AQ[1], AQ[2] + .75)); chamas(Q, q, AQ, 1.35, 1.2) if _vis(Q, p, z - .5) else None
from dx_khirki2d import _vis
def gorrinho(c, q):
    """tiny night cap for the bird"""
    b = .03 * math.sin(q * .09); g = cur([(-.12, -.90), (.06, -1.06), (.44, -.92), (.60, -1.10 + b), (.52, -1.28), (.10, -1.36), (-.16, -1.12)], True, .8); c.drawPath(g, F('#3E7AC8', 1, gl((-.1, -1.3), (.5, -.9), ['#7AB0F0', '#3E7AC8', '#22488A'], None))); c.drawPath(g, S(.062)); c.drawLine(-.10, -.93, .42, -.95, S(.15)); c.drawLine(-.10, -.93, .42, -.95, S(.09, '#FFF2D8')); o = el(.62, -1.08 + b, .09, .09); c.drawPath(o, F('#FFF2D8')); c.drawPath(o, S(.05))
# ---------------------------------------------------------------- R1: old habits
@uma
def _R1():
    return her(plano.her_R, {1857: dict(r=80, E=(-.30, .50, -.10), D=(.30, .50, -.10), ag=.16), 1912: dict(ag=.02), 1917: dict(r=30, ramp=7), 1930: dict(r=66, wE=1, wD=1, ramp=7)}, [(1857, 'esperto'), (1914, 'sorri'), (1934, 'calmo')], 1857, 1966, liE=lambda q: folha(XJ[2], -1, plano.abre_R2(q), .60, .55), liD=lambda q: folha(XJ[2], -1, plano.abre_R2(q), .85, .85), olhar=[(1857, (2.4, 2.4, 1.5)), (1892, (-.2, 1.6, 1.0)), (1914, (1.9, -2.4, 1.6)), (1932, (2.5, 3.0, 1.55))])
def R1(Q, q):
    amb(FRIA); neva(Q, q); _R1().desenha(Q, q); dormem(Q, q, [(1, 'seth', SONO if q < 1880 else dict(o=('anel', 'dorme'), b='linha', s=(-.04, -8, -.02, -4), pu=.030, g=(.8, -.2)), 0), (2, 'gu1', None, .5)]); rajada(Q, q, XJ[2], 1946, 2090, 100, 1., 1)
