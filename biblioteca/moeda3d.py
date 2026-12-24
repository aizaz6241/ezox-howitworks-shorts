# moeda3d.py : coins with a king on them, barber shop, bakery, throne room, old street, mint, silver bathtub and toilet, alarm room, cafe table
from carro3d import *
import interior as INT, paris as PA
from aviao3d import almof, clona, _liso
Q_ = lambda c: plano.CLIPES[c]['q']
MADR = lambda t='#C8A276', m=1.7: mtex('mad' + t, 'tabuado9', (.8, .8), alt='tabuado9_alt', fb=.6, rug=.75, tinta=t, cor_mul=m)
VIGA = lambda: mtex('viga_e', 'dormente', (1, 1), alt='dormente_alt', rug=.85, tinta='#8A5A3C', cor_mul=1.1)
# ---------------------------------------------------------------- silver
def prata(nome='prata', a='#6C7A94', b='#B9C6D8', c_='#FFFFFF', suja=.35):
    """cartoon silver: tone follows the direction of the surface, a bright band, dark tarnish in patches"""
    s = No(nome); g = s.n.new('ShaderNodeNewGeometry'); X = s.sep(g.outputs['Normal']); n1 = s.ru(s.tc.outputs['Object'], 3.2, 4, .6, .4); n2 = s.ru(s.tc.outputs['Object'], 26., 3, .6)
    h = s.ma('ADD', s.ma('ADD', s.ma('MULTIPLY', X[2], .62), s.ma('MULTIPLY', X[0], -.38)), s.ma('MULTIPLY', s.ma('SUBTRACT', n1, .5), .35)); c = s.mi(s.fx(h, -.75, .30), a, b); c = s.mi(s.fx(h, .22, .55), c, c_); c = s.mi(s.fx(h, .62, .95, 0, .55), c, b); c = s.mi(s.fx(n1, .56, .74, 0, suja), c, '#5E6478'); c = s.mi(s.fx(n2, .62, .8, 0, .25), c, '#7A849A'); s.relevo(n2, .12, .01); s.b.inputs['Metallic'].default_value = .25; s.b.inputs['Coat Weight'].default_value = .5; s.b.inputs['Coat Roughness'].default_value = .12; return s.fim(c, .28, .7)
PRATA = lambda: bpy.data.materials.get('prata') or prata()
PRATA2 = lambda: bpy.data.materials.get('prata2') or prata('prata2', '#4E5A72', '#8592AA', '#B4C0D2', .45)      # field of the coin
PRATA3 = lambda: bpy.data.materials.get('prata3') or prata('prata3', '#8A98B2', '#DCE6F2', '#FFFFFF', .12)      # fresh cut
ESCM = lambda: mat('esc_moeda', '#2C3448', rug=.5)
def _corta_r(o, R):
    """clamp everything outside radius R (the shaved part)"""
    n = len(o.data.vertices); V = np.zeros(n * 3, np.float32); o.data.vertices.foreach_get('co', V); V = V.reshape(-1, 3); p = np.array(o.location); W = V + p; r = np.hypot(W[:, 0], W[:, 2]); k = np.where(r > R, R / np.maximum(r, 1e-6), 1.); W[:, 0] *= k; W[:, 2] *= k; o.data.vertices.foreach_set('co', (W - p).astype(np.float32).ravel()); o.data.update(); return o
def _el(nome, r, p, m, v, R=9., n=26):
    if math.hypot(p[0], p[2]) - max(r[0], r[2]) * .55 > R: return None
    o = esfera(nome, r, p, m, v, n); return _corta_r(o, R) if R < 1 else o
def _pr(nome, P, y0, y1, m, v, R=9.):
    P = [(x, z) for x, z in P]; n = len(P)
    if R < 1:   # finer outline so the cut follows the circle
        L = []
        for i in range(n): a, b = np.array(P[i]), np.array(P[(i + 1) % n]); L += [tuple(a + (b - a) * t) for t in np.linspace(0, 1, 7)[:-1]]
        P = [((x, z) if math.hypot(x, z) <= R else (x * R / math.hypot(x, z), z * R / math.hypot(x, z))) for x, z in L]; n = len(P)
    V = [(x, y, z) for y in (y0, y1) for x, z in P]; o = malha(nome, V, [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], m, pai=v); return bisel(o, .012, 2, 40) if R >= 1 else o
def cara_rei(v, R=9., y=-.095):
    """the king: crown, big ears, moustache, goatee (relief, faces -y)"""
    a, k = PRATA(), ESCM(); LIM = R - .035 if R < 1 else 9.
    for s in (-1, 1): _el('orelha', (.185, .075, .235), (s * .575, y, .02), a, v, LIM); _el('orelha2', (.105, .085, .150), (s * .600, y - .010, .02), PRATA2(), v, LIM)
    _el('cabeca', (.50, .115, .53), (0, y, -.06), a, v, LIM, 40); C = [(-.46, .30), (-.56, .74), (-.30, .52), (0, .82), (.30, .52), (.56, .74), (.46, .30)]; _pr('coroa', C, y - .13, y + .02, a, v, LIM); _pr('coroa2', [(-.47, .28), (-.47, .39), (.47, .39), (.47, .28)], y - .16, y, PRATA3(), v, LIM)
    for x, z in ((-.56, .77), (0, .85), (.56, .77)): _el('bola', (.065, .065, .065), (x, y - .07, z), PRATA3(), v, LIM, 16)
    for x in (-.28, 0, .28): _el('joia', (.045, .03, .045), (x, y - .165, .335), k, v, LIM, 14)
    for s in (-1, 1): _el('olho', (.060, .03, .085), (s * .18, y - .112, .08), k, v, LIM, 18); _el('brilho', (.018, .02, .024), (s * .18 - .02, y - .140, .115), PRATA3(), v, LIM, 10); tubo('sob', [(s * .08, y - .115, .205), (s * .19, y - .120, .245), (s * .30, y - .090, .205)], .024, k, 8, v)
    _el('nariz', (.085, .085, .075), (0, y - .115, -.04), PRATA3(), v, LIM, 18)
    for s in (-1, 1): B_ = [(s * .02, y - .125, -.155), (s * .13, y - .125, -.185), (s * .25, y - .095, -.165), (s * .34, y - .060, -.09), (s * .355, y - .045, -.03)]; tubo('big', [tuple(q) for q in catm([list(q) for q in B_], 14)], .040, PRATA3(), 10, v)
    tubo('boca', [(-.09, y - .118, -.275), (0, y - .118, -.305), (.09, y - .118, -.275)], .016, k, 8, v); _el('barbi', (.13, .07, .13), (0, y - .075, -.46), PRATA3(), v, LIM, 18)
def cara_aguia(v, y=-.095):
    """our own modern coin: a bird with open wings, a star ring and 25"""
    a, b = PRATA(), PRATA3(); k = ESCM()
    for s in (-1, 1):
        for i in range(5): t = i / 4.; P = [(s * .08, .20 - .10 * t), (s * (.40 + .24 * (1 - t)), .42 - .42 * t), (s * (.46 + .24 * (1 - t)), .30 - .42 * t), (s * .10, .02 - .10 * t)]; _pr('pena', P if s > 0 else P[::-1], y - .035 - .012 * (4 - i), y + .02, (a, b)[i % 2], v)
    _el('corpo', (.17, .09, .30), (0, y, -.02), a, v); _el('cab', (.115, .10, .115), (.02, y - .02, .36), b, v, 9., 20); _pr('bico', [(.10, .40), (.24, .34), (.10, .31)], y - .08, y, k, v); _el('ol', (.022, .03, .022), (.055, y - .105, .385), k, v, 9., 10); _pr('cauda', [(-.10, -.24), (-.19, -.50), (0, -.44), (.19, -.50), (.10, -.24)], y - .05, y + .02, b, v)
    for i in range(11): an = math.radians(-60 + i * 30 + 90); X, Z = .80 * math.cos(an), .80 * math.sin(an); _pr('est', [(X + (.052 if j % 2 == 0 else .021) * math.cos(j * math.pi / 5 + math.pi / 2), Z + (.052 if j % 2 == 0 else .021) * math.sin(j * math.pi / 5 + math.pi / 2)) for j in range(10)][::-1], y - .03, y + .02, b, v) if Z > -.55 else None
    from pecas3 import letreiro; o = letreiro('25', (0, y - .012, -.70), .30, '#E8F0FA', pai=v, px=0.01, esp=.05); o.data.materials.clear(); o.data.materials.append(b)
