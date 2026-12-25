# dedo2d.py : people of the window story (tourist with a neck pillow, bald neighbour, captain), pointing finger and bare toe that touch an exact world point, frost round the hole, people seen from outside through a window, faces on glass panes
from navio2d import *
from aviao2d import _H
from hotel2d import junta
from elevador2d import grito_t, faiscas
from dedo_medidas import *
import bonecos as _B
from ator import CTX
# ---------------------------------------------------------------- cast
def _havai(c, w, h, t, k, cor=('#FFB45A', '#F5822A', '#D2621A', '#8A3A0A')):
    """loud orange shirt with white flowers, open collar"""
    simples(c, w, h, t, k, cor, bolso=False, botoes=None if k else '#FFFFFF'); r = random.Random(9)
    for i in range(13):
        X, Y = r.uniform(-w[1], w[1]), r.uniform(.04, .98) * h; c.save(); c.translate(X, Y); c.rotate(i * 47); [c.drawPath(el(.048 * math.cos(a), .048 * math.sin(a), .034, .026), F('#FFF6E4')) for a in np.arange(5) * 1.2566]; c.drawPath(el(0, 0, .020, .020), F('#FFD23E')); c.restore()
    if not k: x = t * .6; [c.drawPath(q, F(cor[0])) or c.drawPath(q, S(.016)) for q in (pol([(x, .10), (x - .17, -.05), (x - .19, .08), (x - .06, .19)]), pol([(x, .10), (x + .17, -.05), (x + .19, .08), (x + .06, .19)]))]
def _polo(cor):
    def f(c, w, h, t, k): simples(c, w, h, t, k, cor, bolso=False, botoes=None); x = t * .6; k or [c.drawPath(q, F(cor[0])) or c.drawPath(q, S(.016)) for q in (pol([(x, .08), (x - .15, -.05), (x - .16, .08), (x - .05, .16)]), pol([(x, .08), (x + .15, -.05), (x + .16, .08), (x + .05, .16)]))]
    return f
EL['tur'] = D(EL['vinc'], roupa=_havai, cab='#8A4E26', cab2='#5C3014', w=(.255, .345), h=.98, perna=.11, **_H)
EL['calvo'] = D(EL['vinc'], roupa=_polo(('#9A7AE0', '#7452C4', '#583A9C', '#321E62')), w=(.31, .42), h=.98, perna=.13, barba='#D8702E', barbat=['#F09A54', '#D8702E', '#A04A1A'], cab='#D8702E', cab2='#A04A1A', topo=-.262, cabk=.45, bigode=('#C8602A', 1.1, 'morsa'))
EL['comte'] = D(EL['capk']); EL['comte']['bigode'] = ('#E8E4EA', 1.15, 'morsa'); EL['comte']['cab'] = '#D8D2DC'; EL['comte']['cab2'] = '#A8A2B0'
for _i, (_b, _c) in enumerate((('vinc', ('#7CC0F2', '#4A98DC', '#3278B4', '#1A486E')), ('vinc', ('#FF9A9A', '#E2585A', '#B83C44', '#6E1A24')), ('vinc', ('#A6E08A', '#66B84A', '#4A9234', '#28561A')), ('vinc', ('#FFE07A', '#F0BC34', '#C8921A', '#7A560A')))): EL['pas%d' % _i] = D(EL[_b], roupa=_moletom_(_c) if 0 else _polo(_c), cab=('#2E2428', '#D8902E', '#5A3E2C', '#8A8490')[_i], cab2=('#1C1418', '#A0641A', '#38261A', '#5E5866')[_i], **_H)
for _n in ('verm', 'barba', 'riso1', 'corr', 'velho1', 'marrom', 'trab2'): EL['s_' + _n] = D(EL[_n], chapeu=None, topo=-.262, cabk=.45)   # the same people without a hat
POVO = ('pas0', 'roxa', 's_velho1', 'pas1', 'ruiva', 's_barba', 'pas2', 'senh', 'pas3', 's_verm', 's_corr', 'moderna', 's_riso1', 's_trab2', 's_marrom')
def travess(cor=('#6AB8F0', '#3A8AD4', '#2A68A6')):
    """neck pillow (use as frente=)"""
    def f(c, s, q):
        p = s.p
        if p.nuca: return
        x = (p.vira or 0) * .8; y = .40; c.save(); c.rotate((p.ang or 0) * .7); g = cur([(x - .30, y - .10), (x - .40, y + .02), (x - .36, y + .17), (x - .20, y + .24), (x - .05, y + .20), (x - .03, y + .10), (x - .10, y + .06), (x - .17, y + .03), (x, y + .07), (x + .17, y + .03), (x + .10, y + .06), (x + .03, y + .10), (x + .05, y + .20), (x + .20, y + .24), (x + .36, y + .17), (x + .40, y + .02), (x + .30, y - .10), (x, y + .02)], True, .7); c.drawPath(g, F(cor[1], 1, gl((x - .4, y - .1), (x + .4, y + .25), list(cor), None))); c.drawPath(g, S(E * .9)); [c.drawPath(cur([(x + sg * .32, y - .02), (x + sg * .33, y + .07), (x + sg * .26, y + .15)]), S(.024, '#FFFFFF', .6)) for sg in (-1, 1)]; c.restore()
    return f
