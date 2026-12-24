# cena2d.py : the groom (you), the best man, the phone, one function per scene
from carro2d import *
from ator import CTX
NQ = plano.NQ
FALA = lambda q: float(plano.BOCA[min(max(int(q), 0), NQ - 1)])
def nevoa(Q, q, P, tam, a, b, n=2, seed=0, alfa=.5, vz=.9, vida=30): poeira(Q, q, P, tam, a, n, cont=(a, b), vida=vida, cor=('#CFEAF3', '#EEF9FC', '#FFFFFF'), vz=vz, seed=seed, alfa=alfa)
def volante(pose, base, lado): return prende(pose, (.24, .40 + lado * .16, 1.04), base)
def dentro(nome, pose, K, caras, q0, q1, y=.38, x=-.08, z=.03, U=.52, r=0, maos=False, **k):
    """somebody sitting in the car. r is added to the direction the car points to"""
    b = lugar(pose, x, y, z); rb = math.degrees(pose((q0 + q1) // 2)[1][2]) + 90; rb = (rb + 180) % 360 - 180
    K = {q: dict(d, r=rb + d.get('r', r)) for q, d in K.items()}
    if maos: k.update(liE=volante(pose, b, -1), liD=volante(pose, b, 1)); K[min(K)].update(wE=1, wD=1)
    return Ator(nome, [(q0, (0, 0, 0))], K, caras, q0, q1, U=U, base=b, sombra=0, extra=dict(pernas=[]), **k)
def janelas(Q, q, pose, desce=0., so=None):
    for lado in (1, -1):
        for a in ('ab', 'bc'):
            if so is None or (lado, a) in so: vidro_c(Q, q, pose(q), desce if (lado, a) == (1, 'ab') else 0., lado, qual=a)
# ---------------------------------------------------------------- the lake, from outside (A = first scene, Q = the jump that leads back to it)
@uma
def _A():
    n = dentro('noivo', plano.pose_A, {-70: dict(E=(-.4, .3), D=(.4, .3), ag=0), -58: dict(cab=-6), -40: dict(ag=.35, cab=10, ramp=3), -28: dict(ag=0, cab=0), 20: dict(r=-14), 44: dict(r=16), 58: dict(ag=.22, cab=6, ramp=3), 66: dict(ag=0)}, [(-70, 'esperto'), (-58, 'susto'), (-38, 'medo'), (-14, 'susto'), (24, 'medo'), (58, 'susto')], -70, 90, y=.46, maos=True, sem=2, treme=.25)
    p = dentro('padrinho', plano.pose_A, {-70: dict(E=(-.62, -.55), D=(.62, -.55)), -40: dict(E=(-.66, -.20), D=(.66, -.20), ag=.3, ramp=3), -24: dict(E=(-.46, -.02), D=(.46, -.02), ag=0), 14: dict(E=(-.40, -.06), D=(.40, -.06), r=24), 58: dict(E=(-.60, -.30), D=(.60, -.30), ag=.2, ramp=3)}, [(-70, 'uau'), (-38, 'grita'), (-16, 'susto'), (30, 'confuso'), (58, 'susto')], -70, 90, y=-.38, sem=6, U=.52, treme=.2); return p, n
def cena_lago(Q, t):
    p, n = _A(); pos = plano.pose_A(t); p.desenha(Q, t); n.desenha(Q, t); janelas(Q, t, plano.pose_A)
    for a, s_, dx in ((-40, 1.9, 0.), (-38, 1.5, -1.1), (-37, 1.5, 1.1)): espirro(Q, t, (dx, 4.2, .0), a, s_, 40, a + 60, 24)
    if t > -40: nevoa(Q, t, (-.5, 2.9, .02), .45, -38, 90, 1, 3, alfa=.22, vz=.2)
    for x, y, z, g in ((-.62, 3.0, .02, 1), (.95, 3.7, .02, 2)): bolhas(Q, t, (x, y, z), 4, 88, 22, g, .18, .35, 22, .045)
    if t >= 58: [espirro(Q, t, (x, y, .0), 60 + i, .45, 14, 5 + i, 22) for i, (x, y) in enumerate(((-.9, 2.6), (.75, 3.2)))]
def A(Q, q):
    cena_lago(Q, q); crono(Q, q, 44, 74, 60, 59, t=150, xy=(540, 262))
def Q(Q, q):
    c0 = CTX['cam']; CTX['cam'] = lambda x: c0(x + NQ); cena_lago(Q, q - NQ); CTX['cam'] = c0
# ---------------------------------------------------------------- on the road
@uma
def _B():
    n = dentro('noivo', plano.pose_B, {62: dict(ag=0), 86: dict(cab=-5, ag=.05), 108: dict(cab=6, r=-26), 122: dict(r=-34), 140: dict(r=-30)}, [(62, 'medo'), (90, 'susto'), (112, 'triste'), (124, 'duvida'), (146, 'uau')], 62, 156, maos=True, sem=2, treme=.12)
    p = dentro('padrinho', plano.pose_B, {62: dict(E=(-.44, .5), D=(.60, -.34), r=22), 72: dict(D=(.72, -.30)), 80: dict(D=(.58, -.38)), 88: dict(D=(.72, -.30)), 100: dict(D=(.46, .5), r=12), 126: dict(r=30, D=(.66, .10))}, [(62, 'feliz'), (100, 'sorri'), (124, 'uau')], 62, 156, y=-.40, sem=6); return p, n
def B(Q, q):
    p, n = _B(); p.desenha(Q, q); n.desenha(Q, q); janelas(Q, q, plano.pose_B); exclama(Q, q, tuple(no_carro(plano.pose_B(q), (.56, .02, 1.56))), 133, '#FFD23E', '!', .34, 22)
def _tela(Q, q, P, s, modo, fala, molhado=False, dirx=(-1, 0, 0)): parede(Q, q, P, 1., lambda c: (c.save(), c.scale(s, s), c.drawPath(ret(-.226, -.426, .226, .426, .05), F0('#1A1822')), c.drawPath(ret(-.226, -.426, .226, .426, .05), S(.010, '#C9D2DE')), tela_fone(c, q, fala, modo, molhado=molhado), c.restore()), (-.25 * s, .25 * s, -.45 * s, .45 * s), dirx=dirx, vol=False, frente=.10)
def C(Q, q):
    b = np.array(plano.pose_B(q)[0]); P = b + [.04, -.48 + .030 * .80, 1.00 + .42 * .80]; _tela(Q, q, P, .745, 'mapa', FALA(q) if 170 <= q < 194 else 0.)
    for j in range(3):
        if 171 <= q < 200: p, z, f = proj(q, P + [0, 0, .40 + .03 * j]); a = min(1, max(0, (q - 171 - 3 * j) / 5)); Q.pinta(lambda c: c.drawArc(skia.Rect.MakeLTRB(float(p[0]) - 60 - 45 * j, float(p[1]) - 30, float(p[0]) + 60 + 45 * j, float(p[1]) + 90), 215, 110, False, S(15, '#FFD23E', a)))
def D(Q, q):
    y = 9.46; escrito(Q, q, (-3.0, y, 1.62), 'LAKE', .34, rot=.12); escrito(Q, q, (-3.0, y, 1.28), 'DEEP!', .22, '#8A3A24', rot=.12)
    if q < 239: nevoa(Q, q, lambda k: (plano.pose_D(k)[0][0], plano.pose_D(k)[0][1] - 1.9, .1 + plano.pose_D(k)[0][2]), .55, 188, 224, 2, 2, alfa=.5, vz=.4, vida=16)
    for a, s_, dx in ((239, 6.5, 0.), (241, 5., -1.6), (242, 5., 1.8)): espirro(Q, q, (2.3 + dx, 31.0, -.9), a, s_, 44, a, 34)
    exclama(Q, q, (2.3, 26., 4.2), 224, '#FFD23E', '!', 3.4, 18)
# ---------------------------------------------------------------- first wrong idea: the door
@uma
def _E1():
    pt = lambda q: (-.18 + .03 * math.sin(q * .9), .80 + .10 * sum(math.exp(-((q - a) / 3.2) ** 2) for a in (276, 288, 301, 316, 330)), .98); b = lugar(plano.pose_E1, -.10, .36, .03); pose = plano.pose_E1
    K = {241: dict(r=52, E=(-.3, .2), D=(.3, .2), wE=1, wD=1, inc=0, ag=0)}
    for a in (276, 288, 301, 316, 330): K[a - 5] = dict(inc=-7, ag=.1, ramp=4); K[a - 1] = dict(inc=16, ag=0, ramp=3); K[a + 4] = dict(inc=3)
    n = Ator('noivo', [(241, (0, 0, 0))], K, [(241, 'foco'), (274, 'bravo'), (288, 'furia'), (304, 'confuso'), (314, 'furia'), (334, 'medo')], 241, 352, U=.52, base=b, sombra=0, sem=2, treme=.2, extra=dict(pernas=[]), liE=prende(pose, lambda q: tuple(np.array(pt(q)) + [.12, 0, .04]), b), liD=prende(pose, lambda q: tuple(np.array(pt(q)) + [-.14, 0, .02]), b))
    p = dentro('padrinho', pose, {241: dict(E=(-.44, .5), D=(.44, .5), r=48), 296: dict(E=(-.50, -.02), D=(.50, -.02)), 318: dict(cab=8)}, [(241, 'confuso'), (290, 'duvida'), (318, 'medo')], 241, 352, y=-.42, sem=6); return p, n
def E1(Q, q):
    p, n = _E1(); p.desenha(Q, q); n.desenha(Q, q); janelas(Q, q, plano.pose_E1); agua2d(Q, q, 1.0, seed=3)
    P = plano.pose_E1(q); W = lambda x, y, z: no_carro(P, (x, y, z)); [empurra(Q, q, W(x, 1.95 + .1 * i, z), W(x, .98, z), 292 + 4 * i, 349, .22, fase=i * 1.) for i, (x, z) in enumerate(((.50, .66), (.10, .44), (-.28, .66)))]
    for a in (276, 288, 301, 316, 330):
        if 0 <= q - a < 7: w = proj(q, W(-.3, .95, 1.05))[0]; Q.estrela(float(w[0]), float(w[1]), 130 * (1 - (q - a) / 7), '#FFE9A0', 1., a * 20, 5, .05)
    crono(Q, q, 254, 349, 53, 45)
# ---------------------------------------------------------------- second wrong idea: help is far away
CAB = lambda y, x=1.38: (lambda q: (.35 + math.cos(-G9 - .30) * x - math.sin(-G9 - .30) * y, 2.6 + math.sin(-G9 - .30) * x + math.cos(-G9 - .30) * y, 1.02))
G9 = math.pi / 2
@uma
def _F1():
    a = Ator('bombeiro', [(329, (0, 0, 0))], {329: dict(E=(-.40, .2), D=(.52, -.42), r=-14), 372: dict(D=(.70, -.62), r=-20), 386: dict(cab=8), 400: dict(E=(-.60, -.46), D=(.60, -.46), inc=-4), 412: dict(E=(-.66, -.30), D=(.66, -.30), inc=5), 424: dict(E=(-.62, -.52), D=(.62, -.52), inc=-4)}, [(329, 'fala'), (372, 'duvida'), (398, 'grita'), (426, 'bravo')], 329, 447, U=.56, sem=3, base=CAB(.52), sombra=0, extra=dict(pernas=[]))
    b = Ator('min3', [(329, (0, 0, 0))], {329: dict(E=(-.44, .4), D=(.44, .4), r=-10), 396: dict(r=30, cab=6)}, [(329, 'neutro'), (380, 'cansado')], 329, 447, U=.54, sem=8, base=CAB(-.52), sombra=0, extra=dict(pernas=[])); return a, b
def F1(Q, q):
    a, b = _F1(); a.desenha(Q, q); b.desenha(Q, q); esc = .92
    for j, (x0, y, k, v) in enumerate(((2.9, -.55, .60, .021), (4.5, -.15, .62, .021), (6.2, -.75, .56, .023), (1.0, -.35, .58, .020))):
        x = x0 - v * (q - 331) ; f = lambda c, k=k, j=j: (c.save(), c.scale(-1, 1), porco(c, q / 30. + j, olho_='ponto' if j % 2 else 'feliz', boca_=.3 * (j == 1), g=(.4, 0), anda=.85), c.restore()); sprite(Q, q, (x, y - 1.2, .04 + .02 * abs(math.sin(q * .3 + j))), k * esc, f, (-1.4, 1.4, -1.8, .2))
    titulo(Q, q, 383, 408, '10 MIN', xy=(540, 262), t=210); crono(Q, q, 412, 449, 41, 39.1, xy=(540, 262), t=150)
from porco2d import porco
# ---------------------------------------------------------------- third wrong idea: wait
@uma
def _G():
    n = dentro('noivo', plano.pose_G, {425: dict(ag=0, r=0), 440: dict(r=-46), 470: dict(cab=-6), 486: dict(cab=4), 514: dict(r=-50), 528: dict(cab=9)}, [(425, 'medo'), (444, 'duvida'), (470, 'uau'), (500, 'confuso'), (522, dict(o='meio', b='reta', s=(.01, 0)))], 425, 552, maos=True, sem=2)
    p = dentro('padrinho', plano.pose_G, {425: dict(E=(-.44, .3), D=(.44, .3), r=14), 446: dict(D=(.62, -.62), E=(-.44, .3), r=26), 463: dict(D=(.66, -.74)), 480: dict(D=(.52, .05), r=20), 508: dict(E=(-.70, -.46), D=(.70, -.46), r=0, inc=-5), 520: dict(E=(-.62, -.62, -.1), D=(.62, -.62, -.1), inc=-9, cab=-7)}, [(425, 'esperto'), (446, 'fala'), (462, 'orgulho'), (479, 'esperto'), (511, 'fala'), (540, 'feliz')], 425, 552, y=-.38, sem=6, fala=(512, 539)); return p, n
def G(Q, q):
    p, n = _G(); p.desenha(Q, q); n.desenha(Q, q); janelas(Q, q, plano.pose_G)
    if 480 <= q < 514:   # the film he saw
        k = salta(q - 480, .9, .4, .55) * min(1, (514 - q) / 5); h = no_carro(plano.pose_G(q), (-.08, -.38, 1.62)); a, z, f = proj(q, h); x, y = float(a[0]) + 175, float(a[1]) - 215
        def bal(c):
            c.save(); c.translate(x, y); c.scale(k, k); [(c.drawPath(el(px, py, r_, r_), F0('#FFFFFF')), c.drawPath(el(px, py, r_, r_), S(8, '#1A1420'))) for px, py, r_ in ((-118, 232, 17), (-92, 190, 27))]; g = cur([(-190, 0), (-150, -118), (-20, -160), (120, -140), (205, -40), (180, 80), (60, 150), (-110, 130)], True, .5); c.drawPath(g, F0('#FFFFFF')); c.drawPath(g, S(11, '#1A1420')); R = ret(-128, -92, 128, 72, 12); c.drawPath(R, F0('#2A1E3A')); c.save(); c.clipPath(R, doAntiAlias=True); u = (q - 480) / 34.; c.drawRect(skia.Rect.MakeLTRB(-128, 30 - 95 * u, 128, 72), F0('#3E9CC8')); c.save(); c.translate(0, 26 - 70 * u); c.rotate(-9); g1 = cur([(-50, -8), (-34, -48), (24, -48), (46, -8)], True, .4); c.drawPath(g1, F0('#DFF6FF')); c.drawPath(g1, S(7, '#1A1420')); g2 = ret(-86, -14, 86, 30, 18); c.drawPath(g2, F0('#FFD23E')); c.drawPath(g2, S(7, '#1A1420')); [(c.drawPath(el(wx, 30, 17, 17), F0('#1A1420')), c.drawPath(el(wx, 30, 7, 7), F0('#FFFFFF'))) for wx in (-48, 48)]; c.restore(); c.restore(); [c.drawRect(skia.Rect.MakeLTRB(-126 + i * 32, yy, -110 + i * 32, yy + 13), F0('#FFFFFF')) for i in range(8) for yy in (-110, 78)]; c.restore()
        Q.pinta(bal)
    crono(Q, q, 438, 549, 38, 29)
F0 = cheio
# ---------------------------------------------------------------- the nose goes down
@uma
def _H():
    n = dentro('noivo', plano.pose_H, {529: dict(ag=0, r=70), 574: dict(r=30), 600: dict(fr=8), 634: dict(E=(-.52, -.10), D=(.52, -.10), wE=0, wD=0, r=78, fr=0), 660: dict(E=(-.56, -.34), D=(.56, -.34), cab=6)}, [(529, 'confuso'), (556, 'duvida'), (590, 'susto'), (618, 'medo'), (656, 'susto')], 529, 693, maos=True, sem=2, treme=.2)
    p = dentro('padrinho', plano.pose_H, {529: dict(E=(-.6, -.5, -.1), D=(.6, -.5, -.1), r=50), 580: dict(E=(-.46, .1), D=(.46, .1)), 616: dict(E=(-.6, -.4), D=(.6, -.4))}, [(529, 'feliz'), (576, 'confuso'), (612, 'grita'), (640, 'medo')], 529, 693, y=-.42, x=-.22, sem=6); return p, n
def H(Q, q):
    p, n = _H(); p.desenha(Q, q); n.desenha(Q, q); janelas(Q, q, plano.pose_H, so=((1, 'ab'), (1, 'bc'))); P = plano.pose_H(q); k = salta(q - 566, .95, .35, .5) * (1 if q < 624 else max(0, 1 - (q - 624) / 8.))
    if q >= 566 and k > .02:
        a, z, f = proj(q, no_carro(P, (1.15, .80, .78))); r_ = f / z * .62 * k; Q.pinta(lambda c: (c.save(), c.translate(float(a[0]), float(a[1])), c.scale(r_, r_), c.rotate(-math.degrees(P[1][1])), c.scale(-1, 1), motor_rx(c, q), c.restore()))
    agua2d(Q, q, 1.3, seed=5)
    if 592 <= q < 640: w = no_carro(P, (1.95, .3, .55)); empurra(Q, q, w + np.array([.0, -.2, 1.25]), w + np.array([.0, -.2, .34]), 592, 632, .30, cor=('#FFF0A0', '#FFC62E', '#D8781E'))
    bolhas(Q, q, tuple(no_carro(P, (1.6, .8, .5))), 560, 690, 40, 4, .35, 1.4, 34, .05); crono(Q, q, 542, 690, 29, 21)
# ---------------------------------------------------------------- the one thing that still works
@uma
def _I():
    b = lugar(plano.pose_I, -.08, .38, .03); man = prende(plano.pose_I, lambda q: (.10, .655, 1.02), b); K = {670: dict(E=(-.40, .0), D=(.44, .3), r=0, ag=0), 690: dict(E=(-.50, -.05)), 712: dict(E=(-.36, .2), r=26), 724: dict(r=42, cab=5), 752: dict(D=(.40, .1), wD=1, ramp=12)}
    return Ator('noivo', [(670, (0, 0, 0))], K, [(670, 'medo'), (694, 'triste'), (714, 'duvida'), (734, 'uau'), (768, 'foco')], 670, 809, U=.52, base=b, sombra=0, sem=2, liD=man, extra=dict(pernas=[]))
def I(Q, q):
    p = _I2(); p.desenha(Q, q); _I().desenha(Q, q); janelas(Q, q, plano.pose_I, so=((1, 'ab'), (1, 'bc'))); w = no_carro(plano.pose_I(q), (.10, .665, .93))
    if q >= 738:
        a, z, f = proj(q, w); k = salta(q - 738, .8, .35, .5); Q.brilho(float(a[0]), float(a[1]), 190 * k, '#FFE27A', .45 + .15 * math.sin(q * .4)); circulo(Q, q, tuple(w), .16, 744, 800, '#FFD23E', 15)
    crono(Q, q, 683, 806, 20, 14)
@uma
def _I2(): return dentro('padrinho', plano.pose_I, {670: dict(E=(-.6, -.4), D=(.6, -.4)), 700: dict(E=(-.46, -.02), D=(.46, -.02), r=30)}, [(670, 'medo'), (720, 'confuso')], 670, 809, y=-.40, sem=6)
# ---------------------------------------------------------------- out
PJ = plano.pose_J
def _fora(q, q0, q1, y0, y1, x1, alto=.32):
    """local path from the seat through the window into the water"""
    u = min(max((q - q0) / float(q1 - q0), 0), 1); return (-.08 + (x1 + .08) * u, y0 + (y1 - y0) * u, .03 + alto * math.sin(math.pi * min(u, .8) / .8 * .9) - .38 * max(0, u - .55) / .45)
def _noP(q): return tuple(no_carro(PJ(q), _fora(q, 868, 888, .38, 1.55, -.05, .16)))
def _paP(q): y = -.40 + .80 * lisa_((q - 838) / 10.); return tuple(no_carro(PJ(q), (-.12, y, .03 + .10 * lisa_((q - 838) / 10.)))) if q < 848 else tuple(no_carro(PJ(q), _fora(q, 848, 866, .40, 1.60, .75, .14)))
lisa_ = plano.lisa
@uma
def _J():
    n = Ator('noivo', [(786, (0, 0, 0))], {786: dict(E=(-.40, .2), D=(.40, .2), r=-8), 802: dict(E=(-.10, .55), D=(.10, .5)), 813: dict(E=(-.5, .1), D=(.5, .1), ramp=3), 824: dict(D=(-.10, .40), E=(-.55, .3), r=10), 846: dict(E=(-.44, .3), D=(.44, .3), r=-20, inc=-8), 868: dict(E=(-.60, -.62), D=(.60, -.62), r=24, inc=0, ag=.1), 878: dict(E=(-.5, -.8), D=(.5, -.8), ag=-.05), 889: dict(E=(-.8, .0), D=(.8, .0))}, [(786, 'foco'), (814, 'esperto'), (850, 'susto'), (866, 'foco'), (886, 'grita')], 786, 905, U=.52, base=_noP, sombra=0, sem=2, extra=dict(pernas=[]))
    p = Ator('padrinho', [(786, (0, 0, 0))], {786: dict(E=(-.46, .0), D=(.46, .0), r=20), 838: dict(E=(-.6, -.5), D=(.6, -.5), r=24), 850: dict(E=(-.35, -.95), D=(.35, -.95), ag=-.08, inc=-34, r=0, ramp=4), 868: dict(inc=0), 866: dict(E=(-.8, .0), D=(.8, .0)), 880: dict(E=(-.7, -.3), D=(.7, -.3))}, [(786, 'medo'), (836, 'uau'), (848, 'feliz'), (866, 'susto'), (876, 'uau')], 786, 905, U=.52, base=_paP, sombra=0, sem=6, extra=dict(pernas=[])); return p, n
LISTA = (('BELT', 806), ('WINDOW', 828), ('KIDS', 852), ('YOU', 878))
def lista(Q, q, q0, itens, x=62, y=205, t=64):
    def f(c):
        for i, (tx, a) in enumerate(itens):
            yy = y + i * 100; k = min(1., max(0., salta(q - q0 - 3 * i, .9, .4, .5))) if q >= q0 + 3 * i else 0
            if k < .05: continue
            ok = q >= a + 8; c.save(); c.translate(x, yy); c.scale(k, k); g = ret(0, -42, 84 + 46 + skia.Font(fonte(), t).measureText(tx), 42, 22); c.drawPath(g, F0('#15121C', .88)); b = ret(16, -26, 68, 26, 10); c.drawPath(b, F0('#3EC46A' if ok else '#FFFFFF')); c.drawPath(b, S(6, '#1A1420')); m = salta(q - a - 8, .8, .45, .6) if ok else 0
            if ok: c.save(); c.translate(42, 0); c.scale(m, m); c.drawPath(pol([(-15, 0), (-4, 13), (22, -22)], False), S(12, '#FFFFFF')); c.restore()
            letra(c, tx, 88, 0, t, '#FFD23E' if ok else '#FFFFFF', ancora=0, esp=0); c.restore()
    Q.pinta(f, alfa=min(1, max(0, (900 - q) / 5)))
def J(Q, q):
    p, n = _J(); d = plano.lisa((q - 824) / 14.); L_ = [(848, p, _paP), (868, n, _noP)]; dentro_ = [a for q0, a, _ in L_ if q < q0]; fora = [a for q0, a, _ in L_ if q >= q0]
    [a.desenha(Q, q) for a in dentro_]; janelas(Q, q, PJ, d); [a.desenha(Q, q) for a in fora]
    if q < 815:   # seat belt, then it flies back
        u = 0 if q < 808 else min(1, (q - 808) / 7.); b = np.array(_noP(q)); A_, B_ = no_carro(PJ(q), (-.20, .58, 1.20)), no_carro(PJ(q), (-.02, .20 + .36 * u, .72 + .42 * u)); P = quad(Q, q, [A_, B_, B_, A_])
        if P: camada_z(Q, q, lambda c: (c.drawLine(*P[0], *P[1], S(24, '#1A1420')), c.drawLine(*P[0], *P[1], S(14, '#C8CEDA')), c.drawPath(el(*P[1], 17, 17), F0('#FF4A3A')), c.drawPath(el(*P[1], 17, 17), S(5, '#1A1420'))), proj(q, A_)[1] - .1, .3)
    for a, P in ((864, no_carro(PJ(866), (.75, 1.6, .5))), (886, no_carro(PJ(888), (-.05, 1.55, .5)))): espirro(Q, q, (float(P[0]), float(P[1]), .0), a, .62, 34, a, 20)
    nevoa(Q, q, (.1, 3.35, .02), .5, 788, 902, 2, 3, alfa=.25, vz=.2); lista(Q, q, 797, LISTA)
# ---------------------------------------------------------------- why: push against slide
PK = ((0, 0, -.30), (0, 0, -G9))
@uma
def _K():
    E_ = (904, 918, 933, 946); K = {882: dict(r=78, E=(-.3, .1), D=(.3, .1), wE=1, wD=1, inc=0)}
    for a in E_: K[a - 5] = dict(inc=-4, fr=2, ag=.10, ramp=4); K[a - 1] = dict(fr=20, ag=.16, ramp=3); K[a + 4] = dict(fr=8)
    K[956] = dict(wE=0, wD=0, E=(-.44, .5), D=(.44, .2), fr=0, ag=0, r=70); K[964] = dict(D=(.62, .05), ramp=4); K[984] = dict(E=(-.55, .2), D=(.62, -.40), r=50)
    mao = lambda s: (lambda q: (-.30 + .12 * sum(math.exp(-((q - a) / 3.4) ** 2) for a in E_), -.02 + s * .22, 1.10)); return Ator('noivo', [(882, (-.98, .15, 0)), (955, (-.98, .15, 0)), (975, (-.72, .10, 0))], K, [(882, 'furia'), (920, 'bravo'), (934, 'furia'), (948, 'cansado'), (958, 'duvida'), (972, 'uau'), (984, 'feliz')], 882, 1012, U=.60, sem=2, liE=mao(1), liD=mao(-1), treme=.2)
def K(Q, q):
    _K().desenha(Q, q); P = lambda x, y, z: (x, y, z); vidro_c(Q, q, ((0, -.0, -.30), (0, 0, -G9)), plano.JAN_K(q), 1, 1.55, alfa=.26, qual='ab') if False else _vidro_K(Q, q)
    agua2d(Q, q, -1.35, .10, 9., plano.NIVEL_K, seed=7, alfa=(.10, .20, .30)); [empurra(Q, q, (1.55 + .1 * i, y, z), (.24, y, z), 895 + 4 * i, 962, .34, fase=i * 1.1) for i, (y, z) in enumerate(((-.55, .85), (.05, .45), (.55, .85)))]
    if q >= 962: nada(Q, q, (1.9 - .012 * (q - 962), -.3, .62 + .04 * math.sin(q * .15)), .30, -1, -8, olho_='anel', g=(-.6, -.6), pu=.024, boca_='o', nada=1.4, sobr_=(-.03, -10))
    if q >= 978: k = salta(q - 978, .9, .35, .55); p, z, f = proj(q, (0, -.1, 2.62)); Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.scale(k, k), c.drawPath(el(0, 0, 92, 92), F0('#3EC46A')), c.drawPath(el(0, 0, 92, 92), S(13, '#1A1420')), c.drawPath(pol([(-42, 2), (-12, 34), (46, -34)], False), S(26, '#FFFFFF')), c.restore()))
