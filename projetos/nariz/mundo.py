# mundo.py : one place per scene
from navio3d import *
import plano, navio_medidas
from mov import lisa, quica
def A1(): doca('A1', tipo='nariz', rosto=False); obra((0, -.35, 0), 5.0, plano.PLAT, 1.3); luz((1.6, -2.6, 3.4), 60, '#FFF0DC', .5); luz(plano.SOLDA, 26, '#BFE4FF', .1)
def N1(): doca('N1', tipo='nariz', rosto=False); obra((0, -.35, 0), 5.0, plano.PLAT, 1.3); luz((1.6, -2.6, 3.4), 60, '#FFF0DC', .5); luz(plano.SOLDA, 26, '#BFE4FF', .1)
def B1():
    q0, q1 = Q_('B1'); ceu(40); a = navio_v(tipo='faca', det=False); b = navio_v(tipo='nariz', det=False); balanco(a, (9, 17, 0), q0, q1, anda=lambda q: (q - q0) * .07); balanco(b, (-3, -8, 0), q0, q1, f=1.4); mar(q0, q1, (-.34, 0), 1.2, (8, -8), ((a, 1.), (b, .35))); longe(-6); onda_proa(a, 1.4, q0, q1); onda_proa(b, .5, q0, q1, False)
def B2(): sucata(*Q_('B2'))
def C1():
    q0, q1 = Q_('C1'); cais(q0, q1, 60, foco=(4, 8)); v = navio_v(tipo='faca'); balanco(v, plano.CAIS_K, q0, q1, am=.3); [armazem((-34 - i * 15, -14, 0), 13, 11, 8, ('#D0987C', '#C8785E')[i % 2], math.pi, 4) for i in range(2)]; amarra(((0., 1.05, .42), (-1.2, 5.6, 2.4)), .05); caixas_c(((7.9, .3, 0), (8.5, -.7, 0)))
def amarra(L_, r=.07):
    a, b = [np.array(p, float) for p in L_]; tubo('amarra', [tuple(a + (b - a) * t + np.array([0, 0, -.9 * 4 * t * (1 - t) * .5])) for t in np.linspace(0, 1, 18)], r, mat('corda_a', '#D8B070', rug=.9), 8)
def caixas_c(P): [N.caixote(p, (.8, .6, .55), .3 * i) for i, p in enumerate(P)]
def C2():
    q0, q1 = Q_('C2'); cais(q0, q1, 215, z=-1.3, foco=(5, 6)); v = navio_v(tipo='nariz', rosto=False); balanco(v, plano.CAIS_N, q0, q1, am=.45); amarra(((-1.5, 1.05, .42), (-2.4, 5.2, 4.7)), .05); [armazem((-13 - i * 14, -11, 0), 12, 11, 8, ('#D0987C', '#C8785E')[i % 2], 0, 4) for i in range(3)]; JO.rolo_corda((5.2, .2, 0), .24); N.caixote((2.2, -.7, 0), (.8, .6, .55), .3); N.caixote((2.0, .2, 0), (.6, .5, .45), -.2)
def D1():
    q0, q1 = Q_('D1'); cais(q0, q1, 20, foco=(0, 8)); v = navio_v(tipo='faca'); balanco(v, (-12., 6.5, -1.6), q0, q1, am=.3); m = MAD('#C08450')
    for i, x in enumerate(plano.MESA): placa((x, .78, 0), 1.35, .62, 0., 1.55); caixa('mesa', (1.15, .7, .07), (x, .25, .74), m, bis=.02, eixo=0); [caixa('pm', (.07, .07, .74), (x + a * .5, .25 + b * .28, .36), PAU(), bis=.01) for a in (-1, 1) for b in (-1, 1)]
    r = rg(3); ou = mat('ouro_m', '#E0A83E', rug=.32, met=.55, esp=.8); L_ = []; n = 330; d = .46 * np.sqrt(r.random(n)); a = r.uniform(0, 6.28, n); z = .78 + .52 * np.clip(1 - d / .46, 0, 1) * r.uniform(.6, 1, n); C_ = cil('moe', .055, .014, (0, 0, -9), ou, n=16)
    for k in range(n): c = C_.copy(); c.location = (plano.MESA[0] + d[k] * math.cos(a[k]) * 1.05, .25 + d[k] * math.sin(a[k]) * .62, z[k]); c.rotation_euler = (r.normal(0, .5), r.normal(0, .5), 0); liga(c)
    c = C_.copy(); c.location = (plano.MESA[1] + .02, .16, .79); liga(c); PA.bandeiras((-7, 1.2, 4.4), (7, 1.2, 4.4), 14); [tubo('pau_b', [(x, 1.2, 0), (x, 1.2, 4.6)], .05, PAU(), 8) for x in (-7, 7)]
