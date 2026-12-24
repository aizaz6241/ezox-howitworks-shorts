# aviao3d.py : inside and outside of a big twin-aisle plane: seats, overhead bins, closet door with keypad, hidden bedroom above the ceiling, whole plane cut open, clouds
from carro3d import *
from carro3d import _loft
from aviao_medidas import *
PI = math.pi
CR = lambda: mat('pl_creme', '#F6EFE4', rug=.55, esp=.35)
CR2 = lambda: mat('pl_creme2', '#DDD0C0', rug=.6, esp=.3)
BR_ = lambda: mat('pl_branco', '#FBF7F0', rug=.5, esp=.35)
def _liso(nome, a, b, rug=.5):
    """clean cabin plastic: one soft tone, faint dirt only in the corners"""
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); n = s.ru(s.tc.outputs['Object'], .8, 3, .5); c = s.mi(s.fx(n, .3, .7), a, b); ao = s.n.new('ShaderNodeAmbientOcclusion'); ao.samples = 3; ao.inputs['Distance'].default_value = .22; c = s.mi(s.fx(ao.outputs['AO'], .85, .25, 0, .45), c, '#8A6A72'); return s.fim(c, rug, .3)
LISO = lambda: _liso('pl_liso', '#F3ECE4', '#FBF6F0'); LISO2 = lambda: _liso('pl_liso2', '#EADFD6', '#F4EAE0')
MET = lambda: mat('robo_aco', '#98A2B0', rug=.3, met=.8, esp=.7)
ESC_ = lambda: mat('pl_escuro', '#2E2A3A', rug=.6)
def almof(nome, d, p, m, r=.07, rot=(0, 0, 0), pai=None):
    """soft box (cushion)"""
    o = caixa(nome, d, p, m, rot, 0, pai); b = o.modifiers.new('b', 'BEVEL'); b.width = min(r, min(d) * .48); b.segments = 5; b.limit_method = 'NONE'; o.data.polygons.foreach_set('use_smooth', np.ones(len(o.data.polygons), bool)); return o
def clona(raiz, p, esc=None, rot=None, pai=None):
    """copy of a whole piece that shares its meshes"""
    v = raiz.copy(); v.location = p; liga(v, pai)
    if esc: v.scale = esc
    if rot: v.rotation_euler = rot
    def desce(a, b):
        for f in a.children: g = f.copy(); liga(g, b); desce(f, g)
    desce(raiz, v); return v
TEC = ('#35A0B4', '#2A8498')
def tecido(nome, a, b):
    s = No(nome); v = s.tc.outputs['Object']; n = s.ru(v, 60., 3, .7); g = s.ru(v, 3., 4, .6); c = s.mi(s.fx(n, .35, .65), a, b); c = s.mi(s.fx(g, .60, .75, 0, .25), c, '#8CC8D0'); s.relevo(n, .35, .006); s.b.inputs['Sheen Weight'].default_value = .3; return s.fim(c, .9, .15)
def assento(p=(0, 0, 0), pai=None):
    """plane seat, passenger looks to -y; origin on the floor under the cushion"""
    v = vazio('assento', p, pai); t = tecido('tec_s', *TEC); t2 = tecido('tec_s2', '#226E84', '#1C5A6E'); c = CR2(); e = ESC_(); br = BR_()
    almof('ass', (.62, .58, .17), (0, -.02, .46), t, .07, (.06, 0, 0), v); almof('ass2', (.60, .10, .16), (0, -.30, .44), t2, .045, (0, 0, 0), v); b = vazio('enc', (0, .25, .50), v); b.rotation_euler = (-.12, 0, 0); almof('enc', (.62, .15, .84), (0, 0, .40), t, .07, pai=b); almof('lomb', (.44, .10, .30), (0, -.055, .22), t2, .05, pai=b); almof('cab', (.52, .13, .24), (0, -.045, .70), t2, .06, pai=b); almof('pano', (.42, .15, .20), (0, -.05, .735), br, .05, pai=b)
    almof('casca', (.64, .06, .84), (0, .085, .40), c, .03, pai=b); caixa('tela', (.36, .02, .22), (0, .122, .62), mat('pl_tela', '#1A2236', rug=.15, esp=.7), pai=b, bis=.01); almof('mesa', (.44, .03, .26), (0, .128, .36), CR(), .014, pai=b); almof('bolso', (.50, .05, .20), (0, .13, .12), t2, .02, pai=b); caixa('trava', (.08, .02, .03), (0, .148, .505), e, pai=b, bis=.005)
    for s in (-1, 1): almof('brc', (.075, .50, .055), (s * .345, -.02, .70), e, .025, pai=v); almof('brl', (.055, .34, .24), (s * .345, .02, .56), c, .02, pai=v)
    [tubo('pe', [(s * .22, -.18, 0), (s * .22, -.10, .38)], .025, MET(), 8, v) for s in (-1, 1)]; [tubo('pe', [(s * .22, .22, 0), (s * .22, .10, .38)], .025, MET(), 8, v) for s in (-1, 1)]; caixa('viga', (.60, .06, .05), (0, 0, .36), MET(), pai=v, bis=.01); return v
