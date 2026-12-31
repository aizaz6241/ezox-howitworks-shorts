# trem3d.py : steam engines (old green one with a copper hump, shiny red one), coach with open rear deck, tracks, railway on a mountain, station, playground at night, grasshoppers, sand
from rampa3d import *
from elevador3d import listrado, LATE, PRE
from moeda3d import some
from trem_medidas import *
from mov import lisa, quica
def _fer(nome, a, b, c_, rug=.55, met=.2, esp=.5):
    """painted iron with stains and scratches"""
    s = No(nome); v = s.tc.outputs['Object']; n1 = s.ru(v, 1.6, 5, .6, .4); n2 = s.ru(v, (7., 7., 2.), 4, .7); c = s.mi(s.fx(n1, .34, .68), a, b); c = s.mi(s.fx(n2, .60, .76, 0, .75), c, c_); s.relevo(n2, .25, .012); m = s.fim(c, rug, esp); s.b.inputs['Metallic'].default_value = met; return m
_mm = {}
def _um(k, f):
    if k not in _mm: _mm[k] = f()
    return _mm[k]
VDE = lambda: _um('vde', lambda: _fer('tr_verde', '#27705A', '#3A9474', '#1C4A40', .42, .1, .6))
PTO = lambda: _um('pto', lambda: _fer('tr_preto', '#2B2933', '#413E4C', '#5E4A44', .55, .3))
COB = lambda: _um('cob', lambda: _fer('tr_cobre', '#E07A38', '#FFA45E', '#A84C22', .30, .35, .8))
LAT = lambda: mat('tr_latao', '#F0B040', rug=.24, met=.6, esp=.8)
VMR = lambda: _um('vmr', lambda: _fer('tr_verm', '#C23A2C', '#DE5440', '#7E2A24', .5, .1))
ACOV = lambda: mat('tr_aco', '#B4BCCB', rug=.26, met=.7, esp=.8)
PAU = lambda: mtex_('tr_dorm', 'dormente', (1, 1), alt='dormente_alt', fb=.6, rug=.92, tinta='#A87858', cor_mul=1.25)
AREIA_C = ('#F2CE86', '#FFE4A6', '#D8A85E')
def areia_m(nome='tr_areia', vel=0., q0=0, q1=1, emi=.20, cores=None):
    """yellow sand; vel = it falls (metres per frame)"""
    C_ = cores or AREIA_C; s = No(nome); v = s.tc.outputs['Object']; n1 = s.ru(v, (9., 9., 2.2) if vel else 2.2, 4, .6); mp = s.mp; n2 = s.ru(v, 42., 3, .7)
    if vel:
        i = mp.inputs['Location']
        for q in (q0 - 2, q1 + 2): i.default_value = (0, 0, vel * 2.2 * (q - q0)); i.keyframe_insert('default_value', frame=q)
        reta(s.m.node_tree)
    c = s.mi(s.fx(n1, .32, .68), C_[2], C_[0]); c = s.mi(s.fx(n2, .48, .66, 0, .75), c, C_[1]); s.relevo(n2, .4, .01); s.b.inputs['Emission Color'].default_value = cor4('#F2CE86'); s.b.inputs['Emission Strength'].default_value = emi; return s.fim(c, .92, .15)
# ---------------------------------------------------------------- wheels and rods
def roda_t(p, pai, R=RM, s=1, cor=None, aro=None, raios=12, peso=True, larg=.15):
    """spoked iron wheel in the xz plane; s = side of the outside (-1 = towards the lens)"""
    v = vazio('rodat', p, pai); ro = (PI / 2, 0, 0); m = cor or VMR(); a_ = aro or ACOV(); h = larg / 2
    torno('ar', [(R * .84, -h), (R, -h), (R, h * .5), (R * 1.07, h * .55), (R * 1.07, h), (R * .84, h), (R * .84, -h)], (0, 0, 0), a_, (ro[0] * -s, 0, 0), 56, v); torno('ar2', [(R * .76, -h * .7), (R * .87, -h * .7), (R * .87, h * .7), (R * .76, h * .7), (R * .76, -h * .7)], (0, 0, 0), m, ro, 56, v); cil('cb', R * .20, larg * 1.25, (0, 0, 0), m, ro, 26, pai=v, bis=.015); cil('cb2', R * .10, larg * 1.6, (0, 0, 0), LAT(), ro, 20, pai=v, bis=.01)
    [caixa('ra', (R * .60, .045, R * .085), (math.cos(a) * R * .48, 0, math.sin(a) * R * .48), m, (0, -a, 0), pai=v, bis=.012) for a in np.linspace(0, 2 * PI, raios, endpoint=False)]
    if peso: a = np.linspace(PI * 1.22, PI * 1.78, 12); P = [(math.cos(t) * R * .80, math.sin(t) * R * .80) for t in a]; n = len(P); malha('pz', [(x, y, z) for y in (-h * .8, h * .8) for x, z in P], [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], m, pai=v)
    return v
def _gira(v, f, R, q0, q1): chaves(v, 'rotation_euler', [(q, (0, f(q) / R, 0)) for q in range(q0 - 2, q1 + 3)])
def bielas(pai, s, gira, q0, q1, m=None):
    """crank pins, side rod and main rod of one side; everything follows the angle of the wheels"""
    y = s * (BIT + .16); f0 = 0. if s < 0 else PI / 2; m = m or ACOV(); an = lambda q: gira(q) / RM + f0; pin = lambda q, x: np.array([x + PINO * math.sin(an(q)), 0, RM + PINO * math.cos(an(q))])
    a, b = EIX; c = vazio('b1', (0, 0, 0), pai); caixa('sr', (a - b + .22, .06, .13), (0, 0, 0), m, pai=c, bis=.03); [cil('sp', .10, .10, (x, 0, 0), m, (PI / 2, 0, 0), 20, pai=c, bis=.015) for x in ((b - a) / 2, (a - b) / 2)]; tomba(c, lambda q: ((pin(q, (a + b) / 2)[0], y, pin(q, 0)[2]), (0, 0, 0)), q0, q1)
    L_ = 1.50; d = vazio('b2', (0, 0, 0), pai); caixa('mr', (L_, .07, .11), (L_ / 2, 0, 0), m, pai=d, bis=.03); cil('mp', .11, .10, (0, 0, 0), LAT(), (PI / 2, 0, 0), 20, pai=d, bis=.015); xc = lambda q: pin(q, a)[0] + math.sqrt(L_ ** 2 - (pin(q, a)[2] - CIL_Z) ** 2)
    tomba(d, lambda q: ((pin(q, a)[0], y + s * .08, pin(q, a)[2]), (0, -math.atan2(CIL_Z - pin(q, a)[2], xc(q) - pin(q, a)[0]), 0)), q0, q1); h = vazio('b3', (0, 0, 0), pai); caixa('ch', (.20, .12, .22), (0, 0, 0), m, pai=h, bis=.02); cil('ha', .035, .62, (.36, 0, 0), m, (0, PI / 2, 0), 12, pai=h); tomba(h, lambda q: ((xc(q), y + s * .08, CIL_Z), (0, 0, 0)), q0, q1); caixa('guia', (.95, .05, .05), (1.72, y + s * .08, CIL_Z + .16), m, pai=pai, bis=.01)
