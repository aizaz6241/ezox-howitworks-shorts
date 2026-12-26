# cena2d.py : the man who only wants to read the last page, one function per scene
from livro2d import *
NQ = plano.NQ; HE = (XA, YH, 1.2); FALA = lambda q: float(plano.BOCA[min(max(int(q), 0), NQ - 1)]); lisa = plano.lisa
LER = dict(E=(.30, .56, -.52), D=(.30, .56, -.52))              # both hands on the book
def heroi(K, caras, q0, q1, reflexo=lambda q: 0., livro=lambda q: True, frente=None, **k):
    k.setdefault('meio', livro_m(quando=livro)); return senta('leit', XA, YH, K, caras, q0, q1, sem=2, frente=junta(oculos_l(reflexo), frente), **k)
def rapaz(K, caras, q0, q1, sobe=lambda q: 0., esp=None, frente=None, pos=(XB, YH - .10, .40), rx=lambda q: 0., **k):
    """the boy stands on his seat"""
    k.setdefault('U', .44); return Ator('pirat', [(q0, pos)], K, caras, q0, q1, sem=6, sombra=0, frente=junta(tapa_o(sobe, 1, rx), esp, frente), **k)
def fundo_p(q0, q1, ks=(0, 1), seed=2, caras=('neutro', 'cansado', 'sorri', 'neutro'), xs=(XB, XA) + XC[:2], pula=(), **k):
    g = random.Random(seed); L_ = []
    for j, r in enumerate(ks):
        for i, x in enumerate(xs):
            if (r, i) in pula: continue
            n = POVO[(r * 5 + i * 3 + seed) % len(POVO)]; L_.append(senta(n, x, FILA(r), {q0: dict(E=(-.4, .8), D=(.4, .8), r=g.uniform(-14, 14), cab=g.uniform(-8, 8))}, [(q0, g.choice(caras))], q0, q1, U=.54, sem=r * 7 + i * 3, **k))
    return L_
def fila_de(s): return int(round((3.2 - s.W[0][1]) / 1.0))
SO_NOITE = lambda k=0.: (lambda a: tom(k))
# ---------------------------------------------------------------- A1: one page left, and the lights go out row by row
@uma
def _A1():
    h = heroi({-30: dict(LER, r=10, inc=2, cab=4), 40: dict(cab=-3), 76: dict(cab=3), 107: dict(inc=-5, ag=.06, cab=-5, ramp=4), 124: dict(r=4, inc=0)}, [(-30, 'sorri'), (44, 'feliz'), (84, 'sorri'), (106, 'susto'), (128, 'medo')], -30, 149, olhar=[(-30, (-.86, .75, .92)), (84, (-.86, .75, .92)), (106, (-.6, .6, 2.0)), (128, None)])
    return [h, senta('pirat', XB, YH, {-30: dict(E=(-.36, .75), D=(.36, .75), r=16, cab=-6)}, [(-30, 'neutro'), (108, 'uau')], -30, 149, U=.48, sem=6, frente=tapa_o())] + fundo_p(-30, 149, seed=4)
def A1(Q, q):
    pinta_luz(Q, q, _A1(), lambda a: tom(plano.nivel_A(fila_de(a) if a else 2, q)))
    if q > 112: olhos_escuro(Q, q, _A1()[0], (0, -.3), .026, (131, 139), min(1, (q - 112) / 8.) * .9)
# ---------------------------------------------------------------- B1: his lamp is the only broken one
LP = (-.94, 1.17, 1.69)
@uma
def _B1():
    ap_ = lambda q: (LP[0] + .02, LP[1] - .06, LP[2] - .035 + .035 * max([0] + [1 - abs(q - a) / 3. for a in (162, 170)])); h = heroi({130: dict(LER, r=8, wD=0), 148: dict(wD=1, ramp=8), 180: dict(wD=0, D=(.62, .30, .05), ramp=6), 196: dict(D=(.30, .56, -.52)), 210: dict(cab=7, inc=3), 228: dict(cab=-3)}, [(130, 'duvida'), (150, 'sorri'), (166, 'uau'), (177, 'susto'), (190, 'triste'), (222, 'bravo')], 130, 259, liD=ap_, olhar=[(130, LP), (196, None), (208, (-.2, 2.2, 1.9)), (226, None)], meio=livro_m(so=lambda q: 'E' if 150 <= q < 200 else None))
    return [h, rapaz({130: dict(E=(-.42, .8), D=(.42, .8), r=20)}, [(130, 'neutro')], 130, 259, pos=(XB, YH, .02), U=.48)] + fundo_p(130, 259, seed=4)
