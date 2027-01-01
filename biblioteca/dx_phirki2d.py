# dx_phirki2d.py : cast of the helicopter story (old pilot with flying cap and goggles, seth with a wig that flies, little pinwheel seller), paper pinwheel in 2D, loose wig, key, padlock in the hand, wind from below, arrows of air
from dx_chhalla2d import *
from dx_khirki2d import seth_r
from escada2d import notas, mao_notas
from coelho2d import marias
from navio2d import _oculos
from dx_phirki_medidas import *
# ---------------------------------------------------------------- the pilot
JAQ = ('#B8743E', '#8E5228', '#6C3A1A', '#42200C')
def jaqueta(c, w, h, t, k):
    """brown leather jacket with a fleece collar and a zip"""
    a, b = w; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.3), F(JAQ[1], 1, gl((-b, 0), (b, 0), list(JAQ), [0, .26, .64, 1]))); x = t * .6
    if k: c.drawLine(-b, .30 * h, b, .30 * h, S(.016, JAQ[3]))
    else: c.drawLine(x, .05, x, h, S(.040, JAQ[3])); c.drawLine(x, .05, x, h, S(.020, '#FFD35A')); [c.drawPath(ret(x + s * .19 - .06, .52 * h, x + s * .19 + .06, .68 * h, .01), S(.016, JAQ[3])) for s in (-1, 1)]
    c.drawPath(ret(-b * 1.2, .90 * h, b * 1.2, 1.2 * h), F(JAQ[2])); c.drawLine(-b * 1.2, .90 * h, b * 1.2, .90 * h, S(.016, JAQ[3]))
    for s in (-1, 1) if not k else (): [(c.drawPath(el(x + s * (.06 + .05 * i), .02 + .035 * i * (1 if i < 3 else 1.2), .065, .060), S(.030)), ) for i in range(4)]; [c.drawPath(el(x + s * (.06 + .05 * i), .02 + .035 * i * (1 if i < 3 else 1.2), .062, .056), F('#FFF0D2')) for i in range(4)]
def cap_av(c, p):
    """leather flying cap with ear flaps, goggles pushed up"""
    x = (p.vira or 0) * .9
    if p.nuca: g = cur([(-.50, .18), (-.53, -.14), (-.36, -.46), (0, -.56), (.36, -.46), (.53, -.14), (.50, .18), (.30, .40), (0, .46), (-.30, .40)], True, .85)
    else: g = cur([(-.47, .30), (-.54, .02), (-.49, -.28), (-.28, -.49), (0, -.55), (.28, -.49), (.49, -.28), (.54, .02), (.47, .30), (.38 + x * .2, .28), (.385 + x * .3, .02), (.30 + x * .6, -.19), (x, -.245), (-.30 + x * .6, -.19), (-.385 + x * .3, .02), (-.38 + x * .2, .28)], True, .75)
    c.drawPath(g, F('#9A5A2C', 1, gl((-.5, -.5), (.5, .4), ['#CC8A50', '#9A5A2C', '#64340F'], None))); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawPath(cur([(x * .4 + s * .10, -.58), (x * .6 + s * .16, -.36), (x * .6 + s * .20, -.16)]), S(.016, '#4E2408')) for s in (-1, 1)]; c.restore(); c.drawPath(g, S(E))
    if not p.nuca: [(c.drawLine(s * .44, .28, s * .36, .44, S(.060)), c.drawLine(s * .44, .28, s * .36, .44, S(.030, '#64340F'))) for s in (-1, 1)]
    _oculos(c, p, -.27, '#FFC83E', '#7ADCE8')
