# dx_khirki2d.py : cast of the snow hotel (night watchman with a monkey cap, hotel owner), little yellow bird and its brass cage, snow that blows in, flame men, gas, breaking glass, shovel, heads in beds
from dx_chai2d import *
from dx_khirki_medidas import *
from cinzeiro2d import engat
from ator import CARA as CARA_K
_AtorV = Ator
class Ator(_AtorV):
    """actor whose props know the head: s._p has ang, vira, costas of this frame"""
    def desenho(s, q): m, p, H_ = super().desenho(q); s._p = p; return m, p, H_
# ---------------------------------------------------------------- clothes and hats
def bandar(cor=('#C8443A', '#F07A62', '#8A2430'), risca='#FFE6B8'):
    """knitted monkey cap: covers everything but the face, ribbed edge, two stripes, pompom"""
    def f(c, p):
        x = (p.vira or 0) * .8; o = cur([(-.49, .24), (-.55, -.08), (-.43, -.44), (0, -.60), (.43, -.44), (.55, -.08), (.49, .24), (.27, .50), (0, .57), (-.27, .50)], True, .85)
        if p.nuca: g = o
        else: i = cur([(-.345 + x * .5, .20), (-.385 + x * .5, -.02), (-.28 + x * .6, -.20), (x * .7, -.255), (.28 + x * .6, -.20), (.385 + x * .5, -.02), (.345 + x * .5, .20), (.20 + x * .7, .345), (x * .8, .385), (-.20 + x * .7, .345)], True, .85); g = skia.Path(o); g.setFillType(skia.PathFillType.kEvenOdd); g.addPath(i)
        c.drawPath(g, F(cor[0], 1, gl((-.5, -.5), (.5, .4), [cor[1], cor[0], cor[2]], None))); c.save(); c.clipPath(g, doAntiAlias=True)
        for a in np.linspace(-1.5, 1.5, 15): c.drawPath(cur([(x * .3 + .10 * math.sin(a), -.60), (x * .4 + .50 * math.sin(a), -.30), (x * .4 + .60 * math.sin(a), .30)]), S(.016, cor[2], .55))
        for y, w_ in ((-.36, .050), (-.44, .028)): c.drawPath(cur([(-.6, y + .13), (x * .4, y - .02), (.6, y + .13)]), S(w_, risca))
        c.restore()
        if not p.nuca: c.drawPath(i, S(.075, cor[2])); c.drawPath(i, S(.050, cor[1])); c.drawPath(i, S(.018, TR))
        c.drawPath(o, S(E)); b = el(x * .2, -.67, .125, .115); c.drawPath(b, F(risca, 1, gr((-.04, -.70), .16, ['#FFFFFF', risca, '#C8A070'], None))); [c.drawLine(x * .2 + .06 * math.cos(a), -.67 + .055 * math.sin(a), x * .2 + .115 * math.cos(a), -.67 + .105 * math.sin(a), S(.014, '#C8A070')) for a in np.arange(0, 6.2, .7)]; c.drawPath(b, S(E * .8))
    return f
B.HAT.update(bandar=bandar(), bandar2=bandar(('#3E7AC8', '#7AB0F0', '#22488A'), '#FFF2D8'), bandar3=bandar(('#3AA07A', '#7AD8B0', '#1E6A4E'), '#FFD86A'), bandar4=bandar(('#F0A030', '#FFD27A', '#B0681A'), '#FFFFFF')); B.YH.update(bandar=0., bandar2=0., bandar3=0., bandar4=0.)
COT = ('#D2AE74', '#B08A50', '#8A6838', '#54401E')
def capote(c, w, h, t, k):
    """long khaki overcoat: wide collar, two rows of brass buttons, belt, whistle on a cord"""
    a, b = w; x = t * .6; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.3), F(COT[1], 1, gl((-b, 0), (b, 0), list(COT), [0, .26, .64, 1])))
    if k: c.drawLine(-t * .5, .55 * h, -t * .5, h, S(.018, COT[3])); c.drawLine(-b * 1.2, .52 * h, b * 1.2, .52 * h, S(.070, '#5A3A24')); return
    c.drawLine(x + .04, .05, x + .04, h, S(.016, COT[3]))
    for s in (-1, 1): g = pol([(x + s * .02, .02), (x + s * .24, -.06), (x + s * .27, .15 * h), (x + s * .13, .27 * h)]); c.drawPath(g, F(COT[0])); c.drawPath(g, S(.018)); [botao(c, x + s * .105, y * h, .022, '#FFD86A') for y in (.36, .68, .84)]; q = ret(x + s * .24 - .07, .66 * h, x + s * .24 + .07, .72 * h, .01); c.drawPath(q, F(COT[2])); c.drawPath(q, S(.012, COT[3]))
    c.drawLine(-b * 1.2, .52 * h, b * 1.2, .53 * h, S(.095)); c.drawLine(-b * 1.2, .52 * h, b * 1.2, .53 * h, S(.066, '#6A4428')); q = ret(x - .055, .475 * h, x + .055, .565 * h, .01); c.drawPath(q, S(.030, '#FFD86A')); c.drawPath(q, S(.008))
