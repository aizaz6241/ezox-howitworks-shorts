# caneta3d.py : exam hall, school grounds with a football field and a street, taxi, hospital room, inside of a windpipe with a giant pen cap
from rua3d import *
from moeda3d import sala as sala_m, janela_r, MADR, xadrez_p
from aviao3d import almof, clona
import interior as INT, natureza as N, pecas3 as PC3
from pecas3 import letreiro
from caneta_medidas import *
R90 = math.pi / 2
def BRC(): return mat('cn_branco', '#FBF6EC', rug=.5, esp=.4)
def METAL(): return mat('cn_metal', '#8C96A6', rug=.35, met=.6, esp=.6)
def _parede(nome, a, b, e=.35):
    """painted plaster with soft stains"""
    k = 'cn_' + nome
    if k in bpy.data.materials: return bpy.data.materials[k]
    s = No(k); v = s.tc.outputs['Object']; n1 = s.ru(v, e, 4, .6); n2 = s.ru(v, 7., 4, .65); c = s.mi(s.fx(n1, .34, .68), a, b); s.relevo(n2, .12, .02); return s.fim(c, .85, .15)
# ---------------------------------------------------------------- exam hall
def carteira(p=(0, 0, 0), papel=True, pai=None):
    """school desk with a sheet of paper, plus the chair behind it"""
    v = vazio('cart', p, pai); w = MADR('#D8A060', 1.6); m = METAL(); caixa('tp', (1.00, .56, .045), (0, 0, ZM - .022), w, pai=v, bis=.018, eixo=0); caixa('gav', (.92, .46, .11), (0, .02, ZM - .10), MADR('#A8703E', 1.5), pai=v, bis=.012, eixo=0)
    caixa('pnl', (.88, .022, .56), (0, -.19, .36), MADR('#C08850', 1.6), pai=v, bis=.008, eixo=0)
    for s in (-1, 1): tubo('pm', [(s * .44, -.22, 0), (s * .44, -.22, ZM - .05)], .017, m, 8, v); tubo('pm', [(s * .44, .22, 0), (s * .44, .22, ZM - .05)], .017, m, 8, v); tubo('pt', [(s * .44, -.22, .12), (s * .44, .22, .12)], .012, m, 8, v)
    c = vazio('cad', (0, .56, 0), v); caixa('as', (.44, .42, .035), (0, 0, .44), w, pai=c, bis=.012, eixo=0); caixa('en', (.44, .03, .24), (0, .21, .80), w, (-.10, 0, 0), pai=c, bis=.012, eixo=0)
    for s in (-1, 1): tubo('pc', [(s * .19, -.18, 0), (s * .19, -.18, .43)], .014, m, 8, c); tubo('pc', [(s * .19, .19, 0), (s * .19, .20, .92)], .014, m, 8, c)
    if papel: o = caixa('folha', (.26, .36, .006), (.0, -.03, ZM + .004), mat('cn_folha', '#FFFFFF', rug=.7), (0, 0, .06), pai=v, bis=0); [caixa('ln', (.19 - .05 * (i % 3 == 2), .008, .003), (-.01 * (i % 3 == 2) * 2, .10 - i * .034, ZM + .009), mat('cn_tinta', '#7A86A8', rug=.8), (0, 0, .06), pai=v, bis=0) for i in range(7)]
    return v
def janelao(y, aberta=False, pai=None):
    """tall school window in the left wall"""
    b = BRC(); h = JZ1 - JZ0; v = vazio('jl', (X0 - .02, y, JZ0 + h / 2), pai)
    for s in (-1, 1): caixa('jb', (.16, .12, h + .24), (0, s * (JW / 2 + .06), 0), b, pai=v, bis=.02); caixa('jb', (.16, JW + .36, .12), (0, 0, s * (h / 2 + .06)), b, pai=v, bis=.02)
    caixa('peito', (.42, JW + .46, .07), (.10, 0, -h / 2 - .02), b, pai=v, bis=.02); caixa('trv', (.10, JW, .07), (0, 0, h * .18), b, pai=v, bis=.01)
    def folha(sy, ang):
        f = vazio('fl', (0, sy * JW / 2, -h * .16), v); f.rotation_euler = (0, 0, ang); hh = h * .66; [caixa('fq', (.05, .06, hh), (0, -sy * a, 0), b, pai=f, bis=.008) for a in (.03, JW / 2 - .03)]; [caixa('fq', (.05, JW / 2 - .02, .06), (0, -sy * JW / 4, z), b, pai=f, bis=.008) for z in (-hh / 2 + .03, 0, hh / 2 - .03)]
    [folha(s, (s * 1.9 if aberta else 0.)) for s in (-1, 1)]; [caixa('fq', (.05, .05, h * .30), (0, a, h * .34), b, pai=v, bis=.008) for a in (-JW / 4, 0, JW / 4)]
    return v
def relogio_p(p, r=.42, hora=(10, 8)):
    """round wall clock (faces -y)"""
    v = vazio('rel', p); torno('ar', [(r, 0), (r * 1.12, .02), (r * 1.12, .10), (r, .12)], (0, 0, 0), mat('cn_aro', '#8A4A2E', rug=.4, esp=.5), (R90, 0, 0), 48, v); cil('mo', r, .04, (0, -.02, 0), mat('cn_mostr', '#FFFDF4', rug=.4), (R90, 0, 0), 48, pai=v); pr = mat('cn_ponteiro', '#2A2430', rug=.5)
    for i in range(12): a = i * math.pi / 6; caixa('mk', (.022, .012, .07 if i % 3 else .11), (math.sin(a) * r * .84, -.045, math.cos(a) * r * .84), pr, (0, a, 0), pai=v, bis=0)
    for L_, w, a in ((r * .50, .036, hora[0] / 12 * 2 * math.pi + hora[1] / 60 * .52), (r * .76, .024, hora[1] / 60 * 2 * math.pi)): caixa('pt', (w, .012, L_), (math.sin(a) * L_ * .45, -.055, math.cos(a) * L_ * .45), pr, (0, a, 0), pai=v, bis=0)
    cil('ce', .03, .03, (0, -.05, 0), mat('cn_verm', '#D8322E', rug=.4), (R90, 0, 0), 20, pai=v)
