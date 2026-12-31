# mundo.py : one place per scene
from trem3d import *
import plano
from trem_medidas import *
from plano import SOLX, SOLB
def mostra(o, f):
    """object is only there while f(q) is true"""
    for k in (o if isinstance(o, (list, tuple)) else [o]): PC3.EXTRA.append(lambda q, k=k: setattr(k, 'hide_render', not f(q)))
def pico(c=(170., 18.), H=78., R=105., seed=3, giro=0.):
    """big mountain with snow and the line on its flank. Its face with the line looks to -x (giro turns it round z)"""
    v = vazio('pico', (c[0], c[1], 0)); v.rotation_euler = (0, 0, giro); a = np.linspace(0, 2 * PI, 150, endpoint=False); t = np.linspace(0, 1, 70); A, T = np.meshgrid(a, t); P0 = np.stack([np.cos(A) * T * 3, np.sin(A) * T * 3, T * 0], -1); n1, n2, n3 = ru3(P0 * R / 3, .035, 1), ru3(P0 * R / 3, .11, 2), ru3(P0 * R / 3, .34, 4); h = lambda T, n1, n2, n3: H * (1 - T) ** 1.12 * (1 + .16 * n1 * T * 2) + (n2 * 3.4 + n3 * 1.1) * np.clip(T * 4, .15, 1); Z = h(T, n1, n2, n3) - 6 * T; V = np.stack([np.cos(A) * T * R, np.sin(A) * T * R, Z], -1).reshape(-1, 3); I = np.arange(A.size).reshape(A.shape); J = np.roll(I, -1, 1); F = np.stack([I[:-1], I[1:], J[1:], J[:-1]], -1).reshape(-1, 4); zc = V[F][:, :, 2].mean(1); r = rg(seed); lim = H * .62 + n2[:-1].ravel() * 7
    mi = np.where(zc > lim, 2, np.where(zc < H * .26 + n1[:-1].ravel() * 6, 0, 1)); malha('pico', V, F, None, liso=True, mats=[capim_m('tr_pasto2', '#5E9A56', '#86B866', '#B8C870', ('#CFE0F2', 60, 900, .60)), granito('tr_roc2', ('#A08E94', '#C8B4AE', '#E6D8CE'), .10, '#726680', neb=('#CFE0F2', 60, 900, .55), mancha='#B8907E', forca=.8, racha=.1), mat('tr_neve', '#F6FAFF', rug=.8, emi=.18)], mi=mi, pai=v)
    ys = np.linspace(-62, 52, 60); L_ = [plano.linha_p(y, H, R) for y in ys]
    f = lambda y: tuple(np.array([np.interp(y, ys, [p[k] for p in L_]) for k in range(3)])); mm = mat('tr_faixa', '#D8C8BC', rug=.9); malha('faixa', [(p[0] + d, p[1], p[2] + dz) for p in L_ for d, dz in ((-3.2, 0), (5., 0), (-3.2, -4.))], np.array([q_ for i in range(len(L_) - 1) for q_ in ((3 * i, 3 * i + 1, 3 * i + 4, 3 * i + 3), (3 * i, 3 * i + 3, 3 * i + 5, 3 * i + 2))]), mm, pai=v); [tubo('tl', [(p[0] + d, p[1], p[2] + .5) for p in L_], .30, mat('tr_trl2', '#5E5A70', rug=.5), 6, v) for d in (-1.4, 1.4)]; [caixa('arc', (2.6, 1.6, 9.), (p[0] - .5, p[1], p[2] - 5), mm, pai=v, bis=0) for p in L_[::3]]; return v, f
def A1():
    q0, q1 = Q_('A1'); parquinho(q0, q1, furo=.7); loco('velha', q0, q1, pos=plano.pos_A, farol=3.); balde3((-1.05, 1.75, .16), None, 1., True, (0, 0, .4), '#3E8AE0'); P = plano.pt_A((-2.3, 1.6, 2.7)); luz(tuple(P), 60, '#FFC67E', .3)
