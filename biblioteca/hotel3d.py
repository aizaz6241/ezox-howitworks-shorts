# hotel3d.py : 1960s luxury hotel (corridor with a secret 25-ton door behind flower wallpaper, room, lobby, big hall, men's room, night dock, white front) and the bunker behind it (tunnel, endless bunk beds, hospital + cafeteria with painted windows), office with a dome outside, hill cut open
from elevador3d import *
from aviao3d import _liso
import interior as INT, industria as IN, paris as PA
from hotel_medidas import *
Q_ = lambda c: plano.CLIPES[c]['q']
ROSA_P = lambda: _liso('h_rosa', '#EE94A2', '#F6A9B2', .75); BRA = lambda: _liso('h_branco', '#F0E9E2', '#FCF8F2', .55); MENTA = lambda: _liso('h_menta', '#7CC9B6', '#92DAC6', .7); AMARP = lambda: _liso('h_amar', '#F2C860', '#F8D67C', .75); AZP = lambda: _liso('h_azul', '#6FA6D8', '#84B8E6', .75)
VDE = lambda: mat('h_verde', '#1F7A56', rug=.42, esp=.5); VDE2 = lambda: mat('h_verde2', '#17604A', rug=.45, esp=.5); LAMP = lambda e=3.: mat('h_lamp%g' % e, '#FFF0CC', emi=e)
BET = lambda: betao(); BET2 = lambda: betao('h_betao2', '#7C8A8E', '#98A6A8'); PELUCIA = lambda c='#C8323E': mat('h_pel' + c, c, rug=.95)
XAD = lambda e=.42, t='#FFFFFF': mtex_('h_xad%g%s' % (e, t), 'marmore_x', (e, e), rug=.24, esp=.6, tinta=t, cor_mul=1.1)
def betao(nome='h_betao', a='#8E979C', b='#B2BABC'):
    """cast concrete: stains, board marks"""
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); v = s.tc.outputs['Object']; X = s.sep(v); n = s.ru(v, 1.1, 5, .6); f = s.ru(v, 7., 4, .7); u = s.ma('FRACT', s.ma('MULTIPLY', X[2], 2.2)); c = s.mi(s.fx(n, .3, .7), a, b); c = s.mi(s.fx(f, .55, .75, 0, .35), c, '#6A7478'); c = s.mi(s.fx(u, .04, .0, 0, .5), c, '#5E686E'); s.relevo(f, .3, .02); return s.fim(c, .85, .2)
def aco_v(nome='h_aco', a='#6E8088', b='#94A6AC'):
    """painted vault steel: brush marks, scratches, a little rust"""
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); v = s.tc.outputs['Object']; n = s.ru(v, 1.6, 5, .6); r = s.ru(v, (2., 2., 14.), 4, .7); f = s.ru(v, 3.1, 5, .72); c = s.mi(s.fx(n, .3, .7), a, b); c = s.mi(s.fx(r, .58, .74, 0, .5), c, '#C4D0D2'); c = s.mi(s.fx(f, .62, .74, 0, .7), c, '#A8643C'); s.relevo(f, .25, .02); s.b.inputs['Metallic'].default_value = .25; return s.fim(c, .42, .6)
def azulejo(nome='h_azul_t', a='#F4F1EA', b='#E2E8E6', junta='#A8B4B4', esc=5.):
    """glazed tiles"""
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); X = s.sep(s.tc.outputs['Object']); L_ = [s.ma('FRACT', s.ma('ADD', s.ma('MULTIPLY', x, esc), 50.02)) for x in X[:3]]; m = None
    for l in L_: k = s.ma('LESS_THAN', s.ma('ABSOLUTE', s.ma('SUBTRACT', l, .5)), .47); m = k if m is None else s.ma('MULTIPLY', m, k)
    n = s.ru(s.tc.outputs['Object'], .7, 3, .5); c = s.mi(s.fx(n, .35, .65), a, b); c = s.mi(m, junta, c); s.relevo(m, .3, .01); return s.fim(c, .16, .7)
def papel_m(nome='floral', e=1.45): return mtex_('h_' + nome, nome, (1 / e, 1 / e), rug=.85, esp=.15, cor_mul=1.12)
def papel(x0, x1, z0, z1, y=0., pai=None, dx=0., nome='floral', esp=.03):
    """flower wallpaper on a wall that faces -y; the pattern runs on across neighbouring pieces. dx = origin of the parent"""
    V = [(x0 - dx, y, z0), (x1 - dx, y, z0), (x1 - dx, y, z1), (x0 - dx, y, z1)]; return malha('papel', V, [(0, 1, 2, 3)], papel_m(nome), [(x0, z0), (x1, z0), (x1, z1), (x0, z1)], pai=pai)
def cor_lado(s, y0, y1, m, h=CH):
    """one long side wall of the corridor (s = -1 left, 1 right): wainscot, cornice"""
    L_ = y1 - y0; ym = (y0 + y1) / 2; b = BRA(); caixa('pl', (.2, L_, h), (s * (CX + .1), ym, h / 2), m, bis=0, eixo=1); caixa('lam', (.05, L_, 1.0), (s * (CX - .025), ym, .5), b, bis=0, eixo=1); caixa('fri', (.09, L_, .07), (s * (CX - .045), ym, 1.02), b, bis=.02, eixo=1); caixa('rod', (.08, L_, .18), (s * (CX - .04), ym, .09), b, bis=.02, eixo=1)
    for a, c_ in ((h - .10, .20), (h - .22, .10)): caixa('san', (c_, L_, .12), (s * (CX - c_ / 2), ym, a), b, bis=.03, eixo=1)
    n = max(1, int(L_ / 1.0)); [almof('alp', (.03, L_ / n * .72, .58), (s * (CX - .055), y0 + (i + .5) * L_ / n, .53), b, .012) for i in range(n)]
def porta_h(s, y, pai=None):
    """green hotel door in a white frame on a side wall"""
    b = BRA(); X = s * (CX - .03); v = vazio('ph', (0, 0, 0), pai); [caixa('u', (.12, .13, 2.34), (X, y + k * .53, 1.17), b, pai=v, bis=.02, eixo=2) for k in (-1, 1)]; caixa('v', (.14, 1.30, .16), (X, y, 2.40), b, pai=v, bis=.03); caixa('f', (.10, .94, 2.30), (X, y, 1.15), VDE(), pai=v, bis=.01, eixo=2)
    for z, h in ((.62, .80), (1.62, .92)): almof('al', (.03, .64, h), (X - s * .055, y, z), VDE2(), .012, pai=v)
    esfera('mac', .045, (X - s * .13, y - .36, 1.05), LATE(), v, 18); almof('num', (.02, .24, .13), (X - s * .062, y, 2.13), LATE(), .01, pai=v); return v
def aplique(s, y, w=14):
    X = s * (CX - .10); cil('apb', .05, .05, (X + s * .05, y, 1.92), LATE(), (0, PI / 2, 0), 18); tubo('apt', [(X + s * .05, y, 1.92), (X - s * .04, y, 1.90), (X - s * .05, y, 1.99)], .014, LATE(), 8); cil('apc', .10, .17, (X - s * .05, y, 2.09), mat('h_cup', '#FFE3A6', emi=1.5), n=24, r2=.06, tampa=False); w and luz((X - s * .22, y, 2.12), w, '#FFD79A', .2)
def planta(p, s=1., seed=1, cor='#3E9A4C', vs='#F4F0E8', n=15, pai=None):
    """big potted palm; you can hide behind it"""
    v = vazio('planta', p, pai); v.scale = (s,) * 3; torno('vs', [(.001, 0), (.20, 0), (.27, .36), (.31, .40), (.31, .46), (.25, .46), (.22, .40), (.001, .40)], (0, 0, 0), mat('h_vs' + vs, vs, rug=.3, esp=.6), n=36, pai=v); torno('vf', [(.262, .27), (.278, .27), (.284, .33), (.268, .33)], (0, 0, 0), LATE(), n=36, pai=v); cil('ter', .23, .04, (0, 0, .41), mat('h_ter', '#5A3E2C', rug=1.), n=24, pai=v); r = rg(seed); m = mat('h_folha' + cor, cor, rug=.55, esp=.35); m2 = mat('h_folha2' + cor, '#5CB85C', rug=.55, esp=.35)
    for i in range(n):
        a = i * 2.4 + r.uniform(-.2, .2); L_ = r.uniform(.62, 1.05); al = r.uniform(.55, 1.15); T_ = np.linspace(0, 1, 11); C = [np.array([math.cos(a) * L_ * t ** 1.2 * .95, math.sin(a) * L_ * t ** 1.2 * .95, .42 + al * 1.35 * t - 1.15 * al * t ** 2.6]) for t in T_]; lat = np.array([-math.sin(a), math.cos(a), 0]); W = .17 * np.sin(np.pi * np.clip(T_ * .92 + .05, 0, 1)) ** .8 + .006; V = []; [V.extend([tuple(c - lat * w), tuple(c + np.array([0, 0, .035 * w / .17])), tuple(c + lat * w)]) for c, w in zip(C, W)]; F_ = [(k * 3 + j, k * 3 + j + 1, k * 3 + j + 4, k * 3 + j + 3) for k in range(10) for j in (0, 1)]; malha('fl', V, F_, m if i % 3 else m2, liso=True, pai=v)
    return v
