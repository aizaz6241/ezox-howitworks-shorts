# torre3d.py : the iron tower of Paris: whole tower as fine lattice, outside stairs, spiral stairs, top gallery with the little cabin (door, hatch, elevator gate), secret room and lab, the ground under the tower, the city from above, the planet with radio range
from hotel3d import *
from aviao3d import _liso
from torre_medidas import *
PI = math.pi
def tinta_f(nome='t_ferro', a='#8E4A30', b='#B4643E', c='#D08A58', neb=None):
    """painted iron: warm brown, rust, light worn edges"""
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); v = s.tc.outputs['Object']; n = s.ru(v, .9, 5, .6); f = s.ru(v, 6., 4, .7); x = s.mi(s.fx(n, .32, .68), a, b); x = s.mi(s.fx(f, .56, .74, 0, .65), x, c); x = s.mi(s.fx(f, .40, .28, 0, .5), x, '#5E2C22'); s.relevo(f, .25, .02); return s.fim(x, .55, .4, neb)
FERRO = lambda: tinta_f(); FERRO2 = lambda: tinta_f('t_ferro2', '#6E3626', '#8E4A30', '#B4643E'); FERRO3 = lambda: tinta_f('t_ferro3', '#C07A48', '#DC9A62', '#F0BC86')
VERC = lambda: _liso('t_verde', '#1E6E6A', '#2A8680', .5); VERC2 = lambda: _liso('t_verde2', '#17524F', '#1E6660', .5); PORTA_V = lambda: _liso('t_porta', '#D8402E', '#EC5A3E', .42); PORTA_V2 = lambda: _liso('t_porta2', '#A82C22', '#BC382A', .45)
PLACA_F = lambda: tinta_f('t_chapa', '#7A4436', '#935544', '#B47660')
def vigas(L_, m, nome='vigas', p=(0, 0, 0), pai=None):
    """many square bars in one mesh: L_ = [(a, b, width)]"""
    A = np.array([x[0] for x in L_], float); B = np.array([x[1] for x in L_], float); W = np.array([x[2] for x in L_], float)[:, None] / 2; d = B - A; d /= np.linalg.norm(d, axis=1)[:, None] + 1e-9; r = np.where(np.abs(d[:, 2:3]) < .9, np.array([[0, 0, 1.]]), np.array([[1., 0, 0]])); u = np.cross(d, r); u /= np.linalg.norm(u, axis=1)[:, None]; v = np.cross(d, u); S_ = ((-1, -1), (1, -1), (1, 1), (-1, 1)); V = np.stack([P + s * u * W + t * v * W for P in (A, B) for s, t in S_], 1).reshape(-1, 3); F_ = np.array([(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (0, 3, 2, 1), (4, 5, 6, 7)]); F_ = (F_[None] + np.arange(len(A))[:, None, None] * 8).reshape(-1, 4); o = malha(nome, V, F_, m, pai=pai); o.location = p; return o
def painel(L_, a0, a1, b0, b1, n, w, wt):
    """lattice girder panel between two chords a0-a1 and b0-b1: n crossed cells"""
    a0, a1, b0, b1 = [np.array(x, float) for x in (a0, a1, b0, b1)]
    for i in range(n): t0, t1 = i / n, (i + 1) / n; p, q, r, s = a0 + (a1 - a0) * t0, a0 + (a1 - a0) * t1, b0 + (b1 - b0) * t0, b0 + (b1 - b0) * t1; L_ += [(p, s, w), (r, q, w), (q, s, wt)]
def torre_v(p=(0, 0, 0), s=1., z0=0., z1=276., m=None, fino=1, pes=True, topo_=True, nome='torre', pai=None):
    """the whole tower as lattice, ground = 0. z0, z1 = part of it; fino = 2 more and thinner bars (near shots)"""
    L_ = []; Z = [z for z in np.r_[np.linspace(0, 55, 6), np.linspace(62, 113, 5), np.linspace(121, 276, 12 * fino)]]; k = 1. if fino == 1 else .62
    if not topo_: Z = [z for z in Z if z <= z1 + 1]
    leg = lambda z: max(3.2, 25 * (1 - z / 125.) * .5 + 1.6) * 1.0
    for i in range(len(Z) - 1):
        a, b = Z[i], Z[i + 1]
        if b < z0 or a > z1 or (54 < a < 60) or (112 < a < 120): 
            if not (54 < a < 60 or 112 < a < 120): continue
        h0, h1 = meia(a), meia(b)
        if b <= 119:
            l0, l1 = leg(a), leg(b)
            for sx in (-1, 1):
                for sy in (-1, 1):
                    C0 = [(sx * (h0 - u * l0 * 2), sy * (h0 - v * l0 * 2), a) for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))]; C1 = [(sx * (h1 - u * l1 * 2), sy * (h1 - v * l1 * 2), b) for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))]
                    for j in range(4): j2 = (j + 1) % 4; L_.append((C0[j], C1[j], 1.5)); painel(L_, C0[j], C1[j], C0[j2], C1[j2], 2, .55, .6)
        else:
            C0 = [(u * h0, v * h0, a) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; C1 = [(u * h1, v * h1, b) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            for j in range(4):
                j2 = (j + 1) % 4; L_.append((C0[j], C1[j], 1.1 * k)); M0, M1 = [(np.array(X[j]) + np.array(X[j2])) / 2 for X in (C0, C1)]; L_.append((M0, M1, .55 * k)); painel(L_, C0[j], C1[j], M0, M1, 2, .30 * k, .34 * k); painel(L_, M0, M1, C0[j2], C1[j2], 2, .30 * k, .34 * k); L_.append((C1[j], C1[j2], .6 * k))
    if z0 < 40:
        for sg in (-1, 1):   # the four arches
            for e in (0, 1):
                A = []; B = []
                for t in np.linspace(0, PI, 25): x, z = math.cos(t) * 37, 8 + math.sin(t) * 38; y = sg * (meia(z) - .6); A.append((x, y, z) if e == 0 else (y, x, z)); x, z = math.cos(t) * 41, 8 + math.sin(t) * 42; y = sg * (meia(min(z, 57)) - .6); B.append((x, y, z) if e == 0 else (y, x, z))
                for i in range(24): L_ += [(A[i], A[i + 1], 1.), (B[i], B[i + 1], 1.), (A[i], B[i + 1], .4), (B[i], A[i + 1], .4), (A[i], B[i], .5)]
    m = m or FERRO(); v = vazio(nome, p, pai); v.scale = (s,) * 3; vigas(L_, m, nome, pai=v); f2, f3 = FERRO2(), FERRO3()
    for z, h, e in ((56.5, 35.5, 4.5), (114, 20.5, 4.), (276, 8.4, 4.4)):
        if z0 - 5 <= z <= z1 + 1 and not (z == 276 and not topo_): caixa('pl', (2 * h, 2 * h, e), (0, 0, z + e / 2), f2, pai=v, bis=.5); caixa('pb', (2 * h + 2, 2 * h + 2, .8), (0, 0, z + e), f3, pai=v, bis=.2); caixa('pc', (2 * h + 1.2, 2 * h + 1.2, .6), (0, 0, z + .2), f3, pai=v, bis=.2); vigas([((-h - .8 + (2 * h + 1.6) * i / n, y, z + e), (-h - .8 + (2 * h + 1.6) * i / n, y, z + e + 1.6), .14) for n in (int(h * 2),) for i in range(n + 1) for y in (-h - .8, h + .8)] + [(a, b, .2) for y in (-h - .8, h + .8) for a, b in (((-h - .8, y, z + e + 1.6), (h + .8, y, z + e + 1.6)), ((y, -h - .8, z + e + 1.6), (y, h + .8, z + e + 1.6)))] + [((x, -h - .8 + (2 * h + 1.6) * i / n, z + e), (x, -h - .8 + (2 * h + 1.6) * i / n, z + e + 1.6), .14) for n in (int(h * 2),) for i in range(n + 1) for x in (-h - .8, h + .8)], f3, pai=v)
    if topo_: cupula(v, 280.5, *(topo_ if isinstance(topo_, tuple) else ()))
    if pes and z0 < 3:
        pd = _liso('t_pedra', '#D8C4A8', '#EBDCC2', .9)
        for sx in (-1, 1):
            for sy in (-1, 1): caixa('sap', (30, 30, 5), (sx * 49.5, sy * 49.5, 1.2), pd, pai=v, bis=.4); caixa('sap2', (31.5, 31.5, .8), (sx * 49.5, sy * 49.5, 3.6), pd, pai=v, bis=.2); caixa('sap3', (32, 32, 1.4), (sx * 49.5, sy * 49.5, .3), pd, pai=v, bis=.2)
    return v
def cupula(v, z, janela=1.8, uma=False):
    """what stands on the top gallery, seen from far: cabin with a lit window, lantern, flag pole"""
    f2, f3 = FERRO2(), FERRO3(); caixa('cab', (9.6, 9.6, 4.6), (0, 0, z + 2.3), VERC(), pai=v, bis=.2); caixa('cabt', (11, 11, .6), (0, 0, z + 4.8), f3, pai=v, bis=.2); [caixa('jj', (1.7, .12, 2.), (x, s * 4.84, z + 2.5), mat('t_jan%g' % janela, '#FFD88A', emi=janela), pai=v, bis=0) for x in (-2.8, 0, 2.8) for s in (-1, 1)]; [caixa('jk', (.12, 1.7, 2.), (s * 4.84, y, z + 2.5), mat('t_jan%g' % janela, '#FFD88A', emi=janela), pai=v, bis=0) for y in (-2.8, 0, 2.8) for s in (-1, 1)]; uma and caixa('ju', (1.9, .2, 2.3), (0, -4.9, z + 2.5), mat('t_janu', '#FFD070', emi=9.), pai=v, bis=0)
    torno('arc', [(4.6, 0), (4.4, 1.2), (3.2, 3.2), (1.6, 4.4), (1.5, 5.), (1.9, 5.1), (1.9, 7.6), (1.3, 8.4), (.3, 9.2), (.16, 9.4), (.12, 19.)], (0, 0, z + 5.1), f2, n=20, pai=v); cil('fa', 1.92, 1.6, (0, 0, z + 11.5), mat('t_farol%g' % janela, '#FFF0C0' if janela > .5 else '#6A6480', emi=2.2 if janela > .5 else .05), n=20, pai=v)
# ---------------------------------------------------------------- the city from above
def fachada(noite=0.):
    """walls with windows; at night a part of the windows glows (uv in metres)"""
    n = 't_fach%g' % noite
    if n in bpy.data.materials: return bpy.data.materials[n]
    m = mtex(n, 'paris1', (1 / 18., 1 / 18.), rug=.9, esp=.05, tinta='#FFFFFF' if not noite else '#9A7AA0', cor_mul=1.); m['ref'] = 1
    if noite:
        N_, l = m.node_tree.nodes, m.node_tree.links; tc = N_.new('ShaderNodeTexCoord'); sp = N_.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['UV'], sp.inputs[0])
        def ma(op, a, b=0.):
            x = N_.new('ShaderNodeMath'); x.operation = op
            for i, k in enumerate((a, b)): l.new(k, x.inputs[i]) if hasattr(k, 'node') else setattr(x.inputs[i], 'default_value', k)
            return x.outputs[0]
        u, v = ma('DIVIDE', sp.outputs[0], 3.), ma('DIVIDE', sp.outputs[1], 3.6); fu, fv = ma('FRACT', u), ma('FRACT', v); wn = N_.new('ShaderNodeTexWhiteNoise'); cb = N_.new('ShaderNodeCombineXYZ'); l.new(ma('FLOOR', u), cb.inputs[0]); l.new(ma('FLOOR', v), cb.inputs[1]); l.new(cb.outputs[0], wn.inputs['Vector']); jan = ma('MULTIPLY', ma('MULTIPLY', ma('LESS_THAN', ma('ABSOLUTE', ma('SUBTRACT', fu, .5)), .22), ma('LESS_THAN', ma('ABSOLUTE', ma('SUBTRACT', fv, .5)), .30)), ma('LESS_THAN', wn.outputs['Value'], .50)); b = N_['Principled BSDF']; b.inputs['Emission Color'].default_value = cor4('#FFC45E'); l.new(ma('MULTIPLY', jan, noite), b.inputs['Emission Strength'])
    return m
def cidade_t(p=(0, 0, 0), raio=2500., noite=0., seed=3, giro=.18, furo=95., h=(17, 23), rio=True):
    """Paris: blocks with courtyards, zinc roofs and chimneys in a few meshes, the river, the long park, trees, street lamps, two domes. Origin = foot of the tower, the park runs to +y, the river lies at y = -190"""
    v = vazio('cid', p); r = rg(seed); W_, D_, R_ = 78., 62., 15.; Vp = []; Fp = []; Up = []; Vz = []; Fz = []; Uz = []; Vc = []; Fc = []; T_ = []; LZ = []
    def quad(V, F, U, P, uv): n = len(V); V.extend(P); F.append((n, n + 1, n + 2, n + 3)); U.extend(uv)
    c, s = math.cos(giro), math.sin(giro); rt = lambda x, y, z=0.: (x * c - y * s, x * s + y * c, z)
    for i in range(-int(raio / W_) - 1, int(raio / W_) + 2):
        for j in range(-int(raio / D_) - 1, int(raio / D_) + 2):
            x, y = i * W_ + (j % 2) * 12, j * D_; X, Y, _ = rt(x, y); d = math.hypot(X, Y)
            if d > raio or d < furo + 25 or (abs(X) < 95 and 0 < Y < 900) or (rio and abs(Y + 190 + .08 * X) < 92): continue
            w, dd = (W_ - R_) / 2 * r.uniform(.9, 1.), (D_ - R_) / 2 * r.uniform(.9, 1.); H = r.uniform(*h); e = 13.; mh = 4.6; k = r.uniform(0, 300)
            if d > 750: blocos = [(-w, w, -dd, dd)]
            else: blocos = [(-w, w, -dd, -dd + e), (-w, w, dd - e, dd), (-w, -w + e, -dd + e, dd - e), (w - e, w, -dd + e, dd - e)]
            for a0, a1, b0, b1 in blocos:
                hh = H + r.uniform(-1.2, 1.2); C = [(a0, b0), (a1, b0), (a1, b1), (a0, b1)]; q = 2.6; I = [(a0 + q, b0 + q), (a1 - q, b0 + q), (a1 - q, b1 - q), (a0 + q, b1 - q)]
                for t in range(4): A, B = C[t], C[(t + 1) % 4]; L = math.hypot(B[0] - A[0], B[1] - A[1]); quad(Vp, Fp, Up, [rt(x + A[0], y + A[1]), rt(x + B[0], y + B[1]), rt(x + B[0], y + B[1], hh), rt(x + A[0], y + A[1], hh)], [(k, 0), (k + L, 0), (k + L, hh), (k, hh)]); A2, B2 = I[t], I[(t + 1) % 4]; quad(Vz, Fz, Uz, [rt(x + A[0], y + A[1], hh), rt(x + B[0], y + B[1], hh), rt(x + B2[0], y + B2[1], hh + mh), rt(x + A2[0], y + A2[1], hh + mh)], [(k, 0), (k + L, 0), (k + L, 5), (k, 5)])
                quad(Vz, Fz, Uz, [rt(x + a, y + b, hh + mh) for a, b in I], [(a, b) for a, b in I])
                if d < 700:
                    for _ in range(3): cx, cy = r.uniform(a0 + 3, a1 - 3), r.uniform(b0 + 3, b1 - 3); Vc.append(((2.4, 1.1, 3.2), rt(x + cx, y + cy, hh + mh + 1.)))
            if d < 900: T_ += [rt(x + a, y - dd - R_ * .32) for a in np.arange(-w, w, 11.)]
            if noite: LZ += [rt(x + a, y - dd - R_ * .5, 5.) for a in np.arange(-w, w, 15.)] + [rt(x - w - R_ * .5, y + b, 5.) for b in np.arange(-dd, dd, 15.)]
    malha('fac', Vp, Fp, fachada(noite), Up, pai=v); malha('zin', Vz, Fz, mtex('t_zin%g' % noite, 'zinco', (.10, .10), alt='zinco', fb=.4, rug=.5, esp=.35, tinta='#DCE6F4' if not noite else '#A08CC8', cor_mul=1.15 if not noite else .8), Uz, pai=v); IN.juntas('cha', Vc, mat('t_cha', '#C8704A' if not noite else '#9A4E4A', rug=.9), v)
    ch = mtex('t_rua%g' % noite, 'paralele', (.05, .05), rug=.95, esp=.05, tinta='#E8D8C8' if not noite else '#7A5A80', cor_mul=1.); malha('ch', [(-4200, -4200, -.4), (4200, -4200, -.4), (4200, 4200, -.4), (-4200, 4200, -.4)], [(0, 1, 2, 3)], ch, [(-4200, -4200), (4200, -4200), (4200, 4200), (-4200, 4200)], pai=v)
    g = _liso('t_grama%g' % noite, '#6E9A44' if not noite else '#4A5A58', '#8AB858' if not noite else '#5A6E66', .95); ar = _liso('t_areia%g' % noite, '#E8D2A8' if not noite else '#9A7A88', '#F4E4C0' if not noite else '#B08E98', .95); caixa('parq', (180, 840, .3), (0, 470, -.2), ar, pai=v, bis=0); [caixa('gr', (52, 150, .5), (s * 0, 170 + k * 172, -.1), g, pai=v, bis=0) for k in range(5) for s in (0,)]; [caixa('gr2', (26, 380, .5), (s * 66, 270 + k * 400, -.1), g, pai=v, bis=0) for s in (-1, 1) for k in range(2)]; caixa('esp', (190, 190, .3), (0, 0, -.28), ar, pai=v, bis=0)
    for s in (-1, 1): T_ += [(s * a, y + (7 if a > 50 else 0), 0) for a in (40, 50, 82) for y in np.arange(110, 880, 13.)]
    T_ = np.array(T_); o = pedras('arv', T_ + [0, 0, 2.5], r.uniform(3.2, 4.8, len(T_)), 5, 1, pal=['#5E8E3E', '#7AAA4C', '#4A7434', '#8CB858'] if not noite else ['#4A5E56', '#3E5250', '#566A5C', '#42504E'], ach=(1., 1.4), irr=(.3, .2)); o.parent = v
    if rio:
        sr = No('t_rio%g' % noite); n = sr.ru(sr.tc.outputs['Object'], (.03, .10, 1), 4, .6); cx = sr.mi(sr.fx(n, .35, .65), '#3E8CB0' if not noite else '#5A4A8E', '#7AC0D4' if not noite else '#E89A7A'); mr = sr.fim(cx, .12, .7); rv = vazio('rio', (0, -190, 0), v); rv.rotation_euler = (0, 0, -.08); malha('rio', [(-3000, -52, .1), (3000, -52, .1), (3000, 52, .1), (-3000, 52, .1)], [(0, 1, 2, 3)], mr, pai=rv); pd = _liso('t_pedra', '#D8C4A8', '#EBDCC2', .9); [caixa('ca', (6000, 3, 3), (0, s * 54, .6), pd, pai=rv, bis=0) for s in (-1, 1)]
        for bx in (0, -420, 460): caixa('pt', (24 if bx == 0 else 16, 118, 2.2), (bx, 0, 6.), pd, pai=rv, bis=.2); [caixa('pp', (24 if bx == 0 else 16, 5, 7), (bx, y, 2.4), pd, pai=rv, bis=.2) for y in (-34, -12, 12, 34)]
        for k in range(9): b = vazio('bt', (r.uniform(-700, 700), r.uniform(-30, 30), .4), rv); caixa('b', (30, 6, 2.4), (0, 0, .8), mat('t_bat%d' % (k % 3), ('#B8452E', '#2E5A7A', '#4E8E6A')[k % 3], rug=.6), pai=b, bis=.4); caixa('b2', (10, 4.5, 2.2), (-6, 0, 2.8), mat('t_batb', '#F0E4D0', rug=.7), pai=b, bis=.3)
    for x, y, k in ((330, 420, 1.5), (-520, 700, 1.1)): torno('dom', [(16, 0), (16, 22), (18, 22), (18, 25), (14, 26), (14.5, 34), (12, 44), (7, 52), (2.5, 56), (2.2, 62), (.4, 66), (.2, 78)], (x, y, 0), mat('t_dom%d' % (k > 1.2), '#E8B84A' if k > 1.2 else '#F0E6D8', rug=.4, met=.2, esp=.6), n=24, pai=v).scale = (k,) * 3; caixa('domb', (70 * k, 50 * k, 20), (x, y, 10), _liso('t_pedra', '#D8C4A8', '#EBDCC2', .9), pai=v, bis=.5)
    if noite and LZ: L2 = np.array(LZ); L2 = L2[np.hypot(L2[:, 0], L2[:, 1]) < 1100]; o = pedras('lamp', np.r_[L2, np.array([(s * 34, y, 4.) for s in (-1, 1) for y in np.arange(100, 880, 18.)])], np.full(len(L2) + 2 * len(np.arange(100, 880, 18.)), 1.25), 1, 1, mat_=mat('t_lum', '#FFCF7A', emi=2.6), irr=(0, 0), ach=(1., 1.01)); o.parent = v; o.visible_shadow = False
    return v
def ceu_t2(hora='por', giro=0, sol_=None):
    """'por' purple sunset, 'noite' blue night, 'dia' bright day"""
    if hora == 'dia': mundo('ceu4_paris', amb='#9AB8F4', forca=.72, rot=giro, chao='#D8C0A0'); sol(sol_ or plano.SOL, 4.3, '#FFE9C8')
    elif hora == 'noite': mundo('ceu4_noite', amb='#7A7CD8', forca=.62, rot=giro, chao='#6A5A7A'); sol((.35, .55, -.60), 1.5, '#A8B8FF')
    else: mundo('ceu4_por', amb='#B49AE8', forca=.72, rot=giro, chao='#D08A8A'); sol(sol_ or plano.SOL, 2.9, '#FFC08A')
NOITE = dict(por=1.5, noite=1.9, dia=0.)
def alto(hora='por', giro=0, torre=False, sol_=None):
    """everything far below the top gallery (gallery frame): Paris, and with torre=True the tower under it"""
    ceu_t2(hora, giro, sol_); cidade_t((0, 0, -ALT), noite=NOITE[hora]); torre and torre_v((0, 0, -ALT), 1., z1=270., topo_=False, fino=2)
# ---------------------------------------------------------------- outside stairs
def corrimao(P, h=1.0, passo=1, m=None, r=.022, pai=None, meio=True):
    """rail along the points P (feet): posts, hand rail, middle rail"""
    m = m or FERRO3(); [tubo('co', [(x, y, z + k) for x, y, z in P], r * (1.3 if k == h else .8), m, 10, pai) for k in ((h, h * .52) if meio else (h,))]; [tubo('cp', [p, (p[0], p[1], p[2] + h)], r, m, 8, pai) for p in P[::passo]]
def escada_f(y0=-9., y1=9.):
    """open iron flight on the outside face of the tower, climbs towards +y (heights: degrau(y))"""
    f, f3 = FERRO2(), FERRO3(); L = .92; n = int((y1 - y0) / .27); x0 = XS - L / 2; x1 = XS + L / 2; ch = tinta_f('t_grade', '#7A4030', '#A05A40', '#C88A62')
    for i in range(n): y = y0 + i * .27; z = degrau(y); vigas([((x0, y + k, z), (x1, y + k, z), .022) for k in np.linspace(-.12, .12, 6)] + [((x0 + a, y - .13, z), (x0 + a, y + .13, z), .018) for a in (.02, .24, .46, .68, .90)], ch, 'deg'); caixa('nz', (L, .035, .05), (XS, y - .135, z - .005), f3, bis=.008, eixo=0)
    for x in (x0 - .03, x1 + .03): varre('lon', [(-.03, -.16), (.03, -.16), (.03, .05), (-.03, .05)], [((x, y, degrau(y) - .02), (1, 0, 0)) for y in (y0, y1)], f)
    ys = np.arange(y0, y1 + .1, 1.08); corrimao([(x0 - .03, y, degrau(y)) for y in ys], 1.0, 1, f3)
    vigas([((XF + .2, y, degrau(y) - .25), (x0 - .03, y, degrau(y) - .14), .09) for y in ys[::2]] + [((XF + .2, y, degrau(y) - 1.1), (x0 - .03, y, degrau(y) - .16), .06) for y in ys[::2]], f, 'mao')
def beiral(z=0.):
    """underside and edge of the top gallery over the stairs"""
    caixa('ga', (17, 17, .5), (0, 0, z - .28), FERRO2(), bis=.05); caixa('gb', (17.5, 17.5, .22), (0, 0, z - .02), FERRO3(), bis=.03); P = [(-8.6, -8.6, z), (8.6, -8.6, z), (8.6, 8.6, z), (-8.6, 8.6, z)]
    for a, b in zip(P, P[1:] + P[:1]): a, b = np.array(a), np.array(b); corrimao([tuple(a + (b - a) * t) for t in np.linspace(0, 1, 15)], 1.1, 1)
# ---------------------------------------------------------------- spiral stairs
def espiral_t(a0, a1, luzes=True):
    """iron spiral from angle a0 to a1 (points on it: helice(a)): treads, centre post, hand rail"""
    f, f3 = FERRO2(), FERRO3(); ch = tinta_f('t_grade', '#7A4030', '#A05A40', '#C88A62'); z0, z1 = helice(a0)[2], helice(a1)[2]; cil('eixo', .13, z1 - z0 + 4, (0, 0, (z0 + z1) / 2 + 1), f, n=22); da = 2 * PI / NDEG; V = []; F_ = []
    k0, k1 = int(a0 / da), int(a1 / da) + 1
    for k in range(k0, k1):
        a = k * da; z = helice(a)[2]; w = da * .54; n = len(V)
        for zz in (z - .05, z):
            for r_, b in ((.12, a - w * 1.6), (1.74, a - w), (1.74, a + w), (.12, a + w * 1.6)): V.append((r_ * math.cos(b), r_ * math.sin(b), zz))
        F_ += [(n, n + 3, n + 2, n + 1), (n + 4, n + 5, n + 6, n + 7)] + [(n + i, n + (i + 1) % 4, n + 4 + (i + 1) % 4, n + 4 + i) for i in range(4)]
    malha('degs', V, F_, ch); A = np.linspace(a0, a1, int((a1 - a0) / .12)); fora = lambda h, r_: [(r_ * math.cos(a), r_ * math.sin(a), helice(a)[2] + h) for a in A]; tubo('cor', fora(1.0, 1.74), .030, f3, 10); tubo('cor2', fora(.52, 1.74), .016, f3, 8); tubo('cor3', fora(-.03, 1.75), .040, f, 8)
    for k in range(k0, k1): a = k * da; x, y, z = 1.74 * math.cos(a), 1.74 * math.sin(a), helice(a)[2]; tubo('ba', [(x, y, z), (x, y, z + 1.0)], .014, f3, 6)
    if luzes:
        for k in np.arange(math.ceil(a0 / 2.6), a1 / 2.6): a = k * 2.6; x, y, z = .20 * math.cos(a), .20 * math.sin(a), helice(a)[2] + 2.15; esfera('lam', .075, (x, y, z), LAMP(5.), None, 14); luz((x * 2.4, y * 2.4, z), 16, '#FFCF8A', .15)
def poco(z0, z1, meia_=4.4, passo=5.2):
    """lattice shaft of the tower round the spiral"""
    L_ = []; h = meia_; C = [(-h, -h), (h, -h), (h, h), (-h, h)]; Z = np.arange(z0, z1 + passo, passo)
    for a, b in zip(Z[:-1], Z[1:]):
        for j in range(4): j2 = (j + 1) % 4; A, B = C[j], C[j2]; L_.append(((*A, a), (*A, b), .42)); painel(L_, (*A, a), (*A, b), (*B, a), (*B, b), 1, .20, .30); M = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2); L_.append(((*M, a), (*M, b), .16))
    vigas(L_, FERRO(), 'poco')
