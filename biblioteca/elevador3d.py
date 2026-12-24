# elevador3d.py : elevator car cut open, shaft with floors and furnished rooms, the iron block (counterweight), machine room with big wheel and two brakes, lobby with floor dial, park with seesaw
from navio3d import *
from aviao3d import _liso
from elevador_medidas import *
from mov import lisa, quica
NOG = lambda: mtex_('el_nog', 'dormente', (1.3, 1.3), alt='dormente_alt', fb=.25, rug=.42, esp=.5, tinta='#A85E34', cor_mul=1.45)
NOG2 = lambda: mtex_('el_nog2', 'dormente', (1.3, 1.3), alt='dormente_alt', fb=.25, rug=.45, esp=.5, tinta='#7A3E22', cor_mul=1.35)
LATE = lambda: mat('el_latao', '#E8AE4A', rug=.30, met=.55, esp=.8)
INOX = lambda: mat('el_inox', '#A9B4C6', rug=.34, met=.45, esp=.7)
INOX2 = lambda: mat('el_inox2', '#7E8AA0', rug=.4, met=.45, esp=.6)
PRE = lambda: mat('el_preto', '#23202C', rug=.55, esp=.5)
CRE = lambda: _liso('el_creme', '#D8BE92', '#E6CFA6', .6)
CAL = lambda: _liso('el_cal', '#EDE0D2', '#FAF0E4', .8)
CONC = lambda: _liso('el_conc', '#6E7488', '#8E94A6', .9)
CONC2 = lambda: _liso('el_conc2', '#565C70', '#757B90', .9)
AMAE = lambda: mat('el_amar', '#F2B42A', rug=.5, esp=.5)
VERE = lambda: mat('el_verm', '#E03A2E', rug=.42, esp=.6)
_mt = {}
def mtex_(nome, *a, **k):
    if nome not in _mt: _mt[nome] = mtex(nome, *a, **k)
    return _mt[nome]
TIJ = lambda: mtex_('el_tij', 'tijolo', (.55, .55), alt='tijolo', fb=.3, rug=.9, tinta='#C4A0A0', cor_mul=1.0)
def ferro_velho(nome='el_ferro', a='#5C6072', b='#868A9C', fer='#B4643A'):
    """cast iron: dark, pitted, rust along the edges"""
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); v = s.tc.outputs['Object']; n = s.ru(v, 5., 5, .65); f = s.ru(v, 2.3, 5, .7); c = s.mi(s.fx(n, .3, .7), a, b); c = s.mi(s.fx(f, .56, .70, 0, .8), c, fer); s.relevo(n, .45, .03); return s.fim(c, .62, .5)
def listrado(nome='el_perigo', esc=5.):
    """yellow and black hazard stripes"""
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); X = s.sep(s.tc.outputs['Object']); u = s.ma('FRACT', s.ma('MULTIPLY', s.ma('ADD', X[0], X[2]), esc)); c = s.mi(s.fx(u, .48, .52), '#F6BE2A', '#241F2A'); return s.fim(c, .5, .4)
def molinha(a, b, r, voltas, esp, m, pai=None):
    """coil spring between two points on one axis"""
    a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.linalg.norm(d); u = d / L; e1 = np.cross(u, [0, 1., 0] if abs(u[1]) < .9 else [1., 0, 0]); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1); T = np.linspace(0, 1, voltas * 14); return tubo('mola', [tuple(a + d * t + r * (math.cos(t * voltas * 6.2832) * e1 + math.sin(t * voltas * 6.2832) * e2)) for t in T], esp, m, 8, pai)
