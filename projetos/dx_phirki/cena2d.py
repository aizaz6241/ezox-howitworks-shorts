# cena2d.py : the pilot, the seth with the wig and the pinwheel, one function per scene
from dx_phirki2d import *
NQ = plano.NQ; lisa = plano.lisa
CLARO, PADT, TARDE = (1.03, 1.0, 1.0), (1.03, 1.0, .97), (1.06, .95, .90)
PAZ = dict(o='dorme', b='sorriso', s=(-.03, -4)); CALMO = dict(o='lido', b='sorriso', s=(-.01, 2)); ZOMBA = dict(o='feliz', b='aberta', s=(-.04, -6)); FECHA = dict(o='fecho', b='onda', s=(.03, 16))
GRITO = dict(o='anel', b='grito', s=(-.05, -14), pu=.022, bk=1.25)
LEV_ = lambda u: np.array(ponta_lev(u)) + [0, .04, .06]
def pil(K, caras, q0, q1, pose, liD, u=lambda q: 0., **k):
    """the pilot in his seat: left hand on the stick, liD(q) = place of the other hand (helicopter coordinates)"""
    KK = {q0 - 30: dict(r=k.pop('r', 3), ag=.52, fr=2, wE=1, wD=1)}
    for a, b in K.items(): KK.setdefault(a, {}).update(b)
    return Ator('pilo', [(q0, PIL)], KK, caras, q0, q1, U=.62, sem=2, pes='sentado', Lp=1.12, sombra=0, anda=False, base=lambda q: pose(q)[0], liE=k.pop('liE', lambda q: np.array(CIC) + [0, .02, .04]), liD=liD, meio=echarpe(u), **k)
def seth_(K, caras, q0, q1, pose, **k):
    KK = {q0 - 30: dict(r=k.pop('r', -4), ag=.52, fr=2, E=(.16, .50, -.42), D=(.16, .50, -.42))}
    for a, b in K.items(): KK.setdefault(a, {}).update(b)
    return Ator('sethp', [(q0, SET)], KK, caras, q0, q1, U=.63, sem=5, pes='sentado', Lp=1.12, sombra=0, anda=False, base=lambda q: pose(q)[0], **k)
def mistura(*C):
    """hand that moves between places: C = (frame, place or function, frames it needs)"""
    def f(q):
        P = None
        for a, w, n in C:
            w = np.array(w(q) if callable(w) else w, float); P = w if P is None else P + (w - P) * lisa((q - a) / float(n))
        return P
    return f
def peruca_voa(Q, q, P, ang, vento=1., U=.63): no_mundo(Q, q, P, U, lambda c: peruca(c, None, 0, .30, 0, q, 1., vento), ang)
def mao_botao(Q, q, P, lado=1, k=.085, press=0.):
    """white fist with a pointing finger that lies over the red button"""
    p, z, f = proj(q, P); k = f / z * k
    def fn(c): c.save(); c.translate(float(p[0]), float(p[1])); c.scale(k, k); g = cur([(-.34, 1.5), (-.42, .1), (-.30, -.62), (0, -.84), (.30, -.62), (.42, .1), (.34, 1.5)], True, .7); c.drawPath(g, F(MAO_)); c.drawPath(g, S(.20)); b = el(.05, 1.75, .95, .80); c.drawPath(b, F(MAO_)); c.drawPath(b, S(.20)); [c.drawLine(x, 1.35, x + .02, 1.95, S(.14)) for x in (.42, .05)]; c.restore()
    Q.pinta(fn)
