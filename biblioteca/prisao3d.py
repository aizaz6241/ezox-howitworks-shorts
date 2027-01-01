# prisao3d.py : prison yard with a wall of real concrete blocks (any height, a door-shaped piece that can fall out), concrete mixer, sugar and cement sacks, wheelbarrow, watchtower, cell block, cell, warden's office with a door and a cake, cement grains seen from very near
from tampa3d import *
from hotel3d import catre, beliche, planta, abj, lustre, INT, NOG2
from moeda3d import janela_r, privada, some
from trem3d import monte_a, _um, balde3
from rampa3d import fita
from livro3d import emis, luz_v
from dedo3d import vidro_m
from aviao3d import _liso
from cinzeiro3d import PRT
from elevador3d import NOG, NOG2, LATE, PRE, VERE
from refina import chao4
import interior as INT
from prisao_medidas import *
from mov import lisa, quica
Q_ = lambda c: plano.CLIPES[c]['q']
def mostra(o, f):
    """object is only there while f(q) is true"""
    for k in (o if isinstance(o, (list, tuple)) else [o]): PC3.EXTRA.append(lambda q, k=k: setattr(k, 'hide_render', not f(q)))
def mostra_v(v, f): [mostra(o, f) for o in v.children_recursive if o.type != 'EMPTY']
# ---------------------------------------------------------------- concrete blocks
def bloco_m(nome='ps_bloco', a='#8F9BB4', b='#B4BED0', suja='#6C7690', neb=None):
    """rough concrete: colour of every block x noise, pores, stains"""
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); at = s.n.new('ShaderNodeAttribute'); at.attribute_name = 'cor'; v = s.tc.outputs['Object']; n1 = s.ru(v, 2.2, 5, .62, .3); n2 = s.ru(v, 30., 4, .7); n3 = s.ru(v, (1.2, 1.2, .55), 4, .7); c = s.mi(s.fx(n1, .30, .70), a, b); c = s.mi(s.fx(n3, .58, .74, 0, .55), c, suja); c = s.mi(s.fx(n2, .62, .74, 0, .5), c, suja)
    x = s.n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; s.l.new(c, x.inputs[6]); s.l.new(at.outputs['Color'], x.inputs[7]); s.relevo(s.ma('ADD', n2, s.ma('MULTIPLY', n1, .6)), .55, .02); return s.fim(x.outputs[2], .92, .2, neb)
MASSA = lambda: mat('ps_massa', '#D6D3CC', rug=.95)
def _blocos(nome, L_, pai=None, y0=0., y1=ESPM, seed=1, m=None):
    """L_ = [(x0, x1, z0, z1)]: one mesh, every block a little different"""
    r = rg(seed); V = []; F = []; C = []
    for i, (a, b, c, d) in enumerate(L_):
        g = .009; j = r.normal(0, .004); V += [(a + g, y0 + j, c + g), (b - g, y0 + j, c + g), (b - g, y1 + j, c + g), (a + g, y1 + j, c + g), (a + g, y0 + j, d - g), (b - g, y0 + j, d - g), (b - g, y1 + j, d - g), (a + g, y1 + j, d - g)]; k = 8 * i; F += [(k, k + 3, k + 2, k + 1), (k + 4, k + 5, k + 6, k + 7), (k, k + 1, k + 5, k + 4), (k + 1, k + 2, k + 6, k + 5), (k + 2, k + 3, k + 7, k + 6), (k + 3, k, k + 4, k + 7)]; t = r.uniform(.80, 1.12); C += [(t * r.uniform(.97, 1.03), t, t * r.uniform(.97, 1.05))] * 8
    if not V: return None
    o = malha(nome, V, np.array(F), m or bloco_m(), cor=np.array(C), pai=pai); bisel(o, .016, 2, 30); return o
def fiadas(x0, x1, n, corta=None, porta=False):
    """blocks of the wall in running bond. n = courses, or n(x) for a wall in progress; corta(xm, i) True = leave this block out; porta = straight joints round the soft piece"""
    L_ = []; D_ = []
    for i in range(NF + 2):
        xs = list(np.arange(x0 - (BW / 2 if i % 2 else 0), x1 + BW, BW)); xs = sorted(set([round(min(max(x, x0), x1), 4) for x in xs]))
        if porta and i < DN: xs = sorted(set([x for x in xs] + [DX0, DX1]))
        for a, b in zip(xs, xs[1:]):
            m = (a + b) / 2
            if b - a < .03 or i >= (n(m) if callable(n) else n) or (corta and corta(m, i)): continue
            (D_ if porta and i < DN and DX0 < m < DX1 else L_).append((a, b, i * BH, (i + 1) * BH))
    return L_, D_
def muro_p(x0=XE, x1=XC, n=NF, porta=False, buraco=False, corta=None, lateral=True, seed=1, arame=False, comp=9.52):
    """the wall. porta=True returns the soft piece as its own object (turning point = its outer bottom edge); buraco=True leaves it out"""
    L_, D_ = fiadas(x0, x1, n, corta, porta or buraco); _blocos('muro', L_, seed=seed); nn = n if callable(n) else (lambda x: n); g = .022
    for k in range(int(round((x1 - x0) / BW))):       # mortar behind the faces, column by column
        a = x0 + k * BW; h = min(nn(a + BW * .25), nn(a + BW * .75)); z0 = 0.
        if (porta or buraco) and DX0 - .01 < a < DX1 - .01: z0 = DZT
        if corta and any(corta(a + u, 0) for u in (-.01, BW / 2, BW + .01)): continue
        if h * BH - z0 > .05: caixa('ms', (BW + .002, ESPM - 2 * g, h * BH - z0 - .012), (a + BW / 2, ESPM / 2, z0 + (h * BH - z0) / 2 - .004), MASSA(), bis=0)
    if lateral:
        v = vazio('lat', (XC, 0, 0)); v.rotation_euler = (0, 0, -PI / 2); S_, _ = fiadas(0., comp, nn(XC - .1)); _blocos('murol', S_, v, 0., ESPM, seed + 5); h = nn(XC - .1) * BH; caixa('ms', (comp, ESPM - 2 * g, h - .012), (comp / 2, ESPM / 2, h / 2 - .004), MASSA(), pai=v, bis=0)
        if not callable(n) and n >= NF: _blocos('canto', [(XC, XC + ESPM, i * BH, (i + 1) * BH) for i in range(n)], seed=seed + 9)
        if arame: arame_f(v, 0, comp)
    if not callable(n) and n >= NF:      # coping stones and razor wire
        cp = bloco_m('ps_capa', '#A8B0C2', '#C8CEDA'); r = rg(3); xs = np.arange(x0, x1 + .5, 1.12); o = _blocos('capa', [(a, a + 1.12, n * BH, n * BH + .12) for a in xs if not (corta and corta(a + .56, NF))], y0=-.06, y1=ESPM + .06, seed=8, m=cp)
        if arame: arame_f(None, x0, DX0 - .56 if corta else x1 + .3)
    if not porta: return None
    d = vazio('porta_s', (0, ESPM, 0)); _blocos('solta', D_, d, -ESPM, 0., seed + 2); caixa('msd', (DX1 - DX0 - .01, ESPM - 2 * g, DZT - .01), (DXM, -ESPM / 2, DZT / 2), MASSA(), pai=d, bis=0); return d
