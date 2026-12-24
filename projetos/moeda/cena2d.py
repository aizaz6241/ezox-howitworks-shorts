# cena2d.py : the barber who shaved coins, one function per scene
from moeda2d import *
from plano import NQ, BAN, ZC, CAFE, GIG
import plano as PL
OR = orelhas(1.)
# ---------------------------------------------------------------- A1, N1: the giant coin in the barber chair
def _corte_A(q): a = math.radians(-16 + 6 * math.sin(q * .16)); return (GIG['p'][0] + .60 * math.cos(a), .10, GIG['p'][2] + .60 * math.sin(a))
def _barb_A(q0, qf, K=None, P=None):
    alvo = lambda q: tuple(np.array(_corte_A(q)) + [.36, -.10, -.05]); K = K or {}; K0 = dict(E=(-.7, .0), D=(.62, .30), wE=1, r=-34, inc=-4, ag=.05); return Ator('barb', P or [(q0, (1.16, .12))], {q0: dict(K0), **K}, [(q0, 'foco'), (max(q0, 0) + 34, 'feliz') if q0 == 0 else (q0 + 1, 'foco')], q0, qf, U=.60, sem=2, liE=alvo, frente=navalha('E', lambda q: 186 + 6 * math.sin(q * .16), cabo=-150), sombra=.3, olhar=[(q0, (.3, 0, 1.5))])
def _fregues(q0, qf): return Ator('riso1', [(q0, (-1.12, 1.35))], {q0: dict(E=(-.44, .8), D=(.44, .8), r=46), q0 + 30: dict(cab=-8), q0 + 52: dict(E=(-.60, .15), D=(.44, .7), cab=6)}, [(q0, 'confuso')], q0, qf, U=.60, sem=5, sombra=.3, olhar=[(q0, (0, .2, 1.4))])
@uma
def _A1(): return [_barb_A(0, 90), _fregues(0, 90)]
def A1(Q, q):
    pinta(Q, q, _A1()); raspas(Q, q, _corte_A, -20, 90, .7); brilho_m(Q, q, (-.34, 0, 1.72), 14, 34, .5)
@uma
def _N1(): return [_barb_A(1635, NQ + 9), _fregues(1635 , NQ + 9)]
def N1(Q, q): pinta(Q, q, _N1()); raspas(Q, q, _corte_A, 1620, NQ + 9, .7); brilho_m(Q, q, (-1.46, -1.76, 1.24), 1648, 1668, .22); titulo(Q, q, 1660, 1694, 'STILL THERE', xy=(540, 330), t=130)
# ---------------------------------------------------------------- B1: he gets paid; B2: the shave
@uma
def _B1():
    a = Ator('barb', [(62, (-.62, .30))], {62: dict(E=(-.44, .7), D=(.44, .5), r=52), 84: dict(D=(.72, .06), fr=6), 106: dict(D=(.52, -.34), r=22, fr=0), 124: dict(cab=6)}, [(62, 'sorri'), (106, 'uau'), (126, 'esperto')], 62, 151, U=.60, sem=2, frente=mao_moeda(.23, quando=lambda q: q >= 90, gira=lambda q: 1 if q < 108 else .6 + .4 * math.cos((q - 108) * .3)), sombra=.3)
    b = Ator('pal', [(62, (.62, .34)), (112, (.64, .34)), (151, (1.5, .1))], {62: dict(E=(-.72, .10), D=(.44, .8), r=-54, fr=4), 90: dict(E=(-.50, .4), fr=0), 98: dict(D=(.52, -.62)), 112: dict(D=(.44, .7))}, [(62, 'feliz')], 62, 151, U=.60, sem=6, frente=mao_moeda(.23, 'E', quando=lambda q: q < 90), sombra=.3); return [a, b]
def B1(Q, q): pinta(Q, q, _B1()); brilho_m(Q, q, (-.24, .1, 1.78), 110, 134, .55); titulo(Q, q, 119, 141, 'REAL SILVER', xy=(540, 330), t=130)
def _barb_banco(q0, qf, ang, lam, K=None, caras=None, x=-.38, olhar=None, y=.52):
    alvo = lambda q: PL.pivo(PL.borda(ang(q), 1.0, -.08), ang(q)); return Ator('barb', [(q0, (x, y))], {q0: dict(E=(-.40, .40), D=(.6, .1), wD=1, r=10, fr=8, ag=.03), **(K or {})}, caras or [(q0, 'foco')], q0, qf, U=.60, sem=2, liD=alvo, frente=None, sombra=.3, olhar=olhar or [(q0, (BAN['x'], 0, ZC + .2))])
def lamina(Q, q, ang, k=1., off=-34, cabo=-100, braco=None, P=None):
    """razor drawn in front of the coin, blade flat on the edge"""
    P = PL.borda(ang(q), 1.0, -.08) if P is None else P(ang(q)); p, z, f = proj(q, P); u = f / z * .50; gr_ = -math.degrees(ang(q)) - 90; g = navalha('X', lambda q: 0., cabo=cabo)
    s = D(J={'X': (0, 0)})
    def f_(c): c.save(); c.translate(float(p[0]), float(p[1])); c.rotate(gr_ + 180 + off * 0); c.translate(-.50 * u, -.085 * u); c.scale(u, u); (braco and (c.save(), c.rotate(-(gr_ + 180)), c.drawPath(cur([(-.03, .02), *braco]), S(.17)), c.drawPath(cur([(-.03, .02), *braco]), S(.105, '#8A8696')), c.restore())); g(c, s, q); c.drawPath(el(-.03, .02, .105, .085), F('#FFFFFF')); c.drawPath(el(-.03, .02, .105, .085), S(.034)); c.drawLine(-.05, -.02, .05, -.01, S(.022)); c.restore()
    Q.pinta(f_)