# ---------------------------------------------------------------- the secret door
def porta_sec(q0, q1, abre=lambda q: 0., nome='floral'):
    """25-ton door: wallpaper and skirting in front, thick steel behind, bolts on the edge, wheel and bars on the back. abre(q) = angle in radians (hinge on the left, opens towards the lens)"""
    v = vazio('sec', (PX0, 0, 0)); a = aco_v(); g = .012; papel(PX0 + g, PX0 + PL - g, .02, PH - g, 0., v, PX0, nome); caixa('rodl', (PL - 2 * g, .035, .17), (PL / 2, -.018, .105), BRA(), pai=v, bis=.012, eixo=0)
    f0, f1, t = .015, PE, .13; P = [(g, f0, .02), (PL - g, f0, .02), (PL - g, f0, PH - g), (g, f0, PH - g)]; B_ = [(g + .02, f1, .02), (PL - t, f1, .02), (PL - t, f1, PH - t), (g + .02, f1, PH - t)]; malha('laje', P + B_, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], a, pai=v)
    n = lambda y: PL - g - t * (y - f0) / (f1 - f0); caixa('fx', (.012, .10, PH - .06), (n(.10) + .006, .095, PH / 2), listrado('h_perigo', 4.), (0, 0, .20), 0, v); caixa('bor', (.03, .035, PH - .10), (n(.20) + .004, .20, PH / 2), PRE(), (0, 0, .20), .01, v)
    for z in (.42, 1.02, 1.62, 2.22): cil('pino', .062, .20, (n(.46) + .05, .46, z), mat('h_cromo', '#A8B6C6', rug=.3, met=.35, esp=.7), (0, PI / 2, 0), 26, pai=v, bis=.012); torno('flan', [(.062, 0), (.095, 0), (.095, .02), (.062, .02)], (n(.46) - .005, .46, z), PRE(), (0, PI / 2, 0), 26, pai=v)
    m2 = aco_v('h_aco2', '#54666E', '#768890'); 
    for x0, x1, z0, z1 in ((.12, PL - .30, .22, .34), (.12, PL - .30, PH - .50, PH - .38), (.12, .24, .22, PH - .38), (PL - .42, PL - .30, .22, PH - .38)): caixa('nerv', (x1 - x0, .07, z1 - z0), ((x0 + x1) / 2, f1 + .03, (z0 + z1) / 2), m2, pai=v, bis=.015)
    w = vazio('vol', (PL * .52, f1 + .16, 1.28), v); torno('aro', [(.30, -.022), (.345, -.022), (.345, .022), (.30, .022), (.30, -.022)], (0, 0, 0), VERE(), (PI / 2, 0, 0), 44, pai=w); [caixa('r', (.62, .03, .04), (0, 0, 0), VERE(), (0, k * PI / 3, 0), .01, w) for k in range(3)]; cil('cb', .08, .16, (0, -.03, 0), LATE(), (PI / 2, 0, 0), 24, pai=w); [caixa('tir', (.90, .06, .08), (PL * .52 + .62, f1 + .07, z), INOX(), pai=v, bis=.015) for z in (.42, 1.02, 1.62, 2.22)]
    [cil('dob', .085, .40, (-.01, -.0 + .10, z), INOX2(), n=24, pai=v, bis=.012) for z in (.45, 1.30, 2.15)]
    tomba(v, lambda q: ((PX0, 0, 0), (0, 0, -abre(q))), q0, q1); return v
def beco(q0, q1, abre=lambda q: 0., nome='floral', fundo=True, luz_t=1.):
    """end wall of the corridor with the secret door in it, steel frame and the tunnel behind"""
    x1 = PX0 + PL; [papel(a, b, c, d, 0., None, 0., nome) for a, b, c, d in ((-CX, PX0, 0, CH), (x1, CX, 0, CH), (PX0, x1, PH, CH))]; b = BRA(); [caixa('rd', (w, .035, .17), (x, -.018, .105), b, bis=.012, eixo=0) for x, w in (((-CX + PX0) / 2, PX0 + CX), ((x1 + CX) / 2, CX - x1))]
    a = aco_v('h_aco3', '#5E7078', '#7E9096'); [caixa('jam', (.40, .95, PH + .4), (x, .50, PH / 2 + .1), a, bis=.01) for x in (PX0 - .20, x1 + .20)]; caixa('ver', (PL + .8, .95, .5), (0, .50, PH + .25), a, bis=.01); caixa('sol', (PL + .8, .95, .06), (0, .50, -.03), listrado('h_perigo', 4.), bis=0); caixa('paredao', (12, .1, 4), (0, .98 + .06, 2 + PH + .4), PRE(), bis=0)
    for z in (CH - .10, CH - .22): c_ = .20 if z > CH - .15 else .10; caixa('san', (2 * CX, c_, .12), (0, -c_ / 2, z), b, bis=.03, eixo=0)
    if fundo: tunel(1.0, 30., luz_t)
    return porta_sec(q0, q1, abre, nome)
def tunel(y0=1., comp=30., k=1., larg=2.9, h=2.75):
    """concrete tunnel with pipes, cables and round lamps"""
    c, d = BET(), BET2(); ym = y0 + comp / 2; [caixa('tl', (.3, comp, h), (s * (larg / 2 + .15), ym, h / 2), c, bis=0) for s in (-1, 1)]; caixa('tf', (larg + .6, comp, .1), (0, ym, -.05), d, bis=0); caixa('tt', (larg + .6, comp, .2), (0, ym, h + .1), c, bis=0); caixa('te', (larg + .6, .3, h), (0, y0 + comp, h / 2), c, bis=0); caixa('fam', (.12, comp, .012), (-larg / 2 + .35, ym, .006), AMAE(), bis=0); caixa('fam', (.12, comp, .012), (larg / 2 - .35, ym, .006), AMAE(), bis=0)
    for x, z, r, m in ((-larg / 2 + .16, 2.45, .09, VERE()), (-larg / 2 + .14, 2.22, .055, INOX()), (larg / 2 - .16, 2.42, .11, mat('h_cano', '#3E9A86', rug=.5, esp=.5))): cil('cano', r, comp, (x, ym, z), m, (PI / 2, 0, 0), 18); [torno('abr', [(r, -.04), (r + .03, -.04), (r + .03, .04), (r, .04)], (x, y, z), INOX2(), (PI / 2, 0, 0), 18) for y in np.arange(y0 + 1.2, y0 + comp, 2.6)]
    for i, y in enumerate(np.arange(y0 + 1.6, y0 + comp, 3.2)): cil('lt', .17, .06, (0, y, h - .04), LAMP(4.), n=26); torno('lta', [(.17, -.05), (.21, -.05), (.21, .05), (.17, .05)], (0, y, h - .04), PRE(), n=26); i < 6 and k and luz((0, y, h - .5), 46 * k, '#FFE2B0', .3)
def corredor(q0, q1, abre=lambda q: 0., y0=-17., beco_=True, vasos=(), luzes=1., nome='floral', portas=(-3.6, -7.2, -10.8, -14.4), fundo=True, luz_t=1., cor=None, teto=True):
    """hotel corridor that ends at the flower wall"""
    mundo('ceu4_por', amb='#E8C8D8', forca=.50, chao='#C89A8A'); L_ = -y0; b = BRA(); caixa('ch', (2 * CX, L_, .1), (0, y0 / 2, -.05), XAD(.50), bis=0, eixo=1); almof('pas', (1.55, L_ - .5, .025), (0, y0 / 2 - .55, .010), PELUCIA('#B8283A'), .008); [caixa('pf', (.07, L_ - .5, .006), (s * .66, y0 / 2 - .55, .024), mat('h_ouro', '#F2C04A', rug=.7), bis=0) for s in (-1, 1)]
    if teto: caixa('te', (2 * CX + .4, L_, .1), (0, y0 / 2, CH + .05), _liso('h_teto', '#F2E6DA', '#FBF2E8', .9), bis=0)
    m = cor or ROSA_P(); [cor_lado(s, y0, 0., m) for s in (-1, 1)]; [porta_h(s, y) for y in portas for s in (-1, 1)]; [aplique(s, y + 1.8, 0 if y < -8 else 12 * luzes) for y in portas for s in (-1, 1)]
    for y in np.arange(-1.9, y0, -3.6): cil('pl', .26, .07, (0, y, CH - .03), LAMP(2.2), n=34); torno('pla', [(.26, -.05), (.31, -.03), (.31, .04), (.26, .04)], (0, y, CH - .03), LATE(), n=34); y > -13 and luz((0, y, CH - .80), 50 * luzes, '#FFEBD2', .4)
    [planta(p, s, i + 1) for i, (p, s) in enumerate(vasos)]
    if beco_: return beco(q0, q1, abre, nome, fundo, luz_t)
    caixa('fim', (2 * CX, .2, CH), (0, .1, CH / 2), m, bis=0)
