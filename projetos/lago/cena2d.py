# cena2d.py : the 2D characters and drawn effects, one function per scene
from elenco_lago import *
VT = plano.VT; ZL = plano.LAGO
def nevoa(Q, q, P, tam, a, b, n=2, seed=0, alfa=.5, vz=.9, vida=30): poeira(Q, q, P, tam, a, n, cont=(a, b), vida=vida, cor=('#CFEAF3', '#EEF9FC', '#FFFFFF'), vz=vz, seed=seed, alfa=alfa)
@uma
def _A():
    p = Ator('pesc', [(0, (-.86, .30))], {0: dict(E=(-.44, .80), D=(.50, -.16), r=10, cab=3), 36: dict(r=60), 50: dict(E=(-.70, -.30), D=(.80, .16), r=16, inc=-6, ag=.12), 76: dict(inc=-3, ag=.05, r=150)}, [(0, 'feliz'), (40, 'duvida'), (52, 'susto'), (74, 'medo')], 0, 97, U=.60, sem=2, frente=mao_pizza(.42), olhar=[(0, None), (34, (0, 20, -6)), (54, None), (74, (0, 20, -6))])
    c = Ator('chefe_s', [(0, (1.42, .72))], {0: dict(E=(-.66, -.42), D=(.66, -.40), r=-150, ag=.1), 30: dict(r=-170, ag=0), 58: dict(r=-20, E=(-.34, -.36), D=(.34, -.34)), 80: dict(inc=4)}, [(0, 'medo'), (56, 'grita'), (80, 'medo')], 0, 97, U=.60, sem=5, treme=.25, olhar=[(0, (0, 20, -6)), (56, None)]); return [p, c]
def A(Q, q):
    r = random.Random(3); nevoa(Q, q, (VT[0], VT[1] - 1, ZL + .5), 6., 0, 97, 2, alfa=.13, vz=.5, vida=40); pinta(Q, q, _A())
def zz(Q, q, P, q0, q1):
    for j in range(3):
        t = (q - q0 - j * 13) % 39
        if q0 + j * 13 <= q < q1: p, z, f = proj(q, (P[0] + .10 + t * .010, P[1], P[2] + t * .018)); k = f / z * (.10 + .004 * t); Q.pinta(lambda c: letra(c, 'Z', float(p[0]), float(p[1]), k, '#FFFFFF'), alfa=max(0, min(1, (39 - t) / 12)))
def _pesca(q0, q1, base, K, caras, **k): return Ator('pesc', [(q0, (0, 0, 0))], K, caras, q0, q1, U=.56, sem=3, base=base, sombra=0, Lp=.72, frente=k.pop('frente', vara()), **k)
BO = lambda q: (.85 - .20, 9.02, .16 + .045 * math.sin(q * .11))
@uma
def _B(): return [_pesca(79, 196, BO, {79: dict(E=(-.40, .55), D=(.34, .50), r=26)}, [(79, 'sorri')])]
def B(Q, q):
    pinta(Q, q, _B()); y = 1.84
    escrito(Q, q, (-.35, y, 1.46), 'LAKE', .20); escrito(Q, q, (-.35, y, 1.245), 'PEIGNEUR', .265, '#8A3A24'); escrito(Q, q, (-.35, y, 1.02), 'LOUISIANA', .13); titulo(Q, q, 104, 172, '1980', xy=(540, 380), t=250)
