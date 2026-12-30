# mundo.py : one place per scene, two worlds: the hall (lens to +y) and the yard (lens to -y)
from dx_khirki3d import *
import plano
from plano import CLIPES
Q_ = lambda c: CLIPES[c]['q']
SO, FL = (lambda q: 0.), plano.FLO
def A1(): q0, q1 = Q_('A1'); luz_salao(.8, 1.2); fora_janela(); salao_k(q0, q1, (SO, plano.abre_A1, plano.abre_A2), treme=lambda q: .5 + .9 * plano.lisa((q - 16) / 10.))
def B1(): q0, q1 = Q_('B1'); luz_salao(.55, 1.2); fora_janela(); salao_k(q0, q1, (FL, FL, FL), treme=1.2, luzf=210., corpos=(1, 2), desde=(0, 0, 0))
def C1(): q0, q1 = Q_('C1'); luz_salao(1., 1.2); fora_janela(); salao_k(q0, q1, (FL, FL, FL), treme=0., corpos=()); luz((1.6, -1.6, 2.0), 22, '#FFD9A8', .6)
def D1(): q0, q1 = Q_('D1'); luz_salao(1., 1.2); fora_janela(); salao_k(q0, q1, (FL, FL, FL), treme=1.2, corpos=(0, 1)); luz((2.4, -1.6, 2.0), 24, '#FFD9A8', .6)
def E1():
    q0, q1 = Q_('E1'); luz_salao(1.15, .8, '#A08ACC', '#A0645A'); fora_janela(); f = lambda q: 1.45 * plano.lisa((q - 508) / 10.)
    salao_k(q0, q1, tabuas=(0, 0, (452, 477)), porta=f); luz((3.0, -.6, 2.1), 26, '#FFD09A', .6); luz_v((XP, 4.6, 1.6), lambda q: 60 * plano.lisa((q - 508) / 10.), '#9AB4FF', .5)
def yard(c, luar=1., rot=30, **k): q0, q1 = Q_(c); noite(c, luar, rot); quintal(q0, q1, **k); return q0, q1
def F1():
    from plano import her_F
    P = [her_F(q) for q in range(552, 712, 8)]; q0, q1 = yard('F1', 1.35, tabuas=(0, 0, 0), foco=(1.5, 7.5), luzj=lambda q: 1.25); luz((.8, 11.5, 2.6), 60, '#C8D6FF', .8)
def G1(): q0, q1 = Q_('G1'); luz_salao(1.5, .35, '#C08AB0', '#B8705A'); fora_janela(); salao_k(q0, q1, tabuas=(0, 0, 0), luzf=230.)
def H1(): q0, q1 = Q_('H1'); luz_salao(1.3, .5, '#A88AC0', '#A8685A', brilho=1.4); sol((.3, .5, -.6), .8, '#A8C0FF'); fora_janela(); salao_k(q0, q1, tabuas=(0, 0, 0), luzf=120., corpos=(0, 2)); luz((.5, 1.2, 2.3), 9, '#FFD09A', .4); luz((.4, 5.2, 2.4), 60, '#C8D6FF', .6)
def I1(): q0, q1 = yard('I1', 1.35, tabuas=(0, 0, 0), quebra=plano.QB, foco=(1.0, 6.), luzj=lambda q: 1.2); [luz((x, 8.6, 2.6), 44, '#C8D6FF', .8) for x in (3.4, .4, -2.6)]
def J1(): q0, q1 = Q_('J1'); luz_salao(.45, 2.2, '#98B4FF', '#8488C8', 1.15); fora_janela(); salao_k(q0, q1, quebra=(0, 0, 0), tabuas=(0, 0, 0), fogo=lambda q: .6, luzf=70., corpos=(0, 1, 2), desde=(0, .5, 0)); luz((.4, -1.8, 2.0), 22, '#FFDDB4', .6)
def L1(): q0, q1 = Q_('L1'); luz_salao(.45, 2.2, '#98B4FF', '#8488C8', 1.15); fora_janela(); salao_k(q0, q1, quebra=(0, 0, 0), tabuas=(0, 0, 0), fogo=lambda q: .6, luzf=70., corpos=()); luz((-1.0, -1.9, 1.9), 24, '#FFDDB4', .6)
def M1(): q0, q1 = yard('M1', 1.4, tabuas=(0, 0, 0), quebra=(0, 0, 0), porta=lambda q: 1.45, foco=(3.0, 7.), luzj=lambda q: .9); L_ = luz((0, 0, 2.6), 70, '#D4DEFF', .8); PC3.EXTRA.append(lambda q: setattr(L_, 'location', (plano.her_M(q)[0] - .6, plano.her_M(q)[1] + 2.6, 2.5))); tapete_neve(q0, q1)
def tapete_neve(q0, q1):
    """quilt that is pulled like a sledge"""
    o = almof('trapo', (1.9, 1.7, .07), (0, 0, .05), mtex('kh_trapo', 'lona', (1.2, 1.2), alt='lona', rug=.95, tinta='#D8483E', cor_mul=1.5), .03); v = vazio('trv'); o.parent = v; tomba(v, lambda q: ((*plano.pilha_M(q)[:2], .02 + .015 * math.sin(q * .7)), (.02 * math.sin(q * .9), .02 * math.sin(q * .6), .74)), q0, q1)
def N1(): q0, q1 = Q_('N1'); luz_salao(1.3, .4, '#B48AB8', '#B0705A'); fora_janela(); salao_k(q0, q1, tabuas=(0, 0, 0), luzf=230.); luz((-1.2, -1.7, 1.9), 14, '#FFD09A', .6)
def O1(): q0, q1 = Q_('O1'); luz_salao(1.3, .4, '#B48AB8', '#B0705A'); fora_janela(); salao_k(q0, q1, tabuas=(0, 0, 0), luzf=200.); luz((.3, -1.0, 2.0), 14, '#FFD09A', .6)
def P1():
    q0, q1 = Q_('P1'); mundo('ceu4_por', amb='#C8C4F4', forca=.95, rot=60, chao='#D8C8EC', brilho=1.1); sol(plano.SOLD, 2.6, '#FFD0A0'); quintal(q0, q1, tabuas=(0, 0, 0), quebra=(0, 0, 0), porta=lambda q: 1.45, foco=(1.0, 7.), luzj=lambda q: .25)
def Q1():
    q0, q1 = Q_('Q1'); luz_salao(.9, 1., '#8E94DC', '#8A5A60', brilho=1.3); fora_janela(); salao_k(q0, q1, (FL, FL, FL), ang=False, corpos=(0, 2)); colcha_gig(q0, q1); angeethi((-.12, 6.15, 0), q0, q1, s=1.35, luzf=420.); luz((-.1, 4.5, 2.4), 40, '#C8D6FF', .6); luz((-.2, -.6, 2.1), 18, '#FFD9A8', .6)
def colcha_gig(q0, q1):
    """the thickest quilt of the hotel, for one little bird"""
    corpo_c((CAMAS[1][0] + .10, YC, HC + .01), 1, '#E8A23A', 3, q0, q1, alt=1.55)
def R1(): q0, q1 = Q_('R1'); luz_salao(.8, 1.2); fora_janela(); salao_k(q0, q1, (SO, SO, plano.abre_R2), ang=False, treme=.5); luz_v((ANG[0], ANG[1], .98), lambda q: 150 * (1 + .10 * math.sin((q - 1958) * .31) + .07 * math.sin((q - 1958) * .83)), '#FF8A3A', .25)
