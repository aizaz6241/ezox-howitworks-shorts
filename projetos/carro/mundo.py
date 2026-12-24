# mundo.py : one place per scene
from carro3d import *
import natureza as NA
from plano import CLIPES
Q_ = lambda c: CLIPES[c]['q']
MAD = lambda t='#C8A276': mtex('mad' + t, 'tabuado9', (.8, .8), alt='tabuado9_alt', fb=.6, rug=.8, tinta=t, cor_mul=1.7)
PAU = lambda: mtex('pau_l', 'dormente', (1, 1), alt='dormente_alt', rug=.9, tinta='#B8865A', cor_mul=1.2)
def poe(f, c, **k):
    q0, q1 = Q_(c); v, d = carro(**k); tomba(v, f, q0, q1); return v, d
def lago_furo(pose):
    """flat lake with a hole where the cabin is (no water inside the car)"""
    from carro2d_num import no_carro
    c = [no_carro(((pose[0][0], pose[0][1], 0), (0, 0, pose[1][2])), (x, y, 0)) for x, y in ((-.95, -.74), (.64, -.74), (.64, .74), (-.95, .74))]; o = [no_carro(((pose[0][0], pose[0][1], 0), (0, 0, pose[1][2])), (x, y, 0)) for x, y in ((-700, -700), (700, -700), (700, 700), (-700, 700))]; V = [(*p[:2], 0) for p in c + o]; m = malha('lago_f', V, [(4 + i, 4 + (i + 1) % 4, (i + 1) % 4, i) for i in range(4)], mat_lago('lago_t', forca=0)); return m
def margem(giro=40, furo=None):
    """over the water, looking back at the shore the car came from: wooden ramp, broken sign, trees, hills"""
    ceu(giro); f = lambda X, Y: np.where(Y > 14, -2.2 + np.clip((Y - 17.5 + .8 * np.sin(X * .35) + .4 * np.sin(X * .9)) * .55, 0, 3.4) + np.clip((Y - 40) / 90, 0, 1) * 14 * (.7 + .3 * np.sin(X * .04)), -2.2); terreno(f, (-200, 200, 8, 380), (170, 190), (0, 22)); lago_furo(furo) if furo else lago((0, 0, 0)); longe(-2); r = rg(3)
    x = r.uniform(-60, 60, 260); y = r.uniform(30, 90, 260); k = np.abs(x) > 3.5; z = f(x, y); pedras('mata2', np.c_[x[k], y[k], z[k]], r.uniform(1.8, 3.6, k.sum()), 4, 2, pal=['#4E7A3E', '#5E8C48', '#436A38', '#74A054'], ach=(.85, 1.3), irr=(.5, .3))
    [NA.arvore((a, b, float(f(np.array(a), np.array(b))) - .1), s, i) for i, (a, b, s) in enumerate(((-7.5, 23.5, 2.2), (7.8, 22.8, 2.4), (12.5, 26, 2.6), (-13, 26, 2.7)))]
    m = MAD(); [caixa('rampa', (2.7, .24, .06), (-2.3, 20.6 + i * .25, .95 - i * .022), m, (-.09, 0, r.normal(0, .015)), eixo=0, bis=.01) for i in range(26)]; [caixa('est', (.16, .16, 3.4), (-2.3 + s * 1.15, y_, -.7), PAU(), bis=.02) for s in (-1, 1) for y_ in (20.8, 22.6, 24.4)]; o = placa((1.6, 21.4, .3), 1.9, .8, -.25, .8); o.rotation_euler = (0, .16, -.25)
    P = np.c_[r.uniform(-26, 26, 420), r.uniform(18.2, 20.2, 420)]; VD.capim(np.c_[P, f(P[:, 0], P[:, 1])], r.uniform(.5, 1.3, 420), 5, VERDE, (8, 14)); return f
