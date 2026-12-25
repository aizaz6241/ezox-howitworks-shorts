# torre2d.py : people and things of the tower story: waiter with a tray of soup, old engineer behind the red door (eyes, arm with a spoon in the hatch), rich lady with a suitcase of money, men with hammers, keyhole mask, permit, wind
from hotel2d import *
from aviao2d import _H
from cidade2d import marreta
from navio2d import fones
from torre_medidas import *
import elenco as _E2
LARJ = ('#FFC48A', '#F2923E', '#C8641E'); VINHO = ('#C85A78', '#98304E', '#74203A', '#45101F')
def garcom(c, w, h, t, k):
    """white shirt, black waistcoat, red bow tie, long white apron"""
    a, b = w; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.3), F('#FFFFFF', 1, gl((-b, 0), (b, 0), ['#FFFFFF', '#F6F1F2', '#D6CCDA'], None))); x = t * .6
    if k: c.drawPath(ret(-b * 1.3, -.06, b * 1.3, .74 * h), F('#2E2A3A', 1, gl((-b, 0), (b, 0), ['#4E4860', '#2E2A3A', '#1A1722'], None))); [c.drawPath(cur([(-x, .72 * h), (-x + s * .15, .80 * h), (-x + s * .12, .66 * h)], True, .7), F('#FFFFFF')) or c.drawPath(cur([(-x, .72 * h), (-x + s * .15, .80 * h), (-x + s * .12, .66 * h)], True, .7), S(.016)) for s in (-1, 1)]; return
    for s in (-1, 1): q = pol([(x + s * .10, -.06), (s * b * 1.4, -.10), (s * b * 1.4, .76 * h), (x + s * .03, .76 * h), (x + s * .015, .42 * h)]); c.drawPath(q, F('#2E2A3A', 1, gl((-b, 0), (b, 0), ['#544E68', '#302C3E', '#1C1926'], None))); c.drawPath(q, S(.016))
    [botao(c, x + .05, y * h, .017, '#EBC552') for y in (.50, .62)]; q = ret(-b * 1.3, .72 * h, b * 1.3, h * 1.3, .0); c.drawPath(q, F('#FFFFFF', 1, gl((-b, 0), (b, 0), ['#FFFFFF', '#FBF7F4', '#DDD3E0'], None))); c.drawLine(-b * 1.3, .72 * h, b * 1.3, .72 * h, S(.036)); c.drawLine(-b * 1.3, .735 * h, b * 1.3, .735 * h, S(.018, '#CFC4D4'))
    for s in (-1, 1): q = pol([(x, .045), (x + s * .135, -.025), (x + s * .135, .125)]); c.drawPath(q, F('#E8322E', 1, gl((x - .1, 0), (x + .1, .1), ['#FF7A6A', '#E8322E', '#A81E22'], None))); c.drawPath(q, S(.020))
    c.drawPath(el(x, .05, .032, .038), F('#C8262A')); c.drawPath(el(x, .05, .032, .038), S(.016))
def robe(c, w, h, t, k):
    """burgundy velvet jacket with golden collar, cream shirt, pocket pencils"""
    a, b = w; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.3), F(VINHO[1], 1, gl((-b, 0), (b, 0), list(VINHO), [0, .28, .66, 1]))); x = t * .6
    if k: c.drawPath(cur([(-t * .4, 0), (-t * .5, .5 * h), (-t * .4, h)]), S(.016, VINHO[3])); return
    q = pol([(x - .11, -.05), (x + .11, -.05), (x + .02, .52 * h), (x - .02, .52 * h)]); c.drawPath(q, F('#FFF4DC')); [botao(c, x, y * h, .012, '#C8A860') for y in (.16, .28, .40)]
    for s in (-1, 1): q = pol([(x + s * .09, -.10), (x + s * .22, -.03), (x + s * .19, .22 * h), (x, .60 * h), (x + s * .06, .24 * h)]); c.drawPath(q, F('#F2C04A', 1, gl((x - .2, 0), (x + .2, 0), ['#FFE28A', '#F2C04A', '#C08A1E'], None))); c.drawPath(q, S(.018))
    [botao(c, x + .07, y * h, .024, '#FFE08A') for y in (.68, .84)]; g = ret(x + .13, .30 * h, x + .27, .46 * h, .01); c.drawPath(g, F(VINHO[2])); c.drawPath(g, S(.016)); [c.drawLine(x + .16 + i * .035, .33 * h, x + .16 + i * .035, .18 * h, S(.022, k_)) for i, k_ in enumerate(('#FFD23E', '#4AA8E8', '#E8544A'))]
