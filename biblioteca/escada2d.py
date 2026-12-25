# escada2d.py : people of the escalator story (salesman in a yellow jacket who loses shoe and pants, old shoe shiner, marching band), big shoes for close-ups (oxford with lace, cowboy boot, stiletto), lace, spider, money, sparkle, red button
from coelho2d import *
from elevador2d import _H, _moletom, _laco
from escada_medidas import *
import bonecos as B
W2 = '#FFFFFF'
def _gr(c, p, cs, a, b, w=.03): c.drawPath(p, S(w * 2)); c.drawPath(p, F(cs[1], 1, gl(a, b, list(cs), None)))
def estrela2(c, x, y, r, cor='#FFFFFF', ang=0., borda=None):
    """four-pointed glint"""
    p = pol([(x + (r if i % 2 == 0 else r * .20) * math.cos(math.radians(ang) + i * math.pi / 4), y + (r if i % 2 == 0 else r * .20) * math.sin(math.radians(ang) + i * math.pi / 4)) for i in range(8)]); borda and c.drawPath(p, S(r * .16, borda)); c.drawPath(p, F(cor))
# ---------------------------------------------------------------- big shoes: 1 unit long, toe to +x, sole on y = 0
COURO = ('#F0644A', '#C8301E', '#7E1414')
def _perna_c(c, x, y, w, cor, lw, alto=1.7, incl=-.06, barra=True):
    """trouser leg that goes up out of the picture"""
    p = pol([(x - w / 2, y), (x + w / 2, y), (x + w / 2 + incl + .04, y - alto), (x - w / 2 + incl - .02, y - alto)]); _gr(c, p, cor, (x - w / 2, 0), (x + w / 2, 0), lw / 2)
    if barra: c.drawPath(ret(x - w / 2 - .02, y - .11, x + w / 2 + .02, y + .02, .03), S(lw)); c.drawPath(ret(x - w / 2 - .02, y - .11, x + w / 2 + .02, y + .02, .03), F(cor[0]))
    [c.drawPath(cur([(x + a, y - .2), (x + a + .03, y - .5), (x + a - .01, y - .9)]), S(lw * .5, cor[2], .7)) for a in (-.05, .07)]