def D2():
    q0, q1 = Q_('D2'); cais(q0, q1, 20, foco=(0, 8)); v = navio_v(tipo='nariz', rosto=True); balanco(v, plano.CAIS_N, q0, q1, am=.15); [o.delete() if 0 else setattr(o, 'hide_render', True) for o in bpy.data.objects if o.name.startswith(('d_riso', 'd_linha'))]
    r = mat('tinta_r', '#F03A2A', rug=.55, esp=.3); k = mat('tinta_k', '#1A1622', rug=.6); n = 14
    for i in range(n):
        for m, e, fo, w0, w1 in ((r, .85, .055, 12.2, 19.2), (k, .12, .075, 12.4, 19.0)):
            f = lambda u, w, i=i, e=e, w0=w0, w1=w1: (lambda U: (w0 + (w1 - w0) * U, 1.0 + 1.0 * (2 * U - 1) ** 2 + (w - .5) * e * max(0., 1 - (2 * U - 1) ** 2) ** .55))(1 - (i + u) / n)
            o = decal(v, 'pinta', f, m, 6, 8 if e > .5 else 3, fo); a = 416 + i * 2.6; [(setattr(o, 'hide_render', h), o.keyframe_insert('hide_render', frame=q)) for q, h in ((q0 - 2, True), (int(a), False))]
    tubo('cabo_p', [(-6.6, 3.2, 5.2), (-6.6, 1.9, 1.1)], .02, mat('cabo', '#3A3640', rug=.6), 6) if 0 else None
def E1():
    q0, q1 = Q_('E1'); ceu(40); a = navio_v(tipo='faca'); b = navio_v(tipo='nariz', rosto=True); balanco(a, (10, 8, 0), q0, q1, anda=lambda q: (q - q0) * .10, am=1.3); balanco(b, (-34, -5, 0), q0, q1, f=1.4); mar(q0, q1, (-.42, 0), 1.25, (14, -12), ((a, 1.), (b, .3))); longe(-6); onda_proa(a, 2.0, q0, q1, vel=.5); onda_proa(b, .5, q0, q1, False)
def E2():
    q0, q1 = Q_('E2'); ceu(60); b = navio_v(tipo='nariz', rosto=True); balanco(b, (0, 0, .25), q0, q1, f=1.4, am=.6); mar(q0, q1, (-.40, 0), 1., (20, -6), ((b, .3),)); longe(-6); onda_proa(b, .6, q0, q1, False)
def F1():
    q0, q1 = Q_('F1'); ceu(60); a = navio_v(tipo='faca'); balanco(a, (0, 0, .1), q0, q1, am=1.2); mar(q0, q1, (-.60, 0), 1.35, (24, -4), ((a, 1.6),)); longe(-6); onda_proa(a, 3.4, q0, q1, vel=.62, cresce=lambda q: .35 + .65 * lisa((q - 606) / 56.) + .05 * math.sin(q * .4), abre=.30)
def F2(): caldeiras(*Q_('F2'), carvao=plano.CARVAO)
def cadeira_m(p=(0, 0, 0)):
    v = vazio('cad', p); m = MAD('#C8743A'); r = mat('estofo', '#B8402E', rug=.6); caixa('as', (.44, .42, .06), (0, 0, 0), r, pai=v, bis=.02); [caixa('pc', (.05, .05, .46), (a * .19, b * .18, -.24), m, pai=v, bis=.01, eixo=2) for a in (-1, 1) for b in (-1, 1)]; [caixa('en', (.05, .05, .56), (a * .19, .19, .28), m, pai=v, bis=.01, eixo=2) for a in (-1, 1)]; [caixa('tr', (.36, .04, .09), (0, .19, z), m, pai=v, bis=.01, eixo=0) for z in (.25, .45)]; return v
def G2():
    q0, q1 = Q_('G2'); caldeiras(q0, q1, carvao=lambda q: 0.)
    for i in range(3): v = cadeira_m(); v.scale = (1.15,) * 3; tomba(v, lambda q, i=i: plano.cadeira_G(i, q), q0, q1)
    v = cadeira_m((-2.7, 1.2, .53)); v.rotation_euler = (0, 0, .5); v = cadeira_m((-3.4, 1.9, .53)); v.rotation_euler = (0, 0, -.7)
def G3(): q0, q1 = Q_('G3'); caldeiras(q0, q1, carvao=lambda q: 0.); v = INT.cama((0, 0, 0), 0, '#3E6EC8'); tomba(v, lambda q: (plano.cama_G(q), (.03 * math.sin(q * .45), 0, math.pi)), q0, q1); [o.data.materials.clear() if 0 else setattr(o, 'hide_render', True) for o in bpy.data.objects if o.name.startswith('tra') and o.parent == v]
FOG = lambda a, b, m=.97: ('#C9D3DC', a, b, m)
def neblina_(ne):
    """thick fog inside the materials: no bright rims, no shiny far water"""
    poe_neblina([m for m in bpy.data.materials if m.use_nodes], ne)
    for m in bpy.data.materials:
        b = m.node_tree.nodes.get('Principled BSDF') if m.use_nodes else None
        if not b or not b.inputs['Emission Strength'].links: continue
        f = b.inputs['Emission Strength'].links[0].from_socket
        for k in ('Specular IOR Level', 'Coat Weight'): i = b.inputs[k]; x = m.node_tree.nodes.new('ShaderNodeMath'); x.operation = 'MULTIPLY_ADD'; m.node_tree.links.new(f, x.inputs[0]); x.inputs[1].default_value = -i.default_value; x.inputs[2].default_value = i.default_value; x.use_clamp = True; m.node_tree.links.new(x.outputs[0], i)
        x = m.node_tree.nodes.new('ShaderNodeMath'); x.operation = 'MULTIPLY_ADD'; m.node_tree.links.new(f, x.inputs[0]); x.inputs[1].default_value = -.5; x.inputs[2].default_value = 1.5; m.node_tree.links.new(x.outputs[0], b.inputs['IOR'])
