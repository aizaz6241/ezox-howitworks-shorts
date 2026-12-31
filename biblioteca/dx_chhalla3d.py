# dx_chhalla3d.py : mountain station at sunset with two lines and a tunnel, wedding train with an open party wagon, engine cab from inside, hill cut open with one line, wedding garden with a stage
from dx_kheer3d import *
from dx_chai3d import *
from dx_chhalla_medidas import *
from monte3d import granito, pinheiros, folha_r, ru3
from rampa3d import capim_m
from rua3d import _taboa
from dx_chai3d import _brita
import plano
Q_ = lambda c: plano.CLIPES[c]['q']
def j_(nome, cor, **k): return mat('ch_' + nome, cor, **dict(dict(rug=.5, esp=.45), **k))
NEB_S = ('#F2C2A8', 70, 620, .62)
# ---------------------------------------------------------------- sky, land, lines
def ceu_s(c, giro=60, forca=.86, forte=3.3, cor='#FFC98E', amb='#B9A2E6'): mundo('ceu4_por', amb=amb, forca=forca, rot=giro, chao='#C48C74'); sol(plano.CLIPES[c]['sol'], forte, cor)
def altura_s(X, Y):
    """land round the station: flat in the middle, hill with the tunnel ahead, slopes on the left, soft valley on the right"""
    d = np.maximum(Y - YP - 1.2, 0); fr = 8.6 * np.clip(d / .5, 0, 1) * np.exp(-((X - X2) / 17.) ** 4); m = 46 * (1 - np.exp(-d / 34.)) * np.exp(-((X - X2) / 95.) ** 2); lat = np.clip((np.abs(X - X2) - 8) / 9, 0, 1); som = np.clip((Y - YP + 16) / 20, 0, 1) * lat; som = som * som * (3 - 2 * som)
    e = np.clip((-X - 13) / 26, 0, 1); e = e * e * (3 - 2 * e) * (11 + 5 * np.sin(Y * .045 + 1)); r = np.clip((X - 26) / 40, 0, 1) ** 1.4 * -9; return -.62 + fr + m + som * 8.0 * np.exp(-((X - X2) / 60.) ** 2) + e + r * (Y < 70)
def terra_s(foco=10., flores=True, arv=1., seed=2):
    ex = lambda a, b, c, k, p=2.4: (lambda u: np.where(u < 0, c - np.abs(u) ** p * (c - a), c + np.abs(u) ** p * (b - c)))(np.linspace(-1, 1, k)); xs = np.unique(np.r_[ex(-230, 230, X2, 150), np.linspace(X2 - 9, X2 + 9, 37)]); ys = np.unique(np.r_[ex(-160, 330, foco, 120), np.linspace(YP - 4, YP + 6, 41)]); X, Y = np.meshgrid(xs, ys); P = np.stack([X, Y, 0 * X], -1); n1, n2 = ru3(P, .16, 1), ru3(P, .05, 3); lon = np.clip((np.abs(X) - 7) / 10, 0, 1) + np.clip((Y - YP - 2) / 8, 0, 1); lon = np.minimum(lon, 1); Z = altura_s(X, Y) + (n1 * 1.1 + n2 * 3.0) * lon
    I = np.arange(X.size).reshape(X.shape); F = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1); xm, ym = (X[:-1, :-1] + X[1:, 1:]) / 2, (Y[:-1, :-1] + Y[1:, 1:]) / 2; ok = ~((np.abs(xm - X2) < 4.4) & (ym > YP - 1.5) & (ym < YP + 3.2)); V = np.c_[X.ravel(), Y.ravel(), Z.ravel()]; Q = V[F]; nz = np.cross(Q[..., 1, :] - Q[..., 0, :], Q[..., 3, :] - Q[..., 0, :]); nz = np.abs(nz[..., 2]) / (np.linalg.norm(nz, axis=-1) + 1e-9); mk = (nz < .72).astype(float)
    for _ in range(3): p_ = np.pad(mk, 1, mode='edge'); mk = (sum(p_[1 + a:p_.shape[0] - 1 + a, 1 + b:p_.shape[1] - 1 + b] for a in (-1, 0, 1) for b in (-1, 0, 1)) > 4.5).astype(float)
    F = F[ok]; mk = mk[ok]; malha('terra', V, F, None, liso=True, mats=[capim_m('ch_verde', '#7E9A3E', '#A8B84E', '#D8C862', NEB_S), granito('ch_rocha', ('#B08E84', '#D0B0A0', '#EED6BE'), .5, '#6E5A66', neb=NEB_S, mancha='#C8906A', forca=.8, racha=.15)], mi=mk.astype(int))
    r = rg(seed); z_ = lambda x, y: Z[np.clip(np.searchsorted(ys, y), 0, len(ys) - 1), np.clip(np.searchsorted(xs, x), 0, len(xs) - 1)]; n = int(210 * arv); x = np.where(r.random(n) < .55, r.uniform(-85, -14, n), r.uniform(-60, 60, n)); y = r.uniform(-60, 150, n); ok = ((x < -13) | (y > YP + 5)) & (np.abs(x - X2) + np.maximum(0, y - YP - 14) > 5); x, y = x[ok], y[ok]; pinheiros(np.c_[x, y, z_(x, y) - .4], r.uniform(3.8, 8.2, len(x)), seed, pal=('#4E7A4A', '#5E8E4E', '#3E6A52', '#7E9A4E'))
    [N.arvore((a, b, float(z_(a, b))), s, i, pal=('#7E9A3E', '#A8B04A', '#6A8A3E', '#C8B050')) for i, (a, b, s) in enumerate(((9.5, 24, 2.1), (13, 33, 2.4), (8.8, 43, 2.0), (-12.6, 20, 2.0), (-12.2, 35, 2.2), (17, 47, 2.5), (-13.4, 3, 2.1)))]
    n = 420; x = r.uniform(-11, 9, n); y = foco + r.uniform(-14, 16, n); ok = (np.abs(x - curva(y)) > 3.) & (np.abs(x - X2) > 2.95) & ((x < 1.6) | (y > YF + .4)); P = np.c_[x, y, z_(x, y)][ok]; VD.capim(P, r.uniform(.14, .36, len(P)), seed, ('#8EA848', '#A8B84E', '#6E8E3E', '#D8CC6A'), (8, 14))
    if flores: n = 60; x = r.uniform(-11, 9, n); y = foco + r.uniform(-10, 14, n); ok = (np.abs(x - curva(y)) > 3.1) & (np.abs(x - X2) > 3.) & ((x < 1.6) | (y > YF + .6)); [JO.flor((a, b, float(z_(a, b))), 1.1, ('#FFFFFF', '#FFD23E', '#FF7AA8', '#F0A0E0')[i % 4], i) for i, (a, b) in enumerate(zip(x[ok], y[ok]))]
    [L.serra(c, d, h, -180, 180, s, z=z) for d, h, c, s, z in ((1900, 330, '#D8A0B4', 3, -140), (1100, 190, '#B4849E', 9, -100), (650, 92, '#96788A', 5, -70))]; return z_
