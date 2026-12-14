"""EZOXIFY 3D Toon engine — builds ONE shot in Blender (bpy) from a JSON spec and renders its frames.

    python3 scene3d.py <shot.json> <out_dir> <n_frames> [--fps 12] [--still]

Style: soft "armchair documentary" 3D — chibi characters (big round head, tiny dot eyes, no mouth), matte clay
materials, moody two-tone lighting, slow camera that never stops. Everything is built from primitives, so no
assets are needed. Spec format: see toon3d/README3D.md.
"""
import json, math, random, sys
import bpy
from mathutils import Vector, Euler

# ------------------------------------------------------------------ args
spec = json.load(open(sys.argv[1]))
OUT = sys.argv[2]
NF = max(1, int(sys.argv[3]))
FPS = int(sys.argv[sys.argv.index("--fps") + 1]) if "--fps" in sys.argv else 12
STILL = "--still" in sys.argv
RES = spec.get("res", [486, 864])
SAMPLES = spec.get("samples", 10)
rnd = random.Random(spec.get("seed", 7))

bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene
COL = scn.collection

# ------------------------------------------------------------------ materials
_mats = {}
PIECES = {}   # filled from toon3d/pieces/*.py before the set is built
def hexrgb(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x ** 2.2 for x in c)          # sRGB -> linear

def M(color, rough=0.65, metal=0.0, emit=0.0, alpha=1.0):
    key = (color, rough, metal, emit, alpha)
    if key in _mats:
        return _mats[key]
    m = bpy.data.materials.new(str(key))
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    rgb = hexrgb(color) if isinstance(color, str) else color
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*rgb, 1)
        b.inputs["Emission Strength"].default_value = emit
    if alpha < 1:
        b.inputs["Alpha"].default_value = alpha
    _mats[key] = m
    return m

# ------------------------------------------------------------------ geometry helpers
def _finish(o, m, smooth=True, sub=0, bevel=0.0, parent=None):
    if smooth:
        for p in o.data.polygons:
            p.use_smooth = True
    if bevel:
        bv = o.modifiers.new("bev", "BEVEL"); bv.width = bevel; bv.segments = 3
    if sub:
        sd = o.modifiers.new("sub", "SUBSURF"); sd.levels = sub; sd.render_levels = sub
    if m:
        o.data.materials.append(m)
    if parent:
        o.parent = parent
    return o

def box(loc, size, m, bevel=0.0, rot=(0, 0, 0), parent=None, sub=0):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.object
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    bpy.ops.object.transform_apply(scale=True)
    return _finish(o, m, smooth=bool(sub), sub=sub, bevel=bevel, parent=parent)

