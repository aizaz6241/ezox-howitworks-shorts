# cidade3d.py : a secret underground city: rock and masonry materials, basement with a hole that looks like a mouth, farm yard with fairy chimneys,
# rock-cut room, tunnel, stairs, rolling stone door, the whole city cut open (18 floors, air shaft), old village, soup table
from moeda3d import *
from cidade_medidas import *
# ---------------------------------------------------------------- materials
def rocha(nome, cores=('#B98A5C', '#DDB785', '#F3D9AC'), esc=1., talho=.5, rug=.95, mundo_=True, emi=0., sujo='#8A5E40', cam=0.):
    """soft volcanic rock with chisel marks, in world coordinates. cam = visible horizontal layers"""
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); g = s.n.new('ShaderNodeNewGeometry'); v = g.outputs['Position'] if mundo_ else s.tc.outputs['Object']; oi = s.n.new('ShaderNodeObjectInfo')
    a = s.ru(v, .9 * esc, 5, .6, .5); b = s.ru(v, 5.5 * esc, 5, .68); t = s.ru(v, (7. * esc, 7. * esc, 26. * esc), 3, .5, .8); c = s.mi(s.fx(a, .34, .66), cores[0], cores[1]); c = s.mi(s.fx(b, .50, .74, 0, .85), c, cores[2]); c = s.mi(s.fx(b, .42, .28, 0, .55), c, sujo)
    if cam: l_ = s.ru(v, (.05, .05, 1.1), 4, .6); c = s.mi(s.ma('MULTIPLY', s.fx(l_, .47, .56), cam), c, cores[0]); c = s.mi(s.ma('MULTIPLY', s.fx(l_, .62, .68), cam), c, cores[2])
    hs = s.n.new('ShaderNodeHueSaturation'); s.l.new(c, hs.inputs['Color']); s.li(s.fx(oi.outputs['Random'], 0, 1, .82, 1.12), hs.inputs['Value']); c = hs.outputs[0]
    s.relevo(s.ma('ADD', s.ma('MULTIPLY', b, .8), s.ma('MULTIPLY', t, talho)), .75, .05); s.fim(c, rug, .15)
    if emi: s.l.new(c, s.b.inputs['Emission Color']); s.b.inputs['Emission Strength'].default_value = emi
    return s.m
PAREDE = lambda: rocha('par_tufo', ('#C39A6E', '#E6C698', '#FBEAC8'), talho=.25)
PISO_M = lambda: rocha('piso_tufo', ('#8E6A4C', '#B08C64', '#CDAA7C'), 1.2, .15)
GRUTA = lambda: rocha('gruta', ('#A8703E', '#CC9558', '#EABF84'), .8, .9, sujo='#6E4426')
PRETO_ = lambda: mat('vazio_p', '#07050A', rug=1., esp=0.)
BARRO = lambda c='#C46A3A': mat('barro' + c, c, rug=.8, esp=.25)
PALHA = lambda: mat('palha', '#E8BE4E', rug=.9)
# ---------------------------------------------------------------- small props
def jarro(p, s=1., cor='#C46A3A', pai=None, k=0):
    """clay jar"""
    P = [[(.001, 0), (.16, 0), (.26, .16), (.30, .34), (.24, .54), (.13, .66), (.12, .74), (.17, .80), (.14, .80), (.09, .74), (.001, .70)], [(.001, 0), (.10, 0), (.24, .20), (.26, .40), (.16, .62), (.10, .72), (.10, .88), (.15, .92), (.11, .92), (.001, .84)], [(.001, 0), (.24, 0), (.32, .12), (.33, .30), (.28, .42), (.32, .47), (.27, .47), (.001, .40)]][k % 3]
    v = vazio('jarro', p, pai); v.scale = (s,) * 3; torno('jr', P, (0, 0, 0), BARRO(cor), n=28, pai=v)
    z = (.44, .46, .22)[k % 3]; R = (.285, .245, .335)[k % 3]; torno('jf', [(R, z - .03), (R + .012, z), (R, z + .03)], (0, 0, 0), BARRO('#F0E0C0'), n=28, pai=v)
    if k % 3 < 2: [tubo('ja', [(s_ * .12, 0, .70), (s_ * .27, 0, .70), (s_ * .27, 0, .52)], .022, BARRO(cor), 8, v) for s_ in (-1, 1)]
    return v
def feno(p, raio=.35, alt=.18, seed=1, n=60, pai=None):
    r = rg(seed); m = PALHA(); esfera('fn', (raio * .85, raio * .85, alt * .8), p, mat('palha_e', '#C8983A', rug=1.), pai, 16)
    for i in range(n): a = r.uniform(0, 6.28); d = raio * math.sqrt(r.random()); z = alt * (1 - (d / raio) ** 2) * r.uniform(.6, 1.05); b = r.uniform(0, 6.28); L_ = r.uniform(.05, .13); x, y = p[0] + d * math.cos(a), p[1] + d * math.sin(a); tubo('pl_', [(x - L_ * math.cos(b), y - L_ * math.sin(b), p[2] + z), (x, y, p[2] + z + .03), (x + L_ * math.cos(b), y + L_ * math.sin(b), p[2] + z - .01)], .006, m, 4, pai)
def mesa_p(p, w=1.4, d=.6, h=.78, m=None, pai=None, rot=0.):
    v = vazio('mesa', p, pai); v.rotation_euler = (0, 0, rot); m = m or MADR('#A8693E', 1.5); [caixa('mt', (w, d / 3 - .008, .055), (0, (i - 1) * d / 3, h), m, bis=.01, eixo=0, pai=v) for i in range(3)]; [caixa('mp', (.075, .075, h), (sx * (w / 2 - .09), sy * (d / 2 - .07), h / 2), m, bis=.01, pai=v) for sx in (-1, 1) for sy in (-1, 1)]; [caixa('mr', (w - .2, .04, .09), (0, sy * (d / 2 - .07), h - .08), m, bis=.008, eixo=0, pai=v) for sy in (-1, 1)]; return v
def banquinho(p, h=.42, r=.19):
    m = MADR('#B8764A', 1.6); v = vazio('bq', p); cil('bt', r, .05, (0, 0, h), m, n=28, pai=v, bis=.01); [tubo('bp', [(.10 * math.cos(a), .10 * math.sin(a), h - .02), (.17 * math.cos(a), .17 * math.sin(a), 0)], .020, m, 8, v) for a in (.5, 2.6, 4.7)]; return v
