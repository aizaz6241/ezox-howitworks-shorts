# cena2d.py : the man with the cake, one function per scene
from elevador2d import *
NQ = plano.NQ; PX, PY = -.10, .80; ZJ = plano.ZJ; SG = SEGURA
def papa(K, caras, q0, q1, p=(PX, PY), U=.60, **k): k.setdefault('frente', mao_bolo()); return Ator('papa', [(q0, p)] if not isinstance(p, list) else p, K, caras, q0, q1, U=U, sem=2, **k)
andar = lambda z: int(math.floor(z / 3. + .15))
def atrito(Q, q, a, b, z0=0., n=4, lados=(-1, 1)):
    """sparks from the roller guides of the car"""
    for s in lados: faiscas(Q, q, (s * 1.17, .70, z0 + 2.80), a, b, n, 5 + s, (.8, 2.6), (-2.6, -.5) if 1 else 0, 9., 12, .020)
# ---------------------------------------------------------------- A1, P1 end: falling up
def _KA(o): return {o - 30: dict(SG, r=-30, ag=.42, fr=6, inc=-5), o + 12: dict(ag=.50, inc=5, ramp=6), o + 26: dict(ag=.40, inc=-6, ramp=6), o + 42: dict(ag=.10, inc=0, r=0, ramp=5)}
OL_A = lambda q: (.35, -1.2, 2.6)
@uma
def _A1(): return papa(_KA(0), [(-30, 'susto'), (20, 'medo'), (42, 'susto')], -30, 66, treme=.7, olhar=[(-30, OL_A), (30, lambda q: (0, 1.2, 2.4)), (44, (.6, -2.5, 1.7))])
def A1(Q, q):
    linhas_v(Q, q, (-1.6, 1.35), 1.9, -3., 5., 16, 3, .55, '#FFF0D0', .45); visor(Q, q, andar(plano.s_A(q)), 1); _A1().desenha(Q, q); atrito(Q, q, -12, 70); titulo(Q, q, 44, 66, 'UP?!', xy=(540, 330), t=230)
# ---------------------------------------------------------------- B1: he presses G
def uma_mao(k=.52, lado='E'): return lambda c, s, q: bolo(c, mao_de(s, lado)[0], mao_de(s, lado)[1] - .02, k, q)
@uma
def _B1():
    K = {46: dict(E=(.36, .50, -.42), D=(.42, .70), r=66, wD=0, inc=0), 58: dict(wD=1, ramp=8), 78: dict(wD=0, D=(.50, .30), r=16, ramp=7), 92: dict(cab=5)}
    return papa(K, [(46, 'sorri'), (62, 'esperto'), (76, 'feliz')], 46, 106, (.22, .98), .58, liD=lambda q: (BOT_G[0] - .02, BOT_G[1] - .05 + .035 * lisa((q - 69) / 3.) - .035 * lisa((q - 74) / 4.), BOT_G[2] + .01), frente=uma_mao(), olhar=[(46, (1.3, .75, 1.0)), (76, None)])
def letra_G(Q, q): escrito(Q, q, (BOT_G[0], BOT_G[1] + .02, BOT_G[2]), 'G', .060, '#7A2A14', frente=.05)
def B1(Q, q):
    visor(Q, q, 9, 0); letra_G(Q, q); _B1().desenha(Q, q)
    if q >= 71: cone_luz(Q, q, (BOT_G[0], BOT_G[1], BOT_G[2]), .20, a=.8 * math.exp(-(q - 71) / 14.) + .15)
    numero(Q, q, (BOT_G[0] - .02, 1.5, 1.42), 71, 'G', 230, q1=100)
