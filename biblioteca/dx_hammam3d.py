# dx_hammam3d.py : island jail: steaming bath hall (wooden tubs, red hot taps, plugged cold taps, copper boiler), room of the jailer with a door to the sea, cell behind bars, rocky shore at night with a city far away, front of the jail over the sea
from prisao3d import *
from prisao3d import _blocos
from aviao3d import _liso
from elevador3d import mtex_
from dx_khirki3d import cama_k, TAB, REB, tinge, lombo
from caneta3d import relogio_p
from hotel3d import azulejo
from moeda3d import xadrez_p
from navio3d import mar
from praia3d import pato
from dx_chai3d import chaleira, copo_v
from dx_hammam_medidas import *
import dx_hammam_medidas as HM
m_ = lambda nome, cor, **k: mat('hm_' + nome, cor, **dict(dict(rug=.5, esp=.45), **k))
COBRE = lambda: m_('cobre', '#D8743E', rug=.28, met=.55, esp=.8, emi=.04); LAT = lambda: m_('latao', '#F0B640', rug=.28, met=.5, esp=.8, emi=.05); FER = lambda: m_('ferro', '#4A4E66', rug=.5, met=.4)
VERM, AZUL = lambda: m_('verm', '#F0382E', rug=.35, esp=.6, emi=.10), lambda: m_('azul', '#2E8CF0', rug=.35, esp=.6, emi=.12)
ESPU = lambda: m_('espuma', '#FFFFFF', rug=.6, esp=.4, emi=.16)
# ---------------------------------------------------------------- tubs
def agua_t(nome, a, b):
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); n = s.ru(s.tc.outputs['Object'], 5., 4, .6, .6); s.relevo(n, .5, .03); return s.fim(s.mi(s.fx(n, .35, .68), a, b), .12, .7)
def tina(p, seed=0, espuma=True, fria=False, pai=None):
    """round wooden tub with two brass hoops, water, foam with a hole for somebody who sits in it. fria = ice water with cubes"""
    v = vazio('tina', (p[0], p[1], 0), pai); w = [TAB('tinaa', '#C07A44', .7), TAB('tinab', '#D8965A', .7)]; n = 20
    for i in range(n):
        a = 2 * PI * i / n; o = caixa('adu', (2 * PI * (RT - .02) / n + .012, .05, HTB + (.05 if i % (n // 2) == 0 else 0)), ((RT - .035) * math.cos(a), (RT - .035) * math.sin(a), (HTB + (.05 if i % (n // 2) == 0 else 0)) / 2), w[i % 2], (-.07 * 0, 0, a + PI / 2), pai=v, bis=.012, eixo=2)
    for z in (.13, .47): torno('aro', [(RT - .012, z - .030), (RT + .016, z - .030), (RT + .016, z + .030), (RT - .012, z + .030)], (0, 0, 0), LAT(), n=44, pai=v)
    cil('ag', RT - .06, .03, (0, 0, ZAG), agua_t('hm_agf', '#7AD0F4', '#D6F4FF') if fria else agua_t('hm_agq', '#4CC0CE', '#9AE6E4'), n=40, pai=v); r = rg(seed + 3)
    if espuma:
        k = 74; a = r.uniform(0, 2 * PI, k); d = r.uniform(.27, RT - .05, k); o = pedras('esp', np.c_[d * np.cos(a), d * np.sin(a), ZAG + .05 + .07 * r.random(k)], r.uniform(.055, .115, k), seed, 2, mat_=ESPU(), ach=(.8, 1.), irr=(.10, .04)); o.parent = v
        k = 7; a = r.uniform(-2.9, -.2, k); o = pedras('esp2', np.c_[(RT + .01) * np.cos(a), (RT + .01) * np.sin(a), r.uniform(.42, .60, k)], r.uniform(.05, .09, k), seed + 9, 2, mat_=ESPU(), ach=(.8, 1.), irr=(.10, .04)); o.parent = v
    if fria:
        g = m_('gelo', '#CFF0FF', rug=.08, esp=1., emi=.30)
        for i in range(17): a = i * 2.4; d = .30 + .17 * ((i * 7) % 5) / 5.; caixa('cubo', (.10, .10, .10), (d * math.cos(a), d * math.sin(a), ZAG + .045 + .02 * (i % 3)), g, tuple(r.uniform(-.6, .6, 3)), pai=v, bis=.015)
        for i in range(14): a = -2.9 + i * .2; cil('pin', .001, .10 + .08 * r.random(), (RT * math.cos(a), RT * math.sin(a), .40 - .04), g, n=8, r2=.022, pai=v)
    return v
def torneira(p, quente=True, s=1., rot=(0, 0, 0), pai=None, gira=None, q0=0, q1=1):
    """brass tap with a five-armed wheel, red or blue; front = -y, origin where it leaves the pipe"""
    v = vazio('torn', p, pai); v.scale = (s,) * 3; v.rotation_euler = rot; l = LAT(); c = VERM() if quente else AZUL(); cil('co', .045, .16, (0, -.08, 0), l, (PI / 2, 0, 0), 20, pai=v); tubo('bi', [(0, -.14, 0), (0, -.22, .0), (0, -.27, -.03), (0, -.275, -.11)], .034, l, 14, v); torno('bo', [(.034, 0), (.046, 0), (.046, -.03), (.034, -.03)], (0, -.275, -.10), l, n=20, pai=v); cil('ha', .018, .14, (0, -.13, .08), l, n=12, pai=v); w = vazio('vol', (0, -.13, .155), v); torno('vo', [(.085, -.016), (.108, -.016), (.108, .016), (.085, .016), (.085, -.016)], (0, 0, 0), c, n=30, pai=w); [caixa('ra', (.19, .024, .020), (0, 0, 0), c, (0, 0, a), pai=w, bis=.006) for a in np.arange(3) * PI / 3]; esfera('ce', .034, (0, 0, .01), c, w, 16)
    if gira: tomba(w, lambda q: ((0, -.13, .155), (0, 0, gira(q))), q0, q1)
    return v
def canos(q0=0, q1=1, gira=None):
    """hot pipe with red taps; under it the blue cold pipe: every tap is gone, a wooden plug and a pale ring are left"""
    vm = m_('canov', '#E8503C', rug=.4, esp=.5); az = m_('canoa', '#3E7EC0', rug=.45, esp=.5); y = YH - .11
    for z, m in ((ZV, vm), (ZZ, az)): cil('cn', .055, 5.3, (-.35, y, z), m, (0, PI / 2, 0), 20); [torno('fl', [(.055, -.03), (.085, -.03), (.085, .03), (.055, .03)], (x, y, z), LAT(), (0, PI / 2, 0), 22) for x in (-2.5, -.82, .82, 2.1)]
    tubo('sob', [(2.25, y, ZV), (2.6, y, ZV + .03), (2.95, y, ZV + .5), (3.10, y, ZV + .8)], .055, vm, 16)
    for i, x in enumerate(XN):
        torneira((x, y - .04, ZV), True, 1.25, gira=(lambda q, i=i: gira(q) if gira and i == 1 else .3 * i), q0=q0, q1=q1)
        cil('an', .095, .012, (x, y - .052, ZZ), m_('palido', '#A8D4F6', rug=.8), (PI / 2, 0, 0), 26); cil('tc', .050, .10, (x, y - .09, ZZ), TAB('rolha', '#C89A62', .8), (PI / 2, 0, 0), 18, r2=.036); [caixa('pf', (.014, .012, .014), (x + .072 * math.cos(a), y - .060, ZZ + .072 * math.sin(a)), FER(), pai=None, bis=0) for a in (.6, 2.2, 3.9, 5.4)]
def toalha_p(p, w=.52, h=.95, cor=('#FF6A3A', '#FFF6E8'), seed=0, pai=None):
    """striped towel that hangs on a hook"""
    nm = 'hm_tl' + cor[0]
    if nm not in bpy.data.materials: s = No(nm); X = s.sep(s.tc.outputs['Object']); k = s.fx(s.ma('SINE', s.ma('MULTIPLY', X[2], 34.)), -.1, .1); s.relevo(s.ru(s.tc.outputs['Object'], 70., 3), .5, .01); s.fim(s.mi(k, *cor), .95, .1)
    nx, nz = 13, 16; V = [(w * (u - .5) * (.42 + .58 * min(1, t * 2.4)), -.05 - .035 * math.cos(u * 15 + seed) * min(1, t * 2), -h * t) for t in np.linspace(0, 1, nz) for u in np.linspace(0, 1, nx)]; I = np.arange(nx * nz).reshape(nz, nx); o = malha('tl', V, np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4), bpy.data.materials[nm], liso=True, pai=pai); o.location = p; esfera('gc', .03, (p[0], p[1] - .03, p[2] + .01), LAT(), pai, 14); return o
def caldeira(p, s=1.):
    """big copper boiler with a fire under it, gauge, chimney"""
    v = vazio('cald', (*p, 0)); v.scale = (s,) * 3; c = COBRE(); tj = mtex_('ps_tij', 'tijolo', (.5, .5), alt='tijolo', fb=.4, rug=.9, tinta='#D89A84', cor_mul=1.25); caixa('bs', (1.15, 1.0, .62), (0, 0, .31), tj, pai=v, bis=.02); caixa('bc', (.50, .06, .34), (0, -.50, .30), FER(), pai=v, bis=.02); caixa('fg', (.40, .03, .24), (0, -.53, .30), emis('hm_fogo', '#FF7A1E', lambda q: 3.2 + .7 * math.sin(q * .5) + .4 * math.sin(q * 1.3)), pai=v, bis=0); [caixa('gr', (.022, .03, .26), (x, -.555, .30), FER(), pai=v, bis=0) for x in (-.13, 0, .13)]; luz((p[0], p[1] - .9, .45), 16, '#FF8A3A', .2)
    torno('cp', [(.001, .62), (.46, .62), (.52, .72), (.52, 1.55), (.44, 1.78), (.24, 1.92), (.10, 1.97), (.10, 2.3), (.001, 2.3)], (0, 0, 0), c, n=48, pai=v); [torno('fx', [(.52, z - .03), (.545, z - .03), (.545, z + .03), (.52, z + .03)], (0, 0, 0), LAT(), n=48, pai=v) for z in (.80, 1.46)]; [esfera('rb', .018, (.55 * math.cos(a), .55 * math.sin(a), z), LAT(), v, 8) for z in (.80, 1.46) for a in np.linspace(-2.9, -.2, 11)]; cil('chm', .10, 1.6, (0, 0, 3.0), FER(), n=20, pai=v)
    cil('mn', .15, .05, (-.10, -.52, 1.16), m_('mnb', '#FFF8EC', rug=.4), (PI / 2, 0, 0), 30, pai=v); torno('mna', [(.15, -.03), (.175, -.03), (.175, .035), (.15, .035)], (-.10, -.52, 1.16), LAT(), (PI / 2, 0, 0), 30, pai=v); caixa('mnp', (.016, .01, .12), (-.065, -.555, 1.19), VERM(), (0, .7, 0), pai=v, bis=0); return v
def hammam(q0, q1, frias=(), sem=(), gira=None, espuma=True, pat=('a',), canos_=True, tochas=True):
    """the bath hall of the jail. sem = tubs that are left out; frias = tubs with ice water"""
    mundo('ceu4_dia', amb='#C4D4F4', forca=.58, rot=150, chao='#D8B8A4'); sol((.52, .48, -.66), 2.6, '#FFE6B8')
    xadrez_p('hm_piso', -5, 5, -6, YH, .42, '#F2EADC', '#4AA6A4'); az = azulejo('hm_az', '#3FB0AE', '#56C2BC', '#CFEDE6', 5.2); re = _liso('hm_reb', '#F6E4BE', '#FFF0D2', .9)
    caixa('pb', (10, .2, 1.95), (0, YH + .1, .975), az, bis=0)
    JX = (-2.95, -1.45, .05, 1.55); wj, z0, z1 = .92, 2.30, 3.05; x = -5.
    for c in JX + (9.,): a, b = x, min(c - wj / 2, 5.); caixa('pt', (b - a, .2, 1.65), ((a + b) / 2, YH + .1, 1.95 + .825), re, bis=0); x = c + wj / 2
    for c in JX:
        caixa('pt', (wj, .2, z0 - 1.95), (c, YH + .1, (z0 + 1.95) / 2), re, bis=0); caixa('pt', (wj, .2, 3.6 - z1), (c, YH + .1, (3.6 + z1) / 2), re, bis=0); [cil('gd', .022, z1 - z0, (c + d, YH + .08, (z0 + z1) / 2), FER(), n=10) for d in (-.30, -.10, .10, .30)]; caixa('pj', (wj + .16, .30, .07), (c, YH + .04, z0 - .03), m_('soleira', '#C8785A', rug=.7), bis=.02)
    caixa('fx', (10, .05, .10), (0, YH - .02, 1.98), m_('faixa', '#F0943A', rug=.5), bis=.01); caixa('rp', (10, .05, .14), (0, YH - .02, .07), m_('faixa2', '#1E7A80', rug=.5), bis=.01)
    for s in (-1, 1): caixa('ld', (.2, 10, 1.95), (s * 4.3, -1.8, .975), az, bis=0); caixa('ld2', (.2, 10, 1.65), (s * 4.3, -1.8, 2.775), re, bis=0); caixa('lfx', (.05, 10, .10), (s * 4.18, -1.8, 1.98), m_('faixa', '#F0943A', rug=.5), bis=.01)
    caixa('tt', (10, 10, .1), (0, -1.8, 3.62), re, bis=0); [caixa('vg', (.18, 9.4, .20), (x, -1.5, 3.50), TAB('hmviga', '#8A5234', .6), bis=.02, eixo=1) for x in (-3.3, -1.1, 1.1, 3.3)]
    canos_ and canos(q0, q1, gira); caldeira(CALD, .95)
    [toalha_p((x, YH - .03, 1.80), seed=i, cor=(('#FF6A3A', '#FFF6E8'), ('#F2B62E', '#FFF6E8'), ('#FF6A3A', '#FFF6E8'))[i]) for i, x in enumerate((-3.75, -3.25, -2.75))]
    for k, p in TUBS.items():
        if k not in sem: tina(p, 'abcd'.index(k), espuma and k not in frias, k in frias)
    if 'a' in pat and 'a' not in sem: pato((TUBS['a'][0] - .30, TUBS['a'][1] - .40, ZAG + .17), -1.25, .098)
    for x, y in ((-1.1, 1.2), (1.6, 1.2)): tubo('fio', [(x, y, 3.5), (x, y, 2.86)], .010, FER(), 6); torno('aba', [(.03, .16), (.10, .12), (.24, .0), (.22, .0), (.09, .10)], (x, y, 2.72), m_('abaj', '#E8503C', rug=.4, esp=.5), n=30); esfera('lp', .07, (x, y, 2.70), mat('hm_lamp', '#FFE6A8', emi=7.), None, 16)
    luz((-.9, -2.6, 2.7), 130, '#FFF0DC', .9); luz((2.2, -1.6, 2.6), 74, '#FFE2BC', .7); luz((-2.4, 1.0, 2.6), 34, '#FFE2BC', .5); luz((1.9, 1.6, 2.7), 30, '#DCEBFF', .5)
# ---------------------------------------------------------------- cell behind bars
def grade_c(q0, q1, abre=lambda q: 0., x0=-2.7, x1=2.7, y=YG):
    """row of bars with a sliding door between x = -.62 and .62 (abre 0 shut .. 1 open) and a brass lock"""
    f = m_('grade', '#5E6C96', rug=.4, met=.35, esp=.6); [cil('bg', .024, 2.6, (x, y, 1.3), f, n=12) for x in np.arange(x0, x1 + .01, .18) if not -.66 < x < .66]; [caixa('tg', (x1 - x0 if z > 2.3 else 0, .06, .09), ((x0 + x1) / 2, y, z), f, bis=.01) for z in (2.45,)]
    for a, b in ((x0, -.66), (.66, x1)): [caixa('tg', (b - a, .05, .07), ((a + b) / 2, y, z), f, bis=.01) for z in (.10, 1.02)]
    [caixa('um', (.08, .08, 2.5), (s * .68, y, 1.25), f, bis=.01) for s in (-1, 1)]; d = vazio('pg'); [cil('bd', .024, 2.3, (x, y - .05, 1.2), f, n=12, pai=d) for x in (-.54, -.18, .18, .54)]; [caixa('td', (1.24, .05, .07), (0, y - .05, z), f, pai=d, bis=.01) for z in (.07, 1.02, 2.33)]; caixa('fe', (.20, .09, .26), (.52, y - .07, 1.12), LAT(), pai=d, bis=.02); tomba(d, lambda q: ((1.30 * abre(q), 0, 0), (0, 0, 0)), q0, q1); return d
# ---------------------------------------------------------------- night outside
def sheher(R=430., a0=.25, a1=2.9, n=70, seed=4, c=(0., 0.), z=-2.):
    """the free city far away over the water: dark houses full of lit windows"""
    r = rg(seed); V = []; F = []; W = []; G = []
    def quad(P, L_, K): k = len(L_); L_ += P; K.append((k, k + 1, k + 2, k + 3))
    for i in range(n):
        a = a0 + (a1 - a0) * (i + r.random()) / n; w = r.uniform(9, 20); h = r.uniform(9, 30) + 26 * r.random() ** 5; d = R + r.uniform(0, 40); u = np.array([-math.sin(a), math.cos(a)]); o = np.array(c) + d * np.array([math.cos(a), math.sin(a)]); A, B = o - u * w / 2, o + u * w / 2; quad([(*A, z), (*B, z), (*B, z + h), (*A, z + h)], V, F); o2 = np.array([math.cos(a), math.sin(a)]) * .8
        for x in np.arange(-w / 2 + 1.4, w / 2 - 1., 2.5):
            for y in np.arange(2., h - 1.5, 3.0):
                if r.random() < .55: p = o - o2 + u * x; quad([(*(p - u * .75), z + y), (*(p + u * .75), z + y), (*(p + u * .75), z + y + 1.5), (*(p - u * .75), z + y + 1.5)], W, G)
    malha('sh', V, np.array(F), m_('predios', '#28306E', rug=1., esp=0., emi=.25)); malha('shj', W, np.array(G), m_('janelas', '#FFC862', emi=3.4))
def rocha_n(): return bpy.data.materials.get('hm_rocha') or chao4('hm_rocha', ('#5A6490', '#7682AE', '#48507C', '#98A4CC'), 1.1, cascalho=.5, racha=.5)
def mar_n(q0, q1, foco=(0, 12), amp=.5, z=ZMAR): return mar(q0, q1, vel=(.0, .012), amp=amp, foco=foco, calmo=.06, cores=('#16306E', '#2A5CA0', '#6AA4DC'), z=z, neb=('#3A4C98', 120, 1100, .7))
def praia_n(area=(-60, 60, -14, 9), furo=None, seed=5):
    """rocky shore: flat stone ground that dips into the sea at y = YAG, boulders, wet stones"""
    def f(X, Y): return .05 * np.sin(X * 1.7) * np.sin(Y * 1.3 + 1) + .03 * np.sin(X * 3.9 + Y * 2.) - .55 * np.clip((Y - YAG + .5 + .30 * np.sin(X * .8) + .12 * np.sin(X * 2.3)) / 1.1, 0, 5) - .02
    o = terreno(f, area, (190, 170), (0, .8)); o.data.materials.clear(); o.data.materials.append(rocha_n()); o.data.polygons.foreach_set('material_index', np.zeros(len(o.data.polygons), np.int32)); r = rg(seed); k = 46; x = r.uniform(-7, 7, k); y = YAG + r.uniform(-.5, 1.3, k); ok = np.abs(x + .1) > .9; pedras('pr', np.c_[x, y, np.full(k, -.22)][ok], r.uniform(.16, .52, k)[ok], seed, 2, mat_=rocha_n(), ach=(.55, .85), irr=(.30, .12)); pedras('pr2', np.c_[r.uniform(-5, 5, 90), r.uniform(-3, 2, 90), np.zeros(90)], r.uniform(.03, .10, 90), seed + 1, 1, mat_=rocha_n(), ach=(.5, .8))
def laje_t(p=PEDRA):
    """little wooden bench on the rocks, the place of the towel"""
    w = TAB('banco_t', '#B87A48', .7); [caixa('topo', (.80, .20, .06), (p[0], p[1] + d, p[2] - .03), w, bis=.012, eixo=0) for d in (-.21, 0, .21)]; [caixa('pe', (.08, .08, p[2] + .1), (p[0] + sx * .30, p[1] + sy * .20, p[2] / 2 - .08), w, (0, sx * -.08, 0), bis=.01, eixo=2) for sx in (-1, 1) for sy in (-1, 1)]; caixa('tr', (.60, .05, .07), (p[0], p[1] - .20, .22), w, bis=.01, eixo=0)
def muro_ilha(x0, x1, y, h=8.5, jan=(), pai=None, seed=2, lit=(1,), m=None):
    """big stone wall of the jail facing +y: blocks, lit barred windows, battlements. jan = [(x, z, lit?, open?)], 1.1 x 1.3"""
    v = vazio('mi', (0, y, 0), pai); b = bloco_m('hm_pedra', '#6A78A8', '#8A98C6', '#4E5A88'); L_ = []; W_, H_ = .84, .42; n = int(h / H_); r = rg(seed)
    for i in range(n):
        xs = np.arange(x0 - (W_ / 2 if i % 2 else 0), x1 + W_, W_)
        for a in xs:
            c, d = max(a, x0), min(a + W_, x1)
            if d - c < .05: continue
            segs = [(c, d)]
            for (jx, jz, *_) in jan:
                if jz - .68 < (i + .5) * H_ < jz + .68: segs = [s for (e, f) in segs for s in ((e, min(f, jx - .56)), (max(e, jx + .56), f)) if s[1] - s[0] > .03]
            L_ += [(e, f, i * H_, (i + 1) * H_) for e, f in segs]
    _blocos('mib', L_, v, -.5, 0., seed, b); esc = m_('dentroj', '#FFB24A', emi=1.6); esc2 = m_('dentroj2', '#1E2452', rug=1.)
    zs = sorted(set([0., n * H_])); caixa('mia', (x1 - x0, .1, n * H_), ((x0 + x1) / 2, -.62, n * H_ / 2), esc2, pai=v, bis=0)
    for j in jan:
        jx, jz, ac = j[0], j[1], j[2]; ab = len(j) > 3 and j[3]; caixa('jl', (1.06, .06, 1.24), (jx, -.42, jz), esc if ac else esc2, pai=v, bis=0); [caixa('jm', d, p, m_('cant', '#A4B2DC', rug=.9, esp=.1), pai=v, bis=.02) for d, p in (((1.44, .30, .16), (jx, .03, jz - .74)), ((1.44, .26, .16), (jx, .02, jz + .74)), ((.16, .26, 1.34), (jx - .64, .02, jz)), ((.16, .26, 1.34), (jx + .64, .02, jz)))]
        if ab: caixa('jb_', (1.44, .80, .14), (jx, .36, jz - .74), m_('cant', '#A4B2DC', rug=.9, esp=.1), pai=v, bis=.03)
        for k, dx in enumerate((-.36, -.12, .12, .36)):
            if ab and k in (1, 2): tubo('jb', [(jx + dx, -.05, jz - .66), (jx + dx, -.05, jz - .52), (jx + dx * 1.6, .03, jz - .42)], .026, FER(), 8, v); tubo('jb', [(jx + dx, -.05, jz + .66), (jx + dx, -.05, jz + .54), (jx + dx * 1.9, .03, jz + .46)], .026, FER(), 8, v)
            else: cil('jb', .026, 1.32, (jx + dx, -.05, jz), FER(), n=10, pai=v)
        if ac: luz_ = luz((jx, y + .7, jz), 15, '#FFB45A', .4)
    _blocos('ame', [(a, a + .8, n * H_, n * H_ + .7) for a in np.arange(x0, x1 - .7, 1.5)], v, -.5, 0., seed + 1, b); return v
def noite_h(forca=.66, rot=30, s=None, luar=1.15): mundo('ceu4_noite', amb='#8396F4', forca=forca, rot=rot, chao='#4A4E90', brilho=1.2); sol(s or plano.SOLN, luar, '#B4C6FF', ang=1.5)
def kinara(q0, q1, lado=True):
    """the shore seen towards the sea: flat rock, city lights on the other side, corner of the jail with lit windows at the left"""
    noite_h(); praia_n(); laje_t(); mar_n(q0, q1, (0, 13), .42); sheher(a0=.70, a1=2.45)
    if lado:
        w = vazio('lad', (-2.05, 2.5, 0)); w.rotation_euler = (0, 0, -PI / 2 - .42); v = muro_ilha(0., 9., 0., 8.4, [(1.3, 3.4, 1), (3.3, 3.4, 0), (1.3, 5.9, 0), (3.3, 5.9, 1)], w)
    luz((-.9, -2.2, 3.0), 60, '#FFC27A', .5); luz((2.6, -2.4, 2.6), 40, '#A8BCFF', 1.)
def fachada_i(q0, q1):
    """the front of the jail over the sea, one window with sawn bars; lens looks from the water towards -x"""
    noite_h(.70, 200); praia_n(seed=6); laje_t(); mar_n(q0, q1, (0, 7), .42); muro_ilha(-15, 5.2, YF, 9.2, [(0., JANE[2], 1, 1), (-3.4, JANE[2], 0), (-6.8, JANE[2], 1), (-3.4, 2.5, 1), (-6.8, 2.5, 0), (-10.2, JANE[2], 0), (-10.2, 2.5, 1), (3.4, JANE[2], 0)]); sheher(a0=1.9, a1=4.2, n=80, seed=9); torre_vig((-12.5, -.9, 8.9), .1, .7, noite=True); luz((2.2, 5.5, 4.2), 150, '#A8BCFF', 1.2); luz((.8, 2.6, .9), 20, '#FFC27A', .3)
def alto_mar(q0, q1):
    """open water at night, the island with the jail small behind"""
    noite_h(.74, 30); mar_n(q0, q1, (0, 3), .62, 0.); w = vazio('ilha', (-3.2, 36, -.3)); o = pedras('ilr', np.c_[np.linspace(-15, 15, 16), np.random.default_rng(2).uniform(-2, 1, 16), np.zeros(16)], np.random.default_rng(3).uniform(1.6, 3.2, 16), 4, 2, mat_=rocha_n(), ach=(.4, .6)); o.parent = w; v = vazio('vir', (0, 0, .6), w); v.rotation_euler = (0, 0, PI); muro_ilha(-11, 11, 0., 9., [(x, z, int((x * 7 + z) % 3 > .8)) for x in (-7.5, -3.8, 0, 3.8, 7.5) for z in (2.6, 5.8)], v); torre_vig((8.5, 1.5, 9.), .0, .9, noite=True).parent = w; luz((.8, -2.6, 2.1), 46, '#BFD2FF', .8); luz((-1.8, -1.6, 1.2), 14, '#A8BCFF', .6)
# ---------------------------------------------------------------- room of the jailer
def bau_t(p, abre, q0, q1, pai=None):
    """wooden trunk full of blue taps"""
    v = vazio('bau', (*p, 0), pai); w = TAB('bau', '#A8623A', .7); l = LAT(); [caixa('bl', d, c, w, pai=v, bis=.012, eixo=e) for d, c, e in (((.92, .05, .40), (0, -.27, .22), 0), ((.92, .05, .40), (0, .27, .22), 0), ((.05, .50, .40), (-.435, 0, .22), 1), ((.05, .50, .40), (.435, 0, .22), 1), ((.90, .54, .04), (0, 0, .03), 0))]; [caixa('cn', (.07, .07, .42), (sx * .44, sy * .27, .22), l, pai=v, bis=.01) for sx in (-1, 1) for sy in (-1, 1)]; t = vazio('tp', (0, .29, .43), v); caixa('tt', (.96, .60, .07), (0, -.29, .035), w, pai=t, bis=.02, eixo=0); [caixa('tf', (.07, .62, .08), (x, -.29, .04), l, pai=t, bis=.01) for x in (-.32, .32)]; tomba(t, lambda q: ((0, .29, .43), (-1.75 * abre(q), 0, 0)), q0, q1); r = rg(3)
    for i, (x, y, z, rt) in enumerate(((-.28, .08, .36, (.3, .2, .6)), (.02, .10, .38, (-.2, -.3, 2.6)), (.30, .06, .36, (.2, .4, -1.2)), (-.16, -.14, .44, (.9, .1, .2)), (.16, -.12, .46, (.8, -.2, -.5)), (.34, -.18, .40, (.6, .7, 1.2)))): torneira((x, y, z), False, 1.1, rt, v)
    return v
def kamra(q0, q1, porta=lambda q: 0., sirene=None, bau=None, corpo=True, desde=0., chaleira_=True, hora=(12, 0)):
    """small warm room: bed, lamp, stove with a kettle, clock, door that opens to the shore at night. sirene(q) = red alarm light 0..1"""
    noite_h(.72, 30, plano.SOLN, .7); w = TAB('kpau', '#8E5636', .7); re = tinge('kreb', 'areia2', '#F2D9A8', .6, 'areia2', .25, .95, .05); lb = TAB('klam', '#3E8E96', .5); caixa('ch', (9, 7, .1), (0, YK - 3.5, -.05), TAB('kchao', '#BE8A5A', .45), bis=0, eixo=0); caixa('tt', (9, 7, .1), (0, YK - 3.5, 3.05), TAB('kteto', '#8A5E48', .5), bis=0, eixo=1); [caixa('vg', (.18, 6.8, .20), (x, YK - 3.4, 2.94), w, bis=.02, eixo=1) for x in (-2.6, -.7, 1.2, 3.1)]
    a, b = XPD - WPD / 2, XPD + WPD / 2; JW = (-1.95, 1.0, 1.50, 2.35)
    def pano(x0, x1, z0, z1):
        for u, v_, m in ((z0, min(z1, .95), lb), (max(z0, .95), z1, re)):
            if v_ - u > .01 and x1 - x0 > .01: caixa('pa', (x1 - x0, .34, v_ - u), ((x0 + x1) / 2, YK + .17, (u + v_) / 2), m, bis=0, eixo=2 if m is lb else 0)
    x, jw, z0, z1 = JW; pano(-4.5, x - jw / 2, 0, 3.05); pano(x - jw / 2, x + jw / 2, 0, z0); pano(x - jw / 2, x + jw / 2, z1, 3.05); pano(x + jw / 2, a, 0, 3.05); pano(a, b, HPD, 3.05); pano(b, 4.5, 0, 3.05)
    for s in (-1, 1): caixa('ld', (.2, 7, 3.1), (s * 3.6, YK - 3.4, 1.5), re, bis=0)
    [caixa('rd', (e - d, .05, .07), ((d + e) / 2, YK - .02, .97), w, bis=.012, eixo=0) for d, e in ((-4.4, a - .08), (b + .08, 4.4))]; [caixa('jm', d, p, w, bis=.015) for d, p in (((jw + .2, .42, .09), (x, YK + .15, z0 - .03)), ((jw + .2, .42, .09), (x, YK + .15, z1 + .03)), ((.09, .42, z1 - z0), (x - jw / 2 - .03, YK + .15, (z0 + z1) / 2)), ((.09, .42, z1 - z0), (x + jw / 2 + .03, YK + .15, (z0 + z1) / 2)))]; [cil('jb', .020, z1 - z0, (x + d, YK + .12, (z0 + z1) / 2), FER(), n=10) for d in (-.3, 0, .3)]
    # door
    [caixa('bt', (.12, .46, HPD + .06), (XPD + s * (WPD / 2 + .03), YK + .15, HPD / 2), w, bis=.015, eixo=2) for s in (-1, 1)]; caixa('bt', (WPD + .30, .48, .13), (XPD, YK + .15, HPD + .05), w, bis=.015, eixo=0); e = vazio('porta', (b - .03, YK + .02, 0)); lw = WPD - .08; pm = TAB('kporta', '#C8503C', .6, 2.0); caixa('pt', (lw, .07, HPD - .03), (-lw / 2, 0, HPD / 2), pm, pai=e, bis=.01, eixo=2); [caixa('pz', (lw - .06, .035, .13), (-lw / 2, -.05, z), LAT(), pai=e, bis=.008, eixo=0) for z in (.36, 1.74)]; esfera('mc', .045, (-lw + .11, -.09, 1.03), LAT(), e, 16); caixa('fe', (.10, .03, .18), (-lw + .11, -.04, 1.02), FER(), pai=e, bis=.01); tomba(e, lambda q: ((b - .03, YK + .02, 0), (0, 0, porta(q))), q0, q1)
    # furniture
    cama_k(CAMA, 1, '#3E7AC8', 1, q0, q1, corpo=corpo, desde=desde); almof('tap', (2.0, 1.1, .025), (.35, .35, .015), m_('tp1', '#B03A4A', rug=1.), .01); almof('tap2', (1.78, .88, .028), (.35, .35, .016), m_('tp2', '#F2C46A', rug=1.), .01); almof('tap3', (1.56, .66, .031), (.35, .35, .017), m_('tp1', '#B03A4A', rug=1.), .01)
    relogio_p(REL, .25, hora); tx, ty = MESA_K; cil('mt', .30, .04, (tx, ty, .66), w, n=34, bis=.01); cil('mp', .035, .64, (tx, ty, .33), w, n=14); torno('mb', [(.20, 0), (.18, .03), (.04, .06)], (tx, ty, 0), w, n=24); copo_v((tx + .13, ty - .10, .68), 1.15); chaleira_ and chaleira((tx - .06, ty + .04, .68), .62, PI)
    v = vazio('lamp', (-2.52, 1.72, 0)); caixa('cm', (.44, .44, .58), (0, 0, .29), w, pai=v, bis=.02); cil('lb', .05, .18, (0, 0, .67), LAT(), n=18, pai=v); torno('ab', [(.20, .76), (.13, 1.02)], (0, 0, 0), mat('hm_ab', '#FFB25A', emi=2.4), n=30, pai=v); luz((-2.45, 1.45, 1.15), 34, '#FFC27A', .2)
    s = vazio('fogk', (2.75, 2.05, 0)); torno('fk', [(.001, .16), (.30, .16), (.34, .22), (.34, .84), (.38, .86), (.38, .92), (.001, .92)], (0, 0, 0), m_('fogk', '#4A4458', rug=.45, met=.3), n=36, pai=s); [cil('fp', .03, .17, (.22 * math.cos(t), .22 * math.sin(t), .08), FER(), n=10, pai=s) for t in (.6, 2.5, 4.0, 5.6)]; caixa('fb', (.28, .05, .24), (0, -.325, .48), emis('hm_fogk', '#FF7A1E', lambda q: 2.8 + .6 * math.sin(q * .5)), pai=s, bis=.01); [caixa('fg', (.02, .03, .25), (d, -.36, .48), FER(), pai=s, bis=0) for d in (-.09, 0, .09)]; cil('fc', .07, 2.2, (0, .1, 2.0), m_('fogk', '#4A4458', rug=.45, met=.3), n=18, pai=s); luz((2.6, 1.3, .6), 16, '#FF8A3A', .2)
    if bau: bau_t(BAU, bau, q0, q1)
    # what you see through door and window
    praia = vazio('pf'); terreno(lambda X, Y: -.55 * np.clip((Y - YK - 3.2 - .3 * np.sin(X * .8)) / 1.1, 0, 5) - .03 + .03 * np.sin(X * 2.1), (-40, 40, YK + .34, 14), (90, 70), (1.3, 4.)).data.materials.clear(); bpy.data.objects['chao'].data.materials.append(rocha_n()) if 'chao' in bpy.data.objects else None
    for o in bpy.data.objects:
        if o.name.startswith('chao') and o.data and not o.data.materials: o.data.materials.append(rocha_n()); o.data.polygons.foreach_set('material_index', np.zeros(len(o.data.polygons), np.int32))
    mar_n(q0, q1, (0, 16), .4); sheher(a0=.9, a1=2.3, n=44); r = rg(4); pedras('pf', np.c_[r.uniform(-1, 4, 16), r.uniform(5.0, 6.4, 16), np.full(16, -.1)], r.uniform(.14, .40, 16), 3, 2, mat_=rocha_n(), ach=(.5, .8)); luz((XPD, YK + 1.6, 2.4), 34, '#A8BCFF', .5)
    luz((.2, -1.9, 2.6), 78, '#FFE2BC', .8); luz((1.9, -.6, 2.5), 30, '#FFD9AC', .6)
    if sirene: al = mat('hm_alb', '#8A2430', rug=.4); v = vazio('sir', (.22, YK - .10, 2.74)); cil('sb', .12, .05, (0, 0, -.03), FER(), n=24, pai=v); esfera('sl', (.10, .10, .12), (0, 0, .03), emis('hm_sir', '#FF2A1E', lambda q: .4 + 9 * sirene(q), '#FF5A4A'), v, 20); luz_v((.22, YK - .7, 2.55), lambda q: 60 * sirene(q), '#FF3A2A', .2); luz_v((-1.95, YK - .2, 1.9), lambda q: 26 * sirene(q + 7), '#FF3A2A', .3)
