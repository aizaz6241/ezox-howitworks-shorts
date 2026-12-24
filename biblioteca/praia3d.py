# praia3d.py : a beach with breaking waves and a rip current (calm strip), giant inflatable duck, beach things, bathroom with a draining tub
from navio3d import *
from navio3d import mat_mar
from praia_medidas import *
import praia_medidas as PM
AREIA = ('#C99A62', '#E2BC82', '#F2D6A2', '#FBE8C2')
def ceu_p(giro=20, s=None, forca=.80, chao_='#D8B88E', sol_=4.2): mundo('ceu4_dia', amb='#9CC4FA', forca=forca, rot=giro, chao=chao_); sol(s or plano.SOL, sol_, '#FFE8C2')
# ---------------------------------------------------------------- sand
def areia(area=(-240, 240, -60, 60), n=(150, 150), foco=(0, -3)):
    def eixo(a, b, c, k): u = np.linspace(-1, 1, k); return np.where(u < 0, c - np.abs(u) ** 2.2 * (c - a), c + np.abs(u) ** 2.2 * (b - c))
    X, Y = np.meshgrid(eixo(area[0], area[1], foco[0], n[0]), eixo(area[2], area[3], foco[1], n[1])); Z = PM.chao(X, Y); r = rg(3); Z = Z + (.018 * np.sin(X * 3.1 + Y * 1.3) * np.sin(Y * 2.7 - X * .6)) * PM.sm(1.0, 3.0, -Y); V = np.c_[X.ravel(), Y.ravel(), Z.ravel()]; I = np.arange(X.size).reshape(X.shape); F_ = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4)
    s = No('areia_p'); v = s.tc.outputs['Object']; P = s.sep(v); a = s.ru(v, .35, 5, .6, .4); b = s.ru(v, 3.2, 5, .6); f = s.ru(v, 26., 4, .7); pe = s.ru(v, (2.3, 2.3, 1.), 3, .5, .8); c = s.mi(s.fx(a, .34, .66), AREIA[1], AREIA[2]); c = s.mi(s.fx(b, .55, .72, 0, .7), c, AREIA[3]); c = s.mi(s.fx(pe, .42, .30, 0, .55), c, AREIA[0]); c = s.mi(s.fx(f, .62, .78, 0, .35), c, '#A8764A')
    m = s.fx(s.ma('ADD', P[1], s.ma('MULTIPLY', s.ma('SUBTRACT', a, .5), 2.6)), -2.3, -1.3); c = s.mi(s.ma('MULTIPLY', m, .80), c, '#B08A5E'); s.relevo(s.ma('ADD', s.ma('MULTIPLY', pe, 1.2), s.ma('MULTIPLY', f, .22)), .55, .05); return malha('areia', V, F_, s.fim(c, s.fx(m, 0, 1, .92, .28), .3, ('#DCE6EE', 120, 800, .6)), liso=True)
# ---------------------------------------------------------------- sea with breakers and the strip
def mat_praia(O, q0, q1, v_rip=.075, realce=0.):
    s = No('mar_p%d' % random.randint(0, 9 ** 6)); v = s.tc.outputs['Object']; X, Y, Z = s.sep(v)[:3]; M = s.ma
    t = s.n.new('ShaderNodeValue'); t = t.outputs[0]
    for q in (q0 - 2, q1 + 2): t.default_value = O.desl(q); t.keyframe_insert('default_value', frame=q)
    def ruv(e, vy, det=4., rug=.6, dist=0.):
        o = s.ru(v, e, det, rug, dist); i = s.mp.inputs['Location']
        for q in (q0 - 2, q1 + 2): i.default_value = (0, -vy * e[1] * (q - O.f0), 0); i.keyframe_insert('default_value', frame=q)
        return o
    sen = lambda a, k: M('SINE', M('MULTIPLY', a, k)); wob = M('ADD', M('MULTIPLY', sen(X, .21), .75), M('MULTIPLY', sen(X, .53), .30)); u = M('MULTIPLY', M('FRACT', M('DIVIDE', M('ADD', M('ADD', Y, t), M('ADD', wob, 900 * O.lam)), O.lam)), O.lam)
    if O.faixa: w = M('ADD', LAR, M('MULTIPLY', sen(Y, .35), .35)); ax = M('ABSOLUTE', X); d = M('SUBTRACT', ax, w); masc = s.fx(d, -.3, 1.6)
    else: masc = M('ADD', 1., 0.); d = M('ADD', 9., 0.)
    env = M('MULTIPLY', M('MULTIPLY', s.fx(Y, O.perto, O.cheio, .22, 1.), s.fx(Y, -.2, O.perto)), s.fx(Y, 31., 21.)); a = s.ru(v, (.05, .07, 1), 4, .6); b = s.ru(v, (.75, 1.3, 1), 5, .62, .4); esp = ruv((1.1, 1.5, 1), -.03, 5, .66, .8); fin = ruv((4.2, 5.2, 1), -.03, 4, .66)
    c = s.mi(s.fx(Y, .3, 7.), '#9AE4D2', '#3DBCC4'); c = s.mi(s.fx(Y, 6., 30.), c, '#1C86A8'); c = s.mi(s.fx(Y, 34., 120.), c, '#11567E'); c = s.mi(s.fx(a, .40, .66, 0, .40), c, '#2FA4B8')
    barra = M('MULTIPLY', M('MULTIPLY', s.fx(Y, 14., 18.), s.fx(Y, 27., 22.)), masc); c = s.mi(M('MULTIPLY', barra, .62), c, '#7FE0CE'); c = s.mi(s.fx(b, .55, .75, 0, .30), c, '#A6EAE0')
    if O.faixa:
        ri = M('MULTIPLY', s.fx(d, .9, -.9), M('MULTIPLY', s.fx(Y, .6, 5.), s.fx(Y, 46., 30.))); c = s.mi(M('MULTIPLY', ri, .86), c, '#0E6A86'); c = s.mi(M('MULTIPLY', ri, s.fx(b, .52, .72, 0, .35)), c, '#2A93A6'); li = ruv((2.6, .30, 1), v_rip, 4, .55, .3); ri2 = M('MULTIPLY', ri, s.fx(li, .60, .68, 0, .50 + realce)); c = s.mi(ri2, c, '#D8F6F2')
        bo = M('MULTIPLY', s.fx(M('ABSOLUTE', M('SUBTRACT', d, .55)), 1.0, .1), M('MULTIPLY', s.fx(Y, .8, 3.), s.fx(Y, 34., 24.))); c = s.mi(M('MULTIPLY', bo, s.fx(M('ADD', M('MULTIPLY', li, .5), M('MULTIPLY', fin, .5)), .50, .58, 0, .85)), c, '#F4FEFC')
    A = M('MULTIPLY', env, masc); fr = M('MULTIPLY', s.fx(u, 3.4, .5), 1.); n = M('ADD', M('MULTIPLY', esp, .65), M('MULTIPLY', fin, .35)); k = M('ADD', M('MULTIPLY', M('SQRT', A), fr), M('MULTIPLY', M('SUBTRACT', n, .5), 2.1)); k = M('MULTIPLY', s.fx(k, .46, .66), s.fx(A, .02, .12)); c = s.mi(k, c, '#FBFFFE')
    res = M('MULTIPLY', M('MULTIPLY', s.fx(Y, 24., 12.), masc), s.fx(u, 9., 2., .35, 1.)); c = s.mi(M('MULTIPLY', M('MULTIPLY', res, s.fx(M('ABSOLUTE', M('SUBTRACT', esp, .5)), .035, .010)), .75), c, '#EAFBF8')
    beira = s.fx(M('ADD', Y, M('MULTIPLY', M('SUBTRACT', esp, .5), 1.7)), .55, .30); c = s.mi(M('MULTIPLY', beira, .94), c, '#FFFFFF'); s.relevo(M('ADD', b, M('MULTIPLY', M('ADD', fin, k), .45)), .45, .10); m = s.fim(c, .16, .5, ('#CFE4F2', 120, 1100, .70)); reta(m.node_tree); return m
