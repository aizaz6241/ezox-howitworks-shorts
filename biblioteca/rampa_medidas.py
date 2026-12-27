# numbers of the runaway truck story (safe in Blender and in 2D). Mountain road: runs down along +y, lane of the truck x = LX, wall on -x, valley on +x
import math, numpy as np
from carro2d_num import R3, no_carro
from mov import lisa
G = .115                                    # slope of the mountain road (metres down per metre)
PIT = math.atan(G)
LX, LE = 2.15, -2.25                        # truck lane, other lane
YF = 210.                                   # the road gets flat here (the town)
def alt(y):
    """height of the mountain road at y (works for arrays)"""
    y = np.asarray(y, float); return np.where(y < YF, -G * y, -G * YF - G * 18 * (1 - np.exp(-(np.maximum(y, YF) - YF) / 18.)))
def pose_v(y, x=LX, roll=0., yaw=0., dz=0., pit=None):
    """pose of a truck standing on the mountain road"""
    y = float(y); p = math.atan((float(alt(y - 1)) - float(alt(y + 1))) / 2.) if pit is None else pit; return ((x, y, float(alt(y)) + dz), (roll, p, math.pi / 2 + yaw))
# ---- the truck (cab over the engine). x forward, y left, z up, origin on the ground under the front axle
FR, TR_ = 1.18, -1.16                       # front wall, back wall of the cab
PISO, DASH, JZ0, JZ1, TETO = 1.18, 1.96, 2.04, 3.20, 3.58
MOT = (.02, .60, 1.12)                      # feet of the driver (seated look: legs left out)
BOLO = (.42, -.60, 2.00)                    # foot of the cake on the passenger side
VOL = (.66, .60, 2.02)                      # steering wheel
RAD = (.93, .0, 1.99)                       # radio on the dashboard
RODAF = (0., 1.05, .54)
# ---- the road to nowhere: starts at y = 0 (z = 0), climbs along +y, ends in the air at y = FIM
RG_, FIM, LG = .165, 66., 3.7               # slope, end, half width of the stone bed
VX = -13.5                                  # centre of the highway next to it
def hr(y): y = np.asarray(y, float); return np.where(y < 0, -G * y, RG_ * y)
def pose_r(y, x=0., roll=0., yaw=0., dz=0.):
    y = float(y); p = math.atan((float(hr(y - 1.6)) - float(hr(y + 1.6))) / 3.2); return ((x, y, float(hr(y)) + dz), (roll, p, math.pi / 2 + yaw))
