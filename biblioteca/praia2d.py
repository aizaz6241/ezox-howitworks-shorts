# praia2d.py : beach people (striped swimsuit hero, lifeguard, olympic swimmer, bathers) and drawn water effects: swimming, floating on the back, ring of foam, rider of the duck, postcard, label over a line
from navio2d import *
from praia_medidas import *
import praia_medidas as PM
NQ = plano.NQ
FALA = lambda q: float(plano.BOCA[min(max(int(q), 0), NQ - 1)])
# ---------------------------------------------------------------- clothes and hats
def banho(a, b, calca=None, n=5, liso=False):
    """old-style bathing suit with stripes across, shorts below"""
    def f(c, w, h, t, k):
        W = w[1] * 1.3; c.drawPath(ret(-W, -.35, W, h * 1.25), F(b)); [c.drawPath(cur([(-W, y0), (0, y0 + .03), (W, y0), (W, y0 + h / n / 2), (0, y0 + h / n / 2 + .03), (-W, y0 + h / n / 2)], True, .7), F(a)) for y0 in (np.arange(-1, n + 1) * h / n)] if not liso else None
        if calca: q = pol([(-W, .60 * h), (W, .60 * h), (W, h * 1.3), (-W, h * 1.3)]); c.drawPath(q, F(calca)); c.drawPath(q, S(.020)); x = t * .6; (None if k else (c.drawLine(x - .02, .62 * h, x - .06, .76 * h, S(.02, '#FFFFFF')), c.drawLine(x + .02, .62 * h, x + .05, .75 * h, S(.02, '#FFFFFF'))))
        c.drawRect(skia.Rect.MakeLTRB(-W, -.35, W, h * 1.3), F('#000000', 1, gl((-W, 0), (W, 0), [('#FFFFFF', .22), ('#FFFFFF', 0.), ('#3A1A4A', .26)], [0, .45, 1])))
    return f
def _camisa_sos(c, w, h, t, k):
    simples(c, w, h, t, k, ('#FF6A58', '#E8322C', '#B8221E', '#741210'), botoes=None, bolso=False); x = t * .6
    if k: letra_m(c, 'GUARD', x * .5, .34 * h, .17, '#FFFFFF', esp=0); return
    X, Y = x, .40 * h; c.drawPath(ret(X - .045, Y - .14, X + .045, Y + .14, .01), F('#FFFFFF')); c.drawPath(ret(X - .14, Y - .045, X + .14, Y + .045, .01), F('#FFFFFF')); c.drawPath(cur([(x - .17, -.05), (x - .05, .12), (x + .02, .14)]), S(.018, '#2A2430'))
def _touca_n(c, p):
    """rubber swim cap with goggles over it"""
    tau = math.radians(14 + (p.hp or 0)); t = np.radians(np.linspace(0, 90, 14)); q = solido([(float(max(.47 * math.cos(a) ** .62, .002)), float(-.33 * math.sin(a) ** .92 + .02)) for a in t], tau); c.drawPath(q, F('#2E6EE0', 1, gl((-.47, -.3), (.47, 0), ['#7AB0FF', '#2E6EE0', '#1A469E'], None))); c.save(); c.clipPath(q, doAntiAlias=True); x = (p.vira or 0) * 1.6; c.drawPath(cur([(x - .10, -.6), (x - .13, -.2), (x - .15, .2)]), S(.05, '#FFFFFF')); c.drawPath(cur([(x + .10, -.6), (x + .13, -.2), (x + .15, .2)]), S(.05, '#FFFFFF')); c.restore(); c.drawPath(q, S(E))
