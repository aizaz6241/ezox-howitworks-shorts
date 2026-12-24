# navio3d.py : steamships with a sharp or a round-nosed bow, moving sea, dry dock, harbour, boiler room, scrap yard, container ship, sea cut open
from aviao3d import *
from aviao3d import _liso
from carro3d import _loft
from navio_medidas import *
import natureza as NA, industria as IND, paris as PA, interior as INT
from plano import CLIPES
Q_ = lambda c: CLIPES[c]['q']
MAD = lambda t='#C8A276': mtex('mad' + t, 'tabuado9', (.8, .8), alt='tabuado9_alt', fb=.6, rug=.8, tinta=t, cor_mul=1.7)
PAU = lambda: mtex('pau_l', 'dormente', (1, 1), alt='dormente_alt', rug=.9, tinta='#B8865A', cor_mul=1.2)
VERMF = '#B5402E'; NARIZ = '#EE2A1E'
# ---------------------------------------------------------------- ships
def mat_chapa(nome, cor, suja='#6A4030', rug=.42, forca=.55):
    """painted steel plates: seams, rivet lines, rust that runs down"""
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); v = s.tc.outputs['Object']; X = s.sep(v); n = s.ru(v, (.9, .9, .35), 5, .6); f = s.ru(v, 9., 4, .7); esc = s.ru(v, (1.6, 1.6, .16), 4, .65); c = s.mi(s.fx(n, .3, .7), cor, tuple_mul(cor, .86)); c = s.mi(s.fx(esc, .60, .78, 0, forca), c, suja)
    fr = lambda a, p, l: s.fx(s.ma('ABSOLUTE', s.ma('SUBTRACT', s.ma('FRACT', s.ma('DIVIDE', a, p)), .5)), .5 - l / p, .5 - l / p * .3)
    h = fr(X[2], 1.05, .035); w = fr(s.ma('ADD', X[0], s.ma('MULTIPLY', s.ma('FLOOR', s.ma('DIVIDE', X[2], 1.05)), 1.3)), 2.7, .035); j = s.ma('MAXIMUM', h, w); c = s.mi(s.ma('MULTIPLY', j, .45), c, tuple_mul(cor, .5)); s.relevo(s.ma('ADD', s.ma('MULTIPLY', j, 1.), s.ma('MULTIPLY', f, .12)), .55, .03); s.b.inputs['Coat Weight'].default_value = .2; return s.fim(c, rug, .45)
def tuple_mul(h, k): h = h.lstrip('#'); return '#%02X%02X%02X' % tuple(int(min(255, int(h[i:i + 2], 16) * k)) for i in (0, 2, 4))
def casca(pai, cor, faca=True, faixa='#F4EEDF', fundo=VERMF, x0=None, x1=None, ns=74, nome='casca'):
    """hull skin between x0 and x1 (None = whole ship)"""
    zs = np.r_[np.linspace(-DN, -.55, 12), -.1, .12, .15, .38, .41]; nz2 = 9; t = np.linspace(0, 1, ns); t = 1 - (1 - t) ** 1.5; V = []; k = len(zs) + nz2
    m = [mat_chapa('casco_f' + fundo, fundo, '#7A3A2A', .5), mat('casco_x' + faixa, faixa, rug=.45, esp=.4), mat_chapa('casco_c' + cor, cor)]
    for sd in (-1, 1):
        for u in t:
            for i in range(k):
                z = zs[i] if i < len(zs) else None; a, b = (popa(z or 0), proa(z or 0, faca)); 
                if z is None: q = (i - len(zs) + 1) / nz2; x_ = popa(4) + (proa(4, faca) - popa(4)) * u; z = .41 + (float(conves(x_)) - .41) * q; a, b = popa(z), proa(z, faca)
                a = max(a, x0) if x0 is not None else a; b = min(b, x1) if x1 is not None else b; x = float(a + (b - a) * u); V.append((x, sd * float(meia(x, z, faca)), float(z)))
    I = np.arange(2 * ns * k).reshape(2, ns, k); F = []; mi = []
    for s_ in (0, 1):
        A = I[s_]; f = np.stack([A[:-1, :-1], A[1:, :-1], A[1:, 1:], A[:-1, 1:]], -1); f = f if s_ == 0 else f[..., ::-1]; F.append(f.reshape(-1, 4)); lin_ = np.array([0 if zs[min(j + 1, len(zs) - 1)] <= .13 and j + 1 < len(zs) else 1 if j + 1 < len(zs) and zs[j + 1] <= .39 else 2 for j in range(k - 1)]); mi.append(np.tile(lin_, ns - 1))
    o = malha(nome, V, np.concatenate(F), None, liso=True, mi=np.concatenate(mi), pai=pai, mats=m); return o
def tampa_c(pai, faca, x0, x1, dz=-.55, cor='#C89A66'):
    xs = np.linspace(x0, x1, 60); V = [(x, sd * float(meia(x, float(conves(x)) + dz, faca)) * .995, float(conves(x)) + dz) for x in xs for sd in (-1, 1)]; uv = []; F = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(59)]; [uv.extend([(V[j][0], V[j][1]) for j in f]) for f in F]; return malha('conves', V, np.array(F), MAD(cor), uv, pai=pai)
def vigia(pai, x, z, faca, r=.24, lados=(-1, 1)):
    la = mat('latao_v', '#D8A848', rug=.35, met=.5, esp=.6); vd = mat('vidro_v', '#1E3246', rug=.12, esp=.9)
    for sd in lados:
        y = float(meia(x, z, faca)); g = (float(meia(x + .1, z, faca)) - float(meia(x - .1, z, faca))) / .2; a = math.atan2(-g, 1.) ; v = vazio('vig', (x, sd * (y + .01), z), pai); v.rotation_euler = (0, 0, (math.pi if sd > 0 else 0) + (a if sd < 0 else -a) * -1); torno('vr', [(r * .72, -.03), (r * .78, .05), (r, .05), (r * 1.05, -.03)], (0, 0, 0), la, (math.pi / 2, 0, 0), 20, pai=v); cil('vv', r * .76, .03, (0, 0, 0), vd, (math.pi / 2, 0, 0), 20, pai=v)
def manga_ar(p, pai, cor, s=1.):
    """cowl vent"""
    m = mat('mangac' + cor, cor, rug=.45, esp=.5); d = mat('mangad', '#D8402E', rug=.6); v = vazio('man', p, pai); v.scale = (s,) * 3; cil('mt', .20, 1.0, (0, 0, .5), m, n=18, pai=v); varrido('mc', [(0, 0, .20, .20), (.12, .10, .22, .22), (.30, .22, .30, .30), (.46, .24, .40, .40)], m, 16, 20, v).location = (0, 0, .92); cil('mi', .37, .02, (.44, 0, 1.17), d, (0, math.pi / 2, 0), 20, pai=v)
