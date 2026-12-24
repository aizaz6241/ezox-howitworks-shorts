# lixeira2d.py : theme park people (dad with a propeller cap, janitor, princess, man in a dragon suit, pirate with a hook, cowboy, astronaut); car keys, soda cup, trash bag, soup bowl, scissors, hobby horse, dug hole and water jet
from elevador2d import *
from moeda2d import *
from lixeira_medidas import *
# ---------------------------------------------------------------- cast
def camisa_h(c, w, h, t, k):
    """hawaiian shirt with white flowers, camera on a strap"""
    simples(c, w, h, t, k, ('#5AD0E0', '#1FA6C0', '#167E96', '#0C4A5A'), botoes=None, bolso=False); r = random.Random(5)
    for i in range(9):
        X, Y = -w[1] + .10 + (i % 3) * w[1] * .85, (.10 + .32 * (i // 3)) * h + .06 * (i % 2); c.save(); c.translate(X, Y); c.rotate(i * 40); [c.drawPath(el(.042 * math.cos(a), .042 * math.sin(a), .032, .032), F('#FFFFFF' if i % 2 else '#FFD65A')) for a in np.arange(5) * 1.2566]; c.drawPath(el(0, 0, .020, .020), F('#F0506A')); c.restore()
    x = t * .6
    if k: return
    g = pol([(x - .10, -.06), (x + .10, -.06), (x, .15)]); c.drawPath(g, F('#FDF6F0')); c.drawPath(g, S(.016)); c.drawLine(x, .15, x, h * 1.1, S(.014, '#0C4A5A')); c.drawPath(cur([(-w[0] * .8, -.02), (x - .06, .42 * h), (x + .02, .46 * h)]), S(.035, '#3A2B33')); c.drawPath(cur([(w[0] * .8, -.02), (x + .12, .42 * h), (x + .02, .46 * h)]), S(.035, '#3A2B33'))
def helice(c, p):
    """propeller cap: four colours, blades that turn"""
    tau = math.radians(12 + (p.hp or 0)); q = solido([(.452, .03), (.45, -.08), (.39, -.22), (.24, -.31), (.03, -.345)], tau); C = ['#F0453A', '#FFC83E', '#3E8AE8', '#4CB86A']; c.save(); c.clipPath(q, doAntiAlias=True); x0 = (p.vira or 0) * .8; X = [-.6, -.24 + x0, x0, .24 + x0, .6]
    top = float(q.getBounds().top()); c.drawPath(q, F('#F0453A')); [c.drawPath(pol([(X[i], .3), (x0 * .4, top - .02), (X[i + 1], .3)]), F(C[i])) for i in (1, 2)]; c.drawPath(pol([(X[3], .3), (x0 * .4, top - .02), (.7, top - .02), (.7, .3)]), F(C[3]))
    c.drawRect(skia.Rect.MakeLTRB(-.6, -.7, .6, .3), F('#FFFFFF', 1, gl((-.45, 0), (.45, 0), [('#FFFFFF', .35), ('#FFFFFF', 0.), ('#3A1040', .30)], [0, .45, 1]))); c.restore(); c.drawPath(q, S(E)); [c.drawPath(cur([(x0 * .4, top + .01), (u * .95 + x0 * .6, top * .45), (u + x0, .05)]), S(.016)) for u in (-.23, 0, .23)]
    c.drawPath(pol(anel(.455, .035, tau, 30, -88, 88), False), S(.085)); c.drawPath(pol(anel(.455, .035, tau, 30, -88, 88), False), S(.052, '#FFC83E')); y = top - .08; c.drawLine(x0 * .4, top, x0 * .4, y, S(.05)); g = (p.q or 0) * 1.1; k = math.cos(g)
    for s in (-1, 1): e_ = cur([(x0 * .4, y - .02), (x0 * .4 + s * .20 * k, y - .055 * math.sin(g) - .05), (x0 * .4 + s * .32 * k, y - .02), (x0 * .4 + s * .20 * k, y + .02)], True, .8); c.drawPath(e_, F('#F0453A' if s > 0 else '#3E8AE8')); c.drawPath(e_, S(.026))
    c.drawPath(el(x0 * .4, y - .01, .040, .040), F('#FFC83E')); c.drawPath(el(x0 * .4, y - .01, .040, .040), S(.020))
def macacao_z(c, w, h, t, k):
    """janitor: grey-blue uniform, orange safety straps"""
    simples(c, w, h, t, k, ('#9AB4D8', '#6A88B8', '#4E6A98', '#2A3E62'), botoes='#FFE08A', bolso=True); [(c.drawLine(-w[1] * 1.3, y * h, w[1] * 1.3, (y + .01) * h, S(.085, '#2A3E62')), c.drawLine(-w[1] * 1.3, y * h, w[1] * 1.3, (y + .01) * h, S(.060, '#FFB03E'))) for y in (.62,)]
def boina_z(c, p): plana(c, p, ('#4E6A98', '#7A98C8', '#2A3E62'))
def coroa_p(c, p):
    x = (p.vira or 0) * .5; q = pol([(x - .26, .02), (x - .30, -.17), (x - .15, -.06), (x, -.27), (x + .15, -.06), (x + .30, -.17), (x + .26, .02)]); c.drawPath(q, F('#FFC83E', 1, gl((-.3, 0), (.3, 0), ['#FFF0A0', '#FFC83E', '#D8901A'], None))); c.drawPath(q, S(E * .85)); [(c.drawPath(el(x + a, b, .032, .036), F(cr)), c.drawPath(el(x + a, b, .032, .036), S(.014))) for a, b, cr in ((0, -.09, '#F0506A'), (-.15, -.03, '#4AA8E8'), (.15, -.03, '#4AA8E8'))]
def lenco_p(c, p):
    """red bandana with dots and a knot"""
    tau = math.radians(12 + (p.hp or 0)); q = solido([(.46, .05), (.455, -.08), (.39, -.22), (.22, -.31), (.02, -.33)], tau); s = 1; [(c.drawPath(g, F('#C8202E')), c.drawPath(g, S(E * .8))) for g in (cur([(.40, .0), (.62, .02), (.70, .16), (.52, .10)], True, .7), cur([(.40, .02), (.58, .14), (.56, .32), (.44, .16)], True, .7))]; c.drawPath(q, F('#E23A40', 1, gl((-.45, 0), (.45, 0), ['#FF7A74', '#E23A40', '#A81E2A'], None))); c.save(); c.clipPath(q, doAntiAlias=True); [c.drawPath(el(x + (p.vira or 0) * .8, y, .034, .030), F('#FFFFFF')) for x, y in ((-.30, -.06), (-.10, -.02), (.12, -.05), (.32, -.02), (-.20, -.18), (.02, -.17), (.22, -.19), (0, -.29))]; c.restore(); c.drawPath(q, S(E))
def chapeu_c(c, p): redondo(c, p, ('#B8783E', '#DCA464', '#7E4E24'), faixa='#5A2A18', ab=.70, cp=.36, h=.34, curl=.15)
B.HAT.update(helice=helice, boina_z=boina_z, coroa_p=coroa_p, lenco_p=lenco_p, chapeu_c=chapeu_c); B.YH.update(helice=-.27, boina_z=-.300, coroa_p=-.40, lenco_p=-.27, chapeu_c=-.33)
def roupa_d(c, w, h, t, k):
    """dragon suit: green plush with a cream belly"""
    c.drawPath(ret(-w[1] * 1.4, -.4, w[1] * 1.4, h * 1.3), F('#46B868', 1, gl((-w[1], 0), (w[1], 0), ['#7ADC94', '#46B868', '#2F9A52', '#1E6E3A'], None)))
    if k: [c.drawPath(pol([(-.09, y), (.09, y), (0, y - .17)]), F('#FF5AA0')) for y in np.arange(.15, 1.2, .24)]; return
    x = t * .8; g = el(x, .62 * h, w[1] * .66, .50 * h); c.drawPath(g, F('#FFEDB4', 1, gl((x - .2, 0), (x + .25, 0), ['#FFF8DC', '#FFEDB4', '#E8C880'], None))); c.drawPath(g, S(.018)); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawPath(cur([(x - .4, y * h), (x, (y + .05) * h), (x + .4, y * h)]), S(.016, '#D8A84E')) for y in (.36, .52, .68, .84)]; c.restore()
def colete_c(c, w, h, t, k):
    """cowboy: plaid shirt, brown fringed vest, red neckerchief, sheriff star, big buckle"""
    xadrez(c, w, h, t, k); x = t * .6
    for s in (-1, 1): g = pol([(x + s * .07, -.1), (s * w[1] * 1.3, -.1), (s * w[1] * 1.3, .80 * h), (x + s * .12, .74 * h)]) if not k else ret(-w[1] * 1.3, -.1, w[1] * 1.3, .78 * h); c.drawPath(g, F('#A8683A', 1, gl((-w[1], 0), (w[1], 0), ['#D09058', '#A8683A', '#74421E'], None))); c.drawPath(g, S(.018)); [c.drawLine(s * (.10 + .045 * i), .77 * h, s * (.10 + .045 * i), .86 * h, S(.018, '#74421E')) for i in range(6)]
    c.drawLine(-w[1] * 1.3, .93 * h, w[1] * 1.3, .93 * h, S(.09, '#4A2A1A'))
    if k: return
    g = ret(x - .08, .88 * h, x + .08, .98 * h, .02); c.drawPath(g, F('#FFC83E')); c.drawPath(g, S(.016)); g = pol([(x - .17, -.04), (x + .17, -.04), (x, .20)]); c.drawPath(g, F('#E23A40')); c.drawPath(g, S(.016)); g = pol([(x + .19 + (.085 if j % 2 == 0 else .036) * math.sin(j * .628), .34 * h - (.085 if j % 2 == 0 else .036) * math.cos(j * .628)) for j in range(10)]); c.drawPath(g, F('#FFC83E')); c.drawPath(g, S(.014))
def roupa_a(c, w, h, t, k):
    """astronaut suit"""
    c.drawPath(ret(-w[1] * 1.4, -.4, w[1] * 1.4, h * 1.3), F('#F4F6FA', 1, gl((-w[1], 0), (w[1], 0), ['#FFFFFF', '#EEF1F7', '#BCC4D6'], None))); [c.drawLine(-w[1] * 1.3, y * h, w[1] * 1.3, y * h, S(.05, '#FF8A3E')) for y in (.86,)]; x = t * .6
    if k: return
    g = ret(x - .16, .26 * h, x + .16, .58 * h, .03); c.drawPath(g, F('#8A98B4')); c.drawPath(g, S(.018)); [c.drawPath(el(x + a, .36 * h, .030, .030), F(cr)) for a, cr in ((-.09, '#F0506A'), (0, '#FFC83E'), (.09, '#4CB86A'))]; c.drawLine(x - .10, .48 * h, x + .10, .48 * h, S(.03, '#D8E0EE'))
EL['turi'] = D(EL['vinc'], roupa=camisa_h, chapeu='helice', bigode=None, topo=-.262, cab='#C87A3A', cab2='#8A4C1E', w=(.265, .355), h=.95, cabk=.5, calca='#D8A868')
EL['zel'] = D(EL['velho1'], roupa=macacao_z, chapeu='boina_z', bigode=('#B8B4C0', 1.2, 'morsa'), cab='#B8B4C0', cab2='#86808E', w=(.26, .36), h=.95)
EL['prin'] = D(EL['moderna'], roupa=lambda *a: vestido(*a, cor=('#FFC0E0', '#F58AC0', '#D0609A', '#8A2E60')), chapeu='coroa_p', cab='#F2C04A', cab2='#B8862A', topo=-.262, cabk=.9, h=1.10, w=(.215, .37))
EL['drag'] = D(EL['vinc'], roupa=roupa_d, chapeu=None, bigode=None, topo=None, cab=None, cab2=None, w=(.30, .44), h=.96, manga='#46B868', calca='#3AA85A', perna=.13)
EL['pira'] = D(EL['velho2'], roupa=lambda c, w, h, t, k: (_list_p(c, w, h), c.drawLine(-w[1] * 1.3, .88 * h, w[1] * 1.3, .88 * h, S(.12, '#6A3A1E')), None if k else (c.drawPath(ret(t * .6 - .08, .88 * h - .06, t * .6 + .08, .88 * h + .06, .02), F('#FFC83E')), c.drawPath(ret(t * .6 - .08, .88 * h - .06, t * .6 + .08, .88 * h + .06, .02), S(.018)))), chapeu='lenco_p', bigode=None, cab='#E8702A', cab2='#B04A12', w=(.29, .40), h=.96, calca='#4A3A6A')
def _list_p(c, w, h): c.drawPath(ret(-w[1] * 1.3, -.35, w[1] * 1.3, h * 1.3), F('#FFFFFF')); [c.drawLine(-w[1] * 1.4, y, w[1] * 1.4, y + .01, S(.085, '#2E62B8')) for y in np.arange(.02, h * 1.2, .18)]; c.drawRect(skia.Rect.MakeLTRB(-w[1] * 1.3, -.35, w[1] * 1.3, h * 1.3), F('#3A1040', 1, gl((-w[1], 0), (w[1], 0), [('#FFFFFF', .15), ('#3A1040', 0.), ('#3A1040', .25)], None)))
EL['cowb'] = D(EL['velho1'], roupa=colete_c, chapeu='chapeu_c', bigode=('#8A4E22', 1.3, 'guidao'), cab='#8A4E22', cab2='#5A3014', w=(.25, .32), h=.98, calca='#3A5A9A')
EL['astr'] = D(EL['vinc'], roupa=roupa_a, chapeu=None, bigode=None, topo=-.262, cab='#3A2622', cab2='#241614', w=(.30, .40), h=.95, manga='#EEF1F7', calca='#DDE2EC', perna=.13)
# ---------------------------------------------------------------- worn on the head
def capuz_t(juba=1., rabo=True):
    """back of the dragon hood: big green head, horns, pink mane (juba 1 = wild, 0 = cut short), tail"""
    J_ = juba if callable(juba) else (lambda q: juba)
    def f(c, s, q):
        p = s.p; x = -(p.vira or 0) * .3; j = J_(q)
        if rabo: g = cur([(.10, 1.35), (.55, 1.62 + .05 * math.sin(q * .15)), (.95, 1.40 + .10 * math.sin(q * .15)), (1.12, 1.05 + .12 * math.sin(q * .15)), (.98, 1.52 + .08 * math.sin(q * .15)), (.60, 1.86), (.10, 1.72)], True, .7); c.drawPath(g, F('#46B868', 1, gl((0, 1.2), (0, 1.9), ['#6AD488', '#2F9A52'], None))); c.drawPath(g, S(E))
        c.save(); c.rotate(p.ang or 0); r = random.Random(3)
        for i in range(15): a = -2.95 + 2.75 * i / 14; k = .60 + (.34 + .16 * r.random()) * j + .10; b = .05 * math.sin(q * .2 + i) * j; w = .13; P_ = [(x + math.cos(a - w) * .50, math.sin(a - w) * .52 - .08), (x + math.cos(a + b) * k, math.sin(a + b) * k * 1.12 - .08), (x + math.cos(a + w) * .50, math.sin(a + w) * .52 - .08)]; g = cur(P_, True, .5); c.drawPath(g, F(('#FF5AA0', '#FF7AB4', '#F03E8C')[i % 3])); c.drawPath(g, S(.036))
        for sg in (-1, 1): g = cur([(x + sg * .26, -.50), (x + sg * .40, -.86), (x + sg * .62, -1.02), (x + sg * .56, -.76), (x + sg * .46, -.44)], True, .6); c.drawPath(g, F('#FFC83E', 1, gl((0, -1.), (0, -.4), ['#FFF0A0', '#F0A02E'], None))); c.drawPath(g, S(E * .9))
        g = cur([(x - .60, .06), (x - .54, -.36), (x - .30, -.62), (x, -.70), (x + .30, -.62), (x + .54, -.36), (x + .60, .06), (x + .46, .44), (x, .58), (x - .46, .44)], True, .9); c.drawPath(g, F('#46B868', 1, gl((-.6, 0), (.6, 0), ['#7ADC94', '#46B868', '#2A8E4A'], None))); c.drawPath(g, S(E * 1.1)); c.restore()
    return f
def capuz_f(c, s, q):
    """front of the dragon hood: muzzle with teeth round the face, nostrils, big sleepy eyes on top"""
    p = s.p
    if p.costas: return
    m = (p.vira or 0); n = (p.sobe or 0); c.save(); c.rotate(p.ang or 0); o = cur([(-.58, .06), (-.53, -.34), (-.30, -.60), (0, -.68), (.30, -.60), (.53, -.34), (.58, .06), (.45, .43), (0, .56), (-.45, .43)], True, .9); hx_, hy = m * .28, .05 + n * .25; g = skia.Path(o); g.setFillType(skia.PathFillType.kEvenOdd); h = cur([(hx_ - .425, hy - .02), (hx_ - .33, hy - .30), (hx_, hy - .38), (hx_ + .33, hy - .30), (hx_ + .425, hy - .02), (hx_ + .32, hy + .29), (hx_, hy + .39), (hx_ - .32, hy + .29)], True, .9); g.addPath(h)
    c.drawPath(g, F('#46B868', 1, gl((-.6, -.6), (.6, .5), ['#8AE8A2', '#46B868', '#2A8E4A'], None)))
    for u in (-.30, -.18, -.06, .06, .18, .30): y0 = hy - .375 + .55 * u * u * 1.6; q_ = pol([(hx_ + u - .048, y0 - .01), (hx_ + u + .048, y0 - .01), (hx_ + u * .98, y0 + .115)]); c.drawPath(q_, F('#FFFFFF')); c.drawPath(q_, S(.018))
    c.drawPath(h, S(.040)); c.drawPath(o, S(E)); b = cur([(m * 1.2 - .36, -.30), (m * 1.2 - .25, -.50), (m * 1.2, -.55), (m * 1.2 + .25, -.50), (m * 1.2 + .36, -.30), (m * 1.2, -.37)], True, .8); c.drawPath(b, F('#6AD488', .9)); [c.drawPath(el(m * 1.25 + sg * .10, -.455, .030, .022), F('#1E5A32')) for sg in (-1, 1)]
    for sg in (-1, 1): x = m * .9 + sg * .24; c.drawPath(el(x, -.68, .150, .155), F('#FFFFFF')); c.drawPath(el(x, -.68, .150, .155), S(.040)); c.drawPath(el(x + .03, -.65, .058, .068), F(TR)); c.drawPath(el(x + .05, -.675, .018, .020), F('#FFFFFF')); g = skia.Path(); g.addArc(skia.Rect.MakeLTRB(x - .15, -.835, x + .15, -.525), 180, 180); g.close(); c.drawPath(g, F('#2F9A52')); c.drawPath(g, S(.030))
    c.restore()
def pirata_f(sopa=lambda q: False):
    """eye patch and big orange beard"""
    def f(c, s, q):
        p = s.p
        if p.costas: return
        x = (p.vira or 0) * 1.1; n = (p.sobe or 0); c.save(); c.rotate(p.ang or 0); b = .02 * math.sin(q * .4); g = cur([(-.46, .08), (-.24 + x, .15), (x, .11), (.24 + x, .15), (.46, .08), (.50, .42), (.34, .72 + b), (.16, .62), (.02 + x * .3, .86 + b), (-.14, .62), (-.34, .72 - b), (-.50, .42)], True, .8); c.drawPath(g, F('#F2843A', 1, gl((-.5, 0), (.5, .6), ['#FFB064', '#F2843A', '#B8521A'], None))); c.drawPath(g, S(E)); [c.drawPath(cur([(u, .34), (u * .96, .56)]), S(.020, '#B04A12')) for u in (-.30, -.14, .02, .18, .32)]; boca(c, (p.cara or {}).get('b', 'reta'), x, .27 + n * .5, 1.05, (p.cara or {}).get('fala', 0))
        mx = (p.vira or 0) - .13 * (1 - .5 * abs(p.vira or 0)); y = .03 + n; c.drawPath(cur([(-.47, -.14 + n), (mx, y - .06), (.46, -.22 + n)]), S(.040)); g = cur([(mx - .115, y - .08), (mx, y - .11), (mx + .115, y - .08), (mx + .08, y + .09), (mx, y + .12), (mx - .08, y + .09)], True, .8); c.drawPath(g, F('#2A2430')); c.drawPath(g, S(.022)); c.drawPath(cur([(mx - .05, y - .05), (mx + .02, y - .06)]), S(.018, '#6A6278')); c.restore()
    return f
def bolha_a(c, s, q):
    """glass bubble helmet"""
    p = s.p; c.save(); c.rotate(p.ang or 0); g = el(0, -.04, .66, .66); c.drawPath(g, F('#BFE8FF', .20)); c.drawPath(g, S(.045)); c.drawPath(cur([(-.48, -.22), (-.36, -.42), (-.16, -.54)]), S(.055, '#FFFFFF', .9)); g = ret(-.42, .50, .42, .64, .07); c.drawPath(g, F('#FF8A3E')); c.drawPath(g, S(.036)); c.restore()
def oculos_p(c, s, q):
    """pink sunglasses"""
    p = s.p
    if p.costas: return
    x = (p.vira or 0); y = .02 + (p.sobe or 0); c.save(); c.rotate(p.ang or 0); c.drawLine(-.47, y - .06, .47, y - .06, S(.036))
    for sg in (-1, 1): g = cur([(x + sg * .04, y - .08), (x + sg * .26, y - .09), (x + sg * .25, y + .07), (x + sg * .13, y + .11), (x + sg * .05, y + .05)], True, .6); c.drawPath(g, F('#3A2048', 1, gl((x, y - .1), (x, y + .1), ['#7A3E8A', '#2A1636'], None))); c.drawPath(g, S(.030, '#FF4E9A')); c.drawLine(x + sg * .11, y - .04, x + sg * .15, y + .03, S(.020, '#FFFFFF', .8))
    c.restore()
# ---------------------------------------------------------------- props
def copo(c, x, y, k=1., ang=0.):
    """giant soda cup with a lid and a straw; k = 1: .5 wide, .8 tall, origin in the middle"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); c.drawPath(cur([(.02, -.38), (.05, -.74), (.24, -.84)]), S(.085)); c.drawPath(cur([(.02, -.38), (.05, -.74), (.24, -.84)]), S(.050, '#F0453A')); g = pol([(-.25, -.36), (.25, -.36), (.18, .40), (-.18, .40)]); c.drawPath(g, F('#FFFFFF')); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawPath(pol([(a, -.4), (a + .085, -.4), (a * .72 + .062, .45), (a * .72, .45)]), F('#F0453A')) for a in (-.24, -.08, .08, .24)]; c.drawRect(skia.Rect.MakeLTRB(-.3, -.4, .3, .45), F('#3A1040', 1, gl((-.25, 0), (.25, 0), [('#FFFFFF', .3), ('#3A1040', 0.), ('#3A1040', .28)], None))); c.restore(); c.drawPath(g, S(E * .9)); g = ret(-.29, -.46, .29, -.35, .04); c.drawPath(g, F('#E8F0F8')); c.drawPath(g, S(E * .8)); c.restore()
def mao_copo(lado='D', k=.80, ang=lambda q: 6., quando=lambda q: True):
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); copo(c, x, y - .10 * k, k, ang(q)); g = el(x, y + .02, .085, .062); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.028))
    return f
def chaves2(c, x, y, k=1., ang=0., q=0):
    """car keys: ring, black fob with a red button, two keys. k = 1: about 1 long, hangs down from the ring"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); sw = 5 * math.sin(q * .5)
    for a, tipo in ((38 + sw, 0), (-34 - sw, 1), (4 + sw * .5, 2)):
        c.save(); c.rotate(a)
        if tipo < 2: g = skia.Path(); g.addOval(skia.Rect.MakeLTRB(-.13, .10, .13, .36)); g.addPath(pol([(-.05, .34), (.05, .34), (.05, .80), (0, .86), (-.05, .80)])); [g.addPath(ret(.03, v, .13, v + .05)) for v in (.52, .62, .72)]; g = skia.Simplify(g) or g; c.drawPath(g, S(.085)); c.drawPath(g, F('#FFD65A' if tipo == 0 else '#D8E2F0', 1, gl((-.1, 0), (.1, 0), ['#FFF6D0', '#FFC83E', '#C88A1E'] if tipo == 0 else ['#FFFFFF', '#C8D4E6', '#8A98B0'], None))); c.drawPath(el(0, .20, .035, .035), F(TR))
        else: g = ret(-.16, .12, .16, .66, .12); c.drawPath(g, F('#34303E', 1, gl((-.16, 0), (.16, 0), ['#6A6480', '#34303E', '#1E1A26'], None))); c.drawPath(g, S(.045)); c.drawPath(el(0, .30, .070, .070), F('#F0453A')); c.drawPath(el(0, .30, .070, .070), S(.022)); c.drawPath(el(0, .50, .055, .045), F('#C8D0DE'))
        c.restore()
    c.drawPath(el(0, 0, .15, .15), S(.085)); c.drawPath(el(0, 0, .15, .15), S(.042, '#E8EEF8')); c.restore()
def mao_chaves(lado='E', k=.62, quando=lambda q: True, ang=lambda q: 6 * math.sin(q * .3)):
    def f(c, s, q):
        if quando(q): x, y = mao_de(s, lado); chaves2(c, x, y + .04, k, ang(q), q)
    return f
def chaves_m(Q, q, P, k=.42, ang=0., **kw): return sprite(Q, q, P, k, lambda c: chaves2(c, 0, -.4, 1., ang, q), (-1.4, 1.4, -1.4, 1.4), sombra=0, **kw)
def saco2(c, x, y, k=1., ang=0., chave=False, q=0):
    """trash bag held by its knot (origin); hangs down"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); g = cur([(-.06, .10), (-.34, .22), (-.52, .58), (-.46, .98), (-.16, 1.16), (.20, 1.15), (.48, .96), (.52, .56), (.34, .22), (.06, .10)], True, .8); c.drawPath(g, F('#3A3648', 1, gl((-.5, .2), (.5, 1.1), ['#7A7490', '#3A3648', '#1C1926'], None))); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawPath(cur(P_), S(.030, '#8E88A6', .85)) for P_ in ([(-.05, .14), (-.24, .40), (-.30, .70)], [(.06, .14), (.20, .44), (.22, .80)], [(-.36, .52), (-.40, .78), (-.28, .98)], [(.02, .2), (-.02, .52), (.04, .74)])]; c.restore(); c.drawPath(g, S(E))
    if chave: c.save(); c.translate(.28, .30); chaves2(c, 0, 0, .55, -28, q); c.restore()
    g = cur([(-.05, .08), (-.20, -.16), (-.06, -.10), (.02, -.20), (.08, -.10), (.22, -.14), (.05, .08)], True, .5); c.drawPath(g, F('#4A465C')); c.drawPath(g, S(.040)); c.drawLine(-.09, .09, .09, .09, S(.10)); c.drawLine(-.08, .09, .08, .09, S(.055, '#FFC83E')); c.restore()
def mao_saco(lado='D', k=.95, chave=True, quando=lambda q: True, ang=lambda q: 4 * math.sin(q * .25)):
    def f(c, s, q):
        if quando(q): x, y = mao_de(s, lado); saco2(c, x, y, k, ang(q), chave, q)
    return f
def tigela(c, x, y, k=1., q=0, cheia=True):
    """soup bowl, origin = middle of the rim, k = 1: 1 wide"""
    c.save(); c.translate(x, y); c.scale(k, k); g = cur([(-.50, 0), (-.44, .26), (-.20, .42), (.20, .42), (.44, .26), (.50, 0)], True, .7); c.drawPath(g, F('#FFFFFF', 1, gl((-.5, 0), (.5, 0), ['#FFFFFF', '#F2EEF4', '#C4BCD0'], None))); c.save(); c.clipPath(g, doAntiAlias=True); c.drawLine(-.5, .14, .5, .14, S(.05, '#3E8AE8')); c.restore(); c.drawPath(g, S(E * .9)); g = el(0, 0, .50, .10); c.drawPath(g, F('#FF9A3E')); c.drawPath(g, S(E * .8)); [c.drawPath(el(a, b, .05, .022), F(cr)) for a, b, cr in ((-.2, -.01, '#6ACB6A'), (.1, .03, '#FFE08A'), (.26, -.02, '#F0453A'), (-.02, -.04, '#FFE08A'))]
    if cheia: [c.drawPath(cur([(a + .04 * math.sin(q * .12 + a * 9), -.12), (a + .07 * math.sin(q * .12 + 1 + a * 9), -.30), (a - .05 * math.sin(q * .12 + a * 9), -.48)]), S(.035, '#FFFFFF', .55)) for a in (-.2, .02, .22)]
    c.restore()
def gancho(lado='D', quando=lambda q: True, chave=lambda q: False, macarrao=lambda q: 0., ang=lambda q: 0.):
    """steel hook instead of the hand; keys or a noodle can hang on it"""
    def f(c, s, q):
        x, y = mao_de(s, lado); a = np.array(s.J['c' + lado], float); u = np.array([x, y]) - a; an = math.degrees(math.atan2(u[1], u[0])) + 90 + ang(q); c.save(); c.translate(x, y); c.rotate(an)
        P_ = [(0, -.02), (.0, -.20), (.05, -.38), (.22, -.44), (.33, -.30), (.28, -.14), (.17, -.12)]
        if chave(q): c.save(); c.translate(.24, -.17); c.rotate(-an); chaves2(c, 0, .05, .80, 5 * math.sin(q * .45), q); c.restore()
        if macarrao(q) > 0: L_ = macarrao(q); c.save(); c.translate(.24, -.17); c.rotate(-an); [(c.drawPath(cur([(d, 0), (d + .04 * math.sin(q * .3 + d * 20), L_ * .5), (d * 1.4, L_)]), S(.055)), c.drawPath(cur([(d, 0), (d + .04 * math.sin(q * .3 + d * 20), L_ * .5), (d * 1.4, L_)]), S(.030, '#FFE08A'))) for d in (-.05, .05)]; c.restore()
        traco(c, P_, [.105, .11, .11, .11, .10, .08, .05], TR, 1, 40); traco(c, P_, [.060, .065, .065, .062, .055, .040, .018], '#E4ECF8', 1, 40); g = ret(-.13, -.07, .13, .13, .04); c.drawPath(g, F('#8A5A34')); c.drawPath(g, S(.036)); c.drawLine(-.12, .03, .12, .03, S(.030, '#FFC83E')); c.restore()
    return f
def braco_g(c, q, chave=True):
    """only the pirate's striped arm with the hook, straight up; origin = wrist"""
    g = ret(-.13, .05, .13, 2.4, .05); c.drawPath(g, F('#FFFFFF')); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawLine(-.3, y, .3, y, S(.085, '#2E62B8')) for y in np.arange(.22, 2.4, .20)]; c.restore(); c.drawPath(g, S(E)); gancho('D', chave=lambda q: chave)(c, D(J=dict(D=(0., .05), cD=(0., .8))), q)
