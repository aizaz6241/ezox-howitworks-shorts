# cena2d.py : the wall that ate chickens, one function per scene
from cidade2d import *
from plano import NQ, DONO_A, CORTES
import plano as PL
UH = .72                                   # size of a hen in metres
F0, F1_ = lambda c: PL.CLIPES[c]['q'][0], lambda c: PL.CLIPES[c]['q'][1]
def hen(P, i=0, U=UH, z=None, **k): return ('hen', P, i, U, k)
def pinta2(Q, q, A, G=()):
    """people and animals together, far ones first. G = [(world point, function(q) that draws)]"""
    L = []
    for a in A: i = int(np.clip(q - a.q0, 0, a.n - 1)); W_ = a.W[i] + (np.array(a.base(q), float) if a.base else 0); L.append((-proj(q, W_)[1], len(L), lambda a=a: a.desenha(Q, q)))
    for P, fn in G: L.append((-proj(q, P)[1], len(L), fn))
    for _, _, fn in sorted(L, key=lambda x: x[:2]): fn()
def anda_h(q, K):
    """hen path: K = [(frame, (x, y))] -> point, side, walking 0..1"""
    K = [(a, np.array((*p, 0.)[:3], float)) for a, p in K]
    if q <= K[0][0]: return tuple(K[0][1]), 1, 0.
    for (a, p), (b, r) in zip(K[:-1], K[1:]):
        if q <= b: t = (q - a) / float(b - a); d = r - p; an = 1. if np.hypot(*d[:2]) > .05 else 0.; C, R, _ = cam(q); return tuple(p + d * t), (1 if d @ R[:, 0] >= 0 else -1), an
    d = K[-1][1] - K[-2][1]; C, R, _ = cam(q); return tuple(K[-1][1]), (1 if d @ R[:, 0] >= 0 else -1), 0.
def bica_q(q, f=0, p=26): u = (q + f * 11) % p; return max(0, math.sin(math.pi * min(1, u / 11.))) ** .7 if u < 11 else 0.
def bando(Q, q, L):
    """hens that stand, peck and look around: L = [(x, y, z, colour index, side)]"""
    return [((x, y, z), lambda x=x, y=y, z=z, i=i, s=s, j=j: galinha(Q, q, (x, y, z), UH, 'lado', s, CORES[i], bica=bica_q(q, j * 1.7 + i, 34 + j % 3 * 7) if z < .05 else 0., cab=6 * math.sin(q * .09 + j), seed=i, frente=.05, g=(.5 * math.sin(q * .05 + j), 0))) for j, (x, y, z, i, s) in enumerate(L)]
# ---------------------------------------------------------------- A1, L2: a hen goes into the wall
def _dono_A(q0, qf, K=None, caras=None, olhar=None): return Ator('dono', [(q0, DONO_A)], {q0: dict(E=(-.62, -.34), D=(.60, .10), r=-34, inc=1, ag=.06), **(K or {})}, caras or [(q0, 'susto')], q0, qf, U=.62, sem=2, frente=pa_c2('D', -20), sombra=.3, treme=.10, olhar=olhar or [(q0, (0, 2.6, .4))])
@uma
def _A1(): return [_dono_A(0, 90, {38: dict(E=(-.40, .30), r=-30, inc=0), 50: dict(E=(-.66, -.52), D=(.66, -.30), inc=5, ag=-.04, pula=.10, ramp=3), 57: dict(pula=0, ag=.16), 68: dict(E=(-.34, -.10), D=(.52, .30), inc=4, ag=.05)}, [(0, 'susto'), (50, 'grita'), (66, 'medo')])]
def _entra(Q, q, q1, cor=BRA):
    """the hen's bottom stuck in the hole; it is swallowed at frame q1"""
    t = max(0, q - q1); y = 2.52 + (.05 * math.sin(q * .55) if t == 0 else min(1.6, .22 * t)); k = 1 - min(.30, t * .035); return ((0, min(y, 2.9), 0), lambda: galinha(Q, q, (0. + .012 * math.sin(q * 1.1), y, .02 + .03 * abs(math.sin(q * .55))), UH * 1.12 * k, 'costas', cor=cor, t=(q % 1752) / 30., chuta=1. if t == 0 else 1.6, mexe=1.3, sombra=.3 if t == 0 else 0, alfa=max(0, 1 - max(0, t - 5) / 4.)))
def A1(Q, q):
    G = [_entra(Q, q, 44)]
    P, s, an = anda_h(q, [(50, (-.80, 1.95)), (92, (-.06, 2.30))]); G.append((P, lambda: galinha(Q, q, P, UH, 'lado', s, CAR, anda=an, seed=1))) if q > 50 else None
    pinta2(Q, q, _A1(), G); penas(Q, q, (0, 2.3, .45), 47, 10, '#FFFFFF', .10, 2, esp=.95); poeira_t(Q, q, (0, 2.4, .1), .35, 48, 7, alfa=.7)
@uma
def _L2(): return [_dono_A(1709, NQ + 9, {1709: dict(E=(-.44, .7), D=(.62, -.10), r=30, inc=0, ag=0), 1733: dict(E=(-.62, -.34), D=(.60, .10), r=-34, inc=1, ag=.06, ramp=6)}, [(1709, 'sorri'), (1732, 'duvida'), (1739, 'susto')], [(1709, (1.9, 2.5, 1.4)), (1731, (0, 2.6, .4))])]
def L2(Q, q):
    if q < 1733: P, s, an = anda_h(q, [(1700, (-1.35, 1.9)), (1722, (-.42, 2.40)), (1733, (-.10, 2.46))]); G = [(P, lambda: galinha(Q, q, P, UH, 'lado', s, BRA, anda=an))]
    else: G = [_entra(Q, q, 99999)]
    pinta2(Q, q, _L2(), G)