@uma
def _B2(): return [_barb_banco(133, 203, PL.ANG_B, 0, {186: dict(cab=6)}, [(133, 'foco'), (184, 'esperto')])]
def B2(Q, q): pinta(Q, q, _B2()); lamina(Q, q, PL.ANG_B); raspas(Q, q, lambda a: PL.borda(PL.ANG_B(a), 1.0, -.10), 149, 188, .5, passo=2); brilho_m(Q, q, PL.borda(math.radians(60), .8, -.2), 184, 203, .3)
@uma
def _H2(): return [_barb_banco(951, 1057, PL.ANG_H, 0, {1034: dict(cab=7), 1040: dict(E=(-.62, -.40))}, [(951, 'uau'), (985, 'esperto'), (1010, 'foco'), (1036, 'feliz')])]
def H2(Q, q): pinta(Q, q, _H2()); (lamina(Q, q, PL.ANG_H) if q >= 1008 else None); raspas(Q, q, lambda a: PL.borda(PL.ANG_H(a), 1.0, -.10), 1015, 1035, .6, passo=1); brilho_m(Q, q, PL.borda(math.radians(130), .75, -.2), 966, 990, .4); brilho_m(Q, q, PL.borda(math.radians(50), .7, -.2), 992, 1010, .3)
# ---------------------------------------------------------------- C1: nobody notices; C2: the heap
BAK = (.55, 1.62)
@uma
def _C1():
    a = Ator('barb', [(185, (-1.5, .1)), (206, (-.62, .16)), (286, (-.62, .16))], {185: dict(E=(-.44, .7), D=(.44, .5), r=60), 206: dict(D=(.74, -.04), r=74, fr=8), 226: dict(D=(.50, .3), fr=0), 238: dict(E=(.24, .62, -.30), D=(.24, .62, -.30), r=34), 254: dict(r=4), 262: dict(cab=9)}, [(185, 'feliz'), (238, 'sorri'), (254, 'esperto')], 185, 286, U=.60, sem=2, frente=junto(mao_moeda(.22, R=.97, quando=lambda q: q < 220), lambda c, s, q: pao2(c, s) if q >= 240 else None), sombra=.3)
    b = Ator('pade', [(185, BAK)], {185: dict(E=(-.40, .4), D=(.40, .4), r=-22), 212: dict(E=(-.74, -.02), fr=8, r=-30), 226: dict(E=(-.46, -.20), D=(.40, .3), fr=0), 236: dict(E=(-.72, .10), D=(-.10, .16), fr=8), 246: dict(E=(-.44, .4), D=(.60, -.62), fr=0), 268: dict(D=(.44, .3))}, [(185, 'sorri'), (240, 'feliz')], 185, 286, U=.62, sem=4, frente=mao_moeda(.22, 'E', R=.97, quando=lambda q: 220 <= q < 236), sombra=0)
    return [a, b]
def pao2(c, s):
    a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; c.save(); c.translate(float(m[0]), float(m[1]) - .16); c.rotate(-14); g = el(0, 0, .56, .19); c.drawPath(g, F('#E09A48', 1, gl((0, -.2), (0, .2), ['#F6C070', '#D8883A', '#A85A20'], None))); c.drawPath(g, S(E)); [c.drawPath(cur([(x - .05, -.10), (x + .02, 0), (x + .09, .08)]), S(.045, '#FBE4B0')) for x in (-.32, -.12, .08, .28)]; c.restore()
