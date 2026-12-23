# porco.py : the pig, drawn in the same line style as the engine's emu
from ajuda import *
ROSA = ('#F59BAE', '#FFC9D2', '#D06A86'); FANT = ('#E4EEFF', '#FFFFFF', '#A8BCE8')
def porco(c, t, boca_=0., olho_='anel', g=(0, 0), pu=.034, sobr_=None, tomba=0., batata=0., cab=0., anda=0., cor=ROSA, halo=False):
    """origin on the ground, facing +x. tomba 0..1 = rolls onto its back"""
    k = tomba; cy = -.74 * (1 - k) - .50 * k; c.save(); c.translate(0, cy); c.rotate(-178 * k); W = E * .95
    grad = lambda y0, y1: gl((0, y0), (0, y1), [cor[1], cor[0], cor[2]] if k < .5 else [cor[2], cor[0], cor[1]], [0, .5, 1])
    for i, (x, tras) in enumerate(((-.44, 1), (.36, 1), (-.28, 0), (.52, 0))):   # legs
        a = 18 * math.sin(t * 13 + i * 1.6) * max(anda, k * .55); c.save(); c.translate(x, .26); c.rotate(a); q = ret(-.095, -.10, .095, .48, .05); c.drawPath(q, F(cor[2] if tras else cor[0])); c.drawPath(q, S(W)); u = ret(-.095, .37, .095, .48, .03); c.drawPath(u, F('#5A3A44' if cor is ROSA else '#8C9CC8')); c.drawPath(u, S(W * .8)); c.restore()
    r = .5 + .06 * math.sin(t * 9); L_ = [(-.70, -.14), (-.86, -.24), (-.92, -.08), (-.80, -.03), (-.80, -.20), (-.98, -.30 - .05 * math.sin(t * 9))]; traco(c, L_, [.075] * 6, TR, 1, 40); traco(c, L_, [.036] * 6, cor[0], 1, 40)
    q = el(0, 0, .74, .47 + .008 * math.sin(t * 5)); c.drawPath(q, F(cor[0], 1, grad(-.47, .47))); c.save(); c.clipPath(q, doAntiAlias=True); c.drawPath(el(.05, .42, .5, .22), F(cor[1], .55)); [c.drawPath(el(x, y, .10, .07), F(cor[2], .45)) for x, y in ((-.38, -.16), (-.14, .05), (-.50, .10))]; c.restore(); c.drawPath(q, S(W))
    c.save(); c.translate(.66, -.22); c.rotate(cab + 2.5 * math.sin(t * 2.3))   # head
    for x, s in ((-.24, -1), (.17, 1)): q = cur([(x - .13, -.24), (x - .10 * s - .02, -.60), (x + .16, -.30)], True, .55); c.drawPath(q, F(cor[0])); c.drawPath(q, S(W)); q = cur([(x - .06, -.29), (x - .07 * s, -.48), (x + .08, -.31)], True, .5); c.drawPath(q, F(cor[2], .8))
    q = el(0, 0, .44, .41); c.drawPath(q, F(cor[0], 1, grad(-.41, .41))); c.drawPath(q, S(W)); [c.drawPath(el(x, .13, .075, .05), F('#F0708C' if cor is ROSA else '#C4D0F4', .55)) for x in (-.26,)]
    a = .03 + .11 * boca_; q = cur([(.02, .20), (.16, .23 + a * .4), (.32, .20), (.27, .24 + a), (.08, .24 + a)], True, .7); c.drawPath(q, F('#4A1A24')); c.drawPath(q, S(W * .75))
    if batata > 0: c.save(); c.translate(.30, .27); c.rotate(-14); c.scale(batata, batata); q = el(0, 0, .20, .135); c.drawPath(q, F('#C8954E', 1, gl((0, -.13), (0, .13), ['#E8C07C', '#C8954E', '#8A5C2C'], None))); c.drawPath(q, S(W * .9)); [c.drawPath(el(x, y, .014, .010), F('#7A4E24')) for x, y in ((-.08, -.03), (.05, .04), (.10, -.05))]; c.restore()
    q = el(.21, .07, .205, .150); c.drawPath(q, F(cor[1], 1, gl((0, -.08), (0, .22), [cor[1], cor[0]], None))); c.drawPath(q, S(W)); [c.drawPath(el(x, .07, .030, .050), F('#7A2E44' if cor is ROSA else '#6A7AB0')) for x in (.145, .275)]
    for x, s in ((-.10, -1), (.20, 1)):
        c.save(); c.translate(x, -.155); c.scale(1.22, 1.22); olho(c, olho_, 0, 0, s, g, 0, 1., pu); c.restore()
        if sobr_ is not None: sobr(c, x, -.30 + sobr_[0], s, sobr_[1])
    if halo: q = el(.05, -.74 + .02 * math.sin(t * 4), .30, .085); c.drawPath(q, S(.115, '#B07A1E')); c.drawPath(q, S(.065, '#FFE27A'))
    c.restore()
    if halo:   # small wings
        for s in (0, 1): c.save(); c.translate(-.14 + s * .16, -.34); c.rotate(-18 + 16 * math.sin(t * 11) + s * 10); q = cur([(0, .10), (-.16, -.20), (-.52, -.44), (-.50, -.24), (-.58, -.20), (-.44, -.06), (-.46, .04), (-.24, .12)], True, .7); c.drawPath(q, F('#FFFFFF', 1, gl((-.5, -.4), (0, .1), ['#FFFFFF', '#C8D6F6'], None))); c.drawPath(q, S(W * .85)); c.restore()
    c.restore()
