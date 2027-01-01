# dx_phirki3d.py : small coral helicopter you can see into (ceiling panel with the big engine button, lever, padlock, tally marks), paper pinwheels and the seller's pole, mountain valley seen from the air, helipad with a bungalow, flower meadow
from dx_kheer3d import *
from monte3d import granito, pinheiros, ru3
from rampa3d import capim_m
from dedo3d import vidro_m, nuvens_d, ceu_d
from elevador3d import mtex_
from carro3d import _loft
from aviao3d import _liso, almof, clona
from escada3d import texto3
from rua3d import casa_s
from dx_phirki_medidas import *
import dx_phirki_medidas as HM
CORAL, CREME, TEAL = '#F0523A', '#FFF0D2', '#1FA39A'
def gira_c(v, eixo, w, q0, q1, a0=0.):
    """steady turning round one axis (0 x, 1 y, 2 z), w radians a frame"""
    def e(q): r = [0., 0., 0.]; r[eixo] = a0 + w * q; return tuple(r)
    chaves(v, 'rotation_euler', [(q0 - 2, e(q0 - 2)), (q1 + 2, e(q1 + 2))])
def gira_f(v, eixo, f, q0, q1):
    """turning by a function: f(q) = angle"""
    def e(q): r = [0., 0., 0.]; r[eixo] = f(q); return (tuple(v.location), tuple(r))
    solta(v, e, q0, q1)
# ---------------------------------------------------------------- paper pinwheel
PARES = (('#FF4A6A', '#FFD23E'), ('#2E9AE8', '#FFFFFF'), ('#8A4AD8', '#FF9AC8'), ('#2EB86A', '#FFE27A'), ('#FF8A1E', '#FFF2D0'), ('#F03AA0', '#7AE0E8'))
def roda_p(R=RPH, par=0, pai=None, n=4):
    """the turning paper wheel, axis along y, front towards -y; hub at the origin"""
    v = vazio('phw', (0, 0, 0), pai); a_, b_ = PARES[par % 6]; A = k_('ph' + a_, a_, rug=.75, emi=.10); B_ = k_('ph' + b_, b_, rug=.75, emi=.10); nu, nv = 9, 9; u = np.linspace(.02, 1, nu); w = np.linspace(0, 1, nv)
    for k in range(n):
        a0 = k * 2 * math.pi / n; V = []
        for t in w:
            for r in u: g = a0 + t * 1.12 * (1 - .25 * r); rr = R * r * (1 - .36 * t ** 1.5); V.append((rr * math.cos(g), -.004 - R * .46 * math.sin(math.pi * min(1, t * 1.05)) * r ** .8 - .10 * R * t, rr * math.sin(g)))
        I = np.arange(nu * nv).reshape(nv, nu); F = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); mi = np.repeat((np.arange(nv - 1) >= 4).astype(int), nu - 1); malha('vela', V, F, None, liso=True, pai=v, mats=[A, B_], mi=mi)
    esfera('pino', R * .11, (0, -R * .46, 0), k_('phpino', '#FFC22E', rug=.3, emi=.2), v, 14); return v
def phirki(p, s=1., par=0, rot=0., cabo=.55, gira=None, w=.22, q0=0, q1=1, pai=None, inc=0., ang=(0, 0)):
    """pinwheel on a stick: p = hub. gira(q) = angle, or w = steady speed. ang = tilt of the stick"""
    v = vazio('phirki', p, pai); v.rotation_euler = (ang[0], ang[1], rot); v.scale = (s,) * 3; cabo and cil('cabo', .013, cabo, (0, .03, -cabo / 2), k_('bamb', '#E8C078', rug=.6), n=10, pai=v); tubo('arame', [(0, .03, 0), (0, -.02, 0)], .006, ACO_(), 6, v); r = roda_p(RPH, par, v)
    if gira: gira_f(r, 1, gira, q0, q1)
    else: gira_c(r, 1, w, q0, q1, par * .7)
    return v
