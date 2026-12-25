# cena2d.py : the guest who only wanted his TV fixed, one function per scene
from hotel2d import *
NQ = plano.NQ
def hosp(K, caras, q0, q1, p, U=.62, frente=None, **k): return Ator('hosp', [(q0, p)] if isinstance(p, tuple) else p, K, caras, q0, q1, U=U, sem=2, frente=junta(MASC, frente), **k)
def tec(P, K, caras, q0, q1, U=.61, sem=0, nome='tec', frente=None, **k): return Ator(nome, [(q0, P)] if isinstance(P, tuple) else P, K, caras, q0, q1, U=U, sem=sem, frente=junta(oculos, frente), **k)
SERIO = dict(o='lido', b='linha', s=(.026, 14)); CAFE = tem_caneca('E', 1.45)
# ---------------------------------------------------------------- A1 and the end of N2: he leans on 25 tons
PO_A = dict(E=(-.40, .28, -.46), D=(.52, .30, -.90), r=16, inc=5, fr=-7)
def lugar_A(q): return leaf(1.50, -.36, 0., plano.abre_A(q))
@uma
def _A1():
    K = {-30: dict(PO_A), 22: dict(E=(-.30, .42, -.16), cab=-5), 44: dict(E=(-.40, .28, -.46), cab=0), 72: dict(r=6, cab=5), 88: dict(E=(-.52, .34, -.20), inc=3)}
    return hosp(K, [(-30, 'calmo'), (22, dict(o='dorme', b='bico', s=(-.02, -4))), (44, 'calmo'), (72, 'sorri'), (90, 'feliz')], -30, 109, lugar_A, anda=False, frente=CAFE)
def A1(Q, q):
    a = plano.abre_A(q); u = PL - .012 - .13 * (.34) / .605; P = leaf(u + .02, .385, 0, a); rot = borda_rot(a)
    escrito(Q, q, (P[0], P[1], 2.02), '25', .21, '#2A2430', rot=rot, frente=.12); escrito(Q, q, (P[0], P[1], 1.83), 'TONS', .105, '#2A2430', rot=rot, frente=.12)
    _A1().desenha(Q, q); titulo(Q, q, 38, 72, '25 TONS', xy=(540, 330), t=230)
    if q > 58: poeira(Q, q, lambda k: leaf(PL, .3, .05, plano.abre_A(k)), .35, 60, 2, cont=(60, 104), vida=22, cor=('#CFC6C0', '#EDE6E0', '#FFFFFF'), vz=.4, alfa=.5)
# ---------------------------------------------------------------- B1: the TV
BATE = (116, 125, 134)
def soco(q):
    for a in BATE:
        if -6 <= q - a < 0: return math.sin((q - a + 6) / 6. * math.pi / 2)
        if 0 <= q - a < 4: return 0.
    return .35
TVT = lambda q: (.40, .82, 1.13 + .42 * soco(q))
@uma
def _B1():
    K = {91: dict(E=(-.46, .30, -.60), D=(.5, .5, .1), r=48, wD=0), 106: dict(wD=1, ramp=6), 144: dict(wD=0, D=(.62, .20, -.10), E=(-.62, .20, -.10), r=8, inc=-3, ag=.06, ramp=7), 160: dict(cab=8)}
    for a in BATE: K[a - 5] = dict(K.get(a - 5, {}), fr=-5, ramp=3); K[a] = dict(fr=14, ag=.12, ramp=2); K[a + 4] = dict(fr=0, ag=0, ramp=4)
    return hosp(K, [(91, 'confuso'), (108, 'bravo'), (124, 'furia'), (143, 'triste')], 91, 172, (-.42, .86), liD=TVT, olhar=[(91, (.6, .7, .8)), (143, None)])
def B1(Q, q):
    _B1().desenha(Q, q)
    for i, a in enumerate(BATE):
        if a <= q < a + 7: p = proj(q, (.52, .75, 1.12))[0]; Q.estrela(float(p[0]), float(p[1]), (210 + 40 * i) * (1 - (q - a) / 7.), '#FFE9A0', 1., i * 25, 6, .05)
        grito_t(Q, q, ((.95, .42, 1.0)[i], .7, (1.62, 1.86, 2.02)[i]), a, a + 9, ('BONK', 'BONK', 'BONK!')[i], 92 + 22 * i)
    poeira(Q, q, (.62, .95, 1.15), .16, 134, 1, cont=(134, 172), vida=30, cor=('#6A6474', '#8E8898', '#B4AEBC'), vz=.9, alfa=.7)
