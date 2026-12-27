# cena2d.py : the trucker with a birthday cake and no brakes, one function per scene
from rampa2d import *
NQ = plano.NQ; lisa = plano.lisa
r_ = plano.r_
def pinta2(Q, q, A):
    """far to near, counting the place that moves"""
    def d(a): i = int(np.clip(q - a.q0, 0, a.n - 1)); return proj(q, a.W[i] + (np.array(a.base(q), float) if getattr(a, 'base', None) else 0))[1]
    for a in sorted(A, key=lambda a: -d(a)): a.desenha(Q, q)
def rel(pos, p, de=MOT):
    """point of the truck seen from the driver's feet (world axes)"""
    def f(q): R = R3(pos(q)[1]); pt = p(q) if callable(p) else p; return R @ (np.array(pt, float) - np.array(de, float))
    return f
VDD = lambda a=0.: (VOL[0] - .10, VOL[1] + .24 * math.cos(a), VOL[2] + .06 + .20 * math.sin(a))
VE = lambda a=0.: (VOL[0] - .10, VOL[1] - .24 * math.cos(a), VOL[2] + .06 - .20 * math.sin(a))
def motorista(pos, K, caras, q0, q1, mE=None, mD=None, de=MOT, **k):
    """trucker behind the wheel; mE, mD (q) = place of each hand in truck coordinates (default: on the wheel)"""
    a0 = min(K); K[a0] = dict(dict(E=(-.4, .5), D=(.4, .5), wE=1, wD=1, r=180), **K[a0]); k.setdefault('U', .64); return Ator('cami', [(q0, (0, 0, 0))], K, caras, q0, q1, sem=2, sombra=0, anda=False, base=lambda q: no_carro(pos(q), de), liE=rel(pos, mE or VE(), de), liD=rel(pos, mD or VDD(), de), extra=k.pop('extra', dict(pernas=[])), **k)
FRENTE = (0, 3., .9)                        # look at the road ahead (relative to the feet)
def fumo(Q, q, pos, a, b, xs=((0., 1.25), (0., -1.25)), n=1, tam=.55, alfa=.55, seed=0, vida=26):
    """white smoke of the hot brakes, left behind by the truck"""
    for i, (x, y) in enumerate(xs): poeira(Q, q, lambda k, x=x, y=y: tuple(no_carro(pos(k), (x, y, .75))), tam, a, n, cont=(a, b), vida=vida, cor=('#CFC6D6', '#EEE8F0', '#FFFFFF'), vz=.9, seed=seed + i, alfa=alfa)
def suor2(quando): return lambda c, s, q: suor(c, s, q, quando[0], quando[1], -1)
# ---------------------------------------------------------------- A1, T1: down the mountain
@uma
def _A1():
    P = plano.pos_A; return [motorista(P, {-30: dict(inc=0, ag=.02), 40: dict(cab=4), 96: dict(cab=-5), 126: dict(ag=-.05, fr=-8, ramp=4), 137: dict(cab=0)}, [(-30, 'medo'), (60, 'susto'), (100, 'confuso'), (124, 'medo'), (137, 'grita')], -30, 181, treme=.5, frente=suor2((0, 181)), olhar=[(-30, FRENTE), (92, (1.25, .8, 1.2)), (118, FRENTE)], fala=None)]
def A1(Q, q): fumo(Q, q, plano.pos_A, -40, 181, tam=.8); pinta2(Q, q, _A1())
@uma
def _T1():
    P = plano.pos_T; return [motorista(P, {1850: dict(inc=0, cab=5), 1872: dict(cab=-6), 1886: dict(cab=6), 1900: dict(cab=0), 1912: dict(ag=.05, fr=6, ramp=5), 1926: dict(ag=0, fr=0)}, [(1850, 'feliz'), (1908, 'duvida'), (1922, 'susto'), (1934, 'medo')], 1850, NQ, treme=.3, frente=suor2((1924, NQ)), olhar=[(1850, None), (1880, None), (1906, (.55, .7, .95)), (1928, FRENTE)])]
