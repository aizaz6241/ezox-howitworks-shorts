# cena2d.py : the man who swallowed his pen cap, one function per scene
from caneta2d import *
import plano, os
from carro2d import lugar
sopro, lisa = plano.sopro, plano.lisa
HX_, HY_ = cad(2, 0)
def som_a(q, a=0): return sopro(q)
BIC = dict(o='anel', b='bico', s=(-.05, -14), pu=.022)
CALA = dict(o='anel', b='linha', s=(-.035, -20), pu=.020)
def heroi(K, caras, q0, q1, rx=None, ry=.42, boch=None, can=None, frente=None, nome='alun', **k):
    return aluno(nome, 2, 0, K, caras, q0, q1, sem=2, frente=junta(can, rx and peito_rx(rx, r=.30, ar=sopro, y=ry), topete(), boch and bochecha(boch), frente), **k)
def classe(q0, q1, linhas=(1, 2, 3), cols=range(5), seed=3, caras=('neutro', 'foco', 'neutro', 'cansado'), viram=None, olha=None, pula=(), depois='confuso', cedo=0):
    """the other pupils: writing, until frame viram, then they look at a point"""
    g = random.Random(seed); T = []
    for j in linhas:
        for i in cols:
            if (i, j) in pula: continue
            n = TURMA_[(j * 5 + i + seed * 0) % len(TURMA_)]; K = {q0: dict(r=g.uniform(-6, 6), cab=g.uniform(-9, 9), s=.0)}; C = [(q0, g.choice(caras))]; o = [(q0, (mesa(i, j)[0], mesa(i, j)[1] - .1, ZM))]
            if viram: a = viram + g.randint(0, 9); C.append((a, g.choice((depois, 'duvida', depois)))); o.append((a, olha)); K[a] = dict(cab=g.uniform(-6, 6), ag=.0)
            else: escreve(K, q0 + 4 + (i * 3 + j) % 9, q1, passo=9)
            T.append(aluno(n, i, j, K, C, q0, q1, U=.54, sem=j * 7 + i * 3, olhar=o, treme=0.))
    return T
# ---------------------------------------------------------------- A1: the first picture, and the last one
MA = (HX_, HY_ - .12, 1.36)
@uma
def _A1():
    h = heroi({-30: dict(E=(.62, .34, -.10), D=(.60, .34, -.02), r=-5, inc=-2, cab=5), 14: dict(cab=-5, inc=2), 33: dict(D=(.66, .34, .16), ramp=5), 60: dict(D=(.58, .36, -.06)), 74: dict(cab=4), 80: dict(E=(.30, .56, -.30)), 96: dict(ag=.10, inc=5, cab=-7, E=(.66, .34, .10), ramp=3), 110: dict(ag=0, inc=0, cab=3), 138: dict(ag=.12, inc=-5, cab=8, ramp=3), 153: dict(ag=0, inc=0)},
              [(-30, CALA), (28, 'medo'), (58, CALA), (95, BIC), (110, 'susto'), (126, CALA), (137, BIC), (155, 'medo')], -30, 164, rx=lambda q: 1., ry=.335, boch=lambda q: .55 * (1 - min(1, sopro(q) * 2)), can=caneta_m('D', lambda q: 24 + 6 * math.sin(q * .2)), olhar=[(-30, None), (30, lambda q: (.22, -1.3, 1.15)), (58, None), (112, (-1.4, 1.9, 1.3)), (136, None)])
    return [h] + classe(-30, 164, viram=100, olha=MA)
def A1(Q, q):
    T = _A1(); ordena(Q, q, T[1:]); T[0].desenha(Q, q); ondas_b(Q, q, T[0], sopro(q) * 1.3)
# ---------------------------------------------------------------- B1: the quietest room in town
@uma
def _B1():
    h = heroi(escreve({146: dict(r=0, inc=4, cab=-3), 232: dict(inc=0, cab=6), 262: dict(ag=.10, cab=-4)}, 150, 226), [(146, CALA), (232, 'medo'), (262, 'susto')], 146, 288, boch=lambda q: .5, can=caneta_m('D', 24), olhar=[(146, (0, .2, .8)), (232, (.95, .3, 1.5))])
    p = AtorC('profa', [(146, (.84, 6.2)), (228, (.86, .62), 'freio')], {146: dict(E=(.36, -.30, -.70), D=(.36, -.30, -.70), r=0), 226: dict(r=-52, fr=10, ramp=9), 230: dict(D=(.04, .52, .10), ramp=6), 250: dict(D=(.62, -.62, .40), E=(.40, .30, -.40), inc=4, cab=6, ramp=6), 262: dict(D=(.74, -.70, .52), ramp=4), 270: dict(D=(.60, -.62, .42), ramp=4)}, [(146, 'neutro'), (200, 'duvida'), (228, 'foco'), (250, 'bravo')], 146, 288, U=.60, sem=5, sombra=.4, frente=oculos_v(), olhar=[(146, None), (214, (0, .5, 1.35))])
    return [h, p] + classe(146, 288)
def B1(Q, q): ordena(Q, q, _B1())
# ---------------------------------------------------------------- C1: he holds his breath until he turns purple, then he has to breathe
SOLTA = 424
def roxo_(q): return lisa((q - 306) / 82.) * (1.04 if q < SOLTA else 0) if q < SOLTA else max(0., 1 - (q - SOLTA) / 14.)
def incha(q): return lisa((q - 292) / 10.) * (.55 + .45 * lisa((q - 320) / 70.)) * (1 - lisa((q - SOLTA) / 2.))
@uma
def _C1():
    K = escreve({270: dict(r=0, inc=0), 291: dict(ag=-.06, inc=-4, ramp=6), 300: dict(ag=.05, inc=4)}, 316, 396); K[396] = dict(D=(.62, .40, -.10), E=(.62, .40, -.10), inc=-3, ramp=5); K[410] = dict(ag=.16, cab=5); K[SOLTA] = dict(E=(.80, .30, .30), D=(.80, .30, .30), ag=-.08, fr=12, cab=0, ramp=3); K[438] = dict(ag=.05)
    h = heroi(K, [(270, 'medo'), (291, dict(o='fecho', b='linha', s=(-.02, 6))), (302, 'foco'), (344, CALA), (380, dict(o='anel', b='linha', s=(-.06, -22), pu=.016)), (SOLTA, dict(o='xis', b='bico', s=(-.03, 12))), (442, 'susto')], 270, 449, roxo=roxo_, boch=incha, can=caneta_m('D', 24, lambda q: q < SOLTA), treme=.35, olhar=[(270, None), (306, (0, .1, .75)), (372, None)])
    return [h] + classe(270, 449, viram=SOLTA + 1, olha=MA, depois='susto')