def porta_dupla(q0, q1, abre=None):
    """double door in the back wall; abre(q) 0..1 opens the right leaf towards the room"""
    m = MADR('#4E8A8E', 1.7); b = BRC(); l = mat('cn_lat', '#E8B44A', rug=.3, met=.7, esp=.6); z = PH / 2
    caixa('bt', (PW + .5, .24, .2), (PX, Y1 - .02, PH + .10), b, bis=.03); [caixa('bt', (.2, .24, PH), (PX + s * (PW / 2 + .10), Y1 - .02, z), b, bis=.03) for s in (-1, 1)]
    for s in (-1, 1):
        f = vazio('fp', (PX + s * PW / 2, Y1 - .04, 0)); caixa('fo', (PW / 2 - .01, .07, PH - .02), (-s * PW / 4, 0, z), m, pai=f, bis=.012, eixo=2); [caixa('al', (PW / 2 - .28, .03, h), (-s * PW / 4, -.04, zz), MADR('#3C7276', 1.7), pai=f, bis=.03, eixo=2) for zz, h in ((.62, .86),)]; caixa('vi', (PW / 2 - .34, .03, .82), (-s * PW / 4, -.035, 1.82), mat('cn_vporta', '#FFF2C8', emi=1.3), pai=f, bis=.02); caixa('br', (.05, .07, .5), (-s * (PW / 2 - .10), -.08, 1.10), l, pai=f, bis=.02)
        if s > 0 and abre: f.rotation_mode = 'XYZ'; [(setattr(f, 'rotation_euler', (0, 0, abre(q) * 1.75)), f.keyframe_insert('rotation_euler', frame=q)) for q in range(q0 - 1, q1 + 2)]; reta(f)
def luminaria(x, y, w=30):
    f = mat('cn_fio', '#3A3440', rug=.6); tubo('cb', [(x, y, HS), (x, y, 3.65)], .012, f, 6); torno('cu', [(.03, .30), (.08, .28), (.12, .16), (.42, .0), (.40, -.01), (.10, .13), (.001, .15)], (x, y, 3.40), mat('cn_cupula', '#2E8A7E', rug=.35, esp=.6), n=36); esfera('lp', .10, (x, y, 3.42), mat('cn_lamp', '#FFF2C4', emi=4.), None, 16); luz((x, y, 3.15), w, '#FFE2B0', .3)
def estante_l(p, w=2.2, h=2.6, rot=0., seed=1, pai=None):
    """book shelf (front faces -y before turning)"""
    v = vazio('est', p, pai); v.rotation_euler = (0, 0, rot); m = MADR('#9A6238', 1.6); r = rg(seed); caixa('fd', (w, .04, h), (0, .16, h / 2), m, pai=v, bis=0, eixo=2); [caixa('ld', (.06, .36, h), (s * w / 2, 0, h / 2), m, pai=v, bis=.01, eixo=2) for s in (-1, 1)]; n = 5
    for i in range(n + 1): caixa('pr', (w, .36, .05), (0, 0, .06 + i * (h - .1) / n), m, pai=v, bis=.008, eixo=0)
    CO = ('#C8423A', '#3E7AC8', '#F0B83A', '#3E9A6A', '#8A5AB8', '#E8E0D0', '#E07A3A')
    for i in range(n):
        x = -w / 2 + .07; z = .09 + i * (h - .1) / n
        while x < w / 2 - .14:
            t = r.uniform(.035, .07); a = r.uniform(.26, .40)
            if r.random() < .12: x += .10; continue
            caixa('lv', (t, .22, a), (x + t / 2, -.02, z + a / 2), mat('cn_lv%d' % int(r.integers(0, 7)), CO[int(r.integers(0, 7))], rug=.7), (0, r.uniform(-.03, .03), 0), pai=v, bis=.004); x += t + .004
    return v
def ceu_f(giro=30, forca=.72): mundo('ceu4_dia', amb='#A8C4F8', forca=forca, rot=giro, chao='#C89A72')
def fora_j():
    """what the hall windows show: lawn, hedge, trees"""
    malha('gr', [(-120, -90, -.9), (X0 - .1, -90, -.9), (X0 - .1, 120, -.9), (-120, 120, -.9)], [(0, 1, 2, 3)], relva('cn_relv', '#5E8E3E', '#8EBA58')); [N.arvore((-13. - 3 * (i % 3), -9. + i * 2.9, -1.), 1.5 + .25 * (i % 2), i) for i in range(9)]; mata(70, 110, -1.2, 4, PI * .55, PI * 1.45, c=(0, 0), t=(5, 9.))
