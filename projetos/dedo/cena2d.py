# cena2d.py : the man with his finger on the window, one function per scene
from dedo2d import *
NQ = plano.NQ; H0 = plano.H0; HX, HY = -XJ1, FIL(H0); FU = FURO(H0); GOLA = travess(); LEN = (-.45, .6, 1.4)
SEG = dict(E=(-.6, .1), wE=1); MAE = 'EXAVITQu4vr4xnSDxMaL'
def heroi(K, caras, q0, q1, dedo=True, verm=lambda q: 0., fr=None, y=HY, P=FU, **k):
    """the hero in his window seat; dedo = finger on the hole"""
    f = junta(GOLA, dedo_em(P, 'E', quando=dedo if callable(dedo) else (lambda q: dedo), verm=verm), fr); return senta('tur', HX, y, K, caras, q0, q1, sem=2, frente=f, liE=lig(P), tombo=9., **k)
def base2(Q, q, n=(H0,), gelo=1., s=-1):
    for k in n:
        if proj(q, FURO(k, s))[1] < .75: continue
        reflexo(Q, q, (s * (XP - .004), JY(k), JZ)); furo_d(Q, q, FURO(k, s), s, gelo=gelo)
def suores(Q, q, s, L, r=1.):
    """drops of sweat running down the forehead (call after drawing the actor)"""
    for i, (q0, X, Y) in enumerate(L):
        t = (q - q0) % 46
        if q >= q0: a = s.m.p0 + s.m.M @ (s.Hc + np.array([X, Y + .010 * t])); Q.pinta(lambda c: (c.save(), c.translate(*map(float, a)), c.scale(s.m.D, s.m.D), gota(c, 0, 0, 1.25 * r, min(1, t / 5., (46 - t) / 8.)), c.restore()))
def ronca(q0, q1, k=0): return senta('calvo', -XJ1 + .06, FIL(k), {q0: dict(E=(-.40, .80), D=(.40, .80), cab=9, r=8)}, [(q0, dict(o='dorme', b='o', s=(0, -4)))], q0, q1, sem=5)
# ---------------------------------------------------------------- A1, L3: one finger
POSE0 = dict(SEG, D=(.36, .62), r=34, inc=-9, cab=-3, fr=2, ag=.0)
@uma
def _A1(): return ronca(0, 106), heroi({0: POSE0, 30: dict(cab=2), 52: dict(D=(.30, .40), inc=-11), 74: dict(cab=-6, inc=-12)}, [(0, 'medo'), (24, 'susto'), (44, 'medo'), (70, 'foco'), (84, 'susto')], 0, 106, treme=.55, pisca=False, olhar=[(0, LEN), (56, FU), (82, LEN)])
SUOR = [(-20, -.30, -.18), (-4, .34, -.10), (10, .10, -.30)]
def A1(Q, q): base2(Q, q, (1, 0)); r, a = _A1(); r.desenha(Q, q, frente=.4); a.desenha(Q, q, frente=.6); suores(Q, q, a, SUOR); zzz(Q, q, (-1.36, FIL(0) - .1, 1.72), 0, 90, 18, tam=.12)
# ---------------------------------------------------------------- B1, K2: the flight
def B1(Q, q): titulo(Q, q, 121, 146, '10 HOURS', xy=(540, 360), t=170)
def K2(Q, q): titulo(Q, q, 1535, 1558, 'FLIGHT HOME', xy=(540, 360), t=140)
# ---------------------------------------------------------------- B2: a hole in the window
PL = 187
@uma
def _B2(): return heroi({139: dict(E=(-.40, .7), D=(.36, .7), wE=0, r=16, inc=-7, cab=4), 158: dict(inc=-12, cab=9), 178: dict(E=(-.50, .30), inc=-6), PL - 5: dict(wE=1, ramp=6, inc=-10), 196: dict(cab=-3)}, [(139, 'neutro'), (150, 'confuso'), (160, 'susto'), (178, 'medo'), (188, 'foco'), (199, 'medo')], 139, 210, dedo=lambda q: q >= PL - 2, olhar=[(139, FU), (196, LEN)])
def B2(Q, q):
    base2(Q, q, (1, 0)); _B2().desenha(Q, q, frente=.6); circulo(Q, q, FU, .105, 160, 184, esp=15)
    if q >= PL: exclama(Q, q, (-1.95, JY(1), 1.32), PL, cor='#FFD23E', txt='POP', esc=.5, dur=16) if 0 else None
# ---------------------------------------------------------------- C1: the guy behind laughs
@uma
def _C1():
    K = {192: dict(E=(-.40, .30), D=(.34, .10), r=14, ag=.1), 203: dict(ag=0)}
    for i, a in enumerate(range(212, 244, 6)): K[a] = dict(ag=.10 if i % 2 == 0 else -.04, cab=-7 if i % 2 == 0 else 7, ramp=4)
    K[222] = dict(D=(.10, .55, -.10), ag=.08, ramp=4); K[246] = dict(ag=0, cab=0)
    g = Ator('calvo', [(192, (-1.22, 2.90, .05))], K, [(192, 'esperto'), (206, 'feliz'), (243, 'sorri'), (249, 'duvida')], 192, 253, U=.56, sem=4, sombra=0, olhar=[(192, (-1.5, 1.6, 1.0)), (244, FURO(0))]); h = heroi({192: dict(SEG, D=(.36, .62), r=30, inc=-9), 214: dict(cab=8)}, [(192, 'medo'), (212, 'foco'), (226, 'triste')], 192, 253, olhar=[(192, LEN)]); return g, h