# ---------------------------------------------------------------- C1, C2: fifteen repairmen
@uma
def _C1():
    T = [tec(lambda q, i=i: plano.fila_C1(i, q), {154: dict(E=(-.40, .10, -.86), D=(.40, .10, -.80), r=90)}, [(154, SERIO)], 154, 247, sem=i * 0 + 1, U=.60, frente=maleta('D')) for i in range(15)]
    h = hosp({154: dict(E=(-.44, .7), D=(.40, .40, .35), r=140), 170: dict(D=(.56, .36, .42)), 186: dict(D=(.40, .40, .35)), 200: dict(r=14, E=(-.62, .30, -.10), D=(.62, .30, -.10), cab=6)}, [(154, 'fala'), (180, 'duvida'), (204, 'confuso')], 154, 247, (-.62, -.62), olhar=[(154, lambda q: (1.5 - .02 * (q - 154), .5, 1.4)), (205, None)]); return T, h
def C1(Q, q):
    T, h = _C1(); pinta(Q, q, T + [h]); titulo(Q, q, 205, 234, '15', xy=(540, 330), t=290)
@uma
def _C2():
    T = [tec(lambda q, i=i: plano.fila_C2(i, q), {229: dict(E=(-.40, .10, -.86), D=(.40, .10, -.80), r=0)}, [(229, SERIO)], 229, 304, sem=1, frente=maleta('E')) for i in range(-4, 5)]
    h = hosp({229: dict(SEG_TV, r=-38), 262: dict(E=(.40, .60, -.36), D=(.40, .60, -.36), fr=8), 274: dict(SEG_TV, fr=0, cab=6), 284: dict(r=-6)}, [(229, 'fala'), (246, 'duvida'), (266, 'bravo'), (284, 'triste')], 229, 304, (.56, -4.45), frente=mao_tv(1.0), olhar=[(229, lambda q: (-.6, -5.2, 1.4)), (282, None)]); return T, h
def C2(Q, q): T, h = _C2(); pinta(Q, q, T + [h])
# ---------------------------------------------------------------- D1: food for a thousand
@uma
def _D1():
    a = tec((-.10, 2.35), {286: dict(E=(-.2, .5, .2), D=(.2, .5, .2), r=50, ag=.05), **{300 + j * 21 - 6: dict(E=(-.3, .3, -.3), D=(.3, .3, -.3), ag=.22, fr=6, ramp=5) for j in range(4)}, **{300 + j * 21: dict(E=(.0, .6, .7), D=(.3, .6, .8), ag=-.04, fr=-4, ramp=3) for j in range(4)}}, [(286, SERIO)], 286, 391, sem=3)
    b = tec((1.02, 2.95), {286: dict(E=(-.3, .5, .3), D=(.3, .5, .3), r=-45), **{319 + j * 21: dict(E=(-.25, .5, -.2), D=(.25, .5, -.2), ag=.16, ramp=3) for j in range(4)}, **{328 + j * 21: dict(E=(-.3, .5, .3), D=(.3, .5, .3), ag=0, ramp=5) for j in range(3)}}, [(286, SERIO)], 286, 391, sem=5)
    h = hosp({286: dict(E=(-.46, .30, -.50), D=(.46, .1, -.8), r=165), 308: dict(r=150), 336: dict(r=24, E=(-.50, .30, -.50), D=(.62, .35, -.10), ramp=9), 362: dict(D=(.60, .30, .10), cab=6)}, [(286, 'duvida'), (318, 'confuso'), (344, 'susto'), (364, 'confuso')], 286, 391, (-.98, -.15), frente=CAFE, olhar=[(286, (.3, 3.4, 1.6)), (342, None)]); return a, b, h
def D1(Q, q):
    a, b, h = _D1(); pinta(Q, q, [a, b])
    for j in range(4):
        P, r = plano.caixa_voa(j, q)
        if P[2] > 0 and (r[1] == 0): escrito(Q, q, (P[0], P[1] - .30, P[2] + .23), 'FOOD', .16, '#FFEFD0')
    [escrito(Q, q, (x, y - .285, j * .47 + .23), 'FOOD', .16, '#FFEFD0') for x, y, n_ in ((1.7, 3.5, 4), (2.4, 3.55, 3)) for j in range(n_)]; h.desenha(Q, q); titulo(Q, q, 348, 387, 'FOR 1,000', xy=(540, 330), t=190)