def tandoor(p, s=1.):
    """clay bread oven with fire inside"""
    v = vazio('tan', p); v.scale = (s,) * 3; torno('t', [(.52, 0), (.56, .10), (.50, .42), (.36, .66), (.30, .68), (.27, .62), (.30, .40), (.001, .30)], (0, 0, 0), BARRO('#B86A42'), n=36, pai=v); esfera('br', (.24, .24, .10), (0, 0, .46), mat('brasa', '#FF7A2E', emi=2.4), v, 18); torno('an', [(.535, .16), (.565, .18), (.535, .20)], (0, 0, 0), BARRO('#E8B88A'), n=36, pai=v); luz((p[0], p[1] - .1, p[2] + .95 * s), 34 * s, '#FF8A3E', .2); return v
def vela(p, h=.16, pai=None): cil('vl', .022, h, (p[0], p[1], p[2] + h / 2), mat('cera', '#FFF6E0', rug=.6), n=12, pai=pai); esfera('ch', (.018, .018, .042), (p[0], p[1], p[2] + h + .04), mat('chama_v', '#FFC04A', emi=6.), pai, 12)
def saco_g(p, s=1., cheio_=True):
    v = vazio('sc', p); v.scale = (s,) * 3; torno('s', [(.001, 0), (.24, 0), (.30, .10), (.31, .30), (.26, .46), (.20, .52), (.26, .58), (.22, .58), (.17, .52), (.001, .50)], (0, 0, 0), mtex('lona_s', 'lona', (5, 5), alt='lona', fb=.4, rug=.95, tinta='#E8D0A0', cor_mul=1.3), n=30, pai=v)
    if cheio_: esfera('gr', (.19, .19, .09), (0, 0, .53), mat('grao', '#F0C050', rug=.9), v, 18)
    return v
# ---------------------------------------------------------------- masonry
def muro(nome, x0, x1, z0, z1, y, alt=.27, prof=.26, buraco=None, seed=1, m=None, olhos=(), tira=None, eixo='x', w=(.34, .68)):
    """wall of real blocks. buraco(z) = half width of a hole round x = HX; olhos = [(x0, x1, z0, z1)] missing stones; tira(cx, cz) True = not built.
    Returns the blocks [(object, x, z, w, h)]"""
    r = rg(seed); m = m or PAREDE(); z = z0; B_ = []; k = 0
    while z < z1 - .05:
        h = min(alt * r.uniform(.86, 1.14), z1 - z); h = z1 - z if z1 - z - h < .12 else h; trechos = [(x0, x1)]
        cortes = []
        if buraco: b = max(buraco(z + h * .5), 0); cortes += [(HX - b, HX + b)] if b else []
        cortes += [(a, b) for a, b, c, d in olhos if c < z + h * .5 < d]
        for a, b in cortes: trechos = [t for u, v in trechos for t in ((u, min(v, a)), (max(u, b), v)) if t[1] - t[0] > .03]
        for u, v in trechos:
            x = u - (r.uniform(0, .3) if u == x0 else 0)
            while x < v - .01:
                l_ = r.uniform(*w); l_ = v - x if v - x - l_ < .20 else l_; cx, cz = x + l_ / 2, z + h / 2
                if not (tira and tira(cx, cz)):
                    d = (l_ - .014, prof + r.uniform(-.02, .04), h - .014); p = (cx, y + prof / 2, cz); rot = (r.normal(0, .006), r.normal(0, .010), r.normal(0, .012))
                    if eixo == 'y': d = (d[1], d[0], d[2]); p = (y, cx, cz)
                    B_.append((caixa(nome, d, p, m, rot, bis=.022), cx, cz, l_, h))
                x += l_; k += 1
        z += h
    return B_
OLHOS = [(HX - .64, HX - .32, 1.34, 1.60), (HX + .29, HX + .62, 1.34, 1.60)]     # two missing stones above the hole: the wall has a face
def racha(P, y, larg=.03, m=None, seed=3):
    """dark jagged crack in front of a wall: points (x, z)"""
    r = rg(seed); Q = []
    for (a, b), (c_, d) in zip(P[:-1], P[1:]): n = max(2, int(math.hypot(c_ - a, d - b) / .07)); Q += [(a + (c_ - a) * i / n + r.normal(0, .013), b + (d - b) * i / n) for i in range(n)]
    Q.append(P[-1]); n = len(Q); V = []
    for i, (x, z) in enumerate(Q): k = larg * (1 - i / (n - 1)) ** .7 * r.uniform(.6, 1.25) + .002; V += [(x - k, y, z), (x + k, y, z)]
    return malha('racha', V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], m or PRETO_())