# ---------------------------------------------------------------- B2: the party
@uma
def _B2():
    K = {88: dict(E=(-.42, .5), D=(.42, .5), r=0)}
    for a in range(98, 172, 15): K[a] = dict(ag=.18, ramp=4); K[a + 4] = dict(pula=.26, ag=-.06, E=(.62, .12, .60), D=(.62, .12, .60), ramp=4); K[a + 9] = dict(pula=0, ag=.10, E=(-.50, .2), D=(.50, .2), ramp=4)
    m = Ator('menina', [(88, (.0, -1.15))], K, [(88, 'feliz'), (118, 'uau'), (136, 'feliz')], 88, 174, U=.50, sem=3, olhar=[(88, None), (112, (0, -.1, 3.2)), (134, None)]); T = [m]
    for i, (n_, x, y, U, e) in enumerate((('amiga', -.80, -1.0, .47, 'feliz'), ('amigo', .74, -1.05, .47, 'uau'), ('tia', 1.40, -.60, .58, 'sorri'), ('barba', -1.25, -.50, .60, 'feliz'))):
        b = 100 + i * 5; K = {88: dict(E=(-.42, .7), D=(.42, .7), r=(20, -20, -25, 25)[i])}
        for a in range(b, 172, 13): K[a] = dict(E=(.16, .55, .02), D=(.16, .55, .02), ramp=3); K[a + 6] = dict(E=(.34, .50, -.08), D=(.34, .50, -.08), ramp=4)
        T.append(Ator(n_, [(88, (x, y))], K, [(88, e)], 88, 174, U=U, sem=i * 4 + 1, olhar=[(88, (0, -.4, 2.4) if i % 2 else None)]))
    return T
def B2(Q, q):
    pinta(Q, q, _B2()); numero(Q, q, (0., -1.2, 2.02), 120, '6', 250, q1=152); balao(Q, q, (300, 470), 190, 143, 174, lambda c: bolo_ic(c, q), (-.05, -1.15, 1.35))
# ---------------------------------------------------------------- C1: the wrong way
@uma
def _C1(): return papa({156: dict(SG, r=40, cab=0), 196: dict(r=70, cab=-4), 226: dict(ag=.05, inc=-2), 246: dict(ag=.12, inc=-4), 269: dict(ag=.18, inc=-7)}, [(156, 'sorri'), (186, 'confuso'), (224, 'duvida'), (246, 'susto'), (269, 'medo')], 156, 299, (-.36, .95), .58, olhar=[(156, None), (180, (.5, .75, 2.1))])
def C1(Q, q):
    n = andar(plano.s_C(q)); visor(Q, q, max(9, min(n, 13)), 1 if q > 176 else 0); _C1().desenha(Q, q)
    for a, t in ((225, '10'), (245, '11'), (268, '12')): titulo(Q, q, a, a + (19 if t != '12' else 26), t, xy=(700, 330), t=250)
# ---------------------------------------------------------------- D1, D2: he presses it harder
BATE = (341, 353, 363, 372, 380)
def soco(q):
    u = 0.
    for i, a in enumerate(BATE):
        t = q - a
        if -5 <= t < 0: u = max(u, (.5 + .12 * i) * math.sin((t + 5) / 5. * math.pi / 2))
        elif 0 <= t < 3: u = 0.; break
    return u
@uma
def _D1():
    K = {281: dict(E=(.34, .52, -.46), D=(.45, .5), r=70, wD=0), 318: dict(D=(.60, .10), cab=4), 334: dict(wD=1, ramp=5)}
    for i, a in enumerate(BATE): K[a - 4] = dict(K.get(a - 4, {}), inc=-4 - i, fr=0, ramp=3); K[a] = dict(inc=3 + i, fr=8 + 2 * i, ramp=2)
    return papa(K, [(281, 'confuso'), (322, 'foco'), (351, 'bravo'), (370, 'furia')], 281, 392, (.14, 1.05), .58, liD=lambda q: (BOT_G[0] - .03 - .20 * soco(q), BOT_G[1] - .06 - .34 * soco(q), BOT_G[2] + .02 + .16 * soco(q)), frente=uma_mao(.48), olhar=[(281, (.6, .5, 2.3)), (322, (1.3, .85, 1.0))])
def D1(Q, q):
    visor(Q, q, 12 if q < 318 else 13 if q < 362 else 14, 1); letra_G(Q, q); _D1().desenha(Q, q)
    for i, a in enumerate(BATE):
        if a <= q < a + 6: cone_luz(Q, q, BOT_G, .16 + .03 * i, a=.9 * (1 - (q - a) / 6.)); p = proj(q, BOT_G)[0]; Q.estrela(float(p[0]), float(p[1]), (150 + 30 * i) * (1 - (q - a) / 6.), '#FFF0B0', 1., i * 20, 6, .05)
    for i, a in enumerate(BATE[:4]): grito_t(Q, q, (BOT_G[0] - (.05, .30, -.05, .25)[i], 1.4, 1.72 + .16 * (i % 2)), a, a + 11, 'CLICK', 70 + 16 * i)
