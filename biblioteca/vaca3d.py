# vaca3d.py : foggy moor with heather, rocks, pines and a stone wall; sunset road with bus stop and a country bus; farm yard with a red barn; inside of the barn with stalls and trough; a cow's stomach cut open next to her heart; nails, wire, cow magnet
from tampa3d import *
from aviao3d import _liso, almof, clona, ceu_por
from monte3d import pinheiros
from cidade3d import muro_s
from rampa3d import roda_g, asfalto_m
from escada3d import texto3
from rua3d import ceu_t
from livro3d import emis, luz_v
from loch3d import fundo_cor
from vaca_medidas import *
import natureza as N, joias as JO, verde as VD
FOG = lambda a, b, cor='#D9E0DC', k=.96: (cor, a, b, k)
def neblina_(ne):
    """thick fog inside the materials (from projetos/nariz)"""
    poe_neblina([m for m in bpy.data.materials if m.use_nodes], ne)
    for m in bpy.data.materials:
        b = m.node_tree.nodes.get('Principled BSDF') if m.use_nodes else None
        if not b or not b.inputs['Emission Strength'].links: continue
        f = b.inputs['Emission Strength'].links[0].from_socket
        for k in ('Specular IOR Level', 'Coat Weight'):
            i = b.inputs[k]
            if i.links: continue
            x = m.node_tree.nodes.new('ShaderNodeMath'); x.operation = 'MULTIPLY_ADD'; m.node_tree.links.new(f, x.inputs[0]); x.inputs[1].default_value = -i.default_value; x.inputs[2].default_value = i.default_value; x.use_clamp = True; m.node_tree.links.new(x.outputs[0], i)
VCH = ('#4E7034', '#6C9240', '#93B052', '#C2BC6A'); URZ = ('#A65AB4', '#C67CD0', '#7E4492', '#E0A2DC')
def feno(p, raio=1.2, alt=.6, seed=1, n=600, pai=None):
    """heap of straw: one mesh of loose stalks over a soft core"""
    r = rg(seed); n = int(n * 3.2); a = r.uniform(0, 6.283, n); d = raio * np.sqrt(r.random(n)); z = alt * np.clip(1 - (d / raio) ** 2, 0, 1) * r.uniform(.72, 1.04, n) + .012; b = r.uniform(0, 6.283, n); L_ = r.uniform(.07, .19, n); i_ = r.uniform(-.30, .45, n); c = np.c_[p[0] + d * np.cos(a), p[1] + d * np.sin(a), p[2] + z]; u = np.c_[np.cos(b) * np.cos(i_), np.sin(b) * np.cos(i_), np.sin(i_)]; w = np.c_[-np.sin(b), np.cos(b), 0 * b] * .007; h = np.array([0, 0, .007]); V = []; [V.append(c + sg * u * L_[:, None] + o) for sg in (-1, 1) for o in (-w, h, w)]; V = np.stack(V, 1).reshape(-1, 3); k = np.arange(n)[:, None] * 6; F_ = np.concatenate([k + np.array([[i, (i + 1) % 3, 3 + (i + 1) % 3, 3 + i]]) for i in range(3)]); pal = np.array([lin(x) for x in ('#F2CC62', '#E0AE40', '#FBE290', '#C8902E')]); cor = np.repeat(pal[r.integers(0, 4, n)], 6, 0)
    if alt > .1: esfera('fn', (raio * .90, raio * .90, alt * .84), p, mat('va_palhe', '#C8963A', rug=1.), pai, 26)
    return malha('palha', V, F_, mat('va_palham', rug=.9, atrib='cor'), cor=cor, pai=pai)
