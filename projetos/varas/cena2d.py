# cena2d.py : the man who steals his boss's fishing rods to save a space station, one function per scene
from varas2d import *
from coelho2d import proibido
NQ = plano.NQ; lisa = plano.lisa; quica = plano.quica
def fx(*K):
    """number that follows keys (frame, value) smoothly"""
    def f(q):
        if q <= K[0][0]: return K[0][1]
        for (a, x), (b, y) in zip(K, K[1:]):
            if q <= b: return x + (y - x) * lisa((q - a) / float(b - a))
        return K[-1][1]
    return f
RI = dict(o='feliz', b='dentes', s=(-.045, -8)); GR = dict(o='anel', b='grito', s=(.035, 22), pu=.026, bk=1.25); SOR = dict(o='anel', b='dentes', s=(-.05, -16), pu=.024); SHH = dict(o='anel', b='bico', s=(-.03, -8), pu=.030)
def gente(nome, P, K, caras, q0, q1, U=.60, **k): return Pessoa(nome, P if isinstance(P, list) or callable(P) else [(q0, P)], K, caras, q0, q1, U=U, **k)
# ---------------------------------------------------------------- A1: four rods for a space station
@uma
def _A1():
    K = {-30: dict(E=(.20, .40, -.28), D=(.34, .30, .02), r=34, ag=.10, fr=-4, cab=0), 50: dict(ag=.10), 62: dict(E=(.16, .42, .30), r=12, ramp=7), 92: dict(E=(.24, .42, -.20), r=30)}
    h = inv([(-30, (-.74, .05, 0)), (48, (-.44, -.20, 0)), (60, (-.42, -.22, 0)), (94, (-.40, -.24, 0)), (144, (-.06, -.45, 0))], K, [(-30, 'medo'), (14, SHH), (60, SHH), (96, 'esperto'), (116, 'sorri')], -30, 142, anda=False, olhar=[(-30, (1.0, .5, 1.3)), (58, (0., -4.2, 1.6)), (96, (1., .5, 1.3)), (112, None)], tras=lambda c, s, q: feixe_varas(c, mao_de(s, 'D')[0] - .05, mao_de(s, 'D')[1] + .16, -37 + 2 * math.sin(q * .42), 2.75, 4, 1.2, q, 4.5), extra=dict(zD=2, zE=2))
    b = che((1.02, .44, .06), {-30: dict(E=(.34, .46, -.62), D=(.34, .46, -.62), ag=.55, fr=-16, r=-16, cab=10), 90: dict(cab=14)}, [(-30, dict(o='dorme', b='o', s=(0, -6), bk=.9))], -30, 142, pes='sentado', anda=False, sombra=0, Lp=1.12, pisca=False); return h, b
def A1(Q, q):
    h, b = _A1(); b.desenha(Q, q); zzz(Q, q, (1.12, .2, 1.72), -20, 142, 20, 3, .22); h.desenha(Q, q)
# ---------------------------------------------------------------- B1: the sun cooks it
def B1(Q, q):
    xy = (880, 300); r = 128; ch = quica(q - 196, .9, .45, .22) if q >= 196 else 0.; brilho_sol(Q, q, xy, r, .45); sol_w(Q, q, xy, r, 'calmo' if q < 190 else 'ri', ch, lisa((q - 208) / 12.))
    if VQ(q): pass
    for i, x in enumerate((-2.3, -.9, .5)):
        if q > 184: t = ((q * .035 + i * .33) % 1.); a = proj(q, (x + .25, 0, RE + 2.1 - 1.9 * t))[0]; w = 26; P_ = [(float(a[0]) + w * math.sin(j * 1.25 + q * .3), float(a[1]) - 60 + j * 20) for j in range(7)]; Q.pinta(lambda c, P_=P_: (c.drawPath(cur(P_), S(21)), c.drawPath(cur(P_), S(11, '#FF7A2E'))), alfa=min(1, t * 5, (1 - t) * 4))
    if q >= 233:
        k = salta(q - 233, .95, .34, .55)
        for P, an in (((-3.0, -1.05, .55), -62), ((-2.6, -1.60, -.35), -92)): p, z, f = proj(q, P); u = f / z * 1.35 * k; Q.pinta(lambda c, p=p, u=u, an=an: (c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(an + 4 * math.sin(q * .5)), coxa_f(c, u, q), c.restore()))
        vapor_t(Q, q, (-1.0, 0, RE + .3), 233, 264, .9, (.2, .0, 2.2), ('#FFE2C0', '#FFF2E0', '#FFFFFF'), 4, 30, .6, 2, 0)
