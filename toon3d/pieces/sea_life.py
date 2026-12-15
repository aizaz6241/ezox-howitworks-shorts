"""Sea-life pieces (added 2026-12-16 for the immortal-jellyfish Short).

sets:
  underwater — under the sea: blue-teal water that gets darker with distance, sandy rippled floor (z = 0),
               light rays from the surface, drifting sparkles, rocks + swaying seaweed in the back.
               opts: "floor": false (open water, no floor/rocks), "deep": true (darker, bluer), "rays" (count, 6).
props:
  jellyfish  — cute glowing translucent jellyfish (bell ~0.7 m wide incl. skirt, tentacles 0.55 m) with dot eyes,
               red-orange belly (like Turritopsis), pulsing bell + swaying tentacles. Faces the camera (-Y).
               opts: "color" (bell, "#ffb4c8"), "glow" (0.6), "mood": happy|sad|shock,
               "shrink": [u0, u1] (shrinks to nothing between those shot moments), "appear": [u0, u1] (pops in),
               "pulse" (beats/s, 0.8). Expression change mid-shot: two jellyfish at the same spot, one "shrink"
               [0.48, 0.52], the other "appear" [0.48, 0.52].
  jelly_blob — the tiny blob/cyst stage: lumpy pink ball with a red core and sleepy dot eyes, breathing.
               opts: "color", "shrink": [u0, u1], "grow": [u0, u1].
  polyp      — the baby (polyp) stage on the sea floor: a pink root mat with 5 little stalks, each topped by a
               tentacle crown. opts: "grow": [u0, u1] (stalks rise out of the floor), "babies": n (mini jellyfish
               bud off the stalk tops and float up), "babies_from" (0.15), "babies_gap" (0.15), "rise" (1.6 m).
  fish       — chunky cute fish, faces +X (use "rot": 180 to face left), wiggling tail. opts: "color",
               "mouth": true (open mouth).
  tank       — glass aquarium (1.0 x 0.55 x 0.65 m) with water, sand and a small jellyfish inside. Put it on a
               table (z = 0.755). opts: "jelly": false.
"""


