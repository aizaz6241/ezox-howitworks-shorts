# mundo.py : one place per scene
from dx_kheer3d import *
import plano
from plano import CLIPES, YV, YS
def some_em(v, q_, q0, q1):
    """the whole piece v is gone from frame q_ on"""
    L = [v] + list(v.children_recursive)
    for o in L: [(setattr(o, 'hide_render', q >= q_), o.keyframe_insert('hide_render', frame=q)) for q in (q0 - 2, q_ - 1, q_)]
def carro_(c, pos, y=lambda q: 0., **k):
    q0, q1 = Q_(c); g0 = pos(q0)[0][1]; return gaari(q0, q1, pos, lambda q: pos(q)[0][1] - g0, **k)
def transito(c, L):
    """other cars and rickshaws: (kind, x, y at frame q0, metres per frame, colour)"""
    q0, q1 = Q_(c)
    for i, (t, x, y, v_, cor) in enumerate(L):
        rot = math.pi / 2 if x < 0 else -math.pi / 2
        if t == 'rk': v, R = riksha(cor=cor); r = .24
        else: v, D_ = carro_t(((0, 0, 0), (0, 0, 0)), farois=1.) if cor is None else carro((0, 0, 0), (0, 0, 0), cor=cor, cor2='#FFF2DC', fita=False, farois=1.); R = D_['rodas']; r = .335
        def f(q, x=x, y=y, v_=v_): Y = y + v_ * (q - q0); p = pose_g(Y, x); s = 1 if x < 0 else -1; return (p[0], (0, p[1][1] * s, rot))
        solta(v, f, q0, q1); v_ and anda_rodas(R, lambda q, v_=v_: abs(v_) * (q - q0), q0, q1, r)
def rua(c, giro=60, foco=212., **k): flyover(giro, y0=60., y1=300., foco=foco, dirs=CLIPES[c]['sol'], **k)
def rua_viva(lado=(-1, 1)):
    if -1 in lado: thela((-10.3, 217.2, .16), 1.45, 1); riksha((-9.9, 205.5, .16), 1.2)
    if 1 in lado: thela((10.4, 206.5, .16), -1.4, 4); riksha((10.2, 214.5, .16), -1.9, '#2E6EC0'); 
def A1(): flyover(60, -90, 230, 20, CLIPES['A1']['sol']); carro_('A1', plano.pos_A, nivel=plano.nivel(.9)); transito('A1', [('rk', 3.0, -22., -.16, '#2E9A4E'), ('c', 6.2, 60., -.30, None), ('c', -6.2, -26., .44, '#F6C22E')])
def B1(): flyover(60, -60, 230, 60, CLIPES['B1']['sol']); carro_('B1', plano.pos_B, nivel=plano.nivel(1.)); transito('B1', [('rk', 6.0, 60., -.20, '#2E9A4E'), ('c', -6.2, 6., .46, '#4A9AD8')])
def C1(): flyover(60, -40, 230, 80, CLIPES['C1']['sol']); carro_('C1', plano.pos_C, nivel=plano.nivel(1.)); transito('C1', [('c', 6.0, 60., -.30, None)])
def D1(): flyover(240, 40, 330, 190, CLIPES['D1']['sol']); carro_('D1', plano.pos_D, nivel=plano.nivel(1.)); transito('D1', [('rk', 5.8, 190., -.20, '#2E9A4E'), ('c', 3.4, 150., -.30, None), ('rk', -6.4, 110., .30, '#2E6EC0')]); rua_viva()
def E1(): flyover(60, -40, 230, 80, CLIPES['E1']['sol']); carro_('E1', plano.pos_E, nivel=plano.nivel(1.), pedal=plano.pedal_E); transito('E1', [('c', 6.2, 20., .0, '#F6C22E')])
def F1(): flyover(60, -30, 230, 100, CLIPES['F1']['sol']); carro_('F1', plano.pos_F, nivel=plano.nivel(1.)); transito('F1', [('rk', 6.0, 100., -.20, '#2E6EC0'), ('c', -6.2, 62., .47, '#F6C22E')])
def G1(): flyover(60, -20, 230, 110, CLIPES['G1']['sol']); carro_('G1', plano.pos_G, nivel=plano.nivel(1., plano.ex_G), freio=plano.freio_G); transito('G1', [('c', 5.6, 110., -.28, None)])
def H1():
    rua('H1', 240, 240.); q0, q1 = Q_('H1'); v, k = pateela((LX - .30, 235.6, .30), None, 1.25); v.rotation_euler = (2.35, .25, .4); k.hide_render = True; [setattr(o, 'hide_render', True) for o in k.children_recursive]; poca(); dwar((LX + .1, 246.5, 0)); rua_viva((-1,))
def I1(): flyover(60, 0, 230, 135, CLIPES['I1']['sol']); carro_('I1', plano.pos_I, nivel=plano.nivel(1.1), marcha=plano.marcha_I, freio=None); transito('I1', [('rk', -6.1, 101., .37, '#2E9A4E'), ('c', 5.8, 190., -.30, '#4A9AD8')])
def J1(): rua('J1'); carro_('J1', plano.pos_J, nivel=plano.nivel(1., plano.ex_J), freio=plano.freio_J); rua_viva()
def K1(): rua('K1'); carro_('K1', plano.pos_K, nivel=plano.nivel(1., plano.ex_K), freio=lambda q: .85); rua_viva((-1,))
def L1(): rua('L1', casas=True); carro_('L1', plano.pos_S, nivel=plano.nivel_L, freio=lambda q: .85); rua_viva()
def M1(): rua('M1'); carro_('M1', plano.pos_S, freio=lambda q: .85); rua_viva()
def N1():
    q0, q1 = Q_('N1'); flyover(240, 0, 330, 90, CLIPES['N1']['sol']); carro_('N1', plano.pos_N, pote=False, freio=plano.freio_N, trava=plano.trava_N); v, k = pateela((0, 0, 0)); solta(v, plano.pote_N, q0, q1); marcas(q0, q1)
def P1(): rua('P1'); carro_('P1', plano.pos_S, freio=lambda q: .85, nivel=plano.nivel(.25)); rua_viva()
def R1():
    q0, q1 = Q_('R1'); rua('R1'); carro_('R1', plano.pos_S, freio=lambda q: .85, pote=False); v, k = pateela((0, 0, 0)); solta(v, plano.pote_R, q0, q1); some_em(v, plano.VIRA[1], q0, q1); rua_viva()
