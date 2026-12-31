# cena2d.py : the prisoner who puts sugar into his own wall, one function per scene
from prisao2d import *
NQ = plano.NQ; lisa = plano.lisa; quica = plano.quica
def fx(*K):
    """number that follows keys (frame, value) smoothly"""
    def f(q):
        if q <= K[0][0]: return K[0][1]
        for (a, x), (b, y) in zip(K, K[1:]):
            if q <= b: return x + (y - x) * lisa((q - a) / float(b - a))
        return K[-1][1]
    return f
RI = dict(o='feliz', b='dentes', s=(-.045, -8)); GR = dict(o='anel', b='grito', s=(.035, 22), pu=.026, bk=1.25); SOR = dict(o='anel', b='dentes', s=(-.05, -16), pu=.024)
def riso(K, q0, q1, passo=8, amp=1., E_=(-.30, .46, -.30), D_=(.30, .46, -.30)):
    """belly laugh: the body shakes, hands on the belly"""
    for i, a in enumerate(range(q0, q1, passo)): K[a] = dict(E=E_, D=D_, fr=(12 if i % 2 else -9) * amp, cab=(-8 if i % 2 else 7) * amp, ag=.07 if i % 2 else 0, ramp=5)
    return K
# ---------------------------------------------------------------- A1, R1: sugar into the mixer
PA_ = (-.30, -1.02, 0); PW_ = (1.50, -.30, 0); LAB = (.24, -1.24, 1.14)
def _despeja(quem, q0, q1, caras, olhar, fim=None):
    K = {q0 - 30: dict(E=(.10, .54, -.25), D=(.14, .54, -.25), r=46, cab=4, fr=4)}
    for i, a in enumerate(range(q0 + 10, q1, 14)): K[a] = dict(E=(.10, .54, -.21 if i % 2 else -.29), D=(.14, .54, -.21 if i % 2 else -.29), ramp=6)
    return quem(PA_, K, caras, q0 - 30, q1, frente=mao_saco(1.16, lambda q: 96 + 7 * math.sin(q * .45), dx=.12, dy=-.13, cheio_=lambda q: .7, deita=True), olhar=olhar)
def _acucar(Q, q, q0, q1): acucar_voa(Q, q, (LAB[0] - .02, LAB[1], LAB[2]), (MIXB[0] + .02, MIXB[1] + .03, MIXB[2] - .10), q0 - 30, q1, 9, 13, .055, .017, 3, .02); poeira(Q, q, (MIXB[0], MIXB[1], MIXB[2] + .02), .30, q0 - 20, 2, cont=(q0 - 20, q1), vida=20, cor=('#E8ECF8', '#FFFFFF', '#FFFFFF'), alfa=.45, vz=.5)
@uma
def _A1():
    a = _despeja(preso, 0, 136, [(-30, 'esperto'), (52, 'foco'), (84, 'esperto'), (104, 'sorri')], [(-30, (.7, -1.3, 1.3)), (6, None), (46, (.7, -1.3, 1.3)), (80, (.35, -4.5, 1.7))])
    b = diret(PW_, {-30: dict(E=(-.30, .30, -.80), D=(.62, .52), r=-30, cab=0), 26: dict(D=(.30, .34, -.02), cab=8), 60: dict(cab=-9, fr=8), 88: dict(D=(.66, .10), E=(-.60, .30), fr=0, cab=5), 110: dict(D=(.62, -.10))}, [(-30, 'duvida'), (60, 'confuso'), (90, 'uau')], -30, 136, olhar=[(-30, (.7, -1.3, 1.3))]); return a, b
def A1(Q, q): a, b = _A1(); b.desenha(Q, q); _acucar(Q, q, 0, 136); a.desenha(Q, q)
@uma
def _R1():
    a = _despeja(dirpre, 1807, NQ, [(1777, 'foco'), (1850, 'esperto'), (1888, 'esperto')], [(1777, (.7, -1.3, 1.3)), (1846, (.2, -4.5, 1.7)), (1878, (.7, -1.3, 1.3))])
    b = novo((1.50, -.30, 0), riso({1777: dict(E=(-.5, .5), D=(.5, .5), r=-26)}, 1790, NQ, 7, 1.1), [(1777, RI)], 1777, NQ); return a, b
def R1(Q, q): a, b = _R1(); b.desenha(Q, q); _acucar(Q, q, 1807, NQ); a.desenha(Q, q)
# ---------------------------------------------------------------- B1: are you baking a cake?
@uma
def _B1():
    K = {100: dict(E=(-.62, .10), D=(.62, .10), r=-18, fr=-4)}; [K.update({a: dict(E=(-.74, -.40 if i % 2 else .02), D=(.74, .02 if i % 2 else -.40), inc=4 if i % 2 else -4, ramp=5)}) for i, a in enumerate(range(130, 156, 9))]; riso(K, 160, 187, 7, 1.)
    return diret((1.55, -.52, 0), K, [(100, 'uau'), (130, dict(GR, s=(-.03, -6))), (159, RI)], 100, 187, fala=(130, 173))
