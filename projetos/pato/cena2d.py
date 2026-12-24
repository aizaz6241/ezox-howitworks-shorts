# cena2d.py : the man, the duck and the calmest spot on the beach, one function per scene
from praia2d import *
O = plano.OND
def dep(Q, q, L_): [s.desenha(Q, q) for s in sorted(L_, key=lambda s: -prof_(q, s.xy))]
def multidao(q0, q1, lados=(-1, 1), n=7, y=(3.6, 8.5), x=(5.6, 15.), sem=1, r=0, O_=O):
    g = random.Random(sem); L_ = []
    for sd in lados:
        for i in range(n): L_.append(banhista(len(L_) + sem, sd * (x[0] + (x[1] - x[0]) * (i + g.uniform(.1, .9)) / n), g.uniform(*y), q0, q1, r, O=O_))
    return L_
# ---------------------------------------------------------------- A1, O1: the harder he swims...
def _nadaA(q0, q1, dq, caras): return nadador('banh', lambda q: plano.nada_A(q - dq), caras, q0, q1, 0, 12, .68, sem=2, treme=.3, fundo=-1.16, fase=dq, frente=creme, K={q0 - 30: dict(cab=3)}, olhar=[(q0 - 30, lambda q: (.5, -1., .75))])
@uma
def _A1(): return _nadaA(0, 101, 0, [(-30, 'furia'), (30, 'grita'), (58, 'medo'), (76, 'susto')]), multidao(-5, 101)
def A1(Q, q): h, m = _A1(); na_agua(Q, q, m, O); pinta_nado(Q, q, h, .62, n=12)
@uma
def _O1(): return _nadaA(1660, NQ + 12, NQ, [(1630, 'susto'), (1688, 'furia')]), multidao(NQ - 5 - 60, NQ + 40, O_=plano.OND_O)
def O1(Q, q): h, m = _O1(); na_agua(Q, q, m, plano.OND_O); pinta_nado(Q, q, h, .62, n=12)
# ---------------------------------------------------------------- B1: a quiet swim with a giant duck
def anda(q): x, y = plano.anda_B(q); return (x, y, float(PM.chao(x, y)))
@uma
def _B1():
    h = Ator('banh', anda, {52: dict(E=(.62, .12, .86), D=(.62, .12, .86), r=60)}, [(52, 'feliz'), (120, 'orgulho'), (160, 'feliz')], 82, 203, U=plano.HU, sem=2, frente=creme, liE=None)
    ol = [(52, lambda q: tuple(np.array(plano.pato_B(q)[0]) + [.6, 0, .9]))]
    g = [na_areia(5, -4.4, -4.0, 82, 203, 10, True, 'uau', olhar=ol), na_areia(1, -1.0, -4.3, 82, 203, -5, True, 'confuso', olhar=ol), na_areia(8, 2.3, -3.8, 82, 203, 0, True, 'duvida', olhar=ol), na_areia(6, 5.8, -4.2, 82, 203, -10, True, 'uau', olhar=ol), na_areia(3, 7.4, -5.0, 82, 203, -30, False, 'uau', olhar=ol)]
    k = Ator('guri2', lambda q: (anda(q)[0] - 1.75, -6.6, anda(q)[2]), {52: dict(E=(.45, .15, .85), D=(.45, .15, .85), r=90), 100: dict(pula=.2), 107: dict(pula=0), 134: dict(pula=.2), 141: dict(pula=0), 170: dict(pula=.2), 177: dict(pula=0)}, [(52, 'uau'), (130, 'feliz')], 82, 203, U=.44, sem=6, olhar=ol); return h, g, k, multidao(82, 203, n=5)
def B1(Q, q):
    h, g, k, m = _B1(); na_agua(Q, q, m, O); dep(Q, q, g); k.desenha(Q, q); h.desenha(Q, q)
    def cena(c): c.save(); c.translate(-.02, -.05); c.scale(.52, .52); c.translate(0, .05 * math.sin(q * .15)); pato_ic(c, .10); c.restore(); [c.drawPath(cur([(-.72, y), (-.36, y - .07), (0, y), (.36, y + .07), (.72, y)]), S(.055, '#3E9AE0')) for y in (.30, .44)]
    balao(Q, q, (800, 330), 200, 139, 182, cena, (anda(q)[0] + .45, -7., 2.1))