@uma
def _D2(): return papa({374: dict(E=(.42, .30, -.50), D=(.30, .74, -.05), r=180, inc=0), 385: dict(D=(.02, .95, .02), fr=14, ramp=3), 392: dict(D=(.34, .62, -.1), fr=4), 398: dict(D=(.02, .95, .0), fr=12, ramp=3), 405: dict(D=(.0, .98, .06), fr=18, ramp=3), 414: dict(fr=8)}, [(374, 'furia'), (384, 'grita'), (415, 'furia')], 374, 428, (.02, .42), .60, fala=(385, 415), treme=.5, frente=uma_mao(.46), olhar=[(374, (.6, 1.7, 1.25))])
def D2(Q, q):
    _D2().desenha(Q, q)
    if 385 <= q < 415: titulo(Q, q, 385, 397, 'DOWN!', xy=(540, 330), t=200); titulo(Q, q, 405, 418, 'DOWN!!', xy=(540, 330), t=230)
# ---------------------------------------------------------------- E1: his knees bend
@uma
def _E1(): return papa({410: dict(SG, r=-48, ag=.10), 436: dict(ag=.20, E=(.26, .40, -.72), D=(.26, .40, -.72)), 456: dict(ag=.38, fr=5, ramp=12), 474: dict(ag=.58, fr=9, E=(.26, .42, -.80), D=(.26, .42, -.80), ramp=12)}, [(410, 'susto'), (448, 'medo'), (474, dict(o='meio', b='grade', s=(.02, -10)))], 410, 501, (.0, .80), .62, treme=.9, olhar=[(410, (0, .8, 3.)), (452, None)])
def E1(Q, q):
    linhas_v(Q, q, (-1.7, 1.35), 1.9, -3., 6., 22, 3, .75, '#FFF0D0', .5); visor(Q, q, 14 if q < 440 else 15 if q < 472 else 16, 1); _E1().desenha(Q, q); atrito(Q, q, 405, 505, 0., 6)
    for i, a in enumerate((458, 466, 474)): seta(Q, q, (-.72 + .72 * i * 1.0, .6, 1.95 - .0 * i), a, 499, .34, 180, '#FF6A5A', .06)
# ---------------------------------------------------------------- F1: three wrong ideas
@uma
def _F1(): return papa({483: dict(SG, r=-10, ag=.12), 500: dict(r=-24, cab=-5), 518: dict(r=24, cab=5), 542: dict(r=0, cab=0, ag=.20)}, [(483, 'medo'), (500, 'susto'), (518, 'duvida'), (542, 'confuso')], 483, 576, (.0, .92), .60, treme=.45, olhar=[(483, None), (500, (-1., .2, 2.4)), (518, (1., .2, 2.4)), (542, (0., .0, 2.7))])
def F1(Q, q):
    visor(Q, q, 16 if q < 498 else 17 if q < 534 else 18, 1); _F1().desenha(Q, q); h = (.0, .92, 1.62)
    balao(Q, q, (255, 640), 185, 501, 574, lambda c: fantasma(c, q), h); balao(Q, q, (835, 610), 185, 517, 574, lambda c: moleque(c, q), h); balao(Q, q, (545, 330), 205, 541, 574, lambda c: botao_mau(c, q), h)