def B1(Q, q):
    v = plano.lamp_B(q); pinta_luz(Q, q, _B1(), lambda a: tom(.10 + (.5 * v if a and a.nome == 'leit' else .32 if a and a.nome != 'pirat' else 0), brilho=(.10 * v, .07 * v, 0)))
    for k, i in ((1, 0), (1, 1), (0, 1), (2, 0)): halo(Q, q, (-1.04 + (-.30, .10)[i], FILA(k) - .01, 1.70), .10, '#FFE9B0', .8)
    halo(Q, q, LP, .16, '#FFE2A0', v)
    if plano.MORTE <= q < plano.MORTE + 26: poeira(Q, q, (LP[0], LP[1] - .03, LP[2] - .03), .16, plano.MORTE, 7, vida=22, cor=('#8A86A0', '#B8B4C8', '#E0DCEA')); 
    if plano.MORTE <= q < plano.MORTE + 9: p, z, f = proj(q, LP); Q.estrela(float(p[0]), float(p[1]), 230 * (1 - (q - plano.MORTE) / 9.), '#FFE9A0', 1., q * 20, 6, .04)
# ---------------------------------------------------------------- C1: the little pirate and his sword
TQ, BT = plano.TOQUE, plano.BATE
def giro(q, L, lev=-34., bat=78., antes=11, volta=12):
    """angle of the sword: up, then down on every hit"""
    a = lev + 6 * math.sin(q * .23)
    for h in L:
        if h - antes <= q <= h: u = (q - h + antes) / antes; a = lev - 16 * math.sin(math.pi * min(u * 1.5, 1)) + (bat - lev) * max(0, (u - .45) / .55) ** 2
        elif h < q < h + volta: a = bat + (lev - bat) * lisa((q - h - 2) / (volta - 2.))
    return a
def golpes(L, K, cima=(.60, -.42), baixo=(.80, .16)):
    """arm keys for the hits"""
    for h in L: K[h - 5] = dict(K.get(h - 5, {}), D=baixo, ramp=4); K[h + 4] = dict(K.get(h + 4, {}), D=cima, ramp=7)
    return K
@uma
def _C1():
    k = rapaz(golpes(TQ, baixo=(.74, .34), K={241: dict(E=(-.46, .52), D=(.62, -.46), r=26, inc=-3), 318: dict(inc=-7, cab=-5), 340: dict(inc=0), 404: dict(cab=6), 418: dict(cab=0)}), [(241, 'orgulho'), (312, 'esperto'), (386, 'feliz'), (408, 'confuso'), (433, 'feliz')], 241, 464, esp=espada_b(lambda q: giro(q, TQ, -34., 114.), plano.espada), olhar=[(241, None), (300, (-.5, -.6, 1.4)), (392, (-1.1, .8, 1.5)), (420, (-.9, 1.1, 1.4))])
    h = heroi({241: dict(LER, r=-4), 262: dict(r=-34, cab=-4), 386: dict(inc=4), 392: dict(inc=8, ramp=3), 437: dict(inc=9, ag=.12, ramp=3), 448: dict(inc=2, ag=0)}, [(241, 'triste'), (268, 'duvida'), (330, 'confuso'), (389, 'uau'), (437, 'susto'), (450, 'esperto')], 241, 464, olhar=[(241, None), (258, (XB, 1.0, 1.45))], extra=dict(costas=None, nuca=None)); return [h, k] + fundo_p(241, 464, seed=4)
def lam_v(q): return tom(.04, brilho=np.array((.10, .34, .36)) * min(1, plano.espada(q) * 1.2))
def C1(Q, q):
    T = _C1(); v = plano.espada(q); pinta_luz(Q, q, T, lambda a: lam_v(q) if a and a.nome in ('leit', 'pirat') else tom(.05 + .12 * v)); brilho_lam(Q, T[1], v)
    for h in TQ: zap(Q, q, T[1], h)
def zap(Q, q, s, h, tam=210):
    t = q - h
    if 0 <= t < 8 and hasattr(s, 'lam'): p = s.lam[1]; Q.estrela(float(p[0]), float(p[1]), tam * (1 - t / 8.), '#EAFFFF', 1., h * 17, 6, .05)
# ---------------------------------------------------------------- E1: one word for every smack
@uma
def _E1():
    KH_ = {446: dict(LER, r=-6, inc=3)}; C_ = [(446, 'duvida')]
    for i, b in enumerate(BT): KH_[b] = dict(ag=.30, inc=10, cab=9, ramp=2); KH_[b + 6] = dict(ag=.0, inc=2, cab=-3, ramp=5); C_ += [(b, dict(o='xis', b='o', s=(-.03, -10))), (b + 5, 'uau'), (b + 15, 'duvida')]
    h = heroi(KH_, C_, 446, 582, reflexo=lambda q: .8 * plano.espada(q), olhar=[(446, (-.86, .7, .95))]); k = rapaz(golpes(BT, {446: dict(E=(-.46, .45), D=(.60, -.42), r=34)}), [(446, 'foco'), (474, 'feliz'), (494, 'foco'), (502, 'feliz'), (520, 'foco'), (528, 'feliz')], 446, 582, esp=espada_b(lambda q: giro(q, BT, -30., 74.), plano.espada), olhar=[(446, (-.95, 1.0, 1.5))]); return [h, k] + fundo_p(446, 582, seed=4, caras=('duvida', 'confuso', 'neutro'))