def VQ(q): return True
# ---------------------------------------------------------------- C1: ten days
@uma
def _C1():
    b = che((.10, .55, 0), {230: dict(E=(-.5, .5), D=(.5, .5), r=0), 262: dict(E=(-.74, -.30), D=(.74, -.10), fr=8, ramp=6), 276: dict(E=(-.70, .05), D=(.76, -.45)), 290: dict(D=(.70, -.62), E=(-.5, .3), fr=4, ramp=5), 324: dict(E=(-.74, -.10), D=(.74, -.10), r=-10), 340: dict(E=(-.40, -.42), D=(.40, -.42), fr=-4, ag=.05)}, [(230, 'bravo'), (260, GR), (318, 'furia'), (340, 'medo')], 230, 377)
    def corre(x0, x1, y, t0, v):
        def P(q): u = (q + t0) * v; L_ = x1 - x0; k = u % (2 * L_); return (x0 + (k if k < L_ else 2 * L_ - k), y + .25 * math.sin(q * .05 + t0), 0)
        return P
    KP = lambda: {230: dict(E=(-.44, -.46), D=(.44, -.46), fr=8), 300: dict(E=(-.70, -.4), D=(.70, -.4))}
    a = gente('en1', corre(-2.4, 2.5, 1.95, 0, .052), KP(), [(230, 'medo'), (292, 'susto')], 230, 377, sem=4); d = gente('en3', corre(-2.6, 2.2, 1.45, 90, .046), KP(), [(230, 'susto'), (330, 'medo')], 230, 377, U=.58, sem=7)
    e = gente('en2', (-1.02, .05, 0), {230: dict(E=(-.42, -.40), D=(.42, -.40), r=20), 292: dict(E=(-.50, .10), D=(.50, .10)), 334: dict(E=(-.36, -.42), D=(.36, -.42), cab=8)}, [(230, 'medo'), (334, 'triste')], 230, 377, U=.57, sem=9)
    h = inv((1.20, -.10, 0), {230: dict(E=(.3, .30, -.75), D=(.3, .30, -.75), r=-24), 306: dict(D=(.16, .44, -.02), E=(.16, .36, -.44), cab=6, ramp=7), 346: dict(D=(.62, -.34), cab=-5, ag=-.03, ramp=5)}, [(230, 'duvida'), (304, 'foco'), (346, 'uau')], 230, 377, olhar=[(230, (.1, .5, 1.5)), (304, (.4, -3, 2.4)), (346, None)]); return b, a, d, e, h
def C1(Q, q): ordena(Q, q, list(_C1())); titulo(Q, q, 292, 338, '10 DAYS', xy=(540, 330), t=185)
# ---------------------------------------------------------------- D1: a hatch as small as a plate
def prato(c, x, y, r, q=0): g = el(x, y, r, r); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.046)); c.drawPath(el(x, y, r * .72, r * .72), S(.030, '#5AA8E8')); c.drawPath(el(x, y, r * .55, r * .55), F('#EEF2FA')); c.drawPath(cur([(x - r * .8, y - r * .2), (x - r * .55, y - r * .62), (x - r * .1, y - r * .82)]), S(.030, '#FFFFFF'))
@uma
def _D1():
    pl = lambda q: (MOCK[0] + .80 - .36 * lisa((q - 449) / 9.), MOCK[1] - .30, MOCK[2] - .02)
    return che([(340, (.98, .30, 0)), (404, (.98, .30, 0)), (430, (2.02, .80, 0))], {340: dict(E=(-.72, -.30), D=(.5, .4), r=-34), 376: dict(E=(-.76, -.50), D=(.60, -.10), cab=-4), 396: dict(E=(-.66, -.20), D=(.4, .2)), 412: dict(E=(-.5, .3), D=(.5, .3), r=-26), 440: dict(E=(-.50, -.40), D=(.50, -.40), ag=.12, r=-30, ramp=3), 450: dict(wE=1, E=(-.6, .0), ag=0, ramp=6), 466: dict(D=(.40, -.40), cab=8)}, [(340, 'orgulho'), (376, RI), (408, 'duvida'), (432, 'susto'), (452, 'confuso'), (468, 'triste')], 340, 490, anda=False, liE=pl, olhar=[(340, (-.98, 1.6, 2.1)), (398, (MOCK[0], 1.5, 1.42))], frente=lambda c, s, q: (prato(c, mao_de(s, 'E')[0] - .22, mao_de(s, 'E')[1] - .02, .36), mao_(c, mao_de(s, 'E'))) if q >= 444 else None)
