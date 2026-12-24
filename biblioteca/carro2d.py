# carro2d.py : 2D pieces that go with carro3d: window glass, timer, phone face, big arrows, x-ray engine
from elenco2d import *
from carro2d_num import R3, no_carro
from carro_medidas import JAN
def _gravata(c, t, cor='#D8262F', y=.035, k=1.):
    x = t * .6
    for s in (-1, 1): q = pol([(x, y), (x + s * .105 * k, y - .058 * k), (x + s * .115 * k, y + .058 * k)]); c.drawPath(q, F(cor)); c.drawPath(q, S(.016))
    c.drawPath(el(x, y, .026 * k, .030 * k), F(cor)); c.drawPath(el(x, y, .026 * k, .030 * k), S(.014))
def fraque(cor, gravata='#D8262F', flor='#FFFFFF'):
    """dinner jacket: white shirt, bow tie, flower"""
    def f(c, w, h, t, k):
        terno(c, w, h, t, k, cor)
        if k: return
        x = t * .6; q = pol([(x - .085, -.04), (x + .085, -.04), (x, .40 * h)]); c.drawPath(q, F('#FFFFFF')); c.drawPath(q, S(.016)); [botao(c, x, y * h, .012, '#2E2630') for y in (.16, .25)]; _gravata(c, t, gravata)
        if flor: X, Y = x + .165, .20 * h; [c.drawPath(el(X + .028 * math.cos(a), Y + .028 * math.sin(a), .024, .024), F(flor)) for a in np.arange(5) * 1.257]; c.drawPath(el(X, Y, .018, .018), F('#FFD23E')); c.drawPath(el(X, Y, .054, .054), S(.008, '#8A7A8A', .6))
    return f
EL['noivo'] = D(EL['vinc'], roupa=fraque(('#4A4C6E', '#30324E', '#23243C', '#12121F')), bigode=None, cab='#3A2A24', cab2='#1E1412', topo=-.262, w=(.245, .315), h=.95, cabk=.45)
EL['padrinho'] = D(EL['vinc'], roupa=fraque(('#5CD0C4', '#22A094', '#178078', '#0C4C48'), '#FFB62E'), bigode=('#C8622A', 1.05, 'guidao'), cab='#E07A32', cab2='#A84C16', topo=-.262, w=(.275, .365), h=.92, cabk=.45)
EL['noiva'] = D(EL['moderna'], roupa=lambda *a: vestido(*a, cor=('#FFFFFF', '#FBF4F6', '#E4D8E4', '#B8A8BC')), cab='#6A3A20', cab2='#42200E', chapeu='coque', cabk=.4, h=1.40, w=(.22, .42))
B.HAT.update(cap_bo=capacete(('#E8322E', '#FF8A74', '#9A1A16'))); B.YH.update(cap_bo=-.265); EL['bombeiro'] = D(EL['sold2'], roupa=colete(AMA), chapeu='cap_bo', bigode=('#4E3A30', 1.05, 'morsa'))
def veu(c, s, q):
    """bridal veil behind the head"""
    b = .04 * math.sin(q * .09); g = cur([(-.30, -.52), (-.66 + b, .10), (-.74 + b, 1.0), (-.30, 1.18), (.30, 1.18), (.74 + b, 1.0), (.66 + b, .10), (.30, -.52)], True, .7); c.drawPath(g, F('#FFFFFF', .72)); c.drawPath(g, S(.022, '#B8A8BC', .8))