def B1():
    q0, q1 = Q_('B1'); estacao(40); loco('velha', q0, q1, pos=plano.parado(2.05)); monte_a((-.32, -2.25, .92), 1.42, lambda q: .12 + .88 * lisa((q - plano.AVAL) / 15.), seed=2); jato_a((-.35, -1.05, 2.34), (-.34, -1.95, 1.60), q0, q1, 128, 184, .50, .36, nome='jatoB', vel=.30); caixa('cheia', (1.3, 1.9, .62), (-.3, 0, 1.92), areia_m('tr_areia4', emi=.02, cores=('#D9AC62', '#EBC683', '#B98842')), bis=.1)
def C1():
    q0, q1 = Q_('C1'); estacao(150, plat=False, predio=False, festa=False); loco('velha', q0, q1, pos=plano.parado(0.), farol=1.2); loco('nova', q0, q1, pos=plano.parado(0., 4.2), farol=2.6); pico((-150., 2.1), 86., 100., giro=PI)[0].location.__setitem__(2, -16.); PR_bandeiras((-1.2, -2.6, 5.3), (-1.2, 6.9, 5.3), 17); [cil('mst', .07, 6., (-1.2, y, 2.5), mat('tr_fv', '#2E8C7A', rug=.5, esp=.5), n=14) for y in (-2.7, 7.)]
    r = rg(2); [N.arvore((-22 - 9 * i, y, -.5), 2.0, i) for i, y in enumerate((-9, 14, -15, 19))]
def D1(): q0, q1 = Q_('D1'); estacao(40, plat=False, predio=False); loco('nova', q0, q1, pos=plano.parado(0.)); vagao_l(pos=plano.parado(0.), q0=q0, q1=q1); fachada_t((-2., 13., 0))
def E1():
    q0, q1 = Q_('E1'); estacao(40); b = plano.BUM
    P_ = None
    def h(q): t = min(1., max(0., (b - q) / 26.)); k = max(0, q - b); return (.95 * t ** 1.6 + .10 * abs(math.sin(k * .55)) * math.exp(-k * .22), .5 * t)
    loco('velha', q0, q1, pos=plano.parado(0.), hump=h, cano=False)
def F1():
    q0, q1 = Q_('F1'); estacao(40, fundo_via=False); d = lambda q: (.0016 * max(0, q - 672) ** 2); vagao_l(pos=lambda q: ((plano.XF + d(q), 0, 0), (0, 0, 0)), gira=d, q0=q0, q1=q1)
def G1():
    q0, q1 = Q_('G1'); montanha(-4., 20, larg=(-120, 130), arv=.8, dirs=None); v, _ = loco('velha', q0, q1, pos=plano.pos_G, gira=plano.xG, hump=True); w, f = pico(plano.PICO[:2], *plano.PICO[3:]); w.location[2] = plano.PICO[2]
    s = plano.S_P; m, _ = loco('nova', q0, q1, farol=0.1, dentro=0); c = vagao_l(m); m.scale = (s,) * 3; m.parent = w; g = plano.g_P; PC3.EXTRA.append(lambda q: (setattr(m, 'location', f(g(q))), setattr(m, 'rotation_euler', (0, -.19, PI / 2))))
def _enxame(x0, x1, q0, q1, a, b, n=900, larg=1.7, seed=1, lotes=9, z=None):
    """grasshoppers rain down between frames a and b and stay"""
    r = rg(seed)
    for i in range(lotes):
        k = n // lotes; x = r.uniform(x0, x1, k); tr = r.random(k) < .45; y = np.where(tr, r.choice((-1, 1), k) * BIT + r.normal(0, .03, k), r.uniform(-larg, larg, k)); h = np.where(tr, 0., -.20); o = gafanhotos3(np.c_[x, y, np.asarray(subida(x)) + h], r.uniform(0, 6.28, k), r.uniform(.10, .17, k), seed + i); t0 = a + (b - a) * i / lotes; f = lambda q, t0=t0, i=i: (max(0., 1 - (q - t0) / 13.), 0)[0]; tomba(o, lambda q, f=f, i=i: ((-2.6 * f(q), .8 * math.sin(i) * f(q), 5.5 * f(q) ** 1.3), (0, 0, 0)), q0, q1); mostra(o, lambda q, t0=t0: q >= t0 - .5)
def H1():
    q0, q1 = Q_('H1'); montanha(plano.XH - 6., 110, larg=(-150, 120)); pos = lambda q: pose_t(plano.xH(q)); loco('nova', q0, q1, pos=pos, gira=plano.xH, farol=4.); vagao_l(pos=pos, gira=plano.xH, q0=q0, q1=q1); _enxame(plano.XH - 13, plano.XH + .55, q0, q1, 764, 806, 2600, 1.8, 3, 13)
