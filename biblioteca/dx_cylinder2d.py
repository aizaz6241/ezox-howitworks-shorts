# dx_cylinder2d.py : the man with the cylinder, his wife, the baba who tests cylinders, a wrestler in the bath, delivery man; red gas cylinder in 2D (hugged, on the shoulder), magnifying glass, treasure chest, calendar leaf, soap foam, black eye
from dx_chai2d import *
from livro2d import oculos_l
from elevador2d import maio
import escada2d as _E2, rampa2d as _R2
from dx_chai2d import _v, _c
from dx_cylinder_medidas import *
def camisa(c, w, h, t, k):
    """yellow shirt with teal checks and an open collar"""
    simples(c, w, h, t, k, ('#FFE384', '#FFCB3A', '#DE9E1C', '#8A5A0A'), botoes='#FFFFFF', bolso=True); a, b = w; c.save(); c.clipPath(ret(-b * 1.05, 0, b * 1.05, h), doAntiAlias=True); [c.drawLine(u * b, -.05, u * b * 1.12, h * 1.1, S(.020, '#1F8E94', .75)) for u in (-.72, -.30, .30, .72)]; [c.drawLine(-b * 1.2, y * h, b * 1.2, y * h, S(.020, '#1F8E94', .75)) for y in (.24, .50, .76)]; c.restore(); x = t * .6
    if not k: [(c.drawPath(g, F('#FFE384')), c.drawPath(g, S(.018))) for g in (pol([(x + s * .01, .10), (x + s * .17, -.03), (x + s * .19, .11), (x + s * .07, .19)]) for s in (-1, 1))]
def pele_c(c, w, h, t, k):
    """bare chest under the foam"""
    b = w[1]; c.drawPath(ret(-b * 1.5, -.35, b * 1.5, h * 1.3), F('#F7E4DA', 1, gl((-b, 0), (b, 0), ['#FFFAF6', '#F7E4DA', '#D8B8AC'], None))); x = t * .6
    if not k: [c.drawPath(cur([(x + u, .16 * h + v), (x + u + .02, .20 * h + v), (x + u - .01, .24 * h + v)]), S(.016, '#4A3236')) for u, v in ((-.08, 0), (0, .02), (.08, 0), (-.04, .07), (.05, .08))]
def gorro(cor, pom=None, pintas=None):
    """soft dome cap pulled over the head: wool cap (pom) or bath cap (pintas = colour of the dots)"""
    def f(c, p):
        tau = math.radians(12 + (p.hp or 0)); t = np.radians(np.linspace(0, 90, 14)); q = solido([(float(max(a, .002)), float(b)) for a, b in zip(.505 * np.cos(t) ** .55, .02 - .44 * np.sin(t) ** .95)], tau); c.drawPath(q, F(cor[0], 1, gl((-.5, 0), (.5, 0), [cor[1], cor[0], cor[2]], [0, .4, 1]))); c.save(); c.clipPath(q, doAntiAlias=True)
        if pintas: [c.drawPath(el(x, y, .045, .040), F(pintas)) for x, y in ((-.32, -.12), (-.14, -.28), (.08, -.16), (.26, -.28), (.38, -.10), (-.02, -.40), (-.40, -.28))]
        else: [c.drawPath(cur([(u * .50, .05), (u * .42, -.24), (u * .12, -.46)]), S(.018, cor[2])) for u in np.linspace(-.95, .95, 9)]
        c.restore(); c.drawPath(q, S(E)); g = pol(np.vstack([anel(.525, .065, tau, 40, -92, 92), anel(.515, -.055, tau, 40, -92, 92)[::-1]])); c.drawPath(g, F(cor[1])); c.drawPath(g, S(E * .9))
        if pom: c.drawPath(el(0, -.47, .095, .090), F(pom)); c.drawPath(el(0, -.47, .095, .090), S(E * .8))
    return f
