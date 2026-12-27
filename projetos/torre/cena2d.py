# cena2d.py : soup for the man on top of the tower, one function per scene
from torre2d import *
NQ = plano.NQ
def garc(K, caras, q0, q1, p, U=.61, frente=None, **k): return Ator('garc', [(q0, p)] if isinstance(p, tuple) else p, K, caras, q0, q1, U=U, sem=2, frente=junta(pano_b('D'), frente) if k.pop('pano', True) else frente, **k)
def velho(K, caras, q0, q1, p, U=.60, frente=None, **k): return Ator('velho_t', [(q0, p)] if isinstance(p, tuple) else p, K, caras, q0, q1, U=U, sem=5, frente=frente, **k)
BAND = dict(E=(.62, .34, .16))                         # tray on the left palm
def desce_suor(a, b, sg=1): return lambda c, s, q: suor(c, s, q, a, b, sg)
def placa_porta(Q, q, y=-.06): escrito(Q, q, (0, y, 1.685), 'GO AWAY', .105, '#5A2A12', frente=.08)
# ---------------------------------------------------------------- A1, O2: on the outside stairs
RAIL = lambda q: (XS - .49, .20, degrau(.20) + 1.0)
PO_A = dict(E=(.62, .34, .16), D=(.5, .3, -.2), wD=1, r=205, inc=-9, fr=-7, ag=.16)
def _cena_escada(K, caras, q0, q1): return garc(K, caras, q0, q1, plano.lugar_A, anda=False, liD=RAIL, treme=.35, pano=False, frente=tem_sopa('E', .84, vento=lambda q: -1.5), olhar=[(q0, lambda q: (XS - 1.3, 2.3, degrau(0.) + 2.6))])
@uma
def _A1(): return _cena_escada({-30: dict(PO_A), 26: dict(inc=3, cab=-6), 40: dict(cab=8, inc=-7, ag=.16), 58: dict(cab=-3, inc=-3, ag=.08)}, [(-30, 'medo'), (24, 'susto'), (44, 'grita'), (60, 'triste')], -30, 92)
def A1(Q, q): vento2(Q, q, 0, 95, 7, 3, (180, 1150), a=.38); _A1().desenha(Q, q); vento2(Q, q, 0, 95, 4, 9, (250, 1500), 60, a=.5)
@uma
def _O2(): return _cena_escada({1953: dict(PO_A, cab=6), 1980: dict(PO_A, cab=0)}, [(1953, 'triste'), (1981, 'medo')], 1953, NQ + 1)
def O2(Q, q): vento2(Q, q - NQ, -60, 95, 7, 3, (180, 1150), a=.38); _O2().desenha(Q, q); vento2(Q, q - NQ, -60, 95, 4, 9, (250, 1500), 60, a=.5)
# ---------------------------------------------------------------- B1: one light
def B1(Q, q):
    P = (0, -5.4, 283.0); brilho_f(Q, q, P, 7 + .6 * math.sin(q * .3), .9); circulo(Q, q, (0, -5., 283.4), 11., 132, 181, esp=15)
# ---------------------------------------------------------------- D1, I1: the spiral stairs
def _sobe(nome_f, caras, q0, q1, K, sopa_, **k): f = getattr(plano, nome_f); return garc({a: dict(BAND, D=(.40, .30, -.40), **({'r': math.degrees(f(a)) + 180} if a == min(K) else {}), **d) for a, d in K.items()}, caras, q0, q1, lambda q: helice(f(q)), frente=sopa_, **k)
@uma
def _D1(): return _sobe('ang_D1', [(322, 'foco'), (374, 'bravo'), (400, 'duvida'), (432, 'susto'), (454, 'medo')], 322, 476, {322: dict(fr=8), 400: dict(fr=4), 418: dict(E=(.80, .16, -.02), r=math.degrees(plano.ang_D1(400)) + 180), 437: dict(E=(.84, .10, -.06), fr=-6, inc=-10, ramp=4, r=math.degrees(plano.ang_D1(437)) + 180), 456: dict(fr=6, inc=0)}, junta(tem_sopa('E', .80, vento=lambda q: -1.6 * (1 - .8 * lisa((q - 425) / 12.)), ang=lambda q: 14 * math.exp(-max(q - 439, 0) * .09) * math.sin((q - 439) * .5) if q > 439 else 0.), desce_suor(350, 476)), olhar=[(322, None), (403, lambda q: plano.cai_D1(q)), (455, None)])
def D1(Q, q):
    _D1().desenha(Q, q)
    if 402 < q < 456: P = np.array(plano.cai_D1(q)); linhas_v(Q, q, (P[0] - .3, P[0] + .3), P[1], P[2] + .3, P[2] + 3., 7, 3, .0, a=.7)
