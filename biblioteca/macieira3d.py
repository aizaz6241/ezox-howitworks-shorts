# macieira3d.py : apple orchard: trees with real trunks that can be painted white (up to any height, in any frame), carry leaves and apples or snow, and split open with a bang; brown farmhouse, snow, stumps, paint can, suitcase, bedroom at night, neighbor's orchard with a fence, sky that turns from day to night
from varas3d import *
from varas3d import _liso, _mm, _tec
from vaca3d import celeiro, _tab, fardo
from rua3d import janela_c, _taboa, arbusto
from aviao3d import clona, almof
from monte3d import pinheiros
from macieira_medidas import *
import verde as VD, natureza as N
OUT = ('#FFB63A', '#FF8A34', '#FFDC4E', '#F0603A', '#D8D84E', '#FFC85E'); NEVE_C = ('#A9BCE6', '#CFDDF6', '#EAF2FF', '#FFFFFF')
# ---------------------------------------------------------------- sky from day to night
def ceu_misto(f, dia=('#A8BCF0', .74, '#DCE6FA'), noite=('#6E7CDC', .46, '#5A68B8'), ta='ceu4_dia', tb='ceu4_noite', rot=30):
    """world that goes from day (f = 1) to night (f = 0): sky picture and light from everywhere"""
    w = mundo(ta, amb=dia[0], forca=dia[1], rot=rot, chao=dia[2]); t = w.node_tree; n = t.nodes; e = [x for x in n if x.type == 'TEX_ENVIRONMENT'][0]; b1 = [x for x in n if x.type == 'BACKGROUND' and not x.inputs[1].links]; b2 = [x for x in n if x.type == 'BACKGROUND' and any(l.from_node == e for l in x.inputs[0].links)][0]; b1 = [x for x in b1 if x != b2][0]; m = [x for x in n if x.type == 'MIX'][0]
    e2 = n.new('ShaderNodeTexEnvironment'); e2.image = img(tb); e2.interpolation = 'Cubic'; t.links.new(e.inputs[0].links[0].from_socket, e2.inputs[0]); x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; t.links.new(e2.outputs[0], x.inputs[6]); t.links.new(e.outputs[0], x.inputs[7]); t.links.new(x.outputs[2], b2.inputs[0]); A, C, a1, c1 = [np.array(cor4(k)) for k in (dia[0], dia[2], noite[0], noite[2])]
    def g(q): u = float(np.clip(f(q), 0, 1)); x.inputs[0].default_value = u; m.inputs[7].default_value = tuple(a1 + (A - a1) * u); m.inputs[6].default_value = tuple(c1 + (C - c1) * u); b1.inputs[1].default_value = noite[1] + (dia[1] - noite[1]) * u
    PC3.EXTRA.append(g); return w
def sol_v(d, e, cor='#FFE9CC'):
    """sun whose power follows e(q)"""
    o = sol(d, 1., cor); PC3.EXTRA.append(lambda q: setattr(o.data, 'energy', float(max(0., e(q))))); return o
def ceu_h(hora):
    if hora == 'outono': mundo('ceu4_dia', amb='#9DB8F4', forca=.70, rot=20, chao='#C8A070'); sol(plano.SOL, 4.3, '#FFE0B0')
    elif hora == 'inverno': mundo('ceu4_dia', amb='#A4B8F4', forca=.58, rot=30, chao='#BCCCF0'); sol(plano.SOLI, 2.6, '#FFEFD2')
    elif hora == 'manha': mundo('ceu4_dia', amb='#B0BEF4', forca=.64, rot=200, chao='#D2D0EE'); sol(plano.SOLI, 3.0, '#FFE2BE')
    else: mundo('ceu4_noite', amb='#7C8AE4', forca=.62, rot=30, chao='#6A78C4'); sol(plano.SOLN, 1.25, '#B4C2FF')
# ---------------------------------------------------------------- bark, paint, snow
def _neve_f(s, a=.38, b=.66):
    g = s.n.new('ShaderNodeNewGeometry'); z = s.sep(g.outputs['Normal'])[2]; return s.fx(z, a, b)
def casca_m(nome, alt=None, neve=False, quente=None, gelo=None):
    """apple bark with cracks; alt = height of the white paint (number or function of the frame), neve = snow on everything that looks up, quente(q) = the bark glows with heat, gelo(q) = frost"""
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); v = s.tc.outputs['Object']; n1 = s.ru(v, (15., 15., 3.2), 5, .62, .7); n2 = s.ru(v, 3.4, 4, .6); n3 = s.ru(v, 46., 3, .6); c = s.mi(s.fx(n1, .38, .62), '#4A2C22', '#9A6A48'); c = s.mi(s.fx(n2, .48, .74, 0, .55), c, '#B08A62'); c = s.mi(s.fx(n1, .47, .36, 0, .85), c, '#2A1616'); h = s.ma('ADD', n1, s.ma('MULTIPLY', n3, .18)); forte = .95
    if alt is not None:
        z = s.sep(v)[2]; n4 = s.ru(v, (17., 17., 1.1), 3, .6); val = s.n.new('ShaderNodeValue'); val.outputs[0].default_value = alt(0) if callable(alt) else alt; e = s.ma('SUBTRACT', s.ma('ADD', z, s.ma('MULTIPLY', s.ma('SUBTRACT', n4, .5), .34)), val.outputs[0]); k = s.fx(e, .012, -.012); p = s.mi(s.fx(n1, .30, .46, .85, 0), '#F7F5F0', '#C4C6D8'); p = s.mi(s.fx(n4, .60, .80, 0, .35), p, '#DCDDEA'); c = s.mi(k, c, p)
        if callable(alt): PC3.EXTRA.append(lambda q: setattr(val.outputs[0], 'default_value', float(alt(q))))
    if gelo: vg = s.n.new('ShaderNodeValue'); PC3.EXTRA.append(lambda q: setattr(vg.outputs[0], 'default_value', float(gelo(q)))); c = s.mi(s.ma('MULTIPLY', s.fx(s.ru(v, 9., 5, .7), .42, .62, .25, 1.), vg.outputs[0]), c, '#DCE8FF')
    if neve: c = s.mi(_neve_f(s), c, '#F4F8FF')
    s.relevo(h, forte, .035)
    if quente: s.l.new(s.mi(s.fx(n1, .36, .64), '#7A1E0E', '#FF7A2A'), s.b.inputs['Emission Color']); PC3.EXTRA.append(lambda q: setattr(s.b.inputs['Emission Strength'], 'default_value', float(quente(q))))
    return s.fim(c, .86, .25)