# ---------------------------------------------------------------- the car
def cabine_e(q0=0, q1=1, pos=None, frente=False, abre=None, cabo=30., luzes=1., aceso=None, moldura=True):
    """elevator car, front cut away (frente = True closes it). pos(q) = place, abre(q) 0..1 = doors, aceso(q) = G button lit"""
    v = vazio('cabine_e'); n, n2, l, c, p, x_ = NOG(), NOG2(), LATE(), CRE(), PRE(), INOX(); 
    caixa('piso', (2 * LX + .10, FY + .10, .06), (0, FY / 2, -.03), mtex_('el_piso', 'marmore_x', (.62, .62), rug=.28, esp=.6), pai=v, bis=0); caixa('sob', (2 * LX + .12, FY + .12, .12), (0, FY / 2, -.12), INOX2(), pai=v, bis=.01); caixa('fio', (2 * LX + .12, .035, .10), (0, -.03, -.04), l, pai=v, bis=.01)
    for s in (-1, 1):
        caixa('par', (.05, FY + .1, ALT + .04), (s * (LX + .03), FY / 2, ALT / 2), c, pai=v, bis=0); caixa('lamb', (.03, FY, 1.0), (s * (LX - .01), FY / 2, .50), n, pai=v, bis=0, eixo=2); caixa('fri', (.045, FY, .05), (s * (LX - .015), FY / 2, 1.03), l, pai=v, bis=.012, eixo=1); caixa('rod', (.045, FY, .13), (s * (LX - .015), FY / 2, .065), n2, pai=v, bis=.012, eixo=1)
        for y in (.44, 1.24): almof('pai', (.03, .62, .62), (s * (LX - .035), y, .55), n2, .012, pai=v); almof('pai2', (.03, .50, .50), (s * (LX - .048), y, .55), n, .012, pai=v); almof('pac', (.02, .62, 1.10), (s * (LX - .005), y, 1.68), _liso('el_creme2', '#E2C898', '#EED8AE', .6), .01, pai=v)
        tubo('corr', [(s * (LX - .11), .10, .92), (s * (LX - .11), FY - .10, .92)], .026, l, 14, v); [tubo('cs', [(s * (LX - .11), y, .92), (s * (LX - .02), y, .92)], .014, l, 8, v) for y in (.25, .85, 1.45)]
        if moldura: caixa('cort', (.075, .035, ALT + .10), (s * (LX + .035), -.03, ALT / 2 + .01), l, pai=v, bis=.01, eixo=2)
    # back wall with the doors
    y = FY
    for s in (-1, 1): caixa('tr', (LX - .50, .06, ALT), (s * (LX + .50) / 2, y + .03, ALT / 2), c, pai=v, bis=0); caixa('trl', (LX - .56, .02, 1.0), (s * (LX + .54) / 2, y - .01, .50), n, pai=v, bis=0, eixo=2); caixa('trf', (LX - .56, .035, .05), (s * (LX + .54) / 2, y - .015, 1.03), l, pai=v, bis=.01, eixo=0); caixa('trr', (LX - .56, .035, .13), (s * (LX + .54) / 2, y - .015, .065), n2, pai=v, bis=.01, eixo=0); caixa('ob', (.07, .09, 2.05), (s * .535, y - .01, 1.02), l, pai=v, bis=.015, eixo=2)
    caixa('ver', (1.0, .06, ALT - 2.0), (0, y + .03, (ALT + 2.0) / 2), c, pai=v, bis=0); caixa('vl', (1.14, .09, .07), (0, y - .01, 2.03), l, pai=v, bis=.015, eixo=0)
    for s in (-1, 1):   # sliding doors with a narrow window
        d = vazio('folha', (s * .25, y + .045, 0), v); caixa('fa', (.50, .035, .95), (0, 0, .475), x_, pai=d, bis=.006); caixa('fb', (.50, .035, .32), (0, 0, 1.84), x_, pai=d, bis=.006); [caixa('fc', (.165, .035, .74), (k * .1675, 0, 1.315), x_, pai=d, bis=.006) for k in (-1, 1)]; [caixa('fr', (.02, .045, .76), (k * .085, 0, 1.315), l, pai=d, bis=.005) for k in (-1, 1)]; [caixa('fr2', (.19, .045, .02), (0, 0, z), l, pai=d, bis=.005) for z in (.945, 1.685)]; caixa('sulco', (.34, .010, .60), (0, -.018, .48), INOX2(), pai=d, bis=.01)
        if abre: tomba(d, lambda q, s=s: ((s * (.25 + .47 * abre(q)), y + .045, 0), (0, 0, 0)), q0, q1)
    # number display, button panel
    almof('visor', (.66, .07, .26), (0, y - .045, VISOR[2]), l, .02, pai=v); caixa('vis2', (.56, .02, .18), (0, y - .082, VISOR[2]), mat('el_tela', '#1A1018', rug=.2, esp=.8), pai=v, bis=.004)
    X, _, Z = PAINEL; almof('pn', (.30, .04, .98), (X, y - .02, Z), l, .02, pai=v); caixa('pn2', (.25, .02, .92), (X, y - .042, Z), INOX(), pai=v, bis=.006); bt = mat('el_bot', '#FFF4DC', rug=.35, emi=.25); an = INOX2()
    for i in range(2):
        for j in range(8): px, pz = X + (-.055 if i == 0 else .055), Z + .37 - j * .072; cil('ba', .031, .012, (px, y - .054, pz), an, (PI / 2, 0, 0), 20, pai=v); cil('bb', .024, .022, (px, y - .058, pz), bt, (PI / 2, 0, 0), 18, pai=v)
    cil('ga', .062, .014, (BOT_G[0], y - .054, BOT_G[2]), l, (PI / 2, 0, 0), 32, pai=v); mg = bpy.data.materials.new('el_g'); mg.use_nodes = True; b = mg.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = cor4('#FFF0D0'); b.inputs['Emission Color'].default_value = cor4('#FFB52E'); b.inputs['Emission Strength'].default_value = .1; cil('gb', .050, .03, (BOT_G[0], y - .060, BOT_G[2]), mg, (PI / 2, 0, 0), 32, pai=v)
    if aceso:
        for q in range(q0 - 2, q1 + 3): b.inputs['Emission Strength'].default_value = .1 + 1.5 * aceso(q); b.inputs['Emission Strength'].keyframe_insert('default_value', frame=q)
    # ceiling and lamp
    caixa('teto', (2 * LX + .10, FY + .1, .05), (0, FY / 2, ALT + .025), c, pai=v, bis=0); almof('lum', (1.36, .92, .05), (0, .90, ALT - .02), l, .02, pai=v); caixa('lumi', (1.24, .80, .02), (0, .90, ALT - .045), mat('el_luz', '#FFF1D2', emi=1.7), pai=v, bis=0); [caixa('lg', (.02, .80, .03), (x, .90, ALT - .055), l, pai=v, bis=0) for x in (-.31, 0, .31)]; caixa('lg2', (1.24, .02, .03), (0, .90, ALT - .055), l, pai=v, bis=0)
    if luzes:
        for P, w, r in (((0, .85, 1.95), 21, .4), ((.5, -.5, 1.9), 15, .5), ((-.6, .3, .5), 6, .4)): o = luz(P, w * luzes, '#FFE8C6', r); o.parent = v
    if frente: caixa('fre', (2 * LX + .10, .06, ALT), (0, -.03, ALT / 2), c, pai=v, bis=0); caixa('frel', (2 * LX, .03, 1.0), (0, .015, .5), n, pai=v, bis=0, eixo=2); caixa('fref', (2 * LX, .045, .05), (0, .02, 1.03), l, pai=v, bis=.01, eixo=0); [almof('frp', (.60, .03, .62), (x, .035, .55), n2, .012, pai=v) for x in (-.70, 0, .70)]; [almof('frc', (.60, .02, 1.10), (x, .01, 1.68), _liso('el_creme2', '#E2C898', '#EED8AE', .6), .01, pai=v) for x in (-.70, 0, .70)]; tubo('corf', [(-.9, .11, .92), (.9, .11, .92)], .026, l, 14, v)
    # steel frame outside, rollers, ropes
    a = mat('el_arm', '#3E7CC4', rug=.5, esp=.5)
    for s in (-1, 1): caixa('mon', (.07, .20, 3.0), (s * (LX + .095), .85, 1.24), a, pai=v, bis=.01, eixo=2); [(caixa('pat', (.10, .16, .16), (s * (LX + .13), .85, z), PRE(), pai=v, bis=.02), cil('rol', .06, .05, (s * (LX + .13), .73, z), AMAE(), (PI / 2, 0, 0), 20, pai=v)) for z in (-.20, 2.78)]
    caixa('vt', (2.36, .20, .18), (0, .85, 2.78), a, pai=v, bis=.015, eixo=0); caixa('vb', (2.36, .20, .16), (0, .85, -.26), a, pai=v, bis=.015, eixo=0); caixa('cx', (.7, .5, .22), (.45, .5, 2.57), INOX2(), pai=v, bis=.02); caixa('eng', (.42, .26, .14), (0, .85, 2.93), PRE(), pai=v, bis=.02)
    if cabo: cabos_e((0, .85, 3.0), cabo, v)
    if pos: tomba(v, lambda q: (pos(q), (0, 0, 0)), q0, q1)
    return v
def aco_cabo():
    if 'el_cabo' in bpy.data.materials: return bpy.data.materials['el_cabo']
    s = No('el_cabo'); X = s.sep(s.tc.outputs['Object']); u = s.ma('FRACT', s.ma('ADD', s.ma('MULTIPLY', X[2], 9.), s.ma('MULTIPLY', X[0], 14.))); c = s.mi(s.fx(u, .3, .6), '#5E6474', '#C4CAD6'); return s.fim(c, .4, .7)
def cabos_e(p, h, pai=None, n=4, r=.017):
    """steel ropes going up from p"""
    m = aco_cabo(); return [cil('cabo', r, h, (p[0] + (i - (n - 1) / 2) * .055, p[1], p[2] + h / 2), m, n=10, pai=pai) for i in range(n)] + [cil('ter', .026, .22, (p[0] + (i - (n - 1) / 2) * .055, p[1], p[2] + .10), LATE(), n=12, pai=pai) for i in range(n)]
# ---------------------------------------------------------------- the iron block
def peso_e(q0=0, q1=1, pos=None, cabo=30.):
    """counterweight: slabs of cast iron in a steel frame. Origin at its bottom, centre of the block"""
    v = vazio('peso'); f, a, g = ferro_velho(), mat('el_arm', '#3E7CC4', rug=.5, esp=.5), listrado(); r = rg(4)
    for i in range(10): z = .20 + i * .213; almof('laje', (.80, .40, .20), (r.normal(0, .006), r.normal(0, .010), z + .105), f, .022, pai=v); caixa('ent', (.16, .06, .10), (0, -.19, z + .105), PRE(), pai=v, bis=.02)
    for s in (-1, 1): caixa('m', (.075, .30, 2.62), (s * .435, 0, 1.26), a, pai=v, bis=.01, eixo=2); [caixa('pt', (.09, .14, .14), (s * .50, 0, z), PRE(), pai=v, bis=.02) for z in (.08, 2.46)]; [cil('pf', .022, .03, (s * .435, -.16, z), LATE(), (PI / 2, 0, 0), 12, pai=v) for z in np.arange(.25, 2.5, .32)]
    caixa('vt', (.95, .34, .18), (0, 0, 2.50), g, pai=v, bis=.015); caixa('vb', (.95, .34, .18), (0, 0, .08), g, pai=v, bis=.015); caixa('eng', (.34, .24, .12), (0, 0, 2.64), PRE(), pai=v, bis=.02); [cil('amo', .10, .14, (x, 0, -.07), PRE(), n=20, pai=v) for x in (-.22, .22)]
    if cabo: cabos_e((0, 0, 2.70), cabo, v)
    if pos: tomba(v, lambda q: (pos(q), (0, 0, 0)), q0, q1)
    return v
