# cena2d.py : the goat, the ranger and the letter for somebody who is not born yet, one function per scene
from bode2d import *
L_, W_, R_ = plano.L_, plano.W_, plano.R_; NQ = plano.NQ
def dep(Q, q, T): [s.desenha(Q, q) for s in sorted(T, key=lambda s: -proj(q, s.W[int(np.clip(q - s.q0, 0, s.n - 1))])[1])]
def mais(p, x=0, y=0, z=0): return (p[0] + x, p[1] + y, p[2] + z)
UG, UB = 1.50, 1.50                                               # ranger and goat on the giant heads
# ---------------------------------------------------------------- the nose (A1, B1, B2, K2)
_v = np.array(plano.INI[1]) - np.array(plano.INI[0]); RT = np.array([_v[1], -_v[0], 0.]) / math.hypot(_v[0], _v[1])   # to the right on the screen of A1
def pendura(q0, q1, dq, caras, K=None, nome='guar', fala=None, U=UG, alvo=None):
    """ranger who hangs from the tip of the nose with one hand and reaches for his hat with the other"""
    ponta = np.array(L_(.0, -.560, -.150)); f = lambda q: .12 * math.sin((q - dq) * .13); b = lambda q: tuple(ponta + RT * (.52 * U + f(q)) + np.array([0, -.15, -2.54 * U + .05 * math.sin((q - dq) * .26)])); al = lambda q: .5 + .5 * math.sin((q - dq) * .42)
    K = K or dict([(q0 - 30, dict(E=(.55, .12, .95), D=(.50, .30, 1.05), r=-24, wE=1))] + [(q, dict(D=(.42 + .16 * (i % 2), .30, 1.10 - .12 * (i % 2)), ramp=6)) for i, q in enumerate(range(q0 - 20 + (dq - q0) % 9, q1, 9))])
    return Ator(nome, b, K, caras, q0, q1, U=U, sem=2, pes='livre', sombra=0, anda=False, liE=lambda q: tuple(ponta + RT * -.22 + [0, -.2, .55]), treme=.25, fala=fala, extra=dict(zE=2, zD=2), olhar=[(q0 - 30, alvo or tuple(np.array(L_(-.005, -.56, .10)) + RT * .5))])
def no_nariz(q0, q1, K, caras, itens=None, P=None, dir=1, n=6): return Bode(P or [(q0, L_(-.005, -.545, -.01))], K, caras, q0, q1, U=UB, dir=dir, chapeus=[(-99, n)], itens=itens, sem=0, frente=4., sombra=.25)
@uma
def _A1(): return no_nariz(0, 97, {-30: dict(junta=1, mast=1, pesc=34, cab=16), 40: dict(cab=22), 60: dict(cab=10)}, [(-30, dict(g=(.6, .6))), (34, dict(g=(0, 0))), (62, dict(olho_='lido', g=(0, .3)))]), pendura(0, 97, 0, [(-30, 'medo'), (30, 'susto'), (62, 'bravo')])
def A1(Q, q): g, r = _A1(); g.desenha(Q, q); r.desenha(Q, q, frente=4.)
@uma
def _K2(): return no_nariz(1671, NQ + 12, {1641: dict(junta=1, mast=1, pesc=34, cab=16)}, [(1641, dict(olho_='lido', g=(.6, .3))), (1712, dict(g=(.6, .6)))]), pendura(1671, NQ + 12, NQ, [(1641, 'furia'), (1696, 'cansado'), (1722, 'medo')])
def K2(Q, q): g, r = _K2(); g.desenha(Q, q); r.desenha(Q, q, frente=4.)
@uma
def _B1(): return pendura(69, 125, 0, K={39: dict(E=(.55, .12, .95), D=(.50, .30, .9), r=-20, wE=1), 86: dict(D=(.75, .3, .05), inc=2), 104: dict(D=(.68, .3, .15))}, caras=[(39, 'cansado'), (84, 'duvida'), (100, dict(o='lido', b='linha', s=(-.03, -4)))], alvo=(L_(-.2, -1.1, -.2)))
def B1(Q, q): _B1().desenha(Q, q, frente=4.)
def pulo_B(q):
    a, b = np.array(L_(-.005, -.545, -.01)), np.array(L_(.10, -.40, .30)); t = lisa((q - 167) / 13.); p = a + (b - a) * t; p[2] += 1.6 * math.sin(math.pi * t); return tuple(p)
@uma
def _B2(): return no_nariz(107, 188, {77: dict(junta=1, mast=1, pesc=30, cab=14), 156: dict(mast=0, pesc=10, cab=-4), 163: dict(salta=1, junta=0), 184: dict(salta=0)}, [(77, dict(olho_='lido', g=(.4, .4))), (154, dict(pu=.7, g=(.6, .7)))], P=pulo_B), pendura(107, 188, 0, [(77, 'triste'), (128, 'bravo'), (153, 'grita')], K={77: dict(E=(.55, .12, .95), D=(.50, .3, 1.05), r=-24, wE=1), 118: dict(D=(.42, .3, 1.1)), 129: dict(D=(.58, .3, .98)), 139: dict(D=(.42, .3, 1.1)), 150: dict(D=(.95, .3, .75), ramp=5), 158: dict(D=(.55, .4, .95)), 166: dict(D=(1., .3, .8)), 174: dict(D=(.6, .4, 1.))}, fala=(154, 179))
def B2(Q, q): g, r = _B2(); g.desenha(Q, q); r.desenha(Q, q, frente=4.)
# ---------------------------------------------------------------- C: sandwich, map, one boot
def _salto_mesa(q0, q1, x, dir, qs, item, y=1.45, cima=-.02):
    """the goat pops up behind the table: qs = (up, grab, down)"""
    a, b, d = qs; z = lambda q: -2.6 + (cima + 2.6) * (quica(q - a, 1., .42, .22) if q >= a else 0) * (1 - lisa((q - d) / 8.)); return Bode(lambda q: (x, y, z(q)), {q0 - 30: dict(pesc=16, cab=8), b - 3: dict(pesc=2, cab=0, boca_=1, ramp=3), b: dict(boca_=.1, pesc=26, ramp=3)}, [(q0 - 30, dict(g=(.5, 0))), (b, dict(olho_='lido', g=(.2, 0)))], q0, q1, U=.98, dir=dir, itens=[(b, item)], sem=qs[0], vira=False, sombra=0)
