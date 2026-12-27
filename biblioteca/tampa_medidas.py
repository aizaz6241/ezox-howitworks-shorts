# numbers of the main street with manhole covers (safe in Blender and in 2D). The street runs along +y, covers lie on x = 0, z = 0 is the paving
import math, numpy as np
HS, LS, TS = .92, 1.06, .075                # side of the square hole, side of the square lid, thickness
RH, RL = .46, .53                           # radius of the round hole and the round lid
PASSO = 3.4
YC = [i * PASSO for i in range(8)]          # places of the covers
RUA = 3.1                                   # half width of the road
FACH = 5.6                                  # x of the shop fronts
ZT = -4.3                                   # floor of the tunnel under the street
TW, TH_ = 2.3, 3.3                          # half width and height of the tunnel (vault)
PED = 1.15                                  # height of the statue's plinth
def R3e(e):
    """rotation matrix of a blender XYZ euler"""
    a, b, c = e; ca, sa, cb, sb, cc, sc = math.cos(a), math.sin(a), math.cos(b), math.sin(b), math.cos(c), math.sin(c)
    return np.array([[cc, -sc, 0], [sc, cc, 0], [0, 0, 1.]]) @ np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]]) @ np.array([[1, 0, 0], [0, ca, -sa], [0, sa, ca]])