# ---------------------------------------------------------------- television
def chuvisco(q0, q1, nome='h_chuv'):
    """TV static, new noise in every frame"""
    s = No(nome); n = s.ru(s.tc.outputs['Object'], (30., 1., 34.), 2, .8); mp = s.mp; i = mp.inputs['Location']; r = rg(4)
    for q in range(q0 - 2, q1 + 3): i.default_value = tuple(r.uniform(0, 60, 3)); i.keyframe_insert('default_value', frame=q)
    reta(s.m.node_tree, 'CONSTANT'); c = s.mi(s.fx(n, .44, .56), '#26304A', '#F4F8FF'); s.l.new(c, s.b.inputs['Emission Color']); s.b.inputs['Emission Strength'].default_value = .85; return s.fim(c, .15, .6)
def tv_v(p, rot=0., s=1., q0=0, q1=1, tela=None, pes=True, pai=None):
    """1960s television: walnut box, round screen, knobs, antenna, thin legs. Front = -y. tela = material of the screen (None = static)"""
    v = vazio('tv', p, pai); v.rotation_euler = (0, 0, rot); v.scale = (s,) * 3; h0 = .34 if pes else 0.; almof('cx', (1.02, .50, .74), (0, 0, h0 + .37), NOG(), .05, pai=v); almof('fr', (.94, .05, .66), (0, -.245, h0 + .37), _liso('el_creme', '#D8BE92', '#E6CFA6', .6), .03, pai=v); almof('mo', (.68, .05, .56), (-.10, -.262, h0 + .37), PRE(), .06, pai=v); o = almof('te', (.60, .06, .48), (-.10, -.275, h0 + .37), tela or chuvisco(q0, q1), .10, pai=v)
    for z, r in ((.54, .055), (.38, .055)): cil('bt', r, .05, (.355, -.285, h0 + z), LATE(), (PI / 2, 0, 0), 24, pai=v, bis=.008); caixa('ri', (.012, .06, r * 1.7), (.355, -.29, h0 + z), PRE(), pai=v, bis=0)
    [caixa('gr', (.12, .02, .012), (.355, -.275, h0 + .12 + k * .03), PRE(), pai=v, bis=0) for k in range(5)]; cil('ab', .07, .06, (0, .02, h0 + .76), PRE(), n=22, r2=.045, pai=v); [tubo('an', [(0, .02, h0 + .78), (k * .30, .02, h0 + 1.22)], .010, INOX(), 8, v) for k in (-1, 1)]; [esfera('ap', .022, (k * .30, .02, h0 + 1.22), INOX(), v, 12) for k in (-1, 1)]
    if pes: [tubo('pe', [(a * .36, b * .16, h0 + .02), (a * .46, b * .20, 0)], .022, NOG2(), 10, v) for a in (-1, 1) for b in (-1, 1)]
    return v
# ---------------------------------------------------------------- guest room
def quarto(q0, q1, tela=None, tv=(1.0, 1.55, 0), tvrot=-.32):
    """guest room: pale flower wallpaper, bed, lamp, window with curtains, television"""
    mundo('ceu4_por', amb='#D8D0F0', forca=.55, chao='#D8A898'); x0, x1, y1, h = -2.6, 2.7, 2.8, 3.0; b = BRA(); caixa('ch', (x1 - x0, 9, .1), (.05, -1.7, -.05), mtex_('h_parq', 'parquet', (.5, .5), rug=.4, esp=.4, tinta='#FFE0C0', cor_mul=1.25), bis=0); papel(x0, x1, .9, h, y1, None, 0., 'floral2'); [malha('pll', [(x, -6, .9), (x, y1, .9), (x, y1, h), (x, -6, h)], [(0, 1, 2, 3)], papel_m('floral2'), [(-6, .9), (y1, .9), (y1, h), (-6, h)]) for x in (x0, x1)]
    caixa('lm', (x1 - x0, .06, .9), (.05, y1 - .02, .45), b, bis=0); [caixa('lml', (.06, 9, .9), (x, -1.7, .45), b, bis=0) for x in (x0 + .02, x1 - .02)]; caixa('lf', (x1 - x0, .10, .07), (.05, y1 - .05, .92), b, bis=.02, eixo=0); [almof('la', (.72, .03, .50), (x0 + .5 + i * .86, y1 - .06, .48), b, .012) for i in range(6)]; caixa('sn', (x1 - x0, .20, .14), (.05, y1 - .10, h - .07), b, bis=.04, eixo=0); caixa('tt', (x1 - x0, 9, .1), (.05, -1.7, h + .05), _liso('h_teto', '#F2E6DA', '#FBF2E8', .9), bis=0)
    cortina_h((-.15, y1 - .10, 0), 1.25, 2.45); almof('tp', (3.4, 2.6, .03), (.1, .2, .012), PELUCIA('#3E8AA8'), .01); tv_v(tv, tvrot, 1.0, q0, q1, tela); o = INT.cama((-1.75, 1.35, 0), 0, '#E87A94'); caixa('cr', (.46, .40, .56), (-.86, 2.45, .28), NOG(), bis=.02); [cil('cp', .02, .03, (-.86, 2.24, z), LATE(), (PI / 2, 0, 0), 12) for z in (.18, .42)]; abj((-.86, 2.45, .56)); planta((2.25, 2.35, 0), .8, 4); luz((.2, -1.6, 2.5), 85, '#FFF0DC', .7); luz((1.6, .4, 2.3), 30, '#C8DCFF', .4)
def abj(p, cor='#FFD08A', w=18): ab = vazio('ab0', (0, 0, 0)); import elevador3d as EV; EV._abajur(p, ab, .34, cor, w)
def cortina_h(p, w, h, cor='#1F7A56', ceu_='#7A6AC8'):
    """window with drapes, dusk behind it"""
    v = vazio('cort', p); b = BRA(); caixa('vd', (w, .02, h - 1.0), (0, .06, .9 + (h - 1.) / 2 + .1), mat('h_jan' + ceu_, ceu_, emi=.7, cor_emi='#C890D8' if ceu_ in ('#7A6AC8', '#5A4AA0') else ceu_, rug=.2), pai=v, bis=0); [caixa('tr', (.05, .05, h - 1.), (x, .03, 1.0 + (h - 1.) / 2), b, pai=v, bis=0) for x in (-w / 2, 0, w / 2)]; [caixa('tr', (w, .05, .05), (0, .03, z), b, pai=v, bis=0) for z in (1.0, 1.0 + (h - 1) / 2, h)]; m = mat('h_cort' + cor, cor, rug=.9)
    for s in (-1, 1): n = 40; X = np.linspace(0, .46, n); Z = np.linspace(.12, h + .14, 12); V = [(s * (w / 2 + .20 - x * (1 - .45 * math.exp(-((z - 1.15) / .45) ** 2))), -.06 - .045 * math.sin(x * 82), z) for z in Z for x in X]; I = np.arange(n * 12).reshape(12, n); malha('co', V, np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4), m, liso=True, pai=v); torno('lac', [(.13, -.03), (.16, -.03), (.16, .03), (.13, .03)], (s * (w / 2 + .06), -.06, 1.15), LATE(), n=20, pai=v)
    cil('var', .025, w + .7, (0, -.06, h + .16), LATE(), (0, PI / 2, 0), 14, pai=v); return v
# ---------------------------------------------------------------- lobby
def lustre(p, s=1., w=120):
    v = vazio('lus', p); v.scale = (s,) * 3; l = LATE(); tubo('h', [(0, 0, 0), (0, 0, 1.4)], .02, l, 8, v); esfera('b', .11, (0, 0, 0), l, v, 18)
    for R_, z, n in ((.75, .02, 10), (.42, .42, 6)):
        torno('ar', [(R_ - .02, -.018), (R_ + .02, -.018), (R_ + .02, .018), (R_ - .02, .018), (R_ - .02, -.018)], (0, 0, z), l, n=40, pai=v)
        for i in range(n): a = i * 2 * PI / n; x, y = R_ * math.cos(a), R_ * math.sin(a); cil('ve', .028, .16, (x, y, z + .10), BRA(), n=10, pai=v); esfera('lz', (.035, .035, .055), (x, y, z + .22), LAMP(5.), v, 10); esfera('cr', (.028, .028, .05), (x, y, z - .08), mat('h_cris', '#D8F0FF', rug=.05, esp=1., emi=.3), v, 8)
    w and luz((p[0], p[1], p[2] - .4), w, '#FFE8C4', .6); return v
