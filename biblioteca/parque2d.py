# parque2d.py : people of a theme park: cowboy, kid with a propeller cap, mother, showman boss, astronaut and alien costumes, princess, dragon suit, pantomime horse (whole or in two halves), modern visitors; sandwich, ice cream, bush and box on legs, tray, blueprint, soup spoon
from elevador2d import *
from aviao2d import _H, _moletom
import objetos as OB
# ---------------------------------------------------------------- hats and heads
def stetson(cor=('#E8B878', '#FFE0AE', '#A8713A'), fita='#7A2A24'):
    """cowboy hat: tall pinched crown, wide brim curled up at the sides"""
    def f(c, p):
        tau = math.radians(12 + (p.hp or 0)); st = abs(math.sin(tau)); x = (p.vira or 0) * .35; u = np.linspace(-1, 1, 50); X = .74 * u; bo = .19 * np.abs(u) ** 2.6; L_ = np.clip(1 - np.abs(u) ** 2.4, 0, 1) ** .5; yf = (.74 * st * .80 + .02) * L_ - bo + .02; yb = -(.74 * st * .40 + .02) * L_ - bo
        def aba(): q = pol(np.r_[np.c_[X, yf], np.c_[X, yb][::-1]]); c.drawPath(q, F(cor[0], 1, gl((-.7, 0), (.7, 0), [cor[2], cor[1], cor[0], cor[2]], [0, .3, .65, 1]))); c.drawPath(q, S(E)); c.drawPath(pol(np.c_[X * .95, yf - .028 * L_][4:46], False), S(.014, cor[2]))
        def copa():
            q = cur([(-.40, .02), (-.39, -.20), (-.33, -.40), (-.18 + x, -.47), (x, -.40), (.18 + x, -.47), (.33, -.40), (.39, -.20), (.40, .02), (.2, .05), (-.2, .05)], True, .7); c.drawPath(q, F(cor[0], 1, gl((-.4, 0), (.4, 0), [cor[1], cor[0], cor[2]], [0, .45, 1]))); c.save(); c.clipPath(q, doAntiAlias=True); c.drawPath(faixa_anel(.41, .05, .41, -.055, tau), F(fita)); c.drawPath(cur([(x, -.40), (x + .02, -.28), (x, -.16)]), S(.026, cor[2])); c.restore(); c.drawPath(q, S(E))
        aba(); copa()
    return f
def helice_h(c, p):
    """striped cap with a propeller"""
    tau = math.radians(12 + (p.hp or 0)); q = solido([(.455, .02), (.44, -.10), (.36, -.22), (.18, -.29), (.01, -.30)], tau); x = (p.vira or 0) * .4; c.drawPath(q, F('#3E8AE8')); c.save(); c.clipPath(q, doAntiAlias=True)
    for i, cr in enumerate(('#FFD23E', '#E8432E')): c.drawPath(cur([(x, -.32), (-.30 + i * .38 + x * .5, -.12), (-.34 + i * .44, .12), (-.10 + i * .44, .12), (-.06 + i * .30 + x * .5, -.14)], True, .7), F(cr))
    c.drawPath(q, F('#000000', 1, gl((-.45, 0), (.45, 0), [('#FFFFFF', .22), ('#1A2040', 0.), ('#1A2040', .30)], None))); c.restore(); c.drawPath(q, S(E)); c.drawPath(cur([(-.44, .06), (0 + x, .13), (.44, .06)]), S(.075)); c.drawPath(cur([(-.44, .06), (0 + x, .13), (.44, .06)]), S(.040, '#FFD23E'))
    a = math.cos((p.q or 0) * .9); c.drawLine(x, -.30, x, -.40, S(.045)); g = cur([(x, -.40), (x + .26 * a, -.46), (x + .30 * a, -.38), (x, -.40), (x - .26 * a, -.34), (x - .30 * a, -.42)], True, .8); c.drawPath(g, F('#E8432E')); c.drawPath(g, S(.030)); c.drawPath(el(x, -.40, .035, .035), F('#FFD23E')); c.drawPath(el(x, -.40, .035, .035), S(.018))
def hennin(c, p):
    """tall pink cone hat with a veil"""
    x = (p.vira or 0) * .3; v = cur([(.07, -.98), (.42, -.70 + .03 * math.sin((p.q or 0) * .12)), (.60, -.10), (.56 + .03 * math.sin((p.q or 0) * .15), .55), (.40, .30), (.30, -.20)], True, .8); c.drawPath(v, F('#FFFFFF', .80)); c.drawPath(v, S(.022, '#C88AB0')); q = pol([(-.34, .06), (.04, -1.02), (.36, .06)]); c.drawPath(q, F('#F26AA8', 1, gl((-.34, 0), (.34, 0), ['#FFB4D8', '#F26AA8', '#C03E7C'], None))); c.save(); c.clipPath(q, doAntiAlias=True); [c.drawLine(-.5, y + .10, .5, y - .06, S(.05, '#FFE08A')) for y in (-.62, -.30)]; c.restore(); c.drawPath(q, S(E)); g = ret(-.40, .0, .42, .12, .05); c.drawPath(g, F('#FFD23E')); c.drawPath(g, S(E * .8)); [(c.drawPath(el(u, .06, .030, .030), F(k)), c.drawPath(el(u, .06, .030, .030), S(.014))) for u, k in ((-.24, '#4AA8E8'), (.01, '#E8432E'), (.26, '#4AA8E8'))]
