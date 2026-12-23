# elenco2d.py : extra cast, hats, hand props and drawn effects (reusable in every story)
from ajuda import *
from ator25 import Ator2 as Ator, parede, turma
import elenco, bonecos as B, plano, mov
from bonecos import *
def capacete(cor=('#F6C22E', '#FFE58A', '#C48A14'), lampada=False):
    """hard hat: dome, ridge, short brim; optional miner's lamp"""
    def f(c, p):
        tau = math.radians(14 + (p.hp or 0)); cp, h = .455, .335; t = np.radians(np.linspace(0, 90, 14)); niv = [(float(max(a, .002)), float(b)) for a, b in zip(cp * np.cos(t) ** .62, -h * np.sin(t) ** .92)]; yaw = (p.vira or 0) * 260
        q = pol(anel(.545, .015, tau, 60, curl=.03)); c.drawPath(q, F(cor[0], 1, gl((-.5, 0), (.5, 0), [cor[1], cor[0], cor[2]], [0, .4, 1]))); c.drawPath(q, S(E * .85)); q = solido(niv, tau); c.drawPath(q, F(cor[0], 1, gl((-cp, -h), (cp, 0), [cor[1], cor[0], cor[2]], [0, .42, 1]))); c.save(); c.clipPath(q, doAntiAlias=True)
        x = math.sin(math.radians(yaw)) * .40
        for d in (-.075, .075): c.drawPath(cur([(x + d * 1.25, .06), (x * .8 + d * 1.2, -h * .55), (x * .3 + d * .8, -h * 1.0)]), S(.020, cor[2]))
        c.drawPath(cur([(-cp * .80, -h * .25), (-cp * .66, -h * .62), (-cp * .36, -h * .88)]), S(.030, '#FFFFFF', .75)); c.restore(); c.drawPath(q, S(E * .95))
        if lampada and not p.nuca: y = -.115; c.drawPath(ret(x - .10, y - .085, x + .10, y + .085, .03), F('#4A4652')); c.drawPath(ret(x - .10, y - .085, x + .10, y + .085, .03), S(.022)); c.drawPath(el(x, y, .068, .068), F('#FFF6C8', 1, gr((x, y), .07, ['#FFFFFF', '#FFF0A8', '#FFD24A'], None))); c.drawPath(el(x, y, .068, .068), S(.018))
    return f
B.HAT.update(cap_am=capacete(), cap_br=capacete(('#F4F2EE', '#FFFFFF', '#BDB8C4')), cap_mi=capacete(('#F6C22E', '#FFE58A', '#C48A14'), True), cap_mv=capacete(('#E8522E', '#FF9A74', '#A83214'), True)); B.YH.update(cap_am=-.265, cap_br=-.265, cap_mi=-.265, cap_mv=-.265)
def colete(cor, fita='#FFF0A0'):
    def f(c, w, h, t, k):
        simples(c, w, h, t, k, cor, botoes=None, bolso=False); a, b = w; [(c.drawLine(-b * 1.3, y * h, b * 1.3, (y + .01) * h, S(.085, cor[3])), c.drawLine(-b * 1.3, y * h, b * 1.3, (y + .01) * h, S(.062, fita))) for y in (.40, .70)]
        x = t * .6; [c.drawLine(x + s * .15, -.1, x + s * .17, .40 * h, S(.060, fita)) for s in (-1, 1)]; None if k else c.drawLine(x, 0, x, h, S(.016, cor[3]))
    return f