# ---------------------------------------------------------------- D2: twelve at breakfast
G12 = (('vizinho', 0, 3.7), ('senh', -2.5, 3.7), ('riso2', 2.5, 3.7), ('ruiva', -5., 6.2), ('juiz', 0, 6.2), ('riso1', 5., 6.2), ('corr', -2.5, 8.7), ('xale', 2.5, 8.7), ('riso3', 5., 11.2), ('moderna', -5., 11.2), ('leitor2', 0, 11.2), ('barba', 2.5, 13.7))
@uma
def _D2():
    T = [senta(n_, x + .05, y + 1.0, {373: dict(E=(-.34, .42, -.36), D=(.34, .42, -.36), r=(-1) ** i * 12)}, [(373, ('calmo', 'neutro', 'sorri', 'cansado')[i % 4])], 373, 441, U=.60, sem=i * 3) for i, (n_, x, y) in enumerate(G12)]
    return T, hosp({373: dict(E=(-.48, .30, -.56), D=(.40, .40, -.30), r=150), 398: dict(r=16, ramp=9), 414: dict(D=(.52, .32, .55), cab=5)}, [(373, 'neutro'), (400, 'confuso'), (416, 'duvida')], 373, 441, (-.55, .15), frente=CAFE, olhar=[(373, (0, 6, 1.4)), (400, None)])
def D2(Q, q):
    T, h = _D2(); pinta(Q, q, T)
    for i, (n_, x, y) in enumerate(G12): numero(Q, q, (x + .05, y + .9, 1.98), 388 + i * 2, i + 1, 84 if y < 6 else 66, q1=419)
    h.desenha(Q, q); titulo(Q, q, 420, 441, 'JUST 12', xy=(540, 330), t=200)
# ---------------------------------------------------------------- E1: 110 urinals
@uma
def _E1(): return hosp({423: dict(E=(-.48, .30, -.56), D=(.44, .1, -.85), r=172), 462: dict(cab=6, r=160), 486: dict(r=186, cab=-5), 498: dict(r=8, cab=0, ramp=10), 510: dict(E=(-.36, .46, -.26), D=(.56, .36, -.10), fr=5), 524: dict(cab=7), 536: dict(D=(.60, .34, .08))}, [(423, 'confuso'), (498, 'susto'), (508, dict(o='anel', b='falo', s=(.0, 8, -.05, -10), pu=.026)), (545, 'confuso')], 423, 555, (.16, 1.25), fala=(508, 545), frente=CAFE, olhar=[(423, (0, 9, 1.2)), (498, None), (510, lambda q: (-.15, .7, 1.1)), (520, None)])
def E1(Q, q):
    _E1().desenha(Q, q); n_ = int(round(1 + 109 * lisa((q - 458) / 30.)))
    if 458 <= q < 506: titulo(Q, q, 458, 506, str(n_), xy=(540, 330), t=290)
# ---------------------------------------------------------------- F1, F2: wrong explanations
@uma
def _F1():
    m = Ator('camar', [(537, (-.42, .62))], {537: dict(D=(.42, .30, -.5), E=(.66, .30, -.15), r=24), 556: dict(D=(-.10, .50, .10), E=(.80, .26, .0), cab=-6, fr=5), 568: dict(E=(.86, .2, .2), D=(.62, .2, .5), ag=.10, fr=-4, ramp=4)}, [(537, 'medo'), (548, dict(c='fala', o='anel', pu=.022, s=(-.05, -14))), (567, 'susto')], 537, 590, U=.60, sem=4, fala=(547, 580), frente=espanador('E'), treme=.35)
    h = hosp({537: dict(E=(-.48, .30, -.56), D=(.44, .1, -.85), r=-32), 566: dict(ag=.06, fr=-5)}, [(537, 'neutro'), (560, 'duvida'), (569, 'medo')], 537, 590, (.62, .80), frente=CAFE, olhar=[(537, (-.35, .6, 1.6))]); return m, h
def F1(Q, q): pinta(Q, q, _F1()); balao(Q, q, (330, 400), 215, 560, 590, lambda c: fantasma(c, q), (-.42, .62, 1.86))
@uma
def _F2():
    m = Ator('mens', [(572, (.40, .62))], {572: dict(E=(-.42, .2, -.8), D=(.42, .2, -.8), r=-22), 588: dict(D=(.60, .40, .10), cab=5), 606: dict(E=(-.30, .45, -.42), D=(.62, .30, .30)), 628: dict(E=(-.60, .30, .0), D=(.60, .30, .0), s=.05, cab=-6)}, [(572, 'fala'), (612, dict(c='fala', o='lido')), (640, 'esperto')], 572, 655, U=.60, sem=6, fala=(584, 644))
    h = hosp({572: dict(E=(-.48, .30, -.56), D=(.44, .1, -.85), r=30), 604: dict(cab=6), 634: dict(cab=-6, D=(.36, .42, .30))}, [(572, 'neutro'), (606, 'duvida'), (634, 'confuso')], 572, 655, (-.46, .72), frente=CAFE, olhar=[(572, (.4, .6, 1.6)), (640, None)]); return m, h
