# hotel2d.py : people of the hotel story (guest in a bathrobe with a sleeping mask, TV repairmen with sunglasses, maid, bellboy, chef), television carried in both hands, toolbox, feather duster, bed sheet, white beards, thought icons
from elevador2d import *
from hotel_medidas import *
from aviao2d import _H
from moeda2d import chef_h
import elenco as _EL
def junta(*fs): return lambda c, s, q: [f(c, s, q) for f in fs if f]
def roupao(c, w, h, t, k):
    """light blue bathrobe, white shawl collar, belt, crest"""
    a, b = w; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.3), F('#7CC0F2', 1, gl((-b, 0), (b, 0), ['#B4E0FF', '#7CC0F2', '#5698D2', '#2E628E'], [0, .28, .66, 1]))); x = t * .6; e = '#2E628E'
    if k: c.drawLine(-b * 1.3, .62 * h, b * 1.3, .62 * h, S(.10)); c.drawLine(-b * 1.3, .62 * h, b * 1.3, .62 * h, S(.07, '#FFFFFF')); return
    g = pol([(x - .09, -.05), (x + .09, -.05), (x + .02, .34 * h)]); c.drawPath(g, F('#F6DCD4')); c.drawPath(cur([(x + .02, .42 * h), (x + .05, .7 * h), (x + .02, 1.2 * h)]), S(.018, e))
    for s in (1, -1): q = pol([(x + s * .07, -.10), (x + s * .19, -.02), (x + s * .15, .26 * h), (x - s * .05, .60 * h), (x - s * .07, .52 * h), (x + s * .04, .24 * h)]); c.drawPath(q, F('#FFFFFF')); c.drawPath(q, S(.018))
    c.drawLine(-b * 1.3, .62 * h, b * 1.3, .62 * h, S(.10)); c.drawLine(-b * 1.3, .62 * h, b * 1.3, .62 * h, S(.07, '#FFFFFF')); [c.drawPath(cur([(x - .06, .62 * h), (x - .06 + s * .06, .72 * h), (x - .06 + s * .05, .86 * h)]), S(.055)) for s in (-1, 1)]; [c.drawPath(cur([(x - .06, .62 * h), (x - .06 + s * .06, .72 * h), (x - .06 + s * .05, .86 * h)]), S(.032, '#FFFFFF')) for s in (-1, 1)]; c.drawPath(el(x - .06, .62 * h, .045, .045), F('#FFFFFF')); c.drawPath(el(x - .06, .62 * h, .045, .045), S(.016)); g = ret(x + .10, .28 * h, x + .23, .44 * h, .01); c.drawPath(g, S(.016, e))
def macac_tv(c, w, h, t, k):
    """navy boiler suit, orange TV badge, zip"""
    a, b = w; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.3), F('#34508C', 1, gl((-b, 0), (b, 0), ['#6484C4', '#3C5A9C', '#2A427A', '#16264E'], [0, .25, .65, 1]))); x = t * .6
    if k: g = ret(-.24 - x, .16 * h, .24 - x, .48 * h, .02); c.drawPath(g, F('#FF8A2E')); c.drawPath(g, S(.018)); c.save(); c.translate(-x, .32 * h); c.scale(.001, .001); letra(c, 'TV', 0, 0, 230, '#FFFFFF', esp=0); c.restore(); return
    c.drawLine(x, .02, x, h, S(.034)); c.drawLine(x, .02, x, h, S(.016, '#D8DEEA')); [c.drawPath(q, S(.016)) or c.drawPath(q, F('#4A6CB0')) or c.drawPath(q, S(.016)) for q in (pol([(x - .02, -.05), (x - .17, -.03), (x - .10, .14)]), pol([(x + .02, -.05), (x + .17, -.03), (x + .10, .14)]))]; g = ret(x + .06, .22 * h, x + .26, .40 * h, .02); c.drawPath(g, F('#FF8A2E')); c.drawPath(g, S(.016)); c.save(); c.translate(x + .16, .31 * h); c.scale(.001, .001); letra(c, 'TV', 0, 0, 120, '#FFFFFF', esp=0); c.restore(); c.drawLine(-b * 1.3, .70 * h, b * 1.3, .70 * h, S(.085)); c.drawLine(-b * 1.3, .70 * h, b * 1.3, .70 * h, S(.058, '#8A5A34'))
