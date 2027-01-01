# numbers of the helicopter story (safe in Blender, camera plan and 2D). Helicopter coordinates: nose towards -y, x = the viewer's right when we look at its nose, z = 0 under the skids
import math, numpy as np
from mov import lisa
ZF = .62                                    # cabin floor
PIL = (-.56, .10, .47)                       # where the pilot sits (feet point of the actor)
SET = (.57, .10, .47)                        # where the seth sits
BOT = (.0, -.60, 2.06)                      # middle of the big red engine button on the ceiling panel
PHI = (-1.08, -.74, 1.48)                    # hub of the pinwheel on the pilot's side of the nose
RPH = .255                                  # its radius
TETO = 2.56                                 # roof
ROT = (0., .42, 3.06)                       # rotor hub
RR = 4.6                                    # length of a blade
def ponta_lev(u):
    """grip of the collective lever: u = 1 up (flying) .. 0 pushed down"""
    a = math.radians(4 + 40 * u); return (.0, .36 - .88 * math.cos(a), 1.06 + .88 * math.sin(a))
CIC = (-.56, -.50, 1.24)                    # grip of the stick in front of the pilot
CAPO = (-.575, .78, 1.86, .98, 1.72)        # cream engine cover: x of its left side, y from .. to, z from .. to (tally marks are on it)
def Re(r):
    """rotation matrix of blender euler XYZ"""
    a, b, c = r; X = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]]); Y = np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]]); Z = np.array([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]]); return Z @ Y @ X
def no_h(pose, p):
    """helicopter point -> world. pose = (place, euler)"""
    return np.array(pose[0], float) + Re(pose[1]) @ np.array(p, float)
