# cena2d.py : the man who gave his ship a nose, one function per scene
from navio2d import *
from plano import NQ, PLAT, SOLDA, pe, no_carro, pose_b
N0 = NQ
# ---------------------------------------------------------------- A1, N1: the nose
def _heroi_A(q0, K=None, caras=None, olhar=None, qf=None, solta=None):
    alvo = lambda q: (SOLDA[0] + .30 + .015 * math.sin(q * .9), SOLDA[1] - .42, SOLDA[2] - .10 + .02 * math.sin(q * .6))
    return Ator('heroi', [(q0, (1.42, -.28, PLAT))], K, caras, q0, qf, U=.60, sem=2, liD=alvo, frente=tocha(), sombra=.3, olhar=olhar)
SOLDANDO = dict(E=(-.52, .18), D=(.60, -.10), wD=1, r=-112, fr=6, ag=.06)
def _patrao_A(q0, K, caras, qf): return Ator('patrao', [(q0, (-1.52, -.32, PLAT))], K, caras, q0, qf, U=.60, sem=5, sombra=.3, olhar=[(q0, (0, .5, 2.9))])
MAOS_CAB = dict(E=(-.60, -.52), D=(.60, -.52), r=34, ag=.04)
@uma
def _A1():
    h = _heroi_A(0, {0: dict(SOLDANDO), 80: dict(wD=0, D=(.62, -.42), E=(-.60, .40), r=6, fr=-4, ag=0, ramp=7), 94: dict(D=(.66, -.28), cab=6), 108: dict(cab=-4)}, [(0, 'foco'), (80, 'esperto'), (92, 'feliz')], [(0, SOLDA), (80, None)], 120)
    p = _patrao_A(0, {0: dict(MAOS_CAB), 44: dict(inc=-5), 62: dict(E=(-.56, .10), D=(.72, -.10), r=52), 92: dict(E=(-.64, .20), D=(.64, .20), r=20)}, [(0, 'susto'), (60, 'confuso'), (92, 'medo')], 120); return [h, p]
def A1(Q, q): pinta(Q, q, _A1()); solda(Q, q, SOLDA, -40, 80, .95); exclama(Q, q, (-1.05, -.5, 3.15), 92, txt='?', cor='#FFD23E', esc=1.5, dur=40)
@uma
def _N1():
    h = _heroi_A(1612, {1612: dict(SOLDANDO)}, [(1612, 'foco')], [(1612, SOLDA)], NQ + 9); p = _patrao_A(1612, {1612: dict(MAOS_CAB)}, [(1612, 'susto')], NQ + 9)
    g = [('capk', (.5, -6.6)), ('riso1', (-1.1, -5.6)), ('barba', (-2.2, -7.2)), ('ruiva', (2.2, -4.6)), ('guarda', (-2.9, -4.4)), ('pal', (3.3, -6.8)), ('roxa', (-3.9, -6.2)), ('velho1', (-1.9, -3.2)), ('trab2', (3.6, -3.2)), ('moderna', (-3.9, -2.2)), ('marrom', (4.4, -5.2))]; T = []
    for i, (n_, P) in enumerate(g):
        r = math.degrees(math.atan2(0 - P[0], -(1. - P[1]))); K = {1612: dict(E=(-.44, .8), D=(.44, .8), r=r)}
        for k in range(3): a = 1622 + i * 3 + k * 26; K[a] = dict(D=(.52, -.70), E=(-.44, .3), pula=.06 if i % 2 else 0, ramp=5); K[a + 9] = dict(D=(.62, -.52), pula=0, ramp=5); K[a + 17] = dict(D=(.46, .5) if i % 3 else (.52, -.72), ramp=6)
        T.append(Ator(n_, [(1612, (P[0] * .92, P[1]))], K, [(1612, 'uau')], 1612, NQ + 9, U=.60, sem=i * 3, frente=travesseiro(.9) if n_ == 'capk' and 0 else None))
    return [h, p], T
def N1(Q, q): a, T = _N1(); pinta(Q, q, a + T); solda(Q, q, SOLDA, 1600, NQ + 9, .95); titulo(Q, q, 1652, 1678, 'ME TOO!', xy=(540, 330), t=165)
# ---------------------------------------------------------------- B1, B2: the race and what the loser gets
FK, FN_ = ((-3.2, 0, 11.2), (-7.8, 0, 11.0)), ((-3.7, 0, 9.6),)
def fuma(Q, q, p, fs, q0, q1, cor=('#3E3A46', '#7E7884', '#B8B2BC'), tam=1.1, anda=lambda q: 0., **k):
    for i, f in enumerate(fs): fumaca(Q, q, lambda k_, f=f: np.array(p) + [anda(k_), 0, 0] + f, q0, q1, cor, tam=tam, seed=i * 5, **k)
