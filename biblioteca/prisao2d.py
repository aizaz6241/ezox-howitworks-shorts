# prisao2d.py : people of the prison story: prisoner (striped suit, can be barefoot), fat warden with a huge mustache (also in stripes), thin new warden, inmates, police; sugar sack, sugar in the air, coffee, spoon, jar, folded blanket, shoes, door handle in a hand, sledge hammer, receipt, cream on a mustache, pudding, drinking straw
from trem2d import *
from caneta2d import AtorC
from tampa2d import algema, xic
from aviao2d import balao
from livro2d import pinta_luz, tom
from prisao_medidas import *
import elenco, bonecos as B
CLA, NAV = ('#FFFFFF', '#F6F0E6', '#D8CEDA', '#9C90AC'), '#3C4A78'
def listras_p(c, w, h, t, k, num=''):
    """striped prison suit with a number"""
    b = w[1]; x = t * .6; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.2), F(CLA[1], 1, gl((-b, 0), (b, 0), list(CLA), [0, .3, .68, 1]))); [c.drawPath(cur([(-b * 1.3, y + .012), (0, y + .035), (b * 1.3, y + .012)]), S(.092, NAV)) for y in np.arange(.05, h * 1.1, .185)]
    if k: return
    if num: g = ret(x - .02, .24 * h, x + .21, .41 * h, .02); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.020)); letra_m(c, num, x + .095, .325 * h, .105, '#2E2028', esp=0)
    g = pol([(x - .13, -.07), (x + .13, -.07), (x, .13)]); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.020))
def gorro(c, p):
    """round striped cap without a brim"""
    tau = math.radians(15 + (p.hp or 0)); q = solido([(.425, .045), (.435, -.05), (.420, -.19)], tau); c.drawPath(q, F(CLA[1], 1, gl((-.45, 0), (.45, 0), list(CLA[:3]), [0, .45, 1]))); c.save(); c.clipPath(q, doAntiAlias=True); [c.drawPath(pol(anel(.43, y, tau, 40, -95, 95), False), S(.062, NAV)) for y in (.005, -.115)]; c.restore(); c.drawPath(q, S(E)); a = pol(anel(.420, -.19, tau)); c.drawPath(a, F('#FFFFFF')); c.drawPath(a, S(E * .85)); a = pol(anel(.20, -.192, tau)); c.drawPath(a, S(.045, NAV))
B.HAT['gorro'] = gorro; B.YH['gorro'] = -.285
quepe_g = elenco._troca(B.quepe, {'#2C4E92': '#2E7A50', '#3E66B2': '#4CA872', '#213C74': '#1E5638', '#3D67B4': '#3E9464', '#4E7CCB': '#62BE8A', '#3560AA': '#347E56'}, 'quepe_g'); B.HAT['quepe_g'] = quepe_g; B.YH['quepe_g'] = B.YH.get('quepe', -.3) - .075
VDF = ('#5CBE86', '#2E8A58', '#236C44', '#124028')
def farda_g(c, w, h, t, k):
    """green uniform: gold buttons, red tie, belt, medals"""
    a, b = w; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.2), F(VDF[1], 1, gl((-b, 0), (b, 0), list(VDF), [0, .25, .64, 1]))); x = t * .6; c.drawLine(-b * 1.3, .76 * h, b * 1.3, .76 * h, S(.150)); c.drawLine(-b * 1.3, .76 * h, b * 1.3, .76 * h, S(.115, '#4A3040'))
    if k: return
    g = ret(x - .07, .70 * h, x + .07, .82 * h, .015); c.drawPath(g, F('#FFC83E')); c.drawPath(g, S(.018)); g = pol([(x - .12, -.05), (x + .12, -.05), (x, .30 * h)]); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.016)); g = pol([(x - .035, .02), (x + .035, .02), (x + .05, .20 * h), (x, .28 * h), (x - .05, .20 * h)]); c.drawPath(g, F('#E8303A')); c.drawPath(g, S(.012)); [botao(c, x, y * h, .026, '#FFD04A') for y in (.40, .55)]
    for i, cr in enumerate(('#E8303A', '#3E8AE0', '#FFC83E')): X = x + .15 + i * .075; c.drawPath(ret(X - .026, .26 * h, X + .026, .33 * h), F(cr)); c.drawPath(ret(X - .026, .26 * h, X + .026, .33 * h), S(.010)); c.drawPath(el(X, .375 * h, .030, .030), F('#FFD86A')); c.drawPath(el(X, .375 * h, .030, .030), S(.012))
    [(c.drawPath(ret(s * a * .80 - .09, -.035, s * a * .80 + .09, .035, .01), F('#FFC83E')), c.drawPath(ret(s * a * .80 - .09, -.035, s * a * .80 + .09, .035, .01), S(.014))) for s in (-1, 1)]