def via_c(nome, fx, y0, y1, foco=0., dens=1., soltas=500):
    """one line that follows x = fx(y)"""
    b = _brita(); ys = np.arange(y0, y1 + .1, 1.5); X = np.asarray([float(fx(y)) for y in ys]); R = ((-2.9, -.62), (-1.55, -.20), (1.55, -.20), (2.9, -.62)); malha('leito' + nome, [(x + a, y, z) for x, y in zip(X, ys) for a, z in R], np.array([(4 * k + i, 4 * k + i + 1, 4 * k + i + 5, 4 * k + i + 4) for k in range(len(ys) - 1) for i in range(3)]), b)
    dm = mtex('dc_dorm', 'dormente', (1, 1), alt='dormente_alt', fb=.6, rug=.9, tinta='#C09A80', cor_mul=1.25); Y = np.arange(y0, y1, .66 / dens); g = [-math.atan(float(fx(y + .5) - fx(y - .5))) for y in Y]; muitos('dorm' + nome, (2.5, .25, .16), [(float(fx(y)), y, -.20) for y in Y], dm, g)
    a = m_('trilho', '#C4CCDA', rug=.22, met=.85, esp=.8); f = m_('trilhof', '#7A5A4E', rug=.75, met=.2); ys = np.arange(y0, y1 + .1, .8); X = np.asarray([float(fx(y)) for y in ys])
    for s in (-1, 1):
        for w, z0, z1, m in ((.075, -.05, 0., a), (.15, -.14, -.115, f), (.03, -.12, -.05, f)): V = [(x + s * .75 + dx, y, z) for x, y in zip(X, ys) for dx, z in ((-w / 2, z0), (-w / 2, z1), (w / 2, z1), (w / 2, z0))]; malha('tr' + nome, V, np.array([(4 * k + i, 4 * k + i + 1, 4 * k + i + 5, 4 * k + i + 4) for k in range(len(ys) - 1) for i in range(3)]), m)
    r = rg(3); n = soltas; Xs = r.uniform(-2.6, 2.6, n); Ys = foco + r.uniform(-9, 9, n); Z = np.where(np.abs(Xs) < 1.55, -.215, -.215 - (np.abs(Xs) - 1.55) * .31); n and pedras('solta' + nome, np.c_[Xs + np.array([float(fx(y)) for y in Ys]), Ys, Z], r.uniform(.03, .065, n), 4, 1, pal=['#A49CA8', '#C4BAC0', '#7E7488', '#8E8494'])
def vias_s(foco=0., y0=-100.): via_c('1', curva, y0, YC1, foco); via_c('2', lambda y: X2, y0, YP + 26, foco); caixa('chave_v', (.30, .9, .22), (-1.95, YC0 - .6, -.30), m_('dado', '#A83A34'), bis=.03); tubo('chave_h', [(-1.95, YC0 - .6, -.2), (-1.95, YC0 - .6, .70)], .035, m_('sbranco', '#FFF8EC', rug=.4, emi=.1), 10); cil('chave_d', .20, .03, (-1.95, YC0 - .6, .88), m_('sverm', '#E02A26', rug=.4, emi=.25), (R90, 0, 0), 26)
def tunel_s(luz_=None):
    """stone tunnel mouth: big blocks, arch of wedge stones, dark lined tube; luz_(q) 0..1 = light that comes from inside"""
    st = granito('ch_pedra', ('#B49C90', '#D2BCA8', '#EEDCC6'), .9, '#76646A', neb=None, mancha='#C89A78', forca=.7, racha=.1); W, H_, R = 7.6, 8.8, 2.55; z0 = 2.55
    arc = [(math.cos(t) * R, z0 + math.sin(t) * R) for t in np.linspace(0, math.pi, 21)]; r = rg(4)
    # wall as courses of blocks with an arched opening
    zc = -.7; k = 0
    while zc < H_:
        h = .62; x = -W - (.55 if k % 2 else 0)
        while x < W:
            w = r.uniform(.95, 1.35); a, b = max(x, -W), min(x + w, W); m = (zc + h / 2); lim = R + .42 if m < z0 else (math.sqrt(max((R + .42) ** 2 - (m - z0) ** 2, 0)) if m - z0 < R + .42 else 0)
            for s0, s1 in (((a, min(b, -lim)), (max(a, lim), b)) if lim else ((a, b),)):
                if s1 - s0 > .12: caixa('bl', (s1 - s0 - .03, 1.1 + r.uniform(-.06, .08), h - .03), (X2 + (s0 + s1) / 2, YP + .5, m), st, bis=.035)
            x += w
        zc += h; k += 1
    n = 15
    for i in range(n): a0 = math.pi * i / n; am = a0 + math.pi / n / 2; e = .62 if i != n // 2 else .95; c = caixa('aduela', (e, 1.34, math.pi * (R + .1) / n - .02), (X2 + math.cos(am) * (R + e / 2 - .02), YP + .44, z0 + math.sin(am) * (R + e / 2 - .02)), m_('adu', '#F0DCC4', rug=.9), (0, -am, 0), bis=.04)
    [caixa('pilastra', (.60, 1.34, .60), (X2 + s * (R + .28), YP + .44, -.4 + .62 * j), m_('adu', '#F0DCC4', rug=.9), bis=.04) for s in (-1, 1) for j in range(5)]; caixa('cornija', (2 * W + .5, 1.6, .34), (X2, YP + .5, H_ + .12), m_('adu', '#F0DCC4', rug=.9), bis=.05); caixa('crista_', (2 * W - .4, 1.0, .5), (X2, YP + .5, H_ + .5), st, bis=.05); caixa('placa_d', (3.0, .12, .72), (X2, YP - .10, 7.15), m_('sbranco', '#FFF8EC', rug=.5, emi=.05), bis=.03); letreiro_f('SURANG', (X2, YP - .18, 7.15), 2.5, '#5A3A34', None, -1)
    # tube
    P = [(-R, -.7)] + [(-x, z) for x, z in arc] + [(R, -.7)]; Y = np.linspace(YP + .2, YP + 70, 24); m = No('ch_tubo'); v = m.tc.outputs['Object']; a = m.ru(v, 1.4, 4, .6); Yc = m.sep(v)[1]; c = m.mi(m.fx(a, .35, .65), '#5A4A56', '#7E6A72'); c = m.mi(m.fx(Yc, YP + 1.5, YP + 9), c, '#120E1A'); m.relevo(a, .5, .1); mt = m.fim(c, .95, .1); q = len(P); malha('tubo', [(X2 + x, y, z) for y in Y for x, z in P], np.array([(q * j + i, q * j + i + 1, q * j + q + i + 1, q * j + q + i) for j in range(len(Y) - 1) for i in range(q - 1)]), mt, liso=True); malha('fundo_t', [(X2 + x, YP + 69, z) for x, z in P], [tuple(range(q))], j_('escuro', '#0C0A12', rug=1., esp=0.))
    if luz_: L_ = luz((X2, YP + 14, 2.6), 1, '#FFE2A0', .5); PC3.EXTRA.append(lambda q: (setattr(L_.data, 'energy', 5200 * float(luz_(q)))))