def ondas_r(Q, q, pos, a, b):
    """the radio is talking"""
    P = no_carro(pos(q), (RAD[0] + .08, RAD[1], RAD[2] + .32)); p, z, f = proj(q, P); k = f / z
    for i in range(3):
        t = ((q - a) * .055 + i / 3.) % 1.
        if a <= q < b: Q.pinta(lambda c: [c.drawPath(cur([(float(p[0]) + math.cos(w) * k * (.08 + .30 * t), float(p[1]) - math.sin(w) * k * (.08 + .30 * t)) for w in np.linspace(.65, 2.5, 9)]), S(e, cr)) for e, cr in ((17, '#1A1420'), (8, '#FFD23E'))], alfa=min(1, (1 - t) * 2.2) * min(1, (b - q) / 6.))
def T1(Q, q): fumo(Q, q, plano.pos_T, 1900, NQ, tam=.8); pinta2(Q, q, _T1()); ondas_r(Q, q, plano.pos_T, 1876, 1936)
# ---------------------------------------------------------------- B1: the little girl who turns six
@uma
def _B1():
    p = Ator('lili', [(163, (.0, 3.55))], {163: dict(E=(-.40, .62), D=(.40, .62), r=0), 184: dict(E=(-.30, .34), D=(.30, .34), cab=5), 202: dict(cab=-5), 222: dict(E=(-.46, .62), D=(.66, -.62), ramp=6, pula=.0), 232: dict(pula=.10, ramp=3), 238: dict(pula=0, ramp=3), 256: dict(D=(.44, .5), E=(-.44, .5), cab=6)}, [(163, 'sorri'), (200, 'esperto'), (220, 'feliz'), (258, 'sorri')], 163, 290, U=.50, sem=3, tras=marias, olhar=[(163, (0, 2.6, .82)), (206, None), (258, (-3, -8, 4.2))])
    T = [p]
    for n, x, y, U_, e in (('viz4', -.98, 3.95, .46, 'sorri'), ('menina', .98, 3.9, .47, 'feliz'), ('viz7', 1.75, 4.5, .58, 'sorri'), ('viz5', -1.8, 4.7, .58, 'sorri')): T.append(Ator(n, [(163, (x, y))], {163: dict(E=(-.40, .7), D=(.40, .7), r=-12 * np.sign(x)), 228: dict(E=(-.60, -.55), D=(.60, -.55), ramp=6), 254: dict(E=(-.40, .6), D=(.40, .6))}, [(163, e), (226, 'feliz')], 163, 290, U=U_, sem=int(abs(x) * 9), olhar=[(163, (0, 3.4, 1.2)), (258, (-3, -8, 4.2))]))
    return T
def B1(Q, q): pinta2(Q, q, _B1()); confete(Q, q, 230, (0, 3.6, 1.7), 46)
# ---------------------------------------------------------------- C1: both feet on the pedal
PED = (.60, .60, 1.36)
@uma
def _C1():
    P = plano.pos_C; K = {272: dict(r=180, fr=-16, ag=.05)}; 
    for a in (290, 306, 322, 338): K[a] = dict(ag=.34, fr=-10, ramp=4); K[a + 6] = dict(ag=-.02, fr=-22, ramp=3)
    return [motorista(P, K, [(272, 'foco'), (290, 'furia'), (318, 'confuso'), (330, 'susto'), (348, 'medo')], 272, 379, de=PED, U=.60, extra={}, treme=.4, frente=suor2((272, 379)), olhar=[(272, FRENTE), (330, (-.6, .6, -1.2))])]
