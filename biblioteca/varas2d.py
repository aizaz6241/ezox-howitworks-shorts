# varas2d.py : people of the space story: the quiet engineer (round glasses, messy red hair, measuring tape), the boss (fishing hat with lures, big grey mustache, white shirt), three astronauts in white suits, people of mission control; fishing rods carried on a shoulder, grinning sun with a chef's hat and a fork, chicken legs for a space station, orange cloth and dress, melting chocolate bar, badge, magnifier, pacifier, upside-down umbrella, sun rays
from prisao2d import *
from livro2d import oculos_l, olhos_px, na_cabeca
from varas_medidas import *
AZV = ('#7FB4FF', '#2F6FE0', '#1B49A4'); LJ = ('#FFB04A', '#FF8A1E', '#D8620A')
def mao_(c, P, k=1.): g = el(float(P[0]), float(P[1]), .088 * k, .080 * k); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.032))
# ---------------------------------------------------------------- clothes and hats
def roupa_inv(c, w, h, t, k):
    """yellow shirt, teal work apron with pencils, measuring tape round the neck"""
    b = w[1]; x = t * .6; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.2), F('#FFC93E', 1, gl((-b, 0), (b, 0), ['#FFE690', '#FFCB45', '#DE9E20'], None)))
    if k: [c.drawLine(x, .0, x + sg * b, .55 * h, S(.07, '#1F8A8C')) for sg in (-1, 1)]; c.drawLine(-b * 1.3, .60 * h, b * 1.3, .60 * h, S(.07, '#1F8A8C')); return
    g = pol([(x - .15, .16 * h), (x + .15, .16 * h), (x + .20, .48 * h), (b * 1.3, .56 * h), (b * 1.3, 1.3 * h), (-b * 1.3, 1.3 * h), (-b * 1.3, .56 * h), (x - .20, .48 * h)]); c.drawPath(g, F('#22989A', 1, gl((-b, 0), (b, 0), ['#4CC4C0', '#22989A', '#14686C'], None))); c.drawPath(g, S(.020)); g = ret(x - .10, .60 * h, x + .12, .80 * h, .02); c.drawPath(g, S(.016)); [(c.drawLine(x - .05 + i * .06, .46 * h, x - .05 + i * .06, .62 * h, S(.040)), c.drawLine(x - .05 + i * .06, .46 * h, x - .05 + i * .06, .62 * h, S(.022, cr))) for i, cr in enumerate(('#E8352E', '#FFF2D8', '#2F6FE0'))]
    L_ = [(x - .17, -.08), (x - .15, .18 * h), (x - .19, .44 * h)]; R_ = [(x + .17, -.08), (x + .14, .20 * h), (x + .18, .36 * h)]
    for P_ in (L_, R_): c.drawPath(cur(P_), S(.085)); c.drawPath(cur(P_), S(.055, '#FFF6DC')); d = S(.055, '#E8352E', 1, True); d.setPathEffect(skia.DashPathEffect.Make([.012, .050], 0)); c.drawPath(cur(P_), d)
def roupa_che(c, w, h, t, k):
    """white shirt, red tie, brown braces, belt"""
    b = w[1]; x = t * .6; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.2), F('#FFFFFF', 1, gl((-b, 0), (b, 0), ['#FFFFFF', '#F6F4F8', '#CFCBDC', '#A8A2BC'], [0, .35, .72, 1]))); c.drawLine(-b * 1.3, .90 * h, b * 1.3, .90 * h, S(.13)); c.drawLine(-b * 1.3, .90 * h, b * 1.3, .90 * h, S(.09, '#6A3E22'))
    for sg in (-1, 1): P_ = [(x + sg * .17, -.1), (x + sg * .25, .4 * h), (x + sg * .23, .88 * h)] if not k else [(x + sg * .2, -.1), (x + sg * .05, .5 * h), (x + sg * .2, .88 * h)]; c.drawPath(cur(P_), S(.072)); c.drawPath(cur(P_), S(.046, '#B8562A'))
    if k: return
    g = ret(x - .06, .85 * h, x + .06, .95 * h, .01); c.drawPath(g, F('#FFC83E')); c.drawPath(g, S(.016)); g = pol([(x - .05, .02), (x + .05, .02), (x + .085, .52 * h), (x, .64 * h), (x - .085, .52 * h)]); c.drawPath(g, F('#E8352E')); c.drawPath(g, S(.020)); g = pol([(x - .065, -.05), (x + .065, -.05), (x + .035, .06), (x - .035, .06)]); c.drawPath(g, F('#FF6A5E')); c.drawPath(g, S(.018))
