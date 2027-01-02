# mundo.py : one place per scene
import os
from varas3d import *
from varas3d import _liso, _mm, _tec
import plano
_T = lambda *a: [os.path.join(plano.H, x) for x in a]
QUENTE, GUARDA = 'tela_quente.jpg', 'tela_guarda.jpg'
def poltrona(p, rot=0.):
    """the boss's brown armchair"""
    v = vazio('polt', p); v.rotation_euler = (0, 0, rot); c = mat('va_couro', '#A8482E', rug=.45, esp=.5); almof('as', (.78, .70, .24), (0, 0, .40), c, .09, pai=v); almof('en', (.84, .24, .95), (0, .36, .82), c, .10, (-.12, 0, 0), v); [almof('br', (.20, .72, .34), (s * .44, -.02, .55), c, .08, pai=v) for s in (-1, 1)]; cil('pe', .30, .10, (0, 0, .08), ESC_v(), n=28, pai=v, bis=.02); cil('pf', .07, .2, (0, 0, .20), CIN_v(), pai=v)
def A1(): controle_v(*Q_('A1'), _T(QUENTE)); poltrona((.98, .62, 0), -.35)
def _nave(c, **k): q0, q1 = Q_(c); espaco_v(sol_=plano.SOLE); return q0, q1
def B1():
    q0, q1 = _nave('B1'); estacao_v(plano.quente_B); w = vazio('esc', (0, 0, 0)); na, nx = 26, 20; A = np.linspace(-1.42, 1.42, na); X = np.linspace(-2.95, 2.05, nx); V = [(x, (RE + .07) * math.sin(a), (RE + .07) * math.cos(a)) for x in X for a in A]; I = np.arange(na * nx).reshape(nx, na); o = malha('escudo', V, np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4), BRA_v(), liso=True, pai=w); d = o.modifiers.new('s', 'SOLIDIFY'); d.thickness = .05; [tubo('ne', [(x, (RE + .10) * math.sin(a), (RE + .10) * math.cos(a)) for a in A], .030, VER_v() if k == 1 else CIN_v(), 8, w) for k, x in enumerate((-2.9, -.45, 2.0))]; tomba(w, plano.escudo_B, q0, q1)
def C1(): controle_v(*Q_('C1'), _T(QUENTE), alarme=lambda q: 160 * max(0, math.sin(q * .35)))
def D1(): q0, q1 = Q_('D1'); oficina_v(q0, q1, mesa=False, varas_=False, prat=False); robo_v((-.98, 1.62, 0), plano.braco_D, q0, q1); parede_mock()
def E1(): q0, q1 = Q_('E1'); oficina_v(q0, q1); maq_cost((.30, MESA_O[1] - .1, MESA_O[2]), 1.15, q0, q1, plano.roda_E); pano_v(plano.pano_E, 1.)
def F1(): q0, q1 = Q_('F1'); oficina_v(q0, q1); maq_cost((.30, MESA_O[1] - .1, MESA_O[2]), 1.15); pano_v(lambda q: 1.)
def G1(): q0, q1 = Q_('G1'); oficina_v(q0, q1, varas_=False); maq_cost((.55, MESA_O[1] - .1, MESA_O[2]), 1.05); cil('lixo', .24, .55, (-1.0, .25, .275), CIN_v(), n=28, r2=.28, bis=.01)
def H1():
    q0, q1 = Q_('H1'); oficina_v(q0, q1, varas_=False); caixa('bq', (.70, .40, .15), (0, 1.90, .078), MADR('#C8803E', 1.5), bis=.02, eixo=0); x, y, z = MESA_O; v = vazio('cxa', (0, y - .18, z)); b, r, es = _liso('va_cxa', '#EAF0F8', '#FFFFFF', .5), VER_v(), mat('va_furo', '#3A3E58', rug=1., esp=0.); L_ = 2.3; caixa('fd', (L_, .34, .03), (0, 0, .015), b, pai=v, bis=.005); [caixa('ld', (L_, .03, .24), (0, s * .17, .12), b, pai=v, bis=.006) for s in (-1, 1)]; [caixa('tp', (.09, .38, .26), (s * L_ / 2, 0, .13), r, pai=v, bis=.02) for s in (-1, 1)]; [vara3((-1.08, -.09 + .06 * i, .06 + .012 * (i % 2)), (PI, 0, 0), 2.15, v, False) for i in range(4)]; r_ = rg(3)
    def pn(q):
        h = .03 + .31 * lisa((q - 764) / 22.) - .15 * lisa((q - 802) / 7.); U, W = np.meshgrid(np.linspace(-1.0, 1.0, 70), np.linspace(-.14, .14, 12)); Z = h + (.03 * np.sin(U * 19 + 1.2 * np.sin(W * 20)) + .02 * np.sin(U * 41 + W * 30)) * (h > .05) - .25 * np.abs(W) * (h / .2); return np.c_[U.ravel(), W.ravel(), np.maximum(Z, .03).ravel()]
    I = np.arange(70 * 12).reshape(12, 70); viva('pnc', np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4), _mm('va_pano0', lambda: _tec('va_pano0', LAJ[0])), pn, v)
    t = vazio('tam', (0, .17, .25), v); caixa('tmp', (L_ + .1, .38, .035), (0, -.19, 0), b, pai=t, bis=.01); [caixa('tf', (.07, .40, .045), (x_, -.19, 0), AMA_v(), pai=t, bis=.01) for x_ in (-.55, .55)]; tomba(t, lambda q: ((0, .17, .25), (-2.0 * (1 - lisa((q - 803) / 9.)), 0, 0)), q0, q1)