def dragao_h(c, p):
    """dragon head worn as a hood: snout and teeth over the forehead, eyes, horns"""
    m = (p.vira or 0) * .8; V = ('#8AE06A', '#4AB04E', '#2E7E3A')
    for s in (-1, 1): g = cur([(s * .30, -.36), (s * .44, -.62), (s * .62, -.74), (s * .56, -.48), (s * .46, -.24)], True, .8); c.drawPath(g, F('#FFF0C8')); c.drawPath(g, S(E * .9))
    q = cur([(-.56, .52), (-.62, .10), (-.56, -.28), (-.30, -.52), (0, -.58), (.30, -.52), (.56, -.28), (.62, .10), (.56, .52), (.44, .58), (.43, .10), (.36, -.10), (0, -.17), (-.36, -.10), (-.43, .10), (-.44, .58)], True, .8); c.drawPath(q, F(V[1], 1, gl((-.6, -.3), (.6, .3), list(V), None))); c.drawPath(q, S(E))
    [c.drawPath(pol([(m * .4 + u - .08, -.54 + abs(u) * .22), (m * .4 + u, -.76 + abs(u) * .35), (m * .4 + u + .08, -.54 + abs(u) * .22)]), F('#FFB52E')) for u in (-.18, 0, .18)]; [c.drawPath(pol([(m * .4 + u - .08, -.54 + abs(u) * .22), (m * .4 + u, -.76 + abs(u) * .35), (m * .4 + u + .08, -.54 + abs(u) * .22)], False), S(E * .8)) for u in (-.18, 0, .18)]
    for s in (-1, 1): e = el(m + s * .25, -.36, .135, .145); c.drawPath(e, F('#FFFFFF')); c.drawPath(e, S(E * .8)); c.drawPath(el(m + s * .25 + .03, -.33, .055, .065), F(TR)); c.drawPath(el(m * .6 + s * .09, -.205, .025, .018), F(V[2]))
    for i in range(7): u = -.33 + i * .11; c.drawPath(pol([(u - .045 + m * .3, -.13 - .05 * (1 - (u / .4) ** 2)), (u + .045 + m * .3, -.13 - .05 * (1 - (u / .4) ** 2)), (u + m * .3, -.02 - .05 * (1 - (u / .4) ** 2))]), F('#FFFFFF')); c.drawPath(pol([(u - .045 + m * .3, -.13 - .05 * (1 - (u / .4) ** 2)), (u + m * .3, -.02 - .05 * (1 - (u / .4) ** 2)), (u + .045 + m * .3, -.13 - .05 * (1 - (u / .4) ** 2))], False), S(.020))
CAV = ('#C88A54', '#A0632E', '#74421C')
def _cabeca_cavalo(c, q=0, chap=False, olho_=1.):
    """goofy horse head facing +x; origin at the top of the neck. About 1 unit long"""
    W = E * 1.05; m = cur([(-.34, .55), (-.52, .10), (-.46, -.34), (-.20, -.62), (-.02, -.60), (-.14, -.30), (-.12, .10), (-.06, .5)], True, .8); c.drawPath(m, F('#5A3218')); c.drawPath(m, S(W))
    for s in (0, 1): g = cur([(-.16 + s * .18, -.46), (-.20 + s * .20, -.80), (-.04 + s * .20, -.72), (.02 + s * .16, -.46)], True, .7); c.drawPath(g, F(CAV[1])); c.drawPath(g, S(W * .9))
    g = cur([(-.30, .60), (-.28, .05), (-.24, -.36), (.02, -.54), (.30, -.44), (.62, -.10), (.92, .06), (.98, .26), (.86, .42), (.55, .42), (.28, .28), (.16, .60)], True, .8); c.drawPath(g, F(CAV[1], 1, gl((0, -.5), (.1, .6), list(CAV), None))); c.drawPath(g, S(W)); f = cur([(.62, -.08), (.92, .06), (.98, .26), (.86, .42), (.60, .42), (.56, .18)], True, .8); c.drawPath(f, F('#F0CFA6')); c.drawPath(f, S(W * .8)); c.drawPath(el(.84, .14, .035, .045), F(TR)); c.drawPath(cur([(.62, .30), (.76, .34), (.92, .29)]), S(.032)); c.drawPath(ret(.70, .33, .84, .42, .015), F('#FFFFFF')); c.drawPath(ret(.70, .33, .84, .42, .015), S(.020))
    for x, k in ((.24, 1.), (.04, 1.15)): c.drawPath(el(x, -.22, .115 * k, .125 * k), F('#FFFFFF')); c.drawPath(el(x, -.22, .115 * k, .125 * k), S(W * .8)); c.drawPath(el(x + (.05 if x > .1 else -.02), -.19 + .02 * math.sin(q * .2), .040, .046), F(TR))
    if chap: c.save(); c.translate(.02, -.52); c.rotate(-8); c.scale(.80, .80); B.HAT['stetson'](c, D(vira=0, hp=0)); c.restore()
def cavalo_h(c, p):
    """horse head pushed back like a hood"""
    c.save(); c.translate(-.04, -.70); c.rotate(-14); c.scale(.74, .74); _cabeca_cavalo(c, p.q or 0); c.restore(); q = cur([(-.52, .55), (-.58, .10), (-.50, -.26), (-.20, -.46), (.20, -.46), (.50, -.26), (.58, .10), (.52, .55), (.42, .56), (.41, .08), (.32, -.14), (0, -.22), (-.32, -.14), (-.41, .08), (-.42, .56)], True, .8); c.drawPath(q, F(CAV[1], 1, gl((-.6, 0), (.6, 0), list(CAV), None))); c.drawPath(q, S(E))
