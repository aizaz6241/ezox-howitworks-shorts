"""Octopus-oracle + football pieces (added 2026-12-20 for the Paul the Octopus Short, World Cup 2010).

sets:
  stadium — football stadium: striped green pitch (z = 0) with white lines + centre circle, tiered stands full of
            fans (coloured heads + scarves) from y ≈ 7 back, floodlight towers. Act at x -2..2, y -1..2.
            opts: "crowd": ["#hex", ...] (fan colours, default German black/red/gold), "bounce": true (fans jump),
            "confetti": true (paper rains down), "time": night (default, floodlights) | day.
props (face the camera = -Y, origin on the floor):
  octopus    — cute orange octopus (≈0.75 m tall, 1.1 m wide with arms) with big dot eyes, pink cheeks, spots and
               8 curling arms that wave. opts: "color" ("#ff8a4c"), "mood": happy|shock|sad, "crown": true (tiny
               gold crown), "wave": 1.0 (arm motion strength), "hug": true (front arms reach forward/up — for
               grabbing a box in front of it).
  flag_box   — Paul's clear plastic feeding box (0.34 m cube) with a flag on the front and the lid, a mussel inside.
               opts: "flag": germany|spain|netherlands|england|argentina|uruguay|ghana|serbia|australia,
               "open": [u0, u1] (lid pops up and flips off), "lower": [u0, u1] (box comes down from 1.6 m above),
               "tick": true (green ✓ badge above it), "pop": [u0, u1] (box pops in), "glow": true (golden glow:
               the chosen one), "mussel": false.
  soccer_ball — white football with black patches (r 0.11 m). Use "anim" to roll/bounce it.
  frying_pan — black frying pan (Ø 0.3 m) with a wooden handle along +x, origin = pan centre.
"""

