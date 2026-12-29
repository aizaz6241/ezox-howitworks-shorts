# cinzeiro3d.py : airplane bathroom (door with ashtray and no smoking sign, inside with sink, toilet and a trash bin cut open), airfield with a big jet on its wheels, terminal and tower, plane cabin that stands on the ground
from dedo3d import *
from aviao3d import _liso, _loft
import pecas3 as PC3
from cinzeiro_medidas import *
from livro3d import emis, luz_v
ACO = lambda: mat('cz_aco', '#C4CCD8', rug=.26, met=.55, esp=.7)
ACO2 = lambda: mat('cz_aco2', '#8E98A8', rug=.34, met=.6, esp=.6)
VMS = lambda: mat('cz_verm', '#E2302E', rug=.4, esp=.4, emi=.12)
PRT = lambda: mat('cz_preto', '#1C1A24', rug=.6)
def _cig(p, pai, s=1., y=0.):
    """little cigarette picture: white stick, orange filter, glowing end, smoke line"""
    x, z = p; caixa('cg1', (.115 * s, .008, .024 * s), (x + .015 * s, y, z), mat('cz_bco', '#FFFFFF', rug=.5), pai=pai, bis=.002); caixa('cg2', (.038 * s, .009, .024 * s), (x - .060 * s, y, z), mat('cz_filt', '#F0943A', rug=.6), pai=pai, bis=.002); caixa('cg3', (.012 * s, .009, .024 * s), (x + .078 * s, y, z), VMS(), pai=pai, bis=.002)
def cinz3(p=(0, 0, 0), pai=None, s=1., aba=.0):
    """steel ashtray that hangs on the door: box with a flip lid and a cigarette stamped on it. aba = opening angle of the lid"""
    v = vazio('cinz', p, pai); v.scale = (s,) * 3; a = ACO(); b = ACO2(); almof('cz1', (.30, .10, .17), (0, 0, -.01), a, .028, pai=v); almof('cz2', (.34, .02, .21), (0, .052, 0), b, .012, pai=v); g = mat('cz_placa', '#3A4256', rug=.5); almof('cz3', (.215, .012, .085), (0, -.052, -.030), g, .008, pai=v); _cig((0, -.030), v, .95, -.061)
    t = vazio('cz_t', (0, .045, .078), v); t.rotation_euler = (-aba, 0, 0); almof('cz4', (.312, .125, .028), (0, -.050, .008), a, .012, pai=t); almof('cz5', (.09, .03, .02), (0, -.118, .008), b, .008, pai=t); return v
def sinal(p, r=RS, pai=None):
    """round no smoking sign: white plate, black cigarette, red ring and bar"""
    v = vazio('sinal', p, pai); q = (PI / 2, 0, 0); cil('sn1', r * 1.10, .014, (0, .004, 0), mat('cz_bco', '#FFFFFF', rug=.5), q, 48, pai=v); k = r / .15; caixa('sn2', (.150 * k, .010, .030 * k), (.012 * k, -.006, -.008 * k), PRT(), pai=v, bis=.003); caixa('sn3', (.030 * k, .011, .030 * k), (-.086 * k, -.006, -.008 * k), mat('cz_filt', '#F0943A', rug=.6), pai=v, bis=.003)
    [tubo('sn4', catm([(x * k, -.008, (.016 + .020 * j) * k) for j, x in enumerate((.076 + d, .066 + d, .082 + d, .072 + d))], 16), .0060 * k, PRT(), 8, v) for d in (0, .024)]
    torno('sn5', [(r * .80, -.012), (r * 1.0, -.012), (r * 1.0, .008), (r * .80, .008), (r * .80, -.012)], (0, -.004, 0), VMS(), q, 52, v); caixa('sn6', (r * 1.72, .012, r * .19), (0, -.013, 0), VMS(), (0, PI / 4, 0), .004, v); return v
def marca(p, pai=None):
    """where the ashtray hung: pale patch, four screw holes"""
    v = vazio('marca', p, pai); almof('mk', (.34, .006, .21), (0, .044, 0), mat('cz_palido', '#FFFDF6', rug=.6), .003, pai=v); almof('mk2', (.37, .004, .24), (0, .0465, 0), mat('cz_suja', '#B9A894', rug=.8), .002, pai=v); [cil('mk3', .013, .012, (sx * .135, .039, sz * .075), PRT(), (PI / 2, 0, 0), 14, pai=v) for sx in (-1, 1) for sz in (-1, 1)]; return v
