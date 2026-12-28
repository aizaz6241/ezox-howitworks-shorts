# mundo.py : one place per scene
from tampa3d import *
import plano
from rampa3d import trailer_c
def tampas(quais, redondas=False): return {i: (tampa_r if redondas else tampa_q)((0, YC[i], .004)) for i in quais}
def some_em(v, q): PC3.EXTRA.append(lambda k: setattr(v, 'location', (v.location[0], v.location[1], .004 if k < q else -60.)))
def A1():
    q0, q1 = Q_('A1'); rua_t('dia'); tampas(range(1, 8)); solta(bola_v(), plano.bola_A, q0, q1)
def A2(): rua_t('dia', bandeiras=False); tampas((2, 5, 6, 7))
def B1():
    rua_t('dia'); T = tampas(range(1, 8)); some_em(T[1], plano.NOITES_B[1]); some_em(T[2], plano.NOITES_B[2]); w = bpy.context.scene.world.node_tree.nodes; bg = [n for n in w if n.type == 'BACKGROUND' and not n.inputs[1].links]; f0 = [n.inputs[1].default_value for n in bg]; S_ = [(o, o.data.energy) for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type == 'SUN']; PC3.EXTRA.append(lambda q: ([setattr(n.inputs[1], 'default_value', f * (.16 + .84 * plano.dia_B(q))) for n, f in zip(bg, f0)], [setattr(o.data, 'energy', e * (.04 + .96 * plano.dia_B(q))) for o, e in S_]))
def C1(): rua_t('tarde'); tampas(range(0, 4))
def C2(): rua_t('manha'); tampas(range(1, 4))
def D1(): q0, q1 = Q_('D1'); rua_t('dia'); tampas(range(1, 5)); solta(tampa_q(), plano.tampa_D, q0, q1)
def D2(): rua_t('dia'); tampas(range(0, 5)); barra_c((1.25, -.35, 0))
def barra_c(p):
    """barbell lying on the street"""
    a = INOX(); x, y, z = p; tubo('bar', [(x - .75, y, .30), (x + .75, y + .5, .30)], .022, a, 10); u = np.array([1.5, .5]) / math.hypot(1.5, .5); ang = math.atan2(.5, 1.5); [cil('disco', r_, .10, (x + s * (.55 + d) * u[0], y + .25 + s * (.55 + d) * u[1], .30), mat('dsc%s' % c, c, rug=.5, esp=.4), (0, PI / 2, ang), 36, bis=.015) for s in (-1, 1) for d, r_, c in ((0, .30, '#E8403A'), (.12, .24, '#3E7CD8'))]
def E1():
    q0, q1 = Q_('E1'); rua_t('noite'); T = tampas(range(0, 6)); some_em(T[0], 621); v = caminhao_lixo(); tomba(v[0] if isinstance(v, tuple) else v, plano.cam_E, q0, q1); farois(v[0] if isinstance(v, tuple) else v)
def farois(v):
    for s in (-1, 1): l_ = luz((3.9, s * .78, 1.0), 45, '#FFE9B0', .2); l_.parent = v
LSTAT = (1.30, 1.75, 0.)
def ela_corrente(): P = corda_c((.0, .05, .05), (1.02, 1.40, PED + .10), .30); corrente(P); a = np.linspace(0, 2 * PI, 17); corrente([(LSTAT[0] + .40 * math.cos(t), LSTAT[1] + .30 * math.sin(t), PED + .20) for t in a]); corrente([(-.56, .0, .045), (.56, .02, .045)]); corrente([(0, -.56, .05), (.02, .56, .05)])
def E2(): rua_t('noite'); tampas(range(0, 6)); estatua(LSTAT, .25); luz((-.6, -1.6, 2.2), 26, '#FFD08A', .5); luz((.2, .2, 3.2), 34, '#FFDDA0', .4); ela_corrente(); cadeado3((.0, .02, .17), 1.0)
def F1(): rua_t('manha'); tampas(range(1, 6)); estatua(LSTAT, .25, corpo=False)
def G1(): rua_t('tarde'); tampas((0,)); estatua((1.9, 6.4, 0), .25, corpo=False)
def I1():
    q0, q1 = Q_('I1'); rua_t('noite', y1=60.); solta(tampa_q(), plano.tampa_I, q0, q1); v = caminhao_lixo(); v = v[0] if isinstance(v, tuple) else v; tomba(v, plano.cam_I, q0, q1); farois(v); luz((-.8, -1.8, 2.3), 24, '#FFD08A', .5)
