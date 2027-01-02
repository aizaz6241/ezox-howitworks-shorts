# dx_hammam2d.py : cast of the island jail (kind old jailer with a white moustache, strict thin sahab, thief 420, old prisoner), bath things (brush, kettle stream, towel, duck ring, shower caps, foam), handcuffs, blue taps, ice
from prisao2d import *
from livro2d import oculos_l, halo
from praia2d import bolha_z, respingo, anel_agua
from parque2d import vapor2
from dx_chai2d import tem_copo, no_mundo, chaleira_d
from dx_khirki2d import deitado, bafo, nariz, tontura
from aviao2d import zzz
from dx_hammam_medidas import *
def amb(t): CTX['tons']['amb'] = t
class Gente(Pessoa):
    """actor whose props know the head (s.p and s._p)"""
    def desenho(s, q): r = super().desenho(q); s._p = r[1]; return r
MAO2 = '#FBF7F5'
def punho(c, x, y, r=.088): h = el(x, y, r, r * .88); c.drawPath(h, F(MAO2)); c.drawPath(h, S(.028))
# ---------------------------------------------------------------- clothes
KHA = ('#E2C07A', '#BE9650', '#94703A', '#5C431E'); MAR = ('#5A7AD8', '#2E4AA0', '#223878', '#121E48')
def farda_c(cor, gravata, avental=False):
    """uniform: belt, brass buttons, badge; avental = white rubber apron over it"""
    def f(c, w, h, t, k):
        a, b = w; x = t * .6; c.drawPath(ret(-b * 1.2, -.35, b * 1.2, h * 1.2), F(cor[1], 1, gl((-b, 0), (b, 0), list(cor), [0, .25, .64, 1])))
        c.drawLine(-b * 1.3, .76 * h, b * 1.3, .76 * h, S(.130)); c.drawLine(-b * 1.3, .76 * h, b * 1.3, .76 * h, S(.095, '#6A3E26'))
        if k:
            if avental: [(c.drawLine(x + s * .10, .0, x - s * .16, .62 * h, S(.060)), c.drawLine(x + s * .10, .0, x - s * .16, .62 * h, S(.034, '#FFFFFF'))) for s in (-1, 1)]
            return
        if avental:
            g = cur([(x - .15, .06), (x + .15, .06), (x + b * .62, .42 * h), (x + b * .80, h * 1.15), (x - b * .80, h * 1.15), (x - b * .62, .42 * h)], True, .55); c.drawPath(g, F('#FFFFFF', 1, gl((-b, 0), (b, 0), ['#FFFFFF', '#F4F6FA', '#D2D8E6'], None))); c.drawPath(g, S(.026)); [c.drawLine(x + s * .14, .07, x + s * .19, -.06, S(.030)) for s in (-1, 1)]; g = ret(x - .12, .56 * h, x + .12, .78 * h, .03); c.drawPath(g, F('#FFD9C8')); c.drawPath(g, S(.018)); c.drawPath(el(x + .0, .30 * h, .05, .065), F('#5AC0F0')); c.drawPath(el(x, .30 * h, .05, .065), S(.014)); return
        g = ret(x - .07, .70 * h, x + .07, .82 * h, .015); c.drawPath(g, F('#FFC83E')); c.drawPath(g, S(.018)); g = pol([(x - .12, -.05), (x + .12, -.05), (x, .30 * h)]); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.016)); g = pol([(x - .035, .02), (x + .035, .02), (x + .05, .20 * h), (x, .28 * h), (x - .05, .20 * h)]); c.drawPath(g, F(gravata)); c.drawPath(g, S(.012)); [botao(c, x, y * h, .026, '#FFD04A') for y in (.40, .55)]
        g = pol([(x + .15 + .055 * math.sin(i * .6283) * (1 if i % 2 == 0 else .45), .33 * h - .055 * math.cos(i * .6283) * (1 if i % 2 == 0 else .45)) for i in range(10)]); c.drawPath(g, F('#FFD23E')); c.drawPath(g, S(.012)); [(c.drawPath(ret(s * a * .80 - .09, -.035, s * a * .80 + .09, .035, .01), F('#FFC83E')), c.drawPath(ret(s * a * .80 - .09, -.035, s * a * .80 + .09, .035, .01), S(.014))) for s in (-1, 1)]
    return f