# ---------------------------------------------------------------- G1: no floor 22
ZG = lambda q: (0, 0, plano.z_G(q))
@uma
def _G1(): return papa({558: dict(SG, r=0, ag=.22), 600: dict(ag=.16, fr=-8), 640: dict(ag=.30, fr=-4)}, [(558, 'medo'), (612, 'susto')], 558, 677, treme=.7, base=ZG, sombra=0, olhar=[(558, lambda q: (-.2, -.6, plano.z_G(q) + 4.))])
def numeros_vao(Q, q, ks, x=XP, dz=1.35, tam=1.0): [andar_pintado(Q, q, (x, YB - .02, k * 3 + dz), str(k), tam) for k in ks]
def G1(Q, q):
    numeros_vao(Q, q, (19, 20, 21)); linhas_v(Q, q, (-2.3, 1.2), 1.9, 54., 66., 12, 3, .35, '#FFF0D0', .35, 1); visor(Q, q, andar(plano.z_G(q)), 1, plano.z_G(q)); _G1().desenha(Q, q); atrito(Q, q, 558, 640, plano.z_G(q), 3)
    titulo(Q, q, 570, 586, '20', xy=(300, 330), t=250); titulo(Q, q, 586, 610, '21', xy=(300, 330), t=250); titulo(Q, q, 640, 674, 'NO 22!', xy=(540, 330), t=210, cor='#FF6A5A')
# ---------------------------------------------------------------- H1: behind the wall
@uma
def _H1(): return papa({659: dict(SG, r=6, ag=.24), 700: dict(r=-30, cab=-4), 722: dict(r=-62, ag=.14, inc=4), 740: dict(inc=12, ag=.30, r=-40, ramp=3)}, [(659, 'medo'), (694, 'confuso'), (738, 'susto')], 659, 767, treme=.5, olhar=[(659, None), (694, (-1.5, .8, 1.3))])
def H1(Q, q):
    linhas_v(Q, q, (-2.4, 1.35), 1.9, -3., 5., 14, 3, .5, '#FFF0D0', .35); visor(Q, q, 20, 1); _H1().desenha(Q, q); atrito(Q, q, 650, 770, 0., 3)
    if 690 <= q < 736: [grito_t(Q, q, (-1.85, .8, 1.9), a, 738, '?', 260) for i, a in enumerate((706,))]
    if 734 <= q < 762: z = plano.ferro_H(q); [faiscas(Q, q, lambda a, s=s: (XP + s * .5, .66, min(max(plano.ferro_H(a) + 2.4, -2), 4)), 733, 756, 6, 9 + s, (.6, 2.2), (.4, 2.7), 8., 11, .022) for s in (-1, 1)]
# ---------------------------------------------------------------- I1: the iron
def I1(Q, q):
    linhas_v(Q, q, (-2.5, 1.2), 1.9, -3., 6., 20, 5, .5, '#FFF0D0', .40, 1); [faiscas(Q, q, (XP + s * .52, .68, 2.46), 745, 862, 3, 9 + s, (.6, 2.0), (.5, 2.6), 5., 12, .018) for s in (-1, 1)]
    titulo(Q, q, 820, 850, 'SECRET', xy=(540, 330), t=190) if 0 else None
# ---------------------------------------------------------------- I2: both ends of one rope
def I2(Q, q):
    zc, zp = plano.z_I2(q), plano.ferro_I2(q); k = lisa((q - 853) / 22.); Zr = 66.4 + 1.55
    P_ = [(0., YP2, zc + 3.0), (0., YP2, Zr)] + [(RODA[0] + RR * math.cos(a), YP2, Zr + RR * math.sin(a)) for a in np.linspace(0, math.pi, 12)] + [(XP, YP2, zp + 2.6)]; L = [proj(q, p)[0] for p in P_]; d = np.r_[0, np.cumsum([np.hypot(*(b - a)) for a, b in zip(L, L[1:])])]; D_ = d[-1] * k; R = [L[0]]
    for a, b, u, v in zip(L, L[1:], d, d[1:]):
        if D_ >= v: R.append(b)
        elif D_ > u: R.append(a + (b - a) * (D_ - u) / (v - u)); break
    g = pol([tuple(map(float, p)) for p in R], False) if len(R) > 1 else None
    if g: Q.pinta(lambda c: (c.drawPath(g, S(17, '#1A1420')), c.drawPath(g, S(8, '#FFD23E'))))
    A, B_ = proj(q, (0, 0, zc + 1.2)), proj(q, (XP, 0, zp + 1.2)); 
    def caixa_(c, p, w, h, cor): r = ret(float(p[0]) - w, float(p[1]) - h, float(p[0]) + w, float(p[1]) + h, 8); c.drawPath(r, S(15, '#1A1420')); c.drawPath(r, S(7, cor))
    f1, f2 = A[2] / A[1], B_[2] / B_[1]; Q.pinta(lambda c: (caixa_(c, A[0], f1 * 1.15, f1 * 1.55, '#6CE07A'), caixa_(c, B_[0], f2 * .62, f2 * 1.55, '#FF6A5A') if q >= 874 else None))
    numero(Q, q, (7.6, 0, zc + 1.3), 860, 'HIM', 130, '#6CE07A'); numero(Q, q, (-10.4, 0, zp + 1.3), 875, 'IRON', 130, '#FF6A5A')
    seta(Q, q, (7.6, 0, zc + 5.4), 892, 940, 3.2, 0, '#6CE07A', .3); seta(Q, q, (-10.4, 0, zp - 2.8), 892, 940, 3.2, 180, '#FF6A5A', .3)