# ---------------------------------------------------------------- the basement
def porao_c(q0, q1, hora='dia', furo_='buraco', plano_m=True, tira=None, coisas=True):
    """stone basement: back wall y = YB with the hole-mouth and two missing stones. hora: dia, noite, alba. furo_: buraco | nada | porta (big broken opening)"""
    cor = dict(dia=('#F0E2DA', .80, '#C89A7A'), noite=('#46529A', .34, '#3A2E50'), alba=('#8A84B8', .46, '#7A5A5E'))[hora]; mundo('ceu4_dia', amb=cor[0], forca=cor[1], chao=cor[2])
    if hora == 'dia': sol((.50, .62, -.60), 2.7, '#FFE2B4')
    if hora == 'alba': sol((.70, .50, -.42), 2.3, '#FFB878')
    m = PAREDE(); por = furo_ == 'porta'
    pf = (lambda z: .62 if z < 1.0 else .54 if z < 1.35 else .40 if z < 1.62 else 0.)
    B_ = muro('mb', -3.4, 3.5, 0, 2.86, YB, buraco=pf if por else furo if furo_ == 'buraco' else None, olhos=[] if por else OLHOS, m=m, tira=tira, seed=4)
    caixa('fnd', (7.4, .1, 3.2), (0, YB + 1.3, 1.5), PRETO_(), bis=0); [caixa('fl', (.1, 1.3, 3.2), (x, YB + .75, 1.5), PRETO_(), bis=0) for x in (-3.6, 3.7)]; caixa('fc', (7.4, 1.2, .1), (0, YB + .85, 2.95), PRETO_(), bis=0); caixa('fp', (7.4, 1.3, .06), (0, YB + .75, -.03), rocha('piso_e', ('#3A2A24', '#4E3A30', '#5E4838'), 1., .1), bis=0)
    for x, s in ((-3.55, 1), (3.62, -1)): o = caixa('pl', (.24, 9.6, 2.9), (x, -2.1, 1.45), m, bis=0); o.visible_shadow = False
    if furo_ != 'nada' and not por: racha([(HX + .02, .78), (HX - .06, .98), (HX + .07, 1.22), (HX - .02, 1.52), (HX + .10, 1.84), (HX + .04, 2.15)], YB - .034, .035); racha([(HX + .05, 1.18), (HX + .22, 1.30)], YB - .034, .016, seed=5); racha([(HX - .04, .96), (HX - .30, 1.15)], YB - .034, .018, seed=6)
    r = rg(7); [caixa('lj', (a - .02, b - .02, .08), (x, y, -.04 + r.normal(0, .004)), PISO_M(), (r.normal(0, .004), r.normal(0, .004), 0), bis=.015) for j, y in enumerate(np.arange(-6.6, YB, .8)) for x, a, b in [(-3.9 + .52 * (j % 2) + i * 1.06, 1.06, .8) for i in range(8)]]; caixa('sb', (8, 10, .1), (0, -2, -.10), mat('terra_e', '#5A4030', rug=1.), bis=0)
    f = caixa('forro', (7.4, 9.6, .08), (0, -2.1, 2.95), MADR('#8A6040', 1.1), bis=0, eixo=0); f.visible_shadow = False; [setattr(caixa('viga', (.20, 9.6, .22), (x, -2.1, 2.80), VIGA(), bis=.025, eixo=1), 'visible_shadow', False) for x in (-2.6, -1.3, 0., 1.3, 2.6)]
    caixa('viga_p', (7.4, .26, .20), (0, YB - .02, 2.90), VIGA(), bis=.02, eixo=0)
    if hora != 'noite': luz((-.6, -2.4, 2.2), 230 if hora == 'dia' else 34, '#FFF0DA', .9)
    if hora == 'noite': luz((-2.4, 1.2, 2.3), 12, '#8AA4FF', .5)
    if not coisas: return B_
    # window high on the left with light
    janela_r((-2.35, YB - .03, 2.05), .86, .66, cor='#7A4A30', forca=dict(dia=1.7, noite=.35, alba=1.9)[hora], ceu_=dict(dia='#CFE8FA', noite='#5A74C8', alba='#FFC890')[hora])
    # shelf with jars, workbench, plaster patch, tools: he is fixing the place
    w = MADR('#A8693E', 1.5); [caixa('prat', (1.5, .30, .05), (-2.35, YB - .16, z), w, bis=.012, eixo=0) for z in (.62, 1.14)]; [caixa('pra', (.05, .28, 1.2), (-2.35 + s * .74, YB - .16, .58), w, bis=.01) for s in (-1, 1)]
    C = ('#C46A3A', '#8A9A5A', '#D8A24A', '#A84A34'); [jarro((-2.86 + i * .34, YB - .17, z + .025), .40 + .05 * ((i + int(z * 9)) % 3), C[(i + int(z * 7)) % 4], k=i + int(z * 5)) for z in (.62, 1.14) for i in range(4)]
    if plano_m: o = malha('reboco', [(1.35, YB - .045, .0), (3.5, YB - .045, .0), (3.5, YB - .045, 2.86), (1.95, YB - .045, 2.86), (1.78, YB - .045, 2.3), (1.55, YB - .045, 1.9), (1.72, YB - .045, 1.4), (1.42, YB - .045, .9), (1.52, YB - .045, .5)], [tuple(range(9))], rocha('reboco', ('#EADCC2', '#F6EBD4', '#FFF8E8'), .7, .05, sujo='#D8C4A4')); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .03
    mesa_p((2.45, YB - .55, 0), 1.35, .62, .80, w); IN.barril((3.05, .55, 0), s=1.15); cil('balde', .17, .30, (2.2, YB - .55, .97), mat('zinco_b', '#A8B4C4', rug=.4, met=.6), r2=.20, n=30); cil('massa', .185, .02, (2.2, YB - .55, 1.11), mat('massa', '#F4EAD8', rug=.9), n=30)
    caixa('cx_f', (.5, .22, .20), (2.78, YB - .55, .93), mat('cx_f', '#D8402E', rug=.5), bis=.02); tubo('alca', [(2.62, YB - .55, 1.03), (2.62, YB - .55, 1.12), (2.94, YB - .55, 1.12), (2.94, YB - .55, 1.03)], .014, JO.ACO(), 8)
    e = MADR('#C89058', 1.5); [tubo('esc', [(1.05 + s * .20, YB - .55, 0), (1.05 + s * .17, YB - .06, 2.7)], .028, e, 8) for s in ()]
    [caixa('ninho', (.62, .50, .34), (-2.8 + i * .66, .95, .17), w, bis=.015, eixo=0) for i in range(2)]; [feno((-2.8 + i * .66, .95, .34), .30, .10, i, 46) for i in range(2)]
    pedras('entulho', np.c_[r.uniform(-.5, .55, 12), r.uniform(YB - .42, YB - .10, 12), np.zeros(12)][np.r_[0:12]] * [1.6, 1, 1], r.uniform(.03, .075, 12), 4, 1, pal=['#D8B27E', '#C49A68', '#EACB98'])
    return B_