def _plumas(c, p):
    """huge lady's hat with feathers"""
    tau = math.radians(10 + (p.hp or 0)); y = -.24
    for a, l, cr in ((-62, .80, '#FF8AB4'), (-38, .95, '#FFD23E'), (-16, .82, '#5AC8E0')):
        c.save(); c.translate(-.12, y - .16); c.rotate(a + 4 * math.sin(p.q * .13 + a)); g = cur([(0, 0), (-.13, -l * .4), (-.10, -l * .85), (.04, -l), (.13, -l * .75), (.10, -l * .3)], True, .8); c.drawPath(g, F(cr)); c.drawPath(g, S(E * .8)); c.drawLine(0, 0, .02, -l * .85, S(.016, '#FFFFFF', .8)); c.restore()
    g = pol(anel(.80, y, tau, 50, curl=.10)); c.drawPath(g, F('#8A3AA0', 1, gl((-.8, 0), (.8, 0), ['#C070D8', '#8A3AA0', '#54206A'], None))); c.drawPath(g, S(E)); g = cur([(-.40, y + .02), (-.38, y - .26), (0, y - .36), (.38, y - .26), (.40, y + .02), (0, y + .09)], True, .7); c.drawPath(g, F('#A04ABA', 1, gl((-.4, 0), (.4, 0), ['#D88AEC', '#A04ABA', '#642A7A'], None))); c.drawPath(g, S(E)); c.drawPath(cur([(-.40, y - .04), (0, y + .04), (.40, y - .04)]), S(.075, '#FFD23E')); c.drawPath(el(.26, y - .05, .085, .085), F('#FF5A7A')); c.drawPath(el(.26, y - .05, .085, .085), S(.022))
B.HAT['plumas'] = _plumas; B.YH['plumas'] = -.27
def pele_g(c, w, h, t, k):
    """purple dress, white fur collar, pearls"""
    vestido(c, w, h, t, k, ('#D07AE0', '#A648BC', '#80308E', '#4C1858')); b = w[1]; r = random.Random(2); P = [(x, .02 + .10 * math.cos(x * 5)) for x in np.linspace(-b * 1.2, b * 1.2, 9)]; [c.drawPath(el(x, y, .085, .075), S(.030)) for x, y in P]; [c.drawPath(el(x, y, .085, .075), F('#FFFFFF')) for x, y in P]
    if not k: [(c.drawPath(el(t * .6 + .10 * math.cos(a), .10 + .13 * math.sin(a), .022, .022), F('#FFF6E0')), c.drawPath(el(t * .6 + .10 * math.cos(a), .10 + .13 * math.sin(a), .022, .022), S(.010))) for a in np.linspace(.2, 2.94, 7)]