# ---------------------------------------------------------------- rooms
def _papel(nome, tex, tinta, mul=1.2, e=.8): return mtex_('pp_' + nome, tex, (e, e), rug=.9, tinta=tinta, cor_mul=mul)
def _janela_s(p, w, h, pai, rot=0.):
    v = vazio('jan', p, pai); v.rotation_euler = (0, 0, rot); b = CAL(); caixa('vd', (w, .02, h), (0, .0, 0), mat('el_noite', '#5A4AA0', emi=.55, cor_emi='#8A62C8', rug=.2), pai=v, bis=0); [caixa('jm', (w + .12, .06, .07), (0, -.02, s * h / 2), b, pai=v, bis=.01) for s in (-1, 1)]; [caixa('jm', (.07, .06, h + .1), (s * w / 2, -.02, 0), b, pai=v, bis=.01) for s in (-1, 1)]; caixa('jc', (.04, .05, h), (0, -.02, 0), b, pai=v, bis=0); caixa('jc', (w, .05, .04), (0, -.02, .1), b, pai=v, bis=0)
def _abajur(p, pai, h=1.35, cor='#FFD08A', w=18):
    v = vazio('ab', p, pai); cil('b', .15, .04, (0, 0, .02), PRE(), n=24, pai=v); cil('h', .016, h, (0, 0, h / 2), LATE(), n=10, pai=v); cil('c', .23, .28, (0, 0, h + .05), mat('el_cup' + cor, cor, emi=1.5), n=28, r2=.14, pai=v, tampa=False)
    if w: o = luz((0, -.1, h + .05), w, '#FFC88A', .3); o.parent = v
def _quadro(p, w, h, cor, cor2, pai): v = vazio('qd', p, pai); caixa('qm', (w, .04, h), (0, 0, 0), LATE(), pai=v, bis=.012); caixa('qt', (w - .1, .02, h - .1), (0, -.025, 0), mat('qt' + cor, cor, rug=.8), pai=v, bis=0); cil('qs', min(w, h) * .22, .01, (w * .08, -.037, h * .03), mat('qs' + cor2, cor2, rug=.8), (PI / 2, 0, 0), 24, pai=v)
def sala(i, s, pai):
    """one furnished room beside the shaft. s = -1 left, +1 right; local x grows away from the shaft"""
    v = vazio('sala', (XE - .20 if s < 0 else XD + .20, 0, 0), pai); v.scale = (s, 1, 1); W_ = 4.75; H_ = 2.72
    pap = (('damasco_az', '#FFFFFF', 1.15), ('damasco_cl', '#FFC8A0', 1.05), ('damasco', '#FFFFFF', 1.35), ('damasco_no', '#FFFFFF', 1.1), ('damasco_cl', '#C8F0C0', 1.0), ('damasco_cl', '#F4B8D0', 1.05))[i % 6]; pis = (('parquet', '#FFE8C8', 1.25), ('marmore_x', '#E8F0FF', 1.0), ('deck_estacao', '#FFE0C0', 1.5))[i % 3]
    caixa('fd', (W_, .06, H_), (W_ / 2, YS - .03, H_ / 2), _papel(str(i % 6), *pap), pai=v, bis=0, eixo=0); caixa('ps', (W_, YS, .02), (W_ / 2, YS / 2, .01), mtex_('ps%d' % (i % 3), pis[0], (.5, .5), rug=.5, esp=.4, tinta=pis[1], cor_mul=pis[2]), pai=v, bis=0, eixo=0); caixa('rp', (W_, .04, .14), (W_ / 2, YS - .07, .08), CAL(), pai=v, bis=.01, eixo=0); caixa('lt', (.05, YS, H_), (.025, YS / 2, H_ / 2), _papel(str(i % 6), *pap), pai=v, bis=0, eixo=1)
    co = ('#E8604A', '#3E9AC4', '#F2B03A', '#6AB05A', '#B06AC8', '#F08AA0'); C_ = lambda k: mat('sf' + co[k % 6], co[k % 6], rug=.9)
    if i % 6 == 0:   # living room
        almof('so', (1.7, .80, .36), (1.5, 2.45, .30), C_(0), .09, pai=v); almof('se', (1.7, .26, .62), (1.5, 2.80, .66), C_(0), .10, pai=v); [almof('sb', (.24, .80, .50), (1.5 + k * .86, 2.45, .42), C_(0), .09, pai=v) for k in (-1, 1)]; [almof('al', (.42, .16, .40), (1.5 + k * .45, 2.58, .66), C_(2), .07, (.3, 0, .2 * k), pai=v) for k in (-1, 1)]; _abajur((2.95, 2.55, 0), v); _quadro((1.5, YS - .09, 1.75), .95, .65, '#3E7CC4', '#FFD23E', v); _janela_s((3.9, YS - .08, 1.50), .95, 1.25, v); almof('tap', (2.2, 1.3, .03), (1.7, 1.4, .03), C_(2), .01, pai=v); cil('me', .42, .05, (1.6, 1.35, .42), NOG2(), n=30, pai=v); cil('mp', .05, .40, (1.6, 1.35, .22), NOG2(), n=14, pai=v)
    elif i % 6 == 1:   # bedroom
        o = INT.cama((2.7, 2.1, 0), PI / 2, '#4A78C8'); o.parent = v; caixa('cr', (.5, .42, .55), (1.05, 2.8, .28), NOG(), pai=v, bis=.02); _abajur((1.05, 2.8, .56), v, .34, '#FFC07A', 14); _janela_s((2.6, YS - .08, 1.65), 1.3, 1.05, v); caixa('gr', (.9, .55, 2.0), (4.2, 2.9, 1.0), NOG2(), pai=v, bis=.02, eixo=2); [cil('gp', .025, .05, (4.2 + k * .06, 2.60, 1.0), LATE(), (PI / 2, 0, 0), 14, pai=v) for k in (-1, 1)]
    elif i % 6 == 2:   # kitchen
        caixa('bc', (2.9, .62, .86), (2.4, 2.9, .43), mat('el_coz', '#3EA898', rug=.5), pai=v, bis=.015); caixa('tp', (3.0, .68, .06), (2.4, 2.88, .89), CAL(), pai=v, bis=.015); [caixa('gv', (.62, .02, .66), (1.3 + k * .72, 2.58, .42), mat('el_coz2', '#58C4B2', rug=.5), pai=v, bis=.012) for k in range(4)]; [cil('pux', .02, .04, (1.3 + k * .72, 2.555, .66), LATE(), (PI / 2, 0, 0), 12, pai=v) for k in range(4)]; almof('gel', (.78, .70, 1.85), (4.25, 2.85, .93), mat('el_gel', '#F4EFE4', rug=.35, esp=.6), .06, pai=v); caixa('ga', (.03, .03, .5), (3.95, 2.48, 1.2), INOX(), pai=v, bis=.01); caixa('ar', (2.0, .34, .62), (1.9, 3.05, 1.85), mat('el_coz2', '#58C4B2', rug=.5), pai=v, bis=.015); cil('pan', .17, .16, (1.6, 2.85, 1.0), VERE(), n=26, pai=v); cil('pen', .20, .16, (2.3, 1.4, 2.0), mat('el_pen', '#FFCF6A', emi=1.3), n=26, r2=.06, pai=v); tubo('pf', [(2.3, 1.4, 2.08), (2.3, 1.4, 2.72)], .012, PRE(), 6, v); o = luz((2.3, 1.2, 1.75), 20, '#FFD6A0', .3); o.parent = v; cil('mk', .55, .05, (2.3, 1.3, .74), NOG(), n=34, pai=v); cil('mkp', .06, .72, (2.3, 1.3, .37), NOG2(), n=14, pai=v)
    elif i % 6 == 3:   # library
        caixa('est', (2.6, .36, 2.2), (1.7, 3.0, 1.1), NOG2(), pai=v, bis=.015, eixo=0); r = rg(i); [caixa('ni', (2.44, .06, .44), (1.7, 2.83, .32 + k * .52), PRE(), pai=v, bis=0) for k in range(4)]; L_ = {}
        for k in range(4):
            x = .52
            while x < 2.85: w, h = r.uniform(.05, .11), r.uniform(.26, .40); L_.setdefault(int(r.integers(6)), []).append(((w * .92, .22, h), (x + w / 2, 2.74, .11 + k * .52 + h / 2))); x += w
        [IN.juntas('liv', b, C_(k), v) for k, b in L_.items()]; almof('po', (.80, .74, .34), (3.8, 2.2, .30), C_(3), .10, pai=v); almof('pe', (.80, .24, .80), (3.8, 2.56, .66), C_(3), .10, pai=v); [almof('pb', (.20, .70, .46), (3.8 + k * .40, 2.2, .42), C_(3), .08, pai=v) for k in (-1, 1)]; _abajur((4.4, 1.7, 0), v, 1.4)
    elif i % 6 == 4:   # bathroom
        almof('ban', (1.7, .82, .58), (1.5, 2.6, .36), CAL(), .16, pai=v); almof('agb', (1.44, .56, .04), (1.5, 2.6, .64), mat('el_agb', '#A8E4F0', rug=.1, esp=.8), .015, pai=v); r = rg(2); [esfera('bol', .07 + .06 * r.random(), (1.5 + r.uniform(-.6, .6), 2.5 + r.uniform(-.2, .2), .70), mat('el_esp', '#FFFFFF', rug=.4), v, 12) for _ in range(12)]; tubo('tor', [(.80, 3.0, .6), (.80, 3.0, 1.9), (1.05, 2.8, 2.0)], .025, LATE(), 10, v); caixa('pia', (.7, .5, .8), (3.4, 2.9, .4), NOG(), pai=v, bis=.02); almof('pi2', (.76, .54, .12), (3.4, 2.9, .84), CAL(), .04, pai=v); caixa('esp', (.62, .03, .82), (3.4, YS - .08, 1.55), mat('el_esp2', '#BFE4F4', rug=.08, esp=1., emi=.25), pai=v, bis=.01); _janela_s((1.8, YS - .08, 1.75), .7, .8, v); o = luz((2.4, 1.6, 2.2), 18, '#E8F4FF', .4); o.parent = v
    else:   # music room
        caixa('pia', (1.5, .55, 1.15), (1.5, 2.8, .58), PRE(), pai=v, bis=.03); caixa('tec', (1.36, .24, .05), (1.5, 2.44, .72), CAL(), pai=v, bis=.01); IN.juntas('tcp', [((.035, .14, .03), (.88 + k * .095, 2.48, .755)) for k in range(14) if k % 7 not in (2, 6)], PRE(), v); caixa('ptt', (.5, .03, .32), (1.5, 2.56, 1.30), CAL(), (.2, 0, 0), .01, v); cil('bn', .20, .07, (1.5, 1.8, .50), VERE(), n=24, pai=v); cil('bn2', .03, .48, (1.5, 1.8, .24), PRE(), n=12, pai=v); _abajur((2.7, 2.6, 0), v, 1.5); _quadro((3.7, YS - .09, 1.65), .8, 1.0, '#E8604A', '#FFF0C8', v); almof('tap', (2.4, 1.5, .03), (1.9, 1.7, .03), C_(4), .01, pai=v); cil('vs', .20, .42, (3.9, 2.6, .21), C_(1), n=22, r2=.14, pai=v); r = rg(3); [tubo('fo', [(3.9, 2.6, .4), (3.9 + .12 * math.cos(a), 2.6 + .1 * math.sin(a), .8), (3.9 + .42 * math.cos(a), 2.6 + .3 * math.sin(a), 1.0 + .3 * r.random())], .03, mat('el_fo', '#4E9A4A', rug=.7), 8, v) for a in np.arange(0, 6.28, .8)]
    return v