def lenho_m():
    """fresh split wood"""
    if 'mc_lenho' in bpy.data.materials: return bpy.data.materials['mc_lenho']
    s = No('mc_lenho'); v = s.tc.outputs['Object']; n = s.ru(v, (30., 30., 2.2), 4, .65, .5); c = s.mi(s.fx(n, .32, .68), '#E89A4A', '#FFE0A0'); c = s.mi(s.fx(n, .66, .80, 0, .6), c, '#A85A26'); s.relevo(n, .9, .03); return s.fim(c, .8, .2)
def neve_m(nome='mc_neve'):
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); n = s.ru(s.tc.outputs['Object'], 5., 4, .6); c = s.mi(s.fx(n, .3, .7), '#E2ECFF', '#FFFFFF'); s.relevo(n, .25, .03); return s.fim(c, .7, .35)
# ---------------------------------------------------------------- the tree
def ramos(nome, L_, mt, pai=None):
    """many tapering branches in ONE mesh. L_ = [(points, radii, sides)]"""
    V = []; F = []; b = 0
    for P, R_, n in L_:
        P = np.array(P, float); m = len(P); u = np.linspace(0, m - 1, max(m * 3, 6)); P = np.stack([np.interp(u, range(m), P[:, i]) for i in range(3)], 1); R2 = np.interp(u, range(m), R_); m = len(P)
        for _ in range(2): P[1:-1] = (P[:-2] + 2 * P[1:-1] + P[2:]) / 4
        T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; A = np.cross(T, [.3, 1, .1]); A /= np.linalg.norm(A, axis=1)[:, None] + 1e-9; B_ = np.cross(T, A); a = np.linspace(0, 2 * np.pi, n, endpoint=False); k = 1 + .07 * np.sin(a * 3 + b)
        V.append((P[:, None] + (np.cos(a) * k)[None, :, None] * A[:, None] * R2[:, None, None] + (np.sin(a) * k)[None, :, None] * B_[:, None] * R2[:, None, None]).reshape(-1, 3)); I = np.arange(m * n).reshape(m, n) + b; J = np.roll(I, -1, 1); F.append(np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4)); b += m * n
    return malha(nome, np.concatenate(V), np.concatenate(F), mt, liso=True, pai=pai)
def esqueleto(seed, galhos=True):
    """branches of both halves: {-1: [...], 1: [...]}, and the tips where leaves and apples sit"""
    r = rg(seed); S_ = {-1: [], 1: []}; pont = {-1: [], 1: []}
    for sg in (-1, 1):
        for k, (ax, ay) in enumerate(((1., .15), (.45, -.85), (.55, .9))):
            ax, ay = ax * sg + r.normal(0, .10), ay + r.normal(0, .12); L_ = 1.25 * r.uniform(.9, 1.15) * (1. if k == 0 else .85); b0 = np.array([sg * .055, .03 * (k - 1), .86]); d = np.array([ax, ay, 0]); d /= np.linalg.norm(d); P = [b0 + d * L_ * t + np.array([0, 0, .12 + L_ * (1.05 * t ** .85)]) * (1. if t else 0.) + np.array([0, r.normal(0, .05), r.normal(0, .05)]) * (t > 0) for t in (0, .22, .5, .78, 1.)]; S_[sg].append((P, (.128 if k == 0 else .105, .094, .062, .038, .020), 11))
            if not galhos: pont[sg].append(P[-1]); continue
            for j in range(6):
                t = .35 + .13 * j; i = min(3, int(t * 4)); a0 = np.array(P[i]) + (np.array(P[i + 1]) - P[i]) * (t * 4 - i if t < 1 else 1.); e = d * r.uniform(.05, .5) + np.array([r.normal(0, .55), r.normal(0, .5), r.uniform(.25, .75)]); e *= .62 / np.linalg.norm(e) * r.uniform(.8, 1.25); m = a0 + e * .5 + [r.normal(0, .05), r.normal(0, .05), .05]; b = a0 + e; S_[sg].append(([a0, m, b], (.030, .020, .010), 6)); pont[sg].append(b)
                for h in range(3): c_ = (m if h else b); g = np.array([r.normal(0, .5), r.normal(0, .45), r.uniform(.1, .8)]); g *= .34 / np.linalg.norm(g) * r.uniform(.7, 1.3); S_[sg].append(([c_, c_ + g * .55 + [0, 0, .02], c_ + g], (.011, .008, .004), 4)); pont[sg].append(c_ + g)
    return S_, pont
