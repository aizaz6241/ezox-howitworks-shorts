# torre_medidas.py : sizes shared by the 3D tower, the camera plan and the 2D people (metres, numpy only)
import math
import numpy as np
ALT = 280.5                         # height of the top gallery over the ground
def meia(z):
    """half width of the iron tower at height z (tower frame: ground = 0)"""
    return 62.5 * math.exp(-z / 64.) + 2.2 * (1 - z / 300.) + 1.2 if z < 115 else 62.5 * math.exp(-115 / 64.) * math.exp(-(z - 115) / 88.) + 3.0
# ---- outside stairs (gallery frame: z = 0 is the top gallery, the tower face is x = XF, the flight climbs towards +y)
XF = -5.15; INC = .72                 # face of the tower; rise per metre of run
XS = XF - .62                       # middle of the flight (outside, towards -x)
def degrau(y): return -7.0 + INC * y        # height of the tread at y
# ---- spiral stairs (own frame, axis at 0, 0)
RE = 1.28; PASSO = 3.1; NDEG = 18   # walking radius, rise per turn, steps per turn
def helice(a): return np.array([RE * math.cos(a), RE * math.sin(a), PASSO * a / (2 * math.pi)])
# ---- cabin on the gallery: wall y = 0, door in the middle, corner at XC
XC = 1.36; HC = 2.75; PW, PH = .90, 1.84      # corner of the cabin, wall height, door
FEN = (0., -.06, 1.36)              # little hatch in the door
FECH = (.29, -.075, .97)            # keyhole
JAN = (.90, -.05, 1.62)             # round window
XEL = -2.55                         # middle of the elevator gate
def porta_xy(u, a):
    """point of the open door: u metres from the hinge (left), a = angle (opens inwards)"""
    return (-PW / 2 + u * math.cos(a), u * math.sin(a))
# ---- room behind the door
LY = 5.2; LX0, LX1 = -4.6, XC