def sand_mao(c, s, q):
    if q < 235: a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; OB.sanduiche(c, float(m[0]), float(m[1]) - .10, 1.7)
    elif 246 <= q < 257: a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; c.save(); c.translate(float(m[0]), float(m[1]) - .14); mapa_d(c, 1.15); c.restore()
@uma
def _C1():
    cai = lambda q: (-.18, 1.42, -.02 - 1.75 * lisa((q - 272) / 9.)); g = Ator('guar_c', [(170, (0, 0, 0))], {140: dict(E=(.30, .55, -.18), D=(.30, .55, -.18), r=-4), 214: dict(E=(.22, .52, .10), D=(.22, .52, .10)), 235: dict(E=(.62, .5, .2), D=(.62, .5, .2), ramp=3), 246: dict(E=(.36, .55, -.05), D=(.36, .55, -.05), ramp=4), 257: dict(E=(.7, .4, .3), D=(.7, .4, .3), ramp=3), 270: dict(E=(.9, .2, .9), D=(.9, .2, .9), inc=-16, ramp=3)}, [(140, 'feliz'), (216, dict(o='fecho', b='o', s=(-.02, -8))), (235, 'susto'), (246, 'foco'), (257, 'bravo'), (269, 'grita')], 170, 298, U=.62, sem=2, sombra=0, base=cai, anda=False, extra=dict(pernas=[]), frente=sand_mao, olhar=[(140, None), (236, (1.1, 1.4, 1.2)), (246, None), (258, (-1.2, 1.4, 1.2)), (266, None)])
    return [g, _salto_mesa(170, 298, 1.22, -1, (222, 234, 243), it_sand), _salto_mesa(170, 298, -1.55, 1, (247, 256, 264), it_mapa), _salto_mesa(170, 298, .02, 1, (268, 274, 400), it_bota, 1.62, .10)]
def C1(Q, q):
    T = _C1(); [T[i].desenha(Q, q) for i in (3, 0, 1, 2)]
    if q >= 279: sprite(Q, q, (-.86, 1.35, .42 + .5 * quica(q - 279, 1., .5, .25)), .78, lambda c: pernas_ar(c, q / 30.), (-.7, .7, -1.3, .7), sombra=0)
    if 270 <= q < 298: titulo(Q, q, 274, 298, 'YOINK!', xy=(540, 330), t=170)
@uma
def _C2(): return Bode(plano.trilha_C2, {250: dict(pesc=20)}, [(250, dict(g=(.4, 0)))], 280, 386, U=3.6, passo=1.5, itens=[(250, it_bota)], sem=1, sombra=.6, frente=2.)
def C2(Q, q):
    poeira(Q, q, lambda k: mais(plano.trilha_C2(k), -1.5, 0, .2), 2.2, 281, 2, cont=(281, 352), vida=22, cor=('#B8A898', '#DDD0C2', '#FFFFFF'), alfa=.55, vz=.6)
    if q < 366: _C2().desenha(Q, q)
    titulo(Q, q, 362, 386, '?', P=(29., 4., 13.), t=330)
@uma
def _C3(): return [Bode([(367, (2.6, .55, 0)), (386, (1.22, .55, 0), 'freio')], {337: dict(pesc=22, cab=6), 391: dict(pesc=4, cab=-10, boca_=1.0, ramp=4), 407: dict(boca_=0, pesc=24, cab=4), 412: dict(boca_=1.2, pesc=14, ramp=3), 419: dict(boca_=0, ramp=3)}, [(337, dict(g=(.3, 0))), (391, dict(olho_='anel', g=(0, -.6))), (407, dict(olho_='lido')), (412, dict(pu=.6)), (420, dict(olho_='lido'))], 367, 431, U=.98, dir=-1, sem=2), Ator('guar_c', [(367, (-.62, .62))], {337: dict(E=(.42, .3, -.5), D=(.42, .3, -.5), r=30), 389: dict(fr=26, ag=.22, r=62, D=(.55, .5, -.1), inc=4), 410: dict(fr=-6, ag=.05, D=(.6, .3, .3), E=(.6, .3, .2), ramp=3)}, [(337, 'duvida'), (389, dict(c='foco')), (400, 'confuso'), (411, 'susto')], 367, 431, U=.62, sem=3, anda=False, olhar=[(337, (.4, .5, 1.3))])]
def C3(Q, q):
    dep(Q, q, _C3())
    if 412 <= q < 431: grito_t(Q, q, (.6, .4, 2.05), 412, 431, 'BURP', 150, '#9AE05A')
# ---------------------------------------------------------------- D: he follows it
def moita(k=1.):
    def f(c, s, q):
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; c.save(); c.translate(float(m[0]), float(m[1]) - .10); c.scale(k, k); c.rotate(3 * math.sin(q * .3)); g = skia.Path(); [g.addCircle(x, y, r) for x, y, r in ((-.52, .12, .30), (-.30, -.22, .32), (.05, -.36, .34), (.38, -.18, .32), (.55, .14, .29), (.20, .22, .36), (-.18, .24, .36), (0, -.02, .4))]; g = skia.Simplify(g) or g; c.drawPath(g, S(.085)); c.drawPath(g, F('#4E8E3E', 1, gl((-.4, -.6), (.4, .6), ['#8AC85A', '#4E8E3E', '#2E6234'], None))); c.save(); c.clipPath(g, doAntiAlias=True); r = random.Random(3); [(c.save(), c.translate(r.uniform(-.75, .75), r.uniform(-.6, .55)), c.rotate(r.uniform(-70, 70)), c.drawPath(cur([(-.10, 0), (0, -.045), (.10, 0), (0, .045)], True, .8), F(r.choice(('#A8DC70', '#3A7638', '#6CB04A')))), c.restore()) for _ in range(46)]; c.restore(); [(c.drawPath(el(x, y, .05, .05), F('#E8322E')), c.drawPath(el(x, y, .05, .05), S(.018))) for x, y in ((-.35, -.1), (.28, -.3), (.42, .16), (-.1, .3))]; c.restore()
    return f
