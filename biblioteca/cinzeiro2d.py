# cinzeiro2d.py : the wedding on the plane: groom with a top hat that can be lifted, tilted and worn too high (AtorN), bride with veil, smoker, loud man, ground man with paddles whose beard grows; steel ashtray, cigarette, cushion, block of ash on the hair, PEOPLE WHO CRAWL (engat), smoke behind a plane, plane without a wing
from dedo2d import *
from dedo2d import _polo, _H
from carro2d import fraque
from coelho2d import fogo
from livro2d import pinta_luz
from livro2d import tom
from elevador2d import grito_t
from escada2d import cintila
from tampa2d import AtorP
from cinzeiro_medidas import *
import bonecos as B
lisa = plano.lisa
# ---------------------------------------------------------------- cast
def cart_n(c, p, h=.50):
    """black silk top hat with a red band"""
    tau = math.radians(10 + (p.hp or 0)); fo = anel(.555, 0, tau, 60, curl=.085); pr = ('#2E2B3A', '#6A6680', '#17151F')
    q = pol(fo); c.drawPath(q, F(pr[0], 1, gl((-.5, 0), (.5, 0), [pr[2], pr[1], pr[0], pr[2]], [0, .35, .65, 1]))); c.drawPath(q, S(E)); c.drawPath(pol(anel(.535, -.006, tau, 50, -88, 88, curl=.082), False), S(.018, '#8A86A4'))
    q = solido([(.375, 0), (.368, -h * .4), (.405, -h)], tau); c.drawPath(q, F(pr[0], 1, gl((-.4, 0), (.4, 0), ['#5A566E', '#8A86A4', '#3E3A4C', '#2A2736', '#1A1822'], [0, .22, .40, .62, 1]))); c.save(); c.clipPath(q, doAntiAlias=True); c.drawPath(faixa_anel(.385, .0, .380, -.115, tau), F('#E2343E', 1, gl((-.38, 0), (.38, 0), ['#A81E2A', '#FF6A6A', '#E2343E', '#8E1824'], [0, .3, .6, 1]))); c.drawPath(pol(anel(.380, -.118, tau, 30, -90, 90), False), S(.014)); c.restore(); c.drawPath(q, S(E))
    if tau > .05: t = pol(anel(.405, -h, tau)); c.drawPath(t, F('#46425A')); c.drawPath(t, S(E * .75))
from bonecos import anel, solido, faixa_anel, forma, membro, perna, pano
B.HAT['cart_n'] = cart_n; B.YH['cart_n'] = -.300
EL['gnv'] = D(EL['vinc'], roupa=fraque(('#5A5C80', '#363858', '#262842', '#12121F'), '#E2343E', '#FFFFFF'), chapeu='cart_n', cab='#B8642A', cab2='#7E3E14', bigode=('#A85A24', .95, 'guidao'), topo=-.262, cabk=.45, w=(.25, .325), h=.97)
EL['noi2'] = D(EL['moderna'], roupa=lambda *a: vestido(*a, cor=('#FFFFFF', '#FFF6F8', '#E8D8E6', '#C0A8C0')), cab='#3A2622', cab2='#241614', chapeu=None, topo=-.262, cabk=.5, h=1.22, w=(.22, .38), manga='#FFF8FB', calca='#F1E4F0')
B._tm.update({'#FFF8FB': ('#C9B8D4', '#FFF8FB', '#FFFFFF'), '#F1E4F0': ('#B8A4C4', '#F1E4F0', '#FFFFFF')})   # white sleeves stay white
EL['gordo'] = D(EL['vinc'], roupa=_polo(('#A6E08A', '#5CB04A', '#448E34', '#28561A')), cab='#8A8490', cab2='#5E5866', w=(.33, .45), h=1.0, perna=.14, **dict(_H, bigode=('#8A8490', 1.25, 'morsa')))
EL['fumo'] = D(EL['vinc'], roupa=lambda *a: simples(*a, cor=('#FF9A5A', '#E2622A', '#B0441A', '#6A240A'), botoes='#FFE07A', bolso=True), cab='#2A2024', cab2='#161014', w=(.26, .34), h=.97, **dict(_H, bigode=('#2A2024', 1.05, 'guidao')))
for _i, (_b, _t) in enumerate(((None, None), ('#6A4630', ['#8E6244', '#6A4630', '#46301F']))): EL['sin%d' % _i] = D(EL['oper'], roupa=colete(AMA), chapeu='cap_am', bigode=('#6A4630', 1.05, 'morsa'), barba=_b, barbat=_t, cab='#6A4630', cab2='#46301F')
class AtorN(AtorP):
    """actor whose hat moves: chap(q) -> (dx, dy, turn, lift) in heads (dy up = negative)"""
    def __init__(s, *a, chap=None, **k): s.chapf = chap; super().__init__(*a, **k)
    def desenho(s, q):
        r = super().desenho(q)
        if s.chapf: x = s.chapf(q); r[1].solta = tuple(x[:3]); r[1].hdy = x[3] if len(x) > 3 else 0.
        return r