# ---------------------------------------------------------------- A1 and U1: one and the same scene. t = frame (A1) or frame - NQ (U1)
DEDO = lambda q: np.array(BOT) + [-.01, -.10, -.06]
@uma
def _A():
    P = plano.pose_A; u = lambda t: lisa((t - 108) / 22.)
    p = pil({-150: dict(cab=0), -52: dict(inc=9, ramp=14), -30: dict(cab=-2), 60: dict(cab=-6), 92: dict(fr=7, ramp=6), 108: dict(fr=2), 114: dict(inc=0, cab=0, ramp=10)}, [(-150, CALMO), (-46, 'esperto'), (20, PAZ), (76, CALMO), (100, PAZ)], -115, 134, P, mistura((-200, LEV_(1), 1), (-52, lambda t: DEDO(t) + np.array([-.13, -.12, -.15 + .012 * math.sin(t * .2)]), 40), (88, DEDO, 11), (113, LEV_(1), 14)), u, olhar=[(-150, (-.2, -8., 1.6)), (-58, (.0, -.9, 2.5)), (4, (.1, -4., 2.0)), (70, (.0, -.9, 2.45)), (104, (-.1, -6., 1.7))])
    K = {-150: dict(E=(.16, .50, -.34), D=(.16, .50, -.34)), -70: dict(cab=6), -52: dict(E=(.50, .30, .10), D=(.55, .20, .0), ramp=6), -38: dict(E=(.58, .16, .52), D=(.62, .16, .55), ag=.46, cab=-6, ramp=4), -14: dict(E=(.50, .46, .10), D=(.30, .54, .08), ag=.52, cab=5), 6: dict(E=(.62, .42, .16), D=(.26, .54, .02), cab=-7), 30: dict(E=(.56, .46, .05), cab=6), 54: dict(E=(.64, .40, .20), D=(.30, .54, .14), cab=-6), 82: dict(E=(.50, .30, .30), D=(.54, .26, .34), ramp=6), 104: dict(E=(.66, .12, .62), D=(.68, .12, .62), ag=.40, cab=0, ramp=4), 122: dict(E=(.60, .15, .50), D=(.72, .1, .40))}
    s = seth_(K, [(-150, 'orgulho'), (-56, 'confuso'), (-44, 'susto'), (-38, GRITO), (-10, 'medo'), (30, dict(o='anel', b='falo', s=(-.04, -20), pu=.022)), (62, 'medo'), (84, 'susto'), (103, GRITO)], -115, 134, P, olhar=[(-150, (.3, -6., 1.7)), (-60, (.0, -.7, 2.2)), (-2, (-.35, -.5, 1.95)), (66, (.0, -.7, 2.3)), (112, (.3, -4., 1.2))], treme=.25, pisca=False); return p, s
def _desenha_A(Q, q, t):
    """everything is drawn with the clock t, so the last picture of the film is the one before the first"""
    amb(CLARO); p, s = _A(); s.desenha(Q, t); p.desenha(Q, t)
    if t >= 84 and t < 114: mao_botao(Q, t, np.array(plano.pose_A(t)[0]) + mistura((-200, DEDO(0) + [-.13, -.12, -.15], 1), (88, np.array(BOT) + [0, -.07, .0], 11), (106, DEDO(0) + [-.13, -.12, -.15], 9))(t) + [0, 0, -.02])
    if 99 <= t < 107: b = proj(t, plano.no_h(plano.pose_A(t), BOT))[0]; Q.estrela(float(b[0]), float(b[1]), 250 * (1 - (t - 99) / 8.), '#FFE9A0', 1., t * 8, 8, .05)
    sobe_ar(Q, t, lambda q_: .9 * lisa((q_ - 106) / 24.), plano.pose_A, 30)
def A1(Q, q): _desenha_A(Q, q, q)
def U1(Q, q): _tempo(Q, q, q - NQ)
def _tempo(Q, q, t):
    """U1 is A1 before its first frame: every drawing function counts in t, the lens is the one of the real frame"""
    c0 = CTX['cam']; CTX['cam'] = lambda x: c0(x + NQ); _desenha_A(Q, q, t); CTX['cam'] = c0
# ---------------------------------------------------------------- B1: the wig goes up
HS_ = lambda q: np.array(SET) + [.0, -.02, 1.46]
@uma
def _B1():
    P = plano.pose_A; p = pil({}, [(90, PAZ), (190, 'calmo'), (230, PAZ)], 116, 278, P, lambda q: LEV_(1), lambda q: 1., olhar=[(90, (-.1, -6., 1.7)), (196, (.5, .0, 2.5)), (236, (-.1, -6., 1.7))])
    K = {100: dict(E=(.66, .12, .62), D=(.68, .12, .62), ag=.40), 132: dict(E=(.70, .1, .75), D=(.70, .1, .78), cab=6, ramp=5), 146: dict(cab=-6, E=(.62, .1, .55)), 160: dict(cab=6, D=(.62, .1, .5)), 176: dict(cab=-4, E=(.55, .2, .3), D=(.55, .2, .3)), 206: dict(E=(.50, .10, .72), D=(.50, .10, .72), cab=0, ramp=6), 226: dict(E=(.34, .06, .96), D=(.34, .06, .96), ramp=5), 250: dict(E=(.40, .1, .86), D=(.34, .06, .96))}
    s = seth_(K, [(100, GRITO), (190, 'susto'), (208, 'confuso'), (224, GRITO), (250, 'medo')], 116, 278, P, semchapeu=lambda q: q >= 214, olhar=[(100, (.3, -4., 1.2)), (190, (.45, -.4, 3.0))], treme=.5); return p, s
def _peruca_B(q):
    """from the head to the ceiling and back"""
    a = HS_(q); b = np.array([.57, .02, 2.37]); u = quica_(q - 214); return a + (b - a) * u + [.012 * math.sin(q * 1.7), 0, 0], 9 * math.sin(q * .9) * (1 - lisa((q - 226) / 10.)) + 3 * math.sin(q * 1.2)