def _trilho_I(q0, q1, xf, x0, x1, passo=.5):
    """grasshoppers in front of the wheels, slime behind them"""
    for i, x in enumerate(np.arange(x0, x1, passo)):
        for s in (-1, 1):
            r = rg(int(i * 2 + s + 900)); k = 13 if s < 0 else 5; X = r.uniform(x, x + passo, k); o = gafanhotos3(np.c_[X, s * BIT + r.normal(0, .025, k), np.asarray(subida(X))], np.where(r.random(k) < .5, 0, PI) + r.normal(0, .5, k), r.uniform(.17, .27, k), i); g = gosma(x - .02, x + passo + .02, s * BIT, subida, .115, i, 7); mostra(o, lambda q, x=x: xf(q) + BOG[1] < x + passo * .4); mostra(list(g), lambda q, x=x: xf(q) + BOG[1] >= x + passo * .4)
    r = rg(4); n = 520; X = r.uniform(x0, x1 + 4, n); Y = r.uniform(-2.2, 2., n); gafanhotos3(np.c_[X, Y, np.asarray(subida(X)) - .20], r.uniform(0, 6.28, n), r.uniform(.13, .22, n), 8)
def I1(): q0, q1 = Q_('I1'); montanha(27., 20); loco('nova', q0, q1, pos=plano.pos_I, gira=plano.gI); _trilho_I(q0, q1, plano.xI, 19., 40.)
def I2(): q0, q1 = Q_('I2'); montanha(33., 20, seed=2); loco('nova', q0, q1, pos=plano.pos_I, gira=plano.gI, farol=3.); vagao_l(pos=plano.pos_I, q0=q0, q1=q1); _trilho_I(q0, q1, plano.xI, 29., 41.)
def J1():
    q0, q1 = Q_('J1'); montanha(16., 200); pos = lambda q: pose_t(plano.xJ(q), dz=.008 * math.sin(q * 1.7)); loco('nova', q0, q1, pos=pos, gira=plano.xJ); vagao_l(pos=pos, gira=plano.xJ, q0=q0, q1=q1); gosma(0., 26., -BIT, subida, .11, 3, 150); gosma(0., 26., BIT, subida, .11, 4, 150)
def K1():
    q0, q1 = Q_('K1'); montanha(-6., 110, larg=(-160, 110), seed=3); pos = lambda q: pose_t(plano.xK(q), dz=.010 * math.sin(q * 1.9)); vagao_l(pos=pos, gira=plano.xK, q0=q0, q1=q1, poltrona=False, so_deck=True); po = lambda q: pose_t(plano.xOK(q)); loco('velha', q0, q1, pos=po, gira=plano.xOK, hump=True, farol=5.)
def L1(): q0, q1 = Q_('L1'); montanha(-2., 200, seed=4); pos = lambda q: pose_t(plano.xK(q), dz=.014 * math.sin(q * 1.9)); vagao_l(pos=pos, gira=plano.xK, q0=q0, q1=q1)
def M1():
    q0, q1 = Q_('M1'); montanha(4., 20, seed=5); pos = lambda q: pose_t(plano.xM(q), dz=.012 * math.sin(q * 1.6)); loco('velha', q0, q1, pos=pos, gira=plano.xM, hump=True, lever=lambda q: lisa((q - plano.ALAVQ) / 14.), dentro=26.); pn = lambda q: pose_t(plano.xMn(q)); vagao_l(pos=pn, gira=plano.xMn, q0=q0, q1=q1)
