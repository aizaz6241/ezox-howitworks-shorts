# dedo3d.py : single-aisle cabin with big real windows (you see the sky through them), outside skin with windows, giant cut window with three panes, grand piano, cockpit, white clouds
from aviao3d import *
from aviao3d import _liso, _loft
import aviao3d as _AV
from dedo_medidas import *
Q_ = lambda c: plano.CLIPES[c]['q']
def _oval(ry, rz, n=56, e=.72): a = np.linspace(0, 2 * np.pi, n, endpoint=False); return np.c_[np.sign(np.cos(a)) * np.abs(np.cos(a)) ** e * ry, np.sign(np.sin(a)) * np.abs(np.sin(a)) ** e * rz]
def vidro_m(nome='d_vidro', cor='#BFE8F4', alfa=.12, rug=.08):
    """see-through glass; give the objects ['semz'] = 1 so that the people behind are not hidden"""
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    m = bpy.data.materials.new(nome); m.use_nodes = True; m['ref'] = 1; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = cor4(cor); b.inputs['Alpha'].default_value = alfa; b.inputs['Roughness'].default_value = rug; b.inputs['Specular IOR Level'].default_value = .6; b.inputs['Emission Color'].default_value = cor4(cor); b.inputs['Emission Strength'].default_value = .35; m.surface_render_method = 'BLENDED'; m.use_backface_culling = False
    return m
def ceu_d(giro=60, forca=.80, amb='#BFD4FF', chao='#F0DCCB', brilho=1.0, sobe=.26):
    """blue day sky; sobe lifts the look-up so that the horizon outside the windows is blue with clouds, not white haze"""
    w = mundo('ceu4_dia', amb=amb, forca=forca, rot=giro, chao=chao, brilho=brilho); [n.inputs['Location'].__setattr__('default_value', (0, 0, sobe)) for n in w.node_tree.nodes if n.type == 'MAPPING']; return w
def nuvens_d(L, vel=0., q0=0, q1=1, seed=3):
    """white day clouds = [(x, y, z, size)]"""
    o = nuvens(L, vel, q0, q1, seed, '#9FC4EE'); m = [c for c in o.children if c.data][0].data.materials[0]
    for n in m.node_tree.nodes:
        if n.type == 'MIX': n.inputs[6].default_value = cor4('#B9CFEA'); n.inputs[7].default_value = cor4('#E9F1FA')
    m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .16; return o
def tapete_nuvens(q0, q1, z=-26., vel=.35, n=170, seed=5, area=(-190, 60, -170, 170)):
    r = rg(seed); return nuvens_d([(x, y, zz, t) for x, y, zz, t in zip(r.uniform(*area[:2], n), r.uniform(*area[2:], n), r.uniform(z - 6, z + 3, n), r.uniform(7, 15, n))], vel, q0, q1, seed)
# ---------------------------------------------------------------- cabin
_PX = np.array([(0, 2.14), (.4, 2.17), (.9, 2.17), (1.24, XP), (1.45, 2.115), (1.80, 2.05)])
def _xw(z): return np.interp(z, _PX[:, 0], _PX[:, 1])
def painel_j(pai=None):
    """one metre of left wall with a big window you can look through; origin on the floor at the middle of the window"""
    v = vazio('painel_j', (0, 0, 0), pai); o = _oval(JRY + .035, JRZ + .035, 64); cs = [(.5, 1.80 - JZ), (-.5, 1.80 - JZ), (-.5, -JZ), (.5, -JZ)]; V = []
    R_ = []
    for y, z in o:
        k = min((.5 / abs(y)) if abs(y) > 1e-6 else 9e9, ((1.80 - JZ) / z) if z > 1e-6 else (-JZ / z) if z < -1e-6 else 9e9); R_.append((y * k, z * k))
    for a, b in cs: i = int(np.argmin([math.hypot(y - a, z - b) for y, z in R_])); R_[i] = (a, b)
    for u in (0., .12, .35, .65, 1.):
        for (y, z), (a, b) in zip(o, R_): yy, zz = y + (a - y) * u, z + (b - z) * u; V.append((-_xw(JZ + zz), yy, JZ + zz))
    n = 64; I = np.arange(5 * n).reshape(5, n); J = np.roll(I, -1, 1); malha('parj', V, np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4), LISO2(), liso=True, pai=v)
    f = lambda k, x: np.c_[np.full(56, x), _oval(JRY + k, JRZ + k)[:, 0], JZ + _oval(JRY + k, JRZ + k)[:, 1]]; X = -XP
    _loft('mold_j', [f(.085, X - .01), f(.085, X + .028), f(.050, X + .050), f(.015, X + .034), f(0, X + .004), f(-.006, X - .10)], BR_(), v); _loft('fora_j', [f(-.006, X - .10), f(.0, X - .16)], mat('d_bor', '#8E9AAC', rug=.4, met=.4), v)
    g = malha('vid_j', f(0, X - .004), [tuple(range(56))], vidro_m(), pai=v); g['semz'] = 1; caixa('rodap', (.05, 1.0, .20), (-2.12, 0, .10), CR2(), pai=v, bis=.01); caixa('friso', (.02, 1.0, .03), (-2.155, 0, .66), mat('d_friso', '#35A0B4', rug=.5), pai=v, bis=.006); return v
