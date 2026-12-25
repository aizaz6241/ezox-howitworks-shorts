# mundo.py : one place per scene
from torre3d import *
import plano
from plano import CLIPES
def _fora(c): q0, q1 = Q_(c); alto('por', 40, True, plano.SOLA); escada_f(); beiral(); luz((XS - 1.6, 1.6, degrau(0.) + 1.8), 26, '#FFD8B0', .6)
def A1(): _fora('A1')
def O2(): _fora('O2')
def B1(): ceu_t2('por', 0); cidade_t(noite=1.5); torre_v(topo_=(.04, True))
def _espiral(c, f, hora='por', gi=0): q0, q1 = Q_(c); alto(hora, gi); a0, a1 = f(q0) - 5.5, f(q1) + 5.5; espiral_t(a0, a1); poco(helice(a0)[2] - 26, helice(a1)[2] + 12); return q0, q1
def B2(): _espiral('B2', plano.ang_B2)
def D1():
    q0, q1 = _espiral('D1', plano.ang_D1, 'noite'); v = vazio('queda'); cil('co', .25, .54, (0, 0, 0), mat('t_coneq', '#F0684E', rug=.45, esp=.5, emi=.35), (PI, 0, 0), 36, r2=.01, pai=v); torno('cof', [(.25, -.26), (.28, -.26), (.28, -.20), (.24, -.20)], (0, 0, .02), LATE(), (PI, 0, 0), 36, pai=v)
    tomba(v, lambda q: (plano.cai_D1(q), (.1 * math.sin(q * .5), .12, q * .2)), q0, q1)
def I1(): _espiral('I1', plano.ang_I1)
def B3(): topo_t(*Q_('B3'))
def C1(): topo_t(*Q_('C1'), aba=plano.aba_C1)
def E1(): topo_t(*Q_('E1'), hora='noite', aba=plano.aba_E1)
def F2(): topo_t(*Q_('F2'), hora='dia', aba=plano.aba_F2, luzes=.8)
def G1(): topo_t(*Q_('G1'))
def G2(): sala_t(*Q_('G2'))
def G3(): topo_t(*Q_('G3'))
def F1(): pe_t((40., 90., 0.), giro=60)
def H1(): pe_t((6., 88., 0.), giro=60, postes=((-3.6, 6.5), (4.2, 10.)))
def H2(): pe_t((2., 235., 0.), giro=30, vira=True, postes=((-3.4, 7.5), (3.6, 7.5), (-4.6, 16.), (4.8, 16.)))
def J2():
    pe_t((-60., 120., 0.), giro=60, postes=((3.0, 6.0),)); q0, q1 = Q_('J2'); b = vazio('bola'); esfera('b', .30, (0, 0, 0), mat('t_fm#F2B42A', '#F2B42A', rug=.4, esp=.6), b, 30); k = vazio('cone'); cil('c', .28, .62, (0, 0, 0), mat('t_fm#E8604A', '#E8604A', rug=.45, esp=.5), (PI, 0, 0), 32, r2=.01, pai=k); m = vazio('mel'); esfera('m', (.34, .28, .28), (0, 0, 0), mat('t_mel', '#3E9A4A', rug=.4, esp=.5), m, 30)
    fz = lambda q, a, z, v=.42: z + max(0., (a - q) * v); tomba(b, lambda q: ((-1.15, 1.35, fz(q, 1129, .16)), (0, 0, 0)), q0, q1); tomba(k, lambda q: ((1.12, 1.30, fz(q, 1144, .20)), (0, .25 + (.12 * math.exp(-(q - 1144) * .15) * math.sin((q - 1144) * 1.4) if q > 1144 else 0), 0)), q0, q1); tomba(m, lambda q: ((0., .85, fz(q, 1159, 2.0)) if q < 1159 else (0, 0, -9.), (.3, .1, 0)), q0, q1)
