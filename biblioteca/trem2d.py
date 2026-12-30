# trem2d.py : people of the steam train story (driver, rival, boss with top hat, little girl in pajamas), sand bucket, sand in the air, hat full of sand, ticket, pink slip, wrench, cloth, cartoon grasshopper, slime drops, sneakers and a face for a wheel, steam
from coelho2d import *
from hotel2d import junta
from tampa2d import AtorP, xic, lanterna_m
from navio2d import fumaca, brilho_m
from elevador2d import faiscas, cone_luz, linhas_v
from rampa2d import cara_p
from caneta2d import ordena
from vaca2d import voa
from escada2d import mao_notas
from trem_medidas import *
import elenco

AZJ = ('#7CA4E0', '#3E6CB4', '#2C5290', '#182F58'); VMC = ('#FF8A6E', '#E2452E', '#B4301E', '#6E170E')
def jardineira(c, w, h, t, k):
    """denim overalls over a red checked shirt, red neckerchief"""
    a, b = w; x = t * .6; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.2), F(VMC[1], 1, gl((-b, 0), (b, 0), list(VMC), [0, .3, .68, 1]))); [c.drawLine(u, -.1, u * 1.05, h, S(.018, '#FFD8C0', .55)) for u in np.arange(-b, b, .11)]; [c.drawLine(-b * 1.2, y, b * 1.2, y, S(.018, '#FFD8C0', .55)) for y in np.arange(.04, .5 * h, .10)]
    q = pol([(-b * 1.2, .42 * h), (b * 1.2, .42 * h), (b * 1.2, h * 1.2), (-b * 1.2, h * 1.2)]); c.drawPath(q, F(AZJ[1], 1, gl((-b, 0), (b, 0), list(AZJ), [0, .3, .68, 1]))); c.drawPath(q, S(.020))
    if not k: g = ret(x - .17, .13 * h, x + .17, .50 * h, .02); c.drawPath(g, F(AZJ[1], 1, gl((x - .17, 0), (x + .17, 0), list(AZJ[:3]), None))); c.drawPath(g, S(.018)); c.drawPath(ret(x - .08, .24 * h, x + .08, .38 * h, .01), S(.013, AZJ[3]))
    for s in (-1, 1): c.drawLine(x + s * .14, .17 * h, x + s * .19, -.1, S(.066)); c.drawLine(x + s * .14, .17 * h, x + s * .19, -.1, S(.042, AZJ[1])); (botao(c, x + s * .13, .19 * h, .024, '#FFD04A') if not k else None)
    g = pol([(x - .20, -.06), (x + .20, -.06), (x + .05, .10), (x, .17), (x - .05, .10)]) if not k else ret(-.2, -.08, .2, .02, .02); c.drawPath(g, F('#FFC22E')); c.drawPath(g, S(.018))
def bone_m(c, p):
    """engineer's cap with blue and white stripes"""
    B.bone(c, p, ('#5C86CC', '#F6F9FF', '#33559A'))
    if p.nuca: return
    x = (p.vira or 0) * .8; c.save(); c.clipPath(cur([(-.42, -.02), (-.40, -.22), (-.20, -.33), (.20, -.33), (.40, -.22), (.42, -.02)], True, .6), doAntiAlias=True); [c.drawPath(cur([(x + u * .92, -.02), (x * .7 + u, -.18), (x * .3 + u * .6, -.36)]), S(.030, '#F6F9FF', .95)) for u in np.arange(-.40, .41, .10)]; c.restore()
B.HAT['bone_m'] = bone_m; B.YH['bone_m'] = -.285
def corrida(c, w, h, t, k):
    """white racing jacket with gold buttons and a red sash"""
    a, b = w; W_ = ('#FFFFFF', '#F6F1EC', '#D8CEDA', '#9C90AC'); c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.2), F(W_[1], 1, gl((-b, 0), (b, 0), list(W_), [0, .3, .68, 1]))); x = t * .6; c.drawLine(-b * 1.3, .84 * h, b * 1.3, .84 * h, S(.11, '#C8283A')); c.drawLine(-b * 1.3, .84 * h, b * 1.3, .84 * h, S(.02, '#FFC83E'))
    if k: return
    g = pol([(x - .09, -.06), (x + .09, -.06), (x, .12)]); c.drawPath(g, F('#C8283A')); c.drawPath(g, S(.016)); c.drawLine(x, .12, x, .78 * h, S(.014, W_[3])); [botao(c, x + s * .10, y * h, .026, '#FFC83E') for s in (-1, 1) for y in (.28, .46, .64)]