def ball(loc, r, m, scale=(1, 1, 1), parent=None, seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=seg, ring_count=seg // 2)
    o = bpy.context.object; o.scale = scale
    return _finish(o, m, parent=parent)

def cyl(loc, r, depth, m, rot=(0, 0, 0), parent=None, verts=24, r2=None):
    if r2 is None:
        bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, rotation=rot, vertices=verts)
    else:
        bpy.ops.mesh.primitive_cone_add(radius1=r, radius2=r2, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object
    return _finish(o, m, parent=parent)

def capsule_down(parent, length, r, m, top=(0, 0, 0)):
    """limb hanging down from a pivot: cylinder + end balls, parented to pivot"""
    x, y, z = top
    cyl((x, y, z - length / 2), r, length, m, parent=parent)
    ball((x, y, z), r, m, parent=parent, seg=16)
    ball((x, y, z - length), r, m, parent=parent, seg=16)

def empty(name, loc=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None)
    e.location = loc
    COL.objects.link(e)
    if parent:
        e.parent = parent
    return e

def plane(loc, size, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.scale = (size[0], size[1], 1)
    return _finish(o, m, smooth=False)

def light(kind, loc, energy, color, size=0.5, rot=(0, 0, 0), aim=None):
    d = bpy.data.lights.new(kind, kind)
    d.energy = energy; d.color = hexrgb(color) if isinstance(color, str) else color
    if kind == "AREA":
        d.size = size
    elif kind in ("POINT", "SPOT"):
        d.shadow_soft_size = size
    elif kind == "SUN":
        d.angle = math.radians(size)
    o = bpy.data.objects.new(kind, d); o.location = loc; o.rotation_euler = rot
    COL.objects.link(o)
    if aim is not None:
        o.rotation_euler = (Vector(aim) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return o

# ------------------------------------------------------------------ props
def prop(kind, pos=(0, 0, 0), scale=1.0, rot=0.0, color=None, opts=None):
    if kind in PIECES:      # a library piece from toon3d/pieces/*.py (see PIECES.md)
        root = empty("piece_" + kind, pos)
        root.rotation_euler[2] = math.radians(rot)
        root.scale = (scale, scale, scale)
        PIECES[kind](root, dict(opts or {}, color=color) if color else dict(opts or {}))
        return root
    root = empty("prop_" + kind, pos)
    root.rotation_euler[2] = math.radians(rot)
    root.scale = (scale, scale, scale)
    c = color
    P = root
    if kind == "table":
        box((0, 0, 0.73), (1.2, 0.7, 0.05), M(c or "#6b4226", 0.45), bevel=0.01, parent=P)
        for sx in (-0.55, 0.55):
            for sy in (-0.3, 0.3):
                box((sx, sy, 0.36), (0.05, 0.05, 0.72), M("#4a2e1a"), parent=P)
    elif kind == "chair":
        box((0, 0, 0.45), (0.45, 0.45, 0.05), M(c or "#7a4b2a", 0.5), bevel=0.01, parent=P)
        box((0, 0.21, 0.75), (0.45, 0.04, 0.6), M(c or "#7a4b2a", 0.5), bevel=0.01, parent=P)
        for sx in (-0.2, 0.2):
            for sy in (-0.2, 0.2):
                box((sx, sy, 0.22), (0.04, 0.04, 0.44), M("#4a2e1a"), parent=P)
    elif kind == "laptop":
        box((0, 0, 0.008), (0.34, 0.24, 0.016), M("#3a3d44", 0.35, 0.7), bevel=0.004, parent=P)
        box((0, 0.12, 0.12), (0.34, 0.012, 0.23), M("#3a3d44", 0.35, 0.7), bevel=0.004, rot=(math.radians(-12), 0, 0), parent=P)
        plane((0, 0.112, 0.12), (0.31, 0.2), M(c or "#46f0c8", emit=4.0), rot=(math.radians(90 - 12) + math.pi, 0, 0)).parent = P
    elif kind == "book":
        box((0, 0, 0.02), (0.22, 0.3, 0.04), M(c or "#9b2c2c", 0.7), bevel=0.004, parent=P)
        box((0.005, 0, 0.02), (0.21, 0.29, 0.032), M("#f3ead8", 0.8), parent=P)
    elif kind == "letter":
        box((0, 0, 0.003), (0.24, 0.16, 0.006), M(c or "#f4ecd8", 0.8), parent=P)
        box((0, -0.02, 0.007), (0.05, 0.05, 0.004), M("#b3262b", 0.5), parent=P)
    elif kind == "coins":
        for i in range(6):
            cyl((rnd.uniform(-0.01, 0.01), rnd.uniform(-0.01, 0.01), 0.012 + i * 0.022), 0.06, 0.02, M("#e8b730", 0.3, 0.9), parent=P)
    elif kind == "money":
        for i in range(4):
            box((0, 0, 0.015 + i * 0.03), (0.3, 0.15, 0.028), M("#5f9e5a", 0.7), bevel=0.003, parent=P)
            box((0, 0, 0.015 + i * 0.03), (0.06, 0.151, 0.03), M("#e9e1c6", 0.7), parent=P)
    elif kind == "gift":
        box((0, 0, 0.15), (0.3, 0.3, 0.3), M(c or "#d8436a", 0.5), bevel=0.01, parent=P)
        box((0, 0, 0.15), (0.31, 0.06, 0.31), M("#ffd34d", 0.4), parent=P)
        box((0, 0, 0.15), (0.06, 0.31, 0.31), M("#ffd34d", 0.4), parent=P)
        ball((0, 0, 0.32), 0.05, M("#ffd34d", 0.4), scale=(1.6, 0.6, 0.8), parent=P)
    elif kind == "crate":
        box((0, 0, 0.25), (0.5, 0.5, 0.5), M(c or "#a8783f", 0.7), bevel=0.015, parent=P)
    elif kind == "tree":
        cyl((0, 0, 0.8), 0.12, 1.6, M("#5b3a22", 0.9), parent=P, r2=0.08)
        g = c or "#4f8a3c"
        for (x, y, z, r) in [(0, 0, 1.9, 0.6), (0.35, 0.1, 1.65, 0.42), (-0.35, -0.1, 1.7, 0.45), (0.05, 0.2, 2.3, 0.4)]:
            ball((x, y, z), r, M(g, 0.8), parent=P)
    elif kind == "pine":
        cyl((0, 0, 0.3), 0.08, 0.6, M("#5b3a22", 0.9), parent=P)
        for i, (z, r) in enumerate([(0.9, 0.55), (1.4, 0.42), (1.85, 0.28)]):
            cyl((0, 0, z), r, 0.7, M(c or "#2f6b45", 0.8), parent=P, r2=0.02)
    elif kind == "bush":
        for (x, y, r) in [(0, 0, 0.32), (0.3, 0.05, 0.25), (-0.28, 0.0, 0.26)]:
            ball((x, y, r * 0.8), r, M(c or "#4f8a3c", 0.85), parent=P)
    elif kind == "flower":
        cyl((0, 0, 0.15), 0.008, 0.3, M("#3f7a33"), parent=P)
        for k in range(6):
            a = k * math.pi / 3
            ball((0.035 * math.cos(a), 0.035 * math.sin(a), 0.31), 0.025, M(c or "#ff7fa8", 0.5), parent=P, seg=12)
        ball((0, 0, 0.31), 0.022, M("#ffd34d", 0.5), parent=P, seg=12)
    elif kind == "lamp":
        cyl((0, 0, 0.01), 0.07, 0.02, M("#333", 0.4, 0.8), parent=P)
        cyl((0, 0, 0.18), 0.008, 0.34, M("#333", 0.4, 0.8), parent=P)
        cyl((0, 0, 0.36), 0.09, 0.1, M(c or "#f2c46d", 0.5), parent=P, r2=0.05)
        lt = light("POINT", (0, 0, 0.33), 18, "#ffb25a", size=0.05); lt.parent = P
    elif kind == "streetlamp":
        cyl((0, 0, 1.6), 0.04, 3.2, M("#2b2d33", 0.4, 0.8), parent=P)
        ball((0, 0, 3.25), 0.13, M("#ffe2a8", emit=6), parent=P)
        lt = light("POINT", (0, 0, 3.1), 120, "#ffc77a", size=0.2); lt.parent = P
    elif kind == "bench":
        box((0, 0, 0.45), (1.4, 0.4, 0.05), M(c or "#8a5a32", 0.6), parent=P)
        box((0, 0.2, 0.75), (1.4, 0.04, 0.3), M(c or "#8a5a32", 0.6), parent=P)
        for sx in (-0.6, 0.6):
            box((sx, 0, 0.22), (0.06, 0.38, 0.44), M("#2b2d33", 0.4, 0.8), parent=P)
    elif kind == "house":
        box((0, 0, 1.0), (2.4, 2.0, 2.0), M(c or "#e7d3b0", 0.8), parent=P)
        bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=1.9, depth=1.1, location=(0, 0, 2.55), rotation=(0, 0, math.pi / 4))
        r = bpy.context.object; r.scale = (1.0, 0.85, 1); _finish(r, M("#a8433a", 0.7), smooth=False, parent=P)
        box((0, -1.01, 0.55), (0.55, 0.04, 1.1), M("#6b4226"), parent=P)
        for sx in (-0.75, 0.75):
            box((sx, -1.01, 1.25), (0.45, 0.04, 0.45), M("#ffe0a0", emit=1.2), parent=P)
    elif kind == "car":
        box((0, 0, 0.42), (1.9, 0.9, 0.45), M(c or "#c8423b", 0.35, 0.3), bevel=0.08, parent=P)
        box((0.1, 0, 0.8), (1.0, 0.82, 0.38), M(c or "#c8423b", 0.35, 0.3), bevel=0.1, parent=P)
        box((0.1, 0, 0.8), (1.02, 0.7, 0.3), M("#9fc4d6", 0.1, 0.2), parent=P)
        for sx in (-0.6, 0.6):
            for sy in (-0.45, 0.45):
                cyl((sx, sy, 0.2), 0.2, 0.14, M("#1d1d20", 0.8), rot=(math.pi / 2, 0, 0), parent=P)
    elif kind == "phone":
        box((0, 0, 0.06), (0.07, 0.012, 0.14), M("#1d1f24", 0.3, 0.5), bevel=0.006, parent=P)
        plane((0, -0.0065, 0.06), (0.06, 0.12), M(c or "#7ad3ff", emit=3), rot=(math.pi / 2, 0, 0)).parent = P
    elif kind == "trophy":
        cyl((0, 0, 0.04), 0.08, 0.08, M("#3a2a1a"), parent=P)
        cyl((0, 0, 0.14), 0.02, 0.12, M("#e8b730", 0.25, 1), parent=P)
        cyl((0, 0, 0.28), 0.1, 0.18, M("#e8b730", 0.25, 1), parent=P, r2=0.05)
    elif kind == "sign":
        cyl((0, 0, 0.6), 0.03, 1.2, M("#5b3a22"), parent=P)
        box((0, 0, 1.2), (0.8, 0.05, 0.4), M(c or "#f4ecd8", 0.7), bevel=0.01, parent=P)
    elif kind == "bowl":
        cyl((0, 0, 0.04), 0.12, 0.08, M(c or "#d9773b", 0.4), parent=P, r2=0.08)
        cyl((0, 0, 0.075), 0.1, 0.01, M("#8b5a2b", 0.8), parent=P)
    elif kind == "bed":
        box((0, 0, 0.25), (1.0, 2.0, 0.3), M("#6b4226", 0.6), bevel=0.02, parent=P)
        box((0, 0, 0.45), (0.95, 1.95, 0.15), M(c or "#dfe6f2", 0.8), bevel=0.04, parent=P)
        box((0, 0.75, 0.56), (0.6, 0.3, 0.12), M("#ffffff", 0.8), bevel=0.05, parent=P)
    elif kind == "train":
        box((0, 0, 1.1), (2.6, 8.0, 2.2), M(c or "#2f5d8a", 0.4, 0.3), bevel=0.15, parent=P)
        for i in range(5):
            box((-1.31, -3 + i * 1.5, 1.4), (0.02, 1.0, 0.6), M("#ffe0a0", emit=2), parent=P)
    elif kind == "boat":
        box((0, 0, 0.3), (1.0, 2.6, 0.5), M(c or "#8a5a32", 0.6), bevel=0.15, parent=P)
        cyl((0, 0, 1.4), 0.03, 2.2, M("#5b3a22"), parent=P)
        bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -0.05, 1.5), rotation=(0, math.pi / 2, 0))
        s = bpy.context.object; s.scale = (1.4, 1.1, 1); _finish(s, M("#f4ecd8", 0.8), smooth=False, parent=P)
    elif kind == "rock":
        ball((0, 0, 0.2), 0.35, M(c or "#7d7f86", 0.9), scale=(1.3, 1.0, 0.7), parent=P)
    elif kind == "candle":
        cyl((0, 0, 0.08), 0.03, 0.16, M("#f4ecd8", 0.6), parent=P)
        ball((0, 0, 0.18), 0.015, M("#ffb347", emit=12), scale=(1, 1, 1.8), parent=P, seg=12)
        lt = light("POINT", (0, 0, 0.2), 6, "#ffa040", size=0.02); lt.parent = P
    elif kind == "board":   # blackboard / poster on a wall, faces -Y
        box((0, 0, 1.5), (2.2, 0.05, 1.1), M(c or "#2e4a3a", 0.8), parent=P)
        box((0, -0.03, 0.93), (2.2, 0.08, 0.04), M("#6b4226"), parent=P)
    elif kind == "heart":
        ball((-0.06, 0, 0.12), 0.08, M(c or "#ff5a7a", 0.4, emit=0.5), parent=P)
        ball((0.06, 0, 0.12), 0.08, M(c or "#ff5a7a", 0.4, emit=0.5), parent=P)
        cyl((0, 0, 0.04), 0.115, 0.13, M(c or "#ff5a7a", 0.4, emit=0.5), rot=(math.pi, 0, 0), parent=P, r2=0.0)
    elif kind == "collar":
        bpy.ops.mesh.primitive_torus_add(major_radius=0.08, minor_radius=0.015, location=(0, 0, 0.015))
        _finish(bpy.context.object, M(c or "#b3262b", 0.5), parent=P)
        cyl((0, -0.09, 0.015), 0.025, 0.006, M("#e8b730", 0.25, 1), rot=(math.pi / 2, 0, 0), parent=P)
    elif kind == "gravestone":
        box((0, 0, 0.35), (0.5, 0.14, 0.7), M(c or "#8f8d88", 0.9), bevel=0.02, parent=P)
        cyl((0, 0, 0.7), 0.25, 0.136, M(c or "#8f8d88", 0.9), rot=(math.pi / 2, 0, 0), parent=P)
        box((0, -0.071, 0.45), (0.3, 0.005, 0.03), M("#5f5d58"), parent=P)
        box((0, -0.071, 0.38), (0.24, 0.005, 0.02), M("#5f5d58"), parent=P)
    elif kind == "statue":
        box((0, 0, 0.5), (0.6, 0.6, 1.0), M(c or "#8a8f96", 0.6), bevel=0.03, parent=P)
        box((0, 0, 1.05), (0.7, 0.7, 0.1), M(c or "#8a8f96", 0.6), bevel=0.02, parent=P)
    elif kind == "flask":
        ball((0, 0, 0.08), 0.08, M(c or "#6fe3b0", 0.1, emit=1.5, alpha=0.9), parent=P)
        cyl((0, 0, 0.2), 0.025, 0.12, M("#cfe8f0", 0.1), parent=P)
    else:
        box((0, 0, 0.2), (0.4, 0.4, 0.4), M(c or "#999999"), bevel=0.02, parent=P)
    return root

