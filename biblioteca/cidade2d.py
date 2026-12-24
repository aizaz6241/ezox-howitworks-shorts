# cidade2d.py : hens (side, front, back), cow, fox; farmer, wife, neighbour, raiders, old villagers; hand lamp with a flame that bends, sledgehammer,
# drumstick, pan, shield and spear, breath of cold air, dust, feathers
from moeda2d import *
from elevador2d import fantasma as fant_ic, grito_t, faiscas, cone_luz, linhas_v
from aviao2d import balao, senta, zzz
from navio2d import seta_v, curva_m, brilho_m
from cidade_medidas import *
# ---------------------------------------------------------------- hens. 1 unit = height of the hen; origin on the ground
BRA = ('#FFFFFF', '#F7F1E8', '#D2C4C4'); CAR = ('#E8A05A', '#C46E2E', '#8A4418'); PTA = ('#6A6478', '#3E3A4C', '#242030'); DOU = ('#FFE08A', '#F2BE4A', '#C08420'); CIN = ('#DCE2EC', '#AEB8C8', '#7A8498')
CORES = (BRA, CAR, DOU, PTA, BRA, CIN, CAR, DOU, BRA, PTA, CAR, CIN)
VERM_ = '#E8322E'; LJ = '#F2962E'; WG = .030
def _pes(c, x, t, anda, fase=0., k=1.):
    """two orange legs, side view"""
    for i, s in enumerate((-1, 1)):
        a = math.sin(t * 15 + fase + i * math.pi) * anda; u = max(0, math.cos(t * 15 + fase + i * math.pi)) * anda; hx, hy = x + s * .05, -.27; fx, fy = x + s * .05 + .13 * a, -.012 - .09 * u; kx, ky = (hx + fx) / 2 - .035, (hy + fy) / 2
        for w, cr in ((.062, TR), (.030, LJ)): c.drawPath(cur([(hx, hy), (kx, ky), (fx, fy)]), S(w, cr)); [c.drawLine(fx, fy, fx + dx, fy + .012 * (dx != 0), S(w * .85, cr)) for dx in (.10, .055, -.06)]
def _crista(c, x, y, k=1., ang=0.):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); g = cur([(-.10, .03), (-.115, -.06), (-.065, -.045), (-.035, -.12), (.01, -.05), (.055, -.105), (.075, -.02), (.09, .035)], True, .5); c.drawPath(g, F(VERM_, 1, gl((-.1, -.1), (.1, .05), ['#FF7A62', VERM_, '#B01E22'], None))); c.drawPath(g, S(WG * .85)); c.restore()
def _pinta(c, cor, seed=0):
    r = random.Random(seed); esc_ = cor[2] if cor is not PTA else '#7A7490'
    for _ in range(9): x, y = r.uniform(-.24, .18), r.uniform(-.58, -.34); c.drawPath(cur([(x - .035, y - .012), (x, y + .018), (x + .035, y - .012)]), S(.013, esc_, .9))
def gal_lado(c, t, cor=BRA, anda=0., bica=0., olho_='anel', g=(0, 0), pu=.030, asa=0., cab=0., seed=0, acoc=0., boca_=0., sobr_=None):
    """hen from the side, facing +x. bica 0..1 = head down to the ground, asa 0..1 = wing out, acoc 0..1 = sitting"""
    c.save(); b = .012 * math.sin(t * 30) * anda; dy = .19 * acoc
    if acoc < .9: _pes(c, -.02, t, anda)
    c.translate(0, dy + b); G_ = gl((-.2, -.75), (.12, -.25), [cor[0], cor[1], cor[2]], [0, .45, 1])
    for i, (a, l_) in enumerate(((-62, .33), (-38, .37), (-14, .34))): c.save(); c.translate(-.24, -.50); c.rotate(a + 4 * math.sin(t * 4 + i)); q = cur([(.06, .05), (-l_ * .6, .09), (-l_, .015), (-l_ * .65, -.055), (.06, -.05)], True, .7); c.drawPath(q, F(cor[1] if i % 2 else cor[2])); c.drawPath(q, S(WG)); c.restore()
    # neck and head move with the peck
    nx, ny = .20 + .16 * bica, -.52 + .10 * bica; hx = .27 + .20 * bica + .025 * math.sin(t * 15) * anda; hy = -.83 + .62 * bica
    q = cur([(.02, -.60 + .08 * bica), (hx - .13, hy + .03), (hx, hy - .02), (hx + .10, hy + .06), (.33 + .03 * bica, -.44), (.10, -.34)], True, .6); c.drawPath(q, F(cor[1], 1, G_)); c.drawPath(q, S(WG))
    q = cur([(.36, -.44), (.24, -.60), (.02, -.63), (-.18, -.62), (-.33, -.58), (-.30, -.36), (-.14, -.235), (.10, -.225), (.28, -.29)], True, .8); c.drawPath(q, F(cor[1], 1, G_)); c.drawPath(q, S(WG)); c.save(); c.clipPath(q, doAntiAlias=True); _pinta(c, cor, seed); c.drawPath(cur([(.0, -.62), (hx - .13, hy + .03), (hx, hy), (hx + .10, hy + .06), (.33, -.44), (.18, -.36)], True, .6), F(cor[1], 1, G_)); c.restore()
    c.save(); c.translate(-.04, -.50); c.rotate(-38 * asa - 5 * math.sin(t * 24) * (asa > .1)); q = cur([(.14, -.03), (.10, .10), (-.06, .155), (-.27, .10), (-.18, .06), (-.24, .015), (-.12, -.035)], True, .7); c.drawPath(q, F(cor[1], 1, gl((0, -.05), (0, .15), [cor[0], cor[2]], None))); c.drawPath(q, S(WG * .9)); [c.drawPath(cur([(x, .02), (x - .05, .09)]), S(.013, cor[2] if cor is not PTA else '#7A7490')) for x in (.03, -.06)]; c.restore()
    c.save(); c.translate(hx, hy); c.rotate(cab + 78 * bica); _crista(c, -.01, -.115, 1.05, -8); q = el(0, 0, .135, .130); c.drawPath(q, F(cor[1], 1, gl((-.12, -.12), (.10, .12), list(cor), None))); c.drawPath(q, S(WG)); c.drawPath(el(.0, .10, .10, .06), F(cor[1]))
    for u in (-1, 1): a = .028 * boca_; w_ = pol([(.095, -.035 if u < 0 else .008), (.235, .012 + u * a), (.10, .012 if u < 0 else .050)]); c.drawPath(w_, F('#FFC23E' if u < 0 else '#E8902A')); c.drawPath(w_, S(WG * .75))
    q = cur([(.085, .045), (.12, .135), (.06, .135)], True, .8); c.drawPath(q, F(VERM_)); c.drawPath(q, S(WG * .75)); c.save(); c.translate(.045, -.035); c.scale(.66, .66); olho(c, olho_, 0, 0, 1, g, 0, 1., pu); c.restore()
    if sobr_ is not None: sobr(c, .045, -.10 + sobr_[0], 1, sobr_[1])
    c.restore(); c.restore()
