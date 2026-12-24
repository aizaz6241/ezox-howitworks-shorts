# navio2d.py : people of the harbour and drawn effects: welding light, smoke with wind, gulls, thrown rope, wave curves, cut water, pillow, shovel, torch, brush pole, headphones
from aviao2d import *
from navio_medidas import *
from elenco import macacao
Y_ = lambda c: (c[0], c[1], c[2])
# ---------------------------------------------------------------- cast
def _oculos(c, p, y=-.20, cor='#3A3440', vd='#7ADCE8'):
    """goggles pushed up on the cap"""
    x = (p.vira or 0) * 1.3; y += (p.sobe or 0) * .6; c.save(); c.drawPath(cur([(-.43, y + .02), (x, y + .05), (.43, y + .02)]), S(.085)); c.drawPath(cur([(-.43, y + .02), (x, y + .05), (.43, y + .02)]), S(.05, '#8A5A3A'))
    if not p.nuca:
        for sg in (-1, 1): q = el(x + sg * .135, y + .02, .125, .105); c.drawPath(q, F(cor)); c.drawPath(q, S(.03)); q = el(x + sg * .135, y + .02, .085, .068); c.drawPath(q, F(vd, 1, gl((x + sg * .135 - .08, y - .05), (x + sg * .135 + .08, y + .08), ['#E8FFFF', vd, '#2A7A90'], None))); c.drawPath(q, S(.014))
    c.restore()
def _bone_sold(c, p): B.plana(c, p, ('#B8743A', '#E0A060', '#7E4A20')); _oculos(c, p)
def _cap_capitao(c, p):
    """white captain's hat with a gold band"""
    tau = math.radians(20 + (p.hp or 0)); yaw = (p.vira or 0) * 260; f = np.linspace(-80, 80, 40); ro = .42 + .17 * np.cos(np.radians(f * .98)) ** .8; fo = np.radians(f + yaw); ex = np.c_[ro * np.sin(fo), .128 * math.cos(tau) + ro * np.cos(fo) * math.sin(tau)]; inn = anel(.41, .03, tau, 40, -80 + yaw, 80 + yaw)
    if not p.nuca: q = pol(np.vstack([ex, inn[::-1]])); c.drawPath(q, F('#1E1B22')); c.drawPath(q, S(E * .9))
    q = solido([(.415, .03), (.428, -.05), (.50, -.200)], tau); c.drawPath(q, F('#F6F4F0', 1, gl((-.45, 0), (.45, 0), ['#FFFFFF', '#F4F0EC', '#C4BCC8'], [0, .45, 1]))); c.save(); c.clipPath(q, doAntiAlias=True); c.drawPath(pol(anel(.42, .0, tau, 34, -92, 92), False), S(.095)); c.drawPath(pol(anel(.42, .0, tau, 34, -92, 92), False), S(.070, '#23305A')); c.restore(); c.drawPath(q, S(E)); t = pol(anel(.50, -.200, tau)); c.drawPath(t, F('#FFFFFF')); c.drawPath(t, S(E * .85))
    if not p.nuca: a = math.radians(yaw); X = .42 * math.sin(a); Y = .42 * math.cos(a) * math.sin(tau) - .03; c.drawPath(el(X, Y, .065, .065), F('#FFC83E')); c.drawPath(el(X, Y, .065, .065), S(.018)); c.drawLine(X, Y - .035, X, Y + .035, S(.018)); c.drawLine(X - .03, Y + .015, X + .03, Y + .015, S(.018))
B.HAT.update(bone_sold=_bone_sold, cap_capitao=_cap_capitao); B.YH.update(bone_sold=-.30, cap_capitao=-.36)
def jaqueta(cor, ouro='#FFC83E'):
    """double-breasted captain's jacket"""
    def f(c, w, h, t, k):
        terno(c, w, h, t, k, cor)
        if k: return
        x = t * .6; [botao(c, x + s * .085, y * h, .024, ouro) for s in (-1, 1) for y in (.50, .66, .82)]; [c.drawLine(s * w[0] * .75, .03, s * w[0] * 1.05, .06, S(.07, ouro)) for s in (-1, 1)]
    return f