# ------------------------------------------------------------------ characters
LOOKS = {   # default looks; a story may override any field in "cast"
    "man":   {"skin": "#e0a77f", "top": "#3b6ea5", "bottom": "#2f3440", "hair": "#2b1d14", "hairstyle": "short", "size": 1.0},
    "woman": {"skin": "#e9b99a", "top": "#c4536a", "bottom": "#3a3550", "hair": "#3b2416", "hairstyle": "long", "size": 0.95},
    "kid":   {"skin": "#e7b08a", "top": "#f0b43c", "bottom": "#3f5d8a", "hair": "#2b1d14", "hairstyle": "short", "size": 0.72},
    "old":   {"skin": "#d9a07a", "top": "#7a6a58", "bottom": "#3a3a3a", "hair": "#e8e4dc", "hairstyle": "bald", "size": 0.97, "beard": True},
    "hacker": {"skin": "#d9a07a", "top": "#1d2126", "bottom": "#2a2e36", "hair": "#1d2126", "hairstyle": "hood", "size": 1.0},
    "police": {"skin": "#c98e66", "top": "#24345c", "bottom": "#1d2440", "hair": "#24345c", "hairstyle": "cap", "size": 1.05},
    "chef":  {"skin": "#e0a77f", "top": "#f2f2f2", "bottom": "#2f3440", "hair": "#f2f2f2", "hairstyle": "chef", "size": 1.0},
    "king":  {"skin": "#e0a77f", "top": "#7a2a4a", "bottom": "#3a2440", "hair": "#e8b730", "hairstyle": "crown", "size": 1.05, "beard": True},
    "scientist": {"skin": "#e9b99a", "top": "#f4f4f0", "bottom": "#3a4a5a", "hair": "#7a7470", "hairstyle": "messy", "size": 1.0, "glasses": True},
}

# joint angles in degrees. arm: fwd (+ = forward), out (+ = away from body), elbow (+ = bend forward)
# leg: fwd (+ = forward), knee (+ = bend back). torso lean (+ = forward). head nod (+ = down), turn (+ = to own left)
POSES = {
    "stand":  {"arm": [(5, 8, 10), (5, 8, 10)], "leg": [(0, 0), (0, 0)], "lean": 0, "nod": 0, "turn": 0},
    "happy":  {"arm": [(10, 14, 20), (10, 14, 20)], "leg": [(0, 0), (0, 0)], "lean": -4, "nod": -8, "turn": 0},
    "wave":   {"arm": [(5, 8, 10), (10, 150, 35)], "leg": [(0, 0), (0, 0)], "lean": 0, "nod": -5, "turn": 0},
    "cheer":  {"arm": [(15, 150, 20), (15, 150, 20)], "leg": [(0, 0), (0, 0)], "lean": -6, "nod": -12, "turn": 0},
    "point":  {"arm": [(5, 8, 10), (85, 10, 5)], "leg": [(0, 0), (0, 0)], "lean": 3, "nod": 0, "turn": 0},
    "think":  {"arm": [(25, 10, 95), (55, 5, 140)], "leg": [(0, 0), (0, 0)], "lean": 0, "nod": -6, "turn": 10},
    "sad":    {"arm": [(0, 3, 5), (0, 3, 5)], "leg": [(0, 0), (0, 0)], "lean": 14, "nod": 28, "turn": 0},
    "shock":  {"arm": [(30, 55, 100), (30, 55, 100)], "leg": [(0, 0), (0, 0)], "lean": -10, "nod": -14, "turn": 0},
    "hold":   {"arm": [(60, 12, 50), (60, 12, 50)], "leg": [(0, 0), (0, 0)], "lean": 4, "nod": 10, "turn": 0},
    "give":   {"arm": [(5, 8, 10), (75, 5, 15)], "leg": [(0, 0), (0, 0)], "lean": 6, "nod": 5, "turn": 0},
    "hug":    {"arm": [(75, 35, 70), (75, 35, 70)], "leg": [(0, 0), (0, 0)], "lean": 8, "nod": 5, "turn": 0},
    "facepalm": {"arm": [(5, 8, 10), (55, 15, 150)], "leg": [(0, 0), (0, 0)], "lean": 8, "nod": 20, "turn": 0},
    "angry":  {"arm": [(15, 25, 120), (15, 25, 120)], "leg": [(0, 0), (0, 0)], "lean": 8, "nod": 6, "turn": 0},
    "sit":    {"arm": [(40, 10, 40), (40, 10, 40)], "leg": [(90, 90), (90, 90)], "lean": 6, "nod": 6, "turn": 0, "sit": True},
    "sit_type": {"arm": [(45, 12, 55), (45, 12, 55)], "leg": [(90, 90), (90, 90)], "lean": 12, "nod": 12, "turn": 0, "sit": True},
    "sit_sad": {"arm": [(35, 8, 70), (35, 8, 70)], "leg": [(90, 90), (90, 90)], "lean": 25, "nod": 30, "turn": 0, "sit": True},
    "kneel":  {"arm": [(50, 10, 30), (50, 10, 30)], "leg": [(95, 95), (-5, 95)], "lean": 10, "nod": 15, "turn": 0, "kneel": True},
    "lie":    {"arm": [(0, 15, 0), (0, 15, 0)], "leg": [(0, 0), (0, 0)], "lean": 0, "nod": 0, "turn": 0, "lie": True},
    "walk":   {"arm": [(0, 8, 15), (0, 8, 15)], "leg": [(0, 0), (0, 0)], "lean": 3, "nod": 0, "turn": 0, "walk": True},
    "run":    {"arm": [(0, 10, 80), (0, 10, 80)], "leg": [(0, 0), (0, 0)], "lean": 14, "nod": -4, "turn": 0, "run": True},
    # air poses (use with "z" / "fly_to"): fall = arms flung up + legs bent like a cartoon drop,
    # float = weightless star, dive = arms ahead like superman, jump = knees tucked mid-air
    "fall":   {"arm": [(10, 160, 25), (10, 160, 25)], "leg": [(25, 60), (-10, 45)], "lean": -8, "nod": -18, "turn": 0, "air": "flail"},
    "float":  {"arm": [(5, 80, 15), (5, 80, 15)], "leg": [(12, 25), (-8, 20)], "lean": 0, "nod": -6, "turn": 0, "air": "drift"},
    "dive":   {"arm": [(170, 12, 5), (170, 12, 5)], "leg": [(-5, 10), (-5, 10)], "lean": 0, "nod": -30, "turn": 0},
    "jump":   {"arm": [(20, 130, 30), (20, 130, 30)], "leg": [(60, 90), (60, 90)], "lean": -4, "nod": -12, "turn": 0},
}

