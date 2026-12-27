# tampa3d.py : small-town main street with real manholes (square or round lids that can fall in), bronze statue, chain, brick tunnel under the street with light shafts, street cut open, kitchen, garbage truck
from lixeira3d import *
import paisagem as PA, pecas3 as PC3, paris as PR
from lixeira3d import _loft_, tuple_c
from elevador3d import _liso
from tampa_medidas import *
Q_ = lambda c: plano.CLIPES[c]['q']
FRM = lambda: ferro_velho('tp_aro', '#4A4E60', '#6E7488', '#9A6A4A')
def ferro_n(nome='tp_ferro', a='#3F6FC0', b='#5E94E6', fer='#2C4C8A'):
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); v = s.tc.outputs['Object']; n = s.ru(v, 6., 5, .65); f = s.ru(v, 2.1, 5, .7); c = s.mi(s.fx(n, .3, .7), a, b); c = s.mi(s.fx(f, .58, .70, 0, .5), c, fer); s.relevo(n, .3, .02); s.b.inputs['Metallic'].default_value = .25; return s.fim(c, .42, .6)
LATT = lambda: mat('tp_lat', '#FFC93E', rug=.35, met=.15, esp=.6, emi=.22)
def tampa_q(p=(0, 0, 0), pai=None, s=1., rot=(0, 0, 0)):
    """the mayor's square lid: blue iron, raised blocks, golden rim and golden square in the middle. Origin = middle of its top face"""
    v = vazio('tampaq', p, pai); v.scale = (s,) * 3; v.rotation_euler = rot; m, g = ferro_n(), LATT(); caixa('tq', (LS, LS, TS), (0, 0, -TS / 2), m, pai=v, bis=.012); w = .085
    for a, b, d in ((0, 1, (LS - .02, w, .014)), (0, -1, (LS - .02, w, .014)), (1, 0, (w, LS - .02, .014)), (-1, 0, (w, LS - .02, .014))): caixa('bq', d, (a * (LS / 2 - w / 2 - .01), b * (LS / 2 - w / 2 - .01), .004), g, pai=v, bis=.004)
    n = 6; k = (LS - .24) / n
    for i in range(n):
        for j in range(n):
            if i in (2, 3) and j in (2, 3): continue
            caixa('gq', (k * .66, k * .66, .020), (-LS / 2 + .12 + k * (i + .5), -LS / 2 + .12 + k * (j + .5), .004), m, pai=v, bis=.008)
    caixa('cq', (k * 1.55, k * 1.55, .024), (0, 0, .006), g, pai=v, bis=.008); caixa('cq2', (k * .95, k * .95, .026), (0, 0, .009), m, pai=v, bis=.006); [caixa('fq', (.10, .035, .022), (0, sg * (LS / 2 - .155), .008), mat('tp_pr', '#15131C', rug=.8), pai=v, bis=.004) for sg in (-1, 1)]; return v
def tampa_r(p=(0, 0, 0), pai=None, s=1., rot=(0, 0, 0)):
    """round lid of the same family"""
    v = vazio('tampar', p, pai); v.scale = (s,) * 3; v.rotation_euler = rot; m, g = ferro_n('tp_ferro_r', '#C8503E', '#EC7A5C', '#8A3228'), LATT(); cil('tr', RL, TS, (0, 0, -TS / 2), m, n=64, pai=v, bis=.012); torno('br', [(RL - .062, -.004), (RL - .062, .012), (RL - .012, .012), (RL - .012, -.004)], (0, 0, 0), g, n=64, pai=v)
    for R, n in ((.40, 18), (.28, 12), (.17, 7)): [caixa('gr', (.085, .070, .020), (R * math.cos(a), R * math.sin(a), .004), m, (0, 0, a), pai=v, bis=.008) for a in np.linspace(0, 2 * PI, n, endpoint=False)]
    cil('cr', .095, .024, (0, 0, .006), g, n=36, pai=v, bis=.006); cil('cr2', .055, .026, (0, 0, .009), m, n=30, pai=v, bis=.005); return v
