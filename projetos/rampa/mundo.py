# mundo.py : one place per scene
from rampa3d import *
import plano, praia3d as PR3
from plano import CLIPES, SOLF, SOLK, SOLO
def cam_(c, pos, v=None, **k): q0, q1 = Q_(c); return caminhao_b(q0=q0, q1=q1, pos=pos, gira=(lambda q: v * q) if v else k.pop('gira', None), **k)
def placas(*ys): [placa_l((6.2, y, float(alt(y)) - .1), rot=PI) for y in ys]
def A1(): serra_t(60); cam_('A1', plano.pos_A, plano.VA, brasa=lambda q: .5); placas(-20., 40.)
def T1(): serra_t(60); cam_('T1', plano.pos_T, plano.VA, brasa=lambda q: .15, idade='7'); placas(-20., 40.)
def B1():
    q0, q1 = Q_('B1'); jardim(q0, q1); seis((.60, 4.45, 1.42), .92); torno('prato', [(.001, 0), (.27, 0), (.36, .02), (.37, .035), (.27, .018), (.001, .016)], (0, 2.66, .92), mat('bl_prato', '#FFFFFF', rug=.2, esp=.7), n=44); torno('pe_p', [(.14, 0), (.12, .02), (.03, .05), (.03, .11), (.10, .13)], (0, 2.66, .79), mat('bl_prato', '#FFFFFF', rug=.2, esp=.7), n=30)
def C1():
    serra_t(60); v, d = cam_('C1', plano.pos_C, plano.VA, brasa=lambda q: .35 + .65 * plano.lisa((q - 286) / 40.), porta=False); pr = mat('preto_c', '#201D27', rug=.6); caixa('pedal', (.10, .30, .24), (.74, .60, 1.33), mat('rp_ped', '#C8CCD8', rug=.4, met=.5), (0, .5, 0), pai=v, bis=.02); [caixa('pedr', (.03, .28, .02), (.70, .60, 1.27 + .05 * i), pr, (0, .5, 0), pai=v, bis=0) for i in range(4)]; tubo('peda', [(.76, .60, 1.33), (.98, .60, 1.50)], .025, pr, 8, v); l_ = luz((.2, 1.7, .9), 10., '#FF6A2A', .2); l_.parent = v
