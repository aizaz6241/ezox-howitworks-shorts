# mundo.py : one place per scene
from dx_chai3d import *
import plano
from plano import CLIPES
Q_ = lambda c: CLIPES[c]['q']
FOG = ('#8797C6', 8., 40., .97)
def A1(): q0, q1 = Q_('A1'); noite('A1', rot=30); estacao(q0, q1, foco=6.); trem(plano.pos_A, q0, q1, plano.NA, 'x')
def B1():
    q0, q1 = Q_('B1'); noite('B1'); estacao(q0, q1, cidade=False, luzes=(-6, 0, 6)); f = lambda q: plano.lisa((q - 200) / 30.); luz_v(lambda q: (.4, -30 + 26 * plano.lisa((q - 200) / 66.), 3.2), lambda q: 2600 * f(q), '#FFF2C8', .3)
def C1(): q0, q1 = Q_('C1'); noite('C1'); estacao(q0, q1, foco=0.); trem(plano.pos_C, q0, q1, 4, 'x', roda=plano.VC, desde=1, loco_=False); L_ = luz((1.2, 0, 2.6), 26, '#FFE0B0', .4); PC3.EXTRA.append(lambda q: setattr(L_, 'location', (1.5, plano.rC(q) - 3., 2.9)))
def D1(): q0, q1 = Q_('D1'); noite('D1'); estacao(q0, q1, cidade=False, luzes=(-6, 0, 6)); luz((4.0, .3, 3.2), 26, '#FFDCA8', .5)
def E1(): q0, q1 = Q_('E1'); noite('E1'); estacao(q0, q1, cidade=False, luzes=(0, 6, 12), tenda=False); luz((6.2, 7.2, 3.3), 30, '#FFDCA8', .5)
def F1():
    q0, q1 = Q_('F1'); noite('F1', fog=FOG); estacao(q0, q1, foco=0., cidade=False, w=46.); campo(True, False); trem(plano.pos_F, q0, q1, 2, 'solto', roda=plano.VF, balanca=True); luz((3.6, 2.6, 3.4), 30, '#FFE6C8', .5)
    L_ = luz((0, 0, 3.), 1, '#FFF2C8', .3); PC3.EXTRA.append(lambda q: (setattr(L_, 'location', (.3, plano.pos_F(q) + 2.5, 3.0)), setattr(L_.data, 'energy', 800. * plano.lisa((q - 585) / 30.) * (1 - plano.lisa((q - 646) / 8.)))))
    def vivo(q): u = plano.lisa((q - 556) / 60.); return (12. - 7.5 * u, 80. - 52. * u, .55 + .42 * u)
    nevoeiro(FOG, vivo)
def H1(): q0, q1 = Q_('H1'); noite('H1', fog=FOG); estacao(q0, q1, foco=0., cidade=False, w=46.); campo(True, False); trem(plano.pos_H, q0, q1, 2, 'solto', roda=plano.VC, loco_=False, balanca=True); L_ = luz((1.2, 0, 2.6), 26, '#FFE0B0', .4); PC3.EXTRA.append(lambda q: setattr(L_, 'location', (1.5, plano.rC(q - 486) - 3., 2.9))); nevoeiro(('#8797C6', 7., 34., .97))
def I1():
    q0, q1 = Q_('I1'); noite('I1', fog=FOG); estacao(q0, q1, y0=-4.2, y1=14., cidade=False, bancos=(), tenda=False, extras=False, abaixo=False, col=False, luzes=()); campo(True, True)
    alavancas((LEV[0], LEV[1], ZP), plano.puxa_I, q0, q1, rot=math.pi); semaforo(plano.SI, plano.braco_I, plano.luz_I, rot=math.pi, lado=1, q0=q0, q1=q1)
    lampada_e((5.4, -.6, ZP + 2.6), None, 40.); m = m_('col1', '#2E7A6E', rug=.4); tubo('pl', [(5.9, -1.2, ZP), (5.9, -1.2, ZP + 3.4), (5.6, -1.0, ZP + 3.55), (5.4, -.6, ZP + 3.4)], .05, m, 12); [tubo('gd', [(x0, -3.9, ZP + h), (x1, -3.9, ZP + h)], .03, m_('col2', '#F2E4C4'), 8) for x0, x1 in ((2.0, 9.2),) for h in (.55, 1.05)]; [tubo('gd', [(x, -3.9, ZP), (x, -3.9, ZP + 1.05)], .03, m_('col2', '#F2E4C4'), 8) for x in np.arange(2.0, 9.3, 1.2)]; luz((4.4, 2.6, 3.6), 34, '#FFE6C8', .5); nevoeiro(('#8797C6', 7., 30., .97))
