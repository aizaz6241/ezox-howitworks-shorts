# livro3d.py : airplane cabin at night with light that can go out row by row, lamps, book pages, exit sign, dimmer panel, night garden with a bright door, plane over a city at night
from aviao3d import *
import aviao3d as _AV, pecas3 as PC3
from livro_medidas import *
from rua3d import relva, janela_c, _taboa, arbusto, esfera
Q_ = lambda c: plano.CLIPES[c]['q']
def noite_j():
    """night outside the windows: deep blue with a pale edge"""
    s = No('noite_j'); X = s.sep(s.tc.outputs['Object']); n = s.ru(s.tc.outputs['Object'], (1., 3., 9.), 4, .6); d = s.ma('ADD', X[2], s.ma('MULTIPLY', s.ma('SUBTRACT', n, .5), .10)); c = s.mi(s.fx(d, -.17, .15), '#4A6AC8', '#1C2460'); s.l.new(c, s.b.inputs['Emission Color']); s.b.inputs['Emission Strength'].default_value = .75; return s.fim(c, .5, .1)
def emis(nome, cor, f, base=None):
    """glowing material whose strength follows f(q)"""
    m = bpy.data.materials.new(nome); m.use_nodes = True; m['ref'] = 1; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = cor4(base or cor); b.inputs['Emission Color'].default_value = cor4(cor); b.inputs['Roughness'].default_value = .5; PC3.EXTRA.append(lambda q: setattr(b.inputs['Emission Strength'], 'default_value', float(f(q)))); return m
def luz_v(p, e, cor='#FFF0DA', raio=.3):
    """lamp whose power (and place) follow functions of the frame"""
    o = luz(p(0) if callable(p) else p, 1., cor, raio); PC3.EXTRA.append(lambda q: (setattr(o.data, 'energy', float(max(e(q), 0.))), callable(p) and setattr(o, 'location', p(q)))); return o
def ambiente(f, dia=('#E8DCF4', '#D8B4A0', .62), noite=('#7C8CF0', '#444C98', .50), ceu='ceu4_noite', rot=0):
    """soft light from everywhere: f(q) = 0 night .. 1 lights on"""
    w = mundo(ceu, amb=dia[0], forca=dia[2], rot=rot, chao=dia[1]); n = w.node_tree.nodes; b = [x for x in n if x.type == 'BACKGROUND'][0]; m = [x for x in n if x.type == 'MIX'][0]; A, C, a1, c1 = [np.array(cor4(x)) for x in (dia[0], dia[1], noite[0], noite[1])]
    def g(q): u = float(np.clip(f(q), 0, 1)); m.inputs[7].default_value = tuple(a1 + (A - a1) * u); m.inputs[6].default_value = tuple(c1 + (C - c1) * u); b.inputs[1].default_value = noite[2] + (dia[2] - noite[2]) * u
    PC3.EXTRA.append(g); return w
def _apaga_m(prefixo, f, k0):
    """an old glowing material follows the cabin light"""
    for m in bpy.data.materials:
        if m.name.startswith(prefixo): b = m.node_tree.nodes['Principled BSDF']; PC3.EXTRA.append(lambda q, b=b: setattr(b.inputs['Emission Strength'], 'default_value', float(k0 * f(q))))