def quica_(t): return lisa(t / 11.) if t < 11 else 1 - .10 * math.exp(-(t - 11) * .25) * abs(math.sin((t - 11) * .55))
def B1(Q, q):
    amb(CLARO); p, s = _B1(); P = plano.pose_A; s.desenha(Q, q); sobe_ar(Q, q, lambda q_: 1., P, 34)
    if q >= 214: a, an = _peruca_B(q); peruca_voa(Q, q, np.array(P(q)[0]) + a, an)
    if 224 <= q < 232: b = proj(q, np.array(P(q)[0]) + [.57, .0, 2.50])[0]; Q.estrela(float(b[0]), float(b[1]), 230 * (1 - (q - 224) / 8.), '#FFFFFF', 1., q * 7, 7, .05)
    p.desenha(Q, q)
# ---------------------------------------------------------------- C1: engine on, not a word, and then he shouts
TQ = 318
@uma
def _C1():
    P = plano.pose_A; u = lambda q: 1 - lisa((q - 308) / 20.); p = pil({340: dict(cab=0), 372: dict(cab=5)}, [(250, PAZ), (306, CALMO), (366, dict(o='lido', b='linha', s=(-.02, 2)))], 260, 409, P, mistura((200, LEV_(1), 1), (276, DEDO, 20), (309, LEV_(1), 16)), u, olhar=[(250, (.0, -.9, 2.5)), (312, (-.1, -6., 1.7)), (376, (.4, -.3, 1.9)), (394, (-.1, -6., 1.7))])
    K = {250: dict(E=(.34, .06, .96), D=(.34, .06, .96)), 312: dict(E=(.55, .2, .3), D=(.55, .2, .3), ramp=6), 334: dict(E=(.22, .50, -.3), D=(.22, .50, -.3)), 356: dict(r=-38, E=(.78, .36, -.06), D=(.30, .5, -.3), fr=12, ramp=5), 368: dict(E=(.80, .34, .10), ramp=4), 377: dict(E=(.78, .36, -.08), ramp=4), 386: dict(E=(.80, .34, .10), ramp=4), 398: dict(fr=6, E=(.5, .4, -.2))}
    s = seth_(K, [(250, 'medo'), (304, 'susto'), (328, 'confuso'), (346, 'bravo'), (357, dict(o='anel', b='falo', s=(.045, 26), pu=.024)), (396, 'furia')], 260, 409, P, semchapeu=lambda q: True, fala=(357, 396), olhar=[(250, (.45, -.4, 3.0)), (322, (.3, -4., 1.9)), (344, (-.42, -.2, 1.9))], frente=lambda c, s, q: _peruca_C(c, s, q)); return p, s
def _peruca_C(c, s, q):
    """the wig lies crooked on his head after it fell"""
    if q >= TQ + 9: t = q - TQ - 9; p = s.p; peruca(c, None, .05 - (p.vira or 0) * .5, .09 - .10 * math.exp(-t * .3), (p.ang or 0) + 17 + 9 * math.exp(-t * .16) * math.cos(t * .6), q); grito_l(c, s, q, 359, 394, -1)
def C1(Q, q):
    amb(CLARO); p, s = _C1(); P = plano.pose_A; s.desenha(Q, q); sobe_ar(Q, q, lambda q_: 1 - lisa((q_ - 306) / 18.), P, 34)
    if q < TQ + 9: a, an = _peruca_B(q); t = lisa((q - TQ) / 9.) if q >= TQ else 0; b = HS_(q) + [.02, -.05, -.02]; peruca_voa(Q, q, np.array(P(q)[0]) + a * (1 - t) + b * t, an + 17 * t, 1 - lisa((q - 310) / 8.))
    p.desenha(Q, q)
    if 284 <= q < 314: mao_botao(Q, q, np.array(P(q)[0]) + mistura((200, DEDO(0) + [-.13, -.12, -.15], 1), (286, np.array(BOT) + [0, -.07, 0.], 12), (307, DEDO(0) + [-.13, -.12, -.15], 7))(q) + [0, 0, -.02])
    if 302 <= q < 310: b = proj(q, plano.no_h(P(q), BOT))[0]; Q.estrela(float(b[0]), float(b[1]), 220 * (1 - (q - 302) / 8.), '#C8FFD8', 1., q * 8, 8, .05)