def C1(Q, q): pinta(Q, q, _C1()); titulo(Q, q, 251, 276, 'SNEAKY', xy=(540, 320), t=170)
@uma
def _C2(): return [Ator('barb', [(268, (0., .80))], {268: dict(E=(-.50, .2), D=(.50, .2), r=0, fr=6), 290: dict(E=(-.66, -.30), D=(.66, -.30), fr=0), 304: dict(E=(-.58, -.62), D=(.58, -.62), pula=.06)}, [(268, 'uau'), (296, 'feliz')], 268, 328, U=.62, sem=2, sombra=.3, olhar=[(268, (0, 0, 1.1)), (300, None)])]
def C2(Q, q): pinta(Q, q, _C2()); [brilho_m(Q, q, (x, -.2, z), a, a + 14, .34) for x, z, a in ((-.12, 1.15, 286), (.14, 1.25, 296), (.0, 1.42, 306), (-.2, 1.08, 314))]
# ---------------------------------------------------------------- D1..D3: spoons, bathtub, toilet
@uma
def _D1(): return [Ator('barb', [(310, (0, .52))], {310: dict(E=(-.46, .35), D=(.50, .16), r=8, ag=.28), 326: dict(D=(.26, .10), fr=6), 338: dict(D=(.60, .30), fr=0), 352: dict(D=(.24, .06), fr=8)}, [(310, 'orgulho'), (326, dict(o='feliz', b='o')), (338, 'feliz')], 310, 373, U=.62, sem=2, frente=colher('D', lambda q: -150 if q < 336 else -160), sombra=0)]
def D1(Q, q): pinta(Q, q, _D1()); titulo(Q, q, 322, 358, 'MONTH 1', xy=(540, 320), t=170)
@uma
def _D2(): return [Ator('barb', [(355, (.08, .34, 0))], {355: dict(E=(-.62, -.28), D=(.56, -.10), r=6), 376: dict(E=(-.58, -.66), cab=-6), 390: dict(E=(-.66, -.36), D=(.60, -.40), cab=6), 402: dict(E=(-.58, -.64))}, [(355, 'feliz'), (384, 'orgulho'), (398, 'feliz')], 355, 418, U=.62, sem=2, base=lambda q: (0, 0, -.27 + .012 * math.sin(q * .2)), sombra=0, extra=dict(pernas=[]), frente=espuma_c)]
def espuma_c(c, s, q):
    r = random.Random(4)
    for i in range(11): x, y, k = -.44 + i * .088, .66 + .05 * math.sin(i * 2.1), r.uniform(.09, .15); c.drawPath(el(x, y, k, k), F('#FFFFFF')); c.drawPath(el(x, y, k, k), S(.018, '#9AB4CC'))
    c.save(); c.rotate(s.p.ang or 0); [(c.drawPath(el(x, y, k, k * .8), F('#FFFFFF')), c.drawPath(el(x, y, k, k * .8), S(.020, '#9AB4CC'))) for x, y, k in ((-.16, -.46, .14), (.16, -.46, .14), (0, -.54, .17), (.04, -.68, .10))]; c.restore()
def D2(Q, q):
    pinta(Q, q, _D2()); r = random.Random(2); B_ = []
    for i in range(12): u = ((q + r.uniform(0, 60)) / 60.) % 1; w = (r.uniform(-.9, .9), .1, 1.0 + 1.1 * u); p, z, f = proj(q, w); B_.append((float(p[0]) + 14 * math.sin(q * .1 + i), float(p[1]), f / z * r.uniform(.03, .075), 1 - u))
    Q.pinta(lambda c: [(c.drawPath(el(x, y, k, k), F('#DDF4FF', .35 * a)), c.drawPath(el(x, y, k, k), S(4, '#FFFFFF', a)), c.drawPath(el(x - k * .35, y - k * .35, k * .2, k * .2), F('#FFFFFF', a))) for x, y, k, a in B_]); titulo(Q, q, 367, 402, 'MONTH 2', xy=(540, 320), t=170)
@uma
def _D3(): return [Ator('barb', [(400, (0, .36, .24))], {400: dict(E=(-.40, .16), D=(.40, .16), r=0, ag=.42, fr=-4), 434: dict(E=(-.42, .50), D=(.42, .50)), 446: dict(cab=7)}, [(400, 'foco'), (434, 'orgulho')], 400, 466, U=.60, sem=2, pes='sentado', anda=False, sombra=0, frente=jornal, Lp=1.0)]
def D3(Q, q):
    f_, a, z = raios(Q, q, (0, 1.6, 1.9), 3.2, alfa=.5); camada_z(Q, q, f_, z, .1, .5); pinta(Q, q, _D3()); titulo(Q, q, 411, 432, 'MONTH 3', xy=(540, 300), t=170); [brilho_m(Q, q, (x, .2, zz), b, b + 14, .4) for x, zz, b in ((-.3, 2.15, 430), (.3, 2.1, 438), (.22, .9, 446))]
# ---------------------------------------------------------------- E1..E3: the coins shrink, the king looks
@uma
def _E1(): return [Ator('moca', [(448, (-.75, 1.25))], {448: dict(E=(-.44, .7), D=(.44, .7), r=16), 474: dict(D=(.40, -.30))}, [(448, 'duvida')], 448, 511, U=.60, sem=3, sombra=.3, olhar=[(448, (0, 0, 1.))]), Ator('velho1', [(448, (.65, 1.35))], {448: dict(E=(-.44, .7), D=(.44, .7), r=-12), 482: dict(E=(-.60, -.40), D=(.60, -.40))}, [(448, 'confuso'), (482, 'susto')], 448, 511, U=.60, sem=8, sombra=.3, olhar=[(448, (.2, 0, 1.))])]
def E1(Q, q): pinta(Q, q, _E1())
def _rei(q0, qf, K, caras, **k): return senta('reiz', 0, 2.62, K, caras, q0, qf, U=.62, sem=4, tras=orelhas(1., k.pop('mexe', lambda q: 0.)), **k)
@uma
def _E2():
    r = _rei(493, 595, {493: dict(E=(-.50, .55), D=(.52, .4), r=0), 520: dict(D=(.60, -.05)), 534: dict(D=(.30, -.02), fr=6), 560: dict(D=(.26, -.10), fr=14, cab=5), 574: dict(D=(.48, .0), fr=-6)}, [(493, 'orgulho'), (520, 'neutro'), (546, 'duvida'), (566, 'confuso'), (578, 'susto')], frente=mao_moeda(.16, R=.60, quando=lambda q: q >= 520))
    r.W[:, 2] += .37; g = [Ator('guarda', [(493, (1.22, 2.0))], {493: dict(E=(-.72, .05), D=(.44, .8), r=-50, fr=8), 522: dict(E=(-.44, .8), fr=0, r=-20)}, [(493, 'neutro'), (566, 'medo')], 493, 595, U=.62, sem=6, frente=mao_moeda(.16, 'E', R=.60, quando=lambda q: q < 520), sombra=.3), Ator('guarda', [(493, (-1.25, 2.1))], {493: dict(E=(-.44, .8), D=(.44, .8), r=16)}, [(493, 'neutro'), (570, 'medo')], 493, 595, U=.62, sem=9, sombra=.3)]; return [r] + g