# ---------------------------------------------------------------- J1, K2: side by side
ZK = lambda q: (0, 0, ZJ + plano.cai_K(q))
@uma
def _J1(): return papa({912: dict(SG, r=10, ag=.0), 940: dict(cab=6, r=-6), 954: dict(E=(.26, .46, -.46), D=(.26, .46, -.46)), 975: dict(r=-46, cab=0, E=(.26, .40, -.62), D=(.26, .40, -.62)), 994: dict(ag=.10, inc=4)}, [(912, 'sorri'), (948, 'feliz'), (974, 'duvida'), (992, 'susto')], 912, 1014, base=lambda q: (0, 0, ZJ), sombra=0, olhar=[(912, None), (972, (XP, .5, ZJ + 1.6))])
def J1(Q, q):
    numeros_vao(Q, q, (9, 11, 12), 0, 2.42, .42) if 0 else None; visor(Q, q, 10, 0, ZJ); _J1().desenha(Q, q)
    grito_t(Q, q, (.05, -.1, ZJ + 2.06), 916, 945, '1 MAN', 88, bal=0); grito_t(Q, q, (.05, -.1, ZJ + 2.06), 945, 974, '+ 1 CAKE', 88, bal=0); numero(Q, q, (XP + .28, .4, ZJ + 2.95), 975, 'HEAVIER', 92, '#FF6A5A', q1=1012); seta(Q, q, (XP, .4, ZJ + 1.0), 984, 1012, 1.0, 180, '#FF6A5A', .10)
@uma
def _K2(): return papa({1086: dict(SG, r=0, ag=.05), 1104: dict(ag=.42, fr=6, ramp=4), 1122: dict(ag=.34)}, [(1086, 'confuso'), (1103, 'susto'), (1124, 'medo')], 1086, 1161, base=ZK, sombra=0, treme=.6, olhar=[(1086, (0, .8, ZJ + 6))])
def K2(Q, q):
    z = plano.cai_K(q); visor(Q, q, andar(ZJ + z), 1 if q > 1103 else 0, ZJ + z); _K2().desenha(Q, q)
    if q > 1106: linhas_v(Q, q, (-2.4, -1.3), .3, ZJ - 5, ZJ + 6, 7, 3, .7, '#FFD0C0', .55, -1); linhas_v(Q, q, (-.9, .9), -.2, ZJ - 5, ZJ + z, 7, 8, .7, '#D0FFD8', .55, 1)
    seta(Q, q, (XP, .3, ZJ + 1.6 - z), 1106, 1150, 1.1, 180, '#FF6A5A', .0); seta(Q, q, (1.0 * 0 + .0, -.2, ZJ - .95 + z), 1112, 1156, 1.1, 0, '#6CE07A', .0); atrito(Q, q, 1104, 1160, ZJ + z, 5)