B.HAT.update(quiff=_E2.topete, topi_b=gorro(('#2E8C6A', '#5CC098', '#1C5A44'), '#FFF2DC'), cap_g=lambda c, p: plana(c, p, ('#2E6EC0', '#6AA6F0', '#1C4684')), banho=gorro(('#F06AA0', '#FFB4D0', '#B83E72'), None, '#FFFFFF')); B.YH.update(quiff=-.36, topi_b=-.335, cap_g=-.385, banho=-.335)
EL['hir'] = D(EL['vinc'], roupa=camisa, chapeu='quiff', cab='#2A2433', cab2='#17131E', w=(.29, .335), h=.98, perna=.115, calca='#3A5E8E', manga='#FFCB3A', bigode=('#2A2228', .95, 'escova'), topo=-.262, cabk=.45)
EL['biwi'] = D(EL['moderna'], roupa=_v(_c('#E84A8A')), chapeu='coque_p', cab=PT, cab2=PT2, w=(.225, .37), h=1.14)
def coque_p(c, p):
    """black bun with a flower"""
    if not p.nuca: v = (p.vira or 0) * 1.5; g = cur([(-.485, .06), (-.47, -.20), (-.30, -.42), (0, -.50), (.30, -.42), (.47, -.20), (.485, .06), (.40 + v * .3, -.02), (.26 + v * .8, -.16), (v, -.30), (-.26 + v * .8, -.16), (-.40 + v * .3, -.02)], True, .6); c.drawPath(g, F('#2A2228', 1, gl((-.4, -.4), (.4, 0), ['#5A4A54', '#2A2228', '#181218'], None))); c.drawPath(g, S(E)); c.drawPath(cur([(-.30, -.28), (-.18, -.38), (-.04, -.42)]), S(.030, '#8A7A88', .8))
    q = el(.04, -.56, .20, .17); c.drawPath(q, F('#2A2228')); c.drawPath(q, S(E * .8)); [c.drawPath(el(.17 + .055 * math.cos(a), -.47 + .055 * math.sin(a), .045, .045), F('#FFF6E0')) for a in np.arange(0, 6.2, 1.256)]; c.drawPath(el(.17, -.47, .035, .035), F('#FFC83E'))
B.HAT['coque_p'] = coque_p; B.YH['coque_p'] = B.YH.get('coque', -.26)
_bk = kurta(_c('#F2EADC'), _c('#7A4E34')[:3])
EL['baba'] = D(EL['velho3'], roupa=_bk, chapeu='topi_b', manga='#F2EADC', calca='#D8CDB8', w=(.255, .345), h=1.06, perna=.11)
EL['baba_j'] = D(EL['velho1_'], roupa=_bk, chapeu='topi_b', manga='#F2EADC', calca='#D8CDB8', cab='#3A2A26', cab2='#221816', barba='#4A3630', barbat=['#6E5248', '#4A3630', '#2E201C'], w=(.255, .345), h=1.06, perna=.11)
EL['pehel'] = D(EL['halt'], roupa=pele_c, chapeu='banho', manga='#F7E4DA', w=(.48, .42), bigode=('#2A2024', 1.45, 'guidao'))
EL['gaswala'] = D(EL['mec'], roupa=lambda *a: simples(*a, cor=('#8AC4F8', '#4A94E0', '#2E6EB4', '#173E70'), cinto='#2A2A40', bolso=True), chapeu='cap_g', cab=PT, cab2=PT2, manga='#4A94E0', calca='#2E4A7A', bigode=(PT, 1.1, 'morsa'), w=(.27, .35), h=.95, perna=.12)
MAO = '#FBF4F2'
# ---------------------------------------------------------------- the cylinder in 2D (unit = heads; origin = middle; same shape as the 3D one: 1.32 heads high with U = .62)
def cil2(c, x=0., y=0., k=1., ang=0., cod='C-25', costas=False, brilho=0.):
    """red gas cylinder, code plate to the front"""
    u = 1 / .62; R_, H_ = RC * u, HC * u; c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); Y = lambda z: H_ / 2 - z * u; W_ = .050
    p = ret(-.172 * u, Y(.12), .172 * u, Y(0.), .02); c.drawPath(p, F('#A81E18', 1, gl((-.17 * u, 0), (.17 * u, 0), ['#C83A30', '#A81E18', '#6E100E'], None))); c.drawPath(p, S(W_)); [c.drawPath(el(a * u, Y(.045), .026, .030), F('#2A0E10')) for a in (-.10, 0, .10)]
    p = pol([(-.055 * u, Y(.60)), (.055 * u, Y(.60)), (.055 * u, Y(.68)), (-.055 * u, Y(.68))]); c.drawPath(p, F('#E2AC44')); c.drawPath(p, S(W_ * .7))
    p = cur([(-R_ * .62, Y(.07)), (-R_ * .97, Y(.15)), (-R_, Y(.33)), (-R_ * .97, Y(.49)), (-R_ * .62, Y(.575)), (0, Y(.60)), (R_ * .62, Y(.575)), (R_ * .97, Y(.49)), (R_, Y(.33)), (R_ * .97, Y(.15)), (R_ * .62, Y(.07)), (0, Y(.05))], True, .9); c.drawPath(p, F('#E8322A', 1, gl((-R_, 0), (R_, 0), ['#FF7A66', '#E8322A', '#C0221C', '#7E1210'], [0, .28, .66, 1]))); c.save(); c.clipPath(p, doAntiAlias=True); c.drawLine(-R_, Y(.35), R_, Y(.35), S(.055, '#B01C18')); c.drawLine(-R_, Y(.362), R_, Y(.362), S(.016, '#FF9A86', .8)); [c.drawLine(a, Y(b), a + .07, Y(b + .015), S(.014, '#B8A8AC', .8)) for a, b in ((-.12, .24), (.10, .20), (.16, .46), (-.22, .44))]; c.drawPath(cur([(-R_ * .72, Y(.17)), (-R_ * .80, Y(.33)), (-R_ * .68, Y(.49))]), S(.055, '#FFFFFF', .55)); c.restore(); c.drawPath(p, S(W_))
    if costas: [(c.drawPath(g, F('#C8261E')), c.drawPath(g, S(W_ * .8))) for g in (ret(a * u - .045, Y(.79), a * u + .045, Y(.55), .01) for a in (-.13, .13))]
    p = ret(-.18 * u, Y(.835), .18 * u, Y(.775), .05); c.drawPath(p, F('#E8322A', 1, gl((-.18 * u, 0), (.18 * u, 0), ['#FF7A66', '#D82A22', '#8E1612'], None))); c.drawPath(p, S(W_ * .9))
    if not costas: a = WPL / 2 * u; p = ret(-a, Y(ZPL + HPL_ / 2), a, Y(ZPL - HPL_ / 2), .025); c.drawPath(p, F('#FFF9EA')); c.drawPath(p, S(W_ * .9)); letra_m(c, cod, 0, Y(ZPL), .205, '#17131E', esp=0); [c.drawPath(el(s * (a - .035), Y(ZPL + z), .013, .013), F('#A81E18')) for s in (-1, 1) for z in (-.07, .07)]
    c.restore()
