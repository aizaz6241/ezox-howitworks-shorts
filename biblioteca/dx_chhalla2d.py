# dx_chhalla2d.py : cast of the wedding train (knitting driver, father of the groom, driver of the other train), iron ring with its pouch, knitting that grows, sweater as clothes, drum, golden ring, empty pockets
from dx_kheer2d import *
from dx_chhalla_medidas import *
from dx_chai2d import _c, _v
from coelho2d import proibido
MAO_ = '#FBF4F2'
TUR = ('#7ADCD0', '#26AFA4', '#1A8880', '#0E5450')
def _zig(c, x0, x1, y, a, w, cor, n=9): c.drawPath(pol([(x0 + (x1 - x0) * i / (2 * n), y + (a if i % 2 else -a)) for i in range(2 * n + 1)], False), S(w, cor))
def sueter_r(c, w, h, t, k):
    """the finished sweater as clothes: turquoise, cream zigzags, row of red hearts, ribbed edge"""
    a, b = w; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.3), F(TUR[1], 1, gl((-b, 0), (b, 0), list(TUR), [0, .28, .66, 1]))); [_zig(c, -b * 1.2, b * 1.2, y * h, .030, .034, '#FFF2D2', 10) for y in (.30, .74)]; [coracao(c, x, .52 * h, .050, '#F0405A') for x in np.arange(-b, b + .05, .17)]; c.drawPath(ret(-b * 1.2, .90 * h, b * 1.2, 1.2 * h), F(TUR[2])); [c.drawLine(x, .90 * h, x, 1.1 * h, S(.014, TUR[3])) for x in np.arange(-b, b, .05)]
    if not k: g = cur([(t * .6 - .19, -.10), (t * .6, .075), (t * .6 + .19, -.10)], False, .8); c.drawPath(g, S(.10, TUR[3])); c.drawPath(g, S(.070, TUR[1])); c.drawPath(g, S(.018, '#FFF2D2'))
B.HAT.update(pagri_m=pagri(('#C82E5A', '#F27A9A', '#8A1A3C'), '#FFE6A0'), cap_r=lambda c, p: plana(c, p, ('#D8383A', '#FF8A7A', '#8A1E26')), cap_v=lambda c, p: plana(c, p, ('#2E3E78', '#5A72B8', '#1A2450'))); B.YH.update(pagri_m=-.14, cap_r=-.385, cap_v=-.385)
EL['abba'] = D(EL['dulha2'], roupa=kurta(_c('#7A2E8A'), _c('#E0A93A')[:3]), chapeu='pagri_m', w=(.36, .53), h=1.02, perna=.15, bigode=(PT, 1.55, 'guidao'), manga='#7A2E8A', calca='#F2E6D0', cab=PT, cab2=PT2)
EL['abba_s'] = D(EL['abba'], roupa=sueter_r, manga=TUR[1])
EL['drv'] = D(EL['motor'], chapeu='cap_v', cab='#9A949E', cab2='#6A646E', bigode=('#9A949E', 1.42, 'morsa'), w=(.29, .39), h=.98)
EL['drv2'] = D(EL['motor'], chapeu='cap_r', roupa=lambda *a: simples(*a, ('#FFE08A', '#F2BE3A', '#CC921E', '#86590C'), botoes='#8A2E2E', bolso=True), manga='#F2BE3A', calca='#4A4E7E', bigode=(PT, 1.15, 'guidao'), w=(.28, .36))
def amb(t): CTX['tons']['amb'] = t
def pinta2(Q, q, A, **k):
    """far to near, counting the place that moves"""
    def d(a): i = int(np.clip(q - a.q0, 0, a.n - 1)); return proj(q, a.W[i] + (np.array(a.base(q), float) if getattr(a, 'base', None) else 0))[1]
    for a in sorted(A, key=lambda a: -d(a)): a.desenha(Q, q, **k)
