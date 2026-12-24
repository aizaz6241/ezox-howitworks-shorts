# aviao2d.py : people on a plane (passengers, crew, pajamas, eye mask) and drawn effects: thought bubble, parachute, sleeping head, letters Z, call light
from carro2d import *
import ator25 as _A25
from aviao_medidas import *
from mov import lisa, quica
class Ator(_A25.Ator2):
    """Ator that remembers the face state (s.p) for things worn on the head"""
    def desenho(s, q): r = super().desenho(q); s.p = r[1]; return r
def _lenco(c, t, cor='#FFC83E'):
    x = t * .6; q = pol([(x - .13, -.02), (x + .13, -.02), (x + .05, .10), (x - .05, .10)]); c.drawPath(q, F(cor)); c.drawPath(q, S(.016))
    for s in (-1, 1): q = pol([(x + .10, .03), (x + .20, .02 + s * .06), (x + .19, .10 + s * .05)]); c.drawPath(q, F(cor)); c.drawPath(q, S(.014))
VERM = ('#FF7A6E', '#E2403E', '#B82A34', '#6E1420'); MARI = ('#5A6CB0', '#34437E', '#263260', '#141A38')
def farda_f(c, w, h, t, k): vestido(c, w, h, t, k, VERM); (None if k else _lenco(c, t)); [c.drawLine(-w[1] * 1.3, .52 * h, w[1] * 1.3, .53 * h, S(.05, '#34437E'))]; None if k else [botao(c, t * .6, y * h, .016, '#FFE08A') for y in (.22, .34, .44)]
def farda_m(c, w, h, t, k):
    c.drawPath(ret(-w[1] * 1.2, -.35, w[1] * 1.2, h * 1.2), F('#FFFFFF', 1, gl((-w[1], 0), (w[1], 0), ['#FFFFFF', '#F4EFF2', '#D8CEDA'], None))); x = t * .6
    for s in (-1, 1): q = pol([(x + s * .02, .30 * h), (x + s * .15, -.06), (s * w[1] * 1.3, -.06), (s * w[1] * 1.3, h * 1.2), (x + s * .02, h * 1.2)]) if not k else ret(-w[1] * 1.3, -.1, w[1] * 1.3, h * 1.2); c.drawPath(q, F(VERM[1], 1, gl((-w[1], 0), (w[1], 0), list(VERM), None))); c.drawPath(q, S(.016))
    if not k: q = pol([(x - .045, .0), (x + .045, .0), (x + .055, .26 * h), (x, .33 * h), (x - .055, .26 * h)]); c.drawPath(q, F('#34437E')); c.drawPath(q, S(.014)); [botao(c, x, y * h, .015, '#FFE08A') for y in (.46, .60, .74)]
PIJ = ('#C4DCFF', '#94BCF4', '#7298D8', '#3E5E9A')
def pijama(c, w, h, t, k):
    simples(c, w, h, t, k, PIJ, bolso=False, botoes='#FFFFFF'); r = random.Random(4)
    for i in range(11):
        X, Y = r.uniform(-w[1], w[1]), r.uniform(.06, .95) * h; c.save(); c.translate(X, Y); c.rotate(i * 31); c.drawPath(pol([((.050 if j % 2 == 0 else .021) * math.cos(j * .628), (.050 if j % 2 == 0 else .021) * math.sin(j * .628)) for j in range(10)]), F('#FFF0A0')); c.restore()
def _moletom(cor):
    def f(c, w, h, t, k):
        simples(c, w, h, t, k, cor, botoes=None, bolso=False); x = t * .6
        if k: return
        c.drawPath(cur([(x - .20, -.05), (x - .13, .09), (x, .13), (x + .13, .09), (x + .20, -.05)]), S(.07, cor[3])); c.drawPath(cur([(x - .20, -.05), (x - .13, .09), (x, .13), (x + .13, .09), (x + .20, -.05)]), S(.045, cor[0])); [c.drawLine(x + s * .05, .13, x + s * .06, .30, S(.018, '#FFFFFF')) for s in (-1, 1)]; q = pol([(x - .17, .60 * h), (x + .17, .60 * h), (x + .23, .82 * h), (x - .23, .82 * h)]); c.drawPath(q, S(.016, cor[3]))
    return f
