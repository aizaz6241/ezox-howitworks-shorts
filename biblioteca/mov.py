# mov.py : small motion functions (numpy only: safe for the 3D world, the camera plan and the 2D characters)
import math
import numpy as np
def lisa(t):
    """0..1 smooth start and stop"""
    t = min(max(t, 0), 1); return t * t * (3 - 2 * t)
def quica(t, amp=.35, w=.42, z=.13):
    """spring towards 1, t in frames"""
    return 1 - math.exp(-t * z) * math.cos(t * w) if t >= 0 else 0.
def funil(r, D=13., r0=7.5):
    """whirlpool profile: height at distance r"""
    return -D / (1 + (r / r0) ** 2.2)
def chave(q, C, T, f, c='pico', g=0, d=4.):
    """camera key: frame, position, point to look at (any distance), lens in px, curve, roll"""
    C, T = np.array(C, float), np.array(T, float); v = T - C; return (q, tuple(C), tuple(C + v / np.linalg.norm(v) * d), f, c, g)