def espuma_r():
    if 'espuma_r' in bpy.data.materials: return bpy.data.materials['espuma_r']
    s = No('espuma_r'); v = s.tc.outputs['Object']; a = s.ru(v, 1.8, 5, .65); b = s.ru(v, 9., 4, .7); c = s.mi(s.fx(a, .32, .62), '#BFE6EA', '#FFFFFF'); s.relevo(s.ma('ADD', a, s.ma('MULTIPLY', b, .5)), .7, .08); s.b.inputs['Emission Color'].default_value = cor4('#DDF6F8'); s.b.inputs['Emission Strength'].default_value = .10; return s.fim(c, .75, .25)
def rolo(O, k, x0, x1, q0, q1, r=.30, seed=0, pai=None):
    """rolling white lip on top of one wave, between x0 and x1"""
    g = rg(seed); n = max(12, int(abs(x1 - x0) * 5)); m = 14; X = np.linspace(x0, x1, n); f = g.uniform(0, 6, 6); bol = .75 + .35 * np.sin(X * 2.1 + f[0]) * np.sin(X * .9 + f[1]) + .28 * np.sin(X * 5.3 + f[2]); pt = np.clip(np.minimum(np.abs(X - x0), np.abs(X - x1)) / 1.5, 0, 1) ** .6; R_ = r * np.clip(bol, .3, 1.5) * pt + .01; a = np.linspace(0, 2 * np.pi, m, endpoint=False); lomb = 1 + .22 * np.sin(X[:, None] * 7.1 + a * 3 + f[3]) + .16 * np.sin(X[:, None] * 12.7 - a * 5 + f[4]); y = -O.wob(X)[:, None] + .35 + np.cos(a) * R_[:, None] * 1.5 * lomb; z = np.sin(a) * R_[:, None] * lomb; Xm = np.repeat(X[:, None], m, 1); yc = .45; I = np.arange(n * m).reshape(n, m); J = np.roll(I, -1, 1); F_ = np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4)
    B0 = np.stack([Xm, -O.wob(X)[:, None] + yc + 0 * z, 0 * z - .25], -1).reshape(-1, 3); B1 = np.stack([Xm, y, z + .86], -1).reshape(-1, 3); o = malha('rolo', B0, F_, espuma_r(), liso=True, pai=pai); o.shape_key_add(name='b'); s = o.shape_key_add(name='c'); s.slider_max = 2; s.data.foreach_set('co', B1.astype(np.float32).ravel())
    for q in range(q0 - 2, q1 + 3): yk = O.y_crista(k, q); o.location = (0, yk, 0); o.keyframe_insert('location', frame=q); s.value = float(O.env(yk)); s.keyframe_insert('value', frame=q)
    reta(o); reta(o.data.shape_keys); return o
