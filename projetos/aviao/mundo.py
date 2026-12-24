# mundo.py : one place per scene
from aviao3d import *
from plano import CLIPES
Q_ = lambda c: CLIPES[c]['q']
def dentro_(c, abre=None, parede=True, lz=(), **k):
    """cabin at dusk"""
    q0, q1 = Q_(c); ceu_por(60, 1.05, '#E8DCF4', '#D8B4A0'); k.setdefault('y0', -5.); k.setdefault('filas', range(0, 8)); cabine(q0=q0, q1=q1, **k); parede and parede_fundo(abre, q0, q1)
    for p, f, cor, r in lz: luz(p, f, cor, r)
def A1(): dentro_('A1', plano.porta_A, sem_meio=(1, 2, 3), sem_esq=(1, 2, 3), y0=-1.6, filas=range(0, 4), lz=[((.7, .9, 1.9), 14, '#FFF0DC', .4), ((0, 5.2, 1.7), 5, '#FFD9A6', .1)])
def P1(): dentro_('P1', plano.porta_P, sem_meio=(1, 2, 3), sem_esq=(1, 2, 3), y0=-1.6, filas=range(0, 4), lz=[((.7, .9, 1.9), 16, '#FFF0DC', .4), ((0, 5.2, 1.7), 5, '#FFD9A6', .1)])
SM = dict(sem_meio=(0, 1, 2, 3, 4), sem_esq=(1, 2, 3), y0=-1.6, filas=range(0, 4))
def B1(): dentro_('B1', lz=[((.8, 1.5, 1.9), 19, '#FFF0DC', .4)], **SM); cobertor((XB, 2.62, .74), '#4A6AC8', s=1.0) if 0 else None
def C1(): dentro_('C1', lz=[((.6, 1.5, 1.6), 19, '#FFF0DC', .4)], **SM)
def D1(): dentro_('D1', lz=[((.5, 2.9, 1.9), 20, '#FFF0DC', .4)], sem_meio=(0, 1, 2, 3), y0=-1.6, filas=range(0, 4))
def E1(): dentro_('E1', y0=-9., filas=range(0, 12), sem_esq=(0,), sem_meio=(0,), lz=[((-.3, 3.4, 1.9), 14, '#FFF0DC', .4)])
def G1(): dentro_('G1', lz=[((.1, 1.9, 1.9), 19, '#FFF0DC', .4)], sem_meio=(1, 2, 3), sem_esq=(1, 2, 3), y0=-1.6, filas=range(0, 4))
def H1(): dentro_('H1', lz=[((.6, 1.6, 1.5), 19, '#FFF0DC', .4)], **SM)
def I1(): dentro_('I1', lz=[((.7, -1.2, 1.5), 12, '#FFF0DC', .4), ((.7, 1.6, 1.5), 14, '#FFF0DC', .4)], sem_meio=range(0, 9), sem_esq=(1,), y0=-5.)
def J1():
    dentro_('J1', lz=[((.8, 1.4, 1.5), 16, '#FFF0DC', .4), ((-1.25, 3.1, 2.12), 9, '#FFC878', .12)], aberta=plano.bin_J, **SM)
    _, q1 = Q_('J1'); [caixa('fund_b', (.02, .98, .62), (-1.55, 3.1, 2.08), mat('luz_b', '#FFCB84', emi=1.3), bis=0)]
