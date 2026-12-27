# caneta2d.py : the exam story in 2D: pupil with a cowlick, teacher, doctor, footballers, ELEVEN DOGS (sitting, walking, jumping, coming), bird, whistle waves, puffed cheeks, see-through chest with the pen cap, straw, graduation caps
from livro2d import *
from escada2d import nota_m, estrela2
from aviao2d import _H
import parque2d, coelho2d, dedo2d, bonecos as _B, skia, cv2
from caneta_medidas import *
# ---------------------------------------------------------------- cast
AZC = ('#7AB4FF', '#3A7AF0', '#1E4CB4')                                  # blue of the pen cap
def _colete_t(c, w, h, t, k, cor=('#5AD0BE', '#22A896', '#168072', '#0A4A44')):
    """teal knitted vest over a white shirt with an orange tie"""
    a, b = w; x = t * .6; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.2), F(cor[1], 1, gl((-b, 0), (b, 0), list(cor), [0, .25, .62, 1])))
    for y in np.arange(.10, h, .085): c.drawPath(cur([(u, y + (.018 if i % 2 else -.018)) for i, u in enumerate(np.arange(-b * 1.2, b * 1.25, .055))]), S(.010, cor[2], .55))
    [c.drawLine(-b * 1.3, y * h, b * 1.3, y * h, S(.034, '#FFE9B8')) for y in (.70, .78)]
    if k: return
    g = pol([(x - .17, -.08), (x + .17, -.08), (x, .36 * h)]); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.020)); g = pol([(x - .045, .0), (x + .045, .0), (x + .060, .24 * h), (x, .33 * h), (x - .060, .24 * h)]); c.drawPath(g, F('#FF8A2E')); c.drawPath(g, S(.014))
    for s in (-1, 1): g = pol([(x + s * .01, .02), (x + s * .17, -.09), (x + s * .20, .05), (x + s * .08, .11)]); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.014))
EL['alun'] = D(EL['vinc'], roupa=_colete_t, cab='#A8562A', cab2='#6E3214', w=(.25, .325), h=.98, perna=.11, **_H)
def _vest_p(c, w, h, t, k):
    vestido(c, w, h, t, k, ('#D86A8E', '#B23A64', '#8A2648', '#521228')); x = t * .6
    if not k: [(c.drawPath(g, F('#FFF6EA')), c.drawPath(g, S(.014))) for s in (-1, 1) for g in (pol([(x, .04), (x + s * .20, -.06), (x + s * .19, .09), (x + s * .06, .13)]),)]; c.drawPath(el(x, .10, .035, .045), F('#FFC83E')); c.drawPath(el(x, .10, .035, .045), S(.013))
EL['profa'] = D(EL['moderna'], roupa=_vest_p, chapeu='coque', cab='#C9C4CC', cab2='#8E8894', topo=-.262, cabk=.6, h=1.10, w=(.225, .34))
EL['dout'] = D(EL['vinc'], cab='#4A3228', cab2='#2C1C16', w=(.26, .345), h=1.02, **dict(_H, bigode=('#4A3228', 1.05, 'escova')))
def _camisa(cor, num): 
    def f(c, w, h, t, k): simples(c, w, h, t, k, cor, botoes=None, bolso=False, barra='#FFFFFF'); [c.drawLine(-w[1] * 1.3, y * h, w[1] * 1.3, y * h, S(.05, '#FFFFFF')) for y in (.62,)]
    return f
VME = ('#FF8A7A', '#E8402E', '#B82A22', '#6E1414'); AZE = ('#8AB8FF', '#3E7CE8', '#2A58B4', '#16306E')
for i, (b, cr) in enumerate((('pas0', VME), ('pas1', AZE), ('viz8', VME), ('vm2', AZE), ('pas3', VME), ('viz6', AZE))): EL['jog%d' % i] = D(EL[b], roupa=_camisa(cr, i))
EL['juizf'] = D(EL['vinc'], roupa=lambda *a: simples(*a, cor=('#6A6678', '#2E2A3A', '#1E1B28', '#0E0C14'), bolso=True, botoes='#FFE07A'), cab='#2E2428', cab2='#1C1418', w=(.27, .36), h=.96, **dict(_H, bigode=('#2A2024', 1.1, 'guidao')))
EL['pijh'] = D(EL['alun'], roupa=lambda *a: simples(*a, cor=('#EAF6FF', '#BFE0F4', '#93BEDC', '#4E7A9A'), bolso=False, botoes='#FFFFFF'))
TURMA_ = ('pas0', 'vf1', 'vm1', 's_corr', 'vf2', 'viz6', 'vm3', 'vf0', 'pas1', 'vizinho', 'pas3', 'viz7', 'vm2', 'pas2', 'viz8', 'mae', 's_barba', 'filho', 'atend', 's_marrom')
class AtorC(Ator):
    """actor whose head can turn purple (roxo(q) 0..1)"""
    def __init__(s, *a, roxo=None, **k): s.froxo = roxo; super().__init__(*a, **k)
    def desenho(s, q):
        r = super().desenho(q); u = s.froxo(q) if s.froxo else 0.
        if u > .01: r[1].roxo = float(u)
        return r
LER_ = dict(E=(.32, .58, -.47), D=(.32, .58, -.47))
def aluno(nome, i, j, K, caras, q0, q1, U=.58, z=0., pos=None, **k):
    """somebody behind desk (i, j), or on a seat at pos"""
    k.setdefault('Lp', 1.12); x, y = cad(i, j) if pos is None else pos; K = {a: dict(d) for a, d in K.items()}; a0 = min(K)
    for a, d in K.items():
        if a == a0: d.setdefault('ag', .52); d.setdefault('fr', -13); [d.setdefault(e, LER_[e]) for e in 'ED']
        elif d.get('ag') is not None: d['ag'] += .52
    return AtorC(nome, [(q0, (x, y, z))], K, caras, q0, q1, U=U, pes='sentado', sombra=0, anda=False, **k)