def porta_lav(q0, q1, cinz=None, abre=None, noite=False, ocup=False):
    """the bathroom door in the front of the cabin, seen from the aisle. cinz(q) True = the ashtray hangs there; returns the ashtray"""
    lm = laminado('lam_d', '#3A98A8', '#48AEBC'); c = CR(); y1 = -5.2; caixa('ch', (5.4, 6., .2), (0, -2.5, -.1), carpete(), bis=0)
    for s in (-1, 1): caixa('pl', (2.2, .10, 3.1), (s * 1.55, .05, 1.45), lm, bis=.01); caixa('bat', (.07, .17, 2.10), (s * .475, -.01, 1.05), c, bis=.015)
    caixa('pt', (.90, .10, .85), (0, .05, 2.53), lm, bis=.01); caixa('bat2', (1.02, .17, .07), (0, -.01, 2.12), c, bis=.015); caixa('escd', (1.3, .04, 2.6), (0, .13, 1.2), PRT(), bis=0)
    d = vazio('porta_l', (-.43, 0, 0)); pn = LISO(); almof('pt1', (.86, .055, 2.04), (.43, .0, 1.04), pn, .02, pai=d); caixa('vinco', (.012, .012, 1.98), (.43, -.028, 1.04), mat('cz_vinco', '#C8B8AC', rug=.7), pai=d, bis=0); almof('ptb', (.74, .012, .46), (.43, -.028, .42), CR2(), .02, pai=d); [caixa('gr', (.50, .012, .016), (.43, -.036, .28 + i * .05), mat('cz_vinco', '#C8B8AC', rug=.7), pai=d, bis=.003) for i in range(6)]
    almof('mac', (.075, .05, .20), (.785, -.045, 1.10), ACO(), .014, pai=d); almof('ocp', (.10, .02, .045), (.785, -.04, 1.27), mat('cz_ocr' if ocup else 'cz_ocg', '#F0402E' if ocup else '#2EB860', rug=.4, emi=.7), .006, pai=d)
    if abre: tomba(d, lambda q: ((-.43, 0, 0), (0, 0, -abre(q))), q0, q1)
    k = vazio('na_porta', (.43, 0, 0), d); sinal(SIN, pai=k); m = marca(CIN, k); z = None
    if cinz: z = cinz3(CIN, k); PC3.EXTRA.append(lambda q: setattr(z, 'location', (CIN[0], CIN[1], CIN[2] if cinz(q) else -60.)))
    # sign over the door, galley on the left, jump seat on the right, ceiling
    almof('plw', (.42, .03, .15), (0, -.05, 2.27), mat('d_plw2', '#2558A8', rug=.4, emi=.45), .02); [(cil('wc%d' % i, .021, .012, (x, -.07, 2.312), BR_(), (PI / 2, 0, 0), 18), almof('wcb', (.036 if i else .05, .012, .062), (x, -.07, 2.25), BR_(), .008)) for i, x in enumerate((-.07, .07))]
    for i in range(3):
        for j in range(2): almof('gal', (.50, .05, .82), (-1.0 - i * .54, -.01, .50 + j * .88), CR2(), .02); almof('galm', (.18, .04, .035), (-1.0 - i * .54, -.05, .80 + j * .88), ACO2(), .01); caixa('gall', (.09, .02, .05), (-1.0 - i * .54 + .17, -.04, .22 + j * .88), mat('gl%d' % ((i + j) % 3), ('#F0803A', '#35A0B4', '#FFC83E')[(i + j) % 3], rug=.5), bis=.004)
    almof('js1', (.52, .10, .62), (1.15, -.06, 1.12), tecido('tec_s', *TEC), .04); almof('js2', (.52, .14, .30), (1.15, -.09, .72), tecido('tec_s2', '#226E84', '#1C5A6E'), .04); almof('js3', (.34, .10, .18), (1.15, -.07, 1.54), BR_(), .04); almof('ext', (.17, .16, .44), (1.72, -.10, 1.30), VMS(), .06); cil('ext2', .03, .08, (1.72, -.10, 1.56), PRT())
    X = np.linspace(-2.6, 2.6, 13); malha('teto_l', [(x, y, 2.62 + .10 * (1 - (x / 2.6) ** 2)) for y in (y1, .1) for x in X], [(i, i + 1, 14 + i, 13 + i) for i in range(12)], LISO(), liso=True); [caixa('ltl', (.05, 5., .03), (s * .95, -2.4, 2.60), mat('pl_faixa', '#FFE7B0', emi=1.3 if not noite else .7), bis=0) for s in (-1, 1)]
    for s in (-1, 1): caixa('lad', (.1, 5.4, 2.8), (s * 2.62, -2.5, 1.3), LISO2(), bis=0)
    k_ = .50 if noite else 1.; luz((-.55, -1.7, 2.25), 42 * k_, '#FFF0DA', .45); luz((.75, -1.1, 2.30), 26 * k_, '#FFEAD0', .4); luz((.1, -3.2, 1.7), 26 * k_, '#E4EEFF' if not noite else '#8EA4FF', .6); return z