def camisola(c, w, h, t, k):
    """long night shirt, white with blue stripes"""
    a, b = w; x = t * .6; c.drawPath(ret(-b * 1.3, -.35, b * 1.3, h * 1.3), F('#FFFFFF', 1, gl((-b, 0), (b, 0), ['#FFFFFF', '#F4F4FC', '#CDD2E6'], None))); [c.drawLine(u * b, -.3, u * b * 1.12, h * 1.3, S(.030, '#6A9AE8')) for u in np.linspace(-1, 1, 9)]
    if k: return
    c.drawLine(x, .0, x, .5 * h, S(.016)); [botao(c, x + .03, y * h, .022, '#FFD04A') for y in (.14, .28, .42)]
    for s in (-1, 1): g = pol([(x, .03), (x + s * .17, -.05), (x + s * .15, .10)]); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(.016))
def touca_s(c, p):
    """night cap: fluffy edge, tip that hangs to the side with a pompom"""
    tau = math.radians(14 + (p.hp or 0)); q = (p.q or 0); b = .03 * math.sin(q * .15); g = cur([(-.43, .0), (-.36, -.30), (-.05, -.46), (.30, -.40), (.58, -.16 + b), (.66, .10 + b), (.50, .02 + b), (.43, -.02)], True, .75); c.drawPath(g, F('#4A86E0', 1, gl((-.4, -.4), (.5, .1), ['#8AB8FF', '#4A86E0', '#2A5AAE'], None))); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawLine(-.6, y, .8, y + .22, S(.050, '#FFFFFF')) for y in (-.52, -.34, -.16)]; c.restore(); c.drawPath(g, S(E)); g = pol(np.vstack([anel(.475, .055, tau, 40, -92, 92), anel(.465, -.070, tau, 40, -92, 92)[::-1]])); c.drawPath(g, F('#FFFFFF')); c.drawPath(g, S(E * .9)); o = el(.655, .13 + b, .085, .085); c.drawPath(o, F('#FFFFFF')); c.drawPath(o, S(E * .85))
def touca_p(cor=('#FF8AB8', '#FFC4DC', '#D8568C')):
    """puffy shower cap with dots and a frill"""
    def f(c, p):
        tau = math.radians(14 + (p.hp or 0)); g = cur([(-.47, .02), (-.56, -.20), (-.38, -.46), (0, -.56), (.38, -.46), (.56, -.20), (.47, .02), (0, .08)], True, .9); c.drawPath(g, F(cor[0], 1, gl((-.5, -.5), (.5, 0), [cor[1], cor[0], cor[2]], None))); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawPath(el(x + (p.vira or 0) * .5, y, .050, .046), F('#FFFFFF')) for x, y in ((-.34, -.16), (-.16, -.38), (.04, -.20), (.24, -.40), (.38, -.16), (-.12, -.06), (.20, -.04))]; c.restore(); c.drawPath(g, S(E)); n = 11; P_ = anel(.49, .01, tau, 40, -92, 92); [(c.drawPath(el(float(P_[i][0]), float(P_[i][1]), .062, .055), F(cor[1])), c.drawPath(el(float(P_[i][0]), float(P_[i][1]), .062, .055), S(.024))) for i in np.linspace(0, len(P_) - 1, n).astype(int)]
    return f
def topete_c(c, p):
    """black quiff with a shine"""
    x = (p.vira or 0) * .6
    if p.nuca: return
    g = cur([(-.30 + x * .4, -.33), (-.34 + x * .5, -.50), (-.12 + x, -.66), (.16 + x, -.80), (.40 + x, -.74), (.30 + x, -.62), (.38 + x, -.54), (.22 + x * .8, -.47), (.27 + x * .6, -.36), (.0 + x * .6, -.40)], True, .75); c.drawPath(g, F('#2A2433', 1, gl((-.4, -.6), (.4, -.2), ['#5A4E70', '#2A2433', '#16121E'], None))); c.drawPath(g, S(E * .9)); c.drawPath(cur([(-.20 + x * .6, -.46), (.02 + x, -.60), (.24 + x, -.69)]), S(.030, '#8A80A8'))
