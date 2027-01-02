# cena2d.py : the man who paints his apple trees instead of the house, one function per scene
from macieira2d import *
from cidade2d import candeia
from escada2d import coracao
NQ = plano.NQ; lisa = plano.lisa
SOR = dict(o='lido', b='dentese', s=(.0, 10, -.055, -4)); GR = dict(o='anel', b='grito', s=(.035, 22), pu=.026, bk=1.25); RI = dict(o='feliz', b='dentes', s=(-.045, -8)); MED = dict(o='anel', b='grade', s=(-.05, -18), pu=.022)
NT = lambda b=(0, 0, 0), k=.52: tom(k, brilho=b)
CINT = dict(E=(.36, .05, -.66), D=(.36, .05, -.66))            # hands on the hips
def pingos(Q, q, P, q0, q1): respinga(Q, q, P, q0, q1, 1, 3, (.3, 1.1), (.2, 2.9), 6., 15, .020, ('#FFFFFF', '#F4F2FA', '#FFFFFF'), '#8A86A8')
# ---------------------------------------------------------------- A1, R1: the wrong thing gets painted
def _pincel_A(q): u = q if q < 400 else q - NQ; return (-.68, -.06 + .05 * math.sin(u * .9), .80 + .22 * math.sin(u * .30 + .4))
GK = dict(E=(-.6, .2), D=(.50, .70), wE=1, r=-16, fr=3, cab=3)
OLH = (-1.1, -1.9, .8)
SK = dict(E=(.36, .05, -.66), D=(.36, .05, -.66), r=-30, cab=0)
@uma
def _A1():
    a = genro((-.10, -.16, 0), {-30: GK, 66: dict(r=10, cab=-5), 96: dict(r=-16, cab=3), 118: dict(fr=5)}, [(-30, 'foco'), (64, 'esperto'), (94, 'foco'), (120, 'sorri')], -30, 149, liE=_pincel_A, frente=mao_broxa('E', lambda q: -88 + 14 * math.cos(q * .30 + .4)), olhar=[(-30, OLH), (60, (1.2, -4.4, 1.6)), (94, OLH)])
    b = sogra((.50, 2.6, 0), {-30: SK, 50: dict(cab=9, r=-34), 78: dict(E=(-.52, -.20), D=(.52, -.20), cab=-6, ramp=6), 112: dict(D=(.80, -.10), E=(-.50, .30))}, [(-30, 'duvida'), (46, 'confuso'), (78, MED), (112, 'bravo')], -30, 149, olhar=[(-30, (-.6, 0, 1.0))]); return a, b
def _frente(Q, q, a, b): b.desenha(Q, q); a.desenha(Q, q, frente=1.0)      # he stands before the leaves
def A1(Q, q): _frente(Q, q, *_A1()); pingos(Q, q, lambda k: np.array(_pincel_A(k)) + [-.06, -.05, 0], -20, 149)
@uma
def _R1():
    lt = lambda q: q < 1861
    b = sogra([(1780, (.80, -.10, 0)), (1868, (.80, -.10, 0)), (1918, (.50, 2.6, 0))], {1780: dict(E=(-.20, .46, -.30), D=(.36, .05, -.66), r=-48, cab=0), 1826: dict(E=(-.34, .56, -.16), ramp=7), 1864: dict(E=(-.44, .5), D=(.44, .6), ramp=5), 1872: dict(r=150), 1916: dict(SK, ramp=7)}, [(1780, 'feliz'), (1862, 'sorri'), (1926, 'duvida')], 1780, NQ, frente=mao_lata('E', lt), olhar=[(1780, (0, -.2, 1.5)), (1868, None), (1918, (-.6, 0, 1.0))])
    a = genro((-.10, -.16, 0), {1780: dict(E=(-.50, .5), D=(.44, .6), r=40, cab=0, wE=0), 1842: dict(D=(.52, .44, -.22), r=46, ramp=7), 1862: dict(D=(.40, .46, -.34)), 1878: dict(D=(-.10, .50, -.95), r=-20, inc=10, fr=14, ramp=7), 1893: dict(D=(.50, .70), inc=0, fr=0, r=30, cab=-4, ramp=6), 1910: dict(r=-6), 1920: dict(GK, ramp=7)}, [(1780, 'sorri'), (1862, 'feliz'), (1890, 'calmo'), (1906, 'esperto'), (1922, 'foco')], 1780, NQ, liE=_pincel_A, frente=junta(mao_broxa('E', lambda q: -20 - 68 * lisa((q - 1914) / 10.) + 14 * math.cos((q - NQ) * .30 + .4) * (q > 1914)), mao_lata('D', lambda q: 1861 <= q < 1894)), olhar=[(1780, (.9, 0, 1.4)), (1876, (-.4, -.7, .3)), (1893, (1.6, 8.6, 2.)), (1906, (1.2, -4.4, 1.6)), (1920, OLH)]); return a, b
