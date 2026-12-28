# cena2d.py : the mayor and the thief who only steals squares, one function per scene
from tampa2d import *
NQ = plano.NQ; lisa = plano.lisa; ZT = plano.ZT
def pinta2(Q, q, A):
    def d(a): i = int(np.clip(q - a.q0, 0, a.n - 1)); return proj(q, a.W[i] + (np.array(a.base(q), float) if getattr(a, 'base', None) else 0))[1]
    for a in sorted(A, key=lambda a: -d(a)): a.desenha(Q, q)
def noite(Q, q, T, k=.52, b=(.10, .06, 0)): pinta_luz(Q, q, T, NOITE_T(k, b))
def senta_ch(K, z=0., hip=.13, U=.62):
    """keys and height for somebody who sits on the ground: P.z = z - down"""
    down = 1.06 * U - hip; k0 = min(K); K[k0].setdefault('pE', (-.20, -(down / U + .02))); K[k0].setdefault('pD', (.20, -(down / U + .02))); return z - down, K
# ---------------------------------------------------------------- A1, A2: the mayor who hates circles
@uma
def _A1(): return [pref((-.66, 1.0), {-30: dict(E=(-.46, .60), D=(.52, .22), r=6), 0: dict(D=(.66, -.30), ramp=5), 10: dict(D=(.60, -.06), ramp=4), 20: dict(D=(.68, -.32), ramp=4), 30: dict(D=(.50, .40)), 40: dict(ag=.10, fr=10), 54: dict(E=(-.46, .70), D=(.80, -.02), r=24, ag=0, fr=0, ramp=7), 80: dict(D=(.84, -.16), cab=-6)}, [(-30, 'furia'), (34, 'susto'), (52, 'orgulho'), (84, 'sorri'), (100, 'confuso')], -30, 115, olhar=[(-30, lambda q: plano.bola_A(q)[0]), (44, None), (56, (0., 3.4, .6)), (78, None), (98, (0, 0, .0))])]
def A1(Q, q): pinta2(Q, q, _A1())
@uma
def _A2():
    G = lambda n, x, y, r, a, s: Ator(n, [(97, (x, y))], {97: dict(E=(-.40, .6), D=(.40, .6), r=r, fr=14), a: dict(E=(-.44, -.10), D=(.44, -.10), ramp=5)}, [(97, 'duvida'), (a, 'uau')], 97, 180, U=.60, sem=s, olhar=[(97, (0, y, 0))])
    return [pref([(97, (-1.0, 7.6)), (150, (-1.0, 2.6)), (180, (-1.0, .9))], {97: dict(E=(-.66, -.62), D=(.66, -.62), r=0)}, [(97, 'grita')], 97, 180), G('viz4', .98, .05, -80, 120, 2), G('viz7', 1.02, 3.5, -80, 132, 5)]
def A2(Q, q): pinta2(Q, q, _A2())
# ---------------------------------------------------------------- B1: one more hole every morning
@uma
def _B1():
    n = plano.NOITES_B; return [pref((1.02, 1.9), {162: dict(E=(-.44, .8), D=(.40, .34), r=-24), n[0]: dict(D=(.42, .7), r=-40, ag=.06), n[1]: dict(E=(-.56, -.36), D=(.56, -.36), r=-14, ag=0), n[2]: dict(E=(-.62, -.60), D=(.62, -.60), ag=.42, r=-10)}, [(162, 'sorri'), (n[0], 'susto'), (n[1], 'medo'), (n[2], 'grita')], 162, 279, frente=xic('D', lambda q: q < 184), olhar=[(162, None), (n[0], (0, 0, 0)), (n[1], (.1, 1.2, .2)), (n[2], None)])]
