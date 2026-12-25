# cena2d.py : the bunny, the street, the 911 phone, the party. One function per scene
from coelho2d import *
from rua_num import *
from plano import *
NQ = plano.NQ; FIO = suaviza(CAIDO, 90)
FALA = lambda q: float(plano.BOCA[min(max(int(q), 0), NQ - 1)])
def pinta(Q, q, A):
    """far to near, counting the place an actor hops to (base)"""
    def d(a): i = int(np.clip(q - a.q0, 0, a.n - 1)); return proj(q, a.W[i] + (np.array(a.base(q), float) * [1, 1, 0] if getattr(a, 'base', None) else 0))[1]
    for a in sorted(A, key=lambda a: -d(a)): a.desenha(Q, q)
JU = dict(pE=(-.115, 0), pD=(.115, 0))
def fogo_c(Q, q, forca=1., tam=1.15, p=(-.10, -1.42, .96)): fogo(Q, q, p, tam, forca, 7, 2); fogo(Q, q, (p[0] + .25, p[1] + .5, p[2] + .05), tam * .8, forca, 5, 5, .35, fumo=False)
def janelas(Q, q, pose):
    for lado in (1, -1):
        for a in ('ab', 'bc'): vidro_c(Q, q, pose, 0., lado, qual=a)
def sentado(K, caras, q0, q1, pose=lambda q: PARADO, orelhas=None, maos=False, x=-.10, y=.38, z=.02, r=0, **k):
    """the bunny on the driver's seat, ears bent by the roof"""
    b = lugar(pose, x, y, z); K = {a: dict(d) for a, d in K.items()}
    for a, d in K.items(): d['r'] = d.get('r', 0) + r if ('r' in d or a == min(K)) else None; d['r'] is None and d.pop('r')
    if maos: k.update(liE=prende(pose, (.24, .24, 1.04), b), liD=prende(pose, (.24, .56, 1.04), b)); K[min(K)].update(wE=1, wD=1)
    return Coelho([(q0, (0, 0, 0))], K, caras, q0, q1, U=.52, base=b, sombra=0, orelhas=orelhas or (lambda q: (-44 + 3 * math.sin(q * .13), 46 + 3 * math.sin(q * .11 + 1), -50, 54)), extra=dict(pernas=[]), **k)
def bolo_mesa(Q, q, ang=0., dz=0.): sprite(Q, q, (0., 2.62, .79 + dz), .62, lambda c: bolo(c, 0, 0, 1.05, q, ang), (-1.2, 1.2, -1.5, .4), sombra=0)
# ---------------------------------------------------------------- A1, Q1: one foot in the air
def _heroi(q0, q1, dq):
    K = {q0 - 26: dict(E=(-.86, .02), D=(.86, -.10), pE=(-.10, 0), pD=(.30, -.46), inc=-4, r=-6, cab=4)}
    if not dq: K.update({12: dict(pD=(.34, -.13), inc=4, E=(-.86, -.20), D=(.84, .14), ramp=10), 33: dict(pD=(.26, -.62), inc=-9, E=(-.70, -.50), D=(.74, -.52), cab=-4, ramp=3), 47: dict(pE=(-.115, 0), pD=(.115, 0), inc=0, cab=0, E=(-.50, .10), D=(.50, .10), ramp=6), 57: dict(E=(-.62, -.30), D=(.62, -.30)), 66: dict(E=(-.50, .10), D=(.50, .10)), 70: dict(E=(-.62, -.30), D=(.62, -.30)), 79: dict(E=(-.50, .10), D=(.50, .10))})
    return Coelho([(q0, (0, 0, 0))], K, [(q0 - 30, 'medo')] if dq else [(-30, 'medo'), (10, 'foco'), (31, 'susto'), (54, 'medo'), (64, 'grita')], q0, q1, sem=2, treme=.18, base=lambda q: anda_pulos(q - dq, PUL_A), pulos=() if dq else [(a, b, .44) for a, b, *_ in PUL_A], olhar=[(q0 - 30, (PA[0] + .3, PA[1] - .5, .3)), (31 + dq, None)], frente=lambda c, s, q: (suor(c, s, q, 0, NQ, 1), suor(c, s, q + 11, 0, NQ + 20, -1)))
@uma
def _A1(): return _heroi(0, 89, 0)
@uma
def _Q1(): return _heroi(1735, NQ, NQ)
def A1(Q, q):
    fogo_c(Q, q); _A1().desenha(Q, q); x, y = PA
    if 17 <= q < 34: [arco_e(Q, q, (x + .20 + dx, y - .12, .02), (x + .20 + dx * .5, y - .08, .02 + .10 + .01 * (q % 3)), .020, i, .3, ramo=False, n=4) for i, dx in enumerate((-.12, .02, .15))]; Q.brilho(*map(float, proj(q, (x + .2, y - .1, .05))[0]), 90, '#FFE24A', .5)
    chispa(Q, q, (x + .22, y - .12, .08), 31, .34, 8); titulo(Q, q, 9, 54, "DON'T STEP!", xy=(540, 200), t=150)
def Q1(Q, q): fogo_c(Q, q); _Q1().desenha(Q, q)
# ---------------------------------------------------------------- B1: the birthday wish
def _festa_g(q0, q1, ol=None, K=None, car='sorri'):
    G = (('amiga', -1.02, 3.75, .47), ('amigo', .62, 3.85, .47), ('tia', 1.50, 3.6, .56)); return [Ator(n, [(q0, (x, y))], {q0: dict(r=-20 * np.sign(x)), **(K(i) if K else {})}, [(q0 - 30, car)] if isinstance(car, str) else car, q0, q1, U=U, sem=i * 5 + 3, olhar=ol) for i, (n, x, y, U) in enumerate(G)]
