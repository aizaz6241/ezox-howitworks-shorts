# hotel_medidas.py : numbers of the hotel set shared by 3D and 2D (metres). Corridor: lens looks to +y, dead end with the flower wall at y = 0
import math
import numpy as np
CX, CH = 1.70, 3.0                 # corridor: half width, height
PX0, PL, PH, PE = -1.32, 2.64, 2.62, .62      # secret door: hinge x, width, height, thickness
def leaf(u, v, z, a):
    """point of the secret door in the world: u along the wall from the hinge, v into the wall (0 = wallpaper), a = opening angle"""
    c, s = math.cos(a), math.sin(a); return (PX0 + u * c + v * s, -u * s + v * c, z)
def borda_rot(a): return math.pi / 2 - a    # direction of the text on the thick edge