B.HAT.update(touca_n=_touca_n, bone_sos=lambda c, p: B.bone(c, p, ('#E8322C', '#FFFFFF', '#B8221E'))); B.YH.update(touca_n=-.30, bone_sos=-.285)
_SM = dict(bigode=None, topo=-.262, cabk=.45)
EL['banh'] = D(EL['vinc'], roupa=banho('#E8322E', '#FFF8EE', '#2E6EC8'), chapeu=None, cab='#8A4E26', cab2='#5A2E14', w=(.255, .33), h=.93, manga='#FCFAF7', calca='#2E6EC8', **_SM)
EL['salva'] = D(EL['vinc'], roupa=_camisa_sos, chapeu='bone_sos', cab='#E8B04A', cab2='#B07A22', w=(.285, .33), h=.98, bigode=('#C88A2A', 1.05, 'guidao'), calca='#B8221E', topo=None)
EL['olimp'] = D(EL['vinc'], roupa=banho('#1A2E6E', '#24409A', '#101E4A', liso=True), chapeu='touca_n', cab='#2A2024', cab2='#1A1216', w=(.31, .30), h=1.0, bigode=None, topo=None, manga='#FCFAF7')
_BN = (('riso1', '#2E9AE0', '#FFFFFF', '#1E5A9A'), ('roxa', '#FF7AA8', '#FFE3EC', None), ('verm', '#FFC42E', '#FFFFFF', '#E87A1E'), ('ruiva', '#38B87A', '#F4FFE8', None), ('barba', '#7A5AC8', '#F4EEFF', '#4A3488'), ('pal', '#FF8A2E', '#FFF3DC', '#8A4A1E'), ('trab2', '#E8322E', '#FFFFFF', '#2A2A4A'), ('marrom', '#22A0A0', '#E6FFFA', '#14606A'), ('velho1', '#8A5A3A', '#F6E6D0', '#5A3420'), ('op', '#3E6EC8', '#FFE98A', '#1E3A7E'))
for i, (n_, a, b, k) in enumerate(_BN): EL['ban%d' % i] = D(EL[n_], roupa=banho(a, b, k, n=(5, 6, 4)[i % 3]), manga='#FCFAF7', **({'calca': k} if k else {}))
EL['guri2'] = D(EL['guri'], roupa=banho('#8AE08A', '#FFFFFF', '#2E9246'), chapeu='palheta2', manga='#FCFAF7'); BAN = tuple('ban%d' % i for i in range(10)) + ('guri2',)
def creme(c, s, q):
    """white sun cream on the nose and a curl of hair (hero, use as frente=)"""
    p = s.p; c.save(); c.rotate(p.ang or 0)
    if not p.nuca: x = (p.vira or 0) * 1.18; y = .115 + (p.sobe or 0); g = cur([(x - .15, y + .015), (x, y - .035), (x + .15, y + .015), (x + .13, y + .055), (x, y + .025), (x - .13, y + .055)], True, .8); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.016, '#8AA4C8'))
    c.drawPath(cur([(.02, -.45), (-.03, -.60), (.10, -.66), (.14, -.56)]), S(.075)); c.drawPath(cur([(.02, -.45), (-.03, -.60), (.10, -.66), (.14, -.56)]), S(.038, EL['banh'].cab)); c.restore()
def junta(*fs): return lambda c, s, q: [f(c, s, q) for f in fs if f]
def medalha_o(c, s, q):
    x, y = (float(v) for v in (s.N if hasattr(s, 'N') else (0, .5))); c.save(); c.translate(0, .60); c.drawLine(-.17, -.10, 0, .22, S(.055, '#E8322E')); c.drawLine(.17, -.10, 0, .22, S(.055, '#E8322E')); c.drawPath(el(0, .30, .13, .13), F('#FFC82E', 1, gl((-.1, .2), (.1, .4), ['#FFF0A0', '#FFC82E', '#C8821A'], None))); c.drawPath(el(0, .30, .13, .13), S(.028)); letra_m(c, '1', 0, .30, .16, '#8A5A0A', esp=0); c.restore()