def corcova(pai=None, p=HUMP, abre=None, cortada=False, q0=0, q1=1, s=1.):
    """the strange copper hump: riveted dome with straps and a lid. abre(q) = lid angle; cortada = front half cut away, sand inside is made by the caller"""
    v = vazio('corcova', p, pai); v.scale = (s,) * 3; c = COB(); la = LAT(); Z = [(HR * 1.14, 0), (HR * 1.16, .06), (HR * 1.02, .10), (HR, .16), (HR, HH * .60), (HR * .95, HH * .74)]
    if not cortada: torno('cp', Z, (0, 0, 0), c, n=48, pai=v)
    else:
        a = np.linspace(-.06 * PI, 1.06 * PI, 34); n = len(a); V = [(r * math.cos(t), r * math.sin(t), z) for r, z in Z for t in a]; malha('cp', V, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(len(Z) - 1) for i in range(n - 1)], c, liso=True, pai=v); V = [(r * .95 * math.cos(t), r * .95 * math.sin(t), z) for r, z in Z for t in a]; malha('cpi', V, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(len(Z) - 1) for i in range(n - 1)], mat('tr_cobi', '#8A3E22', rug=.7), liso=True, pai=v)
        [malha('bo', [(s_ * r_ * math.cos(.06 * PI), -r_ * math.sin(.06 * PI) - .004, z) for z, r_ in [(z, r) for r, z in Z] + [(z, r * .90) for r, z in Z[::-1]]], [tuple(range(2 * len(Z)))], la, pai=v) for s_ in (-1, 1)]
    A = np.linspace(0, 2 * PI, 18, endpoint=False) if not cortada else np.linspace(0, PI, 10); [esfera('rb', .026, (HR * 1.09 * math.cos(t), HR * 1.09 * math.sin(t), .09), la, v, 10) for t in A]
    for z in (.20, HH * .56):
        if not cortada: torno('ci', [(HR * .99, z - .03), (HR * 1.05, z - .03), (HR * 1.05, z + .03), (HR * .99, z + .03)], (0, 0, 0), la, n=48, pai=v)
    t = vazio('tampa', (0, HR * .92, HH * .74), v); torno('tp', [(HR * .98, 0), (HR * .97, .04), (HR * .80, .15), (HR * .45, .235), (HR * .14, .26), (.001, .262)], (0, -HR * .92, 0), c, n=48, pai=t); torno('ta', [(HR * .96, -.03), (HR * 1.05, -.03), (HR * 1.05, .035), (HR * .96, .035)], (0, -HR * .92, 0), la, n=48, pai=t); torno('pg', [(.05, .25), (.045, .31), (.085, .35), (.085, .40), (.04, .44), (.001, .445)], (0, -HR * .92, 0), la, n=24, pai=t)
    if abre: chaves(t, 'rotation_euler', [(q, (-abre(q), 0, 0)) for q in range(q0 - 2, q1 + 3)])
    return v, t