CLARA = ('#A8A4AE', '#D8D4DC', '#FFFFFF')
def B1(Q, q):
    fuma(Q, q, (9, 17, 0), FK, 102, 192, anda=lambda k: (k - 102) * .07, tam=1.5, vento=(-8, 0, 2.)); fuma(Q, q, (-3, -8, 0), FN_, 102, 192, CLARA, tam=1.1, vento=(-7, 0, 1.6)); [gaivota(Q, q, (28 + i * 3.1 - (q - 102) * .03 * (i + 1), -24 + i * 2, 13 - i * 1.6), 1.1, i * 2.) for i in range(3)]
    titulo(Q, q, 149, 180, 'RACE!', xy=(540, 330), t=200)
@uma
def _B2(): return [Ator('oper', [(174, (-1.7, 8.2, .0))], {174: dict(E=(-.42, .7), D=(.60, -.20), r=120)}, [(174, 'foco')], 174, 227, U=.62, sem=3), Ator('oper2', [(174, (3.9, 7.4, .0))], {174: dict(E=(-.50, .3), D=(.50, .2), r=-30), 200: dict(D=(.62, -.62)), 212: dict(D=(.50, .3))}, [(174, 'neutro'), (200, 'fala')], 174, 227, U=.62, sem=6)]
def B2(Q, q): pinta(Q, q, _B2()); solda(Q, q, (-.9, 14.6, 2.3), 170, 230, 1.5, 3); solda(Q, q, (4.7, 15.2, 3.6), 170, 230, 1.3, 9); titulo(Q, q, 202, 220, 'SCRAP', xy=(540, 330), t=200, cor='#FF6A4A')
# ---------------------------------------------------------------- C1, C2: knife and cold
@uma
def _C1(): return [Ator('capk', [(209, (3.55, .15))], {209: dict(E=(-.15, .34, -.36), D=(-.15, .34, -.28), r=48), 240: dict(cab=-6, inc=-3), 252: dict(D=(.50, .02, .10), cab=4)}, [(209, 'orgulho'), (250, 'esperto')], 209, 269, U=.62, sem=2)]
def C1(Q, q): pinta(Q, q, _C1()); brilho_m(Q, q, (2.7, 6.5, 2.6), 234, 262, 2.6); brilho_m(Q, q, (3.4, 6.5, 4.0), 246, 270, 1.6)
NP = plano.CAIS_N
def ponta(q): return tuple(no_carro(pose_b(q, NP, .45), (22.75, -.25, -1.60)))
@uma
def _C2():
    b = lambda q: tuple(no_carro(pose_b(q, NP, .45), (21.55, 0, -.80))); al = lambda q: tuple(no_carro(pose_b(q, NP, .45), (22.35, -.55 + .20 * math.sin(q * .55), -1.05)))
    h = Ator('heroi', [(251, (0, 0, 0))], {251: dict(E=(-.60, .1), D=(.5, .5), r=20, ag=.55, fr=30, wD=1), 303: dict(ag=.0, fr=0, wD=0, D=(.60, -.10), E=(-.62, .2))}, [(251, 'foco'), (290, 'susto'), (306, 'duvida')], 251, 361, U=.60, sem=2, base=b, sombra=0, liD=al, frente=lenco(lambda q: True), olhar=[(251, lambda q: ponta(q)), (304, (4.4, .8, 1.3))])
    p = Ator('patrao', [(251, (4.55, .75))], {251: dict(E=(-.50, .3), D=(.50, .3), r=100), 303: dict(D=(.70, -.12), E=(-.56, .10), r=52, inc=5, ramp=4), 316: dict(D=(.66, -.62), E=(-.66, -.62), inc=-3), 332: dict(D=(.72, -.05), E=(-.60, -.40), inc=7, ramp=4), 344: dict(D=(.60, .10), E=(-.60, .10), inc=2)}, [(251, 'confuso'), (300, 'ordem'), (351, 'bravo')], 251, 361, U=.62, sem=5, fala=(302, 351), olhar=[(251, (2.4, 6.4, .5)), (318, None), (332, (2.4, 6.4, .5))]); return h, p
def _ranho(Q, s, u):
    x, y = float(s[0]), float(s[1]); g = cur([(x, y - u * .75), (x + u * .20, y - u * .15), (x + u * .30, y + u * .22), (x, y + u * .48), (x - u * .30, y + u * .22), (x - u * .20, y - u * .15)], True, .8); Q.pinta(lambda c: (c.drawPath(g, S(max(4., u * .13))), c.drawPath(g, F('#8CF0B4', 1, gl((x - u * .3, y), (x + u * .3, y), ['#D8FFE4', '#6CDC98', '#2E9A62'], None))), c.drawPath(el(x - u * .10, y + u * .10, u * .06, u * .10), F('#FFFFFF', .9))))