def arame_f(pai, a, b, z=NF * BH + .12):
    """posts with three straight wires and one long coil of razor wire"""
    f = ferro_velho('ps_arame', '#7C8498', '#A6AEC0', '#8A6A5A'); [caixa('pt', (.05, .05, .62), (x, ESPM / 2, z + .30), f, pai=pai, bis=.01) for x in np.arange(a + .4, b, 1.9)]; t = np.arange(0, (b - a) / .30 * 2 * PI, .42); r_ = .24; tubo('rolo', [(a + u * .30 / (2 * PI), ESPM / 2 + r_ * math.cos(u), z + .30 + r_ * math.sin(u)) for u in t], .010, f, 4, pai); [tubo('fio', [(a, ESPM / 2, z + h), (b, ESPM / 2, z + h)], .007, f, 4, pai) for h in (.10, .34, .58)]
def macaneta(pai=None, p=(0, 0, 0), s=1.):
    """old brass door handle: long plate, round neck, curved lever. Front = -y, origin = where it touches the wall; returns root and the part that turns"""
    v = vazio('mac', p, pai); v.scale = (s,) * 3; l = mat('ps_latao', '#F2B23A', rug=.26, met=.55, esp=.8, emi=.05); l2 = mat('ps_latao2', '#B87A22', rug=.4, met=.4, esp=.6); caixa('pl', (.085, .022, .34), (0, -.011, 0), l, pai=v, bis=.014); [esfera('pr', .011, (0, -.024, z), l2, v, 12) for z in (-.14, .14)]; caixa('bu', (.020, .012, .055), (0, -.021, -.085), mat('ps_fur', '#2A1E1A', rug=.9), pai=v, bis=.004); g = vazio('gir', (0, -.02, .055), v); cil('pe', .024, .085, (0, -.045, 0), l, (PI / 2, 0, 0), 20, pai=g); esfera('no', .036, (0, -.090, 0), l, g, 20); tubo('al', [(0, -.092, 0), (-.05, -.098, .004), (-.11, -.098, -.004), (-.165, -.094, .004), (-.195, -.090, .022)], .021, l, 14, g); esfera('po', .026, (-.198, -.090, .026), l, g, 16); return v, g
# ---------------------------------------------------------------- things on the building site
LARM = lambda: _um('ps_lar', lambda: ferro_n('ps_laranja', '#F0762A', '#FF9A48', '#B0501A')); TEALM = lambda: _um('ps_teal', lambda: ferro_n('ps_tealm', '#1F8A8C', '#38AEAC', '#165E66'))
def cimento_m(nome='ps_cim', a='#8E929E', b='#AEB2BA'):
    s = No(nome); v = s.tc.outputs['Object']; n = s.ru(v, 7., 5, .65, .8); c = s.mi(s.fx(n, .3, .7), a, b); s.relevo(n, .8, .05); return s.fim(c, .35, .5)
def betoneira(q0=0, q1=1, vel=.13, cheia=True):
    """concrete mixer: pear-shaped orange drum that turns round its own axis, mouth up and towards us (MIXB), gear ring, teal frame, two wheels, hand wheel"""
    v = vazio('beto', (0, 0, 0)); l, t = LARM(), TEALM(); p = PRE(); ax = Vector(tuple(MIXD)); T_ = vazio('incl', MIX, v); T_.rotation_mode = 'QUATERNION'; T_.rotation_quaternion = ax.to_track_quat('Z', 'Y'); g = vazio('tamb', (0, 0, 0), T_)
    torno('tb', [(.001, -.46), (.24, -.45), (.35, -.38), (.47, -.12), (.475, .02), (.44, .14), (.30, .46), (.285, .58), (.315, .60), (.315, .64), (.265, .64), (.265, .58), (.28, .46), (.41, .13), (.43, 0), (.30, -.32), (.001, -.36)], (0, 0, 0), l, n=48, pai=g); torno('cr', [(.47, -.075), (.52, -.075), (.52, -.005), (.47, -.005)], (0, 0, 0), p, n=48, pai=g); [caixa('dt', (.035, .045, .06), (.535 * math.cos(a), .535 * math.sin(a), -.04), p, (0, 0, a), pai=g, bis=.006) for a in np.linspace(0, 2 * PI, 40, endpoint=False)]; [caixa('ch', (.055, .02, .44), (.375 * math.cos(a), .375 * math.sin(a), .30), mat('ps_lar2', '#D85E1C', rug=.5), (0, .42, a), pai=g, bis=.01) for a in np.linspace(0, 2 * PI, 6, endpoint=False)]
    [caixa('pa', (.03, .16, .52), (.27 * math.cos(a), .27 * math.sin(a), .16), mat('ps_pa', '#A8582A', rug=.7), (0, .30, a + .4), pai=g, bis=.01) for a in (0, 2.1, 4.2)]
    if cheia: r = rg(4); n = 40; A = np.linspace(0, 2 * PI, n, endpoint=False); V = [(0, 0, .36)] + [(R * math.cos(a), R * math.sin(a), .36 + .028 * math.sin(3 * a + R * 20)) for R in (.10, .20, .31) for a in A]; malha('cim', V, [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n) for j in range(2) for i in range(n)], cimento_m(), liso=True, pai=T_)
    chaves(g, 'rotation_euler', [(q, (0, 0, vel * q)) for q in range(q0 - 2, q1 + 3)])
    x, y, z = MIX; tubo('fr1', [(x - .50, y + .30, .05), (x - .56, y + .22, z * .8), (x - .56, y + .12, z + .02)], .035, t, 12, v); tubo('fr2', [(x + .50, y - .18, .05), (x + .56, y - .10, z * .8), (x + .56, y - .02, z + .02)], .035, t, 12, v); tubo('fr3', [(x - .50, y + .30, .08), (x + .10, y + .42, .08), (x + .50, y - .18, .08)], .035, t, 12, v); tubo('fr4', [(x + .10, y + .42, .08), (x + .12, y + .46, z)], .035, t, 12, v)
    caixa('mo', (.40, .34, .36), (x + .30, y + .52, .62), mat('ps_mot', '#F2C03A', rug=.5, esp=.5), pai=v, bis=.04); [caixa('gr', (.30, .01, .02), (x + .30, y + .345, .54 + i * .05), p, pai=v, bis=0) for i in range(4)]; cil('esc', .03, .26, (x + .42, y + .60, .92), p, n=14, pai=v)
    for a, b in ((-.50, .30), (.50, -.18)): w = vazio('rw', (x + a, y + b - .02, .17), v); torno('pn', [(.10, -.05), (.17, -.045), (.18, 0), (.17, .045), (.10, .05)], (0, 0, 0), PRT(), (0, PI / 2, 0), 28, pai=w); cil('ro', .105, .07, (0, 0, 0), mat('ps_mot', '#F2C03A', rug=.5, esp=.5), (0, PI / 2, 0), 24, pai=w)
    w = vazio('vol', (x + .68, y - .06, z + .06), v); w.rotation_euler = (0, PI / 2, 0); JO.anel(.20, .016, (0, 0, 0), p, pai=w); [tubo('ra', [(0, 0, 0), (.20 * math.cos(a), .20 * math.sin(a), 0)], .011, p, 8, w) for a in np.arange(3) * 2 * PI / 3]; return v