def poco(p, redondo=False, fundo=3.2, aro=True, escuro=True):
    """iron frame with its ledge and the brick shaft going down. p = middle at street level"""
    v = vazio('poco', p); f = FRM(); tj = mtex_('tp_tij', 'tijolo', (.9, .9), alt='tijolo', fb=.5, rug=.95, tinta='#A8706A', cor_mul=.85); h, l, z1 = HS / 2, LS / 2 + .012, -TS - .004
    if redondo:
        torno('ar', [(RL + .012, z1), (RL + .012, .006), (RL + .10, .006), (RL + .10, -.05)], (0, 0, 0), f, n=64, pai=v); torno('ab', [(RL + .012, z1), (RH, z1), (RH, z1 - .10)], (0, 0, 0), f, n=64, pai=v); o = torno('sh', [(RH, z1 - .10), (RH, -fundo)], (0, 0, 0), tj, n=48, pai=v); a = np.linspace(0, 2 * PI, 65); b_ = LS / 2 + .16; q_ = [(b_ * math.cos(t) / max(abs(math.cos(t)), abs(math.sin(t))), b_ * math.sin(t) / max(abs(math.cos(t)), abs(math.sin(t)))) for t in a]; malha('canto', [(x, y, .004) for x, y in q_] + [((RL + .09) * math.cos(t), (RL + .09) * math.sin(t), .004) for t in a], [(i, i + 1, 66 + i, 65 + i) for i in range(64)], mtex_('tp_par2', 'paralele', (.9, .9), rug=.9, tinta='#B8A8A8', cor_mul=1.1), [z for i in range(64) for z in (q_[i], q_[i + 1], (RL * math.cos(a[i + 1]), RL * math.sin(a[i + 1])), (RL * math.cos(a[i]), RL * math.sin(a[i])))], pai=v)
    else:
        q = lambda a, z: [(-a, -a, z), (a, -a, z), (a, a, z), (-a, a, z)]
        def anel_(a0, z0, a1, z_1, m, uv=None): V = q(a0, z0) + q(a1, z_1); malha('aq', V, [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)], m, [x for i in range(4) for x in ((0, z0), (2 * a0, z0), (2 * a0, z_1), (0, z_1))] if uv else None, pai=v)
        if aro: anel_(l + .09, .006, l, .006, f); anel_(l + .09, .006, l + .09, -.05, f)
        anel_(l, .006, l, z1, f); anel_(l, z1, h, z1, f); anel_(h, z1, h, z1 - .10, f); anel_(h, z1 - .10, h, -fundo, tj, True)
    if escuro: caixa('fu', (1.2, 1.2, .02), (0, 0, -fundo), mat('tp_esc', '#0E0C16', rug=1.), pai=v, bis=0)
    return v
def pavimento(ys, x0, x1, y0, y1, m, lado=HS / 2 + .06, xc=0., z=0.):
    """flat paving with a square opening round every (xc, y)"""
    X = [x0, xc - lado, xc + lado, x1]; Y = [y0]; [Y.extend((y - lado, y + lado)) for y in sorted(ys)]; Y.append(y1); V = [(x, y, z) for y in Y for x in X]; F = []; uv = []; fu = {2 * i + 1 for i in range(len(ys))}
    for j in range(len(Y) - 1):
        for i in range(3):
            if i == 1 and j in fu: continue
            f = (j * 4 + i, j * 4 + i + 1, (j + 1) * 4 + i + 1, (j + 1) * 4 + i); F.append(f); uv += [(V[k][0], V[k][1]) for k in f]
    return malha('pav', V, F, m, uv)
def ceu_r(hora):
    """dia, tarde, noite, manha"""
    if hora == 'dia': mundo('ceu4_dia', amb='#9DBcF4'.upper(), forca=.74, rot=150, chao='#C8B09A'); sol(plano.SOL, 4.0, '#FFE8C2')
    elif hora == 'tarde': mundo('ceu4_por', amb='#B9A2E6', forca=.80, rot=60, chao='#C48C74'); sol(plano.SOLT, 2.9, '#FFC48A')
    elif hora == 'manha': mundo('ceu4_por', amb='#C8B4F0', forca=.92, rot=200, chao='#D8A088'); sol(plano.SOLM, 3.2, '#FFD29A')
    else: mundo('ceu4_noite', amb='#7E92F2', forca=.62, rot=30, chao='#4A4688'); sol(plano.SOLN, .95, '#A8BCFF', ang=1.5)
