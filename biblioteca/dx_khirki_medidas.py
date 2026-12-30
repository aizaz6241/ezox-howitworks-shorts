# dx_khirki_medidas.py : numbers of the mountain hotel (numpy only: shared by the 3D world, the camera plan and the 2D people)
# One wall for both worlds: the hall lies at y < YW (lens looks to +y), the snowy yard at y > YF (lens looks to -y). z = 0 = floor of the hall and top of the snow
import math
import numpy as np
YW, YF = 3.20, 3.52                         # inner and outer face of the window wall
XJ = (-2.7, 0., 2.7)                        # middle of the three windows
WJ, ZS, HJ = 1.30, .95, 1.50                # width of a window, sill, height
XP, WP, HP = 5.0, 1.10, 2.15                # door
HT = 3.15                                   # ceiling
YC, HC, LC, WC = 1.72, .50, 2.05, .92       # beds under the windows (along x): middle y, top of the mattress, length, width
CAMAS = [(x, YC) for x in XJ]
ANG = (-1.35, .05)                          # coal brazier in the hall
GANCHO = (.0, 2.96, 2.52)                   # hook over the middle window: the cage hangs here
ZPIN = .50                                  # from the hook to the middle of the cage
def pino(q, a=.05, w=.12, f=0.): return a * math.sin(q * w + f)
def folha(x, lado, a, u=1., z=0.):
    """point of a window leaf: lado -1 hinge on the left, a = opening in radians (into the hall), u = 0 hinge .. 1 free edge, z above the sill"""
    w = WJ / 2 * u; h = x + lado * WJ / 2; return (h - lado * w * math.cos(a), YW - .02 - w * math.sin(a), ZS + z)
