# macieira2d.py : people of the apple farm: the son-in-law with a folded newspaper hat and painter's overalls (also in pajamas), his mother-in-law (bun with knitting needles, purple dress; at night curlers, nightgown, soup pot on the head, frying pan; painted white like a tree), the neighbor (red long johns, or green coat and fur hat); brush, paint can, pan, bark faces, legs in the air, pants that rip
from varas2d import *
from varas2d import _P1
from escada2d import coracao
from rampa2d import cara_p
from macieira_medidas import *
def _pinte(c, g, cor, w=.030, a=None, b=None): c.drawPath(g, F(cor if isinstance(cor, str) else cor[0], 1, gl(a or (-.4, -.4), b or (.4, .4), list(cor), None) if not isinstance(cor, str) else None)); c.drawPath(g, S(w))
# ---------------------------------------------------------------- hats and hair
def jornal_h(c, p):
    """boat folded from a newspaper, with a white paint stain"""
    c.scale(.84, .88); x = (p.vira or 0) * 1.3; g = cur([(-.62, -.10), (-.34, .03), (0, .07), (.34, .03), (.62, -.10), (.47, -.20), (.24, -.28), (0, -.54), (-.24, -.28), (-.47, -.20)], True, .55); c.drawPath(g, F('#F6F0DE', 1, gl((-.5, -.3), (.5, .1), ['#FFFDF2', '#F2EAD2', '#C8BCA8'], None))); c.save(); c.clipPath(g, doAntiAlias=True)
    if not p.nuca: letra_m(c, 'NEWS', x, -.20, .115, '#4A4454', esp=0)
    [c.drawLine(x - .17, y, x + .17, y, S(.016, '#8A8494', .8)) for y in (-.345, -.385)]; [c.drawLine(-.6, y, .6, y + .01, S(.014, '#8A8494', .6)) for y in (-.045, -.005)]; c.restore(); q = cur([(-.60, -.10), (-.34, -.075), (0, -.05), (.34, -.075), (.60, -.10)]); c.drawPath(q, S(.022)); c.drawPath(g, S(E * .9))
B.HAT['jornal_h'] = jornal_h; B.YH['jornal_h'] = -.255
CAB_S = ('#D8CCF0', '#B4A2DC', '#8672B8')
def _bolo_c(c, x, y, r): g = el(x, y, r, r * .86); c.drawPath(g, F(CAB_S[1], 1, gr((x - r * .3, y - r * .4), r * 1.6, list(CAB_S), None))); c.drawPath(g, S(E * .85)); c.drawPath(cur([(x - r * .6, y + r * .1), (x, y - r * .3), (x + r * .6, y + r * .1)]), S(.018, CAB_S[2]))
def coque_s(c, p):
    """lilac bun with two knitting needles"""
    x = -(p.vira or 0) * .5; [(c.drawLine(x - sg * .30, .04, x + sg * .34, -.46, S(.055)), c.drawLine(x - sg * .30, .04, x + sg * .34, -.46, S(.028, '#FFD23E')), c.drawPath(el(x + sg * .34, -.46, .045, .045), F('#F0464E')), c.drawPath(el(x + sg * .34, -.46, .045, .045), S(.020))) for sg in (-1, 1)]; _bolo_c(c, x, -.20, .215)
B.HAT['coque_s'] = coque_s; B.YH['coque_s'] = -.36
def bobes(c, p):
    """pink curlers on lilac hair"""
    x0 = (p.vira or 0) * .9
    for i, a in enumerate((-64, -34, 0, 34, 64)):
        t = math.radians(a); c.save(); c.translate(x0 * .3 + .47 * math.sin(t), .30 - .50 * math.cos(t)); c.rotate(a); g = ret(-.125, -.09, .125, .09, .05); c.drawPath(g, F('#FF7AB0', 1, gl((0, -.09), (0, .09), ['#FFB4D4', '#FF6AA4', '#C83E78'], None))); [c.drawLine(k, -.07, k, .07, S(.014, '#C83E78')) for k in (-.06, 0, .06)]; c.drawPath(g, S(.032)); c.restore()