def gal_frente(c, t, cor=BRA, olho_='anel', g=(0, 0), pu=.030, sobr_=None, anda=0., cab=0., k=1., boca_=0.):
    """hen looking straight at you"""
    c.save(); b = .014 * math.sin(t * 5); 
    for s in (-1, 1):
        u = max(0, math.sin(t * 15 + (s > 0) * math.pi)) * .07 * anda; x = s * .085
        for w, cr in ((.062, TR), (.030, LJ)): c.drawLine(x, -.25, x, -.02 - u, S(w, cr)); [c.drawLine(x, -.025 - u, x + d, -.0 - u, S(w * .85, cr)) for d in (-.07, 0, .07)]
    q = cur([(0, -.68), (.20, -.60), (.31, -.42), (.24, -.25), (0, -.19), (-.24, -.25), (-.31, -.42), (-.20, -.60)], True, .8); c.drawPath(q, F(cor[1], 1, gl((-.25, -.6), (.25, -.2), list(cor), None))); c.drawPath(q, S(WG)); [c.drawPath(cur([(x - .035, y - .012), (x, y + .018), (x + .035, y - .012)]), S(.013, cor[2], .9)) for x, y in ((-.08, -.36), (.07, -.40), (0, -.30), (-.14, -.44), (.15, -.31))]
    for s in (-1, 1): q = cur([(s * .21, -.55), (s * .36, -.40), (s * .30, -.26), (s * .22, -.33)], True, .7); c.drawPath(q, F(cor[1] if s < 0 else cor[2])); c.drawPath(q, S(WG * .9))
    c.save(); c.translate(0, -.80 + b); c.rotate(cab); c.scale(k, k); _crista(c, 0, -.15, 1.0); q = el(0, .01, .185, .175); c.drawPath(q, F(cor[1], 1, gl((-.16, -.15), (.14, .15), list(cor), None))); c.drawPath(q, S(WG))
    for s in (-1, 1):
        c.save(); c.translate(s * .085, -.03); c.scale(.80, .80); olho(c, olho_, 0, 0, s, g, 0, 1., pu); c.restore()
        if sobr_ is not None: sobr(c, s * .085, -.13 + sobr_[0], s, sobr_[1])
    q = pol([(-.052, .035), (.052, .035), (0, .125 + .02 * boca_)]); c.drawPath(q, F('#FFB52E')); c.drawPath(q, S(WG * .8)); [(c.drawPath(el(s * .035, .150, .030, .046), F(VERM_)), c.drawPath(el(s * .035, .150, .030, .046), S(WG * .7))) for s in (-1, 1)]; c.restore(); c.restore()
def gal_costas(c, t, cor=BRA, mexe=1., chuta=0., cabeca_=False):
    """hen from behind: fan of tail feathers, fluffy bottom, legs"""
    c.save(); w_ = 7 * math.sin(t * 17) * mexe
    if cabeca_: c.save(); c.translate(0, -.84); _crista(c, 0, -.10, .9); q = el(0, 0, .135, .13); c.drawPath(q, F(cor[1])); c.drawPath(q, S(WG)); c.restore()
    for s in (-1, 1):
        a = math.sin(t * 19 + (s > 0) * math.pi) * chuta; x = s * .085
        for w, cr in ((.062, TR), (.030, LJ)): c.drawPath(cur([(x, -.24), (x + s * .02 * abs(a), -.13 - .03 * a), (x + .05 * a, -.02 - .10 * max(0, a))]), S(w, cr)); [c.drawLine(x + .05 * a, -.02 - .10 * max(0, a), x + .05 * a + d, .0 - .10 * max(0, a) - .02 * max(0, a), S(w * .85, cr)) for d in (-.07, 0, .07)]
    c.translate(0, -.42); c.rotate(w_); c.translate(0, .42)
    for i, a in enumerate((-46, 46, -24, 24, 0)): c.save(); c.translate(0, -.46); c.rotate(a); q = cur([(-.055, .04), (-.085, -.24), (0, -.40 + abs(a) * .0012), (.085, -.24), (.055, .04)], True, .8); c.drawPath(q, F((cor[2], cor[1], cor[1], cor[0], cor[1])[i])); c.drawPath(q, S(WG)); c.restore()
    q = cur([(0, -.60), (.20, -.55), (.30, -.40), (.24, -.24), (0, -.18), (-.24, -.24), (-.30, -.40), (-.20, -.55)], True, .8); c.drawPath(q, F(cor[1], 1, gl((-.25, -.6), (.25, -.2), list(cor), None))); c.drawPath(q, S(WG)); [c.drawPath(cur([(x - .05, y - .02), (x, y + .025), (x + .05, y - .02)]), S(.016, cor[2])) for x, y in ((-.11, -.42), (.10, -.44), (0, -.33), (-.05, -.25), (.14, -.31))]
    c.restore()
