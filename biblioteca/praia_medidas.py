# praia_medidas.py : numbers of the beach with a rip current (numpy only: used by the 3D world, the camera plan and the 2D people)
# y < 0 = sand, y = 0 = water line, y > 0 = sea. The calm strip (rip current) runs along x = 0 out to sea. Waves travel towards -y.
import math
import numpy as np
LAR = 3.5                          # half width of the calm strip
def sm(a, b, x): t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
class Ondas:
    """breaking waves: lam = metres between two crests, vel = metres per frame, f0 = frame in which a crest (at x = 0) is at y = y0; amp; faixa = keep the calm strip"""
    def __init__(s, lam=9., vel=.10, f0=0, y0=0., amp=1., faixa=True, perto=2., cheio=15.): s.lam, s.vel, s.f0, s.y0, s.amp, s.faixa, s.perto, s.cheio = lam, vel, f0, y0, amp, faixa, perto, cheio
    def wob(s, x): return .75 * np.sin(np.asarray(x) * .21) + .30 * np.sin(np.asarray(x) * .53)
    def desl(s, q): return s.vel * (q - s.f0) - s.y0
    def mask(s, x, y):
        if not s.faixa: return np.ones_like(np.asarray(x, float) + np.asarray(y, float))
        w = LAR + .35 * np.sin(np.asarray(y) * .35); return sm(w - .3, w + 1.6, np.abs(x))
    def env(s, y): return s.amp * (.10 + .90 * sm(s.perto, s.cheio, y)) * sm(.2, s.perto, y) * sm(31., 21., y)
    def prof(s, u): return np.where(u < .7, sm(0, .7, u), np.exp(-(u - .7) / 1.9))
    def altura(s, x, y, q):
        x, y = np.asarray(x, float), np.asarray(y, float); u = np.mod(y + s.desl(q) + s.wob(x), s.lam); return s.env(y) * s.mask(x, y) * s.prof(u) + .045 * np.sin(x * .8 + y * .5 + (q - s.f0) * .07) + .035 * np.sin(y * 1.1 - x * .4 + (q - s.f0) * .10)
    def cristas(s, q0, q1):
        """indices of the crests that are in the surf zone between two frames"""
        a, b = math.floor((s.desl(q0) - 1.) / s.lam), math.ceil((34. + s.desl(q1)) / s.lam); return range(a, b + 1)
    def y_crista(s, k, q): return k * s.lam - s.desl(q)
def chao(x, y):
    """height of the sand"""
    x, y = np.asarray(x, float), np.asarray(y, float); d = np.clip(-y, 0, 15); return np.where(y > 0, -.075 * y, .062 * d) + 1.3 * sm(17, 30, -y) + .05 * np.sin(x * .7 + y * .3) * sm(1, 5, -y)