def _vidro_K(Q, q):
    """the glass of the big door (same frame as the 3D pillars)"""
    v = lambda p: no_carro(PK, (np.array(p) + [0, -.80, 0]), 1.55); J_ = {a: np.array(b) for a, b in JAN.items()}; k = 1 - plano.JAN_K(q)
    if k < .03: return
    W_ = [v(J_['a0']), v(J_['b0']), v(J_['b0'] + (J_['b1'] - J_['b0']) * k), v(J_['a0'] + (J_['a1'] - J_['a0']) * k)]; P = quad(Q, q, W_)
    if P: A_, B_, C_, D_ = map(np.array, P); m = lambda u, w: tuple(map(float, (A_ * (1 - u) + B_ * u) * (1 - w) + (D_ * (1 - u) + C_ * u) * w)); z = min(proj(q, w)[1] for w in W_); camada_z(Q, q, lambda c: (c.drawPath(pol(P), F0('#BFEAF4', .34)), c.save(), c.clipPath(pol(P)), [c.drawPath(pol([m(u, 0), m(u + w, 0), m(u + w + .25, 1), m(u + .25, 1)]), F0('#FFFFFF', .5)) for u, w in ((.15, .13), (.35, .05))], c.restore(), c.drawPath(pol(P), S(5, '#F4FFFF', .9)), c.drawLine(*map(float, C_), *map(float, D_), S(13, '#FFFFFF'))), z, 1.2)