def rua_t(hora='dia', y0=-14., y1=46., ys=None, redondas=False, lojas=6, postes=True, luzes=True, bandeiras=True, fim=True, y_loja=-6.):
    """the whole main street: cobbles with manholes, pavements, toy-town shops, lamps, trees at the end. Returns nothing; put lids on YC yourself"""
    ys = YC if ys is None else ys; ceu_r(hora); neb = dict(dia=('#CFE2F2', 60, 500, .6), tarde=('#F2C8B0', 60, 500, .6), manha=('#F6D0B8', 60, 500, .6), noite=('#4A5AA8', 40, 260, .7))[hora]
    pd = mtex_('tp_par', 'paralele', (.34, .34), rug=.85, tinta='#E6D8D4', cor_mul=1.30, neblina=neb); cg = mtex_('tp_pas', 'paver', (.5, .5), rug=.9, tinta='#FFE0C0', cor_mul=1.22, neblina=neb); gu = mat('tp_guia', '#F2E6DC', rug=.85)
    pavimento(ys, -RUA, RUA, y0 - 10, y1 + 30, pd); [poco((0, y, 0), redondas) for y in ys]
    for s in (-1, 1): malha('cal', [(s * RUA, y0 - 10, .13), (s * (FACH + 6), y0 - 10, .13), (s * (FACH + 6), y1 + 30, .13), (s * RUA, y1 + 30, .13)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], cg, [(0, 0), (8.5, 0), (8.5, 100), (0, 100)] if s > 0 else [(0, 100), (8.5, 100), (8.5, 0), (0, 0)]); caixa('gui', (.20, y1 - y0 + 40, .17), (s * RUA, (y0 + y1) / 2, .055), gu, bis=.03, eixo=1)
    for i in range(lojas):
        for s in (-1, 1): k = i * 2 + (s > 0); loja((s * (FACH + 1.5), y_loja + i * 4.5, .1), 4.4, 5.2 + .55 * (k % 3), -s * PI / 2, *LOJAS[(k * 5 + 1) % 6], seed=k)
    if postes: [poste_p((s * (RUA + .55), y_loja + 4.4 + i * 7.6, .13)) for i in range(4) for s in (-1, 1)]
    if hora == 'noite' and luzes:
        for i in range(4):
            for s in (-1, 1): luz((s * (RUA + .3), y_loja + 4.4 + i * 7.6, 2.75), 62, '#FFC878', .35)
        [luz((s * (FACH - .5), y_loja + i * 4.5, 1.6), 20, '#FFB868', .5) for i in range(min(lojas, 5)) for s in (-1, 1)]
    if bandeiras: [PR.bandeiras((-FACH, y, 5.2), (FACH, y, 5.2), 19, ('#F0506A', '#FFC83E', '#4AA8E8')) for y in (y_loja + 6.6, y_loja + 15.)]
    if fim: r = rg(5); [N.arvore((x, y, 0), s, i) for i, (x, y, s) in enumerate(((-3.4, 31, 1.7), (3.6, 32, 1.8), (0, 36, 2.), (-7, 35, 2.), (7.4, 36, 2.1)))]; mata(60, 160, -.5, 5, .1, PI - .1, c=(0, 0), t=(4, 8.))