@uma
def _B2(): return [_pesca(178, 268, BO, {178: dict(E=(-.36, .52), D=(.30, .52), r=14, cab=4), 206: dict(E=(-.24, .10), cab=9, inc=-3), 230: dict(cab=14, E=(-.40, .62), inc=-5), 250: dict(cab=17)}, [(178, 'cansado'), (208, dict(o='fecho', b='o', s=(-.02, -16), bk=1.2)), (228, dict(o='dorme', b='linha', s=(0, -8)))])]
def B2(Q, q): titulo(Q, q, 188, 262, '10 FT', P=(-.75, 9.0, 2.25), t=112); pinta(Q, q, _B2()); zz(Q, q, (.72, 9., 1.75), 228, 268)
TB = lambda dz, dx=0: (lambda q: (dx + (.012 if q < 318 else .035) * math.sin(q * 2.3), 1.10, dz))
@uma
def _C():
    a = Ator('oper', [(250, (.62, .95))], {250: dict(E=(-.50, .30), D=(-.20, .10), wE=1, wD=1, r=-60, ag=.10), 268: dict(ag=.02), 280: dict(ag=.12), 292: dict(ag=.02), 304: dict(ag=.16, inc=-8), 321: dict(ag=.32, inc=-14, ramp=3), 340: dict(ag=.10, inc=8), 348: dict(ag=.36, inc=-16, ramp=3), 358: dict(ag=.2)}, [(250, 'foco'), (300, 'bravo'), (321, 'furia'), (340, 'medo'), (350, 'furia')], 250, 369, U=.60, sem=2, liE=TB(1.22, .02), liD=TB(1.0, .06), treme=.12)
    b = Ator('oper2', [(250, (.10, 1.75))], {250: dict(E=(-.40, .2), D=(.40, .2), wE=1, wD=1, r=0, ag=.08), 321: dict(ag=.30, ramp=3), 340: dict(ag=.1), 348: dict(ag=.34, ramp=3)}, [(250, 'foco'), (308, 'bravo'), (321, 'furia'), (342, 'medo')], 250, 369, U=.58, sem=7, liE=TB(1.45, -.06), liD=TB(1.62, .06), treme=.12)
    c = Ator('chefe_s', [(250, (-.98, .62))], {250: dict(E=(-.40, .30), D=(.40, .30), r=24), 296: dict(D=(.74, .02), r=34, inc=3), 316: dict(E=(-.50, .60), D=(.50, .60), inc=-4), 334: dict(D=(.86, -.10), E=(-.30, -.10), fr=10, inc=8, r=44), 347: dict(D=(.84, .16), fr=16, ramp=3), 356: dict(D=(.80, -.20))}, [(250, 'orgulho'), (296, 'neutro'), (318, 'duvida'), (334, 'ordem'), (361, 'bravo')], 250, 369, U=.62, sem=4, fala=(336, 360), olhar=[(250, None), (290, (0, 1.1, 1.4))]); return [a, b, c]
def C(Q, q):
    pinta(Q, q, _C())
    if q >= 318: [Q.estrela(*map(float, proj(q, (0, 1.0, .25))[0]), 150 * max(0, 1 - (q - a) / 7), '#FFE9A0', 1., a * 20, 5, .05) for a in (321, 348) if 0 <= q - a < 7]; poeira(Q, q, (0, 1., .25), .7, 321, 8, vida=26, cor=('#B8A89A', '#DCD0C4', '#FFFFFF')); exclama(Q, q, (.02, 1.0, 2.55), 323, dur=34, esc=1.1)
@uma
def _D():
    N_ = ['min1', 'min2', 'min3', 'min4', 'min1', 'min2']; return [Ator(N_[i], [(351, (x, 1.5 + .7 * (i % 2), -19.95)), (443, (x + d, 1.5 + .7 * (i % 2), -19.95))], {351: dict(E=(-.42, .6), D=(.42, .6), r=20 * (-1) ** i)}, [(351, 'sorri' if i % 2 else 'feliz')], 351, 443, U=.74, sem=i * 3, sombra=.3) for i, (x, d) in enumerate(((-3.3, .5), (-1.5, 0.), (1.5, .3), (3.1, -.3), (4.6, .4), (-7.6, .4)))]
def D(Q, q):
    if q > 380: pinta(Q, q, _D())
    if q > 372: poeira(Q, q, lambda k: (0, -.4, plano_broca(k) - .4), .8, 372, 2, cont=(372, 443), vida=16, cor=('#B8AEBE', '#E4DEE8', '#FFFFFF'), alfa=.6, prof=False)
    titulo(Q, q, 412, 443, 'SALT MINE', xy=(540, 330), t=150)