def papel_m(nome, a, b):
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); v = s.tc.outputs['Object']; n = s.ru(v, (5, 5, 9), 4, .6, .5); s.relevo(n, .6, .03); return s.fim(s.mi(s.fx(n, .3, .7), a, b), .75, .25)
def saco_p(p=(0, 0, 0), rot=(0, 0, 0), s=1., tipo='SUGAR', pai=None):
    """paper sack lying on its back or standing (.62 x .42 x .20), with its word on it. Front face = -y when standing up"""
    v = vazio('sacop', p, pai); v.scale = (s,) * 3; v.rotation_euler = rot; ac = tipo == 'SUGAR'; m = papel_m('ps_pap' + tipo, *(('#F4F2F0', '#FFFFFF') if ac else ('#C89A62', '#DDB47C'))); almof('sc', (.46, .24, .62), (0, 0, .31), m, .085, pai=v); caixa('fx', (.40, .012, .20), (0, -.121, .33), mat('ps_fx' + tipo, '#E8402E' if ac else '#4A5A7A', rug=.7), pai=v, bis=.004); PC3.letreiro(tipo, (0, -.130, .33), .34, '#FFFFFF', pai=v, esp=.004, px=1.2, gordo=.004); [caixa('cs', (.42, .06, .02), (0, 0, z), mat('ps_cost', '#D8C8B0', rug=.9), pai=v, bis=.004) for z in (.615, .005)]; return v
def pa_t(p, rot=(0, 0, 0)):
    """shovel"""
    v = vazio('pa', p); v.rotation_euler = rot; tubo('cb', [(0, 0, .32), (0, .01, .8), (0, 0, 1.25)], .018, mat('ps_cabo', '#D89A56', rug=.6), 10, v); caixa('pu', (.16, .035, .035), (0, 0, 1.27), mat('ps_cabo', '#D89A56', rug=.6), pai=v, bis=.012); a = np.linspace(-1, 1, 9); malha('lm', [(x * .13 * (1 - .55 * max(0, .25 - z) / .25 * abs(x) * 0), -.03 * (1 - x * x), z + (.10 * x * x if z < .05 else 0)) for z in (0., .12, .24, .36) for x in a], [(j * 9 + i, j * 9 + i + 1, (j + 1) * 9 + i + 1, (j + 1) * 9 + i) for j in range(3) for i in range(8)], mat('ps_lam', '#9AA6BC', rug=.35, met=.4, esp=.6), liso=True, pai=v); return v
def carriola(p, rot=0., s=1., carga='massa'):
    """wheelbarrow with wet cement or blocks. +x = front"""
    v = vazio('carr', p); v.rotation_euler = (0, 0, rot); v.scale = (s,) * 3; m = ferro_n('ps_verde', '#3E9A5A', '#5CBE78', '#2C6A40'); w = mat('ps_cabo', '#D89A56', rug=.6); B0 = [(-.34, -.20), (.30, -.20), (.30, .20), (-.34, .20)]; B1 = [(-.50, -.34), (.56, -.34), (.56, .34), (-.50, .34)]; V = [(x, y, .30) for x, y in B0] + [(x, y, .62) for x, y in B1] + [(x * .94, y * .92, .60) for x, y in B1] + [(x * .92, y * .9, .32) for x, y in B0]; malha('cx', V, [(3, 2, 1, 0)] + [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)] + [(4 + i, 4 + (i + 1) % 4, 8 + (i + 1) % 4, 8 + i) for i in range(4)] + [(8 + i, 8 + (i + 1) % 4, 12 + (i + 1) % 4, 12 + i) for i in range(4)], m, pai=v)
    [tubo('ca', [(-1.05, y * 1.25, .60), (-.55, y * 1.15, .34), (.35, y * .7, .26), (.72, y * .28, .19)], .022, w, 10, v) for y in (-.24, .24)]; [tubo('pe', [(-.30, y, .30), (-.36, y * 1.1, .02)], .018, PRE(), 8, v) for y in (-.18, .18)]; torno('ro', [(.09, -.04), (.17, -.04), (.185, 0), (.17, .04), (.09, .04)], (.74, 0, .185), PRT(), (PI / 2, 0, 0), 28, pai=v); cil('cu', .095, .05, (.74, 0, .185), mat('ps_mot', '#F2C03A', rug=.5, esp=.5), (PI / 2, 0, 0), 22, pai=v)
    if carga == 'massa': X, Y = np.meshgrid(np.linspace(-.47, .53, 24), np.linspace(-.31, .31, 14)); I = np.arange(X.size).reshape(X.shape); Z = .56 + .13 * np.exp(-((X - .04) ** 2 * 7 + Y ** 2 * 14)) + .012 * np.sin(X * 23) * np.cos(Y * 19); malha('ma', np.c_[X.ravel(), Y.ravel(), Z.ravel()], np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4), cimento_m(), liso=True, pai=v)
    else: [_blocos('bl', [(a, a + .44, .42 + k * .2, .62 + k * .2)], v, y, y + .26, k * 3 + i) for i, (a, y, k) in enumerate(((-.40, -.28, 0), (.06, -.28, 0), (-.40, .01, 0), (.06, .01, 0), (-.18, -.14, 1)))]
    return v
