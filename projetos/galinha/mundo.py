# mundo.py : one place per scene
from cidade3d import *
import plano
from plano import zp
from mov import lisa, quica
from mundo_y import *
# ---------------------------------------------------------------- the basement
def A1(): porao_c(*Q_('A1'))
def L2(): porao_c(*Q_('L2'))
def B1():
    porao_c(*Q_('B1')); feno((-.95, 1.9, 0), .42, .10, 5, 60)
def _noite(c, lamp=None, w=46, **k): q0, q1 = Q_(c); B_ = porao_c(q0, q1, 'noite', **k); (luz(lamp, w, '#FFB45A', .10, True) if lamp else None); return B_
def E1():
    _noite('E1', (.48, .72, 1.05), 60); banquinho((.86, 1.25, 0), .40, .22); feno((-.55, 1.15, 0), .40, .12, 5, 70)
def _alba(c, **k):
    q0, q1 = Q_(c); B_ = porao_c(q0, q1, 'alba', **k); luz((1.0, .4, 1.1), 26, '#FFB45A', .15); return B_
def E2(): _alba('E2'); banquinho((.98, 2.05, 0), .40, .22); feno((-.18, 1.35, 0), .42, .12, 5, 80)
def E3(): _alba('E3'); feno((-.20, 1.42, 0), .42, .12, 5, 80)
def E4(): _alba('E4'); feno((-.85, 1.15, 0), .42, .12, 5, 70); banquinho((1.55, 1.0, 0), .40, .22)
def F1(): _alba('F1'); luz((.7, 1.2, .9), 20, '#FFC070', .15)
def F2(): _alba('F2'); luz((.4, .9, 1.2), 22, '#FFB45A', .10)
def F3():
    q0, q1 = Q_('F3'); B_ = _alba('F3'); luz((.95, 1.0, 1.2), 26, '#FFB45A', .10); onda = lambda x, z: .17 * math.exp(-((x - HX) ** 2 + (z - 1.0) ** 2) / 1.3)
    for o, x, z in [(b[0], b[1], b[2]) for b in B_] + [(o, HX, 1.0) for o in bpy.data.objects if o.name.startswith('racha')]:   # the stones swell towards the lens
        y0 = o.location[1]; a = onda(x, z); chaves(o, 'location', [(q, y0 - a * plano.respira_F3(q)) for q in range(q0 - 2, q1 + 3)], 1) if a > .004 else None
def G1():
    q0, q1 = Q_('G1'); vao = lambda x, z: abs(x - HX) < (.60 if z < 1.0 else .52 if z < 1.35 else .38) and z < 1.62
    soltos = []; B_ = porao_c(q0, q1, 'alba'); luz((.95, .6, 1.5), 40, '#FFC890', .2)
    r = rg(3)
    for o, x, z, w, h in B_:   # stones in the way of the hammer fly out at q = 789
        if not vao(x, z): continue
        v = np.array([(x - HX) * 3.2 + r.normal(0, .5), -r.uniform(2.2, 4.4), r.uniform(.6, 2.6)]); g = r.uniform(-9, 9, 3); p0 = np.array(o.location); o.modifiers.clear()
        def f(q, p0=p0, v=v, g=g): t = max(0, q - 789) / 30.; p = p0 + v * t + np.array([0, 0, -4.6 * t * t]); k = p[2] < .1; p[2] = max(p[2], .1); return tuple(p), tuple(g * min(t, .6))
        tomba(o, f, q0, q1)
    for o in bpy.data.objects:   # the crack goes with them
        if o.name.startswith('racha'): some([o], [789], q0)