def F2(Q, q): pinta(Q, q, _F2()); balao(Q, q, (690, 390), 235, 609, 655, lambda c: chef_fome(c, q), (.40, .62, 1.86))
# ---------------------------------------------------------------- G1, G2: behind a plant
PLA = (.62, -3.55)
@uma
def _G1(): return hosp([(637, 0)] and {637: dict(E=(-.40, .1, -.8), D=(.40, .1, -.8), r=0), 664: dict(E=(-.34, .46, .10), D=(.34, .46, .10), ag=.62, r=-8, ramp=7), 690: dict(ag=.80, cab=5)}, [(637, 'foco'), (662, 'medo'), (688, dict(o='lido', b='linha', s=(-.05, -10)))], 637, 709, [(637, (-.75, -2.75)), (664, (.55, -3.02), 'freio')], olhar=[(637, None), (668, (-.5, -7., 1.4)), (690, None)])
def G1(Q, q): _G1().desenha(Q, q)
@uma
def _G2():
    T = [tec(lambda q, i=i: plano.fila_G2(i, q), {691: dict(E=(-.40, .10, -.86), D=(.40, .10, -.80), r=180)}, [(691, SERIO)], 691, 789, sem=1, frente=maleta('D') if i % 2 else maleta('E')) for i in range(12)]
    h = hosp({691: dict(E=(-.30, .46, .05), D=(.30, .46, .05), ag=.24, r=150), 712: dict(r=196, ag=.34, ramp=6), 740: dict(ag=.40, cab=-5), 764: dict(ag=.50, E=(-.2, .5, .3), D=(.2, .5, .3))}, [(691, 'duvida'), (712, 'susto'), (738, 'medo')], 691, 789, (-.28, -3.12), treme=.5, olhar=[(691, (0, -9., 1.2)), (712, None), (736, (.0, -7., 1.3)), (764, None)]); return T, h
def G2(Q, q): T, h = _G2(); pinta(Q, q, T + [h])
# ---------------------------------------------------------------- H1, H2: the wall opens
@uma
def _H1():
    T = [tec([(771, (x, y - 1.9)), (800 + i, (x, y), 'freio')], {771: dict(E=(-.40, .10, -.86), D=(.40, .10, -.80), r=180), 818: dict(r=180 if i != 1 else 152)}, [(771, SERIO)], 771, 849, sem=1 + i, frente=maleta('D')) for i, (x, y) in enumerate(((-.80, -1.15), (.30, -1.10), (-.62, -2.10), (.14, -2.05)))]
    h = hosp({771: dict(E=(-.34, .46, .10), D=(.34, .46, .10), ag=.34, r=170), 806: dict(ag=.16, r=176, ramp=8)}, [(771, 'medo')], 771, 849, (.86, -3.10), olhar=[(771, (0, 0, 1.4))]); return T, h
def H1(Q, q): T, h = _H1(); pinta(Q, q, T + [h])
@uma
def _H2():
    f = lambda u, v: (lambda q: leaf(u, v, 0, plano.abre_H(q))); T = [tec(f(PL - .42 - i * .56, -.46), {831: dict(E=(.1, .5, -.2), D=(.3, .5, -.2), r=140, wE=0, wD=0), 840: dict(wD=1, wE=1, ramp=5), 846: dict(fr=-12, ag=.18, ramp=4), 900: dict(fr=0, ag=0)}, [(831, SERIO), (844, 'furia'), (900, SERIO)], 831, 926, sem=3 + i, anda=False, liD=lambda q, i=i: leaf(PL - .10 - i * .56, -.06, 1.18, plano.abre_H(q)), liE=lambda q, i=i: leaf(PL - .30 - i * .56, -.06, 1.30, plano.abre_H(q))) for i in range(4)]
    h = hosp({831: dict(E=(-.34, .46, .10), D=(.34, .46, .10), ag=.20, r=176), 872: dict(E=(-.60, .3, .4), D=(.60, .3, .4), ag=-.04, r=160, ramp=6), 898: dict(r=60, E=(-.5, .5, .0), D=(.5, .5, .0))}, [(831, 'medo'), (872, 'susto'), (898, 'uau')], 831, 926, (1.10, -2.80), olhar=[(831, (0, 0, 1.4)), (880, (.4, 3., 1.3))]); return T, h
def H2(Q, q):
    a = plano.abre_H(q); u = PL - .012 - .13 * (.34) / .605; P = leaf(u + .02, .385, 0, a); rot = borda_rot(a)
    if q > 856: escrito(Q, q, (P[0], P[1], 2.02), '25', .21, '#2A2430', rot=rot, frente=.12); escrito(Q, q, (P[0], P[1], 1.83), 'TONS', .105, '#2A2430', rot=rot, frente=.12)
    T, h = _H2(); pinta(Q, q, T + [h]); poeira(Q, q, lambda k: leaf(PL, .3, .05, plano.abre_H(k)), .5, 846, 3, cont=(846, 902), vida=24, cor=('#CFC6C0', '#EDE6E0', '#FFFFFF'), vz=.5, alfa=.55); titulo(Q, q, 899, 926, 'STEEL?!', xy=(540, 330), t=200)