quepe_k = elenco._troca(B.quepe, {'#2C4E92': '#9A7438', '#3E66B2': '#C49C56', '#213C74': '#6E5226', '#3D67B4': '#B88E4A', '#4E7CCB': '#E0BE7C', '#3560AA': '#AE8442'}, 'quepe_k')
B.HAT.update(quepe_k=quepe_k, touca_s=touca_s, touca_p=touca_p(), touca_q=touca_p(('#6AD0E0', '#C8F4F8', '#3A98AE')), topete_c=topete_c, quepe_s=B.quepe); B.YH.update(quepe_k=B.YH.get('quepe', -.3) - .07, quepe_s=B.YH.get('quepe', -.3) - .07, touca_s=-.285, touca_p=-.27, touca_q=-.27, topete_c=0.)
BGB = ('#F6F2F6', 1.50, 'morsa')
EL['jelar'] = D(EL['vinc'], roupa=farda_c(KHA, '#8A3A2A', True), chapeu='quepe_k', cab='#E8E4EA', cab2='#B4AEBC', w=(.32, .45), h=.98, perna=.14, bigode=BGB, manga=KHA[1], calca='#6E5632', topo=None)
EL['jelar_u'] = D(EL['jelar'], roupa=farda_c(KHA, '#8A3A2A'))
EL['jelar_n'] = D(EL['jelar'], roupa=camisola, chapeu='touca_s', manga='#F4F4FC', calca='#F4F4FC')
EL['sahab'] = D(EL['vinc'], roupa=farda_c(MAR, '#E8303A'), chapeu='quepe_s', cab='#2A2433', cab2='#15121E', w=(.215, .265), h=1.18, perna=.10, bigode=('#2A2433', .80, 'escova'), manga=MAR[1], calca='#222E5E', topo=None)
def nu_t(c, w, h, t, k):
    """towel round the waist, bare chest as a plain cartoon body"""
    b = w[1]; c.drawPath(ret(-b * 1.3, -.35, b * 1.3, h * 1.3), F('#FCF6F2', 1, gl((-b, 0), (b, 0), ['#FFFFFF', '#FBF3EE', '#DDD0D8'], None))); y = .40 * h; c.drawPath(ret(-b * 1.3, y, b * 1.3, h * 1.3), F('#FF6A3A')); [c.drawLine(-b * 1.4, y + v, b * 1.4, y + v + .02, S(.060, '#FFF6E8')) for v in (.10, .26, .42, .58)]; c.drawLine(-b * 1.4, y, b * 1.4, y + .01, S(.030))
EL['sahab_t'] = D(EL['sahab'], roupa=nu_t, chapeu='touca_p', manga='#FCF8F6', calca='#FCF8F6')
EL['chor'] = D(EL['preso'], roupa=lambda *a: listras_p(*a, num='420'), chapeu='topete_c', cab='#2A2433', cab2='#15121E', w=(.245, .295), h=.96, bigode=('#2A2433', .86, 'guidao'), topo=-.262, cabk=.45)
EL['gunda'] = D(EL['pr1'], chapeu=None, topo=-.262, cabk=.4, w=(.35, .45))
EL['gunda2'] = D(EL['pr3'], chapeu='touca_q')
EL['baba_q'] = D(EL['pr2'], cab='#F2EEF2', cab2='#BEB8C4', bigode=('#F6F2F6', 1.35, 'morsa'), barba='#F2EEF2', barbat=['#FFFFFF', '#F0ECF0', '#C4BECA'])
def cicatriz(c, s, q):
    """scar with stitches on the cheek of the big one"""
    p = s.p
    if p.nuca: return
    x = (p.vira or 0) * 1.1 + .24; y = -.02 + (p.sobe or 0) * .7; c.save(); c.rotate(p.ang or 0); c.drawLine(x - .03, y - .14, x + .05, y + .08, S(.030, '#D8586A')); [c.drawLine(x - .07 + .025 * i, y - .08 + .07 * i, x + .03 + .025 * i, y - .11 + .07 * i, S(.022, '#8A3A4A')) for i in range(3)]; c.restore()