# ---------------------------------------------------------------- the top gallery with the cabin
def chapas(x0, x1, y0, y1, z=0., t=.95):
    """riveted steel floor plates"""
    m, m2 = PLACA_F(), FERRO3(); nx, ny = max(1, round((x1 - x0) / t)), max(1, round((y1 - y0) / t)); dx, dy = (x1 - x0) / nx, (y1 - y0) / ny; caixa('base', (x1 - x0, y1 - y0, .1), ((x0 + x1) / 2, (y0 + y1) / 2, z - .09), PRE(), bis=0); [caixa('ch', (dx - .02, dy - .02, .06), (x0 + (i + .5) * dx, y0 + (j + .5) * dy, z - .03), m, bis=.012) for i in range(nx) for j in range(ny)]
    P = [(x0 + (i + .5) * dx + a * (dx / 2 - .08), y0 + (j + .5) * dy + b * (dy / 2 - .08), z - .003) for i in range(nx) for j in range(ny) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) != (0, 0)]; rebites(P, m2, (0, 0, 1))
def rebites(P, m, n=(0, 0, 1), r=.018):
    """dome rivets at many points, one mesh"""
    V0, F0 = ico(1); V0 = V0 * r; P = np.array(P, float); malha('reb', (V0[None] + P[:, None]).reshape(-1, 3), (F0[None] + np.arange(len(P))[:, None, None] * len(V0)).reshape(-1, 3), m, liso=True)