_P = dict(roupa=listras_p, chapeu='gorro', manga=NAV, calca=NAV, bigode=None, topo=None)
EL['preso'] = D(EL['viz1'], cab='#E08A2E', cab2='#A85A14', w=(.235, .290), h=.93, perna=.11, **dict(_P, roupa=lambda *a: listras_p(*a, num='347')))
EL['diret'] = D(EL['vinc'], roupa=farda_g, chapeu='quepe_g', cab='#3A2A30', cab2='#201418', w=(.345, .490), h=.98, perna=.15, bigode=('#3A2A30', 1.46, 'morsa'), topo=None, manga=VDF[1], calca='#3A3650')
EL['dirpre'] = D(EL['diret'], roupa=listras_p, chapeu='gorro', manga=NAV, calca=NAV)
EL['novo'] = D(EL['diret'], cab='#E8C04A', cab2='#B88A1E', w=(.215, .265), h=1.14, perna=.10, bigode=('#E8C04A', 1.1, 'guidao'))
EL['pr1'] = D(EL['preso'], roupa=listras_p, cab='#4A3428', cab2='#2E2018', w=(.33, .43), h=1.10, perna=.14, barba='#4A3428', barbat=['#6A4E3C', '#4A3428', '#2E2018'])
EL['pr2'] = D(EL['preso'], roupa=listras_p, cab='#CFCACF', cab2='#A09AA4', w=(.215, .275), h=.82, bigode=('#D9D6D8', 1.3, 'morsa'))
EL['pr3'] = D(EL['preso'], roupa=listras_p, cab='#2A2230', cab2='#14101A', w=(.225, .265), h=1.12, bigode=('#1E1826', .95, 'escova'))
EL['pr4'] = D(EL['preso'], roupa=listras_p, cab='#C2542A', cab2='#8A3414', w=(.26, .345), h=.90, bigode=('#C2542A', 1.15, 'guidao'))
B.HAT['quepe_a'] = B.quepe; B.YH['quepe_a'] = B.YH.get('quepe', -.3) - .07; EL['polz'] = D(EL['polic2'], chapeu='quepe_a')
EL['guardaz'] = D(EL['polz'], bigode=('#5A3E2C', 1.1, 'escova'), cab='#5A3E2C', cab2='#38261A')
# ---------------------------------------------------------------- bare feet
_sap1 = B.sapato; _PN = [False]
def _sapato_n(c, P, pe, ang=0., k=1., cor='#5A3A34'):
    if not _PN[0]: return _sap1(c, P, pe, ang, k, cor)
    s = 1 if pe >= 0 else -1; q = max(.45, abs(pe)); c.save(); c.translate(float(P[0]), float(P[1])); c.scale(k * 1.1 * s, k * 1.1)
    if ang: x0 = .105 if ang > 0 else -.045; c.translate(x0, 0); c.rotate(ang); c.translate(-x0, 0)
    L = .19 * q; g = cur([(-.055, -.10), (.030, -.105), (.07 * q + .02, -.075), (L, -.055), (L + .02, -.01), (L * .5, .008), (-.05, .004), (-.066, -.03)], True, .7); c.drawPath(g, S(.040)); c.drawPath(g, F('#FFFFFF', 1, gl((0, -.1), (0, .02), ['#FFFFFF', '#F2EAF2'], None)))
    for i in range(4): X = L + .012 - i * .036 * (1.2 - q * .3); r = .026 if i == 0 else .019; c.drawPath(el(X, -.044 - (.010 if i == 0 else 0), r, r), S(.026)); c.drawPath(el(X, -.044 - (.010 if i == 0 else 0), r, r), F('#FFFFFF'))
    c.restore()