def loco(tipo='velha', q0=0, q1=1, pos=None, gira=None, hump=None, abre=None, cortada=False, lever=None, farol=1.6, cano=True, tender=True, carvao=True, dentro=8.):
    """'velha' = green, black and red, dented; 'nova' = red, cream and gold, everything polished, no hump. pos(q) -> pose, gira(q) = metres the wheels have rolled (may differ from the way: slipping).
    hump None / True / function(q) -> (dz, turn). lever(q) 0..1 = the little handle. returns root, dict(corcova, tampa)"""
    v = vazio('loco'); nv = tipo == 'nova'; g_ = gira or (lambda q: 0.); la, pt = LAT(), PTO(); cr, ac = CROMO(), ACOV()
    c1 = lata('#E3262E') if nv else VDE(); c2 = lata('#FFF1D6') if nv else VMR(); rc = mat('tr_crw', '#FFF6E6', rug=.2, esp=.8) if nv else VMR(); ro = (0, PI / 2, 0)
    if pos: tomba(v, pos, q0, q1)
    out = {}
    # ---- frame, buffer beam, cowcatcher
    caixa('lo', (6.1, 1.04, .26), (.05, 0, .86), pt, pai=v, bis=.03); caixa('vi', (.20, 2.16, .34), (3.10, 0, .92), c2, pai=v, bis=.03); [cil('bf', .15, .16, (3.26, s * .74, .92), ac, ro, 22, pai=v, bis=.02) for s in (-1, 1)]
    for i, y in enumerate(np.linspace(-.86, .86, 9)): k = 1 - abs(y) / .95; tubo('cv', [(3.10, y, .74), (3.24 + .42 * k, y * .94, .13)], .040, c2 if not nv else la, 8, v)
    tubo('cvb', [(3.24 + .42 * (1 - abs(y) / .95), y * .94, .13) for y in np.linspace(-.86, .86, 21)], .045, c2 if not nv else la, 8, v)
    # ---- boiler, smokebox, bands
    cil('ca', BR, 4.0, (.40, 0, BZ), c1, ro, 56, pai=v); [torno('fx', [(BR - .01, -.04), (BR + .022, -.04), (BR + .022, .04), (BR - .01, .04)], (x, 0, BZ), la, ro, 56, v) for x in (-1.2, -.32, .56, 2.02)]; torno('cf', [(.001, -.42), (BR + .03, -.42), (BR + .05, -.38), (BR + .05, .36), (BR + .01, .40), (.001, .40)], (2.60, 0, BZ), c1 if nv else pt, ro, 56, v); torno('po', [(BR * .82, .39), (BR * .80, .46), (BR * .52, .54), (.001, .57)], (2.60, 0, BZ), c1 if nv else pt, ro, 48, v); torno('poa', [(BR * .80, .40), (BR * .90, .40), (BR * .90, .455), (BR * .80, .455)], (2.60, 0, BZ), la, ro, 48, v); cil('pn', .19, .05, (3.17, 0, BZ), la, ro, 32, pai=v, bis=.01); [caixa('do', (.03, .16, .06), (3.06, .40, BZ + z), la, pai=v, bis=.01) for z in (-.22, .22)]
    n_ = texto3('1' if nv else '7', (3.205, 0, BZ), .24, '#C22A2E' if nv else '#2B2933', emi=.0, esp=.012, pai=v)
    try: n_.rotation_euler = (PI / 2, 0, PI / 2)
    except Exception: pass
    if not nv: r = rg(4); [esfera('rm', .021, (2.60 + a, math.cos(t) * (BR + .05), BZ + math.sin(t) * (BR + .05)), ac, v, 8) for a in (-.36, .33) for t in np.linspace(0, 2 * PI, 22, endpoint=False)]
    # ---- chimney, lamp, bell, dome
    x, z0 = 2.60, BZ + BR
    if nv: torno('ch', [(.30, -.10), (.24, .02), (.19, .12), (.18, .66), (.21, .74), (.27, .84), (.24, .90), (.17, .90), (.15, .5)], (x, 0, z0), c1, n=36, pai=v); torno('cha', [(.19, .60), (.23, .62), (.285, .82), (.29, .88), (.24, .93), (.17, .92)], (x, 0, z0 + .005), la, n=36, pai=v)
    else: torno('ch', [(.31, -.08), (.22, .03), (.18, .14), (.18, .46), (.40, .84), (.41, .92), (.26, 1.13), (.27, 1.17), (.18, 1.17), (.16, .6)], (x, 0, z0), pt, n=36, pai=v); [torno('cha', [(a, b - .025), (a + .02, b - .025), (a + .02, b + .025), (a, b + .025)], (x, 0, z0), la, n=36, pai=v) for a, b in ((.40, .88), (.18, .30))]
    caixa('lm', (.34, .34, .36), (2.98, 0, z0 + .24), c2 if nv else pt, pai=v, bis=.03); torno('lma', [(.14, 0), (.17, .0), (.17, .06), (.14, .06)], (3.14, 0, z0 + .24), la, ro, 28, v); esfera('lmv', (.05, .14, .14), (3.16, 0, z0 + .24), mat('tr_farol%.1f' % farol, '#FFE6A0', rug=.1, esp=.8, emi=farol), v, 20); caixa('lmb', (.30, .22, .10), (2.98, 0, z0 + .02), pt, pai=v, bis=.01)
    if nv: torno('ap', [(.10, 0), (.05, .06), (.04, .26), (.07, .30), (.03, .36), (.001, .37)], (-.95, .0, z0 - .02), la, n=20, pai=v)
    else: torno('dv', [(.33, -.06), (.34, .02), (.29, .06), (.28, .34), (.22, .46), (.10, .52), (.001, .53)], (-.55, 0, z0), la, n=40, pai=v); torno('ap', [(.06, 0), (.04, .10), (.055, .24), (.02, .28), (.001, .28)], (-1.12, .12, z0 - .02), la, n=16, pai=v); tubo('sb', [(-.02, -.16, z0 - .04), (-.02, -.16, z0 + .34), (-.02, .16, z0 + .34), (-.02, .16, z0 - .04)], .025, pt, 8, v); torno('si', [(.14, 0), (.13, .02), (.09, .14), (.05, .21), (.001, .23)], (-.02, 0, z0 + .10), la, n=26, pai=v)
    # ---- running boards, rails, pipes
    for s in (-1, 1): caixa('pas', (4.55, .42, .05), (.62, s * .90, 1.50), pt, pai=v, bis=.01); caixa('pasb', (4.58, .03, .13), (.62, s * 1.11, 1.47), c2 if not nv else la, pai=v, bis=.01); tubo('cr', [(-1.4, s * .74, 2.20), (2.9, s * .74, 2.20)], .020, la, 8, v); [esfera('crb', .035, (x_, s * .73, 2.20), la, v, 10) for x_ in (-1.0, .1, 1.2, 2.3)]; cil('cl', .29, .78, (CIL_X, s * 1.00, CIL_Z), c1, ro, 34, pai=v, bis=.02); [cil('clt', .24, .05, (CIL_X + d, s * 1.00, CIL_Z), la, ro, 28, pai=v, bis=.012) for d in (-.41, .41)]; tubo('cvp', [(2.3, s * .62, BZ - .34), (2.24, s * .92, 1.44), (2.20, s * 1.0, 1.12)], .075, pt if not nv else la, 10, v)
    # ---- cab: floor, low walls, posts, roof, back board
    a, b = CABX; m_ = (a + b) / 2; caixa('cp', (b - a + .1, 2.10, .08), (m_, 0, CABZ - .05), pt, pai=v, bis=.01); fr = mat('tr_forro', '#E8C08A' if not nv else '#FFE8C8', rug=.8)
    for s in (-1, 1): caixa('cw', (b - a, .07, .92), (m_, s * 1.02, CABZ + .42), c1, pai=v, bis=.02); caixa('cwf', (b - a - .06, .02, .88), (m_, s * .975, CABZ + .42), fr, pai=v, bis=0); caixa('cwt', (b - a + .06, .13, .06), (m_, s * 1.02, CABZ + .90), la, pai=v, bis=.015); [caixa('cpo', (.10, .08, 1.34), (x_, s * 1.02, CABZ + 1.55), c1, pai=v, bis=.015) for x_ in (a + .05, b - .05)]; tubo('cwl', [(m_ + dx * .62, s * 1.06, CABZ + .42 + dz * .30) for dx, dz in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))], .013, la, 6, v); [caixa('dg', (.44, .24, .05), (a + .32, s * (1.02 + k * .05), CABZ - .30 - k * .34), pt, pai=v, bis=.01) for k in range(2)]
    caixa('ctw', (.07, 2.02, 1.30), (b - .02, 0, CABZ + .62), pt, pai=v, bis=.02); caixa('cte', (.07, 2.02, .34), (b - .02, 0, TETO - .28), c1, pai=v, bis=.02)
    ang = np.linspace(-1.18, 1.18, 15); varre('tt', [(t, .0) for t in (-1,)] and [(1.42 * math.sin(k * .62), 1.42 * (math.cos(k * .62) - 1)) for k in ang] + [(1.36 * math.sin(k * .62), 1.42 * (math.cos(k * .62) - 1) - .07) for k in ang[::-1]], [((a - .28, 0, TETO + .14), (0, 1, 0)), ((b + .30, 0, TETO + .14), (0, 1, 0))], c2 if nv else pt, pai=v); [tubo('ttb', [(x_, 1.40 * math.sin(k * .62), TETO + .10 + 1.42 * (math.cos(k * .62) - 1)) for k in ang], .035, la, 8, v) for x_ in (a - .28, b + .30)]
    # backhead: fire door, gauges, throttle, the little handle
    torno('fd', [(.001, 0), (.25, 0), (.27, .03), (.25, .05), (.001, .05)], (b - .08, .10, CABZ + .42), la, (0, -PI / 2, 0), 28, v); torno('fdf', [(.001, .052), (.17, .052)], (b - .08, .10, CABZ + .42), mat('tr_fogo', '#FF8A2A', emi=4.), (0, -PI / 2, 0), 24, v); [(torno('mn', [(.001, 0), (r_, 0), (r_, .05), (.001, .05)], (b - .06, y, z), la, (0, -PI / 2, 0), 26, v), torno('mnf', [(.001, .053), (r_ * .82, .053)], (b - .06, y, z), mat('tr_mostr', '#FFF8E6', rug=.4, emi=.25), (0, -PI / 2, 0), 22, v), caixa('mnp', (.008, .014, r_ * .7), (b - .122, y, z + r_ * .25), pt, (.5 + y, 0, 0), pai=v, bis=0)) for y, z, r_ in ((.10, 2.42, .15), (.46, 2.22, .11), (-.22, 2.16, .10))]; tubo('rg', [(b - .10, .62, 1.95), (b - .30, .62, 2.00), (b - .32, .38, 2.02)], .025, cr, 8, v)
    A_ = vazio('alav', ALAV, v); caixa('alb', (.16, .16, .22), (ALAV[0] + .02, ALAV[1], ALAV[2] - .10), la, pai=v, bis=.03); tubo('alh', [(0, 0, 0), (0, 0, .36)], .022, cr, 10, A_); esfera('alk', .075, (0, 0, .40), mat('tr_bola', '#FF2E2A', rug=.2, esp=.9, emi=.35), A_, 22); chaves(A_, 'rotation_euler', [(q, (0, -.95 * (lever(q) if lever else 0) - .05 + .45, 0)) for q in range(q0 - 2, q1 + 3)])
    if dentro: l_ = luz((m_, 0, 2.9), dentro, '#FFC98A', .25); l_.parent = v
    # ---- wheels
    for s in (-1, 1):
        for x_ in EIX: _gira(roda_t((x_, s * BIT, RM), v, RM, s, rc, cr if nv else ac, 14 if nv else 12), g_, RM, q0, q1)
        for x_ in BOG: _gira(roda_t((x_, s * BIT, RB), v, RB, s, rc, cr if nv else ac, 8, False, .12), g_, RB, q0, q1)
        bielas(v, s, g_, q0, q1, cr if nv else None)
    caixa('bgq', (1.3, .9, .12), (2.17, 0, .52), pt, pai=v, bis=.02)
    # ---- tender
    if tender:
        c_, d = TEND; m_ = (c_ + d) / 2; L_ = d - c_; caixa('tl', (L_, 1.9, .16), (m_, 0, .92), pt, pai=v, bis=.02); [caixa('tw', (L_, .07, 1.05), (m_, s * .96, 1.50), c1, pai=v, bis=.03) for s in (-1, 1)]; [tubo('twl', [(m_ + dx * (L_ / 2 - .14), s * 1.00, 1.50 + dz * .38) for dx, dz in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))], .014, la, 6, v) for s in (-1, 1)]; [caixa('tb', (.07, 1.9, h), (x_, 0, .98 + h / 2), c1, pai=v, bis=.02) for x_, h in ((c_ + .03, 1.05), (d - .03, .72))]; tubo('tr', [(c_, -.96, 2.04), (d, -.96, 2.04)], .035, la, 8, v); tubo('tr', [(c_, .96, 2.04), (d, .96, 2.04)], .035, la, 8, v); [_gira(roda_t((x_, s * BIT, RB), v, RB, s, rc, ac, 8, False, .12), g_, RB, q0, q1) for x_ in (c_ + .5, d - .5) for s in (-1, 1)]
        if carvao: r = rg(9); n = 90; o = pedras('carv', np.c_[r.uniform(c_ + .18, d - .18, n), r.uniform(-.80, .80, n), 1.72 + r.uniform(0, .34, n)], r.uniform(.11, .20, n), 9, 1, pal=['#2A2832', '#3A3744', '#1E1C26', '#4A4656'], ach=(.6, .9)); o.parent = v
        caixa('gan', (.4, .12, .10), (c_ - .14, 0, .86), pt, pai=v, bis=.01)
    # ---- the hump and its sand pipe
    if hump:
        h, t = corcova(v, HUMP, abre, cortada, q0, q1); out.update(corcova=h, tampa=t)
        if callable(hump): tomba(h, lambda q: ((HUMP[0], HUMP[1], HUMP[2] + hump(q)[0]), (0, 0, hump(q)[1])), q0, q1)
        if cano: [(tubo('ag', [(HUMP[0] - .40, s * HR * .55, HUMP[2] + .16), (HUMP[0] - .52, s * .52, HUMP[2] + .02), (HUMP[0] - .54, s * .80, BZ + .12), (HUMP[0] - .52, s * .84, 1.50), (BICO[0] - .10, s * .82, .92), (BICO[0], s * BIT, .52), (BICO[0] - .02, s * BIT, .34)], .050, COB(), 14, v), [torno('agl', [(.05, -.035), (.075, -.035), (.075, .035), (.05, .035)], (x_, s * y, z), la, n=16, pai=v) for x_, y, z in ((HUMP[0] - .53, .83, 1.70), (BICO[0] - .01, .72, .48))]) for s in (-1, 1)]
    return v, out