JEANS = ('#7CA4E8', '#4470C0', '#2A4886')
def sapatao(c, sujo=0., q=0, laco='no', lw=.030, perna_=True, cor=COURO, brilho=1.):
    """leather shoe seen from the side. sujo 1 = covered in mud; laco: 'no' bow, 'solto' open ends are drawn by the scene, 'sem' no lace"""
    if perna_: c.drawPath(ret(-.36, -.62, -.06, -.36, .05), S(lw)); c.drawPath(ret(-.36, -.62, -.06, -.36, .05), F('#FFF6E8')); _perna_c(c, -.21, -.56, .36, JEANS, lw, 10., -.30)
    p = cur([(-.47, -.09), (-.50, -.24), (-.46, -.40), (-.41, -.50), (-.26, -.47), (-.10, -.50), (0, -.45), (.12, -.33), (.28, -.265), (.42, -.235), (.505, -.16), (.50, -.08)], False, .9); p.lineTo(-.47, -.08); p.close(); c.drawPath(p, S(lw * 2)); c.drawPath(p, F(cor[1], 1, gl((0, -.5), (.05, -.05), [cor[0], cor[1], cor[2]], [0, .5, 1])))
    c.save(); c.clipPath(p, doAntiAlias=True); q_ = cur([(.27, -.32), (.235, -.20), (.27, -.04)]); c.drawPath(q_, S(lw * .8, cor[2])); [c.drawPath(el(.252 + .012 * math.cos(i), -.27 + i * .045, .008, .008), F('#FFD9A8')) for i in range(6)]; c.drawPath(cur([(-.36, -.52), (-.27, -.30), (-.33, -.05)]), S(lw * .8, cor[2])); c.drawPath(cur([(-.27, -.47), (-.10, -.22), (.10, -.08)]), S(lw * .7, cor[2]))
    if brilho: c.drawPath(cur([(.31, -.225), (.40, -.205), (.455, -.15)]), S(.040, W2, .92 * brilho)); c.drawPath(cur([(-.44, -.37), (-.455, -.27), (-.43, -.18)]), S(.028, W2, .75 * brilho)); c.drawPath(cur([(.02, -.36), (.10, -.27), (.18, -.235)]), S(.022, W2, .55 * brilho))
    if sujo > .01:
        r = random.Random(4); c.drawPath(ret(-.6, -.6, .6, 0), F('#7A5A3C', .42 * sujo))
        for i in range(26):
            x, y, k = r.uniform(-.48, .5), r.uniform(-.42, -.06), r.uniform(.025, .075)
            if i / 26. < sujo: c.drawPath(cur([(x - k, y), (x - k * .2, y - k * .8), (x + k, y - k * .2), (x + k * .4, y + k * .8)], True, .8), F(('#5E3F26', '#6E4C2E', '#4C311C')[i % 3], min(1, (sujo * 26 - i) / 2)))
    c.restore(); g = ret(-.49, -.085, .515, -.030, .025); c.drawPath(g, S(lw * 1.8)); c.drawPath(g, F('#F4D8A8')); [c.drawLine(x, -.068, x + .022, -.068, S(lw * .35, '#A87A44')) for x in np.arange(-.46, .5, .045)]; g = ret(-.49, -.035, -.22, .0, .01); c.drawPath(g, S(lw * 1.4)); c.drawPath(g, F('#3A2430')); g = ret(-.20, -.040, .505, -.022, .01); c.drawPath(g, F('#3A2430'))
    if laco != 'sem':
        for i, (x, y) in enumerate(((.135, -.335), (.075, -.385), (.015, -.430))): c.drawLine(x - .055, y + .055, x + .02, y - .012, S(.052)); c.drawLine(x - .055, y + .055, x + .02, y - .012, S(.028, '#FFF6E0'))
        if laco == 'no':
            a = 2 * math.sin(q * .3); c.save(); c.translate(-.02, -.455); c.rotate(a)
            for s, L_ in ((-1, .15), (1, .17)): g = cur([(0, 0), (s * L_ * .6, -.085), (s * L_, -.02), (s * L_ * .6, .035)], True, .9); c.drawPath(g, S(.052)); c.drawPath(g, S(.028, '#FFF6E0'))
            for s in (-1, 1): g = cur([(0, 0), (s * .05, .06), (s * .10 + .03, .11)]); c.drawPath(g, S(.050)); c.drawPath(g, S(.027, '#FFF6E0'))
            c.drawPath(el(0, 0, .030, .028), F('#FFF6E0')); c.drawPath(el(0, 0, .030, .028), S(.016)); c.restore()
def bota_g(c, q=0, lw=.030):
    """brown cowboy boot with stitching"""
    _perna_c(c, -.20, -.80, .40, ('#9A8AC8', '#6A5AA4', '#443870'), lw, 9.5, -.28, False)
    p = cur([(-.45, -.10), (-.47, -.26), (-.44, -.44), (-.45, -.95), (-.30, -1.03), (-.12, -.93), (.02, -1.02), (.05, -.62), (.10, -.42), (.26, -.32), (.44, -.24), (.55, -.13), (.50, -.07)], False, .8); p.lineTo(-.45, -.08); p.close(); c.drawPath(p, S(lw * 2)); c.drawPath(p, F('#B8703A', 1, gl((-.45, 0), (.4, 0), ['#E0A05E', '#B8703A', '#74401C'], None))); c.save(); c.clipPath(p, doAntiAlias=True)
    estrela2(c, -.21, -.68, .13, '#FFE2A8', 45); c.drawPath(cur([(-.42, -.86), (-.30, -.93), (-.12, -.84), (.0, -.92)]), S(.020, '#FFE2A8'))
    c.drawPath(cur([(-.46, -.40), (-.25, -.30), (.10, -.42)]), S(lw * .8, '#74401C')); c.drawPath(cur([(.22, -.36), (.18, -.2), (.24, -.05)]), S(lw * .8, '#74401C')); c.drawPath(cur([(.33, -.225), (.43, -.19), (.49, -.14)]), S(.040, W2, .9)); c.drawPath(cur([(-.40, -.55), (-.41, -.70), (-.40, -.82)]), S(.030, W2, .6)); c.restore()
    g = ret(-.47, -.085, .545, -.038, .02); c.drawPath(g, S(lw * 1.6)); c.drawPath(g, F('#4A2A1C')); g = pol([(-.47, -.04), (-.22, -.04), (-.26, .0), (-.45, .0)]); c.drawPath(g, S(lw)); c.drawPath(g, F('#2E1A16'))