def tesoura(lado='E', q0=0, ang=-30., k=1.):
    def f(c, s, q):
        x, y = mao_de(s, lado); a = 9 + 13 * abs(math.sin((q - q0) * .55)); c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
        for sg in (-1, 1): c.save(); c.rotate(sg * a); g = pol([(-.045, 0), (.045, 0), (.01, -.62)]); c.drawPath(g, S(.05)); c.drawPath(g, F('#E4ECF8')); c.drawPath(el(sg * -.09, .16, .085, .10), S(.085)); c.drawPath(el(sg * -.09, .16, .085, .10), S(.045, '#F0453A')); c.restore()
        c.drawPath(el(0, 0, .035, .035), F('#FFC83E')); c.drawPath(el(0, 0, .035, .035), S(.016)); c.restore()
    return f
def cavalinho(c, s, q):
    """hobby horse between the knees"""
    a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; c.save(); c.translate(float(m[0]) + .10, float(m[1])); c.rotate(14 + 4 * math.sin(q * .5)); c.drawLine(0, -.30, 0, 1.75, S(.105)); c.drawLine(0, -.30, 0, 1.75, S(.062, '#D8A060')); g = cur([(-.20, -.18), (-.26, -.62), (-.08, -.92), (.10, -1.0), (.30, -.90), (.66, -.58), (.66, -.40), (.46, -.36), (.20, -.52), (.18, -.18)], True, .7); c.drawPath(g, F('#C87E3E', 1, gl((-.3, -1), (.6, -.2), ['#E8A868', '#C87E3E', '#8A4E1E'], None))); c.drawPath(g, S(E)); [(c.drawPath(e_, F('#FFE9B0')), c.drawPath(e_, S(.034))) for e_ in [cur([(-.12 - .05 * i, -.90 + .17 * i), (-.42, -.86 + .17 * i), (-.24, -.72 + .17 * i)], True, .6) for i in range(5)]]; e_ = pol([(.02, -.95), (.06, -1.20), (.18, -.96)]); c.drawPath(e_, F('#C87E3E')); c.drawPath(e_, S(.036)); c.drawPath(el(.26, -.72, .050, .060), F(TR)); c.drawPath(el(.27, -.74, .016, .018), F('#FFFFFF')); c.drawPath(el(.57, -.52, .022, .022), F(TR)); c.drawPath(cur([(.44, -.62), (.40, -.40)]), S(.045, '#E23A40')); c.restore()
    for h in (a, b): g = el(float(h[0]), float(h[1]), .070, .060); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.024))