def chamine(p, pai, r, h, cor, topo, faixa=None, incl=.10):
    v = vazio('cham', p, pai); v.rotation_euler = (0, -incl, 0); m = mat('cham' + cor, cor, rug=.45, esp=.45); t = mat('chamt' + topo, topo, rug=.6); torno('ch', [(r * 1.08, 0), (r * 1.08, .25), (r, .3), (r, h * .74)], (0, 0, 0), m, n=36, pai=v); torno('ct', [(r, h * .74), (r, h), (r * 1.07, h), (r * 1.07, h + .14), (r * .9, h + .14), (r * .88, h * .8)], (0, 0, 0), t, n=36, pai=v); cil('cd', r * .88, .02, (0, 0, h * .84), mat('breu', '#0E0C12', rug=1., esp=0.), n=30, pai=v)
    if faixa: [cil('cf', r * 1.02, .42, (0, 0, h * z), mat('chamf' + c, c, rug=.45, esp=.45), n=36, pai=v) for z, c in faixa]
    [tubo('ca', [(0, 0, h * .8), (math.cos(a) * 2.4, math.sin(a) * 2.4, .1)], .018, mat('cabo', '#3A3640', rug=.6), 5, v) for a in (.8, 2.3, 4., 5.5)]; return v
def bote_s(p, pai, cor='#FFFFFF'): v = bote(p, 0, pai, '#F2EEE4'); v.scale = (.9, .8, 1.); caixa('lona_b', (2.2, .8, .16), (0, 0, .50), mat('lonab', '#C8B894', rug=.9), pai=v, bis=.07); return v
def navio_v(p=(0, 0, 0), rot=0., s=1., tipo='faca', rosto=False, cortado=None, det=True):
    """steamship. tipo 'faca' = the Knife (sharp, black, two raked funnels) or 'nariz' = the Clown (teal, round bow, big red nose, one fat striped funnel)"""
    fc = tipo == 'faca'; v = vazio('navio', p); v.rotation_euler = (0, 0, rot); v.scale = (s,) * 3; cor = '#23242E' if fc else '#1F8E96'; br = mat('sup_b', '#F6F1E6', rug=.5, esp=.4); jn = mat('jan_n', '#22384E', rug=.12, esp=.9); md = MAD('#B8743C'); am = mat('mastro_a', '#E0A048', rug=.55); bk = mat('preto_n', '#2A2832', rug=.5, met=.2)
    casca(v, cor, fc, '#D8DCE6' if fc else '#FFE08A'); x0, x1 = -20.6, 21.2 if fc else 20.1; tampa_c(v, fc, x0, x1)
    # rail on top of the plating
    for sd in (-1, 1): X = np.linspace(-20.9, float(proa(5.9, fc)) - .02, 60); tubo('verd', [(x, sd * float(meia(x, float(conves(x)), fc)), float(conves(x)) + .03) for x in X], .075, mat('verdugo', '#C8803E' if fc else '#FFF3D0', rug=.5), 8, v)
    [vigia(v, x, 2.55, fc, .23) for x in np.arange(-15, 16.1, 2.1)]; [vigia(v, x, 1.35, fc, .17) for x in np.arange(-12, 11, 2.1)] if det else None
    # bridge house in the middle
    cx = 3.6 if fc else 4.6; zc = float(conves(cx)) - .55
    for i, (a, b, h, dx) in enumerate(((8.4, 5.6, 2.0, 0), (6.0, 4.8, 1.7, .3), (3.8, 5.4, 1.6, .9))):
        caixa('casa%d' % i, (a, b, h), (cx + dx, 0, zc + h / 2), br, pai=v, bis=.06); caixa('friso', (a + .35, b + .35, .10), (cx + dx, 0, zc + h), md, pai=v, bis=.03, eixo=0); [caixa('jn', (.05, .48, .5), (cx + dx + sx * (a / 2 + .005), y, zc + h * .62), jn, pai=v, bis=.015) for sx in (-1, 1) for y in np.arange(-b / 2 + .55, b / 2 - .4, .72)]; [caixa('jn', (.5, .05, .5), (x, sy * (b / 2 + .005), zc + h * .62), jn, pai=v, bis=.015) for sy in (-1, 1) for x in np.arange(cx + dx - a / 2 + .6, cx + dx + a / 2 - .4, .95)]
        [tubo('gr', [(cx + dx - a / 2, sy * (b / 2 + .1), zc + h + z), (cx + dx + a / 2 + .1, sy * (b / 2 + .1), zc + h + z)], .028, br, 6, v) for sy in (-1, 1) for z in (.35, .62)]; zc += h
    if fc: [chamine((x, 0, 3.4), v, .92, 6.6, '#23242E', '#D8DCE6', ((.60, '#D8DCE6'), (.50, '#C8302E')), .16) for x in (-3.2, -7.8)]
    else: chamine((-3.4, 0, 3.5), v, 1.45, 5.0, '#FFC83E', '#2A2832', ((.58, '#EE2A1E'), (.36, '#EE2A1E')), .05)
    for x, h in ((13.2, 9.5), (-14.5, 8.5)):
        z = float(conves(x)) - .5; cil('mas', .17, h, (x, 0, z + h / 2), am, r2=.09, pai=v, n=14); [tubo('est', [(x, 0, z + h * .93), (x + a, b, z + .3)], .02, bk, 5, v) for a, b in ((-1.4, 2.4), (-1.4, -2.4), (1.4, 2.2), (1.4, -2.2))]; tubo('pau', [(x, 0, z + 1.), (x - 3.2 * np.sign(x), 0, z + 5.)], .085, am, 8, v); caixa('esc', (2.6, 2.6, .55), (x - 2.6 * np.sign(x), 0, z + .3), md, pai=v, bis=.04); caixa('esl', (2.7, 2.7, .10), (x - 2.6 * np.sign(x), 0, z + .60), mat('lonab', '#C8B894', rug=.9), pai=v, bis=.03)
    caixa('ces', (.9, .9, 1.0), (13.2, 0, float(conves(13.2)) + 5.4), br, pai=v, bis=.1) if fc else None
    [bote_s((x, sy * 3.1, float(conves(x)) + .25), v) for x in (-1.8, -5.8, -9.8) for sy in (-1, 1)] if det else None
    [manga_ar((x, y, float(conves(x)) - .55), v, '#F6F1E6' if fc else '#FFF3D0', 1.1) for x, y in ((-10.6, .0), (9.4, 1.7), (9.4, -1.7))]
    # anchor
    for sd in ((-1, 1) if fc else (1,)):
        x = 16.4 if fc else 16.8; z = 3.6; y = sd * (float(meia(x, z, fc)) + .06); cil('esc_a', .34, .10, (x, y, z), bk, (math.pi / 2, 0, 0), 20, pai=v); g = [(x, y + sd * .10, z), (x, y + sd * .10, z - 1.0)]; tubo('anc', g, .075, bk, 8, v); tubo('anc2', [(x - .48, y + sd * .10, z - .62), (x - .30, y + sd * .10, z - .95), (x, y + sd * .10, z - 1.08), (x + .30, y + sd * .10, z - .95), (x + .48, y + sd * .10, z - .62)], .075, bk, 8, v)
    if fc: L_ = np.linspace(-4.1, 5.9, 24); tubo('gume', [(float(proa(z, True)) + .02, 0, z) for z in L_], .045, mat('gume', '#EDF2FA', rug=.18, met=.85, esp=.9), 8, v)
    else: nariz_v(v); rosto and rosto_v(v)
    helice_n(v); return v
def helice_n(v):
    la = mat('bronze', '#D8963E', rug=.3, met=.8, esp=.7); h = vazio('hel', (-18.6, 0, -2.5), v); torno('cub', [(.001, -.5), (.3, -.35), (.34, .2), (.2, .4), (.001, .45)], (0, 0, 0), la, (0, math.pi / 2, 0), 20, pai=h); [esfera('pa', (.10, .42, .85), (0, -1.05 * math.sin(a), 1.05 * math.cos(a)), la, h, 16, (a, .0, .5)) for a in (0, 1.571, 3.1416, 4.712)]; caixa('leme', (1.2, .22, 3.2), (-19.3, 0, -2.3), mat_chapa('casco_f' + VERMF, VERMF), pai=v, bis=.08); return h
