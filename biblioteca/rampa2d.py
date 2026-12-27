# rampa2d.py : trucker, old man with a rake (three ages), police officer, rake that lies between two world points, megaphone to either side, bicycle, stones with faces
from coelho2d import *
from hotel2d import junta
from bode2d import vaca
from rampa_medidas import *
from carro2d_num import R3, no_carro
VERD = ('#8AD0A8', '#3E9A78', '#2A7A5C', '#174A38')
def xadrez_c(cor):
    """checked shirt in any colour"""
    def f(c, w, h, t, k):
        simples(c, w, h, t, k, cor, botoes='#FFF6E0', bolso=True, cinto='#5A3A24'); b = w[1]; [c.drawLine(x, -.1, x * 1.05, h * 1.1, S(.034, cor[3], .55)) for x in np.arange(-b, b + .01, .115)]; [c.drawLine(-b * 1.2, y, b * 1.2, y, S(.034, cor[3], .55)) for y in np.arange(.05, h, .115)]; [c.drawLine(x + .055, -.1, x * 1.05 + .055, h * 1.1, S(.010, '#FFF2C8', .8)) for x in np.arange(-b, b + .01, .115)]
    return f
def bone_c(c, p):
    """trucker cap: red front, white net"""
    B.bone(c, p, ('#E03A34', '#FFF6EA', '#A82420')); None if p.nuca else (c.save(), c.translate((p.vira or 0) * 1.1, -.13), c.drawPath(el(0, 0, .13, .075), F('#FFF6EA')), c.drawPath(el(0, 0, .13, .075), S(.022)), c.drawPath(pol([(-.07, .03), (0, -.045), (.07, .03)]), F('#2E8C94')), c.restore())
B.HAT['bone_c'] = bone_c; B.YH['bone_c'] = -.285
EL['cami'] = D(EL['viz1'], roupa=xadrez_c(VERD), chapeu='bone_c', cab='#6A3E22', cab2='#42261A', w=(.30, .42), h=.98, perna=.14, bigode=('#6A3E22', 1.30, 'morsa'), topo=None)
_mac = elenco.macacao
EL['velho3'] = D(EL['barba'], roupa=_mac, chapeu='palheta', cab='#F4F0F2', cab2='#C8C2CC', w=(.25, .33), h=.90, perna=.11, barba='#FFFFFF', barbat=['#FFFFFF', '#F0ECF2', '#BDB6C4'])
EL['velho2_'] = D(EL['velho3'], cab='#A8A2AA', cab2='#7E7882', barba='#B4AEB8', barbat=['#D0CAD4', '#AEA8B4', '#847E8C']); EL['velho1_'] = D(EL['velho3'], cab='#A8683A', cab2='#7E4A26', barba='#A8683A', barbat=['#C8885A', '#A8683A', '#74441E'])
EL['polic'] = D(EL['func'], roupa=B.farda, chapeu='quepe', cab='#3A2A24', cab2='#1E1412', bigode=('#3A2A24', 1.15, 'escova'), w=(.30, .42))
EL['polic_f'] = D(EL['polic'], chapeu='festa', topo=-.262, cabk=.45)
def ancinho(Q, q, T, G, larg=.62, dirb=None, dentes=10, maos=(), U=.6, alfa=1.):
    """rake: T = top end of the stick, G = middle of its head (world points). dirb = world direction of the head bar (None = across the screen). maos = shares along the stick (0 top .. 1 head) where white hands lie on it"""
    T, G = np.array(T, float), np.array(G, float); a, za, f = proj(q, T); b, zb, _ = proj(q, G)
    if min(za, zb) < .3: return
    ka, kb = f / za, f / zb; v = b - a; u = v / (np.hypot(*v) + 1e-6)
    if dirb is not None: e, _, _ = proj(q, G + np.array(dirb, float) * larg / 2); n = e - b
    else: n = np.array([-u[1], u[0]]) * kb * larg / 2
    def fn(c):
        W = [.062 * ka, .062 * (ka + kb) / 2, .058 * kb]; m = (a + b) / 2; p = lambda x: tuple(map(float, x)); traco(c, [p(a), p(m), p(b)], [w + .030 * k for w, k in zip(W, (ka, (ka + kb) / 2, kb))], TR); traco(c, [p(a), p(m), p(b)], W, '#C8843E'); traco(c, [p(a - n * .02), p(m - n * .02), p(b - n * .02)], [w * .3 for w in W], '#EDB878')
        t = u * .15 * kb; [c.drawLine(*p(b + n * s), *p(b + n * s * 1.02 + t), S(.050 * kb)) for s in np.linspace(-1, 1, dentes)]; c.drawLine(*p(b - n), *p(b + n), S(.105 * kb)); [c.drawLine(*p(b + n * s), *p(b + n * s * 1.02 + t), S(.024 * kb, '#D8DEE8')) for s in np.linspace(-1, 1, dentes)]; c.drawLine(*p(b - n), *p(b + n), S(.060 * kb, '#D8402E')); c.drawLine(*p(b - n * .96 - t * .07), *p(b + n * .96 - t * .07), S(.018 * kb, '#FF9A84'))
        for s in maos: x = a + v * s; k = (ka + (kb - ka) * s) * U; g = el(float(x[0]), float(x[1]), .088 * k, .078 * k); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.032 * k))
    Q.pinta(fn, alfa=alfa)