def sorvete(c, x, y, k=1., bola=True):
    c.save(); c.translate(x, y); c.scale(k, k); g = pol([(-.15, -.12), (.15, -.12), (0, .30)]); c.drawPath(g, F('#E8A858')); c.drawPath(g, S(.036))
    if bola: g = el(0, -.26, .19, .19); c.drawPath(g, F('#FF8AC0', 1, gl((-.2, -.4), (.2, -.1), ['#FFC8E2', '#FF7AB4'], None))); c.drawPath(g, S(.038)); c.drawPath(el(0, -.47, .05, .05), F('#F0453A')); c.drawPath(el(0, -.47, .05, .05), S(.024))
    c.restore()
def casca_b(c, x, y, k=1.):
    """banana peel on somebody's head"""
    c.save(); c.translate(x, y); c.scale(k, k)
    for a in (-60, -20, 24, 66): c.save(); c.rotate(a); g = cur([(-.07, -.05), (-.11, .20), (-.03, .46), (.05, .44), (.11, .20), (.07, -.05)], True, .7); c.drawPath(g, F('#FFD83E')); c.drawPath(g, S(.034)); c.restore()
    g = ret(-.05, -.24, .05, .0, .03); c.drawPath(g, F('#C89A2E')); c.drawPath(g, S(.030)); c.restore()
