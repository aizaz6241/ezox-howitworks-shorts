"""Ground, water and time pieces (added 2026-12-14).

sets:
  ocean  — open sea to the horizon (no beach), glossy blue water with little waves, painted sky, sun.
           Water surface z = 0; anything below z = 0 is hidden under the water (a char can pop UP out of it).
props:
  hole      — a deep round pit really cut into the set's ground (works on park, street, village, …): rocky wall
              that fades to black, dirt rim, stones. opts: "r" radius (default 1.2), "depth" (6), "glow": true
              (faint warm light deep down). A char can fall in: "fly_to": [x, y, -3] or "path".
  splash    — water bursting up: ~40 droplets flying out on real arcs + 3 ripple rings spreading.
              opts: "at" (0-1 of the shot when it bursts, default 0.1), "power" (1.0).
  stopwatch — big cute floating stopwatch facing the camera, hands racing round (time passing).
              opts: "turns" (minute-hand turns over the shot, default 2). Size ~1 m: use scale.
"""


def register(H):
    bpy, math, Vector = H.bpy, H.math, H.Vector

    def hole(root, o):
        r = o.get("r", 1.2); D = o.get("depth", 6.0)
        bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=r, depth=1.0, location=(0, 0, 0))
        cutter = bpy.context.object; cutter.parent = root
        H.cut_ground(cutter)
        m, N, L, out = H.nodemat("pit_wall")
        tc = H.tex_obj(N); sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sep.inputs[0])
        dk = N.new("ShaderNodeMapRange"); dk.inputs["From Min"].default_value = -2.6; dk.inputs["From Max"].default_value = 0.0
        L.new(sep.outputs["Z"], dk.inputs["Value"])
        nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 4; nz.inputs["Detail"].default_value = 8
        L.new(tc.outputs["Object"], nz.inputs["Vector"])
        rc = H.ramp(N, [(0.3, "#4a3322"), (0.7, "#7a573a")]); L.new(nz.outputs["Fac"], rc.inputs["Fac"])
        sc = N.new("ShaderNodeVectorMath"); sc.operation = "SCALE"
        L.new(rc.outputs["Color"], sc.inputs[0]); L.new(dk.outputs["Result"], sc.inputs["Scale"])
        bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.8; L.new(nz.outputs["Fac"], bp.inputs["Height"])
        bs = H.principled(N); bs.inputs["Roughness"].default_value = 0.95
        L.new(sc.outputs[0], bs.inputs["Base Color"]); L.new(bp.outputs["Normal"], bs.inputs["Normal"])
        L.new(bs.outputs[0], out.inputs["Surface"])
        bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=r, depth=D, end_fill_type="NOTHING", location=(0, 0, 0))
        w = bpy.context.object
        for v in w.data.vertices:
            v.co.z -= D / 2
        w.data.materials.append(m); w.parent = root; bpy.ops.object.shade_smooth()
        H.cyl((0, 0, -D), r, 0.05, H.M("#050404", 1.0), parent=root)
        bpy.ops.mesh.primitive_torus_add(major_radius=r + 0.02, minor_radius=0.07, location=(0, 0, 0.0))
        rim = bpy.context.object; rim.scale = (1, 1, 0.55); rim.data.materials.append(H.M("#5a3f2a", 0.95)); rim.parent = root
        rr = H.rnd
        for k in range(9):
            a = rr.uniform(0, 2 * math.pi); d = r + rr.uniform(0.15, 0.5)
            H.ball((d * math.cos(a), d * math.sin(a), 0.03), rr.uniform(0.06, 0.13), H.M("#8a8580", 0.8),
                   scale=(1.3, 1.0, 0.6), parent=root, seg=10)
        if o.get("glow"):
            H.light("AREA", (root.location.x, root.location.y, -D + 0.5), 120, "#ff8a3a", size=r, aim=(root.location.x, root.location.y, 2))
        return root

    def set_ocean(spec):
        H.outdoor_light()
        m, N, L, out = H.nodemat("sea")
        tc = H.tex_obj(N)
        wv = N.new("ShaderNodeTexWave"); wv.inputs["Scale"].default_value = 1.6; wv.inputs["Distortion"].default_value = 6
        wv.inputs["Detail"].default_value = 3; L.new(tc.outputs["Object"], wv.inputs["Vector"])
        nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.6; L.new(tc.outputs["Object"], nz.inputs["Vector"])
        cr = H.ramp(N, [(0.35, "#0f4f86"), (0.7, "#2a86b8")]); L.new(nz.outputs["Fac"], cr.inputs["Fac"])
        bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.25; L.new(wv.outputs["Fac"], bp.inputs["Height"])
        bs = H.principled(N); bs.inputs["Roughness"].default_value = 0.08
        L.new(cr.outputs["Color"], bs.inputs["Base Color"]); L.new(bp.outputs["Normal"], bs.inputs["Normal"])
        L.new(bs.outputs[0], out.inputs["Surface"])
        bpy.ops.mesh.primitive_plane_add(size=110, location=(0, 25, 0))
        sea = bpy.context.object; sea.data.materials.append(m)

    def splash(root, o):
        at = o.get("at", 0.1); pw = o.get("power", 1.0); rr = H.rnd
        drop_m = H.M("#e6f6ff", 0.08, emit=0.25)
        t0 = at * (H.NF - 1) / H.FPS
        for k in range(40):
            a = rr.uniform(0, 2 * math.pi); vh = rr.uniform(0.8, 2.4) * pw; vz = rr.uniform(2.5, 5.0) * pw
            rad = rr.uniform(0.035, 0.09)
            d = H.ball((0, 0, 0), rad, drop_m, parent=root, seg=10)
            def mv(u, t, d=d, a=a, vh=vh, vz=vz):
                tr = t - t0
                if tr < 0:
                    d.location = (0, 0, 0); d.scale = (0.001,) * 3; return
                z = vz * tr - 4.9 * tr * tr
                d.location = (math.cos(a) * vh * tr, math.sin(a) * vh * tr, max(z, -0.2))
                d.scale = (1, 1, 1.4) if z > -0.05 else (0.001,) * 3
            H.key_every_frame(d, mv)
        ring_m = H.M("#eaf7ff", 0.3, emit=0.15)
        for j in range(3):
            bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.03, location=(0, 0, 0.02))
            rg = bpy.context.object; rg.data.materials.append(ring_m); rg.parent = root
            def mv(u, t, rg=rg, j=j):
                tr = t - t0 - 0.25 * j
                s = 0.001 if tr < 0 else 0.3 + 1.6 * tr
                rg.scale = (s, s, 1 if tr >= 0 else 0.001)
            H.key_every_frame(rg, mv)
        foam = H.ball((0, 0, 0), 0.45, H.M("#f4fbff", 0.4), scale=(1, 1, 0.5), parent=root, seg=20)
        def mvf(u, t):
            tr = t - t0
            s = 0.001 if tr < 0 else max(0.001, 1.0 - 0.5 * tr)
            foam.scale = (s * 1.2, s * 1.2, s * 0.5)
        H.key_every_frame(foam, mvf)
        return root

    def stopwatch(root, o):
        turns = o.get("turns", 2.0)
        face = H.cyl((0, 0, 0), 0.5, 0.12, H.M("#fbfaf5", 0.35), rot=(math.pi / 2, 0, 0), parent=root, verts=48)
        bpy.ops.mesh.primitive_torus_add(major_radius=0.5, minor_radius=0.07, location=(0, 0, 0), rotation=(math.pi / 2, 0, 0))
        rim = bpy.context.object; rim.data.materials.append(H.M("#e8403a", 0.35)); rim.parent = root
        H.cyl((0, 0, 0.62), 0.07, 0.12, H.M("#e8403a", 0.35), parent=root)
        H.cyl((0, 0, 0.71), 0.12, 0.06, H.M("#f2c14e", 0.3, 0.5), parent=root)
        for k in range(12):
            a = k * math.pi / 6
            H.box((0.4 * math.sin(a), -0.065, 0.4 * math.cos(a)), (0.03, 0.01, 0.07 if k % 3 else 0.11), H.M("#2a2a33"),
                  rot=(0, a, 0), parent=root)
        for spd, ln, wd, col in ((1.0, 0.36, 0.035, "#2a2a33"), (12.0, 0.42, 0.016, "#e8403a")):
            pv = H.empty("hand", (0, -0.075, 0), root)
            H.box((0, 0, ln / 2 - 0.04), (wd, 0.012, ln), H.M(col, 0.4), parent=pv)
            def mv(u, t, pv=pv, spd=spd):
                pv.rotation_euler = (0, 2 * math.pi * turns * spd * u, 0)
            H.key_every_frame(pv, mv)
        H.ball((0, -0.085, 0), 0.035, H.M("#2a2a33"), parent=root)
        return root

    return {"props": {"hole": hole, "splash": splash, "stopwatch": stopwatch}, "sets": {"ocean": set_ocean}}
