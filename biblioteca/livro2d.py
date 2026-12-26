# livro2d.py : people of the night flight (reader with glasses, boy dressed as a pirate, grandma in a blinking Christmas sweater, butler) and light that falls on 2D people; toy sword that lights up, book in the hands, phone lamp, glow stick, eyes in the dark, hypnotised eyes, eye patch that flips up
from lixeira2d import *
from aviao2d import Ator, senta, farda_f, bandeja, zzz, _H, frio, balao
from cidade2d import vaca
from escada2d import cintila
from elevador2d import grito_t
from hotel2d import junta
from dedo2d import POVO
from livro_medidas import *
from fx import rgb
from ator import CTX
import bonecos as _B
NOITE = (.56, .59, .86)
# ---------------------------------------------------------------- light on people
def tom(nivel, noite=NOITE, brilho=(0, 0, 0)):
    """tint of a person: nivel 0 = night .. 1 = lights on, brilho = coloured light added"""
    n = np.array(noite, np.float32); return tuple(np.clip(n + (1 - n) * nivel + np.array(brilho, np.float32), 0, 1.12))
def pinta_luz(Q, q, T, f, frente=.10):
    """people from far to near, each one tinted by f(actor) = (r, g, b). A tuple (point, function) is drawn in between"""
    L = []; am = CTX['tons'].get('amb')
    for a in T:
        if isinstance(a, tuple): L.append((-proj(q, a[0])[1], len(L), a[1], a[0])); continue
        i = int(np.clip(q - a.q0, 0, a.n - 1)); W = a.W[i] + (np.array(a.base(q), float) if a.base else 0); L.append((-proj(q, W)[1], len(L), a, W))
    for _, _, a, W in sorted(L, key=lambda x: x[:2]):
        if hasattr(a, 'desenha'): CTX['tons']['amb'] = f(a); a.desenha(Q, q, frente=frente)
        else: CTX['tons']['amb'] = f(None); a()
    CTX['tons']['amb'] = am or (1, 1, 1)
def na_cabeca(s, x, y):
    """screen point of (x, y) in head units (origin = middle of the head, turned with it)"""
    a = math.radians(s.p.ang or 0); return s.m.p0 + s.m.M @ (s.Hc + np.array([x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)]))
def olhos_px(s): p = s.p; m = p.vira or 0; sp = .262 * (1 - .55 * abs(m)); return [(m + sg * sp / 2, .035 + (p.sobe or 0)) for sg in (-1, 1)]
def olhos_escuro(Q, q, s, g=(0, 0), pu=.030, pisca=(), alfa=1., so=None):
    """only the white eyes of an actor, shining in the dark (call after drawing him)"""
    if s.p.costas or s.p.nuca: return
    k = s.m.D; f = min([abs(q - a) for a in pisca] or [9]); ab = .12 if f == 0 else .5 if f == 1 else 1.
    def fn(c):
        for i, (x, y) in enumerate(olhos_px(s)):
            if so is not None and i != so: continue
            p = na_cabeca(s, x, y); c.save(); c.translate(float(p[0]), float(p[1])); c.rotate(s.p.ang or 0); c.scale(k, k * ab); c.drawPath(el(0, 0, .112, .112), F('#F4F8FF')); c.drawPath(el(g[0] * .045, g[1] * .045, pu, pu), F('#1A1626')); c.drawPath(el(g[0] * .045 - pu * .35, g[1] * .045 - pu * .4, pu * .28, pu * .28), F('#FFFFFF')); c.restore()
    Q.pinta(fn, alfa=alfa)
def halo(Q, q, P, r, cor, f):
    """soft glow round a world point, r in metres"""
    p, z, fo = proj(q, P)
    if z > .25 and f > .01: Q.brilho(float(p[0]), float(p[1]), fo / z * r, cor, f)