def capa_c(c, s, q):
    """striped barber cloth over a sitting person"""
    W = .74; y0 = .50; g = cur([(-.34, y0 - .06), (0, y0 + .03), (.34, y0 - .06), (W, y0 + .48), (W * 1.12, y0 + 1.22), (0, y0 + 1.36), (-W * 1.12, y0 + 1.22), (-W, y0 + .48)], True, .7); c.drawPath(g, F('#FFFFFF')); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawPath(pol([(u * .45, y0 - .1), ((u + .11) * .45, y0 - .1), ((u + .11) * 1.5, y0 + 1.5), (u * 1.5, y0 + 1.5)]), F('#8AD0F0')) for u in np.arange(-.9, .9, .22)]; c.drawRect(skia.Rect.MakeLTRB(-1, 0, 1, 2.2), F('#3A1040', 1, gl((-W, 0), (W, 0), [('#FFFFFF', .2), ('#3A1040', 0.), ('#3A1040', .22)], None))); c.restore(); c.drawPath(g, S(E))
def tufos_q(Q, q, P, q0, q1, passo=5, seed=1, cor=('#FF5AA0', '#FF8AC0')):
    """cut tufts of mane falling"""
    for a in range(q0, q1, passo):
        t = q - a; r = random.Random(seed * 77 + a)
        if 0 <= t < 24:
            u = t / 30.; w = np.array(P, float) + [r.uniform(-.40, .40) + r.uniform(-.5, .5) * u, r.uniform(-.2, .1), .9 * u - 3.6 * u * u]; p, z, f = proj(q, w); k = f / z * .075; an = r.uniform(0, 360) + t * 16
            if z > .4: Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(an), c.scale(k, k), c.drawPath(cur([(-.8, .2), (0, -.5), (.9, .1), (.1, .3)], True, .8), F(cor[a % 2])), c.drawPath(cur([(-.8, .2), (0, -.5), (.9, .1), (.1, .3)], True, .8), S(.22)), c.restore()), alfa=min(1, (24 - t) / 5))
