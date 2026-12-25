# escada3d.py : shopping mall with an escalator (moving grooved steps, brushes on the skirt, glass sides, handrail, comb plates, red stop buttons), shops, skylight, shoe shine stand, inside of the machine
from hotel3d import *
from escada_medidas import *
from aviao3d import _liso
ALU = lambda: mat('es_alu', '#B9C2CE', rug=.36, met=.35, esp=.7); ALU2 = lambda: mat('es_alu2', '#8792A2', rug=.42, met=.35, esp=.6); SULCO = lambda: mat('es_sulco', '#3C4150', rug=.7); AMA_ = lambda: mat('es_ama', '#F6C32C', rug=.5, esp=.5)
BORR = lambda: mat('es_borr', '#22212B', rug=.45, esp=.5); CORAL = lambda: _liso('es_coral', '#EE6A5C', '#F47E6E', .45); TEAL = lambda: _liso('es_teal', '#1FA39A', '#2CB5AA', .45); CREM = lambda: _liso('es_creme', '#F3E6D2', '#FBF1E2', .7)
SAIA_M = lambda: _limpo('es_saia', '#DDE5EC', '#F0F4F7', .35, .0)
ACO_E = lambda: _limpo('es_aco', '#B4C0CE', '#CDD7E1', .30)
def _limpo(nome, a, b, rug=.3, met=.25):
    """clean brushed steel: no rust, soft cloudy shine"""
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); v = s.tc.outputs['Object']; n = s.ru(v, 2.2, 3, .5); f = s.ru(v, (90., 3., 90.), 3, .6); c = s.mi(s.fx(n, .3, .7), a, b); c = s.mi(s.fx(f, .45, .75, 0, .22), c, '#EEF3F7'); s.b.inputs['Metallic'].default_value = met; return s.fim(c, rug, .6)
def vidro_m(nome='es_vidro', cor='#BFEDE4', a=.16):
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    m = bpy.data.materials.new(nome); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = cor4(cor); b.inputs['Alpha'].default_value = a; b.inputs['Roughness'].default_value = .06; b.inputs['Specular IOR Level'].default_value = .8; m['ref'] = 1; return m
def vidro(V, F_, pai=None, nome='es_vidro', **k): o = malha('vidro', V, F_, vidro_m(nome, **k), pai=pai); o['semz'] = 1; o.visible_shadow = False; return o
def texto3(txt, p, h, cor='#FFF6E0', rot=0., emi=1.2, esp=.03, pai=None, larg=None, borda=None):
    """solid letters that face -y (rot turns them round z), h = height of the capitals"""
    f = bpy.data.fonts.load(__import__('fontes').letreiro(), check_existing=True); c = bpy.data.curves.new('tx', 'FONT'); c.body = txt; c.font = f; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = esp / 2; c.size = h / .72; o = bpy.data.objects.new('tx', c); liga(o, pai); bpy.context.view_layer.update(); k = min(1., larg / max(o.dimensions.x, 1e-3)) if larg else 1.; me = bpy.data.meshes.new_from_object(o); bpy.data.objects.remove(o); o = bpy.data.objects.new('tx', me); liga(o, pai); me.materials.clear(); me.materials.append(mat('tx' + cor + str(emi), cor, rug=.5, emi=emi)); o.location = p; o.rotation_euler = (PI / 2, 0, rot); o.scale = (k, k, 1); return o
G_ = [0.]                         # extra gap between steps and wall (close-ups)
def _faixa(nome, ys, f, m, pai=None, liso=False):
    """strip along the escalator: f(y) -> list of (x, z) ; one quad between neighbours"""
    P = [f(y) for y in ys]; k = len(P[0]); V = [(x, y, z) for y, p in zip(ys, P) for x, z in p]; return malha(nome, V, np.array([(j * k + i, j * k + i + 1, (j + 1) * k + i + 1, (j + 1) * k + i) for j in range(len(ys) - 1) for i in range(k - 1)]), m, liso=liso, pai=pai)