class AtorH(Ator):
    """actor whose own arms can be left out: so(q) = 'ED' both, 'E', 'D' or '' (then abraco draws them)"""
    def __init__(s, *a, so=lambda q: 'ED', **k): s.so = so; super().__init__(*a, **k)
    def _pinta(s, c, p, Hc):
        if not (p.costas or p.nuca): t = s.so(p.q); p.bracos = [g for g in p.bracos if ('E' if g['s'] < 0 else 'D') in t]
        super()._pinta(c, p, Hc)
def _braco(c, a, m, b, cor='#FFCB3A', w=.125, mao=True):
    """whole arm shoulder a - elbow m - hand b, lies over a thing"""
    L = [tuple(map(float, x)) for x in (a, m, b)]; traco(c, L, [w + .055, w + .055, w * .9 + .055], TR, 1, 30); traco(c, L, [w, w, w * .9], cor, 1, 30)
    if mao: h = el(float(b[0]), float(b[1]), .098, .088); c.drawPath(h, F(MAO)); c.drawPath(h, S(.030))
def abraco(cod='C-25', k=1.05, dx=0., dy=1.08, ang=lambda q: 0., quando=lambda q: True, manga='#FFCB3A', sobe=lambda q: 0., maos='ED'):
    """frente= (with AtorH(so=lambda q: '')): hugs the cylinder with both arms, plate to the lens. dy = middle of the cylinder under the middle of the head"""
    def f(c, s, q):
        if not quando(q) or s.p.costas or s.p.nuca: return
        m_ = maos(q) if callable(maos) else maos; n = np.array(s.N, float) - np.array(s.Hc, float); n = n if np.hypot(*n) < 1.2 else np.array([0, .47]); X, Y = dx + float(n[0]) * .8 + (s.p.vira or 0) * .9, dy - sobe(q); a = math.radians(ang(q)); rt = lambda x, y: (X + (x * math.cos(a) - y * math.sin(a)) * k, Y + (x * math.sin(a) + y * math.cos(a)) * k); sh = lambda sg: np.array([float(n[0]) + sg * .29, float(n[1]) + .10]); L = [(sg, np.array(rt(sg * .56, y0)), np.array(rt(-sg * .08, y1))) for l_, sg, y0, y1 in (('E', -1, .10, .22), ('D', 1, .18, .40)) if l_ in m_]
        [_braco(c, sh(sg), (sh(sg) + e) / 2 + [sg * .10, -.02], e, manga, mao=False) for sg, e, b in L]; cil2(c, X, Y, k, ang(q), cod); [_braco(c, e, (e + b) / 2 + [0, .06], b, manga) for sg, e, b in L]
    return f