def E1(Q, q):
    T = _E1(); v = plano.espada(q); pinta_luz(Q, q, T, lambda a: lam_v(q) if a and a.nome in ('leit', 'pirat') else tom(.05 + .14 * v)); brilho_lam(Q, T[1], v); [zap(Q, q, T[1], h, 300) for h in BT]
    for i, h in enumerate(BT):
        if h <= q < h + 15 and i == 0: grito_t(Q, q, (-.90, .9, 1.80), h, h + 15, 'BONK!', 130, '#FFE04A')
# ---------------------------------------------------------------- F1: his own eyes on the page
def polegar_p(Q, q, P, ang, k, esp=1):
    p, z, f = proj(q, P); s = f / z * k; Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(ang), c.scale(s * esp, s), [(c.drawPath(g, S(.12)), c.drawPath(g, F('#FBF4F2'))) for g in (cur([(-1.6, .55), (-.9, -.20), (-.30, -.42), (.12, -.42), (.30, -.18), (.16, .10), (-.30, .16), (-.55, .60), (-.8, 1.4), (-1.9, 1.5)], True, .7),)], c.drawPath(cur([(-.18, -.30), (.06, -.31), (.17, -.20)]), S(.05, '#C79AA2')), c.restore()))
def F1(Q, q):
    v = plano.espada(q); L = [h for h in plano.FLASH if h <= q]; polegar_p(Q, q, pag(.93, .10, .004), -24, .040, -1); polegar_p(Q, q, pag(-.60, .06, .004), 24, .040)
    h = min(plano.FLASH, key=lambda a: abs(a - q)); t = q - h; u = 1 - min(1, abs(t + 1) / 8.) ** 1.6; Y = -760 + 700 * max(u, 0)      # the blade comes down at the top edge
    def lam(c): c.save(); c.translate(905, Y); c.rotate(24); c.scale(330, 330); g = cur([(-.20, -1.4), (-.23, .5), (-.05, 1.45), (.30, 1.95), (.27, 1.2), (.22, .4), (.20, -1.4)], True, .6); c.drawPath(g, S(.10)); c.drawPath(g, F('#A8F6FF' if v > .3 else '#9AB6CC', 1, gl((-.2, 0), (.25, 0), ['#FFFFFF', '#A8F6FF', '#5AE0FF'] if v > .3 else ['#C8DCE8', '#8AA6BE', '#6A84A0'], None))); c.restore()
    Q.brilho(860, 230, 560, '#8AF4FF', .75 * v); Q.pinta(lam) if u > 0 else None
    if L and 0 <= q - L[-1] < 7: Q.estrela(990, 330, 420 * (1 - (q - L[-1]) / 7.), '#FFFFFF', 1., L[-1] * 13, 6, .05)
# ---------------------------------------------------------------- G1: the sword is gone, but now everybody wants to know
PEGA = 672
@uma
def _G1():
    mao_ = lambda q: (-.68 + .34 * lisa((q - PEGA - 2) / 14.), 1.05, 1.56 + .16 * lisa((q - PEGA) / 14.)); a = Ator('aero1', [(610, (.06, 3.2)), (658, (-.12, 1.42), 'freio'), (704, (-.10, 1.42)), (750, (.02, 3.6))], {610: dict(E=(-.42, .7), D=(.42, .7), r=0), 656: dict(E=(-.74, -.10), wE=1, r=-16, ramp=7), 690: dict(wE=0, E=(-.62, -.34))}, [(631, 'bravo'), (662, 'ordem'), (690, 'orgulho')], 631, 760, U=.60, sem=3, liE=mao_, sombra=0, frente=espada_b(lambda q: 30 - 30 * lisa((q - PEGA - 4) / 14.), lambda q: 0., 'E', 1.05, lambda q: q >= PEGA), olhar=[(631, (XB, 1.1, 1.5)), (694, None)])
    k = rapaz({631: dict(E=(-.46, .5), D=(.70, -.25), r=40), PEGA: dict(D=(.86, -.22), inc=9, ramp=4), PEGA + 14: dict(D=(.80, .02), E=(-.3, .3)), 706: dict(D=(.42, .5), E=(-.42, .5), inc=0, r=20)}, [(631, 'feliz'), (666, 'susto'), (678, 'triste'), (722, 'uau')], 631, 760, esp=espada_b(lambda q: 62, lambda q: 0., 'D', 1.05 / .44 * .60, lambda q: q < PEGA), olhar=[(631, (0, .8, 1.5)), (712, (-.9, 1.9, 1.6))])
    h = heroi({631: dict(LER, r=6), 668: dict(inc=4), 690: dict(E=(.62, .30, .0), ramp=6, ag=.05), 706: dict(E=(.30, .56, -.52), cab=8, ag=0), 728: dict(cab=-6, inc=-4)}, [(631, 'uau'), (668, 'susto'), (686, 'triste'), (716, 'confuso'), (734, 'uau')], 631, 760, olhar=[(631, (0, .8, 1.5)), (712, None), (722, (-.86, 2.0, 1.7))]); T = [a, k, h]
    for i, (n, x, q_, c) in enumerate((('pas1', -1.34, 700, 'duvida'), ('pas3', -.62, 709, 'uau'), ('s_barba', XC[0] + .05, 717, 'confuso'), ('roxa', -1.74, 725, 'uau'))): T.append(Ator(n, [(631, (x, 1.98, -.75)), (q_, (x, 1.98, -.75)), (q_ + 11, (x, 1.98, -.02), 'freio')], {631: dict(E=(-.50, .10), D=(.50, .10), r=0, inc=(6, -6, 0, 8)[i])}, [(631, c), (q_ + 22, ('uau', 'duvida', 'uau', 'confuso')[i])], 631, 760, U=.55, sem=i * 5, sombra=0, olhar=[(631, (-.86, .7, 1.1))]))
    return T
