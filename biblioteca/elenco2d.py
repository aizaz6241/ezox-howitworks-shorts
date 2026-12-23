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
