# mundo.py : one place per scene
from dx_cylinder3d import *
from praia3d import banheiro, pato, toalha
import plano
from aviao3d import _liso
from plano import CLIPES
def some_em(v, q_, q0, q1):
    """the whole piece v is gone from frame q_ on"""
    L = [v] + list(v.children_recursive)
    for o in L: [(setattr(o, 'hide_render', q >= q_), o.keyframe_insert('hide_render', frame=q)) for q in (q0 - 2, q_ - 1, q_)]
def A1(): q0, q1 = Q_('A1'); rasoi(q0, q1); cilindro((0, -.38, 0)); luz((.9, -1.9, 1.9), 24, '#FFF4E4', .5)
def B1():
    q0, q1 = Q_('B1'); rasoi(q0, q1, plano.fogo_B); v = cilindro((-.62, .30, 0), .12); some_em(v, 243, q0, q1); mangueira([(-.10, 1.72, .72), (-.25, 1.55, .30), (-.42, 1.30, .05), (-.55, 1.05, .02), (-.80, .95, .02)])
def C1():
    q0, q1 = Q_('C1'); cinema(q0, q1, plano.tela_C); v = cilindro((DXC, -.02, .50), .10); a = PRT()
    [almof('oc', (.13, .02, .085), (x, YPL - .045, .565), mat('cy_oc%d' % (x > 0), ('#3E8AE8', '#E8322E')[x > 0], rug=.2, emi=.25), .02, pai=v) for x in (-.085, .085)]; caixa('ocp', (.32, .02, .025), (0, YPL - .035, .615), BRN(), pai=v, bis=.004)      # 3D glasses
def E1(): q0, q1 = Q_('E1'); quartos_h(q0, q1, plano.abre_E)
def E2():
    q0, q1 = Q_('E2'); banheiro(q0, q1, lambda q: 0., .02); caixa('par2', (9, .2, 5.), (0, 1.80, 3.66), bpy.data.objects['par'].data.materials[0], bis=0); pato((.55, -.10, .66), .4, .088); tubo('ch', [(1.25, 1.62, .2), (1.25, 1.62, 2.55), (1.10, 1.3, 2.62), (.95, 1.0, 2.55)], .022, LAT5(), 12); cil('chh', .13, .05, (.95, 1.0, 2.52), LAT5(), n=30, r2=.05)
    caixa('esm', (.80, .05, 1.0), (-1.35, 1.62, 1.95), LAT5(), bis=.02); caixa('es', (.70, .055, .90), (-1.35, 1.615, 1.95), cor_('esp', '#BFE6F2', rug=.12, esp=.8, emi=.25), bis=0); caixa('barr', (.9, .03, .03), (2.0, 1.60, 1.45), LAT5(), bis=0); almof('toa', (.55, .05, .75), (2.0, 1.57, 1.10), PELUCIA('#F0A03A'), .02); [caixa('tof', (.56, .055, .05), (2.0, 1.565, .82 + a), PELUCIA('#FFF2DC'), bis=0) for a in (0, .09)]
def G1(): q0, q1 = Q_('G1'); gali(q0, q1, tras=True); L_ = luz((0, 0, 0), 30, '#FFD8A0', .4); PC3.EXTRA.append(lambda q: setattr(L_, 'location', (-.7, plano.y_G(q) + 2.0, 2.2)))
def H1(): q0, q1 = Q_('H1'); gali(q0, q1, luzc=plano.luz_H); luz((.6, -6.2, 2.2), 14, '#C8D0FF', .4)
def I1(): q0, q1 = Q_('I1'); gali(q0, q1, plano.abre_I); luz((-.5, -2.7, 2.1), 24, '#FFD8A0', .5)
def K1():
    q0, q1 = Q_('K1'); galpao(q0, q1); b = cilindro((-60, 4, 0), 0, 'A-27'); [clona(b, (x, -.02, 0), rot=(0, 0, .14 * math.sin(i * 3))) for i, x in enumerate(np.arange(-3.1, 3.4, .62))]
def L1(): q0, q1 = Q_('L1'); galpao(q0, q1); calendario((.45, 2.86, 1.72))
def M1(): q0, q1 = Q_('M1'); galpao(q0, q1, tralha=False); bancada4(); baldes(-.34, 3, z=2.0); luz((0, -1.4, 2.6), 40, '#FFF4E4', .8)
def N1(): q0, q1 = Q_('N1'); galpao(q0, q1); calendario(); luz((.4, .6, 2.5), 26, '#FFF4E4', .5)
def O1(): q0, q1 = Q_('O1'); galpao(q0, q1); tanque_c(q0, q1, desce=plano.desce_O); mostrador((0, 1.02, 2.28), plano.pressao, q0, q1, .24); cil('mh', .03, .30, (0, 1.05, 2.06), LAT5(), n=14); luz((.4, -.8, 2.2), 30, '#E8F8FF', .5)
def P1(): q0, q1 = Q_('P1'); galpao(q0, q1); [cilindro((x, y, 0), a, c) for x, y, a, c in ((.92, 1.0, .1, 'B-28'), (1.50, .95, -.1, 'D-29'), (-1.35, 1.2, .1, 'A-27'))]; cilindro((1.20, 1.05, .82), .05, 'A-30'); baldes(-.1, 3)
def Q1(): q0, q1 = Q_('Q1'); rasoi(q0, q1); cilindro((-.25, 2.0, 0), 0, 'D-31')
def R1(): q0, q1 = Q_('R1'); rasoi(q0, q1, foto=True, tawa_=True); cilindro((-.25, 2.0, 0), 0, 'D-31')
