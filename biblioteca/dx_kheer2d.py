# dx_kheer2d.py : the young driver, his future mother-in-law, bride and other groom, boy on a bicycle; the buffalo (front, side, back); kheer: drops, flying splash, pot as a hat; leg on a pedal, brake smoke
from dx_cylinder2d import *
from rampa2d import bici
from dx_chai2d import _c, _v, YLEN
from moeda2d import raios
from escada2d import nota_m
from dx_kheer_medidas import *
def camisa_l(c, w, h, t, k):
    """white shirt with a turquoise waistcoat and a small flower"""
    simples(c, w, h, t, k, ('#FFFFFF', '#FBF7F2', '#DCD6E2', '#A79CB4'), botoes='#D8C8B0', bolso=False); a, b = w; x = t * .6
    if k: c.drawPath(ret(-b * 1.3, -.3, b * 1.3, h * 1.2), F('#1FA39A', 1, gl((-b, 0), (b, 0), ['#5CD6CA', '#1FA39A', '#12716C'], None))); return
    for s in (-1, 1): q = pol([(s * b * 1.3, -.3), (x + s * .17, -.12), (x + s * .15, .18 * h), (x + s * .025, .46 * h), (x + s * .03, .92 * h), (s * b * .55, 1.02 * h), (s * b * 1.3, 1.0 * h)]); c.drawPath(q, F('#1FA39A', 1, gl((-b, 0), (b, 0), ['#5CD6CA', '#1FA39A', '#12716C'], None))); c.drawPath(q, S(.018))
    [botao(c, x + .055, y * h, .017, '#FFD86A') for y in (.56, .72)]; [c.drawPath(el(x - .20 + .035 * math.cos(u), .24 * h + .035 * math.sin(u), .028, .028), F('#FF6A8A')) for u in np.arange(0, 6.2, 1.256)]; c.drawPath(el(x - .20, .24 * h, .02, .02), F('#FFE27A'))
def sari(cor, ouro='#FFD35A', blusa='#7A1E5A'):
    """saree: blouse, pleats, wide cloth over one shoulder with a golden border"""
    def f(c, w, h, t, k):
        a, b = w; vestido(c, w, h, t, k, cor=tuple(cor)); x = t * .6
        if not k: q = pol([(x - .30, -.1), (x + .30, -.1), (b * 1.2, .34 * h), (-b * 1.2, .34 * h)]); c.drawPath(q, F(blusa)); c.drawPath(q, S(.014))
        q = pol([(-b * 1.3, -.2), (-a * .35 + x, -.12), (b * 1.0, .50 * h), (b * 1.3, .66 * h), (b * 1.3, .86 * h), (-b * 1.3, .34 * h)]) if not k else ret(-b * 1.3, -.3, b * 1.3, .8 * h); c.drawPath(q, F(cor[1], 1, gl((-b, 0), (b, 0), list(cor)[:3], None))); c.save(); c.clipPath(q, doAntiAlias=True); c.drawLine(-a * .35 + x, -.12, b * 1.05, .52 * h, S(.075, ouro)); c.drawLine(-b * 1.3, .32 * h, b * 1.3, .85 * h, S(.06, ouro)); [c.drawPath(el(u, .10 * h + (u + b) * .55 * h + v, .018, .018), F(ouro)) for u in np.arange(-b, b, .12) for v in (.05, .16)]; c.restore(); c.drawPath(q, S(.016))
        c.drawLine(-b * 1.3, 1.02 * h, b * 1.3, 1.02 * h, S(.08, ouro))
    return f