def _malha_degrau(n=20):
    """one step: grooved tread with yellow borders, ribbed curved riser, dark body"""
    ps = 2 * LM / n; xs = sorted([-LM + i * ps for i in range(n)] + [-LM + i * ps + ps * .66 for i in range(n)]) + [LM]; V, F_, mi = [], [], []; g = .014
    def quad(a, b, c, d, m): k = len(V); V.extend([a, b, c, d]); F_.append((k, k + 1, k + 2, k + 3)); mi.append(m)
    y0, y1 = -PAS / 2, PAS / 2
    for i in range(n * 2):
        a, b = xs[i], xs[i + 1]; alto = i % 2 == 0; z = 0. if alto else -g; am = abs((a + b) / 2) > LM - .055; m = 2 if am and alto else 0 if alto else 1
        for ya, yb, mm in ((y0, y1 - .045, m), (y1 - .045, y1, 2 if alto else 1)): quad((a, ya, z), (b, ya, z), (b, yb, z), (a, yb, z), mm)
        if alto: quad((b, y0, 0), (b, y0, -g), (b, y1, -g), (b, y1, 0), 1); quad((a, y0, -g), (a, y0, 0), (a, y1, 0), (a, y1, -g), 1)
        R = [(y0 - (0 if alto else -.012) - .010 * math.sin(math.pi * t), -.30 * t) for t in np.linspace(0, 1, 5)]
        if alto: [quad((x_, y0 + .012, -.30), (x_, y0 + .012, 0), (x_, y0 - .008, 0), (x_, y0 - .008, -.30), 1) for x_ in (a, b)]
        for (ya, za), (yb, zb) in zip(R, R[1:]): quad((a, yb, zb), (b, yb, zb), (b, ya, za), (a, ya, za), 3 if alto else 1)
    for s in (-1, 1): quad((s * LM, y0, 0), (s * LM, y1, 0), (s * LM, y1, -.30), (s * LM, y0, -.30), 1)
    quad((-LM, y1, -.30), (LM, y1, -.30), (LM, y0, -.30), (-LM, y0, -.30), 1)
    me = malha('degrau', V, np.array(F_), None, mi=mi, mats=[ALU(), SULCO(), AMA_(), ALU2()]); return me
def degraus(q0, q1, anda, i0=-2, i1=None, pula=()):
    """all steps, each one rides from comb to comb (no jumps). anda(q) = metres moved"""
    s0, s1 = anda(q0 - 2), anda(q1 + 2); a = int(math.floor((YB - .5 - s1) / PAS)); b = int(math.ceil((YT + .5 - s0) / PAS)); base = _malha_degrau(); base.location = (0, 0, -90); O = {}
    for i in range(a, b + 1):
        if i in pula: continue
        o = base.copy(); liga(o); O[i] = o
        for q in range(q0 - 2, q1 + 3):
            y, z = degrau(i, anda(q)); d = -.006 - max(0, YB - y) * .6 - max(0, y - YT) * .6; o.location = (0, y, z + d); o.keyframe_insert('location', frame=q)
        reta(o)
    return O
def escovas(s=1, y0=-.10, y1=None, passo=.007, comp=.075, h=.100, pai=None):
    """two rows of black bristles in a steel rail on the skirt (s = side)"""
    y1 = YT + .1 if y1 is None else y1; ys = np.arange(y0, y1, .05); X = s * (SAIA + G_[0])
    for dz in (0., .034): _faixa('trilho_e', ys, lambda y: [(X, zl(y) + h + dz + .013), (X - s * .020, zl(y) + h + dz + .010), (X - s * .022, zl(y) + h + dz - .008), (X, zl(y) + h + dz - .013)], ALU2(), pai)
    r = rg(5 + int(s)); V, F_, mi = [], [], []
    for dz in (0., .034):
        for y in np.arange(y0, y1, passo):
            y += r.uniform(-.002, .002); L_ = comp * r.uniform(.86, 1.08); a = r.uniform(-.004, .004); w = .0036; z = zl(y) + h + dz; ang = r.normal(.50, .07); T_ = np.linspace(0, 1, 4); k = len(V)
            for t in T_: x = X - s * (.018 + L_ * t * math.cos(ang * .6)); zz = z - L_ * math.sin(ang) * t ** 1.5; e = w * (1 - .45 * t); V += [(x, y - e + a * t, zz), (x, y + a * t, zz + e), (x, y + e + a * t, zz)]
            for j in range(3): b = k + j * 3; F_ += [(b, b + 1, b + 4, b + 3), (b + 1, b + 2, b + 5, b + 4)]; mi += [int(j == 2)] * 2
    return malha('cerdas', V, np.array(F_), None, mi=mi, mats=[mat('es_cerda', '#1E1D28', rug=.6, esp=.4), mat('es_cerda2', '#4A4A5E', rug=.6, esp=.4)], pai=pai)
def _corrimao(s):
    """black moving handrail with the round ends"""
    X = s * .655; ys = np.arange(YB - .55, YT + .56, .08); P = [(X, y, zl(y) + CORR) for y in ys]; R_ = .30
    a = [(X, YB - .55 - R_ * math.sin(t), zl(-1) + CORR - R_ + R_ * math.cos(t)) for t in np.linspace(math.pi, 0, 12)][:-1]; b = [(X, YT + .55 + R_ * math.sin(t), AH + CORR - R_ + R_ * math.cos(t)) for t in np.linspace(0, math.pi, 12)][1:]; P = a + P + b; tubo('corr', P, .038, BORR(), 14); o = tubo('corr2', [(x, y, z) for x, y, z in P], .024, ACO_E(), 8); o.location = (0, 0, -.026)