# ---------------------------------------------------------------- I1, I2: what is behind it
@uma
def _I1(): return hosp({908: dict(E=(-.44, .1, -.8), D=(.44, .1, -.8), r=170), 930: dict(r=14, E=(-.64, .24, .05), D=(.64, .24, .05), ramp=9), 948: dict(E=(-.74, .14, .35), D=(.74, .14, .35), ag=.06), 962: dict(cab=7)}, [(908, 'uau'), (930, 'susto'), (950, 'uau')], 908, 979, (.05, 1.95), olhar=[(908, (0, 9., 1.6)), (930, None)])
def I1(Q, q):
    _I1().desenha(Q, q); n_ = int(round(1100 * lisa((q - 934) / 26.)))
    if 938 <= q < 979: titulo(Q, q, 938, 979, f'{n_:,}', xy=(540, 330), t=240)
JAN = (1.45, 2.80, 1.62)
@uma
def _I2():
    t = tec((-2.25, 1.0), {961: dict(E=(-.36, .46, -.30), D=(.36, .50, -.24), r=62), 975: dict(D=(.50, .50, -.10)), 986: dict(D=(.30, .50, -.30))}, [(961, SERIO)], 961, 1054, sem=2)
    h = hosp({961: dict(E=(-.42, .3, -.5), D=(.42, .5, .2), r=172, wD=0), 992: dict(wD=1, ramp=6), 1020: dict(wD=0, D=(.42, .52, .20), r=20, ramp=9), 1036: dict(cab=6)}, [(961, 'sorri'), (1008, 'confuso'), (1024, 'duvida'), (1036, 'confuso')], 961, 1054, (1.98, 2.45), liD=lambda q: (1.72, 2.86, 1.55 + .06 * math.sin(q * .9)), olhar=[(961, JAN), (1022, lambda q: (2.3, 2.0, 1.7)), (1036, None)]); return t, h
def I2(Q, q):
    t, h = _I2(); pinta(Q, q, [t, h])
    if q >= 1019: s = h; f = h.m; p = f.p0 + f.M @ (h.Hc + np.array(h.J['D'])); k = f.D * .062; g = el(float(p[0]), float(p[1]) - k * .8, k, k); Q.pinta(lambda c: (c.drawPath(g, cheio('#5EB05A')), c.drawPath(g, S(k * .35))))
    titulo(Q, q, 1022, 1050, 'PAINT?!', xy=(540, 330), t=210)
# ---------------------------------------------------------------- J1: a place to hide
@uma
def _J1():
    R = dict(E=(-.6, .2, .5), D=(.6, .2, .5)); T = [
        Ator('riso1', [(1036, (-3.0, .1)), (1092, (-1.72, 2.05)), (1164, (-1.72, 2.05))], {1036: dict(R), 1100: dict(E=(-.24, .46, .1), D=(.24, .46, .1), ag=.12, r=6)}, [(1036, 'grita'), (1100, 'medo')], 1036, 1164, U=.62, sem=1, treme=.4),
        Ator('juiz2', [(1036, (2.6, -.1)), (1086, (1.92, 2.15)), (1164, (1.92, 2.15))], {1036: dict(R), 1094: dict(E=(-.24, .46, .1), D=(.24, .46, .1), ag=.30, r=-10)}, [(1036, 'susto'), (1094, 'medo')], 1036, 1164, U=.62, sem=3, treme=.4),
        Ator('leitor', [(1036, (.45, 1.75)), (1070, (-.30, 1.72)), (1100, (.12, 1.72)), (1109, (.12, 1.62, -.62)), (1164, (.12, 1.62, -.62))], {1036: dict(R), 1104: dict(E=(-.36, .30, .5), D=(.36, .30, .5), ag=.1, r=0, ramp=6), 1138: dict(ag=.5, ramp=4), 1152: dict(ag=.1)}, [(1036, 'susto'), (1104, 'medo')], 1036, 1164, U=.62, sem=5, treme=.4),
        Ator('leitor2', [(1036, (-.7, -.35)), (1072, (.9, -.55)), (1108, (-.62, -.45)), (1164, (-.55, -.40))], {1036: dict(R), 1112: dict(E=(-.30, .40, .35), D=(.30, .40, .35), ag=.10, r=8)}, [(1036, 'grita'), (1112, dict(o='fecho', b='onda', s=(-.03, -20)))], 1036, 1164, U=.62, sem=7, treme=.3, frente=lambda c, s, q: abajur_c(c, s, q) if q >= 1106 else None)]
    return T