def estacao_d(q0=0, q1=1, y0=-44., foco=0., bancos=((8.4, 7.4, -R90),), extras=True, tel=True):
    """the small station by day: platform that ends at YF, tin canopy, pillars, building, benches, luggage, garlands of the wedding"""
    y1 = YF; pv = mtex('dc_piso', 'paver', (.42, .42), alt='paver', fb=.35, rug=.75, esp=.3, tinta='#E8CFC0', cor_mul=1.45); caixa('plat', (XB - XE, y1 - y0, ZP + .6), ((XB + XE) / 2, (y0 + y1) / 2, (ZP - .6) / 2), pv, bis=.02, eixo=1); caixa('borda', (.46, y1 - y0, .13), (XE + .17, (y0 + y1) / 2, ZP - .045), m_('borda', '#F2E6D8', rug=.8), bis=.02, eixo=1); caixa('linha', (.30, y1 - y0, .02), (XE + .72, (y0 + y1) / 2, ZP + .006), m_('linha', '#FFC91E', rug=.6), bis=0, eixo=1); Pt = [(XE + .72 + a, y, ZP + .022) for y in np.arange(max(y0, foco - 9), min(y1, foco + 9), .12) for a in (-.09, 0, .09)]; Pt and muitos('tatil', (.05, .05, .015), Pt, m_('linha', '#FFC91E', rug=.6)); yb = y1 - 5; predio_e_(y0, yb, (-12., 1.6))
    caixa('lateral', (4.2, yb - y0, 4.4), (XB + 2.3, (y0 + yb) / 2, ZP + 2.19), mtex('dc_reboco', 'areia2', (.35, .35), rug=.95, esp=.05, tinta='#F2D8A8', cor_mul=1.45), bis=0); caixa('telh', (5.2, yb - y0 + .8, .22), (XB + 2.3, (y0 + yb) / 2, ZP + 4.5), m_('dado', '#A83A34', rug=.6), bis=.03, eixo=1)
    if not tel: return
    C = [y for y in np.arange(-39, yb, 6.)]; [coluna_f((5.9, y, ZP)) for y in C]; zt = ZP + 3.55; yc0, yc1 = y0, C[-1] + 1.4; zn = mtex('dc_zinco', 'zinco', (.5, .5), alt='verde_ond_alt', fb=.6, rug=.6, esp=.35, tinta='#B8C0B0', cor_mul=1.4); caixa('tel', (7.3, yc1 - yc0, .08), (5.85, (yc0 + yc1) / 2, zt + .22), zn, (0, -.055, 0), bis=0, eixo=1); [caixa('vg', (6.9, .12, .16), (5.9, y, zt + .06), m_('col1', '#2E7A6E', rug=.4), bis=.01) for y in C]; caixa('vl', (.10, yc1 - yc0, .20), (5.9, (yc0 + yc1) / 2, zt - .02), m_('col1', '#2E7A6E', rug=.4), bis=.01, eixo=1); lb = m_('lamb', '#F2E4C4', rug=.6); caixa('la', (.05, yc1 - yc0, .30), (2.26, (yc0 + yc1) / 2, zt + .10), lb, bis=0, eixo=1); V = []; F_ = []
    for i, y in enumerate(np.arange(yc0, yc1 - .2, .26)): a = len(V); V += [(2.255, y, zt - .04), (2.255, y + .25, zt - .04), (2.255, y + .25, zt - .16), (2.255, y + .125, zt - .30), (2.255, y, zt - .16)]; F_.append((a, a + 1, a + 2, a + 3, a + 4))
    malha('dent', V, F_, lb); cs = ('#E8325A', '#FFC83E', '#3EB0A0', '#F2701A')
    for k, (a, b) in enumerate(zip(C, C[1:])):   # wedding garlands between the pillars
        if abs((a + b) / 2 - foco) < 16: genda([(5.9, a + (b - a) * u, ZP + 3.0 - .9 * 4 * u * (1 - u)) for u in np.linspace(0, 1, 9)], .055, None, k)
    for b in bancos: banco_e((b[0], b[1], ZP), b[2])
    if extras: mala3((7.9, 4.9, ZP), (.8, .34, .5), '#B8503A', 1.3); mala3((7.9, 4.9, ZP + .5), (.62, .30, .24), '#3E7A9A', 1.5); mala3((7.6, -3.8, ZP), (.7, .3, .72), '#C89A3A', 1.7); [planta_v((8.7, y, ZP), i) for i, y in enumerate((2.9, -6.4))]; relogio_e((5.9, 0., ZP + 2.45), (4, 25)); nome_e((6.0, YF - .9, ZP - .1), 'PAHAR NAGAR')
def janela_escura():
    """side windows of the engines dark inside, so that people can lean out (call before the engine is built)"""
    import kit; kit._m[('dc_jl2', '#FFD08A', .5, 0.0, 1.0, .45, None, None)] = j_('jan_esc', '#3A3046', rug=.8, esp=.1)
