# elevador2d.py : people of the elevator story (dad with party hat, daughter, weightlifter), birthday cake that flies and lands on a head, thought icons (ghost, prank kid, mean button), floor display, weight labels
from aviao2d import *
from aviao2d import _H, _moletom
from elevador_medidas import *
def _festa(cores=('#FF6A8A', '#FFD23E')):
    """striped party hat with a pompom"""
    def f(c, p):
        c.save(); c.rotate(7); q = pol([(-.24, .05), (0, -.52), (.24, .05)]); g = cur([(-.24, .05), (0, .10), (.24, .05)]); w = skia.Path(q); c.drawPath(q, F(cores[0], 1, gl((-.24, 0), (.24, 0), ['#FFA0B4', cores[0], '#D23E66'] if cores[0] == '#FF6A8A' else ['#8AD4FF', cores[0], '#2A78B8'], None))); c.save(); c.clipPath(q, doAntiAlias=True); [c.drawLine(-.4, y + .10, .4, y - .10, S(.06, cores[1])) for y in (-.36, -.20, -.04, .12)]; c.restore(); c.drawPath(q, S(E)); c.drawPath(el(0, -.53, .085, .085), F('#FFFFFF')); c.drawPath(el(0, -.53, .085, .085), S(E * .8)); c.restore()
    return f
B.HAT['festa'] = _festa(); B.YH['festa'] = -.40; B.HAT['festa2'] = _festa(('#4AA8E8', '#FFF0A0')); B.YH['festa2'] = -.40
VERDE_ = ('#7CD8B0', '#3EAE86', '#2E8A68', '#175A42')
def cardiga(c, w, h, t, k):
    """white shirt, bow tie, green cardigan"""
    c.drawPath(ret(-w[1] * 1.2, -.35, w[1] * 1.2, h * 1.2), F('#FFFFFF')); x = t * .6
    for s in (-1, 1): q = pol([(x + s * .015, .34 * h), (x + s * .15, -.08), (s * w[1] * 1.3, -.08), (s * w[1] * 1.3, h * 1.2), (x + s * .015, h * 1.2)]) if not k else ret(-w[1] * 1.3, -.1, w[1] * 1.3, h * 1.2); c.drawPath(q, F(VERDE_[1], 1, gl((-w[1], 0), (w[1], 0), list(VERDE_), None))); c.drawPath(q, S(.016))
    if not k: [botao(c, x + .04, y * h, .018, '#FFE08A') for y in (.46, .62, .78)]; _laco(c, x)
def _laco(c, x, cor='#E8403E'):
    for s in (-1, 1): q = pol([(x, .035), (x + s * .11, -.02), (x + s * .11, .09)]); c.drawPath(q, F(cor)); c.drawPath(q, S(.016))
    c.drawPath(el(x, .035, .026, .026), F(cor)); c.drawPath(el(x, .035, .026, .026), S(.014))
ROSA = ('#FFB0D0', '#F2709E', '#C84A7A', '#7E2448'); LILA = ('#D4B0FF', '#A878E8', '#7E54BE', '#4A2C7E')
def maio(c, w, h, t, k):
    """weightlifter suit: bare chest skin on top, red singlet with a white star"""
    c.drawPath(ret(-w[0] * 1.4, -.35, w[0] * 1.4, h * 1.2), F('#F6E6E0')); x = t * .6; q = cur([(-w[0] * 1.3, h * 1.2), (-w[0] * 1.1, .32 * h), (x - .15, .20 * h), (x - .13, -.12), (x + .0, .16 * h), (x + .13, -.12), (x + .15, .20 * h), (w[0] * 1.1, .32 * h), (w[0] * 1.3, h * 1.2)], True, .4); c.drawPath(q, F('#E2403E', 1, gl((-w[1], 0), (w[1], 0), ['#FF7A6E', '#E2403E', '#A82834'], None))); c.drawPath(q, S(.02)); c.drawLine(-w[0] * 1.3, .74 * h, w[0] * 1.3, .74 * h, S(.13)); c.drawLine(-w[0] * 1.3, .74 * h, w[0] * 1.3, .74 * h, S(.10, '#4A3A34'))
    if not k: c.drawPath(ret(x - .07, .74 * h - .055, x + .07, .74 * h + .055, .02), F('#FFD23E')); c.drawPath(ret(x - .07, .74 * h - .055, x + .07, .74 * h + .055, .02), S(.016)); c.drawPath(pol([(x + (.10 if j % 2 == 0 else .042) * math.sin(j * .628), .48 * h - (.10 if j % 2 == 0 else .042) * math.cos(j * .628)) for j in range(10)]), F('#FFFFFF'))