def salao_x(q0, q1, abre=None, filas=range(0, 5), colunas=range(0, 5), quadro=True, aberta=(1,), sem=(), amb=1., teto=True, frente_=True, fundo=True, vista=True, texto=True):
    """the exam hall. filas / colunas = desks that are there, sem = [(i, j)] left out, aberta = windows whose lower half stands open"""
    ceu_f(); sol((.62, .30, -.60), 4.6, '#FFE2B0'); pr = _parede('creme', '#F4E2BC', '#FBEFD6'); lb = MADR('#5AA49C', 1.75); L_ = Y1 - Y0; ym = (Y0 + Y1) / 2
    caixa('piso', (X1 - X0 + .6, L_ + .6, .1), (0, ym, -.05), mtex_('cn_piso', 'parquet', (.42, .42), rug=.42, esp=.45, tinta='#FFDCB0', cor_mul=1.55), bis=0)
    # left wall with real holes
    W_ = [caixa('pj', (.25, L_, JZ0), (X0 - .125, ym, JZ0 / 2), pr, bis=0), caixa('pj', (.25, L_, HS - JZ1), (X0 - .125, ym, (HS + JZ1) / 2), pr, bis=0)]; E_ = [Y0] + [v for y in JY for v in (y - JW / 2, y + JW / 2)] + [Y1]
    [caixa('pj', (.25, b - a, JZ1 - JZ0), (X0 - .125, (a + b) / 2, (JZ0 + JZ1) / 2), pr, bis=0) for a, b in zip(E_[::2], E_[1::2])]; [janelao(y, k in aberta) for k, y in enumerate(JY)]
    caixa('pd', (.25, L_, HS), (X1 + .125, ym, HS / 2), pr, bis=0)
    if fundo:
        z0 = (HS - PH) / 2 + PH; [caixa('pf', (abs(b - a), .25, HS), ((a + b) / 2, Y1 + .125, HS / 2), pr, bis=0) for a, b in ((X0, PX - PW / 2), (PX + PW / 2, X1))]; caixa('pf', (PW, .25, HS - PH), (PX, Y1 + .125, z0), pr, bis=0); caixa('corr', (3.2, .1, 3.4), (PX, Y1 + 3.2, 1.7), mat('cn_corr', '#FFE9B8', emi=1.05), bis=0); caixa('corrp', (3.2, 3.2, .1), (PX, Y1 + 1.6, -.05), mat('cn_corrp', '#E8C48A', rug=.5), bis=0); porta_dupla(q0, q1, abre); relogio_p((-1.75, Y1 - .03, 3.15), .52)
        letreiro('SILENCE', (-1.75 - .2, Y1 - .05, 2.05), 3.1, cor='#C8322E', esp=.03); INT.painel(X0, PX - PW / 2 - .2, Y1, 1.05, m=lb); INT.painel(PX + PW / 2 + .2, X1, Y1, 1.05, m=lb)
    if frente_:
        caixa('pb', (X1 - X0, .25, HS), (0, Y0 - .125, HS / 2), pr, bis=0); INT.painel(X0, X1, Y0, 1.0, face=1, m=lb)
        if quadro: caixa('qdr', (LW + .22, .07, LH + .22), (LX, Y0 + .05, LZ), MADR('#A86A3A', 1.7), bis=.03, eixo=0); caixa('qd', (LW, .05, LH), (LX, Y0 + .07, LZ), _lousa(), bis=0); caixa('gz', (LW, .14, .04), (LX, Y0 + .14, LZ - LH / 2 - .10), MADR('#A86A3A', 1.7), bis=.01, eixo=0); [cil('giz', .014, .10, (LX - 1.2 + i * .5, Y0 + .16, LZ - LH / 2 - .065), mat('cn_giz%d' % (i % 3), ('#FFFFFF', '#FFE07A', '#FFB0C0')[i % 3], rug=.9), (0, R90, .3 * i), 12) for i in range(5)]
    [caixa('lam', (.06, L_, 1.0), (x, ym, .5), lb, bis=0, eixo=2) for x in (X1 - .03,)]; caixa('lam', (.05, L_, .92), (X0 + .02, ym, .46), lb, bis=0, eixo=2); [caixa('rod', (.05, L_, .06), (x, ym, 1.03), MADR('#3E7E78', 1.7), bis=.01, eixo=1) for x in (X1 - .05,)]
    [estante_l((X1 - .22, y, 0), 2.3, 2.7, -R90, i) for i, y in enumerate((-4.4, .2, 6.6))]; [(caixa('mol', (.06, 1.2, .9), (X1 - .02, y, 2.5), MADR('#C8963A', 1.8), bis=.03), caixa('tl', (.04, 1.02, .72), (X1 - .05, y, 2.5), mat('cn_tl%d' % i, ('#3E7A9A', '#C8703A', '#5A8A4A')[i], rug=.8), bis=0), esfera('so', (.02, .16, .16), (X1 - .075, y + .1, 2.58), mat('cn_so', '#FFE08A', rug=.8), None, 18)) for i, y in enumerate((-1.9, 3.5, 9.4))]
    if teto:
        caixa('forro', (X1 - X0 + .5, L_ + .5, .1), (0, ym, HS + .05), _parede('teto', '#EBDCC0', '#F6EBD6'), bis=0); [caixa('vig', (X1 - X0, .22, .26), (0, y, HS - .13), MADR('#9A6238', 1.6), bis=.02, eixo=0) for y in np.arange(Y0 + 1.4, Y1, 3.0)]
    c = None
    for j in filas:
        for i in colunas:
            if (i, j) in sem: continue
            p = (*mesa(i, j), 0)
            if c is None: c = carteira(p)
            else: clona(c, p)
    [luminaria(x, y, 26 * amb) for x in (-2.4, 2.4) for y in (-4.4, .6, 5.6)]; luz((0, -3.2, 2.9), 120 * amb, '#FFF0DC', 1.2); luz((0, 3.5, 3.1), 90 * amb, '#FFEBD2', 1.2); luz((3.4, -.5, 2.), 40 * amb, '#FFD9B0', .8); luz((0, 8.5, 3.), 60 * amb, '#FFEBD2', 1.)
    vista and fora_j()
def _lousa():
    s = No('cn_lousa'); v = s.tc.outputs['Object']; n1 = s.ru(v, (1.1, 1., 2.6), 5, .65, .4); c = s.mi(s.fx(n1, .36, .74), '#2C5A4A', '#4A7A68'); return s.fim(c, .8, .2)
