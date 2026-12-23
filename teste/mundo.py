from kit import *
import paisagem as L, natureza as N, joias as JO, verde as VD, plano
from refina import chao4
def rg(s): return np.random.default_rng(s)
VERDE = ('#5E8E3E', '#7AAA4C', '#4A7434', '#9CC05E')
def ilha(praia, area=False, giro=20):
    """island: grass (or sand) that slopes into the sea at y = praia"""
    mundo('ceu4_dia', amb='#8FB4F4', forca=.66, rot=giro, chao='#8E9A5E'); sol(plano.SOL, 4.5, '#FFE8C2')
    cores = ('#B08A58', '#D2AE74', '#E8CC94', '#F6E4B8') if area else ('#4C6A2E', '#6C8E3E', '#8FAE52', '#BCCB78')
    m = chao4('areia' if area else 'grama', cores, 1.0, cascalho=.7, racha=.0 if area else .12, neb=('#CFE2F2', 60, 700, .7))
    n = 150; r = np.linspace(-1, 1, n); r = np.sign(r) * np.abs(r) ** 2.8 * 260; X, Y = np.meshgrid(r, r)
    borda = praia + 1.1 * np.sin(X * .23 + 1) + .5 * np.sin(X * .71); D = np.clip(Y - borda, 0, None); Z = -np.minimum(D * .10, 3.) + np.where(np.hypot(X, Y) > 16, .12 * np.sin(X * .3) * np.cos(Y * .27), 0) * (D < .1)
    V = np.c_[X.ravel(), Y.ravel(), Z.ravel()]; I = np.arange(n * n).reshape(n, n); F = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); malha('chao', V, F, m, V[F.ravel()][:, :2], liso=True)
    mar(praia)
    for d, h, c, s in ((1500, 120, '#7E9CC4', 3), (1000, 62, '#6488A8', 9), (700, 30, '#4E7C80', 14)): L.serra(c, d, h, -75, 75, s)
def mar(praia):
    m = bpy.data.materials.new('agua'); m.use_nodes = True; m['ref'] = 1; n = m.node_tree.nodes; l = m.node_tree.links; b = n['Principled BSDF']; tc = n.new('ShaderNodeTexCoord')
    def ru(e, d, ex=1.):
        mp = n.new('ShaderNodeMapping'); l.new(tc.outputs['Object'], mp.inputs[0]); mp.inputs['Scale'].default_value = (e, e * ex, 1); x = n.new('ShaderNodeTexNoise'); l.new(mp.outputs[0], x.inputs['Vector']); x.inputs['Scale'].default_value = 1; x.inputs['Detail'].default_value = d; return x.outputs[0]
    def faixa(v, a, b_, c=0., d=1.): x = n.new('ShaderNodeMapRange'); l.new(v, x.inputs[0]); [setattr(x.inputs[i + 1], 'default_value', q) for i, q in enumerate((a, b_, c, d))]; return x.outputs[0]
    def mist(f, a, b_):
        x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; l.new(f, x.inputs[0]); (l.new(a, x.inputs[6]) if hasattr(a, 'node') else setattr(x.inputs[6], 'default_value', a)); x.inputs[7].default_value = b_; return x.outputs[2]
    o1, o2 = ru(.35, 4, 2.6), ru(1.7, 4, 2.4); c = mist(faixa(o1, .38, .66), cor4('#125A92'), cor4('#2E9CC4')); c = mist(faixa(o2, .60, .72, 0, .75), c, cor4('#BFE8F2'))
    sx = n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'], sx.inputs[0]); k = n.new('ShaderNodeMath'); k.operation = 'ADD'; l.new(sx.outputs[1], k.inputs[0]); q = faixa(o1, .3, .7, -2.2, 2.2); l.new(q, k.inputs[1])
    c = mist(faixa(k.outputs[0], praia + 9, praia + 3.6, 0, .55), c, cor4('#6CD0CC')); c = mist(faixa(k.outputs[0], praia + 4.4, praia + 3.4), c, cor4('#F6FBFA'))
    c, em = nebl(m, c, ('#BFDCF0', 90, 900, .75)); l.new(em[0], b.inputs['Emission Color']); l.new(em[1], b.inputs['Emission Strength']); l.new(c, b.inputs['Base Color']); b.inputs['Roughness'].default_value = .22; b.inputs['Specular IOR Level'].default_value = .5
    bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = .12; l.new(o2, bp.inputs['Height']); l.new(bp.outputs[0], b.inputs['Normal'])
    malha('mar', [(-1500, praia - 1, -.24), (1500, praia - 1, -.24), (1500, 2600, -.24), (-1500, 2600, -.24)], [(0, 1, 2, 3)], m)