def moeda(p=(0, 0, 0), rot=(0, 0, 0), s=1., R=1., linhas=False, rosto='rei', pai=None, contas=True, n=120, NS=24):
    """coin of radius 1 (times s), face towards -y, axis = y. R < 1 = shaved. linhas = lines round the edge ('liso' = smooth edge), in NS separate arcs (returned) that can be hidden one by one"""
    v = vazio('moeda', p, pai); v.rotation_euler = rot; v.scale = (s,) * 3; e = .105; B0 = R if not linhas else .950; f = PRATA2(); R90_ = (math.pi / 2, 0, 0); segs = []
    if R > .94: torno('disco', [(.001, e), (.86, e), (.885, e + .028), (B0 - .015, e + .028), (B0, e + .012), (B0, -e - .012), (B0 - .015, -e - .028), (.885, -e - .028), (.86, -e), (.001, -e)], (0, 0, 0), None, R90_, 120, v, [f, PRATA3() if not linhas else PRATA()], [0, 1, 1, 1, 1, 1, 1, 1, 0])
    else: torno('disco', [(.001, e), (R - .01, e), (R, e - .01), (R, -e + .01), (R - .01, -e), (.001, -e)], (0, 0, 0), None, R90_, 120, v, [f, PRATA3()], [0, 1, 1, 1, 0])
    if contas and R > .94: [esfera('conta', .030, (.835 * math.cos(a), -e - .004, .835 * math.sin(a)), PRATA(), v, 10) for a in np.arange(48) * math.pi / 24]
    (cara_rei(v, R) if rosto == 'rei' else cara_aguia(v))
    if linhas:
        m = PRATA3(); k = n // NS; lis = linhas == 'liso'
        for g in range(NS):
            V = []; F_ = []
            for i in range(k):
                a0 = 2 * math.pi * (g * k + i) / n; d = 2 * math.pi / n; Pf = [(a0 + d * u, 1.0 if lis else w) for u, w in ((0, .945), (.12, 1.0), (.56, 1.0), (.68, .945), (1, .945))]; j0 = len(V)
                for a, r in Pf: V += [(r * math.cos(a), y, r * math.sin(a)) for y in (-e - .026, e + .026)] + [(.93 * math.cos(a), y, .93 * math.sin(a)) for y in (-e - .026, e + .026)]
                for j in range(4): q = j0 + 4 * j; F_ += [(q, q + 1, q + 5, q + 4), (q + 2, q, q + 4, q + 6), (q + 1, q + 3, q + 7, q + 5)]
            segs.append(malha('linha', V, F_, m, pai=v))
    return v, segs
def some(objs, quando, q0):
    """hide each object from its own frame on"""
    for o, q in zip(objs, quando): [(setattr(o, 'hide_render', h), o.keyframe_insert('hide_render', frame=a)) for a, h in ((q0 - 3, False), (int(q), True))]
def aparas(p, n, raio, alt, seed=1, s=1.):
    """heap of thin silver curls"""
    r = rg(seed); m = PRATA3(); base = []
    for j in range(6): t = np.linspace(0, r.uniform(3.5, 6.5), 14); R_ = .020 + .004 * t; V = [(R_[i] * math.cos(t[i]), y, R_[i] * math.sin(t[i])) for i in range(14) for y in (-.012, .012)]; base.append(malha('apara', V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(13)], m, liso=True)); base[-1].location = (0, 0, -50)
    v = vazio('aparas', p); v.scale = (s,) * 3
    for i in range(n): a = r.uniform(0, 6.28); d = raio * math.sqrt(r.random()); o = base[i % 6].copy(); o.location = (d * math.cos(a), d * math.sin(a), alt * max(0, 1 - d / raio) * r.uniform(.35, 1.) + .015); o.rotation_euler = tuple(r.uniform(0, 6.28, 3)); o.scale = (r.uniform(.7, 1.3),) * 3; liga(o, v)
    return v
# ---------------------------------------------------------------- barber shop
def xadrez_p(nome, x0, x1, y0, y1, t=.5, a='#F4EFE6', b='#3E8E94', z=0.):
    V, F_, mi = [], [], []
    for i, x in enumerate(np.arange(x0, x1, t)):
        for j, y in enumerate(np.arange(y0, y1, t)): k = len(V); V += [(x, y, z), (x + t, y, z), (x + t, y + t, z), (x, y + t, z)]; F_.append((k, k + 1, k + 2, k + 3)); mi.append((i + j) % 2)
    malha(nome, V, np.array(F_), None, [(q[0], q[1]) for q in V], mi=mi, mats=[mtex(nome + 'a', 'marmore', (.7, .7), rug=.28, esp=.5, tinta=a, cor_mul=1.12), mtex(nome + 'b', 'marmore', (.7, .7), rug=.28, esp=.5, tinta=b, cor_mul=1.12)])
def frasco(p, cor, k=0, s=1., pai=None):
    """bottle with a label and a stopper (4 shapes)"""
    v = vazio('fr', p, pai); v.scale = (s,) * 3; P = [[(.001, 0), (.055, 0), (.060, .02), (.058, .16), (.022, .21), (.020, .27), (.028, .275), (.028, .285)], [(.001, 0), (.07, 0), (.075, .05), (.06, .11), (.022, .15), (.020, .21), (.03, .215)], [(.001, 0), (.045, 0), (.048, .02), (.046, .24), (.020, .28), (.020, .32), (.026, .325)], [(.001, 0), (.065, 0), (.065, .15), (.055, .17), (.030, .18), (.030, .22)]][k % 4]
    torno('v', P, (0, 0, 0), mat('vid' + cor, cor, rug=.12, esp=.9, emi=.12), n=26, pai=v); torno('r', [(P[2][0] + .003, P[2][1] + .03), (P[2][0] + .003, P[3][1] - .04 if k % 4 != 1 else .09)], (0, 0, 0), mat('rot_f', '#FFF6E0', rug=.8), n=26, pai=v) if k % 4 != 1 else None; esfera('t', .030, (0, 0, P[-1][1] + .02), mat('rolha' + str(k % 2), ('#E0A83E', '#C8483A')[k % 2], rug=.4, met=.2), v, 14); return v
