# livro_medidas.py : numbers of the night cabin (3D world, plan and 2D characters)
from aviao_medidas import *
YH = 1.2                                          # y of the hero's row (FILA(2))
KH = 2
LIV = (-.86, .80, .98)                            # middle of the spine of the big open book (F scene)
LW, LH = .20, .30                                 # width and height of one page
def pag(u, v, dz=0.):
    """point of the open book: u -1..1 (left to right for the reader), v 0..1 (bottom to top)"""
    import math
    a = abs(u); h = .030 * math.sin(math.pi * min(a * 1.15, 1)) + .010 * (1 - a) + dz; return (LIV[0] - u * LW, LIV[1] - .52 * (v - .5) * LH + .85 * h, LIV[2] + .85 * (v - .5) * LH + .52 * h)
