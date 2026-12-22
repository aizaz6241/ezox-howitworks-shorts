// PISA library: the Leaning Tower (real scale, 8 storeys, arcades), its lawn and town, and a cut-away soil diorama.
// Sets: "pisa" (real place) and "pisa_cut" (tower on a block of soil, front face cut open). See ../LIBRARY.md.
// Local axes: ground y=0, tower centre x=z=0, it leans towards +x (south, LOW side); -x is the HIGH side (north).
export async function makePisa(ctx) {
  const { THREE, mesh, pbr, label, canvasTex, V, clamp, lerp, EASE, rnd, M } = ctx;
  const D = Math.PI / 180, PIV = -3;                               // the tower turns about the bottom of its foundation
  const std = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.8, ...o });
  const regrade = (mat, filter, over) => {                         // recolour a Poly Haven diffuse map (e.g. tan stone -> white marble)
    const im = mat.map.image, rep = mat.map.repeat.clone(); const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const g = c.getContext('2d');
    g.filter = filter; g.drawImage(im, 0, 0); g.filter = 'none'; if (over) { g.globalCompositeOperation = over[1]; g.globalAlpha = over[2]; g.fillStyle = over[0]; g.fillRect(0, 0, c.width, c.height); }
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; t.repeat.copy(rep); mat.map = t; return mat; };
  const reuse = (mat, rep, o = {}) => { const m = mat.clone(); for (const k of ['map', 'normalMap', 'roughnessMap']) if (m[k]) { m[k] = m[k].clone(); m[k].repeat.set(...rep); m[k].needsUpdate = true; } Object.assign(m, o); return m; };
  const marble = regrade(await pbr('marble_01', [1, 1]), 'grayscale(0.82) brightness(1.5) contrast(0.85)', ['#ffedd2', 'multiply', 0.7]);
  const mCol = std(0xece2cf, { roughness: 0.5 }), mTrim = std(0xdccfb8, { roughness: 0.6 }), mGrey = std(0x9aa0a3, { roughness: 0.6 }), mDark = std(0x8d8578, { roughness: 0.95 });
  const steel = std(0xb9c0c6, { metalness: 0.85, roughness: 0.3 }), dark = std(0x2b2f34, { metalness: 0.6, roughness: 0.5 }), yellow = std(0xf2b81f, { metalness: 0.2, roughness: 0.45 }), brass = std(0xd9a53a, { metalness: 1, roughness: 0.28 });
  const wood = std(0x5b3a22, { roughness: 0.75 });
  const soilTop = await pbr('brown_mud_dry', [6, 0.3]), dirt = await pbr('dirt', [2, 2]);
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), UP = V([0, 1, 0]);
  function ring(g, geo, mat, n, r, y, off = 0, cast = true) {       // n copies around the axis, facing outwards
    const inst = new THREE.InstancedMesh(geo, mat, n); for (let i = 0; i < n; i++) { const a = ((i + off) / n) * Math.PI * 2; q.setFromAxisAngle(UP, Math.PI / 2 - a); m4.compose(V([Math.cos(a) * r, y, Math.sin(a) * r]), q, V([1, 1, 1])); inst.setMatrixAt(i, m4); }
    inst.castShadow = cast; inst.receiveShadow = true; inst.frustumCulled = false; g.add(inst); return inst; }
  function archGeo(w, h, rad, depth, y0 = 0) {                      // panel w x h with a semicircle cut out of its lower edge (y0 = straight part of the opening)
    const s = new THREE.Shape(); s.moveTo(-w / 2, 0); s.lineTo(-rad, 0); if (y0) s.lineTo(-rad, y0); s.absarc(0, y0, rad, Math.PI, 0, true); if (y0) s.lineTo(rad, 0); s.lineTo(w / 2, 0); s.lineTo(w / 2, h); s.lineTo(-w / 2, h); s.closePath();
    const g = new THREE.ExtrudeGeometry(s, { depth, bevelEnabled: false, curveSegments: 14 }); g.translate(0, 0, -depth / 2); return g; }
  const cyl = (r0, r1, h, seg = 64, open = false) => new THREE.CylinderGeometry(r1, r0, h, seg, 1, open);
  const stoneCyl = (g, r, h, y, seg = 72) => g.add(mesh(cyl(r, r, h, seg), reuse(marble, [Math.round((2 * Math.PI * r) / 3.2), h / 3.2]), 0, y + h / 2, 0));

  function tower() {
    const piv = new THREE.Group(); piv.position.y = PIV; const T = new THREE.Group(); T.position.y = -PIV; piv.add(T);
    T.add(mesh(cyl(9.8, 9.8, 3, 64), reuse(marble, [18, 1], { color: new THREE.Color(0xb9b0a0) }), 0, -1.5, 0));     // foundation ring
    for (let i = 0; i < 2; i++) T.add(mesh(cyl(8.5 - i * 0.35, 8.5 - i * 0.35, 0.22, 72), mTrim, 0, 0.11 + i * 0.22, 0));
    // ground storey: blind arcade, 15 engaged columns, lozenges, grey bands
    stoneCyl(T, 7.35, 10.4, 0.4); const n0 = 15, w0 = 2 * 7.62 * Math.tan(Math.PI / n0);
    ring(T, new THREE.CylinderGeometry(0.34, 0.4, 7.3, 18).translate(0, 4.4, 0), mCol, n0, 7.55, 0, 0.25); ring(T, new THREE.BoxGeometry(1.0, 0.3, 0.75).translate(0, 0.65, 0), mTrim, n0, 7.55, 0, 0.25);
    ring(T, new THREE.CylinderGeometry(0.62, 0.38, 0.6, 14).translate(0, 8.25, 0), mTrim, n0, 7.55, 0, 0.25); ring(T, new THREE.BoxGeometry(1.15, 0.18, 0.9).translate(0, 8.62, 0), mCol, n0, 7.55, 0, 0.25);
    ring(T, archGeo(w0, 2.0, w0 / 2 - 0.42, 0.55).translate(0, 8.7, 0), mCol, n0, 7.55, 0, 0.75);
    const loz = new THREE.BoxGeometry(0.95, 0.95, 0.12).rotateZ(Math.PI / 4).translate(0, 7.2, 0); ring(T, loz, mGrey, n0, 7.38, 0, 0.75);
    for (const y of [2.6, 5.0]) T.add(mesh(cyl(7.375, 7.375, 0.16, 72, true), mGrey, 0, y, 0, false));
    const cornice = (r, y) => { T.add(mesh(cyl(r - 0.3, r, 0.28, 72), mTrim, 0, y + 0.14, 0)); T.add(mesh(cyl(r + 0.08, r + 0.08, 0.2, 72), mCol, 0, y + 0.38, 0)); };
    cornice(8.0, 10.75);
    // six open galleries, 30 columns each
    const n = 30, rc = 7.2, w = 2 * rc * Math.tan(Math.PI / n), colG = new THREE.CylinderGeometry(0.16, 0.185, 3.3, 12).translate(0, 1.95, 0), baseG = new THREE.BoxGeometry(0.52, 0.3, 0.52).translate(0, 0.15, 0),
      capG = new THREE.CylinderGeometry(0.34, 0.18, 0.42, 10).translate(0, 3.8, 0), abG = new THREE.BoxGeometry(0.66, 0.13, 0.66).translate(0, 4.07, 0), arG = archGeo(w, 1.15, w / 2 - 0.2, 0.5).translate(0, 4.12, 0);
    for (let k = 0; k < 6; k++) { const y = 11.25 + k * 6; stoneCyl(T, 5.75, 6, y); ring(T, colG, mCol, n, rc, y, 0.5); ring(T, baseG, mTrim, n, rc, y, 0.5, false); ring(T, capG, mTrim, n, rc, y, 0.5, false); ring(T, abG, mCol, n, rc, y, 0.5, false); ring(T, arG, mCol, n, rc, y);
      T.add(mesh(cyl(7.45, 7.45, 0.3, 72), mCol, 0, y + 5.4, 0)); cornice(7.65, y + 5.5); 
      ring(T, new THREE.BoxGeometry(0.9, 2.2, 0.1).translate(0, 1.4, 0), mDark, 3, 5.75, y, 0.3 + k * 0.37, false); }
    // belfry: 12 arches, bronze bells
    const yb = 47.3, wb = 2 * 5.0 * Math.tan(Math.PI / 12); T.add(mesh(cyl(5.3, 5.3, 0.6, 60), mTrim, 0, yb + 0.3, 0)); ring(T, archGeo(wb, 6.0, 0.82, 0.8, 3.4).translate(0, yb + 0.6, 0), mCol, 12, 4.95, 0);
    ring(T, new THREE.CylinderGeometry(0.17, 0.19, 4.6, 10).translate(0, yb + 3.0, 0), mTrim, 12, 5.42, 0, 0.5); for (const [r, y] of [[5.55, 5.6], [5.75, 6.6]]) { T.add(mesh(cyl(r - 0.25, r, 0.3, 60), mTrim, 0, yb + y, 0)); T.add(mesh(cyl(r + 0.06, r + 0.06, 0.18, 60), mCol, 0, yb + y + 0.22, 0)); }
    T.add(mesh(cyl(4.4, 4.4, 0.3, 48), mTrim, 0, yb + 6.75, 0)); ring(T, new THREE.CylinderGeometry(0.03, 0.03, 1.1, 6).translate(0, yb + 7.4, 0), dark, 28, 5.3, 0, 0, false); const rail = mesh(new THREE.TorusGeometry(5.3, 0.045, 6, 72), dark, 0, yb + 7.95, 0, false); rail.rotation.x = Math.PI / 2; T.add(rail);
    const bell = new THREE.LatheGeometry([[0, 1.1], [0.22, 1.08], [0.34, 0.95], [0.4, 0.6], [0.5, 0.25], [0.66, 0], [0.6, 0]].map((p) => new THREE.Vector2(...p)), 28); ring(T, bell.translate(0, yb + 2.2, 0), std(0x7d5a2c, { metalness: 0.9, roughness: 0.4 }), 6, 3.6, 0, 0.5);
    // main door (faces +z), with chains + padlock (fx.lock)
    const dz = 7.34, door = new THREE.Group(); T.add(door); door.scale.x = 0.78; const rz = 0;   // sits between two columns
    door.add(mesh(new THREE.BoxGeometry(2.7, 4.2, 0.5), mTrim, rz, 2.4, dz + 0.02)); door.add(mesh(new THREE.BoxGeometry(3.1, 0.35, 0.8), mCol, rz, 4.6, dz + 0.1)); door.add(mesh(new THREE.BoxGeometry(2.0, 3.5, 0.1), std(0x1d1713), rz, 2.2, dz + 0.24));
    for (const s of [-1, 1]) { for (let i = 0; i < 4; i++) door.add(mesh(new THREE.BoxGeometry(0.225, 3.4, 0.09), wood, s * (0.13 + i * 0.24), 2.17, dz + 0.31)); for (const y of [0.9, 2.2, 3.5]) { door.add(mesh(new THREE.BoxGeometry(0.93, 0.11, 0.03), dark, s * 0.49, y, dz + 0.37)); for (let i = 0; i < 4; i++) { const st = mesh(new THREE.SphereGeometry(0.035, 10, 8), brass, s * (0.13 + i * 0.24), y, dz + 0.39, false); door.add(st); } } }
    const lock = new THREE.Group(); lock.position.set(rz, 0, dz + 0.45); door.add(lock); const link = new THREE.TorusGeometry(0.075, 0.021, 8, 16); link.scale(1.45, 1, 1); const N = 17;
    for (const s of [-1, 1]) for (let i = 0; i < N; i++) { const u = i / (N - 1), l = mesh(link, steel, lerp(-0.98, 0.98, u), 2.25 + s * lerp(-1.0, 1.0, u) - Math.sin(u * Math.PI) * 0.1, i % 2 ? 0.02 : 0); l.rotation.set(i % 2 ? 1.2 : 0.2, 0, s * 0.8); lock.add(l); }
    const pad = new THREE.Group(); pad.scale.x = 1.28; pad.position.set(0, 1.95, 0.1); lock.add(pad); const bs = new THREE.Shape(); bs.moveTo(-0.3, -0.28); bs.lineTo(0.3, -0.28); bs.quadraticCurveTo(0.36, -0.28, 0.36, -0.2); bs.lineTo(0.36, 0.14); bs.quadraticCurveTo(0.36, 0.22, 0.28, 0.22); bs.lineTo(-0.28, 0.22); bs.quadraticCurveTo(-0.36, 0.22, -0.36, 0.14); bs.lineTo(-0.36, -0.2); bs.quadraticCurveTo(-0.36, -0.28, -0.3, -0.28);
    pad.add(mesh(new THREE.ExtrudeGeometry(bs, { depth: 0.16, bevelEnabled: true, bevelSize: 0.025, bevelThickness: 0.025, bevelSegments: 3 }), brass)); const key = mesh(new THREE.CylinderGeometry(0.055, 0.055, 0.03, 20), std(0x1b1b1b), 0, 0.0, 0.19, false); key.rotation.x = Math.PI / 2; pad.add(key); pad.add(mesh(new THREE.BoxGeometry(0.045, 0.14, 0.03), std(0x1b1b1b), 0, -0.08, 0.19, false));
    const sh = new THREE.Group(); const arc = mesh(new THREE.TorusGeometry(0.2, 0.045, 12, 28, Math.PI), steel, 0, 0.36, 0.08); sh.add(arc); for (const s of [-1, 1]) sh.add(mesh(new THREE.CylinderGeometry(0.045, 0.045, 0.24, 12), steel, s * 0.2, 0.25, 0.08)); pad.add(sh); lock.visible = false;
    const sign = label('CLOSED', { w: 1.5, h: 0.42, bg: '#c62828', fg: '#ffffff', font: 900 }); sign.position.set(0, 3.3, 0.06); sign.scale.x = 1.2; lock.add(sign); 
    // 600 t of lead ingots on a concrete ring, high side (-x) — fx.lead
    const lead = new THREE.Group(); T.add(lead); const cr = mesh(new THREE.TorusGeometry(8.75, 0.55, 4, 60, 2.5), std(0xb5b3ad, { roughness: 0.9 }), 0, 0.75, 0); cr.rotation.set(Math.PI / 2, 0, Math.PI - 1.25); lead.add(cr);
    const leadM = std(0x9299a4, { metalness: 0.75, roughness: 0.42 }), ig = new THREE.BoxGeometry(1.62, 0.56, 0.86), ingots = [];
    for (let row = 0; row < 5; row++) for (let i = 0; i < 12; i++) { const a = Math.PI + (i - 5.5) * 0.198 + (row % 2 ? 0.05 : -0.03), b = mesh(ig, leadM, Math.cos(a) * 9.0, 1.5 + row * 0.585, Math.sin(a) * 9.0); b.rotation.y = Math.PI / 2 - a; const cap = mesh(new THREE.BoxGeometry(1.3, 0.06, 0.6), leadM, 0, 0.3, 0, false); b.add(cap); b.userData = { y0: b.position.y, k: row * 12 + i }; lead.add(b); ingots.push(b); }
    lead.visible = false;
    const cutBase = new THREE.Group(); T.add(cutBase); const slab = mesh(new THREE.BoxGeometry(19.6, 3.0, 0.5), reuse(marble, [6, 1], { color: new THREE.Color(0xd9d0c0) }), 0, -1.5, 10.3); cutBase.add(slab); for (const y of [-1.0, -2.0]) cutBase.add(mesh(new THREE.BoxGeometry(19.62, 0.05, 0.52), mDark, 0, y, 10.3, false)); cutBase.visible = false;
    return { piv, T, lock, pad, shackle: sh, lead, ingots, cutBase };
  }

  // ------------------------------------------------ the real place: lawn, paving, town, cypresses, drills, props
  const G = new THREE.Group(), real = tower(); G.add(real.piv);
  const grass = regrade(await pbr('leafy_grass', [230, 230]), 'saturate(1.1) brightness(0.74) contrast(1.1)', ['#4f8a35', 'color', 0.85]); const lawn = mesh(new THREE.CircleGeometry(420, 64), grass, 0, 0, 0, false); lawn.rotation.x = -Math.PI / 2;
  const cleanG = std(0x5f7688, { roughness: 0.95 }), cleanH = std(0x93a8b8, { roughness: 0.9 }); G.add(lawn);
  const paveM = reuse(marble, [10, 10], { color: new THREE.Color(0xd8d0c2) }); const pave = mesh(new THREE.RingGeometry(8, 12.5, 72), paveM, 0, 0.03, 0, false); pave.rotation.x = -Math.PI / 2; G.add(pave);
  const walk = mesh(new THREE.PlaneGeometry(5, 110), reuse(marble, [2, 40], { color: new THREE.Color(0xd8d0c2) }), 0, 0.02, 66, false); walk.rotation.x = -Math.PI / 2; G.add(walk);
  const swaps = [[lawn, grass, cleanG]]; const roofM = await pbr('clay_roof_tiles_02', [5, 2.5]), cols = ['#e9c27a', '#e3a878', '#efdcb5', '#d98f6a', '#f0d08e'];
  const fac = cols.map((c) => std(0xffffff, { map: canvasTex(512, 384, (g, w, h) => { g.fillStyle = c; g.fillRect(0, 0, w, h); for (let i = 0; i < 240; i++) { g.fillStyle = `rgba(${rnd() < 0.5 ? '255,255,255' : '90,50,20'},${rnd() * 0.05})`; g.fillRect(rnd() * w, rnd() * h, 20 + rnd() * 70, 8 + rnd() * 40); }
    for (let r = 0; r < 3; r++) for (let k = 0; k < 5; k++) { const x = 42 + k * 96, y = 34 + r * 118; g.fillStyle = '#f7efdf'; g.fillRect(x - 6, y - 6, 56, 80); g.fillStyle = '#33424a'; g.fillRect(x, y, 44, 68); g.fillStyle = '#3f6b4a'; g.fillRect(x - 22, y, 20, 68); g.fillRect(x + 46, y, 20, 68); g.fillStyle = 'rgba(0,0,0,.25)'; for (let l = 0; l < 8; l++) { g.fillRect(x - 22, y + 4 + l * 8, 20, 2); g.fillRect(x + 46, y + 4 + l * 8, 20, 2); } } g.fillStyle = 'rgba(80,50,30,.35)'; g.fillRect(0, h - 22, w, 22); }) }));
  for (let i = 0; i < 46; i++) { const a = (i / 46) * Math.PI * 2 + 0.03, sn = Math.sin(a); if (sn > 0.86) continue; const r = 118 + (i % 3) * 9, w = 15 + rnd() * 6, h = 9 + rnd() * 6, d = 11; const H = new THREE.Group(); H.position.set(Math.cos(a) * r, 0, sn * r); H.rotation.y = Math.PI / 2 - a + Math.PI; 
    const b = mesh(new THREE.BoxGeometry(w, h, d), fac[i % 5], 0, h / 2, 0); const rf = mesh(new THREE.CylinderGeometry(0.42, 1, 1, 4, 1, false, Math.PI / 4).toNonIndexed(), roofM, 0, h + 1.4, 0); rf.geometry.computeVertexNormals(); rf.scale.set(w * 0.76, 2.8, d * 0.78); H.add(b, rf); swaps.push([b, fac[i % 5], cleanH], [rf, roofM, cleanH]); G.add(H); }
  const cyG = new THREE.LatheGeometry(Array.from({ length: 13 }, (_, i) => { const u = i / 12; return new THREE.Vector2(Math.max(0.02, Math.sin(Math.PI * Math.pow(u, 0.62)) * 1.25 * (0.9 + 0.2 * rnd())), 0.8 + u * 11); }), 14); { const p = cyG.attributes.position; for (let i = 0; i < p.count; i++) p.setXYZ(i, p.getX(i) * (0.86 + rnd() * 0.28), p.getY(i), p.getZ(i) * (0.86 + rnd() * 0.28)); cyG.computeVertexNormals(); }
  const cyM = std(0x2f5230, { roughness: 0.95 }), cyN = 34, cy = new THREE.InstancedMesh(cyG, cyM, cyN); for (let i = 0; i < cyN; i++) { const a = -0.55 + (i / cyN) * (Math.PI + 1.1) + Math.PI, r = 96 + (i % 2) * 7, s = 0.85 + rnd() * 0.4; m4.compose(V([Math.cos(a) * r, 0, Math.sin(a) * r]), q.identity(), V([s, s, s])); cy.setMatrixAt(i, m4); } cy.castShadow = true; cy.frustumCulled = false; G.add(cy); swaps.push([cy, cyM, cleanH]);
  // night flood lights
  const floods = []; for (const x of [-26, 24]) { const s = new THREE.SpotLight(0xffa64d, 0, 120, 0.62, 0.8, 1.1); s.position.set(x, 1, 34); s.target.position.set(1.5, 26, 0); G.add(s, s.target); floods.push(s); }
  // 41 inclined drill tubes on the high side (fx.tubes), 22 cm wide, 0.5 m apart
  const spiral = canvasTex(64, 256, (g, w, h) => { g.fillStyle = '#c3cad0'; g.fillRect(0, 0, w, h); g.strokeStyle = '#5c646b'; g.lineWidth = 16; for (let y = -64; y < h + 64; y += 64) { g.beginPath(); g.moveTo(-8, y); g.lineTo(w + 8, y + 64); g.stroke(); } }, { repeat: [1, 9] });
  const tubeM = new THREE.MeshStandardMaterial({ map: spiral, metalness: 0.75, roughness: 0.35 }); const tubes = new THREE.Group(); G.add(tubes);
  { const L = 11, ang = 30 * D, tg = new THREE.CylinderGeometry(0.11, 0.11, L, 14), cg = new THREE.CylinderGeometry(0.16, 0.16, 1.1, 16), hg = new THREE.BoxGeometry(0.4, 0.95, 0.4), n = 41, dir = V([Math.cos(ang), -Math.sin(ang), 0]); q.setFromUnitVectors(UP, dir.clone().negate());
    const A = new THREE.InstancedMesh(tg, tubeM, n), B = new THREE.InstancedMesh(cg, dark, n), C = new THREE.InstancedMesh(hg, yellow, n); for (let i = 0; i < n; i++) { const top = V([-20.5, 4.1, (i - 20) * 0.5]); m4.compose(top.clone().addScaledVector(dir, L / 2), q, V([1, 1, 1])); A.setMatrixAt(i, m4); m4.compose(top.clone().addScaledVector(dir, 1.1), q, V([1, 1, 1])); B.setMatrixAt(i, m4); m4.compose(top.clone().addScaledVector(dir, 0.2), q, V([1, 1, 1])); C.setMatrixAt(i, m4); }
    for (const x of [A, B, C]) { x.castShadow = x.receiveShadow = true; x.frustumCulled = false; tubes.add(x); }
    for (const [x, y] of [[-19.3, 3.05], [-16.2, 1.25]]) { tubes.add(mesh(new THREE.BoxGeometry(0.22, 0.22, 21.4), dark, x, y, 0)); for (let z = -10; z <= 10; z += 4) tubes.add(mesh(new THREE.BoxGeometry(0.16, y, 0.16), dark, x, y / 2, z)); } }
  const rough = (geo, k) => { const p = geo.attributes.position; const seen = {}; for (let i = 0; i < p.count; i++) { const key = [p.getX(i), p.getY(i), p.getZ(i)].map((v) => v.toFixed(2)).join(); const f = seen[key] ??= 1 + (rnd() - 0.5) * k; p.setXYZ(i, p.getX(i) * f, p.getY(i) * f, p.getZ(i) * f); } geo.computeVertexNormals(); return geo; };
  const clodG = rough(new THREE.IcosahedronGeometry(0.1, 1), 0.5);
  // 70 t = 38 m3 of soil: a real-size heap (r 3.6 m, h 2.8 m) — fx.heap
  const heap = new THREE.Group(); heap.position.set(-24, -0.06, 14); const hp = rough(new THREE.SphereGeometry(1, 40, 20, 0, Math.PI * 2, 0, Math.PI / 2), 0.09); { const p = hp.attributes.position; for (let i = 0; i < p.count; i++) { const r = Math.hypot(p.getX(i), p.getZ(i)); p.setY(i, Math.max(0, Math.pow(Math.max(0, 1 - r), 0.85)) + 0.0); } hp.computeVertexNormals(); } const hm = mesh(hp, dirt, 0, 0, 0); hm.scale.set(4.3, 3.1, 4.3); heap.add(hm);
  for (let i = 0; i < 46; i++) { const a = rnd() * 6.28, r = 2.6 + rnd() * 2.2, c = mesh(clodG, dirt, Math.cos(a) * r, 0.08 + Math.max(0, (3.9 - r) * 0.5), Math.sin(a) * r); c.scale.setScalar(1 + rnd() * 1.8); heap.add(c); } heap.visible = false; G.add(heap);
  // claw-foot bathtub that fills with soil — fx.bath
  const bath = new THREE.Group(); bath.position.set(-24, 0, 14); const en = std(0xffffff, { roughness: 0.16, side: THREE.DoubleSide }); const prof = (o) => [[0.05, 0.16], [0.3, 0.17], [0.42, 0.24], [0.46, 0.4], [0.5, 0.66], [0.52, 0.7]].map(([x, y]) => new THREE.Vector2(Math.max(0.01, x - o), y + (o && y < 0.2 ? o : 0)));
  const sx = 1.85; for (const o of [0, 0.045]) { const m = mesh(new THREE.LatheGeometry(prof(o), 56), en); m.scale.x = sx; bath.add(m); } const rim = mesh(new THREE.TorusGeometry(0.515, 0.032, 12, 72), en, 0, 0.71, 0); rim.rotation.x = Math.PI / 2; rim.scale.set(sx, 1, 1.1); bath.add(rim);
  for (const x of [-0.55, 0.55]) for (const z of [-0.24, 0.24]) { const f = mesh(new THREE.SphereGeometry(0.075, 14, 10), brass, x, 0.07, z); f.scale.y = 0.95; bath.add(f); const lg = mesh(new THREE.CylinderGeometry(0.05, 0.03, 0.17, 10), brass, x * 0.97, 0.17, z * 0.92); bath.add(lg); }
  const fill = mesh(rough(new THREE.SphereGeometry(0.46, 40, 14, 0, Math.PI * 2, 0, Math.PI / 2), 0.05), dirt, 0, 0.3, 0); fill.scale.set(sx * 0.95, 0.5, 0.95); bath.add(fill); const falling = []; for (let i = 0; i < 40; i++) { const c = mesh(clodG, dirt, 0, 0, 0); c.scale.setScalar(0.22 + rnd() * 0.45); c.userData = { x: (rnd() - 0.5) * 1.1, z: (rnd() - 0.5) * 0.4, o: rnd() }; falling.push(c); bath.add(c); } bath.visible = false; G.add(bath);
  // glowing outline of where the tower stood before (fx.ghost = degrees)
  const gm = new THREE.MeshBasicMaterial({ color: 0xffc21f, transparent: true, opacity: 0.6, depthWrite: false, toneMapped: false, side: THREE.BackSide }), ghost = new THREE.Group(); ghost.position.y = PIV; const g1 = new THREE.Group(); g1.position.y = -PIV; ghost.add(g1); g1.add(mesh(cyl(7.42, 7.42, 35.6, 72, true), gm, 0, 29.0, 0, false), mesh(cyl(5.45, 5.45, 7.4, 60, true), gm, 0, 51.0, 0, false));
  for (let k = 0; k <= 6; k++) g1.add(mesh(cyl(k ? 7.73 : 8.08, k ? 7.73 : 8.08, 0.5, 72, true), gm, 0, k ? 11.25 + (k - 1) * 6 + 5.72 : 10.98, 0, false));   // cornices: the outline matches the tower's (back faces only: the tower hides all but the gap)
  ghost.visible = false; G.add(ghost);
  // plumb line from the top edge + ground bar (fx.plumb: [t0,t1]) — the counter itself is fx.hmeasure in the engine
  const pl = new THREE.Group(), pm = new THREE.MeshBasicMaterial({ color: 0xffd23a, toneMapped: false, fog: false }); const pline = mesh(new THREE.CylinderGeometry(0.13, 0.13, 1, 8), pm, 0, 0, 0, false), pbob = mesh(new THREE.ConeGeometry(0.55, 1.3, 20), pm, 0, 0, 0, false); pbob.rotation.x = Math.PI; pl.add(pline, pbob); pl.visible = false; G.add(pl);

  // ------------------------------------------------ the cut-away: a clean block of ground with the front face open
  const C = new THREE.Group(), cut = tower(); C.add(cut.piv); cut.cutBase.visible = true; const X = 25, Z0 = -14, Z1 = 10.05;
  const layer = (y0, y1, mat) => { const m = mesh(new THREE.BoxGeometry(X * 2, y0 - y1, Z1 - Z0), mat, 0, (y0 + y1) / 2, (Z0 + Z1) / 2); C.add(m); return m; };
  const turf = layer(0, -0.7, std(0x4d7f33, { roughness: 0.95 })); const sandM = regrade(await pbr('excavated_soil_wall', [2, 0.4]), 'brightness(1.75) saturate(0.7) contrast(0.75)'), clayM = regrade(await pbr('clay_floor_001', [2, 0.45]), 'grayscale(1) brightness(1.7)', ['#7f9db5', 'multiply', 0.9]);
  layer(-0.7, -10, sandM); const clay = layer(-10, -22, clayM); clayM.emissive = new THREE.Color(0x3aa0ff); clayM.emissiveIntensity = 0; { const g2 = mesh(new THREE.BoxGeometry(X * 2, 0.02, Z1 - Z0), reuse(grass, [14, 7]), 0, 0.011, (Z0 + Z1) / 2, false); C.add(g2); }
  C.add(mesh(new THREE.BoxGeometry(X * 2 + 0.1, 0.14, 0.1), std(0x5d6f7d), 0, -10, Z1 + 0.02, false));
  const txt = (s, w, h, fg = '#ffd23a') => { const l = label(s, { w, h, fg, bg: null, stroke: '#000', font: 900 }); l.renderOrder = 15; l.material.depthTest = false; return l; };
  const lClay = txt('SOFT CLAY', 22, 5); lClay.position.set(0, -15.6, Z1 + 1); C.add(lClay);
  const hi = new THREE.Group(); const lHi = txt('HIGH SIDE', 13, 3.2); lHi.position.set(0, 8.4, 0); hi.add(lHi); { const s = new THREE.Shape(); s.moveTo(-0.7, 6); s.lineTo(0.7, 6); s.lineTo(0.7, 3.2); s.lineTo(1.8, 3.2); s.lineTo(0, 0.9); s.lineTo(-1.8, 3.2); s.lineTo(-0.7, 3.2); s.closePath(); const ar = new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: 0.5, bevelEnabled: true, bevelSize: 0.12, bevelThickness: 0.12 }), new THREE.MeshBasicMaterial({ color: 0xffd23a, toneMapped: false })); hi.add(ar); hi.userData.ar = ar; } hi.position.set(-12.2, 0.3, Z1 + 0.5); C.add(hi);
  // drills on the cut face: from the lawn (left) down to just under the high edge of the foundation
  const cd = []; [[-22.5, 5.2, -6.2, -4.6], [-23.5, 2.6, -8.6, -5.9], [-21, 7.6, -4.4, -5.2]].forEach(([x0, y0, x1, y1], i) => { const a = V([x0, y0, Z1 + 0.35 + i * 0.02]), b = V([x1, y1, Z1 + 0.35 + i * 0.02]), L = a.distanceTo(b), g = new THREE.Group(); g.position.copy(a); g.quaternion.setFromUnitVectors(V([0, -1, 0]), b.clone().sub(a).normalize()); const mt = tubeM.clone(); mt.map = spiral.clone(); mt.map.repeat.set(1, 5); mt.map.needsUpdate = true;
    const tb = mesh(new THREE.CylinderGeometry(0.42, 0.42, 1, 20).translate(0, -0.5, 0), mt), tip = mesh(new THREE.ConeGeometry(0.5, 1.1, 20).rotateX(Math.PI), steel), mot = mesh(new THREE.BoxGeometry(1.7, 2.0, 1.4), yellow, 0, 0.4, 0), cap = mesh(new THREE.CylinderGeometry(0.62, 0.62, 0.7, 20), dark, 0, -0.8, 0); g.add(tb, tip, mot, cap); C.add(g);
    const hole = mesh(new THREE.CircleGeometry(1, 40), new THREE.MeshBasicMaterial({ color: 0x2a1a10 }), x1 + 0.7, y1 - 0.1, Z1 + 0.03, false); C.add(hole); cd.push({ g, tb, tip, L, a, b, mt, hole }); });
  const spit = []; for (let i = 0; i < 36; i++) { const c = mesh(clodG, dirt, 0, 0, 0); c.scale.setScalar(2.4 + rnd() * 2.8); c.userData = { o: rnd(), d: i % 3, vx: -1.5 - rnd() * 3, vy: 4 + rnd() * 3 }; C.add(c); spit.push(c); }
  const pile = heap.clone(true); pile.visible = true; pile.position.set(-21.5, 0, 5.5); C.add(pile);
  // anchors: steel cables from the high side of the foundation deep into the ground — fx.anchor
  const anc = []; [[-9.4, -15.5, -18.5], [-7.6, -10.5, -19.5], [-5.8, -5.5, -18.8]].forEach(([x0, x1, y1], i) => { const a = V([x0, -1.5, Z1 + 0.8]), b = V([x1, y1, Z1 + 0.35]), g = new THREE.Group(); g.position.copy(a); g.quaternion.setFromUnitVectors(V([0, -1, 0]), b.clone().sub(a).normalize()); const L = a.distanceTo(b); const c = mesh(new THREE.CylinderGeometry(0.2, 0.2, 1, 12).translate(0, -0.5, 0), steel); const e = mesh(new THREE.CylinderGeometry(0.75, 0.75, 3.0, 20), yellow); g.add(c, e, mesh(new THREE.BoxGeometry(1.1, 0.9, 0.9), yellow, 0, 0, 0)); C.add(g); anc.push({ g, c, e, L }); });

  const setLean = (tw, deg) => { tw.piv.rotation.z = -deg * D; };
  const seg = (lt, w, e = EASE.inout) => (w ? e(clamp((lt - w[0]) / Math.max(0.01, w[1] - w[0]))) : 0);
  return { groups: { pisa: G, pisa_cut: C }, floods,
    enter(s, clean) { if (s.set !== 'pisa' && s.set !== 'pisa_cut') return; for (const [m, a, b] of swaps) m.material = clean ? b : a; pave.visible = walk.visible = !clean; for (const f of floods) f.intensity = s.env === 'night' ? 60 : 0; },
    update(s, lt, t) {
      if (s.set !== 'pisa' && s.set !== 'pisa_cut') return; const fx = s.fx || {}, tw = s.set === 'pisa' ? real : cut;
      const ln = fx.lean || [5.5, 5.5]; const kl = EASE[fx.lean_ease || 'inout'](clamp((lt - (ln[2] || 0)) / ((ln[3] ?? 1) - (ln[2] || 0)))); const deg = lerp(ln[0], ln[1], kl) + (fx.creak ? Math.sin(t * 23) * 0.03 * fx.creak : 0); setLean(tw, deg);
      tw.lock.visible = fx.lock != null; if (fx.lock != null) { const k = EASE.out(clamp((lt - fx.lock) / 0.16)); tw.shackle.position.y = (1 - k) * 0.16; const b = Math.max(0, lt - fx.lock); tw.pad.rotation.z = lt < fx.lock ? 0.12 : Math.sin(b * 16) * 0.16 * Math.exp(-b * 4); }
      tw.lead.visible = !!fx.lead; if (fx.lead) for (const b of tw.ingots) { const [t0, t1] = fx.lead, k = clamp((lt - lerp(t0, t1, b.userData.k / 60)) / 0.22); b.visible = k > 0; b.position.y = b.userData.y0 + (1 - k * k) * 5; }
      if (s.set === 'pisa') {
        tubes.visible = !!fx.tubes; if (fx.tubes) spiral.offset.y = -t * 0.9;
        heap.visible = !!fx.heap; if (fx.heap) heap.scale.setScalar(Math.max(0.01, seg(lt, fx.heap, EASE.out)));
        bath.visible = !!fx.bath; if (fx.bath) { const k = seg(lt, fx.bath, EASE.lin); fill.visible = k > 0.02; fill.position.y = lerp(0.2, 0.6, k); fill.scale.set(sx * lerp(0.7, 0.98, k), lerp(0.2, 0.62, k), lerp(0.7, 1.0, k)); for (const c of falling) { const u = ((lt * 1.7 + c.userData.o) % 1); c.visible = lt < fx.bath[1] + 0.1; c.position.set(c.userData.x, Math.max(fill.position.y + 0.1, 2.6 - u * u * 2.6), c.userData.z); c.rotation.set(u * 9, u * 7, 0); } }
        ghost.visible = fx.ghost != null; if (fx.ghost != null) { ghost.rotation.z = -fx.ghost * D; gm.opacity = 0.6 * clamp(lt / 0.25); }
        pl.visible = !!fx.plumb; if (fx.plumb) { const k = seg(lt, fx.plumb), e = V([7.95, 47.0 - PIV, 0]).applyAxisAngle(V([0, 0, 1]), -deg * D); e.y += PIV; const y1 = lerp(e.y, 0.9, k); pline.scale.y = Math.max(0.01, e.y - y1); pline.position.set(e.x, (e.y + y1) / 2, 0); pbob.position.set(e.x, y1 - 0.2, 0); }
      } else {
        const ck = fx.clay ? seg(lt, fx.clay) : 0; clayM.emissiveIntensity = ck * (0.32 + 0.12 * Math.sin(t * 6)); lClay.visible = ck > 0.02; lClay.scale.setScalar(Math.max(0.01, ck * (1 + 0.12 * Math.sin(Math.PI * ck))));
        hi.visible = !!fx.high; if (fx.high) { const k = seg(lt, fx.high, EASE.out); hi.scale.setScalar(Math.max(0.01, k)); hi.userData.ar.position.y = Math.sin(t * 7) * 0.45; }
        const dg = fx.dig, dr = fx.drill; cd.forEach((d, i) => { d.g.visible = !!dr; const k = dr ? seg(lt, [dr[0] + i * 0.1, dr[1] + i * 0.1]) : 0, L = Math.max(0.05, d.L * k); d.tb.scale.y = L; d.mt.map.repeat.y = L / 3; d.mt.map.offset.y = -t * 1.6; d.tip.position.y = -L - 0.5; const h = dg ? seg(lt, dg) : 0, c = fx.close ? seg(lt, fx.close) : 0; d.hole.visible = h > 0.01; d.hole.scale.set(2.3 * h * (1 - c * 0.85), 1.0 * h * (1 - c * 0.95), 1); });
        const run = dg && lt > dg[0] && lt < (fx.close ? fx.close[1] : dg[1]); spit.forEach((c) => { const u = (t * 0.9 + c.userData.o) % 1, d = cd[c.userData.d]; c.visible = !!run; c.position.set(d.a.x + c.userData.vx * u, d.a.y + 1 + c.userData.vy * u - 9 * u * u, Z1 + 0.8); c.rotation.set(u * 8, u * 6, 0); });
        pile.visible = !!fx.pile; if (fx.pile) pile.scale.setScalar(Math.max(0.01, 0.75 * seg(lt, fx.pile)));
        anc.forEach((a, i) => { a.g.visible = !!fx.anchor; const k = fx.anchor ? seg(lt, [fx.anchor[0] + i * 0.12, fx.anchor[1] + i * 0.12]) : 0, L = Math.max(0.05, a.L * k); a.c.scale.y = L; a.e.position.y = -L; });
      }
    } };
}