def solta(v, f, q0, q1): tomba(v, f, q0, q1); return v
BRZ = lambda: _liso('tp_brz', '#B8742A', '#DA9A44', .34)
def estatua(p=(0, 0, 0), rot=0., s=1., plinto=True, corpo=True, sapatos=True):
    """bronze statue of the mayor: square hat, square mustache, one arm up, on a square plinth. Front = -y. Without corpo only his shoes stay"""
    v = vazio('estat', p); v.rotation_euler = (0, 0, rot); v.scale = (s,) * 3; b = BRZ(); b2 = _liso('tp_brz2', '#8A5426', '#A86C34', .4); z0 = PED
    if plinto:
        m = _liso('tp_marm', '#E8E0EC', '#FAF6FF', .55); caixa('p1', (1.25, 1.25, .16), (0, 0, .08), m, pai=v, bis=.02); caixa('p2', (.98, .98, PED - .30), (0, 0, .16 + (PED - .30) / 2), m, pai=v, bis=.02); caixa('p3', (1.16, 1.16, .14), (0, 0, PED - .07), m, pai=v, bis=.03); caixa('pl', (.62, .03, .34), (0, -.50, .60), b, pai=v, bis=.01)
    w = vazio('homem', (0, 0, z0), v)
    if sapatos: [almof('sp', (.24, .40, .16), (sg * .17, -.05, z0 + .08), b2, .06, pai=v) for sg in (-1, 1)]
    if corpo:
        [tubo('pe', [(sg * .17, 0, .10), (sg * .15, 0, .62)], .075, b, 14, w) for sg in (-1, 1)]; torno('tr', [(.001, .52), (.30, .54), (.34, .72), (.30, 1.05), (.24, 1.30), (.12, 1.36), (.001, 1.37)], (0, 0, 0), b, n=40, pai=w); tubo('fx', [(.30 * math.cos(t) * (1 - .1 * (1.2 - z_)), .32 * math.sin(t), z_) for t, z_ in zip(np.linspace(-2.6, -.4, 14), np.linspace(1.22, .62, 14))], .045, b2, 12, w)
        esfera('cab', (.33, .30, .31), (0, -.01, 1.62), b, w, 32); [esfera('ol', .035, (sg * .115, -.285, 1.68), b2, w, 12) for sg in (-1, 1)]; caixa('bg', (.24, .07, .09), (0, -.30, 1.54), b2, pai=w, bis=.012); caixa('ab', (.74, .74, .05), (0, 0, 1.82), b2, pai=w, bis=.012); caixa('ch', (.48, .48, .42), (0, 0, 2.05), b, pai=w, bis=.02); caixa('fc', (.50, .50, .09), (0, 0, 1.90), b2, pai=w, bis=.01)
        tubo('b1', [(.24, 0, 1.22), (.46, -.02, 1.36), (.62, -.06, 1.78)], .062, b, 14, w); esfera('m1', .085, (.64, -.06, 1.84), b, w, 18); caixa('qd', (.26, .05, .26), (.66, -.07, 2.05), LATT(), (0, .15, 0), pai=w, bis=.01); tubo('b2', [(-.24, 0, 1.22), (-.50, .0, 1.02), (-.30, -.10, .84)], .062, b, 14, w); esfera('m2', .08, (-.29, -.11, .83), b, w, 18); [esfera('bt', .028, (0, -.305 + .02 * i, .80 + .16 * i), b2, w, 10) for i in range(3)]
    return v, w