def coluna_h(p, h=4.4, r=.24, pai=None): b = BRA(); torno('col', [(r * 1.5, 0), (r * 1.5, .14), (r * 1.2, .20), (r * 1.3, .28), (r, .36), (r * .9, h - .5), (r * 1.15, h - .42), (r * 1.05, h - .34), (r * 1.5, h - .16), (r * 1.6, h)], p, b, n=36, pai=pai)
def saguao_h(q0, q1, balcao=True, plantas=True):
    """hotel lobby: checker floor, mint walls, white columns, front desk with keys and a brass bell. Desk front at y = 1.6"""
    mundo('ceu4_dia', amb='#DCE8FA', forca=.62, chao='#C8B0A8'); b = BRA(); h = 4.4; caixa('ch', (20, 16, .1), (0, -2., -.05), XAD(.33), bis=0, eixo=0); caixa('pf', (20, .2, h), (0, 4.4, h / 2), MENTA(), bis=0); caixa('lm', (20, .06, 1.1), (0, 4.28, .55), b, bis=0); caixa('lf', (20, .12, .08), (0, 4.25, 1.14), b, bis=.02, eixo=0); [almof('la', (.95, .03, .66), (x, 4.24, .58), b, .012) for x in np.arange(-7.2, 7.3, 1.2)]; [caixa('sn', (20, c_, .16), (0, 4.3 - c_ / 2, h - .08 - i * .14), b, bis=.04, eixo=0) for i, c_ in enumerate((.36, .2))]; caixa('tt', (20, 16, .1), (0, -2, h + .05), _liso('h_teto', '#F2E6DA', '#FBF2E8', .9), bis=0)
    [coluna_h((x, 3.2, 0), h) for x in (-4.6, -2.55, 2.55, 4.6)]; [papel(x - .62, x + .62, 1.3, 3.8, 4.27, None, 0., 'floral') for x in (-3.6, 3.6)]; [INT.moldura((x, 4.24, 2.55), 1.24, 2.5, .10) for x in (-3.6, 3.6)]
    if balcao:
        caixa('bc', (3.6, .7, 1.05), (0, 1.95, .52), VDE(), bis=.02); [almof('bca', (.74, .04, .70), (-1.35 + i * .90, 1.59, .52), VDE2(), .015) for i in range(4)]; caixa('bt', (3.8, .9, .08), (0, 1.92, 1.09), mtex_('h_marb', 'marmore', (.6, .6), rug=.2, esp=.7), bis=.02, eixo=0); torno('camp', [(.001, .10), (.05, .095), (.085, .05), (.095, .015), (.11, .01), (.11, 0), (.001, 0)], (.75, 1.72, 1.13), LATE(), n=28); esfera('campb', .016, (.75, 1.72, 1.245), LATE(), None, 10)
        caixa('cv', (2.5, .28, 1.5), (0, 4.15, 2.1), NOG2(), bis=.02, eixo=0); IN.juntas('cvn', [((.24, .05, .22), (-1.08 + i * .27, 4.01, 1.52 + j * .27)) for i in range(9) for j in range(5)], PRE()); r = rg(2); IN.juntas('chv', [((.05, .02, .13), (-1.08 + i * .27, 3.975, 1.50 + j * .27)) for i in range(9) for j in range(5) if r.random() < .7], LATE())
    lustre((0, .6, 3.15), 1., 150); luz((-2.4, -2.6, 3.), 110, '#FFF2E0', .8); luz((2.6, -2.2, 2.6), 80, '#FFE8D8', .8)
    if plantas: planta((-2.05, 2.6, 0), 1.15, 3); planta((2.10, 2.6, 0), 1.15, 5)
# ---------------------------------------------------------------- big hall: breakfast room or ballroom
def mesa_r(p=(0, 0, 0), pai=None, cad=True):
    """round table with a white cloth, cups, gold chairs"""
    v = vazio('mesa', p, pai); b = mat('h_toalha', '#FBF7F2', rug=.9); n = 40; A = np.linspace(0, 2 * PI, n, endpoint=False); V = [(0, 0, .76)] + [(.62 * math.cos(a), .62 * math.sin(a), .76) for a in A] + [((.70 + .04 * math.sin(a * 9)) * math.cos(a), (.70 + .04 * math.sin(a * 9)) * math.sin(a), .24) for a in A]; malha('toa', V, [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + i, 1 + n + i, 1 + n + (i + 1) % n, 1 + (i + 1) % n) for i in range(n)], b, liso=True, pai=v); cil('pe', .07, .3, (0, 0, .14), LATE(), n=16, pai=v); torno('vs', [(.001, 0), (.05, 0), (.03, .10), (.045, .18), (.001, .18)], (0, 0, .76), mat('h_vs2', '#6FA6D8', rug=.3), n=18, pai=v); esfera('fl', .085, (0, 0, 1.02), mat('h_flor', '#F26A98', rug=.8), v, 12)
    for a in (.5, 2.1, 3.7, 5.3): torno('xi', [(.001, 0), (.08, 0), (.085, .008), (.04, .012), (.045, .06), (.001, .06)], (.42 * math.cos(a), .42 * math.sin(a), .765), BRA(), n=16, pai=v)
    if cad:
        for a in np.arange(4) * PI / 2 + .3: c = vazio('cad', (1.02 * math.cos(a), 1.02 * math.sin(a), 0), v); c.rotation_euler = (0, 0, a); almof('as', (.40, .40, .07), (0, 0, .46), PELUCIA('#C8323E'), .03, pai=c); almof('en', (.05, .38, .50), (.20, 0, .78), LATE(), .02, pai=c); [tubo('p', [(sx * .16, sy * .16, .44), (sx * .19, sy * .18, 0)], .016, LATE(), 6, c) for sx in (-1, 1) for sy in (-1, 1)]
    return v
def salao(q0, q1, tipo='cafe', mesas=(), larg=15., fundo=17., h=5.6):
    """huge hotel hall. tipo 'cafe' = yellow breakfast room, 'baile' = ballroom with parquet, chandeliers and garlands. Back wall y = fundo"""
    baile = tipo == 'baile'; b = BRA(); mundo('ceu4_dia' if not baile else 'ceu4_por', amb='#E8E4F4' if not baile else '#D8B8E0', forca=.62 if not baile else .46, chao='#D8B090'); caixa('ch', (larg, fundo + 8, .1), (0, (fundo - 8) / 2, -.05), XAD(.25) if not baile else mtex_('h_parq2', 'parquet', (.32, .32), rug=.22, esp=.6, tinta='#FFD8B0', cor_mul=1.3), bis=0, eixo=0); m = AMARP() if not baile else MENTA()
    for s in (-1, 1): caixa('pl', (.2, fundo + 8, h), (s * larg / 2, (fundo - 8) / 2, h / 2), m, bis=0); caixa('ll', (.08, fundo + 8, 1.0), (s * (larg / 2 - .12), (fundo - 8) / 2, .5), b, bis=0); [caixa('sl', (c_, fundo + 8, .2), (s * (larg / 2 - .1 - c_ / 2), (fundo - 8) / 2, h - .1 - i * .18), b, bis=.05) for i, c_ in enumerate((.4, .22))]
    caixa('pf', (larg, .2, h), (0, fundo, h / 2), m, bis=0); caixa('lf', (larg, .08, 1.0), (0, fundo - .12, .5), b, bis=0); [caixa('sf', (larg, c_, .2), (0, fundo - .1 - c_ / 2, h - .1 - i * .18), b, bis=.05) for i, c_ in enumerate((.4, .22))]; caixa('tt', (larg, fundo + 8, .1), (0, (fundo - 8) / 2, h + .05), _liso('h_teto', '#F2E6DA', '#FBF2E8', .9), bis=0)
    for x in (-5.2, -1.75, 1.75, 5.2): w = cortina_h((x, fundo - .22, 0), 1.7, 4.2, '#C8324A' if not baile else '#B8285A', '#BFE4FA' if not baile else '#5A4AA0')
    [coluna_h((s * (larg / 2 - .55), y, 0), h, .27) for s in (-1, 1) for y in (2., 7., 12.)]
    if mesas:
        base_ = mesa_r((0, 300, 0)); [clona(base_, (x, y, 0), rot=(0, 0, (x * 3 + y) % 1.5)) for x, y in mesas]
    [lustre((x, y, h - 1.55), 1.15, 170 if y < 9 else 0) for x, y in ((-2.7, 3.4), (2.7, 6.4), (-2.7, 10.))]; luz((0, -2.8, 3.4), 170, '#FFF2E2', 1.); luz((0, 12.5, 3.4), 240, '#FFE8CC', 1.5)
# ---------------------------------------------------------------- men's room
def mictorio(p=(0, 0, 0), pai=None):
    """wall urinal, front = -y"""
    v = vazio('mic', p, pai); b = mat('h_louca', '#FAFAF6', rug=.12, esp=.8); almof('c', (.40, .30, .74), (0, -.15, .88), b, .10, pai=v); almof('l', (.44, .36, .16), (0, -.18, .56), b, .07, pai=v); o = esfera('b', (.135, .05, .25), (0, -.292, .92), mat('h_sombra', '#B4C2CC', rug=.3), v, 24); esfera('b2', (.115, .05, .10), (0, -.305, .74), mat('h_sombra2', '#8A9CAC', rug=.3), v, 20); cil('t', .026, .34, (0, -.10, 1.42), INOX(), n=14, pai=v); esfera('v', .05, (0, -.10, 1.34), INOX(), v, 14); tubo('al', [(0, -.10, 1.34), (.13, -.14, 1.34)], .014, INOX(), 8, v); return v