# ---------------------------------------------------------------- C1: every wave slaps him in the face
HITS = (217, 249, 281)
@uma
def _C1():
    x, y = plano.HERO_C; K = {155: dict(E=(-.60, .10), D=(.60, .10), r=-140), 205: dict(E=(-.62, -.35), D=(.62, -.35), inc=-3)}
    for a in HITS: K[a] = dict(fr=-20, inc=10, E=(-.72, .45), D=(.74, .40), cab=14, ramp=3); K[a + 9] = dict(fr=8, inc=0, cab=-6, E=(-.50, .4), D=(.50, .4), ramp=7); K[a + 21] = dict(fr=0, cab=0, E=(-.62, -.35), D=(.62, -.35))
    caras = [(155, 'sorri'), (206, 'susto')] + [z for a in HITS for z in ((a, dict(o='fecho', b='onda', s=(-.01, -16))), (a + 10, 'cansado'), (a + 20, 'susto'))]
    h = Ator('banh', [(185, (x, y))], K, caras, 185, 291, U=.72, sem=2, sombra=0, anda=False, frente=junta(creme, pinga), base=lambda q: (0, 0, -.80 + .45 * float(plano.OND_C.altura(x, y, q)))); h.xy = (x, y)
    g = random.Random(5); L_ = [banhista(i, X, Y, 185, 291, -100, -.75, O=plano.OND_C) for i, (X, Y) in enumerate(((10.6, 3.0), (11.8, 4.9), (12.6, 2.3), (13.4, 6.6), (14.6, 3.6), (15.2, 5.4), (16.6, 2.6), (17.4, 6.2), (12.2, 8.2), (18.8, 4.3), (15.8, 8.6), (9.9, 1.2), (20.5, 3.0), (21., 6.8), (10.9, 6.6), (12.0, 3.6), (13.0, 5.4), (14.2, 2.2)))]; return h, L_
def C1(Q, q):
    h, L_ = _C1(); na_agua(Q, q, L_, plano.OND_C); x, y = plano.HERO_C; anel_agua(Q, q, (x, y, .8 * float(plano.OND_C.altura(x, y, q))), .42); h.desenha(Q, q)
    for i, a in enumerate(HITS): espirro(Q, q, (x - .12, y + .15, .55), a - 1, 1.0, 30, a, 24); titulo(Q, q, a, a + 17, 'SLAP!', xy=(400 + 110 * i, 420), t=170, cor='#FFFFFF')
# ---------------------------------------------------------------- D1, D2: he finds it
@uma
def _D1():
    x, y = -1.7, -2.7; h = Ator('banh', [(273, (-2.2, -4.6)), (306, (x, y), 'freio')], {243: dict(E=(-.42, .8), D=(.42, .8), r=170), 312: dict(E=(-.60, -.30), D=(.60, -.30), r=176, ag=.08), 340: dict(E=(-.42, .8), D=(.78, .05), ag=0), 376: dict(E=(-.35, -.35), D=(.35, -.35), ag=.05)}, [(243, 'triste')], 273, 401, U=.74, sem=2, frente=creme, olhar=[(243, (0, 14, 0))]); h.xy = (x, y); return h, multidao(273, 401, n=9, y=(3.2, 9.5), x=(5.6, 17.), sem=3, r=0), [na_areia(2, -5.4, -3.4, 273, 401, 160, False, 'feliz'), na_areia(7, 6.2, -2.6, 273, 401, -160, False, 'feliz'), na_areia(4, -7.6, -2.4, 273, 401, 40, True), na_areia(9, 8.6, -3.0, 273, 401, 20, True)]
def D1(Q, q):
    h, m, g = _D1(); na_agua(Q, q, m, O); dep(Q, q, g + [h])
    for i, (x, y) in enumerate(((-1.6, 9.), (1.2, 14.), (.4, 7.), (-.8, 19.), (1.9, 10.5))): brilho_m(Q, q, (x, y, .05), 318 + i * 13, 340 + i * 13, 1.3, '#FFFFFF')
    titulo(Q, q, 373, 396, 'NO WAVES', xy=(540, 330), t=150)