def abajur_c(c, s, q):
    """lampshade on the head"""
    p = s.p; c.save(); c.rotate((p.ang or 0) * .6); g = pol([(-.34, -.62), (.34, -.62), (.60, .02), (-.60, .02)]); c.drawPath(g, F('#3EB88A', 1, gl((-.6, 0), (.6, 0), ['#8AF0C4', '#3EB88A', '#1E7A58'], None))); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawLine(x * .57, -.62, x, .02, S(.02, '#1E7A58')) for x in (-.40, -.13, .13, .40)]; c.drawLine(-.7, -.02, .7, -.02, S(.08, '#FFD23E')); c.restore(); c.drawPath(g, S(E)); c.restore()
def J1(Q, q): pinta(Q, q, _J1()); titulo(Q, q, 1059, 1088, 'COLD WAR', xy=(540, 330), t=180); titulo(Q, q, 1120, 1152, 'HIDE!', xy=(540, 330), t=240)
# ---------------------------------------------------------------- J2, L3: the hill cut open
Zb = (-7.55, -12.75, -18.2)
def morador(Q, q, nome, x, y, z, U, cara, sem, danca=False, q0=1146, q1=1498, oc=False):
    a = _mor(nome, x, y, z, U, cara, sem, danca, q0, q1, oc); a.desenha(Q, q)
@lru_cache(None)
def _mor(nome, x, y, z, U, cara, sem, danca, q0, q1, oc):
    K = {q0: dict(E=(-.42, .5), D=(.42, .5), r=(-1) ** sem * 18)}
    if danca:
        for a in range(q0 + sem % 7, q1, 14): K[a] = dict(E=(-.64, .2, .55), D=(.64, .2, .1), ag=.12, inc=6, ramp=5); K[a + 7] = dict(E=(-.64, .2, .1), D=(.64, .2, .55), ag=-.02, inc=-6, ramp=5)
    return Ator(nome, [(q0, (x, y, z))], K, [(q0, cara)], q0, q1, U=U, sem=sem, sombra=0, frente=oculos if oc else None)
FESTA = (('riso2', 3.4, 1.0), ('noiva', 5.0, .8), ('magn', 6.6, 1.1), ('moderna', 8.2, .8), ('riso1', 9.8, 1.0), ('ruiva', 11.3, .9))
def _hill(Q, q, festa):
    for i, (n_, x, z) in enumerate((('tec', -9.4, Zb[0]), ('tec', -2.0, Zb[0]), ('tec', -7.0, Zb[1]), ('tec', -2.9, Zb[1]), ('tec', -9.2, Zb[2]), ('tec', -1.2, Zb[2]), ('tec', 6.8, Zb[2]))): morador(Q, q, n_, x, .7, z + .1, 1.22, 'foco', i, oc=True)
    if festa: [morador(Q, q, n_, x, y, Zb[1] + .1, 1.35, 'feliz', i + 3, True, 1422, 1498) for i, (n_, x, y) in enumerate(FESTA)]
def J2(Q, q):
    _hill(Q, q, False); seta(Q, q, (0., -.5, .9), 1166, 1201, 5.4, 180, '#FF4A3A', .35)
def L3(Q, q):
    _hill(Q, q, True); grito_t(Q, q, (7.1, -.4, -4.6), 1433, 1455, 'PARTY!', 150); moldura_v(Q, q, (-13.6, -.1, -19.), (13.6, -.1, -2.0), 1458, 1498); titulo(Q, q, 1470, 1498, 'BUNKER', xy=(540, 330), t=230, cor='#FF6A5A')
# ---------------------------------------------------------------- K1, K2: thirty years
@uma
def _K1():
    a = tec((1.62, 1.02), {1183: dict(D=(.20, .52, .30), E=(-.44, .3, -.4), r=-6), **{1190 + k * 10: dict(D=((.34, .55, .28) if k % 2 else (.02, .55, .22)), ramp=8) for k in range(4)}, 1236: dict(D=(.30, .46, .58), cab=6), 1246: dict(E=(-.56, .36, .30))}, [(1183, SERIO), (1240, dict(o='lido', b='sorriso', s=(-.02, 4)))], 1183, 1266, sem=2, U=.64, frente=concha('D', .72))
    b = tec([(1183, (3.6, -.55)), (1258, (2.62, -.35), 'lin'), (1266, (2.55, -.35))], {1183: dict(E=(.24, .46, -.50), D=(.24, .46, -.50), r=-60)}, [(1183, SERIO)], 1183, 1266, sem=4, U=.62, frente=pilha_latas(5)); return a, b
