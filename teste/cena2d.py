from ajuda import *
from ator25 import Ator2 as Ator, parede
import elenco, plano
from bonecos import EL, D
from elenco import AZM
from porco import porco, bandeira, ROSA, FANT
EL['us1'] = D(EL['sold'], roupa=AZM, chapeu='capazul'); EL['us2'] = D(EL['sold2'], roupa=AZM, chapeu='capazul')
EL['uk2'] = D(EL['guarda'], bigode=None, w=(.25, .33), cab='#8A5C3A', cab2='#5E3C24')
def lisa(t): t = min(max(t, 0), 1); return t * t * (3 - 2 * t)
def fuzil(c, s, q):
    a, b = s.J['E'], s.J['D']; ang = math.degrees(math.atan2(a[1] - b[1], a[0] - b[0])); c.save(); c.translate(*map(float, b)); c.rotate(ang); c.translate(-.07 * math.exp(-(q - 72) * .3) if q >= 72 else 0, 0)
    for w, cr in ((.115, TR), (.070, '#8A4E2E')): c.drawLine(-.38, .07, .34, 0, S(w, cr))
    for w, cr in ((.070, TR), (.034, '#5A6072')): c.drawLine(.28, -.01, 1.12, -.03, S(w, cr))
    c.restore()
PIG = (-.62, .55, 0.); BOCA_ARMA = (.05, .72, .86)
@uma
def _A():
    return Ator('fazend', [(0, (1.9, 1.35)), (22, (.92, .98), 'freio')],
                {0: dict(E=(-.42, .70), D=(.42, .80), r=-50), 16: dict(E=(-.66, -.38), D=(.62, -.40), inc=7, r=-14), 34: dict(E=(-.44, .62), D=(.16, .52), inc=0, r=-22), 48: dict(E=(-.70, .42), D=(.02, .28), inc=-5, cab=-4, r=-30),
                 66: dict(ag=.10, inc=-7), 72: dict(E=(-.58, .26), D=(.12, .16), inc=9, ag=0, ramp=2), 88: dict(E=(-.50, .62), D=(.12, .50), inc=0, cab=0), 108: dict(cab=6, inc=3)},
                [(0, 'foco'), (14, 'susto'), (32, 'furia'), (48, dict(c='bravo', b='grade')), (72, 'grita'), (88, 'esperto'), (112, 'orgulho')], 0, 145, U=.60, sem=2, frente=lambda c, s, q: fuzil(c, s, q) if q >= 38 else None,
                olhar=[(0, PIG), (120, None)])