# ---------------------------------------------------------------- finger and toe on an exact point
def _aponta(c, w, tip, k, cor='#FBF4F2', torto=0., verm=0.):
    """fist with a long index finger: w = wrist, tip = finger tip (local head units), k = thickness"""
    w, tip = np.array(w, float), np.array(tip, float); d = tip - w; L = float(np.hypot(*d)) + 1e-6; c.save(); c.translate(float(w[0]), float(w[1])); c.rotate(math.degrees(math.atan2(d[1], d[0]))); sg = 1 if d[0] >= 0 else -1; c.scale(1, sg); a = k * 1.05
    P = [(a * .7, -k * .36), (L * .62, -k * (.40 + torto)), (L - k * .06, 0)]; fist = ret(-k * .55, -k * .86, k * 1.18, k * .92, k * .62); pl = [(k * .1, -k * .62), (k * .62, -k * 1.02)]
    for ex, cr in ((.17 * k, TR), (0, cor)):
        g = skia.Paint(S(.74 * k + ex * 2, cr)); c.drawPath(cur(P), g); c.drawPath(fist, F(cr) if not ex else S(ex * 2, cr)); c.drawPath(fist, F(cr)); c.drawPath(cur(pl), S(.62 * k + ex * 2, cr)) if 0 else None
    for y in (.02, .34, .66): c.drawLine(k * .62, k * y, k * 1.02, k * y * 1.04, S(.11 * k, '#7A5A68', .8))
    c.drawPath(cur([(-k * .10, k * .10), (k * .32, k * .02), (k * .62, -k * .10)]), S(.60 * k + .16 * k, TR)); c.drawPath(cur([(-k * .10, k * .10), (k * .32, k * .02), (k * .62, -k * .10)]), S(.60 * k, cor))
    if verm > 0: e = el(L - k * .42, 0, k * .52, k * .42); p = F('#FF3B2E', min(.95, verm)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, float(k * .13))); c.save(); cp = skia.Path(); c.drawPath(e, p); c.restore()
    c.drawPath(cur([(L - k * .50, -k * .16), (L - k * .30, -k * .19), (L - k * .16, -k * .08)]), S(.07 * k, '#C79AA2')); c.restore()
def dedo_em(P, lado='E', k=.150, quando=lambda q: True, verm=lambda q: 0.):
    """frente=: a big pointing finger whose tip lies on world point P (point or function of q)"""
    def f(c, s, q):
        if not quando(q): return
        W = np.array(P(q) if callable(P) else P, float) / s.U; tip = np.array(s.L(W)); e = np.array(s.J['c' + lado]); h = np.array(s.J[lado]); d = tip - e; d = d / (np.hypot(*d) + 1e-6); L_ = float(np.hypot(*(tip - h))); w = h if L_ > k * 2.0 else tip - (tip - h) / (L_ + 1e-6) * k * 2.0; _aponta(c, w, tip, k, verm=verm(q))
    return f