def lugar_s(c, giro=60, foco=0., est=True, tun=True, luz_=None, forte=3.3, forca=.86, arv=1., **k):
    janela_escura(); q0, q1 = Q_(c); ceu_s(c, giro, forca, forte); z = terra_s(foco, arv=arv); vias_s(foco); est and estacao_d(q0, q1, foco=foco, **k); tun and tunel_s(luz_); return q0, q1
def sol_baixo(p=(-430., 414., 118.), r=40.): esfera('disco', r, p, j_('disco', '#FFE08A', emi=9.), None, 40)
# ---------------------------------------------------------------- the wedding train
def degrau_n(v):
    """step plate on the nose with a rail and a garland, the seat of the driver"""
    caixa('dg', (2.1, .62, .07), (0, YS_, ZS - .035), FERRO(), pai=v, bis=.015); caixa('dgf', (2.12, .05, .12), (0, YS_ + .31, ZS - .05), AMAR(), pai=v, bis=.015); [tubo('dgs', [(x, .10, ZS - .45), (x, YS_ + .22, ZS - .08)], .03, FERRO(), 8, v) for x in (-.8, .8)]
    genda([(-1.28, .06, 2.05), (-.80, .16, 1.66), (0, .20, 1.50), (.80, .16, 1.66), (1.28, .06, 2.05)], .060, v); [genda([(s * 1.30, .06, 3.16), (s * 1.34, .08, 2.6), (s * 1.28, .06, 2.05)], .055, v, 3 + s) for s in (-1, 1)]; genda([(-1.30, .06, 3.16), (-.7, .14, 2.98), (0, .16, 2.90), (.7, .14, 2.98), (1.30, .06, 3.16)], .050, v, 8)
def carro_f(p, pai=None, q0=0, q1=1, gira=None):
    """open wagon for the wedding dance: pink boards with golden stars, four posts, garlands, bunting. Floor at ZW"""
    v = vazio('festa', p, pai); a, b, c = j_('rosa', '#E8427A', rug=.45), j_('ouro', '#FFC83E', rug=.4, emi=.08), j_('creme', '#FFF0D2', rug=.6); L_ = LW_; w = 1.45; tb = _taboa('ch_piso', '#D89A5E', .5, 2.2); caixa('piso', (2 * w, L_, .10), (0, 0, ZW - .05), tb, pai=v, bis=0, eixo=1); caixa('ch', (2.3, L_ - .3, .28), (0, 0, .90), PRETO_(), pai=v, bis=.03, eixo=1)
    for s in (-1, 1): caixa('ld', (.09, L_, .56), (s * w, 0, ZW + .24), a, pai=v, bis=.02, eixo=1); caixa('ld2', (.13, L_ + .04, .08), (s * w, 0, ZW + .55), b, pai=v, bis=.02, eixo=1); caixa('ld3', (.11, L_, .09), (s * w, 0, ZW + .02), c, pai=v, bis=.01, eixo=1); [caixa('fr', (2 * w, .09, .56), (0, s * L_ / 2, ZW + .24), a, pai=v, bis=.02), caixa('fr2', (2 * w + .1, .13, .08), (0, s * L_ / 2, ZW + .55), b, pai=v, bis=.02)]
    for s in (-1, 1):
        for y in np.arange(-3.6, 3.7, 1.2): cil('est', .13, .03, (s * (w + .05), y, ZW + .26), b, (0, R90, 0), 24, pai=v); cil('est2', .07, .035, (s * (w + .055), y, ZW + .26), c, (0, R90, 0), 20, pai=v)
    H = ZW + 2.55; PO = [(sx * w, sy * L_ / 2) for sx in (-1, 1) for sy in (-1, 1)]
    for i, (x, y) in enumerate(PO): cil('po', .045, 2.5, (x, y, ZW + 1.25), c, n=14, pai=v); esfera('bo', .09, (x, y, H + .03), b, v, 16); genda([(x + .07 * math.cos(t), y + .07 * math.sin(t), ZW + .5 + t * .11) for t in np.linspace(0, 18, 50)], .038, v, i)
    for s in (-1, 1): genda([(s * w, -L_ / 2 + L_ * u, H - .50 * abs(math.sin(u * math.pi * 3))) for u in np.linspace(0, 1, 31)], .048, v, 5 + s)
    cs = ('#3EB0A0', '#FFC83E', '#F2F0E8', '#F2701A', '#5A7AE0')
    for k, (a_, b_) in enumerate((((-w, -L_ / 2), (w, L_ / 2)), ((w, -L_ / 2), (-w, L_ / 2)))):
        P = [np.array([a_[0] + (b_[0] - a_[0]) * u, a_[1] + (b_[1] - a_[1]) * u, H - .28 * 4 * u * (1 - u)]) for u in np.linspace(0, 1, 23)]; tubo('fl', P, .012, c, 6, v); [malha('bd', [tuple(P[i]), tuple(P[i + 1]), tuple((P[i] + P[i + 1]) / 2 - [0, 0, .28])], [(0, 1, 2)], j_('bd' + cs[(i + k) % 5], cs[(i + k) % 5], rug=.9, emi=.06), pai=v) for i in range(22)]
    [truque(y, v, gira) for y in (-2.6, 2.6)]; return v
def trem_b(pos, q0, q1, roda=None, nome='BARAAT', carros=2, festa=True, farol=lambda q: .6, trava=None):
    """the wedding train: orange engine with garlands, step plate, party wagon, blue coaches. pos(q) = y of the nose"""
    v = vazio('trem_b'); g = (lambda e: tomba(e, lambda q, p=tuple(e.location): (p, (-roda(q) / .46, 0, 0)), q0, q1)) if roda else None; loco((0, 0, 0), v, 'lar', farol, nome, g); degrau_n(v)
    if festa: engate(-LL - VAO / 2, v); carro_f((0, meio_f(), 0), v, q0, q1, g)
    for k in range(carros): vagao_p((0, centro_b(k), 0), v, 'azul', 'meio', 'meio', g, q0, q1, k + 1); engate(centro_b(k) + LC / 2 + VAO / 2, v)
    tomba(v, lambda q: ((.010 * math.sin(q * .9) * bool(roda), pos(q), .010 * math.sin(q * 1.3) * bool(roda)), (0, .005 * math.sin(q * .7) * bool(roda), 0)), q0, q1); return v