# ---------------------------------------------------------------- people in the water
def anel_agua(Q, q, P, r=.42, forca=1., O=None):
    """broken white ring where a body goes through the surface"""
    z = P[2] if len(P) > 2 else 0.; p, zz, f = proj(q, (P[0], P[1], z)); C, R_, _ = cam(q)
    if zz < .4: return
    h = max(.10, abs(R_[2, 2]))
    def fn(c):
        for i, (k, w, a) in enumerate(((1.0, .070, .95), (1.42 + .10 * math.sin(q * .21), .045, .55), (1.95 + .12 * math.sin(q * .17 + 1), .030, .30))):
            pts = [(float(p[0]) + f / zz * r * k * math.cos(t) * (1 + .016 * math.sin(t * 5 + q * .15 + i)), float(p[1]) + f / zz * r * k * h * math.sin(t) * (1 + .022 * math.sin(t * 7 - q * .13))) for t in np.linspace(0, 6.283, 44)[:-1]]; c.drawPath(cur(pts, True, 1.), S(max(2., f / zz * w * forca), '#F6FFFF', a))
    camada_z(Q, q, fn, zz, .9)
def nadador(nome, fn, caras, q0, q1, r=0, passo=13, U=.60, fundo=-1.12, fase=0, K=None, forte=1., fr=24, **k):
    """front crawl: arms take turns, body under the water (hidden by the sea)"""
    C_ = {q0 - 30: dict(E=(.30, .55, -.35), D=(.30, .75, .40), r=r, fr=fr)}; i = 0; a = q0 - 26 - (q0 - 26 - fase) % passo
    while a < q1 + 10:
        d = (a - fase) // passo; m, o = ('D', 'E') if d % 2 == 0 else ('E', 'D'); C_[a] = {m: (.34, .30, .95 * forte), o: (.26, .55, -.45), 'ramp': 5, 'inc': 7 * forte * (1 if m == 'D' else -1)}; C_[a + passo // 2] = {m: (.22, 1.0, .10), 'ramp': 5}; a += passo
    for a, d in (K or {}).items(): C_.setdefault(a, {}).update(d)
    p = lambda q: (*fn(q)[:2], (fn(q)[2] if len(fn(q)) > 2 else 0.) + fundo + .05 * math.sin((q - fase) * .24)); s = Ator(nome, p, C_, caras, q0, q1, U=U, pes='livre', sombra=0, anda=False, **k); s.passo, s.fase0, s.fn = passo, fase, fn; return s
def respingo(Q, q, P, q0, tam=1., n=12, seed=0, dur=20):
    """drops on arcs and a low puff of foam: does not hide the face"""
    t = q - q0
    if t < 0 or t > dur + 6: return
    r = random.Random(seed + q0); L = []; u = t / 30.
    for j in range(n):
        a = r.uniform(0, 6.28); v = r.uniform(.4, 1.) * tam; vz = r.uniform(.6, 1.35) * tam; w = np.array(P, float) + [math.cos(a) * v * u * 2.2, math.sin(a) * v * u * 1.4, vz * 4.6 * u - 5.2 * u * u * max(tam, .6)]
        if w[2] < P[2] - .1: continue
        p, z, f = proj(q, w); (L.append((p, f / z * r.uniform(.03, .08) * tam, r.choice(('#FFFFFF', '#DDF4FB', '#9AD8EC')))) if z > .4 else None)
    p, z, f = proj(q, P); k = min(1, t / 4.) * max(0, 1 - t / (dur + 2.))
    Q.pinta(lambda c: ([(c.drawPath(el(float(p[0]) + f / z * tam * .42 * dx * (.6 + u), float(p[1]) - f / z * tam * dy * k, f / z * tam * rr * k, f / z * tam * rr * k * .8), F('#FFFFFF', .92))) for dx, dy, rr in ((-1, .06, .20), (-.4, .18, .25), (.3, .15, .24), (.95, .05, .19), (0, .04, .28))] if k > .05 and z > .4 else None, [(c.drawPath(el(float(p_[0]), float(p_[1]), k_, k_ * 1.25), F(cr)), c.drawPath(el(float(p_[0]), float(p_[1]), k_, k_ * 1.25), S(k_ * .28, '#2E7C9C', .55))) for p_, k_, cr in L]))