def megaf(lado='E', liga=lambda q: True, grito=lambda q: False, cor='#F2B42A'):
    """police megaphone in the hand on that side, mouth away from the face"""
    sg = -1 if lado == 'E' else 1
    def f(c, s, q):
        if not liga(q): return
        x, y = mao_de(s, lado); a = np.array([sg * .12, .16]); b = np.array([x + sg * .34, y - .04]); u = (b - a) / (np.hypot(*(b - a)) + 1e-6); n = np.array([-u[1], u[0]]); b = a + u * 1.0; p = lambda v: tuple(map(float, v)); g = pol([p(a + n * .07), p(b + n * .33), p(b - n * .33), p(a - n * .07)]); c.drawPath(g, F('#FFF6EA', 1, gl(p(b - n * .33), p(b + n * .33), ['#FFFFFF', '#EDE6DA', '#B9AEB4'], None))); c.save(); c.clipPath(g, doAntiAlias=True); m = a + u * .60; c.drawLine(*p(m - n * .4), *p(m + n * .4), S(.17, cor)); c.restore(); c.drawPath(g, S(E)); c.save(); c.translate(*p(b)); c.rotate(math.degrees(math.atan2(u[1], u[0]))); c.drawPath(el(0, 0, .12, .34), F('#5A4650')); c.drawPath(el(0, 0, .12, .34), S(E))
        if grito(q): [c.drawLine(.28 + .05 * math.sin(q), y_ * .5, .62 + .10 * math.sin(q * 1.7), y_ * 1.15, S(.080, '#FFD23E')) for y_ in (-.5, 0, .5)]
        c.restore(); h = el(float(a[0] + u[0] * .45), float(a[1] + u[1] * .45 + .10), .085, .075); c.drawPath(h, F('#FFFFFF')); c.drawPath(h, S(.030))
    return f