def nariz_v(pai, p=(0, 0, 0), s=1.):
    """the nose: welded red steel bulb with seams and rivets"""
    v = vazio('nariz', p, pai); v.scale = (s,) * 3; R = NR; m = No('nariz_m') if 'nariz_m' not in bpy.data.materials else None
    if m: q = m.tc.outputs['Object']; n = m.ru(q, 1.1, 5, .6); f = m.ru(q, 14., 4, .7); c = m.mi(m.fx(n, .3, .7), '#F0281C', '#D81E18'); c = m.mi(m.fx(f, .66, .80, 0, .5), c, '#A81810'); m.relevo(f, .10, .01); m.b.inputs['Coat Weight'].default_value = .5; m.b.inputs['Coat Roughness'].default_value = .12; m.fim(c, .30, .6)
    mt = bpy.data.materials['nariz_m']; P = [(.45, -7.5), (.85, -5.2), (1.18, -3.2), (1.48, -1.5), (R, 0), (R * .97, .62), (R * .87, 1.18), (R * .70, 1.66), (R * .47, 2.02), (R * .22, 2.24), (.001, 2.30)]; o = torno('nz', P, (NX, 0, NZ), mt, (0, math.pi / 2, 0), 64, pai=v); so = mat('solda', '#9A1A14', rug=.5, met=.3, esp=.6); rb = mat('rebite', '#FF6A58', rug=.35, esp=.6)
    C = np.array(P); rr = lambda x: float(np.interp(x, C[:, 1], C[:, 0]))
    for x in (-1.5, .10, 1.25): JO.anel(rr(x) + .008, .030, (NX + x, 0, NZ), so, (0, math.pi / 2, 0), v, 60); [esfera('rb', .040, (NX + x + d, math.cos(a) * (rr(x + d) + .004), NZ + math.sin(a) * (rr(x + d) + .004)), rb, v, 8) for d in (-.17, .17) for a in np.linspace(0, 2 * np.pi, 30, endpoint=False)]
    for a in np.arange(6) * math.pi / 3 + .3: tubo('cos', [(NX + x, math.cos(a) * (rr(x) + .008), NZ + math.sin(a) * (rr(x) + .008)) for x in np.linspace(-1.5, 1.25, 14)], .024, so, 6, v)
    return v
def decal(pai, nome, fx, m, nu=26, nv=8, folga=.035, lado=-1, faca=False):
    """painted patch on the hull side: fx(u, v) -> (x, z), u and v from 0 to 1"""
    V = []
    for u in np.linspace(0, 1, nu):
        for w in np.linspace(0, 1, nv): x, z = fx(u, w); V.append((x, lado * (float(meia(x, z, faca)) + folga), z))
    I = np.arange(nu * nv).reshape(nu, nv); return malha(nome, V, np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4), m, liso=True, pai=pai)
def rosto_v(v, lado=-1, boca=True):
    """clown face painted on the right side of the bow (seen from -y when the ship points to +x)"""
    b = mat('tinta_b', '#FFFDF4', rug=.6, esp=.3); r = mat('tinta_r', '#F03A2A', rug=.55, esp=.3); k = mat('tinta_k', '#1A1622', rug=.6); az = mat('tinta_az', '#2E6EE0', rug=.6); D_ = lambda n, f, m, folga, **q: decal(v, n, f, m, folga=folga, lado=lado, **q)
    disco = lambda cx, cz, rx, rz: (lambda u, w: (cx + rx * w * math.cos(u * 2 * math.pi), cz + rz * w * math.sin(u * 2 * math.pi)))
    faixa = lambda x0, x1, zc, c, e, ex=.55: (lambda u, w: (x0 + (x1 - x0) * u, zc + c * (2 * u - 1) ** 2 + (w - .5) * e * (max(.0, 1 - (2 * u - 1) ** 2)) ** ex))
    D_('d_boca', faixa(11.2, 19.7, .95, 1.15, 1.75), b, .035, nv=10); D_('d_riso', faixa(12.2, 19.2, 1.0, 1.0, .85), r, .055); D_('d_linha', faixa(12.4, 19.0, 1.02, 1.0, .12), k, .075, nv=3)
    D_('d_olho', disco(16.3, 4.0, 1.25, 1.35), b, .035); D_('d_iris', disco(16.6, 3.9, .62, .72), az, .055); D_('d_pup', disco(16.75, 3.9, .34, .42), k, .075); D_('d_luz', disco(16.95, 4.15, .13, .15), b, .09); D_('d_sob', faixa(14.9, 17.8, 5.3, -.35, .36), k, .05, nv=4)
    D_('d_boch', disco(12.6, 2.8, .75, .62), mat('tinta_ro', '#FF9AA0', rug=.6), .045)
# ---------------------------------------------------------------- sea
ONDAS = ((.24, 15., .35, .0), (.15, 8.2, -.75, 1.3), (.085, 4.6, 1.15, 2.1), (.05, 2.7, .15, .7))
def mat_mar(nome, vel, q0, q1, navios=(), calmo=0., cores=('#0F5C7C', '#2A93AE', '#8FD6DC'), neb=None):
    """open sea. vel = (x, y) metres per frame that the water runs past; navios = [(ship empty, strength of the bow foam)]"""
    s = No(nome); v = s.tc.outputs['Object']
    def anda(e, det, rug, dist=0.):
        o = s.ru(v, e, det, rug, dist); i = s.mp.inputs['Location']
        for q in (q0 - 2, q1 + 2): i.default_value = (-vel[0] * e[0] * (q - q0), -vel[1] * e[1] * (q - q0), 0); i.keyframe_insert('default_value', frame=q)
        return o
    a = anda((.06, .05, .2), 4, .6); b = anda((.55, .8, .5), 5, .62, .4); f = anda((2.3, 3.1, 1.), 4, .65); X = s.sep(v); c = s.mi(s.fx(a, .34, .66), cores[0], cores[1]); alt = s.ma('ADD', X[2], s.ma('MULTIPLY', s.ma('SUBTRACT', b, .5), .55)); c = s.mi(s.fx(alt, .05, .42, 0, .55), c, cores[2]); c = s.mi(s.fx(s.ma('ADD', alt, s.ma('MULTIPLY', s.ma('SUBTRACT', f, .5), .5)), .36 + calmo, .48 + calmo, 0, .9), c, '#F4FCFC')
    for ob, forca in navios:
        t = s.n.new('ShaderNodeTexCoord'); t.object = ob; W = s.sep(t.outputs['Object']); d = s.ma('SUBTRACT', 20.4, W[0]); ay = s.ma('ABSOLUTE', W[1]); atr = s.fx(d, -.6, .8); meio = s.ma('MULTIPLY', s.fx(d, 0, 9.), 3.9); popa_ = s.fx(d, 38, 60, 1., .55); meio = s.ma('MULTIPLY', meio, popa_); r = s.ma('SUBTRACT', ay, meio); cola = s.fx(r, 1.7 * forca + .5, .1); braco = s.ma('SUBTRACT', ay, s.ma('ADD', .5, s.ma('MULTIPLY', d, .34))); larg = .5 * forca + .25; br = s.ma('MULTIPLY', s.fx(s.ma('ABSOLUTE', braco), 2.2 * larg, .3 * larg), s.fx(d, 46, 6, 0, 1)); esteira = s.ma('MULTIPLY', s.fx(d, 39.5, 42), s.ma('MULTIPLY', s.fx(ay, 4.2, 2.2), s.fx(d, 130, 50)))
        es = s.ma('MAXIMUM', s.ma('MAXIMUM', cola, s.ma('MULTIPLY', br, .85 * min(1, forca + .1))), esteira); e = s.ma('MULTIPLY', s.ma('MULTIPLY', es, atr), 1.); n = s.ma('ADD', s.ma('MULTIPLY', b, .5), s.ma('MULTIPLY', f, .5)); k = s.fx(s.ma('ADD', e, s.ma('MULTIPLY', s.ma('SUBTRACT', n, .5), 2.4)), .55, .85); c = s.mi(s.ma('MULTIPLY', k, .95), c, '#FAFFFE')
    s.relevo(s.ma('ADD', b, s.ma('MULTIPLY', f, .35)), .55, .16); m = s.fim(c, .17, .5, neb or ('#CFE4F2', 160, 1300, .72)); reta(m.node_tree); return m