def banheiro_h(n=55, passo=.78):
    """men's room with n urinals on each side, running away from the lens along +y"""
    mundo('ceu4_dia', amb='#E4F0F8', forca=.66, chao='#D8B8C0'); L_ = n * passo + 2.; h = 3.0; t = azulejo('h_az_v', '#5CC0AE', '#6ED0BC', '#E8F4F0', 5.); t2 = azulejo(); X = 1.95; b = BRA()
    for s in (-1, 1): caixa('p', (.2, L_, h), (s * (X + .1), L_ / 2 - 2., h / 2), t2, bis=0); caixa('p2', (.04, L_, 1.3), (s * (X - .02), L_ / 2 - 2., .65), t, bis=0); caixa('p3', (.07, L_, .06), (s * (X - .03), L_ / 2 - 2, 1.32), PRE(), bis=.01)
    caixa('ch', (2 * X, L_, .1), (0, L_ / 2 - 2, -.05), XAD(.62, '#FFE2E8'), bis=0, eixo=1); caixa('tt', (2 * X + .4, L_, .1), (0, L_ / 2 - 2, h + .05), b, bis=0); caixa('fd', (2 * X, .2, h), (0, L_ - 2., h / 2), t2, bis=0); r = mictorio((0, 300, 0)); d = almof('div', (.20, .04, .62), (0, 300, 1.05), mat('h_marm_d', '#F4C8D0', rug=.25, esp=.6), .02)
    for s in (-1, 1):
        for i in range(n): y = .2 + i * passo; clona(r, (s * (X - .02), y, 0), rot=(0, 0, -s * PI / 2)); g = d.copy(); g.location = (s * (X - .11), y + passo / 2, 1.05); liga(g)
    for i, y in enumerate(np.arange(.8, L_ - 2, 3.1)): caixa('lz', (.30, 1.5, .05), (0, y, h - .02), LAMP(3.2), bis=.01); i < 9 and luz((0, y, h - 1.0), 26, '#F4FAFF', .5)
    luz((.0, -1.2, 2.3), 50, '#FFF4E6', .6)
# ---------------------------------------------------------------- the bunker
def beliche(p=(0, 0, 0), pai=None, cor='#5E8A6A'):
    """steel bunk bed, two levels, length along x. Origin = floor, middle"""
    v = vazio('bel', p, pai); f = mat('h_ferro', '#4E5A66', rug=.45, met=.4, esp=.6); c = mat('h_cob' + cor, cor, rug=.95); c2 = mat('h_cobf' + cor, '#E8E2D2', rug=.95); l = mat('lencol', '#F4EEE6', rug=.95); tr = mat('fronha', '#FFFFFF', rug=.95)
    [caixa('pe', (.055, .055, 1.92), (x, y, .96), f, pai=v, bis=.01) for x in (-.98, .98) for y in (-.42, .42)]
    for z in (.46, 1.36): caixa('es', (1.96, .84, .07), (0, 0, z), f, pai=v, bis=.01); almof('co', (1.88, .80, .16), (0, 0, z + .11), l, .05, pai=v); almof('cb', (1.24, .84, .14), (-.30, 0, z + .135), c, .05, pai=v); caixa('cf', (.16, .845, .145), (.36, 0, z + .136), c2, pai=v, bis=.02); almof('tr', (.40, .58, .13), (.68, 0, z + .25), tr, .06, pai=v)
    [caixa('ba', (.05, .84, .05), (x, 0, z), f, pai=v, bis=.01) for x in (-.98, .98) for z in (.78, 1.68, 1.90)]; [tubo('es', [(.72, -.46, 0), (.72, -.46, 1.62)], .018, f, 8, v), tubo('es', [(.40, -.46, 0), (.40, -.46, 1.62)], .018, f, 8, v)]; [tubo('dg', [(.40, -.46, z), (.72, -.46, z)], .015, f, 8, v) for z in (.35, .65, .95, 1.25)]; return v
def catre(p, pai=None, cor='#4E7AA8'):
    """single steel cot, long side along x"""
    v = vazio('cat', p, pai); f = mat('h_ferro', '#4E5A66', rug=.45, met=.4, esp=.6); [caixa('pe', (.05, .05, h), (x, y, h / 2), f, pai=v, bis=.01) for x, h in ((-1., .72), (1., .95)) for y in (-.42, .42)]; [caixa('ba', (.05, .84, .05), (x, 0, z), f, pai=v, bis=.01) for x, z in ((-1., .70), (-1., .52), (1., .93), (1., .74))]; caixa('es', (2., .84, .07), (0, 0, .38), f, pai=v, bis=.01); almof('co', (1.92, .82, .18), (0, 0, .51), mat('lencol', '#F4EEE6', rug=.95), .05, pai=v); almof('cb', (1.2, .86, .15), (-.34, 0, .55), mat('h_cob' + cor, cor, rug=.95), .05, pai=v); almof('tr', (.42, .60, .14), (.70, 0, .66), mat('fronha', '#FFFFFF', rug=.95), .06, pai=v); return v
def dormitorio(n=26, passo=1.55, abertos=()):
    """dormitory without end: bunk beds on both sides of an aisle that runs along +y"""
    mundo('ceu4_noite', amb='#A8B8D0', forca=.46, chao='#A89A8A'); L_ = n * passo + 3; X = 4.4; h = 3.1; c, d = BET(), BET2(); [caixa('p', (.2, L_, h), (s * (X + .1), L_ / 2 - 3, h / 2), c, bis=0) for s in (-1, 1)]; [caixa('pf', (.03, L_, .9), (s * (X - .01), L_ / 2 - 3, .45), mat('h_faixa', '#5E9A8A', rug=.7), bis=0) for s in (-1, 1)]; caixa('ch', (2 * X, L_, .1), (0, L_ / 2 - 3, -.05), _liso('h_linol', '#7E6E62', '#938274', .45), bis=0); caixa('tt', (2 * X + .4, L_, .1), (0, L_ / 2 - 3, h + .05), c, bis=0); caixa('fd', (2 * X, .2, h), (0, L_ - 3, h / 2), c, bis=0); [caixa('fam', (.09, L_, .008), (s * .86, L_ / 2 - 3, .004), AMAE(), bis=0) for s in (-1, 1)]
    r = beliche((0, 300, 0)); r2 = beliche((0, 310, 0), cor='#4E7AA8')
    for i in range(n):
        for s in (-1, 1): 
            if (i, s) not in abertos: clona(r if (i + (s > 0)) % 2 else r2, (s * 2.05, .4 + i * passo, 0), rot=(0, 0, 0 if s > 0 else PI)); clona(r2 if (i + (s > 0)) % 2 else r, (s * 4.15 + s * .0, .4 + i * passo, 0), rot=(0, 0, 0 if s > 0 else PI), esc=(.10, 1, 1)) if 0 else None
    [cil('cano', .08, L_, (x, L_ / 2 - 3, h - .16), m, (PI / 2, 0, 0), 18) for x, m in ((-1.5, VERE()), (1.5, INOX()), (1.75, mat('h_cano', '#3E9A86', rug=.5, esp=.5)))]
    for i, y in enumerate(np.arange(.6, L_ - 4, 3.1)): cil('lb', .30, .16, (0, y, h - .22), mat('h_cupv', '#2E7A62', rug=.4, esp=.5), n=30, r2=.08); esfera('ll', .09, (0, y, h - .32), LAMP(5.), None, 14); i < 9 and luz((0, y, h - .65), 74, '#FFE4B4', .4)
    luz((0, -2.0, 2.4), 60, '#FFF0DC', .7)
def paisagem_f(p, w=1.3, h=1.0, pai=None, seed=0):
    """fake window: frame with a painted sunny landscape, one drip of paint"""
    v = vazio('jf', p, pai); caixa('ceu', (w, .02, h), (0, 0, 0), mat('h_pceu', '#8CD0F4', rug=.9, emi=.25), pai=v, bis=0); cil('sol', .13, .012, (w * .25, -.014, h * .24), mat('h_psol', '#FFDC4A', rug=.9, emi=.35), (PI / 2, 0, 0), 26, pai=v); [caixa('ra', (.16, .008, .018), (w * .25 + .22 * math.cos(a), -.014, h * .24 + .22 * math.sin(a)), mat('h_psol', '#FFDC4A', rug=.9, emi=.35), (0, -a, 0), 0, v) for a in np.arange(8) * PI / 4]
    for k, (c, z, a) in enumerate((('#5EB05A', -.10, .10), ('#3E8E48', -.26, .07))): X = np.linspace(-w / 2, w / 2, 24); V = [(x, -.012 - k * .004, -h / 2) for x in X] + [(x, -.012 - k * .004, h * z + a * h * math.sin(x * 4.2 + k * 2 + seed)) for x in X]; malha('mo', V, [(i, i + 1, 25 + i, 24 + i) for i in range(23)], mat('h_pmo%d' % k, c, rug=.9, emi=.12), pai=v)
    [(caixa('trc', (.035, .008, .14), (x, -.022, z), mat('h_ptr', '#7A4A2E', rug=.9), pai=v, bis=0), cil('cop', .10, .008, (x, -.024, z + .15), mat('h_pcop', '#2E7A3E', rug=.9), (PI / 2, 0, 0), 18, pai=v)) for x, z in ((-w * .28, -h * .22), (w * .10, -h * .30))]; [esfera('nu', (.12, .008, .055), (-w * .22 + dx, -.014, h * .28 + dz), mat('h_pnu', '#FFFFFF', rug=.9, emi=.3), v, 14) for dx, dz in ((0, 0), (.10, .03), (.18, 0))]
    b = BRA(); [caixa('mv', (.07, .07, h + .14), (x, -.03, 0), b, pai=v, bis=.012, eixo=2) for x in (-w / 2, w / 2)]; [caixa('mh', (w + .14, .07, .07), (0, -.03, z), b, pai=v, bis=.012, eixo=0) for z in (-h / 2, h / 2)]; caixa('mv', (.04, .05, h), (0, -.03, 0), b, pai=v, bis=0); caixa('mh', (w, .05, .04), (0, -.03, .05), b, pai=v, bis=0); caixa('pt', (w + .3, .16, .05), (0, -.08, -h / 2 - .06), b, pai=v, bis=.012); return v