# ---------------------------------------------------------------- E1: once more and you are fired
@uma
def _E1():
    s = Ator('sethp', [(391, (.60, 1.05))], {370: dict(r=-52, E=(.70, .42, -.10), D=(.50, .30, -.52), fr=8), 416: dict(E=(.74, .40, .12), ramp=5), 428: dict(E=(.72, .42, -.12), ramp=5), 440: dict(E=(.30, .50, .44), fr=4, ramp=6), 456: dict(E=(.34, .48, .30)), 468: dict(E=(.86, .10, .30), D=(.50, .3, -.5), r=-30, fr=10, ag=.06, ramp=5), 480: dict(E=(.92, .0, .12), ramp=5)}, [(370, 'furia'), (414, 'grita'), (434, 'ordem'), (466, 'grita'), (484, 'furia')], 391, 499, U=.64, sem=5, olhar=[(370, (-.6, 1.0, 1.55))], frente=lambda c, s, q: (grito_l(c, s, q, 414, 432, -1), grito_l(c, s, q, 466, 486, -1)))
    p = Ator('pilo', [(391, (-.62, 1.10))], {370: dict(r=46, E=(-.30, .96), D=(.30, .96)), 436: dict(cab=5), 470: dict(ag=.04, inc=-4, cab=-5, ramp=6), 486: dict(cab=3, inc=0)}, [(370, CALMO), (440, 'duvida'), (468, dict(o='lido', b='linha', s=(-.03, -2)))], 391, 499, U=.63, sem=2, meio=echarpe(), olhar=[(370, (.6, 1.0, 1.6)), (474, (-.1, -3., 1.3))]); return [p, s]
def E1(Q, q): amb(PADT); pinta2(Q, q, _E1())
# ---------------------------------------------------------------- F1: a pinwheel, please
@uma
def _F1():
    g = Ator('gudiya', [(481, (.46, .95))], {460: dict(r=-46, E=(-.40, .8), D=(.40, .8)), 500: dict(E=(.60, .55, .10), ramp=8), 544: dict(E=(.64, .55, .04)), 556: dict(E=(-.44, .3), D=(.5, .2, .4), pula=.10, ramp=5), 564: dict(pula=0, ramp=4)}, [(460, 'sorri'), (498, 'feliz'), (552, ZOMBA)], 481, 578, U=.47, sem=7, tras=marias, olhar=[(460, (-.5, .9, 1.35))], frente=tem_cata('E', .30, lambda q: q < 545, 5.))
    p = Ator('pilo', [(481, (-.58, 1.08))], {460: dict(r=50, E=(-.30, .9), D=(.5, .5, -.2)), 496: dict(fr=20, ag=.16, D=(.66, .50, .0), ramp=9), 530: dict(D=(.72, .52, -.02)), 549: dict(D=(.62, .44, .26), fr=8, ag=.04, ramp=7), 566: dict(D=(.58, .46, .34), cab=5)}, [(460, 'sorri'), (512, 'feliz'), (548, 'uau'), (564, PAZ)], 481, 578, U=.63, sem=2, meio=echarpe(), olhar=[(460, (.45, .9, .95)), (546, (-.05, .5, 1.75))], frente=tem_cata('D', .23, lambda q: q >= 545, 9.)); return [g, p]
def F1(Q, q): amb(PADT); pinta2(Q, q, _F1())
# ---------------------------------------------------------------- G1: he puts it on the nose and says nothing
PW = np.array(plano.no_h(plano.P_G, PHI))
@uma
def _G1():
    p = Ator('pilo', [(560, (-.98, 1.24))], {540: dict(r=44, E=(-.3, .9), D=(.5, .5, .1)), 574: dict(wD=1, fr=6, ramp=10), 622: dict(wD=0, D=(.62, .3, -.3), fr=0, ramp=7), 638: dict(r=14, wD=1, ramp=7), 664: dict(cab=4)}, [(540, 'foco'), (614, 'sorri'), (640, dict(o='lido', b='bico', s=(-.01, 0))), (664, PAZ)], 560, 681, U=.63, sem=2, meio=echarpe(), liD=lambda q: PW + [-.02, -.06, -.34] if q < 630 else np.array([-.93, .86, 1.37]), frente=tem_cata('D', .34, lambda q: q < 612, 3.), olhar=[(540, (-.5, -.4, 1.5)), (566, tuple(PW)), (634, (-.2, -1.5, 1.45))])
    g = Ator('gudiya', [(560, (-.04, .42))], {540: dict(r=10, E=(-.4, .8), D=(.4, .8)), 616: dict(E=(.20, .5, -.1), D=(.20, .5, -.1), pula=.08, ramp=5), 625: dict(pula=0, ramp=4), 642: dict(E=(.55, .25, -.35), D=(.55, .25, -.35), cab=10, r=-40, ramp=7)}, [(540, 'sorri'), (614, 'uau'), (640, 'confuso')], 560, 681, U=.47, sem=7, tras=marias, olhar=[(540, tuple(PW)), (638, (-.9, 1.0, 1.6))])
    s = Ator('sethp', [(560, (-1.25, 5.0))], {540: dict(r=18, E=(.10, .52, -.34), D=(.10, .52, -.28))}, [(540, 'bravo'), (620, 'duvida')], 560, 681, U=.63, sem=5, olhar=[(540, (-.5, 1.4, 1.5))]); return p, g, s