def escreve(K, q0, q1, lado='D', passo=5, p=(.30, .58, -.46)):
    """arm keys of a writing hand"""
    for n, a in enumerate(range(q0, q1, passo)): K[a] = dict(K.get(a, {}), **{lado: (p[0] + (.05 if n % 2 else -.04) - .10 * ((n % 8) / 8.), p[1], p[2] + (.035 if n % 2 else 0)), 'ramp': 3})
    return K
# ---------------------------------------------------------------- things on the head and in the hands
def _ang(c, s): c.rotate(s.p.ang or 0)
def topete(cor=('#C8703A', '#A8562A')):
    """cowlick: three stiff hairs that lag behind"""
    def f(c, s, q):
        if s.p.nuca: pass
        c.save(); _ang(c, s); b = .05 * math.sin(q * .21) - float(s.p.ang or 0) * .010
        for x, h, d in ((-.07, .20, -.10), (.03, .29, .05), (.11, .19, .16)): g = cur([(x - .045, -.44), (x + d * .4 + b * .4 - .02, -.44 - h * .6), (x + d + b, -.45 - h), (x + d * .5 + b * .4 + .045, -.44 - h * .5), (x + .05, -.43)], False, .6); c.drawPath(g, S(.05)); c.drawPath(g, F(cor[1])); c.drawPath(cur([(x, -.45), (x + d * .45 + b * .4, -.45 - h * .5)]), S(.018, cor[0]))
        c.restore()
    return f
def oculos_v(cor='#E8322E'):
    """narrow red glasses with a chain"""
    def f(c, s, q):
        p = s.p
        if p.nuca or p.costas: return
        x = (p.vira or 0) * 1.02; y = .045 + (p.sobe or 0); c.save(); _ang(c, s); c.drawLine(x - .30, y - .02, -.47, y - .05, S(.030, cor)); c.drawLine(x + .30, y - .02, .47, y - .05, S(.030, cor))
        for sg in (-1, 1): g = cur([(x + sg * .02, y - .055), (x + sg * .17, y - .085), (x + sg * .315, y - .105), (x + sg * .28, y + .05), (x + sg * .15, y + .095), (x + sg * .035, y + .05)], True, .7); c.drawPath(g, F('#E6F6FF', .28)); c.drawPath(g, S(.052)); c.drawPath(g, S(.028, cor))
        c.restore()
    return f
def espelho_m(c, s, q):
    """doctor: head band with round mirror, stethoscope"""
    p = s.p; x = (p.vira or 0) * 1.05; N = s.N - s.Hc; k = 0 if (p.nuca or p.costas) else 1
    if k:
        g = cur([(N[0] - .17, N[1] - .02), (N[0] - .16, N[1] + .30), (N[0] + .02, N[1] + .46), (N[0] + .16, N[1] + .26), (N[0] + .17, N[1] - .02)]); c.drawPath(g, S(.062)); c.drawPath(g, S(.034, '#3A72C8')); c.drawPath(el(N[0] + .02, N[1] + .50, .068, .068), F('#D8E0EA')); c.drawPath(el(N[0] + .02, N[1] + .50, .068, .068), S(.024))
    c.save(); _ang(c, s); g = cur([(-.485, -.17), (-.25, -.255), (x, -.27), (.25, -.255), (.485, -.17)]); c.drawPath(g, S(.085)); c.drawPath(g, S(.055, '#5A6478'))
    if k: c.drawPath(el(x + .02, -.34, .15, .15), F('#E8F4FF', 1, gr((x - .03, -.39), .2, ['#FFFFFF', '#BFD8EA', '#7A9AB8'], None))); c.drawPath(el(x + .02, -.34, .15, .15), S(.034)); c.drawPath(el(x + .02, -.34, .035, .035), F('#3A4458'))
    c.restore()