def salas_b(q0, q1, cozinha=False):
    """hospital (x < 0) and cafeteria (x > 0) of the bunker side by side, wall between them cut open. Back wall y = 3"""
    mundo('ceu4_noite', amb='#B8C4DC', forca=.52, chao='#A89A8A'); h = 2.95; c = BET(); xa, xb = -5.2, 7.4; caixa('tt', (xb - xa, 9, .3), ((xa + xb) / 2, -1.4, h + .15), c, bis=0); caixa('mur', (.36, 4.6, h), (0, .7, h / 2), c, bis=.02); caixa('murb', (.37, .02, h), (0, -1.61, h / 2), listrado('h_perigo', 4.), bis=0); [caixa('lt', (.2, 9, h), (x, -1.4, h / 2), c, bis=0) for x in (xa, xb)]
    caixa('chh', (-xa, 9, .1), (xa / 2, -1.4, -.05), XAD(.62, '#C8F0E8'), bis=0); caixa('fdh', (-xa, .2, h), (xa / 2, 3.1, h / 2), azulejo('h_az_h', '#E8F6F2', '#D4ECE6', '#8CB8AE', 5.), bis=0); caixa('chc', (xb, 9, .1), (xb / 2, -1.4, -.05), _liso('h_linol2', '#B8584A', '#CC6A5A', .45), bis=0); caixa('fdc', (xb, .2, h), (xb / 2, 3.1, h / 2), _liso('h_creme2', '#EAD8A8', '#F4E6BE', .8), bis=0); caixa('fdc2', (xb, .04, .95), (xb / 2, 2.98, .475), mat('h_verdp', '#5E9A7A', rug=.7), bis=0); [cil('cano', .08, xb - xa, ((xa + xb) / 2, 2.8, z), m, (0, PI / 2, 0), 16) for z, m in ((h - .14, VERE()), (h - .34, INOX()))]
    # hospital
    lx = -1.55; caixa('ms', (1.9, .66, .10), (lx, 1.1, .92), mat('h_colh', '#7CC9D8', rug=.6), bis=.04); almof('mst', (.44, .46, .10), (lx - .68, 1.1, 1.0), mat('fronha', '#FFFFFF', rug=.95), .04); caixa('msb', (.34, .34, .84), (lx, 1.1, .44), INOX(), bis=.03); caixa('msp', (.95, .60, .08), (lx, 1.1, .04), INOX2(), bis=.02); tubo('lum', [(lx + .1, 2.6, h), (lx + .1, 1.5, h - .25), (lx, 1.15, 2.42)], .035, INOX(), 10); torno('lud', [(.001, .16), (.18, .15), (.44, .04), (.46, 0), (.42, 0), (.001, .06)], (lx, 1.15, 2.22), BRA(), n=40); [cil('lul', .085, .03, (lx + .24 * math.cos(a), 1.15 + .24 * math.sin(a), 2.23), LAMP(6.), n=18) for a in np.arange(6) * PI / 3]; luz((lx, .9, 1.95), 40, '#F0FAFF', .4)
    caixa('arm', (1.2, .40, 1.85), (-3.5, 2.75, .93), BRA(), bis=.02); [caixa('arv', (.52, .02, 1.0), (-3.5 + k * .29, 2.54, 1.25), mat('h_vidc', '#BFE4EE', rug=.1, esp=.9, emi=.2), bis=0) for k in (-1, 1)]; cr = VERE(); caixa('cr', (.44, .02, .14), (-1.5, 2.985, 1.95), cr, bis=0); caixa('cr', (.14, .02, .44), (-1.5, 2.985, 1.95), cr, bis=0); r = rg(6); [cil('fr', .04, .13, (-3.95 + i * .11, 2.60, .90 + .36 * (j + 1)), mat('h_fr%d' % ((i + j) % 4), ('#E8604A', '#4A9AD8', '#F2C04A', '#6AB05A')[(i + j) % 4], rug=.3, esp=.6), n=12) for i in range(9) for j in range(2)]; tubo('iv', [(-.72, 1.7, 0), (-.72, 1.7, 1.95), (-.60, 1.7, 1.98)], .018, INOX(), 8); almof('ivb', (.15, .06, .24), (-.60, 1.7, 1.82), mat('h_soro', '#F8B0B0', rug=.2, esp=.7), .03)
    # cafeteria
    for x in (1.45, 3.35, 5.25): paisagem_f((x, 2.96, 1.75), 1.4, 1.05, None, int(x)); caixa('cor', (.30, .04, 1.45), (x - .86, 2.92, 1.72), mat('h_cof', '#E8604A', rug=.9), bis=.01); caixa('cor', (.30, .04, 1.45), (x + .86, 2.92, 1.72), mat('h_cof', '#E8604A', rug=.9), bis=.01)
    for y in ((1.75,) if cozinha else (1.55,)):
        for x in (3.75, 6.4): caixa('mt', (2.3, .74, .05), (x, y, .77), mat('h_mesa', '#F4EFE4', rug=.35, esp=.5), bis=.015); caixa('mb', (2.32, .76, .03), (x, y, .735), INOX(), bis=.01); [tubo('mp', [(x + a * .95, y - .28, 0), (x + a * .95, y, .72), (x + a * .95, y + .28, 0)], .025, INOX2(), 8) for a in (-1, 1)]; caixa('bn', (2.2, .30, .05), (x, y + .72, .46), VDE(), bis=.015); [torno('pr', [(.001, 0), (.10, 0), (.15, .018), (.15, .024), (.001, .010)], (x + k * .55, y - .05, .795), BRA(), n=24) for k in (-1, 0, 1)]
    if cozinha: torno('pan', [(.001, 0), (.40, 0), (.44, .04), (.44, .66), (.47, .68), (.47, .72), (.41, .72), (.41, .56), (.001, .56)], (1.55, .35, .58), INOX(), n=44); cil('sop', .405, .02, (1.55, .35, 1.15), mat('h_sopa', '#E8762E', rug=.25, esp=.6), n=40); caixa('fog', (1.1, .9, .58), (1.55, .35, .29), PRE(), bis=.03); [cil('ft', .05, .04, (1.25 + i * .20, -.11, .44), LATE(), (PI / 2, 0, 0), 16) for i in range(4)]; estante((3.7, 1.0, 0))
    for x in (-3.4, 1.7, 4.6): caixa('lz', (1.2, .26, .06), (x, .6, h - .05), LAMP(3.), bis=.01); luz((x, .2, h - .5), 60, '#FFF2DC', .5)
    luz((-1.2, -2.8, 2.3), 55, '#F4F8FF', .7); luz((3., -2.8, 2.3), 60, '#FFF0DC', .7)
def estante(p, n=4, pai=None):
    """steel shelf full of food cans"""
    v = vazio('est', p, pai); [caixa('pe', (.05, .05, 2.0), (x, y, 1.), INOX2(), pai=v, bis=.008) for x in (-.8, .8) for y in (-.2, .2)]; C = ('#E8604A', '#4A9AD8', '#F2C04A', '#6AB05A', '#F28A3A')
    for j in range(n): z = .25 + j * .48; caixa('pr', (1.66, .46, .04), (0, 0, z), INOX(), pai=v, bis=.008); [(cil('la', .075, .19, (-.68 + i * .17, -.10, z + .115), mat('h_lt%d' % ((i * 2 + j) % 5), C[(i * 2 + j) % 5], rug=.4, esp=.5), n=18, pai=v), cil('lt', .077, .03, (-.68 + i * .17, -.10, z + .205), INOX(), n=18, pai=v)) for i in range(9)]
    return v