# ---------------------------------------------------------------- B1: twelve hens
H12 = [(-1.30, 1.10, 0, 0, 1), (-.78, 1.72, 0, 1, 1), (-.42, .98, 0, 2, -1), (.10, 1.50, 0, 3, 1), (.42, .80, 0, 4, -1), (-1.42, 2.15, 0, 5, 1), (1.10, 1.02, 0, 6, -1), (-.12, 2.25, 0, 7, -1), (.72, 1.45, 0, 8, 1), (-.98, .48, 0, 9, 1), (.62, 2.20, 0, 10, -1), (.02, .42, 0, 11, 1)]
_H12v = [(-1.02, .95, 0, 0, 1), (-.62, 1.85, 0, 1, 1), (-.28, .75, 0, 2, -1), (.16, 1.55, 0, 3, 1), (.48, .55, 0, 4, -1), (-1.30, 2.0, 0, 5, 1), (.98, .85, 0, 6, -1), (-.05, 2.28, 0, 7, -1), (.62, 1.35, 0, 8, 1), (-.72, .15, 0, 9, 1), (.98, 1.95, 0, 10, -1), (.16, -.05, 0, 11, 1)]
@uma
def _B1(): return [Ator('dono', [(71, (1.45, 1.95))], {71: dict(E=(-.44, .5), D=(.50, -.45), r=140), 84: dict(D=(.62, -.20)), 96: dict(D=(.50, -.50)), 106: dict(D=(.60, -.15)), 118: dict(r=-14, D=(.60, .05), E=(-.44, .7)), 146: dict(E=(-.72, -.10), D=(.70, .10), cab=6), 164: dict(E=(-.62, -.36), cab=-4)}, [(71, 'foco'), (118, 'feliz')], 71, 185, U=.62, sem=2, frente=pa_c2('D', -60), sombra=.3)]
def B1(Q, q):
    pinta2(Q, q, _B1(), bando(Q, q, H12))
    for j, (x, y, z, i, s) in enumerate(sorted(H12, key=lambda p: p[0])): numero(Q, q, (x, y - .1, UH * 1.28), 150 + j * 1.6, j + 1, 62, q1=171)
    titulo(Q, q, 164, 176, '12 HENS', xy=(540, 330), t=170)
# ---------------------------------------------------------------- B2, C1: the yard
LIN = [(-1.18 + .47 * j, 4.55, .86) for j in range(6)] + [(-.95 + .46 * j, 3.55, 0.) for j in range(6)]
def fila(Q, q, n, tira=()):
    L = [(x, y, z, j, 1 if j % 3 else -1) for j, (x, y, z) in enumerate(LIN) if j not in tira]; return [((x, y, z), lambda x=x, y=y, z=z, j=j, s=s: galinha(Q, q, (x, y, z), UH, 'lado', s, CORES[j], cab=6 * math.sin(q * .09 + j), seed=j, acoc=1. if (z > 0 and j % 2) else 0., g=(.5 * math.sin(q * .05 + j), 0), frente=.06)) for x, y, z, j, s in L]
@uma
def _B2(): return [Ator('dono', [(167, (-1.28, 2.1))], {167: dict(D=(.78, -.18), E=(-.44, .8), r=120), 185: dict(D=(.80, -.10)), 190: dict(D=(.80, -.24)), 195: dict(D=(.80, -.10)), 200: dict(D=(.80, -.24)), 207: dict(E=(-.30, -.36), D=(.44, .6), r=30, cab=-7)}, [(167, 'sorri'), (185, 'foco'), (206, 'confuso')], 167, 227, U=.62, sem=2, sombra=.4, olhar=[(167, (.3, 4, .8)), (208, None)])]
def B2(Q, q):
    pinta2(Q, q, _B2(), fila(Q, q, 11, (3,)))
    for n_, j in enumerate([k for k in range(12) if k != 3]): x, y, z = LIN[j]; numero(Q, q, (x, y - .1, z + UH * (1.22 if not (z > 0 and j % 2) else 1.02)), 182 + n_ * 2, n_ + 1, 58)
    circulo(Q, q, (LIN[3][0], LIN[3][1], LIN[3][2] + .30), .27, 206, 227); numero(Q, q, (LIN[3][0], LIN[3][1], LIN[3][2] + .30), 208, '?', 110, '#FF5A3A'); titulo(Q, q, 206, 219, 'MON: 11', xy=(540, 330), t=170)
@uma
def _C1(): return [Ator('dono', [(209, (1.02, 2.1))], {209: dict(D=(.40, .6), E=(-.74, -.14), r=-120), 246: dict(E=(-.56, -.56), D=(.58, -.56), r=-20, ag=.10), 262: dict(E=(-.72, -.10), D=(.44, .6), r=-130, ag=0), 278: dict(E=(-.16, .26), D=(.44, .5), r=-10, fr=6, ag=.12), 290: dict(E=(-.12, .24), cab=5)}, [(209, 'foco'), (244, 'grita'), (262, 'bravo'), (278, 'foco')], 209, 307, U=.62, sem=2, sombra=.4, frente=lambda c, s, q: _lupa(c, s, q) if q >= 274 else None, olhar=[(209, (.0, 4, .8)), (246, None), (262, (.3, 5, 1.1)), (278, (.5, 1.2, 0))])]
def _lupa(c, s, q):
    x, y = mao_de(s, 'E'); c.save(); c.translate(x, y); c.rotate(28); c.drawLine(0, -.05, 0, .30, S(.13)); c.drawLine(0, -.05, 0, .30, S(.075, '#8A4A2A')); g = el(0, -.30, .25, .25); c.drawPath(g, F('#F4FBFF')); c.rotate(-28); (lambda a: (c.drawPath(el(.15 + .05 * a, -.27, .085, .10), F(TR)), c.drawPath(el(.12 + .05 * a, -.31, .03, .035), F('#FFFFFF'))))(math.sin(q * .5)); c.rotate(28); c.drawPath(g, S(.10)); c.drawPath(g, S(.055, '#E2AC44')); c.drawPath(cur([(-.13, -.36), (-.08, -.43), (.0, -.46)]), S(.035, '#FFFFFF', .9)); c.restore()
def C1(Q, q):
    G = fila(Q, q, 8, (1, 2, 3, 8)); up = quica(q - 252, .9, .40, .16) * (1 - lisa((q - 280) / 8.)) if q >= 252 else 0.
    G.append(((-.24, 5.05, .9), lambda: sprite(Q, q, (LIN[2][0], 4.95, .80 - .75 * (1 - up)), .78, lambda c: raposa(c, q / 30., nega=1. if 260 < q < 280 else 0., g=(-.4, .3)), (-.8, .8, -1.1, .3), sombra=0, frente=-.02)))
    pinta2(Q, q, _C1(), G); titulo(Q, q, 243, 262, 'TUE: 8', xy=(540, 330), t=190, cor='#FF6A4A')
    icone_x(Q, q, (300, 420), 150, 276, 300, lambda c: pena(c, .02, .02, .62, -40, '#FFFFFF'), 8)
