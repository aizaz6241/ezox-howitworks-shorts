# mundo.py : one place per scene
from moeda3d import *
import plano
from plano import BAN, ZC, CAFE, GIG
from mov import lisa, quica
def _gigante():
    moeda(GIG['p'], (-.10, 0, 0), GIG['s']); capa_b((0, .10, .98), 1.12); r = rg(5); P = [(.60 * .50 * math.cos(a) * k, .16 - .105, 1.40 + .60 * .56 * math.sin(a) * k - .03) for k in (.80, .98) for a in np.radians(np.arange(204, 340, 15))]; espuma_b(P, .062)
def A1(): barbearia(*Q_('A1')); _gigante(); caixa('bca', (1.3, .42, .10), (-2.2, 1.9, .46), MADR('#A8643E', 1.6), bis=.02, eixo=0); [caixa('bcp', (.08, .34, .44), (-2.2 + s * .55, 1.9, .22), MADR('#A8643E', 1.6), bis=.01) for s in (-1, 1)]
def N1():
    barbearia(*Q_('N1')); _gigante(); caixa('bca', (1.3, .42, .10), (-2.2, 1.9, .46), MADR('#A8643E', 1.6), bis=.02, eixo=0); [caixa('bcp', (.08, .34, .44), (-2.2 + s * .55, 1.9, .22), MADR('#A8643E', 1.6), bis=.01) for s in (-1, 1)]
    caixa('mfr', (.9, .4, .06), (-1.55, -1.75, 1.0), MADR('#B8764A', 1.6), bis=.015, eixo=0); [pilha((-1.80 + i * .17, -1.78 + .05 * (i % 2), 1.03), n, .075, i, True) for i, n in enumerate((9, 13, 7, 11))]
def B1():
    barbearia(*Q_('B1'), cadeira_=False); cadeira_b((1.75, 1.3, 0), -.5); bancada(.86, 0, 1.9, .5, 1.15); [pilha((-.7 + i * .26, 1.15, .90), 3 + (i * 5) % 7, .11, i) for i in range(6)]
def _banco(c, linhas, some_=None, extra=True):
    q0, q1 = Q_(c); barbearia(q0, q1, cadeira_=False); cadeira_b((2.3, 1.5, 0), -.7); bancada(BAN['z'] - .03); suporte((BAN['x'], BAN['y'], BAN['z']), BAN['s']); v, S_ = moeda((BAN['x'], BAN['y'], ZC), (0, 0, 0), BAN['s'], linhas=linhas)
    if extra: aparas((-.42, -.08, .89), 26, .15, .05, 3, .9); pilha((.86, .10, .89), 5, .085, 2); frasco((-.86, .12, .89), '#3EB8A8', 0, .9)
    return v, S_
def corta(S_, ang, q0, q1, a0):
    """hide each arc when the razor passes it (angles in radians, a0 = start)"""
    t = []
    for g in range(len(S_)):
        m = (g + .5) * 2 * math.pi / len(S_); m -= 2 * math.pi * (m > math.pi); q = next((q for q in range(q0, q1 + 1) if ang(q) >= m >= a0 - .05), 99999); t.append(q)
    some(S_, t, q0)
def B2(): v, S_ = _banco('B2', 'liso'); corta(S_, plano.ANG_B, *Q_('B2'), math.radians(28))
def H2(): v, S_ = _banco('H2', True); corta(S_, plano.ANG_H, *Q_('H2'), math.radians(20))
def C1(): padaria(*Q_('C1'))
def I1(): padaria(*Q_('I1'))
def I2(): padaria(*Q_('I2'))
def I3(): padaria(*Q_('I3'))
def C2():
    q0, q1 = Q_('C2'); barbearia(q0, q1, cadeira_=False); cadeira_b((2.3, 1.5, 0), -.7); bancada(BAN['z'] - .03)
    for i, (x, n) in enumerate(((.0, 190), (.0, 120))): v = aparas((x, 0, .885), n, .34, .52, 5 + i, 1.); chaves(v, 'scale', [(q, (.12 + 1.15 * lisa((q - 268 - i * 8) / 46.),) * 2 + (.10 + 1.25 * lisa((q - 272 - i * 8) / 50.),)) for q in range(q0 - 2, q1 + 3)])