B.HAT['bobes'] = bobes; B.YH['bobes'] = -.27
def panela_d(c, k=1., q=0):
    """blue soup pot, upside down, with two handles; (0, 0) = middle of its rim"""
    c.save(); c.scale(k, k); [(_pinte(c, cur([(sg * .50, -.30), (sg * .68, -.31), (sg * .68, -.17), (sg * .50, -.18)], False, .6), '#FFFFFF', .001) if False else (c.drawPath(cur([(sg * .50, -.31), (sg * .69, -.30), (sg * .69, -.17), (sg * .50, -.17)], False, .6), S(.095)), c.drawPath(cur([(sg * .50, -.31), (sg * .69, -.30), (sg * .69, -.17), (sg * .50, -.17)], False, .6), S(.045, '#2A4A8E')))) for sg in (-1, 1)]; g = cur([(-.54, .02), (-.53, -.30), (-.47, -.47), (-.30, -.53), (.30, -.53), (.47, -.47), (.53, -.30), (.54, .02), (.30, .06), (-.30, .06)], True, .7); c.drawPath(g, F('#3E7AE0', 1, gl((-.5, 0), (.5, 0), ['#8AC0FF', '#3E7AE0', '#2450A8'], [0, .45, 1]))); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawPath(el(x, y, .030, .022), F('#FFFFFF', .85)) for x, y in ((-.3, -.3), (-.1, -.42), (.14, -.24), (.34, -.38), (-.18, -.14), (.30, -.12))]; c.restore(); c.drawPath(g, S(E)); q_ = cur([(-.58, .02), (-.30, .075), (0, .09), (.30, .075), (.58, .02)]); c.drawPath(q_, S(.085)); c.drawPath(q_, S(.045, '#DCE6F6')); c.restore()
def panela_h(c, p):
    f = getattr(plano, 'pote_dy', None); d = f(p.q) if f else (0., 0.); c.save(); c.translate((p.vira or 0) * .3, d[0]); c.rotate(d[1]); panela_d(c, 1.02); c.restore()
B.HAT['panela_h'] = panela_h; B.YH['panela_h'] = -.155
def touca_n(c, p):
    """striped nightcap with a pompom that hangs to the side"""
    b = .05 * math.sin((p.q or 0) * .2); g = cur([(-.50, .06), (-.42, -.22), (-.10, -.44), (.28, -.42), (.60, -.20 + b), (.74, .10 + b), (.56, .00 + b), (.44, -.06), (.50, .06)], True, .7); c.drawPath(g, F('#4A8AE0', 1, gl((-.5, -.3), (.6, .1), ['#8AC0FF', '#4A8AE0', '#2A58A8'], None))); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawPath(cur([(-.5 + i * .22, .1), (-.34 + i * .22, -.2), (-.05 + i * .20, -.5)]), S(.055, '#F4F6FF', .9)) for i in range(6)]; c.restore(); c.drawPath(g, S(E * .9)); g = ret(-.53, -.01, .53, .11, .05); c.drawPath(g, F('#F4F6FF')); c.drawPath(g, S(E * .8)); g = el(.74, .16 + b, .10, .10); c.drawPath(g, F('#F4F6FF')); c.drawPath(g, S(E * .8))
B.HAT['touca_n'] = touca_n; B.YH['touca_n'] = -.28
def pele_h(c, p):
    """brown fur hat with ear flaps"""
    g = cur([(-.52, .08), (-.55, -.20), (-.34, -.38), (0, -.43), (.34, -.38), (.55, -.20), (.52, .08), (.56, .42), (.42, .46), (.40, .10), (0, .02), (-.40, .10), (-.42, .46), (-.56, .42)], True, .6); c.drawPath(g, F('#8A5A36', 1, gl((-.5, -.4), (.5, .2), ['#B88256', '#8A5A36', '#5E3820'], None))); c.drawPath(g, S(E)); [c.drawLine(x, y, x + .03, y + .07, S(.022, '#5E3820')) for x, y in ((-.4, -.2), (-.22, -.30), (0, -.34), (.2, -.28), (.38, -.18), (-.48, .2), (.47, .2), (-.1, -.14), (.14, -.12))]