def salto_g(c, q=0, lw=.030):
    """red stiletto on a foot"""
    g = cur([(-.42, -.46), (-.30, -.50), (-.17, -.47), (.10, -10.), (-.66, -10.)], True, .3); c.drawPath(g, S(lw * 2)); c.drawPath(g, F('#FBF0EC', 1, gl((-.5, 0), (-.1, 0), ['#FFFFFF', '#F6E8E4', '#D8BFC4'], None))); g = cur([(-.40, -.52), (-.10, -.52), (.18, -.25), (.10, -.10), (-.30, -.30)], True, .7); c.drawPath(g, S(lw * 1.6)); c.drawPath(g, F('#F9ECE8'))
    p = cur([(-.48, -.47), (-.40, -.50), (-.33, -.36), (-.05, -.20), (.12, -.17), (.30, -.24), (.46, -.13), (.54, -.03), (.30, -.01), (.05, -.05), (-.25, -.26), (-.40, -.34)], True, .8); c.drawPath(p, S(lw * 2)); c.drawPath(p, F('#E8285A', 1, gl((-.4, -.5), (.3, 0), ['#FF7A9A', '#E8285A', '#9A1240'], None))); g = pol([(-.47, -.42), (-.385, -.34), (-.425, .0), (-.455, .0)]); c.drawPath(g, S(lw * 1.6)); c.drawPath(g, F('#C41E4C')); c.drawPath(cur([(.30, -.175), (.40, -.13), (.46, -.08)]), S(.034, W2, .95)); c.drawPath(cur([(-.38, -.40), (-.22, -.27), (-.08, -.19)]), S(.018, W2, .7))
def grande(Q, q, P, U, fn, lado=-1, ang=0., box=(-1.3, 1.3, -10.2, .12), **k):
    """one big shoe (or any drawing in shoe units) in the world"""
    return sprite(Q, q, P, U, lambda c: (c.save(), c.scale(lado, 1), c.rotate(ang), fn(c), c.restore()), box, sombra=0, ks=.16, kr=.10, **k)
def fita_c(c, L_, w, cor='#FFF6E0', ponta=True, borda=2.0):
    """shoelace on the screen: list of points px, w px; the last point has the red tip"""
    g = cur(L_); c.drawPath(g, S(w * borda)); c.drawPath(g, S(w, cor)); p_ = np.array(L_[-1], float); u = p_ - np.array(L_[-2], float); u /= np.hypot(*u) + 1e-6
    if ponta: a, b = p_ - u * w * .2, p_ + u * w * 1.9; c.drawLine(*map(float, a), *map(float, b), S(w * 1.9)); c.drawLine(*map(float, a), *map(float, b), S(w * 1.05, '#E8322E'))
def aranha(c, x, y, k=1., q=0, lado=1):
    """hairy cartoon spider with big eyes, about 2 k wide"""
    c.save(); c.translate(x, y); c.scale(k * lado, k)
    for s in (-1, 1):
        for i in range(4): a = .35 + i * .42; m = .10 * math.sin(q * .9 + i * 1.9 + (s > 0) * 1.4); jx, jy = s * (.55 + .16 * i % .3 + .1), -.55 + i * .16 + m; fx, fy = s * (.95 + .05 * (i % 2)), .05 + i * .13 + m * .4; g = cur([(s * .25, -.05 + i * .06), (jx, jy), (fx, fy)]); c.drawPath(g, S(.15)); c.drawPath(g, S(.085, '#5A3A6A'))
    r = random.Random(2); [c.drawLine(.42 * math.cos(t), .38 * math.sin(t), .56 * math.cos(t + .05), .50 * math.sin(t + .05), S(.05)) for t in np.arange(0, 6.28, .26)]; c.drawPath(el(0, 0, .46, .41), F('#6A4480', 1, gr((-.12, -.15), .6, ['#9A6AB4', '#6A4480', '#3E2450'], None))); c.drawPath(el(0, 0, .46, .41), S(.06))
    for s in (-1, 1): c.drawPath(el(s * .17, -.07, .17, .18), F(W2)); c.drawPath(el(s * .17, -.07, .17, .18), S(.045)); c.drawPath(el(s * .15, -.04, .065, .07), F(TR))
    c.drawPath(cur([(-.16, .19), (0, .27), (.16, .19)]), S(.05)); c.restore()
