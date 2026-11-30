"""Reusable ink kit: every line is a filled variable-width polygon (no SVG stroke)."""
import math, random, subprocess, os
import numpy as np

INK = "#170b08"; FINE = "#4d140a"
# Locked palette (5 colours) + one shade/light per colour
COB = "#2c4aa8"; COBD = "#1b2c6b"           # blue
SK = "#ec7b62"; SKD = "#c25445"; SKL = "#f6a089"  # warm skin (whole cast) / night-lit surfaces
LIL = "#e2d3ef"; LILD = "#b9a6d6"           # pale lilac
GOLD = "#e3a93b"; RED = "#b02e26"           # accents


def catmull(pts, closed=False, step=6.0):
    P = np.asarray(pts, float)
    if len(P) < 2:
        return P
    if closed:
        P = np.vstack([P[-1], P, P[0], P[1]])
    else:
        P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        m = max(2, int(np.linalg.norm(p2 - p1) / step))
        for t in np.linspace(0, 1, m, endpoint=False):
            t2, t3 = t * t, t * t * t
            out.append(0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    if not closed:
        out.append(P[-2])
    return np.array(out)


def _d(poly):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in poly) + " Z"


def path(poly, color, op=1.0, extra=""):
    o = f' fill-opacity="{op:.2f}"' if op < 1 else ""
    return f'<path d="{_d(poly)}" fill="{color}"{o} {extra}/>'


def stroke(pts, w, seed, color=INK, taper=40, wob=1.2, press=0.35, op=1.0):
    """Dip-pen stroke: Catmull-Rom centreline, pressure swell, pointed ends, slight wobble."""
    rng = random.Random(seed)
    C = catmull(pts)
    if len(C) < 3:
        return ""
    d = np.diff(C, axis=0)
    L = np.r_[0, np.cumsum(np.hypot(d[:, 0], d[:, 1]))]
    tot = L[-1]
    if tot < 2:
        return ""
    tang = np.gradient(C, axis=0)
    tang /= np.linalg.norm(tang, axis=1)[:, None] + 1e-9
    nrm = np.stack([-tang[:, 1], tang[:, 0]], 1)
    ph = [rng.uniform(0, 6.28) for _ in range(4)]
    fr = [rng.uniform(0.6, 1.6) for _ in range(4)]
    wobv = wob * (0.6 * np.sin(L * 0.02 * fr[0] + ph[0]) + 0.4 * np.sin(L * 0.06 * fr[1] + ph[1]))
    pr = 1 + press * (0.6 * np.sin(L * 0.015 * fr[2] + ph[2]) + 0.4 * np.sin(L * 0.045 * fr[3] + ph[3]))
    ta = min(0.5, taper / tot)
    t = L / tot
    env = np.clip(np.minimum(t / ta, (1 - t) / ta), 0, 1) ** 0.55
    wid = np.maximum(w * env * pr / 2, 0.15)
    Cw = C + nrm * wobv[:, None]
    poly = np.vstack([Cw + nrm * wid[:, None], (Cw - nrm * wid[:, None])[::-1]])
    return path(poly, color, op)


def outline(pts, w, seed, color=INK, parts=3, wob=1.2):
    """Closed contour drawn as a few overlapping tapered pen strokes."""
    if SHARP[0] and len(pts) <= 8:
        out = []
        P = list(pts)
        for i in range(len(P)):
            a, b = np.array(P[i], float), np.array(P[(i + 1) % len(P)], float)
            d = b - a
            ext = d / (np.linalg.norm(d) + 1e-9) * min(6, w)
            out.append(stroke([a - ext, a + d * 0.5, b + ext], w, seed * 17 + i, color, taper=min(24, np.linalg.norm(d) * 0.3), wob=wob * 0.7))
        return "".join(out)
    C = catmull(pts, closed=True, step=10)
    n = len(C)
    out = []
    rng = random.Random(seed)
    starts = sorted(rng.uniform(0, 1) for _ in range(1)) or [0]
    off = int(starts[0] * n)
    C = np.roll(C, -off, axis=0)
    C = np.vstack([C, C[:2]])
    for k in range(parts):
        a = int(k * n / parts) - 2
        b = int((k + 1) * n / parts) + 3
        idx = [i % len(C) for i in range(max(a, 0), min(b, len(C)))]
        seg = C[idx][::2]
        if len(seg) >= 2:
            out.append(stroke(seg, w, seed * 31 + k, color, taper=min(30, 0.25 * w * 6), wob=wob))
    return "".join(out)


