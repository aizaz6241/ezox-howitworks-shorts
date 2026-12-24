# carro3d.py : little red 1950s car you can see into (doors, windows, crank, dashboard), fire engine, phone. Car axes: x = front, y = left (driver), z = up, wheels stand on z = 0
from loch3d import *
CARV = ('#D92B2B', '#F4EBD8')
def _loft(nome, S, m, pai=None, fecha=True, mats=None, mi=None):
    """skin over a list of rings (each the same number of points)"""
    n, k = len(S), len(S[0]); V = np.concatenate([np.asarray(s, float) for s in S]); I = np.arange(n * k).reshape(n, k); J = np.roll(I, -1, 1) if fecha else I[:, 1:]; A = I if fecha else I[:, :-1]
    return malha(nome, V, np.stack([A[:-1], J[:-1], J[1:], A[1:]], -1).reshape(-1, 4), m, liso=True, pai=pai, mats=mats, mi=mi)
def _anelx(x, w, z0, z1, e=3.2, n=44):
    """rounded-box ring in the plane x = const"""
    a = np.linspace(0, 2 * np.pi, n, endpoint=False); c, s = np.cos(a), np.sin(a); return np.c_[np.full(n, x), np.sign(c) * np.abs(c) ** (2 / e) * w, (z0 + z1) / 2 + np.sign(s) * np.abs(s) ** (2 / e) * (z1 - z0) / 2]
from carro_medidas import JAN
def porta_c(pai, m, s=1, manivela=True, vidro=False):
    """car door (left = s 1) hinged at the front; origin at the hinge. Returns door, crank"""
    cr = mat('cromo', '#C9D2DE', rug=.16, met=.9, esp=.8); d = vazio('porta_c', (.68, 0, 0), pai); f = mat('forro', '#E9D9BC', rug=.8); u = np.linspace(0, 1, 9); Z = [(.30, .74), (.40, .80), (.62, .845), (.84, .84), (1.0, .805)]
    fora = [[(-.96 * t, s * y, z) for t in u] for z, y in Z]; dent = [[(-.96 * t, s * (y - .09), z) for t in u] for z, y in Z]; _loft('porta_f', fora, m, d, False); _loft('porta_d', dent, f, d, False)
    for t in (0, 1): malha('porta_b', [(-.96 * t, s * (y - k), z) for z, y in Z for k in (0, .09)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(4)], m, pai=d)
    caixa('peit', (.96, .10, .04), (-.48, s * .762, 1.01), cr, pai=d, bis=.015); caixa('friso', (.94, .025, .035), (-.48, s * .855, .74), cr, pai=d, bis=.01); caixa('fundo_p', (.96, .09, .03), (-.48, s * .70, .30), m, pai=d, bis=0); cil('mac_e', .022, .05, (-.82, s * .87, .90), cr, (math.pi / 2, 0, 0), 14, pai=d); caixa('mac', (.17, .03, .035), (-.78, s * .895, .90), cr, pai=d, bis=.014); caixa('apoio', (.40, .07, .06), (-.62, s * .70, .68), mat('forro2', '#8E2A2A', rug=.7), pai=d, bis=.025); caixa('mac_i', (.15, .03, .03), (-.20, s * .70, .92), cr, pai=d, bis=.012)
    k = None
    if manivela: k = vazio('manivela', (-.58, s * .715, .885), d); cil('mv0', .035, .035, (0, -s * .015, 0), cr, (math.pi / 2, 0, 0), 20, pai=k); caixa('mv1', (.028, .018, .17), (0, -s * .035, .075), cr, pai=k, bis=.008); esfera('mv2', .032, (0, -s * .065, .15), mat('bola_m', '#1E1B24', rug=.25, esp=.8), k, 18)
    return d, k
def paralama(x, s, m, pai, r=.36, z=.36, larg=1.):
    A = np.linspace(-.12, math.pi + .12, 34); P = [(r + .01, .955), (r + .035, .985), (r + .09, .975), (r + .15, .90), (r + .18, .78), (r + .17, .58)]; _loft('paral', [[(x + math.cos(a) * q, s * y, z + math.sin(a) * q) for q, y in P] for a in A], m, pai, False)