def notas(c, x, y, k=1., q=0, n=6):
    """fan of green dollar bills"""
    for i in range(n): c.save(); c.translate(x, y); c.rotate(-44 + i * 88 / (n - 1) + 1.5 * math.sin(q * .3 + i)); g = ret(-.13 * k, -.52 * k, .13 * k, 0, .015); c.drawPath(g, S(.040)); c.drawPath(g, F('#6CC878', 1, gl((-.13 * k, 0), (.13 * k, 0), ['#A8E8A8', '#6CC878', '#3E9A54'], None))); c.drawPath(el(0, -.33 * k, .062 * k, .075 * k), F('#E8FFE0')); letra_m(c, '$', 0, -.33 * k, .11 * k, '#2E7C42', esp=0); c.restore()
def mao_notas(lado='E', k=1.): return lambda c, s, q: notas(c, mao_de(s, lado)[0], mao_de(s, lado)[1] - .02, k, q)
# ---------------------------------------------------------------- the salesman
AMAR = ('#FFE77A', '#FFC92E', '#E09A14', '#8A5A08')
def paleto(c, w, h, t, k):
    """yellow jacket, white shirt, black bow tie, badge"""
    b = w[1]; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.3), F(W2)); x = t * .6
    if k: c.drawPath(ret(-b * 1.3, -.1, b * 1.3, h * 1.2), F(AMAR[1], 1, gl((-b, 0), (b, 0), list(AMAR), [0, .25, .7, 1]))); c.drawPath(cur([(-x, .1), (-x, h)]), S(.018, AMAR[3])); return
    for s in (-1, 1): q = pol([(x + s * .02, .52 * h), (x + s * .13, -.08), (s * b * 1.3, -.08), (s * b * 1.3, h * 1.2), (x + s * .03, h * 1.2)]); c.drawPath(q, F(AMAR[1], 1, gl((-b, 0), (b, 0), list(AMAR), [0, .25, .7, 1]))); c.drawPath(q, S(.018)); q = pol([(x + s * .02, .52 * h), (x + s * .11, -.05), (x + s * .23, .10), (x + s * .17, .20 * h + .04)]); c.drawPath(q, F(AMAR[0])); c.drawPath(q, S(.016))
    botao(c, x + .045, .62 * h, .022, '#3A2B33'); botao(c, x + .045, .78 * h, .022, '#3A2B33'); _laco(c, x, '#2E2A3A'); g = ret(x + .13, .33 * h, x + .25, .42 * h, .01); c.drawPath(g, F('#E8322E')); c.drawPath(g, S(.014))
def topete(c, p):
    """shiny black quiff"""
    if p.nuca: return
    v = (p.vira or 0) * 1.6; g = cur([(-.36 + v * .4, .10), (-.42 + v * .4, -.12), (-.20 + v, -.34), (.14 + v, -.36), (.38 + v, -.20), (.36 + v, -.02), (.22 + v, -.10), (.02 + v, -.06), (-.12 + v * .6, .08)], True, .9); c.drawPath(g, S(E * 2)); c.drawPath(g, F('#2A2433', 1, gl((-.3, -.3), (.3, .1), ['#5A5070', '#2A2433', '#17131E'], None))); c.drawPath(cur([(-.24 + v, -.20), (-.02 + v, -.27), (.20 + v, -.22)]), S(.040, '#A8A0C8', .9))
B.HAT['topete'] = topete; B.YH['topete'] = -.36
EL['vend'] = D(EL['vinc'], roupa=paleto, chapeu='topete', cab='#2A2433', cab2='#17131E', w=(.265, .33), h=.98, perna=.12, calca='#4470C0', **_H)
EL['vend_c'] = D(EL['vend'], calca='#F4E2DA')
def _cueca(c, p):
    """white boxers with red hearts over the bare legs"""
    bx, by, ba = p.corpo; h = p.h; R = math.radians(ba); H_ = np.array([bx - .92 * h * math.sin(R), by + .92 * h * math.cos(R)])
    for g in p.pernas:
        a, j = np.array(g['a'], float), np.array(g['j'], float); b = a + (j - a) * .80; u = (b - a) / (np.hypot(*(b - a)) + 1e-6); n = np.array([-u[1], u[0]]); q = pol([tuple(a - n * .13 - u * .05), tuple(a + n * .13 - u * .05), tuple(b + n * .17), tuple(b - n * .17)]); c.drawPath(q, S(E * 1.7)); c.drawPath(q, F(W2)); 
        for k, d in ((.30, -.05), (.72, .06)): m = a + (b - a) * k + n * d; coracao(c, float(m[0]), float(m[1]), .058)