# ---------------------------------------------------------------- K1: brake one lets go
def K1(Q, q):
    X, Y, Z = RODA; seta(Q, q, (X - .62, -.1, Z + 1.02), 1027, 1062, .42, 150, '#FFD23E', .04); numero(Q, q, (X - .10, -.1, Z + 1.30), 1026, 'BRAKE', 130, q1=1062)
    if q >= 1046: poeira(Q, q, (X - .45, .15, Z + .25), .30, 1046, 2, cont=(1046, 1104), vida=26, cor=('#8A8494', '#B8B2C0', '#DAD4DE'), vz=.9, alfa=.6); poeira(Q, q, (X + .45, .15, Z + .30), .30, 1050, 2, 3, cont=(1050, 1104), vida=26, cor=('#8A8494', '#B8B2C0', '#DAD4DE'), vz=.9, alfa=.6) if 0 else None
    grito_t(Q, q, (X, -.2, Z + 1.0), 1071, 1095, 'SNAP!', 190, '#FF6A5A'); [faiscas(Q, q, (X + s * .44, .12, Z + .2), 1062, 1072, 5, 3 + s, (1., 3.), (0, 6.28), 6., 13, .02) for s in (-1, 1)]
    if 1071 <= q < 1078: p = proj(q, (X, .2, Z + .70))[0]; Q.estrela(float(p[0]), float(p[1]), 420 * (1 - (q - 1071) / 7.), '#FFE9A0', 1., 20, 6, .05)
# ---------------------------------------------------------------- L1: the seesaw
@uma
def _L1():
    f = Ator('filho', [(1143, (0, 0, 0))], {1143: dict(E=(.12, .52, -.62), D=(.12, .52, -.62), r=64, ag=.52, fr=-6), 1212: dict(cab=6), 1238: dict(E=(.70, .1, .55), D=(.70, .1, .50), ag=.20, r=20, ramp=4), 1252: dict(E=(.80, .05, .20), D=(.80, .05, .75)), 1262: dict(E=(.80, .05, .75), D=(.80, .05, .20))}, [(1143, 'sorri'), (1196, 'feliz'), (1222, 'uau'), (1237, 'susto'), (1250, 'feliz')], 1143, 1279, U=.50, sem=3, pes='sentado', Lp=.95, sombra=0, anda=False, base=plano.filho_L)
    p = Ator('paizao', [(1143, (0, 0, 0))], {1143: dict(E=(-.6, .1), D=(.6, .1), r=-60, ag=0), 1160: dict(D=(.66, -.4)), 1176: dict(D=(.60, -.55)), 1190: dict(D=(.66, -.3)), 1206: dict(E=(-.5, .3), D=(.5, .3), ag=.30, inc=-3), 1219: dict(ag=-.05, E=(.62, .1, .7), D=(.62, .1, .7), ramp=4), 1234: dict(ag=.55, E=(-.6, .1), D=(.6, .1), ramp=4), 1246: dict(E=(-.44, .5), D=(.44, .5))}, [(1143, 'feliz'), (1206, 'esperto'), (1219, 'grita'), (1238, 'feliz'), (1252, 'susto')], 1143, 1279, U=.66, sem=5, pes='sentado', Lp=1.0, sombra=0, anda=False, base=lambda q: plano.pai_L(q), olhar=[(1143, None), (1244, lambda q: np.array(plano.filho_L(q)) + [0, 0, .6])]); return f, p
def L1(Q, q):
    f, p = _L1(); p.desenha(Q, q); f.desenha(Q, q); poeira(Q, q, (1.75, -.1, .1), .7, 1237, 10, vida=26, cor=('#E8D0A8', '#F4E4C4', '#FFFFFF')); grito_t(Q, q, (1.2, -.3, 1.95), 1236, 1252, 'BONK!', 130)
    if q >= 1241: P = np.array(plano.filho_L(q)); linhas_v(Q, q, (P[0] - .6, P[0] + .6), .1, P[2] - 2.6, P[2] - .2, 7, 3, .3, '#FFFFFF', .8, 1)