def coque_g(c, p):
    """grey hair with a middle parting, big bun with a white flower, golden earrings"""
    v = (p.vira or 0) * 1.5
    if p.nuca: g = cur([(-.495, .06), (-.485, -.22), (-.31, -.44), (0, -.515), (.31, -.44), (.485, -.22), (.495, .06), (.40, .30), (.16, .41), (-.16, .41), (-.40, .30)], True, .7); c.drawPath(g, F('#B9B2C0', 1, gl((-.4, -.4), (.4, .3), ['#ECE8F0', '#B9B2C0', '#867E92'], None))); c.drawPath(g, S(E)); [c.drawPath(cur([(u * .3, -.46), (u * .75, -.10), (u * .55, .34)]), S(.018, '#7E768A', .7)) for u in (-.55, -.2, .2, .55)]
    if not p.nuca: g = cur([(-.490, .10), (-.485, -.20), (-.31, -.43), (0, -.51), (.31, -.43), (.485, -.20), (.490, .10), (.41 + v * .3, .02), (.30 + v * .8, -.17), (.06 + v, -.31), (v, -.35), (-.06 + v, -.31), (-.30 + v * .8, -.17), (-.41 + v * .3, .02)], True, .6); c.drawPath(g, F('#B9B2C0', 1, gl((-.4, -.4), (.4, 0), ['#ECE8F0', '#B9B2C0', '#867E92'], None))); c.drawPath(g, S(E)); [c.drawPath(cur([(v * .9 + s * .04, -.36), (v * .6 + s * .22, -.32), (s * .40, -.14)]), S(.018, '#7E768A', .8)) for s in (-1, 1)]
    q = el(-.02, -.60, .22, .18); c.drawPath(q, F('#B9B2C0', 1, gl((-.2, -.75), (.2, -.45), ['#ECE8F0', '#B9B2C0', '#867E92'], None))); c.drawPath(q, S(E * .8)); c.drawPath(cur([(-.15, -.62), (0, -.54), (.13, -.63)]), S(.018, '#7E768A')); [c.drawPath(el(.17 + .06 * math.cos(a), -.50 + .06 * math.sin(a), .050, .050), F('#FFFDF4')) for a in np.arange(0, 6.2, 1.256)]; c.drawPath(el(.17, -.50, .035, .035), F('#FFC83E'))
    if not p.nuca: [(c.drawPath(el(s * .475 + v * .1, .18, .034, .034), F('#FFD35A')), c.drawPath(el(s * .475 + v * .1, .18, .034, .034), S(.016)), c.drawPath(el(s * .475 + v * .1, .27, .045, .058), F('#FFC22E')), c.drawPath(el(s * .475 + v * .1, .27, .045, .058), S(.018))) for s in (-1, 1)]
def pagri(cor=('#FF9A3E', '#FFC88A', '#C8621A'), pena='#FFF2D0'):
    """wedding turban with a jewel and a plume"""
    def f(c, p):
        v = (p.vira or 0) * 1.4; q = cur([(-.50, -.06), (-.60, -.30), (-.40, -.58), (0, -.66), (.42, -.58), (.60, -.30), (.50, -.06), (.24 + v, -.16), (v, -.20), (-.24 + v, -.16)], True, .8); c.drawPath(q, F(cor[0], 1, gl((-.5, -.5), (.5, 0), [cor[1], cor[0], cor[2]], None))); c.save(); c.clipPath(q, doAntiAlias=True); [c.drawPath(cur([(-.62, -.10 - i * .10), (v * .5, -.24 - i * .115), (.62, -.02 - i * .12)]), S(.022, cor[2])) for i in range(5)]; c.restore(); c.drawPath(q, S(E))
        if not p.nuca: L = [(v, -.34), (v + .05, -.70), (v + .18, -.92)]; traco(c, L, [.05, .13, .03], TR); traco(c, L, [.02, .09, .01], pena); c.drawPath(el(v, -.33, .07, .08), F('#FFD35A')); c.drawPath(el(v, -.33, .07, .08), S(.022)); c.drawPath(el(v, -.33, .032, .038), F('#E8325A'))
    return f
