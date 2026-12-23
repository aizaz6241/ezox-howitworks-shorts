# pecas3d.py : reusable 3D pieces: lake with whirlpool, bluff, oil rig, barges, boats, cutaway of the ground, salt mine, waterfall
from kit import *
import paisagem as L, natureza as N, joias as JO, verde as VD, industria as IN, plano, mov
from refina import chao4
def rg(s): return np.random.default_rng(s)
VERDE = ('#5E8E3E', '#7AAA4C', '#4A7434', '#9CC05E')
GRAMA = ('#4C6A2E', '#6C8E3E', '#8FAE52', '#BCCB78'); LAMA = ('#5E4630', '#7E6244', '#9C7E58', '#B89C74')
def ceu(giro=20, forca=.66, chao='#8E9A5E'): mundo('ceu4_dia', amb='#8FB4F4', forca=forca, rot=giro, chao=chao); sol(plano.SOL, 4.5, '#FFE8C2')
def longe(z=-3):
    for d, h, c, s in ((1500, 90, '#7E9CC4', 3), (900, 46, '#6A92A8', 9)): L.serra(c, d, h, -80, 80, s, z=z)
class No:
    """small node helper"""
    def __init__(s, nome): s.m = bpy.data.materials.new(nome); s.m.use_nodes = True; s.m['ref'] = 1; s.n = s.m.node_tree.nodes; s.l = s.m.node_tree.links; s.b = s.n['Principled BSDF']; s.tc = s.n.new('ShaderNodeTexCoord')
    def li(s, a, i): s.l.new(a, i) if hasattr(a, 'node') else setattr(i, 'default_value', a)
    def ma(s, op, a, b=0., c=None):
        x = s.n.new('ShaderNodeMath'); x.operation = op; s.li(a, x.inputs[0]); s.li(b, x.inputs[1]); (s.li(c, x.inputs[2]) if c is not None else None); return x.outputs[0]
    def fx(s, v, a, b, c=0., d=1.): x = s.n.new('ShaderNodeMapRange'); x.interpolation_type = 'SMOOTHSTEP'; s.li(v, x.inputs[0]); [setattr(x.inputs[i + 1], 'default_value', q) for i, q in enumerate((a, b, c, d))]; return x.outputs[0]
    def mi(s, f, a, b): x = s.n.new('ShaderNodeMix'); x.data_type = 'RGBA'; s.li(f, x.inputs[0]); s.li(a if hasattr(a, 'node') else cor4(a), x.inputs[6]); s.li(b if hasattr(b, 'node') else cor4(b), x.inputs[7]); return x.outputs[2]
    def vec(s, x, y, z): c = s.n.new('ShaderNodeCombineXYZ'); [s.li(v, c.inputs[i]) for i, v in enumerate((x, y, z))]; return c.outputs[0]
    def ru(s, v, e=1., det=4., rug=.55, dist=0.):
        x = s.n.new('ShaderNodeTexNoise'); mp = s.n.new('ShaderNodeMapping'); s.l.new(v, mp.inputs[0]); mp.inputs['Scale'].default_value = e if isinstance(e, tuple) else (e,) * 3; s.mp = mp; s.l.new(mp.outputs[0], x.inputs['Vector']); x.inputs['Scale'].default_value = 1; x.inputs['Detail'].default_value = det; x.inputs['Roughness'].default_value = rug; x.inputs['Distortion'].default_value = dist; return x.outputs[0]
    def sep(s, v): x = s.n.new('ShaderNodeSeparateXYZ'); s.l.new(v, x.inputs[0]); return x.outputs
    def relevo(s, h, f=.5, d=.1): bp = s.n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = f; bp.inputs['Distance'].default_value = d; s.l.new(h, bp.inputs['Height']); s.l.new(bp.outputs[0], s.b.inputs['Normal'])
    def fim(s, c, rug=.25, esp=.5, neb=None):
        if neb: c, em = nebl(s.m, c, neb); s.l.new(em[0], s.b.inputs['Emission Color']); s.l.new(em[1], s.b.inputs['Emission Strength'])
        s.l.new(c, s.b.inputs['Base Color']); s.li(rug, s.b.inputs['Roughness']); s.b.inputs['Specular IOR Level'].default_value = esp; return s.m