SOBEM = dict(pas1=700, pas3=709, s_barba=717, roxa=725)
def G1(Q, q): pinta_luz(Q, q, [a for a in _G1() if q >= SOBEM.get(a.nome, 0)], lambda a: tom(.16 if q < 662 else .08))
# ---------------------------------------------------------------- H1, J1: every light on board
PU = plano.PULOS
def plateia(q0, q1, sai=False):
    L = lambda k: (lambda q: q >= PU[k]) if not sai else (lambda q: q < dict(tel1=1078, glow=1084, tel2=1081)[k]); sobe_ = lambda k: {q0: dict(E=(-.50, .10), D=(.50, .30), r=0), PU[k] - 8: dict(D=(.52, -.84), ramp=7)} if not sai else {q0: dict(E=(-.50, .10), D=(.52, -.84), r=0)}; o_ = [(q0, (-.88, .75, 1.05))]; T = []
    for n, x, k, f, inc in (('pas1', -1.36, 'tel1', fone_l('D', L('tel1'), 12), 9), ('pas3', -.60, 'glow', bastao('#7CFF5A', 'D', L('glow')), -6), ('roxa', -1.80, 'tel2', fone_l('D', L('tel2'), 6), 9)): K = sobe_(k); K[q0]['inc'] = inc; T.append(Ator(n, [(q0, (x, 1.96, -.02))], K, [(q0, 'uau'), (q0 + 40, 'duvida'), (q0 + 78, 'uau')], q0, q1, U=.55, sem=len(T) * 5, sombra=0, frente=f, olhar=o_, treme=.3))
    ab = (lambda q: lisa((q - 862) / 7.)) if not sai else (lambda q: 1.); g = Ator('vovo', [(q0, (.62, 1.75)), (846, (-.07, .98), 'freio')] if not sai else [(q0, (-.07, .98))], ({q0: dict(E=(-.40, .4), D=(.40, .4), r=-30), 846: dict(E=(-.12, .40), D=(.12, .40), r=-14), 862: dict(E=(-.72, .10), D=(.72, .10), inc=-4, ramp=4)} if not sai else {q0: dict(E=(-.72, .10), D=(.72, .10), r=-22)}), [(q0, 'esperto'), (862, 'feliz')], q0, q1, U=.56, sem=9, sombra=0, meio=casaco_ab(ab), olhar=[(q0, (-.8, .9, 1.2)), (858, None)]); return T + [g]
@uma
def _H1():
    h = heroi({742: dict(LER, r=8, cab=-4), 780: dict(cab=4), 804: dict(cab=-2, inc=3), 868: dict(inc=-4, r=14)}, [(742, 'confuso'), (777, 'uau'), (800, 'feliz'), (868, 'susto'), (880, 'feliz')], 742, 902, reflexo=lambda q: .55 * plano.luz_H(q), olhar=[(742, None), (800, (-.86, .7, .95)), (852, (.0, 1., 1.3)), (884, (-.86, .7, .95))])
    k = rapaz({742: dict(E=(-.44, .5), D=(.44, .4), r=36), 868: dict(E=(-.62, -.3), D=(.62, -.3), pula=.10, ramp=4), 876: dict(pula=0)}, [(742, 'esperto'), (868, 'feliz')], 742, 902, olhar=[(742, (-.86, .8, 1.1)), (852, (.0, 1., 1.3))]); return [h, k] + plateia(742, 902)
def glow_H(q, a, k=1.):
    v = plano.luz_H(q); w = max(0, v - .62) if q < 1076 else 0
    if a is None: return tom(.1 + .5 * v)
    if a.nome == 'vovo': return tom(.12 + .35 * v + 1.2 * w, brilho=(.25 * w, .1 * w, 0))
    if a.nome == 'leit': return tom(.05 + .95 * min(v, .95), brilho=(.12 * w, .05 * w, 0))
    return tom(.06 + .62 * v)
def luzes_H(Q, q, T):
    v = plano.luz_H(q)
    for s in T:
        if s.nome == 'pas1' and hasattr(s, 'lum') and v > .02: brilho_mao(Q, s, '#EAF4FF', min(1, max(0, q - PU['tel1']) / 3.) if q < 1078 else 0)
        if s.nome == 'roxa' and hasattr(s, 'lum') and v > .02: brilho_mao(Q, s, '#EAF4FF', min(1, max(0, q - PU['tel2']) / 3.) if q < 1081 else 0)
        if s.nome == 'pas3' and hasattr(s, 'lum') and v > .02: brilho_mao(Q, s, '#8CFF6A', min(1, max(0, q - PU['glow']) / 3.) if q < 1086 else 0, .5)
        if s.nome == 'vovo' and q >= 866 and q < 1091: p = s.m.p0 + s.m.M @ (s.Hc + np.array([0, .95])); Q.brilho(float(p[0]), float(p[1]), s.m.D * 1.15, '#FFB04A', .30 + .10 * math.sin(q * .42)); Q.brilho(float(p[0]) - s.m.D * .2, float(p[1]), s.m.D * .6, '#FF6A5A', .18)
