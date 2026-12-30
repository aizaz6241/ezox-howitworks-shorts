# vaca2d.py : ginger shaggy COW (side, front, big head), compass whose needle points at anything, lost hiker with a bobble hat, backpack and sandwich, treasure hunter with a metal detector, nine scouts, farmer with a beard like his cows, cow magnet, round window into the belly, paper map that gets eaten
from cinzeiro2d import *
from caneta2d import ordena
from navio2d import fones
from aviao2d import _H
from bonecos import anel, solido, faixa_anel, forma, membro, perna, pano, simples
import bonecos as B, skia
lisa = plano.lisa
# ---------------------------------------------------------------- hair
GIN = ('#FFB866', '#EE7F2C', '#B8500F'); GIN2 = ('#E98C3E', '#CC6420', '#96400C'); CREM = ('#FFFDF2', '#F6E6C2', '#CDAF7E'); ROSA = ('#FFDCCB', '#F7BBA4', '#D8897A')
def _am(P, k=14, fecha=True):
    P = np.array(P, float); n = len(P); O = []
    for i in range(n if fecha else n - 1):
        a, b, c_, d = (P[(i + j) % n] if fecha else P[min(max(i + j, 0), n - 1)] for j in (-1, 0, 1, 2)); u = np.linspace(0, 1, k, endpoint=False)[:, None]; O.append(.5 * (2 * b + (c_ - a) * u + (2 * a - 5 * b + 4 * c_ - d) * u ** 2 + (3 * b - a - 3 * c_ + d) * u ** 3))
    return np.vstack(O)
def pelo(P, amp=.06, passo=.085, base=.25, incl=.35, fase=0.):
    """closed smooth outline with hanging tufts: long where the edge looks down, short on top"""
    Q = _am(P); D_ = np.roll(Q, -1, 0) - Q; L = np.r_[0, np.cumsum(np.hypot(*D_.T))]; tot = L[-1]; m = max(3, int(round(tot / passo))); s = np.linspace(0, tot, m * 6, endpoint=False); X = np.stack([np.interp(s, L, np.r_[Q[:, j], Q[0, j]]) for j in (0, 1)], 1); T_ = np.roll(X, -1, 0) - np.roll(X, 1, 0); T_ /= np.hypot(*T_.T)[:, None] + 1e-9
    ar = np.sum(X[:, 0] * np.roll(X[:, 1], -1) - np.roll(X[:, 0], -1) * X[:, 1]); N = np.c_[T_[:, 1], -T_[:, 0]] * np.sign(ar); w = base + (1 - base) * np.clip(N[:, 1], 0, 1); u = (s / tot * m) % 1.; k = np.floor(s / tot * m); r = .72 + .28 * np.sin(k * 2.7 + fase); h = (1 - np.abs(2 * u - 1)) ** 1.25 * r * w * amp
    return pol(X + N * h[:, None] + np.c_[h * incl * np.sign(N[:, 1] + 1e-6), h * .55])