# ---------------------------------------------------------------- a door in a storm; the wind is a lake
@uma
def _L():
    G_ = (1014, 1032, 1049); K = {989: dict(r=84, E=(-.3, .1), D=(.3, .1), wE=1, wD=1, fr=12, ag=.12)}
    for a in G_: K[a - 6] = dict(fr=26, ag=.20, ramp=5); K[a + 5] = dict(fr=6, ag=.10, ramp=4)
    K[1066] = dict(fr=10); K[1088] = dict(fr=-4, ag=0); K[1100] = dict(fr=22, ag=.22)
    def mao(s, z): return lambda q: (-.10 - .50 * math.sin(-plano.porta_L(q)) * 0 + .55 * math.sin(plano.porta_L(q)), .94 - .55 * math.cos(plano.porta_L(q)) + s * .16, z)
    return Ator('noivo', [(989, (-.72, .30, 0))], K, [(989, 'foco'), (1012, 'furia'), (1040, 'cansado'), (1048, 'furia'), (1066, 'duvida'), (1088, 'susto'), (1108, 'medo')], 989, 1142, U=.60, sem=2, treme=.2, liE=mao(1, 1.22), liD=mao(-1, 1.12), olhar=[(989, None), (1086, (1.6, .2, 1.5)), (1110, None)])