@uma
def _B1():
    l = Ator('lili', [(71, (-.02, .92))], {45: dict(E=(-.30, .62), D=(.30, .62), r=0), 92: dict(E=(-.34, .30), D=(.34, .30), cab=4), 109: dict(D=(.72, -.62), E=(-.72, -.62), pula=.16, ramp=4), 117: dict(pula=0, ramp=4), 136: dict(E=(.12, .40, -.12), D=(.12, .40, -.12), cab=-5), 156: dict(E=(.60, .15, .55), D=(.60, .15, .55), cab=5, pula=.12, ramp=5), 164: dict(pula=0), 172: dict(pula=.14, ramp=4), 180: dict(pula=0)}, [(40, 'feliz'), (134, 'sorri'), (152, 'uau'), (170, 'feliz')], 71, 192, U=.50, sem=3, tras=marias); return l, _festa_g(71, 192, [(40, (0, 1., 1.))], None, [(40, 'feliz')])
def coelho_ic(c, q):
    """the bunny she dreams of"""
    c.save(); c.translate(0, .02); c.scale(.62, .62); b = 5 * math.sin(q * .3); p = D(ang=b, vira=0, sobe=0, q=q, cara=dict(o='feliz', b='dentes', s=(-.03, -6), g=(0, 0)), reb=(1, 1, 0, 1), corpo=(0, .46, 0), pernas=[], giro=0, orelha=(-10 + b, 12 + b, 0, 55), bracos=[dict(s=-1, b=('c', -.62, -.02), w=.080, mao=.072, ab=.7), dict(s=1, b=('c', .62, -.02), w=.080, mao=.072, ab=.7)]); boneco(c, 'coelho', p, 0, 0, 1.); c.restore()
def B1(Q, q): l, g = _B1(); pinta(Q, q, g); bolo_mesa(Q, q); l.desenha(Q, q); balao(Q, q, (745, 400), 235, 147, 184, lambda c: coelho_ic(c, q), (.16, .92, 1.42))
# ---------------------------------------------------------------- C1, C2: on the way, and the wire
@uma
def _C1(): return sentado({150: dict(ag=0), 196: dict(cab=-6), 212: dict(cab=6), 228: dict(cab=-5), 243: dict(cab=0, fr=8)}, [(150, 'feliz'), (243, 'duvida')], 174, 251, plano.pose_C1, lambda q: (-50 + 6 * math.sin(q * .5), 60 + 8 * math.sin(q * .62), -40 + 14 * math.sin(q * .5 + 1), 52 + 22 * math.sin(q * .62 + 1)), True, sem=2, olhar=[(150, None), (243, lambda q: tuple(np.array(plano.seg_C1(q)) + [-.1, -1.6, 2.6]))])
def C1(Q, q): _C1().desenha(Q, q); janelas(Q, q, plano.pose_C1(q)); [zzz_nota(Q, q, tuple(np.array(plano.seg_C1(q)) + [.36, .0, 1.62]), a, i) for i, a in enumerate((180, 196, 212, 226))]
def zzz_nota(Q, q, P, a, i):
    """little music notes from the singing driver"""
    t = q - a
    if not 0 <= t < 26: return
    p, z, f = proj(q, P); k = f / z * .055 * min(1, t / 5.); x, y = float(p[0]) + (90 + 6 * t) * (1 if i % 2 else -1) + 14 * math.sin(t * .4), float(p[1]) - 40 - 9 * t; al = min(1, (26 - t) / 8.)
    Q.pinta(lambda c: (c.save(), c.translate(x, y), c.rotate(10 * math.sin(t * .3)), c.scale(k, k), [(c.drawPath(el(-.35, .55, .34, .26), S(.34 if w else .001, '#1A1420') if w else F('#FFD23E')), c.drawLine(-.04, .5, -.04, -.75, S(.42 if w else .16, '#1A1420' if w else '#FFD23E')), c.drawLine(-.04, -.75, .45, -.45, S(.50 if w else .22, '#1A1420' if w else '#FFD23E'))) for w in (1, 0)], c.restore()), alfa=al)
@uma
def _C2(): return sentado({205: dict(ag=0), 254: dict(fr=10), 276: dict(ag=.35, inc=-6, ramp=3), 286: dict(ag=.12, inc=0)}, [(200, 'duvida'), (256, 'susto'), (276, 'grita'), (290, 'medo')], 233, 300, plano.pose_C2, None, True, sem=2)
def C2(Q, q):
    _C2().desenha(Q, q); janelas(Q, q, plano.pose_C2(q)); P = (-1.78, -2.2, 7.45); chispa(Q, q, P, 252, 1.1, 10); faiscas(Q, q, P, 252, 262, 7, 3, (1.5, 4.5), tam=.05); grito_t(Q, q, (-.6, -2.2, 6.3), 253, 274, 'SNAP!', 150)
    chispa(Q, q, (.05, -.25, 1.95), 275, 1.0, 9, 4); faiscas(Q, q, (.05, -.2, 1.95), 275, 281, 9, 5, (1.5, 4.), tam=.032); poeira(Q, q, (.1, -.6, .1), 1.5, 275, 10, vida=22, cor=('#A89AB0', '#D8C8D0', '#FFF0E4'), alfa=.55)
# ---------------------------------------------------------------- D: it looks dead
@uma
def _D1(): return sentado({255: dict(E=(-.40, .0), D=(.40, .0), ag=.25), 304: dict(ag=.05), 318: dict(cab=8)}, [(255, 'medo'), (304, 'duvida'), (322, 'confuso')], 282, 340, orelhas=lambda q: (-50, 52, -46, 50), sem=2, olhar=[(255, (-.1, -.6, 2.3))])
def D1(Q, q): _D1().desenha(Q, q); janelas(Q, q, PARADO); titulo(Q, q, 300, 334, 'IS IT OFF?', xy=(540, 300), t=165)
MACA = (.735, -.22, .96)                                         # inside door handle
@uma
def _D2():
    return sentado({300: dict(E=(-.42, -.02), D=(.40, .30), r=-6), 343: dict(E=(-.50, -.12), cab=-7), 368: dict(D=(.50, .10), wD=0), 372: dict(wD=1, ramp=16, inc=5, r=14, cab=4)}, [(300, 'duvida'), (340, 'neutro'), (372, 'esperto'), (404, 'susto')], 322, 412, sem=2, liD=lambda q: tuple(np.array(MACA) - [.10 * (1 - lisa((q - 384) / 12)), 0, 0] - np.array(lugar(lambda k: PARADO, -.10, .38, .02)(q))), frente=fone911('E', .66), olhar=[(300, (-.3, -.7, 1.3)), (374, MACA)])