# ---------------------------------------------------------------- outside: fairy chimneys, houses, yard
def chamine(p, h=9., r=2.2, seed=1, portas=2):
    """fairy chimney: cone of soft rock with a dark hat, little doors and windows"""
    v = vazio('cham', p); m = rocha('cone', ('#D8AC7A', '#ECCDA0', '#F8E6C4'), .22, .25, cam=.55, sujo='#B88A5E'); m2 = rocha('chap', ('#7A5442', '#9A6E54', '#B88C6C'), .4, .3, sujo='#5A3A30'); g = rg(seed); P = []; n = 26; ns = 34; a = np.linspace(0, 2 * np.pi, ns, endpoint=False); f1, f2 = g.uniform(0, 6, 2)
    def cone(Z, R, mt):
        V = np.concatenate([np.c_[(ri * (1 + .10 * np.sin(3 * a + f1 + z * .35) + .06 * np.sin(5 * a + f2 - z * .6))) * np.cos(a), (ri * (1 + .10 * np.sin(3 * a + f1 + z * .35) + .06 * np.sin(5 * a + f2 - z * .6))) * np.sin(a), np.full(ns, z)] for z, ri in zip(Z, R)]); I = np.arange(len(Z) * ns).reshape(len(Z), ns); J = np.roll(I, -1, 1); malha('cone', V, np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4), mt, liso=True, pai=v)
    u = np.linspace(0, 1, n); cone(-.4 + u * h * .84, r * (1.12 - .80 * u ** .8) * (1 + .05 * np.sin(u * 19 + f1)), m); t = np.linspace(0, 1, 12); cone(h * .80 + t * h * .24, r * (.46 * np.sin(np.pi * (.16 + .84 * t)) ** .7 + .001), m2)
    for i in range(portas):   # openings on the side of the viewer (-y)
        z = .0 if i == 0 else h * (.18 + .15 * i); w = .42 if i == 0 else .26; hh = 1.1 if i == 0 else .5; b = g.uniform(-.35, .35); R = r * (1.12 - .80 * (z / (h * .84)) ** .8) * 1.12; P = [(math.sin(b) * R + w * x, -math.cos(b) * R * 1.0 - .03, z + hh * zz) for x, zz in ((-1, 0), (1, 0), (1, .6), (.7, .88), (0, 1), (-.7, .88), (-1, .6))]; malha('ab', P, [tuple(range(7))], mat('escuro_c', '#4A2E28', rug=1., esp=0.), pai=v)
    return v
def casa_t(p, w=4., d=4., h=3., rot=0., seed=1, porta_=(-.7,), jan=((.9, 1.5),), cor_p='#3E8AA8'):
    """flat-roofed stone house with an arched door; front face at local y = -d/2"""
    v = vazio('casa_t', p); v.rotation_euler = (0, 0, rot); m = rocha('pedra_c', ('#C89E6E', '#E2C294', '#F4DEB6'), 1., .2, mundo_=False); r = rg(seed); z = 0.; y = -d / 2; caixa('corpo', (w - .1, d - .1, h), (0, 0, h / 2), m, pai=v, bis=0)
    while z < h - .05:
        a = min(.36, h - z); x = -w / 2 - r.uniform(0, .3)
        while x < w / 2 - .01:
            l_ = r.uniform(.5, .95); x1 = min(x + l_, w / 2); x1 = w / 2 if w / 2 - x1 < .25 else x1; u = max(x, -w / 2)
            if x1 - u > .05: caixa('bl', (x1 - u - .014, .16, a - .014), ((u + x1) / 2, y, z + a / 2), m, (0, 0, r.normal(0, .006)), pai=v, bis=.02)
            x = x1
        z += a
    for s in (-1, 1): caixa('lado', (.14, d, h), (s * w / 2, 0, h / 2), m, pai=v, bis=.02)
    caixa('beira', (w + .34, d + .34, .20), (0, 0, h + .08), rocha('beira', ('#A87A50', '#C49A6C', '#E0BC8C'), 1., .1, mundo_=False), pai=v, bis=.03); [cil('tora', .075, .5, (x, y - .16, h - .16), VIGA(), (math.pi / 2, 0, 0), 14, pai=v) for x in np.arange(-w / 2 + .35, w / 2, .62)]
    b = MADR(cor_p, 1.6)
    for x in porta_:
        A = [(x + .48 * math.cos(a), 1.42 + .48 * math.sin(a)) for a in np.linspace(0, math.pi, 14)] + [(x - .48, 0), (x + .48, 0)]; malha('pt', [(u, y - .10, zz) for u, zz in A], [tuple(range(16))[::-1]], b, [(u, zz) for u, zz in A][::-1], pai=v); [caixa('aro', (.16, .16, .26), (x + .57 * math.cos(a), y - .08, 1.42 + .57 * math.sin(a)), m, (0, -a + math.pi / 2, 0), pai=v, bis=.02) for a in np.linspace(0, math.pi, 9)]; [caixa('aro', (.17, .16, .46), (x + s * .57, y - .08, .24 + i * .47), m, pai=v, bis=.02) for s in (-1, 1) for i in range(3)]; esfera('mac', .04, (x + .32, y - .13, .95), JO.LATAO(), v, 12)
    for x, zz in jan: caixa('jv', (.58, .05, .66), (x, y - .07, zz), mat('jan_n', '#5A86A8', rug=.15, esp=.8, emi=.10), pai=v, bis=0); [caixa('jm', (.05, .06, .72), (x + s * .29, y - .10, zz), b, pai=v, bis=.01, eixo=2) for s in (-1, 0, 1)]; [caixa('jm', (.66, .06, .05), (x, y - .10, zz + s * .33), b, pai=v, bis=.01, eixo=0) for s in (-1, 1)]; caixa('pei', (.80, .18, .07), (x, y - .12, zz - .38), m, pai=v, bis=.015)
    return v
SECO = ('#8E7040', '#B0925A', '#CDB27C', '#E6D2A4')
def vale(giro=20, seed=1, perto=()):
    """dry valley full of fairy chimneys; ground z = 0"""
    ceu(giro, .70, '#C89E6E'); t = terreno(lambda X, Y: np.clip((np.hypot(X, Y) - 26) / 30, 0, 1) * (1.2 * np.sin(X * .05 + 1) + .8 * np.cos(Y * .06)), cores=SECO, foco=(0, 3.)); longe(-2); r = rg(seed)
    for i in range(20): a = r.uniform(.28, math.pi - .28); d = r.uniform(26, 78); chamine((d * math.cos(a), d * math.sin(a), 0), r.uniform(6, 14) * (1 + d / 160), r.uniform(1.9, 3.4), i + 3, 3)
    for i, (x, y, h, k) in enumerate(perto): chamine((x, y, 0), h, k, i + 40, 3)
    seixos((-6, 6, -4, 7), 420, seed, ('#C8A878', '#E0C696', '#A8845A', '#F0DCB4')); tufos((-7, 7, 2.5, 8), 70, seed, (.10, .26), ('#A89A4A', '#C8B460', '#8A9A4E', '#DCC87A'))
