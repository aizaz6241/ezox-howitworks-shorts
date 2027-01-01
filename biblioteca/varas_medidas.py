# varas_medidas.py : numbers of the hot space station, its umbrella made of fishing rods, and the rooms (numpy only)
import math
import numpy as np
RE = 1.65                       # radius of the station (its axis runs along x, the sunny side is +z)
HAT = (0., 0., RE)              # the little hatch on the sunny side
MASTRO = 3.7                    # length of the mast when it is all out
RU = 3.5                        # length of a fishing rod
NP = 22                         # points along a rod
def costela(ab, i):
    """path of rod i (0..3) seen from the top of the mast, NP points. ab = 0 folded down along the mast .. 1 open (may overshoot)"""
    az = math.pi / 4 + i * math.pi / 2; f0 = math.radians(2.2 + 97.8 * ab); dobra = math.radians(2.2 + 41.8 * max(0., ab)); s = np.linspace(0, 1, NP); f = f0 - dobra * s ** 1.4; d = RU / (NP - 1); r = .09 + np.r_[0, np.cumsum(np.sin(f[:-1]) * d)]; z = np.r_[0, np.cumsum(-np.cos(f[:-1]) * d)]
    return np.c_[r * math.cos(az), r * math.sin(az), z]
TELA = (0., 4.52, 2.55, 4.4, 2.5)    # big screen in the control room: x, y, z of its middle, width, height
MESA_O = (0., 1.30, .84)             # work table: middle, height of its top
MOCK = (1.18, 1.55, 1.42)            # the little hatch in the wall of the workshop (front at y)
TETO = 3.05                          # ceiling inside the station
HATD = (0., 1.55, TETO)              # the hatch seen from inside
