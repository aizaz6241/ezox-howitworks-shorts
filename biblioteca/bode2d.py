# bode2d.py : mountain goat (hat thief), forest ranger, sculptor, people of the far future, cow; everything in the same line style
from elevador2d import *

LA = ('#F3EDE3', '#FFFFFF', '#C9BCC6'); CH = ('#3E3642', '#6E6474', '#221C26'); FOC = ('#E9D9CC', '#C8B0AC')
CARAMELO = ('#C9A468', '#EACB92', '#8E6E3C')
def chapeu_g(c, p): redondo(c, p, CARAMELO, faixa='#4A3020', ab=.66, cp=.375, h=.30, curl=.012, reto=True); tau = math.radians(12 + (p.hp or 0)); c.drawPath(el(0, -.022 + .375 * math.sin(tau), .040, .036), F('#EBC552')); c.drawPath(el(0, -.022 + .375 * math.sin(tau), .040, .036), S(.013))
B.HAT['guarda_p'] = chapeu_g; B.YH['guarda_p'] = -.315
def _dentada(n, s=1):
    """what is left of the hat after n bites (path in hat space)"""
    q = skia.Path(); lim = (1, .62, .52, .46, .40, .30, .16, .08)[n]; q.addRect(skia.Rect.MakeLTRB(-1 if s > 0 else -lim, -1, lim if s > 0 else 1, 1))
    for x, y, r in ((.62, .02, .17), (.50, -.10, .16), (.42, .08, .14), (.34, -.22, .17), (.22, -.36, .16), (.20, .05, .15), (.10, -.12, .15))[:n]: q = skia.Op(q, el(x * s, y, r, r * .92), skia.PathOp.kDifference_PathOp)
    return q
def chapeu_m(c, n=0, hp=2, s=1):
    """hat with n bites, origin under the crown"""
    if not n: chapeu_g(c, D(vira=0, hp=hp)); return
    q = _dentada(n, s); c.save(); c.clipPath(q, doAntiAlias=True); chapeu_g(c, D(vira=0, hp=hp)); c.restore(); c.save(); m = skia.Path(); m.addOval(skia.Rect.MakeLTRB(-.67, -.36, .67, .17)); c.clipPath(m, doAntiAlias=True); c.drawPath(q, S(.034)); c.restore()
B.HAT['guarda_m'] = lambda c, p: chapeu_m(c, 6, p.hp or 0); B.YH['guarda_m'] = -.315
def _tuf(P, amp, n, t, sem=0.):
    """shaggy outline: a closed curve whose edge breaks into locks that move a little"""
    q = cur(P, True, .8); m = skia.PathMeasure(q, True); L = m.getLength(); O = []
    for i in range(n * 2): p, g = m.getPosTan(L * i / (n * 2)); k = amp * (1 + .35 * math.sin(i * 2.7 + sem) + .22 * math.sin(t * 4 + i * .8 + sem)) if i % 2 else -amp * .15; O.append((p.x() + g.y() * k - g.x() * k * .7, p.y() - g.x() * k - g.y() * k * .7))
    return cur(O, True, .55)
def _pele(c, q, y0, y1, cor=LA, w=E * .9): c.drawPath(q, F(cor[0], 1, gl((0, y0), (0, y1), [cor[1], cor[0], cor[2]], [0, .55, 1]))); c.drawPath(q, S(w))
def olho_b(c, x, y, r=.105, g=(0, 0), modo='anel', pu=1.):
    """goat eye: bar-shaped pupil, always a bit empty"""
    c.save(); c.translate(x, y); e = el(0, 0, r, r)
    if modo == 'fecho': traco(c, [(-r * .95, -.005), (0, r * .42), (r * .95, -.005)], [.026, .038, .026])
    else:
        c.drawPath(e, F('#FFF3C4', 1, gr((-r * .3, -r * .3), r * 1.5, ['#FFFCE8', '#FFE79A', '#E8B84A'], [0, .6, 1]))); c.save(); c.clipPath(e, doAntiAlias=True); b = ret(-r * .52 * pu + g[0] * r * .4, -r * .24 * pu + g[1] * r * .4, r * .52 * pu + g[0] * r * .4, r * .24 * pu + g[1] * r * .4, r * .16); c.drawPath(b, F('#1E1620')); c.drawPath(el(-r * .34 + g[0] * r * .3, -r * .40, r * .15, r * .13), F('#FFFFFF'))
        if modo == 'lido': c.drawRect(skia.Rect.MakeLTRB(-1, -1, 1, -r * .10), F(LA[0])); c.drawLine(-r, -r * .10, r, -r * .10, S(.034))
        c.restore(); c.drawPath(e, S(.030))
    c.restore()