def abraco_t(cod='C-25', k=1.05, dy=1.05):
    """tras=: the same seen from behind, the cylinder peeps out on both sides of the back"""
    def f(c, s, q):
        if s.p.costas or s.p.nuca: n = np.array(s.N, float) - np.array(s.Hc, float); cil2(c, float(n[0]) + (s.p.vira or 0) * 1.4, dy, k, 0, cod, costas=True)
    return f
def ombro(cod='C-25', k=1., lado=1, quando=lambda q: True, ang=lambda q: 0., dy=-.30):
    """tras= / frente=: cylinder lies on the shoulder, held by one hand"""
    def f(c, s, q):
        if quando(q): n = np.array(s.N, float) - np.array(s.Hc, float); cil2(c, float(n[0]) + lado * .42, float(n[1]) + dy, k, lado * 78 + ang(q), cod, costas=True)
    return f
def na_cabeca(cod='C-25', k=1., quando=lambda q: True, ang=lambda q: 0.):
    """tras=: the cylinder is carried lying over the head (arms up: E=(-.46, -.50), D=(.46, -.50))"""
    def f(c, s, q):
        if quando(q): cil2(c, 0, -.93, k, 90 + ang(q), cod, costas=True)
    return f
def lupa_t(Q, q, P, R, txt='C-25', de=None, manga='#FFCB3A', olho_=False, tam=1.):
    """big magnifying glass over a world point: a ring that shows the code enlarged. R = radius in pixels, de = screen point of the shoulder"""
    p, z, f = proj(q, P); x, y = float(p[0]), float(p[1]); a = math.radians(42); hx, hy = x + math.cos(a) * R * 1.75, y + math.sin(a) * R * 1.75
    def fn(c):
        c.drawLine(x + math.cos(a) * R, y + math.sin(a) * R, hx, hy, S(R * .30)); c.drawLine(x + math.cos(a) * R, y + math.sin(a) * R, hx, hy, S(R * .19, '#8A4E2A')); g = el(x, y, R, R); c.drawPath(g, F('#FFFDF4')); c.save(); c.clipPath(g, doAntiAlias=True); letra(c, txt, x, y, R * .67 * tam, '#17131E', esp=0); c.drawPath(cur([(x - R * .74, y + R * .1), (x - R * .62, y - R * .45), (x - R * .2, y - R * .74)]), S(R * .09, '#BFE6F6', .9)); c.restore(); c.drawPath(g, S(R * .20)); c.drawPath(g, S(R * .11, '#E2AC44')); m = el(hx - R * .12, hy - R * .11, R * .24, R * .22); c.drawPath(m, F(MAO)); c.drawPath(m, S(R * .065))
    if de is not None: Q.pinta(lambda c: [traco(c, [tuple(map(float, de)), ((de[0] + hx) / 2 + R * .35, (de[1] + hy) / 2 + R * .1), (hx, hy)], [w, w, w * .85], cr, 1, 24) for w, cr in ((R * .40, TR), (R * .29, manga))])
    Q.pinta(fn)