def _tiara(c, p): q = ret(-.50, .05, .50, .17, .04); c.drawPath(q, F('#FFFFFF')); c.save(); c.clipPath(q, doAntiAlias=True); c.drawLine(-.5, .11, .5, .11, S(.04, '#E2403E')); c.restore(); c.drawPath(q, S(E * .8))
B.HAT['tiara'] = _tiara; B.YH['tiara'] = -.30
EL['papa'] = D(EL['vinc'], roupa=cardiga, cab='#8A4E2A', cab2='#5A3018', chapeu='festa', w=(.25, .32), h=.95, **dict(_H, bigode=('#7A4222', 1.05, 'escova')))
EL['menina'] = D(EL['moderna'], roupa=lambda *a: vestido(*a, cor=ROSA), chapeu='festa2', cab='#8A4E2A', cab2='#5A3018', topo=-.262, cabk=.62, sino=1, h=.92, w=(.20, .34))
EL['amiga'] = D(EL['menina'], roupa=lambda *a: vestido(*a, cor=LILA), chapeu='festa', cab='#2E2428', cab2='#1C1418'); EL['amigo'] = D(EL['guri'], roupa=_moletom(('#8AC8FF', '#4A92E0', '#2E6AB0', '#173A70')), chapeu='festa', cab='#E0A848', cab2='#A8742A')
EL['tia'] = D(EL['xale'], roupa=lambda *a: vestido(*a, cor=('#FFC870', '#F09A30', '#C87418', '#7A420A')), chapeu='festa2', topo=-.25); EL['halt'] = D(EL['vinc'], roupa=maio, chapeu='tiara', cab='#2E2428', cab2='#1C1418', w=(.42, .33), h=1.05, perna=.15, **dict(_H, bigode=('#2A2024', 1.35, 'guidao')))
EL['paizao'] = D(EL['vizinho'], roupa=lambda *a: simples(*a, cor=('#7CB0F2', '#3E7CD8', '#2A5CAE', '#173A74'), cinto='#5A3A24'), cab='#8A4E2A', cab2='#5A3018', w=(.36, .48), h=1.05, perna=.15, bigode=('#7A4222', 1.3, 'morsa'))
EL['filho'] = D(EL['papa'], roupa=_moletom(('#7CD8B0', '#3EAE86', '#2E8A68', '#175A42')), bigode=None, chapeu=None, h=.80, w=(.22, .28))
# ---------------------------------------------------------------- the cake. Origin = middle of the plate, y up is negative, k = 1: plate 1 wide
def bolo(c, x, y, k=1., q=0, ang=0., velas=True, chama=True, ach=1.):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k * ach); g = el(0, 0, .58, .095); c.drawPath(g, F('#FFFFFF', 1, gl((-.5, 0), (.5, 0), ['#FFFFFF', '#E4E8F2', '#B8C0D4'], None))); c.drawPath(g, S(.035))
    for w, y0, h, cs in ((.46, -.02, .30, ['#FFE2B8', '#F2C084', '#C88A4E']), (.33, -.32, .26, ['#FFE2B8', '#F2C084', '#C88A4E'])):
        g = ret(-w, y0 - h, w, y0, .05); c.drawPath(g, F('#F2C084', 1, gl((-w, 0), (w, 0), cs, None))); c.save(); c.clipPath(g, doAntiAlias=True); c.drawLine(-w, y0 - h * .30, w, y0 - h * .30, S(.045, '#E8536A')); c.restore(); c.drawPath(g, S(.035))
        n = 7; X = np.linspace(-w - .02, w + .02, n * 2 + 1); P = [(-w - .02, y0 - h - .05)] + [(float(a), y0 - h + (.13 if i % 2 else .045) + .02 * math.sin(i * 2.1)) for i, a in enumerate(X)] + [(w + .02, y0 - h - .05)]; g = cur(P, True, .8); c.drawPath(g, F('#FF8AB4', 1, gl((-w, 0), (w, 0), ['#FFC0D8', '#FF8AB4', '#D85A8A'], None))); c.drawPath(g, S(.030)); c.drawPath(el(0, y0 - h - .045, w + .02, .05), F('#FFB4D0')); c.drawPath(el(0, y0 - h - .045, w + .02, .05), S(.028))
    for a in (-.40, -.13, .13, .40): c.drawPath(el(a, -.345, .045, .045), F('#E8322E')); c.drawPath(el(a, -.345, .045, .045), S(.018)); c.drawPath(el(a - .014, -.36, .012, .012), F('#FFFFFF', .9))
    if velas:
        for i, a in enumerate((-.22, -.075, .075, .22)):
            v = ret(a - .022, -.86, a + .022, -.62, .01); c.drawPath(v, F(('#4AA8E8', '#FFD23E', '#6ACB6A', '#A878E8')[i])); c.drawPath(v, S(.018))
            if chama: b = .012 * math.sin(q * .9 + i * 2); z = 1 + .15 * math.sin(q * 1.3 + i); f_ = cur([(a, -.87), (a - .040, -.93), (a + b, -.93 - .11 * z), (a + .040, -.93)], True, .8); c.drawPath(el(a, -.94, .10, .11), F('#FFD23E', 1, gr((a, -.94), .11, [('#FFE48A', .75), ('#FFD23E', 0.)], None))); c.drawPath(f_, F('#FFB02E')); c.drawPath(f_, S(.016, '#C8501E')); c.drawPath(el(a + b * .5, -.905, .016, .028), F('#FFF6C8'))
    c.restore()