def noivinha(c, s, q): [(c.drawPath(el(-.24 + .12 * i, -.50 - .05 * math.sin(i * .8 + .4), .062, .062), F('#FFF3F6')), c.drawPath(el(-.24 + .12 * i, -.50 - .05 * math.sin(i * .8 + .4), .062, .062), S(.016))) for i in range(5)]
def buque(c, s, q):
    a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2 + [0, -.10]; r = random.Random(3); c.drawLine(float(m[0]), float(m[1]), float(m[0]), float(m[1]) + .30, S(.11, '#3E8A4A'))
    for i in range(12): x, y = float(m[0]) + r.uniform(-.20, .20), float(m[1]) + r.uniform(-.17, .08); c.drawPath(el(x, y, .075, .070), F(('#FF8AA8', '#FFFFFF', '#FFD0DC')[i % 3])); c.drawPath(el(x, y, .075, .070), S(.018)); c.drawPath(el(x, y, .024, .022), F('#FFD23E'))
def lugar(pose, x, y, z=.05, s=1.):
    """seat inside the car: use as base= of an actor"""
    return lru_cache(None)(lambda q: tuple(no_carro(pose(q), (x, y, z), s)))
def prende(pose, p, base): return lambda q: tuple(no_carro(pose(q), p(q) if callable(p) else p) - np.array(base(q)))
def quad(Q, q, P): R = [proj(q, p) for p in P]; return None if min(r[1] for r in R) < .15 else [tuple(map(float, r[0])) for r in R]
def camada_z(Q, q, fn, z, frente=.05, alfa=1.):
    """draw fn on the picture (inside the lens blur) hidden by whatever is nearer than z"""
    S_ = skia.Surface(Q.W, Q.H); c = S_.getCanvas(); c.clear(0); c.scale(Q.e, Q.e); fn(c); p = np.array(S_.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)).astype(np.float32) / 255 * alfa
    Z = ator_CTX().get('z')
    if Z is not None: p = p * np.clip((Z - (z - frente)) / .05, 0, 1)[..., None]
    Q.a = Q.a * (1 - p[..., 3:]) + p[..., :3]
def ator_CTX(): import ator; return ator.CTX
def vidro_c(Q, q, pose, desce=0., lado=1, s=1., cor='#D6F2F6', alfa=.09, qual='ab', risco=True, borda=True):
    """side window glass between the pillars; desce 0..1 = wound down"""
    J = {k: np.array(v) * [1, lado, 1] for k, v in JAN.items()}; a, b = qual; k = 1 - desce
    if k < .02: return
    L_ = [J[a + '0'], J[b + '0'], J[b + '0'] + (J[b + '1'] - J[b + '0']) * k, J[a + '0'] + (J[a + '1'] - J[a + '0']) * k]; W_ = [no_carro(pose, p, s) for p in L_]; P = quad(Q, q, W_)
    if P is None: return
    z = float(np.mean([proj(q, w)[1] for w in W_])); A, B_, C_, D_ = [np.array(p) for p in P]; m = lambda u, v: tuple(map(float, (A * (1 - u) + B_ * u) * (1 - v) + (D_ * (1 - u) + C_ * u) * v))
    def f(c):
        g = pol(P); c.drawPath(g, F(cor, alfa)); c.save(); c.clipPath(g, doAntiAlias=True)
        if risco: [c.drawPath(pol([m(u, 0), m(u + w, 0), m(u + w + .28, 1), m(u + .28, 1)]), F('#FFFFFF', .20)) for u, w in ((.12, .10), (.28, .04))]
        c.restore()
        if borda: c.drawPath(g, S(3.5, '#F4FFFF', .75)); c.drawLine(*map(float, D_), *map(float, C_), S(7, '#FFFFFF', .95))
    camada_z(Q, q, f, z, .16)
def crono(Q, q, q0, q1, a, b, xy=(540, 232), t=118):
    """countdown pill at the top: from a to b seconds"""
    if not q0 <= q < q1: return
    v = int(math.ceil(a + (b - a) * (q - q0) / max(1, q1 - q0))); k = salta(q - q0, .6, .4, .55); tx = f'{v // 60}:{v % 60:02d}'; w = 190; pul = 1 + .035 * math.exp(-(((q - q0) * (a - b) / max(1, q1 - q0)) % 1) * 4)
    Q.pinta(lambda c: (c.save(), c.translate(*xy), c.scale(k * pul, k * pul), c.drawPath(ret(-w, -82, w, 82, 40), F('#15121C', .92)), c.drawPath(ret(-w, -82, w, 82, 40), S(9, '#FF3B2E' if v <= 60 else '#FFFFFF')), letra(c, tx, 0, 0, t, '#FF5A46' if v < 30 else '#FFFFFF', esp=0), c.restore()), alfa=min(1, (q1 - q) / 4))