def regata(cor):
    """stoker: sleeveless vest and braces"""
    def f(c, w, h, t, k):
        a, b = w; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.2), F(cor[1], 1, gl((-b, 0), (b, 0), list(cor), None))); x = t * .6; q = ret(-b * 1.2, .62 * h, b * 1.2, h * 1.25); c.drawPath(q, F('#4A4458')); c.drawPath(q, S(.018)); [c.drawLine(x + s * .15, .64 * h, x + s * .18, -.1, S(.05)) for s in (-1, 1)]; [c.drawLine(x + s * .15, .64 * h, x + s * .18, -.1, S(.030, '#C8502A')) for s in (-1, 1)]; r = random.Random(3); [c.drawPath(el(r.uniform(-b, b), r.uniform(.05, .6) * h, .035, .022), F('#3A3240', .35)) for _ in range(7)]
    return f
_S = dict(bigode=None, topo=-.262, cabk=.45)
EL['heroi'] = D(EL['mec'], chapeu='bone_sold', cab='#8A4A24', cab2='#5C2E14')
EL['patrao'] = D(EL['juiz2'], chapeu='coco', roupa=lambda *a: terno(*a, cor=('#B88AD0', '#8A5AAE', '#6E4490', '#42245C')), w=(.32, .45), h=.98, bigode=('#6A6470', 1.25, 'morsa'))
EL['capk'] = D(EL['guarda'], chapeu='cap_capitao', roupa=jaqueta(('#4E62A0', '#2E3E74', '#22305C', '#111A38')), bigode=('#2A2024', 1.2, 'guidao'), cab='#2E2428', cab2='#1C1418', w=(.29, .37), h=.98)
EL['fog1'] = D(EL['trab1'], roupa=regata(('#FFFFFF', '#E8E0DC', '#BDB2B8'))); EL['fog2'] = D(EL['ajud'], roupa=regata(('#FFC08A', '#E88A4A', '#B85E28')), chapeu='capazul', bigode=('#C8622A', 1.05, 'escova'))
EL['pintor'] = D(EL['pal'], roupa=macacao, chapeu='palheta2', h=.86)
POVO = ('riso1', 'roxa', 'verm', 'ruiva', 'barba', 'pal', 'trab2', 'moderna', 'marrom', 'velho1', 'xale', 'op')
# ---------------------------------------------------------------- hand props
def tocha(liga=lambda q: True, ponta=.34):
    """welding torch in the right hand; the flame is drawn by `solda`"""
    def f(c, s, q):
        a = np.array(mao_de(s, 'D')); b = np.array(s.J['cD'], float); u = a - b; u = u / (np.hypot(*u) + 1e-6); p, m = a - u * .10, a + u * ponta; k = m + np.array([u[0] * .10 + u[1] * .06, u[1] * .10 - u[0] * .06]); P = [tuple(map(float, x)) for x in (p, m, k)]; c.drawPath(cur(P), S(.115)); c.drawPath(cur(P), S(.066, '#E0A83E')); c.drawLine(*P[0], *(float(v) for v in p + u * .20), S(.10, '#D8302E'))
    return f
def solda(Q, q, P, q0, q1, tam=1., seed=0, faz=1.):
    """welding light: blue-white star, glow and a rain of sparks at a world point"""
    if not q0 <= q < q1: return
    p, z, f = proj(q, P); k = f / z * tam; pis = .72 + .28 * math.sin(q * 2.9) * math.cos(q * 1.7); x, y = map(float, p); Q.brilho(x, y, k * .55, '#7AC0FF', .55 * pis); Q.brilho(x, y, k * .16, '#FFFFFF', 1.); Q.estrela(x, y, k * (.62 + .25 * pis), '#E8F6FF', 1., q * 23, 6, .03); L = []
    for a in range(max(q0, q - 22), q + 1):
        r = random.Random(a * 13 + seed)
        for _ in range(3):
            t = (q - a) / 30.; v = np.array([r.uniform(-1.9, 1.9), r.uniform(-2.2, .2), r.uniform(-.3, 2.6)]) * faz; g = lambda t: np.array(P, float) + v * t + np.array([0, 0, -4.9 * t * t]); A, za, _ = proj(q, g(t)); B_, zb, _ = proj(q, g(max(0, t - .035)))
            if min(za, zb) > .4 and t < .7 * r.uniform(.5, 1.1): L.append((A, B_, max(2., f / za * .016), t / .7))
    Q.pinta(lambda c: [c.drawLine(*map(float, A), *map(float, B_), S(w, '#FFF6C8' if u < .3 else '#FFC23E' if u < .7 else '#FF7A2A')) for A, B_, w, u in L], luz=6, gan=.8)