def galinha(Q, q, P, U=.72, vista='lado', lado=1, cor=BRA, t=None, sombra=.4, frente=0., gira=0., alfa=1., **k):
    """hen standing at world point P. vista: lado (lado = +1 looks right), frente, costas"""
    fn = dict(lado=gal_lado, frente=gal_frente, costas=gal_costas)[vista]; t = q / 30. if t is None else t
    def f(c): c.save(); c.scale(lado if vista == 'lado' else 1, 1); (c.translate(0, -.4), c.rotate(gira), c.translate(0, .4)) if gira else None; fn(c, t, cor, **k); c.restore()
    return sprite(Q, q, P, U, f, (-.85, .85, -1.25, .12), sombra=sombra, frente=frente, alfa=alfa)
def penas(Q, q, P, q0, n=7, cor='#FFFFFF', tam=.09, seed=0, dur=60, esp=.5):
    """feathers that burst from a world point and rock down"""
    t = q - q0
    if t < 0 or t > dur: return
    r = random.Random(seed + 5); L = []
    for j in range(n): a = r.uniform(-2.6, -.5); v = r.uniform(.4, 1.); s = 1 - math.exp(-t * .10); w = (P[0] + math.cos(a) * v * s * esp + .10 * math.sin(t * .12 + j), P[1] - .3 * s, max(.02, P[2] - math.sin(a) * v * s * esp - .008 * t)); p, z, f = proj(q, w); L.append((float(p[0]), float(p[1]), f / z * tam * r.uniform(.7, 1.2), 40 * math.sin(t * .12 + j) + r.uniform(-60, 60)))
    Q.pinta(lambda c: [pena(c, x, y, k, a, cor) for x, y, k, a in L], alfa=min(1, (dur - t) / 10.))
def pena(c, x, y, k, a, cor='#FFFFFF'):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(k, k); g = cur([(-1.0, .05), (-.4, -.32), (.5, -.28), (1.0, .0), (.5, .26), (-.4, .24)], True, .8); c.drawPath(g, F(cor, 1, gl((0, -.3), (0, .3), [cor, '#D8CCD0'], None))); c.drawPath(g, S(.13)); c.drawLine(-1.35, .06, .7, 0, S(.10)); c.restore()
# ---------------------------------------------------------------- cow and fox
def vaca(c, t, anda=0., cab=0., olho_='anel', g=(0, 0), pu=.030, boca_=0., sobr_=None, cor=('#FFFFFF', '#F6EFE8', '#CDBFC2'), so_tras=False, apertada=0.):
    """cow facing +x, origin on the ground, about 1.2 high; so_tras = only the rear half (stuck in a hole)"""
    W = E * 1.0
    for i, (x, tr) in enumerate(((-.50, 1), (.36, 1), (-.32, 0), (.54, 0))):
        if so_tras and x > 0: continue
        a = 17 * math.sin(t * 12 + i * 1.7) * anda; c.save(); c.translate(x, -.50); c.rotate(a); q = ret(-.085, -.10, .085, .50, .04); c.drawPath(q, F(cor[2] if tr else cor[1])); c.drawPath(q, S(W)); u = ret(-.085, .38, .085, .50, .02); c.drawPath(u, F('#4A3A42')); c.drawPath(u, S(W * .8)); c.restore()
    r = .06 * math.sin(t * 6); L_ = [(-.74, -.98), (-.92, -.86), (-.90 + r, -.56), (-.86 + r * 1.6, -.40)]; traco(c, L_, [.080] * 4, TR, 1, 30); traco(c, L_, [.040] * 4, cor[1], 1, 30); c.drawPath(el(-.86 + r * 1.6, -.36, .06, .09), F('#4A3A42')); c.drawPath(el(-.86 + r * 1.6, -.36, .06, .09), S(W * .7))
    c.save(); c.translate(.0, -.76); c.scale(1 - .06 * apertada, 1 + .05 * apertada); q = cur([(-.76, -.20), (-.40, -.31), (.30, -.29), (.72, -.20), (.76, .12), (.40, .33), (-.45, .33), (-.76, .16)], True, .8)
    if so_tras: c.save(); c.clipRect(skia.Rect.MakeLTRB(-1.2, -1, .12, 1))
    c.drawPath(q, F(cor[1], 1, gl((0, -.3), (0, .34), [cor[0], cor[1], cor[2]], None))); c.save(); c.clipPath(q, doAntiAlias=True); [c.drawPath(cur(P, True, .8), F('#6A4A3E')) for P in ([(-.55, -.36), (-.22, -.32), (-.18, -.06), (-.42, .06), (-.66, -.10)], [(.10, .02), (.34, -.06), (.44, .20), (.20, .36), (.02, .22)], [(.36, -.40), (.66, -.32), (.60, -.14), (.42, -.16)])]; c.restore(); c.drawPath(q, S(W)); u = el(-.22, .34, .15, .09); c.drawPath(u, F('#F2A8B4')); c.drawPath(u, S(W * .8))
    if so_tras: c.restore(); c.restore(); return
    c.restore(); c.save(); c.translate(.80, -1.02); c.rotate(cab + 2 * math.sin(t * 2.2))
    for s in (-1, 1): q = cur([(s * .17, -.12), (s * .40, -.20), (s * .44, -.06), (s * .20, .0)], True, .8); c.drawPath(q, F(cor[1])); c.drawPath(q, S(W * .9)); q = cur([(s * .10, -.24), (s * .24, -.30), (s * .27, -.46)], False, .8); c.drawPath(q, S(.105)); c.drawPath(q, S(.055, '#F0E0C0'))
    q = cur([(-.22, -.22), (0, -.30), (.22, -.22), (.23, .08), (.17, .30), (-.17, .30), (-.23, .08)], True, .8); c.drawPath(q, F(cor[1], 1, gl((-.2, -.3), (.2, .3), list(cor), None))); c.save(); c.clipPath(q, doAntiAlias=True); c.drawPath(cur([(.02, -.34), (.30, -.30), (.28, .02), (.08, .02)], True, .8), F('#6A4A3E')); c.restore(); c.drawPath(q, S(W)); q = el(0, .28, .235, .15); c.drawPath(q, F('#F2A8B4', 1, gl((0, .14), (0, .42), ['#FFD0D4', '#E08A9A'], None))); c.drawPath(q, S(W)); [c.drawPath(el(s * .09, .25, .030, .040), F('#7A2E44')) for s in (-1, 1)]; a = .02 + .07 * boca_; c.drawPath(cur([(-.10, .345), (0, .365 + a), (.10, .345)]), S(.028))
    for s in (-1, 1):
        c.save(); c.translate(s * .105, -.03); olho(c, olho_, 0, 0, s, g, 0, 1., pu); c.restore()
        if sobr_ is not None: sobr(c, s * .105, -.16 + sobr_[0], s, sobr_[1])
    c.restore()