LAR = ('#FFB05A', '#F5822A', '#CC5E14', '#8A3A0A'); AMA = ('#FFE07A', '#F5C430', '#CE9A18', '#8A620A'); AZU = ('#7CB0F2', '#3E7CD8', '#2A5CAE', '#173A74')
EL['pesc'] = D(EL['op'], chapeu='palheta'); EL['chefe_s'] = D(EL['major'], roupa=colete(LAR), chapeu='cap_br'); EL['oper'] = D(EL['mec'], chapeu='cap_am'); EL['oper2'] = D(EL['trab1'], chapeu='cap_am', roupa=colete(AZU))
EL['min1'] = D(EL['velho2'], roupa=colete(LAR), chapeu='cap_mi', cab='#5A3E2C', cab2='#38261A'); EL['min2'] = D(EL['ajud'], roupa=colete(AZU), chapeu='cap_mv'); EL['min3'] = D(EL['sold2'], roupa=colete(AMA), chapeu='cap_mv'); EL['min4'] = D(EL['marrom'], roupa=colete(LAR), chapeu='cap_mi', cab='#D8702E', cab2='#A04A1A'); EL['capit'] = D(EL['func'], bigode=('#8A8490', 1.1, 'morsa'))
def pizza(c, x, y, r, ang=0., achata=1.):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(1, achata); W = max(.02, r * .085); q = el(0, 0, r, r); c.drawPath(q, F('#D8923E', 1, gl((-r, -r), (r, r), ['#F2BE6A', '#D8923E', '#A8602A'], None))); c.drawPath(q, S(W)); q = el(0, 0, r * .83, r * .83); c.drawPath(q, F('#FFD45A', 1, gl((-r, -r), (r, r), ['#FFE48A', '#FFC93E', '#F0A02E'], None))); c.drawPath(q, S(W * .4, '#C8502A'))
    for a, d in ((.3, .50), (1.5, .42), (2.7, .54), (3.9, .46), (5.1, .52), (0, 0)): X, Y = math.cos(a) * d * r, math.sin(a) * d * r; q = el(X, Y, r * .155, r * .155); c.drawPath(q, F('#D8402E', 1, gr((X - r * .04, Y - r * .05), r * .18, ['#F0705A', '#D8402E', '#A82820'], None))); c.drawPath(q, S(W * .38, '#7A1E18'))
    for a, d in ((.95, .62), (2.1, .30), (3.3, .66), (4.5, .24), (5.75, .64)): X, Y = math.cos(a) * d * r, math.sin(a) * d * r; c.drawPath(el(X, Y, r * .075, r * .042), F('#4E9A3A'))
    [c.drawLine(0, 0, math.cos(a) * r * .84, math.sin(a) * r * .84, S(W * .34, '#C8842E', .75)) for a in np.arange(6) * math.pi / 3 + .2]; c.restore()
def mao_pizza(r=.40): return lambda c, s, q: pizza(c, float(s.J['D'][0]) + .05, float(s.J['D'][1]) - r * .72, r, 8 * math.sin(q * .10), .96)
def vara(comp=2.1, linha=1.7, puxa=lambda q: 0.):
    """fishing rod in the right hand"""
    def f(c, s, q):
        b = np.array(s.J['D'], float); k = puxa(q); tip = b + [comp * .86, -comp * .62 + .10 * math.sin(q * .13) + k]; m = (b + tip) / 2 + [-.10, -.20]; L = [tuple(b + [-.22, .16]), tuple(b), tuple(m), tuple(tip)]; traco(c, L, [.10, .10, .065, .045], TR, 1, 30); traco(c, L, [.058, .058, .032, .018], '#C8843E', 1, 30); c.drawPath(cur([tuple(tip), tuple(tip + [.06, linha * .5]), tuple(tip + [.02, linha])]), S(.018, '#F4F4F4')); e = tip + [.02, linha]; c.drawPath(el(float(e[0]), float(e[1]), .06, .06), F('#E8322E')); c.drawPath(el(float(e[0]), float(e[1]), .06, .06), S(.022))
    return f
def espirro(Q, q, P, q0, tam=1., n=26, seed=0, dur=30):
    """splash: drops on arcs plus white mist"""
    t = q - q0
    if t < 0 or t > dur + 12: return
    r = random.Random(seed + q0); L = []
    for j in range(n):
        a = r.uniform(0, 6.28); v = r.uniform(.4, 1.) * tam; vz = r.uniform(.6, 1.35) * tam; u = t / 30.; w = np.array(P, float) + [math.cos(a) * v * u * 1.7, math.sin(a) * v * u * 1.2, vz * 4.6 * u - 5.2 * u * u * max(tam, .6)]
        if w[2] < P[2] - .1: continue
        p, z, f = proj(q, w); L.append((p, f / z * r.uniform(.025, .075) * tam, r.choice(('#FFFFFF', '#DDF4FB', '#9AD8EC')))) if z > .4 else None
    Q.pinta(lambda c: [(c.drawPath(el(float(p[0]), float(p[1]), k, k * 1.25), F(cr)), c.drawPath(el(float(p[0]), float(p[1]), k, k * 1.25), S(k * .28, '#2E7C9C', .55))) for p, k, cr in L]); poeira(Q, q, P, .95 * tam, q0, 12, vida=dur, cor=('#BFE4F0', '#E8F8FC', '#FFFFFF'), vz=1.5, seed=seed, alfa=.85, prof=False)