# ---------------------------------------------------------------- moor
def _livre(P, livre): return np.array([all((p[0] - x) ** 2 + (p[1] - y) ** 2 > r * r for x, y, r in livre) for p in P], bool)
def charneca(seed=1, nev=(5., 26.), livre=((0, 1.2, 2.2),), muro_=None, corn='#D9E0DC', pinhos=True, sol_=2.3, chao_=None, frente_=True):
    """moor in the morning fog. livre = circles (x, y, r) without rocks and bushes, muro_ = (x0, x1, y) dry stone wall"""
    f = chao_ or colina; mundo('ceu4_dia', amb='#C6D6E2', forca=.80, rot=0, chao='#93A08A'); sol(plano.SOL, sol_, '#FFEBCB'); ch = terreno(f, (-160, 160, -30, 230), (210, 230), (0, 2.5), VCH); r = rg(seed)
    if nev: ch.data.materials.clear(); [ch.data.materials.append(chao4('va_gr%d' % i, c_, 1., cascalho=.5, racha=.08, neb=FOG(*nev, corn))) for i, c_ in enumerate((VCH, LAMA))]
    def esp(n, x0, x1, y0, y1, k=1.): P = np.c_[r.uniform(x0, x1, n), r.uniform(y0, y1, n)]; P = P[_livre(P, [(a, b, c * k) for a, b, c in livre])]; return np.c_[P, f(P[:, 0], P[:, 1])]
    P = esp(330, -7, 7, -2.2, 8, .45); VD.capim(P, r.uniform(.10, .26, len(P)), seed, ('#6E9A3E', '#8AB24E', '#567E30', '#B4BC5C'), (8, 14))
    P = esp(150, -9, 9, .2, 14, .9); VD.capim(P, r.uniform(.16, .34, len(P)), seed + 1, URZ, (14, 22), larg=.020); P = esp(260, -16, 16, 5, 30); pedras('urze', P + [0, 0, -.05], r.uniform(.10, .30, len(P)), seed, 2, pal=['#9A58AC', '#B874C4', '#7C4690', '#6E8E42'], ach=(.45, .7), irr=(.4, .2))
    P = esp(34, -10, 10, 1., 20); T_ = r.uniform(.10, .55, len(P)) ** 1.1; pedras('rochas', P - [0, 0, .04], T_, seed + 3, 2, pal=['#A8A69E', '#C2BEB0', '#8E8E8C', '#B4B08E'], ach=(.6, .85), irr=(.28, .12)); P = esp(120, -5, 5, -2, 7, .4); pedras('seix', P, r.uniform(.015, .06, len(P)), seed + 5, 1, pal=['#B4ACA0', '#8E8A84', '#D0C8B8'])
    if pinhos: P = esp(26, -22, 22, 9, 34); pinheiros(P - [0, 0, .1], r.uniform(3.2, 6.4, len(P)), seed)
    if muro_: x0, x1, y = muro_; m = muro_s(x0, x1, y, .95, seed); P = np.c_[np.arange(x0, x1, .30), np.full(len(np.arange(x0, x1, .30)), y), np.full(len(np.arange(x0, x1, .30)), .93)]; pedras('topo_m', P + r.normal(0, .03, P.shape), r.uniform(.14, .21, len(P)), seed + 7, 2, pal=['#C8C0AE', '#A8A498', '#D8CFB8', '#96A07A'], ach=(.7, 1.), irr=(.25, .1))
    if frente_: JO.frente('verde', [(-1.9, -1.25, .42), (2.0, -1.2, .46)])
    fundo_cor(corn); nev and neblina_(FOG(*nev, corn))
# ---------------------------------------------------------------- sunset road
def onibus(p=(0, 0, 0), rot=0., s=1., cor='#E8402E', cor2='#FFF1D2'):
    """country bus, 8 m, front = +x, origin on the ground in the middle; warm light in the windows"""
    v = vazio('onibus', p); v.rotation_euler = (0, 0, rot); v.scale = (s,) * 3; a = lata_(cor); b = lata_(cor2); vd = mat('on_vd', '#FFD27A', rug=.25, esp=.6, emi=.85); pr = mat('on_pr', '#221E2A', rug=.6); cr = mat('on_cr', '#D2D8E2', rug=.3, met=.5, esp=.7)
    almof('on1', (8., 2.44, 1.30), (0, 0, 1.12), a, .16, pai=v); almof('on2', (7.86, 2.36, 1.35), (0, 0, 2.18), b, .34, pai=v); almof('on3', (7.3, 2.0, .16), (0, 0, 2.90), a, .07, pai=v); caixa('on4', (8.06, 2.48, .09), (0, 0, 1.70), cr, pai=v, bis=.02)
    for sg in (-1, 1):
        for i in range(6): almof('jan', (.98, .05, .74), (-2.95 + i * 1.12, sg * 1.185, 2.24), pr, .02, pai=v); almof('jan2', (.88, .06, .64), (-2.95 + i * 1.12, sg * 1.19, 2.24), vd, .02, pai=v)
        almof('pt', (.80, .06, 1.75), (3.42, sg * 1.20, 1.52), pr, .03, pai=v); [almof('pt2', (.32, .07, 1.5), (3.42 + d, sg * 1.21, 1.56), vd, .02, pai=v) for d in (-.18, .18)]
        for x in (-2.5, 2.35): caixa('arco', (1.30, .06, .60), (x, sg * 1.21, .72), pr, pai=v, bis=.05); roda_g((x, sg * 1.10, .52), v, R=.52, w=.30, s=sg)
        esfera('lt', (.05, .16, .12), (-4.0, sg * .92, 1.02), mat('on_lt', '#FF2A1E', emi=9.), v, 14); esfera('lf', (.06, .17, .17), (4.0, sg * .85, .95), mat('on_lf', '#FFF3C4', emi=10.), v, 16)
    almof('tras', (.05, 1.75, .78), (-3.93, 0, 2.22), vd, .03, pai=v); almof('fr', (.06, 2.0, .92), (3.92, 0, 2.18), vd, .03, pai=v); [caixa('pch', (.22, 2.40, .20), (x, 0, .52), cr, pai=v, bis=.05) for x in (-4.02, 4.02)]; caixa('plc', (.04, .55, .16), (-4.03, 0, .82), mat('on_pl', '#FFF6D8', emi=.4), pai=v, bis=.01); return v