def gorro_c(c, p): q = cur([(-.52, .55), (-.58, .10), (-.50, -.26), (-.20, -.52), (.20, -.52), (.50, -.26), (.58, .10), (.52, .55), (.42, .56), (.41, .08), (.32, -.14), (0, -.22), (-.32, -.14), (-.41, .08), (-.42, .56)], True, .8); c.drawPath(q, F(CAV[1], 1, gl((-.6, 0), (.6, 0), list(CAV), None))); c.drawPath(q, S(E))
B.HAT.update(stetson=stetson(), stetson2=stetson(('#5A4A6E', '#8A78A6', '#33284A'), '#FFD23E'), helice=helice_h, hennin=hennin, dragao=dragao_h, cavalo=cavalo_h, gorro_c=gorro_c); B.YH.update(stetson=-.30, stetson2=-.30, helice=-.26, hennin=-.36, dragao=0., cavalo=0., gorro_c=0.)
# ---------------------------------------------------------------- clothes
def vaqueiro(c, w, h, t, k):
    """red checked shirt, brown vest with a sheriff star, yellow neckerchief, belt with a big buckle"""
    a, b = w; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.2), F('#E2403E', 1, gl((-b, 0), (b, 0), ['#FF7A6E', '#E2403E', '#A82834'], None))); [c.drawLine(u, -.2, u * 1.05, h, S(.018, '#FFB0A0', .7)) for u in np.arange(-.40, .42, .10)]; [c.drawLine(-b * 1.3, v, b * 1.3, v, S(.018, '#8A1E28', .6)) for v in np.arange(0, h, .12)]; x = t * .6
    cp = pol([(-b * 1.2, .82 * h), (b * 1.2, .82 * h), (b * 1.2, h * 1.2), (-b * 1.2, h * 1.2)]); c.drawPath(cp, F('#3E62A4'))
    for s in (-1, 1): q = pol([(x + s * .13, -.06), (s * b * 1.3, -.06), (s * b * 1.3, .84 * h), (x + s * .10, .80 * h), (x + s * .15, .40 * h)]) if not k else ret(-b * 1.3, -.1, b * 1.3, .84 * h); c.drawPath(q, F('#8A5228', 1, gl((-b, 0), (b, 0), ['#B8783E', '#8A5228', '#5E3418'], None))); c.drawPath(q, S(.020))
    c.drawLine(-b * 1.3, .86 * h, b * 1.3, .86 * h, S(.11)); c.drawLine(-b * 1.3, .86 * h, b * 1.3, .86 * h, S(.078, '#5A3420'))
    if k: return
    c.drawPath(el(x, .86 * h, .075, .058), F('#FFD23E')); c.drawPath(el(x, .86 * h, .075, .058), S(.020)); X, Y = x + .19, .34 * h; c.drawPath(pol([(X + (.085 if j % 2 == 0 else .036) * math.sin(j * .628), Y - (.085 if j % 2 == 0 else .036) * math.cos(j * .628)) for j in range(10)]), F('#FFD23E')); c.drawPath(pol([(X + (.085 if j % 2 == 0 else .036) * math.sin(j * .628), Y - (.085 if j % 2 == 0 else .036) * math.cos(j * .628)) for j in range(10)]), S(.016))
    q = pol([(x - .20, -.06), (x + .20, -.06), (x + .02, .20)]); c.drawPath(q, F('#FFD23E')); c.drawPath(q, S(.020)); [c.drawPath(el(x + u, v, .014, .014), F('#C8501E')) for u, v in ((-.08, -.01), (.04, .02), (-.01, .08))]
def listras(cs):
    def f(c, w, h, t, k):
        c.drawPath(ret(-w[1] * 1.2, -.35, w[1] * 1.2, h * 1.3), F(cs[0])); [c.drawLine(-w[1] * 1.3, y, w[1] * 1.3, y + .01, S(.10, cs[1])) for y in np.arange(.02, h * .84, .20)]; c.drawPath(ret(-w[1] * 1.3, h * .84, w[1] * 1.3, h * 1.3), F(cs[2]))
    return f
def espacial(c, w, h, t, k):
    """white space suit: control box, hoses, orange stripes"""
    a, b = w; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.3), F('#F4F2FA', 1, gl((-b, 0), (b, 0), ['#FFFFFF', '#F0EEF8', '#C4C0DA'], None))); x = t * .6; c.drawLine(-b * 1.3, .84 * h, b * 1.3, .84 * h, S(.075, '#F58A2A')); c.drawPath(cur([(-.4, .0), (x, .10), (.4, .0)]), S(.09, '#8A94B8'))
    if k: g = ret(-.22, .06, .22, .66 * h, .05); c.drawPath(g, F('#D4D2E6')); c.drawPath(g, S(.022)); return
    g = ret(x - .15, .26 * h, x + .15, .58 * h, .03); c.drawPath(g, F('#5A6490')); c.drawPath(g, S(.022)); [(c.drawPath(el(x + u, .36 * h, .030, .030), F(cr)), c.drawPath(el(x + u, .36 * h, .030, .030), S(.012))) for u, cr in ((-.08, '#E8432E'), (0, '#FFD23E'), (.08, '#4AE06A'))]; c.drawPath(ret(x - .10, .44 * h, x + .10, .52 * h, .01), F('#8AF0E0')); c.drawPath(cur([(x + .15, .42 * h), (x + .27, .50 * h), (x + .24, .70 * h)]), S(.040)); c.drawPath(cur([(x + .15, .42 * h), (x + .27, .50 * h), (x + .24, .70 * h)]), S(.022, '#F58A2A'))