def medida(Q, q, A, B_, q0, q1, txt, cor='#FFD23E', t=92, lado=1):
    """growing yellow measuring line between two world points, with its label"""
    if not q0 <= q < q1: return
    k = mov.quica(q - q0, .2, .3, .2) if q - q0 < 24 else 1.; k = min(k, 1.); al = min(1, (q1 - q) / 5); A, B_ = np.array(A, float), np.array(B_, float); a, _, _ = proj(q, A); b, _, _ = proj(q, A + (B_ - A) * k); d = b - a; L = float(np.hypot(*d)) + 1e-6; n = np.array([-d[1], d[0]]) / L * 24
    def fn(c):
        for w, cr in ((22, '#1A1420'), (11, cor)): c.drawLine(*map(float, a), *map(float, b), S(w, cr)); [c.drawLine(*map(float, e - n), *map(float, e + n), S(w, cr)) for e in (a, b)]
        m = (a + b) / 2; w_ = skia.Font(fonte(), t).measureText(txt); kk = salta(q - q0 - 5, .8, .4, .5); X = float(np.clip(m[0] + lado * (w_ / 2 + 46), w_ / 2 + 30, 1050 - w_ / 2))
        if kk > .02: c.save(); c.translate(X, float(np.clip(m[1], 160, 1180))); c.scale(kk, kk); letra(c, txt, 0, 0, t, cor); c.restore()
    Q.pinta(fn, alfa=al)
def numero(Q, q, P, q0, txt, t=108, cor='#FFD23E', q1=99999):
    if not q0 <= q < q1: return
    p, z, f = proj(q, P)
    if z < .4: return
    k = salta(q - q0, .8, .38, .6); Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.scale(k, k), letra(c, str(txt), 0, 0, t, cor), c.restore()))
def escrito(Q, q, P, txt, tam, cor='#4A2A1C', rot=0., frente=.25): parede(Q, q, P, 1., lambda c: (c.save(), c.scale(.001, .001), letra(c, txt, 0, 0, tam * 1000, cor, esp=0), c.restore()), (-1.3, 1.3, -.4, .4), dirx=(math.cos(rot), math.sin(rot), 0), vol=False, frente=frente)
cheio = F

from elenco import AZM
EL['us1'] = D(EL['sold'], roupa=AZM, chapeu='capazul'); EL['us2'] = D(EL['sold2'], roupa=AZM, chapeu='capazul')

# ---------------------------------------------------------------- added with the Loch Ness story
import objetos as OB
def letra_m(c, txt, x, y, t, cor='#FFFFFF', **k):
    """text at metre / head scale (tiny font sizes space the letters badly)"""
    c.save(); c.translate(x, y); c.scale(.001, .001); letra(c, txt, 0, 0, t * 1000, cor, **k); c.restore()
ROX = ('#B48AE0', '#8250B8', '#643A94', '#3C1E60')
EL['cient'] = D(EL['vinc'], roupa=colete(LAR)); EL['cient2'] = D(EL['ruiva'], roupa=colete(AMA)); EL['diretor'] = D(EL['riso1'], chapeu='panama')
def eixo_x(rot):
    """world direction of the local x axis of a piece turned by (rx, ry, rz)"""
    _, b, c = rot; return np.array([math.cos(b) * math.cos(c), math.cos(b) * math.sin(c), -math.sin(b)])
def feixe2d(Q, q, P, dirv, comp=6., r=1.4, alfa=.42, cor='#DCFFF4', r0=.07):
    """visible light beam from a lamp (drawn over the murk)"""
    P = np.array(P, float); d = np.array(dirv, float); a, z0, f = proj(q, P); L = comp; b, z1, _ = proj(q, P + d * L)
    while z1 < .8 and L > .5: L *= .7; b, z1, _ = proj(q, P + d * L)
    if z0 < .3: return
    v = b - a; n = np.array([-v[1], v[0]]) / (np.hypot(*v) + 1e-6); w0, w1 = f / z0 * r0, f / z1 * r * L / comp; pt = lambda e, k: tuple(map(float, e + n * k)); q_ = pol([pt(a, -w0), pt(b, -w1), pt(b + v * .02, 0), pt(b, w1), pt(a, w0)]); Q.pinta(lambda c: (c.drawPath(q_, F(cor, 1, gl(tuple(map(float, a)), tuple(map(float, b)), [(cor, alfa), (cor, alfa * .45), (cor, 0.)], [0, .45, 1]))), c.drawPath(el(float(a[0]), float(a[1]), w0 * 5, w0 * 5), F('#FFFFFF', 1, gr(tuple(map(float, a)), float(w0 * 5), [('#FFFFFF', .9), (cor, .35), (cor, 0.)], None)))))