B.sapato = _sapato_n
class Pessoa(AtorC):
    """actor that knows its face (s.p), can turn purple (roxo) and go barefoot (nu)"""
    def __init__(s, *a, nu=False, **k): s.nu = nu; super().__init__(*a, **k)
    def desenho(s, q): r = super().desenho(q); s.p = r[1]; return r
    def _pinta(s, c, p, Hc):
        _PN[0] = s.nu(p.q) if callable(s.nu) else s.nu
        try: super()._pinta(c, p, Hc)
        finally: _PN[0] = False
def _P0(nome, U0, sem0):
    def f(P, K, caras, q0, q1, U=U0, **k): return Pessoa(nome, P if isinstance(P, list) or callable(P) else [(q0, P)], K, caras, q0, q1, U=U, sem=k.pop('sem', sem0), **k)
    return f
preso = _P0('preso', .62, 2); diret = _P0('diret', .64, 4); dirpre = _P0('dirpre', .64, 4); novo = _P0('novo', .62, 7)
def creme(c, s, q):
    """whipped cream and a crumb on the mustache"""
    p = s.p
    if p.nuca: return
    v = (p.vira or 0) * 1.12; y = .205 + (p.sobe or 0) * .8; c.save(); c.rotate(p.ang or 0)
    for x, dy, r in ((-.17, .02, .062), (-.09, -.015, .056), (.18, .03, .060), (.10, .0, .046)): g = el(v + x, y + dy, r, r * .85); c.drawPath(g, S(.030)); c.drawPath(g, F('#FFFFFF', 1, gl((0, y - .05), (0, y + .08), ['#FFFFFF', '#FFE2EC'], None)))
    g = el(v - .13, y - .060, .036, .036); c.drawPath(g, F('#E8202E')); c.drawPath(g, S(.020)); c.restore()
