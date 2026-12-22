"""Wood-frog pieces (added 2026-12-22 for the "frog that freezes solid and wakes up" Short, bucket 7).

sets:
  snow_forest — northern forest clearing. Act at x -1.5..1.5, y -0.5..2 (frog-sized action: target z ≈ 0.25).
                opts: "season": winter (default: deep snow, snow-capped pines, cold blue light) | spring (green
                moss + melting snow patches, bare pines, flowers, warm light), "time": day | sunset | night,
                "snowfall": true (flakes drift down; default true in winter), "leaves": true (dead-leaf bed at x,y 0,0.6
                where the frog hides).
props (face the camera = -Y, origin on the floor):
  frog      — cute wood frog (≈0.45 m tall at scale 1) with the dark "robber mask" through its eyes, big dot eyes,
              pink cheeks. opts: "mood": happy|shock; "sleep": true (eyes closed), "wake_at": u (eyes pop open at u),
              "sleep_at": u (eyes close at u); "frozen": true (icy blue-grey skin + white frost specks);
              "shell": true (static ice crust around it) | "freeze": [u0, u1] (ice crust grows over it) |
              "thaw": [u0, u1] (ice crust shrinks away); "xray": true (see-through skin: heart, liver, brain inside);
              "heart": still|beat, "heart_start": u (grey still heart until u, then a red beating heart);
              "liver_glow": true | u (liver glows gold from u); "sugar": true | u (golden sugar sparks flow from
              the liver into the whole body from u); "brain_at": u (brain lights up pink at u);
              "kick_at": u (little jump in place); "hop_from": [dx, dy] + "hop": [u0, u1] + "hops": 3
              (hops in from that offset to its pos).
  ice_block — clear block of ice (0.72 x 0.62 x 0.64 m) with frosty cracks, bubbles and glints; put a frog at the
              same pos to freeze it inside. opts: "grow": [u0, u1] (ice forms: springy grow), "shatter_at": u
              (block bursts into flying shards), "size": 1.0.
"""