def mar(q0, q1, vel=(0., 0.), amp=1., foco=(0, 0), navios=(), calmo=0., n=190, raio=1500., cores=None, z=0., neb=None):
    """moving sea: real waves near the lens (shape keys), flat far away"""
    u = np.linspace(-1, 1, n); e = np.sign(u) * (np.abs(u) * 34 + (np.abs(u) ** 6) * (raio - 34)); X, Y = np.meshgrid(foco[0] + e, foco[1] + e); X, Y = X.ravel(), Y.ravel(); I = np.arange(n * n).reshape(n, n); F_ = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); m = mat_mar('mar_m%d' % random.randint(0, 9 ** 6), vel, q0, q1, navios, calmo, neb=neb, **(dict(cores=cores) if cores else {})); V = np.c_[X, Y, np.zeros(n * n)]; o = malha('mar', V, F_, m, liso=True); o.location = (0, 0, z); r = np.maximum(np.abs(X - foco[0]), np.abs(Y - foco[1])); o.shape_key_add(name='b')
    for A, L_, d, f in ONDAS:
        k = 2 * np.pi / L_; kx, ky = k * math.cos(d), k * math.sin(d); w = math.sqrt(9.8 * k) / 30 * .8 + kx * vel[0] + ky * vel[1]; al = amp * A * np.clip((L_ * 5.5 - r) / (L_ * 2.5), 0, 1)
        for fn, g in ((np.sin, lambda q: math.cos(w * (q - q0))), (np.cos, lambda q: -math.sin(w * (q - q0)))):
            s = o.shape_key_add(name='k'); s.slider_min = -1; W_ = V.copy(); W_[:, 2] = al * fn(kx * X + ky * Y + f); s.data.foreach_set('co', W_.astype(np.float32).ravel()); [(setattr(s, 'value', g(q)), s.keyframe_insert('value', frame=q)) for q in range(q0 - 2, q1 + 3)]
    reta(o.data.shape_keys); return o
def espuma_m(nome, vel, q0, q1, cor='#8FDCE4'):
    s = No(nome); v = s.tc.outputs['UV']; n1 = s.ru(v, (.7, 2.2, 1), 5, .62, .6); m1 = s.mp; n2 = s.ru(v, (2.6, 5.5, 1), 4, .65); m2 = s.mp
    for m_, e in ((m1, .7), (m2, 2.6)):
        i = m_.inputs['Location']
        for q in (q0 - 2, q1 + 2): i.default_value = (-vel * e * (q - q0), 0, 0); i.keyframe_insert('default_value', frame=q)
    Y = s.sep(v); n = s.ma('ADD', s.ma('MULTIPLY', n1, .6), s.ma('MULTIPLY', n2, .4)); c = s.mi(s.fx(n1, .35, .62), '#1F86A4', cor); c = s.mi(s.fx(s.ma('ADD', n, s.ma('MULTIPLY', Y[1], .34)), .52, .66), c, '#FCFFFF'); s.relevo(n, .7, .12); s.b.inputs['Emission Color'].default_value = cor4('#CFF2F6'); s.b.inputs['Emission Strength'].default_value = .07; m = s.fim(c, .3, .45); reta(m.node_tree); return m
def onda_proa(v, h, q0, q1, faca=True, vel=.45, comp=15., abre=.22, cresce=None, nome='proa'):
    """wave that a bow pushes: a wall of water round the stem that runs back along both sides"""
    na, nt = 121, 18; V = []; UV = []; xp = float(proa(.2, faca)); r = rg(3)
    for i in range(na):
        s_ = 2 * i / (na - 1) - 1; a = abs(s_); sd = 1 if s_ > 0 else -1; d = a ** 1.7 * comp; x = xp - d; yh = float(meia(min(x, xp - .001), .3, faca)) * .97; fi = math.pi / 2 * (1 - math.exp(-(d / .55) ** 1.3)); fi = min(fi, math.pi / 2 - .16); nx, ny = math.cos(fi), math.sin(fi) * sd; H = h * (math.exp(-d * .17) * (1 + .12 * math.sin(d * 1.7 + sd)) * (.80 + .20 * min(1, d / 1.2))); w = .62 * h ** .75 + d * abre
        for j in range(nt):
            t = j / (nt - 1); k = t / .34; cr = math.sin(min(1, k) * math.pi / 2) ** .8 if k < 1 else (.5 + .5 * math.cos((t - .34) / .66 * math.pi)) ** 1.25; o = w * t * 1.5 + .16 * H * math.sin(min(1, k) * math.pi) - .05; V.append((x + nx * o, sd * yh + ny * o, -.4 + (H + .4) * (cr if j else .82) + .05 * H * math.sin(d * 3.3 + t * 9) * (0 < j < nt - 1))); UV.append((d, cr if j else .9))
    I = np.arange(na * nt).reshape(na, nt); F_ = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); uv = np.array(UV)[F_.ravel()]; o = malha(nome, V, F_, espuma_m('esp_' + nome + str(random.randint(0, 9 ** 6)), vel, q0, q1), uv, liso=True, pai=v)
    if cresce: chaves(o, 'scale', [(q, (1, .75 + .25 * cresce(q), max(.02, cresce(q)))) for q in range(q0 - 2, q1 + 3)])
    return o
def balanco(v, p, q0, q1, rot=0., am=1., f=0., anda=None):
    """ship that rolls and pitches a little; anda(q) adds to x"""
    tomba(v, lambda q: ((p[0] + (anda(q) if anda else 0), p[1], p[2] + .16 * am * math.sin(q * .085 + f)), (.018 * am * math.sin(q * .07 + f), .016 * am * math.sin(q * .085 + f + 1.2), rot)), q0, q1)
