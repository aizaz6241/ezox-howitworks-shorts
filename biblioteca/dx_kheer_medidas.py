# numbers of the car without brakes (safe in Blender and in 2D). The road runs along +y; we drive on the left half (x < 0) towards +y
import math, numpy as np
from carro2d_num import R3, no_carro
from mov import lisa
G, YA, YB, SV = .070, 0., 190., 6.          # slope of the flyover, where it starts and where it lands, softness of both bends
def alt(y):
    """height of the road (works for arrays): 13.3 m on the flyover, 0 on the street"""
    y = np.asarray(y, float); return G * SV * (np.logaddexp(0, (YB - y) / SV) - np.logaddexp(0, (YA - y) / SV))
LX = -2.7                                   # our lane
LM = 8.6                                    # half width of the whole road
def pose_g(y, x=LX, roll=0., yaw=0., dz=0., pit=0.):
    """pose of the car standing on the road"""
    y = float(y); p = math.atan((float(alt(y - 1.1)) - float(alt(y + 1.1))) / 2.2); return ((x, y, float(alt(y)) + dz), (roll, p + pit, math.pi / 2 + yaw))
# ---- the open car: x forward, y left, z up, origin on the ground in the middle between the axles. Wheel on the RIGHT (y < 0)
RD, XE, YE = .36, 1.12, .74                 # wheel radius, axles at x = +-XE, wheels at y = +-YE
MOT = (-.12, -.36, .24)                     # feet of the driver (seated look: legs left out)
SAAS = (-1.10, .24, .50)                    # feet of the lady on the back seat
VOL = (.27, -.36, 1.13)                     # steering wheel
POTE, RP, HP = (-.70, .24, 1.06), .235, .25 # foot of the kheer pot, its radius and height
ALCA = .315                                 # its two ring handles stick out this far to both sides
PED = (.52, -.46, .66)                      # brake pedal at rest (middle of the pad); it can go down to PEDF
PEDF = (.60, -.46, .54)
CH = (.42, -.20, .98)                       # ignition key
HB, LHB = (-.36, 0., .86), .46              # pivot and length of the handbrake lever
def ponta_hb(f):
    """grip of the handbrake, f = 0 down .. 1 pulled"""
    a = .10 + .85 * f; return (HB[0] + LHB * math.cos(a), HB[1], HB[2] + LHB * math.sin(a))
GB = (.26, 0., .74)
def ponta_gear(d): return (GB[0] - .06 + .10 * d[0], GB[1] + .09 * d[1], GB[2] + .33)
FR = 1.80                                   # front end (bumper)