# ---------------------------------------------------------------- people in tubs
ZT = -.56
def na_tina(nome, k, K, caras, q0, q1, U=.62, dx=0., dy=.03, dz=0., **kw):
    """somebody who sits in tub k up to the shoulders"""
    x, y = TUBS[k]; kw.setdefault('sem', 3); return Gente(nome, [(q0, (x + dx, y + dy, ZT + dz))], K, caras, q0, q1, U=U, sombra=0, anda=False, extra=dict(pernas=[]), **kw)
def espuma_c(k=1.):
    """foam crown on the head (use as frente=)"""
    def f(c, s, q): c.save(); c.rotate(s.p.ang or 0); c.scale(k, k); bolha_z(c, s, q); c.restore()
    return f
def bolhinhas(Q, q, P, q0, q1, n=9, seed=1, r=.5, sobe=.9, vida=60, t=.045):
    """soap bubbles that float up from P and burst"""
    g = random.Random(seed); L = []
    for j in range(n):
        f = g.uniform(0, vida); a = (q - q0 + f) % vida; u = a / vida
        if not q0 <= q < q1: continue
        x = g.uniform(-r, r); w = np.array(P, float) + [x + .10 * math.sin(q * .07 + j * 2), g.uniform(-.2, .2), sobe * u]; p, z, fo = proj(q, w); k = fo / z * t * g.uniform(.5, 1.3) * min(1, u * 6)
        if z > .4 and u < .95: L.append((float(p[0]), float(p[1]), k))
    Q.pinta(lambda c: [(c.drawPath(el(x, y, k, k), F('#BFEFFF', .35)), c.drawPath(el(x, y, k, k), S(max(1.6, k * .14), '#FFFFFF', .95)), c.drawPath(el(x - k * .35, y - k * .35, k * .22, k * .16), F('#FFFFFF')), c.drawPath(el(x + k * .25, y + k * .3, k * .3, k * .12), F('#FFB0E0', .5))) for x, y, k in L])
def bhaap(Q, q, P, q0, q1, k=.34, seed=0, alfa=.30, vz=.8):
    """steam over hot water"""
    poeira(Q, q, P, k, q0 - 30, 2, cont=(q0 - 30, q1), vida=34, cor=('#FFFFFF', '#F2F8FF', '#FFFFFF'), vz=vz, seed=seed, alfa=alfa, prof=False)
# ---------------------------------------------------------------- things in the hands
def escova(lado='D', k=1., ang=lambda q: 0.):
    """long bath brush; s.cerda = screen point of the bristles"""
    def f(c, s, q):
        x, y = mao_de(s, lado); a = ang(q); c.save(); c.translate(x, y); c.rotate(a); c.scale(k, k); c.drawLine(0, .16, 0, -.62, S(.110)); c.drawLine(0, .16, 0, -.62, S(.064, '#E8A85E')); g = ret(-.10, -1.02, .07, -.58, .06); c.drawPath(g, F('#D88E44')); c.drawPath(g, S(.040)); [c.drawLine(-.10, v, -.24, v - .01, S(.040, '#FFF8E8')) for v in np.linspace(-.98, -.62, 9)]; [c.drawLine(-.10, v, -.24, v - .01, S(.012, '#8A8098')) for v in np.linspace(-.96, -.64, 8)]; c.restore(); r = math.radians(a); s.cerda = s.m.p0 + s.m.M @ (s.Hc + np.array([x + k * (-.20 * math.cos(r) + .80 * math.sin(r)), y + k * (-.20 * math.sin(r) - .80 * math.cos(r))])); punho(c, x, y)
    return f