def B1(Q, q): e = plano.dia_B(q); CTX['tons']['amb'] = tuple(np.array((1., 1., 1.)) * e + np.array((.42, .46, .80)) * (1 - e)); pinta2(Q, q, _B1()); CTX['tons'].pop('amb', None)
# ---------------------------------------------------------------- C1, C2: the guard
@uma
def _C1(): return [Ator('guarda', [(261, (.66, 1.0))], {261: dict(E=(-.42, .95), D=(.42, .95), r=-8), 278: dict(D=(.52, -.42), ramp=5, inc=2)}, [(261, 'foco'), (296, 'orgulho')], 261, 319, U=.62, sem=4, frente=lanterna_m('E')), pref((-.72, 1.0), {261: dict(E=(-.44, .7), D=(.62, .18), r=30), 290: dict(cab=6), 300: dict(cab=0)}, [(261, 'esperto')], 261, 319, olhar=[(261, (.6, 1.0, 1.4))])]
def C1(Q, q): pinta2(Q, q, _C1())
@uma
def _C2(): return [pref([(301, (-1.5, 1.25)), (334, (-.60, 1.0))], {301: dict(E=(-.44, .8), D=(.40, .34), r=30), 346: dict(D=(.48, .5), fr=18, ag=.08), 362: dict(E=(-.52, -.40), D=(.62, .30), fr=0, ag=0, r=8, ramp=5)}, [(301, 'sorri'), (338, 'duvida'), (348, 'susto'), (366, 'medo')], 301, 391, frente=xic('D'), olhar=[(301, None), (330, (.7, .2, .1)), (346, (0, 0, -.6)), (366, None)])]
def C2(Q, q): pinta2(Q, q, _C2()); quepe_chao(Q, q, (.72, .10, .02))
# ---------------------------------------------------------------- D1: two hundred pounds
@uma
def _D1():
    T = []
    for n, s, k in (('polic', -1, 4), ('polic2', 1, 7)):
        P = lambda j, s=s: (lambda q: np.array(plano.tampa_D(q)[0]) + (s * .55, j * .20 - .03, -.02))
        T.append(Ator(n, [(373, (s * 1.02, .06))], {373: dict(E=(-.3, .8), D=(.3, .8), wE=1, wD=1, r=-s * 62, ag=.42, fr=22), 442: dict(wE=0, wD=0, E=(-.55, .55), D=(.55, .55), ag=.05, fr=-14, r=-s * 24, ramp=4), 454: dict(E=(-.34, .78), D=(.34, .78), ag=.22, fr=16)}, [(373, dict(o='xis', b='grade', s=(.03, 14))), (442, 'susto'), (452, 'cansado')], 373, 471, U=.62, sem=k, treme=.7, liE=P(1 if s < 0 else -1), liD=P(-1 if s < 0 else 1), frente=lambda c, a, q, s=s: suor(c, a, q, 390, 471, s)))
    return T + [pref((.02, 1.55), {373: dict(E=(.20, .40, -.40), D=(.20, .40, -.40), r=0)}, [(373, 'duvida'), (442, 'bravo')], 373, 471, olhar=[(373, (0, 0, .3))])]
def D1(Q, q): pinta2(Q, q, _D1()); numero(Q, q, (0, .3, 2.12), 421, '200 LB', 120, '#FFD23E', 462); 442 <= q < 470 and poeira(Q, q, (0, -.6, .03), .5, 443, 9, vida=18, cor=('#CFC6D6', '#EEE8F0', '#FFFFFF'), vz=.35, seed=3, alfa=.45)
@uma
def _D2():
    H_ = Forte('halt', [(453, (0, .3))], {453: dict(E=(-.74, -.34), D=(.74, -.34), r=0), 474: dict(E=(-.70, -.22), D=(.70, -.22), ramp=4), 488: dict(E=(.10, .42, -.62), D=(.10, .42, -.62), ramp=5), 548: dict(cab=8, inc=2), 566: dict(cab=-6)}, [(453, 'orgulho'), (486, 'susto'), (512, 'confuso'), (546, dict(o='meio', b='falo', s=(-.02, -22))), (583, 'triste')], 453, 595, U=.68, sem=8, fala=(549, 583), frente=lambda c, s, q: q >= 494 and algema(c, s, q))
    f = lambda q: H_
    P = lambda n, x, r, k: Ator(n, [(453, (x * 1.7, .75)), (484, (x, .42))], {453: dict(E=(-.42, .8), D=(.42, .8), r=r), 484: dict({('D' if x < 0 else 'E'): ((.72, -.05) if x < 0 else (-.72, -.05))}, r=r * .4, ramp=5), 552: dict(cab=8 if x < 0 else -8)}, [(453, 'bravo'), (490, 'orgulho'), (560, 'confuso')], 453, 595, U=.60, sem=k, olhar=[(453, (0, .3, 1.6)), (500, None), (548, (0, .3, 1.7)), (572, None)])
    return [H_, P('polic', -.98, 50, 4), P('polic2', .98, -50, 7)]