EL['garc'] = D(EL['vinc'], roupa=garcom, cab='#33262A', cab2='#1E1518', w=(.235, .295), h=1.0, perna=.10, **dict(_H, bigode=('#33262A', .95, 'guidao')))
EL['velho_t'] = D(EL['vinc'], roupa=robe, cab='#F4F0F4', cab2='#C8C0CE', w=(.27, .355), h=.96, perna=.11, **dict(_H, bigode=('#FFFFFF', 1.25, 'morsa'), barba='#F2EEF4', barbat=['#FFFFFF', '#F2EEF4', '#C2BACA'], cabk=.7))
EL['rica'] = D(EL['moderna'], roupa=pele_g, chapeu='plumas', cab='#F0C24A', cab2='#B8862A', topo=None, cabk=.6, h=1.14, w=(.225, .38), sino=1)
EL['mart1'] = D(EL['trab1'], chapeu='capazul', w=(.30, .36)); EL['mart2'] = D(EL['trab2'], bigode=('#8A4A24', 1.2, 'morsa'), w=(.32, .42)); EL['mart3'] = D(EL['ajud'], w=(.29, .36)); EL['mart4'] = D(EL['riso3'], roupa=lambda *a: simples(*a, cor=('#FF9A6A', '#E8643A', '#B84420', '#7A260E'), cinto='#3A2A24'), chapeu='plana', bigode=('#2E2428', 1.1, 'guidao')); EL['chefe_m'] = D(EL['juiz2'], chapeu='coco', roupa=lambda *a: terno(*a, cor=('#5A7A9A', '#3A5876', '#284058', '#16263A')), w=(.34, .47), h=1.0, bigode=('#5A4A44', 1.3, 'morsa'))
# ---------------------------------------------------------------- soup
def sopa(c, x, y, k=1., q=0, fria=False, vento=0., ang=0., vapor=1.):
    """silver tray with a big white soup bowl. Origin = middle of the tray (on the palm)"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    if vapor > .02 and not fria:
        for i, dx in enumerate((-.17, .02, .20)):
            u = (q * .035 + i * .33) % 1; P = [(dx + vento * j * .10 * (1 + j * .3) + .05 * math.sin(q * .16 + i * 2 + j * 1.3), -.50 - j * .12 - .10 * u) for j in range(5)]; c.drawPath(cur(P), S(.075, '#FFFFFF', .62 * vapor * (1 - .5 * u))); c.drawPath(cur(P[1:]), S(.035, '#FFFFFF', .8 * vapor * (1 - .5 * u)))
    g = el(0, 0, .60, .085); c.drawPath(g, F('#C8D2E0', 1, gl((-.6, 0), (.6, 0), ['#FFFFFF', '#C8D2E0', '#8492A8'], None))); c.drawPath(g, S(.036)); c.drawPath(cur([(-.50, -.01), (0, .045), (.50, -.01)]), S(.016, '#FFFFFF', .8))
    b = cur([(-.42, -.36), (-.40, -.18), (-.24, -.04), (.24, -.04), (.40, -.18), (.42, -.36)], False, .7); b.close(); cr = ['#FFFFFF', '#F4F2F6', '#C2BCD0'] if not fria else ['#F0FAFF', '#CDE6F4', '#8AB4D4']; c.drawPath(b, F('#FFFFFF', 1, gl((-.42, 0), (.42, 0), cr, None))); c.save(); c.clipPath(b, doAntiAlias=True); c.drawPath(cur([(-.43, -.20), (0, -.11), (.43, -.20)]), S(.045, '#3E7CD8')); c.restore(); c.drawPath(b, S(.036))
    for s in (-1, 1): c.drawPath(cur([(s * .41, -.28), (s * .54, -.28), (s * .50, -.17), (s * .37, -.17)]), S(.062)); c.drawPath(cur([(s * .41, -.28), (s * .54, -.28), (s * .50, -.17), (s * .37, -.17)]), S(.030, '#F4F2F6'))
    g = el(0, -.36, .42, .085); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.034)); g = el(0, -.355, .36, .062); s_ = LARJ if not fria else ('#D8F0FA', '#A8D4EA', '#6AA0C4'); c.drawPath(g, F(s_[1], 1, gl((-.3, 0), (.3, 0), list(s_), None))); c.drawPath(g, S(.018, s_[2])); [c.drawPath(el(a, b_, .035, .014), F('#6AB04A' if not fria else '#F4FCFF')) for a, b_ in ((-.16, -.36), (.05, -.375), (.17, -.345))]
    if fria: [(c.drawPath(pol([(a - .035, -.32), (a + .035, -.32), (a, -.32 + l)]), F('#E4F6FF')), c.drawPath(pol([(a - .035, -.32), (a + .035, -.32), (a, -.32 + l)]), S(.018, '#4A86B0'))) for a, l in ((-.33, .20), (-.20, .12), (-.06, .23), (.10, .14), (.23, .24), (.35, .13))]
    c.restore()
def tem_sopa(lado='E', k=.80, fria=lambda q: False, vento=lambda q: 0., quando=lambda q: True, ang=lambda q: 0., vapor=lambda q: 1., dy=-.045):
    """tray on one raised palm"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); sopa(c, x, y + dy, k, q, fria(q), vento(q), ang(q) + 2 * math.sin(q * .21), vapor(q)); g = el(x, y + .01, .072, .060); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.024))
    return f