def mat_lago(nome='lago_m', r0=7.5, forca=1.):
    """calm teal water; around the hole, spiral foam arms that turn with the object"""
    s = No(nome); X = s.sep(s.tc.outputs['Object']); r = s.ma('SQRT', s.ma('ADD', s.ma('MULTIPLY', X[0], X[0]), s.ma('MULTIPLY', X[1], X[1]))); lr = s.ma('LOGARITHM', s.ma('ADD', r, .3), math.e)
    o1 = s.ru(s.tc.outputs['Object'], .10, 4, .6); o2 = s.ru(s.tc.outputs['Object'], (.9, 1.5, 1), 4, .6); c = s.mi(s.fx(o1, .36, .66), '#17688C', '#38A6BC'); c = s.mi(s.fx(o2, .62, .76, 0, .55), c, '#CBEDEE'); alt = o2
    if forca:
        a = s.ma('ADD', s.ma('ARCTAN2', X[1], X[0]), s.ma('MULTIPLY', lr, 2.6)); u = s.vec(s.ma('MULTIPLY', s.ma('COSINE', a), 3.2), s.ma('MULTIPLY', s.ma('SINE', a), 3.2), s.ma('MULTIPLY', lr, .55)); n1 = s.ru(u, 1.35, 5, .62, .3); n2 = s.ru(u, 4.2, 4, .6)
        perto = s.fx(r, r0 * 4.2, r0 * 1.1); esp = s.ma('MULTIPLY', s.fx(s.ma('ADD', s.ma('MULTIPLY', n1, .72), s.ma('MULTIPLY', n2, .28)), .47, .60), perto); base = s.mi(s.ma('MULTIPLY', perto, .85), c, '#1E7C98'); base = s.mi(s.fx(r, r0 * 1.0, r0 * .28), base, '#0B3448'); c = s.mi(s.ma('MULTIPLY', esp, forca), base, '#F4FBFA'); c = s.mi(s.fx(r, r0 * .42, r0 * .16), c, '#04141E'); alt = s.ma('ADD', o2, s.ma('MULTIPLY', n1, 1.4))
    s.relevo(alt, .5, .14); return s.fim(c, .20, .5, ('#BFDCF0', 110, 900, .72))
def lago(p, D=0., r0=7.5, forca=0., gira=0., q0=0, q1=100, raio=900., fundo=None):
    """polar water sheet. D = depth of the funnel, gira = radians per frame, fundo(q) = 0..1 how open the funnel is"""
    ns = 144; R = np.r_[0, np.geomspace(.5, raio, 88)]; a = np.linspace(0, 2 * np.pi, ns, endpoint=False); X = np.outer(R, np.cos(a)); Y = np.outer(R, np.sin(a)); Z = np.zeros_like(X); V = np.c_[X.ravel(), Y.ravel(), Z.ravel()]; I = np.arange(len(R) * ns).reshape(len(R), ns); J = np.roll(I, -1, 1); F = np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4)
    zf = np.array([mov.funil(x, D, r0) for x in R]) if D else np.zeros(len(R)); Vf = V.copy(); Vf[:, 2] = np.repeat(zf, ns) + (np.where(np.repeat(R, ns) < r0 * 3, .16 * np.sin(np.tile(a, len(R)) * 5 + np.log(np.repeat(R, ns) + .3) * 13), 0) if D else 0)
    o = malha('lago', V if fundo else Vf, F, mat_lago('lago_m%d' % int(D * 10 + forca * 100), r0, forca), liso=True); o.location = p
    if fundo: o.shape_key_add(name='b'); k = o.shape_key_add(name='f'); k.data.foreach_set('co', Vf.astype(np.float32).ravel()); [(setattr(k, 'value', fundo(q)), k.keyframe_insert('value', frame=q)) for q in range(q0 - 1, q1 + 2)]; reta(o.data.shape_keys)
    if gira: chaves(o, 'rotation_euler', [(q0 - 2, (0, 0, gira * -2)), (q1 + 2, (0, 0, gira * (q1 - q0 + 2)))])
    return o
def terreno(fz, area=(-260, 260, -40, 420), n=(150, 190), foco=(0, 4), cores=GRAMA, corte=None):
    """ground from a height function; steep faces become mud"""
    def eixo(a, b, c, k): u = np.linspace(-1, 1, k); return np.where(u < 0, c - np.abs(u) ** 2.4 * (c - a), c + np.abs(u) ** 2.4 * (b - c))
    X, Y = np.meshgrid(eixo(area[0], area[1], foco[0], n[0]), eixo(area[2], area[3], foco[1], n[1])); Z = fz(X, Y); V = np.c_[X.ravel(), Y.ravel(), Z.ravel()]; I = np.arange(X.size).reshape(X.shape); F = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); P = V[F]; nz = np.cross(P[:, 1] - P[:, 0], P[:, 3] - P[:, 0]); nz = np.abs(nz[:, 2]) / (np.linalg.norm(nz, axis=1) + 1e-9)
    neb = ('#CFE2F2', 80, 800, .7); return malha('chao', V, F, None, V[F.ravel()][:, :2] + V[F.ravel()][:, 2:3] * .7, liso=True, mi=(nz < .80).astype(int), mats=[chao4('grama', cores, 1., cascalho=.6, racha=.1, neb=neb), chao4('lama', LAMA, 1., cascalho=.8, racha=.25, neb=neb)])
