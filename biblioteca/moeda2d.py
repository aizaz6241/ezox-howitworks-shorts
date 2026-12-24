# moeda2d.py : barber, king with big ears, baker, mint girl, old man with a beard, burglar; razor, coin in the hand, curls of silver, giant thumb, silver ghost, stink lines, newspaper, silver spoon
from navio2d import *
import objetos as OB
# ---------------------------------------------------------------- cast
def jaleco(c, w, h, t, k):
    """barber's white tunic: red trim, side buttons, comb in the pocket, bow tie"""
    a, b = w; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.3), F('#FFFFFF', 1, gl((-b, 0), (b, 0), ['#FFFFFF', '#F6F3F2', '#D6CEDA'], None))); x = t * .6; [c.drawLine(-b * 1.3, y * h, b * 1.3, (y + .01) * h, S(.075, '#E8432E')) for y in (.90,)]
    if k: return
    c.drawPath(cur([(x + .13, -.05), (x + .15, .3 * h), (x + .15, h)]), S(.040, '#E8432E')); [botao(c, x + .20, y * h, .020, '#FFC83E') for y in (.20, .40, .60)]; g = ret(x - .24, .34 * h, x - .06, .54 * h, .015); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.016)); q = ret(x - .21, .22 * h, x - .16, .40 * h, .01); c.drawPath(q, F('#3E7AD8')); c.drawPath(q, S(.012)); [c.drawLine(x - .16, y * h, x - .13, y * h, S(.012, '#3E7AD8')) for y in (.24, .27, .30, .33)]; _gravata_b(c, t)
def _gravata_b(c, t): import carro2d; carro2d._gravata(c, t, '#E8432E', .035, 1.25)
def manto(c, w, h, t, k):
    """king's red robe with an ermine collar and a gold chain"""
    a, b = w; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.3), F('#C8202E', 1, gl((-b, 0), (b, 0), ['#F0505A', '#C8202E', '#A01424', '#6A0A18'], None))); x = t * .6
    if not k: q = ret(x - .11, 0, x + .11, h * 1.2); c.drawPath(q, F('#FFFFFF')); c.drawPath(q, S(.016)); [c.drawPath(el(x + dx, y * h, .014, .024), F('#2A2430')) for y, dx in ((.42, -.05), (.55, .05), (.68, -.05), (.80, .05), (.93, -.05))]
    g = pol([(-b * 1.3, -.2), (b * 1.3, -.2), (b * 1.2, .20 * h), (x + .18, .34 * h), (x, .38 * h), (x - .18, .34 * h), (-b * 1.2, .20 * h)]); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.020)); [c.drawPath(el(u, v * h, .014, .024), F('#2A2430')) for u, v in ((-.26, .10), (-.12, .20), (.04, .10), (.16, .22), (.28, .09))]
    if not k: c.drawPath(cur([(-.26, .02), (x, .30 * h), (.26, .02)]), S(.045)); c.drawPath(cur([(-.26, .02), (x, .30 * h), (.26, .02)]), S(.026, '#FFC83E')); c.drawPath(el(x, .33 * h, .05, .05), F('#3E8AE8')); c.drawPath(el(x, .33 * h, .05, .05), S(.018, '#8A5A0A'))