def lig(P, lado=-1, U=.56, d=.215): return lambda q: np.array(P(q) if callable(P) else P, float) + np.array([-np.sign((P(q) if callable(P) else P)[0]) * d, .03, .03])   # where the arm ends when the finger is on P
PELE = ('#FFE9DC', '#F6CDB8', '#D89A84')
def pe_dedo(Q, q, joelho, calc, P, U, frente=.6, treme=0., cor=('#E8D8B8', '#C8B088', '#9A8058'), quadril=None, verm=0., dedos=0.):
    """bare leg and foot: hip, knee, heel (world points) and the tip of the big toe on P"""
    A = [np.array(x, float) for x in ((quadril,) if quadril is not None else ()) + (joelho, calc, P)]; T = [proj(q, a) for a in A]; z = min(t[1] for t in T); f = T[0][2]; k = f * U / max(T[-1][1], .3); p = [t[0] + np.array([math.sin(q * 2.7 + i), math.sin(q * 3.3 + i)]) * treme * (i == len(T) - 1) for i, t in enumerate(T)]; heel, tip = p[-2], p[-1]; d = tip - heel; L = float(np.hypot(*d)); ang = math.degrees(math.atan2(d[1], d[0]))
    def fn(c):
        w = .27 * k; per = cur([tuple(map(float, x)) for x in p[:-1]], False, .35); c.drawPath(per, S(w + .045 * k, TR)); c.drawPath(per, S(w, cor[1])); c.drawPath(per, S(w * .35, cor[0], .7)); u = (p[-3] - heel) / (np.hypot(*(p[-3] - heel)) + 1e-6); m = heel + u * .30 * k; n_ = np.array([-u[1], u[0]]) * w * .56; an = pol([tuple(map(float, x)) for x in (m + n_ * .74, m - n_ * .74, heel - n_ * .66, heel + n_ * .66)]); c.drawPath(an, S(.045 * k)); c.drawPath(an, F(PELE[1])); a_, b_ = m + n_ * 1.1, m - n_ * 1.1; c.drawLine(*map(float, a_), *map(float, b_), S(.085 * k, TR)); c.drawLine(*map(float, a_ * .96 + b_ * .04), *map(float, b_ * .96 + a_ * .04), S(.045 * k, cor[0]))
        c.save(); c.translate(float(heel[0]), float(heel[1])); c.rotate(ang); sg = 1 if abs(ang) > 90 else -1; c.scale(L, L * sg); wg = .05 * dedos; o_ = .028 * k / L
        sola = cur([(-.10, .08), (-.07, -.03), (.10, -.045), (.34, -.02), (.58, -.075), (.76, -.085), (.80, .05), (.76, .24), (.66, .36), (.50, .335), (.28, .235), (.06, .225), (-.07, .18)], True, .8); D_ = [(.70 + wg * .5, .365, .062, .050), (.775 + wg, .300, .070, .054), (.835 + wg * 1.2, .222, .078, .058), (.875 + wg, .135, .085, .062), (.885, .0, .115, .083)]
        for ex, cr in ((o_, TR), (0, PELE[1])): [c.drawPath(el(x, y, r + ex, t + ex), F(cr)) for x, y, r, t in D_]; c.drawPath(sola, S(ex * 2 + .0001, cr)); c.drawPath(sola, F(cr))
        c.drawPath(sola, F(PELE[1], 1, gl((0, -.1), (0, .34), list(PELE), None)))
        for x, y, r, t in D_: c.drawPath(el(x, y, r, t), F(PELE[1], 1, gl((x, y - t), (x, y + t), list(PELE), None))); g = ret(x + r * .22, y - t * .52, x + r * .86, y + t * .52, t * .42); c.drawPath(g, F('#FFF3EE')); c.drawPath(g, S(.010, '#C98A7A'))
        [c.drawPath(cur([(x - r * .8, y + t * .95), (x - r * .1, y + t * 1.05)]), S(.012, '#B87868')) for x, y, r, t in D_[1:]]; c.drawPath(cur([(.02, .02), (.22, .01), (.46, .01)]), S(.030, PELE[0], .9))
        if verm > 0: e = F('#FF5A4A', verm * .8); e.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, .04)); c.drawPath(el(.90, 0., .09, .07), e)
        c.restore()
    camada_z(Q, q, fn, z, frente)