def B1(Q, q): _B1().desenha(Q, q)
# ---------------------------------------------------------------- C1: a cake he never touched
CARTAZ = lambda Q, q: parede(Q, q, (-.12, 2.33, 2.10), .001, lambda c: _retrato(c, 1000.), (-420, 420, -500, 500), vol=False, frente=.0)
def _retrato(c, k):
    c.save(); c.scale(k, k); c.drawPath(ret(-.36, -.43, .36, .43), F('#F0C878', 1, gr((0, -.05), .5, ['#FFE9B0', '#E8A84A'], None))); c.save(); c.clipPath(ret(-.36, -.43, .36, .43)); c.translate(0, .02); c.scale(.40, .40); boneco(c, 'diret', D(cara=dict(o='dorme', b='sorriso', s=(-.03, -4)), corpo=(0, .45, 0), vira=.05, q=0), 0, 0, 1.); c.restore(); c.restore()
@uma
def _C1():
    w = diret((-.74, 1.30, 0), {150: dict(E=(-.44, .30), D=(.72, .02), r=18), 196: dict(D=(.86, .10), fr=6), 214: dict(E=(-.40, .20, .0), D=(.40, .30), r=0, fr=0), 232: dict(D=(.86, .02), r=24, fr=8), 248: dict(D=(.84, .12))}, [(150, 'ordem'), (212, dict(o='dorme', b='sorriso', s=(-.03, -4))), (232, 'bravo')], 150, 262, frente=creme)
    K = {150: dict(E=(.10, .42, -.52), D=(.10, .42, -.52), r=-26, cab=0)}; [K.update({a: dict(cab=(-12 if i % 2 else 12), v=(-.12 if i % 2 else .12), ramp=5)}) for i, a in enumerate(range(222, 262, 8))]
    p = preso((.80, -.12, 0), K, [(150, 'triste'), (218, 'medo'), (240, 'triste')], 150, 262, frente=algema); return w, p
def C1(Q, q): CARTAZ(Q, q); ordena(Q, q, list(_C1()))
# ---------------------------------------------------------------- C2: the last way out
@uma
def _C2(): return preso([(230, (.55, -1.35, 0)), (262, (.55, -1.35, 0)), (296, (.95, -.95, 0))], {230: dict(E=(-.44, .7), D=(.5, .2), r=118, cab=-4), 262: dict(D=(.62, -.10), E=(-.5, .4), ramp=6), 300: dict(E=(-.62, -.36), D=(.62, -.36), r=70), 318: dict(E=(-.44, .85), D=(.44, .85), r=20, cab=10, fr=8, ag=.05)}, [(230, 'triste'), (262, 'susto'), (300, 'medo'), (318, 'triste')], 230, 341, olhar=[(230, (1.7, 8, 1.9)), (314, None)])
def C2(Q, q):
    [poeira(Q, q, (1.68, -.10, (i + .1) * BH), .55, a, 5, vida=18, cor=('#C8BCB4', '#EDE4DA', '#FFFFFF'), alfa=.5) for i, a in enumerate(plano.FECHA)]; _C2().desenha(Q, q)
# ---------------------------------------------------------------- D1: bitter coffee
JAR = (.62, .50, 1.18)
@uma
def _D1():
    c = lambda q: (.36, .28, 1.30 + .02 * math.sin(q * .5)); K = {310: dict(E=(-.46, .22), D=(.40, .62), r=12), 344: dict(E=(-.10, .44, .20), cab=-6, ramp=6), 362: dict(E=(-.50, .16), cab=6, ramp=6), 390: dict(D=(.40, .40), wD=1, r=22, ramp=7), 404: dict(cab=8)}
    return preso((-.22, .22, 0), K, [(310, 'calmo'), (343, dict(o='fecho', b='o', s=(0, -4))), (362, dict(o='fecho', b='onda', s=(.03, 20), bk=1.3)), (386, 'esperto'), (426, 'sorri')], 310, 450, frente=junta(xic('E', vapor_=True), colher('D', 1.25, fx((398, 0), (408, 34), (438, 40)), lambda q: q < 432)), liD=lambda q: (.34, .32, 1.26), olhar=[(310, None), (388, (.62, .5, 1.0)), (430, None)])
