# mundo.py : one place per scene
from macieira3d import *
import plano
def _tocos(neve=False): [toco((x, y, 0), 1. + .1 * (i % 2), i + 2, neve) for i, (x, y) in enumerate(plano.TOCOS)]
def _outono(c, **k): q0, q1 = Q_(c); _tocos(); laco3((FT[0], FT[1], 0), 1.10); return jardim_m('outono', q0=q0, q1=q1, **k)
def _noite(c, **k): q0, q1 = Q_(c); _tocos(True); laco3((FT[0], FT[1], 0), 1.10) if 'fav_k' not in k else None; return jardim_m('noite', arvores=FILA[:9], q0=q0, q1=q1, **k)
def A1(): _outono('A1', heroi=plano.pint_A); lata_t((-.42, -.72, 0), 1.25, rot=.3)
def B1(): _outono('B1', arvores=FILA[:8], heroi=None)
def C1(): q0, q1 = Q_('C1'); _outono('C1', arvores=FILA[:8], heroi=None); v = mala_m((0, 0, 0), 1.); tomba(v, lambda q: (plano.mala_C(q), (0, 0, -.12)), q0, q1)
def D1():
    q0, q1 = Q_('D1'); _outono('D1', casa=False, fav=False, arvores=None, heroi=plano.pint_D); L_ = [(-1.95, 2.9), (-3.2, 1.7), (-2.9, 4.9), (-4.5, 3.6), (-2.2, 6.6), (-4.1, 7.4), (-6.2, 5.4), (-3.2, 9.6)]; [macieira(p, (3, 8, 14)[i % 3], 1. + .05 * (i % 2), pint=lambda q, i=i: plano.alt_D(i, q), nome='mc_d%d' % i, rot=.7 * i, dens=.7, tam=.17) for i, p in enumerate(L_)]; pomar(FILA[9:], (5, 9, 2)); lata_t((-.62, -.86, 0), 1.25, rot=.3)
def E1(): q0, q1 = Q_('E1'); _outono('E1', arvores=FILA[:8], heroi=None); lata_t((2.95, 4.35, 0), 1.25, rot=.3)
def F1():
    q0, q1 = Q_('F1'); f = plano.dia_F; _tocos(True); laco3((FT[0], FT[1], 0), 1.10); jardim_m('inverno', arvores=FILA[:10], heroi=None, q0=q0, q1=q1); ceu_misto(f); S_ = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type == 'SUN'][0]; PC3.EXTRA.append(lambda q: (setattr(S_.data, 'energy', .7 + 2.8 * f(q)), setattr(S_.data, 'color', tuple(np.array(lin('#9AAEFF')) * (1 - f(q)) + np.array(lin('#FFEFD2')) * f(q)))))
    for nome, cor, e, a0, a1, R_ in (('sol', '#FFCE2E', 1.25, 541, 634, 9.5), ('lua', '#F4F0D0', 1.15, 618, 700, 6.)): o = cil(nome, R_, .1, (0, 0, 0), mat('mc_' + nome + 'd', cor, emi=e), (PI / 2, 0, 0), 48); o['semz'] = 1; v = vazio('ast'); o.parent = v; tomba(v, lambda q, a0=a0, a1=a1, nome=nome: ((lambda t: (-34 + 74 * t if nome == 'sol' else -30 + 60 * t, 170, 24 + 48 * math.sin(math.pi * min(max(t, 0), 1))))(((q - a0) / (a1 - a0)) if nome == 'lua' or q >= 590 else (q - a0) / 45. * .9) if True else 0, (0, 0, 0)), q0, q1); mostra(o, (lambda q: q < 634 and not 582 < q < 592) if nome == 'sol' else (lambda q: q >= 626))
    luz_v((HC[0] + JX, HC[1] - .9, 1.6), lambda q: 34 * (1 - f(q)), '#FFB45E')
