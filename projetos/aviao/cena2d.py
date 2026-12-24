# cena2d.py : the man who only wants a blanket, one function per scene
from aviao2d import *
from ator import CTX
NQ = plano.NQ; Y0 = FILA(0); DOOR = (0, YP, 1.2); LENTE = None
FALA = lambda q: float(plano.BOCA[min(max(int(q), 0), NQ - 1)])
def eu(K, caras, q0, q1, **k): return senta('eu', XA, Y0, K, caras, q0, q1, sem=2, **k)
def viz(q0, q1, K=None, caras=None, sobe=lambda q: 0., **k):
    m = manta(('#8AA8E8', '#5A7CC8', '#3A5698')); o = mascara_o(sobe); return senta('vizinho', XB, Y0, K or {q0: dict(E=(-.40, .80), D=(.40, .80), cab=-9, r=-14)}, caras or [(q0, dict(o='dorme', b='o', s=(0, -4)))], q0, q1, sem=5, frente=lambda c, s, q: (m(c, s, q), o(c, s, q)), **k)
def fila_porta(q0s, q0, q1, U=.58, nomes=CREW):
    """crew walking along the back wall and into the closet; q0s = frame in which each one passes the door"""
    T = []
    for i, a in enumerate(q0s): T.append(Ator(nomes[i], [(a - 90, (4.3, 4.02)), (a - 13, (.10, 4.02), 'lin'), (a + 2, (0., 4.75), 'lin'), (a + 14, (.02, 5.22), 'lin'), (a + 20, (.9, 5.4), 'lin')], {a - 90: dict(E=(-.44, .8), D=(.44, .8), r=-90), a - 13: dict(r=180)}, [(a - 90, 'neutro')], min(q0, a - 90), max(q1, a + 22), U=U, sem=i * 3))
    return T
# ---------------------------------------------------------------- A1, P1: the closet
PASSA_A = (3, 17, 31, 46)
@uma
def _A1():
    e = eu({0: dict(E=(-.40, .75), D=(.40, .72), r=8, to=10, inc=4), 40: dict(cab=4), 66: dict(E=(-.44, .7), D=(.55, .15), inc=0, r=16, ramp=4), 82: dict(cab=-4)}, [(0, 'susto'), (30, 'confuso'), (64, 'susto'), (86, 'medo')], 0, 102, olhar=[(0, (0, 4.4, 1.35)), (70, (.2, 1., 1.45))])
    return [e], fila_porta(PASSA_A, -10, 102)
def A1(Q, q):
    e, f = _A1(); aviso(Q, q, plano.porta_A(q)); pinta(Q, q, f + e); [numero(Q, q, (0, 4.4, 2.02), a, i + 1, 190, q1=a + 13) for i, a in enumerate(PASSA_A)]
def aviso(Q, q, abre=0.):
    if abre < .03: escrito(Q, q, (0., YP - .09, 1.62), 'CLOSET', .098, '#4A3A5A', frente=.05)
def chacoalha(a, b): return {q: dict(ag=.03 * (-1) ** i, ramp=3) for i, q in enumerate(range(a, b, 9))}
# ---------------------------------------------------------------- B1: he wants a blanket
@uma
def _B1():
    K = {84: dict(E=(-.10, .40, -.30), D=(-.06, .34, -.44), r=22, ag=.0), 150: dict(cab=5), 184: dict(cab=-3), 204: dict(E=(-.40, .75), D=(.30, .30), inc=4)}; e = eu(K, [(84, 'triste'), (128, 'medo'), (176, 'triste'), (200, 'uau')], 84, 224, treme=.55, olhar=[(84, None), (112, (.6, 1., 1.4)), (168, (XB, 3.2, 1.1)), (200, None)]); return [viz(84, 224), e]
def B1(Q, q):
    aviso(Q, q); T = _B1(); pinta(Q, q, T); frio(Q, q, T[1], 100, 200); zzz(Q, q, (XB, Y0 - .1, 1.66), 90, 205, 24, tam=.13, dz=.006, dx=-.006)
    titulo(Q, q, 152, 190, '15 HOURS', xy=(540, 330), t=150); balao(Q, q, (700, 420), 215, 199, 224, cob_ic, (XA + .1, Y0, 1.72))