def lados(cor=None, so=(-1, 1), por_fora=True, vid=True, escova_=.007, h=.100, comp=.075):
    """skirt, deck, glass, handrail and coloured outside of both sides"""
    ys = np.r_[YB - .85, np.arange(YB - .6, YT + .65, .10), YT + .85]
    for s in so:
        _faixa('saia', ys, lambda y: [(s * (SAIA + G_[0]), zl(y) - .34), (s * (SAIA + G_[0]), zl(y) + .165)], SAIA_M()); _faixa('borda', ys, lambda y: [(s * (SAIA + G_[0]), zl(y) + .165), (s * (SAIA + .016), zl(y) + .205), (s * .64, zl(y) + .235), (s * .67, zl(y) + .235)], ACO_E()); _faixa('fundo_e', ys, lambda y: [(s * (SAIA + .004), zl(y) - .36), (s * .70, zl(y) - .36)], SULCO())
        _faixa('fenda', [y for y in ys if YB <= y <= YT], lambda y: [(s * .4965, max(zl(y) - .05, .004)), (s * (SAIA + G_[0] + .002), max(zl(y) - .05, .004))], mat('es_fenda', '#0E0C14', rug=1., esp=0.))
        if vid: V = [p for y in ys for p in ((s * .655, y, zl(y) + .235), (s * .655, y, zl(y) + CORR - .04))]; vidro(V, np.array([(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(ys) - 1)])); [caixa('junta', (.022, .012, .72), (s * .655, y, zl(y) + .60), ALU2(), bis=0) for y in np.arange(.2, YT, 1.18)]
        _corrimao(s); escovas(s, passo=escova_, h=h, comp=comp)
        if por_fora: _faixa('fora1', ys, lambda y: [(s * .70, zl(y) + .235), (s * .775, zl(y) + .21), (s * .775, zl(y) + .02)], ALU2()); _faixa('fora2', ys, lambda y: [(s * .775, zl(y) + .02), (s * .775, zl(y) - .10)], mat('es_neon', '#FFE27A', emi=1.3)); _faixa('fora3', ys, lambda y: [(s * .775, zl(y) - .10), (s * .775, max(zl(y) - .88, -.02 if y < Y0 + 1.2 else -9))], cor or TEAL())
        for y, z in ((YB - .85, 0.), (YT + .85, AH)): caixa('topo_n', (.12, .30, .24), (s * .715, y + (.14 if y < 0 else -.14), z + .11), ALU2(), bis=.05)
    _faixa('escuro_e', ys, lambda y: [(-SAIA, zl(y) - .33), (SAIA, zl(y) - .33)], SULCO())
    if por_fora: ys2 = np.arange(Y0 + 1.2, YT + .7, .2); _faixa('barriga', ys2, lambda y: [(-.775, max(zl(y) - .88, 0)), (.775, max(zl(y) - .88, 0))], cor or TEAL())
def pentes():
    """comb plates with yellow teeth, ribbed steel landing plates"""
    for y, z, s in ((YB, 0., -1), (YT, AH, 1)):
        caixa('chapa', (1.32, 1.35, .024), (0, y + s * .76, z + .002), ACO_E(), bis=0); [caixa('ran', (1.2, .012, .004), (0, y + s * (.18 + i * .065), z + .016), ALU2(), bis=0) for i in range(18)]; caixa('pente', (.985, .10, .020), (0, y + s * .06, z + .010), AMA_(), bis=.004); [caixa('dente', (.016, .07, .012), (x, y - s * .018, z + .006), AMA_(), bis=0) for x in np.linspace(-LM + .02, LM - .02, 26)]
def botao_s(p, tras=False, aperta=None, q0=0, q1=1, s=1.):
    """red stop button in a yellow box; faces -y (tras = faces +y)"""
    v = vazio('bot', p); v.rotation_euler = (0, 0, PI if tras else 0); v.scale = (s,) * 3; caixa('cx', (.24, .10, .26), (0, .05, 0), AMA_(), pai=v, bis=.025); torno('aro', [(.095, 0), (.112, 0), (.112, .03), (.095, .03), (.095, 0)], (0, 0, .01), PRE(), (PI / 2, 0, 0), 36, pai=v); w = vazio('cog', (0, 0, .01), v); torno('cg', [(.001, .085), (.05, .082), (.078, .066), (.082, .045), (.060, .035), (.035, .03), (.035, 0)], (0, 0, 0), mat('es_verm', '#E8262A', rug=.28, esp=.7, emi=.25), (PI / 2, 0, 0), 36, pai=w)
    if aperta: chaves(w, 'location', [(q, (0, .035 * aperta(q), .01)) for q in range(q0 - 2, q1 + 3)])
    return v