def cabine_d(filas=range(0, 9), sem=(), sem_dir=(), y0=-6., y1=4.4, q0=0, q1=1, luzes=1., bins=True, frente=True, lados=(-1, 1), sem_bin=(), so_jan=False):
    """whole cabin. sem / sem_dir = rows without seats on the left / right, so the lens can stand there"""
    L_ = y1 - y0; ym = (y0 + y1) / 2; caixa('chao_c', (4.6, L_, .2), (0, ym, -.1), carpete(), bis=0); [caixa('gui', (.014, L_, .010), (x, ym, .005), mat('pl_gui', '#FFD98A', emi=.55), bis=0) for x in (-.46, .46)]
    A0 = assento((0, 50, 0)); P0 = painel_j(); P0.location = (0, 60, 0); B0 = corpo_bin((0, 50, 0)); D0 = porta_bin((0, 50, 0)); S0 = psu((0, 50, 0)); ks = [k for k in range(-2, 22) if y0 - .4 < JY(k) < y1 + .4]
    for s in lados:
        for k in filas:
            if k not in (sem if s < 0 else sem_dir): [clona(A0, (s * x, FIL(k), 0)) for x in ((XJ1,) if so_jan and s < 0 else (XC1, XJ1))]
        for k in ks:
            clona(P0, (0, JY(k), 0), (-s, 1, 1))
            if bins and k not in sem_bin: w = vazio('mod', (0, JY(k), 0)); w.scale = (-s, 1, 1); clona(B0, (0, 0, 0), pai=w); clona(D0, (PB[0][0], 0, PB[0][1]), pai=w); clona(S0, (-1.04, .28, 1.735), pai=w)
    X = np.linspace(-.80, .80, 13); V = [(x, y, 2.40 + .16 * (1 - (x / .80) ** 2) ** .5) for y in (y0, y1) for x in X]; malha('teto_c', V, [(i, i + 1, 14 + i, 13 + i) for i in range(12)], LISO(), liso=True); [caixa('lt', (.05, L_, .03), (s * .74, ym, 2.415), mat('pl_faixa', '#FFE7B0', emi=1.3), bis=0) for s in (-1, 1)]
    for y, a in ((y1, 1), (y0, -1)):
        if a < 0 and not frente: continue
        fundo_d(y, a)
    if luzes:
        for y in np.arange(y0 + 1., y1, 2.0): luz((0, y, 1.80), 19 * luzes, '#FFF0DC', .45)
        for y in np.arange(y0 + .8, y1, 2.0):   # daylight from the windows
            for s in lados: luz((s * 1.75, y, 1.40), 10 * luzes, '#EAF2FF', .35)
    [o.__setattr__('hide_render', True) for r in (A0, P0, B0, D0, S0) for o in [r] + list(r.children_recursive)]
