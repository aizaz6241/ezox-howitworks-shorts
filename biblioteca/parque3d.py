<<<<<<< HEAD
# parque3d.py : theme park: space land with a big rocket, wild west street, fairy castle and pastel shopping street, popcorn stand, boring door with stairs, the hidden city under the park (corridor, cafeteria, break room, golf cart), park cut open, park built one floor too high, whole park as a round island with a lid
from elevador3d import *
from aviao3d import _liso
import paris as PA, natureza as NA
R90 = (PI / 2, 0, 0)
C_ = lambda cor, rug=.55, emi=0., esp=.4, met=0.: mat('pq' + cor + '%g%g' % (rug, emi), cor, rug=rug, emi=emi, esp=esp, met=met)
CREME = lambda: _liso('pq_creme', '#F6E2C6', '#FFF2DC', .7)
GESSO = lambda c, d: _liso('pq_g' + c, c, d, .7)
def dia(giro=20, forca=.72, amb='#A8C4FA', chao='#C8B0C8', s=None, f=4.0): mundo('ceu4_dia', amb=amb, forca=forca, rot=giro, chao=chao); sol(s or plano.SOL, f, '#FFE8C2')
def piso_m(nome, a, b, linha, e=.8, estrela=None, neb=('#DCE6FA', 60, 500, .5)):
    """paved ground: square slabs of two soft tones with a joint line"""
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); X = s.sep(s.tc.outputs['Object']); u, v = s.ma('MULTIPLY', X[0], e), s.ma('MULTIPLY', X[1], e); fu, fv = s.ma('FRACT', s.ma('ADD', u, 500.)), s.ma('FRACT', s.ma('ADD', v, 500.)); k = s.ma('MODULO', s.ma('ADD', s.ma('FLOOR', s.ma('ADD', u, 500.)), s.ma('FLOOR', s.ma('ADD', v, 500.))), 2.); c = s.mi(k, a, b); n = s.ru(s.tc.outputs['Object'], 1.7, 5, .6); c = s.mi(s.fx(n, .5, .75, 0, .22), c, '#6A5A8A')
    du, dv = s.ma('ABSOLUTE', s.ma('SUBTRACT', fu, .5)), s.ma('ABSOLUTE', s.ma('SUBTRACT', fv, .5)); m = s.ma('MAXIMUM', du, dv); c = s.mi(s.fx(m, .470, .485), c, linha)
    if estrela: r = s.ma('ADD', du, dv); c = s.mi(s.ma('MULTIPLY', s.fx(r, .13, .11), k), c, estrela)
    return s.fim(c, .55, .35, neb)
def chao_p(m, tam=400, z=0.): return caixa('chao', (tam, tam, .2), (0, tam * .4, z - .1), m, bis=0)
def roda_p(p, r, l, pai=None, cor='#E8432E'):
    v = vazio('rp', p, pai); torno('ar', [(r * .86, -l / 2), (r, -l / 2), (r, l / 2), (r * .86, l / 2), (r * .86, -l / 2)], (0, 0, 0), C_('#3A3240'), (0, PI / 2, 0), 36, pai=v); [caixa('ra', (l * .5, r * 1.8, .05), (0, 0, 0), C_('#FFD23E'), (i * PI / 6, 0, 0), .01, v) for i in range(6)]; cil('cu', r * .20, l * 1.2, (0, 0, 0), C_(cor), (0, PI / 2, 0), 20, pai=v); return v
# ---------------------------------------------------------------- outer space
def foguete(p=(0, 0, 0), s=1., pai=None, rot=0.):
    """big retro rocket: cream and red, portholes, four curved fins, stands on its fins. 10 m tall"""
    v = vazio('fog', p, pai); v.scale = (s,) * 3; v.rotation_euler = (0, 0, rot); cr, vm, az, l = _liso('fg_cr', '#F2ECE6', '#FFFBF4', .35), C_('#E8362E', .3, esp=.6), C_('#2EB8C8', .3, esp=.6), LATE()
    P = [(.62, 1.35), (.95, 2.0), (1.28, 3.2), (1.42, 4.6), (1.38, 5.8), (1.20, 7.0)]; torno('corpo', [(a, b) for a, b in P], (0, 0, 0), cr, n=56, pai=v); torno('nariz', [(1.20, 7.0), (.95, 7.9), (.62, 8.75), (.26, 9.4), (.08, 9.7), (.001, 9.75)], (0, 0, 0), vm, n=56, pai=v); cil('ant', .035, 1.0, (0, 0, 10.1), l, n=10, pai=v); esfera('bola', .13, (0, 0, 10.65), C_('#FFD23E', .3, 1.2), v, 18)
    for z, r in ((7.0, 1.235), (6.62, 1.29), (2.55, 1.13)): torno('an', [(r - .02, -.09), (r + .035, -.09), (r + .035, .09), (r - .02, .09)], (0, 0, z), l if z != 6.62 else az, n=56, pai=v)
    torno('fx', [(1.405, 4.25), (1.425, 4.25), (1.43, 4.75), (1.41, 4.75)], (0, 0, 0), vm, n=56, pai=v); torno('boc', [(.45, 1.45), (.72, .80), (.80, .72), (.70, .74), (.40, 1.4)], (0, 0, 0), INOX2(), n=40, pai=v)
    for z, r in ((5.55, 1.40), (3.55, 1.33)): w = vazio('vg', (0, -r, z), v); torno('va', [(.30, -.03), (.44, -.03), (.44, .10), (.30, .10), (.30, -.03)], (0, 0, 0), l, R90, 40, pai=w); cil('vv', .31, .06, (0, -.02, 0), mat('fg_vid', '#5AC8F0', rug=.1, esp=1., emi=.35), R90, 32, pai=w); [cil('rb', .028, .03, (.37 * math.cos(a), -.10, .37 * math.sin(a)), CAL(), R90, 10, pai=w) for a in np.arange(8) * PI / 4]
    A = [(.95, 2.6), (1.45, 2.2), (2.05, 1.2), (2.30, 0.), (2.02, 0.), (1.72, .75), (1.30, 1.25), (.70, 1.5)]
    for i in range(4): f = _pr3('aleta', A, .16, vm, v); f.rotation_euler = (0, 0, PI / 4 + i * PI / 2); cil('pe', .17, .10, (2.16 * math.cos(PI / 4 + i * PI / 2), 2.16 * math.sin(PI / 4 + i * PI / 2), .05), l, n=20, pai=v)
    return v
def _pr3(nome, A, esp, m, pai):
    """flat shape in the plane x-z with thickness along y"""
    n = len(A); V = [(x, y, z) for y in (-esp / 2, esp / 2) for x, z in A]; o = malha(nome, V, [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(k + n, k, (k + 1) % n, n + (k + 1) % n)[::-1] for k in range(n)], m, pai=pai); bisel(o, .03, 2); return o
def planeta(p, r, cor, cor2, anel=None, haste=True, pai=None, inc=.4):
    v = vazio('plan', p, pai); s = No('pl' + cor); X = s.sep(s.tc.outputs['Object']); n = s.ru(s.tc.outputs['Object'], (1.2, 1.2, 5.), 4, .6, .6); c = s.mi(s.fx(n, .40, .60), cor, cor2); m = s.fim(c, .45, .4); esfera('pl', r, (0, 0, 0), m, v, 36)
    if anel: o = torno('anel', [(r * 1.35, -.02), (r * 1.95, -.02), (r * 1.95, .02), (r * 1.35, .02), (r * 1.35, -.02)], (0, 0, 0), C_(anel, .4), (inc, .25, 0), 64, pai=v)
    if haste: cil('hs', .07, p[2], (0, 0, -p[2] / 2), CAL(), n=14, pai=v); torno('bs', [(.55, 0), (.55, .10), (.20, .25), (.07, .5)], (0, 0, -p[2]), CAL(), n=30, pai=v)
    return v
def domo_e(p, r=4., cor='#3EC4C8', s=1., pai=None):
    """space house: white base with round windows, coloured dome with ribs, neon rings, antenna"""
    v = vazio('domo', p, pai); v.scale = (s,) * 3; br = _liso('fg_cr', '#F2ECE6', '#FFFBF4', .35); torno('b', [(r, 0), (r * 1.02, .3), (r * .98, 1.9), (r * 1.10, 2.0), (r * 1.10, 2.2), (r * .95, 2.25)], (0, 0, 0), br, n=64, pai=v); torno('ne', [(r * 1.10, 2.03), (r * 1.13, 2.10), (r * 1.10, 2.17)], (0, 0, 0), C_('#FF6AC8', .4, 2.2), n=64, pai=v)
    T = np.linspace(0, PI / 2, 14); torno('d', [(r * .95 * math.cos(t) + .001, 2.25 + r * .72 * math.sin(t)) for t in T], (0, 0, 0), C_(cor, .22, esp=.8), n=64, pai=v); [tubo('ri', [(r * .965 * math.cos(t) * math.cos(a), r * .965 * math.cos(t) * math.sin(a), 2.25 + r * .73 * math.sin(t)) for t in T], .055, br, 8, v) for a in np.arange(12) * PI / 6]; cil('at', .06, 1.6, (0, 0, 2.25 + r * .72 + .7), LATE(), n=10, pai=v); esfera('ab', .22, (0, 0, 2.25 + r * .72 + 1.6), C_('#FF6AC8', .4, 1.6), v, 18); torno('ad', [(.5, 0), (.62, .08), (.5, .16)], (0, 0, 2.25 + r * .72 + .5), LATE(), n=30, pai=v)
    for a in np.arange(9) * 2 * PI / 9 + .2: w = vazio('w', (r * 1.0 * math.cos(a), r * 1.0 * math.sin(a), 1.15), v); w.rotation_euler = (0, 0, a + PI / 2); torno('wa', [(.36, -.04), (.50, -.04), (.50, .08), (.36, .08), (.36, -.04)], (0, 0, 0), LATE(), R90, 32, pai=w); cil('wv', .37, .06, (0, -.0, 0), C_('#8AF0FF', .15, .9), R90, 28, pai=w)
    return v
def torre_e(p, h=9., cor='#F28A3A', s=1., pai=None):
    """space needle with flying saucers"""
    v = vazio('tore', p, pai); v.scale = (s,) * 3; br = _liso('fg_cr', '#F2ECE6', '#FFFBF4', .35); torno('c', [(.8, 0), (.42, .7), (.28, h * .5), (.24, h)], (0, 0, 0), br, n=30, pai=v)
    for i, (z, r) in enumerate(((h * .42, 1.1), (h * .66, 1.7), (h, 2.3))): torno('dc', [(.2, z - .35), (r * .8, z - .12), (r, z), (r * .8, z + .14), (r * .45, z + .22), (.2, z + .5)], (0, 0, 0), C_((cor, '#3EC4C8', cor)[i], .3, esp=.6), n=48, pai=v); [esfera('lz', .10, (r * .92 * math.cos(a), r * .92 * math.sin(a), z - .05), C_('#FFF2A8', .4, 2.), v, 10) for a in np.arange(12) * PI / 6]
    cil('t', .05, 1.5, (0, 0, h + 1.1), LATE(), n=8, pai=v); esfera('b', .20, (0, 0, h + 1.9), C_('#FFD23E', .4, 1.4), v, 14); return v
def lampada_e(p, pai=None, cor='#8AF0FF', h=3.):
    v = vazio('lpe', p, pai); torno('h', [(.22, 0), (.20, .12), (.07, .3), (.05, h)], (0, 0, 0), CAL(), n=18, pai=v); esfera('b', .24, (0, 0, h + .2), C_(cor, .3, 1.4), v, 20); torno('a', [(.34, -.015), (.46, -.015), (.46, .015), (.34, .015), (.34, -.015)], (0, 0, h + .2), LATE(), (.35, .2, 0), 36, pai=v); return v
def arco_e(p, w=7., h=6., cor='#7A5AD8', pai=None):
    """gate made of a neon arch with stars"""
    v = vazio('arc', p, pai); T = np.linspace(0, PI, 30); [tubo('a%d' % i, [(math.cos(t) * (w / 2 - i * .32), 0, math.sin(t) * (h - i * .32) if True else 0) for t in T], .15 if i == 0 else .07, C_(c, .35, e), 12, v) for i, (c, e) in enumerate(((cor, 0.), ('#FF6AC8', 2.2), ('#8AF0FF', 2.)))]; [cil('b', .34, .5, (s * w / 2, 0, .25), CAL(), n=26, pai=v) for s in (-1, 1)]; return v
def espaco(q0=0, q1=1, giro=25, foco=(1.6, 13.), foguete_=True, livre=False):
    """space land; people stand at y 0..3, rocket behind"""
    dia(giro, .70, '#A8BCFF', '#A89AD8'); chao_p(piso_m('pq_esp', '#8E84D8', '#A096E4', '#D8D0FF', .62, '#FFE48A')); X, Y = foco; f = foguete((X, Y, .35)) if foguete_ else None
    torno('pd', [(3.2, 0), (3.1, .22), (2.9, .35), (.001, .35)], (X, Y, 0), CREME(), n=64); torno('pn', [(3.17, .02), (3.24, .10), (3.12, .20)], (X, Y, 0), C_('#8AF0FF', .4, 1.8), n=64); domo_e((-7.5, 17, 0), 4.4, '#3EC4C8'); domo_e((10.5, 21, 0), 4.8, '#F28A3A'); torre_e((-2.8, 26, 0), 12., '#E85A8A'); torre_e((16., 34, 0), 15., '#7A5AD8'); torre_e((-17., 34, 0), 13., '#F28A3A')
    None if livre else planeta((-3.6, 9.5, 4.6), .95, '#F2A23E', '#FFD98A', '#E85A8A'); planeta((6.4, 10.5, 5.6), .75, '#3EA8E8', '#A8E4FF'); planeta((-9.5, 25, 9.), 1.7, '#C85AD8', '#F2A8F0', '#FFD23E'); planeta((5.2, 28, 10.), 1.3, '#4AC87A', '#B8F0B0')
    [lampada_e((x, y, 0), None, c) for x, y, c in ((-3.1, 5.2, '#8AF0FF'), (4.6, 5.8, '#FF9AD8'), (-5.2, 11, '#FFE48A'), (7.6, 15.5, '#8AF0FF')) if not (livre and x < 0 and y > 8)]; mata(70, 150, -1, 5, .2, 2.95, c=(0, 0)); longe(-3); return f
# ---------------------------------------------------------------- wild west
def fachada_w(p, w=4.2, h=4.6, cor='#C8844A', rot=0., i=0, pai=None, porta_=True):
    """wooden shop with a false front, porch, swing doors. Front face looks to local -y; sign board centre at (0, -.2, h - .75)"""
    v = vazio('fw', p, pai); v.rotation_euler = (0, 0, rot); m = mtex_('fw' + cor, 'tabuado9', (.6, .6), alt='tabuado9_alt', fb=.6, rug=.9, tinta=cor, cor_mul=1.75); m2 = mtex_('fw_v', 'dormente', (1, 1), alt='dormente_alt', rug=.9, tinta='#C89260', cor_mul=1.35); z = mtex_('fw_z', 'verde_ond', (.5, .5), alt='verde_ond_alt', fb=.5, rug=.6, esp=.3, tinta='#C8603A', cor_mul=1.8); cl = mtex_('fw_pl', 'tabuado9', (.6, .6), alt='tabuado9_alt', fb=.4, rug=.9, tinta='#FFE8B8', cor_mul=2.1)
    caixa('c', (w, 4., h * .72), (0, 2., h * .36), m, pai=v, bis=.02, eixo=0); A = [(-w / 2, 0), (-w / 2, h * .82), (-w * .36, h * .82), (-w * .36, h), (w * .36, h), (w * .36, h * .82), (w / 2, h * .82), (w / 2, 0)]; n = len(A); V = [(x, y, b) for y in (-.12, .02) for x, b in A]; uv = [(x, b) for x, b in A]; malha('ff', V, [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(k, k + n, (k + 1) % n + n, (k + 1) % n) for k in range(n)], m, uv + uv[::-1] + [(0, 0), (.1, 0), (.1, 1), (0, 1)] * n, pai=v)
    [caixa('cn', (a, .22, .16), (x, -.10, b), m2, pai=v, bis=.03, eixo=0) for a, x, b in ((w * .76, 0, h), (w * .16, -w * .43, h * .82), (w * .16, w * .43, h * .82))]; caixa('pl', (w * .66, .10, .80), (0, -.17, h - .72), cl, pai=v, bis=.03, eixo=0); caixa('alp', (w + .3, 1.6, .08), (0, -.85, h * .56), z, (.16, 0, 0), .01, v, eixo=1); [caixa('po', (.13, .13, h * .54), (x, -1.5, h * .27), m2, pai=v, bis=.02, eixo=2) for x in (-w / 2 + .1, -w * .17, w * .17, w / 2 - .1)]; caixa('dk', (w + .2, 1.7, .16), (0, -.85, .08), m2, pai=v, bis=.02, eixo=0)
    vd = mat('jan_n', '#5A86A8', rug=.15, esp=.8, emi=.10); [(caixa('jv', (.8, .06, 1.1), (x, -.13, 1.45), vd, pai=v, bis=0), caixa('jm', (.96, .09, .10), (x, -.15, 2.02), m2, pai=v, bis=.01), caixa('jm', (.96, .12, .10), (x, -.16, .88), m2, pai=v, bis=.01), caixa('jc', (.05, .09, 1.1), (x, -.14, 1.45), m2, pai=v, bis=0), caixa('jc', (.8, .09, .05), (x, -.14, 1.45), m2, pai=v, bis=0)) for x in (-w * .33, w * .33)]
    if porta_: caixa('pv', (1.05, .06, 2.1), (0, -.13, 1.2), C_('#2A1A22', 1.), pai=v, bis=0); [caixa('ps', (.50, .06, 1.0), (s * .27, -.20, 1.25), C_(('#3E9A8A', '#D8603A', '#4A78C8')[i % 3], .6), (0, 0, s * .25), .03, v) for s in (-1, 1)]; [caixa('pb', (.12, .12, 2.2), (s * .60, -.16, 1.2), m2, pai=v, bis=.02, eixo=2) for s in (-1, 1)]
    return v