def N1():
    q0, q1 = Q_('N1'); montanha(12., 20, seed=6); pos = lambda q: pose_t(plano.xN(q), dz=.010 * math.sin(q * 1.6)); v, d = loco('velha', q0, q1, pos=pos, gira=plano.xN, hump=True, cortada=True); h = d['corcova']; lz = luz((1.3, -2.3, 3.2), 34, '#FFE8C0', .4); lz.parent = v; am = areia_m('tr_areia5'); a = np.linspace(-.04 * PI, 1.04 * PI, 30); n = len(a); R = HR * .93; lev = lambda q: .60 - .40 * lisa((q - plano.SOLTA_A) / 80.)
    fv = lambda z, k: [(0, .02, z - .10 * k)] + [(R * .5 * math.cos(t), R * .5 * math.sin(t) + .02, z - .03 * k) for t in a] + [(R * math.cos(t), R * math.sin(t) + .02, z) for t in a] + [(R, .02 + R * math.sin(a[0]), .02), (-R, .02 + R * math.sin(a[-1]), .02)]
    F = [(0, 1 + i, 2 + i) for i in range(n - 1)] + [(1 + i, 1 + n + i, 2 + n + i, 2 + i) for i in range(n - 1)] + [(0, 1, 1 + n, 1 + 2 * n, 2 + 2 * n, 2 * n, n)]; o = malha('dentro', fv(.6, 0), F, am, pai=h); PC3.EXTRA.append(lambda q: (o.data.vertices.foreach_set('co', np.array(fv(lev(q), lisa((q - plano.SOLTA_A) / 20.)), np.float32).ravel()), o.data.update()))
    r = rg(5); [jato_a((BICO[0] - .02, s * BIT, .35), (BICO[0] - .12, s * BIT, .0), q0, q1, plano.CAI_A - 6, 9999, .055, .12, v, 'jt%d' % s) for s in (-1, 1)]; X = r.uniform(0., 30., 520); gafanhotos3(np.c_[X, r.uniform(-2.2, 2, 520), np.asarray(subida(X)) - .20], r.uniform(0, 6.28, 520), r.uniform(.13, .20, 520), 8); k = 200; X = np.sort(r.uniform(4., 30., k)); L_ = [gafanhotos3(np.c_[x, np.full(len(x), -BIT) + r.normal(0, .02, len(x)), np.asarray(subida(x))], r.uniform(0, 6.28, len(x)), r.uniform(.16, .24, len(x)), i) for i, x in enumerate(np.split(X, 40))]
    for g, x in zip(L_, np.split(X, 40)): mostra(g, lambda q, m=float(x.mean()): plano.xN(q) + 2.75 < m)
    for i, x in enumerate(np.arange(8., 26., .3)): g = gosma(x - .02, x + .32, -BIT, subida, .10, i, 4); s_ = tubo('trilha', [(x + d, -BIT, float(subida(x + d)) + .012) for d in (0, .15, .30)], .045, am, 8); mostra(list(g), lambda q, x=x: plano.xN(q) + 2.6 >= x); mostra(s_, lambda q, x=x: q > plano.CAI_A and plano.xN(q) + BICO[0] - .1 >= x and x > plano.xN(plano.CAI_A) + BICO[0] - .2)
def O1():
    q0, q1 = Q_('O1'); montanha(12., 20, seed=7); loco('velha', q0, q1, pos=plano.pos_O, gira=plano.gO, hump=True, farol=3.); pn = lambda q: pose_t(plano.xOn(q), dz=.5 * abs(plano.tranco(q))); vagao_l(pos=pn, gira=plano.xOn, q0=q0, q1=q1); v = [o for o in bpy.data.objects if o.name.startswith('loco')][0]; [jato_a((BICO[0] - .02, s * BIT, .35), (BICO[0] - .14, s * BIT, .0), q0, q1, q0 - 20, 9999, .055, .15, v, 'jt%d' % s) for s in (-1, 1)]
    r = rg(6); x = np.linspace(0., 11.6, 60); am = areia_m('tr_areia5'); [tubo('trilha', [(a, s * BIT, float(subida(a)) + .010) for a in x], .042, am, 8) for s in (-1, 1)]; n = 500; X = r.uniform(0, 26, n); gafanhotos3(np.c_[X, r.uniform(-2.3, 2, n), np.asarray(subida(X)) - .20], r.uniform(0, 6.28, n), r.uniform(.12, .20, n), 8); [gosma(11.6, 40, s * BIT, subida, .11, 5 + s, 120) for s in (-1, 1)]