FLAGS = {
    "germany": ["#1a1a1a", "#dd1f26", "#ffce00"],
    "spain": ["#c60b1e", "#ffc400", "#ffc400", "#c60b1e"],
    "netherlands": ["#ae1c28", "#ffffff", "#21468b"],
    "argentina": ["#74acdf", "#ffffff", "#74acdf"],
    "uruguay": ["#ffffff", "#0038a8", "#ffffff", "#0038a8", "#ffffff"],
    "ghana": ["#ce1126", "#fcd116", "#006b3f"],
    "serbia": ["#c6363c", "#0c4076", "#ffffff"],
    "australia": ["#012169", "#012169", "#012169"],
    "england": "cross",
}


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

    def spring(x):
        """0..1 -> overshooting pop (1 at the end)."""
        if x <= 0:
            return 0.001
        if x >= 1:
            return 1.0
        return max(0.001, 1 - math.exp(-6 * x) * math.cos(10 * x))

    # ---------------------------------------------------------------- octopus
    def octopus(root, o):
        col = o.get("color", "#ff8a4c"); mood = o.get("mood", "happy"); wave = o.get("wave", 1.0)
        hug = o.get("hug", False); ph = H.rnd.uniform(0, 6)
        skin = H.M(col, 0.42)
        light = H.M("#ffc59a", 0.5)
        spot = H.M("#e2622e", 0.5)
        body = H.empty("octo_body", (0, 0, 0), root)
        head = H.empty("octo_head", (0, 0, 0.5), body)
        H.ball((0, 0.02, 0.06), 0.3, skin, scale=(1.0, 0.95, 1.12), parent=head, seg=40)
        H.ball((0, 0, -0.2), 0.24, skin, scale=(1.15, 1.05, 0.7), parent=head, seg=32)
        for (x, z, r) in ((0.17, 0.26, 0.045), (-0.12, 0.3, 0.035), (0.05, 0.36, 0.03), (-0.21, 0.12, 0.03),
                          (0.24, 0.08, 0.028)):
            H.ball((x, -math.sqrt(max(0.0, 0.088 - x * x - (z - 0.06) ** 2 * 0.7)) - 0.0, z), r, spot,
                   scale=(1, 0.35, 1), parent=head, seg=10)
        black = H.M("#1b1420", 0.3); white = H.M("#ffffff", 0.2, emit=1.0)
        er = 0.062 * (1.25 if mood == "shock" else 1.0)
        for sx in (-1, 1):
            H.ball((sx * 0.105, -0.255, -0.04), er, black, parent=head, seg=18)
            H.ball((sx * 0.105 - er * 0.3, -0.255 - er * 0.75, -0.04 + er * 0.38), er * 0.34, white,
                   parent=head, seg=8)
            H.ball((sx * 0.2, -0.215, -0.13), 0.045, H.M("#ff7c98", 0.5, alpha=0.85), scale=(1, 0.4, 0.6),
                   parent=head, seg=10)
            if mood == "sad":
                H.box((sx * 0.105, -0.27, 0.06), (0.09, 0.012, 0.02), black, rot=(0, sx * 0.45, 0), parent=head)
        if mood == "shock":
            bpy.ops.mesh.primitive_torus_add(major_radius=0.035, minor_radius=0.012, location=(0, -0.262, -0.17),
                                             rotation=(math.pi / 2, 0, 0))
            m = bpy.context.object; m.data.materials.append(black); m.parent = head
        else:
            for i in range(7):
                a = -0.9 + 1.8 * i / 6
                H.ball((0.045 * math.sin(a), -0.262 + 0.01 * abs(math.sin(a)), -0.12 - 0.028 * math.cos(a)), 0.011,
                       black, parent=head, seg=8)
        if o.get("crown", False):
            gold = H.M("#ffcc33", 0.25, metal=1.0)
            cz = 0.37
            H.cyl((0, 0.02, cz), 0.13, 0.06, gold, parent=head, verts=20)
            for k in range(5):
                a = 2 * math.pi * k / 5
                H.cyl((0.12 * math.cos(a), 0.02 + 0.12 * math.sin(a), cz + 0.07), 0.035, 0.09, gold, parent=head,
                      verts=8, r2=0.004)
            H.ball((0, -0.11, cz), 0.022, H.M("#e2263a", 0.2, emit=0.6), parent=head, seg=10)

        arms = []
        n = 8
        for k in range(n):
            a = 2 * math.pi * (k + 0.5) / n
            base = H.empty("arm", (0.17 * math.cos(a), 0.17 * math.sin(a), 0.2), body)
            base.rotation_euler = (0, 0.75, a)
            segs = []
            par = base
            r0 = 0.07
            for j in range(5):
                L = 0.13 - j * 0.012
                r1 = r0 * 0.78
                H.cyl((L / 2, 0, 0), r0, L, skin, rot=(0, math.pi / 2, 0), parent=par, verts=14, r2=r1)
                H.ball((L, 0, 0), r1, skin, parent=par, seg=12)
                H.ball((L * 0.5, 0, -r0 * 0.85), r0 * 0.42, light, scale=(1, 0.9, 0.4), parent=par, seg=8)
                nxt = H.empty("arm_j", (L, 0, 0), par)
                segs.append(nxt)
                par = nxt; r0 = r1
            arms.append((base, segs, a, k))

        def mv_body(u, t):
            body.location = (0, 0, 0.03 * math.sin(2 * math.pi * 0.6 * t + ph))
            body.rotation_euler = (0, 0.04 * math.sin(2 * math.pi * 0.45 * t + ph), 0)
            head.scale = (1 + 0.025 * math.sin(2 * math.pi * 0.6 * t + ph),) * 2 + (1 - 0.02 * math.sin(
                2 * math.pi * 0.6 * t + ph),)
        H.key_every_frame(body, mv_body)
        H.key_every_frame(head, lambda u, t: None)

        for base, segs, a, k in arms:
            front = math.sin(a) < -0.3 and abs(math.cos(a)) < 0.95
            for j, s in enumerate(segs):
                def mvs(u, t, s=s, j=j, a=a, k=k, front=front):
                    curl = -0.42 - 0.08 * j
                    w = wave * 0.28 * math.sin(2 * math.pi * 0.55 * t - j * 0.7 + k * 0.8 + ph)
                    if hug and front:
                        curl = -0.2 - 0.05 * j
                    s.rotation_euler = (0, curl + w, 0.12 * wave * math.sin(1.3 * t + k))
                H.key_every_frame(s, mvs)
            if hug and front:
                def mvh(u, t, base=base, a=a):
                    base.rotation_euler = (0, -0.25 + 0.08 * math.sin(2 * t), a)
                H.key_every_frame(base, mvh)
        return root

    # ---------------------------------------------------------------- flag box
    def flag_panel(parent, loc, w, h, flag, rot=(0, 0, 0), thick=0.006):
        p = H.empty("flag", loc, parent); p.rotation_euler = rot
        spec = FLAGS.get(flag, FLAGS["germany"])
        if spec == "cross":
            H.box((0, 0, 0), (w, thick, h), H.M("#ffffff", 0.5), parent=p)
            H.box((0, -0.002, 0), (w, thick, h * 0.2), H.M("#ce1124", 0.5), parent=p)
            H.box((0, -0.002, 0), (w * 0.12, thick, h), H.M("#ce1124", 0.5), parent=p)
        else:
            nst = len(spec)
            for i, c in enumerate(spec):
                z = h / 2 - h * (i + 0.5) / nst
                H.box((0, 0, z), (w, thick, h / nst + 0.0005), H.M(c, 0.5), parent=p)
            if flag == "ghana":
                H.ball((0, -0.006, 0), h * 0.1, H.M("#111111", 0.5), scale=(1, 0.2, 1), parent=p, seg=8)
            if flag == "australia":
                for (x, z) in ((0.2, -0.2), (0.25, 0.15), (0.32, -0.05), (-0.25, -0.25)):
                    H.ball((x * w, -0.006, z * h), h * 0.06, H.M("#ffffff", 0.4), scale=(1, 0.2, 1), parent=p, seg=8)
        return p

    def flag_box(root, o):
        S = 0.34
        flag = o.get("flag", "germany")
        box = H.empty("fbox", (0, 0, 0), root)
        plastic = H.M("#e8f6ff", 0.05, alpha=0.22)
        edge = H.M("#ffffff", 0.2, alpha=0.6)
        H.box((0, 0, S / 2), (S, S, S), plastic, parent=box)
        for sx in (-1, 1):
            for sy in (-1, 1):
                H.box((sx * S / 2, sy * S / 2, S / 2), (0.012, 0.012, S), edge, parent=box)
        H.box((0, 0, 0.006), (S, S, 0.012), H.M("#d9eef8", 0.2, alpha=0.5), parent=box)
        flag_panel(box, (0, -S / 2 - 0.004, S * 0.52), S * 0.86, S * 0.56, flag)
        if o.get("mussel", True):
            sh = H.M("#24283c", 0.25, metal=0.2)
            for sx in (-1, 1):
                H.ball((0.0, 0.02, 0.05), 0.085, sh, scale=(1.0, 0.5, 0.42), parent=box, seg=16,
                       ).rotation_euler = (0, sx * 0.25, 0.4)
            H.ball((0.0, 0.0, 0.07), 0.05, H.M("#ff9a5a", 0.5), scale=(1.1, 0.6, 0.4), parent=box, seg=10)
        lid = H.empty("lid", (0, 0, S), box)
        H.box((0, 0, 0.012), (S + 0.02, S + 0.02, 0.024), H.M("#ffffff", 0.2, alpha=0.55), parent=lid)
        flag_panel(lid, (0, 0, 0.026), S * 0.8, S * 0.52, flag, rot=(math.pi / 2, 0, 0))
        if o.get("glow", False):
            H.ball((0, 0, S / 2), S * 0.72, H.M("#ffd56a", 0.5, emit=1.2, alpha=0.08), parent=box, seg=20)
        tick = None
        if o.get("tick", False):
            tick = H.empty("tick", (0, 0, S + 0.2), box)
            H.cyl((0, 0, 0), 0.085, 0.02, H.M("#2fbf5a", 0.3, emit=0.6), rot=(math.pi / 2, 0, 0), parent=tick,
                  verts=24)
            wm = H.M("#ffffff", 0.3, emit=1.0)
            H.box((-0.025, -0.014, -0.01), (0.05, 0.01, 0.018), wm, rot=(0, -0.8, 0), parent=tick)
            H.box((0.02, -0.014, 0.012), (0.085, 0.01, 0.018), wm, rot=(0, 0.9, 0), parent=tick)
        opn = o.get("open"); low = o.get("lower"); pop = o.get("pop")

        def mvbox(u, t):
            z = 0.0
            if low:
                z = 1.6 * (1 - win(u, low))
            s = 1.0
            if pop:
                x = (u - pop[0]) / max(1e-6, pop[1] - pop[0])
                s = spring(x)
            box.location = (0, 0, z)
            box.scale = (s, s, s)
        H.key_every_frame(box, mvbox)

        def mvlid(u, t):
            if not opn:
                return
            k = win(u, opn)
            lid.location = (0.25 * k, 0, S + 0.35 * math.sin(k * math.pi * 0.9) + 0.05 * k)
            lid.rotation_euler = (0, 2.2 * k, 0)
        H.key_every_frame(lid, mvlid)
        if tick is not None:
            def mvt(u, t):
                tick.rotation_euler = (0, 0, 0.15 * math.sin(2.5 * t))
                tick.location = (0, 0, S + 0.2 + 0.02 * math.sin(3 * t))
            H.key_every_frame(tick, mvt)
        return root

    # ---------------------------------------------------------------- ball + pan
    def soccer_ball(root, o):
        r = 0.11
        b = H.empty("ball", (0, 0, r), root)
        H.ball((0, 0, 0), r, H.M("#fafafa", 0.35), parent=b, seg=32)
        phi = (1 + 5 ** 0.5) / 2
        pts = [(0, 1, phi), (0, -1, phi), (0, 1, -phi), (0, -1, -phi), (1, phi, 0), (-1, phi, 0), (1, -phi, 0),
               (-1, -phi, 0), (phi, 0, 1), (-phi, 0, 1), (phi, 0, -1), (-phi, 0, -1)]
        blk = H.M("#1b1b1b", 0.4)
        for (x, y, z) in pts:
            n = (x * x + y * y + z * z) ** 0.5
            d = (x / n, y / n, z / n)
            pv = H.empty("patch", (d[0] * r * 0.93, d[1] * r * 0.93, d[2] * r * 0.93), b)
            pv.rotation_euler = (math.acos(max(-1, min(1, d[2]))), 0, math.atan2(d[0], -d[1]) if (d[0] or d[1]) else 0)
            H.cyl((0, 0, 0), r * 0.36, r * 0.16, blk, parent=pv, verts=5)
        return root

    def frying_pan(root, o):
        p = H.empty("pan", (0, 0, 0), root)
        iron = H.M("#2a2a2e", 0.35, metal=0.8)
        H.cyl((0, 0, 0), 0.15, 0.02, iron, parent=p, verts=32)
        bpy.ops.mesh.primitive_torus_add(major_radius=0.15, minor_radius=0.014, location=(0, 0, 0.025))
        t = bpy.context.object; t.data.materials.append(iron); t.parent = p
        H.cyl((0.15, 0, 0.02), 0.015, 0.06, iron, rot=(0, math.pi / 2, 0), parent=p, verts=10)
        H.cyl((0.27, 0, 0.03), 0.022, 0.2, H.M("#7a4a26", 0.6), rot=(0, math.pi / 2 - 0.1, 0), parent=p, verts=12)
        return root

    # ---------------------------------------------------------------- stadium set
    def set_stadium(spec):
        night = spec.get("time", "night") != "day"
        crowd = spec.get("crowd", ["#1a1a1a", "#dd1f26", "#ffce00", "#ffffff"])
        if night:
            H.sky_dome("#0b1230", "#26305a"); H.world("#141a33", 0.5)
            H.light("SUN", (0, 0, 10), 1.2, "#c8d6ff", rot=(0.5, 0.2, 0))
        else:
            H.outdoor_light()
        # pitch with mowing stripes
        for i in range(-6, 16):
            c = "#3f9a3a" if i % 2 == 0 else "#4cae44"
            H.box((0, i * 1.5 + 0.75, -0.02), (40, 1.5, 0.04), H.M(c, 0.9))
        line = H.M("#f4f4f4", 0.6, emit=0.15)
        H.box((0, 4.2, 0.002), (30, 0.08, 0.006), line)
        bpy.ops.mesh.primitive_torus_add(major_radius=2.2, minor_radius=0.04, location=(0, 4.2, 0.0))
        c = bpy.context.object; c.scale = (1, 1, 0.08); c.data.materials.append(line)
        H.cyl((0, 4.2, 0.002), 0.12, 0.006, line, verts=16)
        # advertising boards
        ads = ["#2b5fd9", "#e23b4e", "#ffcc33", "#2fbf5a"]
        for k in range(-6, 7):
            H.box((k * 2.4, 7.4, 0.4), (2.38, 0.08, 0.8), H.M(ads[k % 4], 0.4, emit=0.9 if night else 0.2))
        # tiered stands with fans
        step = H.M("#5a6375", 0.8)
        rr = H.rnd
        bouncers = []
        for row in range(9):
            y = 8.2 + row * 0.75; z = 0.4 + row * 0.55
            H.box((0, y, z / 2), (34, 0.75, z), step)
            for k in range(46):
                x = -16 + k * 0.7 + rr.uniform(-0.15, 0.15)
                if rr.random() < 0.08:
                    continue
                cc = crowd[rr.randrange(len(crowd))]
                hd = H.ball((x, y - 0.05, z + 0.32), 0.16, H.M(cc, 0.6), scale=(1, 1, 1.25), seg=8)
                if spec.get("bounce", True) and rr.random() < 0.35:
                    bouncers.append((hd, x, y - 0.05, z + 0.32, rr.uniform(0, 6)))
        for hd, x, y, z, ph in bouncers:
            def mv(u, t, hd=hd, x=x, y=y, z=z, ph=ph):
                hd.location = (x, y, z + 0.12 * abs(math.sin(2 * math.pi * 1.1 * t + ph)))
            H.key_every_frame(hd, mv)
        H.box((0, 15.5, 4.5), (34, 0.6, 9), H.M("#2c3344", 0.8))
        # floodlights
        for x in (-12, 12):
            H.cyl((x, 15, 7), 0.25, 14, H.M("#8a92a3", 0.5, metal=0.6), verts=10)
            H.box((x, 14.8, 14.3), (3.2, 0.3, 1.6), H.M("#ffffff", 0.2, emit=2.0 if night else 0.3))
            if night:
                H.light("SPOT", (x, 14, 14), 9000, "#f2f6ff", size=1.5, aim=(0, 1, 0))
        if night:
            H.light("AREA", (0, -4, 5), 700, "#fff1dc", size=6, aim=(0, 1, 0.8))
        if spec.get("confetti", False):
            cols = ["#ffce00", "#dd1f26", "#ffffff", "#1a1a1a", "#4cc9ff"]
            for k in range(70):
                x = rr.uniform(-3.5, 3.5); y = rr.uniform(-0.5, 5); z0 = rr.uniform(0, 4); v = rr.uniform(0.5, 0.9)
                cf = H.box((x, y, z0), (0.05, 0.003, 0.035), H.M(cols[k % 5], 0.5, emit=0.3))
                ph = rr.uniform(0, 6)
                def mvc(u, t, cf=cf, x=x, y=y, z0=z0, v=v, ph=ph):
                    cf.location = (x + 0.15 * math.sin(2 * t + ph), y, 4.0 - ((4.0 - z0) + v * t) % 4.0)
                    cf.rotation_euler = (3 * t + ph, 2 * t, ph)
                H.key_every_frame(cf, mvc)

    return {"props": {"octopus": octopus, "flag_box": flag_box, "soccer_ball": soccer_ball, "frying_pan": frying_pan},
            "sets": {"stadium": set_stadium}}