def travesseiro(k=1., aperta=lambda q: 0.):
    """pillow hugged with both arms"""
    def f(c, s, q):
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; e = aperta(q); c.save(); c.translate(float(m[0]), float(m[1]) + .02); c.rotate(-7 + 2 * math.sin(q * .3)); c.scale(k * (1 + .06 * e), k * (1 - .08 * e)); g = cur([(-.50, -.34), (0, -.26), (.50, -.34), (.43, 0), (.50, .34), (0, .27), (-.50, .34), (-.43, 0)], True, .7); c.drawPath(g, F('#FFFFFF', 1, gl((-.5, -.3), (.5, .4), ['#FFFFFF', '#F4F0F8', '#C8C0DC'], None))); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawLine(x, -.5, x, .5, S(.035, '#8AB4F0', .75)) for x in (-.36, -.18, .0, .18, .36)]; c.restore(); c.drawPath(g, S(E * 1.1)); [c.drawPath(cur([(sx * .40, sy * .24), (sx * .28, sy * .17), (sx * .22, sy * .19)]), S(.022, '#8A84A0')) for sx in (-1, 1) for sy in (-1, 1)]; c.restore()
        for P in (a, b): h = el(float(P[0]), float(P[1]) + .02, .085, .075); c.drawPath(h, F('#FFFFFF')); c.drawPath(h, S(.03))
    return f
def pa_c(cheia=lambda q: 1.):
    """shovel held with both hands, coal on the blade"""
    def f(c, s, q):
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); u = b - a; u = u / (np.hypot(*u) + 1e-6); n = np.array([-u[1], u[0]]); p0, p1 = a - u * .30, b + u * .42; c.drawLine(*map(float, p0), *map(float, p1), S(.10)); c.drawLine(*map(float, p0), *map(float, p1), S(.058, '#C8843E')); P = [p1 - n * .05, p1 - n * .20 + u * .10, p1 - n * .18 + u * .46, p1 + u * .52, p1 + n * .18 + u * .46, p1 + n * .20 + u * .10, p1 + n * .05]; g = pol([tuple(map(float, x)) for x in P])
        if cheia(q) > .3: r = random.Random(2); [(c.drawPath(el(float(x[0]), float(x[1]), .10, .085), F('#2A2832')), c.drawPath(el(float(x[0]), float(x[1]), .10, .085), S(.025))) for x in [p1 + u * r.uniform(.12, .42) + n * r.uniform(-.13, .13) + np.array([0, -.08]) for _ in range(7)]]
        c.drawPath(g, F('#98A2B4', 1, gl(tuple(map(float, p1 - n * .2)), tuple(map(float, p1 + n * .2)), ['#D8E0EC', '#7A8496'], None))); c.drawPath(g, S(.04))
    return f
def lenco(liga=lambda q: True):
    """big white handkerchief"""
    def f(c, s, q):
        if not liga(q): return
        x, y = mao_de(s, 'D'); b = .05 * math.sin(q * .5); g = cur([(x - .06, y - .06), (x + .22, y - .16 + b), (x + .30, y + .10), (x + .20, y + .34 + b), (x + .02, y + .30), (x - .12, y + .12)], True, .7); c.drawPath(g, F('#FFFFFF')); [c.drawPath(el(x + dx, y + dy, .03, .03), F('#E8322E')) for dx, dy in ((.05, .02), (.16, .12), (.08, .20), (.20, -.04))]; c.drawPath(g, S(.032))
    return f