def escada(q0, q1, anda, cor=None, botoes=True, aperta=None, escova_=.007, folga=0., **k): G_[0] = folga; O = degraus(q0, q1, anda, pula=k.pop('pula', ())); lados(cor, escova_=escova_, **k); pentes(); (botao_s(BOT), botao_s(BOT2, True, aperta, q0, q1)) if botoes else None; return O
# ---------------------------------------------------------------- the mall
CORES_L = (('#EE6A5C', '#FFE7C2', '#7A2A3A'), ('#1FA39A', '#FFF2D0', '#0E4A52'), ('#F2B42A', '#FFF6E0', '#8A4A12'), ('#8A62C8', '#F8E4FF', '#3A2466'), ('#3E8AE0', '#E8F6FF', '#1A3A78'), ('#F07AA8', '#FFF0F4', '#7A2450'))
def _mercadoria(tipo, v, w, seed):
    """what stands in the window: hats, donuts, balls, boxes, lamps, socks"""
    r = rg(seed); C = ('#EE6A5C', '#1FA39A', '#F2B42A', '#8A62C8', '#3E8AE0', '#F07AA8', '#6CC86A'); m = lambda i: mat('merc%d' % (i % 7), C[i % 7], rug=.45, esp=.5, emi=.12)
    for j, z in enumerate((.62, 1.22, 1.82)):
        caixa('prat', (w - .5, .34, .05), (0, .62, z), BRA(), pai=v, bis=.01); n = int((w - .7) / .42)
        for i in range(n):
            x = -(n - 1) * .21 + i * .42; k = int(r.integers(0, 7)); p = (x, .60, z + .025)
            if tipo == 'chapeu': torno('hc', [(.17, 0), (.175, .012), (.10, .02), (.095, .11), (.06, .135), (.001, .14)], p, m(k), n=22, pai=v)
            elif tipo == 'donut': o = torno('dn', [(.04 + .055 * (1 + math.cos(t)), .055 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 12)], (x, .52, z + .17), m(k), (PI / 2 - .2, 0, 0), 22, pai=v)
            elif tipo == 'bola': esfera('bl', .12, (x, .60, z + .145), m(k), v, 16)
            elif tipo == 'lamp': cil('lb', .04, .16, (x, .6, z + .10), BRA(), pai=v, n=12); cil('lc', .13, .15, (x, .6, z + .24), mat('merc_l%d' % (k % 3), ('#FFD98A', '#FFB4A0', '#BFF0E0')[k % 3], emi=1.1), n=20, r2=.07, pai=v)
            elif tipo == 'sapato': caixa('sc', (.30, .22, .14), (x, .62, z + .095), m(k), pai=v, bis=.01); almof('sp', (.26, .10, .09), (x, .55, z + .21), m(k + 3), .035, pai=v)
            else: h = r.uniform(.14, .34); caixa('cx', (.26, .22, h), (x, .60, z + .025 + h / 2), m(k), pai=v, bis=.012)
def loja_m(p, w=3.6, h=3.5, rot=0., cor=0, nome='HATS', tipo='chapeu', seed=0):
    """shop front that faces -y: coloured frame, lit window with goods, big letters, striped awning"""
    v = vazio('loja', p); v.rotation_euler = (0, 0, rot); a, b, c = CORES_L[cor % 6]; ma = _liso('lj_a%d' % (cor % 6), a, a, .5); mb = mat('lj_b%d' % (cor % 6), b, rug=.8, emi=.22); mc = mat('lj_c%d' % (cor % 6), c, rug=.5, esp=.4)
    caixa('fd', (w, .08, h - .7), (0, 1.0, (h - .7) / 2), mb, pai=v, bis=0); caixa('ch', (w, 1.0, .06), (0, .5, .03), mc, pai=v, bis=0); [caixa('pil', (.24, .34, h), (s * (w / 2 - .12), .02, h / 2), ma, pai=v, bis=.02) for s in (-1, 1)]; caixa('testa', (w, .40, .86), (0, .0, h - .43), ma, pai=v, bis=.02); [caixa('fr', (w + .06, .46, .07), (0, 0, z), BRA(), pai=v, bis=.015) for z in (h - .86, h - .02)]; caixa('rod', (w - .4, .16, .34), (0, .0, .17), mc, pai=v, bis=.01); caixa('luz', (w - .5, .3, .04), (0, .45, h - .92), mat('lj_luz', '#FFF3D8', emi=2.4), pai=v, bis=0)
    texto3(nome, (0, -.22, h - .44), .40, '#FFF8E6', 0., .55, .05, v, w - .55); _mercadoria(tipo, v, w - .3, seed); n = 9; V = []; F_ = []; mi = []
    for i in range(n): x0, x1 = -w / 2 + .1 + (w - .2) * i / n, -w / 2 + .1 + (w - .2) * (i + 1) / n; k = len(V); V += [(x0, -.20, h - .90), (x1, -.20, h - .90), (x1, -.80, h - 1.22), (x0, -.80, h - 1.22), (x1, -.80, h - 1.36), (x0, -.80, h - 1.36)]; F_ += [(k, k + 1, k + 2, k + 3), (k + 3, k + 2, k + 4, k + 5)]; mi += [i % 2] * 2
    malha('tol', V, np.array(F_), None, mi=mi, mats=[mat('tol_b', '#FFF8EE', rug=.85), mat('tol' + a, a, rug=.85)], pai=v); g = vidro([(-w / 2 + .24, -.05, .34), (w / 2 - .24, -.05, .34), (w / 2 - .24, -.05, h - .9), (-w / 2 + .24, -.05, h - .9)], [(0, 1, 2, 3)], v, 'lj_vid', cor='#DFF4FF', a=.10); return v
