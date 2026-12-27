# dx_chai2d.py : cast of the night station (signal man with muffler, tea man, station master, train driver, passengers), tea glass, kettle, railway lantern, fog over people
from caneta2d import *
from livro2d import halo, pinta_luz
from aviao2d import balao, zzz, dorme2d, tique
from elevador2d import faiscas, grito_t
from dedo2d import AtorJ
from cidade2d import lenco_h
from escada2d import coracao, cintila
from hotel2d import junta
from dx_chai_medidas import *
import lente
PT, PT2 = '#2A2228', '#181218'
KAQ = ('#E8CC94', '#C8A468', '#A07E46', '#6A4E26')
def swetar(c, w, h, t, k):
    """khaki shirt with a hand-knitted orange vest: V neck, two cream zigzags"""
    simples(c, w, h, t, k, KAQ, botoes='#8A5A24', bolso=False); a, b = w; x = t * .6; e = '#8A2E12'
    q = pol([(-b * 1.2, -.3), (-a * .60, -.3), (x, .30 * h), (a * .60, -.3), (b * 1.2, -.3), (b * 1.2, h * 1.2), (-b * 1.2, h * 1.2)]) if not k else ret(-b * 1.2, -.3, b * 1.2, h * 1.2)
    c.drawPath(q, F('#F0702E', 1, gl((-b, 0), (b, 0), ['#FFA062', '#F0702E', '#D0521A', '#96340C'], [0, .28, .64, 1]))); c.drawPath(q, S(.030, e))
    for y0, cr in ((.52, '#FFF0CC'), (.66, '#2E8C84')): c.drawPath(pol([(u, (y0 + (.045 if i % 2 else -.045)) * h) for i, u in enumerate(np.linspace(-b * 1.15, b * 1.15, 13))], False), S(.036, cr))
    c.drawLine(-b * 1.2, .90 * h, b * 1.2, .90 * h, S(.05, '#D0521A')); [c.drawLine(u, .86 * h, u, .96 * h, S(.010, e)) for u in np.arange(-b, b, .045)]
def kurta(cor, colete=None):
    def f(c, w, h, t, k):
        a, b = w; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.3), F(cor[1], 1, gl((-b, 0), (b, 0), list(cor), [0, .26, .64, 1]))); x = t * .6
        if not k: q = ret(x - .045, -.02, x + .045, .42 * h, .01); c.drawPath(q, F(cor[0])); c.drawPath(q, S(.012, cor[3])); [botao(c, x, y * h, .015, '#FFF2D0') for y in (.10, .22, .34)]
        [c.drawPath(cur([(u * b, .55 * h), (u * b * 1.05, .8 * h), (u * b * 1.1, 1.05 * h)]), S(.013, cor[3], .7)) for u in (-.6, .1, .55)]
        if colete:
            for s in (-1, 1): q = pol([(s * b * 1.3, -.3), (x + s * .12, -.3), (x + s * .16, .20 * h), (x + s * .12, .74 * h), (s * b * 1.3, .78 * h)]) if not k else ret(-b * 1.3, -.3, b * 1.3, .77 * h); c.drawPath(q, F(colete[1], 1, gl((-b, 0), (b, 0), list(colete), None))); c.drawPath(q, S(.020))
    return f
def avental_c(c, w, h, t, k):
    kurta(('#FFF8E8', '#F2E4C8', '#D8C4A0', '#A08A64'))(c, w, h, t, k); a, b = w; x = t * .6
    if k: c.drawLine(-b * 1.2, .56 * h, b * 1.2, .56 * h, S(.05, '#1E6E66')); return
    q = pol([(x - .17, .16 * h), (x + .17, .16 * h), (b * .92, .52 * h), (b * .96, 1.2 * h), (-b * .96, 1.2 * h), (-b * .92, .52 * h)]); c.drawPath(q, F('#2E9A8E', 1, gl((-b, 0), (b, 0), ['#5AC8B8', '#2E9A8E', '#1A6A62'], None))); c.drawPath(q, S(.020)); [c.drawLine(x + s * .15, .17 * h, x + s * .13, -.08, S(.034, '#1E6E66')) for s in (-1, 1)]; g = ret(x - .12, .60 * h, x + .12, .78 * h, .02); c.drawPath(g, S(.018, '#1A5A54'))