def meio_tronco(sg, seed, mt, pai):
    """right (+1) or left (-1) half of the trunk; the two inner faces fit into each other like a broken cookie"""
    r = rg(seed + 50); nz, na, ni = 46, 17, 9; Z = np.linspace(-.08, HTR - .10, nz); f = r.uniform(0, 6, 4); V = []; jag = np.cumsum(r.normal(0, .016, nz)) * .55 + .018 * np.sin(Z * 21 + f[0]); jag -= np.linspace(jag[0], jag[-1], nz)
    for i, z in enumerate(Z):
        R_ = raio_t(z) * (1. if z < .90 else math.sqrt(max(.05, 1 - ((z - .90) / .186) ** 2))); cx = .05 * math.sin(z * 2.2 + f[1]); cy = .03 * math.sin(z * 2.9 + f[2])
        for a in np.linspace(-PI / 2, PI / 2, na): b = a if sg > 0 else PI - a; k = 1 + .075 * math.sin(b * 3 + f[3] + z * 1.3) + .05 * math.sin(b * 7 + z * 4.) + .03 * math.sin(b * 13 - z * 9); x = math.cos(a) * sg * R_ * k; V.append((cx + x + jag[i] * (1 - abs(math.cos(a))), cy + math.sin(a) * R_ * k, z))
        y0, y1 = V[-na][1], V[-1][1]
        for u in np.linspace(0, 1, ni + 2)[1:-1]: V.append((cx + jag[i] + .020 * math.sin(u * 17 + z * 31) + .012 * math.sin(u * 41 + z * 11), y1 + (y0 - y1) * u, z))
    n = na + ni; I = np.arange(nz * n).reshape(nz, n); J = np.roll(I, -1, 1); F = np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1); F = F if sg > 0 else F[..., ::-1]; mi = np.tile(np.r_[np.zeros(na - 1), np.ones(ni + 1)], nz - 1).astype(int); o = malha('tronco', V, F.reshape(-1, 4), None, liso=True, mi=mi, mats=[mt, lenho_m()], pai=pai)
    try: o.data.set_sharp_from_angle(angle=math.radians(50))
    except Exception: pass
    return o
def esferas(nome, P, r_, cores, pai=None, seed=1): o = pedras(nome, np.asarray(P, float), np.full(len(P), r_) if np.isscalar(r_) else r_, seed, 2, pal=list(cores), ach=(.9, 1.), irr=(.03, .01)); o.parent = pai; return o
def macieira(p, seed=1, s=1., pint=None, neve=False, folhas=True, racha=None, q0=0, q1=1, macas=26, rot=0., nome=None, quente=None, gelo=None, dens=1., tam=.15, treme=None):
    """apple tree: two halves that share one trunk. pint = paint height (number or function), folhas = autumn leaves, racha = opening in radians (number or function of the frame), treme(q) = shiver. Returns root and the two halves"""
    v = vazio('mac', (p[0], p[1], p[2] if len(p) > 2 else 0.)); v.scale = (s,) * 3; v.rotation_euler = (0, 0, rot); k = nome or 'mc_casca_%s%s' % ('p%.2f' % pint if pint is not None and not callable(pint) else 'b', 'n' if neve else ''); mt = casca_m(k, pint, neve, quente, gelo); mg = casca_m('mc_galho' + ('n' if neve else ''), None, neve); S_, pont = esqueleto(seed); H_ = {}
    for sg in (-1, 1):
        h = vazio('meia', (0, 0, .02), v); H_[sg] = h; meio_tronco(sg, seed, mt, h); ramos('ramos', S_[sg], mg, h); P = np.array(pont[sg])
        if folhas:
            r = rg(seed + sg); E_ = P[r.permutation(len(P))[:26]]; [setattr(o, 'parent', h) for o in [VD.copa(E_, r.uniform(.30, .44, len(E_)), 1., seed * 3 + sg, OUT, dens, tam)]]; i = r.permutation(len(P))[:macas // 2]; A = P[i] + np.c_[r.normal(0, .12, len(i)), r.normal(-.10, .12, len(i)), np.full(len(i), -.10)]; macas and esferas('maca', A, .062, ('#E8202E', '#F03A3A', '#C8142A', '#F25A3A'), h, seed)
        if neve: r = rg(seed + 9 + sg); i = r.permutation(len(P))[:34]; esferas('nv', P[i] + [0, 0, .01], r.uniform(.025, .060, len(i)), ('#FFFFFF', '#EAF2FF'), h, seed)
    g = racha if callable(racha) else (lambda q, a=racha or 0.: a)
    if callable(racha) or treme: [tomba(H_[sg], lambda q, sg=sg: ((0, 0, .02), (0, sg * g(q) + (treme(q) if treme else 0), 0)), q0, q1) for sg in (-1, 1)]
    elif racha: [setattr(H_[sg], 'rotation_euler', (0, sg * racha, 0)) for sg in (-1, 1)]
    if neve: torno('mont', [(.001, .10), (.20, .09), (.34, .05), (.46, .0), (.52, -.03)], (0, 0, 0), neve_m(), n=28, pai=v)
    return v, H_
def pomar(L_, seeds=(3, 8, 14), **k):
    """many trees cheaply: three real ones, the others are copies that share their meshes"""
    B_ = []
    for i, p in enumerate(L_):
        r = rg(i + 70); s = r.uniform(.94, 1.10)
        if i < len(seeds): B_.append(macieira(p, seeds[i], s, rot=r.uniform(-.5, .5), **dict(k, dens=.8, tam=.17))[0]); continue
        v = clona(B_[i % len(seeds)], (p[0], p[1], 0)); v.scale = (s,) * 3; v.rotation_euler = (0, 0, r.uniform(-.5, .5) + (PI if i % 2 else 0))
def toco(p, s=1., seed=1, neve=False):
    """sawn-off stump with rings"""
    v = vazio('toco', p); v.scale = (s,) * 3; mt = casca_m('mc_casca_b' + ('n' if neve else ''), None, neve); Z = np.linspace(-.06, .42, 12); n = 30; a = np.linspace(0, 2 * PI, n, endpoint=False); f = rg(seed).uniform(0, 6, 3); V = [(math.cos(b) * raio_t(z) * 1.1 * (1 + .08 * math.sin(3 * b + f[0]) + .04 * math.sin(7 * b + z * 5)), math.sin(b) * raio_t(z) * 1.1 * (1 + .08 * math.sin(3 * b + f[0]) + .04 * math.sin(7 * b + z * 5)), z + (.05 * math.cos(b - 1) if z > .4 else 0)) for z in Z for b in a]; I = np.arange(12 * n).reshape(12, n); J = np.roll(I, -1, 1); malha('tc', V, np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4), mt, liso=True, pai=v)
    t = _mm('mc_anel', lambda: None) if False else None; m = bpy.data.materials.get('mc_aneis') or _aneis_m(); malha('tt', V[-n:], [tuple(range(n))], m, pai=v)
    if neve: torno('tn', [(.001, .56), (.10, .55), (.17, .51), (.20, .45), (.19, .41)], (0, 0, 0), neve_m(), n=28, pai=v); torno('tm', [(.001, .10), (.24, .07), (.36, .0), (.42, -.04)], (0, 0, 0), neve_m(), n=28, pai=v)
    return v