# ---------------------------------------------------------------- places
def pedra_c(nome='pedra_c', cor='#C9BBAA'): return mtex(nome, 'marmore', (.5, .5), alt='marmore', fb=.3, rug=.9, esp=.15, tinta=cor, cor_mul=1.05)
def tijolao(nome='tij_c', cor='#D0987C', e=.5): return mtex(nome, 'tijolo', (e, e), alt='tijolo', fb=.4, rug=.9, tinta=cor, cor_mul=1.25)
def guindaste(p, h=16., lanca=13., rot=0., s=1., cor='#E8A62E'):
    v = vazio('guin', p); v.rotation_euler = (0, 0, rot); v.scale = (s,) * 3; m = mat('guin' + cor, cor, rug=.5, esp=.4); m2 = mat('guin2', '#C87A1E', rug=.6); trelica((0, 0, 0), h, 1.5, 1.0, m, m2, 7, .13, v); caixa('cab_g', (2.6, 2.4, 2.0), (0, 0, h + 1.), mat('guinc', '#D8402E', rug=.5, esp=.4), pai=v, bis=.08); caixa('jan_g', (.06, 1.6, .9), (1.32, 0, h + 1.2), mat('jan_n', '#22384E', rug=.12, esp=.9), pai=v, bis=.02); [tubo('lan', [(.6, y, h + .6), (lanca, y * .3, h + 6.)], .13, m, 8, v) for y in (-.7, .7)]; [tubo('lx', [(.6 + (lanca - .6) * t, .7 * (1 - .7 * t) * (-1) ** i, h + .6 + 5.4 * t), (.6 + (lanca - .6) * (t + .1), -.7 * (1 - .7 * t) * (-1) ** i, h + .6 + 5.4 * (t + .1))], .06, m2, 6, v) for i, t in enumerate(np.arange(0, .95, .1))]; tubo('tir', [(0, 0, h + 4.2), (lanca, 0, h + 6.)], .05, m2, 6, v); trelica((0, 0, h + 2), 2.4, .6, .1, m, m2, 2, .08, v); return v
def armazem(p, w, d, h, cor, rot=0., n=4):
    """brick harbour building with a gable roof, arched doors and windows"""
    v = vazio('arm', p); v.rotation_euler = (0, 0, rot); tj = tijolao('tij' + cor, cor); te = mat('telha_a', '#7A4A4E', rug=.8); br = mat('sanca', '#F4E6D0', rug=.7); jn = mat('jan_a', '#FFD98A', rug=.3, emi=.35); caixa('ac', (w, d, h), (0, 0, h / 2), tj, pai=v, bis=0, eixo=0); k = w * .30; malha('oit', [(-w / 2, -d / 2, h), (w / 2, -d / 2, h), (0, -d / 2, h + k), (-w / 2, d / 2, h), (w / 2, d / 2, h), (0, d / 2, h + k)], [(0, 1, 2), (5, 4, 3)], tj, [(-w / 2, 0), (w / 2, 0), (0, k)] * 2, pai=v); L_ = math.hypot(w / 2, k); a = math.atan2(k, w / 2)
    [caixa('tel', (L_ + .5, d + .8, .18), (s * w / 4, 0, h + k / 2 + .08), te, (0, s * a, 0), pai=v, bis=.03) for s in (-1, 1)]; [caixa('fri', (w + .15, .14, .22), (0, -d / 2 - .02, z), br, pai=v, bis=.03, eixo=0) for z in (h * .48, h - .1)]
    for i in range(n): x = -w / 2 + w * (i + .5) / n; [caixa('jm', (w / n * .52, .16, h * .26), (x, -d / 2 - .02, z), br, pai=v, bis=.03) for z in (h * .72,)]; [caixa('jv', (w / n * .40, .18, h * .20), (x, -d / 2 - .03, z), jn, pai=v, bis=0) for z in (h * .72,)]; caixa('pt', (w / n * .56, .16, h * .38), (x, -d / 2 - .02, h * .19), mat('pt_a%d' % (i % 2), ('#3E7A8A', '#8A4A3A')[i % 2], rug=.7), pai=v, bis=.03)
    return v
def farol_t(p, s=1.):
    v = vazio('farolt', p); v.scale = (s,) * 3; a, b = mat('far_a', '#F6F1E6', rug=.6), mat('far_b', '#D8302E', rug=.6); R_ = lambda z: 1.6 - .06 * z; [torno('ft', [(R_(z), z), (R_(z + 2), z + 2)], (0, 0, 0), (a, b)[i % 2], n=30, pai=v) for i, z in enumerate(range(0, 12, 2))]; torno('fg', [(.9, 12), (1.5, 12), (1.5, 12.2), (.9, 12.2)], (0, 0, 0), b, n=30, pai=v); cil('fl', .75, 1.5, (0, 0, 13.), mat('far_l', '#FFF2B0', emi=2.2), n=24, pai=v); torno('fc', [(1.1, 13.7), (.5, 14.5), (.001, 15.)], (0, 0, 0), b, n=30, pai=v); return v
def cais(q0, q1, giro=40, x0=-60, x1=60, z=-2.2, predios=True, longe_=True, foco=(0, 5)):
    """stone harbour quay: z = 0 is the quay, its edge is y = 1.5, the water lies at z"""
    ceu(giro); st = pedra_c(); st2 = pedra_c('pedra_b', '#E4D8C6'); s = No('lajes'); v = s.tc.outputs['Object']; X = s.sep(v); a = s.ru(v, .7, 5, .6); b = s.ru(v, 14., 4, .7); fr = lambda c_, p, l: s.fx(s.ma('ABSOLUTE', s.ma('SUBTRACT', s.ma('FRACT', s.ma('DIVIDE', c_, p)), .5)), .5 - l / p, .5 - l / p * .4); lin_ = s.ma('FLOOR', s.ma('DIVIDE', X[1], 1.1)); j = s.ma('MAXIMUM', fr(X[1], 1.1, .03), fr(s.ma('ADD', X[0], s.ma('MULTIPLY', lin_, .8)), 1.7, .03)); c = s.mi(s.fx(a, .32, .68), '#A8988C', '#CDBFAE'); c = s.mi(s.fx(b, .55, .75, 0, .4), c, '#8A7A74'); c = s.mi(s.ma('MULTIPLY', j, .7), c, '#5E5054'); s.relevo(s.ma('ADD', s.ma('MULTIPLY', j, -1.), s.ma('MULTIPLY', b, .2)), .6, .03); lj = s.fim(c, .82, .25); malha('lajes', [(x0, -40, 0), (x1, -40, 0), (x1, 1.0, 0), (x0, 1.0, 0)], [(0, 1, 2, 3)], lj)
    caixa('borda', (x1 - x0, .7, .5), ((x0 + x1) / 2, 1.25, -.16), st2, bis=.06, eixo=0); caixa('muro_c', (x1 - x0, .5, 6.), ((x0 + x1) / 2, 1.2, -3.3), st, bis=0, eixo=0); mar(q0, q1, (0, 0), .22, foco, z=z, calmo=.5); fe = mat('cabeco', '#2E2A36', rug=.45, met=.4, esp=.6)
    [torno('cabeco', [(.20, 0), (.16, .10), (.13, .34), (.24, .42), (.24, .50), (.10, .56), (.001, .56)], (x, 1.05, 0), fe, n=22) for x in np.arange(-28, 29, 7.)]; [torno('pneu', [(.24, -.12), (.44, -.12), (.44, .12), (.24, .12), (.24, -.12)], (x, 1.66, -.75), mat('pretor', '#23222C', rug=.8), (math.pi / 2, 0, 0), 22) for x in np.arange(-24.5, 26, 7.)]
    if longe_: longe(-4); mata(170, 260, -3, 5, c=(0, 30)); farol_t((46, 70, -2.4), 1.3); pedras('molhe', np.c_[rg(3).uniform(30, 90, 160), rg(4).uniform(67, 74, 160), np.full(160, -2.6)], rg(5).uniform(.8, 1.9, 160), 3, 1, pal=['#8E8A84', '#B4ACA0', '#6E6A6E'])