def G1(Q, q): amb(PADT); p, g, s = _G1(); pinta2(Q, q, [s, p, g]); q >= 620 and sobe_ar(Q, q, lambda q_: .0, plano.parado(plano.P_G))
# ---------------------------------------------------------------- H1: the padlock
def _tala_H(q):
    """way of the padlock: in front of his chest, then up to the button"""
    u = lisa((q - 706) / 28.); a = np.array([.30, -.52, 1.50]); b = np.array([.0, -.70, 2.00]); return a + (b - a) * u + [.012 * math.sin(q * .5), 0, .012 * math.sin(q * .37)]
@uma
def _H1():
    Z = plano.parado(((0, 0, .05), (0, 0, 0))); f = lambda q: _tala_H(min(q, 740)) + [0, .05, .0 - .03 * (744 < q < 760) * math.sin(q * 1.5)]
    s = seth_({640: dict(wE=1, wD=1), 706: dict(fr=3), 722: dict(fr=3, inc=4, ramp=9), 738: dict(fr=5, ramp=3), 748: dict(fr=4, inc=0), 752: dict(wE=0, wD=0, E=(.5, .4, -.2), D=(.56, .30, .30), ramp=6)}, [(640, 'esperto'), (706, dict(o='lido', b='linha', s=(.0, 8))), (740, ZOMBA)], 663, 776, Z, liE=lambda q: f(q) + [.02 + .12 * lisa((q - 706) / 28.), 0, -.05], liD=lambda q: f(q) + [.10 + .14 * lisa((q - 706) / 28.), 0, -.07], olhar=[(640, (.3, -.9, 1.6)), (700, (.0, -.8, 2.2)), (750, (-.45, -.2, 1.9))])
    p = pil({}, [(640, 'duvida'), (742, 'confuso')], 663, 776, Z, lambda q: LEV_(1), olhar=[(640, (.3, -.8, 1.6)), (712, (.0, -.8, 2.3)), (756, (-.1, -6., 1.8))]); return p, s
def H1(Q, q):
    amb(PADT); p, s = _H1(); p.desenha(Q, q); s.desenha(Q, q)
    if q < 739: no_mundo(Q, q, np.array([0, 0, .05]) + _tala_H(q) + [0, -.05, 0], .19, lambda c: tala2(c, 0, -.1, 1.), 5 * math.sin(q * .3))
    if 739 <= q < 748: b = proj(q, np.array(BOT) + [0, -.15, 0])[0]; Q.estrela(float(b[0]), float(b[1]), 300 * (1 - (q - 739) / 9.), '#FFE9A0', 1., q * 7, 8, .05)
# ---------------------------------------------------------------- I1: key in the pocket, a puff of breath
SOPRO = (908, 936)
@uma
def _I1():
    P = plano.pose_I; s = seth_({740: dict(D=(.52, .30, .42), cab=4), 790: dict(D=(.48, .34, .50)), 806: dict(D=(.34, .50, .10), ramp=7), 818: dict(D=(.06, .46, -.28), ramp=6), 830: dict(D=(.20, .5, -.36), E=(.20, .5, -.36)), 836: dict(fr=-6, cab=-5, ag=.44, ramp=4), 842: dict(ag=.56, ramp=4), 848: dict(ag=.44, ramp=4), 854: dict(ag=.56, ramp=4), 862: dict(ag=.50, fr=2), 900: dict(cab=5)}, [(740, 'esperto'), (832, ZOMBA), (868, 'orgulho'), (914, 'duvida')], 758, 954, P, olhar=[(740, (.75, -.6, 2.1)), (812, (.45, -.6, 1.5)), (832, (-.3, -3., 1.9)), (900, (-.8, -.6, 1.6))], frente=tem_chaabi('D', lambda q: q < 817, .34))
    p = pil({850: dict(cab=0), 892: dict(inc=-15, fr=12, ramp=10), 940: dict(inc=-4, fr=4, ramp=10)}, [(740, 'calmo'), (864, CALMO), (878, 'feliz'), (900, dict(o='fecho', b='bico', s=(-.02, -4))), (938, PAZ)], 758, 954, P, lambda q: LEV_(1), olhar=[(740, (-.1, -6., 1.7)), (880, tuple(np.array(PHI) + [0, -.1, .1]))]); return p, s