def _casq(c, p, cor=VERM):
    """little pillbox hat, tilted"""
    c.save(); c.translate(.10, -.10); c.rotate(10); q = ret(-.21, -.15, .21, .05, .05); c.drawPath(q, F(cor[1], 1, gl((-.2, 0), (.2, 0), [cor[0], cor[1], cor[2]], None))); c.drawPath(q, S(E * .9)); c.drawLine(-.20, .005, .20, .005, S(.030, '#FFC83E')); c.restore()
B.HAT['casq'] = _casq; B.YH['casq'] = -.36
_H = dict(bigode=None, topo=-.262, cabk=.45)
EL['eu'] = D(EL['vinc'], roupa=_moletom(('#FFE07A', '#F7BE2E', '#D8961A', '#8A5A0A')), cab='#6A4228', cab2='#42261A', w=(.25, .32), h=.95, **_H)
EL['vizinho'] = D(EL['vinc'], roupa=lambda *a: terno(*a, cor=('#8A9AC0', '#5E70A0', '#48587E', '#28324E')), cab='#9A949E', cab2='#6E6874', w=(.27, .36), h=.95, **dict(_H, bigode=('#8A8490', 1.1, 'morsa')))
EL['aero1'] = D(EL['moderna'], roupa=farda_f, chapeu='casq', cab='#3A2622', cab2='#241614', topo=-.262, cabk=.6, h=1.12, w=(.215, .33))
EL['aero2'] = D(EL['aero1'], cab='#E8A83E', cab2='#B87A1E'); EL['aero3'] = D(EL['aero1'], cab='#C2542A', cab2='#8A3414')
EL['com1'] = D(EL['vinc'], roupa=farda_m, cab='#2E2428', cab2='#1C1418', w=(.25, .315), h=.98, **_H); EL['com2'] = D(EL['com1'], cab='#8A5A34', cab2='#5E3A1E', bigode=('#7A4A26', 1., 'escova'))
EL['pij'] = D(EL['moderna'], roupa=pijama, chapeu='coque', cab='#3A2622', cab2='#241614', topo=-.262, cabk=.6, sino=None, h=.96, w=(.225, .30))
EL['senh'] = D(EL['xale'], roupa=lambda *a: vestido(*a, cor=('#C88AD8', '#9A5AB4', '#7A4292', '#4A2460')), topo=-.25); EL['guri'] = D(EL['pal'], roupa=_moletom(('#8AE08A', '#46B85A', '#2E9246', '#175A28')), chapeu='bone', cab='#D8702E', cab2='#A04A1A', h=.80); EL['corr'] = D(EL['velho1'], chapeu='plana', roupa=xadrez, bigode=('#5A3E2C', 1.05, 'guidao'))
CREW = ('aero1', 'com1', 'aero2', 'com2')
def senta(nome, x, y, K, caras, q0, q1, U=.56, **k):
    """someone in a plane seat (x, y = seat centre)"""
    k.setdefault('Lp', 1.12); K = {a: dict(d) for a, d in K.items()}; a0 = min(K)
    for a, d in K.items():
        if a == a0: d.setdefault('ag', .52); d.setdefault('fr', -13)
        else: d.get('ag') is not None and d.__setitem__('ag', d['ag'] + .52)
    return Ator(nome, [(q0, (x, y - .04, .02))], K, caras, q0, q1, U=U, pes='sentado', sombra=0, anda=False, **k)
