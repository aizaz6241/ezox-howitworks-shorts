# rosto3d.py : giant heads carved in granite (numpy only makes the shape). A head is 1 unit from chin to hair, looks towards -y, x = to the right of the picture
import math, os, tempfile
import numpy as np
def _el(P, c, r):
    p = (P - np.array(c, np.float32)) / np.array(r, np.float32); k = np.sqrt((p * p).sum(-1)); q = p / np.array(r, np.float32); return k * (k - 1) / (np.sqrt((q * q).sum(-1)) + 1e-6)
def _cap(P, a, b, r0, r1=None):
    a = np.array(a, np.float32); b = np.array(b, np.float32); r1 = r0 if r1 is None else r1; d = b - a; t = np.clip(((P - a) @ d) / (d @ d + 1e-9), 0, 1); return np.sqrt((((P - a) - t[..., None] * d) ** 2).sum(-1)) - (r0 + (r1 - r0) * t)
def _u(a, b, k=.04): h = np.clip(k - np.abs(a - b), 0, None) / k; return np.minimum(a, b) - h * h * k * .25
def _s(a, b, k=.02): return -_u(-a, b, k)                     # a minus b
def _par(f): return min(f(1), f(-1)) if False else np.minimum(f(1), f(-1))
def _onda(P, fx, fy, fz, s=0.): return np.sin(P[..., 0] * fx + s) * np.sin(P[..., 1] * fy + s * 2) * np.sin(P[..., 2] * fz + s * 3)
def _face(P, larg=1., queixo=1., nariz=1., boca=-.235, olho=1., magro=0., testa=.12):
    """common face: skull, jaw, cheeks, brows, sockets, eyes, nose, lips"""
    X = P.copy(); X[..., 0] = X[..., 0] / larg; d = _el(X, (0, .06, testa), (.335, .42, .40)); d = _u(d, _el(X, (0, -.03, -.17), (.275, .34, .325)), .10); d = _u(d, _el(X, (0, -.300 - .02 * queixo, -.405), (.135, .095, .085 * queixo)), .13)
    d = _u(d, _par(lambda s: _el(X, (s * .200, -.225, -.065), (.095, .10, .080))), .10)
    if magro: d = _s(d, _par(lambda s: _el(X, (s * .285, -.33, -.225), (.09, .13, .12))) , .10)
    d = _u(d, _par(lambda s: _cap(X, (s * .035, -.375, .135), (s * .235, -.295, .150), .040, .034)), .06)
    d = _s(d, _par(lambda s: _el(X, (s * .135, -.425, .058), (.098, .100 * olho, .060))), .05)
    d = _u(d, _par(lambda s: _el(X, (s * .135, -.272, .050), (.078, .074, .066))), .012)
    d = _u(d, _par(lambda s: _u(_cap(X, (s * .058, -.318, .058), (s * .135, -.352, .098), .015, .017), _cap(X, (s * .135, -.352, .098), (s * .218, -.293, .060), .017, .015), .01)), .014)
    d = _u(d, _par(lambda s: _u(_cap(X, (s * .070, -.318, .030), (s * .140, -.335, .002), .012, .013), _cap(X, (s * .140, -.335, .002), (s * .212, -.288, .036), .013, .011), .01)), .020)
    d = _s(d, _par(lambda s: _el(X, (s * .135, -.350, .050), (.030, .020, .030))), .008); d = _u(d, _par(lambda s: _el(X, (s * .138, -.330, .062), (.010, .014, .010))), .006)
    n = nariz; d = _u(d, _cap(X, (0, -.372, .120), (0, -.470 - .035 * n, -.080), .032, .050), .045); d = _u(d, _el(X, (0, -.485 - .035 * n, -.095), (.052, .050, .045)), .03); d = _u(d, _par(lambda s: _el(X, (s * .052, -.425, -.105), (.034, .050, .032))), .022); d = _s(d, _par(lambda s: _el(X, (s * .030, -.455 - .02 * n, -.142), (.016, .026, .016))), .012)
    d = _u(d, _par(lambda s: _cap(X, (s * .095, -.375, -.110), (s * .150, -.315, -.225), .022, .020)), .05)        # smile fold
    d = _u(d, _el(X, (0, -.350, boca - .010), (.145, .070, .085)), .05); d = _u(d, _par(lambda s: _cap(X, (0, -.412, boca + .020), (s * .115, -.362, boca + .002), .026, .013)), .014); d = _u(d, _par(lambda s: _cap(X, (0, -.408, boca - .034), (s * .100, -.365, boca - .016), .033, .014)), .014); d = _s(d, _par(lambda s: _cap(X, (0, -.440, boca - .002), (s * .130, -.375, boca - .008), .011, .010)), .012)
    d = _u(d, _par(lambda s: _s(_el(X, (s * .338, .035, .005), (.036, .082, .112)), _el(X, (s * .372, .012, .012), (.026, .048, .072)), .02)), .025); return d
def _mechas(P, amp, f, giro=0., s=0.):
    """locks of carved hair"""
    a = np.arctan2(P[..., 0], -P[..., 1]); u = P[..., 2] + giro * a; w = np.clip(np.hypot(P[..., 0], P[..., 1] - .06) / .22, 0, 1); return w * (amp * (np.abs(np.sin(u * f + 1.4 * np.sin(a * 5 + s) + s)) ** .6 - .6) + amp * .35 * np.sin(a * 19 + P[..., 2] * 13 + s))