# ---------------------------------------------------------------- outside
def B2(): patio(*Q_('B2'))
def C1(): patio(*Q_('C1'))
def _varal():
    [cil('pv', .05, 2.2, (x, 6.0, 1.1), VIGA(), n=12) for x in (-.2, 3.4)]; tubo('fv', [(-.2, 6.0, 2.1), (1.6, 6.0, 1.95), (3.4, 6.0, 2.1)], .012, mat('fio_v', '#F0E6D8'), 6)
    for i, (x, c, h) in enumerate(((.35, '#F0F4F8', .75), (1.15, '#E8604A', .55), (1.95, '#4AA0C8', .70), (2.75, '#F2C24A', .58))):
        u = np.linspace(-.28, .28, 9); V = [(x + a, 6.0 + .04 * math.sin(a * 16 + i + b * 3), 2.0 - .06 * (1 - abs(x - 1.6) / 1.9) - b * h) for b in np.linspace(0, 1, 6) for a in u]; I = np.arange(54).reshape(6, 9); malha('roupa', V, np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4), mat('roupa%d' % i, c, rug=.95), liso=True)
def _cerca_viz():
    """the yard seen towards the neighbour's wall"""
    vale(20, 2, ((-7.5, 15, 9.5, 2.6), (3.6, 19, 11.5, 3.0), (9.5, 14, 8., 2.4), (-2.2, 24, 13., 3.4))); muro_s(-5, 6.5, 3.9, .95, 5); casa_t((-3.6, 9.0, 0), 4.6, 4., 3.0, .15, 6, (.9,), ((-.9, 1.5),), '#C8683A'); N.arvore((4.6, 6.6, 0), 1.7, 5); _varal()
def D1(): _cerca_viz()
def D3(): _cerca_viz(); jarro((-1.35, 3.0, 0), .9, '#C46A3A')
# ---------------------------------------------------------------- behind the wall
def _lampada(c, p, w=60): return luz(p, w, '#FFB45A', .10, True)
def G2():
    """inside the first room, looking back at the hole he made"""
    q0, q1 = Q_('G2'); mundo('ceu4_noite', amb='#6A5A8A', forca=.30, chao='#4A3040'); m = GRUTA()
    muro('mq', -3.2, 3.2, 0, 2.7, -.26, buraco=lambda z: .62 if z < 1.0 else .54 if z < 1.35 else .40 if z < 1.62 else 0., m=m, seed=4); tubo_r('sala', [(0, y, 0, 2.4, 2.55) for y in np.linspace(0, 6, 14)], None, m, .10, 2, chao_m=PISO_M())
    caixa('fora', (7, .1, 4), (0, -4.2, 1.6), mat('luz_f', '#FFE0B0', emi=1.6), bis=0); caixa('chf', (6, 4, .1), (0, -2.2, -.05), PISO_M(), bis=0); luz((0, -1.9, 1.7), 150, '#FFD8A0', .25, True); luz((.55, -.2, 1.15), 30, '#FFB45A', .1); luz((-.8, 3.4, 2.0), 16, '#8A9AE8', .6)
    pedras('ent', np.c_[rg(1).uniform(-.9, .9, 40), rg(2).uniform(-.1, 1.2, 40), np.zeros(40)], rg(3).uniform(.05, .17, 40), 4, 1, pal=['#D8B27E', '#C49A68', '#EACB98']); [jarro((x, y, 0), s, c, k=k) for x, y, s, c, k in ((-1.65, .8, 1.1, '#A8623A', 0), (1.75, 1.0, 1.25, '#B8763E', 1), (-1.9, 1.6, .9, '#8E5A3A', 2))]
def G3():
    q0, q1 = Q_('G3'); mundo('ceu4_noite', amb='#6A5A8A', forca=.22, chao='#4A3040'); m = GRUTA(); tubo_r('tun', [(.10 * math.sin(y * .5), y, 0, .95 + .06 * math.sin(y * 1.1), 2.0) for y in np.linspace(-5, 15, 44)], None, m, .10, 3, chao_m=PISO_M(), fim=False); caixa('fim', (4, .1, 4), (0, 14.8, 1), PRETO_(), bis=0)
    [_arco(y) for y in (1.2, 5.2, 9.4)]; pedra_roda((-1.0, 3.2, 0), .82, .30, rot=math.pi / 2); L = luz((.3, 2.4, 1.2), 60, '#FFB45A', .1, True); chaves(L, 'location', [(q, (.35, y_G3(q) + .15, 1.25)) for q in range(q0 - 2, q1 + 3)]); luz((0, -1.2, 1.7), 16, '#FFD8A8', .4)