def K1(Q, q): pinta(Q, q, _K1()); poeira(Q, q, (1.55, .35, 1.35), .28, 1183, 1, cont=(1183, 1266), vida=34, cor=('#FFFFFF', '#F4F0F2', '#FFE8D8'), vz=1.1, alfa=.5)
MX = lambda q, s: (s * .78, .22, 1.18 + .42 * max(0, math.sin((q - 1250) * .33)) ** 2)
@uma
def _K2(nome, q0, q1): return [tec((s * 1.12, .42), {1248: dict(E=(-.3, .5, -.2), D=(.3, .5, -.2), r=-s * 62, wE=1, wD=1)}, [(1248, SERIO)], 1248, 1321, sem=2 + s, U=.63, nome=nome, liE=lambda q, s=s: (MX(q, s)[0], .22 + s * .16, MX(q, s)[2]), liD=lambda q, s=s: (MX(q, s)[0], .22 - s * .16, MX(q, s)[2])) for s in (-1, 1)]
def K2(Q, q):
    pinta(Q, q, _K2('tec' if q < 1290 else 'tec_v', 0, 0)); u = max(0, math.sin((q - 1250) * .33)) ** 2; lencol(Q, q, MX(q, -1), MX(q, 1), .10 + .34 * u)
    for s in (-1, 1): poeira(Q, q, (s * 1.12, .3, 1.55), .42, 1288, 9, vida=18, cor=('#FFFFFF', '#EDE8F2', '#D8D0E4'), vz=.6, prof=False)
    if 1262 <= q < 1321: titulo(Q, q, 1262, 1321, str(1962 + int(round(30 * lisa((q - 1268) / 34.)))), xy=(540, 330), t=250)
# ---------------------------------------------------------------- L1, L2: the ballroom
def par_danca(n1, n2, x, y, sem, q0, q1, U=.60):
    w = .055; c = lambda q: (x + .28 * math.sin(q * .045 + sem), y + .22 * math.cos(q * .045 + sem * 2)); R_ = []
    for k, (n_, U_) in enumerate(((n1, U), (n2, U * .97))):
        f = lambda q, k=k: (c(q)[0] + .36 * math.cos(q * w + sem + k * math.pi), c(q)[1] + .36 * math.sin(q * w + sem + k * math.pi), 0.); K = {a: dict(r=math.degrees(math.atan2(-math.cos(a * w + sem + k * math.pi), math.sin(a * w + sem + k * math.pi))) % 360, ramp=4) for a in range(q0, q1, 4)}; ant = None
        for a in sorted(K): r = K[a]['r']; r = r if ant is None else ant + (r - ant + 180) % 360 - 180; K[a]['r'] = r; ant = r
        K[q0].update(E=(-.62, .42, -.02), D=(.50, .46, -.20)); R_.append(Ator(n_, f, K, [(q0, 'feliz' if (k + sem) % 2 else 'sorri')], q0, q1, U=U_, sem=sem + k, anda=False))
    return R_