CAB_P, CAB_P2 = '#15121E', '#3E3858'
def peruca(c, p=None, x=0., y=0., ang=0., q=0, k=1., vento=0.):
    """the wig: shiny black hair with a proud wave; vento = the tips blow upwards"""
    v = ((p.vira or 0) if p else 0) * 1.2; c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    if p is not None and p.nuca: g = cur([(-.51, .06), (-.53, -.22), (-.34, -.52), (0, -.62), (.34, -.52), (.53, -.22), (.51, .06), (.34, .30), (0, .36), (-.34, .30)], True, .8)
    else: f = .05 * vento * math.sin(q * 1.3); g = cur([(-.51, .05), (-.55, -.24), (-.42, -.50), (-.16, -.66 - f), (.14, -.72 + f), (.40, -.58 - f), (.55, -.26), (.51, .05), (.43 + v * .3, -.06), (.34 + v * .5, -.22), (.12 + v, -.27), (-.08 + v, -.20), (-.28 + v * .6, -.24), (-.42 + v * .3, -.08)], True, .75)
    c.drawPath(g, F(CAB_P, 1, gl((-.5, -.7), (.5, 0), [CAB_P2, CAB_P, '#0A0810'], None))); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawPath(cur([(-.46 + i * .17, -.16), (-.34 + i * .19, -.46), (-.06 + i * .17, -.66)]), S(.022, '#6A6490', .8)) for i in range(5)]; c.drawPath(cur([(-.34, -.44), (-.12, -.58), (.14, -.60)]), S(.045, '#A8A2D0', .8)); c.restore(); c.drawPath(g, S(E))
    if vento: [c.drawPath(cur([(a, -.55), (a + .06 * math.sin(q * 1.1 + i), -.74), (a + .10 * math.sin(q * 1.3 + i), -.90 - .04 * vento)]), S(.036, CAB_P)) for i, a in enumerate((-.24, -.06, .12, .28))]
    c.restore()
B.HAT.update(cap_av=cap_av, peruca=lambda c, p: peruca(c, p)); B.YH.update(cap_av=0., peruca=0.)
EL['pilo'] = D(EL['vinc'], roupa=jaqueta, chapeu='cap_av', cab='#D8D2DA', cab2='#9A94A2', w=(.28, .37), h=1.0, perna=.115, bigode=('#D8D2DA', 1.38, 'guidao'), manga='#8E5228', calca='#5A5E7E', topo=None)
EL['sethp'] = D(EL['vinc'], roupa=seth_r, chapeu='peruca', cab='#2A2434', cab2='#15121E', w=(.34, .50), h=.96, perna=.15, bigode=('#2A2434', 1.30, 'escova'), manga='#F4F0F4', calca='#ECE4EC', topo=None)
EL['gudiya'] = D(EL['lili'], roupa=lambda *a: vestido(*a, cor=('#FF9AC0', '#F2508A', '#C83270', '#7E1444')), chapeu=None, cab='#2A2228', cab2='#181218', manga='#FFD23E', calca='#FFF2E0', topo=-.262)
TEAL_ = ('#26B8AC', '#7AECE0', '#12766E')
def echarpe(voa=lambda q: 0.):
    """meio=: teal scarf; voa(q) 0 = hangs down, 1 = blown straight up by air from below"""
    def f(c, s, q):
        n = np.array(s.N, float) - np.array(s.Hc, float); x, y = map(float, n); u = voa(q)
        for sg, L_ in ((-1, .62), (1, .50)):
            P = []
            for i in range(5): t = i / 4.; P.append((x + sg * (.20 + .30 * t * (.3 + u)) + .05 * math.sin(q * (.9 if u > .3 else .12) - i * 1.1 + sg) * t * (1 + u), y - .02 + (1 - 2 * u) * L_ * t + .0))
            [traco(c, P, [w * .8, w, w, w, w * 1.1], cr, 1, 24) for w, cr in ((.19, TR), (.135, TEAL_[0]))]
        g = cur([(x - .27, y - .12), (x, y - .04), (x + .27, y - .12), (x + .29, y + .02), (x, y + .11), (x - .29, y + .02)], True, .8); c.drawPath(g, F(TEAL_[0], 1, gl((x - .3, 0), (x + .3, 0), [TEAL_[1], TEAL_[0], TEAL_[2]], None))); c.drawPath(g, S(E * .8))
    return f