def _arco(y): [caixa('ab', (.24, .34, .32), (1.02 * math.cos(a), y, 1.0 + 1.02 * math.sin(a)), PAREDE(), (0, -a + math.pi / 2, 0), bis=.03) for a in np.linspace(0, math.pi, 10)]; [caixa('ap', (.24, .34, .5), (s * 1.02, y, .25 + .5 * i), PAREDE(), bis=.03) for s in (-1, 1) for i in range(2)]
def G4():
    """top of the stairs: they run down into the dark"""
    q0, q1 = Q_('G4'); mundo('ceu4_noite', amb='#6A5A8A', forca=.20, chao='#4A3040'); m = GRUTA(); zc = lambda y: 0. if y < 1.0 else -(y - 1.0) * .62; tubo_r('tun', [(0, y, zc(y), 1.0, 2.15 + .12 * (y > 1)) for y in np.r_[np.linspace(-4.5, .9, 12), np.linspace(1.0, 16, 34)]], None, m, .09, 3, chao_m=PISO_M())
    for i in range(46): y = 1.0 + .15 + i * .32; caixa('deg', (2.0, .36, .5), (0, y, zc(y) - .13), rocha('degrau_r', ('#A8784E', '#CDA06C', '#F0D09A'), 1.2, .3), bis=.03)
    caixa('fim', (6, .1, 9), (0, 15, -8), PRETO_(), bis=0); [luz((.75 * (-1) ** i, 3.4 + i * 2.6, zc(3.4 + i * 2.6) + 1.5), 9, '#FF9A4A', .1) for i in range(4)]; [tocha_p((.86 * (-1) ** i, 3.4 + i * 2.6, zc(3.4 + i * 2.6) + 1.25), .1) for i in range(4)]
    L = luz((.3, 1.2, 1.2), 55, '#FFB45A', .1, True); chaves(L, 'location', [(q, (.40, y_G4(q), zc(y_G4(q)) + 1.25)) for q in range(q0 - 2, q1 + 3)]); luz((0, -2., 1.8), 14, '#FFD8A8', .4)
def G5():
    """zigzag stairs cut open"""
    q0, q1 = Q_('G5'); mundo('ceu4_noite', amb='#8A6A8A', forca=.34, chao='#5A3A40'); mf = rocha('corte_r', ('#A87850', '#C89C6C', '#E6C494'), .55, .35, sujo='#8A5E40', cam=.32); sol((.35, .80, -.45), 1.5, '#FFD8B0'); mi = rocha('int_g5', ('#A8683A', '#CE9254', '#EEBE80'), .8, .6, sujo='#7A4828'); dg = rocha('degrau_r', ('#A8784E', '#CDA06C', '#F0D09A'), 1.2, .3)
    n = 8
    for k in range(-4, n):   # each flight: sloping passage, front open. The rock around it is built in strips along x
        d = 1 if k % 2 == 0 else -1; X = np.linspace(-1.65, 1.65, 15); zf = lambda x: -(k + (x * d + 1.65) / 3.3) * 2.55
        for a, b in zip(X[:-1], X[1:]):
            c = (a + b) / 2; z = zf(c); caixa('dg', (b - a + .004, 1.5, .42), (c, .75, z - .21), dg, bis=.02); caixa('tt', (b - a + .02, 1.5, .10), (c, .75, z + 1.86), mi, bis=0); malha('fc', [(a, 0, z + 1.80), (b, 0, z + 1.80), (b, 0, (z if True else z) + 5.1 - 2 * 2.55 * ((x_u(c, d))) - .42 if False else z + 1.80 + max(.02, _vao(c, d, k))), (a, 0, z + 1.80 + max(.02, _vao(c, d, k)))], [(0, 1, 2, 3)], mf)
        for s in (-1, 1): pass
        malha('fdo', [(-3.0, 1.5, zf(0) - 2.6), (3.0, 1.5, zf(0) - 2.6), (3.0, 1.5, zf(0) + 3.4), (-3.0, 1.5, zf(0) + 3.4)], [(0, 1, 2, 3)], mi); x_, z_ = 1.65 * d, -(k + 1) * 2.55; caixa('pat', (1.1, 1.5, .42), (x_ + .55 * d, .75, z_ - .21), dg, bis=.02); cil('lmp', .05, .10, (x_ + .2 * d, .9, z_ + 1.62), mat('lampada_c', '#FFD890', emi=5.), n=12); luz((x_ - .2 * d, .35, z_ + 1.45), 26, '#FFB45E', .15)
    for s in (-1, 1): malha('lat', [(s * 2.75, 0, 16), (s * 12, 0, 16), (s * 12, 0, -24), (s * 2.75, 0, -24)], [(0, 1, 2, 3)], mf); malha('lat2', [(s * 2.75, 0, 16), (s * 2.75, 1.5, 16), (s * 2.75, 1.5, -24), (s * 2.75, 0, -24)], [(0, 1, 2, 3)], mi)
    for k in range(-4, n):   # rock above each landing up to the next flight
        d = 1 if k % 2 == 0 else -1; z_ = -(k + 1) * 2.55; a, b = sorted((1.65 * d, 2.76 * d)); malha('fl', [(a, 0, z_ - .42), (b, 0, z_ - .42), (b, 0, z_ - 5.1 + 1.86 + .0), (a, 0, z_ - 5.1 + 1.86)], [(0, 1, 2, 3)], mf); caixa('ttl', (1.12, 1.5, .10), ((a + b) / 2, .75, z_ - 5.1 + 1.88), mi, bis=0)
    L = luz((0, .3, 1.), 44, '#FFC070', .1); P = [(q, esc_xz(plano.desce_G5(q))) for q in range(q0 - 2, q1 + 3)]; chaves(L, 'location', [(q, (x + .3 * d, .05, z + 1.15)) for q, (x, z, d) in P])
