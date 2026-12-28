# cena2d.py : the groom who stole an ashtray, one function per scene
from cinzeiro2d import *
NQ = plano.NQ; HY = plano.HY; GX, BX = -XC1, -XJ1; GC = (GX, HY, 1.28); BC = (BX, HY, 1.22); MAE = 'EXAVITQu4vr4xnSDxMaL'
SEG2 = dict(E=(.26, .56, -.50), D=(.26, .56, -.50))                 # both hands in front of the chest
CRZ = dict(E=(.16, .36, -.40), D=(.16, .36, -.40))                  # crossed arms
ALTO = (0., 0., -3., .13)                                          # hat with the ashtray under it: too high, a bit crooked
def bamba(q, d=0.): return (.012 * math.sin(q * .5), 0., -4. + 5. * math.sin(q * .33 + d), .13)
def pinta2(Q, q, A, **k):
    L = []
    for a in A:
        i = int(np.clip(q - a.q0, 0, a.n - 1)); W = a.W[i] + (np.array(a.base(q), float) if a.base else 0); L.append((-proj(q, W)[1], len(L), a))
    for _, _, a in sorted(L, key=lambda x: x[:2]): a.desenha(Q, q, **(dict(k, frente=.55) if a.nome == 'gnv' and a.pes == 'sentado' else k))
def suores(Q, q, s, L, r=1.):
    for q0, X, Y in L:
        t = (q - q0) % 46
        if q >= q0: a = s.m.p0 + s.m.M @ (s.Hc + np.array([X, Y + .010 * t])); Q.pinta(lambda c: (c.save(), c.translate(*map(float, a)), c.scale(s.m.D, s.m.D), gota(c, 0, 0, 1.25 * r, min(1, t / 5., (46 - t) / 8.)), c.restore()))
SUOR = [(-20, -.36, .02), (-4, .40, .06), (12, .30, -.06)]
def gente(q0, q1, L, U=.55, **k):
    """passengers: (name, x, row, turn, faces, keys)"""
    return [senta(n, x, FIL(r), dict({q0: dict(E=(-.4, .8), D=(.4, .8), r=g)}, **(K or {})), c, q0, q1, U=U, sem=i * 5 + 1, **k) for i, (n, x, r, g, c, K) in enumerate(L)]
# ---------------------------------------------------------------- A1: the bride, the groom, the ashtray
@uma
def _A1():
    g = senta_n('gnv', GX, HY, {-30: dict(SEG2, r=14, inc=2, cab=-3), 26: dict(cab=5, r=4), 52: dict(r=20, inc=5, cab=-5, ramp=5), 70: dict(E=(.20, .60, -.34), D=(.20, .60, -.34), r=10, inc=0, cab=0), 96: dict(E=(.26, .52, -.58), D=(.26, .52, -.58), r=22, inc=7, ag=.06, ramp=5), 120: dict(cab=-6)}, [(-30, 'medo'), (30, 'duvida'), (52, 'susto'), (72, 'medo'), (94, 'susto'), (108, dict(o='anel', b='grade', s=(-.03, -14), pu=.022))], -30, 138, sem=2, meio=mao_cinz(1.0), olhar=[(-30, (-.4, .5, 1.3)), (28, BC), (56, (-.3, .5, 1.35)), (74, (GX, 1.75, .85)), (92, BC), (112, (-.4, .5, 1.3))])
    b = noiva_s(BX, HY, {-30: dict(E=(.10, .52, -.20), D=(.30, .40, -.62), r=-6, cab=8), 16: dict(E=(.10, .52, -.16), ramp=4), 22: dict(E=(.10, .52, -.22), ramp=4), 44: dict(CRZ, r=10, cab=0, inc=-2), 84: dict(r=-14, cab=-5), 100: dict(r=20)}, [(-30, 'bravo'), (20, 'furia'), (46, 'bravo'), (90, 'duvida'), (112, 'bravo')], -30, 138, frente=relogio_p('E'), olhar=[(-30, (BX - .05, 1.8, 1.0)), (42, (-.6, .4, 1.3)), (84, (-2.1, 1.8, 1.25)), (100, GC)])
    return [b, g] + gente(-30, 138, [('gordo', GX - .02, 0, 6, [(-30, 'cansado'), (60, 'bravo')], None), ('s_corr', BX, 0, -8, [(-30, 'neutro')], None)])
def A1(Q, q): T = _A1(); pinta2(Q, q, T, frente=.10); suores(Q, q, T[1], SUOR); cintila(Q, q, lambda q: (GX, 1.72, .92), 74, 112, .20, 4, tam=.05)
# ---------------------------------------------------------------- B1: who would miss it?
PG = plano.PEGA
@uma
def _B1():
    puxa = lambda q: np.array(CIN) + (-.10, -.07, .0) + (np.array([-.02, -.03, 0]) * math.sin(q * 1.1) if PG - 16 < q < PG else 0); puxb = lambda q: np.array(CIN) + (.12, -.07, -.02) + (np.array([.02, -.03, 0]) * math.sin(q * 1.1) if PG - 16 < q < PG else 0)
    return [AtorN('gnv', [(120, (-1.05, -.75)), (152, (-.50, -.62))], {120: dict(E=(-.42, .9), D=(.42, .9), r=60), 150: dict(r=48), 160: dict(D=(.46, .24), r=60, cab=6), 184: dict(wE=1, wD=1, r=52, fr=8, ramp=6), PG - 3: dict(ag=.10, inc=4), PG: dict(wE=0, wD=0, ag=0, inc=-7, fr=0, r=14, ramp=4, **SEG2), 220: dict(E=(.24, .52, -.42), D=(.24, .52, -.42), r=4, inc=0), 232: dict(r=-26, cab=-5)}, [(120, 'neutro'), (152, 'duvida'), (172, 'esperto'), (186, 'foco'), (PG - 8, dict(o='fecho', b='grade', s=(.03, 18))), (PG, 'uau'), (220, 'esperto'), (238, 'sorri')], 120, 249, U=.62, sem=2, liE=puxa, liD=puxb, meio=mao_cinz(1.0, quando=lambda q: q >= PG), olhar=[(120, SIN), (168, (.40, -.72, 1.05)), (PG, (-.5, -1.1, 1.0)), (222, (-1.6, -2., 1.4)), (236, (.6, -2.6, 1.4))])]