def barranco(X, Y):
    """bluff where people stand (z = 0) over a wide lake (LAGO)"""
    b = 1.55 + .35 * np.sin(X * .9 + 1) + .18 * np.sin(X * 2.7) + .012 * X ** 2; t = np.clip((Y - b) / 1.6, 0, 1); z = (getattr(plano, 'LAGO', -8.) - 3.) * t ** .8; r = np.hypot(X, Y - getattr(plano, 'VT', (0., 34.))[1]); far = np.clip((r - 125 - 9 * np.sin(np.arctan2(Y, X) * 7)) / 14, 0, 1); lado = np.where(Y > 6, far, 0); return z + lado * 6.2 - (r < 70) * (Y > 6) * 30. + (np.abs(X) > 14) * (t < .5) * .5 * np.sin(X * .3)
def mata(raio, n, zb, seed=1, a0=.15, a1=np.pi - .15, c=None, t=(3., 6.5)):
    """far tree line"""
    r = rg(seed); c = c or getattr(plano, 'VT', (0., 34.)); a = r.uniform(a0, a1, n); d = raio + r.uniform(0, 26, n); return pedras('mata', np.c_[c[0] + np.cos(a) * d, c[1] + np.sin(a) * d, np.full(n, zb)], r.uniform(*t, n), seed, 2, pal=['#4E7A3E', '#5E8C48', '#436A38', '#74A054'], ach=(.75, 1.1), irr=(.5, .3))
def tufos(area, n, seed, h=(.10, .24), pal=VERDE): r = rg(seed); return VD.capim(np.c_[r.uniform(area[0], area[1], n), r.uniform(area[2], area[3], n), np.zeros(n)], r.uniform(*h, n), seed, pal, (8, 14))
def seixos(area, n, seed=3, pal=('#8E8A84', '#B4ACA0', '#6E6A6E', '#C8BCA4')): r = rg(seed); pedras('seixos', np.c_[r.uniform(area[0], area[1], n), r.uniform(area[2], area[3], n), np.zeros(n) - .008], r.uniform(.012, .05, n), seed, 1, pal=list(pal))
def casco(nome, comp, larg, alt, m, pai, oco=False, proa=.55, m2=None):
    """boat hull along +x; oco = open rowboat"""
    u = np.linspace(-1, 1, 23); W = larg / 2 * np.clip(1 - np.abs(np.where(u > 0, u, u * .82)) ** 2.8, .03, 1); top = alt * (1 + proa * np.clip(u, 0, 1) ** 2.2 + .15 * np.clip(-u, 0, 1) ** 2); X = u * comp / 2; pf = [(1., 1.), (1.0, .72), (.86, .25), (.45, 0.)]
    if oco: pf = [(.84, .97), (.70, .30), (.0, .12), (.0, .0), (.45, .0), (.88, .25), (1.0, .72), (1., 1.)]
    V = []; k = len(pf) * 2; S = [(a, b, 1) for a, b in pf] + [(a, b, -1) for a, b in pf[::-1]]
    for x, w, t in zip(X, W, top): V += [(x, s * w * a, t * b) for a, b, s in S]
    F = []; mi = []
    for j in range(len(X) - 1):
        for i in range(k): F.append((j * k + i, (j + 1) * k + i, (j + 1) * k + (i + 1) % k, j * k + (i + 1) % k)); mi.append(1 if m2 and i in ((0, k - 2) if not oco else (6, k - 8)) else 0)
    return malha(nome, V, np.array(F), None, mats=[m, m2 or m], mi=mi, pai=pai)