def papeis(Q, q, q0, n=8, seed=2):
    """exam papers blown at the lens"""
    t = q - q0
    if t < 0: return
    r = random.Random(seed)
    for i in range(n):
        a = r.uniform(.05, .70) if i % 2 else r.uniform(2.44, 3.09); v = r.uniform(.07, .12); P = (HX_ + math.cos(a) * v * t, HY_ - .3 - v * .9 * t, .85 + math.sin(a) * v * t * .8 - .0012 * t * t); g = r.uniform(0, 360) + t * r.uniform(-16, 16); sprite(Q, q, P, .30, lambda c: (c.save(), c.rotate(g), c.scale(1, .55 + .45 * abs(math.cos(t * .22 + i))), c.drawRect(skia.Rect.MakeLTRB(-.40, -.55, .40, .55), S(.07)), c.drawRect(skia.Rect.MakeLTRB(-.40, -.55, .40, .55), F('#FFFFFF')), [c.drawLine(-.28, y, .28, y, S(.03, '#A8B0C4')) for y in np.arange(-.4, .45, .14)], c.restore()), (-.8, .8, -.8, .8), sombra=0)
def C1(Q, q):
    T = _C1(); ordena(Q, q, T[1:]); T[0].desenha(Q, q); 
    if q >= 372 and q < SOLTA: gotas(Q, q, T[0], 372)
    rajada(Q, q, T[0], SOLTA, 17); ondas_b(Q, q, T[0], sopro(q)); papeis(Q, q, SOLTA); grito_t(Q, q, (0, .5, 1.93), SOLTA + 1, 449, 'FWEEEET!', 150, '#FFE04A')