def nublado(): mundo('ceu4_dia', amb='#C4D2E4', forca=.95, rot=0, chao='#8FA0AC'); fundo_cor('#C9D3DC'); sol((-.3, .5, -.75), .9, '#F4F2EC')
CINZA = ('#5E7E8E', '#86A2AE', '#C2D4DA')
def H1(): q0, q1 = Q_('H1'); nublado(); a = navio_v(tipo='faca'); balanco(a, (0, 0, 0), q0, q1, am=.5); mar(q0, q1, (0, 0), .35, (24, -8), calmo=.5, cores=CINZA, neb=FOG(16, 80)); neblina_(FOG(16, 80))
def I1(): q0, q1 = Q_('I1'); nublado(); b = navio_v(tipo='nariz', rosto=True); tomba(b, lambda q: ((plano.vem_I(q), 0, 1.55 + .25 * math.sin(q * .09)), (.01 * math.sin(q * .07), -.035 + .02 * math.sin(q * .09 + 1), 0)), q0, q1); mar(q0, q1, (-.02, 0), .5, (4, -4), ((b, .3),), calmo=.4, cores=CINZA, neb=FOG(8, 48)); onda_proa(b, .45, q0, q1, False).location = (0, 0, -1.45); neblina_(FOG(8, 48))
def J1(): q0, q1 = Q_('J1'); corte_mar(plano.YC, q0, q1, -.30, plano.h_J, fundo=-17.); navio_v(tipo='faca'); luz((22, -12, -4), 1500, '#CFF6F4', 3.); luz((8, -14, -4), 1200, '#CFF6F4', 3.)
def K1(): q0, q1 = Q_('K1'); corte_mar(plano.YC, q0, q1, -.30, plano.h_K, fundo=-17.); navio_v(tipo='nariz', rosto=True); luz((24, -12, -4), 1500, '#CFF6F4', 3.); luz((10, -14, -4), 1200, '#CFF6F4', 3.)
def P1():
    q0, q1 = Q_('P1'); ceu_por(60, 1.05, '#E8DCF4', '#D8B4A0'); cabine(q0=q0, q1=q1, sem_meio=(0, 1, 2, 3, 4), sem_esq=(1, 2, 3), y0=-1.6, filas=range(0, 4)); parede_fundo(None, q0, q1); luz((.6, 1.5, 1.7), 19, '#FFF0DC', .4); fica = set()
    antes = set(bpy.data.objects); assento((XA, FILA(0), 0)); nuvens([(x, y, z, t) for x, y, z, t in ((-8, 16, -2.2, 2.6), (3, 22, -1.0, 3.), (-3, 30, 4.5, 3.4), (9, 34, 3., 3.), (-16, 28, 1.5, 3.4), (1.5, 9, -3.4, 1.7), (-5, 10, -4.0, 1.9))], .02, q0, q1); novo = set(bpy.data.objects) - antes
    L_ = luz((1.2, .2, 2.6), 55, '#FFF0DC', .6); sol(plano.SOL, 2.6, '#FFE0BE')
    for o in bpy.data.objects:
        if o.type not in ('MESH', 'CURVE', 'LIGHT'): continue
        v = o in novo or o == L_ or o.type == 'LIGHT' and o.data.type == 'SUN'
        for q, h in ((q0 - 2, v), (plano.SOME, not v)): o.hide_render = h; o.keyframe_insert('hide_render', frame=q)
def L1():
    q0, q1 = Q_('L1'); corte_mar(plano.YL, q0, q1, -.4, plano.h_L, fundo=-36., larg=110., atras=21.); cargueiro(); luz((66, -26, -7), 5200, '#CFF6F4', 5.); luz((40, -30, -8), 4200, '#CFF6F4', 5.); v = bote((80, -5., .1), .3); v.scale = (2.6,) * 3
def M1():
    q0, q1 = Q_('M1'); nublado(); a = navio_v(tipo='faca'); b = navio_v(tipo='nariz', rosto=False); tomba(a, lambda q: ((-22.3, 0, .10 * math.sin(q * .085)), (0, 0, 0)), q0, q1); tomba(b, lambda q: ((22.9, 0, 1.15 + .12 * math.sin(q * .08 + 2)), (0, 0, 0)), q0, q1); mar(q0, q1, (-.02, 0), .5, (0, -4), calmo=.4, cores=CINZA, neb=FOG(8, 60)); neblina_(FOG(8, 60))