def mascara_o(sobe=lambda q: 0., cor=('#5A6CD8', '#3A46A8')):
    """sleeping mask over the eyes; sobe(q) 0..1 = pushed up to the forehead"""
    def f(c, s, q):
        p = s.p; x = (p.vira or 0) * 1.05; u = sobe(q); y = .02 + (p.sobe or 0) - .30 * u; c.save(); c.rotate(p.ang or 0)
        c.drawPath(cur([(-.46, y - .03 - .02 * u), (x, y - .09), (.46, y - .03 - .02 * u)]), S(.075)); c.drawPath(cur([(-.46, y - .03 - .02 * u), (x, y - .09), (.46, y - .03 - .02 * u)]), S(.045, cor[1]))
        g = cur([(x - .33, y - .08), (x - .17, y - .14), (x, y - .11), (x + .17, y - .14), (x + .33, y - .08), (x + .29, y + .09), (x + .14, y + .12), (x, y + .03), (x - .14, y + .12), (x - .29, y + .09)], True, .8); c.drawPath(g, F(cor[0], 1, gl((0, y - .14), (0, y + .12), list(cor), None))); c.drawPath(g, S(E * .9)); [c.drawPath(cur([(x + sg * .16 - .07, y - .01), (x + sg * .16, y + .03), (x + sg * .16 + .07, y - .01)]), S(.022, '#FFFFFF')) for sg in (-1, 1)]; c.restore()
    return f
def manta(cor=('#FF9A5A', '#E8733A', '#B84E1E'), ate=1.0, larg=.62, y0=.62, desce=None):
    """blanket pulled up to the chest (drawn in front of a sitting actor)"""
    def f(c, s, q):
        k = ate(q) if callable(ate) else ate
        if k < .05: return
        c.save(); c.translate(0, desce(q) if desce else 0); b = .015 * math.sin(q * .08); W = larg; g = cur([(-W, y0 + b), (-W * .4, y0 - .06), (W * .4, y0 - .05 + b), (W, y0), (W * 1.14, y0 + .7), (W * 1.05, y0 + 1.45 * k), (0, y0 + 1.55 * k), (-W * 1.05, y0 + 1.45 * k), (-W * 1.14, y0 + .7)], True, .7); c.drawPath(g, F(cor[1], 1, gl((-W, 0), (W, 0), list(cor), None))); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawPath(cur([(-W * 1.2, y0 + v), (0, y0 + v + .06), (W * 1.2, y0 + v)]), S(.05, '#FFE0B0', .8)) for v in (.16, .30, 1.0)]; [c.drawPath(cur([(x, y0), (x * 1.1, y0 + .6), (x * .9, y0 + 1.5)]), S(.02, cor[2], .8)) for x in (-.36, .04, .40)]; c.restore(); c.drawPath(g, S(E)); 
        for sg in (-1, 1): m = el(sg * .26, y0 - .01, .075, .065); c.drawPath(m, F('#FFFFFF')); c.drawPath(m, S(.026))
        c.restore()
    return f
def balao(Q, q, xy, r, q0, q1, fn, cauda, dur=6):
    """thought cloud on the screen: xy centre, r radius px, cauda = screen point or world point it belongs to; fn(c) draws in units of r"""
    if not q0 <= q < q1: return
    k = salta(q - q0, .85, .36, .55) * min(1, (q1 - q) / 5.); t = np.array(cauda, float); t = proj(q, t)[0] if len(t) == 3 else t; xy = np.array(xy, float) + [0, 6 * math.sin(q * .11)]
    def f(c):
        for u, w in ((.30, .10), (.52, .15), (.74, .21)):
            p = t + (xy + [0, r * .5] - t) * u; g = el(float(p[0]), float(p[1]), r * w * k, r * w * .85 * k); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(8))
        c.save(); c.translate(float(xy[0]), float(xy[1])); c.scale(r * k, r * k); g = skia.Path()
        for i in range(9): a = i * 2 * math.pi / 9; g.addCircle(.86 * math.cos(a), .62 * math.sin(a), .36)
        g.addOval(skia.Rect.MakeLTRB(-.95, -.72, .95, .72)); g = skia.Simplify(g) or g; c.drawPath(g, S(.085)); c.drawPath(g, F('#FFFFFF')); fn(c); c.restore()
    if k > .03: Q.pinta(f)
