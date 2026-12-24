# cena2d.py : one function per scene
from lixeira2d import *
NQ = plano.NQ; HP = plano.HP
def junta(*L_): return lambda c, s, q: [f(c, s, q) for f in L_ if f]
def turi(K, caras, q0, q1, p=HP, U=.60, **k): return Ator('turi', [(q0, p)] if not isinstance(p, list) else p, K, caras, q0, q1, U=U, sem=2, **k)
def drag(K, caras, q0, q1, p, U=.62, juba=1., cap=False, extra_f=None, **k): return Ator('drag', [(q0, p)] if not isinstance(p, list) else p, K, caras, q0, q1, U=U, sem=5, tras=capuz_t(juba, not cap), frente=junta(capa_c if cap else None, capuz_f, extra_f), box=(-2.2, 2.2, -4.6, 2.1), **k)
def pira(K, caras, q0, q1, p, U=.60, fr=None, gan=None, **k): return Ator('pira', [(q0, p)] if not isinstance(p, list) else p, K, caras, q0, q1, U=U, sem=7, frente=junta(pirata_f(), fr, gan or gancho()), **k)
def prin(K, caras, q0, q1, p, U=.56, **k): return Ator('prin', [(q0, p)] if not isinstance(p, list) else p, K, caras, q0, q1, U=U, sem=3, frente=oculos_p, **k)
def astro(K, caras, q0, q1, p, U=.56, **k): return Ator('astr', [(q0, p)] if not isinstance(p, list) else p, K, caras, q0, q1, U=U, sem=3, frente=bolha_a, **k)
def gente(Q, q, L_): pinta(Q, q, L_)
# ---------------------------------------------------------------- A1, R1 end
OLHA_C = lambda q: tuple(plano.chave_A(max(min(q if q < 800 else q - NQ, 56), -14))[0])
def KA(o): return {o - 30: dict(E=(-.62, .36, -.12), D=(.50, .36), r=-34, fr=4, inc=-3), o + 20: dict(E=(-.74, .30, .02), fr=9, ag=.05), o + 58: dict(E=(-.50, .34, .10), fr=2, inc=4, ag=.0, ramp=4)}
@uma
def _povo(): return [Ator('tia', [(-30, (2.1, 8.5)), (120, (1.2, 12.5), 'lin')], {-30: dict(E=(-.42, .8), D=(.42, .8))}, [(-30, 'feliz')], -30, 220, U=.60, sem=3), Ator('amigo', [(-30, (1.5, 8.2)), (120, (.6, 12.2), 'lin')], {-30: dict(E=(-.5, -.2), D=(.42, .6))}, [(-30, 'feliz')], -30, 220, U=.46, sem=5), Ator('corr', [(-30, (-2.0, 13.)), (220, (-1.6, 7.6), 'lin')], {-30: dict(E=(-.42, .8), D=(.5, .2))}, [(-30, 'sorri')], -30, 220, U=.60, sem=9)]
@uma
def _A1(): return turi(KA(0), [(-30, 'susto'), (30, 'medo'), (58, 'susto')], -30, 92, treme=.4, frente=mao_copo('D', .80), olhar=[(-30, OLHA_C), (60, tuple(plano.BOC_))])
def voa(Q, q, k): P, a, v = plano.chave_A(k); v and chaves_m(Q, q, P, .60 if k < 44 else .60 - .02 * (k - 44), a - 160 + 60 * math.sin(k * .09), frente=.8 if k < 53 else .25)
def A1(Q, q): gente(Q, q, _povo()); gente(Q, q, [_A1()]); voa(Q, q, q); grito_t(Q, q, tuple(plano.BOC_ + [.1, -.3, .75]), 57, 80, 'GULP!', 170)
# ---------------------------------------------------------------- B1
@uma
def _B1(): return turi({71: dict(E=(-.44, .6), D=(.60, .10, -.12), r=-6, cab=0), 90: dict(D=(.70, .26, -.02), cab=8), 104: dict(cab=10, inc=-2)}, [(71, 'susto'), (88, 'confuso'), (104, dict(o='meio', b='linha', s=(.0, -12)))], 71, 123, U=.60, frente=mao_copo('D', .92, lambda q: 4), olhar=[(71, None), (86, (1.0, .55, 1.32)), (112, (.6, -2., 1.4))])
def B1(Q, q): gente(Q, q, _povo()); gente(Q, q, [_B1()])
# ---------------------------------------------------------------- C1: from inside the bin
@uma
def _C1(): return turi({105: dict(E=(-.52, .30, -.10), D=(.52, .30, -.10), r=0, ag=.10), 122: dict(fr=16, ag=.20, inc=-4), 138: dict(inc=6), 150: dict(inc=-3, fr=20)}, [(105, 'susto'), (124, 'duvida'), (140, 'confuso'), (152, 'susto')], 105, 172, [(105, (.0, 1.35)), (128, (.0, .70))], .60, olhar=[(105, (0, -1.1, .9)), (130, (-.5, -1., .5)), (142, (.5, -1., .5)), (152, (0, -1.4, 1.0))])
def C1(Q, q): gente(Q, q, [_C1()]); titulo(Q, q, 148, 163, 'EMPTY?!', xy=(540, 330), t=190)
# ---------------------------------------------------------------- C2: the janitor has it
@uma
def _C2():
    a = turi({154: dict(E=(-.42, .5), D=(.48, .40), r=30), 176: dict(E=(-.40, .3), D=(.62, -.40), r=120, ramp=6), 190: dict(D=(.66, -.30))}, [(154, 'confuso'), (174, 'susto')], 154, 215, (-.12, .80), .60, frente=mao_copo('D', .72, lambda q: 0, lambda q: q < 175), olhar=[(154, None), (172, lambda q: (1.5, 3.4, 1.5))])
    z = Ator('zel', [(140, (1.30, 1.7)), (225, (1.75, 5.2), 'lin')], {140: dict(E=(-.42, .7), D=(.40, -.02, .12), r=180)}, [(140, 'neutro')], 140, 225, U=.62, sem=4, frente=mao_saco('D', 1.0, True)); return a, z