def banco_m(p, rot=0.): v = vazio('bm', p); v.rotation_euler = (0, 0, rot); [caixa('rip', (1.5, .08, .04), (0, -.18 + i * .12, .44), NOG(), pai=v, bis=.01) for i in range(4)]; [caixa('pe', (.06, .42, .42), (s * .6, 0, .21), PRE(), pai=v, bis=.02) for s in (-1, 1)]
PISO_C = ('#FBF0E2', '#F2BFA6')            # cream and peach tiles
def piso_x(nome, x0, x1, y0, y1, t, a, b, z=0., furo=None):
    """two-colour marble tiles; furo = (x0, x1, y0, y1) left open for the escalator"""
    V, F_, mi = [], [], []
    for i, x in enumerate(np.arange(x0, x1 - .01, t)):
        for j, y in enumerate(np.arange(y0, y1 - .01, t)):
            if furo and furo[0] - .01 < x and x + t < furo[1] + .01 and furo[2] - .01 < y and y + t < furo[3] + .01: continue
            k = len(V); V += [(x, y, z), (x + t, y, z), (x + t, y + t, z), (x, y + t, z)]; F_.append((k, k + 1, k + 2, k + 3)); mi.append((i + j) % 2)
    malha(nome, V, np.array(F_), None, [(q[0], q[1]) for q in V], mi=mi, mats=[mtex_('pxa', 'marmore', (.7, .7), rug=.28, esp=.5, tinta=a, cor_mul=1.12), mtex_('pxb', 'marmore', (.7, .7), rug=.28, esp=.5, tinta=b, cor_mul=1.12)])