# ---------------------------------------------------------------- C1: the call button
BOT = (-.68, Y0 - .06, 1.69)
@uma
def _C1():
    K = {206: dict(E=(-.40, .72), D=(.40, .6), wD=0, r=14), 220: dict(wD=1, ramp=7), 246: dict(wD=0, D=(.46, .5)), 254: dict(E=(-.62, .30), D=(.62, .30), cab=6)}; e = eu(K, [(206, 'sorri'), (232, 'uau'), (250, 'duvida')], 206, 269, liD=lambda q: (BOT[0] + .02, BOT[1] - .05, BOT[2] - .05 + .05 * lisa((q - 227) / 3.) - .05 * lisa((q - 233) / 4.)), olhar=[(206, BOT), (244, (0., 1.4, 1.3))]); return [viz(206, 269), e]
def C1(Q, q):
    aviso(Q, q); pinta(Q, q, _C1())
    if 229 <= q: p, z, f = proj(q, BOT); k = f / z; a = .5 + .5 * math.exp(-((q - 229) % 13) / 5.); Q.pinta(lambda c: (c.drawPath(el(float(p[0]), float(p[1]), k * .16, k * .10), F('#FFB84A', 1, gr(tuple(map(float, p)), float(k * .16), [('#FFE9A8', .95 * a), ('#FFB84A', .5 * a), ('#FFB84A', 0.)], None))), c.drawPath(el(float(p[0]), float(p[1]), k * .035, k * .022), F('#FFF4D0'))))
    titulo(Q, q, 230, 246, 'DING!', P=(XA + .15, Y0 - .05, 1.95), t=120); 
# ---------------------------------------------------------------- D1: knock knock
@uma
def _D1():
    b = lambda q: (-.12 + .0 * q, 4.44, 1.32); K = {251: dict(E=(-.42, .8), D=(.30, .20), r=168, wD=0), 262: dict(wD=1, ramp=5), 292: dict(wD=0), 303: dict(liD=0, D=(.50, .30)), 322: dict(r=120, D=(.62, .22), inc=4), 350: dict(r=22, E=(-.62, .22), D=(.62, .22), inc=0), 372: dict(cab=7)}; [K[d].pop('liD', None) for d in K]
    bate = lambda q: (-.05, 4.43 - .11 * max(0, math.sin((q - 264) * .72)) * (264 <= q < 286), 1.36)
    return [Ator('eu', [(251, (-.30, 3.98))], K, [(251, 'neutro'), (300, 'duvida'), (322, 'confuso'), (346, 'duvida'), (366, 'confuso')], 251, 392, U=.57, sem=2, liD=bate, olhar=[(251, (0, 4.5, 1.4)), (312, (.60, 4.5, 1.22)), (346, (.05, 2.5, 1.45))])]
def D1(Q, q):
    aviso(Q, q); pinta(Q, q, _D1()); exclama(Q, q, (.10, 4.35, 1.88), 266, txt='KNOCK', cor='#FFD23E', esc=.42, dur=20)
    for i in range(4): a = 322 + i * 5; (numero(Q, q, (.60 + (i - 1.5) * .085, YP - .10, 1.62), a, '*', 150, '#FF6A5A') if q >= a and q < 346 else None)
# ---------------------------------------------------------------- E1: a toilet?
def cabecas(y0, y1, q0, q1, pula=(), n=9, seed=3, r=0):
    """other passengers, seen over the seats"""
    N_ = ('velho1', 'roxa', 'verm', 'barba', 'marrom', 'ruiva', 'riso1', 'trab2', 'pal', 'xale', 'trab1'); g = random.Random(seed); L_ = []
    for k in range(1, 12):
        y = FILA(k)
        if not y0 <= y <= y1: continue
        for x in (XB, XA) + XC[:3]:
            if (k, x) in pula or g.random() < .30: continue
            L_.append(senta(N_[(k * 3 + int(x * 10)) % 11], x, y, {q0: dict(E=(-.4, .8), D=(.4, .8), r=r + g.uniform(-15, 15), cab=g.uniform(-8, 8))}, [(q0, g.choice(('neutro', 'dorme2', 'sorri')) if 0 else g.choice(('neutro', 'sorri', 'cansado')))], q0, q1, U=.54, sem=k * 5 + int(x * 7), apaga=.12))
    return L_
