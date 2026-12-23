# cena2d.py : the 2D characters and drawn effects, one function per scene
from elenco2d import *
from plano import robo_A, robo_B, robo_C, NESS_A
def luzrobo(Q, q, R, s, comp, r, alfa=.46):
    P, rot = R; d = eixo_x(rot); feixe2d(Q, q, np.array(P) + d * 1.62 * s, d, comp, r, alfa)
PX_A = lambda q: np.array([-.52 + .010 * max(0, q - 44) * -4.2, .55, 5.62 + .05 * math.sin(q * .13) + .012 * max(0, q - 44)])
def _peixes_A(Q, qr, q):
    """the same little fish ends the video and starts it"""
    if q < -14: nada(Q, qr, PX_A(0) + [0, 0, .03 * math.sin(q * .08)], .24, 1, 4 * math.sin(q * .07), olho_='fecho', boca_='onda', nada=.25, t=q / 30.)
    elif q < 44: nada(Q, qr, PX_A(q), .24, 1, -4, olho_='anel', g=(.5, -.6), pu=.022, boca_='o', nada=1.2, t=q / 30., sobr_=(-.03, -10))
    elif q < 90: nada(Q, qr, PX_A(q), .24, -1, -10, olho_='anel', g=(.2, 0), pu=.020, boca_='grito', nada=4., t=q / 30.)
def rosinha(Q, qr, q): nada(Q, qr, (1.45 - .012 * q, 2.6, 4.75 + .04 * math.sin(q * .15)), .26, -1, 6, cor=ROSAP, olho_='anel', g=(-.4, -.6), pu=.024, boca_='o', nada=1.6, t=q / 30.)
def A(Q, q):
    neve(Q, q, (-3.5, 3.5, -.6, 6, 2.5, 10), 110, 2); luzrobo(Q, q, robo_A(q), .44, 3.6, .95); _peixes_A(Q, q, q)
    rosinha(Q, q, q)
CONV = lambda x, y: (lambda q: (.15 + x, y, .855 + .04 * math.sin(q * .11)))
@uma
def _B():
    a = Ator('cient', [(68, (0, 0, 0))], {68: dict(E=(-.40, .22), D=(.44, .8), r=6), 82: dict(D=(.72, -.56), r=16), 90: dict(D=(.80, -.36)), 97: dict(D=(.70, -.60)), 106: dict(D=(.42, .6), r=-30, inc=-6), 116: dict(inc=-12, cab=-6)}, [(68, 'sorri'), (80, 'feliz'), (104, 'esperto')], 68, 150, U=.52, sem=2, base=CONV(-1.05, 1.10), sombra=0, frente=tem_caneca('E'))
    b = Ator('cient2', [(68, (0, 0, 0))], {68: dict(E=(-.72, -.10), D=(.10, .2), r=-34), 96: dict(E=(-.80, -.30), inc=-5), 104: dict(E=(-.62, .30), inc=-12, ramp=3)}, [(68, 'foco'), (100, 'feliz')], 68, 150, U=.50, sem=5, base=CONV(-2.35, 1.20), sombra=0); return [b, a]
def B(Q, q):
    P, rot = robo_B(q); luzrobo(Q, q, (P, rot), .44, 3.2, .8, .30 + .25 * plano.lisa((q - 130) / 50))
    if q < 150: pinta(Q, q, _B())
    espirro(Q, q, (-3.45, -.75, .0), 123, .9, 30, 3); bolhas(Q, q, lambda a: np.array(robo_B(a)[0]) + [-.3, -.1, .2], 126, 205, 44, 5, .22, 1.7, 30, .05)
    titulo(Q, q, 82, 120, 'LOCH NESS', xy=(540, 300), t=150); medida(Q, q, (1.45, -.3, 0.), (1.45, -.3, -13.5), 126, 184, '700+ FT', t=112, lado=-1)
    if q >= 188:
        k = salta(q - 188, .9, .35, .55) * 1050; x, y = 760, 520
        def f(c):
            c.save(); c.translate(x, y); c.rotate(5 * math.sin(q * .16)); OB.caneca(c, 0, 0, max(k, 1.), 0, 1.)
            for j in (-1, 0, 1): c.drawPath(cur([(j * 60, -210), (j * 60 + 26 * math.sin(q * .2 + j), -260), (j * 60 - 22 * math.sin(q * .2 + j), -310), (j * 60 + 10, -350)]), S(16, '#FFFFFF', .75 * min(1, max(0, (q - 192) / 6))))
            c.restore()
        Q.pinta(f)