LX_ = 5.4                         # shop fronts at x = -LX_ .. LX_
def predio_m(tras=True, plantas=True, forca=.95, luzes=1.):
    """two-storey mall hall under a glass roof"""
    mundo('ceu4_dia', amb='#C2DCFF', forca=forca, rot=40, chao='#E8C8B4'); sol(plano.SOL, 2.6, '#FFEBCB'); b = BRA(); cr = CREM()
    piso_x('es_p1', -8, 8, -17, 20.5, .5, *PISO_C, 0., (-.5, .5, 0., 9.5)); d = .42
    for s in (-1, 1): caixa('laje', (4.6, 40, d), (s * (3.35 + 2.3), 4, AH - d / 2), cr, bis=.01); piso_x('es_p2%d' % (s > 0), -8 if s < 0 else 3.35, -3.35 if s < 0 else 8, -16, 20.5, .5, *PISO_C, AH + .004); caixa('neon', (.03, 40, .06), (s * 3.33, 4, AH - .30), mat('es_neon2', '#7AF0E0', emi=1.6), bis=0); caixa('neon', (.03, 40, .10), (s * 3.335, 4, AH - .12), CORAL(), bis=0)
    caixa('laje_f', (6.7, 14, d), (0, YT + .72 + 7., AH - d / 2), cr, bis=.01); piso_x('es_p3', -3.35, 3.35, YT + .72, YT + 7.6, .5, *PISO_C, AH + .005); caixa('neon', (6.7, .03, .06), (0, YT + .70, AH - .30), mat('es_neon2', '#7AF0E0', emi=1.6), bis=0)
    for s in (-1, 1):   # railings of the gallery
        ys = np.arange(-15.5, YT + .8, 1.4); [caixa('mont', (.05, .05, 1.0), (s * 3.42, y, AH + .5), LATE(), bis=.01) for y in ys]; tubo('gc', [(s * 3.42, -15.5, AH + 1.02), (s * 3.42, YT + .75, AH + 1.02)], .035, LATE(), 12); vidro([(s * 3.42, -15.5, AH + .1), (s * 3.42, YT + .7, AH + .1), (s * 3.42, YT + .7, AH + .94), (s * 3.42, -15.5, AH + .94)], [(0, 1, 2, 3)]); xs = (s * .98, s * 3.42); tubo('gc', [(xs[0], YT + .78, AH + 1.02), (xs[1], YT + .78, AH + 1.02)], .035, LATE(), 12); [caixa('mont', (.05, .05, 1.0), (x, YT + .78, AH + .5), LATE(), bis=.01) for x in (s * .98, s * 1.8, s * 2.6)]; vidro([(xs[0], YT + .78, AH + .1), (xs[1], YT + .78, AH + .1), (xs[1], YT + .78, AH + .94), (xs[0], YT + .78, AH + .94)], [(0, 1, 2, 3)])
        [coluna_h((s * 3.75, y, 0), AH - d, .19) for y in (-6.5, -1.6, 3.3, 8.2, 13.)]
    N_ = (('HATS', 'chapeu'), ('DONUTS', 'donut'), ('TOYS', 'bola'), ('LAMPS', 'lamp'), ('GIFTS', 'caixa'), ('SOCKS', 'caixa'))
    for i in range(5):
        y = -8. + i * 4.6
        for s in (-1, 1):
            j = i * 2 + (s > 0); n, t = N_[(j * 5 + 1) % 6]; loja_m((s * LX_, y, 0), 4.2, AH - d - .05, -s * PI / 2, j, n, t, j); n, t = N_[(j * 7 + 2) % 6]; loja_m((s * 6.4, y, AH), 4.2, 3.6, -s * PI / 2, j + 3, n, t, j + 20)
    for x, z, k, (n, t) in ((-2.35, 0, 1, N_[1]), (2.35, 0, 3, N_[2]), (-4.7, AH, 4, N_[4]), (0., AH, 2, N_[1]), (4.7, AH, 5, N_[0])): loja_m((x, 19. if z else 15.5, z), 4.5, 3.6, 0., k, n, t, k + 40)
    caixa('fim', (26, .3, 12), (0, 20.4, 6), cr, bis=0); [caixa('lat', (.3, 40, 12), (s * 7.7, 4, 6), cr, bis=0) for s in (-1, 1)]; caixa('fim1', (16, .3, AH), (0, 16.9, AH / 2), cr, bis=0)
    for y in np.arange(-15, 20.5, 2.9):   # glass roof on white arches
        A = [(7.6 * math.cos(t), y, 8.3 + 2.6 * math.sin(t)) for t in np.linspace(0, PI, 26)]; tubo('arco', A, .10, b, 10)
    for t in np.linspace(.0, PI, 9): tubo('long', [(7.6 * math.cos(t), -16, 8.3 + 2.6 * math.sin(t)), (7.6 * math.cos(t), 20.4, 8.3 + 2.6 * math.sin(t))], .045, b, 8)
    if tras: caixa('fim2', (26, .3, 12), (0, -17., 6), cr, bis=0); [loja_m((x, -15.6, z), 4.5, 3.6, PI, k, *N_[k % 6], k + 60) for x, z, k in ((-4.9, 0, 3), (4.9, 0, 4), (-4.9, AH, 1), (4.9, AH, 0))]; caixa('porta', (4.4, .1, 3.3), (0, -15.95, 1.65), mat('es_pvid', '#D8F0FF', emi=1.6), bis=0); [caixa('ptm', (.12, .16, 3.4), (x, -15.88, 1.7), LATE(), bis=.01) for x in (-2.2, -1.1, 0, 1.1, 2.2)]; caixa('laje_t', (6.7, 6., d), (0, -13.2, AH - d / 2), cr, bis=.01)
    if plantas: [planta(p, s, k) for p, s, k in (((-2.35, -.6, 0), 1.0, 1), ((2.5, 1.8, 0), 1.05, 2), ((-2.4, 4.4, 0), 1.0, 3), ((2.65, YT + 1.5, AH), .9, 4), ((2.5, -5.4, 0), 1.0, 5))]; banco_m((-2.6, 1.6, 0), PI / 2); banco_m((2.6, -1.6, 0), PI / 2)
    if luzes: luz((-2.2, -4.5, 3.4), 170 * luzes, '#FFF0DC', .9); luz((2.4, 5.5, 3.3), 150 * luzes, '#FFE4CC', .9); luz((-1.8, YT + 3.2, AH + 3.4), 260 * luzes, '#FFF0DC', .9)
