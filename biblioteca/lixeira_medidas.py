# lixeira_medidas.py : numbers shared by the 3D park and the 2D people
import math, numpy as np
BOCA_L = np.array([.42, 0., .98])     # middle of the dragon bin's mouth (bin axes: +x = front)
MURO_Y = 4.0                          # face of the wall with the hidden door (plaza axes)
PORTA = (1.15, 2.20)                  # hidden door: width, height. Hinge at x = -PORTA[0]/2, opens to +y
TX, TH = 3.1, 3.5                     # tunnel: half width, height
CANO = (1.55, 2.95, .27)              # trash pipe in the tunnel: x, z, radius
CART = dict(frente=((.20, -.30, .64), (.20, .30, .64)), tras=((-.72, -.30, .64), (-.72, .30, .64)))     # seats of the golf cart: x, y, z. Cart axes: x = front
def lix(p, rot, s, q=(0, 0, 0)): c, s_ = math.cos(rot), math.sin(rot); q = np.array(q, float) * s; return np.array(p, float) + [q[0] * c - q[1] * s_, q[0] * s_ + q[1] * c, q[2]]