def agua2d(Q, q, yc, x0=-14., x1=14., z=0., fundo=-14., cor=('#7FE0E6', '#1E8CA4', '#0B4A62'), alfa=(.20, .30, .42), onda=.022, bolha_=True, seed=1):
    """tint for the cut face of the water (plane y = yc) with a bright rim at the surface"""
    X = np.linspace(x0, x1, 70); h = lambda x: z + onda * (math.sin(x * 2.3 + q * .16) + .6 * math.sin(x * 5.1 - q * .21)); L_ = [proj(q, (x, yc, h(x))) for x in X]; L_ = [tuple(map(float, p[0])) for p in L_ if p[1] > .2]
    if len(L_) < 2: return
    b0, b1 = proj(q, (x0, yc, fundo)), proj(q, (x1, yc, fundo)); ym = float(np.mean([p[1] for p in L_])); g = pol(L_ + [(L_[-1][0], 3200.), (L_[0][0], 3200.)])
    Q.pinta(lambda c: (c.drawPath(g, F(cor[0], 1, gl((0, ym), (0, ym + 1300), [(cor[0], alfa[0]), (cor[1], alfa[1]), (cor[2], alfa[2])], [0, .4, 1]))), c.drawPath(pol(L_, False), S(15, '#0E5870', .55)), c.drawPath(pol([(x, y - 5) for x, y in L_], False), S(8, '#F2FEFF', .95))))
    if bolha_:
        r = random.Random(seed); D_ = []
        for j in range(26):
            v = (r.random() + q * .006 * r.uniform(.6, 1.5)) % 1; x = r.uniform(max(x0 + .15, -3.2), min(x1, 3.2)); p, zz_, f = proj(q, (x + .05 * math.sin(q * .2 + j), yc + .1, z - 4.2 * (1 - v)))
            D_.append((float(p[0]), float(p[1]), f / zz_ * r.uniform(.008, .026)))
        Q.pinta(lambda c: [(c.drawPath(el(x, y, k, k), F('#EFFFFF', .30)), c.drawPath(el(x, y, k, k), S(max(2, k * .22), '#F4FEFF', .85))) for x, y, k in D_ if y > ym + 12])
def empurra(Q, q, A, B_, q0, q1, larg=.20, cor=('#E8FFFF', '#5AD0F0', '#1C7CB8'), fase=0., bate=.10, texto=None):
    """fat arrow that pushes from world point A to B again and again"""
    if not q0 <= q < q1: return
    A, B_ = np.array(A, float), np.array(B_, float); d = (B_ - A) / np.linalg.norm(B_ - A); o = d * bate * (math.sin(q * .42 + fase) - .3); k = min(1, salta(q - q0 - fase, .95, .35, .5)) if q - q0 - fase < 30 else 1.
    if q - q0 - fase < 0: return
    a, z0, f = proj(q, A + o); b, z1, _ = proj(q, A + (B_ - A) * k + o); v = b - a; L = float(np.hypot(*v)) + 1e-6; u = v / L; n = np.array([-u[1], u[0]]); w = f / z0 * larg * .5; h = min(L * .55, w * 2.2); m = b - u * h; pt = lambda p: tuple(map(float, p)); g = pol([pt(a + n * w * .7), pt(m + n * w * .8), pt(m + n * w * 1.9), pt(b), pt(m - n * w * 1.9), pt(m - n * w * .8), pt(a - n * w * .7)]); al = min(1, (q1 - q) / 5)
    Q.pinta(lambda c: (c.drawPath(g, S(max(10, w * .38), '#10384E')), c.drawPath(g, F(cor[1], 1, gl(pt(a), pt(b), list(cor[::-1]), None)))), alfa=al)