def batatas(P, t, seed=1): return pedras('batata', np.asarray(P, float), np.asarray(t, float), seed, 2, pal=['#C89A5A', '#B8864A', '#DDB478', '#A87840'], ach=(.62, .85), irr=(.22, .06))
def monte(c, n, raio, alt, seed, t=(.045, .075)):
    r = rg(seed); a = r.uniform(0, 6.28, n); d = raio * np.sqrt(r.random(n)); z = alt * np.clip(1 - d / raio, 0, 1) * r.uniform(.5, 1, n); return batatas(np.c_[c[0] + np.cos(a) * d, c[1] + np.sin(a) * d * .8, c[2] + z], r.uniform(*t, n), seed)
def seixos(area, n, seed=3, pal=('#8E8A84', '#B4ACA0', '#6E6A6E', '#C8BCA4')):
    r = rg(seed); pedras('seixos', np.c_[r.uniform(area[0], area[1], n), r.uniform(area[2], area[3], n), np.zeros(n) - .008], r.uniform(.012, .05, n), seed, 1, pal=list(pal))
def tufos(area, n, seed, h=(.10, .24), pal=VERDE):
    r = rg(seed); P = np.c_[r.uniform(area[0], area[1], n), r.uniform(area[2], area[3], n), np.zeros(n)]; return VD.capim(P, r.uniform(*h, n), seed, pal, (8, 14))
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
FROTA = ((-8.6, 23, 1.0), (-3.4, 28, 1.0), (1.4, 22, .95), (6.8, 28, 1.05), (11.4, 23, 1.0))
def frota(dx=0.):
    for i, (x, y, s) in enumerate(FROTA): navio((x + dx, y, -.3), -.62 + .07 * (i % 3), s * .62, i)
def cerca(a, b, seed=0):
    a, b = np.array(a, float), np.array(b, float); m = mtex('ripa_c', 'dormente', (1, 1.4), alt='dormente_alt', rug=.9, tinta='#D8B48C', cor_mul=1.35); n = int(np.linalg.norm(b - a) / 1.9); r = rg(seed); ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for i in range(n + 1): p = a + (b - a) * i / n; caixa('mourao', (.12, .12, 1.15), (p[0], p[1], p[2] + .5), m, (r.normal(0, .04), r.normal(0, .04), ang), bis=.014)
    c = (a + b) / 2
    for z in (.42, .82): caixa('trave', (np.linalg.norm(b - a), .06, .12), (c[0], c[1] - .07, z), m, (0, r.normal(0, .003), ang), bis=.012)
def A():
    ilha(62, giro=60); mt = mtex('leira', 'terra', (.8, .8), alt='terra', fb=.5, rug=.97, tinta='#8A5A3A', cor_mul=1.15); E_ = []
    for k, y in enumerate((1.75, 2.55, 3.4, 4.3, 5.3, 6.4, 7.6)):
        r = rg(k); xs = np.arange(-9, 9.1, .45); tubo('leira', [(x, y + .03 * math.sin(x * 2 + k), -.10 + .025 * math.sin(x * 3.1 + k)) for x in xs], .27, mt, 14)
        for x in np.arange(-8, 8, .62) + r.uniform(-.08, .08, 26)[:len(np.arange(-8, 8, .62))]:
            if y < 2 and -1.1 < x < 1.5: continue
            E_ += [(x + r.normal(0, .07), y + r.normal(0, .05), r.uniform(.24, .36)) for _ in range(2)]
    E_ = np.array(E_); VD.copa(E_, rg(3).uniform(.16, .24, len(E_)), .42, 2, ('#4E8A34', '#6AA844', '#3E7430', '#8CC25A'), tam=.26, forca=.03, alt=.6)
    pt = mtex('terra_a', 'terra', (.5, .5), alt='terra', fb=.4, rug=.98, tinta='#9A6A46', cor_mul=1.2); pedras('torroes', np.c_[rg(8).uniform(-1.6, 1.4, 90), rg(9).uniform(-.1, 1.5, 90), np.zeros(90) - .01], rg(10).uniform(.02, .07, 90), 4, 1, pal=['#7A4E32', '#94633E', '#6A422C'])
    monte((.28, .42, 0), 26, .30, .16, 5); batatas([(-.95, -.05, 0), (.75, .05, 0), (-.2, -.35, 0), (.95, .55, 0), (-1.25, .5, 0)], [.07, .06, .065, .07, .06], 9)
    N.caixote((-1.12, -.62, 0), (.60, .44, .36), .15); monte((-1.12, -.62, .34), 34, .21, .10, 7, (.05, .075))
    cerca((-12, 9.2, 0), (12, 9.2, 0)); N.casa((-5.2, 16, 0), 1.0, .25, tel='#A8482E')
    for p, s in (((5.6, 15, 0), 1.7), ((9.5, 21, 0), 2.1), ((-11, 24, 0), 2.1), ((1.2, 30, 0), 1.9)): N.arvore(p, s, int(p[1]))
    tufos((-6, 6, -3.2, 1.2), 90, 4); tufos((-14, 14, 9, 30), 260, 5, (.2, .5)); seixos((-5, 5, -4, 2), 260); JO.frente('verde', [(1.75, -1.0, .5), (2.1, -.6, .62), (-2.3, -.3, .5)]); [JO.flor((x, y, 0), 1.1, c, i) for i, (x, y, c) in enumerate(((1.35, -.35, '#F4F0EA'), (1.15, -.6, '#FFD23E'), (1.5, -.1, '#F4F0EA')))]