def fundo_d(y, a=1):
    """end wall: laminate, aisle with a curtain, toilet door on the right with a lit sign. a = 1 rear (faces -y)"""
    lm = laminado('lam_d', '#3A98A8', '#48AEBC'); [caixa('pf', (1.72, .10, 2.7), (s * 1.36, y + a * .05, 1.3), lm, bis=.01) for s in (-1, 1)]; caixa('pfc', (1.1, .10, .5), (0, y + a * .05, 2.40), lm, bis=.01); c = CR(); [caixa('bat', (.07, .16, 2.12), (s * .50, y, 1.06), c, bis=.015) for s in (-1, 1)]; caixa('bat2', (1.07, .16, .07), (0, y, 2.13), c, bis=.015)
    n = 60; X = np.linspace(-.47, .47, n); V = [(x, y + a * .10 + .045 * math.sin(i * .95), z) for z in (2.10, .03) for i, x in enumerate(X)]; o = malha('cortina_d', V, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], mat('d_cort', '#E8744E', rug=.95), liso=True); o.modifiers.new('e', 'SOLIDIFY').thickness = .012
    d = almof('ptw', (.70, .05, 1.92), (1.30, y - a * .02, .98), c, .02); [almof('ptw2', (.54, .02, h), (1.30, y - a * .055, z), CR2(), .012) for z, h in ((1.42, .82), (.52, .66))]; almof('macw', (.05, .04, .16), (1.04, y - a * .07, 1.0), MET(), .012); almof('plw', (.24, .02, .24), (1.30, y - a * .075, 1.50), mat('d_plw', '#2E8C9E', rug=.4), .02)
# ---------------------------------------------------------------- outside skin with windows
def pele_fora(ks, q0=0, q1=1, y0=-14., y1=14.):
    """close outside view of the left side: painted skin with rivets and panel lines, one big window per row. The people behind them are drawn in 2D"""
    m = mat_casco(); a = np.linspace(-np.pi, np.pi, 100, endpoint=False); f = lambda y: np.c_[RFU * np.cos(a), np.full(100, y), 1.1 + RFU * np.sin(a)]; Y = np.linspace(y0, y1, 30); _loft('pele_f', [f(y) for y in Y], m, None); jm = mat('jan_mol2', '#D2DAE6', rug=.35, met=.3, esp=.6); jl = mat('jan_int', '#FFE6BC', rug=.7, emi=.62); ln = mat('d_linha', '#A9B4C6', rug=.6)
    for y in np.arange(y0 + 1.0, y1, 2.0): tubo('junta', [(1.0005 * RFU * math.cos(t), y, 1.1 + 1.0005 * RFU * math.sin(t)) for t in np.linspace(np.pi - 1.2, np.pi + 1.2, 40)], .006, ln, 5); [cil('reb', .010, .012, (RFU * math.cos(t), y + s * .05, 1.1 + RFU * math.sin(t)), ln, (0, PI / 2 - t, 0), 8) for t in np.linspace(np.pi - .95, np.pi + .95, 44) for s in (-1, 1)]
    X = lambda z, k=0.: -math.sqrt(RFU ** 2 - (z - 1.1) ** 2) - k
    for k in ks:
        y = JY(k); g = lambda e, kx: np.array([(X(JZ + b, kx), y + a_, JZ + b) for a_, b in _oval(JRY + e, JRZ + e)]); _loft('m_f', [g(.085, -.01), g(.085, .020), g(.045, .034), g(.01, .020), g(0, -.03)], jm, None); malha('int_f', g(.012, .022), [tuple(range(56))], jl)
# ---------------------------------------------------------------- the giant cut window
def aviao_day(p, rot, s, q0, q1, f=None):
    """whole plane (widebody of aviao3d) as one piece; f(q) = (place, turn)"""
    antes = set(bpy.data.objects); fuselagem(None); asas(); novo = [o for o in bpy.data.objects if o not in antes and o.parent is None]; w = vazio('todo')
    for o in novo: o.parent = w
    w.scale = (s,) * 3; tomba(w, f or (lambda q: (p, rot)), q0, q1); return w
def la_m():
    s = No('d_la'); v = s.tc.outputs['Object']; n = s.ru(v, (7., 7., 7.), 5, .7, .8); g = s.ru(v, 1.4, 3, .5); c = s.mi(s.fx(n, .35, .65), '#F2B84E', '#FFE08A'); c = s.mi(s.fx(g, .55, .7, 0, .5), c, '#E89A3A'); s.relevo(n, .9, .06); return s.fim(c, .95, .1)