def _p(c, g, cor, a=(-.5, -.5), b=(.5, .5), w=.046): c.drawPath(g, S(w)); c.drawPath(g, F(cor[1], 1, gl(a, b, list(cor), None)))
def _fios(c, L, cor, w=.016, a=.75): [c.drawPath(cur(P), S(w, cor, a)) for P in L]
# ---------------------------------------------------------------- the head
MECHAS = ((-.27, -.16, .20), (-.21, -.02, .22), (-.13, .02, .22), (-.05, .05, .22), (.04, .06, .22), (.12, .02, .22), (.20, -.01, .22), (.27, -.15, .20))
def cara_vaca(c, q, olho_='anel', g=(0, 0), pu=.036, boca_=0., mast=0., ling=0., s=None, nariz=0., item=None, vento=0., cor=GIN, chifre=True, sem=0, pisca=True, franja=1.):
    """cow face, unit = metres (0.62 high), origin between the eyes. mast = chewing (0..1), boca_ = open mouth, ling = tongue out, item(c) = thing in the mouth, s = eyebrows"""
    t = q / 30.; m = math.sin(q * .42) * mast; W = .046
    for sg in (-1, 1):
        if chifre: H_ = [(sg * .17, -.27), (sg * .44, -.33), (sg * .66, -.38), (sg * .75, -.64)]; traco(c, H_, [.155, .140, .105, .050], TR); traco(c, H_, [.105, .092, .060, .008], CREM[1]); traco(c, [(x, y - .018) for x, y in H_[:3]], [.030, .030, .008], '#FFFFFF', .9); traco(c, [(sg * .715, -.53), (sg * .735, -.59), (sg * .75, -.64)], [.040, .026, .006], '#5A4238')
        a = 5 * math.sin(q * .13 + sg) + 9 * (((q + sem * 13 + (20 if sg > 0 else 0)) % 74) < 5); c.save(); c.translate(sg * .23, -.13); c.rotate(sg * (a + 6)); g_ = pelo([(0, -.06), (sg * .20, -.10), (sg * .40, -.04), (sg * .42, .06), (sg * .22, .10), (0, .06)], .15, .075, .30, -.2 * sg); _p(c, g_, cor, (0, -.1), (0, .2)); q_ = el(sg * .20, .005, .13, .042); c.drawPath(q_, F(ROSA[2], .85)); _fios(c, [[(sg * x, -.02), (sg * (x + .03), .10)] for x in (.12, .22, .32)], cor[2]); c.restore()
    f = cur([(-.26, -.26), (0, -.36), (.26, -.26), (.265, .0), (.205, .26), (-.205, .26), (-.265, .0)], True, .8); _p(c, f, cor, (-.2, -.35), (.2, .3)); _fios(c, [[(sg * .22, .02), (sg * .20, .10), (sg * .165, .16)] for sg in (-1, 1)] + [[(sg * .185, .05), (sg * .165, .12)] for sg in (-1, 1)], cor[2])
    if boca_ > .03 or mast > 0:   # lower jaw
        d = .03 * mast + .02 * abs(m) + .20 * boca_; j = cur([(-.17 + m * .05, .30), (-.15 + m * .06, .42 + d), (m * .07, .47 + d), (.15 + m * .06, .42 + d), (.17 + m * .05, .30)], True, .8); _p(c, j, ROSA, (0, .3), (0, .5 + d))
        if boca_ > .03: o = cur([(-.135, .34), (-.10, .37 + .20 * boca_), (0, .39 + .22 * boca_), (.10, .37 + .20 * boca_), (.135, .34)], True, .8); c.drawPath(o, F('#5A1A2A')); c.save(); c.clipPath(o, doAntiAlias=True); c.drawPath(el(0, .42 + .22 * boca_, .09, .09), F('#F0788A')); c.drawPath(ret(-.09, .30, .09, .365, .01), F('#FFFFFF')); c.restore(); c.drawPath(o, S(.018))
    if item: item(c)
    if ling > .03: L_ = .26 * ling; w_ = .02 * math.sin(q * .3); g_ = cur([(-.055, .34), (-.062 + w_, .34 + L_ * .7), (w_ * 1.5, .36 + L_), (.062 + w_, .34 + L_ * .7), (.055, .34)], True, .8); _p(c, g_, ('#FFA2AE', '#F0788A', '#C84E64'), (0, .3), (0, .3 + L_), .034); c.drawLine(0, .37, w_ * 1.2, .33 + L_ * .8, S(.014, '#B03E54'))
    x = m * .022; z = cur([(-.225 + x, .20), (-.15 + x, .10), (.15 + x, .10), (.225 + x, .20), (.20 + x, .335), (.08 + x, .375), (-.08 + x, .375), (-.20 + x, .335)], True, .8); _p(c, z, ROSA, (0, .1), (0, .38)); [c.drawPath(el(sg * .098 + x, .205, .036 * (1 + .35 * nariz), .046 * (1 + .25 * nariz)), F('#6A2A34')) for sg in (-1, 1)]
    if mast <= 0 and boca_ <= .03: c.drawPath(cur([(-.10, .318), (0, .336), (.10, .318)]), S(.022, '#6A2A34'))
    else: c.drawPath(cur([(-.12 + x, .322), (x, .345), (.12 + x, .322)]), S(.022, '#6A2A34'))
    c.drawPath(cur([(-.16 + x, .145), (-.10 + x, .125), (-.03 + x, .13)]), S(.020, '#FFFFFF', .7)); o_ = olho_
    if pisca and o_ in ('anel', 'lido', 'meio', 'ponto') and (q + sem * 31) % 97 < 4: o_ = 'fecho'
    for sg in (-1, 1):
        c.save(); c.translate(sg * .128, -.015); c.scale(.98, .98); olho(c, o_, 0, 0, sg, g, 0, 1., pu); c.restore()
        if s is not None: sobr(c, sg * .13, -.13 + s[0], sg, s[1])
    T_ = []
    for i, (x, y, l) in enumerate(MECHAS):   # the fringe
        b = (.022 * math.sin(q * .11 + i * .8) + vento) * franja; y1 = y - .10 + .012 * math.sin(i * 2.3); T_.append([(x * .30, -.45), (x * .92 - .055, -.30), (x * 1.0 - .050 + b * .6, y1 - .10), (x * 1.06 + b, y1), (x * 1.0 + .050 + b * .6, y1 - .11), (x * .92 + .055, -.31)])
    G_ = [cur(P, True, .75) for P in T_]; [c.drawPath(g_, S(W)) for g_ in G_]
    for i, g_ in enumerate(G_): c.drawPath(g_, F(cor[1], 1, gl((0, -.46), (0, -.04), [cor[0], cor[1], cor[1 if i % 2 else 2]], [0, .5, 1]))); x, y, l = MECHAS[i]; b = .022 * math.sin(q * .11 + i * .8) + vento; c.drawPath(cur([(x * .55, -.40), (x * .95 + b * .3, -.26), (x * 1.03 + b * .8, y - .14)]), S(.014, cor[2], .8))
    c.drawPath(cur([(-.10, -.42), (-.17, -.35), (-.20, -.25)]), S(.022, '#FFE2B0', .8))
def sininho(c, q, y=.44, k=1.):
    """collar strap and brass bell"""
    a = 9 * math.sin(q * .3); c.save(); c.translate(0, y); c.rotate(a); c.scale(k, k); g = cur([(-.045, -.06), (.045, -.06), (.075, .06), (.105, .12), (-.105, .12), (-.075, .06)], True, .5); c.drawPath(el(0, .13, .032, .032), F(TR)); _p(c, g, ('#FFF0A8', '#F2BE3A', '#B47E14'), (-.08, 0), (.09, 0), .036); c.drawPath(cur([(-.03, -.02), (-.045, .06)]), S(.016, '#FFFFFF', .8)); c.restore()