def H1(Q, q): T = _H1(); pinta_luz(Q, q, T, lambda a: glow_H(q, a)); luzes_H(Q, q, T)
# ---------------------------------------------------------------- I1: the brightest window in the sky
JAN = lambda y, sg: (CX + sg * RF * .995, y, CZ + .10)
def I1(Q, q):
    r = random.Random(7); C, R, f0 = cam(q)
    for i in range(70):       # stars
        d = np.array([r.uniform(-900, 900), 1000., r.uniform(20, 900)]); p, z, f = proj(q, C + d); k = r.uniform(1.5, 4.5) * (.75 + .25 * math.sin(q * .2 + i))
        if CTX['z'] is not None and 0 <= p[0] < 1080 and 0 <= p[1] < 1920 and CTX['z'][min(int(p[1] * Q.e), Q.H - 1), min(int(p[0] * Q.e), Q.W - 1)] < 3000: continue
        Q.brilho(float(p[0]), float(p[1]), k, '#FFFFFF', .95)
    sg = min((-1, 1), key=lambda s: proj(q, plano.no_voo(JAN(YH, s), q))[1]); P = plano.no_voo(JAN(-8., sg), q); p, z, f = proj(q, P); X, Y = map(float, p); k = f / z * plano.VS; v = 1 + .10 * math.sin(q * .42)
    n = np.array(proj(q, plano.no_voo((CX + sg * RF * 6, -8., CZ - 2.), q))[0]) - p; ang = math.atan2(n[1], n[0]); Q.feixe(X, Y, ang, .34, 1500, '#FFF0C0', .55);     Q.brilho(X, Y, k * 1.0, '#FFF6D0', 1.); Q.brilho(X, Y, k * 3.2, '#FFC86A', .55 * v); Q.brilho(X, Y, k * 8., '#FF9A5A', .20 * v); Q.estrela(X, Y, 520 * v, '#FFF6DC', .55, 8 * math.sin(q * .05), 4, .010); Q.pinta(lambda c: (c.drawPath(ret(X - k * .23, Y - k * .33, X + k * .23, Y + k * .33, k * .2), F('#FFFFFF')), c.drawPath(ret(X - k * .23, Y - k * .33, X + k * .23, Y + k * .33, k * .2), S(k * .07, '#FFC86A'))))
    for y_, cr, a in ((-20., '#FF5A5A', 0), (24., '#FFFFFF', 11)): e = plano.no_voo((CX, y_, CZ + RF * .9 if y_ < 0 else 11.6), q); p2 = proj(q, e)[0]; (q + a) % 24 < 5 and Q.brilho(float(p2[0]), float(p2[1]), 26, cr, .95)
# ---------------------------------------------------------------- J1: he leans in, the wheels touch, everything goes black
def ff(q): return 1. if q < 1091 else max(0., 1 - (q - 1091) / 4.)
@uma
def _J1():
    tr = {968: dict(LER, r=4, inc=0, fr=2), 984: dict(fr=16, E=(.30, .62, -.40), D=(.30, .62, -.40), ramp=10), 1012: dict(fr=22), 1024: dict(D=(.18, .66, -.30)), 1037: dict(ag=-.20, fr=-10, E=(.62, .3, .1), D=(.62, .3, .1), ramp=2), 1046: dict(ag=.2, fr=4, E=(.30, .56, -.52), D=(.30, .56, -.52), ramp=4), 1060: dict(ag=0, fr=0), 1092: dict(cab=0)}
    h = heroi(tr, [(968, 'uau'), (990, 'foco'), (1016, 'uau'), (1037, 'susto'), (1062, 'medo')], 968, 1115, reflexo=lambda q: .5 * plano.luz_H(q) * (q < 1060), olhar=[(968, (-.86, .7, 1.0)), (1050, None)]); k = rapaz({968: dict(E=(-.44, .5), D=(.44, .4), r=36), 1037: dict(pula=.16, E=(-.62, -.4), D=(.62, -.4), ramp=2), 1045: dict(pula=0, E=(-.5, .3), D=(.5, .3), ramp=4)}, [(968, 'uau'), (1037, 'susto'), (1060, 'neutro')], 968, 1115, olhar=[(968, (-.86, .8, 1.1)), (1060, None)]); P_ = plateia(968, 1115, True)
    return [h, k] + P_