def R1(Q, q): a, b = _R1(); (_frente(Q, q, a, b) if q > 1872 else (a.desenha(Q, q, frente=1.0), b.desenha(Q, q, frente=.8))); pingos(Q, q, lambda k: np.array(_pincel_A(k)) + [-.06, -.05, 0], 1924, NQ)
# ---------------------------------------------------------------- B1: that's not my house!
@uma
def _B1():
    K = {110: dict(E=(-.50, .30), D=(.62, -.10), r=-26, fr=-4)}; [K.update({a: dict(E=(-.66, -.20 if i % 2 else .10), D=(.82, -.12 if i % 2 else -.40), inc=4 if i % 2 else -3, fr=8 if i % 2 else 2, ramp=5)}) for i, a in enumerate(range(142, 180, 9))]; K[182] = dict(SK, ramp=5)
    return sogra((.50, 2.6, 0), K, [(110, 'bravo'), (141, dict(GR, s=(.03, 20))), (181, 'furia')], 110, 194, fala=(141, 180), olhar=[(110, None), (157, (2.0, 2.2, 1.9)), (176, None)])
def B1(Q, q): _B1().desenha(Q, q)
# ---------------------------------------------------------------- C1: stumps, suitcase
@uma
def _C1():
    a = genro((.98, 4.45, 0), {150: dict(E=(-.44, .8), D=(.44, .8), r=-34, cab=14, fr=12), 226: dict(E=(-.36, .36, -.30)), 268: dict(r=30, cab=0, fr=0, E=(-.44, .7)), 302: dict(E=(-.60, .05), D=(.60, .05), fr=-8, ramp=4), 322: dict(E=(-.44, .7), D=(.44, .7), cab=10)}, [(150, 'triste'), (268, 'duvida'), (300, 'susto'), (320, 'medo')], 150, 345, olhar=[(150, (.55, 4.2, .2)), (262, plano.anda_S), (304, (1.7, 3.2, .3)), (320, None)])
    b = sogra(plano.anda_S, {230: dict(E=(-.72, .74), D=(.44, .5), r=-60), 288: dict(E=(-.74, .30), ramp=5), 300: dict(E=(-.36, .05, -.66), r=-22, ramp=5), 309: dict(D=(.90, -.20), fr=6, ramp=5), 322: dict(D=(.90, -.06)), 332: dict(D=(.92, -.20))}, [(230, 'bravo'), (306, 'ordem'), (334, 'furia')], 230, 345); return a, b
def C1(Q, q): ordena(Q, q, list(_C1())[:2 if q > 244 else 1]); poeira(Q, q, (1.70, 3.0, .05), .5, plano.MALA, 8, vida=18, cor=('#9A9A5A', '#C8C486', '#F0ECC0'), alfa=.5)
# ---------------------------------------------------------------- D1: faster
def _pincel_D(q): v = .30 if q < 404 else .62; return (-.68, -.10, .86 + .24 * math.sin(q * .30 if q < 404 else 404 * .30 + (q - 404) * v))
@uma
def _D1(): return genro((-.04, -.20, 0), {310: dict(E=(-.6, .2), D=(.46, .70), wE=1, r=-14, fr=3, cab=2), 378: dict(r=-8, cab=-12, D=(.42, .44, .60), ramp=6), 403: dict(D=(.50, .60), r=-16, cab=4, fr=7, ag=.06, ramp=5)}, [(310, 'calmo'), (350, 'foco'), (380, dict(o='lido', b='linha', s=(.03, 16))), (403, dict(o='anel', b='grade', s=(.03, 18), pu=.026))], 310, 446, liE=_pincel_D, treme=.15, frente=junta(mao_broxa('E', lambda q: -88 + 16 * math.cos(q * .3)), lambda c, s, q: q > 404 and [suor(c, s, q + d, 404, 999, g) for d, g in ((0, 1), (11, -1))]), olhar=[(310, OLH), (376, (-5., -7., 5.5)), (402, OLH)])
def D1(Q, q):
    _D1().desenha(Q, q, frente=1.0); pingos(Q, q, lambda k: np.array(_pincel_D(k)) + [-.06, -.05, 0], 310, 446)
    if 374 < q < 408: k = lisa((q - 374) / 8.) * (1 - lisa((q - 399) / 8.)); Q.brilho(60., 170., 900., '#FFD88A', .75 * k)