# ---------------------------------------------------------------- coach with open rear deck (belongs to the shiny train, same coordinates)
def vagao_l(pai=None, gira=None, q0=0, q1=1, poltrona=True, pos=None, so_deck=False):
    v = vazio('vagao', (0, 0, 0), pai); g_ = gira or (lambda q: 0.); c1, c2, la, pt = lata('#E3262E'), lata('#FFF1D6'), LAT(), PTO(); a, b = DECK[1] + .02, ENG - .25; L_ = b - a; m = (a + b) / 2
    if pos: tomba(v, pos, q0, q1)
    caixa('ch', (b - DECK[0], 2.0, .20), ((b + DECK[0]) / 2, 0, DZ - .13), pt, pai=v, bis=.02); caixa('bx', (L_, 2.2, .95), (m, 0, DZ + .47), c1, pai=v, bis=.03); caixa('bt', (L_, 2.2, .34), (m, 0, 3.10), c1, pai=v, bis=.03); vd = mat('tr_jan', '#FFD58A', rug=.12, esp=.8, emi=.75); caixa('vi', (L_ - .1, 2.06, .95), (m, 0, 2.48), vd, pai=v, bis=0); n = 6
    if so_deck: [bpy.data.objects.remove(o) for o in list(v.children) if o.name.split('.')[0] in ('bx', 'bt', 'vi')]; b = a + .3; L_ = .3; n = 0
    [caixa('pi', (.16, 2.2, 1.05), (a + .08 + (L_ - .16) * i / n, 0, 2.46), c1, pai=v, bis=.02) for i in range(n + 1) if n]; [caixa('co', (.20, .03, .80), (a + .08 + (L_ - .16) * (i + e) / n, s * 1.045, 2.54), mat('tr_cort', '#FFF4E0', rug=.9, emi=.25), pai=v, bis=0) for i in range(n) for e in (.17, .83) for s in (-1, 1)]; n and [caixa('fx', (L_ + .02, 2.24, .07), (m, 0, z), la, pai=v, bis=.01) for z in (DZ + .06, DZ + .92, 2.95)]; n and caixa('fx2', (L_ - .3, 2.23, .20), (m, 0, DZ + .50), c2, pai=v, bis=.01)
    k = np.linspace(-1, 1, 17); teto_ = not so_deck; teto_ and varre('te', [(1.24 * t, .30 * (1 - t * t)) for t in k] + [(1.18 * t, .30 * (1 - t * t) - .08) for t in k[::-1]], [((DECK[0] - .10, 0, 3.24), (0, 1, 0)), ((b + .12, 0, 3.24), (0, 1, 0))], c2, pai=v); teto_ and [tubo('teb', [(x_, 1.24 * t, 3.22 + .30 * (1 - t * t)) for t in k], .040, la, 8, v) for x_ in (DECK[0] - .10, b + .12)]
    # deck: floor, railing, posts, door, red carpet, buffers, lamps
    caixa('dk', (DECK[1] - DECK[0], 2.1, .07), ((DECK[0] + DECK[1]) / 2, 0, DZ - .03), mtex_('tr_deck', 'tabuado9', (.8, .8), alt='tabuado9_alt', rug=.6, tinta='#D89858', cor_mul=1.7), pai=v, bis=.01); so_deck and caixa('dk2', (4.5, 2.1, .06), (DECK[1] + 2.2, 0, DZ - .02), mtex_('tr_deck', 'tabuado9', (.8, .8), alt='tabuado9_alt', rug=.6, tinta='#D89858', cor_mul=1.7), pai=v, bis=.01); caixa('tap', (DECK[1] - DECK[0] - .2, 1.2, .02), ((DECK[0] + DECK[1]) / 2, 0, DZ + .02), mat('tr_tap', '#C8283A', rug=.95), pai=v, bis=0); not so_deck and caixa('dr', (.05, .9, 1.7), (DECK[1] + .02, .0, DZ + .92), mtex_('tr_porta', 'dormente', (1.2, 1.2), alt='dormente_alt', rug=.4, esp=.5, tinta='#A85E34', cor_mul=1.4), pai=v, bis=.02); not so_deck and caixa('drv', (.06, .56, .62), (DECK[1] + .01, 0, DZ + 1.32), vd, pai=v, bis=.02)
    X = DECK[0] + .06; [tubo('gr', [(DECK[1] + .05, -1.02, z), (X + .22, -1.02, z), (X + .06, -.96, z), (X, -.80, z), (X, .80, z), (X + .06, .96, z), (X + .22, 1.02, z), (DECK[1] + .05, 1.02, z)], r_, la, 10, v) for z, r_ in ((DZ + .80, .040), (DZ + .12, .024))]; [tubo('gb', [(X, y, DZ + .1), (X, y, DZ + .80)], .017, la, 8, v) for y in np.linspace(-.8, .8, 11)]; [tubo('gb', [(x_, s * 1.02, DZ + .1), (x_, s * 1.02, DZ + .80)], .017, la, 8, v) for x_ in np.linspace(X + .3, DECK[1] - .05, 6) for s in (-1, 1)]; [tubo('pt', [(X + .04, s * .96, DZ), (X + .04, s * .96, 3.24 if teto_ else DZ + .82)], .040, la, 10, v) for s in (-1, 1)]
    [(cil('bf', .15, .30, (TRAS + .18, s * .74, .92), ACOV(), (0, PI / 2, 0), 22, pai=v, bis=.02), esfera('lt', (.08, .10, .12), (X - .02, s * .86, DZ + .92), mat('tr_lant', '#FF3A2A', rug=.2, emi=1.6), v, 16)) for s in (-1, 1)]; caixa('vig', (.14, 2.1, .30), (DECK[0] - .02, 0, .92), c2, pai=v, bis=.03)
    if poltrona: poltrona_t((DECK[0] + .92, 0, DZ + .02), v)
    for x_ in (b - .7, b - 1.6, DECK[0] + 1.0, DECK[0] + 1.9): [_gira(roda_t((x_, s * BIT, RB), v, RB, s, mat('tr_crw', '#FFF6E6', rug=.2, esp=.8), CROMO(), 8, False, .12), g_, RB, q0, q1) for s in (-1, 1)]
    [caixa('tk', (1.7, 1.3, .16), (x_, 0, .50), pt, pai=v, bis=.02) for x_ in (b - 1.15, DECK[0] + 1.45)]; return v
def poltrona_t(p, pai=None, rot=0.):
    """red velvet armchair with golden legs, faces -x"""
    v = vazio('polt', p, pai); v.rotation_euler = (0, 0, rot); m = _um('velu', lambda: _fer('tr_veludo', '#B81E3E', '#D83A58', '#8A1230', .9, 0., .2)); la = LAT(); caixa('as', (.62, .66, .20), (0, 0, .40), m, pai=v, bis=.07); caixa('en', (.20, .74, .86), (.32, 0, .82), m, (0, .14, 0), pai=v, bis=.09); [caixa('br', (.58, .16, .20), (.02, s * .39, .58), m, pai=v, bis=.07) for s in (-1, 1)]; [tubo('pe', [(x, y, .32), (x * 1.05, y * 1.05, 0)], .03, la, 8, v) for x in (-.26, .26) for y in (-.30, .30)]; torno('coroa', [(.001, 0), (.06, .02), (.05, .07), (.001, .10)], (.38, 0, 1.24), la, n=14, pai=v); return v