def bote(p=(0, 0, 0), rot=0., pai=None, cor='#F0B878'):
    v = vazio('bote', p, pai); v.rotation_euler = (0, 0, rot); m = mtex('bote_m' + cor, 'tabuado9', (.9, .9), alt='tabuado9_alt', fb=.4, rug=.6, tinta=cor, cor_mul=2.6); casco('bote', 3.1, 1.15, .52, m, v, True, .45); [caixa('banco', (.26, .92, .05), (x, 0, .34), m, pai=v, eixo=1) for x in (-.75, .55)]; [tubo('borda', [(x * 1.55, s * .575 * max(0, 1 - abs(x if x > 0 else x * .82) ** 2.8), .52 * (1 + .45 * max(x, 0) ** 2.2)) for x in np.linspace(-1, .985, 20)], .030, mat('borda', '#7A3E24', rug=.6), 8, v) for s in (-1, 1)]; return v
CORB = ('#B8452E', '#3E6EA8', '#C8892E', '#4E8E6A', '#8A4A6A')
def barcaca(i=0, p=(0, 0, 0), s=1.):
    v = vazio('barca', p); v.scale = (s,) * 3; r = rg(i + 40); c = CORB[i % 5]; m = mat('barca' + c, c, rug=.6, esp=.4); m2 = mat('conves', '#5E5A60', rug=.8); br = mat('brancob', '#F0EADC', rug=.7)
    P = [(-3.6, .15), (-3.1, -.55), (3.1, -.55), (3.6, .15), (3.6, .62), (-3.6, .62)]; V = [(x, y, z) for y in (-1.35, 1.35) for x, z in P]; n = len(P); malha('casco_b', V, [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(k, n + k, n + (k + 1) % n, (k + 1) % n) for k in range(n)], m, pai=v); caixa('faixa', (7.24, 2.74, .12), (0, 0, .50), br, pai=v, bis=0); caixa('conves', (6.7, 2.3, .06), (0, 0, .64), m2, pai=v, bis=0); [caixa('mur', (6.9, .10, .22), (0, y, .74), m, pai=v, bis=.02) for y in (-1.25, 1.25)]
    if i % 3 == 0: o = pedras('carga', np.c_[r.uniform(-2.6, 2.6, 26), r.uniform(-.8, .8, 26), np.full(26, .62)], r.uniform(.28, .5, 26), i, 1, pal=['#C8A878', '#B08E60', '#D8BC90']); o.parent = v
    elif i % 3 == 1: [caixa('cont', (1.9, 1.7, .95), (x, 0, 1.15), mat('cont%d' % ((i + k) % 5), CORB[(i + k + 1) % 5], rug=.6), pai=v, bis=.03) for k, x in enumerate((-2.1, 0, 2.1))]
    else: [cil('tonel', .42, 1.0, (x, y, 1.15), mat('ton%d' % (k % 2), ('#E8C23E', '#4A8AC8')[k % 2], rug=.5, met=.2), pai=v, n=16) for k, (x, y) in enumerate([(a, b) for a in (-2.2, -1.1, 0, 1.1, 2.2) for b in (-.55, .55)])]
    return v
def rebocador(p=(0, 0, 0), s=1., rot=0.):
    v = vazio('reb', p); v.scale = (s,) * 3; v.rotation_euler = (0, 0, rot); m = mat('reb', '#C8302E', rug=.5, esp=.5); br = mat('brancob', '#F0EADC', rug=.7); casco('casco_r', 5.6, 2.1, 1.15, m, v, False, .5, br); caixa('conv', (4.0, 1.7, .08), (-.4, 0, 1.12), mat('madr', '#A8743E', rug=.7), pai=v, bis=0); caixa('cab', (1.7, 1.25, 1.15), (.35, 0, 1.75), br, pai=v, bis=.05); caixa('jan', (1.74, 1.0, .36), (.35, 0, 1.98), mat('janr', '#2A4A66', rug=.15, esp=.8), pai=v, bis=0); caixa('jan2', (1.4, 1.29, .36), (.35, 0, 1.98), mat('janr', '#2A4A66', rug=.15, esp=.8), pai=v, bis=0); caixa('teto', (1.95, 1.45, .10), (.35, 0, 2.38), m, pai=v, bis=.03); cil('cham', .24, 1.1, (-.95, 0, 1.75), mat('chamr', '#E8B23E', rug=.5), pai=v); cil('cham2', .25, .22, (-.95, 0, 2.25), mat('pretor', '#23222C', rug=.6), pai=v); [torno('pneu', [(.17, -.07), (.27, -.07), (.27, .07), (.17, .07), (.17, -.07)], (x, y, .72), mat('pretor', '#23222C', rug=.8), (math.pi / 2, 0, 0), 18, pai=v) for x in (-1.4, -.2, 1.0) for y in (-1.06, 1.06)]; return v