def I1(Q, q):
    amb(CLARO); p, s = _I1(); s.desenha(Q, q); p.desenha(Q, q); P = np.array(plano.pose_I(q)[0])
    if SOPRO[0] <= q < SOPRO[1]:
        a = np.array(PIL) + [-.16, -.36, 1.30]; b = np.array(PHI) + [.02, -.12, .02]; L = []
        for j in range(9): u = ((q - SOPRO[0]) * .06 + j / 9.) % 1.; w = P + a + (b - a) * u + [.0, 0, .05 * math.sin(j * 2.3 + u * 5) * u]; x, z, f = proj(q, w); L.append((x, f / z * (.020 + .050 * u), (1 - u) * .9 * min(1, u * 6)))
        Q.pinta(lambda c: [(c.drawPath(el(float(x[0]), float(x[1]), k, k), F('#FFFFFF', al))) for x, k, al in L])
# ---------------------------------------------------------------- K1: the engine coughs and dies
@uma
def _K1():
    P = plano.pose_K; f = lambda p: (lambda q: tuple(plano.no_h(P(q), p))); k = dict(pes='sentado', Lp=1.12, sombra=0, anda=False)
    return [Ator('pilo', f(PIL), {900: dict(r=90, ag=.52, E=(.2, .5, -.3), D=(.2, .5, -.3))}, [(900, CALMO)], 936, 1081, U=.62, sem=2, **k), Ator('sethp', f(SET), {900: dict(r=90, ag=.52, E=(.2, .5, -.3), D=(.2, .5, -.3)), 1000: dict(E=(.5, .2, .4), D=(.5, .2, .4), r=60), 1040: dict(E=(.66, .1, .7), D=(.66, .1, .7), r=30)}, [(900, 'orgulho'), (998, 'confuso'), (1022, 'susto'), (1042, GRITO)], 936, 1081, U=.63, sem=5, **k)]
def K1(Q, q):
    amb(CLARO); pinta2(Q, q, _K1()); esc = lambda k: plano.no_h(plano.pose_K(k), (.42, 2.05, 2.36))
    for i, a in enumerate(plano.TOSSE): poeira(Q, q, esc(a), .85 + .22 * i, a, 11, vida=40, cor=('#4A4456', '#6E667C', '#9A92A8'), vz=1.0, seed=i * 5 + 2, alfa=.92)
    poeira(Q, q, esc, .55, plano.TP, 1, cont=(plano.TP, 1081), vida=34, cor=('#4A4456', '#6E667C', '#8A8298'), vz=1.1, seed=9, alfa=.8)
# ---------------------------------------------------------------- M1: where is the key?! And the lever goes down
TV = 1196                                   # wig and key leave
@uma
def _M1():
    P = plano.pose_M; K = {1050: dict(E=(.2, .5, -.3), D=(.2, .5, -.3))}
    for i, a in enumerate(range(1064, 1118, 7)): K[a] = dict(E=(.10 + .22 * (i % 2), .50, -.20 - .30 * (i % 2)), D=(.34 - .22 * (i % 2), .50, -.50 + .30 * (i % 2)), cab=5 * (-1) ** i, ramp=4)
    K.update({1120: dict(E=(.34, .5, -.6), D=(.34, .5, -.6), cab=0), 1166: dict(E=(.5, .3, .2), D=(.5, .3, .2), ramp=7), 1180: dict(E=(.66, .12, .66), D=(.68, .12, .66), ag=.40, ramp=4), 1204: dict(E=(.52, .06, .92), D=(.56, .06, .92), cab=-5), 1228: dict(E=(.62, .1, .8), D=(.6, .1, .8), cab=6)})
    s = seth_(K, [(1050, 'medo'), (1076, dict(o='anel', b='falo', s=(-.05, -14), pu=.022)), (1110, 'medo'), (1160, 'susto'), (1180, GRITO)], 1063, 1254, P, semchapeu=lambda q: q >= TV, fala=(1076, 1109), olhar=[(1050, (.45, -.6, 1.4)), (1092, (-.3, -2.4, 1.9)), (1136, (.0, -.3, 1.4)), (1180, (.3, -3., .6)), (1200, (.55, -.5, 3.1))], treme=.4, frente=lambda c, s, q: suor(c, s, q, 1063, 1190, 1))
    p = pil({1128: dict(fr=6, ramp=6), 1154: dict(fr=14, ramp=5), 1180: dict(fr=6)}, [(1050, 'foco'), (1186, dict(o='lido', b='linha', s=(.01, 8)))], 1063, 1254, P, mistura((900, DEDO(0) + [-.12, -.12, -.20], 1), (1120, lambda q: LEV_(plano.lev_M(q)), 12)), lambda q: lisa((q - 1180) / 20.), olhar=[(1050, (.0, -.9, 2.5)), (1116, (.0, -.4, 1.5)), (1170, (-.1, -5., .9))]); return p, s