def raposa(c, t, g=(0, 0), nega=0., olho_='anel', sobr_=(-.02, -10)):
    """fox head with two paws, peeking over something (origin = edge it leans on)"""
    LA = ('#FFB070', '#F07A2A', '#B84E14'); c.save(); c.translate(.06 * math.sin(t * 13) * nega, -.26); c.rotate(7 * math.sin(t * 13) * nega); W = E
    for s in (-1, 1): q = cur([(s * .10, -.22), (s * .34, -.60), (s * .40, -.12)], True, .35); c.drawPath(q, F(LA[1])); c.drawPath(q, S(W)); q = cur([(s * .19, -.26), (s * .31, -.47), (s * .35, -.18)], True, .3); c.drawPath(q, F('#4A2A2A'))
    q = cur([(-.42, -.06), (-.26, -.30), (0, -.34), (.26, -.30), (.42, -.06), (.24, .16), (0, .34), (-.24, .16)], True, .7); c.drawPath(q, F(LA[1], 1, gl((-.4, -.3), (.3, .3), list(LA), None))); c.save(); c.clipPath(q, doAntiAlias=True); [c.drawPath(cur([(s * .06, .02), (s * .50, -.10), (s * .40, .40), (0, .40)], True, .7), F('#FFF6EC')) for s in (-1, 1)]; c.restore(); c.drawPath(q, S(W))
    for s in (-1, 1): c.save(); c.translate(s * .15, -.06); olho(c, olho_, 0, 0, s, g, 0, 1., .034); c.restore(); sobr(c, s * .15, -.20 + sobr_[0], s, sobr_[1])
    q = el(0, .27, .065, .050); c.drawPath(q, F(TR)); c.drawPath(cur([(-.08, .345), (0, .37), (.08, .345)]), S(.022)); c.restore()
    for s in (-1, 1): q = ret(s * .36 - .09, -.10, s * .36 + .09, .08, .07); c.drawPath(q, F('#4A2A2A')); c.drawPath(q, S(W)); [c.drawLine(s * .36 + d, .0, s * .36 + d, .06, S(.018, '#8A5A50')) for d in (-.03, .03)]
# ---------------------------------------------------------------- cast
def colete_g(cor=('#D8505A', '#B02838', '#7E1826', '#5A0E1A'), camisa='#FBF6EC'):
    """white shirt, open vest"""
    def f(c, w, h, t, k):
        a, b = w; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.3), F(camisa, 1, gl((-b, 0), (b, 0), ['#FFFFFF', camisa, '#C8BCC4'], None))); x = t * .6
        if k: c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.3), F(cor[1], 1, gl((-b, 0), (b, 0), list(cor), None))); return
        for s in (-1, 1): q = pol([(x + s * .10, -.1), (s * b * 1.3, -.1), (s * b * 1.3, h * 1.2), (x + s * .16, h * 1.2), (x + s * .07, .50 * h)]); c.drawPath(q, F(cor[1], 1, gl((-b, 0), (b, 0), list(cor), None))); c.drawPath(q, S(.020)); [c.drawPath(el(x + s * .13, y * h, .016, .016), F('#F2C84A')) for y in (.58, .72, .86)]
        [botao(c, x, y * h, .013, '#A89AA8') for y in (.16, .34, .52, .70)]
    return f
def boina(cor=('#8E8478', '#B8AC9C', '#5E564E')): return lambda c, p: plana(c, p, cor)
def _nuca_h(c, cor, bol=None):
    """scarf or hood seen from behind"""
    o = cur([(-.47, .22), (-.53, -.10), (-.40, -.45), (0, -.58), (.40, -.45), (.53, -.10), (.47, .22), (.36, .44), (.30, .62), (0, .68), (-.30, .62), (-.36, .44)], True, .8); c.drawPath(o, F(cor[0], 1, gl((-.5, -.5), (.5, .4), [cor[1], cor[0], cor[2]], None))); c.save(); c.clipPath(o, doAntiAlias=True); [c.drawPath(cur([(x, .30), (x * 1.15, .66)]), S(.018, cor[2])) for x in (-.2, 0, .2)]; [c.drawPath(el(x, y, .032, .032), F(bol)) for x, y in ((-.3, -.3), (0, -.42), (.3, -.28), (-.15, -.12), (.18, -.08), (-.36, .04), (.36, .08), (0, .14), (-.2, .3), (.2, .32), (0, .46))] if bol else [c.drawPath(cur([(x, -.4), (x * 1.3, 0), (x * .8, .5)]), S(.018, cor[2])) for x in (-.2, 0, .2)]; c.restore(); c.drawPath(o, S(E))
