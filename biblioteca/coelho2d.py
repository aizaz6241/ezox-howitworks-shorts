# coelho2d.py : dad in a giant bunny suit (ears that swing, big feet, tail, real two-feet hops), street crowd, man with a carrot, 911 phone screen, flames, electric arcs, x-ray shock
from elevador2d import *
from elevador2d import _H, _moletom
import ator25 as _A25
PEL = ('#FFC4D8', '#F794B6', '#DB6C96', '#963A62'); PEL_D = '#FFE3EC'
def pelucia(c, w, h, t, k):
    """bunny suit: pink fleece, white belly, red bow tie, zip"""
    b = w[1]; c.drawPath(ret(-b * 1.3, -.4, b * 1.3, h * 1.3), F(PEL[1], 1, gl((-b, 0), (b, 0), list(PEL[:3]) + ['#B84E7C'], [0, .3, .72, 1])))
    if k: c.drawPath(cur([(-t * .4, -.02), (-t * .5, .5 * h), (-t * .4, h)]), S(.020, PEL[3], .7)); [c.drawLine(-t * .5 - .02, y, -t * .5 + .02, y, S(.012, '#FFFFFF', .8)) for y in np.arange(.06, h * .8, .05)]; return
    x = t * .75; g = el(x, .60 * h, b * .60, .40 * h); c.drawPath(g, F(PEL_D, 1, gl((x - b * .6, 0), (x + b * .6, 0), ['#FFFFFF', '#FFF0F5', '#F3CEDC'], None))); c.drawPath(g, S(.018, PEL[2])); r = random.Random(3)
    [c.drawPath(cur([(X, Y), (X + .012, Y + .03), (X - .004, Y + .055)]), S(.012, '#E9A9C2', .8)) for X, Y in ((x + r.uniform(-.7, .7) * b * .5, h * r.uniform(.32, .86)) for _ in range(12))]
def _orelha(c, x0, y0, ang, L, dob, lado, W=.155):
    """one long ear: ang = lean in degrees (0 up, + to the right), dob = how much the tip folds over"""
    n = 13; u = np.linspace(0, 1, n); a = np.radians(ang + dob * np.clip((u - .42) / .58, 0, 1) ** 1.3); d = np.stack([np.sin(a), -np.cos(a)], 1) * (L / (n - 1)); P = np.array([x0, y0]) + np.r_[[[0, 0]], np.cumsum(d[1:], 0)]; T = np.gradient(P, axis=0); T /= np.hypot(*T.T)[:, None] + 1e-9; N_ = np.c_[-T[:, 1], T[:, 0]]; w = W * (.62 + .60 * np.sin(np.pi * np.clip(u * .92 + .05, 0, 1)) ** .9) * np.clip((1.04 - u) / .16, 0, 1) ** .5
    f = lambda k: cur([tuple(p) for p in np.r_[P + N_ * (w * k)[:, None], (P - N_ * (w * k)[:, None])[::-1]]], True, .8); g = f(1.); c.drawPath(g, F(PEL[1], 1, gl((x0 - .2, 0), (x0 + .2, 0), [PEL[0], PEL[1], PEL[2]], None))); c.save(); c.clipPath(g, doAntiAlias=True); i = f(.56); c.drawPath(i, F('#FFE9F0')); c.drawPath(i, S(.016, PEL[2], .8)); c.restore(); c.drawPath(g, S(E))