def C2(Q, q): gente(Q, q, _povo()[:1]); gente(Q, q, _C2()); circulo(Q, q, (1.30 + .45 * (q - 140) / 85. - .24, 1.7 + 3.5 * (q - 140) / 85. - .1, .98), .55, 184, 206)
# ---------------------------------------------------------------- D1: into the wall
@uma
def _D1():
    z = Ator('zel', lambda q: (*plano.zel_D(q), 0.), {190: dict(E=(-.42, .7), D=(.40, -.02, .12), r=180)}, [(190, 'neutro')], 190, 300, U=.62, sem=4, frente=mao_saco('D', 1.0, True))
    a = turi({250: dict(E=(-.42, .6), D=(.42, .6), r=150), 274: dict(E=(-.55, -.38), D=(.55, -.38), r=165, inc=-4, ramp=4), 284: dict(r=40, E=(-.62, .2), D=(.62, .2), ramp=7)}, [(250, 'duvida'), (272, 'susto'), (285, 'confuso')], 250, 300, [(240, (2.0, .9)), (266, (.72, 1.35))], .60, olhar=[(250, (0, 4., 1.3)), (285, None)]); return z, a
def D1(Q, q): z, a = _D1(); z.desenha(Q, q); a.desenha(Q, q); titulo(Q, q, 275, 292, 'GONE', xy=(540, 330), t=240); poeira(Q, q, (0, 3.8, .2), .5, 273, 8, vida=22, cor=('#D8C0A8', '#F0E0CC', '#FFFFFF'))
# ---------------------------------------------------------------- E1: it's a door
@uma
def _E1(): return turi({282: dict(E=(-.24, .52, -.16), D=(.24, .52, -.16), r=180, fr=10), 304: dict(fr=16, ag=.08, ramp=5), 316: dict(fr=4, E=(-.55, .25, -.3), D=(.55, .25, -.3)), 336: dict(cab=6)}, [(282, 'foco'), (312, 'susto'), (334, 'uau')], 282, 356, [(300, (.0, 3.42)), (330, (.0, 4.35))], .60, olhar=[(282, None), (318, (0, 7.5, 1.3))])
def E1(Q, q): gente(Q, q, [_E1()]); cone = lisa((q - 303) / 14.); titulo(Q, q, 336, 348, '?!', xy=(540, 330), t=260)
# ---------------------------------------------------------------- F1, F2
@uma
def _F1(): return turi({338: dict(E=(-.62, .30, -.18), D=(.62, .30, -.18), r=0), 370: dict(cab=5)}, [(338, 'duvida'), (366, 'susto')], 338, 394, U=.58, p=[(338, (0, 4.6, 0))], base=None) if 0 else Ator('turi', lambda q: plano.escada_F(q), {338: dict(E=(-.62, .30, -.18), D=(.62, .30, -.18), r=0), 370: dict(cab=5)}, [(338, 'duvida'), (366, 'uau')], 338, 394, U=.58, sem=2, olhar=[(338, (0, -1.5, .6)), (366, (0, -4, 1.5))])
def F1(Q, q): gente(Q, q, [_F1()])
@uma
def _F2():
    a = turi({376: dict(E=(-.42, .6), D=(.42, .6), r=150), 392: dict(E=(-.58, -.30), D=(.58, -.30), r=165, ramp=6), 420: dict(cab=-6), 440: dict(E=(-.44, .5), D=(.44, .5), r=120)}, [(376, 'susto'), (420, 'uau')], 376, 459, (-.85, .95), .60, olhar=[(376, (0, 9, 1.6)), (434, (2., 5, 1.4))]); T = [a]
    L_ = (('prin', (2.7, 4.4), (-1.6, 5.6), .60), ('cowb', (-1.9, 4.6), (-1.6, 9.0), .60), ('zel', (-.9, 13.), (-1.2, 9.), .60), ('halt', (.6, 7.), (.5, 11.), .66), ('menina', (2.3, 6.5), (2.2, 9.5), .50), ('reiz', (-.4, 12), (-.5, 7.5), .62), ('barb', (2.4, 9.5), (2.3, 6.4), .60))
    for i, (n_, p, r, U) in enumerate(L_): T.append(Ator(n_, [(366, p), (470, r, 'lin')], {366: dict(E=(-.42, .7), D=(.42, .7))}, [(366, ('sorri', 'feliz', 'neutro', 'orgulho')[i % 4])], 366, 470, U=U, sem=i * 5 + 3, frente=bolha_a if n_ == 'astr' else None, apaga=.12))
    T.append(drag({366: dict(E=(-.42, .7), D=(.62, -.3), r=0), 404: dict(D=(.70, -.5)), 412: dict(D=(.62, -.3)), 420: dict(D=(.70, -.5)), 430: dict(D=(.44, .6))}, [(366, 'feliz')], 366, 470, [(366, (1.5, 7.0)), (470, (1.15, 3.0), 'lin')])); return T