def H2():
    q0, q1 = _nave('H2'); v = capsula_v(); w = vazio('nv', (0, 0, 0)); v.parent = w; caixa_f((-.75, 0, 1.20), (0, 0, 0), 2.5, w, s=1.15); boia3((-2.35, 0, 1.20), .16, w); tomba(w, plano.cap_H, q0, q1); e = vazio('longe', (15, 24, 8)); e.rotation_euler = (.25, -.35, .5); e.scale = (.95,) * 3; estacao_v(lambda q: 1.1, e)
def I1(): q0, q1 = Q_('I1'); dentro_v(q0, q1, lambda q: 1., lambda q: .88 + .01 * math.sin(q * .6))
def J1(): q0, q1 = Q_('J1'); dentro_v(q0, q1, lambda q: 1., lambda q: .88)
def K1():
    q0, q1 = Q_('K1'); dentro_v(q0, q1, lambda q: 1., lambda q: .90, feixe_=False); hx, hy, hz = HATD; w = vazio('k', (0, 0, 0)); caixa_f((0, 0, 0), (0, -PI / 2, 0), 1.75, w, s=.95); tomba(w, lambda q: ((hx, hy, 1.50 + .25 * lisa((q - 1036) / 16.)), (0, 0, .15)), q0, q1); g = vazio('feixe_p', (0, 0, 0)); [cil('pa%d' % i, .026, 2.4, (.055 * math.cos(a), .055 * math.sin(a), 0), AZU_v(), n=12, pai=g) for i, a in enumerate((.5, 2.1, 3.7, 5.2))]; cil('pp', .085, 1.9, (0, 0, 0), _mm('va_pano0', lambda: _tec('va_pano0', LAJ[0])), n=18, pai=g); [cil('pf', .095, .05, (0, 0, z), AMA_v(), n=18, pai=g) for z in (-.6, .0, .6)]; tomba(g, lambda q: ((hx, hy, 1.95 + 1.15 * plano.passos(q, plano.EMP[:2])), (0, 0, 0)), q0, q1)
def _abertura(c, quente, abre, mastro):
    q0, q1 = _nave(c); v = estacao_v(quente); guarda_v(v, abre, mastro, q0, q1, RE, detalhe=c in ('K2', 'N1', 'R2')); return q0, q1