def expresso_v(pos, q0, q1, roda, n=4, x=X2, farol=lambda q: 1.4):
    """the other train, comes towards -y on the second line. pos(q) = y of its nose"""
    a = vazio('expr'); v = vazio('expr_g', (0, 0, 0), a); v.rotation_euler = (0, 0, math.pi); g = lambda e: chaves(e, 'rotation_euler', [(q0 - 2, (0, 0, 0)), (q1 + 2, (-(roda * (q1 - q0 + 4)) / .46, 0, 0))]); loco((0, 0, 0), v, 'verd', farol, 'EXPRESS', g); engate(-LL - VAO / 2, v)
    for k in range(n): vagao_p((0, centro(k), 0), v, 'verm', 'x' if k == n - 1 else 'meio', 'meio', g, q0, q1, 20 + k); k < n - 1 and engate(centro(k) - PASSO / 2, v)
    tomba(a, lambda q: ((x + .014 * math.sin(q * 1.1), pos(q), .012 * math.sin(q * 1.7)), (0, .007 * math.sin(q * .8), 0)), q0, q1); L_ = luz((0, 0, 3.), 700, '#FFF2C8', .3); PC3.EXTRA.append(lambda q: setattr(L_, 'location', (x + .2, pos(q) - 3.4, 3.2))); return a
# ---------------------------------------------------------------- engine cab from inside
def cabine_l(q0, q1, puxa, porta=lambda q: 0., corre=None):
    """engine cab seen through the front window: desk with gauges and a big red lever (grip = ponta_l), side windows with moving land, back wall, door on the left (x < 0) that the fat man squeezes through. corre(q) = metres travelled"""
    pa, pb, pr = j_('cab_p', '#8FC4B4', rug=.55), j_('cab_b', '#F2E2BE', rug=.6), PRETO_(); X, Y0, Y1, H = CX, CY0, CY1, CH_; caixa('piso', (2 * X + .4, Y1 - Y0 + .4, .08), (0, (Y0 + Y1) / 2, -.04), j_('cab_c', '#6A5A66', rug=.8), bis=0); caixa('teto', (2 * X + 1.4, 4.4, .08), (0, Y0 + 2.0, H + .04), pb, bis=0)
    caixa('fundo1', (2 * X, .08, 1.12), (0, Y0, .56), pa, bis=0); caixa('fundo2', (2 * X, .08, H - 1.12), (0, Y0, 1.12 + (H - 1.12) / 2), pb, bis=0); caixa('friso', (2 * X, .10, .06), (0, Y0 + .02, 1.12), LATAO_(), bis=.01)
    def lado(s, furos):
        """side wall with openings (y0, y1, z0, z1)"""
        ys = sorted({Y0, Y1} | {y for f in furos for y in f[:2]}); 
        for a, b in zip(ys, ys[1:]):
            z = 0.
            for f in sorted([f for f in furos if f[0] <= a and f[1] >= b], key=lambda f: f[2]): f[2] > z and caixa('pl', (.08, b - a, f[2] - z), (s * X, (a + b) / 2, (z + f[2]) / 2), pa if f[2] < 1.4 else pb, bis=0); z = f[3]
            caixa('pl', (.08, b - a, H - z), (s * X, (a + b) / 2, (z + H) / 2), pb if z > .5 else pa, bis=0)
        for f in furos: [caixa('mo', d, p, j_('cab_m', '#C8443A', rug=.5), bis=.012) for d, p in (((.13, f[1] - f[0] + .12, .07), (s * X, (f[0] + f[1]) / 2, f[3] + .02)), ((.13, .07, f[3] - f[2]), (s * X, f[0], (f[2] + f[3]) / 2)), ((.13, .07, f[3] - f[2]), (s * X, f[1], (f[2] + f[3]) / 2)))]; f[2] > .3 and caixa('mo', (.18, f[1] - f[0] + .16, .06), (s * X, (f[0] + f[1]) / 2, f[2]), j_('cab_m', '#C8443A', rug=.5), bis=.012)
    lado(1, [(-1.25, -.05, 1.12, 2.05)]); lado(-1, [(-1.30, -.52, 0., 2.10), (-.30, .45, 1.12, 2.05)])
    # back wall: switch box, extinguisher, calendar, fan, pot plant, hook with a lunch box
    caixa('qd', (.72, .14, .86), (.72, Y0 + .10, 1.60), j_('quadro', '#5E7A8A', rug=.5), bis=.03); [cil('bt', .045, .05, (.50 + .15 * i, Y0 + .19, 1.84 - .20 * j), j_('bt%d' % ((i + j) % 4), ('#E8443A', '#FFCB1F', '#3AA86A', '#F2EDE2')[(i + j) % 4], rug=.3, emi=.35), (R90, 0, 0), 18, pai=None, bis=.01) for i in range(4) for j in range(3)]; cil('ext', .10, .46, (1.20, Y0 + .20, .72), j_('ext', '#E8322E', rug=.3), n=24, bis=.03); cil('ext2', .04, .10, (1.20, Y0 + .20, 1.0), pr, n=12)
    caixa('cal', (.46, .02, .62), (-.05, Y0 + .055, 1.66), j_('papel', '#FFFDF4', rug=.9), bis=0); caixa('cal2', (.46, .03, .20), (-.05, Y0 + .06, 1.87), j_('cal_v', '#E8325A', rug=.7), bis=0); muitos('cal3', (.040, .02, .035), [(-.21 + .064 * i, Y0 + .068, 1.68 - .07 * j) for i in range(6) for j in range(5)], j_('cal_c', '#7A6E84', rug=.9)); nv = [(-.95 + .30 * i, Y0 + .055, 1.85) for i in range(2)]
    f = vazio('ventil', (-.72, Y0 + .30, 2.05)); [torno('vg', [(rr, -.008), (rr + .012, 0), (rr, .008), (rr - .012, 0), (rr, -.008)], (0, .05 * k, 0), ACO_(), (R90, 0, 0), 30, f) for rr in (.10, .20) for k in (0, 1)]; h = vazio('hel', (0, .02, 0), f); [caixa('pa', (.17, .008, .08), (.09 * math.cos(a), 0, .09 * math.sin(a)), j_('hel', '#3EB0A0'), (0, -a, 0), pai=h, bis=0) for a in (0, 2.09, 4.19)]; chaves(h, 'rotation_euler', [(q0, (0, 0, 0)), (q1, (0, (q1 - q0) * .5, 0))])
    # desk
    caixa('mesa', (2 * X - .1, .62, .10), (0, .34, .97), j_('mesa', '#3E6E8A', rug=.4), bis=.03); caixa('mesa2', (2 * X - .1, .10, .92), (0, .60, .48), j_('mesa_f', '#2E5468', rug=.5), bis=.02); cb = vazio('consola', (-.55, .46, 1.02)); cb.rotation_euler = (.0, 0, 0)
    for i, x in enumerate((-.98, -.62, -.26)): cil('mg', .145, .10, (x, .42, 1.17), LATAO_(), (R90, 0, 0), 30, bis=.02); cil('mg2', .12, .02, (x, .475, 1.17), j_('mostr_b', '#FFFDF2', emi=.25), (R90, 0, 0), 30); (caixa('mg4', (.10, .06, .12), (x, .42, 1.05), pr, bis=.01), caixa('mg5', (.018, .012, .09), (x + .02, .488, 1.19), j_('verm_l', '#F0302A', rug=.25, esp=.7, emi=.12), (0, .6 + x, 0), bis=0), cil('mg6', .018, .014, (x, .49, 1.17), pr, (R90, 0, 0), 12))
    caixa('base_a', (.34, .62, .12), (ALV[0], ALV[1] + .02, ALV[2] + .03), j_('mesa_f', '#2E5468', rug=.5), bis=.03); caixa('rasgo', (.07, .54, .02), (ALV[0], ALV[1] + .02, ALV[2] + .095), pr, bis=0); a = vazio('alav', ALV); cil('ha', .026, .36, (0, 0, .18), ACO_(), n=16, pai=a); esfera('pu', .085, (0, 0, .38), j_('verm_l', '#F0302A', rug=.25, esp=.7, emi=.12), a, 22); solta(a, lambda q: (ALV, (-(.55 - 1.15 * puxa(q)), 0, 0)), q0, q1); [caixa('sb', (.05, .05, .012), (.86 + .13 * i, .30, 1.028), j_('bt%d' % i, ('#E8443A', '#FFCB1F', '#3AA86A')[i], rug=.3, emi=.35), bis=.008) for i in range(3)]
    luz((.3, -.1, 2.1), 17, '#FFE2B0', .5); luz((.2, 1.9, 1.9), 60, '#FFD8A8', .9)
    # the land outside
    g = vazio('fora_c'); r = rg(5); [L.serra(c, d, hh, -180, 180, s, z=z) for d, hh, c, s, z in ((900, 150, '#D8A0B4', 3, -60), (420, 66, '#B4849E', 9, -30))]; malha('ch_f', [(-260, -260, -2.2), (260, -260, -2.2), (260, 260, -2.2), (-260, 260, -2.2)], [(0, 1, 2, 3)], capim_m('ch_verde', '#7E9A3E', '#A8B84E', '#D8C862', NEB_S)); P = np.array([(s * r.uniform(9, 30), y, -2.4) for y in np.arange(-70, 90, 3.2) for s in (-1, 1)]); o = pinheiros(P, r.uniform(4.5, 8, len(P)), 4, pal=('#4E7A4A', '#5E8E4E', '#3E6A52', '#7E9A4E')); o.parent = g; corre and solta(g, lambda q: ((0, -corre(q), 0), (0, 0, 0)), q0, q1)