B.HAT['pele_h'] = pele_h; B.YH['pele_h'] = -.27
# ---------------------------------------------------------------- clothes
def macacao_b(c, w, h, t, k):
    """white painter's overalls with stains over a teal striped shirt"""
    b = w[1]; x = t * .6; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.2), F('#2EB0A8', 1, gl((-b, 0), (b, 0), ['#7ADAD0', '#2EB0A8', '#1A7A78'], None))); [c.drawLine(-b * 1.3, y, b * 1.3, y + .01, S(.055, '#F2FBF8', .9)) for y in np.arange(.04, .5 * h, .135)]; g = pol([(-b * 1.2, .44 * h), (x - .17, .44 * h), (x - .15, .14 * h), (x + .15, .14 * h), (x + .17, .44 * h), (b * 1.2, .44 * h), (b * 1.2, h * 1.2), (-b * 1.2, h * 1.2)]) if not k else pol([(-b * 1.2, .40 * h), (b * 1.2, .40 * h), (b * 1.2, h * 1.2), (-b * 1.2, h * 1.2)]); c.drawPath(g, F('#F2EFE8', 1, gl((-b, 0), (b, 0), ['#FFFFFF', '#F2EFE8', '#B8B4C8'], None))); c.drawPath(g, S(.022))
    for sg in (-1, 1): c.drawLine(x + sg * .13, .17 * h, x + sg * .19, -.1, S(.072)); c.drawLine(x + sg * .13, .17 * h, x + sg * .19, -.1, S(.044, '#F2EFE8')); (botao(c, x + sg * .12, .19 * h, .022, '#EBC552') if not k else None)
    if not k: c.drawPath(ret(x - .08, .22 * h, x + .08, .36 * h, .02), S(.016, '#A8A4B8'))
    [c.drawPath(el(u, y * h, r, r * .8), F(cr)) for u, y, r, cr in ((-.14, .62, .045, '#7FB4FF'), (.16, .74, .035, '#FF8A5A'), (-.04, .86, .030, '#FFD23E'), (.10, .54, .022, '#7FB4FF'))]
def vest_s(c, w, h, t, k):
    """purple dress with dots, cream apron, pearls"""
    vestido(c, w, h, t, k, ('#C890F0', '#9A56D0', '#7438A4', '#48206C')); a, b = w; x = t * .6; [c.drawPath(el(u + .05 * (i % 2), y * h, .022, .022), F('#F4E0FF', .9)) for i, y in enumerate(np.arange(.12, 1.1, .14)) for u in np.arange(-.42, .45, .16)]
    if k: c.drawLine(-b * 1.2, .46 * h, b * 1.2, .46 * h, S(.07, '#FFF4DC')); return
    g = cur([(x - .17, .44 * h), (x + .17, .44 * h), (x + .25, .7 * h), (x + .24, 1.0 * h), (x - .24, 1.0 * h), (x - .25, .7 * h)], True, .5); c.drawPath(g, F('#FFF4DC')); c.drawPath(g, S(.022)); c.drawLine(-b * 1.2, .44 * h, b * 1.2, .44 * h, S(.075)); c.drawLine(-b * 1.2, .44 * h, b * 1.2, .44 * h, S(.045, '#FFF4DC')); [(c.drawPath(el(x + u, .045 + .085 * (1 - (u / .17) ** 2), .030, .030), F('#FFFFFF')), c.drawPath(el(x + u, .045 + .085 * (1 - (u / .17) ** 2), .030, .030), S(.012))) for u in np.linspace(-.17, .17, 7)]
def camis_s(c, w, h, t, k, nivel=None):
    """pale pink nightgown with small flowers and a lace collar"""
    vestido(c, w, h, t, k, ('#FFE4EE', '#FFC4DA', '#E89ABC', '#A85A80')); a, b = w; x = t * .6
    for i, y in enumerate(np.arange(.24, 1.1, .17)):
        for u in np.arange(-.40, .45, .2): X = u + .08 * (i % 2); [c.drawPath(el(X + .024 * math.cos(a_), y * h + .024 * math.sin(a_), .017, .017), F('#F0527E')) for a_ in np.arange(5) * 1.257]; c.drawPath(el(X, y * h, .014, .014), F('#FFE27A'))
    if not k: [(c.drawPath(el(x + u, .07 + .05 * (1 - (u / .2) ** 2), .045, .040), F('#FFFFFF')), c.drawPath(el(x + u, .07 + .05 * (1 - (u / .2) ** 2), .045, .040), S(.014))) for u in np.linspace(-.2, .2, 6)]