def muro_s(x0, x1, y, h=.85, seed=2):
    """dry stone wall along x"""
    r = rg(seed); P = []; T_ = []
    for z in np.arange(0, h - .05, .15): xs = np.arange(x0 + r.uniform(0, .1), x1, .25); P += [(x + r.normal(0, .03), y + r.normal(0, .06), z) for x in xs]; T_ += list(r.uniform(.12, .17, len(xs)))
    return pedras('muro_s', np.array(P), np.array(T_), seed, 2, pal=['#D8B27E', '#C49A68', '#EACB98', '#B88E60', '#E2C89C'], ach=(.6, .85), irr=(.25, .10))
def galinheiro(p, rot=0.):
    """hen house with a ramp"""
    v = vazio('gal', p); v.rotation_euler = (0, 0, rot); m = MADR('#D8683A', 1.6); b = MADR('#F4E6C8', 1.5); [caixa('tb', (.20, .05, 1.0), (-.8 + i * .205 + .1, -.55, .95), m, pai=v, bis=.008, eixo=2) for i in range(8) if i not in (3, 4)]; caixa('tb2', (.42, .05, .38), (.02, -.55, 1.26), m, pai=v, bis=.008); caixa('esc', (.40, .04, .62), (.02, -.50, .76), PRETO_(), pai=v, bis=0); [caixa('ld', (.05, 1.1, 1.0), (s * .82, 0, .95), m, pai=v, bis=.01, eixo=1) for s in (-1, 1)]; caixa('ch', (1.7, 1.15, .06), (0, 0, .43), b, pai=v, bis=.01, eixo=0); [caixa('pe', (.08, .08, .45), (sx * .76, sy * .5, .22), b, pai=v, bis=.01) for sx in (-1, 1) for sy in (-1, 1)]
    for s in (-1, 1): caixa('tel', (1.16, 1.5, .06), (s * .50, 0, 1.72), MADR('#6A8A9A', 1.4), (0, s * .52, 0), pai=v, bis=.012, eixo=1)
    malha('ti', [(-.82, -.55, 1.44), (.82, -.55, 1.44), (0, -.55, 1.96)], [(0, 1, 2)], m, [(0, 0), (1, 0), (.5, .5)], pai=v); caixa('ramp', (.34, 1.05, .04), (.02, -1.03, .22), b, (.42, 0, 0), pai=v, bis=.01, eixo=1); [caixa('deg', (.34, .04, .03), (.02, -.68 - i * .19, .37 - i * .085), m, (.42, 0, 0), pai=v, bis=.005) for i in range(5)]
    return v
def patio(q0, q1, giro=20, varal=True):
    """farm yard: stone house on the left, dry stone wall at the back, hen house on the right, fairy chimneys behind"""
    vale(giro, 2, ((-7.5, 15, 9.5, 2.6), (3.6, 17, 11.5, 3.0), (9.5, 14, 8., 2.4), (-1.6, 24, 13., 3.4))); casa_t((-4.7, 5.6, 0), 4.6, 4.2, 3.1, .30, 2, (.6,), ((-1.1, 1.55), (1.75, 1.55))); muro_s(-2.4, 6.5, 4.6, .85); galinheiro((2.35, 3.2, 0), -.30)
    N.arvore((6.6, 6.4, 0), 1.6, 5); feno((3.9, 2.4, 0), .55, .30, 4, 90); IN.barril((-2.05, 2.7, 0), s=1.15)
    if varal: pass
def vila_a(q0, q1, giro=30, longe_=True):
    """the old village: cave doors in fairy chimneys and stone houses along a dirt street (+y)"""
    vale(giro, 6, ((-6.6, 8.5, 9., 2.6), (6.4, 10.5, 11., 2.9), (-5.6, 17, 12., 3.0), (5.4, 19, 9.5, 2.6)))
    casa_t((-5.0, 3.2, 0), 4.2, 4., 3.0, math.pi / 2, 3, (-.6,), ((.95, 1.5),), '#A8583A'); casa_t((5.1, 4.6, 0), 4.4, 4., 3.2, -math.pi / 2, 5, (.7,), ((-.95, 1.6),), '#5A8A4A'); casa_t((-5.4, 13., 0), 4.2, 4., 2.8, math.pi / 2, 8, (.2,), (), '#8A6A3A')
    [jarro((x, y, 0), .8, c, k=k) for x, y, c, k in ((-2.5, 1.5, '#C46A3A', 0), (-2.35, 2.2, '#D8A24A', 1), (2.7, 2.6, '#A84A34', 0))]; saco_g((2.6, 3.5, 0), 1.1)
def tigela(p, s=1.):
    """bowl of soup with a wooden spoon"""
    v = vazio('tig', p); v.scale = (s,) * 3; torno('tg', [(.001, 0), (.10, 0), (.12, .02), (.22, .12), (.245, .19), (.225, .19), (.20, .13), (.001, .06)], (0, 0, 0), BARRO('#3E7A9A'), n=40, pai=v); torno('tf', [(.243, .15), (.250, .165), (.246, .18)], (0, 0, 0), BARRO('#F4E6C8'), n=40, pai=v); torno('sp', [(.001, .155), (.215, .155)], (0, 0, 0), mat('sopa', '#F08A3E', rug=.3), n=40, pai=v); r = rg(3); [esfera('leg', (.030, .030, .018), (.15 * r.random() * math.cos(a), .15 * r.random() * math.sin(a), .158), mat('leg%d' % (i % 2), ('#5EA84A', '#F4D23E')[i % 2], rug=.6), v, 10) for i, a in enumerate(np.arange(9) * .7)]; return v
