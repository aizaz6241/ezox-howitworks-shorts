# tampa2d.py : mayor who hates circles (square top hat, square glasses, square mustache, golden sash), guard, strongman with huge legs and thin arms, police, pizza boy with a square box; night people, handcuffs, coffee, rotating width line
from caneta2d import *
from rampa2d import *
from coelho2d import *
from elevador2d import *
from aviao2d import balao, _H
from livro2d import pinta_luz, tom
from tampa_medidas import *
import bonecos as _B
ROXO = ('#B98AF0', '#8450C8', '#643AA0', '#3A1E68'); OURO = '#FFC93E'
def _caixa_h(c, p, a, y0, y1, cor, tau, yaw, larg=1.):
    """square box seen from the front, turned by yaw, tilted by tau: draws the faces that look at us"""
    ca, sa = math.cos(yaw), math.sin(yaw); V = {}
    for i, (x, z) in enumerate(((-a, a), (a, a), (a, -a), (-a, -a))):
        X, Z = x * ca + z * sa, -x * sa + z * ca
        for j, y in enumerate((y0, y1)): V[i, j] = (X * larg, y * math.cos(tau) + Z * math.sin(tau))
    L = []
    for i in range(4):
        k = (i + 1) % 4; n = (0, 1, 0, -1)[i], (1, 0, -1, 0)[i]; nz = -n[0] * sa + n[1] * ca; nx = n[0] * ca + n[1] * sa
        if nz > .02: L.append((nz, nx, [V[i, 0], V[k, 0], V[k, 1], V[i, 1]]))
    for nz, nx, P in sorted(L, key=lambda t: t[0]): g = pol(P); c.drawPath(g, F(cor[0] if nx < -.25 else cor[1] if nx < .45 else cor[2])); c.drawPath(g, S(E * .9))
    if tau > .02: g = pol([V[i, 1] for i in range(4)]); c.drawPath(g, F(cor[0])); c.drawPath(g, S(E * .9))
    return V
def cubo(c, p):
    """square top hat"""
    tau = math.radians(16 + (p.hp or 0)); yaw = (p.vira or 0) * 4.2 + .16; _caixa_h(c, p, .50, .03, -.03, ROXO, max(tau, .05), yaw); _caixa_h(c, p, .33, -.03, -.17, ('#FFE48A', OURO, '#C88A1E'), max(tau, .05), yaw); _caixa_h(c, p, .33, -.16, -.62, ROXO, max(tau, .05), yaw)
B.HAT['cubo'] = cubo; B.YH['cubo'] = -.36
_big0 = B.bigode
def _bigode(c, ch, p):
    if ch.bigode[2] != 'quadrado': return _big0(c, ch, p)
    x = (p.vira or 0) * 1.12; y = .115 + (p.sobe or 0) * .8; g = ret(x - .125, y - .02, x + .125, y + .075, .012); c.drawPath(g, F(ch.bigode[0])); c.drawPath(g, S(.018))
B.bigode = _bigode
def casaca_p(c, w, h, t, k):
    """purple coat, golden sash, square buttons"""
    a, b = w; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.2), F(ROXO[1], 1, gl((-b, 0), (b, 0), list(ROXO), [0, .28, .66, 1]))); x = t * .6
    if not k:
        g = pol([(x - .10, -.05), (x + .10, -.05), (x, .34 * h)]); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.016)); c.drawPath(pol([(x - .04, .03), (x + .04, .03), (x + .045, .22 * h), (x - .045, .22 * h)]), F('#E8403A'))
        for s in (-1, 1): g = pol([(x + s * .10, -.05), (x + s * .20, .06), (x + s * .01, .46 * h), (x, .34 * h)]); c.drawPath(g, F(ROXO[2])); c.drawPath(g, S(.016))
        [(c.drawPath(ret(x - .030, y * h - .03, x + .030, y * h + .03), F(OURO)), c.drawPath(ret(x - .030, y * h - .03, x + .030, y * h + .03), S(.012))) for y in (.56, .74)]
    g = pol([(-b * 1.1, .02 * h), (-b * .55, -.10), (b * 1.15, .66 * h), (b * 1.0, .90 * h)] if not k else [(b * 1.1, .02 * h), (b * .55, -.10), (-b * 1.15, .66 * h), (-b * 1.0, .90 * h)]); c.drawPath(g, F(OURO)); c.drawPath(g, S(.018))
