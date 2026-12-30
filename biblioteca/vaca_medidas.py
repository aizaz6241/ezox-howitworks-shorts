# vaca_medidas.py : numbers shared by the 3D world and the 2D people of the magnetic cow (numpy only)
import math
import numpy as np
# the stomach cut open: hollow with a honeycomb wall, x to the right, z up, front face at y = 0
CB = (-.35, 1.35); CC = (.66, 2.95)               # middle of the stomach, middle of the heart's room
def rb(a): return 1.16 + .10 * np.sin(2 * a + .9) + .06 * np.sin(3 * a + 2.)
def rc(a): return .70 + .04 * np.sin(2 * a + 1.)
CHAO_B = CB[1] - .92                                # where things come to rest in the stomach
# hills of the moor
def colina(X, Y): r = np.hypot(X, Y - 3.); k = np.clip((r - 7.) / 14., 0, 1); return k * (.9 * np.sin(X * .16 + 1.2) * np.cos(Y * .11) + .45 * np.sin(X * .31 + Y * .19) + .55) + 26 * np.clip((r - 60) / 200., 0, 1) ** 1.3 * (1 + .45 * np.sin(X * .030 + 2) * np.cos(Y * .017))
# sunset ridge: height along x at y = YR
YR = 15.
def crista(x): return 1.15 + .42 * np.sin(np.asarray(x, float) * .16 + .6) + .13 * np.sin(np.asarray(x, float) * .47)
