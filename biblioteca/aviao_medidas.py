# aviao_medidas.py : numbers of the big plane (numpy free, for the 3D world, the plan and the 2D characters)
# Cabin axes: y = along the aisle (nose = -y, tail = +y), x = 0 middle of the left aisle, z = 0 cabin floor. Passengers look towards -y
FILA = lambda k: 3.2 - 1.0 * k                    # y of seat row k (0 = last row)
XA, XB = -.86, -1.60                              # left block: aisle seat, window seat
XC = (.86, 1.60, 2.34, 3.08)                      # middle block
MEIO = 1.97                                       # middle of the plane
YP = 4.55                                         # back wall with the closet door
SENTA = .34                                       # base height of a sitting actor (U = .56, no legs)
ZL = 2.62                                         # floor of the hidden bedroom
CAMAS = [(2.95 - 1.9 * i, z) for z in (2.98, 4.02) for i in range(4)]   # eight beds: (y, height of the mattress)
CX, CZ, RF = 1.97, 1.1, 4.5                       # fuselage: middle and radius