def C1(Q, q): fumo(Q, q, plano.pos_C, 250, 379, xs=((0., 1.35),), tam=.75, n=2, alfa=.6); pinta2(Q, q, _C1())
# ---------------------------------------------------------------- D1: past a cow, a camper and a policeman
def lugar_d(q0, frente=.0): return -20. + plano.VD * (q0 - 370) + frente
YVA, YCA = lugar_d(397, -1.2), lugar_d(420, -2.8)
def za(y): return float(alt(y)) + .03
@uma
def _D1():
    P = plano.pos_D; ge = (-1., 0., .9); m = motorista(P, {361: dict(inc=0), 400: dict(cab=-4), 470: dict(cab=5), 496: dict(D=(.70, .50, -.05), wD=0, inc=5, cab=4, ramp=5), 512: dict(D=(.86, .40, .10)), 528: dict(wD=1, inc=0)}, [(361, 'medo'), (400, 'susto'), (430, 'medo'), (462, 'confuso'), (497, dict(o='anel', b='falo', s=(-.05, -12), pu=.034)), (529, 'medo')], 361, 542, treme=.5, frente=suor2((361, 542)), fala=(497, 529), olhar=[(361, FRENTE), (458, (-3.4, 1.4, .3)), (530, FRENTE)])
    k = lambda q: no_carro(plano.pos_P(q), (.10, .36, -.06)); c = Ator('polic', [(361, (0, 0, 0))], {361: dict(E=(-.40, .5), D=(.40, .5), r=180), 432: dict(r=160), 446: dict(E=(.80, .34, .0), D=(.5, .5, -.4), r=150, ramp=6), 480: dict(inc=-4), 492: dict(E=(.78, .30, -.1))}, [(361, 'neutro'), (434, 'susto'), (450, 'ordem'), (500, 'bravo')], 361, 542, U=.55, sem=4, sombra=0, anda=False, base=k, extra=dict(pernas=[]), frente=megaf('E', lambda q: q >= 443, lambda q: 456 <= q < 490 and (q // 4) % 3 != 0), olhar=[(361, (0, 3, .8)), (432, (2.6, 1.2, 1.4))])
    t = Ator('turi' if 'turi' in EL else 'viz5', [(361, (-4.5, YCA - .5, za(YCA)))], {361: dict(E=(-.42, .6), D=(.50, .10), r=95), 424: dict(E=(-.7, -.4), D=(.7, -.4), ag=.2, ramp=3)}, [(361, 'sorri'), (422, 'susto')], 361, 542, U=.56, sem=7); return [m, c, t]
def D1(Q, q):
    fumo(Q, q, plano.pos_D, 340, 542, tam=.7); y = YVA; s = 1 if q > 399 else 0; u = max(0, q - 399); vira_ = 16 * math.exp(-u * .10) * math.sin(u * .9) * s
    sprite(Q, q, (-4.35, y, za(y)), 1.0, lambda c: (c.rotate(vira_ * .35), vaca(c, q / 30.)), (-1.6, 1.6, -2.0, .2)); T = _D1(); pinta2(Q, q, T)
    if 399 <= q < 424: grito_t(Q, q, (-4.35, y, za(y) + 2.0), 401, 424, 'MOO!', 92, '#FFFFFF')
# ---------------------------------------------------------------- F1: the first house is his
YCASA = 238.
@uma
def _F1():
    P = plano.pos_F; m = motorista(P, {524: dict(inc=0), 566: dict(cab=5), 596: dict(ag=-.08, cab=-5, ramp=4), 612: dict(ag=0, cab=4)}, [(524, 'medo'), (596, 'grita')], 524, 661, treme=.5, olhar=[(524, FRENTE)]); m.box = (-2.2, 2.2, -4.6, 1.7)
    g = Ator('lili', [(524, (-1.5, YCASA - 9.6, float(alt(YCASA)) + .05))], {524: dict(E=(-.6, -.6), D=(.6, -.6), r=0), 610: dict(pula=.2, ramp=4), 618: dict(pula=0, ramp=4), 630: dict(pula=.2, ramp=4), 638: dict(pula=0, ramp=4)}, [(524, 'feliz')], 524, 661, U=.95, sem=3, tras=marias); return [g, m]
def F1(Q, q): pinta2(Q, q, _F1())
# ---------------------------------------------------------------- G1: a road that goes nowhere
def nowhere(Q, q, rot=0., p=None, s=1.):
    y = plano.FIM - 1.4; x0, y0, z0 = p or (2.3, y, float(hr(y)) - .1); n = np.array([math.sin(rot), -math.cos(rot), 0]) * .045; e = np.array([x0, y0, z0]) + n; [parede(Q, q, tuple(e + [0, 0, h * s]), s, lambda c, t=t, k=k: (c.save(), c.scale(.001, .001), letra(c, t, 0, 0, k * 1000, '#FFFFFF', esp=0), c.restore()), (-1.3, 1.3, -.4, .4), dirx=(math.cos(rot), math.sin(rot), 0), vol=False, frente=.25) for h, t, k in ((2.27, 'NOWHERE', .43), (1.83, 'POP. 1', .29))]
def G1(Q, q):
    nowhere(Q, q, p=plano.PLG, s=1.35); [gaivota(Q, q, (x + (q - 643) * vx, y, z + .4 * math.sin(q * .05 + i)), .9, i * 2, 1 if vx > 0 else -1) for i, (x, y, z, vx) in enumerate(((-9, 86, 17, .06), (8, 95, 19.5, -.05), (-4, 110, 21, .05)))]
from navio2d import gaivota
# ---------------------------------------------------------------- H1: twenty years of laughing
PH = (-.75, 6.3)
IDADE = (799, 815)                          # frames in which he gets older
def rasto(q, a=0., v=1.): return .5 + .5 * math.sin((q - a) * .135 * v)
def velho_r(nome, q0, q1, P, caras, r=-60, frente_=(-1., 0.), alc=(.75, 1.45), K=None, U=.60, desl=.20, **k):
    """old man who pulls the rake: returns the actor; the stick is T(q), G(q)"""
    f = np.array(frente_, float); f /= np.hypot(*f); P = np.array(P, float); lado = np.array([-f[1], f[0]]) * desl
    def G(q): d = alc[0] + (alc[1] - alc[0]) * rasto(q); x = P[:2] + f * d + lado; return np.array([x[0], x[1], P[2] + .10 + float(hr(x[1]) - hr(P[1]))])
    def T(q): d = -.28 + .10 * rasto(q); x = P[:2] + f * d + lado; return np.array([x[0], x[1], P[2] + 1.55 - .10 * rasto(q)])
    a = Ator(nome, [(q0, tuple(P))], K or {q0: dict(E=(-.3, .3), D=(.3, .3), wE=1, wD=1, r=r, ag=.12, fr=8)}, caras, q0, q1, U=U, liE=lambda q: T(q) + (G(q) - T(q)) * .22, liD=lambda q: T(q) + (G(q) - T(q)) * .46, **k); a.T_, a.G_ = T, G; return a
@uma
def _H1():
    z = float(hr(PH[1])) + .06; V = [velho_r(n, 766, 891, (*PH, z), [(766, 'foco'), (836, 'duvida'), (862, 'calmo')], r=22, frente_=(-.12, -1.), sem=5, olhar=[(766, None), (828, (-7., 9., 1.8)), (864, None)] if i == 2 else None) for i, n in enumerate(('velho1_', 'velho2_', 'velho3'))]
    P = plano.pos_H; de = (.40, -1.02, 1.42); c = Ator('cami', [(766, (0, 0, 0))], {766: dict(E=(-.3, .5), D=(.80, .55, .25), r=90, inc=0), 818: dict(D=(.95, .50, .30), ramp=5), 832: dict(ag=.10, cab=-8), 840: dict(ag=0, cab=8), 848: dict(ag=.10, cab=-8), 856: dict(ag=0, cab=8)}, [(766, 'feliz')], 766, 891, U=.66, sem=2, sombra=0, anda=False, base=lambda q: no_carro(P(q), de), extra=dict(pernas=[])); return V, c
def H1(Q, q):
    V, c = _H1(); k = 0 if q < IDADE[0] else 1 if q < IDADE[1] else 2; pinta2(Q, q, [c]) if q >= 790 else None; v = V[k]; e = plano.dia_H(q); CTX['tons']['amb'] = tuple(np.array((1., 1., 1.)) * e + np.array((.42, .46, .80)) * (1 - e)); v.desenha(Q, q); ancinho(Q, q, v.T_(q), v.G_(q), .66, maos=(.22, .46)); CTX['tons'].pop('amb', None)
    [grito_t(Q, q, tuple(no_carro(plano.pos_H(836), (dx, -1.6, 4.1 + dz))), a, a + 15, 'HA!', 104, '#FFFFFF') for a, dx, dz in ((826, -1.3, .1), (842, .2, .5))]
# ---------------------------------------------------------------- I1: he grabs the cake and turns
@uma
def _I1():
    P = plano.pos_I; gira = lambda q: 3.4 * lisa((q - 921) / 22.) - 2.6 * lisa((q - 958) / 14.); mD = lambda q: VDD(gira(q)); mE = lambda q: np.array(VE(0)) * (1 - lisa((q - 886) / 9.)) + (np.array(plano.bolo_I(q)) + (.26, -.20, .14)) * lisa((q - 886) / 9.)
    return [motorista(P, {873: dict(inc=0), 888: dict(inc=16, ramp=6), 906: dict(inc=2), 922: dict(inc=-10, cab=-8, ramp=6), 950: dict(inc=6, cab=6)}, [(873, 'medo'), (888, 'foco'), (920, 'furia'), (948, dict(o='xis', b='grade', s=(.03, 10)))], 873, 978, mE=mE, mD=mD, treme=.6, frente=suor2((873, 978)), olhar=[(873, FRENTE), (886, (1.2, .8, 1.1)), (916, FRENTE)])]
def I1(Q, q): fumo(Q, q, plano.pos_I, 850, 978, tam=.8); pinta2(Q, q, _I1())
# ---------------------------------------------------------------- J1: the stones swallow the truck
PJ = (-1.38, 34.1)
@uma
def _J1():
    P = plano.pos_J; pa = plano.PARA; m = motorista(P, {960: dict(inc=4), 992: dict(fr=16, ag=.1, ramp=5), 1036: dict(fr=22), int(pa) + 2: dict(fr=-12, ag=-.05, ramp=4), int(pa) + 12: dict(fr=0, ag=0)}, [(960, dict(o='xis', b='grade', s=(.03, 10))), (1048, dict(o='xis', b='linha', s=(0, -6))), (1056, 'confuso')], 960, 1073, treme=.7, mE=lambda q: np.array(plano.bolo_I(q)) + (.26, -.20, .14))
    z = float(hr(PJ[1])) + .05; v = velho_r('velho3', 960, 1073, (*PJ, z), [(960, 'calmo'), (1000, 'duvida'), (1022, 'susto'), (1050, dict(o='anel', b='linha', s=(-.06, -8), pu=.018))], r=172, frente_=(.45, 1.), alc=(.25, .75), desl=.30, sem=5, U=.60); return [m], v
def J1(Q, q):
    m, v = _J1(); pinta2(Q, q, m); 
    for a, b, x in ((992, 1044, 1.15), (992, 1044, -1.15)): poeira(Q, q, lambda k, x=x: tuple(no_carro(plano.pos_J(k), (1.75, x * 1.25, .25))), 1.3, a, 2, cont=(a, b), vida=24, cor=('#C8B8A8', '#E4D8C8', '#FFF6EA'), vz=1.8, seed=int(x * 9), alfa=.6)
    pinta2(Q, q, [v]); ancinho(Q, q, v.T_(q if q < 1022 else 1022), v.G_(q if q < 1022 else 1022), .66, maos=(.22, .46))
# ---------------------------------------------------------------- K1, L1, N1: under the stones
@uma
def _K1(): return [motorista(plano.pos_K, {1055: dict(E=(-.4, .5), r=80)}, [(1055, 'confuso'), (1110, 'duvida')], 1055, 1176, de=(-.44, .50, 1.12), olhar=[(1055, (.6, -2., -.2))])]
def K1(Q, q): pinta2(Q, q, _K1()); medida(Q, q, (1.9, -1.15, -.92), (1.9, -1.15, 0.), 1128, 1167, '3 FT', t=120, lado=1)
def caras_s(Q, q, X, ids, tipo, r=plano.RS * 1.02):
    for j, i in enumerate(ids):
        x, z = X[i]; p, zz_, f = proj(q, (x, plano.YC - .10, z)); k = f / zz_ * r; t = tipo(j, i, x, z)
        if t: Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), cara_p(c, k, t[0], t[1], q, j), c.restore()))