import interior as INT, industria as IN
# ---------------------------------------------------------------- one floor of the building, the building
def _vao(pai):
    """shaft for one floor: walls, hall doors, rails, lamp"""
    c, k, cal, l = CONC(), CONC2(), CAL(), INOX2(); z0, z1 = -.28, 2.72; h = z1 - z0; zm = (z0 + z1) / 2
    for x, s in ((XE, -1), (XD, 1)): caixa('pt', (.08, YB + .25, h), (x + s * .04, (YB + .15) / 2, zm), TIJ(), pai=pai, bis=0, eixo=1); caixa('pc', (.13, YS + .05, h), (x + s * .145, YS / 2, zm), cal, pai=pai, bis=0)
    caixa('fe', (-.66 - XE, .15, h), ((XE - .66) / 2, YB + .075, zm), c, pai=pai, bis=0); caixa('fd', (XD - .66, .15, h), ((XD + .66) / 2, YB + .075, zm), c, pai=pai, bis=0); caixa('fv', (1.32, .15, z1 - 2.10), (0, YB + .075, (2.10 + z1) / 2), c, pai=pai, bis=0); caixa('fs', (1.32, .15, .28), (0, YB + .075, -.14), c, pai=pai, bis=0); caixa('sol', (1.40, .16, .07), (0, YB - .06, -.035), listrado(), pai=pai, bis=.01)
    for s in (-1, 1): caixa('fp', (.655, .04, 2.10), (s * .33, YB + .10, 1.05), INOX(), pai=pai, bis=.006); caixa('fpj', (.16, .02, .66), (s * .33, YB + .075, 1.32), mat('el_vid', '#FFE2A0', emi=1.6), pai=pai, bis=.01)
    caixa('jt', (XD - XE, .03, .05), ((XE + XD) / 2, YB - .01, z0 + .02), k, pai=pai, bis=0)
    for x in (-LX - .19, LX + .19): caixa('tri', (.04, .07, 3.0), (x, .85, zm), l, pai=pai, bis=0, eixo=2); caixa('sup', (.05, YB - .85, .08), (x, (YB + .85) / 2, 1.9), l, pai=pai, bis=0)
    for x in (XP - .56, XP + .56): caixa('tri', (.04, .07, 3.0), (x, .85, zm), l, pai=pai, bis=0, eixo=2); caixa('sup', (.05, YB - .85, .08), (x, (YB + .85) / 2, 1.2), l, pai=pai, bis=0)
    tubo('eld', [(-1.02, YB - .03, z0), (-1.02, YB - .03, z1)], .022, AMAE(), 8, pai); cil('lp', .085, .06, (-1.02, YB - .06, 2.35), mat('el_lp', '#FFE9B0', emi=5.), (PI / 2, 0, 0), 20, pai=pai); torno('lpa', [(.085, -.03), (.115, -.03), (.115, .04), (.085, .04)], (-1.02, YB - .06, 2.35), PRE(), (PI / 2, 0, 0), 20, pai=pai)