# ---------------------------------------------------------------- the track
def via(x0, x1, fz=None, y=0., lastro=True, passo=.62, seed=2, fy=None, larg=1.55, dens=1.):
    """rails, sleepers and gravel from x0 to x1. fz(x) = height of the top of the rails"""
    fz = fz or (lambda x: 0.); fy = fy or (lambda x: y); X = np.linspace(x0, x1, max(2, int((x1 - x0) / 1.2))); tr = _um('trilho', lambda: _fer('tr_trilho', '#A8AEBE', '#CDD4E0', '#8A6A5E', .30, .55, .7)); PF = [(-.075, -.13), (-.075, -.115), (-.014, -.10), (-.014, -.045), (-.036, -.035), (-.036, 0), (.036, 0), (.036, -.035), (.014, -.045), (.014, -.10), (.075, -.115), (.075, -.13)]
    [varre('tri', PF, [((x, fy(x) + s * BIT, float(fz(x))), (0, 1, 0)) for x in X], tr) for s in (-1, 1)]; g = lambda x: -math.atan((float(fz(x + .1)) - float(fz(x - .1))) / .2); r = rg(seed); m = PAU(); [caixa('do', (.26, 2.25 + r.uniform(-.08, .08), .15), (x, fy(x), float(fz(x)) - .205), m, (0, g(x), r.normal(0, .015)), eixo=1, bis=.015) for x in np.arange(x0, x1, passo)]
    if lastro:
        bd = [(-larg - .55, -.62), (-larg, -.24), (larg, -.24), (larg + .55, -.62)]; varre('las', bd, [((x, fy(x), float(fz(x))), (0, 1, 0)) for x in X], pedrinha_m('tr_lastro', 7., ('#A89A98', '#CFC4BC', '#857C88'), neb=None), fecha=False); n = int((x1 - x0) * 26 * dens); xx = r.uniform(x0, x1, n); yy = r.uniform(-larg - .2, larg + .2, n); pedras('ped', np.c_[xx, yy + np.array([fy(x) for x in xx]), np.asarray([float(fz(x)) for x in xx]) - .26 - .5 * np.clip(np.abs(yy) - larg, 0, 1)], r.uniform(.045, .10, n), seed, 1, pal=['#A89A98', '#CFC4BC', '#857C88', '#B8A494', '#DDD2C4'], ach=(.7, 1.), irr=(.2, .1))
# ---------------------------------------------------------------- the mountain
NEBT = ('#CFE0F2', 90, 1300, .72)
def perfil_m(X, Y, n1=0., n2=0., n3=0.):
    """ground beside the line: rock and meadow above it (+y), valley below it (-y)"""
    b = np.asarray(subida(X)) - .50; d = np.clip(Y - 3.0 - .9 * n1, 0, None); sobe = 2.6 * np.clip(d / 2.6, 0, 1) ** .8 * (1 + .5 * n3 + .25 * n1) + np.clip(d - 2.6, 0, None) * (.42 + .16 * n3); e = np.clip(-Y - 3.4 - .7 * n1, 0, None); cai = -(np.clip(e, 0, 40) * .52 + np.clip(e - 40, 0, 200) * .16); return b + np.minimum(sobe, 70) + cai + (n1 * .30 + n2 * .18) * np.clip((np.abs(Y) - 2.4) / 3, 0, 1)
def montanha(xc=0., giro=20, hora='dia', larg=(-150, 210), arv=1., flores=True, dirs=None, seed=1, ceu_=True, gir_serra=(-180, 180)):
    """railway on a mountain side round x = xc. Lens at y < 0 sees the slope, a lens along x sees the line and the valley"""
    if ceu_: (ceu(giro, .72) if hora == 'dia' else ceu_t(giro, .92, 2.9, dirs))
    ex = lambda a, b, c, k, p=2.2: (lambda u: np.where(u < 0, c - np.abs(u) ** p * (c - a), c + np.abs(u) ** p * (b - c)))(np.linspace(-1, 1, k)); xs = ex(xc + larg[0], xc + larg[1], xc, 170); ys = ex(-240, 260, 0., 150, 2.6); X, Y = np.meshgrid(xs, ys); P = np.stack([X, Y, 0 * X], -1); n1, n2, n3 = ru3(P, .13, 1), ru3(P, .5, 2), ru3(P, .032, 3); Z = perfil_m(X, Y, n1, n2, n3); V = np.c_[X.ravel(), Y.ravel(), Z.ravel()]; I = np.arange(X.size).reshape(X.shape); F = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); Q = V[F]; nz = np.cross(Q[:, 1] - Q[:, 0], Q[:, 3] - Q[:, 0]); nz = np.abs(nz[:, 2]) / (np.linalg.norm(nz, axis=1) + 1e-9)
    ro = granito('tr_rocha', ('#B59A8C', '#D8C0AC', '#F2E2CC'), .8, '#7A6470', neb=NEBT, mancha='#C8966E', forca=.9, racha=.2); malha('serra', V, F, None, liso=True, mats=[capim_m('tr_pasto', '#5E9A3E', '#8CC052', '#D2CE66', NEBT), ro], mi=(nz < .74).astype(int))
    via(xc - 60, xc + 75, subida, dens=.55); r = rg(seed); z_ = lambda x, y: Z[np.clip(np.searchsorted(ys, y), 0, len(ys) - 1), np.clip(np.searchsorted(xs, x), 0, len(xs) - 1)]
    n = int(230 * arv); x = r.uniform(xc - 75, xc + 110, n); y = np.where(r.random(n) < .62, r.uniform(8.5, 70, n), -r.uniform(12, 70, n)); pinheiros(np.c_[x, y, z_(x, y) - .4], r.uniform(3.6, 8.4, n), seed, pal=('#2F7048', '#3E8452', '#27604A', '#5E9A52'))
    n = 420; x = r.uniform(xc - 16, xc + 18, n); y = r.uniform(-9, 7.5, n); ok = (np.abs(y) > 2.35); P = np.c_[x, y, z_(x, y)][ok]; VD.capim(P, r.uniform(.12, .32, len(P)), seed, ('#6EA846', '#8CC052', '#578E38', '#C8CC62'), (8, 14))
    n = 110; x = r.uniform(xc - 20, xc + 24, n); y = np.where(r.random(n) < .6, r.uniform(2.5, 4.2, n), -r.uniform(2.6, 6, n)); pedras('soltas', np.c_[x, y, z_(x, y)], r.uniform(.07, .34, n), seed + 2, 1, pal=['#B59A8C', '#D8C0AC', '#A08678', '#E8D4BC'])
    if flores: n = 44; x = r.uniform(xc - 9, xc + 11, n); y = np.where(r.random(n) < .5, r.uniform(2.5, 3.4, n), -r.uniform(2.5, 4.6, n)); [JO.flor((a, b, float(z_(a, b))), 1.1, ('#FFFFFF', '#FFD23E', '#FF7AA8', '#B48AF0')[i % 4], i) for i, (a, b) in enumerate(zip(x, y))]
    if hora == 'dia': S_ = ((1900, 300, '#9DB8DC', 3, -150), (1100, 170, '#7FA2BE', 9, -110), (700, 86, '#74A08E', 5, -90))
    else: S_ = ((1900, 300, '#C89ABC', 3, -150), (1100, 170, '#A07AA8', 9, -110), (700, 86, '#7E6E8E', 5, -90))
    [L.serra(c, dd, hh, *gir_serra, sd, z=zz) for dd, hh, c, sd, zz in S_]; return z_