class Char:
    def __init__(self, spec):
        look = dict(LOOKS.get(spec.get("look", "man"), LOOKS["man"]))
        look.update(spec.get("style", {}))
        self.look = look
        s = look["size"] * spec.get("scale", 1.0)
        self.s = s
        self.root = empty("char", (*spec.get("pos", [0, 0]), 0))
        self.root.scale = (s, s, s)
        self.base_rot = math.radians(spec.get("face", 0))
        self.root.rotation_euler[2] = self.base_rot
        skin, top, bot, hair = (M(look["skin"], 0.55), M(look["top"], 0.75), M(look["bottom"], 0.8), M(look["hair"], 0.7))
        R = self.root
        self.hip = empty("hip", (0, 0, 0.44), R)
        self.torso = empty("torso", (0, 0, 0), self.hip)
        body = box((0, 0, 0.18), (0.4, 0.3, 0.4), top, parent=self.torso, sub=2)
        if look["hairstyle"] == "chef" or look.get("apron"):
            box((0, -0.14, 0.13), (0.28, 0.02, 0.28), M("#ffffff", 0.8), parent=self.torso, sub=1)
        self.neck = empty("neck", (0, 0, 0.38), self.torso)
        self.headg = empty("headg", (0, 0, 0), self.neck)
        self.headg.scale = (1.18, 1.18, 1.18)
        hd = ball((0, 0, 0.2), 0.2, skin, scale=(1.0, 0.95, 0.98), parent=self.headg, seg=32)
        # eyes (cute dots) — on the -Y face of the head
        self.eyes = []
        if look.get("eyes", True):
            for sx in (-0.07, 0.07):
                e = ball((sx, -0.183, 0.215), 0.022, M("#141018", 0.25), scale=(0.85, 0.5, 1.15), parent=self.headg, seg=12)
                self.eyes.append(e)
                ball((sx + 0.006, -0.196, 0.228), 0.006, M("#ffffff", 0.2, emit=0.5), parent=self.headg, seg=8)
            for sx in (-0.11, 0.11):   # blush
                ball((sx, -0.165, 0.16), 0.03, M("#ff8f8f", 0.6, alpha=0.6), scale=(1, 0.3, 0.6), parent=self.headg, seg=10)
        if look.get("glasses"):
            for sx in (-0.07, 0.07):
                bpy.ops.mesh.primitive_torus_add(major_radius=0.042, minor_radius=0.006, location=(sx, -0.19, 0.215), rotation=(math.pi / 2, 0, 0))
                _finish(bpy.context.object, M("#1d1d20", 0.3), parent=self.headg)
        hs = look["hairstyle"]
        if hs in ("short", "messy", "long"):
            ball((0, 0.02, 0.26), 0.205, hair, scale=(1.03, 1.0, 0.8), parent=self.headg, seg=24)
            if hs == "messy":
                for k in range(6):
                    a = k * 1.05
                    ball((0.15 * math.cos(a), 0.05 + 0.12 * math.sin(a), 0.34), 0.07, hair, parent=self.headg, seg=12)
            if hs == "long":
                ball((0, 0.08, 0.1), 0.2, hair, scale=(1.05, 0.8, 1.25), parent=self.headg, seg=24)
        elif hs == "hood":
            ball((0, 0.03, 0.21), 0.225, top, scale=(1.05, 1.02, 1.05), parent=self.headg, seg=24)
            # opening for the face
            ball((0, -0.06, 0.2), 0.18, skin, scale=(0.95, 0.9, 0.98), parent=self.headg, seg=24)
            for e in list(self.eyes):
                pass
        elif hs == "cap":
            ball((0, 0.0, 0.27), 0.205, hair, scale=(1.03, 1.03, 0.65), parent=self.headg, seg=24)
            box((0, -0.18, 0.3), (0.26, 0.14, 0.02), M("#111522", 0.4), parent=self.headg)
            box((0, -0.19, 0.38), (0.05, 0.01, 0.05), M("#e8b730", 0.3, 1), parent=self.headg)
        elif hs == "chef":
            cyl((0, 0.0, 0.43), 0.16, 0.22, hair, parent=self.headg)
            ball((0, 0, 0.55), 0.19, hair, scale=(1, 1, 0.6), parent=self.headg)
        elif hs == "crown":
            cyl((0, 0, 0.4), 0.15, 0.12, M("#e8b730", 0.25, 1), parent=self.headg, r2=0.17)
        if look.get("hat"):
            cyl((0, 0, 0.36), 0.27, 0.02, M(look["hat"], 0.7), parent=self.headg)
            cyl((0, 0, 0.45), 0.16, 0.18, M(look["hat"], 0.7), parent=self.headg)
        if look.get("beard"):
            ball((0, -0.12, 0.08), 0.13, hair, scale=(1.05, 0.7, 0.8), parent=self.headg, seg=16)
        self.arms, self.elbows, self.legs, self.knees = [], [], [], []
        for side in (-1, 1):   # -1 = own right (-X), +1 = own left (+X)
            sh = empty("sh", (side * 0.215, 0, 0.3), self.torso)
            capsule_down(sh, 0.14, 0.06, top)
            el = empty("el", (0, 0, -0.14), sh)
            capsule_down(el, 0.12, 0.052, top)
            ball((0, 0, -0.16), 0.06, skin, parent=el, seg=16)
            self.arms.append((sh, side)); self.elbows.append(el)
            hp = empty("hp", (side * 0.09, 0, 0.0), self.hip)
            capsule_down(hp, 0.18, 0.075, bot)
            kn = empty("kn", (0, 0, -0.18), hp)
            capsule_down(kn, 0.16, 0.068, bot)
            box((0, -0.04, -0.2), (0.13, 0.2, 0.08), M("#2a2420", 0.6), parent=kn, sub=1)
            self.legs.append((hp, side)); self.knees.append(kn)
        self.spec = spec

    def apply(self, pose, f, t=0.0, extra=None):
        """set joints for pose name at frame f (keyframed). t = seconds (for walk/breath cycles)"""
        P = POSES[pose]
        for i, (sh, side) in enumerate(self.arms):
            fwd, out, elb = P["arm"][i]
            if P.get("walk") or P.get("run"):
                amp = 40 if P.get("run") else 22
                fwd += amp * math.sin(t * (9 if P.get("run") else 6) * (1 if side > 0 else -1) + (0 if side > 0 else math.pi))
            if P.get("air") == "flail":
                fwd += 28 * math.sin(t * 11 + side); out += 18 * math.sin(t * 9 + side * 1.7)
            elif P.get("air") == "drift":
                out += 10 * math.sin(t * 2.2 + side); fwd += 6 * math.sin(t * 1.7 + side)
            sh.rotation_euler = (math.radians(-fwd), math.radians(-side * out), 0)
            self.elbows[i].rotation_euler = (math.radians(-elb), 0, 0)
            sh.keyframe_insert("rotation_euler", frame=f); self.elbows[i].keyframe_insert("rotation_euler", frame=f)
        for i, (hp, side) in enumerate(self.legs):
            fwd, kn = P["leg"][i]
            if P.get("walk") or P.get("run"):
                amp = 38 if P.get("run") else 24
                ph = t * (9 if P.get("run") else 6) + (0 if side > 0 else math.pi)
                fwd = amp * math.sin(ph)
                kn = max(0, (50 if P.get("run") else 30) * math.sin(ph + 1.2))
            if P.get("air") == "flail":
                fwd += 22 * math.sin(t * 10 + side * 2); kn = max(0, kn + 25 * math.sin(t * 10 + side))
            elif P.get("air") == "drift":
                fwd += 8 * math.sin(t * 1.9 + side * 2)
            hp.rotation_euler = (math.radians(-fwd), 0, 0)
            self.knees[i].rotation_euler = (math.radians(kn), 0, 0)
            hp.keyframe_insert("rotation_euler", frame=f); self.knees[i].keyframe_insert("rotation_euler", frame=f)
        breath = 1.5 * math.sin(t * 2.2)
        self.torso.rotation_euler = (math.radians(P["lean"] + breath * 0.5), 0, 0)
        self.torso.keyframe_insert("rotation_euler", frame=f)
        nod = P["nod"] + (extra or {}).get("nod", 0)
        turn = P["turn"] + (extra or {}).get("turn", 0) + 4 * math.sin(t * 0.9)
        self.neck.rotation_euler = (math.radians(nod), math.radians(2 * math.sin(t * 1.3)), math.radians(turn))
        self.neck.keyframe_insert("rotation_euler", frame=f)
        z = 0.44
        if P.get("sit"):
            z = 0.5
        if P.get("kneel"):
            z = 0.25
        if P.get("walk"):
            z += 0.015 * abs(math.sin(t * 6))
        if P.get("run"):
            z += 0.05 * abs(math.sin(t * 9))
        if pose in ("cheer", "happy") and (extra or {}).get("bounce", True):
            z += 0.06 * max(0, math.sin(t * 7))
        self.hip.location = (0, 0, z)
        self.hip.rotation_euler = (math.radians(-90 if P.get("lie") else 0), 0, 0)
        if P.get("lie"):
            self.hip.location = (0, 0.45, 0.2)
        self.hip.keyframe_insert("location", frame=f); self.hip.keyframe_insert("rotation_euler", frame=f)
        # blink every ~3 s
        for e in self.eyes:
            ph = (t + rnd.random() * 0.0) % 3.1
            e.scale = (0.85, 0.5, 0.15 if 1.0 < ph < 1.12 else 1.15)
            e.keyframe_insert("scale", frame=f)