def B():
    ilha(5.6, True, giro=130); frota(); seixos((-7, 7, -5, 4.6), 900, 6); tufos((-12, -3.2, -2, 4.5), 60, 7, (.2, .45), ('#A8AE5A', '#C2B868', '#7E9A48')); tufos((3.6, 12, -3, 4.2), 50, 8, (.2, .45), ('#A8AE5A', '#C2B868', '#7E9A48'))
    N.caixote((-2.35, -1.0, 0), (.66, .46, .42), .2); JO.lampiao((-2.33, -1.02, .42), s=1.15); N.caixote((2.75, 1.9, 0), (.8, .55, .5), -.2); N.caixote((2.72, 1.9, .5), (.6, .45, .38), .15); JO.rolo_corda((-.55, -.85, 0), .24); N.arvore((-6.8, 6.4, -.1), 1.7, 3)
    pedras('rochas', np.array([[-4.6, 5.2, -.1], [5.2, 5.4, -.1], [6.6, 4.8, 0], [-3.7, 5.8, -.2]]), np.array([.55, .7, .5, .35]), 3, 3, pal=['#8E8A90', '#A49C98', '#77727C'])
def C():
    ilha(17, giro=95); [navio((x, y, -.3), -.6, .55, i) for i, (x, y) in enumerate(((-7.5, 36), (7.5, 40)))]
    pedras('cova', np.array([[0, 1.05, -.10]]), np.array([.52]), 2, 3, pal=['#8A5C3A'], ach=(.42, .46), irr=(.10, .05)); m = mtex('lapide', 'tabuado9', (.9, .9), alt='tabuado9_alt', fb=.6, rug=.9, tinta='#E8C898', cor_mul=1.8); m2 = mtex('pau_l', 'dormente', (1, 1), alt='dormente_alt', rug=.9, tinta='#B8865A', cor_mul=1.2)
    caixa('pau', (.12, .10, 1.15), (0, 1.62, .5), m2); caixa('placa', (.98, .08, .52), (0, 1.55, .80), m, eixo=0, bis=.02); [caixa('mold', (1.06, .11, .06), (0, 1.55, z), m2, bis=.012) for z in (.55, 1.05)]
    monte((-.34, .52, 0), 9, .16, .07, 3); [JO.flor((x, y, .04), 1.25, c, i) for i, (x, y, c) in enumerate(((.22, .62, '#F4F0EA'), (.36, .70, '#E8524A'), (.48, .60, '#FFD23E'), (.12, .52, '#E8524A'), (-.02, .60, '#F4F0EA')))]
    tufos((-7, 7, -3.4, 5), 170, 5); tufos((-16, 16, 5, 17), 200, 6, (.2, .5)); seixos((-5, 5, -4, 4), 220); cerca((-12, 8.5, 0), (-2.4, 8.5, 0), 2); cerca((2.6, 8.5, 0), (12, 8.5, 0), 3)
    for p, s in (((-4.4, 9.8, 0), 1.7), ((4.9, 11.5, 0), 1.8), ((9, 14, 0), 1.9)): N.arvore(p, s, int(p[1]))
    JO.lampiao((1.12, .10, 0), s=1.2); JO.frente('verde', [(-2.0, -1.2, .45), (2.0, -.9, .55), (-1.7, -.7, .35)])