def papelada(p, w, h, d, seed=4, n=190):
    """heap of used paper towels"""
    r = rg(seed); x, y, z = p; o = pedras('papel', np.c_[r.uniform(x - w, x + w, n), r.uniform(y - d, y + d * .55, n), z + h * r.random(n) ** .8], r.uniform(.036, .064, n), seed, 1, pal=['#FFFFFF', '#F3EBDD', '#DCD2C2', '#FFFDF8'], ach=(.7, 1.05), irr=(.55, .40)); m = mat('cz_papel', '#FFFBF2', rug=.95)
    for i in range(34):
        a, b, e = r.uniform(-.7, .7), r.uniform(-.5, .5), r.uniform(0, 3.1); u = np.linspace(-1, 1, 7); t = r.uniform(.05, .075); V = [(s * t * .8, k * t, .018 * math.sin(k * 3. + i)) for s in (-1, 1) for k in u]; q = malha('folha_p', V, [(j, j + 1, 8 + j, 7 + j) for j in range(6)], m, liso=True); q.location = (r.uniform(x - w * .9, x + w * .9), y - d * r.uniform(.5, 1.05), z + h * r.uniform(.25, 1.02)); q.rotation_euler = (1.1 + a, b, e); q.modifiers.new('e', 'SOLIDIFY').thickness = .004
    return o