def mastro(p, q0, q1, h=2.05, n=26, seed=3, falta=0, w=.16):
    """the seller's bamboo pole with a straw bundle full of pinwheels"""
    v = vazio('mastro', p); cil('pau', .030, h, (0, 0, h / 2), k_('bamb', '#E8C078', rug=.6), n=14, pai=v); [torno('no', [(.030, -.01), (.036, 0), (.030, .01)], (0, 0, z), k_('bamb2', '#B88A48', rug=.7), n=14, pai=v) for z in np.arange(.3, h, .38)]; torno('palha', [(.03, h - .80), (.13, h - .74), (.155, h - .5), (.15, h - .2), (.10, h - .02), (.001, h)], (0, 0, 0), mtex_('dxp_palha', 'lona', (5, 2), alt='lona', fb=.8, rug=.95, tinta='#E8C46A', cor_mul=1.3), n=22, pai=v); [torno('corda', [(.150, -.014), (.166, 0), (.150, .014)], (0, 0, z), k_('corda', '#C8503A', rug=.9), n=22, pai=v) for z in (h - .62, h - .30)]
    r = rg(seed); k = 0
    for i in range(n):
        z = h - .74 + .74 * ((i * .618) % 1.); a = -math.pi / 2 + (i * 2.4 + .4) % (2 * math.pi); d = np.array([math.cos(a), math.sin(a), .55 + .5 * r.random()]); d /= np.linalg.norm(d); L = r.uniform(.34, .50); e = np.array([0, 0, z]) + d * L; k += 1
        if k <= falta: continue
        tubo('ph_c', [(d[0] * .1, d[1] * .1, z + d[2] * .05), tuple(e)], .009, k_('bamb', '#E8C078', rug=.6), 6, v); g = vazio('phx', tuple(e), v); g.rotation_euler = (0, 0, math.atan2(d[1], d[0]) + math.pi / 2 if abs(d[1]) > .2 or d[1] > 0 else 0.); R_ = roda_p(.155, i, g); gira_c(R_, 1, w * r.uniform(.7, 1.4) * (1 if i % 2 else -1), q0, q1, i)
    return v
# ---------------------------------------------------------------- the helicopter
def _anely(y, w, z0, z1, e=2.6, n=52):
    """rounded ring in the plane y = const"""
    a = np.linspace(0, 2 * np.pi, n, endpoint=False); c, s = np.cos(a), np.sin(a); return np.c_[np.sign(c) * np.abs(c) ** (2 / e) * w, np.full(n, y), (z0 + z1) / 2 + np.sign(s) * np.abs(s) ** (2 / e) * (z1 - z0) / 2]
def _casca(y):
    """outline of the cabin at y: half width, bottom, top"""
    t = np.clip((y + 1.42) / 1.25, 0, 1); k = math.sqrt(max(0., 1 - (1 - t) ** 2.3)); return 1.06 * k + .01, 1.18 - .68 * k ** .8, 1.18 + 1.34 * k ** .92
def cadeado_h(pai, p=BOT, quando=None, abre=None):
    """big brass padlock on a steel bar across the button; quando = frame from which it hangs there"""
    v = vazio('cad', p, pai); lt = k_('cad', '#F2B83A', rug=.22, met=.55, esp=.8, emi=.05); ac = CROMO(); caixa('barra', (.30, .022, .050), (0, -.100, .0), ac, pai=v, bis=.008); [cil('ar', .022, .03, (s * .13, -.085, 0), ac, (R90, 0, 0), 14, pai=v) for s in (-1, 1)]; w = vazio('cw', (0, -.125, -.035), v); t = np.linspace(0, math.pi, 15); tubo('arco', [(.052 * math.cos(x), 0, .040 + .060 * math.sin(x)) for x in t] + [(-.052, 0, -.02)], .014, ac, 12, w); tubo('arco2', [(.052, 0, .04), (.052, 0, -.02)], .014, ac, 12, w); almof('corpo', (.175, .070, .150), (0, 0, -.085), lt, .020, pai=w); cil('furo', .018, .008, (0, -.036, -.075), PRETO_(), (R90, 0, 0), 16, pai=w); caixa('furo2', (.012, .008, .035), (0, -.036, -.100), PRETO_(), pai=w, bis=0); caixa('risco', (.150, .004, .010), (0, -.036, -.040), k_('cad2', '#A8701A', rug=.4), pai=w, bis=0)
    if quando is not None:
        for q, e in ((quando - 1, 0.), (quando, 1.)): v.scale = (max(e, .0001),) * 3; v.keyframe_insert('scale', frame=q)
        for f in curvas(v): [setattr(k, 'interpolation', 'CONSTANT') for k in f.keyframe_points]
    return v, w
def curvas(o):
    """all fcurves of an object (old and new action layout)"""
    a = o.animation_data.action
    try: return list(a.fcurves)
    except Exception: return [f for l in a.layers for s in l.strips for b in s.channelbags for f in b.fcurves]