def L(Q, q):
    _L().desenha(Q, q); r = random.Random(4); al = 1 if q < 1074 else max(0, 1 - (q - 1074) / 16.)
    if al > 0:
        T_ = []
        for j in range(26):
            z = r.uniform(.1, 3.6); y = r.uniform(-.7, 2.4); u = (r.random() + q * r.uniform(.030, .055)) % 1; x = 5.6 - 5.3 * u; w = .10 * math.sin(u * 7 + j); a, za, f = proj(q, (x, y, z + w)); b, _, _ = proj(q, (x + r.uniform(.5, 1.2), y, z + w + .05)); T_.append((a, b, f / za * r.uniform(.010, .024), math.sin(math.pi * u)))
        Q.pinta(lambda c: [c.drawLine(*map(float, a), *map(float, b), S(k, '#FFFFFF', .75 * s_)) for a, b, k, s_ in T_], alfa=al)
        for j in range(12):
            u = (r.random() + q * r.uniform(.020, .034)) % 1; w = (5.4 - 5.1 * u, r.uniform(-.6, 1.6), r.uniform(.4, 3.2) + .3 * math.sin(u * 9 + j)); p, z, f = proj(q, w); k = f / z * .075; an = q * 21 + j * 50; Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(an), c.drawPath(cur([(-k, 0), (0, -k * .55), (k, 0), (0, k * .55)], True, .8), F0(('#7A9A3E', '#C8862E', '#5E8C48')[j % 3])), c.drawPath(cur([(-k, 0), (0, -k * .55), (k, 0), (0, k * .55)], True, .8), S(3.5)), c.restore()), alfa=al)
        [empurra(Q, q, (2.3, .3 + .1 * i, z), (.75, .3 + .1 * i, z), 1010 + 5 * i, 1078, .30, cor=('#FFFFFF', '#DCE6F4', '#93A6C4'), fase=i) for i, z in enumerate((1.75, .85))]
    lv = plano.agua_L(q)
    if q >= 1074:
        agua2d(Q, q, -.85, .13, 9., lv, seed=9, alfa=(.12, .22, .34), bolha_=q > 1100); [espirro(Q, q, (x, .6, 0.2), a, 1.0, 16, a, 22) for a, x in ((1082, 2.0), (1084, 3.0), (1087, 2.5))]
    if q >= 1092:
        x = 3.4 - 2.35 * plano.lisa((q - 1092) / 30.); nada(Q, q, (x, -.2, 1.62 + .05 * math.sin(q * .13)), .46, -1, -4, olho_='anel', g=(-.7, .1), pu=.028, boca_='o', nada=1.5, sobr_=(-.03, -8)); nada(Q, q, (4.6 - 2.3 * plano.lisa((q - 1096) / 40.), .8, 2.45), .32, -1, 4, cor=ROSAP, olho_='ponto', boca_='sorriso', nada=1.7); [empurra(Q, q, (2.1, -.3, z), (.35, -.3, z), 1108 + 4 * i, 1139, .34, fase=i) for i, z in enumerate((.95, .40))]