def caneta_m(lado='D', ang=28., quando=lambda q: True, L=.62):
    """the pen without its cap"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); a = ang(q) if callable(ang) else ang; c.save(); c.translate(x, y); c.rotate(a); g = ret(-.042, -L * .74, .042, L * .20, .02); c.drawPath(g, S(.05)); c.drawPath(g, F('#F6FAFF', 1, gl((-.04, 0), (.04, 0), ['#FFFFFF', '#DCE8F8', '#A8BCD8'], None))); c.drawLine(0, -L * .66, 0, L * .12, S(.024, AZC[1])); g = pol([(-.040, L * .20), (.040, L * .20), (.012, L * .32), (-.012, L * .32)]); c.drawPath(g, F('#E8B44A')); c.drawPath(g, S(.018)); g = ret(-.046, -L * .80, .046, -L * .70, .015); c.drawPath(g, F(AZC[1])); c.drawPath(g, S(.02)); c.restore()
    return f
def bochecha(f):
    """puffed cheeks: f(q) 0..1"""
    def g(c, s, q):
        u = f(q); p = s.p
        if u < .05 or p.nuca or p.costas: return
        x = (p.vira or 0) * 1.0; rx = p.roxo or 0; cl = ('#FFFDFB', '#EADDEA') if rx < .28 else ('#B86CE6', '#8A3CC0'); c.save(); _ang(c, s)
        for sg in (-1, 1): X = float(np.clip(x + sg * (.255 + .03 * u), -.375, .375)); r = .110 + .062 * u; e = el(X, .255, r, r * .92); c.drawPath(e, F(cl[0], 1, gr((X - .05, .21), r * 1.3, list(cl), None))); a0 = -100 if sg > 0 else 60; q_ = skia.Path(); q_.addArc(skia.Rect.MakeLTRB(X - r, .255 - r * .92, X + r, .255 + r * .92), a0, 220); c.drawPath(q_, S(.030)); c.drawPath(cur([(X - sg * .02 - .03, .195), (X + .02, .18)]), S(.018, '#FFFFFF', .8))
        c.drawPath(el(x * 1.12, .225, .030, .034), F('#4A1A24')); c.drawPath(el(x * 1.12, .225, .030, .034), S(.022)); c.restore()
    return g
def tampinha(c, k=1., ang=0., furo=True):
    """little blue pen cap, 1 unit long, closed end with the hole up"""
    c.save(); c.scale(k, k); c.rotate(ang); g = cur([(-.13, -.44), (-.10, -.50), (.10, -.50), (.13, -.44), (.17, 0), (.20, .48), (-.20, .48), (-.17, 0)], True, .35); c.drawPath(g, S(.10)); c.drawPath(g, F(AZC[1], 1, gl((-.2, 0), (.2, 0), list(AZC), None))); q = ret(.13, -.40, .27, .22, .05); c.drawPath(q, S(.07)); c.drawPath(q, F(AZC[1])); c.drawLine(-.08, -.36, -.10, .34, S(.035, '#CFE2FF', .9)); furo and (c.drawPath(el(0, -.49, .07, .035), F('#0A1022')), c.drawPath(el(0, -.49, .07, .035), S(.02, '#CFE2FF'))); c.restore()
def peito_rx(on=lambda q: 1., r=.33, ar=lambda q: 0., y=.42):
    """round window into the chest: windpipe with the pen cap stuck in it. on(q) = how open, ar(q) = air that rushes through the hole"""
    def f(c, s, q):
        k = on(q)
        if k < .03: return
        N = s.N - s.Hc; c.save(); c.translate(float(N[0]), float(N[1]) + y); c.scale(k * r, k * r); e = el(0, 0, 1, 1); c.drawPath(e, S(.30)); c.drawPath(e, S(.17, '#FFFFFF')); c.drawPath(e, F('#123A66', 1, gr((-.2, -.3), 1.4, ['#2A72A8', '#123A66', '#0A2044'], None))); c.save(); c.clipPath(e, doAntiAlias=True)
        for sg in (-1, 1):
            g = cur([(sg * .20, .52), (sg * .62, .10), (sg * .92, .42), (sg * .98, 1.2), (sg * .30, 1.2)], True, .7); b = 1 + .05 * ar(q); c.drawPath(g, F('#FF9AA8', .55)); c.drawPath(g, S(.06, '#FFC8CE', .8))
        g = pol([(-.24, -1.2), (.24, -1.2), (.24, .52), (.62, .98), (.36, 1.1), (0, .70), (-.36, 1.1), (-.62, .98), (-.24, .52)]); c.drawPath(g, S(.15, '#FFFFFF')); c.drawPath(g, F('#FFB4BC', 1, gl((-.24, 0), (.24, 0), ['#FFD6D8', '#FFB4BC', '#E8808E'], None))); [c.drawPath(cur([(-.22, v), (0, v + .05), (.22, v)]), S(.045, '#E8808E')) for v in (-.86, -.64, .50)]
        a = ar(q)
        if a > .03: [c.drawPath(el(.07 * math.sin(i * 2.1 + q * .9), -.52 - ((q * .13 + i * .17) % .62), .045, .06), F('#FFFFFF', min(1, a * 1.4))) for i in range(5)]
        c.save(); c.translate(.0, -.02 + .03 * math.sin(q * 2.2) * min(a, 1)); tampinha(c, .98, 4 * math.sin(q * 1.9) * min(a, 1)); c.restore(); c.drawPath(cur([(-.72, -.42), (-.52, -.66), (-.24, -.80)]), S(.09, '#FFFFFF', .55)); c.restore(); c.restore()
    return f
# ---------------------------------------------------------------- the whistle
def _onda(c, r, a, w, cor): p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(-r, -r, r, r), a - 34, 68); c.drawPath(p, S(w + 9, '#1A1420')); c.drawPath(p, S(w, cor))
def ondas(Q, q, P, f, dir_=0., tam=.55, cor='#FFE04A', n=3):
    """sound waves that fly away from a point of the world; f = force now (0 = nothing), dir_ in degrees on the screen (0 = right, -90 = up)"""
    if f < .05: return
    p, z, fl = proj(q, P); k = fl / z * tam
    def g(c):
        c.save(); c.translate(float(p[0]), float(p[1]))
        for i in range(n): u = ((q * .16 + i / n) % 1.); al = math.sin(math.pi * u) ** .6 * min(1, f * 1.3); c.save(); c.saveLayerAlpha(None, int(255 * max(0, al))); _onda(c, k * (.35 + 1.0 * u), dir_, k * .085 * (1.2 - .5 * u), cor); c.restore(); c.restore()
        c.restore()
    Q.pinta(g)
def boca_de(s, y=.23): p = na_cabeca(s, (s.p.vira or 0) * 1.12, y); return p
def ondas_b(Q, q, s, f, dirs=(-20, 200), tam=.62, n=3, cor='#FFE04A'):
    """waves on both sides of somebody's mouth (call after drawing him)"""
    if f < .05: return
    p = na_cabeca(s, 0, .16); k = s.m.D * tam
    def g(c):
        c.save(); c.translate(float(p[0]), float(p[1]))
        for d in dirs:
            for i in range(n): u = ((q * .15 + i / n) % 1.); al = math.sin(math.pi * u) ** .6 * min(1, f * 1.3); c.save(); c.saveLayerAlpha(None, int(255 * max(0, al))); _onda(c, k * (.82 + .95 * u), d, k * .10 * (1.25 - .5 * u), cor); c.restore(); c.restore()
        c.restore()
    Q.pinta(g)