# ---------------------------------------------------------------- E1: her favorite tree
FX, FY = FT
@uma
def _E1():
    t = plano.TAPA; K = {410: dict(E=(.44, .46, -.12), D=(.02, .56, -.02), r=-34, cab=10, inc=-6), 470: dict(cab=14), 505: dict(cab=0, inc=0, r=-50), t - 5: dict(D=(.10, .30, .40), ramp=4), t: dict(D=(-.52, .62, -.05), E=(-.40, .2, -.5), ramp=3), t + 12: dict(D=(.20, .50, .22), r=-46, fr=6, ramp=5), t + 20: dict(D=(.06, .54, .22)), t + 28: dict(D=(.24, .52, .24))}
    b = sogra((FX + .52, FY - 1.0, 0), K, [(410, dict(o='dorme', b='sorriso', s=(-.03, -4))), (502, 'bravo'), (t - 4, GR), (t + 10, 'ordem')], 410, 560, olhar=[(410, None), (500, (3.3, 4.8, 1.3))])
    a = genro([(410, (2.65, 4.35, 0)), (470, (2.65, 4.35, 0)), (500, (3.30, 4.50, 0))], {410: dict(E=(-.44, .7), D=(.44, .5), r=26), 486: dict(D=(.56, .40, -.02), fr=6), t: dict(D=(.78, -.46), fr=-10, ramp=3), t + 10: dict(E=(-.40, -.30), D=(.40, -.30), fr=-6, ramp=5)}, [(410, 'esperto'), (t, 'susto'), (t + 14, 'medo')], 410, 560, frente=mao_broxa('D', lambda q: 78, lambda q: q < t), olhar=[(410, (4.6, 3.2, 1.2))]); return a, b
def E1(Q, q):
    t = plano.TAPA; ordena(Q, q, list(_E1()))
    if 448 < q < 500:
        for j in range(3):
            u = (q - 448 - j * 15) / 34.
            if 0 < u < 1: p, z, f = proj(q, (FX + .15 + .18 * math.sin(u * 5 + j), FY - .6, 1.55 + .75 * u)); Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.scale(f / z * .11 * salta(u * 20), f / z * .11 * salta(u * 20)), coracao(c, 0, 0, 1.), c.restore()), alfa=min(1, (1 - u) * 3))
    if t <= q < t + 9: p, z, f = proj(q, (3.86, 4.75, 1.28)); Q.estrela(float(p[0]), float(p[1]), f / z * .55 * (1 - (q - t) / 9.), '#FFF2B0', 1., (q - t) * 14, 8, .05)
    if t <= q < t + 30: u = (q - t) / 30.; p, z, f = proj(q, (3.9 - 2.4 * u, 4.7, 1.3 + 2.6 * u - 4.4 * u * u)); Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.scale(f / z * .62, f / z * .62), broxa(c, 0, 0, 78 - (q - t) * 26), c.restore()))
# ---------------------------------------------------------------- F1: sunny days, freezing nights
@uma
def _F1():
    K = {520: dict(E=(-.44, .7), D=(.44, .7), r=8), 594: dict(E=(-.74, .0), D=(.74, .0), cab=-9, r=-4, ramp=7), 620: dict(E=(-.44, .5), D=(.44, .5), cab=0), 630: dict(E=(.16, .30, -.30), D=(.16, .30, -.30), ag=.10, cab=6, ramp=6)}; K[580] = dict(E=(.16, .30, -.30), D=(.16, .30, -.30), ag=.08, ramp=4)
    return genro((2.48, 1.15, 0), K, [(520, 'calmo'), (579, MED), (593, dict(o='dorme', b='sorriso', s=(-.03, -4))), (628, MED)], 520, 674, treme=.0, frente=junta(cachecol(), lambda c, s, q: q > 632 and _gelo_n(c, s, lisa((q - 632) / 14.))), olhar=[(520, None)])