def plano_broca(q): return -8.2 - 5.55 * plano.lisa((q - 356) / 70)
@uma
def _E():
    a = Ator('min1', [(425, (.0, .95))], {425: dict(E=(-.44, .70), D=(.44, .70), r=6), 440: dict(D=(.66, -.55), inc=-3), 462: dict(D=(.44, .6), inc=0), 480: dict(cab=-5, ag=.05), 487: dict(D=(.62, .06), E=(-.44, .6), r=4), 505: dict(D=(.70, -.16), E=(-.62, .10), cab=6)}, [(425, 'feliz'), (478, 'confuso'), (485, 'fala'), (508, dict(c='fala', s=(-.05, -14)))], 425, 528, U=.62, sem=1, fala=(484, 519), olhar=[(425, None), (480, (.1, .6, 6.)), (500, None), (510, (.1, .6, 6.))]); T = [a]
    for i, (n_, x, y, e) in enumerate((('min2', -1.12, 1.9, 'feliz'), ('min3', .92, 2.3, 'sorri'), ('min4', -.35, 3.3, 'orgulho'), ('min1', -1.9, 4.2, 'feliz'), ('min2', .55, 4.6, 'sorri'))): T.append(Ator(n_, [(425, (x, y))], {425: dict(E=(-.42, .55), D=(.42, .55), r=-10 * np.sign(x)), 440 + i * 4: dict(E=(-.60, -.45), pula=.0), 462 + i * 2: dict(E=(-.42, .7)), 492 + i * 3: dict(cab=5)}, [(425, e), (490 + i * 4, 'duvida')], 425, 528, U=.58, sem=i * 3 + 4, olhar=[(425, None), (488 + i * 3, (0, 1, 1.7))]))
    return T
def E(Q, q):
    T = _E(); pinta(Q, q, T); alto = 1.98
    for k in range(474, 529, 7):   # drops hitting the helmet
        t = q - k; u = t / 9.
        if 0 <= u < 1: p, z, f = proj(q, (.02, .90, 5. - (5. - alto) * u * u)); w = f / z * .045; Q.pinta(lambda c: (c.drawPath(cur([(float(p[0]), float(p[1]) - w * 2.6), (float(p[0]) + w, float(p[1])), (float(p[0]), float(p[1]) + w), (float(p[0]) - w, float(p[1]))], True, .8), cheio('#7ACBEA')), c.drawPath(cur([(float(p[0]), float(p[1]) - w * 2.6), (float(p[0]) + w, float(p[1])), (float(p[0]), float(p[1]) + w), (float(p[0]) - w, float(p[1]))], True, .8), S(w * .35, '#1E6A8E'))))
        if 0 <= q - k - 9 < 10: s = (q - k - 9) / 10.; p, z, f = proj(q, (.02, .90, alto)); Q.pinta(lambda c: [c.drawCircle(float(p[0]) + math.cos(a) * f / z * .28 * s, float(p[1]) - math.sin(a) * f / z * .22 * s + f / z * .3 * s * s, f / z * .020 * (1 - s) + 1, cheio('#BFEAF6')) for a in (.3, .9, 1.6, 2.3, 2.9)])
    titulo(Q, q, 440, 478, '55 MINERS', xy=(540, 330), t=150)
def F(Q, q):
    L_ = .36 + (1.25 * plano.quica(q - 599, .3, .30, .16) if q >= 599 else 0) + (3.4 * plano.quica(q - 620, .3, .26, .15) if q >= 620 else 0); r = random.Random(4)
    for q0, n in ((599, 16), (620, 34)):   # chunks of salt break off
        t = (q - q0) / 30.
        if t < 0: continue
        for j in range(n):
            s = r.choice((-1, 1)); a = r.uniform(-14, -11.4); w = (s * (.3 + (.6 if q0 == 599 else 1.9)) * r.uniform(.8, 1.1) + s * t * r.uniform(.2, 1.5), -.5 - r.random() * .5, a + t * r.uniform(0, 1.4) - 5.5 * t * t); p, z, f = proj(q, w); k = f / z * r.uniform(.07, .24); an = r.uniform(0, 360) + t * 300 * s; m = pol([(-k, -k * .6), (k * .3, -k), (k, -k * .1), (k * .5, k * .9), (-k * .7, k * .7)]); Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(an), c.drawPath(m, cheio('#F2EEF6')), c.drawPath(m, S(max(2., k * .16), '#6A5E78')), c.restore()))
    nevoa(Q, q, (0, -.7, -14.6), .5 + L_ * .35, 510, 643, 2, alfa=.35)
    if 536 <= q < 604:   # same size as a pizza
        k = salta(q - 536, .9, .35, .55) * (1 if q < 596 else max(0, (604 - q) / 8)); p, z, f = proj(q, (.62, -.35, -12.75)); R_ = f / z * .20 * max(k, .01); Q.pinta(lambda c: (pizza(c, float(p[0]), float(p[1]), R_, q * .5), letra(c, '14 IN', float(p[0]), float(p[1]) + R_ + 52 * k, 62 * max(k, .02), '#FFD23E')))