def D1(Q, q):
    _D1().desenha(Q, q)
    for a in (428, 447):
        if a <= q < a + 9: p, z, f = proj(q, (MOCK[0] - .18, MOCK[1] - .5, MOCK[2])); Q.estrela(float(p[0]), float(p[1]), f / z * .62 * (1 - (q - a) / 9.), '#FFF2B0', 1., a * 20, 8, .05)
        poeira(Q, q, (MOCK[0] - .1, MOCK[1] - .2, MOCK[2]), .4, a, 7, vida=16, cor=('#E8C890', '#F6E2B8', '#FFFFFF'), alfa=.5)
# ---------------------------------------------------------------- E1: he sews
@uma
def _E1():
    K = {460: dict(E=(.10, .55, -.50), D=(.26, .58, -.46), r=6, fr=12, cab=4)}
    for i, a in enumerate(range(474, 576, 9)): K[a] = dict(E=(-.08 if i % 2 else -.16, .58, -.50), D=(.22, .56 if i % 2 else .62, -.46), fr=13 if i % 2 else 10, ramp=5)
    K[580] = dict(E=(.62, .30, .10), D=(.50, .36, .06), fr=-4, cab=-4, ramp=7); return inv((-.12, 1.98, .04), K, [(460, 'foco'), (500, dict(o='lido', b='linha', s=(.02, 12))), (576, RI)], 460, 611, sombra=0, olhar=[(460, (.30, 1.1, .95)), (576, None)], tras=None, frente=lambda c, s, q: pedaco(c, s, q) if q >= 578 else None)
def pedaco(c, s, q):
    a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); k = lisa((q - 578) / 8.); g = cur([tuple(a), tuple((a + b) / 2 + [0, .10]), tuple(b), (float(b[0]) + .06, float(b[1]) + .62 * k), (float(a[0]) - .06, float(a[1]) + .62 * k)], True, .4); c.drawPath(g, F(LJ[1], 1, gl((-.5, 0), (.5, 0), list(LJ), None))); c.drawPath(g, S(.044)); d = S(.034, '#FFF2D8'); d.setPathEffect(skia.DashPathEffect.Make([.08, .07], 0)); c.drawPath(cur([tuple(a + [0, .16]), tuple((a + b) / 2 + [0, .26]), tuple(b + [0, .16])]), d); mao_(c, a); mao_(c, b)
def E1(Q, q):
    _E1().desenha(Q, q, frente=-.1)
# ---------------------------------------------------------------- F1: a dress?!
@uma
def _F1():
    K = {580: dict(E=(.34, .34, -.20), D=(.34, .34, -.20), r=-8)}
    for i, a in enumerate(range(598, 664, 9)): K[a] = dict(inc=9 if i % 2 else -9, cab=-8 if i % 2 else 8, v=.08 if i % 2 else -.08, r=-20 if i % 2 else 16, ramp=7)
    b = che((.16, .12, 0), K, [(580, 'uau'), (604, dict(GR, s=(-.045, -8))), (645, RI)], 580, 662, fala=(606, 647), frente=vestido_l)
    h = inv((-.98, 1.98, .04), {580: dict(E=(.10, .5, -.50), D=(.26, .5, -.46), r=24, fr=8), 612: dict(E=(.30, .36, -.40), D=(.30, .36, -.40), fr=0, cab=6)}, [(580, 'foco'), (610, 'confuso'), (636, 'duvida')], 580, 662, sombra=0, olhar=[(580, (.2, .1, 1.4))]); return b, h
def F1(Q, q): b, h = _F1(); h.desenha(Q, q); b.desenha(Q, q)
# ---------------------------------------------------------------- G1: where are my rods?
def chapeu_m(lado='D', quando=lambda q: True):
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); c.save(); c.translate(x - .30, y - .08); c.rotate(-16); chapeu_p(c, D(vira=0, hp=0)); c.restore(); mao_(c, (x, y))
    return f