def obra(p, w=3., h=2., d=1.1, pai=None, n=2, guarda=False):
    """wooden scaffold: planks on poles; the walking floor is at height h"""
    v = vazio('obra', p, pai); a, b = PAU(), MAD('#D8B080'); [tubo('po', [(x, y, 0), (x, y, h + (1.0 * (y > 0) if guarda else -.02))], .055, a, 8, v) for x in (-w / 2, w / 2) for y in (-d / 2, d / 2)]; [caixa('pr', (w + .5, d / 4 - .02, .06), (0, -d / 2 + d * (i + .5) / 4, h - .03), b, pai=v, bis=.01, eixo=0) for i in range(4)]; [tubo('tr', [(-w / 2, y, z), (w / 2, y, z)], .04, a, 6, v) for y, z in (((d / 2, h + .95), (d / 2, h + .5)) if guarda else ()) + ((-d / 2, h * .5), (d / 2, h * .5))]; [tubo('dx', [(-w / 2, y, .1), (w / 2, y, h - .1)], .035, a, 6, v) for y in (-d / 2, d / 2)]; return v
def doca(c, giro=35, tipo='nariz', rosto=True, crowd=True):
    """dry dock. floor z = 0, ship on blocks with its bow to the lens (-y); the nose is at (0, 0, 2.95)"""
    q0, q1 = Q_(c); ceu(giro, .8, '#C8A890'); st, st2 = pedra_c('pedra_d', '#BFAE9E'), pedra_c('pedra_d2', '#E0D2C0'); s = No('piso_d'); v = s.tc.outputs['Object']; a = s.ru(v, .5, 5, .6, .4); b = s.ru(v, 12., 4, .7); cc = s.mi(s.fx(a, .35, .65), '#8E7F7C', '#B8A898'); cc = s.mi(s.fx(b, .55, .75, 0, .35), cc, '#6E5E5E'); mo = s.fx(a, .58, .64); cc = s.mi(s.ma('MULTIPLY', mo, .8), cc, '#4E6E80'); s.relevo(b, .3, .01); rg_ = s.fx(a, .58, .64, .85, .08); m = s.fim(cc, .8, .4); s.l.new(rg_, s.b.inputs['Roughness']); malha('piso_d', [(-9, -30, 0), (9, -30, 0), (9, 60, 0), (-9, 60, 0)], [(0, 1, 2, 3)], m)
    for sd in (-1, 1):
        for i in range(6): caixa('deg', (1.3, 90, 1.45), (sd * (8.4 + i * 1.1), 15, .72 + i * 1.45), st, bis=.05, eixo=1); caixa('degb', (1.36, 90, .16), (sd * (8.4 + i * 1.1), 15, 1.42 + i * 1.45), st2, bis=.04, eixo=1)
        caixa('topo', (40, 90, .3), (sd * 34.2, 15, 8.75), st2, bis=0, eixo=1); tubo('cor', [(sd * 14.0, y, 9.85) for y in (-30, 60)], .05, mat('amar_s', '#F0B42E', rug=.5), 6); [tubo('cop', [(sd * 14.0, y, 8.9), (sd * 14.0, y, 9.9)], .05, mat('amar_s', '#F0B42E', rug=.5), 6) for y in np.arange(-28, 40, 3.)]
    [caixa('picad', (1.7, .55, .95), (0, y, .48), PAU(), (0, 0, rg(int(y)).normal(0, .03)), bis=.04, eixo=0) for y in np.arange(5.4, 40, 1.5)]
    v = navio_v((0, 23.2, 1.0 + DN), -math.pi / 2, 1., tipo, rosto)
    for sd in (-1, 1):
        for i, y in enumerate((11., 15.5, 20., 25.)): w = float(meia(23.2 - y, 1.2, tipo == 'faca')); tubo('esco', [(sd * (w + .05), y, 6.2), (sd * 8.7, y, 5.8)], .13, PAU(), 10)
    [armazem((sd * 27, 30 + i * 17, 8.9), 13, 12, 7.5, ('#D0987C', '#C8785E')[i % 2], sd * -math.pi / 2, 3) for sd in (-1, 1) for i in range(2)]; guindaste((17.5, 16, 8.9), 13, 12, math.pi * .86); N.caixote((-3.9, -1.5, 0), (.8, .6, .5), .2); N.caixote((-4.1, -.4, 0), (.7, .5, .45), -.3); JO.rolo_corda((-2.9, -2.6, 0), .28); [cil('garr', .16, 1.25, (4.5 + i * .40, 1.6 + .1 * i, .65), mat('garr%d' % i, k, rug=.4, met=.2, esp=.6), n=20) for i, k in enumerate(('#3E76B8', '#E8432E'))]; [torno('garb', [(.16, 0), (.10, .12), (.05, .16), (.05, .28), (.001, .28)], (4.5 + i * .40, 1.6 + .1 * i, 1.27), JO.LATAO(), n=16) for i in range(2)]; r = rg(8); [caixa('chap', (1.3, .9, .05), (-4.6, 1.4 + i * .05, .06 + i * .055), mat_chapa('ch_solta', '#8A93A4', '#8A5A3A'), (0, 0, r.normal(0, .12)), bis=.01) for i in range(6)]; return v