def camis_b(c, w, h, t, k):
    """the nightgown while it is painted white from below (plano.tinta_S(q) = 0 hem .. 1 neck)"""
    camis_s(c, w, h, t, k); n = plano.tinta_S(CTX.get('q', 0)); b = w[1]; y = 1.1 * h * (1 - n); q_ = pol([(-b * 1.3, h * 1.35), (-b * 1.3, y)] + [(u, y + .035 * math.sin(u * 21) + .02 * math.sin(u * 47)) for u in np.linspace(-b * 1.3, b * 1.3, 22)] + [(b * 1.3, h * 1.35)]); c.drawPath(q_, F('#FDFCF8', 1, gl((-b, 0), (b, 0), ['#FFFFFF', '#F8F6F4', '#C6C4DA'], None))); c.drawPath(q_, S(.018, '#8A86A0'))
def _vest2(c, w, h, t, k): vestido(c, w, h, t, k, ('#FFE4EE', '#FFC4DA', '#E89ABC', '#A85A80'))
def pijama_g(c, w, h, t, k):
    b = w[1]; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.2), F('#8AB8F4', 1, gl((-b, 0), (b, 0), ['#C4DEFF', '#8AB8F4', '#5680C4'], None))); [c.drawLine(u, -.2, u * 1.06, h * 1.2, S(.036, '#F4F8FF', .9)) for u in np.arange(-.45, .5, .115)]; x = t * .6
    if not k: c.drawLine(x, 0, x, h, S(.018)); [botao(c, x + .035, y * h, .020, '#FFFFFF') for y in (.2, .42, .64, .86)]
def ceroula(c, w, h, t, k):
    """red long johns with buttons (and a flap behind)"""
    b = w[1]; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.2), F('#E8343E', 1, gl((-b, 0), (b, 0), ['#FF7A72', '#E8343E', '#A81C2C'], None))); x = t * .6
    if k: g = ret(-.20, .66 * h, .20, .98 * h, .03); c.drawPath(g, S(.022, '#8A1422')); [botao(c, u, .69 * h, .022, '#FFFFFF') for u in (-.17, .17)]; return
    c.drawLine(x, 0, x, .85 * h, S(.018, '#8A1422')); [botao(c, x + .04, y * h, .024, '#FFFFFF') for y in (.14, .32, .50, .68)]