@uma
def _I1(): return _sobe('ang_I1', [(854, 'foco'), (878, 'grita')], 854, 929, {854: dict(fr=12)}, junta(tem_sopa('E', .80, vento=lambda q: -1.8), desce_suor(854, 929)))
def I1(Q, q): _I1().desenha(Q, q)
# ---------------------------------------------------------------- C1, E1, G1: at the red door
@uma
def _C1(): return garc({163: dict(E=(.52, .42, -.16), D=(.44, .2, -.7), r=-90, fr=10), 192: dict(r=-50, fr=16, ag=.10), 212: dict(fr=2, ag=0, r=-58, D=(.36, .30, -.50)), 226: dict(fr=-6, cab=-5, ramp=4), 246: dict(fr=5, cab=4, E=(.50, .52, -.10)), 280: dict(cab=-3), 305: dict(cab=9, fr=-3, ramp=5), 318: dict(cab=5, fr=6)}, [(163, 'cansado'), (204, 'duvida'), (222, 'susto'), (246, 'feliz'), (304, 'susto'), (312, 'triste')], 163, 340, [(163, (2.35, -.95)), (208, (.82, -.42), 'freio')], frente=junta(tem_sopa('E', .78), desce_suor(163, 230)), olhar=[(163, None), (206, (-.2, -.75, 1.35)), (220, FEN)])
def C1(Q, q):
    u = plano.aba_C1(q); fenda(Q, q, u, 'bravo', lisa((q - 250) / 8.) * lisa((298 - q) / 6.), fala=1. if 303 < q < 324 and (q // 3) % 2 else 0., olha=(.7, .5)); placa_porta(Q, q); _C1().desenha(Q, q)
@uma
def _E1(): return garc({458: dict(E=(.40, .40, -.55), D=(.60, .50, -.06), r=58, fr=14, ag=.08), 482: dict(fr=6), 500: dict(cab=-5), 520: dict(cab=6, fr=9), 536: dict(fr=-12, inc=-5, ramp=3), 548: dict(fr=0, cab=0)}, [(458, 'cansado'), (482, 'medo'), (518, 'triste'), (536, 'susto'), (550, 'furia')], 458, 585, (-.62, -.50), pano=False, frente=junta(tem_sopa('D', .78, fria=lambda q: True), desce_suor(458, 500, -1)), olhar=[(458, FEN)])
def E1(Q, q):
    u = plano.aba_E1(q); fenda(Q, q, u, 'bravo', lisa((q - 486) / 6.) * lisa((524 - q) / 5.), fala=0., olha=(-.7, .5)); placa_porta(Q, q); _E1().desenha(Q, q); grito_t(Q, q, (.16, -.3, 2.12), 535, 553, 'SLAM!', 190)
    poeira(Q, q, (0, -.1, 1.3), .5, 535, 8, vida=16, cor=('#D8C8C0', '#F0E8E0', '#FFFFFF'), alfa=.6)
@uma
def _G1(): return garc({567: dict(E=(.40, .3, -.7), D=(.40, .3, -.6), r=168, fr=12, ag=.3), 586: dict(E=(.34, .62, -.30), D=(.34, .62, -.36), r=150, fr=34, ag=.86, ramp=8), 612: dict(cab=-5)}, [(567, 'esperto'), (590, 'foco'), (610, 'duvida')], 567, 633, (.52, -.92), pano=False, olhar=[(567, FECH)])
def G1(Q, q): placa_porta(Q, q); brilho_f(Q, q, FECH, .16 + .01 * math.sin(q * .5), .9); _G1().desenha(Q, q)
def G2(Q, q): cama_pont(Q, q, (5.50, 3.35, 0), 1.15, 1.6, .50, 699, 727); fechadura(Q, q)
# ---------------------------------------------------------------- H2, L1: the men with hammers
OMBRO = dict(D=(.34, .42, -.10), E=(.42, .1, -.8))
def _vem(x, y): return lambda q: (x, y + 3.6 * (1 - min(max((q - 700) / 66., 0), 1.)), 0.)
@uma
def _H2():
    T = [Ator('chefe_m', _vem(-.05, .75), {709: dict(E=(.44, .46, -.42), D=(.44, .46, -.42), r=0), 768: dict(E=(.44, .50, -.30), D=(.44, .50, -.30), ramp=6), 800: dict(cab=5), 838: dict(E=(.44, .50, -.46), D=(.44, .50, -.46), cab=-4, fr=8, ramp=4)}, [(709, 'furia'), (768, 'orgulho'), (838, 'ordem')], 709, 872, U=.63, sem=1, frente=licenca())]
    for i, (n_, x, y, r) in enumerate((('mart1', -1.30, 1.5, 14), ('mart2', 1.24, 1.5, -14), ('mart3', -2.1, 2.7, 16), ('mart4', 2.0, 2.7, -16))): T.append(Ator(n_, _vem(x, y), {709: dict(OMBRO, r=0), 768: dict(r=r), 832 + i * 2: dict(D=(.40, .40, .75), E=(.30, .40, .60), ag=.10, ramp=5), 844 + i: dict(D=(.40, .55, .95), ag=0, fr=-8, ramp=4)}, [(709, ('bravo', 'foco', 'furia', 'bravo')[i]), (834, 'grita')], 709, 872, U=.62, sem=3 + i, frente=marreta('D', lambda q, i=i: -58. - 40 * lisa((q - 832 - i * 2) / 6.), .95)))
    return T
def H2(Q, q): pinta(Q, q, _H2()); [poeira(Q, q, (x, _vem(0, .75)(a)[1] - .2, .05), .4, a, 4, vida=20, cor=('#D8C49A', '#EADBB8', '#FFFFFF'), alfa=.5, seed=a) for a in range(712, 768, 9) for x in (-.6, .6)]
@uma
def _L1():
    b = Ator('chefe_m', [(1456, (-.05, .85))], {1456: dict(E=(.40, .50, -.30), D=(.40, .50, -.30), r=0, inc=4), 1476: dict(E=(.78, .40, -.10), D=(.78, .40, -.10), inc=-5, ramp=4), 1494: dict(inc=5), 1510: dict(inc=-5)}, [(1456, 'uau'), (1476, 'feliz')], 1456, 1540, U=.63, sem=1, frente=junta(licenca(lambda q: lisa((q - 1474) / 6.)), fones)); T = [b]
    for i, (n_, x, y, r) in enumerate((('mart1', -1.32, 1.35, 20), ('mart2', 1.26, 1.4, -20), ('mart3', -2.1, 2.6, 16), ('mart4', 2.0, 2.6, -16))):
        a = 1478 + i * 3; sg = -1 if x < 0 else 1; vai = 1504 + i * 2
        T.append(Ator(n_, [(1456, (x, y)), (vai, (x, y)), (vai + 44, (x + sg * 1.9, y + 1.7))], {1456: dict(OMBRO, r=r), a: dict(D=(.62, .30, -.10), E=(.62, .30, -.10), s=.04, ramp=4), vai: dict(D=(.42, .2, -.7), E=(.42, .2, -.7), r=sg * 120, ramp=7)}, [(1456, 'confuso'), (a, 'susto'), (a + 12, 'sorri')], 1456, 1540, U=.62, sem=3 + i, olhar=[(1456, (0, .8, 1.6)), (a + 8, None)], frente=marreta('D', lambda q: -58., .95, lambda q, a=a: q < a)))
    return T
def _cai_m(Q, q, x, y, a, sg):
    """hammer that falls on the ground"""
    t = (q - a) / 30.
    if t < 0: return
    z = max(.12, 1.05 - 5.5 * t * t); an = -58 * sg + min(t / .45, 1) * 58 * sg; sprite(Q, q, (x + sg * .02, y - .25, z), .62, lambda c: (c.save(), c.rotate(an), c.drawLine(-.35, 0, 1.0, 0, S(.125)), c.drawLine(-.35, 0, 1.0, 0, S(.070, '#C8843E')), c.drawPath(ret(.86, -.32, 1.16, .32, .04), F('#8E9AB0')), c.drawPath(ret(.86, -.32, 1.16, .32, .04), S(E * 1.1)), c.restore()), (-1.6, 1.6, -1.3, 1.), sombra=0)
def L1(Q, q):
    pinta(Q, q, _L1()); [_cai_m(Q, q, x, y, 1478 + i * 3, sg) for i, (x, y, sg) in enumerate(((-1.32, 1.35, 1), (1.26, 1.4, -1), (-2.1, 2.6, 1), (2.0, 2.6, -1)))]
    for j in range(5):   # notes from the headphones
        t = (q - 1458 - j * 13) / 30.
        if 0 <= t < 1.4: p, z, f = proj(q, (-.05 + (-1) ** j * (.42 + .25 * t), .8, 1.70 + .45 * t)); k = f / z * .16; Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(12 * math.sin(t * 6)), c.scale(k, k), [(c.drawPath(el(-.3, .4, .26, .2), P_), c.drawPath(el(.4, .3, .26, .2), P_), c.drawLine(-.08, .4, -.08, -.5, Q_), c.drawLine(.62, .3, .62, -.6, Q_), c.drawLine(-.08, -.5, .62, -.6, Q_)) for P_, Q_ in ((S(.26), S(.36)), (F('#FFD23E'), S(.14, '#FFD23E')))], c.restore()), alfa=min(1, (1.4 - t) * 3))