def register(H):
    bpy, math = H.bpy, H.math
    rr = H.rnd

    def win(u, w):
        if w is None:
            return None
        a, b = w
        if u <= a:
            return 0.0
        if u >= b:
            return 1.0
        x = (u - a) / max(1e-6, b - a)
        return x * x * (3 - 2 * x)

    def spring(x):
        if x <= 0:
            return 0.001
        if x >= 1:
            return 1.0
        return max(0.001, 1 - math.exp(-6 * x) * math.cos(10 * x))

    def onoff(obj, fn):
        H.key_every_frame(obj, fn)

    # ---------------------------------------------------------------- frog
    def frog(root, o):
        frozen = o.get("frozen", False); xray = o.get("xray", False)
        mood = o.get("mood", "happy")
        sk = "#a8794a"; bl = "#f0e2c4"; mask = "#3f2717"
        if frozen:
            sk = "#8fa6b8"; bl = "#d6e4ee"; mask = "#3a4a5c"
        al = 0.14 if xray else 1.0
        skin = H.M(sk, 0.45, alpha=al)
        belly = H.M(bl, 0.5, alpha=al * 0.7 if xray else 1.0)
        dark = H.M(mask, 0.5, alpha=max(al, 0.6))
        body = H.empty("frog_body", (0, 0, 0), root)
        # body + head
        H.ball((0, 0.04, 0.19), 0.2, skin, scale=(1.15, 1.05, 0.82), parent=body, seg=36)
        H.ball((0, -0.09, 0.3), 0.16, skin, scale=(1.25, 0.95, 0.78), parent=body, seg=36)
        H.ball((0, -0.15, 0.17), 0.15, belly, scale=(1.0, 0.55, 0.8), parent=body, seg=28)
        # back ridges
        for sx in (-1, 1):
            H.ball((sx * 0.12, 0.05, 0.33), 0.03, H.M("#b4c6d4" if frozen else "#c89c6c", 0.5, alpha=al),
                   scale=(0.6, 4.0, 0.6), parent=body, seg=10)
        # robber mask
        for sx in (-1, 1):
            H.ball((sx * 0.155, -0.12, 0.35), 0.06, dark, scale=(1.3, 1.25, 0.55), parent=body, seg=14)
        # legs
        for sx in (-1, 1):
            H.ball((sx * 0.21, 0.07, 0.1), 0.11, skin, scale=(0.75, 1.35, 0.62), parent=body, seg=20)   # thigh
            H.ball((sx * 0.25, -0.1, 0.018), 0.07, skin, scale=(1.1, 1.7, 0.3), parent=body, seg=14)   # foot
            for k in (-1, 0, 1):
                H.ball((sx * 0.25 + k * 0.035, -0.2, 0.015), 0.022, skin, parent=body, seg=8)
            H.cyl((sx * 0.13, -0.17, 0.08), 0.032, 0.16, skin, parent=body, verts=12)                # arm
            for k in (-1, 0, 1):
                H.ball((sx * 0.13 + k * 0.03, -0.205, 0.012), 0.02, skin, parent=body, seg=8)
        # eyes (bulges + dot eyes + lids)
        blk = H.M("#14100c", 0.25); wht = H.M("#ffffff", 0.2, emit=1.0)
        opens, closes = [], []
        for sx in (-1, 1):
            H.ball((sx * 0.1, -0.13, 0.41), 0.072, skin, parent=body, seg=20)
            e = H.empty("eye", (sx * 0.1, -0.19, 0.43), body)
            er = 0.042 * (1.25 if mood == "shock" else 1.0)
            H.ball((0, 0, 0), er, blk, parent=e, seg=16)
            H.ball((-er * 0.3, -er * 0.75, er * 0.38), er * 0.36, wht, parent=e, seg=8)
            opens.append(e)
            c = H.empty("lid", (sx * 0.1, -0.195, 0.425), body)
            H.box((0, 0, 0), (0.07, 0.012, 0.014), blk, rot=(0, sx * 0.15, 0), parent=c)
            closes.append(c)
            H.ball((sx * 0.17, -0.2, 0.28), 0.035, H.M("#ff8aa0", 0.5, alpha=0.8), scale=(1, 0.4, 0.6),
                   parent=body, seg=10)
        # smile
        if mood == "shock":
            bpy.ops.mesh.primitive_torus_add(major_radius=0.03, minor_radius=0.01, location=(0, -0.24, 0.27),
                                             rotation=(math.pi / 2, 0, 0))
            m = bpy.context.object; m.data.materials.append(blk); m.parent = body
        else:
            for i in range(9):
                a = -1.0 + 2.0 * i / 8
                H.ball((0.07 * math.sin(a), -0.24 + 0.015 * abs(math.sin(a)), 0.285 - 0.03 * math.cos(a)), 0.008,
                       blk, parent=body, seg=6)
        # frost specks
        if frozen:
            fm = H.M("#ffffff", 0.3, emit=0.4)
            for k in range(40):
                a = rr.uniform(0, 2 * math.pi); z = rr.uniform(0.1, 0.42)
                H.ball((0.2 * math.cos(a), 0.02 + 0.18 * math.sin(a), z), rr.uniform(0.006, 0.012), fm, parent=body,
                       seg=6)

        sleep = o.get("sleep", False); wake = o.get("wake_at"); slp = o.get("sleep_at")

        def eyes_open(u):
            if wake is not None:
                return u >= wake
            if slp is not None:
                return u < slp
            return not sleep
        for e in opens:
            onoff(e, lambda u, t, e=e: setattr(e, "scale", (1, 1, 1) if eyes_open(u) else (0.001,) * 3))
        for c in closes:
            onoff(c, lambda u, t, c=c: setattr(c, "scale", (0.001,) * 3 if eyes_open(u) else (1, 1, 1)))

        # organs (x-ray)
        if xray:
            hs = o.get("heart_start"); hmode = o.get("heart", "still")
            red = H.M("#ff2a45", 0.35, emit=1.8); grey = H.M("#c4d2e2", 0.5, emit=0.35)
            hearts = []
            for mat in (grey, red):
                h = H.empty("heart", (0, -0.1, 0.2), body)
                for sx in (-1, 1):
                    H.ball((sx * 0.036, 0, 0.017), 0.045, mat, parent=h, seg=14)
                H.cyl((0, 0, -0.03), 0.067, 0.085, mat, rot=(math.pi, 0, 0), parent=h, verts=16, r2=0.002)
                hearts.append(h)

            def beating(u):
                if hs is not None:
                    return u >= hs
                return hmode == "beat"

            def mvh(u, t, idx):
                b = beating(u)
                if (idx == 1) != b:
                    hearts[idx].scale = (0.001,) * 3; return
                s = 1.0
                if idx == 1:
                    ph = (t * 1.6) % 1.0
                    s = 1.0 + 0.22 * math.exp(-ph * 9) + 0.12 * math.exp(-max(0, ph - 0.18) * 9) * (ph > 0.18)
                hearts[idx].scale = (s, s, s)
            for idx in (0, 1):
                onoff(hearts[idx], lambda u, t, idx=idx: mvh(u, t, idx))
            lg = o.get("liver_glow", False)
            lgu = 0.0 if lg is True else (lg if isinstance(lg, (int, float)) and not isinstance(lg, bool) else None)
            liv_d = H.empty("liver", (0.02, 0.0, 0.13), body)
            H.ball((0, 0, 0), 0.075, H.M("#9a4436", 0.5, emit=0.2), scale=(1.4, 0.8, 0.55), parent=liv_d, seg=18)
            liv_g = H.empty("liver_g", (0.02, 0.0, 0.13), body)
            H.ball((0, 0, 0), 0.078, H.M("#ffb43a", 0.4, emit=1.8), scale=(1.4, 0.8, 0.55), parent=liv_g, seg=18)
            H.ball((0, 0, 0), 0.13, H.M("#ffcf6a", 0.5, emit=1.2, alpha=0.12), scale=(1.4, 0.9, 0.7), parent=liv_g,
                   seg=16)

            def mvl(u, t):
                on = lgu is not None and u >= lgu
                p = 1 + 0.06 * math.sin(t * 6)
                liv_g.scale = (p, p, p) if on else (0.001,) * 3
                liv_d.scale = (0.001,) * 3 if on else (1, 1, 1)
            onoff(liv_g, mvl); onoff(liv_d, lambda u, t: None)
            ba = o.get("brain_at")
            br_d = H.empty("brain", (0, -0.06, 0.34), body)
            H.ball((0, 0, 0), 0.05, H.M("#b89aa6", 0.5), scale=(1.2, 1, 0.8), parent=br_d, seg=14)
            br_g = H.empty("brain_g", (0, -0.06, 0.34), body)
            H.ball((0, 0, 0), 0.052, H.M("#ff8ab8", 0.4, emit=1.6), scale=(1.2, 1, 0.8), parent=br_g, seg=14)

            def mvb(u, t):
                on = ba is not None and u >= ba
                br_g.scale = (1, 1, 1) if on else (0.001,) * 3
                br_d.scale = (0.001,) * 3 if on else (1, 1, 1)
            onoff(br_g, mvb); onoff(br_d, lambda u, t: None)
            sg = o.get("sugar", False)
            sgu = 0.0 if sg is True else (sg if isinstance(sg, (int, float)) and not isinstance(sg, bool) else None)
            if sgu is not None:
                sm = H.M("#ffd56a", 0.3, emit=2.2)
                for k in range(70):
                    a = rr.uniform(0, 2 * math.pi); el = rr.uniform(-0.6, 1.0)
                    tx = (0.24 * math.cos(a) * math.cos(el), 0.03 + 0.2 * math.sin(a) * math.cos(el),
                          0.2 + 0.16 * math.sin(el))
                    sp = H.ball((0.02, 0, 0.13), rr.uniform(0.013, 0.022), sm, parent=body, seg=6)
                    ph = rr.random(); spd = rr.uniform(0.6, 1.0)

                    def mvs(u, t, sp=sp, tx=tx, ph=ph, spd=spd):
                        if u < sgu:
                            sp.scale = (0.001,) * 3; return
                        k2 = ((t - 0) * spd + ph) % 1.0
                        e = 1 - (1 - k2) ** 2
                        sp.location = (0.02 + (tx[0] - 0.02) * e, (tx[1]) * e, 0.13 + (tx[2] - 0.13) * e)
                        s = 1.0 if k2 < 0.85 else max(0.001, (1 - k2) / 0.15)
                        sp.scale = (s, s, s)
                    onoff(sp, mvs)
                # sugar-cube sparkle ring
        # ice crust
        shell_static = o.get("shell", False); fz = o.get("freeze"); th = o.get("thaw")
        if shell_static or fz or th:
            sh = H.empty("shell", (0, -0.03, 0.22), root)
            H.ball((0, 0, 0), 0.32, H.M("#cdeeff", 0.08, emit=0.25, alpha=0.3), scale=(1.15, 1.05, 0.95), parent=sh,
                   seg=28)
            fm = H.M("#ffffff", 0.3, emit=0.6, alpha=0.8)
            for k in range(26):
                a = rr.uniform(0, 2 * math.pi); el = rr.uniform(-0.3, 1.2)
                H.box((0.36 * math.cos(a) * math.cos(el), 0.33 * math.sin(a) * math.cos(el), 0.3 * math.sin(el)),
                      (rr.uniform(0.03, 0.08), 0.004, 0.006), fm,
                      rot=(rr.uniform(0, 3), rr.uniform(0, 3), rr.uniform(0, 3)), parent=sh)

            def mvsh(u, t):
                if fz:
                    k = win(u, fz)
                elif th:
                    k = 1 - win(u, th)
                else:
                    k = 1.0
                s = max(0.001, k)
                sh.scale = (s, s, s)
            onoff(sh, mvsh)

        # body motion: breathing bob, kick, hops
        hop = o.get("hop"); hf = o.get("hop_from", [-1.2, 0.0]); nh = o.get("hops", 3); kick = o.get("kick_at")
        still = frozen or shell_static

        def mvbody(u, t):
            x = y = z = 0.0; sq = 1.0; tilt = 0.0
            if not still:
                sq = 1 + 0.025 * math.sin(t * 5)
            if hop:
                k = win(u, hop)
                if 0 < k < 1:
                    seg = (k * nh) % 1.0
                    z = 0.32 * math.sin(math.pi * seg)
                    tilt = -0.35 * math.cos(math.pi * seg)
                    sq = 1.12 if 0.1 < seg < 0.9 else 0.85
                x = hf[0] * (1 - k); y = hf[1] * (1 - k)
            if kick is not None and kick <= u <= kick + 0.14:
                s2 = (u - kick) / 0.14
                z = max(z, 0.2 * math.sin(math.pi * s2)); sq = 1.1
            body.location = (x, y, z)
            body.scale = (1 / math.sqrt(sq), 1 / math.sqrt(sq), sq)
            body.rotation_euler = (tilt, 0, 0)
        onoff(body, mvbody)
        return root

    # ---------------------------------------------------------------- ice block
    def ice_block(root, o):
        S = o.get("size", 1.0)
        W, D, Hh = 0.72 * S, 0.62 * S, 0.64 * S
        blk = H.empty("ice", (0, 0, 0), root)
        H.box((0, 0, Hh / 2), (W, D, Hh), H.M("#bfe9ff", 0.04, emit=0.1, alpha=0.15), bevel=0.04 * S, parent=blk)
        H.box((0, 0, Hh / 2), (W * 1.01, D * 1.01, Hh * 1.01), H.M("#ffffff", 0.2, emit=0.2, alpha=0.03),
              bevel=0.045 * S, parent=blk)
        edge = H.M("#f4fcff", 0.15, emit=0.5, alpha=0.7)
        for sx in (-1, 1):
            for sy in (-1, 1):
                H.box((sx * W / 2, sy * D / 2, Hh / 2), (0.018, 0.018, Hh * 0.96), edge, parent=blk)
            H.box((sx * W / 2, -D / 2, Hh), (0.018, 0.018, 0.0001 + 0), edge, parent=blk)
        H.box((0, -D / 2, Hh), (W * 0.96, 0.018, 0.018), edge, parent=blk)
        H.box((0, -D / 2, 0.01), (W * 0.96, 0.018, 0.018), edge, parent=blk)
        crack = H.M("#ffffff", 0.3, emit=0.6, alpha=0.55)
        for k in range(9):
            x = rr.uniform(-W * 0.4, W * 0.4); z = rr.uniform(0.08, Hh - 0.08)
            H.box((x, -D / 2 + 0.004, z), (rr.uniform(0.08, 0.2) * S, 0.003, 0.006), crack,
                  rot=(0, rr.uniform(-1.2, 1.2), 0), parent=blk)
        bub = H.M("#ffffff", 0.1, emit=0.3, alpha=0.45)
        for k in range(22):
            H.ball((rr.uniform(-W * 0.45, W * 0.45), rr.uniform(-D * 0.45, D * 0.45), rr.uniform(0.04, Hh - 0.04)),
                   rr.uniform(0.006, 0.014), bub, parent=blk, seg=6)
        gl = H.emit_mat("#eaf8ff", 2.5)
        glints = []
        for k in range(7):
            g = H.ball((rr.uniform(-W / 2, W / 2), -D / 2 - 0.01, rr.uniform(0.1, Hh)), 0.012, gl, parent=blk, seg=6)
            glints.append((g, rr.uniform(0, 6), rr.uniform(2, 4)))
        for g, ph, sp in glints:
            onoff(g, lambda u, t, g=g, ph=ph, sp=sp: setattr(g, "scale", (max(0.001, math.sin(t * sp + ph)) ** 4,) * 3))
        grow = o.get("grow"); sat = o.get("shatter_at")

        def mvblk(u, t):
            s = 1.0
            if grow:
                x = (u - grow[0]) / max(1e-6, grow[1] - grow[0])
                s = spring(x)
            if sat is not None and u >= sat:
                s = max(0.001, 1 - (u - sat) / 0.03)
            blk.scale = (s, s, s)
        onoff(blk, mvblk)
        if sat is not None:
            shm = H.M("#dff5ff", 0.05, emit=0.35, alpha=0.5)
            dur = (H.NF - 1) / H.FPS
            for k in range(18):
                p0 = (rr.uniform(-W / 2, W / 2), rr.uniform(-D / 2, D / 2), rr.uniform(0.05, Hh))
                v = (p0[0] * rr.uniform(4, 7), -abs(rr.uniform(1.0, 2.6)) + p0[1] * 2, rr.uniform(1.2, 2.6))
                sz = rr.uniform(0.05, 0.11) * S
                sd = H.box(p0, (sz, sz * 0.7, sz * 0.8), shm, bevel=0.006, parent=root,
                           rot=(rr.uniform(0, 3), rr.uniform(0, 3), rr.uniform(0, 3)))
                spn = (rr.uniform(-8, 8), rr.uniform(-8, 8), rr.uniform(-8, 8))

                def mvsd(u, t, sd=sd, p0=p0, v=v, spn=spn):
                    if u < sat:
                        sd.scale = (0.001,) * 3; sd.location = p0; return
                    tt = (u - sat) * dur
                    sd.location = (p0[0] + v[0] * tt, p0[1] + v[1] * tt, max(0.03, p0[2] + v[2] * tt - 4.9 * tt * tt))
                    sd.rotation_euler = (spn[0] * tt, spn[1] * tt, spn[2] * tt)
                    s = max(0.001, 1 - tt / 1.6)
                    sd.scale = (s, s, s)
                onoff(sd, mvsd)
        return root

    # ---------------------------------------------------------------- set
    def pine(x, y, h, snow):
        trunk = H.M("#5b3a26", 0.8); green = H.M("#2d5a3e", 0.75); sn = H.M("#f3f8ff", 0.6)
        H.cyl((x, y, h * 0.12), 0.08 * h / 3, h * 0.25, trunk, verts=8)
        for i in range(4):
            z = h * (0.22 + i * 0.19); r = h * (0.32 - i * 0.065)
            H.cyl((x, y, z + h * 0.11), r, h * 0.26, green, verts=12, r2=0.01)
            if snow:
                H.cyl((x, y, z + h * 0.16), r * 0.72, h * 0.16, sn, verts=12, r2=0.01)

    def set_snow_forest(spec):
        season = spec.get("season", "winter"); T = spec.get("time", "day")
        winter = season != "spring"
        if T == "night":
            H.world("#0b1430", 0.3); H.sky_dome("#08112e", "#2a3d70")
            H.light("SUN", (5, -5, 8), 1.4, "#a9bcff", size=2, rot=(math.radians(55), 0, math.radians(35)))
            H.light("AREA", (-2, -3, 2.5), 60, "#7f9bff", size=4, aim=(0, 0.6, 0.3))
            H.ball((-7, 26, 10), 1.3, H.M("#eef3ff", emit=6))
        elif T == "sunset":
            H.world("#ffb080", 0.6); H.sky_dome("#6f86c8", "#ffb47a")
            H.light("SUN", (-6, 8, 3), 3.0, "#ffb070", size=2, rot=(math.radians(78), 0, math.radians(200)))
            H.light("AREA", (0, -4, 3), 140, "#ffe2c8", size=5, aim=(0, 0.7, 0.3))
        else:
            if winter:
                H.world("#cfe0f5", 0.8); H.sky_dome("#7fa6d6", "#eef4fb")
                H.light("SUN", (4, -4, 6), 3.2, "#fff1de", size=2, rot=(math.radians(52), 0, math.radians(30)))
                H.light("AREA", (-2, -4, 3), 120, "#dfeaff", size=5, aim=(0, 0.6, 0.3))
            else:
                H.outdoor_light()
        if winter:
            H.ground("#e9f1fa")
            sm = H.M("#f6faff", 0.55)
            for k in range(26):
                x = rr.uniform(-9, 9); y = rr.uniform(-1.5, 12)
                if abs(x) < 1.6 and y < 2.6:
                    continue
                H.ball((x, y, 0), rr.uniform(0.4, 1.2), sm, scale=(1.6, 1.2, 0.35), seg=16)
        else:
            H.ground("#6fa54e")
            sm = H.M("#f2f6fb", 0.6)
            for k in range(10):
                x = rr.uniform(-6, 6); y = rr.uniform(1.5, 10)
                H.ball((x, y, 0), rr.uniform(0.3, 0.8), sm, scale=(1.6, 1.2, 0.12), seg=12)
            cols = ["#ffd34d", "#ff8fb1", "#ffffff", "#9fd0ff", "#c99bff"]
            for k in range(70):
                x = rr.uniform(-4, 4); y = rr.uniform(-0.8, 6)
                if abs(x) < 0.7 and -0.2 < y < 1.4:
                    continue
                H.cyl((x, y, 0.06), 0.006, 0.12, H.M("#3f7a32", 0.7), verts=5)
                H.ball((x, y, 0.13), 0.035, H.M(cols[k % 5], 0.5, emit=0.15), scale=(1, 1, 0.6), seg=8)
            mm = H.M("#4f8a3c", 0.9)
            for k in range(30):
                H.ball((rr.uniform(-5, 5), rr.uniform(-1, 8), 0), rr.uniform(0.1, 0.3), mm, scale=(1.5, 1.3, 0.35),
                       seg=10)
        for (x, y, h) in ((-2.4, 3.2, 3.4), (2.6, 3.8, 3.8), (-4.2, 6.5, 4.6), (0.6, 7.5, 4.2), (4.6, 6.0, 4.4),
                          (-1.2, 10, 5), (3.0, 11, 5.2), (-6, 9, 5), (6.5, 9.5, 5.5), (-3.2, 1.6, 2.6),
                          (3.4, 1.9, 2.8)):
            pine(x, y, h, winter)
        if spec.get("leaves", True):
            lc = ["#8a5a2e", "#a8703a", "#6e4424", "#b98544"]
            for k in range(40):
                a = rr.uniform(0, 2 * math.pi); r = rr.uniform(0, 0.75)
                H.ball((r * math.cos(a), 0.6 + r * math.sin(a) * 0.7, 0.005), rr.uniform(0.04, 0.07),
                       H.M(lc[k % 4], 0.8), scale=(1.4, 0.8, 0.12), seg=8).rotation_euler = (0, 0, rr.uniform(0, 3))
        if spec.get("snowfall", winter):
            fm = H.M("#ffffff", 0.4, emit=0.5)
            for k in range(110):
                x = rr.uniform(-3.2, 3.2); y = rr.uniform(-1.5, 5); z0 = rr.uniform(0, 3.2); v = rr.uniform(0.25, 0.5)
                f = H.ball((x, y, z0), rr.uniform(0.008, 0.016), fm, seg=6)
                ph = rr.uniform(0, 6)

                def mvf(u, t, f=f, x=x, y=y, z0=z0, v=v, ph=ph):
                    f.location = (x + 0.08 * math.sin(1.5 * t + ph), y, 3.2 - ((3.2 - z0) + v * t) % 3.2)
                H.key_every_frame(f, mvf)

    return {"props": {"frog": frog, "ice_block": ice_block}, "sets": {"snow_forest": set_snow_forest}}