def D2(Q, q): _D2().desenha(Q, q); janelas(Q, q, PARADO); titulo(Q, q, 350, 372, '911', xy=(540, 300), t=210); None
def fone_dash(Q, q, a, b, fala=True): tela_fone911(Q, q, (.02, -.50 + .024, 1.00 + .42 * .80), .745, FALA(q) if a <= q < b else 0., a <= q < b); ondas_som(Q, q, (.02, -.5, 1.72), a, b)
def pata(Q, q, x, y, ang=0., s=1.):
    """a big bunny paw at the edge of the picture (screen coordinates)"""
    def f(c):
        c.save(); c.translate(x, y); c.rotate(ang); c.scale(360 * s, 360 * s); g = pol([(.10, -.17), (1.4, -.30), (1.4, .32), (.10, .19)]); c.drawPath(g, F(PEL[1], 1, gl((0, -.25), (0, .3), [PEL[0], PEL[1], PEL[2]], None))); c.drawPath(g, S(.035)); g = el(.12, .01, .075, .215); c.drawPath(g, F('#FFE9F0')); c.drawPath(g, S(.035))
        for w, cr in ((.215, TR), (.150, '#FFFFFF')): [c.drawLine(-.08, yy * .6, -.40 + .06 * abs(i - 1), yy, S(w, cr)) for i, yy in enumerate((-.15, .0, .15))]; c.drawLine(.0, -.12, -.16, -.32, S(w, cr)); c.drawPath(el(-.04, .0, .13 + (w - .15) * .5, .17 + (w - .15) * .5), F(cr))
        [c.drawLine(-.20, yy, -.30, yy, S(.018, '#C8A8B8')) for yy in (-.075, .075)]; c.restore()
    Q.pinta(f)
def D3(Q, q):
    fone_dash(Q, q, 405, 429); titulo(Q, q, 405, 436, "DON'T!", xy=(540, 235), t=200, cor='#FF5A46'); t = lisa((q - 394) / 9); u = lisa((q - 418) / 12); pata(Q, q, 1190 - 270 * t + 260 * u + 5 * math.sin(q * 2.2) * (q > 405), 1130 - 20 * t, 8)
# ---------------------------------------------------------------- E: a giant bunny who won't get out
@uma
def _E1(): return sentado({405: dict(E=(-.02, .42, -.50), D=(-.02, .36, -.38), r=66), 447: dict(cab=-6, ag=.08), 458: dict(cab=5)}, [(400, 'bravo'), (456, dict(c='bravo', g=(.35, 0)))], 432, 475, sem=2, orelhas=lambda q: (-46, 50 + (16 * math.sin(q * .9) if 446 < q < 456 else 0), -52, 50))
def E1(Q, q): _E1().desenha(Q, q); janelas(Q, q, PARADO)
FILA = (('viz1', -.85, -13.6), ('viz3', -1.45, -12.2), ('viz4', -.45, -13.0), ('viz2', -2.3, -12.9), ('viz5', 2.10, -12.9), ('viz6', 2.75, -13.2), ('viz7', 1.72, -11.7), ('viz8', 3.3, -12.4))
@uma
def _E2():
    T = []
    for i, (n, x, y) in enumerate(FILA): s = -1 if x < .4 else 1; a = 440 + i * 3; T.append(Ator(n, [(438, (x + s * 2.6, y - .8)), (a + 34, (x, y), 'freio')], {430: dict(r=180), a + 40: dict(D=((.62, .20, .30) if i % 3 == 0 else (.42, .98)), E=((.10, .42, .10) if i % 3 == 1 else (-.42, .98)), r=180 + s * 8)}, [(430, 'uau')], 457, 563, U=.60 * (.84 if n == 'viz4' else 1.), sem=i * 3, frente=celular('D') if i % 3 == 0 else None))
    return T, sentado({430: dict(E=(-.02, .42, -.50), D=(-.02, .36, -.38), r=0), 520: dict(cab=6), 540: dict(cab=-6)}, [(430, 'bravo'), (520, 'medo')], 457, 563, sem=2)
def E2(Q, q): T, h = _E2(); h.desenha(Q, q); janelas(Q, q, PARADO); pinta(Q, q, T)
# ---------------------------------------------------------------- F: they laugh, they film, one brings a carrot
F1P = (('viz1', -.42, -12.3), ('viz2', .36, -11.8), ('viz4', .98, -11.45), ('viz3', 1.62, -11.9), ('viz6', .02, -12.9), ('viz8', 1.18, -12.9), ('viz5', 2.12, -12.7))
FILMA = {0: celular('D'), 1: celular('E'), 4: celular('D'), 6: celular('E')}
@uma
def _F1():
    def K(i):
        d = {515: dict(r=180 - 14 * np.sign(F1P[i][1] - .8), E=(-.42, .95), D=(.42, .95))}
        for k in range(4): a = 548 + k * 9 + i * 2 % 5; d[a] = dict(fr=12, ag=.10, ramp=4); d[a + 4] = dict(fr=-4, ag=.0, ramp=4)
        if i == 2: d[552] = dict(D=(.66, .30, .10))
        elif i == 3: d[552] = dict(E=(.05, .36, -.45), D=(.05, .36, -.45))
        elif i in FILMA: d[572 + i] = {('D' if i in (0, 4) else 'E'): (.34, .52, .32), 'fr': 0, 'cab': 5, 'ramp': 7}
        return d
    return povo(F1P, 545, 610, [(515, ['feliz', 'uau', 'feliz'])], K, props={i: (lambda c, s, q, f=f, i=i: f(c, s, q) if q > 575 + i else None) for i, f in FILMA.items()}, olhar=[(515, (.3, 0, 1.1))])