def _laje(pai):
    cal = CAL()
    for x0, x1 in ((XS0 - .2, XE - .20), (XD + .20, XS1 + .2)): caixa('lj', (x1 - x0, YS + .10, .28), ((x0 + x1) / 2, YS / 2, -.14), cal, pai=pai, bis=.01, eixo=0)
    for x in (XS0 - .10, XS1 + .10): caixa('ex', (.20, YS + .10, 3.0), (x, YS / 2, 1.22), TIJ(), pai=pai, bis=0, eixo=1)
def predio_e(ks, q0=0, q1=1, desce=None, salas=True, luz_vao=15., pula=(), abre=None):
    """floors ks of the cut-open building; floor k has its ground at z = 3 k. desce(q) = height of the whole building (moves past the car)"""
    v = vazio('predio_e'); base_ = vazio('m0', (0, 200, 0)); _vao(base_); lj = vazio('l0', (0, 200, 0)); _laje(lj); S_ = {}
    for k in ks:
        w = clona(base_, (0, 0, k * ANDAR), pai=v)
        if abre and k == abre[0]:   # hall doors of one floor slide open: abre = (floor, f(q) 0..1)
            for o in list(w.children):
                if o.name.startswith('fp'): P = tuple(o.location); sg = 1 if P[0] > 0 else -1; tomba(o, lambda q, P=P, sg=sg: ((P[0] + sg * .62 * abre[1](q), P[1] + .05, P[2]), (0, 0, 0)), q0, q1)
        if luz_vao: o = luz((-1.62, YB - .62, k * ANDAR + 2.25), luz_vao * .8, '#FFD9A0', .2); o.parent = v
        if salas:
            clona(lj, (0, 0, k * ANDAR), pai=v)
            for s in (-1, 1):
                i = (k * 5 + (2 if s > 0 else 0)) % 6
                if (k, s) in pula: continue
                if (i, s) not in S_: a = vazio('sp', (0, 200, 0)); sala(i, s, a); S_[i, s] = a
                clona(S_[i, s], (0, 0, k * ANDAR), pai=v)
    for r in [base_, lj] + list(S_.values()):
        for o in [r] + list(r.children_recursive):
            o.hide_render = True
            if o.type == 'LIGHT': o.data = o.data.copy(); o.data.energy = 0
    if desce: tomba(v, lambda q: ((0, 0, desce(q)), (0, 0, 0)), q0, q1)
    return v
# ---------------------------------------------------------------- machine room
def sapata(s, m, m2, pai):
    """brake shoe: curved pad (s = side) with its lining, centred on the drum axis"""
    for nome, r0, r1, mt, w in (('forro', .43, .475, m2, .17), ('corpo', .475, .57, m, .20)):
        A = np.linspace(-.95, .95, 16); V = [(s * r * math.cos(a), y, r * math.sin(a)) for y in (-w / 2, w / 2) for r in (r0, r1) for a in A]; n = 16; I = lambda j, k, i: j * 2 * n + k * n + i; F_ = []
        for i in range(n - 1): F_ += [(I(0, 0, i), I(0, 1, i), I(0, 1, i + 1), I(0, 0, i + 1)), (I(1, 0, i), I(1, 0, i + 1), I(1, 1, i + 1), I(1, 1, i)), (I(0, 1, i), I(1, 1, i), I(1, 1, i + 1), I(0, 1, i + 1)), (I(0, 0, i), I(0, 0, i + 1), I(1, 0, i + 1), I(1, 0, i))]
        for i in (0, n - 1): F_.append((I(0, 0, i), I(1, 0, i), I(1, 1, i), I(0, 1, i)))
        malha(nome, V, F_, mt, pai=pai)
