# dx_chhalla_medidas.py : numbers of the mountain station with a tunnel, of the wedding train and of the engine cab (numpy only)
from dx_chai_medidas import *
X2 = -4.3                                   # middle of the second line; it runs straight through the tunnel
YC0, YC1 = 24., 45.                         # the first line (x = 0) bends into the second one between these
YP = 56.                                    # tunnel mouth
YF = 13.                                    # end of the platform
def curva(y): t = np.clip((np.asarray(y, float) - YC0) / (YC1 - YC0), 0, 1); return X2 * t * t * t * (10 - 15 * t + 6 * t * t)
LW_ = 8.4                                   # open party wagon
def meio_f(): return -(LL + VAO + LW_ / 2)  # its middle behind the nose
def centro_b(k): return -(LL + VAO + LW_ + VAO + LC / 2 + k * PASSO)     # coaches behind it
ZW = 1.18                                   # floor of the party wagon
ZS = 1.18                                   # step plate on the nose of the engine: top, the driver sits on it
YS_ = .42                                   # its middle in front of the nose
BANCO = (.26, .44, ZS - .52)               # base of the sitting driver (engine coordinates)
JANC = (1.52, -1.62, 2.82)                  # middle of the side window of an engine
# cab (own set): floor z = 0, front window towards +y
CX, CY0, CY1, CH_ = 1.42, -2.05, .62, 2.45
ALV = (.42, .30, 1.02)                      # foot of the big lever on the desk
def ponta_l(u): a = .55 - 1.15 * u; return np.array([ALV[0], ALV[1] + .36 * math.sin(a), ALV[2] + .36 * math.cos(a)])     # grip; u = 0 pushed to the window .. 1 pulled
# cut-open hill (own set): track along x, lens at y < 0
BX_ = 9.5                                   # half length of the tunnel
def perfil(x): x = np.asarray(x, float); return np.where(np.abs(x) > BX_ + .55, -.62, -.6 + 21.5 * np.exp(-(np.abs(x) / 11.2) ** 4) + .5 * np.sin(x * .7) * np.exp(-(np.abs(x) / 9) ** 4))