def _gelo_n(c, s, k):
    x = (s.p.vira or 0) * 1.1; c.save(); c.rotate(s.p.ang or 0); g = pol([(x - .045, .12), (x + .045, .12), (x, .12 + .26 * k)]); c.drawPath(g, F('#CFE8FF')); c.drawPath(g, S(.022)); c.restore()
def F1(Q, q):
    d = plano.dia_F(q); a = _F1(); a.treme = .9 * (1 - d); pinta_luz(Q, q, [a], lambda x: tom(.45 + .55 * d)); neve(Q, q, (-1, 6, 0, 8, .2, 5), 90, 4, '#FFFFFF', .020, .020)
    if d < .5: vapor_boca(Q, q, a)
def vapor_boca(Q, q, a, dx=.18):
    if a.p.nuca or a.p.costas: return
    for j in range(3):
        u = ((q + j * 9) % 27) / 27.; p = na_cabeca(a, .10 + dx * 2.2 * u, .26 - .18 * u); k = a.m.D; Q.pinta(lambda c: c.drawPath(el(float(p[0]), float(p[1]), k * (.05 + .13 * u), k * (.04 + .10 * u)), F('#E8F0FF', .55 * (1 - u))))
# ---------------------------------------------------------------- G1: bang!
CAM = (-.30, 1.55)
@uma
def _G1():
    b, f = plano.BANG_G, plano.CAI_G
    def P(q):
        if q < b: return (-.75, 1.50, .30)
        t = (q - b) / float(f - b)
        return (-.75 + .85 * min(t, 1.), 1.50 + .95 * lisa((t - .25) / .75), .30 + 3.1 * t * (1 - t) - .95 * t if t < 1 else -.65)
    return sogra_n(P, {b - 30: dict(E=(-.5, .2), D=(.5, .2), r=0), b + 1: dict(E=(-.70, -.56), D=(.70, -.56), inc=0, pula=0, ramp=3), b + 12: dict(E=(-.78, -.10), D=(.78, -.40), inc=16), b + 20: dict(E=(-.70, -.50), D=(.80, .0), inc=30)}, [(b - 30, 'susto'), (b, GR)], b - 30, 774, sombra=0, pes='livre', anda=False)
def _dorme_S(Q, q):
    b = math.sin(q * .09); p = D(ang=-24 + 2.5 * b, vira=.04, sobe=.02, q=q, cara=dict(o='dorme', b='bico' if math.sin(q * .09) > .2 else 'sorriso', s=(-.02, -4, -.02, -4), g=(0, 0)), reb=(1, 1, 0, 1))
    def f(c): cabeca(c, D(EL['sogra_n'], bigode=None), p)
    sprite(Q, q, (-1.02, 1.42, .98), .62, f, (-1.2, 1.2, -1.2, 1.2), sombra=0)
def G1(Q, q):
    b, f = plano.BANG_G, plano.CAI_G
    if q < b: _dorme_S(Q, q); zzz(Q, q, (-.80, 1.3, 1.35), 640, b - 2); return
    if q < f + 2: _G1().desenha(Q, q)
    if q >= f:
        k = salta(q - f, .6, .3, .5); sprite(Q, q, (.10, 2.35, .36 + .34 * k), .92, lambda c: pernas_s(c, q / 30.), (-1.4, 1.4, -1.6, .6), sombra=0, frente=.0); poeira(Q, q, (.10, 2.3, .6), .8, f, 9, vida=20, cor=('#B8A8D8', '#DCD2F0', '#FFFFFF'), alfa=.45)
    if b <= q < b + 7: Q.pinta(lambda c: c.drawRect(skia.Rect.MakeLTRB(0, 0, 1080, 1920), F('#FFF6DC')), alfa=.55 * (1 - (q - b) / 7.))