def lenco_h(cor=('#F2C23E', '#FFE48A', '#B8841E'), bol='#E8503A'):
    """headscarf tied under the chin"""
    def f(c, p):
        if p.nuca: _nuca_h(c, cor, bol); return
        x = (p.vira or 0) * .8; q = cur([(-.47, .22), (-.53, -.10), (-.40, -.45), (0, -.58), (.40, -.45), (.53, -.10), (.47, .22), (.24, .46), (x, .50), (-.24, .46), (-.36 + x * .4, .24), (-.40 + x * .5, -.04), (-.28 + x * .6, -.26), (x * .7, -.34), (.28 + x * .6, -.26), (.40 + x * .5, -.04), (.36 + x * .4, .24), (.16 + x, .40), (-.16 + x, .40)], False, .7)
        o = cur([(-.47, .22), (-.53, -.10), (-.40, -.45), (0, -.58), (.40, -.45), (.53, -.10), (.47, .22), (.22, .47), (x, .50), (-.22, .47)], True, .8); i = cur([(-.33 + x * .5, .22), (-.39 + x * .5, -.04), (-.27 + x * .6, -.25), (x * .7, -.32), (.27 + x * .6, -.25), (.39 + x * .5, -.04), (.33 + x * .5, .22), (x * .8, .385)], True, .8); g = skia.Path(o); g.setFillType(skia.PathFillType.kEvenOdd); g.addPath(i); c.drawPath(g, F(cor[0], 1, gl((-.5, -.5), (.5, .4), [cor[1], cor[0], cor[2]], None))); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawPath(el(math.cos(a) * r_, -.04 + math.sin(a) * r_, .030, .030), F(bol)) for a, r_ in [(j * .62 + .2, .46) for j in range(10)] + [(j * .62 + .5, .56) for j in range(10)]]; c.restore(); c.drawPath(o, S(E)); c.drawPath(i, S(E * .7))
        for s in (-1, 1): k = cur([(x, .47), (x + s * .15, .52), (x + s * .12, .66), (x + s * .02, .52)], True, .7); c.drawPath(k, F(cor[0])); c.drawPath(k, S(E * .7))
    return f
def elmo(cor=('#B8C2D0', '#F0F6FF', '#6E7A8E')):
    """raider's pointed helmet with a nose guard"""
    def f(c, p):
        x = (p.vira or 0); tau = math.radians(12 + (p.hp or 0)); q = solido([(.465, .03), (.46, -.08), (.38, -.26), (.20, -.44), (.03, -.58)], tau); c.drawPath(q, F(cor[0], 1, gl((-.45, 0), (.45, 0), [cor[1], cor[0], cor[2]], [0, .45, 1]))); c.drawPath(q, S(E)); c.drawPath(pol(anel(.468, .0, tau, 30, -88, 88), False), S(.105)); c.drawPath(pol(anel(.468, .0, tau, 30, -88, 88), False), S(.065, '#C8923A')); g = pol([(x - .045, .06), (x + .045, .06), (x + .032, .235), (x - .032, .235)]); c.drawPath(g, F(cor[0])); c.drawPath(g, S(E * .7)); c.drawPath(el(0, -.60, .045, .045), F('#C8923A')); c.drawPath(el(0, -.60, .045, .045), S(.022))
    return f
def tunica(cor, cinto='#5A3A24', barra_=None):
    def f(c, w, h, t, k):
        a, b = w; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.3), F(cor[1], 1, gl((-b, 0), (b, 0), list(cor), None))); c.drawLine(-b * 1.3, .56 * h, b * 1.3, .57 * h, S(.095)); c.drawLine(-b * 1.3, .56 * h, b * 1.3, .57 * h, S(.060, cinto)); (c.drawLine(-b * 1.3, .97 * h, b * 1.3, .97 * h, S(.07, barra_)) if barra_ else None); x = t * .6
        if not k: g = pol([(x - .09, -.04), (x + .09, -.04), (x, .16)]); c.drawPath(g, F('#F4E6D0')); c.drawPath(g, S(.016)); c.drawPath(ret(x - .05, .51 * h, x + .05, .62 * h, .01), F('#E8B83E')); c.drawPath(ret(x - .05, .51 * h, x + .05, .62 * h, .01), S(.014))
    return f
def cota(c, w, h, t, k):
    """raider: dark leather with metal rings and a strap"""
    a, b = w; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.3), F('#5A4A7A', 1, gl((-b, 0), (b, 0), ['#8474A8', '#5A4A7A', '#3E3258', '#261E3A'], None))); [c.drawPath(el(x + (.03 if j % 2 else 0), y, .016, .016), F('#B8C2D8', .9)) for j, y in enumerate(np.arange(.03, h * 1.1, .062)) for x in np.arange(-.42, .44, .062)]; c.drawLine(-b * 1.3, .60 * h, b * 1.3, .61 * h, S(.105)); c.drawLine(-b * 1.3, .60 * h, b * 1.3, .61 * h, S(.066, '#8A3A24'))
    if not k: c.drawLine(-a, -.05, b, .55 * h, S(.080)); c.drawLine(-a, -.05, b, .55 * h, S(.048, '#8A3A24')); c.drawPath(ret(-.055, .54 * h, .055, .66 * h, .01), F('#E8B83E')); c.drawPath(ret(-.055, .54 * h, .055, .66 * h, .01), S(.014))
def capuz(cor=('#6E9A5A', '#94C07C', '#48703A')):
    def f(c, p):
        if p.nuca: _nuca_h(c, cor, None); return
        x = (p.vira or 0) * .7; o = cur([(-.40, .40), (-.55, .10), (-.50, -.28), (-.20, -.54), (.12, -.66), (.34, -.44), (.53, -.16), (.54, .12), (.40, .40), (0, .50)], True, .8); i = cur([(-.33 + x * .5, .22), (-.39 + x * .5, -.02), (-.25 + x * .6, -.23), (x * .7, -.29), (.25 + x * .6, -.23), (.39 + x * .5, -.02), (.33 + x * .5, .22), (x * .8, .39)], True, .8); g = skia.Path(o); g.setFillType(skia.PathFillType.kEvenOdd); g.addPath(i); c.drawPath(g, F(cor[0], 1, gl((-.5, -.5), (.5, .4), [cor[1], cor[0], cor[2]], None))); c.drawPath(o, S(E)); c.drawPath(i, S(E * .7))
    return f