def poste_b(p, s=1., q0=0, q1=100):
    """barber pole: turning red, white and blue stripes in glass, brass caps"""
    v = vazio('poste', p); v.scale = (s,) * 3; l = JO.LATAO(); n, m = 48, 60; V = [(.10 * math.cos(2 * math.pi * i / n), .10 * math.sin(2 * math.pi * i / n), .9 * j / m) for j in range(m + 1) for i in range(n)]; F_, mi = [], []
    for j in range(m):
        for i in range(n): F_.append((j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i)); u = (i / n + j / m * 2.2) % 1; mi.append(0 if u < .25 else 1 if u < .5 else 2 if u < .75 else 1)
    o = malha('listras', V, np.array(F_), None, liso=True, mi=mi, pai=v, mats=[mat('lv', '#E8322E', rug=.3, emi=.15), mat('lb', '#FFFFFF', rug=.3, emi=.15), mat('la', '#2E62C8', rug=.3, emi=.15)]); chaves(o, 'rotation_euler', [(q0 - 2, (0, 0, 0)), (q1 + 2, (0, 0, .10 * (q1 - q0 + 4)))])
    for z, g in ((-.02, -1), (.92, 1)): torno('tampa', [(.12, 0), (.14, .03 * g), (.14, .09 * g), (.10, .14 * g), (.05, .20 * g), (.001, .24 * g)], (0, 0, z), l, n=30, pai=v)
    caixa('sup', (.06, .20, .05), (0, .16, .97), l, pai=v, bis=.01); caixa('sup', (.06, .20, .05), (0, .16, -.05), l, pai=v, bis=.01); return v
def cadeira_b(p=(0, 0, 0), rot=0., cor='#D8322E'):
    """old barber chair: enamel base, chrome, red leather. Seat at z = .62, faces -y"""
    v = vazio('cadb', p); v.rotation_euler = (0, 0, rot); br = mat('esmalte_b', '#F6F1E8', rug=.25, esp=.6); cr = PRATA(); co = mat('couro_v', cor, rug=.38, esp=.5)
    torno('base', [(.001, .02), (.36, .02), (.38, .05), (.34, .09), (.16, .14), (.11, .22), (.10, .44), (.16, .48), (.001, .49)], (0, 0, 0), br, n=40, pai=v); torno('anel', [(.385, .0), (.40, .03), (.385, .06)], (0, 0, 0), cr, n=40, pai=v); caixa('ass0', (.74, .70, .08), (0, 0, .52), br, pai=v, bis=.03); almof('ass', (.68, .66, .15), (0, -.01, .60), co, .06, pai=v)
    almof('enc', (.66, .16, .66), (0, .34, 1.02), co, .06, (-.12, 0, 0), v); caixa('enc0', (.72, .07, .72), (0, .43, 1.02), br, (-.12, 0, 0), pai=v, bis=.03)
    for s in (-1, 1): almof('bra', (.12, .56, .10), (s * .42, -.02, .88), co, .04, pai=v); tubo('brt', [(s * .42, .20, .52), (s * .42, .20, .84)], .035, cr, 12, v); tubo('brt', [(s * .42, -.22, .52), (s * .42, -.22, .84)], .035, cr, 12, v); esfera('bol', .055, (s * .42, -.32, .88), cr, v, 16)
    tubo('pe', [(-.20, -.32, .50), (-.20, -.62, .22), (.20, -.62, .22), (.20, -.32, .50)], .030, cr, 12, v); caixa('ped', (.46, .20, .05), (0, -.64, .20), cr, (.35, 0, 0), pai=v, bis=.015); return v
def janela_r(p, w, h, rot=0., cor='#8A5A3A', travessas=2, forca=1.5, ceu_='#CFE8FA'):
    """window with daylight behind it"""
    v = vazio('jan', p); v.rotation_euler = (0, 0, rot); m = MADR(cor, 1.5); caixa('luz', (w, .02, h), (0, .05, 0), mat('dia' + ceu_, ceu_, emi=forca), pai=v, bis=0)
    for s in (-1, 1): caixa('b', (.11, .16, h + .22), (s * (w / 2 + .05), 0, 0), m, pai=v, bis=.02, eixo=2); caixa('b', (w + .3, .18, .11), (0, 0, s * (h / 2 + .05)), m, pai=v, bis=.02, eixo=0)
    [caixa('t', (.05, .08, h), (-w / 2 + w * (i + 1) / (travessas + 1), 0, 0), m, pai=v, bis=.01, eixo=2) for i in range(travessas)]; caixa('t', (w, .08, .05), (0, 0, h * .12), m, pai=v, bis=.01, eixo=0); caixa('peit', (w + .5, .30, .07), (0, -.08, -h / 2 - .12), m, pai=v, bis=.02, eixo=0); return v
def sala(x0, x1, y1, h, parede_m, piso='madeira', lambri=None, teto='#F6EBDA', forro=True, y0=-7.):
    """plain room: floor, back wall, side walls, wainscot, cornice, ceiling"""
    if piso == 'madeira': caixa('subpiso', (x1 - x0 + 2, y1 - y0 + 1, .1), ((x0 + x1) / 2, (y0 + y1) / 2, -.09), mat('subpiso', '#4A2E1E', rug=1.), bis=0); [caixa('tb', (.306, y1 - y0, .06), (x, (y0 + y1) / 2, -.03), MADR('#C89A72', 1.45), bis=.004, eixo=1) for x in np.arange(x0 - .3, x1 + .3, .31)]
    caixa('par', (x1 - x0 + .4, .2, h), ((x0 + x1) / 2, y1 + .1, h / 2), parede_m, bis=0, eixo=0); [caixa('pl', (.2, y1 - y0, h), (x, (y0 + y1) / 2, h / 2), parede_m, bis=0, eixo=1) for x in (x0 - .1, x1 + .1)]
    if lambri: INT.painel(x0, x1, y1, 1.05, m=lambri)
    INT.perfil((x0, y1, h - .3), (x1, y1, h - .3), [(0, 0), (.05, .03), (.08, .12), (.20, .20), (.22, .30), (0, .30)], mat('sanca', '#F4E6D0', rug=.7))
    if forro: caixa('forro', (x1 - x0 + .4, y1 - y0, .1), ((x0 + x1) / 2, (y0 + y1) / 2, h + .05), mat('forro', teto, rug=.9), bis=0)
def barbearia(q0, q1, cadeira_=True, espelho=True, amb=.75):
    """barber shop: back wall y = 2.7, window on the left, mirror and bottles, pole, chair at (0, .4)"""
    mundo('ceu4_dia', amb='#D6E2FA', forca=amb, chao='#C8A08A'); sol((.55, .60, -.62), 2.4, '#FFE6C0'); sala(-3.6, 3.8, 2.7, 3.5, mat('par_barb', '#F2C95E', rug=.85, esp=.1), 'x', MADR('#3E8E94', 1.7)); xadrez_p('ladr', -4.5, 5., -7, 3., .5)
    [setattr(o, 'visible_shadow', False) for o in bpy.data.objects if o.name.startswith(('forro', 'pl'))]
    if espelho:
        INT.moldura((.55, 2.58, 2.02), 1.9, 1.25, .12, tela=(_liso('espelho', '#9CC4DC', '#DDF2FC', .12), (0, 0, 1, 1))); [caixa('rx', (.10, .01, 1.5), (.2 + i * .28, 2.545, 2.02), mat('rx', '#F6FDFF', rug=.2, emi=.4), (0, .5, 0), bis=0) for i in range(2)]
        m = MADR('#A8643E', 1.6); caixa('banc', (2.7, .46, .08), (.55, 2.42, 1.12), m, bis=.02, eixo=0); [caixa('prat', (.8, .24, .05), (-1.55, 2.56, z), m, bis=.015, eixo=0) for z in (1.55, 2.05)]
        C = ('#3EB8A8', '#E8743A', '#8A5AC8', '#4A90E0', '#E8B83E', '#D84A6A'); [frasco((-.62 + i * .21, 2.38 - .05 * (i % 2), 1.16), C[i % 6], i, 1.15) for i in range(5)]; [frasco((1.25 + i * .19, 2.40, 1.16), C[(i + 2) % 6], i + 1, 1.1) for i in range(4)]; [frasco((-1.84 + i * .20, 2.56, z), C[(i * 2 + int(z * 10)) % 6], i + int(z), 1.) for i in range(4) for z in (1.575, 2.075)]
        [almof('toalha', (.34, .24, .07), (.55, 2.36, 1.20 + i * .07), mat('toa%d' % i, ('#FFFFFF', '#8AD0E8', '#FFFFFF')[i], rug=.95), .03) for i in range(3)]
    janela_r((-2.35, 2.62, 2.0), 1.15, 1.35); poste_b((2.55, 2.35, 1.35), 1.25, q0, q1); INT.moldura((3.2, 2.6, 2.1), .5, .7, .07, tela=(mat('quadro_b', '#5A8AC8', rug=.6), (0, 0, 1, 1)))
    for x in (-1.2, 1.6): torno('lust', [(.02, .5), (.02, .22), (.05, .20), (.20, .02), (.22, 0), (.19, .01), (.001, .16)], (x, .9, 2.95), mat('lust', '#2F7A6E', rug=.4, esp=.5), n=32); esfera('lamp', .085, (x, .9, 2.98), mat('lampb', '#FFE9B0', emi=5.), None, 16); luz((x, .7, 2.75), 34, '#FFE0B0', .3)
    luz((-1.8, -2.6, 2.6), 120, '#FFF4E4', 1.); luz((2.6, -2.2, 2.), 46, '#CFE0FF', .8)
    if cadeira_: cadeira_b((0, .4, 0))
