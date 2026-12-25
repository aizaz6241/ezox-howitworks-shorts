# cena2d.py : soup for the man on top of the tower, one function per scene
from torre2d import *
NQ = plano.NQ
CEU = lambda q: (0, -2., 40.)
def garc(K, caras, q0, q1, p, U=.61, frente=None, **k): return Ator('garc', [(q0, p)] if isinstance(p, tuple) else p, K, caras, q0, q1, U=U, sem=2, frente=junta(pano_b('D'), frente) if k.pop('pano', True) else frente, **k)
def velho(K, caras, q0, q1, p, U=.60, frente=None, **k): return Ator('velho_t', [(q0, p)] if isinstance(p, tuple) else p, K, caras, q0, q1, U=U, sem=5, frente=frente, **k)
BAND = dict(E=(.62, .34, .16))                         # tray on the left palm
def desce_suor(a, b, sg=1): return lambda c, s, q: suor(c, s, q, a, b, sg)
# ---------------------------------------------------------------- A1, O2: on the outside stairs
RAIL = lambda q: (XS - .49, .20, degrau(.20) + 1.0)
PO_A = dict(E=(.62, .34, .16), D=(.5, .3, -.2), wD=1, r=205, inc=-9, fr=-7, ag=.16)
def _cena_escada(K, caras, q0, q1): return garc(K, caras, q0, q1, plano.lugar_A, anda=False, liD=RAIL, treme=.35, pano=False, frente=tem_sopa('E', .84, vento=lambda q: -1.5), olhar=[(q0, lambda q: (XS - 1.3, 2.3, degrau(0.) + 2.6))])
@uma
def _A1(): return _cena_escada({-30: dict(PO_A), 26: dict(inc=3, cab=-6), 40: dict(cab=8, inc=-7, ag=.16), 58: dict(cab=-3, inc=-3, ag=.08)}, [(-30, 'medo'), (24, 'susto'), (44, 'grita'), (60, 'triste')], -30, 82)
def A1(Q, q): vento2(Q, q, 0, 90, 7, 3, (180, 1150), a=.38); _A1().desenha(Q, q); vento2(Q, q, 0, 90, 4, 9, (250, 1500), 60, a=.5)
@uma
def _O2(): return _cena_escada({1614: dict(PO_A, cab=6), 1632: dict(PO_A, cab=0)}, [(1614, 'triste'), (1634, 'medo')], 1614, NQ + 1)
def O2(Q, q): vento2(Q, q - 1646, -60, 90, 7, 3, (180, 1150), a=.38); _O2().desenha(Q, q); vento2(Q, q - 1646, -60, 90, 4, 9, (250, 1500), 60, a=.5)
# ---------------------------------------------------------------- B1: one light
def B1(Q, q):
    P = (0, -5.4, 283.0); brilho_f(Q, q, P, 7 + .6 * math.sin(q * .3), .9); circulo(Q, q, (0, -5., 283.4), 11., 96, 139, esp=15); titulo(Q, q, 101, 130, 'NOBODY?', xy=(540, 300), t=170)
# ---------------------------------------------------------------- B2, D1, I1: the spiral stairs
def _sobe(nome_f, caras, q0, q1, K, sopa_, **k): f = getattr(plano, nome_f); return garc({a: dict(BAND, D=(.40, .30, -.40), **({'r': math.degrees(f(a)) + 180} if a == min(K) else {}), **d) for a, d in K.items()}, caras, q0, q1, lambda q: helice(f(q)), frente=sopa_, **k)
def _frente_h(f, d=1.2): return lambda q: tuple(helice(f(q) + d) + np.array([0, 0, 1.4]))
@uma
def _B2(): return _sobe('ang_B2', [(121, 'esperto'), (158, 'foco'), (182, 'cansado')], 121, 217, {121: dict(), 160: dict(fr=6), 184: dict(fr=16, cab=8)}, junta(tem_sopa('E', .80), desce_suor(160, 217)))
def B2(Q, q):
    _B2().desenha(Q, q); n_ = int(round(1700 * lisa((q - 148) / 40.)))
    if 148 <= q < 217: titulo(Q, q, 148, 217, f'{max(1, n_):,}', xy=(540, 300), t=230); q > 186 and titulo(Q, q, 186, 217, 'STEPS', xy=(540, 470), t=120)
