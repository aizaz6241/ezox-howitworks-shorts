# dx_chai3d.py : trains (locomotive, coaches with a big X, broken rear end), track, small night station with tin canopy, tea stall, semaphore signal, lever frame, sleeping coach, fog
from livro3d import *
import livro3d as _LV, pecas3 as PC3
from dx_chai_medidas import *
from elevador3d import listrado
from rua3d import _taboa, fio
def emis(nome, cor, f, base=None):
    """glowing material that follows f(q) and keeps shining in the fog"""
    m = _LV.emis(nome, cor, f, base); m['neb'] = 1; return m
R90 = math.pi / 2
def m_(nome, cor, **k): return mat('dc_' + nome, cor, **dict(dict(rug=.5, esp=.45), **k))
def FERRO(): return m_('ferro', '#4A4652', rug=.55, met=.45)
def ACO_(): return m_('aco', '#A8B2C2', rug=.3, met=.8, esp=.7)
def PRETO_(): return m_('preto', '#26232E', rug=.7)
def AMAR(): return m_('amar', '#FFCB1F', rug=.45, emi=.16)
def LATAO_(): return m_('latao', '#E2AC44', rug=.28, met=.85, esp=.7)
def muitos(nome, d, P, m, rot=None, bis=0):
    """many equal boxes in one mesh: d size, P centres"""
    x, y, z = [a / 2 for a in d]; C = np.array([(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]); F0 = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]; e = int(np.argmax(d)); V = []; F = []; uv = []; r = rg(len(P))
    for j, p in enumerate(P):
        a = 0. if rot is None else rot[j]; ca, sa = math.cos(a), math.sin(a); W = np.c_[C[:, 0] * ca - C[:, 1] * sa, C[:, 0] * sa + C[:, 1] * ca, C[:, 2]] + np.array(p, float); o1, o2 = r.random(2) * 7
        for f in F0:
            Q = C[list(f)]; n = np.cross(Q[1] - Q[0], Q[2] - Q[1]); k = int(np.argmax(np.abs(n))); ax = [i for i in range(3) if i != k]; u = e if e in ax else ax[0]; v = [i for i in ax if i != u][0]; uv += [(c[u] + o1, c[v] + o2) for c in Q]; F.append(tuple(8 * j + i for i in f))
        V.append(W)
    o = malha(nome, np.concatenate(V), F, m, uv); bis and bisel(o, bis); return o
# ---------------------------------------------------------------- light and fog
NEV = dict(noite=('#7E90BE', 7., 46., .97), claro=('#93A2C8', 5., 34., .98))
def noite(c, luar=1., rot=200, fog=None, forca=1.):
    """blue night with a moon from the left; fog = (colour, near, far, most)"""
    w = mundo('ceu4_noite', amb='#8FA6F2', forca=.80 * forca, rot=rot, chao='#4A4E86', brilho=1.25); sol(plano.CLIPES[c].get('sol', plano.SOL), 1.15 * luar, '#B4C6FF')
    if fog: fundo_cor(fog[0])
def nevoeiro(ne, vivo=None):
    """thick fog inside the materials (call last); glowing things shine through. vivo(q) -> (near, far, most) lets it roll in"""
    poe_neblina([m for m in bpy.data.materials if m.use_nodes], ne)
    if vivo:
        R_ = [l.to_node for m in bpy.data.materials if m.use_nodes and m.get('neb') for l in m.node_tree.links if l.from_node.type == 'CAMERA' and l.to_node.type == 'MAP_RANGE']
        def muda(q): a, b, c = vivo(q); [(setattr(n.inputs[1], 'default_value', a), setattr(n.inputs[2], 'default_value', b), setattr(n.inputs[4], 'default_value', c)) for n in R_]
        PC3.EXTRA.append(muda)
    for m in bpy.data.materials:
        b = m.node_tree.nodes.get('Principled BSDF') if m.use_nodes else None
        if not b or not b.inputs['Emission Strength'].links: continue
        f = b.inputs['Emission Strength'].links[0].from_socket
        for k in ('Specular IOR Level', 'Coat Weight'): i = b.inputs[k]; x = m.node_tree.nodes.new('ShaderNodeMath'); x.operation = 'MULTIPLY_ADD'; m.node_tree.links.new(f, x.inputs[0]); x.inputs[1].default_value = -i.default_value; x.inputs[2].default_value = i.default_value; x.use_clamp = True; m.node_tree.links.new(x.outputs[0], i)
        x = m.node_tree.nodes.new('ShaderNodeMath'); x.operation = 'MULTIPLY_ADD'; m.node_tree.links.new(f, x.inputs[0]); x.inputs[1].default_value = -.5; x.inputs[2].default_value = 1.5; m.node_tree.links.new(x.outputs[0], b.inputs['IOR'])
# ---------------------------------------------------------------- track
def _brita():
    s = No('dc_brita'); v = s.tc.outputs['Object']; vo = s.n.new('ShaderNodeTexVoronoi'); mp = s.n.new('ShaderNodeMapping'); s.l.new(v, mp.inputs[0]); mp.inputs['Scale'].default_value = (11, 11, 11); s.l.new(mp.outputs[0], vo.inputs['Vector']); vo.inputs['Scale'].default_value = 1; g = s.sep(vo.outputs['Color']); c = s.mi(g[0], '#8A8494', '#B4AAB0'); c = s.mi(s.fx(g[1], .70, .80), c, '#6E6476'); c = s.mi(s.fx(vo.outputs[0], .34, .60), c, '#4A4256'); s.relevo(s.ma('MULTIPLY', vo.outputs[0], -1.), .9, .08); return s.fim(c, .9, .2)
def via(y0=-90., y1=140., x=0., foco=0., soltas=700):
    """one railway track: ballast bed, wooden sleepers, two shiny rails with fishplates"""
    b = _brita(); malha('leito', [(x + a, y, z) for y in (y0, y1) for a, z in ((-2.9, -.62), (-1.55, -.20), (1.55, -.20), (2.9, -.62))], [(i, i + 1, i + 5, i + 4) for i in range(3)], b)
    dm = mtex('dc_dorm', 'dormente', (1, 1), alt='dormente_alt', fb=.6, rug=.9, tinta='#C09A80', cor_mul=1.25); Y = np.arange(y0, y1, .66); muitos('dorm', (2.5, .25, .16), [(x, y, -.20) for y in Y], dm)
    a = m_('trilho', '#C4CCDA', rug=.22, met=.85, esp=.8); f = m_('trilhof', '#7A5A4E', rug=.75, met=.2)
    for s in (-1, 1): caixa('tr', (.075, y1 - y0, .05), (x + s * .75, (y0 + y1) / 2, -.025), a, bis=.012, eixo=1); caixa('tr2', (.03, y1 - y0, .09), (x + s * .75, (y0 + y1) / 2, -.09), f, bis=0, eixo=1); caixa('tr3', (.15, y1 - y0, .03), (x + s * .75, (y0 + y1) / 2, -.128), f, bis=0, eixo=1)
    muitos('grampo', (.10, .06, .05), [(x + s * .75 + k * .075, y, -.105) for y in Y if abs(y - foco) < 16 for s in (-1, 1) for k in (-1, 1)], FERRO())
    r = rg(3); n = soltas; X = r.uniform(-2.6, 2.6, n); Y = foco + r.uniform(-9, 9, n); Z = np.where(np.abs(X) < 1.55, -.215, -.215 - (np.abs(X) - 1.55) * .31); pedras('solta', np.c_[X + x, Y, Z], r.uniform(.03, .065, n), 4, 1, pal=['#A49CA8', '#C4BAC0', '#7E7488', '#8E8494'])
def campo(esq=True, dir_=True, y0=-120, y1=240, cor=('#3E6A4A', '#5E8E56')):
    g = relva('dc_relva', *cor)
    if esq: malha('ge', [(-300, y0, -.62), (-2.9, y0, -.62), (-2.9, y1, -.62), (-300, y1, -.62)], [(0, 1, 2, 3)], g)
    if dir_: malha('gd', [(2.9, y0, -.62), (300, y0, -.62), (300, y1, -.62), (2.9, y1, -.62)], [(0, 1, 2, 3)], g)