XL0, XL1 = -.98, 1.34                              # inside lining and outside skin of the giant wall
def parede_gig(fundo_=True, q0=0, q1=1):
    """plane wall cut open at y = 0: cabin lining on the left, painted skin on the right, wool between them, the half tunnel in which the panes stand"""
    A_, B_ = VA + .07, VB + .07; t = np.linspace(-np.pi / 2, np.pi / 2, 50); e = .72; hy = np.abs(np.cos(t)) ** e * A_; hz = np.sign(np.sin(t)) * np.abs(np.sin(t)) ** e * B_; n = len(t); Z0, Z1, Y1 = -1.6 - VZ, 4.4 - VZ, 6.
    ys = [np.c_[np.full(n, x), hy, VZ + hz] for x in (XL0, XL1)]; _loft('tunel_g', [ys[0], ys[0] + [.06, 0, 0], ys[1] - [.06, 0, 0], ys[1]], _liso('d_tun', '#F1E9DE', '#FBF6EE'), None, False)
    R_ = []
    for y, z in zip(hy, hz):
        k = min(Y1 / y if y > 1e-5 else 9e9, Z1 / z if z > 1e-5 else Z0 / z if z < -1e-5 else 9e9); R_.append((y * k, z * k))
    for a, b in ((Y1, Z1), (Y1, Z0)): i = int(np.argmin([math.hypot(y - a, z - b) for y, z in R_])); R_[i] = (a, b)
    for x, m in ((XL0, LISO2()), (XL1, mat_casco())): V = [(x, y, VZ + z) for y, z in zip(hy, hz)] + [(x, a, VZ + b) for a, b in R_]; malha('face_g', V, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], m)
    for z0, z1 in ((-1.6, VZ - B_), (VZ + B_, 4.4)): h = z1 - z0; caixa('la', (XL1 - XL0 - .20, .05, h), ((XL0 + XL1) / 2, .025, (z0 + z1) / 2), la_m(), bis=0); caixa('sec1', (.11, .07, h), (XL0 + .055, .02, (z0 + z1) / 2), CR2(), bis=.01); caixa('sec2', (.10, .07, h), (XL1 - .05, .02, (z0 + z1) / 2), mat('d_alu', '#AEB9C8', rug=.35, met=.5, esp=.6), bis=.01)
    for sg in (-1, 1): caixa('sec3', (XL1 - XL0, .08, .09), ((XL0 + XL1) / 2, .02, VZ + sg * (B_ + .03)), mat('d_alu', '#AEB9C8', rug=.35, met=.5, esp=.6), bis=.01)
    if fundo_:   # cabin behind the lining, on the left
        caixa('ch_g', (9., 9., .2), (XL0 - 4.5, 3.0, -.1), carpete(), bis=0); lm = laminado('lam_d', '#3A98A8', '#48AEBC'); caixa('pf_g', (9., .1, 6.), (XL0 - 4.5, 3.2, 2.9), _liso('d_fundo', '#F0D9B8', '#F8E6CA'), bis=0); caixa('pf_r', (9., .12, .9), (XL0 - 4.5, 3.14, .45), lm, bis=0); [assento((x, 2.2, 0)) for x in (-2.3, -3.1)]; luz((XL0 - 1.2, -1.2, 2.6), 34, '#FFEBD0', .5); luz((XL0 - 3.0, 1.0, 2.8), 34, '#FFE4C0', .5)
CORV = (('#2E8FD8', '#9AD4FF'), ('#1FA383', '#A6F0DA'), ('#E8744E', '#FFD6C4'))
def vidraca_g(i, pai=None, furo=False):
    """one giant pane, across x, origin in its middle: thick coloured rim, see-through face; furo = the tiny hole with a steel ring"""
    v = vazio('vidr%d' % i, (0, 0, 0), pai); a, b = CORV[i]; o = lambda k, x: np.c_[np.full(56, x), _oval(VA + k, VB + k)]; rm = mat('d_rim%d' % i, a, rug=.25, esp=.7, emi=.12); _loft('rim', [o(-.055, -.05), o(-.02, -.065), o(0, -.04), o(0, .04), o(-.02, .065), o(-.055, .05), o(-.055, -.05)], rm, v); vd = vidro_m('d_vg%d' % i, b, .34, .1)
    for x in (-.03, .03): g = malha('fv', o(-.05, x), [tuple(range(56))], vd, pai=v); g['semz'] = 1
    if furo: torno('aro_f', [(.052, -.05), (.082, -.05), (.082, .05), (.052, .05), (.052, -.05)], (0, 0, VF - VZ), mat('d_aro', '#FFC83E', rug=.3, met=.3, esp=.7, emi=.25), (0, PI / 2, 0), 28, pai=v); cil('fp', .050, .075, (0, 0, VF - VZ), mat('d_preto', '#1A1622', rug=1., esp=0.), (0, PI / 2, 0), 24, pai=v)
    return v
