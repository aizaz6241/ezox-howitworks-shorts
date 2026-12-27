# dx_chai_medidas.py : numbers of the night station and of the trains (numpy only: shared by the 3D world, the camera plan and the 2D people)
import math
import numpy as np
ZP = .95                                    # top of the platform (rails are z = 0, the track runs along y, middle x = 0; trains travel towards +y)
XE = 1.78                                   # edge of the platform
XB = 9.4                                    # front of the station building
LC = 14.4; VAO = .80; PASSO = LC + VAO      # coach length, gap between two coaches
LL = 13.0                                   # locomotive length
def centro(k): return -(LL + VAO + LC / 2 + k * PASSO)      # middle of coach k behind the nose of the locomotive
def cauda(n): return centro(n - 1) - LC / 2                 # rear wall of the last of n coaches
ZX, RX = 2.30, .98                          # middle height and half size of the big X
STALL = (6.9, 0.)                           # tea stall: counter front at x = 6.35, the tea man stands at x = 8.0
ZC = ZP + 1.02                              # top of the counter
LEV = (4.3, -1.2)                           # lever frame (scene set of its own)
def anda(y0, v, q0=0): return lambda q: y0 + v * (q - q0)
ALA = .36                                   # swing of the levers
def ponta_alav(p, rot, u, h=1.22, i=2, n=6):
    """world point of the grip of the moving lever"""
    x = (i - (n - 1) / 2) * .30; a = -ALA + 2 * ALA * u; L_ = np.array([x, -math.sin(a) * h, .84 * (.16 + math.cos(a) * h)]); c, s = math.cos(rot), math.sin(rot); return (p[0] + c * L_[0] - s * L_[1], p[1] + s * L_[0] + c * L_[1], p[2] + L_[2])
