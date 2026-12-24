# mundo.py : one place per scene
from lixeira3d import *
from aviao3d import _liso
import plano
from plano import CLIPES
Q_ = lambda c: CLIPES[c]['q']
def move(v, pose, q0, q1): tomba(v, pose, q0, q1)
def bin_(): return lixeira(plano.LP, plano.LR)
def A1(c='A1'): q0, q1 = Q_(c); praca(q0, q1, baloes=((2.5, 6.5, 3.0), (-3.6, 11., 3.4))); bin_(); canteiro((1.9, 2.9, 0), 1.6, .7, 3)
def B1(): A1('B1')
def C1(): q0, q1 = Q_('C1'); praca(q0, q1, cast=(3.4, 36), roda=(-12., 42.)); boca_dentro(q0, q1); luz((0, -1.0, 1.7), 14, '#FFD8C8', .4)
def C2(): A1('C2')
def D1():
    q0, q1 = Q_('D1'); praca(q0, q1, lojas=False, cast=(5.5, 34), roda=(-9., 38.), baloes=((-3.4, 2.2, 3.0),)); [loja((s * 7.2, 6.0, 0), 4.35, 5.6, 0, *LOJAS[1 + (s > 0)], seed=1 + (s > 0)) for s in (-1, 1)]; muro_s(plano.abre_D, q0, q1)
def E1():
    q0, q1 = Q_('E1'); praca(q0, q1, lojas=False, fundo=False, baloes=((1.6, -2.2, 3.0),), giro=200); muro_s(plano.abre_E, q0, q1, enfeite=False, verde=False); [loja((x, -7.0 - 1.5, 0), 4.35, 5.4 + .4 * (i % 2), PI, *LOJAS[i % 6], seed=i) for i, x in enumerate((-8.8, -4.4, 0, 4.4, 8.8))]; [poste_p((x, -2.4, 0)) for x in (-2.6, 2.6)]; luz((0, 6.8, 2.0), 22, '#FFE8D0', .4)
def F1(): escadaria()
def F2(): q0, q1 = Q_('F2'); tunel(q0, q1); c, R = carrinho_g(cor='#3EB8C8'); anda_carro(c, R, lambda q: ((1.35, 15.5 - .085 * (q - q0), 0), (0, 0, -PI / 2)), q0, q1); luz((0, -3., 2.6), 60, '#FFE8D0', .8)
def anda_carro(v, R, pose, q0, q1, r=.25):
    move(v, pose, q0, q1); d = 0; a = np.array(pose(q0)[0][:2])
    for q in range(q0, q1 + 1): b = np.array(pose(q)[0][:2]); d += np.hypot(*(b - a)); a = b; [(setattr(w, 'rotation_euler', (0, d / r, 0)), w.keyframe_insert('rotation_euler', frame=q)) for w in R]
    [reta(w) for w in R]
def G1(): q0, q1 = Q_('G1'); corredor(q0, q1, 0, x0=-11, lamp=(-6.5, -3., .5, 4.)); c, R = carrinho_g(); anda_carro(c, R, plano.cart_G, q0, q1); porta_t((-3.2, 2.24, 0)); porta_t((2.6, 2.24, 0), 0, '#E8A02E'); arara((.7, 1.75, 0), 0, seed=4); cartaz((-1.3, 2.25, 1.9), .9, 1.2, '#FFE08A', '#E8433E')
def barbeiro():
    cadeira_b((.05, .62, 0), 0., '#3E7AD8'); poste_b((1.35, 2.05, 1.30), 1.25, 0, 1700); INT.moldura((-.95, 2.22, 1.85), 1.0, 1.1, .09, tela=(_liso('espelho', '#9CC4DC', '#DDF2FC', .12), (0, 0, 1, 1))); caixa('bal', (1.7, .40, .08), (-.95, 2.02, 1.10), CREM(), bis=.02); [frasco((-1.55 + i * .22, 2.0, 1.14), ('#3EB8A8', '#E8743A', '#8A5AC8', '#4A90E0', '#E8B83E')[i], i, 1.1) for i in range(5)]
    r = rg(6); pedras('tufo', np.c_[r.normal(.1, .42, 46), r.normal(.35, .30, 46), np.zeros(46)], r.uniform(.03, .08, 46), 4, 1, pal=['#FF5AA0', '#FF8AC0', '#E03A84'], irr=(.5, .3))