def rajada(Q, q, s, q0, dur=16, n=22, seed=1):
    """blast of breath: white streaks shoot out of the mouth in a cone towards the lens"""
    t = q - q0
    if not 0 <= t < dur: return
    r = random.Random(seed); p = na_cabeca(s, 0, .22); D_ = s.m.D; L = []
    for i in range(n): a = r.uniform(0, 6.283); v = r.uniform(.6, 1.5); d0 = (.45 + v * t * .16) * D_; d1 = d0 + D_ * r.uniform(.18, .5); L.append((math.cos(a), math.sin(a), d0, d1, r.uniform(.4, 1)))
    Q.pinta(lambda c: [c.drawLine(float(p[0] + x * a), float(p[1] + y * a), float(p[0] + x * b), float(p[1] + y * b), S(D_ * .030 * w, '#FFFFFF', (1 - t / dur) * .9)) for x, y, a, b, w in L])
# ---------------------------------------------------------------- dogs. Unit = sitting dog about 1.6 high, feet on y = 0
CAR = ('#F2C07A', '#DE9A4A', '#A86A2A'); PRT = ('#6A6070', '#3A3440', '#211D28'); BRN = ('#FFFFFF', '#F4EEE6', '#CFC4CC'); CZN = ('#C2C8D2', '#949CAC', '#5E6676'); MRR = ('#B8784A', '#8A5230', '#5A3018'); CRM = ('#FFF0CE', '#F4DCA8', '#C8A870'); RSD = ('#FFD8E2', '#FFB4C8', '#D88098')
CAES = [dict(cor=CAR, foc=BRN, ore=MRR, tipo='caida', col='#E8322E'), dict(cor=BRN, foc=BRN, ore=PRT, tipo='caida', manchas=PRT, col='#3E8AE0'), dict(cor=PRT, foc=CAR, ore=PRT, tipo='pe', col='#FFC83E', sobr=CAR), dict(cor=CZN, foc=BRN, ore=CZN, tipo='pe', col='#E8322E', mask=BRN), dict(cor=RSD, foc=RSD, ore=RSD, tipo='pompom', col='#8A5AE0', topo=True), dict(cor=MRR, foc=CRM, ore=MRR, tipo='caida', col='#4AC06A', esc=.86), dict(cor=CRM, foc=BRN, ore=CAR, tipo='meia', col='#3E8AE0', olho=MRR), dict(cor=CRM, foc=PRT, ore=PRT, tipo='meia', col='#E8322E', esc=.80), dict(cor=CAR, foc=CRM, ore=CAR, tipo='grande', col='#FF6AA0', esc=.70), dict(cor=CZN, foc=BRN, ore=PRT, tipo='meia', col='#FFC83E', barba=True), dict(cor=BRN, foc=BRN, ore=CAR, tipo='caida', col='#4AC06A', olho=CAR)]
WD = .042
def _pel(c, p, cor, a=(-.3, -1), b=(.3, 0)): c.drawPath(p, S(WD * 2)); c.drawPath(p, F(cor[1], 1, gl(a, b, list(cor), None)))
def _orelha(c, sg, R, tipo, lag=0.):
    cor = R['ore']
    if tipo == 'caida': g = cur([(sg * .20, -.27), (sg * .38, -.24), (sg * (.50 + lag), .06), (sg * (.45 + lag), .30), (sg * (.33 + lag), .27), (sg * .29, .0)], True, .8); _pel(c, g, cor, (sg * .5, -.2), (sg * .3, .3))
    elif tipo in ('pe', 'grande'): k = 1. if tipo == 'pe' else 1.45; g = pol([(sg * .10, -.26), (sg * (.27 + lag) * k ** .6, -.62 * k), (sg * .38, -.14)]); c.drawPath(g, S(WD * 2.2)); c.drawPath(g, F(cor[1])); g = pol([(sg * .17, -.29), (sg * (.26 + lag) * k ** .6, -.52 * k), (sg * .32, -.20)]); c.drawPath(g, F('#F0A0A8'))
    elif tipo == 'meia': g = cur([(sg * .12, -.29), (sg * .28, -.47), (sg * (.45 + lag), -.38), (sg * (.52 + lag), -.10), (sg * .37, -.13)], True, .55); _pel(c, g, cor, (sg * .2, -.4), (sg * .5, -.1))
    elif tipo == 'pompom': [(_pel(c, el(sg * (x + lag), y, r, r), cor, (sg * .4, -.2), (sg * .4, .3))) for x, y, r in ((.40, -.10, .13), (.46, .08, .15), (.43, .25, .13))]