def mao_bolo(k=.62, quando=lambda q: True, ang=lambda q: 0., dy=-.02):
    """cake on both hands (use as frente=)"""
    def f(c, s, q):
        if not quando(q): return
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; bolo(c, float(m[0]), float(m[1]) + dy, k, q, float(np.clip(math.degrees(math.atan2(b[1] - a[1], abs(b[0] - a[0]) + .12)) * .5, -9, 9)) + ang(q))
        for h in (a, b): g = el(float(h[0]), float(h[1]) + .01, .065, .055); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.024))
    return f
SEGURA = dict(E=(.26, .40, -.62), D=(.26, .40, -.62))           # both hands hold the plate in front of the belly
def bolo_cabeca(quando=lambda q: True, cai=lambda q: 1.):
    """cake upside down on the head: cream runs over the eyes' edge, plate on top, cherry on the nose side"""
    def f(c, s, q):
        if not quando(q): return
        p = s.p; u = cai(q); c.save(); c.rotate(p.ang or 0); c.translate((p.vira or 0) * .6, -.34 - .5 * (1 - u)); c.rotate(-6)
        g = ret(-.47, -.30, .47, .06, .06); c.drawPath(g, F('#F2C084', 1, gl((-.47, 0), (.47, 0), ['#FFE2B8', '#F2C084', '#C88A4E'], None))); c.save(); c.clipPath(g, doAntiAlias=True); c.drawLine(-.5, -.12, .5, -.12, S(.05, '#E8536A')); c.restore(); c.drawPath(g, S(.040)); d = lambda i: (.10, .30, .16, .24, .12, .34, .18)[i] * (.4 + .6 * u); P = [(-.52, -.02)] + [z for i in range(7) for z in ((-.48 + i * .16, .08), (-.40 + i * .16 if i < 6 else .47, .08 + d(i)))] + [(.54, -.02)]; g = cur(P, True, .8); c.drawPath(g, F('#FF8AB4', 1, gl((-.5, 0), (.5, 0), ['#FFC0D8', '#FF8AB4', '#D85A8A'], None))); c.drawPath(g, S(.036)); g = el(0, -.32, .56, .09); c.drawPath(g, F('#FFFFFF', 1, gl((-.5, 0), (.5, 0), ['#FFFFFF', '#E4E8F2', '#B8C0D4'], None))); c.drawPath(g, S(.036)); c.drawPath(el(.30, .40, .055, .055), F('#E8322E')); c.drawPath(el(.30, .40, .055, .055), S(.020))
        v = ret(-.62, .02, -.36, .065, .01); c.drawPath(v, F('#4AA8E8')); c.drawPath(v, S(.018)); c.restore()
    return f