# ---------------------------------------------------------------- inside the rock
def tubo_r(nome, L_, prof, m, ruga=.07, seed=1, pai=None, fim=False, chao_m=None):
    """rock-cut passage: L_ = [(centre x, y, z floor, half width, height)] along the way; arched section with chiselled bumps"""
    n = 26; V = []; r = rg(seed); L_ = np.array(L_, float); g = np.linspace(0, 1, n); f = r.uniform(0, 6, 4)
    for j, (x, y, z, w, h) in enumerate(L_):
        for i in range(n):
            if i <= 6: px, pz = -w + 2 * w * i / 6., 0.
            else: a = math.pi * (i - 6) / (n - 6 + 0.); e = 2.6; px, pz = w * abs(math.cos(a)) ** (2 / e) * (1 if math.cos(a) > 0 else -1), h * (.02 + .98 * abs(math.sin(a)) ** (2 / e))
            b = ruga * (math.sin(px * 5 + j * .9 + f[0]) + math.sin(pz * 4 + j * 1.3 + f[1]) + .8 * math.sin(j * 2.1 + i * 1.7 + f[2])) * .5 if i > 6 else .01 * math.sin(j * 1.9 + i); k = 1 + b / max(w, .2); V.append((x + px * k, y, z + pz * (1 + b / h * .6) + (b if i <= 6 else 0)))
    m_ = len(L_); F_ = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m_ - 1) for i in range(n)]; mi = [1 if i < 6 else 0 for j in range(m_ - 1) for i in range(n)]
    if fim: F_ = [list(q) for q in F_] + [list(range((m_ - 1) * n, m_ * n))]; mi.append(0); return malha(nome, V, F_, None, liso=False, mats=[m, chao_m or m], mi=mi, pai=pai)
    return malha(nome, V, np.array(F_), None, liso=True, mats=[m, chao_m or m], mi=mi, pai=pai)
def pedra_roda(p, R=.86, esp=.34, rolar=None, q0=0, q1=1, rot=0.):
    """the giant round stone door; rolar(q) = metres rolled along +x"""
    e = vazio('eixo', p); e.rotation_euler = (0, 0, rot); v = vazio('roda', (0, 0, R), e); m = rocha('pedra_r', ('#8E8078', '#B4A498', '#D6C8B8'), 1.4, .5, mundo_=False, sujo='#6A5C58')
    torno('rd', [(.10, -esp / 2), (R * .55, -esp / 2 - .01), (R - .06, -esp / 2 + .01), (R, -esp / 2 + .07), (R, esp / 2 - .07), (R - .06, esp / 2 - .01), (R * .5, esp / 2 + .01), (.10, esp / 2), (.10, -esp / 2)], (0, 0, 0), m, (math.pi / 2, 0, 0), 60, pai=v); esfera('fr', (.105, .02, .105), (0, 0, 0), PRETO_(), v, 16); r = rg(5); [esfera('lsc', (r.uniform(.03, .06), .012, r.uniform(.02, .05)), (d * math.cos(a), -esp / 2 - .004, d * math.sin(a)), mat('lasca', '#6E625C', rug=1.), v, 10) for a, d in [(r.uniform(0, 6.28), r.uniform(.25, .75) * R) for _ in range(14)]]
    if rolar: chaves(v, 'location', [(q, (rolar(q), 0, R)) for q in range(q0 - 2, q1 + 3)]); v.rotation_mode = 'XYZ'; chaves(v, 'rotation_euler', [(q, (0, rolar(q) / R, 0)) for q in range(q0 - 2, q1 + 3)])
    return v
def tocha_p(p, forca=60, lado=1):
    """oil lamp in a wall niche"""
    torno('lm', [(.001, 0), (.06, 0), (.085, .03), (.07, .06), (.001, .05)], p, BARRO('#B86A42'), n=20); esfera('lc', (.022, .022, .055), (p[0], p[1], p[2] + .105), mat('chama_v', '#FFC04A', emi=6.), None, 12); return luz((p[0], p[1] - .22, p[2] + .22), forca, '#FFB05A', .12)
# ---------------------------------------------------------------- the city cut open
ACESO = {}
def mat_int(k):
    """inside walls of floor k; they glow a little so that far rooms can be read"""
    m = rocha('int_%02d' % k, ('#B87842', '#DCA05E', '#F6CC8C'), .8, .6, sujo='#8A5430', emi=.20); return m
def _cela(x0, x1, k, mt, mf, seed, prof=2.6):
    """one room: cut face with an arched opening, vault behind it. returns (centre x, half width, floor z, height)"""
    z0 = -PISO * (k + 1); z1 = z0 + PISO; zc = z0 + .34; r = rg(seed); w = (x1 - x0) / 2 - r.uniform(.24, .36); cx = (x0 + x1) / 2 + r.uniform(-.05, .05); h = r.uniform(2.15, 2.36); n = 30; f = r.uniform(0, 6, 3)
    A = [(cx - w + 2 * w * i / 7., zc + .02 * math.sin(i * 2 + f[0])) for i in range(8)] + [(cx + w * abs(math.cos(a)) ** .72 * (1 if math.cos(a) > 0 else -1) * (1 + .02 * math.sin(a * 7 + f[1])), zc + h * abs(math.sin(a)) ** .72 * (1 + .02 * math.sin(a * 9 + f[2]))) for a in np.linspace(0, math.pi, n - 6)[1:-1]]
    N_ = len(A); B_ = []
    for x, z in A:   # point on the border of the cell in the same direction
        dx, dz = x - (x0 + x1) / 2, z - (z0 + z1) / 2; t = min((x1 - x0) / 2 / max(abs(dx), 1e-6), PISO / 2 / max(abs(dz), 1e-6)); B_.append(((x0 + x1) / 2 + dx * t, (z0 + z1) / 2 + dz * t))
    V = [(x, YF, z) for x, z in A] + [(x, YF, z) for x, z in B_]; F_ = [(i, (i + 1) % N_, N_ + (i + 1) % N_, N_ + i) for i in range(N_)]
    for i in range(N_):   # corners
        a, b = B_[i], B_[(i + 1) % N_]
        if abs(a[0] - b[0]) > 1e-4 and abs(a[1] - b[1]) > 1e-4:
            c_ = min(((x, z) for x in (x0, x1) for z in (z0, z1)), key=lambda p: math.hypot(p[0] - (a[0] + b[0]) / 2, p[1] - (a[1] + b[1]) / 2)); V.append((c_[0], YF, c_[1])); F_.append((N_ + i, N_ + (i + 1) % N_, len(V) - 1))
    malha('face', V, F_, mf); D_ = np.linspace(0, prof, 7); V = []
    for j, d in enumerate(D_): s = 1 - .10 * (d / prof) ** 2; V += [(cx + (x - cx) * s + .03 * math.sin(j * 2 + i) * (i > 8) * (j > 0), YF + d, zc + (z - zc) * s + .03 * math.sin(j * 1.7 + i * 2) * (i > 8) * (j > 0)) for i, (x, z) in enumerate(A)]
    F_ = [[j * N_ + i, j * N_ + (i + 1) % N_, (j + 1) * N_ + (i + 1) % N_, (j + 1) * N_ + i] for j in range(6) for i in range(N_)] + [list(range(6 * N_, 7 * N_))]; malha('int', V, F_, mt); return cx, w, zc, h
