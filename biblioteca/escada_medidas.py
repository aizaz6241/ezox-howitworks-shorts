# escada_medidas.py : sizes of the escalator and the mall, shared by the 3D world, the camera plan and the 2D people (metres). The escalator runs along +y and goes up away from the lens
import math
AH = 4.2                          # height of the upper floor
Y0, SL = 1.0, .577                # where the slope starts, slope (30 degrees)
Y1 = Y0 + AH / SL                 # where it ends
LM, PAS = .495, .40               # half width of a step, step depth
SAIA = .520                       # inner face of the skirt panel (the gap is SAIA - LM)
YB, YT = 0., Y1 + 1.0             # bottom and top comb plates
CORR = .98                        # handrail over the step line
VEL = .0135                       # metres of y per frame
ESTANDE = (-1.55, YT + 4.3)        # shoe shine stand on the upper floor
BOT = (.60, -.50, .56)            # red button at the bottom (faces -y)
BOT2 = (-.60, YT + .50, AH + .56) # red button at the top (faces +y)
def _sp(t): return t if t > 30 else 0. if t < -30 else math.log1p(math.exp(t))
def zl(y):
    """height of the step line at y"""
    k = .16; return min(AH, SL * k * (_sp((y - Y0) / k) - _sp((y - Y1) / k)))
def degrau(i, s=0.):
    """centre of the tread of step i when the escalator has moved s metres"""
    y = i * PAS + s; return y, zl(y)
def ponto(i, s, x=0., dy=0.): y, z = degrau(i, s); return (x, y + dy, z)