def pano_b(lado='D'):
    """white napkin over the forearm"""
    def f(c, s, q): a, b = np.array(s.J['c' + lado], float), np.array(s.J[lado], float); m = a + (b - a) * .55; w = .04 * math.sin(q * .3); g = cur([(float(m[0]) - .11, float(m[1]) - .05), (float(m[0]) + .11, float(m[1]) - .05), (float(m[0]) + .13 + w, float(m[1]) + .36), (float(m[0]) - .08 + w, float(m[1]) + .40)], True, .5); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.028)); c.drawLine(float(m[0]) - .09 + w * .7, float(m[1]) + .28, float(m[0]) + .11 + w * .7, float(m[1]) + .25, S(.020, '#E8322E'))
    return f
def vento2(Q, q, q0, q1, n=9, seed=1, y=(200, 1250), vel=46, dir_=1, a=.55):
    """gusts of wind: long curved white strokes that run over the picture"""
    if not q0 <= q < q1: return
    r = random.Random(seed); L = []
    for j in range(n): per = r.uniform(26, 44); f0 = r.uniform(0, per); u = ((q + f0) % per) / per; Y = r.uniform(*y); c_ = r.uniform(160, 420); X = -300 + u * 1700; X = X if dir_ > 0 else 1080 - X; L.append((X, Y, c_, math.sin(u * math.pi) * a, r.uniform(-26, 26), r.random() < .4))
    def f(c):
        for X, Y, c_, al, b, gira in L:
            P = [(X - dir_ * c_, Y + b), (X - dir_ * c_ * .5, Y - b * .4), (X, Y)]
            if gira: P += [(X + dir_ * 46, Y - 22), (X + dir_ * 26, Y - 58), (X - dir_ * 6, Y - 40)]
            c.drawPath(cur(P), S(7, '#FFFFFF', al))
    Q.pinta(f)