# ---------------------------------------------------------------- sugar
BRA_ = ('#FFFFFF', '#F6F4F2', '#D6D0DA')
def saco_a(c, x, y, k=1., ang=0., cheio_=1., deita=False):
    """white paper sack of sugar with an open mouth on top; (x, y) = its middle"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); b = .04 * (1 - cheio_); g = cur([(-.25, -.36), (-.29, -.05), (-.30 - b, .30), (-.24, .40), (.24, .40), (.30 + b, .30), (.29, -.05), (.25, -.36)], True, .45); c.drawPath(g, F(BRA_[1], 1, gl((-.3, 0), (.3, 0), list(BRA_), [0, .5, 1]))); c.save(); c.clipPath(g, doAntiAlias=True); (c.drawPath(ret(-.15, -.4, .13, .5), F(_R[1], 1, gl((-.15, 0), (.13, 0), list(_R), None))), c.save(), c.translate(-.01, .06), c.rotate(-90), letra_m(c, 'SUGAR', 0, 0, .165, '#FFFFFF', esp=0), c.restore()) if deita else (c.drawPath(ret(-.4, -.06, .4, .20), F(_R[1], 1, gl((-.3, 0), (.3, 0), list(_R), None))), letra_m(c, 'SUGAR', 0, .07, .128, '#FFFFFF', esp=0)); [c.drawPath(cur(L_), S(.016, '#B8B0C0')) for L_ in ([(-.18, -.30), (-.20, -.18), (-.15, -.10)], [(.20, -.28), (.16, -.16)], [(-.22, .28), (-.10, .33)], [(.12, .30), (.22, .26)])]; c.restore(); c.drawPath(g, S(.046))
    g = pol([(-.25, -.36), (-.20, -.44), (-.13, -.40), (-.06, -.45), (.02, -.40), (.10, -.45), (.17, -.40), (.25, -.36), (.15, -.31), (-.15, -.31)]); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.036)); c.restore()
_R = ('#FF8A78', '#E8402E', '#B82A20')
def mao_saco(k=1.15, ang=lambda q: 0., dx=0., dy=0., quando=lambda q: True, cheio_=lambda q: 1., deita=False):
    """sack in both hands; the lip of the sack is kept in s.boca_s (canvas units)"""
    def f(c, s, q):
        if not quando(q): return
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2 + [dx, dy]; an = ang(q); saco_a(c, float(m[0]), float(m[1]), k, an, cheio_(q), deita); r = math.radians(an); s.boca_s = (float(m[0]) + k * (.42 * math.sin(r)), float(m[1]) - k * .42 * math.cos(r))
        for h in (a, b): g = el(float(h[0]), float(h[1]), .085, .078); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.030))
    return f
def acucar_voa(Q, q, A, B_, q0, q1, dur=11, n=7, esp=.05, tam=.018, seed=1, arco=.05):
    """white grains of sugar on their way from A to B (world points or functions of the frame)"""
    L = []
    for a in range(max(q0, q - dur - 4), min(q, q1) + 1):
        r = random.Random(seed * 1013 + a)
        for j in range(n):
            t = (q - a) / (dur * r.uniform(.85, 1.15))
            if not 0 <= t <= 1: continue
            P0, P1 = (np.array(X(a) if callable(X) else X, float) for X in (A, B_)); u = t * t * .75 + .25 * t; w = P0 + (P1 - P0) * np.array([t, t, u]) + np.array([r.uniform(-1, 1) * esp * (.35 + t), r.uniform(-.5, .5) * esp, 4 * arco * t * (1 - t)]); p, z, f = proj(q, w)
            if z > .4: L.append((float(p[0]), float(p[1]), f / z * tam * r.uniform(.6, 1.7), r.choice(('#FFFFFF', '#FFFFFF', '#DCEBFF'))))
    Q.pinta(lambda c: ([c.drawPath(ret(x - k * 1.4, y - k * 1.4, x + k * 1.4, y + k * 1.4, k * .4), F('#5A6A9A', .5)) for x, y, k, _ in L], [c.drawPath(ret(x - k, y - k, x + k, y + k, k * .3), F(cr)) for x, y, k, cr in L]))
def colher(lado='D', k=1., ang=lambda q: 0., cheia=lambda q: True):
    """metal spoon with sugar on it"""
    def f(c, s, q):
        x, y = mao_de(s, lado); sg = 1 if lado == 'D' else -1; c.save(); c.translate(x, y); c.scale(sg * k, k); c.rotate(ang(q)); c.drawLine(-.06, .03, .30, -.12, S(.070)); c.drawLine(-.06, .03, .30, -.12, S(.034, '#C8D2E2')); g = el(.40, -.15, .125, .062); c.drawPath(g, F('#DCE4F0')); c.drawPath(g, S(.036))
        if cheia(q): g = cur([(.29, -.16), (.36, -.25), (.45, -.25), (.51, -.16)], True, .7); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.030)); s.ponta = (x + sg * k * .40, y - k * .2)
        c.restore(); g = el(x, y, .080, .075); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.030))
    return f
def pote2(c, x, y, k=1., f=1., ang=0.):
    """glass jar with sugar, f = how full"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); g = ret(-.20, -.24, .20, .26, .06); c.drawPath(g, F('#CFEAF6', .55)); c.save(); c.clipPath(g, doAntiAlias=True); yt = .26 - .46 * f; c.drawPath(cur([(-.3, yt + .02), (0, yt - .03), (.3, yt + .02), (.3, .4), (-.3, .4)], True, .4), F('#FFFFFF')); c.restore(); c.drawPath(g, S(.044)); c.drawPath(ret(-.17, -.32, .17, -.23, .02), F('#E8402E')); c.drawPath(ret(-.17, -.32, .17, -.23, .02), S(.036)); c.drawLine(-.13, -.14, -.13, .10, S(.030, '#FFFFFF', .9)); c.restore()