def B1(Q, q):
    _B1()[0].desenha(Q, q, frente=.30)
    if PG <= q < PG + 8: p, z, f = proj(q, CIN); Q.estrela(float(p[0]), float(p[1]), 330 * (1 - (q - PG) / 8.), '#FFFFFF', 1., q * 20, 7, .05)
    poeira(Q, q, (CIN[0], CIN[1] - .05, CIN[2]), .22, PG, 8, vida=20, cor=('#A8A2B0', '#C8C2D0', '#E8E4EC'), vz=.5, seed=2, alfa=.6)
# ---------------------------------------------------------------- C1: a vital part is missing
@uma
def _C1():
    g = senta_n('gnv', GX, HY, {231: dict(SEG2, r=10), 300: dict(cab=5), 324: dict(E=(.24, .40, -.62), D=(.24, .40, -.62), ag=.10, inc=4, ramp=5)}, [(231, 'medo'), (268, 'susto'), (318, 'medo'), (330, dict(o='anel', b='grade', s=(-.03, -14), pu=.020))], 231, 359, sem=2, meio=mao_cinz(.95), olhar=[(231, (.16, 1.3, 1.4)), (326, (GX, 1.7, .8)), (342, (-.3, -1.2, 1.4))])
    b = noiva_s(BX, HY, {231: dict(CRZ, r=20), 278: dict(E=(-.60, -.10), D=(.55, -.10), ramp=5), 300: dict(cab=-6), 330: dict(E=(-.50, .4), D=(.50, .4))}, [(231, 'bravo'), (276, 'furia'), (322, 'susto')], 231, 359, olhar=[(231, (.16, 1.3, 1.4))])
    c = Ator('comte', [(231, (.16, 1.30))], {231: dict(E=(.16, .34, .02), D=(.44, .8), r=-34), 262: dict(D=(.66, -.10), cab=4), 280: dict(D=(.60, .16), cab=-4), 312: dict(D=(.70, -.34), inc=3, ramp=5), 332: dict(D=(.54, .3), cab=5)}, [(231, 'fala'), (276, 'triste'), (300, 'fala'), (336, 'triste')], 231, 359, U=.62, sem=4, frente=microf('E'), fala=(244, 340), olhar=[(231, (-.7, 2.2, 1.3)), (300, (.2, -1.8, 1.4)), (322, (-.7, 2.2, 1.3))])
    V = (.16, 1.3, 1.4); return [b, g, c] + gente(231, 359, [('gordo', GX, 0, 16, [(231, 'neutro'), (282, 'bravo'), (322, 'susto')], None), ('s_corr', BX, 0, 20, [(231, 'neutro'), (320, 'medo')], None), ('senh', XC1, 0, -14, [(231, 'sorri'), (284, 'confuso'), (326, 'susto')], None), ('guri', XJ1, 0, -20, [(231, 'neutro'), (320, 'uau')], None)], olhar=[(231, V)])
def microf(lado):
    def f(c, s, q): x, y = mao_de(s, lado); g = ret(x - .055, y - .24, x + .055, y + .12, .04); c.drawPath(g, F('#3A3650')); c.drawPath(g, S(.032)); g = el(x, y - .25, .09, .085); c.drawPath(g, F('#8E98A8')); c.drawPath(g, S(.032)); c.drawPath(cur([(x, y + .12), (x - .04, y + .5), (x + .10, y + .9), (x + .02, y + 1.3)]), S(.035))
    return f
def C1(Q, q): T = _C1(); pinta2(Q, q, T, frente=.10); suores(Q, q, T[1], SUOR)
# ---------------------------------------------------------------- D1: it's a wing
@uma
def _D1():
    m = Ator('gordo', [(341, (-.22, 2.86)), (360, (-.30, 2.62))], {341: dict(E=(-.44, .36), D=(.44, .36), r=-6, fr=10), 362: dict(D=(.62, -.26), inc=-3, ramp=5), 384: dict(D=(.66, -.10), cab=5), 396: dict(D=(.68, -.40), E=(-.62, -.10), inc=4, ramp=5), 412: dict(D=(.70, -.22), cab=-5)}, [(341, 'duvida'), (356, 'fala'), (378, 'esperto'), (396, 'uau'), (414, 'medo')], 341, 438, U=.60, sem=4, fala=(356, 426), olhar=[(341, (-1.1, 1.9, 1.3)), (392, (-2.2, 2.0, 1.25)), (412, (-.3, .5, 1.4))])
    g = senta_n('gnv', GX, HY, {341: dict(E=(.24, .40, -.62), D=(.24, .40, -.62), r=2), 372: dict(cab=7), 404: dict(cab=-3, inc=3), 418: dict(ag=.08), 424: dict(ag=0), 430: dict(ag=.08)}, [(341, 'medo'), (372, 'confuso'), (398, dict(o='anel', b='dentes', s=(-.05, -10), pu=.022))], 341, 438, sem=2, meio=mao_cinz(.95), olhar=[(341, (-.3, .5, 1.4)), (366, (-.3, 2.5, 1.5)), (398, (-.3, .4, 1.4))])
    b = noiva_s(BX, HY, {341: dict(CRZ, r=10), 388: dict(E=(-.52, .1), D=(.5, .3), ramp=5)}, [(341, 'bravo'), (370, 'duvida'), (396, 'susto')], 341, 438, olhar=[(341, (-.3, .5, 1.4)), (366, (-.3, 2.5, 1.5)), (398, (-2.2, 1.9, 1.2))]); return [m, b, g]