def L1(Q, q):
    X = plano.pedras_L(q); c, _ = plano.roda_L(q)
    def tipo(j, i, x, z): d = np.array([c[0] - x, -(c[1] - z)]); L = np.hypot(*d) + 1e-6; return ('medo' if L < plano.RW + .28 else 'uau' if L < 1.05 else 'sorri'), tuple(d / L)
    poeira(Q, q, lambda k: (plano.roda_L(k)[0][0] - .55, plano.YC - .1, .05), .45, 1190, 1, cont=(1190, 1290), vida=18, cor=('#C8B8A8', '#E4D8C8', '#FFF6EA'), vz=1.2, seed=3, alfa=.5); caras_s(Q, q, X, plano.ROSTOS_L, tipo)
def N1(Q, q):
    X = plano.pedras_N(q); t = q - 1346; caras_s(Q, q, X, plano.ROSTOS_N, lambda j, i, x, z: (('sorri', (0, -.6)) if q < 1366 + j * 3 else ('dorme', (0, 0)) if q < 1424 + j else ('duro', (0, 0))))
# ---------------------------------------------------------------- M1: bike on the beach
def M1(Q, q):
    a = 1306; t = lisa((q - 1290) / 26.); at = .34 * t; tomb = 34 * lisa((q - 1312) / 26.) ** 1.5; P = (-.35 + .75 * (1 - math.exp(-(q - 1270) / 20.)), -3.6, plano.zM); U = .62; b = {}
    def fn(c):
        c.save(); c.translate(.90, 0); c.rotate(tomb); c.translate(-.90, 0); g = q * .32 if q < a else a * .32 + .05 * math.sin(q * .9); b.update(bici(c, g, atola=at)); s, h, e = b['sela'], b['guid'], b['eixo']; ph = g * 1.3; N_ = (s[0] + .40, s[1] - .82); 
        def perna_(ang, cr): f = (e[0] + .26 * math.cos(ang), e[1] + .26 * math.sin(ang)); k = ((s[0] + f[0]) / 2 + .40, (s[1] + f[1]) / 2 - .12); traco(c, [(s[0] + .05, s[1] - .04), k, f], [.215, .185, .16], TR); traco(c, [(s[0] + .05, s[1] - .04), k, f], [.155, .125, .10], cr); q_ = cur([(f[0] - .12, f[1] + .07), (f[0] - .10, f[1] - .06), (f[0] + .10, f[1] - .05), (f[0] + .24, f[1] + .04), (f[0] + .22, f[1] + .09)], True, .6); c.drawPath(q_, F('#E8503A')); c.drawPath(q_, S(.045))
        perna_(ph + math.pi, '#3E5A94'); perna_(ph, '#4E70B4'); q_ = cur([(s[0] - .24, s[1] - .02), (s[0] - .20, s[1] - .46), (N_[0] - .20, N_[1] - .02), (N_[0] + .16, N_[1] + .06), (s[0] + .32, s[1] - .30), (s[0] + .24, s[1] + .02)], True, .7); c.drawPath(q_, F('#FFF6EA')); c.save(); c.clipPath(q_, doAntiAlias=True); [c.drawLine(-2, y_, 2, y_ - .25, S(.075, '#E8503A')) for y_ in np.arange(s[1] - 1.0, s[1] + .2, .17)]; c.restore(); c.drawPath(q_, S(E)); O = [(N_[0] + .02, N_[1] + .12), (N_[0] + .28, N_[1] + .48), (h[0], h[1])]; traco(c, O, [.19, .16, .14], TR); traco(c, O, [.125, .10, .085], '#FFFFFF'); g_ = el(h[0], h[1], .095, .085); c.drawPath(g_, F('#FFFFFF')); c.drawPath(g_, S(.034))
        p = D(q=q); p.ang = 6 + 4 * math.sin(q * .3); p.vira = .12; p.sobe = 0; p.hp = 0; p.reb = (1, 1, 0, 1); p.cara = dict(o='anel', b='o' if q > 1310 else 'dentes', s=(-.05, -8), g=(.5, .4), pu=.03); p.bigo = True; c.translate(N_[0] + .10, N_[1] - .42); B.cabeca(c, EL['cami'], p); c.restore()
    sprite(Q, q, P, U, fn, (-2.6, 3.2, -4.6, .5)); 
    if q >= a: poeira(Q, q, (P[0] + .58, P[1] - .1, plano.zM + .05), .45, a, 6, vida=22, cor=('#E8CFA0', '#F6E6C4', '#FFF8E8'), vz=1.0, alfa=.7)