def corrente(P, r=.040, passo=.105, m=None, pai=None):
    """iron chain along the points P"""
    m = m or mat('tp_cor', '#B8C0D0', rug=.3, met=.6, esp=.7); P = np.array(P, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = max(2, int(d[-1] / passo)); T = np.linspace(0, d[-1], n); C_ = np.stack([np.interp(T, d, P[:, j]) for j in range(3)], 1); a = np.linspace(0, 2 * PI, 13)
    for i in range(n):
        u = C_[min(i + 1, n - 1)] - C_[max(i - 1, 0)]; u /= np.linalg.norm(u) + 1e-9; w = np.cross(u, [0, 0, 1.] if abs(u[2]) < .9 else [1., 0, 0]); w /= np.linalg.norm(w); z = np.cross(u, w); s = w if i % 2 == 0 else z; tubo('elo', [C_[i] + u * math.cos(t) * passo * .78 + s * math.sin(t) * r for t in a], .013, m, 6, pai)
def corda_c(a, b, barriga=.12, n=30): a, b = np.array(a, float), np.array(b, float); return [a + (b - a) * t - [0, 0, 4 * barriga * t * (1 - t)] for t in np.linspace(0, 1, n)]
def cadeado3(p, s=1., rot=0.):
    v = vazio('cad', p); v.scale = (s,) * 3; v.rotation_euler = (0, 0, rot); caixa('cc', (.22, .09, .18), (0, 0, 0), LATT(), pai=v, bis=.015); tubo('ca', [(-.07, 0, .08), (-.07, 0, .18), (-.03, 0, .235), (.03, 0, .235), (.07, 0, .18), (.07, 0, .08)], .017, mat('tp_cor', '#B8C0D0', rug=.3, met=.6, esp=.7), 8, v); caixa('cf', (.03, .10, .07), (0, 0, -.01), mat('tp_pr', '#15131C', rug=.8), pai=v, bis=0); return v
# ---------------------------------------------------------------- under the street
def feixe_v(y, x=0., z0=0., z1=ZT, m=None, cor='#FFF2C8', forca=.30, larg=HS, abre=.55):
    """slanting box of light under an open hole"""
    s = No('tp_feixe%d' % random.randint(0, 9 ** 7)); X = s.sep(s.tc.outputs['Object']); al = s.ma('MULTIPLY', s.fx(X[2], z1, z0, .10, .52), forca); s.l.new(al, s.b.inputs['Alpha']); s.b.inputs['Emission Color'].default_value = cor4(cor); s.b.inputs['Emission Strength'].default_value = 1.; s.b.inputs['Base Color'].default_value = (0, 0, 0, 1); s.b.inputs['Specular IOR Level'].default_value = 0.
    a, b = larg / 2, larg / 2 + abre / 2; V = [(x + p * a, y + q_ * a, z0) for p, q_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))] + [(x + p * b, y + q_ * b, z1) for p, q_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; o = malha('feixe', V, [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)], s.m); o['semz'] = 1; o.visible_shadow = False; return o
def tunel_t(ys=YC, y0=-6., y1=34., luzes=True):
    """brick storm drain under the street: vault, wet channel in the middle, pipes, one shaft of daylight under every hole in ys"""
    mundo('ceu4_noite', amb='#A2AEEC', forca=.64, rot=0, chao='#6A5A70'); tj = mtex_('tp_abob', 'tijolo', (.42, .42), alt='tijolo', fb=.6, rug=.9, tinta='#C08C98', cor_mul=.98); pi = mtex_('tp_chao', 'paralele', (.40, .40), rug=.6, esp=.5, tinta='#B0A0A8', cor_mul=1.05); h0 = 1.35; a = np.linspace(0, PI, 25); pf = [(-TW, 0), (-TW, h0)] + [(-TW * math.cos(t), h0 + (TH_ - h0) * math.sin(t)) for t in a[1:-1]] + [(TW, h0), (TW, 0)]; Y = [y0]
    for y in sorted(ys): Y += [y - HS / 2, y + HS / 2]
    Y.append(y1); L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.array(pf), axis=0), axis=1))]; n = len(pf); V = [(x, y, ZT + z) for y in Y for x, z in pf]; F = []; uv = []
    for j in range(len(Y) - 1):
        for i in range(n - 1):
            xm = (pf[i][0] + pf[i + 1][0]) / 2
            if j % 2 == 1 and abs(xm) < HS / 2 and pf[i][1] > h0: continue
            f = (j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i); F.append(f); uv += [(Y[j], L_[i]), (Y[j], L_[i + 1]), (Y[j + 1], L_[i + 1]), (Y[j + 1], L_[i])]
    malha('abob', V, F, tj, uv); caixa('chao', (TW * 2 + .4, y1 - y0, .3), (0, (y0 + y1) / 2, ZT - .15), pi, bis=0, eixo=1); caixa('fim', (TW * 2 + .4, .3, TH_ + .4), (0, y1, ZT + TH_ / 2), mat('tp_esc', '#0E0C16', rug=1.), bis=0); ag = mat('tp_agua', '#2E5E7A', rug=.08, esp=.9); caixa('ca', (.62, y1 - y0, .02), (1.30, (y0 + y1) / 2, ZT + .006), ag, bis=0)
    tj2 = mtex_('tp_tij', 'tijolo', (.9, .9), alt='tijolo', fb=.5, rug=.95, tinta='#A8706A', cor_mul=.85); zt = ZT + TH_ - .06
    for y in ys:
        h = HS / 2; V = [(p * h, y + q_ * h, z) for z in (zt - .10, .0) for p, q_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; malha('shaft', V, [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)], tj2, [x for i in range(4) for x in ((0, 0), (HS, 0), (HS, 1.1), (0, 1.1))]); 
        if luzes: caixa('ceuq', (HS, HS, .02), (0, y, .25), mat('tp_ceuq', '#DDF0FF', emi=1.6), bis=0); feixe_v(y, z0=-.05, forca=.15 if y == ys[0] else .11); luz((0, y, zt - .9), 60 if y == ys[0] else 34, '#FFF0CC', .3); luz((0, y, ZT + .8), 14, '#FFE8C0', .5)
    [caixa('cola', d, (sx * (HS / 2 + .20), y, ZT + TH_ - .13) if d[1] > 1 else (0, y + sx * (HS / 2 + .20), ZT + TH_ - .13), FRM(), bis=.02) for y in ys for sx in (-1, 1) for d in ((.40, HS + .80, .10), (HS + .01, .40, .10))]
    for x, z, r_, c in ((-TW + .20, ZT + 1.75, .10, '#B4583E'), (-TW + .16, ZT + 2.05, .06, '#5E8C7A'), (TW - .20, ZT + 1.85, .12, '#6A7490')): tubo('cn', [(x, y0, z), (x, y1, z)], r_, ferro_velho('tp_cano' + c, c, tuple_c(c, 1.35), '#7A4A34'), 14); [torno('fl', [(r_, -.04), (r_ + .04, -.04), (r_ + .04, .04), (r_, .04)], (x, y, z), INOX2(), (PI / 2, 0, 0), 20) for y in np.arange(y0 + 1.2, y1, 2.8)]