def F1(Q, q): pinta(Q, q, _F1()); [grito_t(Q, q, P, a, b, 'HA!', t, bal=9) for P, a, b, t in (((-.6, -12.2, 2.35), 558, 578, 120), ((1.9, -11.8, 2.25), 565, 586, 105), ((.55, -11.8, 2.55), 573, 592, 95))]
@uma
def _F2():
    c = Ator('cen', [(592, (.70, -12.3)), (650, (.86, -8.9), 'lin')], {560: dict(D=(.62, -.32), E=(-.55, .4), r=180), 612: dict(E=(-.70, -.55)), 620: dict(E=(-.58, -.35)), 628: dict(E=(-.72, -.58)), 636: dict(E=(-.58, -.35))}, [(560, 'feliz')], 592, 652, U=.62, sem=4, frente=mao_cen(1.15, lambda q: -8 + 5 * math.sin(q * .4))); return c, povo((('viz2', -1.0, -13.4), ('viz1', -1.9, -13.8), ('viz5', 2.3, -13.5), ('viz6', 3.1, -13.9), ('viz3', 1.7, -14.2)), 592, 652, [(560, 'feliz')], r=180)
def F2(Q, q): c, T = _F2(); pinta(Q, q, T); c.desenha(Q, q); exclama(Q, q, (.80, -9.8, 2.45), 622, '#FF4A3A', '!', 1.1, 26)
@uma
def _F3():
    K = {600: dict(E=(-.60, -.30), D=(.60, -.30))}
    for k in range(6): a = 632 + k * 8; K[a] = dict(E=(-.40, .05, .55) if False else (.20, .50, .30), D=(.62, .20, .55), inc=5, cab=7, ramp=4); K[a + 4] = dict(E=(.62, .20, .55), D=(.20, .50, .30), inc=-5, cab=-7, ramp=4)
    return sentado(K, [(600, 'grita')], 629, 677, sem=2, treme=.4, orelhas=lambda q: (-46 + 9 * math.sin(q * .8), 48 + 9 * math.sin(q * .8), -46, 50))
def F3(Q, q): _F3().desenha(Q, q); janelas(Q, q, PARADO); titulo(Q, q, 644, 667, 'GO BACK!', xy=(540, 300), t=180, cor='#FF5A46')
F4P = (('viz1', -.62, -12.5), ('cen', .62, -11.35), ('viz4', 1.42, -11.6), ('viz2', -.12, -11.9), ('viz3', 2.05, -12.2), ('viz6', .15, -13.0), ('viz8', 1.35, -13.0))
@uma
def _F4():
    def K(i):
        d = {630: dict(r=180, D=(.70, .1, .55) if i != 1 else (.62, -.32), E=(-.42, .9))}
        for k in range(7): a = 656 + k * 8 + i % 4; b = 'E' if i == 1 else 'D'; d[a] = {b: (.92, .10, .50), 'cab': 5, 'ramp': 4}; d[a + 4] = {b: (.56, .10, .82), 'cab': -5, 'ramp': 4}
        return d
    return povo(F4P, 659, 706, [(630, 'feliz')], K, props={1: mao_cen(1.15, lambda q: -6 + 6 * math.sin(q * .4))}, olhar=[(630, (.4, 0, 1.1))])
def F4(Q, q): pinta(Q, q, _F4()); titulo(Q, q, 677, 697, 'HI!', xy=(540, 290), t=190)
# ---------------------------------------------------------------- H: fire
@uma
def _H1(): return sentado({660: dict(E=(-.40, .1), D=(.40, .1), r=-14), 700: dict(fr=14, cab=6), 709: dict(fr=6, cab=-6), 717: dict(E=(-.62, -.30), D=(.62, -.30), fr=-10, ag=.1, ramp=3)}, [(660, 'cansado'), (699, 'duvida'), (716, 'susto'), (724, 'grita')], 688, 737, sem=2, olhar=[(660, None), (700, (-.2, -1.2, 1.15))])
def H1(Q, q):
    _H1().desenha(Q, q); janelas(Q, q, PARADO); poeira(Q, q, (-.62, -1.30, 1.0), .42 + .4 * lisa((q - 700) / 25), 684, 2, cont=(684, 740), vida=34, cor=('#5A4E62', '#857688', '#BBA8B0'), vz=2.0, alfa=.75); fogo_c(Q, q, lisa((q - 715) / 12), .72, (-.30, -1.40, .92))
    if 700 <= q < 716: ondas_nariz(Q, q)
def ondas_nariz(Q, q):
    p, z, f = proj(q, (.30, -.10, 1.32)); k = f / z * .13; Q.pinta(lambda c: [c.drawPath(cur([(float(p[0]) + s * k * (1.7 + .35 * i), float(p[1]) - k * .3 + 6 * math.sin(q * 1.1 + i)), (float(p[0]) + s * k * (2.05 + .35 * i), float(p[1]) - k * .05), (float(p[0]) + s * k * (1.7 + .35 * i), float(p[1]) + k * .3)]), S(9, '#FFFFFF', .85)) for s in (-1,) for i in (0, 1)])
@uma
def _H2(): return sentado({690: dict(E=(-.46, .02), D=(.46, .02), r=50), 731: dict(r=28, ag=.05), 757: dict(r=78, fr=12), 772: dict(cab=7)}, [(690, 'medo'), (732, 'susto'), (757, 'medo'), (770, 'triste')], 719, 791, sem=2, treme=.35, olhar=[(690, (.0, -1.5, 1.2)), (757, (1.6, -.3, .1))])
def H2(Q, q):
    _H2().desenha(Q, q); janelas(Q, q, PARADO); fogo_c(Q, q, 1., .95); proibido(Q, q, (300, 330), 150, 738, 786, lambda c: (c.save(), c.scale(.95, .95), ic_carro(c, q), c.restore())); proibido(Q, q, (770, 330), 150, 764, 788, lambda c: (c.save(), c.scale(.95, .95), ic_pe(c, q), c.restore()))