# ---------------------------------------------------------------- too late: the window is stuck
@uma
def _M():
    b = lugar(plano.pose_M, -.06, .38, .03); man = prende(plano.pose_M, lambda q: (.10 + .10 * math.sin(q * 1.1) * (q < 1196), .62, .98 + .06 * math.cos(q * 1.1) * (q < 1196)), b)
    n = Ator('noivo', [(1120, (0, 0, 0))], {1120: dict(r=24, E=(-.3, .1), D=(.3, .1), wE=1, wD=1, ag=.0), 1194: dict(wE=0, wD=0, E=(-.50, -.02), D=(.42, -.30), inc=-8, ramp=3), 1212: dict(E=(-.72, -.34), D=(.72, -.34), inc=0)}, [(1120, 'foco'), (1150, 'furia'), (1194, 'susto'), (1206, 'confuso'), (1214, 'medo')], 1120, 1237, U=.52, base=b, sombra=0, sem=2, treme=.5, extra=dict(pernas=[]), liE=man, liD=man, frente=_quebrada)
    p = dentro('padrinho', plano.pose_M, {1120: dict(E=(-.6, -.35), D=(.6, -.35), r=20), 1196: dict(cab=10)}, [(1120, 'medo'), (1196, 'triste')], 1120, 1237, y=-.44, x=-.20, sem=6); return p, n