# ---------------------------------------------------------------- H1: four bangs at the neighbor's
@uma
def _H1():
    h = plano.BANG_H; K = {740: dict(E=(-.46, .4), D=(.70, .16), r=14, cab=0)}
    for i, a in enumerate(h): K[a] = dict(E=(-.60, -.46), D=(.80, -.10), pula=.30, ag=-.05, r=(-34, 36, -34, 20)[i], ramp=3); K[a + 5] = dict(pula=0, ag=.14, E=(-.44, .0), D=(.74, .12), ramp=4)
    K[846] = dict(E=(-.30, .30, -.10), D=(.72, .12), r=0, ag=.22, cab=6, ramp=6)
    return viz_n([(740, (-1.15, .15, 0)), (774, (-1.45, .55, 0)), (798, (-1.75, .75, 0))], K, [(740, 'duvida'), (h[0], 'susto'), (h[0] + 6, 'confuso'), (h[1], 'susto'), (h[2], GR), (845, MED)], 740, 872, frente=candeia('D'), treme=.3, olhar=[(740, (-3.5, -1, 1.5)), (h[0], (-4, -1, 1.9)), (h[1], (1.5, -1, 1.9)), (h[2], (-4, -1, 1.9)), (845, None)])
COPAS = [(-3.5, 2.6), (-1.15, 1.7), (-4.9, 6.0), (-.6, 8.2)]
def H1(Q, q):
    a = _H1()
    for (x, y), b in zip(COPAS, plano.BANG_H): neve_cai(Q, q, (x, y, 2.4), b, 15, 3, .10, 1.0); poeira(Q, q, (x, y, 2.3), 1.1, b, 8, vida=22, cor=('#A8B4E8', '#D8E0FA', '#FFFFFF'), alfa=.5)
    for b in plano.BANG_H:
        if b <= q < b + 4: Q.pinta(lambda c: c.drawRect(skia.Rect.MakeLTRB(0, 0, 1080, 1920), F('#FFF0C8')), alfa=.22 * (1 - (q - b) / 4.))
    pinta_luz(Q, q, [a], lambda x: NT((.20, .13, .02), .62)); vapor_boca(Q, q, a)
# ---------------------------------------------------------------- I1: twenty
@uma
def _I1():
    K = {840: dict(E=(-.16, .36, .0), D=(.16, .36, .0), r=-10, ag=.06)}
    for i, a in enumerate(plano.BANG_I): K[a] = dict(ag=.20, cab=8 if i % 2 else -8, E=(-.28, -.16), D=(.28, -.16), ramp=3); K[a + 3] = dict(ag=.08, ramp=3)
    K[928] = dict(E=(-.34, .30), D=(.30, .34, .36), ag=0, cab=0, r=4, ramp=6); K[946] = dict(D=(.62, -.50), E=(.36, .05, -.66), fr=8, ramp=5); K[958] = dict(D=(.66, -.38), fr=4)
    return sogra_n((.66, 1.20, 0), K, [(840, MED), (926, 'duvida'), (944, 'furia')], 840, 974, treme=.4, frente=mao_frig('D', lambda q: 14 + 5 * math.sin(q * .3), lambda q: q >= 940), olhar=[(840, (1.05, 2.6, 1.7)), (884, None), (900, (1.05, 2.6, 1.7)), (924, None)])
def I1(Q, q):
    [Q.pinta(lambda c: c.drawRect(skia.Rect.MakeLTRB(0, 0, 1080, 1920), F('#FFF0C8')), alfa=.16 * (1 - (q - b) / 3.)) for b in plano.BANG_I if b <= q < b + 3]
    _I1().desenha(Q, q); titulo(Q, q, 895, 926, '20', xy=(820, 420), t=230)
# ---------------------------------------------------------------- J1, J2: the hunt
@uma
def _J1():
    t = plano.POTE_J; up = lambda q: (1.70 - .0, 6.0, 1.72 + .0)
    K = {940: dict(E=(-.66, -1.10), D=(.66, -1.10), r=-4, cab=0), t - 16: dict(E=(-.66, -1.14), D=(.66, -1.14), ramp=6), t - 1: dict(E=(-.66, -.66), D=(.66, -.66), ag=.10, ramp=14), t + 9: dict(E=(-.40, .2, -.5), D=(.60, .10), ag=0, r=-14, ramp=6), t + 20: dict(D=(.66, -.10), fr=5)}
    return sogra_p((1.74, 5.72, 0), K, [(940, 'bravo'), (t - 2, dict(o='fecho', b='linha', s=(.02, 14))), (t + 8, 'furia')], 940, 1034, frente=mao_frig('D', lambda q: 16, lambda q: q >= t + 7), olhar=[(940, None)])