def fita_h(cor='#E8432E'):
    def f(c, p): tau = math.radians(12 + (p.hp or 0)); c.drawPath(pol(anel(.462, .0, tau, 30, -88, 88), False), S(.12)); c.drawPath(pol(anel(.462, .0, tau, 30, -88, 88), False), S(.082, cor))
    return f
B.HAT.update(boina_g=boina(), lenco_h=lenco_h(), elmo=elmo(), capuz_v=capuz(), capuz_m=capuz(('#A8693E', '#CC9058', '#6E4224')), fita_v=fita_h(), lenco_b=lenco_h(('#F4EEE4', '#FFFFFF', '#C4B8BC'), '#3E8AC8')); B.YH.update(boina_g=-.300, lenco_h=0., elmo=-.255, capuz_v=0., capuz_m=0., fita_v=-.24, lenco_b=0.)
EL['dono'] = D(EL['velho2'], roupa=colete_g(), chapeu='boina_g', bigode=('#4A3024', 1.30, 'morsa'), cab='#5A3C2C', cab2='#38241A', w=(.265, .345), h=.95)
EL['esposa'] = D(EL['ruiva'], roupa=lambda *a: vestido(*a, cor=('#5CC4C0', '#2E9A98', '#1E7674', '#0E4A4C')), chapeu='lenco_h', cab='#5A3424', cab2='#3A2018', w=(.235, .39), h=1.16)
EL['vizin'] = D(EL['velho1'], roupa=colete_g(('#8AB85A', '#5E9038', '#3E6A24', '#234212'), '#FFE8B8'), chapeu='palheta', bigode=('#C87A3A', 1.05, 'guidao'), cab='#D88A44', cab2='#A05A20', w=(.31, .43), h=.92)
EL['rai'] = D(EL['juiz'], roupa=cota, chapeu='elmo', bigode=('#8A3A1E', 1.15, 'guidao'), cab='#8A3A1E', cab2='#5E2410', w=(.29, .38), h=.95); EL['rai2'] = D(EL['rai'], bigode=None, barba='#3A2A2A', w=(.26, .33), h=.90); EL['rai3'] = D(EL['rai'], bigode=('#E8C060', 1.2, 'morsa'), w=(.31, .42))
EL['ald0'] = D(EL['marrom'], roupa=tunica(('#F2B45A', '#D88A2E', '#B06A1A', '#74420C')), chapeu='capuz_v', h=.95); EL['ald1'] = D(EL['ruiva'], roupa=lambda *a: vestido(*a, cor=('#E88AA0', '#C85A78', '#A03E5C', '#6A2038')), chapeu='lenco_b', h=1.18)
EL['ald2'] = D(EL['velho1'], roupa=tunica(('#7AB4E0', '#4A8AC0', '#306A9A', '#1A4468'), barra_='#F2C84A'), chapeu='fita_v', bigode=('#8A8490', 1.2, 'morsa'), w=(.28, .37), topo=-.262); EL['ald3'] = D(EL['op'], roupa=tunica(('#A8D080', '#78A850', '#567E36', '#345220')), chapeu='capuz_m', w=(.26, .34)); EL['ald4'] = D(EL['xale'], chapeu='lenco_h', roupa=lambda *a: vestido(*a, cor=('#B49AE0', '#8468C0', '#64489C', '#3E2868')), h=1.2)
EL['prof'] = D(EL['ald2'], roupa=tunica(('#B49AE0', '#8468C0', '#64489C', '#3E2868')), barba='#E8E2E8', bigode=None); EL['cri1'] = D(EL['guri'], roupa=tunica(('#FF9A7A', '#E8603E', '#B84022', '#7A2410')), chapeu='fita_v', topo=-.262); EL['cri2'] = D(EL['guri'], roupa=tunica(('#8AD8C0', '#4AB090', '#2E8468', '#185442')), chapeu=None, topo=-.262)
# ---------------------------------------------------------------- hand props
def chama(c, x, y, k=1., dobra=0., q=0, cor=('#FFF6C8', '#FFC83E', '#FF7A2E')):
    """flame at (x, y) growing up; dobra = bend to the right (-1..1.4)"""
    c.save(); c.translate(x, y); c.scale(k, k); f = .05 * math.sin(q * .9) + .03 * math.sin(q * 1.7); b = dobra
    for s, cr in ((1., cor[2]), (.72, cor[1]), (.42, cor[0])): h = -.62 * s * (1 + f) * (1 - .18 * abs(b)); tx = b * .62 * s; g = cur([(-.17 * s, -.02), (-.19 * s + tx * .12, -.20 * s), (tx * .55 - .06 * s, h * .66), (tx, h * (1 - .25 * abs(b))), (tx * .60 + .10 * s, h * .52), (.19 * s + tx * .15, -.18 * s), (.16 * s, -.02), (0, .06 * s)], True, .8); c.drawPath(g, F(cr)); (c.drawPath(g, S(.05)) if s == 1. else None)
    c.restore()