def J1(Q, q):
    T = _J1(); f = ff(q); pinta_luz(Q, q, T, lambda a: tuple(np.array(glow_H(q, a)) * (.40 + .60 * f))); luzes_H(Q, q, T)
    if q >= 1088:
        al = min(1, (q - 1088) / 5.); 
        for i, s in enumerate(T): s.nome not in ('pas1', 'roxa') and olhos_escuro(Q, q, s, (0, 0), .028 if i == 0 else .046, ((1099 + i * 3) % 1111,), al * .95, 0 if s.nome == 'pirat' else None)
# ---------------------------------------------------------------- K1: everybody walks out, he cannot find his own hands
@uma
def _K1():
    P_ = (-.60, .50); mE = lambda q: (-.80 + .10 * math.sin(q * .16), .16, 1.42 + .10 * math.sin(q * .11 + 1)); mD = lambda q: (-.34 + .12 * math.sin(q * .14 + 2), .14, 1.40 + .10 * math.sin(q * .13))
    h = Ator('leit', [(1097, (P_[0], P_[1], 0)), (1212, (P_[0] + .06, P_[1] - .06, 0))], {1097: dict(E=(.5, .7, .1), D=(.5, .7, .1), r=-6), 1124: dict(E=(.66, .8, .32), D=(.40, .8, .05), inc=5), 1146: dict(E=(.36, .8, .02), D=(.70, .8, .36), inc=-5), 1165: dict(E=(.26, .55, .30), D=(.26, .55, .34), inc=0, cab=5), 1184: dict(E=(.40, .6, .42), D=(.40, .6, .24), cab=-5)}, [(1097, 'medo'), (1130, 'confuso'), (1160, 'susto'), (1184, 'triste')], 1097, 1212, U=.58, sem=2, sombra=0, frente=oculos_l(), treme=.4); T = [h]
    for i, (n, q_, x) in enumerate((('pas1', 1090, .06), ('ruiva', 1112, .0), ('s_barba', 1134, .08), ('roxa', 1156, .02), ('pas2', 1178, .06))): T.append(Ator(n, [(1060, (x, 3.9)), (q_, (x, 3.4)), (q_ + 78, (x + .22, -1.35), 'lin')], {1060: dict(E=(-.44, .8), D=(.44, .8))}, [(1060, ('sorri', 'neutro', 'feliz', 'sorri', 'neutro')[i])], 1060, 1212, U=.58, sem=i * 4, sombra=0))
    return T
def K1(Q, q):
    T = _K1(); pinta_luz(Q, q, T, lambda a: tom(.16, brilho=(.04, .03, 0)) if a and a.nome != 'leit' else tom(.08)); olhos_escuro(Q, q, T[0], (.8 * math.sin(q * .13), .2 * math.sin(q * .09)), .020, (1118, 1142, 1171, 1196), 1.)
    if 1150 <= q < 1190: interr(Q, q, (P_K[0], P_K[1], 1.86), 1158, 1190)
P_K = (-.58, .47)
def interr(Q, q, P, q0, q1): titulo(Q, q, q0, q1, '?', P=P, t=190)
# ---------------------------------------------------------------- L1: from the bright room into the dark garden
VX, VY = .98, -2.62
def anda_L(q):
    y = 1.5 - 4.0 * lisa((q - 1190) / 78.); z = .34 if y > -.15 else .17 if y > -.52 else 0. if y < -.85 else .08; return (.02 + .16 * lisa((q - 1216) / 50.), y, z)
@uma
def _L1():
    return Ator('leit', anda_L, {1194: dict(E=(-.44, .7), D=(.44, .7), r=0), 1270: dict(E=(-.62, .30), D=(.62, .30), r=4, ramp=6), 1286: dict(E=(.60, .75, .0), D=(.40, .7, -.2)), 1312: dict(E=(.40, .6, -.3), D=(.62, .75, .02), r=20), 1346: dict(E=(.62, .2, .35), D=(.62, .3, .35), inc=-9, r=40, ramp=3)}, [(1194, 'sorri'), (1262, 'confuso'), (1290, 'medo'), (1346, 'susto')], 1194, 1375, U=.62, sem=2, sombra=0, frente=oculos_l(), olhar=[(1194, None), (1300, (.9, -2.9, 1.2)), (1346, (.85, -2.7, 1.2))])
def vaca_L(Q, q):
    k = plano.OLHOS(q); CTX['tons']['amb'] = tuple(np.array((.62, .68, .96)) * (.02 + 1.0 * max(0, k - .04))); m = sprite(Q, q, (VX + .42, VY - .10, 0), .98, lambda c: (c.scale(-1, 1), vaca(c, q / 30., 0, 3 * math.sin(q * .1), 'anel', (.3, 0), .036, .5 * (q > 1348) * abs(math.sin(q * .35)))), (-1.6, 1.6, -2.0, .2), sombra=0); return m