def seth_r(c, w, h, t, k):
    """white kurta, plum velvet waistcoat with fur edge, gold chain"""
    kurta(('#FFFFFF', '#F4F0F4', '#D8D0DE', '#9A90A8'))(c, w, h, t, k); a, b = w; x = t * .6; V = ('#A83A6A', '#7E2450', '#5A1438')
    if k: g = ret(-b * 1.3, -.3, b * 1.3, .80 * h); c.drawPath(g, F(V[1], 1, gl((-b, 0), (b, 0), list(V), None))); c.drawPath(g, S(.020)); return
    for s in (-1, 1):
        g = pol([(s * b * 1.3, -.3), (x + s * .13, -.3), (x + s * .19, .25 * h), (x + s * .16, .80 * h), (s * b * 1.3, .84 * h)]); c.drawPath(g, F(V[1], 1, gl((-b, 0), (b, 0), list(V), None))); c.drawPath(g, S(.020)); L = [(x + s * .13, -.1), (x + s * .19, .25 * h), (x + s * .16, .80 * h)]; c.drawPath(cur(L), S(.085)); c.drawPath(cur(L), S(.058, '#F2E4C8'))
    c.drawPath(cur([(x - .20, .02), (x - .10, .30 * h), (x, .36 * h), (x + .10, .30 * h), (x + .20, .02)]), S(.050)); c.drawPath(cur([(x - .20, .02), (x - .10, .30 * h), (x, .36 * h), (x + .10, .30 * h), (x + .20, .02)]), S(.026, '#FFD23E')); o = el(x, .40 * h, .055, .055); c.drawPath(o, F('#FFD23E')); c.drawPath(o, S(.018))