# ---------------------------------------------------------------- the hatch in the door
def fenda(Q, q, u, humor='bravo', colher=0., fala=0., olha=(0., 0.), frente=.10):
    """the old man behind the hatch: eyes, white brows, nose; colher 0..1 = arm with a spoon that comes out. u = how open the hatch is"""
    if u < .06: return
    def f(c):
        g = ret(-.226, -.112, .226, .112, .01); c.save(); c.clipPath(g, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(-.3, -.2, .3, .2), F('#5A2A1E', 1, gl((0, -.12), (0, .12), ['#8A4A26', '#4A2018'], None))); dy = .16 * (1 - min(1, u)); pisca = (q % 47) in (0, 1, 2)
        c.save(); c.translate(0, dy); p = el(0, .03, .235, .20); c.drawPath(p, F('#FFFFFF', 1, gl((-.2, 0), (.2, 0), ['#FFFFFF', '#FBF6F6', '#D8CEDA'], None))); c.drawPath(p, S(.012))
        for s in (-1, 1):
            e = el(s * .082, .0, .058, .056); c.drawPath(e, F('#FFFFFF')); c.drawPath(e, S(.010)); 
            if pisca: c.drawLine(s * .082 - .05, .0, s * .082 + .05, .0, S(.014))
            else: c.drawPath(el(s * .082 + olha[0] * .022, .004 + olha[1] * .02, .019, .021), F(TR)); c.drawPath(el(s * .082 + olha[0] * .022 - .006, -.004 + olha[1] * .02, .006, .006), F('#FFFFFF'))
            i = .034 if humor == 'bravo' else -.018; b = [(s * .020, -.058 + i), (s * .08, -.082 + .006 * math.sin(q * .3)), (s * .165, -.066 - i * .6)]; c.drawPath(cur(b), S(.058)); c.drawPath(cur(b), S(.040, '#F4F0F6'))
        c.drawPath(el(0, .062, .030, .036), F('#FFE6DC')); c.drawPath(el(0, .062, .030, .036), S(.010)); [c.drawPath(cur([(0, .098), (s * .07, .092 - .02 * fala), (s * .16, .118)]), S(.050)) for s in (-1, 1)]; [c.drawPath(cur([(0, .098), (s * .07, .092 - .02 * fala), (s * .16, .118)]), S(.034, '#FFFFFF')) for s in (-1, 1)]; c.restore(); c.restore(); c.drawPath(g, S(.012))
        if colher > .02:
            k = colher; x = .10; y = .085; c.save(); c.translate(x, y); c.rotate(8 + 5 * math.sin(q * .35)); c.scale(k, k); c.drawLine(0, 0, .04, .11, S(.105)); c.drawLine(0, 0, .04, .11, S(.082, VINHO[1])); c.drawLine(.036, .115, .046, .135, S(.105)); c.drawLine(.036, .115, .046, .135, S(.082, '#F2C04A')); g = el(.055, .18, .042, .038); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.012)); c.drawLine(.055, .18, -.16, .16, S(.026)); c.drawLine(.055, .18, -.16, .16, S(.014, '#D8E0EC')); g = el(-.20, .158, .055, .032); c.drawPath(g, F('#D8E0EC')); c.drawPath(g, S(.012)); c.drawPath(el(-.20, .153, .040, .018), F(LARJ[1])); c.restore()
    parede(Q, q, (FEN[0], .0, FEN[2]), 1., f, (-.5, .5, -.35, .5), vol=False, frente=frente)
def brilho_f(Q, q, P, r, a=.8, cor='#FFC860'): cone_luz(Q, q, P, r, cor, a)
# ---------------------------------------------------------------- lady, crowd, men with hammers
def mala_d(aberta=lambda q: 1.):
    """suitcase full of bank notes held in both hands"""
    def f(c, s, q):
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; u = aberta(q); c.save(); c.translate(float(m[0]), float(m[1]) - .02); c.rotate(4 * math.sin(q * .15)); W_ = .56
        if u > .05: h_ = .50 * u; g = ret(-W_, -.12 - h_, W_, -.10, .05); c.drawPath(g, F('#8A4A26', 1, gl((0, -.6), (0, -.1), ['#C87A44', '#8A4A26'], None))); c.drawPath(g, S(E)); g2 = ret(-W_ + .07, -.12 - h_ + .06, W_ - .07, -.12, .03); c.drawPath(g2, F('#E8536A'))
        if u > .4:
            for j in range(3):
                for i in range(4): x, y = -.40 + i * .265 + .03 * (j % 2), -.10 - j * .085 * u; g = ret(x - .13, y - .10, x + .13, y + .02, .012); c.drawPath(g, F('#7AD08A', 1, gl((0, y - .1), (0, y), ['#B0EEB8', '#5AB86E'], None))); c.drawPath(g, S(.020)); c.drawLine(x, y - .10, x, y + .02, S(.05, '#FFF4C8')); c.drawPath(el(x, y - .04, .025, .025), S(.012, '#2E7A44'))
        g = ret(-W_, -.10, W_, .26, .05); c.drawPath(g, F('#B8683A', 1, gl((0, -.1), (0, .26), ['#D88A54', '#A85A2E'], None))); c.drawPath(g, S(E)); [c.drawLine(x, -.10, x, .26, S(.075, '#6A3418')) for x in (-.36, .36)]; [(c.drawPath(ret(x - .05, -.04, x + .05, .05, .01), F('#FFD23E')), c.drawPath(ret(x - .05, -.04, x + .05, .05, .01), S(.018))) for x in (-.36, .36)]; u <= .05 and c.drawPath(cur([(-.12, -.10), (-.10, -.20), (.10, -.20), (.12, -.10)]), S(.05)); c.restore()
        for h in (a, b): g = el(float(h[0]), float(h[1]) + .10, .065, .055); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.024))
    return f