def coracao(c, x, y, r, cor='#F0304A'): p = skia.Path(); p.moveTo(x, y + r); p.cubicTo(x - r * 1.9, y - r * .3, x - r * .8, y - r * 1.5, x, y - r * .45); p.cubicTo(x + r * .8, y - r * 1.5, x + r * 1.9, y - r * .3, x, y + r); p.close(); c.drawPath(p, F(cor))
class Vend(Ator):
    """the salesman with big visible shoes. calcado(q) -> (left, right) each 'sujo' | 'limpo' | 'meia' | None (nothing drawn); calcas(q) False = boxers; preso(q) -> (world point of the right foot, nose-down angle) while the machine holds it"""
    def __init__(s, P, K, caras, q0, q1, calcado=None, calcas=None, preso=None, laco='no', tam=.62, quem=('vend', 'vend_c'), cor=COURO, **k):
        s.quem, s.cor_s = quem, cor; s.calcado = calcado or (lambda q: ('limpo', 'limpo')); s.calcas = calcas or (lambda q: True); s.preso = preso; s.laco = laco; s.tam = tam; k.setdefault('U', .62); super().__init__(quem[0], [(q0, P)] if isinstance(P, tuple) else P, K, caras, q0, q1, **k)
    def desenho(s, q):
        m, p, Hc = super().desenho(q); s.nome = s.quem[0 if s.calcas(q) else 1]
        if s.preso and s.preso(q):
            W, ang = s.preso(q)[:2]; s.corte = float((np.array(m.loc(np.array([SAIA + .004, W[1], W[2]])), float) - Hc)[0]); b = np.array(m.loc(np.array(W, float)), float) - Hc
            for g in p.pernas:
                if g['s'] > 0: a = np.array(g['a'], float); g['b'] = tuple(b); L_ = np.hypot(*(b - a)); g['j'] = tuple((a + b) / 2 + np.array([.10, -.10]) * max(0, 1.15 - L_)); g['ang'] = ang; g['pe2'] = 1.
        s.pes_ = [(g['s'], g['b'], g.get('pe2', g['pe']), g.get('ang', None), g['pr']) for g in p.pernas]; [g.__setitem__('pe', 0) or g.__setitem__('b', (g['b'][0], g['b'][1] - .10)) for g in p.pernas]; return m, p, Hc
    def _pinta(s, c, p, Hc):
        m0, q = p.meio, p.q; est = s.calcado(q)
        def f(c_, g_):
            if not s.calcas(q): _cueca(c_, p)
            for lado, b, pe, ang, pr in s.pes_:
                t = est[0] if lado < 0 else est[1]
                if not t: continue
                d = 1 if pe >= 0 else -1; k = s.tam * max(.62, abs(pe)); c_.save(); ang is not None and c_.clipRect(skia.Rect.MakeLTRB(-9, -9, s.corte, 9)); c_.translate(float(b[0]) + d * .10 * abs(pe), float(b[1]) + .02); c_.scale(d * k, s.tam); c_.rotate(ang if ang is not None else pr * .6)
                if t == 'meia': g = cur([(-.30, -.52), (-.10, -.52), (-.06, -.24), (.16, -.20), (.22, -.06), (.12, .0), (-.30, .0), (-.36, -.16)], True, .8); c_.drawPath(g, S(E * 3.0)); c_.drawPath(g, F(W2)); c_.drawLine(-.30, -.42, -.10, -.42, S(.06, '#E8322E')); c_.drawPath(el(.05, -.10, .06, .055), F('#F4B8A8')); c_.drawPath(el(.05, -.10, .06, .055), S(.03))
                else: sapatao(c_, 1. if t == 'sujo' else 0., q, s.laco(q) if callable(s.laco) and lado > 0 else s.laco if lado > 0 and not callable(s.laco) else 'no', .062, False, s.cor_s)
                c_.restore()
            m0 and m0(c_, g_)
        p.meio = f; super()._pinta(c, p, Hc)