def trelica(p, h, w0, w1, m, m2, niveis=7, r=.10, pai=None):
    v = pai or vazio('torre', p); w = lambda z: w0 + (w1 - w0) * z / h; C = ((-1, -1), (1, -1), (1, 1), (-1, 1)); o = np.array(p if pai else (0, 0, 0), float)
    for a, b in C: tubo('pe', [o + [a * w0, b * w0, 0], o + [a * w1, b * w1, h]], r, m, 8, v)
    for k in range(niveis):
        z0, z1 = h * k / niveis, h * (k + 1) / niveis
        for i in range(4): a, b = C[i], C[(i + 1) % 4]; tubo('x', [o + [a[0] * w(z0), a[1] * w(z0), z0], o + [b[0] * w(z1), b[1] * w(z1), z1]], r * .5, m2, 6, v); tubo('x', [o + [b[0] * w(z0), b[1] * w(z0), z0], o + [a[0] * w(z1), a[1] * w(z1), z1]], r * .5, m2, 6, v); tubo('h', [o + [a[0] * w(z1), a[1] * w(z1), z1], o + [b[0] * w(z1), b[1] * w(z1), z1]], r * .6, m, 6, v)
    return v
def sonda(p=(0, 0, 0), s=1., pernas=4.):
    """oil rig: deck on legs, cabin, red and white derrick. Origin at the water line"""
    v = vazio('sonda', p); v.scale = (s,) * 3; vm = mat('verm_s', '#D8402E', rug=.5, esp=.5); br = mat('branco_s', '#F2EEE4', rug=.6); am = mat('amar_s', '#F0B42E', rug=.5); cz = mat('cinza_s', '#5E6676', rug=.6, met=.3)
    [cil('perna', .32, pernas + 2.2, (x, y, .9 - pernas / 2 + .1), am, pai=v, n=14) for x in (-3., 3.) for y in (-3., 3.)]; caixa('deck', (8., 8., .55), (0, 0, 2.2), cz, pai=v, bis=.04); caixa('deckf', (8.1, 8.1, .22), (0, 0, 2.42), am, pai=v, bis=.02); caixa('cabine', (2.4, 2.0, 1.8), (-2.4, 1.6, 3.4), br, pai=v, bis=.05); caixa('cabj', (2.44, 1.4, .5), (-2.4, 1.6, 3.7), mat('janr', '#2A4A66', rug=.15, esp=.8), pai=v, bis=0); caixa('maq', (1.8, 2.2, 1.2), (2.7, 1.8, 3.1), mat('azul_s', '#3E76B8', rug=.5), pai=v, bis=.05)
    [tubo('guarda', [(a * 3.95, b * 3.95, z), (c * 3.95, d * 3.95, z)], .045, am, 6, v) for z in (2.95, 3.35) for a, b, c, d in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1))]; w = vazio('tw', (0, 0, 2.5), v); trelica((0, 0, 0), 12.5, 1.7, .45, vm, br, 7, .13, w); caixa('coroa', (1.3, 1.3, .35), (0, 0, 12.7), am, pai=w, bis=.03); cil('mastrob', .05, 1.8, (0, 0, 13.7), br, pai=w, n=8); cil('luzv', .16, .24, (0, 0, 14.6), mat('luzv', '#FF4A3A', emi=2.), pai=w, n=12); cil('tubo_s', .12, 14., (0, 0, 5.), cz, pai=w, n=10); caixa('bloco', (.55, .55, .8), (0, 0, 7.6), am, pai=w, bis=.05); return v
def placa(p, l, h, rot=0., poste=1.2, s=1.):
    """wooden sign board, text goes on it in 2D"""
    m = mtex('lapide', 'tabuado9', (.9, .9), alt='tabuado9_alt', fb=.6, rug=.9, tinta='#E8C898', cor_mul=1.8); m2 = mtex('pau_l', 'dormente', (1, 1), alt='dormente_alt', rug=.9, tinta='#B8865A', cor_mul=1.2); v = vazio('placa', p); v.rotation_euler = (0, 0, rot); [caixa('pau', (.12, .10, poste + h), (x, .09, (poste + h) / 2 - .1), m2, pai=v) for x in (-l * .36, l * .36)]; caixa('placa', (l, .08, h), (0, 0, poste + h / 2), m, eixo=0, bis=.02, pai=v); [caixa('mold', (l + .10, .11, .07), (0, 0, z), m2, bis=.012, pai=v) for z in (poste, poste + h)]; return v
