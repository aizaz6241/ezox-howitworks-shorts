# mundo.py : one place per scene
from dedo3d import *
import plano
from plano import CLIPES, H0
PERTO = dict(sem=(2, 3, 4), sem_dir=(1, 2, 3), y0=-2.2, y1=4.4, filas=range(0, 5))
def cab(c, lz=(), luzes=1., nuv=True, **k):
    """cabin by day"""
    q0, q1 = Q_(c); ceu_d(); sol(plano.SOL, 1.6, '#FFEFD8'); cabine_d(q0=q0, q1=q1, luzes=luzes, **dict(PERTO, **k)); nuv and tapete_nuvens(q0, q1); [luz(p, f, cor, r) for p, f, cor, r in lz]
FRENTE = (((-.55, .7, 1.50), 19, '#FFF0DC', .4),); LARGO = (((0., -1.6, 1.45), 12, '#FFF0DC', .4),)
def A1(): cab('A1', FRENTE)
B2_ = A1
def B2(): cab('B2', FRENTE)
def C1(): cab('C1', FRENTE)
def C2(): cab('C2', (((-.6, 1.7, 1.75), 13, '#FFF0DC', .4),), sem=(1, 2, 3, 4))
def D1(): cab('D1', (((.2, 2.2, 1.5), 9, '#FFF0DC', .4), ((.2, -.4, 1.5), 9, '#FFF0DC', .4)), y0=-5.4, filas=range(0, 8), sem=(), sem_dir=range(0, 9), so_jan=True, luzes=.7)
def D3(): cab('D3', LARGO, luzes=.55, y0=-4.4, filas=range(0, 6), sem=(5,), sem_dir=(5,))
def E1(): cab('E1', LARGO, luzes=.55, y0=-3.4, filas=range(0, 5), sem=(3, 4), sem_dir=(3, 4)); q0, q1 = Q_('E1'); v = carrinho((0, 0, 0)); tomba(v, lambda q: (plano.carr_E(q), (0, 0, 0)), q0, q1)
def E2(): cab('E2', (((-.2, .8, 1.5), 12, '#FFF0DC', .4),), luzes=.6, sem=(1, 2, 3, 4), sem_dir=(2, 3, 4))
def E3(): cab('E3', FRENTE)
def E4(): cab('E4', (((-.2, .5, 1.5), 15, '#FFF0DC', .4),))
def F1(): cab('F1', FRENTE)
def F2(): cab('F2', LARGO, luzes=.55, y0=-3.4, filas=range(0, 5), sem=(3, 4), sem_dir=(3, 4))
def G1(): cab('G1', (((-.2, .5, 1.5), 15, '#FFF0DC', .4),))
def G2(): cab('G2', (((-.4, .8, 1.5), 11, '#FFF0DC', .4),), luzes=.6)
def L1(): cab('L1', FRENTE)
def L3(): cab('L3', FRENTE)
def H2(): cab('H2', (((.1, .2, 1.5), 13, '#FFF0DC', .4),), luzes=.65, sem=(1, 2, 3, 4)); q0, q1 = Q_('H2'); v = piano_c(tampa=.30); v.scale = (.80,) * 3; tomba(v, plano.pia_H, q0, q1)
def voo(c, f):
    q0, q1 = Q_(c); ceu_d(); sol((.55, .45, -.60), 2.2, '#FFEFD8'); aviao_day((0, 0, 0), (0, 0, 0), .42, q0, q1, f); tapete_nuvens(q0, q1, z=-24, vel=0., n=190, area=(-150, 150, 15, 300)); nuvens_d([(-13, 46, -7, 3.2), (15, 52, 13, 3.6), (9, 38, -8, 2.6)], 0., q0, q1, 8)
def B1(): voo('B1', lambda q: ((3.2 - .095 * (q - 97), 60, 4.6 + .25 * math.sin(q * .05)), (-.07 + .015 * math.sin(q * .06), 0, -PI / 2 + .42)))
def K2(): voo('K2', lambda q: ((-2.2 + .095 * (q - 1528), 60, 4.6 + .25 * math.sin(q * .05)), (-.07 + .015 * math.sin(q * .06), 0, PI / 2 - .42)))
def D2(): q0, q1 = Q_('D2'); ceu_d(); sol((.55, .35, -.55), 1.5, '#FFEFD8'); pele_fora(range(-4, 11)); tapete_nuvens(q0, q1, area=(-60, 190, -170, 170)); luz((-5.2, .3, 1.6), 14, '#FFF4E4', .5)
def gig(c, sep=lambda q: 1., so=(0, 1, 2), extra=None):
    """the giant cut window; sep(q) = 0 together .. 1 apart"""
    q0, q1 = Q_(c); ceu_d(); sol((.35, .62, -.62), 1.8, '#FFEFD8'); parede_gig(); luz((.2, -2.2, 2.3), 46, '#FFF4E4', .5); nuvens_d([(5, 9, -1, 2.), (8, 16, 2, 3.), (3.6, 13, -3, 2.6), (12, 22, 6, 3.4), (4.2, 7, 3.4, 1.4), (7, 12, -6, 3.), (2.5, 8, -5, 2.4)], .012, q0, q1)
    for i in so: v = vidraca_g(i, furo=i == 1); tomba(v, lambda q, i=i: ((plano.vx(i, sep(q)) + (extra(i, q) if extra else 0.), 0, VZ), (0, 0, 0)), q0, q1)
def H1(): gig('H1', plano.sep_H)
def H3(): gig('H3', extra=lambda i, q: (.018 * plano.empurra(q * 3.1) + .03) * (i == 0 and q > 1183))
def I1(): gig('I1', extra=lambda i, q: (.012 * plano.empurra(q * 3.1)) * (i == 0) + (.02 * plano.empurra(q * 2.7) + .03 * plano.lisa((q - 1352) / 5.)) * (i == 1 and q > 1352)); q0, q1 = Q_('I1'); v = pneu((0, 0, 0), s=1.12); tomba(v, plano.pneu_I, q0, q1)
def J1(): gig('J1')
def K1(): gig('K1')
def L2(): ceu_d(); sol((.3, .62, -.5), 1.4, '#FFEFD8'); cockpit(*Q_('L2'))
