# monte3d.py : granite mountain with four giant carved heads, hidden canyon with a doorway and a rough tunnel, stone lid with the boxes under it, pines, ranger's porch, attic
from carro3d import *
import rosto3d as RO
import interior as INT, paisagem as PAIS
from mov import lisa, quica
HS = 18.                                                          # metres of one head
PORTA = (20., 21., -4.6)
CAB = dict(washington=((-20.5, -3.0, 1.2), -.16, -.02), jefferson=((-7.2, 2.2, -.4), .10, .05), roosevelt=((6.0, 6.2, -1.2), -.16, 0.), lincoln=((19.5, .5, -2.4), -.46, 0.))
def ru3(P, f, s=0):
    """value noise -1..1 for many points (numpy)"""
    P = np.asarray(P, float) * f + s * 17.31; I = np.floor(P).astype(np.int64); t = P - I; t = t * t * t * (t * (t * 6 - 15) + 10); r = 0.
    def h(a, b, c): n = (a * 374761393 + b * 668265263 + c * 2147483647 + s * 974711) & 0xffffffff; n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff; return ((n ^ (n >> 16)) & 0xffff) / 32767.5 - 1
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): r = r + (t[..., 0] if a else 1 - t[..., 0]) * (t[..., 1] if b else 1 - t[..., 1]) * (t[..., 2] if c else 1 - t[..., 2]) * h(I[..., 0] + a, I[..., 1] + b, I[..., 2] + c)
    return r
def quebra(P, f=.16, s=0):
    """broken granite: big blocks, ledges, vertical cracks. about -1..1"""
    Q_ = P * np.array([1., 1., .55]); a = ru3(Q_, f, s); b = ru3(Q_, f * 2.3, s + 1); c = ru3(Q_, f * 5.1, s + 2); d = 1 - np.abs(ru3(P * np.array([1., 1., .25]), f * 1.7, s + 3)) * 2; k = np.round((a + b * .4) * 3.2) / 3.2; return .55 * k + .28 * a + .22 * b + .12 * c - .42 * np.clip(d - .72, 0, 1) * 3
def granito(nome='granito', cores=('#A59B94', '#CFC6BC', '#EFE8DE'), esc=1., escuro='#6E6670', neb=None, mancha='#C89A78', forca=.8, racha=.12):
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); v = s.tc.outputs['Object']; a = s.ru(v, .13 * esc, 5, .6, .5); b = s.ru(v, (.75 * esc, .75 * esc, .10 * esc), 5, .65); g = s.ru(v, 6. * esc, 4, .75); f = s.ru(v, .9 * esc, 6, .7, .8); c = s.mi(s.fx(a, .34, .66), cores[0], cores[1]); c = s.mi(s.fx(f, .48, .74, 0, .60), c, cores[2]); c = s.mi(s.fx(b, .56, .74, 0, .42), c, escuro); c = s.mi(s.fx(a, .60, .74, 0, .34), c, mancha); c = s.mi(s.fx(g, .58, .72, 0, .34), c, escuro)
    fi = s.ma('ABSOLUTE', s.ma('SUBTRACT', s.ru(v, (.60 * esc, .60 * esc, .15 * esc), 2, .4, .0), .5)); c = s.mi(s.fx(fi, .009, .0, 0, racha), c, '#5A5058'); s.relevo(s.ma('ADD', s.ma('ADD', s.ma('MULTIPLY', f, 1.), s.ma('MULTIPLY', g, .35)), s.fx(fi, .0, .012, 0, racha)), forca, .16 / esc); return s.fim(c, .92, .2, neb)
NEB = ('#CFE2F2', 90, 900, .6)
def cabeca_p(quem, p, rot=0., tomba_=0., s=HS, m=None, pai=None):
    V, F = RO.malha_rosto(quem); o = malha('cab_' + quem, V, F, m or granito('granito_f', ('#AFA49C', '#D2C8BE', '#EFE7DC'), 14., neb=NEB, forca=.7, racha=.14), liso=True, pai=pai); o.location = p; o.rotation_euler = (tomba_, 0, rot); o.scale = (s,) * 3; return o