def _pg(q): return (.05 + 1.35 * lisa((q - 408) / 32.) + 1.2 * lisa((q - 456) / 14.), 1.05, 0.)
@uma
def _D1(): return [Bode(_pg, {383: dict(pesc=20), 443: dict(pesc=26, cab=-4)}, [(383, dict(olho_='lido', g=(.4, 0))), (444, dict(g=(-.9, 0)))], 413, 470, U=.98, chapeus=[(0, 6)], sem=3, dir=lambda q: 1 if q < 443 or q > 457 else -1), Ator('guar', [(413, (-1.75, .75)), (442, (-.85, .75), 'freio')], {383: dict(E=(.34, .55, -.32), D=(.34, .55, -.32), r=52, fr=16, ag=.18), 443: dict(E=(.34, .52, .10), D=(.34, .52, .10), ag=.34, fr=4, r=20, ramp=4), 460: dict(E=(.34, .55, -.25), D=(.34, .55, -.25), ag=.2)}, [(383, 'esperto'), (443, 'susto'), (459, 'esperto')], 413, 470, U=.62, sem=4, frente=moita(1.05), olhar=[(383, lambda q: mais(_pg(q), 0, 0, 1.2))])]
def D1(Q, q): dep(Q, q, _D1())
def _esc_W(q): t = lisa((q - 455) / 44.); a, b = np.array(W_(0, -.425, .14)), np.array(W_(0, -.585, -.055)); p = a + (b - a) * t; return (p[0] + .75 + .12 * math.sin(q * .5), p[1] - .25, p[2] + .05)
@uma
def _D2():
    a, b = np.array(W_(.0, -.585, -.05)), np.array(W_(.62, -.30, -.30)); f = lambda q: tuple(a + (b - a) * lisa((q - 449) / 17.) + np.array([0, 0, 2.2 * math.sin(math.pi * lisa((q - 449) / 17.))])); return Bode(f, {422: dict(pesc=22), 446: dict(salta=1), 466: dict(salta=0)}, [(422, dict(g=(.3, 0)))], 452, 512, U=UB, dir=1, chapeus=[(0, 6)], frente=5., sombra=.2, sem=4), Ator('guar', [(452, (0, 0, 0))], {422: dict(E=(.35, -.1, 1.05), D=(.35, -.1, 1.05), r=-50, fr=-16), 478: dict(E=(.55, -.1, .9), D=(.55, -.1, .9)), 490: dict(E=(.35, -.1, 1.05), D=(.35, -.1, 1.05))}, [(422, 'medo'), (470, 'grita'), (494, 'susto')], 452, 512, U=UG, sem=3, pes='sentado', sombra=0, anda=False, base=lambda q: mais(_esc_W(q), 0, 0, -1.0 * UG), treme=.5)
def D2(Q, q):
    g, r = _D2(); g.desenha(Q, q); r.desenha(Q, q, frente=5.)
    if q > 458: poeira(Q, q, lambda k: mais(_esc_W(k), 0, -.3, .1), 1.0, 459, 2, cont=(459, 500), vida=14, cor=('#B8A898', '#DDD0C2', '#FFFFFF'), alfa=.6, prof=False)
def _xR(q): return -.20 + .36 * (q - 494) / 62.
def _maoR(q, s, fase): u = (q / 11. + fase) % 1; x = _xR(q) + (.030 if s > 0 else -.030) + .040 * (1 - 2 * abs(u - .5)) * (1 if s > 0 else -1); p = R_(x, -.485 + .35 * abs(x) ** 1.3, -.212 - .10 * abs(x)); return mais(p, 0, -.25, .30 * max(0, math.sin(u * 6.28)))
@uma
def _D3():
    b = lambda q: mais(R_(_xR(q), -.50 + .35 * abs(_xR(q)) ** 1.3, -.212 - .10 * abs(_xR(q))), .25 * math.sin(q * .28), -.2, -2.9 * UG); return Bode([(494, R_(.0, -.560, -.045))], {464: dict(junta=1, pesc=30, cab=20, mast=1)}, [(464, dict(g=(-.5, .6))), (520, dict(olho_='lido', g=(.2, .4)))], 494, 556, U=UB, dir=lambda q: -1 if q < 522 else 1, chapeus=[(0, 6)], frente=5., sombra=.25, sem=5), Ator('guar', b, {464: dict(E=(.2, .2, 1.), D=(.2, .2, 1.), wE=1, wD=1, r=24)}, [(464, 'medo'), (520, 'foco'), (540, 'susto')], 494, 556, U=UG, sem=5, pes='livre', sombra=0, anda=False, liE=lambda q: _maoR(q, -1, 0.), liD=lambda q: _maoR(q, 1, .5), extra=dict(zE=2, zD=2), treme=.3)
def D3(Q, q): g, r = _D3(); g.desenha(Q, q); r.desenha(Q, q, frente=5.)
def _canion(q):
    K = [(538, L_(.02, -.20, .52)), (562, L_(.02, .04, .595)), (578, L_(.02, .34, .50)), (592, (20.2, 12.5, -4.7)), (632, (20., 20.6, -4.6)), (700, (20., 24., -4.6))]
    q = min(max(q, K[0][0]), K[-1][0])
    for (a, A), (b, B_) in zip(K, K[1:]):
        if a <= q <= b: t = (q - a) / (b - a); p = np.array(A) + (np.array(B_) - np.array(A)) * t; p[2] += (3.2 if a == 578 else .8) * abs(math.sin(math.pi * t * (1 if a == 578 else (b - a) / 9.))); return tuple(p)