def senta_n(nome, x, y, K, caras, q0, q1, U=.56, chap=None, **k):
    """groom in a plane seat with a hat that moves"""
    k.setdefault('Lp', 1.12); K = {a: dict(d) for a, d in K.items()}; a0 = min(K)
    for a, d in K.items():
        if a == a0: d.setdefault('ag', .52); d.setdefault('fr', -10)
        else: d.get('ag') is not None and d.__setitem__('ag', d['ag'] + .52)
    return AtorN(nome, [(q0, (x, y - .04, .02))], K, caras, q0, q1, U=U, pes='sentado', sombra=0, anda=False, chap=chap, **k)
def veu2(c, s, q):
    """bun, veil and its folds behind the head"""
    b = .04 * math.sin(q * .09); g = cur([(-.26, -.58), (-.62 + b, .02), (-.72 + b, 1.0), (-.34, 1.22), (.34, 1.22), (.72 + b, 1.0), (.62 + b, .02), (.26, -.58)], True, .7); c.drawPath(g, F('#FFFFFF', .80)); c.drawPath(g, S(.024, '#C0A8C8', .9)); [c.drawPath(cur([(x * .4, -.5), (x * .85 + b, .2), (x + b, 1.1)]), S(.014, '#D8C4DC', .8)) for x in (-.55, .55)]; g = el(0, -.55, .19, .17); c.drawPath(g, F('#3A2622')); c.drawPath(g, S(E * .9))
def flores(c, s, q):
    """crown of flowers"""
    c.save(); c.rotate(s.p.ang or 0); v = (s.p.vira or 0) * .4
    for i in range(6): x, y = -.33 + .132 * i + v, -.395 - .075 * math.sin((i + .5) / 6 * math.pi); cr = ('#FF8AA8', '#FFFFFF', '#FFC83E')[i % 3]; [c.drawPath(el(x + .042 * math.cos(a), y + .042 * math.sin(a), .038, .038), F(cr)) for a in np.arange(5) * 1.257]; c.drawPath(el(x, y, .076, .076), S(.012, '#8A6A7A', .8)); c.drawPath(el(x, y, .026, .026), F('#FFE07A' if cr != '#FFC83E' else '#E2622A'))
    c.restore()
def noiva_s(x, y, K, caras, q0, q1, **k):
    """bride in a seat"""
    return senta('noi2', x, y, K, caras, q0, q1, sem=7, tras=veu2, frente=junta(flores, k.pop('frente', None)), **k)
def relogio_p(lado='E'):
    """small wrist watch"""
    def f(c, s, q): x, y = mao_de(s, lado); e = np.array(s.J['c' + lado]); u = e - np.array([x, y]); u = u / (np.hypot(*u) + 1e-6); p = np.array([x, y]) + u * .15; c.drawPath(el(float(p[0]), float(p[1]), .075, .075), F('#FFC83E')); c.drawPath(el(float(p[0]), float(p[1]), .075, .075), S(.024)); c.drawPath(el(float(p[0]), float(p[1]), .050, .050), F('#FFFFFF')); c.drawLine(float(p[0]), float(p[1]), float(p[0]), float(p[1]) - .036, S(.014)); c.drawLine(float(p[0]), float(p[1]), float(p[0]) + .026, float(p[1]), S(.014))
    return f