def vaso(c):
    """toilet"""
    q = ret(-.34, -.55, .10, -.02, .06); c.drawPath(q, F('#E8F2FA')); c.drawPath(q, S(.05)); q = ret(-.38, -.62, .14, -.50, .04); c.drawPath(q, F('#FFFFFF')); c.drawPath(q, S(.05)); c.drawPath(el(.02, -.42, .05, .04), F('#98A8B8')); q = cur([(-.26, -.02), (.52, -.02), (.42, .26), (.16, .36), (.20, .60), (-.24, .60), (-.18, .34)], True, .5); c.drawPath(q, F('#FFFFFF', 1, gl((-.3, 0), (.5, 0), ['#FFFFFF', '#DCE8F2'], None))); c.drawPath(q, S(.05)); q = el(.13, -.03, .42, .10); c.drawPath(q, F('#7ACBEA')); c.drawPath(q, S(.05))
def cob_ic(c):
    """folded blanket icon"""
    for i in range(3): q = ret(-.46 + i * .02, .10 - i * .22, .46 - i * .02, .32 - i * .22, .10); c.drawPath(q, F(('#E8733A', '#F08A4A', '#FF9E5E')[i])); c.drawPath(q, S(.05)); c.drawLine(-.38 + i * .02, .21 - i * .22, .10, .21 - i * .22, S(.03, '#FFE0B0'))
    c.save(); c.translate(.0, -.56); [c.drawPath(cur([(x, .10), (x + .05, .0), (x - .04, -.10), (x + .02, -.18)]), S(.045, '#FF8A5A')) for x in (-.2, 0, .2)]; c.restore()
def monstro(c, q):
    """closet door with teeth and a tongue"""
    a = .5 + .5 * math.sin(q * .55); q_ = ret(-.42, -.70, .42, .66, .05); c.drawPath(q_, F('#EFE6D8', 1, gl((-.4, 0), (.4, 0), ['#FFF8EC', '#D8CAB8'], None))); c.drawPath(q_, S(.055)); y0, y1 = -.10 - .08 * a, .34 + .06 * a; g = ret(-.34, y0, .34, y1, .10); c.drawPath(g, F('#5A1A26')); c.save(); c.clipPath(g, doAntiAlias=True); c.drawPath(el(.02, y1 + .02, .22, .16), F('#E85A70')); [c.drawPath(pol([(-.34 + i * .136, y0 - .02), (-.34 + (i + 1) * .136, y0 - .02), (-.34 + (i + .5) * .136, y0 + .13)]), F('#FFFFFF')) for i in range(5)]; [c.drawPath(pol([(-.34 + i * .136, y1 + .02), (-.34 + (i + 1) * .136, y1 + .02), (-.34 + (i + .5) * .136, y1 - .11)]), F('#FFFFFF')) for i in range(5)]; c.restore(); c.drawPath(g, S(.05))
    for sg in (-1, 1): c.drawPath(el(sg * .17, -.42, .12, .13), F('#FFFFFF')); c.drawPath(el(sg * .17, -.42, .12, .13), S(.045)); c.drawPath(el(sg * .17 + .03, -.40, .045, .05), F(TR)); c.drawLine(sg * .06, -.56, sg * .28, -.64, S(.06))
    c.drawPath(el(.36, .06, .045, .045), F('#FFC83E')); c.drawPath(el(.36, .06, .045, .045), S(.03))
def paraquedas(cor=('#FF6A5A', '#FFFFFF')):
    """canopy and lines above an actor (use as tras=)"""
    def f(c, s, q):
        W = 1.75; y = -2.75 + .04 * math.sin(q * .2); g = cur([(-W, y), (-W * .86, y - .72), (-W * .42, y - 1.18), (0, y - 1.32), (W * .42, y - 1.18), (W * .86, y - .72), (W, y)]); X = np.linspace(-W, W, 7)
        for k in ('E', 'D'): h = s.J[k]; [c.drawLine(float(h[0]), float(h[1]), float(x), y + .02, S(.030, '#F4EAF4')) for x in X[(0 if k == 'E' else 3):(4 if k == 'E' else 7)]]
        p = skia.Path(g); [p.quadTo(float((X[i] + X[i - 1]) / 2), y - .22, float(X[i - 1]), y) for i in range(6, 0, -1)]; p.close(); c.save(); c.clipPath(p, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(-W, y - 1.5, W, y + .2), F(cor[0])); [c.drawPath(cur([(X[i], y + .1), (X[i] * .82, y - .75), (0, y - 1.34), (X[i + 1] * .82, y - .75), (X[i + 1], y + .1)], True), F(cor[1])) for i in (1, 3, 5) if i < 6]; c.drawRect(skia.Rect.MakeLTRB(-W, y - 1.5, W, y + .2), F('#4A2050', 1, gl((-W, y - 1.2), (W, y), [('#FFFFFF', .25), ('#4A2050', 0.), ('#4A2050', .35)], None))); c.restore(); c.drawPath(p, S(E * 1.2))
    return f