# ---------------------------------------------------------------- the old shoe shiner and the band
def avental_v(c, w, h, t, k):
    """striped shirt, brown leather apron with a pocket and a brush in it"""
    b = w[1]; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.3), F('#F6F0E4', 1, gl((-b, 0), (b, 0), ['#FFFFFF', '#F6F0E4', '#CFC2C4'], None))); [c.drawLine(u, -.1, u * 1.04, h * 1.2, S(.022, '#6A8AC0', .9)) for u in np.arange(-.5, .55, .075)]; x = t * .6
    if k: [c.drawLine(-.2, -.05, .2, .6 * h, S(.06, '#7A4626')), c.drawLine(.2, -.05, -.2, .6 * h, S(.06, '#7A4626')), c.drawLine(-b * 1.2, .62 * h, b * 1.2, .62 * h, S(.07, '#7A4626'))]; return
    q = pol([(x - .15, .16), (x + .15, .16), (x + .18, .40 * h), (b * 1.2, .50 * h), (b * 1.2, h * 1.2), (-b * 1.2, h * 1.2), (-b * 1.2, .50 * h), (x - .18, .40 * h)]); [c.drawLine(x + s * .13, .18, x + s * .17, -.1, S(.06, '#5A3018')) for s in (-1, 1)]; c.drawPath(q, F('#A8683A', 1, gl((-b, 0), (b, 0), ['#D09058', '#A8683A', '#6E3C1C'], None))); c.drawPath(q, S(.022)); g = ret(x - .14, .60 * h, x + .14, .80 * h, .02); c.drawPath(g, F('#8E522A')); c.drawPath(g, S(.018)); c.drawPath(ret(x + .0, .54 * h, x + .10, .64 * h, .01), F('#3A2B33'))
B.HAT['boina'] = lambda c, p: plana(c, p, ('#7A5A48', '#A88468', '#4A3428')); B.YH['boina'] = -.30
EL['engra'] = D(EL['vinc'], roupa=avental_v, chapeu='boina', cab='#ECE8EE', cab2='#BDB6C4', w=(.27, .36), h=.94, perna=.12, **dict(_H, topo=None, bigode=('#F6F2F6', 1.35, 'morsa')))
def _barretina(c, p):
    """tall red band hat with gold chain and white plume"""
    b = .012 * math.sin((p.q or 0) * .4); g = cur([(0, -.62), (-.10, -.80), (-.06 + b * 4, -1.02), (.08 + b * 6, -1.04), (.12, -.82)], True, .8); c.drawPath(g, F(W2)); c.drawPath(g, S(E * .8)); q = pol([(-.36, .10), (-.33, -.60), (.33, -.60), (.36, .10)]); c.drawPath(q, F('#D8262F', 1, gl((-.36, 0), (.36, 0), ['#FF7A6E', '#D8262F', '#8A1220'], None))); c.drawPath(q, S(E)); c.drawLine(-.34, -.54, .34, -.54, S(.07, '#FFC82E')); g = cur([(-.40, .05), (0, .17), (.40, .05), (.36, .17), (0, .28), (-.36, .17)], True, .7); c.drawPath(g, F('#23202C')); c.drawPath(g, S(E * .7)); g = cur([(-.34, -.10), (0, .04), (.34, -.10)]); c.drawPath(g, S(.065)); c.drawPath(g, S(.036, '#FFC82E')); c.drawPath(el(0, -.24, .13, .13), F('#FFC82E')); c.drawPath(el(0, -.24, .13, .13), S(.035)); estrela2(c, 0, -.24, .10, W2)