def candeia(lado='D', dobra=lambda q: 0., k=1., quando=lambda q: True, luz_=True, dy=0., halo=.8):
    """brass oil lamp with a handle and an open flame, held in one hand"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); c.save(); c.translate(x, y + dy); c.scale(k, k)
        if luz_: R_ = 1.15 + .05 * math.sin(q * .8); c.drawPath(el(0, -.34, R_, R_), F('#FFC24A', 1, gr((0, -.34), R_, [('#FFE8A0', .60 * halo), ('#FFB23E', .22 * halo), ('#FF9A2E', 0.)], None)))
        c.drawPath(el(.24, .02, .085, .10), S(.095)); c.drawPath(el(.24, .02, .085, .10), S(.045, '#E2AC44')); g = cur([(-.22, .10), (-.24, -.02), (-.12, -.11), (.12, -.11), (.24, -.02), (.22, .10), (0, .14)], True, .8); c.drawPath(g, F('#E2AC44', 1, gl((-.22, 0), (.22, 0), ['#FFE9A0', '#E2AC44', '#94601A'], None))); c.drawPath(g, S(E * .9)); g = ret(-.075, -.18, .075, -.10, .02); c.drawPath(g, F('#B8802A')); c.drawPath(g, S(E * .7)); chama(c, 0, -.19, .62, dobra(q), q); c.restore()
    return f
def marreta(lado='D', ang=lambda q: -40., k=1., quando=lambda q: True):
    """sledgehammer; ang = direction of the handle in degrees (0 = right, -90 = up)"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); c.save(); c.translate(x, y); c.rotate(ang(q)); c.scale(k, k); c.drawLine(-.35, 0, 1.0, 0, S(.125)); c.drawLine(-.35, 0, 1.0, 0, S(.070, '#C8843E')); g = ret(.86, -.32, 1.16, .32, .04); c.drawPath(g, F('#8E9AB0', 1, gl((.86, 0), (1.16, 0), ['#D8E0EC', '#8E9AB0', '#525C72'], None))); c.drawPath(g, S(E * 1.1)); [c.drawLine(.88, y_, 1.14, y_, S(.022, '#525C72')) for y_ in (-.22, .22)]; c.restore()
    return f
def coxa(lado='D', quando=lambda q: True):
    """roast drumstick"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); c.save(); c.translate(x, y); c.rotate(-62); c.drawLine(-.10, 0, .26, 0, S(.125)); c.drawLine(-.10, 0, .26, 0, S(.072, '#FFF6E6')); [(c.drawPath(el(-.12, d, .06, .055), F('#FFF6E6')), c.drawPath(el(-.12, d, .06, .055), S(.024))) for d in (-.04, .04)]; c.drawLine(-.08, 0, .2, 0, S(.072, '#FFF6E6')); g = cur([(.18, -.07), (.40, -.21), (.66, -.18), (.76, .0), (.66, .18), (.40, .21), (.18, .07)], True, .8); c.drawPath(g, F('#C8702E', 1, gl((.4, -.2), (.5, .2), ['#F2A85A', '#C8702E', '#7E3A12'], None))); c.drawPath(g, S(E)); c.drawPath(cur([(.38, -.10), (.50, -.13), (.60, -.09)]), S(.035, '#FFE0B0', .8)); c.restore()
    return f
def pa_c2(lado='D', ang=-30.):
    """plasterer's trowel"""
    def f(c, s, q): x, y = mao_de(s, lado); c.save(); c.translate(x, y); c.rotate(ang + 8 * math.sin(q * .3)); c.drawLine(-.12, 0, .14, 0, S(.12)); c.drawLine(-.12, 0, .14, 0, S(.07, '#C84A2E')); g = pol([(.18, -.15), (.18, .15), (.62, 0)]); c.drawPath(g, F('#C8D2E0', 1, gl((0, -.15), (0, .15), ['#FFFFFF', '#94A0B4'], None))); c.drawPath(g, S(E)); g = el(.40, -.05, .15, .08); c.drawPath(g, F('#F6EBD4')); c.drawPath(g, S(E * .7)); c.restore()
    return f
def escudo(lado='E', cor=('#C8302E', '#F2C84A'), k=1.):
    def f(c, s, q): x, y = mao_de(s, lado); c.save(); c.translate(x, y); c.scale(k, k); g = el(0, 0, .40, .42); c.drawPath(g, F(cor[0], 1, gl((-.4, -.4), (.4, .4), ['#FF7A6A' if cor[0] == '#C8302E' else '#8AB4E8', cor[0], '#5A1218' if cor[0] == '#C8302E' else '#1E3A6A'], None))); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawLine(0, 0, .6 * math.cos(a), .6 * math.sin(a), S(.075, cor[1])) for a in np.arange(4) * math.pi / 2 + .5]; c.restore(); c.drawPath(g, S(.085)); c.drawPath(g, S(.045, '#B8C2D0')); g = el(0, 0, .12, .12); c.drawPath(g, F('#D8E0EC')); c.drawPath(g, S(E * .8)); c.restore()
    return f
def lanca(lado='D', ang=0., comp=1.6):
    def f(c, s, q): x, y = mao_de(s, lado); c.save(); c.translate(x, y); c.rotate(ang + 2 * math.sin(q * .3)); c.drawLine(0, 1.0, 0, -comp, S(.085)); c.drawLine(0, 1.0, 0, -comp, S(.045, '#A8703E')); g = pol([(-.085, -comp + .02), (0, -comp - .34), (.085, -comp + .02), (0, -comp + .10)]); c.drawPath(g, F('#D8E0EC')); c.drawPath(g, S(E * .8)); c.restore()
    return f
def trouxa(lado='D', cor='#E8D0A0'):
    """bundle on the shoulder"""
    def f(c, s, q): x, y = mao_de(s, lado); c.save(); c.translate(x, y - .18); g = cur([(-.30, .12), (-.26, -.18), (0, -.28), (.27, -.18), (.30, .12), (.12, .25), (-.12, .25)], True, .9); c.drawPath(g, F(cor, 1, gl((-.3, -.2), (.3, .2), ['#FFF0D0', cor, '#A88A5A'], None))); c.drawPath(g, S(E)); c.drawPath(cur([(-.10, -.26), (0, -.40), (.10, -.26)]), S(.06)); [c.drawPath(el(a, b, .035, .035), F('#C8503A')) for a, b in ((-.14, -.04), (.12, -.08), (0, .10), (.18, .08), (-.18, .10))]; c.restore()
    return f