class Dog:
    def __init__(self, spec):
        c = spec.get("style", {}).get("fur", "#c98b4a")
        fur, dark = M(c, 0.85), M(spec.get("style", {}).get("ears", "#7a4a26"), 0.85)
        s = spec.get("scale", 1.0)
        self.root = empty("dog", (*spec.get("pos", [0, 0]), 0)); self.root.scale = (s, s, s)
        self.root.rotation_euler[2] = math.radians(spec.get("face", 0))
        R = self.root
        self.body = empty("body", (0, 0, 0.32), R)
        ball((0, 0, 0), 0.17, fur, scale=(0.85, 1.35, 0.85), parent=self.body)
        self.head = empty("head", (0, -0.24, 0.14), self.body)
        ball((0, 0, 0.06), 0.14, fur, parent=self.head)
        ball((0, -0.12, 0.02), 0.07, M("#e8c9a0", 0.85), scale=(1, 1.2, 0.8), parent=self.head)
        ball((0, -0.2, 0.04), 0.025, M("#141018", 0.3), parent=self.head, seg=12)
        for sx in (-0.06, 0.06):
            ball((sx, -0.115, 0.1), 0.018, M("#141018", 0.25), scale=(1, 0.6, 1.2), parent=self.head, seg=12)
        self.ears = []
        for sx in (-0.11, 0.11):
            e = empty("ear", (sx, 0.0, 0.15), self.head)
            ball((0, 0, -0.06), 0.05, dark, scale=(0.6, 0.9, 1.6), parent=e, seg=12)
            self.ears.append(e)
        self.tail = empty("tail", (0, 0.22, 0.06), self.body)
        cyl((0, 0.06, 0.06), 0.025, 0.18, fur, rot=(math.radians(-45), 0, 0), parent=self.tail)
        self.legs = []
        for sx in (-0.08, 0.08):
            for sy in (-0.14, 0.14):
                l = empty("leg", (sx, sy, -0.05), self.body)
                capsule_down(l, 0.2, 0.04, fur)
                self.legs.append(l)
        self.spec = spec

    def apply(self, pose, f, t=0.0, extra=None):
        wag = 35 * math.sin(t * (14 if pose in ("happy", "run", "cheer") else 4))
        self.tail.rotation_euler = (0, 0, math.radians(wag)); self.tail.keyframe_insert("rotation_euler", frame=f)
        sit = pose in ("sit", "sad", "sit_sad", "stand_wait")
        self.body.rotation_euler = (math.radians(-25 if sit else 0), 0, 0)
        self.body.location = (0, 0, 0.27 if sit else 0.32 + (0.04 * abs(math.sin(t * 9)) if pose == "run" else 0))
        self.body.keyframe_insert("rotation_euler", frame=f); self.body.keyframe_insert("location", frame=f)
        nod = 25 if pose in ("sad", "sit_sad") else -10 + 5 * math.sin(t * 1.7)
        self.head.rotation_euler = (math.radians(nod), 0, math.radians(8 * math.sin(t * 0.8)))
        self.head.keyframe_insert("rotation_euler", frame=f)
        for i, l in enumerate(self.legs):
            a = 0
            if pose in ("walk", "run"):
                a = (30 if pose == "run" else 20) * math.sin(t * (10 if pose == "run" else 6) + (i % 2) * math.pi + (i // 2) * math.pi / 2)
            if sit and i % 2 == 1:
                a = -70
            l.rotation_euler = (math.radians(a), 0, 0); l.keyframe_insert("rotation_euler", frame=f)
        for e in self.ears:
            e.rotation_euler = (math.radians(10 * math.sin(t * 3)), 0, 0); e.keyframe_insert("rotation_euler", frame=f)


# ------------------------------------------------------------------ sets
TIME = spec.get("time", "day")

def world(color, strength=1.0):
    w = bpy.data.worlds.new("w"); scn.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (*hexrgb(color), 1)
    bg.inputs["Strength"].default_value = strength

def sky_dome(top, horizon):
    """big inverted sphere with a vertical gradient — a soft painted sky behind outdoor sets"""
    bpy.ops.mesh.primitive_uv_sphere_add(radius=60, location=(0, 0, 0), segments=32, ring_count=16)
    o = bpy.context.object
    m = bpy.data.materials.new("sky"); m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    outn = nt.nodes.new("ShaderNodeOutputMaterial"); em = nt.nodes.new("ShaderNodeEmission")
    tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.49; ramp.color_ramp.elements[0].color = (*hexrgb(horizon), 1)
    ramp.color_ramp.elements[1].position = 0.56; ramp.color_ramp.elements[1].color = (*hexrgb(top), 1)
    mp = nt.nodes.new("ShaderNodeMapRange")
    mp.inputs["From Min"].default_value = -1; mp.inputs["From Max"].default_value = 1
    nt.links.new(tc.outputs["Normal"], sep.inputs[0]); nt.links.new(sep.outputs["Z"], mp.inputs["Value"])
    nt.links.new(mp.outputs["Result"], ramp.inputs["Fac"]); nt.links.new(ramp.outputs["Color"], em.inputs["Color"])
    em.inputs["Strength"].default_value = 1.0
    nt.links.new(em.outputs["Emission"], outn.inputs["Surface"])
    o.data.materials.append(m)
    o.visible_shadow = False
    return o

PAL = {  # time-of-day palettes: sky top, horizon, key light colour, key energy, fill colour, world
    "day":    ("#4f93dc", "#cfe3f2", "#fff1d6", 4.0, "#8fb4ff", "#9fbfe0", 0.6),
    "sunset": ("#5a6fb0", "#ffb27a", "#ffb070", 3.5, "#6a7cff", "#b08aa0", 0.5),
    "night":  ("#0d1a44", "#3a4c86", "#a8bcff", 2.2, "#5a6cd0", "#18224a", 0.5),
}

def outdoor_light():
    top, hor, key, ke, fill, wc, ws = PAL.get(TIME, PAL["day"])
    world(wc, ws)
    sky_dome(top, hor)
    if TIME == "night":
        light("SUN", (5, -5, 8), ke, key, size=3, rot=(math.radians(55), 0, math.radians(35)))
        ball((-14, 30, 16), 1.6, M("#fff6dc", emit=8))
    else:
        light("SUN", (5, -5, 8), ke, key, size=4, rot=(math.radians(50 if TIME == "day" else 78), 0, math.radians(40)))
    light("AREA", (-4, -4, 4), 150 if TIME != "night" else 170, fill, size=6, aim=(0, 0, 1))
    if TIME == "night":
        light("AREA", (3, -3, 3), 90, "#ffc89a", size=3, aim=(0, 1, 0.6))

def ground(color, size=40):
    return box((0, 0, -0.05), (size, size, 0.1), M(color, 0.85))

def set_room(day=False, wall="#2a2d36", floor="#4a3324", window=True):
    box((0, 0.5, -0.01), (8, 8, 0.02), M(floor, 0.5))
    box((0, 2.2, 1.6), (8, 0.1, 3.2), M(wall, 0.9))
    box((-2.6, 0.5, 1.6), (0.1, 8, 3.2), M(wall, 0.9))
    box((0, 2.14, 0.05), (8, 0.04, 0.1), M("#1d1f24", 0.6))
    if window:
        wc = "#ffe8b8" if day else "#7f9fff"
        box((-2.54, 0.3, 1.6), (0.02, 1.3, 1.3), M(wc, emit=2.0 if day else 1.2))
        for i in range(16):
            box((-2.5, 0.3, 1.0 + i * 0.08), (0.02, 1.3, 0.035), M("#c9c4b8", 0.6), rot=(0, math.radians(22), 0))
        light("AREA", (-3.4, 0.3, 1.8), 700 if day else 260, "#ffd9a0" if day else "#7f9fff", size=1.2, rot=(0, math.radians(-90), 0))
    # frame + shelf for depth
    box((1.4, 2.12, 1.9), (1.2, 0.2, 0.04), M("#6b4226"))
    for i in range(7):
        h = 0.2 + (i % 3) * 0.05
        box((0.95 + i * 0.09, 2.1, 1.92 + h / 2), (0.07, 0.15, h), M(["#9b2c2c", "#2c5d9b", "#c8a23a", "#3f7a4a"][i % 4], 0.7))
    box((-1.2, 2.13, 1.8), (0.6, 0.03, 0.45), M("#e9dcc0", 0.8))
    world("#141a2a" if not day else "#3a3e4a", 0.6 if not day else 0.6)
    light("AREA", (-1.5, -2.0, 2.6), 0 if day else 90, "#6f8cff", size=2, aim=(0, 0.5, 0.8))
    light("AREA", (2.5, -3.0, 3.0), 320 if day else 110, "#ffe6cc" if day else "#ffcfa0", size=3, aim=(0, 0.5, 1))

def set_street():
    outdoor_light()
    ground("#6f6a63")
    box((0, 0, 0.0), (40, 4, 0.02), M("#3a3c42", 0.7))                 # road
    for i in range(-8, 9):
        box((i * 2.4, 0, 0.012), (1.0, 0.12, 0.01), M("#e8e2d0", 0.6))
    box((0, 2.9, 0.08), (40, 1.8, 0.16), M("#a49e94", 0.8))             # sidewalk
    cols = ["#d9a77f", "#9fb3c8", "#c97b6a", "#e3cf9a", "#8fa88a", "#b79bc4"]
    for i in range(-6, 7):
        h = 3 + (i * 37 % 5)
        w = 2.6
        b = box((i * 2.9, 5.5, h / 2), (w, 3, h), M(cols[i % 6], 0.85))
        for fl in range(int(h // 1.2)):
            for k in (-0.6, 0.6):
                box((i * 2.9 + k, 3.98, 0.9 + fl * 1.15), (0.55, 0.04, 0.6),
                    M("#ffe0a0" if (TIME == "night" and (i + fl) % 3) else "#5c7690", 0.2, emit=1.5 if TIME == "night" and (i + fl) % 3 else 0))
    for i in range(-3, 4):
        prop("streetlamp" if TIME == "night" else "tree", (i * 6 + 1.5, 2.4, 0.16), scale=0.9)

def set_park():
    outdoor_light()
    ground("#6c9a4f")
    box((0, 1.2, 0.005), (40, 1.6, 0.02), M("#c9b48a", 0.9))            # path
    for (x, y, k, s) in [(-4, 5, "tree", 1.3), (3.5, 6, "tree", 1.6), (-8, 9, "pine", 2), (8, 9, "tree", 1.8),
                         (0, 12, "pine", 2.4), (-2, 7, "bush", 1.2), (6, 4, "bush", 1), (-6, 3, "bush", 0.9), (11, 14, "pine", 2.6), (-12, 13, "tree", 2.2)]:
        prop(k, (x, y, 0), scale=s)
    for i in range(14):
        prop("flower", (rnd.uniform(-6, 6), rnd.uniform(-1.5, 0.3), 0), color=rnd.choice(["#ff7fa8", "#ffd34d", "#ffffff", "#c58cff"]))
    for (x, y, s) in [(-20, 30, 6), (5, 35, 8), (25, 28, 5)]:
        ball((x, y, -1), s, M("#7fa86a", 0.9), scale=(2, 1, 0.6))       # hills

def set_station():
    outdoor_light()
    box((0, 0, -0.95), (60, 60, 0.1), M("#8a8478", 0.9))
    box((0, 2.0, -0.45), (30, 5, 0.9), M("#b9b2a4", 0.85))              # platform (top at z=0)
    box((0, -0.45, 0.01), (30, 0.12, 0.02), M("#f0d34a", 0.5))
    for x in range(-12, 13, 4):
        cyl((x, 3.6, 1.4), 0.12, 2.8, M("#5a4a3a", 0.6))
    box((0, 3.2, 2.85), (30, 2.4, 0.12), M("#6a3a2a", 0.7))              # roof
    box((0, -1.6, -0.88), (30, 2.0, 0.06), M("#5a524a", 0.9))           # track bed
    for sy in (-1.95, -1.25):
        box((0, sy, -0.82), (30, 0.06, 0.06), M("#8a8a90", 0.3, 0.9))
    box((0, 4.5, 1.2), (30, 0.2, 3.2), M("#d9c49a", 0.85))              # station wall
    for x in (-4, 4):
        box((x, 4.38, 1.2), (1.2, 0.04, 1.4), M("#ffe0a0", emit=1.0 if TIME != "day" else 0.3))
    prop("sign", (2.5, 3.9, 0), color="#f4ecd8")
    prop("bench", (-2.5, 3.6, 0), rot=180)

def set_classroom():
    set_room(day=True, wall="#d9c9a8", floor="#8a6a48")
    prop("board", (0.4, 2.12, 0), rot=0)
    for x in (-1.2, 0.2, 1.6):
        for y in (-0.8, 0.6):
            box((x, y, 0.7), (0.8, 0.5, 0.04), M("#a8783f", 0.5))
            for sx in (-0.35, 0.35):
                box((x + sx, y, 0.35), (0.04, 0.04, 0.7), M("#3a3c42"))

def set_lab():
    set_room(day=False, wall="#24303a", floor="#3a4048")
    box((1.2, 1.6, 0.45), (2.4, 0.7, 0.9), M("#c9d2d8", 0.4))
    for i, c in enumerate(["#6fe3b0", "#ff7fa8", "#7ad3ff", "#ffd34d"]):
        prop("flask", (0.4 + i * 0.4, 1.6, 0.9), color=c)
    light("AREA", (1.2, 1.4, 2.6), 80, "#a0ffe0", size=1.5, rot=(0, 0, 0))

def set_kitchen():
    set_room(day=True, wall="#e8d6b8", floor="#9a7a5a")
    box((0.6, 1.8, 0.45), (3.0, 0.7, 0.9), M("#f2efe8", 0.5), bevel=0.02)
    box((0.6, 1.8, 0.92), (3.05, 0.75, 0.05), M("#6b4226", 0.4))
    box((0.6, 2.05, 2.0), (3.0, 0.3, 0.7), M("#f2efe8", 0.5), bevel=0.02)
    prop("bowl", (0.0, 1.7, 0.95)); prop("bowl", (1.2, 1.75, 0.95), color="#3b6ea5")

def set_village():
    outdoor_light()
    ground("#b6a06a")
    for (x, y, c) in [(-4, 6, "#e7d3b0"), (0.5, 8, "#d8b48a"), (5, 6.5, "#e3cf9a"), (-9, 10, "#cfb08a"), (9, 11, "#e7d3b0")]:
        prop("house", (x, y, 0), color=c)
    for (x, y) in [(-6.5, 3.5), (7.5, 3.5), (2.8, 4.5)]:
        prop("tree", (x, y, 0), scale=1.2)
    box((0, 1.0, 0.005), (40, 2.0, 0.02), M("#c9b48a", 0.9))

def set_sea():
    outdoor_light()
    box((0, 30, -0.05), (120, 60, 0.1), M("#2f6d9a", 0.15, 0.1))       # water
    box((0, -2, 0.0), (120, 6, 0.3), M("#e8d4a0", 0.95))                # sand
    prop("boat", (2.5, 6, 0.0), rot=80); prop("rock", (-3, 1.5, 0.1), scale=1.4); prop("rock", (4, 0.8, 0.1))

def set_studio():   # clean infinite backdrop for abstract/insert shots
    col = spec.get("bg", "#24314f")
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0))
    _finish(bpy.context.object, M(col, 0.8), smooth=False)
    box((0, 12, 10), (60, 0.2, 20), M(col, 0.8))
    world(col, 0.5)
    light("AREA", (2, -3, 4), 650, "#fff1e0", size=3, aim=(0, 0, 0.8))
    light("AREA", (-3, 2, 3), 400, "#7fa8ff", size=3, aim=(0, 0, 1))

def set_night_room():
    set_room(day=False)

def set_graveyard():
    outdoor_light()
    ground("#5f7f45")
    for i, x in enumerate([-3.2, -1.9, -0.6, 1.6, 2.9]):
        for j, y in enumerate([1.8, 3.6]):
            prop("gravestone", (x + 0.2 * j, y, 0), rot=rnd.uniform(-6, 6), scale=rnd.uniform(0.85, 1.15),
                 color=rnd.choice(["#8f8d88", "#7f7c76", "#9a958c"]))
    box((0, 7.5, 0.6), (24, 0.6, 1.2), M("#8a8276", 0.9))                # old stone wall
    box((2.5, 9.5, 3.5), (5, 3, 7), M("#7a7166", 0.9))                   # kirk
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=3.6, depth=2.2, location=(2.5, 9.5, 8.1), rotation=(0, 0, math.pi / 4))
    r = bpy.context.object; r.scale = (1.0, 0.6, 1); _finish(r, M("#4a4440", 0.7), smooth=False)
    for x in (1.5, 3.5):
        box((x, 7.98, 3.6), (0.7, 0.05, 1.6), M("#ffd9a0" if TIME == "night" else "#3a4450", 0.3, emit=2 if TIME == "night" else 0))
    for (x, y, k, sc) in [(-6, 5, "tree", 1.6), (7, 5, "tree", 1.4), (-9, 9, "pine", 2.2)]:
        prop(k, (x, y, 0), scale=sc)
    for i in range(18):                                                  # iron fence at the front
        cyl((-6 + i * 0.7, -2.2, 0.5), 0.02, 1.0, M("#1d1f24", 0.4, 0.8))
    box((0, -2.2, 0.95), (12, 0.03, 0.03), M("#1d1f24", 0.4, 0.8))

# ------------------------------------------------------------------ piece library (toon3d/pieces/*.py)
# Every file in pieces/ defines register(H) -> {"props": {name: fn(root, opts)}, "sets": {name: fn(opts)}}.
# H = the helpers below. New topic objects are ADDED there (never "make do" without them) — see PIECES.md.
import importlib.util, pathlib, types
H = types.SimpleNamespace(bpy=bpy, math=math, Vector=Vector, Euler=Euler, rnd=rnd, spec=spec, NF=NF, FPS=FPS,
                          COL=COL, scn=scn, M=M, hexrgb=hexrgb, box=box, ball=ball, cyl=cyl, empty=empty,
                          plane=plane, light=light, finish=_finish, world=world, sky_dome=sky_dome,
                          outdoor_light=outdoor_light, ground=ground, prop=prop, time=TIME)
_PSETS = {}
for _pf in sorted((pathlib.Path(__file__).resolve().parent / "pieces").glob("*.py")):
    if _pf.name.startswith("_"):
        continue
    _sp = importlib.util.spec_from_file_location("piece_" + _pf.stem, _pf)
    _mod = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_mod)
    _reg = _mod.register(H) or {}
    PIECES.update(_reg.get("props", {})); _PSETS.update(_reg.get("sets", {}))