def mar_praia(O, q0, q1, foco=(0, 9.), alc=(36., 30.), n=(150, 210), passo=2, v_rip=.075, rolos=True, xr=34., r=.30, realce=0.):
    """the sea of the beach: moving breakers (real shape), calm strip, foam"""
    def eixo(c, a, k, lo, hi): u = np.linspace(-1, 1, k); e = np.sign(u) * np.abs(u) * a; far = np.abs(u) ** 9; return np.where(u < 0, c + e + far * (lo - (c - a)), c + e + far * (hi - (c + a)))
    X, Y = np.meshgrid(eixo(foco[0], alc[0], n[0], -900, 900), eixo(foco[1], alc[1], n[1], -4., 1500)); X, Y = X.ravel(), np.maximum(Y.ravel(), -4.); I = np.arange(n[0] * n[1]).reshape(n[1], n[0]); F_ = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); V = np.c_[X, Y, np.zeros(X.size)]; o = malha('mar_p', V, F_, mat_praia(O, q0, q1, v_rip, realce), liso=True); o.shape_key_add(name='b'); Qs = list(range(q0 - 2, q1 + 3 + passo, passo)); L_ = []; calmo = np.clip((90 - np.hypot(X, Y)) / 40, 0, 1)
    for q in Qs: s = o.shape_key_add(name='f%d' % q); W_ = V.copy(); W_[:, 2] = O.altura(X, Y, q) * calmo * (Y > -1); s.data.foreach_set('co', W_.astype(np.float32).ravel()); L_.append(s)
    for i, s in enumerate(L_): [(setattr(s, 'value', 1. if j == i else 0.), s.keyframe_insert('value', frame=Qs[j])) for j in range(max(0, i - 1), min(len(Qs), i + 2))]
    reta(o.data.shape_keys)
    if rolos:
        for k in O.cristas(q0, q1):
            for sd in ((-1, 1) if O.faixa else (1,)): rolo(O, k, sd * (LAR + .4) if O.faixa else -xr, sd * xr, q0, q1, r, k * 3 + sd + 50)
    return o