B.HAT['barretina'] = _barretina; B.YH['barretina'] = -.30
EL['banda'] = D(EL['vinc'], roupa=elenco.casaca_v, chapeu='barretina', cab='#6A4228', cab2='#42261A', w=(.25, .32), h=.95, calca='#F4F0E8', **_H); EL['banda2'] = D(EL['banda'], cab='#2A2226', cab2='#141014'); EL['banda3'] = D(EL['banda'], cab='#E0A848', cab2='#A8742A', w=(.31, .42)); EL['banda4'] = D(EL['banda'], cab='#C2542A', cab2='#8A3414', w=(.22, .29))
OURO = ['#FFF2B0', '#FFC82E', '#B87614']
def tuba(c, s, q):
    """big bell over the head, coil round the body"""
    k = 1 + .05 * max(0, math.sin(q * .52)); g = el(0, .80, .40, .40); c.drawPath(g, S(.24)); c.drawPath(g, S(.17, '#FFC82E')); c.drawPath(g, S(.05, '#FFF2B0')); g = cur([(.38, .7), (.62, .1), (.50, -.62)]); c.drawPath(g, S(.25)); c.drawPath(g, S(.18, '#FFC82E')); c.save(); c.translate(.44, -.86); c.scale(k, k); g = el(0, 0, .60, .44); c.drawPath(g, F('#FFC82E', 1, gl((-.6, -.4), (.6, .4), OURO, None))); c.drawPath(g, S(E * 1.1)); g = el(0, .03, .36, .25); c.drawPath(g, F('#7A4A12', 1, gr((0, .05), .36, ['#3A2208', '#A8741E'], None))); c.drawPath(g, S(.03)); c.restore()
def bumbo_b(c, s, q):
    """bass drum in front of the belly, two sticks"""
    g = el(0, .98, .56, .56); c.drawPath(g, F('#E8322E')); c.drawPath(g, S(E * 1.1)); g = el(0, .98, .46, .46); c.drawPath(g, F('#FFFDF6', 1, gr((-.1, .85), .6, ['#FFFFFF', '#F4ECE0', '#D8C8C0'], None))); c.drawPath(g, S(.03)); estrela2(c, 0, .98, .26, '#FFC82E', 45, TR)
    for l in ('E', 'D'): x, y = mao_de(s, l); d = -1 if l == 'E' else 1; c.drawLine(x, y, x - d * .16, y - .22, S(.075)); c.drawLine(x, y, x - d * .16, y - .22, S(.040, '#E0A868')); c.drawPath(el(x - d * .18, y - .25, .085, .085), F(W2)); c.drawPath(el(x - d * .18, y - .25, .085, .085), S(.03))
def trompete(c, s, q):
    """trumpet held up to the mouth, bell to the lens and right"""
    y = .20; c.drawLine(.06, y, .62, y - .10, S(.14)); c.drawLine(.06, y, .62, y - .10, S(.085, '#FFC82E')); [c.drawLine(.26 + i * .08, y - .10, .26 + i * .08, y - .02, S(.045)) for i in range(3)]; g = el(.70, y - .115, .17, .25); c.drawPath(g, F('#FFC82E', 1, gl((.5, -.2), (.9, .4), OURO, None))); c.drawPath(g, S(E * .9)); c.drawPath(el(.72, y - .115, .09, .14), F('#7A4A12'))
def pratos(c, s, q):
    for l in ('E', 'D'): x, y = mao_de(s, l); d = -1 if l == 'E' else 1; g = el(x - d * .02, y, .13, .34); c.drawPath(g, F('#FFC82E', 1, gl((x - .13, y - .3), (x + .13, y + .3), OURO, None))); c.drawPath(g, S(E)); c.drawPath(el(x - d * .02, y, .05, .10), S(.025, '#B87614'))
def nota_m(Q, q, P, q0, n=5, seed=0, dur=40):
    """music notes that float up"""
    r = random.Random(seed); L = []
    for j in range(n):
        t = (q - q0 - j * 5) / dur
        if 0 <= t < 1: p, z, f = proj(q, np.array(P, float) + [r.uniform(-.8, .8) + .12 * math.sin(t * 9 + j), 0, t * 1.1 + r.uniform(0, .5)]); L.append((p, f / z * .13, min(1, (1 - t) * 3), r.uniform(-12, 12))) if z > .4 else None
    def f_(c):
        for p, k, a, g in L: c.save(); c.translate(float(p[0]), float(p[1])); c.rotate(g); c.scale(k, k); [(c.drawPath(el(-.45, .5, .30, .22), S(w * 2, cr, a)) if w else None, c.drawPath(el(-.45, .5, .30, .22), F(cr, a)), c.drawLine(-.18, .5, -.18, -.7, S(.14 + w * 2, cr, a)), c.drawLine(-.18, -.7, .42, -.5, S(.24 + w * 2, cr, a))) for w, cr in ((.13, TR), (0, '#FFFFFF'))]; c.restore()
    Q.pinta(f_)