def porta_v(q0, q1, abre=None, aba=None, pai=None):
    """the little red door: hinge on the left, opens inwards with abre(q) in radians; aba(q) 0..1 opens the hatch"""
    v = vazio('pv', (-PW / 2, 0, 0), pai); a, b, l = PORTA_V(), PORTA_V2(), LATE(); X = PW / 2; fz, fw, fh = FEN[2], .46, .23
    for (x0, x1, z0, z1) in ((.01, PW - .01, .02, fz - fh / 2), (.01, PW - .01, fz + fh / 2, PH), (.01, X - fw / 2, fz - fh / 2, fz + fh / 2), (X + fw / 2, PW - .01, fz - fh / 2, fz + fh / 2)): caixa('pf', (x1 - x0, .07, z1 - z0), ((x0 + x1) / 2, .0, (z0 + z1) / 2), a, pai=v, bis=.004, eixo=2)
    for s in (-1, 1): almof('pa', (.32, .03, .62), (X + s * .20, -.04, .52), b, .014, pai=v); almof('pa2', (.28, .02, .56), (X + s * .20, -.055, .52), a, .010, pai=v)
    [caixa('m', d, (X + x, -.045, fz + z), l, pai=v, bis=.006) for d, x, z in (((fw + .09, .035, .045), 0, fh / 2 + .02), ((fw + .09, .035, .045), 0, -fh / 2 - .02), ((.045, .035, fh + .08), -fw / 2 - .02, 0), ((.045, .035, fh + .08), fw / 2 + .02, 0))]
    h = vazio('aba', (X, .045, fz + fh / 2), v); caixa('ab', (fw + .02, .025, fh + .02), (0, .0, -fh / 2), b, pai=h, bis=.006); aba and tomba(h, lambda q: ((X, .045, fz + fh / 2), (1.75 * aba(q), 0, 0)), q0, q1)
    X2 = FECH[0] + PW / 2; almof('fe', (.11, .03, .24), (X2, -.045, FECH[2]), l, .02, pai=v); cil('fur', .021, .02, (X2, -.062, FECH[2] - .025), PRE(), (PI / 2, 0, 0), 18, pai=v); caixa('fur2', (.018, .02, .06), (X2, -.062, FECH[2] - .06), PRE(), pai=v, bis=0); cil('mc', .02, .07, (X2, -.09, FECH[2] + .07), l, (PI / 2, 0, 0), 16, pai=v); esfera('mac', .042, (X2, -.13, FECH[2] + .07), l, v, 20)
    [cil('do', .024, .16, (.0, -.045, z), l, n=16, pai=v, bis=.005) for z in (.30, 1.55)]; caixa('chp', (PW - .08, .02, .13), (X, -.045, .11), l, pai=v, bis=.006); almof('pl', (.52, .025, .15), (X, -.045, 1.68), l, .012, pai=v)
    if abre: tomba(v, lambda q: ((-PW / 2, 0, 0), (0, 0, abre(q))), q0, q1)
    return v