def pinta_nado(Q, q, s, tam=.42, frente=(0, -.5), n=9, anel=True, lado=1):
    """draws the swimmer with foam and a splash for every stroke"""
    P = s.fn(q); z = P[2] if len(P) > 2 else 0.
    if anel: anel_agua(Q, q, (P[0], P[1], z + .02), .40)
    s.desenha(Q, q)
    for j in range(4):
        a = q - (q - s.fase0) % s.passo - j * s.passo + s.passo // 2 + 2
        if 0 <= q - a < 30: d = (a - s.fase0) // s.passo; w = s.fn(a); respingo(Q, q, (w[0] + frente[0] + (-.55 if d % 2 == 0 else .55) * (1 if abs(frente[1]) > .2 else .2) * lado, w[1] + frente[1], z + .03), a, tam, n, a * 3, 20)
def banhista(i, x, y, q0, q1, r=0, fundo=-.72, pula=True, cara=None, U=.58, O=None, **k):
    """bather standing in the waves, hopping and waving"""
    g = random.Random(i * 31 + 7); K = {q0 - 30: dict(E=(-.42, .5), D=(.42, .5), r=r + g.uniform(-25, 25))}; a = q0 - 20 + g.randint(0, 20)
    while a < q1 and pula: al = g.random() < .6; K[a] = dict(E=(.60, .15, .75) if al else (-.6, .1), D=(.60, .15, .8) if al else (.6, .1), pula=.30 * (g.random() < .7), ramp=5); K[a + 7] = dict(pula=0, ramp=5); K[a + 14] = dict(E=(-.5, .25), D=(.5, .25)); a += g.randint(24, 44)
    b = (lambda q: (0, 0, fundo + .75 * float(O.altura(x, y, q)))) if O else (lambda q: (0, 0, fundo + .05 * math.sin(q * .2 + i))); s = Ator(BAN[i % len(BAN)], [(q0, (x, y))], K, [(q0 - 30, cara or g.choice(('feliz', 'sorri', 'feliz', 'uau')))], q0, q1, U=U, sem=i * 5, sombra=0, base=b, anda=False, **k); s.xy = (x, y); return s
def na_agua(Q, q, L_, O=None):
    for s in sorted(L_, key=lambda s: -prof_(q, s.xy)): x, y = s.xy; anel_agua(Q, q, (x, y, .05 + (.7 * float(O.altura(x, y, q)) if O else 0)), .34, .8); s.desenha(Q, q)
def prof_(q, xy): C, R_, _ = cam(q); return float((np.array([xy[0], xy[1], 0.]) - C) @ R_[:, 2])
def na_areia(i, x, y, q0, q1, r=0, senta_=False, cara='sorri', K=None, olhar=None, U=.58, deita=False, **k):
    """bather on the sand, standing or sitting"""
    z = float(PM.chao(x, y)); k0 = dict(E=(-.42, .85), D=(.42, .85), r=r); KK = {q0 - 30: k0}
    if senta_: k0.update(ag=.80, fr=-16, E=(-.55, .75), D=(.55, .75))
    for a, d in (K or {}).items(): KK[a] = dict(d, **({'ag': d['ag'] + .8} if senta_ and 'ag' in d else {}))
    s = Ator(BAN[i % len(BAN)], [(q0, (x, y, z - (.18 if senta_ else 0)))], KK, [(q0 - 30, cara)] if isinstance(cara, str) else cara, q0, q1, U=U, sem=i * 7 + 2, anda=False, pes='sentado' if senta_ else 'passo', sombra=.45, olhar=olhar, **k); s.xy = (x, y); return s
def monta(K, caras, q0, q1, fn, nome='banh', atras=-.34, alto=-.26, U=.56, ag=.52, **k):
    """rider: sits in the ring of the duck (fn(q)[0] = place of the duck, nose towards +y)"""
    K = {a: dict(d) for a, d in K.items()}; a0 = min(K)
    for a, d in K.items():
        if a == a0: d.setdefault('ag', 0); d.setdefault('fr', -14)
        if 'ag' in d: d['ag'] = d['ag'] + ag
    ex = dict(k.pop('extra', {}), pernas=[]); return Ator(nome, [(q0, (0, 0, 0))], K, caras, q0, q1, U=U, pes='sentado', sombra=0, anda=False, Lp=1.12, extra=ex, base=lambda q: tuple(np.array(fn(q)[0]) + [0, atras, alto]), **k)