def maquina(q0=0, q1=1, pai=None, gira=None, freio=lambda q: 0., mola_voa=None, garra=lambda q: 0., sala_=True, cabo=6., det=True):
    """big rope wheel with its brake (drum + two shoes) and the red rope brake. gira(q) radians, freio(q) 0 holds .. 1 open, garra(q) 0 open .. 1 bites. Floor at z = 0"""
    v = vazio('maq', (0, 0, 0), pai); X, Y, Z = RODA; vd = mat('el_vd', '#2E8E6E', rug=.45, esp=.6); am = AMAE(); az = mat('el_az', '#3A72C8', rug=.45, esp=.6); e = PRE(); ix = INOX()
    pv = vazio('eixo', RODA, v); torno('aro', [(.70, -.17), (.70, .17), (.99, .20), (1.00, .16), (.935, .13), (.925, .05), (.935, 0), (.925, -.05), (.935, -.13), (1.00, -.16), (.99, -.20), (.70, -.17)], (0, 0, 0), vd, (PI / 2, 0, 0), 72, pai=pv); torno('fil', [(.985, -.205), (1.012, -.20), (1.012, -.15), (.99, -.15)], (0, 0, 0), am, (PI / 2, 0, 0), 72, pai=pv); torno('fil', [(.985, .205), (1.012, .20), (1.012, .15), (.99, .15)], (0, 0, 0), am, (PI / 2, 0, 0), 72, pai=pv)
    for i in range(6): a = i * PI / 3; caixa('raio', (.62, .16, .15), (.42 * math.cos(a), 0, .42 * math.sin(a)), am if i == 0 else vd, (0, -a, 0), .03, pv, eixo=0)
    cil('cubo', .20, .50, (0, 0, 0), am, (PI / 2, 0, 0), 32, pai=pv, bis=.02); cil('veio', .075, 1.9, (0, .30, 0), ix, (PI / 2, 0, 0), 24, pai=pv)
    yd = .30 - Y; cil('tambor', .42, .24, (0, yd, 0), mat('el_tam', '#C8D0DC', rug=.25, met=.6, esp=.8), (PI / 2, 0, 0), 56, pai=pv, bis=.012); cil('tcapa', .30, .27, (0, yd, 0), INOX2(), (PI / 2, 0, 0), 48, pai=pv, bis=.012); [cil('pf', .03, .29, (.22 * math.cos(a), yd, .22 * math.sin(a)), LATE(), (PI / 2, 0, 0), 14, pai=pv) for a in np.arange(6) * PI / 3]; caixa('marca', (.09, .28, .16), (.35, yd, 0), VERE(), pai=pv, bis=.01)
    if gira: tomba(pv, lambda q: (RODA, (0, gira(q), 0)), q0, q1)
    m = aco_cabo()
    for i in range(4):
        y = Y + (i - 1.5) * .062; tubo('arco', [(X + (RR + .012) * math.cos(a), y, Z + (RR + .012) * math.sin(a)) for a in np.linspace(0, PI, 40)], .019, m, 8, v)
        if cabo: [cil('des', .019, Z + cabo, (X + s * (RR + .012), y, (Z - cabo) / 2), m, n=10, pai=v) for s in (-1, 1)]
    # frame
    for y in (1.32, 1.72): caixa('ped', (.42, .16, Z - .10), (X, y, (Z - .10) / 2), az, pai=v, bis=.03, eixo=2)
    almof('manc', (.50, .62, .34), (X, 1.52, Z), az, .08, pai=v); [caixa('vg', (3.3, .20, .22), (X, y, .11), e, pai=v, bis=.02, eixo=0) for y in (.02, 1.52)]; cil('motor', .46, .95, (X, 2.25, Z), az, (PI / 2, 0, 0), 40, pai=v, bis=.03); [torno('alet', [(.46, -.012), (.50, -.012), (.50, .012), (.46, .012)], (X, 1.95 + k * .10, Z), az, (PI / 2, 0, 0), 40, pai=v) for k in range(7)]
    # brake number one: two shoes on levers, closed by a spring
    for s in (-1, 1):
        b = vazio('alav', (X + s * .52, .30, .34), v); w = vazio('sap', (-s * .52, 0, Z - .34), b); sapata(s, az, mat('el_forro', '#8A5A3A', rug=.95), w); caixa('lev', (.11, .13, 2.05), (s * .10, 0, .98), az, pai=b, bis=.03, eixo=2); cil('piv', .07, .20, (0, 0, 0), LATE(), (PI / 2, 0, 0), 20, pai=b); caixa('lig', (.16, .10, .22), (s * .02, 0, Z - .34), az, pai=b, bis=.02); caixa('base', (.24, .26, .34), (X + s * .52, .30, .17), e, pai=v, bis=.02)
        tomba(b, lambda q, s=s: ((X + s * .52, .30, .34), (0, s * .17 * freio(q), 0)), q0, q1)
    zt = .34 + 1.90; mo = vazio('mola', (X, .30, zt), v); molinha((-.46, 0, 0), (.46, 0, 0), .085, 10, .020, am, mo); tubo('vara', [(-.60, 0, 0), (.60, 0, 0)], .022, ix, 10, mo); [cil('porca', .065, .06, (s * .70, 0, 0), LATE(), (0, PI / 2, 0), 6, pai=mo) for s in (-1, 1)]
    if mola_voa: tomba(mo, lambda q: mola_voa(q, (X, .30, zt)), q0, q1)
    # brake number two: red jaws round the ropes of the car (x = 0)
    vm = VERE(); zc = .72; xg = X + RR + .012
    for s in (-1, 1): g = vazio('garra', (xg + s * .30, Y, zc), v); almof('gc', (.26, .44, .58), (s * .03, 0, 0), vm, .035, pai=g); caixa('gf', (.05, .38, .50), (-s * .115, 0, 0), mat('el_forro', '#8A5A3A', rug=.95), pai=g, bis=.008); [cil('gp', .035, .03, (s * .03 + k * .07, -.225, j * .20), LATE(), (PI / 2, 0, 0), 6, pai=g) for k in (-1, 1) for j in (-1, 1)]; tomba(g, lambda q, s=s: ((xg + s * (.33 - .145 * garra(q)), Y, zc), (0, 0, 0)), q0, q1)
    for z in (zc - .20, zc + .20):
        for y in (Y - .17, Y + .17): tubo('guia', [(xg - .62, y, z), (xg + .62, y, z)], .024, ix, 10, v)
    for s in (-1, 1): caixa('gl', (.07, .52, .82), (xg + s * .62, Y, zc), e, pai=v, bis=.02); [molinha((xg + s * .58, y, zc + dz), (xg + s * .46, y, zc + dz), .055, 3, .012, am, v) for y in (Y - .17, Y + .17) for dz in (-.20, .20)]; caixa('gpe', (.10, .52, .36), (xg + s * .62, Y, .18), e, pai=v, bis=.02)
    if sala_:
        x0, x1, yb, h = -4.4, 2.9, 3.4, 3.35; tj = TIJ(); caixa('mf', (x1 - x0, .15, h), ((x0 + x1) / 2, yb, h / 2), tj, pai=v, bis=0, eixo=0); [caixa('ml', (.15, yb + 4, h), (x, (yb - 4) / 2, h / 2), tj, pai=v, bis=0, eixo=1) for x in (x0, x1)]; caixa('mp', (x1 - x0, yb + 4, .10), ((x0 + x1) / 2, (yb - 4) / 2, -.05), CONC(), pai=v, bis=0); caixa('mt', (x1 - x0, yb + 4, .12), ((x0 + x1) / 2, (yb - 4) / 2, h + .06), CONC2(), pai=v, bis=0)
        if det:
            _janela_m((-3.15, yb - .10, 2.05), v); [tubo('cano', [(x0 + .2, yb - .2, z), (x1 - .2, yb - .2, z)], r, c_, 12, v) for z, r, c_ in ((3.0, .07, vm), (2.82, .045, ix))]; tubo('cano', [(2.55, yb - .2, 0), (2.55, yb - .2, 3.0)], .07, vm, 12, v)
            almof('arm', (.95, .36, 1.7), (1.75, yb - .30, .95), mat('el_cinza', '#8A94A8', rug=.5, met=.2), .03, pai=v); [cil('led', .035, .02, (1.45 + k * .15, yb - .49, 1.58), mat('el_led%d' % k, c_, emi=2.5), (PI / 2, 0, 0), 14, pai=v) for k, c_ in enumerate(('#4AE06A', '#FFC23A', '#FF4A3A'))]; [cil('mos', .11, .03, (1.5 + k * .48, yb - .49, 1.25), CAL(), (PI / 2, 0, 0), 24, pai=v) for k in range(2)]; caixa('perigo', (.8, .02, .10), (1.75, yb - .49, .25), listrado(), pai=v, bis=0)
            tubo('fio', [(X + 1.2, .8, 3.35), (X + 1.2, .8, 2.98)], .014, e, 6, v); cil('cup', .24, .16, (X + 1.2, .8, 2.90), vd, n=28, r2=.06, pai=v); esfera('lam', .075, (X + 1.2, .8, 2.82), mat('el_lam', '#FFF0C0', emi=6.), v, 16); torno('bal', [(.001, 0), (.15, 0), (.19, .32), (.175, .32), (.14, .02)], (-3.3, .6, 0), ix, n=28, pai=v); tubo('esf', [(-3.2, .55, .1), (-3.75, 1.1, 1.55)], .022, NOG(), 8, v); [N.caixote((-3.5 + .1 * k, 2.4 - k * .1, .5 * k), (.7, .55, .5), .15 * k) .__setattr__('parent', v) if False else None for k in range(2)]
        for P, w, c_ in (((X + 1.2, .3, 2.6), 60, '#FFE0B0'), ((X - 1.2, -1.6, 2.4), 55, '#FFF0DC'), ((1.6, -1.2, 1.4), 26, '#9CB8FF'), ((-3.0, 2.2, 2.0), 18, '#C88AE0')): o = luz(P, w, c_, .5); o.parent = v
    return v
def _janela_m(p, pai):
    v = vazio('janm', p, pai); s = No('el_poente'); X = s.sep(s.tc.outputs['Object']); c = s.mi(s.fx(X[2], -.6, .0), '#FFB45A', '#E0608A'); c = s.mi(s.fx(X[2], .0, .6), c, '#5A3EA0'); s.l.new(c, s.b.inputs['Emission Color']); s.b.inputs['Emission Strength'].default_value = 1.2; m = s.fim(c, .5, .1); caixa('v', (1.2, .02, 1.3), (0, 0, 0), m, pai=v, bis=0); [caixa('b', (1.34, .10, .09), (0, -.02, k * .67), CAL(), pai=v, bis=.01) for k in (-1, 1)]; [caixa('b', (.09, .10, 1.4), (k * .63, -.02, 0), CAL(), pai=v, bis=.01) for k in (-1, 1)]; [caixa('b', (.05, .07, 1.3), (k * .21, -.02, 0), PRE(), pai=v, bis=0) for k in (-1, 1)]; [caixa('b', (1.2, .07, .05), (0, -.02, k * .22), PRE(), pai=v, bis=0) for k in (-1, 1)]