B.HAT.update(coque_g=coque_g, pagri=pagri(), dup_n=lenco_h(('#E8325A', '#FF7A96', '#A81E40'), '#FFD35A')); B.YH.update(coque_g=-.02, pagri=-.14, dup_n=YLEN)
EL['larka'] = D(EL['vinc'], roupa=camisa_l, chapeu='quiff', cab='#2A2433', cab2='#17131E', w=(.265, .32), h=.98, perna=.115, calca='#3E4A7E', manga='#FBF7F2', bigode=None, topo=-.262, cabk=.45)
EL['saas'] = D(EL['moderna'], roupa=sari(_c('#D8328A')), chapeu='coque_g', cab='#B9B2C0', cab2='#867E92', w=(.27, .42), h=1.14, manga='#7A1E5A')
EL['dulhan'] = D(EL['esposa'], roupa=sari(_c('#E8283E'), '#FFD35A', '#A81E40'), chapeu='dup_n', cab=PT, cab2=PT2, manga='#A81E40')
EL['dulha2'] = D(EL['vinc'], roupa=kurta(_c('#F6E6C0'), _c('#C89A3E')[:3]), chapeu='pagri', cab=PT, cab2=PT2, w=(.27, .37), h=1.12, manga='#F6E6C0', calca='#F0E0C0', bigode=(PT, 1.25, 'guidao'))
def oculos_e(c, s, q):
    """black sunglasses"""
    p = s.p
    if p.costas or p.nuca: return
    P = [(x, y + .01) for x, y in __import__('livro2d').olhos_px(s)]; c.save(); c.rotate(p.ang or 0); [c.drawLine(P[i][0] + g * .1, P[i][1] - .03, g * .47, P[i][1] - .05, S(.045)) for i, g in ((0, -1), (1, 1))]; c.drawLine(P[0][0], P[0][1] - .04, P[1][0], P[1][1] - .04, S(.045)); [(c.drawPath(ret(x - .125, y - .085, x + .125, y + .095, .06), F('#1E1A24')), c.drawLine(x - .06, y - .03, x + .01, y - .05, S(.03, '#FFFFFF', .8))) for x, y in P]; c.restore()
# ---------------------------------------------------------------- the buffalo (units = metres, origin on the ground)
BH = ('#8C7A7E', '#46383E', '#241C24'); LB = .040
def _bf(c, q, a=(0, -1.2), b=(0, 0), esp=1.):
    c.drawPath(q, F(BH[1], 1, gl(a, b, list(BH), [0, .45, 1]))); c.drawPath(q, S(LB * esp))
def _chifre(c, P, W=(.17, .15, .11, .035)):
    """curved horn with rings"""
    traco(c, P, [w + LB * 1.7 for w in W], TR, 1, 30); traco(c, P, W, '#B8AFA6', 1, 30); traco(c, [(x - .015, y - .03) for x, y in P], [w * .30 for w in W], '#EDE6DA', .9, 30)
def _pata(c, x, y, w=.34, s=1):
    q = cur([(x - w * .5, y - .02), (x - w * .55, y - .14), (x, y - .20), (x + w * .55, y - .14), (x + w * .5, y - .02)], True, .8); _bf(c, q, (0, y - .2), (0, y)); q = cur([(x - s * w * .55 - .07, y), (x - s * w * .6, y - .10), (x - s * w * .25, y - .10), (x - s * w * .2, y)], True, .6); c.drawPath(q, F('#1E1A26')); c.drawPath(q, S(LB * .7))