def D1(Q, q): _D1().desenha(Q, q); acucar_voa(Q, q, (.60, .42, 1.22), (.62, .50, .92), 403, 432, 9, 9, .035, .013, 2, .0)
# ---------------------------------------------------------------- E1: he trades everything
ANDA = lambda x: x
@uma
def _E1():
    K = {420: dict(E=(-.44, .6), D=(.44, .5), r=-8), 456: dict(E=(-.66, .06), D=(.40, .5), ramp=6), 474: dict(D=(.5, .5), E=(-.46, .2)), 480: dict(wE=1, E=(-.5, .1), ramp=6), 496: dict(wE=0), 519: dict(wE=1, ramp=5), 532: dict(wE=0, ag=.0), 536: dict(ag=.10, E=(-.62, .30), r=-30), 546: dict(wE=1, ag=0, r=-10, ramp=5), 562: dict(wE=0, E=(-.60, -.45), D=(.60, -.45), ramp=6)}
    h = preso((1.14, .42, 0), K, [(420, 'sorri'), (456, 'esperto'), (504, 'uau'), (536, 'esperto'), (560, RI)], 420, 580, nu=lambda q: q >= 536, liE=lambda q: (.74, .34, 1.30), olhar=[(420, None), (456, lambda q: (-.8 + max(0, q - 470) * .06, -.6, 1.3)), (540, (.2, -.4, 1.2)), (560, None)]); T = [h]
    T.append(Pessoa('pr2', [(420, (-.95, -.72, 0)), (474, (-.95, -.72, 0)), (512, (3.1, -.95, 0))], {420: dict(E=(.12, .42, -.42), D=(.12, .42, -.42), r=20)}, [(420, 'sorri'), (470, 'feliz')], 420, 580, U=.58, sem=5, frente=cobertor(1., lambda q: q >= 466)))
    ca = plano.cama_E
    for n_, dx, sd in (('pr1', 1.22, 6), ('pr3', -1.22, 8)): T.append(Pessoa(n_, lambda q, dx=dx: (ca(max(q, 494))[0][0] + dx - (.9 * max(0, (494 - q) / 30.) if dx < 0 else -1.2 * max(0, (494 - q) / 30.)), -.34, 0), {420: dict(E=(-.42, .5), D=(.42, .5), r=80 if dx > 0 else 60), 494: dict(E=(.10, .46, -.62), D=(.10, .46, -.62), ag=.10, ramp=6), 503: dict(ag=0)}, [(420, 'foco'), (503, 'sorri')], 420, 580, U=.60, sem=sd))
    T.append(Pessoa('pr4', [(512, (-1.6, -.10, 0)), (526, (-1.6, -.10, 0)), (544, (-.10, -.25, 0)), (547, (-.10, -.25, 0)), (579, (-2.4, -.95, 0))], {512: dict(E=(-.50, .40), D=(.50, .40), r=30), 548: dict(E=(-.66, -.02), D=(.66, -.02), r=-30)}, [(512, 'sorri'), (546, RI)], 512, 580, U=.58, sem=9, frente=mao_botas(.62, lambda q: q >= 542))); return T
def E1(Q, q):
    h, a, b, c, d = _E1(); L = [h, a]
    if q >= 466: L += [b, c]
    if q >= 530: L.append(d)
    ordena(Q, q, L); [acucar_voa(Q, q, (.66, .40, 1.30), (.62, .50, .95), x, x + 10, 8, 14, .04, .015, 4 + i, .0) for i, x in enumerate((482, 521, 548))]
# ---------------------------------------------------------------- F1: a hundred pounds
@uma
def _F1():
    p = preso((-1.18, -1.05, 0), {540: dict(E=(-.44, .8), D=(.44, .7), r=30), 628: dict(E=(-.62, -.20), D=(.62, -.10), ag=.06, ramp=4), 660: dict(E=(-.58, -.55), D=(.58, -.55), pula=0, r=16), 668: dict(pula=.12, ramp=4), 675: dict(pula=0, ramp=4)}, [(540, 'calmo'), (598, 'esperto'), (626, 'uau'), (658, RI)], 540, 684, nu=True, olhar=[(540, (1.2, -1., 1.6)), (626, lambda q: (0, -.95, max(.4, 3.4 - (q - 626) * .10))), (664, None)])
    K = riso({540: dict(E=(-.5, .4), D=(.5, .4), r=-22)}, 572, 616, 7, 1.15); K.update({620: dict(E=(-.40, .40), D=(.70, -.52), fr=0, cab=0, r=-16, ramp=6), 640: dict(D=(.72, -.34))}); riso(K, 652, 684, 7, 1.1)
    return p, diret((1.32, -.98, 0), K, [(540, RI), (618, 'ordem'), (650, RI)], 540, 684)