# ---------------------------------------------------------------- hill cut open: one line, one ring
def morro_c(q0, q1, brilha=lambda q: 0.):
    """green hill cut open along the only line: layers of earth, lit tunnel, pines on top. brilha(q) = golden line on the rails"""
    s = No('ch_corte'); v = s.tc.outputs['Object']; Z = s.sep(v)[2]; n = s.ru(v, (.10, .10, .22), 5, .6); g = s.ru(v, 1.5, 4, .65); h = s.ma('ADD', Z, s.ma('MULTIPLY', n, 5.)); c = s.mi(s.fx(h, 3.4, 4.), '#6E5058', '#8E6A62'); c = s.mi(s.fx(h, 8.4, 9.), c, '#B08A6A'); c = s.mi(s.fx(h, 12.8, 13.4), c, '#8A5E4A'); c = s.mi(s.fx(h, 16.6, 17.2), c, '#5E4238'); c = s.mi(s.fx(g, .56, .72, 0, .45), c, '#6E4A40'); s.relevo(g, .6, .12); mt = s.fim(c, .95, .1)
    B = BX_; R = 2.75; zt = 2.6; xs = np.linspace(-46, 46, 185); top = perfil(xs); yf = -2.6
    tz = lambda x: (zt + R) if abs(x) < B + .01 else None
    V = []; F = []
    for x, z in zip(xs, top): V += [(x, yf, max(min(z, zt + R), -.62) if abs(x) < B else -.62), (x, yf, max(z, -.62))]
    F = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(len(xs) - 1)]; malha('face', V, np.array(F), mt)
    gr = capim_m('ch_verde', '#7E9A3E', '#A8B84E', '#D8C862', None); ys = np.r_[np.linspace(yf, 0, 5), np.geomspace(1.5, 70, 26)]; X, Y = np.meshgrid(xs, ys); r0 = ru3(np.stack([X, Y, 0 * X], -1), .15, 2); Zt = np.maximum(perfil(X) * np.exp(-(np.maximum(Y - 3, 0) / 34) ** 2), -.62) + r0 * .7 * np.clip((Y - yf) / 4, 0, 1) * (perfil(X) > 0); I = np.arange(X.size).reshape(X.shape); malha('topo', np.c_[X.ravel(), Y.ravel(), Zt.ravel()], np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4), gr, liso=True)
    malha('chao_c', [(-300, -60, -.64), (300, -60, -.64), (300, yf + .1, -.64), (-300, yf + .1, -.64)], [(0, 1, 2, 3)], gr); pt = [(x, yf - .06, z - .10) for x, z in zip(xs, top) if z > -.4]; tubo('borda_g', pt, .34, gr, 10)
    st = granito('ch_pedra', ('#B49C90', '#D2BCA8', '#EEDCC6'), .9, '#76646A', neb=None, mancha='#C89A78', forca=.7, racha=.1); ad = m_('adu2', '#A88E88', rug=.9)
    # tunnel: back wall, vault, warm lamps
    malha('par_t', [(-B, 2.4, -.7), (B, 2.4, -.7), (B, 2.4, zt + R), (-B, 2.4, zt + R)], [(0, 1, 2, 3)], mtex('ch_tij', 'pedra2' if False else 'areia2', (.4, .4), rug=.9, tinta='#6E5468', cor_mul=1.)); caixa('abob', (2 * B, 5.0, .30), (0, -.1, zt + R + .12), ad, bis=0); [caixa('arco_b', (.40, 5.1, .34), (x, -.1, zt + R - .02), ad, bis=.05) for x in np.arange(-B, B + .1, B / 4)]; [caixa('pil_b', (.44, .34, zt + R + .6), (x, 2.3, (zt + R) / 2 - .35), ad, bis=.04) for x in np.arange(-B, B + .1, B / 4)]
    for sg in (-1, 1): caixa('boca_v', (.9, 5.6, .8), (sg * (B + .2), -.1, zt + R + .36), ad, bis=.08); [caixa('boca_l', (.9, .5, .60), (sg * (B + .2), 2.6, -.4 + .62 * j), ad, bis=.04) for j in range(10)]
    for i, x in enumerate(np.arange(-B + B / 4 * .5, B, B / 4)): esfera('lp', .16, (x, 2.0, zt + R - .75), j_('lamp_t', '#FFE2A0', emi=4.), None, 16); i % 2 == 0 and luz((x + 1.4, -.9, zt + R - .7), 95, '#FFC070', .5)
    w = vazio('gira'); via_y = lambda y: 0.; a = set(bpy.data.objects); via_c('c', lambda y: 0., -62, 62, 0., soltas=0); [setattr(o, 'parent', w) for o in list(bpy.data.objects) if o not in a]; w.rotation_euler = (0, 0, -R90)
    br = emis('ch_brilho', '#FFD23E', lambda q: 4.5 * brilha(q), '#C4CCDA'); [caixa('lb', (2 * B + 16, .13, .05), (0, sy * .75, .012), br, bis=0) for sy in (-1, 1)]
    r = rg(6); n = 46; x = r.uniform(-13, 13, n); y = r.uniform(1., 26, n); z = np.maximum(perfil(x) * np.exp(-(np.maximum(y - 3, 0) / 34) ** 2), -.62); pinheiros(np.c_[x, y, z - .5], r.uniform(3.0, 5.6, n), 7, pal=('#4E7A4A', '#5E8E4E', '#3E6A52', '#7E9A4E')); [N.arvore((x, 6 + abs(x) * .1, -.62), 2.3, i, pal=('#7E9A3E', '#A8B04A', '#6A8A3E', '#C8B050')) for i, x in enumerate((-27, -21, 20, 28))]; pedras('pd_c', np.c_[(xp := r.uniform(-9, 9, 60)), np.full(60, yf - .02), 7 + (perfil(xp) - 8.2) * r.random(60)], r.uniform(.15, .5, 60), 3, 1, pal=['#D8C4AE', '#B89A84', '#7E6460']); pedras('pd_g', np.c_[r.uniform(-8.5, 8.5, 11), np.full(11, yf + .25), r.uniform(7.5, 13.5, 11)], r.uniform(.5, 1.0, 11), 9, 2, pal=['#B8A498', '#A08C84', '#C8B4A0'], ach=(.6, .85), irr=(.3, .15))
    P = np.array([(a_, yf - r.uniform(.3, 4), -.62) for a_ in r.uniform(-40, 40, 200)]); VD.capim(P, r.uniform(.3, .7, 200), 3, ('#8EA848', '#A8B84E', '#6E8E3E', '#D8CC6A'), (8, 14)); [L.serra(c_, d, hh, -80, 80, sd, z=zz_) for d, hh, c_, sd, zz_ in ((1500, 260, '#D8A0B4', 3, -90), (800, 120, '#B4849E', 9, -50))]