@uma
def _G():
    a = Ator('chefe_s', [(625, (-.78, .42))], {625: dict(E=(-.44, .8), D=(.44, .8), r=165), 664: dict(E=(-.62, -.42), D=(.62, -.42), r=172), 716: dict(E=(-.40, .55), D=(.40, .55), r=20, ag=.06), 736: dict(E=(-.62, .22), D=(.62, .22), inc=-4)}, [(625, 'neutro'), (664, 'susto'), (716, 'confuso'), (742, 'medo')], 625, 766, U=.62, sem=1, olhar=[(625, (0, 28, -2)), (712, None)])
    b = Ator('oper', [(625, (1.02, .70))], {625: dict(E=(-.44, .8), D=(.44, .8), r=-165), 656: dict(D=(.70, -.40), r=-160), 672: dict(E=(-.36, -.38), D=(.36, -.38), ag=.15), 722: dict(r=-24, ag=0), 740: dict(E=(-.44, .9), D=(.44, .9), cab=8)}, [(625, 'neutro'), (656, 'susto'), (724, 'medo'), (742, 'triste')], 625, 766, U=.60, sem=5, olhar=[(625, (0, 28, -2)), (720, None)]); return [a, b]
def G(Q, q):
    if 640 < q: nevoa(Q, q, (0, 25.5, ZL + .3), 3.6, 646, 740, 2, alfa=.55, vz=1.0)
    for a, s in ((672, 2.2), (690, 3.2), (704, 4.2)): espirro(Q, q, (0, 25., ZL + .2), a, s, 34, a)
    medida(Q, q, (6.6, 27, ZL), (6.6, 27, ZL + 14.4), 668, 716, '150 FT', t=100, lado=-1); pinta(Q, q, _G()); titulo(Q, q, 733, 766, '10 FT DEEP', xy=(540, 330), t=140)
@uma
def _H(): return [Ator('pesc', [(748, (-.66, .30))], {748: dict(E=(-.6, .2), D=(-.3, .3), wE=1, wD=1, r=-14, inc=14, ag=.05), 772: dict(inc=24, ag=.12), 800: dict(inc=16), 826: dict(inc=28)}, [(748, 'medo'), (770, 'grita'), (800, 'susto'), (824, 'medo')], 748, 884, U=.60, sem=2, treme=.5, liE=lambda q: (-1.04, .55, 1.62), liD=lambda q: (-1.02, .55, 1.32), olhar=[(748, None)])]
def H(Q, q):
    nevoa(Q, q, (VT[0], VT[1] - 1, ZL - .5), 6., 748, 884, 2, alfa=.13, vz=.5, vida=40); pinta(Q, q, _H())
    for i in range(11):
        x, y, r, a = plano.espiral(i, q); q0 = 800 + round(i * 2.6)
        if r > 5.6: numero(Q, q, (x, y, ZL + plano.funil(r) + 2.7), q0, i + 1, 74)
def _cap(q): y, t = plano.barco_I(q); return (.15 * math.sin(q * .2), y - 1.55, -.05 + .08 * math.sin(q * .5) + .30 * plano.lisa((q - 975) / 25))
@uma
def _I(): return [Ator('capit', [(866, (0, 0, 0))], {866: dict(E=(-.42, .5), D=(.70, -.35), r=20), 896: dict(E=(-.62, -.42), D=(.62, -.42), inc=-6, r=0), 918: dict(E=(-.36, -.30), D=(.36, -.30), inc=6), 940: dict(E=(-.70, -.10), D=(.70, -.10), inc=-8, r=-20), 962: dict(E=(-.62, -.48), D=(.62, -.48), inc=5)}, [(866, 'confuso'), (892, 'susto'), (916, 'medo'), (940, 'grita')], 866, 1021, U=.60, sem=2, base=_cap, sombra=0, treme=.4)]
def I(Q, q):
    pinta(Q, q, _I())
    nevoa(Q, q, (0, -.5, -18.), 5.5, 900, 1021, 3, alfa=.6, vz=1.2, vida=40); nevoa(Q, q, (0, 3.2, -1.2), 1.3, 900, 1021, 2, 3, alfa=.45, vz=.3)
    escrito(Q, q, (-4.61, 11.44, 1.05), 'CANAL', .26, rot=-.5); medida(Q, q, (5.1, 2.2, -19.3), (5.1, 2.2, -.4), 976, 1021, '150 FT', t=110, lado=-1)