def O1(): dentro_('O1', lz=[((.8, 1.2, 1.7), 19, '#FFF0DC', .4)], **SM)
def K1(): dentro_('K1', y0=-9., filas=range(0, 12), sem_meio=(0,), sem_esq=(0,), lz=[((.1, 1.6, 2.0), 16, '#FFF0DC', .4)]); carrinho((0, .05, 0), PI)
def F1():
    ceu_por(200); sol(plano.SOL, 2.6, '#FFE0BE'); antes = set(bpy.data.objects); fuselagem(None); asas(); novo = [o for o in bpy.data.objects if o not in antes and o.parent is None]; w = vazio('todo'); q0, q1 = Q_('F1')
    for o in novo: o.parent = w
    w.scale = (.36,) * 3; tomba(w, lambda q: ((3.5 - .05 * (q - q0), 46, 13.5), (-.10, .0, -PI / 2 + .25)), q0, q1); r = rg(2); nuvens([(x, y, z, t) for x, y, z, t in zip(r.uniform(-60, 60, 34), r.uniform(20, 120, 34), r.uniform(-34, -16, 34), r.uniform(4, 10, 34))] + [(-9, 26, 5., 2.4), (10, 30, 1., 3.0), (-6, 14, -6.5, 2.0), (7, 12, -8, 2.2)], .03, q0, q1)
def aviao_cortado(c, tampa=None, alcap=None, aberta=None, vazia=(), fora=True, queda=None):
    q0, q1 = Q_(c); ceu_por(200, .75); sol((-.62, .30, -.52), 2.0, '#FFE0BE'); cabine(filas=range(0, 8), y0=-4.7, y1=YP, meio=False, dir_=False, teto=False, aberta=aberta, q0=q0, q1=q1, luzes=0, longe_=False, corte=.45)
    caixa('piso_f', (2.5, 2.6, .2), (-.80, 5.85, -.1), carpete(), bis=0); caixa('par_e', (.06, 2.65, 5.1), (-2.1, 5.88, 2.4), laminado('lam2', '#7A5A8E', '#8A6A9E'), bis=0); sotao(q0, q1, alcap, vazia=vazia, queda=queda); escada(); porao(); lm = laminado(); caixa('pf1', (1.75, .10, 2.42), (-1.32, YP + .05, 1.2), lm, bis=.01); [caixa('bat', (.07, .16, 2.05), (s * .455, YP + .02, 1.0), CR(), bis=.015) for s in (-1, 1)]; caixa('bat2', (.98, .16, .07), (0, YP + .02, 2.03), CR(), bis=.015); caixa('pf3', (.90, .10, .36), (0, YP + .05, 2.23), lm, bis=.01)
    d = almof('ptc', (.82, .055, 1.96), (-.41, YP - .38, .99), CR2(), .02, (0, 0, -1.2)); caixa('par_r', (2.6, .1, 5.2), (-.8, 7.12, 2.4), CR2(), bis=0); caixa('par_t', (2.6, .1, 2.6), (-.8, -4.68, 1.2), lm, bis=0)
    for y in (-3.4, -1.2, 1., 3.0): luz((1.3, y, 2.1), 30, '#FFE6C4', .5)
    luz((1.6, 5.7, 2.6), 55, '#FFE0B0', .5); [luz((1.9, y, 4.2), 24, '#FFDCB0', .6) for y in (-2.6, .4, 3.2)]
    if fora: fuselagem((-4.75, 7.2), .45, tampa, q0, q1); asas()
def L1():
    aviao_cortado('L1', plano.TAMPA); q0, q1 = Q_('L1'); r = rg(2); nuvens([(x, y, z, t) for x, y, z, t in zip(r.uniform(-140, 66, 130), r.uniform(-160, 60, 130), r.uniform(-38, -20, 130), r.uniform(6, 13, 130))] + [(-26, -6, 1, 4.), (-32, 14, -5, 5.), (-24, 30, 4, 3.4), (-40, -30, 8, 6.)] + [(x, y, -13 - 3 * abs(math.sin(x)), 4.5) for x in range(-40, 8, 9) for y in range(-60, 50, 13)], .16, q0, q1)
ABERTA = lambda q: 1.
def M1(): aviao_cortado('M1', ABERTA, plano.ALC, queda=plano.queda_M)
def N1(): aviao_cortado('N1', ABERTA, plano.ALC_N, plano.BIN_N, vazia=(0,))