def ceu_jan():
    """dusk outside the windows"""
    s = No('ceu_jan'); X = s.sep(s.tc.outputs['Object']); n = s.ru(s.tc.outputs['Object'], (1., 3., 9.), 4, .6); d = s.ma('ADD', X[2], s.ma('MULTIPLY', s.ma('SUBTRACT', n, .5), .10)); c = s.mi(s.fx(d, -.17, -.02), '#FFC670', '#F2788A'); c = s.mi(s.fx(d, .0, .17), c, '#7A4AA8'); s.l.new(c, s.b.inputs['Emission Color']); s.b.inputs['Emission Strength'].default_value = 1.5; return s.fim(c, .5, .1)
def janela(p, pai=None, sg=1, persiana=0.):
    """oval cabin window on the left wall (sg = 1 looks to +x)"""
    v = vazio('janela', p, pai); a = np.linspace(0, 2 * np.pi, 40, endpoint=False); f = lambda ry, rz, x: np.c_[np.full(40, x), np.sign(np.cos(a)) * np.abs(np.cos(a)) ** .72 * ry, np.sign(np.sin(a)) * np.abs(np.sin(a)) ** .72 * rz]
    _loft('mold_j', [f(.215, .285, 0), f(.215, .285, .035), f(.185, .255, .05), f(.150, .215, .03), f(.140, .205, -.03)], BR_(), v); o = malha('vista', f(.150, .215, -.02), [tuple(range(40))], ceu_jan(), pai=v)
    if persiana: almof('pers', (.02, .27, .41 * persiana), (.0, 0, .205 - .205 * persiana), CR2(), .008, pai=v)
    v.scale = (sg, 1, 1); return v
PB = [(-.80, 2.38), (-.62, 2.27), (-.545, 2.10), (-.575, 1.93), (-.70, 1.80)]      # curved bin door: x, z
def porta_bin(p=(0, 0, 0), pai=None, comp=.985, alca=True):
    """curved overhead bin door, hinge on top (origin = hinge). Returns the pivot"""
    v = vazio('porta_b', p, pai); C = catm([(a - PB[0][0], b - PB[0][1]) for a, b in PB], 22); h = comp / 2; ys = (-h, -h + .02, h - .02, h);  V = [(x - (.02 if abs(y) == h else 0), y, z) for y in ys for x, z in C]; n = len(C); I = np.arange(4 * n).reshape(4, n); m = LISO(); o = malha('ptb', V, np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4), m, liso=True, pai=v); s_ = o.modifiers.new('e', 'SOLIDIFY'); s_.thickness = .03
    x0, z0 = PB[3][0] - PB[0][0], PB[3][1] - PB[0][1]
    if alca: almof('alc0', (.03, .24, .095), (x0 + .012, 0, z0 + .005), ESC_(), .014, (0, .30, 0), v); almof('alc1', (.035, .17, .045), (x0 + .035, 0, z0 + .012), MET(), .014, (0, .30, 0), v)
    return v
def corpo_bin(p, pai=None, comp=1., fundo=True):
    """bin box: bottom, sides, back"""
    v = vazio('bin', p, pai); m = LISO2(); i = mat('pl_dentro', '#C9BCAE', rug=.8); h = comp / 2
    if fundo: caixa('btop', (1.35, comp, .03), (-1.45, 0, 2.395), m, bis=0, pai=v); caixa('bfun', (1.42, comp, .05), (-1.42, 0, 1.775), m, (0, .02, 0), bis=.008, pai=v)
    P = [(-.80, 2.38), (-.64, 2.26), (-.575, 2.10), (-.60, 1.94), (-.72, 1.80), (-2.10, 1.76), (-2.10, 2.38)]
    for s in (-1, 1): malha('blad', [(x, s * h * .995, z) for x, z in P], [tuple(range(7))], i, pai=v)
    malha('btras', [(-1.75, y, z) for y in (-h, h) for z in (1.78, 2.38)], [(0, 1, 3, 2)], i, pai=v); return v
def psu(p, pai=None, chama=False):
    """panel over the seats: reading lamps, air nozzles, call button"""
    v = vazio('psu', p, pai); almof('ps', (.92, .30, .045), (0, 0, 0), BR_(), .02, pai=v); g = mat('pl_lamp', '#FFF0CC', emi=3.); [cil('lp', .032, .02, (x, .04, -.024), g, n=18, pai=v) for x in (-.30, .10)]; [cil('ar', .035, .04, (x, -.06, -.026), ESC_(), n=16, pai=v) for x in (-.18, .22)]
    b = almof('btn', (.10, .10, .02), (.36, 0, -.026), mat('pl_btn', '#C8D4E2', rug=.4), .01, pai=v); return v