def D2(Q, q): pinta2(Q, q, _D2())
# ---------------------------------------------------------------- E1: another one disappears
@uma
def _E1(): return [Ator('polic', [(577, (-1.35, .95))], {577: dict(E=(.16, .34, -.5), D=(.16, .34, -.5), r=52, cab=16, fr=8), 638: dict(cab=0, fr=-6, E=(-.62, .1), D=(.62, .1), ramp=4)}, [(577, dict(o='dorme', b='bico', s=(-.02, -4))), (637, 'susto')], 577, 663, U=.62, sem=4, pisca=False, olhar=[(577, None), (638, (0, 0, 0))])]
def E1(Q, q): noite(Q, q, _E1(), .62); q < 611 and zzz(Q, q, (-1.35, .95, 1.95), 560, 612, tam=.22)
# ---------------------------------------------------------------- E2, F1: the statue
@uma
def _E2(): return [pref((-.72, .42), {645: dict(E=(-.3, .6), D=(.3, .6), wE=1, wD=1, r=62, ag=.62, fr=10), 700: dict(wE=0, wD=0, E=(-.40, .60), D=(.60, -.30), ag=.05, fr=0, r=30, ramp=8)}, [(645, 'foco'), (698, 'orgulho')], 645, 731, liD=lambda q: (.10, .0, .18 + .03 * math.sin(q * .6)), liE=lambda q: (-.12, .06, .16), olhar=[(645, (0, 0, .1)), (702, (1.3, 1.75, 2.6))])]
def E2(Q, q): noite(Q, q, _E2(), .66, (.12, .08, 0))
@uma
def _F1(): return [pref([(713, (-1.55, 1.2)), (745, (-.62, .95))], {713: dict(E=(-.44, .8), D=(.40, .34), r=20), 756: dict(D=(.50, .5), r=36, ramp=4), 774: dict(E=(-.54, -.40), D=(.60, .40), ag=.10, ramp=5)}, [(713, 'sorri'), (752, 'confuso'), (768, 'susto'), (786, 'medo')], 713, 805, frente=xic('D'), olhar=[(713, None), (750, (1.3, 1.75, 1.6)), (770, None)])]
def F1(Q, q): pinta2(Q, q, _F1())
# ---------------------------------------------------------------- G1: he sits down on it himself
SENTA = dict(E=(-.44, .62), D=(.44, .62)); CRUZA = dict(E=(.16, .36, -.42), D=(.16, .36, -.42))
@uma
def _G1a(): return pref([(787, (-1.75, 1.35)), (848, (.0, .10))], {787: dict(E=(-.42, .8), D=(.42, .8), r=0), 846: dict(ag=.7, fr=8, ramp=8)}, [(787, 'bravo'), (830, 'foco')], 787, 858, olhar=[(787, (0, 0, 0)), (838, None)])
def sentado(q0, q1, K, caras, z=0., x=0., y=.10, **k):
    zz, K = senta_ch(K, z); return pref((x, y, zz), K, caras, q0, q1, chao=z, anda=False, **k)
@uma
def _G1b(): return sentado(846, 979, {846: dict(E=(-.5, .5), D=(.5, .5), r=0, ag=.0, pula=0), 866: dict(CRUZA, ramp=7), 926: dict(E=(-.52, .70), ramp=4), 934: dict(E=(-.52, .58), ramp=3), 940: dict(E=(-.52, .72), ramp=3), 950: dict(CRUZA), 956: dict(cab=-6)}, [(846, 'foco'), (872, 'orgulho'), (920, 'esperto'), (952, 'orgulho')])
def G1(Q, q): (_G1a() if q < 852 else _G1b()).desenha(Q, q)
# ---------------------------------------------------------------- I1: the truck, the jump, the fall
B0 = plano.BATE
@uma
def _I1a(): return sentado(961, B0 + 4, {961: dict(CRUZA, r=0), 1040: dict(cab=6), 1048: dict(cab=-4)}, [(961, 'orgulho'), (1000, 'sorri'), (1036, 'duvida'), (1050, 'susto')], x=-.10, olhar=[(961, None), (1038, (1.2, 6, 1.6)), (1050, None)])
@uma
def _I1b(): return pref(lambda q: (-.06, .02, plano.pref_I(q) - .30 * (1 - lisa((q - B0) / 8.)) ), {B0 - 3: dict(E=(-.72, -.20), D=(.72, -.20), r=0), B0 + 10: dict(E=(-.74, -.02), D=(.74, -.02), ramp=6), B0 + 22: dict(E=(-.66, -.62), D=(.66, -.62), ramp=5)}, [(B0 - 3, 'grita'), (B0 + 13, dict(o='anel', b='linha', s=(-.07, -10), pu=.018)), (B0 + 26, 'medo')], B0 - 3, 1135, pes='livre', sombra=0, semchapeu=lambda q: q >= B0 + 24, anda=False)
def chap_I(q):
    t = q - (B0 + 24); return 1.06 * .62 + .96 * .62 + .55 + .62 * .35 + plano.pref_I(B0 + 24) + (.10 * math.sin(min(1., t / 16.) * math.pi) if t < 16 else -.0088 * (t - 16) ** 2.0)