def palete(p, rot=0., n=3, seed=2):
    v = vazio('pal', p); v.rotation_euler = (0, 0, rot); m = MADR('#D8A868', 1.5); [caixa('tb', (1.25, .12, .03), (0, -.40 + i * .2, .13), m, pai=v, bis=.004, eixo=0) for i in range(5)]; [caixa('vg', (.09, .92, .10), (x, 0, .06), m, pai=v, bis=.004, eixo=1) for x in (-.56, 0, .56)]; [_blocos('bp', [(-.58 + i * .58, -.02 + i * .58, .15 + k * BH, .15 + (k + 1) * BH) for i in range(2)], v, y, y + .42, seed + k * 2 + int(y > 0)) for k in range(n) for y in (-.45, .02)]; return v
def torre_vig(p, rot=0., s=1., q0=0, q1=1, noite=False, gira=None):
    """watchtower on four legs: cabin with windows all round, red roof, search light"""
    v = vazio('torrev', p); v.rotation_euler = (0, 0, rot); v.scale = (s,) * 3; f = ferro_n('ps_azf', '#4A6A94', '#6A8CB8', '#364E70'); [tubo('pe', [(sx * 1.05, sy * 1.05, 0), (sx * .80, sy * .80, 5.2)], .085, f, 10, v) for sx in (-1, 1) for sy in (-1, 1)]
    for z0, z1 in ((.4, 2.6), (2.6, 4.8)): k0, k1 = 1.05 - .25 * z0 / 5.2, 1.05 - .25 * z1 / 5.2; [tubo('x', [(-k0 * a, b * k0, z0), (k1 * a, b * k1, z1)], .035, f, 6, v) for a in (-1, 1) for b in (-1, 1)]; [tubo('y', [(b * k0, -k0 * a, z0), (b * k1, k1 * a, z1)], .035, f, 6, v) for a in (-1, 1) for b in (-1, 1)]
    w = _liso('ps_cab', '#E8DCC4', '#F6EEDC', .8); caixa('pi', (2.5, 2.5, .16), (0, 0, 5.25), f, pai=v, bis=.03); caixa('pb', (1.9, 1.9, .95), (0, 0, 5.8), w, pai=v, bis=.03); caixa('vi', (1.82, 1.82, .95), (0, 0, 6.7), mat('ps_vi%d' % noite, '#FFDB8A' if noite else '#9AD0F0', rug=.15, esp=.8, emi=2.2 if noite else .25), pai=v, bis=0); [caixa('mt', (.09, .09, 1.), (sx * x, sy * y, 6.7), w, pai=v, bis=.01) for sx, sy, x, y in [(a, b, .92, .92) for a in (-1, 1) for b in (-1, 1)] + [(0, b, 0, .92) for b in (-1, 1)] + [(a, 0, .92, 0) for a in (-1, 1)]]; torno('te', [(1.75, 7.18), (1.70, 7.28), (.001, 8.25)], (0, 0, 0), VERE(), (0, 0, PI / 4), 4, pai=v, liso=False); [tubo('gd', [(-1.22, y, 5.9), (1.22, y, 5.9)], .03, f, 8, v) for y in (-1.22, 1.22)]; [tubo('gd', [(x, -1.22, 5.9), (x, 1.22, 5.9)], .03, f, 8, v) for x in (-1.22, 1.22)]; [tubo('gp', [(x, y, 5.3), (x, y, 5.9)], .025, f, 6, v) for x in (-1.22, 0, 1.22) for y in (-1.22, 1.22)]
    h = vazio('holo', (.9, -1.22, 6.15), v); h.rotation_euler = (1.15, 0, .2); torno('ho', [(.10, -.2), (.24, .16), (.26, .16), (.26, .20)], (0, 0, 0), PRE(), n=24, pai=h); cil('hl', .235, .02, (0, 0, .15), mat('ps_hol%d' % noite, '#FFF2C0', emi=6. if noite else .6), n=24, pai=h); return v
TERRA_P = ('#C49A70', '#D8B088', '#B08660', '#E6C8A0')
def fora_p(giro=0, estrada=True, sem_arv=()):
    """the free world behind the wall: meadow, winding road, trees, hills, a little town"""
    f = lambda X, Y: np.clip((Y - 24) / 60., 0, 1) ** 1.3 * (5.5 + 2.8 * np.sin(X * .035 + 1) + 1.8 * np.sin(X * .09 + Y * .03)) - .03; terreno(f, (-260, 260, ESPM + .02, 420), (150, 150), (1.6, 4.), ('#5E9A3E', '#7CB84E', '#4E8636', '#A4D060'))
    if estrada: ys = np.r_[np.linspace(ESPM, 26, 40), np.linspace(27, 70, 26)]; cx = lambda y: DXM + 1.9 * math.sin(y * .10) * min(1, y / 8.); malha('cam', [(cx(y) + s * (.95 + .012 * y), y, float(f(np.array(cx(y)), np.array(y))) + .035) for y in ys for s in (-1, 1)], np.array([(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(ys) - 1)]), chao4('ps_cam', ('#E2C08E', '#F0D6A8', '#C8A272', '#F8E6C0'), .8, cascalho=.8, racha=.05), liso=True)
    [N.arvore((x, y, float(f(np.array(x), np.array(y)))), s, i) for i, (x, y, s) in enumerate(((-5.2, 9, 1.7), (-10, 14, 2.), (6.8, 8.5, 1.7), (9.6, 15, 2.1), (-3.0, 22, 1.8), (5.4, 24, 1.9), (-16, 24, 2.2), (15, 25, 2.2))) if i not in sem_arv]; mata(70, 200, 4., 5, .25, 2.9, c=(0, 10)); r = rg(2); P = np.c_[r.uniform(-9, 10, 620), r.uniform(.6, 9, 620), np.zeros(620)]; VD.capim(P[np.abs(P[:, 0] - DXM) > 1.1], r.uniform(.10, .30, (np.abs(P[:, 0] - DXM) > 1.1).sum()), 3, ('#6EA848', '#8CC45C', '#5A9040', '#B8DC74'), (8, 14)); [JO.flor((x, y, 0), 1.5, c, i) for i, (x, y, c) in enumerate(((-.6, 1.4, '#FFFFFF'), (-1.4, 2.2, '#FFD23E'), (3.4, 1.7, '#FF8AB8'), (4.2, 2.6, '#FFFFFF'), (-2.6, 1.6, '#FF8AB8'), (.1, 3.0, '#FFD23E')))]