def coroa_h(c, p):
    tau = math.radians(12 + (p.hp or 0)); h = .34; n = 5; yaw = (p.vira or 0) * 160; P = []
    for i in range(41): f = math.radians(-90 + 180 * i / 40); u = (i / 40 * 4) % 1; top = -h * (.52 + .48 * abs(1 - 2 * u)); P.append((.46 * math.sin(f), top + .46 * math.cos(f) * math.sin(tau) * .5))
    Bx = anel(.43, .02, tau, 30, -90, 90); q = pol(np.vstack([np.array(P), Bx[::-1]])); c.drawPath(q, F('#F2B62E', 1, gl((-.45, 0), (.45, 0), ['#FFF0A0', '#FFC83E', '#D8901A', '#A8680E'], None))); c.drawPath(q, S(E))
    for i in range(5): f = math.radians(-90 + 45 * i); X, Y = .46 * math.sin(f), -h + .46 * math.cos(f) * math.sin(tau) * .5; c.drawPath(el(X, Y - .02, .045, .045), F('#FFE58A')); c.drawPath(el(X, Y - .02, .045, .045), S(.018))
    for i, cr in ((-1, '#3E8AE8'), (0, '#E8322E'), (1, '#3EB86A')): a = math.radians(i * 48 + yaw); X, Y = .435 * math.sin(a), -.05 + .43 * math.cos(a) * math.sin(tau); c.drawPath(el(X, Y, .042, .050), F(cr)); c.drawPath(el(X, Y, .042, .050), S(.016))
def chef_h(c, p):
    x = (p.vira or 0) * .4; q = cur([(-.36, -.02), (-.50, -.26), (-.34, -.46), (-.10, -.42), (.06, -.56), (.28, -.44), (.48, -.30), (.38, -.02)], True, .8); c.drawPath(q, F('#FFFFFF', 1, gl((-.5, 0), (.5, 0), ['#FFFFFF', '#F6F2F4', '#CFC6D4'], None))); c.drawPath(q, S(E)); q = solido([(.425, .05), (.43, -.10)], math.radians(12 + (p.hp or 0))); c.drawPath(q, F('#FFFFFF', 1, gl((-.45, 0), (.45, 0), ['#FFFFFF', '#F4F0F2', '#D0C8D6'], None))); c.drawPath(q, S(E)); [c.drawPath(cur([(u + x, -.12), (u * 1.1 + x, -.30)]), S(.018, '#B8AEC0')) for u in (-.2, 0, .2)]
def coque_oc(c, p):
    """hair bun with goggles pushed up"""
    q = el(.02, -.50, .17, .15); c.drawPath(q, F('#D8602A')); c.drawPath(q, S(E * .8)); c.drawPath(cur([(-.08, -.54), (.02, -.49), (.12, -.55)]), S(.016, '#8A3414')); import navio2d; navio2d._oculos(c, p, y=-.245)
def gorro_l(c, p):
    """burglar: black beanie and eye mask"""
    m, n = (p.vira or 0), (p.sobe or 0); q = solido([(.45, .02), (.44, -.10), (.36, -.24), (.18, -.31), (.02, -.32)], math.radians(12 + (p.hp or 0))); c.drawPath(q, F('#2E2C3A', 1, gl((-.45, 0), (.45, 0), ['#5A566C', '#2E2C3A', '#1A1822'], None))); c.drawPath(q, S(E)); c.drawPath(pol(anel(.455, .0, math.radians(12), 30, -88, 88), False), S(.10)); c.drawPath(pol(anel(.455, .0, math.radians(12), 30, -88, 88), False), S(.070, '#4A465C'))
B.HAT.update(coroa=coroa_h, chef=chef_h, coque_oc=coque_oc, gorro_l=gorro_l); B.YH.update(coroa=-.30, chef=-.33, coque_oc=0., gorro_l=-.27)
def listrado(c, w, h, t, k): c.drawPath(ret(-w[1] * 1.2, -.35, w[1] * 1.2, h * 1.3), F('#FFFFFF')); [c.drawLine(-w[1] * 1.3, y, w[1] * 1.3, y + .01, S(.085, '#2E2C3A')) for y in np.arange(-.02, h * 1.2, .18)]
def avental_p(c, w, h, t, k):
    """baker: striped shirt under a white apron"""
    a, b = w; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.3), F('#8AC4E8')); [c.drawLine(u, -.2, u * 1.08, h * 1.2, S(.022, '#FFFFFF')) for u in np.arange(-.44, .46, .09)]; x = t * .6
    if k: c.drawLine(-b * 1.3, .55 * h, b * 1.3, .55 * h, S(.05, '#FFFFFF')); return
    q = pol([(x - .19, .10), (x + .19, .10), (x + .22, .48 * h), (b * 1.2, .52 * h), (b * 1.2, h * 1.2), (-b * 1.2, h * 1.2), (-b * 1.2, .52 * h), (x - .22, .48 * h)]); c.drawPath(q, F('#FFFFFF')); c.drawPath(q, S(.020)); [c.drawLine(x + s * .17, .11, x + s * .20, -.1, S(.030)) for s in (-1, 1)]; g = ret(x - .12, .62 * h, x + .12, .78 * h, .02); c.drawPath(g, S(.014, '#A79CAE'))