def I0(Q, q): fone_dash(Q, q, 784, 828); titulo(Q, q, 784, 799, 'JUMP!', xy=(540, 235), t=200, cor='#FF5A46'); titulo(Q, q, 801, 832, "DON'T TOUCH!", xy=(540, 235), t=140, cor='#FF5A46'); poeira(Q, q, (-.2, -2.2, 1.0), .9, 730, 2, cont=(730, 840), vida=40, cor=('#4A3E52', '#6E5E70', '#A08A94'), vz=1.6, alfa=.6)
# ---------------------------------------------------------------- I: the jump and the hops
TUCK = lambda a, b: {a: dict(pE=(-.115, -.42), pD=(.115, -.42), ramp=5), b: dict(pE=(-.115, 0), pD=(.115, 0), ramp=5)}
@uma
def _I1():
    K = {795: dict(E=(-.35, .6), D=(.35, .6), r=62, ag=.42, **JU), 834: dict(ag=.62, E=(.30, -.40, -.55), D=(.30, -.40, -.55), fr=16), 843: dict(ag=-.10, E=(.45, .25, .85), D=(.45, .25, .85), fr=-4, ramp=4), 862: dict(E=(.85, .10, .25), D=(.85, .10, .25)), 867: dict(ag=.55, fr=12, ramp=3), 877: dict(ag=.06, fr=0, E=(.80, .10, -.05), D=(.80, .10, -.05))}
    for a, d in TUCK(846, 859).items(): K.setdefault(a, {}).update(d)
    return Coelho([(821, (0, 0, 0))], K, [(795, 'medo'), (834, 'foco'), (843, 'grita'), (868, 'susto'), (882, 'medo')], 821, 899, base=lambda q: salto_I1(q) if q < 884 else anda_pulos(q, [(886, 895, (2.75, -.55, 0), (2.7, -1.4, 0))]), pulos=[(886, 895, .42)], sem=2, chao=0., anda=False)
def I1(Q, q): fogo_c(Q, q); _I1().desenha(Q, q); poeira(Q, q, (2.75, -.65, .05), 1.0, 867, 10, vida=20, cor=('#A89AB0', '#D8C8D0', '#FFF0E4'), alfa=.7, vz=.4); titulo(Q, q, 869, 890, 'BOTH FEET!', xy=(540, 300), t=165)
def pulador(P_, q0, q1, r, caras=None, alt=.46, K=None, U=.60, **k):
    """the bunny on a chain of hops"""
    K0 = {q0 - 26: dict(E=(-.52, .10), D=(.52, .10), r=r, **JU)}
    for a, b, *_ in P_: K0[a - 1] = dict(E=(-.62, -.30), D=(.62, -.30), ramp=4); K0[b - 1] = dict(E=(-.52, .15), D=(.52, .15), ramp=4)
    for a, d in (K or {}).items(): K0.setdefault(a, {}).update(d)
    return Coelho([(q0, (0, 0, 0))], K0, caras or [(q0 - 30, 'grita'), (q0 + 24, 'medo'), (q0 + 50, 'grita')], q0, q1, U=U, base=lambda q: anda_pulos(q, P_), pulos=[(a, b, alt) for a, b, *_ in P_], sem=2, chao=0., **k)
@uma
def _I2():
    F_ = (('viz1', .78, -12.2), ('viz3', .20, -12.7), ('viz2', 1.12, -13.2), ('viz5', 3.05, -12.2), ('viz6', 3.62, -12.7), ('viz8', 3.45, -13.4))
    def K(i):
        d = {850: dict(r=180, E=(-.42, .8), D=(.42, .8))}
        for k in range(8): a = 908 + i * 2 + k * 7; u = i % 2; d[a] = dict(E=(.62, .15, .75), D=(.62, .15, .75), ag=.08, ramp=3) if u else dict(E=(.34, .42, .46), D=(.34, .42, .46), ramp=3); d[a + 3] = dict(E=(.70, .15, .95), D=(.70, .15, .95), ag=-.05, ramp=3) if u else dict(E=(.02, .44, .46), D=(.02, .44, .46), ramp=3)
        return d
    return pulador(PUL_I2, 881, 954, -4), povo(F_, 881, 954, [(850, 'feliz')], K)