EL['pref'] = D(EL['vinc'], roupa=casaca_p, chapeu='cubo', cab='#4A3428', cab2='#2E2018', w=(.28, .37), h=.96, perna=.12, bigode=('#4A3428', 1., 'quadrado'), topo=None)
def oculos_q(c, s, q):
    """square golden glasses"""
    p = s.p
    if p.nuca: return
    v = p.vira or 0; y = .035 + (p.sobe or 0); c.save(); c.rotate(p.ang or 0); sep = .285 * (1 - .55 * abs(v))
    for sg in (-1, 1): X = v * 1.05 + sg * sep / 2; w_ = .125 * (1 - 1.1 * max(0, sg * v)); g = ret(X - w_, y - .125, X + w_, y + .125, .012); c.drawPath(g, F('#FFFFFF', .16)); c.drawPath(g, S(.040)); c.drawPath(g, S(.022, OURO))
    c.drawLine(v * 1.05 - sep / 2 + .12, y - .02, v * 1.05 + sep / 2 - .12, y - .02, S(.026)); c.restore()
class AtorP(Ator):
    """keeps the pose of the head for things that sit on the face"""
    def desenho(s, q): r = super().desenho(q); s.p = r[1]; return r
def pref(P, K, caras, q0, q1, frente=None, U=.62, **k):
    """the mayor"""
    return AtorP('pref', P if isinstance(P, list) or callable(P) else [(q0, P)], K, caras, q0, q1, U=U, sem=k.pop('sem', 3), frente=junta(oculos_q, frente), **k)
EL['polic2'] = D(EL['polic'], cab='#C8743A', cab2='#8E4A20', bigode=('#C8743A', 1.2, 'morsa'), w=(.24, .30), h=1.0)
class Forte(Ator):
    """strongman who skipped arm day: huge legs, thin arms"""
    def desenho(s, q):
        r = super().desenho(q); [g.__setitem__('w', .175) for g in r[1].pernas]; [(g.__setitem__('w', .040), g.__setitem__('mao', .052)) for g in r[1].bracos]; return r
def camisa_z(c, w, h, t, k): simples(c, w, h, t, k, ('#FF8A6A', '#E8452E', '#B82C1E', '#7A1810'), botoes=None, bolso=False, cinto='#5A2A1E'); None if k else (c.drawPath(ret(t * .6 - .17, .22 * h, t * .6 + .17, .46 * h, .02), F('#FFF6E0')), c.drawPath(ret(t * .6 - .17, .22 * h, t * .6 + .17, .46 * h, .02), S(.016)), letra_m(c, 'PIZZA', t * .6, .34 * h, .105, '#C8322A', esp=0))
B.HAT['bone_z'] = lambda c, p: B.bone(c, p, ('#E8452E', '#FFF6E0', '#A82420')); B.YH['bone_z'] = -.285
EL['pizz'] = D(EL['viz1'], roupa=camisa_z, chapeu='bone_z', cab='#5A3424', cab2='#38201A', bigode=None, topo=None, w=(.22, .29), h=.92)
def caixa_z(c, x, y, k=1., abre=0., ang=0.):
    """square pizza box held towards us. abre 0..1 lifts the lid and shows the round pizza"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); a = .62; cr = ('#F6D8A4', '#E4B878', '#B8824A')
    if abre > .02:
        u = min(1., abre); h = .86 * math.sin(min(u, .92) * math.pi / 2); g = pol([(-a, -a * .92), (a, -a * .92), (a * (1 + .08 * u), -a * .92 - h), (-a * (1 + .08 * u), -a * .92 - h)]); c.drawPath(g, F(cr[1])); c.drawPath(g, S(E)); g = pol([(-a * .9, -a * .92 - .05), (a * .9, -a * .92 - .05), (a * .97, -a * .92 - h + .06), (-a * .97, -a * .92 - h + .06)]); c.drawPath(g, F(cr[0]))
    g = ret(-a, -a * .92, a, a * .92, .02); c.drawPath(g, F(cr[0] if abre <= .02 else cr[1], 1, gl((-a, -a), (a, a), ['#FFE9C0', cr[0], cr[1]], None))); c.drawPath(g, S(E))
    if abre > .02: g = ret(-a * .91, -a * .83, a * .91, a * .83, .01); c.drawPath(g, F('#FFF3DC')); c.drawPath(g, S(.02, cr[2])); pizza(c, 0, 0, a * .80, 12, .96)
    else: g = ret(-a * .84, -a * .76, a * .84, a * .76, .01); c.drawPath(g, S(.03, '#D8402E')); letra_m(c, 'PIZZA', 0, -.02, .36, '#D8402E', esp=0); [c.drawPath(ret(s * a * .55 - .05, a * .42, s * a * .55 + .05, a * .42 + .10), F('#D8402E')) for s in (-1, 0, 1)]
    g = pol([(-a, a * .92), (a, a * .92), (a * .98, a * .92 + .13), (-a * .98, a * .92 + .13)]); c.drawPath(g, F(cr[2])); c.drawPath(g, S(E)); c.restore()
def mao_caixa(k=1., quando=lambda q: True, abre=lambda q: 0., dy=0., dx=0.):
    """box in both hands; give the actor extra=dict(zE=-1, zD=-1), the visible hands lie on its sides"""
    def f(c, s, q):
        if not quando(q): return
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2 + [dx, dy]; caixa_z(c, float(m[0]), float(m[1]), k, abre(q), 2 * math.sin(q * .12)); [(c.drawPath(g, F('#FFFFFF')), c.drawPath(g, S(.030))) for g in (el(float(m[0]) + sg * .63 * k, float(m[1]) + .22 * k, .085, .115) for sg in (-1, 1))]
    return f
def algema(c, s, q):
    """handcuffs between both hands"""
    a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); g = cur([tuple(a), tuple((a + b) / 2 + [0, .09]), tuple(b)]); c.drawPath(g, S(.075)); c.drawPath(g, S(.035, '#C8D0E0')); [(c.drawPath(el(float(h[0]), float(h[1]) + .01, .085, .10), S(.075)), c.drawPath(el(float(h[0]), float(h[1]) + .01, .085, .10), S(.040, '#D8E0F0'))) for h in (a, b)]
def xic(lado='D', quando=lambda q: True, vapor_=True):
    """coffee cup in one hand"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); OB.caneca(c, x, y - .06, 1.35, 3 * math.sin(q * .1), 1.)
        if vapor_: [c.drawPath(cur([(x + d + .03 * math.sin(q * .14 + i + d * 9), y - .26 - .11 * i) for i in range(4)]), S(.026, '#FFFFFF', .7)) for d in (-.05, .06)]
    return f