# ---------------------------------------------------------------- whole cow
def _perna_v(c, x, y0, a, cor, u=0., w=.17, L=.56):
    c.save(); c.translate(x, y0); c.rotate(a); c.translate(0, -u); g = ret(-w / 2, -.10, w / 2, L - .02, .06); c.drawPath(g, S(.085)); c.drawPath(g, F(cor[1], 1, gl((-w / 2, 0), (w / 2, 0), list(cor), None))); h = ret(-w / 2 - .005, L - .13, w / 2 + .012, L, .035); c.drawPath(h, S(.046)); c.drawPath(h, F('#54404A')); g = pelo([(-w * .52, L - .24), (w * .52, L - .24), (w * .60, L - .13), (-w * .60, L - .13)], .06, .06, .1); c.drawPath(g, F(cor[1])); c.restore()
def vaca_lado(c, q, f=0., anda=1., gal=0., cab=(0., 0.), ang=0., rx=None, cor=GIN, sino_=True, inc=0., sem=0, virada=0., **k):
    """side view facing +x, origin on the ground. f = step phase, gal = gallop 0..1, cab = head moved by (dx, dy), rx(c) = drawn in the belly (origin at its middle)"""
    b = .02 * math.sin(f * 2) * anda + .09 * abs(math.sin(f)) * gal; an = lambda p: (17 * anda * (1 - gal) + 40 * gal) * math.sin(f + p); cor2 = GIN2 if cor is GIN else tuple(cor[1:]) + (cor[2],)
    c.save(); c.translate(0, -b); c.rotate(inc + 5 * gal * math.sin(f + .8)); r = math.sin(q * .16 + sem)
    [_perna_v(c, x, -.54, an(p), cor2) for x, p in ((-.40, 2.2 if gal < .5 else .5), (.46, 3.1))]
    tl = [(-.74, -1.16), (-.95, -1.06 - .25 * gal), (-.99 + .06 * r, -.80 - .5 * gal), (-.95 + .10 * r, -.56 - .62 * gal)]; traco(c, tl, [.115, .095, .080, .070], TR); traco(c, tl, [.070, .052, .040, .034], cor[1]); tx, ty = tl[-1]; g = pelo([(tx - .06, ty - .10), (tx + .06, ty - .10), (tx + .09, ty + .10), (tx, ty + .22), (tx - .09, ty + .10)], .08, .07, .3); _p(c, g, cor2, (0, ty), (0, ty + .2))
    u = el(-.26, -.46, .15, .12); c.drawPath(u, S(.045)); c.drawPath(u, F(ROSA[1])); [c.drawPath(el(-.26 + d, -.35, .025, .04), F(ROSA[2])) for d in (-.06, .06)]
    g = pelo([(-.78, -.92), (-.72, -1.20), (-.36, -1.29), (.10, -1.25), (.50, -1.30), (.74, -1.12), (.76, -.84), (.56, -.62), (.10, -.55), (-.38, -.56), (-.70, -.66)], .13, .10, .14, .3); _p(c, g, cor, (0, -1.3), (0, -.45)); c.save(); c.clipPath(g, doAntiAlias=True); R_ = random.Random(4 + sem)
    for i in range(34): x, y = R_.uniform(-.70, .68), R_.uniform(-1.18, -.58); L_ = R_.uniform(.07, .13); c.drawPath(cur([(x, y), (x + .012, y + L_ * .6), (x + .035, y + L_)]), S(.017, cor[2] if i % 3 else '#FFD79A', .62))
    c.restore()
    if rx: c.save(); c.translate(-.10, -.90); rx(c); c.restore()
    [_perna_v(c, x, -.54, an(p), cor) for x, p in ((-.54, 0.), (.34, 3.8 if gal < .5 else 3.6))]
    sh = gl((0, -1.3), (0, -.45), list(cor), None); [c.drawPath(pelo([(x0, -.78), (x0 + .25, -.78), (x0 + .24, -.52), (x0 + .02, -.52)], .06, .08, .0), F(cor[1], 1, sh)) for x0 in (-.66, .22)]
    hx, hy = .92 + cab[0], -1.18 + cab[1]; nx, ny = .52, -1.02; n = pelo([(nx - .05, ny - .24), (hx - .12, hy - .26), (hx + .10, hy + .10), (hx - .06, hy + .34), (nx + .12, ny + .34), (nx - .10, ny + .16)], .12, .10, .12, .2); _p(c, n, cor, (nx, ny - .2), (nx + .1, ny + .4)); _fios(c, [[(nx + .10 + d, ny - .02), (nx + .13 + d, ny + .12), (nx + .17 + d, ny + .26)] for d in (0, .10, .20)], cor[2])
    None
    c.save(); c.translate(hx, hy); c.rotate(ang + 2.5 * math.sin(q * .09 + sem)); None if not sino_ else (c.drawLine(-.17, .30, .17, .30, S(.10)), c.drawLine(-.17, .30, .17, .30, S(.055, '#C8322E')), sininho(c, q)); cara_vaca(c, q, sem=sem, cor=cor, **k); c.restore(); c.restore()