def E2(Q, q): pinta(Q, q, _E2())
@uma
def _E3():
    r = _rei(577, 636, {577: dict(E=(-.50, .55), D=(.52, .44), r=0, fr=4), 590: dict(E=(-.86, -.12), D=(.54, .42), fr=6), 606: dict(E=(-.80, .02), cab=6)}, [(577, 'susto'), (588, 'grita'), (618, 'furia')], fala=(587, 626), mexe=lambda q: math.sin(q * 1.1) * (588 <= q < 622), frente=mao_moeda(.44, R=.60, dy=-.20)); r.W[:, 2] += .37; return [r]
def E3(Q, q): pinta(Q, q, _E3()); titulo(Q, q, 604, 626, 'NO EARS!', xy=(540, 320), t=160, cor='#FF6A4A')
# ---------------------------------------------------------------- F1..F3: the guards search
@uma
def _F1():
    T = []
    for i, (x0, x1, y0, y1, a) in enumerate(((-1.2, .95, 7.5, -.9, 618), (1.2, -.75, 9.0, .1, 618), (-.4, 1.5, 11., 1.6, 618), (1.6, -1.5, 13., 2.6, 618), (.4, .2, 15., 3.8, 618))): T.append(Ator('guarda', [(a - 20, (x0, y0)), (a + 76, (x1, y1), 'lin')], {a: dict(E=(-.5, .2), D=(.62, -.45) if i % 2 else (.5, .2), r=0)}, [(a, ('ordem', 'bravo', 'foco', 'grita', 'bravo')[i])], 618, 689, U=.62, sem=i * 3, sombra=.4))
    T.append(Ator('ruiva', [(618, (-2.2, 4.6))], {618: dict(E=(-.6, -.45), D=(.6, -.45), r=50)}, [(618, 'susto')], 618, 689, U=.60, sem=8)); T.append(Ator('verm', [(618, (2.2, 5.8))], {618: dict(E=(-.6, .1), D=(.6, .1), r=-50)}, [(618, 'medo')], 618, 689, U=.60, sem=11)); return T
def F1(Q, q): pinta(Q, q, _F1()); titulo(Q, q, 648, 676, 'SEARCH!', xy=(540, 320), t=170)
@uma
def _F2():
    s_ = lambda q: (1.0 - 2.35 * math.cos(PL.cama_F(q)), .70, .30 + 2.3 * math.sin(PL.cama_F(q)))
    g = Ator('guarda', [(671, (-1.62, .30))], {671: dict(E=(.10, .60, -.75), D=(.10, .60, -.75), r=62, fr=20, ag=.28), 684: dict(E=(.10, .60, -.22), D=(.10, .60, -.22), fr=6, ag=.05)}, [(671, 'foco'), (692, 'confuso')], 671, 714, U=.62, sem=6, sombra=.3, olhar=[(671, (-.5, .7, .1))])
    d = Ator('senh', [(671, (0, 0, 0))], {671: dict(E=(-.50, .2), D=(.50, .2), r=-20), 682: dict(E=(-.62, -.45), D=(.62, -.45))}, [(671, 'susto'), (690, 'furia')], 671, 714, U=.58, sem=8, sombra=0, extra=dict(pernas=[]), base=lambda q: (.62, .72, .05 + .4 * math.sin(PL.cama_F(q)))); return [d, g]
def F2(Q, q): pinta(Q, q, _F2()); titulo(Q, q, 688, 703, 'NO!', xy=(300, 340), t=190, cor='#FF6A4A')
@uma
def _F3():
    v = Ator('barbudo', [(696, (.26, .62))], {696: dict(E=(-.60, .10), D=(.60, .10), r=-6), 716: dict(cab=8), 728: dict(E=(-.62, -.10), D=(.62, -.10), cab=-4)}, [(696, 'susto'), (718, dict(o='anel', b='onda', s=(-.05, -8))), (738, 'feliz')], 696, 761, U=.62, sem=3, frente=barbao, sombra=.4)
    g = Ator('guarda', [(696, (-.74, .40))], {696: dict(D=(.86, .12), wD=1, E=(-.44, .7), r=62, fr=10), 728: dict(wD=0, D=(.50, -.30), r=20, fr=0, ramp=4)}, [(696, 'foco'), (732, 'confuso'), (742, 'cansado')], 696, 761, U=.62, sem=6, liD=lambda q: (.02 + .06 * math.sin(q * .7), .30, 1.02 + .05 * math.sin(q * .5)), frente=lambda c, s, q: OB.sanduiche(c, *mao_de(s, 'D'), 1.25) if q >= 730 else None, sombra=.4, olhar=[(696, (.2, .5, 1.1)), (734, lambda q: (-.3, .1, 1.8)), (746, None)]); return v, g