@uma
def _D4(): return Bode(_canion, {508: dict(pesc=20), 576: dict(salta=1), 592: dict(salta=0)}, [(508, dict(g=(.3, 0)))], 538, 646, U=1.5, chapeus=[(0, 6)], sem=6, dir=1, frente=1.2, sombra=.4), Ator('guar', [(538, L_(-.10, -.34, .46)), (586, L_(-.055, -.02, .59), 'freio')], {508: dict(r=165, E=(.6, .3, -.2), D=(.6, .3, -.2), fr=14, ag=.2), 590: dict(r=185, ag=.3, fr=20, E=(.8, .3, .1), D=(.8, .3, .1))}, [(508, 'foco'), (588, 'uau')], 538, 646, U=.85, sem=4, anda=False, sombra=.4)
def D4(Q, q): g, r = _D4(); (g.desenha(Q, q) if q < 636 else None); (r.desenha(Q, q, frente=1.) if q <= 620 else None)   # after that he is behind the lens
@uma
def _D5(): return Ator('guar', [(628, (-1.55, -6.6)), (662, (-1.15, -.75), 'freio')], {598: dict(r=172, E=(.45, .1, -.8), D=(.45, .1, -.8)), 662: dict(r=166, E=(.62, .1, -.35), D=(.62, .1, -.35), fr=-14, ag=-.05)}, [(598, 'susto')], 628, 725, U=.62, sem=2, olhar=[(598, (0, 2, 4.8))])
def D5(Q, q):
    _D5().desenha(Q, q)
    for i, a in enumerate((665, 678, 691)):
        if q >= a:
            z = i * 1.8; medida(Q, q, (2.15, -.6, z), (2.15, -.6, z + 1.8), a, 9999, str(i + 1), t=120, lado=1)
            if i: k = min(1, (q - a) / 6.); s = _fant(); s.base = lambda q, z=z: (0, 0, z); s.desenha(Q, q, alfa=.62 * k)
@uma
def _fant(): return Ator('guar', [(628, (-1.15, -.75))], {598: dict(r=0, E=(.45, .1, -.95), D=(.45, .1, -.95))}, [(598, 'confuso')], 628, 725, U=.62, sem=7, sombra=0, anda=False, base=lambda q: (0, 0, 0))
# ---------------------------------------------------------------- E, F: the tunnel
def tocha(c, s, q):
    """torch in the right hand"""
    x, y = mao_de(s); c.save(); c.translate(x, y); c.rotate(-20 + 5 * math.sin(q * .1)); g = ret(-.10, -.055, .16, .055, .02); c.drawPath(g, F('#E8322E')); c.drawPath(g, S(.032)); h = pol([(.16, -.06), (.27, -.105), (.27, .105), (.16, .06)]); c.drawPath(h, F('#FFD23E')); c.drawPath(h, S(.032)); c.drawPath(el(.27, 0, .035, .10), F('#FFFBE0')); c.restore()
@uma
def _E1(): return Ator('guar', lambda q: (.0, plano.anda_E(q), 0), {677: dict(r=180, D=(.45, .55, -.35), E=(.55, .3, -.3))}, [(677, 'medo')], 707, 812, U=.62, sem=2, frente=None, tras=tocha, treme=.25, sombra=.4)
def E1(Q, q): _E1().desenha(Q, q); titulo(Q, q, 738, 772, '70 FT', xy=(540, 330), t=190)
@uma
def _E2(): return Ator('guar', [(794, (.10, 18.1))], {764: dict(r=172, D=(.5, .55, -.2), E=(.5, .3, -.6)), 814: dict(r=0, D=(.45, .5, -.45), E=(.45, .4, -.5)), 829: dict(E=(.85, .3, -.12), D=(.85, .3, -.12), inc=3, s=-.1, ramp=4), 850: dict(cab=9, E=(.7, .3, -.3), D=(.7, .3, -.3))}, [(764, 'duvida'), (814, 'confuso'), (830, 'triste'), (850, 'cansado')], 794, 875, U=.62, sem=2, frente=tocha, sombra=.4)
def _bota_ic(c): c.save(); c.translate(-.08, .08); c.scale(1.25, 1.25); bota_d(c); c.restore(); [c.drawPath(pol(l, False), S(.13, '#E8322E')) for l in ([(-.52, -.46), (.52, .46)], [(.52, -.46), (-.52, .46)])]
def E2(Q, q): _E2().desenha(Q, q); balao(Q, q, (770, 380), 190, 838, 875, _bota_ic, (.25, 18., 1.75)); titulo(Q, q, 817, 838, 'NOTHING', xy=(540, 330), t=165)
@uma
def _F1(): return Bode([(857, (0, 1.12, .20))], {827: dict(senta=1, mast=1, pesc=26, cab=4), 886: dict(cab=14)}, [(827, dict(olho_='lido', g=(.2, .2))), (884, dict(g=(-.2, .5)))], 857, 928, U=.98, dir=1, chapeus=[(0, 6)], sem=1, sombra=.4), Ator('guar', [(857, (-.95, 5.4)), (900, (-.68, 4.0))], {827: dict(r=20, D=(.45, .5, -.5), E=(.5, .2, -.7)), 880: dict(D=(.75, .6, -.1), fr=8)}, [(827, 'susto')], 857, 928, U=.62, sem=3, tras=tocha, sombra=.4, olhar=[(827, (0, 1.1, .6))])
def F1(Q, q):
    g, r = _F1(); g.desenha(Q, q); r.desenha(Q, q); circulo(Q, q, (0, .55, .10), .92, 893, 928, '#FFD23E', 13)
