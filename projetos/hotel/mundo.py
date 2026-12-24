# mundo.py : one place per scene
from hotel3d import *
import plano
from plano import CLIPES
AZT = lambda: mat('h_aqua', '#3EB0E0', emi=.75, rug=.15, esp=.7)
def A1(): q0, q1 = Q_('A1'); corredor(q0, q1, plano.abre_A)
def B1(): q0, q1 = Q_('B1'); quarto(q0, q1, None, (.62, .95, 0), -.12)
def C1(): saguao_h(*Q_('C1'))
def C2(): q0, q1 = Q_('C2'); corredor(q0, q1, fundo=False)
def D1():
    q0, q1 = Q_('D1'); patio(q0, q1)
    for j in range(4): v = caixote_c((0, 0, 0), (.62, .52, .45), 0, ('#D8A05A', '#C88A48', '#E0B070')[j % 3]); tomba(v, lambda q, j=j: plano.caixa_voa(j, q), q0, q1)
MESAS = [(x, y) for y in (1.2, 3.7, 6.2, 8.7, 11.2, 13.7) for x in (-5.0, -2.5, 0., 2.5, 5.0)]
def D2(): salao(*Q_('D2'), 'cafe', MESAS)
def E1(): banheiro_h()
def F1(): saguao_h(*Q_('F1'))
def F2(): saguao_h(*Q_('F2'))
def G1(): q0, q1 = Q_('G1'); corredor(q0, q1, vasos=(((.60, -3.55, 0), .98),), luzes=.7, fundo=False)
def G2(): q0, q1 = Q_('G2'); corredor(q0, q1, vasos=(((-.50, -2.45, 0), .72),), luzes=.7, fundo=False, y0=-22., portas=(-3.6, -7.2, -10.8, -14.4, -18.)); caixa('fim', (2 * CX, .2, CH), (0, -22., CH / 2), ROSA_P(), bis=0)
def H1(): q0, q1 = Q_('H1'); corredor(q0, q1, vasos=(((.92, -3.75, 0), .72),), luzes=.75, fundo=False)
def H2(): q0, q1 = Q_('H2'); corredor(q0, q1, plano.abre_H, luzes=.8, luz_t=1.3)
def I1(): dormitorio()
def I2(): salas_b(*Q_('I2'))
def J1(): gabinete(*Q_('J1'))
HALL = (1.6, 12.7, -13., -2.6)                       # big hall in the cut hill: x0, x1, floor, ceiling
def bunker(q0, q1):
    """the cut hill with every room of the bunker furnished"""
    M = morro(q0, q1); Z = M['Z']; X0, X1 = M['X0'], M['X1']; f = lambda k: Z[k + 1] + (.25 if k < 2 else 0); a = Z[0]
    R_ = [(X0 + .3, -5.6, 0, '#6FA6A0'), (-5.6, 1.6, 0, '#E8C070'), (X0 + .3, -3.6, 1, '#D8909A'), (-3.6, 1.6, 1, '#C8E4E0'), (X0 + .3, -4.8, 2, '#C89A5A'), (-4.8, 3.6, 2, '#6FA6A0'), (3.6, X1 - .3, 2, '#8AB0D8')]
    for x0, x1, k, c in R_: sala_c(x0, x1, f(k), Z[k] - (.25 if k else 0), c, w=150)
    x0, x1, z0, z1 = HALL; sala_c(x0, x1, z0 + .25, z1, '#F6B8C4', w=210)
    for x, z in ((0, Z[1]), (0, Z[2])): w = (x1 if z == Z[2] else 1.6) - X0; caixa('laje', (w - (0 if z != Z[2] else .3), 4.75, .5), (X0 + w / 2, 2.2, z), BET(), bis=.02)
    v = beliche((0, 300, 0)); [clona(v, (x, y, f(k) + .06), esc=(1.35, 1.35, 1.5)) for k, xs in ((0, (-11.2, -7.6)), (2, (-3., .2, 2.2)), (1, (-11.2, -8.4, -5.4))) for x in xs[:3] for y in (1.4, 3.2)]
    for x in (-3.9, -.2): caixa('mt', (2.6, 1., .12), (x, 1.6, f(0) + 1.15), BRA(), bis=.02); caixa('mp', (.25, .5, 1.1), (x, 1.6, f(0) + .55), INOX2(), bis=0); paisagem_f((x, 4.5, f(0) + 3.0), 2.2, 1.6)
    x = -1.0; caixa('md', (2.6, 1.1, .18), (x, 1.8, f(1) + 1.25), mat('h_colh', '#7CC9D8', rug=.6), bis=.04); caixa('mdp', (.5, .4, 1.1), (x, 1.8, f(1) + .6), INOX2(), bis=0); [caixa('cr', d, (x, 4.5, f(1) + 3.2), VERE(), bis=0) for d in ((1.5, .04, .44), (.44, .04, 1.5))]
    for x in (-10.9, -7.4): cil('ger', 1.05, 2.3, (x, 2.0, f(2) + 1.4), mat('h_ger', '#F2B42A', rug=.45, esp=.5), (0, PI / 2, 0), 30, bis=.05); caixa('gb', (2.5, 1.9, .4), (x, 2.0, f(2) + .3), PRE(), bis=.03); cil('esca', .14, 2., (x + .6, 2., f(2) + 3.2), INOX2(), n=14)
    e = estante((0, 310, 0)); [clona(e, (x, 2.6, f(2) + .05), esc=(1.5, 1.5, 1.7)) for x in (5.4, 8.2, 11.)]
    [lustre((x, 1.8, z1 - 3.2), 1.7, 0) for x in (4.4, 7.15, 9.9)]; [caixa('co', (1.3, .1, 8.6), (x, 4.4, z0 + 5.), mat('h_cof2', '#1F7A56', rug=.9), bis=.05) for x in (2.7, 5.7, 8.7, 11.7)]; [caixa('jl', (1.5, .06, 6.2), (x, 4.48, z0 + 5.4), mat('h_jl', '#F8D8A0', emi=.35), bis=0) for x in (4.2, 7.2, 10.2)]
    return M
def J2(): bunker(*Q_('J2'))
def L3(): bunker(*Q_('L3'))
def K1(): salas_b(*Q_('K1'), cozinha=True)
def K2(): dormitorio(abertos=((0, -1), (0, 1))); catre((0, .62, 0))
def L1(): salao(*Q_('L1'), 'baile')
def L2(): salao(*Q_('L2'), 'baile')
def M1(): q0, q1 = Q_('M1'); corredor(q0, q1, lambda q: plano.AM, luz_t=1.3)
def N1(): q0, q1 = Q_('N1'); quarto(q0, q1, AZT(), (.62, .95, 0), -.12)
def N2(): q0, q1 = Q_('N2'); corredor(q0, q1, lambda q: plano.A0)