def D1():
    serra_t(60); cam_('D1', plano.pos_D, plano.VD, brasa=lambda q: .6, carreta=True); q0, q1 = Q_('D1'); placas(-26., 14.)
    y = plano_y('YCA'); trailer_c((-6.0, y, float(alt(y)) + .02), rot=PI / 2, s=1.08)
    v, d = carro(cor='#F4F4F8', cor2='#20222E', fita=False, farois=2., placa_=True); tomba(v, plano.pos_P, q0, q1); caixa('barra', (.26, .92, .08), (.0, 0, 1.93), mat('preto_c', '#201D27', rug=.6), pai=v, bis=.02); [caixa('gir', (.20, .34, .15), (.0, s * .27, 2.03), emis('gir%d' % s, ('#FF2A2A', '#2A5AFF')[s > 0], lambda q, s=s: (5. if (q // 5) % 2 == (s > 0) else .4) if q > 436 else .2, ('#C82A2A', '#2A4AC8')[s > 0]), pai=v, bis=.04) for s in (-1, 1)]
    [caixa('pf', (1.1, .012, .30), (.18, s * .845, .72), mat('rp_pf', '#2A4A9A', rug=.4), pai=v, bis=0) for s in (-1, 1)]
def plano_y(n): return dict(YCA=-20. + plano.VD * (420 - 370) - 2.8)[n]
def F1():
    serra_t(200, y0=20., y1=420., cidade_=True, dirs=SOLF, ya=231., arv=1.); cam_('F1', plano.pos_F, .86, brasa=None, teto=False, tras=False, carreta=False); q0, q1 = Q_('F1'); y = 238.; z = float(alt(y)); r = rg(5)
    casa_s((0., y, z), 0., '#F8DDA0', '#C8503E', '#2E8C94', 0, s=1.75); [bexiga((x, y - 6.5 + dy, z + h), c, q0=q0, q1=q1, seed=i, s=5.) for i, (x, dy, h, c) in enumerate(((-5.4, 0, 6.2, '#FFD25A'), (-6.8, .4, 7.4, '#FF6A8A'), (-4.6, .5, 8.0, '#5AC8FF'), (5.6, 0, 6.4, '#7AE07A'), (6.9, .3, 7.6, '#FF8AD0'), (4.8, .5, 8.2, '#FFD25A')))]; seis((3.9, y - 7.2, z + 3.4), 2.1)
    PR.bandeiras((-7.5, y - 4.8, z + 7.2), (7.5, y - 4.8, z + 7.2), 17, ('#FF6A8A', '#FFD23E', '#4AA8E8')); CO = ('#A8C8E0', '#F0B8A0', '#B8D8B8', '#F4C8B0', '#E8E0C8', '#B8C0E8'); TL = ('#5A5A7A', '#7A4A3E', '#6A5A6E', '#8A4A3E')
    for i, (x, dy) in enumerate(((-24, 4), (24, 2), (-38, 26), (-12, 34), (14, 36), (40, 24), (-58, 10), (58, 8), (-30, 62), (2, 70), (32, 64), (-66, 48), (66, 50))): casa_s((x, y + dy, z - .1), r.uniform(-.2, .2), CO[i % 6], TL[i % 4], '#3E6A7E', i, 1 if i % 2 else -1, 1.5)
    caixa('igr', (7, 10, 12), (-20, y + 92, z + 6), mat('rs_br', '#FBF4E8', rug=.6), bis=0); cil('igt', 5.2, 9., (-20, y + 88, z + 16.4), mat('rp_igt', '#B4483A', rug=.8), n=4, r2=.05, liso=False, rot=(0, 0, PI / 4)); [N.arvore((x, y + dy, z), 2.6, i) for i, (x, dy) in enumerate(((-13, -2), (13.5, -3), (-31, 14), (30, 14), (-6, 24), (22, 26)))]
    caixa('entr', (3.2, 9., .08), (.6, y - 7., z + .05), mat('rp_conc', '#D8CEC8', rug=.9), bis=0)
def G1(): rampa_t(200, dirs=SOLF, placa_k=dict(p=plano.PLG, s=1.35), solta=((-3.4, 3.4, 26, 60), 1500, 1, (.03, .07)))
def H1():
    q0, q1 = Q_('H1'); rampa_t(130, dia=True, vx=plano.VXH, solta=((-3.4, 3.4, 1., 13.), 1700, 1, (.022, .055))); cam_('H1', plano.pos_H, None, gira=plano.yH, brasa=None)
    w = bpy.context.scene.world.node_tree.nodes; bg = [n for n in w if n.type == 'BACKGROUND']; f0 = [n.inputs[1].default_value for n in bg if not n.inputs[1].links]; bg = [n for n in bg if not n.inputs[1].links]; S_ = [(o, o.data.energy) for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type == 'SUN']
    PC3.EXTRA.append(lambda q: ([setattr(n.inputs[1], 'default_value', f * (.22 + .78 * plano.dia_H(q))) for n, f in zip(bg, f0)], [setattr(o.data, 'energy', e * (.05 + .95 * plano.dia_H(q))) for o, e in S_]))
def I1(): rampa_t(60); cam_('I1', plano.pos_I, plano.VJ, brasa=lambda q: .8, bolo_pos=plano.bolo_I, vira=lambda q: 3.4 * plano.lisa((q - 921) / 22.) - 2.6 * plano.lisa((q - 958) / 14.))
def J1():
    q0, q1 = Q_('J1'); rampa_t(60, sulco=plano.sulco_J, q0=q0, q1=q1, solta=((-3.4, 3.4, 32.6, 39.), 900, 1, (.022, .055))); cam_('J1', plano.pos_J, brasa=lambda q: .8 * (1 - plano.lisa((q - 1000) / 40.)), gira=lambda q: plano.yJ(q) * .55, bolo_pos=plano.bolo_I)
    L_ = [(991, 1043, lambda k, s=s: np.array([s * 1.1, plano.yJ(k) + .55, float(hr(plano.yJ(k))) + .15]), (lambda k, s=s, a=a: (s * (.17 if a else .09), plano.VJ * max(0, 1 - (k - 990) / 56.4) * (.95 if a else .75) + .05, .20 if a else .14)), (.05, .06, .05)) for s in (-1, 1) for a in (0, 1)]; voam(L_, 5, 620, (.06, .17), ymax=33.7)
def corte_s(X, Z, rr, extra=True, pos=None, q0=0, q1=1, fundo=True, z1=-1.35, escuro=1., seed=2):
    """single stones in front of the cut face; pos(q) -> (n, 2) x and z of every stone"""
    r = rg(seed); n = len(X); V0, F0 = ico(2); nv = len(V0); R0 = rot_z(r.uniform(0, 6.28, n)); T = np.c_[rr * r.uniform(.94, 1.1, n), rr * .95, rr * r.uniform(.88, 1.02, n)]; base = V0[None] * T[:, None, :]; C = np.repeat(np.array([lin(c) for c in PALP])[r.integers(0, len(PALP), n)] * r.uniform(.9, 1.12, (n, 1)), nv, 0); F = (F0[None] + np.arange(n)[:, None, None] * nv).reshape(-1, 3); yy = plano.YC - .02 + r.uniform(-.02, .03, n)
    P0 = np.c_[X, yy, Z]; V = lambda xz: (base + np.c_[xz[:, 0], yy, xz[:, 1]][:, None, :]).reshape(-1, 3).astype(np.float32); o = malha('pedraz', V(np.c_[X, Z]), F, mat('pedra', rug=0.75, esp=0.25, atrib='cor'), liso=True, cor=C)
    if pos: PC3.EXTRA.append(lambda q: (o.data.vertices.foreach_set('co', V(pos(q)).ravel()), o.data.update()))
    return o
def solo(topo=True, x=14., furo=None):
    """what is behind and under the stones: dark bed, rock, grass far behind"""
    esc = pedrinha_m('rp_pedesc', 7., ('#7A6A66', '#9A8A80', '#5E5260'), neb=None); caixa('leitoc', (2 * x, 6., .92), (0, plano.YC + 3.10, -.475), esc, bis=0); rc = camada('rp_solo', ('#6E4A3E', '#90644E', '#B08466')); caixa('solo', (2 * x, 8., 12.), (0, plano.YC + 3.95, -6.94), rc, bis=0); r = rg(8); pedras('no_solo', np.c_[r.uniform(-x, x, 60), np.full(60, plano.YC - .04), r.uniform(-3.4, -1.25, 60)], r.uniform(.05, .20, 60), 4, 1, pal=['#A87A64', '#C89A80', '#7E5A50'])
    if topo: soltas_ = pedras('topo', np.c_[r.uniform(-x, x, 1500), plano.YC + r.uniform(.0, 5.8, 1500), np.full(1500, -.05)], r.uniform(.04, .10, 1500), 5, 1, pal=PALP, ach=(.7, 1.), irr=(.12, .05))
    malha('gr', [(-300, 5, -.25), (300, 5, -.25), (300, 500, 6), (-300, 500, 6)], [(0, 1, 2, 3)], capim_m()); g = rg(3); pinheiros(np.c_[g.uniform(-60, 60, 70), g.uniform(12, 70, 70), np.full(70, -.3)], g.uniform(4, 9, 70), 3, pal=('#2F6A4C', '#3E7E52', '#27583F', '#5E8E4E')); L.serra('#A07AA4', 900, 100, -80, 80, 9, z=-20)
def K1():
    q0, q1 = Q_('K1'); ceu_t(200, .92, 2.8, SOLK); solo(); cam_('K1', plano.pos_K, brasa=lambda q: .15); S_ = plano.malha_s(-8., 6., seed=4); c = np.array([0., .04]); X = S_[:, :2]
    for cx in (0., -3.55, -4.75): X = plano.empurra(np.c_[X, S_[:, 2]], np.array([cx, .03]), 0)
    corte_s(X[:, 0], X[:, 1], S_[:, 2]); r = rg(2); m = 260; a = r.uniform(.5, 1.0, m) * r.choice((-1, 1), m); cxs = r.choice((0., 0., -3.55, -4.75), m); pedras('monte', np.c_[cxs + a, plano.YC + r.uniform(-.05, .5, m), .30 * np.clip(1 - (np.abs(a) - .72) ** 2 / .06, 0, 1) * r.uniform(0, 1, m) - .04], r.uniform(.05, .10, m), 6, 1, pal=PALP, ach=(.8, 1.), irr=(.12, .05))
def L1():
    q0, q1 = Q_('L1'); ceu_t(200, .92, 2.8, SOLK); solo(); S_ = plano.SL; corte_s(S_[:, 0], S_[:, 1], S_[:, 2], pos=plano.pedras_L); w = vazio('rw'); f = lambda q: ((plano.roda_L(q)[0][0], plano.YC + .02, plano.roda_L(q)[0][1]), (0, -plano.roda_L(q)[1] * .0 + .16 * (q - 1167), 0)); r_g = roda_g((0, 0, 0), w, w=.36, s=1); tomba(w, f, q0, q1)
    v = caixa('eixo', (.16, 1.2, .16), (0, .8, 0), mat('preto_c', '#201D27', rug=.6), pai=None); tomba(v, lambda q: ((plano.roda_L(q)[0][0], plano.YC + .8, plano.roda_L(q)[0][1]), (0, 0, 0)), q0, q1); pl = caixa('paral', (1.5, .5, .07), (0, 0, 0), lata('#D8322E'), bis=.03); tomba(pl, lambda q: ((plano.roda_L(q)[0][0], plano.YC + .10, plano.roda_L(q)[0][1] + .66), (0, 0, 0)), q0, q1); ld = caixa('lado', (2.6, .4, 1.5), (0, 0, 0), lata('#D8322E'), bis=.05); tomba(ld, lambda q: ((plano.roda_L(q)[0][0] - .1, plano.YC + .30, plano.roda_L(q)[0][1] + 1.44), (0, 0, 0)), q0, q1); lf = caixa('ladof', (2.62, .42, .12), (0, 0, 0), lata('#FFF1D6'), bis=.02); tomba(lf, lambda q: ((plano.roda_L(q)[0][0] - .1, plano.YC + .29, plano.roda_L(q)[0][1] + .98), (0, 0, 0)), q0, q1)
    L_ = [(1190, 1288, lambda k: np.array([plano.roda_L(k)[0][0] - .50, plano.YC - .02, .02]), (-.035, -.004, .065), (.014, .010, .016))]; voam(L_, 4, 70, (.03, .075), .0075, piso=lambda x, y: -.4)
def ancinho3(q0, q1, f):
    """the wooden rake as a 3D thing: stick along +x, head at x = 0. f(q) = (place, turn)"""
    v = vazio('anc'); pau = mtex('rp_cabo', 'tabuado9', (1.2, 1.2), alt='tabuado9_alt', rug=.6, tinta='#D8944E', cor_mul=1.7); vm = mat('rp_cab', '#D8402E', rug=.5, esp=.5); aco = mat('aco_br', '#7A8296', rug=.3, met=.8, esp=.7); cil('cabo', .026, 1.75, (.88, 0, 0), pau, (0, PI / 2, 0), 14, pai=v); caixa('cab', (.05, .64, .05), (0, 0, 0), vm, pai=v, bis=.012); [cil('dente', .010, .15, (0, y, -.09), aco, n=8, pai=v, r2=.014) for y in np.linspace(-.30, .30, 10)]; tomba(v, f, q0, q1); return v
def N1():
    q0, q1 = Q_('N1'); ceu_t(200, .92, 2.8, SOLK); solo(topo=False); S_ = plano.SN; corte_s(S_[:, 0], S_[:, 1], S_[:, 2], pos=plano.pedras_N); r = rg(5); X = np.c_[r.uniform(-7, 7, 1300), plano.YC + r.uniform(.0, 5.6, 1300), np.full(1300, -.05)]; o = pedras('topo', X, r.uniform(.04, .09, 1300), 5, 1, pal=PALP, ach=(.7, 1.), irr=(.12, .05)); t = lambda q: plano.lisa((q - 1362) / 54.); tomba(o, lambda q: ((0, 0, -.13 * t(q)), (0, 0, 0)), q0, q1)
    cr = caixa('crosta', (14, 5.9, .16), (0, 0, 0), asfalto_m('rp_crosta', None), bis=.03); tomba(cr, lambda q: ((0, plano.YC + 2.93, -.30 + .20 * t(q)), (0, 0, 0)), q0, q1); mt = mat('rp_barro', '#8A8092', rug=.95); b = caixa('barro', (14, .03, .92), (0, 0, 0), mt, bis=0); tomba(b, lambda q: ((0, plano.YC + .10 - .155 * t(q), -.60), (0, 0, 0)), q0, q1)
    def f(q):
        a = 1416; u = plano.lisa((q - a + 13) / 13.) ** 2 if q < a else 1.; k = max(0., q - a); s = abs(math.cos(k * .42)) * math.exp(-k * .13) if q >= a else 0; ang = -1.25 * (1 - u) - .20 * s; return ((-.95, plano.YC + .75, -.0 + .06 + .16 * s), (0, ang, -.12))
    ancinho3(q0, q1, f)
def M1():
    q0, q1 = Q_('M1'); ond = PR3.Ondas(4.6, .035, 1300, 2.2, .42, False); PR3.ceu_p(20, SOLF); PR3.areia(foco=(0, -3)); PR3.mar_praia(ond, q0, q1, (0, 9.), (30., 24.)); longe(-2)
    PR3.guardasol((-2.7, -1.4), 1); PR3.toalha((-1.9, -.9), 1, .3); PR3.castelo_a((2.7, -2.0), 1.); PR3.palmeira((4.6, 1.0), 1.) if False else None; r = rg(3); x = np.arange(-7, .2, .02); [malha('rasto', [(a, -3.62 + s * .035, plano.zM + .012) for a in np.arange(-7, .1, .25) for s in (-1, 1)], np.array([(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(27)]), mat('rp_rasto', '#B8915E', rug=.95))]
def O1():
    q0, q1 = Q_('O1'); rampa_t(100, dirs=SOLO, m=asfalto_m('rp_dura', NEB), rastro=0., placa_k=dict(rot=PI / 2, p=plano.PLO, s=1.5)); cam_('O1', plano.pos_O, .56, cor='azul', brasa=None, bolo=False)
def P1(): rampa_t(200, dia=True, rastro=.16, solta=((-3.4, 3.4, 50.5, 60.), 2200, 1, (.022, .060)))
YQ = 31.
def parado(c, **k): z = plano.pos_J(1100); return caminhao_b(pos=lambda q: z, q0=Q_(c)[0], q1=Q_(c)[1], **k)
def Q1():
    q0, q1 = Q_('Q1'); rampa_t(200, dirs=SOLF, sulco=lambda q: plano.YP, q0=q0, q1=q1, solta=((-3.4, 3.4, 3., 17.), 1900, 1, (.03, .085))); parado('Q1', bolo=False); bolo_b((0, 0, 0), None, 1.0, '6') and None
    v = [o for o in bpy.data.objects if o.name.startswith('bolo')][-1]; tomba(v, lambda q: (plano.bolo_Q(q), (.0, .03 * math.sin(q * .2), -.35)), q0, q1)
def S1():
    q0, q1 = Q_('S1'); rampa_t(200, dirs=SOLF, sulco=lambda q: plano.YP, q0=q0, q1=q1, solta=((-3.4, 3.4, 3., 17.), 1300, 1, (.03, .08))); parado('S1', bolo=False); y = 7.2; z = float(hr(y)); cl = mat('rs_toalha', '#FFF4EA', rug=.85); caixa('mt', (1.9, .95, .05), (0, y, z + .785), cl, bis=.02); [malha('ms', [(sx * .97 * a0, y + yy, z + h) for a0, h in ((1, .80), (-1, .80), (-1., .0), (1., .0))], [(0, 1, 2, 3)], cl) for sx, yy in ((1, -.49), (1, .49))]; caixa('mf', (1.95, .012, .05), (0, y - .50, z + .16), mat('rs_fitam', '#FF6A8A', rug=.7), bis=0); [malha('ml', [(s * .97, y - .49, z + .80), (s * .97, y + .49, z + .80), (s * .97, y + .49, z + .0), (s * .97, y - .49, z + .0)], [(0, 1, 2, 3)], cl) for s in (-1, 1)]
    bolo_b((0, y - .02, z + .815), None, 1.05, '6', 0., abre=lambda q: plano.lisa((q - 1819) / 9.) * 1., q0=q0, q1=q1); LC = ('#FFD25A', '#FF6A5A', '#5AC8FF', '#7AE07A', '#FF8AD0'); w = mtex_('rs_pau', 'dormente', (1, 1), alt='dormente_alt', rug=.9, tinta='#B08A6A', cor_mul=1.15); PS_ = [(-3.0, 9.6), (3.0, 9.6), (-2.6, 16.6), (2.6, 16.6)]; [cil('ps', .05, 3.2, (x, yy, float(hr(yy)) + 1.5), w, n=12) for x, yy in PS_[:2]]
    A_ = [np.array([x, yy, float(hr(yy)) + (3.1 if i < 2 else 3.3)]) for i, (x, yy) in enumerate(PS_)]
    for j, (a, b) in enumerate(((0, 1), (0, 2), (1, 3), (2, 3), (0, 3))):
        T = np.linspace(0, 1, 13); C_ = [A_[a] + (A_[b] - A_[a]) * t - [0, 0, 1.9 * t * (1 - t)] for t in T]; tubo('fl', C_, .010, FIOM(), 6); [(cil('sq', .022, .05, c - [0, 0, .03], FIOM(), n=10), esfera('lp', (.055, .055, .072), c - [0, 0, .10], mat('rs_lp%d' % ((i + j) % 5), LC[(i + j) % 5], emi=2.2), None, 14)) for i, c in enumerate(C_[1:-1])]
    [bexiga((x, yy, float(hr(yy)) + h), LC[i % 5], q0=q0, q1=q1, seed=i, s=1.3) for i, (x, yy, h) in enumerate(((-3.0, 9.5, 3.7), (-2.7, 9.6, 4.0), (3.0, 9.5, 3.7), (3.3, 9.6, 4.0), (2.75, 9.7, 4.15)))]; [luz((x, 6.2, z + 2.6), 26, '#FFD9A0', .5) for x in (-1.4, 1.4)]; [presente((x, yy, float(hr(yy)) + .05), d, c, f, ro) for x, yy, d, c, f, ro in ((-1.35, 6.2, (.45, .4, .36), '#4AA8E8', '#FFFFFF', .2), (1.4, 6.3, (.42, .42, .5), '#7AD07A', '#FF6A5A', -.2))]