EL['chowk'] = D(EL['vinc'], roupa=capote, chapeu='bandar', cab=PT, cab2=PT2, w=(.27, .375), h=1.08, perna=.115, bigode=(PT, .92, 'escova'), manga='#B08A50', calca='#5A4A3E', topo=None)
EL['seth'] = D(EL['vinc'], roupa=seth_r, chapeu=None, cab='#3A3238', cab2='#221C22', w=(.36, .52), h=1.0, perna=.15, bigode=('#3A3238', 1.32, 'guidao'), manga='#F4F0F4', calca='#ECE4EC', topo=None)
EL['gu1'] = D(EL['pk1'], chapeu='bandar2'); EL['gu2'] = D(EL['rap'], chapeu='bandar3'); EL['gu3'] = D(EL['pk2']); EL['mino'] = D(EL['mino'], chapeu='bandar4')
MANTAS = dict(gu1=('#7AB0F0', '#3E7AC8', '#22488A'), gu2=('#FFD27A', '#E8A23A', '#A86A1A'), gu3=('#C89AE8', '#8A5AC0', '#54307E'), mu1=('#FF9A8A', '#D8483E', '#8E2430'), mino=('#8AE0B8', '#3AA07A', '#1E6A4E'), seth=('#FFB0C8', '#D8588A', '#8A2A54'))
from aviao2d import manta
def coberto(nome, y0=.60, larg=.66, ate=.82): return manta(MANTAS[nome], ate=ate, larg=larg * (1.22 if nome == 'seth' else .86 if nome == 'mino' else 1.), y0=y0)
# ---------------------------------------------------------------- the bird
AMR = ('#FFD23E', '#FFF2B0', '#E8961E')
def chiriya(c, q, modo='canta', l=1, cor=AMR):
    """little yellow bird, about 1 unit big, feet at (0, 0), looks to +x * l. modo: canta (sings), senta, tonta (dizzy), cai (on its back), olha (on its back, one eye open), voa (flies), dorme"""
    W = .062; c.save(); c.scale(l, 1); bat = math.sin(q * 1.9) if modo == 'voa' else 0.; canto = max(0., math.sin(q * .55)) * (.6 + .4 * math.sin(q * .13)) if modo == 'canta' else 0.
    if modo in ('cai', 'olha'): c.translate(.14, -.46); c.rotate(-97); c.translate(0, .36)
    elif modo == 'tonta': c.rotate(11 * math.sin(q * .30))
    elif modo == 'canta': c.scale(1 - .03 * canto, 1 + .05 * canto)
    if modo in ('cai', 'olha'): [c.drawPath(cur([(.22, y), (.44, y + .02), (.50, y + .10)]), S(.05, '#D8702E')) for y in (-.26, -.12)]
    elif modo != 'dorme': [(c.drawLine(x, -.14, x, 0, S(.050, '#D8702E')), c.drawLine(x - .05, 0, x + .10, 0, S(.045, '#D8702E'))) for x in ((-.08, .10) if modo != 'voa' else (-.10, .02))]
    t_ = pol([(-.30, -.36), (-.74, -.30 - .05 * canto), (-.70, -.16), (-.28, -.18)]); c.drawPath(t_, F(cor[2])); c.drawPath(t_, S(W))
    if modo == 'voa': a = pol([(-.10, -.42), (-.42, -.50 - .62 * bat), (-.05, -.56 - .70 * bat), (.16, -.46)]); c.drawPath(a, F(cor[2])); c.drawPath(a, S(W))
    b = cur([(.34, -.34), (.22, -.10), (-.08, -.06), (-.34, -.22), (-.30, -.50), (-.02, -.66), (.26, -.58)], True, .9); c.drawPath(b, F(cor[0], 1, gl((0, -.66), (0, -.06), [cor[0], cor[0], cor[1]], [0, .5, 1]))); c.drawPath(b, S(W))
    hx, hy = .20 + .02 * canto, -.74 - .04 * canto; c.save(); c.translate(hx, hy); c.rotate(-16 * canto); m = canto * .13
    if canto > .15: g = pol([(.24, -.02), (.50, -.10 - m), (.27, .05)]); c.drawPath(g, F('#F07A2E')); c.drawPath(g, S(W * .8)); g = pol([(.22, .06), (.42, .10 + m), (.22, .14)]); c.drawPath(g, F('#D8602A')); c.drawPath(g, S(W * .8))
    else: g = pol([(.24, -.05), (.48, .05), (.24, .13)]); c.drawPath(g, F('#F07A2E')); c.drawPath(g, S(W * .8)); c.drawLine(.26, .045, .42, .05, S(.022, TR))
    h_ = el(0, 0, .295, .285); [c.drawPath(cur([(-.04 + .05 * i, -.26), (-.12 + .06 * i, -.40), (-.02 + .09 * i, -.47)]), S(.050, cor[2])) for i in (-1, 0, 1)]; c.drawPath(h_, F(cor[0], 1, gr((-.06, -.08), .36, [cor[1], cor[0], cor[0]], [0, .5, 1]))); c.drawPath(h_, S(W)); c.drawPath(el(.05, .11, .075, .052), F('#FF8A7A', .85))
    if modo in ('dorme', 'cai') or (modo == 'canta' and canto > .45): c.drawPath(cur([(.02, -.05), (.10, .01 if modo != 'canta' else -.09), (.18, -.05)]), S(.040, TR))
    elif modo == 'tonta': c.drawPath(el(.10, -.05, .085, .085), F('#FFFFFF')); c.drawPath(el(.10, -.05, .085, .085), S(.026)); c.save(); c.clipRect(skia.Rect.MakeLTRB(-.1, -.2, .3, -.05)); c.drawPath(el(.10, -.05, .085, .085), F(cor[2])); c.restore(); c.drawPath(el(.11, -.01, .030, .030), F(TR)); c.drawLine(.01, -.05, .19, -.05, S(.028))
    else: c.drawPath(el(.10, -.05, .088, .098), F('#FFFFFF')); c.drawPath(el(.10, -.05, .088, .098), S(.026)); c.drawPath(el(.125, -.045, .046, .056), F(TR)); c.drawPath(el(.14, -.07, .016, .016), F('#FFFFFF'))
    c.restore()
    if modo == 'voa': a = pol([(-.06, -.44), (-.30, -.42 + .66 * bat), (.10, -.40 + .74 * bat), (.24, -.42)]); c.drawPath(a, F(cor[2])); c.drawPath(a, S(W))
    else: k_ = .04 * math.sin(q * .5) * canto; a = cur([(.10, -.48), (-.16, -.50), (-.46, -.26 + k_), (-.20, -.20 + k_), (.06, -.26)], True, .8); c.drawPath(a, F(cor[2])); c.drawPath(a, S(W * .85)); [c.drawPath(cur([(-.02 - .1 * i, -.40), (-.18 - .1 * i, -.32), (-.26 - .06 * i, -.26)]), S(.026, '#B86A14')) for i in (0, 1)]
    c.restore()
