# mundo.py : one place per scene
from praia3d import *
from plano import CLIPES, OND, OND_O, OND_C, OND_M, SOL, SOLB
Q_ = lambda c: CLIPES[c]['q']
def move(v, fn, c): q0, q1 = Q_(c); tomba(v, lambda q: fn(q)[:2], q0, q1)
def base_p(c, O=OND, giro=20, tras=False, areia_=True, morro=True, foco=(0, 9.), alc=(36., 30.), **k):
    q0, q1 = Q_(c); ceu_p(giro, SOLB if tras else SOL); areia_ and areia(foco=(foco[0], -3)); mar_praia(O, q0, q1, foco, alc, **k); (fundo_praia() if tras else longe(-2) if morro else None); return q0, q1
COISAS = [('g', -7.4, -4.6, 0), ('t', -6.6, -3.6, 0), ('g', 6.2, -4.4, 1), ('t', 7.2, -3.4, 1), ('g', -12.5, -5.2, 2), ('t', -11.4, -4.0, 2), ('g', 11.6, -5.0, 3), ('t', 12.6, -3.8, 3), ('c', -8.4, -3.5, 0), ('c', 9.6, -3.9, 1), ('g', -17.8, -4.4, 4), ('g', 17.2, -4.6, 5), ('b', 5.0, -2.6, 0), ('g', -9.8, -8.4, 5), ('g', 9.0, -8.6, 6), ('g', -15.2, -9.0, 1), ('g', 14.4, -8.8, 0), ('t', -10.4, -7.2, 4), ('t', 8.0, -7.4, 5)]
def boias(c, f0=0): [boia_m((x, y, 0), *Q_(c), f0) for x, y in ((-1.45, 3.5), (1.55, 4.1))]
def A1(): base_p('A1', foco=(0, 8.), alc=(30., 26.)); boias('A1'); move(pato(), plano.pato_A, 'A1')
def O1(): from_ = base_p('O1', OND_O, foco=(0, 8.), alc=(30., 26.)); boias('O1', plano.NQ); move(pato(), lambda q: plano.pato_A(q - plano.NQ), 'O1')
def B1():
    base_p('B1', foco=(0, 8.)); move(pato(), plano.pato_B, 'B1'); povo_p([('g', -5.6, -3.9, 0), ('t', -4.6, -3.2, 0), ('g', -2.2, -4.6, 1), ('t', -1.2, -3.6, 1), ('g', 1.2, -3.8, 3), ('t', 2.2, -3.0, 3), ('g', 4.6, -4.4, 4), ('t', 5.6, -3.4, 4), ('g', 8.2, -3.9, 2), ('g', -9.0, -4.4, 5), ('c', -3.3, -3.4, 0), ('c', 3.4, -3.6, 1), ('b', .2, -2.6, 0), ('t', -.6, -9.3, 2), ('t', 3.0, -9.4, 5), ('g', 11.8, -4.2, 6)]); castelo_a((2.6, -4.9), 1.1); guardasol((5.4, -9.2), 5, 1.)