# ---------------------------------------------------------------- the hole and its frost
def furo_d(Q, q, P, s=-1, r=.020, gelo=1., seta_=False):
    """tiny hole in the glass with ice crystals round it, flat on the window (normal +-x)"""
    def f(c):
        c.save(); c.scale(r, r); R = random.Random(5)
        if gelo > 0:
            g = F('#FFFFFF', .55 * gelo, gr((0, 0), 5.2, [('#FFFFFF', .85), ('#F2FAFF', .5), ('#FFFFFF', 0.)], None)); c.drawPath(el(0, 0, 5.2, 5.2), g)
            for i in range(9):
                a = i * .698 + R.uniform(-.1, .1); L = R.uniform(2.6, 4.6) * gelo; u = np.array([math.cos(a), math.sin(a)]); n = np.array([-u[1], u[0]]); c.drawLine(*map(float, u * 1.3), *map(float, u * L), S(.20, '#FFFFFF')); [c.drawLine(*map(float, u * L * t), *map(float, u * (L * t + .55) + n * sg * .55), S(.15, '#FFFFFF')) for t in (.5, .75) for sg in (-1, 1)]
        c.drawPath(el(0, 0, 1.25, 1.25), F('#8A97A8')); c.drawPath(el(0, 0, 1.0, 1.0), F('#15121C')); c.drawPath(el(-.35, -.4, .28, .22), F('#FFFFFF', .8)); c.restore()
    parede(Q, q, P, 1., f, (-.12, .12, -.12, .12), dirx=(0, -s * -1., 0), vol=False, frente=.25)
def reflexo(Q, q, P0, s=-1, ry=JRY, rz=JRZ, a=.34, anda=0.):
    """two light streaks on a window (P0 = its middle)"""
    def f(c): c.save(); g = pol([(ry * math.copysign(abs(math.cos(t)) ** .72, math.cos(t)), rz * math.copysign(abs(math.sin(t)) ** .72, math.sin(t))) for t in np.linspace(0, 6.283, 48, endpoint=False)]); c.clipPath(g, doAntiAlias=True); [c.drawPath(pol([(x + anda, -rz), (x + w + anda, -rz), (x + w - .20 + anda, rz), (x - .20 + anda, rz)]), F('#FFFFFF', a)) for x, w in ((.02, .07), (.12, .025))]; c.restore()
    parede(Q, q, P0, 1., f, (-ry - .02, ry + .02, -rz - .02, rz + .02), dirx=(0, 1, 0), vol=False, frente=.05)
# ---------------------------------------------------------------- people seen from outside through a window
class AtorJ(Ator):
    """actor cut by the outline of a window: borda(q) = world points of the opening"""
    def __init__(s, *a, borda=None, **k): s.borda = borda; super().__init__(*a, **k)
    def _pinta(s, c, p, Hc): m = s.m; g = pol([tuple(map(float, m.loc(np.array(w, float)))) for w in s.borda]); c.save(); c.clipPath(g, doAntiAlias=True); super()._pinta(c, p, Hc); c.restore()
def borda_fora(k, e=.004, kx=.03):
    a = np.linspace(0, 2 * np.pi, 48, endpoint=False); L = []
    for t in a: y = math.copysign(abs(math.cos(t)) ** .72, math.cos(t)) * (JRY + e); z = JZ + math.copysign(abs(math.sin(t)) ** .72, math.sin(t)) * (JRZ + e); L.append((-math.sqrt(RFU ** 2 - (z - 1.1) ** 2) - kx, JY(k) + y, z))
    return L
# ---------------------------------------------------------------- glass panes with a face
def cara_v(Q, q, P, U=.62, cara='foco', dirx=(0, -1, 0), masc=False, mexe=(0, 0), bochecha=True, frente=.3, alfa=1.):
    """cartoon face on a pane: 'forca' straining, 'dorme' asleep, 'guarda' bouncer, 'susto', 'medo'"""
    T = dict(forca=dict(o='fecho', b='grade', s=(.03, 20)), dorme=dict(o='dorme', b='o', s=(-.01, -4)), guarda=dict(o='lido', b='triste', s=(.035, 18)), susto=dict(o='anel', b='o', s=(-.06, -8), pu=.022), medo=dict(o='anel', b='onda', s=(-.03, -18), pu=.022), feliz=dict(o='feliz', b='dentes', s=(-.03, -6)), nojo=dict(o='meio', b='onda', s=(.02, 12)), calmo=dict(o='ponto', b='sorriso', s=(-.02, -4)))[cara]
    def f(c):
        c.translate(*mexe); c.save(); c.scale(1.9, 1.9)
        for sg in (-1, 1): olho(c, T['o'], sg * .135, -.02, sg, (.0, 0), 0, 1.0, T.get('pu', .031)); sobr(c, sg * .135, -.175 + T['s'][0], sg, T['s'][1])
        boca(c, T['b'], 0, .16, 1.0); c.restore()
        if masc:
            c.save(); c.scale(1.9, 1.9); y = -.02; g = cur([(-.33, y - .08), (-.17, y - .14), (0, y - .11), (.17, y - .14), (.33, y - .08), (.29, y + .09), (.14, y + .12), (0, y + .03), (-.14, y + .12), (-.29, y + .09)], True, .8); c.drawPath(g, F('#5A6CD8', 1, gl((0, y - .14), (0, y + .12), ['#7A8CF0', '#3A46A8'], None))); c.drawPath(g, S(E * .9)); [c.drawPath(cur([(sg * .16 - .07, y - .01), (sg * .16, y + .03), (sg * .16 + .07, y - .01)]), S(.022, '#FFFFFF')) for sg in (-1, 1)]; c.restore()
    parede(Q, q, P, U, f, (-1.2, 1.2, -1.2, 1.2), dirx=dirx, vol=False, frente=frente, alfa=alfa)