def F2(Q, q): gente(Q, q, _F2()); titulo(Q, q, 398, 426, 'A STREET?!', xy=(540, 330), t=170)
# ---------------------------------------------------------------- G1: the princess
def assento(pose, k, dz=-.36, dx=0., dy=0.): return lru_cache(None)(lambda q: tuple(plano.no_cart(pose(q), np.array(k) + [dx, dy, dz])))
FR, TR_ = CART['frente'], CART['tras']
SENT = dict(pes='sentado', Lp=1.02, sombra=0, anda=False)
@uma
def _G1():
    a = turi({441: dict(E=(-.5, .3), D=(.5, .3), r=-40), 466: dict(E=(-.70, -.2), D=(.70, -.2), pula=.22, ramp=4), 474: dict(pula=0, ag=.05, inc=6)}, [(441, 'uau'), (464, 'susto')], 441, 499, [(441, (.75, .75)), (464, (.75, .75)), (474, (1.10, 1.55), 'freio')], .60, olhar=[(441, lambda q: (plano.cart_G(q)[0][0] + .4, .3, 1.4))])
    p = astro({441: dict(E=(-.20, .55, -.42), D=(.20, .55, -.42), r=62, ag=.40), 470: dict(E=(-.60, .2, .40), ramp=6), 477: dict(E=(-.70, .2, .55)), 484: dict(E=(-.60, .2, .40)), 491: dict(E=(-.70, .2, .55))}, [(441, 'orgulho'), (468, 'feliz')], 441, 499, (0, 0, 0), .54, base=assento(plano.cart_G, FR[0]), **SENT); return a, p
def G1(Q, q): a, p = _G1(); a.desenha(Q, q); p.desenha(Q, q); [poeira(Q, q, lambda k: (plano.cart_G(k)[0][0] - 1.4, .4, .15), .35, 441, 1, cont=(441, 499), vida=16, cor=('#B8B4C4', '#D8D4E0', '#FFFFFF'), alfa=.5)]
# ---------------------------------------------------------------- G2, H1: the dragon's haircut
CAD = (.05, .56, .30)
def _drg(K, caras, q0, q1, juba, **k): return drag(K, caras, q0, q1, (0, 0, 0), .60, juba, True, base=lambda q: CAD, pes='sentado', Lp=1.02, sombra=0, anda=False, **k)
@uma
def _G2():
    d = _drg({481: dict(E=(-.5, .7), D=(.5, .7), r=-6, ag=.40), 505: dict(cab=5), 520: dict(cab=-3)}, [(481, 'orgulho'), (512, 'feliz')], 481, 538, lambda q: 1 - .5 * lisa((q - 490) / 45.))
    b = Ator('barb', [(481, (.86, .92))], {481: dict(E=(-.62, .22, .22), D=(-.10, .50, .05), r=-34), 498: dict(E=(-.66, .24, .36), cab=-5), 512: dict(E=(-.60, .24, .26)), 524: dict(E=(-.68, .24, .38))}, [(481, 'foco'), (508, 'esperto')], 481, 538, U=.62, sem=4, frente=tesoura('E', 481, -38, 1.)); return b, d
def G2(Q, q): b, d = _G2(); b.desenha(Q, q); d.desenha(Q, q); tufos_q(Q, q, (.12, .35, 1.75), 474, 538, 4)
@uma
def _H1():
    d = _drg({581: dict(E=(-.5, .7), D=(.5, .7), r=-14, ag=.40), 590: dict(D=(.56, .34, .25), ramp=5), 600: dict(D=(.52, .30, .55), ramp=4), 606: dict(D=(.52, .30, .40)), 612: dict(D=(.52, .30, .58))}, [(581, 'neutro'), (592, dict(c='fala', o='lido')), (629, 'esperto')], 581, 638, .5, fala=(592, 629), extra_f=dedo, zz=0) if 0 else _drg({581: dict(E=(-.5, .7), D=(.5, .7), r=-14, ag=.40), 592: dict(cab=-6), 606: dict(cab=5)}, [(581, 'neutro'), (587, dict(c='fala', o='lido')), (623, 'esperto')], 581, 638, .5, fala=(587, 623))
    t = turi({581: dict(E=(-.42, .5), D=(.62, .1), r=62), 604: dict(cab=-4), 616: dict(E=(-.50, .1), D=(.50, .0), r=50)}, [(581, 'fala'), (596, 'confuso'), (616, 'duvida')], 581, 638, (-.72, .30), .60, olhar=[(581, (.1, .5, 1.5)), (612, (.1, .5, 1.5))])
    b = Ator('barb', [(581, (.98, 1.15))], {581: dict(E=(-.42, .7), D=(.62, .2, .30), r=-30)}, [(581, 'neutro'), (612, 'esperto')], 581, 638, U=.62, sem=4, frente=tesoura('D', 581, 10, 1.), olhar=[(581, (-.7, .3, 1.6))]); return b, d, t