TL = ('#FF7A48', '#FFF6E8', '#D84E20')
def tauliya(c, x, y, k=1., ang=0.):
    """folded striped towel, 1 wide, its middle at (x, y)"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    for i, v in enumerate((.13, 0., -.13)):
        g = ret(-.50 + .01 * i, v - .075, .50 - .012 * i, v + .070, .065); c.drawPath(g, F(TL[0], 1, gl((0, v - .08), (0, v + .08), ['#FF9A6A', TL[0], TL[2]], None))); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawLine(u, v - .1, u, v + .1, S(.085, TL[1])) for u in (-.30, -.06, .18, .40)]; c.restore(); c.drawPath(g, S(.036))
    c.restore()
def tem_tauliya(k=.86, quando=lambda q: True, dy=-.10):
    """folded towel on both hands"""
    def f(c, s, q):
        if not quando(q): return
        a, b = np.array(mao_de(s, 'E')), np.array(mao_de(s, 'D')); m = (a + b) / 2; tauliya(c, float(m[0]), float(m[1]) + dy, k); [punho(c, float(h[0]), float(h[1]) + .02) for h in (a, b)]
    return f
def tauliya_s(Q, q, P, tam=.58, cai=0.):
    """the towel lying at a world point (its foot), hidden by nearer things"""
    sprite(Q, q, (P[0], P[1], P[2]), tam, lambda c: tauliya(c, 0, -.21, 1. + .06 * cai), (-.7, .7, -.6, .2), sombra=0, frente=.3)
def enrolado(larg=.60, y0=.56, ate=1.35):
    """striped towel round the shoulders, held together at the chest (use as frente=)"""
    def f(c, s, q):
        W = larg; b = .020 * math.sin(q * 1.9); g = cur([(-W * .55, y0 - .13), (0, y0 - .07), (W * .55, y0 - .13), (W * .98, y0 + .10), (W * 1.12 + b, y0 + .62), (W * 1.0, y0 + ate), (.10, y0 + ate + .05), (-W * 1.0, y0 + ate), (-W * 1.12 + b, y0 + .62), (-W * .98, y0 + .10)], True, .8); c.drawPath(g, F(TL[0], 1, gl((-W, 0), (W, 0), ['#FF9A6A', TL[0], TL[2]], None))); c.save(); c.clipPath(g, doAntiAlias=True); [c.drawPath(cur([(-W * 1.3, y0 + v), (0, y0 + v + .07), (W * 1.3, y0 + v)]), S(.085, TL[1])) for v in np.arange(.04, 1.5, .22)]; c.drawPath(cur([(.02, y0 + .10), (.08, y0 + .6), (.02, y0 + 1.5)]), S(.030, '#8A3A1E')); c.restore(); c.drawPath(g, S(E)); [punho(c, u, y0 + .10 + .01 * math.sin(q * 2.1 + u * 9), .080) for u in (-.07, .09)]
    return f
def hathkari(lado='D', k=1., quando=lambda q: True):
    """open handcuffs that dangle from one hand and glint"""
    def f(c, s, q):
        if not quando(q): return
        x, y = mao_de(s, lado); a = 9 * math.sin(q * .33); c.save(); c.translate(x, y); c.rotate(a); c.scale(k, k)
        for i, (cx_, cy_) in enumerate(((0, .20), (.07, .60))): o = el(cx_, cy_, .145, .155); c.drawPath(o, S(.115)); c.drawPath(o, S(.062, '#D8E2F2')); c.drawPath(ret(cx_ - .07, cy_ - .20, cx_ + .07, cy_ - .11, .02), F('#A8B6CE')); c.drawPath(ret(cx_ - .07, cy_ - .20, cx_ + .07, cy_ - .11, .02), S(.026))
        [(c.drawPath(el(.02 + .02 * j, .385 + .035 * j, .030, .026), S(.030)), c.drawPath(el(.02 + .02 * j, .385 + .035 * j, .030, .026), S(.014, '#D8E2F2'))) for j in range(3)]; c.restore(); punho(c, x, y)
    return f
def nal(c, x, y, k=1., ang=0., cor=('#8AC4FF', '#2E8CF0', '#1A5AB0')):
    """tap seen from the side: brass body, coloured wheel on top"""
    LT = ['#FFE9A0', '#F2B23A', '#B87A22']; c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); L_ = [(.30, 0), (-.06, 0), (-.20, .03), (-.24, .20)]; c.drawPath(cur(L_, False, .6), S(.190)); c.drawPath(cur(L_, False, .6), S(.125, LT[1])); c.drawPath(cur([(.28, -.035), (-.06, -.035), (-.19, .0)], False, .6), S(.030, LT[0])); g = ret(.22, -.13, .33, .13, .02); c.drawPath(g, F(LT[1])); c.drawPath(g, S(.034)); c.drawLine(.06, -.04, .06, -.24, S(.100)); c.drawLine(.06, -.04, .06, -.24, S(.052, LT[2])); g = el(.06, -.29, .24, .085); c.drawPath(g, F(cor[1], 1, gl((-.2, 0), (.3, 0), list(cor), None))); c.drawPath(g, S(.042)); c.drawPath(el(.06, -.30, .07, .030), F('#FFFFFF', .9)); c.restore()
def tem_nal(lado='D', k=1., quando=lambda q: True, ang=lambda q: 0., dy=-.16): return lambda c, s, q: (nal(c, mao_de(s, lado)[0], mao_de(s, lado)[1] + dy * k, k, ang(q)), punho(c, *mao_de(s, lado))) if quando(q) else None
def boia_pato(y0=1.10, k=1.):
    """rubber ring with a duck's head round the waist (use as frente=)"""
    AM = ['#FFF08A', '#FFCB1E', '#E89A0E']
    def f(c, s, q):
        v = .25 * (1 if (s.p.vira or 0) >= 0 else -1); c.save(); c.translate(0, y0 + .015 * math.sin(q * .2)); c.scale(k, k); g = el(0, .02, .62, .24); c.drawPath(g, S(.02)); c.drawPath(g, F(AM[1], 1, gl((-.6, -.2), (.6, .2), AM, None))); c.drawPath(g, S(E * 1.05)); c.drawPath(cur([(-.42, -.06), (0, -.13), (.42, -.06)]), S(.045, '#FFF6C0')); h = el(-.50, -.30, .24, .225); n = cur([(-.66, -.20), (-.66, .06), (-.34, .06), (-.34, -.20)], True, .5); c.drawPath(n, F(AM[1])); c.drawPath(n, S(E)); c.drawPath(h, F(AM[1], 1, gr((-.56, -.38), .34, AM, None))); c.drawPath(h, S(E)); b = cur([(-.70, -.30), (-.96, -.26), (-.94, -.18), (-.70, -.17)], True, .6); c.drawPath(b, F('#FF7A14')); c.drawPath(b, S(E * .8)); c.drawPath(el(-.57, -.36, .050, .060), F('#2A2030')); c.drawPath(el(-.585, -.38, .018, .020), F('#FFFFFF')); c.restore()
    return f