def M1(Q, q):
    amb(CLARO); p, s = _M1(); P = np.array(plano.pose_M(q)[0]); s.desenha(Q, q); sobe_ar(Q, q, lambda q_: lisa((q_ - 1180) / 20.), plano.pose_M, 38); p.desenha(Q, q)
    if 1126 <= q < 1246: x, z, f = proj(q, P + LEV_(plano.lev_M(q)) + [0, -.06, -.02]); k = f / z * .075 * lisa((q - 1126) / 5.); Q.pinta(lambda c: (c.drawPath(el(float(x[0]), float(x[1]), k * 1.15, k), F(MAO_)), c.drawPath(el(float(x[0]), float(x[1]), k * 1.15, k), S(k * .24)), [c.drawLine(float(x[0]) + k * a, float(x[1]) - k * .55, float(x[0]) + k * a * 1.1, float(x[1]) + k * .45, S(k * .18)) for a in (-.45, .0, .45)]) if k > 1 else None)
    if q >= TV: t = q - TV; peruca_voa(Q, q, P + HS_(q) + [.05 * t / 10 + .02 * math.sin(t), -.10, .0022 * t * t + .030 * t], t * 5. + 8 * math.sin(t * .8))
    if q >= TV + 4: t = q - TV - 4; no_mundo(Q, q, P + np.array(SET) + [.10 + .006 * t, -.46, .95 + .024 * t + .0006 * t * t], .22, lambda c: chaabi2(c, 0, 0, .9), 20 + 7 * t)
# ---------------------------------------------------------------- O1: eyes shut, and the rotor goes on turning
@uma
def _O1():
    P = plano.pose_O; s = seth_({1216: dict(E=(.62, .1, .8), D=(.6, .1, .8)), 1262: dict(E=(.10, .46, -.06), D=(.10, .46, -.02), ag=.60, fr=10, cab=-8, ramp=8), 1300: dict(cab=-12)}, [(1216, GRITO), (1262, FECHA)], 1236, 1386, P, semchapeu=lambda q: True, olhar=[(1216, (.3, -3., .6)), (1262, None)], treme=.9)
    p = pil({1240: dict(fr=4)}, [(1216, dict(o='lido', b='linha', s=(.01, 8))), (1300, CALMO)], 1236, 1386, P, lambda q: LEV_(0), lambda q: 1., olhar=[(1216, (-.1, -5., .7)), (1316, (-.1, -1.2, 3.6))]); return p, s
def O1(Q, q):
    amb(CLARO); p, s = _O1(); s.desenha(Q, q); p.desenha(Q, q); sobe_ar(Q, q, lambda q_: 1., plano.pose_O, 80, vel=.42)
# ---------------------------------------------------------------- P1: like a flower
@uma
def _P1():
    P = plano.pose_P; f = lambda p: (lambda q: tuple(plano.no_h(P(q), p))); k = dict(pes='sentado', Lp=1.12, sombra=0, anda=False)
    return [Ator('pilo', f(PIL), {1340: dict(r=12, ag=.52, E=(.2, .5, -.3), D=(.2, .5, -.3)), 1448: dict(D=(.24, .5, .0), ramp=8), 1500: dict(r=0)}, [(1340, dict(o='lido', b='linha', s=(.01, 8))), (1522, PAZ)], 1368, 1552, U=.62, sem=2, meio=echarpe(lambda q: 1 - lisa((q - 1452) / 40.)), **k), Ator('sethp', f(SET), {1340: dict(r=12, ag=.60, E=(.10, .46, -.06), D=(.10, .46, -.02), fr=10, cab=-8), 1500: dict(r=0), 1538: dict(fr=0, cab=0, ag=.52)}, [(1340, FECHA), (1536, dict(c='confuso'))], 1368, 1552, U=.63, sem=5, semchapeu=lambda q: True, **k)]
def P1(Q, q):
    amb(PADT); pinta2(Q, q, _P1()); w = lambda s: (lambda k: (plano.pose_P(k)[0][0] + s * 1.6, plano.pose_P(k)[0][1] - .4, .05)); g = ('#8CC052', '#C8E27A', '#FFFFFF')
    for s in (-1, 1): poeira(Q, q, w(s), 1.0, 1480, 2, cont=(1480, 1536), vida=22, cor=g, vz=.7, seed=s + 4, alfa=.6)
    sprite(Q, q, (1.75, 5.9, -.02), 1., lambda c: (c.translate(0, 0), bhains_s(c, q, olho_='meio' if q < 1440 else 'anel')), (-.8, 3.6, -2.4, .4), sombra=.4)
# ---------------------------------------------------------------- R1: air from below, like a pinwheel
@uma
def _R1():
    P = plano.pose_R; s = seth_({1500: dict(E=(.10, .46, -.06), D=(.10, .46, -.02), ag=.60, fr=10, cab=-8)}, [(1500, FECHA)], 1534, 1693, P, semchapeu=lambda q: True, treme=.6); p = pil({}, [(1500, CALMO)], 1534, 1693, P, lambda q: LEV_(0), lambda q: 1., olhar=[(1500, (-.1, -5., 1.2))]); return p, s