@uma
def _D1(): return _sobe('ang_D1', [(310, 'foco'), (344, 'bravo'), (380, 'susto'), (400, 'medo')], 310, 421, {310: dict(fr=8), 379: dict(fr=-6, inc=-10, ramp=4), 396: dict(fr=6, inc=0)}, junta(tem_sopa('E', .80, vento=lambda q: -1.6, ang=lambda q: 14 * math.exp(-max(q - 380, 0) * .09) * math.sin((q - 380) * .5) if q > 380 else 0.), desce_suor(330, 421)), olhar=[(310, None), (377, lambda q: plano.cai_D1(q)), (394, None)])
def D1(Q, q):
    s = _D1(); s.desenha(Q, q)
    if 366 < q < 396: P = np.array(plano.cai_D1(q)); linhas_v(Q, q, (P[0] - .3, P[0] + .3), P[1], P[2] + .3, P[2] + 3., 7, 3, .0, a=.7)
    a = helice(plano.ang_D1(382)); titulo(Q, q, 381, 400, '?!', P=tuple(a + [0, 0, 2.3]), t=230)
@uma
def _I1(): return _sobe('ang_I1', [(901, 'foco'), (922, 'grita')], 901, 955, {901: dict(fr=12)}, junta(tem_sopa('E', .80, vento=lambda q: -1.8), desce_suor(901, 955)), fala=(912, 945))
def I1(Q, q): _I1().desenha(Q, q)
# ---------------------------------------------------------------- B3, C1, E1, F2, G1, G3: at the red door
def placa_porta(Q, q, y=-.06): escrito(Q, q, (0, y, 1.685), 'GO AWAY', .105, '#5A2A12', frente=.08)
@uma
def _B3(): return garc({199: dict(E=(.52, .42, -.16), D=(.44, .2, -.7), r=-90, fr=10), 238: dict(r=-46, fr=20, ag=.12), 256: dict(fr=0, ag=0, r=-62), 272: dict(D=(.56, .30, -.05), cab=5)}, [(199, 'cansado'), (246, 'duvida'), (268, 'uau')], 199, 304, [(199, (2.35, -.95)), (240, (.80, -.62), 'freio')], frente=junta(tem_sopa('E', .80), desce_suor(199, 262)), olhar=[(199, None), (244, (-.2, -.75, 1.35))])
def B3(Q, q):
    placa_porta(Q, q); k = lisa((q - 262) / 12.); k and [brilho_f(Q, q, P, r * (1 + .05 * math.sin(q * .4)), .8 * k) for P, r in ((FECH, .22), ((JAN[0], -.05, JAN[2]), .55), ((0, -.10, .03), .36))]; _B3().desenha(Q, q)