def C(Q, q):
    neve(Q, q, (-9, 12, -1.6, 8, 0, 9), 230, 4); luzrobo(Q, q, robo_C(q), .62, 4.6, 1.15, .42)
    bolhas(Q, q, lambda a: np.array(robo_C(a)[0]) - eixo_x(robo_C(a)[1]) * 1.0, 195, 352, 40, 9, .10, 1.3, 30, .045)
    if q < 300:   # one fish has already seen what is behind the robot
        x = -4.6 + .044 * (q - 195); nada(Q, q, (x, .35, 1.62 + .012 * (q - 195) + .05 * math.sin(q * .15)), .30, 1, -5, olho_='anel', g=(-.7 if q < 238 else .5, -.5), pu=.022, boca_='onda' if q < 238 else 'o', nada=1.6, sobr_=(-.03, -12))
    for j in range(5): nada(Q, q, (-1.0 + 1.3 * j - .030 * (q - 195), 4.6 + .5 * (j % 3), 5.0 + .5 * ((j * 2) % 3) + .1 * math.sin(q * .1 + j)), .26, -1, 0, cor=PRATA, olho_='ponto', boca_='reta', nada=1.5)
    if 262 <= q < 336:
        n = int(round(400 + 190 * plano.lisa((q - 262) / 40))); k = salta(q - 262, .7, .35, .55); al = min(1, (336 - q) / 6.); Q.pinta(lambda c: (c.save(), c.translate(540, 330), c.scale(k, k), letra(c, f'-{n} FT', 0, 0, 165, '#FFD23E'), c.restore()), alfa=al)
    exclama(Q, q, (4.6, 1.6, 6.5), 338, dur=30, esc=1.5)
# ---- sonar picture on the monitor
SIL = [(-1.02, -.02), (-.86, -.03), (-.62, -.10), (-.30, -.16), (.02, -.17), (.26, -.13), (.42, -.17), (.52, -.32), (.56, -.50), (.60, -.60), (.72, -.62), (.90, -.55), (.88, -.49), (.72, -.49), (.69, -.42), (.68, -.24), (.60, -.02), (.42, .09), (.10, .12), (-.30, .10), (-.66, .05), (-.88, .02)]
@lru_cache(None)
def _ruido_s():
    r = random.Random(7); return [(r.uniform(-1.2, 1.2), r.uniform(-.7, .7), r.uniform(.006, .030), r.random()) for _ in range(900)]
def sonar(c, q):
    R = skia.Rect.MakeLTRB(-1.2, -.70, 1.2, .70); c.save(); c.clipRect(R, doAntiAlias=True); c.drawRect(R, cheio('#7A3E0E', 1, gl((0, -.7), (0, .7), ['#4A2208', '#9A5416', '#C4752A', '#7A3E0E'], [0, .4, .7, 1])))
    for x, y, k, a in _ruido_s(): c.drawPath(el(x, y, k * 2.2, k * .55), cheio('#FFC46A' if a > .45 else '#2A1004', .22 + .3 * abs(a - .45)))
    som = cur([(x * 1.0 + .10, y * .62 + .30) for x, y in SIL], True, .7); c.drawPath(som, cheio('#140600', .92)); g = cur(SIL, True, .7); u = min(1, max(0, (q - 346) / 22.)); c.save(); c.clipRect(skia.Rect.MakeLTRB(-1.2, -.7, -1.2 + 2.4 * u, .7)); c.drawPath(g, cheio('#FFE08A', 1, gl((0, -.6), (0, .15), ['#FFF8D0', '#FFD25A', '#E8912A'], None))); c.drawPath(g, S(.018, '#FFF6C8')); c.restore()
    xs = -1.2 + 2.4 * ((q - 346) % 66) / 44.; c.drawRect(skia.Rect.MakeLTRB(xs - .16, -.7, xs, .7), cheio('#FFF0B0', 1, gl((xs - .16, 0), (xs, 0), [('#FFF0B0', 0.), ('#FFF0B0', .55)], None))); [c.drawLine(-1.2, y, 1.2, y, S(.004, '#2A1004', .35)) for y in np.arange(-.7, .7, .04)]
    if q >= 356:   # 30 ft ruler
        k = min(1, (q - 356) / 12.); x1 = -1.02 + 1.92 * k
        for w, cr in ((.052, '#1A1420'), (.026, '#FFFFFF')): c.drawLine(-1.02, .33, x1, .33, S(w, cr)); [c.drawLine(e, .27, e, .39, S(w, cr)) for e in (-1.02, x1)]
        letra_m(c, '30 FT', -.06, .50, .26 * max(.01, salta(q - 362, .9, .35, .5)), '#FFD23E')
    if q >= 401:
        k = min(1, (q - 401) / 8.); A_ = np.linspace(-2.2, -2.2 + 6.7 * k, max(4, int(40 * k))); g = cur([(.66 + .32 * math.cos(a) * (1 + .03 * i / 40), -.36 + .33 * math.sin(a)) for i, a in enumerate(A_)]); c.drawPath(g, S(.058, '#1A1420')); c.drawPath(g, S(.034, '#FF3B2E'))
    c.restore()