def chao_p(): malha('patio', [(-60, -60, 0), (60, -60, 0), (60, .5, 0), (-60, .5, 0)], [(0, 1, 2, 3)], chao4('ps_terra', TERRA_P, .9, cascalho=1., racha=.35), [(-60, -60), (60, -60), (60, .5), (-60, .5)]); seixos((-5, 5, -5, -.1), 420, 5, ('#A89888', '#C8B8A4', '#8E8078', '#DCCDB8'))
def predio_p(y=-15., noite=False):
    """cell block behind the lens: three floors of barred windows, its front looks to +y"""
    v = vazio('bloco', (0, y, 0)); w = mtex_('ps_tij', 'tijolo', (.5, .5), alt='tijolo', fb=.4, rug=.9, tinta='#D89A84', cor_mul=1.25); caixa('pd', (34, 6, 10.4), (0, -3, 5.2), w, pai=v, bis=0); g = _liso('ps_cab', '#E8DCC4', '#F6EEDC', .8); [caixa('co', (34.4, .5, .4), (0, .05, z), g, pai=v, bis=.03) for z in (3.4, 6.8, 10.3)]; jm = mat('ps_jan%d' % noite, '#FFD98A' if noite else '#4A5E84', rug=.3, emi=1.2 if noite else .0)
    for k in range(3):
        for i in range(-6, 7):
            if k == 0 and i == 0: continue
            x, z = i * 2.4, 1.9 + k * 3.4; caixa('jn', (1.0, .06, 1.2), (x, .02, z), jm, pai=v, bis=0); [caixa('br', (.05, .05, 1.2), (x - .38 + j * .19, .08, z), PRE(), pai=v, bis=0) for j in range(5)]; caixa('pt', (1.25, .22, .12), (x, .08, z - .66), g, pai=v, bis=.02)
    caixa('pr', (1.7, .12, 2.5), (0, .05, 1.25), TEALM(), pai=v, bis=.02); return v
def patio_p(hora='dia', n=NF, porta=False, buraco=False, corta=None, arame=True, seed=1, predio=False, torre=True, estrada=True, sem_arv=()):
    """the whole yard. Returns the soft piece (porta=True) or None"""
    ceu_r(hora); chao_p(); fora_p(estrada=estrada, sem_arv=sem_arv); d = muro_p(n=n, porta=porta, buraco=buraco, corta=corta, arame=arame, seed=seed); no = hora == 'noite'
    if torre: torre_vig((-7.2, 3.4, 0), .1, .82, noite=no)
    if predio: predio_p(noite=no)
    return d
def obra(q0, q1, vel=.13, saco=True, mont=True):
    """building corner: mixer, sand, cement sacks, wheelbarrow, blocks, shovel"""
    betoneira(q0, q1, vel)
    if mont: pedras('areia', np.array([[-1.75, .0 - .75, .0]]), np.array([.62]), 3, 4, pal=['#E8C68A'], ach=(.62, .66), irr=(.10, .06), mat_=chao4('ps_areia', ('#E8C68A', '#F6DCA8', '#D0A868', '#FFF0C8'), 2., cascalho=.4, racha=0.)); pa_t((-1.55, -.98, .22), (.16, .22, .5))
    if saco: saco_p((2.36, -.62, .0), (0, 0, -.25), 1., 'CEMENT'); saco_p((2.88, -.42, .0), (0, 0, .15), 1., 'CEMENT'); saco_p((2.58, -.34, .60), (.05, .06, -.05), 1., 'CEMENT')
