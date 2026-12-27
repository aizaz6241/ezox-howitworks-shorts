# caneta_medidas.py : numbers of the exam hall, the school grounds, the hospital room and the giant pen cap (safe for plano, 3D and 2D)
import math
MX, MY = 1.62, 1.95                                    # distance between desks (columns, rows)
ZM = .72                                               # height of a desk top
def mesa(i, j): return ((i - 2) * MX, j * MY)          # centre of desk (column 0..4, row 0..4); the pupil sits behind it (+y) and looks to -y
def cad(i, j): x, y = mesa(i, j); return (x, y + .50)
X0, X1, Y0, Y1, HS = -5.2, 5.2, -7.6, 11.4, 4.9        # inside of the hall; blackboard on y = Y0, double door on y = Y1
JY = (-5.6, -2.6, .4, 3.4, 6.4, 9.4); JW, JZ0, JZ1 = 1.9, 1.05, 3.9    # windows in the left wall
PX, PW, PH = MX / 2, 1.9, 2.75                         # double door: centre x, width, height
LX, LZ, LW, LH = 0., 1.95, 5.2, 1.9                    # blackboard: centre x, centre z, width, height
# hospital: bed along y, pillow at the back wall
CAM = (0., 1.55, .66)                                  # where the patient sits (x, y, top of the mattress)
TELA = (-1.32, 1.20, 1.62, 1.02, .80)                  # screen centre x, y, z, width, height
TROT = .34                                             # turn of the screen towards the lens
def tela(u, v):
    """point of the screen, u and v from -1 to 1"""
    x, y, z, w, h = TELA; return (x + math.cos(TROT) * u * w / 2, y + math.sin(TROT) * u * w / 2 - .03, z + v * h / 2)
# school grounds
RUA_Y, ESC_Y = 16.5, 27.                               # middle of the street, front of the school
JF = [(x, z) for z in (2.2, 5.6) for x in (-10.5, -7.5, -4.5, 4.5, 7.5, 10.5)]      # windows of the school front
ABF = (-4.5, 5.6)                                      # the open one (exam hall)
HX = 13.0                                              # hospital road sign on the far side of the street