def _cara_b(c, q, olho_='meio', masca=1., g=(0, .3), lingua=0., sobr_=None):
    """head from the front, middle of the forehead at the origin"""
    m = masca * math.sin(q * .30); [(_chifre(c, [(s * .13, -.13), (s * .46, -.20), (s * .72, -.38), (s * .58, -.66)])) for s in (-1, 1)]
    for s in (-1, 1): e = .04 * math.sin(q * .13 + s); k = cur([(s * .22, -.02), (s * .40, -.10 + e), (s * .60, .04 + e), (s * .50, .16 + e), (s * .30, .12)], True, .8); _bf(c, k, (0, -.1), (0, .2)); c.drawPath(cur([(s * .33, .03), (s * .45, .02 + e), (s * .52, .07 + e)]), S(.05, '#C08A92', .8))
    k = cur([(-.25, -.16), (0, -.22), (.25, -.16), (.27, .10), (.21, .40), (.25, .60), (0, .70), (-.25, .60), (-.21, .40), (-.27, .10)], True, .8); _bf(c, k, (0, -.2), (0, .8)); k = cur([(-.09, -.20), (.09, -.20), (.07, -.04), (0, .05), (-.07, -.04)], True, .7); c.drawPath(k, F('#F2ECE6')); [c.drawLine(x, -.21, x * 1.5, -.08 + .02 * (i % 2), S(.030, '#2A2432')) for i, x in enumerate((-.12, -.05, .03, .10))]
    k = cur([(-.20 + m * .035, .56), (0, .52), (.20 + m * .035, .56), (.17 + m * .07, .76), (m * .07, .81), (-.17 + m * .07, .76)], True, .8); c.drawPath(k, F('#7A666C')); c.drawPath(k, S(LB)); c.drawPath(cur([(-.13 + m * .05, .665), (m * .04, .69 + .015 * m), (.13 + m * .05, .665)]), S(.026))
    if lingua > 0: L = [(m * .05, .68), (.05, .68 - .10 * lingua), (.16, .55 - .30 * lingua)]; traco(c, L, [.15, .15, .11], TR); traco(c, L, [.10, .10, .07], '#F27A92')
    k = cur([(-.23, .50), (0, .44), (.23, .50), (.21, .63), (0, .67), (-.21, .63)], True, .8); c.drawPath(k, F('#3A3444')); c.drawPath(k, S(LB * .9)); [(c.drawPath(el(s * .10, .55, .045, .032), F('#15121C'))) for s in (-1, 1)]; c.drawPath(cur([(-.15, .49), (-.06, .47), (.03, .47)]), S(.022, '#B8AFC4', .8))
    for s in (-1, 1): c.save(); c.translate(s * .155, .14); c.scale(1.05, 1.05); olho(c, olho_, 0, 0, s, g, 0, 1., .042); c.restore()
    if sobr_ is not None: [sobr(c, s * .155, -.02 + sobr_[0], s, sobr_[1]) for s in (-1, 1)]
def bhains_f(c, q, **k):
    """sits on the road and looks at you"""
    b = cur([(-1.05, 0), (-1.18, -.45), (-.92, -.92), (-.35, -1.12), (.35, -1.12), (.92, -.92), (1.18, -.45), (1.05, 0)], True, .7); _bf(c, b, (0, -1.1), (0, 0)); c.drawPath(cur([(-.80, -.25), (-.86, -.55), (-.66, -.84)]), S(.05, '#B8AFC4', .35)); [_pata(c, s * .42, 0, .52, s) for s in (-1, 1)]; c.save(); c.translate(.015 * math.sin(q * .07), -1.02 + .012 * math.sin(q * .11)); _cara_b(c, q, **k); c.restore()