@uma
def _G1():
    t = 716; b = che([(636, (-.66, -.05, 0)), (690, (-.66, -.05, 0)), (712, (-.44, -.30, 0))], {636: dict(E=(.36, .52, -.60), D=(.36, .52, -.60), r=-150, fr=46, ag=.10), 664: dict(fr=52, inc=5), 676: dict(fr=46, inc=-5), 690: dict(fr=6, inc=0, r=10, E=(-.5, .3), D=(.5, .3), ag=0, ramp=8), t: dict(D=(.50, .10, .62), r=0, ramp=6), t + 8: dict(D=(.78, .10, .18), E=(-.62, .0), cab=-8, ramp=6), 740: dict(cab=8, E=(-.66, -.10))}, [(636, 'foco'), (692, 'bravo'), (t + 4, 'confuso'), (740, 'furia')], 636, 760, anda=False, semchapeu=lambda q: q >= t + 1, frente=chapeu_m('D', lambda q: q >= t + 1), olhar=[(636, None), (t + 6, (.3, -3, 2.2))])
    h = inv((.72, .30, 0), {636: dict(E=(.34, -.30, -.50), D=(.34, -.30, -.50), r=-10, cab=0), 668: dict(E=(.34, -.30, -.50), D=(.60, .20, -.12), cab=-7, s=-.04, ramp=6), 696: dict(D=(.34, -.30, -.50)), 730: dict(cab=6)}, [(636, 'calmo'), (664, 'duvida'), (694, 'sorri'), (726, SOR)], 636, 760, tras=lambda c, s, q: feixe_varas(c, -.10, 1.25, 17 + 2 * math.sin(q * .2), 2.75, 4, 1.15, q, 5.), frente=lambda c, s, q: suor(c, s, q, 694, 9999, 1), olhar=[(636, None), (694, (-.5, -.3, 1.4)), (728, None)]); return b, h
def G1(Q, q):
    ordena(Q, q, list(_G1()))
    if q < 690: r = random.Random(4); [lixo_v(Q, q, a, r) for a in (644, 654, 664, 674, 684)]
def lixo_v(Q, q, a, r):
    v, cr, h = r.uniform(-.5, .9), r.choice(('#FFD23E', '#4CB86A', '#FFFFFF', '#FF8AB0')), r.uniform(2.6, 3.4); t = (q - a) / 30.
    if not 0 <= t < .9: return
    p, z, f = proj(q, (-1.0 + v * t, .2, .6 + h * t - 4.9 * t * t)); k = f / z * .10; g = cur([(math.cos(j) * k * (1 + .25 * math.sin(j * 5)), math.sin(j) * k * (1 + .2 * math.cos(j * 4))) for j in np.linspace(0, 6.28, 9, endpoint=False)], True, .6); Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(t * 400), c.drawPath(g, F(cr)), c.drawPath(g, S(k * .28)), c.restore()))
# ---------------------------------------------------------------- H1: into the box
@uma
def _H1():
    y, z = MESA_O[1] - .18, MESA_O[2]; lid = lambda q: z + .30 - .03 * (q > 812); E_ = lambda q: (-.34 + .05 * math.sin(q * .5), y + (.02 if q < 803 else .10), (z + .26 + .07 * math.sin(q * .75)) if q < 796 else lid(q)); D_ = lambda q: (.34 + .05 * math.sin(q * .5 + 1), y + (.02 if q < 803 else .10), (z + .26 - .07 * math.sin(q * .75)) if q < 796 else lid(q))
    return inv((0, 1.90, .16), {730: dict(E=(.3, .5, -.4), D=(.3, .5, -.4), wE=1, wD=1, fr=14), 796: dict(fr=4, ramp=5), 806: dict(fr=22, ramp=4), 816: dict(fr=14)}, [(730, 'foco'), (806, dict(o='fecho', b='grade', s=(.03, 18))), (818, RI)], 730, 832, sombra=0, liE=E_, liD=D_, frente=lambda c, s, q: trouxa_l(c, s, q, 1.05 * (1 - lisa((q - 770) / 22.))) if q < 794 else None)
def H1(Q, q): _H1().desenha(Q, q, frente=.55)
# ---------------------------------------------------------------- H2: up with three astronauts
def H2(Q, q):
    (x, y, z), (rx, ry, rz) = plano.cap_H(q); ca, sa = math.cos(ry), math.sin(ry); w = lambda a, b, c: (x + ca * a + sa * c, y + b, z - sa * a + ca * c)
    fl = [w(-3.05, 0, 0), w(-4.4 - .5 * math.sin(q * 1.3), 0, 0)]; p0, p1 = [proj(q, P)[0] for P in fl]; k = proj(q, fl[0]); u = k[2] / k[1]; d = p1 - p0; n = np.array([-d[1], d[0]]) / (np.hypot(*d) + 1e-6)
    for s_, cr in ((1., '#1A1420'), (.86, '#FF7A1E'), (.55, '#FFE24A')): g = cur([tuple(map(float, p0 + n * u * .58 * s_)), tuple(map(float, p0 + d * .45 + n * u * .46 * s_)), tuple(map(float, p0 + d * (.4 + .6 * s_))), tuple(map(float, p0 + d * .45 - n * u * .46 * s_)), tuple(map(float, p0 - n * u * .58 * s_))], True, .7); Q.pinta(lambda c, g=g, cr=cr: c.drawPath(g, F(cr)))
    janela_cap(Q, q, w(.56, -.90, .06), .60, ('as1', 'as3', 'as2'))