def F1(Q, q):
    ordena(Q, q, list(_F1())); [poeira(Q, q, (plano.saco_F(i, 800)[0][0], -1.25, plano.saco_F(i, 800)[0][2] + .05), .5, a, 9, vida=20, cor=('#B89878', '#D8BC9C', '#EEDCC4'), alfa=.45) for i, a in enumerate(plano.CAI_F)]; titulo(Q, q, 643, 676, '100 LB', xy=(540, 420), t=190)
# ---------------------------------------------------------------- G1: an old door handle
@uma
def _G1():
    t = plano.TIRA; mh = lambda q: (MACP[0] + .04, MACP[1] - .16, MACP[2] - .04)
    p = preso((-.55, 1.50, 0), {650: dict(E=(-.46, .5), D=(.44, .7), r=-14), 696: dict(E=(-.40, .20), D=(.30, -.30), ramp=6), 716: dict(E=(-.70, .22), D=(.44, .6), ramp=6), 730: dict(wE=1, r=-40, ramp=7), t: dict(wE=1), t + 3: dict(wE=0, E=(-.70, -.10), r=-10, inc=6, ag=.1, ramp=5), 760: dict(E=(-.66, -.30), inc=0, ag=0)}, [(650, 'sorri'), (694, 'esperto'), (730, 'foco'), (t + 3, 'uau'), (758, RI)], 650, 790, liE=mh, frente=mao_mac('E', 1.0, lambda q: q > t, dy=-.10, dx=-.02), olhar=[(650, (-2., 1.4, 1.8)), (714, (-1.7, 1.15, 1.0)), (756, None)])
    w = diret((-2.02, 1.62, 0), riso(riso({650: dict(E=(-.44, .5), D=(.5, .3), r=24)}, 672, 694, 7, .7) | {698: dict(E=(-.42, .5), D=(.30, -.10), fr=0, cab=8, r=30)}, 746, 790, 7, 1.2), [(650, RI), (697, 'duvida'), (722, 'confuso'), (746, RI)], 650, 790, frente=creme); return p, w
def G1(Q, q):
    CARTAZ(Q, q); ordena(Q, q, list(_G1())); t = plano.TIRA
    if t < q < t + 14: poeira(Q, q, (MACP[0], MACP[1] - .1, MACP[2]), .35, t, 8, vida=14, cor=('#D8B890', '#F4E0C4', '#FFFFFF'), alfa=.6)
    brilho_m(Q, q, (-1.02, 1.3, 1.52), 762, 780, .55)
# ---------------------------------------------------------------- H1: a wall without a door
@uma
def _H1():
    hp = lambda q: (1.98 + .05 * math.sin(q * .16), -.14, 1.30 + .10 * math.sin(q * .11))
    p = preso((1.45, -.42, 0), {760: dict(E=(-.44, .6), D=(.6, .0), wD=1, r=30), 806: dict(E=(-.60, .10)), 836: dict(E=(-.62, -.18), r=16), 862: dict(E=(-.46, .5))}, [(760, 'foco'), (804, 'sorri'), (836, 'esperto')], 760, 892, nu=True, liD=hp, frente=mao_mac('D', 1.0, dy=-.05), olhar=[(760, (2., 0, 1.3)), (802, None)]); T = [p]
    T.append(diret((.42, -1.12, 0), riso({760: dict(r=26, E=(-.4, .4), D=(.4, .4))}, 772, 892, 8, 1.25), [(760, RI)], 760, 892)); al = [('pr1', 3.02, -1.10, -32, 6), ('pr4', -.22, -.55, 40, 9), ('pr3', 2.52, -.40, -40, 8), ('pr2', 2.36, -1.55, -14, 5)]
    for i, (n_, x, y, r_, sd) in enumerate(al):
        K = {760: dict(r=r_, E=(-.4, .5), D=(.4, .5))}
        if i % 2: riso(K, 784 + i * 2, 892, 9, 1.1)
        else: [K.update({a: dict(D=(.78, .04 if j % 2 else -.16), E=(-.30, .44, -.30), fr=-8 if j % 2 else 6, ramp=5)}) for j, a in enumerate(range(786, 892, 9))]
        T.append(Pessoa(n_, [(760, (x, y, 0))], K, [(760, 'sorri'), (784 + i * 3, RI)], 760, 892, U=.60 if n_ != 'pr2' else .56, sem=sd))
    return T
def H1(Q, q): ordena(Q, q, list(_H1()))
# ---------------------------------------------------------------- I1, J1: the hammer test
def _golpes(K, H_, sobe=(.30, .30, .55), desce=(.22, .62, .02)):
    for a in H_: K[a - 9] = dict(E=(.02, .30, .42), D=(sobe[0], sobe[1], sobe[2]), fr=-8, ramp=6); K[a - 2] = dict(E=(.10, .56, .02), D=desce, fr=9, ramp=3); K[a + 7] = dict(E=(.10, .46, -.42), D=(.30, .46, -.30), fr=0, ramp=6)
    return K