def cara_cao(c, R, q=0, ang=0., g=(0, 0), boca_='', olho_='anel', lingua=0., lag=0., lapis=False, papel=None, chap=0., pu=.034, fala=0.):
    """dog head from the front, radius about .38, origin in the middle"""
    c.save(); c.rotate(ang); t = R['tipo']; gz = g
    if t != 'caida' and t != 'meia' and t != 'pompom': [_orelha(c, s, R, t, lag * s) for s in (-1, 1)]
    h = cur([(0, -.36), (.25, -.31), (.385, -.06), (.33, .20), (.17, .345), (0, .37), (-.17, .345), (-.33, .20), (-.385, -.06), (-.25, -.31)], True, .95); _pel(c, h, R['cor'], (-.3, -.35), (.3, .35)); c.save(); c.clipPath(h, doAntiAlias=True)
    if R.get('mask'): [c.drawPath(el(s * .16, .02, .17, .22), F(R['mask'][1])) for s in (-1, 1)]
    if R.get('olho'): c.drawPath(el(-.17, -.07, .18, .20), F(R['olho'][1]))
    if R.get('manchas'): [c.drawPath(el(x, y, r, r * .9), F(R['manchas'][1])) for x, y, r in ((.24, -.22, .08), (-.05, -.28, .055), (-.30, .10, .045), (.30, .12, .05))]
    if R.get('sobr'): [c.drawPath(el(s * .15, -.21, .055, .035), F(R['sobr'][1])) for s in (-1, 1)]
    c.restore()
    if t in ('caida', 'meia', 'pompom'): [_orelha(c, s, R, t, lag * s) for s in (-1, 1)]
    if R.get('topo'): [_pel(c, el(x, y, r, r), R['cor'], (x, y - r), (x, y + r)) for x, y, r in ((-.14, -.37, .13), (.14, -.37, .13), (0, -.45, .16))]
    m = cur([(-.20, .09), (-.10, .0), (0, .02), (.10, .0), (.20, .09), (.18, .24), (.07, .30), (0, .28), (-.07, .30), (-.18, .24)], True, .9); c.drawPath(m, F(R['foc'][0] if R['foc'] is not PRT else R['foc'][1])); c.drawPath(m, S(.018, R['cor'][2], .8))
    if R.get('barba'): [(_pel(c, g, BRN, (0, .1), (0, .5))) for g in (cur([(-.21, .13), (0, .20), (.21, .13), (.20, .40), (.07, .47), (0, .42), (-.07, .47), (-.20, .40)], True, .7),)]
    if fala > .05: b = cur([(-.09, .19), (0, .17), (.09, .19), (.06, .19 + .17 * fala), (0, .21 + .19 * fala), (-.06, .19 + .17 * fala)], True, .8); c.drawPath(b, F('#5A1A26')); c.drawPath(b, S(.024)); c.drawPath(el(0, .19 + .13 * fala, .045, .035), F('#FF8A9A'))
    else: c.drawPath(cur([(-.11, .17), (-.05, .215), (0, .17), (.05, .215), (.11, .17)]), S(.026))
    if lingua > .05: g = cur([(-.055, .20), (.055, .20), (.06, .20 + .15 * lingua), (0, .23 + .17 * lingua), (-.06, .20 + .15 * lingua)], True, .7); c.drawPath(g, F('#FF7A8E')); c.drawPath(g, S(.022)); c.drawLine(0, .21, 0, .19 + .13 * lingua, S(.012, '#C84A5E'))
    n = cur([(-.075, .035), (0, .015), (.075, .035), (.05, .10), (0, .125), (-.05, .10)], True, .8); c.drawPath(n, F('#241C28')); c.drawPath(el(-.025, .045, .018, .012), F('#FFFFFF', .85))
    for s in (-1, 1):
        x, y = s * .145, -.075
        if olho_ == 'feliz': c.drawPath(cur([(x - .07, y + .02), (x, y - .05), (x + .07, y + .02)]), S(.040)); continue
        if olho_ == 'fecho': c.drawLine(x - .06, y, x + .06, y, S(.034)); continue
        c.drawPath(el(x, y, .088, .098), F('#FFFFFF')); c.drawPath(el(x, y, .088, .098), S(.026)); c.drawPath(el(x + gz[0] * .035, y + gz[1] * .035, pu, pu * 1.12), F('#1E1824')); c.drawPath(el(x + gz[0] * .035 - .01, y + gz[1] * .035 - .014, .010, .010), F('#FFFFFF'))
    if lapis: c.save(); c.translate(0, .20); c.rotate(-7); q_ = ret(-.40, -.032, .36, .032, .01); c.drawPath(q_, S(.045)); c.drawPath(q_, F('#FFC82E')); c.drawLine(-.38, .012, .34, .012, S(.014, '#D8901E')); g_ = pol([(-.40, -.032), (-.40, .032), (-.50, 0)]); c.drawPath(g_, F('#FFE6BE')); c.drawPath(g_, S(.018)); c.drawPath(ret(.30, -.034, .40, .034, .01), F('#FF8AA0')); c.drawPath(ret(.30, -.034, .40, .034, .01), S(.018)); c.restore()
    if papel is not None: c.save(); c.translate(.02, .20); c.rotate(4); g_ = ret(-.27, .0, .27, .62, .02); c.drawPath(g_, S(.045)); c.drawPath(g_, F('#FFFFFF')); [c.drawLine(-.20, v, .20 - .08 * (i % 2), v, S(.018, '#A8B0C4')) for i, v in enumerate((.12, .19, .50, .56))]; letra_m(c, papel, 0, .345, .26, '#E8322E', esp=0); c.restore()
    if chap > .02: capelo(c, 0, -.33 - (1 - min(chap, 1)) * .5, .62)
    c.restore()
def capelo(c, x, y, k=1.):
    """graduation cap"""
    c.save(); c.translate(x, y); c.scale(k, k); g = cur([(-.36, -.06), (.36, -.06), (.33, .16), (0, .22), (-.33, .16)], True, .4); c.drawPath(g, S(.08)); c.drawPath(g, F('#2E3A6A')); g = pol([(-.68, -.16), (0, -.36), (.68, -.16), (0, .06)]); c.drawPath(g, S(.09)); c.drawPath(g, F('#3E4E8E', 1, gl((-.6, -.3), (.6, .1), ['#6A7CC8', '#3E4E8E', '#28346A'], None))); c.drawPath(cur([(0, -.16), (.36, -.12), (.52, .02), (.52, .26)]), S(.07)); c.drawPath(cur([(0, -.16), (.36, -.12), (.52, .02), (.52, .26)]), S(.04, '#FFC83E')); c.drawPath(ret(.46, .22, .58, .42, .02), F('#FFC83E')); c.drawPath(ret(.46, .22, .58, .42, .02), S(.03)); c.restore()