def bhains_s(c, q, olho_='meio', cheira=0., g=(-.6, .2), masca=1., lingua=0.):
    """lies on the road, seen from the side, looks to -x. The tip of its nose is at (0, -.72)"""
    b = cur([(.62, -.02), (.56, -.40), (.72, -.86), (1.25, -1.08), (2.0, -1.10), (2.62, -.94), (2.90, -.55), (2.86, -.10), (2.60, 0), (1.0, 0)], True, .7); w = .10 * math.sin(q * .16); L = [(2.84, -.66), (3.02, -.42), (3.0 + w, -.10)]; c.drawPath(cur(L), S(.11)); c.drawPath(cur(L), S(.05, BH[1])); c.drawPath(el(*L[-1], .07, .11), F('#1E1A26')); _bf(c, b, (0, -1.1), (0, 0)); c.save(); c.clipPath(b, doAntiAlias=True); [c.drawPath(cur([(1.55 + i * .20, -.80), (1.62 + i * .20, -.55), (1.57 + i * .20, -.32)]), S(.022, '#1E161C', .45)) for i in range(4)]; c.drawPath(cur([(1.0, -.98), (1.7, -1.03), (2.4, -.93)]), S(.05, '#B8AFC4', .5)); c.restore(); _pata(c, 2.28, 0, .70, 1); k = cur([(2.05, -.06), (2.0, -.50), (2.40, -.66), (2.78, -.46), (2.74, -.05)], True, .8); _bf(c, k, (0, -.7), (0, 0)); _pata(c, .92, 0, .62, 1)
    c.save(); c.translate(.62, -.98); c.rotate(-4 * cheira + 1.2 * math.sin(q * .09)); c.translate(-.62, .98); m = masca * math.sin(q * .30)
    n = cur([(.46, -1.20), (.80, -1.12), (1.10, -.98), (1.02, -.52), (.74, -.40), (.52, -.66)], True, .7); _bf(c, n, (0, -1.2), (0, -.4)); j = cur([(.10 + m * .02, -.60), (.30, -.52 + m * .015), (.58, -.62), (.56, -.76), (.14, -.70)], True, .7); c.drawPath(j, F('#7A666C')); c.drawPath(j, S(LB))
    if lingua > 0: L = [(.12, -.62), (-.02, -.62 - .06 * lingua), (-.14 * lingua, -.70 - .22 * lingua)]; traco(c, L, [.13, .13, .09], TR); traco(c, L, [.085, .085, .05], '#F27A92')
    h = cur([(.0, -.74), (.05, -.86), (.26, -.95), (.42, -1.18), (.66, -1.22), (.74, -.98), (.62, -.72), (.36, -.64), (.10, -.62), (.01, -.66)], True, .8); _bf(c, h, (0, -1.2), (0, -.6)); k = cur([(.0, -.74), (.05, -.85), (.17, -.87), (.20, -.70), (.12, -.62), (.01, -.66)], True, .8); c.drawPath(k, F('#3A3444')); c.drawPath(k, S(LB * .7)); c.drawPath(el(.075, -.775, .030, .024), F('#15121C'))
    e = .05 * math.sin(q * .15); k = cur([(.70, -1.06), (.92, -1.16 + e), (1.08, -.98 + e), (.92, -.90 + e), (.74, -.94)], True, .8); _bf(c, k, (0, -1.1), (0, -.8)); _chifre(c, [(.60, -1.20), (.82, -1.34), (1.06, -1.52), (.90, -1.78)]); [c.drawLine(x, -1.22, x - .05, -1.08 + .03 * (i % 2), S(.030, '#2A2432')) for i, x in enumerate((.46, .53, .60))]; c.save(); c.translate(.44, -.98); c.scale(1.1, 1.1); olho(c, olho_, 0, 0, -1, g, 0, 1., .040); c.restore(); c.restore()
def bhains_t(c, q, orelha=1.):
    """seen from behind: back, ears and horns, it looks away from you"""
    [_chifre(c, [(s * .13, -1.30), (s * .46, -1.38), (s * .74, -1.56), (s * .60, -1.86)]) for s in (-1, 1)]; a = orelha * .06 * math.sin(q * .21)
    for s in (-1, 1): k = cur([(s * .22, -1.20), (s * .44, -1.28 + a * s), (s * .64, -1.10 + a * s), (s * .52, -1.02 + a * s), (s * .28, -1.06)], True, .8); _bf(c, k, (0, -1.3), (0, -1.))
    h = cur([(-.27, -1.02), (-.28, -1.26), (0, -1.40), (.28, -1.26), (.27, -1.02), (0, -.90)], True, .8); _bf(c, h, (0, -1.4), (0, -.9)); [c.drawLine(x, -1.38, x * 1.2, -1.24, S(.034, '#2A2432')) for x in (-.10, -.03, .04, .11)]
    b = cur([(-1.10, .05), (-1.22, -.40), (-.96, -.84), (-.40, -1.06), (0, -1.12), (.40, -1.06), (.96, -.84), (1.22, -.40), (1.10, .05)], True, .7); _bf(c, b, (0, -1.1), (0, 0)); c.save(); c.clipPath(b, doAntiAlias=True); c.drawPath(cur([(0, -1.10), (.02, -.7), (0, -.3)]), S(.05, '#1E161C', .5)); c.drawPath(cur([(-.88, -.50), (-.76, -.78), (-.42, -.96)]), S(.06, '#B8AFC4', .4)); c.restore(); w = .16 * math.sin(q * .17); L = [(.02, -.45), (.10 + w * .4, -.22), (.12 + w, .0)]; c.drawPath(cur(L), S(.11)); c.drawPath(cur(L), S(.05, BH[1])); c.drawPath(el(*L[-1], .08, .12), F('#1E1A26'))