def mesa_prof(p=(-2.6, -5.7, 0)):
    """teacher's desk with globe, books, apple"""
    w = MADR('#8A5430', 1.6); caixa('mp', (1.7, .8, .06), (p[0], p[1], .80), w, bis=.015, eixo=0); [caixa('mp', (.45, .7, .76), (p[0] + s * .58, p[1], .39), w, bis=.015, eixo=2) for s in (-1, 1)]; [caixa('lv', (.30 - i * .02, .22, .05), (p[0] - .55, p[1], .855 + i * .052), mat('cn_lv%d' % i, ('#C8423A', '#3E7AC8', '#F0B83A')[i], rug=.7), (0, 0, .2 * i), bis=.006) for i in range(3)]
    esfera('ma', .06, (p[0] + .1, p[1] + .15, .885), mat('cn_maca', '#E03A2E', rug=.25, esp=.6), None, 20); tubo('cab', [(p[0] + .1, p[1] + .15, .94), (p[0] + .115, p[1] + .15, .985)], .006, mat('cn_cabo', '#5A3A24'), 6)
    esfera('gl', .19, (p[0] + .58, p[1], 1.14), _globo(), None, 32); cil('gb', .12, .03, (p[0] + .58, p[1], .85), mat('cn_lat', '#E8B44A', rug=.3, met=.7, esp=.6), n=28); tubo('ga', [(p[0] + .58 + .225 * math.cos(a), p[1], 1.14 + .225 * math.sin(a)) for a in np.linspace(-1.9, 1.3, 18)], .011, mat('cn_lat', '#E8B44A', rug=.3, met=.7, esp=.6), 8); tubo('gp', [(p[0] + .58, p[1], .85), (p[0] + .55, p[1], .92)], .012, mat('cn_lat', '#E8B44A', rug=.3, met=.7, esp=.6), 8)
def _globo(): s = No('cn_globo'); n = s.ru(s.tc.outputs['Object'], 5.5, 3, .5); c = s.mi(s.fx(n, .50, .54), '#3E8AD0', '#6AB04A'); return s.fim(c, .3, .5)
# ---------------------------------------------------------------- school grounds
def tijolo_v(nome='cn_tij', cor='#D8785A'): return mtex_(nome, 'tijolo', (.42, .42), alt='tijolo', fb=.4, rug=.9, tinta=cor, cor_mul=1.35)
def escola(y=ESC_Y):
    """two-storey brick school with big white windows, clock tower and steps"""
    tj = tijolo_v(); b = BRC(); vd = mat('cn_vid_e', '#6E9CC0', rug=.12, esp=.8); caixa('co', (26, 6, 8.), (0, y + 3., 4.), tj, bis=0, eixo=0); caixa('to', (5.2, 1.2, 9.4), (0, y - .3, 4.7), tj, bis=0, eixo=2); caixa('cn', (26.6, 6.6, .35), (0, y + 3, 8.1), b, bis=.04); caixa('fx', (26.1, .16, .28), (0, y - .06, 4.05), b, bis=.02); caixa('cn2', (5.7, 1.7, .3), (0, y - .3, 9.5), b, bis=.04); caixa('sc', (26.2, .2, .7), (0, y - .06, .35), mat('cn_sc', '#B8AEA4', rug=.9), bis=.02)
    malha('fr', [(-2.95, y - 1.2, 9.6), (2.95, y - 1.2, 9.6), (0, y - 1.2, 11.2), (-2.95, y + .6, 9.6), (2.95, y + .6, 9.6), (0, y + .6, 11.2)], [(0, 1, 2), (1, 4, 5, 2), (0, 2, 5, 3)], mat('cn_telha', '#8A4A42', rug=.8)); v = vazio('rl', (0, y - .95, 7.6)); torno('ar', [(.8, 0), (.95, .03), (.95, .14), (.8, .16)], (0, 0, 0), b, (R90, 0, 0), 44, v); cil('mo', .8, .05, (0, -.02, 0), mat('cn_mostr', '#FFFDF4', rug=.4), (R90, 0, 0), 44, pai=v); pr = mat('cn_ponteiro', '#2A2430', rug=.5); [caixa('pt', (w, .03, L_), (math.sin(a) * L_ * .45, -.08, math.cos(a) * L_ * .45), pr, (0, a, 0), pai=v, bis=0) for L_, w, a in ((.42, .08, -1.0), (.62, .055, .85))]
    letreiro('SCHOOL', (0, y - .98, 5.55), 3.6, cor='#FFF6E4', esp=.06); caixa('pta', (1.9, .12, 2.6), (0, y - .94, 1.7), MADR('#3E7A7E', 1.7), bis=.02, eixo=2); caixa('ptm', (2.3, .1, 3.), (0, y - .92, 1.9), b, bis=.03); [caixa('dg', (3.4 + i * .5, .42, .16), (0, y - 1.3 - i * .40, .40 - i * .15), mat('cn_sc', '#B8AEA4', rug=.9), bis=.02) for i in range(3)]
    for x, z in JF:
        ab_ = (x, z) == ABF; caixa('jn', (2.0, .16, 2.3), (x, y - .02, z), b, bis=.03); caixa('jv', (1.76, .1, 2.06), (x, y - .07, z), mat('cn_esc_', '#4A3A44', rug=.9) if ab_ else vd, bis=0); caixa('pe', (2.3, .34, .10), (x, y - .14, z - 1.2), b, bis=.02)
        if not ab_: caixa('mt', (.07, .06, 2.06), (x, y - .13, z), b, bis=0); [caixa('mt', (1.76, .06, .07), (x, y - .13, z + dz), b, bis=0) for dz in (-.35, .35)]
        else:
            for s in (-1, 1): f = vazio('ff', (x + s * .88, y - .12, z)); f.rotation_euler = (0, 0, s * -.45 - (0 if s < 0 else 0)); [caixa('fa', (.07, .8, .07), (s * .0, -.42, dz), b, pai=f, bis=0) for dz in (-1.0, 0, 1.0)]; [caixa('fb', (.07, .07, 2.06), (0, -dy, 0), b, pai=f, bis=0) for dy in (.04, .80)]