def A(Q, q):
    a = _A(); t = q / 30.; k = lisa((q - 80) / 11); salto = .42 * math.sin(math.pi * min(1, max(0, (q - 73) / 14))) if q < 88 else .05 * abs(math.sin((q - 88) * .55)) * math.exp(-(q - 88) * .22)
    if q < 72: o = dict(olho_='feliz' if q < 14 or 24 <= q < 40 else 'anel', boca_=.5 + .5 * math.sin(q * .85), batata=.95 - .012 * q if q < 40 else .5, cab=6 + 5 * math.sin(q * .85), pu=.036); o.update(dict(g=(.8, -.7), sobr_=(-.03, -8)) if q >= 40 else {})
    else: o = dict(olho_='anel' if q < 84 else 'xis', boca_=1. if q < 84 else .3, pu=.02, batata=0 if q < 90 else 1., cab=-10 * (1 - k), sobr_=(-.05, -10) if q < 84 else None, anda=1. if q < 84 else 0)
    sprite(Q, q, np.array(PIG) + [-.16 * k, 0, salto], .56, lambda c: porco(c, t, tomba=k, **o), (-1.4, 1.6, -2.2, .4), chao=0.)
    pinta(Q, q, [a]); exclama(Q, q, (.92, 1.0, 2.35), 15)
    if q < 72 and q % 1 == 0:   # crumbs while it eats
        for j in range(3): r = random.Random(q // 6 * 7 + j); u = (q % 6) / 6; p, z, f = proj(q, (PIG[0] + .55 + r.uniform(-.05, .25) * u, .5, .32 + r.uniform(.05, .2) * u - .45 * u * u)); Q.pinta(lambda c: c.drawCircle(float(p[0]), float(p[1]), f / z * .014, F('#E0B070')))
    clarao(Q, q, BOCA_ARMA, q - 72); poeira(Q, q, BOCA_ARMA, .55, 72, 14, vida=34, cor=('#B8B4BC', '#E4E0E2', '#FFFFFF'), vx=-.6, alfa=.9, seed=3); poeira(Q, q, (PIG[0], .5, .05), .8, 86, 9, vida=26, cor=('#8A6242', '#B88A5E', '#E0BC8C'), seed=5)
    titulo(Q, q, 72, 92, 'BANG!', xy=(500, 400), t=230, cor='#FFD23E')
def clarao(Q, q, P, t, r=.62, ang=0):
    if not 0 <= t < 3: return
    p, z, f = proj(q, P); R_ = r * f / z * (1.2 - .25 * t); Q.brilho(float(p[0]), float(p[1]), R_ * 1.6, '#FFB040', .8); Q.estrela(float(p[0]), float(p[1]), R_, '#FFE9A0', 1., ang, 5, .05)
@uma
def _B():
    marcha = lambda q0, s: {q0 + i * 12: dict(ag=.05 if i % 2 else 0, cab=2 if i % 2 else -2) for i in range(4)}
    L = [Ator('major', [(127, (-1.05, 2.0)), (152, (-.95, .95), 'freio')], {127: dict(E=(-.44, .9), D=(.44, .9), r=14), 146: dict(D=(.72, -.62), E=(-.46, .5), inc=-4, r=20), 164: dict(D=(.86, -.10), r=34, inc=4), 184: dict(D=(.44, .8), E=(-.44, .8), r=70, inc=-3), 204: dict(E=(-.60, -.30), D=(.60, -.30), r=120, inc=-6)},
              [(127, 'foco'), (145, 'grita'), (165, 'ordem'), (184, 'duvida'), (200, 'susto')], 127, 240, U=.64, sem=1, fala=(140, 178), olhar=[(127, None), (180, (3, 14, 2))])]
    for i, (n_, x, y) in enumerate((('us1', -1.95, 1.75), ('us2', -.25, 1.95), ('us1', -1.15, 2.5))):
        L.append(Ator(n_, [(127, (x - .1, y + 1.0)), (152 + i * 2, (x, y), 'freio')], {127: dict(E=(-.44, .50), D=(.10, .62), r=16), 186 + i * 4: dict(r=80), 204 + i * 4: dict(ag=.2, r=130)}, [(127, 'foco'), (160 + i * 3, 'bravo'), (190 + i * 3, 'confuso'), (206 + i * 2, 'medo')], 127, 240, U=.58, sem=i + 3, frente=fuzil2, olhar=[(127, None), (184 + i * 4, (3, 14, 2))]))
    L.append(Ator('guarda', [(172, (2.7, 1.5)), (194, (1.62, 1.35), 'freio')], {172: dict(E=(-.44, .9), D=(.44, .9), r=-40), 194: dict(E=(-.40, .30), D=(.80, -.62), inc=4, r=-14), 214: dict(D=(.70, -.85), inc=-4), 226: dict(D=(.84, -.55))}, [(172, 'foco'), (192, 'grita'), (212, 'orgulho'), (224, 'esperto')], 172, 240, U=.62, sem=6, fala=(186, 222), olhar=[(172, (-1, 1, 1.5)), (208, None)]))
    return L
def fuzil2(c, s, q):   # rifle on the shoulder
    b = s.J['D']; c.save(); c.translate(float(b[0]), float(b[1])); c.rotate(-76)
    for w, cr in ((.105, TR), (.065, '#8A4E2E')): c.drawLine(-.30, .03, .40, 0, S(w, cr))
    for w, cr in ((.062, TR), (.030, '#6A7084')): c.drawLine(.36, -.01, 1.10, -.02, S(w, cr))
    c.restore()
FROTA = ((-8.6, 23, 1.0), (-3.4, 28, 1.0), (1.4, 22, .95), (6.8, 28, 1.05), (11.4, 23, 1.0))
def B(Q, q):
    t = q / 30.
    sprite(Q, q, (-2.55, 2.9, 0), 1., lambda c: bandeira(c, t, 'us'), (-.3, 2., -3.6, .2)); sprite(Q, q, (2.15, 2.3, 0), .74, lambda c: bandeira(c, t + 1, 'uk'), (-.3, 2., -3.6, .2))
    L = _B(); pinta(Q, q, L[:4] + (L[4:] if q >= 172 else []))
    if q < 170: poeira(Q, q, lambda k: (-1.0, 1.2, 0), .9, 127, 2, cont=(127, 152), vida=24, cor=('#C8A878', '#E4CCA0', '#FFF0D0'), alfa=.45)
    for i, (x, y, s) in enumerate(FROTA):   # count the ships
        q0 = (197, 202, 207, 212, 217)[i]
        if q >= q0: p, z, f = proj(q, (x, y, 7.0 * s)); k = salta(q - q0, .8, .35, .6); Q.pinta(lambda c: (c.save(), c.translate(float(p[0]), float(p[1])), c.scale(k, k), letra(c, str(i + 1), 0, 0, 116, '#FFD23E'), c.restore()))
@uma
def _C():
    a = Ator('major', [(222, (-1.02, 1.75))], {222: dict(E=(-.20, .46), D=(.22, .50), r=22, cab=7), 262: dict(cab=0), 272: dict(E=(-.60, -.20), D=(.56, -.25), inc=-7, r=26)}, [(222, 'triste'), (270, 'susto'), (286, 'uau')], 222, 296, U=.60, sem=1, olhar=[(222, (0, 1.4, .5)), (268, (0, 1.5, 1.9))], extra=dict(semchapeu=True), semchapeu=lambda q: True)
    b = Ator('guarda', [(222, (1.04, 1.8))], {222: dict(E=(-.22, .50), D=(.20, .46), r=-22, cab=-7), 264: dict(cab=0), 274: dict(E=(-.56, -.25), D=(.60, -.20), inc=7, r=-26)}, [(222, 'triste'), (272, 'susto'), (288, 'uau')], 222, 296, U=.60, sem=4, olhar=[(222, (0, 1.4, .5)), (270, (0, 1.5, 1.9))], semchapeu=lambda q: True)
    return a, b
def C(Q, q):
    t = q / 30.; pinta(Q, q, list(_C()))
    def txt(s, z, tam, cor):
        parede(Q, q, (0, 1.505, z), 1.0, lambda c: (c.save(), c.scale(.001, .001), letra(c, s, 0, 0, tam * 1000, cor, '#F6E2B8', .0), c.restore()), (-.7, .7, -.3, .3), vol=False, frente=.25)
    txt('R.I.P. PIG', .885, .165, '#4A2A1C'); txt('1859', .69, .125, '#8A3A24')
    if q >= 262:   # the ghost
        u = q - 262; sobe = 1 - math.exp(-u * .16) * math.cos(u * .22); z = .85 + .72 * sobe + .03 * math.sin(u * .25); al = min(1, u / 6)
        p, zz, f = proj(q, (0.02, 1.35, z + .45)); Q.brilho(float(p[0]), float(p[1]), f / zz * .62, '#FFF2C0', .50 * al)
        sprite(Q, q, (-.06, 1.35, z), .56, lambda c: porco(c, t, cor=FANT, halo=True, olho_='feliz' if q >= 274 else 'anel', pu=.036, g=(.3, .3), batata=.9, boca_=.5 + .5 * math.sin(q * .8), cab=4 * math.sin(q * .8), sobr_=(-.03, -8)), (-1.4, 1.6, -2.4, .4), sombra=0, alfa=.93 * al, frente=.3)
        r = random.Random(5)
        for j in range(9): a = r.uniform(0, 6.28); d = .55 + .35 * r.random(); w = math.sin(q * .35 + j * 1.7); p, zz, f = proj(q, (math.cos(a) * d, 1.3, z + .42 + math.sin(a) * d * .75)); Q.estrela(float(p[0]), float(p[1]), max(0, w) * f / zz * .10 * al, '#FFF3C8', .9)