@uma
def _D2():
    f = lambda q: (*plano.corre_D(q), float(PM.chao(*plano.corre_D(q)))); h = Ator('banh', f, {353: dict(E=(.62, .12, .86), D=(.62, .12, .86), r=180)}, [(353, 'uau'), (404, 'esperto'), (413, 'fala')], 383, 445, U=plano.HU, sem=2, frente=creme, fala=(414, 435)); h.xy = (0, -4.)
    return h, [na_areia(2, -4.6, -6.4, 383, 445, 150, False, 'confuso', olhar=[(353, (0, -3, 1.2))]), na_areia(7, 4.2, -7.2, 383, 445, -150, False, 'confuso', olhar=[(353, (0, -3, 1.2))]), na_areia(5, -8.6, -5.2, 383, 445, 120, False, 'sorri'), na_areia(0, 8.2, -5.0, 383, 445, -120, False, 'sorri'), na_areia(3, 2.6, -9.6, 383, 445, 170, False, 'duvida', olhar=[(353, (0, -3, 1.2))])]
def D2(Q, q): h, g = _D2(); dep(Q, q, g + [h]); titulo(Q, q, 396, 416, 'NO PEOPLE', xy=(540, 330), t=150); [espirro(Q, q, (-.05, .1 + i * .5, .05), a, .6, 14, a) for i, a in enumerate((438, 443))]
# ---------------------------------------------------------------- E1, F1, G2: the duck glides by itself
ATRAS = dict(E=(.42, -.05, .30), D=(.42, -.05, .30))
@uma
def _E1(): return monta({397: dict(ATRAS, r=174, to=0), 470: dict(cab=6), 494: dict(E=(-.42, .5), D=(.70, -.30), cab=0), 520: dict(ATRAS), 536: dict(cab=5)}, [(397, 'orgulho'), (446, 'feliz'), (492, 'esperto'), (524, 'orgulho')], 427, 563, plano.pato_E, sem=2, frente=creme, U=.68, alto=-.34), multidao(427, 563, n=7, y=(3.2, 8.), x=(6., 16.), sem=6, r=180)
def esteira(Q, q, fn, dy=-1.4, n=9, larg=1.):
    """V of foam behind the duck"""
    for sg in (-1, 1): P = [proj(q, (fn(q)[0][0] + sg * (.45 + .11 * i) * larg, fn(q)[0][1] + dy * .3 + dy * .55 * i + dy * .2, .05)) for i in range(n)]; L_ = [tuple(map(float, p[0])) for p in P if p[1] > .4]; z = float(P[0][1]); camada_z(Q, q, lambda c, L_=L_: [c.drawLine(*L_[i], *L_[i + 1], S(max(2, 13 * (1 - i / n)), '#F4FFFF', .75 * (1 - i / n))) for i in range(len(L_) - 1)], z, .8)
def E1(Q, q): h, m = _E1(); na_agua(Q, q, m, O); esteira(Q, q, plano.pato_E); h.desenha(Q, q)
@uma
def _F1(): return monta({515: dict(ATRAS, r=180), 575: dict(cab=7), 632: dict(cab=0), 655: dict(E=(-.50, .3), D=(.50, .3), cab=-4, fr=-4), 664: dict(r=225)}, [(515, 'feliz'), (561, dict(o='dorme', b='sorriso', s=(-.02, -4), bk=1.2)), (628, dict(o='dorme', b='linha', s=(-.01, -2, -.05, -8))), (651, dict(o=('dorme', 'anel'), b='linha', s=(0, 0, -.06, -10), pu=.028)), (668, 'duvida')], 545, 688, plano.pato_F, sem=2, frente=creme, pisca=False)
def F1(Q, q): _F1().desenha(Q, q); (gaivota(Q, q, (6. + (q - 545) * .055, 66., 4.6), .8), gaivota(Q, q, (3.2 + (q - 545) * .055, 69., 5.4), .7, 1.3)) if q < 610 else None
@uma
def _G2(): return monta({640: dict(E=(-.60, .2), D=(.60, .2), r=22), 690: dict(cab=6), 716: dict(r=172, E=(-.62, -.45), D=(.62, -.45), ramp=5, fr=6), 728: dict(cab=-5)}, [(640, 'confuso'), (716, 'susto'), (730, 'medo')], 670, 748, plano.pato_G, sem=2, U=.68, alto=-.34, frente=creme, treme=.2, olhar=[(640, (0, -5, 1.5)), (715, None)])
def G2(Q, q): _G2().desenha(Q, q); cartao(Q, q, (-14.5, -24., -4.), (11.5, -24., 13.), 681, 748)
# ---------------------------------------------------------------- H1, H2: he falls off and swims
@uma
def _H1(): return Ator('banh', [(730, (0, 0, 0))], {700: dict(E=(-.62, -.45), D=(.62, -.45), r=172, ag=.30), 748: dict(E=(.65, .1, .9), D=(.65, .1, .9), inc=-22, ag=.1, ramp=4), 758: dict(inc=-60, r=150), 772: dict(inc=0, r=178, E=(-.6, .0), D=(.6, .0), ramp=8), 782: dict(E=(-.7, -.2), D=(.7, -.2))}, [(700, 'medo'), (748, 'grita'), (770, dict(o='fecho', b='o')), (780, 'susto')], 730, 799, U=.68, sem=2, pes='livre', sombra=0, anda=False, frente=creme, extra={}, base=lambda q: tuple(np.array(plano.cai_H(q)[0]) + [0, 0, -.34 * (1 - plano.cai_H(q)[1])]))
def H1(Q, q):
    if q > 767: anel_agua(Q, q, (1.55, 64.22, .03), .42)
    _H1().desenha(Q, q); espirro(Q, q, (1.55, 64.22, .05), 765, 1.05, 40, 3, 26); titulo(Q, q, 767, 792, 'SPLASH!', xy=(540, 400), t=170, cor='#FFFFFF')