def L1(): pe_t((-4., 235., 0.), giro=30, vira=True, postes=((3.4, 6.5),))
def _aberta(c, f, hora='por', **k): q0, q1 = Q_(c); topo_t(q0, q1, hora, abre=f, dentro=None, **k); lab_t(q0, q1)
def I2(): _aberta('I2', plano.abre_I2)
def I3(): q0, q1 = Q_('I3'); ceu_t2('por', 0); lab_t(q0, q1)
def M1(): _aberta('M1', lambda q: 1.45, elev=plano.el_M1)
def L2(): topo_t(*Q_('L2'), hora='dia', luzes=.8, tapete=False)
def _borda(c, hora):
    """the rail of the top gallery seen from outside, cabin wall behind it"""
    q0, q1 = Q_(c); alto(hora, 30, True); beiral(); g = VERC(); caixa('cab', (9.6, 9.6, 3.2), (0, 0, 1.6), g, bis=.05); caixa('cob', (11, 11, .2), (0, 0, 3.3), FERRO3(), bis=.03); [caixa('mt', (.09, 9.72, 3.2), (x, 0, 1.6), VERC2(), bis=.01) for x in np.arange(-4.2, 4.3, 1.4)]; [caixa('mh', (9.72, 9.72, .10), (0, 0, z), VERC2(), bis=.01) for z in (.1, 1.0, 3.0)]
    for s in (-1, 1):
        for x in (-2.8, 0, 2.8): torno('jan', [(.26, -.03), (.36, -.03), (.36, .05), (.26, .05), (.26, -.03)], (x, s * 4.84, 1.8), LATE(), (PI / 2, 0, 0), 40); cil('vd', .28, .02, (x, s * 4.83, 1.8), mat('t_vidro' + hora, '#FFD27A', emi=1.35 if hora != 'dia' else .55, rug=.15, esp=.7), (PI / 2, 0, 0), 40)
    chapas(-8.5, 8.5, -8.5, -4.8); chapas(-8.5, 8.5, 4.8, 8.5); return q0, q1
def J1():
    q0, q1 = _borda('J1', 'dia'); L_ = dict(bola=lambda v: esfera('b', .24, (0, 0, 0), mat('t_fm#F2B42A', '#F2B42A', rug=.4, esp=.6), v, 30), cone=lambda v: cil('c', .22, .5, (0, 0, 0), mat('t_fm#E8604A', '#E8604A', rug=.45, esp=.5), (PI, 0, 0), 32, r2=.01, pai=v), guarda=lambda v: (cil('g', .62, .30, (0, 0, .5), mat('t_gch', '#8A5AD0', rug=.8), n=8, r2=.02, pai=v, liso=False), cil('gc', .018, 1.0, (0, 0, .1), NOG(), n=10, pai=v)), melancia=lambda v: (esfera('m', (.30, .24, .24), (0, 0, 0), mat('t_mel', '#3E9A4A', rug=.4, esp=.5), v, 30), [torno('mf', [(.243, -.012), (.247, 0), (.243, .012)], (x, 0, 0), mat('t_mel2', '#1F6A32', rug=.4), (0, PI / 2, 0), 30, pai=v) for x in ()]))
    for a, x, k in plano.QUEDAS: v = vazio('q' + k); L_[k](v); tomba(v, lambda q, a=a, x=x: ((x, -9.12, plano.cai_J1(q, a) if q >= a else .92), ((.03 * (q - a), .02 * (q - a), 0) if q >= a else (0, 0, 0))), q0, q1); [(setattr(o, 'hide_render', q < a - 9), o.keyframe_insert('hide_render', frame=q)) for o in v.children for q in (q0 - 2, a - 9)]
def K1():
    q0, q1 = _borda('K1', 'por'); T_ = np.linspace(0, 1, 40); A, B = np.array((.62, 8.9, 1.12)), np.array((4., 330., -ALT)); tubo('fio', [tuple(A + (B - A) * t - np.array((0, 0, 26 * 4 * t * (1 - t) * .5))) for t in T_ ** 2.2], .022, mat('t_fio', '#FFE9A0', emi=.9, rug=.4), 8); v = vazio('car', (1.25, 7.6, .32)); [cil('cr', .32, .04, (s * .22, 0, 0), NOG(), (0, PI / 2, 0), 30, pai=v) for s in (-1, 1)]; cil('cm', .20, .40, (0, 0, 0), COBRE(), (0, PI / 2, 0), 30, pai=v); tubo('f2', [(1.25, 7.6, .52), (.9, 8.3, .85), tuple(A)], .016, mat('t_fio', '#FFE9A0', emi=.9, rug=.4), 8)
def K2():
    q0, q1 = Q_('K2'); ceu_t2('noite', 0); cidade_t(noite=1.9); torre_v(topo_=(2.2,)); T_ = np.linspace(0, 1, 60); A, B = np.array((0, 9., 284.)), np.array((4., 340., 3.)); tubo('fio', [tuple(A + (B - A) * t - np.array((0, 0, 34 * 4 * t * (1 - t) * .5))) for t in T_], .30, mat('t_fio2', '#FFE07A', emi=2.4), 8)
def K3(): globo_t(*Q_('K3'), ondas=plano.ondas_K3)
def O1(): sobe_t(*Q_('O1'), plano.s_O1)