def capa_b(p, s=1., q0=0, q1=1):
    """striped barber cape: hangs from a collar over whoever sits in the chair"""
    n, k = 60, 9; V, F_, mi = [], [], []
    for j in range(k):
        t = j / (k - 1.)
        for i in range(n): a = 2 * math.pi * i / n; r = .20 + .42 * t ** .75 + .030 * t * math.sin(a * 9); V.append((r * 1.12 * math.cos(a), r * .80 * math.sin(a) - .05 * t, -.62 * t ** 1.25))
    for j in range(k - 1):
        for i in range(n): F_.append((j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i)); mi.append((i // 5) % 2)
    o = malha('capa', V, np.array(F_), None, liso=True, mi=mi, mats=[mat('capa1', '#FFFFFF', rug=.9), mat('capa2', '#F28A8A', rug=.9)]); o.location = p; o.scale = (s,) * 3; torno('gola', [(.20, -.02), (.235, .0), (.225, .06), (.19, .07)], p, mat('capa1', '#FFFFFF', rug=.9), n=40).scale = (s * 1.12, s * .8, s); return o
def espuma_b(P, raio, m=None, seed=2, pai=None):
    """lather: soft white blobs on world points"""
    r = rg(seed); m = m or mat('espuma', '#FFFFFF', rug=.7, emi=.12); [esfera('esp', raio * r.uniform(.75, 1.25), tuple(np.array(p) + r.uniform(-.3, .3, 3) * raio), m, pai, 14) for p in P]
def bancada(z=.86, x=0., w=2.1, d=.62, y=.0, pano=True):
    """work bench in front of the lens, with a cloth"""
    m = MADR('#B8764A', 1.6); caixa('tampo', (w, d, .09), (x, y, z - .045), m, bis=.02, eixo=0); caixa('saia', (w - .1, .05, .20), (x, y - d / 2 + .06, z - .19), m, bis=.01, eixo=0); [caixa('pern', (.10, .10, z), (x + s * (w / 2 - .1), y + t * (d / 2 - .08), z / 2), m, bis=.02, eixo=2) for s in (-1, 1) for t in (-1, 1)]
    if pano: almof('pano', (w * .55, d * .82, .035), (x + .1, y, z + .010), mat('pano_v', '#3A5AA8', rug=.95), .012)
def suporte(p, s=1., pai=None):
    """little brass stand that holds a coin upright (coin radius s)"""
    l = JO.LATAO(); v = vazio('sup', p, pai); torno('b', [(.001, .0), (.42 * s, .0), (.44 * s, .03 * s), (.36 * s, .09 * s), (.10 * s, .15 * s), (.001, .15 * s)], (0, 0, 0), l, n=36, pai=v); [tubo('g', [(math.sin(a) * s * 1.04, y * s, (1.10 - math.cos(a) * 1.04) * s) for a in np.linspace(-.62, .62, 12)], .030 * s, l, 10, v) for y in (-.16, .16)]; return v
# ---------------------------------------------------------------- bakery
def pao(p, k=0, s=1., rot=0., pai=None):
    """bread: 0 round loaf, 1 long loaf, 2 bun, 3 pretzel"""
    v = vazio('pao', p, pai); v.scale = (s,) * 3; v.rotation_euler = (0, 0, rot); m = bpy.data.materials.get('crosta')
    if not m: g = No('crosta'); a = g.ru(g.tc.outputs['Object'], 5., 4, .6); b = g.ru(g.tc.outputs['Object'], 40., 3, .6); c = g.mi(g.fx(a, .35, .65), '#B8662A', '#E09A48'); c = g.mi(g.fx(b, .60, .75, 0, .5), c, '#F6D08A'); g.relevo(b, .3, .01); m = g.fim(c, .55, .35)
    cl = mat('miolo_p', '#FBE4B0', rug=.8)
    if k == 0: esfera('p', (.20, .20, .13), (0, 0, .10), m, v, 26); [tubo('r', [(x, -.13 + abs(x), .19 - abs(x) * .25), (x, 0, .235 - abs(x) * .25), (x, .13 - abs(x), .19 - abs(x) * .25)], .014, cl, 8, v) for x in (-.08, 0, .08)]
    elif k == 1: esfera('p', (.34, .095, .085), (0, 0, .075), m, v, 26); [tubo('r', [(x - .03, -.05, .135), (x, 0, .160), (x + .03, .05, .135)], .012, cl, 8, v) for x in np.linspace(-.2, .2, 5)]
    elif k == 2: esfera('p', (.10, .10, .08), (0, 0, .07), m, v, 20); esfera('c', (.03, .03, .02), (0, 0, .15), mat('cereja', '#E8322E', rug=.3), v, 12)
    else: tubo('p', [(.17 * math.sin(2 * t) * (1 + .0 * t), 0, .19 + .16 * math.sin(3 * t + .5) * .9) for t in np.linspace(0, 2 * math.pi, 40)], .034, m, 12, v)
    return v
def padaria(q0, q1):
    """bakery: back wall y = 3, counter y = .75 (top z = 1.0), shelves with bread, brick oven on the right"""
    mundo('ceu4_dia', amb='#FFE9D0', forca=.75, chao='#C88A5A'); sol((-.5, .62, -.62), 2.2, '#FFE2B4'); sala(-4., 4., 3., 3.6, mat('par_pad', '#F6DDB4', rug=.9, esp=.1), 'madeira', None); [setattr(o, 'visible_shadow', False) for o in bpy.data.objects if o.name.startswith(('forro', 'pl'))]
    m = MADR('#A8643E', 1.7); r = rg(4)
    for i, z in enumerate((1.45, 1.98, 2.50)):
        caixa('prat', (3.6, .42, .06), (-1.6, 2.76, z), m, bis=.015, eixo=0); x = -3.25
        while x < 0: k = int(r.integers(0, 4)) if i else int(r.integers(0, 2)); pao((x + .15, 2.70, z + .03), k, 1.05, r.uniform(-.3, .3) if k != 3 else 0.); x += (.46, .74, .30, .46)[k]
    [caixa('mao', (.05, .3, 1.6), (x, 2.8, 2.0), m, bis=.01, eixo=2) for x in (-3.4, -1.6, .2)]
    tj = mtex('tij_f', 'tijolo', (.9, .9), alt='tijolo', fb=.5, rug=.9, tinta='#E0906A', cor_mul=1.3); caixa('forno', (2.6, .8, 3.6), (2.5, 2.75, 1.8), tj, bis=.02, eixo=0); caixa('fpr', (2.0, .35, .12), (2.5, 2.25, 1.12), tj, bis=.02, eixo=0)
    A = [(2.5 + .62 * math.cos(a), 1.20 + .62 * math.sin(a)) for a in np.linspace(0, math.pi, 18)]; malha('boca_f', [(x, 2.33, z) for x, z in A], [tuple(range(18))[::-1]], mat('fogo_f', '#FF9A3E', emi=2.2)); [caixa('arc', (.17, .16, .26), (2.5 + .74 * math.cos(a), 2.32, 1.20 + .74 * math.sin(a)), tj, (0, -a + math.pi / 2, 0), bis=.02) for a in np.linspace(0.05, math.pi - .05, 11)]; [pao((2.2 + i * .32, 2.27, 1.19), 0, .8) for i in range(3)]; luz((2.5, 1.7, 1.5), 60, '#FF9A4A', .3)
    bz = MADR('#5AA08A', 1.7); caixa('balc', (5.6, .62, .92), (-.3, .95, .46), bz, bis=.02, eixo=0); caixa('tampo', (5.8, .76, .08), (-.3, .93, .98), mtex('marm_p', 'marmore', (.6, .6), rug=.25, esp=.6, tinta='#FFF4E8', cor_mul=1.1), bis=.02); [caixa('alm', (.72, .05, .58), (-2.6 + i * .92, .62, .46), MADR('#4A8A76', 1.7), bis=.03) for i in range(6)]
    c = mat('cesto', '#C8904A', rug=.9); [(torno('ces', [(.20, 0), (.27, .16), (.25, .16), (.19, .02)], (x, .95, 1.02), c, n=26), [pao((x + dx, .95 + dy, 1.06 + dz), 2, 1.1) for dx, dy, dz in ((-.10, 0, 0), (.10, .03, 0), (0, -.09, .02), (0, .05, .09))]) for x in (-1.75, 1.75)]
    [(tubo('cl', [(x, 1.1, 3.6), (x, 1.1, 2.9)], .012, mat('fio', '#2A2630'), 6), torno('cp', [(.02, .16), (.05, .15), (.20, 0), (.18, .0), (.001, .12)], (x, 1.1, 2.78), mat('lustp', '#C8483A', rug=.4, esp=.5), n=30), esfera('lamp', .075, (x, 1.1, 2.80), mat('lampb', '#FFE9B0', emi=5.), None, 14), luz((x, .7, 2.5), 34, '#FFDDA8', .3)) for x in (-1.6, 1.0)]; luz((0, -2.8, 2.7), 130, '#FFF0DC', 1.2); luz((-2.8, -1.4, 1.8), 40, '#CFE0FF', .8)
# ---------------------------------------------------------------- the rich barber's home
def casa_b(q0, q1, cor='damasco_az'):
    mundo('ceu4_dia', amb='#DCE4FF', forca=.72, chao='#C89A8A'); sol((.5, .62, -.6), 2.2, '#FFE6C0'); pr = mtex('par_casa', cor, (.5, .5), alt=cor, fb=.2, rug=.85, esp=.1, cor_mul=1.25); sala(-3.4, 3.4, 2.4, 3.5, pr, 'madeira', MADR('#F2E8DA', 1.5)); [setattr(o, 'visible_shadow', False) for o in bpy.data.objects if o.name.startswith(('forro', 'pl'))]
    janela_r((-2.2, 2.32, 2.05), 1.1, 1.4, cor='#F2E8DA'); luz((-1.8, -2.6, 2.6), 120, '#FFF4E4', 1.); luz((2.2, -2.2, 2.), 50, '#FFE0C0', .8); tp = mat('tapete', '#C8323E', rug=.95); cil('tap', 1.5, .03, (0, .2, .016), tp, n=60); torno('tap2', [(1.36, .02), (1.44, .035), (1.40, .036), (1.32, .035)], (0, .2, 0), mat('tap2', '#FFD27A', rug=.9), n=60)
def banheira(p=(0, 0, 0), s=1.):
    """claw-foot bathtub, all silver. Long axis = x"""
    v = vazio('banh', p); v.scale = (s,) * 3; m = PRATA(); K = []
    for z, a, b in ((.22, .40, .20), (.26, .56, .28), (.40, .68, .34), (.62, .75, .375), (.74, .78, .40), (.77, .86, .46), (.80, .88, .47), (.81, .84, .44), (.78, .76, .38), (.55, .70, .33), (.34, .58, .26), (.31, .3, .14), (.31, .01, .01)): K.append([(a * np.sign(math.cos(t)) * abs(math.cos(t)) ** .8, b * np.sign(math.sin(t)) * abs(math.sin(t)) ** .8, z + (.10 * max(0, math.cos(t)) ** 3 if z > .5 else 0)) for t in np.linspace(0, 2 * math.pi, 56, endpoint=False)])
    n = 56; V = [q for r in K for q in r]; malha('cuba', V, np.array([(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(K) - 1) for i in range(n)]), m, liso=True, pai=v)
    for x in (-.48, .48):
        for y in (-.24, .24): esfera('pata', (.075, .075, .06), (x, y, .055), JO.LATAO(), v, 16); tubo('pp', [(x, y, .08), (x * 1.08, y * 1.1, .16), (x * .92, y * .9, .30)], .045, JO.LATAO(), 12, v)
    tubo('torn', [(-.80, 0, .62), (-.92, 0, .66), (-.92, 0, 1.08), (-.74, 0, 1.12), (-.70, 0, 1.02)], .035, JO.LATAO(), 14, v); [esfera('reg', .05, (-.92, y, .95), mat('reg%d' % (y > 0), ('#3E76D8', '#E8322E')[y > 0], rug=.3), v, 14) for y in (-.11, .11)]; return v
def privada(p=(0, 0, 0), rot=0., s=1., m=None, tampa=True, claro=False):
    """old high-tank toilet, all silver. Faces -y, seat at z = .46"""
    v = vazio('priv', p); v.rotation_euler = (0, 0, rot); v.scale = (s,) * 3; m = m or PRATA(); l = PRATA3() if claro else JO.LATAO(); sd = MADR('#F2DCB4', 1.6) if claro else MADR('#8A4A2A', 1.5); K = []; n = 48
    for z, a, b, yc in ((.0, .17, .22, .08), (.05, .17, .22, .08), (.12, .12, .16, .06), (.24, .13, .18, .03), (.36, .22, .29, -.03), (.42, .245, .32, -.05), (.45, .255, .33, -.05), (.455, .20, .26, -.05), (.36, .16, .21, -.05), (.30, .01, .01, -.05)): K.append([(a * math.cos(t), yc + b * math.sin(t) * (1.08 if math.sin(t) < 0 else .92), z) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)])
    malha('bacia', [q for r in K for q in r], np.array([(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(K) - 1) for i in range(n)]), m, liso=True, pai=v); o = torno('assento', [(.165, -.02), (.255, -.02), (.265, 0), (.255, .022), (.18, .022), (.165, 0), (.165, -.02)], (0, -.05, .475), sd, n=48, pai=v); o.scale = (1., 1.28, 1.)
    if tampa: o = cil('tampa', .255, .035, (0, .30, .74), sd, (math.pi / 2 - .12, 0, 0), 48, pai=v); o.scale = (1, 1.15, 1)
    tubo('cano', [(0, .34, .34), (0, .42, .40), (0, .42, 1.62)], .040, l, 14, v); almof('caixa', (.62, .24, .36), (0, .42, 1.80), m, .05, pai=v); caixa('cx2', (.68, .28, .05), (0, .42, 1.99), m, pai=v, bis=.015); tubo('corr', [(.27, .30, 1.72), (.27, .30, 1.22)], .010, l, 8, v); esfera('puxa', (.035, .035, .06), (.27, .30, 1.17), mat('puxa', '#E8322E', rug=.4), v, 14); return v
# ---------------------------------------------------------------- king
def coroa3(p, s=1., pai=None):
    v = vazio('coroa', p, pai); v.scale = (s,) * 3; o = INT.OURO(); n = 60; V = [(math.cos(2 * math.pi * i / n) * (1.0 + .10 * t), math.sin(2 * math.pi * i / n) * (1. + .10 * t), [0, .45 + .45 * abs(math.cos(5 * math.pi * i / n)) ** 1.6][t]) for t in (0, 1) for i in range(n)]; x = malha('cor', V, np.array([(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]), o, liso=True, pai=v); d = x.modifiers.new('s', 'SOLIDIFY'); d.thickness = .10; torno('b', [(.98, 0), (1.10, .02), (1.10, .16), (.98, .18)], (0, 0, 0), o, n=60, pai=v); [esfera('j', .09, (1.10 * math.cos(a), 1.10 * math.sin(a), .09), mat('joia%d' % (i % 3), ('#E8322E', '#3E8AE8', '#3EB86A')[i % 3], rug=.15, esp=.9, emi=.2), v, 14) for i, a in enumerate(np.arange(10) * math.pi / 5)]; [esfera('pt', .10, (1.10 * math.cos(a), 1.10 * math.sin(a), .97), o, v, 14) for a in np.arange(5) * 2 * math.pi / 5]; return v
def trono(q0, q1):
    """throne room: gallery wall, red carpet, throne on two steps at (0, 1.9), banners"""
    INT.galeria(); mundo('ceu4_dia', amb='#E0DCFF', forca=.72, chao='#C89A8A'); sol((.4, .66, -.62), 2.0, '#FFE6C0'); caixa('tapv', (1.9, 9, .03), (0, -2.2, .016), mat('tapv', '#B8202E', rug=.95), bis=.005); [caixa('tapb', (.10, 9, .034), (s * .90, -2.2, .018), INT.OURO(), bis=.004) for s in (-1, 1)]; pd = mtex('degrau', 'marmore', (.5, .5), rug=.3, esp=.5, tinta='#F4E8E0', cor_mul=1.1); caixa('d1', (3.4, 2.2, .16), (0, 2.5, .08), pd, bis=.02); caixa('d2', (2.6, 1.7, .16), (0, 2.7, .24), pd, bis=.02)
    o = INT.OURO(); r = mat('velud_t', '#C8202E', rug=.85); v = vazio('tr', (0, 2.75, .32)); almof('as', (.84, .70, .16), (0, 0, .46), r, .06, pai=v); caixa('ab', (.96, .80, .14), (0, 0, .34), o, pai=v, bis=.03); [torno('pe', [(.05, 0), (.07, .05), (.04, .12), (.06, .28)], (x, y, 0), o, n=18, pai=v) for x in (-.40, .40) for y in (-.32, .32)]; almof('en', (.80, .14, 1.05), (0, .36, 1.06), r, .06, pai=v); [torno('co', [(.055, 0), (.055, 1.35), (.08, 1.40), (.09, 1.47), (.05, 1.55), (.001, 1.57)], (s * .47, .38, .30), o, n=20, pai=v) for s in (-1, 1)]; caixa('top', (.98, .14, .14), (0, .38, 1.66), o, pai=v, bis=.03); coroa3((0, .38, 1.76), .20, v); [almof('br', (.13, .62, .10), (s * .47, .02, .78), r, .04, pai=v) for s in (-1, 1)]; [esfera('bb', .085, (s * .47, -.30, .78), o, v, 18) for s in (-1, 1)]
    for s in (-1, 1):
        P = [(-.42, 0), (.42, 0), (.42, -2.2), (0, -2.55), (-.42, -2.2)]; malha('band', [(s * 2.55 + x, 3.72 + .03 * math.sin(x * 9), 4.5 + z) for x, z in P], [(0, 1, 2, 3, 4)], mat('band', '#2E56B8', rug=.9)); [caixa('bb', (.9, .06, .06), (s * 2.55, 3.72, 4.52), o, bis=.01)]; cr = _pr('bcr', [(-.24, -.12), (-.28, .16), (-.12, .04), (0, .20), (.12, .04), (.28, .16), (.24, -.12)], -.02, .01, o, None); cr.location = (s * 2.55, 3.68, 3.25)
    luz((0, -2.4, 3.2), 170, '#FFF0DC', 1.2); luz((-2.6, -.8, 2.2), 60, '#CFD8FF', .8)
# ---------------------------------------------------------------- old street
def sobrado(p, w=3.4, d=4., h=3.9, rot=0., cor='#F6E6C8', tel='#C8562E', seed=0, porta_=True):
    """half-timbered house, front face at local y = -d/2"""
    v = vazio('sob', p); v.rotation_euler = (0, 0, rot); r = rg(seed); m = mtex('reb' + cor, 'marmore', (.4, .4), alt='marmore', fb=.35, rug=.95, esp=.1, tinta=cor, cor_mul=1.15); b = VIGA(); caixa('corpo', (w, d, h), (0, 0, h / 2), m, pai=v, bis=.02); caixa('an2', (w + .3, d + .3, h * .46), (0, 0, h * .77), m, pai=v, bis=.02); y = -d / 2 - .17; y0 = -d / 2 - .03
    for z in (h * .54, h * .76, h): caixa('v', (w + .4, .12, .16), (0, y, z), b, pai=v, bis=.02, eixo=0)
    for x in np.linspace(-w / 2 - .06, w / 2 + .06, 5): caixa('v', (.14, .10, h * .46), (x, y, h * .77), b, pai=v, bis=.02, eixo=2)
    for s in (-1, 1): caixa('v', (.12, .08, h * .52), (s * w * .375, y + .01, h * .77), b, (0, s * .62, 0), pai=v, bis=.02, eixo=2); caixa('v', (.16, .10, h * .54), (s * w / 2, y0, h * .27), b, pai=v, bis=.02, eixo=2)
    mv = mat('jan_n', '#5A86A8', rug=.15, esp=.8, emi=.10); J = [(0, h * .80, .62, .74)] + [(w * .27, h * .27, .70, .80)]
    for x, z, a, c in J: yy = y if z > h * .5 else y0; caixa('jv', (a, .05, c), (x, yy - .02, z), mv, pai=v, bis=0); [caixa('jm', (.05, .07, c), (x + e_ * a / 2, yy - .04, z), b, pai=v, bis=.01) for e_ in (-1, 0, 1)]; [caixa('jm', (a + .06, .07, .05), (x, yy - .04, z + e_ * c / 2), b, pai=v, bis=.01) for e_ in (-1, 0, 1)]; [caixa('fol', (.26, .06, c + .06), (x + e_ * (a / 2 + .16), yy - .03, z), MADR(('#3E8A6A', '#4A78B8', '#C8583A')[seed % 3], 1.5), pai=v, bis=.02, eixo=2) for e_ in (-1, 1)]
    if porta_: P_ = MADR(('#C8583A', '#3E7A9A', '#7A5AA8')[seed % 3], 1.6); caixa('pt', (.95, .08, 1.95), (-w * .22, y0 - .02, .98), P_, pai=v, bis=.02, eixo=2); [caixa('ptm', (.12, .14, 2.05), (-w * .22 + s * .54, y0 - .03, 1.02), b, pai=v, bis=.02, eixo=2) for s in (-1, 1)]; caixa('ptm', (1.25, .16, .14), (-w * .22, y0 - .03, 2.08), b, pai=v, bis=.02, eixo=0); esfera('mac', .045, (-w * .22 + .34, y0 - .10, 1.0), JO.LATAO(), v, 12)
    tl = mtex('telha' + tel, 'tijolo', (.8, .8), alt='tijolo', fb=.9, rug=.85, tinta=tel, cor_mul=1.6); X, Y, H_ = w / 2 + .42, d / 2 + .40, w * .62; V = [(-X, -Y, h - .12), (0, -Y, h + H_), (X, -Y, h - .12), (-X, Y, h - .12), (0, Y, h + H_), (X, Y, h - .12)]; o = malha('tel', V, [(0, 1, 4, 3), (1, 2, 5, 4)], tl, [(0, 0), (0, 2.4), (d, 2.4), (d, 0), (0, 2.4), (0, 0), (d, 0), (d, 2.4)], pai=v); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .12
    malha('emp', [(-w / 2 - .15, y + .04, h), (w / 2 + .15, y + .04, h), (0, y + .04, h + H_ * .88)], [(0, 1, 2)], m, [(0, 0), (w, 0), (w / 2, 2)], pai=v); caixa('v', (.13, .10, H_ * .8), (0, y, h + H_ * .4), b, pai=v, bis=.02, eixo=2); caixa('ch', (.5, .5, 1.3), (w * .25, .4, h + H_ * .75), mtex('tij_f', 'tijolo', (.9, .9), alt='tijolo', fb=.5, rug=.9, tinta='#E0906A', cor_mul=1.2), pai=v, bis=.02); return v
def rua(q0, q1, giro=30):
    """old cobbled street along +y: houses on both sides, more behind"""
    ceu(giro); PA.chao('paralele', .30, '#D8C8B8', 300, ('#CFE2F2', 90, 700, .7), 1.15); C = ('#F6E6C8', '#F2C89A', '#E8D8E0', '#CFE0D0', '#F6D8A0'); T_ = ('#C8562E', '#A8483A', '#B86A3A')
    for i in range(6):
        for s in (-1, 1): sobrado((s * (5.4 + .3 * (i % 2)), 2.4 + i * 4.3, 0), 4.0, 4.2, 3.7 + .5 * ((i * 3 + (s > 0)) % 3), -s * math.pi / 2, C[(i * 2 + (s > 0)) % 5], T_[(i + (s > 0)) % 3], i * 2 + (s > 0))
    sobrado((-1.4, 30, 0), 5, 4.5, 5., 0, C[1], T_[0], 1); sobrado((3.4, 31, 0), 4.6, 4.5, 4.4, 0, C[3], T_[1], 2); longe(-3); r = rg(2)
    for x, y in ((-3.0, 1.2), (3.05, 4.6)): IN.barril((x, y, 0), s=1.3)
    N.caixote((3.0, 1.0, 0), (.8, .6, .55), .3); PA.bandeiras((-3.4, 6.5, 4.3), (3.4, 6.5, 4.3), 12); PA.bandeiras((-3.4, 12., 4.4), (3.4, 12., 4.4), 12)
# ---------------------------------------------------------------- the mint
def prensa(p, s=1., gira=None, q0=0, q1=1, moeda_=True):
    """screw press with a big two-ball arm; coin bed at z = .98"""
    v = vazio('prensa', p); v.scale = (s,) * 3; f = mat('ferro_pr', '#3E6A5E', rug=.45, met=.2, esp=.6); l = JO.LATAO(); caixa('base', (1.1, .8, .16), (0, 0, .08), f, pai=v, bis=.03); caixa('corpo', (.62, .55, .62), (0, 0, .46), f, pai=v, bis=.05); caixa('mesa', (.9, .66, .12), (0, 0, .84), f, pai=v, bis=.03); cil('leito', .22, .08, (0, -.02, .94), l, n=36, pai=v, bis=.01); [caixa('col', (.17, .40, 1.1), (x, .06, 1.45), f, pai=v, bis=.04) for x in (-.40, .40)]; caixa('ponte', (1.05, .46, .26), (0, .06, 2.06), f, pai=v, bis=.06); [cil('rb', .035, .04, (x, -.19, z), l, (math.pi / 2, 0, 0), 14, pai=v) for x in (-.40, .40) for z in (1.1, 1.8, 2.06)]
    g = vazio('fuso', (0, 0, 0), v); cil('fuso', .075, 1.3, (0, .06, 2.0), PRATA(), n=20, pai=g); [torno('fio', [(.075, 0), (.095, .02), (.075, .04)], (0, .06, 1.42 + i * .07), PRATA(), n=20, pai=g) for i in range(18)]; cil('cunho', .17, .16, (0, .06, 1.32), l, n=30, pai=g, bis=.02); tubo('barra', [(-.98, .06, 2.62), (.98, .06, 2.62)], .045, PRATA(), 14, g); [esfera('peso', .17, (x, .06, 2.62), mat('peso', '#D8322E', rug=.35, esp=.6), g, 24) for x in (-1.0, 1.0)]
    if gira: chaves(g, 'rotation_euler', [(q, (0, 0, gira(q))) for q in range(q0 - 2, q1 + 3)]); chaves(g, 'location', [(q, (0, 0, gira(q) * -.035)) for q in range(q0 - 2, q1 + 3)])
    return v
def pilha(p, n, s=.13, seed=1, linhas=False, m=None):
    """stack of plain coins (cheap)"""
    r = rg(seed); k = 48; a = np.linspace(0, 2 * np.pi, k, endpoint=False); R_ = np.where(np.arange(k) % 2 == 0, 1., .955) if linhas else np.ones(k); V = np.r_[np.c_[np.cos(a) * R_, np.sin(a) * R_, np.zeros(k)], np.c_[np.cos(a) * R_, np.sin(a) * R_, np.full(k, .26)]] * s; o = malha('mo', V, [tuple(range(k))[::-1], tuple(range(k, 2 * k))] + [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)], None, mats=[PRATA2(), m or PRATA3()], mi=[0, 0] + [1] * k)
    for i in range(n): c = o if i == 0 else o.copy(); c.location = (p[0] + r.normal(0, .06) * s, p[1] + r.normal(0, .06) * s, p[2] + i * .265 * s); c.rotation_euler = (0, 0, r.uniform(0, 6)); (liga(c) if i else None)
def monte_m(p, n, raio, alt, s=.11, seed=2, linhas=True):
    """heap of loose coins"""
    r = rg(seed); k = 40; a = np.linspace(0, 2 * np.pi, k, endpoint=False); R_ = np.where(np.arange(k) % 2 == 0, 1., .95) if linhas else np.ones(k); V = np.r_[np.c_[np.cos(a) * R_, np.sin(a) * R_, np.zeros(k)], np.c_[np.cos(a) * R_, np.sin(a) * R_, np.full(k, .26)]] * s; o = malha('mo', V, [tuple(range(k))[::-1], tuple(range(k, 2 * k))] + [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)], None, mats=[PRATA2(), PRATA3()], mi=[0, 0] + [1] * k); o.location = (0, 0, -50)
    for i in range(n): c = o.copy(); t = r.uniform(0, 6.28); d = raio * math.sqrt(r.random()); c.location = (p[0] + d * math.cos(t), p[1] + d * math.sin(t) * .8, p[2] + alt * max(0, 1 - d / raio) * r.uniform(.55, 1.) + .01); c.rotation_euler = (r.normal(0, .28), r.normal(0, .28), r.uniform(0, 6)); liga(c)