# ---------------------------------------------------------------- G: the lid, the box, the letter
def _vz(q): return 5.2 * (1 - min(1, max(0, (q - 943) / 10.)) ** 2)
@uma
def _G1(): return Bode([(910, (-.15, -.75, .02))], {880: dict(pesc=24, mast=1), plano.CAI: dict(mast=0, pesc=6, orelha=-14, ramp=3)}, [(880, dict(olho_='lido')), (plano.CAI, dict(pu=.7, g=(.6, -.3)))], 910, 985, U=.98, dir=1, chapeus=[(0, 6)], sem=2)
def G1(Q, q):
    _G1().desenha(Q, q); a = plano.gangorra(q); x = .98; z = .74 + x * math.sin(a) + .05
    if q >= 943: t = q - plano.CAI; e = .16 * math.exp(-t * .22) * math.cos(t * .8) if t >= 0 else -.06; sprite(Q, q, (x, -3.0, z + _vz(q)), .88, lambda c: (c.save(), c.scale(-1 - e * .6, 1 - e), vaca(c, q / 30., .80), c.restore()), (-1.6, 1.6, -2.2, .3), sombra=.0, frente=.3)
    if q >= plano.CAI: poeira(Q, q, (x, -3.2, .5), 1.0, plano.CAI, 9, vida=22, cor=('#B8A898', '#DDD0C2', '#FFFFFF'))
    titulo(Q, q, 926, 943, '1,200 LB', xy=(540, 330), t=170)
def G2(Q, q):
    z = -1.75 + .02 + .34 + plano.sobe(q)
    if q >= 1046:
        P = (0, .30, z); parede(Q, q, P, 1., lambda c: (c.save(), c.scale(.001, .001), letra(c, 'TO: ?', 0, -120, 130, '#7A2A24', esp=0), [c.drawLine(-230, y, 230 - 60 * (y % 3), y, S(13, '#A89A90')) for y in (-10, 40, 90, 140)], c.restore()), (-.4, .4, -.3, .3), vol=False, frente=.3)
    if 1052 <= q < 1077: p, zz_, f = proj(q, (0, .30, z)); Q.brilho(float(p[0]), float(p[1]), f / zz_ * .75, '#FFE9A0', .30)
def it_placa(c, t, sg=-1):
    c.save(); c.translate(.20, .12); c.rotate(14 + 4 * math.sin(t * 9)); g = ret(-.34, -.25, .34, .25, .03); c.drawPath(g, F('#FFFDF6')); c.drawPath(g, S(.034)); c.scale(sg, 1); letra_m(c, 'TO: ?', 0, -.12, .15, '#7A2A24', esp=0); [c.drawLine(-.24, y, .24 - .05 * i, y, S(.018, '#A89A90')) for i, y in enumerate((.0, .07, .14))]; c.restore()
def _placa_mao(c, s, q):
    if q < 1086: a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; c.save(); c.translate(float(m[0]) - .20, float(m[1]) - .22); c.scale(1.35, 1.35); c.translate(.0, .0); it_placa(c, 0., 1); c.restore()
def _bebe(c):
    """baby from the far future"""
    c.save(); c.translate(0, .12); c.scale(1.22, 1.22)
    for s in (-1, 1): L = [(s * .12, -.34), (s * .20, -.55), (s * .32, -.62)]; c.drawPath(cur(L), S(.07)); c.drawPath(cur(L), S(.03, '#46D0E8')); c.drawPath(el(*L[-1], .075, .075), F('#46D0E8')); c.drawPath(el(*L[-1], .075, .075), S(.03))
    g = el(0, -.06, .38, .36); c.drawPath(g, F('#FCFAF7')); c.drawPath(g, S(.045)); olho(c, 'anel', -.14, -.08, -1, (0, 0), 0, 1.1, .045); olho(c, 'anel', .14, -.08, 1, (0, 0), 0, 1.1, .045); g = el(0, .12, .13, .085); c.drawPath(g, F('#FF8AB0')); c.drawPath(g, S(.032)); c.drawPath(el(0, .12, .04, .04), F('#FFFFFF')); letra_m(c, '?', .62, -.05, .55, '#E8322E'); c.restore()
@uma
def _G3(): return [Ator('guar', [(1059, (-.80, .55))], {1029: dict(r=18, ag=.55, fr=8, E=(.30, .55, -.15), D=(.30, .55, -.15)), 1086: dict(E=(.45, .55, -.05), D=(.75, .5, .1), ag=.40, ramp=3), 1100: dict(E=(.42, .5, -.5), D=(.60, .5, -.2), ag=.3)}, [(1029, 'uau'), (1086, 'susto'), (1096, 'triste'), (1112, 'confuso'), (1130, 'duvida')], 1059, 1163, U=.62, sem=2, frente=_placa_mao, anda=False, olhar=[(1029, None), (1088, (.6, .8, 1.2)), (1112, (0, -.5, 2.3))]), Bode([(1059, (1.02, 1.0, .0))], {1029: dict(pesc=20, cab=8), 1080: dict(pesc=-16, cab=6, boca_=1, ramp=4), 1086: dict(pesc=26, cab=0, boca_=.1, ramp=4)}, [(1029, dict(g=(.5, .3))), (1086, dict(olho_='lido', g=(.3, 0))), (1116, dict(g=(0, -.7)))], 1059, 1163, U=.98, dir=-1, chapeus=[(0, 6)], itens=[(1086, it_placa)], sem=3)]
def G3(Q, q): dep(Q, q, _G3()); balao(Q, q, (540, 340), 260, 1108, 1163, _bebe, (-.45, .5, 1.85))
# ---------------------------------------------------------------- H: ten thousand years
def noite_H(q): u = (q - 1186) / 52.; return .5 - .5 * math.cos(2 * math.pi * 5 * u) if 0 < u < 1 else 0.
def H1(Q, q):
    n = noite_H(q)
    if n > 0: Q.a[:] = Q.a * (1 - n * (1 - np.array([.30, .34, .62], np.float32)))
    Q.pinta(lambda c: letra(c, f'{plano.ano(q):,}' if plano.ano(q) > 9999 else str(plano.ano(q)), 540, 330, 210, '#FFD23E'))
    medida(Q, q, L_(.02, -.60, -.093), L_(.13, -.60, -.093), 1186, 1238, '1 INCH', t=100, lado=1)