from mov import lisa, quica
# ---------------------------------------------------------------- D1, D3: the neighbour and the wife
MZ = 4.42
@uma
def _D1():
    a = Ator('vizin', [(289, (.52, MZ))], {289: dict(E=(-.50, .30), D=(.50, .30), r=-20, fr=8), 318: dict(D=(-.10, .02, -.0), E=(-.50, .30), fr=16), 337: dict(E=(-.66, -.46), D=(.66, -.46), fr=0, ag=.05, ramp=4), 346: dict(E=(-.74, -.30), D=(.74, -.30))}, [(289, 'esperto'), (318, 'medo'), (337, dict(o='anel', b='grito', s=(-.05, -10), pu=.024, bk=1.2))], 289, 368, U=.64, sem=5, sombra=0, fala=(337, 359))
    b = Ator('dono', [(289, (-.62, 3.05))], {289: dict(E=(-.44, .7), D=(.44, .7), r=140), 322: dict(cab=-6, D=(.36, -.30)), 342: dict(D=(.62, -.36), E=(-.60, -.30), cab=0, r=118, inc=-6, ramp=4)}, [(289, 'triste'), (320, 'duvida'), (342, 'susto')], 289, 368, U=.62, sem=2, sombra=.4, olhar=[(289, (.5, MZ, 1.4))]); return [a, b]
def D1(Q, q): pinta(Q, q, _D1()); balao(Q, q, (300, 400), 205, 337, 366, lambda c: (c.save(), c.scale(.82, .82), fant_ic(c, q), c.restore()), (.40, MZ, 1.75))
@uma
def _D3():
    v = Ator('vizin', [(350, (.62, MZ))], {350: dict(E=(-.44, .5), D=(.24, .02), r=24, fr=4), 366: dict(D=(.40, .22)), 376: dict(D=(.22, .02)), 388: dict(D=(.40, .22)), 396: dict(D=(.22, .04)), 404: dict(D=(.52, .30), r=0, ramp=3), 412: dict(D=(.74, .74), E=(-.62, -.40), inc=-5)}, [(350, dict(o='feliz', b='dentes', s=(-.03, -4))), (404, 'susto'), (414, dict(o='anel', b='dentes', s=(-.06, -14), pu=.024))], 350, 430, U=.64, sem=5, sombra=0, frente=junto(coxa('D'), lambda c, s, q: suor(c, s, q, 406, 430)), olhar=[(350, None), (404, (-.5, 2.3, 1.4))])
    e = Ator('esposa', [(350, (-.52, 2.35))], {350: dict(E=(.16, .36, -.36), D=(.16, .30, -.42), r=10), 372: dict(cab=-5), 392: dict(D=(.70, -.12), E=(-.40, .60), r=34, cab=4, ramp=5), 404: dict(D=(.74, -.02)), 412: dict(D=(.72, -.14))}, [(350, dict(o='lido', b='linha', s=(.01, 6))), (380, 'esperto'), (394, dict(o='lido', b='falo', s=(.0, 10, -.05, -4))), (419, 'esperto')], 350, 430, U=.62, sem=3, sombra=.4, fala=(396, 419), olhar=[(350, None), (400, (.6, MZ, 1.5)), (412, None)]); return [v, e]
def D3(Q, q): pinta(Q, q, _D3()); exclama(Q, q, (.62, MZ, 2.18), 405, dur=24)
# ---------------------------------------------------------------- E1..E4: the night watch
LAMP = lambda q: .06 * math.sin(q * .3)
@uma
def _E1(): return [senta('dono', .86, 1.25, {412: dict(E=(-.40, .55), D=(.02, .30), r=-22, cab=4), 432: dict(cab=14, inc=3), 446: dict(cab=2, inc=0, ramp=3), 460: dict(cab=15, inc=4)}, [(412, 'cansado'), (430, 'dorme' if False else dict(o='fecho', b='o', s=(0, -10))), (446, dict(o='anel', b='linha', s=(-.05, -6), pu=.026)), (456, 'cansado'), (464, dict(o='fecho', b='o', s=(0, -10)))], 412, 477, U=.62, sem=2, frente=candeia('D', LAMP))]
def E1(Q, q):
    pinta2(Q, q, _E1(), [((-.55, 1.15, .1), lambda: galinha(Q, q, (-.55, 1.15, .10), UH, 'lado', 1, BRA, acoc=1., olho_='dorme'))]); zzz(Q, q, (.95, 1.2, 1.75), 424, 446); zzz(Q, q, (-.35, 1.1, .75), 416, 470, 18, tam=.12); titulo(Q, q, 440, 462, '3:00 AM', xy=(540, 330), t=165)
@uma
def _E2(): return [senta('dono', .98, 2.05, {459: dict(E=(-.40, .55), D=(.02, .30), r=-22, cab=14, inc=4), 516: dict(cab=4, inc=0)}, [(459, dict(o='fecho', b='o', s=(0, -10))), (516, 'cansado'), (524, 'duvida')], 459, 536, U=.62, sem=2, frente=candeia('D', LAMP))]
def E2(Q, q):
    a = 1 - lisa((q - 505) / 9.); olho_ = 'dorme' if q < 488 else 'meio' if q < 503 else 'anel'; asa = max(0, 1 - abs(q - 518) / 8.)
    pinta2(Q, q, _E2(), [((-.18, 1.35, .08), lambda: galinha(Q, q, (-.18, 1.35, .08 + .06 * (1 - a) * math.exp(-max(0, q - 512) / 6.)), UH, 'lado', -1 if q < 524 else 1, BRA, acoc=a, olho_=olho_, asa=asa, seed=0))]); zzz(Q, q, (-.35, 1.3, .72), 455, 484, 16, tam=.10); brilho_m(Q, q, (-.36, 1.2, .66), 503, 514, .2)
def E3(Q, q):
    k = lisa((q - 527) / 10.); fecha = q >= 541; galinha(Q, q, (-.20, 1.30, .02), UH, 'frente', cor=BRA, olho_='meio' if fecha or q in (531, 532) else 'anel', pu=.034, sobr_=(.02, 14) if fecha else (-.03, -4), cab=-7 * lisa((q - 541) / 6.), g=(0, 0))