def oficina(q0, q1, forno=True):
    """the mint: brick hall, furnace on the right, shelves, stacks of coins. back wall y = 3.2"""
    mundo('ceu4_dia', amb='#FFDCC0', forca=.62, chao='#8A5A5A'); sol((.5, .62, -.6), 1.9, '#FFD8A8'); tj = mtex('tij_o', 'tijolo', (.7, .7), alt='tijolo', fb=.5, rug=.9, tinta='#D8B8A0', cor_mul=1.15); caixa('teto_o', (9, 9, .1), (0, -1, 4.45), MADR('#8A6248', 1.2), bis=0, eixo=1).visible_shadow = False; caixa('par', (9, .3, 4.6), (0, 3.35, 2.3), tj, bis=0, eixo=0); [caixa('pl', (.3, 9, 4.6), (x, -1., 2.3), tj, bis=0, eixo=1) for x in (-4.2, 4.2)]; [setattr(o, 'visible_shadow', False) for o in bpy.data.objects if o.name.startswith('pl')]; PA.chao('paver', .45, '#B89A8A', 24, ('#CFE2F2', 90, 700, .1), 1.1)
    [caixa('viga', (9, .28, .30), (0, y, 4.1), VIGA(), bis=.03, eixo=0) for y in (.4, 2.2)]; [janela_r((x, 3.18, 2.75), .9, 1.2, cor='#6A4A3A', forca=1.6) for x in (-2.7, -.9)]; m = MADR('#A8743E', 1.5); caixa('mesa', (2.3, .55, .08), (-2.6, 2.6, .95), m, bis=.02, eixo=0); [caixa('mp', (.09, .09, .92), (-2.6 + s * 1.0, 2.6, .46), m, bis=.01) for s in (-1, 1)]; [pilha((-3.5 + i * .30, 2.6, .99), 5 + (i * 3) % 6, .12, i) for i in range(7)]
    if forno:
        caixa('forno', (2.0, 1.2, 2.5), (2.9, 2.7, 1.25), tj, bis=.03, eixo=0); caixa('cham', (1.1, .9, 2.4), (2.9, 2.8, 3.6), tj, bis=.02, eixo=2); A = [(2.9 + .50 * math.cos(a), 1.0 + .55 * math.sin(a)) for a in np.linspace(0, math.pi, 16)] + [(2.40, .55), (3.40, .55)]; malha('boca_f', [(x, 2.08, z) for x, z in A], [tuple(range(18))[::-1]], mat('fogo_f', '#FF9A3E', emi=2.4)); [caixa('arc', (.17, .14, .26), (2.9 + .64 * math.cos(a), 2.07, 1.0 + .68 * math.sin(a)), tj, (0, -a + math.pi / 2, 0), bis=.02) for a in np.linspace(0, math.pi, 11)]; luz((2.7, 1.4, 1.2), 90, '#FF8A3E', .3)
    luz((-1.2, -2.6, 2.8), 130, '#FFF0DC', 1.2); luz((-3., -.6, 2.), 45, '#BFD0FF', .8)