def I2(Q, q): h, T = _I2(); fogo_c(Q, q); pinta(Q, q, [h] + T)
# ---------------------------------------------------------------- J: the rings
def J1(Q, q):
    fogo_c(Q, q, 1.)
    if q >= 962:
        for k in range(0, 5): t = (q - 962 - k * 20) / 24.; 0 < t < 1.25 and pulso_fio(Q, q, FIO, t * 1.02 - .24, t * 1.02)
        a = FIO[-1]; [arco_e(Q, q, a, (a[0] + dx, a[1] + dy, .03), .020, i, .3, n=5, ramo=False) for i, (dx, dy) in enumerate(((-.35, -.22), (.28, -.38), (-.12, -.50))) if (q // 4 + i) % 3]
    chispa(Q, q, FIO[-1], 985, .75, 10, 2); titulo(Q, q, 985, 1008, 'ALIVE!', xy=(540, 300), t=200)
@uma
def _J2(): return Ator('viz4', [(1040, (.95, 5.05, .15))], {1010: dict(D=(.42, .30, -.10), E=(-.42, .6), r=-14), 1044: dict(D=(.50, -.35, .60), fr=-8), 1051: dict(D=(.25, .65, .10), fr=16, ramp=3), 1066: dict(E=(.60, .15, .55), D=(.60, .15, .55), fr=0, pula=.12, ramp=4), 1074: dict(pula=0)}, [(1010, 'esperto'), (1058, 'feliz')], 1040, 1104, U=.56, sem=4)
def J2(Q, q): _J2().desenha(Q, q); espirro(Q, q, (0, 1.9, .02), 1064, .62, 20, 3, 24)
def J3(Q, q):
    fogo_c(Q, q, 1.)
    for i, (a, x, y) in enumerate(((1098, -1.6, -2.6), (1106, 2.2, -1.9), (1114, .4, -4.0), (1119, -2.4, -3.8), (1124, 2.7, -4.2), (1129, .9, -2.7), (1133, -1.0, -5.0), (1138, 1.8, -5.6), (1143, -.4, -3.2), (1148, 2.4, -3.1))): chispa(Q, q, (x, y, .15), a, .85, 10, i)
    grito_t(Q, q, (.9, -4.3, .5), 1116, 1144, 'ZAP!', 190)
# ---------------------------------------------------------------- K, L: one foot in each ring, both feet in one
XK = .55
@uma
def _K1(): return Coelho([(1141, (XK, KC))], {1110: dict(E=(-.50, .15), D=(.50, .15), r=80, **JU), 1158: dict(pD=(.34, -.34), inc=-6, E=(-.72, -.10), D=(.72, -.10), ramp=6), 1168: dict(pD=(.45, 0), inc=3, ag=.10, ramp=5), 1186: dict(pE=(-.34, -.30), inc=7, ramp=6), 1198: dict(pE=(-.45, 0), inc=0, ag=.16, ramp=6), 1212: dict(E=(-.62, -.02), D=(.62, -.02))}, [(1110, 'medo'), (1156, 'foco'), (1204, 'susto'), (1222, 'medo')], 1141, 1249, sem=2, treme=.2, olhar=[(1110, None), (1160, (1.4, KC + .3, .1)), (1186, (1.4, KC - .3, .1)), (1222, None)])
def rotulo_p(Q, q, y, txt, q0, q1, cor, z=.50, t=112): titulo(Q, q, q0, q1, txt, P=(XK + .2, y, z), t=t, cor=cor)
def K1(Q, q):
    _K1().desenha(Q, q); [chispa(Q, q, (XK + .12, y, .10), a, .34, 9, a) for a, y in ((1172, KC + .27), (1203, KC - .27))]; rotulo_p(Q, q, KC + .98, 'HIGH', 1219, 9999, '#FF5A3A'); rotulo_p(Q, q, KC - .98, 'LOW', 1225, 9999, '#FFE070')
@uma
def _K2(): return Coelho([(1231, (XK, KC))], {1200: dict(E=(-.62, -.02), D=(.62, -.02), r=80, pE=(-.45, 0), pD=(.45, 0), ag=.16), 1250: dict(E=(-.90, -.30), D=(.90, -.30), ag=.02, ramp=3), 1306: dict(E=(-.60, .10), D=(.60, .10), ag=.14, cab=6)}, [(1200, 'medo'), (1250, 'grita'), (1306, 'cansado')], 1231, 1324, sem=2, treme=0., modo=lambda q: 1 if 1252 <= q < 1304 and ((q - 1252) // 4) % 2 == 0 else 0, orelhas=lambda q: ((-10 + 16 * math.sin(q * 2.9), 12 + 16 * math.sin(q * 2.3), 30 * math.sin(q * 2.1), 40 * math.sin(q * 2.7)) if 1250 <= q < 1305 else (-30, 34, -40, 64)))
def corrente_p(Q, q, s, t, cor='#FFE24A'):
    """the current: from the right foot up the leg, over the hips, down the other leg (share t of the way)"""
    if t <= .02 or not getattr(s, 'p', None): return
    m, H_ = s.m, s.Hc; T = lambda p: m.p0 + m.M @ (np.array(p, float) + H_); L = {g['s']: g for g in s.p.pernas}; a, b = L[1], L[-1]; h = np.array([0, -.06]); P = np.array([T(a['b']), T(a['j']), T(np.array(a['a']) + h), T(np.array(b['a']) + h), T(b['j']), T(b['b'])]); P = P if len(P) else None; u = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; w = np.linspace(0, u[-1] * min(t, 1), 46); X = np.stack([np.interp(w, u, P[:, j]) for j in (0, 1)], 1); k = m.D; r = random.Random(q // 2); Z = [tuple(map(float, x + (np.array([r.uniform(-1, 1), r.uniform(-1, 1)]) * k * .035 if 0 < i < 45 else 0))) for i, x in enumerate(X)][::2] + [tuple(map(float, X[-1]))]; d = X[-1] - X[-5]; d = d / (np.hypot(*d) + 1e-6); n = np.array([-d[1], d[0]]); e = X[-1]; pt = lambda v: tuple(map(float, v)); sg = pol([pt(e + d * k * .20), pt(e + n * k * .15 - d * k * .02), pt(e - n * k * .15 - d * k * .02)])
    Q.brilho(*map(float, e), k * .5, cor, .5); Q.pinta(lambda c: [(c.drawPath(pol(Z, False), S(k * a_, cr)), c.drawPath(sg, S(k * b_, cr)), c.drawPath(sg, F(cr))) for a_, b_, cr in ((.155, .09, '#4A2A7A'), (.095, .001, cor), (.035, .001, '#FFFFFF'))])
def K2(Q, q):
    s = _K2(); s.desenha(Q, q); t = float(np.interp(q, [1250, 1262, 1281, 1290, 1308], [0, .12, .45, .60, 1.])); corrente_p(Q, q, s, t if q < 1316 else 0)
    if 1250 <= q < 1312: [arco_e(Q, q, (XK + .1, KC + .27 * sg, .04), (XK + .1, KC + sg * (.27 + .5 * ((i + 1) / 3.)), .04 + .12 * (i % 2)), .018, i + sg, .3, ramo=False, n=5) for sg in (-1, 1) for i in range(2)]
    rotulo_p(Q, q, KC + 1.02, 'HIGH', 1210, 1330, '#FF5A3A'); rotulo_p(Q, q, KC - 1.02, 'LOW', 1210, 1330, '#FFE070')
YL = -5.24
@uma
def _L1(): return Coelho([(1306, (0, 0, 0))], {1275: dict(E=(-.60, .10), D=(.60, .10), r=80, pE=(-.45, 0), pD=(.45, 0), ag=.14), 1322: dict(pE=(-.115, -.05), pD=(.115, -.05), E=(-.66, -.40), D=(.66, -.40), ramp=8), 1332: dict(pE=(-.115, 0), pD=(.115, 0), E=(-.50, .20), D=(.50, .20)), 1356: dict(E=(.02, .34, -.42), D=(.02, .40, -.34), cab=-5), 1376: dict(cab=5)}, [(1275, 'cansado'), (1320, 'susto'), (1334, 'medo'), (1352, 'orgulho')], 1306, 1396, sem=2, pulos=[(1321, 1332, .42)], base=lambda q: anda_pulos(q, [(1321, 1332, (XK, KC, 0), (XK, YL, 0))]), chao=0.)
def L1(Q, q):
    _L1().desenha(Q, q); [chispa(Q, q, (XK + .1, YL + dy, .12), a, .40, 10, a) for a, dy in ((1342, .85), (1350, -.85), (1362, .95), (1371, -.90), (1382, .9))]; titulo(Q, q, 1334, 1388, 'SAME RING', xy=(540, 290), t=165); tique(Q, q, (XK + .15, YL + .55, 1.62), 1352, 1392, .30)
# ---------------------------------------------------------------- M: the rule
@uma
def _M1(): return sentado({1350: dict(E=(-.50, -.12), D=(.40, .30), r=6), 1396: dict(D=(.58, -.28), cab=5), 1410: dict(D=(.50, -.10)), 1430: dict(D=(.60, -.32), cab=-4)}, [(1350, 'calmo'), (1396, 'sorri'), (1440, 'calmo')], 1378, 1462, sem=2, frente=fone911('E', .70, lambda q: .5 + .4 * math.sin(q * .8) if q < 1416 else 0.))
def M1(Q, q): _M1().desenha(Q, q); janelas(Q, q, PARADO); titulo(Q, q, 1393, 1414, 'STAY IN', xy=(540, 290), t=185, cor='#6CE07A'); titulo(Q, q, 1418, 1455, '911', xy=(540, 290), t=225)
def sai_M2(q): a, b = np.array(no_carro(PARADO, (-.10, .38, .02))), np.array(SOLEIRA); return tuple(a + (b - a) * lisa((q - 1482) / 11.))
@uma
def _M2():
    a = sentado({1420: dict(E=(-.42, .1), D=(.42, .1), r=0), 1464: dict(E=(-.62, -.30), D=(.62, -.30), ramp=3), 1474: dict(D=(.66, .15), r=30)}, [(1420, 'calmo'), (1462, 'susto'), (1472, 'grita')], 1444, 1503, sem=2)
    b = Coelho([(1444, (0, 0, 0))], {1420: dict(E=(-.40, .3), D=(.40, .3), r=40, ag=.55, **JU), 1490: dict(ag=.40, E=(.30, -.35, -.5), D=(.30, -.35, -.5), r=58)}, [(1420, 'grita'), (1492, 'foco')], 1444, 1503, sem=2, base=sai_M2, sombra=0, U=.56, orelhas=lambda q: (-30, 34, -40, 50)); return a, b
def M2(Q, q): a, b = _M2(); (a if q < 1483 else b).desenha(Q, q); fogo_c(Q, q, lisa((q - 1459) / 8)); janelas(Q, q, PARADO) if q < 1474 else None; titulo(Q, q, 1467, 1494, 'FIRE!', xy=(540, 290), t=215, cor='#FF6A2E')
@uma
def _M3():
    K = {1455: dict(E=(-.52, .1), D=(.52, .1), r=34, **JU), 1516: dict(E=(.30, .30, -.40), D=(.30, .30, -.40), ag=.10)}
    for k in range(5): a = 1516 + k * 6; K.setdefault(a, {}).update(dict(pE=(-.125, 0), pD=(.135, -.055), inc=2, ramp=2)); K[a + 3] = dict(pE=(-.135, -.055), pD=(.125, 0), inc=-2, ramp=2)
    K[1546] = dict(ag=.02, E=(-.55, -.1), D=(.55, -.1), inc=0, **JU); P_ = PUL_M3
    return Coelho([(1485, (0, 0, 0))], K, [(1455, 'grita'), (1514, 'foco'), (1546, 'medo'), (1560, 'grita')], 1485, 1585, base=pos_M3, pulos=[(a, b, .44) for a, b, *_ in P_], sem=2, chao=0.), povo((('viz2', 1.0, -14.2), ('viz1', .2, -14.9), ('viz4', 2.2, -14.6)), 1485, 1585, [(1455, 'feliz')], lambda i: {1455: dict(r=150), **{1530 + 7 * k + i: dict(E=(.62, .15, .75 + .2 * (k % 2)), D=(.62, .15, .75 + .2 * (k % 2)), ramp=3) for k in range(8)}})
def M3(Q, q):
    h, T = _M3(); fogo_c(Q, q); pinta(Q, q, T); medida(Q, q, (2.75, -.9, .07), (2.75, -.9 - 10.67 * lisa((q - 1528) / 44.) - .02, .07), 1529, 1586, '35 FT', t=150); h.desenha(Q, q); titulo(Q, q, 1500, 1514, 'HOP', xy=(540, 290), t=215); titulo(Q, q, 1515, 1534, 'OR SHUFFLE', xy=(540, 290), t=165)
# ---------------------------------------------------------------- N, O: he doesn't stop
MORDE = 1622
@uma
def _N1():
    c = Ator('cen', [(1567, (.12, -12.75))], {1540: dict(D=(.86, -.05), E=(-.42, .7), r=8), MORDE: dict(D=(.80, -.12), cab=-8, ramp=3), MORDE + 14: dict(D=(.52, -.02), cab=6)}, [(1540, 'feliz'), (MORDE, 'susto'), (MORDE + 15, 'confuso')], 1567, 1653, U=.62, sem=4, frente=mao_cen(1.15, lambda q: 14 + 4 * math.sin(q * .3), lambda q: .55 * (q >= MORDE)), olhar=[(1540, None), (1600, lambda q: tuple(np.array(anda_pulos(q, PUL_N1)) + [0, 0, 1.2])), (MORDE + 15, (.75, -13., 1.4))])
    return c, pulador(PUL_N1, 1567, 1653, -18, [(1540, 'grita'), (1606, 'foco'), (1618, 'grita'), (1628, 'foco')], alt=.52), povo((('viz2', -1.25, -12.9), ('viz1', -2.05, -13.2), ('viz5', 4.3, -12.6), ('viz8', -.75, -11.9)), 1567, 1653, [(1540, 'feliz'), (1620, 'uau')], r=10, olhar=[(1540, lambda q: tuple(np.array(anda_pulos(q, PUL_N1)) + [0, 0, 1.2]))])
def N1(Q, q):
    c, h, T = _N1(); fogo_c(Q, q); pinta(Q, q, T + [c, h]); P = (.86, -13.2, 1.50); grito_t(Q, q, (.45, -13.2, 2.75), MORDE, MORDE + 22, 'CHOMP!', 150, '#FF9A3E')
    t = (q - MORDE) / 30.
    if 0 <= t < .42:
        r = random.Random(4)
        for j in range(9): a, v = r.uniform(.2, 2.9), r.uniform(2.0, 3.6); p, z, f = proj(q, (P[0] + math.cos(a) * v * t, P[1], P[2] + math.sin(a) * v * t - 4.6 * t * t)); k = f / z * r.uniform(.02, .045); Q.pinta(lambda c_: (c_.drawPath(ret(float(p[0]) - k, float(p[1]) - k, float(p[0]) + k, float(p[1]) + k, k * .4), F('#FF8A2A')), c_.drawPath(ret(float(p[0]) - k, float(p[1]) - k, float(p[0]) + k, float(p[1]) + k, k * .4), S(3.5))))
OLHA = lambda q: tuple(np.array(salto_N2(q)) + [0, 0, 1.3])
@uma
def _N2():
    K = {1610: dict(E=(-.55, 0), D=(.55, 0), r=0, **JU), 1662: dict(E=(.55, .15, .90), D=(.55, .15, .90), ag=-.1, ramp=4), 1682: dict(E=(.85, .1, .2), D=(.85, .1, .2)), 1689: dict(ag=.50, ramp=3), 1698: dict(ag=.06)}
    for a, d in TUCK(1665, 1682).items(): K.setdefault(a, {}).update(d)
    h = Coelho([(1635, (0, 0, 0))], K, [(1610, 'grita')], 1635, 1701, base=salto_N2, pulos=[(1646, 1655, .42)], sem=2, chao=0.)
    G = _festa_g(1635, 1701, [(1600, OLHA)], lambda i: {1662 + 3 * i: dict(ag=.75, E=(.30, .15, .80), D=(.30, .15, .80), ramp=4), 1688 + 2 * i: dict(ag=.1)}, [(1600, 'uau'), (1662, 'susto')])
    l = Ator('lili', [(1635, (-1.25, 1.45))], {1610: dict(E=(-.40, .7), D=(.40, .7), r=150), 1660: dict(E=(.30, .30, .25), D=(.30, .30, .25)), 1684: dict(r=90)}, [(1610, 'uau')], 1635, 1701, U=.50, sem=3, tras=marias, olhar=[(1600, OLHA)]); return h, G, l
def N2(Q, q): h, G, l = _N2(); pinta(Q, q, G + ([h] if q < 1674 else [])); bolo_mesa(Q, q, 5 * math.sin((q - 1668) * .7) * math.exp(-max(q - 1668, 0) * .08) * (q > 1668)); l.desenha(Q, q); q >= 1674 and h.desenha(Q, q); poeira(Q, q, (.40, .95, .05), .9, 1689, 9, vida=18, cor=('#7A9A5A', '#B8C88A', '#F0F0C8'), alfa=.6, vz=.5)
@uma
def _O1():
    P_ = [(1676 + 14 * i, 1685 + 14 * i, .40) for i in range(6)]; K = {1650: dict(E=(-.50, .10), D=(.50, .10), r=-12, **JU), 1728: dict(v=-.16, ramp=4), 1734: dict(v=.16, ramp=5), 1741: dict(v=-.16, ramp=5), 1748: dict(v=.10)}
    for a, b, _ in P_: K.setdefault(a - 1, {}).update(dict(E=(-.60, -.22), D=(.60, -.22), ramp=4)); K.setdefault(b, {}).update(dict(E=(-.50, .12), D=(.50, .12), ramp=4))
    h = Coelho([(1683, (.62, .62))], K, [(1650, 'medo'), (1726, 'susto')], 1683, 1753, sem=2, pulos=P_, treme=.15, frente=lambda c, s, q: (suor(c, s, q, 0, NQ, 1), suor(c, s, q + 9, 0, NQ, -1)), olhar=[(1650, None), (1700, (-.4, .2, 1.1)), (1724, None)])
    l = Ator('lili', [(1683, (-.45, .30))], {1650: dict(E=(.42, .02, -.62), D=(.42, .02, -.62), r=42), 1700: dict(cab=7), 1728: dict(cab=-4, r=20)}, [(1650, 'duvida'), (1693, dict(c='fala', o='meio', s=(-.01, 0))), (1727, 'duvida')], 1683, 1753, U=.50, sem=3, tras=marias, fala=(1693, 1727), olhar=[(1650, (.6, .5, 1.5)), (1730, None)]); return h, l, _festa_g(1683, 1753, [(1650, (.6, .6, 1.5))], None, 'confuso')
def O1(Q, q): h, l, G = _O1(); pinta(Q, q, G); bolo_mesa(Q, q); h.desenha(Q, q); l.desenha(Q, q)