def _coleira(c, y, w, cor): c.drawPath(cur([(-w, y - .02), (0, y + .05), (w, y - .02)]), S(.125)); c.drawPath(cur([(-w, y - .02), (0, y + .05), (w, y - .02)]), S(.075, cor)); c.drawPath(el(0, y + .12, .055, .055), F('#FFD23E')); c.drawPath(el(0, y + .12, .055, .055), S(.022))
def cao_senta(c, R, q, sem=0, rabo=1., **k):
    """sitting, seen from the front"""
    b = .012 * math.sin(q * .16 + sem); w = math.sin(q * .55 * rabo + sem) * .16; cr = R['cor']; g = cur([(.18, -.14), (.42, -.16), (.58 + w, -.36), (.62 + w, -.56), (.50 + w, -.50), (.42, -.30), (.24, -.30)], True, .8); _pel(c, g, cr)
    for s in (-1, 1): _pel(c, el(s * .285, -.17, .175, .165), cr, (s * .2, -.3), (s * .4, 0)); _pel(c, el(s * .33, -.055, .13, .062), cr)
    g = cur([(-.17, -1.0), (-.27, -.70 + b), (-.30, -.30), (-.18, -.06), (.18, -.06), (.30, -.30), (.27, -.70 + b), (.17, -1.0)], True, .7); _pel(c, g, cr, (-.3, -.6), (.3, -.4)); c.drawPath(el(0, -.56, .155, .27), F(R['foc'][0] if R['foc'] is not PRT else CRM[0], .95))
    if R.get('manchas'): [c.drawPath(el(x, y, r, r * 1.1), F(PRT[1])) for x, y, r in ((-.20, -.62, .05), (.21, -.44, .06), (-.17, -.30, .05), (.18, -.78, .04))]
    for s in (-1, 1): g = ret(s * .12 - .075, -.52, s * .12 + .075, -.02, .06); c.drawPath(g, S(WD * 1.6)); c.drawPath(ret(s * .12 - .073, -.60, s * .12 + .073, -.02, .06), F(cr[1], 1, gl((0, -.6), (0, 0), [cr[0], cr[1]], None))); _pel(c, el(s * .125, -.045, .098, .058), cr if not R.get('meias') else BRN)
    _coleira(c, -.945, .205, R['col']); c.save(); c.translate(0, -1.22 + b * 1.4); cara_cao(c, R, q, **k); c.restore()
def cao_vem(c, R, q, sem=0, vel=1., **k):
    """walking towards the lens"""
    f = q * .42 * vel + sem; cr = R['cor']; bob = .025 * abs(math.sin(f)); w = math.sin(q * .6 + sem) * .22; g = cur([(-.03, -.78), (.06 + w, -1.0), (.10 + w * 1.4, -1.22), (.0 + w * 1.4, -1.20), (-.08, -.95)], True, .8); _pel(c, g, cr)
    for s in (-1, 1): u = max(0, math.sin(f + (math.pi if s < 0 else 0) + 1.2)) * .10; g = ret(s * .19 - .06, -.50, s * .19 + .06, -.03 - u, .05); c.drawPath(g, S(WD * 1.6)); c.drawPath(g, F(cr[2]))
    _pel(c, el(0, -.60 - bob, .31, .29), cr, (-.3, -.8), (.3, -.4)); c.drawPath(el(0, -.52 - bob, .17, .19), F(R['foc'][0] if R['foc'] is not PRT else CRM[0], .95))
    for s in (-1, 1): u = max(0, math.sin(f + (0 if s < 0 else math.pi))) * .15; g = ret(s * .145 - .075, -.52, s * .145 + .075, -.03 - u, .06); c.drawPath(g, S(WD * 1.6)); c.drawPath(g, F(cr[1])); _pel(c, el(s * .15, -.045 - u, .098, .060), cr)
    c.save(); c.translate(.02 * math.sin(f), -.92 - bob * 1.4); _coleira(c, .30, .19, R['col']); cara_cao(c, R, q, **k); c.restore()