def cadinho(p, s=1.):
    """big pot of melted silver on a stone ring with fire under it"""
    v = vazio('cad', p); v.scale = (s,) * 3; torno('pote', [(.001, .22), (.34, .22), (.50, .36), (.58, .62), (.60, .82), (.66, .84), (.66, .92), (.55, .92), (.52, .80)], (0, 0, 0), mat('ferro_c', '#4A4456', rug=.5, met=.3, esp=.6), n=48, pai=v); torno('metal', [(.001, .84), (.55, .84)], (0, 0, 0), mat('derretido', '#FFE6B8', emi=1.6, rug=.2), n=48, pai=v); r = rg(3); [esfera('ped', (.15, .12, .12), (.62 * math.cos(a), .62 * math.sin(a), .10), mat('pedra_a', '#9A8E94', rug=.9), v, 14) for a in np.arange(12) * math.pi / 6]; esfera('br', (.5, .5, .10), (0, 0, .08), mat('brasa', '#FF7A2E', emi=2.4), v, 20); luz((p[0], p[1] - .5, p[2] + 1.5 * s), 60, '#FFC88A', .3); luz((p[0], p[1] - .9, p[2] + .25), 40, '#FF7A2E', .3); return v
# ---------------------------------------------------------------- alarm room, cafe table
def cofre(q0, q1, liga_q=0):
    """dark museum room: a coin on a pedestal under one lamp, two red alarm lamps that start at liga_q"""
    mundo('ceu4_noite', amb='#5A62A8', forca=.55, chao='#4A3A6A'); pr = mat('par_cof', '#3E4684', rug=.8); caixa('par', (16, .2, 12), (0, 4.1, 6), pr, bis=0); [caixa('pil', (.5, .3, 11), (x, 3.9, 5.5), mat('pil_c', '#5A62A8', rug=.7), bis=.04) for x in (-3.4, -1.5, 1.5, 3.4)]; xadrez_p('ladr_c', -7, 7, -7, 5, .8, '#8A92C8', '#565EA0'); mm = mtex('marm_c', 'marmore', (.5, .5), rug=.3, esp=.5, tinta='#F0ECF8', cor_mul=1.1); torno('ped', [(.46, 0), (.46, .10), (.36, .16), (.28, .22), (.26, .78), (.36, .86), (.40, .90), (.40, .98), (.001, .98)], (0, .6, 0), mm, n=44)
    luz((0, -.6, 3.4), 170, '#FFF4D8', .3); luz((-2.4, -2.6, 2.4), 60, '#9CB0FF', 1.)
    for i, x in enumerate((-1.5, 1.5)):
        cil('bz', .15, .10, (x, 3.6, 3.05), JO.PRETO(), n=24); r = mat('sirene', '#FF3A2A', emi=2.2, rug=.2); torno('sir', [(.14, 0), (.15, .10), (.12, .22), (.05, .28), (.001, .29)], (x, 3.6, 3.10), r, n=24); L = luz((x, 3.1, 3.1), 0, '#FF2A1A', .2); e = L.data
        for q in range(q0 - 2, q1 + 3): e.energy = (260 * max(0, math.sin((q - liga_q) * .42 + i * math.pi)) if q >= liga_q else 0); e.keyframe_insert('energy', frame=q)