def folha_r(nome, f, us, vs, m, amp=1., fr=.16, s=0, pai=None, mask=None, ruido=True, pos=None):
    """rock sheet: f(U, V) -> points; pushed along its normal by broken granite"""
    U, V_ = np.meshgrid(us, vs); P = np.stack(f(U, V_), -1).astype(float); du = np.gradient(P, axis=1); dv = np.gradient(P, axis=0); N_ = np.cross(du, dv); N_ /= np.linalg.norm(N_, axis=-1, keepdims=True) + 1e-9; a = amp(U, V_)[..., None] if callable(amp) else amp; P = P + N_ * quebra(P, fr, s)[..., None] * a if ruido else P; P = pos(P) if pos else P; I = np.arange(U.size).reshape(U.shape); F = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1)
    if mask is not None: F = F[mask((U[:-1, :-1] + U[1:, 1:]) / 2, (V_[:-1, :-1] + V_[1:, 1:]) / 2)]
    o = malha(nome, P.reshape(-1, 3), F.reshape(-1, 4), m, liso=True, pai=pai)
    try: o.data.set_sharp_from_angle(angle=math.radians(50))
    except Exception: pass
    return o
def pinheiros(P, h, seed=1, pal=('#2F5A3C', '#3E6E44', '#274C38', '#4E7E4A'), nome='pinheiros', aberto=1.):
    """conifers, one mesh: P (n,3) foot, h (n,) height"""
    r = rg(seed); V = []; F = []; C = []; k = 0; P = np.asarray(P, float); h = np.asarray(h, float); tr = np.array(lin('#6A4A3A'))
    for p, H_ in zip(P, h):
        cor = np.array(lin(pal[r.integers(len(pal))])) * r.uniform(.8, 1.2); n = 11; a0 = r.uniform(0, 6)
        a = np.linspace(0, 6.283, 6, endpoint=False); V += [(p[0] + .035 * H_ * math.cos(x), p[1] + .035 * H_ * math.sin(x), p[2] + z * H_ * .3) for z in (0, 1) for x in a]; F += [(k + i, k + (i + 1) % 6, k + 6 + (i + 1) % 6, k + 6 + i) for i in range(6)]; C += [tr] * 12; k += 12
        for j in range(6):
            z0 = H_ * (.14 + .135 * j); R = H_ * .225 * aberto * (1 - j * .150) * r.uniform(.9, 1.1); z1 = z0 + H_ * (.30 - .012 * j); m = n * 2; aa = a0 + j + np.arange(m) * math.pi / n; rr = R * np.where(np.arange(m) % 2 == 0, 1.12, .70) * r.uniform(.88, 1.12, m); zz_ = z0 - H_ * .035 * (np.arange(m) % 2 == 0); V += [(p[0] + x * math.cos(b), p[1] + x * math.sin(b), p[2] + z) for x, b, z in zip(rr, aa, zz_)] + [(p[0], p[1], p[2] + z1), (p[0], p[1], p[2] + z0 + H_ * .03)]
            F += [(k + i, k + (i + 1) % m, k + m, k + m) for i in range(m)] + [(k + (i + 1) % m, k + i, k + m + 1, k + m + 1) for i in range(m)]; C += [cor * (.80 + .10 * j)] * m + [cor * (1.15 + .08 * j), cor * .5]; k += m + 2
    F = [tuple(dict.fromkeys(f)) for f in F]; return malha(nome, V, F, mat('folha_pin', rug=.95, esp=.1, atrib='cor'), cor=np.array(C))
def encosta_m(x, y):
    """ground in front of and round the mountain (world height)"""
    return -34 + 14 * np.clip((y + 40) / 30, 0, 1) ** 1.4 + 1.6 * np.sin(x * .09 + 1) * np.cos(y * .07) + 5 * np.clip((np.abs(x) - 45) / 60, 0, 1.6)