def escamas(c, w, h, t, k):
    """dragon belly"""
    a, b = w; V = ('#8AE06A', '#4AB04E', '#2E7E3A'); c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.3), F(V[1], 1, gl((-b, 0), (b, 0), list(V), None))); x = t * .6
    if k: [c.drawPath(pol([(-.09, y), (0, y - .02), (.09, y), (0, y + .16)]), F('#FFB52E')) for y in np.arange(.0, h, .20)]; return
    q = el(x, .56 * h, b * .66, .56 * h); c.drawPath(q, F('#FFEFA8')); c.save(); c.clipPath(q, doAntiAlias=True); [c.drawPath(cur([(x - .4, y), (x, y + .05), (x + .4, y)]), S(.024, '#E0B04A')) for y in np.arange(.08, h * 1.1, .13)]; c.restore(); c.drawPath(q, S(.022))
def pelo_c(c, w, h, t, k): simples(c, w, h, t, k, CAV + ('#4A2810',), botoes=None, bolso=False); (None if k else c.drawPath(el(t * .6, .60 * h, w[1] * .58, .40 * h), F('#E8C49A')))
RSP = ('#FFC0E0', '#F27AB4', '#C84E8A', '#7E2850')
def vest_p(c, w, h, t, k):
    vestido(c, w, h, t, k, RSP); a, b = w; x = t * .6
    if not k: q = pol([(x - .10, .02), (x + .10, .02), (x + .30, h * 1.2), (x - .30, h * 1.2)]); c.drawPath(q, F('#FFF0F8')); c.drawPath(q, S(.018)); [(c.drawPath(el(x, y * h, .03, .03), F('#FFD23E')), c.drawPath(el(x, y * h, .03, .03), S(.012))) for y in (.16, .32)]
    c.drawLine(-b * 1.3, .46 * h, b * 1.3, .46 * h, S(.05, '#FFD23E'))
T_ = lambda *cor: (lambda *a: terno(*a, cor=cor))
EL['caub'] = D(EL['vinc'], roupa=vaqueiro, chapeu='stetson', cab='#B8642A', cab2='#7E3E16', w=(.27, .325), h=.92, topo=None, cabk=1., perna=.12, bigode=('#C06A2A', 1.32, 'morsa'), manga='#DC4844', calca='#4468B0')
EL['kid'] = D(EL['pal'], roupa=listras(('#FFFFFF', '#3E9AE8', '#F2A02E')), chapeu='helice', cab='#D8702E', cab2='#A04A1A', h=.76, w=(.21, .265), manga='#58A8F0', calca='#C8762A')
EL['mae'] = D(EL['moderna'], roupa=lambda *a: vestido(*a, cor=('#7CE0D0', '#2EB8A4', '#1E8A7C', '#0E4C46')), chapeu=None, cab='#6A3A22', cab2='#42200E', topo=-.262, cabk=.6, h=1.08, w=(.215, .34))
EL['chefao'] = D(EL['juiz'], roupa=T_('#FFE07A', '#F2B32E', '#C98A18', '#80520C'), chapeu='cartola', bigode=('#4A3024', 1.3, 'guidao'), cab='#5A3C2C', cab2='#38241A', w=(.31, .43), h=.98)
EL['astro'] = D(EL['vinc'], roupa=espacial, cab='#3A2A24', cab2='#221814', w=(.28, .35), h=.96, perna=.13, **_H); EL['alien'] = D(EL['vinc'], roupa=lambda *a: simples(*a, cor=('#C8A0F8', '#9464DC', '#6E44B0', '#40246E'), botoes='#FFD23E', bolso=False), cab='#E0A848', cab2='#A8742A', w=(.25, .32), h=.96, **dict(_H, bigode=('#C88A34', 1., 'escova')))
EL['princ'] = D(EL['moderna'], roupa=vest_p, chapeu='hennin', cab='#F2C24A', cab2='#C08A1E', topo=None, cabk=.6, sino=1, h=1.12, w=(.215, .40)); EL['drag'] = D(EL['vinc'], roupa=escamas, chapeu='dragao', bigode=None, cab='#4AB04E', cab2='#2E7E3A', w=(.32, .42), h=.98, perna=.13)
EL['cav1'] = D(EL['vinc'], roupa=pelo_c, chapeu='cavalo', bigode=None, cab='#A0632E', cab2='#74421C', w=(.28, .35), h=.95); EL['cav2'] = D(EL['cav1'], chapeu='gorro_c', bigode=('#8A5A34', 1.1, 'morsa'), w=(.30, .40))
for i, (cor, cab, cab2) in enumerate(((('#FFB05A', '#F5822A', '#CC5E14', '#8A3A0A'), '#2E2428', '#1C1418'), (('#8AE08A', '#46B85A', '#2E9246', '#175A28'), '#B8642A', '#7E3E16'), (('#C8A0F8', '#9464DC', '#6E44B0', '#40246E'), '#E0A848', '#A8742A'), (('#FF9AA8', '#EE5A70', '#C03A54', '#7A1E34'), '#6A4228', '#42261A'))): EL['vm%d' % i] = D(EL['eu'], roupa=_moletom(cor), cab=cab, cab2=cab2)
for i, (cor, cab, cab2) in enumerate(((('#FFC870', '#F09A30', '#C87418', '#7A420A'), '#2E2428', '#1C1418'), (('#8AC8FF', '#4A92E0', '#2E6AB0', '#173A70'), '#E8A83E', '#B87A1E'), (('#FFB0D0', '#F2709E', '#C84A7A', '#7E2448'), '#8A4E2A', '#5A3018'))): EL['vf%d' % i] = D(EL['mae'], roupa=lambda *a, cor=cor: vestido(*a, cor=cor), cab=cab, cab2=cab2)
EL['mini1'] = D(EL['guri'], roupa=listras(('#FFE48A', '#F2A02E', '#3E62A4')), chapeu='palheta2', manga='#F2B24A', calca='#3E62A4'); EL['mini2'] = D(EL['menina'], chapeu=None, roupa=lambda *a: vestido(*a, cor=('#FFB0D0', '#F2709E', '#C84A7A', '#7E2448')))
VIS = ('vm0', 'vf0', 'vm1', 'vf1', 'vm2', 'vf2', 'vm3', 'eu')
# ---------------------------------------------------------------- things in hands and on heads
def bolha_c(c, s, q):
    """space helmet: glass ball"""
    p = s.p; c.save(); c.rotate((p.ang or 0) * .5); g = el(0, -.05, .66, .66); c.drawPath(g, F('#CFF0FF', .10)); c.drawPath(g, S(E * 1.3)); c.drawPath(el(0, -.05, .64, .64), S(.035, '#E4F6FF', .9)); c.drawPath(cur([(-.48, -.22), (-.38, -.44), (-.18, -.58)]), S(.075, '#FFFFFF', .92)); c.drawPath(el(-.50, -.06, .035, .05), F('#FFFFFF', .9)); b = ret(-.42, .50, .42, .66, .07); c.drawPath(b, F('#A8B0D0')); c.drawPath(b, S(E)); [c.drawPath(el(u, .58, .026, .026), F('#F58A2A')) for u in (-.25, 0, .25)]; c.restore()