def cabeca_b(c, t, mast=0., olho_='anel', g=(0, 0), pu=1., item=None, chapeu_=None, orelha=0., boca_=0.):
    """head from the side with both eyes showing, muzzle to +x, origin where it joins the neck"""
    W = E * .9; ab = max(boca_, mast * (.5 + .5 * math.sin(t * 15))); lx = .022 * math.cos(t * 15) * mast
    for x, k, z in ((-.10, .92, 1), (.04, 1., 0)):   # horns, curved back
        P = [(x + .04, -.26), (x + .02, -.48 * k), (x - .10, -.66 * k), (x - .27, -.75 * k)]; traco(c, P, [.155, .125, .085, .030], TR, 1, 30); traco(c, P, [.100, .075, .045, .010], CH[1] if z == 0 else CH[0], 1, 30); [traco(c, [(x - .035 + .05 - i * .028, -.33 - i * .085 * k), (x + .085 - i * .030, -.35 - i * .085 * k)], [.012, .018], CH[2], .8, 6) for i in range(4)]
    def orel(x, y, a, s): c.save(); c.translate(x, y); c.rotate(a + 8 * math.sin(t * 3.1 + s) + orelha); q = cur([(0, -.055), (-.17, -.115), (-.35, -.03), (-.20, .055), (0, .055)], True, .8); c.drawPath(q, F(LA[0])); c.drawPath(q, S(W)); c.drawPath(cur([(-.05, 0), (-.17, -.035), (-.27, -.015)], False), S(.045, '#E8A8A4')); c.restore()
    orel(-.06, -.20, 24, 0)
    c.save(); c.translate(lx, ab * .055); q = cur([(.06, .16), (.30, .20), (.50, .17), (.53, .245), (.42, .315), (.20, .315), (.05, .27)], True, .8); c.drawPath(q, F('#D8C4BC')); c.drawPath(q, S(W)); bb = _tuf([(.17, .29), (.42, .30), (.36, .50), (.27, .68 + .02 * math.sin(t * 5)), (.20, .50)], .020, 9, t, 1.); _pele(c, bb, .28, .68, w=W * .9); c.restore()     # jaw and beard
    if ab > .06: g_ = pol([(.13, .165), (.50, .165), (.50, .18 + ab * .06), (.13, .20 + ab * .06)]); c.drawPath(g_, F('#7A2E3A'))
    q = _tuf([(-.30, .02), (-.24, -.22), (-.02, -.33), (.17, -.27), (.34, -.10), (.54, -.035), (.625, .06), (.585, .165), (.42, .205), (.16, .215), (-.08, .27), (-.26, .20)], .0, 40, t); q = cur([(-.30, .02), (-.24, -.22), (-.02, -.33), (.17, -.27), (.34, -.10), (.54, -.035), (.625, .06), (.585, .165), (.42, .205), (.16, .215), (-.08, .27), (-.26, .20)], True, .8); _pele(c, q, -.33, .25, w=W); c.save(); c.clipPath(q, doAntiAlias=True); c.drawPath(el(.60, .07, .20, .16), F(FOC[0])); c.drawPath(el(.16, .20, .30, .07), F(LA[2], .5)); c.restore(); c.drawPath(q, S(W))
    nz_ = cur([(.50, -.045), (.615, -.015), (.645, .055), (.575, .085), (.50, .04)], True, .8); c.drawPath(nz_, F(CH[0])); c.drawPath(nz_, S(W * .7)); c.drawPath(el(.565, .012, .030, .014), F('#FFFFFF', .55)); c.drawPath(cur([(.60, .10), (.52, .165), (.34, .185), (.22, .155)]), S(.026))
    fr = _tuf([(-.22, -.24), (-.06, -.40), (.12, -.36), (.20, -.22), (.06, -.17), (-.10, -.16)], .045, 9, t, 2.); _pele(c, fr, -.40, -.14, w=W * .85)
    olho_b(c, .255, -.125, .098, g, olho_, pu); olho_b(c, .045, -.085, .122, g, olho_, pu); orel(-.20, -.10, 4, 1)
    if chapeu_ is not None: c.save(); c.translate(-.02, -.33); c.rotate(-7 + 1.5 * math.sin(t * 4)); c.scale(.80, .80); chapeu_m(c, chapeu_); c.restore()
    if item: c.save(); c.translate(.53 + lx, .19 + ab * .03); item(c, t); c.restore()