def monte(giro=40, ceu_=True, fenda=True, pinhos=True, mais=None, m=None, mf=None, res=1., cabs=('washington', 'jefferson', 'roosevelt', 'lincoln'), porta_=True, verde_=False):
    """the whole mountain. The heads look to -y; the canyon with the doorway is behind the last one"""
    if ceu_: ceu(giro, .62)
    [PAIS.serra(c, d, h, -178, 178, k, z=-60) for d, h, c, k in ((1500, 130, '#7E9CC4', 3), (900, 80, '#6A92A8', 9))]; m = m or granito(neb=NEB); mats_ = m
    PF = np.array([(-50., -44.), (-36., -31.), (-26., -24.), (-13., -18.), (-7.5, -11.), (-1.5, -5.), (1.8, 1.), (4.6, 5.4), (8., 8.4), (12.5, 8.8), (16.5, 7.4), (18.5, 1.), (19.5, -4.), (22., -5.)]); L = np.r_[0, np.cumsum(np.hypot(*np.diff(PF, axis=0).T))]; L /= L[-1]
    def f(U, V_): y = np.interp(V_, L, PF[:, 0]); z = np.interp(V_, L, PF[:, 1]); b = np.clip((np.abs(U) - 30) / 26, 0, 1); z = z - 9 * b ** 2 * (z > -20) + 1.4 * np.sin(U * .17 + 1) * (z > 0) - 3.2 * np.exp(-((U + 13.5) / 3.) ** 2) * (z > 2) - 2.2 * np.exp(-((U - 12.6) / 2.6) ** 2) * (z > 2); w = np.exp(-((U - 21) / 9.5) ** 4) * np.clip((y - 6.2) / 2.4, 0, 1); z = z * (1 - w) - 4.7 * w; y = y + 6 * b ** 1.5 + 2.6 * np.exp(-((U - 6) / 7.) ** 2) * (z > -6); return U, y, z
    folha_r('monte', f, np.linspace(-74, 74, int(420 * res)), np.linspace(0, 1, int(300 * res)), m, 2.1, .11, 3)
    for k in cabs: p, r_, t = CAB[k]; cabeca_p(k, p, r_, t, m=mf)
    if fenda:   # far wall of the canyon
        PG = np.array([(20.5, -6.), (23.6, -5.4), (24., 5.), (25.2, 10.5), (28., 12.4), (40., 11.), (70., -8.)]); LG = np.r_[0, np.cumsum(np.hypot(*np.diff(PG, axis=0).T))]; LG /= LG[-1]
        folha_r('fundo_r', lambda U, V_: (U, np.interp(V_, LG, PG[:, 0]) + 3 * np.sin(U * .08), np.interp(V_, LG, PG[:, 1]) + 2 * np.sin(U * .21 + 2)), np.linspace(-60, 74, int(240 * res)), np.linspace(0, 1, int(130 * res)), m, 1.7, .13, 9)
        folha_r('leito', lambda U, V_: (U, V_, -4.72 + .05 * np.sin(U)), np.linspace(4, 38, 90), np.linspace(11, 22.5, 50), m, .12, .5, 21)
        if porta_: porta_r(pai=vazio('porta', PORTA), ceu_=False, lados=False, chao_=False, laje_=False, m=m)
    r = rg(5); n = 620; x = r.uniform(-52, 52, n); y = r.uniform(-35, -14, n); z = np.interp(y, PF[:7, 0], PF[:7, 1]); t = r.uniform(.25, 1.0, n) * (1 + (r.random(n) < .08)); o = pedras('pedra_t', np.c_[x, y, z - .9 * t - .5], t, 5, 1, pal=['#C9C0B6', '#D6CEC4', '#AFA6A0', '#DED6CC', '#BFB0A4'], ach=(.6, 1.), irr=(.75, .5))
    X_ = lambda u, a, b, c, k: np.where(u < 0, c - np.abs(u) ** 1.7 * (c - a), c + np.abs(u) ** 1.7 * (b - c)); terreno(lambda X, Y: encosta_m(X, Y), (-420, 520, -190, 260), (150, 150), (0, -60), ('#4A5E34', '#5E7440', '#7A8A50', '#8E8A62'))
    if pinhos:
        r = rg(12); n = 520; x = 46 + 190 * r.random(n) ** 1.5; y = r.uniform(-90, 150, n); pinheiros(np.c_[x, y, encosta_m(x, y) - .5], r.uniform(6, 13, n), 12)
        r = rg(8); n = 420; x = r.uniform(-85, 85, n); y = r.uniform(-62, -20, n); ok = (y < -31 - 4 * np.cos(x * .06)) | (np.abs(x) > 44); x, y = x[ok], y[ok]; pinheiros(np.c_[x, y, encosta_m(x, y) - .5], r.uniform(4.5, 9.5, len(x)), 8); xs = r.uniform(-74, 74, 70); xs = xs[(np.abs(xs) > 33)]; pinheiros(np.c_[xs, np.full(len(xs), 11.), 7.4 - 9 * np.clip((np.abs(xs) - 30) / 26, 0, 1) ** 2], r.uniform(2.6, 5.5, len(xs)), 9)