def bici(c, giro=0., R=.62, cor='#2E9AC8', atola=0.):
    """bicycle from the side, facing +x, unit = head; origin on the ground between the wheels. atola = how deep the front wheel has sunk"""
    A, B_ = (-.86, -R), (.90, -R + atola); W = .10
    for (x, y) in (A, B_):
        c.drawPath(el(x, y, R, R), S(W * 1.75)); c.drawPath(el(x, y, R, R), S(W * .72, '#4A4456')); c.drawPath(el(x, y, R * .90, R * .90), S(.022, '#E8E4EC')); [c.drawLine(x, y, x + math.cos(giro + i * math.pi / 5) * R * .88, y + math.sin(giro + i * math.pi / 5) * R * .88, S(.014, '#C8C2D0')) for i in range(10)]; c.drawPath(el(x, y, .07, .07), F('#D8DEE8')); c.drawPath(el(x, y, .07, .07), S(.026))
    P = (-.06, -.62 + atola * .4); s_, g = (-.32, -1.62 + atola * .2), (.60, -1.62 + atola); L = [(A, P), (A, s_), (s_, P), (s_, g), (P, g), (g, B_)]; [c.drawLine(*map(float, a), *map(float, b), S(.135)) for a, b in L]; [c.drawLine(*map(float, a), *map(float, b), S(.080, cor)) for a, b in L]; c.drawLine(s_[0], s_[1], s_[0] - .04, s_[1] - .22, S(.10)); q = cur([(s_[0] - .28, s_[1] - .27), (s_[0] + .22, s_[1] - .25), (s_[0] + .20, s_[1] - .16), (s_[0] - .22, s_[1] - .13)], True, .7); c.drawPath(q, F('#8A4A2E')); c.drawPath(q, S(.045)); c.drawLine(g[0], g[1], g[0] - .06, g[1] - .30, S(.10)); H_ = [(g[0] - .06, g[1] - .30), (g[0] + .10, g[1] - .36), (g[0] - .16, g[1] - .42)]; c.drawPath(cur(H_), S(.10)); c.drawPath(cur(H_), S(.045, '#E8E4EC'))
    c.drawPath(el(*map(float, P), .15, .15), F('#D8DEE8')); c.drawPath(el(*map(float, P), .15, .15), S(.035)); return dict(sela=(s_[0], s_[1] - .24), guid=(g[0] - .14, g[1] - .41), eixo=P)
def cesta(c, x, y, k=1.):
    """wicker basket on the handlebar"""
    q = pol([(x - .02, y), (x + .52, y), (x + .44, y + .36), (x + .06, y + .36)]); c.drawPath(q, F('#D8A05A')); [c.drawLine(x + .02 + i * .10, y + .02, x + .08 + i * .08, y + .34, S(.016, '#8A5A2A')) for i in range(5)]; c.drawPath(q, S(.04))
def cara_p(c, r, tipo='sorri', g=(0, 0), q=0, sem=0):
    """little face on a round stone (r = its radius on the canvas)"""
    c.save(); c.scale(r, r); fecha = (q + sem * 17) % 71 < 4 and tipo not in ('dorme',)
    for s in (-1, 1):
        if tipo == 'dorme' or fecha: c.drawPath(cur([(s * .34 - .17, -.12), (s * .34, -.02), (s * .34 + .17, -.12)]), S(.095))
        else: c.drawPath(el(s * .34, -.14, .25, .29), F('#FFFFFF')); c.drawPath(el(s * .34, -.14, .25, .29), S(.075)); c.drawPath(el(s * .34 + g[0] * .10, -.12 + g[1] * .10, .11, .13), F(TR))
        if tipo in ('medo', 'uau'): c.drawLine(s * .52, -.60, s * .20, -.70 if tipo == 'medo' else -.62, S(.08))
        if tipo == 'duro': c.drawLine(s * .58, -.56, s * .14, -.40, S(.10))
    if tipo == 'sorri': c.drawPath(cur([(-.26, .34), (0, .50), (.26, .34)]), S(.10))
    elif tipo in ('medo', 'uau'): c.drawPath(el(0, .44, .16, .19), F('#5A2A36')); c.drawPath(el(0, .44, .16, .19), S(.075))
    elif tipo == 'duro': c.drawLine(-.24, .44, .24, .44, S(.11))
    elif tipo == 'dorme': c.drawPath(cur([(-.16, .40), (0, .46), (.16, .40)]), S(.085))
    c.restore()