def bode(c, t, fs=0., run=0., pesc=0., cab=0., item=None, chapeu_=None, senta=0., salta=0., junta=0., cor=LA, **k):
    """whole goat, origin on the ground, facing +x, about 1.3 units high at the back. pesc = neck angle, cab = head angle, senta 0..1"""
    W = E * .9; b = run * .07 * math.cos(4 * math.pi * fs) + .010 * math.sin(t * 2.4); cy = -.88 + b + senta * .10; ang = -4 * run * math.sin(4 * math.pi * fs) - 26 * senta - 16 * salta; R = math.radians(ang); rt = lambda x, y: (x * math.cos(R) - y * math.sin(R), cy + x * math.sin(R) + y * math.cos(R))
    def perna(x, tras, ph):
        hx_, hy_ = rt(x, .20); a = 2 * math.pi * (fs + ph)
        if salta > .3: ft = (hx_ + (.34 if x > 0 else -.38) * salta, hy_ + .50 - (.18 if x > 0 else 0))
        elif run > .02: ft = (hx_ + .36 * run * math.cos(a), -.05 - .26 * run * max(0, -math.sin(a)) ** .8)
        elif senta > .3 and x < 0: ft = (hx_ + .36, -.05)
        else: ft = (hx_ + .03 * (1 if x > 0 else -1), -.05)
        ft = (ft[0] * (1 - .66 * junta), ft[1]); J, B_ = ik((hx_, hy_), ft, .34 + .06 * junta, .34 + .06 * junta, 1 if x < 0 else -1); c.drawPath(cur([(hx_, hy_), tuple(J), tuple(B_)], False, .35), S(.185)); c.drawPath(cur([(hx_, hy_), tuple(J), tuple(B_)], False, .35), S(.115, cor[2] if tras else cor[0])); q = pol([(B_[0] - .075, B_[1] - .02), (B_[0] + .075, B_[1] - .02), (B_[0] + .105, B_[1] + .065), (B_[0] - .085, B_[1] + .065)]); c.drawPath(q, F(CH[0])); c.drawPath(q, S(W * .8))
        u = _tuf([(hx_ - .15, hy_ - .10), (hx_ + .15, hy_ - .10), ((hx_ + J[0]) / 2 + .13, (hy_ + J[1]) / 2 + .10), (J[0], J[1] + .06), ((hx_ + J[0]) / 2 - .13, (hy_ + J[1]) / 2 + .10)], .030, 9, t, x * 9); _pele(c, u, hy_ - .1, J[1] + .06, cor, W * .8)
    perna(-.36, 1, .5); perna(.44, 1, .0)
    tl = rt(-.62, -.20); q = _tuf([(tl[0] + .06, tl[1] - .06), (tl[0] - .13, tl[1] - .17 - .03 * math.sin(t * 7)), (tl[0] - .17, tl[1] - .02), (tl[0] + .03, tl[1] + .10)], .03, 6, t, 4.); _pele(c, q, tl[1] - .17, tl[1] + .1, cor, W * .85)
    perna(-.50, 0, .0); perna(.32, 0, .5)
    c.save(); c.translate(0, cy); c.rotate(ang); q = _tuf([(-.66, -.02), (-.58, -.30), (-.25, -.42), (.15, -.45), (.48, -.42), (.66, -.12), (.56, .22), (.20, .36), (-.25, .33), (-.56, .24)], .060, 30, t, 0.); _pele(c, q, -.45, .38, cor, W); c.save(); c.clipPath(q, doAntiAlias=True)
    for j in range(4):
        for i in range(9): X = -.62 + i * .155 + (j % 2) * .07; Y = -.26 + j * .16; traco(c, [(X + .04, Y - .03), (X, Y + .045), (X - .075, Y + .10 + .010 * math.sin(t * 4 + i + j))], [.010, .024, .005], cor[2], .75, 7)
    c.restore(); c.restore()
    n0 = np.array(rt(.44, -.16)); an = math.radians(-54 + pesc); hd = n0 + np.array([math.cos(an), math.sin(an)]) * .52; m = (n0 + hd) / 2; u = (hd - n0) / .52; nn = np.array([-u[1], u[0]]); q = _tuf([tuple(n0 - nn * .33 - u * .10), tuple(m - nn * .25), tuple(hd - nn * .20), tuple(hd + u * .10), tuple(hd + nn * .17), tuple(m + nn * .27), tuple(n0 + nn * .36 - u * .02), tuple(n0 - u * .25)], .052, 17, t, 7.); _pele(c, q, hd[1] - .1, n0[1] + .4, cor, W); [traco(c, [tuple(m + nn * d + u * .10), tuple(m + nn * d - u * .04), tuple(m + nn * (d - .03) - u * .20)], [.010, .026, .006], cor[2], .75, 7) for d in (-.12, .02, .15)]
    c.save(); c.translate(float(hd[0]), float(hd[1])); c.rotate(cab); cabeca_b(c, t, item=item, chapeu_=chapeu_, **k); c.restore()