def capuz(c, p):
    """hood with a hole for the face, two ears behind the forehead; p.orelha = (lean left, lean right, fold left, fold right)"""
    v = p.vira or 0; o = p.orelha or (-10, 12, 0, 62); c.save(); c.translate(v * .15, 0); y = -.40
    _orelha(c, -.24 + v * .3, y, o[0], .98, o[2], -1); _orelha(c, .24 + v * .3, y, o[1], .98, o[3], 1)
    A_ = np.linspace(0, 2 * np.pi, 26, endpoint=False); oval = lambda cx, cy, rx, ry, e=2.25: cur([(cx + rx * np.sign(math.cos(a)) * abs(math.cos(a)) ** (2 / e), cy + ry * np.sign(math.sin(a)) * abs(math.sin(a)) ** (2 / e)) for a in A_], True); fora = oval(0, -.02, .60, .60)
    if p.nuca: c.drawPath(fora, F(PEL[1], 1, gr((-.15, -.2), .95, [PEL[0], PEL[1], PEL[2]], None))); c.drawPath(fora, S(E)); c.drawPath(cur([(0, -.62), (.03, -.1), (0, .56)]), S(.018, PEL[3], .5)); c.restore(); return
    x = v * 1.5; k = abs(v) / .2; x0, x1 = (x - .42 + .06 * k, min(x + .42, .455 - .05 * k)) if v >= 0 else (max(x - .42, -.455 + .05 * k), x + .42 - .06 * k); dentro_ = oval((x0 + x1) / 2, .025, (x1 - x0) / 2, .40)
    g = skia.Path(fora); g.addPath(dentro_); g.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(g, F(PEL[1], 1, gr((-.15, -.2), .95, [PEL[0], PEL[1], PEL[2]], None))); c.drawPath(dentro_, S(.070, PEL[0])); c.drawPath(dentro_, S(.030)); c.drawPath(fora, S(E)); c.drawPath(cur([(-.50, -.20), (-.38, -.42), (-.18, -.53)]), S(.030, '#FFFFFF', .7))
    for s in (-1, 1): q = pol([(x * .4, .60), (x * .4 + s * .20, .50), (x * .4 + s * .20, .71)]); c.drawPath(q, F('#E8303A')); c.drawPath(q, S(.030))
    c.drawPath(el(x * .4, .605, .052, .056), F('#E8303A')); c.drawPath(el(x * .4, .605, .052, .056), S(.026)); c.restore()
B.HAT['capuz'] = capuz; B.YH['capuz'] = 0.
EL['coelho'] = D(EL['vinc'], roupa=pelucia, chapeu='capuz', cab='#6A4228', cab2='#42261A', w=(.30, .43), h=.92, perna=.13, manga='#FFB6CF', calca='#FFB6CF', bigode=None, topo=-.24, cabk=.3)
_sap0 = B.sapato; _PE = [False]
def _sapato(c, P, pe, ang=0., k=1., cor='#5A3A34'):
    if not _PE[0]: return _sap0(c, P, pe, ang, k, cor)
    s = 1 if pe >= 0 else -1; q = max(.40, abs(pe)); c.save(); c.translate(float(P[0]), float(P[1])); c.scale(k * 1.12, k * 1.12); c.rotate(-ang * s * .55); lx = .07 * s * q; rx = .115 + .075 * q
    g = cur([(lx - rx, .0), (lx - rx * .98, -.085), (lx - rx * .4, -.15), (lx + rx * .35, -.145), (lx + rx * .98, -.085), (lx + rx, .0), (lx, .012)], True, .8); c.drawPath(g, S(.040)); c.drawPath(g, F(PEL[1], 1, gl((0, -.15), (0, .02), [PEL[0], PEL[1], PEL[2]], None)))
    for i in (-1, 0, 1): X = lx + s * rx * .52 * q + i * .048 * (1.25 - q * .5); c.drawPath(el(X, -.040, .021, .026), F('#FFE9F0'))
    c.restore()