# ---------------------------------------------------------------- M0: one floor from the roof
@uma
def _M0(): return papa({1261: dict(SG, r=-30, ag=.30), 1290: dict(ag=.44, fr=8)}, [(1261, 'susto'), (1290, dict(o='dorme', b='grade', s=(.02, -10)))], 1261, 1325, base=lambda q: (0, 0, plano.z_M0(q)), sombra=0, treme=.8, olhar=[(1261, (-.5, -.5, 66.)), (1290, None)])
def M0(Q, q):
    z = plano.z_M0(q); numeros_vao(Q, q, (19, 20, 21)); linhas_v(Q, q, (-2.3, 1.2), 1.9, 54., 66., 12, 3, .35, '#FFF0D0', .4, 1); visor(Q, q, andar(z), 1, z); _M0().desenha(Q, q); atrito(Q, q, 1261, 1325, z, 6); medida(Q, q, (.95, .2, 65.95), (.95, .2, 63.05), 1287, 1322, '1 FLOOR', t=88, lado=-1)
# ---------------------------------------------------------------- M1: brake two bites
GAR = (.012, .66, .72)
def M1(Q, q):
    for s in (-1, 1): faiscas(Q, q, (GAR[0] + s * .07, GAR[1] - .12, GAR[2] + .30), 1335, 1366, 13, 7 + s, (1.4, 4.6), (.5, 2.64), 6., 14, .020); faiscas(Q, q, (GAR[0] + s * .07, GAR[1] - .12, GAR[2] - .28), 1335, 1362, 6, 17 + s, (1., 3.), (3.4, 6.0), 6., 12, .018)
    if 1335 <= q < 1366: cone_luz(Q, q, (GAR[0], GAR[1] - .1, GAR[2] + .1), .55 + .10 * math.sin(q * 2.1), '#FFB03A', .55)
    grito_t(Q, q, (.02, .2, 1.52), 1336, 1364, 'CRUNCH!', 165); poeira(Q, q, (.0, .5, 1.1), .28, 1348, 2, cont=(1348, 1410), vida=30, cor=('#A8A2B0', '#CFC9D6', '#F0ECF2'), vz=.8, alfa=.5)
    X, Y, Z = RODA; numero(Q, q, (X, .1, Z + .02), 1378, '1', 150, '#FFFFFF') if 0 else None; tique(Q, q, (X, .10, Z), 1384, 1440, .42, False); tique(Q, q, (.02, .45, .72), 1396, 1440, .30, True)
# ---------------------------------------------------------------- N1: the cake does not stop
CB = (PX + .02, .46)
@uma
def _N1():
    K = {1420: dict(SG, r=6, ag=.40), 1448: dict(ag=-.04, pula=.10, ramp=3), 1454: dict(pula=0, ag=.16, ramp=4), 1461: dict(E=(.34, .34, -.05), D=(.34, .34, -.05), ag=-.04, ramp=4), 1474: dict(E=(.50, .30, -.2), D=(.50, .30, -.2), ag=.02), 1497: dict(ag=.34, E=(-.5, .3), D=(.5, .3), ramp=3), 1503: dict(ag=0, E=(-.42, .9), D=(.42, .9), ramp=7)}
    return papa(K, [(1420, 'medo'), (1448, 'susto'), (1455, 'sorri'), (1462, 'susto'), (1478, 'confuso'), (1492, 'medo'), (1498, dict(o='meio', b='falo', s=(.0, -12))), (1522, dict(o='meio', b='linha', s=(.0, -12)))], 1420, 1537, (PX, .80), fala=(1497, 1521), frente=lambda c, s, q: (mao_bolo()(c, s, q) if plano.bolo_N(q)[0] == 'mao' else None, bolo_cabeca(lambda q: q >= 1497, lambda q: min(1, (q - 1497) / 5.))(c, s, q)), olhar=[(1420, None), (1462, lambda q: (CB[0], CB[1], 2.4)), (1498, None)])