def chapeu_p(c, p):
    """olive fishing hat with a soft brim, a red feather lure, a little fish and a bobber"""
    redondo(c, p, ('#8FA24A', '#B8CC6E', '#66762E'), faixa='#E8C25A', ab=.60, cp=.420, h=.275, curl=-.055); x = (p.vira or 0) * 1.5
    if p.nuca: return
    c.save(); c.translate(x, -.075); g = cur([(-.20, -.02), (-.30, -.12), (-.24, -.20), (-.14, -.08)], True, .7); c.drawPath(g, F('#FF5A4A')); c.drawPath(g, S(.020)); g = el(.0, -.03, .050, .050); c.drawPath(g, F('#FFFFFF')); c.save(); c.clipPath(g); c.drawRect(skia.Rect.MakeLTRB(-.1, -.1, .1, -.03), F('#E8352E')); c.restore(); c.drawPath(g, S(.020)); g = cur([(.10, -.04), (.18, -.10), (.28, -.04), (.34, -.10), (.34, .02), (.28, -.03), (.18, .03)], True, .7); c.drawPath(g, F('#4AC0E8')); c.drawPath(g, S(.018)); c.restore()
B.HAT['pesca_v'] = chapeu_p; B.YH['pesca_v'] = -.305
def cabelo_r(c, s, q):
    """messy red hair in front of the forehead"""
    p = s.p
    if p.nuca or p.costas: return
    x = (p.vira or 0) * .8; c.save(); c.rotate(p.ang or 0); g = pol([(-.43, -.20), (-.52, -.44), (-.34, -.46), (-.36, -.66), (-.16, -.58), (-.06, -.76), (.08, -.58), (.26, -.70), (.30, -.50), (.50, -.48), (.42, -.20), (.30 + x, -.27), (.20 + x, -.20), (.08 + x, -.30), (-.06 + x, -.21), (-.18 + x, -.31), (-.30 + x, -.21)]); c.drawPath(g, F('#E8642A', 1, gl((-.4, -.6), (.4, -.1), ['#FF9A54', '#E8642A', '#B83E12'], None))); c.drawPath(g, S(E * .9)); [c.drawPath(cur(L_), S(.018, '#B83E12')) for L_ in ([(-.22, -.34), (-.26, -.50)], [(.02, -.36), (-.02, -.60)], [(.24, -.34), (.26, -.54)])]; c.restore()
EL['inv'] = D(EL['vinc'], roupa=roupa_inv, chapeu=None, bigode=None, topo=-.255, cab='#E8642A', cab2='#B83E12', w=(.215, .275), h=1.0, manga='#FFC93E', calca='#4A5A8A', perna=.10)
EL['che'] = D(EL['vinc'], roupa=roupa_che, chapeu='pesca_v', bigode=('#B8B2BE', 1.42, 'morsa'), topo=None, cab='#B8B2BE', cab2='#86808E', w=(.345, .485), h=.98, manga='#F6F4F8', calca='#4A4668', perna=.15)
EL['as1'] = D(EL['astr'], cab='#F2C04A', cab2='#B8862A', bigode=('#F2C04A', 1.15, 'guidao')); EL['as2'] = D(EL['astr'], cab='#3A2622', cab2='#241614', w=(.27, .35), h=1.04); EL['as3'] = D(EL['astr'], cab='#C2542A', cab2='#8A3414', barba='#C2542A', barbat=['#E8804A', '#C2542A', '#8A3414'], w=(.33, .44), h=.92)
EL['en1'] = D(EL['vinc'], bigode=None, cab='#4A3428', cab2='#2E2018', w=(.24, .32)); EL['en2'] = D(EL['ruiva'], roupa=lambda *a: B.vestido(*a, cor=('#FF9AC0', '#F0629A', '#C83E78', '#8A1E4C'), blusa='#FFFFFF')); EL['en3'] = D(EL['vinc'], cab='#CFCACF', cab2='#A09AA4', bigode=('#D9D6D8', 1.2, 'morsa'), w=(.29, .40), h=.9)
def _P1(nome, U0, sem0, sempre=()):
    def f(P, K, caras, q0, q1, U=U0, frente=None, **k): return Pessoa(nome, P if isinstance(P, list) or callable(P) else [(q0, P)], K, caras, q0, q1, U=U, sem=k.pop('sem', sem0), frente=junta(*sempre, frente), **k)
    return f