def couro_a(c, w, h, t, k):
    """mint girl: green dress, leather apron"""
    vestido(c, w, h, t, k, ('#6CD8B8', '#2EA88A', '#1E8068', '#0E4C3C')); a, b = w; x = t * .6
    if k: return
    q = pol([(x - .15, .14), (x + .15, .14), (x + .22, .45 * h), (x + .27, 1.1 * h), (x - .27, 1.1 * h), (x - .22, .45 * h)]); c.drawPath(q, F('#A8683A', 1, gl((-b, 0), (b, 0), ['#C88A54', '#A8683A', '#7A4522'], None))); c.drawPath(q, S(.020)); g = ret(x - .11, .56 * h, x + .11, .72 * h, .02); c.drawPath(g, S(.016, '#5E3418')); [c.drawLine(x + s * .13, .15, x + s * .16, -.1, S(.026)) for s in (-1, 1)]
EL['barb'] = D(EL['vinc'], roupa=jaleco, bigode=('#C2542A', 1.22, 'guidao'), cab='#D8662E', cab2='#A04418', topo=-.262, w=(.255, .345), h=.97, cabk=.45)
EL['reiz'] = D(EL['juiz'], roupa=manto, chapeu='coroa', bigode=('#FFFFFF', 1.25, 'guidao'), cab='#E8E2E8', cab2='#B8AEBC', w=(.32, .45), h=.98)
EL['pade'] = D(EL['juiz'], roupa=avental_p, chapeu='chef', bigode=('#4A3024', 1.25, 'morsa'), cab='#5A3C2C', cab2='#38241A', w=(.31, .44), h=.96)
EL['moca'] = D(EL['moderna'], roupa=couro_a, chapeu='coque_oc', cab='#D8602A', cab2='#A03E14', topo=-.262, cabk=.6, h=1.15, w=(.215, .34))
EL['ladrao'] = D(EL['marrom'], roupa=listrado, chapeu='gorro_l', cab='#2E2C3A', cab2='#1A1822', h=.92, w=(.25, .32))
EL['barbudo'] = D(EL['velho1'], chapeu='aba', cab='#F1EEEE', cab2='#B8B0BA', bigode=('#FFFFFF', 1.3, 'morsa'))
def orelhas(k=1., mexe=lambda q: 0.):
    """two big ears behind the head"""
    def f(c, s, q):
        p = s.p; x0 = -(p.vira or 0) * .55; c.save(); c.rotate(p.ang or 0)
        for sg in (-1, 1):
            c.save(); c.translate(x0 + sg * .50, .04 + (p.sobe or 0) * .5); c.rotate(sg * (8 + 16 * mexe(q))); g = el(sg * .10 * k, 0, .20 * k, .27 * k); c.drawPath(g, F('#FFF6F2', 1, gl((-.2, 0), (.2, 0), ['#FFFFFF', '#F0DCE0'], None))); c.drawPath(g, S(E)); c.drawPath(cur([(sg * .02, -.14 * k), (sg * .19 * k, -.08 * k), (sg * .18 * k, .08 * k), (sg * .05, .14 * k)]), S(.026, '#D88A96')); c.restore()
        c.restore()
    return f