def K2(): _abertura('K2', lambda q: 1.1, lambda q: 0., plano.mastro_K)
def N1(): _abertura('N1', lambda q: 1.1 * (1 - .9 * lisa((q - 1335) / 50.)), plano.abre_N, plano.mastro_N)
def P1(): _abertura('P1', plano.quente_P, plano.abre_P, lambda q: MASTRO)
def R2(): _abertura('R2', lambda q: .05, lambda q: 1., lambda q: MASTRO)
def _pedestal(p, s, nivel): termo_v(p, s, nivel); b = ESC_v(); h = p[2] - 1.05 * s; h > .05 and (caixa('pd', (.12, .10, h), (p[0], p[1] + .04, h / 2), b, bis=.02), caixa('pdb', (.60, .40, .05), (p[0], p[1] + .04, .025), b, bis=.015))
def L1(): controle_v(*Q_('L1'), _T(QUENTE)); _pedestal((.98, .95, 1.42), .98, plano.termo_L)
def M1(): controle_v(*Q_('M1'), _T(QUENTE), alarme=lambda q: 120 * max(0, math.sin(q * .35)))
def O1(): dentro_v(*Q_('O1'), plano.quente_O, plano.termo_O, furo=True, feixe_=False, sacos_=((-.62, '#E8503E', -.10), (.30, '#3E7AE0', .12), (1.20, '#3EA868', -.05)), t_p=(-1.42, 4.35, 1.75))
def Q1(): controle_v(*Q_('Q1'), _T(GUARDA))
def R1(): controle_v(*Q_('R1'), _T(GUARDA))
def pier(x, y0, y1, z=.10):
    m = mtex('pier', 'tabuado9', (.8, .8), alt='tabuado9_alt', fb=.6, rug=.85, tinta='#C8A276', cor_mul=1.7); m2 = mtex('pau_l', 'dormente', (1, 1), alt='dormente_alt', rug=.9, tinta='#B8865A', cor_mul=1.2); [caixa('tab', (2.3, .20, .05), (x, y, z), m, (0, 0, rg(900 + int(y * 50)).normal(0, .012)), eixo=0, bis=.008) for y in np.arange(y0, y1, .225)]; [caixa('est', (.12, .12, 1.7), (x + s * 1.1, y, z - .35), m2, bis=.02) for y in np.arange(y0 + .3, y1, 1.6) for s in (-1, 1)]
def S1():
    import natureza as N
    ceu(60); praia = .25; f = lambda X, Y: -np.clip((Y - praia - .5 * np.sin(X * .5) - .2 * np.sin(X * 1.7)) * .16, 0, 2.2) + np.clip((np.hypot(X, Y - 60) - 118) / 16, 0, 1) * (Y > 8) * 3.6; terreno(f, foco=(0, 3.)); lago((0, 60, -.12)); longe(); mata(128, 420, .6, 5, c=(0, 60)); tufos((-7, -1.9, -3.4, .5), 120, 4); tufos((1.4, 7, -3.4, -.1), 90, 5, (.15, .4)); seixos((-5, 5, -3.5, .6), 260); N.arvore((-5.4, 3.0, 0), 1.6, 3); N.arvore((7.6, 2.4, 0), 1.7, 6); pier(-.62, -1.2, 3.6); balde3((-1.52, 1.9, .13), None, 1.15, False, (0, 0, .4), '#3E8AE0'); JO.frente('verde', [(2.0, -1.0, .45)]); [JO.flor((x, y, 0), 1.2, k, i) for i, (x, y, k) in enumerate(((1.15, -.3, '#F4F0EA'), (1.45, -.6, '#FFD23E'), (-2.1, -.6, '#E8524A')))]
if os.environ.get('TELAS'):
    def T1(): _nave('B1'); estacao_v(lambda q: 1.1)
    def T2(): _nave('N1'); v = estacao_v(lambda q: .05); guarda_v(v, lambda q: 1., lambda q: MASTRO, 1410, 1420, RE)