def cabine_n(c, nivel, filas=range(0, 6), y0=-3.6, guia=lambda q: .5, fundo=True, frente=(), fill=(.7, -1.0, 1.7), fe=9., sem_meio=(3, 4, 5), sem_esq=(3, 4, 5), lampadas=lambda k, q: 0., **k):
    """night cabin. nivel(k, q) = how bright row k is (0 dark .. 1 on); guia(q) = lights in the floor; lampadas(k, q) = reading lamps of row k"""
    q0, q1 = Q_(c); _AV.ceu_jan = noite_j; med = lambda q: sum(nivel(i, q) for i in range(0, 4)) / 4.; ambiente(med); cabine(filas=filas, y0=y0, q0=q0, q1=q1, luzes=0, sem_meio=sem_meio, sem_esq=sem_esq, sem_alca=(), **k)
    [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith('lt')]; _apaga_m('pl_gui', guia, 1.); _apaga_m('pl_lamp', med, .9)
    for r in range(-1, 8):
        y = FILA(r) - .1
        if y < y0 - .5: continue
        a, b = max(y - .5, y0), min(y + .5, YP); f = lambda q, r=r: nivel(max(r, 0), q); m1 = emis('fx_n%d' % r, '#FFE7B0', lambda q, f=f: 1.0 * f(q) + .02, '#8A86B8'); m2 = emis('fr_n%d' % r, '#A88AFF', lambda q, f=f: 1.2 * f(q) + .10, '#6A66A8')
        for xa in (0., 2 * MEIO): [caixa('lx', (.05, b - a - .006, .03), (xa + s * .74, (a + b) / 2, 2.415), m1 if s < 0 else m2, bis=0) for s in (-1, 1)]
        luz_v((0, y, 1.85), lambda q, f=f: 8 * f(q) + .6, '#FFF0DA', .45); luz_v((MEIO, y, 1.62), lambda q, f=f: 7 * f(q) + .4, '#FFE2C0', .3)
    for o in bpy.data.objects:
        if o.name.startswith('janela') and not o.hide_render: o.location.x += .045 * (1 if o.location.x < 0 else -1)
    if fundo: parede_fundo(None, q0, q1); saida_p((0, YP - .06, 2.21))
    fe and luz_v(fill, lambda q: fe * nivel(KH, q) + 1.6, '#FFF0DC', .5); luz((-.2, .2, 2.1), 4.6, '#7A96FF', .6)
def feixe_l(P, f, cor='#FFF2CC', ang=.75, e=16.):
    """reading lamp that is on: glowing disc and a cone of light down; f(q) = power"""
    esfera('lpv', (.036, .036, .012), P, emis('lpv', cor, lambda q: 7. * f(q) + .02, '#8A8494'), None, 16); L = bpy.data.lights.new('sp', 'SPOT'); L.color = lin(cor); L.spot_size = ang; L.spot_blend = .5; L.shadow_soft_size = .04; o = bpy.data.objects.new('sp', L); o.location = P; liga(o); PC3.EXTRA.append(lambda q: setattr(L, 'energy', float(e * max(f(q), 0)))); return o
def saida_p(p, s=1., rot=0.):
    """green lit EXIT sign"""
    v = vazio('saida', p); v.scale = (s,) * 3; v.rotation_euler = (0, 0, rot); almof('sd', (.46, .05, .20), (0, 0, 0), mat('sd_cx', '#F2F4F0', rug=.5), .02, pai=v); caixa('sd2', (.41, .012, .155), (0, -.026, 0), mat('sd_vd', '#1FB860', emi=1.5), pai=v, bis=0); return v
def livro_g(q0=0, q1=1):
    """big open book, seen by its reader (points: livro_medidas.pag)"""
    n = 24; U = np.linspace(-1, 1, n * 2 + 1); V = [pag(u, v) for v in (0, 1) for u in U]; k = len(U); m = mtex('pagina', 'livro_pag', (1, 1), rug=.9, esp=.1); m['ref'] = 1; malha('pag', V, [(i, i + 1, k + i + 1, k + i) for i in range(k - 1)], m, [((U[a] + 1) / 2, v) for i in range(k - 1) for a, v in ((i, 0), (i + 1, 0), (i + 1, 1), (i, 1))], liso=True)
    pp = mat('miolo', '#E8D9BC', rug=.9); r = rg(2)
    for j in range(1, 9): d = -.0042 * j; e = r.uniform(-.004, .004); VV = [pag(u * (1 + .004 * j + e), v, d) for v in (-.006, 1.006) for u in U]; malha('fol', VV, [(i, i + 1, k + i + 1, k + i) for i in range(k - 1)], pp, liso=True)
    cp = mat('capa_l', '#B8283A', rug=.6, esp=.4); VV = [pag(u * 1.09, v, -.046) for v in (-.035, 1.035) for u in U]; o = malha('capa', VV, [(i, i + 1, k + i + 1, k + i) for i in range(k - 1)], cp, liso=True); o.modifiers.new('e', 'SOLIDIFY').thickness = .008