def D1():
    casa_b(*Q_('D1')); m = MADR('#A8643E', 1.6); cil('mesa', .62, .06, (0, -.05, .80), m, n=50, bis=.01); torno('pmesa', [(.05, .78), (.07, .5), (.05, .3), (.10, .12), (.30, .04), (.32, 0)], (0, -.05, 0), m, n=30); torno('prato', [(.001, .02), (.10, .02), (.20, .10), (.215, .10), (.12, 0), (.001, 0)], (.0, -.18, .83), mat('prato', '#FFFFFF', rug=.3, esp=.6), n=40); torno('sopa', [(.001, .085), (.18, .085)], (0, -.18, .83), mat('sopa', '#F08A3E', rug=.3), n=40)
    p = PRATA(); caixa('quad', (2.1, .06, 1.15), (.85, 2.34, 2.05), mat('quadv', '#2E5A6E', rug=.9), bis=.02); INT.moldura((.85, 2.32, 2.05), 2.1, 1.15, .09)
    for i in range(6): x = .02 + i * .33; o = esfera('cv', (.105, .03, .15), (x, 2.24, 2.36), p, None, 20); tubo('cb', [(x, 2.24, 2.22), (x, 2.23, 1.95), (x, 2.24, 1.68)], .026, p, 12); esfera('cf', (.045, .03, .05), (x, 2.24, 1.65), p, None, 14)
def D2():
    casa_b(*Q_('D2'), cor='damasco_cl'); banheira((0, .2, .03), 1.15); r = rg(3); [esfera('esp', r.uniform(.07, .115), (lambda a, d: (.68 * d * math.cos(a), .2 + .27 * d * math.sin(a), .90 + r.uniform(-.01, .06)))(r.uniform(0, 6.28), math.sqrt(r.random())), mat('espuma', '#FFFFFF', rug=.5, emi=.10), None, 14) for _ in range(46)]
def D3():
    casa_b(*Q_('D3'), cor='damasco_no'); pd = mtex('degrau', 'marmore', (.5, .5), rug=.3, esp=.5, tinta='#F4E8E0', cor_mul=1.1); cil('ped1', 1.25, .12, (0, .35, .06), pd, n=60, bis=.01); cil('ped2', .85, .12, (0, .35, .18), pd, n=60, bis=.01); privada((0, .35, .24)); luz((0, -.6, 3.0), 90, '#FFF0B8', .3)
    for s in (-1, 1): torno('col', [(.22, 0), (.22, .10), (.16, .16), (.14, .3), (.12, 2.3), (.19, 2.4), (.20, 2.5)], (s * 1.15, 1.5, 0), pd, n=30); esfera('bolao', .20, (s * 1.15, 1.5, 2.68), INT.OURO(), None, 24)
RAIOS = (1., .86, .73, .60, .47)
def E1():
    q0, q1 = Q_('E1'); barbearia(q0, q1, cadeira_=False); cadeira_b((2.3, 1.5, 0), -.7); bancada(BAN['z'] - .03, w=2.6)
    for i, R in enumerate(RAIOS):
        x = -.80 + i * .41; v, _ = moeda((x, 0, .89 + .24 * R), (-.16, 0, 0), .24, R); a = 450 + i * 9
        if i: chaves(v, 'scale', [(q, (max(.001, .24 * (quica(q - a, .9, .55, .22) if q >= a else 0)),) * 3) for q in range(q0 - 2, q1 + 3)])
def E2(): trono(*Q_('E2'))
def E3(): trono(*Q_('E3'))
def F1(): rua(*Q_('F1'))
def F3(): rua(*Q_('F3'), giro=30)
def F2():
    q0, q1 = Q_('F2'); casa_b(q0, q1, cor='damasco_cl'); v = vazio('lev', (1.0, 0, 0)); c = INT.cama((0, 0, 0), 0, '#4A78C8'); c.parent = v; c.rotation_euler = (0, 0, math.pi / 2); c.location = (-1.1, .7, 0); c.scale = (1.15,) * 3; chaves(v, 'rotation_euler', [(q, (0, plano.cama_F(q), 0)) for q in range(q0 - 2, q1 + 3)]); [esfera('po', .05, (x, y, .05), mat('meia', '#E8743A', rug=.95), None, 12) for x, y in ((-.7, .5), (-.45, .8))]
def G1():
    q0, q1 = Q_('G1'); oficina(q0, q1); prensa((.55, 1.0, 0), 1., plano.giro_G, q0, q1); monte_m((-.65, .35, .0), 40, .34, .22); N.caixote((-1.5, .55, 0), (.8, .6, .5), .2); pilha((-1.5, .5, .5), 8, .13, 4); pilha((-1.22, .55, .5), 4, .13, 5)
def G2():
    oficina(*Q_('G2')); bancada(BAN['z'] - .03, pano=False); suporte((BAN['x'], BAN['y'], BAN['z']), BAN['s']); moeda((BAN['x'], BAN['y'], ZC), (0, 0, 0), BAN['s'], linhas=True); pilha((-.75, .1, .86), 7, .10, 2); pilha((-.52, .16, .86), 4, .10, 3); prensa((-1.9, 2.0, 0), 1.)