def lavabo(q0, q1, corte=False, brasa=None, fundo='#1F7488'):
    """airplane bathroom without its front wall: toilet on the left, sink and mirror on the right, trash bin in the cabinet (corte = cut open, full of paper towels); brasa(q) = light of a fire in the bin"""
    fundo and fundo_cor(fundo); a = LISO(); b = LISO2(); st = ACO(); lm = laminado('lam_d', '#3A98A8', '#48AEBC'); caixa('piso_l', (2.0, 1.7, .12), (.08, .55, -.06), mat('cz_piso', '#6E7C94', rug=.8), bis=0); [caixa('pf', (.012, 1.4, .012), (x, .55, .004), mat('cz_piso2', '#8896AE', rug=.7), bis=0) for x in np.arange(-.8, 1.0, .12)]
    caixa('fun', (2.0, .08, 2.6), (.08, 1.24, 1.2), a, bis=0); caixa('ladoe', (.08, 1.4, 2.6), (-.88, .55, 1.2), b, bis=0); caixa('ladod', (.08, 1.4, 2.6), (1.04, .55, 1.2), b, bis=0); caixa('teto', (2.0, 1.4, .08), (.08, .55, 2.36), a, bis=0); caixa('friso', (1.9, .02, .06), (.08, 1.19, .98), lm, bis=.005); caixa('friso2', (.02, 1.3, .06), (-.83, .55, .98), lm, bis=.005)
    # thick front edge of the cut walls
    [caixa('cor', (.10, .05, 2.6), (x, -.16, 1.2), mat('cz_corte', '#F08A3E', rug=.6), bis=.01) for x in (-.89, 1.05)]; caixa('cor2', (2.04, .05, .10), (.08, -.16, 2.37), mat('cz_corte', '#F08A3E', rug=.6), bis=.01)
    # toilet
    v = vazio('vaso', (XV, YV + .12, 0)); almof('vb', (.52, .62, .40), (0, .02, .20), CR2(), .07, pai=v); torno('va', [(.001, 0), (.24, 0), (.275, .015), (.275, .04), (.25, .052), (.001, .058)], (0, -.06, .40), mat('cz_tampa', '#4A5A78', rug=.35, esp=.5), n=44, pai=v); almof('vt', (.50, .06, .46), (0, .30, .72), mat('cz_tampa', '#4A5A78', rug=.35, esp=.5), .03, (-.10, 0, 0), v); almof('desc', (.09, .03, .09), (.30, .44, .98), mat('cz_azul', '#2E7CD0', rug=.4, emi=.3), .02, pai=v)
    # mirror, lights, sink
    m_ = mat('cz_esp', '#A8CBDC', rug=.10, met=.35, esp=.9); almof('esm', (.80, .03, .84), (.55, 1.195, 1.60), st, .03); almof('esp', (.72, .02, .76), (.55, 1.175, 1.60), m_, .02); [malha('risc', [(x, 1.162, 1.28), (x + w_, 1.162, 1.28), (x + w_ + .22, 1.162, 1.92), (x + .22, 1.162, 1.92)], [(0, 1, 2, 3)], mat('cz_risc', '#D8ECF4', rug=.2, emi=.2)) for x, w_ in ((.28, .09), (.45, .035))]; [almof('lz', (.05, .03, .74), (.55 + s * .43, 1.17, 1.60), mat('cz_lz', '#FFF4DC', emi=2.2), .015) for s in (-1, 1)]
    top = mat('cz_bancada', '#EFE7DA', rug=.35, esp=.5); almof('ban', (.96, .74, .06), (XB, YB + .34, .905), top, .02); torno('pia', [(.001, -.10), (.10, -.10), (.17, -.05), (.195, .02), (.215, .035), (.205, .042), (.18, .02), (.15, -.04), (.001, -.085)], (XB, YB + .36, .925), st, n=44); tubo('tor', [(XB, YB + .62, .93), (XB, YB + .62, 1.10), (XB, YB + .58, 1.15), (XB, YB + .46, 1.13)], .022, st, 14); [cil('tq', .024, .05, (XB + s * .10, YB + .62, .955), mat('tq%d' % s, c, rug=.4), n=18) for s, c in ((-1, '#E2403E'), (1, '#3E7CD8'))]; almof('sab', (.09, .08, .15), (XB + .33, YB + .55, 1.01), mat('cz_sab', '#7AD0A8', rug=.3), .03)
    # cabinet with the bin
    cx, cy, z0, w, z1 = BIN; bo = CR2(); caixa('arm_t', (.96, .04, .84), (XB, YB + .68, .45), bo, bis=0); caixa('arm_e', (.04, .70, .84), (XB - .46, YB + .34, .45), bo, bis=.005); caixa('arm_d', (.04, .70, .84), (XB + .46, YB + .34, .45), bo, bis=.005); almof('aro_f', (.40, .035, .17), (ABA[0], YB - .012, ABA[2]), st, .02); f_ = almof('aba_f', (.33, .02, .115), (ABA[0], YB - .036, ABA[2]), ACO2(), .012); almof('aba_i', (.10, .012, .012), (ABA[0], YB - .05, ABA[2] + .035), PRT(), .004)
    if not corte: almof('frente', (.92, .03, .86), (XB, YB + .005, .45), bo, .015); [caixa('fr2', (.012, .012, .80), (XB + s * .26, YB - .014, .43), mat('cz_vinco', '#C8B8AC', rug=.7), bis=0) for s in (-1, 1)]; return f_
    lo = mat('cz_corte', '#F08A3E', rug=.6); caixa('fs', (.92, .03, .25), (XB, YB + .005, .745), bo, bis=.004); [caixa('fl', (.17, .03, .63), (XB + s * .375, YB + .005, .31), bo, bis=.004) for s in (-1, 1)]; caixa('fb', (.92, .03, .05), (XB, YB + .005, .025), bo, bis=.004); P = [(XB - .29, .055), (XB + .29, .055), (XB + .29, .615), (XB - .29, .615)]; [tubo('br', [(P[i][0], YB - .012, P[i][1]), (P[(i + 1) % 4][0], YB - .012, P[(i + 1) % 4][1])], .013, lo, 8) for i in range(4)]
    es = mat('cz_dentro', '#5E6880', rug=.7); caixa('bin_t', (.60, .02, .60), (cx, cy + .19, .34), es, bis=0); [caixa('bin_l', (.02, .36, .60), (cx + s * .29, cy + .01, .34), es, bis=0) for s in (-1, 1)]; caixa('bin_b', (.60, .38, .02), (cx, cy, .06), es, bis=0); papelada((cx, cy - .02, z0 + .04), w - .02, .29, .15)
    luz((cx, YB - .35, .55), 1.6, '#FFF0DC', .2)
    if brasa: luz_v((cx, YB + .05, .42), brasa, '#FF8A2E', .10); luz_v((cx - .1, YB - .5, .75), lambda q: .8 * brasa(q), '#FF7A2A', .25)
    return f_