def A(): margem(); poe(plano.pose_A, 'A')
def Q(): margem(); _, d = poe(lambda q: plano.pose_A(q - plano.NQ), 'Q'); anda_rodas(d['rodas'], lambda q: q * .4, *Q_('Q'))
def G(): margem(60, plano.pose_G(490)); poe(plano.pose_G, 'G')
def I(): margem(60, plano.pose_I(740)); v, d = poe(plano.pose_I, 'I'); luz((.35, 3.7, .75), 14, '#FFF2DC', .3)
def J(): margem(80, plano.pose_J(845)); poe(plano.pose_J, 'J')
def estrada(giro=30, y0=-60, y1=140, fim=None):
    """country road through a wood (along y). fim = y where the lake starts"""
    ceu(giro); f = lambda X, Y: .05 * np.sin(X * .7) * np.sin(Y * .3) * (np.abs(X) > 3) + np.clip((np.abs(X) - 4.5) / 10, 0, 1) * (.8 + .5 * np.sin(Y * .09 + X * .1)) - (np.clip((Y - fim + .6 * np.sin(X * .4)) * .45, 0, 3.4) if fim else 0); terreno(f, (-160, 160, y0 - 10, 360), (150, 260), (0, 6)); longe(-2); r = rg(2)
    s = No('asfalto'); v = s.tc.outputs['Object']; a = s.ru(v, 1.3, 5, .6); b = s.ru(v, 38., 3, .7); c = s.mi(s.fx(a, .35, .65), '#4C4A56', '#605E6A'); c = s.mi(s.fx(b, .58, .7, 0, .5), c, '#9A97A2'); s.relevo(b, .5, .01); asf = s.fim(c, .85, .25, ('#CFE2F2', 60, 500, .6)); ye = (fim - .5) if fim else y1; ys = np.linspace(y0, ye, 160); malha('asf', [(x + .06 * math.sin(y * 1.7 + x), y, .035) for y in ys for x in (-2.35, 2.35)], np.array([(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(159)]), asf)
    br = mat('faixa_e', '#F6F0DC', rug=.8); [caixa('trc', (.13, 1.7, .012), (0, y, .040), br, bis=0) for y in np.arange(y0, ye - 1, 3.4)]; [malha('brd', [(x + s_ * .06, y, .045) for y in (y0, ye) for s_ in (-1, 1)], [(0, 1, 3, 2)], br) for x in (-2.15, 2.15)]
    k = 0
    for y in np.arange(y0, (fim - 2 if fim else y1), 4.6):
        for sd in (-1, 1): k += 1; NA.arvore((sd * (4.6 + r.uniform(0, 2.4)), y + r.uniform(-1.2, 1.2), 0), r.uniform(1.5, 2.2), k % 9)
    n = 420; x = r.uniform(8, 60, n) * r.choice((-1, 1), n); y = r.uniform(y0, (fim if fim else y1), n); pedras('mata2', np.c_[x, y, np.full(n, .3)], r.uniform(1.6, 3.4, n), 4, 2, pal=['#4E7A3E', '#5E8C48', '#436A38', '#74A054'], ach=(.9, 1.4), irr=(.5, .3)); return f
def B():
    estrada(20, -44, 90); y = plano.pose_B(100)[0][1]; tufos((2.4, 5.5, -40, 20), 260, 4, (.15, .4)); tufos((-5.5, -2.4, -40, 20), 260, 5, (.15, .4)); v, d = poe(plano.pose_B, 'B'); w = d['volante']; tomba(w, lambda q: ((.30, .40, .97), (0, -1.05, .16 * math.sin(q * .16))), *Q_('B')); o = telefone((-.02, -.56, 1.03), (0, 0, math.pi), .30); _segue(o, 'B')
def _segue(o, c):
    """the phone rides with the car"""
    p = np.array(o.location); tomba(o, lambda q: (tuple(p + np.array(plano.pose_B(q)[0])), (0, 0, math.pi)), *Q_(c))
def C():
    estrada(200, -70, 60); v, d = poe(plano.pose_B, 'C'); o = telefone((.04, -.48, 1.00), (0, 0, math.pi), .80); _segue(o, 'C'); L_ = luz((0, 0, 0), 9, '#FFF0DC', .3); tomba(L_, lambda q: (tuple(np.array(plano.pose_B(q)[0]) + [-.25, .35, 1.45]), (0, 0, 0)), *Q_('C'))
def D():
    estrada(30, -14, 60, 18.); lago((0, 160, -1.0), raio=500); m = MAD(); [caixa('rampa', (2.6, .24, .06), (2.3, 15.2 + i * .25, .02 + .55 * mov.lisa(i / 34.) ** 1.3), m, (.07, 0, 0), eixo=0, bis=.01) for i in range(36)]; [caixa('est', (.16, .16, 3.), (2.3 + s * 1.1, y, -1.1 + (y - 15) * .03), PAU(), bis=.02) for s in (-1, 1) for y in (17.4, 19.6, 21.8, 23.8)]; mata(110, 420, -.9, 6, c=(0, 90))
    placa((-3.0, 9.5, 0), 1.6, .8, .12, 1.1); v, d = poe(plano.pose_D, 'D'); anda_rodas(d['rodas'], lambda q: .6 * min(q, 239), *Q_('D')); tufos((2.4, 6, -4, 17), 200, 4, (.15, .4)); tufos((-6, -2.4, -4, 17), 200, 5, (.15, .4))
def tanque(yc, giro=50, fundo=-6.5, cores=('#4FB6C4', '#2A8FA4', '#17667C', '#0E4356')):
    """the lake cut open at y = yc: surface sheet, deep backdrop, bed with weed. Tint the cut with agua2d in 2D"""
    ceu(giro); o = malha('tampo', [(-260, yc, 0), (260, yc, 0), (260, 700, 0), (-260, 700, 0)], [(0, 1, 2, 3)], mat_lago('lago_t', forca=0)); o.visible_shadow = False; longe(-2); mata(120, 420, .3, 5, c=(0, 40)); r = rg(6)
    s = No('fundo_t'); v = s.tc.outputs['Object']; X = s.sep(v); n = s.ru(v, (.30, .30, .9), 4); d = s.ma('ADD', s.ma('MULTIPLY', X[2], -1. / -fundo), s.ma('MULTIPLY', s.ma('SUBTRACT', n, .5), .16)); c = cores[0]; k = len(cores) - 1
    for i in range(k): c = s.mi(s.fx(d, i / k, (i + 1) / k), c, cores[i + 1])
    s.l.new(c, s.b.inputs['Emission Color']); s.b.inputs['Emission Strength'].default_value = .55; m = s.fim(c, .8, .05); o = malha('fundo_ag', [(-40, yc + 11, fundo - 1), (40, yc + 11, fundo - 1), (40, yc + 11, -.01), (-40, yc + 11, -.01)], [(0, 1, 2, 3)], m); o.visible_shadow = False
    xs = np.linspace(-26, 26, 90); V = [(x, y, fundo + .25 * math.sin(x * .7) + .14 * math.sin(x * 2.1) + (.0 if y > yc else 0)) for y in (yc, yc + 11) for x in xs] + [(x, yc, fundo - 9) for x in xs]; malha('leito', V, [(i, i + 1, 91 + i, 90 + i) for i in range(89)] + [(180 + i, 181 + i, i + 1, i) for i in range(89)], camada('leito_c', ('#5A5236', '#7C7048', '#A0905E')))
    al = mat('alga', '#3E8A4A', rug=.6); [tubo('alga', [(x + .12 * math.sin(k * 1.1 + i), y, fundo + .1 + k * .32) for k in range(r.integers(5, 11))], .035, al, 6) for i, (x, y) in enumerate(zip(r.uniform(-7, 7, 34), r.uniform(yc + .4, yc + 7, 34)))]; pedras('ped_t', np.c_[r.uniform(-9, 9, 60), r.uniform(yc + .2, yc + 7, 60), np.full(60, fundo)], r.uniform(.1, .5, 60), 3, 2, pal=['#7E8468', '#8A8A6A', '#6E745C']); luz((0, yc - 3.5, -1.5), 150, '#CFF6F4', 1.); return r
def E1():
    tanque(1.0); v, d = poe(plano.pose_E1, 'E1'); p = d['porta']; q0, q1 = Q_('E1')
    tomba(p, lambda q: ((.68, 0, 0), (0, 0, -.16 * sum(math.exp(-((q - a) / 3.2) ** 2) for a in (276, 288, 301, 316, 330)))), q0, q1)
def H(): tanque(1.3); poe(plano.pose_H, 'H')
def F1():
    estrada(150, -40, 120); q0, q1 = Q_('F1'); bombeiro((.35, 2.6, 0), -G90_ - .30, 1., q0=q0, q1=q1); tufos((2.4, 6, -5, 12), 200, 4, (.15, .4)); tufos((-6, -2.4, -5, 12), 200, 5, (.15, .4)); [caixa('mour', (.13, .13, 1.2), (sd * 3.3, y, .5), PAU(), bis=.02) for sd in (-1, 1) for y in np.arange(-4, 12, 2.)]; [caixa('trv', (.06, 16, .12), (sd * 3.3, 4, z), PAU(), bis=.01) for sd in (-1, 1) for z in (.5, .9)]
G90_ = math.pi / 2
def K():
    """the car door alone, dry room on the left, the lake on the right"""
    ceu(70); zl = plano.NIVEL_K; o = malha('tampo', [(.10, -1.35, zl), (260, -1.35, zl), (260, 700, zl), (.10, 700, zl)], [(0, 1, 2, 3)], mat_lago('lago_t', forca=0)); o.visible_shadow = False; longe(-2); mata(120, 420, 1.2, 5, c=(0, 40))
    s = No('fundo_k'); v = s.tc.outputs['Object']; X = s.sep(v); n = s.ru(v, (.6, .6, 1.6), 4); d = s.ma('ADD', s.ma('MULTIPLY', X[2], -.30), s.ma('MULTIPLY', s.ma('SUBTRACT', n, .5), .2)); c = s.mi(s.fx(d, -.35, .25), '#4FB6C4', '#17667C'); s.l.new(c, s.b.inputs['Emission Color']); s.b.inputs['Emission Strength'].default_value = .55; m = s.fim(c, .8, .05); o = malha('fundo_ag', [(.1, 4.2, -3), (30, 4.2, -3), (30, 4.2, zl - .01), (.1, 4.2, zl - .01)], [(0, 1, 2, 3)], m); o.visible_shadow = False
    xs = np.linspace(.1, 26, 60); V = [(x, y, -.55 + .10 * math.sin(x * 1.7) + .06 * math.sin(x * 4)) for y in (-1.3, 4.2) for x in xs] + [(x, -1.3, -9) for x in xs]; malha('leito', V, [(i, i + 1, 61 + i, 60 + i) for i in range(59)] + [(120 + i, 121 + i, i + 1, i) for i in range(59)], camada('leito_c', ('#5A5236', '#7C7048', '#A0905E'))); r = rg(4); al = mat('alga', '#3E8A4A', rug=.6); [tubo('alga', [(x + .10 * math.sin(k * 1.1 + i), y, -.55 + k * .20) for k in range(r.integers(4, 7))], .03, al, 6) for i, (x, y) in enumerate(zip(r.uniform(.8, 5, 16), r.uniform(.4, 3.8, 16)))]; pedras('ped_t', np.c_[r.uniform(.5, 6, 26), r.uniform(-1., 3.6, 26), np.full(26, -.5)], r.uniform(.08, .28, 26), 3, 2, pal=['#7E8468', '#8A8A6A', '#6E745C'])
    fo = mat('forro', '#E9D9BC', rug=.8); m = mat('lata' + CARV[0], CARV[0], rug=.22, esp=.7); cr = mat('cromo', '#C9D2DE', rug=.16, met=.9, esp=.8); pr = mat('tapete_k', '#8E2A2A', rug=.95)
    caixa('piso_k', (9, 6, 3), (-4.42, 1.65, -1.5), pr, bis=.02); caixa('par_k', (9, .15, 12), (-4.42, 4.3, 5.0), fo, bis=0); caixa('frs_k', (9, .06, .10), (-4.42, 4.2, 1.28), cr, bis=.02); [caixa('gomo', (.05, .05, 1.2), (x, 4.2, .62), mat('estofo', '#B8402E', rug=.6), bis=.02) for x in np.arange(-6, 0, .30)]
    k = 1.55; z0 = -.30; v = vazio('pk', (0, 0, z0)); v.rotation_euler = (0, 0, -G90_); v.scale = (k,) * 3; d, mv = porta_c(v, m, 1); q0, q1 = Q_('K'); plano.JAN_K; t = mat('teto' + CARV[1], CARV[1], rug=.3, esp=.6); d.location = (.68, -.80, 0)
    tomba(d, lambda q: ((.68, -.80, 0), (0, 0, -.13 * sum(math.exp(-((q - a) / 3.4) ** 2) for a in (904, 918, 933, 946)))), q0, q1); tomba(mv, lambda q: ((-.58, .715, .885), (0, -14. * plano.JAN_K(q), 0)), q0, q1)
    w = vazio('mold_k', (0, -.80, 0), v); J = {a: np.array(b) for a, b in JAN.items()}; [tubo('pil', [tuple(J[a]), tuple(J[b])], .045, t, 12, w) for a, b in (('a0', 'a1'), ('b0', 'b1'), ('a1', 'b1'))]
    [caixa('lat_k', (3.2, .12, .78), (-1.92, .75, .64), m, pai=w, bis=.04), caixa('lat_k2', (3.2, .13, .05), (-1.92, .77, 1.02), cr, pai=w, bis=.015), caixa('sol_k', (4.4, .14, .5), (-1.3, .74, .05), m, pai=w, bis=.03)]; luz((-2.4, -2.6, 3.0), 210, '#FFF0D8', .8); luz((2.2, -3.4, .6), 90, '#CFF6F4', .8)
def ceu_cinza(sat=.22, val=.62):
    """turn the blue sky picture into a grey storm sky"""
    t = bpy.context.scene.world.node_tree
    for l in list(t.links):
        if l.to_node.type == 'BACKGROUND' and l.from_node.type == 'TEX_ENVIRONMENT': a, b = l.from_socket, l.to_socket; t.links.remove(l); h = t.nodes.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value = sat; h.inputs['Value'].default_value = val; t.links.new(a, h.inputs['Color']); t.links.new(h.outputs[0], b)
def L():
    """a house cut open: the hall on the left, a storm outside on the right, the front door edge-on in the middle"""
    q0, q1 = Q_('L'); mundo('ceu4_dia', amb='#8C9ABC', forca=.62, rot=120, chao='#6E7468'); ceu_cinza(); sol((-.5, .45, -.7), 1.5, '#DDE6FF'); terreno(lambda X, Y: np.where(X < .3, -1.2, -.16) + .05 * np.sin(X * .8) * np.sin(Y * .7) + np.clip((Y - 14) / 40, 0, 1) * 5, (-60, 90, -9, 160), (120, 150), (2, 2)); r = rg(5)
    pp = mtex('papel_l', 'damasco_cl', (.5, .5), alt='damasco_cl', fb=.3, rug=.8, tinta='#F6D9A8', cor_mul=1.1); mm = MAD('#B8743C'); tj = mtex('tij_l', 'tijolo', (.7, .7), rug=.9, tinta='#E8A07A', cor_mul=1.3); br = mat('sanca', '#F4E6D0', rug=.7); te = mat('telha', '#8E3A2E', rug=.8); es = mat('escuro_l', '#3A2A2E', rug=.9)
    caixa('piso_l', (7, 3.9, .30), (-3.62, .95, -.15), mm, bis=.01, eixo=0); caixa('par_l', (7, .2, 3.4), (-3.62, 2.95, 1.6), pp, bis=0); caixa('rod_l', (7, .06, .22), (-3.62, 2.83, .11), br, bis=.02); caixa('lam_l', (7, .05, .08), (-3.62, 2.83, 1.02), br, bis=.02); caixa('teto_l', (7.2, 3.9, .22), (-3.6, .95, 3.05), br, bis=.01)
    caixa('muro', (.24, 1.95, 3.1), (0, 1.98, 1.4), tj, bis=.02); caixa('verga', (.24, 1.7, .95), (0, .16, 2.62), tj, bis=.02); [caixa('bat', (.30, .10, 2.2), (0, y, 1.08), br, bis=.015) for y in (.99,)]; caixa('bat2', (.30, 1.1, .10), (0, .48, 2.16), br, bis=.015); [caixa('telh', (.5, 4.2, .10), (.55 - i * .42, .95, 3.02 + i * .22), te, (0, .50, 0), bis=.02) for i in range(17)]; caixa('degrau', (.9, 1.7, .16), (.62, .5, -.10), mat('conc', '#C9C2B8', rug=.9), bis=.03)
    d = vazio('folha', (.0, .94, 0)); caixa('fl', (.09, .98, 2.08), (0, -.49, 1.06), mtex('pt_l', 'tabuado9', (.7, .7), alt='tabuado9_alt', fb=.6, rug=.6, tinta='#3E8AA8', cor_mul=2.1), pai=d, eixo=2, bis=.015); [caixa('flb', (.12, .84, .07), (0, -.49, z), br, pai=d, bis=.015) for z in (.35, 1.05, 1.75)]; [esfera('mac_l', .045, (sx * .11, -.86, 1.02), mat('ouro_m', '#E0A83E', rug=.32, met=.55, esp=.8), d, 18) for sx in (-1, 1)]
    tomba(d, lambda q: ((0, .94, 0), (0, 0, plano.porta_L(q))), q0, q1)
    JO.lampiao((-1.7, 2.3, .82), s=1.2, luz_=0); caixa('mesinha', (.7, .5, .06), (-1.7, 2.35, .80), mm, bis=.015); [caixa('pmes', (.06, .06, .8), (-1.7 + a * .28, 2.35 + b * .18, .4), mm, bis=.01) for a in (-1, 1) for b in (-1, 1)]; [caixa('qd', (w, .06, h), (x, 2.82, z), mat('ouro_m', '#E0A83E', rug=.32, met=.55, esp=.8), bis=.02) for x, z, w, h in ((-1.05, 1.85, .62, .78), (-2.6, 1.95, .9, .66))]; [caixa('qd2', (w - .14, .07, h - .14), (x, 2.80, z), mat('tela_q', '#5E9AC4', rug=.6), bis=0) for x, z, w, h in ((-1.05, 1.85, .62, .78), (-2.6, 1.95, .9, .66))]; caixa('tap', (1.6, 1.3, .03), (-1.1, .7, .015), mat('tapete_l', '#B83A3A', rug=.95), bis=.01); luz((-1.6, -.4, 2.5), 95, '#FFE0B0', .4); luz((-1.0, -3., 1.8), 90, '#FFF0DC', .8)
    antes = set(bpy.data.objects); NA.arvore((0, 0, 0), 1.35, 4); NA.arvore((3.4, 2.4, 0), 1.5, 6); novo = [o for o in bpy.data.objects if o not in antes]; w = vazio('vento_a', (3.0, 4.6, -.2))
    for o in novo: o.parent = w
    tomba(w, lambda q: ((3.0, 4.6, -.2), (.03 * math.sin(q * .4), -.42 - .05 * math.sin(q * .55), 0)), q0, q1); [caixa('cer', (.10, .05, .95), (1.5 + i * .30, 3.0, .28), br, (0, -.05, 0), bis=.01) for i in range(24)]; [caixa('cer2', (7.4, .04, .08), (5., 3.04, z), br, bis=.01) for z in (.15, .55)]; caixa('cx_p', (.08, .08, 1.), (1.5, 1.4, .3), PAU(), bis=.01); caixa('cx_c', (.44, .24, .26), (1.5, 1.4, .92), mat('verm_s', '#D8402E', rug=.5, esp=.5), bis=.05); tufos((.6, 7, -1, 3), 190, 6, (.12, .30)); mata(26, 90, 0, 4, .2, 1.5, c=(2, 6), t=(2., 4.))
    s = No('fundo_l'); v = s.tc.outputs['Object']; X = s.sep(v); n = s.ru(v, (.6, .6, 1.6), 4); dd = s.ma('ADD', s.ma('MULTIPLY', X[2], -.22), s.ma('MULTIPLY', s.ma('SUBTRACT', n, .5), .2)); c = s.mi(s.fx(dd, -.9, .1), '#4FB6C4', '#17667C'); s.l.new(c, s.b.inputs['Emission Color']); s.b.inputs['Emission Strength'].default_value = .60; m = s.fim(c, .8, .05); o = malha('parede_ag', [(.13, 3.3, -9), (40, 3.3, -9), (40, 3.3, 0), (.13, 3.3, 0)], [(0, 1, 2, 3)], m); p = malha('tampo_l', [(.13, -.85, 0), (120, -.85, 0), (120, 300, 0), (.13, 300, 0)], [(0, 1, 2, 3)], mat_lago('lago_l', forca=0))
    for a in (o, p): a.visible_shadow = False; chaves(a, 'location', [(q, (0, 0, plano.agua_L(q) - (.01 if a is o else 0))) for q in range(q0 - 2, q1 + 3)])
def M():
    """under water, close to the driver's window"""
    fundao('#1E7E92', amb='#8AE0E4', forca=1.0, sol_=2.2, leito=lambda X, Y: -.9 + .22 * np.sin(X * .5 + 1) * np.cos(Y * .3) + .1 * np.sin(X * 1.6) * np.sin(Y * 1.2)); poe(plano.pose_M, 'M'); luz((-1.2, .4, 3.0), 170, '#DFFFFA', .8); luz((2.4, 1.2, 2.4), 90, '#9AF0F0', .8); luz((.25, 3.4, 1.6), 16, '#FFF0D8', .3)
def N():
    """the shore: two wet people on the grass, the car behind them in the lake"""
    ceu(60); f = lambda X, Y: -np.clip((Y - 4.2 - .5 * np.sin(X * .5) - .2 * np.sin(X * 1.7)) * .16, 0, 2.6) + np.clip((np.hypot(X, Y - 60) - 118) / 16, 0, 1) * (Y > 8) * 3.6; terreno(f, foco=(0, 3.)); lago((0, 60, -.12)); longe(); mata(128, 420, .6, 5, c=(0, 60)); tufos((-7, 7, -3.4, 3.6), 190, 4); tufos((-9, 9, 3.8, 5.0), 70, 5, (.35, .8)); seixos((-5, 5, -3.5, 4), 260); NA.arvore((-5.8, 5.4, 0), 1.6, 3); NA.arvore((7.2, 4.2, 0), 1.7, 6); JO.frente('verde', [(-1.9, -.7, .45), (1.9, -.8, .5)]); [JO.flor((x, y, 0), 1.2, k, i) for i, (x, y, k) in enumerate(((1.1, .6, '#F4F0EA'), (1.35, .4, '#FFD23E'), (-1.5, 1.0, '#E8524A')))]; poe(plano.pose_N, 'N')
def igreja():
    """church nave seen from the altar: open doors with daylight at the far end, coloured windows, pews with flowers, red carpet"""
    mundo('ceu4_dia', amb='#E8C8B4', forca=.52, rot=40, chao='#A8806A'); pd = mtex('pedra_i', 'marmore', (.35, .35), rug=.85, esp=.2, tinta='#F2DEC2', cor_mul=1.15); pd2 = mat('pedra_i2', '#F6E8D0', rug=.8); fl = mtex('piso_i', 'xadrez', (.35, .35), rug=.35, esp=.5); w = MAD('#B8743C'); vm = mat('tapete_i', '#C81E34', rug=.95); ou = mat('ouro_m', '#E0A83E', rug=.32, met=.55, esp=.8); br = mat('fita_c', '#FFFFFF', rug=.55, emi=.12)
    malha('piso_i', [(-7, -8, 0), (7, -8, 0), (7, 13, 0), (-7, 13, 0)], [(0, 1, 2, 3)], fl, [(-7, -8), (7, -8), (7, 13), (-7, 13)]); caixa('tapete_i', (1.7, 20, .02), (0, 3, .012), vm, bis=0); [caixa('tap_o', (.08, 20, .024), (sd * .80, 3, .013), ou, bis=0) for sd in (-1, 1)]
    [caixa('par_i', (.3, 21, 8), (sd * 5.6, 3, 4), pd, bis=0) for sd in (-1, 1)]; [caixa('fun_i', (4.4, .4, 8), (sd * 3.45, 13, 4), pd, bis=0) for sd in (-1, 1)]; caixa('fun_t', (2.6, .4, 4.6), (0, 13, 5.7), pd, bis=0); luzd = mat('dia_i', '#FFFBEA', emi=2.2); caixa('dia', (2.6, .1, 3.5), (0, 13.5, 1.75), luzd, bis=0); caixa('arco_i', (2.9, .5, .25), (0, 12.8, 3.45), pd2, bis=.05); [caixa('omb', (.22, .5, 3.4), (sd * 1.36, 12.8, 1.7), pd2, bis=.05) for sd in (-1, 1)]; [caixa('ptg', (1.2, .10, 3.2), (sd * 1.9, 12.4, 1.6), w, (0, 0, sd * .9), bis=.02, eixo=2) for sd in (-1, 1)]
    CORV = ('#E8432E', '#3E8AE0', '#FFC83E', '#3EA86A', '#B05AD0')
    def vitral(p, w_, h, eixo): [caixa('vt', (.06, w_ / 3 - .03, h / 5 - .03) if eixo else (w_ / 3 - .03, .06, h / 5 - .03), (p[0], p[1] + (i - 1) * w_ / 3, p[2] + (j - 2) * h / 5) if eixo else (p[0] + (i - 1) * w_ / 3, p[1], p[2] + (j - 2) * h / 5), mat('vt%d' % ((i * 2 + j) % 5), CORV[(i * 2 + j) % 5], rug=.2, emi=1.5), bis=0) for i in range(3) for j in range(5)]
    [vitral((sd * 5.42, y, 3.1), 1.1, 2.9, True) for sd in (-1, 1) for y in (1.4, 5., 8.6, 12.)]; torno('rosa', [(1.05, -.1), (1.25, -.1), (1.25, .1), (1.05, .1), (1.05, -.1)], (0, 12.75, 5.3), pd2, (G90_, 0, 0), 40); [cil('ros', .34, .08, (.62 * math.cos(a), 12.76, 5.3 + .62 * math.sin(a)), mat('vt%d' % (i % 5), CORV[i % 5], rug=.2, emi=1.5), (G90_, 0, 0), 22) for i, a in enumerate(np.arange(6) * math.pi / 3)]; cil('ros', .30, .08, (0, 12.76, 5.3), mat('vt2', CORV[2], rug=.2, emi=1.5), (G90_, 0, 0), 22)
    for sd in (-1, 1):
        for y in (-.8, 3.2, 7.2, 11.2): torno('col_i', [(.34, 0), (.34, .18), (.26, .28), (.22, .4), (.22, 4.6), (.30, 4.8), (.38, 5.), (.38, 5.15)], (sd * 4.1, y, 0), pd2, n=30); [tubo('ner', [(sd * 4.1 * math.cos(a), y, 5.1 + 2.6 * math.sin(a)) for a in np.linspace(0, G90_, 14)], .13, pd2, 10)]
        for k, y in enumerate(np.arange(1.5, 11, 1.55)):
            caixa('banco_i', (2.5, .46, .07), (sd * 2.42, y, .46), w, bis=.02, eixo=0); caixa('enc_i', (2.5, .08, .62), (sd * 2.42, y + .26, .78), w, (-.10, 0, 0), bis=.02, eixo=0); [caixa('pe_i', (.09, .56, 1.02), (sd * 2.42 + a * 1.24, y + .04, .51), w, bis=.03, eixo=2) for a in (-1, 1)]
            if k % 1 == 0: esfera('laco_i', (.07, .10, .07), (sd * 1.13, y - .26, 1.0), br, None, 14); pedras('flr', np.c_[np.full(7, sd * 1.12) + rg(k).normal(0, .06, 7), y - .27 + rg(k + 9).normal(0, .05, 7), rg(k + 3).uniform(.86, 1.12, 7)], np.full(7, .062), k, 1, pal=['#FF9AB4', '#FFFFFF', '#FFD0DC'])
    caixa('teto_i', (12, 21, .2), (0, 3, 8), pd, bis=0); luz((0, 11.6, 3.), 260, '#FFF4DC', .6); luz((-3., 5., 5.), 260, '#FFE6C4', .8); luz((3., 2., 5.), 300, '#FFE6C4', .8); luz((-.6, -3.4, 3.2), 250, '#FFF2E0', .8)
def O(): igreja()
def P(): igreja()