# ---------------------------------------------------------------- kheer
KH = ('#FFFBF0', '#FFF0D2', '#E4C99A', '#A8875A')
def _noz(c, x, y, k, i): c.drawPath(el(x, y, k, k * .75), F(('#7EB83E', '#D8963E', '#5E9A2E', '#F0B060')[i % 4])); c.drawPath(el(x, y, k, k * .75), S(k * .35, '#6A4A2A', .6))
def gota_k(c, x, y, r, estica=1.):
    """one heavy drop of kheer, r = radius"""
    g = cur([(x, y - r * 1.5 * estica), (x + r * .75, y - r * .1), (x + r * .62, y + r * .70), (x, y + r), (x - r * .62, y + r * .70), (x - r * .75, y - r * .1)], True, .8); c.drawPath(g, F(KH[0], 1, gl((x - r, y - r), (x + r, y + r), ['#FFFFFF', '#FFF8E8', '#F0DDB8'], None))); c.drawPath(g, S(r * .16, '#8A6A40')); c.drawPath(el(x - r * .28, y + r * .1, r * .16, r * .30), F('#FFFFFF'))
def pingo_k(c, x, y, r, ang=0., k=1.25):
    """flying blob of kheer: soft, a little long"""
    c.save(); c.translate(x, y); c.rotate(ang); g = skia.Path(el(-r * .18, 0, r * .92 * k, r * .80)); g.addPath(el(r * .62 * k, r * .22, r * .50, r * .46)); g = skia.Simplify(g) or g; c.drawPath(g, F(KH[0])); c.drawPath(g, S(r * .16, '#A08458')); c.drawPath(el(-r * .25, -r * .28, r * .30, r * .18), F('#FFFFFF')); c.restore()
def splash_k(Q, q, P, q0, tam=1., n=26, seed=0, dur=34, v0=(0, 0, 0)):
    """kheer thrown into the air"""
    t = (q - q0) / 30.
    if not 0 <= t < dur / 30.: return
    r = random.Random(seed); L = []
    for j in range(n):
        a = r.uniform(0, 6.28); v = r.uniform(.3, 1.) * tam; w = np.array(P, float) + np.array(v0, float) * t + [math.cos(a) * v * t * 1.8, math.sin(a) * v * t * 1.8, r.uniform(.7, 1.7) * tam * t * 2.0 - 3.6 * t * t]; p, z, f = proj(q, w)
        if z > .4 and w[2] > P[2] - 1.6: L.append((z, float(p[0]), float(p[1]), f / z * r.uniform(.020, .070) * tam, j))
    al = min(1, (dur / 30. - t) * 5); Q.pinta(lambda c: [(pingo_k(c, x, y, k, j * 47, 1.1 + .1 * (j % 4)) if j % 5 else _noz(c, x, y, k * .5, j)) for z, x, y, k, j in sorted(L, reverse=True)], alfa=al)
