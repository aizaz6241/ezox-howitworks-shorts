# cidade_medidas.py : numbers shared by the 3D underground city and the 2D people (numpy only)
import math
PISO = 3.0            # height of one floor of the cut-open city
NF = 18               # floors
YF = .0               # y of the cut face
def zp(k): return -PISO * (k + 1) + .34      # height of the ground of floor k (0 = first floor under the yard)
# cells of the cut-open city: (x0, x1, kind) from left to right, for every floor. The shaft is the column 2.75..3.85
POCO = (2.45, 3.45)
TIPOS = ('jarros', 'cama', 'prensa', 'graos', 'mesa', 'vinho')
ALVO = {3: 'cozinha', 4: 'estabulo', 5: 'igreja', 6: 'escola'}
def celas(k, muitas=True):
    s = (k * 37 % 11) / 11.; e1, e2 = -2.45 - 4.2 - s * .8, -2.45 - 8.4 - s * 1.3; d1, d2 = POCO[1] + 4.3 + s, POCO[1] + 8.6 + s * .7
    L = [(-2.45, 2.45, ALVO.get(k, TIPOS[(k * 5 + 1) % 6])), (e1, -2.45, TIPOS[(k * 3 + 2) % 6]), (e2, e1, TIPOS[(k + 4) % 6]), (POCO[1], d1, TIPOS[(k * 2 + 3) % 6]), (d1, d2, TIPOS[(k * 4 + 5) % 6])]
    if muitas: L += [(e2 - 4.3, e2, TIPOS[(k * 5 + 3) % 6]), (e2 - 8.4 - s, e2 - 4.3, TIPOS[(k * 2 + 1) % 6]), (d2, d2 + 4.3, TIPOS[(k * 3 + 4) % 6]), (d2 + 4.3, d2 + 8.4 + s, TIPOS[(k + 2) % 6])]
    return L
# basement: back wall at YB, hole centred on x = HX
YB = 2.6; HX = 0.
def furo(z):
    """half width of the hole at height z (0 = closed)"""
    return .32 if z < .28 else .30 if z < .54 else .20 if z < .80 else 0.