# ---------------------------------------------------------------- O1: the next truck
@uma
def _O1():
    P = plano.pos_O; de = (.30, -.62, 1.12); return [Ator('viz6', [(1446, (0, 0, 0))], {1446: dict(E=(.3, .6, -.4), D=(.3, .6, -.4), r=170), 1508: dict(r=95, ramp=6), 1516: dict(E=(-.62, -.4), D=(.62, -.4), ramp=4)}, [(1446, 'feliz'), (1506, 'confuso'), (1516, dict(o='anel', b='linha', s=(-.07, -10), pu=.016))], 1446, 1541, U=.66, sem=2, sombra=0, anda=False, base=lambda q: no_carro(P(q), de), extra=dict(pernas=[]))]
def O1(Q, q): nowhere(Q, q, math.pi / 2, plano.PLO, 1.5); pinta2(Q, q, _O1()); poeira(Q, q, lambda k: tuple(no_carro(plano.pos_O(k), (-12., -1.3, .3))), .8, 1446, 1, cont=(1446, 1512), vida=20, cor=('#D8CCC0', '#F0E8DC', '#FFFFFF'), vz=.8, seed=2, alfa=.4)
# ---------------------------------------------------------------- P1: he never stops
PP = (-.50, 54.0)
@uma
def _P1(): return velho_r('velho3', 1523, 1614, (*PP, float(hr(PP[1])) + .05), [(1523, 'calmo'), (1566, 'orgulho')], r=0, frente_=(-.30, -1.), alc=(.75, 1.55), sem=5, U=.60, olhar=[(1523, None)])
def P1(Q, q):
    nowhere(Q, q); v = _P1(); v.desenha(Q, q); ancinho(Q, q, v.T_(q), v.G_(q), .72, maos=(.22, .46)); G = v.G_(q); r = random.Random(4)
    for j in range(9):                       # little stones hop in front of the rake
        u = ((q * .9 + j * 7) % 26) / 26.; x = G[0] + r.uniform(-.4, .4); h_ = .34 * 4 * u * (1 - u) * r.uniform(.4, 1.); p, z, f = proj(q, (x, G[1] - .12 - .25 * u, G[2] + h_)); k = f / z * r.uniform(.022, .040); Q.pinta(lambda c: (c.drawPath(el(float(p[0]), float(p[1]), k, k * .9), F(r.choice(('#E2D4C0', '#B8A898', '#C88A6A')))), c.drawPath(el(float(p[0]), float(p[1]), k, k * .9), S(k * .35))))