def H1(Q, q): b, d, t = _H1(); b.desenha(Q, q); d.desenha(Q, q); t.desenha(Q, q)
# ---------------------------------------------------------------- G3: soup with a hook
def na_mesa(Q, q, P, U, fn, box=(-1, 1, -1, 1)): return sprite(Q, q, P, U, fn, box, sombra=0)
@uma
def _G3():
    K = {520: dict(E=(-.30, .48, -.42), D=(.26, .62, -.50), r=0, ag=.38, fr=6)}
    for a in (538, 566): K[a] = dict(D=(.30, .58, -.10), fr=4, ramp=7); K[a + 9] = dict(D=(.24, .52, .14), cab=-6, fr=0, ramp=6); K[a + 18] = dict(D=(.26, .62, -.50), cab=0, fr=6, ramp=6)
    p = pira(K, [(520, 'foco'), (546, 'uau'), (554, 'foco'), (574, 'feliz')], 520, 599, (0, 0, 0), .60, base=lambda q: (0., .84, .16), pes='sentado', Lp=1.02, sombra=0, anda=False, gan=gancho('D', macarrao=lambda q: .42 * lisa((q - 538) / 6.) * (1 - lisa((q - 552) / 4.)) + .42 * lisa((q - 566) / 6.) * (1 - lisa((q - 580) / 4.))), olhar=[(520, (.05, -1.2, 1.05)), (546, None), (554, (.05, -1.2, 1.05)), (574, (.4, -2, 1.4))])
    a = Ator('reiz', [(520, (0, 0, 0))], {520: dict(E=(-.3, .4, -.4), D=(.3, .4, -.4), r=20, ag=.38)}, [(520, 'sorri')], 520, 599, U=.58, sem=1, base=lambda q: (1.35, 1.55, .16), pes='sentado', Lp=1.02, sombra=0, anda=False); return a, p
def G3(Q, q): a, p = _G3(); a.desenha(Q, q); p.desenha(Q, q); na_mesa(Q, q, (-.04, .22, .93), .42, lambda c: tigela(c, 0, 0, 1.15, q)); respingo_s(Q, q, (.10, .1, .95), (538, 566))
def respingo_s(Q, q, P, qs):
    for a in qs: espirro(Q, q, P, a, .16, 7, a, 14) if 0 <= q - a < 20 else None
# ---------------------------------------------------------------- I1: whoosh
EP = plano.ESC_P
@uma
def _I1():
    z = Ator('zel', [(620, (-.55, 1.35)), (640, (-.40, 1.45))], {620: dict(E=(-.42, .7), D=(.42, .20, -.10), r=120), 646: dict(D=(.46, .40, .06), E=(-.1, .5, -.1), r=140), 664: dict(D=(.50, .55, .02), ramp=6), 676: dict(D=(.46, .52, -.02)), 686: dict(D=(.52, .40, -.05), r=130, ramp=4), 700: dict(E=(-.42, .7), D=(.42, .7), r=60)}, [(620, 'neutro'), (690, 'orgulho')], 620, 728, U=.62, sem=4, frente=mao_saco('D', .92, True, lambda q: q < 666))
    a = turi({620: dict(E=(-.5, .2), D=(.7, -.1), r=70), 660: dict(E=(-.66, .1, .1), D=(.80, .30, .1), ag=.1, ramp=4), 690: dict(E=(-.60, -.42), D=(.60, -.42), inc=-6, ramp=4), 704: dict(r=100, D=(.75, .2, .5))}, [(620, 'susto'), (655, 'grita'), (694, 'medo')], 620, 728, [(620, (-2.6, .35)), (662, (-1.12, .55), 'lin'), (672, (-.98, .60))], .60, olhar=[(620, (0, 2, 1.4)), (698, lambda q: (plano.bojo_I(q)[0], 1.9, plano.bojo_I(q)[2]))]); return z, a
def I1(Q, q):
    z, a = _I1(); z.desenha(Q, q)
    if 666 <= q < 682: u = (q - 666) / 15.; P = np.array([-.10, 1.75, 1.42]) + (np.array([EP[0], 2.15, EP[2] + .10]) - np.array([-.10, 1.75, 1.42])) * lisa(u) + [0, 0, .25 * u * (1 - u)]; sprite(Q, q, P, .57 * (1 - .38 * u), lambda c: saco2(c, 0, -.4, .92, 30 * u, True, q), (-1.2, 1.2, -1.2, 1.4), sombra=0, frente=.35, alfa=1.) if q < 680 else None
    a.desenha(Q, q); grito_t(Q, q, (.45, 1.8, 2.45), 698, 718, 'WHOOSH!', 150); x, y, z_, h = plano.bojo_I(q); q >= 696 and h and linhas_h(Q, q, x, 1.7, z_)