def pote_chapeu(quando, escorre=lambda q: 1.):
    """frente=: the steel pot sits upside down on the head, kheer runs over hair, face and shoulders. escorre(q) 0..1"""
    def f(c, s, q):
        if not quando(q): return
        p = s.p; e = escorre(q); c.save(); c.rotate(p.ang or 0); F_ = [(-.50, .52), (-.36, .30), (-.20, .13), (-.02, .20), (.15, .10), (.33, .34), (.49, .60)]; F_ = [(x, -.12 + k * e) for x, k in F_]
        g = [(-.575, -.26), (-.585, -.10)]
        for i, (x, y) in enumerate(F_): g += [(x - .060, y - .06), (x, y + .035), (x + .060, y - .06)] + ([((x + F_[i + 1][0]) / 2, min(-.10, (y + F_[i + 1][1]) / 2 - .12))] if i < 6 else [])
        g += [(.585, -.10), (.575, -.26)]; k_ = cur(g, True, .85); c.drawPath(k_, F(KH[0], 1, gl((-.55, 0), (.55, 0), ['#FFFFFF', '#FFF6E2', '#EED9B0'], None))); c.drawPath(k_, S(.022, '#8A6A40')); [_noz(c, x, y - .07, .028, i) for i, (x, y) in enumerate(F_) if i % 2 == 0]
        u = 1.02; b = pol([(-.52 * u, -.20), (.52 * u, -.20), (.47 * u, -.78), (.40 * u, -.86), (-.40 * u, -.86), (-.47 * u, -.78)]); [(c.drawPath(cur([(s_ * .50, -.62), (s_ * .68, -.62), (s_ * .68, -.42), (s_ * .51, -.40)]), S(.085)), c.drawPath(cur([(s_ * .50, -.62), (s_ * .68, -.62), (s_ * .68, -.42), (s_ * .51, -.40)]), S(.045, '#C8D2E0'))) for s_ in (-1, 1)]; c.drawPath(b, F('#C8D2E0', 1, gl((-.5, 0), (.5, 0), ['#F8FCFF', '#C0CCDA', '#76849A'], None))); c.drawPath(b, S(E)); [c.drawLine(-.50, y, .50, y, S(.016, '#76849A', .8)) for y in (-.60, -.42)]; g2 = ret(-.585, -.25, .585, -.155, .045); c.drawPath(g2, F('#DCE4EE', 1, gl((-.5, 0), (.5, 0), ['#FFFFFF', '#C8D2E0', '#8A96AA'], None))); c.drawPath(g2, S(E * .9)); c.drawPath(cur([(-.36, -.32), (-.35, -.55), (-.31, -.74)]), S(.05, '#FFFFFF', .85)); c.restore()
    return f
def ombro_k(quando):
    """meio=: kheer on both shoulders and down the chest"""
    def f(c, s, q):
        if not quando(q): return
        n = np.array(s.N, float) - np.array(s.Hc, float); x, y = map(float, n); g = cur([(x - .36, y + .02), (x - .20, y - .08), (x + .20, y - .08), (x + .36, y + .02), (x + .34, y + .24), (x + .22, y + .14), (x + .12, y + .34), (x, y + .18), (x - .10, y + .42), (x - .20, y + .16), (x - .33, y + .28)], True, .7); c.drawPath(g, F(KH[0], 1, gl((x - .3, 0), (x + .3, 0), ['#FFFFFF', '#FFF6E2', '#EED9B0'], None))); c.drawPath(g, S(.022, '#8A6A40')); [_noz(c, x + a, y + b, .026, i) for i, (a, b) in enumerate(((-.2, .06), (.05, .08), (.22, .05), (-.08, .22)))]
    return f
# ---------------------------------------------------------------- things in the car
def perna_p(Q, q, A, J, B_, larg=.15, cor=('#5A6AA8', '#3E4A7E', '#28315A'), sapato='#8A4A2E'):
    """leg of the driver seen from the side: hip A, knee J, sole B_ (world points); the shoe points along the foot"""
    a, za, f = proj(q, A); j, zj, _ = proj(q, J); b, zb, _ = proj(q, B_); k = f / za; w = larg * k; P = [tuple(map(float, v)) for v in (a, (a + j) / 2, j, (j + b) / 2, b)]
    def fn(c):
        d = b - j; d = d / (np.hypot(*d) + 1e-6); n = np.array([-d[1], d[0]]); n = n if n[0] > 0 else -n; c.save(); m = skia.Matrix(); m.setAll(float(n[0] * k), float(d[0] * k), float(b[0]), float(n[1] * k), float(d[1] * k), float(b[1]), 0, 0, 1); c.concat(m); s = cur([(-.085, -.10), (.06, -.12), (.12, -.045), (.24, -.015), (.27, .045), (-.10, .045)], True, .7); c.drawPath(s, F(sapato, 1, gl((0, -.1), (0, .05), ['#C87A52', sapato, '#5E2E1A'], None))); c.drawPath(s, S(.022)); c.drawLine(-.10, .050, .27, .050, S(.026)); c.restore(); traco(c, P, [w * 1.12, w * 1.05, w, w * .82, w * .66], TR, 1, 36); traco(c, P, [w * .90, w * .84, w * .79, w * .62, w * .47], cor[1], 1, 36); traco(c, [(x - w * .16, y - w * .16) for x, y in P], [w * .22, w * .22, w * .2, w * .15, w * .1], cor[0], .8, 36)
    Q.pinta(fn)