def luz_lav(k=1.): luz((-.1, -.5, 2.05), 20 * k, '#FFF2DC', .4); luz((.35, .45, 2.2), 9 * k, '#FFF0D8', .3); luz((.0, -2.2, 1.5), 16 * k, '#E8F0FF', .6)
# ---------------------------------------------------------------- airfield
def concreto():
    s = No('cz_concr'); v = s.tc.outputs['Object']; n = s.ru(v, .22, 5, .6); g = s.ru(v, 2.4, 4, .6); c = s.mi(s.fx(n, .3, .7), '#A8A6AE', '#C6C2C4'); c = s.mi(s.fx(g, .55, .75, 0, .35), c, '#8A8894'); X = s.sep(v); u = s.ma('ABSOLUTE', s.ma('SUBTRACT', s.ma('FRACT', s.ma('MULTIPLY', X[0], .125)), .5)); w = s.ma('ABSOLUTE', s.ma('SUBTRACT', s.ma('FRACT', s.ma('MULTIPLY', X[1], .125)), .5)); c = s.mi(s.fx(u, .494, .498), c, '#6E6C78'); c = s.mi(s.fx(w, .494, .498), c, '#6E6C78'); return s.fim(c, .9, .15)
def trem_pouso(pai):
    """nose and main wheels in the plane's own metres"""
    e = ACO2(); pn = mat('d_borr', '#2C2A34', rug=.85)
    for x, y, r, n in ((CX, -36., .95, 1), (CX - 4.2, -1.5, 1.25, 2), (CX + 4.2, -1.5, 1.25, 2)):
        tubo('tp', [(x, y, -2.4), (x, y, ZR + r)], .30, e, 12, pai)
        for k in range(n):
            yy = y + (k * 2.7 - 1.35 if n > 1 else 0); [cil('rd', r, .75, (x + s * .75, yy, ZR + r), pn, (0, PI / 2, 0), 30, pai=pai, bis=.12) for s in (-1, 1)]; [cil('rdc', r * .5, .80, (x + s * .75, yy, ZR + r), ACO(), (0, PI / 2, 0), 24, pai=pai) for s in (-1, 1)]
        if n > 1: tubo('tp2', [(x, y - 1.35, ZR + r), (x, y + 1.35, ZR + r)], .22, e, 10, pai)
def jato(p=(0, 0, 0), rot=0., s=SV, rodas=True):
    """the big plane standing on its wheels; p = point on the ground under its middle"""
    antes = set(bpy.data.objects); fuselagem(None); asas(); w = vazio('jato'); rodas and trem_pouso(w)
    for o in bpy.data.objects:
        if o not in antes and o.parent is None and o is not w: o.parent = w
    w.scale = (s,) * 3; w.rotation_euler = (0, 0, rot); w.location = (p[0], p[1], p[2] - ZR * s); return w