# ---------------------------------------------------------------- clothes
def cardiga(c, w, h, t, k):
    """mustard cardigan, white shirt, red bow tie"""
    a, b = w; C = ('#FFCF6A', '#F2A52E', '#CC7E1C', '#7A430C'); c.drawPath(ret(-b * 1.3, -.4, b * 1.3, h * 1.3), F('#FFFFFF', 1, gl((-b, 0), (b, 0), ['#FFFFFF', '#F2EEF4', '#CFC6D6'], None))); x = t * .6
    if k: c.drawPath(ret(-b * 1.3, -.4, b * 1.3, h * 1.3), F(C[1], 1, gl((-b, 0), (b, 0), list(C), None))); [c.drawLine(-b * 1.3, y * h, b * 1.3, y * h, S(.014, C[2], .7)) for y in np.arange(.1, 1.1, .13)]; return
    for s in (-1, 1):
        q = pol([(x + s * .14, -.12), (s * b * 1.4, -.12), (s * b * 1.4, h * 1.25), (x + s * .015, h * 1.25), (x + s * .015, .56 * h)]); c.drawPath(q, F(C[1], 1, gl((-b, 0), (b, 0), list(C), None))); c.save(); c.clipPath(q, doAntiAlias=True); [c.drawLine(-b * 1.4, y * h, b * 1.4, y * h, S(.012, C[2], .55)) for y in np.arange(.1, 1.2, .11)]; c.restore(); c.drawPath(q, S(.018)); c.drawPath(pol([(x + s * .14, -.10), (x + s * .03, .56 * h), (x + s * .03, h * 1.2)], False), S(.040, C[3])); c.drawPath(pol([(x + s * .14, -.10), (x + s * .03, .56 * h), (x + s * .03, h * 1.2)], False), S(.022, C[0]))
    [botao(c, x + .055, y * h, .018, '#7A430C') for y in (.68, .84)]
    for s in (-1, 1): q = cur([(x, .045), (x + s * .13, -.030), (x + s * .15, .05), (x + s * .13, .125)], True, .5); c.drawPath(q, F('#E2343E')); c.drawPath(q, S(.016))
    c.drawPath(el(x, .046, .030, .036), F('#B8202E')); c.drawPath(el(x, .046, .030, .036), S(.014))
LAMPS = ('#FF4A4A', '#FFE04A', '#5AE06A', '#5AB8FF', '#FF8AE0')
def sueter(c, w, h, t, k):
    """red Christmas sweater with a tree and bulbs that blink"""
    a, b = w; C = ('#F25A5A', '#CE2A36', '#A21C2C', '#5E0E1C'); c.drawPath(ret(-b * 1.4, -.4, b * 1.4, h * 1.3), F(C[1], 1, gl((-b, 0), (b, 0), list(C), None))); x = t * .7; q = CTX.get('q', 0)
    for y in (.20, .92): c.drawLine(-b * 1.4, y * h, b * 1.4, y * h, S(.075, '#FFF4E8')); [c.drawPath(pol([(u, y * h - .032), (u + .036, y * h + .03), (u - .036, y * h + .03)]), F('#2E8A4A')) for u in np.arange(-b * 1.2, b * 1.3, .095)]
    if not k:
        for i, (y, r) in enumerate(((.42, .13), (.56, .18), (.71, .23))): g = pol([(x, (y - .13) * h), (x + r, y * h + .03), (x - r, y * h + .03)]); c.drawPath(g, F('#3AA85A')); c.drawPath(g, S(.014))
    P = [(x, .30 * h)] + [(x + u, y * h) for y, us in ((.44, (-.08, .07)), (.58, (-.13, 0, .13)), (.73, (-.18, -.06, .07, .18))) for u in us] + [(u, .10 * h) for u in (-.18, .18)] + [(s * b * .78, y * h) for s in (-1, 1) for y in (.36, .54, .72)]
    for i, (X, Y) in enumerate(P):
        v = plano.pisca(q, i); cr = LAMPS[i % 5] if i else '#FFE04A'; r = .030 if i else .045; c.drawPath(el(X, Y, r * 2.4, r * 2.4), F(cr, .45 * v)); c.drawPath(el(X, Y, r, r), F(cr)); c.drawPath(el(X, Y, r * .55, r * .55), F('#FFFFFF', .25 + .75 * v)); c.drawPath(el(X, Y, r, r), S(.010))