def _quebrada(c, s, q):
    if q >= 1196: x, y = mao_de(s); c.save(); c.translate(x, y); c.rotate(-24 + 5 * math.sin(q * .4)); [c.drawLine(0, .06, 0, -.30, S(w, k)) for w, k in ((.105, TR), (.060, '#C9D2DE'))]; c.drawPath(el(0, -.32, .075, .075), F0('#2A2630')); c.drawPath(el(0, -.32, .075, .075), S(.03)); c.restore()
def M(Q, q):
    p, n = _M(); neve(Q, q, (-3, 3.5, 1.2, 7, -.5, 4), 60, 2); p.desenha(Q, q); n.desenha(Q, q); janelas(Q, q, plano.pose_M, so=((1, 'ab'), (1, 'bc'))); P = plano.pose_M(q); W = lambda x, y, z: no_carro(P, (x, y, z)); [empurra(Q, q, W(*a), W(*b), 1158 + 4 * i, 1230, .17, fase=i, bate=.05) for i, (a, b) in enumerate((((1.05, 1.0, 1.95), (.52, .85, 1.52)), ((-1.05, 1.0, 1.62), (-.36, .85, 1.42))))]
    bolhas(Q, q, tuple(W(.9, .9, 1.0)), 1124, 1230, 34, 3, .3, 1.8, 34, .05); bolhas(Q, q, tuple(W(-.7, .9, 1.1)), 1124, 1230, 26, 8, .3, 1.8, 34, .045); nada(Q, q, (-.95 + .0075 * (q - 1131), 2.4, 2.02 + .04 * math.sin(q * .14)), .25, 1, 6, olho_='anel', g=(.5, .6), pu=.024, boca_='o', nada=1.4, sobr_=(-.03, -10))
    if q >= 1213:
        k = salta(q - 1213, .9, .4, .5); a = proj(q, W(.30, .8, 1.30))[0]; r_ = 150 * k; Q.pinta(lambda c: [c.drawLine(float(a[0]) - r_ * sx, float(a[1]) - r_, float(a[0]) + r_ * sx, float(a[1]) + r_, S(w, cr)) for w, cr in ((66, '#1A1420'), (42, '#FF3B2E')) for sx in (-1, 1)])