def N1(Q, q):
    visor(Q, q, 20 if q < 1440 else 21, 1 if q < 1448 else 0); _N1().desenha(Q, q); f, u = plano.bolo_N(q); U = .60
    if f == 'voa': z = 1.02 + (2.30 - 1.02) * (1.55 * u - .55 * u * u); sprite(Q, q, (CB[0], CB[1], z), U, lambda c: bolo(c, 0, 0, .62, q, 170 * u, chama=False), (-1.2, 1.2, -1.4, 1.2), sombra=0)
    if f == 'teto': sprite(Q, q, (CB[0], CB[1], 2.33), U, lambda c: bolo_teto(c, u), (-1.2, 1.2, -.4, 1.4), sombra=0)
    if f == 'cai': z = 2.30 - .62 * u ** 1.7; sprite(Q, q, (CB[0], CB[1] + .2 * u, z), U, lambda c: bolo(c, 0, 0, .62, q, 180, velas=False), (-1.2, 1.2, -1.4, 1.2), sombra=0)
    grito_t(Q, q, (CB[0] + .42, .4, 2.02), 1474, 1491, 'SPLAT!', 120, '#FF8AB4'); poeira(Q, q, (PX, .5, 1.62), .35, 1498, 7, vida=20, cor=('#FFC0D8', '#FFFFFF', '#FF8AB4'), vz=.8, prof=False)
    if q >= 1448: linhas_v(Q, q, (-.8, .8), .5, .2, 2.3, 8, 4, .3, '#FFFFFF', .5 * max(0, 1 - (q - 1448) / 14.), 1)
# ---------------------------------------------------------------- O1: the weightlifter
@uma
def _O1():
    h = Ator('halt', [(1519, (.20, 1.02))], {1519: dict(E=(.62, .02, .06), D=(.62, .02, .06), r=0, ag=.02), 1548: dict(ag=.10), 1562: dict(ag=0), 1586: dict(cab=6), 1600: dict(ag=.08)}, [(1519, 'orgulho'), (1560, 'feliz'), (1590, 'esperto')], 1519, 1614, U=.70, sem=4, tras=lambda c, s, q: barra(c, s, 1.20), box=(-2.2, 2.2, -4.6, 1.9))
    p = papa({1519: dict(SG, r=14, inc=-10, ag=.06), 1550: dict(inc=-15, ag=.12), 1568: dict(inc=-8, ag=.04), 1588: dict(r=26)}, [(1519, 'medo'), (1540, 'sorri'), (1574, 'feliz')], 1519, 1614, (-.52, .42), .56, olhar=[(1519, None), (1534, (.2, .9, 1.9)), (1560, None)]); return h, p
def O1(Q, q): visor(Q, q, andar(51. - .085 * (q - 1519)), -1); linhas_v(Q, q, (-1.7, 1.35), 1.9, -3., 5., 8, 3, .2, '#FFF0D0', .25, 1); h, p = _O1(); h.desenha(Q, q); p.desenha(Q, q)
# ---------------------------------------------------------------- P1: he gets off early
@uma
def _P1():
    h = Ator('halt', [(1596, (.12, 1.15)), (1614, (.10, 1.30)), (1646, (.06, 3.4), 'lin'), (1664, (.8, 4.9), 'lin')], {1596: dict(E=(-.5, .5), D=(.40, .16, -.02), r=150), 1612: dict(r=180)}, [(1596, 'sorri')], 1596, NQ + 6, U=.66, sem=4, frente=lambda c, s, q: barra_ponta(c, s)); o = NQ; K = {1596: dict(SG, r=30, ag=.02), 1624: dict(cab=5), 1650: dict(r=0, cab=0), 1662: dict(ag=.10, ramp=4)}; A = _KA(o)[o - 30]; K[1666] = dict(ag=.46, ramp=3); K[1674] = dict(A, ramp=6)
    p = papa(K, [(1596, 'sorri'), (1644, 'feliz'), (1658, 'duvida'), (1666, 'susto')], 1596, o + 8, [(1596, (-.62, .55)), (1634, (-.62, .55)), (1660, (PX, PY))], treme=.7 if 0 else .3, olhar=[(1596, (.1, 1.6, 1.6)), (1636, None), (1654, (0, 1.6, 2.2)), (1668, OL_A)]); return h, p
def P1(Q, q):
    h, p = _P1(); s = plano.s_P(q)
    if q >= 1668: linhas_v(Q, q - NQ, (-1.6, 1.35), 1.9, -3., 5., 16, 3, .55, '#FFF0D0', .45 * min(1, (q - 1668) / 12.)) if 0 else None
    visor(Q, q, andar(s), -1 if q < 1612 else 0 if q < 1660 else 1)
    if q < 1660: h.desenha(Q, q)
    p.desenha(Q, q); atrito(Q, q, 1666, NQ + 5)