@uma
def _E4(): return [Ator('dono', [(548, (1.02, 1.62))], {548: dict(E=(-.44, .6), D=(.46, .16), r=-58, inc=0), 572: dict(cab=-5), 586: dict(E=(-.60, .0), r=-70), 598: dict(E=(-.64, -.44), r=-40, inc=5, ag=.08, ramp=4)}, [(548, 'confuso'), (584, 'duvida'), (597, 'susto')], 548, 619, U=.62, sem=2, frente=candeia('D', LAMP), sombra=.3, olhar=[(548, lambda q: (*anda_h(q, PASSEIO)[0][:2], .5))])]
PASSEIO = [(548, (-1.05, 1.05)), (586, (-.14, 2.25)), (592, (-.02, 2.45))]
def E4(Q, q):
    if q < 592: P, s, an = anda_h(q, PASSEIO); G = [(P, lambda: galinha(Q, q, P, UH, 'lado', s, BRA, anda=an))]
    else: G = [_entra(Q, q, 597)]
    pinta2(Q, q, _E4(), G); penas(Q, q, (0, 2.45, .45), 601, 6, '#FFFFFF', .085, 3)
# ---------------------------------------------------------------- F1..F3: the crack breathes
def F1(Q, q):
    y = 2.56; k = lisa((q - 634) / 8.)
    if k > 0:   # dashed outline of a hen: it fits exactly
        def f(c):
            c.saveLayer(None, skia.Paint(Alphaf=.72 * k * (.85 + .15 * math.sin(q * .35)))); gal_frente(c, 0, ('#FFF2B0', '#FFD23E', '#E8A020')); c.restore()
        sprite(Q, q, (0, 2.62, .02), .86, f, (-.6, .6, -1.2, .1), sombra=0, vol=False, frente=.1)
    medida(Q, q, (-.33, y, .86), (.33, y, .86), 638, 676, '', t=10); titulo(Q, q, 648, 677, '1 CHICKEN', xy=(540, 380), t=165)
DOBRA = lambda q: 1.05 * lisa((q - 688) / 9.) * (1 + .12 * math.sin(q * 1.3))
@uma
def _F2(): return [Ator('dono', [(668, (-.18, 1.55))], {668: dict(E=(-.44, .6), D=(.70, .02), r=16, fr=4), 690: dict(cab=5, inc=-3), 704: dict(cab=-4)}, [(668, 'neutro'), (689, dict(o='anel', b='linha', s=(-.05, -8), pu=.030)), (704, 'susto')], 668, 721, U=.62, sem=2, frente=candeia('D', DOBRA, 1.15, halo=.45), sombra=0, olhar=[(668, (.35, 1.2, 1.15))])]
def F2(Q, q): sopro(Q, q, (-.75, 1.9, 1.05), 684, 721, (1, -.25, .04), 1.6, .32, 9, vel=.06); pinta(Q, q, _F2())
RESP = lambda q: PL.respira_F3(q)
@uma
def _F3(): return [Ator('dono', [(703, DONO_A)], {703: dict(E=(-.44, .5), D=(.50, .06), r=-30), 722: dict(E=(-.60, -.05), cab=-5), 743: dict(E=(-.58, -.50), D=(.60, -.04), inc=8, r=-20, ramp=4), 756: dict(inc=11, ag=.08)}, [(703, 'confuso'), (724, 'duvida'), (742, 'medo')], 703, 770, U=.62, sem=2, frente=candeia('D', lambda q: .25 + .95 * RESP(q)), sombra=.3, treme=.15, olhar=[(703, (0, 2.6, 1.0))])]
def F3(Q, q):
    [sopro(Q, q, P, 712, 770, d, 1.5, e, n_, vel=.045, seed=i, larg=17, alfa=.95) for i, (P, d, e, n_) in enumerate((((-.05, 2.35, .42), (-.75, -.45, .12), .20, 7), ((.10, 2.35, .42), (.85, -.45, .10), .20, 7), ((-.48, 2.35, 1.47), (-.8, -.3, .25), .08, 3)))]; pinta(Q, q, _F3()); grito_t(Q, q, (.05, 2.4, 2.02), 742, 761, 'HOOOO...', 150, '#BFE4FF')
# ---------------------------------------------------------------- G1..G5: hammer, room, tunnel, stairs
ANG_M = lambda q: float(np.interp(q, [752, 768, 780, 789, 794, 811], [-60, -40, -28, -196, -205, -200]))
@uma
def _G1(): return [Ator('dono', [(752, (1.02, 1.72)), (811, (.96, 1.72))], {752: dict(E=(.30, .10), D=(.52, .10), r=-60), 768: dict(D=(.66, -.52), E=(.40, -.40), inc=9, ag=.04), 784: dict(D=(-.52, -.02), E=(-.40, .20), inc=-14, ag=.10, ramp=4), 797: dict(D=(-.40, .20), inc=-6)}, [(752, 'bravo'), (768, 'furia'), (786, 'grita'), (800, 'uau')], 752, 811, U=.62, sem=2, frente=marreta('D', ANG_M, .95), sombra=.3, extra=dict(zD=2, zE=2))]
def G1(Q, q):
    pinta(Q, q, _G1()); poeira_t(Q, q, (-.25, 2.3, .6), 1.0, 789, 18, alfa=.8); pedregulho(Q, q, (0, 2.4, .8), 789, 26, 1.); grito_t(Q, q, (-.05, 2.3, 2.15), 789, 804, 'CRASH!', 175, '#FF6A4A')
    if 789 <= q < 797: p, z, f = proj(q, (.05, 2.45, .9)); Q.estrela(float(p[0]), float(p[1]), 620 * (1 - (q - 789) / 8.), '#FFF2C0', 1., 15, 8, .05)
@uma
def _G2(): return [Ator('dono', [(790, (.05, -1.1)), (822, (.12, -.25)), (842, (.15, .35))], {793: dict(E=(-.44, .6), D=(.52, .0), r=180, fr=10), 814: dict(D=(.60, -.40), fr=2), 826: dict(cab=6)}, [(793, 'duvida'), (816, 'uau')], 793, 842, U=.62, sem=2, frente=candeia('D', LAMP), sombra=.3, olhar=[(793, None), (822, (-1.5, 3, 2.2))])]
def G2(Q, q):
    f_, a, z = raios(Q, q, (0, -1.6, .9), 2.6, alfa=.30, n=10); camada_z(Q, q, f_, z, .1, .30); pinta(Q, q, _G2()); poeira_t(Q, q, (0, -.2, .3), 1.5, 790, 14, alfa=.6); neve(Q, q, (-2, 2, -.5, 2.6, .2, 2.4), 50, 3, '#FFE8C0', .008, .003); titulo(Q, q, 818, 833, 'A ROOM?!', xy=(540, 330), t=165)