def bolo_teto(c, u):
    """cake squashed on the ceiling, cream drops getting longer (u 0..1). Origin on the ceiling"""
    g = cur([(-.78, -.02), (-.70, .12), (-.50, .10), (-.42, .22 + .26 * u), (-.33, .16), (-.18, .20), (-.08, .26 + .42 * u), (.02, .18), (.20, .16), (.28, .24 + .20 * u), (.38, .14), (.60, .13), (.80, -.02), (.3, -.07), (-.3, -.07)], True, .8); c.drawPath(g, F('#FF8AB4', 1, gl((-.7, 0), (.7, 0), ['#FFC0D8', '#FF8AB4', '#D85A8A'], None))); c.drawPath(g, S(.036)); g = el(0, .06, .50, .075); c.drawPath(g, F('#F2C084')); c.drawPath(g, S(.03)); [(c.drawPath(el(a, b, .05, .05), F('#E8322E')), c.drawPath(el(a, b, .05, .05), S(.02))) for a, b in ((-.55, .07), (.52, .08), (.14, .12))]
# ---------------------------------------------------------------- thought icons
def fantasma(c, q):
    b = .04 * math.sin(q * .25); g = cur([(-.42, .52), (-.46, 0), (-.36, -.50), (0, -.68), (.36, -.50), (.46, 0), (.42, .52), (.28, .38 + b), (.14, .54), (0, .38 - b), (-.14, .54), (-.28, .38 + b)], True, .7); c.drawPath(g, F('#F4F6FF', 1, gl((-.4, 0), (.4, 0), ['#FFFFFF', '#E4E8FF', '#B8BEE8'], None))); c.drawPath(g, S(.055))
    for s in (-1, 1): c.drawPath(el(s * .15, -.20, .075, .11), F(TR)); c.drawPath(el(s * .15 + .02, -.24, .022, .03), F('#FFFFFF'))
    c.drawPath(el(0, .08, .11, .14), F('#5A2038')); c.drawPath(el(0, .08, .11, .14), S(.03)); [c.drawPath(cur([(s * .44, -.02), (s * .66, -.18 + b), (s * .62, -.02)]), S(.10)) for s in (-1, 1)]; [c.drawPath(cur([(s * .44, -.02), (s * .66, -.18 + b), (s * .62, -.02)]), S(.05, '#F4F6FF')) for s in (-1, 1)]
def moleque(c, q):
    """grinning kid's face with a finger on every button"""
    c.save(); c.translate(-.18, -.02); c.scale(.92, .92); p = D(ang=4 * math.sin(q * .3), vira=.08, sobe=0, q=q, cara=dict(o='lido', b='dentese', s=(.0, 12, .0, 12), g=(.6, 0)), reb=(1, 1, 0, 1)); cabeca(c, EL['guri'], p); c.restore(); g = ret(.38, -.52, .72, .52, .05); c.drawPath(g, F('#C8D0DE')); c.drawPath(g, S(.05)); [(c.drawPath(el(.55, y, .075, .075), F('#FFB52E')), c.drawPath(el(.55, y, .075, .075), S(.03))) for y in (-.36, -.13, .10, .33)]; y = -.36 + .23 * (int(q / 4) % 4); c.drawLine(.05, y + .20, .46, y + .03, S(.13)); c.drawLine(.05, y + .20, .46, y + .03, S(.075, '#FFFFFF'))