def sal(nome='sal', cores=('#C9C2CE', '#E9E4EC', '#FFFFFF'), esc=1.):
    s = No(nome); v = s.tc.outputs['Object']; a = s.ru(v, .55 * esc, 5, .6, .6); b = s.ru(v, (1.2 * esc, 1.2 * esc, 5. * esc), 5, .65); d = s.ru(v, 9. * esc, 4, .7); c = s.mi(s.fx(a, .35, .65), cores[0], cores[1]); c = s.mi(s.fx(b, .52, .70, 0, .8), c, cores[2]); c = s.mi(s.fx(b, .42, .34, 0, .45), c, '#A79AAE'); s.relevo(s.ma('ADD', s.ma('MULTIPLY', b, 1.), s.ma('MULTIPLY', d, .35)), .7, .09); return s.fim(c, .42, .55)
def camada(nome, cores, esc=1.):
    s = No(nome); v = s.tc.outputs['Object']; a = s.ru(v, (.25 * esc, .25 * esc, 1.6 * esc), 5, .6, .4); d = s.ru(v, 5. * esc, 5, .7); c = s.mi(s.fx(a, .38, .62), cores[0], cores[1]); c = s.mi(s.fx(d, .55, .72, 0, .8), c, cores[2]); s.relevo(s.ma('ADD', a, s.ma('MULTIPLY', d, .5)), .8, .14); return s.fim(c, .92, .2)
def jorro_mat(nome, vel, q0, q1, esc=(2.6, .5), escuro='#2E8CB4'):
    """falling water: streaks that run down (z) at vel m per frame"""
    s = No(nome); n1 = s.ru(s.tc.outputs['Object'], (esc[0], esc[0], esc[1]), 5, .62, .3); mp = s.mp; n2 = s.ru(s.tc.outputs['Object'], (esc[0] * 3.2, esc[0] * 3.2, esc[1] * 1.6), 4, .6); mp2 = s.mp
    for m_, e in ((mp, esc[1]), (mp2, esc[1] * 1.6)):
        i = m_.inputs['Location']
        for q in (q0 - 2, q1 + 2): i.default_value = (0, 0, vel * e * (q - q0)); i.keyframe_insert('default_value', frame=q)
    reta(s.m.node_tree); c = s.mi(s.fx(n1, .36, .60), escuro, '#8AD2E6'); c = s.mi(s.fx(s.ma('ADD', s.ma('MULTIPLY', n1, .6), s.ma('MULTIPLY', n2, .4)), .48, .60), c, '#FAFEFF'); s.relevo(n1, .6, .1); s.b.inputs['Emission Color'].default_value = cor4('#BFE8F6'); s.b.inputs['Emission Strength'].default_value = .10; return s.fim(c, .3, .5)