# ---------------------------------------------------------------- I1: 130 degrees
def voa(x, y, z, s=0, a=.05): return lambda q: (x + a * .6 * math.sin(q * .041 + s), y, z + a * math.sin(q * .055 + s * 2))
@uma
def _I1():
    A_ = {870: dict(D=(.60, .10), E=(.50, .30, .0), r=-6, cab=8)}; [A_.update({a: dict(E=(.56, .30, .06 if i % 2 else -.08), ramp=3)}) for i, a in enumerate(range(876, 990, 5))]
    a = gente('as1', voa(-.66, 1.1, .36, 0), A_, [(870, 'cansado'), (930, 'medo')], 870, 987, pes='livre', sombra=0, sem=3, frente=junta(leque('E', .9), lambda c, s, q: suor(c, s, q, 0, 9999, 1)))
    b = gente('as3', voa(.76, 1.25, .18, 2), {870: dict(E=(-.62, -.20), D=(.66, -.10), r=-16, cab=-8), 930: dict(E=(-.40, -.42), D=(.40, -.42), cab=10)}, [(870, 'susto'), (928, dict(o='xis', b='onda', s=(.02, 10)))], 870, 987, pes='livre', sombra=0, sem=5, frente=lambda c, s, q: [suor(c, s, q + d, 0, 9999, g) for d, g in ((0, 1), (11, -1))])
    c_ = gente('as2', voa(.10, 2.7, .80, 4), {870: dict(E=(-.70, -.35), D=(.70, .25), r=0, inc=12), 926: dict(inc=-12, E=(-.70, .20), D=(.70, -.35))}, [(870, 'cansado'), (926, 'grita')], 870, 987, pes='livre', sombra=0, sem=8, frente=lambda c, s, q: suor(c, s, q, 0, 9999, 1)); return a, b, c_
def I1(Q, q): ordena(Q, q, list(_I1())); titulo(Q, q, 934, 978, '130\u00b0F', xy=(540, 335), t=200, cor='#FF8A3E')
# ---------------------------------------------------------------- J1: chocolate soup
def _mole(q): return .04 + .96 * lisa((q - 984) / 26.)
@uma
def _J1(): return gente('as3', voa(-.02, .42, .06, 1, .02), {960: dict(E=(-.50, .30), D=(.66, .40, -.14), r=6, cab=0), 990: dict(cab=-8), 1010: dict(D=(.60, .42, -.08), cab=10, fr=6, ramp=6), 1028: dict(cab=4)}, [(960, 'feliz'), (990, 'susto'), (1012, dict(o='anel', b='triste', s=(-.03, -18), pu=.03))], 960, 1046, U=.62, pes='livre', sombra=0, sem=5, olhar=[(960, (.3, 0, 1.55)), (1018, lambda q: (.34, -.2, 1.5))], frente=lambda c, s, q: (choco(c, mao_de(s, 'D')[0], mao_de(s, 'D')[1] - .22, 1.05, _mole(q), q), mao_(c, mao_de(s, 'D'), 1.1)))
CH_ = [(998, .42, .05, 1.72, .050, .35, .55), (1004, .30, -.05, 1.60, .065, -.30, .50), (1010, .48, -.1, 1.55, .040, .50, .25), (1014, .25, .0, 1.66, .035, -.55, .85), (1019, .36, -.1, 1.62, .055, .05, .95), (1024, .44, 0, 1.5, .030, .6, .7)]
def J1(Q, q):
    _J1().desenha(Q, q)
    for i, (a, x, y, z, r, vx, vz) in enumerate(CH_):
        t = (q - a) / 30.
        if t > 0: bolha_ch(Q, q, (x + vx * t, y, z + vz * t * .8), r * min(1, t * 5), i * 2)
