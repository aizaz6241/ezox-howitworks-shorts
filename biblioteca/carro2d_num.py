# numbers only (safe in Blender): from car coordinates to the world
import math, numpy as np
def R3(rot):
    a, b, c = rot; ca, sa, cb, sb, cc, sc = math.cos(a), math.sin(a), math.cos(b), math.sin(b), math.cos(c), math.sin(c)
    return np.array([[cc, -sc, 0], [sc, cc, 0], [0, 0, 1.]]) @ np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]]) @ np.array([[1, 0, 0], [0, ca, -sa], [0, sa, ca]])
def no_carro(pose, p, s=1.): return np.array(pose[0], float) + R3(pose[1]) @ (np.array(p, float) * s)