def _tremeG(q): return plano.pulsa(q, [plano.BANG_G], .10, .9) + .5 * plano.pulsa(q, [plano.CAI_G], .2, 1.)
def G1(): q0, q1 = Q_('G1'); quarto_m(q0, q1, _tremeG, lambda q: plano.brilha(q, [plano.BANG_G])); v = cama_m((-.30, 1.55, 0), PI / 2); w = colcha((0, 0, 0), pai=v); o = almof('corpo', (.66, 1.05, .46), (0, -.15, .74), mat('mc_q3', '#F4F0E6', rug=.95), .2, pai=v); mostra(o, lambda q: q < plano.BANG_G + 3); o2 = colcha((0, 0, .16), -.66, .36, v, False); tomba(o, lambda q: ((0, -.15, .74 - .5 * lisa((q - plano.BANG_G) / 5.) + .012 * math.sin(q * .09)), (0, 0, 0)), q0, q1); tomba(o2, lambda q: ((0, 0, .20 - .32 * lisa((q - plano.BANG_G) / 5.) + .012 * math.sin(q * .09)), (0, 0, 0)), q0, q1); mostra_v(o2, lambda q: q < plano.BANG_G + 5)
def H1(): q0, q1 = Q_('H1'); fazenda_v('noite', nossas=False, cerca_=False, q0=q0, q1=q1); luz((-1.2, -1.6, 2.3), 42, '#AEBCFF', .8)
def I1(): q0, q1 = Q_('I1'); quarto_m(q0, q1, lambda q: .55 * plano.pulsa(q, plano.BANG_I, .22, 1.2), lambda q: .7 * plano.brilha(q, plano.BANG_I, 1.6)); v = cama_m((-1.3, 1.55, 0), PI / 2); colcha((0, 0, 0), pai=v)
def J1(): _noite('J1', casa_k=dict(porta_aberta=True), heroi=None); luz((1.3, 4.3, 2.2), 20, '#FFCB8A', .5)
def J2(): _noite('J2', heroi=None); luz((3.2, 3.6, 2.3), 34, '#AEBCFF', .7)
def _racha_k(f): return dict(fav_k=dict(racha=f))
def K1(): w = laco3((FT[0], FT[1], 0), 1.10); mostra_v(w, lambda q: q < plano.BANG_K); _noite('K1', heroi=None, **_racha_k(plano.racha_K)); luz((3.5, 3.1, 2.1), 30, '#B8C4FF', .7); luz_v((4.3, 4.6, 1.4), lambda q: 160 * plano.brilha(q, [plano.BANG_K], 2.5), '#FFE6B0', .3)
def L1(): _noite('L1', heroi=None, **_racha_k(lambda q: .25)); luz((3.3, 2.5, 2.0), 26, '#B8C4FF', .7)
def _lanterna_M(q): x, y = plano.corre_M(q)[:2]; return (x + .42, y - .25, 1.25)
def M1(): _noite('M1', heroi=None, **_racha_k(lambda q: .25)); luz((3.0, 3.0, 2.1), 22, '#AEBCFF', .7); luz_v(_lanterna_M, lambda q: 62, '#FFB24E', .25)
def N1(): q0, q1 = Q_('N1'); fazenda_v('inverno', .15)
def O1():
    q0, q1 = Q_('O1'); f = plano.dia_O; fazenda_v('inverno', None, nossas=False, cerca_=False); ceu_misto(f); S_ = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type == 'SUN'][0]; PC3.EXTRA.append(lambda q: (setattr(S_.data, 'energy', .6 + 3.0 * f(q)), setattr(S_.data, 'color', tuple(np.array(lin('#8AA0FF')) * (1 - f(q)) + np.array(lin('#FFE2B0')) * f(q)))))
    [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.parent and o.parent.parent and o.parent.parent.name.startswith('mac') and abs(o.parent.parent.location.x - VIZ[0][0]) < .01 and abs(o.parent.parent.location.y - VIZ[0][1]) < .01]
    macieira((-1.25, 1.7, 0), 33, 2.1, neve=True, folhas=False, racha=plano.racha_O, q0=q0, q1=q1, quente=plano.quente_O, gelo=plano.gelo_O, nome='mc_o1'); luz_v((-1.5, -.6, 1.8), lambda q: 26 * (1 - f(q)), '#E8F0FF', .5)
def O2(): q0, q1 = Q_('O2'); fazenda_v('inverno', .15, cerca_=False, nossas=False)
def P1(): q0, q1 = Q_('P1'); _tocos(True); jardim_m('inverno', casa=False, fav=False, heroi=None, arvores=FILA[:12]); macieira((-.95, .25, 0), 33, 2.1, neve=True, folhas=False, pint=1.10)
def Q1(): q0, q1 = Q_('Q1'); _tocos(True); jardim_m('inverno', arvores=FILA[:10], fav_k=dict(racha=.25)); lata_t((.92, -.55, 0), 1.25, rot=.3); macieira((1.95, 1.75, 0), 8, 1., pint=PINT, neve=True, folhas=False)
def R1(): _outono('R1', heroi=plano.pint_A); v = lata_t((-.42, -.72, 0), 1.25, rot=.3); mostra_v(v, lambda q: q >= 1894)