@uma
def _E1():
    y = FILA(1); K = {374: dict(E=(-.36, .10), D=(.36, .10), r=172, ag=.1), 390: dict(D=(.62, -.20), cab=5), 412: dict(D=(.70, -.55), cab=-4), 430: dict(D=(.6, -.2))}; s = Ator('senh', [(374, (XA, y + .04, .10))], K, [(374, 'esperto'), (394, 'fala'), (412, 'orgulho')], 374, 444, U=.50, sem=4, sombra=0, olhar=[(374, (-.3, 3.5, 1.5))]); return cabecas(-6., 1.4, 374, 444, r=0) + [s]
def E1(Q, q): pinta(Q, q, _E1()); balao(Q, q, (690, 400), 225, 404, 440, vaso, (XA + .2, FILA(1), 1.95))
# ---------------------------------------------------------------- F1: they jumped?
@uma
def _F1():
    T = []
    for i, n_ in enumerate(CREW): T.append(Ator(n_, [(426, (0, 0, 0))], {426: dict(E=(-.42, -.78), D=(.42, -.78), r=(-14, 10, -8, 16)[i]), 456 + i * 5: dict(cab=6 * (-1) ** i)}, [(426, ('sorri', 'esperto', 'feliz', 'orgulho')[i])], 426, 499, U=.74, sem=i * 4, pes='livre', sombra=0, base=lambda q, i=i: plano.desce_F(i, q), tras=paraquedas((('#FF6A5A', '#FFFFFF'), ('#FFC83E', '#FF7A3E'), ('#5AC8D8', '#FFFFFF'), ('#8AE08A', '#FFF0A0'))[i]), box=(-2.6, 2.6, -5.6, 2.6)))
    return T
def F1(Q, q): pinta(Q, q, _F1())
# ---------------------------------------------------------------- G1: it ate them
@uma
def _G1():
    x, x2 = XC[0], XC[1]; h = senta('corr', x, Y0, {481: dict(E=(-.40, .75), D=(.40, .75), r=-10), 510: dict(r=8, inc=-5)}, [(481, 'esperto'), (506, 'confuso'), (516, 'medo')], 481, 542, sem=3, olhar=[(481, None), (506, (x2 - .2, 2.3, 1.45))])
    K = {481: dict(E=(-.40, .6), D=(.40, .6), r=-14), 494: dict(ag=.22, ramp=3), 498: dict(E=(-.72, -.45), D=(.72, -.45), pula=.18, ag=-.06, ramp=4), 504: dict(pula=0, ag=.12, ramp=4), 510: dict(E=(-.60, .10), D=(.60, .10), ag=0, inc=4), 522: dict(E=(-.70, -.50), D=(.70, -.50), inc=-4)}
    g = Ator('guri', [(481, (x2, 3.05, .50))], K, [(481, 'esperto'), (496, 'feliz'), (508, 'grita'), (530, 'feliz')], 481, 542, U=.41, sem=6, sombra=0, fala=(509, 533)); return [g, h]
def G1(Q, q): pinta(Q, q, _G1()); balao(Q, q, (330, 390), 230, 508, 542, lambda c: monstro(c, q), (XC[1] - .2, Y0, 1.95))
# ---------------------------------------------------------------- H1: snoring from the ceiling
@uma
def _H1():
    K = {524: dict(E=(-.40, .6), D=(.40, .6), r=20), 536: dict(E=(-.30, .30), D=(.30, .30), ag=.05), 541: dict(ag=-.03, ramp=3), 546: dict(ag=.06, ramp=3), 551: dict(ag=-.02, ramp=3), 562: dict(ag=0, E=(-.42, .75), D=(.42, .75)), 580: dict(cab=9), 606: dict(cab=0, E=(-.60, .30), D=(.60, .30))}
    return [viz(524, 632), eu(K, [(524, 'feliz'), (560, 'neutro'), (576, 'confuso'), (602, 'susto')], 524, 632, olhar=[(524, None), (578, (XB, 3.1, 1.3)), (596, (XA - .1, 2.9, 2.6))])]