# ---------------------------------------------------------------- the station
def estacao(giro=40, hora='dia', plat=True, predio=True, fundo_via=True, festa=True, ceu_=True, y_via2=4.2):
    """town station: near platform (top z = .92, edge y = -1.32), line y = 0, second line y = 4.2, brick station with clock and iron canopy behind"""
    if ceu_: (ceu(giro, .74) if hora == 'dia' else ceu_t(giro, .92, 2.9))
    terreno(lambda X, Y: -.52 + 14 * np.clip((np.hypot(X, Y) - 90) / 160., 0, 1), (-240, 240, -40, 300), (110, 130), (0, 3.), ('#8CB052', '#A8C462', '#7A9A48', '#C8CC72')); caixa('cascalho', (90, 9.6, .10), (0, 2.1, -.50), pedrinha_m('tr_patio', 6., ('#B0A29C', '#D6CABE', '#8E8590'), neb=None), bis=0); via(-34, 34, None, 0., False, dens=.6); r = rg(3); n = 900; pedras('ped', np.c_[r.uniform(-9, 9, n), r.uniform(-1.3, 6.2, n), np.full(n, -.44)], r.uniform(.04, .09, n), 5, 1, pal=['#A89A98', '#CFC4BC', '#857C88', '#B8A494'], ach=(.7, 1.))
    if fundo_via: via(-34, 34, None, y_via2, False, seed=5)
    if plat: pl = mtex_('tr_plat', 'paver', (.55, .55), rug=.88, tinta='#E4CDB8', cor_mul=1.25); tj = tijolo_t(); caixa('pla', (70, 9., 1.4), (0, -5.86, .20), pl, bis=0); caixa('plb', (70, .10, 1.24), (0, -1.33, .24), tj, bis=0, eixo=0); caixa('plc', (70, .34, .10), (0, -1.48, .90), mat('tr_borda', '#FFF4E0', rug=.7), bis=.02); caixa('pll', (70, .12, .012), (0, -1.90, .905), mat('tr_amar', '#FFC22E', rug=.6), bis=0)
    if predio: fachada_t((0, y_via2 + 7.0, 0), festa=festa)
    for i, (x, y, s) in enumerate(((-13, 17, 2.0), (14, 18, 2.1), (-20, 24, 2.3), (22, 26, 2.4), (-9, 25, 2.), (9, 27, 2.2))): N.arvore((x, y, -.5), s, i)
    for i, (x, y) in enumerate(((-26, 40), (-11, 46), (5, 44), (20, 42), (36, 46))): casa_s((x, y, -.4), 0., ('#F8DDA0', '#F0B8A0', '#A8C8E0', '#B8D8B8', '#F4C8B0')[i], ('#C8503E', '#5A5A7A', '#7A4A3E', '#8A4A3E', '#5A4A6E')[i], '#3E6A7E', i, 1 if i % 2 else -1, 1.35)
    if hora == 'dia': L.serra('#9DB8DC', 1500, 210, -110, 110, 3, z=-20); L.serra('#7FA2BE', 800, 90, -110, 110, 9, z=-12)
    else: L.serra('#C89ABC', 1500, 210, -110, 110, 3, z=-20); L.serra('#A07AA8', 800, 90, -110, 110, 9, z=-12)
def tijolo_t(): return _um('tij', lambda: mtex_('tr_tij', 'tijolo', (.55, .55), alt='tijolo', fb=.45, rug=.9, tinta='#E09A80', cor_mul=1.25))
def fachada_t(p, festa=True):
    """brick station: arched windows, doors, clock gable, green iron canopy with columns over the far platform"""
    v = vazio('estac', p); tj, br, vd = tijolo_t(), mat('rs_br', '#FBF4E8', rug=.6), mat('tr_fv', '#2E8C7A', rug=.5, esp=.5); te = mtex_('tr_tel', 'tabuado9', (.9, .9), alt='tabuado9_alt', fb=.8, rug=.9, tinta='#8E5A6A', cor_mul=2.2); caixa('pl', (60, 5., 1.36), (0, -2.4, .22), mtex_('tr_plat2', 'paver', (.55, .55), rug=.88, tinta='#E4CDB8', cor_mul=1.25), bis=0, pai=v); caixa('co', (22, 6, 4.6), (0, 3.2, 3.2), tj, pai=v, bis=0, eixo=0); caixa('ci', (22.6, .4, .34), (0, .1, 5.5), br, pai=v, bis=.03); caixa('ro', (22.1, .12, .5), (0, .16, 1.15), br, pai=v, bis=.02)
    [caixa('tl', (23, 4.4, .16), (0, 3.2 + s * 1.9, 6.5), te, (-s * .52, 0, 0), pai=v, eixo=0, bis=.02) for s in (-1, 1)]; malha('fr', [(-2.7, .02, 5.4), (2.7, .02, 5.4), (0, .02, 8.2)], [(0, 1, 2)], tj, [(0, 0), (5.4, 0), (2.7, 2.8)], pai=v); [caixa('fre', (3.95, .4, .22), (s * 1.38, -.06, 6.84), br, (0, s * .80, 0), pai=v, bis=.03) for s in (-1, 1)]; torno('rl', [(.001, 0), (.80, 0), (.86, .05), (.86, .12), (.76, .14)], (0, -.02, 6.35), LAT(), (PI / 2, 0, 0), 44, v); torno('rlf', [(.001, .10), (.76, .10)], (0, -.02, 6.35), mat('tr_mostr', '#FFF8E6', rug=.4, emi=.25), (PI / 2, 0, 0), 40, v); [caixa('rlp', (.05, .02, l_), (l_ / 2 * math.sin(a), -.16, 6.35 + l_ / 2 * math.cos(a)), PTO(), (0, a, 0), pai=v, bis=0) for l_, a in ((.60, .55), (.42, 2.2))]
    for i, x in enumerate((-9.2, -6.4, -3.6, 3.6, 6.4, 9.2)): janela_c((x, -.03, 2.85), 1.25, 1.75, v, True, None)
    [caixa('po', (1.1, .12, 2.5), (x, -.02, 2.15), vd, pai=v, bis=.03) for x in (-.66, .66)]; [caixa('pov', (.62, .05, .9), (x, -.09, 2.75), mat('rs_luz', '#FFC868', rug=.2, esp=.7, emi=1.25), pai=v, bis=.03) for x in (-.66, .66)]
    for x in (-10, -6, -2.2, 2.2, 6, 10): cil('cl', .10, 3.5, (x, -3.6, 2.6), vd, n=16, pai=v); cil('clb', .17, .30, (x, -3.6, 1.05), vd, n=16, pai=v); [tubo('cla', [(x, -3.6, 3.5), (x + s * .35, -3.6, 4.05), (x + s * .9, -3.6, 4.28)], .04, vd, 8, v) for s in (-1, 1)]
    caixa('ma', (22.4, 4.6, .12), (0, -2.0, 4.45), te, (.10, 0, 0), pai=v, eixo=0, bis=.02); [malha('lb', [(x - .20, -4.32, 4.26), (x + .20, -4.32, 4.26), (x + .20, -4.32, 4.02), (x, -4.32, 3.86), (x - .20, -4.32, 4.02)], [(0, 1, 2, 3, 4)], (br, vd)[i % 2], pai=v) for i, x in enumerate(np.arange(-11.0, 11.1, .40))]
    if festa: PR_bandeiras((-10, p[1] - 4.6, 5.3), (10, p[1] - 4.6, 5.3), 21)
def PR_bandeiras(a, b, n, cores=('#FF5A6A', '#FFD23E', '#4AA8E8', '#6CC87A'), barriga=.9):
    a, b = np.array(a, float), np.array(b, float); f = lambda t: a + (b - a) * t - np.array([0, 0, 4 * barriga * t * (1 - t)]); tubo('bc', [f(t) for t in np.linspace(0, 1, 30)], .015, mat('tr_cord', '#FFF6EA', rug=.8), 6); d = (b - a) / np.linalg.norm(b - a) * .22
    for i in range(n): c = f((i + .5) / n); malha('bd', [c - d, c + d, c - [0, 0, .52]], [(0, 1, 2)], mat('tr_bd%d' % (i % 4), cores[i % 4], rug=.8, emi=.12))
