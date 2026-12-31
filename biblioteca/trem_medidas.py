# numbers of the steam train story (safe in Blender, camera plan and 2D). Train coordinates: x = front, y = left, z = 0 on top of the rails
import math, numpy as np
from carro2d_num import R3, no_carro as no_t
BIT = .72                                   # half the gauge
RM, RB = .74, .36                           # radius of the driving wheels and of the small ones
EIX = (.35, -1.30)                          # driving axles (x)
BOG = (1.72, 2.62)                          # small wheels in front
PINO = .30                                  # crank
CIL_X, CIL_Z = 2.16, .84                    # cylinder
BZ, BR = 1.84, .62                          # boiler: height of its axis, radius
HUMP = (1.42, 0., BZ + BR - .06)            # foot of the hump on the boiler
HR, HH = .47, .78                           # its radius and height
CHAM = (2.60, 0., 3.62)                     # top of the chimney
CABX = (-3.05, -1.50); CABZ = 1.18; TETO = 3.42      # cab: from .. to, floor, roof
MOTO = (-2.35, -.22, CABZ)                  # the driver stands here
ALAV = (-1.66, -.62, 2.10)                  # the little handle (turning point)
BICO = (1.22, .10)                          # x, z where the sand leaves the pipe
FRENTE = 3.72                               # nose of the engine
TEND = (-5.45, -3.35)                       # tender
ENG = -5.75                                 # coupling behind the tender
DECK = (-13.45, -11.95); DZ = 1.16          # rear deck of the shiny train: from .. to, floor
TRAS = -13.75                               # rear buffer of the shiny train
GR, XT, LS = .13, 60., 5.                   # slope of the mountain, its top, how round the top is
def subida(x):
    """height of the rails on the mountain"""
    u = (np.asarray(x, float) - XT) / LS; return GR * (np.asarray(x, float) - 2 * LS * np.logaddexp(0, u))
def pend(x): return float(GR * (1 - 2 / (1 + math.exp(-min(60, max(-60, (x - XT) / LS))))))
def pose_t(x, y=0., dz=0., rx=0.): return ((x, y, float(subida(x)) + dz), (rx, -math.atan(pend(x)), 0.))
def pose_v(x, y=0.):
    """same for a long vehicle: the angle is taken between two wheels"""
    a, b = float(subida(x - 2.)), float(subida(x + 2.)); return ((x, y, (a + b) / 2), (0., -math.atan((b - a) / 4.), 0.))