def D1(Q, q): T = _D1(); pinta2(Q, q, T, frente=.10); suores(Q, q, T[2], SUOR); balao(Q, q, (760, 300), 190, 388, 432, lambda c: (c.scale(.86, .86), aviao_ic(c)), (-.28, 2.6, 1.72))
# ---------------------------------------------------------------- E1: he's walking home
@uma
def _E1():
    K = {420: dict(E=(-.40, .30), D=(.40, .30), r=14, inc=0), 452: dict(E=(.10, .52, -.26), D=(.44, .46, -.10), ramp=5)}
    for a in (462, 478, 493): K[a] = dict(D=(.06, .54, -.24), ag=.05, cab=4, ramp=3); K[a + 7] = dict(D=(.46, .46, -.08), ag=0, cab=0, ramp=4)
    K[505] = dict(E=(-.42, .62), D=(.58, -.26), cab=-5, inc=2, ramp=5); K[522] = dict(D=(.66, -.40), cab=5); K[538] = dict(CRZ, cab=0)
    b = noiva_s(BX, HY, K, [(420, 'bravo'), (450, 'furia'), (500, dict(o='lido', b='falo', s=(.030, 18))), (538, 'orgulho')], 420, 552, fala=(503, 540), olhar=[(420, (-.6, .4, 1.3)), (450, (BX, 1.7, .9)), (500, (-.75, .5, 1.32))])
    g = senta_n('gnv', GX, HY, {420: dict(E=(.24, .40, -.62), D=(.24, .40, -.62), r=0), 446: dict(r=-14, inc=5), 462: dict(ag=.10, ramp=3), 478: dict(ag=.18, ramp=3), 493: dict(ag=.28, ramp=3), 512: dict(cab=-6)}, [(420, 'medo'), (450, 'susto'), (480, 'medo'), (512, dict(o='anel', b='bico', s=(-.05, -16), pu=.018))], 420, 552, sem=2, meio=mao_cinz(.95), olhar=[(420, (-.4, .5, 1.3)), (446, (BX, 1.8, 1.05)), (504, BC)]); return [b, g]
def E1(Q, q):
    T = _E1(); pinta2(Q, q, T, frente=.10); suores(Q, q, T[1], SUOR)
    for a in (463, 479, 494):
        if a <= q < a + 6: p, z, f = proj(q, (BX - .02, 1.80, 1.0)); Q.estrela(float(p[0]), float(p[1]), 210 * (1 - (q - a) / 6.), '#FFE07A', 1., q * 20, 6, .05)
# ---------------------------------------------------------------- F1: under the hat
S0, P0, B0 = plano.SOBE, plano.POE, plano.BAIXA
def chap_F(q):
    u = lisa((q - S0) / 10.); v = lisa((q - (P0 + 3)) / 7.); k = u * (1 - v); w = quica(q - B0, .5, .55, .16) if q >= B0 else 0.; return (.62 * k, -.36 * k, 30 * k + (-4 + 6 * math.sin(q * .33) * lisa((q - B0) / 10.)) * (q >= B0), .13 * min(w, 1.3) if q >= B0 else .13 * v)
@uma
def _F1():
    aba_ = lambda q: (GX + .27 + .34 * chap_F(q)[0] / .62, HY - .14, 1.40 + .20 * max(0., -chap_F(q)[1]) / .36)
    return [senta_n('gnv', GX, HY, {534: dict(SEG2, r=0), 543: dict(r=-24, cab=-4), 552: dict(r=20, cab=4), S0 - 8: dict(D=(.62, -.40), wD=1, ramp=6, r=2, cab=0), P0 - 9: dict(E=(.52, .16, .46), ramp=6), P0 + 6: dict(E=(-.44, .62), ramp=6), B0 + 4: dict(wD=0, D=(.42, .62), ag=.10, ramp=4), B0 + 12: dict(ag=0), 606: dict(cab=-5)}, [(534, 'medo'), (556, 'foco'), (P0, 'medo'), (B0, dict(o='xis', b='o', s=(.02, 12))), (B0 + 8, 'esperto'), (609, 'sorri')], 534, 618, chap=chap_F, sem=2, liD=aba_, meio=cinz_mao1, frente=lambda c, s, q: cinz_sobe(c, s, q), olhar=[(534, (-.3, .5, 1.3)), (542, (-2., 1.6, 1.3)), (552, (.8, .9, 1.3)), (S0, (-.45, 1., 1.6)), (B0 + 6, (-.3, .5, 1.3))], extra=dict(zD=2)), noiva_s(BX, HY, {534: dict(CRZ, r=-60, cab=-4)}, [(534, 'bravo')], 534, 618, olhar=[(534, (-2.6, 1.6, 1.25))])]
def por_cima(c, s):
    """the hat once more, over the thing on his head"""
    r = s.p.reb[3] if s.p.reb else 1.; c.save(); c.rotate(s.p.ang or 0); c.translate(0, .46); c.scale(2 - r, r); c.translate(0, -.46); B.chapeu(c, EL[s.nome], s.p); c.restore()   # the same squash as the head
def cinz_mao1(c, s, q):
    """both hands first, then only the left hand carries the ashtray"""
    if q >= P0 - 9: return
    a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); w = lisa((q - S0 + 11) / 7.); m = (a + b) / 2 * (1 - w) + (a + [.10, -.06]) * w; cinz2(c, float(m[0]), float(m[1]) - .02 * (1 - w), .95 - .03 * w)