inv = _P1('inv', .61, 3, (cabelo_r, oculos_l(cor='#2A2438'))); che = _P1('che', .65, 5)
# ---------------------------------------------------------------- fishing rods
def vara_d(c, L_=3.2, k=1., boia=True, q=0, curva=.0):
    """blue rod from the origin (cork handle) upwards along -y"""
    P = [(0, .20), (0, -.25), (curva * .25, -L_ * .5), (curva, -L_)]; c.drawPath(cur(P), S(.085 * k)); c.drawPath(cur(P), S(.050 * k, AZV[1])); c.drawLine(0, .22, 0, -.20, S(.125 * k)); c.drawLine(0, .22, 0, -.20, S(.085 * k, '#DDAE70'))
    for y in (-.30, -.95, -1.6, -2.25): c.drawLine(curva * (y / -L_) ** 1.6, y, curva * (y / -L_) ** 1.6, y - .05, S(.11 * k)); c.drawLine(curva * (y / -L_) ** 1.6, y, curva * (y / -L_) ** 1.6, y - .05, S(.072 * k, '#FFC22E'))
    c.drawPath(el(-.11 * k, -.10, .115 * k, .115 * k), F('#C8D2E2')); c.drawPath(el(-.11 * k, -.10, .115 * k, .115 * k), S(.034)); c.drawPath(el(-.11 * k, -.10, .045 * k, .045 * k), F('#F8F4E8')); c.drawPath(el(-.11 * k, -.10, .045 * k, .045 * k), S(.022)); c.drawLine(-.11 * k, -.10, -.24 * k, -.18, S(.040)); c.drawPath(el(-.25 * k, -.19, .038 * k, .038 * k), F('#E8352E')); c.drawPath(el(-.25 * k, -.19, .038 * k, .038 * k), S(.020))
    if boia: x = curva + .02 + .05 * math.sin(q * .3); c.drawLine(curva, -L_, x, -L_ + .22, S(.016)); boia_d(c, x, -L_ + .30, .085 * k)