def vaca_frente(c, q, f=0., anda=1., cab=(0., 0.), ang=0., cor=GIN, sino_=True, sem=0, kc=1.12, **k):
    """front view, origin on the ground"""
    cor2 = GIN2 if cor is GIN else tuple(cor[1:]) + (cor[2],); b = .02 * abs(math.sin(f)) * anda; c.save(); c.translate(0, -b)
    [_perna_v(c, s * .30, -.54, 0, cor2, max(0, math.sin(f + (math.pi if s > 0 else 0) + 1.4)) * .08 * anda, .16) for s in (-1, 1)]
    g = pelo([(-.50, -.86), (-.42, -1.16), (0, -1.30), (.42, -1.16), (.50, -.86), (.36, -.58), (0, -.50), (-.36, -.58)], .13, .10, .18, 0); _p(c, g, cor, (0, -1.3), (0, -.45)); _fios(c, [[(x, y), (x * 1.03, y + .11)] for x, y in ((-.40, -.92), (-.36, -.74), (.40, -.92), (.36, -.74), (-.28, -.66), (.28, -.66), (0, -.62), (-.14, -.60), (.14, -.60))], cor[2], .018)
    [_perna_v(c, s * .20, -.54, 0, cor, max(0, math.sin(f + (0 if s > 0 else math.pi))) * .11 * anda) for s in (-1, 1)]; g = pelo([(-.34, -.84), (.34, -.84), (.30, -.54), (-.30, -.54)], .10, .09, .0); c.drawPath(g, F(cor[1], 1, gl((0, -1.3), (0, -.45), list(cor), None))); c.save(); c.translate(cab[0], -1.05 + cab[1]); c.rotate(ang + 2.2 * math.sin(q * .09 + sem)); c.scale(kc, kc); None if not sino_ else (c.drawLine(-.17, .33, .17, .33, S(.10)), c.drawLine(-.17, .33, .17, .33, S(.055, '#C8322E')), sininho(c, q, .47)); cara_vaca(c, q, sem=sem, cor=cor, **k); c.restore(); c.restore()
def cabecao(c, q, ang=0., k=1., sino_=False, cor=GIN, **a):
    """only the head with some neck behind it (for faces that come in from the side)"""
    c.save(); c.rotate(ang); c.scale(k, k); g = pelo([(-.30, -.10), (.30, -.10), (.44, .60), (.40, 1.5), (-.40, 1.5), (-.44, .60)], .13, .10, .4); _p(c, g, cor, (0, 0), (0, 1.4)); cara_vaca(c, q, cor=cor, **a); c.restore()
def vaca(Q, q, P, modo='lado', lado=1, U=1., sombra=.45, frente=0., alt=0., kx=1., **k):
    """the cow in the world. modo: lado, frente, cara (only the head, origin between the eyes)"""
    fn = dict(lado=vaca_lado, frente=vaca_frente, cara=cabecao)[modo]
    def f(c): c.save(); c.translate(0, -alt / U); c.scale(lado * kx, 1); fn(c, q, **k); c.restore()
    return sprite(Q, q, P, U, f, (-2.35, 2.35, -2.5 - alt / U, 1.7 if modo == 'cara' else .5), sombra=0 if modo == 'cara' else sombra, frente=frente)
def fase(P, passo=1.15):
    """step phase of a cow that walks along P(q)"""
    C = {}
    def f(q):
        if not C:
            s = 0.; a = np.array(P(-30), float)
            for i in range(-30, plano.NQ + 40): b = np.array(P(i), float); s += float(np.hypot(*(b - a)[:2])); C[i] = s / passo * 2 * math.pi; a = b
        return C[int(min(max(q, -30), plano.NQ + 39))]
    return f
# ---------------------------------------------------------------- the compass
def bussola(c, r, ang, q=0, tampa=True, chata=1.):
    """brass compass, r = radius; ang = where the red end points on the screen (0 = up, clockwise)"""
    c.save(); c.scale(r, r * chata); W = .13
    if tampa: c.drawPath(el(0, -1.18, .20, .20), S(.20)); c.drawPath(el(0, -1.18, .20, .20), S(.09, '#F2C23E'))
    e = el(0, 0, 1, 1); c.drawPath(e, S(W * 1.5)); c.drawPath(e, F('#F2B93A', 1, gl((-.8, -.8), (.8, .8), ['#FFF3B8', '#F2B93A', '#9A6410'], None))); e = el(0, 0, .80, .80); c.drawPath(e, F('#FFFDF2', 1, gr((-.2, -.25), 1.1, ['#FFFFFF', '#FFFAE8', '#E2D6BC'], None))); c.drawPath(e, S(.05, '#7A4E10'))
    for i in range(24): a = i * math.pi / 12; k = .62 if i % 6 == 0 else .70; c.drawLine(math.sin(a) * k, -math.cos(a) * k, math.sin(a) * .76, -math.cos(a) * .76, S(.035 if i % 6 else .06, '#5A4A50'))
    for tx, a in (('N', 0), ('E', 90), ('S', 180), ('W', 270)): letra_m(c, tx, .47 * math.sin(math.radians(a)), -.47 * math.cos(math.radians(a)), .27, '#D8302E' if tx == 'N' else '#5A4A50', esp=0)
    c.save(); c.rotate(ang); [(c.drawPath(g, S(.085)), c.drawPath(g, F(cr))) for g, cr in ((pol([(-.13, 0), (0, .64), (.13, 0)]), '#E8EEF6'), (pol([(-.14, 0), (0, -.72), (.14, 0)]), '#F0302C'))]; c.drawPath(pol([(-.14, 0), (0, -.72), (0, 0)]), F('#FF8A7C')); c.restore(); c.drawPath(el(0, 0, .095, .095), F('#F2B93A')); c.drawPath(el(0, 0, .095, .095), S(.045)); g = cur([(-.62, -.10), (-.50, -.42), (-.20, -.64)]); c.drawPath(g, S(.09, '#FFFFFF', .85)); c.restore()