def roda_c(p, pai, R=.335, s=1):
    v = vazio('roda', p, pai); pn = mat('pneu_c', '#1D1B22', rug=.85); br = mat('faixa_c', '#F4F0E6', rug=.6); cr = mat('cromo', '#C9D2DE', rug=.16, met=.9, esp=.8); ro = (math.pi / 2, 0, 0); w = .10
    torno('pn', [(R * .62, -w), (R * .92, -w), (R, -w * .6), (R, w * .6), (R * .92, w), (R * .62, w)], (0, 0, 0), pn, ro, 40, v); [torno('fx', [(R * .66, k * (w + .004)), (R * .84, k * (w + .004))], (0, 0, 0), br, ro, 40, v) for k in (-1, 1)]; torno('ct', [(.001, -w * .9), (R * .16, -w * 1.15), (R * .40, -w * 1.02), (R * .60, -w * .85), (R * .63, -w * .7), (R * .63, w * .7), (R * .60, w * .85), (R * .40, w * 1.02), (R * .16, w * 1.15), (.001, w * .9)], (0, 0, 0), cr, ro, 36, v); return v
def carro(p=(0, 0, 0), rot=(0, 0, 0), s=1., cor=CARV[0], cor2=CARV[1], fita=True, farois=2.5, portas=True, placa_=True):
    """returns root, dict(porta, portd, man, rodas, volante)"""
    v = vazio('carro', p); v.rotation_euler = rot; v.scale = (s,) * 3; m = mat('lata' + cor, cor, rug=.22, esp=.7); m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = .6; t = mat('teto' + cor2, cor2, rug=.3, esp=.6); cr = mat('cromo', '#C9D2DE', rug=.16, met=.9, esp=.8); pr = mat('preto_c', '#201D27', rug=.6); fo = mat('forro', '#E9D9BC', rug=.8); est = mat('estofo', '#B8402E', rug=.6); pn = mat('painel_c', '#F1E6CE', rug=.45, esp=.5)
    # hood and nose, trunk
    _loft('capo', [_anelx(x, w, a, b) for x, w, a, b in ((.66, .74, .28, 1.03), (.95, .72, .28, 1.02), (1.30, .68, .29, .985), (1.60, .60, .31, .92), (1.82, .47, .35, .82), (1.93, .30, .42, .72), (1.965, .10, .52, .62), (1.97, .004, .56, .58))], m, v)
    _loft('mala', [_anelx(x, w, a, b) for x, w, a, b in ((-.98, .76, .28, 1.03), (-1.25, .74, .28, 1.0), (-1.55, .67, .30, .92), (-1.80, .54, .34, .80), (-1.94, .34, .42, .68), (-1.98, .10, .50, .60), (-1.985, .004, .54, .56))], m, v)
    caixa('assoal', (1.75, 1.46, .06), (-.15, 0, .30), pr, pai=v, bis=0); caixa('corta', (.05, 1.44, .70), (.66, 0, .66), pr, pai=v, bis=0); caixa('corta2', (.05, 1.44, .70), (-.97, 0, .66), fo, pai=v, bis=0)
    [paralama(x, sd, m, v) for x in (1.20, -1.22) for sd in (-1, 1)]; R = [roda_c((x, sd * .82, .335), v) for x in (1.20, -1.22) for sd in (-1, 1)]; [_loft('estr', [[(x, sd * y, z) for y, z in ((.72, .30), (.94, .29), (.96, .27), (.94, .24), (.72, .24))] for x in np.linspace(-.80, .78, 8)], cr, v) for sd in (-1, 1)]
    # rear side panels, sills
    for sd in (-1, 1): Z = [(.30, .74), (.40, .80), (.62, .845), (.84, .84), (1.02, .80)]; _loft('lat', [[(x, sd * (y - .05 * max(0, (-x - .55) / .45) ** 2), z) for z, y in Z] for x in np.linspace(-.29, -1.0, 8)], m, v, False); caixa('peit2', (.72, .09, .04), (-.65, sd * .765, 1.02), cr, pai=v, bis=.015)
    portas_ = {}
    if portas: portas_['porta'], portas_['man'] = porta_c(v, m, 1); portas_['portd'], _ = porta_c(v, m, -1)
    # pillars, roof
    J = {k: np.array(a) for k, a in JAN.items()}
    for sd in (-1, 1):
        g = lambda a: tuple(a * [1, sd, 1]); [tubo('pil', [g(J[a]), g((J[a] + J[b]) / 2 + [0, .012, 0]), g(J[b])], r, t, 12, v) for a, b, r in (('a0', 'a1', .036), ('b0', 'b1', .032), ('c0', 'c1', .05))]; tubo('calha', [g(J['a1']), g(np.array([.05, .685, 1.755])), g(J['b1']), g(np.array([-.6, .67, 1.73])), g(J['c1'])], .030, cr, 10, v)
    [tubo('trav', [(x, -y, z), (x + e, 0, z + .03), (x, y, z)], .034, t, 12, v) for x, y, z, e in ((.70, .80, 1.03, .07), (.40, .66, 1.72, .05), (-1.02, .77, 1.03, -.06), (-.80, .64, 1.68, -.05))]
    U = np.linspace(-1, 1, 21); _loft('teto', [[(x + e * (1 - abs(u) ** 2.5) * ex, u * w, z0 + h * (1 - abs(u) ** 2.6) ** .6) for u in U] for x, e, ex, w, z0, h in ((.42, 1, .06, .665, 1.715, .035), (.30, 0, 0, .685, 1.735, .10), (.05, 0, 0, .70, 1.75, .135), (-.30, 0, 0, .695, 1.75, .14), (-.60, 0, 0, .68, 1.73, .11), (-.78, 0, 0, .655, 1.695, .06), (-.84, -1, .05, .64, 1.67, .02))], t, v, False)
    _loft('forro_t', [[(x, u * w * .97, z0 + h * (1 - abs(u) ** 2.6) ** .6 - .03) for u in U] for x, w, z0, h in ((.40, .665, 1.715, .035), (.05, .70, 1.75, .135), (-.30, .695, 1.75, .14), (-.78, .655, 1.695, .06))], fo, v, False)
    # inside: dashboard, wheel, seats
    caixa('dash', (.20, 1.42, .24), (.57, 0, .90), pn, pai=v, bis=.06); caixa('dash2', (.03, 1.36, .05), (.465, 0, .93), cr, pai=v, bis=.015); caixa('dash3', (.06, 1.40, .44), (.63, 0, .60), pn, pai=v, bis=.03); caixa('radio', (.03, .34, .13), (.592, 0, .70), pr, pai=v, bis=.02); [cil('bot', .024, .03, (.572, y, .70), cr, (0, math.pi / 2, 0), 16, pai=v) for y in (-.12, .12)]; caixa('luva', (.02, .42, .20), (.595, -.42, .68), t, pai=v, bis=.02); cil('mostr', .085, .03, (.462, .40, .925), mat('mostr_c', '#FFFBEF', rug=.3, emi=.35), (0, math.pi / 2, 0), 28, pai=v); torno('arom', [(.085, -.02), (.10, -.02), (.10, .02), (.085, .02)], (.458, .40, .925), cr, (0, math.pi / 2, 0), 28, v)
    w = vazio('volante', (.30, .40, .97), v); w.rotation_euler = (0, -1.05, 0); a = np.linspace(0, 2 * np.pi, 41); tubo('aro_v', [(math.cos(x) * .19, math.sin(x) * .19, 0) for x in a], .017, mat('volante_m', '#F6EEDC', rug=.35, esp=.6), 12, w); [tubo('raio', [(0, 0, -.02), (math.cos(x) * .19, math.sin(x) * .19, 0)], .010, cr, 8, w) for x in (.0, 2.2, 4.1)]; cil('buz', .045, .03, (0, 0, -.01), cr, n=22, pai=w); tubo('col_v', [(.30, .40, .97), (.56, .40, .82)], .022, pr, 10, v)
    for y in (.38, -.38): caixa('ass', (.52, .56, .18), (-.12, y, .50), est, pai=v, bis=.06); caixa('enc', (.17, .56, .62), (-.42, y, .82), est, (0, -.16, 0), pai=v, bis=.07)
    caixa('ass_t', (.35, 1.3, .55), (-.82, 0, .58), est, pai=v, bis=.07)
    # lamps, grille, bumpers, mirrors, plate, ribbon
    for sd in (-1, 1):
        torno('faro', [(.001, -.12), (.10, -.10), (.135, 0), (.14, .05), (.115, .06)], (1.66, sd * .56, .80), m, (0, math.pi / 2, 0), 32, v); torno('faro_a', [(.115, .05), (.142, .05), (.142, .075), (.115, .08)], (1.66, sd * .56, .80), cr, (0, math.pi / 2, 0), 32, v); esfera('faro_v', (.045, .112, .112), (1.715, sd * .56, .80), mat('faro_v%.1f' % farois, '#FFF4C4', rug=.1, esp=.8, emi=farois), v, 22); esfera('lant', (.05, .05, .08), (-1.80, sd * .56, .74), mat('lant', '#FF3A2A', rug=.2, emi=1.2), v, 16)
        tubo('ret_h', [(.62, sd * .80, 1.04), (.60, sd * .95, 1.09)], .012, cr, 8, v); o = esfera('ret', (.03, .085, .065), (.60, sd * .99, 1.12), cr, v, 18)
    [tubo('grade', [(1.955 - .50 * abs(y) ** 1.8, y, z) for y in np.linspace(-.36 + .10 * k, .36 - .10 * k, 11)], .014, cr, 8, v) for k, z in enumerate((.66, .59, .52))]; [tubo('para', [(sx * (2.10 - .32 * abs(y / .88) ** 3), y, .44) for y in np.linspace(-.88, .88, 21)], .055, cr, 14, v) for sx in (1, -1)]; [caixa('garra', (.07, .06, .24), (sx * 2.09, sd * .34, .46), cr, pai=v, bis=.028) for sx in (1, -1) for sd in (-1, 1)]; tubo('vinco', [(x, 0, z) for x, z in ((.75, 1.045), (1.2, 1.02), (1.55, .955), (1.80, .845))], .012, cr, 8, v)
    if placa_: caixa('placa_c', (.03, .46, .16), (2.12, 0, .47), mat('placa_c', '#FFF7DC', rug=.5), pai=v, bis=.012)
    if fita:   # wedding ribbon and bow on the hood
        ft = mat('fita_c', '#FFFFFF', rug=.55, emi=.12); [tubo('fita', [(1.86, 0, .80), (1.55, sd * .20, .965), (1.15, sd * .44, 1.03), (.72, sd * .70, 1.045)], .021, ft, 8, v) for sd in (-1, 1)]; [esfera('laco', (.07, .13, .075), (1.78, sd * .13, .89), ft, v, 18, (sd * .35, 0, 0)) for sd in (-1, 1)]; esfera('laco_c', .05, (1.80, 0, .885), ft, v, 14)
    portas_.update(rodas=R, volante=w); return v, portas_