def I1(Q, q):
    noite(Q, q, [_I1a() if q < B0 else _I1b()], .66, (.12, .08, 0)); CTX['tons']['amb'] = tom(.66, brilho=(.12, .08, 0))
    if q >= B0 + 24: cubo_cai(Q, q, (.02, .02, chap_I(q)), ang=14 * math.sin((q - B0) * .16))
    CTX['tons'].pop('amb', None)
    if B0 <= q < B0 + 9: p, z, f = proj(q, (.45, 0, .1)); Q.estrela(float(p[0]), float(p[1]), 300 * (1 - (q - B0) / 9.), '#FFFFFF', 1., q * 20, 7, .05)
    poeira(Q, q, (.55, .2, .05), .55, B0, 8, vida=18, cor=('#9A94B8', '#C8C2DC', '#E8E4F4'), vz=.5, seed=2, alfa=.45)
# ---------------------------------------------------------------- J1, L1: under the street
C0 = plano.CAI
def _guarda(q0, q1, K, caras, **k): z, K = senta_ch(K, ZT, .16); return Ator('guarda', [(q0, (-.40, .36, z))], K, caras, q0, q1, U=.62, sem=4, chao=ZT, anda=False, **k)
@uma
def _J1():
    g = _guarda(1117, 1257, {1117: dict(E=(-.46, .6), D=(.40, .36), r=30), C0: dict(ag=.30, fr=14, ramp=2, inc=-6), C0 + 10: dict(ag=0, fr=0, inc=0, ramp=6), 1214: dict(r=12, cab=4), 1230: dict(cab=-4)}, [(1117, 'calmo'), (C0, dict(o='xis', b='o', s=(.02, 12))), (C0 + 22, 'cansado'), (1212, dict(o='lido', b='falo', s=(.0, 4, -.05, -4)))], fala=(1216, 1246), olhar=[(1117, None), (1186, (.3, 0, ZT + 1.3)), (1214, None)])
    m = pref(lambda q: (.34, -.02, ZT - .28 + plano.pref_J(q)), {1117: dict(E=(-.70, -.60), D=(.70, -.60), r=0, pE=(-.20, -.46), pD=(.20, -.46)), C0: dict(E=(-.56, .55), D=(.56, .55), ag=.30, ramp=3), C0 + 12: dict(ag=0, E=(-.44, .62), D=(.44, .62)), 1190: dict(r=-34, cab=-4)}, [(1117, 'grita'), (C0, dict(o='xis', b='grade', s=(.03, 14))), (C0 + 14, 'confuso'), (1186, 'uau'), (1204, 'susto')], 1117, 1257, anda=False, chao=ZT, semchapeu=lambda q: q < 1184, olhar=[(1117, None), (1180, (-.40, .36, ZT + 1.35))]); return [g, m]
def J1(Q, q):
    T = _J1(); pinta2(Q, q, T); poeira(Q, q, (.2, -.2, ZT + .1), 1.0, C0, 16, vida=28, cor=('#A89AA8', '#D0C4CC', '#F0E8EC'), vz=.8, seed=5, alfa=.6)
    if q < 1184: cubo_cai(Q, q, (.34, -.02, ZT + 1.62 + .0098 * (1184 - q) ** 1.9), ang=10 * math.sin(q * .3))
@uma
def _L1():
    g = _guarda(1239, 1381, {1239: dict(E=(-.46, .6), D=(.40, .36), r=12), 1282: dict(D=(.80, -.10), r=20, ramp=7), 1340: dict(D=(.40, .36))}, [(1239, 'calmo'), (1282, 'sorri'), (1384 - 20, 'orgulho')])
    m = pref((.34, -.02, ZT - .28), {1239: dict(E=(-.44, .62), D=(.44, .62), r=-34, pE=(-.20, -.46), pD=(.20, -.46)), 1286: dict(r=140, ramp=10), 1328: dict(r=0, ramp=9), 1356: dict(E=(-.70, .10), D=(.70, .10), ramp=5)}, [(1239, 'susto'), (1290, 'uau'), (1330, 'confuso')], 1239, 1381, anda=False, chao=ZT, olhar=[(1239, (-.4, .36, ZT + 1.35)), (1284, (0, 4., ZT + 1.)), (1326, None)]); return [g, m]