def J1(Q, q):
    a = _J1(); pinta_luz(Q, q, [a], lambda x: NT((.26, .16, .0), .66)); vapor_boca(Q, q, a); t = plano.POTE_J
    if t <= q < t + 9: p = na_cabeca(a, .0, -.66); Q.estrela(float(p[0]), float(p[1]), a.m.D * .9 * (1 - (q - t) / 9.), '#FFF2B0', 1., (q - t) * 14, 8, .05)
@uma
def _J2():
    K = {1005: dict(E=(-.50, .10), D=(.56, .0), r=44, fr=12, cab=-4, ag=.10), 1052: dict(r=0, fr=-4, E=(-.46, .55), D=(.50, .10), ag=.04, ramp=7), 1066: dict(r=-30, cab=6), 1080: dict(r=26, cab=-6)}
    return sogra_p([(1005, (2.70, 4.55, 0)), (1054, (4.16, 5.0, 0))], K, [(1005, 'foco'), (1056, 'duvida'), (1078, 'medo')], 1005, 1097, frente=mao_frig('D', lambda q: 62 - 48 * lisa((q - 1046) / 10.)), olhar=[(1005, (5.2, 3.4, 1.4)), (1054, None), (1066, (2.4, 3.6, 1.3)), (1080, (6.4, 3.6, 1.3))])
def J2(Q, q): a = _J2(); pinta_luz(Q, q, [a], lambda x: NT((.06, .05, .08), .62)); vapor_boca(Q, q, a)
@uma
def _K1():
    b = plano.BANG_K; K = {1060: dict(E=(-.44, .50), D=(.72, .02), r=6, ag=.04), 1098: dict(r=-26, cab=5), 1114: dict(r=24, cab=-5), 1126: dict(r=0, cab=0, ag=.10), b: dict(E=(-.80, -.60), D=(.80, -.60), pula=.62, ag=-.06, fr=8, ramp=3), b + 10: dict(pula=0, ag=.18, ramp=5), b + 17: dict(E=(-.74, -.30), D=(.74, -.36), ag=0, ramp=5), b + 30: dict(E=(.10, .40, -.20), D=(.66, -.10), cab=8)}
    return sogra_p((4.16, 5.0, 0), K, [(1060, MED), (b, GR), (b + 26, 'medo')], 1060, 1186, treme=.25, frente=mao_frig('D', lambda q: 14 + (30 * math.sin((q - b) * .6) * math.exp(-(q - b) * .08) if q > b else 0)), olhar=[(1060, None), (1098, (2.4, 3.6, 1.3)), (1114, (6.4, 3.6, 1.3)), (1126, None)])
def K1(Q, q):
    b = plano.BANG_K; a = _K1(); k = plano.brilha(q, [b], 5.); farpas(Q, q, (FX, FY - .25, 1.0), b, 14, 3)
    pinta_luz(Q, q, [a], lambda x: NT((.10 + .3 * k, .08 + .22 * k, .10), .62)); farpas(Q, q, (FX, FY - .8, 1.2), b, 18, 5); [neve_cai(Q, q, (FX + dx, FY - .5, 2.7), b + d, 14, 4 + d, .11, .9) for dx, d in ((-.9, 0), (.9, 2), (0, 5))]
    if q < b: vapor_boca(Q, q, a)
    if b <= q < b + 8: Q.pinta(lambda c: c.drawRect(skia.Rect.MakeLTRB(0, 0, 1080, 1920), F('#FFF6DC')), alfa=.75 * (1 - (q - b) / 8.))