# ---------------------------------------------------------------- beach things
CORG = (('#F0453A', '#FFFFFF'), ('#FFC42E', '#FFFFFF'), ('#2E9AE0', '#FFFFFF'), ('#38B87A', '#FFF3C4'), ('#FF7AA8', '#FFFFFF'), ('#FF8A2E', '#FFE9B0'), ('#7A5AC8', '#FFFFFF'))
def guardasol(p, i=0, s=1., inc=(.12, .06), h=2.1):
    """beach umbrella with eight coloured panels"""
    v = vazio('gs', (p[0], p[1], p[2] if len(p) > 2 else float(PM.chao(p[0], p[1])))); v.scale = (s,) * 3; v.rotation_euler = (inc[0], inc[1], i * .7); a, b = CORG[i % len(CORG)]; ma_, mb = mat('gsa' + a, a, rug=.8), mat('gsb' + b, b, rug=.8); cil('gsp', .028, h + .1, (0, 0, h / 2 - .1), mat('gspau', '#F4EEE2', rug=.5), pai=v, n=10); n, k = 32, 7; V = []
    for j in range(k): t = j / (k - 1); R_ = 1.25 * math.sin(t * 1.25) / math.sin(1.25); z = h + .02 + .48 * math.cos(t * 1.45) - .06; V += [(R_ * (1 - .05 * t * (1 - abs(math.cos(4 * q_)))) * math.cos(q_), R_ * (1 - .05 * t * (1 - abs(math.cos(4 * q_)))) * math.sin(q_), z) for q_ in np.linspace(0, 2 * np.pi, n, endpoint=False)]
    zb = V[-1][2]; V += [(1.25 * math.cos(q_), 1.25 * math.sin(q_), zb - .13 - .04 * math.cos(q_ * 16)) for q_ in np.linspace(0, 2 * np.pi, n, endpoint=False)]; k += 1; F_ = [(j * n + i_, j * n + (i_ + 1) % n, (j + 1) * n + (i_ + 1) % n, (j + 1) * n + i_) for j in range(k - 1) for i_ in range(n)]; mi = [(i_ // 4) % 2 for j in range(k - 1) for i_ in range(n)]; malha('gst', V, np.array(F_), None, liso=True, mi=mi, mats=[ma_, mb], pai=v); esfera('gsb', .05, (0, 0, h + .46), ma_, v, 12); return v
def toalha(p, i=0, rot=0., w=.95, l=1.9):
    """striped towel on the sand"""
    a, b = CORG[(i + 2) % len(CORG)]; s = 'toa%d' % (i % len(CORG)); z = float(PM.chao(p[0], p[1])) + .03
    if s not in bpy.data.materials: q = No(s); X = q.sep(q.tc.outputs['Object']); f = q.fx(q.ma('SINE', q.ma('MULTIPLY', X[1], 13.)), -.15, .15); c = q.mi(f, a, b); r_ = q.ru(q.tc.outputs['Object'], 40., 3); q.relevo(r_, .4, .01); q.fim(c, .95, .1)
    nx, ny = 10, 20; V = [(x, y, .022 * math.sin(x * 7 + y * 3 + i) + .012 * math.sin(y * 9 - i)) for y in np.linspace(-l / 2, l / 2, ny) for x in np.linspace(-w / 2, w / 2, nx)]; I = np.arange(nx * ny).reshape(ny, nx); o = malha('toalha', V, np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4), bpy.data.materials[s], liso=True); o.location = (p[0], p[1], z); o.rotation_euler = (-.062, 0, rot); return o
def caixa_t(p, rot=0., s=1., cor='#2E8AD8'):
    """cooler box"""
    v = vazio('cool', (p[0], p[1], float(PM.chao(p[0], p[1])))); v.scale = (s,) * 3; v.rotation_euler = (0, 0, rot); caixa('cb', (.62, .40, .34), (0, 0, .18), mat('cool' + cor, cor, rug=.4, esp=.5), pai=v, bis=.04); caixa('ct', (.66, .44, .09), (0, 0, .39), mat('coolb', '#F8F6F0', rug=.4, esp=.5), pai=v, bis=.03); tubo('ca', [(-.33, 0, .30), (-.33, 0, .54), (.33, 0, .54), (.33, 0, .30)], .018, mat('coolb', '#F8F6F0', rug=.4, esp=.5), 8, v); return v
def bola_p(p, r=.24, i=0):
    """beach ball with six colours"""
    cs = ('#F0453A', '#FFFFFF', '#2E9AE0', '#FFC42E', '#FFFFFF', '#38B87A'); n, k = 36, 16; V = [(r * math.sin(b) * math.cos(a), r * math.sin(b) * math.sin(a), r * math.cos(b)) for b in np.linspace(.001, math.pi - .001, k) for a in np.linspace(0, 2 * np.pi, n, endpoint=False)]; o = malha('bola', V, np.array([(j * n + i_, j * n + (i_ + 1) % n, (j + 1) * n + (i_ + 1) % n, (j + 1) * n + i_) for j in range(k - 1) for i_ in range(n)]), None, liso=True, mi=[i_ // 6 for j in range(k - 1) for i_ in range(n)], mats=[mat('bola%d' % j, c, rug=.25, esp=.6) for j, c in enumerate(cs)]); o.location = p; o.rotation_euler = (.6 + i, .3, i); return o
def castelo_a(p, s=1.):
    """sandcastle with a bucket"""
    v = vazio('cast', (p[0], p[1], float(PM.chao(p[0], p[1])))); v.scale = (s,) * 3; m = bpy.data.materials.get('areia_c')
    if not m: q = No('areia_c'); t = q.tc.outputs['Object']; a, b = q.ru(t, 5., 5, .6), q.ru(t, 40., 3, .7); q.relevo(q.ma('ADD', a, q.ma('MULTIPLY', b, .4)), .6, .02); m = q.fim(q.mi(q.fx(a, .3, .7), '#C8965E', '#E6BE84'), .95, .1)
    torno('base', [(.62, 0), (.56, .12), (.40, .16), (.001, .17)], (0, 0, 0), m, n=30, pai=v)
    for x, y, r_, h in ((-.28, -.18, .13, .42), (.28, -.18, .13, .42), (-.22, .22, .12, .46), (.24, .20, .12, .46), (0, .02, .17, .66)): torno('tor', [(r_ * 1.1, .1), (r_ * .9, h), (r_ * 1.05, h), (r_ * 1.05, h + .07), (.001, h + .07)], (x, y, 0), m, n=18, pai=v); [caixa('am', (.05, .05, .06), (x + r_ * .85 * math.cos(a), y + r_ * .85 * math.sin(a), h + .10), m, (0, 0, a), pai=v, bis=.008) for a in np.arange(6) * 1.047]
    tubo('mast', [(0, .02, .7), (0, .02, 1.02)], .010, mat('gspau', '#F4EEE2', rug=.5), 6, v); malha('fl', [(0, .02, 1.0), (.17, .02, .94), (0, .02, .88)], [(0, 1, 2), (2, 1, 0)], mat('gsa#F0453A', '#F0453A', rug=.8), pai=v); torno('balde', [(.11, 0), (.15, .26), (.165, .27), (.14, .25), (.10, .03), (.001, .03)], (.86, -.12, .02), mat('balde', '#F0453A', rug=.35, esp=.5), n=26, pai=v); return v
def branco_t():
    """white painted wood, slightly worn"""
    if 'branco_t' in bpy.data.materials: return bpy.data.materials['branco_t']
    s = No('branco_t'); v = s.tc.outputs['Object']; a = s.ru(v, (2., 2., 9.), 4, .6); b = s.ru(v, 14., 4, .7); c = s.mi(s.fx(a, .3, .7), '#FFFFFF', '#E9E4DA'); c = s.mi(s.fx(b, .66, .76, 0, .5), c, '#C9A882'); s.relevo(b, .3, .01); return s.fim(c, .6, .3)
def posto(p, rot=0., s=1.):
    """tall white lifeguard chair with a ladder, red roof and life ring. The seat platform is 2.3 m up"""
    v = vazio('posto', (p[0], p[1], float(PM.chao(p[0], p[1])))); v.scale = (s,) * 3; v.rotation_euler = (0, 0, rot); b = branco_t(); vm = mat('posto_v', '#E8352C', rug=.5, esp=.4)
    [tubo('pe', [(x * 1.35, y * 1.25, -.2), (x, y * .8, 2.3), (x, y * .8, 4.85 if y > 0 else 4.70)], .065, b, 10, v) for x in (-.75, .75) for y in (-.75, .75)]; [caixa('tr', (1.9 - .25 * i, .07, .11), (0, y, .65 + .75 * i), b, pai=v, bis=.012, eixo=0) for i in range(2) for y in (-.82, .82)]; [caixa('trl', (.07, 1.7, .11), (x, 0, .9), b, pai=v, bis=.012, eixo=1) for x in (-.98, .98)]
    [caixa('pl', (1.8, .22, .06), (0, y, 2.3), b, pai=v, bis=.01, eixo=0) for y in np.arange(-.75, .8, .25)]; [caixa('deg', (.6, .06, .09), (0, -1.02 + .04 * i, .35 + .42 * i), b, pai=v, bis=.012, eixo=0) for i in range(5)]; [tubo('la', [(x, -1.12, -.1), (x, -.82, 2.5)], .04, b, 8, v) for x in (-.32, .32)]
    [tubo('gu', [(-.75, y, z), (.75, y, z)], .035, b, 8, v) for y, z in ((.74, 2.85), (.74, 3.2))]; [tubo('gl', [(x, -.6, z), (x, .62, z)], .035, b, 8, v) for x in (-.75, .75) for z in (2.95,)]; caixa('banco', (1.1, .45, .07), (0, .32, 2.80), b, pai=v, bis=.012, eixo=0); o = caixa('teto', (2.2, 2.0, .09), (0, 0, 4.83), vm, (-.07, 0, 0), pai=v, bis=.02); [caixa('tt', (2.24, .20, .10), (0, y, 4.835 + y * -.07), mat('coolb', '#F8F6F0', rug=.4, esp=.5), (-.07, 0, 0), pai=v, bis=.01) for y in (-.55, .05, .65)]
    boia_s((1.02, -.30, 1.75), v, (0, math.pi / 2, 0)); return v
def boia_s(p, pai=None, rot=(0, 0, 0), r=.32, s=1.):
    """life ring, red and white"""
    v = vazio('boia', p, pai); v.rotation_euler = rot; v.scale = (s,) * 3; a = np.linspace(0, 2 * np.pi, 33); [tubo('bo', [(r * math.cos(t), r * math.sin(t), 0) for t in a[i * 4:i * 4 + 5]], .085, mat(('posto_v', 'coolb')[i % 2], ('#E8352C', '#F8F6F0')[i % 2], rug=.45, esp=.5), 12, v) for i in range(8)]; return v
def boia_m(p, q0, q1, f0=0, s=1., cor='#FF5A1E'):
    """orange swimming buoy that stays in place and bobs"""
    v = vazio('boiam', p); v.scale = (s,) * 3; m = mat('boiam' + cor, cor, rug=.3, esp=.6); esfera('bm', .30, (0, 0, .10), m, v, 26); torno('bf', [(.302, -.05), (.315, .0), (.315, .10), (.302, .15)], (0, 0, .05), mat('coolb', '#F8F6F0', rug=.4, esp=.5), n=30, pai=v); cil('bt', .05, .16, (0, 0, .44), mat('coolb', '#F8F6F0', rug=.4, esp=.5), pai=v, n=14); JO.anel(.07, .018, (0, 0, .56), mat('aco_br', '#7A8296', rug=.3, met=.8, esp=.7), (math.pi / 2, 0, 0), v)
    tomba(v, lambda q: ((p[0], p[1], p[2] + .05 * math.sin((q - f0) * .16 + p[0])), (.24 + .06 * math.sin((q - f0) * .21), .06 * math.sin((q - f0) * .17 + 1), 0)), q0, q1); return v
def palmeira(p, h=6., inc=.8, seed=0, s=1.):
    """palm tree: bent ringed trunk, long drooping leaves, coconuts"""
    r = rg(seed + 11); v = vazio('palm', p); v.scale = (s,) * 3; v.rotation_euler = (0, 0, r.uniform(0, 6.28)); T = np.linspace(0, 1, 26); m = mtex('palm_t', 'dormente', (1, .6), alt='dormente_alt', fb=.7, rug=.9, tinta='#D8B48A', cor_mul=1.5); tr = [(inc * t ** 1.8 * h * .35, 0, h * t) for t in T]; n = 14; V = []
    for j, (x, _, z) in enumerate(tr): R_ = (.20 - .09 * T[j]) * (1.12 if j % 2 else .95) + .10 * max(0, 1 - T[j] * 9); V += [(x + R_ * math.cos(a), R_ * math.sin(a), z) for a in np.linspace(0, 2 * np.pi, n, endpoint=False)]
    F_ = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(25) for i in range(n)]; uv = [(a, b * .3) for j in range(25) for i in range(n) for a, b in ((i / n, j), ((i + 1) / n, j), ((i + 1) / n, j + 1), (i / n, j + 1))]; malha('tronco', V, np.array(F_), m, uv, pai=v); tx, _, tz = tr[-1]; cs = [mat('palmf%d' % i, c, rug=.55, esp=.35) for i, c in enumerate(('#4E9A3E', '#6CB44A', '#3E8238', '#8AC456'))]
    for k in range(17):
        a = k * 2.399 + r.uniform(-.1, .1); L_ = r.uniform(2.3, 3.0); el_ = r.uniform(-.1, .95) if k > 5 else r.uniform(.6, 1.1); V = []; F_ = []; m_ = 16
        for j in range(m_ + 1): t = j / m_; d = L_ * t; x = d * math.cos(el_ * (1 - .3 * t)); z = d * math.sin(el_) - 1.25 * t * t * L_ * .62; w = .34 * math.sin(math.pi * min(1, t * .92 + .08)) ** .7 * (1 if j % 2 else .55); V += [(x, -w, z - w * .55), (x, 0, z + .02), (x, w, z - w * .55)]
        for j in range(m_): b = j * 3; F_ += [(b, b + 3, b + 4, b + 1), (b + 1, b + 4, b + 5, b + 2)]
        c, s_ = math.cos(a), math.sin(a); malha('folhap', [(tx + x * c - y * s_, x * s_ + y * c, tz + z) for x, y, z in V], np.array(F_), cs[k % 4], pai=v)
    [esfera('coco', .15, (tx + .22 * math.cos(a), .22 * math.sin(a), tz - .16), mat('cocoo', '#7A4A2A', rug=.6), v, 16) for a in (.3, 2.2, 4.3)]; return v
def cabana(p, i=0, rot=0., s=1.):
    """striped wooden beach hut"""
    v = vazio('cabana', p); v.scale = (s,) * 3; v.rotation_euler = (0, 0, rot); a, b = CORG[i % len(CORG)]; ma_, mb = mat('caba' + a, a, rug=.65, esp=.3), mat('cabb', '#FBF6EA', rug=.65, esp=.3); w, d, h = 2.4, 2.6, 2.3; n = 8
    [caixa('tb', (w / n, d, h + .75 * (1 - abs((j + .5) / n * 2 - 1))), ((j + .5) * w / n - w / 2, 0, (h + .75 * (1 - abs((j + .5) / n * 2 - 1))) / 2), (ma_, mb)[j % 2], pai=v, bis=.008) for j in range(n)]; [caixa('tel', (1.62, d + .5, .09), (sg * .68, 0, h + .42), mat('cabt', '#5E6E8E', rug=.7), (0, sg * .55, 0), pai=v, bis=.02) for sg in (-1, 1)]; caixa('porta', (.95, .08, 1.85), (0, -d / 2 - .03, .95), mb, pai=v, bis=.03); caixa('portb', (.75, .10, 1.65), (0, -d / 2 - .035, .92), ma_, pai=v, bis=.03); esfera('mac', .04, (.28, -d / 2 - .11, .95), mat('latao_v', '#D8A848', rug=.35, met=.5, esp=.6), v, 10); return v
def fundo_praia(seed=2, n=15, pal=True):
    """what stands behind the sand: huts, palms, dune grass, hills (seen from the sea)"""
    [cabana((-34 + i * 4.9, -27.5 - .4 * (i % 2), float(PM.chao(0, -27))), i, math.pi, 1.15) for i in range(n)]
    if pal: r = rg(seed); [palmeira((x + r.uniform(-1, 1), -22.5 - 2.5 * (i % 2), float(PM.chao(0, -23)) - .1), r.uniform(5.5, 8.), r.uniform(.3, 1.), i) for i, x in enumerate(np.arange(-46, 47, 7.3))]
    mata(52, 240, 1.2, 4, math.pi + .1, 2 * math.pi - .1, c=(0, 0), t=(3., 6.))
    for d, h, c, s in ((420, 46, '#6E9A8E', 5), (190, 20, '#5E9A5E', 12)):
        X = np.linspace(-700, 700, 160); Z = h * (.35 + .4 * np.abs(np.sin(X * .008 + s)) + .25 * np.sin(X * .021 + s * 2) ** 2); V = [(x, -d, -3) for x in X] + [(x, -d - 30, z) for x, z in zip(X, Z)]; malha('morro', V, [(i, i + 1, 161 + i, 160 + i) for i in range(159)], mat('morro' + c, c, rug=1.), liso=True)
def povo_p(L_):
    """umbrellas, towels, coolers and balls: (kind, x, y, i)"""
    for k, x, y, i in L_:
        if k == 'g': guardasol((x, y), i)
        elif k == 't': toalha((x, y), i, .3 * math.sin(i * 2.3))
        elif k == 'c': caixa_t((x, y), i * .5, 1., ('#2E8AD8', '#F0453A', '#38B87A')[i % 3])
        elif k == 'b': bola_p((x, y, float(PM.chao(x, y)) + .23), .24, i)
# ---------------------------------------------------------------- the duck
def pato(p=(0, 0, 0), rot=0., s=1., oculos=True):
    """giant inflatable duck ring with sunglasses. Head towards +x, origin at the water line under the middle; you sit in the hole (floor at z = .12). About 2.9 m long, 2.1 m high"""
    v = vazio('pato', p); v.scale = (s,) * 3; v.rotation_euler = (0, 0, rot); nm = 'vinil'
    if nm not in bpy.data.materials: q = No(nm); t = q.tc.outputs['Object']; a = q.ru(t, 1.2, 4, .5); b = q.ru(t, (9., 9., 5.), 3, .5); q.relevo(b, .10, .02); q.b.inputs['Coat Weight'].default_value = .8; q.b.inputs['Coat Roughness'].default_value = .08; q.b.inputs['Emission Color'].default_value = cor4('#FFB400'); q.b.inputs['Emission Strength'].default_value = .06; q.fim(q.mi(q.fx(a, .3, .7), '#FFC414', '#FFD63A'), .26, .55)
    y_ = bpy.data.materials[nm]; lj = mat('bico_p', '#FF7A14', rug=.28, esp=.6); pt = mat('oc_p', '#14121C', rug=.08, esp=1.); br = mat('coolb', '#F8F6F0', rug=.4, esp=.5); so = mat('sold_p', '#F0A80A', rug=.4)
    na, nb = 64, 26; A = np.linspace(0, 2 * np.pi, na, endpoint=False); B_ = np.linspace(0, 2 * np.pi, nb, endpoint=False); V = []
    for a in A:
        r = .37 + .05 * math.cos(a); ex, ey = 1.02, .80; vin = 1 - .035 * abs(math.sin(a * 6)) ** .5 * 0 - .02 * (math.cos(a * 12) > .93)
        for b in B_: k = r * vin * math.cos(b); V.append(((ex + k) * math.cos(a), (ey + k) * math.sin(a), .30 + r * vin * math.sin(b) * 1.02))
    I = np.arange(na * nb).reshape(na, nb); J = np.roll(I, -1, 1); K = np.roll(I, -1, 0); L__ = np.roll(J, -1, 0); malha('anelp', V, np.stack([I, K, L__, J], -1).reshape(-1, 4), y_, liso=True, pai=v); torno('fundop', [(.001, 0), (.80, 0), (.84, .03)], (0, 0, .10), mat('fundo_p', '#FFE27A', rug=.4), n=40, pai=v).scale = (1.05, .8, 1)
    P = catm([(1.00, .34, .40, .34), (1.08, .62, .34, .32), (1.10, .95, .30, .30), (1.10, 1.22, .33, .34), (1.13, 1.45, .44, .45)], 40); m_ = 32; a = np.linspace(0, 2 * np.pi, m_, endpoint=False); V = [(c[0] + math.cos(t) * c[3], math.sin(t) * c[2], c[1]) for c in P for t in a]; I = np.arange(40 * m_).reshape(40, m_); J = np.roll(I, -1, 1); malha('pesco', V, np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4), y_, liso=True, pai=v); esfera('cab_p', (.53, .50, .49), (1.15, 0, 1.62), y_, v, 44); [esfera('top_p', (.05, .05, .16), (1.06 - .05 * i, 0, 2.13 + .02 * i), y_, v, 14, (0, -.5 - .35 * i, 0)) for i in range(3)]
    esfera('bico1', (.36, .30, .085), (1.72, 0, 1.55), lj, v, 32, (0, -.10, 0)); esfera('bico2', (.29, .24, .07), (1.66, 0, 1.44), lj, v, 28, (0, .16, 0)); esfera('bico3', (.20, .20, .12), (1.60, 0, 1.58), lj, v, 24)
    for sg in (-1, 1): esfera('asa', (.52, .15, .27), (-.10, sg * 1.12, .55), y_, v, 28, (0, .32, 0)); esfera('asa2', (.30, .13, .17), (-.52, sg * 1.08, .72), y_, v, 22, (0, .7, 0))
    varrido('rabo', [(-1.20, .45, .34, .26), (-1.42, .68, .26, .20), (-1.60, .95, .15, .11), (-1.68, 1.12, .03, .03)], y_, 24, 22, v); cil('valv', .05, .10, (-.30, 1.05, .28), br, (math.pi / 2, 0, 0), 14, pai=v)
    if oculos:
        for sg in (-1, 1): o = caixa('lente', (.07, .37, .27), (1.605, sg * .215, 1.80), pt, (0, -.16, sg * .20), pai=v, bis=.075); o2 = caixa('brl', (.012, .11, .03), (1.642, sg * .215 + .05, 1.86), mat('brlo', '#FFFFFF', emi=1.), (0, -.16, sg * .20), pai=v, bis=.004); tubo('haste', [(1.60, sg * .39, 1.86), (1.35, sg * .52, 1.82), (1.05, sg * .54, 1.78)], .028, pt, 8, v)
        caixa('ponte', (.05, .14, .05), (1.635, 0, 1.86), pt, pai=v, bis=.015)
    return v
# ---------------------------------------------------------------- bathroom
def louca(nome='louca_l', a='#FFFFFF', b='#EDF2F6'):
    """clean glazed enamel (no automatic dirt)"""
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); n = s.ru(s.tc.outputs['Object'], 1.5, 3); s.b.inputs['Coat Weight'].default_value = .5; s.b.inputs['Coat Roughness'].default_value = .1; return s.fim(s.mi(s.fx(n, .3, .7), a, b), .22, .5)
def banheiro(q0, q1, abre=lambda q: 1., gira=.16):
    """bathroom: tiled wall, claw-foot tub with taps, water that whirls down the plug hole at (.42, 0). Tub centre (0, 0), rim at z = .78, water at z = .62"""
    mundo('ceu4_dia', amb='#BFD8FF', forca=.85, rot=0, chao='#E0C0B0'); az = No('azul_t'); t = az.tc.outputs['Object']; X = az.sep(t); L_ = .24
    fr = lambda c_: az.fx(az.ma('ABSOLUTE', az.ma('SUBTRACT', az.ma('FRACT', az.ma('DIVIDE', c_, L_)), .5)), .46, .485); j = az.ma('MAXIMUM', fr(X[0]), fr(X[2])); f = az.fx(X[2], .115, .125); n = az.ru(t, 1.6, 4); c = az.mi(f, az.mi(az.fx(n, .3, .7), '#2E9AA8', '#46B8C0'), az.mi(az.fx(n, .3, .7), '#F4F8F8', '#DCECEE')); c = az.mi(j, c, '#A8B8BC'); az.relevo(j, -.5, .01); m = az.fim(c, .5, .3); o = caixa('par', (9, .2, 5), (0, 1.75, 1.3), m, bis=0)
    p = No('piso_b'); t = p.tc.outputs['Object']; X = p.sep(t); ch = p.ma('SUBTRACT', p.ma('FRACT', p.ma('ADD', p.ma('MULTIPLY', p.ma('FLOOR', p.ma('DIVIDE', X[0], .4)), .5), p.ma('MULTIPLY', p.ma('FLOOR', p.ma('DIVIDE', X[1], .4)), .5))), .25); c = p.mi(p.fx(ch, -.01, .01), '#F6F2EA', '#3A4A5E'); malha('piso_b', [(-5, -5, 0), (5, -5, 0), (5, 1.7, 0), (-5, 1.7, 0)], [(0, 1, 2, 3)], p.fim(c, .22, .5)); caixa('rod', (9, .06, .16), (0, 1.63, .08), mat('coolb', '#F8F6F0', rug=.4, esp=.5), bis=.02)
    lo = louca(); la = JO.LATAO(); n = 60; A = np.linspace(0, 2 * np.pi, n, endpoint=False); se = lambda a, k: np.sign(np.cos(a)) * np.abs(np.cos(a)) ** k; ss = lambda a, k: np.sign(np.sin(a)) * np.abs(np.sin(a)) ** k; PF = [(.30, .16, .0), (.56, .28, .10), (.80, .40, .36), (.90, .455, .70), (.96, .50, .765), (.96, .50, .80), (.90, .455, .80), (.855, .415, .745), (.76, .355, .36), (.52, .24, .16), (.001, .001, .14)]; V = [(a_ * x, b_ * y, z + .10 * 0) for a_, b_, z in PF for x, y in zip(se(A, .75), ss(A, .75))]; k = len(PF); I = np.arange(k * n).reshape(k, n); J = np.roll(I, -1, 1); o = malha('tina', V, np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4), None, liso=True, mi=[0 if i > 2 else 1 for i in range(k - 1) for _ in range(n)], mats=[lo, louca('tina_f', '#F0567A', '#D8406A')]); o.location = (0, 0, .04)
    for sx in (-1, 1):
        for sy in (-1, 1): varrido('garra', [(.0, .22, .07, .06), (.07, .12, .05, .045), (.05, .04, .06, .04), (.13, .025, .05, .025)], la, 20, 16).location = (sx * .50 - (.0 if sx > 0 else .10), sy * .24, 0)
    v = vazio('tor', (.93, 0, .74)); cil('t1', .035, .40, (.06, 0, .15), la, pai=v, n=16); tubo('bica', [(.06, 0, .34), (.0, 0, .40), (-.10, 0, .40), (-.16, 0, .33)], .034, la, 12, v); [(cil('r%d' % i, .028, .16, (.06, y, .22), la, (math.pi / 2, 0, 0), 12, pai=v), [tubo('vol', [(.06 + .07 * math.cos(a), y * 1.7, .22 + .07 * math.sin(a)), (.06 - .07 * math.cos(a), y * 1.7, .22 - .07 * math.sin(a))], .014, la, 8, v) for a in (0, 1.57)]) for i, y in enumerate((-.10, .10))]
    E_ = 30.; r0 = .15 * E_; cx = .40; ns, nr = 120, 60; a = np.linspace(0, 2 * np.pi, ns, endpoint=False); T_ = np.r_[0, np.geomspace(.02, 1, nr - 1)]; bx, by = .82 * se(np.linspace(0, 2 * np.pi, 400), .75), .39 * ss(np.linspace(0, 2 * np.pi, 400), .75); ang = np.arctan2(by, bx - cx); rad = np.hypot(bx - cx, by); o_ = np.argsort(ang); lim = np.interp(np.arctan2(np.sin(a), np.cos(a)), ang[o_], rad[o_], period=2 * np.pi) * E_; R_ = np.outer(T_, lim); X, Y = R_ * np.cos(a), R_ * np.sin(a); I = np.arange(nr * ns).reshape(nr, ns); J = np.roll(I, -1, 1); V = np.c_[X.ravel(), Y.ravel(), np.zeros(X.size)]; Vf = V.copy(); fz = lambda r: mov.funil(r, .30 * E_, r0); Vf[:, 2] = np.array([fz(r) for r in R_.ravel()]) + .06 * np.sin(a * 5).repeat(nr).reshape(ns, nr).T.ravel() * (R_.ravel() < r0 * 3); ag = malha('agua_t', V, np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4), mat_tina(r0, q0, q1, gira, abre), liso=True); ag.location = (cx, 0, .62); ag.scale = (1 / E_,) * 3; ag.shape_key_add(name='b'); kf = ag.shape_key_add(name='f'); kf.data.foreach_set('co', Vf.astype(np.float32).ravel()); [(setattr(kf, 'value', abre(q)), kf.keyframe_insert('value', frame=q)) for q in range(q0 - 1, q1 + 2)]; reta(ag.data.shape_keys)
    luz((-1.2, -2.2, 2.8), 95, '#FFF4E2', .6); luz((1.8, -1.0, 2.4), 45, '#CFE4FF', .5); return ag