# ---------------------------------------------------------------- one passenger with a finger on the window, crowd in the right order
def passag(nome, k, s, q0, q1, caras, K=None, dedo=True, y=None, r=None, U=.55, P=None, verm=lambda q: 0., fr=None, **kw):
    """passenger in the window seat of row k, side s; dedo = finger on the hole of his window"""
    P = FURO(k, s) if P is None else P; L = 'E' if s < 0 else 'D'; on = dedo if callable(dedo) else (lambda q: dedo); B0 = {L: (-s * -.6 if 0 else .6 * s, .1), 'w' + L: 1 if dedo else 0, ('D' if s < 0 else 'E'): (-.42 * s, .72), 'r': (-s * 16 if r is None else r), 'inc': s * 7}; K = {a: dict(d) for a, d in (K or {}).items()}; K.setdefault(q0, {}); K[q0] = dict(B0, **K[q0]); return senta(nome, s * XJ1, FIL(k) if y is None else y, K, caras, q0, q1, U=U, frente=junta(fr, dedo_em(P, L, quando=on, verm=verm)), tombo=9., **{'li' + L: lig(P)}, **kw)
def ordem(Q, q, T, frente=.45):
    """draw people from far to near (with moving bases)"""
    L = []
    for a in T:
        if isinstance(a, tuple): L.append((-proj(q, a[0])[1], len(L), a[1])); continue
        i = int(np.clip(q - a.q0, 0, a.n - 1)); W = a.W[i] + (np.array(a.base(q), float) if a.base else 0); L.append((-proj(q, W)[1], len(L), a))
    for _, _, a in sorted(L, key=lambda x: x[:2]): a.desenha(Q, q, frente=frente) if hasattr(a, 'desenha') else a()
# ---------------------------------------------------------------- props
def bule(lado='D'):
    """steel coffee pot"""
    def f(c, s, q): x, y = mao_de(s, lado); g = pol([(x - .13, y - .20), (x + .13, y - .20), (x + .18, y + .22), (x - .18, y + .22)]); c.drawPath(cur([(x + .14, y - .14), (x + .34, y - .10), (x + .32, y + .12), (x + .17, y + .14)]), S(.085)); c.drawPath(cur([(x + .14, y - .14), (x + .34, y - .10), (x + .32, y + .12), (x + .17, y + .14)]), S(.045, '#3A3644')); c.drawPath(cur([(x - .14, y - .06), (x - .22, y - .12), (x - .27, y - .17)]), S(.10)); c.drawPath(cur([(x - .14, y - .06), (x - .22, y - .12), (x - .27, y - .17)]), S(.055, '#C8D2E0')); c.drawPath(g, F('#C8D2E0', 1, gl((x - .18, 0), (x + .18, 0), ['#F4F8FF', '#B4C0D0', '#7A8698'], None))); c.drawPath(g, S(E)); c.drawPath(ret(x - .15, y - .27, x + .15, y - .19, .03), F('#3A3644')); c.drawPath(ret(x - .15, y - .27, x + .15, y - .19, .03), S(.026))
    return f