B.sapato = _sapato
class Coelho(Ator):
    """the bunny. pulos = [(first frame, last frame, height in heads)] real hops with both feet; the ears lag behind; orelhas(q) -> (lean l, lean r, fold l, fold r) overrides; modo(q) 0 normal, 1 x-ray shock"""
    def __init__(s, P, K, caras, q0, q1, pulos=(), orelhas=None, modo=None, juntos=False, **k):
        K = {a: dict(d) for a, d in K.items()}; m = min(K); k.setdefault('U', .60)
        if juntos: K[m].setdefault('pE', (-.115, 0)); K[m].setdefault('pD', (.115, 0))
        for a, b, h in pulos:
            for q, d in ((a - 5, dict(ag=.30, ramp=4)), (a, dict(ag=-.10, ramp=3)), (b, dict(ag=.26, ramp=3)), (b + 4, dict(ag=.05, ramp=4))): K.setdefault(q, {}).update({x: y for x, y in d.items() if x not in K.get(q, {})})
        s.orel, s.modo = orelhas, modo; super().__init__('coelho', P, K, caras, q0, q1, **k); Qs = np.arange(s.n) + s.q0
        for a, b, h in pulos: t = (Qs - a) / float(b - a); i = (t > 0) & (t < 1); s.pu[i] = np.maximum(s.pu[i], 4 * h * t[i] * (1 - t[i]))
        z = s.pu + (np.array([s.base(int(q))[2] for q in Qs]) / s.U if s.base else 0) + s.W[:, 2] / s.U; x = s.W[:, 0] + (np.array([s.base(int(q))[0] for q in Qs]) if s.base else 0); vz = np.gradient(z) * 30; vx = np.gradient(x) * 30; al = np.stack([np.clip(vz * 7., -34, 40), np.clip(-vx * 9., -40, 40)], 1); s.lag = _A25.P3.mola(al, f=2.6, z=.30, r=0.)
    def desenho(s, q):
        r = super().desenho(q); i = int(np.clip(q - s.q0, 0, s.n - 1)); a, b = s.lag[i]; t = 2.5 * math.sin(q * .11 + s.sem)
        r[1].orelha = s.orel(q) if s.orel else (-9 - a * .55 + b * .7 + t, 13 + a * .55 + b * .7 + t, -a * 1.0 + b * .8, 58 + a * 1.4 + b * .8); [g.__setitem__('w', .088) for g in r[1].pernas]; [g.__setitem__('w', .080) or g.__setitem__('mao', .072) for g in r[1].bracos]; return r
    def _rabo(s, c, q):
        d = s.quadro(q); r = d['Rp']; P = d['H'] - r[:, 1] * .47 + r[:, 2] * .16; x, y = s.L(P); [(c.drawPath(el(x + a, y + b, k, k), S(E * 1.5)), 0) for a, b, k in ((0, 0, .15), (-.09, .03, .10), (.09, .03, .10), (0, -.09, .10))]; [c.drawPath(el(x + a, y + b, k, k), F('#FFFFFF' if a <= 0 else '#F4E6EE')) for a, b, k in ((.09, .03, .10), (0, 0, .15), (-.09, .03, .10), (0, -.09, .10))]
    def _pinta(s, c, p, Hc):
        f0, t0 = p.frente, p.tras; q = p.q
        if p.costasc: p.frente = lambda c_, g_: (s._rabo(c_, q), f0 and f0(c_, g_))
        else: p.tras = lambda c_, g_: (s._rabo(c_, q), t0 and t0(c_, g_))
        _PE[0] = True
        try:
            if s.modo and s.modo(q) > .5: s._raio_x(c, p, Hc, q)
            else: super()._pinta(c, p, Hc)
        finally: _PE[0] = False
    def _raio_x(s, c, p, Hc, q):
        """cartoon shock: dark shape with white bones"""
        M_ = [0, 0, 0, 0, .08, 0, 0, 0, 0, .06, 0, 0, 0, 0, .20, 0, 0, 0, 1, 0]; g = skia.ImageFilters.Dilate(.05, .05); c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Matrix([0, 0, 0, 0, 1., 0, 0, 0, 0, .86, 0, 0, 0, 0, .25, 0, 0, 0, 1, 0]), ImageFilter=g)); boneco(c, s.nome, p, float(Hc[0]), float(Hc[1]), 1.0); c.restore()
        c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Matrix(M_))); boneco(c, s.nome, p, float(Hc[0]), float(Hc[1]), 1.0); c.restore(); c.save(); c.translate(float(Hc[0]), float(Hc[1])); br = '#F6FBFF'
        def osso(a, b, w=.075):
            a, b = np.array(a, float), np.array(b, float); u = (b - a) / (np.hypot(*(b - a)) + 1e-6); n = np.array([-u[1], u[0]]) * w * .62; a, b = a + u * w * .6, b - u * w * .6; c.drawLine(*map(float, a), *map(float, b), S(w, br)); [c.drawPath(el(float(z[0]), float(z[1]), w * .62, w * .62), F(br)) for z in (a + n, a - n, b + n, b - n)]
        for g in p.pernas: osso(g['a'], g['j']); osso(g['j'], g['b'])
        for g in p.bracos: osso(g['a'], g['j'], .062); osso(g['j'], g['b'], .062)
        bx, by, ba = p.corpo; c.save(); c.translate(bx, by); c.rotate(ba); h = p.h; c.drawLine(0, .02, 0, h * .92, S(.07, br)); [c.drawPath(cur([(-w_, y + .05), (-w_ * .6, y - .02), (0, y), (w_ * .6, y - .02), (w_, y + .05)]), S(.050, br)) for y, w_ in ((.20 * h, .20), (.36 * h, .24), (.52 * h, .22))]; q_ = cur([(-.20, .84 * h), (0, .90 * h), (.20, .84 * h), (.15, 1.0 * h), (0, .97 * h), (-.15, 1.0 * h)], True, .8); c.drawPath(q_, F(br)); c.restore()
        c.save(); c.rotate(p.ang or 0); x = (p.vira or 0) * 1.1; q_ = cur([(x - .36, -.06), (x - .28, -.33), (x, -.42), (x + .28, -.33), (x + .36, -.06), (x + .25, .16), (x + .17, .34), (x, .38), (x - .17, .34), (x - .25, .16)], True, .9); c.drawPath(q_, F(br)); [c.drawPath(el(x + s_ * .15, -.05, .10, .115), F('#141028')) for s_ in (-1, 1)]; c.drawPath(pol([(x, .06), (x - .04, .14), (x + .04, .14)]), F('#141028')); [c.drawLine(x + a, .23, x + a, .33, S(.018, '#141028')) for a in (-.10, -.05, 0, .05, .10)]; c.drawLine(x - .15, .28, x + .15, .28, S(.018, '#141028')); c.restore(); c.restore()