def lata_(cor): m = mat('va_lata' + cor, cor, rug=.26, esp=.6); m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = .5; return m
def ponto_(p, rot=0.):
    """bus stop: post with a round sign, wooden bench under a little roof"""
    v = vazio('ponto', p); v.rotation_euler = (0, 0, rot); md = mtex_('va_md', 'tabuado9', (.6, .6), alt='tabuado9_alt', fb=.5, rug=.8, tinta='#C08A56', cor_mul=2.0); br = mat('va_br', '#FBF4E8', rug=.6); az = mat('va_az', '#2A6ED0', rug=.45, esp=.5, emi=.10)
    cil('ps', .05, 2.7, (0, 0, 1.35), mat('va_post', '#5A6478', rug=.4, met=.4), n=16, pai=v); cil('pl', .40, .05, (0, -.05, 2.62), br, (PI / 2, 0, 0), 40, pai=v, bis=.01); cil('pl2', .345, .06, (0, -.055, 2.62), az, (PI / 2, 0, 0), 40, pai=v, bis=.01)
    w = vazio('ib', (0, -.095, 2.62), v); almof('i1', (.38, .02, .22), (0, 0, .02), br, .03, pai=w); [almof('i2', (.085, .03, .09), (-.12 + .12 * i, -.002, .055), az, .01, pai=w) for i in range(3)]; [cil('i3', .042, .03, (x, 0, -.10), br, (PI / 2, 0, 0), 16, pai=w) for x in (-.10, .10)]; return v
def estrada(giro=60, forca=.80, onibus_=None, q0=0, q1=1, dirs=None):
    """the road at sunset with the bus stop; returns the bus"""
    ceu_t(giro, forca, 2.7, dirs); f = lambda X, Y: np.where((Y > 4.6) & (Y < 10.4), 0., colina(X, Y) * np.clip((np.abs(Y - 7.5) - 2.9) / 5., 0, 1)); terreno(f, (-200, 200, -30, 330), (210, 230), (0, 4.), ('#5C7034', '#7E8E40', '#A89A50', '#D2B468')); r = rg(3)
    caixa('va_rua', (400, 4.6, .05), (0, 7.5, .015), asfalto_m('va_asf'), eixo=0, bis=0); [caixa('fx', (1.3, .12, .02), (x, 7.5, .045), mat('va_fx', '#FFF0C0', rug=.8), bis=.004) for x in np.arange(-60, 60, 3.)]; longe(-2)
    P = np.c_[r.uniform(-7, 7, 330), r.uniform(-2.4, 4.4, 330), np.zeros(330)]; VD.capim(P, r.uniform(.10, .26, 330), 2, ('#8AA24A', '#B0AE54', '#6E8638', '#D8BC64'), (8, 14)); P = np.c_[r.uniform(-9, 9, 90), r.uniform(2.6, 4.4, 90), np.zeros(90)]; VD.capim(P, r.uniform(.2, .38, 90), 5, URZ, (14, 22), larg=.02)
    P = np.c_[r.uniform(-60, 60, 90), r.uniform(16, 80, 90)]; P = np.c_[P, f(P[:, 0], P[:, 1]) - .1]; pinheiros(P, r.uniform(3.5, 7, 90), 4, pal=('#3E5A48', '#4E6E50', '#344C44', '#5E7E52')); P = np.c_[r.uniform(-9, 9, 26), r.uniform(1.5, 4.2, 26), np.zeros(26)]; pedras('rch', P, r.uniform(.06, .22, 26), 4, 2, pal=['#B8A898', '#D0BCA4', '#988E90']); return onibus() if onibus_ else None