def mascara_l(c, s, q):
    """burglar's eye mask with holes"""
    p = s.p; m = (p.vira or 0); y = .035 + (p.sobe or 0); sep = .262 * (1 - .55 * abs(m)); c.save(); c.rotate(p.ang or 0); g = cur([(-.47, y - .06), (m - .15, y - .13), (m, y - .09), (m + .15, y - .13), (.47, y - .06), (.46, y + .07), (m + .15, y + .13), (m, y + .07), (m - .15, y + .13), (-.46, y + .07)], True, .7); h = skia.Path(g); h.setFillType(skia.PathFillType.kEvenOdd)
    for s_ in (-1, 1): h.addOval(skia.Rect.MakeLTRB(m + s_ * sep / 2 - .092, y - .092, m + s_ * sep / 2 + .092, y + .092))
    c.drawPath(h, F('#2E2C3A')); c.drawPath(h, S(.016)); c.restore()
def barbao(c, s, q):
    """huge white beard down to the belly"""
    p = s.p; x = (p.vira or 0) * 1.1; b = .03 * math.sin(q * .5); g = cur([(-.46, .08), (-.20 + x, .16), (x, .12), (.20 + x, .16), (.46, .08), (.60, .60), (.52 + b, 1.15), (.24, 1.50), (.0 + b, 1.66), (-.26, 1.48), (-.54 + b, 1.12), (-.60, .60)], True, .8); c.drawPath(g, F('#FFFFFF', 1, gl((-.5, 0), (.5, .9), ['#FFFFFF', '#F2EEF4', '#C4BACC'], None))); c.drawPath(g, S(E * 1.1)); [c.drawPath(cur([(u, .42 + abs(u) * .3), (u * 1.1 + .03, .8), (u * .9, 1.2 - abs(u) * .4)]), S(.022, '#B8AEC2')) for u in (-.36, -.2, -.04, .14, .3)]; boca(c, (p.cara or {}).get('b', 'reta'), x, .26, 1.)