def G2(): q0, q1 = Q_('G2'); corredor(q0, q1, 1, cano_=False); barbeiro(); luz((-.6, -1.6, 2.4), 40, '#FFF0DC', .6)
def H1(): q0, q1 = Q_('H1'); corredor(q0, q1, 1, cano_=False); barbeiro(); luz((-.2, -1.6, 2.4), 44, '#FFF0DC', .6)
def G3():
    q0, q1 = Q_('G3'); corredor(q0, q1, 2, cano_=False); cozinha(-.95, 2.24); mesa_r((0, .28, 0)); banco_r((0, .85, 0)); mesa_r((1.7, 1.35, 0), .5); banco_r((1.35, 1.55, 0), '#3E8AE0'); banco_r((2.15, 1.5, 0), '#FFC83E'); cartaz((1.5, 2.25, 1.95), 1.0, 1.2, '#8AD4F0', '#5A3AA8', k=1); luz((.3, -1.5, 2.3), 42, '#FFF0DC', .6)
def I1():
    q0, q1 = Q_('I1'); corredor(q0, q1, 3, yf=2.3, cano_y=2.13); P = plano.ESC_P; escotilha(P, plano.abre_I, q0, q1); cano_l([(P[0], 1.98, 1.90), (P[0], 1.98, 2.95)], .24, passo=.9); caixa('gola', (.62, .50, .30), (P[0], 2.05, 1.98), INOX2(), bis=.03); porta_t((-2.6, 2.24, 0), 0, '#3EA07A'); cartaz((1.75, 2.25, 1.85), .9, 1.2, '#FFB0C0', '#1F7A6A', k=0); [caixa('cxp', (.62, .62, .5), (1.9 + dx, 1.8, .25 + dz), mat('cxp%d' % j, ('#C89A5E', '#D8AE74', '#B8864A')[j], rug=.9), bis=.015) for j, (dx, dz) in enumerate(((0, 0), (.7, 0), (.3, .5)))]
    b = torno('bojo', [(.24, -.50), (.33, -.34), (.43, -.14), (.45, 0), (.43, .14), (.33, .34), (.24, .50)], (0, 0, 0), INOX(), n=36); b.rotation_mode = 'XYZ'
    for q in range(q0 - 2, q1 + 3): x, y, z, h = plano.bojo_I(q); b.location = (x, y, z); b.rotation_euler = (0, h * PI / 2, 0); b.scale = (1, 1, 1) if q >= 696 else (.5, .5, .5); [b.keyframe_insert(k, frame=q) for k in ('location', 'rotation_euler', 'scale')]
    reta(b); luz((-.3, -1.6, 2.4), 46, '#FFF0DC', .6)
def J1():
    q0, q1 = Q_('J1'); dentro_cano(q0, q1); v = saco3((0, 0, 0), .56); tomba(v, lambda q: ((.05 * math.sin(q * .33), 1.06 + .06 * math.sin(q * .17), -.12 + .05 * math.sin(q * .41)), (1.35 + .16 * math.sin(q * .23), .22 * math.sin(q * .31), .3 * math.sin(q * .19))), q0, q1); luz((0, .3, .3), 5, '#FFFFFF', .2)
def J2():
    q0, q1 = Q_('J2'); prensa_l(q0, q1, plano.desce_J, monte=False); m = vazio('mt'); lixo((0, .5, 0), 17, 1.9, 1.2, .9, 3, m); chaves(m, 'scale', [(q, (1 + .10 * (1 - plano.monte_J(q)), 1, plano.monte_J(q))) for q in range(q0 - 2, q1 + 3)])