def cacto(p, s=1., pai=None):
    v = vazio('cac', p, pai); v.scale = (s,) * 3; st = No('cacto_m') if 'cacto_m' not in bpy.data.materials else None
    if st: n = st.ru(st.tc.outputs['Object'], (9, 9, .6), 3, .5); m = st.fim(st.mi(st.fx(n, .35, .65), '#2E8A4A', '#6AC25A'), .7, .3)
    else: m = bpy.data.materials['cacto_m']
    def t(L, r): tubo('ct', L, r, m, 16, v); [esfera('cp', r, tuple(q), m, v, 16) for q in (L[-1], L[len(L) // 2])] if True else None
    t([(0, 0, 0), (0, 0, 1.2), (0, 0, 2.6)], .28); t([(.2, 0, 1.1), (.75, 0, 1.15), (.80, 0, 2.0)], .17); t([(-.2, 0, .8), (-.70, 0, .85), (-.74, 0, 1.6)], .17); [JO.flor((x, 0, z - .35), 1.6, '#FF6A9A', i).__class__ for i, (x, z) in enumerate(())]; esfera('fl', .12, (0, 0, 2.92), C_('#FF6A9A'), v, 12); return v
def mesa_r(p, r, h, seed=0):
    """red rock mesa"""
    m = bpy.data.materials.get('mesa_m')
    if not m: s = No('mesa_m'); n = s.ru(s.tc.outputs['Object'], (.02, .02, .35), 5, .6, .5); c = s.mi(s.fx(n, .35, .65), '#C8603A', '#F0A868'); m = s.fim(c, .95, .1, ('#CFE2F2', 60, 500, .55))
    g = rg(seed); n = 40; a = np.linspace(0, 2 * PI, n, endpoint=False); j = 1 + .10 * np.sin(a * 3 + seed) + .06 * np.sin(a * 7 + 2 * seed) + .03 * g.normal(size=n); V = [(p[0] + r * k * j[i] * math.cos(a[i]), p[1] + r * k * j[i] * math.sin(a[i]), p[2] + h * z) for k, z in ((1.5, 0), (1.12, .35), (1., .42), (.93, 1.), (.01, 1.)) for i in range(n)]; malha('mesa', V, np.array([(b * n + i, b * n + (i + 1) % n, (b + 1) * n + (i + 1) % n, (b + 1) * n + i) for b in range(4) for i in range(n)]), m)
def terra_w(nome='terra_w'):
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); v = s.tc.outputs['Object']; a = s.ru(v, .5, 5, .65); b = s.ru(v, 9., 4, .7); c = s.mi(s.fx(a, .35, .65), '#E0A868', '#F2C88A'); c = s.mi(s.fx(b, .58, .72, 0, .6), c, '#B87A48'); s.relevo(b, .4, .03); return s.fim(c, .95, .1, ('#DCE6FA', 60, 500, .5))
def faroeste(giro=40):
    dia(giro, .70, '#A8C8FA', '#E0A878'); chao_p(terra_w()); C = ('#D8854A', '#E8C07A', '#7AA89A', '#C8604A', '#E8A25A', '#A88AC8')
    for i in range(4):
        for s in (-1, 1): fachada_w((s * (5.2 + .2 * (i % 2)), 3.2 + i * 4.9, 0), 4.5, 4.6 + .6 * ((i * 2 + (s > 0)) % 3), C[(i * 2 + (s > 0)) % 6], -s * PI / 2, i * 2 + (s > 0))
    fachada_w((.2, 27, 0), 7., 7., C[1], 0, 1); mesa_r((-26, 85, -1), 14, 26, 1); mesa_r((22, 110, -1), 18, 34, 2); mesa_r((50, 90, -1), 12, 20, 3); mesa_r((-62, 100, -1), 16, 24, 4); cacto((-2.9, 1.1, 0), .8); cacto((3.0, 8.4, 0), 1.); [IN.barril((x, y, 0), s=1.2) for x, y in ((2.75, 2.2), (3.0, 3.0), (-2.8, 6.4))]; tufos((-2.6, 2.6, .5, 12), 26, 5, (.12, .28), ('#C9A650', '#A8964A', '#DCC070')); seixos((-3, 3, -3, 12), 160)
# ---------------------------------------------------------------- fairy land
def torre_c(v, x, y, r, h, tel, par, z=0., janelas=2, cone=2.0, band=True):
    torno('tc', [(r * 1.08, 0), (r, .4), (r, h - .5), (r * 1.18, h - .25), (r * 1.18, h + .12), (r * 1.02, h + .12)], (x, y, z), par, n=36, pai=v); n = 10
    for k in range(n): a = k * 2 * PI / n; caixa('am', (r * .36, r * .22, .30), (x + r * 1.08 * math.cos(a), y + r * 1.08 * math.sin(a), z + h + .24), par, (0, 0, a + PI / 2), .02, v)
    torno('co', [(r * 1.12, h + .10), (r * .98, h + .25), (r * .55, h + r * cone * .55), (r * .18, h + r * cone * .95), (.02, h + r * cone * 1.25)], (x, y, z), tel, n=36, pai=v); esfera('cb', r * .13, (x, y, z + h + r * cone * 1.27), LATE(), v, 12)
    for k in range(janelas): zz = z + h * (.42 + .30 * k); caixa('jn', (r * .42, .10, r * .62), (x, y - r * 1.0, zz), C_('#3A4A7A', .2, .25), pai=v, bis=.0); cil('ja', r * .21, .10, (x, y - r * 1.0, zz + r * .31), C_('#3A4A7A', .2, .25), R90, 20, pai=v); caixa('js', (r * .60, .16, .08), (x, y - r * 1.02, zz - r * .33), CAL(), pai=v, bis=.01)
    if band: tz = z + h + r * cone * 1.3; tubo('mb', [(x, y, tz), (x, y, tz + .9)], .025, LATE(), 6, v); malha('fl', [(x, y, tz + .9), (x + .75, y, tz + .70), (x, y, tz + .45)], [(0, 1, 2)], C_('#FFD23E', .8, .15), pai=v)
def castelo_f(p=(0, 0, 0), s=1., rot=0., pai=None, obra_=False):
    """our own fairy castle: cream walls, coral and teal cone roofs, big gate. About 16 m tall, front looks to -y. obra_ = half built (some roofs missing)"""
    v = vazio('castelo_f', p, pai); v.scale = (s,) * 3; v.rotation_euler = (0, 0, rot); par = mtex_('cf_par', 'marmore', (.5, .5), alt='tijolo', fb=.35, rug=.9, esp=.1, tinta='#FFE6C8', cor_mul=1.12); par2 = mtex_('cf_par2', 'marmore', (.5, .5), alt='tijolo', fb=.35, rug=.9, esp=.1, tinta='#F8C8B8', cor_mul=1.12); co = mtex_('cf_co', 'tijolo', (3., 3.), alt='tijolo', fb=.6, rug=.7, tinta='#F0604E', cor_mul=1.5); te = mtex_('cf_te', 'tijolo', (3., 3.), alt='tijolo', fb=.6, rug=.7, tinta='#2EB0A8', cor_mul=1.5); nd = C_('#00000F') if 0 else None
    caixa('mu', (9., 3., 3.4), (0, .6, 1.7), par, pai=v, bis=.03, eixo=0); [caixa('am', (.5, .5, .5), (-4.2 + k * .93, -.75, 3.62), par, pai=v, bis=.03) for k in range(10)]; caixa('co', (4.6, 3.6, 6.4), (0, 2.4, 3.2), par2, pai=v, bis=.03, eixo=2); [caixa('am', (.45, .4, .45), (-2.0 + k * .8, .75, 6.6), par2, pai=v, bis=.03) for k in range(6)]
    caixa('gt', (2.3, .5, 2.7), (0, -.98, 1.35), par2, pai=v, bis=.04); caixa('gv', (1.5, .3, 1.6), (0, -1.12, .8), C_('#4A2A3A', .9), pai=v, bis=0); cil('gc', .75, .3, (0, -1.12, 1.6), C_('#4A2A3A', .9), R90, 32, pai=v); torno('ga', [(.76, -.08), (.98, -.08), (.98, .08), (.76, .08), (.76, -.08)], (0, -1.26, 1.6), CAL(), R90, 40, pai=v)
    T = [(-4.5, -.6, .85, 5.2, co, par, 2), (4.5, -.6, .85, 5.2, te, par, 2), (-2.3, 1.0, .75, 8.6, te, par, 3), (2.3, 1.0, .80, 9.4, co, par, 3), (0, 2.8, 1.25, 11.2, co, par2, 3), (-1.2, .3, .45, 7.2, co, par2, 1), (3.6, 3.6, .7, 7.4, te, par2, 1), (-3.7, 3.4, .7, 6.8, co, par2, 1)]
    for i, (x, y, r, h, tl, pr, j) in enumerate(T):
        if obra_ and i in (3, 4): torno('tc', [(r * 1.08, 0), (r, .4), (r, h * .72), (r * .8, h * .72), (r * .8, h * .5)], (x, y, 0), pr, n=36, pai=v); continue
        torre_c(v, x, y, r, h, tl, pr, 0., j, 2.3)
    [caixa('jg', (.42, .12, .9), (x, .56, 5.0), C_('#3A4A7A', .2, .25), pai=v, bis=.0) for x in (-1.0, 0, 1.0)]; [torno('esc', [(.55 + .0, 0), (.55, .08)], (0, 0, -9), CAL(), n=8, pai=v)]; return v
LOJA = (('#FFD0C0', '#FFE4D8', '#E8564A'), ('#BFE4D8', '#D8F4EA', '#2EA090'), ('#FFE2A0', '#FFF0C8', '#F09A2E'), ('#D4C8F4', '#E8E0FF', '#7A5AC8'), ('#C4DEFA', '#DCEEFF', '#3E7CD0'), ('#FBC4DA', '#FFDDEA', '#D8508A'))
def toldo(p, w, d, cores, pai=None, n=9, inc=.42):
    """striped awning"""
    v = vazio('tol', p, pai); V, F_, mi = [], [], []
    for i in range(n):
        x0, x1 = -w / 2 + w * i / n, -w / 2 + w * (i + 1) / n; k = len(V); dz = -d * math.tan(inc); V += [(x0, 0, 0), (x1, 0, 0), (x1, -d, dz), (x0, -d, dz)]; F_.append((k, k + 1, k + 2, k + 3)); mi.append(i % 2); m_ = 8; j = len(V); V += [((x0 + x1) / 2 + (x1 - x0) / 2 * math.cos(t), -d, dz - .13 - .09 * math.sin(t) * 1.4) for t in np.linspace(0, PI, m_)]; F_.append((k + 3, k + 2) + tuple(range(j, j + m_))); mi.append(i % 2)
    o = malha('to', V, F_, None, mi=mi, mats=[C_(cores[0], .85), C_(cores[1], .85)], pai=v); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .02; return v
def loja(p, w=4.4, h=6., rot=0., i=0, pai=None):
    """pastel shop: big lit window, striped awning, upper windows with flower boxes, fancy gable"""
    v = vazio('loja', p, pai); v.rotation_euler = (0, 0, rot); a, b, c = LOJA[i % 6]; par = GESSO(a, b); cal = CAL(); k = C_(c, .5); caixa('c', (w, 4., h), (0, 2., h / 2), par, pai=v, bis=.02); caixa('cr', (w + .3, .4, .22), (0, -.05, h), cal, pai=v, bis=.05); caixa('cr2', (w + .16, .26, .16), (0, -.05, h * .53), cal, pai=v, bis=.04); caixa('rod', (w + .06, .14, .5), (0, -.02, .25), k, pai=v, bis=.03)
    if i % 3 == 0: A = [(-w / 2, 0), (w / 2, 0), (w * .28, .7), (w * .16, 1.5), (0, 1.75), (-w * .16, 1.5), (-w * .28, .7)]
    elif i % 3 == 1: A = [(-w / 2, 0), (w / 2, 0), (0, 1.9)]
    else: A = [(-w / 2, 0), (w / 2, 0), (w / 2, .6), (w * .3, .6), (w * .3, 1.2), (w * .12, 1.2), (w * .12, 1.7), (-w * .12, 1.7), (-w * .12, 1.2), (-w * .3, 1.2), (-w * .3, .6), (-w / 2, .6)]
    o = _pr3('gb', [(x, z + h + .1) for x, z in A], .3, par, v); o.location = (0, .1, 0); cil('ro', .32, .1, (0, -.1, h + .72), cal, R90, 28, pai=v); cil('ro2', .24, .12, (0, -.1, h + .72), k, R90, 28, pai=v)
    caixa('vt', (w * .54, .10, 1.65), (-w * .16, -.02, 1.42), C_('#FFE6B0', .2, .75, .6), pai=v, bis=0); [caixa('vm', (w * .54 + .16, .16, .10), (-w * .16, -.05, z), k, pai=v, bis=.02) for z in (.58, 2.26)]; [caixa('vm', (.09, .16, 1.7), (-w * .16 + e * w * .27, -.05, 1.42), k, pai=v, bis=.02) for e in (-1, -.33, .33, 1)]
    for e, cr in ((-.62, '#E8564A'), (0, '#3E9AE8'), (.6, '#FFC83E')): esfera('br', .20, (-w * .16 + e * w * .27, -.10, .86), C_(cr, .5), v, 14)
    caixa('pt', (.95, .10, 2.15), (w * .32, -.03, 1.08), k, pai=v, bis=.03); caixa('ptv', (.62, .06, 1.0), (w * .32, -.08, 1.50), C_('#FFE6B0', .2, .6, .6), pai=v, bis=0); esfera('mc', .05, (w * .32 - .36, -.12, 1.0), LATE(), v, 10); toldo((0, -.05, h * .50), w * .98, 1.15, (c, '#FFF8EC'), v)
    for x in (-w * .27, w * .27): caixa('jv', (.85, .08, 1.15), (x, -.02, h * .76), C_('#7AB0D8', .15, .15, .8), pai=v, bis=0); [caixa('jm', (1.0, .12, .10), (x, -.05, h * .76 + e * .60), cal, pai=v, bis=.02) for e in (-1, 1)]; [caixa('jm', (.09, .12, 1.2), (x + e * .45, -.05, h * .76), cal, pai=v, bis=.02) for e in (-1, 0, 1)]; caixa('jf', (1.0, .28, .20), (x, -.18, h * .76 - .75), k, pai=v, bis=.03); pedras('fl', np.array([(x - .4 + j * .115, -.18, h * .76 - .68) for j in range(8)]), np.full(8, .13), i + int(x > 0), 2, pal=['#5AAA4A', '#FF6A8A', '#FFD23E', '#5AAA4A', '#FFFFFF']).parent = v
    return v
def poda(p, s=1., i=0, pai=None):
    """ball tree in a pot"""
    v = vazio('poda', p, pai); v.scale = (s,) * 3; torno('v', [(.001, 0), (.30, 0), (.38, .5), (.42, .52), (.42, .60), (.34, .60)], (0, 0, 0), C_(('#E8864A', '#3EA0C8', '#E85A8A')[i % 3], .6), n=26, pai=v); cil('t', .05, .9, (0, 0, 1.0), C_('#8A5A34', .9), n=10, pai=v); r = rg(i); a = r.normal(size=(70, 3)); a /= np.linalg.norm(a, axis=1)[:, None]; pedras('cp', a * [.42, .42, .42] + [0, 0, 1.70], r.uniform(.13, .19, 70), i, 2, pal=['#4E9A3E', '#62B04C', '#7CC65E', '#458A38'], irr=(.5, .3)).parent = v; return v
def baloes(p, n=9, seed=1, q0=0, q1=1, pai=None):
    r = rg(seed); C = ('#F0506A', '#FFC83E', '#4AA8E8', '#6ACB6A', '#F08A3A', '#B06AE0')
    v = vazio('bal', p, pai)
    for i in range(n): a = i * 2.4; d = .36 * math.sqrt(i / n) * 1.7; x, y, z = d * math.cos(a), d * math.sin(a) * .7, 1.0 - d * .5 + .12 * r.random(); esfera('b', (.24, .24, .29), (x, y, z), C_(C[i % 6], .22, .06, .7), v, 20); tubo('f', [(x, y, z - .28), (x * .4, y * .4, z - .7), (0, 0, 0)], .006, C_('#FFFFFF'), 4, v)
    tomba(v, lambda q: (tuple(np.array(p) + [.05 * math.sin(q * .07), 0, .03 * math.sin(q * .11)]), (.04 * math.sin(q * .09), .06 * math.sin(q * .07 + 1), 0)), q0, q1); return v
def rua_f(giro=30, castelo_=(0, 44, 0), lojas=5, larg=5.6, y0=2.5, pula=()):
    """pastel street towards the castle"""
    dia(giro, .74, '#A8C8FF', '#E8C0B8'); chao_p(piso_m('pq_rua', '#F2C8B0', '#F8D8C0', '#D89A8A', .9, '#FFF2DC'))
    for i in range(lojas):
        for s in (-1, 1):
            if (i, s) in pula: continue
            loja((s * larg, y0 + i * 4.7, 0), 4.5, 5.4 + .7 * ((i * 2 + (s > 0)) % 3), -s * PI / 2, i * 2 + (s > 0) * 3)
    if castelo_: castelo_f(castelo_, 1.35)
    [PA.poste((s * 3.3, y, 0), 3.4) for s in (-1, 1) for y in (5.2, 14.6, 24.)]; [poda((s * 3.35, y, 0), 1.1, i) for i, (s, y) in enumerate(((-1, 9.8), (1, 9.8), (-1, 19.), (1, 19.)))]; [PA.bandeiras((-4.6, y, 5.0), (4.6, y, 5.0), 15, ('#F0506A', '#FFC83E', '#4AA8E8')) for y in (7.4, 16.8, 26.)]; mata(80, 150, -1, 5, .2, 2.95, c=(0, 0)); longe(-3)
def pipoqueira(p=(0, 0, 0), rot=0., s=1., pai=None):
    """popcorn stand: red box on wheels, glass case full of popcorn, striped roof. 2.3 m wide, sign centre at (0, -.62, 2.06)"""
    v = vazio('pip', p, pai); v.rotation_euler = (0, 0, rot); v.scale = (s,) * 3; vm = C_('#E2362E', .35, esp=.6); o = LATE(); caixa('b', (2.2, .95, .95), (0, 0, .80), vm, pai=v, bis=.05); [caixa('f', (.20, .03, .80), (x, -.485, .80), C_('#FFF6E8', .5), pai=v, bis=.01) for x in np.arange(-.9, 1.0, .36)]; caixa('t', (2.36, 1.1, .08), (0, 0, 1.31), o, pai=v, bis=.02); caixa('fd', (2.04, .06, .95), (0, .40, 1.80), C_('#FFD88A', .8, .2), pai=v, bis=0); [caixa('m', (.07, .07, 1.0), (x, y, 1.82), o, pai=v, bis=.01) for x in (-1.04, 1.04) for y in (-.44, .44)]
    r = rg(7); n = 760; x = r.uniform(-.98, .98, n); y = r.uniform(-.40, .34, n); z = 1.36 + (.52 + .10 * np.sin(x * 4)) * r.random(n) ** .6; pedras('pp', np.c_[x, y, z], r.uniform(.045, .075, n), 7, 1, pal=['#FFFBEA', '#FFF0B8', '#FFE48A', '#FFFFFF'], irr=(.7, .5), mat_=mat('pip_pop', rug=.8, esp=.2, emi=.34, cor_emi='#FFEBB0', atrib='cor')).parent = v; caixa('pl', (1.7, .06, .34), (0, -.60, 2.36), C_('#FFF6E0', .6), pai=v, bis=.03); caixa('te', (2.4, 1.2, .08), (0, 0, 2.34), vm, pai=v, bis=.02)
    N_ = 12; V, F_, mi = [(0, 0, 3.05)], [], []; a = np.linspace(0, 2 * PI, N_ * 2 + 1); V += [(1.32 * (abs(math.cos(t)) ** .6) * np.sign(math.cos(t)), .74 * (abs(math.sin(t)) ** .6) * np.sign(math.sin(t)), 2.38) for t in a]; [(F_.append((0, i + 1, i + 2)), mi.append(i % 2)) for i in range(N_ * 2)]; malha('cp', V, F_, None, mi=mi, mats=[C_('#E2362E', .8), C_('#FFF6E8', .8)], pai=v); esfera('bo', .10, (0, 0, 3.08), o, v, 14); [roda_p((x, .1, .36), .36, .10, v) for x in (-1.18, 1.18)]; [cil('pe', .05, .33, (x, -.36, .16), o, n=12, pai=v) for x in (-.9, .9)]; luz_ = luz((0, -.2, 2.2), 14, '#FFD88A', .3); luz_.parent = v; return v
# ---------------------------------------------------------------- the boring door
def parede_ch(abre=None, q0=0, q1=1, y=3., larg=9., h=5., escada_=True, xp=0.):
    """dull wall with a dull door (hinge on the left, opens inwards to the viewer with abre(q) 0..1); stairs go down behind it. Door: x = xp, 1.05 wide, 2.15 high"""
    m = _liso('ch_par', '#C9BFAE', '#D4CBBB', .9); m2 = _liso('ch_por', '#A8A294', '#B4AE9F', .7); w = 1.1; H = 2.2; L0 = -larg / 2
    caixa('pa', (xp - w / 2 - L0, .24, h), ((L0 + xp - w / 2) / 2, y + .12, h / 2), m, bis=0); caixa('pa', (larg / 2 - xp - w / 2, .24, h), ((larg / 2 + xp + w / 2) / 2, y + .12, h / 2), m, bis=0); caixa('pa', (w, .24, h - H), (xp, y + .12, (h + H) / 2), m, bis=0); caixa('rod', (larg, .05, .22), (0, y - .02, .11), C_('#9A9284', .9), bis=.01) if not escada_ else [caixa('rod', (a, .05, .22), (x, y - .02, .11), C_('#9A9284', .9), bis=.01) for a, x in ((xp - w / 2 - L0 - .08, (L0 + xp - w / 2) / 2 - .04), (larg / 2 - xp - w / 2 - .08, (larg / 2 + xp + w / 2) / 2 + .04))]
    [caixa('ba', (.10, .30, H + .06), (xp + s * (w / 2 + .03), y + .06, H / 2), C_('#8E887A', .8), bis=.015) for s in (-1, 1)]; caixa('ba', (w + .16, .30, .10), (xp, y + .06, H + .05), C_('#8E887A', .8), bis=.015); caixa('sol', (w, .40, .04), (xp, y + .1, .02), INOX2(), bis=.01)
    d = vazio('porta_ch', (xp - w / 2, y + .02, 0)); caixa('fo', (w - .02, .06, H - .02), (w / 2, 0, H / 2), m2, pai=d, bis=.012); [caixa('fg', (.10, .02, .03), (w - .22, -.04, .98 + k * .0), INOX(), pai=d, bis=.008) for k in (0,)]; cil('mc', .045, .05, (w - .13, -.06, 1.02), INOX(), R90, 20, pai=d); esfera('mb', .062, (w - .13, -.11, 1.02), INOX(), d, 18); caixa('pq', (.74, .015, .30), (w / 2, -.038, 1.60), C_('#EFEAE0', .6), pai=d, bis=.006); caixa('ch', (w - .10, .012, .26), (w / 2, -.036, .16), INOX2(), pai=d, bis=.004)
    if abre: tomba(d, lambda q: ((xp - w / 2, y + .02, 0), (0, 0, -1.95 * abre(q))), q0, q1)
    if escada_:
        c, k = CONC(), C_('#FF9A3E', .8); n = 12; yy = y + .24
        for i in range(n): caixa('de', (1.5, .34, .5), (xp, yy + .29 + i * .32, -.39 - i * .13), c, bis=.012); caixa('dn', (1.5, .08, .06), (xp, yy + .42 + i * .32, -.150 - i * .13), AMAE(), bis=.01)
        caixa('pt', (1.5, .40, .2), (xp, yy - .06, -.10), c, bis=0); [caixa('pl', (.12, 6., 7.), (xp + s * .81, yy + 3., -.6), C_(('#F2A85A', '#5AB8C8')[s > 0], .8), bis=0) for s in (-1, 1)]; [tubo('co', [(xp + s * .68, yy + .2, .95), (xp + s * .68, yy + 3.9, -.62)], .03, AMAE(), 12) for s in (-1, 1)]; caixa('tt', (1.7, 6., .1), (xp, yy + 3., 2.6), CONC2(), bis=0); caixa('fu', (1.7, .1, 9.), (xp, yy + 5.4, -.5), C_('#FFE8B0', .8, .55), bis=0)
        for i, (yl, zl) in enumerate(((yy + .9, 1.9), (yy + 2.6, 1.5), (yy + 4.3, .9))): caixa('lz', (.5, .12, .05), (xp, yl, zl + .35), C_('#FFF6DC', .4, 3.), bis=0); luz((xp, yl, zl), 22, '#FFE0A8', .3)
    return d
def atras_do_carrinho(q0, q1, abre=None, giro=30):
    """new park seen from the back of the popcorn stand: dull wall between two pretty shops"""
    dia(giro, .74, '#A8C8FF', '#E8C0B8'); chao_p(piso_m('pq_rua', '#F2C8B0', '#F8D8C0', '#D89A8A', .9, '#FFF2DC')) if not abre else [caixa('chao', (a, b, .2), (x, y, -.1), piso_m('pq_rua', '#F2C8B0', '#F8D8C0', '#D89A8A', .9, '#FFF2DC'), bis=0) for a, b, x, y in ((60, 40, 0, -16.88),)]
# ---------------------------------------------------------------- the hidden city
COR_T = ('#F28A3A', '#7A5AD8', '#3EB8A8', '#E85A8A', '#3E8AE0', '#F2B83A')
def piso_t():
    if 'tn_piso' in bpy.data.materials: return bpy.data.materials['tn_piso']
    s = No('tn_piso'); X = s.sep(s.tc.outputs['Object']); n = s.ru(s.tc.outputs['Object'], 1.2, 5, .6); c = s.mi(s.fx(n, .3, .7), '#8A90A8', '#A4AAC0'); r = s.ru(s.tc.outputs['Object'], (6., .5, 1.), 4, .7); c = s.mi(s.fx(r, .62, .75, 0, .35), c, '#6A7090'); return s.fim(c, .32, .5)
def lampada_t(p, pai=None, w=0, comp=1.3, eixo_=1): d = (comp, .34, .09) if eixo_ == 0 else (.34, comp, .09); caixa('lt', d, p, CAL(), pai=pai, bis=.02); caixa('lb', (d[0] * .86, d[1] * .86, .04), (p[0], p[1], p[2] - .05), C_('#FFF8E4', .4, 3.2), pai=pai, bis=0); (luz((p[0], p[1], p[2] - .5), w, '#FFF0D6', .5) if w else None)
def cano(a, b, r, cor, pai=None, juntas_=True):
    a, b = np.array(a, float), np.array(b, float); m = C_(cor, .35, esp=.6); tubo('cn', [tuple(a), tuple(b)], r, m, 16, pai); L_ = np.linalg.norm(b - a); u = (b - a) / L_
    if juntas_: [tubo('cj', [tuple(a + u * (t - .05)), tuple(a + u * (t + .05))], r * 1.22, m, 16, pai) for t in np.arange(1., L_, 2.4)]
def corredor(q0=0, q1=1, y0=-6., y1=46., x0=-2.7, x1=2.7, h=3.5, luzes=8, portas=True, coisas=True, lixo=True, lojas_=True):
    """underground street along +y: painted colour bands that change every 8 m, pipes under the ceiling, lamps, bulbs on a wire, shop fronts with awnings, doors, racks with costumes"""
    mundo('ceu4_noite', amb='#D4D4F8', forca=.86, rot=0, chao='#D0B8B0'); L_ = y1 - y0; ym = (y0 + y1) / 2; br = _liso('tn_br', '#F0E8DE', '#FBF4EA', .75); caixa('ps', (x1 - x0 + .4, L_, .1), ((x0 + x1) / 2, ym, -.05), piso_t(), bis=0); caixa('tt', (x1 - x0 + .4, L_, .1), ((x0 + x1) / 2, ym, h + .05), _liso('tn_tt', '#A8AAC8', '#BCBEDA', .9), bis=0); [caixa('fx', (.10, L_, .012), (x, ym, .006), C_('#FFC83E', .5), bis=0) for x in (x0 + 1.15, x1 - 1.15)]
    n = int(L_ / 8) + 1
    for i in range(n):
        ya, yb = y0 + i * 8., min(y0 + (i + 1) * 8., y1); k = C_(COR_T[i % 6], .6)
        for x, s in ((x0, -1), (x1, 1)): caixa('pw', (.2, yb - ya, h), (x + s * .1, (ya + yb) / 2, h / 2), br, bis=0, eixo=1); caixa('pf', (.03, yb - ya, 1.25), (x - s * .012, (ya + yb) / 2, .85), k, bis=0, eixo=1); caixa('pr', (.05, yb - ya, .18), (x - s * .02, (ya + yb) / 2, .09), C_('#5A5470', .7), bis=0, eixo=1); [caixa('pf2', (.03, yb - ya, .08), (x - s * .012, (ya + yb) / 2, z), k, bis=0, eixo=1) for z in (1.62,)]
    for y in np.arange(y0 + 2, y1, 4.): caixa('vg', (x1 - x0, .28, .26), ((x0 + x1) / 2, y, h - .13), CONC(), bis=.03)
    for i, y in enumerate(np.arange(y0 + 4, y1, 4.)): lampada_t((0., y, h - .12), None, 58 if i < luzes else 0, 1.5)
    cano((x0 + .32, y0, h - .42), (x0 + .32, y1, h - .42), .13, '#E2403E'); cano((x0 + .66, y0, h - .34), (x0 + .66, y1, h - .34), .08, '#3E8AE0'); cano((x0 + .28, y0, h - .72), (x0 + .28, y1, h - .72), .07, '#4AB86A')
    for j, c in enumerate(('#F28A3A', '#7A5AD8', '#E85A8A')): X = -.32 + j * .32; caixa('rt', (.13, L_, .010), (X, ym, .006), C_(c, .45), bis=0); [malha('rs', [(X - .20, y, .014), (X + .20, y, .014), (X, y + .42, .014)], [(0, 1, 2)], C_(c, .45)) for y in np.arange(y0 + 1. + j * 1.1, y1 - 1, 3.3)]
    if lixo: cano((x1 - .42, y0, h - .46), (x1 - .42, y1, h - .46), .27, '#A8B4C8')
    for j, y in enumerate((3.2, 7.2, 11.2, 15.2, 19.2)): P_ = [(x0 + .1 + (x1 - x0 - .2) * t, y, h - .32 - 1.3 * t * (1 - t)) for t in np.linspace(0, 1, 15)]; tubo('fio', P_, .012, PRE(), 6); [esfera('lz', .055, (p[0], p[1], p[2] - .06), C_(('#FFE48A', '#FF9AC8', '#8AF0FF')[i % 3], .4, 2.4), None, 10) for i, p in enumerate(P_[1:-1])]
    if lojas_:
        for i, (s, y, c) in enumerate(((-1, 6.6, '#E8564A'), (1, 8.6, '#2EA090'), (-1, 12.8, '#F09A2E'), (1, 14.8, '#7A5AC8'), (-1, 19., '#3E7CD0'), (1, 21., '#D8508A'))):
            x = x0 if s < 0 else x1; caixa('vt', (.06, 2.3, 1.35), (x - s * .03, y, 1.45), C_('#FFE6B0', .2, 1.0, .6), bis=0); [caixa('vm', (.10, 2.46, .10), (x - s * .05, y, z), C_(c, .5), bis=.02) for z in (.74, 2.16)]; [caixa('vm', (.10, .10, 1.45), (x - s * .05, y + e, 1.45), C_(c, .5), bis=.02) for e in (-1.18, 0, 1.18)]; t = toldo((x - s * .02, y, 2.42), 2.5, .72, (c, '#FFF8EC')); t.rotation_euler = (0, 0, PI / 2 * (1 if s < 0 else -1)); [esfera('br', .16, (x - s * .12, y + e, .96), C_(('#E8564A', '#3E9AE8', '#FFC83E')[(i + j) % 3], .5), None, 12) for j, e in enumerate((-.75, -.25, .35, .85))]
    if portas: [(caixa('pt', (.05, 1.0, 2.1), (x - s * .03, y, 1.05), C_(c, .6), bis=.02, eixo=2), caixa('pb', (.09, .10, 2.2), (x - s * .03, y - .55, 1.1), CAL(), bis=.01), caixa('pb', (.09, .10, 2.2), (x - s * .03, y + .55, 1.1), CAL(), bis=.01), caixa('pb', (.09, 1.2, .10), (x - s * .03, y, 2.2), CAL(), bis=.01), esfera('mc', .05, (x - s * .10, y + .38, 1.0), LATE(), None, 10)) for x, s, y, c in ((x1, 1, 4.6, '#FFF2DC'), (x0, -1, 9.6, '#FFF2DC'), (x1, 1, 17.5, '#FFF2DC'))]
    if coisas: arara((x0 + .55, 3.4, 0), PI / 2, 1); arara((x1 - .55, 11.4, 0), PI / 2, 2); arara((x0 + .55, 16., 0), PI / 2, 3); poda((x1 - .5, 6.2, 0), .9, 0); poda((x0 + .5, 10.8, 0), .9, 1)
def arara(p, rot=0., seed=1, pai=None, larg=2.2):
    """rolling rack with costumes: space suits, gowns, capes, cowboy vests"""
    v = vazio('ara', p, pai); v.rotation_euler = (0, 0, rot); m = INOX(); r = rg(seed); [tubo('t', [(s * larg / 2, 0, .1), (s * larg / 2, 0, 1.75)], .022, m, 10, v) for s in (-1, 1)]; tubo('t', [(-larg / 2, 0, 1.75), (larg / 2, 0, 1.75)], .022, m, 10, v); [tubo('t', [(s * larg / 2, -.28, .08), (s * larg / 2, .28, .08)], .022, m, 10, v) for s in (-1, 1)]; C = ('#E8432E', '#F27AB4', '#F4F2FA', '#4AB04E', '#9464DC', '#FFC83E', '#3E8AE8', '#8A5228')
    for i, x in enumerate(np.linspace(-larg / 2 + .18, larg / 2 - .18, 8)): c = C[(i * 3 + seed) % 8]; L_ = r.uniform(.8, 1.2); tubo('gc', [(x, 0, 1.75), (x, 0, 1.66)], .008, m, 6, v); o = varrido('ro', [(0., 0, .03, .03), (.05, -.02, .16, .05), (.25, 0, .17, .06), (.55, 0, .18, .07), (L_, 0, .24, .10), (L_ + .02, 0, .02, .02)], C_(c, .9), 26, 18, v); o.rotation_euler = (0, PI / 2, PI / 2); o.location = (x, 0, 1.66); o.rotation_euler = (0, PI / 2, 0); o.scale = (1, 1.4, .8)
    return v
def carrinho_g(p=(0, 0, 0), rot=0., s=1., cor='#FF8AC0', pai=None):
    """golf cart, front looks to local -y; seat top at (0, .25, .80), steering wheel at (-.30, -.32, 1.05)"""
    v = vazio('golf', p, pai); v.rotation_euler = (0, 0, rot); v.scale = (s,) * 3; k = C_(cor, .3, esp=.6); br = CAL(); pr = PRE(); almof('ch', (1.25, 2.3, .20), (0, 0, .42), pr, .06, pai=v); almof('fr', (1.22, .62, .50), (0, -.98, .62), k, .14, pai=v); almof('fr2', (1.18, .22, .62), (0, -.72, .78), k, .08, (.18, 0, 0), v); [(cil('fa', .11, .06, (x, -1.30, .68), LATE(), R90, 22, pai=v), cil('fl', .085, .08, (x, -1.31, .68), C_('#FFF6D0', .3, 2.), R90, 20, pai=v)) for x in (-.42, .42)]; caixa('pc', (1.16, .10, .12), (0, -1.30, .44), INOX(), pai=v, bis=.03)
    almof('as', (1.10, .52, .18), (0, .25, .72), C_('#FFF2DC', .7), .06, pai=v); almof('en', (1.10, .14, .50), (0, .56, 1.02), C_('#FFF2DC', .7), .06, (-.12, 0, 0), v); almof('cx', (1.12, .60, .36), (0, .30, .52), k, .05, pai=v); almof('tr', (1.22, .62, .42), (0, .92, .64), k, .10, pai=v); [tubo('co', [(x, y, .62), (x, y * .96, 1.98)], .028, br, 12, v) for x in (-.56, .56) for y in (-.70, .62)]; almof('te', (1.36, 1.72, .10), (0, -.04, 2.02), k, .05, pai=v); toldo((0, -.92, 1.99), 1.30, .06, ('#FFFFFF', cor), v, 9, .1)
    tubo('vo', [(-.30, -.62, .86), (-.30, -.36, 1.08)], .022, pr, 10, v); torno('vw', [(.165, -.02), (.20, -.02), (.20, .02), (.165, .02), (.165, -.02)], (-.30, -.34, 1.09), pr, (.85, 0, 0), 32, pai=v); [roda_p((x, y, .26), .26, .17, v, cor) for x in (-.60, .60) for y in (-.82, .82)]; return v
def cantina(q0=0, q1=1):
    """staff cafeteria: serving counter with a steaming soup pot, tables, menu board, stripes on the wall. Hero table at (0, .9): top z = .76"""
    mundo('ceu4_noite', amb='#D8D0F0', forca=.62, rot=0, chao='#C8A8A0'); br = _liso('tn_br', '#E8E2DC', '#F6F0E8', .75); caixa('ps', (14, 16, .1), (0, 3, -.05), mtex_('cn_piso', 'marmore_x', (.55, .55), rug=.35, esp=.5, tinta='#FFE8D8', cor_mul=1.1), bis=0); caixa('pf', (14, .2, 3.4), (0, 6.5, 1.7), br, bis=0); [caixa('pl', (.2, 16, 3.4), (s * 6., 3, 1.7), br, bis=0) for s in (-1, 1)]; caixa('tt', (14, 16, .1), (0, 3, 3.45), CONC2(), bis=0); [caixa('fa', (12, .03, .30), (0, 6.38, z), C_(c, .6), bis=0) for z, c in ((1.55, '#F28A3A'), (1.23, '#FFC83E'), (.91, '#3EB8A8'))]
    caixa('bl', (5.4, .8, 1.0), (.6, 5.0, .5), C_('#3EB8A8', .5), bis=.03); caixa('bt', (5.6, .95, .07), (.6, 5.0, 1.03), INOX(), bis=.02); caixa('bv', (5.4, .06, .5), (.6, 4.75, 1.55), mat('cn_vid', '#CFEFFF', rug=.05, esp=1., emi=.12), bis=.01); [torno('pa', [(.001, 0), (.30, 0), (.33, .05), (.33, .40), (.36, .42), (.30, .42), (.30, .36), (.001, .36)], (x, 5.05, 1.07), INOX(), n=34) for x in (-1.1, .3)]; [cil('so', .29, .02, (x, 5.05, 1.42), C_(c, .4), n=30) for x, c in ((-1.1, '#F58A2A'), (.3, '#C84A3A'))]; [pao((1.5 + i * .3, 5.0, 1.07), 2, 1.2) for i in range(4)]
    caixa('mn', (2.5, .06, .95), (2.35, 6.36, 2.55), C_('#2E3A3A', .9), bis=.02); caixa('mm', (2.65, .05, 1.08), (2.35, 6.38, 2.55), NOG(), bis=.02); [cano((-6, 6.1, z), (6, 6.1, z), r, c) for z, r, c in ((3.22, .12, '#E2403E'),)]
    def mesa(x, y, w=1.7, d=.95, c='#FFF6E8'): almof('mt', (w, d, .06), (x, y, .73), C_(c, .35), .025); cil('mp', .06, .72, (x, y, .36), INOX(), n=16); torno('mb', [(.38, 0), (.36, .04), (.06, .08)], (x, y, 0), INOX(), n=30)
    mesa(0, .9); mesa(-3.3, 2.9); mesa(3.4, 2.8); [torno('ban', [(.001, .46), (.21, .46), (.23, .42), (.21, .40), (.04, .38), (.04, .05), (.20, 0)], (x, y, 0), C_(c, .5), n=28) for x, y, c in ((0, 1.72, '#E8432E'), (-3.3, 3.75, '#3E8AE8'), (3.4, 3.65, '#FFC83E'), (-4.4, 2.9, '#4AB86A'), (4.6, 2.7, '#E8432E'))]
    torno('tig', [(.001, .0), (.13, .0), (.15, .02), (.27, .13), (.29, .17), (.26, .17), (.22, .10), (.001, .09)], (0, .72, .76), C_('#3E8AE8', .25, esp=.7), n=40); cil('sop', .245, .01, (0, .72, .905), C_('#F58A2A', .25, .12), n=36); pao((.52, .86, .76), 2, 1.3); pao((.62, .66, .76), 2, 1.1); cil('cop', .07, .18, (-.52, .72, .85), C_('#FF7A6E', .3), n=20)
    for x in (-3., 0, 3.): lampada_t((x, 1.4, 3.36), None, 60, 1.6, 0); lampada_t((x, 4.6, 3.36), None, 34, 1.6, 0)
from moeda3d import pao
def descanso(q0=0, q1=1, porta_=None):
    """tiny break room: sofa, lockers, vending machine, crown on a hook, lamp. Sofa seat at (0, 1.55, .46). porta_(q) 0 open .. 1 shut: a door swings shut in front of the lens at y = -1.5"""
    mundo('ceu4_noite', amb='#E0C8E8', forca=.55, rot=0, chao='#C8A0A8'); caixa('ps', (9, 9, .1), (0, 1, -.05), mtex_('dc_piso', 'parquet', (.5, .5), rug=.5, esp=.4, tinta='#FFE0C8', cor_mul=1.25), bis=0); m = _liso('dc_par', '#F4B8C8', '#FBC8D4', .85); caixa('pf', (9, .2, 3.4), (0, 2.6, 1.7), m, bis=0); [caixa('pl', (.2, 9, 3.4), (s * 2.9, 1, 1.7), m, bis=0) for s in (-1, 1)]; caixa('tt', (9, 9, .1), (0, 1, 3.3), CAL(), bis=0); caixa('rp', (6, .05, .16), (0, 2.48, .08), CAL(), bis=.01)
    s = C_('#3EA8B8', .9); almof('so', (1.9, .85, .34), (0, 1.75, .30), s, .10); almof('se', (1.9, .30, .70), (0, 2.18, .70), s, .12); [almof('sb', (.28, .90, .52), (k * 1.02, 1.75, .42), s, .11) for k in (-1, 1)]; [almof('al', (.44, .18, .42), (k * .62, 1.95, .70), C_(c, .9), .08, (.3, 0, .2 * k)) for k, c in ((-1, '#FFC83E'), (1, '#F2709E'))]
    for i in range(3): almof('ar', (.42, .46, 1.9), (-2.35 + i * .44, 2.28, .96), C_(('#F28A3A', '#7A5AD8', '#3EB8A8')[i], .45), .02); [caixa('ag', (.22, .02, .02), (-2.35 + i * .44, 2.04, z), PRE(), bis=0) for z in (1.62, 1.56, 1.50)]; cil('am', .025, .04, (-2.22 + i * .44, 2.03, 1.05), LATE(), R90, 12)
    almof('vm', (.86, .60, 1.95), (1.92, 2.22, .98), C_('#E2362E', .4), .04); caixa('vv', (.56, .03, 1.25), (1.84, 1.91, 1.20), C_('#FFF0D0', .3, .8), bis=.01); r = rg(2); [cil('lt', .05, .14, (1.64 + i * .13, 1.88, .74 + j * .28), C_(('#3E8AE8', '#4AB86A', '#F28A3A', '#9464DC')[(i + j) % 4], .3), n=14) for i in range(4) for j in range(4)]; caixa('vb', (.14, .03, .30), (2.24, 1.91, 1.3), INOX2(), bis=.01)
    caixa('mc', (.80, .46, .05), (0, .85, .40), NOG(), bis=.02); [cil('mp', .025, .38, (x, y, .19), NOG2(), n=10) for x in (-.33, .33) for y in (.68, 1.02)]; caixa('ql', (1.0, .05, .72), (0, 2.47, 1.85), LATE(), bis=.02); caixa('qt', (.88, .03, .60), (0, 2.44, 1.85), C_('#7AC8F0', .8), bis=0); esfera('sl', (.12, .02, .12), (.22, 2.42, 1.95), C_('#FFE48A', .5, .4), None, 18); malha('mt', [(-.44, 2.42, 1.55), (.44, 2.42, 1.55), (.44, 2.42, 1.68), (.15, 2.42, 1.86), (-.12, 2.42, 1.66), (-.28, 2.42, 1.80), (-.44, 2.42, 1.68)], [tuple(range(7))], C_('#5AB04A', .9)); luz((0, -.6, 2.5), 90, '#FFE8D0', .8); luz((-1.6, .6, 2.2), 30, '#FFD0E0', .5); _abajur_p((-1.38, 1.9, 0))
    if porta_:
        v = vazio('pd', (-.62, -1.5, 0)); caixa('fo', (1.24, .07, 2.4), (.62, 0, 1.2), C_('#FFF2DC', .5), pai=v, bis=.02); caixa('pl', (.92, .03, .50), (.62, -.05, 1.52), C_('#F2709E', .6), pai=v, bis=.03); esfera('mc', .055, (1.12, -.09, 1.02), LATE(), v, 16); tomba(v, lambda q: ((-.62, -1.5, 0), (0, 0, 1.75 * (1 - porta_(q)))), q0, q1); [caixa('bt', (.12, .20, 2.5), (x, -1.5, 1.25), C_('#E85A8A', .6), bis=.02) for x in (-.69, .69)]; caixa('bt', (1.5, .20, .12), (0, -1.5, 2.46), C_('#E85A8A', .6), bis=.02); [caixa('pw', (3., .14, 3.4), (s * 2.25, -1.5, 1.7), _liso('tn_br', '#E8E2DC', '#F6F0E8', .75), bis=0) for s in (-1, 1)]; caixa('pw', (1.5, .14, .9), (0, -1.5, 2.97), _liso('tn_br', '#E8E2DC', '#F6F0E8', .75), bis=0); luz((.2, -2.6, 2.4), 40, '#FFF0D6', .5)
def _abajur_p(p): cil('ab', .13, .04, (p[0], p[1], .02), LATE(), n=20); cil('ah', .015, 1.35, (p[0], p[1], .68), LATE(), n=8); cil('ac', .22, .26, (p[0], p[1], 1.42), C_('#FFD98A', .8, 1.4), n=26, r2=.13, tampa=False)
# ---------------------------------------------------------------- the park cut open
ZT = 4.2                                                          # height of the ground the visitors walk on
def solo_c(nome, a, b, c): return camada(nome, (a, b, c), 1.)
def corte_p(q0=0, q1=1, giro=30, luzes=((-9, 60), (-3.5, 60), (2, 60), (7.5, 60), (13, 60))):
    """the park cut open along y = 0: west (x < -4), fairy land (-4..6), space (x > 6) on top; one long corridor below (floor z = 0, ceiling z = 3.4)"""
    dia(giro, .74, '#A8C4FA', '#D8B8C0'); X0, X1 = -22., 24.; br = _liso('tn_br', '#E8E2DC', '#F6F0E8', .75); ym = 9.
    T = ((X0, -4.2, terra_w('terra_c')), (-4.2, 6.2, piso_m('pq_rua', '#F2C8B0', '#F8D8C0', '#D89A8A', .9, '#FFF2DC')), (6.2, X1, piso_m('pq_esp', '#8E84D8', '#A096E4', '#D8D0FF', .62, '#FFE48A')))
    for a, b, m in T: caixa('tp', (b - a, 26, .22), ((a + b) / 2, 13, ZT - .11), m, bis=0)
    caixa('lj', (X1 - X0, 26, .42), (1., 13, ZT - .43), CONC(), bis=0); caixa('lj2', (X1 - X0, .04, .16), (1., -.015, ZT - .30), listrado(), bis=0); caixa('lk', (X1 - X0, .10, .10), (1, -.02, ZT - .02), CAL(), bis=.01)
    caixa('ps', (X1 - X0, 5., .16), (1., 2.5, -.08), piso_t(), bis=0); caixa('pf', (X1 - X0, .2, 3.56), (1., 5., 1.78), br, bis=0); K = [(X0, -4.2, '#F28A3A'), (-4.2, 6.2, '#E85A8A'), (6.2, X1, '#7A5AD8')]
    for a, b, c in K: caixa('fa', (b - a, .03, 1.2), ((a + b) / 2, 4.88, .90), C_(c, .6), bis=0); caixa('fb', (b - a, .03, .08), ((a + b) / 2, 4.88, 1.65), C_(c, .6), bis=0)
    lm = solo_c('ct_t', '#8A5A3A', '#A8744A', '#C8986A'); caixa('so', (X1 - X0, 26, 7.), (1., 13., -3.66), lm, bis=0); r = rg(5); n = 150; pedras('pd', np.c_[r.uniform(X0, X1, n), np.full(n, .02), r.uniform(-6, -.4, n)], r.uniform(.08, .26, n), 5, 1, pal=['#C8A888', '#A88868', '#8A6A58'])
    for x in np.arange(-20, 24, 4.4): caixa('pi', (.42, .5, 3.56), (x, .35, 1.78), CONC(), bis=.03, eixo=2)
    cano((X0, 4.5, 3.05), (X1, 4.5, 3.05), .14, '#E2403E'); cano((X0, 4.6, 2.72), (X1, 4.6, 2.72), .08, '#3E8AE0'); cano((X0, 3.6, 3.12), (X1, 3.6, 3.12), .22, '#A8B4C8')
    for x, w in luzes: lampada_t((x, 2.4, 3.46), None, w, 1.6, 0)
    [(caixa('pt', (1.0, .05, 2.1), (x, 4.86, 1.05), C_('#FFF2DC', .6), bis=.02, eixo=2), [caixa('pb', (.10, .09, 2.2), (x + s * .55, 4.85, 1.1), CAL(), bis=.01) for s in (-1, 1)], caixa('pb', (1.2, .09, .10), (x, 4.85, 2.2), CAL(), bis=.01)) for x in (-12., -1.6, 9.8, 17.)]; arara((-7.2, 4.3, 0), 0, 1); arara((4.0, 4.3, 0), 0, 2); arara((13., 4.3, 0), 0, 3)
    # on top
    fachada_w((-8.0, 6., ZT), 4.6, 5.0, '#D8854A', 0, 0); fachada_w((-13., 6.4, ZT), 4.6, 5.8, '#E8C07A', 0, 1); fachada_w((-18., 6., ZT), 4.6, 4.8, '#C8604A', 0, 2); cacto((-5.1, 3., ZT), .95); cacto((-10.6, 2.2, ZT), .8); IN.barril((-6.4, 3.8, ZT), s=1.2)
    castelo_f((1., 11., ZT), .92); poda((-3.2, 4.2, ZT), 1.2, 0); poda((5.0, 4.2, ZT), 1.2, 1); PA.poste((-1.9, 3.8, ZT), 3.4); PA.poste((3.8, 3.8, ZT), 3.4)
    foguete((10.6, 9., ZT), .95); domo_e((17.5, 11, ZT), 3.6, '#3EC4C8'); lampada_e((7.6, 3.6, ZT)); lampada_e((13.6, 3.6, ZT), None, '#FF9AD8'); planeta((7.4, 12., ZT + 6.), .9, '#F2A23E', '#FFD98A', '#E85A8A', False); mata(60, 130, ZT - 1, 5, .2, 2.95, c=(0, 0)); luz((1., -4., 1.6), 160, '#FFF0D6', 1.); luz((-9., -4., 1.6), 160, '#FFF0D6', 1.); luz((10., -4., 1.6), 160, '#FFF0D6', 1.)
# ---------------------------------------------------------------- one floor too high
def obra_p(giro=40):
    """building site: the new park stands on concrete pillars, one floor above the ground. Deck top z = 4.6, front edge y = 9"""
    dia(giro, .70, '#A8C8FA', '#D8A878'); chao_p(terra_w()); Z = 4.6; caixa('dk', (26, 18, .5), (0, 18, Z - .25), CONC(), bis=.03); caixa('dl', (26.1, .12, .16), (0, 8.96, Z - .25), listrado(), bis=0); caixa('gr', (25.6, 17.6, .1), (0, 18, Z + .02), piso_m('pq_rua', '#F2C8B0', '#F8D8C0', '#D89A8A', .9, '#FFF2DC'), bis=0); [cil('pi', .42, Z - .5, (x, y, (Z - .5) / 2), CONC(), n=26) for x in np.arange(-12, 12.1, 4.) for y in (9.8, 14.5, 19.5, 25.)]; [caixa('pb', (1.2, 1.2, .3), (x, 9.8, .15), CONC2(), bis=.04) for x in np.arange(-12, 12.1, 4.)]
    castelo_f((0, 17, Z), .92, obra_=True); obra((2.2, 14.6, Z), 2.6, 6.0, 1.2, n=3); obra((-.4, 13.9, Z), 2.4, 3.6, 1.2); guindaste((8.6, 22, Z), 13., 11., 2.6, 1.); [poda((x, 10.6, Z), 1.35, i) for i, x in enumerate((-9.5, -5.6, 5.8, 9.6))]; PA.poste((-7.6, 10.2, Z), 3.); PA.poste((7.4, 10.2, Z), 3.)
    m = MADR_('#D8A468'); L_ = 5.4; a = .30; e = vazio('esc', (-6.0, 8.6, 0)); e.rotation_euler = (-.22, 0, 0); [tubo('el', [(s * .28, 0, 0), (s * .28, 0, L_)], .045, m, 8, e) for s in (-1, 1)]; [tubo('ed', [(-.28, 0, z), (.28, 0, z)], .03, m, 8, e) for z in np.arange(.4, L_, .42)]
    r = rg(3); [caixa('tj', (.40, .20, .13), (-3.3 + (i % 4) * .42 + .1 * (j % 2), 4.6 + .22 * (i // 4), .07 + j * .135), mtex_('ob_tj', 'marmore', (1, 1), rug=.9, tinta='#E8784A', cor_mul=1.1), (0, 0, r.normal(0, .03)), .01) for j in range(4) for i in range(8)]; [caixa('sc', (.62, .40, .22), (3.0 + (i % 2) * .66, 5.0, .11 + (i // 2) * .22), C_('#E8DCC8', .9), (0, 0, r.normal(0, .08)), .08) for i in range(5)]; mata(60, 150, -1, 5, .2, 2.95, c=(0, 0)); longe(-3); seixos((-6, 6, -3, 8), 260); JO.frente('verde', [(-2.4, -.6, .4), (2.4, -.4, .45)])
MADR_ = lambda c: mtex_('mdr' + c, 'dormente', (1., 1.), alt='dormente_alt', rug=.85, tinta=c, cor_mul=1.5)
# ---------------------------------------------------------------- the whole park as a round island
def roda_gig(p, r=4., s=1., pai=None, q0=0, q1=1, vel=.012):
    v = vazio('rg', p, pai); v.scale = (s,) * 3; m, k = CAL(), C_('#E85A8A', .5); h = r + .9; [tubo('p', [(sx * r * .55, sy * .5, 0), (0, sy * .3, h)], .09, m, 10, v) for sx in (-1, 1) for sy in (-1, 1)]; w = vazio('rw', (0, 0, h), v)
    for y in (-.28, .28): tubo('a', [(r * math.cos(t), y, r * math.sin(t)) for t in np.linspace(0, 2 * PI, 49)], .07, k, 10, w); [tubo('ra', [(0, y, 0), (r * math.cos(t), y, r * math.sin(t))], .035, m, 6, w) for t in np.arange(12) * PI / 6]
    C = ('#FFC83E', '#3E8AE8', '#4AB86A', '#F28A3A', '#9464DC', '#E8432E')
    for i in range(12): t = i * PI / 6; g = vazio('gb', (r * math.cos(t), 0, r * math.sin(t)), w); almof('g', (.62, .52, .46), (0, 0, -.42), C_(C[i % 6], .4), .10, pai=g); caixa('gt', (.66, .56, .05), (0, 0, -.02), C_(C[(i + 2) % 6], .4), pai=g, bis=.02); tomba(g, lambda q, t=t: ((r * math.cos(t), 0, r * math.sin(t)), (0, vel * (q - q0), 0)), q0, q1)
    tomba(w, lambda q: ((0, 0, h), (0, -vel * (q - q0), 0)), q0, q1); return v
def tenda(p, r=2.2, h=2., cores=('#E2362E', '#FFF6E8'), s=1., pai=None):
    """striped circus tent"""
    v = vazio('ten', p, pai); v.scale = (s,) * 3; n = 24; a = np.linspace(0, 2 * PI, n, endpoint=False); V = [(k * r * math.cos(t), k * r * math.sin(t), z) for k, z in ((1., 0), (1., h * .55), (1.12, h * .55), (.45, h * .95), (.02, h * 1.5)) for t in a]; malha('t', V, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(4) for i in range(n)], None, mi=[(i // 2) % 2 for j in range(4) for i in range(n)], mats=[C_(c, .85) for c in cores], pai=v); tubo('m', [(0, 0, h * 1.5), (0, 0, h * 1.85)], .03, LATE(), 6, v); malha('f', [(0, 0, h * 1.85), (.6, 0, h * 1.74), (0, 0, h * 1.62)], [(0, 1, 2)], C_('#FFD23E', .8), pai=v); return v
RI = 15.
def ilha(q0=0, q1=1, abre=None, giro=35, base=True):
    """round park seen from above: castle in the middle, wild west on the left, outer space in front, food court on the right, fair behind. abre(q) 0..1 lifts the whole park like a lid (hinge at the back) and shows the corridors below"""
    dia(giro, .74, '#A8C8FF', '#8EA868'); terreno(lambda X, Y: 0 * X, foco=(0, 0)); mata(34, 420, 0, 5, 0, 6.283, c=(0, 0), t=(1.6, 3.2)); mata(60, 300, 0, 8, 0, 6.283, c=(0, 0), t=(2., 4.)); longe(-3); ZB = 1.7
    dobra = vazio('dobra', (0, RI, ZB)); L_ = vazio('tampa', (0, -RI, 0), dobra); n = 96; a = np.linspace(0, 2 * PI, n, endpoint=False); cil('dc', RI, .55, (0, 0, -.28), CONC(), n=n, pai=L_); torno('bd', [(RI, -.40), (RI + .10, -.40), (RI + .10, .06), (RI - .25, .06)], (0, 0, 0), listrado(), n=n, pai=L_)
    for i, (x, c, r) in enumerate(((-9., '#E2403E', .22), (-6., '#A8B4C8', .42), (-2.4, '#3E8AE0', .22), (1.2, '#FFC83E', .22), (4.6, '#A8B4C8', .42), (8.6, '#4AB86A', .22))): y = math.sqrt(RI * RI - x * x) - .8; tubo('ct', [(x, -y, -.75), (x, y, -.75)], r, C_(c, .45, .12), 14, L_); [tubo('cj', [(x, u - .12, -.75), (x, u + .12, -.75)], r * 1.25, C_(c, .45, .12), 14, L_) for u in np.arange(-y + 1.5, y, 4.)]
    def setor(a0, a1, r0, r1, m, z): T = np.linspace(a0, a1, 40); V = [(r * math.cos(t), r * math.sin(t), z) for r in (r0, r1) for t in T]; malha('st', V, [(i, 40 + i, 41 + i, i + 1) for i in range(39)], m, pai=L_)
    setor(0, 2 * PI, 0, RI, piso_m('pq_rua', '#F2C8B0', '#F8D8C0', '#D89A8A', .9, '#FFF2DC'), .01); setor(2.45, 4.05, 4.6, RI - .3, terra_w('terra_i'), .03); setor(4.15, 5.35, 4.6, RI - .3, piso_m('pq_esp', '#8E84D8', '#A096E4', '#D8D0FF', .62, '#FFE48A'), .03); setor(.55, 2.35, 4.6, RI - .3, C_('#7CC05A', .95), .03); setor(5.45, 6.70, 4.6, RI - .3, C_('#FFD88A', .9), .03)
    castelo_f((0, 0, .02), .62, pai=L_); [fachada_w((r * math.cos(t), r * math.sin(t), .02), 4.4, 5.2, c, (t - PI) * .9 - .10, i, L_).__setattr__('scale', (.50,) * 3) for i, (r, t, c) in enumerate(((12.2, 2.62, '#D8854A'), (12.6, 2.88, '#E8C07A'), (12.6, 3.18, '#C8604A'), (9.6, 2.74, '#7AA89A'), (9.4, 3.08, '#E8A25A'), (11.8, 3.52, '#D8854A')))]; cacto((-7.6, -4.2, .02), .8, L_); cacto((-6.2, -3.0, .02), .6, L_)
    foguete((1.2, -10.6, .02), .56, L_); domo_e((-3.4, -11.2, .02), 3., '#3EC4C8', .52, L_); torre_e((5.0, -11.4, .02), 7., '#E85A8A', .52, L_); planeta((-.9, -7.6, 2.4), .42, '#F2A23E', '#FFD98A', '#E85A8A', True, L_); planeta((3.6, -7.8, 2.8), .36, '#3EA8E8', '#A8E4FF', None, True, L_)
    [tenda((r * math.cos(t), r * math.sin(t), .02), 1.7, 1.7, c, 1., L_) for r, t, c in ((9., 5.78, ('#E2362E', '#FFF6E8')), (12.2, 6.05, ('#2EA090', '#FFF6E8')), (8.6, 6.42, ('#F09A2E', '#FFF6E8')))]; roda_gig((-4.8, 8.8, .02), 3.6, .95, L_, q0, q1); tenda((4.6, 9.2, .02), 2.6, 2.6, ('#7A5AC8', '#FFE48A'), 1., L_); [poda((r * math.cos(t), r * math.sin(t), .02), .9, i, L_) for i, (r, t) in enumerate(((6.4, .8), (7.4, 1.5), (13.2, 1.1), (13.4, 1.6), (13.2, 2.1), (5.6, 4.1), (5.4, 5.4), (13.4, .7)))]
    tomba(dobra, lambda q: ((0, RI, ZB), (-(abre(q) if abre else 0.) * .78, 0, 0)), q0, q1)
    if abre or base:
        br = _liso('tn_br', '#E8E2DC', '#F6F0E8', .75); cil('bs', RI, .1, (0, 0, .02), piso_t(), n=n); torno('par', [(RI - .30, 0), (RI, 0), (RI, ZB - .6), (RI - .30, ZB - .6), (RI - .30, 0)], (0, 0, 0), CONC(), n=n); h = .95
        def muro(P, c, w=.16): [caixa('mu', (float(np.linalg.norm(np.subtract(b, a_))) + w, w, h), ((a_[0] + b[0]) / 2, (a_[1] + b[1]) / 2, h / 2 + .06), br, (0, 0, math.atan2(b[1] - a_[1], b[0] - a_[0])), .01, None, eixo=0) or caixa('mc', (float(np.linalg.norm(np.subtract(b, a_))) + w, w + .06, .16), ((a_[0] + b[0]) / 2, (a_[1] + b[1]) / 2, h + .08), C_(c, .6), (0, 0, math.atan2(b[1] - a_[1], b[0] - a_[0])), .01, None, eixo=0) for a_, b in zip(P, P[1:])]
        for k, c in enumerate(('#F28A3A', '#7A5AD8', '#FFC83E', '#3EB8A8', '#E85A8A', '#3E8AE0')):
            t0, t1 = k * PI / 3 + .16, (k + 1) * PI / 3 - .16; t0 += PI / 6; t1 += PI / 6; muro([(r * math.cos(t), r * math.sin(t)) for r, t in [(4.6, t) for t in np.linspace(t0 + .10, t1 - .10, 6)] + [(8.2, t) for t in np.linspace(t1, t0, 8)] + [(4.6, t0 + .10)]], c); muro([(r * math.cos(t), r * math.sin(t)) for r, t in [(10.2, t) for t in np.linspace(t0, t1, 9)] + [(13.6, t) for t in np.linspace(t1 + .03, t0 - .03, 10)] + [(10.2, t0)]], c); setor2(t0 + .1, t1 - .1, 4.7, 8.1, C_(c, .7), .08); setor2(t0, t1, 10.3, 13.5, C_(c, .7), .08)
        [luz((9.2 * math.cos(t), 9.2 * math.sin(t), 1.4), 26, '#FFE8B8', .4) for t in np.arange(6) * PI / 3 + PI / 6 * 0]; luz((0, 0, 1.5), 40, '#FFE8B8', .5)
def setor2(a0, a1, r0, r1, m, z): T = np.linspace(a0, a1, 24); malha('st2', [(r * math.cos(t), r * math.sin(t), z) for r in (r0, r1) for t in T], [(i, 24 + i, 25 + i, i + 1) for i in range(23)], m)
=======
# parque3d.py : cheerful theme park (dragon trash can, candy castle, big wheel, shops, wall with a hidden door), the tunnel street under it, golf cart, trash pipe, giant crusher, park cut open, space land
from moeda3d import *
from elevador3d import listrado, ferro_velho, mtex_, CONC, CONC2, CAL, INOX, INOX2, PRE, AMAE, VERE, bexiga, molinha, _liso
from mov import lisa, quica
from parque_medidas import *
PI = math.pi
VDR = lambda: _liso('dr_verde', '#2F9A56', '#52C274', .38); VDR2 = lambda: _liso('dr_verde2', '#237A46', '#36A05E', .4); BAR = lambda: _liso('dr_bar', '#F6DC92', '#FFEDB4', .5); CHI = lambda: mat('dr_chif', '#FFC83E', rug=.35, esp=.6); LAR_ = lambda: mat('dr_lar', '#FF7A32', rug=.45, esp=.4); BOC = lambda: mat('dr_boca', '#6E1630', rug=.6); LIN = lambda: mat('dr_ling', '#F0607E', rug=.4, esp=.5); DEN = lambda: mat('dr_dente', '#FFFDF2', rug=.3, esp=.6); PRT = lambda: mat('dr_preto', '#1E1A26', rug=.25, esp=.8)
def cone(nome, r, h, p, m, rot=(0, 0, 0), pai=None, n=20): return torno(nome, [(.001, 0), (r, 0), (r * .72, h * .35), (r * .38, h * .72), (.004, h)], p, m, rot, n, pai=pai)
def lixeira(p=(0, 0, 0), rot=0., s=1., pai=None, corpo=True):
    """trash can shaped like a dragon with its mouth wide open. +x = front, mouth at z = .98, 1.65 m tall"""
    v = vazio('lix', p, pai); v.rotation_euler = (0, 0, rot); v.scale = (s,) * 3; g, g2, b, bo = VDR(), VDR2(), BAR(), BOC()
    if corpo:
        torno('corpo', [(.001, 0), (.34, 0), (.38, .04), (.41, .22), (.40, .46), (.35, .64), (.30, .80), (.26, .95)], (0, 0, 0), g, n=56, pai=v); esfera('panca', (.20, .29, .36), (.225, 0, .37), b, v, 36)
        for i, z in enumerate((.16, .29, .42, .55)): w = (.24, .285, .28, .22)[i]; tubo('dobra', [(.225 + .20 * math.sqrt(max(0, 1 - ((z - .37) / .36) ** 2 - (t * w / .29) ** 2)) + .004, t * w, z) for t in np.linspace(-.96, .96, 15)], .008, mat('dr_dob', '#D8A84E', rug=.6), 6, v)
        for sg in (-1, 1):
            esfera('pe', (.19, .13, .095), (.29, sg * .24, .075), g, v, 24); [cone('garra', .032, .10, (.45, sg * .24 + d, .045), DEN(), (0, PI / 2, 0), v, 12) for d in (-.07, 0, .07)]; esfera('bra', (.085, .075, .17), (.26, sg * .37, .54), g, v, 20).rotation_euler = (0, -.7, 0); esfera('mao', .075, (.37, sg * .36, .46), g, v, 18)
            asa = [(0, 0, 0), (-.16, sg * .22, .26), (-.12, sg * .42, .20), (-.20, sg * .50, -.02), (-.10, sg * .30, -.06), (-.06, sg * .20, -.20)]; o = malha('asa', [(x - .24, y + sg * .20, z + .72) for x, y, z in asa], [(0, 1, 2, 3, 4, 5)], LAR_(), pai=v); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .03; bisel(o, .008)
        varrido('rabo', [(-.26, .20, .17, .16), (-.52, .12, .12, .11), (-.76, .13, .08, .08), (-.92, .28, .045, .045), (-.96, .42, .02, .02)], g, 40, 18, v); cone('pontarabo', .09, .16, (-.955, 0, .40), LAR_(), (0, -.1, 0), v)
        [cone('esp', .075 - .008 * i, .17 - .015 * i, (-.36 - .035 * i, 0, .74 - .17 * i), LAR_(), (0, -1.25 - .12 * i, 0), v) for i in range(4)]
    # head: jaw bowl, throat, snout
    q = torno('mand', [(.001, -.22), (.20, -.20), (.33, -.10), (.385, .02), (.39, .07), (.36, .095), (.325, .07), (.27, -.03), (.001, -.09)], (.16, 0, .86), None, (0, .10, 0), 48, v, [g, bo], [0, 0, 0, 0, 0, 0, 1, 1]); q.scale = (1.12, .98, 1.); esfera('garg', (.24, .30, .27), (-.10, 0, 1.02), bo, v, 28); esfera('nuca', (.27, .345, .34), (-.17, 0, 1.06), g, v, 32)
    q = torno('foci', [(.001, .24), (.17, .22), (.30, .14), (.375, .02), (.385, -.05), (.35, -.075), (.31, -.04), (.20, .03), (.001, .06)], (.13, 0, 1.30), None, (0, -.30, 0), 48, v, [g, bo], [0, 0, 0, 0, 0, 0, 1, 1]); q.scale = (1.18, .96, 1.)
    esfera('ling', (.23, .13, .035), (.33, .02, .90), LIN(), v, 24).rotation_euler = (0, .12, 0)
    for k in range(-4, 5):
        a = k * .30; cone('d', .040, .105, (.16 + .40 * math.cos(a), .355 * math.sin(a), .935 - .035 * math.cos(a)), DEN(), (0, 0, 0), v, 12); cone('d', .042, .115, (.105 + .43 * math.cos(a), .345 * math.sin(a), 1.235 + .13 * math.cos(a)), DEN(), (PI, 0, 0), v, 12)
    for sg in (-1, 1):
        esfera('narina', (.045, .045, .05), (.50, sg * .12, 1.555), g, v, 16); esfera('nari', .024, (.535, sg * .125, 1.565), PRT(), v, 12); esfera('olho', .135, (.045, sg * .165, 1.60), mat('dr_olho', '#FFFFFF', rug=.15, esp=.8), v, 28); esfera('pup', (.045, .062, .075), (.158, sg * .150, 1.61), PRT(), v, 20); esfera('palp', (.145, .147, .13), (.022, sg * .167, 1.645), g2, v, 24).rotation_euler = (0, -.55, 0); cone('chif', .062, .27, (-.15, sg * .20, 1.34), CHI(), (sg * -.35, -.5, 0), v); esfera('orel', (.05, .12, .08), (-.17, sg * .37, 1.22), g2, v, 16).rotation_euler = (sg * .5, 0, 0)
    [cone('esp', .06, .15, (-.20 - .09 * i, 0, 1.40 - .17 * i), LAR_(), (0, -.5 - .35 * i, 0), v) for i in range(3)]; return v
def boca_dentro(q0, q1):
    """the lens stands inside the bin: throat ring with teeth. Mouth plane at y = 0, lens at y < 0 looks to +y"""
    m, d, g = BOC(), DEN(), mat('dr_dentro', '#A02A48', rug=.45, esp=.5); n = 64; A = np.linspace(0, 2 * PI, n, endpoint=False); r = lambda a: (.52 + .02 * math.sin(3 * a), .66 + .02 * math.cos(2 * a)); S_ = []
    for y, k in ((-.12, 1.06), (-.05, 1.0), (.04, 1.0), (.18, 1.10), (.5, 1.35), (1.4, 1.7)): S_.append([(math.cos(a) * r(a)[0] * k, -y, 1.12 + math.sin(a) * r(a)[1] * k) for a in A])
    _loft_('garg', S_, g); V = [(math.cos(a) * r(a)[0] * 1.06, .12, 1.12 + math.sin(a) * r(a)[1] * 1.06) for a in A] + [(math.cos(a) * 5, .12, 1.12 + math.sin(a) * 5) for a in A]; malha('labio', V, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], VDR())
    for a in np.linspace(.35, PI - .35, 7): cone('d', .085, .25, (math.cos(a) * .53, .03, 1.12 + math.sin(a) * .68), d, (0, PI + (PI / 2 - a) * .8, 0), None, 18); cone('d', .080, .20, (math.cos(a) * .53, .03, 1.12 - math.sin(a) * .68), d, (0, -(PI / 2 - a) * .8, 0), None, 18)
    esfera('ling', (.30, .62, .10), (0, -.42, .50), LIN(), None, 28)
from carro3d import _loft as _loft_
# ---------------------------------------------------------------- the park
CREM = lambda: _liso('pq_creme', '#F4DDB6', '#FFF0D2', .8); CORAL = lambda: _liso('pq_coral', '#F0805E', '#FF9E78', .75); TEAL = lambda: mat('pq_teal', '#1FA39A', rug=.45, esp=.5); OURO = lambda: mat('pq_ouro', '#FFC83E', rug=.28, met=.4, esp=.8); JANC = lambda: mat('pq_jan', '#4A3A78', rug=.25, esp=.7); JANQ = lambda: mat('pq_janq', '#FFD890', emi=.55)
def torre(p, r, h, pai=None, cor=None, tel=('#1FA39A', '#FFD65A'), ban='#F0506A', jan=2):
    """round tower with a striped cone roof and a flag"""
    v = vazio('torre', p, pai); m = cor or CREM(); torno('t', [(r * 1.10, 0), (r * 1.06, h * .04), (r, h * .06), (r, h * .80), (r * 1.05, h * .82), (r * 1.22, h * .90), (r * 1.25, h * .92), (r * 1.25, h), (.001, h)], (0, 0, 0), m, n=40, pai=v); [torno('an', [(r * k, z - .03 * r), (r * (k + .04), z), (r * k, z + .03 * r)], (0, 0, 0), CORAL(), n=40, pai=v) for k, z in ((1.0, h * .45), (1.25, h * .96))]
    k = 9; H_ = r * 3.4; P = [(r * 1.42 * (1 - j / k) ** 1.12 + .004, h + H_ * j / k) for j in range(k + 1)]; torno('tel', [(r * 1.2, h - .02)] + P, (0, 0, 0), None, n=40, pai=v, mats=[mat('tel' + c, c, rug=.42, esp=.5) for c in tel], mi=[0] + [j % 2 for j in range(k)]); esfera('bola', r * .11, (0, 0, h + H_), OURO(), v, 14); tubo('ma', [(0, 0, h + H_), (0, 0, h + H_ + r * 1.0)], r * .03, OURO(), 6, v); malha('band', [(0, 0, h + H_ + r * .95), (r * .95, 0, h + H_ + r * .72), (0, 0, h + H_ + r * .48)], [(0, 1, 2)], mat('ban' + ban, ban, rug=.7, emi=.15), pai=v)
    for i in range(jan):
        for a in (-PI / 2, -PI / 2 + 1.25, -PI / 2 - 1.25): z = h * (.28 + .36 * i); w = r * .30; cil('ja', w * .5, .10 * r, (math.cos(a) * r * .99, math.sin(a) * r * .99, z + w * .7), JANC(), (PI / 2, 0, a + PI / 2), 18, pai=v); caixa('jb', (w, .10 * r, w * 1.4), (math.cos(a) * r * .99, math.sin(a) * r * .99, z), JANC(), (0, 0, a + PI / 2), pai=v, bis=0)
    return v
def castelo_p(p, s=1., rot=0., pai=None):
    """candy castle with a gate, own design: cream walls, teal and yellow swirl roofs"""
    v = vazio('cast', p, pai); v.scale = (s,) * 3; v.rotation_euler = (0, 0, rot); m = CREM(); caixa('corpo', (9.0, 5., 5.2), (0, 0, 2.6), m, pai=v, bis=.05); caixa('corpo2', (4.6, 4., 9.), (0, .8, 4.5), m, pai=v, bis=.05); [caixa('am', (.55, .5, .6), (x, -2.4, 5.45), CORAL(), pai=v, bis=.04) for x in np.arange(-4.2, 4.3, 1.05)]; [caixa('am', (.5, .5, .55), (x, -1.1, 9.2), CORAL(), pai=v, bis=.04) for x in np.arange(-2.0, 2.1, 1.)]
    cil('arco', 1.25, .4, (0, -2.48, 2.3), CORAL(), (PI / 2, 0, 0), 40, pai=v); caixa('arb', (2.5, .4, 2.3), (0, -2.48, 1.15), CORAL(), pai=v, bis=0); cil('ar2', .98, .5, (0, -2.50, 2.25), JANC(), (PI / 2, 0, 0), 40, pai=v); caixa('ar3', (1.96, .5, 2.25), (0, -2.50, 1.12), JANC(), pai=v, bis=0); cil('ros', .62, .3, (0, -1.22, 7.2), OURO(), (PI / 2, 0, 0), 32, pai=v); cil('ros2', .48, .34, (0, -1.24, 7.2), mat('pq_vit', '#4AB8F0', emi=.5), (PI / 2, 0, 0), 32, pai=v)
    for x, y, r, h, i in ((-4.4, -2.0, 1.05, 7.2, 0), (4.4, -2.0, 1.05, 7.2, 1), (-2.5, -.8, .72, 11.4, 1), (2.5, -.8, .72, 11.4, 0), (0, 1.4, 1.15, 14.6, 0), (-3.4, 2., .8, 9.8, 1), (3.6, 2., .8, 10.6, 0)): torre((x, y, 0), r, h, v, tel=(('#1FA39A', '#FFD65A'), ('#F0605A', '#FFE9A8'))[i], ban=('#F0506A', '#4AA8E8')[i])
    return v
CORG_ = ('#F0506A', '#FFC83E', '#4AA8E8', '#6ACB6A', '#F08A3A', '#B06AE0')
def roda_g(p, R=7., q0=0, q1=1, s=1., vel=.012, rot=0., pai=None):
    """big wheel with round cabins that stay upright"""
    v = vazio('rgig', p, pai); v.scale = (s,) * 3; v.rotation_euler = (0, 0, rot); br = mat('rg_b', '#FFFFFF', rug=.4); vm = mat('rg_v', '#F0506A', rug=.4, esp=.5); H_ = R + 1.6; w = vazio('eixo', (0, 0, H_), v); n = 12; C_ = lambda r, y: [(r * math.cos(a), y, r * math.sin(a)) for a in np.linspace(0, 2 * PI, 61)]
    for y in (-.55, .55): tubo('aro', C_(R, y), .11, vm, 8, w); tubo('aro2', C_(R * .72, y), .06, br, 6, w); [tubo('raio', [(0, y, 0), (R * math.cos(a), y, R * math.sin(a))], .05, br, 6, w) for a in np.arange(n) * 2 * PI / n]; [tubo('perna', [(sx * R * .52, y * 2.6, -H_), (0, y * 1.5, 0)], .16, mat('rg_a', '#3E7AD8', rug=.4), 10, w if 0 else v).__setattr__('location', (0, 0, H_)) for sx in (-1, 1)]
    cil('cubo', .55, 1.9, (0, 0, 0), OURO(), (PI / 2, 0, 0), 28, pai=w); chaves(w, 'rotation_euler', [(q0 - 2, (0, 0, 0)), (q1 + 2, (0, -vel * (q1 - q0 + 4), 0))])
    for i in range(n):
        g = vazio('gond', (0, 0, 0), v); m = mat('gd' + CORG_[i % 6], CORG_[i % 6], rug=.35, esp=.6); torno('g', [(.001, -1.05), (.40, -1.0), (.62, -.78), (.66, -.45)], (0, 0, 0), m, n=24, pai=g); torno('gt', [(.70, -.02), (.40, .16), (.001, .24)], (0, 0, 0), m, n=24, pai=g); [cil('gp', .03, .5, (math.cos(a) * .6, math.sin(a) * .6, -.22), br, n=6, pai=g) for a in np.arange(4) * PI / 2 + .8]
        a0 = i * 2 * PI / n; chaves(g, 'location', [(q, (R * math.cos(a0 + vel * (q - q0 + 2)), 0, H_ + R * math.sin(a0 + vel * (q - q0 + 2)))) for q in range(q0 - 2, q1 + 6, 4)])
    return v
def toldo(w, p, cores, pai, prof=.9, incl=.42, n=9):
    """striped awning with a scalloped edge"""
    for i in range(n): m = mat('tol' + cores[i % 2], cores[i % 2], rug=.8, emi=.05); x = -w / 2 + w * (i + .5) / n; o = caixa('tol', (w / n, prof, .04), (p[0] + x, p[1] - prof / 2 * math.cos(incl), p[2] - prof / 2 * math.sin(incl)), m, (incl, 0, 0), pai=pai, bis=0); cil('bab', w / n / 2, .04, (p[0] + x, p[1] - prof * math.cos(incl), p[2] - prof * math.sin(incl) - .02), m, (PI / 2, 0, 0), 20, pai=pai)
def loja(p, w=4.2, h=5.4, rot=0., cor='#FFD9A0', cor2='#F0506A', tel='#1FA39A', seed=0, d=3., pai=None):
    """toy-town shop: big warm window, striped awning, upper windows, shaped gable. Front at local y = -d/2"""
    v = vazio('loja', p, pai); v.rotation_euler = (0, 0, rot); m = _liso('lj' + cor, cor, tuple_c(cor, 1.08), .8); b = mat('lj_br', '#FFFDF4', rug=.6); t = mat('ljt' + tel, tel, rug=.5, esp=.4); y = -d / 2; caixa('c', (w, d, h), (0, 0, h / 2), m, pai=v, bis=.03); caixa('rodape', (w + .06, d + .06, .45), (0, 0, .22), t, pai=v, bis=.02)
    caixa('vit', (w * .52, .08, 1.45), (w * .17, y - .01, 1.35), JANQ(), pai=v, bis=0); [caixa('vm', (.09, .16, 1.62), (w * .17 + k * w * .26, y - .05, 1.35), b, pai=v, bis=.015) for k in (-1, 0, 1)]; [caixa('vm', (w * .55, .16, .09), (w * .17, y - .05, z), b, pai=v, bis=.015) for z in (.60, 2.10)]; r = rg(seed); [cil('br', .10 + .05 * r.random(), .3 + .3 * r.random(), (w * .17 + x, y - .055, .80), mat('br%d' % (i % 6), CORG_[i % 6], rug=.6, emi=.2), n=10, pai=v) for i, x in enumerate(np.linspace(-w * .21, w * .21, 6))]
    caixa('pt', (.95, .10, 2.05), (-w * .30, y - .02, 1.05), t, pai=v, bis=.02); caixa('ptj', (.6, .12, .9), (-w * .30, y - .025, 1.5), JANQ(), pai=v, bis=0); caixa('ptm', (1.15, .14, .12), (-w * .30, y - .04, 2.12), b, pai=v, bis=.02); toldo(w * .96, (0, y - .02, 2.72), (cor2, '#FFFDF4'), v); caixa('plc', (w * .74, .12, .52), (0, y - .08, 3.12), t, pai=v, bis=.05); caixa('plo', (w * .74 + .08, .08, .60), (0, y - .05, 3.12), OURO(), pai=v, bis=.05)
    for x in (-w * .27, 0, w * .27): caixa('j2', (.62, .10, .95), (x, y - .02, 4.15), JANC() if (int(x * 10) + seed) % 3 else JANQ(), pai=v, bis=0); [caixa('jm', (.10, .16, 1.10), (x + k * .34, y - .05, 4.15), b, pai=v, bis=.015) for k in (-1, 1)]; [caixa('jm', (.80, .18, .10), (x, y - .06, z), b, pai=v, bis=.015) for z in (3.64, 4.68)]; caixa('jt', (.04, .14, .95), (x, y - .04, 4.15), b, pai=v, bis=0); almof('flo', (.70, .20, .16), (x, y - .20, 3.56), mat('flv', '#4E9A4A', rug=.9), .05, pai=v); [esfera('fl', .055, (x + dx, y - .27, 3.66), mat('fl%d' % (seed % 3), ('#FF6A8A', '#FFD23E', '#FFFFFF')[seed % 3], rug=.7), v, 10) for dx in (-.26, -.09, .09, .26)]
    caixa('cor', (w + .28, d + .2, .20), (0, -.02, h), b, pai=v, bis=.04)
    if seed % 3 == 0: [caixa('dg', (w * (1 - .26 * i), .5, .42), (0, y + .25, h + .30 + .42 * i), m if i % 2 == 0 else b, pai=v, bis=.03) for i in range(3)]; esfera('bo', .16, (0, y + .25, h + 1.50), OURO(), v, 16)
    elif seed % 3 == 1: a = np.linspace(0, PI, 24); malha('ga', [(math.cos(t_) * w * .42, y + .05, h + .1 + math.sin(t_) * 1.3) for t_ in a] + [(math.cos(t_) * w * .42, y + .5, h + .1 + math.sin(t_) * 1.3) for t_ in a], [tuple(range(24)), tuple(range(47, 23, -1))] + [(i + 1, i, 24 + i, 25 + i) for i in range(23)], m, pai=v); cil('rel', .36, .1, (0, y + .02, h + .72), b, (PI / 2, 0, 0), 28, pai=v); [caixa('po', (.035, .04, l_), (math.sin(g) * l_ / 2, y - .05, h + .72 + math.cos(g) * l_ / 2), PRT(), (0, g, 0), pai=v, bis=0) for l_, g in ((.26, .5), (.18, -1.2))]
    else: X, Y = w / 2 + .15, d / 2 + .1; H_ = w * .48; q = malha('te', [(-X, -Y, h), (0, -Y, h + H_), (X, -Y, h), (-X, Y, h), (0, Y, h + H_), (X, Y, h)], [(0, 1, 4, 3), (1, 2, 5, 4)], t, pai=v); z_ = q.modifiers.new('s', 'SOLIDIFY'); z_.thickness = .14; malha('em', [(-w / 2, y - .01, h), (w / 2, y - .01, h), (0, y - .01, h + H_ * .92)], [(0, 1, 2)], m, pai=v); cil('jr', .30, .12, (0, y - .02, h + H_ * .36), JANQ(), (PI / 2, 0, 0), 24, pai=v)
    return v
def tuple_c(h, k): h = h.lstrip('#'); return '#%02X%02X%02X' % tuple(int(min(255, int(h[i:i + 2], 16) * k)) for i in (0, 2, 4))
LOJAS = (('#FFD9A0', '#F0506A', '#1FA39A'), ('#BFE4F0', '#FFB03E', '#E8604A'), ('#FFC4BE', '#4AA8E8', '#7A5AC8'), ('#D6EFC0', '#F0506A', '#E89A2E'), ('#E6D2F6', '#2FA88A', '#D84A7A'), ('#FFE9A8', '#7A5AC8', '#3E8AD8'))
def poste_p(p, pai=None):
    v = vazio('pst', p, pai); m = mat('pst', '#1E6A72', rug=.4, esp=.5); torno('po', [(.18, 0), (.18, .12), (.10, .28), (.06, .5), (.05, 2.6), (.09, 2.66), (.05, 2.72)], (0, 0, 0), m, n=18, pai=v); tubo('br', [(-.42, 0, 2.62), (-.30, 0, 2.78), (0, 0, 2.70), (.30, 0, 2.78), (.42, 0, 2.62)], .03, m, 8, v)
    for x, z in ((-.42, 2.46), (.42, 2.46), (0, 2.94)): esfera('gl', .16, (x, 0, z), mat('pst_l', '#FFF4CC', rug=.2, emi=.7), v, 18); torno('gt', [(.12, .10), (.05, .17), (.001, .22)], (x, 0, z), m, n=16, pai=v)
    return v
def canteiro(p, w=1.6, d=.7, seed=0, pai=None):
    """flower box"""
    v = vazio('cant', p, pai); caixa('cx', (w, d, .36), (0, 0, .18), CORAL(), pai=v, bis=.05); caixa('bd', (w + .10, d + .10, .08), (0, 0, .36), CREM(), pai=v, bis=.03); r = rg(seed); n = int(w * 26); X = np.c_[r.uniform(-w / 2 + .1, w / 2 - .1, n), r.uniform(-d / 2 + .1, d / 2 - .1, n), np.full(n, .38)]; o = pedras('fo', X, r.uniform(.08, .15, n), seed, 1, pal=['#3E8A3E', '#5AA84E', '#2E7038'], irr=(.4, .2)); o.parent = v; k = int(w * 18); X = np.c_[r.uniform(-w / 2 + .1, w / 2 - .1, k), r.uniform(-d / 2 + .08, d / 2 - .1, k), r.uniform(.46, .60, k)]; o = pedras('fl', X, r.uniform(.045, .075, k), seed + 1, 2, pal=['#FF6A8A', '#FFD23E', '#FFFFFF', '#FF8A3E', '#C87AE8'], irr=(.1, .05), ach=(.8, 1.)); o.parent = v; return v
def topiaria(p, s=1., pai=None):
    v = vazio('topi', p, pai); v.scale = (s,) * 3; m = _liso('topi', '#3A7E3A', '#5AA04A', .95); torno('vaso', [(.001, 0), (.24, 0), (.32, .38), (.36, .40), (.36, .46), (.28, .46), (.001, .42)], (0, 0, 0), CORAL(), n=28, pai=v); cil('tr', .05, .5, (0, 0, .65), mat('tr_t', '#7A4E30', rug=.9), n=10, pai=v); [esfera('b', r_, (0, 0, z), m, v, 24) for r_, z in ((.42, 1.12), (.31, 1.70), (.20, 2.14))]; return v
def balao_m(p, q0, q1, n=9, seed=2):
    """bunch of balloons on one string"""
    r = rg(seed); [bexiga((p[0] + r.normal(0, .30), p[1] + r.normal(0, .22), p[2] + r.uniform(-.35, .45)), CORG_[i % 6], None, 1.35, q0, q1, i) for i in range(n)]
def montanha(y=62., pai=None):
    """roller coaster far away"""
    X = np.linspace(-46, 46, 120); Z = 9 + 6.5 * np.sin(X * .16 + .6) + 2.5 * np.sin(X * .37); vm, br = mat('mr_v', '#F0503E', rug=.4), mat('mr_b', '#FFFFFF', rug=.5); [tubo('tr', [(x, y + d, z) for x, z in zip(X, Z)], .13, vm, 6, pai) for d in (-.55, .55)]; [tubo('dorm', [(x, y - .7, z - .15), (x, y + .7, z - .15)], .07, br, 5, pai) for x, z in zip(X[::2], Z[::2])]; [tubo('es', [(x, y, 0), (x, y, z - .2)], .12, br, 6, pai) for x, z in zip(X[::6], Z[::6])]
def praca(q0, q1, giro=20, cast=(-3.0, 40), roda=(13., 44.), lojas=True, fundo=True, chao_=True, lad=6.2, y0=5., n=5, baloes=((2.6, 7.5, 3.0),)):
    """the park's main street along +y: shops on both sides, castle and big wheel at the end"""
    ceu(giro, .72, '#C8A890')
    if chao_: PA.chao('paver', .32, '#FFD9BC', 300, ('#CFE2F2', 90, 700, .7), 1.25); [cil('med', r_, .012, (0, 9., .004 + .003 * i), mat('med%d' % i, c, rug=.8), n=60) for i, (r_, c) in enumerate(((2.3, '#F0805E'), (2.05, '#FFE9B8'), (1.2, '#1FA39A'), (.95, '#FFD65A')))]
    if lojas:
        for i in range(n):
            for s in (-1, 1): c = LOJAS[(i * 2 + (s > 0)) % 6]; loja((s * (lad + 1.5), y0 + i * 4.45, 0), 4.35, 5.2 + .5 * ((i * 2 + (s > 0)) % 3), -s * PI / 2, *c, seed=i * 2 + (s > 0))
        for i in range(n - 1): [poste_p((s * (lad - 1.3), y0 + 2.2 + i * 6.2, 0)) for s in (-1, 1)]; PA.bandeiras((-lad, y0 + 1.5 + i * 5.2, 5.0), (lad, y0 + 1.5 + i * 5.2, 5.0), 17, ('#F0506A', '#FFC83E', '#4AA8E8'))
        [topiaria((s * (lad - 1.1), y0 + .4 + i * 6.2, 0), .9) for s in (-1, 1) for i in range(3)]
    if fundo: castelo_p((cast[0], cast[1], 0), 1.5); roda_g((roda[0], roda[1], 0), 8.5, q0, q1); montanha(); mata(75, 180, 0, 5, .2, 2.95, c=(0, 0)); longe(-3)
    [balao_m(b, q0, q1, seed=i + 2) for i, b in enumerate(baloes)]
def tijolo_m(): m = mtex_('pq_tij', 'tijolo', (.42, .42), alt='tijolo', fb=.45, rug=.9, tinta='#E8B4A8', cor_mul=1.20); m['ref'] = 1; return m      # 'ref' = no tint per object, or the door shows
def plano_uv(nome, x0, x1, z0, z1, y, m, pai=None, esp=0., o=(0, 0)):
    """flat wall piece whose texture follows its position (seams vanish)"""
    V = [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)]; uv = [(x + o[0], z + o[1]) for x, _, z in V]; F_ = [(0, 1, 2, 3)]
    if esp: V += [(x, y + esp, z) for x, _, z in V]; F_ += [(7, 6, 5, 4), (4, 5, 1, 0), (5, 6, 2, 1), (6, 7, 3, 2), (7, 4, 0, 3)]; uv += [(a[0] + o[0], a[2] + o[1]) for f in F_[1:] for a in [V[i] for i in f]]
    return malha(nome, V, F_, m, uv, pai=pai)
def muro_s(abre=None, q0=0, q1=1, y=MURO_Y, x0=-5., x1=5., h=4.3, enfeite=True, verde=True, luz_=True):
    """brick wall between two shops with a door nobody can see: abre(q) 0..1 swings it inwards (+y)"""
    m = tijolo_m(); w, hp = PORTA; a = w / 2; plano_uv('mu', x0, -a, 0, h, y, m, None, .25); plano_uv('mu', a, x1, 0, h, y, m, None, .25); plano_uv('mu', -a, a, hp, h, y, m, None, .25); d = vazio('porta', (-a, y, 0)); plano_uv('pt', .012, w - .012, .012, hp - .012, 0, m, d, .09, (-a, 0)); caixa('ptf', (w - .05, .04, hp - .05), (a, .11, hp / 2), mat('ptf', '#2F6E5E', rug=.5), pai=d, bis=0); caixa('barra', (.8, .06, .08), (a, .17, 1.02), INOX(), pai=d, bis=.02)
    if abre: chaves(d, 'rotation_euler', [(q, (0, 0, abre(q) * 1.75)) for q in range(q0 - 2, q1 + 3)])
    caixa('topo', (x1 - x0, .5, .16), ((x0 + x1) / 2, y + .1, h), CREM(), bis=.04); caixa('topo2', (x1 - x0, .36, .10), ((x0 + x1) / 2, y + .08, h - .14), CORAL(), bis=.03)
    if enfeite: [caixa('pil', (.42, .42, h + .1), (x, y + .02, h / 2), CREM(), bis=.04) for x in (x0 + .2, x1 - .2, -2.45, 2.45)]; [esfera('pb', .24, (x, y + .02, h + .32), OURO(), None, 20) for x in (-2.45, 2.45)]; [canteiro((s * 3.7, y - .55, 0), 1.8, .7, 4 + s) for s in (-1, 1)]; [canteiro((s * 1.62, y - .42, 0), 1.0, .5, 8 + s) for s in (-1, 1)]; [poste_p((s * 2.45, y - .75, 0)) for s in (-1, 1)]
    if verde: r = rg(5); [pedras('hera', np.c_[r.normal(s * 3.4, .75, 170), np.full(170, y - .03) - r.uniform(0, .10, 170), h - .25 - np.abs(r.normal(0, .62, 170))], r.uniform(.07, .15, 170), 9 + s, 1, pal=['#3E8A3E', '#5AA84E', '#2E7038', '#78BC5C'], irr=(.4, .2)) for s in (-1, 1)]
    # passage behind the door
    [caixa('pas', (.15, 4., 2.6), (s * (a + .20), y + 2.25, 1.3), CONC(), bis=0) for s in (-1, 1)]; caixa('pasf', (1.7, 4., .1), (0, y + 2.25, 2.55), CONC2(), bis=0); caixa('pasb', (1.7, .1, 2.6), (0, y + 4.2, 1.3), CONC2(), bis=0); caixa('pasc', (1.6, 4., .04), (0, y + 2.25, .0), CONC2(), bis=0)
    if luz_: cil('lpv', .12, .10, (0, y + 2.6, 2.42), mat('lpv', '#8AFFC0', emi=5.), n=20); luz((0, y + 2.2, 2.0), 26, '#7AF0B8', .3)
    return d
# ---------------------------------------------------------------- the street under the park
FXT = (('#7A4AC8', '#9A6AE0'), ('#1F9A92', '#38BDB0'), ('#E8702E', '#FF9450'), ('#D83E5A', '#F0607A'))
def faixa_c(i): return _liso('fxt%d' % (i % 4), *FXT[i % 4], .55)
PARE = lambda: _liso('tu_par', '#D8D2C8', '#EDE8DE', .8); PISO = lambda: _liso('tu_piso', '#7E8494', '#9AA0AE', .42); TETO = lambda: _liso('tu_teto', '#5E6478', '#727890', .9)
def lampada_t(p, comp=1.5, ao_y=True, w=46, pai=None):
    v = vazio('lamt', p, pai); d = (.16, comp, .05) if ao_y else (comp, .16, .05); caixa('lt0', tuple(np.array(d) + [.06, .06, .04]), (0, 0, .05), INOX2(), pai=v, bis=.01); caixa('lt', d, (0, 0, 0), mat('lt_e', '#FFF8E4', emi=7.), pai=v, bis=.01); o = luz((0, 0, -.35), w, '#FFF0D6', .5); o.parent = v
def cano_l(pts, r=CANO[2], m=None, pai=None, passo=1.6, nome='cano'):
    """steel trash pipe with flanges and bolts along a straight or bent path"""
    m = m or INOX(); tubo(nome, pts, r, m, 24, pai); P = np.array(pts, float); a2 = mat('cn_an', '#5E6A80', rug=.4, met=.4, esp=.6)
    for a, b in zip(P, P[1:]):
        L = np.linalg.norm(b - a); u = (b - a) / L; rot = Vector(u).to_track_quat('Z', 'Y').to_euler()
        for k in np.arange(passo / 2, L, passo): c = a + u * k; torno('fl', [(r, -.05), (r * 1.18, -.05), (r * 1.18, .05), (r, .05)], tuple(c), a2, tuple(rot), 30, pai)
def canos_t(y0, y1, pai=None):
    """small coloured pipes and cable tray on the ceiling"""
    for x, z, r, c in ((-2.45, 3.12, .085, '#E03A2E'), (-2.20, 3.14, .07, '#3E7AD8'), (-1.98, 3.12, .06, '#F2B42A'), (.55, 3.22, .05, '#3EA07A'), (.70, 3.22, .05, '#C8CED8')): tubo('cn', [(x, y0, z), (x, y1, z)], r, mat('cn' + c, c, rug=.35, esp=.6), 14, pai); [torno('cb', [(r, -.03), (r * 1.25, -.03), (r * 1.25, .03), (r, .03)], (x, y, z), INOX2(), (PI / 2, 0, 0), 16, pai) for y in np.arange(y0 + .7, y1, 2.4)]
def porta_t(p, rot=0., cor='#3E7AD8', pai=None):
    v = vazio('ptt', p, pai); v.rotation_euler = (0, 0, rot); caixa('b', (1.16, .10, 2.2), (0, 0, 1.1), INOX2(), pai=v, bis=.02); caixa('p', (.98, .12, 2.08), (0, -.01, 1.04), mat('ptt' + cor, cor, rug=.45, esp=.5), pai=v, bis=.01); cil('jn', .17, .14, (0, -.01, 1.55), JANQ(), (PI / 2, 0, 0), 24, pai=v); torno('jr', [(.17, -.02), (.21, -.02), (.21, .02), (.17, .02)], (0, -.085, 1.55), INOX(), (PI / 2, 0, 0), 24, v); caixa('br', (.7, .06, .07), (0, -.10, .98), INOX(), pai=v, bis=.02); return v
def cartaz(p, w, h, cor, cor2, rot=0., pai=None, k=0):
    v = vazio('ctz', p, pai); v.rotation_euler = (0, 0, rot); caixa('m', (w + .10, .04, h + .10), (0, 0, 0), INOX2(), pai=v, bis=.01); caixa('t', (w, .05, h), (0, -.005, 0), mat('ct' + cor, cor, rug=.8), pai=v, bis=0); m = mat('ct' + cor2, cor2, rug=.8); (cil('c', w * .28, .06, (0, -.006, h * .12), m, (PI / 2, 0, 0), 24, pai=v), caixa('l', (w * .7, .06, h * .10), (0, -.006, -h * .30), m, pai=v, bis=0)) if k % 2 == 0 else [caixa('l', (w * (.75 - .15 * (i % 2)), .06, h * .09), (0, -.006, h * (.30 - .2 * i)), m, pai=v, bis=0) for i in range(4)]; return v
def arara(p, rot=0., n=11, seed=0, pai=None):
    """rolling rack full of costumes"""
    v = vazio('arara', p, pai); v.rotation_euler = (0, 0, rot); i_ = INOX(); [tubo('a', [(s * .95, 0, .10), (s * .95, 0, 1.75)], .025, i_, 8, v) for s in (-1, 1)]; tubo('a', [(-.95, 0, 1.75), (.95, 0, 1.75)], .025, i_, 8, v); [tubo('a', [(s * .95, -.30, .10), (s * .95, .30, .10)], .025, i_, 8, v) for s in (-1, 1)]; [esfera('ro', .05, (s * .95, d, .05), PRT(), v, 10) for s in (-1, 1) for d in (-.3, .3)]; r = rg(seed + 3)
    for k in range(n): c = ('#F0506A', '#FFC83E', '#3E8AE0', '#8A5AD0', '#3EB07A', '#FFFFFF', '#F08A3A', '#E87AB8')[(k * 3 + seed) % 8]; x = -.82 + 1.64 * k / (n - 1); h = r.uniform(.85, 1.25); w = r.uniform(.22, .30); m = mat('fan' + c, c, rug=.85); malha('f', [(x + e, sy * w_, z) for e in (-.05, .05) for sy, w_, z in ((-1, .05, 1.66), (1, .05, 1.66), (1, w, 1.52), (1, w * (1.0 if k % 2 else 1.35), 1.66 - h), (-1, w * (1.0 if k % 2 else 1.35), 1.66 - h), (-1, w, 1.52))], [(0, 1, 2, 3, 4, 5), (11, 10, 9, 8, 7, 6)] + [(j, 6 + j, 6 + (j + 1) % 6, (j + 1) % 6) for j in range(6)], m, pai=v); tubo('ga', [(x, 0, 1.66), (x, 0, 1.76)], .008, i_, 5, v)
    return v
def tunel(q0, q1, y0=-5., y1=46., coisas=True, lamp=(-2, 1.5, 5.5, 10, 15, 21, 28), cano_=True, dir_=True, esq=True):
    """the tunnel street along +y: colour-coded walls, pipes, doors, racks. Half width TX, height TH"""
    mundo('ceu4_noite', amb='#B4AECC', forca=.72, rot=0, chao='#9A94A4'); caixa('piso', (TX * 2, y1 - y0, .1), (0, (y0 + y1) / 2, -.05), PISO(), bis=0); caixa('teto', (TX * 2, y1 - y0, .1), (0, (y0 + y1) / 2, TH + .05), TETO(), bis=0); caixa('fim', (TX * 2, .2, TH), (0, y1, TH / 2), faixa_c(3), bis=0)
    for s, on in ((-1, esq), (1, dir_)):
        if on: caixa('par', (.2, y1 - y0, TH), (s * (TX + .1), (y0 + y1) / 2, TH / 2), PARE(), bis=0); [caixa('fx', (.03, 9.8, 1.15), (s * (TX - .005), y0 + 5 + 10 * i, 1.0), faixa_c(i + (s > 0)), bis=0) for i in range(int((y1 - y0) / 10) + 1) if y0 + 10 * i < y1]; caixa('rod', (.06, y1 - y0, .16), (s * (TX - .02), (y0 + y1) / 2, .08), PRE(), bis=0); [caixa('nerv', (.16, .34, TH), (s * (TX - .06), y, TH / 2), CAL(), bis=.02) for y in np.arange(y0 + 1.5, y1, 6.)]
    [caixa('viga', (TX * 2, .34, .26), (0, y, TH - .12), CAL(), bis=.02) for y in np.arange(y0 + 1.5, y1, 6.)]; [caixa('lin', (.10, 1.5, .006), (0, y, .003), AMAE(), bis=0) for y in np.arange(y0 + 1, y1, 2.6)]; [caixa('ln2', (.07, y1 - y0, .006), (s * 2.35, (y0 + y1) / 2, .003), mat('ln_b', '#F4F0E6', rug=.7), bis=0) for s in (-1, 1)]; canos_t(y0, y1); [lampada_t((-.75, y, 3.30), w=110) for y in lamp]
    if cano_: cano_l([(CANO[0], y0, CANO[1]), (CANO[0], y1, CANO[1])])
    if coisas:
        for i, y in enumerate(np.arange(y0 + 4, y1 - 3, 4.6)):
            for s in (-1, 1):
                k = i * 2 + (s > 0)
                if k % 4 == 0: porta_t((s * (TX - .03), y, 0), -s * PI / 2 if s > 0 else PI / 2, ('#3E7AD8', '#E8A02E', '#3EA07A', '#C84A6A')[(k // 4) % 4])
                elif k % 4 == 1: cartaz((s * (TX - .04), y, 1.95), .95, 1.25, ('#FFE08A', '#8AD4F0', '#FFB0C0')[k % 3], ('#E8433E', '#5A3AA8', '#1F7A6A')[k % 3], -s * PI / 2 if s > 0 else PI / 2, None, k)
                elif k % 4 == 2: arara((s * (TX - .55), y, 0), PI / 2, seed=k)
                else: [caixa('cxp', (.62, .62, .5), (s * (TX - .45), y + dy, .25 + dz), mat('cxp%d' % j, ('#C89A5E', '#D8AE74', '#B8864A')[j], rug=.9), (0, 0, dy * .3), bis=.015) for j, (dy, dz) in enumerate(((-.35, 0), (.38, 0), (0, .5)))]
def corredor(q0, q1, cor=0, x0=-9., x1=9., yf=2.3, cano_y=1.55, cano_z=2.95, lamp=(-5., -1.6, 1.8, 5.), w=84, coisas=True, forca=.68, cano_=True):
    """the same street seen from the side: back wall at y = yf, pipes run along x"""
    mundo('ceu4_noite', amb='#A8A2C8', forca=forca, rot=0, chao='#8A8494'); L, c = x1 - x0, (x0 + x1) / 2; caixa('piso', (L, 9., .1), (c, yf - 4.5, -.05), PISO(), bis=0); caixa('teto', (L, 4.2, .1), (c, yf - 2.1, TH + .05), TETO(), bis=0).visible_shadow = False; caixa('par', (L, .2, TH), (c, yf + .1, TH / 2), PARE(), bis=0); caixa('rod', (L, .06, .16), (c, yf - .02, .08), PRE(), bis=0); n = int(L / 6) + 1
    [caixa('fx', (5.9, .03, 1.15), (x0 + 3 + 6 * i, yf - .005, 1.0), faixa_c(i + cor), bis=0) for i in range(n)]; [caixa('nerv', (.34, .16, TH), (x0 + 6 * i, yf - .06, TH / 2), CAL(), bis=.02) for i in range(n + 1)]; [caixa('ln2', (L, .07, .006), (c, y, .003), mat('ln_b', '#F4F0E6', rug=.7), bis=0) for y in (yf - .75,)]; [caixa('lin', (1.5, .10, .006), (x, yf - 3.1, .003), AMAE(), bis=0) for x in np.arange(x0 + 1, x1, 2.6)]
    v = vazio('cvx'); v.rotation_euler = (0, 0, -PI / 2); v.location = (0, yf - .10 - 2.5, 0) if 0 else (0, 0, 0)
    for y, z, r, k in ((yf - .16, 3.14, .085, '#E03A2E'), (yf - .40, 3.16, .07, '#3E7AD8'), (yf - .60, 3.14, .06, '#F2B42A')): tubo('cn', [(x0, y, z), (x1, y, z)], r, mat('cn' + k, k, rug=.35, esp=.6), 14); [torno('cb', [(r, -.03), (r * 1.25, -.03), (r * 1.25, .03), (r, .03)], (x, y, z), INOX2(), (0, PI / 2, 0), 16) for x in np.arange(x0 + .7, x1, 2.4)]
    if cano_: cano_l([(x0, cano_y - .15, cano_z), (x1, cano_y - .15, cano_z)])
    [lampada_t((x, yf - 2.2, 3.35), ao_y=False, w=w) for x in lamp]; luz((c, yf - 6.5, 2.6), 60, '#FFE6CC', 1.)
def carrinho_g(p=(0, 0, 0), rot=0., s=1., cor='#FF8AB8', pai=None):
    """golf cart with a striped roof. x = front, seats in parque_medidas.CART. Returns root, wheels"""
    v = vazio('golf', p, pai); v.rotation_euler = (0, 0, rot); v.scale = (s,) * 3; m = mat('gc' + cor, cor, rug=.25, esp=.7); m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = .5; cr = INOX(); b = mat('gc_b', '#FFF6EA', rug=.5); pr = PRT()
    caixa('chassi', (2.75, 1.10, .16), (-.12, 0, .32), PRE(), pai=v, bis=.04); caixa('assoa', (.95, 1.16, .06), (.75, 0, .40), INOX2(), pai=v, bis=.02)
    _loft_('nariz', [[(x, y, z) for y, z in ((-.58, .28), (.58, .28), (.56, a), (.40, a + .06), (-.40, a + .06), (-.56, a))] for x, a in ((1.02, .98), (1.22, .92), (1.40, .74), (1.50, .50), (1.52, .30))], m, v); malha('nf', [(1.52, -.58, .28), (1.52, .58, .28), (1.52, .56, .5), (1.52, -.56, .5)], [(0, 1, 2, 3)], m, pai=v); caixa('pain', (.08, 1.12, .60), (1.02, 0, .72), b, pai=v, bis=.03)
    for sg in (-1, 1): cil('far', .11, .06, (1.47, sg * .38, .62), mat('gc_f', '#FFF6D0', emi=2.2), (0, PI / 2 - .3, 0), 24, pai=v); torno('far2', [(.11, -.03), (.135, -.03), (.135, .04), (.11, .04)], (1.46, sg * .38, .62), cr, (0, PI / 2 - .3, 0), 24, v)
    for x in (.05, -.88): caixa('cxb', (.62, 1.12, .30), (x + .02, 0, .52 - .06), m, pai=v, bis=.05); almof('ass', (.62, 1.10, .16), (x + .03, 0, .64), b, .06, pai=v); almof('enc', (.14, 1.10, .52), (x - .30, 0, .98), b, .06, (0, -.14, 0), v); tubo('ap', [(x + .22, -.58, .74), (x + .10, -.60, .90), (x - .26, -.58, .90)], .022, cr, 8, v); tubo('ap', [(x + .22, .58, .74), (x + .10, .60, .90), (x - .26, .58, .90)], .022, cr, 8, v)
    [tubo('col', [(1.08, sg * .54, .95), (.86, sg * .54, 1.98)], .026, cr, 8, v) for sg in (-1, 1)]; [tubo('col', [(-1.28, sg * .54, .55), (-1.18, sg * .54, 1.98)], .026, cr, 8, v) for sg in (-1, 1)]; n = 9
    for i in range(n): caixa('teto', (2.42 / n, 1.30, .07), (-1.36 + 2.42 * (i + .5) / n, 0, 2.02), m if i % 2 == 0 else b, pai=v, bis=0); [cil('fr', 2.42 / n / 2, .03, (-1.36 + 2.42 * (i + .5) / n, sg * .65, 1.985), m if i % 2 == 0 else b, (PI / 2, 0, 0), 18, pai=v) for sg in (-1, 1)]
    tubo('vol', [(.98, -.30, .95), (.72, -.30, 1.10)], .022, cr, 8, v); torno('volt', [(.155, -.018), (.185, 0), (.155, .018), (.145, 0), (.155, -.018)], (.71, -.30, 1.11), pr, (0, -1.05, 0), 32, v); R = [roda_c((x, sg * .56, .25), v, .25) for x in (1.02, -.98) for sg in (-1, 1)]; [caixa('pl', (.05, .5, .16), (-1.52, 0, .5), b, pai=v, bis=.01)]; return v, R
def saco3(p=(0, 0, 0), s=1., pai=None, seed=0, cor='#2A2834'):
    """shiny black trash bag with a knot, .8 wide"""
    v = vazio('saco', p, pai); v.scale = (s,) * 3; k = 'saco_m' + cor
    if k in bpy.data.materials: m = bpy.data.materials[k]
    else: z = No(k); n = z.ru(z.tc.outputs['Object'], (5., 5., 3.), 5, .65, .6); z.relevo(n, .9, .06); m = z.fim(z.mi(z.fx(n, .35, .7), cor, tuple_c(cor, 1.7)), .22, .8)
    r = rg(seed); n = 44; P = [(.001, -.02), (.26, 0), (.38, .10), (.42, .26), (.38, .42), (.27, .56), (.13, .66), (.055, .71), (.06, .74), (.13, .84), (.10, .85)]; a = np.linspace(0, 2 * PI, n, endpoint=False); f = 1 + .045 * np.sin(a * 5 + seed) + .03 * np.sin(a * 9 + 2 * seed); V = np.concatenate([np.c_[R_ * np.cos(a) * (f if R_ > .1 else 1), R_ * np.sin(a) * (f if R_ > .1 else 1), np.full(n, z_) + (.03 * np.sin(a * 7) if z_ > .8 else .0 * a)] for R_, z_ in P]); I = np.arange(len(P) * n).reshape(-1, n); J = np.roll(I, -1, 1); malha('sc', V, np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4), m, liso=True, pai=v); torno('no', [(.06, .69), (.085, .715), (.06, .745)], (0, 0, 0), mat('sc_fita', '#F2B42A', rug=.4), n=20, pai=v); return v
def lixo(p, n, rx, ry, h, seed=3, pai=None):
    """heap of trash bags, boxes, cups and bottles"""
    r = rg(seed)
    for i in range(n): a = r.uniform(0, 2 * PI); d = math.sqrt(r.random()); z = h * (1 - d) * r.uniform(.4, 1.); o = saco3((p[0] + rx * d * math.cos(a), p[1] + ry * d * math.sin(a), p[2] + z), r.uniform(.8, 1.15), pai, i % 5, ('#2A2834', '#3A4A7A', '#4A3A5A', '#2A2834')[i % 4]); o.rotation_euler = (r.uniform(-.5, .5), r.uniform(-.5, .5), r.uniform(0, 6))
    for i in range(n * 2): a = r.uniform(0, 2 * PI); d = math.sqrt(r.random()); z = h * (1 - d) + r.uniform(.25, .55); q = (p[0] + rx * d * math.cos(a), p[1] + ry * d * math.sin(a), p[2] + z); k = i % 3; o = cil('cp', .07, .20, q, mat('cp%d' % (i % 4), ('#F0506A', '#FFFFFF', '#4AA8E8', '#FFC83E')[i % 4], rug=.5), n=16, r2=.09, pai=pai) if k == 0 else caixa('cx', (.32, .26, .12), q, mat('cx%d' % (i % 3), ('#D8AE74', '#F4E6C8', '#E8604A')[i % 3], rug=.9), pai=pai, bis=.01) if k == 1 else caixa('pp', (.26, .20, .01), q, mat('pp', '#FFFDF4', rug=.9), pai=pai, bis=0); o.rotation_euler = tuple(r.uniform(-1.2, 1.2, 3))
def prensa_l(q0, q1, desce=None, monte=True, cano_=True, forca=.9, frente=False):
    """crusher hall: steel pit, trash heap, striped plate on two pistons, pipe mouth on the left. desce(q) = height of the plate's lower face"""
    mundo('ceu4_noite', amb='#9A8EC0', forca=forca, rot=0, chao='#8A6A6A'); fv = ferro_velho('pr_fer', '#8A90AA', '#B4BCD2', '#C87A4E'); az = mat('pr_az', '#4A8AC8', rug=.45, met=.2, esp=.5); caixa('piso', (14, 14, .1), (0, 0, -.05), fv, bis=0); caixa('fun', (14, .3, 9), (0, 3.4, 4.5), CONC(), bis=0); caixa('tetop', (14, 16, .3), (0, 0, 7.6), CONC2(), bis=0); [caixa('lat', (.3, 9, 9), (s * 5.6, 0, 4.5), CONC2(), bis=0) for s in (-1, 1)]; [caixa('chp', (2.0, .10, 2.3), (x, 3.20, 1.2), fv, bis=.03) for x in np.arange(-4.2, 4.3, 2.1)]; [esfera('reb', .04, (x + dx, 3.13, z), INOX2(), None, 10) for x in np.arange(-4.2, 4.3, 2.1) for dx in (-.9, .9) for z in (.25, 1.2, 2.15)]
    caixa('fxp', (11, .12, .34), (0, 3.18, 2.58), listrado(esc=2.6), bis=0); [caixa('col', (.5, .5, 9), (s * 2.75, 2.2, 4.5), az, bis=.05) for s in (-1, 1)]; [caixa('col', (.5, .5, 9), (s * 2.75, -.9, 4.5), az, bis=.05) for s in (-1, 1)] if frente else None
    v = vazio('placa'); caixa('pl', (4.7, 3.4, .55), (0, .5, .30), fv, pai=v, bis=.05); caixa('pls', (4.76, 3.46, .30), (0, .5, .30), listrado(esc=2.6), pai=v, bis=0); caixa('plb', (4.6, 3.3, .06), (0, .5, .0), INOX2(), pai=v, bis=.02); [caixa('dt', (.22, 3.2, .16), (x, .5, -.08), fv, pai=v, bis=.03) for x in np.arange(-2.0, 2.1, .5)]; caixa('viga', (4.2, .9, .5), (0, .5, .80), az, pai=v, bis=.05)
    for s in (-1, 1): cil('pist', .20, 9, (s * 1.3, .5, 5.4), mat('pr_cr', '#D8E0EC', rug=.12, met=.7, esp=.9), n=28, pai=v); cil('cam', .34, 4.5, (s * 1.3, .5, 8.1), az, n=30)
    if desce: chaves(v, 'location', [(q, (0, 0, desce(q))) for q in range(q0 - 2, q1 + 3)])
    if monte: lixo((0, .6, 0), 15, 1.9, 1.2, .75)
    if cano_: cano_l([(-7., 1.0, 4.6), (-3.9, 1.0, 4.6), (-3.2, .95, 4.3), (-2.85, .9, 3.75)], .42); torno('bocal', [(.42, -.12), (.52, -.12), (.52, .10), (.42, .10), (.40, .0)], (-2.85, .9, 3.75), AMAE(), (0, PI - .55, 0), 36)
    for x, w in ((-2.0, 170), (2.2, 170)): cil('hl', .28, .22, (x, -1.5, 6.4), PRE(), n=24, r2=.16); luz((x, -2.4, 4.6), w, '#FFDCB0', .6)
    for s in (-1, 1): cil('gir', .13, .18, (s * 2.75, 1.86, 3.1), mat('gir', '#FF7A1E', emi=4.), n=20); luz((s * 2.6, 1.3, 3.1), 26, '#FF8A3A', .2)
    luz((0, -4.4, 1.6), 130, '#E8E0FF', 1.); return v
# ---------------------------------------------------------------- the park cut open
def terra_corte(q0, q1, larg=60., z0=0., z1=-6., agua=-1.0, prof=30.):
    """meadow cut open: grass, sand, ground water right below. Cut face y = 0"""
    r = np.linspace(-larg / 2, larg / 2, 160); f = lambda k, a=.05: k + a * np.sin(r * 1.3 + k) + a * .6 * np.sin(r * 3.1)
    def faixa(nome, a, b, m, y): n = len(r); V = [(x, y, z) for x, z in zip(r, a)] + [(x, y, z) for x, z in zip(r, b)] + [(x, y + prof, z) for x, z in zip(r, a)]; malha(nome, V, [(i + n, i + 1 + n, i + 1, i) for i in range(n - 1)] + [(i, i + 1, 2 * n + i + 1, 2 * n + i) for i in range(n - 1)], m)
    faixa('areia', f(z0 - .10), f(agua, .03), camada('ar_c', ('#D8B07A', '#E8C894', '#F6E0B4')), 0.); s = No('ag_c'); n = s.ru(s.tc.outputs['Object'], (.5, .5, 1.6), 4); m = s.fim(s.mi(s.fx(n, .35, .65), '#2A9CC8', '#5CCBE4'), .15, .6); s.b.inputs['Emission Color'].default_value = cor4('#3EA8D0'); s.b.inputs['Emission Strength'].default_value = .20; faixa('agua', f(agua, .03), f(z1), m, -.02); n = len(r); g = chao4('gr_c', GRAMA, 1., cascalho=.3, racha=.05); V = [(x, y, z0) for y in (0, prof, 400) for x in r * (1 if 1 else 1)]; V = [(x * (1 if y <= prof else 12), y, z0) for y in (0, 3, prof, 420) for x in r]; I = np.arange(4 * n).reshape(4, n); malha('gr', V, np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4), g, [(a[0], a[1]) for a in np.array(V)[np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1)]]); faixa('gfita', f(z0 + .02, .02), f(z0 - .12, .03), mat('gr_f', '#6E9A3E', rug=1.), -.03)
    xs = np.random.default_rng(3); VD.capim(np.c_[xs.uniform(-larg / 2, larg / 2, 420), xs.uniform(.05, .8, 420), np.full(420, z0)], xs.uniform(.10, .26, 420), 4, VERDE, (8, 14))
def salas_t(pai, xs=(-3.15, 3.15), w=6.0, h=3.4, d=5.):
    """two rooms of the tunnel in cross-section (front open at y = 0), floor on local z = 0"""
    c = CONC(); caixa('pf', (w * 2 + .9, d, .25), (0, d / 2, .02), c, pai=pai, bis=0); caixa('tt', (w * 2 + .9, d, .30), (0, d / 2, h + .15), c, pai=pai, bis=0); caixa('fd', (w * 2 + .9, .2, h), (0, d, h / 2), PARE(), pai=pai, bis=0); [caixa('pr', (.30, d, h), (x, d / 2, h / 2), c, pai=pai, bis=0) for x in (-6.3, 0., 6.3)]
    for i, x in enumerate(xs): caixa('fx', (w - .1, .06, 1.15), (x, d - .12, 1.1), faixa_c(i), pai=pai, bis=0); lampada_t((x, 1.6, h - .12), ao_y=False, w=110, pai=pai); [tubo('cn', [(x - w / 2, d - .5, h - .3 - .25 * k), (x + w / 2, d - .5, h - .3 - .25 * k)], .08, mat('cn' + q_, q_, rug=.35, esp=.6), 10, pai) for k, q_ in enumerate(('#E03A2E', '#3E7AD8'))]
    porta_t((-5.2, d - .1, .14), 0, '#3E7AD8', pai); porta_t((5.3, d - .1, .14), 0, '#E8A02E', pai); arara((-2.0, d - 1.0, .14), 0, 11, 2, pai); cartaz((1.3, d - .13, 2.1), .9, 1.1, '#FFE08A', '#E8433E', 0, pai)
def mini_parque(pai, q0, q1, sobe=None):
    """the park that stands on the roof: castle, wheel, shops, trees. sobe(i, q) = 0..1 pop of piece i"""
    def novo(i, p):
        v = vazio('pc%d' % i, p, pai)
        if sobe: chaves(v, 'scale', [(q, (max(.001, sobe(i, q)),) * 3) for q in range(q0 - 2, q1 + 3)])
        return v
    castelo_p((0, 0, 0), .74, pai=novo(0, (-.6, 8.0, 0))); roda_g((0, 0, 0), 3.3, q0, q1, pai=novo(1, (5.6, 9.5, 0))); L_ = ((-4.9, 3.0, 0), (4.9, 2.8, 1), (-8.0, 5.0, 3))
    for k, (x, y, j) in enumerate(L_): loja((0, 0, 0), 3.0, 3.7, 0, *LOJAS[j], seed=j, d=2.2, pai=novo(2 + k, (x, y, 0)))
    for k, (x, y) in enumerate(((-2.7, 2.2), (2.7, 2.0), (-7.2, 1.7), (7.2, 1.6))): topiaria((0, 0, 0), .95, novo(5 + k, (x, y, 0)))
    for k, (x, y) in enumerate(((-3.0, 1.0), (3.1, .9))): poste_p((0, 0, 0), novo(9 + k, (x, y, 0)))
def aterro(q0, q1, cobre=None, teto=None, L=6.75, h=4.6, base=8.6):
    """earth piled round and over the tunnels, front cut at y = -.02. cobre(q) 0..1 raises the sides and the roof; teto(q) = height added to the roof slab while it falls"""
    m = camada('ter_c', ('#7A5232', '#96683E', '#B98A56'), 1.3); n = 24
    for s in (-1, 1): P = [(s * (L - .25), 0), (s * base, 0), (s * (base - .5), 1.6), (s * (L + .6), 3.6), (s * (L + .1), h), (s * (L - .25), h)]; o = malha('lado', [(x, y, z) for y in (-.02, 26) for x, z in P], [(0, 1, 2, 3, 4, 5), (11, 10, 9, 8, 7, 6)] + [(i, 6 + i, 6 + (i + 1) % 6, (i + 1) % 6) for i in range(6)], m); cobre and chaves(o, 'scale', [(q, (1, 1, max(.001, cobre(q)))) for q in range(q0 - 2, q1 + 3)])
    v = vazio('tetot'); xs = np.linspace(-L - .1, L + .1, 60); V = [(x, y, z) for y in (-.03, 26) for x, z in [(x, 3.62) for x in xs] + [(x, h + .02 + .02 * math.sin(x * 3)) for x in xs]]; k = 60; F_ = [(i, i + 1, k + i + 1, k + i) for i in range(k - 1)] + [(k + i, k + i + 1, 3 * k + i + 1, 3 * k + i) for i in range(k - 1)]; malha('laje_t', V, F_, m, pai=v); r = rg(4); o = pedras('pt', np.c_[r.uniform(-L, L, 90), np.full(90, -.04), r.uniform(3.7, h - .15, 90)], r.uniform(.03, .10, 90), 4, 1, pal=['#C8A884', '#9A7650', '#D8C0A0']); o.parent = v
    pv = caixa('pav', (2 * L + .2, 26, .10), (0, 12.96, h + .06), mtex_('pv_m', 'paver', (.32, .32), rug=.9, tinta='#FFD9BC', cor_mul=1.25), pai=v, bis=0); caixa('meio', (2 * L + .24, .16, .16), (0, .02, h + .07), CREM(), pai=v, bis=.02)
    if teto: chaves(v, 'location', [(q, (0, 0, teto(q))) for q in range(q0 - 2, q1 + 3)])
    return v
def terra_e(q0, q1):
    """space land: white rocket, domes, ringed planets on masts, glowing floor lines, dusk"""
    mundo('ceu4_por', amb='#A8A0F0', forca=.75, rot=40, chao='#7A6AB0'); sol(plano.SOL, 2.6, '#FFD8C0'); m = _liso('te_ch', '#5A5AA0', '#7474BC', .35); caixa('ch', (120, 160, .1), (0, 60, -.05), m, bis=0); ci = mat('te_ci', '#5AF0F0', emi=2.2); ro = mat('te_ro', '#FF7AD0', emi=1.8); br = _liso('te_br', '#E8E8F4', '#FFFFFF', .3); vm = mat('te_v', '#F0506A', rug=.3, esp=.7)
    for i, R_ in enumerate((3.6, 5.4, 7.2)): tubo('ln', [(R_ * math.cos(a), 4.5 + R_ * math.sin(a) * .8, .01) for a in np.linspace(0, 2 * PI, 80)], .035, (ci, ro, ci)[i], 6)
    f = vazio('fog', (1.0, 9.0, 0)); torno('rk', [(.001, .7), (.8, .75), (1.25, 1.9), (1.45, 4.), (1.30, 6.2), (.95, 7.8)], (0, 0, 0), br, n=48, pai=f); torno('rp', [(.96, 7.78), (.55, 9.2), (.18, 10.4), (.001, 10.9)], (0, 0, 0), vm, n=48, pai=f); torno('rf', [(1.455, 3.4), (1.49, 3.45), (1.49, 3.9), (1.455, 3.95)], (0, 0, 0), vm, n=48, pai=f); [cil('jr', .40, .25, (0, -1.32 + .10 * (z > 5), z), mat('te_j', '#4AC8F0', rug=.15, emi=.6), (PI / 2, 0, 0), 30, pai=f) for z in (5.1,)]; torno('ja', [(.40, -.1), (.52, -.1), (.52, .1), (.40, .1)], (0, -1.36, 5.1), OURO(), (PI / 2, 0, 0), 30, f)
    for a in np.arange(3) * 2 * PI / 3 + PI / 2: o = malha('alet', [(1.2, 0, 3.0), (2.5, 0, .9), (2.5, 0, 0), (1.9, 0, .5), (1.0, 0, 1.0)], [(0, 1, 2, 3, 4)], vm, pai=f); o.rotation_euler = (0, 0, a); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .16; q.offset = 0
    caixa('pr_', (1.0, .14, 1.7), (0, -1.34, 2.7), mat('te_j', '#4AC8F0', rug=.15, emi=.6), pai=f, bis=.05)
    for x, y, R_ in ((-6.4, 11, 3.0), (-11, 17, 4.2), (11, 16, 4.), (0, 27, 6.)): torno('dome', [(R_, 0), (R_, R_ * .25), (R_ * .92, R_ * .55), (R_ * .70, R_ * .84), (R_ * .36, R_ * 1.02), (.001, R_ * 1.08)], (x, y, 0), br, n=48); [torno('aro', [(R_ * 1.0, z), (R_ * 1.03, z + .10), (R_ * 1.0, z + .2)], (x, y, 0), c, n=48) for z, c in ((R_ * .22, ci), (.05, ro))]; [cil('dj', R_ * .16, .3, (x + R_ * .93 * math.sin(a), y - R_ * .93 * math.cos(a), R_ * .45), mat('te_jq', '#FFE08A', emi=1.5), (PI / 2, 0, a), 24) for a in (-.7, 0, .7)]; tubo('ant', [(x, y, R_ * 1.05), (x, y, R_ * 1.6)], .05, INOX(), 8); esfera('antb', .16, (x, y, R_ * 1.62), ro, None, 14)
    for x, y, z, R_, c, k in ((-3.4, 7.5, 4.6, .62, '#FF9A4E', 1), (6.6, 7.0, 5.2, .5, '#5ACFA0', 0), (-8., 8.5, 7.4, .8, '#B07AF0', 1), (.2, 15, 8.8, .9, '#FFD05A', 0)): tubo('mst', [(x, y, 0), (x, y, z)], .05, INOX(), 8); esfera('pl', R_, (x, y, z), _liso('te_p' + c, c, tuple_c(c, 1.15), .4), None, 30); (torno('anel', [(R_ * 1.3, -.02), (R_ * 1.75, 0), (R_ * 1.3, .02)], (x, y, z), ro, (.5, .35, 0), 48) if k else None)
# ---------------------------------------------------------------- small sets
def escadaria(n=16, y1=5.4, z1=3.1, w=.95):
    """concrete stairs that come down towards the lens: last step at y = 0, z = 0"""
    mundo('ceu4_noite', amb='#A8A2C8', forca=.45, rot=0, chao='#8A8494'); m = CONC(); c = PARE(); caixa('p0', (6, 8, .1), (0, -4, -.05), PISO(), bis=0)
    for i in range(n): z = z1 * (i + 1) / n; y = y1 * (i + .5) / n; caixa('deg', (2 * w, y1 / n + .02, z), (0, y, z / 2), m, bis=.012); caixa('fita', (2 * w - .1, .05, .012), (0, y - y1 / n / 2 + .04, z + .003), AMAE(), bis=0)
    caixa('pat', (2 * w, 2.6, z1), (0, y1 + 1.3, z1 / 2), m, bis=0); [caixa('pl', (.2, 13, 7), (s * (w + .1), 1.5, 3.4), c, bis=0) for s in (-1, 1)]; caixa('pf', (2 * w + .4, .2, 3.2), (0, y1 + 2.6, z1 + 1.5), c, bis=0); caixa('luzp', (1.1, .10, 2.15), (0, y1 + 2.47, z1 + 1.08), mat('luzp', '#FFF2C8', emi=5.), bis=0); [caixa('bat', (.10, .2, 2.3), (s * .62, y1 + 2.42, z1 + 1.1), INOX2(), bis=.01) for s in (-1, 1)]; caixa('bat', (1.34, .2, .10), (0, y1 + 2.42, z1 + 2.24), INOX2(), bis=.01); luz((0, y1 + 1.6, z1 + 1.4), 34, '#FFF0C8', .4)
    for s in (-1, 1): tubo('corr', [(s * (w - .10), y1 + .2, z1 + .92), (s * (w - .10), 0, .92), (s * (w - .10), -.35, .92)], .030, AMAE(), 10); [tubo('cs', [(s * (w - .10), y1 * t, z1 * t + .92), (s * w, y1 * t, z1 * t + .86)], .018, INOX2(), 6) for t in (.05, .35, .65, .95)]
    a = math.atan2(z1, y1); L_ = math.hypot(y1, z1); [caixa('fxe', (.03, L_, .55), (s * (w - .005), y1 / 2, z1 / 2 + 1.0), faixa_c(0), (a, 0, 0), bis=0) for s in (-1, 1)]; o = caixa('tetoi', (2 * w + .4, L_ + 1., .1), (0, y1 / 2, z1 / 2 + 2.75), TETO(), (a, 0, 0), bis=0); caixa('tetob', (6, 5, .1), (0, -2.4, 2.75), TETO(), bis=0); caixa('tetoc', (3, 4, .1), (0, y1 + 1.6, z1 + 2.75), TETO(), bis=0); [tubo('cn', [(x, -2, 2.45), (x, 0, 2.45), (x, y1, z1 + 2.45), (x, y1 + 2.4, z1 + 2.45)], r, mat('cn' + k, k, rug=.35, esp=.6), 12) for x, r, k in ((-.72, .06, '#E03A2E'), (-.55, .05, '#3E7AD8'), (.70, .07, '#F2B42A'))]
    for y, z in ((1.2, 3.35), (4.0, 4.95)): cil('lpe', .13, .08, (0, y, z), mat('lt_e', '#FFF8E4', emi=7.), n=20); luz((0, y, z - .4), 32, '#FFF0D6', .4)
    luz((0, -2.2, 2.4), 60, '#E8DCFF', .8)
def escotilha(p, abre=None, q0=0, q1=1, sobe=1.75, z_cano=2.95):
    """trash hatch in the wall with its own pipe up to the ceiling pipe. p = middle of the hole"""
    v = vazio('esco', p); caixa('q', (1.0, .12, 1.0), (0, 0, 0), AMAE(), pai=v, bis=.03); caixa('fu', (.78, .14, .78), (0, -.01, 0), mat('es_fu', '#14101C', rug=1., esp=0.), pai=v, bis=0); caixa('fxl', (1.0, .13, .14), (0, -.005, .60), listrado(esc=5.), pai=v, bis=.01); d = vazio('tampa', (0, -.08, .39), v); caixa('t', (.80, .05, .80), (0, 0, -.40), INOX(), pai=d, bis=.02); caixa('h', (.34, .07, .05), (0, -.06, -.66), PRT(), pai=d, bis=.02)
    if abre: chaves(d, 'rotation_euler', [(q, (-abre(q) * 1.9, 0, 0)) for q in range(q0 - 2, q1 + 3)])
    return v
def dentro_cano(q0, q1, vel=.8, r=.62):
    """the lens flies inside the trash pipe along +y"""
    mundo('ceu4_noite', amb='#7A9AC8', forca=.35, rot=0, chao='#5A7AA8'); L = 60 + vel * (q1 - q0); n = 40; s = No('dc_m'); u = s.ru(s.tc.outputs['Object'], (3.2, .22, 3.2), 5, .65); c = s.mi(s.fx(u, .34, .66), '#4A6A8E', '#9CC0DC'); c = s.mi(s.fx(u, .62, .74, 0, .7), c, '#E4F2FA'); s.relevo(u, .4, .04); m = s.fim(c, .28, .8); v = vazio('dc'); V = [(math.cos(a) * r, y, math.sin(a) * r) for y in np.arange(-4, L, 1.) for a in np.linspace(0, 2 * PI, n, endpoint=False)]; k = len(V) // n; I = np.arange(k * n).reshape(k, n); J = np.roll(I, -1, 1); malha('tb', V, np.stack([I[:-1], I[1:], J[1:], J[:-1]], -1).reshape(-1, 4), m, liso=True, pai=v)
    a2 = mat('dc_an', '#3A5270', rug=.4, met=.3, esp=.6); lz = mat('dc_lz', '#8AF0FF', emi=3.2)
    for i, y in enumerate(np.arange(-3, L, 2.6)): torno('an', [(r, -.10), (r - .05, -.07), (r - .05, .07), (r, .10)], (0, y, 0), lz if i % 3 == 0 else a2, (PI / 2, 0, 0), 40, v)
    chaves(v, 'location', [(q0 - 2, (0, vel * 2, 0)), (q1 + 2, (0, -vel * (q1 - q0 + 2), 0))]); luz((.25, .3, .35), 3., '#EAF6FF', .2); luz((-.2, 3.6, .3), 7., '#A8E8FF', .3); luz((0, 9., .2), 16, '#A8E8FF', .3)
def mesa_r(p, r=.62, h=.76, cor='#F6EFE4', pai=None):
    v = vazio('mesa', p, pai); torno('t', [(.001, h - .05), (r - .02, h - .05), (r, h - .03), (r, h), (.001, h)], (0, 0, 0), _liso('msa' + cor, cor, tuple_c(cor, 1.05), .4), n=44, pai=v); torno('tb', [(r, h - .045), (r + .018, h - .022), (r, h)], (0, 0, 0), INOX(), n=44, pai=v); cil('p', .05, h - .05, (0, 0, h / 2), INOX(), n=18, pai=v); torno('b', [(.001, .05), (.10, .05), (.30, .02), (.30, 0)], (0, 0, 0), INOX2(), n=30, pai=v); return v
def banco_r(p, cor='#F0506A', pai=None): v = vazio('bnc', p, pai); torno('a', [(.001, .50), (.17, .50), (.19, .47), (.19, .43), (.17, .41), (.001, .41)], (0, 0, 0), mat('bn' + cor, cor, rug=.4, esp=.5), n=28, pai=v); cil('p', .03, .42, (0, 0, .21), INOX(), n=14, pai=v); torno('b', [(.001, .04), (.18, .02), (.18, 0)], (0, 0, 0), INOX2(), n=24, pai=v); return v
def cozinha(x, yf, pai=None):
    """serving window with a big steaming pot"""
    v = vazio('coz', (x, yf, 0), pai); caixa('j', (1.9, .10, 1.15), (0, -.02, 1.75), JANQ(), pai=v, bis=0); [caixa('m', (.10, .20, 1.35), (s * .98, -.06, 1.75), INOX2(), pai=v, bis=.02) for s in (-1, 1)]; caixa('m', (2.05, .20, .10), (0, -.06, 2.36), INOX2(), pai=v, bis=.02); caixa('bal', (2.3, .50, .10), (0, -.22, 1.12), INOX(), pai=v, bis=.02); torno('pan', [(.001, 0), (.24, 0), (.27, .03), (.27, .34), (.30, .36), (.25, .36), (.24, .30), (.001, .30)], (-.45, -.25, 1.17), INOX(), n=36, pai=v); [torno('pr%d' % i, [(.001, 0), (.12, .0), (.17, .05), (.16, .05), (.001, .02)], (.35, -.25, 1.17 + .035 * i), mat('prt', '#FFFFFF', rug=.3), n=28, pai=v) for i in range(6)]; toldo(2.2, (0, -.05, 2.62), ('#F0506A', '#FFFDF4'), v, .55, .5, 7); return v
def caminhao_lixo(p=(0, 0, 0), rot=0., s=1., pai=None):
    """dirty green garbage truck, x = front, 6.4 m long. Returns root, wheels"""
    v = vazio('lixeiro', p, pai); v.rotation_euler = (0, 0, rot); v.scale = (s,) * 3; vd = ferro_velho('lx_vd', '#4E8A3A', '#6AA84A', '#7A5A34'); vd2 = ferro_velho('lx_vd2', '#B8B0A0', '#CFC6B4', '#8A6A44'); pr = PRE(); cr = INOX(); vi = mat('lx_vid', '#3A5A78', rug=.12, esp=.9, emi=.08)
    caixa('ch', (6.2, 1.3, .30), (-.1, 0, .62), pr, pai=v, bis=.03); _loft_('cab', [[(x, y, z) for y, z in ((-w, .70), (w, .70), (w, a), (w * .92, a + .10), (-w * .92, a + .10), (-w, a))] for x, w, a in ((1.55, 1.02, 2.45), (2.55, 1.02, 2.45), (2.86, 1.0, 1.70), (3.08, .98, 1.55), (3.12, .97, .85))], vd, v); caixa('tetoc', (1.05, 1.86, .10), (2.05, 0, 2.58), vd2, pai=v, bis=.04); caixa('cabf', (.06, 2.0, 1.75), (1.55, 0, 1.62), vd, pai=v, bis=0); malha('frente', [(3.12, -.97, .70), (3.12, .97, .70), (3.12, .97, 1.55), (3.12, -.97, 1.55)], [(0, 1, 2, 3)], vd, pai=v)
    malha('para', [(2.655, -.84, 2.42), (2.655, .84, 2.42), (2.90, .86, 1.82), (2.90, -.86, 1.82)], [(0, 1, 2, 3)], vi, pai=v); [caixa('jl', (.70, .04, .60), (2.12, sg * 1.02, 2.02), vi, pai=v, bis=0) for sg in (-1, 1)]; caixa('grade', (.06, 1.30, .42), (3.13, 0, 1.22), pr, pai=v, bis=.02); [caixa('gr', (.08, 1.22, .035), (3.14, 0, 1.07 + .10 * i), cr, pai=v, bis=0) for i in range(4)]; caixa('parac', (.26, 2.10, .30), (3.20, 0, .72), cr, pai=v, bis=.05)
    for sg in (-1, 1): cil('far', .15, .08, (3.15, sg * .78, 1.22), mat('gc_f', '#FFF6D0', emi=2.2), (0, PI / 2, 0), 24, pai=v); torno('fr2', [(.15, -.04), (.19, -.04), (.19, .05), (.15, .05)], (3.14, sg * .78, 1.22), cr, (0, PI / 2, 0), 24, v); tubo('esp', [(2.62, sg * 1.02, 2.2), (2.85, sg * 1.30, 2.25)], .02, pr, 6, v); caixa('espe', (.06, .22, .40), (2.86, sg * 1.32, 2.10), pr, pai=v, bis=.03); cil('gir', .12, .16, (1.9, sg * .55, 2.66), mat('gir', '#FF7A1E', emi=4.), n=18, pai=v)
    _loft_('cacamba', [[(x, y, z) for y, z in ((-1.10, .80), (1.10, .80), (1.16, 1.6), (1.10, a - .25), (.80, a), (-.80, a), (-1.10, a - .25), (-1.16, 1.6))] for x, a in ((1.40, 2.75), (1.30, 2.95), (-2.0, 3.0), (-2.9, 2.5), (-3.2, 1.6), (-3.2, .85))], vd, v); malha('cf', [(1.41, y, z) for y, z in ((-1.10, .80), (1.10, .80), (1.16, 1.6), (1.10, 2.50), (.80, 2.75), (-.80, 2.75), (-1.10, 2.50), (-1.16, 1.6))], [tuple(range(8))], vd, pai=v)
    for x in (.9, .1, -.7, -1.5): [caixa('ner', (.12, .09, 1.9), (x, sg * 1.16, 1.75), vd, pai=v, bis=.02) for sg in (-1, 1)]; caixa('nert', (.12, 1.9, .09), (x, 0, 2.99), vd, pai=v, bis=.02)
    [caixa('fxz', (3.0, .04, .24), (-.35, sg * 1.20, 1.08), listrado(esc=2.8), pai=v, bis=0) for sg in (-1, 1)]; tubo('esc', [(1.30, 1.05, 1.0), (1.30, 1.18, 2.4), (1.30, 1.18, 3.3)], .07, cr, 10, v); r = rg(5)
    for i, (x, y, z) in enumerate(((.7, -.4, 2.9), (.2, .3, 2.95), (-.5, -.3, 2.95), (-1.2, .3, 2.95), (1.1, .35, 2.85))): o = saco3((x, y, z), .95, v, i, ('#2A2834', '#3A4A7A', '#4A3A5A')[i % 3]); o.rotation_euler = (r.uniform(-.3, .3), r.uniform(-.3, .3), i)
    R = [roda_c((x, sg * .92, .46), v, .46) for x in (2.25, -1.25, -2.25) for sg in (-1, 1)]; return v, R
def cano_aberto(x0, x1, y, z, r=.40, pai=None):
    """trash pipe cut open along its front, runs along x"""
    a = np.linspace(-PI * .62, PI * .62, 26) ; X = np.linspace(x0, x1, 60); m = _liso('co_in', '#5A86A8', '#86B4D0', .35); V = [(x, y + math.cos(t) * r, z + math.sin(t) * r) for x in X for t in a]; n = len(a); I = np.arange(len(V)).reshape(-1, n); malha('co', V, np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4), m, liso=True, pai=pai)
    V2 = [(x, y + math.cos(t) * (r + .05), z + math.sin(t) * (r + .05)) for x in X for t in a]; malha('co2', V2, np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4), INOX(), liso=True, pai=pai); [tubo('cob', [(x0, y + math.cos(t) * (r + .025), z + math.sin(t) * (r + .025)), (x1, y + math.cos(t) * (r + .025), z + math.sin(t) * (r + .025))], .035, AMAE(), 8, pai) for t in (a[0], a[-1])]
    for x in np.arange(x0 + .8, x1, 1.9): tubo('coa', [(x, y + math.cos(t) * (r + .06), z + math.sin(t) * (r + .06)) for t in a], .045, INOX2(), 8, pai)
def trem_lixo(q0, q1, x0, y, z, vel, passo=1.7, n=30, s=.52, rev=1):
    """endless line of flying trash along +x inside a pipe: bags, cups, boxes"""
    v = vazio('trem'); b = [saco3((0, 0, -60), 1., None, k, c) for k, c in enumerate(('#2A2834', '#3A4A7A', '#4A3A5A'))]; r = rg(7)
    for i in range(n):
        p = (x0 - i * passo + r.uniform(-.2, .2), y + r.uniform(-.04, .04), z + r.uniform(-.06, .06)); k = i % 5
        if k in (0, 2, 3): o = clona(b[(i // 2) % 3], p, pai=v); o = o or v.children[-1]; o.scale = (s,) * 3; o.rotation_euler = (r.uniform(-.4, .4), 1.4 + r.uniform(-.3, .3), 0)
        elif k == 1: o = cil('cpv', .10, .30, p, mat('cp%d' % (i % 4), ('#F0506A', '#FFFFFF', '#4AA8E8', '#FFC83E')[i % 4], rug=.5), (0, 1.2, r.uniform(0, 3)), 20, r2=.14, pai=v)
        else: o = caixa('cxv', (.34, .26, .16), p, mat('cx%d' % (i % 3), ('#D8AE74', '#F4E6C8', '#E8604A')[i % 3], rug=.9), tuple(r.uniform(-1, 1, 3)), pai=v, bis=.01)
    chaves(v, 'location', [(q0 - 2, (-2 * vel, 0, 0)), (q1 + 2, (vel * (q1 - q0 + 2), 0, 0))]); return v
>>>>>>> d9bdd73 (x)