@uma
def _G3(): import mundo_y as MY; return [Ator('dono', lambda q: (.10, MY.y_G3(q), 0.), {824: dict(E=(-.44, .5), D=(.56, -.10), r=180, fr=4)}, [(824, 'uau')], 824, 880, U=.62, sem=2, frente=candeia('D', LAMP), sombra=.4)]
def G3(Q, q): pinta(Q, q, _G3()); neve(Q, q, (-.9, .9, 0, 7, .2, 1.9), 40, 3, '#FFE8C0', .008, .003); titulo(Q, q, 859, 871, 'A TUNNEL?!', xy=(540, 330), t=150)
@uma
def _G4(): import mundo_y as MY; return [Ator('dono', lambda q: (.34, MY.y_G4(q), MY.zc_G4(MY.y_G4(q))), {862: dict(E=(-.44, .5), D=(.56, -.10), r=180, fr=10), 888: dict(E=(-.64, -.10), fr=14)}, [(862, 'uau')], 862, 923, U=.62, sem=2, frente=candeia('D', LAMP), sombra=.3)]
def G4(Q, q): pinta(Q, q, _G4()); neve(Q, q, (-.9, .9, 0, 7, -2.5, 1.9), 40, 3, '#FFE8C0', .008, .003); titulo(Q, q, 898, 914, 'STAIRS?!', xy=(540, 330), t=165)
def _p5(q): import mundo_y as MY; x, z, d = MY.esc_xz(PL.desce_G5(q)); return (x, .72, z)
@uma
def _G5(): import mundo_y as MY; return [Ator('dono', _p5, {q: dict(r=70 * MY.esc_xz(PL.desce_G5(q))[2], **(dict(E=(-.5, .3), D=(.56, -.05), fr=6) if q == 905 else {})) for q in range(905, 981, 6)}, [(905, 'medo'), (945, 'cansado'), (962, dict(o='meio', b='aberta', s=(0, -14)))], 905, 980, U=.62, sem=2, frente=junto(candeia('D', LAMP), lambda c, s, q: suor(c, s, q, 935, 980)), sombra=.3)]
def G5(Q, q): pinta(Q, q, _G5()); titulo(Q, q, 928, 944, 'DOWN...', xy=(540, 330), t=165); titulo(Q, q, 957, 971, 'AND DOWN...', xy=(540, 330), t=150)
# ---------------------------------------------------------------- H1..H4: the city
def H1(Q, q):
    k = int(np.clip(round(float(np.interp(q, [974, 997], [1, NF]))), 1, NF)) if q >= 974 else 0
    gente(Q, q, luz_=None, so=None)
    if q >= 974: b = 1 + .10 * math.exp(-((q - 974) % 2)); al = min(1, (q - 973) / 3.); Q.pinta(lambda c: (c.save(), c.translate(540, 400), c.scale(b, b), letra(c, '-%d' % k, 0, 0, 300, '#FFD23E'), c.restore()), alfa=al); titulo(Q, q, 985, 1012, 'FLOORS', xy=(540, 590), t=120, cor='#FFFFFF')
CG = ('#D88A2E', '#C85A78', '#4A8AC0', '#78A850', '#8468C0', '#E8603E', '#4AB090', '#F2C23E')
def gente(Q, q, luz_=None, so=None):
    """hundreds of tiny people in the rooms of the cut-open city (far views). luz_(k, q) = 0..1"""
    r = random.Random(11); L = []
    for k in range(NF):
        for i, (x0, x1, tp) in enumerate(celas(k, so is None)):
            for j in range(3 + (k + i) % 3):
                x = r.uniform(x0 + .7, x1 - .7); y = r.uniform(.5, 1.3); a = r.choice(CG); b = r.random() * 6; v = r.uniform(.2, .5); w = (x + v * math.sin(q * .05 + b), y, zp(k)); al = luz_(k, q) if luz_ else 1.
                if al < .05 or (so and k not in so): continue
                p, z, f = proj(q, w)
                if z > .5 and -50 < p[0] < 1130 and -50 < p[1] < 1980: L.append((float(p[0]), float(p[1]), f / z, a, abs(math.sin(q * .22 + b)), al))
    def f_(c):
        for x, y, m, a, b, al in L:
            y -= .10 * b * m; w = max(1.6, .055 * m)
            c.drawPath(ret(x - .22 * m, y - 1.02 * m, x + .22 * m, y - .28 * m, .10 * m), F(a)); c.drawPath(ret(x - .22 * m, y - 1.02 * m, x + .22 * m, y - .28 * m, .10 * m), S(w)); [c.drawLine(x + s * .09 * m, y - .28 * m, x + s * .09 * m, y, S(w * 1.5)) for s in (-1, 1)]; c.drawPath(el(x, y - 1.26 * m, .27 * m, .27 * m), F('#FFFFFF')); c.drawPath(el(x, y - 1.26 * m, .27 * m, .27 * m), S(w))
            if m > 26: [c.drawPath(el(x + s * .09 * m, y - 1.26 * m, .035 * m, .05 * m), F(TR)) for s in (-1, 1)]
    Q.pinta(f_)