# ---------------------------------------------------------------- props
PAR2 = (('#FF4A6A', '#FFD23E'), ('#2E9AE8', '#FFFFFF'), ('#8A4AD8', '#FF9AC8'), ('#2EB86A', '#FFE27A'), ('#FF8A1E', '#FFF2D0'), ('#F03AA0', '#7AE0E8'))
def cata2(c, x, y, r, ang=0., par=0, cabo=1.9, inc=0.):
    """paper pinwheel: hub at (x, y)"""
    a_, b_ = PAR2[par % 6]; c.save(); c.translate(x, y); c.rotate(inc)
    if cabo: c.drawLine(0, 0, 0, r * (1 + cabo), S(r * .30)); c.drawLine(0, 0, 0, r * (1 + cabo), S(r * .14, '#E8C078'))
    c.rotate(ang)
    for i in range(4):
        c.save(); c.rotate(90 * i); g = pol([(0, 0), (0, -r), (r * .62, -r * .80), (r * .55, -r * .30)]); c.drawPath(g, F(b_)); c.drawPath(g, S(r * .09)); g = cur([(0, 0), (0, -r), (r * .30, -r * .72), (r * .42, -r * .34), (r * .22, -r * .10)], True, .5); c.drawPath(g, F(a_)); c.drawPath(g, S(r * .09)); c.restore()
    c.drawPath(el(0, 0, r * .15, r * .15), F('#FFC22E')); c.drawPath(el(0, 0, r * .15, r * .15), S(r * .07)); c.restore()
def tem_cata(lado='D', r=.26, quando=lambda q: True, w=6., par=0, inc=lambda q: 0.):
    """pinwheel held by its stick"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); a = math.radians(inc(q)); L = r * 2.3; cata2(c, x + L * math.sin(a), y - L * math.cos(a), r, q * w, par, 1.75, inc(q)); punho(c, x, y)
    return f
def buque(lado='D', n=9, r=.20, w=7., quando=lambda q: True, inc=0.):
    """a whole armful of pinwheels"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado)
        for i in range(n): u = (i / (n - 1.) - .5) * 2 if n > 1 else 0; L = (.72 if i % 2 else .98) + .05 * math.cos(i * 2.); a = math.radians(inc) + u * .78 + .03 * math.sin(q * .2 + i); px_, py_ = x + L * math.sin(a), y - L * math.cos(a); c.drawLine(x, y, px_, py_, S(.050)); c.drawLine(x, y, px_, py_, S(.024, '#E8C078')); cata2(c, px_, py_, r, q * w * (1 if i % 2 else -1) + i * 31, i, 0)
        punho(c, x, y, .10)
    return f
