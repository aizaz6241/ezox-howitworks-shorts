# dx_kheer3d.py : open red car (dashboard, pedals, key, gear lever, handbrake), steel pot full of kheer that sloshes, city flyover that comes down to a street, day houses with shops and roof tanks, auto-rickshaw, fruit cart, marigold garland
from livro3d import *
from carro3d import _loft, _anelx, anda_rodas, roda_c
from aviao3d import _liso, almof, clona
from rua3d import _taboa, fio, arbusto, carro_t
from dx_chai3d import muitos, emis, m_, FERRO, ACO_, PRETO_, LATAO_
from tampa3d import solta
from rampa3d import asfalto_m
import pecas3 as PC3
from dx_kheer_medidas import *
R90 = math.pi / 2
Q_ = lambda c: plano.CLIPES[c]['q']
def k_(nome, cor, **k): return mat('kh_' + nome, cor, **dict(dict(rug=.5, esp=.45), **k))
def LATA(cor='#EE3E2E'):
    m = k_('lata' + cor, cor, rug=.22, esp=.7); m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = .6; return m
CROMO = lambda: mat('cromo', '#C9D2DE', rug=.16, met=.9, esp=.8)
def chapa(nome, P, y, t, m, pai=None, bis=.012):
    """flat plate cut out in the xz plane (P = outline), thickness t, middle at y"""
    n = len(P); V = [(x, y - t / 2, z) for x, z in P] + [(x, y + t / 2, z) for x, z in P]; o = malha(nome, V, [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(k, n + k, n + (k + 1) % n, (k + 1) % n) for k in range(n)], m, pai=pai); bis and bisel(o, bis); return o
def genda(P, r=.034, pai=None, seed=1, cores=('#FF9A1E', '#FFC22E', '#F2701A')):
    """garland of marigolds along the points P"""
    P = catm(np.array(P, float), max(8, int(sum(np.linalg.norm(np.diff(np.array(P, float), axis=0), axis=1)) / (r * 1.45)))); o = pedras('genda', P - [0, 0, r * .8], np.full(len(P), r), seed, 2, pal=list(cores), ach=(.85, 1.), irr=(.25, .15)); o.parent = pai; return o
# ---------------------------------------------------------------- the pot
def pateela(p=POTE, pai=None, s=1., nivel=None, q0=0, q1=1, pinga=True):
    """steel cooking pot, ring handles to +y and -y, creamy kheer with nuts. nivel(q) -> (turn round x, turn round y, lift) makes it slosh"""
    v = vazio('pateela', p, pai); v.scale = (s,) * 3; a = mat('kh_panela', '#C9D4E2', rug=.20, met=.85, esp=.8); R, H_ = RP, HP
    torno('corpo', [(.001, 0), (R * .80, 0), (R * .93, .02), (R, .07), (R, H_ - .02), (R * 1.13, H_), (R * 1.13, H_ + .012), (R * .975, H_ - .004), (R * .975, .05), (.001, .05)], (0, 0, 0), a, n=56, pai=v); [torno('fx', [(R + .002, z), (R + .007, z + .006), (R + .002, z + .012)], (0, 0, 0), a, n=56, pai=v) for z in (.085, .175)]
    for sg in (-1, 1): t = np.linspace(-R90, R90, 14); tubo('alca', [(math.sin(x) * .062, sg * (R * 1.0 + .012 + .070 * math.cos(x)), H_ * .74 + .012) for x in t], .012, a, 10, v); [esfera('reb', .016, (sx * .062, sg * (R + .006), H_ * .74 + .012), a, v, 12) for sx in (-1, 1)]
    k = vazio('kheer', (0, 0, H_ - .045), v); c = k_('kheer', '#FFF3DC', rug=.35, esp=.5, emi=.10); r_ = R * .985; n = 48; rr = np.linspace(0, 1, 9); an = np.linspace(0, 2 * np.pi, n, endpoint=False); V = [(x * r_ * math.cos(b), x * r_ * math.sin(b), .010 * math.sin(x * 9 + b * 3) * x + .006 * math.cos(b * 5 + 1) * x) for x in rr for b in an]; I = np.arange(9 * n).reshape(9, n); J = np.roll(I, -1, 1); malha('kh', V, np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4), c, liso=True, pai=k)
    torno('sob', [(r_, .002), (r_ * .99, -.16)], (0, 0, 0), c, n=n, pai=k); g = rg(4); m = 46; d = r_ * .90 * np.sqrt(g.random(m)); b = g.uniform(0, 6.28, m); o = pedras('nozes', np.c_[d * np.cos(b), d * np.sin(b), np.full(m, .002)], g.uniform(.007, .015, m), 5, 1, pal=['#7EB83E', '#5E9A2E', '#D8963E', '#F0C070', '#B8622A'], ach=(.5, .8)); o.parent = k
    [tubo('acaf', [(x, y, .012), (x + .018 * math.cos(w), y + .018 * math.sin(w), .017)], .0022, k_('kesar', '#F2701A', emi=.2), 5, k) for x, y, w in zip(d[:14] * .9 * np.cos(b[:14] + 1), d[:14] * .9 * np.sin(b[:14] + 1), b[:14] * 3)]
    if nivel: solta(k, lambda q: ((0, 0, H_ - .045 + nivel(q)[2]), (nivel(q)[0], nivel(q)[1], 0)), q0, q1)
    return v, k