def casaco_v(c, w, h, t, k): simples(c, w, h, t, k, ('#7ACB6E', '#3E9A48', '#2C7838', '#174A20'), cinto='#6A3E22', botoes='#FFDF7A', bolso=True)
# ---------------------------------------------------------------- the cast
EL['genro'] = D(EL['vinc'], roupa=macacao_b, chapeu='jornal_h', bigode=None, topo=-.24, cab='#7A4626', cab2='#4E2A14', w=(.215, .275), h=1.06, manga='#2EB0A8', calca='#EAE7E2', perna=.105)
EL['genro_n'] = D(EL['genro'], roupa=pijama_g, chapeu='touca_n', manga='#8AB8F4', calca='#8AB8F4')
EL['sogra'] = D(EL['xale'], roupa=vest_s, chapeu='coque_s', topo=-.235, cab=CAB_S[1], cab2=CAB_S[2], w=(.285, .47), h=1.10, manga='#9A56D0')
EL['sogra_n'] = D(EL['sogra'], roupa=camis_s, chapeu='bobes', manga='#FFC4DA'); EL['sogra_p'] = D(EL['sogra_n'], chapeu='panela_h'); EL['sogra_b'] = D(EL['sogra_n'], roupa=camis_b)
EL['viz_n'] = D(EL['barba'], roupa=ceroula, chapeu='touca_n', cab='#3E2A22', cab2='#241610', barba='#4A3026', barbat=['#7A5440', '#4A3026', '#2C1A12'], w=(.33, .44), h=.96, manga='#E8343E', calca='#E8343E', perna=.14)
EL['viz_d'] = D(EL['viz_n'], roupa=casaco_v, chapeu='pele_h', manga='#3E9A48', calca='#5A6AA8')
OCU = oculos_l(cor='#E8303E')
genro = _P1('genro', .62, 3); genro_n = _P1('genro_n', .62, 3); sogra = _P1('sogra', .62, 6, (OCU,)); sogra_n = _P1('sogra_n', .62, 6, (OCU,)); sogra_p = _P1('sogra_p', .62, 6, (OCU,)); sogra_b = _P1('sogra_b', .62, 6, (OCU,)); viz_n = _P1('viz_n', .64, 8); viz_d = _P1('viz_d', .64, 8)
# ---------------------------------------------------------------- things in the hands
def broxa(c, x, y, ang=0., k=1., tinta=True):
    """wide wall brush, bristles point along -y before turning; (x, y) = hand"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); g = cur([(-.05, .20), (.05, .20), (.055, -.10), (.12, -.20), (-.12, -.20), (-.055, -.10)], True, .5); _pinte(c, g, ('#FFC06A', '#E0923A', '#A85E1E'), .030); g = ret(-.18, -.33, .18, -.19, .02); _pinte(c, g, ('#E8EEF6', '#AEB8C8', '#7A8498'), .030); g = cur([(-.17, -.33), (-.19, -.50), (-.12, -.60), (0, -.575), (.12, -.61), (.19, -.50), (.17, -.33)], True, .4); _pinte(c, g, ('#FFFFFF', '#F8F6F2', '#CFCDE0') if tinta else ('#E8C88A', '#C89A5A', '#8A6230'), .032); [c.drawLine(u, -.36, u * 1.05, -.52, S(.012, '#B4B2C8')) for u in (-.09, 0, .09)]; c.restore()
def _mao_(c, P, k=1.): g = el(float(P[0]), float(P[1]), .088 * k, .080 * k); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.032))
def mao_broxa(lado='E', ang=lambda q: -70., quando=lambda q: True, k=1.):
    def f(c, s, q):
        if not quando(q) or s.p.nuca: return
        P = mao_de(s, lado); broxa(c, P[0], P[1], ang(q), k); _mao_(c, P)
    return f
def lata2(c, x, y, k=1.):
    """paint can hanging from its wire handle at (x, y)"""
    c.save(); c.translate(x, y); c.scale(k, k); a = cur([(-.22, .26), (-.16, .04), (0, -.02), (.16, .04), (.22, .26)]); c.drawPath(a, S(.045)); c.drawPath(a, S(.020, '#C8D2E2')); g = ret(-.23, .22, .23, .72, .03); _pinte(c, g, ('#F2F6FC', '#B4BED0', '#7A849A'), .036, (-.23, 0), (.23, 0)); g = ret(-.16, .34, .16, .63, .02); c.drawPath(g, F('#2A7AC8')); c.drawPath(g, S(.018)); g = pol([(-.09, .58), (-.09, .48), (0, .39), (.09, .48), (.09, .58)]); c.drawPath(g, F('#FFFFFF')); g = el(0, .22, .23, .060); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.034)); [(c.drawLine(u, .23, u, .23 + l, S(.058)), c.drawLine(u, .22, u, .23 + l, S(.034, '#FFFFFF'))) for u, l in ((-.14, .10), (.06, .06), (.17, .13))]; c.restore()
def mao_lata(lado='D', quando=lambda q: True, k=1.05): return lambda c, s, q: (lata2(c, *mao_de(s, lado), k), _mao_(c, mao_de(s, lado))) if quando(q) and not s.p.nuca else None
def frig(c, x, y, ang=0., k=1.):
    """black frying pan, (x, y) = hand, pan along -y before turning"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); c.drawLine(0, .16, 0, -.34, S(.125)); c.drawLine(0, .14, 0, -.34, S(.072, '#E8403A')); g = el(0, -.66, .36, .36); c.drawPath(g, F('#4A4A5E', 1, gr((-.1, -.76), .5, ['#7A7C94', '#4A4A5E', '#2C2A3A'], None))); c.drawPath(g, S(E)); c.drawPath(el(0, -.66, .27, .27), S(.022, '#8A8CA4')); c.drawPath(cur([(-.22, -.72), (-.16, -.84), (-.04, -.90)]), S(.034, '#FFFFFF', .75)); c.restore()
def mao_frig(lado='D', ang=lambda q: 12., quando=lambda q: True, k=1.): return lambda c, s, q: (frig(c, *mao_de(s, lado), ang(q), k), _mao_(c, mao_de(s, lado))) if quando(q) else None
def cachecol(cor=('#FF8A7A', '#E8343E', '#A81C2C')):
    """red scarf"""
    def f(c, s, q):
        if s.p.nuca: return
        b = .04 * math.sin(q * .15); g = cur([(-.34, .44), (0, .56), (.34, .44), (.36, .60), (0, .72), (-.36, .60)], True, .7); g2 = cur([(.14, .62), (.30, .60), (.36 + b, 1.02), (.20 + b, 1.05)], True, .4); _pinte(c, g2, cor, .034); [c.drawLine(.18 + b * .6, y, .33 + b * .6, y - .01, S(.030, '#FFF2DC')) for y in (.80, .92)]; _pinte(c, g, cor, .038)
    return f