def _aneis_m():
    s = No('mc_aneis'); X = s.sep(s.tc.outputs['Object']); d = s.ma('SQRT', s.ma('ADD', s.ma('MULTIPLY', X[0], X[0]), s.ma('MULTIPLY', X[1], X[1]))); d = s.ma('ADD', d, s.ma('MULTIPLY', s.ru(s.tc.outputs['Object'], 6., 3, .6), .05)); w = s.ma('SINE', s.ma('MULTIPLY', d, 190.)); c = s.mi(s.fx(w, -.4, .9), '#F2C27A', '#C8823E'); return s.fim(c, .85, .2)
# ---------------------------------------------------------------- ground
def chao_f(hora):
    """grass with fallen leaves, or snow"""
    f = lambda X, Y: np.clip((np.hypot(X, Y - 6) - 26) / 40., 0, 1) * (2.4 + 1.8 * np.sin(X * .06 + 1) * np.cos(Y * .04)) + 20 * np.clip((np.hypot(X, Y) - 90) / 190., 0, 1)
    if hora == 'outono': terreno(f, (-190, 190, -26, 260), (190, 210), (0, 3.), ('#5E7A2E', '#86A03E', '#B4B04E', '#D8C066')); return f
    g = lambda X, Y: f(X, Y) + (.05 * np.sin(X * 1.3 + .5 * Y) * np.cos(Y * .9 - .3 * X) + .03 * np.sin(X * 2.9 + 1) * np.sin(Y * 2.3)) * np.clip((np.hypot(X / 1.3, Y - 3) - 5) / 4., .06, 1); t = terreno(g, (-190, 190, -26, 260), (220, 240), (0, 3.)); t.data.materials.clear(); t.data.materials.append(_neve_ch()); t.data.materials.append(_neve_ch()); return f
def _neve_ch():
    if 'mc_nch' in bpy.data.materials: return bpy.data.materials['mc_nch']
    s = No('mc_nch'); v = s.tc.outputs['Object']; n = s.ru(v, .7, 5, .6); n2 = s.ru(v, 14., 4, .65); c = s.mi(s.fx(n, .34, .66), '#D2DFF8', '#FFFFFF'); s.relevo(s.ma('ADD', n, s.ma('MULTIPLY', n2, .12)), .35, .10); return s.fim(c, .62, .4, ('#DCE6FA', 70, 420, .75))
def folhas_ch(area, n, seed=2):
    """fallen leaves lying on the grass"""
    r = rg(seed); C = np.c_[r.uniform(area[0], area[1], n), r.uniform(area[2], area[3], n), r.uniform(.015, .05, n)]; pc = np.array([lin(c) for c in OUT]); VD.folhas('caidas', C, r.normal(0, .35, (n, 3)) + [0, 0, 1.], r.uniform(.07, .14, n), pc[r.integers(0, len(OUT), n)] * r.uniform(.75, 1.1, (n, 1)), VD.mfolha('folha_ch', .15, .8), seed=seed)