def nave(c, t, cor):
    g = cur([(-1., .05), (-.55, -.20), (.45, -.24), (1., .04), (.5, .24), (-.55, .24)], True, .8); d = cur([(-.40, -.18), (-.22, -.50), (.22, -.52), (.46, -.18)], True, .8); c.drawPath(d, F('#BFF6FF', .9)); c.drawPath(d, S(.05)); c.drawPath(g, F(cor, 1, gl((0, -.25), (0, .25), ['#FFFFFF', cor, '#5A4A7A'], [0, .5, 1]))); c.drawPath(g, S(.055)); [c.drawPath(el(x, .06, .07, .07), F('#FFE27A')) for x in (-.5, 0, .5)]; f = pol([(-1., .0), (-1.45 - .12 * math.sin(t * 40), .06), (-1., .13)]); c.drawPath(f, F('#7AE8FF', .9))
@uma
def _H2():
    z = -14.0; return [Ator('fut2', [(1232, (-1.95, -55.4, z))], {1202: dict(r=150, E=(.42, .2, -.8), D=(.42, .2, -.8)), 1290: dict(D=(.7, .5, .45), r=140), 1326: dict(r=80, D=(.45, .3, -.4))}, [(1202, 'uau'), (1326, 'duvida')], 1232, 1354, U=.66, sem=2, olhar=[(1202, (-8, 0, 0)), (1322, (0, -55.2, -12.6))], anda=False), Ator('fut1', [(1232, (-.15, -55.8, z))], {1202: dict(r=172, E=(.42, .2, -.8), D=(.42, .2, -.8)), 1308: dict(r=16, D=(.8, .35, .35), E=(.45, .3, -.35)), 1334: dict(D=(.62, .4, .5), cab=8)}, [(1202, 'uau'), (1300, 'duvida'), (1319, 'fala')], 1232, 1354, U=.66, sem=5, fala=(1319, 1345), olhar=[(1202, (2, 0, 0)), (1306, None)], anda=False), Ator('fut3', [(1232, (1.75, -55.3, z))], {1202: dict(r=-158, E=(.42, .2, -.8), D=(.42, .2, -.8)), 1300: dict(E=(.75, .4, .3)), 1328: dict(r=-70, E=(.45, .3, -.4))}, [(1202, 'confuso'), (1330, 'feliz')], 1232, 1354, U=.62, sem=8, olhar=[(1202, (8, 0, 0)), (1328, (0, -55.2, -12.6))], anda=False)]
def H2(Q, q):
    for i, (y, z, v, u, cor, d) in enumerate(((-10., 17., .34, 2.2, '#FF6AA8', 1), (-4., 24., .26, 1.7, '#46D0E8', -1), (-22., 11.5, .42, 1.5, '#FFD23E', -1))): x = d * ((q - 1290) * v + (-6, -10, 2)[i]); sprite(Q, q, (x, y, z + .3 * math.sin(q * .1 + i)), u, lambda c: (c.save(), c.scale(d, 1), nave(c, q / 30., cor), c.restore()), (-1.7, 1.7, -.8, .5), sombra=0)
    dep(Q, q, _H2())
# ---------------------------------------------------------------- I: a photo without names, the man who carved them, the blast
SEP = ('#E8CFA0', '#C8A670', '#6A4A30')
def foto(c, verso=False, k=1.):
    c.save(); c.scale(k, k); g = ret(-.62, -.46, .62, .46, .02); c.drawPath(g, F('#FFF8E8')); c.drawPath(g, S(.040))
    if verso: c.drawPath(ret(-.57, -.41, .57, .41, .01), F('#EAD9B8')); [c.drawPath(ret(x - .06, y - .06, x + .06, y + .06), F('#C9B48A', .6)) for x in (-.5, .5) for y in (-.34, .34)]; letra_m(c, '?', 0, .0, .62, '#D8302E')
    else:
        q = ret(-.55, -.39, .55, .34, .01); c.save(); c.clipPath(q, doAntiAlias=True); c.drawPath(q, F(SEP[0], 1, gl((0, -.4), (0, .35), ['#F6E6C2', '#D8B880'], None))); c.drawPath(el(0, .42, .9, .22), F(SEP[1])); E_ = .026
        for i, x in enumerate((-.38, -.13, .12, .37)):
            b = ret(x - .125, .12, x + .125, .60, .06); c.drawPath(b, F(('#8A6844', '#6A4A34', '#7A5A3E', '#5A3E2C')[i])); c.drawPath(b, S(E_)); h = el(x, -.02, .105, .125); c.drawPath(h, F('#F8E8CC')); c.drawPath(h, S(E_)); [c.drawPath(el(x + s * .036, -.03, .012, .016), F('#2E2028')) for s in (-1, 1)]; cb = cur([(x - .115, -.02), (x - .10, -.13), (x, -.165), (x + .10, -.13), (x + .115, -.02), (x + .06, -.095), (x - .06, -.095)], True, .7); c.drawPath(cb, F(('#EADCC0', '#A87A4A', '#6A4A30', '#4A3222')[i])); c.drawPath(cb, S(E_ * .8))
            if i == 2: [c.drawPath(el(x + s * .036, -.03, .030, .030), S(.012)) for s in (-1, 1)]; traco(c, [(x - .06, .045), (x, .025), (x + .06, .045)], [.012, .035, .012], '#4A3222')
            elif i == 3: d = cur([(x - .10, .0), (x - .07, .10), (x, .16), (x + .07, .10), (x + .10, .0), (x, .06)], True, .7); c.drawPath(d, F('#4A3222')); c.drawPath(d, S(E_ * .8)); hh = ret(x - .075, -.36, x + .075, -.13, .01); c.drawPath(hh, F('#3A2820')); c.drawPath(hh, S(E_)); c.drawLine(x - .13, -.13, x + .13, -.13, S(.035))
            else: c.drawLine(x - .03, .045, x + .03, .045, S(.014))
        c.restore(); c.drawPath(q, S(.016, SEP[2]))
    c.restore()