def gotas(Q, q, s, q0):
    r = random.Random(5); L = []
    for j in range(6): t = ((q - q0 + j * 5) % 20) / 20.; sg = -1 if j % 2 else 1; p = na_cabeca(s, sg * (.50 + .40 * t), -.25 + .10 * (j // 2) - .35 * t + .8 * t * t); L.append((p, sg * 38, 1 - t ** 3))
    Q.pinta(lambda c: [(c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(a), gota(c, 0, 0, s.m.D * .95, al), c.restore()) for p, a, al in L])
# ---------------------------------------------------------------- E1: she yells at an innocent bird
PB = (-5.02, -3.02, 1.085)
@uma
def _E1():
    K = {431: dict(E=(.42, .3, -.7), D=(.42, .3, -.7)), 472: dict(E=(.52, .40, -.42), D=(.58, .56, .12), fr=16, ramp=6)}
    for i, a in enumerate(range(490, 530, 6)): K[a] = dict(D=(.50, .62, .20) if i % 2 else (.62, .50, -.02), ramp=3, cab=(5 if i % 2 else -5), fr=(22 if i % 2 else 14))
    return AtorC('profa', [(431, (-2.5, .35)), (474, (-4.12, -1.98), 'freio')], K, [(431, 'bravo'), (470, 'foco'), (489, dict(c='furia', b='grito'))], 431, 538, U=.60, sem=5, sombra=.4, frente=oculos_v(), olhar=[(431, PB), (440, PB)], treme=.2)
def E1(Q, q):
    u = max(0, 1 - abs(q - 499) / 14.) if q > 490 else 0; pu = .10 * math.sin(math.pi * min(1, max(0, (q - 490) / 10.))) if q >= 490 else 0; sprite(Q, q, (PB[0], PB[1], PB[2] + pu), .50, lambda c: passaro(c, q, susto=1. if q > 491 else 0., g=((-.9, -.2) if q > 470 else (.4, .2)), lado=-1), (-.9, .9, -1.4, .2), sombra=.25)
    s = _E1(); s.desenha(Q, q)
    if q >= 490: ondas(Q, q, tuple(np.array([-4.30, -2.35, 1.50])), .8, 180 - 8, .42, '#FFFFFF')
    for i, a in enumerate((494, 503, 512)):
        t = q - a
        if 0 <= t < 26: sprite(Q, q, (PB[0] + .02 * i + .008 * t, PB[1] - .15 + .1 * i + .010 * t * (-1) ** i, PB[2] + .50 + .012 * t - .0009 * t * t), .16, lambda c: (c.save(), c.rotate(t * 9 + i * 70), c.drawPath(cur([(-.5, 0), (0, -.22), (.5, 0), (0, .22)], True, .8), S(.14)), c.drawPath(cur([(-.5, 0), (0, -.22), (.5, 0), (0, .22)], True, .8), F('#7AC8FF')), c.restore()), (-.8, .8, -.8, .8), sombra=0)
# ---------------------------------------------------------------- F1: the soccer game stops
REF = (.30, -.75)
def apito_m(lado='D', quando=lambda q: True):
    """referee's whistle in the hand, on a string round the neck"""
    def f(c, s, q):
        x, y = mao_de(s, lado) if quando(q) else (float((s.N - s.Hc)[0]), float((s.N - s.Hc)[1]) + .42); N = s.N - s.Hc; [(c.drawPath(cur([(float(N[0]) + sg * .15, float(N[1]) - .02), ((float(N[0]) + sg * .15 + x) / 2, (float(N[1]) + y) / 2 + .10), (x, y - .06)]), S(.034)), c.drawPath(cur([(float(N[0]) + sg * .15, float(N[1]) - .02), ((float(N[0]) + sg * .15 + x) / 2, (float(N[1]) + y) / 2 + .10), (x, y - .06)]), S(.016, '#FFE07A'))) for sg in (-1, 1)]; c.save(); c.translate(x, y - .12); g = cur([(-.20, -.07), (.02, -.09), (.13, -.03), (.12, .10), (.0, .14), (-.08, .05), (-.20, .03)], True, .7); c.drawPath(g, S(.055)); c.drawPath(g, F('#E8322E', 1, gl((0, -.1), (0, .14), ['#FF8A7A', '#E8322E', '#A81E22'], None))); c.drawPath(el(.03, .02, .035, .035), F('#3A1014')); c.restore()
    return f
@uma
def _F1():
    v = 556; corre = lambda a, b: [(500, a), (v, b, 'freio')]
    ref = AtorC('juizf', [(490, (2.9, .4)), (v + 2, REF, 'freio')], {500: dict(E=(.42, .3, -.55), D=(.42, .3, -.55)), v + 4: dict(r=-6, D=(.34, .55, -.18), E=(.46, .3, -.6), ramp=6), 590: dict(cab=8), 604: dict(D=(.72, .36, -.12), E=(.72, .36, -.12), cab=-6, ag=.06, ramp=5), 622: dict(cab=7), 632: dict(cab=-5)}, [(500, 'foco'), (v, 'susto'), (v + 8, 'confuso'), (604, 'medo')], 500, 652, U=.62, sem=4, frente=apito_m('D', lambda q: v + 6 < q < 606), olhar=[(500, None), (v + 6, lambda q: (REF[0] - .2, REF[1] - .4, 1.0)), (596, None), (612, (-1.6, 1.4, 1.4)), (628, (1.9, 2.2, 1.4))])
    L = [('jog0', (-3.4, .2), (-1.35, .9)), ('jog1', (3.9, 1.0), (1.75, 1.6)), ('jog2', (-1.2, 5.0), (-.35, 2.8)), ('jog3', (-4.4, 3.8), (-2.35, 3.2)), ('jog4', (3.2, 6.0), (2.6, 4.4)), ('jog5', (.2, 8.2), (1.05, 6.0)), ('verm', (-.6, 10.6), (-.4, 10.4))]; T = [ref]
    for i, (n, a, b) in enumerate(L): T.append(AtorC(n, corre(a, b), {500: {}, v + 8 + i * 2: dict(D=(.70, .40, -.10), E=(.42, .2, -.8), ramp=6), 612 + i * 3: dict(D=(.42, .2, -.8), cab=6)}, [(500, ('grita', 'foco', 'foco', 'grita', 'foco', 'neutro', 'neutro')[i]), (v + i, 'confuso'), (600 + i * 4, ('bravo', 'duvida', 'confuso')[i % 3])], 500, 652, U=.60, sem=i * 3 + 1, olhar=[(500, None), (v + 4 + i, (*REF, 1.45))]))
    return T
def bola_F(q): t = q - 536; x = -2.3 + .070 * t if t < 60 else -2.3 + 4.2 + .070 * 26 * (1 - math.exp(-(t - 60) / 26.)); return (x, 1.1 - .010 * t, .17), t
def F1(Q, q):
    P, t = bola_F(q); ordena(Q, q, _F1() + [(P, lambda: sprite(Q, q, P, .17, lambda c: bola(c, 1., t * 13), (-1.4, 1.4, -1.4, 1.4), sombra=.5, chao=0.))]); ondas(Q, q, (ABF[0], ESC_Y - 1.4, ABF[1]), max(sopro(q), .9 * (560 <= q < 600)), -70, 3.0, n=4)
# ---------------------------------------------------------------- G1: the taxi stops
@uma
def _G1():
    b = lugar(plano.taxi_G, .02, -.16, .20); return AtorC('corr', [(634, (0, 0, 0))], {634: dict(E=(.36, .55, -.20), D=(.36, .55, -.20), r=70, ag=.52, fr=-8), 674: dict(fr=16, ramp=4), 684: dict(fr=-4, r=26), 692: dict(D=(.62, .40, .10), E=(.40, .4, -.4), r=2, inc=5, ramp=6), 702: dict(cab=-8)}, [(634, 'foco'), (668, 'susto'), (686, 'duvida'), (700, 'sorri')], 634, 717, U=.50, pes='sentado', sombra=0, anda=False, base=b, extra=dict(pernas=[]), sem=4, olhar=[(634, (3., -.4, .9)), (684, (-1.2, -3., 2.4)), (700, (.2, -3., 1.2))])
def G1(Q, q):
    _G1().desenha(Q, q, frente=.05); ondas(Q, q, (ABF[0], ESC_Y - 1.4, ABF[1]), max(sopro(q), .8 * (643 <= q < 690)), -60, 2.6, n=4)
    for i, x in enumerate((-1.22, 1.20)): poeira(Q, q, lambda a, x=x: (plano.taxi_G(a)[0][0] + x - .3, TY - .95, .10), .40, 656, 12, vida=26, cor=('#D8D4DC', '#ECE8EE', '#FFFFFF'), vx=-.4, vz=.5, seed=i, cont=(652, 677))
TY = plano.TY
# ---------------------------------------------------------------- H1: and in walks a dog
def cao_H(q): return 12.6 - 8.8 * min(1, max(0, (q - 740) / 60.))
@uma
def _H1(): return classe(699, 802, linhas=(1, 2, 3, 4), pula=((2, 1), (2, 2), (3, 1), (3, 2)), viram=728, olha=(PX, 10.5, .9), depois='uau')
def H1(Q, q):
    y = cao_H(q); L = list(_H1())
    if q >= 742: L.append(((PX, y, 0), lambda: cao(Q, q, (PX, y, 0), 0, 'vem', .62, g=(0, .1), lingua=min(1, max(0, (q - 770) / 8.)), vel=1.1)))
    if q >= 720: a = plano.porta(q); feixe_porta(Q, q, a)
    ordena(Q, q, L)
def feixe_porta(Q, q, a):
    """light of the corridor that falls into the hall"""
    P_ = [(PX + PW / 2 - .02, Y1 - .1, .012), (PX + PW / 2 - .95 * a, Y1 - .1, .012), (PX + PW / 2 - 2.2 * a, Y1 - 4.6, .012), (PX + PW / 2 + .5 * a, Y1 - 4.6, .012)]; R = [proj(q, p) for p in P_]; g = pol([tuple(map(float, r[0])) for r in R]); A, B_ = R[0][0], R[2][0]; camada_z(Q, q, lambda c: c.drawPath(g, F('#FFF0C0', 1, gl(tuple(map(float, A)), tuple(map(float, B_)), [('#FFF0C0', .55), ('#FFF0C0', 0.)], None))), float(R[2][1]), .3)
from carro2d import camada_z
# ---------------------------------------------------------------- I1: the more he whistles, the more dogs show up
@uma
def _I1():
    K = {784: dict(r=-26, D=(.40, .4, -.4), E=(.66, .56, -.10))}
    for i, a in enumerate(range(796, 850, 8)): K[a] = dict(E=(.86, .44, -.28) if i % 2 else (.52, .66, .06), ramp=4, inc=(-5 if i % 2 else 2))
    K[852] = dict(r=20, E=(.42, .5, -.40), ramp=6)
    for i, a in enumerate(range(860, 902, 8)): K[a] = dict(D=(.88, .42, -.24) if i % 2 else (.52, .66, .08), ramp=4)
    K[904] = dict(r=0, E=(.72, .42, .10), D=(.72, .42, .10), ag=-.05, cab=0, ramp=5); K[916] = dict(cab=8); K[926] = dict(cab=-8)
    return [heroi(K, [(784, 'susto'), (812, 'medo'), (826, BIC), (836, 'medo'), (861, BIC), (874, 'susto'), (884, BIC), (895, 'medo'), (906, BIC), (918, 'susto'), (928, BIC)], 784, 937, boch=lambda q: .7 * min(1, sopro(q) * 1.6), treme=.3, olhar=[(784, (-1.05, -.4, .7)), (850, (1.0, -.3, .7)), (890, (.2, -.8, .5)), (908, None)])] + classe(784, 937, linhas=(1, 2, 3), viram=786, olha=(0, -.2, .9), depois='uau', pula=((3, 1), (3, 2), (3, 3)))
def vai(q, a, b, P0, P1): u = lisa((q - a) / (b - a)); return tuple(np.array(P0, float) * (1 - u) + np.array(P1, float) * u)
def chega(Q, q, i, a, b, P0, P1, U=.52, lado=0, **k):
    """dog i comes from P0 to P1 between frames a and b, then sits and looks"""
    P = vai(q, a, b, P0, P1)
    if q < a: return None
    if q >= b: return (P1, lambda: cao(Q, q, P1, i, 'senta', U, ang=tomba_c(q, i), lingua=.9 * (i % 2 == 0), g=(np.sign(-P1[0]) * .7, -.5), achata=(1 + .10 * math.exp(-(q - b) / 3.), 1 - .14 * math.exp(-(q - b) / 3.) * math.cos((q - b) * .7)), **k))
    return (P, lambda: cao(Q, q, P, i, 'lado' if lado else 'vem', U, lado=lado or 1, vel=1.5, **({} if lado else dict(g=(0, .1)))))
def tomba_c(q, i):
    """all heads tip to the other side at every whistle"""
    n = sum(1 for a, _, _ in plano.APITO if a + 3 + i % 4 <= q); a = max([x[0] + 3 + i % 4 for x in plano.APITO if x[0] + 3 + i % 4 <= q] or [0]); t = lisa((q - a) / 6.); s = 1 if (n + i // 6) % 2 else -1; return 13 * s * (2 * t - 1)
I_CAES = ((0, 700, 760, (-1.1, 3., 0), (-1.08, -.50, 0), 0), (1, 806, 838, (PX, 6.0, 0), (1.02, -.42, 0), 0), (4, 858, 884, (-4.6, .95, 0), (-.86, .38, 0), 1), (2, 868, 896, (4.8, 1.0, 0), (.86, .40, 0), -1), (8, 884, 903, (-2.3, .0, .2), (-.36, -.02, .72), 1), (6, 896, 920, (PX, 7.0, 0), (.80, .98, 0), 0), (9, 902, 930, (3.4, -.9, 0), (.45, -.62, 0), -1), (10, 908, 936, (-4.6, 1.6, 0), (-.82, 1.05, 0), 1))
def I1(Q, q):
    L = _I1(); X = [chega(Q, q, *d[:5], lado=d[5]) for d in I_CAES]; ordena(Q, q, list(L) + [x for x in X if x]); ondas_b(Q, q, L[0], sopro(q) * 1.4)
# ---------------------------------------------------------------- J1: eleven of them, waiting for question one
FILAS = plano.FILAS
@uma
def _J1():
    h = heroi({919: dict(r=0, D=(.42, .45, -.40)), 950: dict(ag=.10), 972: dict(ag=.16, cab=6), 1040: dict(cab=-6)}, [(919, 'medo')], 919, 1104, treme=.3)
    p = AtorC('profa', [(919, (3.1, -5.1)), (1022, (3.1, -5.1)), (1050, (1.15, -5.15), 'freio')], {919: dict(E=(.50, .10, -.62), D=(.50, .10, -.62), r=180), 1052: dict(E=(.52, .05, -.66), D=(.62, .58, .02), r=176, fr=6, ramp=5), 1064: dict(D=(.76, .46, -.16), cab=5), 1074: dict(D=(.42, .62, .02), cab=-5), 1084: dict(D=(.72, .46, -.10), cab=4)}, [(919, 'bravo'), (1053, dict(c='furia', b='falo'))], 919, 1104, U=.62, sem=5, sombra=.4, frente=oculos_v(), fala=(1054, 1093), olhar=[(919, (0, -2.8, .5)), (1056, (.2, .5, 1.4))])
    return h, p
def quadro_txt(Q, q, txt, P, tam=.34, cor='#F2F6EE'): parede(Q, q, P, 1., lambda c: (c.save(), c.scale(.001, .001), letra(c, txt, 0, 0, tam * 1000, cor, esp=0), c.restore()), (-2.4, 2.4, -.5, .5), dirx=(-1, 0, 0), vol=False, frente=.2)
def J1(Q, q):
    h, p = _J1(); quadro_txt(Q, q, 'FINAL EXAM', (.0, Y0 + .10, 2.30), .42); quadro_txt(Q, q, '1 HOUR', (.0, Y0 + .10, 1.72), .26, '#FFE07A'); L = [p]
    for n, (x, y) in enumerate(FILAS): L.append(((x, y, 0), lambda n=n, x=x, y=y: cao(Q, q, (x, y, 0), n, 'senta', .64, ang=tomba_c(q, n), lapis=n in (1, 5, 8, 9), lingua=.9 * (n in (0, 3, 6, 10)), g=((-.3 if q > 1060 and x < 1 else 0), -.5), rabo=.5)))
    ordena(Q, q, L); h.desenha(Q, q); ondas_b(Q, q, h, sopro(q) * 1.2)
# ---------------------------------------------------------------- L1: he opens his mouth to explain
@uma
def _L1():
    h = heroi({1086: dict(r=0, D=(.42, .5, -.40), E=(.42, .5, -.40)), 1100: dict(D=(.70, .5, -.02), cab=4, ramp=5), 1112: dict(D=(.58, .56, .06), E=(.64, .5, -.05), cab=-4), 1126: dict(E=(.78, .36, .05), D=(.78, .36, .05), fr=8, ag=-.04, ramp=3), 1150: dict(E=(.80, .3, .30), D=(.80, .3, .30), fr=-8, ramp=4), 1172: dict(E=(.90, .2, .75), D=(.90, .2, .75), ag=.35, inc=6, ramp=4)}, [(1086, 'medo'), (1099, 'sorri'), (1112, dict(o='ponto', b='aberta', s=(-.03, -6))), (1126, BIC), (1152, 'susto'), (1168, 'grita')], 1086, 1195, boch=lambda q: .9 * (1126 <= q < 1152), treme=.2)
    return [h] + classe(1086, 1195, linhas=(1, 2, 3), viram=1088, olha=MA, depois='susto', pula=((3, 1), (3, 2)))
SALTO = [(i, 1157 + k * 2.6, s, z, x) for k, (i, s, z, x) in enumerate(((0, 1, 1.05, -.30), (2, -1, 1.02, .32), (4, 1, .74, -.62), (6, -1, .72, .62), (1, 1, 1.42, -.12), (3, -1, .76, .05), (9, 1, 1.20, -.62), (10, -1, 1.25, .60), (5, 1, 1.62, .30)))]
def L1(Q, q):
    T = _L1(); ordena(Q, q, T[1:]); T[0].desenha(Q, q); ondas_b(Q, q, T[0], sopro(q) * 1.1, tam=.68); rajada(Q, q, T[0], 1126, 14, 16, 4); F_ = []
    for n, (i, a, s, z, x) in enumerate(SALTO):
        t = (q - a) / 13.; y = .16 - .02 * n
        if t < 0: X, u = -s * 1.45 - s * .28 * (n % 3), 0; F_.append((y - .5 - .12 * (n % 3), lambda X=X, i=i, y=y, n=n: cao(Q, q, (X, y - .5 - .12 * (n % 3), 0), i, 'senta', .54, ang=tomba_c(q, i), g=(-np.sign(X) * .8, -.5)))) if abs(X) < 2.4 and n < 6 else None
        elif t < 1: X = -s * 1.75 * (1 - t) + x * t; Z = z * t + 1.15 * 4 * t * (1 - t) * .55; F_.append((y - .1 * n * .02, lambda X=X, Z=Z, i=i, s=s, y=y, t=t: cao(Q, q, (X, y, 0), i, 'lado', .54, lado=s, pulo=1., boca_=1., alt=Z, ang=-22 + 40 * t, sombra=.2)))
        else: k = math.exp(-(q - a - 13) / 4.) * math.cos((q - a - 13) * .6); F_.append((y, lambda i=i, x=x, z=z, y=y, k=k, n=n: sprite(Q, q, (x, y, z), .54 * CAES[i].get('esc', 1.), lambda c: (c.save(), c.scale(1.15 + .12 * k, 1.15 - .14 * k), cara_cao(c, CAES[i], q, 14 * math.sin(q * .5 + n), g=(0, .2), olho_='feliz', lingua=1.), c.restore()), (-.9, .9, -1.2, .9), sombra=0)))
    [f() for _, f in sorted(F_, key=lambda v: -v[0])]
    if q >= 1168: poeira(Q, q, (0, -.35, .45), .75, 1168, 14, vida=26, cor=('#C8A070', '#DDBB8C', '#F0DAB4'), vz=.5, seed=3, cont=(1168, 1186), alfa=.30)
# ---------------------------------------------------------------- hospital
PZ = .23
def paciente(K, caras, q0, q1, rx=None, frente=None, ry=.42, **k):
    k.setdefault('U', .58); K = {a: dict(d) for a, d in K.items()}; K[min(K)].setdefault('fr', -16); return aluno('pijh', 0, 0, K, caras, q0, q1, z=PZ, pos=(CAM[0], CAM[1]), sem=2, extra=dict(pernas=[]), frente=junta(rx and peito_rx(rx, r=.30, ar=sopro, y=ry), topete(), frente), **k)
def medico(P, K, caras, q0, q1, frente=None, **k): return AtorC('dout', P, K, caras, q0, q1, U=.60, sem=7, sombra=.35, frente=junta(espelho_m, frente), **k)
BOCA_P = lambda s: na_cabeca(s, (s.p.vira or 0) * 1.12, .22)
def fio2(Q, A, B_, cai=.16, w=11, cor='#4A5266', k=300.):
    """black tube between two screen points"""
    A, B_ = np.array(A, float), np.array(B_, float); M_ = (A + B_) / 2 + [0, cai * k]; g = cur([tuple(map(float, x)) for x in (A, (A + M_) / 2 + [0, cai * k * .22], M_, (B_ + M_) / 2 + [0, cai * k * .22], B_)]); Q.pinta(lambda c: (c.drawPath(g, S(w + 9)), c.drawPath(g, S(w, cor)), c.drawPath(g, S(w * .25, '#B8C4D8'))))
@uma
def _M1():
    h = paciente({1177: dict(E=(.36, .50, -.55), D=(.36, .50, -.55), r=0), 1206: dict(ag=.08, cab=-4), 1240: dict(cab=4), 1266: dict(cab=-3, r=-10)}, [(1177, 'medo'), (1203, dict(o='anel', b='o', s=(-.05, -16), pu=.022)), (1262, dict(o='anel', b='o', s=(-.06, -8), pu=.030))], 1177, 1313, olhar=[(1177, (.9, 1.0, 1.4)), (1250, tela(0, 0))])
    d = medico([(1177, (1.02, 1.05))], {1177: dict(E=(.36, .60, -.10), D=(.42, .52, -.36), r=-62), 1212: dict(E=(.42, .66, .02), fr=6), 1230: dict(E=(.36, .60, -.10)), 1252: dict(r=-40, cab=5)}, [(1177, 'foco'), (1250, 'uau'), (1268, 'esperto')], 1177, 1313, olhar=[(1177, (0, 1.5, 1.4)), (1248, tela(0, 0))])
    return h, d
def M1(Q, q):
    h, d = _M1(); na_tela(Q, q, lambda c: visao(c, q)); h.desenha(Q, q); d.desenha(Q, q)
    if q >= 1200: m = d.m.p0 + d.m.M @ (d.Hc + d.J['E']); fio2(Q, m, BOCA_P(h), .10, 11 * d.m.D / 200); b = BOCA_P(h); 
    cao(Q, q, (.74, -.42, 0), 0, 'senta', .50, ang=tomba_c(q, 0), g=(-.6, -.6), lingua=.8)
def visao(c, q):
    """what the tiny camera sees: rings that rush past, then the blue cap"""
    if q < 1212: c.drawRect(skia.Rect.MakeLTRB(-1, -1, 1, 1), F('#1A3A54')); [c.drawLine(-1, y, 1, y, S(.02, '#2E5A7A')) for y in np.arange(-.8, .8, .12)]; return
    v = min(q, 1266) * .085 + max(0, q - 1266) * .02; c.drawRect(skia.Rect.MakeLTRB(-1.1, -1.1, 1.1, 1.1), F('#8A2A48'))
    for i in range(9, -1, -1): u = ((i + v) % 10) / 10.; r = .10 + 1.5 * u ** 1.9; X = .10 * (1 - u); e = el(X, 0, r, r * .92); j = int((i + v) // 1) % 2; c.drawPath(e, F('#FF9A9E' if (i % 2) else '#E8687E')) if False else None
    R_ = sorted([((i + v) % 10) / 10. for i in range(10)], reverse=True)
    for n, u in enumerate(R_): r = .08 + 1.55 * u ** 1.8; k = int(round((u * 10 - v))) % 2; e = el(.10 * (1 - u), 0, r, r * .94); c.drawPath(e, F('#FFA8A8' if k else '#EE7488')); c.drawPath(e, S(.03 + .05 * u, '#C84A66', .8))
    c.drawPath(el(.09, 0, .13, .12), F('#5A1430')); a = lisa((q - 1240) / 26.)
    if a > .02: r = .05 + .27 * a; e = el(.09, .0, r, r); q_ = ret(.09 - r * .28, -r * 1.55, .09 + r * .28, -r * .6, r * .12); c.drawPath(q_, S(.05)); c.drawPath(q_, F(AZC[1])); c.drawPath(e, S(.06)); c.drawPath(e, F(AZC[1], 1, gr((.04, -.08), r * 1.6, list(AZC), None))); c.drawPath(el(.09, 0, r * .55, r * .55), S(.03, AZC[0])); c.drawPath(el(.09, 0, r * .28, r * .28), F('#0A1022'))
    c.drawPath(el(0, 0, 1.25, 1.0), S(.55, '#0E1A2A', .55))
# ---------------------------------------------------------------- M2: inside
FURO = (.10 * math.sin(2.6 * .55), 2.47, .02)
def M2(Q, q):
    r = random.Random(3); circulo(Q, q, FURO, .185, 1338, 1371, cor='#FFE04A', esp=15)
    if q >= 1346:      # air rushes out of the hole, past the lens
        L = []; al = lisa((q - 1346) / 6.)
        for j in range(26):
            per = 22 + j % 7; t = ((q + j * 7) % per) / per; a = r.uniform(0, 6.283); d = r.uniform(.03, .10); y = FURO[1] - 2.9 * t ** 1.3; k = 1 + 5.5 * t; A, z0, f = proj(q, (FURO[0] + math.cos(a) * d * k, y, FURO[2] + math.sin(a) * d * k)); B_, z1, _ = proj(q, (FURO[0] + math.cos(a) * d * k * .86, min(y + .22, 2.5), FURO[2] + math.sin(a) * d * k * .86))
            if z0 > .16: L.append((A, B_, min(16., f / z0 * .010), al * min(1, t * 6, (1 - t) * 3)))
        Q.pinta(lambda c: [(c.drawLine(*map(float, a), *map(float, b), S(w * 1.7, '#5A1E3E', .35 * k)), c.drawLine(*map(float, a), *map(float, b), S(w, '#FFFFFF', .95 * k))) for a, b, w, k in L])
    ondas(Q, q, FURO, sopro(q) * 1.6, -35, .34); ondas(Q, q, FURO, sopro(q) * 1.6, 215, .34)
# ---------------------------------------------------------------- N1: everybody chews on his pen
def mastiga(k=0, cor=AZC[1]):
    """pen across the mouth, bitten in the rhythm of the jaw"""
    def f(c, s, q):
        p = s.p
        if p.nuca or p.costas: return
        x = (p.vira or 0) * 1.12; b = abs(math.sin(q * .55 + k)); c.save(); c.rotate(p.ang or 0); c.translate(x, .215 + .02 * b); c.rotate(-12 + 7 * math.sin(q * .55 + k)); g = ret(-.62, -.045, .40, .045, .02); c.drawPath(g, S(.055)); c.drawPath(g, F('#F6FAFF')); c.drawLine(-.40, 0, .36, 0, S(.026, cor)); g = pol([(-.62, -.043), (-.62, .043), (-.74, .012), (-.74, -.012)]); c.drawPath(g, F('#E8B44A')); c.drawPath(g, S(.020)); g = ret(.18, -.062, .56, .062, .025); c.drawPath(g, S(.05)); c.drawPath(g, F(cor)); [c.drawLine(.27 + i * .08, -.05, .29 + i * .08, -.01, S(.018, '#1A2A5A')) for i in range(3)]; g = ret(-.105, -.055 - .02 * b, .105, .075 + .03 * b, .045); c.drawPath(g, S(.040)); c.drawPath(g, F('#FFFFFF')); [c.drawLine(u, -.06, u, .08 + .02 * b, S(.014)) for u in (-.05, 0, .05)]; c.drawLine(-.10, .012, .10, .012, S(.018)); c.restore()
    return f
@uma
def _N1():
    T = []
    for n, (nome, i, j, cr, c0) in enumerate((('vf1', 2, 0, '#E8322E', 'foco'), ('s_corr', 1, 1, '#2EA85A', 'cansado'), ('vm3', 2, 1, AZC[1], 'duvida'), ('pas3', 3, 1, '#8A5AE0', 'foco'), ('mae', 1, 0, AZC[1], 'duvida'), ('vizinho', 3, 0, '#2EA85A', 'cansado'))):
        K = {1352: dict(r=0, cab=0)}; [K.__setitem__(a, dict(cab=(7 if k % 2 else -7), ag=.02 * (k % 2), ramp=4)) for k, a in enumerate(range(1356 + n, 1434, 6))]; T.append(aluno(nome, i, j, K, [(1352, c0), (1398 + n * 3, 'neutro' if n % 2 else 'confuso')], 1352, 1435, sem=n * 5, frente=mastiga(n * 1.3, cr), olhar=[(1352, (mesa(i, j)[0], mesa(i, j)[1] - .4, .9)), (1398 + n * 2, None)]))
    return T
def N1(Q, q):
    L = list(_N1()) + classe(1352, 1435, linhas=(2, 3)); P = (.52, -.62, 0); L.append((P, lambda: cao(Q, q, P, 0, 'senta', .56, ang=9 * math.sin(q * .5), lapis=True, g=(-.4, -.4)))); ordena(Q, q, L)
# ---------------------------------------------------------------- P1: breathe through a straw
@uma
def _P1():
    fc = lambda c, s, q: s.p.nuca or (c.save(), c.rotate(s.p.ang or 0), canudo(c, ((s.p.vira or 0) * 1.1 + .02, .225), (-.86, .50 + .02 * math.sin(q * .4)), .085), c.drawPath(el((s.p.vira or 0) * 1.1 + .02, .225, .062, .058), S(.030)), c.restore())
    return AtorC('vm1', [(1417, (.86, .80))], {1417: dict(E=(.52, .50, .10), D=(.40, .3, -.55), r=-14), 1440: dict(ag=-.08, inc=-3, ramp=8), 1452: dict(ag=.10, inc=3, ramp=8), 1466: dict(ag=-.08, inc=-3, ramp=7), 1480: dict(ag=.12, cab=5, ramp=7)}, [(1417, 'esperto'), (1436, dict(o='anel', b='bico', s=(-.05, -12), pu=.022)), (1464, dict(o='anel', b='bico', s=(-.07, -20), pu=.017))], 1417, 1494, U=.62, sem=3, frente=fc, sombra=.3, treme=.15)
def P1(Q, q):
    s = _P1(); s.desenha(Q, q); r = random.Random(2); L = []; e = na_cabeca(s, -.86, .50); D_ = s.m.D
    for j in range(9): t = ((q * .9 + j * 6) % 18) / 18.; a = math.pi + r.uniform(-.75, .60); d = D_ * (.10 + .85 * (1 - t)); L.append((e + [math.cos(a) * d, -math.sin(a) * d], e + [math.cos(a) * (d + D_ * .16), -math.sin(a) * (d + D_ * .16)], min(1, t * 4, (1 - t) * 4)))
    if q >= 1436: Q.pinta(lambda c: [(c.drawLine(*map(float, a), *map(float, b), S(D_ * .055, '#1A5A7A', .35 * k)), c.drawLine(*map(float, a), *map(float, b), S(D_ * .032, '#FFFFFF', k))) for a, b, k in L])
# ---------------------------------------------------------------- Q1: to the doctor
@uma
def _Q1():
    m = AtorC('corr', [(1476, (0, 0, 0))], {1476: dict(E=(.36, .55, -.20), D=(.36, .55, -.20), r=72, ag=.52, fr=4), 1530: dict(cab=5), 1560: dict(cab=-4)}, [(1476, 'foco'), (1520, 'susto'), (1548, 'foco')], 1476, 1600, U=.50, pes='sentado', sombra=0, anda=False, base=lugar(plano.taxi_Q, .06, .30, .07), extra=dict(pernas=[]), sem=4)
    h = AtorC('alun', [(1476, (0, 0, 0))], {1476: dict(E=(.52, .45, -.32), D=(.52, .45, -.32), r=8, ag=.52, fr=10), 1512: dict(cab=7), 1545: dict(cab=-7), 1574: dict(cab=6)}, [(1476, 'medo'), (1512, BIC), (1525, 'medo'), (1545, BIC), (1558, 'medo'), (1574, BIC), (1587, 'medo')], 1476, 1600, U=.50, pes='sentado', sombra=0, anda=False, base=lugar(plano.taxi_Q, -.62, -.62, .20), extra=dict(pernas=[]), sem=2, frente=junta(topete(), bochecha(lambda q: .8 * min(1, sopro(q) * 1.6)))); return m, h
def Q1(Q, q):
    m, h = _Q1(); p = plano.taxi_Q(q); N_ = lambda x, y, z: tuple(no_carro(p, (x, y, z)))
    for i, x, y, md in ((3, -3.5, 1.0, 1), (10, -3.0, -1.0, 1), (9, -4.3, .1, 1)): cao(Q, q, (p[0][0] + x + .12 * math.sin(q * .1 + i), TY + y, .02), i, 'lado', .52, pulo=.35 + .3 * math.sin(q * .55 + i), vel=2.2, boca_=1.)
    m.desenha(Q, q); V = 1.7 * math.sin(q * .42)
    for i, x, y, z in ((2, -.72, .22, 1.86), (6, .16, .12, 1.86), (5, -1.45, .18, 1.0), (4, 1.22, .10, 1.04), (0, -.66, -.30, 1.88), (8, .18, -.34, 1.86)): P = N_(x, y, z); cao(Q, q, P, i, 'senta', .46, ang=8 * math.sin(q * .3 + i), g=(.8, 0), lingua=1., sombra=0, lag=-.10 + .03 * math.sin(q * 1.3 + i), frente=.5, rabo=1.4)
    h.desenha(Q, q, frente=.10); ondas_b(Q, q, h, sopro(q) * 1.5, tam=.75); [poeira(Q, q, lambda a, x=x: (plano.taxi_Q(a)[0][0] + x, TY - .8, .1), .3, 1476, 8, vida=16, cor=('#D8D4DC', '#ECE8EE', '#FFFFFF'), vx=-2., vz=.4, seed=i, cont=(1476, 1600), alfa=.5) for i, x in enumerate((-1.6,))]
from carro2d_num import no_carro
# ---------------------------------------------------------------- R1: the sound of him staying alive
@uma
def _R1():
    h = paciente({1582: dict(E=(.42, .46, -.55), D=(.42, .46, -.55), r=0), 1624: dict(cab=6), 1652: dict(D=(.12, .46, -.12), E=(.46, .46, -.5), ramp=8, cab=-5), 1672: dict(cab=4, ag=.05), 1690: dict(cab=-3)}, [(1582, 'triste'), (1606, BIC), (1619, 'duvida'), (1640, BIC), (1653, 'uau'), (1674, BIC), (1687, dict(o='anel', b='sorriso', s=(-.07, -14), pu=.036))], 1582, 1714, rx=lambda q: 1., ry=.30, olhar=[(1582, (.9, .9, 1.4)), (1620, tela(0, 0)), (1652, lambda q: (0, 1.0, .95)), (1684, None)])
    d = medico([(1582, (1.12, 1.15))], {1582: dict(E=(.42, .3, -.55), D=(.42, .3, -.55), r=-40), 1600: dict(E=(.60, .62, -.10), ramp=7), 1650: dict(E=(.42, .3, -.55)), 1690: dict(cab=5)}, [(1582, 'sorri'), (1650, 'feliz')], 1582, 1714, olhar=[(1582, (0, 1.4, 1.1))]); return h, d
def R1(Q, q):
    h, d = _R1(); na_tela(Q, q, lambda c: (c.drawRect(skia.Rect.MakeLTRB(-1, -1, 1, 1), F('#0E2438')), batida(c, q, [a + 2 for a, _, _ in plano.APITO if 1500 < a < 1760] + [1572, 1590]))); d.desenha(Q, q); h.desenha(Q, q); ondas_b(Q, q, h, sopro(q) * 1.5)
# ---------------------------------------------------------------- S1: his first words
POP = plano.POP
def abre_b(q): return 1702 <= q < POP
@uma
def _S1():
    h = paciente({1696: dict(E=(.40, .46, -.55), D=(.40, .46, -.55), r=6, fr=-16), 1716: dict(fr=-8, ramp=5), 1726: dict(fr=-4), POP: dict(fr=-24, ag=.0, ramp=3), 1750: dict(fr=-14, cab=0), 1762: dict(ag=-.05, ramp=6), 1776: dict(ag=.04), 1790: dict(E=(.70, .26, -.30), D=(.70, .26, -.30), cab=5, ramp=8), 1808: dict(cab=-6), 1822: dict(cab=5)}, [(1696, dict(o='anel', b='o', s=(-.05, -16), pu=.022)), (1720, dict(o='xis', b='o', s=(.0, 10))), (POP, 'susto'), (1756, dict(o='fecho', b='o', s=(-.05, -10))), (1770, 'uau'), (1790, dict(c='fala', o='ponto', s=(-.05, -14)))], 1696, 1842, fala=(1791, 1828), olhar=[(1696, (.9, .9, 1.4)), (POP + 6, (.9, .8, 1.7)), (1764, None), (1814, (-.45, 1.3, 1.2)), (1826, None)])
    d = medico([(1696, (.98, 1.05)), (POP - 6, (.98, 1.05)), (POP + 6, (1.22, 1.0), 'freio'), (1760, (1.22, 1.0)), (1776, (1.02, 1.08))], {1696: dict(E=(.30, .66, .04), D=(.44, .4, -.4), r=-62), 1716: dict(E=(.36, .58, .08), ramp=5), POP: dict(E=(.92, .20, .34), r=-14, inc=6, ramp=4), 1756: dict(E=(.88, .24, .16), r=-24, inc=0), 1766: dict(fr=12, cab=-8, D=(.30, .44, .20), ramp=7)}, [(1696, 'foco'), (1718, 'bravo'), (POP, 'susto'), (1748, 'orgulho'), (1764, 'uau'), (1796, 'confuso'), (1812, 'feliz')], 1696, 1842, frente=pinca, olhar=[(1696, (0, 1.5, 1.4))])
    return h, d
def pinca(c, s, q):
    """long steel tweezers in the left hand, the cap at their tip after the pop"""
    x, y = mao_de(s, 'E'); a = -118
    if q < POP: s.pin = (x, y); return
    c.save(); c.translate(x, y); c.rotate(a - 0); [(c.drawLine(0, sg * .05, 0 + .0, sg * .05, S(.05)), c.drawPath(cur([(0, sg * .03), (.35, sg * .075), (.80, sg * .02)]), S(.055)), c.drawPath(cur([(0, sg * .03), (.35, sg * .075), (.80, sg * .02)]), S(.028, '#D8E0EA'))) for sg in (-1, 1)]; c.translate(.98, 0); c.rotate(90); tampinha(c, .50, 0); c.restore()
def S1(Q, q):
    h, d = _S1(); na_tela(Q, q, lambda c: (c.drawRect(skia.Rect.MakeLTRB(-1, -1, 1, 1), F('#0E2438')), batida(c, q, [1690, 1712, 1732, 1756, 1784, 1812, 1840]))); d.desenha(Q, q); h.desenha(Q, q)
    if q < POP: m = d.m.p0 + d.m.M @ (d.Hc + d.J['E']); b = BOCA_P(h) + [2 * math.sin(q * 2.4), 0]; v = b - m; n = np.array([-v[1], v[0]]) / (np.hypot(*v) + 1e-6); W = d.m.D * .035; Q.pinta(lambda c: [(c.drawLine(*map(float, m + n * W * sg), *map(float, b + n * W * .3 * sg), S(W * 1.3)), c.drawLine(*map(float, m + n * W * sg), *map(float, b + n * W * .3 * sg), S(W * .7, '#D8E0EA'))) for sg in (-1, 1)])
    if POP <= q < POP + 8: b = BOCA_P(h); Q.estrela(float(b[0]), float(b[1]), 330 * (1 - (q - POP) / 8.), '#FFFBE8', 1., 20, 7, .06)
    grito_t(Q, q, (-.15, 1.3, 2.05), POP, POP + 17, 'POP!', 170, '#FFE04A')
    for i, P, z, a in ((8, (-.47, 1.32), .74, 1752), (7, (.45, 1.34), .74, 1758)):
        if q >= a: t = q - a; cao(Q, q, (P[0], P[1], z), i, 'senta', .50, alt=.30 * math.sin(math.pi * min(1, t / 9.)), ang=(8 if P[0] < 0 else -8) * lisa((q - 1790) / 10.), g=((.8 if P[0] < 0 else -.8) if q < 1800 else 0, -.3), lingua=1. if q > 1800 else 0, olho_='feliz' if q > 1812 else 'anel', sombra=.2)
    for i, x, y in ((0, -.95, -.10), (4, .92, -.15), (6, -1.35, -.45), (2, 1.40, .05)): cao(Q, q, (x, y, 0), i, 'senta', .50, ang=tomba_c(q, i) * .7, g=(-np.sign(x) * .7, -.7), lingua=.8 * (q > 1812))
# ---------------------------------------------------------------- U1: two of the dogs passed too
CAPA = ((8, -.40, .0, 1899), (7, .42, .02, 1907)); OUTROS = ((0, 1, 0), (4, 3, 0), (1, 1, 1), (3, 2, 1), (2, 3, 1), (6, 0, 1), (5, 4, 1), (9, 1, 2), (10, 3, 2))
@uma
def _U1():
    return heroi(dict(list(escreve({1824: dict(r=0, inc=3, cab=-4)}, 1828, 1862).items()) + list({1868: dict(D=(.40, .5, -.40), ramp=4), 1878: dict(E=(.74, .22, .98), D=(.74, .22, .98), ag=-.06, inc=0, cab=5, ramp=5), 1896: dict(cab=-6), 1912: dict(E=(.74, .22, .90), cab=6), 1928: dict(cab=-4)}.items())), [(1824, 'foco'), (1866, 'feliz'), (1905, 'uau'), (1922, 'feliz')], 1824, 1943, can=caneta_m('D', 24, lambda q: q < 1870), frente=prova_m, olhar=[(1824, (0, .2, .8)), (1868, None), (1900, (-.6, .1, 1.1)), (1914, (.6, .1, 1.1)), (1928, None)])
def prova_m(c, s, q):
    """his exam held up over the head with both hands"""
    if q < 1876: return
    a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; c.save(); c.translate(float(m[0]), float(m[1]) - .34); g = ret(-.52, -.40, .52, .36, .02); c.drawPath(g, S(.055)); c.drawPath(g, F('#FFFFFF')); [c.drawLine(-.40, y, .40, y, S(.018, '#A8B0C4')) for y in (-.30, -.20, .20, .28)]; letra_m(c, 'PASSED', 0, .01, .23, '#2EA85A', esp=0); c.restore()
def U1(Q, q):
    L = [_U1()] + classe(1824, 1943, linhas=(3, 4), viram=1878, olha=(0, .4, 1.5), depois='feliz')
    for i, a, b, q_ in CAPA: P = (a, b, .725); t = q - q_; L.append((P, lambda i=i, P=P, t=t: cao(Q, q, P, i, 'senta', .48, chap=min(1.15, max(0, 1.15 - math.exp(-t * .30) * math.cos(t * .6))) if t >= 0 else 0, papel='A+' if t >= 0 else None, lapis=t < 0, olho_='feliz' if t > 12 else 'anel', g=(0, .3 if t < 0 else 0), alt=.12 * math.sin(math.pi * min(1, max(0, t / 9.))), sombra=0)))
    for i, a, b in OUTROS: P = (*cad(a, b), .43); L.append((P, lambda i=i, P=P: cao(Q, q, P, i, 'senta', .54, lapis=i in (1, 5, 10), ang=6 * math.sin(q * .12 + i), g=((-np.sign(P[0]) * .6 if q > 1905 else 0), .4 if q < 1880 else 0), lingua=.8 * (i % 3 == 0), sombra=0)))
    ordena(Q, q, L)
# ---------------------------------------------------------------- V1: his picture, and we go into it
ARQ = os.path.join(plano.H, 'quadro0.jpg')
@uma
def _foto(): a = cv2.imread(ARQ); return None if a is None else a[:, :, ::-1].astype(np.float32) / 255
def cartaz(Q, q):
    a = _foto()
    if a is None: return
    w, h = plano.QW / 2, plano.QH / 2; C4 = [proj(q, (plano.QX - s * w, plano.QY + .010, plano.QZ + t * h)) for s, t in ((-1, 1), (1, 1), (1, -1), (-1, -1))]; d = np.float32([p * Q.e for p, _, _ in C4]); e = max(np.linalg.norm(d[1] - d[0]) / a.shape[1], 1e-3); b = cv2.GaussianBlur(a, (0, 0), .45 / e) if e < .7 else a; G = cv2.getPerspectiveTransform(np.float32([(0, 0), (a.shape[1], 0), (a.shape[1], a.shape[0]), (0, a.shape[0])]), d); H_, W_ = Q.a.shape[:2]; im = cv2.warpPerspective(b, G, (W_, H_), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); m = np.zeros((H_, W_), np.float32); cv2.fillPoly(m, [np.round(np.clip(d, -20000, 20000) * 16).astype(np.int32)], 1., cv2.LINE_AA, 4); z = float(np.mean([c[1] for c in C4]))
    if Q.z is not None: m = m * np.clip((Q.z - (z - .12)) / .05, 0, 1)
    m = m[..., None]; Q.a[:] = Q.a * (1 - m) + im * m
@uma
def _V1():
    alvo = lambda q: (plano.QX + .40, plano.QY + .06, plano.QZ - .10 + .05 * math.sin(q * .25)); return AtorC('profa', [(1925, (.92, Y0 + 1.0))], {1925: dict(E=(.42, .3, -.5), D=(.40, .3, -.6), r=168), 1950: dict(E=(.66, .30, .10), r=196, ramp=7), 1984: dict(D=(.52, .5, -.05), cab=6), 1998: dict(cab=-5)}, [(1925, 'bravo'), (1960, 'ordem'), (1990, 'bravo')], 1925, 2020, U=.62, sem=5, sombra=.4, frente=junta(oculos_v(), ponteiro), olhar=[(1925, (0, -1, 1.4)), (1958, (plano.QX, plano.QY, plano.QZ)), (1982, (0, -1, 1.5))])
def ponteiro(c, s, q):
    x, y = mao_de(s, 'E'); b = np.array(s.m.I @ (np.array(proj(q, (plano.QX + plano.QW * .42, plano.QY + .1, plano.QZ - .25 + .10 * math.sin(q * .3)))[0]) - s.m.p0)) - s.Hc; c.drawLine(x, y, float(b[0]), float(b[1]), S(.062)); c.drawLine(x, y, float(b[0]), float(b[1]), S(.034, '#E8B46A')); c.drawPath(el(float(b[0]), float(b[1]), .045, .045), F('#E8322E')); c.drawPath(el(float(b[0]), float(b[1]), .045, .045), S(.02))
def V1(Q, q):
    cartaz(Q, q)
    if q < 2012: _V1().desenha(Q, q); cao(Q, q, (1.85, Y0 + 1.25, 0), 0, 'senta', .58, ang=8 * math.sin(q * .09), g=(.8, -.4), lingua=1.)