# ---------------------------------------------------------------- Q1: he had just raked that
PQ = (-.62, 7.4)
@uma
def _Q1():
    z = float(hr(PQ[1])) + .06; v = Ator('velho3', [(1596, (*PQ, z))], {1596: dict(E=(-.44, .7), D=(.62, .20), wD=1, r=98), 1640: dict(r=60, ag=.02), 1652: dict(fr=14, cab=4), 1690: dict(r=24, fr=0), 1706: dict(E=(-.70, .16), r=16, inc=0, ramp=5), 1722: dict(E=(-.62, .30)), 1732: dict(E=(-.44, .9), cab=-6)}, [(1596, 'susto'), (1634, 'uau'), (1650, 'medo'), (1688, 'triste'), (1708, dict(o='meio', b='falo', s=(-.02, -18))), (1740, 'cansado')], 1596, 1755, U=.60, sem=5, fala=(1708, 1740), liD=lambda q: (PQ[0] - .46 if False else PQ[0] + .42, PQ[1] - .25, z + 1.05), olhar=[(1596, (0, 17., 4.)), (1644, (.6, 6., .2)), (1692, None)])
    c = Ator('cami', [(1596, (1.75, 8.7, float(hr(8.7)) + .32)), (1650, (1.55, 8.1, float(hr(8.1)) + .32)), (1682, (1.55, 8.1, float(hr(8.1)) + .32)), (1708, (2.65, 8.1, float(hr(8.1)) + .10))], {1596: dict(E=(.30, .55, -.42), D=(.30, .55, -.42), r=-20), 1660: dict(r=-46), 1712: dict(cab=7), 1734: dict(inc=-4)}, [(1596, 'feliz'), (1656, 'sorri'), (1700, 'confuso'), (1722, dict(o='anel', b='onda', s=(-.05, -14), pu=.022))], 1596, 1755, U=.62, sem=2, olhar=[(1596, None), (1664, (PQ[0], PQ[1], 3.2)), (1700, (-1.0, 6., 1.4)), (1716, (PQ[0], PQ[1], 3.2))]); return [v, c]