def _angm(H_, sobe=-42., bate=66.):
    R_ = 34.
    def f(q):
        v = R_
        for a in H_:
            if a - 12 <= q < a - 3: v = R_ + (sobe - R_) * lisa((q - a + 12) / 8.)
            elif a - 3 <= q < a: v = sobe + (bate - sobe) * ((q - a + 3) / 3.) ** 1.5
            elif a <= q < a + 6: v = bate - 22 * math.sin(math.pi * min(1, (q - a) / 5.)) * .8 - 74 * lisa((q - a) / 6.) * 0
            elif a + 6 <= q < a + 12: v = bate + (R_ - bate) * lisa((q - a - 6) / 6.)
        return v
    return f
@uma
def _I1():
    G_ = plano.GOLPE_I; w = diret([(850, (-2.62, -.70, 0)), (G_[0] + 3, (-2.35, -.70, 0)), (G_[1] - 5, (-2.0, -.70, 0)), (G_[1] + 3, (-2.0, -.70, 0)), (G_[2] - 5, (-1.62, -.70, 0)), (G_[2] + 3, (-1.62, -.70, 0)), (G_[3] - 5, (-1.24, -.70, 0)), (996, (-1.24, -.70, 0))], _golpes({850: dict(E=(.10, .46, -.42), D=(.30, .46, -.30), r=58)}, G_), [(850, 'foco'), (G_[0], 'bravo'), (G_[1] + 4, 'duvida'), (G_[2], 'bravo')], 850, 994, anda=False, frente=mao_marr(_angm(G_), 1.0))
    p = preso((1.55, -.62, 0), {850: dict(E=(-.44, .8), D=(.44, .8), r=-56), 930: dict(E=(-.36, -.10), D=(.36, -.10))}, [(850, 'medo')], 850, 994, nu=True, treme=.3); return w, p
def _ponto_I(i): return ((-2.35, -2.0, -1.62, -1.24)[i] + .62, -.03, 1.40)
def _bate(Q, q, P, a, k=1.):
    if 0 <= q - a < 8: p, z, f = proj(q, P); Q.estrela(float(p[0]), float(p[1]), f / z * .55 * k * (1 - (q - a) / 8.), '#FFF2B0', 1., (q - a) * 14, 8, .05)
    faiscas(Q, q, P, a, a + 1, 9, a, (1., 3.2), (0, 6.28), 5., 13, .020)
def I1(Q, q): w, p = _I1(); p.desenha(Q, q); w.desenha(Q, q); [bate_m(Q, q, w, a) for a in plano.GOLPE_I]
@uma
def _J1():
    a, b = plano.GOLPE_J, plano.QUEBRA; f0 = _angm([a, b], -50, 62); ang = lambda q: f0(q) if q < b + 3 else 62 - 58 * lisa((q - b - 3) / 8.)
    K = _golpes({960: dict(E=(.10, .46, -.42), D=(.30, .46, -.30), r=46)}, [a, b]); K[b + 5] = dict(E=(.06, .46, -.02), D=(.20, .46, .10), r=14, fr=0, ramp=5)
    return diret((-.86, -.60, 0), K, [(960, 'foco'), (a, 'furia'), (a + 14, 'bravo'), (b, 'susto')], 960, 1064, frente=mao_marr(ang, 1.12, quebrada=lambda q: q >= b), treme=.25, olhar=[(960, None), (b + 6, (-.6, -2.6, 1.9))])
def J1(Q, q):
    a, b = plano.GOLPE_J, plano.QUEBRA; w = _J1(); w.desenha(Q, q); [bate_m(Q, q, w, x, 1.1) for x in (a, b)]
    if b <= q < b + 22: t = (q - b) / 30.; P = np.array(plano.HPJ) + [-.05 - .4 * t, -.15 - 1.9 * t, 2.6 * t - 3.6 * t * t]; p, z, f = proj(q, P); k = f / z * .64 * 1.12; Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.rotate((q - b) * 26), cabeca_m(c, 0, 0, k), c.restore()))