def boia_d(c, x, y, r): g = el(x, y, r, r); c.drawPath(g, F('#FFFFFF')); c.save(); c.clipPath(g, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(x - r, y - r, x + r, y), F('#E8352E')); c.restore(); c.drawPath(g, S(r * .30))
def feixe_varas(c, x, y, ang, L_=3.0, n=4, k=1., q=0, abre=5.): c.save(); c.translate(x, y); c.rotate(ang); [(c.save(), c.translate((i - (n - 1) / 2) * .075, .03 * (i % 2)), c.rotate((i - (n - 1) / 2) * abre), vara_d(c, L_ - .12 * (i % 2), k, True, q + i * 7, .05 * (i - 1.5)), c.restore()) for i in range(n)]; c.restore()
# ---------------------------------------------------------------- sun
def sol_c(c, r, q, humor='ri', chapeu=0., garfo=0.):
    """cartoon sun (centre = origin, radius r): humor 'ri' grins, 'susto' shocked, 'calmo'; chapeu 0..1 chef's hat lands on it; garfo 0..1 a big fork comes up at its side"""
    c.save(); c.scale(r, r); n = 14
    for i in range(n): a = 2 * math.pi * i / n + q * .010; k = 1.42 + .10 * math.sin(q * .25 + i * 2); g = pol([(math.cos(a - .13) * 1.06, math.sin(a - .13) * 1.06), (math.cos(a) * k, math.sin(a) * k), (math.cos(a + .13) * 1.06, math.sin(a + .13) * 1.06)]); c.drawPath(g, S(.10)); c.drawPath(g, F('#FFB01E'))
    g = el(0, 0, 1, 1); c.drawPath(g, F('#FFD83E', 1, gr((-.3, -.35), 1.5, ['#FFF6A8', '#FFD83E', '#FF9A1E'], None))); c.drawPath(g, S(.085)); [c.drawPath(el(sg * .58, .22, .17, .11), F('#FF8A3E', .55)) for sg in (-1, 1)]
    if humor == 'susto': [(c.drawPath(el(sg * .32, -.12, .23, .27), F('#FFFFFF')), c.drawPath(el(sg * .32, -.12, .23, .27), S(.065)), c.drawPath(el(sg * .32, -.08, .065, .075), F('#2E2028'))) for sg in (-1, 1)]; c.drawPath(el(0, .48, .17, .22), F('#4A1A24')); c.drawPath(el(0, .48, .17, .22), S(.060)); [c.drawLine(sg * .16, -.58, sg * .48, -.62, S(.085)) for sg in (-1, 1)]
    else: [(c.drawPath(cur([(sg * .30 - .15, -.06), (sg * .30, -.22), (sg * .30 + .15, -.06)]), S(.090))) for sg in (-1, 1)]; [c.drawPath(cur([(sg * .14, -.40), (sg * .34, -.50), (sg * .54, -.42)]), S(.075)) for sg in (-1, 1)]; g = skia.Path(); g.moveTo(-.48, .16); g.cubicTo(-.2, .26, .2, .26, .48, .16); g.cubicTo(.40, .70, -.40, .70, -.48, .16); c.drawPath(g, F('#7A1E1E')); c.save(); c.clipPath(g, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(-.6, .1, .6, .32), F('#FFFFFF')); c.drawPath(el(0, .66, .24, .14), F('#FF6A6A')); c.restore(); c.drawPath(g, S(.065))
    if chapeu > .01:
        c.save(); c.translate(0, -.78 - 1.9 * (1 - min(chapeu, 1.))); c.rotate(-8 + 3 * math.sin(q * .2)); g = cur([(-.52, -.18), (-.78, -.52), (-.50, -.86), (-.18, -.78), (.05, -1.02), (.30, -.80), (.62, -.84), (.76, -.48), (.52, -.18)], True, .8); c.drawPath(g, S(.085)); c.drawPath(g, F('#FFFFFF', 1, gl((-.7, 0), (.7, 0), ['#FFFFFF', '#F2F0F8', '#C8C4DA'], None))); [c.drawPath(cur([(u, -.24), (u * 1.1, -.50)]), S(.035, '#B8B2CC')) for u in (-.28, 0, .28)]; g = ret(-.56, -.24, .56, .08, .05); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.075)); c.restore()
    if garfo > .01:
        c.save(); c.translate(-1.22, .95 - .3 * garfo + 1.4 * (1 - garfo)); c.rotate(-24 + 7 * math.sin(q * .35)); [(c.drawLine(0, 1.1, 0, -.30, S(w, cr)), c.drawPath(cur([(-.26, -1.0), (-.25, -.52), (0, -.34), (.25, -.52), (.26, -1.0)]), S(w, cr)), c.drawLine(0, -.34, 0, -1.02, S(w, cr))) for w, cr in ((.20, '#1A1420'), (.11, '#DCE4F0'))]; g = el(.05, .55, .17, .15); c.drawPath(g, F('#FFD83E')); c.drawPath(g, S(.06)); c.restore()
    c.restore()
def sol_w(Q, q, xy, r, humor='ri', chapeu=0., garfo=0.): Q.pinta(lambda c: (c.save(), c.translate(float(xy[0]), float(xy[1]) + 5 * math.sin(q * .09)), sol_c(c, r, q, humor, chapeu, garfo), c.restore()))
def brilho_sol(Q, q, xy, r, f=.5): Q.brilho(float(xy[0]), float(xy[1]), r * 2.6, '#FFC85A', f)
def raio_sol(Q, q, A, B_, q0, w=17, cor='#FFD83E', vel=9., t_ent=12, alfa=1.):
    """straight dashed sun ray between two screen points, dashes run from A to B_, arrow head at the end"""
    A, B_ = np.array(A, float), np.array(B_, float); k = min(1., (q - q0) / float(t_ent))
    if k <= 0: return
    d = B_ - A; L_ = float(np.hypot(*d)); u = d / (L_ + 1e-6); n = np.array([-u[1], u[0]]); E_ = A + d * k; p = 62.
    def f(c):
        for a_, cr in ((w + 11, '#1A1420'), (w, cor)):
            s0 = ((q * vel) % p) - p
            while s0 < L_ * k - 34: a, b = max(0, s0), min(L_ * k - 34, s0 + p * .58); (b > a + 2) and c.drawLine(*map(float, A + u * a), *map(float, A + u * b), S(a_, cr)); s0 += p
        g = pol([tuple(E_), tuple(E_ - u * 44 + n * 25), tuple(E_ - u * 44 - n * 25)]); c.drawPath(g, S(11)); c.drawPath(g, F(cor))
    Q.pinta(f, alfa=alfa)