def boiando(Q, q, s, cor=('#E8322E', '#FFF8EE')):
    """call after drawing the actor: belly and toes of somebody who floats on the back, seen from the feet"""
    m, H_ = s.m, s.Hc
    def f(c): A = skia.Matrix(); A.setAll(m.M[0, 0], m.M[0, 1], m.p0[0], m.M[1, 0], m.M[1, 1], m.p0[1], 0, 0, 1); c.concat(A); c.translate(float(H_[0]), float(H_[1])); barriga(c, s, q, cor)
    Q.pinta(f)
def barriga(c, s, q, cor=('#E8322E', '#FFF8EE')):
    """belly and toes, origin at the middle of the head"""
    b = .02 * math.sin(q * .12); c.save(); c.translate(0, .76 + b); g = el(0, 0, .43, .33); c.drawPath(g, F(cor[1])); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawPath(cur([(-.6, y), (0, y + .10), (.6, y), (.6, y + .06), (0, y + .16), (-.6, y + .06)], True, .7), F(cor[0])) for y in (-.44, -.30, -.16, -.02)]; c.drawPath(ret(-.6, .10, .6, .4), F('#2E6EC8')); c.restore(); c.drawPath(g, S(E))
    for sg in (-1, 1):
        x = sg * .20; y = .52 + .03 * math.sin(q * .2 + sg); g = cur([(x - .10, y + .13), (x - .12, y - .06), (x - .03, y - .20), (x + .07, y - .16), (x + .12, y), (x + .10, y + .13)], True, .8); c.drawPath(g, F('#FCFAF7')); c.drawPath(g, S(E * .95)); [c.drawPath(el(x + (j - 1.5) * .055, y - .19 + .02 * abs(j - 1), .034, .036), F('#FCFAF7')) for j in range(4)]; [c.drawPath(el(x + (j - 1.5) * .055, y - .19 + .02 * abs(j - 1), .034, .036), S(.020)) for j in range(4)]
    c.restore()
# ---------------------------------------------------------------- drawings on the picture
def cartao(Q, q, P0, P1, q0, q1, txt='WISH YOU WERE HERE', topo=.0):
    """postcard frame round a rectangle of the world (two opposite corners)"""
    if not q0 <= q < q1: return
    a, b = proj(q, P0)[0], proj(q, P1)[0]; x0, x1, y0, y1 = min(a[0], b[0]), max(a[0], b[0]), min(a[1], b[1]), max(a[1], b[1]); m = ((x0 + x1) / 2, (y0 + y1) / 2); w, h = x1 - x0, y1 - y0; k = salta(q - q0, .8, .34, .5); al = min(1, (q1 - q) / 5.)
    def f(c):
        c.save(); c.translate(float(m[0]), float(m[1])); c.rotate(-4 * k); c.scale(k, k); W, H_ = w / 2 + 26, h / 2 + 26; g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(-W, -H_, W, H_ + 74)); d = skia.Path(); d.addRect(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)); g2 = skia.Op(g, d, skia.PathOp.kDifference_PathOp); s_ = F('#1A1026', .45); s_.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14)); c.save(); c.translate(8, 14); c.drawPath(g2, s_); c.restore(); c.drawPath(g2, F('#FFFDF4')); c.drawPath(g, S(6)); c.drawPath(d, S(4)); letra(c, txt, 0, h / 2 + 46, 40, '#E8322E', esp=0, larg=w)
        c.translate(w / 2 - 44, -h / 2 + 46); c.rotate(6); q_ = ret(-40, -46, 40, 46, 2); c.drawPath(q_, F('#FFFFFF')); c.drawPath(q_, S(4)); c.drawPath(ret(-32, -38, 32, 38, 2), F('#3E9AE0')); c.save(); c.translate(-4, 10); c.scale(24, 24); pato_ic(c); c.restore(); c.restore()
    Q.pinta(f, alfa=al)