def grade_el(q0, q1, abre=None):
    """brass elevator gate with a dial and a lit sign, in the same wall"""
    v = vazio('gel', (XEL, 0, 0)); l, n = LATE(), NOG2(); W = 1.36; H = 2.12; caixa('fun', (W + .1, .05, H), (0, .75, H / 2), CRE(), pai=v, bis=0); [caixa('fl', (.05, .8, H), (s * (W / 2 + .02), .38, H / 2), NOG(), pai=v, bis=0) for s in (-1, 1)]; [caixa('bat', (.12, .14, H + .1), (s * (W / 2 + .06), -.03, H / 2 + .05), l, pai=v, bis=.02) for s in (-1, 1)]; caixa('ver', (W + .30, .15, .14), (0, -.03, H + .09), l, pai=v, bis=.02); caixa('chao', (W, .8, .04), (0, .38, .0), XAD(.62), pai=v, bis=0); o = luz((0, .30, 1.9), 26, '#FFE0A8', .3); o.parent = v
    torno('dial', [(.001, 0), (.27, 0), (.30, .02), (.30, .05), (.001, .05)], (0, -.09, H + .16), BRA(), (PI / 2, 0, 0), 40, pai=v); caixa('tapa', (1.12, .16, .30), (0, -.08, H + .0), l, pai=v, bis=.02); caixa('tapa2', (1.04, .02, .22), (0, -.165, H + .0), PRE(), pai=v, bis=.006); p = vazio('pont', (0, -.155, H + .17), v); caixa('po', (.03, .02, .24), (0, 0, .11), VERE(), pai=p, bis=.005); chaves(p, 'rotation_euler', [(q, (0, .9 * math.sin(q * .02), 0)) for q in (q0, q1)])
    for s in (-1, 1):
        g = vazio('fo', (s * W / 4, .02, 0), v); caixa('gm', (W / 2 - .01, .04, .06), (0, 0, .05), l, pai=g, bis=.01); caixa('gm', (W / 2 - .01, .04, .06), (0, 0, H - .05), l, pai=g, bis=.01); caixa('gm', (W / 2 - .01, .04, .05), (0, 0, 1.0), l, pai=g, bis=.01); [caixa('gv', (.04, .04, H), (k * (W / 4 - .02), 0, H / 2), l, pai=g, bis=.01) for k in (-1, 1)]; L_ = []; [painel(L_, (-W / 4 + .02, 0, a), (-W / 4 + .02, 0, b), (W / 4 - .02, 0, a), (W / 4 - .02, 0, b), 4, .014, .012) for a, b in ((.08, .98), (1.03, H - .08))]; vigas(L_, l, 'gx', pai=g)
        if abre: chaves(g, 'location', [(q, (s * (W / 4 + .24 * abre(q)), .02, 0)) for q in range(q0 - 1, q1 + 2)]); chaves(g, 'scale', [(q, (1 - .72 * abre(q), 1, 1)) for q in range(q0 - 1, q1 + 2)])
    return v