# ---------------------------------------------------------------- the brown house
def casa_m(neve=False, acesa=False, porta_aberta=False, luz_quarto=None):
    """old farmhouse that waits for its paint: peeling brown boards, porch with steps, teal door, her bedroom window on the right"""
    v = vazio('casa_m', (HC[0], HC[1], 0)); br = mat('mc_br', '#F4EBDC', rug=.7); tb = [_taboa('mc%d' % i, c, .5, 2.1) for i, c in enumerate(('#9A6238', '#8A5430', '#A66E42', '#74462A'))]; tl = mtex_('mc_tel', 'tabuado9', (.9, .9), alt='tabuado9_alt', fb=.8, rug=.9, tinta='#5A7A8E', cor_mul=2.0); tj = mtex_('rs_tij', 'tijolo', (.6, .6), alt='tijolo', fb=.4, rug=.9, tinta='#D08A72', cor_mul=1.2); r = rg(5); W = HW; h = .235
    caixa('fu', (W + .1, HD + .1, .34), (0, HD / 2, .12), tj, pai=v, bis=0, eixo=0); caixa('nu', (W - .1, HD - .1, HH), (0, HD / 2, HH / 2 + .25), mat('mc_nu', '#4A2C1E', rug=1.), pai=v, bis=0)
    for k in range(int(HH / h) + 1):
        z = .34 + k * h; cortes = sorted([-W / 2, W / 2] + list(r.uniform(-W / 2 + .8, W / 2 - .8, 2)))
        for a, b in zip(cortes, cortes[1:]): caixa('tb', (b - a - .012, .07, h + .03), ((a + b) / 2, -.02, z), tb[int(r.integers(0, 4))], (-.16, r.normal(0, .004), 0), pai=v, bis=.006, eixo=0)
        for sg in (-1, 1): caixa('tl', (.07, HD, h + .03), (sg * (W / 2 + .0), HD / 2, z), tb[int(r.integers(0, 4))], (0, sg * .16, 0), pai=v, bis=0, eixo=1)
    alt, be = 2.0, .5; a = math.atan2(alt, HD / 2); c = math.hypot(HD / 2, alt) + be
    for sg in (-1, 1): caixa('te', (W + 1.0, c, .14), (0, HD / 2 + sg * (HD / 4 + be / 2 * math.cos(a) * .6), HH + .36 + alt / 2 - be / 2 * math.sin(a) * .6), tl, (-sg * a, 0, 0), pai=v, eixo=0, bis=.02); neve and almof('tn', (W + 1.08, c + .05, .24), (0, HD / 2 + sg * (HD / 4 + be / 2 * math.cos(a) * .6), HH + .52 + alt / 2 - be / 2 * math.sin(a) * .6), neve_m(), .11, (-sg * a, 0, 0), pai=v)
    [malha('oi', [(k * W / 2, 0, HH + .2), (k * W / 2, HD, HH + .2), (k * W / 2, HD / 2, HH + .2 + alt)], [(0, 1, 2)], tb[1], [(0, 0), (HD, 0), (HD / 2, alt)], pai=v) for k in (-1, 1)]; [caixa('qn', (.16, .16, HH), (sg * (W / 2), -.02, HH / 2 + .28), tb[3], pai=v, bis=.01) for sg in (-1, 1)]
    caixa('ch', (.8, .8, 2.0), (2.1, 3.4, HH + 2.0), tj, pai=v, bis=.02, eixo=2); neve and almof('chn', (.95, .95, .18), (2.1, 3.4, HH + 3.08), neve_m(), .08, pai=v)
    # door, porch, steps
    pt = mat('mc_pt', '#1F8A8C', rug=.45, esp=.5); d = vazio('dobra', (DX - .50, -.06, .36), v); d.rotation_euler = (0, 0, -1.9 if porta_aberta else 0); caixa('pr', (1.0, .07, 2.1), (.50, 0, 1.05), pt, pai=d, bis=.02); [caixa('pa', (.34, .03, .72), (.50 + x, -.045, z), mat('mc_pt2', '#2AA8A6', rug=.45, esp=.5), pai=d, bis=.03) for x in (-.22, .22) for z in (.58, 1.5)]; esfera('mc', .04, (.90, -.08, 1.02), LATE(), d, 14); [caixa('pb', (.13, .16, 2.3), (DX + x, -.07, 1.45), br, pai=v, bis=.01) for x in (-.58, .58)]; caixa('pb', (1.3, .16, .13), (DX, -.07, 2.58), br, pai=v, bis=.01)
    if porta_aberta: caixa('vao', (1.04, .10, 2.12), (DX, -.065, 1.41), mat('mc_vao', '#FFC46A', emi=1.6), pai=v, bis=0)
    dk = _taboa('mcdk', '#A87A50', .6, 1.7); px, pw = -1.75, 3.5; [caixa('dk', (pw, .22, .07), (px, -.16 - i * .235, .33), dk, pai=v, bis=.008, eixo=0) for i in range(7)]; caixa('dkf', (pw, .07, .30), (px, -1.72, .17), dk, pai=v, bis=.01, eixo=0); [caixa('dg', (1.5, .34, .10), (DX, -1.95 - .32 * i, .21 - .13 * i), dk, pai=v, bis=.012, eixo=0) for i in range(2)]; [caixa('pp', (.14, .14, 2.35), (px + x, -1.62, 1.52), br if False else tb[2], pai=v, bis=.015) for x in (-1.68, -.55, 1.68)]; caixa('tp', (pw + .4, 2.1, .12), (px, -.90, 2.86), tl, (.20, 0, 0), pai=v, eixo=0, bis=.02); caixa('tf', (pw + .3, .10, .20), (px, -1.84, 2.60), tb[0], pai=v, bis=.01, eixo=0); neve and almof('tpn', (pw + .5, 2.15, .22), (px, -.92, 3.00), neve_m(), .10, (.20, 0, 0), pai=v)
    for x0, x1 in ((-1.68, -.55),): [caixa('cr', (x1 - x0, .07, .08), (px + (x0 + x1) / 2, -1.62, z), tb[2], pai=v, bis=.01, eixo=0) for z in (.62, 1.16)]; [caixa('bl', (.045, .045, .5), (px + x, -1.62, .9), tb[2], pai=v, bis=.005) for x in np.arange(x0 + .14, x1, .15)]
    esfera('lm', (.09, .09, .13), (DX + .95, -.16, 2.25), mat('mc_lamp', '#FFE0A0', emi=6.) if acesa else mat('mc_lamp0', '#FFF0CC', rug=.2, esp=.7), v, 16)
    caixa('jfu', (1.5, .16, 1.4), (JX, -.02, 1.75), br, pai=v, bis=0); janela_c((JX, -.14, 1.75), 1.35, 1.25, v, acesa, '#B83A4A'); caixa('flo', (1.5, .26, .22), (JX, -.30, .92), tb[3], pai=v, bis=.02, eixo=0)
    if neve: almof('fn', (1.5, .28, .12), (JX, -.26, 1.06), neve_m(), .05, pai=v); almof('pn', (1.65, .22, .10), (JX, -.13, 2.52), neve_m(), .04, pai=v); rr = rg(8); [cil('ic', .022, L_, (x, -.58 if x > .1 else -1.95, (3.05 if x > .1 else 2.60) - L_ / 2), mat('mc_gelo', '#CFE6FF', rug=.1, esp=.9, emi=.08), r2=.004, pai=v, n=8) for x in np.r_[np.linspace(.3, 3.7, 15), np.linspace(-3.5, .0, 16)] for L_ in (float(rr.uniform(.12, .42)),)]; r2 = rg(4); n = 26; o = pedras('bn', np.c_[r2.uniform(-W / 2 - .2, W / 2 + .2, n), np.full(n, -.30) * r2.uniform(.5, 1.4, n) - (0 if True else 0), np.zeros(n) - .05], r2.uniform(.25, .50, n), 4, 2, pal=['#FFFFFF', '#EAF2FF'], ach=(.45, .7), irr=(.25, .1)); o.parent = v
    else: esferas('fl', np.c_[r.uniform(JX - .66, JX + .66, 18), r.uniform(-.36, -.18, 18), r.uniform(1.06, 1.22, 18)], r.uniform(.05, .085, 18), ('#FF8AB0', '#FFD23E', '#FF5A6A', '#FFFFFF'), v, 3); [arbusto((HC[0] + x, HC[1] - .55, 0), .55, i) for i, x in enumerate((.35, 1.15, 2.85, 3.5))]
    if acesa or porta_aberta: l_ = luz((DX + .6, -1.0, 2.1), 46 if not porta_aberta else 90, '#FFB45E', .3); l_.parent = v
    if acesa: l_ = luz((JX, -.9, 1.6), 30, '#FFB45E', .3); l_.parent = v
    return v