def _pes_(k): return zp(k)
@uma
def _H2():
    a, b = F0('H2'), F1_('H2'); z3, z4, z5, z6 = zp(3), zp(4), zp(5), zp(6); T = []
    T.append(Ator('ald1', [(a, (-.25, .85, z3))], {a: dict(E=(-.44, .7), D=(-.10, .16), r=-60), **{a + 6 + i * 8: dict(D=(-.22, .16) if i % 2 else (-.02, .10)) for i in range(6)}}, [(a, 'feliz')], a, b, U=.62, sem=3, frente=colher('D', lambda q: 150), sombra=.3))
    T.append(Ator('ald0', [(a, (1.25, .75, z3))], {a: dict(E=(-.36, -.02), D=(.36, -.02), r=-20)}, [(a, 'sorri')], a, b, U=.60, sem=6, frente=trouxa('D'), sombra=.3))
    T.append(Ator('ald3', [(a, (-1.62, .9, z4))], {a: dict(E=(-.44, .6), D=(.70, .10), r=40)}, [(a, 'sorri')], a, b, U=.60, sem=9, sombra=.3))
    T.append(Ator('ald4', [(a, (-1.0, .85, z5))], {a: dict(E=(.10, .40, -.34), D=(.10, .40, -.34), r=150)}, [(a, 'calmo')], a, b, U=.60, sem=12, sombra=.3)); T.append(Ator('ald2', [(a, (1.0, .8, z5))], {a: dict(E=(.10, .40, -.34), D=(.10, .40, -.34), r=-150)}, [(a, 'calmo')], a, b, U=.60, sem=15, sombra=.3)); T.append(Ator('ald1', [(a, (.0, .55, z5))], {a: dict(E=(.10, .40, -.34), D=(.10, .40, -.34), r=180, ag=.3)}, [(a, 'calmo')], a, b, U=.58, sem=18, sombra=.3))
    T.append(Ator('prof', [(a, (1.36, 1.15, z6))], {a: dict(E=(-.44, .7), D=(.62, -.40), r=-30), 1058: dict(D=(.70, -.24)), 1068: dict(D=(.62, -.50))}, [(a, 'fala')], a, b, U=.62, sem=21, sombra=.3))
    for i, (n_, x) in enumerate((('cri1', -1.35), ('cri2', -.62), ('cri1', .12))): T.append(Ator(n_, [(a, (x, 1.45, z6 + .12))], {a: dict(E=(-.36, .34), D=(.36, .34), r=20), 1052 + i * 5: dict(D=(.60, -.62) if i != 1 else (.36, .34))}, [(a, ('feliz', 'dorme' if False else 'cansado', 'feliz')[i])], a, b, U=.50, sem=24 + i, sombra=0))
    return T
def H2(Q, q):
    z4 = zp(4); G = [((.55, 1.0, z4), lambda: sprite(Q, q, (.62, 1.0, z4), .98, lambda c: (c.scale(-1, 1), vaca(c, q / 30., boca_=abs(math.sin(q * .3)))), (-1.4, 1.4, -1.7, .1), sombra=.3)), ((1.6, 1.9, z4), lambda: sprite(Q, q, (-.35, 1.75, z4), .90, lambda c: vaca(c, q / 30. + 1, olho_='dorme', cab=8), (-1.4, 1.4, -1.7, .1), sombra=.3))]
    P, s, an = anda_h(q, [(990, (-2.0, .5, zp(3))), (1030, (.4, .5, zp(3)))]); G.append((P, lambda: galinha(Q, q, P, .58, 'lado', s, CAR, anda=an))); G.append(((1.3, .5, zp(5)), lambda: galinha(Q, q, (1.55, .45, zp(5)), .58, 'lado', -1, BRA, olho_='dorme'))); G.append(((-.2, 1.0, zp(6)), lambda: galinha(Q, q, (-.25, 1.02, zp(6) + .57), .50, 'frente', cor=DOU)))
    pinta2(Q, q, _H2(), G); vapor(Q, q, (-1.0, 1.1, zp(3) + .8), .7, 3)
def H3(Q, q):
    xc = (POCO[0] + POCO[1]) / 2; sobe = [((xc + .28 * math.sin(j * 2.1 + q * .13), .35, -28 + ((q - 1060) * .42 + j * 1.9) % 30), j) for j in range(16)]
    gente(Q, q, so=range(0, 10)); C, R, f = cam(q); z0 = C[2]
    sopro(Q, q, (xc, .3, z0 - 4.5), 1060, 1130, (0, .0001, 1), 8., .22, 16, vel=.075, larg=13, seed=2)
    for (P, j) in sobe:
        p, z, f = proj(q, P)
        if z > .5: Q.pinta(lambda c: pena(c, float(p[0]), float(p[1]), f / z * .16, 60 * math.sin(q * .2 + j) - 60, ('#FFFFFF', '#F2BE4A', '#C46E2E')[j % 3]))
    seta(Q, q, (xc, .1, z0 + 1.0), 1076, 1112, 1.5, 0, '#8FD8FF', .25); titulo(Q, q, 1083, 1119, 'FRESH AIR', xy=(540, 330), t=150, cor='#BFE8FF')
def H4(Q, q):
    gente(Q, q); medida(Q, q, (-9.2, -.3, 0), (-9.2, -.3, -PISO * NF), 1140, 1182, '280 FT', t=120, lado=1); titulo(Q, q, 1187, 1223, '20,000 PEOPLE', xy=(540, 300), t=130)
def _apaga(Q, q, luz_):
    """shade over the rooms whose lamp is out"""
    L = []
    for k in range(NF):
        a = 1 - luz_(k, q)
        if a <= .02: continue
        for x0, x1, _ in celas(k):
            cx, w, z = (x0 + x1) / 2, (x1 - x0) / 2 - .32, zp(k); P = [(cx - w, z), (cx + w, z)] + [(cx + w * abs(math.cos(t)) ** .72 * (1 if math.cos(t) > 0 else -1), z + 2.22 * abs(math.sin(t)) ** .72) for t in np.linspace(.05, math.pi - .05, 14)]; R_ = [proj(q, (x, -.01, zz)) for x, zz in P]
            if min(r[1] for r in R_) > .4: L.append((pol([(float(p[0]), float(p[1])) for p, _, _ in R_]), a))
    Q.pinta(lambda c: [c.drawPath(g, F('#160B20', .70 * a)) for g, a in L])