def neve(Q, q, box, n=70, seed=1, cor='#D6F2EC', t=.011, cai=.006, k=None):
    """specks drifting in deep water: box = x0,x1,y0,y1,z0,z1"""
    r = random.Random(seed); L = []; h = box[5] - box[4]; tq = q if k is None else k
    for j in range(n):
        x, y, z = r.uniform(*box[:2]), r.uniform(*box[2:4]), box[4] + (r.uniform(0, h) - tq * cai * r.uniform(.5, 1.4)) % h; p, zz_, f = proj(q, (x + .12 * math.sin(tq * .03 + j), y, z))
        if zz_ > .5 and -20 < p[0] < 1100 and -20 < p[1] < 1940: L.append((p, min(9., f / zz_ * t * r.uniform(.5, 1.5)), r.uniform(.25, .75) * min(1, zz_ / 1.5) * min(1, 9 / zz_)))
    Q.pinta(lambda c: [c.drawPath(el(float(p[0]), float(p[1]), k, k), F(cor, a)) for p, k, a in L])
def bolhas(Q, q, P, q0, q1, n=26, seed=0, esp=.8, sobe=2.2, vida=34, t=.07):
    """air bubbles rising from P between q0 and q1"""
    r = random.Random(seed); L = []
    for j in range(n):
        a = q0 + (q1 - q0) * j / n; u = (q - a) / vida; x = r.uniform(-esp, esp); k = r.uniform(.4, 1.2)
        if 0 <= u < 1: w = np.array(P(a) if callable(P) else P, float) + [x + .08 * math.sin(q * .3 + j), r.uniform(-.2, .2), sobe * u]; p, z, f = proj(q, w); L.append((p, f / z * t * k * min(1, u * 5), 1 - u ** 4)) if z > .4 else None
    Q.pinta(lambda c: [(c.drawPath(el(float(p[0]), float(p[1]), k, k), F('#E6FAFF', .45 * a)), c.drawPath(el(float(p[0]), float(p[1]), k, k), S(max(2., k * .20), '#F4FEFF', .95 * a)), c.drawPath(el(float(p[0]) - k * .35, float(p[1]) - k * .35, k * .22, k * .16), F('#FFFFFF', a))) for p, k, a in L])
TRUTA = ('#F2A24A', '#FFD79A', '#C4662A'); PRATA = ('#8FB6CC', '#DDF0F6', '#5A7E9A'); ROSAP = ('#F07A8A', '#FFC4C4', '#B84A62')
def peixe(c, t, cor=TRUTA, olho_='anel', g=(0, 0), pu=.030, boca_='o', nada=1., sobr_=None):
    """cartoon fish facing +x, about 2 units long, centre at the origin"""
    W = E * 1.05; r = math.sin(t * 9 * nada); q = cur([(-.62, -.03), (-.98, -.38 + .08 * r), (-.88, .02 + .06 * r), (-1.0, .36 + .08 * r), (-.62, .08)], True, .6); c.drawPath(q, F(cor[2])); c.drawPath(q, S(W)); q = cur([(-.20, -.36), (.02, -.68), (.30, -.58), (.30, -.34)], True, .6); c.drawPath(q, F(cor[2])); c.drawPath(q, S(W)); b = cur([(.92, .02), (.70, -.30), (.20, -.45), (-.35, -.30), (-.70, 0), (-.35, .30), (.20, .45), (.70, .30)], True, .8); c.drawPath(b, F(cor[0], 1, gl((0, -.45), (0, .45), [cor[2], cor[0], cor[1]], [0, .45, 1]))); c.save(); c.clipPath(b, doAntiAlias=True); [c.drawPath(el(x, y, .045, .045), F(cor[2], .8)) for x, y in ((-.1, -.2), (.1, -.25), (-.3, -.12), (-.02, -.05), (-.45, .02), (-.22, .08))]; c.drawPath(cur([(.30, -.42), (.20, 0), (.30, .42)]), S(.030, cor[2])); c.restore(); c.drawPath(b, S(W)); q = cur([(.08, .10), (-.22, .20 + .10 * r), (-.16, .36 + .08 * r), (.10, .24)], True, .7); c.drawPath(q, F(cor[2])); c.drawPath(q, S(W * .8))
    for x, k in ((.66, .9), (.44, 1.08)): c.save(); c.translate(x, -.13); c.scale(k * 1.35, k * 1.35); olho(c, olho_, 0, 0, 1, g, 0, 1., pu); c.restore()
    if sobr_ is not None: [sobr(c, x, -.36 + sobr_[0], s, sobr_[1]) for x, s in ((.44, -1), (.66, 1))]
    c.save(); c.translate(.72, .14); c.scale(.9, .9); boca(c, boca_, 0, 0); c.restore()