class Bode:
    """P = [(q, (x, y, z)[, curve])] or function(q). K = {q: dict(pesc, cab, mast, senta, salta, boca_)}. caras = [(q, dict(olho_, g, pu))]. itens = [(q, function or None)], chapeus = [(q, None or number of bites)]"""
    PAD = dict(pesc=0, cab=0, mast=0, senta=0, salta=0, boca_=0, orelha=0, junta=0)
    def __init__(s, P, K=None, caras=None, q0=0, q1=0, U=.95, dir=1, itens=None, chapeus=None, sem=0, passo=1.5, frente=0., vira=True, sombra=.5):
        s.q0 = q0 - 20; s.n = q1 - s.q0 + 4; Q_ = np.arange(s.n) + s.q0; K = dict(K or {q0 - 30: {}}); K[min(K)] = dict(s.PAD, **K[min(K)]); KP = None if callable(P) else [(p[0], np.array(p[1], float), p[2] if len(p) > 2 else 'ease') for p in P]; s.W = np.array([P(max(q, q0 - 2)) if KP is None else (CM.entre(KP, q, 1, .0) if len(KP) > 1 else KP[0][1]) for q in Q_], float)
        s.V = np.gradient(s.W, axis=0) * 30; s.vel = np.hypot(s.V[:, 0], s.V[:, 1]); s.fase = np.cumsum(s.vel / 30 / (passo * U)); s.run = np.clip(np.convolve(np.pad(s.vel, 2, mode='edge'), np.ones(5) / 5, 'valid') / 1.4, 0, 1); s.k = {k: mola(alvo(K, k, s.q0, s.n, v, 4), f=3., z=.42, r=-.6)[:, 0] for k, v in s.PAD.items()}; s.caras = caras or [(q0 - 30, {})]; s.itens = itens or []; s.chapeus = chapeus or []; s.U = U; s.dir = dir; s.sem = sem; s.fr = frente; s.vira = vira; s.sombra = sombra; r = random.Random(sem + 3); s.pis = []; q = s.q0 + r.randint(20, 50)
        while q < q1: s.pis.append(q); q += r.choice((40, 65, 90, 8))
    def desenha(s, Q, q, **kw):
        i = int(np.clip(q - s.q0, 0, s.n - 1)); m = Mat(q, s.W[i], s.U); dx = float(np.dot(s.V[i], m.dir)); d = s.dir(q) if callable(s.dir) else s.dir; d = (1 if dx > 0 else -1) if s.vira and s.vel[i] > .5 and abs(dx) > .3 else d; f = {}
        for a, x in s.caras:
            if q >= a: f = dict(x)
        if any(a <= q < a + 3 for a in s.pis): f['olho_'] = 'fecho'
        it = next((x for a, x in s.itens[::-1] if q >= a), None); ch = next((x for a, x in s.chapeus[::-1] if q >= a), None); v = {k: float(x[i]) for k, x in s.k.items()}; v['mast'] = max(0, min(1, v['mast'])); v['senta'] = max(0, min(1, v['senta'])); v['salta'] = max(0, min(1, v['salta'])); v['boca_'] = max(0, v['boca_']); v['junta'] = max(0, min(1, v['junta']))
        def fn(c): c.save(); c.scale(d, 1); bode(c, q / 30. + s.sem, s.fase[i], s.run[i], item=it, chapeu_=ch, **v, **f); c.restore()
        return sprite(Q, q, s.W[i], s.U, fn, (-1.6, 1.9, -2.9, .35), s.sombra, None, frente=s.fr, **kw)
    @property
    def xy(s): return s.W