# ---------------------------------------------------------------- I2, I3: the lab
@uma
def _I2(): return garc({911: dict(BAND, D=(.30, .60, -.10), r=180, fr=8), 936: dict(D=(.34, .50, -.10), r=184), 962: dict(cab=7, D=(.32, .54, .10)), 1000: dict(cab=-7)}, [(911, 'grita'), (936, 'confuso'), (966, 'duvida'), (1000, 'uau')], 911, 1031, [(911, (.05, -.9)), (948, (.10, .62), 'freio')], frente=junta(tem_sopa('E', .80), desce_suor(911, 950)), olhar=[(911, None), (958, (-1.6, 1.4, 1.7)), (994, (1.2, 1.4, 1.2))])
def I2(Q, q):
    _I2().desenha(Q, q); T_ = (-1.55, .85, .14 + 1.75 * .95); (q // 9) % 4 == 0 and raio_e(Q, q, T_, (-1.0, .24, 2.2), 1)
@uma
def _I3(): return velho({1013: dict(E=(.36, .52, -.20), D=(.36, .52, -.10), r=172), 1076: dict(r=8, E=(.42, .30, -.60), D=(.42, .40, -.30), ramp=9), 1102: dict(E=(.74, .20, -.10), D=(.36, .46, -.30), cab=-6), 1120: dict(E=(.76, .16, .20), cab=5)}, [(1013, 'neutro'), (1074, 'duvida'), (1090, 'sorri'), (1106, 'orgulho')], 1013, 1144, (-1.92, 3.35), olhar=[(1013, None), (1092, None)])
def I3(Q, q): _I3().desenha(Q, q); T_ = (-3.75, 4.40, .86 + .14 + .95 * .95); (q // 5) % 3 != 2 and raio_e(Q, q, T_, (-3.35, 4.7, 2.15), 3, w=7 if q > 1060 else 11)
# ---------------------------------------------------------------- J1: dropping things
@uma
def _J1():
    K = {1126: dict(E=(.40, .46, -.20), D=(.40, .5, -.3), r=0, fr=16)}
    for i, (a, x, k) in enumerate(plano.QUEDAS): K[a - 9] = dict(D=(.30 + x * .3, .80, -.30), fr=22, ag=.05, ramp=6); K[a] = dict(D=(.40 + x * .3, .86, .02), fr=16, ag=-.04, cab=(-1) ** i * 7, ramp=3)
    return velho(K, [(1126, 'foco'), (1154, 'feliz'), (1190, 'foco'), (1197, 'uau'), (1222, 'feliz')], 1126, 1255, (-.05, -8.12), frente=cronometro('E'), olhar=[(1126, (0, -9.6, -3.))])
def J1(Q, q): _J1().desenha(Q, q)
# ---------------------------------------------------------------- K1, K2: the wire
@uma
def _K1(): return velho({1237: dict(E=(.30, .60, -.30), D=(.30, .66, -.20), r=196, fr=12), 1266: dict(D=(.34, .74, -.10), fr=16), 1290: dict(r=30, D=(.62, .30, .55), E=(.50, .30, -.30), fr=0, ramp=9), 1308: dict(D=(.66, .24, .80), cab=6)}, [(1237, 'foco'), (1290, 'sorri'), (1300, 'feliz')], 1237, 1328, (.50, 8.02), olhar=[(1237, (.6, 9., 1.)), (1292, None)])
def K1(Q, q): vento2(Q, q, 1237, 1328, 6, 5, (150, 1000), a=.35); _K1().desenha(Q, q)
def K2(Q, q):
    P = (0, 0, 292.); ondas2(Q, q, P, 1364, 1474, 1000, 11, 44); A, B_ = np.array((0, 9., 284.)), np.array((4., 340., 3.))
    for j in range(5):   # light running along the wire
        t = ((q - 1310) / 46. + j / 5.) % 1; w = A + (B_ - A) * (1 - t) - np.array((0, 0, 34 * 4 * t * (1 - t) * .5)); p, z, f = proj(q, w); Q.estrela(float(p[0]), float(p[1]), 60, '#FFE48A', .9 * min(1, t * 6, (1 - t) * 6 + .3), 20, 4, .05)
    for i in range(16):   # the iron lights up from the top down
        h = 285 - i * 18.; u = lisa((q - 1352 - i * 1.6) / 12.)
        if u > 0: p, z, f = proj(q, (0, 0, h)); Q.brilho(float(p[0]), float(p[1]), float(f / z * (12 + 1.15 * plano.meia(h))), '#FFB03A', (.19 + .05 * math.sin(q * .5 - i * .9)) * u)
    k = 1 + .25 * math.sin(q * .8) if q > 1362 else .5 * lisa((q - 1332) / 28.); p, z, f = proj(q, P); Q.brilho(float(p[0]), float(p[1]), 170 * k + 1, '#FFD84A', .75 * min(k, 1))
    n_ = int(round(3700 * lisa((q - 1424) / 26.) / 100.)) * 100; 1424 <= q < 1463 and titulo(Q, q, 1424, 1463, f'{max(n_, 100):,} MILES', xy=(540, 1010), t=130)
# ---------------------------------------------------------------- P1, L2: today
def _fone(c, s, q): x, y = mao_de(s, 'D'); c.save(); c.translate(x, y - .12); c.rotate(-6); g = ret(-.12, -.22, .12, .22, .04); c.drawPath(g, F('#2A2632')); c.drawPath(g, S(.034)); c.drawPath(ret(-.09, -.18, .09, .17, .02), F('#8AD0F2')); c.restore()
def _sinal(n):
    """phone in the right hand with signal bars on it; n(q) = 0..4 bars"""
    def f(c, s, q):
        x, y = mao_de(s, 'D'); k = n(q); c.save(); c.translate(x, y - .16); c.rotate(5 * math.sin(q * .2)); g = ret(-.17, -.29, .17, .27, .05); c.drawPath(g, F('#2A2632')); c.drawPath(g, S(.036)); c.drawPath(ret(-.13, -.24, .13, .21, .02), F('#1E4A78'))
        for i in range(4): h = .07 + .085 * i; b = ret(-.105 + i * .055, .16 - h, -.065 + i * .055, .16, .006); c.drawPath(b, F('#7CFF8A' if i < k else '#4A6A92'))
        c.restore(); g = el(x, y + .02, .07, .06); c.drawPath(g, F('#FFE2CE')); c.drawPath(g, S(.024))
    return f
@uma
def _P1():
    r = lambda q, a, b: int(round(4 * lisa((q - a) / float(b - a))))
    return [Ator('eu', [(1522, (2.62, -.78))], {1522: dict(E=(.42, .2, -.7), D=(.40, .46, -.18), r=6, fr=8), 1552: dict(cab=-6), 1562: dict(D=(.34, .30, 1.10), fr=-4, cab=5, s=.03, ramp=8), 1590: dict(D=(.24, .22, 1.26), s=.07)}, [(1522, 'triste'), (1562, 'foco'), (1588, 'uau')], 1522, 1621, U=.60, sem=3, frente=_sinal(lambda q: r(q, 1562, 1594)), olhar=[(1522, (2.75, -1.35, 1.2)), (1560, (2.9, -1.1, 2.6))]),
            Ator('paizao', [(1522, (3.78, -.62))], {1522: dict(E=(.42, .2, -.7), D=(.40, .46, -.18), r=-8, fr=8), 1568: dict(D=(.34, .30, 1.10), fr=-4, cab=-5, ramp=8), 1594: dict(D=(.24, .22, 1.28), s=.05)}, [(1522, 'bravo'), (1568, 'foco'), (1596, 'feliz')], 1522, 1621, U=.62, sem=7, frente=_sinal(lambda q: r(q, 1570, 1602)), olhar=[(1522, (3.75, -1.3, 1.2)), (1566, (3.9, -1.0, 2.7))])]
def P1(Q, q): pinta(Q, q, _P1())
@uma
def _L2():
    return [Ator('eu', [(1603, (.36, -.62))], {1603: dict(E=(.36, .52, .02), D=(.36, .52, .02), r=150), 1650: dict(r=16, E=(.40, .30, -.30), D=(.52, .46, .28), ramp=9), 1684: dict(r=100, D=(.60, .40, .10), ramp=8)}, [(1603, 'uau'), (1652, 'feliz'), (1686, 'uau')], 1603, 1720, U=.60, sem=3, frente=_fone, olhar=[(1603, JAN), (1650, None), (1684, JAN)]),
            Ator('paizao', [(1603, (1.60, -.55))], {1603: dict(E=(.40, .3, -.4), D=(.42, .1, -.8), r=-150), 1656: dict(r=-30, E=(.62, .30, .30))}, [(1603, 'duvida'), (1658, 'uau')], 1603, 1720, U=.60, sem=7, olhar=[(1603, JAN), (1660, None)]),
            Ator('guri', [(1603, (.96, -.86))], {1603: dict(E=(.34, .5, .5), D=(.34, .5, .5), r=186, s=.06), 1664: dict(r=20, D=(.30, .5, .95), E=(.42, .2, -.6), ramp=8)}, [(1603, 'uau'), (1666, 'feliz')], 1603, 1720, U=.50, sem=9, olhar=[(1603, JAN), (1664, None)])]
def L2(Q, q): placa_porta(Q, q); brilho_f(Q, q, (JAN[0], -.05, JAN[2]), .42 + .25 * lisa((q - 1686) / 8.), .5 + .2 * lisa((q - 1686) / 8.)); pinta(Q, q, _L2()); titulo(Q, q, 1656, 1682, 'TODAY', xy=(540, 290), t=200)
# ---------------------------------------------------------------- M1: there is an elevator
@uma
def _M1():
    v = velho({1702: dict(E=(.44, .2, -.6), D=(.34, .46, -.20), r=30), 1760: dict(cab=5), 1826: dict(E=(.88, .14, .06), r=2, cab=-5, ramp=5), 1850: dict(E=(.90, .14, .02))}, [(1702, 'sorri'), (1772, 'confuso'), (1826, 'fala'), (1849, 'sorri')], 1702, 1863, (-.18, -.50), fala=(1827, 1849), frente=lambda c, s, q: _tigela(c, s, q), olhar=[(1702, (.9, -.8, 1.5)), (1828, None)])
    g = garc({1702: dict(E=(.42, .2, -.8), D=(.44, .2, -.7), r=-34, fr=22, ag=.16), 1742: dict(E=(.60, .36, -.10), D=(.60, .36, -.10), fr=8, ag=.05), 1766: dict(D=(.52, .30, .55), cab=6), 1806: dict(E=(.42, .3, -.5), D=(.42, .3, -.5), cab=0)}, [(1702, 'cansado'), (1736, 'duvida'), (1766, 'confuso')], 1702, 1863, (.86, -.78), pano=False, frente=junta(desce_suor(1702, 1826), desce_suor(1702, 1820, -1)), olhar=[(1702, (-.2, -1.15, 1.5))]); return v, g
def _tigela(c, s, q):
    x, y = mao_de(s, 'D'); c.save(); c.translate(x, y - .02); g = cur([(-.24, -.14), (-.20, .0), (-.08, .08), (.08, .08), (.20, .0), (.24, -.14)], False, .7); g.close(); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.032)); g = el(0, -.14, .24, .055); c.drawPath(g, F(LARJ[1])); c.drawPath(g, S(.028)); c.restore(); g = el(x, y + .05, .06, .055); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.022))