def gabinete(q0, q1, alarme=True):
    """1960s government office: big desk, flag, map, window with a white dome under a red sky"""
    mundo('ceu4_por', amb='#D8A8B8', forca=.42, chao='#A87A78'); b = BRA(); h = 3.3; y1 = 2.9; caixa('ch', (9, 9, .1), (0, -1.6, -.05), mtex_('h_parq3', 'parquet', (.5, .5), rug=.35, esp=.4, tinta='#E8B890', cor_mul=1.1), bis=0); az = _liso('h_azg', '#3E6EA4', '#4C7EB4', .8); [caixa('pf', (3.1, .2, h), (s * 2.75, y1 + .1, h / 2), az, bis=0) for s in (-1, 1)]; caixa('pf', (2.4, .2, .9), (0, y1 + .1, .45), az, bis=0); caixa('pf', (2.4, .2, .45), (0, y1 + .1, h - .22), az, bis=0); [caixa('pl', (.2, 9, h), (s * 4.3, -1.6, h / 2), az, bis=0) for s in (-1, 1)]; caixa('lm', (3.1, .06, .9), (-2.75, y1 - .02, .45), b, bis=0); caixa('lm', (3.1, .06, .9), (2.75, y1 - .02, .45), b, bis=0); caixa('tt', (9, 9, .1), (0, -1.6, h + .05), _liso('h_teto', '#F2E6DA', '#FBF2E8', .9), bis=0); [caixa('sn', (9, c_, .14), (0, y1 - c_ / 2, h - .07 - i * .13), b, bis=.04, eixo=0) for i, c_ in enumerate((.3, .16))]
    [caixa('jv', (.12, .16, 2.1), (x, y1, 1.88), b, bis=.02, eixo=2) for x in (-1.2, 1.2)]; [caixa('jh', (2.5, .16, .12), (0, y1, z), b, bis=.02, eixo=0) for z in (.92, 2.86)]; caixa('jm', (.05, .08, 2.), (0, y1, 1.88), b, bis=0); caixa('jm', (2.4, .08, .05), (0, y1, 2.2), b, bis=0)
    # dome outside
    d = vazio('cap', (0, 46, -3.)); w = mat('h_cupola', '#F4ECE4', rug=.8, emi=.04); caixa('ba', (40, 8, 7), (0, 0, 3.5), w, pai=d, bis=.1); [cil('cl', .45, 5.6, (x, -4.6, 3.2), w, n=14, pai=d) for x in np.arange(-18, 18.1, 3)]; torno('cu', [(6.6, 7), (6.6, 8.2), (5.6, 8.4), (5.6, 12.2), (6.2, 12.4), (6.0, 13.), (5.5, 14.6), (4.4, 16.4), (2.9, 17.7), (1.3, 18.4), (1.2, 20.2), (.5, 21.2), (.001, 22.6)], (0, 0, 0), w, n=48, pai=d); [cil('ck', .28, 3.8, (5.95 * math.cos(a), 5.95 * math.sin(a), 10.3), mat('h_cupola2', '#D8C8C8', rug=.8), n=10, pai=d) for a in np.arange(24) * PI / 12]; malha('gr', [(-200, -14, 0), (200, -14, 0), (200, 300, 0), (-200, 300, 0)], [(0, 1, 2, 3)], mat('h_gram', '#4E6A4A', rug=1.), pai=d); luz((-14, 26, 6), 2600, '#FFC0A0', 4.); luz((16, 26, 2), 900, '#FF7A8A', 4.)
    # furniture
    n1, n2 = NOG(), NOG2(); dk = vazio('mesa', (0, .75, 0)); almof('tp', (2.5, 1.05, .09), (0, 0, .80), n1, .02, pai=dk); [caixa('ga', (.62, .92, .74), (s * .86, 0, .38), n2, pai=dk, bis=.02) for s in (-1, 1)]; [almof('gv', (.50, .03, .19), (s * .86, -.47, .16 + k * .23), n1, .012, pai=dk) for s in (-1, 1) for k in range(3)]; [cil('px', .022, .04, (s * .86, -.50, .16 + k * .23), LATE(), (PI / 2, 0, 0), 12, pai=dk) for s in (-1, 1) for k in range(3)]; almof('mt', (1.0, .62, .012), (0, -.12, .851), VDE(), .004, pai=dk)
    t = vazio('tel', (.86, .60, .845)); almof('tb', (.26, .22, .10), (0, 0, .05), VERE(), .03, pai=t); tubo('tf', [(-.15, 0, .15), (-.10, 0, .19), (.10, 0, .19), (.15, 0, .15)], .035, VERE(), 12, t); cil('td', .07, .02, (0, -.09, .09), BRA(), (PI / 2 - .5, 0, 0), 22, pai=t); abj((-.95, .85, .845), '#3EB88A', 14); planta((1.95, 1.65, 0), .95, 6)
    [cil('fm', .025, 2.5, (x, 2.55, 1.25), LATE(), n=12) for x in (-1.75,)]; esfera('fmb', .06, (-1.75, 2.55, 2.53), LATE(), None, 14); X = np.linspace(0, 1, 26); malha('ban', [(-1.75 - .62 * x * (.7 + .3 * k) + 0, 2.55 - .07 * math.sin(x * 14), 2.4 - 1.35 * k - .25 * x) for k in (0, 1) for x in X], [(i, i + 1, 27 + i, 26 + i) for i in range(25)], mat('h_band', '#D83A46', rug=.8), liso=True); INT.moldura((3.0, y1 - .04, 1.95), 1.5, 1.05, .08, tela=(mat('h_mapa', '#BFE0EC', rug=.8), (0, 0, 1, 1))); [esfera('ct', (.24 * k, .01, .17 * k), (3.0 + x, y1 - .06, 1.95 + z), mat('h_cont', '#7CB86A', rug=.9), None, 14) for x, z, k in ((-.38, .1, 1.1), (.10, .16, .8), (.42, .05, 1.2), (-.22, -.24, .8), (.25, -.22, .7))]
    luz((0, -2.4, 2.7), 110, '#FFE8D0', .8); luz((-2.2, -.6, 2.4), 30, '#FFD0B0', .5)
    if alarme:
        cil('alb', .14, .06, (1.75, y1 - .12, 2.95), PRE(), n=22); m = mat('h_alarme', '#FF3A2E', emi=3.); cil('al', .10, .16, (1.75, y1 - .12, 2.84), m, n=22); o = luz((1.5, y1 - .6, 2.7), 100, '#FF4A36', .3)
        for q in range(q0 - 2, q1 + 3): o.data.energy = 30 + 190 * max(0, math.sin(q * .30)) ** 2; o.data.keyframe_insert('energy', frame=q)
# ---------------------------------------------------------------- hotel from outside
def fachada_h(p=(0, 0, 0), s=1., aceso=.75, seed=2, pai=None, noite=True, porta_=True):
    """white grand hotel, 9 bays, 4 floors, portico with columns and pediment, green awnings. Front face y = 0, looks to -y, about 30 m wide, 17 m high"""
    v = vazio('fach', p, pai); v.scale = (s,) * 3; b = mat('h_fach', '#F6F0EA', rug=.85, emi=.05); b2 = mat('h_fach2', '#E2DAD6', rug=.85); te = mat('h_telh', '#4E7A70', rug=.7); r = rg(seed); caixa('cp', (30, 12, 14), (0, 6, 7), b, pai=v, bis=.03); [caixa('ci', (30.5, 12.5, .35), (0, 6, z), b2, pai=v, bis=.05) for z in (3.7, 14.1)]; malha('tel', [(-15.6, -.6, 14.3), (15.6, -.6, 14.3), (15.6, 12.6, 14.3), (-15.6, 12.6, 14.3), (-13.5, 3., 17.), (13.5, 3., 17.), (13.5, 9., 17.), (-13.5, 9., 17.)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], te, pai=v)
    on, off = mat('h_jon', '#FFDF9A', emi=1.6), mat('h_joff', '#3A4468' if noite else '#7AA8CC', rug=.2, esp=.7); W = dict(on=[], off=[], m=[], v=[], t=[])
    for i in range(10):
        x = -13.05 + i * 2.9
        for k in range(4):
            z = 2.0 + k * 3.25
            if k == 0 and abs(x) < 5: continue
            W['on' if r.random() < aceso else 'off'].append(((1.05, .06, 1.75), (x, -.02, z))); W['m'] += [((1.30, .12, .12), (x, -.05, z + .93)), ((1.40, .20, .12), (x, -.08, z - .93)), ((.12, .12, 1.8), (x - .58, -.05, z)), ((.12, .12, 1.8), (x + .58, -.05, z)), ((.05, .09, 1.75), (x, -.04, z)), ((1.05, .09, .05), (x, -.04, z + .1))]; W['v'] += [((.34, .07, 1.8), (x + e * .84, -.04, z)) for e in (-1, 1)]
    IN.juntas('jon', W['on'], on, v); IN.juntas('jof', W['off'], off, v); IN.juntas('jm', W['m'], b2, v); IN.juntas('jv', W['v'], VDE(), v)
    caixa('pb', (11.6, 4.4, .5), (0, -2.2, .25), b2, pai=v, bis=.03); [torno('cl', [(.62, .5), (.62, .8), (.46, .95), (.44, 1.2), (.38, 11.4), (.58, 11.8), (.66, 12.2)], (x, -3.6, 0), b, n=26, pai=v) for x in (-5., -3., -1., 1., 3., 5.)]; caixa('ent', (11.8, 4.6, 1.2), (0, -2.2, 12.8), b, pai=v, bis=.04); malha('fro', [(-6.2, -4.6, 13.4), (6.2, -4.6, 13.4), (0, -4.6, 16.4), (-6.2, .2, 13.4), (6.2, .2, 13.4), (0, .2, 16.4)], [(0, 1, 2), (0, 2, 5, 3), (1, 4, 5, 2)], b2, pai=v); cil('oc', .7, .1, (0, -4.66, 14.6), VDE(), (PI / 2, 0, 0), 30, pai=v)
    if porta_: caixa('pe', (2.4, .1, 3.0), (0, -.04, 2.0), on, pai=v, bis=0); [caixa('pf', (.14, .18, 3.1), (x, -.08, 2.05), VDE(), pai=v, bis=0) for x in (-1.2, 0, 1.2)]
    [(tubo('ms', [(x, 6, 17.), (x, 6, 21.)], .07, b2, 8, v), malha('bd', [(x, 6, 20.9), (x + 2.2, 5.8, 20.7), (x + 2.1, 5.8, 19.5), (x, 6, 19.6)], [(0, 1, 2, 3)], mat('h_bd%d' % i, ('#D83A46', '#1F7A56', '#D83A46')[i], rug=.8, emi=.1), pai=v)) for i, x in enumerate((-9, 0, 9))]
    return v