def buraco(Q, q, x, larg, fundo, agua=0., y=-.05, topo=.0):
    """hole in the cut ground, front view; agua 0..1 = how full of water"""
    d = fundo
    def f(c):
        g = cur([(-larg * .56, -topo - .02), (-larg * .52, d * .45), (-larg * .40, d * .92), (0, d), (larg * .40, d * .92), (larg * .52, d * .45), (larg * .56, -topo - .02)], False, .7); g.close(); c.drawPath(g, F('#7A5030', 1, gl((0, 0), (0, max(d, .1)), ['#A8743E', '#6A4226'], None))); c.save(); c.clipPath(g, doAntiAlias=True); r = random.Random(3); [c.drawPath(el(r.uniform(-larg / 2, larg / 2), r.uniform(0, 1.0), .018 + .02 * r.random(), .014 + .015 * r.random()), F('#C89A62', .8)) for _ in range(26)]
        if agua > 0: c.drawRect(skia.Rect.MakeLTRB(-larg, d * (1 - agua), larg, d + .1), F('#4AC0E0', .92)); c.drawPath(cur([(-larg, d * (1 - agua)), (-larg * .3, d * (1 - agua) + .03 * math.sin(q * .6)), (larg * .3, d * (1 - agua) - .03 * math.sin(q * .6)), (larg, d * (1 - agua))]), S(.035, '#E8FAFF'))
        c.restore(); c.drawPath(g, S(.030, '#4A2E1C'))
    parede(Q, q, (x, y, 0), 1., f, (-1.6, 1.6, -.5, 1.8), vol=False, frente=.35)
