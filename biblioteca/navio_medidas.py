# navio_medidas.py : numbers of the steamships (numpy free of Blender: for the 3D world, the plan and the 2D side)
# Ship axes: x = front, y = left (port), z = 0 waterline. Sizes in metres
import math
import numpy as np
LN, BN, DN = 20., 4.1, 4.2             # half length at the waterline, half beam, draught
NX, NZ, NR = 20.9, -2.35, 1.62         # nose (bulb): x of its middle, height, radius. Tip at x = 23.2
def conves(x):
    """height of the deck edge"""
    return 4.1 + 1.9 * np.clip(x / 20., 0, 1) ** 2.4 + .7 * np.clip(-x / 20., 0, 1) ** 2
def proa(z, faca=True):
    """x of the stem at height z: the knife leans forward, the other one is upright and round"""
    z = np.asarray(z, float); return 20. + (.34 * z if faca else .10 * np.maximum(z, 0) - .22 * np.maximum(-z - .4, 0))
def popa(z): z = np.asarray(z, float); return -20. - .28 * np.maximum(z, 0) + .55 * np.maximum(-z, 0)
def meia(x, z, faca=True):
    """half breadth of the hull"""
    x, z = np.asarray(x, float), np.asarray(z, float); s = np.maximum(proa(z, faca) - x, 0); t = np.maximum(x - popa(z), 0); Le = 11.5 if faca else 8.2
    a = np.sin(np.pi / 2 * np.minimum(1, s / Le)) ** (1.12 if faca else .78); b = np.sin(np.pi / 2 * np.minimum(1, t / 7.)) ** .62; k = np.clip((z + DN) / DN, 0, 1); cheio = 1 - np.clip(1 - s / 13., 0, 1); g = (1 - (1 - k) ** 3.4) ** (.42 + .55 * (1 - cheio)); flare = 1 + .05 * np.clip(z, 0, 8) * (1 - cheio) + .012 * np.clip(z, 0, 8)
    return BN * a * b * g * flare