def coxa_f(c, k=1., q=0):
    """roast chicken leg that points up, joint at the origin"""
    c.save(); c.scale(k, k); [(c.drawLine(0, -.55, 0, -1.02, S(w, cr)), [c.drawPath(el(sg * .11, -1.08, .12 + x, .11 + x), F(cr)) for sg in (-1, 1)]) for w, x, cr in ((.26, .05, '#1A1420'), (.15, 0, '#FFF4DC'))]; g = cur([(-.34, .18), (-.42, -.18), (-.20, -.56), (0, -.70), (.20, -.56), (.42, -.18), (.34, .18)], True, .8); c.drawPath(g, F('#C8641E', 1, gl((-.4, 0), (.4, 0), ['#F2A24A', '#D0702A', '#8A3A10'], None))); c.drawPath(g, S(.085)); c.drawPath(cur([(-.24, -.10), (-.18, -.34), (-.06, -.48)]), S(.055, '#FFD89A', .9)); c.restore()
# ---------------------------------------------------------------- cloth
def vestido_l(c, s, q, larg=1.0):
    """the orange cloth held in front of the body like a ball dress"""
    a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); w = .05 * math.sin(q * .45); y0 = float((a[1] + b[1]) / 2); x0, x1 = float(a[0]), float(b[0]); y1 = y0 + 2.15; g = cur([(x0 - .05, y0 - .02), (x0 * .5, y0 + .10), (0, y0 + .02), (x1 * .5, y0 + .10), (x1 + .05, y0 - .02), (x1 + .10 * larg, y0 + .75), (x1 + .52 * larg + w, y1 - .10), (x1 * .7 + w, y1 + .06), (.30 + w, y1 - .06), (0 + w, y1 + .08), (-.30 + w, y1 - .06), (x0 * .7 + w, y1 + .06), (x0 - .52 * larg + w, y1 - .10), (x0 - .10 * larg, y0 + .75)], True, .6); c.drawPath(g, F(LJ[1], 1, gl((x0 - .4, 0), (x1 + .4, 0), list(LJ), None))); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawPath(cur([(u * .35, y0 + .1), (u * .8 + w * .5, y0 + 1.0), (u * 1.25 + w, y1 + .1)]), S(.032, LJ[2], .9)) for u in (-.85, -.5, -.15, .2, .55, .9)]; d = S(.050, '#FFF2D8'); d.setPathEffect(skia.DashPathEffect.Make([.10, .09], 0)); c.drawPath(cur([(x0 - .6 + w, y1 - .28), (0 + w, y1 - .16), (x1 + .6 + w, y1 - .28)]), d); c.restore(); c.drawPath(g, S(.046)); [mao_(c, h) for h in (a, b)]
def trouxa_l(c, s, q, f=1.):
    """bunch of orange cloth in both hands; f = size"""
    a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2
    if f > .05: w = .02 * math.sin(q * .6); g = cur([(m[0] + math.cos(t) * (.50 + .07 * math.sin(3 * t + 1) + w) * f, m[1] - .10 * f + math.sin(t) * (.30 + .05 * math.sin(4 * t)) * f) for t in np.linspace(0, 2 * math.pi, 14, endpoint=False)], True, .9); c.drawPath(g, F(LJ[1], 1, gl((0, m[1] - .4), (0, m[1] + .2), list(LJ), None))); c.drawPath(g, S(.044)); [c.drawPath(cur([(m[0] + (u - .1) * f, m[1] - .32 * f), (m[0] + u * f, m[1] - .12 * f), (m[0] + (u + .1) * f, m[1] + .08 * f)]), S(.028, LJ[2])) for u in (-.25, .02, .27)]
    [mao_(c, h) for h in (a, b)]