def topo_t(q0, q1, hora='por', giro=0, abre=None, aba=None, dentro='claro', elev=False, corr=True, cid=True, luzes=1., tapete=True):
    """the gallery: riveted floor, green iron cabin with the little red door, round window, lamp, view over Paris on the right"""
    if cid: alto(hora, giro)
    else: ceu_t2(hora, giro)
    chapas(-6.4, 5.4, -4.6, 0.); chapas(XC, 5.4, 0., 6.4); g, g2, f3, l = VERC(), VERC2(), FERRO3(), LATE(); x0 = -6.4; zs = HC
    def parede_f(a, b, z0, z1): caixa('pw', (b - a, .10, z1 - z0), ((a + b) / 2, .06, (z0 + z1) / 2), g, bis=0, eixo=2)
    PX = -PW / 2 - .10, PW / 2 + .10; vao = (XEL - .74, XEL + .74) if elev else None; jr = .235
    fr = [(PX[1], XC)] + ([(vao[1], PX[0]), (x0, vao[0])] if elev else [(x0, PX[0])]); [parede_f(a, b, 0, zs) for a, b in fr]; parede_f(PX[0], PX[1], PH + .12, zs); elev and parede_f(*vao, 2.35, zs)
    caixa('pe', (XC - x0, .34, .09), ((XC + x0) / 2, .14, -.055), PLACA_F(), bis=0); caixa('pel', (.34, 6.4, .09), (XC - .12, 3.2, -.055), PLACA_F(), bis=0)
    caixa('lat', (.10, 6.4, zs), (XC - .05, 3.2, zs / 2), g, bis=0); caixa('cob', (XC - x0 + .7, 6.9, .16), ((XC + x0) / 2 + .1, 3.0, zs + .06), f3, bis=.03); caixa('cob2', (XC - x0 + .5, 6.7, .20), ((XC + x0) / 2 + .1, 3.05, zs + .22), FERRO2(), bis=.03)
    R_ = []
    for a, b in fr:
        n = max(1, round((b - a) / .95))
        for i in range(n + 1): x = a + (b - a) * i / n; caixa('mt', (.07, .05, zs), (min(max(x, a + .035), b - .035), -.01, zs / 2), g2, bis=.01, eixo=2); R_ += [(min(max(x, a + .035), b - .035), -.036, z) for z in np.arange(.12, zs, .22)]
        for z in (.10, 1.0, zs - .12): caixa('mh', (b - a, .045, .09), ((a + b) / 2, -.005, z), g2, bis=.01, eixo=0)
    rebites(R_, f3, r=.016); [caixa('qt', (.055, .055, zs), (XC + .01, -.0, zs / 2), f3, bis=.012)]
    [caixa('ob', (.10, .15, PH + .12), (s * (PW / 2 + .05), -.02, (PH + .12) / 2), f3, bis=.015, eixo=2) for s in (-1, 1)]; caixa('ov', (PW + .30, .17, .12), (0, -.03, PH + .07), f3, bis=.02, eixo=0); caixa('sol', (PW + .16, .30, .05), (0, -.05, .02), l, bis=.012)
    porta_v(q0, q1, abre, aba); torno('jan', [(jr - .02, -.03), (jr + .07, -.03), (jr + .07, .05), (jr - .02, .05), (jr - .02, -.03)], (JAN[0], -.0, JAN[2]), l, (PI / 2, 0, 0), 40); cil('vid', jr, .02, (JAN[0], -.008, JAN[2]), mat('t_vidro' + hora, '#FFD27A', emi=1.35 if hora != 'dia' else .55, rug=.15, esp=.7), (PI / 2, 0, 0), 40); [caixa('jc', d, (JAN[0], -.022, JAN[2]), l, bis=0) for d in ((2 * jr, .02, .022), (.022, .02, 2 * jr))]
    # lamp over the door
    tubo('br', [(0, .0, 2.36), (0, -.20, 2.48), (0, -.34, 2.42)], .018, l, 10); cil('cp', .15, .12, (0, -.34, 2.36), VERC2(), n=30, r2=.05, tampa=False); esfera('lp', .062, (0, -.34, 2.30), LAMP(6.), None, 18); luz((0, -.52, 2.18), 34 * luzes, '#FFC880', .2)
    if tapete: almof('tap', (.92, .50, .03), (0, -.52, .015), mat('t_tapete', '#B8864A', rug=1.), .008)
    if dentro == 'claro': caixa('cl', (PW + .3, .02, PH + .1), (0, .26, PH / 2), mat('t_claro', '#FFCF80', emi=1.3), bis=0)
    if elev: grade_el(q0, q1, elev if callable(elev) else None)
    if corr: P = [(XC + .15, 6.2, 0.), (5.2, 6.2, 0.)]; corrimao([(x, 6.2, 0) for x in np.linspace(XC + .2, 5.2, 6)], 1.1); corrimao([(5.2, y, 0) for y in np.linspace(-4.4, 6.2, 13)], 1.1); [tubo('gd', [(5.2, y, 0), (5.2, y, 1.1)], .012, f3, 6) for y in np.arange(-4.4, 6.2, .18)]; [tubo('gd', [(x, 6.2, 0), (x, 6.2, 1.1)], .012, f3, 6) for x in np.arange(XC + .2, 5.2, .18)]
    # clutter: barrel, rope, pipe, weather vane pole
    tubo('cano', [(XC + .06, .5, 0), (XC + .06, .5, zs - .1)], .045, l, 12); JO.rolo_corda((XC + .62, .75, 0), .24); luz((1.0, -3.4, 2.4), 60 * luzes, '#FFE2C8' if hora != 'noite' else '#C8D0FF', .8)
# ---------------------------------------------------------------- things of the lab
VID = lambda: mat('t_cristal', '#BFE8F4', rug=.05, esp=1., emi=.18)
COBRE = lambda: mat('t_cobre', '#E0824A', rug=.3, met=.5, esp=.8)
def mostrador(p, r=.18, a=.6, rot=0., pai=None, q0=None, q1=None):
    """brass gauge on a wall (front = -y); with q0, q1 the needle trembles"""
    v = vazio('mos', p, pai); v.rotation_euler = (0, 0, rot); torno('mr', [(r * .86, 0), (r, 0), (r, .06), (r * .86, .06)], (0, 0, 0), LATE(), (PI / 2, 0, 0), 36, pai=v); cil('mf', r * .9, .02, (0, -.02, 0), BRA(), (PI / 2, 0, 0), 32, pai=v); L_ = [((math.sin(t) * r * .62, -.036, math.cos(t) * r * .62), (math.sin(t) * r * .78, -.036, math.cos(t) * r * .78), r * .05) for t in np.linspace(-2.1, 2.1, 9)]; vigas(L_, PRE(), 'mt', pai=v); n = vazio('ag', (0, -.045, 0), v); caixa('agu', (r * .07, .01, r * .74), (0, 0, r * .27), VERE(), pai=n, bis=0); cil('ac', r * .09, .02, (0, 0, 0), LATE(), (PI / 2, 0, 0), 14, pai=n); n.rotation_euler = (0, a, 0)
    if q0 is not None: chaves(n, 'rotation_euler', [(q, (0, a + .5 * math.sin(q * .13 + p[0] * 9) + .12 * math.sin(q * .9 + p[2] * 7), 0)) for q in range(q0 - 1, q1 + 2)])
    return v
def anemometro(p, s=1., q0=0, q1=1, vel=.22, pai=None):
    """wind meter: four turning cups"""
    v = vazio('ane', p, pai); v.scale = (s,) * 3; l = LATE(); torno('ab', [(.16, 0), (.16, .03), (.04, .07), (.025, .12), (.025, .74)], (0, 0, 0), l, n=26, pai=v); g = vazio('gi', (0, 0, .76), v); esfera('ac', .04, (0, 0, .02), l, g, 16)
    for k in range(4): a = k * PI / 2; tubo('br', [(0, 0, 0), (.34 * math.cos(a), .34 * math.sin(a), 0)], .010, l, 8, g); torno('co', [(.001, .085), (.05, .072), (.080, .03), (.085, 0), (.078, 0), (.045, .062), (.001, .075)], (.36 * math.cos(a), .36 * math.sin(a), 0), VERE(), (PI / 2, 0, a), 22, pai=g)
    chaves(g, 'rotation_euler', [(q, (0, 0, vel * (q - q0))) for q in (q0 - 2, q1 + 2)]); return v
def bobina(p, h=1.15, pai=None):
    """copper coil with a brass ball on top (sparks are drawn in 2D)"""
    v = vazio('bob', p, pai); cil('bb', .24, .10, (0, 0, .05), NOG(), n=30, pai=v, bis=.015); cil('bn', .135, h * .72, (0, 0, .10 + h * .36), mat('t_creme', '#F4E2BE', rug=.6), n=28, pai=v); molinha((0, 0, .12), (0, 0, .10 + h * .70), .150, 26, .010, COBRE(), v); cil('bt', .19, .05, (0, 0, .12 + h * .72), NOG(), n=28, pai=v, bis=.01); cil('bh', .02, h * .2, (0, 0, .12 + h * .82), LATE(), n=12, pai=v); esfera('bo', .095, (0, 0, .14 + h * .95), LATE(), v, 24); return v
def luneta(p, rot=0., inc=.35, pai=None):
    """brass telescope on a tripod"""
    v = vazio('lun', p, pai); v.rotation_euler = (0, 0, rot); [tubo('pe', [(0, 0, 1.12), (.42 * math.cos(a), .42 * math.sin(a), 0)], .022, NOG(), 10, v) for a in (.5, 2.6, 4.7)]; t = vazio('tu', (0, 0, 1.18), v); t.rotation_euler = (0, -inc, 0); torno('tub', [(.001, -.62), (.045, -.62), (.045, -.40), (.060, -.40), (.060, .15), (.085, .17), (.085, .72), (.105, .74), (.105, .80), (.08, .80), (.075, .78), (.001, .78)], (0, 0, 0), LATE(), (0, PI / 2, 0), 28, pai=t); [torno('an', [(r, -.02), (r + .014, -.02), (r + .014, .02), (r, .02)], (x, 0, 0), VERE(), (0, PI / 2, 0), 28, pai=t) for x, r in ((-.1, .060), (.4, .085))]; return v
