"""Earth & space pieces (added 2026-12-14 for 'What if you fell through the Earth').

sets:
  space   — black sky full of stars + a faint purple nebula, warm sun key light from the left.
            opts: "sun": energy (default 5)
  tunnel  — you are INSIDE a vertical shaft through the planet, falling. The rock walls rush UP past the camera.
            Wall colour follows real depth: brown crust -> red mantle -> glowing orange/yellow core, with strata
            lines and glowing rings every 5 m (speed cue). opts: "depth": metres already fallen at shot start
            (0 = crust, ~40 = mantle, ~70 = core glow), "speed": [v_start, v_end] in m/s of wall movement
            (accelerating [2, 14] = "faster and faster", decelerating [14, 3] = "gravity slows you").
            Put the falling char at pos [0, 0], z 0 (pose "fall"/"float"); camera INSIDE the tube: dist <= 1.9.
props:
  earth     — realistic toy planet: oceans, land, polar caps, clouds, blue atmosphere glow.
              opts: "r" radius (default 1), "turns": texture rotation over the shot (default 0.08)
  earth_cut — the same planet with a quarter wedge cut out (facing the camera at -Y) showing real layers:
              crust, mantle (red), outer core (orange glow), inner core (yellow-white glow), and a glowing tunnel
              straight through the centre. opts: "r", "turns", "traveler": "drop" (a glowing orange 'you' dot
              falls pole to pole, fastest at the centre — real gravity-tunnel motion) | "bounce" (falls and comes back)
              | none. Place at z = r so it floats; camera target = its centre, angle 0…30 shows the cut best.
"""