@uma
def _D():
    a = Ator('cient', [(342, (.92, .95))], {342: dict(E=(-.44, .6), D=(.44, .8), r=-158), 401: dict(E=(-.72, -.34), r=-150, inc=4), 420: dict(E=(-.44, .5)), 429: dict(r=14, E=(-.62, -.40), D=(.62, -.40), ramp=4), 444: dict(E=(-.70, -.02), D=(.70, -.02), inc=3), 456: dict(E=(-.60, .2), D=(.60, .2))}, [(342, 'foco'), (428, 'susto'), (434, dict(c='fala', o='anel', pu=.020, s=(-.06, -12))), (455, 'susto')], 342, 466, U=.58, sem=2, fala=(433, 457), olhar=[(342, (.3, 2.3, 1.9)), (427, None)])
    b = Ator('cient2', [(342, (-.98, 1.05))], {342: dict(E=(-.44, .8), D=(.40, .6), r=160), 360: dict(D=(.74, -.30)), 392: dict(D=(.42, .5)), 424: dict(r=-20, E=(-.36, -.24), D=(.36, -.24), ramp=5), 446: dict(cab=6, inc=-3)}, [(342, 'sorri'), (400, 'uau'), (424, 'susto')], 342, 466, U=.55, sem=6, olhar=[(342, (-.2, 2.3, 1.9)), (423, None), (440, (.92, .95, 1.6))]); return [a, b]
def D(Q, q):
    parede(Q, q, (0, 2.315, 1.98), 1., lambda c: sonar(c, q), (-1.25, 1.25, -.75, .75), vol=False, frente=.0); pinta(Q, q, _D())
@uma
def _E():
    a = Ator('oper', [(448, (-.62, 1.15)), (490, (-.62, 1.15)), (512, (-2.6, .9))], {448: dict(D=(.60, -.10), E=(-.44, .8), r=26), 468: dict(D=(.52, -.42)), 474: dict(D=(.74, .02), ramp=3), 480: dict(D=(.50, -.42)), 486: dict(D=(.74, .02), ramp=3), 494: dict(D=(.44, .4), r=0)}, [(448, 'foco'), (474, 'duvida'), (488, 'confuso'), (498, 'susto')], 448, 546, U=.58, sem=3, frente=martelo_m())
    T = [a]
    for i, (n_, x, y) in enumerate((('riso3', -1.28, -.35), ('marrom2', 1.62, -.25), ('verm', -2.05, .55), ('riso1', 2.35, .6))): s_ = 1 if x > 0 else -1; T.append(Ator(n_, [(448, (x + 1.6 * s_, y)), (496, (x + 1.6 * s_, y)), (512 + 2 * i, (x, y), 'freio')], {448: dict(E=(-.20, .10), D=(.20, .10), r=150 * s_), 512 + i * 2: dict(E=(-.17, -.28), D=(.17, -.28), r=128 * s_), 526 + i * 3: dict(inc=-6, cab=4)}, [(448, 'uau'), (516, 'feliz')], 448, 546, U=.58, sem=i * 3 + 2, frente=maquina(), olhar=[(448, (.3, 1.4, 4.))]))
    return T