# ---------------------------------------------------------------- playground at night
CX = (0., 1.25, 1.75, 1.15)                  # sandbox: centre x, y, half sizes
def areia_f(X, Y, furo=0.):
    """height of the sand in the box"""
    x, y = (X - CX[0]) / CX[2], (Y - CX[1]) / CX[3]; return .10 + .10 * np.exp(-((x + .55) ** 2 + (y - .5) ** 2) * 5) + .035 * np.sin(X * 5 + 1) * np.cos(Y * 6) - furo * .24 * np.exp(-((x + .1) ** 2 * 6 + (y + .1) ** 2 * 5)) + .03 * np.sin(X * 11 + Y * 7)
def parquinho(q0=0, q1=1, noite=True, furo=.5, linha=True):
    """playground beside the railway: sandbox with wooden frame, toys, slide, swing, picket fence, lamp post, the line behind (y = 5.6, rails z = .1)"""
    mundo('ceu4_noite', amb='#98A4F4', forca=1.02, rot=30, chao='#626AA0', brilho=1.25); sol((.45, .62, -.62), 1.9, '#BCC8FF', ang=1.2); terreno(lambda X, Y: -.02 - .7 * ((np.abs(X - CX[0]) < CX[2]) & (np.abs(Y - CX[1]) < CX[3])) + 9 * np.clip((np.hypot(X, Y) - 46) / 110., 0, 1), (-170, 170, -26, 230), (150, 170), (0, 2.), ('#4E8A4E', '#66A458', '#3E7444', '#8CB464'))
    pw = lambda c: mtex_('tr_pau' + c, 'tabuado9', (.8, .8), alt='tabuado9_alt', fb=.4, rug=.7, tinta=c, cor_mul=1.8); cx, cy, hx, hy = CX; [caixa('bo', (2 * hx + .34, .24, .30), (cx, cy + s * (hy + .06), .12), pw('#F0A050'), bis=.03, eixo=0) for s in (-1, 1)]; [caixa('bo', (.24, 2 * hy + .1, .30), (cx + s * (hx + .06), cy, .12), pw('#F0A050'), bis=.03, eixo=1) for s in (-1, 1)]; [cil('bq', .19, .42, (cx + a * (hx + .06), cy + b * (hy + .06), .18), mat('tr_bq%d' % i, ('#E8402E', '#3E8AE0', '#FFC22E', '#4CB86A')[i], rug=.5, esp=.5), n=24, bis=.03) for i, (a, b) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1)))]
    x = np.linspace(cx - hx, cx + hx, 90); y = np.linspace(cy - hy, cy + hy, 64); X, Y = np.meshgrid(x, y); I = np.arange(X.size).reshape(X.shape); malha('sand', np.c_[X.ravel(), Y.ravel(), areia_f(X, Y, furo).ravel()], np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4), areia_m(), liso=True)
    # toys: castle, ball, spade
    zc = float(areia_f(.42, 1.98)); am = areia_m('tr_areia2'); [cil('ct', .13, .30, (.42 + a, 1.98 + b, zc + .14), am, n=20, r2=.10) for a, b in ((-.17, -.1), (.17, -.1), (0, .14))]; cil('ct', .17, .20, (.42, 1.98, zc + .08), am, n=20, r2=.14); esfera('bol', .17, (-1.30, 2.0, .28), mat('tr_bola2', '#FF5A6A', rug=.35, esp=.6), None, 26)
    # slide, swing, lamp, fence, hedges
    e = vazio('esc', (-3.3, 4.1, 0)); vm, amr, az = mat('el_verm', '#E03A2E', rug=.42, esp=.6), mat('el_amar', '#F2B42A', rug=.5, esp=.5), mat('el_az', '#3A72C8', rug=.45, esp=.6); [tubo('ep', [(x_, y_, 0), (x_, y_, 2.5)], .06, az, 10, e) for x_ in (-.45, .45) for y_ in (-.45, .45)]; caixa('epl', (1.1, 1.1, .08), (0, 0, 1.45), amr, pai=e, bis=.02); torno('tel', [(.95, 2.4), (.001, 3.2)], (0, 0, 0), vm, n=4, pai=e, liso=False); varre('esco', [(-.36, .20), (-.32, 0), (.32, 0), (.36, .20), (.40, .20), (.36, -.05), (-.36, -.05), (-.40, .20)], [((0, -.5 - 2.2 * t, 1.45 - 1.34 * lisa(t) + .02), (1, 0, 0)) for t in np.linspace(0, 1, 14)], mat('el_lj', '#F28A2E', rug=.35, esp=.6), pai=e)
    b = vazio('bal', (3.4, 4.0, 0)); [tubo('bp', [(x_, -.7, 0), (x_, 0, 2.3), (x_, .7, 0)], .055, vm, 10, b) for x_ in (-.9, .9)]; tubo('bt', [(-.9, 0, 2.3), (.9, 0, 2.3)], .055, vm, 10, b); w = vazio('bw', (0, 0, 2.3), b); [tubo('bc', [(s * .22, 0, 0), (s * .22, 0, -1.72)], .014, PRE(), 6, w) for s in (-1, 1)]; caixa('ba', (.52, .22, .05), (0, 0, -1.74), amr, pai=w, bis=.01); chaves(w, 'rotation_euler', [(q, (.16 * math.sin(q * .07), 0, 0)) for q in range(q0 - 2, q1 + 3)])
    wb = mat('rs_br', '#FBF4E8', rug=.6); [caixa('rp', (.13, .035, .62), (x_, 4.78, .31), wb, bis=.02) for x_ in np.arange(-9, 9.1, .24)]; [caixa('rt', (18.2, .03, .07), (0, 4.81, z), wb, bis=0) for z in (.18, .46)]
    r = rg(5); P = np.c_[r.uniform(-7, 7, 520), r.uniform(-3.2, 4.7, 520), np.full(520, -.02)]; ok = (np.abs(P[:, 0] - cx) > hx + .3) | (np.abs(P[:, 1] - cy) > hy + .3); VD.capim(P[ok], r.uniform(.06, .17, ok.sum()), 3, ('#5A9A50', '#74B05E', '#478246', '#9CC06C'), (8, 14)); [JO.flor((x_, y_, 0), 1.0, c, i) for i, (x_, y_, c) in enumerate(((-2.4, .3, '#FFFFFF'), (2.45, .1, '#FFD23E'), (2.7, 1.9, '#FF8AB8'), (-2.6, 2.3, '#FFD23E'), (-2.1, -.7, '#FF8AB8')))]
    v = vazio('pst', (2.35, 3.0, 0)); torno('ps', [(.12, 0), (.12, .10), (.05, .18), (.04, 2.7), (.06, 2.76)], (0, 0, 0), PTO(), n=18, pai=v); torno('pl', [(.09, 2.76), (.17, 3.06), (.001, 3.07)], (0, 0, 0), mat('tr_lamp', '#FFE2A0', emi=7.), n=6, pai=v, liso=False); torno('pt', [(.22, 3.06), (.04, 3.24), (.001, 3.26)], (0, 0, 0), PTO(), n=6, pai=v, liso=False)
    luz((2.2, 2.7, 2.85), 170, '#FFC67E', .35, True); luz((-1.9, -1.7, 2.7), 150, '#FFD8A8', .8); luz((-.6, 4.4, 2.2), 70, '#FFD0A0', .6); luz((-1.2, 3.8, 3.0), 60, '#9CB0FF', .8)
    if linha: caixa('ls', (60, 3.6, .3), (0, 6.2, -.16), pedrinha_m('tr_lastro', 7., ('#A89A98', '#CFC4BC', '#857C88'), neb=None), bis=0); via(-24, 24, lambda x: .28, 6.2, False)
    [N.arvore(p, s, i) for i, (p, s) in enumerate((((-7.2, 11, 0), 1.7), ((6.8, 12, 0), 1.8), ((-1.6, 14.5, 0), 1.6), ((11, 15, 0), 2.), ((-12, 15, 0), 2.)))]; mata(44, 150, 0, 5, .25, 2.9, c=(0, 0)); L.serra('#4A5A9C', 900, 110, -80, 80, 4, z=-10); [casa_s((x_, 27, 0), 0, c, t, '#3E6A7E', i, 1 if i % 2 else -1, 1.1) for i, (x_, c, t) in enumerate(((-12, '#C8B8D8', '#4A3E6A'), (13, '#B8C8E0', '#5A3E5A')))]