def tela_fone(c, q, fala=0., modo='mapa', w=.40, h=.80, molhado=False):
    """phone screen, origin at its centre, metres: a friendly face over a map, or the 'arrived' page"""
    R = ret(-w / 2, -h / 2, w / 2, h / 2, .035); c.save(); c.clipPath(R, doAntiAlias=True)
    c.drawPath(R, F('#DCEFD0' if modo == 'mapa' else '#2FB46A'))
    if modo == 'mapa':
        for x, y, a, b in ((-.2, -.02, -.07, .10), (.03, .22, .2, .40), (-.2, .24, -.08, .40)): c.drawPath(ret(x, y, a, b, .01), F('#B9DFA6'))
        c.drawPath(cur([(.06, -.04), (.20, -.02), (.24, .08), (.20, .17), (.09, .16), (.05, .06)], True), F('#7CC8EE')); [c.drawPath(pol(p, False), S(.060, '#FFFFFF')) for p in ([(-.03, .5), (-.03, -.2)], [(-.3, .19), (.3, .19)], [(-.03, .04), (.12, .06)])]; u = min(1, (q % 40) / 26.)
        c.drawPath(pol([(-.03, .5), (-.03, .04), (.12, .06)], False), S(.030, '#2F7BF0')); p = pol([(-.03, .27 - .17 * u), (-.065, .35 - .17 * u), (-.03, .33 - .17 * u), (.005, .35 - .17 * u)]); c.drawPath(p, F('#1F5AD0')); c.drawPath(p, S(.008, '#FFFFFF'))
        g = pol([(-.17, -.055), (.03, -.055), (.03, -.10), (.16, -.02), (.03, .06), (.03, .015), (-.17, .015)]); k = 1 + .09 * math.sin(q * .5); c.save(); c.translate(0, .30); c.scale(k * .95, k * .95); c.translate(0, .02); c.drawPath(g, S(.030, '#143A8A')); c.drawPath(g, F('#FFD23E')); c.restore()
    else:
        for i in range(10):
            for j in range(3): c.drawPath(ret(-.2 + i * .04, .28 + j * .04, -.16 + i * .04, .32 + j * .04), F('#FFFFFF' if (i + j) % 2 else '#1A1822'))
        g = cur([(0, .235), (-.075, .11), (-.062, .035), (0, .005), (.062, .035), (.075, .11)], True, .8); c.drawPath(g, F('#FF4A3A')); c.drawPath(g, S(.012, '#7A1A14')); c.drawPath(el(0, .085, .028, .028), F('#FFFFFF'))
    c.drawPath(ret(-w / 2, -h / 2, w / 2, -.115 if modo == 'mapa' else -.06, 0), F('#FFFFFF', 1, gl((0, -.4), (0, -.1), ['#FFF6D8', '#FFE08A'], None))); c.save(); c.translate(0, -.262 if modo == 'mapa' else -.235); c.scale(.52, .52); ol = 'feliz' if modo != 'mapa' and fala < .1 else 'ponto'
    [olho(c, ol, x, -.09, s, (.2, 0), 0, 1.25) for x, s in ((-.13, -1), (.13, 1))]; [c.drawPath(el(x, .03, .055, .035), F('#FF9A8A', .7)) for x in (-.24, .24)]; boca(c, 'falo' if fala > .04 else 'sorriso', 0, .06, 1.15, fala); c.restore()
    c.drawPath(pol([(-w / 2, -.12), (-w / 2, -.34), (-.02, -h / 2), (-.12, -h / 2)]), F('#FFFFFF', .10)); c.restore()
    if molhado: r = random.Random(5); [(lambda x, y, k: (c.drawPath(el(x, y, k, k * 1.25), F('#BFEFFA', .85)), c.drawPath(el(x, y, k, k * 1.25), S(.005, '#2E7C9C', .8)), c.drawPath(el(x - k * .3, y - k * .4, k * .25, k * .25), F('#FFFFFF'))))(r.uniform(-.18, .18), -.37 + (r.uniform(0, .74) + q * .0016) % .74, r.uniform(.010, .020)) for _ in range(11)]