def rua_x(y=RUA_Y):
    """street along x with kerbs, sidewalk, lamp posts, hydrant"""
    a = mat_asfalto(.12); w = 2.9; malha('asf', [(-160, y - w, .012), (160, y - w, .012), (160, y + w, .012), (-160, y + w, .012)], [(0, 1, 2, 3)], a); am = mat('cn_faixa', '#F6D24A', rug=.8); [caixa('fx', (1.7, .13, .012), (x, y, .02), am, bis=0) for x in np.arange(-60, 60, 3.4)]; g = mat('cn_guia', '#D8D0C4', rug=.9); [caixa('gu', (320, .24, .17), (0, y + s * (w + .12), .07), g, bis=.03) for s in (-1, 1)]
    cl = mat('cn_calc', '#CFC4B4', rug=.92); [caixa('ca', (320, 2.0, .13), (0, y + s * (w + 1.24), .055), cl, bis=.01) for s in (1,)]; [caixa('jt', (.03, 2.0, .01), (x, y + w + 1.24, .122), mat('cn_jt', '#9A9084', rug=1.), bis=0) for x in np.arange(-40, 40, 1.6)]; hidrante((3.9, y + w + .75, .12))
    for x in (-8.5, 8.5, 25., -25): v = vazio('ps', (x, y + w + .6, .12)); torno('pp', [(.16, 0), (.16, .10), (.07, .3), (.055, 3.6), (.09, 3.7)], (0, 0, 0), mat('cn_poste', '#2E5A54', rug=.5, esp=.5), n=20, pai=v); esfera('gb', .24, (0, 0, 3.95), mat('cn_gb', '#FFF6DA', rug=.3, emi=.5), v, 22)
def campo(gol=True):
    """football field with white lines and a goal"""
    malha('gr', [(-260, -60, 0), (260, -60, 0), (260, 420, 0), (-260, 420, 0)], [(0, 1, 2, 3)], relva('cn_gram', '#5C9440', '#86BC56')); br = mat('cn_cal', '#FBFFF4', rug=.9); [caixa('li', d, p, br, bis=0) for d, p in (((22, .12, .012), (0, 11.6, .008)), ((.12, 30, .012), (-8.6, -3.4, .008)), ((.12, 30, .012), (8.6, -3.4, .008)), ((17.2, .12, .012), (0, 1.8, .008)), ((8., .12, .012), (0, 7.6, .008)), ((.12, 4., .012), (-4, 9.6, .008)), ((.12, 4., .012), (4, 9.6, .008)))]
    A = np.linspace(0, 2 * np.pi, 60); malha('cc', [(r * math.cos(a), 1.8 + r * math.sin(a), .009) for a in A for r in (2.1, 2.22)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(59)], br)
    if not gol: return
    m = mat('cn_trave', '#FFFFFF', rug=.4, esp=.5); y = 11.6; [cil('tv', .065, 2.3, (s * 2.5, y, 1.15), m, n=18) for s in (-1, 1)]; tubo('tv', [(-2.5, y, 2.3), (2.5, y, 2.3)], .065, m, 14); rd = mat('cn_rede', '#F2F6F4', rug=.9)
    for x in np.arange(-2.5, 2.51, .26): tubo('rd', [(x, y, 2.3), (x, y + .9, 1.9), (x, y + 1.25, 0)], .008, rd, 4)
    for t in np.linspace(0, 1, 9): P = lambda x: (x, y + 1.25 * t ** .7, 2.3 * (1 - t) + .0); tubo('rd', [P(-2.5), P(2.5)], .008, rd, 4)
def fora(q0, q1, gol=True, tufo=True, longa=False):
    """school grounds by day; longa = more houses along the street for a driving shot"""
    ceu_f(20, .74); sol((.55, .55, -.62), 4.4, '#FFE8C2'); campo(gol); rua_x(); escola(); [N.arvore((x, y, 0), s, i) for i, (x, y, s) in enumerate(((-15.5, 24, 2.), (16, 24.5, 2.1), (21, 25, 1.9), (-23, 25, 2.), *(() if longa else ((-19, 13, 1.9), (15.5, 11.5, 1.8), (-12.6, 12.6, 1.6)))))]; mata(95, 170, -.5, 4, .05, PI - .05, c=(0, 5), t=(5., 9.)); [arbusto((x, ESC_Y - 1.0, 0), .7, i) for i, x in enumerate((-12, -9, -6, -3.6, 3.6, 6, 9, 12))]
    if longa: [casa_s((x, ESC_Y + 1.5, .1), 0, c, tl, vn, i) for i, (x, c, tl, vn) in enumerate(((-54, '#BFD8E8', '#5A6A8A', '#F6F0E4'), (-43, '#F2D8A8', '#8A4A5A', '#3E6A7E'), (-32, '#E8B0A0', '#6A4A5A', '#FFFFFF'), (-21, '#CFE0B8', '#7A5A4A', '#3E7A5A')))]; [N.arvore((x, 23.6, 0), 1.35, i + 9) for i, x in enumerate((-49, -38, -27))]; [arbusto((x, 24.2, 0), .7, i) for i, x in enumerate(np.arange(-58, -16, 2.6))]
    if longa:
        az = mat('cn_placa', '#2E6AC8', rug=.5); [cil('ph', .08, 5.6, (HX + s * 1.6, RUA_Y + 4.4, 2.8), mat('cn_poste', '#2E5A54', rug=.5, esp=.5), n=14) for s in (-1, 1)]; caixa('ph', (4.5, .12, 1.36), (HX, RUA_Y + 4.35, 5.4), BRC(), bis=.05); caixa('ph', (4.3, .12, 1.16), (HX, RUA_Y + 4.31, 5.4), az, bis=.04); letreiro('HOSPITAL', (HX, RUA_Y + 4.23, 5.4), 3.8, cor='#FFFFFF', esp=.02)
    tufo and tufos((-7, 7, -5.5, 8), 420, 5, (.04, .10)); 