def carpete():
    s = No('carpete'); v = s.tc.outputs['Object']; n = s.ru(v, 45., 3, .7); g = s.ru(v, (2.2, 2.2, 2.2), 2, .4); c = s.mi(s.fx(n, .35, .65), '#46548E', '#36427A'); g2 = s.ru(v, 7., 2, .4); c = s.mi(s.fx(g2, .58, .62, 0, .75), c, '#6270B4'); c = s.mi(s.fx(g2, .70, .73, 0, .85), c, '#D89A62'); s.relevo(n, .5, .008); return s.fim(c, .97, .1)
def laminado(nome='lam', a='#3A98A8', b='#48AEBC'):
    s = No(nome); v = s.tc.outputs['Object']; n = s.ru(v, (18., 18., 1.2), 4, .6); c = s.mi(s.fx(n, .3, .7), a, b); return s.fim(c, .45, .4)
def cabides(p, pai=None):
    """coats on a rail inside the closet"""
    v = vazio('cab', p, pai); tubo('var', [(-.45, 0, 1.62), (.45, 0, 1.62)], .018, MET(), 10, v)
    for i, (x, c) in enumerate(((-.27, '#B8402E'), (-.10, '#3E5E9A'), (.08, '#C8A05A'), (.25, '#5A4A6E'))): tubo('gc', [(x, 0, 1.62), (x, 0, 1.55)], .008, MET(), 6, v); o = varrido('cas', [(0., 0, .03, .03), (.05, -.02, .13, .06), (.25, 0, .15, .075), (.55, 0, .16, .085), (.95, 0, .18, .09), (.97, 0, .02, .02)], mat('cas%d' % i, c, rug=.9), 30, 18, v); o.rotation_euler = (0, PI / 2, 0); o.location = (x, 0, 1.55); o.scale = (1, .75, 1)
    return v
def teclado(p, pai=None, s=1.):
    """keypad with lit buttons"""
    v = vazio('tecl', p, pai); v.scale = (s,) * 3; almof('tc', (.20, .05, .32), (0, 0, 0), ESC_(), .02, pai=v); caixa('vis', (.15, .02, .055), (0, -.025, .105), mat('pl_vis', '#FF5A3A', emi=1.6), pai=v, bis=.004); b = mat('pl_tec', '#F2EBDD', rug=.4, emi=.35); [almof('t', (.040, .022, .036), ((i - 1) * .052, -.028, .045 - j * .049), b, .008, pai=v) for i in range(3) for j in range(4)]; return v
def parede_fundo(abre=None, q0=0, q1=1, cor=('#3A98A8', '#48AEBC'), casacos=True, x1=6.2):
    """back wall with the closet door at x = 0 (hinge on the left, opens towards the cabin). abre(q) = angle"""
    lm = laminado('lam', *cor); c = CR(); y = YP; caixa('pf1', (1.75, .10, 2.7), (-1.32, y + .05, 1.3), lm, bis=.01); caixa('pf2', (x1 - .44, .10, 2.7), ((x1 + .44) / 2, y + .05, 1.3), lm, bis=.01); caixa('pf3', (.90, .10, .62), (0, y + .05, 2.33), lm, bis=.01)
    [caixa('bat', (.07, .16, 2.05), (s * .455, y + .02, 1.0), c, bis=.015) for s in (-1, 1)]; caixa('bat2', (.98, .16, .07), (0, y + .02, 2.03), c, bis=.015); e = mat('pl_breu', '#1A1622', rug=1.)
    caixa('dtr', (1.1, .04, 2.4), (0, y + 1.15, 1.2), e, bis=0); [caixa('dl', (.04, 1.1, 2.4), (s * .55, y + .62, 1.2), e, bis=0) for s in (-1, 1)]; caixa('dt', (1.1, 1.1, .04), (0, y + .62, 2.1), e, bis=0)
    if casacos: cabides((0, y + .80, .12))
    d = vazio('porta_ar', (-.41, y - .02, 0)); pn = almof('ptc', (.82, .055, 1.96), (.41, 0, .99), c, .02, pai=d); almof('ptm', (.66, .02, .78), (.41, -.028, 1.45), CR2(), .01, pai=d); almof('ptm2', (.66, .02, .62), (.41, -.028, .55), CR2(), .01, pai=d); almof('plq', (.44, .03, .17), (.41, -.042, 1.62), BR_(), .012, pai=d); cil('mc', .035, .06, (.73, -.05, 1.02), MET(), (PI / 2, 0, 0), 18, pai=d); almof('mac', (.17, .035, .04), (.67, -.085, 1.02), MET(), .015, pai=d)
    if abre: tomba(d, lambda q: ((-.41, y - .02, 0), (0, 0, -abre(q))), q0, q1)
    teclado((.60, y - .02, 1.22)); caixa('avis', (.34, .03, .13), (0, y - .06, 2.18), mat('pl_avis', '#2E9A5A', emi=.8), bis=.02); return d
