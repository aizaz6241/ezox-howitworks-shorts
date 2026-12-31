# numbers of the prison story (safe in Blender, camera plan and 2D). Inside of the yard = y < 0, the wall runs along x with its inner face on y = 0, freedom = y > ESPM
import math, numpy as np
BW, BH = .56, .28                           # one concrete block: width, height
ESPM = .42                                  # thickness of the wall
XE, XC = -13.44, 3.36                       # the wall from .. to the corner; there a side wall runs back towards -y
NF = 14                                     # courses of the finished wall (3.92 m)
DX0, DX1, DN = 1.12, 2.24, 7                # the soft piece: from x .. to x, number of courses
DXM, DZT = (DX0 + DX1) / 2, DN * BH         # its middle and its top
MAC = (DX1 - .28, 4 * BH)                   # x, z of the door handle (a joint between two blocks)
MIX = (.94, -.95, .69)                      # middle of the drum of the concrete mixer
MIXD = np.array([-.46, -.56, .69]); MIXD = MIXD / np.linalg.norm(MIXD)       # where its mouth points to
MIXB = tuple(np.array(MIX) + MIXD * .60)    # middle of the mouth
YCELA = 2.0                                 # back wall of the cell
MESA = (0., .55, .84)                       # desk of the warden: middle, height of its top
PORTA = (-1.62, 2.36)                       # office door: middle x, y of its face
MACP = (-1.24, 2.28, 1.02)                  # its handle
BOLO = (.02, .34, .845)                     # the cake