def C1(Q, q):
    base2(Q, q, (1, 0)); g, h = _C1(); g.desenha(Q, q, frente=.05); h.desenha(Q, q, frente=.5); titulo(Q, q, 210, 242, 'HA HA HA', xy=(560, 330), t=160)
# ---------------------------------------------------------------- C2: then he checks his own window
@uma
def _C2(): return passag('calvo', 0, -1, 235, 324, [(235, 'sorri'), (258, 'duvida'), (272, 'confuso'), (281, 'susto'), (296, 'fala'), (314, 'medo')], {235: dict(wE=0, E=(-.42, .7), r=24, inc=-4), 256: dict(inc=-13, cab=8), 292: dict(inc=-4, cab=-4, r=30), 304: dict(E=(-.5, .2)), 311: dict(wE=1, ramp=5, inc=-9)}, dedo=lambda q: q >= 312, fala=(296, 313), olhar=[(235, FURO(0)), (290, (-.75, 1.7, 1.4))])
def C2(Q, q): base2(Q, q, (0,)); _C2().desenha(Q, q, frente=.6); circulo(Q, q, FURO(0), .105, 274, 300, esp=15)
# ---------------------------------------------------------------- D1: two fingers, then ten
@uma
def _D1():
    ol = [(306, (.4, 1.6, 1.4))]; T = [heroi({306: dict(SEG, D=(.36, .62), r=62, inc=-5), 330: dict(cab=7)}, [(306, 'medo')], 306, 373, olhar=ol), passag('calvo', 0, -1, 306, 373, [(306, 'foco'), (326, 'medo')], r=62, sem=5, olhar=ol)]
    for i, k in enumerate((2, 3, 4, 5, 6, 7)): a = 338 + i * 3; T.append(passag(('pas0', 'roxa', 's_velho1', 'pas3', 'ruiva', 's_barba')[i], k, -1, 306, 373, [(306, 'neutro'), (a, 'susto')], {306: dict(cab=5 * (-1) ** i)}, r=62, sem=i * 3, olhar=[(306, (.4, FIL(k) - .6, 1.4))]))
    return T
def D1(Q, q): base2(Q, q, range(0, 8), gelo=.8); ordem(Q, q, _D1(), .6); titulo(Q, q, 328, 347, '2 FINGERS', xy=(540, 330), t=150); titulo(Q, q, 352, 370, '10 FINGERS', xy=(540, 330), t=160)
# ---------------------------------------------------------------- D2: the whole left side, seen from outside
def ponta(P, k=.19):
    """fist and finger tip pressed flat on the glass, seen from outside"""
    def f(c, s, q): x, y = s.L(np.array(P, float) / s.U); g = ret(x - k * .75, y - k * .15, x + k * 1.05, y + k * 1.45, k * .5); c.drawPath(g, F('#F2E4E4')); c.drawPath(g, S(.032)); [c.drawLine(x + k * a, y + k * .95, x + k * a, y + k * 1.35, S(.022, '#8A6A78')) for a in (0, .45)]; g = el(x, y, k * .62, k * .68); c.drawPath(g, F('#FBF4F2')); c.drawPath(g, S(.034)); c.drawPath(el(x, y - k * .04, k * .40, k * .44), F('#FFB4A4', 1, gr((x, y), k * .5, ['#FF9A8A', '#FFD0C4'], None)))
    return f
@uma
def _D2():
    T = []; R_ = random.Random(4)
    for k in range(-4, 11):
        n_ = 'tur' if k == H0 else 'calvo' if k == 0 else POVO[(k * 4 + 17) % len(POVO)]; P = (-2.42, JY(k) - .02, FZ + .015); fr = junta(GOLA if k == H0 else None, ponta(P)); K = {355: dict(E=(-.42, .8), D=(.42, .8), wE=1, r=-90, cab=R_.uniform(-7, 7)), 380 + (k % 5) * 6: dict(cab=R_.uniform(-9, 9))}; T.append(AtorJ(n_, [(355, (-2.44, JY(k) + .02, .40))], {a: dict(d, **({'ag': .52, 'fr': -6} if a == 355 else {})) for a, d in K.items()}, [(355, ('medo', 'susto', 'triste', 'foco')[(k + 8) % 4]), (392 + (k % 4) * 5, ('susto', 'medo', 'medo', 'susto')[(k + 8) % 4])], 355, 430, U=.42, sem=k * 3 + 20, pes='sentado', Lp=1.12, sombra=0, anda=False, borda=borda_fora(k), frente=fr, liE=lambda q, P=P: np.array(P) + [0, .02, -.12], olhar=[(355, (-6., .4, 1.4))]))
    return T
def D2(Q, q):
    ordem(Q, q, _D2(), .3)
    for k in range(-4, 11): parede(Q, q, (-2.40, JY(k), JZ), 1., lambda c: [c.drawPath(pol([(x, -.26), (x + w, -.26), (x + w - .16, .26), (x - .16, .26)]), F('#FFFFFF', .22)) for x, w in ((.04, .06), (.12, .02))], (-.25, .25, -.3, .3), dirx=(0, -1, 0), vol=False, frente=.35)
    titulo(Q, q, 379, 416, 'LEFT SIDE', xy=(540, 330), t=160)