def H1():
    barbearia(*Q_('H1'), cadeira_=False); cadeira_b((-1.7, 1.4, 0), .5); bancada(.86, .2, 1.9, .5, 1.25); [pilha((-.5 + i * .28, 1.25, .90), 3 + (i * 4) % 6, .11, i) for i in range(6)]
def J1():
    oficina(*Q_('J1')); bancada(BAN['z'] - .03, pano=False); v, S_ = moeda((BAN['x'], BAN['y'], ZC), (0, 0, 0), BAN['s'], linhas=True); suporte((BAN['x'], BAN['y'], BAN['z']), BAN['s']).scale = (1, 1, .55); q0, q1 = Q_('J1'); chaves(v, 'rotation_euler', [(q, (0, 0, plano.gira_J(q))) for q in range(q0 - 2, q1 + 3)]); luz((1.4, -1.2, 1.9), 26, '#FFFFFF', .2)
def J2():
    q0, q1 = Q_('J2'); oficina(q0, q1); bancada(BAN['z'] - .03, pano=False); suporte((BAN['x'], BAN['y'], BAN['z']), BAN['s']).scale = (1, 1, .55); v, S_ = moeda((BAN['x'], BAN['y'], ZC), (0, 0, plano.GIRO_J2), BAN['s'], linhas=True); corta(S_, plano.SEG_J, q0, q1, math.radians(-62)); luz((1.6, -1.0, 1.7), 30, '#FFFFFF', .2); aparas((.62, -.1, .87), 14, .14, .03, 3, .9)
def _cafe(c): q0, q1 = Q_(c); mesa_cafe(q0, q1); v, S_ = moeda((CAFE['x'], CAFE['y'], CAFE['z'] + CAFE['s']), (0, 0, 0), CAFE['s'], linhas=True, rosto='aguia', contas=False); caixa('guard', (.62, .44, .025), (CAFE['x'], .02, .872), mat('guard', '#FFFFFF', rug=.95), (0, 0, .12), bis=.004); return q0, q1
def K1(): _cafe('K1')
def L1():
    q0, q1 = _cafe('L1'); z = CAFE['z'] + 2 * CAFE['s']; v = vazio('sir', (CAFE['x'], CAFE['y'], z)); cil('b', .085, .05, (0, 0, .02), JO.PRETO(), n=24, pai=v); torno('s', [(.075, .04), (.08, .10), (.065, .17), (.03, .205), (.001, .21)], (0, 0, 0), mat('sirene', '#FF3A2A', emi=2.0, rug=.2), n=26, pai=v); chaves(v, 'scale', [(q, (max(.001, quica(q - 1487, .9, .5, .2) if q >= 1487 else 0),) * 3) for q in range(q0 - 2, q1 + 3)])
    L = luz((CAFE['x'], CAFE['y'] - .25, z + .25), 0, '#FF2A1A', .1).data
    for q in range(q0 - 2, q1 + 3): L.energy = 22 * max(0, math.sin((q - 1489) * .45)) if q >= 1489 else 0; L.keyframe_insert('energy', frame=q)
def K2():
    q0, q1 = Q_('K2'); cofre(q0, q1, 1415); moeda((0, .6, .98 + .34), (0, 0, 0), .34, linhas=True, rosto='aguia', contas=False)
def M1():
    q0, q1 = Q_('M1'); oficina(q0, q1); cadinho((0, .55, 0), 1.15); v = privada((0, 0, 0), 0., 1.05, claro=True); chaves(v, 'location', [(q, (.02 * math.sin(q * .16), .50, plano.privada_M(q) - .2)) for q in range(q0 - 2, q1 + 3)]); chaves(v, 'rotation_euler', [(q, (0, .05 * math.sin(q * .16), .55 + .1 * math.sin(q * .07))) for q in range(q0 - 2, q1 + 3)]); m = JO.ACO()
    e = vazio('cor', (0, .72, 0)); JO.corrente([(0, 0, 0), (0, 0, 4.2)], (0, 0, 2.08), e, m, .05, .013); chaves(e, 'location', [(q, (.02 * math.sin(q * .16), .72, plano.privada_M(q) - .2)) for q in range(q0 - 2, q1 + 3)]); monte_m((1.55, .3, 0), 60, .5, .3, .12); monte_m((-1.6, .1, 0), 40, .4, .25, .12)
def M2(): oficina(*Q_('M2')); monte_m((-.8, .9, 0), 130, .8, .75, .12); monte_m((1.0, 1.1, 0), 130, .8, .85, .12, 5)