# ---------------------------------------------------------------- the canyon wall with the doorway (origin = middle of the threshold, lens at y < 0)
PW, PH, PC = 3.3, 5.4, 21.                                        # doorway width, height, tunnel length
def boca(Z): return PW / 2 + .10 * np.sin(Z * 2.1) + .07 * np.sin(Z * 5.3 + 1)
def tunel_w(y): return 1.13 + .35 * np.clip(y / 5, 0, 1) - .75 * np.clip((y - 7) / (PC - 7), 0, 1) ** 1.3
def rocha_dentro(nome='granito_d'): return granito(nome, ('#8E8590', '#B4AAAE', '#D8CEC8'), 2.2, '#5A5264', mancha='#A88474', forca=.9, racha=.10)
def tunel(furos=True, pai=None):
    """rough tunnel that gets narrow at the end, rows of dynamite holes in the walls"""
    m = rocha_dentro(); w = lambda y: PW / 2 * tunel_w(y); h = lambda y: PH * (1 - .55 * np.clip((y - 6) / (PC - 6), 0, 1))
    def f(U, V_): a = V_ * 4.; x = np.where(a < 1, -1, np.where(a < 2, -1 + 2 * (a - 1), np.where(a < 3, 1, 1 - 2 * (a - 3)))); z = np.where(a < 1, a, np.where(a < 2, 1., np.where(a < 3, 3 - a, 0.))); return x * w(U), U, z * h(U)
    tu = folha_r('tunel', f, np.linspace(-.02, PC, 230), np.linspace(0, 1, 180), m, lambda U, V_: .30 * np.clip((U - .7) / 1.6, .1, 1) * np.where(V_ > .75, .28, 1), .8, 4, pai=pai)
    fi = folha_r('fim', lambda U, V_: (U * w(PC) * 1.3, np.full_like(U, PC - .15), V_ * h(PC) * 1.25), np.linspace(1, -1, 50), np.linspace(-.1, 1, 60), m, .45, .9, 6, pai=pai)
    es = mat('fora_t', '#1C1822', rug=1., esp=0.); [caixa('fora_t', d, p, es, bis=0, pai=pai) for d, p in [((.1, PC, 8), (-3.1, PC / 2 + 1.6, 3)), ((.1, PC, 8), (3.1, PC / 2 + 1.6, 3)), ((6.3, PC, .1), (0, PC / 2 + .6, -.75)), ((6.3, PC, .1), (0, PC / 2 + 1.6, 6.6)), ((6.3, .1, 8), (0, PC + 1, 3)), ((.06, 1.9, 6.4), (-2.25, 1.15, 2.7)), ((.06, 1.9, 6.4), (2.25, 1.15, 2.7)), ((4.5, 1.9, .06), (0, 1.15, 5.95))]]
    if not furos: return
    if furos:
        from mathutils.bvhtree import BVHTree
        pr = mat('furo_t', '#15101A', rug=1., esp=0.); r = rg(3); bv = [BVHTree.FromPolygons([tuple(x.co) for x in o.data.vertices], [tuple(q.vertices) for q in o.data.polygons]) for o in (tu, fi)]
        def furo(o, d, k, raio):
            h_ = bv[k].ray_cast(Vector(o), Vector(d))
            if h_[0] is None: return
            n = h_[1] if h_[1].dot(Vector(d)) < 0 else -h_[1]; n = (n * .4 - Vector(d) * .6).normalized(); c = cil('furo_t', raio, .012, tuple(h_[0] + n * .012), pr, n=16); c.rotation_mode = 'QUATERNION'; c.rotation_quaternion = n.to_track_quat('Z', 'Y')
        for s in (-1, 1):
            for j, z in enumerate((.75, 1.45, 2.15, 2.85, 3.55)):
                for i, y in enumerate(np.arange(1.5 + .3 * (j % 2), PC - .5, .62)):
                    if z < h(y) - .3: furo((0, y + r.uniform(-.06, .06), z + r.uniform(-.06, .06)), (s, 0, 0), 0, .062)
        for i, x in enumerate(np.linspace(-.6, .6, 4)):
            for j, z in enumerate((.55, 1.05, 1.55, 2.0)): furo((x + .05 * (j % 2), PC - 2.5, z), (0, 1, 0), 1, .055)
    r = rg(6); pedras('pedra_e', np.c_[r.uniform(-1.6, 1.6, 90) * np.interp(r.uniform(2, PC, 90), [2, PC], [1, .5]), r.uniform(2.4, PC - .4, 90), np.zeros(90)], r.uniform(.04, .16, 90), 6, 1, pal=['#A89EA2', '#8E8590', '#C4BAB8'])