def F3(Q, q):
    v, g = _F3(); g.desenha(Q, q) if q < 700 else None; v.desenha(Q, q); g.desenha(Q, q) if q >= 700 else None
    if q < 730: _pelo(Q, q)
    titulo(Q, q, 737, 751, 'NOTHING', xy=(540, 320), t=165, cor='#FF6A4A')
def _pelo(Q, q):
    """tuft of beard in front of the guard's hand, so the arm looks inside"""
    p, z, f = proj(q, (.06, .25, 1.02)); k = f / z * .17; Q.pinta(lambda c: (c.drawPath(cur([(float(p[0]) - k * .5, float(p[1]) - k * .8), (float(p[0]) + k * 1.1, float(p[1]) - k), (float(p[0]) + k * 1.3, float(p[1]) + k), (float(p[0]) - k * .3, float(p[1]) + k * .9), (float(p[0]) - k * .8, float(p[1]))], True, .8), F('#FFFFFF')), [c.drawPath(cur([(float(p[0]) - k * .5 + i * k * .4, float(p[1]) - k * .5), (float(p[0]) - k * .4 + i * k * .4, float(p[1])), (float(p[0]) - k * .5 + i * k * .4, float(p[1]) + k * .5)]), S(5, '#B8AEC2')) for i in range(4)]))
# ---------------------------------------------------------------- G1, G2: the girl who makes the coins
@uma
def _G1():
    T = [Ator('guarda', [(738 + i * 9, (-4.2, 2.0 + .3 * i)), (800 + i * 9, (4.6, 1.8 + .3 * i), 'lin')], {743: dict(E=(-.5, .2), D=(.6, -.4), r=90)}, [(743, 'bravo')], 743, 837, U=.62, sem=i * 3, sombra=.3) for i in range(3)]
    m = Ator('moca', [(743, (-.36, .72))], {743: dict(E=(-.44, .5), D=(.40, .12), r=30), 772: dict(D=(.44, .5), r=8), 790: dict(E=(-.62, -.12), D=(.62, -.12), cab=6), 806: dict(E=(-.44, .7), D=(.60, .1), r=24), 822: dict(D=(.50, -.30), r=6)}, [(743, 'foco'), (774, 'neutro'), (788, 'duvida'), (808, 'sorri'), (822, 'esperto')], 743, 837, U=.60, sem=2, sombra=.3, olhar=[(743, None), (766, (2.5, 1.9, 1.5)), (790, None)]); return T + [m]
def G1(Q, q): pinta(Q, q, _G1())
@uma
def _G2():
    al = lambda q: tuple(np.array(PL.borda(math.radians(62 + 10 * math.sin(q * .35)), 1.04, -.02)) + [.10, 0, .14]); return [Ator('moca', [(819, (-.42, .72))], {819: dict(E=(-.42, .35), D=(.6, .1), wD=1, r=10, fr=8), 868: dict(cab=6)}, [(819, 'foco'), (864, 'esperto')], 819, 895, U=.60, sem=2, liD=al, sombra=.3, olhar=[(819, (BAN['x'], 0, ZC + .2)), (866, None)])]
def G2(Q, q):
    pinta(Q, q, _G2()); P = lambda a: PL.borda(math.radians(62 + 10 * math.sin(a * .35)), 1.0, -.10); solda(Q, q, P(q), 800, 895, .30, 4, .42); _roda(Q, q, P(q)); titulo(Q, q, 853, 883, 'ONE TINY THING', xy=(540, 230), t=130)
def _roda(Q, q, P):
    """little steel wheel tool"""
    p, z, f = proj(q, P); k = f / z * .085; x, y = float(p[0]) + k * .9, float(p[1]) - k * 1.1; Q.pinta(lambda c: (c.drawLine(x, y, x + k * 2.6, y - k * 1.9, S(k * .75)), c.drawLine(x, y, x + k * 2.6, y - k * 1.9, S(k * .42, '#C8483A')), c.drawPath(el(x, y, k, k), F('#C8D2E0')), c.drawPath(el(x, y, k, k), S(k * .22)), [c.drawLine(x + k * .55 * math.cos(a + q * .5), y + k * .55 * math.sin(a + q * .5), x + k * .9 * math.cos(a + q * .5), y + k * .9 * math.sin(a + q * .5), S(k * .16, '#5A6478')) for a in np.arange(8) * math.pi / 4], c.drawPath(el(x, y, k * .22, k * .22), F('#5A6478'))))