def notas(Q, q, P, q0, q1, n=12, seed=0, sobe=1.2):
    """bank notes that flutter away"""
    r = random.Random(seed); L = []
    for j in range(n):
        a = q0 + r.uniform(0, (q1 - q0) * .7); t = (q - a) / 30.
        if 0 <= t < 1.3: w = np.array(P, float) + [r.uniform(-.8, .8) * t + .12 * math.sin(t * 7 + j), r.uniform(-.5, .1) * t, sobe * r.uniform(.6, 1.2) * t - .55 * t * t]; p, z, f = proj(q, w); L.append((p, f / z * .075, 40 * math.sin(t * 5 + j), min(1, (1.3 - t) * 3))) if z > .4 else None
    Q.pinta(lambda c: [(c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(a), c.scale(1, .4 + .6 * abs(math.cos(a * .05))), c.drawPath(ret(-k, -k * .5, k, k * .5, 2), F('#8ADC98', al)), c.drawPath(ret(-k, -k * .5, k, k * .5, 2), S(k * .12, '#1E5A34', al)), c.drawPath(el(0, 0, k * .24, k * .24), S(k * .10, '#2E7A44', al)), c.restore()) for p, k, a, al in L])
def jornal_q(txt=("WHO'S", 'UP THERE?')):
    """newspaper turned to the lens with a headline"""
    def f(c, s, q):
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; c.save(); c.translate(float(m[0]), float(m[1]) - .10); c.rotate(3 * math.sin(q * .13)); W_, H_ = .60, .44; g = ret(-W_, -H_, W_, H_, .01); c.drawPath(g, F('#FFFBEE', 1, gl((-W_, 0), (W_, 0), ['#FFFFFF', '#FFFBEE', '#E4DCD4'], None))); c.drawPath(g, S(.036)); letra_m(c, txt[0], 0, -.27, .22, '#2A2632', esp=0); letra_m(c, txt[1], 0, -.06, .165, '#D8322E', esp=0); [c.drawLine(-W_ + .06, v, -.06, v, S(.020, '#9A92A0')) for v in (.12, .20, .28, .36)]; g = ret(.02, .09, W_ - .06, .37, .01); c.drawPath(g, F('#A8C8E8')); c.drawPath(pol([(.24, .37), (.27, .20), (.285, .11), (.30, .20), (.33, .37)]), F('#8A4A30')); [(c.drawPath(el(sg * W_, .06, .065, .058), F('#FFFFFF')), c.drawPath(el(sg * W_, .06, .065, .058), S(.022))) for sg in (-1, 1)]; c.restore()
        for h in (): g = el(float(h[0]), float(h[1]), .06, .055); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.022))
    return f
def luneta_m(lado='D'):
    """small brass spyglass at the eye"""
    def f(c, s, q):
        x, y = mao_de(s, lado); p = s.p; e = np.array([(p.vira or 0) + .14, .0 + (p.sobe or 0)]); d = np.array([x, y - .04]) - e; L = np.hypot(*d) + 1e-6; u = d / L
        for a, b, w, k in ((0, .30, .105, '#E8AE4A'), (.26, .58, .145, '#C8843E'), (.54, .92, .185, '#E8AE4A')): c.drawLine(*map(float, e + u * a), *map(float, e + u * b), S(w + .04)); c.drawLine(*map(float, e + u * a), *map(float, e + u * b), S(w, k))
        g = el(x, y, .062, .055); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.022))
    return f