def cinz_sobe(c, s, q):
    """the ashtray goes from the left hand onto his head"""
    if q < P0 - 9 or q >= B0 + 2: return
    a = np.array(mao_de(s, 'E')) + [.10, -.06]; b = np.array([.0, -.60]); u = lisa((q - P0 + 7) / 8.); m = a + (b - a) * u + [-.42 * math.sin(math.pi * u), -.10 * math.sin(math.pi * u)]; cinz2(c, float(m[0]), float(m[1]), .92, -8 * (1 - u), 1. - u); por_cima(c, s) if q >= P0 + 2 else None
def F1(Q, q):
    T = _F1(); pinta2(Q, q, T, frente=.10); suores(Q, q, T[0], [(600, .40, .06)])
    if B0 <= q < B0 + 7: p = T[0].m.p0 + T[0].m.M @ (T[0].Hc + np.array([.42, -.55])); Q.estrela(float(p[0]), float(p[1]), 240 * (1 - (q - B0) / 7.), '#FFFFFF', 1., q * 20, 6, .05)
# ---------------------------------------------------------------- G1: everybody on the floor
def G1(Q, q):
    y = lambda y0: y0 + .0125 * (q - 600); fa = lambda i: (q - 600) * .030 + i * .37; X = lambda i: -.08 - .16 * (i % 2)
    L = [('comte', 2.35, 'foco', {}), ('senh', 1.46, 'duvida', {}), ('guri', .66, 'uau', dict(U=.50)), ('gordo', -.22, 'cansado', {}), ('noi2', -1.12, 'furia', dict(tras=veu_eng, frente=flores))]
    luz_f = lambda c, s, x: None
    for i, (n, y0, cr, k) in sorted(enumerate(L), key=lambda t: X(t[0])): k = dict(k); U = k.pop('U', .60); engat(Q, q, (X(i), y(y0), 0), U, n, fa(i), 1, cr, olha=(.5, .5), ang=6, pisca=(640 + 11 * i, 706 + 7 * i), **k)
    cr = 'foco' if q < 712 else 'medo' if q < 728 else 'esperto'; ol = (.5, .5) if q < 712 else (-.6 if q < 722 else .3, .1); engat(Q, q, (X(5) + .06, y(-2.02), 0), .60, 'gnv', fa(5), 1, cr, chap=lambda q: bamba(q), olha=ol, ang=2 if q < 712 else -4, vira=.13 - .15 * lisa((q - 708) / 8.), pisca=(690, 733))
    engat_lupa(Q, q, (X(0), y(2.35), 0))
def engat_lupa(Q, q, P):
    """magnifying glass in front of the captain"""
    p, z, f = proj(q, (P[0], P[1] + .78, .22 + .03 * math.sin(q * .2))); k = f / z * .15; Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(24), c.scale(k, k), c.drawLine(-.75, .75, -1.7, 1.7, S(.52)), c.drawLine(-.75, .75, -1.7, 1.7, S(.30, '#A8562A')), c.drawPath(el(0, 0, 1, 1), F('#DDF4FF', .55)), c.drawPath(cur([(-.6, -.2), (-.45, -.5), (-.1, -.68)]), S(.12, '#FFFFFF', .9)), c.drawPath(el(0, 0, 1, 1), S(.40)), c.drawPath(el(0, 0, 1, 1), S(.20, '#FFC83E')), c.restore()))
# ---------------------------------------------------------------- H1, H2: the second plane
def H1(Q, q): pass
@uma
def _H2(): return [Ator('aero1', [(789, (.10, 2.35)), (816, (-.12, 2.06))], {789: dict(E=(-.44, .8), D=(.60, .10), r=-30), 812: dict(r=-62, fr=10, E=(-.52, .30), ramp=8), 834: dict(fr=18, cab=6), 850: dict(cab=-3)}, [(789, 'sorri'), (822, 'fala'), (840, 'feliz')], 789, 868, U=.60, sem=5, frente=bandeja('E'), olhar=[(789, (GX, HY - .1, .8))])]
def cinto(c, q):
    """the ashtray sits like a passenger, with its belt on"""
    cinz2(c, 0, -.30, 1.35, 1.5 * math.sin(q * .12), 0., False); g = cur([(-.62, -.10), (-.44, -.12), (0, -.09), (.44, -.12), (.62, -.10)]); c.drawPath(g, S(.17)); c.drawPath(g, S(.115, '#5A6484')); g = ret(-.11, -.19, .11, .01, .03); c.drawPath(g, F('#E2E8F0')); c.drawPath(g, S(.032)); c.drawPath(ret(-.055, -.14, .055, -.04, .02), S(.022, '#8E98A8'))
def H2(Q, q): sprite(Q, q, (GX + .01, HY - .14, .56), .52, lambda c: cinto(c, q), (-1.1, 1.1, -1.3, .4), sombra=0, frente=.10); _H2()[0].desenha(Q, q, frente=.05); cintila(Q, q, (GX, 1.95, .80), 800, 862, .30, 5, tam=.06)
# ---------------------------------------------------------------- J1: why an ashtray, if nobody can smoke?
@uma
def _J1():
    g = Ator('guri', [(850, (-.62, -.56))], {850: dict(E=(-.40, .8), D=(.40, .8), r=118), 874: dict(D=(.08, .80, -.22), ramp=5), 912: dict(D=(.08, .74, .30), r=112, ramp=6), 936: dict(E=(-.40, .8), D=(.40, .7), r=30, ramp=7), 950: dict(E=(-.66, -.02), D=(.66, -.02), cab=9, s=.05, ramp=5), 966: dict(cab=-6)}, [(850, 'duvida'), (902, 'confuso'), (946, 'confuso')], 850, 985, U=.52, sem=6, olhar=[(850, CIN), (906, SIN), (936, (-.3, -2.6, 1.3))])
    v = Ator('senh', [(850, (.66, -.36))], {850: dict(E=(-.36, .7), D=(.36, .7), r=-70), 912: dict(cab=6), 938: dict(r=-24), 952: dict(E=(-.62, .05), D=(.62, .05), cab=-7, ramp=5)}, [(850, 'neutro'), (900, 'duvida'), (948, 'confuso')], 850, 985, U=.60, sem=3, olhar=[(850, CIN), (908, SIN), (940, (-.3, -2.6, 1.3))]); return [g, v]
