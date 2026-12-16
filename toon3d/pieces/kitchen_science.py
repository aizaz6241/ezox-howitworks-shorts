"""Kitchen-science pieces (added 2026-12-16 for the microwave / melted-chocolate Short).

sets:
  molecules — "inside your food": warm dark backdrop with soft bokeh, ~18 cute water molecules (red O with dot
              eyes + two white H) drifting at different depths and twisting back and forth.
              opts: "heat": [u0, u1] (twisting speeds up, an orange glow + rising heat sparks fade in),
              "wiggle" (base twists/s, 2.5), "count" (18).
props (all face the camera = -Y, origin on the floor/table top):
  microwave — cute modern microwave 0.62 x 0.42 x 0.38 m: body, dark glass door with handle, keypad, glowing
              interior with turntable + bowl. opts: "on" (true: warm light inside), "color" ("#f2efe8"),
              "door_open": [u0, u1] (door swings open), "steam": true (wisps rise out of the bowl),
              "xray": true (door glass clear, inside brighter) + "waves": true (glowing zig-zag waves inside).
  choc_bar  — chocolate bar 0.18 x 0.075 x 0.02 m in a red wrapper, half unwrapped. opts: "melt": [u0, u1]
              (bar sags + chocolate drips grow down), "upright": true (stands on its short edge, e.g. in a pocket).
  radar     — 1940s radar/magnetron rig, 0.9 wide x 1.45 m tall: grey cabinet with dials and a vent, a copper
              magnetron with cooling fins glowing orange, a small dish on top. opts: "glow" (1.0), "hum": true (dish
              turns slowly, lights blink).
  popcorn   — bowl of kernels; kernels pop into white puffs and jump out on real arcs. opts: "at" (0.15),
              "count" (14), "gap" (0.04 s between pops).
  egg_boom  — metal kettle with a hole in the side and an egg peeking out of the top; at "at" the egg bursts:
              shell bits + yolk blobs fly and a yolk splat pops onto the spot "splat": [dx, dy, dz] (root-local,
              e.g. the friend's face). opts: "at" (0.35), "splat".
  molecule  — one big cute water molecule (hero close-up). opts: "wiggle" (twists/s, 3), "heat": [u0, u1].
  waves     — 4 glowing zig-zag microwave beams travelling +X. opts: "length" (1.2), "color" ("#ffd36a").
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

    def dur():
        return (H.NF - 1) / H.FPS

    def face(parent, loc, r, mood="happy"):
        x, y, z = loc
        black = H.M("#1b1420", 0.3); white = H.M("#ffffff", 0.2, emit=1.0)
        er = r * (1.25 if mood == "shock" else 1.0)
        for sx in (-1, 1):
            H.ball((x + sx * r * 2.3, y, z), er, black, parent=parent, seg=14)
            H.ball((x + sx * r * 2.3 - er * 0.3, y - er * 0.7, z + er * 0.35), er * 0.32, white, parent=parent, seg=8)
            H.ball((x + sx * r * 3.6, y + r * 0.3, z - r * 1.5), r * 0.85, H.M("#ff7c98", 0.5, alpha=0.85),
                   scale=(1, 0.4, 0.6), parent=parent, seg=10)
        bpy.ops.mesh.primitive_torus_add(major_radius=r * 0.9, minor_radius=r * 0.22,
                                         location=(x, y, z - r * 1.6), rotation=(math.pi / 2, 0, 0))
        m = bpy.context.object; m.data.materials.append(black); m.parent = parent
        if mood != "shock":
            m.scale = (1, 1, 0.55)

    # ------------------------------------------------------------ microwave
    def microwave(root, o):
        W, D, Ht = 0.62, 0.42, 0.38
        body = H.M(o.get("color", "#f2efe8"), 0.35)
        # hollow shell: the cavity (x -0.28..0.15) is open at the front so the bowl shows through the glass
        H.box((0, 0, 0.015), (W, D, 0.03), body, bevel=0.01, parent=root)
        H.box((0, 0, Ht - 0.015), (W, D, 0.03), body, bevel=0.01, parent=root)
        H.box((-W / 2 + 0.015, 0, Ht / 2), (0.03, D, Ht), body, bevel=0.01, parent=root)
        H.box((0, D / 2 - 0.015, Ht / 2), (W, 0.03, Ht), body, bevel=0.01, parent=root)
        H.box((W / 2 - 0.08, 0, Ht / 2), (0.16, D, Ht), body, bevel=0.01, parent=root)
        for sx in (-1, 1):
            H.box((sx * 0.24, 0.0, -0.0), (0.05, 0.05, 0.02), H.M("#2a2a2a"), parent=root)
        xray = o.get("xray", False); on = o.get("on", True)
        # interior box (visible through the glass)
        inner = H.M("#fff1c9", 0.5, emit=0.7 if on else 0.0)
        lin = H.M("#cfc7b6", 0.6)
        H.box((-0.065, D / 2 - 0.035, Ht / 2), (0.43, 0.01, Ht - 0.06), lin, parent=root)
        H.box((-0.065, 0.0, 0.032), (0.43, D - 0.04, 0.004), lin, parent=root)
        H.box((-0.065, 0.0, Ht - 0.034), (0.3, D - 0.12, 0.004), inner, parent=root)
        tt = H.cyl((-0.07, 0.0, 0.055), 0.15, 0.012, H.M("#eef6ff", 0.1, alpha=0.6), parent=root, verts=32)
        bowl = H.cyl((-0.07, 0.0, 0.1), 0.085, 0.08, H.M("#4aa3df", 0.4), parent=root, verts=28, r2=0.06)
        H.cyl((-0.07, 0.0, 0.135), 0.078, 0.01, H.M("#e8a23a", 0.5), parent=root, verts=28)
        spin = H.empty("tt", (-0.07, 0.0, 0.0), root)
        tt.parent = spin; tt.location = (0, 0, 0.055)
        def mv_tt(u, t):
            spin.rotation_euler = (0, 0, 0.8 * t)
        H.key_every_frame(spin, mv_tt)
        if on:
            H.light("POINT", (root.location.x - 0.07 * root.scale.x, root.location.y, root.location.z + 0.25 * root.scale.z),
                    18 * (2.2 if xray else 1.0) * root.scale.x ** 2, "#ffcf7a", size=0.1)
        # door (hinged on the left edge)
        hinge = H.empty("door", (-W / 2, -D / 2 - 0.005, 0), root)
        glass = H.M("#1d2228", 0.05, alpha=0.12 if xray else 0.55)
        fr = H.M("#3b3f45", 0.4)   # door = frame + see-through glass (so the inside shows)
        H.box((0.22, -0.01, Ht - 0.035), (0.44, 0.02, 0.05), fr, bevel=0.006, parent=hinge)
        H.box((0.22, -0.01, 0.035), (0.44, 0.02, 0.05), fr, bevel=0.006, parent=hinge)
        H.box((0.02, -0.01, Ht / 2), (0.04, 0.02, Ht - 0.04), fr, bevel=0.006, parent=hinge)
        H.box((0.42, -0.01, Ht / 2), (0.04, 0.02, Ht - 0.04), fr, bevel=0.006, parent=hinge)
        H.box((0.22, -0.01, Ht / 2), (0.36, 0.008, Ht - 0.1), glass, parent=hinge)
        H.box((0.42, -0.05, Ht / 2), (0.025, 0.03, Ht - 0.12), H.M("#c9c9c9", 0.2, 0.8), bevel=0.008, parent=hinge)
        dw = o.get("door_open")
        def mv_door(u, t):
            k = win(u, dw) if dw else 0.0
            hinge.rotation_euler = (0, 0, -1.9 * k)
        H.key_every_frame(hinge, mv_door)
        # control panel
        H.box((0.23, -D / 2 - 0.004, Ht / 2), (0.13, 0.01, Ht - 0.06), H.M("#2c3036", 0.4), parent=root)
        H.box((0.23, -D / 2 - 0.012, Ht - 0.07), (0.1, 0.006, 0.04), H.emit_mat("#7dffb0", 1.6), parent=root)
        for r_ in range(3):
            for c in range(3):
                H.cyl((0.205 + c * 0.025, -D / 2 - 0.012, 0.2 - r_ * 0.03), 0.009, 0.008, H.M("#d8dde3", 0.3),
                      rot=(math.pi / 2, 0, 0), parent=root, verts=12)
        H.cyl((0.23, -D / 2 - 0.014, 0.07), 0.022, 0.012, H.M("#e8403a", 0.35), rot=(math.pi / 2, 0, 0), parent=root)
        if o.get("waves"):
            for k in range(3):
                wv = H.empty("mwv", (-0.26, -0.06, 0.15 + 0.06 * k), root)
                waves_into(wv, {"length": 0.38, "amp": 0.03, "n": 16, "r": 0.012, "speed": 0.4,
                                "color": "#ff8a1a", "strength": 4.0, "phase": k * 1.3})
        if o.get("steam"):
            steam(root, (-0.07, 0.0, 0.14), o.get("steam_from", 0.0))
        return root

    def steam(root, at, u_from=0.0):
        rr = H.rnd; m = H.M("#ffffff", 0.6, emit=0.4, alpha=0.35)
        T = dur()
        for k in range(9):
            b = H.ball(at, rr.uniform(0.025, 0.045), m, parent=root, seg=10)
            off = rr.uniform(0, 1.2); dx = rr.uniform(-0.04, 0.04)
            def mv(u, t, b=b, off=off, dx=dx):
                if u < u_from:
                    b.scale = (0.001,) * 3; return
                p = ((t + off) % 1.2) / 1.2
                b.location = (at[0] + dx + 0.03 * math.sin(6 * p + off), at[1], at[2] + 0.45 * p)
                s = (0.6 + 1.6 * p) * (1 - p) * 1.6
                b.scale = (max(s, 0.001),) * 3
            H.key_every_frame(b, mv)

    # ------------------------------------------------------------ chocolate
    def choc_bar(root, o):
        piv = H.empty("choc", (0, 0, 0), root)
        up = bool(o.get("upright"))
        if up:   # long side vertical, wrapper up (sticks out of a pocket), chocolate down, top faces camera
            piv.rotation_euler = (math.pi / 2, math.pi / 2, 0)
        choc = H.M("#5a3220", 0.35)
        bar = H.empty("bar", (0, 0, 0), piv)
        H.box((0.03, 0, 0.012), (0.12, 0.075, 0.02), choc, bevel=0.004, parent=bar)
        for i in range(3):
            for j in range(2):
                H.box((-0.005 + i * 0.037, -0.019 + j * 0.038, 0.024), (0.032, 0.033, 0.006), H.M("#6b3d27", 0.3),
                      bevel=0.003, parent=bar)
        H.box((-0.06, 0, 0.012), (0.075, 0.08, 0.026), H.M("#d6283a", 0.4), bevel=0.004, parent=bar)
        H.box((-0.06, -0.041, 0.012), (0.03, 0.003, 0.016), H.M("#f6d24a", 0.3, 0.6), parent=bar)
        mw = o.get("melt")
        drips = []
        if mw:
            dm = H.M("#4a2818", 0.15)
            for k, (dx, dy) in enumerate(((0.07, -0.03), (0.04, 0.035), (0.085, 0.02), (0.0, -0.038))):
                d = H.ball((dx, dy, 0.0), 0.012, dm, scale=(1, 1, 1), parent=piv, seg=10)
                drips.append((d, dx, dy, k))
            puddle = H.ball((0.04, 0, -0.002), 0.07, dm, scale=(1.3, 1, 0.08), parent=piv, seg=16)
            if up:
                puddle.hide_render = True
        def mv(u, t):
            k = win(u, mw) if mw else 0.0
            bar.scale = (1 + 0.12 * k, 1 + 0.08 * k, 1 - 0.45 * k)
            bar.rotation_euler = (0, 0 if up else 0.18 * k, 0)
        H.key_every_frame(bar, mv)
        for d, dx, dy, i in drips:
            def mvd(u, t, d=d, dx=dx, dy=dy, i=i):
                k = win(u, (mw[0] + 0.05 * i, mw[1])) if mw else 0
                if up:   # drips run down the shirt = local +x, on the front face (local +z)
                    d.scale = (max(0.001, 0.4 + 3.2 * k), max(0.001, 0.6 + 0.5 * k), max(0.001, 0.6 + 0.3 * k))
                    d.location = (0.09 + 0.03 * k * (1 + 0.5 * i), dy, 0.02)
                else:
                    d.scale = (max(0.001, 0.6 + 0.5 * k), max(0.001, 0.6 + 0.5 * k), max(0.001, 0.4 + 3.2 * k))
                    d.location = (dx, dy, -0.025 * k * (1 + 0.4 * i))
            H.key_every_frame(d, mvd)
        if mw:
            def mvp(u, t):
                k = win(u, mw) if mw else 0
                s = max(0.001, k)
                puddle.scale = (1.3 * s, 1 * s, 0.08)
            H.key_every_frame(puddle, mvp)
        return root

    # ------------------------------------------------------------ radar rig
    def radar(root, o):
        g = o.get("glow", 1.0)
        cab = H.M("#7d8a86", 0.55, 0.3); dark = H.M("#2d3432", 0.5)
        H.box((0, 0, 0.55), (0.9, 0.5, 1.1), cab, bevel=0.02, parent=root)
        H.box((0, -0.255, 0.3), (0.7, 0.01, 0.3), dark, parent=root)
        for k in range(6):
            H.box((0, -0.262, 0.2 + k * 0.04), (0.62, 0.008, 0.012), H.M("#5a6462", 0.5), parent=root)
        dial_m = H.M("#f4efe0", 0.4, emit=0.5)
        for k, x in enumerate((-0.27, 0.0, 0.27)):
            H.cyl((x, -0.26, 0.82), 0.085, 0.02, H.M("#3a3f3e", 0.4, 0.6), rot=(math.pi / 2, 0, 0), parent=root, verts=28)
            H.cyl((x, -0.272, 0.82), 0.07, 0.01, dial_m, rot=(math.pi / 2, 0, 0), parent=root, verts=28)
            nd = H.empty("needle", (x, -0.28, 0.82), root)
            H.box((0, 0, 0.03), (0.006, 0.004, 0.06), H.M("#d6283a"), parent=nd)
            def mvn(u, t, nd=nd, k=k):
                nd.rotation_euler = (0, 0.7 * math.sin(2.2 * t + k), 0)
            H.key_every_frame(nd, mvn)
        bl = []
        for k, (x, col) in enumerate(((-0.3, "#ff4a3a"), (-0.18, "#5cff8a"), (0.3, "#ffd34a"))):
            bl.append(H.ball((x, -0.255, 0.62), 0.022, H.emit_mat(col, 2.0 * g), parent=root, seg=10))
        # magnetron on top: copper block with fins + glowing core
        cu = H.M("#c8743a", 0.3, 0.9)
        H.cyl((0, 0, 1.22), 0.13, 0.22, cu, parent=root, verts=32)
        for k in range(7):
            H.cyl((0, 0, 1.12 + k * 0.033), 0.19, 0.008, H.M("#d58a4e", 0.3, 0.9), parent=root, verts=32)
        H.ball((0, -0.12, 1.22), 0.05, H.emit_mat("#ff9a3a", 2.2 * g), parent=root, seg=14)
        H.light("POINT", (root.location.x, root.location.y - 0.3 * root.scale.y, root.location.z + 1.25 * root.scale.z),
                30 * g * root.scale.x ** 2, "#ff9a4a", size=0.15)
        # horn + dish
        H.cyl((0.0, 0.0, 1.42), 0.04, 0.18, H.M("#9aa3a0", 0.4, 0.7), parent=root)
        dsh = H.empty("dish", (0, 0, 1.52), root)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.28, location=(0, 0, 0), segments=32, ring_count=16)
        dm = bpy.context.object
        for v in dm.data.vertices:
            if v.co.z > -0.08:
                v.co.z = -0.08
        dm.scale = (1, 1, 0.55); dm.rotation_euler = (math.radians(-60), 0, 0)
        dm.data.materials.append(H.M("#c9d0ce", 0.3, 0.7)); dm.parent = dsh; dm.location = (0, 0.05, 0.25)
        bpy.ops.object.shade_smooth()
        if o.get("hum", True):
            def mvd(u, t):
                dsh.rotation_euler = (0, 0, 0.5 * math.sin(0.9 * t))
            H.key_every_frame(dsh, mvd)
        return root

    # ------------------------------------------------------------ popcorn
    def popcorn(root, o):
        at = o.get("at", 0.15); n = int(o.get("count", 14)); gap = o.get("gap", 0.05); rr = H.rnd
        H.cyl((0, 0, 0.05), 0.13, 0.1, H.M("#e8403a", 0.4), parent=root, verts=32, r2=0.09)
        for k in range(7):
            a = k * 2 * math.pi / 7
            H.box((0.115 * math.cos(a), 0.115 * math.sin(a), 0.05), (0.03, 0.006, 0.1), H.M("#ffffff", 0.4),
                  rot=(0.3 * math.sin(a), 0.3 * math.cos(a), a + math.pi / 2), parent=root)
        H.cyl((0, 0, 0.098), 0.12, 0.006, H.M("#e9c46a", 0.5), parent=root, verts=28)
        kern = H.M("#f2b230", 0.4); puff = H.M("#fff8e6", 0.75)
        t0 = at * dur()
        for k in range(n):
            grp = H.empty("pc", (0, 0, 0.1), root)
            kx, ky = rr.uniform(-0.07, 0.07), rr.uniform(-0.07, 0.07)
            kb = H.ball((0, 0, 0), 0.014, kern, scale=(1, 0.8, 0.7), parent=grp, seg=8)
            pf = H.empty("puff", (0, 0, 0), grp)
            for j in range(4):
                H.ball((rr.uniform(-0.018, 0.018), rr.uniform(-0.018, 0.018), rr.uniform(-0.01, 0.02)),
                       rr.uniform(0.018, 0.026), puff, parent=pf, seg=10)
            a = rr.uniform(0, 2 * math.pi); vh = rr.uniform(0.15, 0.55); vz = rr.uniform(1.6, 2.6)
            tk = t0 + k * gap + rr.uniform(0, 0.05); spin = rr.uniform(-12, 12)
            def mv(u, t, grp=grp, kx=kx, ky=ky, a=a, vh=vh, vz=vz, tk=tk, spin=spin):
                tr = t - tk
                if tr < 0:
                    grp.location = (kx, ky, 0.1); grp.rotation_euler = (0, 0, 0); return
                z = 0.1 + vz * tr - 4.9 * tr * tr
                zf = max(z, 0.0 if math.hypot(kx + math.cos(a) * vh * tr, ky + math.sin(a) * vh * tr) > 0.13 else 0.1)
                grp.location = (kx + math.cos(a) * vh * tr, ky + math.sin(a) * vh * tr, zf)
                grp.rotation_euler = (spin * min(tr, 0.6), spin * 0.5 * min(tr, 0.6), 0)
            H.key_every_frame(grp, mv)
            def mvk(u, t, kb=kb, tk=tk):
                kb.scale = (1, 0.8, 0.7) if t < tk else (0.001,) * 3
            def mvp(u, t, pf=pf, tk=tk):
                tr = t - tk
                s = 0.001 if tr < 0 else min(1.0, 0.3 + 7 * tr) * (1 + 0.15 * math.exp(-8 * tr))
                pf.scale = (s, s, s)
            H.key_every_frame(kb, mvk); H.key_every_frame(pf, mvp)
        return root

    # ------------------------------------------------------------ egg in kettle
    def egg_boom(root, o):
        at = o.get("at", 0.35); rr = H.rnd; t0 = at * dur()
        steel = H.M("#b8c0c6", 0.25, 0.9)
        H.cyl((0, 0, 0.11), 0.14, 0.22, steel, parent=root, verts=36, r2=0.11)
        H.cyl((0, 0, 0.225), 0.112, 0.012, H.M("#8d969c", 0.3, 0.9), parent=root, verts=36)
        H.cyl((0.0, -0.13, 0.1), 0.045, 0.02, H.M("#111111", 0.9), rot=(math.pi / 2 + 0.25, 0, 0), parent=root)
        bpy.ops.mesh.primitive_torus_add(major_radius=0.09, minor_radius=0.012, location=(0, 0, 0.29),
                                         rotation=(math.pi / 2, 0, math.pi / 2))
        hd = bpy.context.object; hd.data.materials.append(H.M("#2a2a2a", 0.5)); hd.parent = root
        H.cyl((0.16, 0, 0.13), 0.018, 0.14, steel, rot=(0, math.radians(55), 0), parent=root)
        egg = H.ball((0, 0, 0.25), 0.045, H.M("#f6efe2", 0.45), scale=(1, 1, 1.3), parent=root, seg=18)
        def mve(u, t):
            tr = t - t0
            if tr < 0:
                w = max(0.0, (t - (t0 - 0.6)) / 0.6)
                egg.location = (0.004 * math.sin(60 * t) * w, 0, 0.25 + 0.004 * w * math.sin(45 * t))
                egg.scale = (1 + 0.12 * w, 1 + 0.12 * w, 1.3 + 0.1 * w)
            else:
                egg.scale = (0.001,) * 3
        H.key_every_frame(egg, mve)
        sp = o.get("splat")
        yolk = H.M("#ffc21a", 0.2); white = H.M("#fffaf0", 0.3)
        for k in range(26):
            m = yolk if k % 2 else white
            b = H.ball((0, 0, 0.28), rr.uniform(0.015, 0.035), m if k % 5 else H.M("#f6efe2", 0.45), parent=root, seg=10)
            if sp and k < 12:
                tx, ty, tz = sp[0] + rr.uniform(-0.08, 0.08), sp[1], sp[2] + rr.uniform(-0.08, 0.08)
                vx, vy = tx / 0.28, ty / 0.28; vz = (tz - 0.28 + 4.9 * 0.28 * 0.28) / 0.28
            else:
                a = rr.uniform(0, 2 * math.pi); h = rr.uniform(0.4, 1.0)
                vx, vy, vz = math.cos(a) * h, math.sin(a) * h, rr.uniform(1.5, 3.2)
            def mvb(u, t, b=b, vx=vx, vy=vy, vz=vz, k=k):
                tr = t - t0
                if tr < 0 or (sp and k < 12 and tr > 0.28):
                    b.scale = (0.001,) * 3; return
                z = 0.28 + vz * tr - 4.9 * tr * tr
                b.location = (vx * tr, vy * tr, z); b.scale = (1, 1, 1) if z > -0.3 else (0.001,) * 3
            H.key_every_frame(b, mvb)
        if sp:
            sg = H.empty("splat", tuple(sp), root)
            H.ball((0, 0, 0), 0.11, white, scale=(1.2, 0.25, 1), parent=sg, seg=18)
            H.ball((0.02, -0.02, 0.0), 0.06, yolk, scale=(1, 0.5, 1), parent=sg, seg=16)
            for k in range(6):
                a = k * math.pi / 3 + 0.3
                H.ball((0.11 * math.cos(a), 0.0, 0.11 * math.sin(a)), 0.03, white, scale=(1, 0.5, 1), parent=sg, seg=10)
            H.ball((0.04, -0.01, -0.13), 0.025, yolk, scale=(0.8, 0.6, 1.8), parent=sg, seg=10)
            def mvs(u, t):
                tr = t - t0 - 0.26
                s = 0.001 if tr < 0 else min(1.0, 0.2 + 9 * tr) * (1 + 0.2 * math.exp(-10 * tr))
                sg.scale = (s, s, s)
            H.key_every_frame(sg, mvs)
        # little "boom" puff ring
        ring = H.ball((0, 0, 0.3), 0.12, H.M("#ffffff", 0.6, emit=0.6, alpha=0.4), parent=root, seg=16)
        def mvr(u, t):
            tr = t - t0
            s = 0.001 if (tr < 0 or tr > 0.3) else 0.4 + 6 * tr
            ring.scale = (s, s, s * 0.7)
        H.key_every_frame(ring, mvr)
        return root

    # ------------------------------------------------------------ molecules + waves
    def build_molecule(root, o, size=1.0, mood="happy"):
        body = H.empty("h2o", (0, 0, 0), root)
        H.ball((0, 0, 0), 0.22 * size, H.M("#ff5a5f", 0.35, emit=0.15), parent=body, seg=24)
        for sx in (-1, 1):
            a = math.radians(52.25)
            H.ball((sx * 0.24 * size * math.sin(a) * 1.25, 0.02 * size, 0.24 * size * math.cos(a) * 1.25),
                   0.13 * size, H.M("#f7f7fb", 0.3, emit=0.15), parent=body, seg=18)
        face(body, (0, -0.205 * size, -0.02 * size), 0.028 * size, mood)
        return body

    def wiggle_fn(body, base, hw, phase, amp=0.9):
        st = {"ph": phase, "t": 0.0}
        def mv(u, t):
            k = win(u, hw) if hw else 0.0
            f = base * (1 + 2.2 * k)
            st["ph"] += 2 * math.pi * f * max(0.0, t - st["t"]); st["t"] = t   # integrated: smooth speed-up
            ph = st["ph"]
            body.rotation_euler = (0.12 * math.sin(ph * 0.5), amp * (0.6 + 0.4 * k) * math.sin(ph), 0)
        return mv

    def molecule(root, o):
        b = build_molecule(root, o, 1.0, o.get("mood", "happy"))
        H.key_every_frame(b, wiggle_fn(b, o.get("wiggle", 3.0), o.get("heat"), 0.0, 0.7))
        return root

    def waves_into(parent, o):
        L_ = o.get("length", 1.2); n = int(o.get("n", 26)); amp = o.get("amp", 0.06); r = o.get("r", 0.016)
        spd = o.get("speed", 1.0); ph0 = o.get("phase", 0.0)
        m = H.emit_mat(o.get("color", "#ffd36a"), o.get("strength", 2.0))
        for i in range(n):
            b = H.ball((0, 0, 0), r, m, parent=parent, seg=8)
            def mv(u, t, b=b, i=i):
                x = ((i / n) + spd * t / L_) % 1.0 * L_
                b.location = (x, 0, amp * math.sin(2 * math.pi * x / (L_ / 3) + ph0))
                fade = min(1.0, x / (0.12 * L_), (L_ - x) / (0.12 * L_))
                b.scale = (max(fade, 0.001),) * 3
            H.key_every_frame(b, mv)

    def waves(root, o):
        for k in range(4):
            e = H.empty("wv", (0, 0.05 * k, 0.12 * k), root)
            waves_into(e, dict(o, phase=k * 1.1))
        return root

    def set_molecules(spec):
        hw = spec.get("heat"); base = spec.get("wiggle", 2.5); n = int(spec.get("count", 18)); rr = H.rnd
        H.sky_dome("#2a1440", "#0c0a1e")
        H.world("#120c22", 0.5)
        H.light("AREA", (0, -3, 3), 260, "#bfd8ff", size=4, aim=(0, 1.5, 1.0))
        H.light("AREA", (-3, 4, 2), 200, "#7a6cff", size=4, aim=(0, 1.5, 1.0))
        warm = H.light("AREA", (2.5, 3.5, 1.5), 0.0, "#ff8a3a", size=5, aim=(0, 1.5, 1.0))
        warm2 = H.light("POINT", (0, 0.5, 0.2), 0.0, "#ff7a2a", size=1.0)
        for f in range(1, H.NF + 1, 3):
            u = (f - 1) / max(1, H.NF - 1)
            k = win(u, hw) if hw else 0.0
            warm.data.energy = 900 * k; warm.data.keyframe_insert("energy", frame=f)
            warm2.data.energy = 120 * k; warm2.data.keyframe_insert("energy", frame=f)
        # bokeh specks far behind
        for k in range(30):
            H.ball((rr.uniform(-7, 7), rr.uniform(7, 12), rr.uniform(-2, 5)), rr.uniform(0.04, 0.12),
                   H.emit_mat(rr.choice(["#7fb4ff", "#c58cff", "#ffd0a0"]), rr.uniform(0.6, 1.5)), seg=8)
        for k in range(n):
            x = rr.uniform(-2.4, 2.4); y = rr.uniform(1.6, 6.0); z = rr.uniform(-0.3, 2.4)
            if abs(x) < 0.7 and y < 2.4:
                y += 1.6
            root = H.empty("mol", (x, y, z), None)
            root.rotation_euler = (0, 0, rr.uniform(-0.5, 0.5))
            s = rr.uniform(0.8, 1.2)
            b = build_molecule(root, {}, s, "happy")
            H.key_every_frame(b, wiggle_fn(b, base * rr.uniform(0.8, 1.2), hw, rr.uniform(0, 6.28)))
            dz = rr.uniform(0.05, 0.12); ph = rr.uniform(0, 6.28)
            def drift(u, t, root=root, x=x, y=y, z=z, dz=dz, ph=ph):
                root.location = (x + 0.05 * math.sin(0.7 * t + ph), y, z + dz * math.sin(1.1 * t + ph))
            H.key_every_frame(root, drift)
        if hw:
            sm = H.emit_mat("#ff9a3a", 2.0)
            for k in range(24):
                b = H.ball((0, 0, 0), rr.uniform(0.02, 0.04), sm, seg=8)
                x0 = rr.uniform(-2.5, 2.5); y0 = rr.uniform(1.5, 5); off = rr.uniform(0, 2.0)
                def mv(u, t, b=b, x0=x0, y0=y0, off=off):
                    k = win(u, hw)
                    p = ((t + off) % 2.0) / 2.0
                    b.location = (x0 + 0.1 * math.sin(5 * p + off), y0, -0.4 + 3.2 * p)
                    s = max(0.001, k * math.sin(math.pi * p))
                    b.scale = (s, s, s)
                H.key_every_frame(b, mv)

    return {"props": {"microwave": microwave, "choc_bar": choc_bar, "radar": radar, "popcorn": popcorn,
                      "egg_boom": egg_boom, "molecule": molecule, "waves": waves},
            "sets": {"molecules": set_molecules}}