def K1(): q0, q1 = Q_('K1'); corredor(q0, q1, 0); c, R = carrinho_g(); move(c, plano.cart_K1, q0, q1); porta_t((-2.9, 2.24, 0)); arara((2.4, 1.75, 0), 0, seed=2); cartaz((1.0, 2.25, 1.9), .9, 1.2, '#FFE08A', '#E8433E')
def K2(): q0, q1 = Q_('K2'); corredor(q0, q1, 2); c, R = carrinho_g(); anda_carro(c, R, plano.cart_K2, q0, q1); porta_t((-1.9, 2.24, 0), 0, '#C84A6A'); cartaz((.3, 2.25, 1.9), .9, 1.2, '#8AD4F0', '#5A3AA8', k=1); porta_t((2.2, 2.24, 0), 0, '#3EA07A')
def L1(): q0, q1 = Q_('L1'); prensa_l(q0, q1, lambda q: 4.2); v = saco3((0, 0, 0), .95); tomba(v, plano.saco_L, q0, q1)
def L2(): q0, q1 = Q_('L2'); prensa_l(q0, q1, plano.desce_L2, cano_=False); saco3((.05, -.62, .42), .85).rotation_euler = (.35, .2, .4); luz((.6, -2.2, .5), 22, '#FFE8D0', .3)
def L3():
    q0, q1 = Q_('L3'); prensa_l(q0, q1, plano.desce_L3, monte=False, cano_=False); caixa('barr', (4.6, .16, .30), (0, -1.42, plano.BARR - .15), listrado(esc=3.2), bis=.02); caixa('barr2', (4.6, .12, .72), (0, -1.42, .35), ferro_velho('pr_fer', '#8A90AA', '#B4BCD2', '#C87A4E'), bis=.02); [caixa('bpo', (.16, .20, 1.06), (x, -1.42, .53), AMAE(), bis=.02) for x in (-2.2, 2.2)]; r = rg(8); lixo((0, .5, .0), 7, 1.7, .5, .1, 8); luz((.3, -2.6, 2.0), 40, '#FFE8D0', .6)
def T1():
    q0, q1 = Q_('T1'); praca(q0, q1, lojas=True, cast=(-4.5, 44), roda=(12., 46.), baloes=((-2.6, 5.5, 3.0),), lad=6.8); c, R = caminhao_lixo(); anda_carro(c, R, plano.lixeiro_T, q0, q1, .46); [saco3((x, y, 0), .7, None, i) for i, (x, y) in enumerate(((2.9, 1.2), (-2.6, 2.6)))]
def cortado(c):
    q0, q1 = Q_(c); ceu(60); terra_corte(q0, q1, 90., z1=-40.); longe(-3); mata(80, 170, 0, 5, .2, 2.95, c=(0, 0)); salas_t(vazio('salas')); aterro(q0, q1); mini_parque(vazio('mp', (0, 0, plano.ZT)), q0, q1); y, z, r = plano.CX; cano_aberto(-9.2, 9.2, y, z, r); trem_lixo(q0, q1, 8., y, z, .42 if c == 'Q1' else .16, n=36 if c == 'Q1' else 22, passo=1.9 if c == 'Q1' else 1.35, s=.70); luz((0, -9, 6), 260, '#FFF0DC', 3.); [luz((x, -1.6, 2.9), 26, '#FFF4E0', .5) for x in (-3.2, 0, 3.2)]
def Q1():
    from praia3d import palmeira; cortado('Q1'); palmeira((-12., 6, 0), 7., .9, 1); palmeira((12.5, 8, 0), 7.5, .9, 4)
def V1(): cortado('V1')
def S1():
    q0, q1 = Q_('S1'); dentro_cano(q0, q1); luz((0, .3, .3), 5, '#FFFFFF', .2)
def R1():
    q0, q1 = Q_('R1'); praca(q0, q1, baloes=((2.5, 6.5, 3.0), (-3.6, 11., 3.4))); bin_(); canteiro((1.9, 2.9, 0), 1.6, .7, 3)
