# rua_num.py : numbers of the street in rua3d (numpy only, also for the 2D side)
import numpy as np
POX = -2.75; RX = (-2.0, 5.4); XC = 1.7     # poles, road edges, middle line
# the fallen wire: from the insulator over the roof to the asphalt in front of the car
CAIDO = [(-1.78, 2.88, 8.15), (-1.62, 2.5, 5.6), (-1.25, 1.65, 3.2), (-.72, .72, 2.02), (-.42, .16, 1.93), (-.50, -.34, 1.82), (-.62, -.84, 1.12), (-.66, -1.50, 1.02), (-.74, -2.12, .52), (-.72, -2.62, .045), (-.20, -3.05, .035), (.45, -2.92, .035), (.95, -3.10, .035), (1.22, -3.48, .05), (1.30, -3.80, .12)]
def suaviza(P, n=60):
    """smooth curve through points, n samples at equal distances"""
    P = np.array(P, float); t = np.linspace(0, len(P) - 1, 500); out = []
    for u in t: i = min(int(u), len(P) - 2); f = u - i; a, b, c, d = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]; out.append(.5 * ((2 * b) + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3))
    out = np.array(out); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(out, axis=0), axis=1))]; return np.stack([np.interp(np.linspace(0, L[-1], n), L, out[:, j]) for j in range(3)], 1)