# ---------------------------------------------------------------- the car
def gaari(q0=0, q1=1, pos=None, gira=None, pote=True, nivel=None, freio=None, marcha=None, pedal=None, vira=None, chave_=True, cor='#EE3E2E', caixas=True, trava=None, brilho_hb=None, farois=1.2):
    """open red car, one door opening on each side. pos(q) -> pose; gira(q) = metres travelled; trava(q) True = back wheels stand still; nivel -> pateela; freio(q) 0..1 handbrake; marcha(q) -> (forward, side) of the gear lever; pedal(q) 0..1 brake pedal; vira(q) = turn of the steering wheel"""
    v = vazio('gaari'); m = LATA(cor); cr = CROMO(); pr = k_('preto', '#26232E', rug=.7); est = k_('estofo', '#F3DDB4', rug=.6); est2 = k_('estofo2', '#C98A4A', rug=.6); pn = k_('painel', '#FBEFD8', rug=.4, esp=.5); D_ = {}
    LADO = [(-1.70, .44), (.64, .44), (.64, 1.05), (.44, 1.05), (.36, .98), (.27, .68), (.18, .62), (-.36, .62), (-.47, .68), (-.56, .98), (-.66, 1.04), (-1.70, 1.04)]
    for s in (-1, 1): chapa('lado', LADO, s * .73, .06, m, v, .02); tubo('fr', [(x, s * .73, z + .012) for x, z in LADO[2:]], .017, cr, 10, v); caixa('estr', (1.25, .22, .05), (0, s * .84, .40), pr, pai=v, bis=.02)
    caixa('assoal', (2.34, 1.42, .05), (-.53, 0, .47), pr, pai=v, bis=0); chapa_t = caixa('tras', (.06, 1.46, .60), (-1.69, 0, .74), m, pai=v, bis=.02); caixa('fogo', (.05, 1.40, .58), (.62, 0, .74), m, pai=v, bis=0)
    _loft('capo', [_anelx(x, w, a, b) for x, w, a, b in ((.62, .66, .46, 1.08), (.90, .62, .46, 1.08), (1.30, .56, .46, 1.06), (1.58, .52, .47, 1.02), (1.68, .49, .49, .98), (1.70, .46, .52, .94), (1.702, .004, .74, .76))], m, v); [tubo('vinco', [(x, s * w, z) for x, w, z in ((.70, .30, 1.10), (1.1, .28, 1.09), (1.5, .26, 1.055), (1.66, .24, 1.0))], .009, cr, 8, v) for s in (-1, 1)]
    # nose: cream face with four chrome bars, round lamps, bumper with two horns, garland
    almof('cara', (.05, .56, .30), (1.705, 0, .74), pn, .02, pai=v); [tubo('gr', [(1.745, -.24, z), (1.760, 0, z), (1.745, .24, z)], .014, cr, 10, v) for z in (.64, .71, .78, .85)]
    for s in (-1, 1):
        torno('faro', [(.001, -.10), (.09, -.09), (.128, -.01), (.135, .05), (.112, .06)], (1.68, s * .44, .82), m, (0, R90, 0), 32, v); torno('faroa', [(.108, .05), (.138, .05), (.138, .072), (.108, .078)], (1.68, s * .44, .82), cr, (0, R90, 0), 32, v); esfera('farov', (.040, .106, .106), (1.735, s * .44, .82), k_('farol%.1f' % farois, '#FFF4C4', rug=.1, esp=.8, emi=farois), v, 22); esfera('pisca', (.03, .045, .045), (1.72, s * .50, .60), k_('pisca', '#FF9A1E', rug=.2, emi=.8), v, 14); esfera('lant', (.035, .06, .08), (-1.73, s * .60, .80), k_('lant', '#FF3A2A', rug=.2, emi=1.0), v, 14)
    [tubo('para', [(sx * (1.84 - .10 * abs(y / .82) ** 3), y, .44) for y in np.linspace(-.84, .84, 17)], .050, cr, 14, v) for sx in (1, -1)]; [almof('garra', (.06, .055, .20), (1.86, s * .30, .46), cr, .025, pai=v) for s in (-1, 1)]; almof('chapa_n', (.02, .44, .13), (1.885, 0, .44), k_('chapan', '#FFF7DC'), .01, pai=v)
    genda([(1.74, -.46, 1.00), (1.80, -.24, .86), (1.82, 0, .80), (1.80, .24, .86), (1.74, .46, 1.00)], .036, v)
    # mudguards
    for sx in (XE, -XE):
        for s in (-1, 1): a = np.radians(np.linspace(8, 172, 18)); R = RD + .11; chapas = [(sx + R * math.cos(t), R * .94 * math.sin(t) + RD) for t in a]; V = [(x, s * y, z) for x, z in chapas for y in (.60, .93)]; o = malha('guarda', V, np.array([(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(17)]), m, liso=True, pai=v); b = o.modifiers.new('s', 'SOLIDIFY'); b.thickness = .035; tubo('gf', [(x, s * .93, z) for x, z in chapas], .018, m, 8, v)
    R_ = [roda_c((sx, s * YE, RD), v, RD) for sx in (XE, -XE) for s in (-1, 1)]; D_['rodas'] = R_
    if gira:
        g2 = gira
        if trava:
            t_ = {}; ac = gira(q0 - 2); ant = ac
            for q in range(q0 - 2, q1 + 3): d = gira(q) - ant; ant = gira(q); ac += 0 if trava(q) else d; t_[q] = ac
            g2 = lambda q: t_[q]
        anda_rodas(R_[:2], gira, q0, q1, RD); anda_rodas(R_[2:], g2, q0, q1, RD)
    es = vazio('estepe', (-1.80, 0, .86), v); es.rotation_euler = (0, 0, R90); roda_c((0, 0, 0), es, .33)
    # windscreen folded down on the bonnet
    [tubo('pb', P, .020, cr, 10, v) for P in ([(.66, -.58, 1.13), (1.10, -.56, 1.13)], [(.66, .58, 1.13), (1.10, .56, 1.13)], [(.66, -.58, 1.13), (.66, .58, 1.13)], [(1.10, -.56, 1.13), (1.10, .56, 1.13)], [(.66, 0, 1.13), (1.10, 0, 1.13)])]; caixa('pbv', (.42, 1.10, .008), (.88, 0, 1.125), k_('vidro', '#A8D8EE', rug=.05, esp=.9), pai=v, bis=0)
    # dashboard, steering wheel, key, pedals, levers
    almof('dash', (.20, 1.40, .20), (.54, 0, 1.00), pn, .06, pai=v); caixa('dash2', (.02, 1.30, .025), (.435, 0, 1.00), cr, pai=v, bis=.008); [(cil('mo', .062, .02, (.432, y, 1.02), k_('mostr', '#FFFDF2', emi=.3), (0, R90, 0), 26, pai=v), torno('moa', [(.060, -.014), (.074, -.014), (.074, .014), (.060, .014)], (.428, y, 1.02), cr, (0, R90, 0), 26, v)) for y in (-.28, -.44)]
    w = vazio('volante', VOL, v); w.rotation_mode = 'YXZ'; a = np.linspace(0, 2 * np.pi, 41); tubo('aro', [(math.cos(x) * .19, math.sin(x) * .19, 0) for x in a], .018, k_('volante', '#3A2A2E', rug=.4, esp=.6), 12, w); [tubo('raio', [(0, 0, -.02), (math.cos(x) * .19, math.sin(x) * .19, 0)], .012, cr, 8, w) for x in (.5, 2.6, 4.7)]; cil('buz', .05, .03, (0, 0, -.005), pn, n=22, pai=w); tubo('col', [VOL, (.52, -.36, .92)], .024, pr, 10, v)
    for q in ([q0 - 2, q1 + 2] if not vira else range(q0 - 2, q1 + 3)): w.rotation_euler = (0, -1.02, vira(q) if vira else 0); w.keyframe_insert('rotation_euler', frame=q)
    if chave_: cil('ign', .024, .03, (CH[0] + .012, CH[1], CH[2]), cr, (0, R90, 0), 18, pai=v); caixa('chv', (.05, .012, .034), (CH[0] - .02, CH[1], CH[2]), LATAO_(), pai=v, bis=.004); tubo('chl', [(CH[0] - .045, CH[1], CH[2]), (CH[0] - .05, CH[1], CH[2] - .07)], .004, cr, 6, v); esfera('chb', .022, (CH[0] - .05, CH[1], CH[2] - .085), k_('chav', '#FF6A9A'), v, 14)
    pd = vazio('pedal', PED, v); almof('pdl', (.03, .11, .13), (0, 0, 0), k_('borr', '#1E1B24', rug=.9), .012, (0, -.35, 0), pd); [caixa('pdr', (.008, .10, .010), (-.020, 0, z), k_('borr2', '#5A5666', rug=.8), (0, -.35, 0), .003, pd) for z in (-.04, 0, .04)]; tubo('pdh', [(.01, 0, .02), (.06, 0, .16), (.09, 0, .34)], .012, ACO_(), 8, pd); caixa('emb', (.03, .09, .10), (.53, -.26, .66), k_('borr', '#1E1B24', rug=.9), (0, -.35, 0), .01, v)
    if pedal: solta(pd, lambda q: (tuple(np.array(PED) + (np.array(PEDF) - np.array(PED)) * pedal(q)), (0, .25 * pedal(q), 0)), q0, q1)
    almof('cons', (.86, .17, .22), (-.12, 0, .69), k_('cons', '#4A3A44', rug=.6), .04, pai=v)
    h = vazio('hb', HB, v); tubo('hbl', [(0, 0, 0), (LHB - .13, 0, 0)], .013, cr, 10, h); cil('hbg', .030, .17, (LHB - .06, 0, 0), k_('hbg', '#E8322E', rug=.5), (0, R90, 0), 18, pai=h, bis=.008); cil('hbb', .016, .03, (LHB + .035, 0, 0), k_('hbb', '#FFD23E', emi=.3), (0, R90, 0), 14, pai=h); solta(h, lambda q: (HB, (0, -(.10 + .85 * (freio(q) if freio else 0.)), 0)), q0, q1)
    g = vazio('gear', GB, v); torno('fole', [(.055, -.02), (.050, .02), (.030, .05), (.020, .07)], (0, 0, 0), k_('fole', '#2A2630', rug=.8), n=18, pai=g); gl_ = vazio('gl', (0, 0, 0), g); ps = ponta_gear((0, 0)); d0 = np.array(ps) - np.array(GB); tubo('gh', [(0, 0, 0), tuple(d0 * .9)], .010, cr, 8, gl_); esfera('gb', .036, tuple(d0), k_('gb', '#FFFDF2', rug=.2, esp=.7), gl_, 18)
    if marcha: solta(gl_, lambda q: ((0, 0, 0), (-math.atan(.09 * marcha(q)[1] / d0[2]), math.atan(.10 * marcha(q)[0] / d0[2]), 0)), q0, q1)
    # seats
    for y in (-.36, .36): almof('ass', (.50, .54, .18), (-.16, y, .76), est, .06, pai=v); almof('enc', (.15, .54, .50 if y < 0 else .42), (-.47, y, 1.00 if y < 0 else .94), est, .06, (0, -.14, 0), v); caixa('viv', (.16, .55, .03), (-.47, y, .84), est2, (0, -.14, 0), .01, v)
    almof('ass_t', (.52, 1.26, .22), (-1.20, 0, .82), est, .07, pai=v); almof('enc_t', (.16, 1.30, .56), (-1.54, 0, 1.12), est, .07, (0, -.14, 0), v); [caixa('vt', (.012, .02, .46), (-1.452, y, 1.12), est2, (0, -.14, 0), .004, v) for y in (-.32, 0, .32)]
    if caixas:   # boxes of sweets on the free front seat
        for i, (z, c_, dx, a_) in enumerate(((.90, '#F06AA0', 0, .1), (1.00, '#3EB0A0', .02, -.12))): b = vazio('cx', (-.14 + dx, .36, z), v); b.rotation_euler = (0, 0, a_); almof('c', (.32, .38, .095), (0, 0, 0), k_('mith' + c_, c_), .012, pai=b); caixa('f1', (.325, .04, .10), (0, 0, .001), LATAO_(), pai=b, bis=.004); caixa('f2', (.04, .385, .10), (0, 0, .001), LATAO_(), pai=b, bis=.004)
    if pote: D_['pote'], D_['kheer'] = pateela(POTE, v, 1., nivel, q0, q1)
    if pos: solta(v, pos, q0, q1)
    return v, D_
# ---------------------------------------------------------------- the city
def novo_(fn):
    """everything fn() builds hangs on one empty, so it can be copied with clona"""
    a = set(bpy.data.objects); fn(); v = vazio('nv'); [setattr(o, 'parent', v) for o in list(bpy.data.objects) if o not in a and o is not v and o.parent is None]; return v
CASAS = ('#F6CE8E', '#F2A08E', '#8ED0C6', '#FBEBC4', '#A9A6E0', '#F4AEC2', '#9ACBEE', '#CFE09A')
def reboco(cor):
    """painted house wall in one clear colour: soft clouds, rain streaks under the edges"""
    nome = 'kh_reb' + cor
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); v = s.tc.outputs['Object']; a = s.ru(v, .35, 4, .6); b = s.ru(v, (1.6, 1.6, .16), 5, .65); g = s.ru(v, 14., 3, .7); h = [int(cor[i:i + 2], 16) for i in (1, 3, 5)]; esc = '#%02X%02X%02X' % tuple(int(x * .86) for x in h); suj = '#%02X%02X%02X' % tuple(int(x * .66) for x in h); c = s.mi(s.fx(a, .32, .68), esc, cor); c = s.mi(s.fx(b, .56, .74, 0, .55), c, suj); s.relevo(g, .25, .01); return s.fim(c, .92, .1)
def tanque_t(p, pai=None, cor='#23222C', r=.62, h=1.15):
    """black roof water tank with rings"""
    v = vazio('tq', p, pai); P = [(.001, 0), (r, 0)]
    for i in range(7): z = h * (i + .5) / 7; P += [(r, z - .05), (r + .035, z - .025), (r + .035, z + .025), (r, z + .05)]
    P += [(r, h), (r * .85, h + .10), (r * .35, h + .20), (r * .33, h + .28), (.001, h + .28)]; torno('t', P, (0, 0, .35), k_('tanq' + cor, cor, rug=.45, esp=.5), n=24, pai=v); [caixa('p', (.10, .10, .36), (a * r * .7, b * r * .7, .18), k_('cim', '#C8BEB4', rug=.9), pai=v, bis=0) for a in (-1, 1) for b in (-1, 1)]; return v