def taxi(pose=((0, 0, 0), (0, 0, 0)), q0=0, q1=1, onde=None, farois=1.2):
    """yellow cab: the 1950s car with a roof sign and a checker band. onde(q) = (place, turn) per frame"""
    v, d = carro(pose[0], pose[1], cor='#F8C42A', cor2='#F8C42A', fita=False, farois=farois); pr = mat('cn_xp', '#1E1A24', rug=.5); br = mat('cn_xb', '#FFFFFF', rug=.5)
    for s in (-1, 1):
        for i in range(17):
            for k in range(2): caixa('xq', (.085, .012, .055), (-.92 + i * .085, s * (.832 - .02 * (i < 3)), .80 + k * .055), pr if (i + k) % 2 else br, pai=v, bis=0)
    caixa('pl', (.92, .24, .30), (-.20, 0, 2.07), mat('cn_taxi', '#FFF6D8', emi=.55), pai=v, bis=.05); [letreiro('TAXI', (-.20, s * .128, 2.07), .74, cor='#1E1A24', rot=(R90, 0, 0 if s < 0 else math.pi), esp=.006, pai=v) for s in (1, -1)]; caixa('plb', (.6, .16, .06), (-.20, 0, 1.90), pr, pai=v, bis=.01)
    if onde:
        v.rotation_mode = 'XYZ'; [(setattr(v, 'location', onde(q)[0]), setattr(v, 'rotation_euler', onde(q)[1]), v.keyframe_insert('location', frame=q), v.keyframe_insert('rotation_euler', frame=q)) for q in range(q0 - 2, q1 + 3)]; reta(v); x0 = onde(q0)[0][0]; anda_rodas(d['rodas'], lambda q: onde(q)[0][0] - x0, q0, q1)
    return v, d
# ---------------------------------------------------------------- hospital room
def cama_h(p=(0, 1.0, 0), cor='#7CC4D8'):
    """hospital bed: head end at +y, mattress top at z = CAM[2]"""
    v = vazio('cama', p); m = mat('cn_cromo', '#D4DCE6', rug=.2, met=.6, esp=.7); b = BRC(); z = CAM[2]
    caixa('es', (1.06, 2.06, .08), (0, 0, z - .22), b, pai=v, bis=.02); almof('co', (1.0, 2.0, .20), (0, 0, z - .10), mat('cn_len', '#FFFFFF', rug=.8), .07, pai=v); almof('tr', (.74, .20, .46), (0, .86, z + .30), mat('cn_len2', '#F2F6FC', rug=.85), .08, (-.28, 0, 0), pai=v)
    for y, h in ((1.03, .62), (-1.03, .30)): tubo('cb', [(-.52, y, .1), (-.52, y, z + h - .1), (-.42, y, z + h), (.42, y, z + h), (.52, y, z + h - .1), (.52, y, .1)], .026, m, 12, v); caixa('cp', (.9, .035, h * .62), (0, y, z + h * .52), mat('cn_cab', '#5AB4C8', rug=.4, esp=.5), pai=v, bis=.03)
    for s in (-1, 1): [tubo('gr', [(s * .55, y0, z + dz), (s * .55, y1, z + dz)], .015, m, 10, v) for dz in (.10, .24) for y0, y1 in ((-.75, .15),)]; [tubo('gr', [(s * .55, y, z - .2), (s * .55, y, z + .24)], .015, m, 10, v) for y in (-.75, -.45, -.15, .15)]; [cil('rd', .07, .05, (s * .47, y, .07), mat('cn_roda', '#2A2832', rug=.6), (0, R90, 0), 20, pai=v) for y in (-.95, .95)]
    return v
def coberta_h(p=(0, .62, 0), cor=('#5AA8E0', '#8CCBF2'), pai=None):
    """thick blanket over the legs, with folds"""
    z = CAM[2]; X, Y = np.meshgrid(np.linspace(-1, 1, 44), np.linspace(-1, 1, 40)); leg = np.exp(-((np.abs(X) - .30) / .20) ** 2) * .10 * np.clip((1 - Y) * .9 + .25, 0, 1) + .05; Z = z + .07 + leg + .012 * np.sin(X * 9 + Y * 5) + .010 * np.sin(Y * 13 - X * 4); q_ = np.clip((np.abs(X) - .82) / .18, 0, 1); Z = Z - q_ ** 1.6 * .30; W = X * (.60 - .02 * q_); V = np.c_[(p[0] + W).ravel(), (p[1] + Y * .82).ravel(), Z.ravel()]; I = np.arange(X.size).reshape(X.shape); F_ = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4)
    s = No('cn_cobh'); c = s.mi(s.fx(s.ma('SINE', s.ma('MULTIPLY', s.sep(s.tc.outputs['Object'])[1], 24.)), .5, .7), cor[0], cor[1]); o = malha('cobh', V, F_, s.fim(c, .9, .1), liso=True, pai=pai); d = o.modifiers.new('s', 'SOLIDIFY'); d.thickness = .05; tubo('dob', [(p[0] + x * .56, p[1] + .82, z + .15 + .02 * math.sin(x * 6)) for x in np.linspace(-1, 1, 12)], .055, mat('cn_len', '#FFFFFF', rug=.8), 14, pai); return o