# ---- things in the goat's mouth (origin at the lips, towards +x)
def it_sand(c, t): c.save(); c.translate(.10, .03); c.rotate(8); OB.sanduiche(c, 0, 0, 1.5); c.restore()
def mapa_d(c, k=1., rasg=False):
    """folded trail map"""
    c.save(); c.scale(k, k); P = [(-.50, -.30), (-.17, -.36), (.17, -.30), (.50, -.36), (.50, .28), (.17, .34), (-.17, .28), (-.50, .34)]; q = pol(P); c.drawPath(q, F('#F4E6BE')); c.save(); c.clipPath(q, doAntiAlias=True); [c.drawPath(pol([(a, -.5), (a + .335, -.5), (a + .335, .5), (a, .5)]), F('#D8C48E', .55)) for a in (-.17, .50)]; c.drawPath(cur([(-.5, .10), (-.2, -.05), (.05, .12), (.5, -.02)]), S(.075, '#7ABCE0')); c.drawPath(cur([(-.38, .22), (-.22, .08), (-.05, -.10), (.18, -.08), (.33, -.20)]), S(.028, '#D8402E')); [c.drawPath(pol([(x - .055, y + .05), (x + .055, y + .05), (x, y - .08)]), F('#5E9A4A')) for x, y in ((-.34, -.14), (-.25, -.20), (.30, .16), (.40, .12), (.02, -.22))]; c.restore(); c.drawPath(q, S(.034)); [c.drawLine(a, -.31, a, .30, S(.014, '#A08A5A')) for a in (-.17, .17)]; x, y = .33, -.20; [c.drawLine(x - .05, y - .05 * s, x + .05, y + .05 * s, S(.034, '#D8402E')) for s in (-1, 1)]; c.restore()
def it_mapa(c, t): c.save(); c.translate(.20, .16); c.rotate(20 + 5 * math.sin(t * 9)); mapa_d(c, .85); c.restore()
def bota_d(c, k=1., cor=('#8A5230', '#B87848', '#5A3018')):
    """hiking boot, sole at the bottom, toe to +x"""
    c.save(); c.scale(k, k); q = cur([(-.20, -.34), (.10, -.36), (.12, -.10), (.34, -.02), (.42, .13), (.40, .20), (-.22, .20), (-.24, -.05)], True, .7); c.drawPath(q, F(cor[0], 1, gl((-.2, -.3), (.4, .2), [cor[1], cor[0], cor[2]], None))); c.drawPath(q, S(E)); s = ret(-.26, .16, .44, .25, .03); c.drawPath(s, F('#3A2B33')); c.drawPath(s, S(.02)); g = ret(-.23, -.40, .13, -.29, .04); c.drawPath(g, F('#F0E4D0')); c.drawPath(g, S(.028)); [c.drawLine(.02, y, .15 + i * .035, y + .015, S(.026, '#F4D88A')) for i, y in enumerate((-.22, -.13, -.04))]; c.restore()
def it_bota(c, t): c.save(); c.translate(.16, .20); c.rotate(18 + 7 * math.sin(t * 9)); bota_d(c, .85); c.restore()
def it_chap(n=0): return lambda c, t: (c.save(), c.translate(.22, .10), c.rotate(24 + 4 * math.sin(t * 9)), c.scale(.8, .8), chapeu_m(c, n), c.restore())
# ---- cast
CIN = ('#C8CCC0', '#A4AA9A', '#7E8676', '#525A4E'); VE = ('#5E8A4E', '#3E6A38', '#2C4E28')
def uni_g(c, w, h, t, k):
    """park ranger: grey shirt, green trousers top, belt, tie, star"""
    simples(c, w, h, t, k, CIN, cinto='#5A3420', bolso=True, botoes='#F0EADC'); a, b = w; q = pol([(-b * 1.3, .84 * h), (b * 1.3, .84 * h), (b * 1.3, h * 1.3), (-b * 1.3, h * 1.3)]); c.drawPath(q, F(VE[1]))
    if not k: x = t * .6; q = pol([(x - .035, .0), (x + .035, .0), (x + .055, .40 * h), (x, .47 * h), (x - .055, .40 * h)]); c.drawPath(q, F('#2E5A34')); c.drawPath(q, S(.014)); s = pol([(x + .16 + (.062 if i % 2 == 0 else .027) * math.sin(i * math.pi / 5), .22 * h - (.062 if i % 2 == 0 else .027) * math.cos(i * math.pi / 5)) for i in range(10)]); c.drawPath(s, F('#FFD23E')); c.drawPath(s, S(.012))