def L1(Q, q):
    h = _L1(); k = plano.OLHOS(q); d = plano.PORTA(q); y = plano_y(q); perto = np.clip((1.2 + y) / 2.4, 0, 1); cl = np.array((1.05, .92, .72)) * d * (.86 + .14 * perto) + np.array((.62, .68, .96)) * (.09 + .95 * k) * (1 - d); CTX['tons']['amb'] = tuple(np.clip(cl, 0, 1.1)); h.desenha(Q, q); cl2 = CTX['tons']['amb']
    if q >= 1262: vaca_L(Q, q)
    al = max(0, min(1, (q - 1262) / 5.)) * (1 - .0 * k)
    if al > 0 and k < .5: olhos_escuro(Q, q, h, (.5 * math.sin(q * .12), 0), .022, (1274, 1296, 1317), al * (1 - k * 1.6))
    if 1296 <= q and k < .45:      # two more eyes in the dark
        p, z, f = proj(q, (VX + .42 - .78, VY - .10, 1.03)); s = f / z * .98; ab = .12 if q in (1296, 1297, 1312) else 1.; Q.pinta(lambda c: [(c.save(), c.translate(float(p[0]) + sg * s * .105, float(p[1])), c.scale(s, s * ab), c.drawPath(el(0, 0, .105, .105), F('#F4F8FF')), c.drawPath(el(-.03, 0, .036, .036), F('#1A1626')), c.restore()) for sg in (-1, 1)], alfa=min(1, (q - 1295) / 3.) * (1 - k * 1.8))
    if q >= 1348: grito_t(Q, q, (1.0, -2.6, 1.72), 1348, 1375, 'MOO!', 150, '#FFFFFF')
def plano_y(q): return anda_L(q)[1]
# ---------------------------------------------------------------- M1: an emergency gives you seconds
@uma
def _M1(): return fundo_p(1357, 1442, ks=(1, 2, 3, 4, 5, 6, 7), seed=3, caras=('susto', 'confuso', 'medo'), xs=(XB, XA, XC[0], XC[1]))
def M1(Q, q): pinta_luz(Q, q, [a for a in _M1() if proj(q, a.W[0])[1] > 1.0], lambda a: tom(.02, brilho=(0, .10, .02))); titulo(Q, q, 1396, 1433, '90 SEC', xy=(540, 520), t=210)
# ---------------------------------------------------------------- N1: the crew turns the lights down early
@uma
def _N1():
    a = Ator('aero1', [(1424, (-.22, 4.0))], {1424: dict(D=(.42, .8), E=(-.60, -.2), r=-16, wE=0), 1448: dict(wE=1, ramp=6), 1490: dict(wE=0, E=(-.42, .8), r=0)}, [(1424, 'sorri'), (1488, 'orgulho')], 1424, 1558, U=.60, sem=3, sombra=0, liE=lambda q: (-.70 + .10 * math.sin(plano.dial(q)), 4.40, 1.60 + .10 * math.cos(plano.dial(q))), olhar=[(1424, (-.70, 4.4, 1.6)), (1490, None)]); T = [a]
    for i, s in enumerate(fundo_p(1424, 1558, ks=(1, 2, 3), seed=6, caras=('sorri', 'neutro'), xs=(XA, XB, XC[0], XC[1]), pula=((3, 2), (3, 3)))): s.caras = [s.caras[0], (1478 + i % 5, 'cansado'), (1512 + (i * 3) % 9, dict(o='anel', b='sorriso', s=(-.05, -6), pu=.066))]; T.append(s)
    return T
def N1(Q, q):
    v = plano.nivel_N(0, q); T = _N1(); pinta_luz(Q, q, T, lambda a: tom(.10 + .9 * v)); q >= 1512 and [olhos_escuro(Q, q, s, (0, 0), .068, (), min(1, (q - 1512) / 7.) * .9) for s in T[1:] if proj(q, s.W[0])[1] < 3.1 and round(float(s.W[0][0]), 2) in (XA, XC[0])]
# ---------------------------------------------------------------- O1: but he was staring at a sweater
@uma
def _O1():
    g = Ator('vovo', [(1540, (.10, .82))], {1540: dict(E=(-.72, .10), D=(.72, .10), r=-34)}, [(1540, 'feliz')], 1540, 1608, U=.56, sem=9, sombra=0, meio=casaco_ab(lambda q: 1.)); return [senta('leit', XA + .10, YH, {1540: dict(LER, r=40, inc=6), 1570: dict(inc=10)}, [(1540, dict(o='ponto', b='o', s=(-.05, -10)))], 1540, 1608, sem=2, meio=livro_m(), frente=junta(espiral, oculos_l()), olhar=[(1540, (.0, .75, 1.2))]), g]
def O1(Q, q):
    T = _O1(); pinta_luz(Q, q, T, lambda a: tom(.80, brilho=(.12, .04, 0))); s = T[1]; p = s.m.p0 + s.m.M @ (s.Hc + np.array([0, .95])); Q.brilho(float(p[0]), float(p[1]), s.m.D * 1.2, '#FFB04A', .30 + .12 * math.sin(q * .42)); Q.brilho(float(p[0]), float(p[1]), s.m.D * 2.4, '#FF8A5A', .16)