def H1(Q, q):
    aviso(Q, q); pinta(Q, q, _H1()); zzz(Q, q, (XA + .10, Y0 - .10, 1.92), 578, 632, 10, tam=.24, dz=-.003, dx=.008, vida=34, cor='#BFE0FF')
# ---------------------------------------------------------------- I1: one bin has no handle
AL = lambda k: (-.50, FILA(k) - .1, 1.98)
@uma
def _I1(): return [viz(614, 746), eu({614: dict(E=(-.42, .7), D=(.42, .7), r=20), 716: dict(E=(-.60, .10), D=(.60, .10), ag=.12), 734: dict(ag=.2)}, [(614, 'confuso'), (700, 'susto'), (722, 'medo')], 614, 746, olhar=[(614, (-.7, 2.9, 2.3))])]
@uma
def _I1b(): return [a for a in cabecas(-3., .4, 614, 746, r=0, seed=5)]
def I1(Q, q):
    aviso(Q, q); pinta(Q, q, [a for a in _I1b() if a.W[0][0] < -1.2] + _I1())
    [tique(Q, q, AL(k), a, a + 34, .20) for k, a in ((4, 648), (3, 656), (2, 664), (1, 672))]
    circulo(Q, q, (-.56, Y0 - .1, 2.02), .22, 685, 722); titulo(Q, q, 690, 720, 'NO HANDLE', xy=(540, 330), t=140)
# ---------------------------------------------------------------- J1: it opens
@uma
def _J1():
    e = eu({728: dict(E=(-.60, .10), D=(.60, .10), r=22, ag=.2), 780: dict(E=(-.70, -.1), D=(.52, .1), ag=.34, inc=-10, ramp=3), 830: dict(ag=.10, inc=-8), 850: dict(E=(-.42, .7), D=(.42, .6), inc=-3, ag=0)}, [(728, 'medo'), (780, 'susto'), (846, 'confuso'), (868, 'uau')], 728, 892, olhar=[(728, (-.7, 2.9, 2.2)), (800, lambda q: (-.4, 2.9, 1.9)), (822, lambda q: np.array(plano.sai_J(q)) + [0, 0, 1.3])])
    K = {790: dict(E=(-.40, -.30), D=(.40, -.30), r=80, fr=-62), 824: dict(E=(-.66, -.50), D=(.66, -.50), fr=-8, ramp=7), 838: dict(ag=.45, E=(-.60, .2), D=(.60, .2), ramp=3), 848: dict(ag=0, E=(-.42, .8), D=(.42, .8), r=20), 862: dict(E=(-.62, -.30), D=(.50, .5), cab=8, inc=5), 880: dict(cab=0)}
    p = Ator('pij', [(780, (0, 0, 0))], K, [(780, dict(o='dorme', b='o', s=(0, -4))), (840, 'susto'), (850, 'cansado'), (874, 'sorri')], 780, 892, U=.56, sem=3, sombra=0, base=plano.sai_J, frente=mascara_o(lambda q: lisa((q - 836) / 8.))); return viz(728, 892), e, p
def pe_meia(Q, q, q0, q1):
    """a foot in a striped sock pushes out of the bin first"""
    if not q0 <= q < q1: return
    u = lisa((q - q0) / 9.); x = -.86 + .34 * u; P = (x, 3.02, 1.94 + .012 * math.sin(q * .9)); 
    def f(c):
        c.rotate(7 * math.sin(q * .75)); [ (c.drawPath(cur([(-1.6, -.10), (-.55, -.12), (-.10, -.16), (.16, -.42), (.36, -.46), (.42, -.28), (.34, .10), (.20, .26), (-.10, .24), (-.55, .20), (-1.6, .22)], True, .6), pp)) for pp in (F('#FFFFFF', 1, gl((0, -.4), (0, .3), ['#FFFFFF', '#E0E4F0'], None)),)]; g = cur([(-1.6, -.10), (-.55, -.12), (-.10, -.16), (.16, -.42), (.36, -.46), (.42, -.28), (.34, .10), (.20, .26), (-.10, .24), (-.55, .20), (-1.6, .22)], True, .6); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawLine(v, -.6, v, .5, S(.12, '#E8536A')) for v in (-.42, -.16)]; c.drawPath(el(.34, -.34, .14, .16), F('#E8536A')); c.drawPath(ret(-1.7, -.3, -.62, .4), F('#94BCF4')); c.restore(); c.drawPath(g, S(.055))
    parede(Q, q, P, .34, f, (-1.9, .9, -.9, .8), dirx=(1, .12, 0), frente=.3)
