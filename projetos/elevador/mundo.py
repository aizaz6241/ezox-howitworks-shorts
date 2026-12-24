# mundo.py : one place per scene
from elevador3d import *
import plano
from plano import CLIPES
Q_ = lambda c: CLIPES[c]['q']
def noite(f=.42): mundo('ceu4_por', amb='#A898E0', forca=f, rot=0, chao='#8A6A8A')
def enche(p=(1.4, -3.4, 2.6), w=60, cor='#FFE6C8'): luz(p, w, cor, .8)
def carro_que_corre(c, s, ks, **k): q0, q1 = Q_(c); noite(); v = cabine_e(q0, q1, **k); predio_e(ks, q0, q1, desce=lambda q: -s(q)); enche(); return v
def A1(): carro_que_corre('A1', plano.s_A, range(12, 22))
def P1(): q0, q1 = Q_('P1'); noite(); cabine_e(q0, q1, abre=plano.abre_P); v = predio_e(range(11, 20), q0, q1, desce=lambda q: -plano.s_P(q), abre=(14, plano.abre_P)); enche(); corredor_e(v, 14)
def corredor_e(pai, k):
    """the hall behind the open doors"""
    v = vazio('hall', (0, 0, k * ANDAR), pai); caixa('cor', (3.2, .1, 2.7), (0, 4.6, 1.35), _papel_c(), pai=v, bis=0); [caixa('corl', (.1, 2.5, 2.7), (s * 1.6, 3.4, 1.35), _papel_c(), pai=v, bis=0) for s in (-1, 1)]; caixa('corp', (3.2, 2.6, .06), (0, 3.45, -.03), mtex_('ps0', 'parquet', (.5, .5), rug=.5, esp=.4, tinta='#FFE8C8', cor_mul=1.25), pai=v, bis=0); caixa('cort', (3.2, 2.6, .06), (0, 3.45, 2.7), CAL(), pai=v, bis=0); from elevador3d import _quadro; _quadro((.0, 4.5, 1.6), .7, .5, '#3E7CC4', '#FFD23E', v); o = luz((0, 3.2, 2.2), 30, '#FFD9A0', .4); o.parent = v