FL_E = {(-1.28, -.35): (513, 525, 538), (1.62, -.25): (517, 531, 543), (-2.05, .55): (520, 535), (2.35, .6): (515, 528, 541)}
def E(Q, q):
    if q >= 500: [feixe2d(Q, q, P, d, 4.6, .95, .22 * min(1, (q - 500) / 5.), '#FFF0C0', .16) for P, d in (((-2.05, 1.35, 2.75), (.60, .10, .62)), ((2.72, 1.15, 2.65), (-.62, .10, .62)))]
    pinta(Q, q, _E())
    for a in (475, 487): poeira(Q, q, (.02, 1.05, 1.85), .28, a, 6, vida=16, cor=('#E8D8C0', '#FFFFFF')); numero(Q, q, (-.80, .95, 2.55), a, 'KNOCK!', 100, q1=a + 11)
    for (x, y), L_ in FL_E.items(): clarao(Q, q, (x + (.12 if x < 0 else -.12), y - .05, 1.62), L_, 360)
    titulo(Q, q, 510, 546, 'MOVIE STAR', xy=(540, 235), t=140); confete(Q, q, 512, (.3, 1.6, 4.4), 80, esp=(3.2, 1.2))
@uma
def _F():
    a = Ator('marrom2', [(528, (-1.02, .55))], {528: dict(D=(.40, .55), E=(-.44, .8), r=22), 618: dict(D=(.66, -.28), r=12, ramp=7), 632: dict(D=(.66, -.20), inc=3), 640: dict(D=(.64, -.32), inc=-2)}, [(528, 'sorri'), (616, 'fala'), (632, 'feliz')], 528, 659, U=.60, sem=1, frente=claquete('SCENE 1', lambda q: plano.lisa((q - 627) / 5)), olhar=[(528, (0, 5.6, 2.5)), (612, None)])
    K = {528: dict(D=(.62, -.50), E=(-.44, .5), r=150)}; [K.update({k: dict(D=(.70, .05), ramp=3), k + 6: dict(D=(.56, -.52), ramp=5)}) for k in range(536, 655, 13)]
    b = Ator('oper', [(528, (-2.75, 4.0))], K, [(528, 'foco'), (590, 'uau'), (612, 'feliz')], 528, 659, U=.60, sem=4, frente=martelo_m())
    K = {528: dict(D=(.60, -.42), E=(-.44, .8), r=-150)}; [K.update({k: dict(D=(.66, .10)), k + 9: dict(D=(.58, -.55))}) for k in range(534, 655, 18)]
    c = Ator('ruiva', [(528, (1.25, 4.1))], K, [(528, 'sorri'), (607, 'susto'), (618, 'feliz')], 528, 659, U=.58, sem=8, frente=pincel('#3FA06E')); d = Ator('trab2', [(528, (-.55, 3.9)), (560, (.15, 4.0))], {528: dict(E=(-.6, -.5), D=(.6, -.5), r=170), 588: dict(E=(-.5, -.85), D=(.5, -.85)), 608: dict(pula=.22, ramp=4), 614: dict(pula=0, ramp=4), 622: dict(E=(-.62, -.7), D=(.62, -.7), r=20)}, [(528, 'foco'), (592, 'uau'), (610, 'feliz')], 528, 659, U=.58, sem=11); return [a, b, c, d]
def F(Q, q):
    pinta(Q, q, _F()); titulo(Q, q, 543, 582, '1969', xy=(540, 300), t=240)
    for a, x in ((591, -2.05), (607, -.15)): poeira(Q, q, (x, 4.7, 2.75), .8, a, 12, vida=24, cor=('#E8DCC8', '#FFFFFF', '#CFE8D8'))
    for k in range(541, 655, 13): clarao(Q, q, (-2.25, 4.35, 1.55), (k,), 90)