def J1(Q, q):
    v, e, p = _J1(); aviso(Q, q); v.desenha(Q, q); e.desenha(Q, q); pe_meia(Q, q, 791, 815)
    if q >= 815: p.desenha(Q, q)
    zzz(Q, q, (XA + .12, Y0 - .15, 1.98), 730, 764, 13, tam=.20, dz=-.002, dx=.008, vida=30, cor='#BFE0FF'); poeira(Q, q, (-.55, 3.0, 1.9), .5, 781, 7, vida=24, cor=('#E8DCD0', '#FFFFFF', '#F4E8DA')); poeira(Q, q, (.0, 3.0, .1), .5, 838, 9, vida=24, cor=('#E8DCD0', '#FFFFFF', '#F4E8DA'))
# ---------------------------------------------------------------- K1: after dinner half the crew disappears
@uma
def _K1():
    T = []
    for i, (n_, x, y) in enumerate((('com1', -.20, -.55), ('aero2', .22, -1.25), ('aero1', -.24, -2.10), ('com2', .26, -3.05))): T.append(Ator(n_, [(874, (x, y))], {874: dict(E=(-.42, .55), D=(.42, .55), r=180), 892 + i * 3: dict(D=(.62, -.45)), 912 + i * 3: dict(D=(.42, .6))}, [(874, 'sorri'), (900, 'feliz'), (936, 'sorri' if i in (0, 2) else 'neutro')], 874, 972, U=.60, sem=i * 3))
    return cabecas(-6., 1.4, 874, 972, seed=8), T
def K1(Q, q):
    P_, T = _K1(); some = (1, 3); pinta(Q, q, P_ + [t for i, t in enumerate(T) if i and (i not in some or q < 935 + i * 3)])
    for i in some:
        a = 935 + i * 3; x, y = T[i].W[-1][:2]; poeira(Q, q, (x, y, .9), .9, a, 12, vida=26, cor=('#FFFFFF', '#E8DCF4', '#FFE9C0'))
        if a <= q < a + 34: exclama(Q, q, (x, y, 1.75), a + 3, txt='?', cor='#FFD23E', dur=32)
    T[0].desenha(Q, q)
# ---------------------------------------------------------------- L1, M1, N1: the plane cut open
CAB = ('com1', 'aero2', 'com2', 'aero3', 'aero1', 'com2', 'aero2', 'com1')
def deitados(Q, q, pula=(), U=.40, dz0=0.):
    for i, (y, z) in enumerate(CAMAS):
        if i not in pula: dorme2d(Q, q, (-.62, y + .64, z + .16 + (dz0 if i == 0 else 0)), U, CAB[i] if i else 'pij', 78, i, cor=(('#5A6CD8', '#3A46A8'), ('#E8733A', '#B84E1E'), ('#3EA07A', '#226A4E'))[i % 3])
def sentados(q0, q1, U=.50, eu_=None):
    N_ = ('velho1', 'verm', 'barba', 'marrom', 'riso1', 'trab2', 'ruiva'); L_ = [Ator(N_[k - 1], [(q0, (XA + .02, FILA(k) - .04, .02))], {q0: dict(E=(-.4, .8), D=(.4, .8), r=20, ag=.52, fr=-13)}, [(q0, ('neutro', 'cansado', 'sorri')[k % 3])], q0, q1, U=.54, sem=k * 3, pes='sentado', Lp=1.12, sombra=0, anda=False) for k in range(1, 8) if k not in (4,)]; return L_ + [eu_ or eu({q0: dict(E=(-.42, .7), D=(.42, .7), r=30)}, [(q0, 'confuso')], q0, q1)]