def mesa_cafe(q0, q1):
    """modern cafe table by the window: city light behind, cup, phone-free"""
    ceu(60); m = mtex('mesa_c', 'pranchas16', (.7, .7), alt='pranchas16', fb=.3, rug=.45, esp=.45, tinta='#D89A62', cor_mul=1.5); [caixa('tb', (4.4, .24, .08), (0, y, .82), m, bis=.012, eixo=0) for y in np.arange(-.55, 1.2, .25)]; PA.chao('paver', .5, '#D8D0C8', 260, ('#CFE2F2', 60, 400, .7), 1.1); r = rg(3)
    for i, (x, y, w, h) in enumerate(((-17, 44, 12, 26), (-4, 52, 11, 20), (8, 46, 12, 30), (21, 50, 13, 22), (-31, 50, 14, 32), (35, 48, 14, 28))): IN.predio((x, y, 0), w, 10, h, ('arranha', 'arranha2')[i % 2], ('#E8C8A8', '#C8D8E8', '#F0D8C0')[i % 3], 0)
    for x, y in ((-6.5, 14), (7.5, 16), (2.5, 24), (-13, 22)): PA.arv((x, y, 0), 1.5, int(abs(x)))
    torno('xic', [(.001, .0), (.10, .0), (.15, .10), (.16, .20), (.15, .20), (.13, .10), (.001, .03)], (.98, .55, .87), mat('xic', '#E8483A', rug=.3, esp=.6), n=36); torno('pires', [(.001, .0), (.16, .0), (.24, .03), (.24, .035), (.001, .012)], (.98, .55, .86), mat('pires', '#FFFFFF', rug=.3, esp=.6), n=36); torno('cafe', [(.001, .17), (.145, .17)], (.98, .55, .87), mat('cafe', '#5A3018', rug=.2), n=30)