def _vao(x, d, k): return 5.1 * (1 - (x * d + 1.65) / 3.3) * 0 + 2.55 * 2 * ((1.65 - x * d) / 3.3) * 0 + 2.55 * (1 - (1.65 + x * d) / 3.3) * 0 + (2.55 * (2 * (x * d + 1.65) / 3.3) - 1.80 - .42 if True else 0)
# ---------------------------------------------------------------- the city cut open
def H1(): cidade_c(*Q_('H1'), forte=46.)
def H2(): cidade_c(*Q_('H2'), pisos=range(2, 9), topo=False, ceu_=False, muitas=False, forte=62., so=range(2, 8))
def H3():
    cidade_c(*Q_('H3'), pisos=range(0, 10), topo=True, muitas=False, forte=40.)
def H4(): cidade_c(*Q_('H4'), forte=60.)
def L1(): cidade_c(*Q_('L1'), forte=60., luzes=plano.luzes_L1)
# ---------------------------------------------------------------- the old times
def I1(): vila_a(*Q_('I1'))
def I2():
    q0, q1 = Q_('I2'); vila_a(q0, q1); torno('poco_b', [(.66, -.6), (.66, .12), (.70, .16), (1.02, .16), (1.08, .02), (1.10, -.02)], (0, 1.8, 0), PAREDE(), n=40); cil('esc_b', .66, .02, (0, 1.8, .03), PRETO_(), n=40)