def lanterna3(p, s=1., acesa=True):
    v = vazio('lant', p); v.scale = (s,) * 3; m = mat('tp_lt', '#D8402E', rug=.45, esp=.6); cil('b', .12, .07, (0, 0, .035), m, n=26, pai=v); cil('v', .085, .20, (0, 0, .17), mat('tp_ltv', '#FFE08A', emi=3.4), n=24, pai=v); cil('t', .11, .06, (0, 0, .30), m, n=26, r2=.06, pai=v); [tubo('g', [(.10 * math.cos(a), .10 * math.sin(a), .06), (.10 * math.cos(a), .10 * math.sin(a), .28)], .008, m, 6, v) for a in (0, 1.57, 3.14, 4.71)]; tubo('al', [(-.10, 0, .30), (-.09, 0, .43), (0, 0, .48), (.09, 0, .43), (.10, 0, .30)], .009, m, 6, v); luz((p[0], p[1], p[2] + .5), 22, '#FFC46A', .2); return v
# ---------------------------------------------------------------- the street cut open (front half away): one shaft, earth layers
def corte_rua(hora='dia', prof=5.0, redondo=False):
    """cut face at y = 0; hole in the middle, floor of the tunnel far below"""
    ceu_r(hora); neb = ('#CFE2F2', 60, 500, .6); pd = mtex_('tp_par', 'paralele', (.34, .34), rug=.85, tinta='#E6D8D4', cor_mul=1.30, neblina=neb); h = HS / 2; W_ = 9.
    r = rg(4); z = [0, -.16, -.55, -1.6, -16.]; ms = [mtex_('tp_par2', 'paralele', (.9, .9), rug=.9, tinta='#B8A8A8', cor_mul=1.1), camada('tp_c1', ('#B08A5E', '#CBA678', '#E4C79A')), camada('tp_c2', ('#8A5A40', '#A8714E', '#C8946A')), camada('tp_c3', ('#5E4454', '#785A66', '#94727C'))]
    f_ = FRM(); l = LS / 2 + .012; malha('topo', [(-W_, 0, 0), (-l - .09, 0, 0), (-l - .09, l + .09, 0), (l + .09, l + .09, 0), (l + .09, 0, 0), (W_, 0, 0), (W_, 40, 0), (-W_, 40, 0)], [(0, 1, 2, 7), (2, 3, 6, 7), (3, 4, 5, 6)], pd, [(a[0], a[1]) for k in ((0, 1, 2, 7), (2, 3, 6, 7), (3, 4, 5, 6)) for a in [[(-W_, 0), (-l - .09, 0), (-l - .09, l + .09), (l + .09, l + .09), (l + .09, 0), (W_, 0), (W_, 40), (-W_, 40)][i] for i in k]])
    for s in (-1, 1):
        for (a, b), m in zip(zip(z[:-1], z[1:]), ms): x0 = h + .22; malha('cam', [(s * x0, 0, a), (s * W_, 0, a), (s * W_, 0, b), (s * x0, 0, b)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], m, [(0, 0), (W_ - x0, 0), (W_ - x0, a - b), (0, a - b)] if s > 0 else [(0, a - b), (W_ - x0, a - b), (W_ - x0, 0), (0, 0)])
        tj = mtex_('tp_tijc', 'tijolo', (.95, .95), alt='tijolo', fb=.5, rug=.95, tinta='#D88A78', cor_mul=1.15); caixa('pt', (.22, .9, prof - .20), (s * (h + .11), .44, -.20 - (prof - .20) / 2), tj, bis=.01, eixo=2); caixa('ar', (.17, l + .09, .17), (s * (h + .085), (l + .09) / 2, -.085 - TS), f_, bis=.01); caixa('ar2', (.078, l + .09, TS + .01), (s * (l + .05), (l + .09) / 2, -TS / 2 + .003), f_, bis=.008); X = np.c_[s * r.uniform(1., 7., 26), np.full(26, -.01), r.uniform(-4.4, -.7, 26)]; pedras('ped', X, r.uniform(.05, .17, 26), 3 + s, 1, pal=['#A89098', '#C8B0A8', '#8A7078'])
    caixa('fd', (HS + .44, .22, prof), (0, h + .11, -prof / 2 - .10), mtex_('tp_tij', 'tijolo', (.9, .9), alt='tijolo', fb=.5, rug=.95, tinta='#A8706A', cor_mul=.95), bis=0, eixo=0); caixa('arf', (HS + .34, .17, .17), (0, h + .085, -.085 - TS), f_, bis=.01); caixa('chf', (HS + .45, 1., 12.), (0, .5, -prof - 5.8), camada('tp_c3b', ('#5E4454', '#785A66', '#94727C')), bis=0); caixa('chg', (HS + .02, .5, .04), (0, .25, -prof + .22), mat('tp_chf', '#9A8AA0', rug=.8), bis=0)