def L1(Q, q): _apaga(Q, q, PL.luzes_L1); gente(Q, q, luz_=PL.luzes_L1)
# ---------------------------------------------------------------- I1..I3: the raiders come
@uma
def _I1():
    a, b = F0('I1'), F1_('I1'); T = []
    for i in range(15): x = (-1.75, -.85, .0, .85, 1.75)[i % 5] + .15 * ((i * 7) % 3 - 1); y = 6.2 + (i // 5) * 1.3; T.append(Ator(('rai', 'rai2', 'rai3')[i % 3], [(a - 10, (x * 1.25, y + 5.5)), (b + 6, (x, y - 2.4), 'lin')], {a: dict(E=(-.40, .26), D=(.50, .10), r=0)}, [(a, ('bravo', 'furia', 'grita')[i % 3])], a, b, U=.66, sem=i * 3, frente=junto(escudo(cor=(('#C8302E', '#F2C84A'), ('#3E6EB8', '#FFFFFF'))[i % 2]), lanca(ang=4 if i % 2 else -3)), sombra=.4))
    T.append(Ator('ald2', [(a, (-.98, 1.35))], {a: dict(E=(-.44, .7), D=(.44, .7), r=165), 1262: dict(r=30, E=(-.62, -.42), D=(.62, -.42), inc=-4, ramp=4), 1284: dict(r=70, E=(-.5, .2), D=(.6, -.2))}, [(a, 'susto'), (1262, 'grita')], a, b, U=.62, sem=4, sombra=.4))
    T.append(Ator('ald1', [(a, (1.02, 1.7))], {a: dict(E=(-.44, .7), D=(.44, .7), r=-160), 1256: dict(E=(-.40, -.16), D=(.40, -.16), ag=.08)}, [(a, 'medo')], a, b, U=.62, sem=8, sombra=.4, treme=.3)); return T
def I1(Q, q): poeira(Q, q, lambda k: (0, 11 - (k - 1214) * .06, .1), 2.6, 1214, 3, cont=(1214, 1299), vida=30, cor=('#D8BC94', '#F0DCB8', '#FFF6E2'), alfa=.5, vz=.5); pinta(Q, q, _I1()); exclama(Q, q, (-.98, 1.35, 2.15), 1262, dur=26)
FILA = (('ald0', 1300, -1, trouxa('D')), ('ald1', 1312, 1, None), ('prof', 1324, -1, trouxa('D', '#C8D8E8')), ('cri2', 1336, 1, None), ('ald4', 1347, -1, None))
@uma
def _I2():
    T = []; a, b = F0('I2'), F1_('I2')
    for i, (n_, t, s, fr) in enumerate(FILA):
        def P(q, t=t, s=s):
            u = (q - (t - 30)) / 30.
            if q < t: return (s * (3.4 - 2.55 * max(u, -.4)), 1.75 - .2 * (1 - u), 0.)
            v = (q - t) / 12.; return (s * (.85 - .85 * min(1, v * 1.4)), 1.80, .16 + 2.4 * v * (1 - v) * .55 - 2.1 * max(0, v - .45) ** 1.2 * 1.6)
        T.append((t, Ator(n_, P, {a: dict(E=(-.5, .1), D=(.5, .0), r=-60 * s), t: dict(E=(-.62, -.50), D=(.62, -.50), r=0, ramp=4)}, [(a, 'medo'), (t, 'uau' if i % 2 else 'grita')], a, b, U=.62 if n_ != 'cri2' else .50, sem=i * 5, frente=fr, sombra=.3, chao=0.)))
    T.append((9999, Ator('ald2', [(a, (-1.35, 2.35))], {a: dict(D=(.74, .0), E=(-.60, -.50), r=40), 1310: dict(D=(.70, .24)), 1322: dict(D=(.74, .0)), 1334: dict(D=(.70, .24)), 1346: dict(D=(.74, .0)), 1360: dict(E=(-.60, .1), D=(.66, .1))}, [(a, 'ordem'), (1356, 'confuso'), (1372, 'furia')], a, b, U=.62, sem=4, sombra=.4))); return T
@uma
def _I2b():
    b = F1_('I2'); return [Ator('ald3', [(1352, (1.35, 1.45)), (1364, (.62, 1.45))], {1352: dict(E=(-.70, .02), D=(-.40, .10), r=-80, fr=10), **{1368 + i * 5: dict(E=(-.72, .10) if i % 2 else (-.66, -.06), fr=18 if i % 2 else 8, ag=.12 if i % 2 else .02) for i in range(5)}}, [(1352, 'foco'), (1368, 'furia')], 1352, b, U=.62, sem=9, sombra=.4, treme=.4)]
def I2(Q, q):
    T = [x for t, x in _I2() if q < t + 13] + (_I2b() if q >= 1354 else []); G = []
    if q >= 1352:   # the cow goes in, head first, and gets stuck
        if q < 1364: u = (q - 1352) / 12.; P = (-1.9 + 1.55 * u, 1.70, 0.); G.append((P, lambda: sprite(Q, q, P, 1.05, lambda c: vaca(c, q / 30., anda=1., olho_='anel', sobr_=(-.03, -10)), (-1.4, 1.4, -1.8, .1), sombra=.4)))
        else: h = .10 * math.sin(q * 1.25) - 2.2 * max(0, (q - 1384) / 10.) ** 1.4; G.append(((0, 1.78, 0), lambda: sprite(Q, q, (0, 1.78, .10 + h), 1.05, lambda c: (c.translate(-.02, -.05), c.rotate(84 + 5 * math.sin(q * 1.1)), c.translate(0, .74), vaca(c, q / 30., anda=1.5, so_tras=True, apertada=1.)), (-1.2, 1.2, -2.2, .4), sombra=0, frente=.10)))
    pinta2(Q, q, T, G); [poeira_t(Q, q, (0, 1.6, .15), .6, t + 6, 7, i, .7) for i, (_, t, _, _) in enumerate(FILA)]; grito_t(Q, q, (.05, 1.6, 1.95), 1366, 1383, 'MOOO!', 160)
@uma
def _I3():
    a, b = F0('I3'), F1_('I3'); T = []
    for i, (n_, dx, y, h) in enumerate((('ald3', -1.32, .98, 1.05), ('ald2', -1.78, .82, .80))): T.append(Ator(n_, lambda q, dx=dx, y=y: (PL.rola_I3(q) + dx, y, 0.), {a: dict(E=(.3, .1), D=(.7, .1), wE=1, wD=1, r=78, fr=20, ag=.10)}, [(a, 'furia'), (1431, 'uau' if i else 'orgulho')], a, b, U=.62, sem=i * 5, liE=lambda q, h=h, y=y: (PL.rola_I3(q) - .78, y + .15, h + .22), liD=lambda q, h=h, y=y: (PL.rola_I3(q) - .84, y, h - .06), sombra=.4, treme=.3 if i == 0 else .2))
    T.append(Ator('ald1', [(a, (1.22, 1.22))], {a: dict(E=(-.62, -.42), D=(.62, -.42), r=-50), 1431: dict(E=(-.40, .30), D=(.40, .30))}, [(a, 'medo'), (1432, 'feliz')], a, b, U=.62, sem=8, sombra=.4, treme=.2)); return T
def I3(Q, q):
    G = [((1.9, .5, 0), lambda: sprite(Q, q, (1.95, .55, 0), .95, lambda c: (c.scale(-1, 1), vaca(c, q / 30., olho_='meio' if q < 1431 else 'dorme', boca_=abs(math.sin(q * .35)), cab=-4)), (-1.4, 1.4, -1.7, .1), sombra=.4))]
    pinta2(Q, q, _I3(), G); poeira_t(Q, q, lambda k: (PL.rola_I3(k) - .3, 1.1, .05), .5, 1400, 4, 3, .6); poeira_t(Q, q, (.75, .9, .05), .55, 1430, 10, alfa=.7); poeira_t(Q, q, (-.75, .9, .05), .55, 1430, 10, 4, .7); grito_t(Q, q, (.05, 1.3, 2.05), 1430, 1448, 'BOOM!', 190, '#FFD23E')
# ---------------------------------------------------------------- J1: warm soup
@uma
def _J1():
    a, b = F0('J1'), F1_('J1'); T = []
    T.append(Ator('rai', [(a, (-1.5, 3.0)), (1484, (-.50, 1.72))], {a: dict(E=(-.44, .7), D=(.62, -.30), r=20), 1470: dict(cab=-6), 1490: dict(D=(.44, .5), r=26, fr=10), 1512: dict(fr=0, E=(-.62, -.10), D=(.62, -.10), r=0), 1524: dict(r=-50), 1534: dict(r=50), 1542: dict(D=(.60, .22), E=(-.44, .6), r=30, fr=10), 1549: dict(D=(.24, .06), fr=0, cab=5, r=10)}, [(a, 'furia'), (1474, 'confuso'), (1496, 'uau'), (1514, 'duvida'), (1548, dict(o='feliz', b='o')), (1554, 'feliz')], a, b, U=.66, sem=2, sombra=.4, frente=lambda c, s, q: colher('D', lambda q: -165)(c, s, q) if q >= 1541 else None, olhar=[(a, None), (1488, (.1, 1.2, .9)), (1514, None)]))
    T.append(Ator('rai3', [(a, (1.9, 3.4)), (1494, (.98, 2.1))], {a: dict(E=(-.40, .26), D=(.5, .2), r=-30), 1500: dict(r=-30, fr=8), 1516: dict(r=70, fr=0), 1532: dict(r=-20, D=(.40, -.40))}, [(a, 'bravo'), (1480, 'confuso'), (1500, 'uau'), (1518, 'duvida')], a, b, U=.66, sem=6, frente=escudo(cor=('#3E6EB8', '#FFFFFF')), sombra=.4))
    T.append(Ator('rai2', [(a, (-2.0, 5.2)), (b, (1.6, 5.0), 'lin')], {a: dict(E=(-.5, .2), D=(.62, -.3), r=80)}, [(a, 'confuso')], a, b, U=.64, sem=9, sombra=.4)); T.append(Ator('rai2', [(a, (.2, 7.5))], {a: dict(E=(-.62, -.4), D=(.62, -.4), r=0), 1480: dict(r=120), 1500: dict(r=-100), 1522: dict(r=20)}, [(a, 'confuso')], a, b, U=.64, sem=13, sombra=.4)); return T
def J1(Q, q):
    pinta(Q, q, _J1()); vapor(Q, q, (.10, 1.16, 1.02), .50, 3, alfa=.8); [exclama(Q, q, P, a, '#FFD23E', '?', 1., 30) for P, a in (((-.50, 1.72, 2.30), 1515), ((.98, 2.1, 2.35), 1521))]; titulo(Q, q, 1527, 1552, 'HELLO?', xy=(540, 330), t=165)
# ---------------------------------------------------------------- K1: the hens live here now
def oculos_h(c, q, desce=0.):
    """sunglasses on a hen seen from the front (head centre at (0, -.80))"""
    c.save(); c.translate(0, -.82 + .10 * desce); c.rotate(-4)
    for s in (-1, 1): g = ret(s * .092 - .078, -.055, s * .092 + .078, .065, .035); c.drawPath(g, F('#22202C')); c.drawPath(g, S(.022)); c.drawLine(s * .092 - .03, -.03, s * .092 + .01, .03, S(.020, '#FFFFFF', .8))
    c.drawLine(-.03, -.02, .03, -.02, S(.03)); [c.drawLine(s * .165, -.03, s * .20, -.05, S(.025)) for s in (-1, 1)]; c.restore()
KH = [(-1.28, .55, 0, 1, 1), (1.22, .50, 0, 3, -1), (-.82, 1.55, 0, 2, 1), (.86, 1.62, 0, 5, -1), (-1.55, 1.35, 0, 6, 1), (1.60, 1.25, 0, 7, -1), (-.62, .10, 0, 9, 1), (.66, .02, 0, 10, -1)]
def K1(Q, q):
    G = bando(Q, q, KH); d = lisa((q - 1614) / 7.); z0 = .50
    def chefe(c): gal_frente(c, q / 30., BRA, 'anel' if d > .5 else 'dorme', (0, 0), .036, None, cab=0) if not 1629 <= q < 1637 else gal_frente(c, q / 30., BRA, 'feliz'); oculos_h(c, q, -1.55 * d)
    G.append(((0, .95, 0), lambda: sprite(Q, q, (0, .95, z0), .92, chefe, (-.7, .7, -1.3, .1), sombra=.3)))
    for s in (-1, 1): G.append(((s * .52, 1.05, 0), lambda s=s: galinha(Q, q, (s * .60, 1.10, .02), UH, 'lado', -s, (DOU, CIN)[s > 0], asa=.6 + .5 * math.sin(q * .55 + s), olho_='feliz', seed=5)))
    G.append(((-.55, 2.3, .8), lambda: galinha(Q, q, (-.62, 2.05, .62), UH, 'lado', 1, PTA, gira=176 + 6 * math.sin(q * .2), olho_='feliz', sombra=0, frente=.6)))
    pinta2(Q, q, [], G); [brilho_m(Q, q, (x, .9, z), a, a + 16, .35) for x, z, a in ((-.16, 1.28, 1566), (.20, 1.30, 1590))]
    r = random.Random(3)
    for j in range(12):   # grains thrown in the air
        t = ((q + j * 9) % 44) / 30.; w = (r.uniform(-1.6, 1.6), r.uniform(1.6, 2.2), .7 + 2.4 * t - 3.6 * t * t)
        if w[2] > 0: p, z, f = proj(q, w); k = f / z * .024; Q.pinta(lambda c: (c.drawPath(el(float(p[0]), float(p[1]), k, k * .8), F('#FFD23E')), c.drawPath(el(float(p[0]), float(p[1]), k, k * .8), S(max(2, k * .3)))))