PARES = (('noivo', 'noiva', -1.15, 2.3), ('riso2', 'moderna', 1.25, 2.9), ('magn', 'ruiva', .1, 4.7), ('riso1', 'senh', -2.7, 5.2), ('juiz', 'roxa', 2.9, 5.6), ('vizinho', 'aero2', -1.3, 7.4), ('riso3', 'xale', 1.6, 7.8), ('leitor', 'tia', -3.8, 8.6), ('dumont', 'aero3', 4.2, 8.8), ('padrinho', 'moderna', .2, 10.2))
@uma
def _L1(): return sum([par_danca(a, b, x, y, i * 2 + 1, 1303, 1387) for i, (a, b, x, y) in enumerate(PARES[:7])], []) + [hosp({1303: dict(E=(-.48, .30, -.56), D=(.44, .1, -.85), r=6), 1340: dict(D=(.60, .34, .10), cab=6)}, [(1303, 'neutro'), (1340, 'confuso')], 1303, 1387, (.18, 1.0), frente=CAFE)]
def L1(Q, q): T = _L1(); pinta(Q, q, T[:-1]); confete(Q, q, 1300, (0, 3.4, 2.4), 60, dur=120); T[-1].desenha(Q, q)
@uma
def _L2(): return sum([par_danca(a, b, x * 1.05, y + .4, i * 2 + 1, 1369, 1440) for i, (a, b, x, y) in enumerate(PARES)], []) + sum([par_danca('riso2', 'ruiva', x, y, i * 3 + 2, 1369, 1440) for i, (x, y) in enumerate(((-4.6, 3.0), (4.8, 3.2)))], [])
def L2(Q, q):
    pinta(Q, q, _L2()); n_ = int(round(1000 + 8000 * lisa((q - 1380) / 34.) // 100 * 100))
    if 1380 <= q < 1434: titulo(Q, q, 1380, 1434, 'THOUSANDS', xy=(540, 330), t=165)
# ---------------------------------------------------------------- M1: so, my TV?
@uma
def _M1():
    T = [tec((x, y), {1480: dict(E=(-.30, .40, -.42), D=(.30, .40, -.42), r=-40 + 14 * i)}, [(1480, SERIO)], 1480, 1528, sem=i * 3 + 1, U=.64 if i == 0 else .62) for i, (x, y) in enumerate(((.78, -2.10), (.98, -1.10), (.25, -.65)))]
    h = hosp({1480: dict(SEG_TV, r=36), 1498: dict(E=(.42, .52, -.40), D=(.42, .52, -.40), cab=-6), 1516: dict(cab=5)}, [(1480, dict(c='fala', s=(-.04, -14))), (1513, dict(o='anel', b='sorriso', s=(-.05, -10), pu=.036))], 1480, 1528, (-.30, -2.55), fala=(1490, 1514), frente=mao_tv(.92, .06), olhar=[(1480, (.8, -2.1, 1.6))]); return T, h
def M1(Q, q): T, h = _M1(); pinta(Q, q, T + [h])
# ---------------------------------------------------------------- N1: never fixed
@uma
def _N1(): return hosp({1510: dict(E=(-.30, .46, -.42), D=(.24, .50, -.10), r=58, ag=.40), 1532: dict(D=(.10, .52, .16)), 1544: dict(D=(.30, .46, -.30))}, [(1510, 'sorri'), (1536, 'feliz')], 1510, 1556, (-.55, .55), olhar=[(1510, (.55, .7, .75))], frente=pipoca())
def pipoca():
    def f(c, s, q):
        x, y = mao_de(s, 'E'); x += .12; g = pol([(x - .24, y - .30), (x + .24, y - .30), (x + .17, y + .22), (x - .17, y + .22)]); c.drawPath(g, F('#FFFFFF')); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawLine(x + u, y - .4, x + u * .7, y + .3, S(.07, '#E2403E')) for u in (-.21, -.07, .07, .21)]; c.restore(); c.drawPath(g, S(E)); [(c.drawPath(el(x + a, y - .33 + b, .075, .065), F('#FFF4C8')), c.drawPath(el(x + a, y - .33 + b, .075, .065), S(.022))) for a, b in ((-.17, 0), (-.05, -.05), (.08, -.02), (.18, .01), (.01, .03))]
    return f
def N1(Q, q):
    P = lambda t, dz: (.52 + .17 * math.sin(t * .13), .64, .72 + dz + .03 * math.sin(t * .21))
    for k, (dz, cr) in enumerate(((.06, TRUTA), (-.09, ROSAP))): t = q + k * 26; nada(Q, q, P(t, dz), .135, 1 if math.cos(t * .13) > 0 else -1, 0, cor=cr)
    bolhas(Q, q, (.40, .63, .55), 1500, 1560, 14, 3, .05, .36, 26, .014); _N1().desenha(Q, q)
# ---------------------------------------------------------------- N2: he knocks on every wall, and leans on 25 tons again
KN = (1571, 1580, 1589)
def bate_N(q):
    for a in KN:
        if -5 <= q - a < 0: return math.sin((q - a + 5) / 5. * math.pi / 2)
        if 0 <= q - a < 3: return 0.
    return .3
@uma
def _N2():
    A_ = plano.A0; P1 = leaf(1.95, -.62, 0, A_); K = {1538: dict(E=(-.34, .28, -.34), D=(.44, .1, -.85), r=70, wD=0), 1562: dict(wD=1, r=74, cab=8, ramp=6), 1592: dict(wD=0, ramp=4), 1594: dict(PO_A, ramp=8)}
    return hosp(K, [(1538, 'foco'), (1566, 'duvida'), (1590, 'confuso'), (1602, 'calmo')], 1538, NQ + 8, [(1538, (-.88, -2.35)), (1562, P1[:2], 'freio'), (1590, P1[:2]), (1608, leaf(1.50, -.36, 0, A_)[:2], 'freio')], frente=CAFE, anda=False, liD=lambda q: leaf(1.75, -.04 - .26 * bate_N(q), 1.42, A_), olhar=[(1538, None), (1561, lambda q: (.6, -2.6, 1.5)), (1594, None)])
def N2(Q, q):
    a = plano.A0; u = PL - .012 - .13 * (.34) / .605; P = leaf(u + .02, .385, 0, a); rot = borda_rot(a); escrito(Q, q, (P[0], P[1], 2.02), '25', .21, '#2A2430', rot=rot, frente=.12); escrito(Q, q, (P[0], P[1], 1.83), 'TONS', .105, '#2A2430', rot=rot, frente=.12); _N2().desenha(Q, q)
    for i, k in enumerate(KN): W = leaf(1.15 + .1 * i, -.05, 2.05 + .10 * i, a); grito_t(Q, q, W, k, k + 9, 'DONG', 110 + 16 * i)