def bone_r(c, p):
    """red racing cap with golden goggles"""
    plana(c, p, ('#D8303A', '#FF7A74', '#9A1A26'))
    if p.nuca: return
    v = (p.vira or 0) * 1.3; [(c.drawPath(el(v + s * .15, -.10, .115, .085), F('#BFE6FF', 1, gl((-.1, -.2), (.1, 0), ['#FFFFFF', '#8AC4F0'], None))), c.drawPath(el(v + s * .15, -.10, .115, .085), S(.050)), c.drawPath(el(v + s * .15, -.10, .115, .085), S(.026, '#FFC83E'))) for s in (-1, 1)]
B.HAT['bone_r'] = bone_r; B.YH['bone_r'] = -.300
AMC = ('#FFE48A', '#FFC02E', '#E0921A', '#8A5208')
def casaca_d(c, w, h, t, k):
    """yellow coat of a rich man: white shirt, purple waistcoat, watch chain"""
    elenco.casaca_v(c, w, h, t, k, AMC, '#8A4AC0')
def cartola_d(c, p): cartola(c, p, .56)
B.HAT['cartola_d'] = cartola_d; B.YH['cartola_d'] = B.YH['cartola']
EL['maqn'] = D(EL['vinc'], roupa=jardineira, chapeu='bone_m', cab='#D2652A', cab2='#963E14', w=(.255, .345), h=.96, perna=.12, topo=None, bigode=('#D2652A', 1.28, 'morsa'), manga='#E2452E', calca='#3E6CB4')
EL['riv'] = D(EL['vinc'], roupa=corrida, chapeu='bone_r', cab='#2A2230', cab2='#14101A', w=(.235, .285), h=1.06, perna=.10, topo=None, bigode=('#1E1826', 1.18, 'guidao'), manga='#F6F1EC', calca='#3A3650')
EL['dono'] = D(EL['juiz'], roupa=casaca_d, chapeu='cartola_d', cab='#8E8896', cab2='#625C6C', w=(.335, .475), h=.98, perna=.14, bigode=('#F4F0F4', 1.38, 'guidao'), manga='#FFC02E', calca='#5A4A7A')
def pijama_g(c, w, h, t, k):
    """light blue nightgown with yellow stars"""
    vestido(c, w, h, t, k, ('#C4EAFF', '#86CCF8', '#5AA4DA', '#2C6494')); r = random.Random(3); b = w[1]
    for i in range(9): x, y, a = r.uniform(-b, b), r.uniform(.15, .95) * h, r.uniform(0, 1.2); c.drawPath(pol([(x + (.045 if j % 2 else .020) * math.cos(a + j * math.pi / 5), y + (.045 if j % 2 else .020) * math.sin(a + j * math.pi / 5)) for j in range(10)]), F('#FFE27A'))
EL['guria'] = D(EL['lili'], roupa=pijama_g, chapeu=None, manga='#A8DCFA', calca='#A8DCFA', topo=-.262)
RED = ('#FF8A78', '#E8302E', '#A81A20')
def monoculo(c, s, q):
    """gold monocle with a chain"""
    p = s.p
    if p.nuca: return
    v = p.vira or 0; y = .035 + (p.sobe or 0); c.save(); c.rotate(p.ang or 0); X = v * 1.05 + .145 * (1 - .55 * abs(v)); c.drawPath(cur([(X + .10, y + .06), (X + .20, y + .24), (X + .14, y + .46)]), S(.022, '#C8902A')); g = el(X, y, .125, .125); c.drawPath(g, F('#FFFFFF', .14)); c.drawPath(g, S(.046)); c.drawPath(g, S(.026, '#FFC83E')); c.restore()
def dono(P, K, caras, q0, q1, frente=None, U=.64, **k): return AtorP('dono', P if isinstance(P, list) or callable(P) else [(q0, P)], K, caras, q0, q1, U=U, sem=k.pop('sem', 4), frente=junta(monoculo, frente), **k)
# ---------------------------------------------------------------- sand
def montinho(c, r, k=1.):
    """little heap of sand on a rim of radius r"""
    if k <= .02: return
    g = cur([(-r, .01), (-r * .55, -r * .50 * k), (0, -r * .78 * k), (r * .55, -r * .48 * k), (r, .01), (0, r * .14)], True, .7); c.drawPath(g, F('#F2CE86', 1, gl((-r, -r), (r, 0), ['#FFF0C0', '#F2CE86', '#D09E54'], None))); c.drawPath(g, S(.030)); [c.drawPath(el(x * r, -y * r * k, .014, .012), F('#B8843E', .8)) for x, y in ((-.4, .2), (.1, .5), (.35, .2), (-.1, .22), (.5, .06))]