SHARP = [False]  # sets switch this on: hard corners for architecture & paper


def linear(pts, closed=True, step=8):
    P = np.asarray(pts, float)
    if closed:
        P = np.vstack([P, P[:1]])
    out = []
    for a, b in zip(P[:-1], P[1:]):
        m = max(1, int(np.linalg.norm(b - a) / step))
        for t in np.linspace(0, 1, m, endpoint=False):
            out.append(a + (b - a) * t)
    return np.array(out)


def jitter_poly(pts, seed, amt=1.5):
    rng = random.Random(seed)
    C = linear(pts) if (SHARP[0] and len(pts) <= 8) else catmull(pts, closed=True, step=8)
    ph = rng.uniform(0, 6.28)
    k = np.arange(len(C))
    C = C + np.stack([np.sin(k * 0.7 + ph), np.cos(k * 0.9 + ph * 1.3)], 1) * amt
    return C


def fill(pts, color, seed, op=1.0, jit=1.2, extra=""):
    return path(jitter_poly(pts, seed, jit), color, op, extra)


def shape(pts, color, seed, w=8, line=INK, parts=3):
    return fill(pts, color, seed) + (outline(pts, w, seed, line, parts) if w else "")


def ellipse_pts(cx, cy, rx, ry, n=14, rot=0.0, seed=0, lump=0.0):
    rng = random.Random(seed)
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        r = 1 + lump * rng.uniform(-1, 1)
        x, y = rx * r * math.cos(a), ry * r * math.sin(a)
        c, s = math.cos(rot), math.sin(rot)
        out.append((cx + x * c - y * s, cy + x * s + y * c))
    return out


def dot(cx, cy, r, color=INK, seed=0, op=1.0):
    return fill(ellipse_pts(cx, cy, r, r * 0.85, 8, seed=seed, lump=0.15), color, seed, op, jit=0.2)


def tick(x, y, ang, ln, w, seed, color=INK, op=1.0):
    dx, dy = math.cos(ang) * ln / 2, math.sin(ang) * ln / 2
    return stroke([(x - dx, y - dy), (x + dx, y + dy)], w, seed, color, taper=ln * 0.45, wob=0.2, op=op)


def scatter_ticks(seed, region, n, ln, w, ang, color=INK, op=1.0, jit_ang=0.4):
    """region = (x0,y0,x1,y1) or callable(rng)->(x,y)"""
    rng = random.Random(seed)
    out = []
    for i in range(n):
        if callable(region):
            x, y = region(rng)
        else:
            x, y = rng.uniform(region[0], region[2]), rng.uniform(region[1], region[3])
        out.append(tick(x, y, ang + rng.uniform(-jit_ang, jit_ang), ln * rng.uniform(0.6, 1.2), w, seed * 977 + i, color, op))
    return "".join(out)


def scatter_dots(seed, region, n, r, color=INK, op=1.0):
    rng = random.Random(seed)
    out = []
    for i in range(n):
        if callable(region):
            x, y = region(rng)
        else:
            x, y = rng.uniform(region[0], region[2]), rng.uniform(region[1], region[3])
        out.append(dot(x, y, r * rng.uniform(0.6, 1.2), color, seed * 13 + i, op))
    return "".join(out)


def in_poly(pts):
    from matplotlib.path import Path as MP
    return MP(np.asarray(pts))


def region_sampler(pts):
    """Return sampler(rng)->(x,y) uniformly inside polygon pts."""
    P = np.asarray(pts, float)
    mp = in_poly(P)
    x0, y0 = P.min(0); x1, y1 = P.max(0)

    def s(rng):
        for _ in range(200):
            x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
            if mp.contains_point((x, y)):
                return x, y
        return (x0 + x1) / 2, (y0 + y1) / 2
    return s


_cid = [0]


def clipped(pts, inner, seed=0):
    _cid[0] += 1
    cid = f"c{_cid[0]}"
    return (f'<clipPath id="{cid}"><path d="{_d(jitter_poly(pts, seed, 1.2))}"/></clipPath>'
            f'<g clip-path="url(#{cid})">{inner}</g>')


def svg(w, h, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<defs>{defs}</defs>{body}</svg>')


def raster(svgtxt, out_png, zoom=1.0):
    tmp = out_png[:-4] + ".svg"
    with open(tmp, "w") as f:
        f.write(svgtxt)
    subprocess.run(["rsvg-convert", "-z", str(zoom), "-o", out_png, tmp], check=True)
    return out_png


def blur_def(id_, sd):
    return f'<filter id="{id_}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{sd}"/></filter>'