# ---------------------------------------------------------------- cell
def cela(q0, q1, cama=None, cama_=True, pote=None, hora='dia', aberta=False):
    """cell with painted blocks, barred window with a beam of sun, cot, shelf, toilet, tally marks. cama(q) = pose of the cot; pote(q) = how full the jar on the table is"""
    mundo('ceu4_dia', amb='#A8B8E4', forca=.46, rot=150, chao='#B49A8A'); r = rg(2); X0, X1, H_ = -2.6, 2.6, 3.0; a = bloco_m('ps_verdep', '#5E9A8E', '#78B4A6', '#4A7C74'); b = bloco_m('ps_cremep', '#E0D2B4', '#F2E8CE', '#C4B492'); n = lambda z0, z1, x0, x1: [(x0 + max(0, i * BW - (BW / 2 if k % 2 else 0)), min(x1, x0 + (i + 1) * BW - (BW / 2 if k % 2 else 0)), z0 + k * BH, z0 + (k + 1) * BH) for k in range(int(round((z1 - z0) / BH))) for i in range(int((x1 - x0) / BW) + 2) if min(x1, x0 + (i + 1) * BW - (BW / 2 if k % 2 else 0)) - (x0 + max(0, i * BW - (BW / 2 if k % 2 else 0))) > .04]
    JX, JZ = (.30, 1.42), (1.68, 2.52); fora = lambda L_: [t for t in L_ if not (JX[0] - .02 < (t[0] + t[1]) / 2 < JX[1] + .02 and JZ[0] < (t[2] + t[3]) / 2 < JZ[1])]
    v = vazio('fun', (0, YCELA, 0)); _blocos('f1', n(0, 5 * BH, X0, X1), v, 0, .3, 3, a); _blocos('f2', [(max(t[0], JX[1]) if t[0] < JX[1] < t[1] and JZ[0] < (t[2] + t[3]) / 2 < JZ[1] else t[0], min(t[1], JX[0]) if t[0] < JX[0] < t[1] and JZ[0] < (t[2] + t[3]) / 2 < JZ[1] else t[1], t[2], t[3]) for t in fora(n(5 * BH, 11 * BH, X0, X1))], v, 0, .3, 4, b)
    for s in (-1, 1):
        w = vazio('lad', (s * X1, YCELA, 0)); w.rotation_euler = (0, 0, PI / 2 if s < 0 else -PI / 2); k = n(0, 5 * BH, 0, 7.); g = n(5 * BH, 11 * BH, 0, 7.); sg = (lambda t: (-t[1], -t[0], t[2], t[3])) if s < 0 else (lambda t: t)
        if s > 0 and aberta: k, g = [t for t in k if t[1] < 1.2], [t for t in g if t[1] < 1.2]
        _blocos('l1', [sg(t) for t in k], w, 0, .3, 5 + s, a); _blocos('l2', [sg(t) for t in g], w, 0, .3, 8 + s, b)
    jt = mat('ps_junta', '#8A8478', rug=.95)
    for a, b, c, d in ((X0, JX[0], 0, H_ + .1), (JX[1], X1, 0, H_ + .1), (JX[0], JX[1], 0, JZ[0]), (JX[0], JX[1], JZ[1], H_ + .1)): caixa('jt', (b - a, .20, d - c), ((a + b) / 2, YCELA + .125, (c + d) / 2), jt, bis=0)
    caixa('jt', (.2, 9, H_ + .1), (-X1 - .125, -1.6, 1.55), jt, bis=0); caixa('jt', (.2, 1.3 if aberta else 9, H_ + .1), (X1 + .125, YCELA - .45 if aberta else -1.6, 1.55), jt, bis=0); caixa('rdp', (5.2, .04, .12), (0, YCELA - .012, .06), mat('ps_rdp', '#3E6A66', rug=.7), bis=.01, eixo=0)
    caixa('ch', (6, 9, .1), (0, -1.6, -.05), _liso('ps_chc', '#9A8E94', '#B4A8AA', .7), bis=0); caixa('tt', (6, 9, .1), (0, -1.6, 11 * BH + .05), _liso('ps_teto', '#D8D0C4', '#E8E2D6', .9), bis=0); caixa('fxa', (5.2, .03, .06), (0, YCELA - .01, 5 * BH), mat('ps_fxa', '#E8B040', rug=.6), bis=0)
    m = MADR('#A86A3E', 1.4) if False else ferro_n('ps_azf', '#4A6A94', '#6A8CB8', '#364E70'); [caixa('jv', (.08, .34, JZ[1] - JZ[0] + .16), (x, YCELA + .13, sum(JZ) / 2), m, bis=.015) for x in JX]; [caixa('jh', (JX[1] - JX[0] + .16, .34, .08), (sum(JX) / 2, YCELA + .13, z), m, bis=.015) for z in JZ]; [cil('gr', .024, JZ[1] - JZ[0], (x, YCELA + .06, sum(JZ) / 2), PRE(), n=12) for x in np.linspace(JX[0] + .16, JX[1] - .16, 5)]
    # beam of light through the window and its patch on the floor
    sol((-.42, -.62, -.66), 3.4 if hora == 'dia' else 1.2, '#FFE2B0' if hora == 'dia' else '#A8BCFF'); luz((0, -3.0, 2.5), 170, '#FFEFD8', .8); luz((-1.9, -.2, 2.5), 50, '#FFD8A8', .5); luz((1.9, -.6, 1.4), 22, '#A8C4FF', .6)
    if cama_: c = catre((-1.35, 1.38, 0), None, '#C8503E'); cama and tomba(c, cama, q0, q1)
    privada((2.02, 1.45, 0), -PI / 2 + .1, .9); r = rg(5)
    for g in range(6): x = -1.75 + (g % 3) * .42; z = 2.25 - (g // 3) * .32; [caixa('ri', (.014, .008, .19), (x + i * .055, YCELA - .005, z), mat('ps_risco', '#3A3446', rug=.9), (0, r.normal(0, .06), 0), bis=0) for i in range(4)]; caixa('ri', (.014, .008, .30), (x + .083, YCELA - .006, z), mat('ps_risco', '#3A3446', rug=.9), (0, 1.0, 0), bis=0)
    if pote is not None:
        t = vazio('mes', (.62, .55, 0)); w = MADR('#D8985A', 1.6); caixa('tp', (.86, .52, .05), (0, 0, .74), w, pai=t, bis=.012, eixo=0); [caixa('pn', (.055, .055, .72), (x, y, .36), w, pai=t, bis=.008, eixo=2) for x in (-.37, .37) for y in (-.20, .20)]; pote_v((.62, .50, .765), pote, 1.15)
def pote_v(p, f, s=1., pai=None, acha='SUGAR'):
    """glass jar with sugar inside; f(q) 0..1 = how full"""
    v = vazio('pote', p, pai); v.scale = (s,) * 3; vd = vidro_m('ps_vid', '#DFF2FA', .22); o = torno('vd', [(.001, .0), (.12, .0), (.135, .02), (.135, .26), (.11, .30), (.11, .335)], (0, 0, 0), vd, n=36, pai=v); o['semz'] = 1; am = acucar_m(); u = torno('ac', [(.001, .0), (.118, .0), (.122, .10), (.122, .92), (.06, .99), (.001, 1.)], (0, 0, .012), am, n=32, pai=v); PC3.EXTRA.append(lambda q: setattr(u, 'scale', (1, 1, max(.004, .27 * f(q))))); torno('bo', [(.108, .30), (.125, .30), (.125, .325), (.108, .325)], (0, 0, 0), vd, n=36, pai=v)['semz'] = 1; return v
def acucar_m():
    if 'ps_acuc' in bpy.data.materials: return bpy.data.materials['ps_acuc']
    s = No('ps_acuc'); n = s.ru(s.tc.outputs['Object'], 60., 3, .7); s.relevo(n, .5, .008); m = s.fim(s.mi(s.fx(n, .35, .7), '#E8ECF6', '#FFFFFF'), .7, .6); s.b.inputs['Emission Color'].default_value = cor4('#FFFFFF'); s.b.inputs['Emission Strength'].default_value = .10; return m
# ---------------------------------------------------------------- office
def bolo_f(p=BOLO, s=1., falta=(-2.25, -1.15), pai=None):
    """pink birthday cake on a stand, one big piece missing (angles falta, -pi/2 = towards the lens)"""
    v = vazio('bolo', p, pai); v.scale = (s,) * 3; torno('pr', [(.001, 0), (.15, 0), (.13, .02), (.04, .04), (.035, .09), (.10, .115), (.33, .125), (.345, .145), (.001, .145)], (0, 0, 0), mat('ps_porc', '#8AD4E8', rug=.25, esp=.7), n=48, pai=v); a0, a1 = falta[1], falta[0] + 2 * PI; A = np.linspace(a0, a1, 56); n = len(A)
    def setor(r0, z0, z1, m, nome):
        V = [(0, 0, z0), (0, 0, z1)] + [(r0 * math.cos(a), r0 * math.sin(a), z) for z in (z0, z1) for a in A]; F = [(0, 2 + i + 1, 2 + i) for i in range(n - 1)] + [(1, 2 + n + i, 2 + n + i + 1) for i in range(n - 1)] + [(2 + i, 3 + i, 3 + n + i, 2 + n + i) for i in range(n - 1)] + [(0, 2, 2 + n, 1), (0, 1, 1 + 2 * n, 1 + n)]; malha(nome, V, F, m, pai=v)
    sp, cr, pk = mat('ps_massa_b', '#F6C878', rug=.9), mat('ps_creme', '#FFF6E8', rug=.6), mat('ps_rosa', '#FF8FB4', rug=.4, esp=.5); z = .147
    for i, (h, m) in enumerate(((.085, sp), (.022, cr), (.085, sp), (.022, mat('ps_gel', '#E8384A', rug=.3, esp=.6)), (.075, sp))): setor(.272, z, z + h, m, 'cam%d' % i); z += h
    V = []; k = [(.285, .147), (.295, .20), (.292, z - .02), (.27, z + .018), (.0, z + .022)]; V = [(r_ * math.cos(a), r_ * math.sin(a), h) for r_, h in k for a in A]; malha('cob', V, np.array([(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(len(k) - 1) for i in range(n - 1)]), pk, liso=True, pai=v); setor(.273, z, z + .020, pk, 'tp')
    for a in np.linspace(a0 + .22, a1 - .22, 9): x, y = .225 * math.cos(a), .225 * math.sin(a); torno('ch', [(.040, 0), (.044, .015), (.028, .035), (.010, .05), (.001, .055)], (x, y, z + .015), cr, n=14, pai=v); esfera('ce', .026, (x, y, z + .075), mat('ps_cer', '#E0202E', rug=.2, esp=.8), v, 14)
    [esfera('go', (.018, .018, .03 + .02 * (i % 3)), (.292 * math.cos(a), .292 * math.sin(a), z - .035 - .012 * (i % 3)), cr, v, 10) for i, a in enumerate(np.linspace(a0 + .08, a1 - .08, 26))]; return v
def escrit(q0, q1, bolo=True, porta_mac=None, abajur=True, luz_=1.):
    """warden's office: green wallpaper, dark wood, big desk, window over the yard, door with a brass handle on the left, trophies, portrait frame"""
    mundo('ceu4_dia', amb='#C8BCE0', forca=.50, rot=150, chao='#B08A78'); y1 = 2.42; H_ = 3.2; caixa('ch', (9, 9, .1), (0, -1.4, -.05), mtex_('h_parq3', 'parquet', (.5, .5), rug=.35, esp=.4, tinta='#E0A87A', cor_mul=1.1), bis=0); g = _liso('ps_vpap', '#3F8A7A', '#4E9C8A', .85); w = NOG(); w2 = NOG2(); jx = (.55, 2.05); jz = (1.18, 2.52)
    for a, b, c, d in ((-4.4, jx[0], 0, H_), (jx[1], 4.4, 0, H_), (jx[0], jx[1], 0, jz[0]), (jx[0], jx[1], jz[1], H_)): caixa('pf', (b - a, .2, d - c), ((a + b) / 2, y1 + .1, (c + d) / 2), g, bis=0)
    [caixa('pl', (.2, 9, H_), (s * 3.4, -1.6, H_ / 2), g, bis=0) for s in (-1, 1)]; caixa('tt', (9, 9, .1), (0, -1.4, H_ + .05), _liso('h_teto', '#F2E6DA', '#FBF2E8', .9), bis=0); caixa('sn', (7, .22, .14), (0, y1 - .10, H_ - .07), w, bis=.04, eixo=0); gx = np.arange(-4.2, 4.3, .22); [caixa('ls', (.022, .012, H_ - .95), (x, y1 - .004, .95 + (H_ - .95) / 2), mat('ps_lis', '#5CB09C', rug=.8), bis=0) for x in gx if not (jx[0] - .1 < x < jx[1] + .1) and not (PORTA[0] - .62 < x < PORTA[0] + .62)]
    for a, b in ((-3.4, PORTA[0] - .60), (PORTA[0] + .60, 3.4)): caixa('lm', (b - a, .06, .92), ((a + b) / 2, y1 - .02, .46), w2, bis=0); caixa('lt', (b - a, .09, .06), ((a + b) / 2, y1 - .03, .94), w, bis=.015, eixo=0); [caixa('lp', (.42, .03, .60), (x, y1 - .055, .46), w, bis=.02) for x in np.arange(a + .35, b - .2, .55)]
    [caixa('jv', (.11, .24, jz[1] - jz[0] + .2), (x, y1, sum(jz) / 2), w, bis=.02, eixo=2) for x in jx]; [caixa('jh', (jx[1] - jx[0] + .3, .26, .11), (sum(jx) / 2, y1, z), w, bis=.02, eixo=0) for z in jz]; caixa('jm', (.05, .08, jz[1] - jz[0]), (sum(jx) / 2, y1, sum(jz) / 2), w, bis=0); caixa('jm', (jx[1] - jx[0], .08, .05), (sum(jx) / 2, y1, 1.95), w, bis=0); vz = vazio('fj', (3.0, 13., -2.4)); torre_vig((1.2, 12.5, -3.1), .2, .62); malha('gf', [(-60, 5, -3.2), (60, 5, -3.2), (60, 200, -3.2), (-60, 200, -3.2)], [(0, 1, 2, 3)], mat('ps_fg', '#86B45E', rug=1.)); caixa('mf', (30, .4, 2.6), (0, 17, -1.9), bloco_m(), bis=0)
    x, y = PORTA; m = NOG2(); caixa('po', (1.0, .07, 2.12), (x, y + .02, 1.06), w, bis=.01, eixo=2); [caixa('pp', (.34, .03, h), (x + s * .22, y - .02, z), m, bis=.02, eixo=2) for s in (-1, 1) for h, z in ((.72, 1.62), (.62, .52))]; [caixa('pb', (.12, .16, 2.24), (x + s * .56, y + .02, 1.12), m, bis=.02, eixo=2) for s in (-1, 1)]; caixa('pt', (1.24, .16, .13), (x, y + .02, 2.25), m, bis=.02, eixo=0)
    if porta_mac is not False: v, _ = macaneta(None, MACP, 1.35); porta_mac and mostra_v(v, porta_mac)
    dk = vazio('mesa', (MESA[0], MESA[1], 0)); almof('tp', (2.05, .95, .08), (0, 0, .80), w, .02, pai=dk); [caixa('ga', (.52, .82, .74), (s * .70, 0, .38), w2, pai=dk, bis=.02) for s in (-1, 1)]; caixa('fr', (.92, .05, .62), (0, -.34, .46), w2, pai=dk, bis=.01); [almof('gv', (.42, .03, .20), (s * .70, -.42, .15 + k * .23), w, .012, pai=dk) for s in (-1, 1) for k in range(3)]; [cil('px', .022, .04, (s * .70, -.45, .15 + k * .23), LATE(), (PI / 2, 0, 0), 12, pai=dk) for s in (-1, 1) for k in range(3)]
    t = vazio('tel', (.78, .62, .84)); almof('tb', (.26, .22, .10), (0, 0, .05), VERE(), .03, pai=t); tubo('tf', [(-.15, 0, .15), (-.10, 0, .19), (.10, 0, .19), (.15, 0, .15)], .035, VERE(), 12, t); cil('td', .07, .02, (0, -.09, .09), mat('ps_creme', '#FFF6E8', rug=.6), (PI / 2 - .5, 0, 0), 22, pai=t); abajur and abj((-.82, .72, .84), '#FFC46A', 16); planta((2.75, 1.75, 0), .95, 6); INT.moldura((-.12, y1 - .05, 2.10), .78, .92, .07, tela=(mat('ps_ret', '#E8C890', rug=.8), (0, 0, 1, 1)))
    if bolo: bolo_f()
    luz((0, -2.8, 2.6), 260 * luz_, '#FFEAD0', .8); luz((-2.3, -.4, 2.5), 60 * luz_, '#FFD0A0', .5); sol((.35, .55, -.75), 1.6, '#FFF0D8')
# ---------------------------------------------------------------- inside the cement
def grao_m(nome='ps_grao', a='#7E8AA8', b='#B0BACE'):
    s = No(nome); v = s.tc.outputs['Object']; n = s.ru(v, 3.2, 5, .65); n2 = s.ru(v, 18., 3, .7); c = s.mi(s.fx(n, .32, .68), a, b); c = s.mi(s.fx(n2, .60, .72, 0, .5), c, '#5E6884'); s.relevo(n, .6, .06); return s.fim(c, .6, .5)
def grao(p, r, seed=0, m=None, pai=None):
    """one grain of cement: lumpy stone"""
    V, F = ico(4); g = rg(seed); d = 1 + .10 * np.sin(V @ g.normal(0, 2.2, 3) + seed) + .07 * np.sin(V @ g.normal(0, 4., 3) + 2 * seed) + .03 * np.sin(V @ g.normal(0, 9., 3)); o = malha('grao', V * d[:, None] * r, F, m or grao_m(), liso=True, pai=pai); o.location = p; return o
def cubos(n, R, seed=0, t=.075, pai=None, m=None):
    """shell of sugar crystals round a grain of radius R"""
    r = rg(seed); k = np.arange(n) + .5; ph = np.arccos(1 - 2 * k / n); th = PI * (1 + 5 ** .5) * k; D_ = np.c_[np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)]; V = []; F = []; C8 = np.array([(x, y, z) for z in (-1, 1) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))], float); f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    for i, d in enumerate(D_): q_ = np.linalg.qr(np.c_[d, r.normal(0, 1, (3, 2))])[0]; V.append(C8 * t * r.uniform(.75, 1.25) @ q_.T + d * R); F += [tuple(8 * i + j for j in g) for g in f]
    o = malha('acuc', np.concatenate(V), np.array(F), m or cristal_m(), pai=pai); bisel(o, .010, 2, 30); return o