def bau_t(c, y=.06, k=1., brilho=1.):
    """open treasure chest full of gold (unit = radius of a thought cloud)"""
    c.save(); c.translate(0, y); c.scale(k, k); c.drawPath(el(0, -.10, .62, .50), F('#FFE27A', 1, gr((0, -.10), .62, [('#FFF6C8', .95 * brilho), ('#FFD23E', .45 * brilho), ('#FFD23E', 0.)], None))); q = cur([(-.50, -.10), (-.46, -.44), (0, -.56), (.46, -.44), (.50, -.10)], True, .5); c.drawPath(q, F('#8A4E2A', 1, gl((0, -.5), (0, -.1), ['#C88248', '#6E3A1E'], None))); c.drawPath(q, S(.05)); [c.drawCircle(a, b, r, F('#FFC82E', 1, gl((a - r, b - r), (a + r, b + r), ['#FFF0A0', '#FFC82E', '#C8821A'], None))) or c.drawCircle(a, b, r, S(.026, '#8A5A0A')) for a, b, r in ((-.32, -.10, .11), (-.12, -.17, .13), (.12, -.15, .12), (.33, -.09, .11), (0, -.05, .12), (-.22, -.02, .10), (.22, -.02, .10))]
    q = ret(-.52, -.04, .52, .42, .04); c.drawPath(q, F('#A8622E', 1, gl((0, 0), (0, .42), ['#C88248', '#8A4A22'], None))); c.drawPath(q, S(.05)); [(c.drawPath(ret(x - .045, -.04, x + .045, .42), F('#E2AC44')), c.drawPath(ret(x - .045, -.04, x + .045, .42), S(.024))) for x in (-.36, .36)]; q = ret(-.10, .02, .10, .22, .03); c.drawPath(q, F('#FFD86A')); c.drawPath(q, S(.034)); c.drawCircle(0, .10, .030, F('#3A2418')); c.restore()
def folha_t(c, cima='TEST', baixo='', k=1.):
    """calendar leaf with a red head (unit = radius of a thought cloud)"""
    c.save(); c.scale(k, k); q = ret(-.46, -.46, .46, .46, .06); c.drawPath(q, F('#FFFDF6')); g = ret(-.46, -.46, .46, -.16, .06); c.drawPath(g, F('#E8322E')); c.drawPath(q, S(.05)); letra_m(c, cima, 0, -.30, .22, '#FFFFFF', esp=0); [c.drawPath(ret(-.34 + i * .18, -.06 + j * .16, -.22 + i * .18, .05 + j * .16, .02), F('#C8D2DC')) for i in range(4) for j in range(3)]; c.drawPath(cur([(-.16, .12), (-.02, .28), (.34, -.12)]), S(.13)); c.drawPath(cur([(-.16, .12), (-.02, .28), (.34, -.12)]), S(.075, '#3EB85A')); c.restore()
def olho_roxo(lado=1, forca=lambda q: 1.):
    """black eye: purple ring round one eye (use as frente= after the face)"""
    def f(c, s, q):
        p = s.p
        if p.costas or p.nuca or forca(q) <= 0: return
        x = (p.vira or 0) * 1.02 + lado * .165; y = .03 + (p.sobe or 0) * .9; c.save(); c.rotate(p.ang or 0); g = el(x, y, .165, .150); c.drawPath(g, F('#5A3A8A', .55 * forca(q))); c.drawPath(g, S(.030, '#3A1E5E', .8 * forca(q))); c.drawPath(cur([(x - .11, y + .09), (x, y + .135), (x + .11, y + .09)]), S(.030, '#C05A8A', .8 * forca(q))); c.restore()
    return f
def espuma2(Q, q, box, n=60, seed=1, t=(.05, .13), cor='#FFFFFF', topo=None):
    """heap of soap bubbles: box = x0, x1, y0, y1, z0, z1 (world)"""
    r = random.Random(seed); L = []
    for j in range(n): x, y, z = r.uniform(*box[:2]), r.uniform(*box[2:4]), r.uniform(*box[4:6]); z += .010 * math.sin(q * .15 + j); p, zz_, f = proj(q, (x, y, z)); L.append((zz_, float(p[0]), float(p[1]), f / zz_ * r.uniform(*t)))
    def fn(c):
        for _, x, y, k in sorted(L, reverse=True): c.drawCircle(x, y, k * 1.10, F('#6E9AB8'))
        for _, x, y, k in sorted(L, reverse=True): c.drawPath(el(x, y, k, k), F(cor, 1, gr((x - k * .3, y - k * .35), k * 1.4, ['#FFFFFF', '#F4FBFF', '#BFE0F0'], None))); c.drawCircle(x - k * .35, y - k * .38, k * .20, F('#FFFFFF'))
    Q.pinta(fn)