HU = ((-.30, 8.0, 1.10), (1.67, 7.75, 1.18))
@uma
def _G():
    a = Ator('diretor', [(641, (-1.20, .35))], {641: dict(E=(-.44, .7), D=(.44, .7), r=162), 652: dict(E=(-.24, -.16), D=(.24, -.16), r=150, inc=-4), 668: dict(E=(-.44, .6), D=(.44, .6), r=30), 680: dict(D=(.80, -.12), r=36), 694: dict(D=(.60, -.60), E=(-.60, -.60), inc=-6, ramp=4), 702: dict(D=(.86, -.10), E=(-.36, .3), inc=8), 716: dict(E=(-.30, .40), D=(.52, -.10), r=48, inc=-6), 724: dict(inc=10, D=(.66, -.06), ramp=3), 738: dict(inc=14, fr=10, ramp=3), 752: dict(inc=4)}, [(641, 'sorri'), (650, 'feliz'), (670, 'duvida'), (690, 'furia'), (718, 'bravo'), (723, 'grita'), (756, 'bravo')], 641, 766, U=.62, sem=2, fala=(722, 757), treme=.2, frente=megafone(lambda q: q >= 712, lambda q: 724 <= q < 754), olhar=[(641, (0, 8, 1.5)), (668, None), (700, (0, 8, 1.2))])
    b = Ator('ruiva', [(641, (1.32, 1.35))], {641: dict(E=(-.30, .30), D=(.44, .8), r=-150), 672: dict(r=-28, D=(.20, .22)), 694: dict(cab=6), 724: dict(E=(-.34, .1), D=(.40, -.24), inc=-10, ramp=3), 742: dict(inc=-4)}, [(641, 'feliz'), (674, 'duvida'), (694, 'medo'), (724, 'susto')], 641, 766, U=.58, sem=5, frente=prancheta('E'), olhar=[(641, (0, 8, 1.5)), (672, (-.86, .3, 1.5))]); return [b, a]
def G(Q, q):
    [circulo(Q, q, P, 1.22, 704 + 5 * i, 757) for i, P in enumerate(HU)]
    if 654 <= q < 676:
        for j in range(3): t_ = q - 654 - j * 3; k = salta(t_, .9, .4, .6) * min(1, (676 - q) / 5.); p, z, f = proj(q, (-1.10 + (-.38, .06, .48)[j], .30, 2.05 + (.05, .28, .10)[j] + .006 * t_)); (Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.scale(62 * k, 62 * k), c.drawPath(CORA, S(.30, '#1A1420')), c.drawPath(CORA, cheio('#FF4A5E')), c.restore())) if t_ >= 0 and k > .02 else None)
    pinta(Q, q, _G())
CORA = skia.Path(); CORA.moveTo(0, .75); CORA.cubicTo(-1.3, -.15, -.70, -1.0, 0, -.38); CORA.cubicTo(.70, -1.0, 1.3, -.15, 0, .75); CORA.close()
@uma
def _H(): return [Ator('encan', [(748, (-2.35, -2.75, -.25))], {748: dict(E=(-.44, .8), D=(.44, .8), r=10), 759: dict(D=(.52, -.62), r=6, ramp=4), 772: dict(D=(.56, -.50)), 780: dict(D=(.86, -.06), r=34), 800: dict(E=(-.50, -.42), D=(.78, -.20), inc=-4), 814: dict(E=(-.36, -.30), D=(.36, -.30), r=4)}, [(748, 'duvida'), (757, 'medo'), (782, 'susto'), (812, 'medo')], 748, 835, U=.60, sem=4, sombra=.4, olhar=[(748, None), (780, (-.6, 0, 1.2)), (812, None)])]
def H(Q, q):
    for i, x in enumerate((-2.0, -.55, .9)): seta(Q, q, (x, -1.35, -1.45), 794 + i * 3, 835, .95)
    titulo(Q, q, 786, 828, 'FLOATS', xy=(560, 300), t=190); [poeira(Q, q, (x - .45, -.6, 1.3), .7, a, 9, vida=20, cor=('#E8DCC8', '#FFFFFF', '#CFE8D8')) for a, x in ((782, -1.35), (791, .62))]; pinta(Q, q, _H()); bolhas(Q, q, (-3.0, -1.5, -2.6), 748, 835, 16, 3, .5, 2.0, 40, .05)
@uma
def _I():
    a = Ator('diretor', [(817, (-1.95, .75, .13))], {817: dict(E=(-.40, .2), D=(.40, .2), r=150), 830: dict(D=(.62, -.62), E=(-.44, .4), r=140, ramp=4), 850: dict(D=(.70, -.50), r=60), 862: dict(E=(-.44, .7), D=(.80, -.34), r=130), 880: dict(D=(.60, -.70)), 890: dict(D=(.84, -.46)), 900: dict(D=(.60, -.72)), 910: dict(D=(.84, -.46)), 920: dict(D=(.60, -.70))}, [(817, 'bravo'), (832, 'feliz'), (862, 'orgulho')], 817, 943, U=.62, sem=2, olhar=[(817, (0, 8, 2.))])
    b = Ator('encan', [(817, (-.62, 1.5, .13))], {817: dict(E=(-.44, .8), D=(.44, .8), r=-160), 836: dict(E=(-.40, -.26), D=(.40, -.26), r=-150, ramp=4), 862: dict(r=-20, E=(-.60, .06), D=(.60, .06)), 884: dict(r=-150, E=(-.36, -.28), D=(.36, -.28))}, [(817, 'medo'), (836, 'susto'), (862, 'duvida'), (886, 'medo')], 817, 943, U=.58, sem=6, olhar=[(817, (0, 8, 2.)), (860, None), (884, (6, 10, 1.))]); return [a, b]