def anda_rodas(R, f, q0, q1, r=.335):
    """spin the wheels: f(q) = metres travelled"""
    for o in R: o.rotation_mode = 'XYZ'; [(setattr(o, 'rotation_euler', (0, f(q) / r, 0)), o.keyframe_insert('rotation_euler', frame=q)) for q in range(q0 - 2, q1 + 3)]; reta(o)
def telefone(p, rot=(0, 0, 0), s=1., pai=None, suporte=True):
    """phone standing up, screen towards -y (draw the screen in 2D on it). 0.40 x 0.80 at s = 1"""
    v = vazio('fone', p, pai); v.rotation_euler = rot; v.scale = (s,) * 3; pr = mat('fone_p', '#1A1822', rug=.25, esp=.8); cr = mat('cromo', '#C9D2DE', rug=.16, met=.9, esp=.8); o = caixa('fone', (.44, .05, .84), (0, 0, .42), pr, pai=v, bis=0); bisel(o, .02, 4); caixa('aro_f', (.462, .034, .862), (0, .004, .42), cr, pai=v, bis=.016); caixa('btn', (.012, .02, .10), (.236, .004, .56), cr, pai=v, bis=.004)
    if suporte: caixa('gar', (.30, .09, .05), (0, .02, -.015), pr, pai=v, bis=.02); cil('hst', .03, .22, (0, .06, -.11), pr, n=14, pai=v); torno('ven', [(.001, .03), (.08, .025), (.12, 0), (.12, -.01)], (0, .06, -.21), pr, n=26, pai=v)
    return v