def cristal_m():
    if 'ps_crist' in bpy.data.materials: return bpy.data.materials['ps_crist']
    m = mat('ps_crist', '#FFFFFF', rug=.12, esp=.9, emi=.22, cor_emi='#DCEBFF'); return m
def dentro_c(q0, q1, cor=('#2E6E9A', '#5AB4D4')):
    """under water between the grains: blue murk, light from above"""
    mundo('ceu4_dia', amb='#A8D8F4', forca=.75, chao='#4A6A94'); s = No('ps_fundo'); X = s.sep(s.tc.outputs['Object']); n = s.ru(s.tc.outputs['Object'], .5, 4, .6, .6); c = s.mi(s.fx(s.ma('ADD', X[2], s.ma('MULTIPLY', n, 1.6)), -2.2, 4.4), cor[0], cor[1]); s.l.new(c, s.b.inputs['Emission Color']); s.b.inputs['Emission Strength'].default_value = .85; m = s.fim(s.mi(0., '#000000', '#000000'), 1., 0.); malha('fdo', [(-20, 7, -20), (20, 7, -20), (20, 7, 20), (-20, 7, 20)], [(0, 1, 2, 3)], m); sol((.35, .60, -.72), 3.4, '#FFF4DC'); luz((-2.6, -3.4, 2.4), 260, '#FFFFFF', 1.); luz((2.8, -1.5, -1.4), 80, '#8AD0FF', 1.)