def crista_t():
    """dark ridge against a huge low sun; people walk along y = YR on crista(x)"""
    ceu_t(75, .92, 2.2); f = lambda X, Y: np.where(Y < YR + .6, crista(X) * np.clip((Y - (YR - 7.5)) / 7.2, 0, 1) ** 1.4, crista(X) - np.clip((Y - YR - .6) * .35, 0, 7)); terreno(f, (-120, 120, -12, 160), (240, 240), (0, YR), ('#4A4A34', '#5E5A3A', '#7A6A40', '#8E7A48')); r = rg(8); x = r.uniform(-16, 16, 420); y = r.uniform(YR - 5.5, YR + .4, 420); VD.capim(np.c_[x, y, f(x, y)], r.uniform(.14, .36, 420), 3, ('#6A6A3A', '#8A7A40', '#55603A', '#A88A48'), (8, 14)); longe(-4)
    for i, (px, h) in enumerate(((-7.6, 5.4), (-9.4, 4.0), (8.6, 4.8), (10.8, 6.2))): pinheiros(np.array([[px, YR + 1.2, float(crista(px)) - .5]]), np.array([h]), i, pal=('#3A3A34', '#44443A'))
    m = mat('va_sol', '#FFF0B8', emi=5.5); o = cil('solg', 13., .1, (3., 190., 17.), m, (PI / 2, 0, 0), 64); o['semz'] = 1; m = mat('va_sol2', '#FFC26A', emi=1.6); o = cil('solg2', 16.5, .1, (3., 191., 17.), m, (PI / 2, 0, 0), 64); o['semz'] = 1
# ---------------------------------------------------------------- the farm
def _tab(nome, cor, e=.5, mul=1.9): return mtex_('va_tb' + nome + cor, 'tabuado9', (e, e), alt='tabuado9_alt', fb=.5, rug=.8, esp=.2, tinta=cor, cor_mul=mul)
def _perfil(x, W=3.7): x = abs(x); return float(np.interp(x, [0, W * .70, W], [5.9, 4.7, 3.0]))
def celeiro(p=(0, 0, 0), rot=0., aceso=1.):
    """red barn with a broken roof, white trims, big open doors and warm light inside; front = -y"""
    v = vazio('celeiro', p); v.rotation_euler = (0, 0, rot); vm = _tab('v', '#C8382C'); br = mat('va_br', '#FBF4E8', rug=.6); tl = _tab('t', '#5A5666', .7, 1.5); W, D_, dw, dh = 3.7, 7., 1.45, 2.75; esc = mat('va_int', '#7A4A26', rug=.9)
    for i, x in enumerate(np.arange(-W + .14, W, .28)):
        z = _perfil(x); z0 = dh if abs(x) < dw else 0.; caixa('tb', (.268, .09, z - z0), (x, 0, (z + z0) / 2), vm, pai=v, bis=.008)
    for sg in (-1, 1): caixa('lat', (.09, D_, 3.05), (sg * W, D_ / 2, 1.5), vm, eixo=1, pai=v, bis=0); [caixa('tr', (.20, .14, a), (sg * x, -.05, z), br, pai=v, bis=.015) for x, z, a in ((W - .02, 1.5, 3.1), (dw + .08, dh / 2, dh))]
    caixa('tr2', (2 * dw + .4, .15, .20), (0, -.05, dh + .08), br, pai=v, bis=.015)
    for sg in (-1, 1):   # roof, two slopes on each side, with white edge
        for (x0, z0), (x1, z1) in (((0, 5.98), (W * .70, 4.78)), ((W * .70, 4.78), (W + .30, 2.86))):
            L_ = math.hypot(x1 - x0, z1 - z0); a = math.atan2(z1 - z0, x1 - x0); c = ((x0 + x1) / 2 * sg, D_ / 2 - .2, (z0 + z1) / 2 + .06); caixa('tel', (L_ + .06, D_ + .7, .12), c, tl, (0, -a * sg, 0), pai=v, bis=.02, eixo=1); caixa('bei', (L_ + .08, .12, .24), (c[0], -.56, c[2] - .04), br, (0, -a * sg, 0), pai=v, bis=.02)
    caixa('sj', (1.15, .14, 1.15), (0, -.04, 4.35), br, pai=v, bis=.02); caixa('sj2', (.92, .16, .92), (0, -.05, 4.35), mat('va_luz', '#FFC868', rug=.3, emi=1.5 * aceso), pai=v, bis=0); [caixa('sj3', (.10, .18, .95), (0, -.06, 4.35), br, (0, g, 0), pai=v, bis=.01) for g in (0, PI / 2)]
    for sg in (-1, 1):   # doors standing open
        d = vazio('pt', (sg * (dw + .05), -.10, 0), v); d.rotation_euler = (0, 0, sg * -.38); w = dw; [caixa('pd', (w / 5 - .01, .07, dh - .08), (sg * (w / 10 + i * w / 5), 0, dh / 2 + .02), vm, pai=d, bis=.006) for i in range(5)]; [caixa('pd2', (w, .11, .17), (sg * w / 2, -.02, z), br, pai=d, bis=.012) for z in (.12, dh / 2, dh - .12)]; L_ = math.hypot(w, dh / 2); [caixa('pd3', (L_ - .12, .10, .13), (sg * w / 2, -.015, z), br, (0, sg * k * math.atan2(dh / 2, w), 0), pai=d, bis=.01) for z, k in ((dh * .25 + .03, 1), (dh * .75 - .03, -1))]
    caixa('in', (2 * W, .1, 5), (0, D_ - .5, 2), esc, pai=v, bis=0); caixa('in2', (2 * W, D_, .05), (0, D_ / 2, .02), _tab('p', '#C89A5A'), pai=v, bis=0)
    if aceso: l_ = luz((0, 2.4, 2.3), 420 * aceso, '#FFB45A', .5); l_.parent = v; l_ = luz((0, .8, 2.0), 90 * aceso, '#FFC070', .4); l_.parent = v
    feno((-1.2, 4.6, 0), 1.3, 1.1, 3, 260, v); feno((1.6, 5., 0), 1.2, 1.5, 4, 260, v); return v