def pedal_solto(lado='E', quando=lambda q: True):
    """frente=: he holds up the brake pedal that came off"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); c.save(); c.translate(x, y); c.rotate(-12 + 5 * math.sin(q * .35)); L = [(0, .10), (.02, -.14), (.10, -.34)]; traco(c, L, [.10, .10, .10], TR); traco(c, L, [.055, .055, .055], '#B8C2D0'); g = ret(-.10, -.66, .30, -.34, .05); c.drawPath(g, F('#3A3444')); c.drawPath(g, S(E)); [c.drawLine(-.04, v, .24, v, S(.026, '#8A8296')) for v in (-.58, -.50, -.42)]; c.restore(); h = el(x, y, .090, .080); c.drawPath(h, F(MAO)); c.drawPath(h, S(.028))
    return f
def menino_bici(c, q, giro=0., ang=0.):
    """boy on a bicycle from the side, facing +x (units = heads, origin between the wheels on the ground)"""
    c.save(); c.translate(.0, 0); c.rotate(ang); d = bici(c, giro, cor='#F5822A'); s, g, e = d['sela'], d['guid'], d['eixo']
    def pe(a): return (e[0] + .22 * math.cos(a), e[1] + .22 * math.sin(a))
    def perna(a, t): b = pe(a); j = ((s[0] + b[0]) / 2 + .34, (s[1] + b[1]) / 2 - .12); [traco(c, [s, j, b], [w + k, w + k, w * .8 + k], cr, 1, 24) for w, k, cr in ((.17, .06, TR), (.17, 0, t))]; z = el(b[0] + .07, b[1] + .02, .15, .07); c.drawPath(z, F('#FFFFFF')); c.drawPath(z, S(.03))
    perna(giro * .6 + math.pi, '#2E3A66'); n = (s[0] + .30, s[1] - .72); t = pol([(s[0] - .20, s[1] + .05), (s[0] + .20, s[1] + .05), (n[0] + .16, n[1] + .02), (n[0] - .18, n[1])]); c.drawPath(t, F('#8AD03E', 1, gl((-.4, 0), (.4, 0), ['#C0F07A', '#8AD03E', '#5E9A24'], None))); c.drawPath(t, S(E)); perna(giro * .6, '#3E4E88'); [traco(c, [(n[0] + .02, n[1] + .10), ((n[0] + g[0]) / 2 + .02, (n[1] + g[1]) / 2 + .16), g], [w, w, w * .9], cr, 1, 20) for w, cr in ((.17, TR), (.115, '#8AD03E'))]; h = el(*g, .08, .075); c.drawPath(h, F(MAO)); c.drawPath(h, S(.028)); return n, d
def menino_todo(c, q, giro=0., ang=0., cara=None, quem='mino'):
    """the boy with his head on"""
    n, d = menino_bici(c, q, giro, ang); c.save(); c.rotate(ang); p = D(q=q); p.ang = 6 + 3 * math.sin(q * .3); p.vira = .10; p.sobe = 0; p.hp = 0; p.reb = (1, 1, 0, 1); p.cara = cara or dict(o='feliz', b='dentes', s=(-.035, -6)); c.translate(n[0] + .10, n[1] - .42); B.cabeca(c, EL[quem], p); c.restore()