def mesa_l(p, w, d=.75, h=.82, pai=None):
    v = vazio('mesa', p, pai); caixa('mt', (w, d, .07), (0, 0, h), NOG(), pai=v, bis=.015, eixo=0); caixa('ma', (w - .12, d - .12, .12), (0, 0, h - .09), NOG2(), pai=v, bis=.01, eixo=0); [caixa('mp', (.08, .08, h - .05), (a * (w / 2 - .10), b * (d / 2 - .10), (h - .05) / 2), NOG2(), pai=v, bis=.012, eixo=2) for a in (-1, 1) for b in (-1, 1)]; return v
def planta_az(p, w, h, rot=0., pai=None):
    """blueprint of the tower"""
    v = vazio('pla', p, pai); v.rotation_euler = (0, 0, rot); caixa('pp', (w, .015, h), (0, 0, 0), mat('t_azul', '#2E62B8', rug=.9), pai=v, bis=0); caixa('pm', (w + .08, .012, h + .08), (0, .012, 0), BRA(), pai=v, bis=0); L_ = []; f = lambda z: meia(z) / 62.5 * w * .36; Z = np.linspace(0, 276, 12)
    for a, b in zip(Z[:-1], Z[1:]):
        k = lambda z: -h * .42 + h * .80 * z / 276; [L_.append(((s * f(a), -.012, k(a)), (s * f(b), -.012, k(b)), .012)) for s in (-1, 1)]; L_ += [((-f(a), -.012, k(a)), (f(b), -.012, k(b)), .006), ((f(a), -.012, k(a)), (-f(b), -.012, k(b)), .006), ((-f(b), -.012, k(b)), (f(b), -.012, k(b)), .008)]
    vigas(L_, mat('t_giz', '#E8F4FF', emi=.4), 'pl', pai=v); return v
def formas(p, q0=0, q1=1, pai=None):
    """test shapes hanging on strings: ball, cone, disc, cube"""
    for i, (dx, c) in enumerate(((0, '#F2B42A'), (.42, '#E8604A'), (.84, '#3E9AC4'), (1.26, '#6AB05A'))):
        v = vazio('fo', (p[0] + dx, p[1], p[2]), pai); L = .62 + .16 * (i % 2); m = mat('t_fm' + c, c, rug=.45, esp=.5); tubo('fi', [(0, 0, 0), (0, 0, -L)], .006, PRE(), 6, v)
        if i == 0: esfera('f', .12, (0, 0, -L - .11), m, v, 24)
        elif i == 1: cil('f', .14, .26, (0, 0, -L - .13), m, n=28, r2=.004, pai=v)
        elif i == 2: cil('f', .17, .03, (0, 0, -L - .02), m, n=30, pai=v)
        else: caixa('f', (.20, .20, .20), (0, 0, -L - .10), m, pai=v, bis=.02)
        chaves(v, 'rotation_euler', [(q, (.05 * math.sin(q * .11 + i), .09 * math.sin(q * .13 + i * 1.7), 0)) for q in range(q0 - 1, q1 + 2, 2)])
def lab_t(q0, q1, frente=True, luzes=1.):
    """the lab behind the red door: x -4.6 .. 1.26, y .12 .. 5.0. frente = inner side of the door wall"""
    x0, x1, y1, h = LX0, XC - .10, 5.0, 2.72; pl = _liso('t_lamb', '#8A5232', '#A2663E', .55); pa = mtex_('t_papel', 'damasco_cl', (.9, .9), rug=.9, tinta='#8AD0C0', cor_mul=1.0); xm = (x0 + x1) / 2; W = x1 - x0; caixa('ch', (W, y1, .06), (xm, y1 / 2, -.03), mtex_('t_parq', 'parquet', (.5, .5), rug=.4, esp=.4, tinta='#FFD8B0', cor_mul=1.15), bis=0, eixo=0); caixa('te', (W, y1, .06), (xm, y1 / 2, h + .03), _liso('t_teto', '#E8D8C0', '#F4E8D4', .9), bis=0); [caixa('vg', (W, .12, .14), (xm, y, h - .07), pl, bis=.015, eixo=0) for y in (1.2, 2.7, 4.2)]
    caixa('pf', (W, .06, h), (xm, y1, h / 2), pa, bis=0, eixo=0); caixa('lf', (W, .05, .95), (xm, y1 - .04, .47), pl, bis=0, eixo=0); caixa('ff', (W, .07, .06), (xm, y1 - .05, .97), LATE(), bis=.01, eixo=0)
    for x, s in ((x0, 1), (x1, -1)): caixa('pl', (.05, y1, h), (x, y1 / 2, h / 2), pa, bis=0, eixo=1); caixa('ll', (.05, y1, .95), (x + s * .04, y1 / 2, .47), pl, bis=0, eixo=1); caixa('lfr', (.07, y1, .06), (x + s * .05, y1 / 2, .97), LATE(), bis=.01, eixo=1)
    if frente:
        for a, b, c, d in ((x0, -PW / 2 - .02, 0, h), (PW / 2 + .02, x1, 0, h), (-PW / 2 - .02, PW / 2 + .02, PH + .04, h)): caixa('fr', (b - a, .04, d - c), ((a + b) / 2, .135, (c + d) / 2), pa, bis=0, eixo=0); c == 0 and caixa('frl', (b - a, .04, .95), ((a + b) / 2, .165, .47), pl, bis=0, eixo=0)
        [caixa('fo', (.10, .05, PH + .1), (s * (PW / 2 + .06), .18, (PH + .1) / 2), pl, bis=.012, eixo=2) for s in (-1, 1)]; caixa('fov', (PW + .30, .06, .11), (0, .18, PH + .08), pl, bis=.012, eixo=0)
    mesa_l((-2.6, 4.45, 0), 3.4, .85); torre_v((-2.55, 4.42, .86), .0052, topo_=True, pes=True, nome='maq'); bobina((-3.75, 4.40, .86), .95); anemometro((-1.35, 4.35, .86), .85, q0, q1, .30); [cil('fr', r_, a, (x, 4.5, .86 + a / 2), mat('t_fr' + c, c, rug=.1, esp=.9, emi=.25), n=20, bis=.01) for x, r_, a, c in ((-3.25, .06, .22, '#E8536A'), (-3.08, .05, .16, '#5AD0A0'), (-1.85, .055, .24, '#FFC04A'), (-1.02, .05, .18, '#7AB8F0'))]
    [mostrador((x, y1 - .06, z), r_, a, 0, None, q0, q1) for x, z, r_, a in ((-3.95, 1.75, .26, .7), (-3.45, 2.15, .17, -.4), (-1.55, 2.05, .24, .3), (-1.0, 1.70, .19, -.8))]; planta_az((.35, y1 - .05, 1.72), 1.15, 1.35); luneta((.82, 1.75, 0), 2.0, .42); formas((-2.6, 2.2, h), q0, q1)
    # near the door: barometer tube, cable reel, papers, tall coil
    bobina((-1.55, .85, 0), 1.75); anemometro((.98, .62, .80), .8, q0, q1, .34); caixa('ca', (.44, .44, .80), (1.0, .62, .40), NOG2(), bis=.015); cil('bar', .035, 1.9, (-1.0, .22, 1.35), VID(), n=16); cil('bar2', .022, 1.1, (-1.0, .22, .95), mat('t_merc', '#E8384A', rug=.2, emi=.3), n=12); caixa('barp', (.16, .02, 2.0), (-1.0, .185, 1.35), BRA(), bis=.008)
    [mostrador((x, .19, z), r_, a, PI, None, q0, q1) for x, z, r_, a in ((.82, 2.05, .20, .5), (-1.6, 2.1, .24, -.5), (-2.2, 1.7, .18, .9))]; r = rg(4); [caixa('pap', (.21, .29, .004), (r.uniform(-2.2, .7), r.uniform(1.2, 3.6), .004 + i * .001), BRA(), (0, 0, r.uniform(0, 3)), bis=0) for i in range(9)]
    [(tubo('fl', [(x, y, h), (x, y, 2.28)], .010, PRE(), 6), esfera('lb', .07, (x, y, 2.20), LAMP(5.), None, 16), luz((x, y - .1, 2.05), 42 * luzes, '#FFDDB0', .2)) for x, y in ((-2.6, 3.4), (-.2, 2.3))]; luz((-.9, 1.3, 1.9), 26 * luzes, '#FFE4C4', .5)