def lanterna_m(lado='D', liga=True):
    """flashlight in a hand"""
    def f(c, s, q): x, y = mao_de(s, lado); sg = 1 if lado == 'D' else -1; c.save(); c.translate(x, y); c.scale(sg, 1); c.rotate(-24); g = ret(-.10, -.055, .24, .055, .02); c.drawPath(g, F('#3A3650')); c.drawPath(g, S(.034)); g = pol([(.24, -.06), (.36, -.115), (.36, .115), (.24, .06)]); c.drawPath(g, F('#F2B42A')); c.drawPath(g, S(.034)); c.restore()
    return f
def quepe_chao(Q, q, P, U=.62, ang=-14):
    """the guard's cap lying on the ground"""
    sprite(Q, q, P, U, lambda c: (c.save(), c.translate(0, -.20), c.rotate(ang), B.HAT['quepev'](c, D(hp=0, vira=.03)), c.restore()), (-.9, .9, -.9, .3), sombra=.4)
def cubo_cai(Q, q, P, U=.62, ang=0., **k):
    """the square hat alone in the air"""
    sprite(Q, q, P, U, lambda c: (c.save(), c.rotate(ang), cubo(c, D(hp=0, vira=.03)), c.restore()), (-.9, .9, -.95, .4), sombra=0, **k)
def linha_gira(Q, q, C, R, ang, q0, q1, cor='#FFD23E', esp=11):
    """yellow double arrow through the centre C (world, flat on the ground) that turns with ang"""
    if not q0 <= q < q1: return
    k = min(1., (q - q0) / 7.); al = min(1., (q1 - q) / 5.); C = np.array(C, float); d = np.array([math.cos(ang), math.sin(ang), 0]) * R * k; a, _, _ = proj(q, C - d); b, _, _ = proj(q, C + d); v = b - a; u = v / (np.hypot(*v) + 1e-6); n = np.array([-u[1], u[0]])
    def fn(c):
        for w, cr in ((esp + 12, '#1A1420'), (esp, cor)):
            c.drawLine(*map(float, a), *map(float, b), S(w, cr))
            for e, s in ((a, 1), (b, -1)): c.drawPath(pol([tuple(map(float, e + u * s * 34 + n * 24)), tuple(map(float, e)), tuple(map(float, e + u * s * 34 - n * 24))], False), S(w, cr))
    Q.pinta(fn, alfa=al)
NOITE_T = lambda k=.42, b=(0, 0, 0): (lambda a: tom(k, brilho=b))
