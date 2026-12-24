# mundo.py : one place per scene
from monte3d import *
import plano
from plano import CLIPES, L_ as LN
def Q_(c): return CLIPES[c]['q']
def A1(): monte(40)
def B1(): monte(40)
def B2(): monte(40)
def K2(): monte(40)
def C1(): varanda()
def C3(): varanda(mesa_=False)
def K1(): varanda(mesa_=False)
def C2(): monte(40)
def D1():
    ceu(60, .62); f = lambda X, Y: .06 * np.sin(X * .8) * np.cos(Y * .7) + .10 * np.clip(np.abs(Y - .8) - 1.2, 0, 3) - np.clip((Y - 9) / 60, 0, 1) * 5; terreno(f, foco=(0, 2.)); longe(-6)
    v = vazio('mini', (1.0, 62, 7.6)); v.scale = (.42,) * 3; m = granito('granito_m', ('#A59B94', '#CFC6BC', '#EFE8DE'), 1., neb=('#CFE2F2', 60, 600, .55))
    def g(U, V_): t = np.clip(V_, 0, 1); return U, -16 + 24 * t + .004 * U ** 2, -34 + 42 * np.sin(t * 1.57) - 11 * np.clip((np.abs(U) - 26) / 30, 0, 1) ** 1.4 + 1.5 * np.sin(U * .2)
    folha_r('mmini', g, np.linspace(-80, 80, 170), np.linspace(0, 1, 110), m, 2., .11, 3, pai=v); [cabeca_p(k, CAB[k][0], CAB[k][1], CAB[k][2], pai=v, m=m) for k in CAB]
    pinhal((-30, -6, 10, 34), 34, 3, (6, 11), -.6); pinhal((10, 34, 10, 34), 34, 4, (6, 11), -.6); pinhal((-30, 34, 38, 50), 46, 5, (4.5, 7), -3.); pinhal((-9, -5, 3.6, 7), 4, 6, (4, 6)); pinhal((6, 10, 3.4, 7), 4, 7, (4, 6)); tufos((-7, 7, 2.2, 9), 260, 5, (.2, .5)); tufos((-6, 6, -3.0, -1.0), 90, 6, (.12, .3)); seixos((-6, 6, -1., 2.6), 420); r = rg(4); pedras('pedra_g', np.array([(-3.2, 2.9, 0), (3.6, 3.1, 0), (2.6, -1.4, 0), (4.6, 2.4, 0)]), np.array([.8, 1.0, .28, .5]), 4, 2, pal=['#C9C0B6', '#DDD5CB', '#AFA6A0'])
def D2(): monte(40, fenda=False)
def D3(): monte(40, fenda=False)
def D4(): monte(40)
def D5(): porta_r(*Q_('D5'))
def lanterna(c, y, mira=lambda q: (0, 6., .9), x=.25):
    """moving torch in the ranger's hand"""
    q0, q1 = Q_(c); L = bpy.data.lights.new('lant', 'SPOT'); L.energy = 900; L.color = lin('#FFF0CC'); L.spot_size = math.radians(52); L.spot_blend = .7; L.shadow_soft_size = .04; o = bpy.data.objects.new('lant', L); liga(o); o.rotation_mode = 'QUATERNION'
    for q in range(q0 - 2, q1 + 3): p = Vector((x, y(q) + .45, 1.05)); o.location = p; o.rotation_quaternion = (Vector(mira(q))).to_track_quat('-Z', 'Y'); o.keyframe_insert('location', frame=q); o.keyframe_insert('rotation_quaternion', frame=q)
    reta(o)
def E1(): porta_r(*Q_('E1'), lados=False, forca=.35); lanterna('E1', plano.anda_E, lambda q: (.5 * math.sin(q * .07), 6., .35 + .5 * math.sin(q * .05))); q0, q1 = Q_('E1'); o = luz((.4, 0, 2.6), 26, '#8E9CFF', .5); chaves(o, 'location', [(q, (.6, plano.anda_E(q) - 1.4, 2.4)) for q in range(q0 - 2, q1 + 3)])
def E2(): porta_r(*Q_('E2'), lados=False, forca=.35); lanterna('E2', lambda q: 17.0, lambda q: (.35 * math.sin(q * .09), 3., .15), .5); luz((-.7, 16.2, 2.0), 34, '#A8B4FF', .5); luz((.8, 15.6, 1.8), 40, '#FFE0B0', .4)
def F1(): porta_r(*Q_('F1'), lados=True, forca=.8); luz((.6, 7.2, 2.2), 22, '#8E9CFF', .5); luz((0, -1.2, 2.6), 120, '#FFF2D8', .8)
def G1():
    q0, q1 = Q_('G1'); porta_r(q0, q1, laje_=False); m = granito('granito_g', ('#A79C98', '#CDC3BA', '#EEE6DC'), 3., racha=.1); pedras('pedra_g', np.array([(0, -3., -.10), (.12, -2.8, -.05), (-.2, -3.1, -.1)]), np.array([.52, .40, .36]), 4, 2, pal=['#C9C0B6', '#DDD5CB', '#AFA6A0'], ach=(1.0, 1.15)); v = vazio('gang', (0, -3., .68)); w = mtex('prancha', 'dormente', (1, 1), alt='dormente_alt', fb=.6, rug=.85, tinta='#D8A878', cor_mul=1.5); [caixa('prancha', (3.2, .30, .09), (0, y, 0), w, eixo=0, bis=.012, pai=v) for y in (-.32, 0, .32)]; [caixa('trav', (.12, .98, .07), (x, 0, -.07), w, eixo=1, bis=.01, pai=v) for x in (-1.3, 0, 1.3)]; l = laje((-.98, 0, .05), d=.92); l.parent = v; chaves(v, 'rotation_euler', [(q, (0, -plano.gangorra(q), 0)) for q in range(q0 - 2, q1 + 3)])