def terminal(p, rot=0., n=14, aceso=.25):
    """long terminal with a glass front, wavy roof and the tower"""
    v = vazio('terminal', p); v.rotation_euler = (0, 0, rot); b = mat('cz_ter', '#F2EADF', rug=.7); g = mat('cz_vid', '#5FA8C8', rug=.12, esp=.9, emi=aceso * .3); am = mat('cz_vid2', '#FFDFA0', rug=.4, emi=aceso * 1.6); L_ = n * 5.
    caixa('t1', (L_, 14, 2.4), (0, 7, 1.2), b, pai=v, bis=.1)
    for i in range(n): x = -L_ / 2 + 2.5 + i * 5; almof('t2', (4.5, .3, 5.4), (x, -.05, 5.3), am if i % 3 == 1 else g, .08, pai=v); caixa('t3', (.4, .8, 6.4), (x - 2.5, -.1, 5.2), b, pai=v, bis=.05); almof('t4', (2.6, .2, 1.5), (x, -.05, 1.1), mat('t_porta%d' % (i % 2), ('#E8744E', '#35A0B4')[i % 2], rug=.5), .05, pai=v)
    X = np.linspace(-L_ / 2 - 3, L_ / 2 + 3, 60); malha('t5', [(x, y, 8.6 + .55 * math.sin(x * .32)) for y in (-3., 15.) for x in X], [(i, i + 1, 61 + i, 60 + i) for i in range(59)], mat('t_teto', '#E9EEF4', rug=.5, esp=.4), liso=True, pai=v).modifiers.new('e', 'SOLIDIFY').thickness = .5
    x = L_ / 2 - 12; torno('to1', [(2.3, 8.), (1.8, 14), (1.7, 21), (3.4, 23.6)], (x, 9, 0), b, n=26, pai=v); torno('to2', [(3.5, 23.6), (4.3, 26.8)], (x, 9, 0), g, n=14, pai=v, liso=False); torno('to3', [(4.6, 26.8), (4.4, 27.5), (.001, 28.1)], (x, 9, 0), mat('to_v', '#E8744E', rug=.5), n=26, pai=v); tubo('to4', [(x, 9, 28), (x, 9, 32)], .12, mat('to_v', '#E8744E', rug=.5), 8, v); return v
def patio_a(longe_=True):
    """concrete apron with yellow lines, grass and far hills"""
    malha('pat', [(-160, -60, 0), (160, -60, 0), (160, 95, 0), (-160, 95, 0)], [(0, 1, 2, 3)], concreto()); malha('grama_a', [(-900, 60, -.10), (900, 60, -.10), (900, 1200, -.10), (-900, 1200, -.10)], [(0, 1, 2, 3)], mat('cz_grama', '#7FA85A', rug=1.)); am = mat('cz_linha', '#F6C22E', rug=.7)
    P = catm([(-60, 9), (-25, 9), (-8, 10.5), (4, 16), (8, 30), (9, 60)], 60); n = len(P); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; N_ = np.c_[-T[:, 1], T[:, 0]]; malha('lin', [(x + s * a * .22, y + s * b * .22, .012) for s in (-1, 1) for (x, y), (a, b) in zip(P, N_)], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], am); caixa('lin2', (150, .16, .012), (0, 3.2, .008), mat('cz_linha2', '#E2403E', rug=.7), bis=0)
    if longe_: longe(-3)
def fora_j(hora='dia'):
    """what one sees through the cabin windows when the plane stands at the airport (floor of the cabin = 0)"""
    z = -3.4; malha('fj', [(-400, -200, z), (400, -200, z), (400, 200, z), (-400, 200, z)], [(0, 1, 2, 3)], concreto())
    for s in (-1, 1): t = terminal((s * 34., 0, z), PI / 2 * -s, 12, .25 if hora == 'dia' else .9)
def sem_psu(y0=1.2, y1=3.3):
    """no lamp panel over the left seats between y0 and y1: room for a top hat"""
    for w in bpy.data.objects:
        if w.name.startswith('mod') and w.scale[0] > 0 and y0 < w.location[1] < y1:
            for o in w.children:
                if o.name.startswith('psu'):
                    for f in [o] + list(o.children_recursive): f.hide_render = True
def cab_solo(c, hora='dia', luzes=1., extra=(), voa=False, **k):
    """single-aisle cabin; the plane stands at the airport (hora = 'dia', 'tarde', 'noite') or flies over clouds (voa)"""
    q0, q1 = Q_(c)
    if hora == 'dia': ceu_d(); sol(plano.SOL, 1.6, '#FFEFD8')
    elif hora == 'tarde': mundo('ceu4_por', amb='#E0B8D8', forca=.62, rot=60, chao='#D89A8A'); sol(plano.SOLT, 2.0, '#FFB070')
    else: mundo('ceu4_noite', amb='#8A9CF0', forca=.50, rot=40, chao='#3A3E78')
    cabine_d(q0=q0, q1=q1, luzes=luzes, **dict(dict(sem=(2, 3, 4), sem_dir=(1, 2, 3, 4), y0=-2.6, y1=4.4, filas=range(0, 6)), **k)); sem_psu(); (tapete_nuvens(q0, q1) if voa else fora_j(hora)); [luz(p, f, cor, r) for p, f, cor, r in extra]