# ---------------------------------------------------------------- K1, L1: the last corner
SEG = (.62, .62)
def _suor(q0): return lambda c, s, q: [suor(c, s, q + d, q0, 9999, sg) for d, sg in ((0, 1), (11, -1))]
@uma
def _K1():
    p = preso((1.74, -.40, 0), {1030: dict(E=(-.20, -.26, -.50), D=(.20, -.26, -.50), r=-6), 1096: dict(ag=-.04, cab=0), 1112: dict(cab=4)}, [(1030, 'sorri'), (1062, SOR), (1096, dict(o='anel', b='bico', s=(-.05, -16), pu=.022))], 1030, 1151, nu=True, roxo=fx((1098, 0.), (1136, .92)), treme=.25, frente=_suor(1066), olhar=[(1030, None), (1076, lambda q: (.75, -.8, 1.4)), (1112, None)])
    w = diret([(1030, (-.35, -.85, 0)), (1056, (-.35, -.85, 0)), (1088, (.74, -.80, 0))], {1030: dict(E=(-.5, .5), D=(.62, .30), r=70), 1090: dict(r=46), 1096: dict(D=(.74, -.12), fr=8, ramp=7), 1118: dict(D=(.78, -.30), fr=12)}, [(1030, 'duvida'), (1092, 'foco')], 1030, 1151, frente=mao_marr(fx((1090, 38), (1100, 30), (1120, 14)), 1.0, 'D', lambda q: True, False), olhar=[(1030, None), (1086, (2.1, -1.5, 1.4))]); return p, w
def K1(Q, q): p, w = _K1(); p.desenha(Q, q); w.desenha(Q, q)
@uma
def _L1():
    p = preso((1.74, -.40, 0), {1120: dict(E=(-.20, -.26, -.50), D=(.20, -.26, -.50), r=-6), 1186: dict(ag=.16, cab=-8, ramp=5)}, [(1120, dict(o='anel', b='bico', s=(-.05, -16), pu=.022)), (1186, dict(o='fecho', b='o', s=(0, -14), bk=1.3))], 1120, 1202, nu=True, roxo=fx((1130, .92), (1185, .97), (1198, .2)), treme=.35, frente=_suor(1100))
    K = {1120: dict(E=(-.5, .2), D=(.62, -.40), r=40)}; K[1140] = dict(r=0, E=(-.66, .0), D=(.60, -.55), ramp=7)
    for i, a in enumerate(range(1149, 1186, 9)): K[a] = dict(D=(.62, -.22 if i % 2 == 0 else -.66), E=(-.74, .10 if i % 2 else -.10), fr=8 if i % 2 == 0 else -2, ramp=5)
    K[1190] = dict(E=(-.30, .40, -.30), D=(.30, .40, -.30), fr=-6)
    return p, diret((.80, -.95, 0), K, [(1120, 'foco'), (1144, GR), (1188, 'orgulho')], 1120, 1202, fala=(1146, 1187), frente=mao_marr(fx((1138, -30), (1146, -14), (1200, -10)), .92, 'D', lambda q: True, False))
def L1(Q, q): p, w = _L1(); p.desenha(Q, q); w.desenha(Q, q)
# ---------------------------------------------------------------- M1, N1: night
NT = lambda b=(0, 0, 0), k=.46: tom(k, brilho=b)
@uma
def _M1():
    a, b = plano.ENTRA; h = lambda q: (MAC[0] - .10, -plano.mac_M(q) - .16, MAC[1] - .06)
    return preso([(1170, (.70, -.75, 0)), (1184, (.70, -.75, 0)), (1212, (1.26, -.58, 0))], {1170: dict(E=(-.44, .5), D=(.5, .1), r=60), 1206: dict(wD=1, r=62, ramp=8), a: dict(fr=8, E=(-.52, .34)), b: dict(fr=16), 1302: dict(r=40, fr=6)}, [(1170, 'esperto'), (a - 8, 'foco'), (1262, dict(o='lido', b='bico', s=(-.03, -4))), (1294, RI)], 1170, 1332, nu=True, liD=h, olhar=[(1170, (.6, -4, 1.6)), (1206, (MAC[0] + .3, -.9, MAC[1] - .1)), (1300, (2.2, -2.4, 1.5))])
def M1(Q, q):
    a = _M1(); pinta_luz(Q, q, [a], lambda x: NT((.30, .20, .06)))
    m = lambda c, s, q_: 0; P = (MAC[0] - .10, -plano.mac_M(q) - .20, MAC[1] - .06)
    if q >= 1212: p, z, f = proj(q, P); k = f / z * .62; Q.pinta(lambda c: [(c.drawPath(g, F('#EAD8E0')), c.drawPath(g, S(k * .036))) for g in [el(float(p[0]) - k * .06 + i * k * .062, float(p[1]) - k * .02, k * .052, k * .075) for i in range(3)] + [el(float(p[0]) - k * .04, float(p[1]) + k * .055, k * .085, k * .055)]])
    [respinga(Q, q, (MAC[0], -.03, MAC[1] - .1), x, x + 2, 3, x, (.5, 1.2), (3.4, 6.0), 5., 16, .020, ('#E4E0D8', '#D6D3CC', '#F6F2EA'), '#6A6474') for x in (1262, 1272, 1282)]
    balao(Q, q, (760, 470), 215, 1284, 1322, lambda c: (c.save(), c.translate(0, .06), pudim(c, .95, q, lisa((q - 1290) / 12.)), c.restore()), (1.34, -.56, 2.02))