def botao_mau(c, q):
    """angry elevator button with teeth"""
    k = 1 + .03 * math.sin(q * .8); c.save(); c.scale(k, k); g = el(0, 0, .60, .60); c.drawPath(g, F('#E8AE4A', 1, gl((-.6, -.6), (.6, .6), ['#FFE08A', '#E8AE4A', '#A86E1E'], None))); c.drawPath(g, S(.055)); g = el(0, 0, .48, .48); c.drawPath(g, F('#FF8A3A', 1, gr((-.1, -.15), .62, ['#FFD28A', '#FF9A3E', '#E05A1E'], None))); c.drawPath(g, S(.045))
    for s in (-1, 1): c.drawPath(el(s * .17, -.06, .10, .11), F('#FFFFFF')); c.drawPath(el(s * .17, -.06, .10, .11), S(.035)); c.drawPath(el(s * .15, -.04, .042, .048), F(TR)); c.drawLine(s * .06, -.14, s * .30, -.27, S(.075))
    g = ret(-.24, .13, .24, .32, .08); c.drawPath(g, F('#FFFFFF')); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawLine(x, .1, x, .35, S(.03)) for x in (-.12, 0, .12)]; c.drawLine(-.3, .225, .3, .225, S(.03)); c.restore(); c.drawPath(g, S(.045)); c.restore()