class AtorW(Ator):
    """leans out of a moving window: nothing is drawn below the sill. peitoril(q) = two world points"""
    def __init__(s, *a, peitoril=None, fora=None, **k): s.peitoril = peitoril; s.fora = fora; super().__init__(*a, **k)
    def _pinta(s, c, p, Hc):
        A, B_ = [np.array(s.m.loc(np.array(w, float)), float) for w in s.peitoril(s.m.q)]; u = (B_ - A) / (np.hypot(*(B_ - A)) + 1e-6); u = u * np.sign(u[0] or 1); m = (A + B_) / 2; g = pol([tuple(map(float, x)) for x in (m - u * 4, m + u * 4, m + u * 4 - [0, 7], m - u * 4 - [0, 7])])
        c.save(); c.clipPath(g, doAntiAlias=True); super()._pinta(c, p, Hc); c.restore()
        if s.fora: c.save(); c.translate(float(Hc[0]), float(Hc[1])); s.fora(c, s, s.m.q); c.restore()
def punho(c, x, y, r=.088): h = el(x, y, r, r * .86); c.drawPath(h, F(MAO_)); c.drawPath(h, S(.026))
# ---------------------------------------------------------------- the iron ring
def anel_c(c, x, y, r, ang=0., ach=1., bolsa=True):
    """iron hoop with two red windings and a leather pouch; r = radius; ach = squeeze when it turns in the air"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(ach, 1.); w = r * .17; g = el(0, 0, r, r); c.drawPath(g, S(w + r * .16)); c.drawPath(g, S(w, '#8C9AB2')); c.drawPath(el(-r * .02, -r * .02, r * 1.0, r * 1.0), S(w * .34, '#E8F0FC'))
    for a in (-2.35, -.80, 3.6 - 1.2): c.save(); c.rotate(math.degrees(a) + 90); q_ = ret(-r * .15, -r - w * .62, r * .15, -r + w * .62, r * .03); c.drawPath(q_, F('#E8383A')); c.drawPath(q_, S(r * .055)); c.restore()
    if bolsa: q_ = cur([(-r * .22, r * .82), (r * .22, r * .82), (r * .27, r * 1.34), (0, r * 1.50), (-r * .27, r * 1.34)], True, .6); c.drawPath(q_, F('#B8703A', 1, gl((-r * .3, 0), (r * .3, 0), ['#E0A062', '#B8703A', '#7E4420'], None))); c.drawPath(q_, S(r * .085)); c.drawLine(-r * .24, r * 1.05, r * .24, r * 1.05, S(r * .06, '#6A3818')); c.drawPath(el(0, r * 1.14, r * .055, r * .055), F('#FFD35A'))
    c.restore()
def anel_tras(lado='D', r=.42, quando=lambda q: True, bal=5., gira=None):
    """tras=: the ring hangs on the forearm (draw anel_frente too)"""
    def f(c, s, q):
        if quando(q): a, b = np.array(s.J['c' + lado], float), np.array(s.J[lado], float); m = a * .55 + b * .45; anel_c(c, float(m[0]), float(m[1]) + r * .84, r, bal * math.sin(q * .23) if gira is None else gira(q))
    return f
def anel_frente(lado='D', r=.42, quando=lambda q: True):
    """frente=: the short piece of the ring that lies over the arm"""
    def f(c, s, q):
        if not quando(q): return
        a, b = np.array(s.J['c' + lado], float), np.array(s.J[lado], float); m = a * .55 + b * .45; o = skia.Rect.MakeLTRB(float(m[0]) - r, float(m[1]) + r * .84 - r, float(m[0]) + r, float(m[1]) + r * .84 + r); p = skia.Path(); p.addArc(o, -112, 26); c.drawPath(p, S(r * .33)); c.drawPath(p, S(r * .17, '#8C9AB2')); c.drawPath(p, S(r * .06, '#E8F0FC'))
    return f
def nuvem_anel(c): anel_c(c, 0, -.10, .40, 0)
# ---------------------------------------------------------------- knitting
def malha_t(c, x, y, k, u, cor=TUR, mangas=True):
    """knitting that hangs from the needles: u 0..1 (body first, then the sleeves), top middle at (x, y)"""
    L = (.16 + .62 * min(1, u / .6)) * k; w = .30 * k; m = max(0, (u - .6) / .4); c.save(); c.translate(x, y); sw = .02 * k
    if mangas and m > 0:
        for s in (-1, 1):
            e = min(1, m * 2 if s < 0 else m * 2 - 1)
            if e > 0: g = pol([(s * w * .8, .02 * k), (s * (w + .16 * k * e), .10 * k + .10 * k * e), (s * (w + .15 * k * e), (.16 + .36 * e) * k), (s * (w * 1.0 - .02 * k), (.16 + .30 * e) * k)]); c.drawPath(g, F(cor[1])); c.drawPath(g, S(.034)); c.drawLine(s * (w + .02 * k), (.15 + .24 * e) * k, s * (w + .15 * k * e), (.13 + .26 * e) * k, S(.026, '#FFF2D2'))
    g = pol([(-w, 0), (w, 0), (w + sw, L), (-w - sw, L)]); c.drawPath(g, F(cor[1], 1, gl((-w, 0), (w, 0), list(cor), [0, .3, .7, 1]))); c.save(); c.clipPath(g, doAntiAlias=True)
    for j in range(8):
        z = L - (.10 + .13 * j) * k
        if z > .02 * k: _zig(c, -w * 1.1, w * 1.1, z, .020 * k, .026, '#FFF2D2', 6) if j % 2 == 0 else [coracao(c, a, z, .034 * k, '#F0405A') for a in np.arange(-w * .8, w, .15 * k)]
    [c.drawLine(a, L - .06 * k, a, L, S(.012, cor[3])) for a in np.arange(-w, w, .045 * k)]; c.restore(); c.drawPath(g, S(.034)); c.restore()
def trico(u, k=1., bola=None, quando=lambda q: True, vel=.9, cor=TUR):
    """frente=: two needles in moving hands, the knitting under them, a thread down to the ball (bola = world point)"""
    def f(c, s, q):
        if not quando(q): return
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); l, r_ = (a, b) if a[0] < b[0] else (b, a); m = (a + b) / 2; t = math.sin(q * vel)
        if bola is not None: P = np.array(s.m.loc(np.array(bola, float)), float) - np.array(s.Hc, float); g = [tuple(r_ + [.02, .02]), tuple(r_ + [.18 + .02 * t, .22]), tuple((r_ + P) / 2 + [.10, .10 + .03 * t]), tuple(P)]; c.drawPath(cur([tuple(map(float, x)) for x in g]), S(.046)); c.drawPath(cur([tuple(map(float, x)) for x in g]), S(.024, cor[1]))
        malha_t(c, float(m[0]), float(m[1]) - .01, k, u(q) if callable(u) else u, cor)
        for h, sg, d in ((l, 1, t), (r_, -1, -t)): v = np.array([sg * .92, -.36 - .07 * d]); v = v / np.hypot(*v); p0, p1 = h - v * .17, h + v * (.50 + .03 * d); [c.drawLine(*map(float, p0), *map(float, p1), S(w_, cr)) for w_, cr in ((.070, TR), (.036, '#F6C24A'))]; c.drawPath(el(float(p0[0]), float(p0[1]), .045, .045), F('#E8383A')); c.drawPath(el(float(p0[0]), float(p0[1]), .045, .045), S(.022))
        punho(c, *map(float, l)); punho(c, *map(float, r_))
    return f
def maos_t(q0, q1, o=.20, f=.54, z=-.32, a=.035):
    """keys: both hands knit in front of the chest"""
    return {q: dict(E=(o + a * (i % 2), f, z + a * (i % 2)), D=(o + a * ((i + 1) % 2), f, z + a * ((i + 1) % 2)), ramp=4) for i, q in enumerate(range(q0, q1, 5))}
def novelo(Q, q, P, r=.13, cor=TUR, gira=0.):
    """ball of wool at a world point"""
    def fn(c): g = el(0, 0, 1, 1); c.drawPath(g, F(cor[1], 1, gr((-.3, -.35), 1.4, [cor[0], cor[1], cor[2]], None))); c.save(); c.clipPath(g, doAntiAlias=True); c.rotate(gira); [c.drawPath(cur([(-1.1, -.6 + i * .34), (0, -.95 + i * .36), (1.1, -.5 + i * .34)]), S(.07, cor[3], .75)) for i in range(6)]; [c.drawPath(cur([(-.5 + i * .34, -1.1), (-.1 + i * .30, 0), (-.6 + i * .36, 1.1)]), S(.07, cor[0], .8)) for i in range(4)]; c.restore(); c.drawPath(g, S(.17))
    no_mundo(Q, q, P, r, fn)
# ---------------------------------------------------------------- golden ring, pockets, drum
def anel_ouro(c, x, y, r, pedra=True):
    g = el(x, y, r, r); c.drawPath(g, S(r * .95)); c.drawPath(g, S(r * .52, '#FFC22E')); c.drawPath(g, S(r * .16, '#FFF0B0'))
    if pedra: d = pol([(x - r * .62, y - r * 1.25), (x - r * .32, y - r * 1.75), (x + r * .32, y - r * 1.75), (x + r * .62, y - r * 1.25), (x, y - r * .72)]); c.drawPath(d, F('#F4365E', 1, gl((x - r, y - 2 * r), (x + r, y), ['#FF9AB4', '#F4365E', '#A81438'], None))); c.drawPath(d, S(r * .28))
def tem_ouro(lado='D', r=.085, quando=lambda q: True, caixa_=False, dy=-.10):
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado)
        if caixa_: g = ret(x - .20, y - .12, x + .20, y + .10, .04); t = pol([(x - .20, y - .12), (x + .20, y - .12), (x + .23, y - .40), (x - .17, y - .40)]); [(c.drawPath(p, F(cr)), c.drawPath(p, S(.034))) for p, cr in ((t, '#8A1A3C'), (g, '#C82E5A'))]; anel_ouro(c, x, y - .16, r)
        else: anel_ouro(c, x, y + dy, r)
        punho(c, x, y + .03)
    return f
def bolsos(quando=lambda q: True):
    """frente=: he pulls both trouser pockets inside out"""
    def f(c, s, q):
        if not quando(q): return
        for l in 'ED':
            x, y = mao_de(s, l); g = cur([(x - .10, y - .06), (x + .10, y - .06), (x + .13, y + .20 + .02 * math.sin(q * .5)), (x, y + .30), (x - .13, y + .20)], True, .7); c.drawPath(g, F('#FFFFFF', 1, gl((x - .1, 0), (x + .1, 0), ['#FFFFFF', '#F2ECF4', '#CFC6D8'], None))); c.drawPath(g, S(.034)); c.drawLine(x, y + .02, x + .01, y + .22, S(.014, '#B8AEC4')); punho(c, x, y - .05)
    return f
def dhol(c, s, q):
    """meio=: big wedding drum on a strap, two sticks in the hands"""
    n = np.array(s.N, float) - np.array(s.Hc, float); x, y = float(n[0]), float(n[1]) + .66; v = (s.p.giro or 0) * 1.2; c.drawPath(cur([(x - .30, y - .14), (x - .16, y - .62), (x + .20, y - .60), (x + .34, y - .14)]), S(.10)); c.drawPath(cur([(x - .30, y - .14), (x - .16, y - .62), (x + .20, y - .60), (x + .34, y - .14)]), S(.058, '#FFC83E'))
    g = cur([(x - .46, y - .22), (x, y - .30), (x + .46, y - .22), (x + .46, y + .22), (x, y + .30), (x - .46, y + .22)], True, .5); c.drawPath(g, F('#E8427A', 1, gl((0, y - .3), (0, y + .3), ['#FF8AAE', '#E8427A', '#9A1E4A'], None))); c.save(); c.clipPath(g, doAntiAlias=True); _zig(c, x - .46, x + .46, y, .24, .030, '#FFF0D0', 5); c.restore(); c.drawPath(g, S(E))
    for sg in (-1, 1): h = el(x + sg * .46, y, .10, .235); c.drawPath(h, F('#FFF6E4')); c.drawPath(h, S(.052, '#8A4A2A')); c.drawPath(h, S(.018))
def baquetas(c, s, q):
    """frente=: the sticks"""
    n = np.array(s.N, float) - np.array(s.Hc, float); x, y = float(n[0]), float(n[1]) + .66
    for l in 'ED': h = np.array(mao_de(s, l)); sg = 1 if h[0] > x else -1; t = np.array([x + sg * .50, y - .05]); t = h + (t - h) / (np.hypot(*(t - h)) + 1e-6) * .34; [c.drawLine(*map(float, h), *map(float, t), S(w, cr)) for w, cr in ((.080, TR), (.042, '#E0A860'))]; punho(c, *map(float, h))
def bate(q0, q1, p=7, K=None):
    """keys of a drummer"""
    K = K or {}
    for i, q in enumerate(range(q0, q1, p)): K.setdefault(q, {}).update(E=(.72, .30, -.30 if i % 2 else -.62), D=(.72, .30, -.62 if i % 2 else -.30), ag=.05 * (i % 2), cab=(5 if i % 2 else -5), ramp=4)
    return K
def danca(i, q0, q1, r=0., K=None, p=14):
    """keys of a bhangra step: both arms up, hop, turn left and right"""
    K = K or {}; a = q0 + (i * 5) % p - p
    while a < q1: s = 1 if ((a - q0) // p + i) % 2 else -1; K[a] = dict(E=(.52, .10, .62 + .12 * s), D=(.52, .10, .62 - .12 * s), ag=.16, inc=5 * s, cab=-6 * s, r=r + 14 * s, ramp=5); K[a + 5] = dict(pula=.16, ag=-.06, ramp=4); K[a + 10] = dict(pula=0, ag=.14, E=(.60, .10, .46), D=(.60, .10, .46), ramp=4); a += p
    return K
def soco(i, a0, n, K, l='D', p=15):
    for k_ in range(n): a = a0 + i * 3 + k_ * p; K[a] = {l: (.62, -.55), 'ag': .08, 'ramp': 5}; K[a + 7] = {l: (.60, -.15), 'ag': -.02, 'ramp': 5}
    return K
def grito_l(c, s, q, a, b, lado=1, cor='#FFFFFF'):
    """shout lines out of the mouth"""
    if a <= q < b: k = .5 + .5 * abs(math.sin(q * .55)); [c.drawLine(lado * (.50 + .05 * k), .22 + v * .30, lado * (.74 + .16 * k), .22 + v * .62, S(w, cr)) for v in (-.55, 0, .55) for w, cr in ((.085, TR), (.045, cor))]
def braco_fora(lado='D', manga=('#F2BE3A', '#FFE08A'), r=.52, anel=lambda q: True, bal=6.):
    """fora=: arm that comes out over the window sill, with the iron ring on it"""
    def f(c, s, q):
        n = np.array(s.N, float) - np.array(s.Hc, float); e, m = np.array(s.J['c' + lado], float), np.array(s.J[lado], float); sg = 1 if m[0] > n[0] else -1; o = n + [sg * .20, .14]; tem = anel(q)
        k = e * .45 + m * .55
        if tem: anel_c(c, float(k[0]), float(k[1]) + r * .84, r, bal * math.sin(q * .23))
        P = [tuple(map(float, x)) for x in (o, (o + e) / 2 + [0, .02], e, (e + m) / 2, m)]; traco(c, P, [.25, .23, .21, .19, .17], TR, 1, 30); traco(c, P, [.185, .17, .15, .13, .11], manga[0], 1, 30); traco(c, [(x - .02, y - .035) for x, y in P], [.05, .05, .045, .04, .03], manga[1], .9, 30)
        if tem: R_ = skia.Rect.MakeLTRB(float(k[0]) - r, float(k[1]) + r * .84 - r, float(k[0]) + r, float(k[1]) + r * .84 + r); p = skia.Path(); p.addArc(R_, -112, 26); [c.drawPath(p, S(r * w, cr)) for w, cr in ((.33, TR), (.17, '#8C9AB2'), (.06, '#E8F0FC'))]
        punho(c, float(m[0]), float(m[1]), .115); [c.drawLine(float(m[0]) + sg * .05, float(m[1]) - .05 + .05 * i, float(m[0]) + sg * .11, float(m[1]) - .06 + .055 * i, S(.022)) for i in range(3)]
    return f
def linha_ouro(Q, q, A, B_, u, w=.42, cor='#FFD23E'):
    """golden line that grows between two world points"""
    if u <= 0: return
    a, z, f = proj(q, A); b, _, _ = proj(q, np.array(A, float) + (np.array(B_, float) - np.array(A, float)) * u); k = f / z * w; Q.brilho(float((a[0] + b[0]) / 2), float(a[1]), abs(float(b[0] - a[0])) * .6 + 1, cor, .25, k * 3); Q.pinta(lambda c: [c.drawLine(*map(float, a), *map(float, b), S(k * w_, cr)) for w_, cr in ((1.7, '#1A1420'), (1., cor), (.35, '#FFF6C8'))])