# ---------------------------------------------------------------- neighbours in the street
def camiseta(cor, txt=None):
    def f(c, w, h, t, k):
        simples(c, w, h, t, k, cor, botoes=None, bolso=False, cinto='#5A4636'); x = t * .6
        if not k: c.drawPath(cur([(x - .14, -.04), (x, .07), (x + .14, -.04)]), S(.045, cor[0])); txt and letra_m(c, txt, x, .36 * h, .15, '#FFFFFF', esp=.18)
    return f
_VD, _LJ, _AZ, _RX, _VM = ('#8AE08A', '#46B85A', '#2E9246', '#175A28'), ('#FFC070', '#F2902E', '#C86A14', '#7A3E08'), ('#8AC8FF', '#4A92E0', '#2E6AB0', '#173A70'), ('#D0A8F4', '#9A6AD4', '#7646AC', '#452466'), ('#FF9A8A', '#E2503E', '#B8322E', '#6E1A1A')
EL['viz1'] = D(EL['vinc'], roupa=camiseta(_VD), cab='#C8742E', cab2='#8E4A18', w=(.33, .45), h=1.0, perna=.14, **dict(_H, bigode=('#C8742E', 1.2, 'morsa'))); EL['viz2'] = D(EL['moderna'], roupa=lambda *a: vestido(*a, cor=_LJ), cab='#3A2622', cab2='#241614', topo=-.262, cabk=.6); EL['viz3'] = D(EL['senh'], roupa=lambda *a: vestido(*a, cor=_RX)); EL['viz4'] = D(EL['guri'], roupa=_moletom(_AZ), cab='#3A2A24', cab2='#1E1412'); EL['viz5'] = D(EL['vizinho']); EL['viz6'] = D(EL['eu'], roupa=_moletom(_VM), cab='#E8B050', cab2='#B07A24'); EL['viz7'] = D(EL['moderna'], roupa=lambda *a: vestido(*a, cor=_AZ), cab='#D86A2A', cab2='#A04414', topo=-.262, cabk=.6); EL['viz8'] = D(EL['vinc'], roupa=xadrez, cab='#2A2226', cab2='#141014', w=(.27, .35), h=.98, **_H)
B.HAT['bone_l'] = lambda c, p: B.bone(c, p, ('#F2902E', '#FFE0B0', '#C86A14')); B.YH['bone_l'] = -.285
EL['cen'] = D(EL['vinc'], roupa=elenco.macacao, chapeu='bone_l', cab='#8A5A34', cab2='#5E3A1E', w=(.33, .46), h=.98, perna=.14, bigode=('#8A5A34', 1.25, 'guidao'), topo=None)
VIZ = ('viz1', 'viz2', 'viz3', 'viz4', 'viz5', 'viz6', 'viz7', 'viz8'); CRI = {'viz4': .50}
EL['lili'] = D(EL['moderna'], roupa=lambda *a: vestido(*a, cor=('#FFE88A', '#FFCB3A', '#E09A1E', '#8A5A0A')), chapeu='festa2', cab='#6A4228', cab2='#42261A', topo=-.262, cabk=.62, sino=1, h=.86, w=(.20, .35), manga='#FFF4D8', calca='#FFFFFF')
def marias(c, s, q):
    """two pigtails with red bows (use as tras=)"""
    p = s.p; c.save(); c.rotate(p.ang or 0); b = 4 * math.sin(q * .13)
    for g in (-1, 1):
        c.save(); c.translate(g * .47, -.02); c.rotate(g * (16 + b)); u = cur([(0, -.06), (g * .16, .04), (g * .17, .26), (g * .06, .44), (-g * .03, .24)], True, .6); c.drawPath(u, F('#6A4228', 1, gl((0, 0), (g * .2, .4), ['#8E5C38', '#6A4228', '#42261A'], None))); c.drawPath(u, S(E)); [(c.drawPath(pol([(0, -.02), (k * .12, -.10), (k * .12, .06)]), F('#E8303A')), c.drawPath(pol([(0, -.02), (k * .12, -.10), (k * .12, .06)]), S(.026))) for k in (-1, 1)]; c.restore()
    c.restore()