@uma
def _C1(): return garc({286: dict(E=(.50, .52, -.10), D=(.36, .30, -.50), r=-58, fr=6), 300: dict(fr=-4, cab=-5), 309: dict(cab=9, fr=2)}, [(286, 'feliz'), (303, 'susto'), (312, 'triste')], 286, 328, (.82, -.42), frente=tem_sopa('E', .78), olhar=[(286, FEN)])
def C1(Q, q):
    u = plano.aba_C1(q); fenda(Q, q, u, 'bravo', lisa((q - 294) / 5.) * lisa((319 - q) / 4.), fala=1. if 296 < q < 314 and (q // 3) % 2 else 0., olha=(.7, .5)); placa_porta(Q, q); _C1().desenha(Q, q)
@uma
def _E1(): return garc({403: dict(E=(.40, .40, -.55), D=(.60, .50, -.06), r=58, fr=14, ag=.08), 420: dict(fr=6), 434: dict(fr=-12, inc=-5, ramp=3), 443: dict(fr=0)}, [(403, 'cansado'), (418, 'medo'), (434, 'susto'), (442, 'furia')], 403, 451, (-.62, -.50), pano=False, frente=junta(tem_sopa('D', .78, fria=lambda q: True), desce_suor(403, 432, -1)), olhar=[(403, FEN)])
def E1(Q, q):
    u = plano.aba_E1(q); fenda(Q, q, u, 'bravo', lisa((q - 411) / 4.) * lisa((432 - q) / 3.), fala=1. if 414 < q < 431 and (q // 3) % 2 else 0., olha=(-.7, .5)); placa_porta(Q, q); _E1().desenha(Q, q); grito_t(Q, q, (.10, -.3, 1.72), 433, 446, 'SLAM!', 190)
    poeira(Q, q, (0, -.1, 1.3), .5, 433, 8, vida=16, cor=('#D8C8C0', '#F0E8E0', '#FFFFFF'), alfa=.6)
@uma
def _F2():
    r = Ator('rica', [(493, (-.86, -.72))], {493: dict(E=(.30, .50, -.60), D=(.30, .50, -.60), r=34), 536: dict(E=(.34, .56, -.42), D=(.34, .56, -.42), cab=-5), 566: dict(r=62, cab=4), 604: dict(fr=-12, inc=-6, r=40, ramp=4), 616: dict(fr=0)}, [(493, 'esperto'), (536, 'feliz'), (566, 'orgulho'), (604, 'susto'), (616, 'furia')], 493, 626, U=.60, sem=4, frente=mala_d(lambda q: lisa((q - 534) / 8.)), olhar=[(493, None), (564, FEN), (614, None)])
    g = garc({493: dict(E=(.52, .42, -.34), D=(.44, .2, -.7), r=-22), 544: dict(cab=7), 604: dict(fr=-8)}, [(493, 'neutro'), (546, 'uau'), (604, 'susto'), (616, 'esperto')], 493, 626, (.80, -.34), U=.59, frente=tem_sopa('E', .72), olhar=[(493, (-.8, -.7, 1.5)), (548, (-.7, -1.2, .95)), (600, FEN)]); return r, g
def F2(Q, q):
    u = plano.aba_F2(q); fenda(Q, q, u, 'bravo', 0., fala=1. if 602 < q < 613 else 0., olha=(-.8, .3)); placa_porta(Q, q); pinta(Q, q, _F2()); notas(Q, q, (-.45, -1.3, 1.0), 542, 600, 10, 2); notas(Q, q, (-.75, -1.3, 1.1), 604, 626, 26, 5, 2.2); grito_t(Q, q, (.12, -.3, 2.30), 602, 619, 'NO!', 260, '#FF5A3E'); titulo(Q, q, 566, 599, '1 NIGHT', xy=(540, 300), t=170)
@uma
def _G1(): return garc({608: dict(E=(.40, .3, -.7), D=(.40, .3, -.6), r=168, fr=12, ag=.3), 624: dict(E=(.34, .62, -.30), D=(.34, .62, -.36), r=150, fr=34, ag=.86, ramp=8), 648: dict(cab=-5)}, [(608, 'esperto'), (628, 'foco'), (644, 'duvida')], 608, 665, (.52, -.92), pano=False, olhar=[(608, FECH)])
def G1(Q, q): placa_porta(Q, q); brilho_f(Q, q, FECH, .16 + .01 * math.sin(q * .5), .9); _G1().desenha(Q, q)
def G2(Q, q):
    cama_pont(Q, q, (5.50, 3.35, 0), 1.15, 1.6, .50, 713, 742); fechadura(Q, q)
    if 716 <= q: titulo(Q, q, 716, 742, 'NO BED?', xy=(540, 520), t=150)
@uma
def _G3(): return garc({724: dict(E=(.36, .3, -.75), D=(.36, .3, -.75), r=6, fr=4), 736: dict(D=(.20, .46, .14), E=(.10, .46, -.40), cab=8, r=-8), 760: dict(cab=-4, D=(.5, .3, .35), E=(.5, .3, .35), inc=3)}, [(724, 'confuso'), (740, 'duvida'), (758, 'medo')], 724, 784, (.42, -.95), pano=False, olhar=[(724, None), (744, (-.9, -1.6, 2.4)), (760, None)])
def G3(Q, q): placa_porta(Q, q); _G3().desenha(Q, q); balao(Q, q, (300, 400), 225, 740, 784, lambda c: morcego(c, q), (.42, -.95, 1.80))
# ---------------------------------------------------------------- F1: all of Paris
@uma
def _F1():
    L_ = lambda dx=0: [(433, lambda q, dx=dx: (dx - .3, -3., 9.))]
    T = [Ator('riso1', [(433, (-1.18, 1.0))], {433: dict(D=(.42, .60, .52), E=(.40, .1, -.8), r=10, cab=-6)}, [(433, 'duvida')], 433, 511, U=.60, sem=3, frente=luneta_m(), olhar=L_(-.6)),
         Ator('moderna', [(433, (-.02, .55))], {433: dict(E=(.34, .52, -.42), D=(.34, .52, -.42), r=0), 470: dict(cab=6)}, [(433, 'uau'), (474, 'confuso')], 433, 511, U=.59, sem=5, frente=jornal_q(), olhar=[(433, None), (468, (0, -3, 9.))]),
         Ator('juiz', [(433, (1.16, .95))], {433: dict(D=(.36, .5, .95), E=(.42, .1, -.8), r=-14), 458: dict(D=(.30, .6, 1.15)), 480: dict(D=(.36, .5, .95))}, [(433, 'fala'), (478, 'susto')], 433, 511, U=.61, sem=7, fala=(450, 505), olhar=L_(.6)),
         Ator('corr', [(433, (-.62, 2.2))], {433: dict(E=(.36, .5, .95), D=(.42, .2, -.7), r=6), 476: dict(E=(-.30, .5, 1.12))}, [(433, 'susto')], 433, 511, U=.62, sem=9, olhar=L_()),
         Ator('xale', [(433, (.62, 2.3))], {433: dict(D=(.42, .60, .52), E=(.42, .2, -.7), r=-6)}, [(433, 'duvida')], 433, 511, U=.62, sem=11, frente=luneta_m(), olhar=L_()),
         Ator('riso3', [(433, (-2.0, 2.5))], {433: dict(D=(.36, .5, .95), r=20)}, [(433, 'uau')], 433, 511, U=.62, sem=13, olhar=L_()), Ator('riso2', [(433, (2.0, 2.4))], {433: dict(E=(.36, .5, .95), r=-20)}, [(433, 'medo')], 433, 511, U=.62, sem=15, olhar=L_()),
         Ator('guri', [(433, (.70, .30))], {433: dict(D=(.36, .5, 1.05), E=(.40, .2, -.7), r=-4)}, [(433, 'uau')], 433, 511, U=.46, sem=17, olhar=L_())]
    return T
def F1(Q, q): pinta(Q, q, _F1()); titulo(Q, q, 484, 507, 'WHO?', xy=(540, 280), t=230)
# ---------------------------------------------------------------- H1, H2, L1: the men with hammers
OMBRO = dict(D=(.34, .42, -.10), E=(.42, .1, -.8)); HOM = ('mart1', 'mart2', 'mart3', 'mart4')
def _anda_H1(i, dx, dy): return lambda q: (dx, 5.1 + dy - .062 * (q - 766), 0.)
@uma
def _H1():
    T = [Ator('chefe_m', _anda_H1(0, .0, .0), {766: dict(E=(.42, .2, -.7), D=(.42, .2, -.7), r=0)}, [(766, 'furia')], 766, 826, U=.62, sem=1)]
    for i, (dx, dy) in enumerate(((-1.05, 1.0), (1.0, 1.05), (-1.9, 2.4), (1.95, 2.5), (-.55, 2.7), (.65, 2.75))): T.append(Ator(HOM[i % 4], _anda_H1(i, dx, dy), {766: dict(OMBRO, r=0)}, [(766, ('bravo', 'foco', 'furia', 'bravo')[i % 4])], 766, 826, U=.62, sem=1, frente=marreta('D', lambda q: -58., .95)))
    return T
def H1(Q, q): pinta(Q, q, _H1()); [poeira(Q, q, (x, _anda_H1(0, 0, 0)(a)[1] - .2, .05), .4, a, 4, vida=20, cor=('#D8C49A', '#EADBB8', '#FFFFFF'), alfa=.5, seed=a) for a in range(770, 826, 9) for x in (-.6, .6)]
@uma
def _H2():
    b = Ator('chefe_m', [(808, (-.05, .75, .0))], {808: dict(E=(.44, .50, -.30), D=(.44, .50, -.30), r=0), 840: dict(cab=5), 892: dict(E=(.44, .50, -.50), D=(.44, .50, -.50), cab=-4, fr=8, ramp=4)}, [(808, 'orgulho'), (818, 'fala'), (892, 'ordem')], 808, 919, U=.63, sem=1, fala=(818, 910), frente=licenca())
    T = [b]
    for i, (n_, x, y, r) in enumerate((('mart1', -1.30, 1.5, 14), ('mart2', 1.24, 1.5, -14), ('mart3', -2.1, 2.7, 16), ('mart4', 2.0, 2.7, -16))): T.append(Ator(n_, [(808, (x, y))], {808: dict(OMBRO, r=r), 890 + i * 2: dict(D=(.40, .40, .75), E=(.30, .40, .60), ag=.10, ramp=5), 902 + i: dict(D=(.40, .55, .95), ag=0, fr=-8, ramp=4)}, [(808, 'bravo'), (892, 'grita')], 808, 919, U=.62, sem=3 + i, frente=marreta('D', lambda q, i=i: -58. - 40 * lisa((q - 890 - i * 2) / 6.), .95)))
    return T
def H2(Q, q):
    pinta(Q, q, _H2()); n_ = int(round(1889 + 20 * lisa((q - 852) / 32.)))
    if 836 <= q < 890: titulo(Q, q, 836, 890, str(n_), xy=(540, 260), t=220)
    titulo(Q, q, 892, 919, "TIME'S UP", xy=(540, 260), t=180, cor='#FF5A3E')
@uma
def _L1():
    b = Ator('chefe_m', [(1345, (-.05, .85))], {1345: dict(E=(.40, .50, -.30), D=(.40, .50, -.30), r=0, inc=4), 1366: dict(E=(.78, .40, -.10), D=(.78, .40, -.10), inc=-5, ramp=4), 1380: dict(inc=5), 1392: dict(inc=-5)}, [(1345, 'uau'), (1366, 'feliz')], 1345, 1398, U=.63, sem=1, frente=junta(licenca(lambda q: lisa((q - 1364) / 6.)), fones))
    T = [b]
    for i, (n_, x, y, r) in enumerate((('mart1', -1.32, 1.35, 20), ('mart2', 1.26, 1.4, -20), ('mart3', -2.1, 2.6, 16), ('mart4', 2.0, 2.6, -16))): a = 1368 + i * 3; T.append(Ator(n_, [(1345, (x, y))], {1345: dict(OMBRO, r=r), a: dict(D=(.62, .30, -.10), E=(.62, .30, -.10), s=.04, ramp=4), a + 12: dict(D=(.42, .2, -.7), E=(.42, .2, -.7), cab=(-1) ** i * 7)}, [(1345, 'confuso'), (a, 'susto'), (a + 10, 'sorri')], 1345, 1398, U=.62, sem=3 + i, olhar=[(1345, (0, .8, 1.6)), (a + 8, None)], frente=marreta('D', lambda q: -58., .95, lambda q, a=a: q < a)))
    return T
def _cai_m(Q, q, x, y, a, sg):
    """hammer that falls on the grass"""
    t = (q - a) / 30.
    if t < 0: return
    z = max(.12, 1.05 - 5.5 * t * t); an = -58 * sg + min(t / .45, 1) * 58 * sg; sprite(Q, q, (x + sg * .02, y - .25, z), .62, lambda c: (c.save(), c.rotate(an), c.drawLine(-.35, 0, 1.0, 0, S(.125)), c.drawLine(-.35, 0, 1.0, 0, S(.070, '#C8843E')), c.drawPath(ret(.86, -.32, 1.16, .32, .04), F('#8E9AB0')), c.drawPath(ret(.86, -.32, 1.16, .32, .04), S(E * 1.1)), c.restore()), (-1.6, 1.6, -1.3, 1.), sombra=0)
def L1(Q, q):
    pinta(Q, q, _L1()); [_cai_m(Q, q, x, y, 1368 + i * 3, sg) for i, (x, y, sg) in enumerate(((-1.32, 1.35, 1), (1.26, 1.4, -1), (-2.1, 2.6, 1), (2.0, 2.6, -1)))]
    for j in range(4):   # notes from the headphones
        t = (q - 1346 - j * 12) / 30.
        if 0 <= t < 1.4: p, z, f = proj(q, (-.05 + (-1) ** j * (.42 + .25 * t), .8, 1.70 + .45 * t)); k = f / z * .16; Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(12 * math.sin(t * 6)), c.scale(k, k), [(c.drawPath(el(-.3, .4, .26, .2), P_), c.drawPath(el(.4, .3, .26, .2), P_), c.drawLine(-.08, .4, -.08, -.5, Q_), c.drawLine(.62, .3, .62, -.6, Q_), c.drawLine(-.08, -.5, .62, -.6, Q_)) for P_, Q_ in ((S(.26), S(.36)), (F('#FFD23E'), S(.14, '#FFD23E')))], c.restore()), alfa=min(1, (1.4 - t) * 3))
# ---------------------------------------------------------------- I2, I3: the lab
@uma
def _I2(): return garc({937: dict(BAND, D=(.30, .60, -.10), r=180, fr=8), 958: dict(D=(.34, .50, -.10), r=184), 976: dict(cab=7, D=(.32, .54, .10)), 996: dict(D=(.30, .54, .0), cab=-6)}, [(937, 'grita'), (955, 'confuso'), (972, 'susto'), (996, 'uau')], 937, 1023, [(937, (.05, -.9)), (966, (.10, .62), 'freio')], frente=junta(tem_sopa('E', .80), desce_suor(937, 970)), olhar=[(937, None), (972, (-1.6, 1.4, 1.7)), (990, (1.2, 1.4, 1.2)), (1008, None)])
def I2(Q, q):
    _I2().desenha(Q, q); T_ = (-1.55, .85, .14 + 1.75 * .95); (q // 6) % 3 != 2 and raio_e(Q, q, T_, (-1.0, .24, 2.2), 1); (q // 5) % 4 == 1 and raio_e(Q, q, T_, (-.55, .6, 2.05), 2); titulo(Q, q, 999, 1023, 'A LAB?!', xy=(540, 290), t=200)
@uma
def _I3(): return velho({1005: dict(E=(.36, .52, -.20), D=(.36, .52, -.10), r=172), 1022: dict(r=8, E=(.42, .30, -.60), D=(.42, .40, -.30), ramp=9), 1040: dict(E=(.74, .20, -.10), D=(.36, .46, -.30), cab=-6), 1056: dict(E=(.76, .16, .20), cab=5)}, [(1005, 'neutro'), (1020, 'duvida'), (1030, 'sorri'), (1046, 'orgulho')], 1005, 1075, (-1.92, 3.35), olhar=[(1005, None), (1036, None)])
def I3(Q, q): _I3().desenha(Q, q); T_ = (-3.75, 4.40, .86 + .14 + .95 * .95); (q // 5) % 3 == 0 and raio_e(Q, q, T_, (-3.35, 4.7, 2.15), 3, w=6)
# ---------------------------------------------------------------- J1, J2: dropping things
@uma
def _J1():
    K = {1057: dict(E=(.40, .46, -.20), D=(.40, .5, -.3), r=0, fr=16)}
    for i, (a, x, k) in enumerate(plano.QUEDAS): K[a - 8] = dict(D=(.30 + x * .3, .80, -.30), fr=22, ag=.05, ramp=5); K[a] = dict(D=(.40 + x * .3, .86, .02), fr=16, ag=-.04, cab=(-1) ** i * 7, ramp=3)
    return velho(K, [(1057, 'foco'), (1078, 'feliz'), (1101, 'uau'), (1112, 'feliz')], 1057, 1127, (-.05, -8.12), frente=cronometro('E'), olhar=[(1057, (0, -9.6, -3.))])
def J1(Q, q): _J1().desenha(Q, q)
@uma
def _J2():
    K = {1109: dict(E=(.34, .50, -.46), D=(.34, .50, -.46), r=0), 1130: dict(cab=-4), 1159: dict(ag=.40, fr=8, ramp=2), 1166: dict(ag=.16, fr=0, ramp=5)}
    return Ator('juiz', [(1109, (.0, .85))], K, [(1109, 'neutro'), (1131, 'duvida'), (1146, 'confuso'), (1159, dict(o='fecho', b='grade', s=(.04, 18))), (1168, 'furia')], 1109, 1184, U=.62, sem=6, frente=jornal_q(('TOWER:', 'USELESS')), olhar=[(1109, None), (1131, (-1.3, 1.2, .3)), (1146, (1.3, 1.2, .3)), (1166, (0, -1, 6.))])
def J2(Q, q):
    _J2().desenha(Q, q); s = _J2(); t = q - 1159
    for a, x, y in ((1129, -1.15, 1.35), (1144, 1.12, 1.3)): poeira(Q, q, (x, y - .3, .05), .7, a, 10, vida=26, cor=('#D8C49A', '#EADBB8', '#FFFFFF'), alfa=.8, seed=a); grito_t(Q, q, (x * 1.1, y, .62 if x < 0 else .78), a, a + 13, ('THUD', 'THUNK')[x > 0], 92)
    if t >= 0:   # melon on the hat
        m = s.m; Hc = s.Hc; P = m.p0 + m.M @ (Hc + np.array([0, -.62])); k = m.D
        def f(c):
            c.save(); c.translate(float(P[0]), float(P[1])); c.scale(k, k); u = salta(t, .7, .4, .6); g = cur([(-.52 * u, .02), (-.40, -.16), (-.16, -.22), (.10, -.18), (.42, -.20), (.54 * u, .04), (.40, .16), (.36, .34 + .012 * min(t, 20)), (.26, .16), (.04, .20), (-.06, .30 + .010 * min(t, 20)), (-.16, .16), (-.34, .22)], True, .8); c.drawPath(g, F('#F2445A', 1, gl((-.5, 0), (.5, 0), ['#FF8A92', '#F2445A', '#B8243E'], None))); c.drawPath(g, S(.040)); [c.drawPath(el(a, b, .022, .034), F(TR)) for a, b in ((-.28, -.02), (-.08, -.08), (.12, .0), (.30, -.04))]
            g = pol([(-.60, -.10), (-.05, -.36), (-.12, -.20), (-.44, .02)]); c.drawPath(g, F('#3E9A4A')); c.drawPath(g, S(.036)); g = pol([(.62, -.06), (.10, -.34), (.14, -.18), (.44, .04)]); c.drawPath(g, F('#3E9A4A')); c.drawPath(g, S(.036)); c.restore()
        Q.pinta(f)
        if t < 22:
            r = random.Random(4); L_ = [(float(P[0]) + r.uniform(-1, 1) * t * 26, float(P[1]) - r.uniform(.2, 1) * t * 24 + 1.5 * t * t, r.uniform(8, 22), r.choice(('#F2445A', '#FF8A92', '#3E9A4A'))) for _ in range(22)]; Q.pinta(lambda c: [(c.drawPath(el(x, y, w, w), F(cr)), c.drawPath(el(x, y, w, w), S(4))) for x, y, w, cr in L_])
    grito_t(Q, q, (.0, .8, 2.05), 1159, 1176, 'SPLAT!', 190)
# ---------------------------------------------------------------- K1, K2, K3: the wire
@uma
def _K1(): return velho({1166: dict(E=(.30, .60, -.30), D=(.30, .66, -.20), r=196, fr=12), 1190: dict(D=(.34, .74, -.10), fr=16), 1204: dict(r=30, D=(.62, .30, .55), E=(.50, .30, -.30), fr=0, ramp=9), 1222: dict(D=(.66, .24, .80), cab=6)}, [(1166, 'foco'), (1204, 'sorri'), (1214, 'feliz')], 1166, 1239, (.50, 8.02), olhar=[(1166, (.6, 9., 1.)), (1206, None)])
def K1(Q, q): vento2(Q, q, 1166, 1239, 6, 5, (150, 1000), a=.35); _K1().desenha(Q, q); titulo(Q, q, 1196, 1232, '1 WIRE', xy=(400, 280), t=190)
def K2(Q, q):
    P = (0, 0, 292.); ondas2(Q, q, P, 1262, 1309, 1000, 10, 40); A, B_ = np.array((0, 9., 284.)), np.array((4., 340., 3.))
    for j in range(5):   # light running along the wire
        t = ((q - 1221) / 46. + j / 5.) % 1; w = A + (B_ - A) * (1 - t) - np.array((0, 0, 34 * 4 * t * (1 - t) * .5)); p, z, f = proj(q, w); Q.estrela(float(p[0]), float(p[1]), 60, '#FFE48A', .9 * min(1, t * 6, (1 - t) * 6 + .3), 20, 4, .05)
    k = 1 + .25 * math.sin(q * .8) if q > 1258 else .5 * lisa((q - 1240) / 18.); p, z, f = proj(q, P); Q.brilho(float(p[0]), float(p[1]), 170 * k + 1, '#FFD84A', .75 * min(k, 1)); titulo(Q, q, 1273, 1301, 'HELLO?', xy=(540, 1010), t=190)
def K3(Q, q): p, z, f = proj(q, (0, 0, RG_ + 3.6)); Q.brilho(float(p[0]), float(p[1]), 120 + 20 * math.sin(q * .8), '#FFD84A', .8); n_ = int(round(3700 * lisa((q - 1303) / 30.) / 100.)) * 100; 1303 <= q < 1360 and titulo(Q, q, 1303, 1360, f'{max(n_, 100):,}', xy=(540, 270), t=220); titulo(Q, q, 1326, 1360, 'MILES', xy=(540, 440), t=120)
RG_ = 9.
# ---------------------------------------------------------------- L2: today
@uma
def _L2():
    foto = lambda c, s, q: _fone(c, s, q)
    return [Ator('eu', [(1380, (.36, -.62))], {1380: dict(E=(.36, .52, .02), D=(.36, .52, .02), r=150), 1404: dict(r=16, E=(.40, .30, -.30), D=(.52, .46, .28), ramp=9), 1424: dict(cab=7)}, [(1380, 'uau'), (1406, 'feliz')], 1380, 1449, U=.60, sem=3, frente=foto, olhar=[(1380, JAN), (1404, None)]),
            Ator('paizao', [(1380, (1.60, -.55))], {1380: dict(E=(.40, .3, -.4), D=(.42, .1, -.8), r=-150), 1414: dict(r=-30, E=(.62, .30, .30))}, [(1380, 'duvida'), (1416, 'uau')], 1380, 1449, U=.60, sem=7, olhar=[(1380, JAN), (1418, None)]),
            Ator('guri', [(1380, (.96, -.86))], {1380: dict(E=(.34, .5, .5), D=(.34, .5, .5), r=186, s=.06), 1420: dict(r=20, D=(.30, .5, .95), E=(.42, .2, -.6), ramp=8)}, [(1380, 'uau'), (1422, 'feliz')], 1380, 1449, U=.50, sem=9, olhar=[(1380, JAN), (1420, None)])]
def _fone(c, s, q): x, y = mao_de(s, 'D'); c.save(); c.translate(x, y - .12); c.rotate(-6); g = ret(-.12, -.22, .12, .22, .04); c.drawPath(g, F('#2A2632')); c.drawPath(g, S(.034)); c.drawPath(ret(-.09, -.18, .09, .17, .02), F('#8AD0F2')); c.restore()
def L2(Q, q):
    placa_porta(Q, q); brilho_f(Q, q, (JAN[0], -.05, JAN[2]), .42, .5); pinta(Q, q, _L2()); clarao(Q, q, (.72, -.95, 1.75), (1424, 1436), 330); titulo(Q, q, 1424, 1447, 'TODAY', xy=(540, 290), t=200)
# ---------------------------------------------------------------- M1: there is an elevator
@uma
def _M1():
    v = velho({1431: dict(E=(.44, .2, -.6), D=(.34, .46, -.20), r=30), 1470: dict(cab=5), 1509: dict(E=(.88, .14, .06), r=2, cab=-5, ramp=5), 1530: dict(E=(.90, .14, .02))}, [(1431, 'sorri'), (1476, 'confuso'), (1510, 'fala'), (1531, 'sorri')], 1431, 1560, (-.18, -.50), fala=(1514, 1538), frente=lambda c, s, q: _tigela(c, s, q), olhar=[(1431, (.9, -.8, 1.5)), (1512, None)])
    g = garc({1431: dict(E=(.42, .2, -.8), D=(.44, .2, -.7), r=-34, fr=22, ag=.16), 1458: dict(E=(.60, .36, -.10), D=(.60, .36, -.10), fr=8, ag=.05), 1476: dict(D=(.52, .30, .55), cab=6), 1500: dict(E=(.42, .3, -.5), D=(.42, .3, -.5), cab=0), 1512: dict(E=(.42, .1, -.95), D=(.42, .1, -.95), r=0, fr=0, ag=0, cab=0)}, [(1431, 'cansado'), (1452, 'duvida'), (1476, 'confuso'), (1520, dict(o='lido', b='linha', s=(.0, 0), g=(0, 0)))], 1431, 1560, (.86, -.78), pano=False, frente=junta(desce_suor(1431, 1511), desce_suor(1431, 1506, -1), desce_suor(1540, 1562)), olhar=[(1431, (-.2, -1.15, 1.5)), (1512, None)]); return v, g
def _tigela(c, s, q):
    x, y = mao_de(s, 'D'); c.save(); c.translate(x, y - .02); g = cur([(-.24, -.14), (-.20, .0), (-.08, .08), (.08, .08), (.20, .0), (.24, -.14)], False, .7); g.close(); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.032)); g = el(0, -.14, .24, .055); c.drawPath(g, F(LARJ[1])); c.drawPath(g, S(.028)); c.restore(); g = el(x, y + .05, .06, .055); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.022))