def caldeiras(q0, q1, carvao=None, fogo=1.):
    """boiler room: two furnaces in a riveted wall (y = 4), coal bunker on the left, pipes, gauges. carvao(q) = how much coal is left 0..1"""
    mundo('ceu4_noite', amb='#A894C8', forca=.95, rot=0, chao='#B87A5E'); fe = mat_chapa('ferro_c', '#6E5A62', '#8A4A2E', .55, .7); fe2 = mat_chapa('ferro_c2', '#4E4654', '#7A4430', .6, .6); pr = mat('preto_c', '#2A2630', rug=.5, met=.3, esp=.5); la = JO.LATAO(); caixa('par_f', (16, .5, 7), (0, 4.6, 3.), fe2, bis=0); [caixa('par_l', (.4, 14, 7), (sd * 5.4, -1, 3.), fe2, bis=0) for sd in (-1, 1)]; caixa('teto_c', (12, 14, .3), (0, -1, 5.4), fe2, bis=0)
    s = No('piso_c'); v = s.tc.outputs['Object']; X = s.sep(v); w = s.ma('ABSOLUTE', s.ma('SINE', s.ma('MULTIPLY', s.ma('ADD', X[0], X[1]), 16.))); u = s.ma('ABSOLUTE', s.ma('SINE', s.ma('MULTIPLY', s.ma('SUBTRACT', X[0], X[1]), 16.))); n = s.ru(v, 2., 5, .6); c = s.mi(s.fx(n, .35, .65), '#4A424C', '#6E6066'); g = s.fx(s.ma('MINIMUM', w, u), .16, .06); c = s.mi(s.ma('MULTIPLY', g, .5), c, '#A89A94'); s.relevo(g, .5, .02); malha('piso_c', [(-6, -8, 0), (6, -8, 0), (6, 4.6, 0), (-6, 4.6, 0)], [(0, 1, 2, 3)], s.fim(c, .5, .5))
    for i, x in enumerate((-1.25, 1.65)):
        torno('cald', [(1.42, 0), (1.42, -1.1), (1.34, -1.22), (.001, -1.24)], (x, 4.5, 1.75), fe, (-math.pi / 2, 0, 0), 48); [esfera('reb', .045, (x + 1.30 * math.cos(a), 3.26, 1.75 + 1.30 * math.sin(a)), pr, None, 8) for a in np.linspace(0, 6.28, 30)[:-1]]; torno('boca', [(.62, 0), (.62, -.16), (.50, -.16), (.50, .3)], (x, 3.24, 1.18), pr, (-math.pi / 2, 0, 0), 40)
        fo = No('fogo%d' % i); q_ = fo.tc.outputs['Object']; nn = fo.ru(q_, (3., 3., 2.), 4, .6); mm = fo.mp.inputs['Location']; [(setattr(mm, 'default_value', (0, 0, -.10 * (q - q0))), mm.keyframe_insert('default_value', frame=q)) for q in (q0 - 2, q1 + 2)]; reta(fo.m.node_tree); cc = fo.mi(fo.fx(nn, .35, .55), '#FF5A14', '#FFC83E'); cc = fo.mi(fo.fx(nn, .55, .72), cc, '#FFF6C8'); fo.l.new(cc, fo.b.inputs['Emission Color']); fo.b.inputs['Emission Strength'].default_value = 2.6 * fogo; malha('brasa', [(x + .55 * math.cos(a), 3.4, 1.18 + .55 * math.sin(a)) for a in np.linspace(0, 6.283, 32, endpoint=False)], [tuple(range(32))], fo.fim(cc, .9, 0.)); L_ = luz((x, 2.6, 1.2), 95 * fogo, '#FF9A3E', .3); chaves(L_.data, 'energy', [(q, 95 * fogo * (1 + .18 * math.sin(q * 1.7 + i) + .10 * math.sin(q * 3.1))) for q in range(q0 - 2, q1 + 3, 2)])
        d = vazio('portaf', (x + .62, 3.12, 1.18)); d.rotation_euler = (0, 0, -2.0); cil('pf', .58, .09, (-.58, 0, 0), pr, (math.pi / 2, 0, 0), 32, pai=d); caixa('pfm', (.3, .08, .06), (-.95, -.10, 0), la, pai=d, bis=.02); torno('mano', [(.20, .04), (.24, .04), (.24, -.06), (.001, -.06)], (x, 3.18, 2.62), la, (-math.pi / 2, 0, 0), 28); cil('manf', .20, .02, (x, 3.12, 2.62), mat('manof', '#FFFBEA', rug=.4, emi=.12), (math.pi / 2, 0, 0), 28); tubo('ponte', [(x, 3.09, 2.62), (x + .13 * math.cos(2.3), 3.09, 2.62 + .13 * math.sin(2.3))], .012, mat('verm_s', '#D8402E', rug=.5, esp=.5), 6)
    cob = mat('cobre_c', '#D8824A', rug=.35, met=.7, esp=.6); [tubo('cano', P, r_, m_, 12) for P, r_, m_ in (([(-5.1, 3.4, 4.4), (5.1, 3.4, 4.4)], .17, cob), ([(-5.1, 3.0, 4.8), (5.1, 3.0, 4.8)], .11, fe), ([(-1.25, 3.7, 3.1), (-1.25, 3.7, 5.3)], .24, fe), ([(1.65, 3.7, 3.1), (1.65, 3.7, 5.3)], .24, fe), ([(3.9, 3.9, 0), (3.9, 3.9, 5.3)], .13, cob))]; [JO.anel(.24, .035, (x, 3.0, 4.0), mat('volante', '#D8302E', rug=.5), (math.pi / 2, 0, 0)) for x in (.2, 3.4)]
    r = rg(6); n_ = 420; a = r.uniform(0, 6.28, n_); d = 1.35 * np.sqrt(r.random(n_)); h = 1.45 * np.clip(1 - d / 1.35, 0, 1) * r.uniform(.5, 1, n_); o = pedras('carvao', np.c_[-3.3 + d * np.cos(a), 1.9 + d * np.sin(a) * .8, h], r.uniform(.07, .17, n_), 5, 1, mat_=mat('carvao', '#1E1C26', rug=.35, esp=.8)); [caixa('box_c', (.12, 3.0, .9), (-1.75, 2.4, .45), MAD('#8A5A3A'), bis=.02, eixo=1) if 0 else None]; chaves(o, 'scale', [(q, (max(.02, carvao(q)) ** .5,) * 2 + (max(.02, carvao(q)),)) for q in range(q0 - 2, q1 + 3)]) if carvao else None
    if carvao: o.location = (0, 0, 0); m_ = np.array([-3.3, 1.9, 0]); chaves(o, 'location', [(q, tuple(m_ * (1 - max(.02, carvao(q)) ** .5))) for q in range(q0 - 2, q1 + 3)])
    luz((0, -2.8, 3.6), 330, '#FFE2C2', .8); luz((-3.6, .2, 3.4), 130, '#FFC890', .4); luz((3.8, -.6, 3.0), 130, '#D0BEFF', .6); JO.lampiao((3.7, 2.7, 3.0), s=1.3, luz_=0); return o
def sucata(q0, q1):
    """ship breaking beach: half a ship with its ribs out, a crane, heaps of plates"""
    ceu(150, .6, '#B89878'); f = lambda X, Y: .12 * np.sin(X * .5) * np.cos(Y * .4) - np.clip((Y - 34) * .10, 0, 2.5) + .05 * np.sin(X * 2.1 + Y); t = terreno(f, (-160, 160, -20, 300), (150, 190), (0, 6), cores=('#8A6A4E', '#A88462', '#C49E78', '#D8B890')); mar(q0, q1, (0, 0), .4, (0, 60), z=-.9, calmo=.3); longe(-3); v = vazio('meio_n', (3.4, 19.5, 3.3)); v.rotation_euler = (.10, .03, math.pi / 2 - .42); casca(v, '#23242E', True, x0=-2., nome='resto'); fe = mat_chapa('ferro_s', '#A8583A', '#7A3A22', .8, .8)
    for x in np.arange(-9.5, -1.9, 1.25): h_ = 5.0 if x > -4 else 5. - (-4 - x) * .55; P = [(x, sd * float(meia(-1., z, True)), z) for sd, Z in ((-1, np.linspace(h_, -DN, 12)), (1, np.linspace(-DN, h_ - .8, 12))) for z in Z]; tubo('cav', P, .13, fe, 8, v)
    tubo('quilha', [(-10.5, 0, -DN), (0, 0, -DN)], .30, fe, 10, v); [caixa('ante', (.15, 7.6, 1.8), (-1.9, 0, z), fe, pai=v, bis=.02) for z in (-1.5, 1.2)]; r = rg(4)
    for i in range(46): a, b = r.uniform(-9, 9), r.uniform(5.5, 15); caixa('chs', (r.uniform(.8, 2.4), r.uniform(.6, 1.5), .06), (a, b, float(f(np.array(a), np.array(b))) + r.uniform(.05, .9) * (1 - min(1, abs(a + 5) / 7))), (fe, mat_chapa('casco_c#23242E', '#23242E'), mat_chapa('casco_f' + VERMF, VERMF))[i % 3], (r.uniform(-.5, .5), r.uniform(-.5, .5), r.uniform(0, 3)), bis=.01)
    g = guindaste((-9.5, 17, 0), 13, 12, -.15); caixa('ima', (1.8, 1.4, .10), (1.4, 14.8, 7.4), mat_chapa('casco_c#23242E', '#23242E'), (.5, .3, .4), bis=.01); tubo('cabg', [(1.9, 15.8, 19), (1.4, 14.8, 7.5)], .05, mat('cabo', '#3A3640', rug=.6), 6); JO.engrenagem((2.6, 4.6, .55), .55, 16, .14, (1.2, .3, 0), fe); torno('helq', [(.001, 0)] * 2 + [(.2, .1), (.001, .3)], (0, 0, -5), fe, n=8); return v