def fraque(c, w, h, t, k):
    """butler: black tailcoat, grey vest, white shirt, black bow tie"""
    a, b = w; C = ('#4E4A5E', '#2A2836', '#1A1824', '#0C0A12'); c.drawPath(ret(-b * 1.3, -.4, b * 1.3, h * 1.3), F('#FFFFFF')); x = t * .6
    if k: c.drawPath(ret(-b * 1.3, -.4, b * 1.3, h * 1.3), F(C[1], 1, gl((-b, 0), (b, 0), list(C), None))); return
    g = pol([(x - .12, .30 * h), (x, .42 * h), (x + .12, .30 * h), (x + .2, h * 1.2), (x - .2, h * 1.2)]); c.drawPath(g, F('#A8ACBC')); c.drawPath(g, S(.014)); [botao(c, x, y * h, .015, '#FFE08A') for y in (.52, .66, .80)]
    for s in (-1, 1): q = pol([(x + s * .10, -.12), (s * b * 1.4, -.12), (s * b * 1.4, h * 1.25), (x + s * .16, h * 1.25), (x + s * .10, .48 * h)]); c.drawPath(q, F(C[1], 1, gl((-b, 0), (b, 0), list(C), None))); c.drawPath(q, S(.016, '#0C0A12')); c.drawPath(pol([(x + s * .10, -.05), (x + s * .20, .10), (x + s * .10, .46 * h)], False), S(.022, '#6A667E')); q = cur([(x, .045), (x + s * .11, -.020), (x + s * .12, .05), (x + s * .11, .105)], True, .5); c.drawPath(q, F('#17141E')); c.drawPath(q, S(.012))
def listrado_p(c, w, h, t, k):
    """little pirate: red and white stripes, dark vest, belt with a gold buckle"""
    c.drawPath(ret(-w[1] * 1.3, -.35, w[1] * 1.3, h * 1.3), F('#FFFFFF')); [c.drawLine(-w[1] * 1.4, y, w[1] * 1.4, y + .01, S(.075, '#E2404A')) for y in np.arange(.02, h * 1.2, .16)]; x = t * .6
    for s in (-1, 1): g = pol([(x + s * .13, -.1), (s * w[1] * 1.4, -.1), (s * w[1] * 1.4, h * .80), (x + s * .10, h * .80)]) if not k else ret(-w[1] * 1.4, -.1, w[1] * 1.4, h * .8); c.drawPath(g, F('#4A3A7E', 1, gl((-w[1], 0), (w[1], 0), ['#7A66B8', '#4A3A7E', '#2A2050'], None))); c.drawPath(g, S(.018))
    c.drawLine(-w[1] * 1.3, .84 * h, w[1] * 1.3, .84 * h, S(.10, '#3A2418'))
    if not k: g = ret(x - .07, .84 * h - .06, x + .07, .84 * h + .06, .02); c.drawPath(g, F('#FFC83E')); c.drawPath(g, S(.016))
EL['leit'] = D(EL['vinc'], roupa=cardiga, cab='#7A4A2E', cab2='#4E2C1A', w=(.265, .345), h=.97, **dict(_H, bigode=('#6A3E26', 1.05, 'morsa')))
EL['pirat'] = D(EL['pal'], roupa=listrado_p, chapeu='lenco_p', cab='#E8A03A', cab2='#A8661C', h=.80, w=(.24, .30))
EL['vovo'] = D(EL['xale'], roupa=sueter, topo=-.25, h=1.20, w=(.25, .40)); EL['vovo2'] = D(EL['xale'], topo=-.25, h=1.20, w=(.25, .40), roupa=lambda *a: vestido(*a, cor=('#B8A0D8', '#8A6EB8', '#6A5094', '#3E2C5E')))
EL['mord'] = D(EL['vinc'], roupa=fraque, cab='#3A3440', cab2='#1E1A24', w=(.25, .32), h=1.0, **dict(_H, bigode=('#2A2430', .8, 'guidao')))
# ---------------------------------------------------------------- worn on the face
def oculos_l(reflexo=lambda q: 0., cor='#7A1E2A'):
    """round reading glasses; reflexo(q) 0..1 = lenses full of light"""
    def f(c, s, q):
        p = s.p
        if p.costas or p.nuca: return
        P = olhos_px(s); c.save(); c.rotate(p.ang or 0); y = P[0][1]; [c.drawLine(P[i][0] + sg * .13, y - .02, sg * .47, y - .05, S(.040, cor)) for i, sg in ((0, -1), (1, 1))]; c.drawLine(P[0][0] + .11, y - .02, P[1][0] - .11, y - .02, S(.036, cor)); r = reflexo(q)
        for x, y in P:
            g = el(x, y, .142, .142); c.drawPath(g, F('#EAF6FF', .10 + .75 * r)); c.drawPath(g, S(.050, '#2A1018')); c.drawPath(g, S(.028, cor)); c.drawPath(cur([(x - .09, y - .03), (x - .06, y - .085), (x + .0, y - .10)]), S(.020, '#FFFFFF', .85))
        c.restore()
    return f