def bolo_ic(c, q=0): bolo(c, 0, .42, .92, q)
# ---------------------------------------------------------------- display over the doors
def visor(Q, q, txt, seta_=1, z0=0., cor='#FF7A4E', y=None, tam=.19):
    """red floor number on the display; seta_ 1 up, -1 down, 0 none. z0 = height of the car floor"""
    P = (VISOR[0], VISOR[1] if y is None else y, VISOR[2] + z0); escrito(Q, q, (P[0] + (.075 if seta_ else 0), P[1], P[2]), str(txt), tam, cor, frente=.05)
    if seta_: u = .012 * ((q // 4) % 3) * seta_; parede(Q, q, (P[0] - .185, P[1], P[2] + u), 1., lambda c: c.drawPath(pol([(-.062, .050 * seta_), (.062, .050 * seta_), (0, -.062 * seta_)]), F(cor)), (-.12, .12, -.12, .12), vol=False, frente=.05)
def andar_pintado(Q, q, P, txt, tam=.75, cor='#F6BE2A'): escrito(Q, q, P, txt, tam, cor, frente=.15)
def cone_luz(Q, q, P, r, cor='#FFC24A', a=.8):
    p, z, f = proj(q, P); k = f / z * r; Q.pinta(lambda c: c.drawPath(el(float(p[0]), float(p[1]), k, k), F(cor, 1, gr(tuple(map(float, p)), float(k), [('#FFF4D0', a), (cor, a * .5), (cor, 0.)], None))))
def faiscas(Q, q, P, q0, q1, n=5, seed=0, v=(1.2, 3.4), dirs=(0, 6.28), g=6., vida=13, tam=.022, prof=.0):
    """sparks thrown from a world point between q0 and q1 (streaks that fall)"""
    L = []; 
    for a in range(max(q0, q - vida), min(q, q1) + 1):
        r = random.Random(seed * 997 + a)
        for j in range(n):
            t = (q - a) / 30.; an = r.uniform(*dirs); sp = r.uniform(*v); w = lambda u: np.array(P(a) if callable(P) else P, float) + [math.cos(an) * sp * u, r.uniform(-1, .2) * 0 - .5 * sp * u, math.sin(an) * sp * u - .5 * g * u * u]; p, z, f = proj(q, w(t)); p2, z2, _ = proj(q, w(max(0, t - .030)))
            if z > .25 and z2 > .25: L.append((p2, p, f / z * tam * (1 - t * 30 / (vida + 1))))
    Q.pinta(lambda c: [(c.drawLine(float(a[0]), float(a[1]), float(b[0]), float(b[1]), S(max(1.5, w * 2.2), '#FF8A1E', .55)), c.drawLine(float(a[0]), float(a[1]), float(b[0]), float(b[1]), S(max(1., w), '#FFF2B0'))) for a, b, w in L])
def linhas_v(Q, q, X, y, z0, z1, n=9, seed=1, vel=.5, cor='#FFFFFF', a=.35, sobe=-1):
    """speed lines rushing past, vertical in the world"""
    r = random.Random(seed); L = []; h = z1 - z0
    for j in range(n):
        x = r.uniform(*X); z = z0 + (r.uniform(0, h) + sobe * vel * q * r.uniform(.8, 1.3)) % h; c_ = r.uniform(.35, .9); a_, za, f = proj(q, (x, y, z)); b_, zb, _ = proj(q, (x, y, z + c_)); L.append((a_, b_, f / max(za, .3) * .010 * r.uniform(.5, 1.4), min(1, (z - z0) * 2, (z1 - z) * 2))) if za > .4 and zb > .4 else None
    Q.pinta(lambda c: [c.drawLine(float(p[0]), float(p[1]), float(s[0]), float(s[1]), S(w, cor, a * max(0, k))) for p, s, w, k in L])
def barra(c, s, larg=1.75, n=3, y=None):
    """barbell across the shoulders, seen from the front (use as tras= or frente=)"""
    a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; u = (b - a) / (np.hypot(*(b - a)) + 1e-6); c.save(); c.translate(float(m[0]), float(m[1])); c.rotate(math.degrees(math.atan2(u[1], u[0]))); c.drawLine(-larg, 0, larg, 0, S(.095)); c.drawLine(-larg, 0, larg, 0, S(.05, '#D8DEEA'))
    for s_ in (-1, 1):
        for i in range(n):
            x = s_ * (larg * .62 + i * .17); R_ = (.56, .46, .34)[i]; g = ret(x - .075, -R_, x + .075, R_, .05); c.drawPath(g, F(('#3A72C8', '#F2B42A', '#E2403E')[i], 1, gl((x - .08, 0), (x + .08, 0), [('#7AAAF0', '#FFE08A', '#FF8A7A')[i], ('#3A72C8', '#F2B42A', '#E2403E')[i], ('#22488A', '#A87414', '#8A1E28')[i]], None))); c.drawPath(g, S(E))
        g = ret(s_ * larg - .07, -.09, s_ * larg + .07, .09, .03); c.drawPath(g, F('#98A2B4')); c.drawPath(g, S(E * .8))
    c.restore()
def rotulo(Q, q, P, txt, q0, q1, t=100, cor='#FFD23E'): numero(Q, q, P, q0, txt, t, cor, q1)
def barra_ponta(c, s, lado='D'):
    """barbell carried on one shoulder, seen from its end: round plates"""
    x, y = mao_de(s, lado); y -= .16
    for r, cr in ((.56, ('#7AAAF0', '#3A72C8', '#22488A')), (.40, ('#FFE08A', '#F2B42A', '#A87414')), (.25, ('#FF8A7A', '#E2403E', '#8A1E28'))): c.drawPath(el(x, y, r, r), F(cr[1], 1, gl((x - r, y - r), (x + r, y + r), list(cr), None))); c.drawPath(el(x, y, r, r), S(E))
    c.drawPath(el(x, y, .09, .09), F('#D8DEEA')); c.drawPath(el(x, y, .09, .09), S(E * .8))
def grito_t(Q, q, P, q0, q1, txt, t=120, cor='#FFD23E', bal=6.):
    """shouted sound word at a world point: pops, wobbles, stays inside the screen"""
    if not q0 <= q < q1: return
    p, z, f = proj(q, P); k = salta(q - q0, .8, .38, .6) * min(1, (q1 - q) / 4.); X = cabe(float(p[0]), txt, t * k) if k > .1 else float(p[0]); Q.pinta(lambda c: (c.save(), c.translate(X, float(np.clip(p[1], 190, 1250))), c.scale(k, k), c.rotate(bal * math.sin((q - q0) * .5) * math.exp(-(q - q0) * .10) - 4), letra(c, txt, 0, 0, t, cor), c.restore()))