def pinjra(c, q, modo='canta', l=1, ang=0., cai=0.):
    """brass dome cage, 1 unit high, hangs from (0, 0). cai = 0 bird on the perch .. 1 bird on the floor of the cage"""
    c.save(); c.rotate(ang); LA, LC_, LE = '#F2C04A', '#FFEDB0', '#9A6A1E'; w, y0, y1 = .34, .36, .92; dome = lambda u: [(u * w, y1), (u * w, y0), (u * w * .82, .22), (u * w * .40, .13), (0, .10)]
    f_ = pol([(-w, y1), (-w, y0), (-w * .82, .22), (-w * .4, .13), (0, .10), (w * .4, .13), (w * .82, .22), (w, y0), (w, y1)]); c.drawPath(f_, F('#FFF6DC', .16)); [c.drawPath(cur(dome(u), False, .8), S(.014, LE, .9)) for u in (-.62, -.2, .2, .62)]
    c.drawLine(-w, .70, w, .70, S(.040)); c.drawLine(-w, .70, w, .70, S(.022, '#B8783E')); t = max(0., min(1., cai)); c.save(); c.translate(.03 * math.sin(q * .2) - .02, .69 + .20 * t); c.rotate(0 if modo in ('cai', 'olha') else 150 * t * (1 - t) * 2); c.scale(.43, .43); chiriya(c, q, modo, l); c.restore()
    for u in (-1., -.74, .74, 1.): c.drawPath(cur(dome(u), False, .8), S(.030)); c.drawPath(cur(dome(u), False, .8), S(.015, LA))
    for u in (-.25, .25): c.drawPath(cur(dome(u), False, .8), S(.013, LA, .85))
    c.drawLine(-w * .86, .24, w * .86, .24, S(.034)); c.drawLine(-w * .86, .24, w * .86, .24, S(.018, LA))
    g = ret(-w - .04, y1 - .05, w + .04, y1 + .06, .03); c.drawPath(g, F(LA, 1, gl((-w, 0), (w, 0), [LC_, LA, LE], None))); c.drawPath(g, S(.030)); c.drawCircle(0, .045, .052, S(.050)); c.drawCircle(0, .045, .052, S(.026, LA)); c.restore()
def gaiola(Q, q, P, modo='canta', tam=.84, l=1, ang=0., cai=0., **k):
    """cage that hangs at a world point"""
    return sprite(Q, q, P, tam, lambda c: pinjra(c, q, modo, l, ang, cai), (-.7, .7, -.1, 1.15), sombra=0, **k)