# ---------------------------------------------------------------- K1: push!
@uma
def _K1():
    z = lambda q: 1.26 + .25 * lisa((q - 1036) / 16.) + .10 * plano.passos(q, plano.EMP[:2]); u = lambda q: .05 * plano.passos(q, plano.EMP[:2])
    def K(r): return {1020: dict(E=(.3, .4, .1), D=(.3, .4, .1), wE=1, wD=1, r=r, ag=.06), 1062: dict(ag=.18, ramp=5), 1070: dict(ag=-.02, fr=6, ramp=4), 1084: dict(ag=.16, ramp=5), 1092: dict(ag=-.02, ramp=4)}
    C_ = [(1020, 'foco'), (1068, dict(o='fecho', b='grade', s=(.03, 18))), (1080, 'foco'), (1091, dict(o='fecho', b='grade', s=(.03, 18))), (1100, 'uau')]
    a = gente('as1', voa(-.66, 1.42, .30, 0, .02), K(50), C_, 1020, 1116, pes='livre', sombra=0, sem=3, liE=lambda q: (-.15, 1.40, z(q) + .34), liD=lambda q: (-.15, 1.42, z(q) + .02), olhar=[(1020, (0, 1.5, 2.9))])
    b = gente('as3', voa(.68, 1.44, .22, 2, .02), K(-50), C_, 1020, 1116, pes='livre', sombra=0, sem=5, liE=lambda q: (.15, 1.42, z(q) - .05), liD=lambda q: (.15, 1.40, z(q) + .26), olhar=[(1020, (0, 1.5, 2.9))]); return a, b
def K1(Q, q): ordena(Q, q, list(_K1()))
def K2(Q, q):
    for a in plano.EMP[2:]: poeira(Q, q, (0, -.35, RE + .15), .5, a, 7, vida=18, cor=('#FFD8A0', '#FFF0D8', '#FFFFFF'), alfa=.55, vz=.5)
# ---------------------------------------------------------------- L1, M1: fired
@uma
def _L1():
    b = che((-.02, 1.10, 0), {1138: dict(E=(-.44, .3), D=(.44, .3), r=40), 1176: dict(D=(.74, .0), fr=5), 1206: dict(E=(.3, .36, -.20), D=(.62, .10), fr=8), 1236: dict(E=(-.6, -.1), D=(.6, -.1), ag=.05, fr=0)}, [(1138, 'duvida'), (1186, 'bravo'), (1232, 'furia')], 1138, 1264, olhar=[(1138, lambda q: (1.0, .75, 1.1 + .8 * plano.termo_L(q)))], extra=dict(costas=None, nuca=None))
    h = inv((-1.0, .95, 0), {1138: dict(E=(.16, .42, -.02), D=(.16, .42, -.02), r=26, ag=.03), 1230: dict(ag=.10, cab=8)}, [(1138, 'medo'), (1230, SOR)], 1138, 1264, treme=.3, olhar=[(1138, (1.0, .6, 1.9))], frente=lambda c, s, q: suor(c, s, q, 0, 9999, -1)); return b, h
def L1(Q, q): ordena(Q, q, list(_L1()))
@uma
def _M1():
    b = che((.46, .62, 0), {1236: dict(E=(-.6, .0), D=(.5, .2), r=-34), 1256: dict(E=(-.58, .70), D=(.66, -.34), fr=12, ramp=5), 1272: dict(D=(.70, -.05), fr=7), 1282: dict(D=(.66, -.30))}, [(1236, 'furia'), (1256, GR), (1281, 'bravo')], 1236, 1296, fala=(1258, 1281), frente=demitido('E', lambda q: q >= 1254))
    h = inv((-.50, .66, 0), {1236: dict(E=(.3, .3, -.5), D=(.3, .3, -.5), r=34), 1262: dict(fr=-8, ag=.10, E=(.4, .3, -.3), D=(.4, .3, -.3), ramp=4), 1278: dict(cab=12, ag=.05, fr=6)}, [(1236, 'medo'), (1260, 'susto'), (1276, 'triste')], 1236, 1296, olhar=[(1236, (.46, .6, 1.5)), (1280, None)]); return b, h
def M1(Q, q): ordena(Q, q, list(_M1()))
# ---------------------------------------------------------------- N1: the umbrella
def N1(Q, q):
    a = plano.ABRE_N; xy = (900, 250); r = 92; brilho_sol(Q, q, xy, r, .35); sol_w(Q, q, xy, r, 'ri' if q < a + 16 else 'susto', 1., 0.)
    if a + 4 <= q < a + 18: p, z, f = proj(q, (0, -.6, RE + MASTRO)); Q.estrela(float(p[0]), float(p[1]), f / z * 2.6 * (1 - (q - a - 4) / 14.), '#FFF6D0', .9, q * 4, 10, .04)