def corte(sonda_=True, broca=None, coluna=None, q0=0, q1=1, agua_mina=None, lampadas=True):
    """the ground cut open: lake, mud, clay, salt and the mine with its pillars. z = 0 is the lake surface, the cut face is y = 0"""
    W_ = 46.; ag = mat('agua_corte', '#2E93B8', rug=.10, esp=.6, emi=.10); bg = No('agua_c'); n = bg.ru(bg.tc.outputs['Object'], (.5, .5, 2.), 4); ag = bg.fim(bg.mi(bg.fx(n, .35, .65), '#1F7CA4', '#4CB4CE'), .15, .5); bg.b.inputs['Emission Color'].default_value = cor4('#3EA0C4'); bg.b.inputs['Emission Strength'].default_value = .12
    caixa('agua', (W_, 40, 3.0), (0, 20, -1.5), ag, bis=0); lm = camada('lama_c', ('#5A4230', '#7A5C40', '#9A7A54')); ag2 = camada('argila', ('#A8643E', '#C88452', '#E0A878')); sl = sal(); sl2 = sal('sal2', ('#B4A8BE', '#D6CEDC', '#F4F0F6'))
    r = rg(4); xs = np.linspace(-W_ / 2, W_ / 2, 90); f1 = -3.0 + .16 * np.sin(xs * .8) + .10 * np.sin(xs * 2.3); f2 = -5.6 + .30 * np.sin(xs * .5 + 1) + .12 * np.sin(xs * 1.9); f3 = -9.0 + .45 * np.sin(xs * .35 + 2) + .15 * np.sin(xs * 1.4)
    def faixa(nome, a, b, m, y=0.): V = [(x, y, z) for x, z in zip(xs, a)] + [(x, y, z) for x, z in zip(xs, b)] + [(x, y + 40, z) for x, z in zip(xs, a)]; k = len(xs); malha(nome, V, [(i + k, i + 1 + k, i + 1, i) for i in range(k - 1)] + [(i, i + 1, 2 * k + i + 1, 2 * k + i) for i in range(k - 1)], m)
    faixa('lama', f1, f2, lm); faixa('argila', f2, f3, ag2, -.02); zt, zp = -14.0, -20.0; faixa('sal_t', f3, np.full(len(xs), zt), sl, -.04); caixa('sal_p', (W_, 14, 8), (0, 6.96, zp - 4), sl, bis=0); caixa('sal_f', (W_, .5, 7), (0, 7.2, -17), sl2, bis=0); caixa('sal_te', (W_, 7.6, .4), (0, 3.8, zt + .2), sl2, bis=0)
    P = []
    for i, x in enumerate((-15.5, -9.2, 6.3, 12.6, -4.6)):
        for y in (.9, 5.2):
            if x == -4.6 and y < 2: continue
            o = caixa('pilar', (2.0, 1.9, 6.2), (x, y, -17), sl, bis=.12); P.append(o)
    [tubo('trilho', [(-22, y, zp + .05), (22, y, zp + .05)], .05, mat('trilho', '#6A6470', rug=.4, met=.7), 6) for y in (2.6, 3.4)]; [caixa('dorm', (.22, 1.3, .08), (x, 3., zp + .03), mat('dorm', '#6A4630', rug=.9), bis=0) for x in np.arange(-20, 20, .9)]
    if lampadas:
        for x in (-12.4, -2.2, 3.0, 9.4): cil('lamp', .16, .22, (x, 1.8, zt - .45), mat('lampm', '#FFE2A0', emi=6.), n=14); luz((x, 1.6, zt - 1.3), 85, '#FFD9A6', .3)
        luz((0, -5, -16), 120, '#FFEBD2', 1.5)
    for x in (-6.9, 9.6): vagao((x, 3., zp + .1))
    if sonda_: sonda((0, 3.2, 0), .82, 4.5)
    aco = mat('aco_br', '#7A8296', rug=.3, met=.8, esp=.7)
    if broca:
        v = vazio('broca'); chaves(v, 'location', [(q, (0, -.22, broca(q))) for q in range(q0 - 2, q1 + 3)]); cil('haste', .16, 40, (0, 0, 20.5), aco, pai=v, n=14); torno('bit', [(.001, -.55), (.22, -.40), (.34, -.12), (.34, .16), (.20, .42), (.16, .55)], (0, 0, 0), mat('bit', '#E8A83A', rug=.3, met=.6, esp=.7), n=12, pai=v); [caixa('dente', (.10, .10, .14), (.29 * math.cos(a), .29 * math.sin(a), -.24), aco, (0, .3, a), pai=v, bis=0) for a in np.linspace(0, 6.28, 7)[:-1]]
    return P
def vagao(p, s=1., cheio=True):
    v = vazio('vag', p); v.scale = (s,) * 3; m = mat('vagao', '#C85A2E', rug=.6, esp=.4); a = mat('vagao2', '#4A4652', rug=.5, met=.5); P = [(-.62, .30), (-.80, 1.0), (.80, 1.0), (.62, .30)]; V = [(x, y * (1 if z > .5 else .8), z) for y in (-.5, .5) for x, z in P]; malha('cacamba', V, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 3, 7, 4), (0, 4, 5, 1), (3, 2, 6, 7)], m, pai=v); [tubo('bo', [(-.8, y, 1.), (.8, y, 1.)], .04, a, 6, v) for y in (-.5, .5)]; [cil('rodav', .17, .10, (x, y, .17), a, (math.pi / 2, 0, 0), 16, pai=v) for x in (-.42, .42) for y in (-.42, .42)]
    if cheio: r = rg(7); o = pedras('salv', np.c_[r.uniform(-.6, .6, 30), r.uniform(-.32, .32, 30), np.full(30, .88)], r.uniform(.12, .24, 30), 7, 1, pal=['#FFFFFF', '#E6E0EA', '#D2CAD8']); o.parent = v
    return v