def L1(Q, q): pinta2(Q, q, _L1())
# ---------------------------------------------------------------- M1, N1, Q1: why
def _olham(q0, q1, alvo_, cm, cg, km=None, kg=None): return [pref((-.52, 1.22), dict({q0: dict(E=(-.36, .74), D=(.36, .74), r=12, fr=16, ag=.10)}, **(km or {})), cm, q0, q1, olhar=[(q0, alvo_)]), Ator('guarda', [(q0, (.60, 1.24))], dict({q0: dict(E=(-.36, .74), D=(.36, .74), r=-12, fr=14, ag=.08)}, **(kg or {})), cg, q0, q1, U=.62, sem=4, olhar=[(q0, alvo_)])]
@uma
def _M1(): return _olham(1363, 1482, (0, 0, .4), [(1363, 'duvida'), (1430, 'uau')], [(1363, 'calmo'), (1424, 'orgulho')])
def M1(Q, q):
    pinta2(Q, q, _M1()); p, R = plano.tampa_M(q); d = np.array([LS / 2 - .02, LS / 2 - .02, .04]); M_ = R3e(R); a, b = np.array(p) + M_ @ (-d * (1, 1, -1)), np.array(p) + M_ @ d; linha_ab(Q, q, a, b, 1417, 1476)
def linha_ab(Q, q, A, B_, q0, q1, cor='#FF4A3A', esp=13):
    """fat double arrow that grows from A to B"""
    if not q0 <= q < q1: return
    k = lisa((q - q0) / 22.); al = min(1., (q1 - q) / 5.); a, _, _ = proj(q, A); b, _, _ = proj(q, A + (B_ - A) * max(k, .05)); v = b - a; u = v / (np.hypot(*v) + 1e-6); n = np.array([-u[1], u[0]])
    def fn(c):
        for w, cr in ((esp + 13, '#1A1420'), (esp, cor)):
            c.drawLine(*map(float, a), *map(float, b), S(w, cr))
            for e, s in ((a, 1), (b, -1)): c.drawPath(pol([tuple(map(float, e + u * s * 36 + n * 26)), tuple(map(float, e)), tuple(map(float, e + u * s * 36 - n * 26))], False), S(w, cr))
    Q.pinta(fn, alfa=al)
def N1(Q, q):
    b = plano.RODA_N
    if b <= q < b + 8: p, z, f = proj(q, (-.45, .1, .05)); Q.estrela(float(p[0]), float(p[1]), 260 * (1 - (q - b) / 8.), '#FFFFFF', 1., q * 20, 7, .05)
    poeira(Q, q, (-.3, .3, .05), .7, b, 10, vida=22, cor=('#CFC6D6', '#EEE8F0', '#FFFFFF'), vz=.8, seed=2, alfa=.6); poeira(Q, q, (0, .1, -plano.PN + .15), .7, 1590, 12, vida=22, cor=('#A89AA8', '#D0C4CC', '#F0E8EC'), vz=.8, seed=6, alfa=.6)
@uma
def _Q1(): return _olham(1680, 1801, lambda q: plano.tampa_Q(q)[0], [(1680, 'foco'), (1702, 'confuso'), (1734, 'uau'), (1776, 'feliz')], [(1680, 'calmo'), (1740, 'orgulho')])
def Q1(Q, q): pinta2(Q, q, _Q1()); linha_gira(Q, q, (0, 0, .05), RL - .03, .5 + max(0, q - 1732) * .055, 1728, 1797, '#FFFFFF', 13)
# ---------------------------------------------------------------- P1: the pot
@uma
def _P1():
    def borda(s):
        def f(q): p, r = plano.tampa_P(q); return np.array(p) + R3e(r) @ np.array([s * .37, .03, .02])
        return f
    K = {1596: dict(E=(-.4, .4), D=(.4, .4), wE=1, wD=1, r=0)}; caras = [(1596, 'foco')]
    for i, b in enumerate(plano.BATE_P): K[b] = dict(cab=(6, -8, 5)[i], ag=.05, ramp=3); K[b + 6] = dict(cab=0, ag=0); caras.append((b, ('confuso', 'furia', 'furia')[i]))
    return [pref((0, .78, .20), K, caras + [(1690, 'cansado')], 1596, 1698, liE=borda(-1), liD=borda(1), olhar=[(1596, lambda q: plano.tampa_P(q)[0]), (1684, None)])]