def J1(Q, q): pinta2(Q, q, _J1(), frente=.10); circulo(Q, q, (CIN[0], CIN[1] - .02, CIN[2]), .235, 894, 930, esp=15)
# ---------------------------------------------------------------- K1: he breaks the rule
BT = plano.BATIDAS; PAN = 1066
def fumaca_c(Q, q, P, q0, q1, seed=1, U=.30, alfa=.5): poeira(Q, q, P, U, q0, 1, cont=(q0, q1), vida=40, cor=('#E8E4F0', '#F6F4FA', '#FFFFFF'), vz=2.4, seed=seed, alfa=alfa, prof=False)
def mao_cig(lado, quando=lambda q: True, ang=-24, k=1.):
    def f(c, s, q):
        if quando(q): x, y = mao_de(s, lado); sg = 1 if lado == 'D' else -1; c.save(); c.translate(x + .02 * sg, y - .05); c.scale(sg, 1); cig2(c, -.05, 0, ang, k, 1., q); c.restore(); s.brasa = s.m.p0 + s.m.M @ (s.Hc + np.array([x + sg * .32, y - .20]))
    return f
@uma
def _K1a(): return senta('fumo', XV, YV - .02, {967: dict(D=(.46, .02), E=(-.40, .66), r=12, inc=-4, cab=-4, fr=-14), 990: dict(D=(.20, .40, -.06), ramp=6), 1004: dict(D=(.58, .02), ramp=6), 1028: dict(cab=-8), BT[0]: dict(ag=-.20, inc=3, cab=6, ramp=2), BT[0] + 6: dict(ag=0), BT[1]: dict(ag=-.12, ramp=2), BT[2]: dict(ag=-.10, ramp=2)}, [(967, 'calmo'), (988, dict(o='fecho', b='bico', s=(-.02, -4))), (1003, 'feliz'), (1024, 'orgulho'), (BT[0], 'susto')], 967, PAN + 4, U=.58, sem=3, frente=mao_cig('D'), olhar=[(967, None), (BT[0], (.2, -2., 1.3))])
@uma
def _K1b():
    K = {PAN: dict(E=(-.62, -.40), D=(.62, -.40), r=6)}
    for i, a in enumerate(range(PAN + 4, 1101, 6)): K[a] = dict(D=(.72, -.55 if i % 2 else .05), E=(-.72, .05 if i % 2 else -.55), cab=8 * (-1) ** i, ramp=4)
    return Ator('fumo', [(PAN, (-.30, .30)), (1101, (.02, .22))], K, [(PAN, 'grita'), (1086, 'medo')], PAN, 1101, U=.62, sem=3, frente=mao_cig('D'), olhar=[(PAN, (.3, -2., 1.4)), (1086, (.6, .4, .8))])
def K1(Q, q):
    a = _K1a() if q < PAN else _K1b(); fumaca_c(Q, q, (XV + .32, YV - .1, 1.45), 950, PAN, 1, .22, .42); a.desenha(Q, q, frente=.30)
    if 1003 <= q: fumaca_c(Q, q, (XV + .06, YV - .15, 1.42), 1003, 1024, 4, .30, .6)
    if q >= PAN: fumaca_c(Q, q, (-.1, .15, 1.5), PAN, 1101, 5, .5, .45)
    grito_t(Q, q, (.45, -.1, 1.95), BT[0], 1064, 'KNOCK!', 150, '#FFD23E')
# ---------------------------------------------------------------- L1, M1: the bin
@uma
def _L1():
    alvo_ = lambda q: np.array(ABA) + (-.05, -.05, .0); return Ator('fumo', [(1083, (-.10, .20)), (1110, (.04, .16)), (1152, (.02, .16)), (1190, (-.50, .14))], {1083: dict(E=(-.62, -.3), D=(.66, -.3), r=20), 1096: dict(r=-30, cab=-6), 1108: dict(r=40, cab=5), 1128: dict(wD=1, fr=12, ag=.16, r=30, E=(-.46, .7), ramp=8), 1150: dict(wD=0, D=(.42, .5), fr=0, ag=0, r=8, ramp=6), 1164: dict(E=(-.36, .5), D=(.36, .5), cab=-6)}, [(1083, 'medo'), (1110, 'foco'), (1150, 'esperto'), (1164, dict(o='meio', b='bico', s=(-.05, -4)))], 1083, 1246, U=.62, sem=3, liD=alvo_, frente=mao_cig('D', lambda q: q < plano.CAI[0], ang=20), olhar=[(1083, (.3, -2., 1.4)), (1112, (.75, -.35, .75)), (1150, (.3, -2., 1.5))])
def cig_mundo(Q, q, P, ang, k=.27, ac=1.): sprite(Q, q, P, k, lambda c: (c.save(), c.rotate(ang), cig2(c, -.19, 0, 0, 1., ac, q), c.restore()), (-.6, .6, -.6, .6), sombra=0, frente=.02)
def L1(Q, q):
    _L1().desenha(Q, q, frente=.02)
    if q >= plano.CAI[0]:
        P, a = plano.cig_L(q); cig_mundo(Q, q, P, a, .36)
        if q >= plano.CAI[1]: b = np.array(P) + (.09, -.04, .02); p, z, f = proj(q, b); v = lisa((q - plano.CAI[1]) / 40.) * (.75 + .25 * math.sin(q * .7)); Q.brilho(float(p[0]), float(p[1]), f / z * (.10 + .10 * v), '#FF7A1E', .9 * v); fumaca_c(Q, q, tuple(b + (0, 0, .03)), plano.CAI[1] + 4, 1246, 7, .10, .55); [fogo(Q, q, tuple(b + (0, .02, -.01)), .12, lisa((q - 1212) / 24.), 4, 2, .3, True, False) if q > 1212 else None]