def topo_e(q0=0, q1=1, casa=True, **k):
    """roof of the building: slab with rope holes, machine room, parapet, water tank, antenna"""
    cal = CAL(); c = CONC(); z = TETO; v = vazio('topo', (0, 0, z)); caixa('lj', (XS1 - XS0 + .4, YS + .1, .40), ((XS0 + XS1) / 2, YS / 2, .20), cal, pai=v, bis=.02, eixo=0); caixa('sob', (XD - XE, YB, .06), ((XE + XD) / 2, YB / 2, -.02), listrado('el_perigo2', 2.6), pai=v, bis=0); w = vazio('m', (0, 0, .40), v)
    if casa:
        maquina(q0, q1, w, sala_=False, cabo=1.6, **k); caixa('cf', (6.0, .15, 3.3), (-.7, YS - .05, 1.65), TIJ(), pai=w, bis=0, eixo=0); [caixa('cl', (.18, YS, 3.3), (x, YS / 2, 1.65), TIJ(), pai=w, bis=0, eixo=1) for x in (-3.7, 2.3)]; caixa('ct', (6.5, YS + .4, .20), (-.7, YS / 2, 3.38), cal, pai=w, bis=.03, eixo=0)
        for P, e in (((-2.2, -.9, 2.6), 60), ((1.2, -.6, 2.2), 45)): o = luz(P, e, '#FFE2B4', .5); o.parent = w
    for x0, x1 in ((XS0 - .2, -3.8), (2.4, XS1 + .2)): caixa('pa', (x1 - x0, .16, .55), ((x0 + x1) / 2, YS - .02, .66), TIJ(), pai=v, bis=0, eixo=0)
    t = vazio('tq', (-5.9, 1.6, .4), v); [tubo('p', [(sx * .62, sy * .62, 0), (sx * .5, sy * .5, 1.5)], .06, PRE(), 8, t) for sx in (-1, 1) for sy in (-1, 1)]; cil('tn', .85, 1.7, (0, 0, 2.35), MAD('#A8683E'), n=30, pai=t); [torno('ar', [(.85, -.03), (.88, -.03), (.88, .03), (.85, .03)], (0, 0, z_), PRE(), n=30, pai=t) for z_ in (1.7, 2.35, 3.0)]; cil('cn', .95, .7, (0, 0, 3.55), mat('el_zin', '#5E6E8E', rug=.5, met=.3), n=30, r2=.02, pai=t); tubo('ant', [(4.6, 1.5, .4), (4.6, 1.5, 5.4)], .05, INOX2(), 8, v); [tubo('an', [(4.6 - w_, 1.5, z_), (4.6 + w_, 1.5, z_)], .025, INOX2(), 6, v) for w_, z_ in ((.7, 4.9), (.5, 4.3), (.3, 3.7))]; esfera('luzv', .11, (4.6, 1.5, 5.5), mat('el_lv', '#FF4A3A', emi=6.), v, 14)
    return v
def bexiga(p, cor, pai=None, s=1., q0=0, q1=1, seed=0):
    """party balloon on a string"""
    v = vazio('bex', p, pai); v.scale = (s,) * 3; m = mat('bex' + cor, cor, rug=.18, esp=.8, emi=.10); torno('b', [(.001, -.20), (.07, -.16), (.14, -.07), (.17, .04), (.155, .13), (.09, .20), (.001, .225)], (0, 0, 0), m, n=28, pai=v); cil('n', .025, .03, (0, 0, -.21), m, n=10, r2=.008, pai=v); tubo('f', [(0, 0, -.22), (.02, .01, -.5), (-.02, 0, -.8), (0, 0, -1.1)], .005, CAL(), 6, v); tomba(v, lambda q: (tuple(np.array(p) + [0, 0, .03 * math.sin(q * .07 + seed)]), (.05 * math.sin(q * .05 + seed), .07 * math.sin(q * .06 + seed * 2), 0)), q0, q1); return v
def presente(p, d, cor, fita, rot=0., pai=None):
    v = vazio('pres', p, pai); v.rotation_euler = (0, 0, rot); caixa('c', d, (0, 0, d[2] / 2), mat('pr' + cor, cor, rug=.5), pai=v, bis=.012); f = mat('pf' + fita, fita, rug=.4); caixa('f', (d[0] * .18, d[1] + .012, d[2] + .012), (0, 0, d[2] / 2), f, pai=v, bis=0); caixa('f', (d[0] + .012, d[1] * .18, d[2] + .012), (0, 0, d[2] / 2), f, pai=v, bis=0); [torno('l', [(.03, -.02), (.06, -.02), (.06, .02), (.03, .02), (.03, -.02)], (s * .055, 0, d[2] + .05), f, (PI / 2, 0, 0), 16, pai=v) for s in (-1, 1)]; return v
def saguao(q0=0, q1=1, dial=None):
    """art deco lobby: brass doors, half-round floor dial (dial(q) 0 = left .. 1 = right), marble, party. Doors at y = 0, lens stands at -y"""
    l = LATE(); vd = mtex_('el_marv', 'marmore', (.45, .45), rug=.25, esp=.7, tinta='#4AA898', cor_mul=1.05); mb = mtex_('el_marb', 'marmore', (.5, .5), rug=.3, esp=.6, tinta='#FFF0DC', cor_mul=1.02); caixa('ch', (12, 9, .1), (0, -4, -.05), mtex_('el_pisoS', 'marmore_x', (.33, .33), rug=.2, esp=.7), bis=0, eixo=0)
    [caixa('pw', (4.8, .2, 7), (s * 3.15, .12, 3.5), mb, bis=0) for s in (-1, 1)]; caixa('pv', (1.5, .2, 5), (0, .12, 4.6), mb, bis=0); [caixa('lb', (4.7, .06, 1.1), (s * 3.2, 0, .55), vd, bis=.01) for s in (-1, 1)]; [caixa('lf', (4.7, .08, .06), (s * 3.2, -.01, 1.12), l, bis=.01, eixo=0) for s in (-1, 1)]
    for s in (-1, 1): caixa('um', (.22, .34, 2.4), (s * .86, -.04, 1.2), vd, bis=.02); caixa('ul', (.05, .38, 2.4), (s * .74, -.04, 1.2), l, bis=.01, eixo=2); caixa('fl', (.70, .04, 2.12), (s * .355, .06, 1.06), l, bis=.008); [caixa('fd', (.03, .05, 1.8), (s * (.355 + k * .12), .045, 1.06), mat('el_bronze', '#A8682E', rug=.4, met=.4), bis=.006) for k in (-2, -1, 0, 1, 2)]
    caixa('uv', (1.94, .36, .30), (0, -.04, 2.38), vd, bis=.02); caixa('uf', (2.0, .40, .05), (0, -.04, 2.24), l, bis=.01, eixo=0); A = np.linspace(0, PI, 40); D_ = vazio('dial', (0, -.10, 2.62)); malha('dm', [(0, 0, 0)] + [(.72 * math.cos(a), 0, .72 * math.sin(a)) for a in A], [(0, i + 2, i + 1) for i in range(39)], CAL(), pai=D_); tubo('da', [(.74 * math.cos(a), -.01, .74 * math.sin(a)) for a in A], .045, l, 10, D_); tubo('dl', [(-.76, -.01, 0), (.76, -.01, 0)], .045, l, 10, D_); [caixa('dt', (.10 if i % 2 == 0 else .06, .02, .018), (.62 * math.cos(a), -.01, .62 * math.sin(a)), PRE(), (0, -a, 0), 0, D_) for i, a in enumerate(np.linspace(.12, PI - .12, 11))]; h = vazio('pont', (0, -.05, .03), D_); caixa('ph', (.58, .02, .045), (.27, 0, 0), VERE(), pai=h, bis=.006); malha('pt', [(.55, -.012, -.055), (.70, -.012, 0), (.55, -.012, .055)], [(0, 1, 2)], VERE(), pai=h); cil('pc', .07, .05, (0, -.01, 0), l, (PI / 2, 0, 0), 24, pai=h)
    if dial: tomba(h, lambda q: ((0, -.05, .03), (0, -(PI - .12 - (PI - .24) * dial(q)), 0)), q0, q1)
    for s in (-1, 1): [torno('ap', [(.001, 0), (.10, .02), (.17, .22), (.19, .24), (.17, .24), (.10, .05)], (s * 1.75, -.10, 2.1), mat('el_arand', '#FFE0A0', emi=1.6), n=24)]; luz((s * 1.75, -.55, 2.5), 26, '#FFD9A0', .3)
    for s in (-1, 1): torno('vp', [(.001, 0), (.20, 0), (.27, .40), (.29, .42), (.26, .42), (.001, .38)], (s * 2.55, -.45, 0), l, n=28); r = rg(5 + s); [tubo('fo', [(s * 2.55, -.45, .4), (s * 2.55 + .15 * math.cos(a), -.45 + .12 * math.sin(a), 1.1), (s * 2.55 + .55 * math.cos(a), -.45 + .35 * math.sin(a), 1.35 + .45 * r.random())], .035, mat('el_fo', '#4E9A4A', rug=.7), 8) for a in np.arange(0, 6.28, .62)]
    luz((0, -3.2, 3.4), 120, '#FFF0DC', .8); luz((-2.4, -2.6, 2.2), 40, '#FFB8D0', .6); luz((2.6, -2.4, 2.2), 40, '#B8D8FF', .6); mundo('ceu4_por', amb='#C8A8E8', forca=.55, rot=0, chao='#C89A7A')