def branca_s(c, w, h, t, k):
    simples(c, w, h, t, k, ('#FFFFFF', '#F2F2F8', '#D4D6E6', '#8E92B0'), cinto='#2A2A40', botoes='#E8B83A'); x = t * .6
    if not k: g = pol([(x - .035, .0), (x + .035, .0), (x + .055, .40 * h), (x, .50 * h), (x - .055, .40 * h)]); c.drawPath(g, F('#C8303A')); c.drawPath(g, S(.014)); [c.drawLine(s * w[0] * .95, .02, s * w[0] * .55, -.02, S(.07, '#2A2A50')) for s in (-1, 1)]
B.HAT.update(cap_k=lambda c, p: plana(c, p, ('#B08848', '#E4C488', '#765626')), cap_b=lambda c, p: plana(c, p, ('#2E3E78', '#5A72B8', '#1A2450'))); B.HAT['quepe_s'] = B.HAT['quepe']; B.YH.update(cap_k=-.385, cap_b=-.385, quepe_s=-.395)
_c = lambda c1: [B._hex(np.clip(np.array([int(c1[i:i + 2], 16) / 255 for i in (1, 3, 5)]) * k + a, 0, 1)) for k, a in ((.75, .25), (1., 0.), (.78, 0.), (.48, 0.))]
EL['chacha'] = D(EL['vinc'], roupa=swetar, chapeu='cap_k', cab=PT, cab2=PT2, w=(.26, .335), h=.98, perna=.115, bigode=(PT, 1.38, 'guidao'), manga='#D0AC70', calca='#8A6C40', topo=None)
EL['chaiw'] = D(EL['vinc'], roupa=avental_c, chapeu=None, cab='#8E8892', cab2='#5E5864', w=(.31, .42), h=.98, perna=.14, bigode=('#7E7882', 1.25, 'morsa'), manga='#F2E4C8', calca='#C8B48E')
EL['smast'] = D(EL['func'], roupa=branca_s, chapeu='quepe_s', cab=PT, cab2=PT2, w=(.33, .46), h=.94, perna=.14, bigode=(PT, 1.05, 'escova'), manga='#F2F2F8', calca='#E0E2EE')
EL['motor'] = D(EL['mec'], chapeu='cap_b', cab=PT, cab2=PT2, w=(.31, .41), h=.95, perna=.13, bigode=(PT, 1.2, 'morsa'))
_v = lambda cor: (lambda *a: vestido(*a, cor=tuple(cor)))
EL['pk1'] = D(EL['pas0'], roupa=kurta(_c('#4E9A5A'), _c('#5A3A2E')[:3]), cab=PT, cab2=PT2, bigode=(PT, 1.1, 'escova'), w=(.27, .37), h=1.12)
EL['pk2'] = D(EL['pas0'], roupa=kurta(_c('#7AB0E0')), cab='#A8A2AA', cab2='#7E7882', bigode=('#A8A2AA', 1.2, 'morsa'), w=(.27, .37), h=1.12, topo=EL['pas0'].topo)
EL['pk3'] = D(EL['pas1'], roupa=kurta(_c('#E8B848'), _c('#8A3A5A')[:3]), cab=PT, cab2=PT2)
YLEN = B.YH[EL['esposa'].chapeu]
B.HAT.update(dup1=lenco_h(('#E84A8A', '#FF9AC0', '#A82A5E'), '#FFE08A'), dup2=lenco_h(('#3EB0A0', '#8AE0D0', '#1E7A6E'), '#FFF2C8')); B.YH.update(dup1=YLEN, dup2=YLEN)
EL['mu1'] = D(EL['esposa'], chapeu='dup1', roupa=_v(_c('#8A4AC8')), cab=PT, cab2=PT2); EL['mu2'] = D(EL['esposa'], chapeu='dup2', roupa=_v(_c('#F08A3A')), cab=PT, cab2=PT2)
EL['mu3'] = D(EL['vf0'], cab=PT, cab2=PT2, roupa=_v(_c('#E84A5A'))); EL['rap'] = D(EL['vm0'], cab=PT, cab2=PT2); EL['rap2'] = D(EL['vm2'], cab=PT, cab2=PT2); EL['mino'] = D(EL['mini1'], cab=PT, cab2=PT2)
def cachecol(cor=('#2E9A9A', '#7ADCD0', '#1A5E66'), risca='#FFF0CC'):
    """striped muffler round the neck, its end flies when he runs (use as meio=)"""
    def f(c, s, q):
        n = np.array(s.N if hasattr(s, 'N') else (0, .47), float) - np.array(s.Hc, float); x, y = float(n[0]), float(n[1]); i = int(np.clip(q - s.q0, 0, s.n - 1)); v = float(np.clip(s.vel[i] / 3., 0, 1)); d = -1 if (s.p.vira or 0) > 0 else 1; sw = .06 * math.sin(q * .5)
        L = [(x + d * .12, y - .02), (x + d * (.20 + .22 * v), y + .24 - .16 * v + sw * v), (x + d * (.20 + .55 * v), y + .56 - .46 * v + sw * 1.5), (x + d * (.17 + .78 * v), y + .74 - .60 * v - sw)]
        for w_, cr in ((.215, TR), (.165, cor[0])): traco(c, L, [w_ * .85, w_, w_, w_ * 1.05], cr, 1, 24)
        P = [np.array(L[-1]) + (np.array(L[-1]) - np.array(L[-2])) * a for a in (-.55, -.25)]; u = np.array(L[-1]) - np.array(L[-2]); u = u / (np.hypot(*u) + 1e-6); m = np.array([-u[1], u[0]]) * .072; [c.drawLine(*map(float, p - m), *map(float, p + m), S(.040, risca)) for p in P]
        g = cur([(x - .30, y - .10), (x, y - .04), (x + .30, y - .10), (x + .33, y + .05), (x, y + .14), (x - .33, y + .05)], True, .8); c.drawPath(g, F(cor[0], 1, gl((x - .3, y), (x + .3, y), [cor[1], cor[0], cor[2]], None))); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawLine(x + a, y - .2, x + a * 1.1 + .02, y + .2, S(.045, risca)) for a in (-.24, -.08, .08, .24)]; c.restore(); c.drawPath(g, S(E * .9))
    return f