def _nicho(x, z, y, w=.34, h=.5): malha('nic', [(x + w * a, y, z + h * b) for a, b in ((-1, 0), (1, 0), (1, .55), (.7, .85), (0, 1), (-.7, .85), (-1, .55))], [tuple(range(7))], mat('nicho', '#5E3420', rug=1., esp=0.))
def mobilia(tipo, cx, w, z, seed=0, det=True):
    """furniture of one room"""
    r = rg(seed); C = ('#C46A3A', '#D8A24A', '#A84A34', '#8A9A5A'); yb = YF + 2.3; pd = rocha('banco_p', ('#C08A54', '#DDAE74', '#F2CE98'), 1.5, .3, sujo='#8A5A34')
    if tipo == 'cozinha':
        tandoor((cx - w * .45, YF + 1.15, z), 1.0); caixa('bc', (w * .9, .5, .72), (cx + w * .46, YF + 1.7, z + .36), pd, bis=.03); [jarro((cx + w * (.12 + .22 * i), YF + 1.65, z + .72), .62, C[i % 4], k=i) for i in range(4)]; tubo('vr', [(cx - w * .2, YF + 1.9, z + 1.72), (cx + w * .75, YF + 1.9, z + 1.72)], .02, VIGA(), 8)
        for i in range(4): x = cx - w * .05 + i * .42; tubo('gc', [(x, YF + 1.9, z + 1.72), (x, YF + 1.9, z + 1.46)], .009, JO.ACO(), 6); torno('pan', [(.001, 0), (.10, .01), (.14, .06), (.15, .16), (.135, .16), (.001, .05)], (x, YF + 1.9, z + 1.30), mat('cobre', '#D8803E', rug=.3, met=.7, esp=.6), n=26)
    elif tipo == 'estabulo':
        for s in (-.55, .5): caixa('mj', (w * .62, .42, .34), (cx + s * w, YF + 1.95, z + .30), MADR('#A8693E', 1.4), bis=.02, eixo=0); feno((cx + s * w, YF + 1.95, z + .48), .42, .20, seed + 3, 60)
        feno((cx - w * .1, YF + 1.6, z), .8, .12, seed, 80); [tubo('cg', [(cx + x, YF + 1.75, z + a), (cx + x, YF + 1.75, z + a + .01)], .01, VIGA(), 6) for x, a in ()]
    elif tipo == 'igreja':
        for s in (-1, 1): torno('col', [(.20, 0), (.20, .10), (.14, .16), (.125, .5), (.125, 1.45), (.20, 1.60), (.22, 1.75)], (cx + s * w * .55, YF + 1.35, z), pd, n=26); vela((cx + s * .42, YF + 1.75, z + .84), .18); vela((cx + s * .26, YF + 1.75, z + .84), .12)
        caixa('alt', (1.15, .5, .80), (cx, YF + 1.85, z + .40), pd, bis=.03); caixa('pn', (1.2, .56, .05), (cx, YF + 1.85, z + .82), mat('pano_v', '#B8303A', rug=.9), bis=.01); caixa('cz', (.07, .06, .52), (cx, YF + 2.05, z + 1.16), JO.LATAO(), bis=.01); caixa('cz', (.30, .06, .07), (cx, YF + 2.05, z + 1.24), JO.LATAO(), bis=.01); luz((cx, YF + 1.3, z + 1.3), 20, '#FFC070', .2)
    elif tipo == 'escola':
        caixa('ml', (w * 1.25, .42, .10), (cx - w * .18, YF + 1.05, z + .52), pd, bis=.02); [caixa('mk', (.3, .34, .48), (cx - w * .18 + s * w * .45, YF + 1.05, z + .24), pd, bis=.02) for s in (-1, 1)]; caixa('bl', (w * 1.2, .26, .30), (cx - w * .18, YF + 1.62, z + .15), pd, bis=.02); caixa('lousa', (1.0, .05, .72), (cx + w * .62, YF + 2.0, z + 1.32), mat('lousa', '#2E5A4A', rug=.8), bis=.01); INT.moldura((cx + w * .62, YF + 1.97, z + 1.32), 1.0, .72, .05)
    elif tipo == 'jarros': [jarro((cx - w * .72 + i * w * .36, YF + 1.5 + .35 * (i % 2), z), 1.25 + .25 * ((i + seed) % 2), C[(i + seed) % 4], k=i + seed) for i in range(5)]
    elif tipo == 'cama':
        for s in (-.5, .5): caixa('cm', (w * .8, .9, .34), (cx + s * w, YF + 1.7, z + .17), pd, bis=.04); caixa('cb', (w * .76, .86, .12), (cx + s * w, YF + 1.68, z + .40), mat('cob%d' % ((seed + (s > 0)) % 4), ('#C8403A', '#3E7AA8', '#E0A03A', '#5E8A4A')[(seed + (s > 0)) % 4], rug=.95), bis=.05); esfera('tv', (.17, .24, .09), (cx + s * w - w * .28, YF + 1.68, z + .49), mat('trav', '#F6EEDC', rug=.9), None, 14)
    elif tipo == 'prensa': torno('tina', [(.62, 0), (.70, .1), (.72, .55), (.64, .55), (.60, .4), (.001, .38)], (cx - w * .3, YF + 1.5, z), MADR('#9A5E38', 1.4), n=36); torno('vin', [(.001, .46), (.62, .46)], (cx - w * .3, YF + 1.5, z), mat('uva', '#7A2A5E', rug=.3), n=30); [IN.barril((cx + w * (.35 + .32 * i), YF + 1.7, z), s=1.1) for i in range(2)]
    elif tipo == 'graos': esfera('mg', (w * .52, .7, .62), (cx - w * .3, YF + 1.6, z), mat('grao', '#F0C050', rug=.95), None, 26); [saco_g((cx + w * (.35 + .28 * i), YF + 1.4 + .3 * (i % 2), z), 1.15) for i in range(2)]
    elif tipo == 'mesa': mesa_p((cx, YF + 1.4, z), 1.5, .6, .62); [banquinho((cx + s * 1.05, YF + 1.4, z), .36) for s in (-1, 1)]; [jarro((cx - .4 + .4 * i, YF + 1.4, z + .65), .34, C[i], k=i) for i in range(3)]
    elif tipo == 'vinho': [torno('dol', [(.001, 0), (.28, 0), (.46, .3), (.50, .75), (.38, 1.15), (.24, 1.28), (.28, 1.36), (.22, 1.36), (.001, 1.2)], (cx - w * .6 + i * w * .6, YF + 1.6, z), BARRO(C[(i + seed) % 3]), n=30) for i in range(3)]