# ---------------------------------------------------------------- O1: like babies
def O1(Q, q):
    for i, (x, dz, n_, cr) in enumerate(((-.62, -.10, 'as1', '#FF5A8A'), (.30, .12, 'as3', '#4AC0E8'), (1.20, -.05, 'as2', '#6CD86A'))): dorme_f(Q, q, (x, 4.12, 1.30 + dz + .74 + .012 * math.sin(q * .09 + i)), .50, n_, i * 1.7, cr, (-7, 5, -5)[i], acorda=1460 + i * 5); zzz(Q, q, (x + .16, 4.0, 1.30 + dz + 1.05), 1462 + i * 9, 1540, 26, 3, .17)
# ---------------------------------------------------------------- P1: straight from the sun
RAI = (-2.35, -1.15, .05, 1.25)
def P1(Q, q):
    a = plano.ABRE_P; xy = (175, 400); r = 118; brilho_sol(Q, q, xy, r, .4); ab = plano.abre_P(q); topo = np.array([0, 0, RE + MASTRO])
    for i, x in enumerate(RAI):
        q0 = 1590 + i * 5; d = np.array([xy[0], xy[1] + 5 * math.sin(q * .09)], float); B_ = proj(q, (x, -.25, RE + .05))[0]; A_ = d + (B_ - d) / np.hypot(*(B_ - d)) * r * 1.5
        if ab > .55:
            zt = RE + MASTRO - .25 - .06 * (x * x); P = proj(q, (x * 1.05 - .55, -.4, zt))[0]; raio_sol(Q, q, A_, P, q0); s = (P - A_) / np.hypot(*(P - A_)); k = lisa((q - a - 12 - i * 2) / 8.); m = P + np.array([s[0], -abs(s[1]) - .35]) * 150 * k; k > .3 and raio_sol(Q, q, P + [0, -6], m, 0, 12, '#FFF0A0', 7., 1)
        else: raio_sol(Q, q, A_, B_, q0)
    sol_w(Q, q, xy, r, 'calmo' if q < a + 12 else 'susto')
    titulo(Q, q, 1557, 1594, 'NO AIR', xy=(640, 250), t=165)
# ---------------------------------------------------------------- Q1: the job is back
@uma
def _Q1():
    b = che((.20, .62, 0), {1680: dict(E=(.20, .42, -.10), D=(.42, .46, -.16), wE=1, wD=1, r=-24, cab=-12, fr=8), 1716: dict(cab=-4, fr=10), 1728: dict(fr=5), 1738: dict(fr=10), 1748: dict(wE=0, wD=0, ramp=6), 1750: dict(E=(.48, .30, -.34), D=(.16, .56, -.14), fr=2, cab=4, ramp=8), 1766: dict(D=(.06, .62, -.22))}, [(1680, dict(o='fecho', b='onda', s=(-.01, -22), bk=1.3)), (1752, dict(o='fecho', b='sorriso', s=(-.01, -18)))], 1680, 1800, frente=junta(choro, cracha('D', lambda q: 1752 <= q, .9)), treme=.35, liE=lambda q: (-.62 + .02 * math.sin(q * .6), .14, 1.02), liD=lambda q: (.0, .10, .96), extra=dict(zE=2, zD=2))
    h = inv([(1680, (-.44, .30, 0)), (1748, (-.44, .30, 0)), (1764, (-.50, .34, 0))], {1680: dict(E=(-.44, .7), D=(.44, .7), r=22, inc=6, cab=8), 1716: dict(ag=.05), 1750: dict(inc=0, cab=0, r=26), 1764: dict(D=(.34, .50, -.26), E=(.3, .40, -.40), ramp=7), 1780: dict(E=(-.66, -.5), D=(.34, .50, -.26), ag=-.02)}, [(1680, 'susto'), (1722, 'confuso'), (1752, 'uau'), (1772, RI)], 1680, 1800, anda=False); return b, h