# ---------------------------------------------------------------- small things
def choco(c, x, y, k, derrete, q):
    """chocolate bar in a wrapper; derrete 0 stiff .. 1 soup"""
    c.save(); c.translate(x, y); c.scale(k, k); u = derrete; ba = .62 * (1 - u) + .16; g = cur([(-.22, .02), (-.23 - .05 * u, -ba * .6), (-.17 - .18 * u, -ba), (0 - .05 * u, -ba - .05 + .10 * u), (.17 + .15 * u, -ba + .02), (.23 + .04 * u, -ba * .5), (.22, .02)], True, .35 + .5 * u); c.drawPath(g, F('#7A3E1E', 1, gl((-.2, 0), (.2, 0), ['#A8602E', '#7A3E1E', '#4E2410'], None))); c.drawPath(g, S(.046))
    if u < .5: [c.drawLine(-.20, -ba * v, .20, -ba * v, S(.024, '#4E2410', 1 - 2 * u)) for v in (.33, .66)]; c.drawLine(0, -ba, 0, 0, S(.024, '#4E2410', 1 - 2 * u))
    for i, x_ in enumerate((-.20, .05, .22)): h = u * (.34 + .18 * math.sin(q * .13 + i * 2)); (h > .03) and (c.drawLine(x_, 0, x_, h, S(.115)), c.drawLine(x_, -.05, x_, h, S(.072, '#7A3E1E')))
    g = pol([(-.27, -.04), (-.17, -.10), (-.07, -.03), (.03, -.10), (.13, -.03), (.21, -.10), (.28, -.03), (.25, .46), (-.25, .46)]); c.drawPath(g, F('#E8352E', 1, gl((-.25, 0), (.25, 0), ['#FF7A66', '#E8352E', '#A81E22'], None))); c.drawPath(g, S(.046)); g = ret(-.25, .12, .25, .30); c.drawPath(g, F('#FFF2D8')); [c.drawLine(-.16 + i * .08, .21, -.12 + i * .08, .21, S(.045, '#E8352E')) for i in range(5)]; c.restore()
def bolha_ch(Q, q, P, r, sem=0):
    """wobbling ball of liquid chocolate in the air"""
    p, z, f = proj(q, P); k = f / z * r
    if z < .3: return
    g = cur([(float(p[0]) + math.cos(a) * k * (1 + .12 * math.sin(2 * a + q * .21 + sem) + .06 * math.sin(3 * a - q * .3)), float(p[1]) + math.sin(a) * k * (1 - .10 * math.sin(2 * a + q * .21 + sem))) for a in np.linspace(0, 2 * math.pi, 16, endpoint=False)], True, 1.); Q.pinta(lambda c: (c.drawPath(g, F('#7A3E1E', 1, gr((float(p[0]) - k * .3, float(p[1]) - k * .35), k * 1.4, ['#C07A42', '#7A3E1E', '#4E2410'], None))), c.drawPath(g, S(k * .16)), c.drawPath(cur([(float(p[0]) - k * .55, float(p[1]) - k * .1), (float(p[0]) - k * .42, float(p[1]) - k * .45), (float(p[0]) - k * .1, float(p[1]) - k * .62)]), S(k * .14, '#FFE2C0', .9))))
def leque(lado='D', k=1.):
    """checklist used as a fan"""
    def f(c, s, q): x, y = mao_de(s, lado); c.save(); c.translate(x, y); c.rotate(24 * math.sin(q * .9)); c.scale(k, k); g = ret(-.24, -.62, .24, .04, .03); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.044)); [c.drawLine(-.15, -.50 + i * .11, .15, -.50 + i * .11, S(.026, '#8A96B4')) for i in range(4)]; c.restore(); mao_(c, (x, y))
    return f