def _foto_mao(c, s, q):
    a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; t = lisa((q - 1386) / 13.); k = math.cos(math.pi * t); c.save(); c.translate(float(m[0]), float(m[1]) - .10); c.rotate(-3 + 2 * math.sin(q * .08)); c.scale(max(abs(k), .04) * 1.30, 1.30); foto(c, k < 0); c.restore()
EL['neta'] = D(EL['ruiva'], chapeu=None, topo=-.262, roupa=lambda *a: vestido(*a, cor=('#7CD0C0', '#3EA898', '#2E8276', '#174E46'), blusa='#FFF6E4'), h=1.08, w=(.22, .34))
@uma
def _I1(): return Ator('neta', [(1336, (0, .35))], {1306: dict(E=(.52, .62, -.62), D=(.52, .62, -.62), r=0), 1384: dict(cab=6), 1400: dict(cab=-8, inc=2)}, [(1306, 'sorri'), (1366, 'feliz'), (1398, 'confuso'), (1410, 'duvida')], 1336, 1424, U=.66, sem=2, frente=_foto_mao, extra=dict(zE=2, zD=2), sombra=.5)
def I1(Q, q): _I1().desenha(Q, q)
def _quem(c): letra_m(c, 'WHO?', 0, .0, .62, '#E8322E')
@uma
def _I2(): p = L_(-.185, -.66, -.235); return Ator('escul', [(1406, p)], {1376: dict(E=(.42, .4, -.45), D=(.55, .45, .15), r=30), 1430: dict(E=(.26, .52, .22), D=(.26, .52, .22), r=-6, ag=.16, ramp=5), 1452: dict(r=22), 1466: dict(r=-14)}, [(1376, 'orgulho'), (1428, 'medo'), (1452, 'susto'), (1464, 'medo')], 1406, 1483, U=1.12, sem=2, treme=.35, frente=lambda c, s, q: martelo_m()(c, s, q) if q < 1430 else None, sombra=.4, olhar=[(1376, L_(0, -.4, .1)), (1430, None)])
def I2(Q, q): _I2().desenha(Q, q, frente=1.); titulo(Q, q, 1416, 1434, '1938', xy=(540, 330), t=190); balao(Q, q, (690, 380), 215, 1435, 1483, _quem, mais(L_(-.185, -.66, -.235), .7, 0, 3.0))
def detonador(c, baixo=0.):
    h = -.98 + .32 * baixo; [c.drawLine(x, -.5, x, h, S(.06)) for x in (0,)]; c.drawLine(0, -.5, 0, h, S(.075)); c.drawLine(0, -.5, 0, h, S(.035, '#C8CCD8')); c.drawLine(-.26, h, .26, h, S(.13)); c.drawLine(-.26, h, .26, h, S(.075, '#3A3644')); g = ret(-.34, -.58, .34, 0, .03); c.drawPath(g, F('#D8302E', 1, gl((-.3, -.6), (.3, 0), ['#F0655A', '#D8302E', '#8A1E22'], None))); c.drawPath(g, S(.050)); letra_m(c, 'TNT', 0, -.28, .28, '#FFF6E4', esp=0)
@uma
def _I3(): return Ator('escul', [(1465, (-.98, -6.1))], {1435: dict(r=60, wE=0, wD=0, E=(.3, .62, .12), D=(.3, .62, .12), fr=4), 1482: dict(E=(.3, .62, -.45), D=(.3, .62, -.45), fr=26, ag=.34, ramp=3), 1492: dict(E=(.55, .3, .45), D=(.55, .3, .45), fr=0, ag=.4, r=140, ramp=4), 1512: dict(E=(.85, .2, .8), D=(.85, .2, .8), ag=0, r=150)}, [(1435, 'foco'), (1484, 'furia'), (1490, 'susto'), (1512, 'feliz')], 1465, 1552, U=.64, sem=3, anda=False, extra=dict(zE=2, zD=2))
def I3(Q, q):
    b = plano.BUM
    if q >= b:
        t = (q - b) / 30.; r = random.Random(5); L = []
        for j in range(54):
            a = r.uniform(0, 6.28); v = r.uniform(1.5, 6.); w = (r.uniform(-1.4, 1.4) + math.cos(a) * v * t, -.4 - v * 1.3 * t, r.uniform(.4, 5.) + r.uniform(1., 6.) * t - 5.4 * t * t)
            if w[2] < .05: continue
            p, z, f = proj(q, w)
            if z > .6: L.append((p, min(f / z * r.uniform(.06, .22), 62), r.uniform(0, 360) + t * 400 * r.choice((-1, 1)), z))
        Q.pinta(lambda c: [(c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(a), c.drawPath(pol([(-k, -k * .6), (k * .3, -k), (k, -k * .1), (k * .5, k * .9), (-k * .7, k * .7)]), F('#CFC4BA')), c.drawPath(pol([(-k, -k * .6), (k * .3, -k), (k, -k * .1), (k * .5, k * .9), (-k * .7, k * .7)]), S(max(2., k * .16), '#5A4E58')), c.restore()) for p, k, a, z in sorted(L, key=lambda x: -x[3])])
        poeira(Q, q, (0, -.6, 2.2), 3.4, b, 26, vida=30, cor=('#A8988A', '#D8CABC', '#FFFFFF'), alfa=.95, vz=.7, prof=False); poeira(Q, q, (0, -1.2, .6), 3.0, b + 2, 16, vida=34, cor=('#A8988A', '#D8CABC', '#FFFFFF'), alfa=.8, vz=.3, seed=4, prof=False)
        if q < b + 6: p, z, f = proj(q, (0, -.5, 2.6)); Q.estrela(float(p[0]), float(p[1]), 900 * (1 - (q - b) / 7.), '#FFE9A0', 1., q * 30, 8, .10); Q.estrela(float(p[0]), float(p[1]), 520 * (1 - (q - b) / 7.), '#FFFFFF', 1., q * 20, 8, .12)
    _I3().desenha(Q, q); sprite(Q, q, (-.42, -6.2, 0), .62, lambda c: detonador(c, lisa((q - 1481) / 4.)), (-.6, .6, -1.3, .2), sombra=.5)
    titulo(Q, q, b, b + 24, 'BOOM!', xy=(540, 360), t=260, cor='#FF7A3A')