def cab_alien(c, x=0., y=0., k=1., q=0, ang=0., vira=0.):
    """big green alien head with three eyes and antennae"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); V = ('#D0F88A', '#8AD83E', '#5AA01E')
    for s in (-1, 1): b = .05 * math.sin(q * .3 + s); c.drawPath(cur([(s * .22, -.55), (s * .34, -.82), (s * .30 + b, -1.02)]), S(.10)); c.drawPath(cur([(s * .22, -.55), (s * .34, -.82), (s * .30 + b, -1.02)]), S(.05, V[1])); e = el(s * .30 + b, -1.06, .10, .10); c.drawPath(e, F('#FF7AB4')); c.drawPath(e, S(E * .9))
    g = cur([(-.70, -.16), (-.50, -.58), (0, -.72), (.50, -.58), (.70, -.16), (.54, .24), (.28, .50), (0, .56), (-.28, .50), (-.54, .24)], True, .9); c.drawPath(g, F(V[1], 1, gl((-.6, -.6), (.5, .5), list(V), None))); c.drawPath(g, S(E * 1.15))
    for u, r in ((-.33, .165), (.33, .165), (0, .20)): e = el(u + vira, -.20 - (.10 if u == 0 else 0), r, r * 1.08); c.drawPath(e, F('#FFFFFF')); c.drawPath(e, S(E * .85)); c.drawPath(el(u + vira * 1.5 + .02, -.17 - (.10 if u == 0 else 0), r * .42, r * .46), F(TR)); c.drawPath(el(u + vira * 1.5 - .02, -.21 - (.10 if u == 0 else 0), r * .14, r * .14), F('#FFFFFF'))
    c.drawPath(cur([(-.24, .20), (0, .29), (.24, .20)]), S(.055)); [c.drawPath(pol([(u - .04, .24), (u + .04, .24), (u, .32)]), F('#FFFFFF')) for u in (-.10, .10)]; [c.drawPath(el(a, b, .045, .035), F(V[2], .8)) for a, b in ((-.52, .0), (.50, .06), (-.30, -.54), (.36, .30))]; c.restore()
def alien_c(tira=lambda q: 0.):
    """alien mask over the head; tira(q) 0..1 = taken off and held under the arm"""
    def f(c, s, q):
        u = tira(q); p = s.p; hx_, hy_ = mao_de(s, 'D'); x, y = (0. * (1 - u) + (hx_ + .10) * u, -.02 * (1 - u) + (hy_ - .28) * u - .75 * math.sin(u * math.pi)); cab_alien(c, x, y, 1.06 - .16 * u, q, (p.ang or 0) * (1 - u) + 14 * u, (p.vira or 0) * .8 * (1 - u))
    return f
def sanduba(k=.62, lado='D', mordida=1, dy=-.06, ang=-8., dx=.0):
    """long sandwich with lettuce, cheese, ham; mordida = bites taken"""
    def f(c, s, q):
        x, y = mao_de(s, lado); c.save(); c.translate(x + dx, y + dy); c.rotate(ang); c.scale(k, k); W = E / k * .75
        for y0, pts, cr in ((.10, [(-.68, .02), (-.74, .18), (-.50, .26), (.50, .26), (.74, .18), (.68, .02)], ['#F2C07A', '#C8843E']),): g = cur(pts, True, .6); c.drawPath(g, F(cr[0], 1, gl((0, 0), (0, .28), cr, None))); c.drawPath(g, S(W))
        g = cur([(-.72, .04)] + [(-.60 + i * .15, .12 if i % 2 else .02) for i in range(9)] + [(.72, .04), (.6, -.04), (-.6, -.04)], True, .7); c.drawPath(g, F('#6AC84A')); c.drawPath(g, S(W * .8)); g = ret(-.66, -.09, .66, .0, .03); c.drawPath(g, F('#FF9A9A')); c.drawPath(g, S(W * .7)); [c.drawPath(pol([(a, -.04), (a + .24, -.04), (a + .12, .10)]), F('#FFD23E')) for a in (-.52, -.10, .30)]
        g = cur([(-.70, -.07), (-.72, -.22), (-.46, -.36), (.0, -.39), (.46, -.36), (.72, -.22), (.70, -.07)], True, .7); c.drawPath(g, F('#E8A858', 1, gl((0, -.4), (0, -.05), ['#FFD898', '#E8A858', '#C07A34'], None))); c.drawPath(g, S(W)); [c.drawPath(el(a, b, .030, .018), F('#FFF2D0')) for a, b in ((-.42, -.24), (-.20, -.31), (.05, -.27), (.28, -.32), (.46, -.22))]
        c.restore()
    return f
def sorvete(lado='D', cai=lambda q: 0., k=1.):
    """ice cream cone; cai(q) 0..1.. = scoops slide off and fall (in head units)"""
    def f(c, s, q):
        x, y = mao_de(s, lado); u = cai(q); c.save(); c.translate(x, y - .02); c.scale(k, k); g = pol([(-.13, -.16), (.13, -.16), (0, .20)]); 
        c.drawPath(g, F('#E8B05A')); c.save(); c.clipPath(g, doAntiAlias=True); [(c.drawLine(-.3 + a, -.2, .1 + a, .25, S(.016, '#A8702A')), c.drawLine(.3 - a, -.2, -.1 - a, .25, S(.016, '#A8702A'))) for a in np.arange(0, .4, .09)]; c.restore(); c.drawPath(g, S(E * .8))
        if u < 6:
            for yy, cr, r in ((-.24, '#FF9AC0', .165), (-.44, '#FFF2D8', .15), (-.60, '#8AE0C8', .125)): e = el(u * .10, yy + u, r, r * .92); c.drawPath(e, F(cr)); c.drawPath(e, S(E * .8)); c.drawPath(el(u * .10 - r * .35, yy + u - r * .35, r * .22, r * .16), F('#FFFFFF', .8))
        c.restore()
    return f
def bandeja_a(k=1.):
    """lunch tray on both hands: burger, drink, fries"""
    def f(c, s, q):
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; c.save(); c.translate(float(m[0]), float(m[1]) - .02); c.scale(k, k); W = .035
        g = ret(.18, -.52, .40, -.04, .03); c.drawPath(g, F('#E8432E')); c.drawPath(g, S(W)); c.drawLine(.18, -.34, .40, -.34, S(.05, '#FFFFFF')); c.drawLine(.31, -.52, .36, -.76, S(.055)); c.drawLine(.31, -.52, .36, -.76, S(.030, '#FFFFFF')); g = cur([(-.36, -.24), (-.32, -.42), (-.12, -.49), (.08, -.42), (.12, -.24)], True, .6); c.drawPath(g, F('#E8A858')); c.drawPath(g, S(W)); g = ret(-.40, -.25, .15, -.16, .03); c.drawPath(g, F('#6AC84A')); c.drawPath(g, S(W * .8)); g = ret(-.38, -.18, .13, -.10, .03); c.drawPath(g, F('#7A4426')); c.drawPath(g, S(W * .8)); g = ret(-.37, -.11, .12, -.02, .04); c.drawPath(g, F('#E8A858')); c.drawPath(g, S(W * .8)); g = ret(-.58, -.03, .58, .05, .03); c.drawPath(g, F('#4A7AD8')); c.drawPath(g, S(W))
        c.restore(); [(c.drawPath(el(float(h[0]), float(h[1]) + .02, .065, .055), F('#FFFFFF')), c.drawPath(el(float(h[0]), float(h[1]) + .02, .065, .055), S(.024))) for h in (a, b)]
    return f
def planta_b(vira=0.):
    """blueprint held open in both hands; drawing of a castle standing on legs"""
    def f(c, s, q):
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; c.save(); c.translate(float(m[0]), float(m[1]) - .10); c.rotate(vira); g = pol([(-.60, -.40), (.60, -.44), (.62, .40), (-.58, .42)]); c.drawPath(g, F('#2E62C0')); c.drawPath(g, S(.034)); w = lambda *p: c.drawPath(pol(p, False), S(.026, '#FFFFFF')); w((-.48, .0), (.48, .0)); [w((x, .0), (x, .30)) for x in (-.40, -.14, .14, .40)]; w((-.52, .30), (.52, .30)); w((-.30, .0), (-.30, -.20), (-.20, -.32), (-.10, -.20), (-.10, -.12), (.10, -.12), (.10, -.22), (.20, -.36), (.30, -.22), (.30, .0)); c.restore()
    return f
def colher_s(lado='D', sopa=True):
    def f(c, s, q): x, y = mao_de(s, lado); c.save(); c.translate(x, y); c.rotate(-28); c.drawLine(-.10, 0, .30, 0, S(.075)); c.drawLine(-.10, 0, .30, 0, S(.040, '#DCE6F4')); g = el(.42, 0, .15, .09); c.drawPath(g, F('#DCE6F4')); c.drawPath(g, S(.030)); (c.drawPath(el(.42, -.02, .11, .05), F('#F58A2A')) if sopa else None); c.restore()
    return f
def _bota(c, x, y, s=1, k=1.):
    """cowboy boot, sole at y, toe to the side s"""
    c.save(); c.translate(x, y); c.scale(s * k, k); g = cur([(-.13, -.44), (.13, -.44), (.12, -.16), (.30, -.08), (.36, .0), (-.12, .0), (-.14, -.18)], True, .6); c.drawPath(g, F('#B8622A', 1, gl((-.1, -.4), (.3, 0), ['#E0924E', '#B8622A', '#7E3E16'], None))); c.drawPath(g, S(.040)); c.drawLine(-.12, -.40, .12, -.40, S(.035, '#FFE0A0')); c.drawPath(cur([(-.08, -.30), (0, -.24), (.08, -.30)]), S(.024, '#FFE0A0')); c.drawLine(-.13, .0, .36, .0, S(.045)); c.drawPath(el(-.19, -.12, .06, .06), F('#FFD23E')); c.drawPath(el(-.19, -.12, .06, .06), S(.022)); c.restore()
def pernas_b(c, q, x=0., y=0., abre=.24, passo=.0, k=1., cor='#3E62A4', alt=.55):
    """two trouser legs with cowboy boots; feet on y = 0. passo = size of the step"""
    for i, s in enumerate((-1, 1)): a = q * .55 + i * math.pi; dx = passo * math.sin(a); up = max(0, math.cos(a)) * passo * .7; X = x + s * abre + dx; c.drawLine(x + s * abre * .8, y - alt - .25, X, y - .36 - up, S(.20 * k)); c.drawLine(x + s * abre * .8, y - alt - .25, X, y - .36 - up, S(.13 * k, cor)); _bota(c, X, y - up, 1, k)
def arbusto(c, q, pisca=False, passo=.10):
    """walking bush: boots under it, hat on top, two eyes inside. Origin on the ground, about 2.6 high"""
    pernas_b(c, q, 0, 0, .30, passo, 1.1); r = random.Random(3); G_ = ('#3E8E3A', '#5AB04A', '#82CC5E'); b = .03 * math.sin(q * .55 * 2)
    P = [(-.62, -.95), (.62, -.95), (-.78, -1.30), (.78, -1.30), (-.45, -1.66), (.45, -1.66), (0, -1.86), (0, -.95), (-.30, -1.2), (.30, -1.2)]; g = skia.Path(); [g.addCircle(x, y + b, .40) for x, y in P]; g = skia.Simplify(g) or g; c.drawPath(g, S(E * 2.6)); c.drawPath(g, F(G_[0], 1, gl((-.8, -2.1), (.7, -.6), [G_[2], G_[1], G_[0], '#2A6A2E'], None)))
    for _ in range(46):
        a, d = r.uniform(0, 6.28), math.sqrt(r.random()); x, y = .92 * d * math.cos(a), -1.30 + .72 * d * math.sin(a) + b; c.save(); c.translate(x, y); c.rotate(r.uniform(-60, 60)); l = cur([(-.09, 0), (0, -.05), (.10, 0), (0, .05)], True, .8); c.drawPath(l, F(r.choice(G_))); c.drawPath(l, S(.016, '#1E5A24')); c.restore()
    h = el(0, -1.34 + b, .40, .21); c.drawPath(h, F('#14301A')); c.drawPath(h, S(.03, '#1E5A24'))
    for s in (-1, 1): c.drawPath(el(s * .16, -1.34 + b, .12, .12), F('#FFFFFF')); c.drawPath(el(s * .16, -1.34 + b, .12, .12), S(.03)); c.drawPath(el(s * .16 + .06 * math.sin(q * .22), -1.33 + b, .045, .05), F(TR))
    c.save(); c.translate(0, -2.14 + b); B.HAT['stetson'](c, D(vira=0, hp=0)); c.restore()
def caixa_p(c, q, passo=.10):
    """walking cardboard box: boots, hand-hole with eyes, hat on top"""
    pernas_b(c, q, 0, 0, .28, passo, 1.1); b = .03 * math.sin(q * .55 * 2); c.save(); c.translate(0, b); c.rotate(2.5 * math.sin(q * .55)); g = ret(-.86, -1.98, .86, -.62, .03); c.drawPath(g, F('#D8A468', 1, gl((-.8, -2), (.8, -.6), ['#F2C88E', '#D8A468', '#A8743E'], None))); c.drawPath(g, S(E * 1.2)); c.drawRect(skia.Rect.MakeLTRB(-.13, -1.96, .13, -.64), F('#EAD0A0', .9)); f = pol([(-.86, -1.98), (.86, -1.98), (.70, -2.16), (-.70, -2.16)]); c.drawPath(f, F('#EFC48A')); c.drawPath(f, S(E)); h = ret(-.42, -1.66, .42, -1.36, .13); c.drawPath(h, F('#3A2416')); c.drawPath(h, S(.034))
    for s in (-1, 1): c.drawPath(el(s * .17, -1.51, .115, .115), F('#FFFFFF')); c.drawPath(el(s * .17, -1.51, .115, .115), S(.03)); c.drawPath(el(s * .17 + .05 * math.sin(q * .25), -1.50, .045, .05), F(TR))
    letra_m(c, 'NOT A', 0, -1.13, .24, '#7A2A24', esp=0); letra_m(c, 'COWBOY', 0, -.86, .27, '#7A2A24', esp=0); c.save(); c.translate(0, -2.16); B.HAT['stetson'](c, D(vira=0, hp=0)); c.restore(); c.restore()
def cavalo_p(c, q, passo=.12, chap=True, botas=True):
    """pantomime horse facing +x: cloth body with a zip in the middle, four human legs, boots in front, hat on"""
    b = .035 * math.sin(q * .55 * 2)
    def perna_c(x, i, bota):
        a = q * .55 + i * math.pi; dx = passo * math.sin(a); up = max(0, math.cos(a)) * passo * .7; c.drawLine(x, -1.10, x + dx, -.30 - up, S(.30)); c.drawLine(x, -1.10, x + dx, -.30 - up, S(.22, CAV[1])); (_bota(c, x + dx, -up, 1, 1.15) if bota else (c.drawPath(ret(x + dx - .16, -.26 - up, x + dx + .22, -up, .07), F('#5A3420')), c.drawPath(ret(x + dx - .16, -.26 - up, x + dx + .22, -up, .07), S(.04))))
    perna_c(-.78, 1, False); perna_c(.86, 0, botas); t = cur([(-1.24, -1.75 + b), (-1.62, -1.70), (-1.70 + .06 * math.sin(q * .3), -1.10), (-1.52, -.86), (-1.44, -1.2), (-1.18, -1.50)], True, .8); c.drawPath(t, F('#5A3218')); c.drawPath(t, S(E))
    g = cur([(-1.26, -1.70 + b), (-.60, -1.96 + b), (0, -1.80 - b), (.60, -1.94 + b), (1.16, -1.92 + b), (1.26, -1.40), (1.02, -.98), (.40, -.92), (0, -1.02), (-.50, -.90), (-1.12, -1.00), (-1.32, -1.36)], True, .8); c.drawPath(g, F(CAV[1], 1, gl((0, -2), (0, -.9), list(CAV), None))); c.drawPath(g, S(E * 1.15)); c.drawPath(cur([(.02, -1.79), (-.05, -1.4), (.02, -1.03)]), S(.05, '#4A2810')); d = S(.03, '#FFE0A0'); d.setPathEffect(skia.DashPathEffect.Make([.05, .05], 0)); c.drawPath(cur([(.02, -1.79), (-.05, -1.4), (.02, -1.03)]), d); [c.drawPath(el(x, y, .14, .10), F('#E8C49A', .9)) for x, y in ((-.72, -1.52), (-.40, -1.25), (.55, -1.35))]
    perna_c(-.42, 0, False); perna_c(.52, 1, botas); c.save(); c.translate(1.12, -2.06 + b); c.rotate(4 * math.sin(q * .3)); c.scale(1.05, 1.05); _cabeca_cavalo(c, q, chap); c.restore()
def cauda_c(c, s, q):
    """horse tail behind the back half of the suit"""
    b = .05 * math.sin(q * .15); g = cur([(.20, 1.15), (.58, 1.05), (.80 + b, 1.40), (.74 + b, 1.95), (.60, 1.70), (.40, 1.42)], True, .8); c.drawPath(g, F('#5A3218')); c.drawPath(g, S(E))
def cauda_d(c, s, q):
    b = .06 * math.sin(q * .16); g = cur([(-.1, 1.05), (-.70, 1.30), (-1.15, 1.10 + b), (-1.35, .70 + b), (-1.02, .84 + b), (-.75, .98), (-.1, .80)], True, .8); c.drawPath(g, F('#4AB04E')); c.drawPath(g, S(E)); t = pol([(-1.35, .74 + b), (-1.60, .62 + b), (-1.38, .42 + b), (-1.18, .62 + b)]); c.drawPath(t, F('#FFB52E')); c.drawPath(t, S(E * .9))
def asas_d(c, s, q):
    cauda_d(c, s, q)
    for sg in (-1, 1): g = cur([(sg * .25, .75), (sg * .75, .25), (sg * 1.10, .30), (sg * .95, .62), (sg * 1.0, .92), (sg * .72, .90), (sg * .5, 1.12)], True, .5); c.drawPath(g, F('#FFB52E')); c.drawPath(g, S(E))
def vapor2(Q, q, P, q0, q1, k=.10, n=2):
    """steam curls from a hot bowl"""
    poeira(Q, q, P, k, q0, n, cont=(q0, q1), vida=26, cor=('#FFFFFF', '#F4F0FA', '#FFFFFF'), vz=.8, alfa=.45, prof=False)
def espalha(Q, q, P, q0, n=14, tam=.5, cor=('#FFE48A', '#FFFFFF', '#FF9AD0', '#8AE8FF'), dur=22, seed=1):
    """magic stars that fly apart and go out"""
    t = q - q0
    if not 0 <= t < dur: return
    r = random.Random(seed); p, z, f = proj(q, P); u = 1 - math.exp(-t * .16)
    for i in range(n): a = r.uniform(0, 6.28); d = f / z * tam * r.uniform(.5, 1.6) * u; Q.estrela(float(p[0] + math.cos(a) * d), float(p[1] + math.sin(a) * d + t * t * .5), f / z * .10 * tam * r.uniform(.6, 1.5) * (1 - t / dur), r.choice(cor), 1., i * 20 + t * 4, 4, .18)
def pontilhado(Q, q, L_, q0, dur, cor='#FFD23E', w=13, passo=34):
    """dotted route through world points that draws itself"""
    if q < q0: return
    P = [proj(q, p)[0] for p in L_]; T = np.linspace(0, 1, len(P)); k = min(1., (q - q0) / float(dur)); d = np.r_[0, np.cumsum([np.hypot(*(b - a)) for a, b in zip(P, P[1:])])]; X = np.arange(0, d[-1] * k, passo); xs = np.interp(X, d, [p[0] for p in P]); ys = np.interp(X, d, [p[1] for p in P]); Q.pinta(lambda c: [(c.drawPath(el(float(a), float(b), w * 1.5, w * 1.5), F('#1A1420')), c.drawPath(el(float(a), float(b), w, w), F(cor))) for a, b in zip(xs, ys)]); return (float(np.interp(d[-1] * k, d, [p[0] for p in P])), float(np.interp(d[-1] * k, d, [p[1] for p in P])))