def coisas():
    """what the 'thief' has: nine lids and the statue, all under their own holes"""
    tampa_q((-1.35, .75, ZT + .50)); tampa_q((-1.30, .80, ZT + .24), rot=(0, 0, .3)); tampa_q((-1.38, .72, ZT + .37), rot=(0, 0, -.2)); [tampa_q((-1.33, .78, ZT + .085 + .0 * i), rot=(0, 0, .1)) for i in range(1)]; [caixa('cal', (.5, .5, .05), (-1.34, .76, ZT + z), mat('tp_pr', '#15131C', rug=.8), bis=.01) for z in (.145, .275, .405)]; lanterna3((-1.55, .95, ZT + .52))
    tampa_q((1.62, 1.55, ZT + .52), rot=(1.20, 0, -1.1)); tampa_q((.95, 2.15, ZT + .10), rot=(.04, .05, .5)); tampa_q((1.05, 2.25, ZT + .22), rot=(-.10, .10, .1)); tampa_q((.35, 2.75, ZT + .47), rot=(.95, .0, .25)); tampa_q((-.95, 3.3, ZT + .52), rot=(1.25, 0, .5)); tampa_q((-1.2, 5.6, ZT + .10), rot=(0, 0, .4)); tampa_q((.2, 6.9, ZT + .10), rot=(0, 0, .4))
    v, w = estatua((1.18, 3.15, ZT - .66), .15, plinto=False, sapatos=False); v.rotation_euler = (.0, -.16, .30); luz((.55, 1.5, ZT + 2.3), 46, '#FFE6B8', .3)
def J1(): tunel_t(); coisas()
def L1(): tunel_t(); coisas()
def M1(): q0, q1 = Q_('M1'); rua_t('dia'); tampas(range(1, 4)); solta(tampa_q(), plano.tampa_M, q0, q1)
def N1():
    q0, q1 = Q_('N1'); corte_rua('dia'); solta(tampa_q(), plano.tampa_N, q0, q1); v = caminhao_lixo(); tomba(v[0] if isinstance(v, tuple) else v, plano.cam_N, q0, q1); [loja((x, 9.5, 0), 4.4, 5.2 + .5 * (i % 3), 0., *LOJAS[(i * 5 + 1) % 6], seed=i) for i, x in enumerate((-9., -4.5, 0, 4.5, 9.))]; caixa('cl', (60, 3.2, .12), (0, 6.4, .05), mtex_('tp_pas', 'paver', (.5, .5), rug=.9, tinta='#FFE0C0', cor_mul=1.22), bis=.02, eixo=0); [poste_p((x, 5.2, .1)) for x in (-6.6, 6.6)]; luz((0, -1.2, -2.4), 40, '#FFE8C8', .5)
def P1(): q0, q1 = Q_('P1'); cozinha(); panela((0, 0, .90)); solta(tampa_p(), plano.tampa_P, q0, q1)
def Q1(): q0, q1 = Q_('Q1'); rua_t('dia', redondas=True); tampas(range(1, 4), True); solta(tampa_r(), plano.tampa_Q, q0, q1)
def R1(): q0, q1 = Q_('R1'); rua_t('dia', redondas=True); tampas(range(0, 6), True); solta(tampa_r(), plano.rola_R, q0, q1)
def S1(): rua_t('dia', redondas=True); tampas(range(0, 6), True); estatua((1.45, 1.9, 0), .25)
def T1(): rua_t('dia', redondas=True); tampas(range(0, 6), True); estatua((-1.75, 3.6, 0), -.2)