def laje(p=(0, 1.15, 0), abre=None, q0=0, q1=1, d=1.25):
    """thick polished granite lid"""
    s = No('laje_p') if 'laje_p' not in bpy.data.materials else None
    if s: v_ = s.tc.outputs['Object']; a = s.ru(v_, 26., 4, .8); b = s.ru(v_, 3., 4, .6); c = s.mi(s.fx(a, .40, .62), '#5E5866', '#B9AEB0'); c = s.mi(s.fx(b, .5, .7, 0, .5), c, '#E2C8BC'); m = s.fim(c, .28, .6)
    else: m = bpy.data.materials['laje_p']
    v = vazio('laje', p); caixa('laje', (d, d, .20), (0, 0, .10), m, bis=.03, pai=v); caixa('borda', (d + .16, d + .16, .05), (0, 0, .015), mat('laton', '#C8963E', rug=.35, met=.6, esp=.7), bis=.012, pai=v)
    if abre: v.rotation_mode = 'XYZ'; [(setattr(v, 'location', tuple(np.array(p) + abre(q)[0])), setattr(v, 'rotation_euler', abre(q)[1]), v.keyframe_insert('location', frame=q), v.keyframe_insert('rotation_euler', frame=q)) for q in range(q0 - 2, q1 + 3)]; reta(v)
    return v
def porta_r(q0=0, q1=1, aberta=True, tampa=None, lados=True, giro=70, forca=.62, tunel_=True, ceu_=True, laje_=True, chao_=True, pai=None, m=None):
    """rock wall of the hidden canyon. aberta=False: no doorway yet; tampa(q) hides the plug at the blast"""
    if ceu_: ceu(giro, forca)
    m = m or granito('granito_p', ('#A79C98', '#CDC3BA', '#EEE6DC'), 1.6)
    def f(U, V_): a = np.abs(U); e = np.clip((4.5 - a) / (4.5 - PW / 2), 0, 1) * (V_ < PH + 1); U = np.sign(U) * np.where(a < PW / 2, a * boca(V_) / (PW / 2), a + e * (boca(V_) - PW / 2)); return U, .30 * np.clip(np.abs(U) - 2, 0, 9) ** .7 + .015 * U ** 2 + .35 * np.clip(V_ - 9.5, 0, 9) ** 1.6 * .5, V_ + .9 * np.sin(U * .7 + 1) * np.clip(V_ - 8, 0, 3) / 3
    us = np.r_[np.linspace(-13, -PW / 2, 150), np.linspace(-PW / 2, PW / 2, 44)[1:-1], np.linspace(PW / 2, 13, 150)]; vs = np.unique(np.r_[np.linspace(-.6, PH, 100), np.linspace(PH, 15, 130)]); am = lambda U, V_: .55 * np.clip(np.maximum(np.abs(U) - PW / 2 - .02, V_ - PH) / .55, .12, 1)
    dentro = lambda U, V_: (np.abs(U) < PW / 2) & (V_ < PH); folha_r('parede_p', f, us, vs, m, am, .30, 7, mask=lambda U, V_: ~dentro(U, V_), pai=pai, pos=lambda P: np.concatenate([P[..., :1], np.where((np.abs(P[..., :1]) < 3.4) & (P[..., 2:] < 7.2), np.minimum(P[..., 1:2], .12), P[..., 1:2]), P[..., 2:]], -1))
    if tampa is not None or not aberta:
        o = folha_r('tampa', f, np.linspace(-PW / 2 - .1, PW / 2 + .1, 90), np.linspace(-.3, PH + .15, 120), m, .35, .45, 8)
        if tampa: chaves(o, 'location', [(q, (0, 0 if tampa(q) else 60, 0)) for q in range(q0 - 2, q1 + 3)], modo='CONSTANT')
    if tunel_: tunel(pai is None, pai)
    if lados:   # the backs of the heads: smooth rock on both sides of the lens
        for s in (-1, 1): folha_r('lado', lambda U, V_, s=s: (s * (5.6 + .9 * np.sin(V_ * .5 + s) - .10 * V_ + .16 * np.abs(U + 6)), U, V_), np.linspace(-20, 2, 120) if s < 0 else np.linspace(2, -20, 120), np.linspace(-.6, 3.6 if s < 0 else 14, 40 if s < 0 else 90), m, .7, .26, 11 + s)
    if chao_: folha_r('chao_p', lambda U, V_: (U, V_, .02 * np.sin(U * 1.7) - .02 + .10 * np.clip(np.abs(U) - 1.8, 0, 3)), np.linspace(-9, 9, 130), np.linspace(-22, .5, 170), granito('granito_c', ('#A09488', '#C4B8A8', '#DDD2C2'), 2.6, '#7A6E6A', racha=.10), .16, .8, 13); r = rg(2); n = 260; x = r.uniform(-6, 6, n); y = r.uniform(-14, .2, n); ok = np.abs(x) > 1.35; pedras('pedra_c', np.c_[x[ok], y[ok], .08 * np.clip(np.abs(x[ok]) - 1.8, 0, 3)], (r.uniform(.03, .32, n) * np.clip(np.abs(x) / 3.4, .4, 1.4))[ok], 3, 1, pal=['#C9C0B6', '#DDD5CB', '#AFA6A0', '#E8E1D8', '#B8A294'], irr=(.5, .3)); tufos((-5, -1.8, -9, 0), 34, 5); tufos((1.8, 5, -9, 0), 34, 7)
    if laje_: laje()