def C2(Q, q):
    h, p = _C2(); h.desenha(Q, q); p.desenha(Q, q); P = np.array(ponta(q))
    for a in (252, 274, 296):   # a cold: drops from the tip of the nose
        t = q - a
        if 0 <= t < 26: k = min(1, t / 11.); w = P + [0, 0, -.12 - .10 * k - max(0, t - 11) ** 2 * .006]; s, z, f = proj(q, w); u = f / z * .80 * k; (_ranho(Q, s, u) if w[2] > -1.55 else None)
    titulo(Q, q, 285, 304, 'ACHOO!', xy=(560, 330), t=170, cor='#8AF0C8')
# ---------------------------------------------------------------- D1, D2: bets and a smile
@uma
def _D1():
    xk, xn = plano.MESA; T = []
    for i, (n_, x, y) in enumerate((('riso1', xk - .92, .15), ('ruiva', xk - .42, 1.0), ('barba', xk + .30, 1.02), ('trab2', xk + .95, .30), ('roxa', xk - 1.45, .85))):
        K = {343: dict(E=(-.44, .5), D=(.44, .5), r=(60, 10, -10, -60, 40)[i])}
        for k in range(4): a = 346 + i * 4 + k * 19; K[a] = dict(D=(.52, -.70), ag=.14, ramp=4); K[a + 4] = dict(pula=.14, ag=-.05, ramp=4); K[a + 8] = dict(pula=0, ag=.05, D=(.40, .20), ramp=4)
        T.append(Ator(n_, [(343, (x, y))], K, [(343, 'uau'), (380, 'feliz')], 343, 419, U=.58, sem=i * 3, olhar=[(343, (xk, .2, .9)), (398, (xn, .2, 1.)) if i in (2, 3) else (343, (xk, .2, .9))]))
    h = Ator('heroi', [(343, (xn + .88, .10))], {343: dict(E=(-.42, .8), D=(.44, .4), r=-46), 372: dict(D=(.50, .10), fr=8), 386: dict(D=(.44, .7), fr=0), 398: dict(E=(-.60, .25), D=(.60, .25), r=-14, cab=5)}, [(343, 'neutro'), (372, 'foco'), (392, 'sorri')], 343, 419, U=.60, sem=2, olhar=[(343, (xn, .2, .8)), (396, None)]); return T, h
def D1(Q, q):
    T, h = _D1(); pinta(Q, q, T + [h]); xk, xn = plano.MESA; [escrito(Q, q, (x, .73, 1.86), t, .30, cr, frente=.12) for x, t, cr in ((xk, 'KNIFE', '#2A2832'), (xn, 'CLOWN', '#D8302E'))]
    [moedas(Q, q, a, (xk + dx, .1, 1.1), (xk, .22, 1.2), 4, 2, 13, .28, .05, a) for a, dx in ((350, -.8), (364, .8), (378, -.5), (392, .6))]
    if 374 <= q < 384: moedas(Q, q, 374, (xn + .5, .12, 1.15), (xn + .02, .16, .82), 1, 1, 9, .25, .05)
def tinta_q(q): return min(max((q - 416) / (14 * 2.6), 0), 1)
def _pincel_p(q): u = 1 - tinta_q(q); x = 12.2 + 7. * u; z = 1.0 + 1.0 * (2 * u - 1) ** 2 + .22 * math.sin(q * 1.2); return no_carro(pose_b(q, NP, .15), (x, -float(meia(x, z, False)) - .10, z))
def vara_p(c, s, q):
    """long brush pole that reaches the hull"""
    a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = s.m; p, _, _ = proj(q, _pincel_p(q)); t = m.I @ (p - m.p0) - s.Hc; m0 = (a + b) / 2; u = t - m0; u = u / (np.hypot(*u) + 1e-6); g = [tuple(map(float, x)) for x in (m0 - u * .45, t)]; c.drawLine(*g[0], *g[1], S(.085)); c.drawLine(*g[0], *g[1], S(.045, '#D8A060')); c.drawPath(el(float(t[0]), float(t[1]), .15, .12), F('#F03A2A')); c.drawPath(el(float(t[0]), float(t[1]), .15, .12), S(.035))