def painel_l(p, f, q0, q1):
    """wall panel with a big light dimmer: f(q) = angle of the knob"""
    v = vazio('painel', p); almof('pn', (.52, .05, .64), (0, 0, 0), BR_(), .03, pai=v); almof('pn2', (.42, .02, .50), (0, -.028, .02), mat('pn_esc', '#3A3E5A', rug=.5), .02, pai=v); k = vazio('bot', (0, -.05, 0), v); cil('bt', .125, .07, (0, 0, 0), mat('pn_bt', '#F0803A', rug=.4, esp=.5), (PI / 2, 0, 0), 36, pai=k); caixa('bt2', (.03, .02, .10), (0, -.042, .062), BR_(), pai=k, bis=.005); tomba(k, lambda q: ((0, -.05, 0), (0, f(q), 0)), q0, q1); [esfera('pt', .011, (.18 * math.sin(a), -.042, .18 * math.cos(a)), mat('pn_pt', '#FFD86A', emi=2.), v, 10) for a in np.linspace(-2.2, 2.2, 9)]; return v
# ---------------------------------------------------------------- the garden at night
def jardim_n(q0, q1, porta, olhos):
    """house front with a bright doorway (at x = 0, y = 0), dark garden towards the lens. porta(q) = 1 open .. 0 shut; olhos(q) = how much the eyes see of the night"""
    ambiente(olhos, ('#8AA2F4', '#5A6AB8', .95), ('#4A58C0', '#1C2050', .10), rot=200); g = relva('ln_relva', '#3E6A4A', '#6A9A5A'); malha('gr', [(-60, -60, 0), (60, -60, 0), (60, 60, 0), (-60, 60, 0)], [(0, 1, 2, 3)], g); par = _taboa('ln', '#E8C89A', .5, 2.2); br = mat('ln_br', '#FBF4E8', rug=.6); tj = mtex('ln_tj', 'tijolo', (.8, .8), alt='tijolo', fb=.4, rug=.9, tinta='#D08A72', cor_mul=1.2)
    [caixa('pa', (5., .2, 3.4), (s * 3.05, .1, 2.0), par, bis=0, eixo=0) for s in (-1, 1)]; caixa('pa2', (1.2, .2, .95), (0, .1, 3.22), par, bis=0, eixo=0); caixa('base', (11, .3, .34), (0, .05, .17), tj, bis=.01, eixo=0); [caixa('bt', (.13, .28, 2.45), (s * .60, .06, 1.55), br, bis=.015) for s in (-1, 1)]; caixa('bt2', (1.33, .28, .14), (0, .06, 2.80), br, bis=.015)
    te = mtex('ln_tel', 'tabuado9', (.9, .9), alt='tabuado9_alt', fb=.8, rug=.9, tinta='#7A4A6A', cor_mul=2.2); caixa('tl', (11.6, 2.2, .12), (0, .2, 4.05), te, (.55, 0, 0), eixo=0, bis=.02); caixa('cal', (11.6, .14, .18), (0, -.80, 3.46), br, bis=.02)
    # the bright room behind the door
    s_ = mat('ln_sala', '#FFD890', rug=.8, emi=1.1); caixa('fd', (3.4, .1, 3.2), (0, 3.2, 1.9), s_, bis=0); [caixa('fl', (.1, 3., 3.2), (x, 1.7, 1.9), mat('ln_sala2', '#F2B870', rug=.8, emi=.8), bis=0) for x in (-1.6, 1.6)]; caixa('fc', (3.4, 3., .1), (0, 1.7, .33), mat('ln_chao', '#B8784A', rug=.6, emi=.35), bis=0); caixa('ft', (3.4, 3., .1), (0, 1.7, 3.4), s_, bis=0); caixa('qd', (.8, .04, .6), (.05, 3.13, 2.05), mat('ln_qd', '#4AA8B8', rug=.5, emi=.5), bis=.01); torno('abaj', [(.24, 0), (.13, .28)], (-.95, 2.6, 1.9), mat('ln_ab', '#FF8A5A', emi=1.6), n=26); cil('ab2', .03, .9, (-.95, 2.6, 1.45), br, n=10)
    d = vazio('porta_n', (-.54, -.02, .34)); almof('pt', (1.06, .07, 2.34), (.53, 0, 1.17), mat('ln_pt', '#C8403A', rug=.45, esp=.5), .02, pai=d); [almof('pt2', (.36, .03, h), (.53 + a, -.04, z), mat('ln_pt3', '#A8302E', rug=.45, esp=.5), .02, pai=d) for a in (-.23, .23) for z, h in ((.58, .8), (1.62, .95))]; esfera('mc', .045, (.96, -.08, 1.08), MET(), d, 14); tomba(d, lambda q: ((-.54, -.02, .34), (0, 0, -1.9 * porta(q))), q0, q1)
    [caixa('dg', (1.9 - .1 * i, .36, .17), (0, -.30 - .34 * i, .255 - .17 * i), tj, bis=.012, eixo=0) for i in range(2)]; luz_v((0, -.35, 1.9), lambda q: 70 * porta(q), '#FFD28A', .4); luz_v((0, -1.6, 2.2), lambda q: 34 * porta(q), '#FFD28A', .6); luz_v((1.6, -5., 4.), lambda q: 260 * olhos(q) + 6, '#8AA8FF', 1.2)
    [arbusto((x, y, 0), s, i) for i, (x, y, s) in enumerate(((-1.75, -.55, .52), (-2.75, -.45, .62), (1.75, -.55, .50), (2.8, -.5, .62), (-3.9, -1.2, .7), (3.9, -1.3, .7)))]; [N.arvore((x, y, 0), s, i) for i, (x, y, s) in enumerate(((-4.6, 1.0, 1.4), (5.0, .8, 1.5)))]; tufos((-3.2, 3.2, -6., -.9), 220, 4, (.06, .16)); [caixa('pd', (.62, .42, .05), (.08 * math.sin(i * 2.2), -1.25 - .62 * i, .01), mat('ln_pd', '#9A94A8', rug=.9), (0, 0, .2 * math.sin(i * 3.1)), bis=.05) for i in range(8)]
    w = janela_c((-2.7, -.02, 1.95), 1.2, 1.15, None, False); w = janela_c((2.7, -.02, 1.95), 1.2, 1.15, None, False)