@uma
def _H2(): return nadador('banh', lambda q: (.0 + .08 * math.sin(q * .06), 36., 0.), [(750, 'furia')], 781, 879, 0, 10, .72, sem=2, treme=.4, fundo=-1.24, frente=creme)
def H2(Q, q): pinta_nado(Q, q, _H2(), .42, (0, -.4), 9); titulo(Q, q, 794, 811, '1 MIN', xy=(540, 400), t=190); titulo(Q, q, 812, 823, '2 MIN', xy=(540, 400), t=190); titulo(Q, q, 823, 845, '3 MIN', xy=(540, 400), t=190, cor='#FF6A4A')
# ---------------------------------------------------------------- I1: the lifeguard
TZ = float(PM.chao(-4.45, -5.5)) + 2.34
@uma
def _I1():
    L_ = [(831, 'neutro'), (884, 'susto'), (912, 'bravo'), (938, 'grita')]; h = Ator('salva', [(861, (-4.45, -5.55, TZ))], {831: dict(E=(-.40, .8), D=(.16, .46, .60), r=165, fr=6), 880: dict(cab=5, fr=12), 902: dict(D=(.30, .55, .20), E=(-.62, -.1), fr=0), 926: dict(D=(.24, .62, .34), r=160), 939: dict(fr=14, E=(-.72, -.45), ag=.06, ramp=4), 951: dict(fr=6), 954: dict(fr=16, ramp=4)}, L_, 861, 979, U=.68, sem=3, fala=(940, 968), anda=False, sombra=0, frente=megafone(lambda q: q >= 904, lambda q: q >= 940), olhar=[(831, (0, 30, 0))]); h.xy = (-4.45, -5.5)
    ol = [(831, None), (944, (-4.45, -5.5, 3.6))]; return h, [na_areia(1, -7.4, -4.4, 861, 979, 150, False, [(831, 'sorri'), (946, 'susto')], olhar=ol), na_areia(9, -2.2, -7.6, 861, 979, 170, False, [(831, 'sorri'), (948, 'susto')], olhar=ol), na_areia(10, -6.4, -3.2, 861, 979, 140, False, [(831, 'feliz'), (945, 'susto')], olhar=ol, U=.44), na_areia(2, -9.2, -7.4, 861, 979, 160, False, [(831, 'neutro'), (947, 'confuso')], olhar=ol)]