def C1(): base_p('C1', OND_C, morro=False, foco=(12, 7.), alc=(22., 14.), r=.34, xr=40.); move(pato(), plano.pato_C, 'C1')
def D1(): base_p('D1', foco=(0, 11.), alc=(36., 26.)); povo_p(COISAS); v = pato((1.75, -2.3, float(PM.chao(1.7, -2.3)) + .04), math.pi / 2 - .5, .85)
def D2(): base_p('D2', tras=True, foco=(0, 4.), alc=(24., 14.)); povo_p(COISAS); move(pato(), plano.pato_D, 'D2')
def E1(): base_p('E1', tras=True, foco=(0, 9.), alc=(32., 18.)); povo_p(COISAS); move(pato(), plano.pato_E, 'E1')
def longe_p(c, **k): base_p(c, tras=True, foco=(0, 62.), alc=(24., 22.), rolos=False, **k); povo_p(COISAS)
def F1(): q0, q1 = Q_('F1'); ceu_p(60, SOL); mar_praia(OND, q0, q1, (4, 62.), (24., 22.), rolos=False); move(pato(), plano.pato_F, 'F1')
def G2(): longe_p('G2'); move(pato(), plano.pato_G, 'G2')
def H1(): longe_p('H1'); v = pato(); q0, q1 = Q_('H1'); tomba(v, lambda q: (plano.pato_H(q)[0], tuple(np.array(plano.pato_H(q)[1]) + [plano.pato_H(q)[2], 0, 0])), q0, q1)
def H2(): base_p('H2', tras=True, foco=(0, 40.), alc=(24., 14.), rolos=True); povo_p(COISAS)
def I1(): base_p('I1', tras=True, foco=(-2, 6.), alc=(16., 8.), n=(60, 80), rolos=False); povo_p([k for k in COISAS if k[1] not in (-7.4, -6.6, -8.4)]); posto((-4.45, -5.5), math.pi)
def vista(c, **k): r = base_p(c, foco=(0, 13.), alc=(38., 24.), n=(170, 210), **k); povo_p(COISAS); c == 'J1' and posto((-6.2, -3.2), math.pi, .95); return r
def J1(): vista('J1')
def J2(): vista('J2', realce=.35)
def K2():
    q0, q1 = vista('K2', realce=.4); move(pato(s=1.35), plano.pato_K, 'K2'); v = vazio('tamp'); pr = mat('borracha', '#23222C', rug=.45, esp=.5); torno('tp', [(.001, -.55), (1.9, -.55), (2.35, .35), (2.5, .42), (2.5, .62), (2.2, .72), (.001, .74)], (0, 0, 0), pr, n=60, pai=v); la = mat('cromo', '#C8D2E0', rug=.15, met=.9, esp=.8); JO.anel(.42, .10, (0, 0, 1.12), la, (math.pi / 2, 0, 0), v); [esfera('elo', .20, (0, 0, 1.75 + .46 * i), la, v, 14) for i in range(40)]; v.scale = (1.35,) * 3; tomba(v, lambda q: ((0, 15.5, plano.tampao(q)), (.05 * math.sin(q * .2), .06 * math.sin(q * .17), 0)), q0, q1)
def L1(): base_p('L1', foco=(5, 11.), alc=(26., 20.), morro=False); boia_m((-.55, 11.75, 0), *Q_('L1'), s=.8); boia_m((3.0, 10.4, 0), *Q_('L1')); boia_m((3.0, 14.2, 0), *Q_('L1'))
def L2(): vista('L2', realce=.25)
def M1(): base_p('M1', tras=True, foco=(0, 22.), alc=(26., 14.)); povo_p(COISAS); posto((-6.2, -3.2), math.pi, 1.)
def M2(): base_p('M2', OND_M, tras=True, foco=(4, 20.), alc=(28., 16.)); povo_p(COISAS); posto((-6.2, -3.2), math.pi, 1.)
def N1(): base_p('N1', foco=(6, 7.), alc=(26., 18.)); bola_p((8.6, -2.2, .36), .24, 1); toalha((4.4, -3.6), 2, .5)
def N2(): base_p('N2', foco=(0, 9.), alc=(32., 24.)); move(pato(), plano.pato_N, 'N2'); castelo_a((-2.2, -2.3), .9)
def K1():
    q0, q1 = Q_('K1'); banheiro(q0, q1, lambda q: plano.lisa((q - 1142) / 10.)); v = pato(s=.088); move(v, plano.patinho, 'K1'); guard = JO.LATAO(); caixa('tapete', (1.3, .7, .03), (0, -.95, .02), mat('tapete', '#FFC42E', rug=.95), bis=.012); cil('banq', .20, .05, (-1.35, -.1, .52), mtex('banq', 'tabuado9', (1, 1), alt='tabuado9_alt', rug=.6, tinta='#C8925A', cor_mul=1.4), n=30, bis=.01); [tubo('bp', [(-1.35 + .12 * a, -.1 + .12 * b, .5), (-1.35 + .19 * a, -.1 + .19 * b, 0)], .018, mat('banqp', '#8A5A3A', rug=.6), 8) for a in (-1, 1) for b in (-1, 1)]; caixa('sab', (.13, .08, .05), (-1.35, -.12, .57), mat('sab', '#8AE0B0', rug=.4), (0, 0, .4), bis=.02); torno('frasco', [(.05, 0), (.055, .14), (.02, .17), (.02, .21), (.001, .21)], (-1.28, .02, .545), mat('frasco', '#FF7AA8', rug=.25, esp=.6), n=20)