@uma
def _J():
    T = []
    for i, (n_, x, y, q0) in enumerate((('min1', -.05, 1.5, 1003), ('min2', -1.15, 2.2, 1008), ('min3', 1.05, 2.1, 1006), ('min4', -.55, 3.5, 1014), ('min1', .65, 3.7, 1018), ('min2', 1.9, 3.3, 1022), ('min3', -2.0, 3.6, 1024))):
        c = 1046 + i * 2; K = {1003: dict(E=(-.42, .4), D=(.42, .4), r=0)}
        for k in range(4): a = c + k * 13; K[a] = dict(E=(.66, .12, .85), D=(.66, .12, .85), ag=.22, ramp=5); K[a + 4] = dict(pula=.30, ag=-.08, ramp=4); K[a + 8] = dict(pula=0, ag=.12, ramp=4)
        T.append(Ator(n_, [(q0, (x * .25, 8.6)), (q0 + 40, (x, y), 'freio')], K, [(1003, 'medo'), (c - 6, 'uau'), (c + 10, 'feliz')], 1003, 1103, U=.60 if i < 3 else .58, sem=i * 3))
    return T
def J(Q, q): pinta(Q, q, _J()); titulo(Q, q, 1052, 1094, '55 / 55', xy=(540, 330), t=210, cor='#6CE07A'); confete(Q, q, 1056, (0, 2.6, 1.6), 90)
@uma
def _K(): return [_pesca(1085, 1255, lambda q: (plano.bote_K(q)[0] - .20, plano.bote_K(q)[1] + .02, plano.bote_K(q)[2] + .16), {1085: dict(E=(-.36, .52), D=(.30, .52), r=14, cab=6), 1147: dict(cab=0), 1165: dict(E=(-.62, -.5), D=(.50, -.30), ag=-.05, inc=-9, r=0, ramp=3), 1186: dict(E=(-.60, .10), D=(.40, .2), inc=5), 1204: dict(r=60, E=(-.44, .5)), 1222: dict(r=-20, E=(-.58, -.40), inc=-3)}, [(1085, dict(o='dorme', b='sorriso', s=(0, -4))), (1150, 'duvida'), (1165, 'susto'), (1200, 'uau')])]
def K(Q, q):
    P_ = plano.BARCAS_K; ordem = sorted(range(len(P_)), key=lambda i: -P_[i][1])
    for i in ordem:
        x, y, q0, g = P_[i]; espirro(Q, q, (x, y - .9, 0), q0, 1.0 + y * .035, 30, i * 7)
        if i == 0: pinta(Q, q, _K())
    zz(Q, q, (.72, 9., 1.75), 1090, 1147)
    for i in ordem: x, y, q0, g = P_[i]; numero(Q, q, (x, y, 2.9 if i == 0 else 1.7), q0 + 4, i + 1, 112, q1=q0 + 30 if i < 8 else 9999)
    titulo(Q, q, 1165, 1184, 'POP!', xy=(400, 420), t=220)
@uma
def _L(): return [Ator('pesc', [(1237, (-.20, 1.0))], {1237: dict(E=(-.44, .7), D=(.84, -.05), r=22), 1262: dict(D=(.80, .10), inc=3), 1284: dict(D=(.86, -.14)), 1300: dict(E=(-.44, .80), D=(.40, .70), r=6, inc=0), 1312: dict(D=(.66, .02), r=10, cab=3)}, [(1237, 'sorri'), (1262, 'uau'), (1296, 'esperto'), (1314, 'feliz')], 1237, 1336, U=.60, sem=2, frente=lambda c, s, q: mao_pizza(.42)(c, s, q) if q >= 1303 else None, olhar=[(1237, None), (1246, (1.05, 1.9, 1.3)), (1290, None)])]
def L(Q, q):
    y, r = 1.885, -.14; escrito(Q, q, (1.15, y, 1.52), 'DEPTH', .19, rot=r); escrito(Q, q, (1.15, y, 1.24), '200 FT', .30, '#8A3A24', rot=r); pinta(Q, q, _L()); numero(Q, q, (1.07, 1.8, 2.15), 1271, '#1', 150, q1=1308)