# ---------------------------------------------------------------- H1: a shiny new coin
@uma
def _H1():
    a = Ator('barb', [(877, (.42, .30))], {877: dict(E=(-.66, .10), D=(.44, .7), r=-46, fr=4), 906: dict(E=(-.44, .5), D=(.44, .4), r=-14, fr=0), 920: dict(E=(-.54, -.36), r=-6), 944: dict(cab=7)}, [(877, 'sorri'), (918, 'uau'), (946, 'esperto')], 877, 969, U=.60, sem=2, frente=mao_moeda(.25, 'E', linhas=True, quando=lambda q: q >= 904, gira=lambda q: 1 if q > 936 else abs(math.cos((q - 936) * .16))), sombra=.3, olhar=[(877, None), (918, (.1, -.2, 1.8))])
    b = Ator('leitor2', [(877, (-.78, .36)), (922, (-.80, .36)), (969, (-2.0, .5))], {877: dict(D=(.72, .04), E=(-.44, .8), r=52, fr=6), 906: dict(D=(.44, .6), fr=0), 914: dict(E=(-.5, -.6))}, [(877, 'feliz')], 877, 969, U=.60, sem=6, frente=mao_moeda(.25, linhas=True, quando=lambda q: q < 904), sombra=.3); return [a, b]
def H1(Q, q): pinta(Q, q, _H1()); brilho_m(Q, q, (.12, .1, 1.82), 926, 958, .75); titulo(Q, q, 930, 958, 'NEW!', xy=(540, 320), t=190)
# ---------------------------------------------------------------- I1..I3: the bakery goes quiet
@uma
def _I1():
    a = Ator('barb', [(1039, (-.62, .16))], {1039: dict(E=(-.44, .7), D=(.76, .30), r=74, fr=8), 1066: dict(D=(.46, .5), fr=0, r=50), 1078: dict(cab=6, r=30)}, [(1039, 'feliz')], 1039, 1095, U=.60, sem=2, frente=mao_moeda(.24, R=.93, quando=lambda q: q < 1062), sombra=.3)
    b = Ator('pade', [(1039, BAK)], {1039: dict(E=(-.44, .4), D=(.40, .4), r=-22), 1052: dict(E=(-.74, -.02), fr=8, r=-30), 1068: dict(E=(-.40, -.16), D=(.40, .3), fr=4, r=-8), 1082: dict(fr=10, cab=-6)}, [(1039, 'sorri'), (1070, 'neutro'), (1078, 'confuso')], 1039, 1095, U=.62, sem=4, frente=mao_moeda(.24, 'E', R=.93, quando=lambda q: q >= 1062), sombra=0, olhar=[(1039, None), (1068, (.3, .9, 1.6))]); return [a, b]
def I1(Q, q): pinta(Q, q, _I1())
G_I = (('roxa', -1.75, .55), ('pal', -1.15, -.55), ('ruiva', 1.10, -.35), ('riso1', 1.75, .35), ('velho1', -2.35, -.35), ('marrom', 2.4, -.5))
@uma
def _I2():
    T = [Ator('pade', [(1077, (-.78, 1.62))], {1077: dict(E=(-.44, -.10), D=(.40, .4), r=0), 1098: dict(E=(-.64, -.30), fr=6)}, [(1077, 'furia'), (1100, 'bravo')], 1077, 1150, U=.66, sem=4, frente=mao_moeda(.26, 'E', R=.93), sombra=0)]
    for i, (n_, x, y) in enumerate(G_I): r1 = math.degrees(math.atan2(0 - x, -(.1 - y))); T.append(Ator(n_, [(1077, (x, y))], {1077: dict(E=(-.44, .8), D=(.44, .8), r=r1 + (90 if i % 2 else -90)), 1090 + i * 3: dict(r=r1, ramp=5), 1108 + i * 2: dict(D=(.72, -.05) if i % 2 else (.44, .7))}, [(1077, 'neutro'), (1092 + i * 3, 'bravo' if i % 2 else 'susto')], 1077, 1150, U=.60, sem=i * 3, sombra=.3, olhar=[(1077, None), (1090 + i * 3, (0, .1, 1.5))]))
    b = Ator('barb', [(1077, (.0, .12))], {1077: dict(E=(-.44, .8), D=(.44, .8), r=10), 1104: dict(cab=-6, r=-8), 1116: dict(cab=6, r=10), 1128: dict(ag=.08, E=(-.36, .5), D=(.36, .5), cab=0)}, [(1077, 'feliz'), (1102, 'confuso'), (1120, 'medo')], 1077, 1150, U=.60, sem=2, sombra=.3, treme=.12); return T, b
def I2(Q, q): T, b = _I2(); pinta(Q, q, T + [b])
@uma
def _I3():
    b = Ator('barb', [(1132, (.0, .12))], {1132: dict(E=(-.40, .5), D=(.40, .5), r=0), 1143: dict(E=(-.66, -.22), D=(.66, -.22), inc=-3), 1166: dict(E=(-.70, -.32), D=(.70, -.32), cab=8)}, [(1132, 'medo'), (1142, dict(c='fala', o='anel', s=(-.05, -18), pu=.024)), (1183, 'medo')], 1132, 1193, U=.62, sem=2, fala=(1143, 1183), sombra=.3, frente=lambda c, s, q: (suor(c, s, q, 1132, 1200, 1), suor(c, s, q + 11, 1132, 1200, -1), navalha('D', lambda q: -70)(c, s, q)))
    T = [Ator('pade', [(1132, (-.60, 1.62))], {1132: dict(E=(-.44, .3), D=(.40, .4), r=0)}, [(1132, 'furia')], 1132, 1193, U=.66, sem=4, sombra=0)] + [Ator(n_, [(1132, (x, y))], {1132: dict(E=(-.44, .8), D=(.44, .8), r=r)}, [(1132, e)], 1132, 1193, U=.60, sem=i * 4, sombra=.3) for i, (n_, x, y, r, e) in enumerate((('roxa', -1.22, .50, 30, 'bravo'), ('ruiva', 1.05, .48, -30, 'bravo')))]; return T, b
