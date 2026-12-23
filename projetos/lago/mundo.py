# mundo.py : one place per scene
from pecas3d import *
from plano import CLIPES, LAGO, VT
Z0 = LAGO
def margem_alta(giro=30, arv=True, fino=False):
    ceu(giro); t_ = terreno(barranco, n=(330, 330) if fino else (150, 190), foco=(0, 1.8)); t_.visible_shadow = not fino; longe(-12); mata(140, 420, Z0 + 1.5, 5); tufos((-6, 6, -3.4, 1.0), 150, 4); seixos((-5, 5, -4, 1.2), 240)
    if arv: N.arvore((-4.9, 1.4, 0), 1.35, 3); N.arvore((6.6, .6, 0), 1.5, 8)
    JO.frente('verde', [(-2.0, -.5, .45), (2.1, -.3, .5), (1.7, .7, .35)])
def tomba(v, f, q0, q1): [(setattr(v, 'location', f(q)[0]), setattr(v, 'rotation_euler', f(q)[1]), v.keyframe_insert('location', frame=q), v.keyframe_insert('rotation_euler', frame=q)) for q in range(q0 - 2, q1 + 3)]; reta(v)
def na_espiral(v, i, q0, q1, base=748, dz=0., giro=0.):
    def f(q): x, y, r, a = plano.espiral(i, q, base); s = 1 / (1 + (r / 7.5) ** 2.2); inc = math.atan(13 * 2.2 / 7.5 * (r / 7.5) ** 1.2 * s * s); return (x, y, Z0 + plano.funil(r) + dz), (inc * .75, 0, a + math.pi / 2 + giro)
    v.rotation_mode = 'XYZ'; tomba(v, f, q0, q1)
def A():
    margem_alta(); q0, q1 = CLIPES['A']['q']; lago((*VT, Z0), 13., 7.5, 1., .055, q0, q1); s = sonda((0, 0, 0), .95)
    def f(q): a = -1.15 + q * .010; r = 9.6 - q * .034; return (VT[0] + r * math.cos(a), VT[1] + r * math.sin(a), Z0 + plano.funil(r) + 3.2 - q * .035), (.18 + q * .0022, -.42 - q * .0045, .5 + q * .008)
    tomba(s, f, q0, q1)
    for i, k in ((0, 2), (1, 5), (2, 7), (3, 9), (4, 11)): na_espiral(barcaca(i, s=.85), k, q0, q1, -40)
def pier(x, y0, y1, z=.10):
    m = mtex('pier', 'tabuado9', (.8, .8), alt='tabuado9_alt', fb=.6, rug=.85, tinta='#C8A276', cor_mul=1.7); m2 = mtex('pau_l', 'dormente', (1, 1), alt='dormente_alt', rug=.9, tinta='#B8865A', cor_mul=1.2); [caixa('tab', (1.35, .20, .05), (x, y, z), m, (0, 0, rg(int(y * 50)).normal(0, .012)), eixo=0, bis=.008) for y in np.arange(y0, y1, .225)]; [caixa('est', (.12, .12, 1.7), (x + s * .62, y, z - .35), m2, bis=.02) for y in np.arange(y0 + .3, y1, 1.6) for s in (-1, 1)]
def margem_baixa(giro=60, praia=3.2):
    """calm lake at eye level"""
    ceu(giro); f = lambda X, Y: -np.clip((Y - praia - .5 * np.sin(X * .5) - .2 * np.sin(X * 1.7)) * .16, 0, 2.2) + np.clip((np.hypot(X, Y - 60) - 118) / 16, 0, 1) * (Y > 8) * 3.6; terreno(f, foco=(0, 3.)); lago((0, 60, -.12)); longe(); mata(128, 420, .6, 5, c=(0, 60)); tufos((-7, 7, -3.4, 3.0), 190, 4); tufos((-9, 9, 3.0, 4.2), 60, 5, (.35, .8)); seixos((-5, 5, -3.5, 3.4), 260)
    N.arvore((-5.6, 4.6, 0), 1.6, 3); N.arvore((7.4, 3.6, 0), 1.7, 6)