# ---------------------------------------------------------------- the sea cut open
def corte_mar(yc, q0, q1, vel, h, giro=50, fundo=-15., larg=60., atras=10., cores=('#58C2D0', '#2F98B0', '#176A84', '#0D4258'), leito=True):
    """the sea cut at y = yc. h(x, q) = height of the surface at the cut (frames q0..q1); behind the cut it flattens slowly. Tint the cut face with a 2D water drawing"""
    ceu(giro); xs = np.r_[np.linspace(-260, -larg, 8)[:-1], np.linspace(-larg, larg, 200), np.linspace(larg, 260, 8)[1:]]; ys = yc + np.r_[0, np.geomspace(.2, 700, 40)]; X, Y = np.meshgrid(xs, ys); n = X.shape; I = np.arange(X.size).reshape(n); F_ = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); at = np.exp(-(Y - yc) / 50.); m = mat_mar('mar_corte', (vel, 0), q0, q1, calmo=.35); V = np.c_[X.ravel(), Y.ravel(), np.zeros(X.size)]; o = malha('tampo', V, F_, m, liso=True); o.visible_shadow = False
    o.shape_key_add(name='b'); Qs = list(range(q0 - 2, q1 + 3, 3)); Qs = Qs + [q1 + 2] if Qs[-1] < q1 + 2 else Qs; L_ = []
    for q in Qs: s = o.shape_key_add(name='f%d' % q); W_ = V.copy(); W_[:, 2] = (np.array([h(x, q) for x in xs])[None, :] * at).ravel(); s.data.foreach_set('co', W_.astype(np.float32).ravel()); L_.append(s)
    for i, s in enumerate(L_): [(setattr(s, 'value', 1. if j == i else 0.), s.keyframe_insert('value', frame=Qs[j])) for j in range(max(0, i - 1), min(len(Qs), i + 2))]
    reta(o.data.shape_keys); longe(-3); s = No('fundo_t'); v = s.tc.outputs['Object']; Z = s.sep(v); nn = s.ru(v, (.12, .12, .4), 4); d = s.ma('ADD', s.ma('MULTIPLY', Z[2], 1. / fundo), s.ma('MULTIPLY', s.ma('SUBTRACT', nn, .5), .16)); c = cores[0]
    for i in range(3): c = s.mi(s.fx(d, i / 3, (i + 1) / 3), c, cores[i + 1])
    s.l.new(c, s.b.inputs['Emission Color']); s.b.inputs['Emission Strength'].default_value = .92; m = s.fim(s.mi(0., '#04080C', '#04080C'), .9, 0.); xb = np.linspace(-larg * 2, larg * 2, 260); V2 = np.r_[np.c_[xb, np.full(260, yc + atras), np.full(260, fundo - 6.)], np.c_[xb, np.full(260, yc + atras), np.zeros(260)]]; o2 = malha('fundo_ag', V2, [(i, i + 1, 261 + i, 260 + i) for i in range(259)], m); o2.visible_shadow = False; o2.shape_key_add(name='b'); L2 = []; dk = math.exp(-atras / 50.)
    for q in Qs: k_ = o2.shape_key_add(name='f%d' % q); W_ = V2.copy(); W_[260:, 2] = np.array([h(x, q) for x in xb]) * dk - .03; k_.data.foreach_set('co', W_.astype(np.float32).ravel()); L2.append(k_)
    for i, k_ in enumerate(L2): [(setattr(k_, 'value', 1. if j == i else 0.), k_.keyframe_insert('value', frame=Qs[j])) for j in range(max(0, i - 1), min(len(Qs), i + 2))]
    reta(o2.data.shape_keys)
    if leito: xs = np.linspace(-larg * 2, larg * 2, 120); V = [(x, y, fundo + .7 * math.sin(x * .24) + .3 * math.sin(x * .8)) for y in (yc, yc + atras) for x in xs] + [(x, yc, fundo - 90) for x in xs]; malha('leito', V, [(i, i + 1, 121 + i, 120 + i) for i in range(119)] + [(240 + i, 241 + i, i + 1, i) for i in range(119)], camada('leito_c', ('#5A5236', '#7C7048', '#A0905E')))
    return o
def cargueiro(p=(0, 0, 0), s=1.):
    """modern container ship with its bulb. Same axes, 3 times as long as the steamships"""
    v = vazio('cargo', p); v.scale = (s,) * 3; w = vazio('cg', (0, 0, 0), v); w.scale = (3., 2.1, 2.1); casca(w, '#2350A8', False, '#F4F6FA', '#C23A2E', nome='casca_g'); nariz_v(w); tampa_c(w, False, -20.6, 20.1, -.3, '#8A8E9A'); COR = ('#E8432E', '#F0A82E', '#2E9A6A', '#3E8AE0', '#F4EEDF', '#8A5AB4'); r = rg(5); M = {}
    for i, x in enumerate(np.arange(-34, 44, 6.4)):
        if -22 < x < -14: continue
        zb = float(conves(x / 3.)) * 2.1 - .5
        for y in np.arange(-6.3, 6.4, 2.52):
            for k in range(int(r.integers(4, 7)) - (i > 9)): c = COR[r.integers(0, 6)]; caixa('ct', (6.05, 2.44, 2.5), (x, y, zb + 1.25 + k * 2.56), M.setdefault(c, mat_cont(c)), pai=v, bis=0)
    br = mat('sup_b', '#F6F1E6', rug=.5, esp=.4); jn = mat('jan_n', '#22384E', rug=.12, esp=.9); caixa('ponte', (6, 15, 19), (-18, 0, 17.), br, pai=v, bis=.2); [caixa('pj', (6.1, 13.4, .9), (-18, 0, z), jn, pai=v, bis=0) for z in (13, 16, 19, 22.4)]; caixa('asa', (3.4, 19, 2.6), (-17, 0, 25), br, pai=v, bis=.15); caixa('asj', (3.5, 18, 1.1), (-17, 0, 25.4), jn, pai=v, bis=0); caixa('chm', (4, 4.4, 8), (-23.4, 0, 21), mat('cont#2E', '#EE2A1E', rug=.5), pai=v, bis=.2); return v
def mat_cont(c):
    s = No('cont' + c); v = s.tc.outputs['Object']; X = s.sep(v); o = s.ma('SINE', s.ma('MULTIPLY', X[0], 21.)); n = s.ru(v, 1.2, 4, .6); k = s.mi(s.fx(o, -.4, .4), tuple_mul(c, .74), c); k = s.mi(s.fx(n, .60, .75, 0, .35), k, '#7A4A3A'); s.relevo(o, .6, .05); return s.fim(k, .55, .35)