def mao_pote(k=1., f=lambda q: 1., dy=-.02):
    def g_(c, s, q):
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; pote2(c, float(m[0]), float(m[1]) + dy, k, f(q))
        for h in (a, b): g = el(float(h[0]), float(h[1]), .085, .078); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.030))
    return g_
# ---------------------------------------------------------------- things to trade
def cobertor(k=1., quando=lambda q: True, dy=-.05):
    """folded red blanket on both arms"""
    def f(c, s, q):
        if not quando(q): return
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2 + [0, dy]; c.save(); c.translate(float(m[0]), float(m[1])); c.scale(k, k)
        for i, y in enumerate((.10, -.03, -.16)): g = ret(-.44 + .015 * i, y - .075, .44 - .01 * i, y + .070, .06); c.drawPath(g, F('#D8503E', 1, gl((0, y - .08), (0, y + .08), ['#F0755E', '#C8402E'], None))); c.drawPath(g, S(.040)); c.drawLine(.22, y - .06, .22, y + .055, S(.05, '#FFF0D8'))
        c.restore()
        for h in (a, b): g = el(float(h[0]), float(h[1]) + .06, .085, .078); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.030))
    return f
def bota(c, k=1., cor=('#8A5E4E', '#5A3A34', '#3C2428')):
    """one brown shoe, sole at y = 0, toe to +x"""
    c.save(); c.scale(k, k); g = cur([(-.34, -.06), (-.33, -.46), (-.05, -.48), (.02, -.28), (.34, -.24), (.46, -.08)], True, .5); c.drawPath(g, F(cor[1], 1, gl((0, -.5), (0, 0), list(cor), None))); c.drawPath(g, S(.065)); g = ret(-.40, -.09, .50, .01, .03); c.drawPath(g, F('#2A1A20')); [c.drawLine(-.06 + i * .10, -.38 + i * .06, .05 + i * .10, -.30 + i * .05, S(.035, '#E8D2B8')) for i in range(3)]; c.restore()
def mao_botas(k=.62, quando=lambda q: True):
    def f(c, s, q):
        if not quando(q): return
        for l, sg in (('E', -1), ('D', 1)): x, y = mao_de(s, l); c.save(); c.translate(x + sg * .02, y + .20 * k); c.rotate(sg * 6 + 5 * math.sin(q * .3)); c.scale(sg, 1); bota(c, k); c.restore(); g = el(x, y - .02, .080, .075); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.030))
    return f
# ---------------------------------------------------------------- door handle, hammer, papers
LTO = ('#FFE9A0', '#F2B23A', '#B87A22')
def macan(c, x, y, k=1., ang=0., gira=0.):
    """brass door handle seen from the front: plate, keyhole, curved lever to the left"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); g = ret(-.085, -.32, .085, .32, .05); c.drawPath(g, F(LTO[1], 1, gl((-.08, 0), (.08, 0), list(LTO), None))); c.drawPath(g, S(.046)); [c.drawPath(el(0, y_, .020, .020), F('#8A5A18')) for y_ in (-.25, .25)]; c.drawPath(el(0, .10, .030, .030), F('#2E2028')); c.drawPath(pol([(-.018, .11), (.018, .11), (.028, .18), (-.028, .18)]), F('#2E2028')); c.save(); c.translate(0, -.10); c.rotate(gira); L_ = [(0, 0), (-.14, .012), (-.30, -.004), (-.40, -.045)]; c.drawPath(cur(L_), S(.150)); c.drawPath(cur(L_), S(.088, LTO[1])); c.drawPath(cur([(a, b - .018) for a, b in L_]), S(.024, LTO[0])); c.drawPath(el(0, 0, .085, .085), F(LTO[1], 1, gr((-.03, -.03), .1, list(LTO), None))); c.drawPath(el(0, 0, .085, .085), S(.040)); c.restore(); c.restore()
def mao_mac(lado='D', k=1., quando=lambda q: True, ang=lambda q: 0., dy=-.24, dx=0.):
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); macan(c, x + dx, y + dy * k, k, ang(q)); g = el(x, y, .090, .080); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.032))
    return f
def marr(c, x, y, ang, k=1., quebrada=False):
    """sledge hammer held at (x, y), handle points to ang (0 = up, + = right)"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); L_ = -.95 if not quebrada else -.52; c.drawLine(0, .22, 0, L_, S(.135)); c.drawLine(0, .22, 0, L_, S(.085, '#D89A56')); c.drawLine(-.018, .2, -.018, L_, S(.020, '#F6C88A'))
    if quebrada: g = pol([(-.05, L_), (-.02, L_ - .12), (.0, L_ - .02), (.03, L_ - .14), (.05, L_)]); c.drawPath(g, F('#F6C88A')); c.drawPath(g, S(.030))
    else: cabeca_m(c, 0, L_ - .02)
    c.restore()