def cabine(filas=range(0, 9), y0=-9., y1=YP, esq=True, meio=True, dir_=True, teto=True, sem_alca=(0,), aberta=None, sem_meio=(), sem_esq=(), q0=0, q1=1, luzes=1., longe_=True, corte=None):
    """the cabin. aberta(q) = opening angle of the bin without handle; sem_meio / sem_esq = rows left out so the lens can stand there"""
    L_ = y1 - y0; ym = (y0 + y1) / 2; c = LISO2(); xr = 2 * MEIO; wa, wb = (-2.33, corte) if corte else (-2.33, 6.27); caixa('chao_c', (wb - wa, L_, .2), ((wa + wb) / 2, ym, -.1), carpete(), bis=0); fx_ = mat('pl_faixa', '#FFE7B0', emi=1.3); fr = mat('pl_roxo', '#A88AFF', emi=1.2)
    [caixa('gui', (.014, L_, .010), (x, ym, .005), mat('pl_gui', '#FFD98A', emi=.55), bis=0) for x in ((-.44,) if corte else (-.44, .44, xr - .44, xr + .44))]
    A0 = assento((XA, 50, 0))
    for k in filas:
        y = FILA(k)
        if esq and k not in sem_esq: [clona(A0, (x, y, 0)) for x in (XA, XB)]
        if meio and k not in sem_meio: [clona(A0, (x, y, 0)) for x in XC]
        if dir_ and longe_: [clona(A0, (xr - x, y, 0)) for x in (XA, XB)]
    nb = [k for k in range(-1, 14) if FILA(k) - .1 - .5 > y0 - .6 and FILA(k) - .1 + .5 < y1 + .6]; J0 = janela((-2.10, 50, 1.12)); piv = None
    for sg, x0 in ((1, 0.), (-1, xr)):
        if (sg == 1 and not esq) or (sg == -1 and not dir_): continue
        P = [(-2.14, 0), (-2.17, .4), (-2.17, .9), (-2.13, 1.4), (-2.05, 1.80)]; V = [(x0 + sg * x, y, z) for y in (y0, y1) for x, z in catm(P, 14)]; malha('par_c', V, [(i, i + 1, 15 + i, 14 + i) for i in range(13)], c, liso=True); caixa('rodap', (.05, L_, .20), (x0 - sg * 2.12, ym, .10), CR2(), bis=.01)
        for y in np.arange(y0 + .3, y1 - .1, .80): j = clona(J0, (x0 - sg * 2.155, y, 1.13), (sg, 1, 1))
    B0 = corpo_bin((0, 50, 0)); D0 = porta_bin((0, 50, 0)); D1 = porta_bin((0, 50, 0), alca=False); S0 = psu((0, 50, 0)); lados = ([(1, 0.)] if esq else []) + ([(-1, xr)] if dir_ and longe_ else []) + ([(-1, 0.), (1, xr)] if meio else [])
    for sg, x0 in lados:
        for k in nb:
            y = FILA(k) - .1; w = vazio('mod', (x0, y, 0)); w.scale = (sg, 1, 1); clona(B0, (0, 0, 0), pai=w); sa = k in sem_alca and sg == 1 and x0 == 0; d = clona(D1 if sa else D0, (PB[0][0], 0, PB[0][1]), pai=w)
            if sa: piv = d
            if k in filas: clona(S0, (-1.04, .05, 1.735), pai=w)
    if piv and aberta: tomba(piv, lambda q: ((PB[0][0], 0, PB[0][1]), (0, -aberta(q), 0)), q0, q1)
    if teto:
        for xa in ((0., xr) if meio or dir_ else (0.,)):
            X = np.linspace(-.80, .80, 13); V = [(xa + x, y, 2.40 + .16 * (1 - (x / .80) ** 2) ** .5) for y in (y0, y1) for x in X]; malha('teto_c', V, [(i, i + 1, 14 + i, 13 + i) for i in range(12)], LISO(), liso=True); [caixa('lt', (.05, L_, .03), (xa + s * .74, ym, 2.415), fx_ if s < 0 else fr, bis=0) for s in (-1, 1)]
        if meio: caixa('teto_m', (2.6, L_, .06), (MEIO, ym, 2.40), c, bis=0)
    caixa('par_fr', (wb - wa, .1, 2.7), ((wa + wb) / 2, y0 - .05, 1.3), laminado(), bis=0)
    if luzes:
        for y in np.arange(y0 + 1.2, y1, 2.2): luz((0, y, 1.80), 17 * luzes, '#FFF0DA', .45); luz((MEIO, y + .6, 1.62), 12 * luzes, '#FFE2C0', .3)
    [o.__setattr__('hide_render', True) for r in (A0, J0, B0, D0, D1, S0) for o in [r] + list(r.children_recursive)]; return piv