# ---------------------------------------------------------------- plane over a city at night
def cidade_n(z=-60., n=2600, raio=420, seed=5):
    """carpet of small city lights far below"""
    r = rg(seed); m = [mat('cl%d' % i, k, emi=3.) for i, k in enumerate(('#FFD27A', '#FFB04A', '#FFF2D0', '#7AC8FF'))]; malha('terra', [(-3000, -3000, z - 1), (3000, -3000, z - 1), (3000, 3000, z - 1), (-3000, 3000, z - 1)], [(0, 1, 2, 3)], mat('cn_t', '#0E1430', rug=1., esp=0.))
    for j in range(4):
        V = []; F_ = []
        for i in range(n // 4):
            if r.random() < .72: g = r.integers(-14, 15) * 26. + r.normal(0, .8); h = r.uniform(-raio, raio); x, y = (g, h) if r.random() < .5 else (h, g)
            else: x, y = r.normal(0, raio * .45, 2)
            t = r.uniform(.35, .95); a = len(V); V += [(x - t, y - t, z), (x + t, y - t, z), (x + t, y + t, z), (x - t, y + t, z)]; F_.append((a, a + 1, a + 2, a + 3))
        malha('luzes', V, F_, m[j])
def aviao_noite(f, q0, q1, s=.36):
    """whole plane at night as one flying piece, its windows dark blue"""
    antes = set(bpy.data.objects); fuselagem(None); asas(); novo = [o for o in bpy.data.objects if o not in antes and o.parent is None]; w = vazio('todo')
    for m in bpy.data.materials:
        if m.name.startswith('jan_ext'): b = m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Strength'].default_value = .10; b.inputs['Base Color'].default_value = cor4('#26305E'); b.inputs['Emission Color'].default_value = cor4('#3A4A9A')
    for o in novo: o.parent = w
    w.scale = (s,) * 3; tomba(w, f, q0, q1); return w