def P1(Q, q):
    pinta2(Q, q, _P1())
    for i, b in enumerate(plano.BATE_P):
        if 0 <= q - b < 7: p, z, f = proj(q, ((-.33, .33, -.3)[i], -.15, 1.27)); Q.estrela(float(p[0]), float(p[1]), 190 * (1 - (q - b) / 7.), '#FFFFFF', 1., q * 20, 6, .05)
# ---------------------------------------------------------------- R1: round again
@uma
def _R1():
    g = Ator('guarda', lambda q: (plano.rola_R(q)[0][0] - .52, 1.52, 0), {1783: dict(E=(-.4, .5), D=(.4, .3), wD=1, wE=1, r=90, fr=10)}, [(1783, 'sorri')], 1783, 1866, U=.62, sem=4, liD=lambda q: np.array(plano.rola_R(q)[0]) + (-.16, -.02, .50), liE=lambda q: np.array(plano.rola_R(q)[0]) + (-.36, .05, .36))
    K = {1783: dict(E=(-.5, .4), D=(.5, .4), r=10)}
    for a in (1796, 1814, 1832): K[a] = dict(ag=.20, ramp=3); K[a + 4] = dict(pula=.26, ag=-.06, E=(-.62, -.40), D=(.62, -.40), ramp=4); K[a + 10] = dict(pula=0, ag=.12, E=(-.52, .2), D=(.52, .2), ramp=3)
    return [g, pref((.08, .02, .02), K, [(1783, 'foco'), (1806, 'feliz')], 1783, 1866)]
def R1(Q, q): pinta2(Q, q, _R1())
# ---------------------------------------------------------------- S1, T1: his first round pizza
def fone_o(c, s, q):
    x, y = mao_de(s, 'D'); c.save(); c.translate(x - .03, y - .05); c.rotate(12); g = ret(-.085, -.24, .085, .20, .04); c.drawPath(g, F('#3A3650')); c.drawPath(g, S(.036)); c.drawPath(ret(-.055, -.19, .055, .13, .02), F('#9AE0FF')); c.restore()
@uma
def _S1(): return [pref((-.40, .55), {1848: dict(E=(-.46, .70), D=(.50, .7), r=8), 1892: dict(D=(.60, -.10), ramp=7), 1920: dict(E=(-.66, .06), cab=5), 1934: dict(E=(-.60, -.18), cab=-4), 1950: dict(E=(-.52, .3))}, [(1848, 'sorri'), (1900, dict(o='ponto', b='falo', s=(-.02, -4))), (1934, 'feliz')], 1848, 1973, frente=lambda c, s, q: q >= 1880 and fone_o(c, s, q), fala=(1900, 1932), olhar=[(1848, (1.45, 1.9, 2.4)), (1886, None)])]
def S1(Q, q): pinta2(Q, q, _S1()); balao(Q, q, (700, 330), 165, 1932, 1972, lambda c: pizza(c, 0, .02, .56, 10), (-.30, .5, 2.05))
@uma
def _T1():
    m = pref((-.55, .42), {1955: dict(E=(-.50, .10), D=(.50, .10), r=34), 1984: dict(E=(-.46, .55), D=(.46, .55), r=24), 2004: dict(r=4, ramp=8), 2014: dict(cab=-5)}, [(1955, 'feliz'), (1986, 'confuso'), (2004, dict(o='meio', b='linha', s=(.02, 6)))], 1955, NQ, olhar=[(1955, (.45, .1, 1.1)), (2006, None)])
    z = Ator('pizz', [(1955, (1.10, .5)), (1976, (.66, .36))], {1955: dict(E=(.30, .56, -.52), D=(.30, .56, -.52), r=-24), 1990: dict(r=-12), 2008: dict(cab=5)}, [(1955, 'sorri'), (2010, 'feliz')], 1955, NQ, U=.60, sem=5, frente=mao_caixa(.98, abre=lambda q: lisa((q - 1992) / 12.), dx=-.34, dy=.16), extra=dict(zE=-1, zD=-1), olhar=[(1955, (-.55, .4, 1.6)), (2008, None)]); return [m, z]
def T1(Q, q): pinta2(Q, q, _T1())