def pneu(p, rot=(0, 0, 0), s=1., pai=None):
    """car tire on a steel rim, axis along z"""
    v = vazio('pneu', p, pai); v.rotation_euler = rot; v.scale = (s,) * 3; b = mat('d_borr', '#2C2A34', rug=.85); torno('pn', [(.19, -.09), (.27, -.105), (.33, -.085), (.345, 0), (.33, .085), (.27, .105), (.19, .09), (.19, -.09)], (0, 0, 0), b, n=48, pai=v); torno('ar', [(.001, .03), (.06, .05), (.10, .02), (.17, .02), (.20, .085), (.205, .07), (.18, 0), (.18, -.06), (.001, -.06)], (0, 0, 0), mat('d_aroc', '#D5DCE8', rug=.25, met=.6, esp=.7), n=40, pai=v)
    [caixa('gm', (.035, .02, .19), (.345 * math.cos(t), .345 * math.sin(t), 0), b, (0, 0, t), .004, v) for t in np.linspace(0, 2 * np.pi, 34, endpoint=False)]; [cil('pf', .012, .03, (.115 * math.cos(t), .115 * math.sin(t), .03), mat('d_escp', '#5A6070', rug=.4, met=.5), n=10, pai=v) for t in np.arange(5) * 2 * np.pi / 5]; return v
# ---------------------------------------------------------------- grand piano
def piano_c(pai=None, tampa=.55):
    """black grand piano; keyboard side towards -y, 1.5 m wide, 1.9 m long, floor at z = 0. Returns its empty"""
    v = vazio('piano', (0, 0, 0), pai); pt = mat('d_laca', '#1E1A26', rug=.12, esp=.9); pt.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = .6; ou = mat('d_ouro', '#E8B04A', rug=.3, met=.5, esp=.7); br = mat('d_marfim', '#FFFBF0', rug=.25, esp=.6)
    C = catm([(-.75, -.55), (-.75, .2), (-.75, .95), (-.60, 1.28), (-.30, 1.32), (-.02, 1.08), (.10, .72), (.34, .42), (.62, .22), (.75, -.05), (.75, -.55)], 60); n = len(C); 
    def placa_(nome, z0, z1, m, k=1., p=v): c = C.mean(0); D = c + (C - c) * k; return malha(nome, [(x, y, z0) for x, y in D] + [(x, y, z1) for x, y in D], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, pai=p)
    placa_('corpo', .62, .92, pt); placa_('ouro', .921, .926, ou, .94); [tubo('corda', [(-.62 + i * .062, -.25, .94), (-.62 + i * .062 - .02 * i / 10, max(.25, 1.12 - i * .052), .94)], .0045, mat('d_corda', '#F6E4B0', rug=.3, met=.6), 5, v) for i in range(20)]
    lid = vazio('tampa', (-.75, 0, .94), v); lid.rotation_euler = (0, -tampa, 0); t = vazio('t2', (.75, 0, -.94), lid); placa_('tampa', .945, .975, pt, 1.01, t); tubo('vara', [(.62, .10, .93), (.46, .10, .94 + 1.15 * math.sin(tampa))], .012, ou, 8, v)
    caixa('tecl', (1.42, .30, .10), (0, -.68, .66), pt, pai=v, bis=.02); [caixa('br', (.0255, .19, .03), (-.64 + i * .0267, -.70, .725), br, pai=v, bis=.003) for i in range(49)]; [caixa('pr', (.014, .115, .03), (-.627 + i * .0267, -.655, .748), pt, pai=v, bis=.003) for i in range(48) if i % 7 not in (2, 6)]; [caixa('bl', (.06, .30, .16), (s * .71, -.68, .70), pt, pai=v, bis=.02) for s in (-1, 1)]; caixa('est', (1.30, .05, .22), (0, -.42, 1.03), pt, (-.25, 0, 0), .01, v)
    for x, y in ((-.60, -.45), (.60, -.45), (-.45, 1.0)): cil('perna', .075, .56, (x, y, .34), pt, r2=.045, n=20, pai=v); cil('rod', .045, .04, (x, y, .045), ou, (0, PI / 2, 0), 16, pai=v)
    return v