def fones(c, s, q):
    """headphones over the ears"""
    p = s.p; c.save(); c.rotate(p.ang or 0); x = (p.vira or 0) * .5; c.drawPath(cur([(-.46, .04), (-.42, -.34), (x, -.56), (.42, -.34), (.46, .04)]), S(.13)); c.drawPath(cur([(-.46, .04), (-.42, -.34), (x, -.56), (.42, -.34), (.46, .04)]), S(.080, '#E8432E'))
    for sg in (-1, 1): g = ret(sg * .47 - .105, -.10, sg * .47 + .105, .25, .09); c.drawPath(g, F('#3A3648', 1, gl((sg * .47 - .1, 0), (sg * .47 + .1, 0), ['#6A6480', '#2A2636'], None))); c.drawPath(g, S(E)); c.drawLine(sg * .47, -.01, sg * .47, .15, S(.035, '#FF8A6A'))
    c.restore()
# ---------------------------------------------------------------- world effects
def fumaca(Q, q, P, q0, q1, cor=('#3E3A46', '#7E7884', '#B8B2BC'), vento=(-5., 0., 1.6), tam=1.1, vida=54, passo=3, alfa=.8, seed=0, adianta=60):
    """funnel smoke that drifts with the wind. P = point or function(q)"""
    L = []
    for k in range(q0 - adianta, min(q, q1) + 1):
        if k % passo: continue
        r = random.Random(k * 7 + seed); t = q - k; vd = vida * r.uniform(.8, 1.2)
        if t > vd: continue
        u = t / vd; p0 = np.array(P(k) if callable(P) else P, float); s = t / 30.; w = p0 + np.array(vento) * s * r.uniform(.85, 1.1) + np.array([r.uniform(-.4, .4), r.uniform(-.4, .4), r.uniform(-.2, .3)]) * tam * (.3 + 2 * u); a, z, f = proj(q, w)
        if z < .5: continue
        ra = tam * (.45 + 1.7 * u) * f / z; al = alfa * min(1, t / 3 + .3) * (1 - u) ** .9
        if getattr(Q, 'z', None) is not None: xi, yi = int(np.clip(a[0] * Q.e, 0, Q.W - 1)), int(np.clip(a[1] * Q.e, 0, Q.H - 1)); al *= float(np.clip((Q.z[yi, xi] - z + 1.5) / 1., 0, 1))
        L.append((float(a[0]), float(a[1]), ra, r.uniform(.25, .95), al))
    Q.nuvem(L, cor, esc=.5, amp=.5, macio=.5, seed=seed) if L else None
def gaivota(Q, q, P, U=.8, fase=0., lado=1):
    """gull"""
    p, z, f = proj(q, P)
    if z < 1.: return
    k = f / z * U; a = math.sin(q * .38 + fase); c_ = lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.scale(k * lado, k), [(c.drawPath(g, F(cr)), c.drawPath(g, S(.05))) for g, cr in ((cur([(-.05, 0), (-.35, -.30 * a - .12), (-.85, -.42 * a + .08), (-.40, -.08 * a + .06)], True, .7), '#E4E8F0'), (cur([(.42, -.05), (.20, -.16), (-.25, -.06), (-.48, .02), (-.20, .11), (.20, .09)], True, .8), '#FFFFFF'), (cur([(.02, 0), (.18, -.34 * a - .12), (.55, -.60 * a), (.30, -.05 * a + .08)], True, .7), '#F6F8FC'))], c.drawPath(pol([(.41, -.09), (.58, -.03), (.41, .02)]), F('#FFB02E')), c.drawPath(el(.30, -.07, .025, .025), F(TR)), c.restore()); Q.pinta(c_)