H.PIECES = PIECES

SETS = {"graveyard": set_graveyard, "room_night": set_night_room, "room_day": lambda: set_room(day=True, wall="#cfc2a8", floor="#7a5a3a"),
        "street": set_street, "park": set_park, "station": set_station, "classroom": set_classroom,
        "lab": set_lab, "kitchen": set_kitchen, "village": set_village, "sea": set_sea, "studio": set_studio}
SETS.update({k: (lambda fn=fn: fn(spec)) for k, fn in _PSETS.items()})
SETS.get(spec.get("set", "studio"), set_studio)()

# ------------------------------------------------------------------ cast + props
actors = []
for cs in spec.get("chars", []):
    a = Dog(cs) if cs.get("look") == "dog" else Char(cs)
    actors.append((a, cs))
def _ease(u, kind="inout"):
    u = max(0.0, min(1.0, u))
    return {"in": u * u, "out": 1 - (1 - u) ** 2, "linear": u}.get(kind, u * u * (3 - 2 * u))

def animate(obj, an):
    """generic motion for any prop/piece root: spin (deg over the shot), spin_axis, move_to [x,y,z],
    scale_from (pop-in), scale_to, bob (metres), ease, from/until (0-1 window of the shot)."""
    if not an:
        return
    p0 = obj.location.copy(); r0 = obj.rotation_euler.copy(); s0 = obj.scale.copy()
    ax = {"x": 0, "y": 1, "z": 2}[an.get("spin_axis", "z")]
    for f in range(1, NF + 1):
        u = (f - 1) / max(1, NF - 1)
        a, b = an.get("from", 0.0), an.get("until", 1.0)
        k = _ease((u - a) / max(1e-6, b - a), an.get("ease", "inout"))
        if "move_to" in an:
            obj.location = p0.lerp(Vector(an["move_to"]), k)
        if an.get("bob"):
            obj.location.z = (p0.lerp(Vector(an["move_to"]), k).z if "move_to" in an else p0.z) + an["bob"] * math.sin(u * NF / FPS * 2.4)
        obj.keyframe_insert("location", frame=f)
        if an.get("spin"):
            r = r0.copy(); r[ax] += math.radians(an["spin"]) * (u if an.get("ease") == "linear" or "ease" not in an else k)
            obj.rotation_euler = r; obj.keyframe_insert("rotation_euler", frame=f)
        if "scale_from" in an or "scale_to" in an:
            sa = an.get("scale_from", 1.0); sb = an.get("scale_to", 1.0)
            kk = _ease((u - a) / max(1e-6, b - a), "out") if "scale_from" in an else k
            if "scale_from" in an:      # springy pop
                kk = 1 - math.exp(-7 * kk) * math.cos(10 * kk) if kk < 1 else 1.0
            sc = sa + (sb - sa) * kk
            obj.scale = s0 * sc; obj.keyframe_insert("scale", frame=f)