@uma
def _L1():
    K = {1150: dict(E=(.14, .40, -.10), D=(.62, .30), r=0, inc=-4)}; K[1182] = dict(D=(.34, -.28), inc=-12, fr=-8, ramp=6); K[1196] = dict(inc=9, cab=10, ramp=8); K[1208] = dict(inc=-9, cab=-12, ramp=8)
    return sogra_p((4.02, 3.7, 0), K, [(1150, MED), (1178, GR), (1213, dict(o='fecho', b='onda', s=(-.04, -22)))], 1150, 1227, fala=(1178, 1213), treme=.3)
def L1(Q, q): a = _L1(); pinta_luz(Q, q, [a], lambda x: NT((.08, .07, .09), .66))
# ---------------------------------------------------------------- M1: only her tree
SENTA = 1.06 * .62 - .15
@uma
def _M1():
    d = SENTA; b = sogra_p((4.74, 4.0, -d), {1195: dict(E=(.16, .36, -.16), D=(.30, .10, .46), r=-8, inc=-10, cab=-10, pE=(-.24, -(d / .62 + .02)), pD=(.24, -(d / .62 + .02))), 1262: dict(cab=-14), 1292: dict(D=(.50, .40), cab=0, inc=0, r=-30, ramp=7), 1310: dict(E=(-.50, .30), cab=-6)}, [(1195, dict(o='fecho', b='triste', s=(-.04, -22))), (1268, dict(o=('fecho', 'anel'), b='linha', s=(-.02, -14), pu=.026)), (1292, 'confuso'), (1312, 'uau')], 1195, 1354, chao=0., anda=False, sombra=.3, olhar=[(1195, None), (1292, (2.9, 2.6, 1.7))])
    a = genro_n(plano.corre_M, {1195: dict(E=(-.60, -.10), D=(.76, .12), r=30, fr=12), 1262: dict(E=(-.48, .30), D=(.72, .14), fr=4, r=20, ramp=6), 1284: dict(D=(.84, .0), r=26, cab=-4, ramp=7), 1312: dict(E=(-.52, .0))}, [(1195, 'susto'), (1262, 'duvida'), (1286, 'susto')], 1195, 1354, frente=candeia('D', halo=1.), olhar=[(1195, (4.6, 2.9, .6)), (1280, (5.0, 3.0, 1.6))]); return a, b
def M1(Q, q): a, b = _M1(); pinta_luz(Q, q, [a, b], lambda x: NT((.28, .17, .02) if x is a else (.16, .11, .04), .64)); vapor_boca(Q, q, a)
# ---------------------------------------------------------------- N1: cracked and perfect
@uma
def _N1():
    v = viz_d((-2.15, .85, 0), {1320: dict(E=(-.44, -.34), D=(.44, -.34), r=40, cab=0), 1362: dict(r=-30, cab=8), 1386: dict(r=36, cab=-6), 1408: dict(E=(-.64, .1), D=(.64, .1), r=10, ramp=6)}, [(1320, 'susto'), (1384, GR), (1408, 'triste')], 1320, 1492, olhar=[(1320, (-1.15, 1.7, 1.)), (1362, (-3.5, 2.6, 1.)), (1386, (-1.15, 1.7, 1.))])
    a = genro((1.42, .95, 0), {1320: dict(E=(-.44, .7), D=(.5, .2), r=-10), 1444: dict(D=(.62, .05), E=(.36, .05, -.66), r=6, ramp=6), 1460: dict(D=(.66, -.10))}, [(1320, 'sorri'), (1446, 'orgulho')], 1320, 1492, frente=cachecol())
    b = sogra_p((3.02, .85, 0), {1320: dict(E=(-.44, .6), D=(.44, .6), r=-20), 1440: dict(E=(.60, .36, -.10), D=(.50, .30), r=-24, fr=5), 1462: dict(E=(.30, .30, .24), D=(.44, .6), r=-16, cab=-6, fr=0, ramp=6)}, [(1320, 'confuso'), (1462, 'uau')], 1320, 1492, olhar=[(1320, (1.6, -.6, .9)), (1464, (1.6, .2, 1.5))]); return v, a, b