def predio_d(w, dp, h, cor, seed=0, loja=True):
    """day house of the town: front towards -y, windows, balconies, shop with shutter and awning on the ground floor, roof with parapet, tank, washing line. Returns the root (at the origin)"""
    r = rg(seed + 50); v = vazio('pd', (0, 0, 0)); pr = reboco(cor); br = k_('branco', '#FFF8EC', rug=.7); vd = k_('vidro_p', '#3E6E92', rug=.15, esp=.8); c2 = ('#2E8C94', '#C8503A', '#3E6EC8', '#8A5AB8', '#D89A2A', '#3E9A5E')[seed % 6]; gr = k_('ferro' + c2, c2, rug=.5)
    caixa('c', (w, dp, h), (0, dp / 2, h / 2), pr, pai=v, bis=.03); na = max(1, int((h - .4) // 3.1)); n = max(2, int(w / 2.3)); X = [(i - (n - 1) / 2) * w / n for i in range(n)]; [caixa('laje', (w + .24, dp + .24, .14), (0, dp / 2, z), br, pai=v, bis=.02) for z in [3.2 + 3.1 * k for k in range(na)] if z < h + .1]; caixa('plat', (w + .1, .16, .7), (0, .05, h + .35), pr, pai=v, bis=.02); [caixa('plat2', (.16, dp, .7), (s * (w / 2 - .05), dp / 2, h + .35), pr, pai=v, bis=.02) for s in (-1, 1)]
    J = [(x, -.02, 4.7 + 3.1 * k) for k in range(na - 1) for x in X] + ([] if loja else [(x, -.02, 1.7) for x in X])
    def junta_(nome, d, P, m):
        if len(P): o = muitos(nome, d, P, m); o.parent = v
    junta_('jv', (1.0, .08, 1.3), J, vd); junta_('jm', (1.24, .05, .10), [(x, y - .03, z + .70) for x, y, z in J], br); junta_('jm2', (1.24, .14, .08), [(x, y - .05, z - .70) for x, y, z in J], br); junta_('jm3', (.09, .06, 1.4), [(x + a, y - .03, z) for x, y, z in J for a in (-.55, 0, .55)], br); JL = [(s * (w / 2 + .0), dp * t, 4.7 + 3.1 * k) for s in (-1, 1) for k in range(na - 1) for t in (.28, .72)]; junta_('jl', (.08, 1.1, 1.3), JL, vd); junta_('jl2', (.14, 1.3, .10), [(a, b, c + .70) for a, b, c in JL], br); junta_('jl3', (.14, 1.3, .08), [(a, b, c - .70) for a, b, c in JL], br)
    for k in range(na - 1):   # balconies
        if r.random() < .75: x = X[int(r.integers(0, n))]; z = 3.95 + 3.1 * k; caixa('sac', (1.9, .85, .12), (x, -.42, z - .06), br, pai=v, bis=.02); junta_('sg', (.03, .03, .80), [(x + a, -.82, z + .40) for a in np.linspace(-.9, .9, 13)] + [(x + s * .9, b, z + .40) for s in (-1, 1) for b in (-.6, -.4, -.2)], gr); caixa('sc', (1.9, .06, .06), (x, -.82, z + .82), gr, pai=v, bis=0); r.random() < .6 and [caixa('roupa', (.42, .02, .55), (x - .55 + i * .5, -.86, z + .52), k_('pano%d' % ((i + seed + k) % 5), ('#F05A7A', '#FFD23E', '#4AB8D8', '#FFFFFF', '#8A6AD8')[(i + seed + k) % 5], rug=.9), pai=v, bis=0) for i in range(3)]
        elif r.random() < .6: caixa('ac', (.75, .32, .50), (X[0] + .9, -.18, 3.9 + 3.1 * k), k_('ac', '#E8E4E0', rug=.6), pai=v, bis=.03)
    if loja:   # shop: open front with shelves, or shutter
        for i, x in enumerate(X):
            ab = (i + seed) % 3 != 0; cw = w / n * .84; caixa('lv', (cw, .10, 2.35), (x, -.01, 1.35), k_('lojin', '#5A3E3A', rug=.9) if ab else k_('porta_r%d' % ((i + seed) % 3), ('#4A8AC8', '#8AA0A8', '#C86A4A')[(i + seed) % 3], rug=.45, met=.2), pai=v, bis=0); not ab and junta_('ond', (cw, .05, .05), [(x, -.08, z) for z in np.arange(.3, 2.5, .14)], k_('porta_r%d' % ((i + seed) % 3), ('#4A8AC8', '#8AA0A8', '#C86A4A')[(i + seed) % 3], rug=.45, met=.2))
            if ab:
                [caixa('pra', (cw * .92, .30, .05), (x, -.18, z), k_('mad', '#C88A4E', rug=.7), pai=v, bis=0) for z in (.75, 1.25, 1.75)]; P = [(x + a, -.22, z + .16) for z in (.75, 1.25, 1.75) for a in np.arange(-cw * .40, cw * .42, .24)]; cs = ('#F05A4A', '#FFC83E', '#4AC08A', '#5A9AF0', '#F08AC0', '#FFFFFF')
                for j in range(6): junta_('merc', (.17, .16, .24), [p for k_i, p in enumerate(P) if (k_i * 7 + seed) % 6 == j] or [(x, .3, 1)], k_('merc%d' % j, cs[j], rug=.6))
            t1, t2 = (('#F05A4A', '#FFF6E6'), ('#2E9A8E', '#FFF6E6'), ('#FFC22E', '#C8503A'), ('#5A7AE0', '#FFF6E6'))[(i + seed) % 4]; nt = 8
            for j in range(nt): a0, a1 = x - cw * .55 + cw * 1.1 * j / nt, x - cw * .55 + cw * 1.1 * (j + 1) / nt; malha('told', [(a0, -.03, 2.95), (a1, -.03, 2.95), (a1, -1.15, 2.45), (a0, -1.15, 2.45), (a1, -1.15, 2.25), (a0, -1.15, 2.25)], [(0, 1, 2, 3), (3, 2, 4, 5)], k_('told' + (t1, t2)[j % 2], (t1, t2)[j % 2], rug=.85), pai=v)
    tanque_t((w * .24, dp * .4, h + .05), v); seed % 2 and tanque_t((-w * .22, dp * .55, h + .05), v, '#3E7EC8', .52, .95)
    if seed % 3 == 0: p_ = [(-w * .4, .9, h + 1.5), (0, .9, h + 1.35), (w * .1, .9, h + 1.4)]; tubo('var', p_, .012, PRETO_(), 6, v); [caixa('rp', (.55, .02, .75), (x, .9, h + 1.0), k_('pano%d' % i, ('#F05A7A', '#FFD23E', '#4AB8D8')[i], rug=.9), pai=v, bis=0) for i, x in enumerate((-w * .30, -w * .16, -w * .02))]
    else: g = vazio('ant', (-w * .3, .8, h + .7), v); g.rotation_euler = (.7, 0, .5); torno('pr', [(.001, 0), (.25, .05), (.45, .17), (.46, .18), (.25, .07), (.001, .02)], (0, 0, 0), k_('ac', '#E8E4E0', rug=.6), n=22, pai=g); tubo('ph', [(0, 0, 0), (0, 0, .4)], .015, PRETO_(), 6, g); caixa('pp', (.06, .06, .7), (-w * .3, .8, h + .35), PRETO_(), pai=v, bis=0)
    return v
def tira(nome, x0, x1, ys, m, dz=0., mi=None, mats=None):
    """flat strip that follows the road"""
    z = np.asarray(alt(ys)) + dz; V = [(x, y, a) for y, a in zip(ys, z) for x in (x0, x1)]; return malha(nome, V, np.array([(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(len(ys) - 1)]), m, liso=True, mi=mi, mats=mats)
def mureta(nome, x, w, h, ys, mats, dz=0.):
    """low wall along the road, painted in turns with the materials"""
    z = np.asarray(alt(ys)) + dz; V = [(x + a, y, b + c) for y, b in zip(ys, z) for a, c in ((-w / 2, 0), (-w * .42, h), (w * .42, h), (w / 2, 0))]; F = []; mi = []
    for k in range(len(ys) - 1):
        for i in range(3): F.append((4 * k + i, 4 * k + i + 1, 4 * k + i + 5, 4 * k + i + 4)); mi.append(k % len(mats))
    malha(nome, V, np.array(F), None, mats=mats, mi=mi)
def poste_d(p, h=7.4):
    """street lamp with two arms on the middle wall"""
    v = vazio('pst', p); m = k_('poste', '#5E7486', rug=.5, met=.3); cil('h', .10, h, (0, 0, h / 2), m, r2=.06, pai=v, n=14); [(tubo('b', [(0, 0, h - .1), (s * .7, 0, h + .35), (s * 1.9, 0, h + .45)], .045, m, 8, v), almof('l', (.75, .24, .12), (s * 2.1, 0, h + .43), k_('ac', '#E8E4E0', rug=.6), .04, pai=v)) for s in (-1, 1)]; return v
def chao_c(nome='kh_terra'):
    s = No(nome); v = s.tc.outputs['Object']; a = s.ru(v, .10, 5, .6); b = s.ru(v, 1.7, 4, .65); c = s.mi(s.fx(a, .35, .65), '#D8B890', '#C4A27C'); c = s.mi(s.fx(b, .56, .74, 0, .5), c, '#A88A6A'); c = s.mi(s.fx(a, .56, .70, 0, .6), c, '#9AAE66'); return s.fim(c, .95, .1, ('#DDE6EE', 90, 700, .75))
def flyover(giro=60, y0=-90., y1=330., foco=60., dirs=None, casas=True, perto=True, forca=.70, carros=True, seed=3, sem=()):
    """the whole place: road that comes down from a flyover to a street, walls, lamps, city on both sides. foco = y near which small things are placed"""
    mundo('ceu4_dia', amb='#9CBCF6', forca=forca, rot=giro, chao='#C8A888'); sol(dirs or plano.SOL, 4.3, '#FFE6BC'); r = rg(seed)
    malha('terra', [(-700, -500, -.06), (700, -500, -.06), (700, 1200, -.06), (-700, 1200, -.06)], [(0, 1, 2, 3)], chao_c()); [L.serra(c, d, h, -80, 80, s, z=-4) for d, h, c, s in ((1300, 80, '#B4C2DC', 3), (800, 34, '#A4B4CC', 9))]
    ys = np.arange(y0, y1 + .1, 2.); asf = asfalto_m('kh_asf', None); tira('asf', -LM, LM, ys, asf); bc = k_('faixa_b', '#FBF4E8', rug=.8); am = k_('faixa_a', '#FFC62E', rug=.8); pt = k_('faixa_p', '#2E2A36', rug=.85); cim = _liso('kh_cim', '#CFC4BA', '#E2D8CC', .9)
    [tira('fxa', x - .07, x + .07, ys, am, .02) for x in (-8.0, -.85, .85, 8.0)]; V = []; F = []
    for y in np.arange(y0, y1, 6.):
        for x in (-4.4, 4.4): k = len(V); V += [(x + a, b, float(alt(b)) + .022) for b in (y, y + 1.4, y + 2.8) for a in (-.07, .07)]; F += [(k, k + 1, k + 3, k + 2), (k + 2, k + 3, k + 5, k + 4)]
    malha('trac', V, np.array(F), bc); ym = YB + 5; yb = np.arange(y0, ym, 1.5); mureta('canteiro', 0, .80, .42, yb, [bc, pt])
    for y in np.arange(y0 + 3, ym, 2.6): abs(y - foco) < 95 and arbusto((r.normal(0, .06), y, float(alt(y)) + .38), r.uniform(.26, .40), int(y * 7) % 99)
    P = poste_d((0, -900, 0)); [clona(P, (0, y, float(alt(y)) + .3)) for y in np.arange(y0 + 6, ym, 26.) if not any(abs(y - s) < 8 for s in sem)]
    yv = np.arange(y0, YB + 4, 1.5); [mureta('muro', s * (LM + .16), .34, .52, yv, [am, pt]) for s in (-1, 1)]; [mureta('muro2', s * (LM + .16), .24, .36, yv, [cim], .52) for s in (-1, 1)]
    for s in (-1, 1): ph = [(s * (LM + .16), y, float(alt(y)) + 1.06) for y in np.arange(y0, YB + 4, 4.)]; tubo('corr', ph, .035, k_('corr', '#3E8AC8', rug=.5), 8); [caixa('cp', (.06, .06, .22), (a, b, c - .10), k_('corr', '#3E8AC8', rug=.5), bis=0) for a, b, c in ph if abs(b - foco) < 60]
    # the deck seen from the side, pillars
    yd = np.arange(y0, YB + 2, 4.); z = np.asarray(alt(yd)); V = [(s * (LM + .3), y, a + d) for s in (-1, 1) for y, a in zip(yd, z) for d in (0., -1.3)]; n = len(yd); malha('lado_v', V, np.array([(o + 2 * k, o + 2 * k + 1, o + 2 * k + 3, o + 2 * k + 2) for o in (0, 2 * n) for k in range(n - 1)]), cim); malha('fundo_v', [(s * (LM + .3), y, a - 1.3) for y, a in zip(yd, z) for s in (-1, 1)], np.array([(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(n - 1)]), cim); [(caixa('pil', (1.5, 1.5, max(.2, h_ - 1.2)), (x, y, (h_ - 1.2) / 2), cim, bis=.10), caixa('pilt', (5.2, 1.9, .8), (x, y, h_ - 1.6), cim, bis=.12)) for y in np.arange(y0 + 10, YB, 24.) for h_ in [float(alt(y))] if h_ > 3.2 for x in (-4.6, 4.6)]
    # pavements of the street, side roads under the flyover
    yk = np.arange(YB + 6, y1, 1.5); [mureta('meio', s * (LM + .12), .26, .20, yk, [am, pt]) for s in (-1, 1)]; [caixa('calc', (5.4, y1 - YB - 6, .16), (s * (LM + 2.9), (y1 + YB + 6) / 2, .08), _liso('kh_calc', '#D8B8A0', '#E8CCB4', .9), bis=0) for s in (-1, 1)]; [malha('rl', [(s * 10.6, y0 - 60, -.03), (s * 15.4, y0 - 60, -.03), (s * 15.4, YB, -.03), (s * 10.6, YB, -.03)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], asf) for s in (-1, 1)]
    if casas:
        T = [predio_d(w, d, h, CASAS[i % 8], i) for i, (w, d, h) in enumerate(((8., 8., 9.8), (6.6, 8., 6.6), (9., 9., 13.0), (7.2, 8., 9.8), (8.2, 9., 16.1), (6.4, 7., 6.6), (9.4, 9., 12.9), (7., 8., 9.8)))]
        for t in T: t.location = (0, -2000, 0)
        for s in (-1, 1):
            y = y0 - 40; i = int(s > 0) * 3
            while y < y1 + 70:
                k = (i * 5 + 2) % 8; w = (8., 6.6, 9., 7.2, 8.2, 6.4, 9.4, 7.)[k]; clona(T[k], (s * (17.6 + r.uniform(0, 1.0)), y + w / 2, 0), esc=(1, 1, 1 + .55 * float(alt(y)) / 13.3), rot=(0, 0, -s * R90)); y += w + r.uniform(.5, 3.2); i += 1
            for j, y in enumerate(np.arange(y0 - 60, y1 + 160, 17.)): k = (j * 3 + (s > 0)) % 8; e = r.uniform(1.3, 2.1); clona(T[k], (s * r.uniform(36, 60), y, 0), esc=(1.1, 1.1, e), rot=(0, 0, -s * R90))
        for x in np.arange(-78, 79, 13.): clona(T[int(abs(x)) % 8], (x, y1 + 100 + r.uniform(0, 20), 0), esc=(1.2, 1.2, r.uniform(1.2, 1.9))); clona(T[int(abs(x) + 3) % 8], (x, y0 - 90 - r.uniform(0, 20), 0), esc=(1.2, 1.2, r.uniform(1.6, 2.4)), rot=(0, 0, math.pi))
    A = novo_(lambda: N.arvore((0, 0, 0), 2.1, 3)); B_ = novo_(lambda: N.arvore((0, 0, 0), 1.8, 6)); A.location = B_.location = (0, -2100, 0)
    for i, y in enumerate(np.arange(y0 - 10, y1 + 30, 15.)):
        for s in (-1, 1): a = (A, B_)[(i + (s > 0)) % 2]; o = r.uniform(-3, 3); clona(a, (s * 16.4, y + o, 0), rot=(0, 0, r.uniform(0, 6)), esc=(e_ := r.uniform(1.2, 1.7), e_, e_))
    poe_neblina([m for m in bpy.data.materials if m.use_nodes and m.name.startswith('kh_reb')], ('#D6E2F0', 60, 420, .62))
def riksha(p=(0, 0, 0), rot=0., cor='#2E9A4E', cor2='#FFCB2E'):
    """auto-rickshaw: green body, yellow hood, three wheels, open sides. Looks to +x"""
    v = vazio('riksha', p); v.rotation_mode = 'XYZ'; v.rotation_euler = (0, 0, rot); g = k_('rk' + cor, cor, rug=.35, esp=.6); a = k_('rk' + cor2, cor2, rug=.6); pr = PRETO_(); cr = CROMO()
    _loft('nariz', [_anelx(x, w, z0, z1) for x, w, z0, z1 in ((.55, .56, .34, 1.02), (.85, .46, .34, 1.00), (1.05, .32, .38, .90), (1.16, .16, .46, .76), (1.18, .004, .58, .62))], g, v); [chapa('ld', [(-1.15, .32), (.60, .32), (.60, .62), (-.15, .62), (-.35, .98), (-1.15, 1.02)], s * .60, .05, g, v) for s in (-1, 1)]; caixa('tr', (.06, 1.2, .72), (-1.15, 0, .68), g, pai=v, bis=.03); caixa('as', (1.7, 1.18, .06), (-.28, 0, .34), pr, pai=v, bis=0)
    almof('bn', (.42, 1.08, .20), (-.78, 0, .62), k_('rkb', '#B83A3A', rug=.6), .05, pai=v); almof('be', (.14, 1.08, .50), (-1.04, 0, .94), k_('rkb', '#B83A3A', rug=.6), .05, pai=v); almof('bm', (.34, .50, .16), (.12, 0, .62), k_('rkb', '#B83A3A', rug=.6), .05, pai=v)
    U = np.linspace(-1, 1, 15); _loft('teto', [[(x, u * .60, z0 + h * (1 - abs(u) ** 3)) for u in U] for x, z0, h in ((.62, 1.66, .06), (.45, 1.72, .12), (-.3, 1.76, .14), (-1.0, 1.74, .13), (-1.2, 1.64, .08))], a, v, False); malha('tras_c', [(-1.18, -.60, 1.0), (-1.18, .60, 1.0), (-1.20, .60, 1.68), (-1.20, -.60, 1.68)], [(0, 1, 2, 3)], a, pai=v); [tubo('pl', [(.60, s * .54, 1.0), (.62, s * .58, 1.68)], .022, pr, 8, v) for s in (-1, 1)]; [tubo('pl2', [(-.38, s * .59, .98), (-.40, s * .60, 1.74)], .020, pr, 8, v) for s in (-1, 1)]; caixa('vp', (.02, 1.04, .56), (.61, 0, 1.36), k_('vidro_p2', '#BFE2F2', rug=.1, esp=.8), pai=v, bis=0)
    esfera('fa', (.05, .10, .10), (1.13, 0, .80), k_('farol1.2', '#FFF4C4', rug=.1, esp=.8, emi=1.2), v, 18); tubo('gd', [(.42, -.28, 1.10), (.48, 0, 1.12), (.42, .28, 1.10)], .018, pr, 8, v); caixa('ft', (1.70, 1.23, .06), (-.28, 0, .60), a, pai=v, bis=0); R = [roda_c((x, y, .24), v, .24) for x, y in ((.86, 0), (-.72, -.54), (-.72, .54))]; return v, R
def thela(p, rot=0., seed=0):
    """fruit cart with four bicycle wheels"""
    v = vazio('thela', p); v.rotation_euler = (0, 0, rot); md = _taboa('kh_thela', '#C88A4E'); caixa('t', (1.9, 1.1, .07), (0, 0, .85), md, pai=v, bis=.01); [caixa('b', d, q, md, pai=v, bis=.01) for d, q in (((1.9, .05, .14), (0, .55, .94)), ((1.9, .05, .14), (0, -.55, .94)), ((.05, 1.1, .14), (.95, 0, .94)), ((.05, 1.1, .14), (-.95, 0, .94)))]; g = rg(seed)
    for x, c in ((-.62, ('#F28A1E', '#FFA83E')), (0., ('#E8322E', '#F05A4A')), (.62, ('#8AC03E', '#A8D45A'))): k = 34; o = pedras('fr', np.c_[x + g.normal(0, .13, k), g.normal(0, .20, k), .90 + .16 * np.clip(1 - np.linspace(0, 1, k), 0, 1)], g.uniform(.055, .075, k), int(x * 9) + 9, 2, pal=list(c), ach=(.9, 1.), irr=(.06, .03)); o.parent = v
    for x in (-.65, .65):
        for y in (-.50, .50): torno('r', [(.30, -.02), (.33, -.02), (.33, .02), (.30, .02), (.30, -.02)], (x, y, .33), PRETO_(), (R90, 0, 0), 28, v); [tubo('ra', [(x, y, .33), (x + .30 * math.cos(a), y, .33 + .30 * math.sin(a))], .006, ACO_(), 5, v) for a in np.arange(0, 6.2, .785)]
    [tubo('p', [(x, y, .33), (x, y, .82)], .022, PRETO_(), 6, v) for x in (-.65, .65) for y in (-.44, .44)]; c = vazio('g', (.2, 0, .85), v); tubo('gh', [(0, 0, 0), (0, 0, 1.25)], .018, ACO_(), 8, c); n = 8; a = np.linspace(0, 2 * np.pi, n + 1)
    for i in range(n): malha('gs', [(0, 0, 1.45), (math.cos(a[i]) * 1.15, math.sin(a[i]) * 1.15, 1.10), (math.cos(a[i + 1]) * 1.15, math.sin(a[i + 1]) * 1.15, 1.10)], [(0, 1, 2)], k_('gs%d' % (i % 2), ('#F05A4A', '#FFF2D8')[i % 2], rug=.9), pai=c)
    return v
def poca(p=(LX + .05, 235.0, .018), r=.95, seed=2, m=None):
    """puddle of kheer on the road, with nuts"""
    g = rg(seed); n = 60; a = np.linspace(0, 2 * np.pi, n, endpoint=False); R = r * (1 + .16 * np.sin(a * 3 + 1) + .10 * np.sin(a * 5) + .05 * np.sin(a * 9 + 2)); V = [(p[0], p[1], p[2] + .030)] + [(p[0] + math.cos(t) * k * .93, p[1] + math.sin(t) * k * .62, p[2] + .028) for t, k in zip(a, R)] + [(p[0] + math.cos(t) * k, p[1] + math.sin(t) * k * .67, p[2]) for t, k in zip(a, R)]; F = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + i, 1 + n + i, 1 + n + (i + 1) % n, 1 + (i + 1) % n) for i in range(n)]; malha('poca', V, F, k_('kheer', '#FFF3DC', rug=.35, esp=.5, emi=.10), liso=True)
    d = r * .8 * np.sqrt(g.random(50)); b = g.uniform(0, 6.28, 50); pedras('nz', np.c_[p[0] + d * np.cos(b), p[1] + d * np.sin(b) * .62, np.full(50, p[2] + .026)], g.uniform(.014, .030, 50), 3, 1, pal=['#7EB83E', '#5E9A2E', '#D8963E', '#F0C070', '#B8622A'], ach=(.5, .8))
def dwar(p, w=4.2, h=3.5):
    """wedding gate: two cloth pillars with marigolds, arch of cloth, string lights, red carpet that comes towards -y"""
    x0, y0, z0 = p; a, b = k_('pano_r', '#E8325A', rug=.8), k_('pano_o', '#FFC83E', rug=.6, emi=.1)
    for s in (-1, 1): torno('pl', [(.24, 0), (.20, .2), (.17, h * .5), (.20, h - .1), (.30, h), (.001, h)], (x0 + s * w / 2, y0, z0), a, n=22); [torno('an', [(.19, -.05), (.235, 0), (.19, .05)], (x0 + s * w / 2, y0, z + z0), b, n=22) for z in (.25, h * .5, h - .25)]; genda([(x0 + s * (w / 2 + .22 * math.cos(t)), y0 + .22 * math.sin(t) * (1), z0 + .3 + t * .16) for t in np.linspace(0, 18, 60)], .055)
    A = np.linspace(0, math.pi, 25); V = []
    for t in A: V += [(x0 - math.cos(t) * w / 2, y0 - .15, z0 + h + .9 * math.sin(t)), (x0 - math.cos(t) * w / 2, y0 - .15, z0 + h - .15 + .42 * math.sin(t) - .10 * abs(math.sin(t * 6)))]
    malha('arco', V, np.array([(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(24)]), a, liso=True); genda([(x0 - math.cos(t) * w / 2, y0 - .2, z0 + h + .02 + .92 * math.sin(t)) for t in A], .065); [genda([(x0 - w / 2 + w * i / 5 + w / 5 * u, y0 - .2, z0 + h + .30 * math.sin(math.pi * (i + u) / 5) - .55 * 4 * u * (1 - u)) for u in np.linspace(0, 1, 8)], .045, None, i) for i in range(5)]
    [esfera('lz', .05, (x0 + x, y0 - .22, z0 + h + 1.05 - .0 * x * x), k_('lz%d' % (i % 3), ('#FFF2B0', '#FF9AC0', '#A8F0E0')[i % 3], emi=5.), None, 10) for i, x in enumerate(np.arange(-w / 2, w / 2 + .1, .3))]; malha('tapete', [(x0 - 1.1, y0 - 7., .022), (x0 + 1.1, y0 - 7., .022), (x0 + 1.1, y0 + 6, .022), (x0 - 1.1, y0 + 6, .022)], [(0, 1, 2, 3)], k_('tapete', '#D8284A', rug=.95)); [malha('tapf', [(x0 + s * 1.02 - .05, y0 - 7., .026), (x0 + s * 1.02 + .05, y0 - 7., .026), (x0 + s * 1.02 + .05, y0 + 6, .026), (x0 + s * 1.02 - .05, y0 + 6, .026)], [(0, 1, 2, 3)], b) for s in (-1, 1)]
    T = predio_d(9., 6., 9.8, '#F6E2B4', 4, loja=False); T.location = (x0, y0 + 3.6, 0); caixa('pt', (1.7, .12, 2.6), (x0, y0 + 3.5, 1.3), k_('porta_n', '#B8402E'), bis=.02); caixa('ptm', (2.0, .10, 2.8), (x0, y0 + 3.56, 1.4), b, bis=.02)
def marcas(q0, q1, desde=1464):
    """black tyre marks of the locked back wheels (path = plano.pos_N)"""
    m = k_('marca', '#1E1A24', rug=.95, esp=.1); P = [no_carro(plano.pos_N(q), (-XE, s * YE, 0.)) for s in (-1, 1) for q in range(desde, q1 + 2)]; n = q1 + 2 - desde
    for k in range(2):
        L_ = np.array(P[k * n:(k + 1) * n]); L_[:, 2] = np.asarray(alt(L_[:, 1])) + .030; d = np.gradient(L_, axis=0); d /= np.linalg.norm(d, axis=1)[:, None] + 1e-9; w = np.c_[-d[:, 1], d[:, 0], 0 * d[:, 0]] * .095; V0 = np.stack([L_ - w, L_ + w], 1).reshape(-1, 3); o = malha('mc', V0, np.array([(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)]), m)
        def ac(q, o=o, V0=V0): i = int(np.clip(q - desde, 0, n - 1)); V = V0.copy(); V[2 * i + 2:] = V0[2 * i:2 * i + 2].mean(0); V[2 * i + 2:, 2] -= 0; o.data.vertices.foreach_set('co', V.astype(np.float32).ravel()); o.data.update()
        PC3.EXTRA.append(ac)