def register(H):
    bpy, math = H.bpy, H.math

    def win(u, w):
        if not w:
            return None
        a, b = w
        if u <= a:
            return 0.0
        if u >= b:
            return 1.0
        x = (u - a) / max(1e-6, b - a)
        return x * x * (3 - 2 * x)

    def jelly_mat(col, glow, alpha=0.78):
        return H.M(col, 0.25, emit=glow, alpha=alpha)

    def eyes(parent, y, z, dx, r, mood):
        black = H.M("#1b1420", 0.3)
        white = H.M("#ffffff", 0.2, emit=1.0)
        er = r * (1.25 if mood == "shock" else 1.0)
        for sx in (-1, 1):
            H.ball((sx * dx, y, z), er, black, parent=parent, seg=16)
            H.ball((sx * dx - er * 0.3, y - er * 0.75, z + er * 0.35), er * 0.32, white, parent=parent, seg=8)
            H.ball((sx * dx * 1.55, y * 0.93, z - r * 1.6), r * 0.9, H.M("#ff7c98", 0.5, alpha=0.8),
                   scale=(1, 0.4, 0.6), parent=parent, seg=10)
            if mood == "sad":
                H.box((sx * dx, y - 0.01, z + r * 2.2), (r * 2.4, 0.012, r * 0.5), black,
                      rot=(0, sx * 0.45, 0), parent=parent)
        if mood == "shock":
            bpy.ops.mesh.primitive_torus_add(major_radius=r * 0.75, minor_radius=r * 0.22,
                                             location=(0, y * 0.97, z - r * 2.4), rotation=(math.pi / 2, 0, 0))
            m = bpy.context.object; m.data.materials.append(black); m.parent = parent

    def build_jelly(root, o, size=1.0):
        col = o.get("color", "#ffb4c8"); glow = o.get("glow", 0.6); mood = o.get("mood", "happy")
        pulse = o.get("pulse", 0.8); shrink = o.get("shrink"); appear = o.get("appear"); ph = H.rnd.uniform(0, 6.28)
        body = H.empty("jelly_body", (0, 0, 0), root)
        bell = H.empty("jelly_bell", (0, 0, 0), body)
        R = 0.32
        H.ball((0, 0, 0), R, jelly_mat(col, glow), scale=(1, 1, 0.82), parent=bell, seg=32)
        H.ball((0, 0, -0.02), R * 0.42, H.M("#ff5a3c", 0.4, emit=1.2), scale=(1, 1, 0.8), parent=bell, seg=20)
        bpy.ops.mesh.primitive_torus_add(major_radius=R * 0.93, minor_radius=0.045, location=(0, 0, -R * 0.42))
        sk = bpy.context.object; sk.data.materials.append(jelly_mat(col, glow * 1.3)); sk.parent = bell
        H.ball((0, 0, R * 0.55), R * 0.55, H.M("#ffffff", 0.1, emit=0.4, alpha=0.35), scale=(1.2, 1, 0.5),
               parent=bell, seg=16)
        eyes(bell, -R * 0.9, 0.02, 0.105, 0.042, mood)
        tm = H.M(col, 0.4, emit=glow * 0.9, alpha=0.85)
        piv = []
        n = 16
        for k in range(n):
            a = 2 * math.pi * k / n
            p = H.empty("tent", (math.cos(a) * R * 0.85, math.sin(a) * R * 0.85, -R * 0.45), body)
            L = 0.45 + 0.15 * ((k * 7) % 5) / 4
            H.cyl((0, 0, -L / 2), 0.009, L, tm, parent=p, verts=6)
            piv.append((p, a, L))
        for k in range(4):
            a = 2 * math.pi * k / 4 + 0.4
            p = H.empty("arm", (math.cos(a) * 0.05, math.sin(a) * 0.05, -R * 0.4), body)
            H.cyl((0, 0, -0.16), 0.03, 0.32, H.M("#ff8a7a", 0.4, emit=glow, alpha=0.85), parent=p, verts=8, r2=0.01)
            piv.append((p, a, 0.3))

        def mv(u, t):
            s = 1.0
            if shrink:
                s = max(0.001, 1.0 - win(u, shrink))
            if appear:
                s *= max(0.001, win(u, appear))
            w = math.sin(2 * math.pi * pulse * t + ph)
            body.scale = (s * size,) * 3
            body.location = (0, 0, 0.05 * math.sin(2 * math.pi * 0.35 * t + ph))
        H.key_every_frame(body, mv)
        def mvb(u, t):
            w = math.sin(2 * math.pi * pulse * t + ph)
            bell.scale = (1 + 0.07 * w, 1 + 0.07 * w, 1 - 0.09 * w)
        H.key_every_frame(bell, mvb)
        for p, a, L in piv:
            def mvt(u, t, p=p, a=a, L=L):
                sw = 0.22 * math.sin(2 * math.pi * 0.6 * t + a * 2 + ph)
                rt = 0.0
                if shrink:
                    rt = win(u, shrink)
                p.rotation_euler = (sw * math.cos(a) + 0.15 * math.sin(a), sw * math.sin(a) - 0.15 * math.cos(a), 0)
                p.scale = (1, 1, max(0.001, 1 - rt))
            H.key_every_frame(p, mvt)
        return root

    def jellyfish(root, o):
        return build_jelly(root, o)

    def jelly_blob(root, o):
        col = o.get("color", "#ff9fb4"); shrink = o.get("shrink"); grow = o.get("grow")
        body = H.empty("blob", (0, 0, 0), root)
        H.ball((0, 0, 0.16), 0.22, H.M(col, 0.3, emit=0.5, alpha=0.85), scale=(1.25, 1.15, 0.75), parent=body, seg=28)
        for dx, dz, r in ((-0.14, 0.22, 0.09), (0.15, 0.2, 0.08), (0.02, 0.27, 0.1)):
            H.ball((dx, 0.02, dz), r, H.M(col, 0.3, emit=0.5, alpha=0.85), parent=body, seg=14)
        H.ball((0, 0, 0.16), 0.1, H.M("#ff5a3c", 0.4, emit=1.0), parent=body, seg=14)
        eyes(body, -0.245, 0.17, 0.08, 0.03, o.get("mood", "happy"))

        def mv(u, t):
            s = 1.0
            if grow:
                s *= max(0.001, win(u, grow))
            if shrink:
                s *= max(0.001, 1 - win(u, shrink))
            b = 1 + 0.05 * math.sin(2 * math.pi * 0.5 * t)
            body.scale = (s * b, s * b, s / b)
        H.key_every_frame(body, mv)
        return root

    def polyp(root, o):
        grow = o.get("grow"); nb = int(o.get("babies", 0))
        bf = o.get("babies_from", 0.15); bg = o.get("babies_gap", 0.15); rise = o.get("rise", 1.6)
        H.ball((0, 0, 0), 0.42, H.M("#e88a9a", 0.6), scale=(1.3, 1.0, 0.12), parent=root, seg=24)
        stalk_m = H.M("#f2a2b4", 0.45, emit=0.25, alpha=0.95)
        crown_m = H.M("#ffc2d0", 0.4, emit=0.6, alpha=0.9)
        tops = []
        spots = [(-0.28, 0.05, 0.42, -0.25), (-0.08, -0.1, 0.62, -0.05), (0.15, 0.08, 0.52, 0.18),
                 (0.36, -0.05, 0.36, 0.32), (0.0, 0.2, 0.46, 0.0)]
        stalks = []
        for x, y, h, tilt in spots:
            st = H.empty("stalk", (x, y, 0.02), root)
            st.rotation_euler = (0, tilt, 0)
            H.cyl((0, 0, h / 2), 0.022, h, stalk_m, parent=st, verts=10)
            H.ball((0, 0, h), 0.06, crown_m, scale=(1, 1, 1.2), parent=st, seg=14)
            for k in range(8):
                a = 2 * math.pi * k / 8
                pv = H.empty("ct", (0, 0, h + 0.04), st)
                pv.rotation_euler = (0.9 * math.sin(a), -0.9 * math.cos(a), 0)
                H.cyl((0, 0, 0.06), 0.007, 0.12, crown_m, parent=pv, verts=5)
            stalks.append(st)
            tops.append((x + math.sin(tilt) * h, y, h * math.cos(tilt) + 0.08))
        if grow:
            for i, st in enumerate(stalks):
                def mv(u, t, st=st, i=i):
                    g = win(u, (grow[0] + 0.05 * i, grow[1]))
                    st.scale = (max(0.001, g),) * 3
                H.key_every_frame(st, mv)
        for b in range(nb):
            tx, ty, tz = tops[b % len(tops)]
            hold = H.empty("baby", (tx, ty, tz), root)
            build_jelly(hold, {"glow": 0.8, "pulse": 1.4, "color": o.get("baby_color", "#ffc4d4")}, size=0.28)
            t0 = bf + bg * b

            def mvb(u, t, hold=hold, t0=t0, tx=tx, ty=ty, tz=tz, b=b):
                if u < t0:
                    hold.scale = (0.001,) * 3; hold.location = (tx, ty, tz); return
                p = min(1.0, (u - t0) / 0.12)
                pop = p * p * (3 - 2 * p) * (1 + 0.25 * math.sin(math.pi * p))
                q = max(0.0, u - t0)
                hold.scale = (max(0.001, pop),) * 3
                hold.location = (tx + 0.25 * math.sin(3 * q + b) * q, ty, tz + 0.12 + rise * q)
            H.key_every_frame(hold, mvb)
        return root

    def fish(root, o):
        col = o.get("color", "#ffb23e")
        body = H.empty("fish", (0, 0, 0), root)
        H.ball((0, 0, 0), 0.3, H.M(col, 0.45), scale=(1.45, 0.75, 1.0), parent=body, seg=28)
        H.ball((0.05, 0, -0.08), 0.24, H.M("#fff1d6", 0.5), scale=(1.4, 0.72, 0.7), parent=body, seg=20)
        tail = H.empty("tail", (-0.4, 0, 0), body)
        H.ball((-0.16, 0, 0), 0.2, H.M(col, 0.5), scale=(0.9, 0.18, 1.2), parent=tail, seg=16)
        H.ball((0.02, 0, 0.29), 0.13, H.M(col, 0.5), scale=(1.5, 0.16, 0.6), parent=body, seg=12)
        for sy in (-1, 1):
            H.ball((0.24, sy * 0.19, 0.08), 0.085, H.M("#ffffff", 0.2), parent=body, seg=14)
            H.ball((0.27, sy * 0.25, 0.08), 0.05, H.M("#1b1420", 0.3), parent=body, seg=12)
            H.ball((0.25, sy * 0.285, 0.11), 0.016, H.M("#ffffff", 0.2, emit=1.0), parent=body, seg=6)
        if o.get("mouth", False):
            H.ball((0.43, 0, -0.04), 0.07, H.M("#7a1f2a", 0.5), scale=(0.6, 1, 1.1), parent=body, seg=12)
        else:
            H.ball((0.43, 0, -0.04), 0.03, H.M("#7a1f2a", 0.5), parent=body, seg=8)
        ph = H.rnd.uniform(0, 6)

        def mv(u, t):
            tail.rotation_euler = (0, 0, 0.45 * math.sin(2 * math.pi * 2.2 * t + ph))
        H.key_every_frame(tail, mv)

        def mvb(u, t):
            body.location = (0, 0, 0.04 * math.sin(2 * math.pi * 0.7 * t + ph))
            body.rotation_euler = (0, 0, 0.06 * math.sin(2 * math.pi * 2.2 * t + ph + 1))
        H.key_every_frame(body, mvb)
        return root

    def tank(root, o):
        W, D, Hh = 1.0, 0.55, 0.65
        H.box((0, 0, 0.03), (W + 0.06, D + 0.06, 0.06), H.M("#2a2f3a", 0.4), parent=root)
        H.box((0, 0, 0.09), (W - 0.02, D - 0.02, 0.06), H.M("#e6cf9a", 0.9), parent=root)
        H.box((0, 0, 0.06 + (Hh - 0.08) / 2), (W - 0.02, D - 0.02, Hh - 0.12),
              H.M("#2f9be0", 0.08, emit=0.35, alpha=0.35), parent=root)
        H.box((0, 0, 0.06 + Hh / 2), (W, D, Hh), H.M("#dff4ff", 0.03, alpha=0.12), parent=root)
        H.box((0, 0, Hh + 0.08), (W + 0.06, D + 0.06, 0.04), H.M("#2a2f3a", 0.4), parent=root)
        H.light("POINT", (0, 0, Hh * 0.6), 25, "#8fd6ff", size=0.2)
        if o.get("jelly", True):
            j = H.empty("tank_jelly", (0, -0.05, 0.36), root)
            build_jelly(j, {"glow": 1.0, "pulse": 1.0}, size=0.38)
        return root

    def set_underwater(spec):
        deep = spec.get("deep", False); floor = spec.get("floor", True); nr = int(spec.get("rays", 6))
        top, hor = ("#1e6fa8", "#04182e") if deep else ("#3fb2d6", "#0a3a5e")
        H.sky_dome(top, hor)
        H.world(hor, 0.6)
        H.light("SUN", (0, 0, 10), 3.2, "#cdeeff", rot=(0.25, 0.1, 0))
        H.light("AREA", (0, -3, 4), 250, "#9fdcff", size=4, aim=(0, 1.5, 0.6))
        H.light("AREA", (0, 5, 3), 300, "#59c2ff", size=5, aim=(0, 1.5, 0.8))
        if floor:
            m, N, L, out = H.nodemat("sand")
            tc = H.tex_obj(N)
            wv = N.new("ShaderNodeTexWave"); wv.inputs["Scale"].default_value = 1.2
            wv.inputs["Distortion"].default_value = 4; L.new(tc.outputs["Object"], wv.inputs["Vector"])
            nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3
            L.new(tc.outputs["Object"], nz.inputs["Vector"])
            cr = H.ramp(N, [(0.3, "#b9a47c"), (0.75, "#e3d2a6")]); L.new(nz.outputs["Fac"], cr.inputs["Fac"])
            bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.35
            L.new(wv.outputs["Fac"], bp.inputs["Height"])
            bs = H.principled(N); bs.inputs["Roughness"].default_value = 0.95
            L.new(cr.outputs["Color"], bs.inputs["Base Color"]); L.new(bp.outputs["Normal"], bs.inputs["Normal"])
            L.new(bs.outputs[0], out.inputs["Surface"])
            bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 10, 0))
            bpy.context.object.data.materials.append(m)
            rr = H.rnd
            rock_m = H.M("#5d6b78", 0.85)
            for k in range(9):
                x = rr.uniform(-5, 5); y = rr.uniform(3.0, 9.0); r = rr.uniform(0.25, 0.7)
                H.ball((x, y, r * 0.3), r, rock_m, scale=(1.3, 1, 0.7), seg=14)
            weed = [H.M("#2f9a5a", 0.6), H.M("#5cbf6a", 0.6), H.M("#c25a8a", 0.6)]
            for k in range(14):
                x = rr.uniform(-5, 5); y = rr.uniform(2.6, 9.0)
                for j in range(3):
                    h = rr.uniform(0.6, 1.6)
                    pv = H.empty("weed", (x + j * 0.12, y, 0))
                    H.cyl((0, 0, h / 2), 0.05, h, weed[(k + j) % 3], parent=pv, verts=8, r2=0.012)
                    ph = rr.uniform(0, 6)
                    def mv(u, t, pv=pv, ph=ph):
                        pv.rotation_euler = (0.12 * math.sin(1.3 * t + ph), 0.1 * math.sin(0.9 * t + ph), 0)
                    H.key_every_frame(pv, mv)
        ray_m = H.M("#d8f4ff", 0.5, emit=0.8, alpha=0.05)
        for k in range(nr):
            x = -3 + 6 * k / max(1, nr - 1) + H.rnd.uniform(-0.4, 0.4)
            H.cyl((x, 4 + H.rnd.uniform(-1, 2), 4), H.rnd.uniform(0.25, 0.5), 9, ray_m,
                  rot=(0.15, -0.25 + 0.1 * k / max(1, nr), 0), verts=12, r2=0.05)
        sp_m = H.M("#e8fbff", 0.3, emit=1.5)
        for k in range(45):
            x = H.rnd.uniform(-4, 4); y = H.rnd.uniform(0.5, 8); z = H.rnd.uniform(0.1, 4)
            b = H.ball((x, y, z), H.rnd.uniform(0.008, 0.02), sp_m, seg=6)
            v = H.rnd.uniform(0.05, 0.15)
            def mvs(u, t, b=b, x=x, y=y, z=z, v=v):
                b.location = (x + 0.05 * math.sin(t + y), y, z + v * t)
            H.key_every_frame(b, mvs)
        bub_m = H.M("#f2fbff", 0.05, emit=0.3, alpha=0.4)
        for k in range(10):
            x = H.rnd.uniform(-2.5, 2.5); y = H.rnd.uniform(1.5, 5); z0 = H.rnd.uniform(0, 2)
            b = H.ball((x, y, z0), H.rnd.uniform(0.03, 0.07), bub_m, seg=12)
            def mvb(u, t, b=b, x=x, y=y, z0=z0):
                b.location = (x + 0.06 * math.sin(3 * t + x), y, (z0 + 0.5 * t) % 4.0)
            H.key_every_frame(b, mvb)

    return {"props": {"jellyfish": jellyfish, "jelly_blob": jelly_blob, "polyp": polyp, "fish": fish,
                      "tank": tank},
            "sets": {"underwater": set_underwater}}