def G2(): cofre_t(*Q_('G2'), plano.lid, plano.tit, plano.teca, plano.sobe)
def G3(): porta_r(*Q_('G3')); luz((0, -1.6, 2.4), 60, '#FFF2D8', .8)
def H1():
    monte(40); q0, q1 = Q_('H1'); o = bpy.data.objects['sol']; o.rotation_mode = 'QUATERNION'   # days race over the stone
    for q in range(q0 - 2, q1 + 3):
        u = min(max((q - 1186) / 52., 0), 1); a = 2 * math.pi * 5 * u; d = Vector((.72 * math.cos(a) + .5 * math.sin(a) * .4, .62, -.62 + .25 * math.sin(a) ** 2)); o.rotation_quaternion = d.normalized().to_track_quat('-Z', 'Y'); o.keyframe_insert('rotation_quaternion', frame=q)
    reta(o)
def H2():
    monte(150); q0, q1 = Q_('H2'); r = rg(4); pinheiros(np.array([plano.L_(-.02, .0, .53), plano.L_(.12, .06, .52), plano.W_(.0, .05, .53), plano.W_(-.14, .1, .50), plano.R_(.05, .1, .46), plano.nc('jefferson', (.06, .02, .52)), plano.nc('jefferson', (-.12, .1, .50))]), np.array([5.2, 3.6, 4.4, 3.4, 4.8, 3.8, 5.]), 3, ('#3E9A6A', '#5EC07A', '#2E7A5E'))
    b = mat('fut_b', '#F4F2FF', rug=.25, esp=.7); c = mat('fut_c', '#46D0E8', emi=2.2); z = -14.; caixa('plat', (6.6, 4.2, .22), (0, -55.6, z - .11), b, bis=.08); caixa('platl', (6.7, 4.3, .06), (0, -55.6, z - .20), c, bis=.02); [tubo('corr', [(-3.2, -53.6, z + h), (3.2, -53.6, z + h)], .035, m_, 12) for h, m_ in ((.95, c), (.5, b))]; [cil('po', .035, .98, (x, -53.6, z + .48), b, n=12) for x in np.linspace(-3.2, 3.2, 7)]
    p = vazio('planeta', (240, 900, 420)); esfera('pl', 74, (0, 0, 0), mat('planeta', '#F2A0C8', rug=.9, emi=.35), p, 60); JO.anel(118, 7, (0, 0, 0), mat('anelp', '#FFE0A0', emi=.6), (1.2, .35, 0), p, 90)
def I1(): sotao_f(*Q_('I1'))
def I2():
    monte(100); w = mtex('and_', 'dormente', (1, 1), alt='dormente_alt', fb=.6, rug=.85, tinta='#D8A878', cor_mul=1.5); p = Vector(plano.L_(-.185, -.66, -.235)); v = vazio('and', p); v.rotation_euler = (0, 0, -.30); [caixa('tab', (6.4, .42, .10), (0, y, -.05), w, eixo=0, bis=.015, pai=v) for y in (-.45, 0, .45)]; [tubo('cab', [(x, y, -.05), (x * 1.0, y * .3, 9.), (x, 0, 16)], .04, mat('cabo_a', '#6A5A4A', rug=.9), 8, v) for x in (-2.9, 2.9) for y in (-.6, .6)]; JO.rolo_corda(tuple(p + Vector((2.0, -.6, .02))), .34); JO.lampiao(tuple(p + Vector((-1.9, -.3, .0))), s=2.0)
def I3(): porta_r(*Q_('I3'), tampa=lambda q: q < plano.BUM + 3, laje_=False)
def J1(): porta_r(*Q_('J1'), giro=110, laje_=False); pedras('pedra_j', np.array([(-.1, -1.9, 0), (.18, -1.75, 0), (-.3, -1.8, 0), (.05, -2.05, 0), (1.5, -1.6, 0), (-1.7, -2.4, 0)]), np.array([.24, .20, .17, .14, .30, .34]), 8, 2, pal=['#C9C0B6', '#DDD5CB', '#AFA6A0']); JO.lampiao((.75, -2.1, .02), s=1.4)
def J2():
    q0, q1 = Q_('J2'); porta_r(q0, q1, laje_=False); luz((0, -1.4, 2.6), 110, '#FFF2D8', .8); caixa('furo_l', (1.04, .86, .03), (0, .95, .06), mat('poco', '#15101A', rug=1., esp=0.), bis=0); [caixa('bordaj', d, p, mat('laton', '#C8963E', rug=.35, met=.6, esp=.7), bis=.012) for d, p in (((1.2, .08, .07), (0, .50, .07)), ((1.2, .08, .07), (0, 1.40, .07)), ((.08, .95, .07), (-.56, .95, .07)), ((.08, .95, .07), (.56, .95, .07)))]
    v = vazio('cx'); t = TIT(); caixa('cxt', (.78, .60, .56), (0, 0, .28), t, bis=.03, pai=v); caixa('cxl', (.84, .66, .07), (0, 0, .58), t, bis=.02, pai=v); [cil('reb', .022, .03, (x, -.33, .58), mat('reb', '#E6EEF8', rug=.3, met=.5), (math.pi / 2, 0, 0), 12, pai=v) for x in np.linspace(-.34, .34, 6)]; [caixa('alca', (.05, .16, .05), (s * .43, 0, .45), mat('laton', '#C8963E', rug=.35, met=.6, esp=.7), bis=.01, pai=v) for s in (-1, 1)]; tampa_ = vazio('esc'); chaves(v, 'location', [(q, (0, .95, plano.desce_J(q))) for q in range(q0 - 2, q1 + 3)])