# ---------------------------------------------------------------- D3: somebody remembers the right side
CORRE = ((.55, 'pas3'), (1.35, 'pas0'), (2.55, 's_verm'), (-.55, 's_riso1'))
@uma
def _D3():
    T = []; olha = lambda k: [(412, (-.2, -2., 1.4)), (447 + k * 2, FURO(k, 1))]
    for k, n_ in ((0, 'calvo'), (1, 'tur'), (2, 'roxa'), (3, 's_barba'), (4, 'ruiva')): T.append(passag(n_, k, -1, 412, 486, [(412, 'medo'), (448 + k * 2, 'susto')], sem=k * 4, olhar=olha(k), fr=GOLA if n_ == 'tur' else None))
    K = {412: dict(E=(-.44, .8), D=(.44, .8), r=-30), 430: dict(cab=8, E=(-.30, -.10)), 442: dict(r=20, D=(.86, -.10), E=(-.44, .5), ramp=4, cab=-4), 450: dict(D=(.88, -.22)), 458: dict(D=(.86, -.06))}; T.append(Ator('senh', [(412, (.02, .30))], K, [(412, 'neutro'), (428, 'duvida'), (441, 'susto'), (446, 'grita')], 412, 486, U=.58, sem=3, sombra=0, olhar=[(412, FURO(2)), (440, FURO(2, 1))]))
    for i, (y, n_) in enumerate(CORRE): a = 455 + i * 2; T.append(Ator(n_, lambda q, y=y, a=a: (-.86 + 2.35 * lisa((q - a) / 17.), y + .1, .02 + .34 * math.sin(math.pi * lisa((q - a) / 17.))), {412: dict(E=(-.42, .7), D=(.42, .7), r=-20), a - 8: dict(r=20), a: dict(E=(-.7, -.1), D=(.8, -.2), r=70), a + 14: dict(r=20)}, [(412, 'medo'), (a - 8, 'susto'), (a, 'grita')], 412, 486, U=.56, sem=i * 7, sombra=0, pes='sentado' if 0 else 'livre', anda=False))
    return T
def D3(Q, q): base2(Q, q, (0, 1, 2, 3), .7); base2(Q, q, (0, 1, 2, 3), .7, 1); ordem(Q, q, _D3(), .35); exclama(Q, q, (.02, .30, 1.92), 442, dur=30, esc=1.2); [circulo(Q, q, FURO(k, 1), .16, 447 + i * 3, 478, esp=13) for i, k in enumerate((3, 2, 1))]
# ---------------------------------------------------------------- E1: nobody can eat
def lanche(c):
    g = cur([(-.52, .02), (-.46, -.30), (0, -.46), (.46, -.30), (.52, .02)], True, .6); c.drawPath(g, F('#E8A050', 1, gl((0, -.46), (0, .02), ['#FFD08A', '#D8843A'], None))); c.drawPath(g, S(.055)); [c.drawPath(el(x, y, .035, .022), F('#FFF6DC')) for x, y in ((-.2, -.28), (.05, -.34), (.24, -.22), (-.02, -.18))]
    for y, cr in ((.07, '#6CC04A'), (.17, '#D8402E'), (.27, '#7A4226')): c.drawPath(ret(-.55, y - .055, .55, y + .055, .05), F(cr)); c.drawPath(ret(-.55, y - .055, .55, y + .055, .05), S(.035))
    g = ret(-.50, .33, .50, .52, .09); c.drawPath(g, F('#E0944A')); c.drawPath(g, S(.055))
def baba(Q, q, s, q0, X=.10):
    """drool from the mouth"""
    if q >= q0: a = s.m.p0 + s.m.M @ (s.Hc + np.array([X, .20])); L = s.m.D * min(.34, .012 * (q - q0)); Q.pinta(lambda c: (c.drawLine(float(a[0]), float(a[1]), float(a[0]), float(a[1] + L), S(s.m.D * .075, '#2A6A8E')), c.drawLine(float(a[0]), float(a[1]), float(a[0]), float(a[1] + L), S(s.m.D * .045, '#BFE8F8')), c.drawPath(el(float(a[0]), float(a[1] + L), s.m.D * .05, s.m.D * .06), F('#BFE8F8'))))
CAR = lambda q: np.array(plano.carr_E(q)) + [0, 0, 1.0]
@uma
def _E1():
    T = []; ol = [(468, CAR)]
    for k, s, n_, a, b in ((0, -1, 'calvo', 'triste', 'uau'), (1, -1, 'pas1', 'triste', 'uau'), (2, -1, 'tur', 'cansado', 'uau'), (0, 1, 'roxa', 'triste', 'susto'), (1, 1, 'pas3', 'triste', 'uau'), (2, 1, 'ruiva', 'cansado', 'susto')): T.append(passag(n_, k, s, 468, 548, [(468, a), (498 + k * 6, b), (530, 'triste')], {468: dict(inc=-s * 2), 500 + k * 6: dict(inc=-s * 16, cab=-s * 8), 530: dict(inc=-s * 9)}, sem=k * 4 + s, olhar=ol, fr=GOLA if n_ == 'tur' else None))
    T.append(Ator('aero2', [(468, (0, 0, 0))], {468: dict(E=(-.30, .48, -.42), D=(.30, .48, -.42), r=0), 505: dict(cab=7), 525: dict(cab=-5)}, [(468, 'sorri'), (508, 'confuso'), (528, 'duvida')], 468, 548, U=.60, sem=5, sombra=0, base=lambda q: (plano.carr_E(q)[0], plano.carr_E(q)[1] + .74, 0), olhar=[(468, None), (506, (-1.4, 1.6, 1.3)), (524, (1.4, 1.6, 1.3))])); return T
def E1(Q, q):
    base2(Q, q, (0, 1, 2), .7); base2(Q, q, (0, 1, 2), .7, 1); T = _E1(); ordem(Q, q, T, .25); baba(Q, q, T[1], 512); baba(Q, q, T[2], 516, .06); titulo(Q, q, 490, 522, 'HOUR 3', xy=(540, 330), t=190); balao(Q, q, (300, 400), 180, 523, 548, lanche, (-1.40, 1.2, 1.80))
