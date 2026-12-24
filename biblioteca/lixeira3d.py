# lixeira3d.py : cheerful theme park (dragon trash can, candy castle, big wheel, shops, wall with a hidden door), the tunnel street under it, golf cart, trash pipe, giant crusher, park cut open, space land
from moeda3d import *
from elevador3d import listrado, ferro_velho, mtex_, CONC, CONC2, CAL, INOX, INOX2, PRE, AMAE, VERE, bexiga, molinha, _liso
from mov import lisa, quica
from lixeira_medidas import *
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
    """golf cart with a striped roof. x = front, seats in lixeira_medidas.CART. Returns root, wheels"""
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