# ---------------------------------------------------------------- J: he died before it was done
def luto(c, t):
    """shovel stuck in the rubble with his hat and scarf"""
    c.save(); c.rotate(7); c.drawLine(0, .02, 0, -1.55, S(.105)); c.drawLine(0, .02, 0, -1.55, S(.060, '#C08A54')); c.drawLine(-.15, -1.58, .15, -1.58, S(.12)); c.drawLine(-.15, -1.58, .15, -1.58, S(.07, '#C08A54'))
    for j, (l, w) in enumerate(((1.05, .11), (.80, .10))): n = 14; P = [(l * i / n, -1.18 + j * .07 + (.05 + .13 * i / n) * math.sin(i * .62 - t * 6 + j) + .16 * i / n) for i in range(n + 1)]; traco(c, P, [w + .06] * (n + 1), TR, 1, 40); traco(c, P, [w] * (n + 1), ('#D8303E', '#B8242E')[j], 1, 40)
    g = ret(-.13, -1.28, .13, -1.10, .05); c.drawPath(g, F('#D8303E')); c.drawPath(g, S(.032)); c.translate(0, -1.62); c.scale(.95, .95); B.HAT['slouch'](c, D(vira=0, hp=2)); c.restore()
def J1(Q, q):
    sprite(Q, q, (-.05, -1.9, 0), .86, lambda c: luto(c, q / 30.), (-1.2, 1.4, -2.4, .2), sombra=.6, frente=.1)
    neve(Q, q, (-3, 3, -5.0, -1., .2, 3.4), 46, 3, '#FFE0A8', .014, .003)
def _cordas(Q, q):
    z = plano.desce_J(q) + .62
    for (x, y, h), sx in (((-.72, .95, 1.12), -1), ((.74, .95, 1.12), 1)):
        a = proj(q, (x + .02 * math.sin(q * .3), y - .1, h + .04 * math.sin(q * .5)))[0]; b = proj(q, (sx * .38, .95, z))[0]; m = (a + b) / 2 + [0, 26]; Q.pinta(lambda c: (c.drawPath(cur([tuple(a), tuple(m), tuple(b)]), S(17)), c.drawPath(cur([tuple(a), tuple(m), tuple(b)]), S(9, '#E8C88A'))))
@uma
def _J2(): return [Ator('cient', [(1570, (-1.18, 1.05))], {1540: dict(r=62, E=(.3, .62, -.05), D=(.3, .62, -.05), fr=10, ag=.12), 1590: dict(fr=16, ag=.22), 1604: dict(fr=8)}, [(1540, 'foco'), (1600, 'sorri')], 1570, 1629, U=.62, sem=2, anda=False, olhar=[(1540, (0, .95, .6))]), Ator('cient2', [(1570, (1.20, 1.05))], {1540: dict(r=-62, E=(.3, .62, -.05), D=(.3, .62, -.05), fr=10, ag=.12), 1590: dict(fr=16, ag=.22), 1604: dict(fr=8)}, [(1540, 'foco'), (1600, 'feliz')], 1570, 1629, U=.62, sem=5, anda=False, olhar=[(1540, (0, .95, .6))])]
def J2(Q, q): dep(Q, q, _J2()); _cordas(Q, q); titulo(Q, q, 1581, 1622, '1998', xy=(540, 330), t=210)
# ---------------------------------------------------------------- K1: half a hat
@uma
def _K1(): return [Ator('guar_m', [(1611, (-.42, .75))], {1581: dict(E=(.42, .2, -.85), D=(.42, .2, -.85), r=6), 1622: dict(E=(.34, .45, .62), D=(.34, .45, .62), ramp=5), 1645: dict(E=(.42, .2, -.8), D=(.42, .2, -.8), inc=-2), 1664: dict(D=(.42, .42, .55), cab=5)}, [(1581, 'feliz'), (1645, 'orgulho'), (1660, 'duvida'), (1668, dict(c='triste', g=(0, -.7))), (1680, 'bravo')], 1611, 1689, U=.64, sem=2, extra=dict(zE=2, zD=2)), Bode([(1611, (1.22, .95, 0))], {1581: dict(pesc=26, cab=4, mast=1), 1676: dict(pesc=4, cab=-6, boca_=.9, mast=0, ramp=5)}, [(1581, dict(olho_='lido', g=(.4, 0))), (1666, dict(g=(.8, -.4)))], 1611, 1689, U=.98, dir=-1, sem=2, itens=[(1581, lambda c, t: (c.save(), c.translate(.05, .04), c.rotate(30), c.drawPath(pol([(-.05, -.05), (.12, -.08), (.16, .02), (.05, .07), (-.04, .04)]), F('#C9A468')), c.drawPath(pol([(-.05, -.05), (.12, -.08), (.16, .02), (.05, .07), (-.04, .04)]), S(.03)), c.restore())), (1676, None)])]
def K1(Q, q): dep(Q, q, _K1())