# ---------------------------------------------------------------- hand props
def navalha(lado='D', ang=lambda q: 0., k=1., quando=lambda q: True, cabo=150):
    """open razor; ang = direction of the blade in degrees (0 = right, -90 = up)"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); c.save(); c.translate(x, y); c.rotate(ang(q)); c.scale(k, k); c.save(); c.rotate(cabo); g = ret(-.04, -.055, .62, .055, .05); c.drawPath(g, F('#C8302E', 1, gl((0, -.05), (0, .05), ['#F2706A', '#A81E24'], None))); c.drawPath(g, S(.032)); [c.drawPath(el(u, 0, .018, .018), F('#FFC83E')) for u in (.05, .55)]; c.restore()
        g = pol([(-.02, -.045), (.14, -.05), (.18, -.105), (.72, -.105), (.76, -.06), (.76, .085), (.20, .085), (.13, .04), (-.02, .04)]); c.drawPath(g, F('#E8F0F8', 1, gl((0, -.1), (0, .09), ['#8A98AE', '#E4ECF6', '#FFFFFF'], None))); c.drawPath(g, S(.030)); c.drawLine(.22, .055, .73, .055, S(.012, '#8A98AE')); c.drawPath(el(.02, 0, .045, .045), F('#FFC83E')); c.drawPath(el(.02, 0, .045, .045), S(.018)); c.restore()
    return f
def rei_m(c, r, R=1., linhas=False, g=1.):
    """the coin in 2D, radius r at the origin; R < 1 = shaved; g = turn (1 = seen from the front)"""
    c.save(); c.scale(max(.10, abs(g)) * r, r)
    if linhas:
        P = [((1.045 if i % 2 == 0 else .985) * math.cos(i * math.pi / 36), (1.045 if i % 2 == 0 else .985) * math.sin(i * math.pi / 36)) for i in range(72)]; q = pol(P); c.drawPath(q, S(.11)); c.drawPath(q, F('#F4F8FF'))
    b = el(0, 0, R, R); c.drawPath(b, F('#AEBBD0', 1, gl((-.8, -.9), (.8, .9), ['#F4F8FF', '#B4C0D4', '#7886A0'], None))); c.drawPath(b, S(.09)); c.save(); c.clipPath(b, doAntiAlias=True); W = .055; cl = '#EEF3FB'
    if R > .94: c.drawPath(el(0, 0, .86, .86), S(.035, '#6E7C96'))
    for s in (-1, 1): e_ = el(s * .56, .0, .19, .25); c.drawPath(e_, F(cl)); c.drawPath(e_, S(W)); c.drawPath(el(s * .58, .0, .08, .14), S(.03, '#6E7C96'))
    h = el(0, .06, .50, .54); c.drawPath(h, F(cl)); c.drawPath(h, S(W)); k = pol([(-.47, -.26), (-.56, -.74), (-.28, -.50), (0, -.82), (.28, -.50), (.56, -.74), (.47, -.26)]); c.drawPath(k, F('#DCE5F2')); c.drawPath(k, S(W))
    for s in (-1, 1): c.drawPath(el(s * .18, -.04, .055, .080), F(TR)); c.drawLine(s * .08, -.17, s * .29, -.18, S(.05)); c.drawPath(cur([(s * .02, .20), (s * .16, .24), (s * .33, .10)]), S(.085)); c.drawPath(cur([(s * .02, .20), (s * .16, .24), (s * .33, .10)]), S(.045, '#FFFFFF'))
    c.drawPath(cur([(-.10, .34), (0, .37), (.10, .34)]), S(.04)); c.restore(); c.drawPath(b, S(.075)); c.drawPath(cur([(-R * .70, -R * .44), (-R * .50, -R * .66), (-R * .24, -R * .79)]), S(.06, '#FFFFFF', .9)); c.restore()
def mao_moeda(r=.24, lado='D', R=1., linhas=False, quando=lambda q: True, dy=-.22, gira=lambda q: 1.):
    def f(c, s, q):
        if quando(q): x, y = mao_de(s, lado); c.save(); c.translate(x, y + dy * r / .24); rei_m(c, r, R(q) if callable(R) else R, linhas, gira(q)); c.restore()
    return f
def junto(*L_): return lambda c, s, q: [f and f(c, s, q) for f in L_]
def colher(lado='D', ang=lambda q: -20.):
    """giant silver spoon"""
    def f(c, s, q):
        x, y = mao_de(s, lado); c.save(); c.translate(x, y); c.rotate(ang(q)); c.drawLine(-.40, 0, .62, 0, S(.12)); c.drawLine(-.40, 0, .62, 0, S(.066, '#DCE6F4')); g = el(.88, 0, .32, .21); c.drawPath(g, F('#DCE6F4', 1, gl((.88, -.2), (.88, .2), ['#FFFFFF', '#8E9CB4'], None))); c.drawPath(g, S(E * 1.1)); g = el(.90, .0, .22, .13); c.drawPath(g, F('#9AA8C0')); c.restore()
    return f
def jornal(c, s, q):
    """open newspaper held with both hands"""
    a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; c.save(); c.translate(float(m[0]), float(m[1]) - .14); W_, H_ = .56, .36
    for sg in (-1, 1): g = pol([(0, -H_ + .04), (sg * W_, -H_ - .02), (sg * W_, H_ - .02), (0, H_ + .05)]); c.drawPath(g, F('#FFFDF4' if sg < 0 else '#EFE9DE')); c.drawPath(g, S(.034)); [c.drawLine(sg * .08, v, sg * (W_ - .08), v - .01, S(.020, '#9A92A0')) for v in np.arange(-.10, .30, .08)]
    letra_m(c, 'NEWS', -.29, -.22, .135, '#2A2632', esp=0); g = ret(.10, -.28, .46, -.14, .01); c.drawPath(g, F('#8AA4C8')); c.restore()
def esfregao(c, s, q): pass
# ---------------------------------------------------------------- effects
def raspas(Q, q, P, q0, q1, tam=1., seed=0, passo=2, vento=0.):
    """thin silver curls that fall from a world point (or function of q)"""
    if q < q0: return
    L = []
    for a in range(q0, min(q, q1) + 1, passo):
        r = random.Random(a * 7 + seed); t = (q - a) / 30.; p0 = np.array(P(a) if callable(P) else P, float); w = p0 + np.array([r.uniform(-.6, .6) + vento, r.uniform(-.7, -.1), r.uniform(.2, 1.1)]) * t * tam + np.array([0, 0, -4.2 * t * t])
        if t > .75: continue
        p, z, f = proj(q, w)
        if z > .3: L.append((float(p[0]), float(p[1]), f / z * .040 * tam * r.uniform(.7, 1.4), r.uniform(0, 360) + q * r.uniform(-22, 22)))
    def f_(c):
        for x, y, k, an in L: c.save(); c.translate(x, y); c.rotate(an); c.scale(k, k); g = cur([(-1.1, .3), (-.7, -.7), (.2, -.9), (.9, -.1), (.4, .7), (-.3, .4), (-.1, -.2)]); c.drawPath(g, S(.75, '#2A3040')); c.drawPath(g, S(.40, '#FFFFFF')); c.restore()
    Q.pinta(f_)
def polegar(Q, q, P, U, ang=0., nome=None):
    """giant hand from the side: closed fist and a thumb whose nail touches the world point P. ang = degrees the hand leans"""
    p, z, f = proj(q, P); k = f / z * U
    def f_(c):
        c.save(); c.translate(float(p[0]), float(p[1])); c.rotate(ang); c.scale(k, k); W = .075
        g = cur([(.62, -1.10), (1.30, -1.30), (2.1, -1.35), (3.4, -1.7), (3.6, -.3), (2.2, .05), (1.55, .22), (.95, .20), (.62, -.10), (.50, -.60)], True, .8); c.drawPath(g, F('#F6C8A2', 1, gl((.5, -1.3), (1.8, .3), ['#FFE2C6', '#F2B98E', '#C8805A'], None))); c.drawPath(g, S(W))
        for i in range(3): y = -.36 + i * .20; c.drawPath(cur([(.60 + .03 * i, y), (.86, y + .03), (1.16, y - .02)]), S(.040, '#B06A48'))
        t = cur([(1.25, -1.28), (.70, -1.22), (.28, -.92), (.02, -.50), (-.14, -.10), (-.02, .05), (.18, .02), (.40, -.24), (.66, -.44), (1.05, -.56)], True, .8); c.drawPath(t, S(W * 2)); c.drawPath(t, F('#FFD6B0', 1, gl((-.1, -1.0), (.8, -.2), ['#FFEAD4', '#FBC69A', '#D8926A'], None))); c.drawPath(cur([(1.10, -1.20), (1.0, -.9), (1.08, -.62)]), S(.030, '#C8805A', .7))
        n_ = cur([(-.13, -.08), (-.04, -.36), (.10, -.52), (.20, -.44), (.10, -.18), (.0, .0)], True, .8); c.drawPath(n_, F('#FFF2EA')); c.drawPath(n_, S(.034, '#B06A48')); c.drawPath(cur([(.47, -.86), (.56, -.74), (.58, -.60)]), S(.030, '#C8805A')); c.restore()
    Q.pinta(f_)
def fantasma(Q, q, P, q0, q1, U=.3):
    """silver ghost that floats out of a coin and leaves"""
    if not q0 <= q < q1: return
    t = (q - q0) / float(q1 - q0); w = np.array(P, float) + [.16 * math.sin(t * 5), 0, .62 * t]; p, z, f = proj(q, w); k = f / z * U * min(1, t * 6 + .2); al = min(1, (1 - t) * 3.5)
    def f_(c):
        c.save(); c.translate(float(p[0]), float(p[1])); c.rotate(8 * math.sin(q * .3)); c.scale(k, k); b = [math.sin(q * .5 + i) * .06 for i in range(5)]; g = cur([(-.55, .80 + b[0]), (-.60, 0), (-.45, -.60), (0, -.85), (.45, -.60), (.60, 0), (.55, .80 + b[1]), (.30, .62 + b[2]), (.02, .84 + b[3]), (-.28, .62 + b[4])], True, .8); c.drawPath(g, S(.17)); c.drawPath(g, F('#E8F0FA', 1, gl((-.5, -.8), (.5, .7), ['#FFFFFF', '#DDE7F4', '#94A4BE'], None)))
        [c.drawPath(el(s * .19, -.22, .085, .125), F(TR)) for s in (-1, 1)]; c.drawPath(el(0, .10, .09, .07), F(TR)); [c.drawPath(cur([(s * .56, -.05), (s * .86, -.25 + .1 * math.sin(q * .6)), (s * .92, -.45 + .1 * math.sin(q * .6))]), S(.17)) for s in (-1, 1)]; [c.drawPath(cur([(s * .56, -.05), (s * .86, -.25 + .1 * math.sin(q * .6)), (s * .92, -.45 + .1 * math.sin(q * .6))]), S(.09, '#F4F8FF')) for s in (-1, 1)]; c.restore()
    Q.pinta(f_, alfa=al)
def fedor(Q, q, P, q0, q1, tam=.5, cor='#8ACB3E', n=3):
    """green stink lines rising from a world point"""
    if not q0 <= q < q1: return
    p, z, f = proj(q, P(q) if callable(P) else P); k = f / z * tam; al = min(1, (q - q0 + 1) / 5., (q1 - q) / 4.)
    def f_(c):
        for i in range(n): x = float(p[0]) + (i - (n - 1) / 2) * k * .55; L_ = [(x + k * .13 * math.sin(j * 1.25 + q * .35 + i), float(p[1]) - k * (.15 + j * .17) - k * .1 * math.sin(q * .2 + i)) for j in range(7)]; g = cur(L_); c.drawPath(g, S(k * .17, '#1A2A10')); c.drawPath(g, S(k * .10, cor))
    Q.pinta(f_, alfa=al)
def raios(Q, q, P, r, cor='#FFE9A0', alfa=.45, n=12):
    """turning light rays behind something holy"""
    p, z, f = proj(q, P); k = f / z * r
    def f_(c):
        for i in range(n): a = i * 2 * math.pi / n + q * .02; b = .13; c.drawPath(pol([(float(p[0]), float(p[1])), (float(p[0]) + k * math.cos(a - b), float(p[1]) + k * math.sin(a - b)), (float(p[0]) + k * math.cos(a + b), float(p[1]) + k * math.sin(a + b))]), F(cor, 1, gr(tuple(map(float, p)), k, [(cor, 1.), (cor, 0.)], None)))
    return f_, alfa, z
def som_dedo(Q, q, P, q0, q1):
    """little 'zip' ticks that jump from a point"""
    if not q0 <= q < q1: return
    p, z, f = proj(q, P); Q.pinta(lambda c: [(c.drawLine(float(p[0]) + 26 * math.cos(a), float(p[1]) + 26 * math.sin(a), float(p[0]) + (62 + 14 * math.sin(q * 2 + i)) * math.cos(a), float(p[1]) + (62 + 14 * math.sin(q * 2 + i)) * math.sin(a), S(18)), c.drawLine(float(p[0]) + 26 * math.cos(a), float(p[1]) + 26 * math.sin(a), float(p[0]) + (62 + 14 * math.sin(q * 2 + i)) * math.cos(a), float(p[1]) + (62 + 14 * math.sin(q * 2 + i)) * math.sin(a), S(9, '#FFD23E'))) for i, a in enumerate((-2.6, -2.1, -1.6))])