def farpas(Q, q, P, q0, n=22, seed=0, vida=34):
    """splinters of wood that fly out of a bursting trunk"""
    t = (q - q0) / 30.
    if not 0 <= t < vida / 30.: return
    r = random.Random(seed); L = []
    for j in range(n): a = r.uniform(.1, 3.04); v = r.uniform(1.4, 4.2); w = np.array(P, float) + [math.cos(a) * v * t, -r.uniform(.2, 1.6) * t, math.sin(a) * v * .9 * t - 4.6 * t * t + r.uniform(-.3, .3)]; p, z, f = proj(q, w); (w[2] > 0 and z > .4) and L.append((p, f / z * r.uniform(.035, .10), r.uniform(0, 360) + q * r.uniform(-30, 30), r.choice(('#FFD08A', '#E89A4A', '#6A3E2A', '#F4B868'))))
    Q.pinta(lambda c: [(c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(a), (lambda g: (c.drawPath(g, F(cr)), c.drawPath(g, S(max(2., k * .22)))))(pol([(-k, -k * .18), (k * .9, -k * .26), (k * 1.1, k * .05), (-k * .8, k * .28)])), c.restore()) for p, k, a, cr in L])
def neve_cai(Q, q, P, q0, n=10, seed=0, tam=.10, esp=.9, vida=34):
    """lumps of snow that drop from a tree"""
    t = (q - q0) / 30.
    if not 0 <= t < vida / 30.: return
    r = random.Random(seed + q0); L = []
    for j in range(n): d = r.uniform(0, .25); u = max(0, t - d); w = np.array(P, float) + [r.uniform(-1, 1) * esp, r.uniform(-.5, .5) * esp, r.uniform(-.3, .3) - 4.4 * u * u]; p, z, f = proj(q, w); w[2] > .05 and z > .4 and L.append((p, f / z * tam * r.uniform(.4, 1.1)))
    Q.pinta(lambda c: [(c.drawPath(el(float(p[0]), float(p[1]), k, k * .86), F('#F4F8FF')), c.drawPath(el(float(p[0]), float(p[1]), k, k * .86), S(max(1.5, k * .13), '#7E8AC4'))) for p, k in L])
def pernas_s(c, t, chin=0.):
    """two bare legs in the air with fluffy pink slippers, hem of a nightgown below"""
    for sg, x in ((-1, -.20), (1, .20)):
        a = 9 * math.sin(t * 15 + sg * 1.4) + sg * 7; c.save(); c.translate(x, .1); c.rotate(a); g = ret(-.085, -.78, .085, .2, .06); _pinte(c, g, ('#FFFDFB', '#FBF3F2', '#DCCFE0'), .036); c.translate(0, -.80)
        for u, y, r in ((-.02, 0, .15), (.10 * sg, -.05, .14), (.20 * sg, -.04, .12)): g = el(u, y, r, r * .82); c.drawPath(g, S(.060))
        for u, y, r in ((-.02, 0, .15), (.10 * sg, -.05, .14), (.20 * sg, -.04, .12)): g = el(u, y, r, r * .82); c.drawPath(g, F('#FF7AB0', 1, gr((u - .04, y - .05), r * 1.5, ['#FFB4D4', '#FF7AB0', '#D8508A'], None)))
        c.restore()
    g = cur([(-.52, .25), (-.44, -.12), (-.24, .00), (-.06, -.14), (.12, .00), (.30, -.13), (.46, -.02), (.54, .25)], True, .6); _pinte(c, g, ('#FFE4EE', '#FFC4DA', '#E89ABC'), .040)
def oculos_sol(c, r, dy=0.):
    """black sunglasses on a bark face of radius r"""
    c.save(); c.scale(r, r); c.translate(0, dy)
    for sg in (-1, 1): g = ret(sg * .36 - .30, -.34, sg * .36 + .30, .06, .12); c.drawPath(g, F('#1E1A2A')); c.drawPath(g, S(.07)); c.drawLine(sg * .36 - .14, -.24, sg * .36 - .02, -.24, S(.06, '#FFFFFF', .8))
    c.drawLine(-.10, -.22, .10, -.22, S(.10)); c.restore()