def _papel_c(): return mtex_('pp_cor', 'damasco_cl', (.8, .8), rug=.9, tinta='#FFC8A0', cor_mul=1.05)
def dentro(c, s, a=1., **k):
    """inside the car; behind the door windows the floors go by"""
    q0, q1 = Q_(c); noite(.5); v = cabine_e(q0, q1, cabo=0, **k); lo, hi = min(s(q0), s(q1)), max(s(q0), s(q1)); predio_e(range(int(lo // 3) - 2, int(hi // 3) + 3), q0, q1, desce=lambda q: -s(q), salas=False, luz_vao=6.); [caixa('massa', (9, 4, 60), (x, 2.1, 0), CONC2(), bis=0) for x in (XD + 4.75, XE - 4.75)]; return v
def B1(): dentro('B1', lambda q: 27., aceso=lambda q: float(q >= 72))
def C1(): dentro('C1', plano.s_C)
def D1(): dentro('D1', plano.s_C, aceso=lambda q: float(q >= 341))
def D2(): dentro('D2', plano.s_C, frente=True)
def F1(): dentro('F1', plano.s_F)
def N1(): dentro('N1', lambda q: 61.6 - 4.6 * (1 - plano.lisa((q - 1405) / 44.)) if q < 1449 else 61.6)
def E1(): carro_que_corre('E1', plano.s_E, range(10, 22))
def O1(): carro_que_corre('O1', lambda q: 51. - .085 * (q - 1519), range(12, 21))
def B2():
    q0, q1 = Q_('B2'); saguao(q0, q1, dial=lambda q: .30 + .40 * lisa((q - 96) / 60.) + .012 * math.sin(q * .9))
    for i, (x, y, z, c) in enumerate(((-1.62, -.7, 2.5, '#F0506A'), (-1.95, -1.0, 2.15, '#FFC83E'), (-1.45, -1.1, 2.05, '#4AA8E8'), (1.62, -.7, 2.45, '#6ACB6A'), (1.95, -1.0, 2.2, '#F08A3A'), (1.45, -1.15, 2.0, '#B06AE0'))): bexiga((x, y, z), c, None, 1.15, q0, q1, i)
    caixa('mesa', (.95, .55, .06), (1.75, -1.35, .66), NOG(), bis=.02); [caixa('mp', (.06, .06, .64), (1.75 + a * .40, -1.35 + b * .20, .32), NOG2(), bis=.01) for a in (-1, 1) for b in (-1, 1)]; presente((1.55, -1.38, .69), (.30, .28, .24), '#E8536A', '#FFE08A', .2); presente((1.92, -1.32, .69), (.24, .24, .34), '#4A8AE0', '#FFFFFF', -.2); presente((-1.65, -1.55, 0), (.46, .42, .38), '#8A5AD0', '#FFD23E', .25); presente((-1.20, -1.85, 0), (.30, .30, .26), '#3EA07A', '#FF8AA0', -.3)
    PA.bandeiras((-3.0, -.55, 3.05), (3.0, -.55, 3.05), 17, ('#F0506A', '#FFC83E', '#4AA8E8'))
def predio_mundo(c, ks, zc, zp, topo=False, **k): q0, q1 = Q_(c); noite(); v = predio_e(ks, q0, q1); cabine_e(q0, q1, pos=lambda q: (0, 0, zc(q)), cabo=k.pop('cabo', 30.)); p = peso_e(q0, q1, pos=lambda q: (XP, YP2, zp(q))); return v, p
def G1():
    q0, q1 = Q_('G1'); noite(); predio_e(range(16, 22), q0, q1, luz_vao=16.); cabine_e(q0, q1, pos=lambda q: (0, 0, plano.z_G(q)), cabo=18.); topo_e(q0, q1, casa=False); enche((1.2, -3., 63.), 70); enche((-1.5, -3., 58.), 70); cabos_e((XP, YP2, 40.), 27.)
def H1():
    q0, q1 = Q_('H1'); carro_que_corre('H1', plano.s_H, range(9, 22)); peso_e(q0, q1, pos=lambda q: (XP, YP2, plano.ferro_H(q))); enche((-3.2, -3., 2.4), 50)
def I1():
    q0, q1 = Q_('I1'); noite(); peso_e(q0, q1, pos=lambda q: (XP, YP2, .012 * math.sin(q * 1.1))); predio_e(range(5, 22), q0, q1, desce=lambda q: -plano.s_I(q)); enche((-3.2, -2.2, 2.6), 110); enche((-.9, -1.6, 3.), 60); enche((.6, -2.4, .4), 45, '#FFC890'); luz((-1.85, -.9, 3.2), 26, '#BFD0FF', .4)
def I2():
    q0, q1 = Q_('I2'); mundo('ceu4_por', amb='#B8A0E8', forca=.62, rot=70, chao='#C88A8A'); sol(plano.SOL, 1.6, '#FFC8A0'); predio_e(range(0, 22), q0, q1, luz_vao=7.); cidade_e(); topo_e(q0, q1, gira=lambda q: .135 * (q - q0))
    for zf, x, f in ((plano.z_I2, 0., cabine_e), (plano.ferro_I2, XP, peso_e)):
        f(q0, q1, pos=lambda q, zf=zf, x=x: (x, YP2 * (f is peso_e), zf(q)), cabo=0); h0 = 3.0 if f is cabine_e else 2.7; m = aco_cabo()
        for i in range(3): o = cil('cb', .035, 1., (x + (i - 1) * .09, YP2, 0), m, n=8); [(setattr(o, 'location', (x + (i - 1) * .09, YP2, (zf(q) + h0 + 68.) / 2)), setattr(o, 'scale', (1, 1, 68. - zf(q) - h0)), o.keyframe_insert('location', frame=q), o.keyframe_insert('scale', frame=q)) for q in range(q0 - 2, q1 + 3)]; reta(o)
    luz((-1, -9, 45), 900, '#FFE2C4', 3.); luz((-1, -9, 22), 900, '#FFE2C4', 3.)
def J1(): predio_mundo('J1', range(8, 14), lambda q: ZJ_, lambda q: ZJ_ + .25); enche((-1.0, -4.4, ZJ_ + 3.2), 90)
ZJ_ = plano.ZJ
def K2(): predio_mundo('K2', range(5, 20), lambda q: ZJ_ + plano.cai_K(q), lambda q: ZJ_ + .25 - plano.cai_K(q)); enche((-1.0, -4.8, ZJ_ + 3.4), 110)
def K1(): q0, q1 = Q_('K1'); noite(.5); maquina(q0, q1, gira=plano.gira_K, freio=plano.freio_K, mola_voa=plano.mola_K)
def M1(): q0, q1 = Q_('M1'); noite(.5); maquina(q0, q1, gira=plano.gira_M, freio=lambda q: 1., mola_voa=lambda q, P: ((-1.9, -.7, .10), (0, .3, .5)), garra=plano.garra_M)
def M0(): q0, q1 = Q_('M0'); noite(); predio_e(range(7, 22), q0, q1, luz_vao=14.); cabine_e(q0, q1, pos=lambda q: (0, 0, plano.z_M0(q)), cabo=16.); topo_e(q0, q1, casa=False); enche((-1.6, -3.6, 65.2), 90); enche((1.0, -3., 60.), 60); cabos_e((XP, YP2, 40.), 27.)
def L1(): q0, q1 = Q_('L1'); parque(); gangorra(plano.gang, q0, q1)