def monitor_h(q0, q1):
    """screen on an arm (picture is drawn in 2D on tela(u, v))"""
    x, y, z, w, h = TELA; v = vazio('mon', (x, y, z)); v.rotation_euler = (0, 0, TROT); pl = mat('cn_plast', '#E4EAF0', rug=.4, esp=.5); caixa('cx', (w + .13, .12, h + .13), (0, .055, 0), pl, pai=v, bis=.04); caixa('tl', (w, .02, h), (0, -.012, 0), mat('cn_telah', '#12263A', rug=.2, esp=.6, emi=.25), pai=v, bis=0); tubo('br', [(0, .12, 0), (0, .30, -.1), (0, .34, -1.45)], .032, mat('cn_cromo', '#D4DCE6', rug=.2, met=.6, esp=.7), 12, v); [tubo('pe', [(0, .34, -1.46), (.34 * math.cos(a), .34 + .34 * math.sin(a), -1.56)], .022, pl, 10, v) for a in np.arange(5) * 1.257]; [cil('bt', .018, .02, (w / 2 - .06 - i * .06, -.02, -h / 2 - .035), mat('cn_bt%d' % i, ('#4AD07A', '#F0C23A', '#E84A3E')[i], emi=.7), (R90, 0, 0), 14, pai=v) for i in range(3)]
def soro(p=(1.0, 1.95, 0)):
    m = mat('cn_cromo', '#D4DCE6', rug=.2, met=.6, esp=.7); tubo('sr', [(*p[:2], .1), (*p[:2], 2.1)], .016, m, 10); tubo('sr', [(p[0] - .16, p[1], 2.06), (p[0], p[1], 2.12), (p[0] + .16, p[1], 2.06)], .012, m, 8); almof('bs', (.20, .07, .30), (p[0] - .15, p[1], 1.86), mat('cn_bolsa', '#BFE8F6', rug=.15, esp=.7), .03); tubo('mg', [(p[0] - .15, p[1], 1.70), (p[0] - .2, p[1] - .1, 1.3), (p[0] - .4, p[1] - .2, .95)], .007, mat('cn_mang', '#E8F6FA', rug=.3), 8); [tubo('pe', [(*p[:2], .1), (p[0] + .28 * math.cos(a), p[1] + .28 * math.sin(a), .03)], .016, m, 8) for a in np.arange(5) * 1.257]
def quarto_h(q0, q1, cama_=True, coberta_=True, monitor_=True):
    """sunny hospital room, lens looks to +y"""
    mundo('ceu4_dia', amb='#C8DCF8', forca=.92, rot=30, chao='#F4F6F0'); sol((.45, .60, -.62), 1.9, '#FFF0D2'); y1 = 2.75; pr = _parede('menta', '#BFE4DA', '#D6F0E8'); sala_m(-3.4, 3.4, y1, 3.2, pr, None, None, teto='#F6F8F6'); xadrez_p('cn_ph', -4., 4., -7., y1 + .2, .5, '#F6F4EE', '#A8D8D0'); [setattr(o, 'visible_shadow', False) for o in bpy.data.objects if o.name.startswith(('forro', 'pl'))]
    b = BRC(); caixa('fx', (6.8, .06, .10), (0, y1 - .03, 1.12), mat('cn_fxh', '#5AB4A8', rug=.6), bis=.015); caixa('rd', (6.8, .05, .16), (0, y1 - .02, .08), b, bis=.01); janela_r((2.15, y1 - .04, 1.95), 1.25, 1.35, cor='#FBF6EC', forca=1.1); cz = vazio('cz', (-2.55, y1 - .03, 2.25)); vm = mat('cn_verm', '#D8322E', rug=.4); caixa('cq', (.62, .04, .62), (0, 0, 0), b, pai=cz, bis=.05); [caixa('cr', d, (0, -.03, 0), vm, pai=cz, bis=.01) for d in ((.44, .03, .15), (.15, .03, .44))]
    ar = MADR('#E8F0EC', 1.5); caixa('ar', (.95, .5, .82), (2.55, y1 - .28, .41), ar, bis=.02, eixo=0); [caixa('gv', (.84, .03, .20), (2.55, y1 - .545, .18 + i * .25), mat('cn_gvh', '#9AD4CC', rug=.5), bis=.02) for i in range(3)]; [cil('px', .022, .03, (2.55, y1 - .575, .18 + i * .25), mat('cn_cromo', '#D4DCE6', rug=.2, met=.6, esp=.7), (R90, 0, 0), 14) for i in range(3)]; vaso_f((2.4, y1 - .30, .82)); [cil('fr', .05, .16, (2.68 + i * .13, y1 - .26, .90), mat('cn_fr%d' % i, ('#E8883A', '#5A9AE0')[i], rug=.2, esp=.6), n=20) for i in range(2)]
    if cama_: cama_h((0, 1.0, 0)); soro()
    if coberta_: coberta_h()
    if monitor_: monitor_h(q0, q1)
    luz((-1.6, -3.0, 1.9), 95, '#FFF8EC', 1.1); luz((2.0, -2.2, 1.8), 50, '#E0F0FF', .9)
def vaso_f(p):
    torno('vs', [(.001, 0), (.07, 0), (.09, .08), (.06, .17), (.075, .20), (.06, .20), (.05, .17), (.001, .10)], p, mat('cn_vaso', '#F2B63A', rug=.3, esp=.5), n=26); vd = mat('cn_caule', '#4E9A4A', rug=.8)
    for i, c in enumerate(('#FF6A7A', '#FFFFFF', '#FF9A3E', '#B07AE8', '#FF6A7A')): a = i * 1.257; e = (p[0] + .13 * math.cos(a), p[1] + .08 * math.sin(a), p[2] + .40 + .05 * (i % 2)); tubo('cl', [(*p[:2], p[2] + .18), e], .007, vd, 6); [esfera('pt', (.032, .02, .032), (e[0] + .038 * math.cos(b), e[1] - .01, e[2] + .038 * math.sin(b)), mat('cn_pt' + c, c, rug=.8), None, 12) for b in np.arange(6) * 1.047]; esfera('mi', .024, (e[0], e[1] - .02, e[2]), mat('cn_miolo', '#FFD23E', rug=.8), None, 12)