def linhas_h(Q, q, x, y, z):
    r = random.Random(q // 2); L_ = []
    for j in range(7): b = z + r.uniform(-.5, .5); a = x - r.uniform(.5, 1.); p, zz_, f = proj(q, (a, y, b)); p2, _, _ = proj(q, (a - r.uniform(.4, 1.1), y, b)); L_.append((p, p2, f / zz_ * .012))
    Q.pinta(lambda c: [c.drawLine(float(a[0]), float(a[1]), float(b[0]), float(b[1]), S(w, '#FFFFFF', .7)) for a, b, w in L_])
# ---------------------------------------------------------------- J1, J2
def J1(Q, q):
    o = (.05 * math.sin(q * .33), 1.02, -.12 + .05 * math.sin(q * .41)); chaves_m(Q, q, (o[0] + .08, o[1] - .40, o[2] + .13 + .02 * math.sin(q * .8)), .20, 24 + 14 * math.sin(q * .55), frente=.5); titulo(Q, q, 749, 778, '60 MPH', xy=(540, 330), t=230)
def J2(Q, q): grito_t(Q, q, (0, -1.4, 2.1), 818, 832, 'CRUNCH!', 145, '#FF6A5A'); poeira(Q, q, (0, -1.3, .5), 1.6, 818, 14, vida=26, cor=('#8A8294', '#B8B0C0', '#E0DAE6'))
# ---------------------------------------------------------------- K1, K2: the golf cart
def pulo(a, pose, k, q0, q1, h=.9, dz=-.36):
    b = assento(pose, k, dz); a = np.array(a, float)
    def f(q):
        if q <= q0: return tuple(a)
        if q >= q1: return b(q)
        t = (q - q0) / (q1 - q0); return tuple(a + (np.array(b(q)) - a) * t + [0, 0, 4 * h * t * (1 - t)])
    return lru_cache(None)(f)
def colo_t(c, s, q): x, y = mao_de(s, 'E'); tigela(c, x + .16, y - .06, .62, q)
@uma
def _K1():
    P = plano.cart_K1; s = dict(pes='sentado', Lp=1.02, sombra=0, anda=False); h = lambda q0, q1: {q0 - 3: dict(ag=.0, ramp=3), q0 + 3: dict(ag=.15, E=(-.62, .1, .5), D=(.62, .1, .5), ramp=4), q1: dict(ag=.42, E=(-.3, .45, -.4), D=(.3, .45, -.4), ramp=4)}
    p = astro({822: dict(E=(-.20, .55, -.42), D=(.20, .55, -.42), r=30, ag=.40), 868: dict(r=70, fr=6)}, [(822, 'orgulho'), (864, 'esperto')], 822, 886, (0, 0, 0), .54, base=assento(P, (-.02, -.30, .64)), **s)
    a = turi({822: dict(E=(-.5, .2), D=(.6, -.2), r=40), **h(835, 846)}, [(822, 'medo'), (846, 'foco')], 822, 886, (0, 0, 0), .56, base=pulo((1.75, .1, .05), P, (.42, .28, .70), 835, 846, .35), **s)
    d = drag({822: dict(E=(-.5, .4), D=(.5, .4), r=30), **h(842, 853)}, [(822, 'uau'), (853, 'feliz')], 822, 886, (0, 0, 0), .56, .5, True, base=pulo((-2.1, .1, .05), P, (-1.02, -.30, .64), 842, 853, .35), **s)
    r = pira({822: dict(E=(-.34, .46, -.30), D=(.5, .2), r=20), 849: dict(ramp=3, ag=.1), 860: dict(ag=.42, ramp=4)}, [(822, 'foco'), (849, 'susto'), (860, 'orgulho')], 822, 886, (0, 0, 0), .56, fr=colo_t, base=pulo((-2.0, .9, .05), P, (-.56, .30, .72), 849, 860, .35), **s); return r, a, d, p
def K1(Q, q): [a.desenha(Q, q) for a in _K1()]; [grito_t(Q, q, (x, .2, 2.35), a, a + 12, t, 110) for a, x, t in ((846, .5, 'HOP'), (853, -.7, 'HOP'), (860, -.3, 'HOP'))]
@uma
def _K2():
    P = plano.cart_K2; s = dict(pes='sentado', Lp=1.02, sombra=0, anda=False); S_ = dict(E=(-.3, .45, -.4), D=(.3, .45, -.4), ag=.42)
    p = astro({868: dict(E=(-.20, .55, -.42), D=(.20, .55, -.42), r=62, ag=.40, fr=8)}, [(868, 'esperto')], 868, 914, (0, 0, 0), .54, base=assento(P, (-.02, -.30, .64)), **s); a = turi({868: dict(S_, r=50, fr=10), 888: dict(r=10, fr=0)}, [(868, 'foco'), (886, dict(o='meio', b='linha', s=(.0, -12)))], 868, 914, (0, 0, 0), .56, base=assento(P, (.42, .28, .70)), **s)
    d = drag(dict([(868, dict(S_, r=40))]), [(868, 'neutro'), (890, 'duvida')], 868, 914, (0, 0, 0), .56, .5, True, base=assento(P, (-1.02, -.30, .64)), **s); r = pira({868: dict(E=(-.34, .46, -.30), D=(.3, .5, -.2), r=20, ag=.42)}, [(868, 'foco')], 868, 914, (0, 0, 0), .56, fr=colo_t, base=assento(P, (-.56, .30, .72)), **s)
    v = Ator('senh', [(860, (-2.3, -.75)), (916, (2.0, -.75), 'lin')], {860: dict(E=(-.42, .7), D=(.50, .5))}, [(860, 'orgulho')], 860, 916, U=.40, sem=8); return r, a, d, p, v
def K2(Q, q): [a.desenha(Q, q) for a in _K2()]; titulo(Q, q, 892, 906, '12 MPH', xy=(540, 330), t=230)
# ---------------------------------------------------------------- L1, L2, L3: the crusher
def L1(Q, q):
    P, r = plano.saco_L(q); chaves_m(Q, q, (P[0] + .22, P[1] - .50, P[2] + .30), .26, 20 * math.sin(q * .4), frente=.4) if q >= 906 else None; poeira(Q, q, (.05, -.6, .7), .7, 921, 9, vida=22, cor=('#8A8294', '#B8B0C0', '#E0DAE6')); grito_t(Q, q, (.2, -.8, 1.9), 921, 936, 'THUD!', 160)
@uma
def _L2(): return turi({927: dict(E=(-.72, -.3, .5), D=(.60, -.42), r=-60, inc=-6), 944: dict(E=(-.78, .3, .45), inc=-10), 960: dict(E=(-.78, .3, .2))}, [(927, 'susto'), (942, 'grita')], 927, 983, (.80, -.72), .56, treme=1.)
def L2(Q, q): _L2().desenha(Q, q); chaves_m(Q, q, (.02, -1.12, .92), .26, 14 * math.sin(q * .3), frente=.5); linhas_v(Q, q, (-1.2, 1.2), -.9, plano.desce_L2(q) - .9, plano.desce_L2(q), 7, 3, .3, '#FFFFFF', .5, -1)
YB = -1.42
@uma
def _L3():
    t = turi({965: dict(E=(-.36, -.20, .10), D=(.36, -.20, .10), r=70, ag=.08), 1000: dict(cab=-5), 1016: dict(E=(-.44, .3), D=(.62, .30, .0), ag=0, r=60), 1034: dict(D=(.70, .35, .30), E=(-.5, .3, .4), ramp=5), 1042: dict(pula=.18, ag=-.05, ramp=4), 1049: dict(pula=0, ag=.10, ramp=4), 1056: dict(pula=.14, ramp=4)}, [(965, dict(o='fecho', b='grade', s=(.02, -18))), (996, 'confuso'), (1008, 'susto'), (1022, 'uau'), (1038, 'feliz'), (1066, 'uau')], 965, 1094, (-1.02, -1.75), .58, treme=.2, olhar=[(965, None), (998, (.05, YB, 1.5))])
    d = drag({965: dict(E=(-.30, -.10, .16), D=(.30, -.10, .16), r=-60, ag=.05), 1002: dict(E=(-.44, .4), D=(.44, .4)), 1036: dict(E=(-.62, -.3), D=(.62, -.3)), 1046: dict(pula=.16, ramp=4), 1053: dict(pula=0, ramp=4)}, [(965, 'medo'), (1002, 'confuso'), (1024, 'uau'), (1038, 'feliz')], 965, 1094, (1.05, -1.70), .60, .5, olhar=[(965, None), (1000, (.05, YB, 1.5))])
    p = Ator('pira', [(965, (0, 0, 0))], {965: dict(E=(-.40, .40, -.10), D=(.24, .10, 1.20), r=0), 1030: dict(cab=6), 1044: dict(D=(.34, .16, .95), cab=-4)}, [(965, 'orgulho'), (1036, 'feliz'), (1061, dict(c='fala', o='lido')), (1084, 'feliz')], 965, 1094, U=.60, sem=7, sombra=0, fala=(1062, 1084), anda=False, base=lambda q: (.05, YB + .24, -1.05 + 1.0 * quica(q - 1027, .30, .30, .14) if q >= 1027 else -1.42), frente=junta(pirata_f(), lambda c, s, q: (c.save(), c.rotate(s.p.ang or 0), casca_b(c, .10, -.56, .9), c.restore()), gancho('D', chave=lambda q: True))); return p, t, d
def L3(Q, q):
    p, t, d = _L3(); confete(Q, q, 1036, (0, YB + .8, 1.9), 60, (2.2, .6), 1.6)
    if q >= 1027: p.desenha(Q, q)
    if 994 <= q < 1034: u = quica(q - 994, .3, .24, .13); z = .55 + .85 * u - .9 * lisa((q - 1027) / 7.); sprite(Q, q, (.20, YB + .22, z), .60, lambda c: (c.rotate(7 * math.sin(q * .35)), braco_g(c, q)), (-1.2, 1.2, -1.2, 2.6), sombra=0)
    t.desenha(Q, q); d.desenha(Q, q)
    if q >= 1016: pq = proj(q, (.30, YB, 1.72))[0]; [Q.estrela(float(pq[0]) + dx, float(pq[1]) + dy, 90 * abs(math.sin((q + k * 9) * .22)), '#FFFBE0', 1., 20 * k, 4, .04) for k, (dx, dy) in enumerate(((-70, -30), (90, 40), (20, 110)))]
# ---------------------------------------------------------------- T1: a garbage truck in the park
def nariz_m(r, x=.10): return dict(E=(-.42, .5), D=(x, .42, .52), r=r)
@uma
def _T1():
    L_ = lambda q: (plano.lixeiro_T(q)[0][0], plano.lixeiro_T(q)[0][1] - 3., 1.6); T = []
    for i, (n_, x, y, U, e0, e1, a) in enumerate((('tia', -1.30, 1.6, .60, 'feliz', 'triste', 1118), ('guri', -.72, .95, .48, 'feliz', 'confuso', 1124), ('vizinho', 1.55, .75, .60, 'sorri', 'medo', 1130), ('amiga', 2.05, 2.1, .48, 'feliz', 'triste', 1122), ('corr', -2.0, 3.2, .60, 'sorri', 'susto', 1112))):
        f = (lambda c, s, q: sorvete(c, *mao_de(s, 'E'), 1.)) if n_ == 'guri' else None; T.append(Ator(n_, [(1076, (x, y))], {1076: dict(E=(-.42, .3), D=(.42, .6), r=20 - 14 * i), a - 6: dict(cab=5), a: dict(nariz_m((60, 40, -60, -50, 60)[i]), E=(-.42, .3), ramp=5), a + 22: dict(inc=-8 if x < 0 else 8, fr=-6), a + 34: dict(ag=.08)}, [(1076, e0), (a - 6, 'confuso'), (a, e1)], 1076, 1180, U=U, sem=i * 4 + 1, frente=f, olhar=[(1076, None), (a - 6, L_)]))
    return T
def moscas(Q, q, P, n=9):
    r = random.Random(4); L_ = []
    for j in range(n): a, b, w = r.uniform(0, 6), r.uniform(.5, 1.5), r.uniform(.25, .5); p, z, f = proj(q, np.array(P, float) + [1.3 * math.sin(q * w * .5 + a), .4 * math.cos(q * w + a), .6 * math.sin(q * w * .8 + a * 2) * b]); L_.append((p, f / z * .035))
    Q.pinta(lambda c: [(c.drawPath(el(float(p[0]) - k, float(p[1]) - k * .8, k, k * .6), F('#DDEBFF', .8)), c.drawPath(el(float(p[0]) + k, float(p[1]) - k * .8, k, k * .6), F('#DDEBFF', .8)), c.drawPath(el(float(p[0]), float(p[1]), k * .9, k * .7), F('#1A1420'))) for p, k in L_])
def T1(Q, q):
    (x, y, z), _ = plano.lixeiro_T(q); T = _T1(); pinta(Q, q, T); [fedor(Q, q, (x + .5 + dx, y + 1.2, 3.30 + dz), 1078, 1190, 1.5, '#8ACB3E', 2) for dx, dz in ((-.7, 0), (.7, .1))]; moscas(Q, q, (x - .4, y - 1.6, 3.0), 13); poeira(Q, q, lambda k: (plano.lixeiro_T(k)[0][0] + 1.2, plano.lixeiro_T(k)[0][1] - .5, 3.4), .5, 1076, 1, cont=(1076, 1180), vida=26, cor=('#5A5664', '#7A7686', '#9A96A6'), vz=1.2, alfa=.7)
# ---------------------------------------------------------------- Q1, V1: the trash flies
def mini(n_, p, q0, q1, K=None, c='sorri', U=.58, para=None, **k): return Ator(n_, [(q0, p)] if para is None else [(q0, p), (q1, para, 'lin')], K or {q0: dict(E=(-.42, .7), D=(.42, .7), r=0)}, [(q0, c)], q0, q1, U=U, sem=len(n_) + int(abs(p[0]) * 7), sombra=0, **k)
Z1, Z2 = .15, plano.ZT + .02
def _cima(q0, q1, dx=0.): return [mini('tia', (-1.9 + dx, .9, Z2), q0, q1, para=(.4 + dx, .8, Z2), U=.60, c='feliz'), mini('guri', (-1.1 + dx, .55, Z2), q0, q1, para=(1.15 + dx, .5, Z2), U=.48, c='uau', frente=lambda c, s, q: sorvete(c, *mao_de(s, 'D'), .9)), mini('vizinho', (2.6, 1.1, Z2), q0, q1, para=(1.0, 1.0, Z2), U=.60, c='sorri', frente=mao_copo('E', .6)), mini('amiga', (5.0, 1.0, Z2), q0, q1, para=(3.0, .9, Z2), U=.48, c='feliz'), mini('corr', (-5.4, 1.1, Z2), q0, q1, para=(-3.4, 1.0, Z2), U=.60)]
@uma
def _baixo(q0, q1):
    K = {q0: dict(E=(-.62, -.2), D=(.44, .5), r=0)}
    for i, a in enumerate(range(q0 + 20, q1, 16)): K[a] = dict(E=(-.70, -.4) if i % 2 else (-.6, -.2))
    return [Ator('zel', [(q0, (-5.0, 1.9, Z1)), (q1, (-3.2, 1.8, Z1), 'lin')], {q0: dict(E=(-.42, .7), D=(.40, -.02, .12))}, [(q0, 'neutro')], q0, q1, U=.56, sem=4, sombra=0, frente=mao_saco('D', .9, False)), drag(K, [(q0, 'feliz')], q0, q1, (-1.5, 1.8, Z1), .56, .5, sombra=0), pira({q0: dict(E=(-.34, .46, -.30), D=(.26, .50, .0), r=10)}, [(q0, 'foco')], q0, q1, (1.3, 1.8, Z1), .54, fr=colo_t, sombra=0), Ator('astr', [(q0, (4.9, 1.9, Z1)), (q1, (3.4, 1.8, Z1), 'lin')], {q0: dict(E=(-.42, .7), D=(.42, .7))}, [(q0, 'sorri')], q0, q1, U=.56, sem=2, sombra=0, frente=bolha_a)]
@uma
def _cQ(): return _cima(1162, 1284)
@uma
def _cV():
    T = _cima(1266, 1370); T[2] = Ator('turi', [(1266, (.95, .75, Z2))], {1266: dict(E=(-.42, .6), D=(.42, .6), r=0), 1290: dict(cab=9, fr=10, r=-6), 1312: dict(E=(-.6, .2), D=(.6, .2)), 1330: dict(cab=12, fr=14, r=10)}, [(1266, 'confuso'), (1296, 'susto'), (1330, 'uau')], 1266, 1370, U=.62, sem=2, sombra=0, olhar=[(1266, None), (1286, lambda q: (.95 + .4 * math.sin(q * .16), .2, plano.ZT - 1.4))]); return T[:3] + T[4:]
def riscos(Q, q, x0, x1, y, z, r, n=9, vel=.5):
    R_ = random.Random(3); L_ = []
    for j in range(n): x = x0 + (R_.uniform(0, x1 - x0) + vel * q * R_.uniform(.8, 1.3)) % (x1 - x0); b = z + R_.uniform(-r, r) * .8; p, zz_, f = proj(q, (x, y - .3, b)); p2, _, _ = proj(q, (x - R_.uniform(.5, 1.1), y - .3, b)); L_.append((p, p2, f / zz_ * .014))
    Q.pinta(lambda c: [c.drawLine(float(a[0]), float(a[1]), float(b[0]), float(b[1]), S(max(1.5, w), '#FFFFFF', .75)) for a, b, w in L_])
def Q1(Q, q): pinta(Q, q, _baixo(1162, 1284)); pinta(Q, q, _cQ()); y, z, r = plano.CX; riscos(Q, q, -8, 8, y, z, r, 14, .7); titulo(Q, q, 1247, 1272, 'IT FLIES', xy=(540, 330), t=190)
def V1(Q, q):
    pinta(Q, q, _baixo(1266, 1370)); pinta(Q, q, _cV()); y, z, r = plano.CX; riscos(Q, q, -4, 4, y, z, r, 12, .55); seta(Q, q, (-.75, .1, 3.9), 1296, 1330, .62, 180, '#FFD23E', .06)
# ---------------------------------------------------------------- S1: cup, popcorn, hat
def pipoca(c, k=1.):
    c.save(); c.scale(k, k); r = random.Random(2); [(c.drawPath(g, F('#FFF6D0')), c.drawPath(g, S(.030, '#B8862A'))) for g in [el(-.26 + .52 * r.random(), -.36 - .26 * r.random(), .10, .09) for _ in range(13)]]; g = pol([(-.30, -.30), (.30, -.30), (.22, .46), (-.22, .46)]); c.drawPath(g, F('#FFFFFF')); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawPath(pol([(a, -.4), (a + .10, -.4), (a * .74 + .074, .5), (a * .74, .5)]), F('#F0453A')) for a in (-.30, -.10, .10, .30)]; c.restore(); c.drawPath(g, S(E)); c.restore()