def M1(Q, q):
    escrito(Q, q, (XEL, -.18, 2.12), 'ELEVATOR', .16, '#FFD23E', frente=.08); q >= 1839 and brilho_f(Q, q, (XEL, -.10, 1.25), .95 * lisa((q - 1839) / 6.), .55); pinta(Q, q, _M1()); grito_t(Q, q, (XEL + .55, -.3, 3.05), 1840, 1860, 'DING!', 170)
# ---------------------------------------------------------------- O1: he takes it
@uma
def _O1(): return garc({1845: dict(BAND, D=(.42, .1, -.85), r=6), 1884: dict(cab=7), 1912: dict(cab=-5), 1941: dict(ag=.30, fr=6, E=(.62, .34, .34), D=(.70, .2, .20), ramp=2), 1949: dict(ag=.06, r=0, cab=6, ramp=5)}, [(1845, 'orgulho'), (1880, dict(o='dorme', b='bico', s=(-.02, -4))), (1941, 'susto'), (1954, 'medo')], 1845, 1971, (.0, .82), frente=tem_sopa('E', .82, ang=lambda q: 16 * math.exp(-max(q - 1941, 0) * .10) * math.sin((q - 1941) * .7) if q > 1941 else 0.), olhar=[(1845, None), (1943, (.4, 0, 3.))])
def O1(Q, q):
    _O1().desenha(Q, q)
    if q >= 1941: a = .62 if q in (1942, 1943, 1946, 1947, 1948) or q > 1953 else .0; a and Q.pinta(lambda c: c.drawRect(skia.Rect.MakeLTRB(-10, -10, 1090, 1930), F('#141030', a))); faiscas(Q, q, (.35, .6, 2.35), 1941, 1956, 7, 3)
    grito_t(Q, q, (.0, .4, 2.10), 1941, 1960, 'CLUNK!', 190); 1845 <= q < 1938 and [_nota(Q, q, j) for j in range(4)]
def _nota(Q, q, j):
    t = (q - 1872 - j * 16) / 30.
    if 0 <= t < 1.2: p, z, f = proj(q, (.34 + .22 * t, .8, 1.62 + .40 * t)); k = f / z * .13; Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(14 * math.sin(t * 6 + j)), c.scale(k, k), [(c.drawPath(el(0, .4, .28, .21), P_), c.drawLine(.24, .4, .24, -.6, Q_), c.drawLine(.24, -.6, .60, -.35, Q_)) for P_, Q_ in ((S(.28), S(.38)), (F('#FFFFFF'), S(.15, '#FFFFFF')))], c.restore()), alfa=min(1, (1.2 - t) * 3))