def jardim_m(hora, casa=True, arvores=FILA, pint=PINT, fav=True, heroi=PINT, frente_=True, fav_k=None, casa_k=None, q0=0, q1=1):
    """the whole place: ground, house, orchard with white trunks, her brown tree. hora = 'outono', 'inverno', 'manha', 'noite'"""
    ceu_h(hora); nv = hora != 'outono'; f = chao_f(hora); longe(-2); r = rg(6)
    if casa: casa_m(nv, hora == 'noite', **(casa_k or {}))
    if arvores: pomar(arvores, pint=pint, neve=nv, folhas=not nv)
    if heroi is not None: macieira(HT, 21, 1.05, pint=heroi, neve=nv, folhas=not nv, nome='mc_heroi', q0=q0, q1=q1)
    F_ = macieira(FT, 33, 1.10, neve=nv, folhas=not nv, macas=34, q0=q0, q1=q1, **(fav_k or {})) if fav else None
    if nv: P = np.c_[r.uniform(-9, 9, 60), r.uniform(9, 20, 60), np.full(60, -.04)]; pedras('mnv', P - [0, 0, .03], r.uniform(.12, .40, 60), 5, 3, pal=['#FFFFFF', '#F4F8FF'], ach=(.22, .36), irr=(.05, .02))
    else:
        P = np.c_[r.uniform(-7, 8, 420), r.uniform(-2.6, 8, 420), np.zeros(420)]; VD.capim(P, r.uniform(.07, .19, 420), 3, ('#7E9A3A', '#9CB04A', '#68862E', '#C4BC5A'), (8, 14)); folhas_ch((-7, 8, -2.6, 9), 1100); esferas('mch', np.c_[r.uniform(-4, 5, 34), r.uniform(-1.4, 6, 34), np.full(34, .05)], .060, ('#E8202E', '#F03A3A', '#C8142A'), None, 2)
    mata(60, 130, 0 if not nv else -.5, 5, c=(0, 0)) if not nv else pinheiros(np.c_[r.uniform(-60, 60, 90), r.uniform(38, 80, 90), np.full(90, -.1)], r.uniform(4, 8, 90), 4, pal=('#6E8AA0', '#8AA4B8', '#5E7A94', '#DCE8F8')); return F_
# ---------------------------------------------------------------- things
def lata_t(p, s=1., cheia=True, rotulo=True, pai=None, rot=0.):
    """tin can of white paint: wire handle, drips over the rim, label with a little house"""
    v = vazio('lata', p, pai); v.scale = (s,) * 3; v.rotation_euler = (0, 0, rot); m = mat('mc_lata', '#B8C2D2', rug=.28, met=.5, esp=.7); br = mat('mc_tinta', '#FBFAF6', rug=.3, esp=.6); torno('lt', [(.001, 0), (.145, 0), (.15, .01), (.15, .30), (.158, .31), (.15, .32), (.14, .30), (.14, .03)], (0, 0, 0), m, n=36, pai=v); cheia and cil('tn', .139, .01, (0, 0, .275), br, n=32, pai=v); caixa('et', (.20, .012, .19), (0, -.149, .15), mat('mc_et', '#2A7AC8', rug=.5), pai=v, bis=.004) if rotulo else None
    if rotulo: malha('cs', [(-.06, -.158, .09), (.06, -.158, .09), (.06, -.158, .16), (.0, -.158, .22), (-.06, -.158, .16)], [(0, 1, 2, 3, 4)], br, pai=v)
    [cil('pg', .013, L_, (.151 * math.cos(a), .151 * math.sin(a), .31 - L_ / 2), br, pai=v, n=10, bis=.004) for a, L_ in ((-2.2, .12), (-1.0, .17), (-.5, .08), (.6, .14), (2.6, .1))]; a = np.linspace(0, PI, 14); tubo('al', [(.155 * math.cos(x), .02, .30 + .16 * math.sin(x)) for x in a], .006, m, 6, v); return v
def mala_m(p=(0, 0, 0), s=1., pai=None):
    """old leather suitcase with a sock sticking out"""
    v = vazio('mala', p, pai); v.scale = (s,) * 3; c = JO.COURO('#A8602E'); c2 = JO.COURO('#6A3A1E'); almof('ma', (.78, .26, .52), (0, 0, .27), c, .05, pai=v); [almof('mc', (.10, .28, .54), (x, 0, .27), c2, .02, pai=v) for x in (-.24, .24)]; caixa('ln', (.80, .272, .018), (0, 0, .36), c2, pai=v, bis=.004); tubo('al', [(-.11, 0, .52), (-.09, 0, .60), (.09, 0, .60), (.11, 0, .52)], .018, c2, 10, v); [caixa('fv', (.05, .02, .07), (x, -.145, .36), LATE(), pai=v, bis=.008) for x in (-.24, .24)]; almof('mei', (.10, .03, .18), (.10, -.15, .27), mat('mc_meia', '#F2F0EA', rug=.9), .02, (0, .2, 0), pai=v); [caixa('ms', (.105, .034, .02), (.10 + .006 * i, -.152, .24 + .04 * i), mat('mc_meia2', '#E8403A', rug=.9), (0, .2, 0), pai=v, bis=0) for i in range(3)]; return v