def nada(Q, q, P, U, lado=1, ang=0., t=None, **k): return sprite(Q, q, P, U, lambda c: (c.save(), c.scale(lado, 1), c.rotate(ang), peixe(c, q / 30. if t is None else t, **k), c.restore()), (-1.3, 1.3, -.9, .9), sombra=0)
def mao_de(s, lado='D'): return float(s.J[lado][0]), float(s.J[lado][1])
def tem_caneca(lado='E', k=1.35): return lambda c, s, q: OB.caneca(c, mao_de(s, lado)[0], mao_de(s, lado)[1] - .06, k, 4 * math.sin(q * .1), 1.)
def megafone(liga=lambda q: True, grito=lambda q: False):
    """director's megaphone in the right hand, mouth to +x"""
    def f(c, s, q):
        if not liga(q): return
        x, y = mao_de(s); a = np.array([.10 + (s.L_vira if hasattr(s, 'L_vira') else 0), .16]); b = np.array([x + .30, y - .06]); u = (b - a) / (np.hypot(*(b - a)) + 1e-6); n = np.array([-u[1], u[0]]); b = a + u * .98; P = [tuple(a + n * .07), tuple(b + n * .33), tuple(b - n * .33), tuple(a - n * .07)]; g = pol(P); c.drawPath(g, F('#F4F0E6', 1, gl(tuple(b - n * .33), tuple(b + n * .33), ['#FFFFFF', '#EDE6DA', '#B9AEB4'], None))); c.save(); c.clipPath(g, doAntiAlias=True); m = a + u * .62; c.drawLine(*map(float, m - n * .4), *map(float, m + n * .4), S(.16, '#E8432E')); c.restore(); c.drawPath(g, S(E)); c.save(); c.translate(float(b[0]), float(b[1])); c.rotate(math.degrees(math.atan2(u[1], u[0]))); c.drawPath(el(0, 0, .12, .34), F('#5A4650')); c.drawPath(el(0, 0, .12, .34), S(E))
        if grito(q): [c.drawLine(.26 + .05 * math.sin(q), y_ * .5, .58 + .08 * math.sin(q * 1.7), y_ * 1.15, S(.075, '#FFD23E')) for y_ in (-.5, 0, .5)]
        c.restore()
    return f
def claquete(txt='SCENE 1', fecha=lambda q: 0., lado='D'):
    """film clapper held up; fecha(q) = 0 open .. 1 shut"""
    def f(c, s, q):
        x, y = mao_de(s, lado); c.save(); c.translate(x, y - .30); c.rotate(-4); g = ret(-.52, -.30, .52, .42, .03); c.drawPath(g, F('#2E2C38')); c.drawPath(g, S(E)); letra_m(c, txt, 0, .02, .20, '#FFFFFF', esp=0); letra_m(c, 'NESSIE', 0, .26, .17, '#FFD23E', esp=0); [c.drawLine(-.46, yy, .46, yy, S(.014, '#FFFFFF')) for yy in (-.12, .14)]
        for ang in (0, -26 * (1 - fecha(q))):
            c.save(); c.translate(-.52, -.31); c.rotate(ang); g = ret(0, -.15 if ang or fecha(q) else -.13, 1.04, -.01, .02); c.drawPath(g, F('#F4F0E6')); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawPath(pol([(i * .26, 0), (i * .26 + .13, 0), (i * .26 + .23, -.16), (i * .26 + .10, -.16)]), F('#2E2C38')) for i in range(-1, 5)]; c.restore(); c.drawPath(g, S(E * .9)); c.restore()
        c.restore()
    return f
def maquina(q_flash=()):
    """press camera held in both hands, with flash bulb"""
    def f(c, s, q):
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2 + [0, -.14]; c.save(); c.translate(float(m[0]), float(m[1])); g = ret(-.24, -.17, .24, .17, .04); c.drawPath(g, F('#4A4656', 1, gl((0, -.2), (0, .2), ['#7A7488', '#3A3644'], None))); c.drawPath(g, S(E)); c.drawPath(el(0, .01, .12, .12), F('#8EC4E8')); c.drawPath(el(0, .01, .12, .12), S(.04)); c.drawLine(.20, -.17, .20, -.34, S(.05)); c.drawPath(el(.20, -.42, .13, .13), F('#FFF6C8')); c.drawPath(el(.20, -.42, .13, .13), S(.03)); c.restore(); s.flash = (float(m[0]) + .20, float(m[1]) - .42)
    return f
