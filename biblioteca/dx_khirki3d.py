# dx_khirki3d.py : small mountain hotel in the snow: hall with beds, casement windows (open, boarded up, smashed), coal brazier, front of the house with snowy roof, winter yard
from dx_chai3d import *
from dx_khirki_medidas import *
from monte3d import pinheiros
from moeda3d import some
def neve_m(nome='kh_neve', cam=0.):
    """snow: soft blue-white, small bumps, a few sparkles"""
    s = No(nome); v = s.tc.outputs['Object']; a = s.ru(v, .55, 4, .55); b = s.ru(v, 5., 4, .6); d = s.ru(v, 90., 2, .6); c = s.mi(s.fx(a, .35, .66), '#C6D6F6', '#F2F6FF'); c = s.mi(s.fx(d, .70, .76, 0, .8), c, '#FFFFFF'); s.relevo(s.ma('ADD', a, s.ma('MULTIPLY', b, .16)), .55, .16); return s.fim(c, .75, .25)
def NEVE():
    m = bpy.data.materials.get('kh_neve'); return m or neve_m()
MEDIA = dict(tabuado9=(.43, .241, .088), areia2=(.872, .41, .158))     # average colour of a texture (linear)
def tinge(nome, tex, alvo, e, alt=None, fb=.45, rug=.75, esp=.25):
    """texture whose AVERAGE colour is `alvo`: keeps the grain, not the orange of the picture"""
    m = bpy.data.materials.get('kh_' + nome)
    if m: return m
    md = np.array(MEDIA[tex]); t = np.array(lin(alvo)) / md; return mtex('kh_' + nome, tex, (e, e), alt=alt, fb=fb, rug=rug, esp=esp, tinta=tuple(float(x) for x in t))
def TAB(nome, cor, e=.6, mul=0): return tinge(nome, 'tabuado9', cor, e, 'tabuado9_alt')
def PAU(): return TAB('pau', '#94603E', .7)
def PEDRA_(): return bpy.data.materials.get('kh_pedra') or mtex('kh_pedra', 'paralele', (.42, .42), alt='paralele', fb=.7, rug=.9, esp=.1, tinta='#B8AFC0', cor_mul=1.5)
def REB(): return tinge('reb', 'areia2', '#EAD9B8', .6, 'areia2', .25, .95, .05)
def lombo(nome, x0, x1, y0, y1, z, h, m=None, n=26, pai=None, seed=0):
    """long soft cushion of snow lying on something"""
    r = rg(seed); X = np.linspace(x0, x1, n); A = np.linspace(0, math.pi, 9); hh = h * (1 + .30 * np.sin(X * 3.1 + seed) + .16 * r.normal(0, 1, n)); hh[0] *= .25; hh[-1] *= .25; V = [(x, (y0 + y1) / 2 - math.cos(a) * (y1 - y0) / 2, z + k * math.sin(a) ** .7) for x, k in zip(X, hh) for a in A]; I = np.arange(n * 9).reshape(n, 9); return malha(nome, V, np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4), m or NEVE(), liso=True, pai=pai)
# ---------------------------------------------------------------- the wall with three windows and a door
def parede_v(x0=-5.4, x1=6.4, alto=3.35):
    """one wall for both sides: teal panels and cream plaster inside, stone outside"""
    H_ = [(x, WJ, ZS, ZS + HJ) for x in XJ] + [(XP, WP, 0., HP)]; H_ = sorted(H_); ym = (YW + YF) / 2; pt = TAB('lamb', '#4E9A98', .5); fr = TAB('pau', '#94603E', .7)
    def pano(a, b, z0, z1):
        if b - a < .01 or z1 - z0 < .01: return
        zz_ = [(z0, min(z1, .92), pt), (max(z0, .92), z1, REB())]
        for u, v_, m in zz_:
            if v_ - u > .01: caixa('par_i', (b - a, .08, v_ - u), ((a + b) / 2, YW + .04, (u + v_) / 2), m, bis=0, eixo=2 if m is pt else 0)
        caixa('par_e', (b - a, YF - YW - .08, z1 - z0), ((a + b) / 2, (YW + .08 + YF) / 2, (z0 + z1) / 2), PEDRA_(), bis=0, eixo=0)
    x = x0
    for c, w, z0, z1 in H_: pano(x, c - w / 2, 0, alto); pano(c - w / 2, c + w / 2, 0, z0); pano(c - w / 2, c + w / 2, z1, alto); x = c + w / 2
    pano(x, x1, 0, alto)
    x = x0                                                   # chair rail and skirting between the holes
    for c, w, z0, z1 in H_ + [(x1, 0, 0, 0)]: a, b = x, c - w / 2; caixa('rod', (b - a, .05, .07), ((a + b) / 2, YW - .02, .94), fr, bis=.012, eixo=0); caixa('rod', (b - a, .04, .14), ((a + b) / 2, YW - .015, .07), fr, bis=.01, eixo=0); x = c + w / 2