@uma
def _D2():
    xp = lambda q: (-19 + 12.2 + 7. * (1 - tinta_q(q)) + .5, .95 - .0, 0); pt = Ator('pintor', lambda q: xp(q), {401: dict(E=(-.10, .50, .10), D=(.20, .55, .30), r=172), 456: dict(D=(.62, -.60), r=60)}, [(401, 'feliz')], 401, 486, U=.56, sem=3, frente=lambda c, s, q: vara_p(c, s, q) if q < 455 else None, box=(-4, 4, -8, 2))
    ri = lambda n_, x, y, r, s_, a: Ator(n_, [(401, (x, y))], {401: dict(E=(-.44, .5), D=(.70, -.25), r=r), a: dict(E=(-.12, .42), D=(.12, .42), fr=14), a + 9: dict(ag=.12, ramp=4), a + 14: dict(ag=-.02, ramp=4), a + 19: dict(ag=.12, ramp=4), a + 24: dict(ag=-.02, ramp=4), a + 30: dict(D=(.74, -.30), fr=-3, ag=0), a + 42: dict(E=(-.12, .42), D=(.12, .42), fr=14, ag=.1)}, [(401, 'feliz')], 401, 486, U=.62, sem=s_)
    h = Ator('heroi', [(401, (-3.15, -1.5))], {401: dict(E=(-.44, .8), D=(.44, .8), r=150), 440: dict(cab=8, E=(-.62, .30), D=(.62, .30)), 462: dict(r=16, cab=0, E=(-.44, .7), D=(.44, .7))}, [(401, 'neutro'), (462, 'cansado')], 401, 486, U=.60, sem=2, olhar=[(401, (-3.5, 4, 3.2)), (464, None)])
    return [pt, ri('ruiva', -5.5, -1.0, 120, 4, 430), ri('riso1', 2.0, .6, -100, 7, 424), ri('verm', -4.7, .1, 100, 9, 438), h]
def D2(Q, q): pinta(Q, q, _D2()); titulo(Q, q, 452, 478, 'THE CLOWN', xy=(540, 310), t=150)
# ---------------------------------------------------------------- E1, E2: day one, day two
AK = lambda k: (k - 468) * .10
def E1(Q, q):
    fuma(Q, q, (10, 8, 0), FK, 468, 582, anda=AK, tam=1.5, vento=(-9, 0, 1.6)); fuma(Q, q, (-34, -5, 0), FN_, 468, 582, CLARA, tam=1.1, vento=(-7, 0, 1.4)); P = (31.5 + AK(q), 7, .8); poeira(Q, q, lambda k: (30.6 + AK(k), 6.6, 1.0), 1.5, 468, 2, cont=(468, 582), vida=20, cor=('#DDF2F6', '#FFFFFF', '#FFFFFF'), vx=-9, vz=1.5, alfa=.7, prof=False)
    [gaivota(Q, q, (30 - i * 4 - (q - 468) * .05, -12 + i * 2, 11 - i * 1.3), 1., i * 2.2) for i in range(3)]; titulo(Q, q, 480, 526, 'DAY 1', xy=(540, 330), t=200); titulo(Q, q, 531, 572, 'DAY 2', xy=(540, 330), t=200)
@uma
def _E2():
    b = lambda q: pe(q, (0, 0, .25), 17.9, -1.0, am=.6, f=1.4); K = {564: dict(E=(-.46, .30), D=(.62, -.66), r=30)}
    for i, a in enumerate(range(568, 612, 6)): K[a] = dict(D=(.40, -.78) if i % 2 else (.80, -.52), cab=5 * (-1) ** i, ramp=5)
    return [Ator('heroi', [(564, (0, 0, 0))], K, [(564, 'feliz')], 564, 614, U=1.0, sem=2, base=b, sombra=0)]
def E2(Q, q): pinta(Q, q, _E2()); poeira(Q, q, (20.8, -1.4, .4), 1.0, 564, 2, cont=(564, 614), vida=18, cor=('#DDF2F6', '#FFFFFF', '#FFFFFF'), vx=-9, vz=1.2, alfa=.7, prof=False); gaivota(Q, q, (20.5, -3, 8.6 + .02 * (q - 564)), .9, 1.)
# ---------------------------------------------------------------- F1: the wall of water
@uma
def _F1(): return [Ator('capk', [(596, (0, 0, 0))], {596: dict(E=(-.44, .3), D=(.80, -.10), r=62), 630: dict(D=(.74, -.46), inc=-4), 646: dict(D=(.84, -.06), inc=6), 664: dict(E=(-.70, -.40), D=(.70, -.40), inc=-5)}, [(596, 'ordem'), (640, 'bravo'), (662, 'furia')], 596, 701, U=1.0, sem=2, base=lambda q: pe(q, (0, 0, .1), 17.6, -1.2, am=1.2), sombra=0)]
def F1(Q, q):
    fuma(Q, q, (0, 0, .1), FK, 596, 701, tam=1.5, vento=(-10, 0, 1.6)); pinta(Q, q, _F1()); k = lisa((q - 606) / 56.)
    for i, (x, y) in enumerate(((21.4, -.9), (20.0, -2.0), (18.2, -3.2))): poeira(Q, q, (x, y, .8 + 1.9 * k), 1.0 + .5 * k, 596 + i, 2, cont=(596 + i, 701), vida=15, cor=('#CFEAF2', '#FFFFFF', '#FFFFFF'), vx=-8, vz=1.4, alfa=.5, prof=False, seed=i)
    for a in range(612, 700, 14): espirro(Q, q, (21.2, -1.4, 1.4 + k), a, 1.0 + k, 16, a, 24)
    empurra(Q, q, (27.6, -2.2, 2.0), (23.4, -1.8, 2.0), 640, 692, 1.0, ('#FFF0A8', '#FFD23E', '#F08A1E'), 0, .5)