# ---------------------------------------------------------------- things
def cig2(c, x, y, ang=0., k=1., aceso=1., q=0):
    """cigarette: mouth end at (x, y), burning end to +x"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); g = ret(0, -.040, .36, .040, .012); c.drawPath(g, F('#FFFFFF')); c.drawPath(ret(0, -.040, .11, .040, .012), F('#F0943A')); c.drawPath(ret(.335, -.040, .385, .040, .012), F('#8A8490')); c.drawPath(ret(0, -.040, .385, .040, .012), S(.026))
    if aceso > 0: v = .75 + .25 * math.sin(q * .5); c.drawPath(el(.385, 0, .075, .075), F('#FF8A2E', .40 * v * aceso)); c.drawPath(ret(.36, -.036, .395, .036, .014), F('#FF5A1E')); c.drawPath(el(.383, 0, .016, .022), F('#FFE07A', v))
    c.restore()
def cinz2(c, x, y, k=1., ang=0., aba=1., cinza=True, brilho=0.):
    """steel ashtray seen from the front, open lid behind it, grey ash on top; about .62 heads wide"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); W = .036
    if aba > .05: g = ret(-.32, -.17 - .24 * aba, .32, -.12, .05); c.drawPath(g, F('#AEB8C8', 1, gl((-.3, 0), (.3, 0), ['#DCE4EE', '#AEB8C8', '#7E8A9E'], None))); c.drawPath(g, S(W)); c.drawPath(ret(-.24, -.15 - .18 * aba, .24, -.13, .03), F('#8A96AA'))
    if cinza and aba > .3: g = cur([(-.27, -.13), (-.20, -.22), (-.08, -.24), (.02, -.29), (.12, -.23), (.22, -.21), (.27, -.13)], True, .7); c.drawPath(g, F('#7E7888')); c.drawPath(g, S(W * .8)); [c.drawPath(el(a, b, .018, .014), F('#B8B2C0')) for a, b in ((-.14, -.19), (.03, -.24), (.13, -.18), (-.03, -.18))]; c.save(); c.translate(.10, -.22); c.rotate(-62); c.drawPath(ret(0, -.030, .17, .030, .01), F('#F0943A')); c.drawPath(ret(0, -.030, .17, .030, .01), S(W * .7)); c.restore()
    g = ret(-.33, -.16, .33, .19, .06); c.drawPath(g, F('#C4CEDC', 1, gl((-.33, -.1), (.33, .15), ['#F4F8FC', '#C4CEDC', '#8894A8', '#B4C0D0'], [0, .35, .8, 1]))); c.drawPath(g, S(W)); g = ret(-.235, -.075, .235, .125, .03); c.drawPath(g, F('#3A4256')); c.drawPath(g, S(W * .6)); c.drawPath(ret(-.17, -.005, .13, .055, .01), F('#FFFFFF')); c.drawPath(ret(-.17, -.005, -.08, .055, .01), F('#F0943A')); c.drawPath(ret(.13, -.005, .165, .055, .01), F('#FF5A3A')); c.drawPath(cur([(-.28, -.08), (-.27, -.12), (-.20, -.125)]), S(.022, '#FFFFFF', .9)); c.restore()
def mao_cinz(k=1., dy=-.02, quando=lambda q: True, ang=lambda q: 0., aba=1.):
    """ashtray in both hands (use as meio=)"""
    def f(c, s, q):
        if not quando(q): return
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; cinz2(c, float(m[0]), float(m[1]) + dy, k, ang(q), aba)
    return f
def so_cinz(lado='D', k=.9, quando=lambda q: True, dy=-.12, aba=0.):
    def f(c, s, q):
        if quando(q): x, y = mao_de(s, lado); cinz2(c, x, y + dy, k, 0., aba, cinza=aba > .3)
    return f
def almofada_c(k=1., dy=-.10):
    """new ashtray on a red velvet cushion with golden tassels, in both hands"""
    def f(c, s, q):
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; c.save(); c.translate(float(m[0]), float(m[1]) + dy); c.scale(k, k); g = cur([(-.62, -.02), (-.50, -.15), (0, -.18), (.50, -.15), (.62, -.02), (.52, .13), (0, .18), (-.52, .13)], True, .7)
        for sg in (-1, 1): c.drawLine(sg * .60, .0, sg * .64, .20, S(.075)); c.drawLine(sg * .60, .0, sg * .64, .20, S(.045, '#FFC83E'))
        c.drawPath(g, F('#D8283A', 1, gl((0, -.18), (0, .18), ['#FF6A74', '#D8283A', '#8E1424'], None))); c.drawPath(g, S(E)); c.drawPath(cur([(-.50, .06), (0, .11), (.50, .06)]), S(.026, '#FFC83E')); c.restore(); cinz2(c, float(m[0]), float(m[1]) + dy - .28 * k, .95 * k, 0., 0., False)
        s.novo = s.m.p0 + s.m.M @ (s.Hc + np.array([float(m[0]), float(m[1]) + dy - .30 * k]))
    return f
