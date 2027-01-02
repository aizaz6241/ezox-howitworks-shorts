# dx_hammam_medidas.py : numbers of the island jail (numpy only: shared by the 3D world, the camera plan and the 2D people)
import math
import numpy as np
# ---- bath hall: lens at y < 0 looks to +y
YH = 3.1                                    # back wall
RT, HTB, ZAG = .56, .62, .50                # wooden tub: radius of the rim, height, water
TUBS = dict(a=(-.66, .30), b=(.98, 1.50), c=(-1.78, 1.80), d=(2.15, 2.30))
ZV, ZZ = 1.62, 1.12                         # red (hot) pipe, blue (cold) pipe
XN = (-2.05, -1.23, -.41, .41, 1.23)        # taps
CALD = (3.45, 2.55)                         # copper boiler
# ---- room of the jailer
YK = 2.70                                   # inner face of the back wall
XPD, WPD, HPD = 1.30, 1.02, 2.12            # door to the shore
CAMA = (-1.15, 1.62)                        # bed along x, head at the left
HC, LC, WC = .50, 2.05, .92                 # top of the mattress, length, width (same as cama_k)
REL = (.22, YK - .02, 2.28)                 # wall clock
MESA_K = (.34, 1.95)                        # little table beside the bed
BAU = (.10, .62)                            # trunk with the blue taps
# ---- shore at night: land y < YAG, sea y > YAG
YAG = 2.1; ZMAR = -.30
PEDRA = (-.30, 1.35, .46)                   # flat rock where the towel lies
YF = .30                                    # front of the jail over the sea (scene with the jump)
JANE = (0., YF, 5.10)                       # middle of the open window, 1.1 wide, 1.3 high
# ---- cell
YG = .30                                    # bars