def I1(Q, q): h, g = _I1(); dep(Q, q, g + [h]); [ruido_o(Q, q, (-5.6, -5.2, TZ + 1.45), a, a + 12, .3, 1.3, '#FFD23E', 3, 5, -1) for a in (941, 953)]
# ---------------------------------------------------------------- J1, J2: where the water goes
def fora(q, z=.0): return (.3 + .3 * math.sin(q * .05), 24.5, 0.)
@uma
def _J(): return nadador('banh', lambda q: (.2, 24. + .02 * (q - 960), 0.), [(930, 'medo')], 961, 1312, 0, 10, sem=2, frente=creme), multidao(961, 1312, n=9, y=(3.4, 9.), x=(6., 18.), sem=9, r=0), [na_areia(i, x, y, 961, 1312, r, s_, 'sorri') for i, (x, y, r, s_) in enumerate(((-9.4, -2.6, 150, False), (5.4, -5.2, 60, False), (9.2, -2.4, -150, False), (12.4, -6.6, 20, True), (-12.8, -3.2, 170, False), (3.2, -3.4, 120, False), (7.2, -6.4, 0, True)))]
def povo_J(Q, q, hero=True): h, m, g = _J(); (pinta_nado(Q, q, h, .4, (0, -.4), 7) if hero else None); na_agua(Q, q, m, O); dep(Q, q, g)
def entra(Q, q, q0, q1): [empurra(Q, q, (x, 19., .9), (x * .98, 6.4, .7), q0 + i * 2, q1, 1.35, ('#E8FFFF', '#3EA8F0', '#1C5CB8'), i * .5, .9) for i, x in enumerate((9., -9., 15.5, -15.5))]
def volta(Q, q, q0, q1): [empurra(Q, q, (sg * 13.5, 2.6, .5), (sg * 4.6, 2.9, .5), q0, q1, 1.05, ('#FFF6D0', '#FFB42E', '#E87A14'), sg * .4 + .4, .7) for sg in (-1, 1)]
def J1(Q, q): povo_J(Q, q); entra(Q, q, 988, 1068); volta(Q, q, 1032, 1068)
def sai(Q, q, q0, q1, y1=23., w=2.3): empurra(Q, q, (0, 3.5, .5), (0, y1, .6), q0, q1, w, ('#FFE08A', '#FF6A2E', '#D8301E'), 0, 1.4)
def J2(Q, q):
    povo_J(Q, q); volta(Q, q, 1040, 1140); sai(Q, q, 1066, 1140); titulo(Q, q, 1086, 1112, 'THE GAP', P=(0, 24., 4.6), t=130)
# ---------------------------------------------------------------- K1: the bathtub
@uma
def _K1():
    K = {1091: dict(E=(-.72, .05), D=(.45, .45, -.10), r=48), 1140: dict(D=(.46, .50, -.30), inc=4), 1149: dict(D=(.86, .40, .34), inc=-3, ramp=5), 1164: dict(cab=6), 1172: dict(E=(-.70, -.30), D=(.88, .38, .42), inc=5, cab=-4)}; return Ator('banh', [(1121, (-.46, .04, -.20))], K, [(1091, 'feliz'), (1149, 'uau'), (1162, 'confuso'), (1171, 'susto')], 1121, 1192, U=.56, sem=2, sombra=0, anda=False, extra=dict(pernas=[]), frente=junta(creme, bolha_z, tampinha(lambda q: q >= 1144, .62)), olhar=[(1091, None), (1152, lambda q: plano.patinho(q)[0])])
def K1(Q, q):
    _K1().desenha(Q, q); r = random.Random(4); L_ = [(-.66 + r.uniform(-.1, .5), r.uniform(-.30, .28), r.uniform(.03, .07)) for _ in range(26)]
    for x, y, k in sorted(L_, key=lambda p: -p[1]): p, z, f = proj(q, (x, y, .635 + .01 * math.sin(q * .1 + x * 9))); camada_z(Q, q, lambda c: (c.drawPath(el(float(p[0]), float(p[1]), f / z * k, f / z * k * .8), F('#FFFFFF')), c.drawPath(el(float(p[0]), float(p[1]), f / z * k, f / z * k * .8), S(3.5, '#7AB0D0'))), z, .1)
    if q >= 1177: espirro(Q, q, (.40, 0, .5), 1177, .18, 9, 2, 12)