def I3(Q, q): T, b = _I3(); pinta(Q, q, T); b.desenha(Q, q)
# ---------------------------------------------------------------- J1, J2: the lines
def J1(Q, q):
    a = PL.gira_J(q); P = (BAN['x'] + BAN['s'] * math.cos(a) * 1.0, BAN['s'] * math.sin(a) * 1.0 - .02, ZC); brilho_m(Q, q, (P[0], P[1], ZC + .05), 1222, 1244, .28); titulo(Q, q, 1230, 1261, 'LINES!', xy=(540, 320), t=190)
def _bj(a, r=1.):
    """edge point of the turned coin"""
    g = PL.GIRO_J2; x = BAN['s'] * r * math.cos(a); return (BAN['x'] + x * math.cos(g), BAN['y'] + x * math.sin(g) - .02, ZC + BAN['s'] * r * math.sin(a))
@uma
def _J2(): return [Ator(n_, [(1253, (x, y))], {1253: dict(E=(-.44, .7), D=(.44, .7), r=r), 1284 + i * 4: dict(D=(.72, .05), fr=6)}, [(1253, 'neutro'), (1280 + i * 4, e)], 1253, 1325, U=.60, sem=i * 3, sombra=.3, olhar=[(1253, (BAN['x'], 0, ZC + .3))]) for i, (n_, x, y, r, e) in enumerate((('pade', -.42, .62, 34, 'furia'),))]
def J2(Q, q):
    pinta(Q, q, _J2()); (lamina(Q, q, PL.SEG_J, braco=[(.9, .35), (2.2, .9)], P=_bj) if q < 1285 else None); raspas(Q, q, lambda a: _bj(PL.SEG_J(a)), 1263, 1282, .6, passo=1); circulo(Q, q, _bj(0), .155, 1287, 1320); titulo(Q, q, 1291, 1315, 'BUSTED', xy=(540, 300), t=180, cor='#FF6A4A')
# ---------------------------------------------------------------- K1, L1: the quarter; K2: the alarm
@uma
def _K1(): return [Ator('eu', [(1307, (-.72, .85))], {1307: dict(E=(-.44, .6), D=(.44, .6), r=16), 1350: dict(cab=7)}, [(1307, 'sorri'), (1340, 'uau')], 1307, 1412, U=.60, sem=2, sombra=0, olhar=[(1307, (.1, 0, 1.6))])]
def K1(Q, q):
    pinta(Q, q, _K1()); a = PL.polegar(q); P = PL.borda_c(a, 1.0, -.10); mov_ = 1322 <= q < 1360; s_ = lisa((q - 1361) / 12.); P = tuple(np.array(P) + [.9 * s_, 0, .9 * s_]); (som_dedo(Q, q, PL.borda_c(a + .05, 1.0, -.08), 1322, 1396) if mov_ else None); polegar(Q, q, P, .30, -math.degrees(a) + 74) if q < 1375 else None; titulo(Q, q, 1374, 1403, '119 LINES', xy=(540, 330), t=165); [brilho_m(Q, q, PL.borda_c(math.radians(a_), 1., -.10), 1376 + i * 5, 1388 + i * 5, .16) for i, a_ in enumerate((150, 120, 90, 60, 30))]
@uma
def _K2():
    b = Ator('ladrao', [(1385, (1.6, .5)), (1408, (.72, .42)), (1455, (.74, .42))], {1394: dict(E=(-.62, .25), D=(.62, .1), r=-60, ag=.16, fr=12), 1408: dict(E=(-.62, -.12)), 1417: dict(E=(-.70, -.60), D=(.70, -.60), fr=-6, ag=0, pula=.12, r=-20, ramp=3), 1423: dict(pula=0)}, [(1394, 'esperto'), (1416, 'grita')], 1394, 1455, U=.60, sem=5, sombra=.4, frente=junto(mascara_l, navalha('E', lambda q: 190, quando=lambda q: q < 1417)), olhar=[(1394, (0, .6, 1.25)), (1418, None)]); return [b]
def K2(Q, q):
    pinta(Q, q, _K2())
    if q >= 1415:
        k = .5 + .5 * math.sin((q - 1415) * .42 * 2); Q.pinta(lambda c: c.drawRect(skia.Rect.MakeLTRB(0, 0, 1080, 1920), F('#FF1A1A', .06 + .16 * k))); p, z, f = proj(q, (0, .6, 1.32)); [Q.pinta(lambda c, u=u: (c.drawPath(el(float(p[0]), float(p[1]), f / z * (.32 + u * .9), f / z * (.32 + u * .9)), S(16 * (1 - u) + 3, '#FF4A3A', 1 - u)))) for u in [((q - 1415 + j * 9) % 27) / 27. for j in range(3)]]
    titulo(Q, q, 1419, 1445, 'ALARM!', xy=(540, 320), t=190, cor='#FF5A46')
