# mundo_y.py : places shared by the 3D world and the 2D people (numpy only)
def y_G3(q): return 1.0 + (q - 824) * .060
def y_G4(q): return 2.55 + max(0, q - 868) * .050
def zc_G4(y): return 0. if y < 1.0 else -(y - 1.0) * .62
def esc_xz(s):
    """zigzag stairs of G5: walked metres -> (x, z, direction)"""
    L_ = 4.2; k = int(s // L_); u = s / L_ - k; d = 1 if k % 2 == 0 else -1; return (-1.65 + 3.3 * u) * d, -(k + u) * 2.55, d