def banco_m(p, rot=0.):
    """little garden bench under her tree"""
    v = vazio('bc', p); v.rotation_euler = (0, 0, rot); m = _taboa('bc', '#3E9A8A', .6, 1.8); [caixa('as', (1.1, .12, .05), (0, y, .44), m, pai=v, bis=.01, eixo=0) for y in (-.14, 0, .14)]; [caixa('en', (1.1, .04, .10), (0, .22, z), m, (-.15, 0, 0), pai=v, bis=.01, eixo=0) for z in (.62, .78)]; [caixa('pe', (.07, .07, .44), (x, y, .22), m, pai=v, bis=.01) for x in (-.46, .46) for y in (-.14, .18)]; return v
def laco3(p, s=1., pai=None):
    """big red ribbon with a bow round a trunk"""
    v = vazio('laco', p, pai); v.scale = (s,) * 3; m = mat('mc_laco', '#E8283E', rug=.45, esp=.5); z = .80; R_ = raio_t(z) * 1.14; torno('ft', [(R_, -.045), (R_ + .014, -.045), (R_ + .014, .045), (R_, .045)], (.02, 0, z), m, n=34, pai=v)
    for sg in (-1, 1): a = np.linspace(0, 2 * PI, 22); tubo('lc', [(.02 + sg * (.13 - .13 * math.cos(x)), -R_ - .04 - .02 * math.sin(x), z + .085 * math.sin(x)) for x in a], .030, m, 10, v); tubo('pt', [(.02, -R_ - .05, z), (.02 + sg * .07, -R_ - .06, z - .14), (.02 + sg * .12, -R_ - .04, z - .30)], .024, m, 10, v)
    esfera('no', (.05, .05, .05), (.02, -R_ - .055, z), m, v, 16); return v
# ---------------------------------------------------------------- her bedroom at night
def quarto_m(q0, q1, treme=lambda q: 0., flash=lambda q: 0., cama_y=1.25):
    """bedroom: lilac wallpaper, iron bed with quilt, window with the snowy night, lamp, pictures that swing with treme(q)"""
    mundo('ceu4_noite', amb='#9A92E4', forca=.50, rot=0, chao='#8A6EA8'); x0, x1, y1, h = -2.5, 2.5, 2.7, 2.9; s = No('mc_pap'); X = s.sep(s.tc.outputs['Object']); w = s.ma('SINE', s.ma('MULTIPLY', s.ma('ADD', X[0], X[1]), 26.)); c = s.mi(s.fx(w, .55, .7), '#9A7AC8', '#B49ADC'); pp = s.fim(c, .9, .1); sala(x0, x1, y1, h, pp, teto='#D8C8E8'); b = mat('mc_br', '#F4EBDC', rug=.7); caixa('rd', (x1 - x0, .06, .16), (0, y1 - .03, .08), b, bis=.01)
    v = vazio('jq', (1.05, y1 - .05, 1.62)); caixa('fo', (1.05, .02, 1.25), (0, .03, 0), emis('mc_noite', '#3A4AA8', lambda q: .75 + 2.2 * flash(q)), pai=v, bis=0); malha('nvj', [(-.52, .01, -.62), (.52, .01, -.62), (.52, .01, -.30), (.2, .01, -.22), (-.2, .01, -.34), (-.52, .01, -.26)], [(0, 1, 2, 3, 4, 5)], mat('mc_nvj', '#B8C8FF', emi=.8), pai=v); r = rg(3); [esfera('st', .010, (r.uniform(-.48, .48), .012, r.uniform(-.1, .58)), mat('mc_st', '#FFFFFF', emi=3.), v, 6) for _ in range(14)]; cil('lua', .13, .01, (.26, .012, .36), mat('mc_lua', '#FFF4C8', emi=2.2), (PI / 2, 0, 0), 32, pai=v)
    for a, d in (((-.56, -.02, 0), (.10, .12, 1.45)), ((.56, -.02, 0), (.10, .12, 1.45)), ((0, -.02, .67), (1.22, .12, .10)), ((0, -.05, -.68), (1.35, .22, .08)), ((0, -.02, 0), (.05, .07, 1.25)), ((0, -.02, .1), (1.05, .07, .05))): caixa('mj', d, a, b, pai=v, bis=.012)
    ct = mat('mc_ct', '#F07A9A', rug=.9)
    for sg in (-1, 1): n = 30; Xx = np.linspace(0, .40, n); Z = np.linspace(-1.05, .82, 10); V = [(sg * (.88 - x * (1 - .35 * math.exp(-((z + .2) / .4) ** 2))), -.13 - .035 * math.sin(x * 90), z) for z in Z for x in Xx]; I = np.arange(300).reshape(10, n); o = malha('co', V, np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4), ct, liso=True, pai=v)
    tubo('vr', [(-1.0, -.13, .84), (1.0, -.13, .84)], .018, LATE(), 10, v); tomba(v, lambda q: ((1.05 + .02 * treme(q), y1 - .05, 1.62), (0, .012 * treme(q), 0)), q0, q1)
    for i, (x, z, w, h_) in enumerate(((-1.75, 1.75, .42, .54), (-.95, 1.95, .34, .34), (2.12, 1.7, .36, .46))): g = vazio('qd', (x, y1 - .02, z + h_ / 2)); caixa('mo', (w, .04, h_), (0, 0, -h_ / 2), mat('mc_mold', '#E0A83E', rug=.4, met=.3, esp=.6), pai=g, bis=.015); caixa('te', (w - .10, .05, h_ - .10), (0, -.005, -h_ / 2), mat('mc_tela%d' % i, ('#8AD0C0', '#FFD88A', '#9AB8F0')[i], rug=.8), pai=g, bis=.004); esfera('mq', .07, (0, -.03, -h_ / 2), mat('mc_maqd', '#E8303A', rug=.5), g, 14); tomba(g, lambda q, x=x, z=z, h_=h_, i=i: ((x, y1 - .02, z + h_ / 2), (0, .30 * treme(q) * (1 - .3 * i), 0)), q0, q1)
    caixa('cr', (.50, .42, .58), (-1.95, 2.35, .29), MADR('#A8643E', 1.5), bis=.02); abj((-1.95, 2.35, .58), '#FFC87A', 20); almof('tp', (3.0, 2.2, .03), (0, .3, .012), mat('mc_tap', '#5A8AC8', rug=1.), .01); luz((-.9, -2.2, 2.3), 62, '#FFD9B0', .7); luz((1.6, -.6, 2.0), 24, '#A8B4FF', .5); return v