def carrinho(p, rot=0., pai=None):
    """food trolley with trays and drinks"""
    v = vazio('carr', p, pai); v.rotation_euler = (0, 0, rot); m = MET(); almof('cr', (.42, .78, .86), (0, 0, .53), mat('pl_carr', '#B9C4D2', rug=.35, met=.6), .02, pai=v); [caixa('gv', (.36, .02, .13), (0, -.395, .24 + i * .16), mat('pl_carr2', '#8E9AAA', rug=.35, met=.6), bis=.01, pai=v) for i in range(5)]; caixa('tp', (.46, .82, .04), (0, 0, .985), ESC_(), pai=v, bis=.015); [cil('rd', .05, .03, (sx * .16, sy * .30, .05), ESC_(), (0, PI / 2, 0), 16, pai=v) for sx in (-1, 1) for sy in (-1, 1)]
    r = rg(4); [cil('gf', .038, .22, (-.12 + .09 * i, .22, 1.115), mat('gf%d' % i, k, rug=.2, esp=.7), n=18, r2=.03, pai=v) for i, k in enumerate(('#3E9A5A', '#D8402E', '#F2B03A'))]; [cil('cp', .032, .08, (-.12 + .08 * (i % 4), -.02 + .09 * (i // 4), 1.045), BR_(), n=16, r2=.038, pai=v) for i in range(8)]; [almof('bj', (.17, .24, .05), (-.10 + .20 * i, -.24, 1.03), mat('bj%d' % i, k, rug=.5), .012, pai=v) for i, k in enumerate(('#E8A85A', '#D86A4A'))]; return v
def cobertor(p, cor='#E8733A', pai=None, s=1.):
    """folded blanket"""
    v = vazio('cob', p, pai); v.scale = (s,) * 3; m = mat('cob' + cor, cor, rug=.95); [almof('cb', (.46 - i * .02, .34 - i * .015, .065), (0, 0, .035 + i * .062), m, .03, pai=v) for i in range(3)]; return v
# ---------------------------------------------------------------- the hidden bedroom above the ceiling
def coberta(p, m, L=1.05, pai=None):
    """body under a blanket, head side = +y"""
    o = varrido('cobt', [(-L * .58, 0, .10, .06), (-L * .52, .05, .30, .15), (-L * .30, .06, .31, .17), (0, .08, .33, .20), (L * .25, .10, .35, .22), (L * .42, .08, .36, .19), (L * .50, .04, .34, .12), (L * .52, .02, .05, .03)], m, 40, 22, pai); o.location = p; o.rotation_euler = (0, 0, PI / 2); return o
CORC = ('#E8733A', '#3E8AC4', '#E8B23E', '#8A5AB8', '#D84A5A', '#3EA07A', '#4A6AC8', '#E88AA8')
def sotao(q0=0, q1=1, alcap=None, luzes=1., gente=True, vazia=(), queda=None):
    """eight beds in two rows above the ceiling. alcap(q) = opening angle of the trapdoor in bed 0 (over the last row)"""
    c = CR(); w = BR_(); ma = mat('colchao', '#F6EEE0', rug=.9); base_ = CR2(); xf = -.30; xt = -1.68; xm = (xf + xt) / 2; ya, yb = CAMAS[3][0] - .95, CAMAS[0][0] + .95; t = .85
    ha, hb = FILA(0) - .1 - .42, FILA(0) - .1 + .42   # the hole
    caixa('laje1', (2.1, ha - ya + .1, .20), (-.62, (ha + ya - .1) / 2, ZL - .10), c, bis=.01); caixa('laje2', (2.1, 4.56 - hb, .20), (-.62, (4.56 + hb) / 2, ZL - .10), c, bis=.01); caixa('fundo_s', (.06, 9.4, 2.7), (xt - .04, 1.0, ZL + 1.3), mat('pl_quarto', '#8E7AB0', rug=.8), bis=0); caixa('teto_s', (2.2, 9.4, .08), (-.62, 1.0, 5.10), c, bis=0)
    for i, (y, z) in enumerate(CAMAS):
        if i: caixa('estr', (xf - xt, 1.86, .24), (xm, y, z - .22), base_, bis=.02); almof('colch', (xf - xt - .06, 1.80, .14), (xm, y, z - .05), ma, .05)
        else:
            for a, b in ((y - .93, ha), (hb, y + .93)): caixa('estr', (xf - xt, b - a, .24), (xm, (a + b) / 2, z - .22), base_, bis=.02); almof('colch', (xf - xt - .06, b - a - .02, .14), (xm, (a + b) / 2, z - .05), ma, .04)
            d = vazio('alcap', (0, hb, z - .05)); L_ = hb - ha; almof('colch_a', (xf - xt - .06, L_ - .02, .14), (xm, -L_ / 2, 0), ma, .04, pai=d); caixa('tampa_a', (xf - xt, L_ - .03, .05), (xm, -L_ / 2, -.10), mat('pl_lar', '#F0803A', rug=.5), pai=d, bis=.01)
            if alcap: tomba(d, lambda q: ((0, hb, z - .05), (alcap(q), 0, 0)), q0, q1)
            for yy in (ha, hb): caixa('poco', (xf - xt, .03, .42), (xm, yy, ZL - .02), mat('pl_lar', '#F0803A', rug=.5), bis=.005)
        almof('trav', (.62, .40, .16), (xm, y + .66, z + .09), w, .07); g = mat('pl_lamp2', '#FFDFA0', emi=4.); cil('lamp_s', .045, .03, (xt + .06, y + .45, z + .66), g, (0, PI / 2, 0), 18)
        if luzes: luz((xf + .15, y + .15, z + .72), 9 * luzes, '#FFCF94', .15)
        if gente and i not in vazia: o_ = coberta((xm + .12, y - .12, z + .02), mat('cobt%d' % i, CORC[i], rug=.95), 1.10); (i == 0 and queda) and tomba(o_, lambda q: ((xm + .12, y - .12, z + .02 + queda(q)), (0, 0, PI / 2)), q0, q1)
        almof('frz', (.05, 1.86, .10), (xf + .02, y, z - .06), laminado(), .02)
    for y in [CAMAS[3][0] - .95] + [CAMAS[i][0] + .95 for i in range(4)]: caixa('div', (xf - xt + .02, .06, 2.45), (xm, y, ZL + 1.22), c, bis=.02)
    cor = mat('cort', '#5A4A9A', rug=.95)
    for i, (y, z) in enumerate(CAMAS):   # curtain gathered at the foot of every bed
        n = 26; Y = np.linspace(0, .30, n); V = [(xf + .05 + .035 * math.sin(k * 1.55), y - .90 + Y[k], z + h) for h in (.92, .0) for k in range(n)]; o = malha('cortina', V, [(k, k + 1, n + k + 1, n + k) for k in range(n - 1)], cor, liso=True); o.modifiers.new('e', 'SOLIDIFY').thickness = .012; tubo('trl', [(xf + .05, y - .92, z + .93), (xf + .05, y + .92, z + .93)], .014, MET(), 8)
    caixa('degr', (.12, .5, .05), (xf + .06, -.0, ZL + .02), c, bis=.01)
def escada(n=10, y0=6.55, y1=4.62):
    """steep stairs behind the closet door, up to the bedroom"""
    m = laminado('esc_l', '#A8683E', '#C08250'); fx_ = mat('pl_faixa', '#FFE7B0', emi=1.6)
    for i in range(n): u = (i + 1) / n; y = y0 + (y1 - y0) * (i + .5) / n; caixa('dg', (1.05, .27, .05), (-.55, y, ZL * u - .03), m, bis=.012); caixa('dgl', (1.05, .02, .02), (-.55, y + .13, ZL * u - .02), fx_, bis=0)
    for x in (-1.08,): malha('long', [(x, y0 + .22, 0), (x, y0 - .12, 0), (x, y1 - .15, ZL - .02), (x, y1 + .22, ZL - .02)], [(0, 1, 2, 3)], CR2()).modifiers.new('e', 'SOLIDIFY').thickness = .05
    tubo('cor', [(-1.05, y0 + .1, .95), (-1.05, y1, ZL + .85)], .028, MET(), 10)
# ---------------------------------------------------------------- the whole plane
def _raio(y):
    """radius and lift of the fuselage at y (nose -44, tail 30)"""
    if y < -35: u = min(1, (-35 - y) / 9.); return RF * max(1 - u ** 2.1, 0) ** .5, -.9 * u ** 2
    if y > 13: u = (y - 13) / 17.; return RF * (1 - .86 * u ** 1.5), 2.9 * u ** 1.5
    return RF, 0.
def mat_casco():
    s = No('casco_av'); X = s.sep(s.tc.outputs['Object']); n = s.ru(s.tc.outputs['Object'], (.4, .15, .4), 4, .6); c = s.mi(s.fx(n, .35, .7), '#F4F0EA', '#FFFFFF'); fa = s.ma('ADD', X[2], s.ma('MULTIPLY', X[1], -.02)); c = s.mi(s.fx(fa, -.62, -.58), '#8FA0B8', c); k = s.ma('MULTIPLY', s.fx(fa, -.60, -.56), s.fx(fa, -.10, -.14)); c = s.mi(k, c, '#EF6A4A'); k = s.ma('MULTIPLY', s.fx(fa, -.02, .02), s.fx(fa, .16, .12)); c = s.mi(k, c, '#2E8C9E'); s.b.inputs['Coat Weight'].default_value = .3; return s.fim(c, .35, .5)
def fuselagem(yj=(-4.75, 7.2), xc=.45, tampa=None, q0=0, q1=1):
    """fuselage with a hole cut in the right side (x > xc, y in yj). tampa(q) = 0 shut .. 1 the two skin panels have slid away. yj None = whole"""
    m = mat_casco(); na = 120; ys = np.unique(np.round(np.r_[np.linspace(-44, -35, 26), np.linspace(-35, 13, 60), np.linspace(13, 30, 30), (yj or ())], 4)); at = math.acos((xc - CX) / RF); A = np.unique(np.r_[np.linspace(0, 2 * np.pi, na, endpoint=False), at, 2 * np.pi - at]); na = len(A)
    V = []; 
    for y in ys: r, dz = _raio(y); V.append(np.c_[CX + r * np.cos(A), np.full(na, y), CZ + dz + r * np.sin(A)])
    V = np.concatenate(V); I = np.arange(len(ys) * na).reshape(len(ys), na); J = np.roll(I, -1, 1); F_ = np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1); am = (A + np.r_[A[1:], 2 * np.pi]) / 2; fora = np.ones(F_.shape[:2], bool)
    if yj: ymid = (ys[:-1] + ys[1:]) / 2; fora &= ~(((ymid > yj[0]) & (ymid < yj[1]))[:, None] & (np.cos(am) * RF + CX > xc)[None])
    malha('fusel', V, F_[fora].reshape(-1, 4), m, liso=True); jl = mat('jan_ext', '#FFD48A', rug=.2, esp=.6, emi=.9); jm = mat('jan_mol', '#C4CCD8', rug=.4)
    def jans(a, b, pai=None, k=1.):
        for y in np.arange(a + .45, b - .2, .80): t = .02; x = CX + RF * k * math.cos(t); o = almof('jx', (.05, .30, .44), (x - .0, y, CZ + .1), jm, .10, pai=pai); almof('jx2', (.06, .22, .35), (x + .005, y, CZ + .1), jl, .08, pai=pai)
    for a, b in (((-34, yj[0]), (yj[1], 14)) if yj else ((-34, 14),)): jans(a, b)
    malha('parab', [(CX + 2.0 * math.sin(t) * 1., -41.1 + 1.1 * (1 - math.cos(t)) * 1.6 + dz_ * .9, CZ + 1.35 + dz_) for dz_ in (0, .85) for t in np.linspace(-1.2, 1.2, 13)], [(i, i + 1, 14 + i, 13 + i) for i in range(12)], mat('parab', '#1E2A44', rug=.12, esp=.9), liso=True)
    if yj:
        w = mat('corte_f', '#FFFFFF', rug=.5); a = np.linspace(-at, at, 60)
        for y in yj: tubo('aro', [(CX + RF * math.cos(t), y, CZ + RF * math.sin(t)) for t in a], .10, w, 10); malha('disco', [(CX + (RF - .05) * math.cos(t), y, CZ + (RF - .05) * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 60, endpoint=False)], [tuple(range(60))], mat('disco_f', '#B8A9C0', rug=.8))
        for sg in (1, -1): tubo('aro2', [(xc, yj[0], CZ + sg * RF * math.sin(at)), (xc, yj[1], CZ + sg * RF * math.sin(at))], .10, w, 10)
        if tampa:
            ym = (yj[0] + yj[1]) / 2; k = 1.012
            for lado, (a0, a1) in ((-1, (yj[0], ym)), (1, (ym, yj[1]))):
                v = vazio('tampa_f'); ang = np.linspace(-at, at, 60); Y = np.linspace(a0, a1, 4); VV = [(CX + RF * k * math.cos(t), y, CZ + RF * k * math.sin(t)) for y in Y for t in ang]; I = np.arange(240).reshape(4, 60); malha('tpf', VV, np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4), m, liso=True, pai=v); jans(a0, a1, v, k); tomba(v, lambda q, lado=lado: ((0, lado * 6.2 * tampa(q), 0), (0, 0, 0)), q0, q1)
def _perfil(c, e, n=14):
    """airfoil section: chord c, thickness e, (y, z) points"""
    u = (1 - np.cos(np.linspace(0, np.pi, n))) / 2; t = e * (2.97 * np.sqrt(u) - 1.26 * u - 3.52 * u ** 2 + 2.84 * u ** 3 - 1.02 * u ** 4) * c / 2 * 2; return np.r_[np.c_[u * c, t], np.c_[u[::-1][1:-1] * c, -t[::-1][1:-1] * .7]]
def asas(motor_=True, q0=0, q1=1):
    m = mat('asa_m', '#DDE4EE', rug=.35, esp=.5); cr_ = mat('asa_c', '#EF6A4A', rug=.4, esp=.5); aco = MET()
    for s in (1, -1):
        E_ = [(3.4, -20.5, -1.7, 11.5, .11), (11., -16., -1.0, 7.4, .10), (24., -8.6, .4, 4.2, .09), (32., -4.2, 1.5, 2.4, .08)]; S_ = [np.c_[np.full(26, CX + s * x), y + P[:, 0], z + P[:, 1]] for x, y, z, c, e in E_ for P in [_perfil(c, e)]]; _loft('asa', S_, m, None); _loft('wlet', [S_[-1], np.c_[np.full(26, CX + s * 33.), -3.2 + _perfil(1.6, .08)[:, 0], 3.6 + _perfil(1.6, .08)[:, 1]]], cr_, None)
        E_ = [(.8, 20.5, 3.4, 6.2, .09), (10., 26.5, 4.3, 2.4, .08)]; S_ = [np.c_[np.full(26, CX + s * x), y + P[:, 0], z + P[:, 1]] for x, y, z, c, e in E_ for P in [_perfil(c, e)]]; _loft('estab', S_, m, None); malha('est_t', S_[-1], [tuple(range(26))], m)
        if motor_: g = vazio('motor', (CX + s * 11.2, -17.6, -3.6)); torno('nac', [(1.30, -2.4), (1.62, -2.55), (1.80, -2.1), (1.86, -.8), (1.70, 1.2), (1.35, 2.3), (1.15, 2.35)], (0, 0, 0), mat('nac', '#F4F0EA', rug=.35, esp=.5), (-PI / 2, 0, 0), 44, g); torno('nac2', [(1.30, -2.4), (1.30, -1.4), (.001, -1.4)], (0, 0, 0), ESC_(), (-PI / 2, 0, 0), 44, g); torno('labio', [(1.28, -2.42), (1.45, -2.60), (1.64, -2.50)], (0, 0, 0), aco, (-PI / 2, 0, 0), 44, g); cil('cone', .45, .9, (0, -1.8, 0), aco, (PI / 2, 0, 0), 30, r2=.02, pai=g); torno('esc_m', [(1.0, 2.0), (.85, 3.2), (.001, 3.9)], (0, 0, 0), aco, (-PI / 2, 0, 0), 36, g); caixa('pil_m', (.35, 4.2, 1.6), (0, 1.2, 1.9), m, (-.12, 0, 0), pai=g, bis=.1)
    E_ = [(4.0, 18.0, 8.6, .09), (13.4, 26.6, 3.4, .08)]; S_ = [np.c_[CX + P[:, 1], y + P[:, 0], np.full(26, z)] for z, y, c, e in E_ for P in [_perfil(c, e)]]; _loft('deriva', S_, cr_, None); malha('der_t', S_[-1], [tuple(range(26))], cr_)
    for sx in (-1, 1): malha('estrela', [(CX + sx * .47, 25.0 + (1.25 if i % 2 == 0 else .55) * math.sin(i * PI / 5), 9.2 + (1.25 if i % 2 == 0 else .55) * math.cos(i * PI / 5)) for i in range(10)], [tuple(range(10))], mat('estr_d', '#FFF3D8', rug=.5, emi=.2))
def porao():
    """hold under the floor with suitcases"""
    e = mat('porao', '#6E7488', rug=.8); caixa('piso_x', (2.1, 12, .30), (-.62, 1.2, -.18), CR(), bis=.02); caixa('por_f', (.06, 12, 2.9), (-1.7, 1.2, -1.8), e, bis=0); caixa('por_c', (2.2, 12, .1), (-.62, 1.2, -2.85), CR2(), bis=0); r = rg(8); y = -4.3; cs = ('#D8503A', '#3E7CC4', '#E8B23E', '#5AA06A', '#8A5AB8', '#4A4A66', '#E88A4A')
    i = 0
    while y < 6.6:
        l = r.uniform(.6, 1.1); z = -2.78
        for k in range(r.integers(2, 4)): h = r.uniform(.42, .72); m = mat('mala%d' % (i % 7), cs[i % 7], rug=.5); almof('mala', (.75, l * r.uniform(.8, 1.), h), (-.45, y + l / 2, z + h / 2), m, .08); [caixa('fml', (.77, .05, h * .98), (-.45, y + l * u, z + h / 2), ESC_(), bis=.01) for u in (.3, .7)]; z += h + .015; i += 1
        y += l + .06
    luz((1.8, -2, -1.2), 60, '#FFE6C4', .5); luz((1.8, 4, -1.2), 60, '#FFE6C4', .5)
def nuvens(L, vel=0., q0=0, q1=1, seed=3, cor=None):
    """clouds = [(x, y, z, size)], they drift to +y at vel m per frame"""
    s = No('nuvem_m'); n = s.ru(s.tc.outputs['Object'], .35, 5, .6); c = s.mi(s.fx(n, .3, .7), '#E8C8D8', '#F6E0E4'); s.b.inputs['Emission Color'].default_value = cor4(cor or '#D898B8'); s.b.inputs['Emission Strength'].default_value = .16; m = s.fim(c, 1., 0.); r = rg(seed); v = vazio('nuv'); P = []; T_ = []
    for x, y, z, t in L:
        k = 26; a = r.uniform(-1, 1, k); P.append(np.c_[x + a * t * 1.7, y + r.uniform(-.8, .8, k) * t, z + r.uniform(0, .7, k) * t * (1 - a ** 2)]); T_.append(t * (.55 - .30 * np.abs(a)) * r.uniform(.7, 1.2, k))
    o = pedras('nuvem', np.concatenate(P), np.concatenate(T_), seed, 3, mat_=m, ach=(.8, 1.05), irr=(.22, .10)); o.parent = v
    if vel: chaves(v, 'location', [(q0 - 2, (0, vel * -2, 0)), (q1 + 2, (0, vel * (q1 - q0 + 2), 0))])
    return v
def ceu_por(rot=60, forca=.85, amb='#C8A8E8', chao='#F2A878'): mundo('ceu4_por', amb=amb, forca=forca, rot=rot, chao=chao)