def cidade_c(q0, q1, pisos=range(NF), topo=True, luzes=None, forte=60., so=None, muitas=True, giro=25, ceu_=True):
    """the whole city under the yard, cut open at y = 0. luzes(k, q) = 0..1 light of floor k (animated); so = floors with real lamps"""
    if ceu_: ceu(giro, .62, '#C89E6E')
    else: mundo('ceu4_dia', amb='#E0C8C0', forca=.55, chao='#A87860'); sol((.35, .80, -.50), 2.2, '#FFE8C8')
    mf = rocha('corte_r', ('#A87850', '#C89C6C', '#E6C494'), .55, .35, sujo='#8A5E40', cam=.32); so = range(NF) if so is None else so
    for k in pisos:
        mt = mat_int(k)
        for i, (x0, x1, tipo) in enumerate(celas(k, muitas)):
            cx, w, z, h = _cela(x0, x1, k, mt, mf, k * 7 + i); mobilia(tipo, cx, w, z, k * 5 + i)
            if tipo not in ('igreja', 'escola', 'cozinha'): [_nicho(cx + s * w * .5, z + 1.25, YF + 2.46, .22, .42) for s in (-1, 1)]
            esfera('lpd', (.05, .05, .07), (cx, YF + .9, z + h - .42), mat('lampada_c', '#FFD890', emi=5.) if luzes is None else mat('lampada_%d' % k, '#FFD890', emi=5.), None, 12); tubo('lpc', [(cx, YF + .9, z + h - .36), (cx, YF + .9, z + h + .1)], .012, JO.PRETO(), 6)
            if k in so:
                L = luz((cx, YF + .55, z + h - .55), forte * w / 2., '#FFC47E', .25)
                if luzes: [(setattr(L.data, 'energy', forte * w / 2. * luzes(k, q)), L.data.keyframe_insert('energy', frame=q)) for q in range(q0 - 2, q1 + 3)]
        if luzes:
            for m_, e_ in ((mt, .20), (bpy.data.materials['lampada_%d' % k], 5.)): i_ = m_.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; [(setattr(i_, 'default_value', e_ * luzes(k, q)), i_.keyframe_insert('default_value', frame=q)) for q in range(q0 - 2, q1 + 3)]
        # rest of the rock beside the rooms
        L_ = celas(k, muitas); xa, xb = min(c[0] for c in L_), max(c[1] for c in L_); z0 = -PISO * (k + 1)
        for a, b in ((-70, xa), (xb, 70)): malha('face_l', [(a, YF, z0), (b, YF, z0), (b, YF, z0 + PISO), (a, YF, z0 + PISO)], [(0, 1, 2, 3)], mf)
    ks = list(pisos); zt, zb = -PISO * ks[0], -PISO * (ks[-1] + 1)
    if ks[-1] == NF - 1: malha('fundo_l', [(-70, YF, zb - 60), (70, YF, zb - 60), (70, YF, zb), (-70, YF, zb)], [(0, 1, 2, 3)], mf)
    # air shaft: half pipe from the last floor to the yard
    a = np.linspace(0, math.pi, 13); xc, R = (POCO[0] + POCO[1]) / 2, (POCO[1] - POCO[0]) / 2; Z = np.arange(zb, zt + .01, .5); V = [(xc - R * math.cos(t), YF + R * 1.2 * math.sin(t) + .02 * math.sin(z * 9 + t * 7), z) for z in Z for t in a]; I = np.arange(len(Z) * 13).reshape(len(Z), 13); malha('poco', V, np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4), rocha('poco_m', ('#8A7A7A', '#B0A09A', '#D2C4B4'), .8, .8, sujo='#6A5A5E', emi=.14), liso=True)
    caixa('poco_f', (R * 2 + .3, R * 2.6, .2), (xc, YF + R * 1.3, zb - .08), mf, bis=0)
    if topo:
        V = [(-70, YF, 0), (POCO[0], YF, 0), (POCO[0], YF + 1.3, 0), (POCO[1], YF + 1.3, 0), (POCO[1], YF, 0), (70, YF, 0), (70, 120, 0), (-70, 120, 0)]; malha('sup', V, [(0, 1, 2, 7), (2, 3, 6, 7), (3, 4, 5, 6)], chao4('patio', SECO, 1., cascalho=.8, racha=.2, neb=('#CFE2F2', 80, 800, .7)), [(x, y) for f_ in ((0, 1, 2, 7), (2, 3, 6, 7), (3, 4, 5, 6)) for x, y in [(V[i][0], V[i][1]) for i in f_]]); longe(-2); r = rg(4)
        for i, (x, y, h, k) in enumerate(((-9.5, 9, 9., 2.5), (-15, 16, 12., 3.), (9.5, 11, 10., 2.7), (16, 14, 12, 3.2), (1.5, 26, 14., 3.6), (-5, 32, 15, 3.6), (24, 30, 15, 3.8), (-26, 28, 14, 3.6), (12, 40, 17, 4))): chamine((x, y, 0), h, k, i + 40, 3)
        casa_t((-1.6, 3.1, 0), 5.2, 4., 3.0, 0, 2, (-.9,), ((.9, 1.5), (-2.1, 1.5))); galinheiro((5.6, 2.0, 0), .1); N.arvore((8.6, 3.6, 0), 1.6, 5); muro_s(-9, -5, 3.0, .8, 3); torno('boca_p', [(R + .02, 0), (R + .02, .42), (R + .24, .44), (R + .28, 0)], (xc, YF + .72, 0), PAREDE(), n=30)