# ---------------------------------------------------------------- under the lid (cut open, cut face y = 0)
TIT = lambda: mat('titanio', '#A9B8CC', rug=.30, met=.55, esp=.8)
TECA = lambda: mtex('teca', 'tabuado9', (1.6, 1.6), alt='tabuado9_alt', fb=.35, rug=.5, esp=.4, tinta='#D88A4A', cor_mul=1.7)
def cofre_t(q0, q1, lid, tit, teca, sobe):
    """ground cut open. lid(q), tit(q), teca(q) 0..1 = how open each cover is, sobe(q) = height of the white plate"""
    ceu(70, .62); m = granito('granito_t', ('#8E8488', '#B4A9A6', '#D8CCC2'), 2.4, '#5E5662', forca=.9, racha=.12); W2 = .80; D_ = 1.75
    def f(nome, x0, x1, z0, z1, y=0.): folha_r(nome, lambda U, V_: (U, np.full_like(U, y), V_), np.linspace(x0, x1, max(8, int((x1 - x0) * 34))), np.linspace(z0, z1, max(8, int((z1 - z0) * 34))), m, .05, 1.6, 5)
    f('ce', -5, -W2, -7, 0); f('cd', W2, 5, -7, 0); f('cb', -W2, W2, -7, -D_); caixa('sob', (16, 9, .1), (0, 6, -.12), m, bis=0) if False else [caixa('sob', (5.6, 1.6, .1), (x_, .8, -.10), m, bis=0) for x_ in (-W2 - 2.85, W2 + 2.85)]; caixa('sob', (14, 8, .1), (0, 5.55, -.10), m, bis=0); [caixa('pf', (.06, 1.5, D_), (s * (W2 + .03), .75, -D_ / 2), m, bis=0) for s in (-1, 1)]; caixa('ff', (2 * W2, .06, D_), (0, 1.5, -D_ / 2), m, bis=0); caixa('fb', (2 * W2, 1.5, .06), (0, .75, -D_ - .03), m, bis=0)
    folha_r('topo', lambda U, V_: (U, V_, 0 * U), np.linspace(-6, 6, 150), np.linspace(1.5, 9, 90), m, .10, .9, 6); [folha_r('topo', lambda U, V_: (U, V_, 0 * U), np.linspace(a, b, 60), np.linspace(0, 1.5, 24), m, .03, 1.2, 6) for a, b in ((-6, -W2), (W2, 6))]
    folha_r('atras', lambda U, V_: (U, 6 + .03 * U ** 2, V_), np.linspace(-9, 9, 160), np.linspace(-.5, 9, 110), m, .5, .3, 9)
    v = laje((0, .78, 0), lambda q: ((1.9 * lid(q), 0, .22 * math.sin(math.pi * min(1, lid(q)))), (0, .10 * math.sin(math.pi * lid(q)), 0)), q0, q1, 1.72)
    t = TIT(); a, b = 1.16, .98; z = -D_ + .02; esp = .05; [caixa('tt', d, p, t, bis=.012) for d, p in (((a, .95, esp), (0, .75, z + esp / 2)), ((esp, .95, b), (-a / 2, .75, z + b / 2)), ((esp, .95, b), (a / 2, .75, z + b / 2)), ((a, esp, b), (0, 1.22, z + b / 2)), ((a, esp, b * .60), (0, .28, z + b * .30)))]; [cil('reb', .022, .03, (x, .25, z + zz_), mat('reb', '#E6EEF8', rug=.3, met=.5), (math.pi / 2, 0, 0), 12) for x in np.linspace(-.5, .5, 7) for zz_ in (.05, .54)]
    def dobra(o, g): chaves(o, 'rotation_euler', [(q, (g(q), 0, 0)) for q in range(q0 - 2, q1 + 3)])
    e = vazio('tl', (0, 1.24, z + b + .02)); caixa('tla', (a + .05, 1.0, .05), (0, -.49, .02), t, bis=.014, pai=e); [cil('par', .03, .03, (x, y, .055), mat('reb', '#E6EEF8', rug=.3, met=.5), n=12, pai=e) for x in (-.5, 0, .5) for y in (-.08, -.90)]; dobra(e, lambda q: -1.75 * tit(q))
    w = TECA(); a2, b2 = .84, .62; [caixa('wd', d, p, w, bis=.012, eixo=0) for d, p in (((a2, .66, .05), (0, .76, z + .08)), ((.05, .66, b2), (-a2 / 2, .76, z + .06 + b2 / 2)), ((.05, .66, b2), (a2 / 2, .76, z + .06 + b2 / 2)), ((a2, .05, b2), (0, 1.08, z + .06 + b2 / 2)), ((a2, .05, b2 * .8), (0, .44, z + .06 + b2 * .4)))]; g = vazio('wl', (0, 1.10, z + .08 + b2)); caixa('wla', (a2 + .05, .70, .045), (0, -.34, .02), w, bis=.012, pai=g, eixo=0); dobra(g, lambda q: -1.8 * teca(q))
    br = mat('esmalte', '#FFFDF6', rug=.35, esp=.4); [caixa('pl', (.62, .02, .44), (0, .58 + i * .055, z + .32), br, (.0, 0, 0), bis=.004) for i in range(8)]
    p = vazio('chapa'); caixa('ch', (.62, .03, .46), (0, 0, 0), br, bis=.006, pai=p); chaves(p, 'location', [(q, (0, .55 - .25 * lisa(sobe(q)), z + .34 + sobe(q))) for q in range(q0 - 2, q1 + 3)])
    L = luz((0, .55, z + .55), 0, '#FFE9A8', .12).data
    for q in range(q0 - 2, q1 + 3): L.energy = 16 * teca(q); L.keyframe_insert('energy', frame=q)
    luz((0, -1.6, -.6), 60, '#FFF2DE', .8); return v