def micro(lado='D', quando=lambda q: True):
    """cockpit hand microphone with a curly cord"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); P = [(x + .02 + .05 * math.sin(i * 1.55) + i * .012, y + .16 + i * .055) for i in range(26)]; c.drawPath(cur(P), S(.055)); c.drawPath(cur(P), S(.026, '#5A5668')); c.save(); c.translate(x, y - .06); c.rotate(-16); g = ret(-.15, -.24, .15, .24, .08); c.drawPath(g, F('#3A3644', 1, gl((-.15, 0), (.15, 0), ['#6A6478', '#3A3644', '#1E1B26'], None))); c.drawPath(g, S(E)); [c.drawLine(-.09, yy, .09, yy, S(.022, '#A8A2B4')) for yy in (-.15, -.09, -.03)]; c.drawPath(el(0, .12, .05, .05), F('#E8322E')); c.drawPath(el(0, .12, .05, .05), S(.018)); c.restore(); h = el(x + .13, y + .02, .075, .10); c.drawPath(h, F('#FBF4F2')); c.drawPath(h, S(.028))
    return f
def corrente_ar(Q, q, cam_, q0, q1, vel=.022, n=9, larg=.075, cor='#FFD23E', cresce=30, z=None):
    """stream of air: a soft ribbon with arrow heads running along a smooth path of world points"""
    if not q0 <= q < q1: return
    K_ = np.array(cam_, float); m = len(K_); P = np.vstack([2 * K_[0] - K_[1], K_, 2 * K_[-1] - K_[-2]]); T = np.linspace(0, m - 1 - 1e-6, 70); i = T.astype(int); t = (T - i)[:, None]; a, b, c_, d = P[i], P[i + 1], P[i + 2], P[i + 3]; W = .5 * (2 * b + (c_ - a) * t + (2 * a - 5 * b + 4 * c_ - d) * t ** 2 + (3 * b - a - 3 * c_ + d) * t ** 3); R_ = [proj(q, w) for w in W]; X = np.array([r[0] for r in R_]); k = R_[len(R_) // 2][2] / max(np.mean([r[1] for r in R_]), .3) * larg; g = min(1, (q - q0) / cresce); al = min(1, (q1 - q) / 6.); nk = max(2, int(70 * g))
    def fn(c):
        p = cur([tuple(map(float, x)) for x in X[:nk]]); c.drawPath(p, S(k * 1.5, '#1A1420', .35)); c.drawPath(p, S(k * 1.15, cor, .55)); 
        for j in range(n):
            u = (j / n + q * vel) % 1.
            if u > g: continue
            ii = min(int(u * 69), 68); e = X[ii]; v = X[ii + 1] - X[max(ii - 1, 0)]; c.save(); c.translate(*map(float, e)); c.rotate(math.degrees(math.atan2(v[1], v[0]))); s_ = k * 1.25 * min(1, u * 8, (1 - u) * 8 + .3); h = pol([(-s_ * .8, -s_), (s_ * 1.1, 0), (-s_ * .8, s_), (-s_ * .3, 0)]); c.drawPath(h, S(k * .42, '#1A1420')); c.drawPath(h, F('#FFF3C0')); c.restore()
    Q.pinta(fn, alfa=al)
def rachadura(Q, q, P, q0, U=.5, dirx=(0, -1, 0), seed=3):
    """crack that shoots across a pane"""
    t = q - q0
    if t < 0: return
    def f(c):
        r = random.Random(seed); g = min(1, t / 6.)
        for i in range(8):
            a = i * .785 + r.uniform(-.25, .25); L = r.uniform(.55, 1.2) * g; p = [(0, 0)]; [p.append((p[-1][0] + math.cos(a + r.uniform(-.5, .5)) * L / 5, p[-1][1] + math.sin(a + r.uniform(-.5, .5)) * L / 5)) for _ in range(5)]; c.drawPath(pol(p, False), S(.075, '#2A5A86')); c.drawPath(pol(p, False), S(.040, '#FFFFFF')); e = p[3]; b = a + r.choice((-.8, .8)); c.drawLine(*e, e[0] + math.cos(b) * L * .3, e[1] + math.sin(b) * L * .3, S(.035, '#FFFFFF'))
    parede(Q, q, P, U, f, (-1.3, 1.3, -1.6, 1.6), dirx=dirx, vol=False, frente=.3)
def placa_t(Q, q, P, txt, tam, fundo='#2EA85A', cor='#FFFFFF', dirx=(1, 0, 0), larg=None):
    """little lit sign flat on a wall"""
    w = larg or tam * .42 * len(txt) + tam * .5; parede(Q, q, P, 1., lambda c: (c.drawPath(ret(-w / 2, -tam * .72, w / 2, tam * .72, tam * .2), S(tam * .16)), c.drawPath(ret(-w / 2, -tam * .72, w / 2, tam * .72, tam * .2), F(fundo)), c.save(), c.scale(.001, .001), letra(c, txt, 0, 0, tam * 1000, cor, esp=0), c.restore()), (-w, w, -tam, tam), dirx=dirx, vol=False, frente=.1)