# ---------------------------------------------------------------- K2: that calm strip was the drain
def K2(Q, q): h, m, g = _J(); na_agua(Q, q, m, O); dep(Q, q, g); espirro(Q, q, (0, 15.5, .1), 1195, 3.2, 60, 4, 34); titulo(Q, q, 1226, 1252, 'THE DRAIN', xy=(540, 330), t=170)
# ---------------------------------------------------------------- L1: not even an Olympic swimmer
@uma
def _L1():
    o = nadador('olimp', plano.nada_L, [(1203, 'foco'), (1262, 'furia'), (1286, 'susto')], 1233, 1312, -42, 8, .72, sem=4, treme=.4, frente=medalha_o, fr=14, fundo=-1.16); h = Ator('banh', [(1233, (0, 0, 0))], {1203: dict(E=(-.95, .05, .05), D=(.95, .05, .05), r=-80, fr=-16), 1262: dict(D=(.60, .1, .85)), 1272: dict(D=(.80, .1, .70)), 1282: dict(D=(.55, .1, .88)), 1292: dict(D=(.80, .1, .70))}, [(1203, 'confuso'), (1262, 'feliz')], 1233, 1312, U=.66, sem=2, pes='livre', sombra=0, anda=False, frente=creme, base=lambda q: tuple(np.array(plano.heroi_L(q)) + [0, 0, -1.20 + .04 * math.sin(q * .2)]), olhar=[(1203, lambda q: (*plano.nada_L(q)[:2], .4))]); return o, h, [banhista(i, x, y, 1233, 1312, -90, -.70, O=O) for i, (x, y) in enumerate(((7.4, 6.8), (8.6, 8.6), (9.6, 5.6), (10.8, 7.6), (12.4, 6.2), (13.6, 9.0), (8.0, 11.0), (15.5, 7.5)))]
def L1(Q, q): o, h, m = _L1(); na_agua(Q, q, m, O); P = plano.heroi_L(q); anel_agua(Q, q, (P[0], P[1], .03), .42); h.desenha(Q, q); pinta_nado(Q, q, o, .55, (.1, -.55), 10)
# ---------------------------------------------------------------- L2: narrow, and out, not down
def L2(Q, q):
    h, m, g = _J(); na_agua(Q, q, m, O); dep(Q, q, g); medida_h(Q, q, (-3.5, 9., .4), (3.5, 9., .4), 1311, 1340, 'NARROW', 140); sai(Q, q, 1341, 1384, 20., 1.8)
    if 1344 <= q: titulo(Q, q, 1346, 1384, 'OUT', P=(0, 25.5, 2.6), t=150, cor='#6CE07A')
    if q >= 1355: p, z, f = proj(q, (-3.0, 4.6, .3)); k = salta(q - 1355, .8, .38, .6) * min(1, (1384 - q) / 5.); Q.pinta(lambda c: (c.save(), c.translate(max(float(p[0]), 232.), float(p[1])), c.scale(k * 1.1, k * 1.1), letra(c, 'DOWN', 0, -10, 105, '#FFFFFF'), c.drawLine(-165, 42, 165, -58, S(38, '#1A1420')), c.drawLine(-165, 42, 165, -58, S(22, '#FF3B2E')), c.restore()))
# ---------------------------------------------------------------- M1: float, wave for help
BOIA = lambda q: (.02 * math.sin(q * .07), 26. + .010 * (q - 1365), 0.)
@uma
def _M1():
    K = {1335: dict(E=(.95, .15, .02), D=(.95, .15, .02), r=180, fr=0), 1376: dict(E=(.90, .3, .30), D=(.90, .3, .30)), 1396: dict(E=(1.0, .1, .0), D=(1.0, .1, .0))}
    for i, a in enumerate(range(1413, 1445, 7)): K[a] = dict(D=(.30, .15, 1.02) if i % 2 == 0 else (.78, .15, .80), ramp=5)
    return Ator('banh', [(1365, (0, 0, 0))], K, [(1335, 'medo'), (1384, 'cansado'), (1399, 'calmo'), (1413, 'grita')], 1365, 1442, U=.62, sem=2, pes='livre', sombra=0, anda=False, extra=dict(pernas=[], zE=1, zD=1), frente=creme, base=lambda q: tuple(np.array(BOIA(q)) + [0, 0, -1.26 + .045 * math.sin(q * .13)]))
def M1(Q, q):
    P = BOIA(q); s = _M1(); anel_agua(Q, q, (P[0], P[1] + .30, .02), .60, .8); s.desenha(Q, q); boiando(Q, q, s)
    titulo(Q, q, 1399, 1416, 'FLOAT', xy=(540, 330), t=200); titulo(Q, q, 1417, 1446, 'HELP!', xy=(540, 330), t=200, cor='#FF5A3A')