# ---------------------------------------------------------------- E2: nobody can pee
@uma
def _E2():
    T = []
    for i, (k, x, n_) in enumerate(((0, XJ1, 's_riso1'), (1, XJ1, 'pas0'), (1, XC1, 'senh'), (0, XC1, 's_velho1'))):
        K = {530: dict(r=-24, D=(.36, .55), E=(-.20, .72))}
        for j, a in enumerate(range(540 + i * 3, 600, 7)): K[a] = dict(ag=.10 if j % 2 else -.05, inc=(8 if j % 2 else -5), cab=(-7 if j % 2 else 6), ramp=4)
        c = [(530, 'foco'), (548 + i * 4, 'medo'), (566 + i * 3, 'furia'), (586, 'triste')]; ol = [(530, (.0, 4.2, 1.6)), (575, (0, .3, 1.4))]
        T.append(passag(n_, k, 1, 530, 606, c, K, sem=i * 4, olhar=ol) if x == XJ1 else senta(n_, x, FIL(k), K, c, 530, 606, sem=i * 4, treme=.5, U=.55, olhar=ol))
    return T
def E2(Q, q):
    base2(Q, q, (0, 1), 1., 1); placa_t(Q, q, (0., 4.33, 2.36), 'WC', .17); [placa_t(Q, q, (0., 4.33, 1.62), 'FREE', .13, '#2EA85A' if (q // 6) % 2 else '#3ECF72')]; ordem(Q, q, _E2(), .3); titulo(Q, q, 550, 582, 'HOUR 5', xy=(540, 330), t=190); balao(Q, q, (330, 420), 185, 583, 606, vaso, (.86, 2.2, 1.85))
# ---------------------------------------------------------------- E3: his finger goes numb
VERM = lambda q: min(1., max(0, (q - 612) / 26.)) * (.72 + .28 * math.sin((q - 612) * .55))
@uma
def _E3(): return heroi({588: dict(SEG, D=(.36, .62), r=30, inc=-9, cab=6), 612: dict(cab=-4), 632: dict(D=(-.10, .42, -.05), inc=-12, cab=9), 648: dict(cab=-6)}, [(588, 'cansado'), (614, 'confuso'), (630, 'susto'), (645, 'furia'), (656, 'triste')], 588, 666, verm=VERM, treme=.35, olhar=[(588, LEN), (616, FU), (650, LEN)])
def E3(Q, q):
    base2(Q, q, (1, 0)); a = _E3(); a.desenha(Q, q, frente=.6); suores(Q, q, a, [(588, .32, -.12), (600, -.28, -.2)]); titulo(Q, q, 603, 629, 'HOUR 7', xy=(540, 330), t=190)
    if q >= 628:
        p, z, f = proj(q, FU); k = f / z
        def g(c):
            for i in range(7): a_ = i * .9 + .3; u = ((q - 628) % 10) / 10.; r0, r1 = k * (.075 + .05 * u), k * (.105 + .07 * u); c.drawLine(float(p[0]) + math.cos(a_) * r0, float(p[1]) + math.sin(a_) * r0, float(p[0]) + math.cos(a_) * r1, float(p[1]) + math.sin(a_) * r1, S(k * .014, '#FF3B2E', 1 - u * .8))
        Q.pinta(g)
# ---------------------------------------------------------------- E4, F1: the toe
JO_, CA_, QU_ = (-1.16, HY - .62, 1.36), (-1.50, HY - .66, .70), (-.98, HY - .16, .60)
@uma
def _E4(): return senta('tur', -.82, HY, {648: dict(E=(-.44, .5), D=(.52, .5), r=16, inc=26, cab=-10, fr=6), 668: dict(E=(-.30, .20), D=(.52, -.05), inc=30), 690: dict(cab=-16)}, [(648, 'foco'), (668, 'orgulho'), (688, 'esperto')], 648, 711, sem=2, frente=GOLA, extra=dict(pernas=[]), olhar=[(648, FU), (684, (.0, .4, 1.3))])
def E4(Q, q): base2(Q, q, (1, 0)); _E4().desenha(Q, q, frente=.4); pe_dedo(Q, q, JO_, CA_, FU, .56, quadril=QU_, treme=1.2, dedos=.5 + .5 * math.sin(q * .3))
@uma
def _F1(): return senta('tur', -1.20, HY + .12, {693: dict(E=(-.44, .5), D=(.40, .5), r=10, inc=12, cab=-8), 727: dict(E=(-.62, -.40), D=(.62, -.40), inc=-4, cab=6, ramp=3)}, [(693, 'orgulho'), (708, 'foco'), (717, 'confuso'), (727, 'susto')], 693, 756, sem=2, frente=GOLA, extra=dict(pernas=[]), olhar=[(693, (-.9, .9, 1.3)), (710, FU)])
def F1(Q, q):
    u = plano.escapa(q); base2(Q, q, (1, 0)); a = _F1(); a.desenha(Q, q, frente=.05); tr = min(1., max(0, (q - 704) / 20.)) * (u < .02) * 2.6; P = np.array(FU) + np.array([.02, .10, -.40]) * u; ca = np.array((-1.55, HY - .72, .70)) + np.array([.10, .05, -.34]) * u; pe_dedo(Q, q, (-1.02, HY - .70, 1.16), ca, P, .56, quadril=(-.80, HY - .5, .55), treme=tr, dedos=u, verm=.3)
    if u > 0: A, B_ = proj(q, FU)[0], proj(q, P)[0]; Q.pinta(lambda c: [c.drawLine(float(A[0]) + d, float(A[1]) + 40, float(A[0] + (B_[0] - A[0]) * .7) + d, float(A[1] + (B_[1] - A[1]) * .7), S(7, '#FFFFFF', .8)) for d in (-26, 0, 26)], alfa=max(0, 1 - (q - 733) / 14.) if q > 733 else 1.)
    suor_pe = [(706, FU[2] - .05), (716, FU[2] - .02)]
    for a_, z0 in suor_pe:
        t = q - a_
        if 0 <= t < 24: p, z, f = proj(q, (FU[0] + .06, FU[1] - .04 - .03 * (a_ > 710), z0 - .0006 * t * t)); k = f / z * .30; Q.pinta(lambda c: (c.save(), c.translate(*map(float, p)), c.scale(k, k), gota(c, 0, 0, 1.2, 1.), c.restore()))
    if q >= 727: exclama(Q, q, (-1.45, HY - .2, 1.60), 728, dur=30, esc=.7)
def pipocas(Q, q, q0, P, n=46, dur=44):
    """popcorn and cups thrown into the air by scared passengers"""
    t = (q - q0) / 30.; r = random.Random(7); L = []
    if not 0 <= q - q0 < dur: return
    for j in range(n):
        x = r.uniform(-1.7, 1.7); v = r.uniform(2.2, 3.9); w = (P[0] + x + r.uniform(-.5, .5) * t, P[1] + r.uniform(-1.2, .9), P[2] + r.uniform(-.2, .1) + v * t - 4.4 * t * t); p, z, f = proj(q, w)
        if z > .5 and w[2] > .1: L.append((p, f / z * r.uniform(.022, .036), r.uniform(0, 360) + q * 14, j % 9 == 0))
    def f_(c):
        for p, k, a, copo in L:
            c.save(); c.translate(*map(float, p)); c.rotate(a); c.scale(k, k)
            if copo: g = pol([(-1.5, -2), (1.5, -2), (1.1, 2), (-1.1, 2)]); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.45)); c.drawLine(-1.3, -.4, 1.3, -.4, S(.9, '#E2403E'))
            else: [(c.drawPath(el(x, y, .72, .66), S(.5)),) for x, y in ((-.5, 0), (.45, -.3), (.1, .55))]; [c.drawPath(el(x, y, .72, .66), F(cr)) for x, y, cr in ((-.5, 0, '#FFF6DC'), (.45, -.3, '#FFFFFF'), (.1, .55, '#FBE3A6'))]
            c.restore()
    Q.pinta(f_)
# ---------------------------------------------------------------- F2: everybody screams, and nothing happens
@uma
def _F2():
    T = []; R_ = random.Random(3)
    for i, (k, x, n_) in enumerate(((2, -XC1, 'tur'), (2, XC1, 'calvo'), (1, -XJ1, 'roxa'), (1, -XC1, 'pas1'), (1, XC1, 'moderna'), (1, XJ1, 'pas3'), (0, -XC1, 's_barba'), (0, XC1, 'ruiva'), (0, -XJ1, 's_velho1'), (0, XJ1, 'pas0'), (2, -XJ1, 's_verm'), (2, XJ1, 's_riso1'))):
        a = 748 + (i * 5) % 7; K = {738: dict(E=(-.42, .5), D=(.42, .5), r=0), a: dict(E=(-.66, -.62), D=(.66, -.62), ag=-.05, ramp=3)}
        for j, b in enumerate(range(a + 6, 792, 6)): K[b] = dict(cab=(9 if j % 2 else -9), E=(-.70, -.60 - .14 * (j % 2)), D=(.70, -.74 + .14 * (j % 2)), ramp=4)
        K[794 + i % 4] = dict(cab=0, E=(-.58, -.42), D=(.58, -.42)); w = 804 + (i * 7) % 16; K[w] = dict(cab=5 * (-1) ** i); T.append(senta(n_, x, FIL(k), K, [(738, 'medo'), (a, 'grita'), (794 + i % 5, dict(o='fecho', b='onda', s=(.02, 14))), (w, dict(o='meio', b='linha', s=(.0, 4))), (w + 10, 'confuso')], 738, 837, sem=i * 5, treme=.9 if 0 else .25, U=.56, frente=GOLA if n_ == 'tur' else None, fala=(750, 790), olhar=[(738, None), (w + 6, ((-1) ** i * 1.5, 1., 1.5)), (w + 16, (0, -1.5, 1.6))]))
    K = {738: dict(E=(-.42, .7), D=(.42, .7), r=0), 749: dict(E=(-.66, -.62), D=(.66, -.62), ramp=3)}; [K.__setitem__(b, dict(cab=(8 if j % 2 else -8), pula=.10 * (j % 2), E=(-.70, -.56 - .2 * (j % 2)), D=(.70, -.76 + .2 * (j % 2)), ramp=4)) for j, b in enumerate(range(755, 792, 6))]; K[794] = dict(cab=0, pula=0, E=(-.60, -.44), D=(.60, -.44)); K[812] = dict(cab=6); T.append(Ator('senh', [(738, (-.02, 1.75))], K, [(738, 'medo'), (749, 'grita'), (795, dict(o='fecho', b='onda', s=(.02, 14))), (809, dict(o='meio', b='linha', s=(.0, 4))), (820, 'confuso')], 738, 837, U=.58, sem=9, sombra=.4, fala=(750, 790), olhar=[(738, None), (812, (-1.8, 1.8, 1.3)), (822, (0, -1.5, 1.6))]))
    return T
def F2(Q, q): ordem(Q, q, _F2(), .15); pipocas(Q, q, 751, (0, 1.4, 1.35)); grito_t(Q, q, (0, 1.75, 2.36), 752, 790, 'AAAAAH!', 170, '#FF6A5A', 9.)
# ---------------------------------------------------------------- G1, G2: the flight attendant
@uma
def _G1():
    h = senta('tur', -.86, HY, {819: dict(E=(-.44, .5), D=(.44, .5), r=20, inc=16, cab=-6, fr=4), 846: dict(cab=6), 866: dict(cab=-3, D=(.52, .30))}, [(819, 'medo'), (842, 'sorri'), (868, 'medo')], 819, 899, sem=2, frente=GOLA, extra=dict(pernas=[]), olhar=[(819, (.0, 2.6, 1.7)), (848, FU), (866, (.0, 2.6, 1.7))])
    a = Ator('aero1', [(819, (.25, 3.6)), (839, (-.33, 2.92), 'freio')], {819: dict(E=(-.42, .8), D=(.40, .42), r=0), 846: dict(r=-24, cab=0), 862: dict(cab=9), 880: dict(cab=0)}, [(819, 'sorri'), (840, 'neutro'), (850, 'duvida'), (872, dict(o='meio', b='linha', s=(.01, 0)))], 819, 899, U=.60, sem=3, sombra=.4, frente=bule(), olhar=[(819, None), (842, FU)]); return h, a
def G1(Q, q):
    base2(Q, q, (1, 0)); h, a = _G1(); a.desenha(Q, q, frente=.1); h.desenha(Q, q, frente=.4); w = math.sin(q * .55) * (q > 856); P = np.array(FU) + [.06, .03, -.02 + .03 * w]; pe_dedo(Q, q, JO_, CA_, P, .56, quadril=QU_, dedos=max(0, w))
@uma
def _G2():
    a = Ator('aero1', [(881, (-.10, 2.62))], {881: dict(E=(-.42, .75), D=(.44, .30), r=-14), 894: dict(cab=4), 906: dict(cab=-5), 920: dict(cab=0), 931: dict(r=6)}, [(881, dict(o='meio', b='linha', s=(.01, 0))), (891, dict(c='fala', o='meio', s=(-.01, 0))), (930, dict(o='lido', b='linha', s=(-.03, 0)))], 881, 940, U=.60, sem=3, sombra=0, fala=(891, 930), frente=bule(), olhar=[(881, FU), (890, (-.85, 1.5, 1.25))]); h = senta('tur', -.90, HY, {881: dict(E=(-.44, .5), D=(.44, .5), r=-10, inc=6), 912: dict(cab=9)}, [(881, 'medo'), (908, 'confuso'), (922, 'susto')], 881, 940, sem=2, frente=GOLA, olhar=[(881, (-.1, 2.6, 1.7))]); return a, h
def G2(Q, q): base2(Q, q, (0,)); a, h = _G2(); a.desenha(Q, q, frente=.1); h.desenha(Q, q, frente=.2)
# ---------------------------------------------------------------- H1: the window is three windows
def rosto_v(Q, q, i, sep, cara, dz=.12, U=.60, **k): cara_v(Q, q, (plano.vx(i, sep) - .06, 0, VZ + dz), U, cara, **k)
def H1(Q, q):
    s = plano.sep_H(q); f = lambda q0: 'calmo' if q < q0 else 'feliz'
    for i, a in ((0, 992), (1, 985), (2, 978)):
        if s > .55 or i == 2: rosto_v(Q, q, i, s, 'susto' if 956 <= q < 972 else f(a), frente=.15)
    [numero(Q, q, (plano.vx(i, s), -.02, VZ + VB + .30), a, n_, 190, ('#6AC4FF', '#6CE0B0', '#FF9A74')[i]) for i, a, n_ in ((2, 978, '1'), (1, 985, '2'), (0, 992, '3'))]
# ---------------------------------------------------------------- H2: the push of a grand piano
@uma
def _H2(): return passag('tur', 0, -1, 991, 1109, [(991, 'neutro'), (1012, 'confuso'), (1078, 'susto'), (1098, 'medo')], {991: dict(r=24, inc=-6), 1080: dict(inc=10, D=(.62, -.45), cab=6, ramp=4), 1098: dict(D=(.42, .2), inc=4)}, sem=2, fr=GOLA, olhar=[(991, (-.3, 0, 1.4)), (1016, (-1.9, 1.84, 1.25)), (1074, (-.4, 1.9, 1.2))])
def notas(Q, q, P, q0, n=7):
    r = random.Random(2)
    for j in range(n):
        t = q - q0 - j; a = r.uniform(-2.6, -.5); v = r.uniform(.5, 1.)
        if not 0 <= t < 30: continue
        s = 1 - math.exp(-t * .10); p, z, f = proj(q, (P[0] + math.cos(a) * v * s * .9, P[1] - .3, P[2] - math.sin(a) * v * s * .9)); k = f / z * .15 * min(1, (30 - t) / 8.)
        def g(c): c.save(); c.translate(*map(float, p)); c.scale(k, k); c.rotate(14 * math.sin(t * .3 + j)); [(c.drawPath(el(0, .5, .34, .26), S(.16 if w else .001, '#FFFFFF')), c.drawPath(el(0, .5, .34, .26), F('#1A1420')), c.drawLine(.30, .5, .30, -.6, S(.12 + w, '#FFFFFF' if w else '#1A1420')), c.drawLine(.30, -.6, .72, -.30, S(.16 + w, '#FFFFFF' if w else '#1A1420'))) for w in (.14, 0)]; c.restore()
        Q.pinta(g)
def H2(Q, q):
    base2(Q, q, (1, 0)); _H2().desenha(Q, q, frente=.3)
    for i, P_ in enumerate(([(.75, .75, 1.95), (-.20, 1.05, 1.80), (-1.10, 1.45, 1.58), (-2.04, JY(1) + .02, 1.36)], [(.60, .50, .62), (-.25, .85, .66), (-1.15, 1.35, .84), (-2.04, JY(1) + .0, 1.10)])): corrente_ar(Q, q, P_, 1016 + i * 4, 1084, vel=.028, n=6, larg=.07, cresce=18)
    if q >= 1088: poeira(Q, q, (-2.0, JY(1) - .1, 1.0), .5, 1088, 9, vida=24, cor=('#E8DCD0', '#FFFFFF', '#F4E8DA')); notas(Q, q, (-1.2, JY(1), 1.4), 1088); grito_t(Q, q, (-1.0, 1.5, 1.95), 1089, 1106, 'PLONK!', 190)
# ---------------------------------------------------------------- H3: the hole lets the push slip past the middle one
AR_ = [(-2.6, -.35, 1.45), (-1.7, -.40, .95), (-.92, -.30, .36), (-.42, -.18, .42), (VX[1] - .22, -.02, VF), (VX[1] + .10, -.02, VF), (.46, -.12, 1.02), (.72, -.10, 1.22)]
def H3(Q, q):
    f = q >= 1183; m = (.012 * math.sin(q * 2.3), .010 * math.sin(q * 2.9)) if f else (0, 0); rosto_v(Q, q, 0, 1., 'forca' if f else 'calmo', mexe=m, frente=.1); corrente_ar(Q, q, AR_, 1102, 1240, vel=.013, n=10, larg=.085, cresce=62); rosto_v(Q, q, 2, 1., 'calmo', frente=.15)
    rosto_v(Q, q, 1, 1., 'calmo' if q < 1172 else 'feliz', frente=.1, dz=.24, U=.50)
    if f: [seta(Q, q, (.46 + .05 * plano.empurra(q + i * 4), -.25, z), 1183 + i * 3, 1240, .30, 90, '#FFD23E', bate=0.) for i, z in enumerate((1.86, .74))]
    circulo(Q, q, (VX[1] - .06, -.02, VF), .17, 1108, 1136, esp=16); numero(Q, q, (VX[1], -.02, VZ + VB + .28), 1172, '0%', 150, '#6CE0B0', 1203); numero(Q, q, (VX[0], -.02, VZ + VB + .28), 1205, '100%', 150, '#FF6A5A', 1240)
    if f: p, z, k = proj(q, (VX[0], -.1, VZ + .6)); [Q.pinta(lambda c, j=j: (c.save(), c.translate(float(p[0]) + 40 * j, float(p[1]) + 6 * ((q + 9 * j) % 20)), c.scale(230, 230), gota(c, 0, 0, 1., 1 - ((q + 9 * j) % 20) / 20.), c.restore())) for j in (-1, 1)]
# ---------------------------------------------------------------- I1: the middle one naps like a spare tire
def I1(Q, q):
    qb = q >= 1345; ac = q >= 1353; rosto_v(Q, q, 0, 1., 'susto' if qb else 'forca', mexe=(.010 * math.sin(q * 2.3), 0), frente=.1); rachadura(Q, q, (VX[0] - .055, 0, VZ + .28), 1345, .42)
    rosto_v(Q, q, 1, 1., 'forca' if ac else 'dorme', masc=not ac, dz=.16, U=.56, mexe=(.010 * math.sin(q * 2.1), 0) if ac else (0, .02 * math.sin(q * .13)), frente=.1); rosto_v(Q, q, 2, 1., 'susto' if qb else 'calmo', frente=.1)
    if not qb: zzz(Q, q, (VX[1] - .10, -.05, VZ + .62), 1238, 1345, 16, tam=.22, dz=.020, dx=.004)
    if q >= 1280: P = np.array(plano.pneu_I(q)[0]); cara_v(Q, q, P + [-.02, -.13, .0], .30, 'susto' if qb else 'dorme', dirx=(math.cos(.35), math.sin(.35), 0), frente=.3); (zzz(Q, q, P + np.array([.05, -.15, .42]), 1290, 1345, 18, tam=.16, dz=.014, dx=.002) if not qb else None)
    titulo(Q, q, 1284, 1322, 'SPARE', xy=(540, 330), t=170)
    if ac: [seta(Q, q, (-.12 + .05 * plano.empurra(q + i * 4), -.25, z), 1353 + i * 2, 1376, .30, 90, '#FFD23E', bate=0.) for i, z in enumerate((1.80, 1.30, .84))]
    if qb: exclama(Q, q, (VX[0], -.1, VZ + VB + .30), 1346, dur=28, esc=.8)
# ---------------------------------------------------------------- J1: the third one is a cover, against people like him
PJ = lambda q: (VX[2] - .085, -.06, VF + .02 + .03 * (int(q / 5) % 2) * (1404 < q < 1452))
def grude(Q, q, q0, P):
    """greasy finger marks on the glass"""
    for j, (dy, dz) in enumerate(((.05, .10), (-.22, .02), (.18, -.08), (-.05, -.14), (.27, .16))):
        if q >= q0 + j * 9: parede(Q, q, (P[0], P[1] + dy, P[2] + dz), 1., lambda c: [c.drawPath(el(0, 0, .030 * r, .042 * r), S(.006, '#C88A6A', .85)) for r in (1., .66, .33)], (-.08, .08, -.08, .08), dirx=(0, -1, 0), vol=False, frente=.15)
@uma
def _J1():
    K = {1357: dict(E=(-.42, .7), D=(.42, .7), r=90), 1396: dict(D=(.40, .1), r=78), 1401: dict(wD=1, ramp=5), 1455: dict(E=(.30, .62, -.05), fr=16, r=74), 1470: dict(cab=8), 1482: dict(cab=-6)}
    return Ator('tur', [(1357, (-3.5, .34)), (1398, (-1.62, .30), 'freio')], K, [(1357, 'duvida'), (1400, 'confuso'), (1455, 'uau'), (1474, 'feliz')], 1357, 1497, U=.62, sem=2, frente=junta(GOLA, dedo_em(PJ, 'D', quando=lambda q: q >= 1402)), liD=lig(PJ, d=-.215), olhar=[(1357, (VX[2], 0, 1.4)), (1474, (-2.4, -3.2, 1.5))])
def J1(Q, q):
    m = 1422 <= q < 1455; rosto_v(Q, q, 0, 1., 'medo' if m else 'calmo', frente=.1); rosto_v(Q, q, 1, 1., 'medo' if m else 'calmo', dz=.2, U=.52, frente=.1); rosto_v(Q, q, 2, 1., 'guarda' if q < 1456 else 'nojo', dz=.20, frente=.2, mexe=(0, 0) if q < 1402 else (.012 * math.sin(q * 1.6), 0)); grude(Q, q, 1408, (VX[2] - .075, 0, VF)); _J1().desenha(Q, q, frente=.5)
    titulo(Q, q, 1409, 1442, 'JUST A COVER', xy=(540, 300), t=130)
# ---------------------------------------------------------------- K1: he never even touched it
PK = (VX[2] - .075, -.02, VF)
@uma
def _K1(): return Ator('tur', [(1479, (-1.60, .10))], {1479: dict(E=(-.42, .7), D=(.42, .1), wD=1, r=84, fr=6)}, [(1479, 'feliz'), (1505, 'confuso'), (1512, 'susto')], 1479, 1537, U=.62, sem=2, frente=junta(GOLA, dedo_em(PK, 'D')), liD=lig(PK, d=-.215), olhar=[(1479, PK)])
def K1(Q, q):
    rosto_v(Q, q, 1, 1., 'dorme', dz=.3, U=.5, frente=.1); _K1().desenha(Q, q, frente=.5); a, za, f = proj(q, (VX[2] + .09, -.05, VF)); b, _, _ = proj(q, (VX[1] - .10, -.05, VF)); g = min(1., max(0, (q - 1490) / 8.))
    if g > 0: e = a + (b - a) * g; Q.pinta(lambda c: [c.drawPath(pol([tuple(map(float, a)), tuple(map(float, e))], False), pp) for pp in (skia.Paint(S(24, '#1A1420')), skia.Paint(S(13, '#FF3B2E')))])
    if q >= 1492: titulo(Q, q, 1493, 1534, 'MISSED!', xy=(540, 320), t=180, cor='#FF6A5A'); tique(Q, q, ((VX[2] + VX[1]) / 2, -.1, VF - .22), 1499, 1536, .13, False)
# ---------------------------------------------------------------- L1: no chances. L2: the captain. L3 = first frame
@uma
def _L1(): return ronca(1551, 1604), heroi({1551: dict(E=(-.42, .7), D=(.36, .62), wE=0, r=20, inc=-6, cab=8), 1562: dict(r=34, inc=0, cab=-4), 1573: dict(E=(-.5, .3), r=26), 1578: dict(wE=1, ramp=4, inc=-10), 1590: dict(cab=4)}, [(1551, 'duvida'), (1563, dict(o='lido', b='linha', s=(.02, 14), g=(.8, 0))), (1577, 'foco'), (1590, 'esperto')], 1551, 1604, dedo=lambda q: q >= 1580, olhar=[(1551, FU), (1562, (.4, 1.2, 1.4)), (1574, FU), (1588, LEN)])
def L1(Q, q): base2(Q, q, (1, 0)); r, a = _L1(); r.desenha(Q, q, frente=.4); a.desenha(Q, q, frente=.6)
@uma
def _L2(): return senta('comte', -.62, .52, {1586: dict(E=(-.42, .5), D=(.60, .35), r=16), 1604: dict(D=(.72, .25), cab=5), 1613: dict(D=(.20, .46, .12), ramp=6, cab=-4), 1632: dict(cab=6)}, [(1586, 'neutro'), (1604, 'sorri'), (1622, 'esperto'), (1636, 'orgulho')], 1586, 1651, U=.60, sem=4, frente=micro(quando=lambda q: q >= 1612), olhar=[(1586, None), (1600, (-.2, -.2, 1.0)), (1614, (-.3, -1.3, 1.4))])
def L2(Q, q): _L2().desenha(Q, q, frente=.3); titulo(Q, q, 1616, 1638, 'CAPTAIN', xy=(540, 330), t=160) if 0 else None
@uma
def _L3(): return ronca(1633, NQ + 4), heroi({1633: POSE0}, [(1633, 'foco'), (1652, 'medo')], 1633, NQ + 4, treme=.55, pisca=False, olhar=[(1633, LEN)])
def L3(Q, q): base2(Q, q, (1, 0)); r, a = _L3(); r.desenha(Q, q, frente=.4); a.desenha(Q, q, frente=.6); suores(Q, q, a, [(a_ + NQ, b, c) for a_, b, c in SUOR])