def tapa_o(sobe=lambda q: 0., lado=1, raio_x=lambda q: 0.):
    """black eye patch on one eye (lado +1 = right on the screen); sobe(q) 1 = flipped up to the forehead; raio_x(q) 1 = we see the wide open eye behind it"""
    def f(c, s, q):
        p = s.p
        if p.costas or p.nuca: return
        x, y = olhos_px(s)[(lado + 1) // 2]; u = sobe(q); rx = raio_x(q); Y = y - .30 * u; c.save(); c.rotate(p.ang or 0); L_ = cur([(-.47 * lado, -.20 - .10 * u), (x, Y - .10), (.46 * lado, y - .10 - .14 * u)]); c.drawPath(L_, S(.050)); c.drawPath(L_, S(.026, '#4A4460')); g = cur([(x - .150, Y - .115), (x, Y - .145), (x + .150, Y - .115), (x + .125, Y + .10), (x, Y + .165), (x - .125, Y + .10)], True, .8); c.drawPath(g, F('#2A2638', 1, gl((0, Y - .14), (0, Y + .16), ['#4E4868', '#1C1828'], None)))
        if rx > .02 and u < .1: c.save(); c.clipPath(g, doAntiAlias=True); c.drawPath(g, F('#0E1030', rx)); c.drawPath(el(x, Y + .005, .112, .112), F('#FFFFFF', rx)); c.drawPath(el(x, Y + .005, .072, .072), F('#1A1626', rx)); c.drawPath(el(x - .026, Y - .024, .022, .022), F('#FFFFFF', rx)); c.restore()
        c.drawPath(g, S(.030)); (c.drawPath(cur([(x - .08, Y - .07), (x - .01, Y - .10)]), S(.020, '#9A92B8', .9)) if rx < .5 else None); c.restore()
    return f
def espiral(c, s, q):
    """hypnotised eyes: tiny pupils and turning coloured rings"""
    p = s.p; c.save(); c.rotate(p.ang or 0)
    for i, (x, y) in enumerate(olhos_px(s)):
        c.drawPath(el(x, y, .135, .135), F('#FFFFFF')); c.save(); c.clipPath(el(x, y, .135, .135), doAntiAlias=True)
        for j in range(5): t = ((q * .035 + j / 5.) % 1.); c.drawPath(el(x, y, .015 + .14 * t, .015 + .14 * t), S(.018, LAMPS[(j + i) % 5], .95))
        c.restore(); c.drawPath(el(x, y, .014, .014), F(TR)); c.drawPath(el(x, y, .135, .135), S(.026))
    c.restore()
# ---------------------------------------------------------------- things in the hands
def espada_b(ang, luz_=lambda q: 0., lado='D', comp=1.25, quando=lambda q: True):
    """plastic pirate sword; ang(q) = degrees from straight up (+ = to the right), luz_(q) = glow. The tip and middle are kept in s.lam (screen points)"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); a = ang(q); v = min(1, luz_(q)); L = comp; mx = lambda A, B_: '#%02X%02X%02X' % tuple(int(255 * (p + (r - p) * v)) for p, r in zip(rgb(A), rgb(B_))); c.save(); c.translate(x, y); c.rotate(a)
        g = cur([(-.075, -.14), (-.095, -L * .55), (-.02, -L * .92), (.14, -L * 1.10), (.12, -L * .85), (.105, -L * .5), (.085, -.14)], True, .7); c.drawPath(g, S(.060)); c.drawPath(g, F('#A8C4D8', 1, gl((-.1, 0), (.12, 0), [mx('#D8E8F2', '#FFFFFF'), mx('#9AB6CC', '#A8F6FF'), mx('#7A94AE', '#5AE0FF')], None))); c.drawPath(cur([(.0, -.18), (-.005, -L * .55), (.05, -L * .92)]), S(.030, mx('#C8DCE8', '#FFFFFF')))
        c.drawPath(cur([(-.20, -.10), (0, -.15), (.20, -.10)]), S(.12)); c.drawPath(cur([(-.20, -.10), (0, -.15), (.20, -.10)]), S(.065, '#FFC83E')); c.drawLine(0, -.06, 0, .20, S(.13)); c.drawLine(0, -.06, 0, .18, S(.075, '#E2404A')); c.drawPath(cur([(.18, -.10), (.24, .08), (.06, .20)]), S(.075)); c.drawPath(cur([(.18, -.10), (.24, .08), (.06, .20)]), S(.036, '#FFC83E')); c.restore()
        r = math.radians(a); h = np.array([x, y]); s.lam = [s.m.p0 + s.m.M @ (s.Hc + h + np.array([math.sin(r), -math.cos(r)]) * L * k) for k in (.55, 1.0)]
    return f
def brilho_lam(Q, s, v, cor='#7AF0FF'):
    """glow of the sword (after drawing its owner)"""
    if v > .03 and hasattr(s, 'lam'): [Q.brilho(float(p[0]), float(p[1]), s.m.D * r, cor, f * v) for p, r, f in ((s.lam[0], .85, .75), (s.lam[1], .55, .5), (s.lam[0], 2.2, .28))]
def livro_m(dy=0., k=1., ang=0., fim=False, quando=lambda q: True, so=lambda q: None):
    """open murder mystery held in both hands, we see its cover (use as meio= so the hands lie on it)"""
    def f(c, s, q):
        if not quando(q): return
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); u = so(q); a, b = (a, a + [.50 * k, -.04]) if u == 'E' else (b - [.50 * k, .04], b) if u == 'D' else (a, b); m = (a + b) / 2; an = float(np.clip(math.degrees(math.atan2(b[1] - a[1], max(abs(b[0] - a[0]), .12))), -28, 28)) + (ang(q) if callable(ang) else ang); c.save(); c.translate(float(m[0]), float(m[1]) - .20 * k + dy); c.rotate(an); c.scale(k, k); W, H_ = .46, .60
        for s_ in (-1, 1): g = pol([(0, -H_ / 2 - .015), (s_ * (W - .02), -H_ / 2 - .055), (s_ * (W - .02), H_ / 2 - .04), (0, H_ / 2)]); c.drawPath(g, F('#FFF6E0')); c.drawPath(g, S(.026))
        for s_ in (-1, 1): g = pol([(s_ * .035, -H_ / 2 + .02), (s_ * W, -H_ / 2 - .015), (s_ * W, H_ / 2 + .01), (s_ * .035, H_ / 2 + .045)]); c.drawPath(g, F('#C42A3A', 1, gl((-W, -.3), (W, .3), ['#F0525A', '#C42A3A', '#8A1828'], None))); c.drawPath(g, S(E * .95)); g2 = pol([(s_ * .075, -H_ / 2 + .06), (s_ * (W - .04), -H_ / 2 + .03), (s_ * (W - .04), H_ / 2 - .035), (s_ * .075, H_ / 2)]); c.drawPath(g2, S(.012, '#FFC83E'))
        c.drawLine(0, -H_ / 2 + .03, 0, H_ / 2 + .05, S(.10)); c.drawLine(0, -H_ / 2 + .04, 0, H_ / 2 + .04, S(.055, '#9A1E2C')); c.save(); c.translate(.262, .0); c.rotate(-3); letra_m(c, 'WHO', 0, -.155, .125, '#FFE08A', esp=0); letra_m(c, 'DID', 0, -.03, .125, '#FFE08A', esp=0); letra_m(c, 'IT?', 0, .10, .145, '#FFFFFF', esp=0); c.restore()
        c.save(); c.translate(-.255, .0); c.scale(.92, .92); c.drawPath(el(-.02, -.06, .125, .125), F('#FFE9B0')); c.drawPath(el(-.02, -.06, .125, .125), S(.034, '#2A1A22')); c.drawLine(.07, .04, .145, .13, S(.055, '#2A1A22')); c.drawPath(el(-.02, -.075, .042, .050), F('#2A1A22')); c.drawPath(pol([(-.085, .035), (-.02, -.045), (.045, .035)]), F('#2A1A22')); c.restore()
        c.restore()
    return f
def fone_l(lado='D', liga=lambda q: True, ang=0.):
    """phone held up, its little lamp shines at us and at the book"""
    def f(c, s, q):
        if not liga(q): return
        x, y = mao_de(s, lado); c.save(); c.translate(x, y - .16); c.rotate(ang); g = ret(-.14, -.24, .14, .22, .045); c.drawPath(g, F('#3A3650')); c.drawPath(g, S(.038)); g = ret(-.10, -.20, .04, -.08, .03); c.drawPath(g, F('#1C1A28')); c.drawPath(el(.075, -.15, .040, .040), F('#FFFFFF')); c.restore(); s.lum = s.m.p0 + s.m.M @ (s.Hc + np.array([x + .075, y - .31]))
    return f
def bastao(cor='#7CFF5A', lado='D', liga=lambda q: True, ang=lambda q: 18 * math.sin(q * .3)):
    """glow stick"""
    def f(c, s, q):
        if not liga(q): return
        x, y = mao_de(s, lado); a = ang(q); c.save(); c.translate(x, y); c.rotate(a); c.drawLine(0, .05, 0, -.55, S(.155)); c.drawLine(0, .05, 0, -.55, S(.095, cor)); c.drawLine(-.015, 0, -.015, -.50, S(.035, '#FFFFFF')); c.restore(); r = math.radians(a); s.lum = s.m.p0 + s.m.M @ (s.Hc + np.array([x + .3 * math.sin(r), y - .3 * math.cos(r)]))
    return f
def brilho_mao(Q, s, cor='#FFFFFF', v=1., r=.55):
    if v > .02 and hasattr(s, 'lum'): Q.brilho(float(s.lum[0]), float(s.lum[1]), s.m.D * r * .6, cor, .8 * v); Q.brilho(float(s.lum[0]), float(s.lum[1]), s.m.D * r * 2.2, cor, .16 * v)
def casaco_ab(abre, cor=('#A88AD0', '#7C5EA8', '#5A4282', '#33244E')):
    """two halves of a coat over a dress; abre(q) 0 shut .. 1 wide open (use as meio=)"""
    def f(c, s, q):
        u = abre(q); b2 = s.p.corpo; bx, by, ba = b2; w = EL[s.nome].w; h = s.p.h or 1.2; c.save(); c.translate(bx, by); c.rotate(ba)
        for sg in (-1, 1):
            x0 = sg * w[1] * (.02 + 1.12 * u); x1 = sg * w[1] * (1.15 + .55 * u); g = cur([(sg * w[0] * .30 + x0 * .3, -.03), (sg * w[0] * 1.05, -.02), (x1, .55 * h), (x1 * 1.03, 1.02 * h), (x0, 1.04 * h), (x0 * .9, .5 * h)], True, .6); c.drawPath(g, F(cor[1], 1, gl((x0, 0), (x1, 0), [cor[0], cor[1], cor[2]], None))); c.drawPath(g, S(E * .9)); [botao(c, x0 + sg * .05, y * h, .022, '#FFE08A') for y in (.35, .6, .85) if u < .3 and sg > 0]
        c.restore()
    return f
def cheio_px(Q, cor, a): Q.pinta(lambda c: c.drawRect(skia.Rect.MakeWH(1080, 1920), F(cor, a)))