def empreg(c, w, h, t, k):
    """maid: black dress, white apron and collar"""
    vestido(c, w, h, t, k, ('#5A5670', '#34323F', '#26242E', '#141218')); a, b = w; x = t * .6
    if k: c.drawLine(-b, .42 * h, b, .42 * h, S(.05, '#FFFFFF')); return
    q = pol([(x - .13, .08), (x + .13, .08), (x + .16, .40 * h), (x + b * .72, .50 * h), (x + b * .62, .96 * h), (x - b * .62, .96 * h), (x - b * .72, .50 * h), (x - .16, .40 * h)]); c.drawPath(q, F('#FFFFFF')); c.drawPath(q, S(.018)); c.drawLine(-b * 1.2, .43 * h, b * 1.2, .43 * h, S(.045, '#FFFFFF')); [c.drawPath(q_, F('#FFFFFF')) or c.drawPath(q_, S(.014)) for q_ in (pol([(x, .0), (x - .15, -.04), (x - .10, .10)]), pol([(x, .0), (x + .15, -.04), (x + .10, .10)]))]
def _arco(c, p):
    """white ruffled maid's band"""
    P = [(-.40 + i * .08, -.02 - .15 * math.cos((i - 5) / 5 * 1.35) - .06 * (i % 2)) for i in range(11)]; q = pol(P + [(.36, .06), (0, -.08), (-.36, .06)]); c.drawPath(q, F('#FFFFFF')); c.drawPath(q, S(E * .8))
B.HAT['arco_m'] = _arco; B.YH['arco_m'] = -.33; B.HAT['bone_tv'] = lambda c, p: plana(c, p, ('#FF8A2E', '#FFB46A', '#B4540E')); B.YH['bone_tv'] = -.30; B.HAT['chef'] = chef_h; B.YH['chef'] = -.33
EL['hosp'] = D(EL['vinc'], roupa=roupao, cab='#8A4E26', cab2='#5C3014', w=(.27, .37), h=1.06, perna=.11, **_H)
EL['tec'] = D(EL['vinc'], roupa=macac_tv, cab='#2E2428', cab2='#1C1418', chapeu='bone_tv', w=(.26, .33), h=.98, perna=.11, **dict(_H, bigode=('#2A2024', 1.15, 'escova'), topo=None))
EL['tec_v'] = D(EL['tec'], cab='#E8E4EA', cab2='#B8B2BE', bigode=('#F4F0F4', 1.3, 'morsa'), barba='#EDE9EE', barbat=['#FFFFFF', '#EDE9EE', '#BDB6C4'])
EL['camar'] = D(EL['moderna'], roupa=empreg, chapeu='arco_m', cab='#C2542A', cab2='#8A3414', topo=-.262, cabk=.6, h=1.10, w=(.215, .34)); EL['mens'] = D(EL['vinc'], roupa=_EL.casaca_v, chapeu='casq', cab='#E0A848', cab2='#A8742A', w=(.23, .29), h=.92, **_H); EL['cozi'] = D(EL['vinc'], chapeu='chef', w=(.34, .47), h=1.02, **dict(_H, bigode=('#2A2024', 1.25, 'guidao')))
MASC = mascara_o(lambda q: 1., ('#FF9AB8', '#D85A86'))
def oculos(c, s, q):
    """black sunglasses"""
    p = s.p
    if p.costas or p.nuca: return
    x = (p.vira or 0) * 1.08; y = .005 + (p.sobe or 0); c.save(); c.rotate(p.ang or 0); [c.drawPath(cur([(x + sg * .20, y - .02), (sg * .44, y - .05)]), S(.050, '#17141E')) for sg in (-1, 1)]; c.drawLine(x - .08, y - .03, x + .08, y - .03, S(.050, '#17141E'))
    for sg in (-1, 1): g = cur([(x + sg * .045, y - .07), (x + sg * .16, y - .085), (x + sg * .29, y - .06), (x + sg * .27, y + .06), (x + sg * .16, y + .095), (x + sg * .06, y + .05)], True, .7); c.drawPath(g, F('#23202E', 1, gl((0, y - .09), (0, y + .10), ['#4A4660', '#1A1822'], None))); c.drawPath(g, S(.026, '#0E0C14')); c.drawLine(x + sg * .16 - .05, y + .02, x + sg * .16 + .03, y - .05, S(.022, '#FFFFFF', .8))
    c.restore()