# ---------------------------------------------------------------- on the shore
@uma
def _N():
    n = Ator('noivo', [(1214, (.62, 1.55))], {1214: dict(E=(-.46, .75), D=(.46, .75), r=-10), 1246: dict(D=(.50, -.44), r=-16), 1272: dict(r=-168, D=(.50, -.40)), 1298: dict(D=(.50, .70), E=(-.46, .75), ag=.05)}, [(1214, 'cansado'), (1236, 'feliz'), (1250, 'fala'), (1268, 'uau')], 1214, 1325, U=.60, sem=2, frente=lambda c, s, q: (pinga(c, s, q, 8, 2), fone_mao('mapa', .55, 'D', lambda q: 1238 < q < 1300, ang=lambda q: 8, molhado=True)(c, s, q)), olhar=[(1214, None), (1272, (1.5, 11, 0)), (1312, None)])
    p = Ator('padrinho', [(1214, (-.72, 1.95))], {1214: dict(E=(-.46, .8), D=(.46, .8), r=16), 1226: dict(E=(-.36, .5), D=(.36, .5), ag=.18, fr=14), 1244: dict(ag=0, fr=0, E=(-.46, .8), D=(.46, .8)), 1270: dict(r=160), 1296: dict(D=(.40, -.40))}, [(1214, 'cansado'), (1232, 'feliz'), (1262, 'uau')], 1214, 1325, U=.60, sem=6, frente=lambda c, s, q: pinga(c, s, q, 8, 5), olhar=[(1214, None), (1270, (1.5, 11, 0))]); return [p, n]
def N(Q, q):
    P = plano.pose_N(q)[0]; bolhas(Q, q, (P[0], P[1] - .8, -.1), 1226, 1322, 40, 3, .9, .5, 24, .11); [espirro(Q, q, (P[0], P[1] - 1., -.1), a, s_, 30, a, 30) for a, s_ in ((1288, 1.5), (1295, 2.4))]
    pinta(Q, q, _N()); [poca(Q, q, (x, y, .02), .42 * min(1, (q - 1200) / 40.)) for x, y in ()]; titulo(Q, q, 1296, 1322, 'GLUG!', xy=(600, 420), t=190)