def P1():
    q0, q1 = Q_('P1'); montanha(XT, 60, 'tarde', larg=(-130, 130), dirs=(-.55, .55, -.45), seed=8, arv=.7); f = lambda q: pose_v(plano.xP(q)); loco('velha', q0, q1, pos=f, gira=plano.xP, hump=True, farol=2.); g = lambda q: plano.xP(q) + plano.LIGA; loco('nova', q0, q1, pos=lambda q: pose_v(g(q)), gira=g); vagao_l(pos=lambda q: plano.pose_vag(g(q)), gira=g, q0=q0, q1=q1)
def Q1():
    q0, q1 = Q_('Q1'); montanha(0., 60, 'tarde', larg=(-130, 130), dirs=plano.SOL, seed=9); bpy.context.view_layer.update()
    w = vazio('roda_q'); roda_t((0, 0, 0), w, RM, -1, VMR(), ACOV(), 12); tomba(w, lambda q: ((plano.xQ(q), -BIT, float(subida(plano.xQ(q))) + RM + plano.HQ), (0, plano.aQ(q), 0)), q0, q1); ex = caixa('eixo', (.13, 1.5, .13), (0, 0, 0), PTO(), bis=.02); tomba(ex, lambda q: ((plano.xQ(q), .1, float(subida(plano.xQ(q))) + RM + plano.HQ), (0, plano.aQ(q), 0)), q0, q1)
    s = No('tr_gelo'); n = s.ru(s.tc.outputs['Object'], (3., 9., 9.), 4, .6, .5); gl_ = s.fim(s.mi(s.fx(n, .35, .66), '#9AD8F4', '#F2FCFF'), .04, .9); s.b.inputs['Emission Color'].default_value = cor4('#BFE8FF'); s.b.inputs['Emission Strength'].default_value = .16; r = rg(3); X = np.linspace(-6, 6, 90); [varre('gelo', [(-.13, -.10), (-.10, .012), (-.05, .035), (.05, .035), (.10, .012), (.13, -.10)], [((x, y, float(subida(x))), (0, 1, 0)) for x in X], gl_, liso=True) for y in (-BIT, BIT)]; [cil('ping', .001, .10 + .16 * r.random(), (x, -BIT - .125, float(subida(x)) - .14), gl_, n=8, r2=.030) for x in np.arange(-4, 4, .13)]
    am = areia_m('tr_areia5'); g = plano.GRAO; tb = tubo('cano', [(1.05, -BIT, 2.6), (.95, -BIT, 1.55), (.78, -BIT, 1.02), (.76, -BIT, .92)], .075, COB(), 16); torno('boc', [(.075, -.05), (.105, -.05), (.105, .05), (.075, .05)], (.76, -BIT, .95), LAT(), n=22); jato_a((.76, -BIT, .95), (.74, -BIT, float(subida(.7)) + .04), q0, q1, g - 5, 9999, .055, .11, vel=.16); GR_ = (r.normal(0, .20, (12, 260)) + np.arange(-3, 9)[:, None] * .22 + .95, r.normal(-BIT, .055, (12, 260))); R_ = [pedras("gr", np.c_[GR_[0][i + 3], GR_[1][i + 3], np.full(260, float(subida(.9)) + .035)], r.uniform(.010, .026, 260), i + 5, 1, pal=['#F2CE86', '#FFE4A6', '#D8A85E'], ach=(.8, 1.)) for i in range(-3, 9)]; [mostra(o, lambda q, i=i: q >= g + 1 + abs(i) * 1.6) for i, o in enumerate(R_, -3)]
def R1():
    q0, q1 = Q_('R1'); estacao(60, 'tarde'); loco('velha', q0, q1, pos=plano.parado(0.), hump=True, abre=lambda q: 1.9 * quica(q - plano.ABRE_R, .25, .35, .16) if q >= plano.ABRE_R else 0., farol=1.2); am = areia_m('tr_areia6'); torno('topo', [(HR * .92, HUMP[2] + .50), (HR * .5, HUMP[2] + .58), (.001, HUMP[2] + .60)], (HUMP[0], 0, 0), am, n=30); luz((1.2, -3.2, 4.2), 60, '#FFE0B0', .6)
def S1(): q0, q1 = Q_('S1'); parquinho(q0, q1, furo=1.4); loco('velha', q0, q1, pos=plano.pos_A, hump=True, farol=3.); balde3((-1.45, .50, .12), None, 1., True, (0, 0, .4), '#3E8AE0'); luz((0, -1.9, 2.3), 55, '#FFD8A8', .8)