def fardo(p, rot=0., s=1.):
    """round straw bale"""
    v = vazio('fardo', p); v.rotation_euler = (0, 0, rot); v.scale = (s,) * 3; a = No('va_palha') if 'va_palha' not in bpy.data.materials else None
    if a: n = a.ru(a.tc.outputs['Object'], (26., 3., 26.), 4, .7); c = a.mi(a.fx(n, .34, .66), '#C08A2E', '#F6D06A'); a.relevo(n, .6, .03); a.fim(c, .95, .1)
    m = bpy.data.materials['va_palha']; cil('fd', .72, 1.15, (0, 0, .70), m, (PI / 2, 0, 0), 44, pai=v, bis=.08); [torno('fdr', [(r_ - .012, 0), (r_, .014), (r_ + .012, 0)], (0, -.576, .70), mat('va_pal2', '#A87420', rug=.95), (PI / 2, 0, 0), 40, v) for r_ in (.16, .30, .44, .58)]; [torno('cin', [(.722, y - .02), (.735, y), (.722, y + .02)], (0, 0, .70), mat('va_cord', '#8A5A2A', rug=.9), (PI / 2, 0, 0), 40, v) for y in (-.30, .30)]; return v
def silo(p):
    v = vazio('silo', p); a = _liso('va_silo', '#B8C4D0', '#E2EAF0', .4); cil('sl', 1.35, 6.2, (0, 0, 3.1), a, n=40, pai=v); [torno('ar', [(1.35, z - .04), (1.41, z), (1.35, z + .04)], (0, 0, 0), mat('va_aro', '#8A96A6', rug=.4, met=.4), n=40, pai=v) for z in np.arange(.5, 6.2, .72)]; t = np.linspace(0, PI / 2, 10); torno('dm', [(1.40 * math.cos(x) + .001, 6.2 + 1.1 * math.sin(x)) for x in t], (0, 0, 0), lata_('#C8382C'), n=40, pai=v); return v