def balanca(v, P, q0, q1): tomba(v, lambda q: ((P[0], P[1], P[2] + .045 * math.sin(q * .11)), (.03 * math.sin(q * .09), .025 * math.sin(q * .13 + 1), P[3])), q0, q1)
def B(c='B'):
    margem_baixa(); q0, q1 = CLIPES[c]['q']; pier(2.1, 2.2, 7.4); placa((-.35, 1.9, 0), 1.75, .92, .10, .82); v = bote(); balanca(v, (.85, 9.0, -.02, .10), q0, q1); JO.lampiao((1.85, 2.6, .13), s=1.1); JO.rolo_corda((2.35, 3.3, .13), .18)
    if c == 'B2': caixa('regua', (.12, .12, 3.2), (-.98, 9.0, .30), mat('regua', '#F4F0E4', rug=.6), bis=.01); [caixa('regv', (.124, .124, .20), (-.98, 9.0, z), mat('regv', '#D8302E', rug=.6), bis=0) for z in np.arange(-.1, 1.9, .40)]
    else: JO.frente('verde', [(-1.7, -.6, .5), (1.9, -1.0, .45)]); [JO.flor((x, y, 0), 1.2, k, i) for i, (x, y, k) in enumerate(((.95, .8, '#F4F0EA'), (1.15, .55, '#FFD23E'), (-1.5, 1.2, '#F4F0EA')))]