def Q1(Q, q): ordena(Q, q, list(_Q1()))
# ---------------------------------------------------------------- R1: he looks again
@uma
def _R1():
    b = che((.10, .22, 0), {1770: dict(E=(-.44, .3), D=(.40, .40, -.20), r=0, fr=0), 1798: dict(D=(.64, .40, -.06), fr=12, ramp=7), 1822: dict(fr=17, cab=-7), 1838: dict(cab=7)}, [(1770, 'feliz'), (1796, 'foco'), (1822, dict(o='anel', b='reta', s=(.02, 10, -.05, -8), pu=.03))], 1770, 1851, frente=lambda c, s, q: lupa_m('D')(c, s, q) if q >= 1796 else None)
    h = inv([(1770, (-.78, 1.0, 0)), (1804, (-.80, 1.05, 0)), (1852, (-1.75, 1.35, 0))], {1770: dict(E=(-.44, .6), D=(.44, .6), r=12), 1802: dict(E=(.34, .36, -.20), D=(.34, .36, -.20), ag=.12, r=-70, ramp=6)}, [(1770, RI), (1800, SOR)], 1770, 1851, anda=False, olhar=[(1770, None), (1800, (.1, .2, 1.5))], frente=lambda c, s, q: suor(c, s, q, 1802, 9999, 1)); return b, h
def R1(Q, q): ordena(Q, q, list(_R1()))
# ---------------------------------------------------------------- R2: one, two, three, four
def R2(Q, q):
    for i, (j, a) in enumerate(((0, 1846), (3, 1857), (1, 1868), (2, 1879))): P = costela(1., j)[6] + [0, 0, RE + MASTRO - .30]; numero(Q, q, tuple(P), a, i + 1, 150)
# ---------------------------------------------------------------- S1: fishing with an umbrella
PX_ = 1984; ZP = .125; PE_ = (1.10, 2.75, -.10)
def _fisga(q):
    """how high the end of the line is above the water (head units)"""
    return .05 * math.sin(q * .16) - .14 * (abs(math.sin(q * .9)) if PX_ - 16 < q < PX_ else 0) + (1.25 * quica(q - PX_, .25, .34, .12) if q >= PX_ else 0)
@uma
def _S1():
    return che((-.52, 2.15, ZP), {1890: dict(E=(.10, .50, -.52), D=(.42, .52, -.40), r=30, cab=6), 1946: dict(cab=10, fr=4), PX_: dict(D=(.42, .50, -.18), E=(.12, .50, -.34), fr=-8, cab=-6, ag=.06, ramp=4), PX_ + 10: dict(ag=0, fr=-3), 2006: dict(cab=2, r=20)}, [(1890, 'triste'), (1938, dict(o='meio', b='onda', s=(0, -14))), (PX_ - 14, 'duvida'), (PX_, 'susto'), (PX_ + 9, RI)], 1890, NQ, frente=_umb, olhar=[(1890, (1.0, 1.6, .9)), (PX_, (.9, 1.6, 1.3)), (2010, None)], extra=dict(zE=2, zD=2), box=(-2.2, 3.6, -4.6, 1.9))
def _umb(c, s, q):
    a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); an = 47 - (9 * quica(q - PX_, .6, .5, .15) if q >= PX_ else 0) + 1.5 * math.sin(q * .1); c.save(); c.translate(float(b[0]), float(b[1])); c.rotate(an); umbrela(c, 1.0, q); c.restore(); r = math.radians(an); px, py = float(b[0]) + 2.36 * math.sin(r), float(b[1]) - 2.36 * math.cos(r); fundo = 2.34 - _fisga(q); x1 = px + .06 * math.sin(q * .12); c.drawPath(cur([(px, py), ((px + x1) / 2 + .03, (py + fundo) / 2), (x1, fundo)]), S(.022, '#F8F4E8'))
    if q < PX_: boia_d(c, x1, fundo, .11)
    else: c.save(); c.translate(x1, fundo + .50); c.rotate(-84 + 20 * math.sin(q * .9) * math.exp(-(q - PX_) * .03)); c.scale(.56, .56); peixe(c, q / 30. * 1.6, TRUTA, 'anel', (0, 0), .030, 'o'); c.restore(); boia_d(c, x1, fundo - .18, .11)
    mao_(c, a, 1.1); mao_(c, b, 1.1)
@uma
def _S1h(): return inv((-1.24, 2.75, ZP), {1890: dict(E=(.3, .36, -.5), D=(.3, .36, -.5), r=30), 1946: dict(E=(.0, .44, .10), D=(.3, .3, -.5), cab=6), PX_ + 4: dict(E=(-.66, -.5), D=(.66, -.5), ag=-.02, ramp=5)}, [(1890, 'sorri'), (1946, SOR), (PX_ + 2, RI)], 1890, NQ, olhar=[(1890, (-.4, 2., 1.5)), (PX_, None)])
def S1(Q, q):
    _S1h().desenha(Q, q); _S1().desenha(Q, q); espirro(Q, q, PE_, PX_ - 1, .75, 24, 3, 24)
T1 = T2 = lambda Q, q: None