def caixote_c(p, d=(.62, .5, .46), rot=0., cor='#D8A05A', pai=None):
    v = vazio('cxt', p, pai); v.rotation_euler = (0, 0, rot); m = mtex_('h_cx' + cor, 'tabuado9', (1.2, 1.2), alt='tabuado9_alt', fb=.6, rug=.8, tinta=cor, cor_mul=1.9); m2 = mtex_('h_cx2' + cor, 'dormente', (1.4, 1.4), alt='dormente_alt', rug=.8, tinta='#B87A44', cor_mul=1.3); x, y, z = d; caixa('c', d, (0, 0, z / 2), m, pai=v, bis=.008, eixo=0); [caixa('s', (.06, y + .03, z + .02), (k * (x / 2 - .035), 0, z / 2), m2, pai=v, bis=.008, eixo=2) for k in (-1, 1)]; [caixa('t', (x + .02, y + .03, .05), (0, 0, k), m2, pai=v, bis=.008, eixo=0) for k in (.03, z - .02)]; return v
def patio(q0, q1, carga=True):
    """delivery yard at night: truck full of crates, back door of the hotel, crates in a tower"""
    mundo('ceu4_noite', amb='#8A9AE0', forca=.62, chao='#7A7AA8'); sol((.5, .55, -.66), 1.1, '#B8C8FF'); PA.chao('paver', .4, '#A8A8C8', 300, ('#3A4478', 60, 300, .8), 1.); fachada_h((-3., 15., 0), 1., .55); [N.arvore((x, y, 0), s, i + 2) for i, (x, y, s) in enumerate(((-11, 9, 1.5), (9.5, 11, 1.7), (13, 20, 2.1)))]
    v, k, rs = N.caminhao('#3E9AC4', False); v.location = (-2.35, 3.4, 0); v.rotation_euler = (0, 0, PI * .88); v.scale = (1.05,) * 3; r = rg(3)
    if carga:
        for j in range(5):
            for i in range(3): [caixote_c((-1.78 + i * .66, y, 1.03 + j * .47), (.62, .66, .45), r.normal(0, .03), ('#D8A05A', '#C88A48', '#E0B070')[(i + j) % 3], k) for y in (-.36, .36)]
    for i, (x, y) in enumerate(((1.35, 4.0), (2.0, 4.25), (2.68, 4.05), (1.7, 3.5), (2.4, 3.55))): [caixote_c((x, y, j * .47), (.62, .52, .45), r.normal(0, .06), ('#D8A05A', '#C88A48', '#E0B070')[(i + j) % 3]) for j in range((6, 7, 5, 4, 3)[i])]
    PA.poste((3.5, 5.6, 0), 4.2); luz((3.3, 4.0, 4.2), 260, '#FFD79A', .5); luz((-.6, -1.6, 3.4), 120, '#FFE4C0', .8); luz((-3.5, .5, 3.), 70, '#A8B8FF', .8)
# ---------------------------------------------------------------- the hill cut open
def morro(q0, q1, noite=False, salao_=1.):
    """grand hotel on a green hill; the hill is cut at y = 0 and shows the bunker: two floors of lit rooms, tunnel and the big hall that touches the hotel. About 60 m wide, hill top z = 0"""
    if noite: mundo('ceu4_por', amb='#B8A8E8', forca=.62, chao='#C88A9A'); sol((.45, .6, -.62), 2.2, '#FFC8A0')
    else: ceu(40)
    zt = lambda x: -.02 * np.maximum(np.abs(x) - 17, 0) ** 1.45 * 1.0; xs = np.linspace(-70, 70, 281); r = rg(2); topo = zt(xs) + .12 * np.sin(xs * .7) * (np.abs(xs) > 17); f1 = topo - 1.0 + .25 * np.sin(xs * .6); f2 = topo - 5.2 + .6 * np.sin(xs * .23 + 1); f3 = np.full(len(xs), -60.)
    X0, X1, Z = -13., 13., (-2.6, -7.8, -13., -18.2)
    def faixa(nome, a, b, m, y, xx=xs): V = [(x, y, z) for x, z in zip(xx, a)] + [(x, y, z) for x, z in zip(xx, b)]; k = len(xx); malha(nome, V, [(i + k, i + 1 + k, i + 1, i) for i in range(k - 1)], m)
    M_ = (camada('h_terra1', ('#6E4A30', '#8A6040', '#A87C54'), .6), camada('h_terra2', ('#A8683E', '#C0824E', '#D8A06A'), .4), camada('h_terra3', ('#8E8088', '#A89AA0', '#C4B6B8'), .3)); xe, xm, xd = np.r_[xs[xs < X0 - .7], X0 - .7], np.r_[X0 - .7, xs[(xs > X0 - .7) & (xs < X1 + .7)], X1 + .7], np.r_[X1 + .7, xs[xs > X1 + .7]]; teto, chao_ = Z[0] + .8, Z[-1] - .8
    for i, (u, v_) in enumerate(((topo, f1), (f1, f2), (f2, f3))):
        [faixa('t%d' % i, np.interp(xx, xs, u), np.interp(xx, xs, v_), M_[i], 0., xx) for xx in (xe, xd)]; uu, vv = np.interp(xm, xs, u), np.interp(xm, xs, v_); (faixa('t%d' % i, np.maximum(uu, teto), np.maximum(vv, teto), M_[i], 0., xm), faixa('b%d' % i, np.minimum(uu, chao_), np.minimum(vv, chao_), M_[i], 0., xm))
    ys = np.r_[0, 2, 5, 9, 14, 22, 34, 60, 110, 200.]; V = [(x, y, z - .010 * max(0, y - 20) ** 1.15) for y in ys for x, z in zip(xs, topo)]; I = np.arange(len(V)).reshape(len(ys), len(xs)); malha('gram', V, np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4), mat('h_grama', '#6CA84E' if not noite else '#5E8A5A', rug=1.), liso=True); caixa('bor', (140, .5, .3), (0, .1, -.14), mat('h_grama2', '#7CBC58' if not noite else '#6A9A62', rug=1.), bis=.05) if 0 else None
    k = len(xs); malha('lab', [(x, -.06, z + .10) for x, z in zip(xs, topo)] + [(x, -.06, z - .32 - .10 * math.sin(x * 1.9) - .06 * math.sin(x * 4.7)) for x, z in zip(xs, topo)], [(i + k, i + 1 + k, i + 1, i) for i in range(k - 1)], mat('h_grama2', '#7CBC58' if not noite else '#6A9A62', rug=1.))
    longe(-22); fachada_h((-4., 5.5, 0), 1., .8 if noite else .2, noite=noite); [PA.arv((x, y, float(zt(np.array(x)))), s, i) for i, (x, y, s) in enumerate(((-24, 5, 3.), (-29, 9, 3.4), (-20.5, 3.4, 2.2), (15.5, 4., 2.6), (20, 7, 3.4), (26, 5, 3.), (33, 9, 3.6), (-36, 8, 3.8)))]
    # bunker: concrete box with rooms cut open
    c = BET(); prof = 5.; w_ = X1 - X0 + 1.6; caixa('casca_t', (w_, prof, .8), (0, prof / 2 - .25, Z[0] + .4), c, bis=.03); caixa('casca_b', (w_, prof, .8), (0, prof / 2 - .25, Z[-1] - .4), c, bis=.03); [caixa('casca_l', (.8, prof, Z[0] - Z[-1]), (x, prof / 2 - .25, (Z[0] + Z[-1]) / 2), c, bis=.03) for x in (X0 - .4, X1 + .4)]
    return dict(X0=X0, X1=X1, Z=Z, prof=prof)
_feito = set()
def sala_c(x0, x1, z0, z1, cor, prof=4.6, w=120, luz_c='#FFE8C0'):
    """one room of the cut bunker: coloured walls and lamp"""
    m = _liso('h_sc' + cor, cor, cor, .85); caixa('sf', (x1 - x0, .1, z1 - z0), ((x0 + x1) / 2, prof, (z0 + z1) / 2), m, bis=0); [_feito.add((round(x, 2), round(z0, 1))) or caixa('sl', (.35, prof, z1 - z0), (x, prof / 2 - .2, (z0 + z1) / 2), BET(), bis=.01) for x in (x0, x1) if abs(x) < 12.6 and (round(x, 2), round(z0, 1)) not in _feito]; caixa('sc', (x1 - x0, prof, .08), ((x0 + x1) / 2, prof / 2 - .1, z0 + .04), _liso('h_scp', '#8A7468', '#9A8478', .6), bis=0); n = max(1, int((x1 - x0) / 5)); [(caixa('lp', (1.8, .4, .10), (x0 + (i + .5) * (x1 - x0) / n, 1.8, z1 - .12), LAMP(3.), bis=0), luz((x0 + (i + .5) * (x1 - x0) / n, .9, z1 - 1.1), w, luz_c, .8)) for i in range(n)]