def bombeiro(p=(0, 0, 0), rot=0., s=1., pisca=None, q0=0, q1=1):
    """fire engine: cab with big windscreen, hose lockers, ladder, beacons. Front towards +x"""
    v = vazio('bomb', p); v.rotation_euler = (0, 0, rot); v.scale = (s,) * 3; m = mat('bomb_v', '#D4231F', rug=.28, esp=.6); br = mat('brancob', '#F0EADC', rug=.6); cr = mat('cromo', '#C9D2DE', rug=.16, met=.9, esp=.8); pr = mat('preto_c', '#201D27', rug=.6); am = mat('amar_s', '#F0B42E', rug=.5); fo = mat('forro', '#E9D9BC', rug=.8)
    caixa('chas', (6.2, 1.9, .30), (-.5, 0, .55), pr, pai=v, bis=.03); caixa('caix', (3.9, 2.3, 1.75), (-1.6, 0, 1.55), m, pai=v, bis=.07); caixa('fxb', (6.32, 2.34, .16), (-.45, 0, 1.02), br, pai=v, bis=.01)
    for i, x in enumerate((-3.0, -2.05, -1.10, -.15)): [caixa('arm', (.82, .05, .86), (x, sd * 1.16, 1.72), cr, pai=v, bis=.02) for sd in (-1, 1)]; [caixa('arr', (.80, .06, .03), (x, sd * 1.18, z), pr, pai=v, bis=0) for sd in (-1, 1) for z in np.arange(1.38, 2.1, .12)]
    caixa('cab_b', (1.75, 2.3, .95), (1.45, 0, 1.15), m, pai=v, bis=.08); caixa('cab_t', (1.70, 2.24, .16), (1.35, 0, 2.62), m, pai=v, bis=.06); caixa('cab_f', (.08, 2.16, 1.1), (.58, 0, 2.1), fo, pai=v, bis=0); [tubo('cab_p', [(x0, sd * 1.08, 1.6), (x1, sd * 1.04, 2.58)], .055, m, 10, v) for sd in (-1, 1) for x0, x1 in ((2.26, 2.08), (.62, .62), (1.45, 1.45))]; [caixa('ban', (.5, .8, .7), (.95, y, 1.65), mat('estofo2', '#3A3A48', rug=.7), pai=v, bis=.06) for y in (-.5, .5)]; caixa('dashb', (.3, 2.1, .2), (2.1, 0, 1.62), pr, pai=v, bis=.04)
    caixa('para_b', (.22, 2.4, .32), (2.42, 0, .62), cr, pai=v, bis=.05); [caixa('gr_b', (.06, 1.15, .045), (2.34, 0, z), cr, pai=v, bis=.012) for z in np.arange(.95, 1.45, .10)]; caixa('gr_f', (.04, 1.2, .56), (2.325, 0, 1.17), pr, pai=v, bis=0)
    for sd in (-1, 1): cil('far_b', .14, .06, (2.34, sd * .84, 1.18), mat('faro_v2.5', '#FFF4C4', rug=.1, esp=.8, emi=2.5), (0, math.pi / 2, 0), 26, pai=v); torno('far_a', [(.14, -.03), (.175, -.02), (.175, .04), (.14, .045)], (2.34, sd * .84, 1.18), cr, (0, math.pi / 2, 0), 26, v); [roda_c((x, sd * 1.05, .48), v, .48) for x in (1.45, -2.0, -.95)]
    [tubo('esc_b', [(-3.5, y, 2.72), (2.3, y, 2.98)], .045, cr, 10, v) for y in (-.32, .32)]; [tubo('deg', [(x, -.32, 2.72 + (x + 3.5) * .045), (x, .32, 2.72 + (x + 3.5) * .045)], .028, cr, 8, v) for x in np.arange(-3.3, 2.3, .36)]; caixa('esc_s', (.3, .8, .25), (-2.6, 0, 2.55), pr, pai=v, bis=.03); torno('mang', [(.16, -.10), (.42, -.10), (.42, .10), (.16, .10)], (-1.6, 0, 2.58), am, n=30, pai=v)
    for i, sd in enumerate((-1, 1)):
        k = mat('sir%d' % i, ('#FF3020', '#3A7CFF')[i], rug=.15, emi=6.); o = torno('sirene', [(.001, .24), (.09, .22), (.13, .14), (.14, 0)], (1.55, sd * .62, 2.70), k, n=24, pai=v); L_ = luz((1.55, sd * .62, 3.05), 0, ('#FF4030', '#4A88FF')[i], .15); L_.parent = v
        for q in range(q0 - 2, q1 + 3): L_.data.energy = 260 if ((q // 5) % 2) == i else 0; L_.data.keyframe_insert('energy', frame=q); o.scale = (1.12,) * 3 if ((q // 5) % 2) == i else (.94,) * 3; o.keyframe_insert('scale', frame=q)
        reta(L_.data); reta(o)
    return v