def M1(Q, q):
    escrito(Q, q, (XEL, -.18, 2.12), 'ELEVATOR', .16, '#FFD23E', frente=.08); q >= 1522 and brilho_f(Q, q, (XEL, -.10, 1.25), .95 * lisa((q - 1522) / 6.), .55); pinta(Q, q, _M1()); grito_t(Q, q, (XEL + .55, -.3, 3.05), 1523, 1541, 'DING!', 170)
# ---------------------------------------------------------------- O1: he takes it
@uma
def _O1(): return garc({1542: dict(BAND, D=(.42, .1, -.85), r=6), 1572: dict(cab=7), 1590: dict(cab=-5), 1608: dict(ag=.30, fr=6, E=(.62, .34, .34), D=(.70, .2, .20), ramp=2), 1616: dict(ag=.06, r=0, cab=6, ramp=5)}, [(1542, 'orgulho'), (1566, dict(o='dorme', b='bico', s=(-.02, -4))), (1608, 'susto'), (1619, 'medo')], 1542, 1632, (.0, .82), frente=tem_sopa('E', .82, ang=lambda q: 16 * math.exp(-max(q - 1608, 0) * .10) * math.sin((q - 1608) * .7) if q > 1608 else 0.), olhar=[(1542, None), (1610, (.4, 0, 3.))])
def O1(Q, q):
    _O1().desenha(Q, q)
    if q >= 1608: a = .62 if q in (1609, 1610, 1613, 1614, 1615) or q > 1618 else .0; a and Q.pinta(lambda c: c.drawRect(skia.Rect.MakeLTRB(-10, -10, 1090, 1930), F('#141030', a))); faiscas(Q, q, (.35, .6, 2.35), 1608, 1622, 7, 3)
    grito_t(Q, q, (.0, .4, 2.10), 1608, 1626, 'CLUNK!', 190); 1542 <= q < 1604 and [_nota(Q, q, j) for j in range(3)]
def _nota(Q, q, j):
    t = (q - 1560 - j * 13) / 30.
    if 0 <= t < 1.2: p, z, f = proj(q, (.34 + .22 * t, .8, 1.62 + .40 * t)); k = f / z * .13; Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(14 * math.sin(t * 6 + j)), c.scale(k, k), [(c.drawPath(el(0, .4, .28, .21), P_), c.drawLine(.24, .4, .24, -.6, Q_), c.drawLine(.24, -.6, .60, -.35, Q_)) for P_, Q_ in ((S(.28), S(.38)), (F('#FFFFFF'), S(.15, '#FFFFFF')))], c.restore()), alfa=min(1, (1.2 - t) * 3))