def bandeja(lado='D'):
    """silver tray with a cup"""
    def f(c, s, q): x, y = mao_de(s, lado); q_ = el(x, y - .10, .42, .075); c.drawPath(q_, F('#D8E0EA')); c.drawPath(q_, S(.035)); g = ret(x - .10, y - .36, x + .08, y - .12, .03); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.03)); c.drawLine(x - .08, y - .26, x + .06, y - .26, S(.05, '#E2403E'))
    return f
def zzz(Q, q, P, q0, q1, passo=14, n=3, tam=.17, dx=.012, dz=.014, vida=40, cor='#FFFFFF'):
    """letters Z that leave a world point"""
    for a in range(q0, q1, passo):
        t = q - a
        if 0 <= t < vida:
            p, z, f = proj(q, (P[0], P[1] + 0, P[2] + t * dz)); k = f / z * tam * (.5 + .6 * min(1, t / 18.)); X = float(p[0]) + f / z * (dx * t + .04 * math.sin(t * .3)); al = min(1, (vida - t) / 10., t / 3.)
            Q.pinta(lambda c: (c.save(), c.translate(X, float(p[1])), c.rotate(-12 + 5 * math.sin(t * .2)), letra(c, 'Z', 0, 0, k, cor), c.restore()), alfa=max(0, al))
def dorme2d(Q, q, P, U, nome, ang=90, sem=0, mascara=True, cor=('#5A6CD8', '#3A46A8')):
    """sleeping head seen from the side on a pillow"""
    b = 1.2 * math.sin(q * .09 + sem); p = D(ang=ang + b, vira=-.10, sobe=0, q=q, cara=dict(o='dorme', b=('o' if math.sin(q * .09 + sem) > .2 else 'reta'), s=(-.02, -4, -.02, -4), g=(0, 0)), reb=(1, 1, 0, 1)); s_ = D(p=p)
    def f(c): cabeca(c, EL[nome], p); mascara and mascara_o(cor=cor)(c, s_, q)
    return sprite(Q, q, P, U, f, (-1.1, 1.1, -1.1, 1.1), sombra=0)
def tique(Q, q, P, q0, q1, tam=.16, ok=True):
    """green tick or red cross at a world point"""
    if not q0 <= q < q1: return
    p, z, f = proj(q, P); k = f / z * tam * salta(q - q0, .9, .4, .6) * min(1, (q1 - q) / 4)
    if k > 2 and z > .3: Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.scale(k, k), c.drawPath(el(0, 0, .62, .62), F('#2EA85A' if ok else '#E8322E')), c.drawPath(el(0, 0, .62, .62), S(.13)), [c.drawPath(pol(L_, False), S(.20, '#FFFFFF')) for L_ in ([[(-.30, .02), (-.08, .24), (.32, -.24)]] if ok else [[(-.25, -.25), (.25, .25)], [(.25, -.25), (-.25, .25)]])], c.restore()))
def frio(Q, q, s, q0, q1):
    """breath and shiver lines beside the head of an actor (call after drawing it)"""
    if not q0 <= q < q1: return
    m, H_ = s.m, s.Hc
    def f(c):
        for sg in (-1, 1):
            for i in (0, 1): X = sg * (.60 + .13 * i); a = m.p0 + (m.M @ (H_ + np.array([X, 0]))); P_ = [tuple(map(float, m.p0 + m.M @ (H_ + np.array([X + .035 * (-1) ** j * math.cos(q * 1.7), -.22 + j * .09])))) for j in range(6)]; c.drawPath(pol(P_, False), S(m.D * .035, '#BFE8FF'))
    Q.pinta(f)