# ---------------------------------------------------------------- the pen cap, and the windpipe from inside
def tampa_c(p=(0, 0, 0), rot=(0, 0, 0), s=1., mordida=True, cor='#2E6AE0'):
    """giant blue pen cap, closed end with the hole towards -y; about 1.9 long and .36 in radius"""
    v = vazio('tampa', p); v.rotation_euler = rot; v.scale = (s,) * 3; m = mat('cn_tampa', cor, rug=.22, esp=.7); m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = .5; e = mat('cn_furo', '#0A1022', rug=1., esp=0.)
    pf = [(.095, .10), (.10, .0), (.17, .0), (.225, .03), (.25, .10), (.29, .55), (.33, 1.1), (.36, 1.75), (.38, 1.78), (.38, 1.88), (.33, 1.9)]; P_ = np.array(pf); n = 96; a = np.linspace(0, 2 * np.pi, n, endpoint=False); k = []
    for r, y in densa(P_, 60):
        d = np.zeros(n)
        if mordida:
            for a0, y0, wa, wy, f in ((.7, .30, .20, .055, .040), (.35, .36, .18, .05, .030), (1.15, .42, .20, .05, .036), (2.6, .34, .22, .06, .040), (2.95, .44, .18, .05, .032), (4.6, .30, .20, .06, .030), (5.3, .50, .22, .06, .036), (1.9, .56, .18, .05, .030)): da = (a - a0 + np.pi) % (2 * np.pi) - np.pi; d += f * np.exp(-(da / wa) ** 2 - ((y - y0) / wy) ** 2)
        R_ = r - d * (r > .2); k.append(np.c_[np.cos(a) * R_, np.full(n, y), np.sin(a) * R_])
    V = np.concatenate(k); L_ = len(k); F_ = np.array([(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(L_ - 1) for i in range(n)]); malha('tp', V, F_, m, liso=True, pai=v); cil('fu', .097, .02, (0, .09, 0), e, (R90, 0, 0), 48, pai=v); torno('bo', [(.098, -.006), (.122, -.010), (.128, .004), (.10, .01)], (0, 0, 0), mat('cn_borda', '#7AA6FF', rug=.3, esp=.6), (R90, 0, 0), 60, v)
    c = [(.0, .02, .24), (.0, .10, .39), (.0, .5, .44), (.0, 1.1, .45), (.0, 1.35, .43)]; V = []; [V.extend([(-w, y, z - .035), (w, y, z - .035), (w * .8, y, z + .035), (-w * .8, y, z + .035)]) for (x, y, z), w in zip(c, (.09, .10, .09, .075, .05))]; o = malha('clip', V, [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j) for i in range(4) for j in range(4)] + [(3, 2, 1, 0), (16, 17, 18, 19)], m, pai=v); bisel(o, .015); esfera('bc', (.05, .07, .04), (0, 1.28, .39), m, v, 16); return v
def densa(P_, n): d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))]; s = np.linspace(0, d[-1], n); return np.c_[np.interp(s, d, P_[:, 0]), np.interp(s, d, P_[:, 1])]
def traqueia(q0, q1, comp=9., cap=True):
    """inside of a windpipe (cartoon, clean): soft pink rings that breathe, lens on the axis looking to +y"""
    mundo('ceu4_dia', amb='#FF9AA0', forca=.34, rot=0, chao='#B04A6A'); s = No('cn_traq'); v = s.tc.outputs['Object']; X = s.sep(v); an = s.ma('SINE', s.ma('MULTIPLY', X[1], 2 * math.pi / .55)); n1 = s.ru(v, 2.2, 4, .6); c = s.mi(s.fx(an, -.4, .8), '#D8556E', '#FFB4B0'); c = s.mi(s.fx(n1, .60, .80, 0, .45), c, '#FFD8CE'); m = s.fim(c, .30, .55)
    nY, nA = 200, 72; Y = np.linspace(-1.8, comp, nY); A = np.linspace(0, 2 * np.pi, nA, endpoint=False); Yg, Ag = np.meshgrid(Y, A, indexing='ij'); I = np.arange(nY * nA).reshape(nY, nA); J = np.roll(I, -1, 1); F_ = np.stack([I[:-1], I[1:], J[1:], J[:-1]], -1).reshape(-1, 4)
    def fn(q):
        r = .92 + .055 * np.sin(Yg * 2 * np.pi / .55) + .03 * np.sin(Ag * 3 + Yg * 1.2) + .035 * math.sin(q * .13) * np.cos(Yg * 1.1 - q * .10); ap_ = np.exp(-((Yg - 3.2) / .9) ** 2) * .40; r = r * (1 - ap_); return np.c_[(np.cos(Ag) * r + .10 * np.sin(Yg * .55)).ravel(), Yg.ravel(), (np.sin(Ag) * r * 1.04 + .06 * np.sin(Yg * .8)).ravel()]
    from malha3 import Dina; Dina('traq', F_, [m], [0] * len(F_), fn, None, True, 0.)
    luz((.0, -.4, .25), 26, '#FFF4E8', .15); luz((-.15, 1.55, .35), 26, '#F4FAFF', .12); luz((0, 6.5, 0), 40, '#FF8A6A', .5)
    if cap: return tampa_c((.10 * math.sin(2.6 * .55), 2.5, .02), (.05, .22, .06))

def moldura_f(p, w, h):
    """picture frame that faces +y (the picture is drawn in 2D)"""
    v = vazio('mf', p); m = MADR('#C8963A', 1.8); [caixa('mm', (.07, .06, h + .14), (s * (w / 2 + .035), -.01, 0), m, pai=v, bis=.015, eixo=2) for s in (-1, 1)]; [caixa('mm', (w + .14, .06, .07), (0, -.01, s * (h / 2 + .035)), m, pai=v, bis=.015, eixo=0) for s in (-1, 1)]; caixa('mt', (w, .02, h), (0, -.02, 0), mat('cn_mf', '#F4EFE4', rug=.8), pai=v, bis=0)