def licenca(rasga=lambda q: 0., txt=('PERMIT', '20 YEARS')):
    """big paper roll held in both hands; rasga 0..1 tears it in two"""
    def f(c, s, q):
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; u = rasga(q); W_, H_ = .50, .50
        for sg in (-1, 1):
            c.save(); h = a if sg < 0 else b; c.translate(float(m[0] + (h[0] - m[0]) * u * 1.0), float(m[1] + (h[1] - m[1]) * u) + .16); c.rotate(sg * 24 * u); z = [(0 + .04 * (i % 2) * (u > 0), -H_ + i * .125) for i in range(9)]; g = pol([(sg * W_, -H_)] + z + [(sg * W_, H_)]); c.drawPath(g, F('#FFF6DC')); 
            if u <= 0: c.restore(); continue
            c.drawPath(g, S(.034)); c.save(); c.clipPath(g, doAntiAlias=True); letra_m(c, txt[0], 0, -.24, .17, '#7A5A3A', esp=0); letra_m(c, txt[1], 0, .02, .172, '#D8322E', esp=0); c.restore(); c.restore()
        if u <= 0: c.save(); c.translate(float(m[0]), float(m[1]) + .16); g = ret(-W_, -H_, W_, H_, .0); c.drawPath(g, F('#FFF6DC', 1, gl((-W_, 0), (W_, 0), ['#FFFDF0', '#FFF6DC', '#E8D8B4'], None))); c.drawPath(g, S(.036)); letra_m(c, txt[0], 0, -.26, .17, '#7A5A3A', esp=0); letra_m(c, txt[1], 0, -.02, .172, '#D8322E', esp=0); [c.drawLine(-.34, v, .34 - .1 * i, v, S(.022, '#B8A080')) for i, v in enumerate((.17, .25, .33))]; c.drawPath(el(.32, .36, .085, .085), F('#D8322E')); c.drawPath(el(.32, .36, .085, .085), S(.022)); [(c.drawPath(ret(-W_ - .05, v - .055, W_ + .05, v + .055, .05), F('#E8D0A0')), c.drawPath(ret(-W_ - .05, v - .055, W_ + .05, v + .055, .05), S(.030))) for v in (-H_, H_)]; [(c.drawPath(el(sg * W_, -.05, .065, .058), F('#FFFFFF')), c.drawPath(el(sg * W_, -.05, .065, .058), S(.022))) for sg in (-1, 1)]; c.restore()
        for h in ((a, b) if u > 0 else ()): g = el(float(h[0]), float(h[1]), .06, .055); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.022))
    return f
def cronometro(lado='E'):
    def f(c, s, q): x, y = mao_de(s, lado); relogio(c, x, y - .12, .16, 0, 0, seg=(q * 1.4) % 60)
    return f
# ---------------------------------------------------------------- keyhole, bed that is not there, bat
def fechadura(Q, q, x=540, y=760, r=430, treme=1.):
    """everything black but a keyhole"""
    dx, dy = 6 * math.sin(q * .17) * treme, 5 * math.sin(q * .23 + 1) * treme
    def f(c):
        g = skia.Path(); g.addCircle(x + dx, y + dy, r); g2 = pol([(x + dx - r * .42, y + dy + r * .55), (x + dx + r * .42, y + dy + r * .55), (x + dx + r * .78, y + dy + r * 2.05), (x + dx - r * .78, y + dy + r * 2.05)]); u = skia.Op(g, g2, skia.PathOp.kUnion_PathOp); fora = skia.Path(); fora.addRect(skia.Rect.MakeLTRB(-10, -10, 1090, 1930)); m = skia.Op(fora, u, skia.PathOp.kDifference_PathOp); c.drawPath(m, F('#0E0810')); c.drawPath(u, S(26, '#7A4A1C')); c.drawPath(u, S(9, '#F2BE5A', .8))
    Q.pinta(f)