# ---------------------------------------------------------------- effects
def _larg(R_, W): return list(np.interp(np.linspace(0, 1, len(R_)), np.linspace(0, 1, len(W)), W))
def sopro(Q, q, P, q0, q1, d=(0, -1, .1), comp=1.6, esp=.35, n=9, cor='#E6F4FF', alfa=.75, vel=.05, seed=0, larg=9.):
    """cold air that streams out of a hole: curved white lines along d (world direction)"""
    if not q0 <= q < q1: return
    r = random.Random(seed); d = np.array(d, float); d /= np.linalg.norm(d); L = []; al = min(1, (q - q0 + 1) / 6., (q1 - q) / 6.); lat = np.array([d[1], -d[0], 0]); lat = lat / (np.linalg.norm(lat) + 1e-6) if np.hypot(d[0], d[1]) > .2 else np.array([1., 0, 0])
    for j in range(n):
        u0 = (r.random() + (q - q0) * vel * r.uniform(.8, 1.2)) % 1.3; a, b = r.uniform(-1, 1), r.uniform(-1, 1); R_ = []
        for i in range(9): u = u0 - .30 + .30 * i / 8.; u = max(0., u); w = np.array(P, float) + d * comp * u + lat * esp * a * (.35 + u) + np.array([0, 0, 1.]) * (esp * b * (.4 + .7 * u) + .06 * math.sin(u * 9 + j)); p, z, f = proj(q, w); R_.append((float(p[0]), float(p[1]))) if z > .25 else None
        if len(R_) > 5: L.append((R_, max(0, 1 - abs(u0 - .55) / .75)))
    Q.pinta(lambda c: [(traco(c, R_, _larg(R_, [larg * .2, larg * 1.8, larg * 1.8, larg * .3]), '#4A5A7A', .35 * k, 20), traco(c, R_, _larg(R_, [larg * .1, larg, larg, larg * .2]), cor, k, 20)) for R_, k in L], alfa=alfa * al)
def pedregulho(Q, q, P, q0, n=26, forca=1., seed=0, cores=('#D8B27E', '#C49A68', '#EACB98', '#A87C50'), dirv=(0, -1.6, .5), dur=36):
    """broken stones that fly out of a wall towards the lens"""
    t = (q - q0) / 30.
    if t < 0 or q - q0 > dur: return
    r = random.Random(seed); L = []
    for j in range(n):
        v = np.array(dirv) * r.uniform(.5, 1.7) + [r.uniform(-1.5, 1.5), 0, r.uniform(-.4, 1.8)]; w = np.array(P, float) + [r.uniform(-.35, .35), 0, r.uniform(-.5, .5)] + v * forca * t * 1.6 + np.array([0, 0, -4.4 * t * t])
        if w[2] < .03: w[2] = .03
        p, z, f = proj(q, w); 
        if z > .35: L.append((z, float(p[0]), float(p[1]), f / z * r.uniform(.03, .10), r.uniform(0, 360) + (q - q0) * r.uniform(-20, 20) * (w[2] > .04), cores[j % 4], j))
    def f_(c):
        for z, x, y, k, a, cr, j in sorted(L, reverse=True): g = random.Random(j); c.save(); c.translate(x, y); c.rotate(a); m = pol([(math.cos(b) * k * g.uniform(.75, 1.15), math.sin(b) * k * g.uniform(.7, 1.0)) for b in np.arange(7) * .897]); c.drawPath(m, F(cr, 1, gl((-k, -k), (k, k), ['#F6E0B8', cr, '#7E5632'], None))); c.drawPath(m, S(max(2.5, k * .16))); c.restore()
    Q.pinta(f_)
def vapor(Q, q, P, tam=.5, n=3, seed=0, alfa=.55):
    """curls of steam over hot food"""
    L = []
    for j in range(n): R_ = [proj(q, (P[0] + (j - (n - 1) / 2) * tam * .30 + .07 * tam * math.sin(u * 7 + q * .13 + j * 2) * (1 + u), P[1], P[2] + tam * u * (1 + .15 * (j % 2)))) for u in np.linspace(0, 1, 10)]; L.append([(float(p[0]), float(p[1])) for p, z, f in R_])
    k = proj(q, P); w = k[2] / k[1] * tam * .055; Q.pinta(lambda c: [traco(c, R_, _larg(R_, [w * .3, w * 1.3, w * 1.1, w * .1]), '#FFFFFF', 1, 24) for R_ in L], alfa=alfa * (.8 + .2 * math.sin(q * .2)))
def icone_x(Q, q, xy, r, q0, q1, fn, corta=9):
    """round white badge on the screen with a drawing, crossed out in red after `corta` frames. fn(c) draws in units of r"""
    if not q0 <= q < q1: return
    k = salta(q - q0, .85, .38, .55) * min(1, (q1 - q) / 5.); u = min(1, max(0, (q - q0 - corta) / 5.))
    def f(c):
        c.save(); c.translate(*xy); c.scale(r * k, r * k); g = el(0, 0, 1, 1); c.drawPath(g, F('#FFFFFF')); c.save(); c.clipPath(g, doAntiAlias=True); fn(c); c.restore(); c.drawPath(g, S(.17)); c.drawPath(g, S(.10, '#E8322E' if u > 0 else '#FFFFFF'))
        if u > 0: c.drawLine(-.68, -.68, -.68 + 1.36 * u, -.68 + 1.36 * u, S(.26)); c.drawLine(-.68, -.68, -.68 + 1.36 * u, -.68 + 1.36 * u, S(.17, '#E8322E'))
        c.restore()
    Q.pinta(f)
def poeira_t(Q, q, P, tam, q0, n=16, seed=0, alfa=.9): poeira(Q, q, P, tam, q0, n, vida=34, cor=('#D8BC94', '#F0DCB8', '#FFF6E2'), seed=seed, alfa=alfa, vz=.6)