# ---------------------------------------------------------------- cockpit
def cockpit(q0, q1):
    """flight deck seen from the windscreen: captain's seat, back wall with breakers and door, side windows with sky, overhead panel, glareshield with screens in front"""
    cz = _liso('d_cz', '#7E8EA4', '#92A2B8'); cz2 = _liso('d_cz2', '#5E6C84', '#6C7C94'); e = ESC_(); caixa('ck_ch', (3.6, 4.2, .2), (0, .6, -.1), carpete(), bis=0); caixa('ck_f', (3.6, .1, 2.9), (0, 1.75, 1.3), cz, bis=0); r = rg(6); cs = [mat('d_l%d' % i, c, rug=.4, emi=.9) for i, c in enumerate(('#7CFF9A', '#FFC24A', '#FF6A5A', '#8AD8FF', '#FFFFFF'))]
    d = almof('ck_p', (.74, .06, 1.96), (.0, 1.69, .98), CR2(), .03); almof('ck_m', (.05, .05, .18), (.28, 1.63, 1.0), MET(), .01)
    for s in (-1, 1):
        almof('pai', (.62, .08, 1.5), (s * .84, 1.68, 1.42), cz2, .03)
        for i in range(7):
            for j in range(13): x, z = s * .84 - .24 + i * .08, .80 + j * .095; cil('bt', .014, .03, (x, 1.625, z), e if r.random() < .72 else cs[r.integers(5)], (PI / 2, 0, 0), 8)
        P = [(s * 1.78, -1.3, .95), (s * 1.70, .75, .95), (s * 1.42, .75, 1.95), (s * 1.46, -1.3, 1.95)]; caixa('lat', (.16, 3.4, .95), (s * 1.74, .2, .48), cz, bis=.02); [tubo('mol', [P[i], P[(i + 1) % 4]], .055, cz2, 10) for i in range(4)]; tubo('mol2', [(s * 1.74, -.35, .95), (s * 1.44, -.35, 1.95)], .05, cz2, 10); malha('latf', [(s * 1.70, .75, 0), (s * 1.70, 1.75, 0), (s * 1.30, 1.75, 2.5), (s * 1.42, .75, 1.95)], [(0, 1, 2, 3)], cz)
    caixa('teto_k', (2.95, 3.2, .1), (0, .2, 2.10), cz, bis=.02); caixa('ohp', (1.0, 1.7, .10), (0, -.1, 2.02), cz2, bis=.03)
    for i in range(9):
        for j in range(12): cil('ob', .018, .04, (-.4 + i * .1, -.85 + j * .14, 1.955), e if r.random() < .6 else cs[r.integers(5)], n=8)
    for x in (-.62, .62):   # pilot seats: sheepskin
        t = mat('d_ovelha', '#EADBC2', rug=1.); almof('ck_a', (.56, .54, .16), (x, .50, .48), t, .07); b = almof('ck_e', (.56, .15, .86), (x, .80, .98), t, .07, (-.10, 0, 0)); almof('ck_c', (.34, .13, .22), (x, .86, 1.50), t, .06, (-.10, 0, 0)); caixa('ck_b', (.40, .40, .40), (x, .55, .20), e, bis=.03); [almof('ck_br', (.07, .40, .06), (x + s * .33, .46, .74), e, .02) for s in (-1, 1)]
    luz((-.3, -1.1, 1.75), 62, '#FFEAD0', .4); luz((.9, -.6, 1.7), 34, '#DCEBFF', .4); luz((-.1, 1.1, 1.85), 22, '#FFD9A6', .2)