def chaabi2(c, x, y, k=.30, ang=0.):
    """brass key, ring at the origin, hangs down"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    for w, cr in ((.34, TR), (.17, '#FFC22E')): c.drawPath(el(0, 0, .30, .30), S(w, cr)); c.drawLine(0, .30, 0, 1.25, S(w, cr)); c.drawLine(0, 1.18, .30, 1.18, S(w, cr)); c.drawLine(0, .92, .24, .92, S(w, cr))
    c.drawPath(cur([(-.24, -.14), (-.10, -.27), (.10, -.27)]), S(.06, '#FFF6C8')); c.restore()
def tem_chaabi(lado='D', quando=lambda q: True, k=.30, bal=14.):
    def f(c, s, q):
        if quando(q): x, y = mao_de(s, lado); chaabi2(c, x, y + .04, k, bal * math.sin(q * .42)); punho(c, x, y - .02)
    return f
def tala2(c, x, y, k=.3, aberto=1.):
    """brass padlock with an open shackle"""
    c.save(); c.translate(x, y); c.scale(k, k); g = cur([(-.34, .0), (-.34, -.48), (0, -.80), (.34, -.48), (.34, -.14 if aberto else .0)], False, .9); c.drawPath(g, S(.34)); c.drawPath(g, S(.18, '#C9D2DE')); b = ret(-.58, -.05, .58, .90, .12); c.drawPath(b, F('#F2B83A', 1, gl((-.6, 0), (.6, 0), ['#FFE08A', '#F2B83A', '#B8741A'], None))); c.drawPath(b, S(.13)); c.drawPath(el(0, .34, .13, .13), F(TR)); c.drawLine(0, .34, 0, .62, S(.12)); c.restore()
def no_ator(s, q, lado='D', d=(0, 0)):
    """screen point of a hand"""
    x, y = mao_de(s, lado); return s.m.p0 + s.m.M @ (np.array(s.Hc, float) + np.array([x + d[0], y + d[1]]))
# ---------------------------------------------------------------- air
def sobe_ar(Q, q, f, pose, n=34, seed=1, box=(-3.4, 3.4, -1.4, 5., -2.6, 5.4), vel=.34, comp=.75, larg=.030, a=.62, vivo=None):
    """white strokes of air that shoot upwards past a falling helicopter; f(q) = 0..1 how strong"""
    k = f(q)
    if k <= .02: return
    r = random.Random(seed); o = np.array(pose(q)[0], float); L = []; h = box[5] - box[4]
    for j in range(n):
        x, y = r.uniform(*box[:2]), r.uniform(*box[2:4]); z = box[4] + (r.uniform(0, h) + vel * r.uniform(.8, 1.25) * q) % h; c_ = comp * r.uniform(.6, 1.3) * (.4 + .6 * k); al = min(1, (z - box[4]) * 1.2, (box[5] - z) * 1.2)
        if (abs(x) < 1.25 and y < .7) or (vivo and not vivo(x, y)): continue
        A, za, fo = proj(q, o + [x, y, z]); B_, zb, _ = proj(q, o + [x, y, z + c_])
        if za > .5 and zb > .5: L.append((A, B_, fo / za * larg * r.uniform(.6, 1.3), max(0, al)))
    Q.pinta(lambda c: [c.drawPath(pol([(float(p[0]) - w * .15, float(p[1])), (float(s_[0]) - w * .5, float(s_[1])), (float(s_[0]) + w * .5, float(s_[1])), (float(p[0]) + w * .15, float(p[1]))]), F('#FFFFFF', a * k * al)) for p, s_, w, al in L])
def setas_ar(Q, q, pose, X, z0, z1, q0, q1, vel=.055, larg=.16, cor='#7AE8FF', passo=1.15):
    """fat arrows of air that climb at the places X = [(x, y)] of the helicopter from z0 to z1"""
    if not q0 <= q < q1: return
    o = np.array(pose(q)[0], float); al0 = lisa((q - q0) / 10.) * lisa((q1 - q) / 8.); L = []; n = int((z1 - z0) / passo) + 1
    for i, (x, y) in enumerate(X):
        for j in range(n):
            z = z0 + ((j * passo + vel * (q - q0) + i * .37) % (n * passo)); al = min(1, (z - z0) * 1.6, (z1 - z) * 1.6)
            if al <= 0: continue
            p, zz_, f = proj(q, o + [x, y, z]); p2, _, _ = proj(q, o + [x, y, z + .5])
            if zz_ > .5: L.append((zz_, p, f / zz_ * larg, al * al0, math.degrees(math.atan2(float(p2[0] - p[0]), float(-(p2[1] - p[1]))))))
    g = pol([(-.42, 1.5), (.42, 1.5), (.42, .1), (1., .1), (0, -1.25), (-1., .1), (-.42, .1)])
    Q.pinta(lambda c: [(c.save(), c.translate(float(p[0]), float(p[1])), c.rotate(an), c.scale(k, k), c.drawPath(g, S(.42, '#14304A', .85 * al)), c.drawPath(g, F(cor, .95 * al, gl((0, -1.2), (0, 1.5), [('#FFFFFF', al), (cor, al), (cor, .25 * al)], None))), c.restore()) for _, p, k, al, an in sorted(L, key=lambda u: -u[0])])
def no_ar(Q, q, P, U, ang, fn): no_mundo(Q, q, P, U, fn, ang)