def balde_v(c, x, y, k=1., ang=0., cheio_=1.):
    """red toy bucket hanging from (x, y) by its yellow handle"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); c.drawPath(cur([(-.21, .24), (-.15, .06), (0, 0), (.15, .06), (.21, .24)]), S(.060)); c.drawPath(cur([(-.21, .24), (-.15, .06), (0, 0), (.15, .06), (.21, .24)]), S(.032, '#FFC83E')); c.save(); c.translate(0, .23); montinho(c, .21, cheio_); c.restore(); g = pol([(-.23, .24), (.23, .24), (.165, .62), (-.165, .62)]); c.drawPath(g, F(RED[1], 1, gl((-.22, 0), (.22, 0), list(RED), None))); c.drawPath(g, S(.040)); g = ret(-.25, .21, .25, .29, .03); c.drawPath(g, F(RED[0])); c.drawPath(g, S(.032)); c.drawPath(pol([(.07 * math.cos(a) * (1 if j % 2 else .45), .45 + .07 * math.sin(a) * (1 if j % 2 else .45)) for j, a in enumerate(np.linspace(0, 2 * math.pi, 11)[:-1])]), F('#FFE27A')); c.restore()
def mao_balde(lado='D', k=1.05, quando=lambda q: True, ang=lambda q: 0., cheio_=lambda q: 1.): return lambda c, s, q: balde_v(c, mao_de(s, lado)[0], mao_de(s, lado)[1] - .02, k, ang(q) + 3 * math.sin(q * .16), cheio_(q)) if quando(q) else None
def areia_voa(Q, q, A, B_, q0, q1, dur=20, n=6, arco=1.2, esp=.22, tam=.030, seed=1, prof=True):
    """grains of sand on their way from A to B, thrown between q0 and q1"""
    L = []
    for a in range(max(q0, q - dur - 6), min(q, q1) + 1):
        r = random.Random(seed * 1009 + a)
        for j in range(n):
            t = (q - a) / (dur * r.uniform(.85, 1.15))
            if not 0 <= t <= 1: continue
            P0, P1 = (np.array(X(a) if callable(X) else X, float) for X in (A, B_)); w = P0 + (P1 - P0) * t + np.array([r.uniform(-1, 1) * esp * (.3 + t), r.uniform(-.5, .5) * esp, 4 * arco * t * (1 - t) + r.uniform(-1, 1) * esp * (.3 + t)]); p, z, f = proj(q, w)
            if z < .4: continue
            if prof and getattr(Q, 'z', None) is not None:
                xi, yi = int(np.clip(p[0] * Q.e, 0, Q.W - 1)), int(np.clip(p[1] * Q.e, 0, Q.H - 1))
                if Q.z[yi, xi] < z - .25: continue
            L.append((float(p[0]), float(p[1]), f / z * tam * r.uniform(.6, 1.7), r.choice(('#FFE4A6', '#F2CE86', '#D8A85E'))))
    Q.pinta(lambda c: ([c.drawPath(el(x, y, k * 1.35, k * 1.35), F('#7A5228', .55)) for x, y, k, _ in L], [c.drawPath(el(x, y, k, k), F(cr)) for x, y, k, cr in L]))
def chapeu_areia(cheio_=lambda q: 1.):
    """top hat turned upside down in both hands, full of sand"""
    def f(c, s, q):
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; c.save(); c.translate(float(m[0]), float(m[1]) + .02); c.rotate(4 * math.sin(q * .2)); g = pol([(-.34, 0), (.34, 0), (.39, .50), (-.39, .50)]); c.drawPath(g, F('#2B2831', 1, gl((-.4, 0), (.4, 0), ['#7E7882', '#3A343F', '#1D1A21'], None))); c.drawPath(g, S(E)); c.drawPath(pol([(-.342, .03), (.342, .03), (.352, .13), (-.352, .13)]), F('#D6B042')); c.save(); c.translate(0, -.02); montinho(c, .36, cheio_(q)); c.restore(); g = ret(-.52, -.045, .52, .035, .04); c.drawPath(g, F('#3A343F')); c.drawPath(g, S(E * .9)); c.restore()
        for h in (a, b): g = el(float(h[0]), float(h[1]), .080, .075); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.030))
    return f
# ---------------------------------------------------------------- things in hands
def bilhete(lado='D', quando=lambda q: True):
    """golden train ticket"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); c.save(); c.translate(x, y - .20); c.rotate(-10 + 5 * math.sin(q * .22)); g = ret(-.34, -.17, .34, .17, .03); c.drawPath(g, F('#FFD86A', 1, gl((-.3, -.2), (.3, .2), ['#FFF2B8', '#FFD04A', '#E8A42A'], None))); c.drawPath(g, S(.040)); c.drawLine(.17, -.15, .17, .15, S(.020, '#A86A1A')); c.drawPath(ret(-.24, -.06, -.02, .05, .02), F('#C8283A')); c.drawPath(ret(-.24, -.12, -.16, .0, .01), F('#C8283A')); [c.drawPath(el(u, .075, .036, .036), F('#4A3040')) for u in (-.19, -.07)]; c.restore()
    return f