def I(Q, q):
    for (a, _), (x, y, z) in zip(plano.GIBAS_I, ((-.85, 7.2, .9), (1.0, 7.6, 1.0))): poeira(Q, q, (x, y, z), .9, a, 10, vida=20, cor=('#E8DCC8', '#FFFFFF')); numero(Q, q, (x, y, z + 1.3), a, 'POP!', 130, q1=842 if a < 840 else a + 15)
    if q > 872:
        for k in range(872, 943, 7): x, y, z = plano.comboio_I(k); espirro(Q, q, (x + 5.9, y + 1.7, .05), k, .42, 7, k, 16); espirro(Q, q, (x + 2.7, y - .2, .05), k + 3, .34, 6, k + 1, 16)
    x, y, z = plano.comboio_I(q); circulo(Q, q, (x + 8.9, y + 2.8, .55), 2.35, 886, 926)
    pinta(Q, q, _I())
def noBote(dx): return lambda q: (plano.BOTE(q)[0] + dx, plano.BOTE(q)[1], plano.BOTE(q)[2] + .16)
@uma
def _J():
    a = Ator('diretor', [(925, (0, 0, 0))], {925: dict(E=(-.44, .6), D=(.62, -.55), r=130), 946: dict(E=(-.60, -.42), D=(.60, -.42), r=140, ramp=4), 966: dict(E=(-.34, -.28), D=(.34, -.28), r=60), 984: dict(E=(-.44, .8), D=(.44, .8), r=14, inc=3), 998: dict(cab=7)}, [(925, 'orgulho'), (945, 'susto'), (968, 'grita'), (984, 'confuso'), (996, 'medo')], 925, 1012, U=.58, sem=2, base=noBote(-.42), sombra=0, olhar=[(925, (1, 8, 1.)), (982, None)])
    b = Ator('ruiva', [(925, (0, 0, 0))], {925: dict(E=(-.44, .7), D=(.44, .7), r=150), 948: dict(D=(.80, -.20), E=(-.4, -.2), ramp=4), 968: dict(E=(-.36, -.28), D=(.36, -.28), r=40), 986: dict(r=-46, E=(-.50, .20), D=(.44, .8))}, [(925, 'sorri'), (946, 'susto'), (984, 'bravo')], 925, 1012, U=.55, sem=6, base=noBote(.50), sombra=0, olhar=[(925, (1, 8, 1.)), (984, (-1.4, 1.5, 1.7))]); return [a, b]
def J(Q, q):
    for i, (a, x, s_) in enumerate(((952, 3.4, 1.2), (960, .2, 1.4), (970, 2.0, 2.6), (979, 3.2, 2.0))): espirro(Q, q, (x, 7.0, .05), a, s_, 26, i)
    bolhas(Q, q, (2.2, 6.9, -.1), 978, 1011, 30, 4, 1.5, 1.0, 16, .16); pinta(Q, q, _J())
@uma
def _K():
    a = Ator('diretor', [(994, (-.92, 1.55))], {994: dict(E=(-.44, .5), D=(.44, .5), r=20), 1012: dict(E=(-.72, -.50), D=(.72, -.50), r=8), 1030: dict(E=(-.40, .3), D=(.80, -.30), r=30), 1052: dict(D=(.62, -.64), E=(-.62, -.64)), 1064: dict(pula=.18, ramp=4), 1070: dict(pula=0, ramp=4)}, [(994, 'orgulho'), (1010, 'feliz'), (1034, 'esperto'), (1056, 'feliz')], 994, 1086, U=.62, sem=2, olhar=[(994, None), (1032, (.2, 4.2, 3.4)), (1054, None)])
    b = Ator('marrom2', [(994, (1.80, .95))], {994: dict(E=(-.30, -.10), D=(.34, -.12), r=196), 1040: dict(cab=4)}, [(994, 'foco')], 994, 1086, U=.60, sem=5)
    c = Ator('oper2', [(994, (.98, 3.55, .17))], {994: dict(E=(-.72, .05), D=(-.40, -.22), r=30, cab=4), 1040: dict(E=(-.74, -.10), D=(-.42, -.36)), 1056: dict(E=(-.72, .10), D=(-.40, -.16)), 1070: dict(E=(-.74, -.10))}, [(994, 'cansado'), (1044, 'foco'), (1062, 'cansado')], 994, 1086, U=.58, sem=9, treme=.35, sombra=0); return [a, b, c]
