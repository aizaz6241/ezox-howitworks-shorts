# numbers of the apple farm (safe in Blender and in 2D). z = 0 is the ground, the house looks towards -y, the orchard lies left of it and behind
import math, numpy as np
HC = (2.95, 8.6)                            # middle of the house front (x, y of the front wall)
HW, HD, HH = 7.0, 5.0, 3.0                  # width, depth, height of its walls
DX = -1.35                                  # door, counted from HC
JX = 1.95                                   # her bedroom window, counted from HC
FT = (4.25, 5.6)                            # her favorite tree, the only brown one
HT = (-.95, .25)                            # the tree he paints in the first and last picture
HTR = 1.18                                  # height of a trunk up to the fork
PINT = 1.12                                 # how high the paint goes
FILA = [(-3.9, 1.0), (-1.9, 3.9), (-4.6, 4.3), (-7.4, 2.4), (-2.3, 7.4), (-5.2, 8.0), (-8.2, 6.0), (-2.9, 11.2), (-5.9, 11.8), (-9.2, 9.9), (-3.4, 15.2), (-6.6, 15.9), (-10.1, 14.2), (-3.9, 19.6), (-7.3, 20.4), (-11.3, 18.9), (-4.5, 24.5), (-8.3, 25.2), (-12.6, 24.)]   # the other trees
def raio_t(z): return .165 + .13 * math.exp(-max(z, 0) / .13) + .03 * max(0, (z - .8) / .4) ** 2     # radius of a trunk
# neighbor's farm: his dark trees x < XF, fence at x = XF, our white trees x > XF
XF = .95
VIZ = [(-1.15, 1.7), (-3.5, 2.6), (-2.1, 5.2), (-4.9, 6.0), (-.6, 8.2), (-3.2, 9.0), (-6.4, 10.2), (-1.3, 12.5), (-4.6, 13.6)]
NOS = [(2.20, 1.9), (4.3, 3.2), (2.9, 5.2), (4.7, 7.2), (2.9, 9.2), (5.6, 11.0), (3.2, 13.4), (7.2, 7.0), (7.4, 13.)]