def capacete_v(c, s, q):
    """steel pot worn as a helmet (frente=)"""
    p = s.p; c.save(); c.rotate(p.ang or 0); g = cur([(-.56, -.10), (-.55, -.44), (-.40, -.68), (0, -.76), (.40, -.68), (.55, -.44), (.56, -.10)], True, .5); c.drawPath(g, F('#C8D2E0', 1, gl((-.5, 0), (.5, 0), ['#F8FCFF', '#C0CCDA', '#76849A'], None))); c.drawPath(g, S(E)); g = ret(-.60, -.17, .60, -.07, .04); c.drawPath(g, F('#A8B4C6')); c.drawPath(g, S(E * .8)); [(c.drawPath(cur([(s_ * .56, -.40), (s_ * .74, -.44), (s_ * .74, -.28), (s_ * .57, -.26)]), S(.075)), c.drawPath(cur([(s_ * .56, -.40), (s_ * .74, -.44), (s_ * .74, -.28), (s_ * .57, -.26)]), S(.038, '#2A2630'))) for s_ in (-1, 1)]; c.drawPath(cur([(-.38, -.24), (-.36, -.46), (-.20, -.62)]), S(.05, '#FFFFFF', .85)); c.restore()
def roti_m(lado='D', k=1., cru=True):
    def f(c, s, q): x, y = mao_de(s, lado); g = el(x + .02, y - .10, .27 * k, .15 * k); c.drawPath(g, F('#FBEBC4', 1, gl((x - .2, y - .2), (x + .2, y + .1), ['#FFF8E0', '#F2D8A0'], None))); c.drawPath(g, S(.036)); [c.drawPath(el(x + a, y - .10 + b, .035, .02), F('#C8904A', .8)) for a, b in ((-.12, 0), (.05, .04), (.13, -.03), (-.02, -.06))]; h = el(x, y + .02, .085, .070); c.drawPath(h, F(MAO)); c.drawPath(h, S(.026))
    return f
def belan(lado='E', ang=20.):
    """rolling pin in the hand"""
    def f(c, s, q): x, y = mao_de(s, lado); c.save(); c.translate(x, y); c.rotate(ang + 4 * math.sin(q * .3)); [c.drawLine(0, .20, 0, -.56, S(.075)), c.drawLine(0, .20, 0, -.56, S(.040, '#C8843E'))]; g = ret(-.075, -.46, .075, .02, .05); c.drawPath(g, F('#E8AC68', 1, gl((-.07, 0), (.07, 0), ['#FFD49A', '#E8AC68', '#B0743A'], None))); c.drawPath(g, S(.034)); h = el(0, .10, .088, .075); c.drawPath(h, F(MAO)); c.drawPath(h, S(.026)); c.restore()
    return f
def martelinho(lado='D', ang=lambda q: 0.):
    def f(c, s, q): x, y = mao_de(s, lado); c.save(); c.translate(x, y); c.rotate(ang(q)); c.drawLine(0, .08, 0, -.40, S(.070)); c.drawLine(0, .08, 0, -.40, S(.036, '#D89A5A')); g = ret(-.15, -.50, .15, -.36, .03); c.drawPath(g, F('#A8B4C6')); c.drawPath(g, S(.034)); h = el(0, 0, .085, .072); c.drawPath(h, F(MAO)); c.drawPath(h, S(.026)); c.restore()
    return f
def bengala(P, lado='E', quando=lambda q: True):
    """walking stick that points at a world point"""
    def f(c, s, q):
        if not quando(q): return
        W = np.array(P(q) if callable(P) else P, float) / s.U; t = np.array(s.L(W), float); h = np.array(s.J[lado], float); d = (t - h) / (np.hypot(*(t - h)) + 1e-6); a = h - d * .34
        for w_, cr in ((.085, TR), (.048, '#9A5A30')): c.drawPath(cur([tuple(map(float, a + np.array([d[1], -d[0]]) * .16 - d * .02)), tuple(map(float, a - d * .10 + np.array([d[1], -d[0]]) * .07)), tuple(map(float, a)), tuple(map(float, t))]), S(w_, cr))
        m = el(float(h[0]), float(h[1]), .088, .075); c.drawPath(m, F(MAO)); c.drawPath(m, S(.026))
    return f