EL['guar'] = D(cab='#8A5230', cab2='#5C3420', chapeu=None, roupa=uni_g, w=(.255, .335), h=.94, perna=.11, bigode=('#7A4526', 1.05, 'morsa'), topo=-.262)
EL['guar_c'] = D(EL['guar'], chapeu='guarda_p', topo=None); EL['guar_m'] = D(EL['guar'], chapeu='guarda_m')
def guarda_po(c, w, h, t, k):
    terno(c, w, h, t, k, ('#D8C6A4', '#BCA680', '#96825E', '#66563A')); x = t * .6
    if not k: q = _tuf([(x - .17, -.06), (x + .17, -.06), (x + .12, .10), (x + .09, .42 * h), (x - .02, .44 * h), (x - .03, .12)], .012, 14, 0.); c.drawPath(q, F('#D8303E')); c.drawPath(q, S(.020))
EL['escul'] = D(EL['velho1'], cab='#8E8890', cab2='#66606A', chapeu='slouch', roupa=guarda_po, bigode=('#7E7882', 1.2, 'morsa'), w=(.265, .345), h=.96, perna=.11)
def fut(c1, c2):
    def f(c, w, h, t, k):
        simples(c, w, h, t, k, c1, botoes=None, bolso=False); a, b = w; x = t * .6; q = cur([(-b * 1.3, .30 * h), (x, .44 * h), (b * 1.3, .30 * h), (b * 1.3, .42 * h), (x, .56 * h), (-b * 1.3, .42 * h)], True, .5); c.drawPath(q, F(c2)); c.drawPath(q, S(.016))
        if not k: c.drawPath(el(x, .22 * h, .075, .075), F('#BFF6FF')); c.drawPath(el(x, .22 * h, .075, .075), S(.022))
    return f
def antena(cor):
    def f(c, p):
        for s in (-1, 1): L = [(s * .14, .0), (s * .20, -.22), (s * .32, -.36 + .02 * math.sin((p.q or 0) * .3 + s))]; c.drawPath(cur(L), S(.062)); c.drawPath(cur(L), S(.030, cor)); c.drawPath(el(*L[-1], .075, .075), F(cor)); c.drawPath(el(*L[-1], .075, .075), S(.030))
        q = cur([(-.42, .06), (-.30, -.12), (0, -.19), (.30, -.12), (.42, .06), (0, -.03)], True, .8); c.drawPath(q, F(cor)); c.drawPath(q, S(E * .8))
    return f