def I3():
    q0, q1 = Q_('I3'); mundo('ceu4_noite', amb='#A88A9A', forca=.42, chao='#6A4A4A'); luz((.6, -2.6, 1.6), 90, '#FFE8CC', .7); m = GRUTA(); _parede_porta(m); tubo_r('tunl', [(0, y, 0, .80, 1.74) for y in np.linspace(1.60, 9, 16)], None, m, .07, 4, chao_m=PISO_M()); pedra_roda((0, 1.32, 0), .92, .34, plano.rola_I3, q0, q1)
    caixa('ch', (9, 7, .1), (0, -1.4, -.05), PISO_M(), bis=0); caixa('tt', (9, 7, .2), (0, -1.6, 2.72), m, bis=0); [caixa('pl', (.3, 7, 3), (s * 3.0, -1.6, 1.3), m, bis=0) for s in (-1, 1)]; [caixa('tri', (4.4, .10, .10), (-.7, 1.32 + s * .24, .05), PAREDE(), bis=.02) for s in (-1, 1)]
    tocha_p((1.35, 1.44, 1.45), 60); tocha_p((-2.55, 1.44, 1.45), 45); luz((-.6, -2.2, 2.1), 60, '#FFD0A0', .5); L = luz((0, 3.4, 1.2), 90, '#FFE0B8', .3); [caixa('nch', (.34, .06, .30), (x, 1.60, 1.60), mat('nicho', '#5E3420', rug=1., esp=0.), bis=0) for x in (1.35, -2.55)]; [jarro((x, 1.05, 0), s, c, k=k) for x, s, c, k in ((1.95, 1.1, '#B8623A', 0), (2.45, .9, '#C88A4A', 1))]
def _parede_porta(m):
    """rock wall at y = 1.6 with an arched passage"""
    n = 24; A = [(.72 * math.cos(a), .95 + .67 * math.sin(a)) for a in np.linspace(0, math.pi, n)]; A = [(.72, 0)] + A + [(-.72, 0)]; B_ = [(3.1, 0)] + [(3.1 * (1 - 2 * i / (n - 1)) if 0 < i < n - 1 else 3.1 * (1 - 2 * i / (n - 1)), 2.7) for i in range(n)] + [(-3.1, 0)]; N_ = len(A); malha('pp', [(x, 1.62, z) for x, z in A] + [(x, 1.62, z) for x, z in B_], [(i, i + 1, N_ + i + 1, N_ + i) for i in range(N_ - 1)], m)
def J1():
    q0, q1 = Q_('J1'); vila_a(q0, q1); mesa_p((.10, 1.30, 0), 1.25, .66, .80); tigela((.10, 1.18, .828), 1.05); cil('pao1', .13, .06, (.52, 1.30, .86), mat('pao_c', '#D8964A', rug=.8), n=24, bis=.02); [banquinho((x, y, 0), .44) for x, y in ((-.95, 1.5), (1.15, 1.6))]
def K1():
    """grain store of the city: the hens live here now"""
    q0, q1 = Q_('K1'); mundo('ceu4_noite', amb='#8A6A8A', forca=.36, chao='#5A3A40'); m = GRUTA(); tubo_r('sala', [(0, y, 0, 2.7, 2.9) for y in np.linspace(-6, 4.2, 22)], None, m, .10, 2, chao_m=PISO_M()); caixa('fd', (7, .2, 5), (0, 4.1, 1.4), m, bis=0); esfera('mg', (1.55, .95, .95), (0, 2.6, 0), mat('grao', '#F0C050', rug=.95), None, 40)
    r = rg(4); pedras('graos', np.c_[r.uniform(-2.2, 2.2, 500), r.uniform(-.6, 2.0, 500), np.zeros(500)], r.uniform(.012, .026, 500), 4, 1, pal=['#F0C050', '#E8B040', '#FFD878']); [saco_g((x, y, 0), 1.25) for x, y in ((-2.0, 1.6), (2.05, 1.7), (-2.25, .8))]; [jarro((x, 2.9, 0), 1.6, c, k=k) for x, c, k in ((-1.95, '#A84A34', 0), (1.95, '#C46A3A', 1))]
    [tocha_p((s * 1.75, 3.86, 1.75), 60) for s in (-1, 1)]; luz((.2, -2.4, 2.2), 95, '#FFD8A8', .6); caixa('tr', (.62, .5, .42), (0, .95, .21), rocha('banco_p', ('#C08A54', '#DDAE74', '#F2CE98'), 1.5, .3, sujo='#8A5A34'), bis=.04); caixa('alm', (.56, .44, .10), (0, .95, .46), mat('alm', '#C8203E', rug=.9), bis=.04); tubo('rede', [(-2.35, 1.0, 1.55), (-1.9, 1.0, 1.02), (-1.45, 1.0, .88), (-1.0, 1.0, 1.02), (-.55, 1.0, 1.55)], .001, m, 4)