def M1(Q, q):
    u = lisa((q - 1232) / 40.); cx, cy, z0, w, z1 = BIN; fogo(Q, q, (cx + .01, YB + .04, .20), .34 + .16 * u, .55 + .45 * u, 7, 2, .36, True, False)
    if q > 1246: v = lisa((q - 1246) / 26.); fogo(Q, q, (ABA[0], YB - .03, ABA[2] + .02), .30 * v + .02, v, 5, 5, .42, False, False)
    poeira(Q, q, (ABA[0], ABA[1] - .02, ABA[2] + .10), .55, 1228, 2, cont=(1228, 1309), vida=46, cor=('#4A3E52', '#6E5E70', '#8A7684'), vz=2.4, seed=6, alfa=.62, prof=False)
# ---------------------------------------------------------------- M2: the whole plane
def _ponto(f, p, s=.42):
    """point of the plane (its own metres) in the world, frame q"""
    def g(q): (x, y, z), (a, b, c) = f(q); v = np.array([p[0], p[1], p[2]], float) * s; ca, sa, cc, sc = math.cos(a), math.sin(a), math.cos(c), math.sin(c); v = np.array([v[0], v[1] * ca - v[2] * sa, v[1] * sa + v[2] * ca]); return np.array([v[0] * cc - v[1] * sc + x, v[0] * sc + v[1] * cc + y, v[2] + z])
    return g
def M2(Q, q): rastro_f(Q, q, _ponto(plano.voo_M, (CXP, 15., 5.2)), 1240, 1373, .16, .035, .95, cor=('#3E3648', '#5E5468', '#82768A'))
CXP = 1.97
# ---------------------------------------------------------------- N1: the law
AP = plano.APAGA
@uma
def _N1():
    alvo_ = lambda q: np.array(CIN) + (-.17, -.10, .16); f = Ator('fumo', [(1355, (-.86, -.66)), (1384, (-.54, -.52))], {1355: dict(E=(-.44, .7), D=(.58, -.02), r=40), 1390: dict(r=50, cab=5), VT: dict(ag=.16, inc=-6, ramp=2), VT + 9: dict(ag=0, inc=0), AP - 14: dict(wD=1, r=66, fr=8, ramp=7), AP + 6: dict(wD=0, D=(.42, .8), r=20, fr=0, ramp=7), 1488: dict(E=(-.36, .5), D=(.36, .5), cab=-5), 1512: dict(r=34)}, [(1355, 'medo'), (1386, 'uau'), (VT, 'susto'), (VT + 12, 'sorri'), (AP - 8, 'foco'), (AP + 8, 'feliz'), (1488, 'triste')], 1355, 1550, U=.62, sem=3, liD=alvo_, frente=mao_cig('D', lambda q: q < AP + 4, ang=24), olhar=[(1355, (.3, -2.4, 1.3)), (1386, lambda q: plano.cinz_N(q)[0]), (AP + 8, (.6, -.6, 1.4)), (1500, (.5, -1.0, 1.55))])
    a = Ator('aero1', [(1355, (.58, -.42))], {1355: dict(CRZ, r=-20), 1424: dict(r=-50, cab=4), 1494: dict(wE=1, r=-24, ramp=6), 1534: dict(cab=-4)}, [(1355, 'bravo'), (1422, 'sorri'), (1476, 'bravo'), (1500, 'fala'), (1530, 'orgulho')], 1355, 1550, U=.60, sem=5, liE=lambda q: np.array(SIN) + (.20, -.12, -.06 + .02 * math.sin(q * .5)), olhar=[(1355, (-.6, -.6, 1.4)), (1500, (-.6, -.6, 1.4)), (1532, (.0, -2.4, 1.4))]); return [f, a]
VT = plano.VOLTA
def N1(Q, q):
    T = _N1(); pinta2(Q, q, T, frente=.12)
    if VT <= q < VT + 9: p, z, f = proj(q, CIN); Q.estrela(float(p[0]), float(p[1]), 420 * (1 - (q - VT) / 9.), '#FFFFFF', 1., q * 20, 7, .05)
    cintila(Q, q, (CIN[0], CIN[1] - .1, CIN[2]), VT + 4, 1446, .24, 5, tam=.06); poeira(Q, q, (CIN[0] - .02, CIN[1] - .1, CIN[2] + .12), .16, AP + 2, 6, vida=24, cor=('#C8C2D0', '#E8E4EC', '#FFFFFF'), vz=1.4, seed=3, alfa=.6); circulo(Q, q, (SIN[0], SIN[1] - .03, SIN[2]), .205, 1499, 1538, esp=15)
# ---------------------------------------------------------------- O1: nine hours
@uma
def _O1():
    A = lambda n, a, b, K, c: Ator(n, [(a, (-1.0, -.10))], K, c, a, b, U=.62, sem=4, frente=junta(fones_o, raquetes), olhar=[(a, None)]); ac = {1532: dict(E=(-.66, -.42), D=(.66, -.42), r=-10)}
    for i, q in enumerate(range(1540, 1580, 9)): ac[q] = dict(E=(-.40 if i % 2 else -.74, -.62), D=(.40 if i % 2 else .74, -.62), ramp=7)
    return [A('sin0', 1532, 1592, ac, [(1532, 'sorri'), (1570, 'neutro')]), A('sin1', 1585, 1669, {1585: dict(E=(-.60, .10), D=(.60, .10), r=-6, cab=5), 1606: dict(E=(-.46, .8), D=(.46, .8), inc=3, cab=10, ag=.05), 1640: dict(cab=16, fr=8)}, [(1585, 'cansado'), (1626, dict(o='dorme', b='bico', s=(-.02, -4)))])]