def clarao(Q, q, P, quadros, tam=330):
    """camera flash star at a world point on the given frames"""
    for i, a in enumerate(quadros):
        t = q - a
        if 0 <= t < 6: p, z, f = proj(q, P); Q.estrela(float(p[0]), float(p[1]), tam * (1 - t / 6.), '#FFFBE8', 1., i * 25, 6, .05)
def pincel(cor='#3E9A6A', lado='D'):
    def f(c, s, q): x, y = mao_de(s, lado); c.save(); c.translate(x, y); c.rotate(38 + 10 * math.sin(q * .35)); c.drawLine(0, .10, 0, -.42, S(.085)); c.drawLine(0, .10, 0, -.42, S(.045, '#D8A060')); g = pol([(-.10, -.40), (.10, -.40), (.085, -.66), (-.085, -.66)]); c.drawPath(g, F(cor)); c.drawPath(g, S(.028)); c.restore()
    return f
def martelo_m(lado='D'): return lambda c, s, q: OB.martelo(c, mao_de(s, lado)[0], mao_de(s, lado)[1] - .16, .85, 62)
def prancheta(lado='E'):
    def f(c, s, q): x, y = mao_de(s, lado); c.save(); c.translate(x + .06, y - .10); c.rotate(-8); g = ret(-.22, -.28, .22, .28, .03); c.drawPath(g, F('#B9834A')); c.drawPath(g, S(.032)); c.drawPath(ret(-.17, -.20, .17, .24, .01), F('#FFFDF4')); [c.drawLine(-.12, v, .12 - .05 * (i % 2), v, S(.018, '#8A8496')) for i, v in enumerate((-.12, -.04, .04, .12))]; c.drawPath(ret(-.08, -.32, .08, -.22, .02), F('#98A2B0')); c.restore()
    return f
def circulo(Q, q, P, r, q0, q1, cor='#FF3B2E', esp=17):
    """hand-drawn ring that draws itself round a world point"""
    if not q0 <= q < q1: return
    p, z, f = proj(q, P); R_ = f / z * r; k = min(1, (q - q0) / 8.); al = min(1, (q1 - q) / 5); A = np.linspace(-1.9, -1.9 + 6.9 * k, max(4, int(46 * k))); g = cur([(float(p[0]) + math.cos(a) * R_ * (1 + .035 * i / 46), float(p[1]) + math.sin(a) * R_ * .92 * (1 - .03 * i / 46)) for i, a in enumerate(A)]); Q.pinta(lambda c: (c.drawPath(g, S(esp + 12, '#1A1420')), c.drawPath(g, S(esp, cor))), alfa=al)
def seta(Q, q, P, q0, q1, tam=.9, ang=0., cor='#6CE07A', bate=.12):
    """fat arrow (points up when ang = 0) at a world point, bobbing"""
    if not q0 <= q < q1: return
    p, z, f = proj(q, np.array(P, float) + [0, 0, bate * math.sin(q * .45)]); k = f / z * tam * salta(q - q0, .9, .4, .6) * min(1, (q1 - q) / 5); g = pol([(-.17, .5), (.17, .5), (.17, -.05), (.40, -.05), (0, -.55), (-.40, -.05), (-.17, -.05)])
    if k > 2: Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(ang), c.scale(k, k), c.drawPath(g, S(.17, '#1A1420')), c.drawPath(g, F(cor, 1, gl((-.4, 0), (.4, 0), ['#B8F8B0', cor, '#3EA850'], None))), c.restore()))
def pelicula(Q, q, q0, q1):
    """strips of film with sprocket holes on both sides of the screen; they slide out at the end"""
    if not q0 <= q < q1: return
    s_ = max(0, (q - (q1 - 9)) / 9.) ** 2 * 150; dy = (q * 26) % 120
    def f(c):
        for x0, sg in ((0 - s_, 1), (1080 - 92 + s_, -1)): c.drawRect(skia.Rect.MakeLTRB(x0, 0, x0 + 92, 1920), F('#15121C')); [c.drawPath(ret(x0 + 22, y + dy - 120, x0 + 70, y + dy - 52, 12), F('#F4EAD2')) for y in range(0, 2100, 120)]
    Q.pinta(f)