def fone_mao(modo='mapa', k=1., lado='D', quando=lambda q: True, fala=lambda q: 0., molhado=False, ang=lambda q: 0.):
    """phone held up in one hand (2D prop), screen towards us"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); c.save(); c.translate(x, y - .30 * k); c.rotate(ang(q)); c.scale(k, k); R = ret(-.225, -.435, .225, .435, .05); c.drawPath(R, F('#1A1822')); c.drawPath(R, S(E * .8)); tela_fone(c, q, fala(q), modo, molhado=molhado); c.restore()
    return f
def motor_rx(c, q, k=0.):
    """engine drawing in an x-ray circle, unit = 1"""
    c.drawPath(el(0, 0, 1, 1), F('#0E2A4A', .93)); c.drawPath(el(0, 0, 1, 1), S(.075, '#FFD23E')); [c.drawLine(-.95, y, .95, y, S(.008, '#3E7AB0', .5)) for y in np.arange(-.8, .9, .2)]; b = .012 * math.sin(q * 1.9); c.save(); c.translate(0, b); W = .045
    q_ = ret(-.52, -.10, .46, .46, .06); c.drawPath(q_, F('#9AA6B8', 1, gl((0, -.1), (0, .46), ['#DDE4EE', '#8A96AA'], None))); c.drawPath(q_, S(W)); q_ = ret(-.58, -.30, .52, -.08, .05); c.drawPath(q_, F('#E8432E')); c.drawPath(q_, S(W))
    for i in range(4): x = -.42 + i * .27; c.drawPath(ret(x, -.52, x + .14, -.30, .03), F('#C8D0DC')); c.drawPath(ret(x, -.52, x + .14, -.30, .03), S(W * .9)); c.drawLine(x + .02, .08, x + .16, .08, S(W * .7, '#5A6678')); c.drawLine(x + .02, .22, x + .16, .22, S(W * .7, '#5A6678'))
    c.drawPath(el(.62, .20, .21, .21), F('#3A4254')); c.drawPath(el(.62, .20, .21, .21), S(W)); a = q * .5; [c.drawLine(.62, .20, .62 + .19 * math.cos(a + i * 2.09), .20 + .19 * math.sin(a + i * 2.09), S(W * .8, '#C8D0DC')) for i in range(3)]; c.drawPath(ret(-.36, .46, .28, .60, .04), F('#5A6678')); c.drawPath(ret(-.36, .46, .28, .60, .04), S(W)); c.restore()
def pinga(c, s, q, n=9, seed=1):
    """water dripping off a soaked character"""
    r = random.Random(seed)
    for i in range(n): u = ((q + r.uniform(0, 40)) / r.uniform(14, 24)) % 1; x = r.uniform(-.50, .50); y = r.uniform(.1, 1.1); gota(c, x, y + 1.1 * u * u, 1.1, min(1, (1 - u) * 3))
def poca(Q, q, P, r, cor='#8FC8DC', a=.55):
    p, z, f = proj(q, P); C, R_, _ = cam(q); k = f / z * r; h = k * max(.12, abs(R_[2, 2])); camada_z(Q, q, lambda c: (c.drawPath(el(float(p[0]), float(p[1]), k, h), F(cor, a)), c.drawPath(el(float(p[0]) - k * .3, float(p[1]) - h * .25, k * .35, h * .25), F('#FFFFFF', a * .8))), z, .3)