def bloco_cinza(mostra=lambda q: True):
    """the ash keeps the shape of the ashtray: a little grey block on the hair, with an old cigarette end in it"""
    def f(c, s, q):
        if not mostra(q): return
        c.save(); c.rotate(s.p.ang or 0); c.translate((s.p.vira or 0) * .5, -.455); g = cur([(-.33, .10), (-.30, -.02), (-.27, -.15), (-.16, -.175), (.0, -.165), (.15, -.18), (.26, -.15), (.30, -.02), (.33, .10), (.12, .055), (-.12, .055)], True, .35); c.drawPath(g, F('#8A8494', 1, gl((-.3, -.17), (.3, .1), ['#B4AEBC', '#8A8494', '#645E70'], None))); c.drawPath(g, S(E * .9)); r = random.Random(4)
        for i in range(22): c.drawPath(el(r.uniform(-.26, .26), r.uniform(-.14, .04), r.uniform(.008, .020), r.uniform(.006, .014)), F(r.choice(('#D8D2DE', '#5A5464', '#C4BECC'))))
        for x, y, k in ((-.40, .16, .030), (.38, .14, .026), (-.31, .20, .018), (.43, .21, .018), (.30, .22, .016)): c.drawPath(el(x, y, k, k * .8), F('#8A8494')); c.drawPath(el(x, y, k, k * .8), S(.012))
        c.save(); c.translate(.10, -.15); c.rotate(-68); c.drawPath(ret(0, -.034, .19, .034, .01), F('#F0943A')); c.drawPath(ret(0, -.034, .19, .034, .01), S(.024)); c.restore(); c.restore()
    return f
def aviao_ic(c, falta=True):
    """plane from above for a thought cloud, one wing torn off"""
    c.save(); c.rotate(20); W = .05; cr = '#F4F6FA'
    for s in (-1, 1):
        g = pol([(s * .10, -.12), (s * .74, .14), (s * .74, .26), (s * .10, .16)])
        if s > 0 and falta:
            p = S(.045, '#E8322E'); p.setPathEffect(skia.DashPathEffect.Make([.09, .07], 0)); c.drawPath(g, p); z = pol([(.10, -.12), (.17, -.09), (.13, -.02), (.19, .04), (.12, .09), (.17, .16), (.10, .16)]); c.drawPath(z, F(cr)); c.drawPath(z, S(W)); continue
        c.drawPath(g, F(cr)); c.drawPath(g, S(W))
    g = pol([(-.32, .50), (.32, .50), (.32, .58), (0, .52), (-.32, .58)]); c.drawPath(g, F('#EF6A4A')); c.drawPath(g, S(W)); g = cur([(0, -.66), (.13, -.44), (.12, .30), (.05, .58), (-.05, .58), (-.12, .30), (-.13, -.44)], True, .8); c.drawPath(g, F(cr, 1, gl((-.13, 0), (.13, 0), ['#FFFFFF', '#CFD8E6'], None))); c.drawPath(g, S(W)); c.drawPath(cur([(-.07, -.47), (0, -.52), (.07, -.47)]), S(.05, '#2E3A5E')); c.restore()
def raquetes(c, s, q):
    """two orange paddles"""
    for l in 'ED': x, y = mao_de(s, l); e = np.array(s.J['c' + l]); u = np.array([x, y]) - e; u = u / (np.hypot(*u) + 1e-6); a = math.degrees(math.atan2(u[1], u[0])) + 90; c.save(); c.translate(x, y); c.rotate(a); c.drawLine(0, .08, 0, -.20, S(.085)); c.drawLine(0, .08, 0, -.20, S(.045, '#3A3650')); g = el(0, -.42, .21, .25); c.drawPath(g, F('#FF7A2A', 1, gl((-.2, -.6), (.2, -.2), ['#FFB05A', '#FF7A2A', '#D8501A'], None))); c.drawPath(g, S(E)); c.drawPath(el(0, -.42, .11, .14), S(.035, '#FFFFFF', .9)); c.restore()
def fones_o(c, s, q):
    p = s.p; c.save(); c.rotate(p.ang or 0); [(c.drawPath(ret(sg * .47 - .085, -.10, sg * .47 + .085, .16, .06), F('#E2403E')), c.drawPath(ret(sg * .47 - .085, -.10, sg * .47 + .085, .16, .06), S(E * .9))) for sg in (-1, 1)]; c.restore()