# ---------------------------------------------------------------- the room seen through the keyhole
def piano_c(p, rot=0.):
    """grand piano with open lid. Keys look to -y"""
    v = vazio('pia', p); v.rotation_euler = (0, 0, rot); pr = mat('t_laca', '#1E1A26', rug=.12, esp=1.); C = [(-.74, 0), (.74, 0), (.74, .55), (.66, .95), (.42, 1.25), (.10, 1.62), (-.30, 1.78), (-.62, 1.70), (-.74, 1.45)]; n = len(C)
    def placa_(z0, z1, k=1., m=pr, pai=v): V = [(x * k, .85 + (y - .85) * k, z) for z in (z0, z1) for x, y in C]; o = malha('pt', V, [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, pai=pai); bisel(o, .012); return o
    placa_(.62, .94); placa_(.90, .945, .93, mat('t_harpa', '#E8AE4A', rug=.35, met=.4)); t = vazio('ta', (-.74, 0, .96), v); t.rotation_euler = (0, -.85, 0); w = vazio('ta2', (.74, 0, 0), t); placa_(0, .035, 1., pr, w); tubo('va', [(.60, .7, .94), (.18, .7, 1.62)], .014, LATE(), 8, v); caixa('tec', (1.40, .22, .05), (0, -.08, .70), BRA(), pai=v, bis=.008); caixa('tef', (1.52, .28, .10), (0, -.08, .62), pr, pai=v, bis=.012); [caixa('teb', (.06, .30, .18), (s * .75, -.08, .68), pr, pai=v, bis=.02) for s in (-1, 1)]; IN.juntas('tp', [((.022, .12, .03), (-.64 + i * .048, -.04, .735)) for i in range(27) if i % 7 not in (2, 6)], PRE(), v); caixa('est', (.72, .03, .30), (0, .22, 1.10), pr, (.25, 0, 0), .01, v); [caixa('par', (.24, .01, .28), (x, .19, 1.12), BRA(), (.25, 0, 0), 0, v) for x in (-.14, .14)]
    [torno('pe', [(.07, 0), (.045, .06), (.06, .30), (.085, .62)], (x, y, 0), pr, n=18, pai=v) for x, y in ((-.62, .10), (.62, .10), (-.25, 1.5))]; [cil('ped', .02, .10, (x, -.02, .12), LATE(), (PI / 2, 0, 0), 10, pai=v) for x in (-.08, 0, .08)]; caixa('lir', (.10, .04, .60), (0, .02, .34), pr, pai=v, bis=.015); almof('bc', (.62, .34, .10), (0, -.68, .48), mat('t_velv', '#C8324A', rug=.95), .04, pai=v); [tubo('bp', [(a * .26, -.68 + b * .13, .45), (a * .28, -.68 + b * .14, 0)], .018, pr, 8, v) for a in (-1, 1) for b in (-1, 1)]; return v
def sofa_t(p, cor='#D8507A', rot=0.):
    """small curved couch with wood frame"""
    v = vazio('sofa', p); v.rotation_euler = (0, 0, rot); m = mat('t_vel' + cor, cor, rug=.95); n = NOG2(); almof('as', (1.55, .66, .22), (0, 0, .42), m, .08, pai=v); almof('en', (1.50, .18, .55), (0, .30, .78), m, .08, pai=v); almof('to', (1.62, .10, .08), (0, .34, 1.07), n, .03, pai=v); [almof('br', (.16, .66, .22), (s * .80, 0, .62), m, .07, pai=v) for s in (-1, 1)]; caixa('ba', (1.66, .64, .08), (0, 0, .29), n, pai=v, bis=.02, eixo=0); [torno('pe', [(.03, 0), (.045, .06), (.03, .18), (.05, .26)], (a * .74, b * .25, 0), n, n=14, pai=v) for a in (-1, 1) for b in (-1, 1)]; [almof('al', (.34, .14, .32), (s * .5, .12, .66), mat('t_alm%d' % s, ('#FFC83E', '#4AA8B8')[s > 0], rug=.95), .06, (.25, 0, s * .15), pai=v) for s in (-1, 1)]; [cil('bt', .016, .02, (x, .205, .82), LATE(), (PI / 2, 0, 0), 10, pai=v) for x in np.linspace(-.6, .6, 6)]; return v
def cozinha_t(p):
    """little kitchen: enamel stove with a pot, sink, copper pans, shelf"""
    v = vazio('coz', p); a = mat('t_esm', '#3E9AB8', rug=.3, esp=.7); l = LATE(); b = BRA(); almof('fo', (.86, .60, .84), (0, 0, .46), a, .03, pai=v); caixa('ft', (.92, .66, .05), (0, 0, .90), PRE(), pai=v, bis=.01); almof('pf', (.52, .04, .36), (.08, -.31, .46), mat('t_esm2', '#2C7890', rug=.3, esp=.7), .015, pai=v); tubo('px', [(-.12, -.36, .60), (.28, -.36, .60)], .016, l, 8, v); [cil('bo', .035, .04, (x, -.32, .78), l, (PI / 2, 0, 0), 16, pai=v) for x in (-.3, -.1, .1, .3)]; cil('ch', .09, 2.0, (.28, .16, 1.92), PRE(), n=18, pai=v); cil('pn', .19, .22, (-.18, -.05, 1.04), COBRE(), n=30, pai=v, bis=.012); torno('pn2', [(.001, .06), (.03, .055), (.03, .03), (.16, .02), (.20, 0)], (-.18, -.05, 1.15), COBRE(), n=30, pai=v); tubo('pc', [(-.38, -.05, 1.08), (-.62, -.08, 1.10)], .018, PRE(), 8, v)
    caixa('pi', (.95, .56, .82), (1.0, 0, .41), _liso('t_lamb', '#8A5232', '#A2663E', .55), pai=v, bis=.012); caixa('pit', (1.02, .62, .06), (1.0, 0, .86), b, pai=v, bis=.012); torno('cu', [(.001, .0), (.17, .0), (.20, .05), (.17, .045), (.001, .02)], (1.05, -.02, .885), INOX(), n=28, pai=v); tubo('to', [(1.05, .22, .88), (1.05, .22, 1.18), (1.05, .10, 1.22), (1.05, .04, 1.16)], .018, l, 10, v)
    caixa('pr', (1.9, .22, .04), (.52, .20, 1.72), NOG(), pai=v, bis=.008, eixo=0) if 0 else caixa('pr', (1.2, .22, .04), (.98, .20, 1.72), NOG(), pai=v, bis=.008, eixo=0); [cil('fr', .055, .18, (.55 + i * .17, .18, 1.83), mat('t_pt%d' % (i % 4), ('#F2E6D0', '#E8604A', '#5AB08A', '#F2B84A')[i % 4], rug=.4, esp=.5), n=18, pai=v, bis=.012) for i in range(6)]; [(tubo('gc', [(.55 + i * .28, .10, 1.70), (.55 + i * .28, .10, 1.62)], .006, l, 6, v), cil('fg', .11 - i * .012, .035, (.55 + i * .28, .10, 1.50 + i * .012), COBRE(), (PI / 2, 0, 0), 26, pai=v)) for i in range(4)]; return v
def sala_t(q0, q1):
    """what the keyhole shows, from left to right: couch (x -2.6), piano (0), kitchen (2.6 .. 3.9), an empty corner where a bed should be (5.9). Lens near y = 0, back wall y = 4.6"""
    ceu_t2('por', 0); x0, x1, y1, h = -4.6, 7.6, 4.6, 3.0; xm = (x0 + x1) / 2; W = x1 - x0; b = BRA(); caixa('ch', (W, 9, .06), (xm, 1., -.03), mtex_('t_parq', 'parquet', (.5, .5), rug=.4, esp=.4, tinta='#FFD8B0', cor_mul=1.15), bis=0, eixo=0); caixa('pf', (W, .1, h), (xm, y1 + .05, h / 2), mtex_('t_papel2', 'damasco_cl', (.75, .75), rug=.9, tinta='#FFC89A', cor_mul=1.08), bis=0, eixo=0); caixa('lm', (W, .06, .92), (xm, y1 - .03, .46), b, bis=0, eixo=0); caixa('lf', (W, .10, .07), (xm, y1 - .05, .95), b, bis=.02, eixo=0); [almof('la', (.74, .03, .54), (x, y1 - .065, .48), b, .012) for x in np.arange(x0 + .5, x1, .92)]; caixa('sn', (W, .22, .14), (xm, y1 - .11, h - .07), b, bis=.04, eixo=0); caixa('tt', (W, 9, .1), (xm, 1., h + .05), _liso('t_teto', '#E8D8C0', '#F4E8D4', .9), bis=0); [caixa('ps', (.1, 9, h), (x, 1., h / 2), mtex_('t_papel2', 'damasco_cl', (.75, .75), rug=.9, tinta='#FFC89A', cor_mul=1.08), bis=0, eixo=1) for x in (x0, x1)]
    sofa_t((-2.6, 3.6, 0)); almof('tp', (2.3, 1.5, .03), (-2.6, 2.6, .01), mat('t_tap1', '#3E7CA8', rug=1.), .01); import elevador3d as EV; ab = vazio('abv'); EV._abajur((-3.85, 3.9, 0), ab, 1.45, '#FFD08A', 20); EV._quadro((-2.6, y1 - .06, 1.95), 1.0, .72, '#E8A04A', '#C84A3A', ab)
    piano_c((0, 2.55, 0), 0.); EV._quadro((-.95, y1 - .06, 1.95), .55, .72, '#3E7CC4', '#FFE0A0', ab); [(torno('jr', [(.33, -.03), (.42, -.03), (.42, .05), (.33, .05), (.33, -.03)], (x, y1 - .04, 1.85), LATE(), (PI / 2, 0, 0), 40), cil('jv', .34, .03, (x, y1 - .02, 1.85), mat('t_jv', '#8A62C8', emi=.8, cor_emi='#E88AA8', rug=.2), (PI / 2, 0, 0), 40)) for x in (.95,)]
    cozinha_t((2.35, 3.95, 0)); cil('mr', .42, .05, (3.05, 2.35, .74), NOG(), n=34, bis=.012); cil('mrp', .05, .72, (3.05, 2.35, .37), NOG2(), n=14); torno('sop', [(.001, 0), (.09, 0), (.17, .07), (.16, .07), (.001, .02)], (3.05, 2.35, .765), BRA(), n=28)
    # the empty corner: clean floor, a night table with a candle, slippers
    caixa('cr', (.44, .40, .56), (4.42, 4.15, .28), NOG(), bis=.02); cil('ve', .03, .16, (4.42, 4.1, .64), BRA(), n=12); esfera('ch2', (.02, .02, .045), (4.42, 4.1, .76), mat('t_fogo', '#FFC04A', emi=6.), None, 10); luz((4.42, 3.9, .95), 9, '#FFB860', .1); EV._quadro((6.1, y1 - .06, 1.85), .9, .62, '#4E9A6A', '#FFFFFF', ab); planta((7.0, 4.0, 0), .85, 3)
    [luz((x, -.6, 1.7), 95, '#FFE6C8', .8) for x in (-2.6, .2, 2.9, 5.8)]; [luz((x, 2.2, 1.95), 22, '#FFD8A8', .4) for x in (-1.3, 1.8, 4.6)]
# ---------------------------------------------------------------- on the ground
def pe_t(T=(14., 62., 0.), hora='dia', giro=60, torre=True, cid=True, vira=False, fino=1, postes=((-3.4, 5.5), (4.6, 9.)), arv=True):
    """sandy square under the tower: near ground, lamp posts, trees, houses far away. T = middle of the tower; vira = the long park lies on this side of it (for a far tower)"""
    ceu_t2(hora, giro); c_ = cidade_t(T, noite=NOITE[hora], raio=1100.) if cid else None; vira and (setattr(c_, 'rotation_euler', (0, 0, PI)), setattr(c_, 'location', (T[0], T[1], -.15))); torre and torre_v(T, 1., fino=fino); terreno(lambda X, Y: 0 * X + .012 * np.sin(X * .7) * np.cos(Y * .5) - .02, (-70, 70, -12, 90), (90, 90), (0, 3.), cores=('#D8BE92', '#E8D2A8', '#F2E2BE', '#FFF2D4')); seixos((-6, 6, -3.5, 9), 420, 3, ('#C8B08A', '#E0CCA4', '#A89070', '#F2E4C4')); [PA.poste((x, y, 0), 3.9) for x, y in postes]
    if arv: [PA.arv((x, y, 0), s, i) for i, (x, y, s) in enumerate(((-9.5, 15, 1.7), (-13, 24, 1.9), (11.5, 17, 1.8), (17, 30, 1.9)))]
def marretas(P):
    """tool box and spare hammers lying about"""
    for x, y, r in P: v = vazio('mt', (x, y, .06), None); v.rotation_euler = (0, 0, r); cil('cb', .025, .95, (0, 0, 0), NOG(), (0, PI / 2, 0), 12, pai=v); caixa('cc', (.16, .34, .16), (.50, 0, .03), INOX2(), pai=v, bis=.02)
# ---------------------------------------------------------------- the planet
RG = 9.
def globo_t(q0, q1, gira=.0035, ondas=lambda q, k: None):
    """small planet with the tower on top, ships, clouds; ondas(q, k) = angle from the top (radians) of glowing ring k, None = hidden"""
    mundo('ceu4_noite', amb='#8A90F0', forca=.75, rot=30, chao='#4A4A90'); sol((.55, .50, -.55), 3.4, '#FFE0B8'); s = No('t_mar'); v = s.tc.outputs['Object']; n = s.ru(v, .22, 6, .55, .4); f = s.ru(v, 1.6, 4, .6); c = s.mi(s.fx(f, .35, .65), '#2A78B0', '#4AA8CC'); c = s.mi(s.fx(n, .535, .550), c, '#F2DCA0'); c = s.mi(s.fx(n, .556, .566), c, s.mi(s.fx(f, .35, .65), '#5E9A44', '#8AC05A')); s.relevo(s.fx(n, .53, .57), .5, .3); g = vazio('glo'); m = s.fim(c, .4, .4); V, F_ = ico(5) if 0 else ico(4); malha('gl', V * RG, F_, m, liso=True, pai=g); chaves(g, 'rotation_euler', [(q, (0, 0, gira * (q - q0))) for q in (q0 - 2, q1 + 2)]); torno('ilha', [(.001, .14), (1.4, .06), (2.1, -.16), (2.3, -.34)], (0, 0, RG - .04), _liso('t_ilha', '#7AAA4C', '#94C45E', .9), n=40, pai=g); torre_v((0, 0, RG + .02), .0125, nome='mini', pai=g); r = rg(5)
    for k in range(16): a, d = r.uniform(0, 6.28), r.uniform(.55, 1.7); predinho = vazio('ca', (d * math.cos(a), d * math.sin(a), RG + .10 - .09 * d), g); w = r.uniform(.16, .26); caixa('c', (w, w, .22), (0, 0, .08), mat('t_cas%d' % (k % 3), ('#FFE8C8', '#F4C8A0', '#F0D8D0')[k % 3], rug=.8), pai=predinho, bis=.01); cil('t', w * .8, .14, (0, 0, .26), mat('t_tel', '#7A8CB8', rug=.6), n=4, r2=.01, pai=predinho, liso=False)
    for t, a, sc in ((.62, -1.45, .11), (.80, -.55, .12), (.74, -2.5, .12), (1.0, -1.75, .13)): b = navio((0, 0, 0), 0., sc); b.parent = g; b.location = (RG * math.sin(t) * math.cos(a), RG * math.sin(t) * math.sin(a), RG * math.cos(t) - .02); b.rotation_euler = Vector((math.sin(t) * math.cos(a), math.sin(t) * math.sin(a), math.cos(t))).to_track_quat('Z', 'X').to_euler()
    for i in range(9): a, t = i * 2.4 + .4, .55 + .16 * i; P = np.array([math.sin(t) * math.cos(a), math.sin(t) * math.sin(a), math.cos(t)]) * (RG + .9); o = pedras('nu', P + r.normal(0, .22, (9, 3)), r.uniform(.16, .34, 9), i, 2, pal=['#FFFFFF', '#F4F6FF'], irr=(.1, .05)); o.parent = g
    for k in range(4):
        o = torno('on', [(1 - .010, -.05), (1 + .010, -.05), (1 + .010, .05), (1 - .010, .05), (1 - .010, -.05)], (0, 0, 0), mat('t_onda', '#FFD84A', emi=3.2), n=96); o.visible_shadow = False
        for q in range(q0 - 2, q1 + 3): t = ondas(q, k); h = t is None or t < .1; o.hide_render = h; o.keyframe_insert('hide_render', frame=q); t = .2 if h else t; o.location = (0, 0, (RG + .30) * math.cos(t)); o.scale = ((RG + .30) * math.sin(t),) * 2 + (1.,); o.keyframe_insert('location', frame=q); o.keyframe_insert('scale', frame=q)
        reta(o)
    return g
# ---------------------------------------------------------------- elevator inside the tower
def sobe_t(q0, q1, s, hora='por', acesa=1., **k):
    """the walnut elevator car (front cut away) while the iron of the tower runs past it: s(q) = metres climbed"""
    ceu_t2(hora, 0); cabine_e(q0, q1, luzes=acesa, cabo=30., **k); v = vazio('corre'); L_ = []; h = 2.0; C = [(-h, 2.3), (h, 2.3)]; z0, z1 = -8., 46.
    for a in np.arange(z0, z1, 3.2):
        b = a + 3.2; painel(L_, (-h, 2.6, a), (-h, 2.6, b), (h, 2.6, a), (h, 2.6, b), 1, .16, .24); [L_.append(((x, y, a), (x, y, b), .26)) for x in (-h, h) for y in (2.6, -.1)]; [painel(L_, (x, -.1, a), (x, -.1, b), (x, 2.6, a), (x, 2.6, b), 1, .14, .20) for x in (-h, h)]
    vigas(L_, FERRO(), 'corre', pai=v); [(esfera('lz', .09, (sx * 1.75, .1, a), LAMP(5.), v, 14), (lambda o: setattr(o, 'parent', v))(luz((sx * 1.6, -.1, a), 14, '#FFCF8A', .15))) for a in np.arange(z0 + 1.6, z1, 6.4) for sx in (-1, 1)]; tomba(v, lambda q: ((0, 0, -s(q)), (0, 0, 0)), q0, q1); luz((1.2, -3.2, 2.4), 60, '#FFE6C8', .8); return v