def cracha(lado='D', quando=lambda q: True, k=1.):
    """badge with a photo and the word JOB"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); cracha_d(c, x, y - .30 * k, k, 4 * math.sin(q * .2)); mao_(c, (x, y))
    return f
def cracha_d(c, x, y, k=1., ang=0.): c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); g = ret(-.25, -.34, .25, .30, .05); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.044)); c.drawPath(ret(-.25, -.34, .25, -.20, .03), F('#2F6FE0')); c.drawPath(el(0, -.04, .105, .105), F('#FCFAF7')); c.drawPath(el(0, -.04, .105, .105), S(.026)); g = pol([(-.10, -.07), (-.12, -.16), (-.02, -.13), (.04, -.19), (.12, -.13), (.10, -.07)]); c.drawPath(g, F('#E8642A')); c.drawPath(g, S(.018)); letra_m(c, 'JOB', 0, .18, .19, '#E8352E', esp=0); c.drawPath(g, S(.010)); c.restore()
def lupa_m(lado='D', k=1.):
    """magnifying glass in front of an eye, the eye looks huge in it"""
    def f(c, s, q):
        x, y = mao_de(s, lado); P = olhos_px(s); i = 1 if lado == 'D' else 0; ex, ey = P[i]; r = .30 * k; a = math.atan2(y - ey, x - ex); hx, hy = ex + math.cos(a) * r, ey + math.sin(a) * r; c.drawLine(hx, hy, x, y, S(.130)); c.drawLine(hx, hy, x, y, S(.080, '#8A4A24')); g = el(ex, ey, r, r); c.drawPath(g, F('#E8F8FF')); c.save(); c.clipPath(g, doAntiAlias=True); gx = .03 * math.sin(q * .3); c.drawPath(el(ex + gx, ey + .01, .215, .215), F('#FFFFFF')); c.drawPath(el(ex + gx, ey + .01, .215, .215), S(.034)); c.drawPath(el(ex + gx * 1.8, ey + .02, .085, .085), F('#2E2028')); c.drawPath(el(ex + gx * 1.8 - .03, ey - .015, .026, .026), F('#FFFFFF')); c.restore(); c.drawPath(g, S(.090)); c.drawPath(g, S(.048, '#FFC84A')); c.drawPath(cur([(ex - .20, ey - .06), (ex - .14, ey - .17), (ex - .03, ey - .22)]), S(.030, '#FFFFFF', .9)); mao_(c, (x, y), 1.1)
    return f
def chupeta(c, x, y, k=1., cor='#FF5A8A'): c.save(); c.translate(x, y); c.scale(k, k); g = el(0, 0, .155, .100); c.drawPath(g, F(cor)); c.drawPath(g, S(.040)); g = el(0, .03, .070, .070); c.drawPath(g, S(.085)); c.drawPath(g, S(.045, '#FFE24A')); c.restore()
def dorme_f(Q, q, P, U, nome, sem=0, cor='#FF5A8A', ang=0., acorda=-1):
    """sleeping head from the front with a pacifier; P = middle of the head. Before frame acorda he is awake, hot and sweating"""
    w = q < acorda
    b = math.sin(q * .09 + sem); p = D(ang=ang + 2.5 * b, vira=.03 * b, sobe=.02, q=q, cara=dict(o='meio', b='onda', s=(-.01, -18, -.01, -18), g=(0, .3)) if w else dict(o='dorme', b='sorriso', s=(-.02, -4, -.02, -4), g=(0, 0)), reb=(1, 1, 0, 1)); ch = D(EL[nome], bigode=None) if not EL[nome].barba else EL[nome]
    def f(c): cabeca(c, EL[nome], p); c.save(); c.rotate(p.ang); chupeta(c, p.vira * 1.1, .245 + .012 * math.sin(q * .55 + sem), salta(q - acorda, .9, .4, .6) if acorda > 0 else 1., cor) if not w else [suor(c, None, q + d, 0, 9999, g) for d, g in ((0, 1), (11, -1))]; c.restore()
    return sprite(Q, q, P, U, f, (-1.1, 1.1, -1.1, 1.1), sombra=0)
def choro(c, s, q, q0=0):
    """two fountains of tears"""
    if s.p.nuca: return
    for sg, (x, y) in zip((-1, 1), olhos_px(s)):
        for w, cr in ((.120, '#1E5A9A'), (.075, '#7AD0FF')): c.drawPath(cur([(x + sg * .05, y + .04), (x + sg * .22, y - .10 + .02 * math.sin(q * .7)), (x + sg * .40, y + .10), (x + sg * .48, y + .55)]), S(w, cr))
        for i in range(3): t = ((q * .075 + i / 3. + (.15 if sg > 0 else 0)) % 1.); c.save(); c.translate(x + sg * (.48 + .14 * t), y + .50 + .75 * t); gota_a(c, .075 * (1 - .4 * t)); c.restore()
def umbrela(c, k=1., q=0):
    """open orange umbrella; origin = the hand, shaft along -y, crook handle below, top of the cloth at y = -2.2, its tip at -2.36"""
    c.save(); c.scale(k, k)
    for w, cr in ((.125, '#1A1420'), (.075, '#C8D2E2')): c.drawLine(0, .30, 0, -2.30, S(w, cr))
    h = [(0, .18), (0, .52), (.08, .70), (.24, .72), (.33, .58)]; c.drawPath(cur(h), S(.175)); c.drawPath(cur(h), S(.120, '#DDAE70')); R_, y0 = 1.18, -1.42; n = 4; U_ = [-1 + 2 * i / n for i in range(n + 1)]; X_ = [R_ * math.sin(u * math.pi / 2) for u in U_]; g = skia.Path(); g.moveTo(-R_, y0); g.cubicTo(-R_ * .98, y0 - .62, -R_ * .48, -2.20, 0, -2.20); g.cubicTo(R_ * .48, -2.20, R_ * .98, y0 - .62, R_, y0)
    for a, b in zip(X_[::-1], X_[::-1][1:]): g.quadTo((a + b) / 2, y0 - .20, b, y0)
    g.close(); c.drawPath(g, F(LJ[1], 1, gl((-R_, 0), (R_, 0), list(LJ), None))); c.save(); c.clipPath(g, doAntiAlias=True)
    for a, b in ((X_[0], X_[1]), (X_[2], X_[3])): p = skia.Path(); p.moveTo(0, -2.2); p.cubicTo(a * .75, -2.12, a, y0 - .5, a, y0 + .1); p.lineTo(b, y0 + .1); p.cubicTo(b, y0 - .5, b * .75, -2.12, 0, -2.2); p.close(); c.drawPath(p, F('#FFC266', .55))
    d = S(.040, '#FFF2D8'); d.setPathEffect(skia.DashPathEffect.Make([.09, .08], 0)); c.drawPath(cur([(-R_, y0 - .10), (-R_ * .5, y0 - .25), (0, y0 - .28), (R_ * .5, y0 - .25), (R_, y0 - .10)]), d); c.restore()
    for x in X_[1:-1]: p = skia.Path(); p.moveTo(0, -2.2); p.cubicTo(x * .75, -2.12, x, y0 - .5, x, y0); c.drawPath(p, S(.034, LJ[2]))
    c.drawPath(g, S(.058)); c.drawLine(0, -2.20, 0, -2.36, S(.10)); c.drawLine(0, -2.20, 0, -2.34, S(.05, '#E8352E')); c.restore()
def janela_cap(Q, q, P, U, nomes, dirx=(1, 0, 0)):
    """round window with squeezed astronauts behind it; P = world point of its middle"""
    p, z, f = proj(q, P); k = f / z * U
    def d(c):
        c.save(); c.translate(float(p[0]), float(p[1])); c.scale(k, k); g = el(0, 0, 1, 1); c.drawPath(el(0, 0, 1.14, 1.14), F('#FFC22E')); c.drawPath(el(0, 0, 1.14, 1.14), S(.07)); c.drawPath(g, F('#26346E')); c.save(); c.clipPath(g, doAntiAlias=True)
        for i, n_ in enumerate(nomes): x = (-.50, .50, .0)[i]; y = (.10, .16, .46)[i] + .03 * math.sin(q * .22 + i * 2); c.save(); c.translate(x, y); c.scale(.98, .98); cabeca(c, EL[n_], D(ang=(-12, 11, 0)[i] + 4 * math.sin(q * .12 + i), vira=(.05, -.05, 0)[i], sobe=0, q=q, cara=dict(o=('feliz', 'ponto', 'anel')[i], b=('dentes', 'sorriso', 'dentes')[i], s=(-.03, -6, -.03, -6), g=(.5 * math.sin(q * .05), 0)), reb=(1, 1, 0, 1))); c.restore()
        c.restore(); c.drawPath(cur([(-.78, -.25), (-.62, -.58), (-.25, -.80)]), S(.09, '#FFFFFF', .8)); c.drawPath(g, S(.085)); c.restore()
    Q.pinta(d)
# ---------------------------------------------------------------- white sleeves (the automatic tones make light cloth grey)
def _branca(nome, tom3=('#A9A4C0', '#F1EFF6', '#FFFFFF')):
    r = B.pano(EL[nome]); [B._tm.__setitem__(x, (tom3[0], x, tom3[2]) if i else (tom3[0], tom3[1], tom3[2])) for i, x in enumerate(r if isinstance(r, tuple) else (r,)) if isinstance(x, str) and i == 0]; return r
[_branca(n_) for n_ in ('che', 'as1', 'as2', 'as3', 'en1', 'en3')]
B._tm[B.pano(EL['as1'])[1]] = ('#A4AAC4', '#E8ECF5', '#FFFFFF')
def demitido(lado='E', quando=lambda q: True):
    """pink slip FIRED, wider than in trem2d"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); c.save(); c.translate(x, y - .34); c.rotate(-5 + 4 * math.sin(q * .2)); g = ret(-.60, -.32, .60, .32, .02); c.drawPath(g, F('#FFC2D4', 1, gl((0, -.3), (0, .3), ['#FFE2EC', '#FFB4CA'], None))); c.drawPath(g, S(.044)); letra_m(c, 'FIRED', 0, .015, .29, '#D8202E', esp=0); c.restore(); mao_(c, (x, y))
    return f