# ---------------------------------------------------------------- F2, G2, G3: boiler room
def _pa_ciclo(q0, n, per, lado, a0):
    """scoop, turn, throw"""
    K = {}
    for i in range(n): a = a0 + i * per; K[a] = dict(E=(-.10, .42, -.62), D=(.34, .62, -.86), r=-78 if lado < 0 else 100, ag=.24, fr=18, ramp=6); K[a + per // 2] = dict(E=(-.14, .40, -.36), D=(.30, .74, -.28), r=175 if lado < 0 else 168, ag=.02, fr=4, ramp=6); K[a + per // 2 + 6] = dict(D=(.24, .92, .00), E=(-.10, .60, -.14), fr=16, ramp=3)
    return K
@uma
def _F2():
    a = {683: dict(E=(-.10, .42, -.62), D=(.34, .62, -.86), r=-78, ag=.2)}; a.update(_pa_ciclo(683, 3, 22, -1, 688)); a[754] = dict(E=(-.46, .55), D=(.40, .30, -.70), r=-60, ag=0, fr=0); a[772] = dict(r=10, E=(-.66, .10), D=(.60, .20))
    b = {683: dict(E=(-.10, .42, -.62), D=(.34, .62, -.86), r=100, ag=.2)}; b.update(_pa_ciclo(683, 3, 22, 1, 694)); b[758] = dict(E=(-.46, .55), D=(.40, .30, -.70), r=-70, ag=0, fr=0); b[776] = dict(r=-14, E=(-.60, .20), D=(.64, .10))
    x = Ator('fog1', [(683, (-2.15, 1.25))], a, [(683, 'foco'), (756, 'confuso'), (772, 'medo')], 683, 795, U=.62, sem=3, frente=pa_c(lambda q: float(q < 752 and ((q - 688) % 22) < 13)), olhar=[(683, None), (756, (-3.3, 1.9, .2)), (778, None)])
    y = Ator('fog2', [(683, (.55, 1.45))], b, [(683, 'foco'), (760, 'confuso'), (776, 'susto')], 683, 795, U=.62, sem=6, frente=pa_c(lambda q: float(q < 758 and ((q - 694) % 22) < 13)), olhar=[(683, None), (760, (-3.3, 1.9, .2)), (780, None)]); return [x, y]
def _brasas(Q, q, q0, q1, xs=(-1.25, 1.65)):
    for x in xs: Q.faiscas(q, [dict(q0=a, n=3, p=tuple(map(float, proj(q, (x, 3.1, 1.1))[0])), ang=(-140, -40), v=(3, 8), g=-.06, vida=(16, 30), seed=a + int(x * 10), esp=5) for a in range(q0 + int(abs(x)) % 3, q1, 6)])
def F2(Q, q): _brasas(Q, q, 676, 795); pinta(Q, q, _F2()); titulo(Q, q, 738, 768, 'DAY 3', xy=(540, 310), t=190); titulo(Q, q, 770, 787, 'NO COAL!', xy=(540, 310), t=170, cor='#FF6A4A')
@uma
def _G2():
    joga = lambda q0s, r: {**{777: dict(E=(-.36, .20), D=(.36, .20), r=r)}, **{a: v for q in q0s for a, v in ((q - 9, dict(E=(-.44, -.55), D=(.44, -.55), fr=-10, ag=.12, ramp=5)), (q, dict(E=(.30, .70, .10), D=(.30, .70, .10), fr=20, ag=0, ramp=4)), (q + 9, dict(E=(-.44, .5), D=(.44, .5), fr=0)))}}
    x = Ator('fog1', [(777, (-1.05, -.05))], joga((798, 824), 168), [(777, 'foco')], 777, 854, U=.62, sem=3); y = Ator('fog2', [(777, (1.0, -.1))], joga((811,), -172), [(777, 'foco')], 777, 854, U=.62, sem=6)
    c = Ator('capk', [(777, (2.35, .7))], {777: dict(E=(-.46, .3), D=(.74, -.12), r=-40), 796: dict(D=(.80, -.36), inc=-4), 810: dict(D=(.74, .0), inc=5, ramp=4), 826: dict(D=(.80, -.36), inc=-3), 838: dict(D=(.74, .0), inc=5, ramp=4)}, [(777, 'ordem'), (810, 'furia'), (836, 'grita')], 777, 854, U=.62, sem=4, olhar=[(777, (0, 2., 1.2))]); return [x, y, c]
def G2(Q, q):
    _brasas(Q, q, 770, 854); pinta(Q, q, _G2()); titulo(Q, q, 788, 834, 'DAY 4', xy=(540, 310), t=190)
    for i in range(3): a = 797 + 13 * i + 15; x = (-1.25, 1.65, -1.25)[i]; Q.brilho(*map(float, proj(q, (x, 3.1, 1.2))[0]), 260, '#FF9A3E', .8 * max(0, 1 - abs(q - a) / 9.)); Q.faiscas(q, [dict(q0=a, n=22, p=tuple(map(float, proj(q, (x, 3.1, 1.1))[0])), ang=(-160, -20), v=(6, 17), g=.5, vida=(12, 26), seed=i, esp=7)])
@uma
def _G3():
    emp = lambda dx: (lambda q: (plano.cama_G(q)[0] + dx, plano.cama_G(q)[1] - 1.34, 0)); T = []
    for i, (n_, dx) in enumerate((('fog1', -.42), ('fog2', .42))): T.append(Ator(n_, emp(dx), {836: dict(E=(.24, .74, -.30), D=(.24, .74, -.30), r=180, fr=18), 902: dict(E=(-.44, .6), D=(.44, .6), r=70, fr=0)}, [(836, 'foco'), (902, 'confuso')], 836, 946, U=.60, sem=3 + i * 3, olhar=[(836, None), (904, (.9, .2, 1.2))]))
    c = Ator('capk', [(836, (1.50, .60)), (868, (1.48, .60)), (894, (.98, .12))], {836: dict(E=(.37, .44, -.42), D=(.37, .44, -.42), r=-40), 896: dict(r=8), 909: dict(ag=.10, ramp=3), 914: dict(ag=0, inc=-6, ramp=4), 926: dict(inc=5)}, [(836, 'triste'), (880, 'medo'), (905, 'grita'), (936, 'medo')], 836, 946, U=.64, sem=4, fala=(908, 935), frente=travesseiro(1., lambda q: lisa((q - 907) / 4)), olhar=[(836, lambda q: np.array(plano.cama_G(q)) + [0, 0, .4]), (900, None)]); return T, c
def G3(Q, q): _brasas(Q, q, 828, 946); T, c = _G3(); pinta(Q, q, T + [c]); titulo(Q, q, 854, 886, 'DAY 5', xy=(540, 310), t=190)
# ---------------------------------------------------------------- H1, I1: silence, then a nose
def H1(Q, q): fuma(Q, q, (0, 0, 0), FK, 928, 958, ('#8A8A94', '#A8AAB4', '#C4C8D0'), tam=1.0, vento=(-1.2, 0, 2.4), vida=46, alfa=.55, adianta=30); pinta(Q, q, _H1()); titulo(Q, q, 990, 1020, 'NO FUEL', xy=(540, 330), t=180)
@uma
def _H1(): return [Ator('capk', [(928, (0, 0, 0))], {928: dict(E=(.37, .44, -.42), D=(.37, .44, -.42), r=40), 980: dict(cab=9, ag=.08)}, [(928, 'medo'), (966, 'triste')], 928, 1033, U=1.15, sem=4, base=lambda q: pe(q, (0, 0, 0), 17.2, -1.4, am=.5), sombra=0, frente=travesseiro(1.))]
def I1(Q, q): x = plano.vem_I(q); poeira(Q, q, lambda k: (plano.vem_I(k) + 20.5, -.9, .1), .9, 1015, 2, cont=(1040, 1105), vida=20, cor=('#D4E0E6', '#F4F8FA', '#FFFFFF'), vx=-2, vz=1.0, alfa=.5, prof=False); [Q.brilho(*map(float, proj(q, (x + 21.2, -1.2, .6))[0]), 60, '#FFFFFF', .0)]
# ---------------------------------------------------------------- J1, K1: the trick
def bichos(Q, q, L_, y, vel):
    for i, (x, z, U, cr, k) in enumerate(L_): nada(Q, q, (x + vel * (q - 1087) * k, y + .4, z + .12 * math.sin(q * .1 + i)), U, 1, 0, cor=cr)
def J1(Q, q):
    neve(Q, q, (4, 32, plano.YC, plano.YC + 1, -16, -.8), 60, 3, t=.05, cai=0.); bichos(Q, q, ((8, -9.5, 1.0, TRUTA, 1.), (4, -11.5, .8, ROSAP, 1.1), (11, -13.2, 1.1, PRATA, .9)), plano.YC, .05); agua_c(Q, q, plano.YC, plano.h_J, -8, 46, alfa=(.36, .14, .36))
    fn = lambda x: plano.h_J(x, q) + .25; curva_m(Q, q, fn, 14.5, 27.5, plano.YC - .02, '#FFD23E', 22, ate=lisa((q - 1140) / 16.) if q >= 1140 else 0) if q >= 1141 else None
    titulo(Q, q, 1150, 1172, 'WAVE', P=(22.2, plano.YC, 4.3), t=130); empurra(Q, q, (12.2, plano.YC, 1.1), (18.6, plano.YC, 1.1), 1174, 1212, 1.5, ('#FFF0A8', '#FF8A3E', '#D8481E'), 0, .6)
def K1(Q, q):
    neve(Q, q, (4, 32, plano.YC, plano.YC + 1, -16, -.8), 60, 5, t=.05, cai=0.); bichos(Q, q, ((2, -10.5, 1.0, ROSAP, 1.), (-2, -12.5, .9, TRUTA, .9)), plano.YC, .05); agua_c(Q, q, plano.YC, plano.h_K, -8, 46, alfa=(.36, .14, .36)); y = plano.YC - .02; s = lisa((q - 1330) / 24.); some = min(1, (1352 - q) / 6.)
    circulo(Q, q, (21.4, plano.YC, -2.35), 2.7, 1208, 1234)
    curva_m(Q, q, lambda x: plano.onda_navio(x) * (1 - s) + .25, 14.5, 27.5, y, '#FFD23E', 20, alfa=some if q < 1352 else 0)
    if 1226 <= q < 1352: curva_m(Q, q, lambda x: plano.onda_nariz(x) * (1 - s) + .25 - .9 * 0, 14.5, 27.5, y - .02, '#FF4A36', 20, ate=lisa((q - 1226) / 26.) if q < 1254 else 1., alfa=some)
    seta_v(Q, q, (21.6, y, 4.5), 1288, 1338, True, 1.7, '#FFD23E', 'UP', 100); seta_v(Q, q, (21.6, y, -4.2), 1312, 1338, False, 1.7, '#FF6A56', 'DOWN', 100)
    if q >= 1347: curva_m(Q, q, lambda x: plano.h_K(x, q) + .25, 14.5, 27.5, y, '#6CE07A', 22, ate=lisa((q - 1347) / 8.))
    titulo(Q, q, 1348, 1372, 'GONE!', P=(22.4, y, 3.4), t=150, cor='#6CE07A')
# ---------------------------------------------------------------- P1: headphones
@uma
def _P1():
    som = plano.SOME; K = {1354: dict(E=(-.52, -.32), D=(.52, -.32), r=14, inc=3), 1374: dict(E=(-.50, -.42), D=(.50, -.42)), 1392: dict(E=(-.40, .72), D=(.40, .72)), som + 4: dict(E=(-.42, .7), D=(.42, .7), cab=6), 1448: dict(D=(.50, .02, .20), cab=-3)}
    e = senta('eu', XA, FILA(0), K, [(1354, 'furia'), (1376, 'cansado'), (1394, 'neutro'), (som, 'uau'), (1442, 'feliz')], 1354, 1476, sem=2, frente=lambda c, s, q: fones(c, s, q) if q >= 1376 else None); v = senta('vizinho', XB, FILA(0), {1354: dict(E=(-.40, .80), D=(.40, .80), cab=-9, r=-14)}, [(1354, dict(o='dorme', b='grito', s=(0, -4)))], 1354, 1476, sem=5); return e, v
def P1(Q, q):
    e, v = _P1(); som = plano.SOME; q < som and v.desenha(Q, q); e.desenha(Q, q); H_ = (XA, FILA(0) - .1, 1.36); al = 1382
    ruido_o(Q, q, H_, 1354, som, 1.2, .42, '#FF5A3A', 3, 9, 1, .045); ruido_o(Q, q, H_, 1354, som, 1.2, .42, '#FF5A3A', 3, 9, -1, .045)
    if q >= som: poeira(Q, q, (XA, FILA(0), 1.1), 1.6, som, 9, vida=13, cor=('#FFE8D8', '#FFFFFF', '#FFFFFF'), alfa=.45, prof=False); [gaivota(Q, q, (-3.2 + i * 1.9 + (q - som) * .022, 7.5 + i, 2.9 - i * .5), .42, i * 2.) for i in range(3)]
    titulo(Q, q, 1356, 1378, 'BRRRR', xy=(540, 330), t=180, cor='#FF6A4A'); titulo(Q, q, som + 4, 1450, 'SILENCE', xy=(540, 330), t=160)
# ---------------------------------------------------------------- L1: hidden under almost every giant ship
@uma
def _L1(): return [_pescador()]
def _pescador(): return Ator('pesc', [(1458, (0, 0, 0))], {1458: dict(E=(-.40, .55), D=(.34, .50), r=26), 1530: dict(E=(-.62, -.4), D=(.62, -.4), r=-60)}, [(1458, 'sorri'), (1524, 'susto')], 1458, 1564, U=1.5, sem=3, base=lambda q: (79.6, -5.1, .55), sombra=0, Lp=.72, frente=vara() if 0 else None, olhar=[(1458, None), (1520, (66, -8, -3))])
def L1(Q, q):
    neve(Q, q, (40, 86, plano.YL, plano.YL + 1, -34, -2), 70, 3, t=.09, cai=0.); [nada(Q, q, (50 + i * 7 + (q - 1458) * .07, plano.YL + .5, -14 - (i % 3) * 3.), 1.7, 1, 0, cor=(TRUTA, PRATA, ROSAP)[i % 3]) for i in range(5)]; agua_c(Q, q, plano.YL, plano.h_L, -70, 170, -60, alfa=(.30, .14, .34)); pinta(Q, q, _L1()); circulo(Q, q, (66.5, plano.YL, -5.), 6.2, 1524, 1564); titulo(Q, q, 1532, 1556, 'HIDDEN', xy=(540, 330), t=180)
# ---------------------------------------------------------------- M1: the rope
@uma
def _M1():
    zb = lambda q: 1.15 + .12 * math.sin(q * .08 + 2) + float(conves(-20.2)) - .55; za = lambda q: .10 * math.sin(q * .085) + float(conves(20.2)) - .55
    h = Ator('heroi', [(1546, (0, 0, 0))], {1546: dict(E=(-.44, .5), D=(.60, .10), r=-46), 1560: dict(D=(.66, -.55), inc=8, ag=.08, ramp=5), 1570: dict(D=(.40, .70, .05), inc=-8, ag=0, ramp=4), 1584: dict(D=(.50, .5), E=(-.60, .25), inc=0, r=-38), 1598: dict(D=(.64, -.05), cab=5), 1612: dict(cab=-4)}, [(1546, 'sorri'), (1566, 'foco'), (1584, 'esperto'), (1594, 'fala'), (1620, 'feliz')], 1546, 1630, U=.62, sem=2, base=lambda q: (2.15, -.35, zb(q)), sombra=0, tombo=4., fala=(1596, 1619), olhar=[(1546, (-1.8, 0, 6.5))])
    c = Ator('capk', [(1546, (0, 0, 0))], {1546: dict(E=(.37, .44, -.42), D=(.37, .44, -.42), r=46), 1584: dict(inc=-8, ramp=4), 1590: dict(inc=2), 1606: dict(cab=9)}, [(1546, 'uau'), (1582, 'susto'), (1592, 'triste')], 1546, 1630, U=.62, sem=4, base=lambda q: (-1.60, -.30, za(q)), sombra=0, tombo=4., frente=travesseiro(1.), olhar=[(1546, (2.2, 0, 6.6))]); return h, c
def M1(Q, q):
    h, c = _M1(); c.desenha(Q, q); h.desenha(Q, q); t = min(max((q - 1569) / 15., 0), 1); A = np.array([1.75, -.75, 6.45]); B_ = np.array([-1.27, -.75, 6.25])
    if q >= 1570: P = [A + (B_ - A) * t * u + np.array([0, 0, (1.3 * t * (1 - .75 * lisa((q - 1584) / 12.)) * 4 * u * (1 - u)) * (1 if q < 1590 else 1 - 1.55 * lisa((q - 1586) / 10.))]) for u in np.linspace(0, 1, 16)]; corda2(Q, q, P, .075); p, z, f = proj(q, B_ if t >= 1 else P[-1]); k = f / z * .16; Q.pinta(lambda c_: (c_.drawPath(el(float(p[0]), float(p[1]) + k * .8, k * .75, k), S(k * .55)), c_.drawPath(el(float(p[0]), float(p[1]) + k * .8, k * .75, k), S(k * .30, '#E8C07A'))))