def trilha_n(c, ne, signal=True, vivo=None, foco=0.):
    q0, q1 = Q_(c); noite(c, fog=ne); via(-110, 110, foco=foco, soltas=1100); campo(); linha_t(-4.6); tufos((2.9, 6.5, foco - 7, foco + 8), 160, 4, (.10, .26)); tufos((-6.5, -2.9, foco - 7, foco + 8), 160, 5, (.10, .26)); [N.arvore((x, y, -.62), s, i, pal=('#3E6A5A', '#4E8060', '#2E5448', '#6A9A6A')) for i, (x, y, s) in enumerate(((7.4, -7, 1.7), (-7.8, -3, 1.8), (8.4, 9, 1.8), (-7.2, 13, 1.7), (9.5, 20, 2.)))]
    for o in bpy.data.objects:
        if o.name.startswith(('capim', 'tufo')): o.location.z = -.60
    signal and semaforo((-3.3, -6.2, -.5), lambda q: 1., lambda q: 1., rot=math.pi, lado=-1, q0=q0, q1=q1, h=6.6); return q0, q1
def expresso(q0, q1, pos, roda=None, n=1, farol=None): return trem(pos, q0, q1, n, 'meio', cor='verm', cl='verd', nome='EXPRESS', roda=roda, farol=farol or (lambda q: 1.))
def J1():
    q0, q1 = trilha_n('J1', ('#8797C6', 10., 46., .97)); expresso(q0, q1, plano.pos_J, n=2); L_ = luz((0, 0, 3.), 900, '#FFF2C8', .3); PC3.EXTRA.append(lambda q: setattr(L_, 'location', (.3, plano.pos_J(q) + 3.2, 3.0))); luz((3.4, 5.5, 3.2), 60, '#C8D6FF', .8); nevoeiro(('#8797C6', 10., 46., .97))
def L1(): q0, q1 = trilha_n('L1', ('#8797C6', 6., 30., .97)); expresso(q0, q1, lambda q: YSn); luz((1.0, 3.2, 3.2), 120, '#FFF2C8', .5); luz((4.4, 4.2, 3.2), 60, '#FFE6C8', .8); nevoeiro(('#8797C6', 6., 30., .97))
YSn = plano.YS
def lanterna_l(f, e=26.): L_ = luz((0, 0, 1), e, '#FFB860', .12); PC3.EXTRA.append(lambda q: setattr(L_, 'location', f(q))); return L_
def M1(): q0, q1 = trilha_n('M1', ('#8797C6', 5., 24., .97), foco=3.); expresso(q0, q1, lambda q: YSn); luz((.4, 2.0, 3.2), 150, '#FFF2C8', .5); lanterna_l(lambda q: tuple(np.array(plano.her_M(q)) + (.5, .35, .75))); nevoeiro(('#8797C6', 5., 24., .97))
def N1():
    q0, q1 = trilha_n('N1', ('#7888B8', 3., 8., .985), signal=False, foco=8.); v = vagao_p((0, plano.XN + LC / 2, 0), None, 'azul', 'x', 'meio', None, q0, q1, 3, luz_=.5); lanterna_l(lambda q: tuple(np.array(plano.her_N(q)) + (.45, .45, .75)), 30.); L2 = luz((.6, plano.XN - 2.2, 2.4), 1, '#FFD89A', .3); PC3.EXTRA.append(lambda q: setattr(L2.data, 'energy', 190 * plano.xis_N(q)))
    for m in bpy.data.materials:
        if m.name.startswith(('dc_xamar', 'dc_amar', 'dc_jl')): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0.
    nevoeiro(('#7888B8', 3., 8., .985), plano.fog_N)