def fazenda(hora='tarde', giro=60):
    """farm yard in front of the barn (barn front at y = 9); hora = tarde or noite"""
    n = hora == 'noite'
    if n: mundo('ceu4_noite', amb='#7E86D0', forca=.62, rot=30, chao='#4A4A6A'); sol((.4, .5, -.6), .9, '#A8B4FF')
    else: ceu_t(giro, .86, 2.9)
    f = lambda X, Y: np.clip((np.hypot(X, Y - 6) - 20) / 30., 0, 1) * (2.2 + 1.6 * np.sin(X * .07 + 1) * np.cos(Y * .05)) + 16 * np.clip((np.hypot(X, Y) - 70) / 160., 0, 1); terreno(f, (-170, 170, -26, 230), (190, 210), (0, 3.), ('#6E7A36', '#8E9444', '#B89A5A', '#D0B06C')); r = rg(6)
    celeiro((.2, 9., 0), 0., 1.); silo((6.3, 12., 0)); [fardo(p, a, s) for p, a, s in (((-4.6, 6.6, 0), .3, 1.), ((-5.9, 7.9, 0), -.2, 1.05), ((5.3, 7.4, 0), -.5, .95))]; cerca((-15, 10.5, 0), (-4.2, 10.5, 0), 2); cerca((8.2, 9.5, 0), (18, 9., 0), 3); N.arvore((-9.5, 14, 0), 1.7, 3)
    P = np.c_[r.uniform(-8, 8, 260), r.uniform(-2.4, 8, 260), np.zeros(260)]; P = P[(np.abs(P[:, 0]) > 2.3) | (P[:, 1] < -.6)]; VD.capim(P, r.uniform(.07, .20, len(P)), 3, ('#8AA24A', '#A8AC50', '#6E8638', '#CDB65E'), (8, 14)); feno((.2, 7.3, 0), 1.5, .05, 5, 160); P = np.c_[r.uniform(-3, 3, 150), r.uniform(-1, 8, 150), np.full(150, .01)]; pedras('palh', P, r.uniform(.02, .05, 150), 3, 1, pal=['#E8C46A', '#C89A46', '#F2D890'], ach=(.2, .4)); JO.lampiao((-2.05, 8.6, 0), s=1.5)
    if n: luz((0, 1.2, 3.6), 150, '#FFC27A', .8); luz((-2.6, -1.4, 2.6), 90, '#FFD8A0', .8); luz((2.6, 3.8, 2.4), 60, '#8A9CFF', .8)
    return f
def estabulo(cocho_=True, baias=True, sol_=True):
    """inside of the barn: plank wall with sun coming through, posts, beams, stalls at y = 2.1, straw, lantern"""
    mundo('ceu4_por', amb='#E8C8A0', forca=.62, rot=40, chao='#7A5230'); w = _tab('w', '#B88256', .42, 1.9); w2 = _tab('w2', '#C48A50', .5, 1.8); esc = _tab('w3', '#8A5430', .5, 1.6)
    caixa('ch', (14, 14, .2), (0, 4, -.1), _tab('ch', '#B88A52', .4, 1.7), eixo=0, bis=0); lz = mat('va_fr', '#FFE6A8', emi=3.4); caixa('fl', (14, .02, 5), (0, 5.62, 2.4), lz, bis=0); [caixa('tt', (14, .42, .08), (0, y, 4.55 - (y - 5.5) * .06), w, eixo=0, bis=.01) for y in np.arange(-3, 5.6, .44)]; [caixa('pr', (.312, .08, 5.), (x, 5.5, 2.4), w, pai=None, bis=.01) for x in np.arange(-6.9, 7, .325)]
    [caixa('vi', (.24, .24, 5.), (x, 4.2, 2.4), esc, bis=.03) for x in (-4.4, -1.5, 1.5, 4.4)]; [caixa('vh', (13, .22, .26), (0, 4.2, z), esc, eixo=0, bis=.03) for z in (3.55,)]; [caixa('vt', (.22, 9, .26), (x, 2, 3.8), esc, eixo=1, bis=.03) for x in (-4.4, -1.5, 1.5, 4.4)]; feno((-3.6, 4.6, 0), 1.7, 1.5, 3, 420); feno((3.9, 4.7, 0), 1.5, 1.8, 4, 420)
    if baias:
        for z in (.38, .80): caixa('bt', (11, .07, .17), (0, 1.32, z), w2, eixo=0, bis=.015)
        for x in (-2.55, -.85, .85, 2.55): caixa('bp', (.14, .14, 1.12), (x, 1.34, .56), esc, bis=.02); caixa('bd', (.08, 2.2, .85), (x, 2.5, .48), w2, eixo=1, bis=.015)
    if cocho_: cocho((0, .92, 0))
    feno((0, 1.0, 0), 2.6, .04, 8, 200); JO.lampiao((-1.5, 4.0, 2.55), s=1.5); luz((-1.5, 3.7, 2.7), 46, '#FFC27A', .3); luz((-2.6, -2.2, 2.9), 300, '#FFE2B4', .9); luz((2.8, -1.4, 2.4), 170, '#FFC890', .8)
    if sol_: sol((-.35, -.62, -.62), 1.3, '#FFDFA0')