def balao_a(p, cor, q0, q1, seed=0): return bexiga(p, cor, None, 1.2, q0, q1, seed)
# ---------------------------------------------------------------- shoe shine stand
def estande(p=None, rot=0., preco=True):
    """old shoe shine stand: wooden steps, red leather throne, brass foot rests, drawer with tins, sign. Faces -y"""
    p = p or (*ESTANDE, AH); v = vazio('est', p); v.rotation_euler = (0, 0, rot); n, n2 = mat('es_mog', '#A8582E', rug=.45, esp=.5), mat('es_mog2', '#7A3A20', rug=.45, esp=.5); r = mat('es_couro', '#B8262E', rug=.38, esp=.6)
    caixa('b1', (1.5, 1.35, .24), (0, 0, .12), n2, pai=v, bis=.02, eixo=0); caixa('b2', (1.4, .95, .24), (0, .18, .36), n, pai=v, bis=.02, eixo=0); [caixa('fio', (1.52, .03, .03), (0, y, z), LATE(), pai=v, bis=.006) for y, z in ((-.68, .235), (-.30, .475))]
    almof('ass', (.72, .62, .20), (0, .32, .96), r, .07, pai=v); almof('enc', (.76, .18, .95), (0, .66, 1.42), r, .08, (-.10, 0, 0), v); [esfera('bt', .022, (x, .565 - .02 * j, 1.28 + j * .2), LATE(), v, 8) for x in (-.22, 0, .22) for j in range(3)]; caixa('cxa', (.70, .56, .40), (0, .34, .68), n2, pai=v, bis=.02)
    for s in (-1, 1): almof('brc', (.12, .60, .10), (s * .42, .30, 1.20), r, .04, pai=v); caixa('brp', (.08, .08, .34), (s * .42, .05, 1.0), n, pai=v, bis=.01); cil('pp', .035, .42, (s * .17, -.42, .45), LATE(), pai=v, n=16); almof('pe_r', (.13, .30, .05), (s * .17, -.44, .68), LATE(), .02, (.25, 0, 0), v)
    caixa('gav', (.44, .30, .34), (.98, -.12, .17), n, pai=v, bis=.02); [torno('lt', [(.001, 0), (.06, 0), (.06, .035), (.055, .045), (.001, .045)], (.88 + .15 * i, -.12 + .05 * (i % 2), .34), mat('lat%d' % i, c, rug=.35, esp=.6), n=22, pai=v) for i, c in enumerate(('#2A2430', '#8A4A22', '#D8322E'))]
    if preco: [caixa('pst', (.06, .06, 2.05), (x, .74, 1.4), n2, pai=v, bis=.01) for x in (-.70, .70)]; caixa('plc', (1.56, .07, .56), (0, .72, 2.40), n, pai=v, bis=.02, eixo=0); caixa('plm', (1.44, .02, .44), (0, .678, 2.40), CREM(), pai=v, bis=0); texto3('SHOE SHINE  $5', (0, .662, 2.40), .155, '#8A2A24', 0., 0., .012, v, 1.32)
    return v
def cartaz_p(p, w, h, rot=0., titulo_='WARNING', q=None, pai=None):
    """yellow safety poster on a wall, the picture itself is glued on in 2D. p = centre of the picture, faces -y"""
    v = vazio('ctz', p, pai); pai is None and [caixa('ctp', (.06, .05, p[2] + h / 2 + .4), (x, .08, -p[2] / 2 + (h / 2 + .4) / 2), PRE(), pai=v, bis=.01) for x in (-w * .36, w * .36)]; v.rotation_euler = (0, 0, rot); caixa('mol', (w + .16, .05, h + .62), (0, .032, .14), PRE(), pai=v, bis=.01); caixa('am', (w + .09, .03, h + .55), (0, .018, .14), AMA_(), pai=v, bis=0); texto3(titulo_, (0, -.002, h / 2 + .20), .155, '#241F2A', 0., 0., .008, v, w * .92); caixa('br', (w, .01, h), (0, .0, 0), mat('es_papel', '#F4F0E6', rug=.9), pai=v, bis=0); return v