def O1(Q, q):
    u = plano.hora_O(q); d = float(np.clip((1 - u) / .35, 0, 1)); T = _O1(); CTX['tons']['amb'] = tom(d * .72 + .28); (T[0] if q < 1588 else T[1]).desenha(Q, q); CTX['tons'].pop('amb', None)
    if q >= 1628: zzz(Q, q, (-.76, -.1, 1.74), 1628, 1669, 12, tam=.16)
    titulo(Q, q, 1625, 1658, '9 HOURS', xy=(540, 330), t=190)
# ---------------------------------------------------------------- P1: back where it belongs
DV = plano.DEVOLVE; TI = 1712
def chap_P(q): u = lisa((q - TI) / 8.) * (1 - lisa((q - TI - 24) / 8.)); a = 1 - lisa((q - TI - 24) / 8.); return (-.50 * u, -.42 * u, -28 * u + a * (1 - u) * (-4 + 5 * math.sin(q * .33)), .13 * a)
def luz_n(a=None): return tom(.78, brilho=(.05, .03, 0))
@uma
def _P1():
    lv = lambda q: (-.52 - .22 - .22 * abs(chap_P(q)[0]) / .5, -.70, 1.62 + .20 * abs(chap_P(q)[1]) / .42); pt = lambda q: np.array(CIN) + (-.12, -.12, .0)
    return AtorN('gnv', [(1651, (-1.25, -.95)), (1704, (-.52, -.60))], {1651: dict(E=(-.30, .35, -.35), D=(.30, .35, -.35), r=70, inc=3, ag=.12), 1700: dict(r=40), TI - 9: dict(wE=1, ramp=6, ag=.04), TI + 7: dict(D=(.52, .14, .46), ramp=5), TI + 17: dict(D=(.46, .30), ramp=5), DV - 13: dict(wD=1, r=46, ramp=6), DV + 5: dict(wD=0, wE=0, E=(-.44, .8), D=(.44, .8), r=16, ramp=6), 1772: dict(ag=.10)}, [(1651, 'medo'), (1690, 'triste'), (TI, 'foco'), (DV, 'sorri'), (1764, 'feliz')], 1651, 1782, U=.62, sem=2, chap=chap_P, liE=lv, liD=pt, frente=cinz_desce, olhar=[(1651, (.6, -2.4, 1.3)), (1680, (-1.8, -2., 1.4)), (1698, (.40, -.90, 1.05)), (TI, (-.4, -1.4, 1.7)), (DV - 14, (.40, -.72, 1.05)), (DV + 8, (.1, -2.4, 1.4))])
def cinz_desce(c, s, q):
    if not TI + 1 <= q < DV: return
    a = np.array([.0, -.60]); b = np.array(mao_de(s, 'D')) + [.02, -.06]; u = lisa((q - TI - 10) / 7.); m = a + (b - a) * u; cinz2(c, float(m[0]), float(m[1]), .92, 0, .6 * u); por_cima(c, s) if q < TI + 10 else None
def P1(Q, q):
    CTX['tons']['amb'] = luz_n(); _P1().desenha(Q, q, frente=.30); CTX['tons'].pop('amb', None)
    if DV <= q < DV + 7: p, z, f = proj(q, CIN); Q.estrela(float(p[0]), float(p[1]), 240 * (1 - (q - DV) / 7.), '#FFFFFF', 1., q * 20, 6, .05)
    cintila(Q, q, (CIN[0], CIN[1] - .1, CIN[2]), DV + 4, 1782, .20, 4, tam=.05)
# ---------------------------------------------------------------- Q1: the new one
@uma
def _Q1():
    c = Ator('comte', lambda q: (.0, plano.carr_Q(q), 0.), {1764: dict(E=(.26, .54, -.40), D=(.26, .54, -.40), r=0)}, [(1764, 'orgulho'), (1830, 'feliz')], 1764, 1881, U=.62, sem=4, frente=almofada_c(1.0)); T = [c]; V = lambda q: (0., plano.carr_Q(q) - .3, 1.2); R = random.Random(5)
    def fest(a, s): 
        K = {1764: dict(E=(-.5, .5), D=(.5, .5), r=20 * s)}; q = 1772 + a
        while q < 1876: K[q] = dict(E=(-.66, -.62), D=(.66, -.62), ag=-.10, ramp=4); K[q + 7] = dict(E=(-.70, -.20), D=(.70, -.20), ag=.04, ramp=4); q += 14
        return K
    for i, (n, x, r) in enumerate((('gordo', -XC1, 0), ('s_corr', -XJ1, 0), ('senh', XC1, 0), ('guri', XJ1, 0))): T.append(senta(n, x, FIL(r), fest(i * 3, -np.sign(x)), [(1764, 'feliz'), (1810 + 5 * i, 'uau'), (1840, 'feliz')], 1764, 1881, U=.55, sem=i * 5 + 1, olhar=[(1764, V)]))
    T.append(noiva_s(BX, HY, fest(5, 1), [(1764, 'feliz')], 1764, 1881, olhar=[(1764, V)])); T.append(senta_n('gnv', GX, HY, {1764: dict(E=(-.42, .7), D=(.42, .7), r=16), 1806: dict(ag=.16, cab=-5, ramp=5), 1840: dict(E=(.20, .40, -.30), D=(.20, .40, -.30))}, [(1764, 'sorri'), (1802, 'susto'), (1826, 'medo')], 1764, 1881, sem=2, olhar=[(1764, V)])); return T
