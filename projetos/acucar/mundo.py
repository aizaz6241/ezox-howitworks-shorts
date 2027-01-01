# mundo.py : one place per scene
from prisao3d import *
from prisao3d import _blocos
import plano
MEIA = lambda x: int(np.clip(3.6 + .45 * math.sin(x * 1.7) - .22 * (x - 1.), 2, 5))      # half-built wall of A1 and R1
def _obra_A(c): q0, q1 = Q_(c); patio_p('dia', MEIA, arame=False, torre=False); obra(q0, q1); palete((-3.3, -1.0, 0), .2); torre_vig((-6.4, 6.4, 0), .1, .80); balde3((-.02, -1.75, 0), None, 1., False, (0, 0, .5), '#3E8AE0')
def A1(): _obra_A('A1')
def B1():
    q0, q1 = Q_('B1'); patio_p('dia', MEIA, arame=False, torre=False); obra(q0, q1); torre_vig((-6.4, 6.4, 0), .1, .80)
def C1(): escrit(*Q_('C1'), abajur=False)
def C2():
    """the wall stands, only one last gap is open"""
    q0, q1 = Q_('C2'); vao = lambda xm, i: DX0 - BW < xm < DX1 + BW and i >= 0; patio_p('dia', NF, corta=lambda m, i: DX0 - .56 < m < DX1 + .56, torre=False); torre_vig((-6.0, 5.2, 0), .1, .82); carriola((-.55, -2.1, 0), .35, 1., 'blocos'); palete((2.75, -1.6, 0), -.1, 2)
    for i, a in enumerate(plano.FECHA):      # course by course the way out disappears
        L_ = [t for t in fiadas(XE, XC, NF)[0] if abs(t[2] - i * BH) < .01 and DX0 - .57 < (t[0] + t[1]) / 2 < DX1 + .57]; w = vazio('fec'); _blocos('fec', L_, w, seed=20 + i); caixa('msf', (2.24, ESPM - .044, BH), (DXM, ESPM / 2, (i + .5) * BH - .008), MASSA(), pai=w, bis=0); tomba(w, lambda q, a=a: ((0, 0, .9 * max(0., (a - q) / 6.) ** 1.5), (0, 0, 0)), q0, q1); mostra_v(w, lambda q, a=a: q >= a - 6)
def D1(): cela(*Q_('D1'), pote=plano.pote_D)
def E1(): cela(*Q_('E1'), cama=plano.cama_E, pote=plano.pote_E, aberta=True); [mostra(o, lambda q: q < 466) for o in bpy.data.objects if o.name.startswith('cb') and o.parent and o.parent.name.startswith('cat')]
def F1():
    q0, q1 = Q_('F1'); patio_p('dia', lambda x: 8, arame=False, torre=False); torre_vig((-5.6, 5.2, 0), .1, .82)
    for i in range(5):
        v = saco_p((0, 0, 0), (0, 0, 0), 1.); w = vazio('q%d' % i); v.parent = w; v.location = (0, 0, 0); v.rotation_euler = (0, 0, 0)
        for q in range(q0 - 2, q1 + 3): p, r, k = plano.saco_F(i, q); w.location = (p[0], p[1] - .95, p[2]); w.rotation_euler = (0, 0, r); w.scale = (1 + k * .5, 1 + k * .5, 1 - k); [w.keyframe_insert(a, frame=q) for a in ('location', 'rotation_euler', 'scale')]
        reta(w)
    palete((-3.2, -.9, 0), .1, 3)
def G1(): escrit(*Q_('G1'), bolo=True, porta_mac=lambda q: q < plano.TIRA, abajur=False)
def H1(): q0, q1 = Q_('H1'); patio_p('dia', lambda x: 11, arame=False, torre=False); torre_vig((-5.0, 5.2, 0), .1, .82); carriola((3.2 - 6.2, -1.2, 0), .3)
def I1(): q0, q1 = Q_('I1'); patio_p('tarde', NF); saco_p((3.0, -.40, 0), (0, 0, -.2), 1., 'CEMENT')
def J1(): q0, q1 = Q_('J1'); patio_p('tarde', NF, torre=False)
def K1(): q0, q1 = Q_('K1'); patio_p('tarde', NF, porta=True, torre=False); balde3((2.95, -.55, 0), None, 1.1, False, (0, 0, .5), '#3E8AE0')
def L1(): q0, q1 = Q_('L1'); patio_p('tarde', NF, porta=True, torre=False)
def _luar(): luz((-2., 9., 5.), 900, '#BFD4FF', 1.5); luz((4.5, 16., 6.), 1500, '#AFC8FF', 2.)
def _lanterna(p, w=60): JO.lampiao(p, s=1.25); luz((p[0], p[1] - .1, p[2] + .35), w, '#FFB85E', .15, True)
def M1():
    q0, q1 = Q_('M1'); patio_p('noite', NF, porta=True, torre=False); _lanterna((.72, -.42, 0), 46); luz((2.6, -2.2, 2.3), 60, '#9CB4FF', .8); luz((2.25, -1.0, 1.6), 16, '#FFD9A0', .3); v, g = macaneta(None, (0, 0, 0), 1.5); tomba(v, lambda q: ((MAC[0], -plano.mac_M(q), MAC[1]), (0, 0, 0)), q0, q1)
    # soft mortar that bulges round the plate
    r = rg(3); n = 26; a = np.linspace(0, 2 * PI, n, endpoint=False); o = pedras('gosma', np.c_[MAC[0] + np.cos(a) * .10 + r.normal(0, .008, n), np.full(n, -.004) + r.normal(0, .006, n), MAC[1] + np.sin(a) * .28 + r.normal(0, .01, n)], r.uniform(.028, .052, n), 3, 2, pal=['#E4E0D8', '#D6D3CC'], ach=(.7, 1.), irr=(.15, .05)); b, c = plano.ENTRA; tomba(o, lambda q: ((0, .07 - .07 * lisa((q - b - 20) / (c - b - 20.)), 0), (0, 0, 0)), q0, q1)