def cao_lado(c, R, q, sem=0, pulo=0., vel=1., boca_=.0, g=(.5, 0), papel=None, chap=0.):
    """from the side, towards +x. pulo 0..1 = stretched in a jump"""
    f = q * .55 * vel + sem; cr = R['cor']; bob = .03 * math.sin(f * 2) * (1 - pulo); W_ = math.sin(q * .7 + sem) * 14; c.save(); c.translate(0, bob)
    c.save(); c.translate(-.50, -.72); c.rotate(W_ - 25 * pulo); t_ = cur([(.06, .06), (-.10, -.06), (-.24, -.30), (-.20, -.42), (-.10, -.30), (.04, -.12)], True, .8); _pel(c, t_, cr); c.restore()
    def perna(x, a, esc, perto):
        c.save(); c.translate(x, -.50); c.rotate(a); L = .46 * esc; g = ret(-.062, -.05, .062, L - .02, .05); c.drawPath(g, S(WD * 1.7)); c.drawPath(g, F(cr[1] if perto else cr[2])); e = el(.045, L - .015, .095, .052); c.drawPath(e, S(WD * 1.6)); c.drawPath(e, F(cr[1] if perto else cr[2])); c.restore()
    A = [30 * math.sin(f), 30 * math.sin(f + 2.6), 30 * math.sin(f + 3.4), 30 * math.sin(f + .8)]; A = [a * (1 - pulo) + b * pulo for a, b in zip(A, (62, 74, -66, -78))]
    perna(-.34, A[0], .98, False); perna(.30, A[2], .98, False)
    b = cur([(-.52, -.62), (-.44, -.84), (0, -.80), (.36, -.92), (.50, -.72), (.40, -.46), (.05, -.42), (-.32, -.40)], True, .85); _pel(c, b, cr, (0, -.9), (0, -.4)); c.save(); c.clipPath(b, doAntiAlias=True); c.drawPath(el(.05, -.40, .42, .10), F(R['foc'][0] if R['foc'] is not PRT else CRM[0], .9)); R.get('manchas') and [c.drawPath(el(x, y, r, r), F(PRT[1])) for x, y, r in ((-.3, -.66, .07), (-.05, -.72, .06), (.18, -.60, .07), (-.12, -.52, .05))]; c.restore()
    perna(-.40, A[1], 1., True); perna(.36, A[3], 1., True)
    c.save(); c.translate(.50, -1.06); c.rotate(-10 * pulo + 4 * math.sin(f)); n = pol([(-.28, .10), (.02, .22), (-.02, .42), (-.30, .34)]); c.drawPath(n, F(cr[1])); c.drawLine(-.27, .14, -.06, .36, S(.12)); c.drawLine(-.27, .14, -.06, .36, S(.07, R['col'])); t = R['tipo']
    s_ = cur([(.10, -.06), (.34, -.05), (.52, .03), (.50, .17), (.30, .22), (.08, .22)], True, .8); _pel(c, s_, R['foc'] if R['foc'] is not CAR else R['foc'], (.1, -.1), (.4, .2)); h = cur([(-.02, -.33), (.17, -.25), (.26, -.04), (.17, .17), (-.03, .25), (-.24, .15), (-.30, -.06), (-.20, -.26)], True, .9); _pel(c, h, cr, (-.2, -.3), (.2, .2))
    if boca_ > .04: m = pol([(.18, .13), (.48, .15), (.42, .15 + .16 * boca_), (.20, .20 + .08 * boca_)]); c.drawPath(m, S(.04)); c.drawPath(m, F('#5A1A26')); c.drawPath(el(.33, .18 + .09 * boca_, .07, .03), F('#FF8A9A'))
    else: c.drawPath(cur([(.20, .15), (.34, .17), (.48, .12)]), S(.026))
    c.drawPath(el(.50, .025, .060, .050), F('#241C28')); 
    if t == 'caida': g_ = cur([(-.12, -.22), (.02, -.18), (.02, .10), (-.10, .26), (-.20, .12)], True, .8); c.save(); c.translate(-.06, -.18); c.rotate(-60 * pulo + 8 * math.sin(f)); c.translate(.06, .18); _pel(c, g_, R['ore']); c.restore()
    elif t in ('pe', 'grande'): k = 1. if t == 'pe' else 1.4; g_ = pol([(-.18, -.24), (-.12 - .12 * pulo, -.58 * k), (.05, -.28)]); c.drawPath(g_, S(WD * 2)); c.drawPath(g_, F(R['ore'][1]))
    elif t == 'pompom': [_pel(c, el(-.12, y, .12, .12), R['ore']) for y in (-.12, .04, .18)]; _pel(c, el(-.04, -.38, .16, .15), cr)
    else: g_ = cur([(-.18, -.24), (-.14, -.42), (.06, -.38), (.08, -.16), (-.04, -.20)], True, .6); _pel(c, g_, R['ore'])
    if R.get('barba'): _pel(c, cur([(.20, .12), (.46, .14), (.42, .38), (.26, .40)], True, .7), BRN)
    x, y = .12, -.07; c.drawPath(el(x, y, .078, .090), F('#FFFFFF')); c.drawPath(el(x, y, .078, .090), S(.026)); c.drawPath(el(x + g[0] * .04, y + g[1] * .04, .034, .040), F('#1E1824')); c.restore(); c.restore()
MODOS = dict(senta=cao_senta, vem=cao_vem, lado=cao_lado)
def cao(Q, q, P, i, modo='senta', U=.50, lado=1, ang=0., frente=0., alt=0., sem=None, achata=(1., 1.), sombra=.45, **k):
    """dog number i (0..10) in the world; U = metres per unit; alt = height over the ground"""
    R = CAES[i % len(CAES)]; P = np.array(P, float); sem = i * 1.9 if sem is None else sem; fn = MODOS[modo]
    def f(c): c.save(); c.translate(0, -alt / U); c.scale(lado * achata[0], achata[1]); (c.translate(0, -.6), c.rotate(ang), c.translate(0, .6)) if ang else None; fn(c, R, q, sem, **k); c.restore()
    e = R.get('esc', 1.); return sprite(Q, q, P, U * e, f, (-1.5, 1.5, -2.3 - alt / U, .9), sombra=sombra, frente=frente)
def ordena(Q, q, L):
    """draw (place, function) pairs and actors from far to near"""
    X = []
    for n, a in enumerate(L):
        if isinstance(a, tuple): X.append((-proj(q, a[0])[1], n, a[1]))
        else: i = int(np.clip(q - a.q0, 0, a.n - 1)); W = a.W[i] + (np.array(a.base(q), float) if a.base else 0); X.append((-proj(q, W)[1], n, lambda a=a: a.desenha(Q, q)))
    [f() for _, _, f in sorted(X, key=lambda x: x[:2])]