def cara_t(Q, q, P, r_, tipo, oculos=None, abre=0., gira=0., treme=0., g=(0, 0)):
    """face on a trunk; abre > 0 = the two halves of the face move apart (pixels), gira = their turn in degrees"""
    p, z, f = proj(q, P); r = f / z * r_; x, y = float(p[0]) + treme * math.sin(q * 2.7), float(p[1])
    def fn(c):
        for sg in ((-1, 1) if abre else (0,)): c.save(); c.translate(x + sg * abre, y); c.rotate(sg * gira); sg and c.clipRect(skia.Rect.MakeLTRB(-r * 2 if sg < 0 else 0, -r * 2, 0 if sg < 0 else r * 2, r * 2)); c.drawPath(el(0, 0, r * 1.05, r * 1.15), F('#FFE8CC', 1, gr((0, 0), r * 1.15, [('#FFF0DC', .62), ('#FFE8CC', .40), ('#FFE0B8', 0.)], [0, .55, 1]))); c.restore()
        for sg in ((-1, 1) if abre else (0,)):
            c.save(); c.translate(x + sg * abre, y); c.rotate(sg * gira)
            if sg: c.clipRect(skia.Rect.MakeLTRB(-r * 2 if sg < 0 else 0, -r * 2, 0 if sg < 0 else r * 2, r * 2))
            cara_p(c, r, tipo, g, q, 5); oculos is not None and oculos_sol(c, r, oculos); c.restore()
    Q.pinta(fn)
def traseiro(c, q, rasga=0., seg=0.):
    """somebody in blue pants who bends over, seen from behind; rasga = 0..1 how far the seam is open (heart boxers under it)"""
    for sg in (-1, 1): g = cur([(sg * .08, -1.0), (sg * .60, -1.05), (sg * .56, -.5), (sg * .50, -.02), (sg * .16, -.02), (sg * .12, -.5)], True, .45); _pinte(c, g, ('#8A9CE0', '#5A6AB8', '#3A4686'), E, (-.6, 0), (.6, 0)); g = cur([(sg * .08, .04), (sg * .10, -.10), (sg * .54, -.10), (sg * .64, .04)], True, .5); _pinte(c, g, ('#9A6A46', '#6A4028', '#40241A'), E)
    g = cur([(-.70, -1.34), (-.52, -1.72), (0, -1.84), (.52, -1.72), (.70, -1.34), (.58, -.98), (.14, -.90), (0, -1.0), (-.14, -.90), (-.58, -.98)], True, .8); _pinte(c, g, ('#9AACF0', '#5A6AB8', '#3A4686'), E * 1.1, (-.6, -1.8), (.5, -1.)); [(c.drawPath(ret(sg * .36 - .13, -1.56, sg * .36 + .13, -1.28, .02), S(.022, '#3A4686'))) for sg in (-1, 1)]
    if rasga > .02:
        w = .30 * rasga; n = 11; Y = np.linspace(-1.74, -.98, n); L_ = [(-w * math.sin(math.pi * i / (n - 1)) ** .7 - (.035 if i % 2 else -.01) * rasga, y) for i, y in enumerate(Y)]; R_ = [(w * math.sin(math.pi * i / (n - 1)) ** .7 + (.035 if i % 2 == 0 else -.01) * rasga, y) for i, y in enumerate(Y)]; g = pol(L_ + R_[::-1]); c.drawPath(g, F('#FFFFFF')); c.save(); c.clipPath(g, doAntiAlias=True); [coracao(c, x, y, .072) for x, y in ((-.12, -1.52), (.13, -1.60), (.02, -1.34), (-.18, -1.24), (.20, -1.30), (.04, -1.12))]; c.restore(); c.drawPath(g, S(.046))
    else: c.drawPath(cur([(0, -1.82), (.02, -1.4), (0, -1.0)]), S(.026, '#3A4686'))
    g = cur([(-.56, -1.66), (-.40, -2.0), (0, -2.10), (.40, -2.0), (.56, -1.66), (.30, -1.78), (0, -1.82), (-.30, -1.78)], True, .7); _pinte(c, g, ('#7ACB6E', '#3E9A48', '#2C7838'), E)
def graveto(c, x, y, ang): c.save(); c.translate(x, y); c.rotate(ang); [(c.drawLine(*a, S(.060)), c.drawLine(*a, S(.030, '#9A6A48'))) for a in ((0, .05, 0, -.42), (0, -.18, .14, -.34), (0, -.26, -.12, -.40))]; c.restore()
