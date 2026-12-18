"""Frozen-treat pieces (added 2026-12-18 for the popsicle Short — Frank Epperson, 1905).

sets:
  porch — front porch of an old wooden house: plank floor (top z = 0, y -2..2.2), white clapboard wall at y = 2.2
          with a brown door (x ≈ 1.15) and a curtained window (x ≈ -1.25), side posts + railings at x = ±2.6,
          grass yard around. Works with "time": day | sunset | night (night: moon, warm light behind the door and
          window). opts: "frost": 0..1 (static frost on the boards) or [u0, u1] (frost creeps over the boards during
          the shot), "sparkle": true (tiny ice glints twinkle in the air — cold night / frosty morning).
props (face the camera = -Y, origin on the floor/table top):
  soda_cup   — glass tumbler (r 0.045, h 0.12 m) of fizzy red soda with a wooden stirring stick. opts: "color"
               ("#e23b4e"), "stir": true (stick circles round, bubbles rise), "freeze": [u0, u1] (ice creeps in:
               liquid turns frosty, frost crystals grow on the glass, the stick stands up straight, bubbles stop),
               "frozen": true (already solid ice), "empty": true (no drink — the pop was pulled out).
  popsicle   — an ice pop on a wooden stick, origin = bottom of the stick. opts: "shape": "cup" (Frank's first one —
               the cup-shaped block) | "bar" (classic rounded bar), "color" ("#e23b4e"), "sparkle": true (glints).
               Use "anim" (move_to / bob / spin) to pull it out of a cup or hold it up.
  pop_pile   — a happy heap of colourful bar popsicles (stick out). opts: "count" (36), "r" (0.7),
               "pop_in": [u0, u1] (they pop in one by one — "billions").
  thermometer— old wall thermometer on a wooden plank (0.5 m tall), red column + blue snowflake at the freezing
               mark. opts: "drop": [u0, u1] (column falls to freezing), "level" (0..1 start, 0.85).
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

    def ice_mat(col, name="ice"):
        """frosty translucent ice tinted with the soda colour"""
        m, N, L, out = H.nodemat(name)
        tc = H.tex_obj(N)
        nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 60; nz.inputs["Detail"].default_value = 6
        L.new(tc.outputs["Object"], nz.inputs["Vector"])
        rc = H.ramp(N, [(0.5, col), (0.95, "#ffd6dc")]); L.new(nz.outputs["Fac"], rc.inputs["Fac"])
        bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.35; L.new(nz.outputs["Fac"], bp.inputs["Height"])
        bs = H.principled(N)
        bs.inputs["Roughness"].default_value = 0.22
        try:
            bs.inputs["Subsurface Weight"].default_value = 0.35
            bs.inputs["Coat Weight"].default_value = 0.6
            bs.inputs["Emission Color"].default_value = (*H.hexrgb(col), 1)
            bs.inputs["Emission Strength"].default_value = 0.25
        except Exception:
            pass
        L.new(rc.outputs["Color"], bs.inputs["Base Color"]); L.new(bp.outputs["Normal"], bs.inputs["Normal"])
        L.new(bs.outputs[0], out.inputs["Surface"])
        return m

    def stick(parent, loc, length=0.16, rot=(0, 0, 0)):
        wood = H.M("#d9b27a", 0.7)
        p = H.empty("stick", loc, parent)
        p.rotation_euler = rot
        H.box((0, 0, length / 2), (0.016, 0.005, length), wood, bevel=0.0025, parent=p)
        return p

    def sparkles(root, n, box_, size=0.006, u_from=0.0):
        rr = H.rnd; m = H.emit_mat("#eaf6ff", 2.0)
        for k in range(n):
            x = rr.uniform(-box_[0], box_[0]); y = rr.uniform(-box_[1], box_[1]); z = rr.uniform(box_[2], box_[3])
            b = H.ball((x, y, z), size, m, parent=root, seg=6)
            ph = rr.uniform(0, 6.28); sp = rr.uniform(2.0, 4.0)
            def mv(u, t, b=b, ph=ph, sp=sp, x=x, y=y, z=z):
                if u < u_from:
                    b.scale = (0.001,) * 3; return
                s = max(0.001, math.sin(t * sp + ph)) ** 3
                b.scale = (s,) * 3
                b.location = (x, y, z - 0.03 * ((t * 0.3 + ph) % 1.0))
            H.key_every_frame(b, mv)

    # ------------------------------------------------------------ porch set
    def set_porch(spec):
        T = spec.get("time", "day")
        if T == "night":   # cold blue moonlit night (own lighting: the built-in night key is too warm here)
            H.world("#0a1230", 0.25)
            H.sky_dome("#070f2e", "#22336a")
            H.light("SUN", (5, -5, 8), 1.3, "#9fb4ff", size=2, rot=(math.radians(55), 0, math.radians(35)))
            H.light("AREA", (-3, -4, 3), 70, "#6f8cff", size=5, aim=(0, 0.5, 0.4))
            H.ball((-6, 25, 9), 1.2, H.M("#eef3ff", emit=6))
        else:
            H.outdoor_light()
        H.ground("#4c6a3a" if T != "night" else "#2e4430")
        wood = H.M("#9a6c45", 0.6); groove = H.M("#5a3a24", 0.8)
        H.box((0, 0.1, -0.025), (5.6, 4.4, 0.06), wood)
        H.box((0, 0.1, 0.0025), (5.6, 4.4, 0.005), wood)
        for i in range(31):
            H.box((-2.7 + i * 0.18, 0.1, 0.0055), (0.012, 4.4, 0.002), groove)
        H.box((0, -2.12, -0.2), (5.6, 0.16, 0.4), H.M("#7a5236", 0.7))          # front edge / step
        H.box((0, -2.45, -0.32), (2.0, 0.5, 0.16), H.M("#8a6040", 0.7))
        # clapboard wall
        H.box((0, 2.3, 1.6), (7.5, 0.1, 3.4), H.M("#ece4d0", 0.85))
        sid = H.M("#cbbfa4", 0.85)
        for k in range(17):
            H.box((0, 2.24, 0.1 + k * 0.2), (7.5, 0.025, 0.03), sid)
        # door
        H.box((1.15, 2.22, 1.05), (1.05, 0.06, 2.2), H.M("#f4efe2", 0.7))
        H.box((1.15, 2.2, 1.02), (0.9, 0.06, 2.04), H.M("#6b3b22", 0.55), bevel=0.01)
        night = T == "night"
        glow = H.M("#ffb86a", 0.3, emit=1.2 if night else 0.0) if night else H.M("#9fb7c8", 0.08, 0.2)
        H.box((1.15, 2.165, 1.55), (0.5, 0.02, 0.6), glow)
        H.box((1.15, 2.16, 0.6), (0.62, 0.02, 0.7), H.M("#5a3019", 0.6), bevel=0.01)
        H.ball((1.5, 2.13, 1.0), 0.035, H.M("#d8b25a", 0.25, 0.9), seg=12)
        # window
        H.box((-1.25, 2.22, 1.45), (1.3, 0.06, 1.25), H.M("#f4efe2", 0.7))
        wglow = H.M("#ffb86a", 0.3, emit=1.0) if night else H.M("#8fb0c6", 0.06, 0.25)
        H.box((-1.25, 2.19, 1.45), (1.1, 0.02, 1.05), wglow)
        H.box((-1.25, 2.17, 1.45), (0.04, 0.02, 1.05), H.M("#f4efe2", 0.7))
        H.box((-1.25, 2.17, 1.45), (1.1, 0.02, 0.04), H.M("#f4efe2", 0.7))
        for sx in (-1, 1):
            H.box((-1.25 + sx * 0.45, 2.15, 1.5), (0.22, 0.03, 1.0), H.M("#c8484a", 0.8))
        H.box((-1.25, 2.12, 0.8), (1.4, 0.12, 0.06), H.M("#f4efe2", 0.7))
        if night:
            H.light("POINT", (1.15, 1.2, 1.6), 12, "#ffbf70", size=0.3)
            H.light("POINT", (-1.25, 1.2, 1.5), 8, "#ffbf70", size=0.3)
        # posts + side rails
        post = H.M("#f4efe2", 0.7)
        for sx in (-1, 1):
            for y in (-1.9, 2.1):
                H.box((sx * 2.65, y, 1.4), (0.14, 0.14, 2.8), post, bevel=0.01)
            H.box((sx * 2.65, 0.1, 0.95), (0.08, 4.0, 0.07), post, bevel=0.01)
            for k in range(16):
                H.box((sx * 2.65, -1.75 + k * 0.25, 0.48), (0.04, 0.04, 0.9), post)
        # a pot plant + a broom-ish crate for life
        H.cyl((-2.2, 1.85, 0.18), 0.16, 0.36, H.M("#b8643a", 0.7), verts=24, r2=0.12)
        for k in range(6):
            a = k * 1.05
            H.ball((-2.2 + 0.1 * math.cos(a), 1.85 + 0.1 * math.sin(a), 0.48), 0.13, H.M("#3f7a3a", 0.7), seg=12)
        # frost
        fr = spec.get("frost", 0)
        if fr:
            fm = H.M("#eef6ff", 0.3, emit=0.1, alpha=0.55)
            rr = H.rnd; pats = []
            for k in range(160):
                x = rr.uniform(-2.5, 2.5); y = rr.uniform(-2.0, 2.15); r = rr.uniform(0.03, 0.11)
                d = H.ball((x, y, 0.008), r, fm, scale=(1.4, 1.0, 0.02), seg=10)
                pats.append((d, x, y))
            if isinstance(fr, (list, tuple)):
                for d, x, y in pats:
                    off = (abs(x) * 0.08 + abs(y - 2.2) * 0.03)
                    def mv(u, t, d=d, off=off):
                        k = win(u, (fr[0] + off * (fr[1] - fr[0]), fr[1])) or 0.0
                        s = max(0.001, k)
                        d.scale = (1.4 * s, 1.0 * s, 0.02)
                    H.key_every_frame(d, mv)
            else:
                for d, x, y in pats:
                    d.scale = (1.4 * fr, 1.0 * fr, 0.02)
        if spec.get("sparkle"):
            sp = H.empty("sparkles", (0, 0, 0), None)
            sparkles(sp, 40, (2.4, 1.8, 0.2, 2.2), size=0.012)

    # ------------------------------------------------------------ soda cup
    def soda_cup(root, o):
        col = o.get("color", "#e23b4e")
        R, Ht = 0.045, 0.12
        glass = H.M("#dff2ff", 0.04, alpha=0.22)
        bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=R, depth=Ht, end_fill_type="NOTHING",
                                            location=(0, 0, Ht / 2))
        g = bpy.context.object; g.data.materials.append(glass); g.parent = root; g.scale = (1, 1, 1)
        bpy.ops.object.shade_smooth()
        H.cyl((0, 0, 0.006), R, 0.012, H.M("#dff2ff", 0.05, alpha=0.4), parent=root, verts=40)
        bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=0.003, location=(0, 0, Ht))
        rim = bpy.context.object; rim.data.materials.append(H.M("#ffffff", 0.1, alpha=0.6)); rim.parent = root
        empty = o.get("empty")
        fw = o.get("freeze"); frozen = o.get("frozen")
        sk = stick(root, (0.008, 0, 0.015), 0.17, rot=(0, math.radians(-14), 0))
        if empty:
            sk.hide_render = True
            for c in sk.children:
                c.hide_render = True
            return root
        liq = H.cyl((0, 0, 0.012 + 0.045), R - 0.004, 0.09, H.M(col, 0.06, alpha=0.82), parent=root, verts=40)
        ice = H.cyl((0, 0, 0.012 + 0.046), R - 0.002, 0.092, ice_mat(col), parent=root, verts=40)
        top = H.cyl((0, 0, 0.104), R - 0.004, 0.004, H.M("#ff8a96", 0.1, emit=0.3), parent=root, verts=40)
        crystals = []
        cm = H.M("#f6fbff", 0.3, emit=0.4, alpha=0.9)
        rr = H.rnd
        for k in range(60):
            a = rr.uniform(0, 2 * math.pi); z = rr.uniform(0.015, 0.118)
            c = H.ball(((R + 0.001) * math.cos(a), (R + 0.001) * math.sin(a), z), rr.uniform(0.003, 0.006), cm,
                       scale=(1, 1, 0.5), parent=root, seg=6)
            crystals.append((c, rr.uniform(0, 0.6)))
        bubbles = []
        if not frozen:
            bm = H.M("#ffd8dc", 0.1, emit=0.4, alpha=0.7)
            for k in range(8):
                b = H.ball((0, 0, 0.02), 0.004, bm, parent=root, seg=6)
                bubbles.append((b, rr.uniform(-0.03, 0.03), rr.uniform(-0.02, 0.02), rr.uniform(0, 1)))
        stir = o.get("stir")
        def mv_k(u, t):
            k = 1.0 if frozen else (win(u, fw) or 0.0)
            return k
        def mv_ice(u, t):
            k = mv_k(u, t); s = max(0.001, k)
            ice.scale = (s if k < 1 else 1, s if k < 1 else 1, max(0.001, k))
            ice.location = (0, 0, 0.012 + 0.046 * max(k, 0.001))
        H.key_every_frame(ice, mv_ice)
        def mv_top(u, t):
            k = mv_k(u, t)
            top.scale = (max(0.001, 1 - k),) * 2 + (1,)
        H.key_every_frame(top, mv_top)
        for c, d in crystals:
            def mvc(u, t, c=c, d=d):
                k = mv_k(u, t)
                kk = max(0.0, min(1.0, (k - d * 0.6) / 0.4))
                c.scale = (max(0.001, kk), max(0.001, kk), max(0.001, kk * 0.5))
            H.key_every_frame(c, mvc)
        def mv_stick(u, t):
            k = mv_k(u, t)
            tilt = math.radians(-14) * (1 - k)
            if stir and k < 0.5:
                a = 4.5 * t
                sk.location = (0.018 * math.cos(a), 0.018 * math.sin(a), 0.015)
                sk.rotation_euler = (math.radians(12) * math.sin(a), math.radians(-12) * math.cos(a), 0)
            else:
                sk.location = (0.008 * (1 - k), 0, 0.015)
                sk.rotation_euler = (0, tilt, 0)
        H.key_every_frame(sk, mv_stick)
        for b, dx, dy, ph in bubbles:
            def mvb(u, t, b=b, dx=dx, dy=dy, ph=ph):
                k = mv_k(u, t)
                if k > 0.3:
                    b.scale = (0.001,) * 3; return
                p = (t * 0.9 + ph) % 1.0
                b.location = (dx, dy, 0.02 + 0.08 * p); b.scale = (1,) * 3
            H.key_every_frame(b, mvb)
        return root

    # ------------------------------------------------------------ popsicle
    def pop_body(parent, shape, col, sparkle=False, name="pop"):
        sk = stick(parent, (0, 0, 0), 0.17)
        if shape == "cup":
            H.cyl((0, 0, 0.065 + 0.046), 0.041, 0.092, ice_mat(col, name), parent=parent, verts=40, r2=0.043)
            H.cyl((0, 0, 0.065 + 0.093), 0.042, 0.004, H.M("#ff9aa6", 0.15, emit=0.25), parent=parent, verts=40)
        else:
            H.box((0, 0, 0.07 + 0.06), (0.07, 0.028, 0.12), ice_mat(col, name), bevel=0.016, parent=parent)
        if sparkle:
            sparkles(parent, 10, (0.07, 0.05, 0.06, 0.22), size=0.004)
        return sk

    def popsicle(root, o):
        pop_body(root, o.get("shape", "cup"), o.get("color", "#e23b4e"), o.get("sparkle", False))
        return root

    def pop_pile(root, o):
        n = int(o.get("count", 36)); R = o.get("r", 0.7); w = o.get("pop_in")
        cols = ["#e23b4e", "#ff8a2a", "#ffd23f", "#59c36a", "#3aa0ff", "#b06bff", "#ff6fb5"]
        rr = H.rnd; items = []
        for k in range(n):
            a = rr.uniform(0, 2 * math.pi); d = R * math.sqrt(rr.uniform(0, 1))
            x, y = d * math.cos(a), d * math.sin(a)
            z = 0.03 + 0.32 * (1 - d / R) + rr.uniform(0, 0.04)
            p = H.empty("pp", (x, y, z), root)
            p.rotation_euler = (rr.uniform(1.2, 1.9), rr.uniform(-0.4, 0.4), rr.uniform(0, 6.28))
            pop_body(p, "bar", cols[k % len(cols)], name="pp%d" % (k % len(cols)))
            items.append((p, k))
        if w:
            for p, k in items:
                def mv(u, t, p=p, k=k):
                    a = w[0] + (w[1] - w[0]) * k / max(1, n)
                    x = (u - a) / 0.06
                    if x <= 0:
                        s = 0.001
                    elif x >= 1:
                        s = 1.0
                    else:
                        s = 1 + 0.35 * math.sin(x * math.pi) if x > 0.5 else x * 2 * 1.2
                    p.scale = (max(0.001, s),) * 3
                H.key_every_frame(p, mv)
        return root

    # ------------------------------------------------------------ thermometer
    def thermometer(root, o):
        H.box((0, 0, 0.25), (0.13, 0.02, 0.5), H.M("#b07a4a", 0.6), bevel=0.01, parent=root)
        H.cyl((0, -0.014, 0.25), 0.011, 0.38, H.M("#eef6ff", 0.05, alpha=0.35), parent=root, verts=20)
        H.ball((0, -0.014, 0.055), 0.02, H.M("#e8303a", 0.2, emit=0.3), parent=root, seg=16)
        for k in range(9):
            H.box((0.03, -0.012, 0.09 + k * 0.038), (0.025 if k % 2 == 0 else 0.015, 0.003, 0.004),
                  H.M("#2b1a12", 0.6), parent=root)
        # blue snowflake at the freezing mark
        sf = H.empty("flake", (-0.04, -0.013, 0.13), root)
        bm = H.emit_mat("#6fc8ff", 1.2)
        for k in range(3):
            H.box((0, 0, 0), (0.004, 0.003, 0.045), bm, rot=(0, math.radians(60 * k), 0), parent=sf)
        H.box((0.0, -0.013, 0.13), (0.07, 0.002, 0.006), H.M("#3aa0ff", 0.4, emit=0.6), parent=root)
        col = H.empty("col", (0, -0.014, 0.07), root)
        H.cyl((0, 0, 0.17), 0.0065, 0.34, H.M("#e8303a", 0.2, emit=0.3), parent=col, verts=16)
        lv = o.get("level", 0.85); dw = o.get("drop")
        def mv(u, t):
            k = win(u, dw) if dw else 0.0
            s = lv + (0.17 - lv) * k
            col.scale = (1, 1, max(0.02, s))
        H.key_every_frame(col, mv)
        def mvf(u, t):
            k = win(u, dw) if dw else 0.0
            s = 0.6 + 0.6 * k + 0.08 * math.sin(t * 6) * k
            sf.scale = (s, s, s); sf.rotation_euler = (0, 0.6 * t, 0)
        H.key_every_frame(sf, mvf)
        return root

    return {"props": {"soda_cup": soda_cup, "popsicle": popsicle, "pop_pile": pop_pile, "thermometer": thermometer},
            "sets": {"porch": set_porch}}