@uma
def _N1():
    g0, g1 = plano.GIRA_N; h = lambda q: (MAC[0] - .24, -.26 + .30 * lisa((q - 1348) / 10.), MAC[1] + .10 - .20 * lisa((q - g0) / 12.))
    return preso([(1300, (1.26, -.58, 0)), (1366, (1.26, -.58, 0)), (1392, (.74, -.72, 0), 'freio')], {1300: dict(E=(-.52, .34), D=(.6, .1), wD=1, r=62), 1348: dict(fr=14, ramp=5), 1362: dict(wD=0, D=(.70, .10), E=(-.62, -.20), fr=-10, ramp=5), 1392: dict(r=20, fr=0, ag=.12, ramp=4), 1404: dict(ag=0, E=(-.50, -.52), D=(.82, -.10), r=10, ramp=6), 1430: dict(D=(.84, -.02), cab=6)}, [(1300, 'foco'), (1350, 'foco'), (1364, 'susto'), (1392, 'uau'), (1408, RI)], 1300, 1453, nu=True, anda=False, liD=h, olhar=[(1300, (MAC[0] + .3, -.9, MAC[1] - .1)), (1364, (2.0, -.2, .9)), (1408, None)])
def N1(Q, q):
    k = lisa((q - 1366) / 24.); None
    pinta_luz(Q, q, [_N1()], lambda x: NT((.22 + .10 * k, .16 + .14 * k, .06 + .22 * k), .46 + .16 * k)); c = plano.CAI_N; poeira(Q, q, (DXM, 1.4, .25), 1.6, c, 12, vida=26, cor=('#6A74B0', '#98A4D4', '#C4CEF4'), alfa=.45, vz=.9); poeira(Q, q, (DXM, -.2, .15), .8, c + 2, 7, vida=22, cor=('#6A74B0', '#98A4D4', '#C4CEF4'), alfa=.35)
# ---------------------------------------------------------------- O1, O2: between the grains
def _rosto(Q, q, i, tipo, acucar, g=(0, 0)):
    P, _, k = plano.grao_q(i, q, acucar); R = plano.GRAOS[i][3] * k; p, z, f = proj(q, P); r = f / z * R; Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1]) - r * .04), cara_p(c, r * .72, tipo, g, q, i), c.restore())); return float(p[0]), float(p[1]), r
_LADO = ((-1, -.9), (1, -.9), (-1, .75), (-1, .35), (1, .35), (1, -1.0))
def O1(Q, q):
    e = plano.PEDRA_O; dr = lisa((q - 1452) / 36.)
    for i in (5, 3, 4, 0, 1, 2):
        dur = q >= e - 4 + i; x, y, r = _rosto(Q, q, i, 'duro' if dur else 'uau' if q < 1450 + i * 2 else 'sorri', False, (_LADO[i][0] * .8, _LADO[i][1] * .5) if not dur else (0, 0))
        if q < e + 2: sx, sy = _LADO[i]; k = 1 - lisa((q - e + 6) / 6.); bx, by = x + sx * r * .14, y + r * .30; dx, dy = x + sx * r * 1.02, y + sy * r * .86; Q.pinta(lambda c: (canudo(c, bx, by, dx, dy, r * .085 * max(k, .05), q, 1.), c.save(), c.translate(dx + sx * r * .10, dy), gota_a(c, r * (.44 - .30 * dr) * max(k, .05)), c.restore()) if k > .06 else None)
    if e <= q < e + 9: [Q.estrela(float(proj(q, plano.GRAOS[i][:3])[0][0]), float(proj(q, plano.GRAOS[i][:3])[0][1]), 260 * (1 - (q - e) / 9.), '#FFFFFF', .9, i * 30, 6, .04) for i in (0, 1, 2)]