def mat_tina(r0, q0, q1, gira, abre=lambda q: 1.):
    """bath water: spiral arms that turn while the mesh stands still"""
    s = No('agua_tm'); X = s.sep(s.tc.outputs['Object']); M = s.ma; r = M('SQRT', M('ADD', M('MULTIPLY', X[0], X[0]), M('MULTIPLY', X[1], X[1]))); lr = M('LOGARITHM', M('ADD', r, .3), math.e); g = s.n.new('ShaderNodeValue').outputs[0]
    for q in (q0 - 2, q1 + 2): g.default_value = -gira * (q - q0); g.keyframe_insert('default_value', frame=q)
    a = M('ADD', M('ADD', M('ARCTAN2', X[1], X[0]), M('MULTIPLY', lr, 2.2)), g); u = s.vec(M('MULTIPLY', M('COSINE', a), 2.6), M('MULTIPLY', M('SINE', a), 2.6), M('MULTIPLY', lr, .6)); n1 = s.ru(u, 1.35, 5, .62, .3); n2 = s.ru(s.tc.outputs['Object'], .5, 4); c = s.mi(s.fx(n2, .3, .7), '#4CC4DA', '#86E0EA'); ab = s.n.new('ShaderNodeValue').outputs[0]; [(setattr(ab, 'default_value', abre(q)), ab.keyframe_insert('default_value', frame=q)) for q in range(q0 - 2, q1 + 3)]; perto = M('MULTIPLY', s.fx(r, r0 * 4., r0 * 1.), ab); c = s.mi(M('MULTIPLY', s.fx(n1, .50, .60), perto), c, '#FFFFFF'); c = s.mi(M('MULTIPLY', s.fx(r, r0 * .9, r0 * .2), ab), c, '#1C7C9A'); s.relevo(M('ADD', n1, n2), .5, .5); m = s.fim(c, .1, .6); reta(m.node_tree); return m