def mao_pinjra(lado='D', modo=lambda q: 'canta', k=1.30, l=1, quando=lambda q: True):
    """cage held up by its ring (use as frente=)"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); c.save(); c.translate(x, y - .02); c.scale(k, k); pinjra(c, q, modo(q), l, 4 * math.sin(q * .13)); c.restore(); h = el(x, y + .01, .085, .070); c.drawPath(h, F('#FBF4F2')); c.drawPath(h, S(.026)); s.gai = s.m.p0 + s.m.M @ (s.Hc + np.array([x, y + .55 * k]))
    return f
def notas_c(Q, q, xy, q0, q1, passo=13, vida=38, k=30., lado=1, cor='#FFFFFF'):
    """music notes that rise from a SCREEN point (function or pair)"""
    for a in range(q0, q1, passo):
        t = q - a
        if not 0 <= t < vida: continue
        p = np.array(xy(a) if callable(xy) else xy, float); j = (a - q0) // passo; X = float(p[0]) + lado * (1.9 * t + 20 * math.sin(t * .22 + j)) * k / 30.; Y = float(p[1]) - 5.2 * t * k / 30.; r = k * salta(t, .7, .4, .6); al = min(1, (vida - t) / 10.)
        Q.pinta(lambda c: (c.save(), c.translate(X, Y), c.rotate(9 * math.sin(t * .2 + j)), c.scale(r, r), [(c.drawPath(el(-.45, .5, .32, .24), S(w * 2, cr)) if w else None, c.drawPath(el(-.45, .5, .32, .24), F(cr)), c.drawLine(-.16, .5, -.16, -.75, S(.16 + w * 2, cr)), c.drawLine(-.16, -.75, .46, -.52, S(.28 + w * 2, cr))) for w, cr in ((.15, TR), (0, cor))], c.restore()), alfa=al)
# ---------------------------------------------------------------- people in beds
def deitado(Q, q, P, nome, lado=1, cara='dorme', U=.60, sem=0, frio_=0., ang=78, vira=None):
    """head on a pillow, seen from the side; lado = 1 when the feet point to +x. cara = name or dict; frio_ = shivers and a red nose"""
    b = 1.2 * math.sin(q * .09 + sem) + frio_ * 1.6 * math.sin(q * 2.4 + sem); f = dict(cara) if isinstance(cara, dict) else dict(CARA_K[cara]) if cara and cara != 'dorme' else dict(o='dorme', b=('o' if math.sin(q * .09 + sem) > .3 else 'reta'), s=(-.02, -4)); s_ = f.get('s', (0, 0)); f['s'] = tuple(s_) if len(s_) == 4 else (*s_, *s_); f.setdefault('g', (0, 0)); p = D(ang=-ang * lado + b, vira=(-.10 * -lado if vira is None else vira), sobe=0, q=q, cara=f, reb=(1, 1, 0, 1), semchapeu=None)
    def fn(c):
        cabeca(c, EL[nome], p)
        if frio_: c.save(); c.rotate(p.ang); c.drawPath(el((p.vira or 0) * 1.12, .115, .060, .046), F('#FF6A6A', .85)); c.restore()
    return sprite(Q, q, P, U, fn, (-1.2, 1.2, -1.2, 1.2), sombra=0)
def cab_cama(i, dz=.44, dy=-.24): """where the head of bed i lies"""; l = (-1, 1, 1)[i]; return (XJ[i] - l * (LC / 2 - .24), YC + dy, HC + dz), l
def nariz(s_cor='#FF6A6A'):
    """red nose and cheeks of somebody who is cold (use as frente=)"""
    def f(c, s, q):
        g = s._p
        if g.costas: return
        c.save(); c.rotate(g.ang or 0); c.drawPath(el((g.vira or 0) * 1.12, .115, .062, .048), F(s_cor, .9)); c.restore()
    return f
# ---------------------------------------------------------------- weather
def _vis(Q, p, z):
    """is a point at depth z in front of the 3D world?"""
    x, y = int(p[0] * Q.e), int(p[1] * Q.e); return 0 <= x < Q.W and 0 <= y < Q.H and (Q.z is None or Q.z[y, x] > z)
def neve_cai(Q, q, area, n=110, seed=1, z=(0., 4.6), t=(.018, .045), cai=.045, vx=-.012, alfa=.95):
    """falling snow in the world, hidden by walls. area = x0, x1, y0, y1"""
    r = random.Random(seed); L = []; h = z[1] - z[0]; W_ = area[1] - area[0]
    for j in range(n):
        v = r.uniform(.7, 1.3); x = area[0] + (r.uniform(0, W_) + vx * v * q) % W_ + .10 * math.sin(q * .05 * v + j); y = r.uniform(area[2], area[3]); zz_ = z[0] + (r.uniform(0, h) - cai * v * q) % h; p, d, f = proj(q, (x, y, zz_)); k = f / max(d, .3) * r.uniform(*t)
        if d > .55 and _vis(Q, p, d): L.append((float(p[0]), float(p[1]), min(k, 26.), alfa * min(1, 14 / d)))
    Q.pinta(lambda c: [c.drawPath(el(x, y, k, k), F('#FFFFFF', a)) for x, y, k, a in L])
def rajada(Q, q, xj, q0, q1, n=90, forca=1., seed=0, para=(0., -3.2, -.55)):
    """snow and wind that blow through an open window into the hall"""
    r = random.Random(seed); L = []
    for j in range(n):
        d = r.uniform(17, 30); f0 = q0 + r.uniform(0, d); k0 = math.floor((q - f0) / d); a = f0 + k0 * d; t = (q - a) / d; rr = random.Random(f'{seed}-{j}-{k0}'); u, v = rr.uniform(-.55, .55), rr.uniform(.08, 1.42); cx_, cz = rr.uniform(-1.3, 1.3), rr.uniform(-.3, .3)
        if a < q0 or a > q1: continue
        def pos(t): return (xj + u + (para[0] + cx_) * t + .20 * math.sin(t * 7 + j), YW + .35 + (para[1] * forca) * t ** 1.1, ZS + v + cz * t + para[2] * t * t + .12 * math.sin(t * 6 + j * 2))
        A, zA, f = proj(q, pos(t)); B_, zB, _ = proj(q, pos(max(t - .055, 0)))
        if zA < .5 or not _vis(Q, A, zA): continue
        L.append((B_, A, float(min(f / zA * rr.choice((.010, .014, .018, .026)), 22)), min(1, t * 8, (1 - t) * 4)))
    Q.pinta(lambda c: [(traco(c, [tuple(map(float, b)), tuple(map(float, (a + b) / 2)), tuple(map(float, a))], [w * .15, w * .9, w * 1.7], '#FFFFFF', .42 * al, 8), c.drawPath(el(float(a[0]), float(a[1]), w, w), F('#FFFFFF', .96 * al))) for b, a, w, al in L])
    for j in range(4):                                       # white ribbons of wind
        d = 34; k0 = math.floor((q - q0 - j * 9) / d); a = q0 + j * 9 + k0 * d; t = (q - a) / d
        if a < q0 or a > q1 or k0 < 0: continue
        rr = random.Random(f'v{seed}-{j}-{k0}'); u, v, sx = rr.uniform(-.4, .4), rr.uniform(.3, 1.2), rr.uniform(-.8, .8); P_ = []
        for i in range(12):
            s = t * 1.5 - .5 + i * .045; s = min(max(s, 0), 1.); p, z, f = proj(q, (xj + u + sx * s + .16 * math.sin(s * 9 + j), YW + .2 - 2.9 * forca * s, ZS + v - .3 * s * s + .10 * math.sin(s * 8 + j))); P_.append((float(p[0]), float(p[1]), z))
        if min(z for *_, z in P_) > .6 and np.hypot(P_[0][0] - P_[-1][0], P_[0][1] - P_[-1][1]) > 20: Q.pinta(lambda c: traco(c, [p[:2] for p in P_], [2] + [9] * 5 + [13] * 5 + [3], '#FFFFFF', .50 * min(1, t * 5, (1 - t) * 4), 40))
def bafo(Q, q, P, q0, q1, passo=34, tam=.20, dx=.0, seed=0):
    """white breath in the cold"""
    for a in range(q0, q1, passo):
        if 0 <= q - a < 30: poeira(Q, q, P(a) if callable(P) else P, tam, a, 5, vida=26, cor=('#DCE8FF', '#F2F6FF', '#FFFFFF'), vz=.35, vx=dx, seed=seed + a, alfa=.42)
# ---------------------------------------------------------------- heat that runs away
def fogo_guri(c, q, j=0, l=1):
    """a little flame man who runs"""
    a = q * .75 + j * 1.7; W = .06; [c.drawPath(cur([(.10 * s, -.06), (.10 * s + .16 * math.sin(a + s * 1.57), .10), (.10 * s + .24 * math.sin(a + s * 1.57) + .08 * l, .28 - .07 * max(0, math.cos(a + s * 1.57)))]), S(.10)) for s in (-1, 1)]; [c.drawPath(cur([(.10 * s, -.06), (.10 * s + .16 * math.sin(a + s * 1.57), .10), (.10 * s + .24 * math.sin(a + s * 1.57) + .08 * l, .28 - .07 * max(0, math.cos(a + s * 1.57)))]), S(.05, '#F05A1E')) for s in (-1, 1)]
    for s in (-1, 1): m = cur([(.30 * s, -.30), (.46 * s, -.36 - .12 * math.sin(a * 1.0 + s)), (.56 * s, -.58 - .16 * math.sin(a + s))]); c.drawPath(m, S(.10)); c.drawPath(m, S(.05, '#FF8A2A'))
    y = .07 * math.sin(q * .9 + j); g = cur([(-.32, -.14), (-.38, -.42), (-.22, -.70), (-.24 - .10 * l, -.94 + y), (-.02, -.84), (.02 - .22 * l, -1.30 - y), (.22, -.86), (.36, -.50), (.32, -.14), (0, -.02)], True, .8); c.drawPath(g, F('#FF7A1E', 1, gl((0, -1.3), (0, 0), ['#FF4A1A', '#FF8A2A', '#FFC23E'], None))); c.drawPath(g, S(W)); i = cur([(-.18, -.14), (-.20, -.36), (0, -.60), (.20, -.36), (.18, -.14), (0, -.07)], True, .8); c.drawPath(i, F('#FFE27A'))
    for s in (-1, 1): c.drawPath(el(.105 * s + .05 * l, -.40, .085, .095), F('#FFFFFF')); c.drawPath(el(.105 * s + .05 * l, -.40, .085, .095), S(.026)); c.drawPath(el(.105 * s + .085 * l, -.39, .036, .044), F(TR))
    b = cur([(-.09 + .05 * l, -.25), (.05 * l, -.20), (.10 + .05 * l, -.26)]) if j % 2 else el(.05 * l, -.22, .055, .065); c.drawPath(b, S(.034) if j % 2 else F('#8A2418'))
def foguinhos(Q, q, caminho, q0, q1, passo=17, dur=58, tam=.36):
    """flame men who jump out of the coals, run along `caminho(u)` and leave through the window"""
    L = []
    for j, a in enumerate(range(q0, q1, passo)):
        u = (q - a) / dur
        if 0 <= u < 1:
            P = np.array(caminho(u), float) + [0, 0, .10 * abs(math.sin(u * 13 + j))]; P2 = np.array(caminho(min(u + .02, 1.)), float); a_, z, f = proj(q, P); b_, _, _ = proj(q, P2); L.append((z, a_, f / z * tam * min(1., u * 7) * min(1, (1 - u) * 9), 1 if b_[0] >= a_[0] else -1, j))
    for z, p, k, l, j in sorted(L, key=lambda x: -x[0]):
        if k > 3 and _vis(Q, p - [0, k * .5], z - .35): Q.brilho(float(p[0]), float(p[1] - k * .5), k * 1.1, '#FF9A3A', .40); Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.scale(k, k), c.rotate(8 * l), fogo_guri(c, q, j, l), c.restore()))
def chamas(Q, q, P, s=1., f=1.):
    """low flames over the coals of the brazier at P (its foot)"""
    p, z, fo = proj(q, (P[0], P[1], P[2] + .52 * s)); k = fo / z * s
    if z < .4: return
    Q.brilho(float(p[0]), float(p[1]), k * .42, '#FF8A3A', .38 * f)
    def d(c):
        for j, (x, h, w) in enumerate(((-.19, .17, .10), (.17, .20, .11), (-.05, .28, .13), (.08, .16, .10))):
            t = h * (.75 + .25 * math.sin(q * .55 + j * 2.1)) * f; sx = .05 * math.sin(q * .33 + j); g = cur([(x - w / 2, .01), (x - w * .55, -t * .42), (x + sx, -t), (x + w * .5, -t * .40), (x + w / 2, .01)], True, .7); c.drawPath(g, F('#FF6A1E', .92)); c.drawPath(g, S(.016, '#8A2A18')); i = cur([(x - w * .24, .01), (x - w * .25, -t * .26), (x + sx * .5, -t * .60), (x + w * .24, -t * .24), (x + w * .24, .01)], True, .7); c.drawPath(i, F('#FFD23E'))
    Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.scale(k, k), d(c), c.restore()))
# ---------------------------------------------------------------- gas
def gas_k(Q, q, fn, n=34, seed=2, alfa=.30, cor=('#8A4AD8', '#B07AF0', '#6A2AB8')):
    """violet smoke that nobody in the picture can see. fn(j, r) -> (world point, size in metres, strength 0..1)"""
    r = random.Random(seed); L = []
    for j in range(n):
        rr = random.Random(f'{seed}/{j}'); P, t, e = fn(j, rr); p, z, f = proj(q, P)
        if z > .5 and e > .01: L.append((z, float(p[0]), float(p[1]), f / z * t, e, j))
    def d(c):
        for z, x, y, k, e, j in sorted(L, key=lambda a: -a[0]): c.drawPath(el(x, y, k * 1.25, k), F(cor[j % 3], 1, gr((x, y), k * 1.25, [(cor[j % 3], alfa * e), (cor[j % 3], alfa * .62 * e), (cor[j % 3], 0.)], [0, .5, 1])))
        for z, x, y, k, e, j in L[::3]:
            g = q * .03 + j; P_ = [(x + k * (.12 + .10 * i) * math.cos(g + i * .62), y + k * (.12 + .10 * i) * .75 * math.sin(g + i * .62)) for i in range(9)]; traco(c, P_, [2, 5, 7, 8, 8, 7, 6, 4, 2], '#E2C8FF', .55 * e, 40)
    Q.pinta(d)
# ---------------------------------------------------------------- glass and shovel
def estilhaco(Q, q, xj, q0, n=34, para=-1, seed=0):
    """window pane bursts: para = -1 into the hall (-y), 1 into the yard"""
    t = (q - q0) / 30.
    if not 0 <= t < 1.1: return
    r = random.Random(seed + q0); L = []
    if q - q0 < 5: p, z, f = proj(q, (xj, YW if para < 0 else YF, ZS + HJ * .55)); Q.estrela(float(p[0]), float(p[1]), f / z * .95 * (1 - (q - q0) / 5.), '#FFFFFF', 1., 22, 8, .06)
    for j in range(n):
        u, v = r.uniform(-.55, .55), r.uniform(.1, 1.4); s = para if r.random() < .72 else -para; P = np.array([xj + u + u * 1.7 * t + r.uniform(-.5, .5) * t, (YW - .08 if s < 0 else YF + .08) + s * r.uniform(.8, 3.6) * t, ZS + v + r.uniform(-.2, 2.4) * t - 4.9 * t * t]); kk = r.uniform(.05, .15); an = r.uniform(0, 360) + 500 * t * r.choice((-1, 1)); sh = [(-1, -.5), (.2, -1.), (1, .1), (.1, .8)] if j % 2 else [(-.8, -.6), (.9, -.3), (-.1, 1.)]
        if P[2] < .02: continue
        p, z, f = proj(q, P)
        if z > .5: L.append((float(p[0]), float(p[1]), f / z * kk, an, sh))
    Q.pinta(lambda c: [(c.save(), c.translate(x, y), c.rotate(a), c.scale(k, k), c.drawPath(pol(sh), F('#DDF2FF', .92)), c.drawPath(pol(sh), S(.17, '#3A5A8A')), c.drawLine(-.3, -.2, .25, .2, S(.13, '#FFFFFF')), c.restore()) for x, y, k, a, sh in L])
def belcha(Q, q, G, B_, larg=.36):
    """snow shovel between two world points: G = red grip, B = end of the blade"""
    G, B_ = np.array(G, float), np.array(B_, float); d = (B_ - G) / (np.linalg.norm(B_ - G) + 1e-6); a, z, f = proj(q, G); m, z2, _ = proj(q, B_ - d * .42); b, z3, _ = proj(q, B_)
    if min(z, z2, z3) < .4: return
    k = f / z2; v = b - m; L = np.hypot(*v) + 1e-6; n = np.array([-v[1], v[0]]) / L * k * larg / 2; u = (m - a) / (np.hypot(*(m - a)) + 1e-6); w = np.array([-u[1], u[0]]) * k * .09; t = lambda p: tuple(map(float, p))
    def fn(c):
        c.drawLine(*t(a), *t(m), S(k * .075)); c.drawLine(*t(a), *t(m), S(k * .046, '#C08A56')); g = pol([t(a - u * k * .02 - w), t(a - u * k * .02 + w), t(a - u * k * .14 + w), t(a - u * k * .14 - w)]); c.drawPath(g, S(k * .070)); c.drawPath(g, S(k * .042, '#E8443A')); q_ = cur([t(m - n * .8), t(m), t(m + n * .8), t(m + n + v * .5), t(b + n * .96), t(b), t(b - n * .96), t(m - n + v * .5)], True, .6); c.drawPath(q_, F('#3E8AC8', 1, gl(t(m - n), t(m + n), ['#8AC4F0', '#3E8AC8', '#22568A'], None))); c.drawPath(q_, S(k * .030)); c.drawLine(*t(m), *t(m + v * .72), S(k * .022, '#22568A')); c.drawLine(*t(b - n * .8), *t(b + n * .8), S(k * .026, '#EAF6FF'))
    Q.pinta(fn)
# ---------------------------------------------------------------- dizzy people
def tontura(Q, q, s, q0, q1, k=1.):
    """little stars that circle over a head (call after drawing the actor)"""
    if not q0 <= q < q1: return
    m, H_ = s.m, s.Hc
    for j in range(4):
        a = q * .16 + j * 1.571; p = m.p0 + m.M @ (H_ + np.array([.50 * math.cos(a), -.66 + .13 * math.sin(a)])); r = m.D * .115 * k * (1 + .3 * math.sin(a)) * min(1, (q - q0) / 6.); Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(q * 7 + j * 40), [c.drawPath(pol([(math.cos(i * .6283 - 1.5708) * r * (1.7 if i % 2 == 0 else .78), math.sin(i * .6283 - 1.5708) * r * (1.7 if i % 2 == 0 else .78)) for i in range(10)]), pt) for pt in (S(r * .55), F('#FFD23E'))], c.restore()))
def no_sar(s, dy=-.50, dx=0.): """screen point on top of the head of an actor that was just drawn"""; a = math.radians(getattr(s, '_ang', 0)); return s.m.p0 + s.m.M @ (s.Hc + np.array([dx, dy]))
def na_tela_c(Q, xy, k, fn, ang=0.): Q.pinta(lambda c: (c.save(), c.translate(float(xy[0]), float(xy[1])), c.rotate(ang), c.scale(k, k), fn(c), c.restore()))