# ---------------------------------------------------------------- ranger's porch in front of the forest
def pinhal(area, n, seed, h=(5, 9), z=0.): r = rg(seed); pinheiros(np.c_[r.uniform(area[0], area[1], n), r.uniform(area[2], area[3], n), np.full(n, z)], r.uniform(*h, n), seed)
def varanda(giro=60, mesa_=True, longe_=True):
    """wooden porch: floor, rail, log wall on the left, checked tablecloth; the carved mountain far away"""
    ceu(giro, .62); f = lambda X, Y: -.55 + .10 * np.sin(X * .3) * np.cos(Y * .23) - np.clip((Y - 9) / 60, 0, 1) * 5; terreno(f, foco=(0, 6.)); longe(-6)
    if longe_:   # small copy of the mountain
        v = vazio('mini', (2.2, 58, 7.4)); v.scale = (.36,) * 3; m = granito('granito_m', ('#A59B94', '#CFC6BC', '#EFE8DE'), 1., neb=('#CFE2F2', 60, 600, .55))
        def g(U, V_): t = np.clip(V_, 0, 1); return U, -16 + 24 * t + .004 * U ** 2, -34 + 42 * np.sin(t * 1.57) - 11 * np.clip((np.abs(U) - 26) / 30, 0, 1) ** 1.4 + 1.5 * np.sin(U * .2)
        folha_r('mmini', g, np.linspace(-80, 80, 170), np.linspace(0, 1, 110), m, 2., .11, 3, pai=v); [cabeca_p(k, CAB[k][0], CAB[k][1], CAB[k][2], pai=v, m=m) for k in CAB]
    pinhal((-26, -6.5), 22, 3, (6, 11), -1) if False else pinhal((-30, -7, 12, 34), 34, 3, (6, 11), -1.2); pinhal((11, 34, 12, 34), 34, 4, (6, 11), -1.2); pinhal((-30, 34, 38, 50), 46, 5, (4.5, 7), -3.2); tufos((-7, 7, 3.6, 12), 220, 5, (.2, .5))
    w = mtex('var_p', 'dormente', (.9, .9), alt='dormente_alt', fb=.5, rug=.8, tinta='#E8BC8C', cor_mul=1.55); l = mtex('var_l', 'dormente', (1., 1.), alt='dormente_alt', fb=.6, rug=.85, tinta='#C88A54', cor_mul=1.45); [caixa('tabv', (11, .20, .05), (0, y, -.03), w, (0, 0, rg(int(y * 40) + 500).normal(0, .001)), eixo=0, bis=.008) for y in np.arange(-3.4, 2.7, .212)]
    for x in (-4.4, -2.2, 2.2, 4.4): cil('post', .09, 3.4, (x, 2.55, 1.6), l, n=14)
    for z in (.30, .92): tubo('corr', [(-4.6, 2.55, z), (4.6, 2.55, z)], .055, l, 12)
    [cil('bal', .035, .62, (x, 2.55, .61), l, n=10) for x in np.arange(-4.2, 4.3, .36)]; [cil('tora', .16, 6.2, (-3.3, y, z), l, (0, 0, 0) if False else (math.pi / 2, 0, 0), 16) for y in (.2,) for z in np.arange(.14, 3.4, .30)]; caixa('vig', (10, .2, .24), (0, 2.55, 3.25), l, eixo=0, bis=.03)
    JO.lampiao((-2.95, 1.5, 1.9), s=1.)
    if mesa_:
        caixa('tmesa', (1.9, .95, .06), (.05, .55, .76), w, eixo=0, bis=.012); [caixa('pmesa', (.09, .09, .74), (.05 + x * .82, .55 + y * .36, .37), l, bis=.012) for x in (-1, 1) for y in (-1, 1)]; s = No('xadrez_t'); X = s.sep(s.tc.outputs['Object']); q = lambda a: s.ma('GREATER_THAN', s.ma('FRACT', s.ma('MULTIPLY', a, 6.)), .5); c = s.mi(s.ma('MULTIPLY', s.ma('ADD', q(X[0]), q(X[1])), .5), '#FFF6EA', '#D8302E'); s.relevo(s.ru(s.tc.outputs['Object'], 40., 2), .2, .01); mt = s.fim(c, .95, .1); caixa('toa', (1.5, 1.0, .012), (.05, .55, .797), mt, bis=0); caixa('toaf', (1.5, .012, .26), (.05, .045, .67), mt, bis=0)