def gamcha(c, s, q):
    """checked towel over the shoulder of the tea man (use as meio=)"""
    if s.p.costasc: return
    n = np.array(s.N, float) - np.array(s.Hc, float); x, y = float(n[0]) + .20, float(n[1]); g = pol([(x - .10, y - .06), (x + .10, y - .03), (x + .13, y + .52), (x - .06, y + .54)]); c.drawPath(g, F('#E8483E')); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawLine(x - .3, y + v, x + .3, y + v + .02, S(.028, '#FFF2DC')) for v in np.arange(0, .6, .11)]; [c.drawLine(x + u, y - .2, x + u + .03, y + .7, S(.022, '#FFF2DC')) for u in (-.06, .03, .11)]; c.restore(); c.drawPath(g, S(E * .8))
# ---------------------------------------------------------------- things in the hand
def copo_c(c, x, y, k=1., cheio=1., ang=0., fumo=None, frio_=False):
    """little ribbed tea glass, 1 = about .30 heads high; origin = middle"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); g = pol([(-.125, -.19), (.125, -.19), (.095, .19), (-.095, .19)]); c.drawPath(g, F('#E8F4FF', .55)); c.save(); c.clipPath(g, doAntiAlias=True)
    if cheio > 0: c.drawRect(skia.Rect.MakeLTRB(-.2, .19 - .33 * cheio, .2, .2), F('#C8742E' if not frio_ else '#A87A5A', 1, gl((-.12, 0), (.12, 0), ['#F0A050', '#C8742E', '#8A4414'] if not frio_ else ['#C89A7A', '#A0704E', '#6E4A34'], None))); c.drawLine(-.2, .19 - .33 * cheio, .2, .19 - .33 * cheio, S(.030, '#FFD8A0'))
    [c.drawLine(u, -.19, u * .76, .19, S(.012, '#FFFFFF', .7)) for u in (-.06, 0., .06)]; c.restore(); c.drawPath(g, S(.040)); c.drawLine(-.085, -.12, -.068, .11, S(.022, '#FFFFFF', .9)); c.restore()
    if fumo is not None:
        for j in (-1, 0, 1): u = np.linspace(0, 1, 9); P = [(x + (j * .09 + .055 * math.sin(a * 7 + fumo * .16 + j * 2)) * k, y - (.27 + .62 * a) * k) for a in u]; traco(c, P, [float(np.interp(a, [0, .35, .7, 1], [.012, .05 * k, .045 * k, .006])) for a in u], '#FFFFFF', .62, 22)
def tem_copo(lado='D', cheio=1., quando=lambda q: True, quente=True, k=1.25, dy=-.10, ang=lambda q: 0., frio_=False):
    ch = cheio if callable(cheio) else (lambda q: cheio)
    def f(c, s, q):
        if quando(q): x, y = mao_de(s, lado); copo_c(c, x, y + dy, k, ch(q), ang(q), q if quente else None, frio_); h = el(x + .02, y + .02, .085, .070); c.drawPath(h, F('#FBF4F2')); c.drawPath(h, S(.026))
    return f
def no_mundo(Q, q, P, tam, fn, ang=0.):
    """draw fn(c) (head units) at a world point; tam = metres per unit"""
    p, z, f = proj(q, P)
    if z > .3: k = f / z * tam; Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(ang), c.scale(k, k), fn(c), c.restore()))
def chaleira_d(lado='D', ang=lambda q: 0., k=1.15):
    """steel kettle held by its handle; s.bico = screen point of the spout"""
    def f(c, s, q):
        x, y = mao_de(s, lado); a = ang(q); c.save(); c.translate(x, y); c.rotate(a); c.scale(k, k); c.drawPath(cur([(-.20, .16), (-.17, .0), (0, -.04), (.17, .0), (.20, .16)]), S(.075)); c.drawPath(cur([(-.20, .16), (-.17, .0), (0, -.04), (.17, .0), (.20, .16)]), S(.038, '#8A4A2A'))
        g = cur([(-.26, .42), (-.40, .32), (-.46, .18)]); c.drawPath(g, S(.135)); c.drawPath(g, S(.085, '#C8D2E0')); q_ = cur([(-.16, .16), (-.29, .34), (-.27, .56), (0, .60), (.27, .56), (.29, .34), (.16, .16)], True, .8); c.drawPath(q_, F('#C8D2E0', 1, gl((-.28, 0), (.28, 0), ['#F8FCFF', '#C0CCDA', '#76849A'], None))); c.drawPath(q_, S(E)); l_ = ret(-.15, .10, .15, .17, .03); c.drawPath(l_, F('#A8B4C6')); c.drawPath(l_, S(.028)); c.drawPath(el(0, .07, .04, .04), F('#3A3644')); c.drawPath(cur([(-.17, .28), (-.19, .42)]), S(.035, '#FFFFFF', .8)); c.restore()
        r = math.radians(a); v = np.array([-.47 * k, .17 * k]); s.bico = s.m.p0 + s.m.M @ (s.Hc + np.array([x + v[0] * math.cos(r) - v[1] * math.sin(r), y + v[0] * math.sin(r) + v[1] * math.cos(r)])); h = el(x, y, .085, .075); c.drawPath(h, F('#FBF4F2')); c.drawPath(h, S(.026))
    return f
def lanterna(lado='D', cor=('#FFE9A8', '#FFB84A'), k=1.15, quando=lambda q: True, brilho=1., bal=1.):
    """railway hand lamp: green tin, round glass, wire handle; hangs from the hand and swings. s.lum = screen point of its light"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); a = bal * (7 * math.sin(q * .21) + 3 * math.sin(q * .37)); c.save(); c.translate(x, y); c.rotate(a); c.scale(k, k); R_ = 1.25 + .05 * math.sin(q * .8); c.drawPath(el(0, .42, R_, R_), F(cor[1], 1, gr((0, .42), R_, [(cor[0], .62 * brilho), (cor[1], .22 * brilho), (cor[1], 0.)], None))); h = cur([(-.15, .20), (-.12, .02), (0, -.03), (.12, .02), (.15, .20)]); c.drawPath(h, S(.050)); c.drawPath(h, S(.022, '#B8C2D0'))
        g = ret(-.19, .22, .19, .64, .05); c.drawPath(g, F('#2E7A6E', 1, gl((-.19, 0), (.19, 0), ['#5AB8A6', '#2E7A6E', '#174A44'], None))); c.drawPath(g, S(E)); t = pol([(-.13, .22), (.13, .22), (.08, .11), (-.08, .11)]); c.drawPath(t, F('#2E7A6E')); c.drawPath(t, S(E * .8)); b_ = ret(-.21, .60, .21, .68, .02); c.drawPath(b_, F('#174A44')); c.drawPath(b_, S(E * .7)); o = el(0, .42, .135, .135); c.drawPath(o, F(cor[1], 1, gr((0, .42), .15, ['#FFFFFF', cor[0], cor[1]], None))); c.drawPath(o, S(.036)); c.restore(); s.lum = s.m.p0 + s.m.M @ (s.Hc + np.array([x - .42 * k * math.sin(math.radians(a)), y + .42 * k])); m = el(x, y + .01, .085, .070); c.drawPath(m, F('#FBF4F2')); c.drawPath(m, S(.026))
    return f