def treme_ag(q, a=5.): return a * (math.sin(q * .53) + .5 * math.sin(q * 1.21 + 1))
def mao_bus(alvo, r=.30, lado='D', quando=lambda q: True, dy=-.16, extra=lambda q: 0., vira=lambda q: 0.):
    """compass in the hand; the red end points at the world point alvo(q). extra(q) = degrees added (swinging needle), vira(q) = the whole compass turned"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); y += dy; m = s.m; p = np.array(m.M) @ (np.array([x, y]) + s.Hc) + m.p0; a = proj(q, alvo(q) if callable(alvo) else alvo)[0] - p; an = math.degrees(math.atan2(a[0], -a[1])); g = vira(q); c.save(); c.translate(x, y); c.rotate(g); bussola(c, r, an + extra(q) + treme_ag(q, 2.5) - g, q); c.restore(); h = el(x + (.10 if lado == 'D' else -.10) * 0, y + r * .98, .085, .072); c.drawPath(h, F('#FFFFFF')); c.drawPath(h, S(.030))
    return f
def bus_tela(Q, q, x, y, r, alvo, extra=0., ang=0., mao=True):
    """huge compass held in front of the lens; (x, y) on the screen, alvo = world point"""
    a = proj(q, alvo)[0] - np.array([x, y]); an = math.degrees(math.atan2(a[0], -a[1])) if not np.isscalar(alvo) else alvo
    def f(c):
        c.save(); c.translate(x, y); c.rotate(ang)
        if mao:
            k = r / .30; c.save(); c.scale(k, k); pts = [(.02, .30), (.10, .62), (.16, 1.1), (.22, 1.9)]; traco(c, pts, [.34, .40, .42, .46], TR); traco(c, pts, [.29, .35, .37, .41], '#2E86DC'); traco(c, [(x_ - .10, y_) for x_, y_ in pts[1:]], [.05, .06, .06], '#7CC0FF', .8); g = cur([(-.20, .16), (.24, .16), (.30, .36), (.14, .52), (-.12, .50), (-.24, .34)], True, .8); c.drawPath(g, S(.050)); c.drawPath(g, F('#FFFFFF', 1, gl((0, .2), (0, .5), ['#FFFFFF', '#D8D2E0'], None))); c.restore()
        bussola(c, r, an + extra - ang, q)
        if mao: [(c.drawPath(g, S(.050 * r / .30)), c.drawPath(g, F('#FFFFFF'))) for sg in (-1, 1) for g in (el(sg * r * .97, r * .34, r * .20, r * .33),)]
        c.restore()
    Q.pinta(f)
# ---------------------------------------------------------------- cast
AZJ = ('#7CC4FF', '#2E86DC', '#1C5CA8', '#0E3466')
def gorro(c, p, cor=('#E8382E', '#FF8A72', '#A81E1E')):
    """knitted hat with a pompom"""
    tau = math.radians(12 + (p.hp or 0)); q = solido([(.475, .02), (.465, -.10), (.40, -.26), (.24, -.38), (.02, -.42)], tau); c.drawPath(q, F(cor[0], 1, gl((-.45, 0), (.45, 0), [cor[1], cor[0], cor[2]], [0, .4, 1]))); c.save(); c.clipPath(q, doAntiAlias=True); [c.drawPath(cur([(x, .05), (x * .9, -.18), (x * .3, -.42)]), S(.018, cor[2], .8)) for x in (-.36, -.24, -.12, 0, .12, .24, .36)]; c.restore(); c.drawPath(q, S(E)); q = pol(np.vstack([anel(.495, .06, tau, 40, -95, 95), anel(.490, -.075, tau, 40, -95, 95)[::-1]])); c.drawPath(q, F('#FFF6EA', 1, gl((-.45, 0), (.45, 0), ['#FFFFFF', '#FFF2DC', '#D4BEA8'], None))); c.drawPath(q, S(E * .9)); g = pelo([(-.13, -.50), (0, -.61), (.13, -.50), (.09, -.38), (-.09, -.38)], .04, .05, .9); c.drawPath(g, S(.045)); c.drawPath(g, F('#FFF6EA'))
B.HAT['gorro'] = gorro; B.YH['gorro'] = -.235
def _jaq(c, w, h, t, k):
    simples(c, w, h, t, k, AZJ, botoes=None, bolso=not k); a, b = w; x = t * .6
    if not k: c.drawLine(x, 0, x, h, S(.026, '#FFD24A')); c.drawPath(ret(-b * 1.2, -.12, b * 1.2, .06, .05), F('#FFD24A')); [(c.drawLine(sg * .19 + x * .7, -.05, sg * .205 + x * .5, h * .72, S(.085)), c.drawLine(sg * .19 + x * .7, -.05, sg * .205 + x * .5, h * .72, S(.055, '#C8743A'))) for sg in (-1, 1)]
EL['cami_h'] = D(EL['vinc'], roupa=_jaq, chapeu='gorro', cab='#4A2E20', cab2='#2E1A12', w=(.245, .33), h=.98, perna=.12, **_H)
def _cola(c, w, h, t, k):
    simples(c, w, h, t, k, ('#E8D29A', '#C6A868', '#9A7E44', '#5E4A22'), botoes='#FFF2C8', bolso=True, cinto='#5A3A24'); a, b = w; x = t * .6
    if not k: [(c.drawPath(g, F('#8E7A48')), c.drawPath(g, S(.018))) for sg in (-1, 1) for g in (ret(sg * b * .55 - .075 + x * .4, .50 * h, sg * b * .55 + .075 + x * .4, .68 * h, .02),)]
def selva(c, p): B.redondo(c, p, ('#B89A5A', '#E2CC90', '#7E6630'), ('#B89A5A', '#E2CC90', '#7E6630'), '#5A3A24', ab=.60, cp=.40, h=.26, curl=.05)
B.HAT['selva'] = selva; B.YH['selva'] = -.255
EL['caca'] = D(EL['vinc'], roupa=_cola, chapeu='selva', cab='#6A4A34', cab2='#46301F', w=(.27, .37), h=1.0, **dict(_H, bigode=('#6A4A34', 1.2, 'guidao')))
def _escot(cor):
    def f(c, w, h, t, k):
        simples(c, w, h, t, k, ('#D8E0A8', '#A8B46A', '#7E8A46', '#4A5426'), botoes='#FFF2C8', bolso=True, cinto='#5A3A24'); x = t * .6
        if k: g = pol([(-.24, -.10), (.24, -.10), (0, .30)]); c.drawPath(g, F(cor)); c.drawPath(g, S(.02)); return
        for sg in (-1, 1): g = pol([(x + sg * .02, .10), (x + sg * .22, -.10), (x + sg * .13, .06), (x + sg * .06, .42)]); c.drawPath(g, F(cor)); c.drawPath(g, S(.020))
        c.drawPath(el(x, .12, .045, .045), F('#FFD24A')); c.drawPath(el(x, .12, .045, .045), S(.016))
    return f
def escha(c, p): B.redondo(c, p, ('#C8A06A', '#EACC9A', '#8E6A3A'), ('#C8A06A', '#EACC9A', '#8E6A3A'), '#E8382E', ab=.62, cp=.33, h=.34, curl=.02, reto=True)
B.HAT['escha'] = escha; B.YH['escha'] = -.245
_CAB = (('#D8702E', '#A04A1A'), ('#3A2A24', '#1E1412'), ('#F2C860', '#C89A34'), ('#6A4630', '#46301F'), ('#2A2024', '#161014'))
for _i, _b in enumerate(('filho',) * 9): EL['esc%d' % _i] = D(EL[_b], roupa=_escot(('#E8382E', '#2E86DC', '#FFB02E')[_i % 3]), chapeu='escha', cab=_CAB[_i % 5][0], cab2=_CAB[_i % 5][1], topo=-.262, cabk=.6, w=((.22, .28), (.25, .33), (.20, .26))[_i % 3], h=(.80, .76, .86)[_i % 3])
EL['fazen'] = D(EL['barba'], roupa=elenco.macacao, chapeu='palheta', cab='#E07A2C', cab2='#A84C12', w=(.31, .43), h=.98, perna=.14, barba='#EE7F2C', barbat=['#FFB866', '#EE7F2C', '#B8500F'])
# ---------------------------------------------------------------- things
def sandu(c, L=1., mord=0.):
    """long cheese sandwich, 1 unit, along +x, middle at the origin"""
    c.save(); c.scale(L, L); c.clipRect(skia.Rect.MakeLTRB(-.7, -.4, .62 - 1.2 * mord, .4)); lo = ('#F8CE86', '#E09A48', '#A8622A'); g = ret(-.50, .02, .50, .15, .07); _p(c, g, lo, (0, 0), (0, .16), .05); g = cur([(-.50, .03), (-.38, .10), (-.25, .02), (-.12, .10), (0, .02), (.13, .10), (.26, .02), (.38, .10), (.51, .03), (.48, -.04), (-.48, -.04)], True, .8); _p(c, g, ('#B8F08A', '#6CC04A', '#3E8A2E'), (0, -.04), (0, .1), .03); g = pol([(-.47, -.05), (.47, -.05), (.40, .05), (.22, -.01), (.10, .09), (-.06, -.01), (-.22, .08), (-.36, -.01)]); _p(c, g, ('#FFF09A', '#FFD23E', '#F0A82A'), (0, -.05), (0, .08), .03); g = cur([(-.51, -.05), (-.44, -.17), (-.20, -.21), (.20, -.21), (.44, -.17), (.51, -.05)], True, .7); _p(c, g, lo, (0, -.2), (0, 0), .05); [c.drawLine(x, -.16, x + .07, -.10, S(.022, '#FFF0C8')) for x in (-.28, -.06, .16)]; c.restore()
def mochila(sand=lambda q: 0., balanca=1., costas=False, sx=1):
    """backpack behind the body with the sandwich sticking out of it; sand(q) = how much of it is eaten (1 = gone)"""
    def f(c, s, q):
        if bool(s.p.costasc) != costas: return
        N = s.N - s.Hc; g_ = (s.p.giro or 0); x = float(N[0]) - g_ * 2.3; y = float(N[1]); b = .02 * math.sin(q * .5) * balanca
        if sand(q) < .97: c.save(); c.translate(x + .20 * sx, y - .22 + b); c.rotate(-90 + 22 * sx + 4 * math.sin(q * .4)); sandu(c, .80, sand(q)); c.restore()
        g = ret(x - .36, y - .10 + b, x + .36, y + .86 + b, .12); _p(c, g, ('#7ADCA8', '#2EA876', '#1A7250'), (x - .3, y), (x + .3, y + .6), .055); g = ret(x - .38, y - .15 + b, x + .38, y + .14 + b, .10); _p(c, g, ('#9AEBC0', '#3EB886', '#1A7250'), (x - .3, y), (x + .3, y + .2), .05); r = ret(x - .42, y - .27 + b, x + .42, y - .10 + b, .08); _p(c, r, ('#FFE48A', '#F6B82E', '#C08010'), (0, y - .27), (0, y - .1), .05)
    return f
def detector(alvo, lado='D', quando=lambda q: True):
    """metal detector: from the hand to the world point alvo(q) (middle of the ring)"""
    def f(c, s, q):
        if not quando(q): return
        h = np.array(mao_de(s, lado)); a = np.array(s.m.loc(alvo(q) if callable(alvo) else alvo)) - s.Hc; v = a - h; u = v / (np.hypot(*v) + 1e-6); e = h - u * .42; p = lambda z: tuple(map(float, z)); c.drawLine(*p(e), *p(a), S(.105)); c.drawLine(*p(e), *p(a), S(.055, '#D8DEE8')); c.drawLine(*p(e), *p(h + u * .1), S(.075, '#3A3650')); c.save(); c.translate(*p(h - u * .20)); c.rotate(math.degrees(math.atan2(u[1], u[0]))); g = ret(-.15, -.20, .13, -.03, .03); c.drawPath(g, S(.05)); c.drawPath(g, F('#F6B82E')); c.drawPath(ret(-.10, -.165, .06, -.075, .015), F('#7CFF9A' if (q // 3) % 2 else '#1E5A3A')); c.restore()
        c.save(); c.translate(*p(a)); g = el(0, 0, .30, .13); c.drawPath(g, S(.15)); c.drawPath(g, S(.085, '#F6B82E')); c.drawLine(-.28, 0, .28, 0, S(.075)); c.drawLine(-.28, 0, .28, 0, S(.035, '#F6B82E')); c.restore(); g = el(float(h[0]), float(h[1]), .085, .075); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.030))
    return f
def ima(c, L=1., brilho=0.):
    """cow magnet: smooth rod, blue and red half with steel caps, 1 unit long along +x"""
    c.save(); c.scale(L, L)
    if brilho: c.drawPath(el(0, 0, .85, .55), F('#FFF6C0', 1, gr((0, 0), .85, [('#FFF6C0', .75 * brilho), ('#FFE27A', 0.)], None)))
    g = ret(-.50, -.145, .50, .145, .05); c.drawPath(g, S(.09)); c.drawPath(g, F('#C8D2E0', 1, gl((0, -.14), (0, .14), ['#FFFFFF', '#C8D2E0', '#7E8AA0'], None)))
    for x0, x1, cr in ((-.40, 0, ['#8AB4FF', '#2E6AE0', '#163C94']), (0, .40, ['#FF9A8C', '#E8302C', '#A01818'])): c.drawPath(ret(x0, -.145, x1, .145), F(cr[1], 1, gl((0, -.14), (0, .14), cr, None))); c.drawLine(x0 if x0 else x1, -.145, x0 if x0 else x1, .145, S(.030))
    c.drawLine(0, -.145, 0, .145, S(.045)); letra_m(c, 'S', -.20, 0, .21, '#FFFFFF', esp=0); letra_m(c, 'N', .20, 0, .21, '#FFFFFF', esp=0); c.drawLine(-.44, -.085, .44, -.085, S(.030, '#FFFFFF', .7)); c.restore()
def mao_ima(lado='D', L=.62, ang=-60., quando=lambda q: True, brilho=0.):
    def f(c, s, q):
        if quando(q): x, y = mao_de(s, lado); c.save(); c.translate(x, y - .20); c.rotate(ang(q) if callable(ang) else ang); ima(c, L, brilho); c.restore()
    return f
def janela_v(on=lambda q: 1., r=.40, pregos=0):
    """round window into the belly: stomach with the magnet in it. Use as rx=lambda c: janela_v(...)(c, q)"""
    def f(c, q):
        k = on(q)
        if k < .03: return
        c.save(); c.scale(r * k, r * k); e = el(0, 0, 1, 1); c.drawPath(e, S(.30)); c.drawPath(e, S(.17, '#FFFFFF')); c.drawPath(e, F('#7A1E4A', 1, gr((0, 0), 1.1, ['#C84A72', '#8A2452', '#5A1238'], None))); c.save(); c.clipPath(e, doAntiAlias=True); g = cur([(-.72, -.30), (-.20, -.66), (.48, -.52), (.78, .02), (.50, .56), (-.18, .66), (-.70, .30)], True, .9); c.drawPath(g, S(.13, '#FFC4CE')); c.drawPath(g, F('#F27E98', 1, gr((-.1, -.1), .9, ['#FFB0BE', '#F27E98', '#CC4E70'], None))); c.save(); c.rotate(-14 + 5 * math.sin(q * .1)); ima(c, .98, .7 + .3 * math.sin(q * .25)); c.restore(); c.drawPath(cur([(-.76, -.40), (-.56, -.66), (-.26, -.84)]), S(.09, '#FFFFFF', .6)); c.restore(); c.restore()
    return f
def mapa_p(mord=lambda q: 0.):
    """paper map held in both hands; mord(q) 0..1 = eaten from the right side"""
    def f(c, s, q):
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; w = max(.34, abs(b[0] - a[0]) / 2 + .06); h = .40; e = mord(q); c.save(); c.translate(float(m[0]), float(m[1]) - .22); c.rotate(math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))); X1 = w - 2.0 * w * e; X = [-w, -w * .5, 0, w * .5, w]; Y = [0, -.05, .01, -.05, 0]; top = [(x, y - h) for x, y in zip(X, Y)]; bot = [(x, y + h) for x, y in zip(X, Y)]; g = pol(top + bot[::-1]); clip = None
        if e > .01: J = [(X1 + .07 * (1 if i % 2 else -1) * (1 if i not in (0, 8) else 0), -h - .1 + (2 * h + .2) * i / 8) for i in range(9)]; clip = pol([(-w - .1, -h - .1)] + J + [(-w - .1, h + .1)]); c.save(); c.clipPath(clip, doAntiAlias=True)
        c.drawPath(g, S(.06)); c.drawPath(g, F('#FFF4D2')); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawRect(skia.Rect.MakeLTRB(X[i], -h - .1, X[i + 1], h + .1), F('#E8D6A6', .55)) for i in (0, 2)]; c.drawPath(cur([(-w, .18), (-w * .4, .05), (w * .2, .22), (w, .10), (w, .6), (-w, .6)], True, .6), F('#A8D88A')); c.drawPath(cur([(-w, -.16), (-w * .3, -.22), (w * .3, -.05), (w, -.16)]), S(.085, '#7CC4F0')); r = cur([(-w * .75, .24), (-w * .35, .02), (0, .10), (w * .32, -.12), (w * .70, -.22)]); P_ = S(.045, '#E8302C'); P_.setPathEffect(skia.DashPathEffect.Make([.09, .07], 0)); c.drawPath(r, P_); c.drawPath(el(w * .70, -.24, .07, .07), F('#E8302C')); c.drawPath(el(w * .70, -.24, .03, .03), F('#FFFFFF')); c.restore(); c.drawPath(g, S(.045))
        if clip: c.drawPath(pol(J, False), S(.05)); c.restore()
        c.restore(); [(c.drawPath(z, F('#FFFFFF')), c.drawPath(z, S(.030))) for z in ([el(float(a[0]), float(a[1]), .085, .075)] + ([el(float(b[0]), float(b[1]), .085, .075)] if e < .9 else []))]
    return f
def cheiro(Q, q, A, B_, q0, q1, cor='#FFE27A'):
    """wavy smell line that floats from A to B"""
    if not q0 <= q < q1: return
    a, b = (proj(q, np.array(X(q) if callable(X) else X, float))[0] for X in (A, B_)); k = lisa((q - q0) / 16.); al = min(1., (q1 - q) / 6.); v = b - a; L = np.hypot(*v) + 1e-6; n = np.array([-v[1], v[0]]) / L; P = [a + v * u + n * 20 * math.sin(u * 13 - q * .35) - np.array([0, 60 * math.sin(math.pi * u)]) for u in np.linspace(0, max(k, .05), 40)]; g = pol([tuple(map(float, p)) for p in P], False); Q.pinta(lambda c: (c.drawPath(g, S(24, '#1A1420')), c.drawPath(g, S(13, cor))), alfa=al * .95)
def bipe(Q, q, P, f, tam=.5, cor='#FF4A3A'):
    """red beep rings round a world point, f = force"""
    if f < .05: return
    p, z, fl = proj(q, P); k = fl / z * tam
    for i in range(3): u = (q * .10 + i / 3.) % 1.; r = k * (.35 + 1.1 * u); al = math.sin(math.pi * u) * min(1, f); Q.pinta(lambda c, r=r: (c.drawPath(el(float(p[0]), float(p[1]), r, r * .92), S(20, '#1A1420')), c.drawPath(el(float(p[0]), float(p[1]), r, r * .92), S(11, cor))), alfa=al)
PRETA = ('#6A6678', '#3A3648', '#1E1B28'); NATA = ('#FFF6DC', '#EAD6AC', '#B89A6A'); LOIRA = ('#FFE9A8', '#EFC45E', '#B8862A')
def prego2(c, L=1.):
    """nail along +x"""
    c.save(); c.scale(L, L); g = pol([(-.46, -.05), (.34, -.05), (.52, 0), (.34, .05), (-.46, .05)]); c.drawPath(g, S(.10)); c.drawPath(g, F('#C8D2E0', 1, gl((0, -.05), (0, .05), ['#FFFFFF', '#C8D2E0', '#7E8AA0'], None))); g = ret(-.54, -.15, -.45, .15, .03); c.drawPath(g, S(.08)); c.drawPath(g, F('#C8D2E0')); c.restore()
def arame2(c, L=1.):
    """bit of rusty wire"""
    P = [(-.5, .05), (-.32, -.16), (-.14, .14), (.06, -.12), (.24, .12), (.50, -.08)]; c.save(); c.scale(L, L); c.drawPath(cur(P), S(.15)); c.drawPath(cur(P), S(.075, '#D8803E')); c.restore()
def voa(Q, q, A, B_, q0, dur, fn, tam=.3, arco=.35, giro=300.):
    """thing that flies from world point A to world point B in an arc; fn(c, size)"""
    t = (q - q0) / float(dur)
    if not 0 <= t <= 1: return
    a, b = (np.array(X(q) if callable(X) else X, float) for X in (A, B_)); u = t * t * (1.6 - .6 * t); p, z, f = proj(q, a + (b - a) * u + [0, 0, arco * 4 * t * (1 - t)]); k = f / z * tam * (1 - .45 * max(0, t - .7) / .3); Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(giro * t), fn(c, k), c.restore()))
def mim(P, K, caras, q0, q1, alvo=None, r=.38, lado='D', sand=lambda q: 0., quando=lambda q: True, giro=lambda q: 0., vira=lambda q: 0., frente=None, dy=-.16, sx=1, **k):
    """the hiker with his backpack, and his compass when alvo is given"""
    k.setdefault('U', .60); return Ator('cami_h', P, K, caras, q0, q1, sem=2, tras=mochila(sand, sx=sx), frente=junta(mochila(sand, costas=True, sx=sx), alvo is not None and mao_bus(alvo, r, lado, quando, dy, giro, vira), frente), **k)