def jato2(Q, q, P, alt, larg=.42, seed=0):
    """water jet standing on P, alt metres high, with foam on top and drops"""
    if alt < .05: return
    a, z, f = proj(q, P); b, _, _ = proj(q, (P[0], P[1], P[2] + alt)); k = f / z; r = random.Random(seed); W = k * larg / 2; n = 9; Y = np.linspace(float(a[1]), float(b[1]), n); L_ = [(float(a[0]) - W * (.80 + .35 * i / n) + k * .03 * math.sin(q * .9 + i * 1.7), float(y)) for i, y in enumerate(Y)]; R_ = [(float(a[0]) + W * (.80 + .35 * i / n) + k * .03 * math.sin(q * .8 + i * 1.9 + 2), float(y)) for i, y in enumerate(Y)]; g = cur(L_ + R_[::-1], True, .7)
    def fn(c):
        c.drawPath(g, F('#4AC0E0', .95, gl((float(a[0]) - W, 0), (float(a[0]) + W, 0), ['#A8ECFA', '#4AC0E0', '#2A8EBC'], None))); c.save(); c.clipPath(g, doAntiAlias=True)
        for j in range(5): x = float(a[0]) + W * (-.8 + .4 * j); y = (q * 46 + j * 140) % 420; [c.drawPath(cur([(x, float(a[1]) - y - i * 420 + 40), (x + W * .1, float(a[1]) - y - i * 420 - 80), (x, float(a[1]) - y - i * 420 - 190)]), S(W * .13, '#E8FAFF', .9)) for i in range(-1, 5)]
        c.restore(); c.drawPath(g, S(max(4, k * .022), '#1E6A8E'))
        for i in range(9): x = float(b[0]) + W * 2.1 * (-1 + i / 4.) + k * .03 * math.sin(q * .7 + i); y = float(b[1]) + W * (.55 * abs(-1 + i / 4.) ** 1.6 - .15 + .12 * math.sin(q * .8 + i * 2)); t = W * (.62 - .10 * abs(i - 4) * .7); c.drawPath(el(x, y, t, t * .8), F('#F0FBFF')); c.drawPath(el(x, y, t, t * .8), S(max(3, k * .016), '#5AA8C4'))
    Q.pinta(fn)
    for j in range(4): espirro(Q, q, (P[0], P[1] - .1, P[2] + alt - .1), q - (q + j * 7) % 26, .55, 9, seed + j, 26)
def mancha_b(Q, q, P, q0, q1, txt, t=100, cor='#FFD23E', lado=1):
    """floor label that pops beside a storey"""
    if q0 <= q < q1: numero(Q, q, P, q0, txt, t, cor, q1)