# ---------------------------------------------------------------- grasshoppers and sand
def gafanhotos3(P, ang, tam, seed=1, pal=('#7ED84A', '#5CBC36', '#A4EC62', '#46A038'), nome='gafs'):
    """many grasshoppers in one mesh: P (n,3) feet, ang (n,) heading, tam (n,) length"""
    V0, F0 = ico(1); c = V0 * [.50, .13, .13] + [0, 0, .22]; h = V0 * [.15, .14, .16] + [.46, 0, .27]; B_ = [c, h]; F = [F0, F0 + len(V0)]; k = 2 * len(V0); perna = []
    for s in (-1, 1):
        for a, b, w in (((-.10, s * .14, .22), (-.42, s * .24, .52), .045), ((-.42, s * .24, .52), (-.62, s * .26, .0), .026), ((.12, s * .12, .16), (.20, s * .28, 0), .022), ((.30, s * .12, .16), (.42, s * .26, 0), .022), ((.52, s * .05, .38), (.86, s * .16, .62), .012)):
            a, b = np.array(a), np.array(b); d = (b - a) / np.linalg.norm(b - a); n = np.cross(d, [0, 1, 0]); n /= np.linalg.norm(n); m = np.cross(d, n); B_.append(np.array([a + w * n, a - .5 * w * n + .87 * w * m, a - .5 * w * n - .87 * w * m, b + w * .6 * n, b - .3 * w * n + .5 * w * m, b - .3 * w * n - .5 * w * m])); F.append(np.array([[0, 1, 4], [0, 4, 3], [1, 2, 5], [1, 5, 4], [2, 0, 3], [2, 3, 5]]) + k); k += 6
    V = np.concatenate(B_); F = np.concatenate(F); n = len(P); r = rg(seed); R = rot_z(np.asarray(ang, float)); X = np.einsum('nij,vj->nvi', R, V) * np.asarray(tam, float)[:, None, None] + np.asarray(P, float)[:, None, :]; C = np.repeat(np.array([lin(c) for c in pal])[r.integers(0, len(pal), n)] * r.uniform(.85, 1.2, (n, 1)), len(V), 0); f = np.tile(np.linspace(.8, 1.15, len(V)), n)[:, None]; return malha(nome, X.reshape(-1, 3), (F[None] + np.arange(n)[:, None, None] * len(V)).reshape(-1, 3), mat('tr_gaf', rug=.4, esp=.5, atrib='cor'), cor=C * f)
def gosma_m(nome='tr_gosma'):
    """shiny green slime"""
    s = No(nome); v = s.tc.outputs['Object']; n = s.ru(v, 3.4, 4, .6, .6); c = s.mi(s.fx(n, .34, .66), '#58B42E', '#A6F04E'); s.relevo(n, .8, .06); m = s.fim(c, .07, .9); s.b.inputs['Emission Color'].default_value = cor4('#7EDC3A'); s.b.inputs['Emission Strength'].default_value = .14; s.b.inputs['Coat Weight'].default_value = .8; return m
def gosma(x0, x1, y, fz, larg=.13, seed=1, n=None, alt=.035):
    """slime on a rail with drops hanging over its sides"""
    r = rg(seed); X = np.linspace(x0, x1, max(4, int((x1 - x0) / .05))); W = larg * (1 + .35 * np.sin(X * 7 + seed) * np.sin(X * 2.3)); V = [(x, y + s * w, float(fz(x)) + h) for x, w in zip(X, W) for s, h in ((-1, -.05), (-.62, alt * .6), (0, alt), (.62, alt * .6), (1, -.05))]; k = len(X); m = _um('gosma', gosma_m); o = malha('gosma', V, np.array([(j * 5 + i, j * 5 + i + 1, (j + 1) * 5 + i + 1, (j + 1) * 5 + i) for j in range(k - 1) for i in range(4)]), m, liso=True); n = n or int((x1 - x0) * 7); x = r.uniform(x0, x1, n); return o, pedras('pingo', np.c_[x, y + r.choice((-1, 1), n) * (larg + r.uniform(-.02, .30, n)), np.array([float(fz(a)) for a in x]) - r.uniform(.02, .22, n)], r.uniform(.03, .085, n), seed, 2, ach=(.6, 1.), mat_=m, irr=(.2, .05))
def jato_a(P0, P1, q0, q1, a, b, r0=.05, r1=.10, pai=None, nome='jato', vel=.22):
    """stream of falling sand between two points, runs from frame a to frame b"""
    P0, P1 = np.array(P0, float), np.array(P1, float); m = areia_m('tr_jato', vel, q0, q1); n = 26; k = 14; T = np.linspace(0, 1, n); A = np.linspace(0, 2 * PI, k, endpoint=False); V = []; w = r0 + (r1 - r0) * T ** .8
    for t, w_ in zip(T, w): c = P0 + (P1 - P0) * t; V += [(c[0] + math.cos(x) * w_ * (1 + .16 * math.sin(3 * x + t * 9)), c[1] + math.sin(x) * w_, c[2]) for x in A]
    o = malha(nome, V, np.array([(j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i) for j in range(n - 1) for i in range(k)]), m, liso=True, pai=pai); V0 = np.array(V, np.float32); z = np.repeat(T, k)
    def ac(q):
        u = lisa((q - a) / 7.); f = lisa((q - b) / 7.); t = np.clip(z, f, max(u, f + 1e-3)); X = np.array(P0 + (P1 - P0) * t[:, None]); W = V0 - (P0 + (P1 - P0) * z[:, None]); o.data.vertices.foreach_set('co', (X + W * (.001 if u <= 0 or f >= 1 else 1.)).astype(np.float32).ravel()); o.data.update()
    PC3.EXTRA.append(ac); return o
def monte_a(p, raio, f, pai=None, seed=2, nome='monte_a', achata=1.):
    """heap of sand whose size follows f(q) (0..1)"""
    r = rg(seed); n, k = 22, 48; T = np.linspace(0, 1, n); A = np.linspace(0, 2 * PI, k, endpoint=False); V = np.array([(raio * t * math.cos(a) * (1 + .10 * math.sin(3 * a + 1) + .05 * math.sin(7 * a)), achata * raio * t * math.sin(a) * (1 + .10 * math.sin(3 * a + 1)), raio * .74 * ((1 - t) ** 1.05 * (1 + .06 * math.sin(5 * a + t * 8)) + .04 * (1 - t))) for t in T for a in A], np.float32); o = malha(nome, V, np.array([(j * k + i, (j + 1) * k + i, (j + 1) * k + (i + 1) % k, j * k + (i + 1) % k) for j in range(n - 1) for i in range(k)]), areia_m('tr_monte', emi=.02, cores=('#D9AC62', '#EBC683', '#B98842')), liso=True, pai=pai); o.location = p
    PC3.EXTRA.append(lambda q: (setattr(o, 'scale', (max(.001, f(q)) ** .6, max(.001, f(q)) ** .6, max(.001, f(q)))),)); return o
def balde3(p=(0, 0, 0), pai=None, s=1., cheio_=True, rot=(0, 0, 0), cor='#E8302E'):
    """red toy bucket with a yellow handle"""
    v = vazio('balde', p, pai); v.scale = (s,) * 3; v.rotation_euler = rot; m = lata(cor); torno('b', [(.001, 0), (.12, 0), (.125, .01), (.165, .30), (.185, .305), (.185, .335), (.155, .335), (.150, .30), (.115, .03), (.001, .03)], (0, 0, 0), m, n=32, pai=v); tubo('al', [(.17 * math.cos(a), 0, .32 + .20 * math.sin(a)) for a in np.linspace(0, PI, 15)], .012, mat('tr_am', '#FFC22E', rug=.4), 8, v)
    if cheio_: torno('ar', [(.15, .28), (.11, .36), (.05, .41), (.001, .42)], (0, 0, 0), areia_m('tr_areia3'), n=24, pai=v)
    return v
