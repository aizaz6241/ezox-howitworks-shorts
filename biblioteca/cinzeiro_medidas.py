# cinzeiro_medidas.py : numbers of the airplane bathroom and the airfield (numpy free: 3D world, plan and 2D characters)
# the bathroom door stands in the wall y = 0, the lens looks to +y; people stand at y < 0
CIN = (.0, -.075, 1.13)                           # middle of the ashtray on the door
SIN = (.0, -.045, 1.56)                           # middle of the no smoking sign
RS = .150                                         # its radius
# inside the bathroom (front wall taken away, the lens stands at y < 0)
XV, YV, ZV = -.36, .62, .46                       # lid of the toilet (seat)
XB, YB = .52, .50                                 # cabinet with the trash bin: middle of its front
ABA = (XB, YB - .02, .735)                        # flap of the trash
BIN = (XB, YB + .24, .10, .235, .60)              # bin: x, y, floor, half width, top
# airfield
SV = .42                                          # scale of the big plane
ZR = -6.60                                        # ground under the plane in its own metres