def demissao(lado='E', quando=lambda q: True, txt='FIRED'):
    """pink slip with one word"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); c.save(); c.translate(x, y - .36); c.rotate(-5 + 4 * math.sin(q * .2)); g = ret(-.52, -.32, .52, .32, .02); c.drawPath(g, F('#FFC2D4', 1, gl((0, -.3), (0, .3), ['#FFE2EC', '#FFB4CA'], None))); c.drawPath(g, S(.044)); letra_m(c, txt, 0, .015, .34, '#D8202E', esp=0); c.restore()
    return f
def pano(lado='E', cor=('#FFFFFF', '#CFE6FA')):
    """polishing cloth"""
    def f(c, s, q): x, y = mao_de(s, lado); d = .05 * math.sin(q * .9); g = cur([(x - .22, y - .08 + d), (x - .05, y - .16), (x + .17, y - .10 - d), (x + .22, y + .08), (x + .06, y + .20 + d), (x - .16, y + .14)], True, .7); c.drawPath(g, F(cor[0], 1, gl((x - .2, y - .2), (x + .2, y + .2), list(cor), None))); c.drawPath(g, S(.036)); c.drawPath(cur([(x - .10, y - .04), (x + .02, y + .02), (x + .12, y - .02)]), S(.020, '#9AB4CC'))
    return f
def chave_b(lado='D', ang=lambda q: -40., k=1., quando=lambda q: True):
    """big steel wrench"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); c.save(); c.translate(x, y); c.rotate(ang(q)); c.scale(k, k); g = pol([(-.05, .22), (.05, .22), (.055, -.52), (.15, -.62), (.16, -.80), (.06, -.88), (.06, -.70), (-.06, -.70), (-.06, -.88), (-.16, -.80), (-.15, -.62), (-.055, -.52)]); c.drawPath(g, S(.080)); c.drawPath(g, F('#C8D2E2', 1, gl((-.12, 0), (.12, 0), ['#F4F8FF', '#B4C0D4', '#7E8AA2'], None))); c.restore(); g = el(x, y, .080, .075); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.030))
    return f
# ---------------------------------------------------------------- grasshoppers
def gafa(c, q=0, sem=0, olha=(0., 0.), pulo=0., cara='ok', lado=1):
    """cartoon grasshopper, body along +x, about 1.6 units long, feet at y = 0"""
    c.save(); c.scale(lado, 1); V1 = ('#C4F47A', '#7ED84A', '#3E9A30'); b = .03 * math.sin(q * .25 + sem); W = .055
    def perna(P, w=.075): c.drawPath(cur(P, False, .2), S(w + .05)); c.drawPath(cur(P, False, .2), S(w, V1[1]))
    j = -.95 - .1 * pulo; perna([(-.10, -.36), (-.46, j), (-.78 - .3 * pulo, -.02 + .35 * pulo)], .085); [perna([(x, -.28), (x + .10, -.14), (x + .06 + .1 * i, -.0)], .05) for i, x in enumerate((.18, .42))]
    g = cur([(-.98, -.40), (-.55, -.62 + b), (.10, -.66 + b), (.50, -.52), (.48, -.26), (.0, -.20), (-.60, -.24)], True, .8); c.drawPath(g, F(V1[1], 1, gl((0, -.7), (0, -.2), list(V1), None))); c.drawPath(g, S(W)); g = cur([(-1.12, -.44), (-.50, -.76 + b), (.22, -.66 + b), (.10, -.46), (-.50, -.42)], True, .8); c.drawPath(g, F('#A4E860', .95)); c.drawPath(g, S(W * .8)); [c.drawPath(cur([(.1, -.58), (-.4, -.60 + .07 * k), (-.95, -.46 + .02 * k)]), S(.016, '#4E9A34')) for k in (0, 1, 2)]
    perna([(-.02, -.30), (-.36, -.98 - .08 * pulo), (-.70 - .3 * pulo, .0 + .35 * pulo)], .10); hx, hy = .72, -.62 + b
    for s in (0, 1): a = .18 * math.sin(q * .2 + sem + s); c.drawPath(cur([(hx + .10 + s * .10, hy - .28), (hx + .26 + s * .16, hy - .66), (hx + .52 + s * .18 + a, hy - .92 + .1 * s)]), S(.036))
    g = el(hx, hy, .30, .33); c.drawPath(g, F(V1[1], 1, gr((hx - .1, hy - .12), .5, list(V1), None))); c.drawPath(g, S(W)); fe = (q + sem * 13) % 64 < 4
    for s in (-1, 1):
        x = hx + .05 + s * .155; e = el(x, hy - .10, .165, .165 if not fe else .03); c.drawPath(e, F('#FFFFFF' if not fe else '#2E2028')); c.drawPath(e, S(.040))
        if not fe: c.drawPath(el(x + olha[0] * .07, hy - .09 + olha[1] * .07, .070, .078), F('#2E2028')); c.drawPath(el(x + olha[0] * .07 - .025, hy - .12 + olha[1] * .07, .022, .022), F('#FFFFFF'))
    if cara == 'ok': c.drawPath(cur([(hx - .06, hy + .15), (hx + .07, hy + .21), (hx + .20, hy + .14)]), S(.036))
    else: c.drawPath(el(hx + .07, hy + .19, .07, .09), F('#6A1A2A')); c.drawPath(el(hx + .07, hy + .19, .07, .09), S(.032))
    c.restore()