def trem_x(pos, q0, q1, cor='lar', cl='azul', lado=1, n=1, roda=None):
    """short train on the cut-open hill; lado = 1 drives to +x, -1 to -x. pos(q) = x of its nose"""
    a = vazio('tx'); v = vazio('txg', (0, 0, 0), a); v.rotation_euler = (0, 0, -R90 * lado); loco((0, 0, 0), v, cor, lambda q: 1., None); cor == 'lar' and degrau_n(v); engate(-LL - VAO / 2, v)
    for k in range(n): vagao_p((0, centro(k), 0), v, cl, 'meio', 'meio', None, q0, q1, 3 + k); k and engate(centro(k) + PASSO / 2, v)
    tomba(a, lambda q: ((pos(q), 0, .02 * math.sin(q * .9)), (0, 0, 0)), q0, q1); return a
# ---------------------------------------------------------------- the wedding
MX, MY = 0., 11.                             # middle of the stage
def jardim_c(q0, q1, porta=True, manch=True):
    """garden at night: lawn, string lights, gate with a carpet (y = 0), stage with a golden sofa further back"""
    g = capim_m('ch_verde_n', '#4E8A4E', '#6EA85A', '#8EB866', None); malha('gramado', [(-90, -60, -.01), (90, -60, -.01), (90, 90, -.01), (-90, 90, -.01)], [(0, 1, 2, 3)], g); r = rg(3); n = 500; x = r.uniform(-7, 7, n); y = r.uniform(-9, 14, n); ok = np.abs(x) > 1.3; VD.capim(np.c_[x, y, 0 * x][ok], r.uniform(.05, .13, int(ok.sum())), 3, ('#5E9A4E', '#7EB85E', '#4E8A4E'), (6, 10))
    tp = j_('tapete', '#C8284E', rug=.95); malha('tap', [(-1.15, -14, .012), (1.15, -14, .012), (1.15, 9.2, .012), (-1.15, 9.2, .012)], [(0, 1, 2, 3)], tp); ou = j_('ouro', '#FFC83E', rug=.4, emi=.08); [malha('tapf', [(s * 1.06 - .05, -14, .016), (s * 1.06 + .05, -14, .016), (s * 1.06 + .05, 9.2, .016), (s * 1.06 - .05, 9.2, .016)], [(0, 1, 2, 3)], ou) for s in (-1, 1)]
    a = j_('pano_r', '#E8325A', rug=.8); b = j_('pano_o', '#FFC83E', rug=.6, emi=.1); w, h = 4.6, 3.5
    if porta:
        for s in (-1, 1): torno('pl', [(.26, 0), (.22, .2), (.18, h * .5), (.22, h - .1), (.32, h), (.001, h)], (s * w / 2, 0, 0), a, n=22); [torno('an', [(.21, -.05), (.255, 0), (.21, .05)], (s * w / 2, 0, z), b, n=22) for z in (.25, h * .5, h - .25)]; genda([(s * w / 2 + .24 * math.cos(t), .24 * math.sin(t), .3 + t * .16) for t in np.linspace(0, 18, 60)], .055)
        A = np.linspace(0, math.pi, 25); V = []
        for t in A: V += [(-math.cos(t) * w / 2, -.15, h + .9 * math.sin(t)), (-math.cos(t) * w / 2, -.15, h - .15 + .42 * math.sin(t) - .10 * abs(math.sin(t * 6)))]
        malha('arco', V, np.array([(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(24)]), a, liso=True); genda([(-math.cos(t) * w / 2, -.2, h + .02 + .92 * math.sin(t)) for t in A], .065); [genda([(-w / 2 + w * i / 5 + w / 5 * u, -.2, h + .30 * math.sin(math.pi * (i + u) / 5) - .55 * 4 * u * (1 - u)) for u in np.linspace(0, 1, 8)], .045, None, i) for i in range(5)]
    if manch:
        md = _taboa('ch_palco', '#C8785A', .5, 2.0); caixa('palco', (7.2, 3.6, .36), (MX, MY, .18), md, bis=.02); caixa('palcof', (7.3, .10, .34), (MX, MY - 1.82, .17), a, bis=.02); [caixa('deg', (2.4, .40, .18), (MX, MY - 2.0, .09), md, bis=.02)]; genda([(MX - 3.6 + 7.2 * u, MY - 1.90, .30 - .12 * abs(math.sin(u * math.pi * 7))) for u in np.linspace(0, 1, 50)], .05)
        bk = MY + 1.5; n = 23; X = np.linspace(-3.5, 3.5, n * 4); [malha('cort', [(x, bk + .10 * math.sin(x * 9), z) for z in (.36, 4.0) for x in X], np.array([(i, i + 1, i + 1 + len(X), i + len(X)) for i in range(len(X) - 1)]), j_('cortina', '#8E3A8A', rug=.85), liso=True)]; k = 340; t = r.uniform(0, 1, k); an = t * math.pi; pedras('flores_f', np.c_[-np.cos(an) * 2.5 + r.normal(0, .16, k), np.full(k, bk - .22) + r.normal(0, .08, k), 1.55 + np.sin(an) * 1.9 + r.normal(0, .16, k)], r.uniform(.09, .19, k), 5, 2, pal=['#FFFFFF', '#FFD8E4', '#FF9AC0', '#F8E6B0', '#F05A8A'], ach=(.8, 1.), irr=(.3, .15)); [pedras('flores_l', np.c_[s * 2.5 + r.normal(0, .17, 90), np.full(90, bk - .22) + r.normal(0, .08, 90), r.uniform(.4, 1.6, 90)], r.uniform(.09, .19, 90), 6 + s, 2, pal=['#FFFFFF', '#FFD8E4', '#FF9AC0', '#F8E6B0', '#F05A8A'], ach=(.8, 1.), irr=(.3, .15)) for s in (-1, 1)]
        sf, ve = LATAO_(), j_('veludo', '#C8284E', rug=.8); almof('ass', (2.5, .80, .26), (MX, MY + .62, .70), ve, .09); almof('enc', (2.5, .22, .95), (MX, MY + 1.02, 1.22), ve, .09); [almof('br', (.20, .86, .52), (MX + s * 1.32, MY + .60, .84), sf, .08) for s in (-1, 1)]; tubo('enc_o', [(MX + x, MY + 1.0, 1.70 + .26 * math.cos(x * 1.25)) for x in np.linspace(-1.27, 1.27, 21)], .060, sf, 12); [tubo('pe', [(MX + sx * 1.22, MY + .62 + sy * .32, .36), (MX + sx * 1.18, MY + .62 + sy * .32, .60)], .05, sf, 10) for sx in (-1, 1) for sy in (-1, 1)]; [planta_v((MX + s * 3.1, MY - 1.1, .36), i) for i, s in enumerate((-1, 1))]
    # string lights over the garden, far trees with lights
    cs = ('#FFE2A0', '#FFC0D8', '#C8F0E0'); L_ = []
    for k, (p, q_) in enumerate((((-6., -7., 4.4), (6., -4., 4.6)), ((6., -4., 4.6), (-6., -1., 4.7)), ((-6., -1., 4.7), (6., 3., 4.8)), ((6., 3., 4.8), (-6., 6.5, 5.0)), ((-6., 6.5, 5.), (6., 9.5, 5.1)))):
        P = [np.array(p) + (np.array(q_) - np.array(p)) * u - np.array([0, 0, 1.1 * 4 * u * (1 - u)]) for u in np.linspace(0, 1, 25)]; tubo('fl', P, .010, PRETO_(), 5); [esfera('lz', .055, tuple(x_ - [0, 0, .07]), j_('lz%d' % (i % 3), cs[i % 3], emi=6.), None, 10) for i, x_ in enumerate(P[1:-1])]
    [cil('mst', .06, 5.2, (s * 6., y, 2.6), j_('mastro', '#F2E2BE', rug=.6), n=12) for s, y in ((-1, -7.), (1, -4.), (-1, -1.), (1, 3.), (-1, 6.5), (1, 9.5))]; [N.arvore((x, y, 0), s_, i, pal=('#3E6A5A', '#4E8060', '#2E5448', '#6A9A6A')) for i, (x, y, s_) in enumerate(((-9.5, 2, 2.3), (9.8, 6, 2.4), (-10.5, 12, 2.5), (10.5, -4, 2.2), (-6.8, 17, 2.6), (6.6, 18, 2.6), (0.5, 21, 2.8)))]; morros(-3); [luz(p, e, c, .6) for p, e, c in (((0, -5., 4.2), 150, '#FFDCA8'), ((-3, 2., 4.2), 130, '#FFD0B0'), ((2.5, 8., 3.8), 200, '#FFDCA8'), ((-2.5, 8.2, 3.6), 140, '#FFC8D8'))]
    # tables
    for x, y in ((-3.9, 4.6), (4.1, 5.6)): cil('tb', .62, .04, (x, y, .78), j_('toalha_b', '#FFF6E8', rug=.9), n=36); torno('tb2', [(.62, .78), (.66, .5), (.70, .12), (.001, .12)], (x, y, 0), j_('toalha_b', '#FFF6E8', rug=.9), n=36); pedras('ld', np.c_[x + r.normal(0, .16, 22), y + r.normal(0, .16, 22), np.linspace(.86, 1.02, 22)], np.full(22, .062), 4, 2, pal=['#F0A030', '#E88A1E'], ach=(.95, 1.), irr=(.03, .02))