# ---------------------------------------------------------------- P1: the pirate had one eye in the dark
FL = plano.PATCH
@uma
def _P1():
    so = lambda q: plano.quica(q - FL, .35, .40, .22) if q >= FL else 0.; rx = lambda q: lisa((q - 1650) / 8.) * (1 - lisa((q - 1702) / 8.)); GR = dict(o='anel', b='dentese', s=(-.04, -6), pu=.070)
    k = rapaz({1590: dict(E=(-.44, .55), D=(.44, .55), r=22), 1610: dict(cab=-4), 1716: dict(D=(.20, .55, .42), ramp=6), 1732: dict(D=(.42, .5), ramp=6), 1744: dict(E=(.10, .5, -.5), D=(.70, .4, -.42), r=40, ramp=7), 1756: dict(E=(.32, .56, -.46), D=(.32, .56, -.46), r=18, ramp=7), 1770: dict(cab=5), 1786: dict(cab=-3), 1797: dict(cab=0, r=14, inc=-3)}, [(1590, 'sorri'), (1650, 'esperto'), (FL, GR), (1758, dict(GR, b='sorriso')), (1784, dict(o='anel', b='o', s=(-.07, -8), pu=.070)), (1797, dict(o='anel', b='falo', s=(-.03, -2), pu=.066)), (1826, GR)], 1590, 1843, sobe=so, rx=rx, meio=livro_m(k=1.12, quando=lambda q: q >= 1750), fala=(1797, 1829), pisca=False, olhar=[(1590, None), (1758, (-1.6, .7, 1.15)), (1796, None)])
    h = heroi({1590: dict(E=(.6, .6, .1), D=(.36, .5, -.50), r=0), 1640: dict(E=(.4, .7, .3)), 1700: dict(E=(.62, .6, .0)), 1752: dict(E=(.5, .5, -.1), D=(.5, .5, -.1), r=-10, ramp=5), 1800: dict(r=-30), 1816: dict(inc=8, ag=.12, ramp=4)}, [(1590, 'medo'), (1756, 'confuso'), (1806, 'uau'), (1818, dict(o='anel', b='grito', s=(-.06, -14), pu=.020))], 1590, 1843, meio=livro_m(so=lambda q: 'D', quando=lambda q: q < 1750), olhar=[(1590, None), (1800, (XB, 1.0, 1.4))]); return [k, h]
def P1(Q, q):
    T = _P1(); pinta_luz(Q, q, T, lambda a: tom(.30) if a and a.nome == 'pirat' else tom(.12)); olhos_escuro(Q, q, T[1], (.6 * math.sin(q * .12), 0), .020, (1612, 1660, 1705, 1770), .85)
    if FL + 3 <= q < 1748: x, y = olhos_px(T[0])[1]; p = na_cabeca(T[0], x + .06, y - .05); Q.estrela(float(p[0]), float(p[1]), 260 * math.sin(math.pi * (q - FL - 3) / 18.) if q < FL + 21 else 0, '#EAF6FF', 1., q * 4, 4, .02)
# ---------------------------------------------------------------- S1: on the flight home
@uma
def _S1():
    A_ = plano.APAGA_S; u = lambda q: plano.quica(q - A_ - 9, .35, .4, .22) if q >= A_ + 9 else 0.; GR = dict(o='anel', b='dentes', s=(-.055, -6), pu=.066)
    h = senta('leit', XA, YH, {1825: dict(LER, r=6), 1880: dict(cab=5), 1904: dict(cab=-3), A_ + 4: dict(D=(.24, .55, .40), ramp=5), A_ + 14: dict(D=(.30, .56, -.52), inc=-4, r=0, ramp=6)}, [(1825, 'esperto'), (1890, 'orgulho'), (1906, 'esperto'), (A_ + 9, GR)], 1825, NQ, sem=2, meio=livro_m(so=lambda q: 'E' if A_ + 3 <= q < A_ + 22 else None), frente=tapa_o(u, 1), olhar=[(1825, None), (1872, None), (1900, (-.86, .7, .95)), (A_ + 8, None)])
    m = senta('mord', XB, YH, {1825: dict(E=(-.40, .7), D=(.40, .7), r=8), 1902: dict(r=24, inc=5), A_ + 10: dict(ag=.35, inc=-6, E=(-.3, .2), D=(.3, .2), ramp=6)}, [(1825, 'neutro'), (1896, 'duvida'), (1914, 'susto'), (A_ + 10, 'medo')], 1825, NQ, U=.56, sem=4, olhar=[(1825, None), (1896, (-.86, .8, 1.05)), (A_ + 12, (-.7, 1.0, 1.4))]); T = [h, m]
    for s in fundo_p(1825, NQ, ks=(0, 1), seed=9, caras=('neutro', 'sorri'), xs=(XB, XA) + XC[:2]): s.frente = tapa_o(); T.append(s)
    return T
def S1(Q, q):
    v = plano.nivel_S(2, q); T = _S1(); pinta_luz(Q, q, T, lambda a: tom(.12 + 1.1 * v)); A_ = plano.APAGA_S
    if q < A_: halo(Q, q, LP, .13, '#FFE9B0', .9)
    if q >= A_ + 6: olhos_escuro(Q, q, T[1], (.7, 0), .026, (1946,), min(1, (q - A_ - 6) / 6.) * .85); olhos_escuro(Q, q, T[0], (0, 0), .066, (), min(1, (q - A_ - 10) / 5.) * .9) if q > A_ + 11 else None
