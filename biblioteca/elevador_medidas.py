# elevador_medidas.py : sizes shared by the 3D elevator, the camera plan and the 2D people (metres)
ANDAR = 3.0                        # floor to floor
LX, FY, ALT = 1.05, 1.70, 2.40     # car: half width, depth (doors at the back, y = FY), height. The front (y = 0) is cut away
XE, XD, YB = -2.55, 1.34, 2.0      # shaft: left wall, right wall, back wall
XP, YP2, HP = -1.85, .85, 2.5      # iron block: x, y, height
XS0, XS1, YS = -7.7, 6.5, 3.25     # rooms: outer ends, depth
NAND = 22                          # floors 0 (ground) .. 21
TETO = 66.                         # under side of the roof slab
RODA = (-.925, .85, 1.55); RR = .925   # big wheel in the machine room (local)
PAINEL = (.79, FY - .05, 1.28)     # button panel
BOT_G = (.79, FY - .10, .93)       # the G button
VISOR = (0., FY - .10, 2.20)       # floor number over the doors