def Q1(Q, q):
    T = _Q1(); CTX['tons']['amb'] = tom(.86, brilho=(.04, .02, 0)); pinta2(Q, q, T, frente=.10); CTX['tons'].pop('amb', None); suores(Q, q, T[-1], [(1812, .40, .06), (1830, -.36, .02)]); confete(Q, q, 1776, (-1.3, 1.8, 1.5), 34, esp=(1.1, 1.0), sobe=.75); confete(Q, q, 1782, (1.3, 1.8, 1.5), 34, esp=(1.1, 1.0), sobe=.75, seed=3); confete(Q, q, 1820, (-1.2, 1.2, 1.4), 26, esp=(1., 1.), sobe=.8, seed=4); confete(Q, q, 1828, (1.2, 1.2, 1.4), 26, esp=(1., 1.), sobe=.8, seed=6); cintila(Q, q, lambda q: (0., plano.carr_Q(q) - .35, 1.12), 1770, 1880, .24, 5, tam=.06)
# ---------------------------------------------------------------- R1: now we have two
@uma
def _R1(): return [Ator('comte', [(1863, (.68, -.34))], {1863: dict(E=(.30, .54, -.42), D=(.30, .54, -.42), r=-12), 1884: dict(cab=5), 1896: dict(cab=-6, inc=2)}, [(1863, 'confuso'), (1873, dict(o='anel', b='falo', s=(-.02, 8, -.05, -10), pu=.026)), (1914, 'confuso')], 1863, 1926, U=.62, sem=4, frente=almofada_c(.82), fala=(1873, 1913), olhar=[(1863, (-.2, -.9, 1.1)), (1884, (.2, -2.4, 1.4)), (1898, (-.2, -.9, 1.1))]), AtorN('gnv', [(1863, (-.72, -.26))], {1863: dict(E=(-.42, .7), D=(.42, .7), r=30), 1902: dict(E=(-.36, .2), D=(.36, .2), ag=.10, inc=-4, ramp=4)}, [(1863, 'medo'), (1900, dict(o='anel', b='grade', s=(-.03, -14), pu=.020))], 1863, 1926, U=.62, sem=2, olhar=[(1863, (.2, -.9, 1.1)), (1900, (.0, -2.6, 1.4))])]
def R1(Q, q):
    T = _R1(); CTX['tons']['amb'] = luz_n(); pinta2(Q, q, T, frente=.15); CTX['tons'].pop('amb', None); suores(Q, q, T[1], [(1866, .40, .06), (1880, -.36, .02)])
# ---------------------------------------------------------------- S1: ashes in his hair
L0, L1_ = 1940, 1966
def chap_S(q): u = lisa((q - L0) / (L1_ - L0)); return (.22 * u, -.62 * u, 12 * u, 0.)
@uma
def _S1():
    gx, gy = -.34, -1.66; mao_ = lambda q: (gx + .33 + .10 * chap_S(q)[0] / .22, gy - .06, 1.60 + .34 * -chap_S(q)[1] / .62)
    g = AtorN('gnv', [(1908, (gx, gy))], {1908: dict(E=(-.40, .7), D=(.40, .7), r=10), L0: dict(ag=.05, cab=-3), 1976: dict(ag=.12, cab=0, inc=-3, ramp=5), 1996: dict(E=(-.60, .10), D=(.52, .16), cab=6, ag=.04, ramp=6), 2016: dict(cab=-3)}, [(1908, 'medo'), (L0, 'susto'), (1990, dict(o='anel', b='dentes', s=(-.05, -16), pu=.024))], 1908, NQ, U=.62, sem=2, chap=chap_S, meio=None, extra=dict(hatras=None), olhar=[(1908, (.4, -3.4, 1.4)), (1922, (.4, -1.6, 1.45)), (L0 + 10, (-.1, -1.9, 2.1)), (1980, (.45, -1.6, 1.4)), (1998, (.05, -3.4, 1.42))])
    b = Ator('noi2', [(1908, (.66, -1.52))], {1908: dict(CRZ, r=-20), L0 - 12: dict(wE=1, r=-40, inc=-2, ramp=8), 1990: dict(cab=-5, inc=5, D=(.20, .34, -.45))}, [(1908, 'duvida'), (1962, 'susto'), (1986, 'furia')], 1908, NQ, U=.60, sem=7, tras=veu2, frente=flores, liE=mao_, olhar=[(1908, (gx, gy, 1.5)), (L0, (gx, gy, 1.75)), (1988, (gx, gy, 1.45))])
    V = (gx, gy, 1.6); P = lambda n, x, y, r, U, a, i, **k: Ator(n, [(1908, (x, y))], {1908: dict(E=(-.42, .8), D=(.42, .8), r=r), a: dict(E=(-.36, .1), D=(.36, .1), ramp=5, ag=.05)}, [(1908, 'confuso'), (a, 'uau'), (2004 + i * 3, 'bravo')], 1908, NQ, U=U, sem=i * 3, olhar=[(1908, V)], **k)
    return [g, b, P('gordo', -1.12, -.80, 30, .62, 1968, 1), P('comte', .98, -.72, -40, .62, 1971, 2), P('senh', -.62, -.42, 14, .60, 1974, 3), P('s_corr', .34, -.40, -16, .62, 1970, 4), P('aero1', 1.42, -.40, -50, .60, 1973, 5)]
def S1(Q, q):
    T = _S1(); CTX['tons']['amb'] = luz_n()
    for a in sorted(T, key=lambda a: -proj(q, a.W[-1])[1]):
        if a is T[0]: a.frente = bloco_atras
        a.desenha(Q, q, frente=.12)
    CTX['tons'].pop('amb', None); suores(Q, q, T[0], [(1912, .40, .10), (1928, -.36, .06), (1990, .38, .10)])
    if q >= 1956: poeira(Q, q, (-.30, -1.60, 1.80), .20, 1955, 7, r=(.18, .5), vida=26, cor=('#8A8494', '#A8A2B0', '#C8C2D0'), vz=1.2, seed=4, alfa=.45)
def bloco_atras(c, s, q):
    """ash on the hair, seen as soon as the hat is off"""
    if q >= L0 + 3: bloco_cinza()(c, s, q); por_cima(c, s)