for ps in spec.get("props", []):
    _r = prop(ps["type"], tuple(ps.get("pos", [0, 0, 0])) + ((0,) if len(ps.get("pos", [0, 0])) == 2 else ()),
              scale=ps.get("scale", 1.0), rot=ps.get("rot", 0), color=ps.get("color"), opts=ps)
    animate(_r, ps.get("anim"))

# ------------------------------------------------------------------ animation
KEY_EVERY = 1
for a, cs in actors:
    p0 = cs.get("pose", "stand")
    p1 = cs.get("to_pose")
    at = cs.get("at", 0.5)                     # 0..1 of the shot where the pose change happens
    path = cs.get("walk_to")
    start = Vector((*cs.get("pos", [0, 0]), 0))
    end = Vector((*path, 0)) if path else start
    for f in range(1, NF + 1, KEY_EVERY):
        t = (f - 1) / FPS
        u = (f - 1) / max(1, NF - 1)
        pose = p0 if (p1 is None or u < at) else p1
        # pose snap: when switching, a short overshoot is implied by keyframe bezier
        a.apply(pose, f, t, cs.get("extra"))
        if path:
            k = min(1.0, u / cs.get("walk_until", 1.0))
            a.root.location = start.lerp(end, k)
            a.root.keyframe_insert("location", frame=f)
            d = end - start
            if d.length > 0.01:
                a.root.rotation_euler[2] = math.atan2(d.x, -d.y)
                a.root.keyframe_insert("rotation_euler", frame=f)
        spin = cs.get("spin")
        if spin:
            a.root.rotation_euler[2] = math.radians(cs.get("face", 0) + spin * u)
            a.root.keyframe_insert("rotation_euler", frame=f)
        # flying / falling / rising: "z" = start height, "fly_to" = [x, y, z] (3D path), fly_ease, fly_from/fly_until
        fly = cs.get("fly_to")
        wp = cs.get("path")   # waypoints [[u, x, y, z], ...] (u = 0..1 of the shot), smooth between them
        if fly or cs.get("z") or wp:
            s3 = Vector((*cs.get("pos", [0, 0]), cs.get("z", 0.0)))
            if wp:
                pts = [(p[0], Vector(p[1:4])) for p in wp]
                s3 = pts[0][1].copy() if u <= pts[0][0] else pts[-1][1].copy()
                for (ua, pa), (ub, pb) in zip(pts, pts[1:]):
                    if ua <= u <= ub:
                        s3 = pa.lerp(pb, _ease((u - ua) / max(1e-6, ub - ua), cs.get("fly_ease", "inout")))
            elif fly:
                fa, fb = cs.get("fly_from", 0.0), cs.get("fly_until", 1.0)
                s3 = s3.lerp(Vector(fly), _ease((u - fa) / max(1e-6, fb - fa), cs.get("fly_ease", "inout")))
            if cs.get("hover"):
                s3.z += cs["hover"] * math.sin(t * 2.6)
            a.root.location = s3
            a.root.keyframe_insert("location", frame=f)
        # whole-body tilt (deg, + = falls forward / head toward camera-side) and tumble (deg over the shot)
        if cs.get("tilt") or cs.get("tumble") or cs.get("roll"):
            a.root.rotation_euler[0] = math.radians(cs.get("tilt", 0) + cs.get("tumble", 0) * u)
            a.root.rotation_euler[1] = math.radians(cs.get("roll", 0) * (1 if not cs.get("tumble") else u))
            a.root.keyframe_insert("rotation_euler", frame=f)