def O1(): q0, q1 = Q_('O1'); leito_v(q0, q1, lambda q: plano.lisa((q - 1384) / 18.) * (.9 + .1 * math.sin(q * .7)))
def P1():
    q0, q1 = Q_('P1'); noite('P1', luar=1.5, rot=120); via(-60, 180, foco=30., soltas=0); campo(); linha_t(-5.6, -60, 160); vila(-26., range(-40, 150, 17)); morros(); r = rg(4); [N.arvore((x, y, -.62), r.uniform(1.4, 2.1), i, pal=('#3E6A5A', '#4E8060', '#2E5448', '#6A9A6A')) for i, (x, y) in enumerate(zip(r.uniform(-13, -8.5, 16), np.linspace(-20, 130, 16)))]
    a = vazio('fr'); base = vagao_p((0, .4 + LC / 2, 0), a, 'azul', 'solto', 'meio', None, q0, q1, 1, balanca=True); vagao_p((0, .4 + LC / 2 + PASSO, 0), a, 'azul', 'meio', 'meio', None, q0, q1, 2); engate(.4 + LC + VAO / 2, a); loco((0, .4 + 2 * PASSO + LL, 0), a, 'lar'); tomba(a, lambda q: ((0, plano.frente_P(q), .010 * math.sin(q * 1.3)), (0, 0, 0)), q0, q1)
    b = vazio('tr'); w = vazio('viradinho', (0, -.4 - LC / 2, 0), b); w.rotation_euler = (0, 0, math.pi); vagao_p((0, 0, 0), w, 'azul', 'solto', 'meio', None, q0, q1, 5, balanca=True); vagao_p((0, -.4 - LC / 2 - PASSO, 0), b, 'azul', 'x', 'meio', None, q0, q1, 6); engate(-.4 - LC - VAO / 2, b); tomba(b, lambda q: ((0, plano.tras_P(q), .010 * math.sin(q * 1.1)), (0, 0, 0)), q0, q1)
    jt = vazio('jt', (0, 0, 0)); caixa('eg', (.20, VAO + .3, .20), (0, 0, 1.02), m_('gancho', '#F0A030', rug=.35, met=.3), pai=jt, bis=.04); [cil('pn', .085, .34, (0, d, 1.02), ACO_(), n=16, pai=jt) for d in (-.22, .22)]; caixa('fol', (1.14, VAO - .2, 1.96), (0, 0, 2.24), m_('fole', '#2E2A38', rug=.85), pai=jt, bis=.03); tomba(jt, lambda q: ((0, plano.frente_P(q) if q < plano.QB else plano.tras_P(q), 0 if q < plano.QB else -30), (0, 0, 0)), q0, q1)
    L_ = luz((4., 0, 3.), 90, '#C8D6FF', .6); PC3.EXTRA.append(lambda q: setattr(L_, 'location', (4.4, plano.frente_P(q) - 1.5, 3.4)))
def Q1(): q0, q1 = Q_('Q1'); noite('Q1'); estacao(q0, q1, foco=2., placa_=(7.4, 13., ZP)); trem(plano.pos_Q, q0, q1, 4, 'x', roda=.165, loco_=False, desde=1); luz((2.6, -.6, 3.6), 24, '#FFE0B0', .4)
def R1():
    q0, q1 = Q_('R1'); noite('R1', rot=30); estacao(q0, q1, cidade=False); campo(True, False); cerca_f(); morros(); trem(plano.pos_R, q0, q1, 2, 'x', cor='verde', cl='verm'); luz((4.2, 3.0, 3.6), 30, '#FFE6C8', .5); L_ = luz((0, 0, 3.), 1, '#FFF2C8', .3); PC3.EXTRA.append(lambda q: (setattr(L_, 'location', (.5, min(plano.pos_R(q) + 2.5, 6.), 3.0)), setattr(L_.data, 'energy', 1000. * plano.lisa((q - 1862) / 14.) * (1 - plano.lisa((q - 1912) / 10.)))))
