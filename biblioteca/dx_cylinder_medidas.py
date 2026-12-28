# dx_cylinder_medidas.py : numbers of the gas cylinder, kitchen, cinema, alley and workshop (numpy only: shared by the 3D world, the camera plan and the 2D people)
import math
import numpy as np
RC, HC = .218, .82                     # radius and height of the gas cylinder
ZPL, WPL, HPL_ = .700, .34, .19        # middle height, width and height of its code plate; the plate looks towards -y at YPL
YPL = -.165
STOVE = (1.30, 2.02, .92)              # middle of the stove on the kitchen counter
BOCAS = (-.24, .24)                    # its two burners (x)
PORTA = (-2.25, 2.4)                   # kitchen door (x, y) to the yard
FOTO = (-1.05, 2.335, 2.02); FOTO_W = .56     # framed photo on the kitchen wall (centre, width of the picture; height = width * 16 / 9)
DXC, DYC, DZC = .74, 1.06, .27         # cinema: seat pitch, row pitch, step
CASA = dict(porta=.55, placa=(-.46, -.10, 1.86), sino=(-.18, -.10, 1.30))   # house at the end of the alley (its front lies at y = 0)
TANQ = (0., 1.0, .75)                  # glass test tank: middle x, y, floor of the water
BANC = (0., 1.15, .80)                 # bench with the four cylinders: middle, top height
XB4 = (-1.14, -.38, .38, 1.14)         # their places
CALP = (.35, 2.86, 1.72); CALW, CALH = 1.10, 1.30    # big wall calendar of the workshop (centre, size)