# ---------------------------------------------------------------- the wedding
CONV = ('fazend', 'velho1', 'moderna', 'riso2', 'xale', 'leitor2', 'roxa', 'riso3', 'verm', 'pal', 'barba', 'riso1')
def _povo(q0, q1, vira):
    T = []; r = random.Random(5); k = 0
    for i, y in enumerate((1.5, 3.05, 4.6, 6.15, 7.7)):
        for sd in (-1, 1):
            for x in (1.72, 2.55, 3.3)[:3 if i < 3 else 2]:
                q_ = vira(y) + r.randint(-5, 6); al = lambda q, y=y: (0, _yn(q), 1.5); T.append(Ator(CONV[k % 12], [(q0, (sd * x, y + .12, .10))], {q0: dict(E=(-.36, .75), D=(.36, .75), r=0), q_: dict(r=-sd * 52), q_ + 8: dict(E=(-.40, .2), D=(.40, .2), inc=-3 * sd)}, [(q0, r.choice(('sorri', 'feliz', 'calmo'))), (q_ + 4, r.choice(('susto', 'confuso', 'duvida', 'susto')))], q0, q1, U=.56 * r.uniform(.95, 1.04), sem=k * 3, sombra=.3, olhar=[(q0, None), (q_, al)])); k += 1
    return T
def _yn(q): return 6.7 - 5.1 * min(max((q - 1306) / 118., 0), 1)
def peixe_bolso(c, s, q):
    """a live fish in the breast pocket"""
    a = 14 * math.sin(q * .75) * (.35 + .65 * (math.sin(q * .16) > .1)); c.save(); c.translate(.26, .86); c.rotate(-72 + a); c.scale(.30, .30); peixe(c, q / 30., olho_='anel', g=(.3, -.3), boca_='o', nada=2.4); c.restore(); c.save(); c.translate(.23, .98); g = pol([(-.13, -.02), (.14, -.05), (.12, .15), (-.10, .17)]); c.drawPath(g, F0('#30324E')); c.drawPath(g, S(.022)); c.restore()
def _alga(c, s, q): traco(c, [(-.34, -.38), (-.10, -.52), (.16, -.46), (.36, -.30), (.42, .02)], [.07, .10, .10, .08, .03], TR, 1, 26); traco(c, [(-.34, -.38), (-.10, -.52), (.16, -.46), (.36, -.30), (.42, .02)], [.04, .07, .07, .05, .015], '#4EA85A', 1, 26)
def _noivo_w(q0, q1): return Ator('noivo', [(1304, (.0, 6.7)), (1412, (.10, 1.55), 'lin')], {1304: dict(E=(-.50, .7), D=(.50, .7), r=0), 1412: dict(E=(-.46, .85), D=(.46, .85), r=0), 1428: dict(cab=-5), 1438: dict(cab=6), 1446: dict(D=(-.05, .42), cab=9, ramp=6), 1458: dict(D=(.74, .02, .55), cab=0, ramp=7), 1490: dict(inc=-3)}, [(1304, 'cansado'), (1352, 'sorri'), (1402, dict(o='anel', b='dentes', s=(-.02, -18), pu=.026)), (1438, 'confuso'), (1458, 'medo'), (1478, 'susto'), (1490, 'medo')], q0, q1, U=.62, sem=2, frente=_no_frente, tras=None, olhar=[(1304, None), (1416, (-1., .9, 1.3)), (1440, (.1, .9, 1.0)), (1462, None)])
def _no_frente(c, s, q): peixe_bolso(c, s, q); _alga(c, s, q); pinga(c, s, q, 8, 2); fone_mao('chegou', 1.35, 'D', lambda q: q >= 1452, FALA, True, lambda q: 4 * math.sin(q * .3))(c, s, q)
def _padr_w(q0, q1): return Ator('padrinho', [(1304, (-.55, 8.1)), (1420, (-.62, 3.1), 'lin')], {1304: dict(E=(-.55, .6), D=(.55, .6)), 1330: dict(D=(.70, -.45)), 1342: dict(D=(.60, -.60)), 1354: dict(D=(.74, -.42)), 1366: dict(D=(.60, -.60)), 1380: dict(D=(.5, .7))}, [(1304, 'feliz'), (1424, 'orgulho'), (1470, 'feliz')], q0, q1, U=.62, sem=6, frente=lambda c, s, q: pinga(c, s, q, 7, 5))
@uma
def _O(): return _povo(1302, 1412, lambda y: 1310 + int(max(0, 7.4 - y) * 9)) + [_noivo_w(1302, 1412), _padr_w(1302, 1412)]
def O(Q, q):
    for k in range(14):
        y = 8.2 - k * .5
        if _yn(q) < y - .25: poca(Q, q, (.05 + .10 * (-1) ** k, y, .035), .16, a=.7)
    pinta(Q, q, _O())
@uma
def _P():
    b = Ator('noiva', [(1389, (-1.02, .55))], {1389: dict(E=(-.16, .42), D=(.16, .42), r=48), 1432: dict(cab=5), 1470: dict(cab=-4)}, [(1389, 'susto'), (1414, dict(o='meio', b='reta', s=(.02, 6, -.05, -6), g=(.6, 0))), (1470, 'bravo')], 1389, 1512, U=.60, sem=9, tras=veu, frente=lambda c, s, q: (noivinha(c, s, q), buque(c, s, q)), olhar=[(1389, (.1, 1.5, 1.4))])
    return _povo(1389, 1512, lambda y: 1360) + [_noivo_w(1302, 1512), _padr_w(1302, 1512), b]
def P(Q, q):
    pinta(Q, q, _P())
    if 1437 <= q < 1456: p, z, f = proj(q, (.18, 1.45, 1.02)); Q.brilho(float(p[0]), float(p[1]), 150, '#8AF0B0', .55 + .25 * math.sin(q * 1.4))