def heli(q0, q1, pos=None, ang=None, liga_=lambda q: True, lev=lambda q: 1., aperta=lambda q: 0., cad=None, ph=None, vidro=True, marcas=230, disco=0, escuro=False, tr=True, ph_de=None):
    """the whole helicopter. pos(q) = (place, euler); ang(q) = angle of the rotor; liga_(q) = engine runs (green lamp) or not (red lamp); lev(q) = lever 1 up .. 0 down; aperta(q) = button pressed; cad = None or frame from which the padlock is there; ph(q) = angle of the pinwheel, None = no pinwheel"""
    v = vazio('heli'); co, cr, te = LATA(CORAL), LATA(CREME), LATA(TEAL); ac, pr = CROMO(), k_('preto', '#26232E', rug=.7); D_ = {}
    # cabin: painted bowl, glass bubble, roof
    ys = np.r_[-1.418, -1.40, -1.36, -1.28, -1.16, -1.0, -.80, -.55, -.25, .10, .45, .78]; R_ = [_anely(y, *_casca(y)) for y in ys]; n = len(R_[0]); V = np.concatenate(R_); I = np.arange(len(ys) * n).reshape(len(ys), n); J = np.roll(I, -1, 1); F = np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4); zc = V[F][:, :, 2].mean(1); yc = V[F][:, :, 1].mean(1); fx = V[F][:, :, 0].mean(1)
    casco = zc < 1.17; teto = (zc > 2.34) & (yc > -.60); vd = ~casco & ~teto & (yc < .10); tras = ~casco & ~teto & (yc > .45)
    o = malha('casco', V, F[casco], co, liso=True, pai=v); b = o.modifiers.new('s', 'SOLIDIFY'); b.thickness = .035; o = malha('teto', V, F[teto], co, liso=True, pai=v); b = o.modifiers.new('s', 'SOLIDIFY'); b.thickness = .05
    if vidro: o = malha('bolha', V, F[vd], vidro_m('dxp_vidro', '#CFF0FF', .07), liso=True, pai=v); o['semz'] = 1; o.visible_shadow = False
    cint = [tuple(np.array([s * (_casca(y)[0] * .995 + .012), y, 1.17])) for s, L_ in ((-1, ys[::-1]), (1, ys)) for y in L_]; tubo('cinta', cint, .026, cr, 12, v); [tubo('faixa', [(s * (_casca(y)[0] * (.985) + .006), y, .98) for y in ys[2:]], .030, cr, 10, v) for s in (-1, 1)]
    for y, r in ((-.60, .020), (.10, .030)): w, a, c = _casca(y); P = _anely(y, w, a, c); P = [tuple(p) for p in P if p[2] > 1.15]; P = sorted(P, key=lambda p: math.atan2(p[2] - 1.15, p[0])); tubo('arco', P, r, co if y > 0 else cr, 10, v)
    caixa('piso', (1.10, 1.10, .05), (0, .02, ZF + .06), pr, pai=v, bis=0); esfera('faroln', (.070, .045, .070), (0, -1.43, 1.05), k_('farolh', '#F2E6BE', rug=.15, esp=.7, emi=.10), v, 22); torno('farola', [(.070, -.01), (.090, 0), (.090, .03), (.070, .03)], (0, -1.405, 1.05), ac, (R90, 0, 0), 28, v)
    almof('dash', (1.36, .22, .26), (0, -1.02, 1.14), pr, .09, pai=v); [torno('relog', [(.001, .01), (.085, .01), (.10, 0), (.10, -.06), (.001, -.06)], (x, -.90, 1.20), ac, (-R90, 0, 0), 24, v) for x in (-.36, -.12, .12, .36)]
    almof('nariz', (.30, .07, .17), (0, -1.375, 1.125), co, .03, pai=v); esfera('bussola', .085, (0, -1.19, 1.245), cr, v, 22); torno('bussa', [(.070, -.01), (.088, 0), (.070, .01)], (0, -1.19, 1.245), te, (0, 0, 0), 24, v)
    # seats
    es, es2 = k_('hest', '#F2D6A2', rug=.65), k_('hest2', TEAL, rug=.6)
    for x in (PIL[0], SET[0]): almof('ass', (.66, .58, .16), (x, .12, .88), es, .06, pai=v); almof('enc', (.74, .16, .84), (x, .50, 1.30), es, .06, (-.10, 0, 0), v); [caixa('viv', (.03, .17, .76), (x + s * .20, .495, 1.30), es2, (-.10, 0, 0), .01, v) for s in (-1, 1)]; almof('apoio', (.34, .13, .18), (x, .56, 1.84), es2, .05, (-.10, 0, 0), v)
    # ceiling panel with the engine button
    almof('painel', (.36, .17, .66), (0, -.46, 2.20), k_('pnl', '#3E3A4E', rug=.5, esp=.5), .05, pai=v); caixa('pnl_f', (.295, .012, .575), (0, -.548, 2.19), k_('pnl2', '#F6E6C4', rug=.5), pai=v, bis=.02); torno('aro_b', [(.118, .0), (.134, .012), (.134, .030), (.106, .034), (.106, .0)], (BOT[0], -.545, BOT[2]), ac, (R90, 0, 0), 36, v); bt = vazio('bot', BOT, v); torno('botao', [(.001, .046), (.060, .042), (.088, .026), (.100, 0), (.100, -.06), (.001, -.06)], (0, 0, 0), k_('bot', '#FF2A2A', rug=.3, esp=.7, emi=.12), (R90, 0, 0), 36, bt); solta(bt, lambda q: ((BOT[0], BOT[1] + .035 * aperta(q), BOT[2]), (0, 0, 0)), q0, q1)
    on = (lambda q: 1.5 if liga_(q) else .0); off = (lambda q: .0 if liga_(q) else .9 + 1.1 * (math.sin(q * .55) > 0))
    for z, c, f, base in ((2.395, '#2EE86A', on, '#1E5A3A'), (2.275, '#FF3A2A', off, '#5A1E1E')): esfera('lamp', .044, (0, -.560, z), emis('dxp_l%.1f' % z + str(q0), c, f, base), v, 18); torno('laro', [(.044, 0), (.056, .004), (.056, .018), (.044, .018)], (0, -.550, z), ac, (R90, 0, 0), 24, v)
    D_['bot'] = bt
    if cad is not None: D_['cad'] = cadeado_h(v, BOT, cad if cad is not True else None)
    # lever and stick
    lv = vazio('lev', (0, .36, 1.06), v); cil('lh', .017, .80, (0, -.40, 0), ac, (R90, 0, 0), 14, pai=lv); cil('lg', .040, .20, (0, -.84, 0), k_('lgr', '#FFC22E', rug=.4, emi=.12), (R90, 0, 0), 20, pai=lv, bis=.012); esfera('lb', .046, (0, -.95, 0), k_('bot', '#FF2A2A', rug=.25, esp=.8, emi=.35), lv, 18); solta(lv, lambda q: ((0, .36, 1.06), (-math.radians(4 + 40 * lev(q)), 0, 0)), q0, q1); almof('console', (.16, .70, .30), (0, .10, .88), pr, .04, pai=v)
    tubo('cic', [(CIC[0], -.30, ZF), (CIC[0], -.40, 1.0), CIC], .016, ac, 10, v); cil('cicg', .028, .14, CIC, pr, (-.3, 0, 0), 14, pai=v, bis=.008)
    # engine cover with tally marks, exhaust, mast
    cx, a, b, z0, z1 = CAPO; almof('capo', (-2 * cx, b - a, z1 - z0), (0, (a + b) / 2, (z0 + z1) / 2), cr, .10, pai=v); almof('capo2', (.86, .96, .60), (0, 1.20, 1.98), co, .16, pai=v); [caixa('grade', (.50, .02, .022), (0, 1.69, z), pr, pai=v, bis=0) for z in np.arange(1.84, 2.16, .06)]; [caixa('gr2', (.02, .46, .020), (s * .435, 1.24, z), pr, pai=v, bis=0) for s in (-1, 1) for z in np.arange(1.90, 2.14, .055)]
    tubo('esc', [(.30, 1.5, 2.1), (.36, 1.78, 2.16), (.40, 1.98, 2.30)], .085, k_('esc', '#8A8494', rug=.35, met=.7), 16, v); tubo('esci', [(.392, 1.93, 2.27), (.405, 2.0, 2.315)], .066, k_('escuro_', '#14101A', rug=1., esp=0.), 14, v)
    if marcas:
        M = []; r = rg(8)
        for i in range(marcas): g, k = divmod(i, 5); c = g % 10; l = g // 10; (M.append((cx - .002, a + .13 + c * .088 + k * .0145, z1 - .135 - l * .120, 0.)) if k < 4 else M.append((cx - .002, a + .13 + c * .088 + .022, z1 - .135 - l * .120, 1.)))
        M = [m for m in M if m[2] > z0 + .06]; muitos('risc', (.006, .0062, .078), [m[:3] for m in M if not m[3]], k_('giz', '#3A4A8A', rug=.9)).parent = v; [caixa('risq', (.006, .0066, .098), m[:3], k_('giz', '#3A4A8A', rug=.9), (.62, 0, 0), 0, v) for m in M if m[3]]
    torno('mastro', [(.11, 2.48), (.085, 2.56), (.055, 2.66), (.045, 3.02)], (0, ROT[1], 0), ac, n=24, pai=v)
    # tail
    _loft('cauda', [np.roll(_anely(y, w, z - h, z + h, 2.2), 0, 0) for y, w, z, h in ((1.60, .34, 1.62, .36), (2.0, .26, 1.68, .27), (2.9, .17, 1.78, .18), (4.2, .125, 1.88, .13), (5.5, .09, 1.97, .095), (5.72, .01, 1.99, .01))], cr, v)
    for y0, y1_ in ((2.7, 2.95), (3.3, 3.55)): _loft('anelc', [_anely(y, w_ * 1.03, z_ - h_ * 1.03, z_ + h_ * 1.03, 2.2) for y in (y0, y1_) for w_, z_, h_ in [(np.interp(y, (2.9, 4.2), (.17, .125)) if y > 2.9 else np.interp(y, (2.0, 2.9), (.26, .17)), np.interp(y, (2.0, 2.9, 4.2), (1.68, 1.78, 1.88)), np.interp(y, (2.0, 2.9, 4.2), (.27, .18, .13)))]], co, v)
    def chapa_yz(nome, P, x, t, m): o = chapa(nome, P, 0, t, m, v, .02); o.location = (x, 0, 0); o.rotation_euler = (0, 0, R90); return o
    chapa_yz('fin', [(5.10, 1.92), (5.62, 2.86), (5.98, 2.86), (5.86, 1.96), (5.95, 1.36), (5.70, 1.36)], 0, .05, co); chapa_yz('fin2', [(5.47, 2.52), (5.62, 2.80), (5.92, 2.80), (5.90, 2.52)], 0, .062, cr); caixa('estab', (1.5, .34, .035), (0, 4.5, 1.92), co, pai=v, bis=.012); [caixa('ebp', (.04, .42, .24), (s * .76, 4.5, 1.94), cr, pai=v, bis=.012) for s in (-1, 1)]
    tr_ = vazio('rab', (-.14, 5.70, 2.02), v); [caixa('rb', (.02, .11, 1.20), (0, 0, 0), ac, (x, 0, 0), .006, tr_) for x in (0., R90)]; cil('rc', .06, .10, (0, 0, 0), co, (0, R90, 0), 16, pai=tr_)
    # skids
    for s in (-1, 1): tubo('esqui', [(s * 1.16, -1.50, .34), (s * 1.16, -1.38, .16), (s * 1.16, -1.18, .065), (s * 1.16, -.9, .045), (s * 1.16, 1.35, .045), (s * 1.16, 1.45, .07)], .045, ac, 14, v); [esfera('ponta', .046, (s * 1.16, y_, z_), ac, v, 14) for y_, z_ in ((-1.50, .34), (1.45, .07))]; [tubo('perna', [(s * 1.16, y, .05), (s * 1.0, y, .34), (s * .62, y, .58), (0, y, .62)], .034, ac, 12, v) for y in (-.62, .78)]; caixa('degr', (.16, .30, .03), (s * 1.10, -.10, .30), ac, pai=v, bis=.008)
    # rotor: four blades like the four sails of the pinwheel
    rt = vazio('rotor', ROT, v); torno('cubo', [(.001, .10), (.07, .09), (.13, .03), (.13, -.03), (.07, -.07)], (0, 0, 0), co, n=26, pai=rt); pa, pt = k_('pa', '#4A4660', rug=.45, esp=.5), k_('pat', '#FFC22E', rug=.5)
    for k in range(4): p_ = vazio('pa', (0, 0, 0), rt); p_.rotation_euler = (0, 0, k * R90); caixa('haste', (.55, .07, .05), (.33, 0, 0), ac, pai=p_, bis=.01); caixa('lam', (RR - .5, .27, .028), (.5 + (RR - .5) / 2, 0, .01), pa, (.07, -.012, 0), .01, p_, eixo=0); caixa('pon', (.42, .274, .032), (RR - .32, 0, .058), pt, (.07, -.012, 0), .01, p_)
    if disco: m = vidro_m('dxp_disco', '#F4F0FF', disco); o = torno('disco', [(.7, .012), (RR, .05)], (0, 0, 0), m, n=64, pai=rt); o['semz'] = 1; o.visible_shadow = False
    f = ang or (lambda q: q * .62); gira_f(rt, 2, f, q0, q1); gira_f(tr_, 0, lambda q: f(q) * 1.7, q0, q1); D_['rotor'] = rt
    if ph is not None:
        tubo('ph_s', [(PHI[0] + .03, PHI[1] + .03, .98), (PHI[0], PHI[1] + .03, PHI[2])], .013, k_('bamb', '#E8C078', rug=.6), 8, v); g = vazio('phg', PHI, v); g.rotation_euler = (.0, 0, -.10); D_['ph'] = roda_p(RPH, 0, g); gira_f(D_['ph'], 1, ph, q0, q1)
        if ph_de is not None:
            for q, e in ((ph_de - 1, .0001), (ph_de, 1.)): g.scale = (e,) * 3; g.keyframe_insert('scale', frame=q)
            for f_ in curvas(g): [setattr(k, 'interpolation', 'CONSTANT') for k in f_.keyframe_points]
    if pos: solta(v, pos, q0, q1)
    return v, D_