def cintila(Q, q, P, q0, q1, r=.3, n=5, seed=0, tam=.10, cor='#FFFFFF'):
    """glints that pop round a shiny thing (P point or function)"""
    if not q0 <= q < q1: return
    R_ = random.Random(seed); P = np.array(P(q) if callable(P) else P, float); L = []
    for j in range(n):
        per = 15 + j * 3; t = ((q - q0 + j * 5.3) % per) / per; k0 = int((q - q0 + j * 5.3) // per); rr = random.Random(f'{seed}-{j}-{k0}'); a = rr.uniform(0, 6.28); d = r * rr.uniform(.35, 1.); p, z, f = proj(q, P + [math.cos(a) * d, 0, math.sin(a) * d]); L.append((p, f / z * tam * math.sin(math.pi * t) * rr.uniform(.7, 1.3), rr.uniform(-12, 12)))
    Q.pinta(lambda c: [estrela2(c, float(p[0]), float(p[1]), float(k), cor, a, '#E8A82E') for p, k, a in L if k > 2])
def lama_v(Q, q, P, q0, q1, seed=0, n=3, tam=.018, v=.6):
    """crumbs of mud that fly off the brush"""
    r = random.Random(seed); L = []
    for a in range(q0, min(q, q1)):
        for j in range(n):
            t = (q - a) / 30.; vx, vz, k = r.uniform(-1, 1) * v, r.uniform(.3, 1.) * v, r.uniform(.5, 1.3)
            if t < .5: p, z, f = proj(q, np.array(P(a) if callable(P) else P, float) + [0, vx * t, vz * t - 2.2 * t * t]); L.append((p, f / z * tam * k, a * 40 + q * 14)) if z > .1 else None
    Q.pinta(lambda c: [(c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(g), c.drawRect(skia.Rect.MakeLTRB(-k, -k * .7, k, k * .7), F('#5E3F26')), c.restore()) for p, k, g in L])
def rosto_rubor(c, s, q): [c.drawPath(el((s.p.vira or 0) + a, .12, .075, .045), F('#FF8A8A', .65)) for a in (-.27, .27)] if not s.p.nuca else None
def calca_v(c, q=0, lw=.05):
    """empty jeans that hang by the belt, origin = the belt"""
    for s in (-1, 1): b = .05 * math.sin(q * .16 + s); g = cur([(s * .02, .10), (s * .06 + b * .4, .9), (s * .10 + b, 1.75), (s * .34 + b, 1.72), (s * .32 + b * .4, .9), (s * .29, .10)], True, .5); _gr(c, g, JEANS, (s * .02, 0), (s * .34, 0), lw / 2); g = pol([(s * .09 + b, 1.62), (s * .35 + b, 1.60), (s * .355 + b, 1.76), (s * .095 + b, 1.78)]); c.drawPath(g, S(lw)); c.drawPath(g, F(JEANS[0]))
    g = ret(-.31, -.10, .31, .26, .05); _gr(c, g, JEANS, (-.3, 0), (.3, 0), lw / 2); c.drawPath(ret(-.32, -.10, .32, .03, .02), F('#5A3A24')); c.drawPath(ret(-.32, -.10, .32, .03, .02), S(lw * .8)); c.drawPath(ret(-.07, -.12, .07, .05, .02), F('#FFC82E')); c.drawPath(ret(-.07, -.12, .07, .05, .02), S(lw * .6)); [c.drawPath(cur([(s * .29, .10), (s * .20, .20), (s * .10, .10)]), S(lw * .5, JEANS[2])) for s in (-1, 1)]
def botao_v(Q, q, P, q0, q1, tam=.5):
    """drawn red stop button that pops up at a world point"""
    if not q0 <= q < q1: return
    p, z, f = proj(q, P); k = f / z * tam * salta(q - q0, .9, .4, .6) * (1 + .06 * math.sin(q * .5)); g = ret(-1, -1, 1, 1, .2)
    Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.scale(k, k), c.drawPath(g, S(.30)), c.drawPath(g, F('#F6C32C')), c.drawPath(el(0, 0, .74, .74), F('#23202C')), c.drawPath(el(0, 0, .60, .60), F('#E8262A', 1, gr((-.2, -.25), .9, ['#FF8A7A', '#E8262A', '#9A1018'], None))), c.drawPath(cur([(-.38, -.10), (-.28, -.34), (-.05, -.42)]), S(.10, W2, .8)), c.restore()))
AZUS = ('#7AB4FF', '#2E6AD8', '#173A80')
