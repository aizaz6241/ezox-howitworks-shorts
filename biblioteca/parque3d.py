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