# ------------------------------------------------------------------ camera
cam_s = spec.get("cam", {})
tgt = Vector(cam_s.get("target", [0, 0, 1.0]))
dist = cam_s.get("dist", 3.5)
hgt = cam_s.get("height", 1.4)
ang = math.radians(cam_s.get("angle", 20))     # orbit angle around target, 0 = straight in front (-Y side)
move = cam_s.get("move", "push")
amt = cam_s.get("amount", 1.0)

def cam_pos(a, d, h):
    return Vector((tgt.x + d * math.sin(a), tgt.y - d * math.cos(a), h))

cd = bpy.data.cameras.new("cam"); cd.lens = cam_s.get("lens", 32)
cd.dof.use_dof = cam_s.get("dof", True)
cd.dof.aperture_fstop = cam_s.get("fstop", 2.8)
cam = bpy.data.objects.new("cam", cd); COL.objects.link(cam); scn.camera = cam
tg = empty("tgt", tgt)
cd.dof.focus_object = tg
c = cam.constraints.new("TRACK_TO"); c.target = tg; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
for f in range(1, NF + 1):
    u = (f - 1) / max(1, NF - 1)
    e = u * u * (3 - 2 * u)                        # ease in-out
    a2, d2, h2 = ang, dist, hgt
    tg_off = Vector((0, 0, 0))
    if move == "push":
        d2 = dist * (1 - 0.28 * amt * e)
    elif move == "pull":
        d2 = dist * (1 + 0.35 * amt * e)
    elif move == "orbit":
        a2 = ang + math.radians(35 * amt) * (e - 0.5)
    elif move == "orbit_left":
        a2 = ang - math.radians(35 * amt) * (e - 0.5)
    elif move == "rise":
        h2 = hgt + 0.9 * amt * e; d2 = dist * (1 + 0.1 * e)
    elif move == "drop":
        h2 = hgt + 0.9 * amt * (1 - e)
    elif move in ("pan_left", "pan_right"):
        sgn = -1 if move == "pan_left" else 1
        tg_off = Vector((sgn * 1.2 * amt * (e - 0.5), 0, 0))
    elif move == "punch":                          # fast spring push-in for reveals
        k = min(1.0, u * 4)
        sp = 1 - math.exp(-6 * k) * math.cos(9 * k)
        d2 = dist * (1 - 0.35 * amt * sp)
    elif move == "follow":
        pass
    # tiny handheld drift so it is never dead still
    drift = Vector((0.03 * math.sin(f * 0.07), 0.02 * math.sin(f * 0.05 + 1), 0.02 * math.sin(f * 0.06 + 2)))
    # impact shake ("shake": 0..1 strength, "shake_at": 0..1 of the shot): a short hit that dies out in ~0.4 s
    shk = cam_s.get("shake", 0); shv = Vector((0, 0, 0))
    if shk:
        f0 = 1 + cam_s.get("shake_at", 0.3) * (NF - 1)
        if f >= f0:
            tt = (f - f0) / FPS
            amp = 0.09 * shk * math.exp(-tt * 9)
            shv = Vector((amp * math.sin(tt * 61), 0, amp * 0.7 * math.sin(tt * 47 + 1.3)))
    base_t = tgt + tg_off
    if move == "follow" and actors:
        base_t = actors[0][0].root.location.copy() + Vector((0, 0, tgt.z))  # not keyframe-evaluated; fallback below
    p = Vector((base_t.x + d2 * math.sin(a2), base_t.y - d2 * math.cos(a2), h2)) + drift + shv
    cam.location = p; cam.keyframe_insert("location", frame=f)
    tg.location = base_t + shv; tg.keyframe_insert("location", frame=f)

if move == "follow" and actors:   # proper follow: track the walking actor's path
    a0, cs0 = actors[0]
    start = Vector((*cs0.get("pos", [0, 0]), 0)); end = Vector((*cs0.get("walk_to", cs0.get("pos", [0, 0])), 0))
    for f in range(1, NF + 1):
        u = (f - 1) / max(1, NF - 1)
        pos = start.lerp(end, min(1.0, u / cs0.get("walk_until", 1.0)))
        bt = pos + Vector((0, 0, tgt.z))
        tg.location = bt; tg.keyframe_insert("location", frame=f)
        cam.location = Vector((bt.x + dist * math.sin(ang), bt.y - dist * math.cos(ang), hgt)); cam.keyframe_insert("location", frame=f)

# ------------------------------------------------------------------ render
# ------------------------------------------------------------------ cinematic mood (optional, "mood": "cinema")
# darker surroundings, a warm rim light behind the subject and a soft key from the camera side, so the
# characters pop off a moody background (the Zack-D-style look) instead of everything being evenly lit.
if spec.get("mood") == "cinema":
    if scn.world and scn.world.use_nodes and scn.world.node_tree.nodes.get("Background"):
        scn.world.node_tree.nodes["Background"].inputs["Strength"].default_value *= 0.15
    for o in list(COL.objects):
        if o.type == "LIGHT" and o.data.type in ("SUN", "AREA"):
            o.data.energy *= 0.25
    spec.setdefault("exposure", -0.05)
    away = Vector((-math.sin(ang), math.cos(ang), 0))       # from the camera, through the subject, outwards
    side = Vector((math.cos(ang), math.sin(ang), 0))
    aim_at = tgt + Vector((0, 0, 0.3))
    light("AREA", tgt + away * 1.6 + side * 0.7 + Vector((0, 0, 1.4)), spec.get("rim", 700), "#ffd8a8", size=1.0, aim=aim_at)
    light("AREA", tgt - away * 2.0 - side * 1.4 + Vector((0, 0, 1.2)), spec.get("key", 70), "#fff0dc", size=1.2, aim=aim_at)

scn.render.engine = "CYCLES"
scn.cycles.device = "CPU"
scn.cycles.samples = SAMPLES
scn.cycles.use_adaptive_sampling = True
scn.cycles.adaptive_threshold = 0.05
scn.cycles.use_denoising = True
scn.cycles.max_bounces = 4
scn.cycles.diffuse_bounces = 2
scn.cycles.glossy_bounces = 1
scn.cycles.transparent_max_bounces = 4
scn.render.resolution_x, scn.render.resolution_y = RES
# a little motion blur: makes the low-fps frames blend smoothly after interpolation (more "film", less jitter)
scn.render.use_motion_blur = bool(spec.get("motion_blur", True)) and not STILL
scn.render.motion_blur_shutter = spec.get("shutter", 0.35)
scn.render.fps = FPS
scn.view_settings.view_transform = "AgX"
scn.view_settings.look = spec.get("look_grade", "AgX - Punchy")
scn.view_settings.exposure = spec.get("exposure", 0.35)
scn.render.image_settings.file_format = "PNG"
scn.render.filepath = OUT.rstrip("/") + "/f_"
if STILL:
    frames = [max(1, int(spec["still_at"] * (NF - 1)) + 1) if "still_at" in spec else max(1, NF // 2)]
    for fr in frames:
        scn.frame_set(fr)
        scn.render.filepath = OUT.rstrip("/") + f"/still_{fr:04d}.png"
        bpy.ops.render.render(write_still=True)
else:
    scn.frame_start, scn.frame_end = 1, NF
    bpy.ops.render.render(animation=True)
