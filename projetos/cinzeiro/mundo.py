# mundo.py : one place per scene
from cinzeiro3d import *
import plano
def A1(): cab_solo('A1', extra=(((-.35, .75, 1.50), 19, '#FFF0DC', .4),))
def B1(): q0, q1 = Q_('B1'); ambiente_b(); porta_lav(q0, q1, cinz=lambda q: q < plano.PEGA)
def ambiente_b(noite=False): mundo('ceu4_dia', amb='#C8D4F4' if not noite else '#8A9CF0', forca=.34 if not noite else .24, chao='#E8CDB8' if not noite else '#5A58A0')
def C1(): cab_solo('C1', luzes=.6, extra=(((0., -1.2, 1.7), 13, '#FFF0DC', .4),), y0=-3.4)
def D1(): cab_solo('D1', luzes=.8, extra=(((-.2, .7, 1.5), 13, '#FFF0DC', .4),))
def E1(): cab_solo('E1', luzes=.8, extra=(((-.3, .7, 1.5), 15, '#FFF0DC', .4),))
def F1(): cab_solo('F1', luzes=.8, extra=(((-.1, .8, 1.5), 15, '#FFF0DC', .4),))
def G1(): cab_solo('G1', 'tarde', luzes=.75, extra=[((1.2, y, 1.5), 8, '#FFE6CC', .4) for y in (2., 0., -1.8)], sem=(), sem_dir=range(0, 9), y0=-4.4, filas=range(0, 8), lados=(-1,))
def ceu_voo(c, f, seed=5):
    q0, q1 = Q_(c); mundo('ceu4_por', amb='#D8B8E0', forca=.80, rot=70, chao='#F0B090'); sol(plano.SOLT, 2.6, '#FFC890'); v = jato(rodas=False); v.location = (0, 0, 0); w = vazio('voa'); v.parent = w; v.scale = (.42,) * 3; tomba(w, f, q0, q1); r = rg(seed); nuvens([(x, y, z, t) for x, y, z, t in zip(r.uniform(-90, 90, 60), r.uniform(60, 260, 60), r.uniform(-30, -15, 60), r.uniform(6, 13, 60))] + [(-13, 74, -4, 3.2), (15, 80, 14, 3.6)], 0., q0, q1, cor='#F0A890')
def H1(): ceu_voo('H1', plano.voo_H)
def H2():
    cab_solo('H2', 'tarde', luzes=.8, voa=True, extra=(((-.1, .7, 1.5), 15, '#FFE8D0', .4),))
def J1(): q0, q1 = Q_('J1'); ambiente_b(); porta_lav(q0, q1)
def K1(): q0, q1 = Q_('K1'); ambiente_b(); lavabo(q0, q1); luz_lav()
def L1(): q0, q1 = Q_('L1'); ambiente_b(); lavabo(q0, q1, True, plano.brasa); luz_lav(.8)
def M1(): q0, q1 = Q_('M1'); ambiente_b(); lavabo(q0, q1, True, plano.brasa); luz_lav(.45)
def M2(): ceu_voo('M2', plano.voo_M, 8)
def N1():
    q0, q1 = Q_('N1'); ambiente_b(); porta_lav(q0, q1); z = cinz3(CIN); tomba(z, plano.cinz_N, q0, q1); z.scale = (1.,) * 3; PC3.EXTRA.append(lambda q: setattr(z, 'hide_render', False))
def O1():
    q0, q1 = Q_('O1'); ceu(40, .62, '#B8B0B0'); patio_a(); jato((-2.4, 34, 0), PI / 2); terminal((6, 76, 0), 0., 16, .2)
    w = bpy.context.scene.world.node_tree.nodes; bg = [n for n in w if n.type == 'BACKGROUND' and not n.inputs[1].links]; f0 = [n.inputs[1].default_value for n in bg]; S_ = [(o, o.data.energy) for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type == 'SUN']; J_ = [m.node_tree.nodes['Principled BSDF'] for m in bpy.data.materials if m.name in ('jan_ext', 'cz_vid2', 'cz_vid')]
    def f(q):
        u = plano.hora_O(q); d = float(np.clip((1 - u) / .35, 0, 1)); d = d * d * (3 - 2 * d); [setattr(n.inputs[1], 'default_value', a * (.20 + .80 * d)) for n, a in zip(bg, f0)]; a = -1.0 + 2.2 * u
        for o, e in S_: o.data.energy = e * (.05 + .95 * d); o.data.color = (1., .92 - .35 * max(0, u - .3) * 1.4, .80 - .70 * max(0, u - .3) * 1.2) if u < .95 else (.6, .7, 1.); o.rotation_euler = Vector((math.sin(a), .55, -max(.28, math.cos(a)))).to_track_quat('-Z', 'Y').to_euler()
        [setattr(b.inputs['Emission Strength'], 'default_value', .2 + 3.2 * (1 - d)) for b in J_]
    PC3.EXTRA.append(f); luz((-1.2, -2.2, 2.6), 60, '#FFE2B8', .6)
def P1(): q0, q1 = Q_('P1'); ambiente_b(True); porta_lav(q0, q1, cinz=lambda q: q >= plano.DEVOLVE, noite=True)
def Q1(): cab_solo('Q1', 'noite', luzes=.8, extra=(((0., -1.0, 1.7), 13, '#FFE8C8', .4),), y0=-3.4)
def R1(): q0, q1 = Q_('R1'); ambiente_b(True); porta_lav(q0, q1, cinz=lambda q: True, noite=True); luz((-.3, -1.9, 1.7), 9, '#FFE8C8', .4)
def S1(): q0, q1 = Q_('S1'); ambiente_b(True); porta_lav(q0, q1, cinz=lambda q: True, noite=True); luz((.1, -3.0, 1.9), 15, '#FFE8C8', .5)