def maleta(lado='D', cor='#E2403E'):
    """red toolbox in one hand"""
    def f(c, s, q): x, y = mao_de(s, lado); q_ = cur([(x - .12, y + .10), (x - .11, y - .01), (x + .11, y - .01), (x + .12, y + .10)]); c.drawPath(q_, S(.075)); c.drawPath(q_, S(.035, '#C8D0DE')); g = ret(x - .30, y + .10, x + .30, y + .44, .04); c.drawPath(g, F(cor, 1, gl((x - .3, 0), (x + .3, 0), ['#FF8A7A', cor, '#9A1E28'], None))); c.drawPath(g, S(E)); c.drawLine(x - .30, y + .20, x + .30, y + .20, S(.024)); [c.drawPath(ret(x + k * .15 - .035, y + .16, x + k * .15 + .035, y + .25, .01), F('#FFD23E')) for k in (-1, 1)]
    return f
def tv2(c, x, y, k=1., q=0, ang=0., liga=True):
    """television seen from the front, about 1.3 k wide; static on the screen"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); [(c.drawLine(0, -.42, sg * .34, -.72, S(.055)), c.drawLine(0, -.42, sg * .34, -.72, S(.022, '#C8D0DE')), c.drawPath(el(sg * .34, -.72, .035, .035), F('#C8D0DE')), c.drawPath(el(sg * .34, -.72, .035, .035), S(.02))) for sg in (-1, 1)]; g = ret(-.66, -.44, .66, .44, .08); c.drawPath(g, F('#9A5A32', 1, gl((-.66, -.4), (.66, .4), ['#C88452', '#9A5A32', '#643418'], None))); c.drawPath(g, S(E)); g = ret(-.56, -.35, .30, .35, .14); c.drawPath(g, F('#2A3450')); c.save(); c.clipPath(g, doAntiAlias=True); r = random.Random(q)
    if liga: [c.drawRect(skia.Rect.MakeXYWH(-.56 + i * .054, -.35 + j * .05, .054, .05), F(r.choice(('#F4F8FF', '#26304A', '#8A96B4', '#D8E0F0')))) for i in range(16) for j in range(14)]
    c.drawPath(cur([(-.48, -.10), (-.44, -.24), (-.28, -.29)]), S(.04, '#FFFFFF', .7)); c.restore(); c.drawPath(g, S(E * .9)); [(c.drawPath(el(.48, y_, .075, .075), F('#E8AE4A')), c.drawPath(el(.48, y_, .075, .075), S(.028)), c.drawLine(.48, y_, .52, y_ - .045, S(.026))) for y_ in (-.20, .02)]; [c.drawLine(.40, .18 + i * .05, .56, .18 + i * .05, S(.018)) for i in range(4)]; c.restore()
def mao_tv(k=.95, dy=-.12, quando=lambda q: True, ang=lambda q: 0.):
    """television carried in both hands (use as frente=)"""
    def f(c, s, q):
        if not quando(q): return
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; tv2(c, float(m[0]), float(m[1]) + dy, k, q, ang(q))
        for h, sg in ((a, -1), (b, 1)): X = float(m[0]) + sg * .60 * k; g = el(X, float(m[1]) + dy + .30 * k, .070, .075); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.026))
    return f
SEG_TV = dict(E=(.42, .44, -.52), D=(.42, .44, -.52))
def espanador(lado='D'):
    def f(c, s, q):
        x, y = mao_de(s, lado); c.save(); c.translate(x, y); c.rotate(14 + 12 * math.sin(q * .5)); c.drawLine(0, .16, 0, -.30, S(.075)); c.drawLine(0, .16, 0, -.30, S(.038, '#B87A44'))
        for i, a in enumerate((-62, -38, -14, 10, 34, 58, -50, -24, 0, 24, 48)): c.save(); c.translate(0, -.30); c.rotate(a); g = cur([(0, 0), (-.085, -.20), (0, -.42 + .08 * (i > 5)), (.085, -.20)], True, .8); c.drawPath(g, F(('#FF9AC4', '#FFC2DC')[i % 2])); c.drawPath(g, S(.022)); c.restore()
        c.restore()
    return f
def concha(lado='D', L_=.85):
    """soup ladle"""
    def f(c, s, q): x, y = mao_de(s, lado); c.drawLine(x, y - .12, x - .05, y + L_, S(.085)); c.drawLine(x, y - .12, x - .05, y + L_, S(.042, '#C8D0DE'))
    return f
def pilha_latas(n=5, lado=None):
    """tower of food cans on both hands"""
    def f(c, s, q):
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; C_ = ('#E8604A', '#4A9AD8', '#F2C04A', '#6AB05A', '#F28A3A')
        for i in range(n): x = float(m[0]) + .05 * i * math.sin(q * .16); y = float(m[1]) - .02 - i * .27; g = ret(x - .18, y - .26, x + .18, y, .02); c.drawPath(g, F(C_[i % 5], 1, gl((x - .18, 0), (x + .18, 0), ['#FFFFFF', C_[i % 5], '#6A3A3A'], [0, .3, 1]))); c.drawPath(g, S(.036)); c.drawLine(x - .18, y - .22, x + .18, y - .22, S(.02, '#C8D0DE')); letra_m(c, 'FOOD', x, y - .11, .10, '#FFFFFF', esp=.2)
    return f
def lencol(Q, q, A, B_, alto, cai=.0):
    """bed sheet between two hands (world points A, B), belly up by `alto` metres"""
    P0, P1 = np.array(A, float), np.array(B_, float); T_ = np.linspace(0, 1, 37); pt = lambda t, d: P0 + (P1 - P0) * t + np.array([0, 0, alto * 4 * t * (1 - t) + .05 * math.sin(t * 9 + q * .5) * alto * 2 - d]); a = [tuple(map(float, proj(q, pt(t, 0))[0])) for t in T_]; b = [tuple(map(float, proj(q, pt(t, .34 + .08 * math.sin(t * 14 + q * .3)) + np.array([0, -.25, 0]))[0])) for t in T_[::-1]]; g = pol(a + b); f_ = proj(q, P0); w = f_[2] / f_[1] * .022
    y0 = min(p[1] for p in a); y1 = max(p[1] for p in b); Q.pinta(lambda c: (c.drawPath(g, F('#FFFFFF', 1, gl((0, y0), (0, y1), ['#FFFFFF', '#E4E8F6', '#B4BCD8'], None))), [c.drawLine(*a[i], *b[36 - i], S(w * .5, '#A8B0D0')) for i in (6, 12, 18, 24, 30)], c.drawPath(g, S(w))))
# ---------------------------------------------------------------- icons
def chef_fome(c, q):
    """hungry chef behind a mountain of food"""
    b = .5 + .5 * math.sin(q * .7); c.save(); c.translate(0, -.12); c.scale(.86, .86); p = D(ang=3 * math.sin(q * .35), vira=0, sobe=0, q=q, cara=dict(o='feliz', b='falo', fala=b, s=(-.03, -6, -.03, -6), g=(0, 0)), reb=(1, 1, 0, 1)); cabeca(c, EL['cozi'], p); c.restore()
    for x, y, k, cr in ((-.52, .52, .20, '#D8923E'), (-.20, .56, .20, '#E8604A'), (.16, .54, .22, '#F2C04A'), (.50, .52, .20, '#D8923E'), (-.36, .34, .15, '#6AB05A'), (.34, .36, .15, '#E8604A')): c.drawPath(el(x, y, k, k * .8), F(cr, 1, gr((x - k * .3, y - k * .3), k * 1.3, ['#FFF0C8', cr, '#8A3A1E'], None))); c.drawPath(el(x, y, k, k * .8), S(.045))
    c.save(); c.translate(-.62, -.05 - .10 * b); c.rotate(-24); g = cur([(-.05, .26), (-.17, .0), (-.10, -.20), (.10, -.20), (.17, .0), (.05, .26)], True, .8); c.drawPath(g, F('#C8743A', 1, gl((-.17, 0), (.17, 0), ['#F0A860', '#C8743A', '#8A4A1E'], None))); c.drawPath(g, S(.045)); c.drawLine(0, .24, 0, .46, S(.12)); c.drawLine(0, .24, 0, .46, S(.06, '#FFF4E4')); c.restore()
def folha_oculta(*a): return None
def moldura_v(Q, q, P0, P1, q0, q1, cor='#FF4A3A', esp=16):
    """red frame that draws itself round a rectangle in the plane y = P0[1]"""
    if not q0 <= q < q1: return
    x0, y, z0 = P0; x1, _, z1 = P1; C = [proj(q, p)[0] for p in ((x0, y, z1), (x1, y, z1), (x1, y, z0), (x0, y, z0), (x0, y, z1))]; k = min(1, (q - q0) / 14.); d = np.r_[0, np.cumsum([np.hypot(*(b - a)) for a, b in zip(C, C[1:])])]; L_ = d[-1] * k; R_ = [C[0]]
    for a, b, u, v in zip(C, C[1:], d, d[1:]):
        if L_ >= v: R_.append(b)
        elif L_ > u: R_.append(a + (b - a) * (L_ - u) / (v - u)); break
    g = pol([tuple(map(float, p)) for p in R_], False); Q.pinta(lambda c: (c.drawPath(g, S(esp + 12, '#1A1420')), c.drawPath(g, S(esp, cor))), alfa=min(1, (q1 - q) / 5))