def _vidro_m(): return m_('vidro_k', '#BFE0F8', rug=.08, esp=1., emi=.10)
CACO = [[(0, 0), (.30, 0), (.10, .34), (0, .52)], [(1, 0), (.62, 0), (.80, .20), (.90, .56), (1, .70)], [(0, 1), (.0, .70), (.20, .84), (.42, 1)], [(1, 1), (.70, 1), (.86, .82), (1, .84)]]
def janela_k(x, abre=lambda q: 0., q0=0, q1=1, quebra=None, tabuas=None, geada=True, fora=True):
    """casement window in the wall: frame, sill with snow, two leaves that open into the hall (abre(q) in radians), frost and glints on the panes.
    quebra = frame in which the panes are gone (jagged edges stay); tabuas = frame (or a frame for each) from which two planks with nails are across it (0 = always); they break with the panes, one keeps hanging"""
    fr = TAB('jan', '#C4523E', .7); vd = _vidro_m(); v = vazio('jan', (x, 0, ZS)); ym = (YW + YF) / 2
    [caixa('mo', (.09, YF - YW + .10, HJ + .10), (s * (WJ / 2 + .02), ym, HJ / 2), fr, pai=v, bis=.012, eixo=2) for s in (-1, 1)]; caixa('mt', (WJ + .28, YF - YW + .12, .11), (0, ym, HJ + .03), fr, pai=v, bis=.015, eixo=0); caixa('pe', (WJ + .30, YF - YW + .26, .08), (0, ym, -.03), fr, pai=v, bis=.015, eixo=0)
    if fora: lombo('nvp', -WJ / 2 - .10, WJ / 2 + .10, YF - .06, YF + .14, .0, .13, pai=v, seed=int(x * 3) + 12)
    ok, mau = [], []
    for s in (-1, 1):
        e = vazio('folha', (s * WJ / 2, YW - .02, 0), v); w = WJ / 2 - .015; c = -s * w / 2
        [caixa('fl', (w, .05, .075), (c, 0, z), fr, pai=e, bis=.01, eixo=0) for z in (.045, HJ - .04)]; [caixa('fl', (.075, .05, HJ), (cx_, 0, HJ / 2), fr, pai=e, bis=.01, eixo=2) for cx_ in (-s * .04, -s * (w - .04))]; caixa('fl', (w, .045, .045), (c, 0, HJ / 2), fr, pai=e, bis=.006, eixo=0); esfera('mc', .028, (-s * (w - .04), -.05, HJ / 2 - .16), LATAO_(), e, 12)
        a, b = -s * .078, -s * (w - .078)
        for z0, z1 in ((.083, HJ / 2 - .022), (HJ / 2 + .022, HJ - .078)):
            P = lambda u, t, y=0.: (a + (b - a) * u, y, z0 + (z1 - z0) * t); L_ = [malha('br', [P(.16, .52), P(.52, .90), P(.62, .90), P(.16, .42)], [(0, 1, 2, 3)], vd, pai=e), malha('br', [P(.30, .46), P(.74, .92), P(.78, .92), P(.30, .42)], [(0, 1, 2, 3)], vd, pai=e)] if z0 > .3 else []
            if geada: r = rg(int(abs(x) * 7 + z0 * 9 + s + 5)); L_ += [malha('ge', [P(u0, t0, -.004), P(u0 + (.42 + .1 * r.random()) * (1 if u0 < .5 else -1), t0, -.004), P(u0 + .16 * (1 if u0 < .5 else -1), t0 + .12, -.004), P(u0, t0 + .40 + .1 * r.random(), -.004)], [(0, 1, 2, 3)], m_('geada', '#EEF6FF', rug=.9, emi=.12), pai=e) for u0, t0 in ((0, 0), (1, 0))]
            ok += L_
            if quebra is not None: mau += [malha('caco', [P(u, t, -.006) for u, t in C], [tuple(range(len(C)))], m_('caco_k', '#D6EEFF', rug=.1, esp=1., emi=.22), pai=e) for C in CACO]
        for o in ok + mau: o['semz'] = 1
        tomba(e, lambda q, s=s: ((s * WJ / 2, YW - .02, 0), (0, 0, s * abre(q))), q0, q1)
    tb = []; solta = []; TQ = tabuas if isinstance(tabuas, tuple) else (tabuas or 0,) * 2
    if tabuas is not None:
        w2 = TAB('tabk', '#D8A468', .8, 2.0); pg = m_('prego_k', '#8A93A8', rug=.3, met=.8)
        for k, (z, g) in enumerate(((.42, .10), (1.06, -.12))):
            t = vazio('tab', (0, YW - .10, z), v); t.rotation_euler = (0, g, 0); O = [caixa('tb', (WJ + .46, .045, .19), (0, 0, 0), w2, pai=t, bis=.008, eixo=0)] + [cil('pg', .022, .03, (sx * (WJ / 2 + dx), -.03, dz), pg, (R90, 0, 0), 12, pai=t) for sx in (-1, 1) for dx, dz in ((.06, .045), (.13, -.045))]; tb += O
        if quebra is not None:
            t = vazio('tabs', (-WJ / 2 - .06, YW - .10, 1.0), v); t.rotation_euler = (0, 1.05, 0); solta += [caixa('tbs', (.78, .045, .19), (.36, 0, 0), w2, pai=t, bis=.008, eixo=0), cil('pg', .022, .03, (0, -.03, 0), pg, (R90, 0, 0), 12, pai=t)]
    def vis(q):
        qb = quebra is not None and q >= quebra
        for o in ok: o.hide_render = qb
        for o in mau: o.hide_render = not qb
        for k, o in enumerate(tb): o.hide_render = qb or q < TQ[k // 5]
        for o in solta: o.hide_render = not qb
    PC3.EXTRA.append(vis); vis(q0)
    for o in ok + mau: o['semz'] = 1
    return v
def porta_k(q0, q1, abre=lambda q: 0.):
    """plank door in the same wall, opens into the hall (hinge at the right side)"""
    fr = TAB('pau', '#94603E', .7); ym = (YW + YF) / 2; [caixa('pb', (.12, YF - YW + .10, HP + .06), (XP + s * (WP / 2 + .03), ym, HP / 2), fr, bis=.015, eixo=2) for s in (-1, 1)]; caixa('pb', (WP + .30, YF - YW + .12, .13), (XP, ym, HP + .05), fr, bis=.015, eixo=0)
    e = vazio('porta', (XP + WP / 2 - .03, YW + .02, 0)); w = WP - .08; pm = TAB('porta', '#3E7A8E', .6, 2.0); caixa('pt', (w, .07, HP - .02), (-w / 2, 0, HP / 2), pm, pai=e, bis=.01, eixo=2); [caixa('pz', (w - .06, .035, .13), (-w / 2, sy * .05, z), fr, pai=e, bis=.008, eixo=0) for z in (.38, 1.72) for sy in (-1, 1)]; [esfera('mc', .04, (-w + .10, sy * .08, 1.05), LATAO_(), e, 14) for sy in (-1, 1)]; tomba(e, lambda q: ((XP + WP / 2 - .03, YW + .02, 0), (0, 0, abre(q))), q0, q1); return e
# ---------------------------------------------------------------- furniture of the hall
def corpo_c(p, lado, cor, seed, q0, q1, desde=0., treme=0., some_q=None, alt=1.):
    """patchwork quilt over a sleeping body that breathes (treme = shivers); head end at -lado; desde > 0 = only the legs (somebody sits up)"""
    n, k = 30, 15; T_ = np.linspace(0, 1, n); A = np.linspace(0, math.pi, k); V = []; uv = []
    for t in T_:
        w = .43 + .025 * math.sin(t * 9 + seed); h = np.interp(t, [0, .10, .32, .55, .72, .90, .97, 1.], [.22, .40, .43, .33, .36, .24, .36, .05]) + .012 * math.sin(t * 23 + seed)
        if t < desde: h *= .22
        V += [(lado * (-.60 + 1.52 * t), -w * math.cos(a), alt * h * math.sin(a) ** .75 + .008 * math.sin(a * 9 + t * 14)) for a in A]
    I = np.arange(n * k).reshape(n, k); F_ = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); c2 = dict(zip(('#D8483E', '#3E7AC8', '#E8A23A', '#7A4AB0', '#3AA07A'), ('#F6C24A', '#F2EAD8', '#B83A3A', '#F0A0C0', '#F4E6B0')))[cor]; a_ = mtex('kh_q' + cor, 'lona', (1.2, 1.2), alt='lona', rug=.95, tinta=cor, cor_mul=1.7); b_ = mtex('kh_r' + cor, 'lona', (1.2, 1.2), alt='lona', rug=.95, tinta=c2, cor_mul=1.5); mi = [((i // 3) + (j // 2)) % 2 for i in range(n - 1) for j in range(k - 1)]
    o = malha('colcha', V, F_, None, np.repeat(np.array([(i * .06, j * .08) for i in range(n - 1) for j in range(k - 1)]), 4, 0) + np.tile([(0, 0), (.06, 0), (.06, .08), (0, .08)], (len(F_), 1)), liso=True, mi=mi, mats=[a_, b_]); o.location = p; f = treme if callable(treme) else (lambda q: treme); [(setattr(o, 'location', (p[0] + .012 * f(q) * math.sin(q * 2.3 + seed), p[1], p[2])), o.keyframe_insert('location', frame=q)) for q in range(q0 - 2, q1 + 3)]; reta(o); chaves(o, 'scale', [(q, (1, 1, 1 + .05 * math.sin(q * .09 + seed))) for q in range(q0 - 2, q1 + 3, 2)]); return o
def cama_k(p, lado=1, colcha='#D8483E', seed=0, q0=0, q1=1, corpo=True, **k):
    """wooden bed along x: posts, headboard at -lado, mattress, sheet, pillow, slippers; corpo = quilt with somebody under it"""
    x, y = p; v = vazio('cama', (x, y, 0)); w = PAU(); hx = -lado * (LC / 2 + .04)
    caixa('q1', (.09, WC + .08, .98), (hx, 0, .49), w, pai=v, bis=.03, eixo=1); caixa('q1b', (.05, WC - .16, .36), (hx + lado * .045, 0, .72), TAB('lamb', '#4E9A98', .5), pai=v, bis=.02, eixo=1); caixa('q2', (.08, WC + .06, .62), (-hx, 0, .31), w, pai=v, bis=.03, eixo=1); [caixa('lt', (LC, .06, .20), (0, s * WC / 2, .27), w, pai=v, bis=.012, eixo=0) for s in (-1, 1)]; [esfera('bol', .055, (sx * (LC / 2 + .04), sy * (WC / 2), .99 if sx == -lado else .63), w, v, 14) for sx in (-1, 1) for sy in (-1, 1)]
    almof('co', (LC - .02, WC - .04, .20), (0, 0, HC - .12), m_('colchao', '#EDE4D2', rug=.95), .05, pai=v); almof('lc', (LC - .04, WC, .05), (0, 0, HC - .01), m_('lencol', '#F4F0F2', rug=.95), .02, pai=v); almof('tr', (.44, .66, .17), (-lado * (LC / 2 - .27), 0, HC + .09), m_('fronha', '#FFFFFF', rug=.95), .08, pai=v)
    if corpo: corpo_c((x, y, HC + .01), lado, colcha, seed, q0, q1, **k)
    cs = ('#C8443A', '#3E7AC8', '#8A5A34')[seed % 3]; [almof('chl', (.11, .27, .07), (lado * (.10 + .15 * i), -WC / 2 - .24 - .05 * i, .035), m_('chin' + cs, cs, rug=.8), .03, (0, 0, .2 - .5 * i), v) for i in range(2)]; return v
def angeethi(p, q0, q1, f=lambda q: 1., s=1., luzf=150., cor='#FF8A3A'):
    """coal brazier: clay-red iron bowl on three legs, rim with teeth, glowing coals that breathe; f(q) = heat 0..1"""
    v = vazio('ang', p); v.scale = (s,) * 3; b = m_('angm', '#B0523A', rug=.7); pr = m_('angp', '#4A3440', rug=.6, met=.3); torno('ab', [(.10, .22), (.20, .24), (.31, .36), (.345, .50), (.375, .52), (.375, .555), (.325, .555), (.30, .47), (.001, .43)], (0, 0, 0), b, n=40, pai=v); torno('an', [(.352, .43), (.372, .44), (.372, .46), (.35, .47)], (0, 0, 0), pr, n=40, pai=v)
    for k in range(3): a = k * 2.094 + .5; tubo('pe', [(.20 * math.cos(a), .20 * math.sin(a), .30), (.33 * math.cos(a), .33 * math.sin(a), .14), (.30 * math.cos(a), .30 * math.sin(a), 0)], .028, pr, 8, v)
    [tubo('alc', [(sx * .36, -.09, .46), (sx * .46, -.07, .46), (sx * .46, .07, .46), (sx * .36, .09, .46)], .018, pr, 8, v) for sx in (-1, 1)]; r = rg(3); n = 46; a = r.uniform(0, 6.28, n); d = .29 * np.sqrt(r.random(n)); P = np.c_[d * np.cos(a), d * np.sin(a), .47 + .10 * (1 - (d / .29) ** 2) + r.uniform(-.02, .03, n)]; R_ = r.uniform(.045, .085, n)
    g = (lambda q, w=0.: f(q) * (1.25 + .30 * math.sin(q * .31 + w) + .20 * math.sin(q * .83 + w * 2)))
    for j, (c, w) in enumerate((('#F03A10', 0.), ('#FF6A18', 2.), ('#FFA030', 4.))): o = pedras('br%d' % j, P[j::4], R_[j::4], j + 1, 1, mat_=emis('brasa%d_%d' % (j, int(p[0] * 10)), c, lambda q, w=w: g(q, w) + .05, '#5A2A2A')); o.parent = v
    o = pedras('carv', P[3::4], R_[3::4] * 1.05, 7, 1, mat_=m_('carvao', '#2E2630', rug=.9)); o.parent = v; luzf and luz_v((p[0], p[1], p[2] + .95 * s), lambda q: luzf * f(q) * (1 + .10 * math.sin(q * .31) + .07 * math.sin(q * .83)), cor, .25); return v
def salao_k(q0, q1, abre=(None, None, None), quebra=(None,) * 3, tabuas=(None,) * 3, porta=lambda q: 0., camas=(0, 1, 2), fogo=lambda q: 1., ang=True, corpos=(0, 1, 2), treme=0., desde=(0, 0, 0), perto=(), luzf=150.):
    """the hall: plank floor, rugs, beams, teal panels, coats on hooks, clock, picture, three windows with beds under them, brazier"""
    ch = TAB('chao', '#B98A5E', .45); caixa('chao', (13, 11, .1), (.5, -1.8, -.05), ch, bis=0, eixo=0); caixa('teto', (13, 11, .1), (.5, -1.8, HT + .05), TAB('teto', '#8E6E5A', .5), bis=0, eixo=1); [caixa('viga', (.20, 9.6, .24), (x, -1.5, HT - .12), PAU(), bis=.02, eixo=1) for x in (-4.05, -1.35, 1.35, 4.05)]; parede_v()
    [caixa('pl', (.1, 11, 3.4), (x, -1.8, 1.6), REB(), bis=0) for x in (-5.3, 6.3)]
    [janela_k(XJ[i], abre[i] or (lambda q: 0.), q0, q1, quebra[i], tabuas[i]) for i in range(3)]; porta_k(q0, q1, porta)
    CO = ('#3E7AC8', '#D8483E', '#7A4AB0')
    for i in camas: cama_k(CAMAS[i], (1, -1, 1)[i], CO[i], i, q0, q1, corpo=i in corpos, treme=treme, desde=desde[i])
    for x, y, l, c, s_ in perto: cama_k((x, y), l, c, s_, q0, q1, treme=treme)
    def tapete(x, y, a, b, c): almof('tap', (a, b, .025), (x, y, .015), m_('tp' + c[0], c[0], rug=1.), .01); almof('tap2', (a - .22, b - .22, .028), (x, y, .016), m_('tp' + c[1], c[1], rug=1.), .01); almof('tap3', (a - .40, b - .40, .031), (x, y, .017), m_('tp' + c[0], c[0], rug=1.), .01)
    tapete(ANG[0], ANG[1] - .1, 2.1, 1.5, ('#A83A44', '#F0C46A')); tapete(1.6, .2, 1.7, 1.1, ('#2E6E8A', '#F2E2BE'))
    if ang: angeethi((ANG[0], ANG[1], .03), q0, q1, fogo, luzf=luzf)
    # things on the wall between the windows
    caixa('cab', (.86, .05, .12), (1.36, YW - .03, 1.95), PAU(), bis=.02, eixo=0); [tubo('gc', [(1.36 + dx, YW - .05, 1.93), (1.36 + dx, YW - .13, 1.90), (1.36 + dx, YW - .13, 1.96)], .014, LATAO_(), 8) for dx in (-.28, 0, .28)]
    for dx, c, h in ((-.28, '#8A3A4A', .72), (.02, '#4A6A3E', .80), (.29, '#C89A4A', .50)): o = torno('cas', [(.02, 0), (.10, -.05), (.14, -h * .5), (.16, -h), (.10, -h), (.02, -h + .02)], (1.36 + dx, YW - .13, 1.93), m_('cs' + c, c, rug=.95), n=18); o.scale = (.86, .55, 1.); [tubo('mg', [(1.36 + dx + sx * .07, YW - .15, 1.86), (1.36 + dx + sx * .13, YW - .17, 1.62), (1.36 + dx + sx * .12, YW - .16, 1.93 - h * .82)], .042, m_('cs' + c, c, rug=.95), 10) for sx in (-1, 1)]; torno('gl', [(.05, 0), (.085, -.02), (.09, -.07), (.05, -.06)], (1.36 + dx, YW - .13, 1.95), m_('gola', '#F2E2C4', rug=1.), n=16)
    caixa('mq', (.62, .05, .48), (-1.36, YW - .03, 1.86), LATAO_(), bis=.02); caixa('mqt', (.52, .02, .38), (-1.36, YW - .06, 1.86), m_('quadk', '#7AB0D8', rug=.8), bis=0); malha('mqm', [(-1.60, YW - .073, 1.69), (-1.12, YW - .073, 1.69), (-1.24, YW - .073, 1.90), (-1.32, YW - .073, 1.82), (-1.44, YW - .073, 1.99)], [(0, 1, 2, 3, 4)], m_('quadm', '#F4F8FF', rug=.8)); [caixa('mn', (.36, .30, .56), (x, YW - .17, .28), PAU(), bis=.02) for x in (1.36, -1.36)]; cil('cnd', .035, .16, (-1.36, YW - .17, .64), m_('velak', '#FFF4DC', emi=.25), n=14); esfera('jr', (.09, .09, .12), (1.30, YW - .17, .67), m_('jarrak', '#3E8AB0', rug=.3, esp=.6), None, 18)
    lampada_e((1.36, 1.0, 2.62), None, 16., '#FFD9A0')
    tubo('gan', [(0, YW - .02, GANCHO[2] + .02), (0, YW - .20, GANCHO[2] + .05), (0, GANCHO[1], GANCHO[2]), (0, GANCHO[1] - .03, GANCHO[2] + .04)], .016, LATAO_(), 8)
def luz_salao(quente=1., janela=1., amb='#A8B0F0', chao='#9A86A8', forca=.95, rot=30, enche=40., brilho=1.1):
    """light of the hall at night: warm lamp, blue moon through the windows"""
    mundo('ceu4_noite', amb=amb, forca=forca, rot=rot, chao=chao, brilho=brilho); sol((-.30, -.62, -.52), .85 * janela, '#A8C0FF')
    [luz((x, YW - .55, 1.9), 11 * janela, '#9AB4FF', .5) for x in XJ]; luz((1.0, -1.6, 2.6), enche * quente, '#FFE2C2', .7); luz((-3.6, -1.2, 2.4), enche * .8 * quente, '#FFD2A4', .7); luz((3.9, -1.0, 2.4), enche * .6 * quente, '#FFD8B0', .7)
# ---------------------------------------------------------------- outside
def neve_chao(trilha=None, foco=(0., 6.), area=(-60, 60, 3.4, 90)):
    """snow field of the yard with soft drifts; trilha = [(x, y)] footprints"""
    def f(X, Y):
        z = .05 * np.sin(X * .9 + 1) * np.sin(Y * .7) + .03 * np.sin(X * 2.3) * np.cos(Y * 1.9 + 1); z = z * np.clip((np.abs(Y - YF) - .2) / 2., 0, 1) + .20 * np.exp(-((Y - YF - .15) / .34) ** 2) * (np.abs(X - XP) > .9) * (1 + .3 * np.sin(X * 2.1)); z = z + np.clip((np.hypot(X, Y - 6) - 22) / 14, 0, 1) * (1.2 + .8 * np.sin(X * .13) * np.cos(Y * .11))
        for a, b in (trilha or ()): z = z - .055 * np.exp(-(((X - a) / .085) ** 2 + ((Y - b) / .14) ** 2))
        return z - .02
    o = terreno(f, area, (230, 230) if trilha else (170, 170), foco); o.data.materials.clear(); o.data.materials.append(NEVE()); o.data.polygons.foreach_set('material_index', np.zeros(len(o.data.polygons), np.int32)); return o
def pinho_n(p, h, seed=0):
    """snow-covered fir: dark green tiers, white caps"""
    v = vazio('pin', p); r = rg(seed); cil('tr', .11 * h / 4, h * .3, (0, 0, h * .12), m_('troncok', '#5A4048', rug=.9), n=10, pai=v); m1 = m_('fir', '#2E6A62', rug=.9); n = 6
    for k in range(n):
        z = h * (.16 + .80 * k / n); R_ = h * .27 * (1 - k / (n + .6)); d = h * .24; V = []; W = []; m = 18
        for i in range(m): a = i * 2 * math.pi / m + k; q_ = R_ * (1 if i % 2 else .80) * r.uniform(.93, 1.07); V.append((q_ * math.cos(a), q_ * math.sin(a), z - .05 * h * (i % 2))); W.append((q_ * .86 * math.cos(a), q_ * .86 * math.sin(a), z + .012 * h - .03 * h * (i % 2)))
        malha('f', V + [(0, 0, z + d)], [(i, (i + 1) % m, m) for i in range(m)], m1, pai=v); malha('fn', W + [(0, 0, z + d * 1.10)], [(i, (i + 1) % m, m) for i in range(m)], NEVE(), pai=v)
    return v
def serra_n(tras=False):
    """snowy mountains far away, both directions"""
    for d, h, c, s in ((700, 150, '#7E94D0', 3), (420, 70, '#A8BCEC', 9)): L.serra(c, d, h, -180, 180, s, z=-3)
def fachada_k(luzj=None, sala=True, placa_=True, tras_=True):
    """front of the hotel seen from the yard (faces +y): thick snowy roof with icicles, sign, lantern by the door, firewood, chimney"""
    nv = NEVE(); w = PAU(); caixa('bei', (13.4, 1.0, .16), (.5, YF + .28, 3.42), w, (.0, 0, 0), bis=.02, eixo=0); caixa('tlh', (13.4, 5.6, .16), (.5, YF - 1.9, 4.70), TAB('telk', '#7A3E4A', .6, 1.8), (-.50, 0, 0), bis=.02, eixo=0); lombo('nvt', -6.35, 7.35, YF + .30, YF + .98, 3.44, .42, nv, 60, seed=4); V = []; X = np.linspace(-6.3, 7.3, 40); r = rg(6)
    for i, x in enumerate(X): V += [(x, YF + .84, 3.52 + .06 * math.sin(x * 2)), (x, YF + .2, 4.02 + .05 * math.sin(x * 1.7 + 1)), (x, YF - 4.2, 6.42)]
    malha('nvt2', V, [(3 * i + j, 3 * i + j + 3, 3 * i + j + 4, 3 * i + j + 1) for i in range(39) for j in range(2)], nv, liso=True)
    gl_ = m_('gelo', '#CFE8FF', rug=.1, esp=1., emi=.18); [cil('gl', .001, h, (x, YF + .80, 3.42 - h / 2), gl_, n=10, r2=.030 + .02 * r.random()) for x, h in zip(np.arange(-6.1, 7.2, .23) + r.uniform(-.07, .07, 58), r.uniform(.10, .46, 58) ** 1.2 * 1.3)]
    if placa_: caixa('plk', (2.0, .10, .56), (XP - .1, YF + .10, 2.72), m_('plcor', '#8A2E3A', rug=.5), bis=.03); caixa('plk2', (2.12, .06, .68), (XP - .1, YF + .06, 2.72), LATAO_(), bis=.03); letreiro_f('HOTEL', (XP - .1, YF + .17, 2.72), 1.6, '#FFD23E', None, 1, .38); lombo('nvs', XP - 1.15, XP + .95, YF - .02, YF + .20, 3.05, .12, nv, seed=2)
    caixa('dg', (1.7, .9, .16), (XP, YF + .45, .06), PEDRA_(), bis=.03); lombo('nvd', XP - .8, XP + .8, YF + .02, YF + .25, .12, .05, nv, seed=7)
    v = vazio('lant', (XP - .95, YF + .24, 1.92)); caixa('lb', (.16, .16, .03), (0, 0, .17), PRETO_(), pai=v, bis=.01); caixa('lb', (.16, .16, .03), (0, 0, -.12), PRETO_(), pai=v, bis=.01); caixa('lg', (.11, .11, .24), (0, 0, .02), emis('lantk', '#FFB84A', lambda q: 5., '#FFE0A0'), pai=v, bis=.01); [caixa('lp', (.015, .015, .28), (a * .065, b * .065, .02), PRETO_(), pai=v, bis=0) for a in (-1, 1) for b in (-1, 1)]; luz((XP - .95, YF + .7, 1.9), 30, '#FFB45A', .2)
    r = rg(8); [cil('lenha', .085, .55, (-4.55 + .18 * (i % 7) + .09 * (i // 7 % 2), YF + .32, .10 + .155 * (i // 7)), m_('lenha%d' % (i % 3), ('#B07A4E', '#9A6440', '#C08E5E')[i % 3], rug=.9), (R90, 0, 0), 14, bis=.01) for i in range(35)]; lombo('nvl', -4.75, -3.2, YF + .04, YF + .60, .82, .17, nv, seed=5)
    if sala:                                                 # warm hall behind the panes
        f = luzj or (lambda q: 1.); m = emis('salaq', '#FFA94E', lambda q: .85 * f(q), '#8A4A3A'); caixa('sq', (12, .1, 3.2), (.5, .6, 1.55), m, bis=0); caixa('sc', (12, 2.6, .1), (.5, 1.9, .0), m_('sachao', '#8A4A34', rug=.8, emi=.25), bis=0); caixa('st', (12, 2.6, .1), (.5, 1.9, 3.2), m_('sateto', '#8A4A34', rug=.8, emi=.15), bis=0); [luz_v((x, YF + .75, 1.5), lambda q: 24 * f(q), '#FFA04A', .5) for x in XJ]
def quintal(q0, q1, ab=(None,) * 3, quebra=(None,) * 3, tabuas=(None,) * 3, porta=lambda q: 0., trilha=None, luzj=None, foco=(0., 6.), pinhos=True):
    """whole yard seen towards the house"""
    neve_chao(trilha, foco); parede_v(-5.9, 6.9, 3.4); [janela_k(XJ[i], ab[i] or (lambda q: 0.), q0, q1, quebra[i], tabuas[i]) for i in range(3)]; porta_k(q0, q1, porta); fachada_k(luzj); serra_n(); [caixa('lat', (.3, 9, 3.4), (x, YF - 4.4, 1.7), PEDRA_(), bis=0) for x in (-5.8, 6.8)]
    if pinhos: [pinho_n(p, h, i) for i, (p, h) in enumerate((((-7.9, 4.6, 0), 5.2), ((-9.6, 1.5, 0), 6.8), ((9.0, 4.4, 0), 5.6), ((10.8, 1.2, 0), 7.2), ((-11.5, 7.5, 0), 6.0), ((12.4, 7.8, 0), 5.6)))]
def fora_janela():
    """what you see from the hall through the windows: snow, firs, moonlit mountains"""
    neve_chao(None, (0, 7.)); serra_n(); [pinho_n(p, h, i) for i, (p, h) in enumerate((((-6.2, 13., 0), 5.2), ((-2.6, 17., 0), 6.4), ((1.9, 14.5, 0), 4.6), ((4.4, 19., 0), 7.), ((7.6, 13.5, 0), 5.4), ((-10., 19., 0), 7.), ((11.5, 20., 0), 6.6)))]
def pa_n(p, rot):
    """big snow shovel: ash handle, blue steel blade"""
    v = vazio('pa', p); v.rotation_euler = rot; cil('cb', .024, 1.05, (0, 0, .70), PAU(), n=14, pai=v); tubo('al', [(-.09, 0, 1.22), (-.09, 0, 1.33), (.09, 0, 1.33), (.09, 0, 1.22), (-.09, 0, 1.22)], .018, m_('alcp', '#E8443A', rug=.4), 8, v); caixa('lm', (.36, .03, .42), (0, .0, .0), m_('lamp', '#3E8AC8', rug=.35, met=.3, esp=.6), pai=v, bis=.012); caixa('lm2', (.36, .035, .05), (0, 0, -.20), ACO_(), pai=v, bis=.01); return v