def cama_m(p=(-.75, 1.25, 0), rot=0.):
    """iron bed with a patchwork quilt; mattress top at z = .62"""
    v = vazio('cama_m', p); v.rotation_euler = (0, 0, rot); f = mat('mc_ferro', '#F2EEE6', rug=.35, esp=.6); ln = mat('mc_lenc', '#FFFFFF', rug=.9); almof('co', (1.15, 2.0, .26), (0, 0, .48), ln, .08, pai=v); almof('tr', (.80, .42, .20), (0, .74, .70), mat('mc_fro', '#FFE6F0', rug=.9), .09, (.25, 0, 0), pai=v)
    for y, h in ((1.03, 1.25), (-1.03, .82)): tubo('cb', [(-.60, y, .02), (-.60, y, h - .1), (-.45, y, h + .02), (.45, y, h + .02), (.60, y, h - .1), (.60, y, .02)], .026, f, 12, v); [tubo('bb', [(x, y, .42), (x, y, h)], .012, f, 8, v) for x in (-.36, -.18, 0, .18, .36)]; [esfera('bo', .045, (x, y, h - .05), LATE(), v, 14) for x in (-.60, .60)]
    return v
def colcha(p=(-.75, 1.25, 0), y0=-1.02, y1=.45, pai=None, lados=True):
    """patchwork quilt over the mattress"""
    C = ('#E8485A', '#FFD23E', '#4AB8A8', '#F4F0E6', '#6A8AE8', '#FF9A5A'); v = vazio('colcha', p, pai); r = rg(2); nx, ny = 6, 7
    for i in range(nx):
        for j in range(ny): w, l = 1.24 / nx, (y1 - y0) / ny; almof('qd', (w, l, .09), (-.62 + w * (i + .5), y0 + l * (j + .5), .655), mat('mc_q%d' % ((i * 2 + j * 3) % 6), C[(i * 2 + j * 3) % 6], rug=.95), .03, pai=v)
    lados and [almof('qs', (.06, y1 - y0, .34), (sg * .635, (y0 + y1) / 2, .50), mat('mc_q0', C[0], rug=.95), .02, pai=v) for sg in (-1, 1)]; return v
# ---------------------------------------------------------------- the neighbor's farm
def fazenda_v(hora, racha=None, nossas=True, celeiro_=True, cerca_=True, q0=0, q1=1, perto=None):
    """neighbor's orchard in the snow: dark trees on the left (racha = all split open), fence, our white trees on the right, red barn behind"""
    ceu_h(hora); chao_f(hora); longe(-2); r = rg(9); pomar(VIZ, (5, 11, 17), neve=True, folhas=False, racha=racha)
    if nossas: pomar(NOS, (4, 9, 16), neve=True, folhas=False, pint=PINT)
    if celeiro_: v = celeiro((-2.6, 17.5, 0), .0, 1. if hora == 'noite' else .5); [almof('cn', (L_, 7.8, .24), (sg * x, 3.3, z), neve_m(), .10, (0, -sg * a * -1, 0), pai=v) for sg in (-1, 1) for x, z, L_, a in ((1.3, 5.62, 2.9, .434), (3.28, 4.02, 2.35, 1.03))]
    if cerca_: m = _taboa('crc', '#8A5A3A', .6, 1.9); [caixa('ms', (.12, .12, 1.25), (XF, y, .58), m, (0, r.normal(0, .03), 0), bis=.015) for y in np.arange(-1.2, 15, 1.6)]; [caixa('rp', (.05, 1.62, .13), (XF - .06, y + .8, z), m, (r.normal(0, .015), 0, 0), bis=.01, eixo=1) for y in np.arange(-1.2, 14, 1.6) for z in (.45, .88)]; [almof('rn', (.13, 1.5, .07), (XF - .05, y + .8, .965), neve_m(), .03) for y in np.arange(-1.2, 14, 1.6)]; [almof('mn', (.17, .17, .10), (XF, y, 1.23), neve_m(), .04) for y in np.arange(-1.2, 15, 1.6)]
    P = np.c_[r.uniform(-8, 8, 50), r.uniform(9, 20, 50), np.full(50, -.04)]; pedras('mnv', P - [0, 0, .03], r.uniform(.12, .38, 50), 5, 3, pal=['#FFFFFF', '#F4F8FF'], ach=(.22, .36), irr=(.05, .02)); pinheiros(np.c_[r.uniform(-60, 60, 80), r.uniform(40, 80, 80), np.full(80, -.1)], r.uniform(4, 8, 80), 4, pal=('#6E8AA0', '#8AA4B8', '#5E7A94', '#DCE8F8'))