def N1():
    q0, q1 = Q_('N1'); d = patio_p('noite', NF, porta=True, torre=False); _luar(); _lanterna((.18, -.42, 0), 40); luz((2.4, -2.9, 2.4), 60, '#9CB4FF', .8); luz((2.25, -1.0, 1.6), 12, '#FFD9A0', .3); v, g = macaneta(d, (MAC[0], -ESPM - .0, MAC[1]), 1.5); tomba(d, lambda q: ((0, ESPM, 0), (plano.queda_N(q), 0, 0)), q0, q1); tomba(g, lambda q: ((0, -.02, .055), (0, plano.giro_N(q), 0)), q0, q1); luz_v((DXM, 2.6, 2.6), lambda q: 170 * lisa((q - 1362) / 26.), '#BFD4FF', .5); luz_v((DXM, -.4, 1.6), lambda q: 26 * lisa((q - 1372) / 20.), '#CFE0FF', .5)
def _graos(q0, q1, acucar):
    dentro_c(q0, q1); r = rg(7); m = grao_m(); P = plano.GRAOS
    for i, (x, y, z, R) in enumerate(P):
        o = grao((0, 0, 0), R, i, m); f = lambda q, i=i: plano.grao_q(i, q, acucar); tomba(o, lambda q, f=f: (f(q)[0], (f(q)[1], f(q)[1] * .6, f(q)[1] * .3)), q0, q1); [o.keyframe_insert('scale', frame=q) for q in range(q0 - 2, q1 + 3) if not setattr(o, 'scale', (f(q)[2],) * 3)]; reta(o)
        if acucar:
            c = cubos(int(60 * (R / .5) ** 2) + 14, R * 1.06, i, .075); h = plano.EMB - 8 + (i * 5) % 14; k = lambda q, h=h: quica(q - h, .3, .40, .18) if q >= h else 0.
            tomba(c, lambda q, f=f, i=i: (f(q)[0], (.2 * math.sin(q * .04 + i), .2 * math.cos(q * .05 + i), 0)), q0, q1); [c.keyframe_insert('scale', frame=q) for q in range(q0 - 2, q1 + 3) if not setattr(c, 'scale', (max(.001, .82 + .18 * k(q) if q >= h else .001),) * 3)]; reta(c); mostra(c, lambda q, h=h: q >= h)
        else:
            # stone needles that lock the grains together
            V = []; F = []; g = rg(i + 40); D_ = g.normal(0, 1, (46, 3)); D_ /= np.linalg.norm(D_, axis=1)[:, None]
            for j, d in enumerate(D_): u = np.cross(d, [.3, .5, .8]); u /= np.linalg.norm(u); w = np.cross(d, u); L_ = g.uniform(.22, .46); b = .045; V += [tuple(d * R * .92 + b * u), tuple(d * R * .92 - b * .5 * u + b * .87 * w), tuple(d * R * .92 - b * .5 * u - b * .87 * w), tuple(d * (R + L_))]; k = 4 * j; F += [(k, k + 1, k + 3), (k + 1, k + 2, k + 3), (k + 2, k, k + 3)]
            n = malha('agul', V, np.array(F), mat('ps_agul', '#C8D0E0', rug=.5, esp=.5)); h = plano.PEDRA_O - 6 + (i * 3) % 8; tomba(n, lambda q, f=f: (f(q)[0], (0, 0, 0)), q0, q1); [n.keyframe_insert('scale', frame=q) for q in range(q0 - 2, q1 + 3) if not setattr(n, 'scale', (max(.001, lisa((q - h) / 7.)),) * 3)]; reta(n); mostra(n, lambda q, h=h: q >= h)
def O1(): _graos(*Q_('O1'), False)
def O2(): _graos(*Q_('O2'), True)
def P1():
    q0, q1 = Q_('P1'); w = mundo('ceu4_dia', amb='#A8B8F0', forca=.74, rot=20, chao='#C8B09A'); sol(plano.SOLF, 4.0, '#FFE2B8'); chao_p(); fora_p(sem_arv=(0, 1, 2, 3, 4, 5, 6, 7)); muro_p(n=NF, buraco=True, arame=True); predio_p(-13.); torre_vig((-5.4, -3.5, 0), .1, .82)
    v = vazio('cai', (0, ESPM, 0)); v.rotation_euler = (-PI / 2, 0, 0); _, D_ = fiadas(XE, XC, NF, None, True); _blocos('solta', D_, v, -ESPM, 0., 3); caixa('msd', (DX1 - DX0 - .01, ESPM - .04, DZT - .01), (DXM, -ESPM / 2, DZT / 2), MASSA(), pai=v, bis=0); macaneta(v, (MAC[0], -ESPM, MAC[1]), 1.5); r = rg(4); k = 16; [cil('peg', .055, .006, (DXM + .13 * (1 if i % 2 else -1) + .35 * math.sin(i * .28), 2.9 + i * .33, .045), mat('ps_peg', '#B08A60', rug=1.), n=18) for i in range(9)]; pedras('cacos', np.c_[r.uniform(DX0 - .5, DX1 + .5, k), r.uniform(.5, 2.8, k), np.zeros(k)], r.uniform(.03, .09, k), 4, 1, pal=['#A8B2C8', '#C8CEDA', '#D6D3CC'])
def Q1(): escrit(*Q_('Q1'), porta_mac=False, abajur=False)
def R1(): _obra_A('R1')