def chapeu_f(c, k=1.):
    c.save(); c.scale(k, k); g = pol([(-.34, .40), (0, -.52), (.34, .40)]); c.drawPath(g, F('#4AA8E8')); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawLine(-.6, y + .14, .6, y - .14, S(.09, '#FFF0A0')) for y in (-.40, -.16, .08, .32)]; c.restore(); c.drawPath(g, S(E)); c.drawPath(el(0, -.54, .12, .12), F('#FF6A8A')); c.drawPath(el(0, -.54, .12, .12), S(.040)); c.drawPath(cur([(-.34, .40), (-.20, .66), (.10, .60), (.34, .40)]), S(.022, '#FFFFFF')); c.restore()
def S1(Q, q):
    """things race past the lens: each one comes from ahead, hangs in the air, falls behind"""
    for a, fn, sg in ((1361, lambda c: copo(c, 0, 0, 1.2, 0), -1), (1385, lambda c: pipoca(c, 1.15), 1), (1408, lambda c: chapeu_f(c, 1.25), -1)):
        t = q - a
        if -8 <= t < 40: y = 3.6 - 2.45 * lisa((t + 8) / 16.) if t < 24 else 1.15 - .055 * (t - 24); x = sg * .10 + .05 * math.sin(q * .25 + a) + sg * .034 * max(0, t - 22); y > .22 and sprite(Q, q, (x, y, -.02 + .05 * math.sin(q * .33 + a) + .014 * max(0, t - 22)), .44, lambda c: (c.rotate(18 * math.sin(q * .21 + a)), fn(c)), (-1.4, 1.4, -1.6, 1.4), sombra=0, frente=.3)
    if 1361 <= q < 1385:   # popcorn trail starts early
        pass
    r = random.Random(9)
    for j in range(16):
        a = 1382 + j * 2.6; t = q - a
        if 0 <= t < 16: y = 2.6 - .16 * t; an = r.uniform(0, 6.28); p, z, f = proj(q, (.30 * math.cos(an), y, .30 * math.sin(an))); k = f / z * .035; y > .3 and Q.pinta(lambda c: (c.drawPath(el(float(p[0]), float(p[1]), k, k * .85), F('#FFF6D0')), c.drawPath(el(float(p[0]), float(p[1]), k, k * .85), S(k * .28, '#B8862A'))))
        else: r.uniform(0, 1)