# ---------------------------------------------------------------- people on hands and knees
def engat(Q, q, P, U, nome, fase, l=1, cara='foco', tras=None, frente=None, chap=None, olha=(0, 0), ang=0., vira=None, mao=None, pisca=(), prof=True):
    """somebody crawls sideways (l = +1 to the right on the screen). fase = steps so far; P = point on the floor under the belly"""
    ch = EL[nome]; h, w = ch.h * .86, ch.w; a = 2 * math.pi * fase; bob = .022 * math.sin(2 * a); O = np.array([.34 * l, -.70 + bob]); Hq = np.array([-.42 * l, -.62 - bob * .6]); cf = dict(CARA_[cara]) if isinstance(cara, str) else dict(cara); cf.setdefault('s', (0, 0)); cf['s'] = tuple(cf['s']) if len(cf['s']) == 4 else (*cf['s'], *cf['s']); cf['g'] = olha
    if any(abs(q - k) < 2 for k in pisca) and cf.get('o') not in ('feliz', 'dorme'): cf['o'] = 'fecho'
    p = D(ang=ang + 2.5 * math.sin(a * 2 + .6), vira=(.13 * l if vira is None else vira), sobe=.02, q=q, cara=cf, reb=(1, 1, 0, 1), hp=2)
    if chap: x = chap(q); p.solta = tuple(x[:3]); p.hdy = x[3] if len(x) > 3 else 0.
    Hd = np.array([.80 * l, -1.05 + bob * 1.4]); s_ = D(p=p, J={}, Hc=Hd)
    def braco_(c, f, w_):
        x = O[0] + .10 * l + .20 * l * math.sin(f); y = -.045 - .13 * max(0., math.cos(f)); B_ = np.array([x, y]); 
        if mao and w_ == 1: B_ = np.array(mao(q))
        J = (O + B_) / 2 + np.array([-.10 * l, .02]); membro(c, tuple(O + [0, .06]), tuple(B_), 0, .060, .060, joelho=tuple(J), ab=.25, manga=pano(ch)[0])
    def perna_(c, f): kx = Hq[0] + .06 * l + .17 * l * math.sin(f); K_ = np.array([kx, -.075 - .06 * max(0., math.cos(f))]); perna(c, tuple(Hq + [0, .10]), tuple(K_ + [-.44 * l, .02]), 0, -l, .062, TR, tuple(K_), 0., pano(ch)[1])
    def fn(c):
        braco_(c, a + math.pi, 0); perna_(c, a); (tras and tras(c, s_, q, O, Hq, l)); c.save(); c.translate(float(O[0] + .09 * l), float(O[1])); c.rotate(math.degrees(math.atan2(Hq[1] - O[1], Hq[0] - O[0])) - 90); f = forma(w, h, bool(ch.sino)); c.save(); c.clipPath(f, doAntiAlias=True); ch.roupa(c, w, h, .0, None); c.restore(); c.drawPath(f, S(E)); c.restore(); perna_(c, a + math.pi); braco_(c, a, 1); c.save(); c.translate(float(Hd[0]), float(Hd[1])); cabeca(c, ch, p); frente and frente(c, s_, q); c.restore()
    return sprite(Q, q, P, U, fn, (-1.7, 1.7, -2.6, .25), sombra=.35, prof=prof, frente=.25)
from ator import CARA as CARA_
def veu_eng(c, s, q, O, Hq, l):
    """veil that lies over the back of somebody who crawls"""
    b = .03 * math.sin(q * .3); g = cur([(.86 * l, -1.60), (.38 * l, -1.42), (-.10 * l, -1.08 + b), (-.70 * l, -.98), (-.98 * l, -.40 - b), (-.60 * l, -.34), (.0, -.62), (.55 * l, -.80)], True, .8); c.drawPath(g, F('#FFFFFF', .82)); c.drawPath(g, S(.024, '#C0A8C8', .9))
# ---------------------------------------------------------------- smoke that stays behind a plane
def rastro_f(Q, q, P, q0, q1, vx=.17, sobe=.030, tam=.55, seed=3, cor=('#4A4254', '#6E6476', '#958A9A')):
    """dark puffs that stream away from world point P(q) (the camera flies with the plane)"""
    r = random.Random(seed); L = []
    for k in range(max(q0, q - 62), min(q, q1) + 1, 2):
        rr = random.Random(seed * 77 + k); t = q - k; w = np.array(P(k), float) + [vx * t, .0, sobe * t + rr.uniform(-.012, .012) * t]; p, z, f = proj(q, w); L.append((float(p[0]), float(p[1]), f / z * tam * (.35 + .030 * t) * rr.uniform(.8, 1.2), max(0., min(1., (62 - t) / 24.)), cor[k // 2 % 3]))
    def fn(c):
        for x, y, k, a, cr in L[::1]: c.drawPath(el(x, y, k, k * .92), S(max(2., k * .16), '#2A2434', a * .8))
        for x, y, k, a, cr in L: c.drawPath(el(x, y, k, k * .92), F(cr, a)); c.drawPath(el(x - k * .25, y - k * .28, k * .5, k * .42), F('#FFFFFF', .14 * a))
    Q.pinta(fn)