# ---------------------------------------------------------------- places
NEBV = ('#C8DCF2', 260, 2300, .72)
def alt_v(X, Y):
    """height of the valley: river along y at x = 0, walls on both sides, a big peak group behind"""
    X, Y = np.asarray(X, float), np.asarray(Y, float); P = np.stack([X, Y, 0 * X], -1); n1, n2, n3 = ru3(P, .0042, 1), ru3(P, .012, 2), ru3(P, .040, 3); xr = X - 26 * np.sin(Y * .006); d = np.clip(np.abs(xr) - 34, 0, None); h = 300 * (1 - np.exp(-d / 240.)) * (1 + .55 * n1) + 52 * (1 - np.abs(n2)) * np.clip(d / 120., 0, 1) + 14 * n3 * np.clip(d / 50, 0, 1); pk = lambda x, y, r, a: a * np.exp(-((X - x) ** 2 + (Y - y) ** 2) / r ** 2) * (1 + .22 * n2 + .10 * n3); return h + pk(-250, 760, 230, 330) + pk(300, 980, 260, 420) + pk(20, 1350, 300, 380)
def vale(c, giro=40, clouds=None, seed=2, arv=900, forca=.78, dir_=None):
    """the mountain valley from the air; clouds = [(x, y, z, size)] stand still"""
    ceu_d(giro, forca, amb='#A8C4FA', chao='#C8D0A8', sobe=.10); sol(dir_ or plano.CLIPES[c].get('sol', plano.SOL), 4.3, '#FFEBCB')
    ex = lambda a, b, n, p: np.sign(np.linspace(-1, 1, n)) * np.abs(np.linspace(-1, 1, n)) ** p * (b - a) / 2 + (a + b) / 2; xs = ex(-950, 950, 210, 1.35); ys = np.r_[np.linspace(-620, 900, 210), np.linspace(912, 1900, 56)]; X, Y = np.meshgrid(xs, ys); Z = alt_v(X, Y); V = np.c_[X.ravel(), Y.ravel(), Z.ravel()]; I = np.arange(X.size).reshape(X.shape); F = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); Q = V[F]; nz = np.cross(Q[:, 1] - Q[:, 0], Q[:, 3] - Q[:, 0]); nz = np.abs(nz[:, 2]) / (np.linalg.norm(nz, axis=1) + 1e-9); zc = Q[:, :, 2].mean(1); ru_ = ru3(Q.mean(1), .03, 7) * 22
    ro = granito('dxp_rocha', ('#A08C96', '#C8B4B4', '#EADCD2'), .05, '#6E6078', neb=NEBV, mancha='#B89AA0', forca=.6, racha=.10); gr = capim_m('dxp_pasto', '#4E9440', '#7CBC50', '#C8CE66', NEBV); s = No('dxp_neve'); v = s.tc.outputs['Object']; a = s.ru(v, .05, 5, .6); ne = s.fim(s.mi(s.fx(a, .35, .65), '#F6FAFF', '#D2E0F6'), .8, .2, NEBV); mi = np.where(zc + ru_ > 372, 2, np.where((nz < .66) | (zc + ru_ > 318), 1, 0)); malha('vale', V, F, None, liso=True, mats=[gr, ro, ne], mi=mi)
    s = No('dxp_rio'); v = s.tc.outputs['Object']; a = s.ru(v, (.10, .02, 1), 4, .6); rio = s.fim(s.mi(s.fx(a, .4, .62), '#2E8EC8', '#8AD0EE'), .15, .5, NEBV); yr = np.linspace(-620, 1300, 120); malha('rio', [(26 * math.sin(y * .006) + s_ * 20, y, 3.0) for y in yr for s_ in (-1, 1)], np.array([(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(119)]), rio, liso=True)
    r = rg(seed); n = arv; y = r.uniform(-350, 760, n); x = np.sign(r.uniform(-1, 1, n)) * (38 + 230 * r.random(n) ** 1.3) + 26 * np.sin(y * .006); z = alt_v(x, y); ok = z < 300; pinheiros(np.c_[x, y, z - .6][ok], r.uniform(13, 24, n)[ok], seed, pal=('#2F7048', '#3E8452', '#27604A', '#5E9A52')); [L.serra(c_, d, h, -180, 180, sd, z=z_) for d, h, c_, sd, z_ in ((4200, 900, '#A8C2E4', 3, -100), (3000, 620, '#8EB0D4', 9, -100))]
    if clouds: nuvens_d(clouds, 0., 0, 1, 5)
def relva(f, foco=(0, 3.), area=(-260, 260, -40, 420), cores=('#7CB84A', '#94C858', '#68A444', '#C2D068')): return terreno(f, area, (150, 190), foco, cores)
def heliporto(hora='dia', giro=60, casa_=True, feira=True, gramas=True, longe_=True, forca=None, tuf=420):
    """helipad on a green hill: round pad with H, bungalow with a garden, flags, wind sock, hills. The lens looks to +y"""
    if hora == 'dia': ceu(giro, forca or .74)
    else: mundo('ceu4_por', amb='#C8A0E0', forca=.80, rot=giro, chao='#E0A078'); sol(plano.SOLT, 4.0, '#FFC48A')
    relva(lambda X, Y: -.03 + np.clip((np.hypot(X, Y - 4) - 26) / 60., 0, 1) * (-9 + 5 * np.sin(X * .05)) * 1. + 0 * X); ct = _liso('dxp_ct', '#CFC6C0', '#E6DED4', .92); bc = k_('faixa_b', '#FBF4E8', rug=.8); cil('pista', 5.4, .10, (0, 5.2, .0), ct, n=72, bis=.02); torno('aroh', [(4.55, .056), (4.95, .056)], (0, 5.2, 0), bc, n=72); [caixa('hh', d, (x, y, .056), bc, bis=0) for d, x, y in (((.55, 3.6, .008), -1.25, 5.2), ((.55, 3.6, .008), 1.25, 5.2), ((1.95, .55, .008), 0, 5.2))]
    r = rg(4); gramas and tufos((-9, 9, -3.6, -.6), tuf, 4, (.08, .20), ('#6EA846', '#8CC052', '#578E38', '#C8CC62'))
    if casa_: casa_s((-9.5, 24, 0), .12, '#FBE3B0', '#D8583E', '#2E8C8A', 3, 1, 1.5); [arbusto((x, y, 0), t, i) for i, (x, y, t) in enumerate(((-15, 17, 1.0), (-4.2, 18.5, .9), (-12.5, 16.5, .8), (5.5, 20, 1.), (9., 18, .9)))]
    for i, (x, y, t) in enumerate(((-17, 30, 2.4), (8.5, 27, 2.2), (14, 21, 2.0), (-22, 22, 2.1), (19, 32, 2.5), (2.5, 34, 2.3))): N.arvore((x, y, -.5), t, i)
    c = vazio('biruta', (6.6, 11.5, 0)); cil('bp', .05, 4.2, (0, 0, 2.1), bc, n=12, pai=c); [torno('bm', [(.34 - .05 * i, 0), (.34 - .05 * (i + 1), .42)], (.1 + .42 * i * .98, 0, 4.0 - .06 * i), k_('bir%d' % (i % 2), ('#FF6A1E', '#FFF4E4')[i % 2], rug=.9), (0, R90 + .12, 0), 20, c) for i in range(5)]
    if feira:
        P0 = [(-7.5, 9.5, 2.9), (-2.5, 12.2, 2.5), (3.2, 12.2, 2.6), (6.6, 11.5, 3.2)]
        for a, b in zip(P0[:-1], P0[1:]):
            a, b = np.array(a), np.array(b); U = np.linspace(0, 1, 14); q_ = [tuple(a + (b - a) * u + [0, 0, -.55 * 4 * u * (1 - u)]) for u in U]; tubo('fio', q_, .012, PRETO_(), 6); [malha('band', [(x - .13, y, z), (x + .13, y, z), (x, y, z - .30)], [(0, 1, 2)], k_('bnd%d' % (i % 5), ('#FF4A6A', '#FFD23E', '#2E9AE8', '#2EB86A', '#FF8A1E')[i % 5], rug=.9, emi=.08)) for i, (x, y, z) in enumerate(q_[1:-1])]
        [cil('pf', .05, z + .05, (x, y, z / 2), bc, n=10) for x, y, z in P0[:-1]]
    if longe_: [L.serra(c_, d, h, -80, 80, s, z=-10) for d, h, c_, s in ((1500, 150, '#9DB8DC' if hora == 'dia' else '#B890C0', 3), (800, 66, '#7FA2BE' if hora == 'dia' else '#96709E', 9), (420, 24, '#74A08E' if hora == 'dia' else '#7E6080', 5))]
def prado(giro=50, flores=70, foco=(0, 3.), tuf=520, rio=True, cerca_=True):
    """flower meadow at the bottom of the valley, mountains with snow all round"""
    ceu(giro, .76); f = lambda X, Y: -.02 + .10 * np.sin(X * .22) * np.cos(Y * .17) * np.clip((np.hypot(X, Y - 3) - 9) / 10, 0, 1) + np.clip((np.hypot(X * .8, Y) - 90) / 150., 0, 1) ** 1.4 * 46; relva(f, foco); r = rg(9); tufos((-9, 9, -3.8, 9), tuf, 4, (.08, .24), ('#6EA846', '#8CC052', '#578E38', '#C8CC62'))
    x = r.uniform(-9, 9, flores); y = r.uniform(-3.4, 16, flores); [JO.flor((a, b, 0), 1.25, ('#FFFFFF', '#FFD23E', '#FF7AA8', '#B48AF0', '#FF6A4A')[i % 5], i) for i, (a, b) in enumerate(zip(x, y)) if abs(a) > 1.5 or b < -1.2]
    n = 190; a = r.uniform(.10, 3.04, n); d = r.uniform(42, 150, n); X, Y = d * np.cos(a), d * np.sin(a); pinheiros(np.c_[X, Y, f(X, Y) - .3], r.uniform(6, 12, n), 3, pal=('#2F7048', '#3E8452', '#27604A', '#5E9A52')); [N.arvore((x_, y_, -.2), t, i) for i, (x_, y_, t) in enumerate(((-15, 26, 2.3), (16, 30, 2.5), (24, 22, 2.1), (-25, 34, 2.4)))]
    if cerca_: N.cerca((-16, 21, 0), (16, 23.5, 0), 2.6, 1.1)
    ys = np.linspace(-1, 1, 110); [_monte_n(x0, y0, w, h, sd) for x0, y0, w, h, sd in ((-230, 620, 330, 330, 1), (190, 700, 360, 400, 2), (10, 980, 420, 470, 3), (-620, 780, 380, 360, 4), (640, 800, 400, 380, 5))]
def _monte_n(x0, y0, w, h, sd):
    """one snowy mountain far away"""
    n = 70; u = np.linspace(-1, 1, n); X, Y = np.meshgrid(x0 + u * w, y0 + u * w * .8); d = np.hypot((X - x0) / w, (Y - y0) / (w * .8)); P = np.stack([X, Y, 0 * X], -1); n1, n2 = ru3(P, .010, sd), ru3(P, .028, sd + 5); Z = h * np.clip(1 - d, 0, 1) ** 1.05 * (1 + .30 * n1 + .16 * n2) - 20; V = np.c_[X.ravel(), Y.ravel(), Z.ravel()]; I = np.arange(n * n).reshape(n, n); F = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); zc = Z.ravel()[F].mean(1) + 30 * ru3(V[F].mean(1), .03, 3)
    ne = ('#BCD2EC', 200, 1500, .62); ro = granito('dxp_rocha2', ('#8E90A8', '#B4B2C2', '#D8D2D8'), .04, '#666A88', neb=ne, mancha='#9A98B0', forca=.6, racha=.08); gr = capim_m('dxp_pasto2', '#4E9440', '#7CBC50', '#A8C45A', ne); s = No('dxp_neve2') if 'dxp_neve2' not in bpy.data.materials else None; nv = s.fim(s.mi(s.fx(s.ru(s.tc.outputs['Object'], .03, 5, .6), .35, .65), '#F8FBFF', '#D6E4F8'), .8, .2, ne) if s else bpy.data.materials['dxp_neve2']; malha('montn', V, F, None, liso=True, mats=[gr, ro, nv], mi=np.where(zc > h * .52, 2, np.where(zc > h * .24, 1, 0)))