def N1(Q, q): ordena(Q, q, list(_N1())[:1] if q < 1400 else list(_N1()))
# ---------------------------------------------------------------- O1, P1: what the sun does to bark
def O1(Q, q):
    d = plano.dia_O(q); r = plano.RASGA_O; s = lisa((q - 1490) / 10.) * d; sx, sy = 205, 300 + 330 * (1 - d) ** 1.5
    if d > .02: brilho_sol(Q, q, (sx, sy), 130, .5 * d); sol_w(Q, q, (sx, sy), 128, 'ri')
    [raio_sol(Q, q, (sx + 120 + 20 * i, sy + 70 + 60 * i), (455 - 20 * i, 590 + 130 * i), 1500 + 5 * i, 15, alfa=d) for i in range(2) if q < 1549]
    P = (-1.25, 1.30, 1.50); k = plano.racha_O(q)
    if q < 1549: cara_t(Q, q, P, .34, 'sorri', 0.)
    elif q < r: cara_t(Q, q, P, .34, 'medo', -.9 * lisa((q - 1549) / 8.) if q < 1562 else None, treme=5 * lisa((q - 1560) / 12.))
    else: p, z, f = proj(q, P); cara_t(Q, q, P, .34, 'uau', None, abre=f / z * k * 1.40 + 1, gira=math.degrees(k)); farpas(Q, q, (-1.25, 1.1, 1.5), r, 20, 7)
    if d < .6: neve(Q, q, (-4, 2, -1, 6, .2, 4), 70, 6, '#DCE8FF', .016, .020)
def O2(Q, q):
    t = plano.RASGA_O2; k = lisa((q - t) / 4.) * 1.0; b = (.05 * math.sin((q - t) * 1.1) * math.exp(-(q - t) * .12) if q > t else -.06 * lisa((q - 1606) / 11.))
    sprite(Q, q, (-1.72, .7, 0), .82, lambda c: (c.save(), c.scale(1 - b * .5, 1 + b), traseiro(c, q, k), c.restore()), (-1.2, 1.2, -2.4, .3))
    if t <= q < t + 9: p, z, f = proj(q, (-1.72, .6, 1.12)); Q.estrela(float(p[0]), float(p[1]), f / z * .8 * (1 - (q - t) / 9.), '#FFF2B0', 1., (q - t) * 14, 9, .05)
def P1(Q, q):
    bate = 1690; sx, sy = 205, 330; brilho_sol(Q, q, (sx, sy), 130, .5); sol_w(Q, q, (sx + (6 * math.sin(q * 1.9) if q > bate + 12 else 0), sy), 128, 'ri' if q < bate + 10 else 'susto')
    raio_sol(Q, q, (sx + 105, sy + 110), (590, 640), 1660, 15)
    if q > bate: raio_sol(Q, q, (610, 590), (sx + 165, sy + 20), bate, 15, '#FFFFFF')
    if bate <= q < bate + 10: Q.estrela(600., 620., 190 * (1 - (q - bate) / 10.), '#FFF2B0', 1., (q - bate) * 14, 8, .05)
    cara_t(Q, q, (-.95, -.15, 1.46), .34, 'dorme' if q < 1716 else 'sorri', 0. if q > 1716 else None)
# ---------------------------------------------------------------- Q1: paint me too
@uma
def _Q1():
    PB = lambda q: (.72, -.02, .72 + .16 * math.sin(q * .42) + .36 * lisa((q - 1750) / 50.))
    b = sogra_b((.16, .32, 0), {1715: dict(E=(-.66, -.60), D=(.66, -.60), r=0, cab=0), 1762: dict(E=(-.72, -.50), D=(.72, -.56), cab=7), 1784: dict(E=(-.66, -.62), D=(.66, -.62), cab=-7)}, [(1715, 'orgulho'), (1782, RI)], 1715, 1823, frente=junta(OCU, lambda c, s, q: [graveto(c, *mao_de(s, l), a) for l, a in (('E', -24), ('D', 24))]))
    a = genro((1.30, -.10, 0), {1715: dict(E=(-.6, .2), D=(.46, .66), wE=1, r=-20, fr=2), 1776: dict(r=-14, cab=6)}, [(1715, 'foco'), (1774, 'confuso'), (1796, 'sorri')], 1715, 1823, liE=PB, frente=junta(cachecol(), mao_broxa('E', lambda q: -84 + 14 * math.cos(q * .42))), olhar=[(1715, (.2, -1.6, .9)), (1774, None)]); return a, b
def Q1(Q, q): CTX['q'] = q; ordena(Q, q, list(_Q1()))