def pato_ic(c, w=.10):
    """small drawing of the duck, unit = 1"""
    b = cur([(-1.15, -.45), (-.95, .10), (-.70, .45), (.10, .55), (.75, .40), (.95, .0), (.60, -.20), (-.20, -.05), (-.80, -.15)], True, .8); h = el(.62, -.62, .46, .44); n = pol([(.35, -.4), (.95, -.4), (.85, .1), (.30, .1)])
    [(c.drawPath(g, S(w * 2.2))) for g in (b, h, n)]; [c.drawPath(g, F('#FFCB1E')) for g in (b, n, h)]; g = cur([(.98, -.62), (1.42, -.58), (1.40, -.44), (.96, -.40)], True, .7); c.drawPath(g, F('#FF7A14')); c.drawPath(g, S(w)); c.drawPath(ret(.46, -.86, 1.06, -.60, .08), F('#14121C'))
def medida_h(Q, q, A, B_, q0, q1, txt, t=120, cor='#FFD23E'):
    """measuring line across, label above it"""
    if not q0 <= q < q1: return
    k = min(1., mov.quica(q - q0, .2, .3, .2)); al = min(1, (q1 - q) / 5.); a, b = proj(q, A)[0], proj(q, B_)[0]; m = (a + b) / 2; a, b = m + (a - m) * k, m + (b - m) * k; u = (b - a) / (np.hypot(*(b - a)) + 1e-6); n = np.array([-u[1], u[0]]) * 30
    def f(c):
        for w, cr in ((26, '#1A1420'), (13, cor)):
            c.drawLine(*map(float, a), *map(float, b), S(w, cr))
            for e, s in ((a, 1), (b, -1)): c.drawPath(pol([tuple(map(float, e + u * s * 34 + n)), tuple(map(float, e)), tuple(map(float, e + u * s * 34 - n))], False), S(w, cr))
        kk = salta(q - q0 - 4, .8, .4, .5)
        if kk > .02: c.save(); c.translate(float(m[0]), float(m[1]) - t * .75); c.scale(kk, kk); letra(c, txt, 0, 0, t, cor); c.restore()
    Q.pinta(f, alfa=al)
def bolha_z(c, s, q):
    """foam hat of a man in the bath"""
    [(c.drawPath(el(x, y, r, r), S(.07)), ) for x, y, r in ((-.28, -.42, .17), (-.05, -.55, .21), (.22, -.46, .18), (.05, -.72, .13))]; [(c.drawPath(el(x, y, r, r), F('#FFFFFF', 1, gr((x - r * .3, y - r * .4), r * 1.4, ['#FFFFFF', '#EAF6FF', '#BFDDF4'], None)))) for x, y, r in ((-.28, -.42, .17), (-.05, -.55, .21), (.22, -.46, .18), (.05, -.72, .13), (-.16, -.40, .14), (.10, -.42, .14))]
def tampinha(sobe=lambda q: 1., comp=.75):
    """bath plug on a chain, hanging from the right hand"""
    def f(c, s, q):
        if sobe(q) < .05: return
        x, y = mao_de(s, 'D'); b = .10 * math.sin(q * .33); [(c.drawPath(el(x + b * j / 9., y + comp * j / 9., .032, .032), F('#E8F0FA')), c.drawPath(el(x + b * j / 9., y + comp * j / 9., .032, .032), S(.014))) for j in range(10)]; c.save(); c.translate(x + b, y + comp + .04); c.rotate(b * 60); g = pol([(-.15, .0), (.15, .0), (.12, .13), (-.12, .13)]); c.drawPath(g, F('#2A2834')); c.drawPath(g, S(.03)); c.drawPath(ret(-.18, -.05, .18, .01, .02), F('#3E3A4C')); c.drawPath(ret(-.18, -.05, .18, .01, .02), S(.026)); c.restore(); [gota(c, x + b + dx, y + comp + .22 + ((q * .035 + dx * 3) % 1) * .35, .8, .9) for dx in (-.08, .05)]
    return f