# ---------------------------------------------------------------- attic
def sotao_f(q0, q1):
    """attic with roof beams, round window, trunk, boxes"""
    mundo('ceu4_por', amb='#8A86B8', forca=.30, chao='#9A7A70'); w = mtex('sot_p', 'dormente', (.8, .8), alt='dormente_alt', fb=.5, rug=.8, tinta='#C8A078', cor_mul=1.45); l = mtex('sot_l', 'dormente', (1, 1), alt='dormente_alt', fb=.6, rug=.85, tinta='#9A6A44', cor_mul=1.4); [caixa('ts', (9, .22, .05), (0, y, -.03), w, eixo=0, bis=.008) for y in np.arange(-3.2, 4, .232)]
    for s in (-1, 1):
        for i in range(22): t = (i + .5) / 22; caixa('tt', (.23, 9, .04), (s * (3.6 - 3.5 * t), .6, 4.1 * t - .1), w, (0, s * .86, 0), eixo=1, bis=.006)
        caixa('cume', (.5, 9, .3), (0, .6, 4.05), l, bis=.02) if s > 0 else None
        for y in (-1.2, .9, 3.0): tubo('cai', [(s * 3.45, y, 0), (s * .02, y, 3.95)], .085, l, 10)
    [caixa('tf', (.24, .05, 4.4), (x, 4.0, 2.), w, eixo=2, bis=.006) for x in np.arange(-3.6, 3.7, .25)]; [caixa('tr', (3.2, .12, .14), (0, y, 2.72), l, eixo=0, bis=.02) for y in (.9, 3.0)]; v = vazio('jan', (0, 3.93, 1.95)); cil('jv', .52, .03, (0, 0, 0), mat('jv', '#FFE7B0', emi=2.2), (math.pi / 2, 0, 0), 40, pai=v); JO.anel(.55, .06, (0, -.03, 0), l, (math.pi / 2, 0, 0), v); [tubo('jc', [a, b], .028, l, 8, v) for a, b in (((-.52, -.04, 0), (.52, -.04, 0)), ((0, -.04, -.52), (0, -.04, .52)))]
    INT.bau((-1.75, 2.2, 0), .35); [N.caixote(p, d, r_) for p, d, r_ in (((1.75, 2.5, 0), (.9, .6, .6), -.2), ((1.95, 2.4, .60), (.6, .45, .42), .25), ((2.25, 1.2, 0), (.6, .5, .5), .5))]; luz((0, 3.2, 1.95), 60, '#FFD9A0', .3); luz((1.6, -1.6, 2.4), 95, '#FFE4C0', .6); luz((-1.9, -1.2, 1.6), 30, '#A8B4FF', .6)