def O2(Q, q):
    e = plano.EMB
    if q < e + 8: r = random.Random(5); [acucar_voa(Q, q, (r.uniform(-1.8, 1.8), -1.2, 3.0), (r.uniform(-1.5, 1.5), -.9, r.uniform(-1., 1.)), 1534 + j * 2, e + 2, 13, 1, .5, .05, j, .0) for j in range(6)]
    for i in (5, 3, 4, 0, 1, 2):
        h = e - 8 + (i * 5) % 14; t = q - h; x, y, r_ = _rosto(Q, q, i, 'uau' if -14 < t < 10 else 'dorme' if t >= 34 else 'sorri', True, (0, -.6) if t < 10 else (0, 0)); sx, sy = _LADO[i]; v = max(0, t) / 26.
        if v < 1: bx, by = x + sx * r_ * .14, y + r_ * .30; dx, dy = x + sx * r_ * (1.02 + 1.6 * v), y + sy * r_ * (.86 + .9 * v) - r_ * .9 * v * (1 - v) * 2; Q.pinta(lambda c: ((canudo(c, bx, by, dx, dy, r_ * .085, q, 0.) if t < 2 else None), c.save(), c.translate(dx + sx * r_ * .10, dy), gota_a(c, r_ * .40), c.restore()), alfa=min(1., (1 - v) * 4))
    if 1596 <= q:
        t = lisa((q - 1596) / 9.); b = math.sin((q - 1604) * .42) * math.exp(-max(0, q - 1604) * .05) * 40 if q > 1604 else 0; X, Y = 640 + b, 250 + 420 * t; Q.pinta(lambda c: (c.save(), c.translate(X, Y), c.rotate(14 + b * .1), c.scale(300, 300), c.drawLine(0, -2.4, 0, 0, S(.17)), c.drawLine(0, -2.4, 0, 0, S(.10, '#C8D2E2')), (lambda g: (c.drawPath(g, F('#DCE4F0', 1, gl((-.25, 0), (.25, 0), ['#FFFFFF', '#C8D2E2', '#8E9AB4'], None))), c.drawPath(g, S(.06))))(el(0, .28, .25, .36)), c.restore()))
# ---------------------------------------------------------------- P1: a door in the wall
@uma
def _P1():
    w = diret([(1600, (1.68, -1.9, 0)), (1640, (1.68, -.55, 0))], {1600: dict(E=(-.44, .7), D=(.44, .7), r=180), 1656: dict(E=(-.58, -.20), D=(.58, -.20), ag=.10, ramp=5), 1672: dict(E=(-.62, -.50), D=(.62, -.50), ag=0), 1700: dict(E=(-.5, .4), D=(.5, .4), cab=9)}, [(1600, 'orgulho'), (1652, 'confuso'), (1670, GR), (1700, SOR)], 1600, 1729, frente=creme, olhar=[(1600, None), (1650, (1.7, 2.0, .5)), (1672, (1.7, 5.5, 1.8)), (1698, (1.9, 1.9, .5)), (1716, (1.6, 5.4, 1.7))])
    v = Pessoa('pr2', [(1600, (2.02, -1.5, 0)), (1690, (2.02, -1.25, 0))], {1600: dict(E=(-.3, .5), D=(.3, .5), r=186)}, [(1600, 'uau'), (1690, RI)], 1600, 1729, U=.58, sem=5); return w, v
def P1(Q, q):
    w, v = _P1(); v.desenha(Q, q); w.desenha(Q, q); sprite(Q, q, (1.30, 1.55, ESPM + .02), .62, lambda c: (OB.caneca(c, 0, -.24, 1.6, 0, 1.), [c.drawPath(cur([(d + .03 * math.sin(q * .14 + i + d * 9), -.50 - .13 * i) for i in range(4)]), S(.034, '#FFFFFF', .8)) for d in (-.06, .07)]), (-.7, .7, -1.2, .2), sombra=.4)
# ---------------------------------------------------------------- Q1: who bought it?
@uma
def _Q1():
    w = diret((-.28, 1.30, 0), {1690: dict(E=(-.44, .3), D=(.44, .3), r=0), 1762: dict(E=(-.50, .10), D=(.50, .10), ramp=6), 1784: dict(E=(-.40, .16, .0), D=(.40, .16, .0), ag=.10, cab=6), 1804: dict(ag=.2, cab=-8)}, [(1690, 'confuso'), (1758, 'susto'), (1784, SOR)], 1690, 1826, frente=junta(creme, _suor(1764)), olhar=[(1690, (.6, .2, 1.5)), (1790, None)], treme=.2)
    a = Pessoa('polz', [(1690, (.94, .0, 0))], {1690: dict(E=(-.40, .40), D=(.44, .8), r=-40), 1728: dict(E=(-.50, -.18), ramp=7), 1772: dict(E=(-.54, -.26))}, [(1690, 'bravo')], 1690, 1826, U=.62, sem=6, frente=recibo('E', lambda q: q >= 1722, 1.0), olhar=[(1690, (-.3, 1.3, 1.6))])
    b = Pessoa('guardaz', [(1690, (-.98, .02, 0))], {1690: dict(E=(-.44, .8), D=(.30, .36, -.10), r=44), 1774: dict(D=(.74, .0), ramp=6)}, [(1690, 'duvida'), (1774, 'bravo')], 1690, 1826, U=.62, sem=11, olhar=[(1690, (-.3, 1.3, 1.6))]); return w, a, b
def Q1(Q, q): CARTAZ(Q, q); ordena(Q, q, list(_Q1()))