def washington(P):
    d = _face(P, 1.02, 1.15, .95, -.245, testa=.14); h = np.minimum(_el(P, (0, .13, .19), (.375, .42, .375)), _par(lambda s: _cap(P, (s * .335, .02, .10), (s * .345, .12, -.24), .085, .10))); corta = _el(P, (0, -.50, .07), (.285, .335, .355)); h = _s(h, corta, .05) + _mechas(P, .015, 19, 1.1); d = _u(d, h, .02)
    d = _u(d, _par(lambda s: _cap(P, (s * .30, -.02, -.52), (s * .06, -.26, -.72), .11, .10)), .05); return _u(d, _el(P, (0, .10, -.72), (.42, .36, .32)), .08)
def jefferson(P):
    d = _face(P, .95, 1.0, 1.0, -.235, testa=.12); h = np.minimum(_el(P, (0, .10, .20), (.375, .43, .40)), _par(lambda s: _cap(P, (s * .325, -.02, .14), (s * .335, .10, -.20), .095, .085))); h = _s(h, _el(P, (0, -.50, .04), (.275, .34, .37)), .05) + _mechas(P, .018, 21, 1.6, 1.); return _u(d, h, .02)
def roosevelt(P):
    d = _face(P, 1.08, 1.05, .9, -.265, testa=.10); h = _s(_el(P, (0, .13, .16), (.365, .40, .385)), _el(P, (0, -.45, .08), (.32, .32, .37)), .05) + _mechas(P, .008, 34, .5, 2.); d = _u(d, h, .02)
    b = np.minimum(_par(lambda s: _u(_cap(P, (0, -.440, -.185), (s * .105, -.400, -.212), .050, .046), _cap(P, (s * .105, -.400, -.212), (s * .205, -.320, -.262), .046, .018), .03)), 9.); b = b + .0045 * np.sin(np.abs(P[..., 0]) * 105 + P[..., 2] * 60); d = _u(d, b, .012)
    a = np.arange(0, 1); R = lambda s: np.abs(np.sqrt((P[..., 0] - s * .140) ** 2 + (P[..., 2] - .048) ** 2) - .088); ln = lambda s: np.sqrt(R(s) ** 2 + np.clip(np.abs(P[..., 1] + .372 - .30 * (np.abs(P[..., 0]) - .10) ** 1) - .006, 0, None) ** 2) - .0085; d = _u(d, _par(ln), .006); return _u(d, _cap(P, (-.055, -.425, .070), (.055, -.425, .070), .010), .008)
def lincoln(P):
    d = _face(P, .93, 1.12, 1.12, -.238, olho=1.12, magro=1, testa=.13); h = np.minimum(_el(P, (0, .10, .215), (.365, .42, .395)), _par(lambda s: _cap(P, (s * .315, -.03, .14), (s * .320, .02, -.03), .075, .055))); h = _s(h, _el(P, (.02, -.50, .10), (.290, .345, .395)), .04) + _mechas(P, .018, 15, 1.2, .5); d = _u(d, h, .02)
    b = np.minimum(_par(lambda s: _u(_cap(P, (s * .300, -.06, -.02), (s * .245, -.17, -.34), .048, .080), _cap(P, (s * .245, -.17, -.34), (0, -.335, -.475), .080, .095), .05)), _el(P, (0, -.33, -.47), (.145, .115, .10))); b = b + _mechas(P, .013, 44, .4, 2.) + .008 * np.sin(P[..., 0] * 95 + 5 * np.sin(P[..., 2] * 14)); d = _u(d, b, .014)
    return _s(d, _el(P, (0, -.440, -.332), (.090, .035, .022)), .02)
QUEM = dict(washington=washington, jefferson=jefferson, roosevelt=roosevelt, lincoln=lincoln)
def malha_rosto(nome, na=420, nb=420, leste=132., cima=90., baixo=-84.):
    """grid of points where rays from the middle of the head leave the stone. Cached in the temp folder. Returns V, F (quads)"""
    pr = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rostos.npz')
    if (na, nb) == (420, 420) and os.path.exists(pr):
        z = np.load(pr); V = z[nome].astype(np.float32) / 20000.; I = np.arange(na * nb).reshape(nb, na); return V, np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4)
    ca = os.path.join(tempfile.gettempdir(), f'rosto7_{nome}_{na}_{nb}.npz')
    if os.path.exists(ca):
        try: z = np.load(ca); return z['V'], z['F']
        except Exception: pass
    u = np.linspace(-1, 1, na); A = np.radians(leste) * (u * .62 + .38 * u ** 3); v = np.linspace(-1, 1, nb); B = np.where(v < 0, np.radians(-baixo) * -(np.abs(v) * .72 + .28 * np.abs(v) ** 3), np.radians(cima) * (v * .72 + .28 * v ** 3)); AA, BB = np.meshgrid(A, B); D = np.stack([np.sin(AA) * np.cos(BB), -np.cos(AA) * np.cos(BB), np.sin(BB)], -1).astype(np.float32); O = np.array([0, -.02, -.05], np.float32); f = QUEM[nome]; r = np.full(AA.shape, 1.15, np.float32)
    for k in range(46): r = np.clip(r - f(O + D * r[..., None]) * (.62 if k < 36 else .4), .08, 1.2).astype(np.float32)
    V = (O + D * r[..., None]).reshape(-1, 3); I = np.arange(na * nb).reshape(nb, na); F = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4)
    try: np.savez_compressed(ca + '.%d.npz' % os.getpid(), V=V, F=F); os.replace(ca + '.%d.npz' % os.getpid(), ca)
    except Exception: pass
    return V, F