def navio(p, rot=0., s=1., seed=0):
    """three-masted warship: black hull, cream gun band, sails, red ensign"""
    v = vazio('navio', p); v.scale = (s,) * 3; v.rotation_euler = (0, 0, rot); pr = mat('casco', '#23222C', rug=.55, esp=.4); cr = mat('faixa_n', '#F0DDB0', rug=.6); md = mat('mastro', '#8A5A34', rug=.7); ve = mat('vela', '#FBF3DE', rug=.9, emi=.10); vm = mat('ensign', '#D8262F', rug=.8, emi=.1)
    u = np.linspace(-1, 1, 25); W = 1.25 * np.clip(1 - np.abs(u) ** 3.2, .04, 1); top = 1.9 + .55 * np.abs(u) ** 2.2; X = u * 5.2; perf = [(1., 1.), (1.04, .74), (1.05, .46), (.62, -.25)]; V = []; N_ = len(perf) * 2
    for x, w, t in zip(X, W, top): V += [(x, w * a, t * b) for a, b in perf] + [(x, -w * a, t * b) for a, b in perf[::-1]]
    F = []; mi = []
    for j in range(len(X) - 1):
        for i in range(N_): F.append((j * N_ + i, (j + 1) * N_ + i, (j + 1) * N_ + (i + 1) % N_, j * N_ + (i + 1) % N_)); mi.append(1 if i in (1, 5) else 0)
    malha('casco', V, np.array(F), None, mats=[pr, cr], mi=mi, pai=v)
    for x in np.linspace(-3.9, 3.9, 9):
        for sd in (-1, 1): caixa('porta', (.42, .10, .36), (x, sd * 1.25 * (1 - abs(x / 5.2) ** 3.2) * 1.05, 1.18), pr, pai=v, bis=0)
    for k, (x, h) in enumerate(((-3.0, 7.4), (0., 8.8), (3.0, 8.0))):
        cil('mastro', .13, h, (x, 0, 1.6 + h / 2), md, r2=.06, pai=v, n=10)
        for j, (z0, z1, w) in enumerate(((.10, .42, 2.3), (.45, .72, 1.9), (.75, .95, 1.35))):
            a, b_ = 1.9 + h * z0, 1.9 + h * z1; g = 7; S = np.linspace(-1, 1, g); T = np.linspace(0, 1, g); VV = [(x + .75 * (1 - s_ * s_) * math.sin(math.pi * min(1, .15 + t * .8)) + .12, s_ * w * (1 - .14 * t), a + (b_ - a) * t) for t in T for s_ in S]
            I = np.arange(g * g).reshape(g, g); malha('vela', VV, np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4), ve, liso=True, pai=v); cil('verga', .05, 2 * w * .9, (x, 0, b_), md, (math.pi / 2, 0, 0), 8, pai=v)
    tubo('gurupes', [(4.9, 0, 2.3), (7.4, 0, 3.5)], .09, md, 8, v); [tubo('cabo', [(7.3, 0, 3.4), (3.0, 0, z)], .025, pr, 6, v) for z in (6.2, 9.2)]; [tubo('cabo', [(a, 0, za), (b_, 0, zb)], .025, pr, 6, v) for a, za, b_, zb in ((3., 9.2, 0, 7.4), (0, 10., -3., 7.0), (-3., 8.6, -5., 2.5))]
    malha('bandeira', [(-5.1, 0, 2.6), (-6.7, .15, 2.8), (-6.7, .15, 3.9), (-5.1, 0, 3.8)], [(0, 1, 2, 3)], vm, pai=v); return v
def cerca(a, b, seed=0):
    a, b = np.array(a, float), np.array(b, float); m = mtex('ripa_c', 'dormente', (1, 1.4), alt='dormente_alt', rug=.9, tinta='#D8B48C', cor_mul=1.35); n = int(np.linalg.norm(b - a) / 1.9); r = rg(seed); ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for i in range(n + 1): p = a + (b - a) * i / n; caixa('mourao', (.12, .12, 1.15), (p[0], p[1], p[2] + .5), m, (r.normal(0, .04), r.normal(0, .04), ang), bis=.014)
    c = (a + b) / 2
    for z in (.42, .82): caixa('trave', (np.linalg.norm(b - a), .06, .12), (c[0], c[1] - .07, z), m, (0, r.normal(0, .003), ang), bis=.012)
def batatas(P, t, seed=1): return pedras('batata', np.asarray(P, float), np.asarray(t, float), seed, 2, pal=['#C89A5A', '#B8864A', '#DDB478', '#A87840'], ach=(.62, .85), irr=(.22, .06))
def monte(c, n, raio, alt, seed, t=(.045, .075)):
    r = rg(seed); a = r.uniform(0, 6.28, n); d = raio * np.sqrt(r.random(n)); z = alt * np.clip(1 - d / raio, 0, 1) * r.uniform(.5, 1, n); return batatas(np.c_[c[0] + np.cos(a) * d, c[1] + np.sin(a) * d * .8, c[2] + z], r.uniform(*t, n), seed)