# ---------------------------------------------------------------- inside the machine
def barriga(q0, q1, vel=VEL):
    """under the steps: dark steel, the undersides of the steps ride by, a bright gap between them and the wall (x = .50, z = 0), gears and chain"""
    mundo('ceu4_noite', amb='#6A5EA8', forca=.40, rot=0, chao='#3A2A40'); r = rg(3); a = aco_v('bg_aco', '#4A4664', '#625E80'); b = aco_v('bg_aco2', '#38344E', '#4C4866'); lt = mat('bg_lat', '#E8A83A', rug=.35, met=.5, esp=.7)
    base = vazio('deg', (0, 0, -90)); caixa('pl', (1.95, .385, .05), (-.49, 0, .045), a, pai=base, bis=.01); [caixa('n', (1.9, .03, .10), (-.49, y, .0), b, pai=base, bis=.006) for y in (-.13, .13)]; [caixa('n2', (.04, .36, .13), (x, 0, -.01), b, pai=base, bis=.006) for x in (.44, -.05, -.55, -1.05)]; cil('rod', .07, .05, (.40, -.12, -.09), PRE(), (0, PI / 2, 0), 24, pai=base)
    for i in range(-4, 24): v = clona(base, (0, 0, 0)); chaves(v, 'location', [(q, (0, -1.6 + i * PAS + vel * (q - q0), 0)) for q in (q0 - 2, q1 + 2)])
    caixa('luz_f', (.05, 12, .02), (.512, 4, -.005), mat('bg_luz', '#FFF1C8', emi=3.), bis=0); caixa('par', (.06, 14, 3.4), (.565, 4, -1.55), a, bis=0); caixa('viga', (.14, 14, .22), (.50, 4, -.95), b, bis=.02); [cil('paraf', .035, .04, (.525, y, z), lt, (0, PI / 2, 0), 6) for y in np.arange(-1., 7, .45) for z in (-.30, -.70)]; [caixa('mont', (.10, .12, 3.2), (.51, y, -1.5), b, bis=.02) for y in (1.3, 3.1, 5.)]
    caixa('fundo', (6, .2, 5), (-1.5, 6.2, -1.5), b, bis=0); caixa('chao', (6, 14, .1), (-1.5, 3, -2.25), b, bis=0); caixa('esq', (.1, 14, 5), (-2.6, 4, -1.), a, bis=0)
    for p, R, n, s, k in (((-1.15, 2.4, -.95), .62, 22, 1, 0.), ((-1.15, 1.52, -1.42), .36, 13, -1.70, .1), ((-.35, 4.2, -1.0), .7, 24, .8, 0)): g = JO.engrenagem((0, 0, 0), R, n, .12, (0, 0, 0), lt if n != 13 else mat('bg_co', '#D8603A', rug=.4, met=.4, esp=.7)); w = vazio('gx', p); g.parent = w; w.rotation_euler = (PI / 2 - .0, 0, 0); chaves(w, 'rotation_euler', [(q, (PI / 2, s * .05 * (q - q0) + k, 0)) for q in (q0 - 2, q1 + 2)])
    for y in np.arange(-.6, 5.5, .5): luz((.40, y, -.30), 7, '#FFE2A0', .06)
    luz((-.9, -1.2, -.7), 60, '#FFC890', .6); luz((-1.6, 3.4, -.5), 60, '#8A9CFF', .6); luz((.1, .2, -1.7), 26, '#FF9A6A', .5)
def cavalete(p=(-1.28, -1.50, 0), rot=.10, cai=None, q0=0, q1=1):
    """cardboard sign on a wooden easel: SHOE SHINE $1. cai(q) = (height, turn) while it is being hung"""
    v = vazio('cav', p); v.rotation_euler = (0, 0, rot); m = NOG(); [caixa('pe', (.06, .05, 1.75), (s * .30, .08, .86), m, (0, s * .10, 0), .008, v) for s in (-1, 1)]; caixa('pt', (.05, .05, 1.7), (0, .30, .82), m, (.28, 0, 0), .008, v); caixa('trv', (.74, .05, .06), (0, .06, .74), m, pai=v, bis=.008); w = vazio('pl', (0, 0, 1.22), v); caixa('pap', (1.02, .03, .86), (0, .0, 0), mat('es_papelao', '#D9A86A', rug=.95), pai=w, bis=.004); caixa('pap2', (.94, .012, .78), (0, -.018, 0), mat('es_papel2', '#FFF3DA', rug=.95), pai=w, bis=0)
    texto3('SHOE', (0, -.028, .27), .15, '#2E2A3A', 0., 0., .006, w, .82); texto3('SHINE', (0, -.028, .09), .15, '#2E2A3A', 0., 0., .006, w, .82); texto3('$1', (0, -.028, -.19), .27, '#D8262A', 0., 0., .006, w, .82)
    if cai: [(setattr(w, 'location', (0, 0, 1.22 + cai(q)[0])), setattr(w, 'rotation_euler', (0, cai(q)[1], 0)), w.keyframe_insert('location', frame=q), w.keyframe_insert('rotation_euler', frame=q)) for q in range(q0 - 2, q1 + 3)]; reta(w)
    return v
