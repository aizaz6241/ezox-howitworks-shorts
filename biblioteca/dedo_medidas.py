# dedo_medidas.py : numbers of the single-aisle plane with big windows (numpy free: 3D world, plan and 2D characters)
# y = along the aisle, passengers look towards -y; x = 0 aisle; side s = -1 left wall, +1 right wall
FIL = lambda k: 3.2 - 1.0 * k                     # y of seat row k
XC1, XJ1 = .86, 1.60                              # aisle seat, window seat (times s)
XP = 2.135                                        # wall at the windows
JY = lambda k: FIL(k) - .36                       # middle of the window of row k
JZ, JRY, JRZ = 1.24, .235, .325                   # window: height of its middle, half width, half height
FZ = JZ - .185                                    # height of the tiny hole
FURO = lambda k, s=-1, d=.0: (s * (XP - .012 - d), JY(k), FZ)     # the hole of row k; d = distance from the glass into the cabin
RFU = 2.36                                        # radius of the outside skin (axis x = 0, z = 1.1)
# the giant cut window: panes stand across x (cabin = -x, sky = +x)
VZ, VA, VB = 1.28, .66, .88                       # middle, half width (y), half height (z)
VX = (1.02, .18, -.66)                            # x of the outside, middle and cover pane when they are apart
VF = VZ - .42                                     # height of the hole in the middle pane