# ---------------------------------------------------------------- the park with the seesaw
GANG = dict(p=(0, 0, .62), L=1.95)
def gangorra(ang, q0, q1, p=GANG['p']):
    """seesaw along x; ang(q) in radians, positive = right end up"""
    vm, am, az = VERE(), AMAE(), mat('el_az', '#3A72C8', rug=.45, esp=.6); L = GANG['L']; [tubo('pe', [(p[0], s * .34, 0), (p[0], s * .10, p[2])], .05, az, 12) for s in (-1, 1)]; [tubo('pe', [(p[0] + k * .42, s * .34, 0), (p[0], s * .10, p[2])], .04, az, 12) for s in (-1, 1) for k in (-1, 1)]; cil('ei', .07, .36, p, am, (PI / 2, 0, 0), 20); v = vazio('tab', p); caixa('tb', (2 * L, .30, .07), (0, 0, .05), mtex_('el_tab', 'tabuado9', (.5, .5), alt='tabuado9_alt', fb=.4, rug=.6, esp=.4, tinta='#FF8A6A', cor_mul=1.6), pai=v, bis=.03, eixo=0)
    for s in (-1, 1): almof('as', (.46, .36, .06), (s * (L - .26), 0, .11), am, .03, pai=v); tubo('al', [(s * (L - .62), -.18, .08), (s * (L - .62), -.18, .42), (s * (L - .62), .18, .42), (s * (L - .62), .18, .08)], .025, az, 10, v)
    tomba(v, lambda q: (p, (0, -ang(q), 0)), q0, q1); return v
def parque(giro=60, cx=(0, 0)):
    """sunny playground: grass, sand, slide, swing frame, trees, fence, bench"""
    ceu(giro); terreno(lambda X, Y: .5 * np.clip((np.hypot(X, Y) - 16) / 20, 0, 1) * np.sin(X * .12 + 1) + 0 * X, foco=(0, 2.)); longe(-3); mata(46, 170, 0, 5, .25, 2.9, c=(0, 0)); a = [(3.3 * math.cos(t) * (1 + .05 * math.sin(3 * t)), 1.9 * math.sin(t) * (1 + .06 * math.cos(4 * t)) + .3, .015) for t in np.linspace(0, 2 * PI, 60, endpoint=False)]; malha('areia', a, [tuple(range(60))], mtex_('el_areia', 'areia2', (.4, .4), rug=1., tinta='#FFF0D0', cor_mul=1.25), [(x * .5, y * .5) for x, y, _ in a]); tufos((-7, 7, -3.6, -1.9), 120, 4); tufos((-9, 9, 2.6, 9), 260, 5); 
    e = vazio('esc', (-4.6, 6.5, 0)); vm, am, az = VERE(), AMAE(), mat('el_az', '#3A72C8', rug=.45, esp=.6); [tubo('ep', [(x, y, 0), (x, y, 2.9)], .06, az, 10, e) for x in (-.5, .5) for y in (-.5, .5)]; caixa('epl', (1.2, 1.2, .08), (0, 0, 1.75), am, pai=e, bis=.02); torno('tel', [(1.0, 2.8), (.001, 3.7)], (0, 0, 0), vm, n=4, pai=e, liso=False); varre('esco', [(-.40, .22), (-.36, 0), (.36, 0), (.40, .22), (.44, .22), (.40, -.05), (-.40, -.05), (-.44, .22)], [((.6 + 2.6 * t, 0, 1.75 - 1.6 * lisa(t) + .02), (0, 1, 0)) for t in np.linspace(0, 1, 14)], mat('el_lj', '#F28A2E', rug=.35, esp=.6), pai=e)
    b = vazio('bal', (4.7, 8.0, 0)); [tubo('bp', [(x, -.8, 0), (x, 0, 2.6), (x, .8, 0)], .06, vm, 10, b) for x in (-1.6, 1.6)]; tubo('bt', [(-1.6, 0, 2.6), (1.6, 0, 2.6)], .06, vm, 10, b); [(tubo('bc', [(x + s * .22, 0, 2.6), (x + s * .22, .1, .55)], .015, PRE(), 6, b), caixa('ba', (.50, .22, .05), (x, .1, .53), am, pai=b, bis=.01)) for x in (-.7, .7) for s in (-1, 1)]; N.arvore((-7.6, 10.5, 0), 1.7, 3); N.arvore((8.4, 11.5, 0), 1.8, 5); N.arvore((1.6, 15, 0), 1.6, 7)
# ---------------------------------------------------------------- the city at dusk round the building
def cidade_e(seed=3):
    r = rg(seed); T_ = (('arranha', '#8A7AB8'), ('arranha2', '#9A6A90'), ('arranha', '#6A6AA8'), ('arranha2', '#7A5A88')); 
    for i in range(34):
        a = r.uniform(.10, 3.04); d = r.uniform(48, 190); x, y = d * math.cos(a), 14 + d * math.sin(a) * .9; w = r.uniform(12, 22); h = r.uniform(18, 58) * (1 if d < 100 else 1.25); t = T_[i % 4]; IN.predio((x, y, 0), w, w * .8, h, t[0], t[1], int(r.integers(0, 5)))
    caixa('rua', (900, 700, .2), (0, 300, -.45), mtex_('el_rua', 'paver', (.12, .12), rug=.9, tinta='#8A7AA8', cor_mul=.9), bis=0); caixa('calc', (30, 12, .3), (-.6, 1.5, -.30), mtex_('el_calc', 'paver', (.4, .4), rug=.9, tinta='#D8C8D8', cor_mul=1.1), bis=.02)