def cozinha():
    """yellow kitchen: tiled wall, shelf with jars, window, wooden table for the pot at y = 0"""
    mundo('ceu4_dia', amb='#FFE8D0', forca=.70, rot=150, chao='#D8A888'); sol((.45, .55, -.70), 2.6, '#FFE4B8'); caixa('chk', (12, 9, .1), (0, 0, -.05), mtex_('tp_kch', 'xadrez', (.5, .5), rug=.4, tinta='#FFE0D0', cor_mul=1.1), bis=0); caixa('par', (12, .1, 8), (0, 2.6, 3.6), _liso('tp_kp', '#FFD98A', '#FFE4A6', .8), bis=0); az = _liso('tp_az', '#7CCFC4', '#96DED2', .25); [caixa('az', (.29, .03, .29), (x, 2.54, z), az, bis=.012) for x in np.arange(-3.3, 3.4, .30) for z in np.arange(.95, 1.72, .30)]; caixa('bal', (7, .7, .9), (0, 2.2, .45), _liso('tp_bal', '#F0684E', '#F88468', .5), bis=.02); caixa('balt', (7.1, .78, .06), (0, 2.18, .93), mat('tp_bt', '#FFF6E8', rug=.4, esp=.5), bis=.015)
    [caixa('gav', (1.0, .03, .22), (x, -.585, .69), _liso('tp_gav', '#F0684E', '#F88468', .5), bis=.02) for x in (-1.1, 0, 1.1)]; [esfera('pux', .035, (x, -.62, .69), LATT(), None, 14) for x in (-1.1, 0, 1.1)]; w = mtex_('tp_mad', 'tabuado9', (.9, .9), alt='tabuado9_alt', fb=.4, rug=.6, tinta='#E8A86A', cor_mul=2.2); caixa('mesa', (3.4, 1.25, .08), (0, .05, .86), w, bis=.02, eixo=0); [caixa('pm', (.12, .12, .82), (sx * 1.5, .05 + sy * .48, .41), w, bis=.015) for sx in (-1, 1) for sy in (-1, 1)]; caixa('prat', (2.4, .26, .05), (-1.5, 2.42, 2.12), w, bis=.01, eixo=0); CP = ('#E8503A', '#4AA8E8', '#FFC83E', '#6CC86A', '#B07AE8'); [(cil('pt', .09, .22, (-2.4 + i * .36, 2.40, 2.26), mat('tp_pt%d' % i, CP[i % 5], rug=.35, esp=.5), n=22, bis=.012), cil('tp', .075, .05, (-2.4 + i * .36, 2.40, 2.395), w, n=20)) for i in range(6)]
    b = mat('lj_br', '#FFFDF4', rug=.6); caixa('jv', (1.5, .04, 1.2), (1.6, 2.56, 2.15), mat('tp_jv', '#BFE6FF', emi=.9), bis=0); [caixa('jm', d, p, b, bis=.012) for d, p in (((1.7, .12, .1), (1.6, 2.52, 1.53)), ((1.7, .12, .1), (1.6, 2.52, 2.77)), ((.1, .12, 1.3), (.80, 2.52, 2.15)), ((.1, .12, 1.3), (2.40, 2.52, 2.15)), ((.06, .1, 1.2), (1.6, 2.53, 2.15)))]; luz((0, -1.2, 2.6), 60, '#FFE8C8', .6)