def corda2(Q, q, P, esp=.05, cor='#E8C07A'):
    """rope through world points"""
    L = [proj(q, p) for p in P]
    if min(l[1] for l in L) < .4: return
    w = max(5., L[len(L) // 2][2] / L[len(L) // 2][1] * esp); g = cur([tuple(map(float, l[0])) for l in L], False, .8); Q.pinta(lambda c: (c.drawPath(g, S(w * 1.75)), c.drawPath(g, S(w, cor))))
def agua_c(Q, q, yc, h, x0, x1, fundo=-40., cor=('#8FE8EC', '#2A98B0', '#0B4A62'), alfa=(.42, .22, .40), n=150, bolha_=True, seed=1, esp=9):
    """drawn face of the cut water: tint with a bright rim that follows h(x, q)"""
    X = np.linspace(x0, x1, n); L_ = [proj(q, (x, yc, h(x, q))) for x in X]; L_ = [tuple(map(float, p[0])) for p in L_ if p[1] > .3]
    if len(L_) < 2: return
    ym = float(np.mean([p[1] for p in L_])); g = pol(L_ + [(L_[-1][0], 3200.), (L_[0][0], 3200.)]); Q.pinta(lambda c: (c.drawPath(g, F(cor[0], 1, gl((0, ym - 60), (0, ym + 1100), [(cor[0], alfa[0]), (cor[1], alfa[1]), (cor[2], alfa[2])], [0, .30, 1]))), c.drawPath(pol(L_, False), S(esp * 1.9, '#0E5870', .55)), c.drawPath(pol([(x, y - esp * .5) for x, y in L_], False), S(esp, '#F2FEFF', .95))))
def curva_m(Q, q, fn, x0, x1, y, cor, esp=20, n=90, alfa=1., traco_=False, ate=1.):
    """fat wave line drawn in the world"""
    X = np.linspace(x0, x0 + (x1 - x0) * ate, max(3, int(n * ate))); L_ = [proj(q, (x, y, fn(x))) for x in X]; L_ = [tuple(map(float, p[0])) for p in L_ if p[1] > .3]
    if len(L_) < 3 or alfa <= 0: return
    def f(c):
        if traco_: [c.drawPath(pol(L_[i:i + 4], False), S(esp + 12, '#1A1420')) for i in range(0, len(L_) - 3, 6)]; [c.drawPath(pol(L_[i:i + 4], False), S(esp, cor)) for i in range(0, len(L_) - 3, 6)]
        else: c.drawPath(pol(L_, False), S(esp + 13, '#1A1420')); c.drawPath(pol(L_, False), S(esp, cor))
    Q.pinta(f, alfa=min(1, alfa))
def seta_v(Q, q, P, q0, q1, cima=True, tam=3., cor='#FFD23E', txt=None, t=96, lado=0):
    """fat up or down arrow at a world point with a word beside it"""
    if not q0 <= q < q1: return
    seta(Q, q, P, q0, q1, tam, 0 if cima else 180, cor, .25)
    if txt: p, z, f = proj(q, P); k = salta(q - q0, .8, .38, .6) * min(1, (q1 - q) / 5); Q.pinta(lambda c: (c.save(), c.translate(cabe(float(p[0]) + lado, txt, t), float(p[1]) + (-1 if cima else 1) * f / z * tam * .85), c.scale(k, k), letra(c, txt, 0, 0, t, cor), c.restore()))
def ruido_o(Q, q, P, q0, q1, r0=.25, r1=1.5, cor='#FF5A3A', n=3, passo=9, lado=1, amp=.07):
    """jagged noise waves that run from a world point to one side"""
    if not q0 <= q < q1: return
    al = min(1, (q1 - q) / 5, (q - q0 + 1) / 5)
    for i in range(n):
        u = ((q + i * passo * 3 / n) % (passo * 3)) / (passo * 3.); R_ = r0 + (r1 - r0) * u; L_ = []
        for j in range(15): a = (j / 14 - .5) * 1.5; k = R_ + amp * (-1) ** j; w = np.array(P, float) + [lado * k * math.cos(a), 0, k * math.sin(a)]; p, z, f = proj(q, w); L_.append(tuple(map(float, p)))
        Q.pinta(lambda c, L_=L_: (c.drawPath(pol(L_, False), S(21, '#1A1420')), c.drawPath(pol(L_, False), S(11, cor))), alfa=al * math.sin(math.pi * min(1, u * 1.05)) ** .6)
def brilho_m(Q, q, P, q0, q1, tam=1., cor='#FFFFFF'):
    """glint on metal"""
    if q0 <= q < q1: p, z, f = proj(q, P); u = (q - q0) / (q1 - q0); Q.estrela(float(p[0]), float(p[1]), f / z * tam * math.sin(math.pi * u) ** .6, cor, 1., 20 + 50 * u, 4, .035)