def bandeira(c, t, tipo, w=1.5, h=.95):
    """waving flag drawn in vertical slices; origin at the foot of the pole, 1 unit = 1 m"""
    H_ = 3.1; c.drawLine(0, 0, 0, -H_, S(.085)); c.drawLine(0, 0, 0, -H_, S(.045, '#B98A5A')); c.drawPath(el(0, -H_ - .04, .06, .06), F('#EBC552')); c.drawPath(el(0, -H_ - .04, .06, .06), S(.022)); n = 110; f = lambda u: (.02 + .075 * u) * math.sin(u * 6.5 - t * 7)
    def pano_():
        if tipo == 'us':
            for i in range(9): c.drawRect(skia.Rect.MakeLTRB(0, h * i / 9, w, h * (i + 1) / 9 + .003), F('#D8303A' if i % 2 == 0 else '#FBF6EC'))
            c.drawRect(skia.Rect.MakeLTRB(0, 0, w * .42, h * 5 / 9), F('#2A4C96')); [c.drawPath(el(w * (.05 + .080 * i), h * (.075 + .135 * j), .021, .021), F('#FFFFFF')) for i in range(5) for j in range(4)]
        else:
            c.drawRect(skia.Rect.MakeLTRB(0, 0, w, h), F('#24407E'))
            for a, l_ in (('#FBF6EC', .20), ('#D8303A', .075)): c.drawLine(0, 0, w, h, S(l_, a, 1, True)); c.drawLine(0, h, w, 0, S(l_, a, 1, True))
            for a, l_ in (('#FBF6EC', .30), ('#D8303A', .17)): c.drawLine(w / 2, 0, w / 2, h, S(l_, a, 1, True)); c.drawLine(0, h / 2, w, h / 2, S(l_, a, 1, True))
    up = [(w * i / n, -H_ + .06 + f(i / n)) for i in range(n + 1)]
    for i in range(n): u = (i + .5) / n; c.save(); c.translate(0, -H_ + .06 + f(u)); c.clipRect(skia.Rect.MakeLTRB(w * i / n - .002, 0, w * (i + 1) / n + .012, h), doAntiAlias=False); pano_(); c.drawRect(skia.Rect.MakeLTRB(0, 0, w, h), F('#1A1430', .20 * max(0, -math.cos(u * 6.5 - t * 7)))); c.restore()
    c.drawPath(pol(up + [(x, y + h) for x, y in up[::-1]]), S(.032))