def panela(p=(0, 0, 0), R=.33, h=.36):
    v = vazio('pan', p); m = mat('tp_pan', '#E03E3A', rug=.22, esp=.8); i_ = mat('tp_pani', '#F6EEE6', rug=.4); torno('pf', [(.001, 0), (R * .92, 0), (R, .05), (R, h), (R + .02, h + .012), (R - .012, h + .012), (R - .02, h), (R - .02, .06), (.001, .03)], (0, 0, 0), None, n=60, pai=v, mats=[m, i_], mi=[0, 0, 0, 0, 0, 1, 1, 1]); [tubo('al', [(sg * R, -.09, h * .72), (sg * (R + .10), -.06, h * .74), (sg * (R + .10), .06, h * .74), (sg * R, .09, h * .72)], .020, mat('tp_pr', '#15131C', rug=.8), 10, v) for sg in (-1, 1)]; return v
def tampa_p(R=.355):
    """round pot lid with a knob; origin = middle of its lower face"""
    v = vazio('tpan'); m = mat('tp_pan', '#E03E3A', rug=.22, esp=.8); torno('tp', [(.001, -.004), (R - .01, -.004), (R, .008), (R - .01, .022), (R * .7, .055), (R * .3, .080), (.001, .086)], (0, 0, 0), m, n=60, pai=v); torno('kn', [(.02, .08), (.02, .11), (.05, .125), (.055, .15), (.03, .165), (.001, .168)], (0, 0, 0), LATT(), n=26, pai=v); return v
def bola_v(R=.27):
    """red ball with a white band and a star"""
    v = vazio('bola'); m, b = mat('tp_bo', '#F0403A', rug=.35, esp=.5), mat('tp_bb', '#FFFFFF', rug=.4); esfera('bo', R, (0, 0, 0), m, v, 36); torno('fx', [(R * math.cos(t) + .004, R * math.sin(t)) for t in np.linspace(-.32, .32, 9)], (0, 0, 0), b, n=48, pai=v); return v