def register(H):
    bpy, math, Vector = H.bpy, H.math, H.Vector

    def mixrgb(N, L, fac, a, b, blend="MIX"):
        n = N.new("ShaderNodeMix"); n.data_type = "RGBA"; n.blend_type = blend
        if isinstance(fac, float):
            n.inputs[0].default_value = fac
        else:
            L.new(fac, n.inputs[0])
        for sock, v in ((n.inputs[6], a), (n.inputs[7], b)):
            if isinstance(v, str):
                sock.default_value = (*H.hexrgb(v), 1)
            else:
                L.new(v, sock)
        return n.outputs[2]

    def spin_mapping(mp, turns):
        if not turns:
            return
        for f in range(1, H.NF + 1, 2):
            u = (f - 1) / max(1, H.NF - 1)
            mp.inputs["Rotation"].default_value[2] = 2 * math.pi * turns * u
            mp.inputs["Rotation"].keyframe_insert("default_value", frame=f)

    def earth_material(turns):
        m, N, L, out = H.nodemat("earth_surface")
        tc = H.tex_obj(N); mp = N.new("ShaderNodeMapping"); L.new(tc.outputs["Object"], mp.inputs["Vector"])
        spin_mapping(mp, turns)
        nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.5
        nz.inputs["Detail"].default_value = 12; nz.inputs["Roughness"].default_value = 0.6
        L.new(mp.outputs["Vector"], nz.inputs["Vector"])
        land = H.ramp(N, [(0.0, "#08285c"), (0.46, "#14549f"), (0.505, "#2f8fc4"), (0.52, "#d8c48c"),
                          (0.54, "#55a443"), (0.62, "#2e7433"), (0.71, "#86693f"), (0.78, "#a39684")])
        L.new(nz.outputs["Fac"], land.inputs["Fac"])
        sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sep.inputs[0])
        ab = N.new("ShaderNodeMath"); ab.operation = "ABSOLUTE"; L.new(sep.outputs["Z"], ab.inputs[0])
        pole = N.new("ShaderNodeMapRange"); pole.inputs["From Min"].default_value = 0.8
        pole.inputs["From Max"].default_value = 0.86; L.new(ab.outputs[0], pole.inputs["Value"])
        col = mixrgb(N, L, pole.outputs["Result"], land.outputs["Color"], "#f4f8ff")
        rough = N.new("ShaderNodeMapRange"); rough.inputs["From Min"].default_value = 0.5
        rough.inputs["From Max"].default_value = 0.53; rough.inputs["To Min"].default_value = 0.22
        rough.inputs["To Max"].default_value = 0.85; L.new(nz.outputs["Fac"], rough.inputs["Value"])
        bs = H.principled(N); L.new(col, bs.inputs["Base Color"]); L.new(rough.outputs["Result"], bs.inputs["Roughness"])
        L.new(bs.outputs[0], out.inputs["Surface"])
        return m

    def clouds_material(turns):
        m, N, L, out = H.nodemat("clouds")
        tc = H.tex_obj(N); mp = N.new("ShaderNodeMapping"); L.new(tc.outputs["Object"], mp.inputs["Vector"])
        mp.inputs["Location"].default_value = (3.1, 1.7, 0.4)
        spin_mapping(mp, turns * 1.3)
        nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.2; nz.inputs["Detail"].default_value = 8
        L.new(mp.outputs["Vector"], nz.inputs["Vector"])
        r = H.ramp(N, [(0.52, "#000000"), (0.64, "#ffffff")]); L.new(nz.outputs["Fac"], r.inputs["Fac"])
        tr = N.new("ShaderNodeBsdfTransparent"); wh = H.principled(N)
        wh.inputs["Base Color"].default_value = (1, 1, 1, 1); wh.inputs["Roughness"].default_value = 1.0
        mx = N.new("ShaderNodeMixShader"); L.new(r.outputs["Color"], mx.inputs[0])
        L.new(tr.outputs[0], mx.inputs[1]); L.new(wh.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs["Surface"])
        return m

    def atmo_material():
        m, N, L, out = H.nodemat("atmosphere")
        lw = N.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.35
        r = H.ramp(N, [(0.0, "#000000"), (0.55, "#101010"), (1.0, "#ffffff")]); L.new(lw.outputs["Facing"], r.inputs["Fac"])
        tr = N.new("ShaderNodeBsdfTransparent"); em = N.new("ShaderNodeEmission")
        em.inputs["Color"].default_value = (*H.hexrgb("#6fb8ff"), 1); em.inputs["Strength"].default_value = 3.0
        mx = N.new("ShaderNodeMixShader"); L.new(r.outputs["Color"], mx.inputs[0])
        L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs["Surface"])
        return m

    def sphere(r, mat, parent, seg=96, smooth=True):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=seg, ring_count=seg // 2, location=(0, 0, 0))
        o = bpy.context.object; o.data.materials.append(mat); o.parent = parent
        if smooth:
            bpy.ops.object.shade_smooth()
        return o

    def earth(root, o):
        r = o.get("r", 1.0); turns = o.get("turns", 0.08)
        sphere(r, earth_material(turns), root)
        c = sphere(r * 1.012, clouds_material(turns), root, seg=64); c.visible_shadow = False
        a = sphere(r * 1.05, atmo_material(), root, seg=64); a.visible_shadow = False
        return root

    def layer_mat(name, col, emit=0.0, noise_col=None):
        m, N, L, out = H.nodemat(name)
        bs = H.principled(N); bs.inputs["Roughness"].default_value = 0.8
        if noise_col:
            tc = H.tex_obj(N); nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 6
            nz.inputs["Detail"].default_value = 6; L.new(tc.outputs["Object"], nz.inputs["Vector"])
            c = mixrgb(N, L, nz.outputs["Fac"], col, noise_col)
            L.new(c, bs.inputs["Base Color"])
            if emit:
                L.new(c, bs.inputs["Emission Color"])
        else:
            bs.inputs["Base Color"].default_value = (*H.hexrgb(col), 1)
            bs.inputs["Emission Color"].default_value = (*H.hexrgb(col), 1)
        bs.inputs["Emission Strength"].default_value = emit
        L.new(bs.outputs[0], out.inputs["Surface"])
        return m

    def earth_cut(root, o):
        r = o.get("r", 1.0); turns = o.get("turns", 0.0)
        layers = [  # (radius fraction, surface material, cut-face material)  — real proportions
            (1.0, earth_material(turns), layer_mat("crust", "#7b5a3a", 0.0, "#5c3f27")),
            (0.965, layer_mat("mantle_s", "#b7411c"), layer_mat("mantle", "#c2441b", 0.35, "#8e2a12")),
            (0.546, layer_mat("ocore_s", "#f08a1e", 1.5), layer_mat("ocore", "#f07a14", 0.9, "#ff9a2a")),
            (0.19, layer_mat("icore_s", "#fff0a0", 5.0), layer_mat("icore", "#ffd84a", 2.2, "#ffe98a")),
        ]
        for i, (fr, smat, cmat) in enumerate(layers):
            s = sphere(r * fr, smat, root, seg=96 if i == 0 else 64)
            eps = 0.006 * r * i
            bpy.ops.mesh.primitive_cube_add(size=1, location=(r * 1.2 + eps, -r * 1.2 - eps, 0))
            cut = bpy.context.object; cut.scale = (r * 2.4, r * 2.4, r * 3); cut.parent = root
            cut.data.materials.append(cmat)
            cut.hide_render = True; cut.display_type = "WIRE"
            mod = s.modifiers.new("cut", "BOOLEAN"); mod.operation = "DIFFERENCE"; mod.object = cut
            mod.solver = "EXACT"; mod.material_mode = "TRANSFER"
        c = sphere(r * 1.012, clouds_material(turns), root, seg=64); c.visible_shadow = False
        bpy.ops.mesh.primitive_cube_add(size=1, location=(r * 1.2, -r * 1.2, 0))
        cc = bpy.context.object; cc.scale = (r * 2.4, r * 2.4, r * 3); cc.parent = root; cc.hide_render = True
        m = c.modifiers.new("cut", "BOOLEAN"); m.operation = "DIFFERENCE"; m.object = cc; m.solver = "EXACT"
        a = sphere(r * 1.05, atmo_material(), root, seg=64); a.visible_shadow = False
        # the tunnel: a glowing shaft straight through the centre, pole to pole
        tun = H.cyl((0.035 * r, -0.035 * r, 0), 0.022 * r, 2.06 * r, H.emit_mat("#8fe6ff", 4.0), parent=root)
        trav = o.get("traveler")
        if trav:
            dot = H.ball((0.05 * r, -0.05 * r, r), 0.06 * r, H.emit_mat("#ff7a2e", 8.0), parent=root)
            def mv(u, t):
                ph = math.pi * u if trav == "drop" else 2 * math.pi * u
                dot.location = (0.05 * r, -0.05 * r, r * 1.02 * math.cos(ph))
            H.key_every_frame(dot, mv)
        return root

    def set_space(spec):
        w = bpy.data.worlds.new("space"); H.scn.world = w; w.use_nodes = True
        N, L = w.node_tree.nodes, w.node_tree.links
        bg = N["Background"]; out = N["World Output"]
        tc = N.new("ShaderNodeTexCoord")
        vo = N.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = 160
        L.new(tc.outputs["Generated"], vo.inputs["Vector"])
        st = N.new("ShaderNodeMapRange"); st.inputs["From Min"].default_value = 0.0
        st.inputs["From Max"].default_value = 0.03; st.inputs["To Min"].default_value = 1.0
        st.inputs["To Max"].default_value = 0.0; L.new(vo.outputs["Distance"], st.inputs["Value"])
        pw = N.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 3.0
        L.new(st.outputs["Result"], pw.inputs[0])
        nb = N.new("ShaderNodeTexNoise"); nb.inputs["Scale"].default_value = 1.4; nb.inputs["Detail"].default_value = 6
        L.new(tc.outputs["Generated"], nb.inputs["Vector"])
        neb = H.ramp(N, [(0.42, "#02030a"), (0.62, "#1c1446"), (0.75, "#2b2a6e")]); L.new(nb.outputs["Fac"], neb.inputs["Fac"])
        col = mixrgb(N, L, pw.outputs[0], neb.outputs["Color"], "#ffffff")
        L.new(col, bg.inputs["Color"]); bg.inputs["Strength"].default_value = 1.0
        H.light("SUN", (-6, -6, 5), spec.get("sun", 5.0), "#fff2dc", size=2, rot=(math.radians(55), 0, math.radians(-50)))
        H.light("AREA", (5, -3, -2), 60, "#5a7bff", size=6, aim=(0, 0, 1))

    def set_tunnel(spec):
        R = spec.get("tube_r", 2.4); d0 = spec.get("depth", 0.0); v0, v1 = spec.get("speed", [2.0, 12.0])
        H.world("#000000", 0.0)
        m, N, L, out = H.nodemat("shaft_rock")
        tc = H.tex_obj(N); sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sep.inputs[0])
        dep = N.new("ShaderNodeMapRange"); dep.inputs["From Min"].default_value = -110
        dep.inputs["From Max"].default_value = 0; dep.inputs["To Min"].default_value = 1; dep.inputs["To Max"].default_value = 0
        L.new(sep.outputs["Z"], dep.inputs["Value"])
        cr = H.ramp(N, [(0.0, "#6e4d33"), (0.12, "#7c4329"), (0.3, "#93311a"), (0.48, "#bb3f1a"),
                        (0.6, "#d9520f"), (0.7, "#f07f12"), (0.8, "#ffb52e")])
        L.new(dep.outputs["Result"], cr.inputs["Fac"])
        wv = N.new("ShaderNodeTexWave"); wv.wave_type = "BANDS"; wv.bands_direction = "Z"
        wv.inputs["Scale"].default_value = 0.35; wv.inputs["Distortion"].default_value = 5; wv.inputs["Detail"].default_value = 4
        L.new(tc.outputs["Object"], wv.inputs["Vector"])
        sh = N.new("ShaderNodeMapRange"); sh.inputs["To Min"].default_value = 0.5; sh.inputs["To Max"].default_value = 1.0
        L.new(wv.outputs["Fac"], sh.inputs["Value"])
        mul = N.new("ShaderNodeVectorMath"); mul.operation = "SCALE"
        L.new(cr.outputs["Color"], mul.inputs[0]); L.new(sh.outputs["Result"], mul.inputs["Scale"])
        em = N.new("ShaderNodeMapRange"); em.inputs["From Min"].default_value = 0.42; em.inputs["From Max"].default_value = 0.8
        em.inputs["To Min"].default_value = 0.0; em.inputs["To Max"].default_value = 0.9
        L.new(dep.outputs["Result"], em.inputs["Value"])
        nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 2.5; nz.inputs["Detail"].default_value = 8
        L.new(tc.outputs["Object"], nz.inputs["Vector"])
        bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.7; L.new(nz.outputs["Fac"], bp.inputs["Height"])
        bs = H.principled(N); bs.inputs["Roughness"].default_value = 0.9
        L.new(mul.outputs[0], bs.inputs["Base Color"]); L.new(mul.outputs[0], bs.inputs["Emission Color"])
        L.new(em.outputs["Result"], bs.inputs["Emission Strength"]); L.new(bp.outputs["Normal"], bs.inputs["Normal"])
        L.new(bs.outputs[0], out.inputs["Surface"])
        bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=R, depth=170, end_fill_type="NOTHING", location=(0, 0, 0))
        wall = bpy.context.object; wall.data.materials.append(m); bpy.ops.object.shade_smooth()
        # recentre so local z runs +20 (top) … -150 (deep)
        for v in wall.data.vertices:
            v.co.z -= 65
        ring_m = H.emit_mat("#ffcf86", 3.5)
        for k in range(34):
            bpy.ops.mesh.primitive_torus_add(major_radius=R - 0.06, minor_radius=0.045, location=(0, 0, 15 - 5 * k))
            rg = bpy.context.object; rg.data.materials.append(ring_m); rg.parent = wall
        T = H.NF / H.FPS
        for f in range(1, H.NF + 1):
            t = (f - 1) / H.FPS
            wall.location = (0, 0, d0 + v0 * t + 0.5 * (v1 - v0) / max(T, 0.1) * t * t)
            wall.keyframe_insert("location", frame=f)
        # light: a soft key on the faller + the deep glow coming up from below
        glow = "#ff8a3a" if d0 < 45 else "#ffd27a"
        H.light("AREA", (0.9, -1.4, 1.4), 90, "#fff0e0", size=0.8, aim=(0, 0, 0.4))
        H.light("AREA", (0, 0, -6), 900 if d0 < 45 else 220, glow, size=3, aim=(0, 0, 0))
        H.light("AREA", (-1.2, 0.8, 2.5), 60, "#9fb6ff", size=1.0, aim=(0, 0, 0.4))

    return {"props": {"earth": earth, "earth_cut": earth_cut},
            "sets": {"space": set_space, "tunnel": set_tunnel}}