B.HAT.update(ant_r=antena('#FF6AA8'), ant_a=antena('#46D0E8'), ant_v=antena('#9AE05A')); B.YH.update(ant_r=-.30, ant_a=-.30, ant_v=-.30)
EL['fut1'] = D(EL['ruiva'], chapeu='ant_r', roupa=fut(('#F0ECFF', '#C9BEEE', '#A294CC', '#6A5C96'), '#FF6AA8'), sino=None, h=.92, w=(.22, .30), cab='#7A5AD8', cab2='#54389E'); EL['fut2'] = D(EL['sold2'], chapeu='ant_a', roupa=fut(('#E8FBFF', '#AEE4EE', '#7EBCCB', '#467C8A'), '#F2A22E'), cab='#3AA88E', cab2='#23705E'); EL['fut3'] = D(EL['marrom'], chapeu='ant_v', roupa=fut(('#FFF2D8', '#F2D096', '#CFA466', '#8A6432'), '#46B08A'), cab='#E8743A', cab2='#A84A1A')
def vaca(c, t, k=1.):
    """brown and white cow from the side, facing +x, origin on the ground"""
    c.save(); c.scale(k, k); W = E * 1.1; br = '#FBF4EA'; mr = '#8A5232'
    def perna(x, z): q = ret(x - .11, -.62, x + .11, -.02, .05); c.drawPath(q, F(br if not z else '#D8C8BC')); c.drawPath(q, S(W)); u = ret(x - .115, -.13, x + .125, .0, .03); c.drawPath(u, F('#4A3A44')); c.drawPath(u, S(W * .8))
    perna(-.42, 1); perna(.62, 1); perna(-.66, 0); perna(.42, 0); L = [(-.88, -1.18), (-1.06, -.95), (-1.05, -.60 + .04 * math.sin(t * 6))]; c.drawPath(cur(L), S(.075)); c.drawPath(cur(L), S(.035, br)); c.drawPath(el(*L[-1], .07, .10), F(mr)); c.drawPath(el(*L[-1], .07, .10), S(W * .8)); q = el(-.18, -.42, .17, .13); c.drawPath(q, F('#F4A6B0')); c.drawPath(q, S(W * .8))
    q = cur([(-.92, -.90), (-.84, -1.26), (-.30, -1.32), (.40, -1.34), (.80, -1.22), (.88, -.80), (.62, -.50), (-.10, -.44), (-.72, -.50)], True, .8); c.drawPath(q, F(br, 1, gl((0, -1.34), (0, -.42), ['#FFFFFF', br, '#D2C2C0'], [0, .6, 1]))); c.save(); c.clipPath(q, doAntiAlias=True); [c.drawPath(cur([(x + a * w, y + b * h) for a, b in ((-1, .1), (-.5, -.9), (.4, -1), (1, -.2), (.6, .8), (-.4, 1))], True, .8), F(mr)) for x, y, w, h in ((-.52, -1.14, .30, .24), (.18, -.86, .30, .22), (.66, -1.28, .20, .20))]; c.restore(); c.drawPath(q, S(W))
    c.save(); c.translate(1.02, -1.26); c.rotate(3 * math.sin(t * 2.2))
    for s in (-1, 1): P = [(.02 + s * .16, -.24), (.02 + s * .26, -.40), (.02 + s * .20, -.52)]; traco(c, P, [.11, .09, .03], TR); traco(c, P, [.06, .045, .008], '#F0DDB0'); q = cur([(.02 + s * .22, -.14), (.02 + s * .46, -.20), (.02 + s * .48, -.06), (.02 + s * .24, -.02)], True, .8); c.drawPath(q, F(mr)); c.drawPath(q, S(W * .9))
    q = cur([(-.24, -.24), (.02, -.30), (.28, -.24), (.27, .08), (.24, .32), (.02, .38), (-.20, .32), (-.23, .08)], True, .8); c.drawPath(q, F(mr)); c.save(); c.clipPath(q, doAntiAlias=True); c.drawPath(cur([(-.05, -.4), (.09, -.4), (.10, 0), (.02, .1), (-.06, 0)], True, .6), F(br)); c.restore(); c.drawPath(q, S(W)); q = el(.02, .27, .25, .16); c.drawPath(q, F('#F4B8B4')); c.drawPath(q, S(W)); [c.drawPath(el(.02 + s * .10, .25, .034, .045), F('#8A4A52')) for s in (-1, 1)]; c.drawPath(cur([(-.08, .355), (.02, .375), (.12, .355)]), S(.022))
    for s in (-1, 1): c.save(); c.translate(.02 + s * .13, -.05); c.scale(1.05, 1.05); olho(c, 'anel', 0, 0, s, (.2, .4), 0, 1., .036); c.restore()
    c.restore(); c.restore()
def pernas_ar(c, t):
    """two legs sticking up: one boot, one sock with a hole"""
    for s, x in ((-1, -.20), (1, .22)):
        a = 6 * math.sin(t * 13 + s); c.save(); c.translate(x, 0); c.rotate(a + s * 6); g = ret(-.10, -.62, .10, .5, .05); c.drawPath(g, F('#3E6A38')); c.drawPath(g, S(.040)); c.translate(0, -.72); c.scale(s, -1)
        if s < 0: c.scale(.62, .62); bota_d(c)
        else: q = cur([(-.09, -.16), (.08, -.16), (.10, .02), (.27, .07), (.30, .17), (.10, .22), (-.09, .18)], True, .8); c.drawPath(q, F('#F4EFE6')); c.drawPath(q, S(.036)); [c.drawLine(-.085, y, .085, y, S(.040, '#E8322E')) for y in (-.10, -.02)]; g = el(.24, .12, .05, .045); c.drawPath(g, F('#F6D8C4')); c.drawPath(g, S(.02))
        c.restore()