def cama_pont(Q, q, P, w, l, h, q0, q1, cor='#FFFFFF'):
    """dashed outline of a bed that is not there. P = middle of the floor area"""
    if not q0 <= q < q1: return
    x, y, z = P; a, b = w / 2, l / 2; E3 = [((-a, -b, h), (a, -b, h)), ((a, -b, h), (a, b, h)), ((a, b, h), (-a, b, h)), ((-a, b, h), (-a, -b, h)), ((-a, -b, h), (-a, -b, 0)), ((a, -b, h), (a, -b, 0)), ((-a, -b, .08), (a, -b, .08)), ((-a, b, h), (-a, b, h + .6)), ((a, b, h), (a, b, h + .6)), ((-a, b, h + .6), (a, b, h + .6))]; k = min(1, (q - q0) / 9.); L = []
    for i, (u, v) in enumerate(E3):
        A, B_ = np.array(P, float) + u, np.array(P, float) + v
        for t in np.arange(0, 1, .14):
            if t < k: p, _, _ = proj(q, A + (B_ - A) * t); s, _, _ = proj(q, A + (B_ - A) * min(t + .085, 1)); L.append((p, s))
    Q.pinta(lambda c: [(c.drawLine(*map(float, p), *map(float, s), S(17, '#1A1420'))) for p, s in L] + [(c.drawLine(*map(float, p), *map(float, s), S(9, cor))) for p, s in L])
def morcego(c, q):
    """sleeping bat hanging upside down (thought icon)"""
    c.save(); c.rotate(5 * math.sin(q * .12)); c.drawLine(-.6, -.62, .6, -.62, S(.13)); c.drawLine(-.6, -.62, .6, -.62, S(.07, '#A8683A')); [c.drawLine(s * .09, -.60, s * .08, -.36, S(.055)) for s in (-1, 1)]
    for s in (-1, 1): g = cur([(s * .05, -.38), (s * .40, -.42), (s * .50, .05), (s * .34, .22), (s * .22, .10), (s * .06, .30)], True, .6); c.drawPath(g, F('#6A4A9A', 1, gl((0, -.4), (0, .3), ['#9A7AD0', '#4A2E78'], None))); c.drawPath(g, S(.050))
    g = el(0, -.04, .19, .32); c.drawPath(g, F('#54387E')); c.drawPath(g, S(.045)); g = el(0, .34, .25, .22); c.drawPath(g, F('#7A5AB0')); c.drawPath(g, S(.050)); [(c.drawPath(pol([(s * .08, .50), (s * .24, .74), (s * .24, .42)]), F('#7A5AB0')), c.drawPath(pol([(s * .08, .50), (s * .24, .74), (s * .24, .42)]), S(.040))) for s in (-1, 1)]; [c.drawPath(cur([(s * .16, .36), (s * .10, .32), (s * .04, .36)]), S(.035)) for s in (-1, 1)]; [c.drawPath(pol([(s * .05 - .025, .24), (s * .05 + .025, .24), (s * .05, .17)]), F('#FFFFFF')) for s in (-1, 1)]; c.restore()
def raio_e(Q, q, A, B_, seed=0, cor='#9AE4FF', w=9, n=9, amp=.16):
    """electric spark between two world points, new shape every second frame"""
    r = random.Random(seed * 31 + q // 2); a, za, f = proj(q, A); b, zb, _ = proj(q, B_)
    if za < .3 or zb < .3: return
    d = b - a; L = np.hypot(*d) + 1e-6; nn = np.array([-d[1], d[0]]) / L; P = [a + d * i / n + nn * (0 if i in (0, n) else r.uniform(-amp, amp) * L) for i in range(n + 1)]; g = pol([tuple(map(float, p)) for p in P], False); Q.pinta(lambda c: (c.drawPath(g, S(w * 3.2, cor, .35)), c.drawPath(g, S(w * 1.3, cor)), c.drawPath(g, S(w * .5, '#FFFFFF')))); Q.brilho(float(a[0]), float(a[1]), 70, cor, .5)
def ondas2(Q, q, P, q0, q1, r1=900, passo=11, vida=46, cor='#FFD84A', w=13):
    """radio rings that grow from a world point on the screen"""
    p, z, f = proj(q, P); L = []
    for a in range(q0, min(q, q1) + 1, passo):
        t = (q - a) / vida
        if 0 <= t < 1: L.append((30 + r1 * t, (1 - t) ** 1.2))
    Q.pinta(lambda c: [(c.drawCircle(float(p[0]), float(p[1]), r, S(w * 2.2, cor, .22 * a)), c.drawCircle(float(p[0]), float(p[1]), r, S(w * .8, '#FFF0B0', a))) for r, a in L])