def cocho(p, w=2.5):
    """wooden trough"""
    v = vazio('cocho', p); m = _tab('c', '#B87A44', .5, 1.9); caixa('c1', (w, .07, .40), (0, -.33, .32), m, (.18, 0, 0), eixo=0, pai=v, bis=.012); caixa('c2', (w, .07, .40), (0, .33, .32), m, (-.18, 0, 0), eixo=0, pai=v, bis=.012); caixa('c3', (w, .60, .06), (0, 0, .14), m, eixo=0, pai=v, bis=.01); [caixa('c4', (.08, .80, .52), (sg * w / 2, 0, .28), m, pai=v, bis=.012) for sg in (-1, 1)]; return v
# ---------------------------------------------------------------- the stomach
def _hexa(X, Z, e=.20):
    """distance to the walls of a honeycomb, 0 = on the wall .. 1 = middle of a cell"""
    a = X / e; b = Z / e; s = math.sqrt(3); best = np.full(X.shape, 9.); sec = np.full(X.shape, 9.)
    for ox, oz in ((0, 0), (.5, s / 2)):
        for i in (-1, 0, 1):
            for j in (-1, 0, 1): u = np.round(a - ox) + i + ox; w = np.round((b - oz) / s) * s + j * s + oz; d = np.hypot(a - u, b - w); m = d < best; sec = np.where(m, best, np.minimum(sec, d)); best = np.where(m, d, best)
    return np.clip((sec - best) / .55, 0, 1)
def bucho(q0, q1, bate=None):
    """front of the belly cut open: stomach with honeycomb wall (middle CB), thin wall, beating heart in its own room (middle CC). bate(q) = size of the heart"""
    mundo('ceu4_por', amb='#F0A8B0', forca=.42, rot=0, chao='#7A2A3A'); n, k = 400, 330; x = np.linspace(-4.4, 4.4, n); z = np.linspace(-2.6, 5.4, k); X, Z = np.meshgrid(x, z); dB = np.hypot(X - CB[0], Z - CB[1]) / rb(np.arctan2(Z - CB[1], X - CB[0])); dC = np.hypot(X - CC[0], Z - CC[1]) / rc(np.arctan2(Z - CC[1], X - CC[0])); h = _hexa(X, Z)
    yB = np.where(dB < 1, .20 + 1.05 * np.sqrt(np.clip(1 - dB ** 3.2, 0, 1)) + .075 * h ** .6 * np.clip((1 - dB) * 6, 0, 1), 0.); yC = np.where(dC < 1, .15 + .75 * np.sqrt(np.clip(1 - dC ** 3., 0, 1)), 0.); f = .05 * np.sin(Z * 5 + .9 * np.sin(X * 1.3)) + .03 * np.sin(X * 3.1 + Z); Y = np.where(dB < 1, yB, np.where(dC < 1, yC, -f * .6)); V = np.c_[X.ravel(), Y.ravel(), Z.ravel()]
    L_ = lambda c: np.array(lin(c)); C = np.zeros((X.size, 3)); fb = (.5 + .5 * np.sin(Z * 34 + 5 * np.sin(X * 1.1) + 2.2 * np.sin(Z * 2.1)))[..., None]; carne = L_('#C2384A') * (1 - fb) + L_('#E4626A') * fb; hh = h[..., None] ** .7; fav = L_('#FFC2BE') * (1 - hh) + L_('#E8788A') * hh; ex = (np.clip(yB / 1.2, 0, 1) ** 2)[..., None]; fav = fav * (1 - .42 * ex); gor = L_('#FFE2C8'); C = carne; anelB = np.clip(1 - np.abs(dB - 1.055) / .055, 0, 1)[..., None]; anelC = np.clip(1 - np.abs(dC - 1.07) / .06, 0, 1)[..., None]; C = C * (1 - np.clip(anelB * 2.5, 0, 1)) + gor * np.clip(anelB * 2.5, 0, 1); C = C * (1 - np.clip(anelC * 2.5, 0, 1)) + L_('#FFC9C0') * np.clip(anelC * 2.5, 0, 1); C = np.where((dB < 1)[..., None], fav, C); C = np.where((dC < 1)[..., None], L_('#8A1E38') * (1 - .3 * np.clip(yC, 0, 1)[..., None]), C)
    I = np.arange(n * k).reshape(k, n); F_ = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); m = mat('va_carne', rug=.50, esp=.22, atrib='cor'); malha('bucho', V, F_, m, liso=True, cor=C.reshape(-1, 3))
    a = np.linspace(0, 2 * PI, 130); bd = _liso('va_borda', '#FFD6BE', '#FFEBD8', .4); tubo('bB', [(CB[0] + rb(t) * math.cos(t), -.01, CB[1] + rb(t) * math.sin(t)) for t in a], .055, bd, 12); tubo('bC', [(CC[0] + rc(t) * math.cos(t), -.01, CC[1] + rc(t) * math.sin(t)) for t in a], .045, bd, 12)
    luz((-.7, -.9, 2.3), 70, '#FFE2D2', .35); luz((1.0, -1.5, 3.7), 60, '#FFC8C0', .4); luz((-2.4, -3.2, 1.0), 120, '#FFE8E0', .9); luz((-.1, .35, 1.7), 9, '#FFD0B8', .15); sol((.3, .8, -.5), 1.2, '#FFE8DC'); c = coracao_v(); solta(c, lambda q: ((CC[0] + .02, .10, CC[1] - .02), (0, .10, 0)), q0, q1)
    if bate: chaves(c, 'scale', [(q, (bate(q),) * 3) for q in range(q0 - 2, q1 + 3)])
    return c