def casa_n(p, d, cor, seed=0, rot=0.):
    """flat-roofed small-town house at night: parapet, water tank, lit windows with bars, door with a step"""
    r = rg(seed); v = vazio('casan', p); v.rotation_euler = (0, 0, rot); w, dp, h = d; pr = mtex('dc_reb' + cor, 'fachada2' if False else 'areia2', (.5, .5), rug=.95, esp=.05, tinta=cor, cor_mul=1.5); br = m_('cb', '#F2E8DC', rug=.7)
    caixa('c', d, (0, 0, h / 2), pr, pai=v, bis=.03); caixa('pp', (w + .16, dp + .16, .14), (0, 0, h + .02), br, pai=v, bis=.02); [caixa('pq', a, b, pr, pai=v, bis=.02) for a, b in (((w, .16, .55), (0, -dp / 2 + .08, h + .3)), ((w, .16, .55), (0, dp / 2 - .08, h + .3)), ((.16, dp, .55), (-w / 2 + .08, 0, h + .3)), ((.16, dp, .55), (w / 2 - .08, 0, h + .3)))]
    cil('cx', .55, .9, (w * .25, 0, h + 1.15), m_('tanque', '#2E3448', rug=.5), pai=v, n=26, bis=.05); cil('cx2', .22, .1, (w * .25, 0, h + 1.65), m_('tanque', '#2E3448', rug=.5), pai=v, n=20); [caixa('cp', (.08, .08, .6), (w * .25 + a, b, h + .45), FERRO(), pai=v, bis=0) for a in (-.4, .4) for b in (-.4, .4)]
    lz = m_('jl', '#FFC46A', emi=1.5); es = m_('je', '#2A3260', emi=.05)
    for lado in ((0, -dp / 2, 0.), (w / 2, 0, R90)):
        L_ = w if lado[2] == 0 else dp; u = vazio('l', (lado[0], lado[1], 0), v); u.rotation_euler = (0, 0, lado[2]); n = max(1, int(L_ / 2.1)); 
        for k in range(int(h // 2.7)):
            for i in range(n):
                x = (i - (n - 1) / 2) * L_ / n; a = r.random() < .55; caixa('j', (.95, .05, 1.05), (x, -.02, 1.55 + k * 2.8), lz if a else es, pai=u, bis=0); caixa('jm', (1.15, .10, .10), (x, -.05, 2.12 + k * 2.8), br, pai=u, bis=.01); caixa('jm', (1.2, .16, .08), (x, -.07, 1.0 + k * 2.8), br, pai=u, bis=.01); [caixa('jb', (.03, .03, 1.05), (x + b, -.06, 1.55 + k * 2.8), FERRO(), pai=u, bis=0) for b in (-.3, 0, .3)]
    return v
def vila(x=-15., ys=range(-40, 90, 13), seed=2):
    """little town on the far side of the track: houses, trees, a few lamps"""
    r = rg(seed); C = ('#E8B890', '#C8A8C8', '#A8C0D8', '#E8D0A0', '#D8A8A0', '#A8CCB0')
    for i, y in enumerate(ys): casa_n((x - r.uniform(0, 5), y + r.uniform(-2, 2), -.62), (r.uniform(5, 8), r.uniform(5, 8), 3.0 if r.random() < .5 else 5.8), C[i % 6], i, r.uniform(-.12, .12))
    [N.arvore((x + 5.4 + r.uniform(-1, 1.5), y + 6 + r.uniform(-2, 2), -.62), r.uniform(1.3, 2.0), i, pal=('#3E6A5A', '#4E8060', '#2E5448', '#6A9A6A')) for i, y in enumerate(ys)]
def cerca_f(x=-3.9, y0=-60, y1=90): m = m_('cerca', '#E8E0D4', rug=.8); Y = np.arange(y0, y1, 1.6); muitos('cp', (.12, .12, 1.25), [(x, y, 0.) for y in Y], m); [caixa('ct', (.05, y1 - y0, .09), (x, (y0 + y1) / 2, z), m, bis=0, eixo=1) for z in (.10, .42)]
def morros(z=-3):
    for d, h, c, s in ((900, 120, '#33407E', 3), (520, 52, '#28336A', 9)): L.serra(c, d, h, -180, 180, s, z=z)
# ---------------------------------------------------------------- coaches
CORV = dict(azul=('#2F6FB4', '#F4E6C4', '#1F3F7A', '#FFCB1F'), verm=('#B8343A', '#F6E2BE', '#5E1E3A', '#FFCB1F'), verde=('#2E8C74', '#F4E6C4', '#174A54', '#FFCB1F'))
def _teto(L_, w, z0, h, m, pai, y=0., nome='teto'):
    a = np.linspace(0, math.pi, 17); P = [(math.cos(t) * w * (1 + .012), z0 + math.sin(t) ** .72 * h) for t in a]; V = [(x, y + s * L_ / 2, z) for s in (-1, 1) for x, z in P]; n = len(P); return malha(nome, V, [(i + 1, i, n + i, n + i + 1) for i in range(n - 1)] + [tuple(range(n)), tuple(range(n, 2 * n))[::-1]], m, liso=False, pai=pai)
def truque(y, pai, gira=None):
    """four-wheel bogie"""
    fr = FERRO(); ro = m_('roda', '#8A8494', rug=.4, met=.6); v = vazio('truq', (0, y, 0), pai); [caixa('lg', (.12, 3.0, .24), (s * .98, 0, .55), fr, pai=v, bis=.03) for s in (-1, 1)]; caixa('tv', (1.9, .4, .24), (0, 0, .62), fr, pai=v, bis=.03); [cil('mola', .10, .34, (s * 1.0, b, .62), m_('mola', '#E8A83A'), n=14, pai=v) for s in (-1, 1) for b in (-.28, .28)]
    for b in (-1.02, 1.02):
        e = vazio('eixo', (0, b, .46), v); cil('ex', .07, 1.7, (0, 0, 0), ro, (0, R90, 0), 12, pai=e); [(cil('rd', .46, .10, (s * .75, 0, 0), ro, (0, R90, 0), 30, pai=e, bis=.015), cil('rf', .49, .03, (s * .69, 0, 0), ro, (0, R90, 0), 30, pai=e), cil('rc', .13, .15, (s * .80, 0, 0), fr, (0, R90, 0), 14, pai=e), [caixa('rr', (.02, .06, .62), (s * .806, 0, 0), fr, (a, 0, 0), pai=e, bis=0) for a in (0, 1.047, 2.094)]) for s in (-1, 1)]; [caixa('mc', (.16, .26, .26), (s * 1.02, b, .47), fr, pai=v, bis=.04) for s in (-1, 1)]
        if gira: gira(e)
    return v
def fundo_v(v, y, s, tipo, C, q0=0, q1=1, balanca=None):
    """end wall of a coach at y; s = -1 rear, +1 front. tipo: 'meio' plain, 'x' the big yellow X with the red lamp, 'solto' torn off: open bellows, hanging hook and hoses"""
    a, cr, esc, am = [m_('v' + c, c, rug=.42, esp=.5) for c in C]; w = LW - .02; caixa('fw', (2 * w, .10, 2.34), (0, y + s * .02, 2.24), esc, pai=v, bis=.02); [caixa('nerv', (.06, .06, 2.2), (x, y + s * .09, 2.24), esc, pai=v, bis=.012) for x in (-1.22, -.86, .86, 1.22)]; caixa('par', (2 * w + .06, .34, .30), (0, y + s * .10, 1.02), PRETO_(), pai=v, bis=.03); caixa('fx', (2 * w, .03, .10), (0, y + s * .085, 1.30), am, pai=v, bis=0)
    for x in (-.86, .86): cil('tp', .09, .34, (x, y + s * .36, 1.04), FERRO(), (R90, 0, 0), 16, pai=v); cil('tp2', .21, .06, (x, y + s * .53, 1.04), ACO_(), (R90, 0, 0), 28, pai=v, bis=.015)
    [tubo('corr', [(x, y + s * .12, 1.35), (x, y + s * .20, 1.40), (x, y + s * .20, 2.9), (x, y + s * .12, 2.95)], .022, AMAR(), 8, v) for x in (-1.34, 1.34)]
    bo = m_('fole', '#2E2A38', rug=.85); dentro = tipo == 'solto'
    for i, (k, d) in enumerate(((0, .10), (1, .17), (2, .24))[:(3 if tipo != 'x' else 2)]):
        e = .055 * (k % 2); [caixa('fl', (.13, .07, 2.02), (sx * (.60 + e), y + s * d, 2.24), bo, pai=v, bis=.02) for sx in (-1, 1)]; caixa('fl', (1.34 + 2 * e, .07, .13), (0, y + s * d, 3.24 + e), bo, pai=v, bis=.02); caixa('fl', (1.34, .07, .10), (0, y + s * d, 1.24), bo, pai=v, bis=.02)
    if not dentro: caixa('pf', (1.10, .04, 1.96), (0, y + s * .09, 2.24), a, pai=v, bis=.02); caixa('pj', (.42, .03, .5), (0, y + s * .115, 2.72), m_('jl', '#FFC46A', emi=1.5) if tipo != 'x' else esc, pai=v, bis=.02)
    else:
        caixa('esc', (1.10, .03, 1.96), (0, y + s * .085, 2.24), m_('buraco', '#1A1630', rug=1., esp=0.), pai=v, bis=0); caixa('lzc', (.34, .02, 1.5), (.12, y + s * .10, 2.2), m_('corred', '#E8A85A', emi=.55), pai=v, bis=0)
        c = vazio('corti', (-.34, y + s * .20, 3.16), v); n = 9; malha('cort', [(x * (1 + .06 * math.sin(k * 2.1 + i)) + .05 * math.sin(k * 1.1), .05 * math.sin(i * 1.7 + k * .9), -k * .19 + (.10 * ((i * 7) % 3) if k == 8 else 0)) for k in range(n) for i, x in enumerate(np.linspace(-.20, .20, 6))], [(k * 6 + i, k * 6 + i + 1, k * 6 + i + 7, k * 6 + i + 6) for k in range(n - 1) for i in range(5)], m_('cortina', '#C8503A', rug=.9), liso=True, pai=c)
        g = vazio('gan', (0, y + s * .30, 1.02), v); caixa('gb', (.16, .30, .18), (0, s * -.02, 0), FERRO(), pai=g, bis=.03); tubo('gc', [(0, s * .10, -.02), (0, s * .16, -.20), (0, s * .14, -.44)], .05, ACO_(), 10, g); caixa('gq', (.10, .16, .10), (0, s * .14, -.50), m_('quebra', '#E8D8D0', rug=.3, met=.6), (.5, .3, 0), pai=g, bis=.02); hs = [vazio('hs', (x, y + s * .28, 1.0), v) for x in (-.36, .36)]; [tubo('hg', [(0, 0, 0), (0, s * .12, -.10), (.02, s * .15, -.32), (.05, s * .10, -.52)], .035, PRETO_(), 8, h) for h in hs]
        if balanca: tomba(g, lambda q: ((0, y + s * .30, 1.02), (.10 * math.sin(q * .31), .34 * math.sin(q * .27), 0)), q0, q1); [tomba(h, lambda q, k=k, h=h: ((-.36 + .72 * k, y + s * .28, 1.0), (.16 * math.sin(q * .33 + k), .28 * math.sin(q * .24 + k * 2), 0)), q0, q1) for k, h in enumerate(hs)]; tomba(c, lambda q: ((-.34, y + s * .20, 3.16), (.30 * math.sin(q * .29) * s, .10 * math.sin(q * .37), 0)), q0, q1)
    if tipo == 'x':
        yx = y + s * .27; pr = m_('xpreto', '#1A1626', rug=.6); [caixa('x1', (2.62, .05, .46), (0, yx, ZX), pr, (0, g, 0), pai=v, bis=.03) for g in (math.pi / 4, -math.pi / 4)]; [caixa('x2', (2.50, .07, .32), (0, yx + s * .02, ZX), m_('xamar', '#FFD21E', rug=.4, emi=.55), (0, g, 0), pai=v, bis=.025) for g in (math.pi / 4, -math.pi / 4)]; caixa('lcx', (.30, .16, .34), (.0, y + s * .22, 1.36), PRETO_(), pai=v, bis=.03); cil('lv', .115, .08, (.0, y + s * .32, 1.38), emis('lv', '#FF2A22', lambda q: 7. if (q // 11) % 2 == 0 else 1.6, '#C81E1E'), (R90, 0, 0), 26, pai=v)
LW = 1.45
def vagao_p(p=(0, 0, 0), pai=None, cor='azul', tras='meio', frente='meio', gira=None, q0=0, q1=1, seed=0, luz_=1.55, balanca=False, gente=True, lados=(-1, 1)):
    """passenger coach, 14.4 m: two-tone body, barred windows with warm light and people inside, doors with yellow hand rails, bogies, roof vents"""
    C = CORV[cor]; a, cr, esc, am = [m_('v' + c, c, rug=.42, esp=.5) for c in C]; v = vazio('vagao', p, pai); L_ = LC; r = rg(seed + 11)
    caixa('cb', (2 * LW, L_, .82), (0, 0, 1.44), a, pai=v, bis=.03, eixo=1); caixa('cm', (2 * LW - .03, L_, 1.02), (0, 0, 2.32), cr, pai=v, bis=0, eixo=1); caixa('cc', (2 * LW, L_, .50), (0, 0, 3.06), a, pai=v, bis=.03, eixo=1); [caixa('fr', (2 * LW + .035, L_, .055), (0, 0, z), am, pai=v, bis=0, eixo=1) for z in (1.83, 2.82)]; caixa('ca', (2 * LW + .12, L_ + .05, .07), (0, 0, 3.33), esc, pai=v, bis=.015, eixo=1); _teto(L_, LW, 3.34, .55, m_('teto', '#B8BCD0', rug=.6), v); muitos_ = [(0, y, 3.93) for y in np.linspace(-L_ / 2 + 1.4, L_ / 2 - 1.4, 7)]
    for x_, y_, z_ in muitos_: o = caixa('vt', (.44, .55, .16), (x_, y_, z_), m_('vent', '#8A8EA6', rug=.6), pai=v, bis=.04)
    caixa('ub', (2.3, L_ - .6, .22), (0, 0, .95), PRETO_(), pai=v, bis=.02, eixo=1); [caixa('bat', (.55, 1.7, .5), (s * 1.02, y, .66), FERRO(), pai=v, bis=.03) for s, y in ((1, .4), (-1, -1.0))]; cil('tqa', .25, 2.2, (.4, -1.6, .62), FERRO(), (R90, 0, 0), 20, pai=v)
    [truque(y, v, gira) for y in (-4.9, 4.9)]; lz = m_('jl', '#FFC46A', emi=luz_); mo = m_('jmold', '#3A3652', rug=.5); gn = m_('silh', '#5A3448', rug=1., esp=0.); nj = 8
    for s in lados:
        for i in range(nj):
            y = (i - (nj - 1) / 2) * 1.30; caixa('jm', (.05, 1.06, .92), (s * (LW + .000), y, 2.32), mo, pai=v, bis=.02); caixa('jv', (.05, .90, .76), (s * (LW + .012), y, 2.32), lz, pai=v, bis=0); [caixa('jb', (.03, .90, .026), (s * (LW + .045), y, 2.32 + z), ACO_(), pai=v, bis=0) for z in (-.24, -.08, .08, .24)]
            if gente and r.random() < .62: h = r.uniform(.02, .12); d = r.uniform(-.18, .18); x_ = s * (LW + .042); cil('gc', .135, .012, (x_, y + d, 2.36 + h), gn, (0, R90, 0), 22, pai=v); malha('go', [(x_, y + d + a_, z_) for a_, z_ in ((-.24, 1.95), (.24, 1.95), (.23, 2.10), (.15, 2.20 + h * .5), (-.15, 2.20 + h * .5), (-.23, 2.10))], [(0, 1, 2, 3, 4, 5)], gn, pai=v)
        for y in (-6.2, 6.2): caixa('pt', (.06, .86, 1.98), (s * (LW - .004), y, 2.12), esc, pai=v, bis=.02); caixa('pv', (.07, .46, .56), (s * (LW + .004), y, 2.62), lz, pai=v, bis=.02); [tubo('mp', [(s * (LW + .02), y + k, 1.3), (s * (LW + .09), y + k, 1.36), (s * (LW + .09), y + k, 2.7), (s * (LW + .02), y + k, 2.76)], .022, am, 8, v) for k in (-.52, .52)]; [caixa('dg', (.26, .74, .035), (s * (LW - .06), y, z), FERRO(), pai=v, bis=.008) for z in (.62, .92)]
    fundo_v(v, -L_ / 2, -1, tras, C, q0, q1, balanca); fundo_v(v, L_ / 2, 1, frente, C, q0, q1, False); return v
def engate(y, pai): caixa('eg', (.15, VAO + .3, .16), (0, y, 1.02), FERRO(), pai=pai, bis=.03); [tubo('mg', [(x, y - VAO / 2 - .1, 1.05), (x, y - .15, .74), (x, y + .15, .74), (x, y + VAO / 2 + .1, 1.05)], .035, PRETO_(), 8, pai) for x in (-.36, .36)]; caixa('fol', (1.14, VAO - .2, 1.96), (0, y, 2.24), m_('fole', '#2E2A38', rug=.85), pai=pai, bis=.03)
CORL = dict(lar=('#F07A2A', '#FFF0D2', '#8A2E3A'), verd=('#2E9A7A', '#FFF0D2', '#164A5A'), verm=('#D8383A', '#FFF0D2', '#5A1E48'))
def loco(p=(0, 0, 0), pai=None, cor='lar', farol=lambda q: 1., nome=None, gira=None, vidros=True, motor=True):
    """diesel locomotive, 13 m, nose at y = 0 looking to +y: rounded cab with two windscreens, big headlamp, cream V, buffers, striped plough, side windows of the cab open"""
    c1, c2, c3 = [m_('l' + c, c, rug=.38, esp=.55) for c in CORL[cor]]; v = vazio('loco', p, pai); W = 1.48
    def anel_(y, w, z0, z1, e=6., n=48): t = np.linspace(0, 2 * np.pi, n, endpoint=False); c, s = np.cos(t), np.sin(t); return np.c_[np.sign(c) * np.abs(c) ** (2 / e) * w, np.full(n, y), (z0 + z1) / 2 + np.sign(s) * np.abs(s) ** (2 / e) * (z1 - z0) / 2]
    S = [anel_(-LL + .1, W, 1.02, 3.70), anel_(-1.0, W, 1.02, 3.70), anel_(-.45, W * .995, 1.02, 3.66), anel_(-.16, W * .97, 1.03, 3.55), anel_(-.03, W * .91, 1.07, 3.42), anel_(0., W * .86, 1.12, 3.34)]
    o = _loft_y('corpo', S, c1, v); o2 = malha('nariz', S[-1], [tuple(range(48))], c1, pai=v); malha('tras_l', S[0], [tuple(range(48))[::-1]], c3, pai=v)
    for s in (-1, 1):   # cream stripe that runs into a V on the nose
        caixa('fx', (.03, LL - 1.0, .26), (s * (W - .002), -LL / 2 - .3, 1.92), c2, pai=v, bis=0, eixo=1); caixa('fx2', (.03, LL - 1.0, .06), (s * (W - .002), -LL / 2 - .3, 1.70), c3, pai=v, bis=0, eixo=1); caixa('vv', (1.34, .035, .26), (s * .60, .012, 1.72), c2, (0, -s * .30, 0), pai=v, bis=.012)
        caixa('jm', (.05, .92, .80), (s * (W + .004), -1.62, 2.82), c3, pai=v, bis=.03); caixa('jv', (.05, .76, .64), (s * (W + .012), -1.62, 2.82), m_('jl2', '#FFD08A', emi=1.0), pai=v, bis=0); caixa('pt', (.04, .74, 2.0), (s * (W + .002), -2.86, 2.14), c3, pai=v, bis=.02); [tubo('cr', [(s * (W + .02), -2.86 + k, 1.25), (s * (W + .10), -2.86 + k, 1.32), (s * (W + .10), -2.86 + k, 2.8), (s * (W + .02), -2.86 + k, 2.86)], .024, AMAR(), 8, v) for k in (-.48, .48)]
        for y in np.arange(-10.9, -4.2, 1.42): caixa('gr', (.04, 1.10, .84), (s * (W + .002), y, 2.70), m_('grade', '#3A3448', rug=.6), pai=v, bis=.02); [caixa('gl', (.05, 1.02, .035), (s * (W + .010), y, 2.36 + k * .11), c3, (0, s * .5, 0), pai=v, bis=0) for k in range(7)]
    vd = m_('parabr', '#2A3A6A', rug=.08, esp=1.); [(caixa('pm', (.92, .05, .74), (s * .52, .012, 2.68), c3, (0, 0, 0), pai=v, bis=.04), caixa('pv', (.80, .05, .62), (s * .52, .026, 2.68), vd, pai=v, bis=.03), caixa('lp', (.03, .03, .52), (s * .40, .062, 2.62), PRETO_(), (0, s * .5, 0), pai=v, bis=0)) for s in (-1, 1)]
    torno('fa', [(.25, -.05), (.27, .02), (.25, .10), (.21, .11), (.20, .04)], (0, .02, 3.12 + .10), ACO_(), (-R90, 0, 0), 40, v) if False else None
    cil('fb', .27, .10, (0, .04, 3.20), ACO_(), (R90, 0, 0), 40, pai=v, bis=.02); cil('fc', .215, .03, (0, .10, 3.20), emis('farol', '#FFF4CC', lambda q: 9. * farol(q) + .1, '#FFF0C8'), (R90, 0, 0), 40, pai=v); [(cil('fd', .15, .08, (s * 1.02, .03, 1.42), ACO_(), (R90, 0, 0), 28, pai=v, bis=.015), cil('fe', .11, .03, (s * 1.02, .08, 1.42), emis('farolb', '#FFE0A0', lambda q: 5. * farol(q) + .1, '#FFE8C0'), (R90, 0, 0), 28, pai=v)) for s in (-1, 1)]
    caixa('ptc', (2.86, .30, .36), (0, .0, .92), PRETO_(), pai=v, bis=.04); [(cil('tp', .10, .34, (s * .86, .22, .98), FERRO(), (R90, 0, 0), 16, pai=v), cil('tp2', .23, .07, (s * .86, .42, .98), ACO_(), (R90, 0, 0), 30, pai=v, bis=.02)) for s in (-1, 1)]; malha('limpa', [(-1.30, .16, .76), (1.30, .16, .76), (1.12, .42, .16), (0, .62, .14), (-1.12, .42, .16)], [(0, 4, 3, 2, 1)], listrado('dc_perigo', 3.2), pai=v); caixa('gch', (.18, .34, .2), (0, .28, .96), ACO_(), pai=v, bis=.03)
    [cil('bz', .05, .40, (s * .20, -.62, 3.80), LATAO_(), (R90, 0, 0), 18, r2=.11, pai=v) for s in (-1, 1)]; caixa('ch', (1.8, LL - 1.0, .14), (0, -LL / 2 - .3, 3.72), m_('teto', '#B8BCD0', rug=.6), pai=v, bis=.04, eixo=1); [cil('vn', .52, .12, (0, y, 3.84), FERRO(), n=30, pai=v, bis=.03) for y in (-5.4, -7.2, -9.0)]; caixa('esc', (.5, .9, .3), (0, -10.8, 3.9), FERRO(), pai=v, bis=.04); caixa('ub', (2.5, LL - .5, .3), (0, -LL / 2, .96), PRETO_(), pai=v, bis=.03, eixo=1); caixa('tqd', (2.5, 3.0, .55), (0, -LL / 2, .58), PRETO_(), pai=v, bis=.08)
    [truque(y, v, gira) for y in (-2.9, -LL + 2.7)]
    if nome: letreiro_f(nome, (0, .055, 2.10), 1.5, '#FFFFFF', v)
    return v
def _loft_y(nome, S, m, pai):
    n, k = len(S), len(S[0]); V = np.concatenate(S); I = np.arange(n * k).reshape(n, k); J = np.roll(I, -1, 1); return malha(nome, V, np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4), m, liso=True, pai=pai)
def letreiro_f(txt, P, larg, cor, pai=None, frente=1, alt=None):
    """solid letters that face +y (frente = 1) or -y (-1)"""
    return PC3.letreiro(txt, P, larg, cor, rot=(R90, 0, math.pi if frente > 0 else 0.), pai=pai, alt=alt, px=2.6)
def trem(pos, q0, q1, n=5, fim='x', cor='azul', cl='lar', farol=lambda q: 1., roda=None, nome=None, loco_=True, balanca=False, seed=0, desde=0, giro=None):
    """whole train as one piece. pos(q) = y of the nose. fim = look of the rear wall. roda = metres per frame (wheels turn)"""
    v = vazio('trem'); g = (lambda e: chaves(e, 'rotation_euler', [(q0 - 2, (0, 0, 0)), (q1 + 2, (-(roda * (q1 - q0 + 4)) / .46, 0, 0))])) if roda else None
    if loco_: loco((0, 0, 0), v, cl, farol, nome, g); engate(-LL - VAO / 2, v)
    base = None
    for k in range(desde, n):
        P = (0, centro(k), 0)
        if k == n - 1: vagao_p(P, v, cor, fim, 'meio', g, q0, q1, seed + k, balanca=balanca)
        elif base is None or g: base = vagao_p(P, v, cor, 'meio', 'meio', g, q0, q1, seed + k)
        else: clona(base, P, pai=v)
        if k < n - 1: engate(centro(k) - PASSO / 2, v)
    tomba(v, lambda q: ((.012 * math.sin(q * .9), pos(q), .012 * math.sin(q * 1.3) * bool(roda)), (0, .006 * math.sin(q * .7) * bool(roda), 0)), q0, q1); return v
# ---------------------------------------------------------------- station
def lampada_e(p, f=None, w=62., cor='#FFC873'):
    """enamel lamp under the canopy: tin shade, glowing bulb"""
    v = vazio('lam', p); cil('fio', .012, .55, (0, 0, .36), PRETO_(), n=8, pai=v); torno('cp', [(.03, .16), (.06, .12), (.13, .08), (.30, -.05), (.31, -.07), (.28, -.06), (.05, .07)], (0, 0, 0), m_('esmalte', '#2E7A6E', rug=.3, esp=.6), n=34, pai=v); esfera('bu', .085, (0, 0, -.05), emis('bulbo', cor, f or (lambda q: 6.), '#FFE8B0'), v, 18)
    luz_v((p[0], p[1], p[2] - .28), (lambda q: w * f(q) / 6.) if f else (lambda q: w), cor, .16)
def coluna_f(p, h=3.5):
    """cast-iron pillar, two colours, with curved brackets"""
    v = vazio('col', p); a = m_('col1', '#2E7A6E', rug=.4); b = m_('col2', '#F2E4C4', rug=.5); torno('c', [(.24, 0), (.24, .22), (.17, .28), (.15, .34)], (0, 0, 0), a, n=24, pai=v); cil('c1', .105, .95, (0, 0, .82), a, n=24, pai=v); torno('c2', [(.105, 0), (.15, .03), (.15, .08), (.09, .11)], (0, 0, 1.28), m_('col3', '#C8443A'), n=24, pai=v); cil('c3', .085, h - 1.7, (0, 0, 1.36 + (h - 1.7) / 2), b, n=24, pai=v); torno('c4', [(.085, 0), (.17, .07), (.20, .14), (.20, .20), (.12, .20)], (0, 0, h - .36), a, n=24, pai=v)
    for d in ((1, 0), (-1, 0), (0, 1), (0, -1)): tubo('br', [(d[0] * (.10 + 1.0 * math.sin(t)), d[1] * (.10 + 1.0 * math.sin(t)), h - 1.15 + 1.1 * (1 - math.cos(t))) for t in np.linspace(0, R90, 12)], .032, a, 8, v)
    return v
def banco_e(p, rot=0.):
    v = vazio('banco', p); v.rotation_euler = (0, 0, rot); w = _taboa('dc_b', '#C8583A', .5, 2.2); f = m_('col1', '#2E7A6E', rug=.4); [caixa('b', (1.9, .10, .045), (0, y, .47), w, pai=v, bis=.012) for y in (-.20, -.07, .06, .19)]; [caixa('e', (1.9, .04, .11), (0, .29 + .03 * i, .66 + .15 * i), w, (-.18, 0, 0), pai=v, bis=.012) for i in range(3)]
    for s in (-.8, .8): tubo('p', [(s, -.24, 0), (s, -.20, .24), (s, -.24, .44), (s, .20, .44), (s, .30, .70), (s, .38, 1.05)], .028, f, 8, v); tubo('p', [(s, .20, .44), (s, .18, .2), (s, .26, 0)], .028, f, 8, v); tubo('p', [(s, -.24, .44), (s, -.26, .66), (s, .0, .70), (s, .28, .68)], .024, f, 8, v)
    return v
def mala3(p, d, cor, rot=0.): v = vazio('mala', p); v.rotation_euler = (0, 0, rot); almof('m', d, (0, 0, d[2] / 2), m_('mala' + cor, cor, rug=.55), .04, pai=v); [caixa('mf', (.05, d[1] + .02, d[2] + .02), (x, 0, d[2] / 2), m_('malaf', '#5A3A24', rug=.6), pai=v, bis=.008) for x in (-d[0] * .28, d[0] * .28)]; tubo('ma', [(-.09, 0, d[2]), (-.07, 0, d[2] + .07), (.07, 0, d[2] + .07), (.09, 0, d[2])], .016, m_('malaf', '#5A3A24', rug=.6), 8, v); return v
def predio_e_(y0, y1, portas=(-12., 6., 18.)):
    """front of the station building: cream plaster, dark red base, arches with doors and lit windows, posters, clock"""
    pr = mtex('dc_reboco', 'areia2', (.35, .35), rug=.95, esp=.05, tinta='#F2D8A8', cor_mul=1.45); rd = m_('dado', '#A83A34', rug=.6); br = m_('cb', '#F2E8DC', rug=.7); caixa('pd', (.4, y1 - y0, 4.4), (XB + .2, (y0 + y1) / 2, ZP + 2.2), pr, bis=0, eixo=1); caixa('dd', (.06, y1 - y0, 1.05), (XB - .02, (y0 + y1) / 2, ZP + .52), rd, bis=0, eixo=1); caixa('df', (.09, y1 - y0, .08), (XB - .03, (y0 + y1) / 2, ZP + 1.08), br, bis=.01, eixo=1)
    k = 0
    for y in np.arange(y0 + 2.2, y1 - 1, 3.4):
        porta = min(abs(y - a) for a in portas) < 1.7; k += 1; lz = m_('jl', '#FFC46A', emi=1.5) if k % 3 else m_('je2', '#6E7CC0', emi=.25); h = 2.35 if porta else 1.3; z0 = ZP + (0 if porta else 1.15); n = 14; A = [(0, math.cos(t) * .62, z0 + h + math.sin(t) * .45) for t in np.linspace(0, math.pi, n)]; V = [(XB - .05, y + .62, z0), (XB - .05, y - .62, z0)][::-1]; F_ = [(XB - .05, y + a[1], a[2]) for a in A] + [(XB - .05, y - .62, z0), (XB - .05, y + .62, z0)]; malha('arco', F_, [tuple(range(len(F_)))[::-1]], lz); tubo('ar', [(XB - .06, y + .66, z0)] + [(XB - .06, y + a[1] * 1.07, z0 + h + (a[2] - z0 - h) * 1.12) for a in A] + [(XB - .06, y - .66, z0)], .06, br, 10); [caixa('mu', (.05, .045, h + .3), (XB - .07, y + s * .21, z0 + h / 2 + .1), m_('col1', '#2E7A6E', rug=.4), bis=0) for s in (-1, 0, 1)]; caixa('mv', (.05, 1.24, .05), (XB - .07, y, z0 + h), m_('col1', '#2E7A6E', rug=.4), bis=0)
        if not porta: caixa('pe', (.16, 1.5, .08), (XB - .06, y, z0 - .04), br, bis=.012)
    for i, y in enumerate(np.arange(y0 + 3.9, y1 - 1, 6.8)): caixa('cz', (.03, .78, 1.0), (XB - .04, y, ZP + 1.85), m_('cart%d' % (i % 4), ('#E8783A', '#3E8AC8', '#58A05A', '#D84A7A')[i % 4], rug=.6), bis=.01); cil('ct', .22, .03, (XB - .06, y, ZP + 1.98), m_('cartb', '#FFF2D0', rug=.6), (0, R90, 0), 26); caixa('ct2', (.03, .52, .08), (XB - .06, y, ZP + 1.55), m_('cartb', '#FFF2D0', rug=.6), bis=0)
def estacao(q0=0, q1=1, y0=-34., y1=40., luzes=(-18, -12, -6, 0, 6, 12, 18), w=62., placa_=None, trilho=True, bancos=((8.4, 8.2, -R90), (8.4, -9.4, -R90)), tenda=True, abaixo=True, cidade=True, foco=0., extras=True, col=True):
    """the little night station: platform with a yellow line, tin canopy with wooden teeth, pillars, lamps, building, benches, luggage, tea stall"""
    if trilho: via(-110., 150., foco=foco)
    if cidade: campo(True, False); cerca_f(); vila(); morros()
    pv = mtex('dc_piso', 'paver', (.42, .42), alt='paver', fb=.35, rug=.75, esp=.3, tinta='#D8C4C0', cor_mul=1.35); caixa('plat', (XB - XE, y1 - y0, ZP + .6), ((XB + XE) / 2, (y0 + y1) / 2, (ZP - .6) / 2), pv, bis=.02, eixo=1); caixa('borda', (.46, y1 - y0, .13), (XE + .17, (y0 + y1) / 2, ZP - .045), m_('borda', '#E8E0D8', rug=.8), bis=.02, eixo=1); caixa('linha', (.30, y1 - y0, .02), (XE + .72, (y0 + y1) / 2, ZP + .006), m_('linha', '#FFC91E', rug=.6), bis=0, eixo=1); muitos('tatil', (.05, .05, .015), [(XE + .72 + a, y, ZP + .022) for y in np.arange(foco - 9, foco + 9, .12) for a in (-.09, 0, .09)], m_('linha', '#FFC91E', rug=.6)); predio_e_(y0, y1)
    if col: [coluna_f((5.9, y, ZP)) for y in np.arange(-33, 40, 6.)]
    if abaixo:
        zt = ZP + 3.55; zn = mtex('dc_zinco', 'zinco', (.5, .5), alt='verde_ond_alt', fb=.6, rug=.6, esp=.35, tinta='#8AA6A8', cor_mul=1.4); caixa('tel', (7.3, y1 - y0, .08), (5.85, (y0 + y1) / 2, zt + .22), zn, (0, -.055, 0), bis=0, eixo=1); [caixa('vg', (6.9, .12, .16), (5.9, y, zt + .06), m_('col1', '#2E7A6E', rug=.4), bis=.01) for y in np.arange(-33, 40, 3.)]; caixa('vl', (.10, y1 - y0, .20), (5.9, (y0 + y1) / 2, zt - .02), m_('col1', '#2E7A6E', rug=.4), bis=.01, eixo=1); lb = m_('lamb', '#F2E4C4', rug=.6); caixa('la', (.05, y1 - y0, .30), (2.26, (y0 + y1) / 2, zt + .10), lb, bis=0, eixo=1); V = []; F_ = []
        for i, y in enumerate(np.arange(y0, y1, .26)): a = len(V); V += [(2.255, y, zt - .04), (2.255, y + .25, zt - .04), (2.255, y + .25, zt - .16), (2.255, y + .125, zt - .30), (2.255, y, zt - .16)]; F_.append((a, a + 1, a + 2, a + 3, a + 4))
        malha('dent', V, F_, lb)
    [lampada_e((3.7, y + 3., ZP + 2.95), None, w) for y in luzes]
    for b in bancos: banco_e((b[0], b[1], ZP), b[2])
    if extras:
        mala3((8.5, 4.9, ZP), (.8, .34, .5), '#B8503A', 1.3); mala3((8.5, 4.9, ZP + .5), (.62, .30, .24), '#3E7A9A', 1.5); mala3((8.55, 5.8, ZP), (.7, .3, .72), '#C89A3A', 1.7); pedras('sacas', np.array([[8.5, -5.8, ZP], [8.6, -6.6, ZP], [8.55, -6.2, ZP + .42]]), np.array([.42, .44, .38]), 2, 3, mat_=mtex('dc_saca', 'saco', (2, 2), alt='saco', rug=.95, tinta='#E0C08A', cor_mul=1.3), ach=(.7, .85), irr=(.12, .06)); [planta_v((8.7, y, ZP), i) for i, y in enumerate((2.6, 11.4, -12.6))]; relogio_e((5.9, 6., ZP + 2.65))
    if tenda: tenda_cha(q0, q1)
    if placa_: nome_e(placa_)
def planta_v(p, seed=0): torno('vs', [(.20, 0), (.28, .40), (.31, .44), (.27, .44), (.22, .10)], p, m_('vaso', '#C8643A', rug=.7), n=26); r = rg(seed); pedras('pl', np.c_[p[0] + r.normal(0, .13, 12), p[1] + r.normal(0, .13, 12), p[2] + r.uniform(.42, .85, 12)], r.uniform(.12, .22, 12), seed, 2, pal=['#3E8A5A', '#5EA86A', '#2E6E4E'], ach=(.7, 1.), irr=(.5, .3))
def relogio_e(p, hora=(11, 50)):
    """double-sided station clock that hangs from the beam, faces -y and +y"""
    from caneta3d import relogio_p
    cil('rh', .03, .5, (p[0], p[1], p[2] + .6), PRETO_(), n=10); relogio_p((p[0], p[1] - .06, p[2]), .36, hora); o = relogio_p((p[0], p[1] + .06, p[2]), .36, hora)
def nome_e(p, txt='CHAI NAGAR'):
    """yellow name board of the station, faces -y"""
    x, y, z = p; ct = m_('cimento', '#C8BEB8', rug=.9); [caixa('np', (.22, .22, 2.5), (x + s * 1.55, y + .05, z + 1.25), ct, bis=.03) for s in (-1, 1)]; caixa('nb', (3.7, .12, 1.15), (x, y, z + 1.95), m_('nomeb', '#FFC91E', rug=.5, emi=.10), bis=.03); [caixa('nm', d, q, PRETO_(), bis=0) for d, q in (((3.5, .02, .05), (x, y - .07, z + 2.44)), ((3.5, .02, .05), (x, y - .07, z + 1.46)), ((.05, .02, 1.0), (x - 1.74, y - .07, z + 1.95)), ((.05, .02, 1.0), (x + 1.74, y - .07, z + 1.95)))]; letreiro_f(txt, (x, y - .10, z + 1.95), 3.2, '#241F2A', None, -1)
def chaleira(p, s=1., rot=0.):
    v = vazio('chal', p); v.scale = (s,) * 3; v.rotation_euler = (0, 0, rot); a = m_('alum', '#D8DEE8', rug=.25, met=.75, esp=.8); torno('k', [(.001, 0), (.19, 0), (.235, .05), (.235, .14), (.19, .24), (.11, .29), (.10, .31)], (0, 0, 0), a, n=40, pai=v); torno('kt', [(.115, .30), (.11, .325), (.05, .35), (.02, .36), (.03, .39), (.001, .41)], (0, 0, 0), a, n=30, pai=v); tubo('kb', [(.20, 0, .10), (.30, 0, .16), (.34, 0, .25), (.40, 0, .28)], .028, a, 10, v); tubo('kh', [(-.15, 0, .25), (-.16, 0, .42), (-.08, 0, .52), (.08, 0, .52), (.16, 0, .42), (.15, 0, .25)], .020, m_('cabo_k', '#7A3A24', rug=.6), 10, v); return v
def copo_v(p, s=1., cheio=True):
    """ribbed little tea glass"""
    v = vazio('copo', p); v.scale = (s,) * 3; torno('cv', [(.030, 0), (.034, .06), (.040, .115), (.037, .115), (.030, .01)], (0, 0, 0), m_('vidro_c', '#DCEAF4', rug=.08, esp=1., emi=.12), n=20, pai=v); cheio and cil('cc', .0335, .075, (0, 0, .048), m_('cha', '#C8783A', rug=.3, emi=.15), n=18, r2=.038, pai=v); return v
def tenda_cha(q0=0, q1=1, p=STALL, bico=True):
    """tea stall: painted wooden counter, stove with a blue flame and a big kettle, tray of glasses, jars with biscuits, shelf, striped awning, sign with solid letters, bulb. Front looks to -x"""
    v = vazio('tenda', (p[0], p[1], ZP)); w = _taboa('dc_t1', '#3E9A9A', .5, 2.3); w2 = _taboa('dc_t2', '#E8A03A', .5, 2.3); mb = _taboa('dc_t3', '#B8784A', .6, 2.0); lx = 2.7
    caixa('ft', (.08, lx, .92), (-.55, 0, .48), w, pai=v, bis=.01, eixo=1); [caixa('fp', (.05, .62, .62), (-.60, y, .48), w2, pai=v, bis=.02) for y in (-.9, 0, .9)]; [caixa('ld', (1.0, .07, .92), (-.05, s * (lx / 2 - .03), .48), w, pai=v, bis=.01) for s in (-1, 1)]; caixa('tp', (1.25, lx + .12, .07), (-.06, 0, .985), mb, pai=v, bis=.02, eixo=1); [caixa('ps', (.09, .09, 2.75), (x, s * (lx / 2), 1.37), mb, pai=v, bis=.012) for s in (-1, 1) for x in (-.58, 1.12)]; caixa('pr', (.30, lx, .04), (1.02, 0, 1.62), mb, pai=v, bis=.01, eixo=1); caixa('pr', (.30, lx, .04), (1.02, 0, 2.12), mb, pai=v, bis=.01, eixo=1); caixa('bk', (.05, lx, 1.25), (1.19, 0, 1.95), w, pai=v, bis=0, eixo=1)
    n = 9; cs = ('#E8443A', '#FFF2DC')
    for i in range(n): y = (i - (n - 1) / 2) * (lx + .5) / n; caixa('tl', (2.35, (lx + .5) / n + .002, .05), (-.0, y, 2.68), m_('tl%d' % (i % 2), cs[i % 2], rug=.8), (0, -.24, 0), pai=v, bis=0); malha('tb', [(-1.15, y - (lx + .5) / n / 2, 2.50), (-1.15, y + (lx + .5) / n / 2, 2.50), (-1.15, y + (lx + .5) / n / 2, 2.36), (-1.15, y, 2.27), (-1.15, y - (lx + .5) / n / 2, 2.36)], [(0, 1, 2, 3, 4)], m_('tl%d' % (i % 2), cs[i % 2], rug=.8), pai=v)
    caixa('pl', (.06, 1.7, .46), (-1.02, 0, 2.98), m_('placac', '#8A2E3A', rug=.5), pai=v, bis=.03); o = PC3.letreiro('CHAI', (-1.07, 0, 2.98), 1.25, '#FFD23E', rot=(R90, 0, -R90), pai=v, px=1.6, alt=.34, gordo=0.)
    z = 1.02; caixa('fg', (.44, .44, .13), (.0, -.86, z + .065), FERRO(), pai=v, bis=.02); [tubo('gr', [(.0 + .15 * math.cos(a), -.86 + .15 * math.sin(a), z + .14), (0, -.86, z + .15)], .012, PRETO_(), 6, v) for a in np.arange(0, 6.2, 1.57)]; [esfera('ch', (.022, .022, .045), (.09 * math.cos(a), -.86 + .09 * math.sin(a), z + .16), emis('chama_a', '#6AA8FF', lambda q: 5. + math.sin(q * 1.3), '#A8D0FF'), v, 10) for a in np.arange(0, 6.2, .52)]; k = chaleira((0, -.86, z + .17), 1.05, 2.4); k.parent = v
    cil('bj', .30, .02, (-.12, .12, z + .012), ACO_(), n=40, pai=v, bis=.006); [setattr(copo_v((-.12 + x, .12 + y, z + .022), 1.15), 'parent', v) for x, y in ((-.14, -.08), (-.02, -.16), (.12, -.08), (-.12, .09), (.02, .0), (.13, .10), (0, .17))]
    for i, (y, c) in enumerate(((.74, '#E8A85A'), (1.06, '#D8503A'))): cil('jr', .125, .30, (-.05, y, z + .15), m_('jarra', '#CFE4F0', rug=.08, esp=1., emi=.10), n=28, pai=v, bis=.02); pedras('bis', np.c_[-.05 + rg(i).uniform(-.06, .06, 14), y + rg(i + 5).uniform(-.06, .06, 14), z + rg(i + 9).uniform(.02, .2, 14)], np.full(14, .055), i, 1, mat_=m_('bisc' + c, c, rug=.8)).parent = v; cil('jt', .13, .05, (-.05, y, z + .325), m_('tampaj', '#C8443A', rug=.4), n=28, pai=v, bis=.012)
    r = rg(8)
    for zz_ in (1.64, 2.14):
        for i, y in enumerate(np.linspace(-1.15, 1.15, 9)): h = r.uniform(.16, .30); cil('lt', r.uniform(.07, .10), h, (1.01, y, zz_ + h / 2 + .01), m_('lat%d' % ((i + int(zz_ * 10)) % 5), ('#E8A03A', '#D84A4A', '#4A9AC8', '#5AAA6A', '#F2E0B8')[(i + int(zz_ * 10)) % 5], rug=.4), n=20, pai=v, bis=.01)
    lampada_e((p[0] - .30, p[1] + .80, ZP + 2.05), None, 26.); return v
# ---------------------------------------------------------------- signal and levers
def semaforo(p, braco, luzv, h=6.6, s=1., rot=0., lado=-1, q0=0, q1=1, halo_=True):
    """semaphore signal. braco(q) = 0 arm hangs down 45 degrees (go) .. 1 level (stop); luzv(q) = 1 red .. 0 green. Arm points to lado * x, face to -y"""
    v = vazio('sema', p); v.scale = (s,) * 3; v.rotation_euler = (0, 0, rot); br = m_('cb', '#F2E8DC', rug=.6); pr = PRETO_(); r_ = m_('sverm', '#E02A26', rug=.4, emi=.25); caixa('sb', (.7, .7, .5), (0, 0, .05), m_('cimento', '#C8BEB8', rug=.9), pai=v, bis=.04)
    [tubo('sp', [(a * .20, b * .16, .2), (a * .085, b * .07, h)], .034, br, 8, v) for a in (-1, 1) for b in (-1, 1)]; n = 11
    for i in range(n): z0, z1 = .2 + (h - .2) * i / n, .2 + (h - .2) * (i + 1) / n; k0, k1 = 1 - .575 * i / n, 1 - .575 * (i + 1) / n; [tubo('sx', [(a * .20 * k0, b * .16 * k0, z0), (-a * .20 * k1, b * .16 * k1, z1)], .015, br, 6, v) for a in (-1, 1) for b in (-1, 1)]; [tubo('sx', [(b * .20 * k0, a * .16 * k0, z0), (b * .20 * k1, -a * .16 * k1, z1)], .015, br, 6, v) for a in (-1, 1) for b in (-1, 1)]
    torno('st', [(.13, 0), (.16, .04), (.05, .14), (.05, .22), (.09, .30), (.04, .40), (.001, .58)], (0, 0, h), m_('sverm2', '#E02A26', rug=.4), n=22, pai=v); [tubo('es', [(x, .24, .3), (x, .13, h - .5)], .016, pr, 6, v) for x in (-.14, .14)]; muitos('dgr', (.28, .02, .02), [(0, .24 - .11 * k / 20, .35 + k * .30) for k in range(int((h - .9) / .30))], pr).parent = v
    a = vazio('br', (0, -.16, h - .32), v); caixa('ba', (1.75, .05, .34), (lado * 1.02, 0, 0), r_, pai=a, bis=.02); caixa('bb', (.20, .06, .345), (lado * 1.52, 0, 0), m_('sbranco', '#FFF8EC', rug=.4, emi=.25), pai=a, bis=0); cil('bp', .10, .12, (0, 0, 0), pr, (R90, 0, 0), 20, pai=a)
    for k, (z, cor) in enumerate(((-.02, '#FF2A22'), (-.30, '#3AF07A'))): cil('vz', .125, .05, (-lado * .27, 0, z), pr, (R90, 0, 0), 24, pai=a)
    tomba(a, lambda q: ((0, -.16, h - .32), (0, lado * .85 * (1 - braco(q)), 0)), q0, q1)
    caixa('lc', (.24, .2, .28), (-lado * .27, -.03, h - .34), pr, pai=v, bis=.03); m = bpy.data.materials.new('dc_sinal'); m.use_nodes = True; m['ref'] = 1; m['neb'] = 1; b = m.node_tree.nodes['Principled BSDF']; V, G = np.array(cor4('#FF2A22')), np.array(cor4('#2AF07A')); cil('ll', .115, .05, (-lado * .27, -.22, h - .34), m, (R90, 0, 0), 28, pai=v)
    def pinta(q): u = float(luzv(q)); c = tuple(G + (V - G) * u); b.inputs['Base Color'].default_value = c; b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = 7.
    PC3.EXTRA.append(pinta); L_ = luz(tuple(np.array(p) + [-lado * .27 * s, -.8, (h - .34) * s]), 40, '#FF4A3A', .2); PC3.EXTRA.append(lambda q: (setattr(L_.data, 'color', tuple((G + (V - G) * float(luzv(q)))[:3])), setattr(L_.data, 'energy', 60 * (.35 + .65 * float(luzv(q)))))); return v
def alavancas(p, puxa, q0, q1, rot=0., n=6, ativa=2):
    """iron lever frame of a signal box: coloured levers with brass grips. puxa(q) = 0 pulled towards us .. 1 pushed back (signal at stop); lever `ativa` moves"""
    v = vazio('alav', p); v.rotation_euler = (0, 0, rot); v.scale = (1, 1, .84); fr = FERRO(); vd = m_('col1', '#2E7A6E', rug=.4); w = .30 * n; caixa('bs', (w + .4, .95, .16), (0, 0, .08), vd, pai=v, bis=.03); [caixa('ld', (.12, .80, .52), (s * (w / 2 + .10), 0, .38), vd, pai=v, bis=.05) for s in (-1, 1)]; CO = ('#E8443A', '#FFCB1F', '#E8443A', '#3E8AC8', '#F2EDE2', '#3AA86A'); L_ = []
    a = np.linspace(-.62, .62, 15)
    for i in range(n + 1): x = (i - n / 2) * .30; malha('qd', [(x + dx, .56 * math.sin(t), .16 + rr * math.cos(t)) for dx in (-.02, .02) for rr in (.44, .52) for t in a], [(k, k + 1, 15 + k + 1, 15 + k) for k in range(14)] + [(30 + k + 1, 30 + k, 45 + k, 45 + k + 1) for k in range(14)] + [(15 + k, 15 + k + 1, 45 + k + 1, 45 + k) for k in range(14)], fr, pai=v)
    for i in range(n):
        x = (i - (n - 1) / 2) * .30; e = vazio('lv', (x, 0, .16), v); caixa('l1', (.055, .075, 1.0), (0, 0, .52), m_('lev' + CO[i % 6], CO[i % 6], rug=.35), pai=e, bis=.015); cil('l2', .036, .34, (0, 0, 1.16), ACO_(), n=18, pai=e, bis=.012); esfera('l3', .048, (0, 0, 1.35), ACO_(), e, 16); caixa('l4', (.03, .03, .34), (0, -.075, .98), LATAO_(), (.10, 0, 0), pai=e, bis=.006); caixa('l5', (.10, .02, .10), (0, -.055, .62), m_('cartb', '#FFF2D0', rug=.6), pai=e, bis=.01)
        if i == ativa: tomba(e, lambda q, x=x: ((x, 0, .16), (-ALA + 2 * ALA * puxa(q), 0, 0)), q0, q1)
        else: e.rotation_euler = (-ALA if i % 2 else ALA, 0, 0)
    return v
def poste_t(p, h=5.6):
    v = vazio('ptl', p); w = mtex('dc_pau', 'dormente', (1, 1), alt='dormente_alt', rug=.9, tinta='#B08A7A', cor_mul=1.1); cil('pp', .11, h, (0, 0, h / 2), w, r2=.08, n=14, pai=v); [caixa('br', (1.5, .09, .10), (0, -.07, h - .35 - .45 * i), w, pai=v, bis=.01) for i in range(2)]; [cil('is', .045, .12, (x, -.07, h - .24 - .45 * i), m_('louca', '#E8F4F4', rug=.2, esp=.8), n=12, pai=v) for x in (-.65, -.3, .3, .65) for i in range(2)]; return v
def linha_t(x=3.9, y0=-60, y1=80, passo=16., h=5.6, z=-.62):
    Y = np.arange(y0, y1, passo); [poste_t((x, y, z), h) for y in Y]; [fio((x + dx, a - .07, z + h - .18 - .45 * i), (x + dx, b - .07, z + h - .18 - .45 * i), .35, .010) for a, b in zip(Y, Y[1:]) for dx in (-.65, .3) for i in range(2)]
# ---------------------------------------------------------------- sleeping coach (side wall with two columns of three berths and a window between them; lens looks towards +y... wall is at y = 0)
BX = 1.32; BZ = (.72, 1.92, 3.12); BL = 1.86
def leito_v(q0, q1, luzf=lambda q: 0.):
    """inside of a sleeper coach, cut open: berths with sheets, ladder, window with bars and curtain, fan, luggage, blue night lamp. luzf(q) = lantern light behind the window"""
    ambiente(lambda q: 0., noite=('#7E90E8', '#4A4A90', .62)); pa = m_('int_par', '#A8C4C0', rug=.6); pb = m_('int_bar', '#D8C8A0', rug=.6); az = m_('couro_a', '#2E5A9A', rug=.45, esp=.5); al = ACO_(); W = 2.75
    caixa('chao', (2 * W + 2, 5, .1), (0, -1.6, -.05), m_('int_chao', '#5A6A86', rug=.55), bis=0); caixa('fd1', (W - .52, .1, 4.4), (-(W + .52) / 2, .5, 2.2), pa, bis=0); caixa('fd2', (W - .52, .1, 4.4), ((W + .52) / 2, .5, 2.2), pa, bis=0); caixa('fd3', (1.06, .1, 1.72), (0, .5, .86), pa, bis=0); caixa('fd4', (1.06, .1, 1.40), (0, .5, 3.72), pa, bis=0); caixa('teto', (2 * W + 2, 4, .1), (0, -1.0, 4.45), pb, bis=0); [caixa('lt', (.12, 1.3, 4.4), (s * (W + .02), -.1, 2.2), pb, bis=.02) for s in (-1, 1)]; [caixa('dv', (.07, 1.05, 4.4), (s * .50, -.0, 2.2), pb, bis=.02) for s in (-1, 1)]
    C = (('#E8664A', '#5AA8A0', '#E8B84A'), ('#8A6AC8', '#D85A8A', '#5A8AD8'))
    for j, s in enumerate((-1, 1)):
        for i, z in enumerate(BZ):
            x = s * (.56 + BL / 2 + .12); caixa('bs', (BL + .22, .92, .07), (x, -.02, z - .10), al, bis=.02); almof('bc', (BL + .16, .88, .13), (x, -.02, z), az, .045); almof('lz', (BL + .10, .84, .03), (x, -.02, z + .075), m_('lencol', '#F2F0F4', rug=.9), .012); almof('tr', (.44, .60, .15), (x - s * (BL / 2 - .20), -.02, z + .15), m_('fronha', '#FFFFFF', rug=.9), .07); [tubo('cr', [(x + dx, -.47, z + .02), (x + dx, -.60, z + .55 if i < 2 else z + .80)], .013, al, 6) for dx in (-.55, .55)]
            corpo_d((x, -.05, z + .09), -s, C[j][i], i * 3 + j, q0, q1)
    # window with the night behind it
    [caixa('jm', d, p, al, bis=.015) for d, p in (((1.06, .16, .08), (0, .44, 1.72)), ((1.06, .16, .08), (0, .44, 3.02)), ((.08, .16, 1.3), (-.49, .44, 2.37)), ((.08, .16, 1.3), (.49, .44, 2.37)))]; [caixa('jb', (1.0, .025, .025), (0, .46, z), al, bis=0) for z in (1.98, 2.24, 2.50, 2.76)]; noi = emis('noite_f', '#8FA2D0', lambda q: .50 + .30 * luzf(q), '#7E90BE'); malha('nf', [(-6, 3.4, -1), (6, 3.4, -1), (6, 3.4, 6), (-6, 3.4, 6)], [(0, 1, 2, 3)], noi); luz_v((.0, 1.1, 2.3), lambda q: 26 * luzf(q), '#FFB45A', .2); luz_v((.0, -.1, 2.3), lambda q: 11 * luzf(q), '#FFB45A', .3)
    esfera('ln', (.13, .13, .05), (0, -.1, 4.37), m_('lampn', '#7AA0FF', emi=3.), None, 20); luz((0, -.6, 3.9), 34, '#8AA6FF', .4); luz((0, -3.2, 2.0), 60, '#A8B8FF', 1.0); f = vazio('vent', (.6, -1.0, 4.26)); [torno('vg', [(rr, -.008), (rr + .012, 0), (rr, .008), (rr - .012, 0), (rr, -.008)], (0, 0, -.05 * k), al, n=36, pai=f) for rr in (.10, .20, .29) for k in (0, 1)]; h = vazio('hel', (0, 0, -.025), f); [caixa('pa', (.22, .09, .008), (.13 * math.cos(a), .13 * math.sin(a), 0), PRETO_(), (.3, 0, a), pai=h, bis=0) for a in (0, 2.09, 4.19)]; chaves(h, 'rotation_euler', [(q0, (0, 0, 0)), (q1, (0, 0, (q1 - q0) * .7))])
    mala3((-1.6, -.05, 0), (.8, .5, .38), '#C8563A', .05); mala3((1.5, -.05, 0), (.9, .5, .36), '#3E8A7A', -.06); [caixa('ch1', (.26, .10, .07), (x, -.72, .035), m_('chin' + c, c, rug=.7), (0, 0, a), bis=.03) for x, a, c in ((-.25, .4, '#E8443A'), (-.02, .2, '#E8443A'), (.35, -.5, '#3E7AC8'), (.60, -.3, '#3E7AC8'))]
def corpo_d(p, lado, cor, seed, q0, q1):
    """body asleep under a blanket, breathing; head end at -lado side of the berth... lado = direction from head to feet"""
    n, k = 26, 13; T = np.linspace(0, 1, n); A = np.linspace(0, math.pi, k); V = []; r = rg(seed)
    for t in T: w = .27 + .05 * math.sin(t * 5 + seed); h = np.interp(t, [0, .12, .35, .55, .72, .9, .97, 1.], [.16, .38, .42, .36, .40, .25, .40, .08]) + .012 * math.sin(t * 23 + seed); V += [(lado * (-.42 + 1.30 * t), -w * math.cos(a), h * math.sin(a) ** .8 + .006 * math.sin(a * 9 + t * 14)) for a in A]
    I = np.arange(n * k).reshape(n, k); o = malha('corpo', V, np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4), mtex('dc_mt' + cor, 'lona', (1.2, 1.2), alt='lona', rug=.95, tinta=cor, cor_mul=1.5), liso=True); o.location = p; chaves(o, 'scale', [(q, (1, 1, 1 + .055 * math.sin(q * .09 + seed))) for q in range(q0 - 2, q1 + 3, 2)]); [caixa('fxm', (.05, .52, .012), (p[0] + lado * x, p[1], p[2] + .245), m_('fxm', '#FFF0D0', rug=.9), bis=0) for x in ()]; return o