# ---------------------------------------------------------------- R1: ... and
@uma
def _R1():
    o = NQ; K = {1432: dict(E=(-.42, .7), D=(.44, .5), r=0), 1465: dict(E=(-.72, -.12), cab=-4, ramp=6), 1479: dict(r=0), 1496: dict(D=(.72, -.05), cab=5, ramp=6), 1508: dict(D=(.50, .36), E=(.10, .30, .42), r=-34, cab=0, inc=5, ramp=5)}; K[1517] = dict(KA(0)[-30], ramp=4)
    return turi(K, [(1432, 'feliz'), (1495, 'uau'), (1507, 'esperto'), (1521, 'susto')], 1432, o + 8, [(1432, (1.25, 4.2)), (1481, HP, 'ease')], treme=.2, frente=junta(mao_copo('D', .80), mao_chaves('E', .62, lambda q: q < NQ - 16)), olhar=[(1432, None), (1503, tuple(plano.BOC_)), (1519, OLHA_C)])
def R1(Q, q):
    gente(Q, q, _povo_r()); gente(Q, q, [_R1()])
    if q >= NQ - 16: voa(Q, q, q - NQ)
@uma
def _povo_r():
    d = NQ; f = lambda a, b, u: tuple(np.array(a) + (np.array(b) - np.array(a)) * u); L_ = (('tia', (2.1, 8.5), (1.2, 12.5), 150., .60, 3, 'feliz'), ('amigo', (1.5, 8.2), (.6, 12.2), 150., .46, 5, 'feliz'), ('corr', (-2.0, 13.), (-1.6, 7.6), 250., .60, 9, 'sorri'))
    return [Ator(n_, [(1401, f(a, b, (1401 - d + 30) / t)), (d + 20, f(a, b, 50 / t), 'lin')], {1401: dict(E=(-.42, .8), D=(.42, .8))}, [(1401, e)], 1401, d + 10, U=U, sem=s_) for n_, a, b, t, U, s_, e in L_]