def coracao_v():
    """glossy cartoon heart, about 1 m, front = -y"""
    v = vazio('coracao'); n, k = 72, 22; t = np.linspace(0, 2 * PI, n, endpoint=False); hx, hz = 16 * np.sin(t) ** 3 / 33., (13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)) / 33. + .06; p = np.linspace(-PI / 2, PI / 2, k); V = np.concatenate([np.c_[hx * math.cos(a) ** .7, np.full(n, .26 * math.sin(a)), hz * math.cos(a) ** .7] for a in p]); F_ = np.array([(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)]); m = mat('va_cora', '#F0283C', rug=.22, esp=.7); m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = .7; malha('cora', V, F_, m, liso=True, pai=v)
    vz = mat('va_vaso', '#3E6AD8', rug=.35, esp=.6); vr = mat('va_vaso2', '#D81E34', rug=.3, esp=.6); tubo('vs', catm([(.06, 0, .30), (.02, 0, .50), (.14, 0, .64), (.32, 0, .58), (.38, 0, .42)], 14), .060, vr, 14, v); tubo('vs2', catm([(-.14, .02, .32), (-.20, .02, .52), (-.34, .02, .62)], 10), .050, vz, 14, v); return v
ACP = lambda: mat('va_prego', '#B4BECC', rug=.32, met=.55, esp=.7); FER = lambda: mat('va_arame', '#C8743A', rug=.6, met=.3, esp=.4)
def prego(L=.62, r=.036):
    """nail along +x (point at +x), middle at the origin"""
    v = vazio('prego'); q = (0, PI / 2, 0); cil('pg', r, L * .82, (-L * .06, 0, 0), ACP(), q, 14, pai=v); cil('pg2', r, L * .14, (L * .42, 0, 0), ACP(), q, 14, r2=.001, pai=v); cil('pg3', r * 2.5, .022, (-L * .48, 0, 0), ACP(), q, 18, pai=v, bis=.005); return v
def arame(seed=0, L=.60):
    """bit of rusty wire"""
    v = vazio('arame'); r = rg(seed); n = 7; P = [(L * (i / (n - 1) - .5), r.normal(0, .035), .09 * math.sin(i * 1.9 + seed) + r.normal(0, .02)) for i in range(n)]; tubo('aw', catm(P, 40), .026, FER(), 10, v); return v
def ima3(L=1.05, r=.155):
    """cow magnet: smooth rod, red and blue half, steel caps, along x"""
    v = vazio('ima'); vm = lata_('#E8302C'); az = lata_('#2E6AE0'); ac = mat('va_aco', '#DCE4EE', rug=.2, met=.6, esp=.8); q = (0, PI / 2, 0); cil('im1', r, L * .40, (L * .20, 0, 0), vm, q, 36, pai=v, bis=.012); cil('im2', r, L * .40, (-L * .20, 0, 0), az, q, 36, pai=v, bis=.012); [cil('im3', r * .98, L * .10, (sg * L * .45, 0, 0), ac, q, 36, pai=v, bis=.035) for sg in (-1, 1)]; cil('im4', r * 1.05, .03, (0, 0, 0), ac, q, 36, pai=v, bis=.008); [texto3(t, (sg * L * .20, -r - .004, 0), .20, '#FFFFFF', emi=.8, esp=.012, pai=v) for sg, t in ((1, 'N'), (-1, 'S'))]; return v