def Q1(Q, q): T = _Q1(); pinta2(Q, q, T); x, y = PQ[0] + .42, PQ[1] - .25; z = float(hr(y)); ancinho(Q, q, (x, y, z + 1.78), (x, y, z + .12), .62, dirb=(1, 0, 0), maos=(.40,))
# ---------------------------------------------------------------- S1: the party comes up the hill
YS, CORTA = 7.2, 1818
ZT = float(hr(YS)) + .82
@uma
def _S1():
    z = lambda y: float(hr(y)) + .05; T = []; ES = dict(E=(-.42, .5), D=(.42, .5))
    def rk(q): u = lisa((q - 1800) / 14.) - lisa((q - 1840) / 12.); d = 1 - lisa((q - (CORTA - 8)) / 8.) ** 2 if q < CORTA else 0. if q < 1838 else lisa((q - 1838) / 12.); return .62 * d
    v = Ator('velho3', [(1737, (.66, YS + .80, z(YS + .80)))], {1737: dict(E=(-.3, .2), D=(.3, .2), wE=1, wD=1, r=-20), 1796: dict(ag=-.08, r=-24), CORTA: dict(ag=.22, ramp=4), 1840: dict(ag=0)}, [(1737, 'feliz'), (1800, 'foco'), (CORTA + 2, 'orgulho'), (1846, 'feliz')], 1737, 1877, U=.60, sem=5, liE=lambda q: (-.02, YS + .22, ZT + .92 + rk(q)), liD=lambda q: (.0, YS + .22, ZT + .66 + rk(q)), olhar=[(1737, None), (1796, (0, YS, ZT + .3)), (1846, None)]); v.rk = rk; T.append(v)
    T.append(Ator('lili', [(1737, (-.62, YS + .62, z(YS + .62)))], {1737: dict(E=(-.42, .5), D=(.42, .5), r=20), CORTA + 3: dict(E=(-.62, -.62), D=(.62, -.62), ramp=5, pula=.10), CORTA + 12: dict(pula=0)}, [(1737, 'feliz'), (1800, 'uau'), (CORTA + 3, 'feliz')], 1737, 1877, U=.52, sem=3, tras=marias, olhar=[(1737, (0, YS, ZT + .3))])); T.append(Ator('cami', [(1737, (-1.24, YS + 1.25, z(YS + 1.25)))], {1737: dict(E=(-.42, .5), D=(.42, .5), r=26), CORTA + 6: dict(E=(-.62, -.55), D=(.62, -.55), ramp=5)}, [(1737, 'feliz'), (1800, 'susto'), (CORTA + 6, 'feliz')], 1737, 1877, U=.62, sem=2, olhar=[(1737, (0, YS, ZT + .3))])); T.append(Ator('polic_f', [(1737, (1.36, YS + 1.30, z(YS + 1.30)))], {1737: dict(E=(-.42, .5), D=(.42, .5), r=-30), CORTA + 8: dict(E=(-.62, -.55), D=(.62, -.55), ramp=5)}, [(1737, 'sorri'), (CORTA + 8, 'feliz')], 1737, 1877, U=.62, sem=4, olhar=[(1737, (0, YS, ZT + .3))])); return T
def S1(Q, q):
    T = _S1(); pinta2(Q, q, T); d = T[0].rk(q); ancinho(Q, q, (-.10, YS + .22, ZT + 1.50 + d), (.0, YS - .02, ZT + .34 + d), .64, dirb=(1, 0, 0), dentes=9, maos=(.36, .62)); confete(Q, q, CORTA + 2, (0, YS - .2, ZT + .9), 80)
    for a in (CORTA,): t = q - a; 0 <= t < 7 and Q.estrela(*map(float, proj(q, (0, YS - .3, ZT + .35))[0]), 260 * (1 - t / 7.), '#FFFFFF', 1., 20, 7, .05)