def gafa_w(Q, q, P, U=.2, frente=0., **k): return sprite(Q, q, P, U, lambda c: gafa(c, q, **k), (-1.7, 1.7, -1.8, .6), sombra=.3, frente=frente)
def respinga(Q, q, P, q0, q1, n=3, seed=0, v=(1.2, 3.2), dirs=(.5, 2.6), g=7., vida=20, tam=.045, cores=('#A6F04E', '#6CCB34', '#D2FF8A'), linha='#2E6A1E'):
    """fat drops of slime thrown from a (moving) world point"""
    L = []
    for a in range(max(q0, q - vida), min(q, q1) + 1):
        r = random.Random(seed * 997 + a)
        for j in range(n):
            t = (q - a) / 30.; an = r.uniform(*dirs); sp = r.uniform(*v); w = np.array(P(a) if callable(P) else P, float) + [math.cos(an) * sp * t, -.5 * r.random() * sp * t, math.sin(an) * sp * t - .5 * g * t * t]; p, z, f = proj(q, w); k = f / z * tam * r.uniform(.5, 1.5) * (1 - .5 * t * 30 / vida)
            if z > .3: L.append((float(p[0]), float(p[1]), k, r.choice(cores)))
    Q.pinta(lambda c: [(c.drawPath(el(x, y, k, k * 1.12), F(cr)), c.drawPath(el(x, y, k, k * 1.12), S(max(2., k * .30), linha)), c.drawPath(el(x - k * .3, y - k * .35, k * .25, k * .2), F('#FFFFFF', .9))) for x, y, k, cr in L])
def vapor_t(Q, q, P, q0, q1, tam=.8, vento=(-1.6, .3, 1.7), cor=('#D8DCEC', '#F4F6FC', '#FFFFFF'), passo=3, vida=44, alfa=.85, seed=1, adianta=60): fumaca(Q, q, P, q0, q1, cor, vento, tam, vida, passo, alfa, seed, adianta)
# ---------------------------------------------------------------- the wheel with sneakers
def tenis(c, k=1., cor=('#FF9A6A', '#F2602E', '#B03A14')):
    """sneaker from the side, sole at y = 0, toe towards +x, 1 unit long"""
    c.save(); c.scale(k, k); g = cur([(-.42, -.10), (-.44, -.52), (-.10, -.56), (.02, -.34), (.34, -.28), (.52, -.10)], True, .5); c.drawPath(g, F(cor[1], 1, gl((0, -.55), (0, -.05), list(cor), None))); c.drawPath(g, S(.070)); g = ret(-.48, -.15, .56, .0, .06); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.060)); c.drawLine(-.40, -.06, .48, -.06, S(.03, '#C8283A')); [c.drawLine(-.08 + i * .12, -.44 + i * .07, .04 + i * .12, -.34 + i * .06, S(.050, '#FFFFFF')) for i in range(3)]; g = ret(-.46, -.62, -.08, -.50, .05); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.050)); c.restore()