def gelo_i(c, x, y, k, ang=0.):
    """ice cube"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k); g = ret(-.5, -.5, .5, .5, .12); c.drawPath(g, F('#BFEAFF', 1, gl((-.5, -.5), (.5, .5), ['#FFFFFF', '#BDE8FF', '#6AB8EA'], None))); c.drawPath(g, S(.13, '#2A5A8E')); c.drawPath(pol([(-.28, .05), (-.28, -.28), (.05, -.28)], False), S(.11, '#FFFFFF')); c.restore()
def tem_gelo(lado='D', k=.20, quando=lambda q: True): return lambda c, s, q: (gelo_i(c, mao_de(s, lado)[0], mao_de(s, lado)[1] - .13, k, 12), punho(c, *mao_de(s, lado))) if quando(q) else None
def grito_r(Q, q, s, cor='#FFD23E', lados=(-1, 1)):
    """shout lines beside the head of actor s (call after drawing him)"""
    m, H_ = s.m, s.Hc
    def f(c):
        for sg in lados:
            for a in (-.42, 0, .42): k = .70 + .05 * math.sin(q * 1.4 + a * 5); d = np.array([sg * math.cos(a), math.sin(a)]); p0, p1 = [m.p0 + m.M @ (H_ + d * r + np.array([0, .10])) for r in (k, k + .24)]; c.drawLine(*map(float, p0), *map(float, p1), S(m.D * .070)); c.drawLine(*map(float, p0), *map(float, p1), S(m.D * .038, cor))
    Q.pinta(f)
def pinta2(Q, q, A, **k):
    """far to near, counting the place that moves"""
    def d(a): i = int(np.clip(q - a.q0, 0, a.n - 1)); return proj(q, a.W[i] + (np.array(a.base(q), float) if getattr(a, 'base', None) else 0))[1]
    for a in sorted(A, key=lambda a: -d(a)): a.desenha(Q, q, **k)