def K(Q, q):
    [feixe2d(Q, q, P, d, 4.2, .9, .16, '#FFF0C0', .16) for P, d in (((-2.55, 2.35, 3.12), (.68, .55, .12)), ((2.85, 2.5, 3.02), (-.72, .5, .10)))]; bolhas(Q, q, (.1, 3.2, .3), 994, 1086, 18, 5, .7, .9, 26, .04); pinta(Q, q, _K())
ZN = -2.75
@uma
def _L():
    a = Ator('capit', [(1068, (-1.72, -.12, ZN - .78))], {1068: dict(D=(.66, .15), E=(-.44, .8), r=26), 1122: dict(D=(.60, -.05), inc=-5), 1132: dict(D=(.74, .28), inc=7), 1142: dict(D=(.60, -.05), inc=-5), 1152: dict(D=(.74, .28), inc=7), 1160: dict(D=(.56, -.62), E=(-.62, -.5), inc=0, r=4)}, [(1068, 'foco'), (1120, 'esperto'), (1144, 'orgulho'), (1158, 'feliz')], 1068, 1175, U=.50, sem=2, sombra=.3)
    b = Ator('us1', [(1068, (.45, -.10, ZN - .78))], {1068: dict(E=(-.44, .8), D=(.44, .8), r=0), 1130: dict(D=(.70, -.62)), 1137: dict(D=(.82, -.40)), 1144: dict(D=(.68, -.64)), 1151: dict(D=(.82, -.40)), 1158: dict(D=(.68, -.64))}, [(1068, 'neutro'), (1128, 'feliz')], 1068, 1175, U=.49, sem=7, sombra=.3)
    c = Ator('us2', [(1068, (2.0, -.10, ZN - .78))], {1068: dict(D=(.62, .20), E=(.30, .2), r=60), 1138: dict(r=20, E=(-.44, .7))}, [(1068, 'foco'), (1136, 'sorri')], 1068, 1175, U=.49, sem=11, sombra=.3); return [a, b, c]
def L(Q, q):
    if q > 1100: pinta(Q, q, _L())
    bolhas(Q, q, (-4.5, -.3, ZN), 1068, 1175, 40, 6, .4, 2.2, 34, .06); pelicula(Q, q, 1060, 1118)
def M(Q, q):
    k = q - plano.NQ; Q.a *= .74 + .26 * plano.lisa((k + 52) / 40.); neve(Q, q, (-3.5, 3.5, -.6, 6, 2.5, 10), 110, 2, k=k); neve(Q, q, (0, 7, -3, 4, 1.5, 9), 90, 5, k=k)
    if k > -36: luzrobo(Q, q, robo_A(k), .44, 3.6, .95, .46 * min(1, (k + 36) / 14.))
    _peixes_A(Q, q, k)
    if k > -60: rosinha(Q, q, k)
    if k < -14: zz(Q, q, PX_A(0) + [.1, 0, .22], 1157, 1258)
    if 1184 <= q < 1262:
        u = plano.lisa((q - 1204) / 44.); y = int(round(1969 + 47 * u)); s_ = salta(q - 1184, .8, .35, .55) * (1 + (.16 * math.exp(-(q - 1249) * .3) if q >= 1249 else 0)); al = min(1, (1262 - q) / 8.); Q.pinta(lambda c: (c.save(), c.translate(540, 330), c.scale(s_, s_), letra(c, str(y), 0, 0, 250, '#FFD23E' if y < 2016 else '#FFFFFF'), c.restore()), alfa=al)
def zz(Q, q, P, q0, q1):
    for j in range(3):
        t = (q - q0 - j * 13) % 39
        if q0 + j * 13 <= q < q1: p, z, f = proj(q, (P[0] + t * .006, P[1], P[2] + t * .012)); k = f / z * (.07 + .003 * t); Q.pinta(lambda c: letra(c, 'Z', float(p[0]), float(p[1]), k, '#FFFFFF'), alfa=max(0, min(1, (39 - t) / 12)))