# ---------------------------------------------------------------- M2: sideways
@uma
def _M2(): return nadador('banh', lambda q: (*plano.lado_M(q), .85 * float(plano.OND_M.altura(*plano.lado_M(q), q))), [(1394, 'foco'), (1474, 'uau'), (1499, 'feliz')], 1424, 1527, 118, 13, .74, fundo=-1.28, sem=2, frente=creme, K={1500: dict(E=(.6, .15, .9), D=(.6, .15, .9), r=165)}), multidao(1424, 1527, n=6, y=(5., 10.), x=(6., 17.), sem=4, r=180, O_=plano.OND_M)
def M2(Q, q):
    h, m = _M2(); na_agua(Q, q, m, plano.OND_M); x, y = plano.lado_M(q); empurra(Q, q, (x + 1.0, y, .45), (x + 3.0, y, .45), 1446, 1496, .60, ('#F4FFC0', '#8AE05A', '#3EA83E'), 0, .5); pinta_nado(Q, q, h, .5, (.45, .1), 11); titulo(Q, q, 1452, 1480, 'SIDEWAYS', xy=(540, 330), t=160); confete(Q, q, 1500, (x, y, 1.2), 50, (2., 1.4), 2.)
# ---------------------------------------------------------------- N1, N2: alive. And there is his duck
@uma
def _N1():
    f = lambda q: (lambda t: (6.75 - .45 * t, 1.5 - 3.1 * t, float(PM.chao(6.5, 1.5 - 3.1 * t)) - .02))(lisa((q - 1512) / 30.)); h = Ator('banh', f, {1479: dict(E=(.40, .85, -.80), D=(.40, .85, -.80), r=12, fr=52, ag=.95), 1541: dict(E=(.62, .1, .85), D=(.62, .1, .85), fr=0, ag=.45, ramp=5), 1550: dict(ag=.62, fr=10), 1562: dict(E=(-.60, .4), D=(.60, .4), fr=0, r=60, ag=.35), 1571: dict(r=128)}, [(1479, 'cansado'), (1540, 'feliz'), (1562, 'neutro'), (1570, 'duvida')], 1509, 1588, U=.72, sem=2, sombra=.5, frente=junta(creme, pinga), olhar=[(1479, None), (1564, (1.05, 9.4, 1.4))]); h.xy = (6.4, -1.2); return h, multidao(1509, 1588, (1,), 6, (4., 9.), (9.5, 18.), 7)
def N1(Q, q): h, m = _N1(); na_agua(Q, q, m, O); h.desenha(Q, q); confete(Q, q, 1541, (6.3, -1.6, 1.4), 40, (1.6, 1.), 1.6)
@uma
def _N2():
    f = lambda q: (lambda t: (-.52 + .67 * t, -1.5 + 3.4 * t, float(PM.chao(0, -1.5 + 3.4 * t))))(min(max((q - 1664) / 24., 0), 1) ** 1.3); h = Ator('banh', f, {1540: dict(E=(-.42, .8), D=(.42, .8), r=172), 1604: dict(E=(-.42, .75), D=(.60, .10)), 1626: dict(D=(.42, .7), cab=6), 1636: dict(r=20, D=(.16, .46, .12), E=(-.42, .6), cab=0), 1656: dict(r=176, E=(-.55, -.3), D=(.55, -.3), ramp=6)}, [(1540, 'confuso'), (1634, 'duvida'), (1643, 'esperto')], 1570, 1684, U=.60, sem=2, frente=junta(creme, lambda c, s, q: pinga(c, s, q, 6)), olhar=[(1540, (1.05, 9.4, 1.5)), (1633, (.0, -4.4, 1.4)), (1655, (1.05, 9.4, 1.5))]); h.xy = (-.5, -1.5); return h, multidao(1570, 1684, n=7, y=(3.6, 9.), x=(6., 16.), sem=12)
def N2(Q, q):
    h, m = _N2(); na_agua(Q, q, m, O); h.desenha(Q, q); P = plano.pato_N(q)[0]
    for a in (1605, 1632, 1658): brilho_m(Q, q, (P[0] - .25, P[1] - 1.6, 1.95), a, a + 18, 1.5, '#FFFFFF')
    [espirro(Q, q, (.05, y, .05), a, .7, 16, a) for a, y in ((1676, .7), (1681, 1.4))]