def celular(lado='D', luz_=True):
    """smartphone held up to film, we see its back"""
    def f(c, s, q): x, y = mao_de(s, lado); c.save(); c.translate(x, y - .12); c.rotate(-6 if lado == 'D' else 6); g = ret(-.30, -.16, .30, .16, .05); c.drawPath(g, F('#2A2636')); c.drawPath(g, S(.040)); c.drawPath(el(-.20, -.07, .045, .045), F('#8AC8FF')); c.drawPath(el(-.20, -.07, .045, .045), S(.018)); luz_ and (int(q / 9) % 2 == 0) and c.drawPath(el(-.09, -.07, .026, .026), F('#FF4A3A')); c.restore()
    return f
def cenoura(c, x, y, k=1., ang=0., mord=0.):
    """giant carrot, tip down; mord 0..1 = bitten away from the leaf end"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    if mord < .5: [(c.drawPath(cur([(0, -.42), (a * .5, -.70), (a, -.98), (a * .75, -.66), (.02, -.40)], True, .6), F('#4EA84A')), c.drawPath(cur([(0, -.42), (a * .5, -.70), (a, -.98), (a * .75, -.66), (.02, -.40)], True, .6), S(.034))) for a in (-.28, .30, .02)]
    g = cur([(-.20, -.40), (0, -.46), (.20, -.40), (.17, .05), (.07, .52), (0, .62), (-.07, .52), (-.17, .05)], True, .6); c.save()
    if mord: m = skia.Path(); m.addRect(skia.Rect.MakeLTRB(-1, -.46 + .55 * mord, 1, 1)); [m.addCircle(-.14 + .14 * i, -.46 + .55 * mord + .01, .07) for i in range(0)]; c.clipPath(m, doAntiAlias=True)
    c.drawPath(g, F('#FF8A2A', 1, gl((-.2, 0), (.2, 0), ['#FFB45A', '#FF8A2A', '#D8601A'], None))); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawLine(a, y_, a + .13, y_ + .015, S(.024, '#C2540E')) for a, y_ in ((-.2, -.25), (.05, -.12), (-.18, .05), (.0, .22), (-.1, .36))]; c.restore(); c.drawPath(g, S(E)); c.restore()
    if mord: y_ = -.46 + .55 * mord; q_ = cur([(-.17, y_ + .03), (-.12, y_ + .09), (-.05, y_ + .02), (.02, y_ + .09), (.09, y_ + .02), (.16, y_ + .05), (.17, y_ - .02), (-.17, y_ - .02)], True, .7); c.drawPath(cur([(-.17, y_ + .03), (-.12, y_ + .09), (-.05, y_ + .02), (.02, y_ + .09), (.09, y_ + .02), (.16, y_ + .05)]), S(.045))
    c.restore()
def mao_cen(k=1.05, ang=lambda q: 0., mord=lambda q: 0., lado='D'): return lambda c, s, q: (cenoura(c, mao_de(s, lado)[0], mao_de(s, lado)[1] - .10, k, ang(q), mord(q)), c.drawPath(el(mao_de(s, lado)[0], mao_de(s, lado)[1] + .02, .10, .085), F('#FFFFFF')), c.drawPath(el(mao_de(s, lado)[0], mao_de(s, lado)[1] + .02, .10, .085), S(.030)))
def povo(L_, q0, q1, caras, K=None, U=.60, r=0, sem=1, olhar=None, props=None, **k):
    """row of neighbours: L_ = [(who, x, y)]; K(i) -> keys of person i"""
    T = []; props = props or {}
    for i, (n, x, y) in enumerate(L_):
        c = [(a + (i * 5) % 9 * (a > q0), (f[(i + sem) % len(f)] if isinstance(f, (list, tuple)) else f)) for a, f in caras]; T.append(Ator(n, [(q0, (x, y))], K(i) if K else {q0: dict(r=r)}, c, q0, q1, U=U * (.86 if n == 'viz4' else .97 + .03 * (i % 3)), sem=i * 3 + sem, olhar=olhar, frente=props.get(i), **k))
    return T
# ---------------------------------------------------------------- 911 on the phone screen
EL['atend'] = D(EL['aero2'], roupa=lambda *a: camiseta(('#8AA8F0', '#4668C8', '#304A98', '#182A5E'))(*a), chapeu='coque', cab='#B8622E', cab2='#7E3A16', topo=-.262, cabk=.6, sino=None)
def tela_911(c, q, fala=0., grita=False, w=.40, h=.80, q0=0):
    """call screen: 911, red bar, dispatcher with headset. Origin at the centre, metres"""
    R = ret(-w / 2, -h / 2, w / 2, h / 2, .035); c.save(); c.clipPath(R, doAntiAlias=True); c.drawPath(R, F('#16305E', 1, gl((0, -h / 2), (0, h / 2), ['#FF6A5A', '#A82C48', '#2A1C4E'] if grita and (q // 5) % 2 == 0 else ['#3E78D0', '#24488E', '#16224E'], None)))
    c.save(); c.translate(0, .075 + (.004 * math.sin(q * 1.3) if grita else 0)); k = .315 * (1.12 if grita else 1.); c.scale(k, k); p = D(ang=3 * math.sin(q * .12) + (3 * math.sin(q * .9) if grita else 0), vira=.02 * math.sin(q * .07), sobe=0, q=q, cara=dict(o='anel' if grita else 'ponto', b='grito' if grita else ('falo' if fala > .04 else 'reta'), s=(.03, 20) if grita else (-.01, -4), fala=fala, g=(0, 0), pu=.030), reb=(1, 1, 0, 1), corpo=(0, .52, 0), pernas=[], bracos=[], giro=0); boneco(c, 'atend', p, 0, 0, 1.)
    c.drawPath(cur([(-.50, .02), (-.44, -.36), (0, -.56), (.44, -.36), (.50, .02)]), S(.115)); c.drawPath(cur([(-.50, .02), (-.44, -.36), (0, -.56), (.44, -.36), (.50, .02)]), S(.065, '#F4F4FA')); [(c.drawPath(el(g * .50, .04, .10, .15), F('#E8303A')), c.drawPath(el(g * .50, .04, .10, .15), S(.04))) for g in (-1, 1)]; c.drawPath(cur([(-.48, .14), (-.40, .34), (-.20, .33)]), S(.045)); c.drawPath(el(-.17, .33, .055, .04), F(TR)); c.restore()
    c.drawPath(ret(-w / 2, -h / 2, w / 2, -h / 2 + .19, 0), F('#101A38', .88)); letra_m(c, '911', -.03, -h / 2 + .095, .155, '#FFFFFF', esp=0); c.drawPath(el(.145, -h / 2 + .095, .022, .022), F('#FF3B2E' if (q // 8) % 2 == 0 else '#7A1A1A')); g = el(0, h / 2 - .085, .058, .058); c.drawPath(g, F('#FF3B2E')); c.drawPath(cur([(-.030, h / 2 - .078), (0, h / 2 - .098), (.030, h / 2 - .078)]), S(.018, '#FFFFFF')); c.drawPath(pol([(-w / 2, -.12), (-w / 2, -.34), (-.02, -h / 2), (-.12, -h / 2)]), F('#FFFFFF', .10)); c.restore()
def tela_fone911(Q, q, P, s, fala, grita, dirx=(-1, 0, 0)): parede(Q, q, P, 1., lambda c: (c.save(), c.scale(s, s), c.drawPath(ret(-.226, -.426, .226, .426, .05), F('#1A1822')), c.drawPath(ret(-.226, -.426, .226, .426, .05), S(.010, '#C9D2DE')), tela_911(c, q, fala, grita), c.restore()), (-.25 * s, .25 * s, -.45 * s, .45 * s), dirx=dirx, vol=False, frente=.10)
def fone911(lado='E', k=.62, fala=lambda q: 0., ang=0.):
    """the same phone in a paw, screen towards us"""
    def f(c, s, q): x, y = mao_de(s, lado); c.save(); c.translate(x, y - .26 * k); c.rotate(ang); c.scale(k, k); R = ret(-.225, -.435, .225, .435, .05); c.drawPath(R, F('#1A1822')); c.drawPath(R, S(E * 1.3)); tela_911(c, q, fala(q)); c.restore(); g = el(x, y + .02, .095, .08); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.030))
    return f
def ondas_som(Q, q, P, q0, q1, cor='#FFD23E'):
    for j in range(3):
        if q0 <= q < q1: p, z, f = proj(q, np.array(P) + [0, 0, .03 * j]); a = min(1, max(0, (q - q0 - 3 * j) / 5.)); Q.pinta(lambda c: c.drawArc(skia.Rect.MakeLTRB(float(p[0]) - 60 - 45 * j, float(p[1]) - 30, float(p[0]) + 60 + 45 * j, float(p[1]) + 90), 215, 110, False, S(15, cor, a)))
# ---------------------------------------------------------------- fire, smoke, electricity
def fogo(Q, q, P, tam=1., forca=1., n=7, seed=0, larg=.55, prof=True, fumo=True):
    """cartoon flames that lick up from a world point; hidden by nearer things"""
    if forca <= .03: return
    p, z, f = proj(q, P); k = f / z * tam
    if z < .4: return
    r = random.Random(seed); L = []
    for j in range(n):
        x = (j / max(1, n - 1) - .5) * 2 * larg; f0 = r.uniform(0, 6.28); v = r.uniform(.30, .48); h = (r.uniform(.55, .95) * (1 - .45 * abs(x) / larg)) * (.78 + .30 * math.sin(q * v + f0) + .14 * math.sin(q * v * 2.3 + f0)) * forca; w = r.uniform(.17, .25) * (.6 + .4 * forca); b = .13 * math.sin(q * v * .8 + f0 * 2); L.append((x, h, w, b))
    def tl(c, x, h, w, b, e): c.drawPath(cur([(x, .06), (x - w * e, -.02), (x - w * .92 * e, -h * .30 * e), (x - w * .30 * e + b * .5, -h * .62 * e), (x + b, -h * e), (x + w * .42 * e + b * .4, -h * .55 * e), (x + w * .98 * e, -h * .26 * e), (x + w * e, -.02)], True, .75), C_)
    def fn(c):
        nonlocal C_
        c.save(); c.translate(float(p[0]), float(p[1])); c.scale(k, k)
        for C_, e in ((S(.070, '#7A1E10'), 1.), (F('#F2451E'), 1.), (F('#FF8A1E'), .78), (F('#FFD23E'), .52), (F('#FFF6C8'), .27)): [tl(c, *a, e) for a in L]
        c.restore()
    C_ = None; Q.brilho(float(p[0]), float(p[1]) - k * .3, k * .9, '#FF8A2E', .42 * forca * (.85 + .15 * math.sin(q * 1.3)))
    if fumo: poeira(Q, q, (P[0], P[1] + .1, P[2] + .5 * tam), .85 * tam, q - 60 if forca > .5 else q - 30, 2, cont=(q - 60, q), vida=46, cor=('#4A3E52', '#6E5E70', '#A08A94'), vz=1.5, seed=seed + 3, alfa=.55 * forca)
    camada_z(Q, q, fn, z, .35) if prof else Q.pinta(fn)
def _raio_pts(a, b, seed, amp=.16, n=9):
    r = random.Random(seed); a, b = np.array(a, float), np.array(b, float); d = b - a; L = float(np.hypot(*d)) + 1e-6; m = np.array([-d[1], d[0]]) / L; return [tuple(map(float, a + d * i / n + m * (r.uniform(-1, 1) * amp * L if 0 < i < n else 0))) for i in range(n + 1)]
def arco_e(Q, q, A, B_, larg=.035, seed=0, amp=.16, cor='#FFE24A', passo=2, n=8, ramo=True):
    """electric arc between two world points: new zigzag every 2 frames"""
    a, z0, f = proj(q, A); b, z1, _ = proj(q, B_)
    if min(z0, z1) < .3: return
    k = f / z0 * larg; s = seed * 31 + q // passo; P = _raio_pts(a, b, s, amp, n); L = [P]
    if ramo: r = random.Random(s + 5); i = r.randint(2, n - 2); d = np.array(b) - np.array(a); L.append(_raio_pts(P[i], np.array(P[i]) + [d[1] * r.uniform(-.3, .3), -abs(d[0]) * .1 + d[1] * .2], s + 9, .2, 4))
    Q.brilho(float((a[0] + b[0]) / 2), float((a[1] + b[1]) / 2), float(np.hypot(*(b - a))) * .45 + k * 4, cor, .30); Q.pinta(lambda c: [(c.drawPath(pol(p, False), S(k * w, cr)), 0) for w, cr in ((3.0, '#4A2A7A'), (1.8, cor), (.7, '#FFFFFF')) for p in L])
def chispa(Q, q, P, q0, tam=.5, dur=9, seed=0, cor='#FFE24A'):
    """zap star with short arcs at a point"""
    t = q - q0
    if not 0 <= t < dur: return
    p, z, f = proj(q, P); Q.estrela(float(p[0]), float(p[1]), f / z * tam * 1.5 * (1 - t / dur), '#FFF6C8', 1., q * 17, 6, .05); r = random.Random(seed + q // 2); [arco_e(Q, q, P, np.array(P, float) + [math.cos(a) * tam, -.02, math.sin(a) * tam], .022, seed + i + q0, .22, cor, ramo=False, n=5) for i, a in enumerate(r.uniform(0, 6.28) for _ in range(4))]
def pulso_fio(Q, q, P, u0, u1, cor='#FFE24A'):
    """light running along a cable: P = (n, 3) points, lit from share u0 to u1"""
    n = len(P); i0, i1 = int(np.clip(u0, 0, 1) * (n - 1)), int(np.clip(u1, 0, 1) * (n - 1))
    if i1 - i0 < 1: return
    L = [proj(q, x) for x in P[i0:i1 + 1]]; L = [(tuple(map(float, a[0])), a[1], a[2]) for a in L if a[1] > .3]
    if len(L) < 2: return
    k = L[-1][2] / L[-1][1] * .05; g = pol([a[0] for a in L], False); camada_z(Q, q, lambda c: (c.drawPath(g, S(k * 2.6, cor, .35)), c.drawPath(g, S(k * 1.2, cor)), c.drawPath(g, S(k * .5, '#FFFFFF'))), float(np.mean([a[1] for a in L])), .9); Q.brilho(*L[-1][0], k * 5, cor, .8)
def chuva(Q, q, n=70, seed=1, a=.35, dx=-26, vel=95, comp=120):
    r = random.Random(seed); L = [(r.uniform(-60, 1260), (r.uniform(0, 2100) + q * vel * r.uniform(.8, 1.2)) % 2100 - 100, r.uniform(.5, 1.)) for _ in range(n)]; Q.pinta(lambda c: [c.drawLine(x + dx * y / 400., y, x + dx * (y + comp * k) / 400., y + comp * k, S(3.2 * k, '#EAF2FF', a * k)) for x, y, k in L])
def proibido(Q, q, xy, r, q0, q1, fn):
    """round red no-sign that pops on the screen with a drawing inside (units of r)"""
    if not q0 <= q < q1: return
    k = r * salta(q - q0, .85, .36, .55) * min(1, (q1 - q) / 5.)
    def f(c): c.save(); c.translate(*xy); c.scale(k, k); g = el(0, 0, 1, 1); c.drawPath(g, S(.32)); c.drawPath(g, F('#FFFFFF')); c.save(); c.clipPath(g, doAntiAlias=True); fn(c); c.restore(); c.drawPath(el(0, 0, .93, .93), S(.17, '#E8302E')); c.drawLine(-.64, -.64, .64, .64, S(.17, '#E8302E')); c.drawPath(g, S(.05)); c.restore()
    if k > 2: Q.pinta(f)
def ic_pe(c, q=0):
    """walking feet icon"""
    for x, y, a in ((-.42, .10, -14), (.36, -.16, 10)): c.save(); c.translate(x, y); c.rotate(a); g = cur([(-.17, .34), (-.21, .06), (-.24, -.22), (0, -.40), (.24, -.22), (.17, .06), (.16, .34), (0, .42)], True, .7); c.drawPath(g, F('#4A3E5E')); [c.drawPath(el(-.20 + .10 * i, -.44 - .05 * math.sin(i * .8 + .3), .052, .062), F('#4A3E5E')) for i in range(5)]; c.restore()
def ic_carro(c, q=0):
    g = cur([(-.62, .22), (-.60, -.02), (-.34, -.08), (-.20, -.36), (.22, -.36), (.38, -.08), (.62, -.02), (.62, .22)], True, .35); c.drawPath(g, F('#2FA7A0')); c.drawPath(g, S(.06)); c.drawPath(pol([(-.24, -.08), (-.13, -.29), (.17, -.29), (.27, -.08)]), F('#DFF6FF')); [(c.drawPath(el(x, .24, .15, .15), F('#2A2636')), c.drawPath(el(x, .24, .06, .06), F('#FFFFFF'))) for x in (-.33, .33)]
B._tm.update({'#FFB6CF': ('#D4648F', '#F48FB3', '#FFCBDD'), '#FFF4D8': ('#C8A25A', '#F6D88C', '#FFF6D6'), '#FFFFFF': ('#A9A3BC', '#F1EFF8', '#FFFFFF')})   # sleeves and legs in the colour of the suit: (shade, middle, light)