# ---------------------------------------------------------------- small things
def passaro(c, q, susto=0., g=(-.6, .1), lado=1):
    """round blue bird on two sticks, 1 unit high"""
    c.save(); c.scale(lado, 1); b = .012 * math.sin(q * .3); AZP = ('#9AD8FF', '#4AA8EE', '#2272B4'); [(c.drawLine(x, -.20, x + .02, -.02, S(.055)), c.drawLine(x, -.20, x + .02, -.02, S(.026, '#F2A03E')), c.drawLine(x - .05, -.01, x + .09, -.01, S(.035))) for x in (-.09, .09)]; g_ = cur([(.26, -.36), (.52, -.44), (.60, -.34), (.50, -.24), (.24, -.22)], True, .5); _pel(c, g_, AZP); p = cur([(-.05, -.98 + b), (.20, -.86 + b), (.33, -.50), (.22, -.22), (-.06, -.14), (-.30, -.26), (-.34, -.60), (-.24, -.88 + b)], True, .9); _pel(c, p, AZP, (-.2, -.9), (.2, -.2)); c.drawPath(el(-.12, -.38, .17, .20), F('#FFF2E0')); w = -8 - 60 * susto; c.save(); c.translate(.12, -.56); c.rotate(w); g_ = cur([(-.06, -.04), (.14, .0), (.26, .20), (.08, .24), (-.08, .12)], True, .8); _pel(c, g_, AZP); c.restore()
    for x in (-.17, .04): r = .085 * (1 + .25 * susto); c.drawPath(el(x, -.68 + b, r, r * 1.1), F('#FFFFFF')); c.drawPath(el(x, -.68 + b, r, r * 1.1), S(.026)); c.drawPath(el(x + g[0] * .035, -.68 + b + g[1] * .035, .030, .034), F('#1E1824'))
    g_ = pol([(-.15, -.58), (.0, -.58), (-.13, -.47 + .05 * susto)]); c.drawPath(g_, S(.045)); c.drawPath(g_, F('#FFB02E')); [c.drawLine(x, -.97 + b, x + d, -1.10 + b, S(.035)) for x, d in ((-.06, -.05), (0, .03))]; c.restore()
def bola(c, r=1., a=0.):
    """football"""
    c.save(); c.scale(r, r); c.rotate(a); e = el(0, 0, 1, 1); c.drawPath(e, S(.28)); c.drawPath(e, F('#FFFFFF', 1, gr((-.3, -.35), 1.6, ['#FFFFFF', '#F2F2F6', '#A8A8BC'], None))); c.save(); c.clipPath(e, doAntiAlias=True); pt = lambda d, r_, n=5, o=0: pol([(d[0] + r_ * math.cos(o + i * 2 * math.pi / n), d[1] + r_ * math.sin(o + i * 2 * math.pi / n)) for i in range(n)]); c.drawPath(pt((0, 0), .36, o=-R90_), F('#2A2634')); [(c.drawPath(pt((1.0 * math.cos(b), 1.0 * math.sin(b)), .36, o=b), F('#2A2634')), c.drawLine(.36 * math.cos(b), .36 * math.sin(b), .7 * math.cos(b), .7 * math.sin(b), S(.07))) for b in np.arange(5) * 2 * math.pi / 5 - R90_]; c.restore(); c.restore()
R90_ = math.pi / 2
def canudo(c, a, b, w=.075):
    """striped drinking straw from a to b"""
    a, b = np.array(a, float), np.array(b, float); c.drawLine(*a, *b, S(w + .045)); c.drawLine(*a, *b, S(w, '#FFFFFF')); L = np.hypot(*(b - a)); n = max(3, int(L / .13)); u = (b - a) / L; m = np.array([-u[1], u[0]]); [c.drawPath(pol([tuple(a + u * (i * L / n) + m * w / 2), tuple(a + u * ((i + .5) * L / n) + m * w / 2), tuple(a + u * ((i + .8) * L / n) - m * w / 2), tuple(a + u * ((i + .3) * L / n) - m * w / 2)]), F('#E8322E')) for i in range(n)]
def na_tela(Q, q, fn):
    """draw on the hospital screen: fn(c) in units of half the screen width, x -1..1, y -.78..+.78 (down)"""
    x, y, z, w, h = TELA; d = (math.cos(TROT), math.sin(TROT), 0); P = np.array(tela(0, 0)); k = w / 2
    def f(c): c.save(); r = ret(-1, -h / w, 1, h / w, .03); c.clipPath(r, doAntiAlias=True); fn(c); c.drawPath(pol([(-1, -h / w), (-.35, -h / w), (-.75, h / w), (-1, h / w)]), F('#FFFFFF', .07)); c.restore()
    parede(Q, q, P, k, f, (-1.05, 1.05, -1.0, 1.0), dirx=d, vol=False, frente=.06)
def batida(c, q, picos, vel=.030, cor='#6CFF8A'):
    """heartbeat line; picos = frames of the beats"""
    P = []
    for i in range(121):
        x = -1 + i / 60.; t = q - (1 - x) / vel; y = 0.
        for b in picos: d = t - b; y += -.52 * math.exp(-((d - 2.) / 1.3) ** 2) + .26 * math.exp(-((d - 5.5) / 1.5) ** 2) - .10 * math.exp(-((d + 4) / 2.5) ** 2)
        P.append((x, y))
    [c.drawLine(-1, v, 1, v, S(.008, '#3A6A8A', .6)) for v in np.arange(-.75, .76, .25)]; [c.drawLine(v, -.8, v, .8, S(.008, '#3A6A8A', .6)) for v in np.arange(-1, 1.01, .25)]; c.drawPath(pol(P, False), S(.12, cor, .25)); c.drawPath(pol(P, False), S(.05, cor)); c.drawPath(el(P[-1][0] - .03, P[-1][1], .05, .05), F('#FFFFFF'))