def R1(Q, q):
    amb(CLARO); p, s = _R1(); s.desenha(Q, q); p.desenha(Q, q); P = plano.pose_R; sobe_ar(Q, q, lambda q_: .55, P, 30)
    setas_ar(Q, q, P, [(-1.52, -.70), (-.72, -.95)], .55, 2.3, 1566, 1626, .024, .080, passo=.72); setas_ar(Q, q, P, [(-1.12, -.80)], .50, 1.22, 1566, 1626, .024, .080, passo=.72)
    setas_ar(Q, q, P, [(-2.75, .2), (-1.75, -.6), (1.75, -.6), (2.75, .2)], -1.2, 4.6, 1612, 1694, .060, .22, passo=1.45)
# ---------------------------------------------------------------- S1: he was practising every day
@uma
def _S1():
    G = lambda q: np.array([-.74, 1.98, 1.20 + .045 * math.sin(q * .8) * (1733 < q < 1752)])
    p = Ator('pilo', [(1675, (-1.20, 1.55))], {1650: dict(r=40, E=(-.3, .9), D=(.5, .3, -.3)), 1712: dict(wD=1, r=52, ramp=12), 1758: dict(wD=0, D=(.70, .34, .0), r=24, ramp=9), 1776: dict(cab=5)}, [(1650, CALMO), (1716, 'foco'), (1756, PAZ)], 1675, 1802, U=.63, sem=2, meio=echarpe(), liD=G, olhar=[(1650, (.6, 1.2, 1.55)), (1712, (-.45, 1.25, 1.25)), (1758, (.6, 1.2, 1.55))], frente=lambda c, s, q: c.drawLine(mao_de(s)[0], mao_de(s)[1], mao_de(s)[0] + .10, mao_de(s)[1] - .16, S(.06, '#3A4A8A')))
    s = Ator('sethp', [(1675, (.52, 1.30))], {1650: dict(r=-28, E=(-.5, .5), D=(.5, .5)), 1690: dict(E=(.62, .2, -.2), D=(.62, .2, -.2), ramp=8), 1726: dict(r=-64, fr=14, ramp=10), 1748: dict(E=(.44, .2, .60), D=(.44, .2, .60), ag=.06, ramp=6), 1778: dict(r=-20, fr=0)}, [(1650, 'confuso'), (1732, 'susto'), (1750, 'uau'), (1776, 'medo')], 1675, 1802, U=.64, sem=5, semchapeu=lambda q: True, olhar=[(1650, (-1.1, 1.5, 1.55)), (1724, (-.5, 2.02, 1.35)), (1780, (-1.1, 1.5, 1.55))]); return [p, s]
def S1(Q, q): amb(PADT); pinta2(Q, q, _S1())
# ---------------------------------------------------------------- T1: every single pinwheel
@uma
def _T1():
    s = Ator('sethp', [(1784, (.60, 1.15))], {1760: dict(r=-4, E=(.84, .22, -.44), D=(.84, .22, -.44)), 1820: dict(cab=6, ag=.05), 1846: dict(cab=-6, ag=-.03), 1872: dict(cab=5, ag=.05)}, [(1760, 'feliz'), (1850, ZOMBA)], 1784, 1906, U=.64, sem=5, olhar=[(1760, (-.3, -3., 1.9)), (1846, (.1, -3., 1.7))], frente=junta(buque('E', 6, .205, inc=-14), buque('D', 8, .215, inc=24)))
    g = Ator('gudiya', [(1784, (-.66, .95))], {1760: dict(r=26, E=(.34, .5, -.42), D=(.3, .5, -.3)), 1850: dict(E=(.62, .2, .1), D=(.5, .2, .4), pula=.12, ramp=5), 1859: dict(pula=0, ramp=4), 1868: dict(pula=.12, ramp=5), 1877: dict(pula=0, ramp=4)}, [(1760, 'uau'), (1848, ZOMBA)], 1784, 1906, U=.47, sem=7, tras=marias, frente=mao_notas('E', .8), olhar=[(1760, (.5, 1., 1.6))])
    p = Ator('pilo', [(1784, (-1.28, 2.55))], {1760: dict(r=26, E=(.10, .52, -.34), D=(.10, .52, -.28)), 1850: dict(cab=6)}, [(1760, CALMO), (1840, 'feliz')], 1784, 1906, U=.63, sem=2, meio=echarpe(), olhar=[(1760, (.5, 1., 1.6))]); return [s, g, p]
def T1(Q, q): amb(TARDE); pinta2(Q, q, _T1())