@uma
def _L1(): return sentados(954, 1130)
def L1(Q, q):
    if q < 1036: zzz(Q, q, (CX, 3., 6.3), 990, 1036, 12, tam=2.6, dz=.09, dx=.05, vida=40)
    if plano.TAMPA(q) > .1: pinta(Q, q, _L1()); deitados(Q, q)
    titulo(Q, q, 1082, 1112, 'HIDDEN', xy=(540, 300), t=170); 
    if q >= 1098: seta(Q, q, (XA + .3, Y0 + .0, 1.98), 1098, 1130, 1.5, 0, '#FFD23E'); numero(Q, q, (.4, Y0 - .1, -.75), 1098, 'YOU', 190)
@uma
def _M1():
    s = lambda q: min(max((q - 1112) / 62., 0), 1); sobe = Ator('aero3', lambda q: (-.45, 6.55 - 1.95 * s(q), ZL * s(q)), {1112: dict(E=(-.5, .1), D=(.5, .3), r=-0.)}, [(1112, 'sorri')], 1112, 1299, U=.52, sem=3, sombra=0, anda=True); return sentados(1112, 1299), sobe
def M1(Q, q):
    p, s = _M1(); pinta(Q, q, p + ([s] if q < 1182 else [])); deitados(Q, q, dz0=plano.queda_M(q)); titulo(Q, q, 1222, 1262, 'TRAPDOOR', P=(-.4, 3.1, 4.45), t=130)
    [numero(Q, q, (-.2, y + .10, z + .52), 1172 + i * 3, i + 1, 120, q1=1212 + i) for i, (y, z) in enumerate(sorted(CAMAS, key=lambda c: (-c[1], c[0])))]
    if q >= 1276: poeira(Q, q, (-.4, 3.1, 2.5), .35, 1277, 5, vida=24, cor=('#FFE0C0', '#FFFFFF'))
    seta(Q, q, (.1, 3.08, 2.25), 1224, 1278, .75, 0, '#FFD23E')
@uma
def _N1():
    e = eu({1281: dict(E=(-.60, .10), D=(.60, .10), r=34, ag=.1), 1312: dict(inc=8, ag=.2), 1332: dict(ag=0, inc=2)}, [(1281, 'medo'), (1306, 'susto'), (1336, 'confuso')], 1281, 1380, olhar=[(1281, (-.6, 2.9, 2.2)), (1318, lambda q: np.array(plano.cai_N(q)) + [0, 0, 1.2])]); K = {1281: dict(E=(-.40, -.60), D=(.40, -.60), r=60, ag=.30), 1306: dict(ag=0), 1318: dict(E=(-.66, -.40), D=(.66, -.40)), 1326: dict(ag=.4, E=(-.6, .2), D=(.6, .2), ramp=3), 1336: dict(ag=0, r=40, E=(-.42, .8), D=(.42, .8)), 1350: dict(E=(-.62, -.35), D=(.50, .5), cab=7)}
    return sentados(1281, 1380, eu_=e), Ator('pij', [(1281, (0, 0, 0))], K, [(1281, dict(o='dorme', b='o', s=(0, -4))), (1326, 'susto'), (1342, 'cansado')], 1281, 1380, U=.54, sem=3, sombra=0, base=plano.cai_N, frente=mascara_o(lambda q: lisa((q - 1328) / 8.)))
def N1(Q, q):
    p, s = _N1(); pinta(Q, q, p + [s]); deitados(Q, q, (0,)); poeira(Q, q, (.0, 3.75, .1), .4, 1326, 9, vida=24, cor=('#E8DCD0', '#FFFFFF')); titulo(Q, q, 1340, 1364, 'NOT A BIN', xy=(540, 300), t=140)