def B2(): B('B2')
def C():
    ceu(130, chao='#6E9AB0'); q0, q1 = CLIPES['C']['q']; lago((0, 60, -4.)); longe(-6); mata(110, 420, -3.4, 7, a0=-3., a1=3.2, c=(0, 60)); cz = mtex('chapa', 'pranchas16', (.5, .5), alt='tabuado9_alt', fb=.4, rug=.7, tinta='#B8A690', cor_mul=1.25); am = mat('amar_s', '#F0B42E', rug=.5); vm = mat('verm_s', '#D8402E', rug=.5, esp=.5); br = mat('branco_s', '#F2EEE4', rug=.6); az = mat('azul_s', '#3E76B8', rug=.5); aco = mat('aco_br', '#7A8296', rug=.3, met=.8, esp=.7)
    [caixa('tab', (12, .42, .10), (0, y, -.05), cz, eixo=0, bis=.01) for y in np.arange(-5, 5.2, .43)]; trelica((0, 1.6, 0), 19, 5.7, 1.6, vm, br, 5, .15); [tubo('guarda', [(-6, 5., z), (6, 5., z)], .05, am, 8) for z in (.55, 1.05)]; [tubo('g', [(x, 5., 0), (x, 5., 1.05)], .05, am, 8) for x in np.arange(-6, 6.1, 1.2)]
    torno('mesa', [(.001, .20), (.62, .20), (.70, .12), (.70, 0), (.95, 0), (.95, -.02)], (0, 1.15, 0), vm, n=36); v = vazio('tubo'); cil('tubo', .13, 14, (0, 0, 7), aco, pai=v, n=18); [cil('luva', .175, .34, (0, 0, z), am, pai=v, n=18) for z in (1.75, 5.2)]
    def f(q): t = 1. if q >= 318 else 0; k = .012 if q < 318 else .035; return (k * math.sin(q * 2.3), 1.15 + k * math.cos(q * 1.9), .05 * abs(math.sin(q * 1.1)) * t), (0, 0, q * .28 if q < 318 else 318 * .28 + .06 * math.sin(q * 1.7))
    tomba(v, f, q0, q1); caixa('painel', (1.1, .5, 1.2), (2.35, 2.9, .6), az, bis=.05); [cil('mostr', .13, .05, (2.05 + i * .30, 2.63, .85), br, (math.pi / 2, 0, 0), 20) for i in range(3)]; [cil('barr', .30, .86, (x, y, .43), mat('barr%d' % i, k, rug=.5, met=.2), n=26) for i, (x, y, k) in enumerate(((-2.6, 2.7, '#D8402E'), (-3.2, 2.3, '#3E76B8'), (-2.2, 3.3, '#F0B42E')))]
    N.caixote((-1.75, -1.35, 0), (.62, .46, .40), .2); JO.lampiao((-1.72, -1.36, .40), s=1.1); JO.rolo_corda((1.7, -.7, 0), .24); [cil('cano', .09, 3.2, (3.3 + .19 * (i % 3), 1.2, .10 + .16 * (i // 3)), aco, (math.pi / 2, 0, 0), 14) for i in range(6)]
def broca_D(q): return -8.2 - 5.55 * plano.lisa((q - 356) / 70)
def D(): ceu(20); q0, q1 = CLIPES['D']['q']; malha('fora', [(-300, 41, -.3), (300, 41, -.3), (300, 600, -.3), (-300, 600, -.3)], [(0, 1, 2, 3)], mat('longe_a', '#5E9AB4', rug=.4)); longe(); mata(60, 200, 0, 5, c=(0, 0)); corte(True, broca_D, None, q0, q1)
LARG_F = lambda q: .36 + 1.25 * plano.quica(q - 599, .3, .30, .16) * (q >= 599) + 3.4 * plano.quica(q - 620, .3, .26, .15) * (q >= 620)
def F():
    ceu(20); q0, q1 = CLIPES['F']['q']; P = corte(False, None, None, q0, q1)
    for i, o in enumerate(P): chaves(o, 'scale', [(q, (1 - .55 * plano.lisa((q - 556 - i * 3) / 70),) * 2 + (1.,)) for q in range(q0 - 2, q1 + 3)])
    m = jorro_mat('jorro', .30, q0, q1, (2.2, .35)); v = vazio('jorro', (0, -.16, 0)); n = 220; Z = np.linspace(-2.6, -20.1, n); r = rg(2); e1 = .10 * np.sin(Z * 2.1) + .07 * np.sin(Z * 5.3 + 1); e2 = .10 * np.sin(Z * 1.7 + 2) + .07 * np.sin(Z * 4.7); alarga = 1 + .55 * np.clip((-14 - Z) / 6, 0, 1)
    bd = mat('borda_f', '#2A2233', rug=1., esp=0.)
    for nome, k, y, mt in (('b', 1.0, .05, bd), ('a', .86, 0, m)): V = [(-.5 * k * (1 + a) * g, y, z) for a, g, z in zip(e1, alarga, Z)] + [(.0, y - (.22 if nome == 'a' else 0), z) for z in Z] + [(.5 * k * (1 + b) * g, y, z) for b, g, z in zip(e2, alarga, Z)]; F_ = [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)] + [(n + i, n + i + 1, 2 * n + i + 1, 2 * n + i) for i in range(n - 1)]; malha(nome, V if nome == 'a' else [p for p in V if p[2] > -14.05 or True], np.array(F_), mt, liso=True, pai=v)
    chaves(v, 'scale', [(q, (max(.36, LARG_F(q)), 1, 1)) for q in range(q0 - 2, q1 + 3)]); a = lago((0, 3, -20.), raio=26); chaves(a, 'location', [(q, (0, 6, -20.3 + 3.1 * plano.lisa((q - 560) / 95))) for q in range(q0 - 2, q1 + 3)])
def E():
    mundo('ceu4_noite', amb='#8A86B8', forca=.42, rot=0, chao='#9A8AA0'); sl = sal('sal_h', esc=.8); s2 = sal('sal_h2', ('#B4A8BE', '#D6CEDC', '#F4F0F6'), .6); caixa('piso', (30, 34, 1), (0, 10, -.5), s2, bis=0); caixa('teto', (30, 34, 1), (0, 10, 5.3), sl, bis=0); caixa('fundo', (30, 1, 8), (0, 24, 2.4), sl, bis=0); [caixa('par', (1, 34, 8), (x, 10, 2.4), sl, bis=0) for x in (-9.5, 9.5)]; [caixa('pil', (2.1, 2.1, 5.4), (x, y, 2.4), sl, bis=.16) for x in (-4.6, 4.6) for y in (4.6, 11.5, 18.5)]
    [tubo('trilho', [(x, -4, .05), (x, 23, .05)], .045, mat('trilho', '#6A6470', rug=.4, met=.7), 6) for x in (1.45, 2.25)]; [caixa('dorm', (1.2, .20, .07), (1.85, y, .02), mat('dorm', '#6A4630', rug=.9), bis=.01) for y in np.arange(-3.5, 22, .75)]; v = vagao((1.85, 2.5, .05), 1.05); v.rotation_euler = (0, 0, math.pi / 2)
    for x, y in ((-1.9, 2.4), (2.6, 5.2), (-1.9, 9.), (2.6, 14.)): cil('lamp', .13, .20, (x, y, 3.7), mat('lampm', '#FFE2A0', emi=7.), n=14); tubo('fio', [(x, y, 3.8), (x, y, 4.8)], .015, mat('fio', '#2A2630'), 6); luz((x, y, 3.3), 74, '#FFDDB4', .30)
    luz((-3.2, -4., 3.0), 300, '#FFF2E2', .9); luz((4., -2., 2.4), 110, '#9CB4FF', .8); r = rg(5); pedras('blocos', np.c_[np.r_[r.uniform(-4, -1.7, 34), r.uniform(3.0, 4.4, 20)], r.uniform(.8, 5, 54), np.zeros(54)], r.uniform(.06, .30, 54), 5, 1, pal=['#FFFFFF', '#E6E0EA', '#CFC6D6', '#F6E8D8']); JO.lampiao((-1.35, -.75, 0), s=1.25); N.caixote((-1.75, -.55, 0), (.55, .42, .36), .2); pedras('b2', np.array([[1.35, -.95, 0], [1.62, -.70, 0]]), np.array([.17, .12]), 3, 2, pal=['#FFFFFF', '#E6E0EA'])
def G():
    margem_alta(110); q0, q1 = CLIPES['G']['q']; lago((0, 28, Z0), 5., 5., .9, .05, q0, q1, fundo=lambda q: plano.lisa((q - 645) / 70)); s = sonda((0, 0, 0), .98, 3.)
    def f(q): a, z = plano.sonda_G(q); return (0, 28., Z0 + z + .05 * math.sin(q * .9) * (q > 640)), (.30 * -a * .5, -a, .25)
    tomba(s, f, q0, q1)
def H():
    margem_alta(30, False, True); q0, q1 = CLIPES['H']['q']; lago((*VT, Z0), 13., 7.5, 1., .062, q0, q1); N.arvore((5.2, .4, 0), 1.5, 8); cil('poste', .10, 2.2, (-1.05, .70, .8), mtex('pau_l', 'dormente', (1, 1), alt='dormente_alt', rug=.9, tinta='#B8865A', cor_mul=1.2), n=14)
    for i in range(11): na_espiral(barcaca(i, s=.72), i, q0, q1)
    na_espiral(rebocador(s=.95), 4.5, q0, q1, 775, .1)
    for j, k in enumerate((7.4, 9.7, 12.2)): v = vazio('arv'); r = rg(j); m = VD.mcasca('#C8B49C'); tubo('tr', [(-2.6, 0, .1), (0, .1, .2), (2.2, -.1, .3)], .24, m, 10, v); [tubo('ga', [(1.6, 0, .3), (2.9 + r.random(), y, .6 + r.random())], .09, m, 8, v) for y in (-1., 0, 1.)]; o = pedras('copa_f', np.c_[r.uniform(1.8, 3.8, 26), r.uniform(-1.3, 1.3, 26), r.uniform(.1, 1.2, 26)], r.uniform(.4, .75, 26), j, 2, pal=['#4E7A3E', '#5E8C48', '#74A054'], irr=(.5, .3)); o.parent = v; na_espiral(v, k, q0, q1, 790)
def I():
    ceu(60); q0, q1 = CLIPES['I']['q']
    def f(X, Y):
        lip = 4.0 + .9 * np.sin(X * .35 + 2) * np.clip(np.abs(X) / 5, 0, 1) + .35 * np.sin(X * 1.3) + .010 * X ** 2; z = np.where(Y < lip, -20 * np.clip((lip - Y) / 2.4, 0, 1) ** .8, 0.); v = np.clip((np.abs(X + .5 * np.sin(Y * .08)) - 2.7) / .9, 0, 1); return np.where(Y >= lip - .4, z - 1.7 * (1 - v), z) + (np.abs(X) > 12) * (Y > lip) * .4 * np.sin(X * .2) * np.cos(Y * .11)
    terreno(f, (-200, 200, -70, 420), (190, 230), (0, 4.2)); longe(); mata(75, 260, 0, 5, .5, 2.64, c=(0, 0)); m = jorro_mat('canal', 0, q0, q1, (.8, .8))
    s = No('canal_m'); n1 = s.ru(s.tc.outputs['Object'], (1.6, .28, 1), 5, .6, .4); mp = s.mp; i = mp.inputs['Location']
    for q in (q0 - 2, q1 + 2): i.default_value = (0, .28 * .20 * (q - q0), 0); i.keyframe_insert('default_value', frame=q)
    reta(s.m.node_tree); c = s.mi(s.fx(n1, .36, .62), '#1E769A', '#48B0C8'); c = s.mi(s.fx(n1, .58, .70, 0, .9), c, '#F0FAFA'); s.relevo(n1, .5, .12); mc = s.fim(c, .2, .5, ('#BFDCF0', 90, 700, .7)); ys = np.r_[np.linspace(3.6, 30, 60), np.geomspace(31, 330, 30)]; V = [(sx * 3.4 - .5 * math.sin(y * .08), y, -.55) for y in ys for sx in (-1, 1)]; malha('canal', V, np.array([(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(len(ys) - 1)]), mc, liso=True)
    j = jorro_mat('queda', .34, q0, q1, (1.5, .16)); n = 40; k = 26; T = np.linspace(0, 1, n); U_ = np.linspace(-1, 1, k); V = [(u * (3.0 + .7 * t) + .12 * math.sin(u * 9 + t * 5), 3.75 - 3.4 * t ** .55 - .25 * math.cos(u * 7 + 1) * t ** .3, -.55 - 19 * t ** 1.5) for t in T for u in U_]; I_ = np.arange(n * k).reshape(n, k); malha('queda', V, np.stack([I_[:-1, :-1], I_[:-1, 1:], I_[1:, 1:], I_[1:, :-1]], -1).reshape(-1, 4), j, liso=True); a = lago((0, -30, -18.6), raio=120, forca=0.)
    v = rebocador(s=.80)
    def g(q): y, t = plano.barco_I(q); return (.15 * math.sin(q * .2), y, -1.0 + .08 * math.sin(q * .5) - .0 * t), (.05 * math.sin(q * .37), .06 * math.sin(q * .43) + .22 * plano.lisa((q - 975) / 25), math.pi / 2 + .10 * math.sin(q * .13))
    tomba(v, g, q0, q1); tufos((-9, -3.8, 5.4, 16), 130, 4, (.12, .35)); tufos((3.8, 9, 5.4, 16), 90, 5, (.12, .35)); N.arvore((-8.6, 17, 0), 1.7, 3); N.arvore((8.4, 13, 0), 1.8, 5); N.arvore((10, 24, 0), 2.0, 7); placa((-4.6, 11.5, 0), 1.3, .5, -.5, .7)
def J():
    ceu(95); terreno(lambda X, Y: np.where(Y > 30, .3 * np.sin(X * .1), 0) * 1., foco=(0, 2.)); longe(); mata(48, 200, 0, 5, .35, 2.8, c=(0, 0)); zn = mtex('zinco_j', 'zinco', (.5, .5), alt='verde_ond_alt', fb=.5, rug=.6, esp=.35, tinta='#D6E2F0', cor_mul=1.5); vm = mat('verm_s', '#D8402E', rug=.5, esp=.5); br = mat('branco_s', '#F2EEE4', rug=.6); ct = mat('conc', '#C9C2B8', rug=.9); es = mat('escuro', '#120E18', rug=1., esp=0.)
    [caixa('pared', (2.6, 5., 3.6), (s * 2.75, 8.2, 1.8), zn, bis=.02) for s in (-1, 1)]; caixa('verga', (8.1, 5., 1.0), (0, 8.2, 3.95), zn, eixo=0, bis=.02); caixa('telhado', (8.7, 5.8, .14), (0, 8.2, 4.55), vm, bis=.02); [caixa('batente', (.24, .24, 3.5), (s * 1.42, 5.68, 1.7), ct, bis=.03) for s in (-1, 1)]; caixa('bat2', (3.1, .26, .30), (0, 5.68, 3.42), ct, bis=.03); caixa('vao', (2.9, .2, 3.6), (0, 9.4, 1.7), es, bis=0); trelica((0, 9.6, 4.2), 8.5, 1.8, .7, vm, br, 5, .11); torno('roda_g', [(.95, -.10), (1.18, -.13), (1.10, 0), (1.18, .13), (.95, .10), (.95, -.10)], (0, 9.6, 13.0), mat('amar_s', '#F0B42E', rug=.5), (math.pi / 2, 0, 0), 40)
    pedras('monte_sal', np.c_[rg(1).normal(-6.4, .9, 90), rg(2).normal(7.6, .8, 90), rg(3).uniform(0, 1.3, 90)], rg(4).uniform(.3, .6, 90), 4, 1, pal=['#FFFFFF', '#E6E0EA', '#D8D0DE']); v = vagao((3.4, 3.8, 0), 1.); v.rotation_euler = (0, 0, .4); tufos((-7, 7, -3.4, 2), 120, 5); tufos((-14, -4.4, 2, 9), 80, 6); tufos((4.6, 14, 2, 9), 80, 7); seixos((-4, 4, -4, 6), 700); N.arvore((-7.6, 12, 0), 1.7, 3); N.arvore((8.2, 12, 0), 1.8, 5); JO.frente('verde', [(-1.9, -1.0, .45), (2.0, -1.2, .5)])
def K():
    margem_baixa(30); q0, q1 = CLIPES['K']['q']; v = bote()
    tomba(v, lambda q: (plano.bote_K(q), ((.30 * math.exp(-(q - 1165) * .09) * math.sin((q - 1165) * .5) if q >= 1165 else .03 * math.sin(q * .09)), .025 * math.sin(q * .13 + 1), .10)), q0, q1)
    for i, (x, y, q_, g) in enumerate(plano.BARCAS_K): b = barcaca((i * 2 + 1) % 5 if i else 7, s=.62); tomba(b, lambda q, x=x, y=y, q_=q_, g=g: ((x, y, plano.sobe_K(q, q_) - (0 if q >= q_ else 2)), (.22 * math.exp(-max(q - q_, 0) * .09) * math.sin((q - q_) * .5), .18 * math.exp(-max(q - q_, 0) * .08) * math.cos((q - q_) * .42), g)), q0, q1)
    pier(-3.4, 2.4, 6.4)
def _cena_L():
    margem_baixa(60); q0, q1 = CLIPES['L']['q']; placa((1.17, 1.95, 0), 1.45, .82, -.14, .92); v = bote(); balanca(v, (-1.7, 6.6, -.02, .4), q0, q1); pier(-3.2, 2.2, 7.4); [balanca(barcaca(i, s=.6), (x, y, .1, g), q0, q1) for i, x, y, g in ((0, -7, 26, .3), (1, 6, 33, -.3))]; JO.frente('verde', [(-1.8, -.9, .45), (2.0, -.6, .5)]); [JO.flor((x, y, 0), 1.2, k, i) for i, (x, y, k) in enumerate(((.7, .9, '#F4F0EA'), (.95, .7, '#FFD23E'), (-1.3, 1.0, '#E8524A')))]
L = _cena_L   # scene L (helpers live in lago3d, which keeps its own `L`)