def cabeca_m(c, x=0., y=0., k=1.):
    c.save(); c.translate(x, y); c.scale(k, k); g = ret(-.27, -.14, .27, .14, .03); c.drawPath(g, F('#8A96B0', 1, gl((0, -.14), (0, .14), ['#C8D2E4', '#8A96B0', '#566080'], None))); c.drawPath(g, S(.050)); [(c.drawPath(ret(s * .27 - .035, -.165, s * .27 + .035, .165, .02), F('#A8B4CC')), c.drawPath(ret(s * .27 - .035, -.165, s * .27 + .035, .165, .02), S(.040))) for s in (-1, 1)]; c.restore()
def mao_marr(ang, k=1., lado='D', quebrada=lambda q: False, dois=True):
    def f(c, s, q):
        x, y = mao_de(s, lado); an = ang(q); marr(c, x, y, an, k, quebrada(q)); r = math.radians(an); s.cabm = (x + .97 * k * math.sin(r) + .20 * k * math.cos(r), y - .97 * k * math.cos(r) + .20 * k * math.sin(r))
        for l in (('E', 'D') if dois else (lado,)): h = mao_de(s, l); g = el(h[0], h[1], .090, .080); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.032))
    return f
def recibo(lado='D', quando=lambda q: True, k=1.):
    """long shop receipt"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); c.save(); c.translate(x, y); c.rotate(3 * math.sin(q * .16)); c.scale(k, k); n = 9; g = pol([(-.34, -.62), (.34, -.62), (.34, .40)] + [(.34 - (i + .5) * .68 / n, .46 if i % 2 == 0 else .40) for i in range(n)] + [(-.34, .40)]); c.drawPath(g, F('#FFFFFF', 1, gl((0, -.6), (0, .4), ['#FFFFFF', '#EDE8F0'], None))); c.drawPath(g, S(.044)); letra_m(c, '100 LB', 0, -.40, .158, '#2E2028', esp=0); letra_m(c, 'SUGAR', 0, -.18, .158, '#E8303A', esp=0); c.drawLine(-.26, -.04, .26, -.04, S(.016, '#8A8496')); letra_m(c, 'WARDEN', 0, .10, .112, '#2E7A50', esp=0); [c.drawLine(-.24 + i * .040, .22, -.24 + i * .040, .34, S(.010 + .010 * (i * 7 % 3), '#2E2028')) for i in range(13)]; c.restore(); g = el(x - .02, y + .42 * k, .088, .080) if False else el(x, y, .088, .080); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.030))
    return f
def pudim(c, k=1., q=0, colh=0.):
    """caramel pudding on a plate and a spoon that goes into it (colh 0..1)"""
    c.save(); c.scale(k, k); w = .02 * math.sin(q * .5); g = el(0, .36, .62, .12); c.drawPath(g, F('#8AD4E8')); c.drawPath(g, S(.045)); g = cur([(-.42, .34), (-.36 + w, .02), (-.28 + w * 2, -.24), (.28 + w * 2, -.24), (.36 + w, .02), (.42, .34), (0, .42)], True, .5); c.drawPath(g, F('#FFD878', 1, gl((-.4, 0), (.4, 0), ['#FFEBA8', '#FFD468', '#E8A83A'], None))); c.drawPath(g, S(.050)); g = cur([(-.29 + w * 2, -.20), (-.20 + w * 2, -.30), (.20 + w * 2, -.30), (.30 + w * 2, -.20), (.31 + w, -.06), (.20 + w, -.12), (.12 + w, .02), (.0 + w, -.12), (-.12 + w, -.04), (-.22 + w, -.14), (-.31 + w, -.04)], True, .6); c.drawPath(g, F('#A8501A')); c.drawPath(g, S(.040))
    y = -.95 + .55 * colh; c.save(); c.translate(.08 + w * 2, y); c.drawLine(0, -.30, 0, .26, S(.090)); c.drawLine(0, -.30, 0, .26, S(.045, '#C8D2E2')); c.save(); c.clipRect(skia.Rect.MakeLTRB(-1, -2, 1, -.24 - y)) if colh > .2 else None; g = el(0, .36, .095, .15); c.drawPath(g, F('#DCE4F0')); c.drawPath(g, S(.040)); c.restore(); c.restore(); c.restore()
def canudo(c, x0, y0, x1, y1, w, q=0, chupa=1.):
    """striped straw between two screen points, water runs up when chupa > 0"""
    a, b = np.array([x0, y0], float), np.array([x1, y1], float); d = b - a; L_ = float(np.hypot(*d)) + 1e-6; c.drawLine(x0, y0, x1, y1, S(w * 1.7)); c.drawLine(x0, y0, x1, y1, S(w, '#FFFFFF')); n = int(L_ / (w * 1.6))
    for i in range(n): t0 = ((i + (q * .12) * chupa) % n) / n; t1 = min(1., t0 + .5 / n); p, r = a + d * t0, a + d * t1; c.drawLine(*map(float, p), *map(float, r), S(w * .96, '#FF5A6A', 1., True))
def gota_a(c, r, cor=('#D8F4FF', '#5AC0F0', '#2E86C8')):
    """fat drop of water with a glint, unit r"""
    g = cur([(0, -r * 1.35), (r * .72, -r * .20), (r * .78, r * .42), (0, r * .95), (-r * .78, r * .42), (-r * .72, -r * .20)], True, .8); c.drawPath(g, F(cor[1], 1, gl((-r, -r), (r, r), list(cor), None))); c.drawPath(g, S(r * .13, '#1E4A7A')); c.drawPath(cur([(-r * .42, r * .05), (-r * .40, r * .36), (-r * .15, r * .60)]), S(r * .15, '#FFFFFF', .9))
def bate_m(Q, q, s, a, k=1., seed=0):
    """star and sparks where the head of the sledge hammer of actor s hits in frame a (call it after s.desenha)"""
    t = q - a
    if t == 0 or not hasattr(s, 'batem'): s.batem = getattr(s, 'batem', {})
    if not 0 <= t < 14 or not hasattr(s, 'cabm'): return
    if a not in s.batem: s.batem[a] = s.m.tela(np.array(s.cabm, float) + s.Hc)
    x, y = map(float, s.batem[a]); D_ = s.m.D * k; r = random.Random(seed + a)
    if t < 7: Q.estrela(x, y, D_ * .95 * (1 - t / 7.), '#FFF2B0', 1., t * 14, 8, .05)
    L = [(r.uniform(-2.6, -.3), r.uniform(.5, 1.3)) for _ in range(12)]
    def f(c):
        for an, v in L: u = (t + 1) / 14.; X, Y = x + math.cos(an) * v * D_ * 1.5 * u, y + math.sin(an) * v * D_ * 1.5 * u + D_ * 1.4 * u * u; X0, Y0 = x + math.cos(an) * v * D_ * 1.5 * (u - .10), y + math.sin(an) * v * D_ * 1.5 * (u - .10) + D_ * 1.4 * (u - .10) ** 2; c.drawLine(X0, Y0, X, Y, S(D_ * .05 * (1 - u), '#FFC23E')); c.drawLine(X0, Y0, X, Y, S(D_ * .022 * (1 - u), '#FFFFFF'))
    Q.pinta(f)