# ---------------------------------------------------------------- fog
def neblina_g(Q, cor, a, b, mx):
    """fog over the people that were just drawn (their distance lies in Q.zf)"""
    n = (Q.zf < Q.z - 1e-3); m = np.clip((Q.zf - a) / (b - a), 0, 1) * mx * n; Q.a[:] = Q.a * (1 - m[..., None]) + rgb(cor) * m[..., None]
def fiapos(Q, q, area, n=9, seed=1, cor='#C4D0EE', alfa=.20, tam=(1.2, 2.6), vx=.010, z=(.1, 1.6)):
    """slow wisps of fog: soft flat ovals that drift sideways. area = x0, x1, y0, y1"""
    r = random.Random(seed); L = []; W_ = area[1] - area[0]
    for j in range(n):
        x = area[0] + (r.uniform(0, W_) + vx * q * r.uniform(.5, 1.4)) % W_; y = r.uniform(area[2], area[3]); h = r.uniform(*z); t = r.uniform(*tam); p, zz_, f = proj(q, (x, y, h)); e = min(1, (x - area[0]) / 1.2, (area[1] - x) / 1.2)
        if zz_ > 1.: L.append((zz_, float(p[0]), float(p[1]), f / zz_ * t, max(0, e) * r.uniform(.6, 1.)))
    for zz_, x, y, k, e in sorted(L, reverse=True): Q.brilho(x, y, k, cor, alfa * e, k * .26)
def farol_g(Q, q, P, forca=1., r=.9, dirv=None, comp=9.):
    """headlamp in the fog: burning core, wide halo, soft cone"""
    p, z, f = proj(q, P)
    if z < .5 or forca <= 0: return
    k = f / z; Q.brilho(float(p[0]), float(p[1]), k * r * 3.2, '#FFE2A8', .34 * forca); Q.brilho(float(p[0]), float(p[1]), k * r * 1.2, '#FFF0CC', .60 * forca); Q.brilho(float(p[0]), float(p[1]), k * r * .42, '#FFFFFF', .95 * forca)
    if dirv is not None: feixe2d(Q, q, P, dirv, comp, 2.0, .26 * forca, '#FFF2CC', .25)