@uma
def _L1(): return [Ator('eu', [(1437, (-.70, .85))], {1437: dict(E=(-.44, .6), D=(.44, .6), r=16), 1464: dict(E=(-.60, -.10), D=(.44, .3)), 1492: dict(E=(-.62, -.42), D=(.62, -.42))}, [(1437, 'neutro'), (1462, 'susto'), (1492, 'uau')], 1437, 1533, U=.60, sem=2, sombra=0, olhar=[(1437, (.1, 0, 1.6)), (1462, lambda q: (.1, 0, 1.7 + .02 * max(0, q - 1462))), (1490, (.06, 0, 1.75))])]
def L1(Q, q):
    pinta(Q, q, _L1()); fantasma(Q, q, (CAFE['x'] + .02, -.12, CAFE['z'] + .62), 1452, 1492, .20); titulo(Q, q, 1453, 1484, '0% SILVER', xy=(540, 190), t=150, cor='#DCE8F8')
    if q >= 1489: k = max(0, math.sin((q - 1489) * .45)); Q.brilho(*map(float, proj(q, (CAFE['x'], CAFE['y'], CAFE['z'] + 2 * CAFE['s'] + .12))[0]), 190, '#FF3A2A', .75 * k); titulo(Q, q, 1494, 1523, 'STILL ON', xy=(540, 320), t=170, cor='#FF6A4A')
# ---------------------------------------------------------------- M1, M2: the toilet becomes money
@uma
def _M1():
    k = Ator('reiz', [(1515, (1.05, .35))], {1515: dict(E=(-.44, .5), D=(.50, .4), r=-30), 1540: dict(E=(-.84, .06)), 1566: dict(E=(-.60, .10), D=(.60, .10)), 1590: dict(E=(-.78, -.55), D=(.78, -.55))}, [(1515, 'orgulho'), (1540, 'ordem'), (1566, 'feliz')], 1515, 1622, U=.62, sem=4, tras=OR, sombra=.3, olhar=[(1515, (0, .5, 2.)), (1592, (0, .5, 1.2))])
    m = Ator('moca', [(1515, (-1.12, .35))], {1515: dict(E=(-.70, -.50), D=(.70, -.40), r=34), **{a: dict(D=(.72, -.40 + .35 * (j % 2)), E=(-.70, -.10 - .4 * (j % 2))) for j, a in enumerate(range(1530, 1606, 12))}, 1608: dict(E=(-.6, -.4), D=(.6, -.4))}, [(1515, 'foco'), (1590, 'uau')], 1515, 1622, U=.60, sem=2, sombra=.3, olhar=[(1515, (0, .5, 1.8))]); return [k, m]
def M1(Q, q):
    pinta(Q, q, _M1()); P = (0, .1, 1.05)
    [espirro_m(Q, q, P, a, s) for a, s in ((1584, .6), (1594, 1.), (1604, 1.1))]; poeira(Q, q, (0, .1, 1.1), .7, 1580, 3, cont=(1580, 1622), vida=26, cor=('#FFE0A8', '#FFF4DC', '#FFFFFF'), vz=1.3, alfa=.5, prof=False); titulo(Q, q, 1552, 1580, 'BYE BYE', xy=(540, 320), t=160)
def espirro_m(Q, q, P, q0, tam):
    """splash of melted silver"""
    if q0 <= q < q0 + 24: Q.faiscas(q, [dict(q0=q0, n=int(26 * tam), p=tuple(map(float, proj(q, P)[0])), ang=(-150, -30), v=(8, 20 * tam), g=.8, vida=(12, 24), seed=q0, esp=9)])
@uma
def _M2():
    r = Ator('reiz', [(1604, (.0, .25))], {1604: dict(E=(-.44, .5), D=(.40, .14), r=0), 1612: dict(D=(.26, .10), fr=8), 1624: dict(D=(.72, .16), fr=-10, cab=-9, E=(-.62, -.10), ramp=3), 1636: dict(cab=6)}, [(1604, 'orgulho'), (1614, dict(o='feliz', b='bico')), (1623, dict(o='fecho', b='onda', s=(.03, 20))), (1636, 'medo')], 1604, 1653, U=.64, sem=4, tras=orelhas(1.), frente=mao_moeda(.24, linhas=True, dy=-.20), sombra=.3)
    b = Ator('pade', [(1604, (-1.0, 1.0))], {1604: dict(E=(-.44, .5), D=(.44, .5), r=24), 1622: dict(E=(-.10, .10), D=(.44, .6))}, [(1604, 'sorri'), (1622, 'susto')], 1604, 1653, U=.60, sem=8, sombra=.3); c = Ator('moca', [(1604, (1.0, 1.0))], {1604: dict(E=(-.44, .7), D=(.44, .7), r=-24), 1624: dict(E=(-.12, .36), D=(.12, .36), fr=10)}, [(1604, 'esperto'), (1622, 'feliz')], 1604, 1653, U=.58, sem=9, sombra=.3); return [r, b, c]
def M2(Q, q): T = _M2(); pinta(Q, q, T); fedor(Q, q, lambda k: (.40, .0, 1.42), 1614, 1650, .36); titulo(Q, q, 1622, 1643, 'EWW!', xy=(540, 320), t=200, cor='#A8E05A')