# ---------------------------------------------------------------- O1: blanket, sir?
COB = lambda q: lisa((q - 1412) / 12.)
def cob_mao(some):
    def f(c, s, q):
        if q >= some: return
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; c.save(); c.translate(float(m[0]), float(m[1]) - .14); [(c.drawPath(ret(-.36 + i * .02, .04 - i * .14, .36 - i * .02, .18 - i * .14, .06), F(('#E8733A', '#F08A4A', '#FF9E5E')[i])), c.drawPath(ret(-.36 + i * .02, .04 - i * .14, .36 - i * .02, .18 - i * .14, .06), S(.035))) for i in range(3)]; c.restore()
    return f
@uma
def _O1():
    p = Ator('pij', [(1362, (.02, 3.18))], {1362: dict(E=(.10, .46, -.45), D=(.10, .46, -.45), r=-34, ag=.0), 1376: dict(E=(.12, .74, -.40), D=(.12, .74, -.40), r=-58, fr=10), 1416: dict(E=(-.42, .7), D=(.42, .7), fr=0, r=-40), 1424: dict(cab=6)}, [(1362, 'cansado'), (1371, 'fala'), (1398, 'sorri'), (1418, 'feliz')], 1362, 1437, U=.56, sem=3, fala=(1372, 1397), frente=lambda c, s, q: (mascara_o(lambda q: 1.)(c, s, q), cob_mao(1412)(c, s, q)), olhar=[(1362, (XA, 3.1, 1.3))])
    m = manta(ate=COB); e = eu({1362: dict(E=(-.42, .7), D=(.42, .7), r=30), 1398: dict(E=(-.10, .75, -.30), D=(.40, .80, -.30)), 1414: dict(E=(-.14, .40, -.12), D=(.14, .40, -.12), cab=6)}, [(1362, 'confuso'), (1388, 'uau'), (1412, 'feliz')], 1362, 1437, frente=lambda c, s, q: m(c, s, q), olhar=[(1362, (0, 3.1, 1.5)), (1414, None)]); return viz(1362, 1437), e, p
def O1(Q, q): v, e, p = _O1(); aviso(Q, q); [a.desenha(Q, q) for a in (v, e, p)]; confete(Q, q, 1416, (XA, 3.0, 1.5), 34, (1., .6), 1.0) if 0 else None
# ---------------------------------------------------------------- P1: he whispers, and the closet opens again
PASSA_P = tuple(a + NQ for a in PASSA_A)
@uma
def _P1():
    m = manta(ate=1., desce=lambda q: 2.3 * lisa((q - 1505) / 15.)); K = {1419: dict(E=(-.14, .40, -.12), D=(.14, .40, -.12), r=16), 1470: dict(r=0), 1494: dict(inc=-15, D=(.10, .62, .22), E=(-.42, .6), r=-8), 1508: dict(inc=2, r=6, E=(-.40, .75), D=(.40, .72), ramp=7)}
    e = eu(K, [(1419, 'feliz'), (1474, 'esperto'), (1500, 'fala'), (1510, 'susto')], 1419, NQ + 8, fala=(1501, 1524), frente=lambda c, s, q: m(c, s, q) if q < 1520 else None, olhar=[(1419, None), (1470, (XB + .25, 2.2, 1.35)), (1508, (0, 4.4, 1.35))])
    v = viz(1419, NQ + 8, {1419: dict(E=(-.40, .80), D=(.40, .80), cab=-9, r=-14), 1462: dict(E=(-.40, .80), D=(.36, -.05, .30), cab=0, r=10), 1484: dict(D=(.44, .6), r=26)}, [(1419, dict(o='dorme', b='o', s=(0, -4))), (1468, 'cansado'), (1486, 'duvida'), (1506, 'susto')], lambda q: lisa((q - 1466) / 9.), olhar=[(1419, None), (1480, (XA - .2, 2.2, 1.35))]); return v, e, fila_porta(PASSA_P, 1430, NQ + 8)
def P1(Q, q):
    v, e, f = _P1(); aviso(Q, q, plano.porta_P(q)); pinta(Q, q, (f if q > 1476 else []) + [v, e]); zzz(Q, q, (XB, Y0 - .1, 1.66), 1419, 1452, 16, tam=.13, dz=.006, dx=-.006, vida=24)
