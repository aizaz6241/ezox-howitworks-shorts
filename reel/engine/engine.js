// EZOXIFY reel engine — flat 2D cartoon characters (thick ink outline, big round heads, stick legs) living in a
// realistic 3D world (Poly Haven CC0 HDRI skies, PBR textures and models, real sun + shadows, haze, depth of field).
// Driven by /spec.json (built by ../make_reel.py). window.renderAt(t) draws frame t; window.DURATION is the length.
import * as THREE from 'three';
import { RGBELoader } from 'three/addons/loaders/RGBELoader.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { makePisa } from './pisa.js';

const W = 1080, H = 1920;
const SPEC = await (await fetch('spec.json')).json();
window.DURATION = SPEC.duration;

// ------------------------------------------------------------------ renderer + post
const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
document.getElementById('stage').prepend(renderer.domElement);
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(35, W / H, 0.1, 6000);
const rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 });
const composer = new EffectComposer(renderer, rt);
composer.addPass(new RenderPass(scene, camera));
const bokeh = new BokehPass(scene, camera, { focus: 10, aperture: 0.0002, maxblur: 0.008 }); composer.addPass(bokeh);
const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), 0.1, 0.4, 0.95); composer.addPass(bloom);
composer.addPass(new OutputPass());
const grade = new ShaderPass({
  uniforms: { tDiffuse: { value: null }, time: { value: 0 }, tint: { value: new THREE.Vector3(1, 1, 1) }, sat: { value: 1.05 }, vig: { value: 0.12 } },
  vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: `uniform sampler2D tDiffuse; uniform float time, sat, vig; uniform vec3 tint; varying vec2 vUv;
    float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898,78.233)) + time*17.0) * 43758.5453); }
    void main(){ vec4 c = texture2D(tDiffuse, vUv); float l = dot(c.rgb, vec3(.299,.587,.114));
      c.rgb = mix(vec3(l), c.rgb, sat) * tint; vec2 d = vUv - 0.5; d.x *= 0.5625;
      c.rgb *= mix(1.0 - vig, 1.0, smoothstep(0.75, 0.25, length(d))); gl_FragColor = c; }`,
});
composer.addPass(grade);

// ------------------------------------------------------------------ helpers
let seed = 11; const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, k) => a + (b - a) * k;
const V = (a) => new THREE.Vector3(...a);
const EASE = { lin: (x) => x, inout: (x) => x * x * (3 - 2 * x), out: (x) => 1 - (1 - x) ** 3, in: (x) => x ** 3, smooth: (x) => x * x * x * (x * (x * 6 - 15) + 10) };
const col = (c) => new THREE.Color(c);
const noise1 = (t, s = 0) => Math.sin(t * 1.3 + s) * 0.5 + Math.sin(t * 2.7 + s * 2.1) * 0.3 + Math.sin(t * 5.1 + s * 3.7) * 0.2;
function canvasTex(w, h, draw, opts = {}) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d'); g.lineJoin = g.lineCap = 'round'; draw(g, w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  if (opts.repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...opts.repeat); }
  return t;
}
function shadowy(m, cast = true, recv = true) { m.traverse((o) => { if (o.isMesh) { o.castShadow = cast; o.receiveShadow = recv; } }); return m; }
function mesh(geo, mat, x = 0, y = 0, z = 0, cast = true) { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = cast; m.receiveShadow = true; return m; }

// ------------------------------------------------------------------ assets (Poly Haven CC0, fetched by fetch_assets.py)
const texLoader = new THREE.TextureLoader(), hdrLoader = new RGBELoader(), gltfLoader = new GLTFLoader();
const pmrem = new THREE.PMREMGenerator(renderer);
const ENV = {}, TEX = {}, MODEL = {};
const loadTex = (p, srgb) => new Promise((ok) => texLoader.load(p, (t) => { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; if (srgb) t.colorSpace = THREE.SRGBColorSpace; ok(t); }, undefined, () => ok(null)));
async function pbr(name, repeat = [1, 1], extra = {}) {
  const [d, n, r] = await Promise.all([loadTex(`assets/tex/${name}/diff.jpg`, true), loadTex(`assets/tex/${name}/nor.jpg`), loadTex(`assets/tex/${name}/rough.jpg`)]);
  for (const t of [d, n, r]) if (t) t.repeat.set(...repeat);
  return new THREE.MeshStandardMaterial({ map: d, normalMap: n, roughnessMap: r, roughness: 1, ...extra });
}
async function hdr(name) {
  const t = await new Promise((ok) => hdrLoader.load(`assets/hdri/${name}.hdr`, ok)); t.mapping = THREE.EquirectangularReflectionMapping;
  return { bg: t, env: pmrem.fromEquirectangular(t).texture };
}
async function model(name) {
  const g = await new Promise((ok) => gltfLoader.load(`assets/models/${name}/${name}.gltf`, ok, undefined, () => ok(null)));
  return g ? shadowy(g.scene) : new THREE.Group();
}
const M = (name) => (MODEL[name] ? MODEL[name].clone(true) : new THREE.Group());

// ------------------------------------------------------------------ lights + environments
const sun = new THREE.DirectionalLight(0xfff1dc, 3.2); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.03; scene.add(sun, sun.target);
const hemi = new THREE.HemisphereLight(0xdfeaff, 0x6b5a48, 0.35); scene.add(hemi);
const ENVS = {
  day: { hdr: 'kloofendal_48d_partly_cloudy_puresky', bgI: 1.0, envI: 1.0, sun: [0xfff1dc, 3.4], sunDir: [0.55, 0.62, 0.45], fog: [0xb9cde0, 0.00016], exp: 1.0, tint: [1.02, 1.0, 0.97], char: 0xffffff },
  storm: { hdr: 'kloofendal_48d_partly_cloudy_puresky', bgI: 0.16, blur: 0.25, envI: 0.35, sun: [0x9fb2c8, 0.6], sunDir: [-0.4, 0.8, 0.3], fog: [0x3d4651, 0.0009], exp: 1.0, tint: [0.8, 0.9, 1.05], sat: 0.55, char: 0xb9c3cf },
  interior: { hdr: 'entrance_hall', bgI: 0, envI: 0.55, sun: [0xffe2bc, 1.4], sunDir: [0.3, 0.9, 0.35], fog: [0x0e0d0c, 0.0], exp: 1.05, tint: [1.04, 1.0, 0.94], char: 0xfff6ea },
  studio: { hdr: 'entrance_hall', bgI: 0, bgCol: '#eef2f6', envI: 0.7, sun: [0xffffff, 2.4], sunDir: [0.4, 0.9, 0.5], fog: [0xeef2f6, 0.0], exp: 1.0, tint: [1, 1, 1], char: 0xffffff },
  diorama: { hdr: 'kloofendal_48d_partly_cloudy_puresky', bgI: 0, bgCol: '#a9d3ee', envI: 0.8, sun: [0xfff4e4, 3.0], sunDir: [-0.45, 0.62, 0.62], fog: [0xa9d3ee, 0.0], exp: 1.0, tint: [1.01, 1.0, 0.99], char: 0xffffff },
  night: { hdr: 'qwantani_moonrise_puresky', bgI: 0.2, envI: 0.2, sun: [0xa9c4ff, 0.55], sunDir: [-0.5, 0.6, 0.5], fog: [0x141c2c, 0.0006], exp: 1.0, tint: [0.92, 0.97, 1.08], sat: 1.0, char: 0xa9b3c8 },
  office: { hdr: 'kloofendal_48d_partly_cloudy_puresky', bgI: 1.0, envI: 0.8, sun: [0xfff1dc, 2.6], sunDir: [0.35, 0.5, -0.8], fog: [0xc9d9ea, 0.00055], exp: 1.0, tint: [1.02, 1.0, 0.97], char: 0xffffff },
};
let curEnv = null;
function applyEnv(name) {
  const e = ENVS[name] || ENVS.day; if (curEnv === name) return; curEnv = name;
  const h = ENV[e.hdr]; scene.environment = h.env; scene.environmentIntensity = e.envI;
  if (e.bgI > 0) { scene.background = h.bg; scene.backgroundIntensity = e.bgI; scene.backgroundBlurriness = e.blur || 0; } else scene.background = col(e.bgCol || '#15120f');
  grade.uniforms.sat.value = e.sat ?? 1.05;
  sun.color.set(e.sun[0]); sun.intensity = e.sun[1]; scene.fog = e.fog[1] > 0 ? new THREE.FogExp2(e.fog[0], e.fog[1]) : null;
  renderer.toneMappingExposure = e.exp; grade.uniforms.tint.value.set(...e.tint);
  for (const c of charMats) c.color.set(e.char);
}
const charMats = [];

// stylised low-poly tree (cheap: the Poly Haven trees are 1.6 M triangles each)
const leafMats = ['#4f7f3a', '#5d8f40', '#3f6f33'].map((c) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.85, flatShading: true }));
const barkMat = new THREE.MeshStandardMaterial({ color: 0x5a4030, roughness: 0.9 });
function tree() {
  const g = new THREE.Group(); g.add(mesh(new THREE.CylinderGeometry(0.18, 0.28, 3.2, 7), barkMat, 0, 1.6, 0));
  for (let k = 0; k < 5; k++) { const r = 1.3 + rnd() * 0.9; const b = mesh(new THREE.IcosahedronGeometry(r, 1), leafMats[k % 3], (rnd() - 0.5) * 2, 3.6 + rnd() * 1.8, (rnd() - 0.5) * 2); b.scale.y = 0.85; g.add(b); }
  return g;
}
// ------------------------------------------------------------------ CITY + TAIPEI 101
const SETS = {};
function facadeTex(base, frame, cols, rows, lit = 0) {
  return canvasTex(512, 512, (g, w, h) => {
    g.fillStyle = frame; g.fillRect(0, 0, w, h);
    const cw = w / cols, rh = h / rows;
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
      const k = rnd(); g.fillStyle = k < lit ? '#ffe3a6' : base; g.globalAlpha = 0.82 + rnd() * 0.18;
      g.fillRect(c * cw + cw * 0.08, r * rh + rh * 0.12, cw * 0.84, rh * 0.7);
      g.globalAlpha = 0.25; g.fillStyle = '#ffffff'; g.fillRect(c * cw + cw * 0.08, r * rh + rh * 0.12, cw * 0.84, rh * 0.12); g.globalAlpha = 1;
    }
  }, { repeat: [1, 1] });
}
function boxUV(w, h, d, mpu = 12, mpv = 4) {      // a box whose UVs are in metres / (mpu, mpv) so facade windows keep their size
  const g = new THREE.BoxGeometry(w, h, d); const uv = g.attributes.uv, pos = g.attributes.position, nrm = g.attributes.normal;
  for (let i = 0; i < uv.count; i++) {
    const nx = Math.abs(nrm.getX(i)), ny = Math.abs(nrm.getY(i));
    const u = nx > 0.5 ? pos.getZ(i) : pos.getX(i); const v = ny > 0.5 ? pos.getZ(i) : pos.getY(i);
    uv.setXY(i, u / mpu, v / mpv);
  }
  return g;
}
const TOWER = { group: null, sway: null, xray: [], ball: null, mats: [], floors: null };
const CITY = { inst: [], mats: [], clean: null, ground: null, gmat: null, roads: [], rmat: null };
function buildTower() {
  const pivot = new THREE.Group(); const T = new THREE.Group(); pivot.add(T); TOWER.sway = pivot;
  const glassTex = facadeTex('#2c6f6b', '#b9cdc8', 4, 6);
  const glass = (rep, xr) => { const t = glassTex.clone(); t.needsUpdate = true; t.repeat.set(...rep); const m = new THREE.MeshStandardMaterial({ map: t, metalness: 0.7, roughness: 0.1, color: 0xd9efea, envMapIntensity: 1.4, emissive: 0x0d4a46, emissiveIntensity: 0 }); TOWER.mats.push(m); if (xr) TOWER.xray.push(m); return m; };
  const frust = (rb, rt, h, y, xr) => { const g = new THREE.CylinderGeometry(rt * Math.SQRT2, rb * Math.SQRT2, h, 4, 1, false, Math.PI / 4); g.computeVertexNormals(); const m = mesh(g, glass([4 * Math.round(rb / 4), h / 4.2], xr), 0, y + h / 2, 0); T.add(m); return m; };
  const ledge = (r, y) => T.add(mesh(new THREE.BoxGeometry(r * 2 + 1.2, 1.1, r * 2 + 1.2), new THREE.MeshStandardMaterial({ color: 0xc9d6d2, metalness: 0.4, roughness: 0.35 }), 0, y, 0));
  // podium (mall) + tapered trunk
  T.add(mesh(boxUV(110, 26, 80, 10, 4.5), new THREE.MeshStandardMaterial({ map: (() => { const t = facadeTex('#3d5c62', '#c7cfcc', 6, 6); t.repeat.set(1, 1); return t; })(), metalness: 0.4, roughness: 0.3 }), 40, 13, 10));
  frust(26, 22, 100, 0); ledge(22, 100);
  // eight flared "bamboo" segments, eight floors each
  for (let i = 0; i < 8; i++) { const y = 100 + i * 35; frust(19, 24.5, 35, y, i >= 6); ledge(24.5, y + 35); }
  frust(15, 13, 22, 380, true); ledge(13.5, 402); frust(11, 9, 18, 402); ledge(9.5, 420);
  T.add(mesh(new THREE.CylinderGeometry(1.3, 3.2, 88, 12), new THREE.MeshStandardMaterial({ color: 0xc8d0d2, metalness: 0.8, roughness: 0.3 }), 0, 464, 0));
  // golden "coin" ornaments on the trunk
  const gold = new THREE.MeshStandardMaterial({ color: 0xd8a83c, metalness: 1, roughness: 0.3 });
  for (const s of [-1, 1]) { const c = mesh(new THREE.CylinderGeometry(7, 7, 1.2, 40), gold, 0, 88, s * 23.2); c.rotation.x = Math.PI / 2; T.add(c); }
  // x-ray ball (exaggerated so it reads from far away), shown only in "xray" shots
  const xb = new THREE.Group(); xb.position.set(0, 375, 0); const xball = mesh(new THREE.SphereGeometry(8.5, 48, 32), new THREE.MeshStandardMaterial({ color: 0xffc547, metalness: 0.9, roughness: 0.25, emissive: 0xb87400, emissiveIntensity: 0.9, transparent: true, opacity: 1 }), 0, -14, 0); xball.renderOrder = 10;
  xb.add(xball); for (let i = 0; i < 8; i++) { const a = (i / 8) * Math.PI * 2; const c = mesh(new THREE.CylinderGeometry(0.3, 0.3, 14, 6), new THREE.MeshStandardMaterial({ color: 0x2a2a2a }), Math.cos(a) * 4, -3, Math.sin(a) * 4); c.renderOrder = 10; xb.add(c); }
  xb.visible = false; T.add(xb); TOWER.ball = xb;
  const fl = new THREE.Group(); const slabM = new THREE.MeshStandardMaterial({ color: 0xf2f5f7, transparent: true, opacity: 0.5, roughness: 0.6, depthWrite: false });
  for (let y = 312; y < 400; y += 8.4) { const k = y < 380 ? 19 + (24.5 - 19) * (((y - 100) % 35) / 35) : 14; const sl = mesh(new THREE.BoxGeometry(k * 1.95, 0.25, k * 1.95), slabM, 0, y, 0, false); fl.add(sl); }
  const core = mesh(new THREE.BoxGeometry(9, 90, 9), new THREE.MeshStandardMaterial({ color: 0xcfd6da, transparent: true, opacity: 0.35, depthWrite: false }), 0, 355, 0, false); fl.add(core);
  const glow = mesh(new THREE.SphereGeometry(9.5, 32, 20), new THREE.MeshBasicMaterial({ color: 0xffd36a, transparent: true, opacity: 0.22, depthWrite: false }), 0, -14, 0, false); glow.scale.setScalar(1.12); glow.renderOrder = 11; xb.add(glow);
  fl.visible = false; T.add(fl); TOWER.floors = fl; TOWER.slabM = slabM;
  shadowy(T); return pivot;
}
async function buildCity() {
  const g = new THREE.Group();
  const pave = await pbr('concrete_pavement', [400, 400]); CITY.gmat = pave; const gnd = mesh(new THREE.PlaneGeometry(40000, 40000), pave, 0, 0, 0, false); pave.map.repeat.set(2600, 2600); pave.normalMap.repeat.set(2600, 2600); if (pave.roughnessMap) pave.roughnessMap.repeat.set(2600, 2600); gnd.rotation.x = -Math.PI / 2; g.add(gnd); CITY.ground = gnd;
  const asph = await pbr('clean_asphalt', [3, 300]);
  for (let k = -12; k <= 12; k++) for (const rot of [0, 1]) { const r = mesh(new THREE.PlaneGeometry(16, 3000), asph, 0, 0.03, 0, false); r.rotation.x = -Math.PI / 2; if (rot) { r.rotation.z = Math.PI / 2; r.position.z = k * 120 + 60; } else r.position.x = k * 120 + 60; g.add(r); CITY.roads.push(r); }
  CITY.rmat = asph; CITY.clean = new THREE.MeshStandardMaterial({ color: 0xeceff2, roughness: 0.85 }); CITY.cleanG = new THREE.MeshStandardMaterial({ color: 0xdfe3e7, roughness: 0.95 }); CITY.cleanR = new THREE.MeshStandardMaterial({ color: 0xc9ced4, roughness: 0.95 });
  // city blocks: instanced boxes in 6 types, each type with its own facade
  const types = [['#41545f', '#b8c0c4'], ['#5d6b74', '#d8d2c6'], ['#2f4250', '#8e9aa3'], ['#6c7a7e', '#e4e0d8'], ['#3b4d45', '#a9b5ae'], ['#4d4a55', '#cfc8c0']];
  const geo = new THREE.BoxGeometry(1, 1, 1); const placed = types.map(() => []);
  for (let bx = -12; bx < 12; bx++) for (let bz = -12; bz < 12; bz++) {
    const cx = bx * 120 + 0, cz = bz * 120 + 0; const dc = Math.hypot(cx, cz);
    for (const [ox, oz] of [[-25, -25], [25, -25], [-25, 25], [25, 25]]) {
      const x = cx + ox, z = cz + oz; if (Math.hypot(x, z) < 110) continue; if (rnd() < 0.12) continue;
      const far = clamp(dc / 1400), h = (14 + rnd() * rnd() * 150) * lerp(1, 0.55, far) + (rnd() < 0.05 ? 120 : 0);
      placed[Math.floor(rnd() * types.length)].push([x, z, 30 + rnd() * 14, h, 30 + rnd() * 14]);
    }
  }
  types.forEach(([b, f], i) => {
    const t = facadeTex(b, f, 6, 10, 0.02); t.repeat.set(1, 1);
    const mat = new THREE.MeshStandardMaterial({ map: t, metalness: 0.3, roughness: 0.45 });
    mat.onBeforeCompile = (sh) => {     // world-space facade UVs so windows keep their size on any box
      sh.vertexShader = sh.vertexShader.replace('#include <uv_vertex>', '#include <uv_vertex>\n vec4 wpX = modelMatrix * instanceMatrix * vec4(position,1.0); vec3 nW = normalize(mat3(modelMatrix * instanceMatrix) * normal);\n#ifdef USE_MAP\n vMapUv = abs(nW.x) > 0.5 ? vec2(wpX.z/24.0, wpX.y/40.0) : vec2(wpX.x/24.0, wpX.y/40.0);\n if (abs(nW.y) > 0.5) vMapUv = vec2(0.02, 0.02);\n#endif');
    };
    const inst = new THREE.InstancedMesh(geo, mat, placed[i].length); const m4 = new THREE.Matrix4();
    placed[i].forEach(([x, z, w, h, d], k) => { m4.compose(V([x, h / 2, z]), new THREE.Quaternion(), V([w, h, d])); inst.setMatrixAt(k, m4); });
    inst.castShadow = inst.receiveShadow = true; g.add(inst); CITY.inst.push(inst); CITY.mats.push(mat);
  });
  // plaza at the tower's foot: trees, lamps, benches, sign
  const STAGE = 2.16, off = (a) => Math.abs(Math.atan2(Math.sin(a - STAGE), Math.cos(a - STAGE))) < 0.42;   // keep a clear 'stage' on the plaza for character shots
  for (let i = 0; i < 22; i++) { const a = (i / 22) * Math.PI * 2 + 0.2, r = 58 + (i % 2) * 16; if (off(a)) continue; const tr = tree(); tr.position.set(Math.cos(a) * r, 0, Math.sin(a) * r); tr.rotation.y = rnd() * 6; tr.scale.setScalar(0.9 + rnd() * 0.5); g.add(tr); }
  for (let i = 0; i < 10; i++) { const a = (i / 10) * Math.PI * 2; if (off(a)) continue; const l = M('street_lamp_01'); l.position.set(Math.cos(a) * 48, 0, Math.sin(a) * 48); l.rotation.y = -a; g.add(l); }
  for (let i = 0; i < 6; i++) { const a = (i / 6) * Math.PI * 2 + 0.5; if (off(a)) continue; const s = M('modular_street_seating'); s.position.set(Math.cos(a) * 40, 0, Math.sin(a) * 40); s.rotation.y = -a; g.add(s); }
  const sign = label('TAIPEI 101', { w: 9, h: 1.6, bg: '#1d2a2b', fg: '#f3d27a', font: 900 }); sign.position.set(0, 1.4, 34); g.add(sign);
  g.add(mesh(new THREE.BoxGeometry(9.6, 1.1, 0.5), new THREE.MeshStandardMaterial({ color: 0x2a2a2a }), 0, 0.55, 33.8)); sign.position.y = 1.9;
  // a ruler next to the tower for "half a kilometre"
  const ruler = new THREE.Group(); ruler.name = 'ruler';
  ruler.add(mesh(new THREE.BoxGeometry(1.4, 508, 1.4), new THREE.MeshBasicMaterial({ color: 0xffd23a }), 0, 254, 0, false));
  for (const y of [0, 508]) ruler.add(mesh(new THREE.BoxGeometry(14, 1.4, 1.4), new THREE.MeshBasicMaterial({ color: 0xffd23a }), 0, y, 0, false));
  const rl = label('508 m', { w: 52, h: 18, bg: null, fg: '#ffd23a', stroke: '#000', font: 900 }); rl.position.set(-30, 300, 0); ruler.add(rl);
  ruler.position.set(-46, 0, 30); ruler.visible = false; g.add(ruler); SETS.ruler = ruler;
  // beams for "pile on more steel"
  const beams = new THREE.Group(); const steel = new THREE.MeshStandardMaterial({ color: 0xb4532a, metalness: 0.6, roughness: 0.45 });
  const sh = new THREE.Shape(); const fw = 0.5, fh = 0.6, t = 0.07; sh.moveTo(-fw / 2, -fh / 2); sh.lineTo(fw / 2, -fh / 2); sh.lineTo(fw / 2, -fh / 2 + t); sh.lineTo(t / 2, -fh / 2 + t); sh.lineTo(t / 2, fh / 2 - t); sh.lineTo(fw / 2, fh / 2 - t); sh.lineTo(fw / 2, fh / 2); sh.lineTo(-fw / 2, fh / 2); sh.lineTo(-fw / 2, fh / 2 - t); sh.lineTo(-t / 2, fh / 2 - t); sh.lineTo(-t / 2, -fh / 2 + t); sh.lineTo(-fw / 2, -fh / 2 + t); sh.closePath();
  const bg = new THREE.ExtrudeGeometry(sh, { depth: 7, bevelEnabled: false }); bg.translate(0, 0, -3.5);
  let k = 0; for (let row = 0; row < 5; row++) for (let i = 0; i < 6 - row; i++) { const b = mesh(bg, steel, (i - (5 - row) / 2) * 0.62, 0.3 + row * 0.6, 0); b.userData.k = k++; b.userData.y0 = b.position.y; beams.add(b); }
  beams.position.set(-23.9, 0, 46.6); beams.rotation.y = 0.983; beams.visible = false; g.add(beams); SETS.beams = beams;
  return g;
}

// a measuring line that grows from the ground with a live number on top ("0 m" -> "508 m")
const MEAS = (() => { const g = new THREE.Group(); const yel = new THREE.MeshBasicMaterial({ color: 0xffd23a, toneMapped: false, fog: false });
  const bar = mesh(new THREE.BoxGeometry(1, 1, 1), yel, 0, 0.5, 0, false); g.add(bar); const cap0 = mesh(new THREE.BoxGeometry(1, 1, 1), yel, 0, 0, 0, false), cap1 = mesh(new THREE.BoxGeometry(1, 1, 1), yel, 0, 0, 0, false); g.add(cap0, cap1);
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 192; const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
  const spr = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, toneMapped: false, fog: false, depthTest: false, sizeAttenuation: false })); spr.renderOrder = 20; spr.center.set(-0.08, 0.3); g.add(spr);
  g.visible = false; scene.add(g); let last = null;
  const draw = (txt) => { if (txt === last) return; last = txt; const c = cv.getContext('2d'); c.clearRect(0, 0, 512, 192); c.font = '900 120px Cap, sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; c.lineWidth = 22; c.strokeStyle = '#000'; c.strokeText(txt, 256, 100); c.fillStyle = '#ffd23a'; c.fillText(txt, 256, 100); tex.needsUpdate = true; };
  return { g, bar, cap0, cap1, spr, draw }; })();
function updateMeasure(m, lt, setOff) {
  MEAS.g.visible = !!m; if (!m) return;
  const k = m.grow ? EASE.inout(clamp((lt - m.grow[0]) / (m.grow[1] - m.grow[0]))) : 1, top = m.top * k, w = m.w || 2.2;
  MEAS.g.position.copy(setOff).add(V([m.x || 0, m.y || 0, m.z || 0]));
  MEAS.bar.scale.set(w, Math.max(0.01, top), w); MEAS.bar.position.y = top / 2; MEAS.cap0.scale.set(w * 8, w, w); MEAS.cap1.scale.set(w * 8, w, w); MEAS.cap1.position.y = top; MEAS.cap1.visible = k > 0.02;
  MEAS.draw(`${Math.round(m.top * k)} ${m.unit || 'm'}`); const sz = m.label || 0.08; MEAS.spr.scale.set(sz * 2.67, sz, 1); MEAS.g.updateMatrixWorld(true); const tp = V([0, top, 0]).applyMatrix4(MEAS.g.matrixWorld).project(camera);   // keep the counter inside the frame
  MEAS.spr.position.set(0, top, 0); if (tp.x < -0.3) MEAS.spr.center.set(-0.12, 0.3); else if (tp.x > 0.3) MEAS.spr.center.set(1.12, 0.3); else MEAS.spr.center.set(0.5, tp.y > 0.8 ? 1.25 : -0.35);
  if (tp.y > 0.86) MEAS.spr.center.y = 1.1;
}
// a HORIZONTAL measuring bar with a live counter: fx.hmeasure {screen:[ndcx,ndcy]} = a floating counter ("600 tons"), or {from:[x,y,z], to:[x,y,z], value: 15, unit: "ft", grow:[t0,t1], w: thickness, label: size, dec}
const HMEAS = (() => { const g = new THREE.Group(); const yel = new THREE.MeshBasicMaterial({ color: 0xffd23a, toneMapped: false, fog: false, depthTest: false }); const mk = () => { const m = mesh(new THREE.BoxGeometry(1, 1, 1), yel, 0, 0, 0, false); m.renderOrder = 18; g.add(m); return m; }; const bar = mk(), a = mk(), b = mk();
  const cv = document.createElement('canvas'); cv.width = 768; cv.height = 192; const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; const spr = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, toneMapped: false, fog: false, depthTest: false, sizeAttenuation: false })); spr.renderOrder = 20; g.add(spr); g.visible = false; scene.add(g); let last = null;
  const draw = (txt) => { if (txt === last) return; last = txt; const c = cv.getContext('2d'); c.clearRect(0, 0, 768, 192); c.font = '900 124px Cap, sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; c.lineWidth = 24; c.strokeStyle = '#000'; c.strokeText(txt, 384, 100); c.fillStyle = '#ffd23a'; c.fillText(txt, 384, 100); tex.needsUpdate = true; }; return { g, bar, a, b, spr, draw }; })();
function updateHMeasure(m, lt, off) {
  HMEAS.g.visible = !!m; if (!m) return; if (m.screen) { m.nobar = 1; m.from = m.to = m.from || [0, 0, 0]; } const k = m.grow ? EASE.inout(clamp((lt - m.grow[0]) / (m.grow[1] - m.grow[0]))) : 1, A = V(m.from).add(off), B = A.clone().lerp(V(m.to).add(off), Math.max(0.001, k)), w = m.w || 0.3;
  const len = A.distanceTo(B); HMEAS.bar.visible = !m.nobar; HMEAS.bar.scale.set(len, w, w); HMEAS.bar.position.copy(A).lerp(B, 0.5); HMEAS.bar.rotation.z = Math.atan2(B.y - A.y, B.x - A.x); for (const [e, p] of [[HMEAS.a, A], [HMEAS.b, B]]) { e.visible = !m.nobar; e.scale.set(w, w * 6, w); e.position.copy(p); }
  HMEAS.draw(`${m.pre || ''}${m.dec ? (m.value * k).toFixed(m.dec) : Math.round(m.value * k).toLocaleString('en-US')} ${m.unit ?? 'm'}`); const sz = (m.label || 0.09) * (m.grow ? 1 + 0.12 * Math.sin(Math.PI * clamp((lt - m.grow[1]) / 0.25)) : 1); HMEAS.spr.scale.set(sz * 4, sz, 1); HMEAS.spr.center.set(0.5, 0.5); HMEAS.spr.position.copy(m.screen ? V([m.screen[0], m.screen[1], 0.5]).unproject(camera).sub(camera.position).normalize().multiplyScalar(8).add(camera.position) : m.at ? V(m.at).add(off) : A.clone().lerp(B, 0.5)); HMEAS.spr.visible = k > 0.02;
}
// ------------------------------------------------------------------ OFFICE high up in the tower (city visible below)
const OFFICE = { group: null, lamp: null, cup: null, liquid: null, drops: [], y: 430 };
async function buildOffice() {
  const g = new THREE.Group(); g.position.set(0, OFFICE.y, 0); const room = new THREE.Group(); g.add(room);
  const floor = mesh(new THREE.PlaneGeometry(14, 12), await pbr('laminate_floor_02', [4, 4]), 0, 0, 0, false); floor.rotation.x = -Math.PI / 2; room.add(floor);
  const wallM = new THREE.MeshStandardMaterial({ color: 0xeeeae2, roughness: 0.9 });
  const ceil = mesh(new THREE.PlaneGeometry(14, 12), wallM, 0, 3.3, 0, false); ceil.rotation.x = Math.PI / 2; room.add(ceil);
  room.add(mesh(new THREE.BoxGeometry(14, 3.3, 0.2), wallM, 0, 1.65, 6));
  for (const s of [-1, 1]) room.add(mesh(new THREE.BoxGeometry(0.2, 3.3, 12), wallM, s * 7, 1.65, 0));
  // window wall (z = -6): thin black mullions, glass, the city 430 m below
  const mull = new THREE.MeshStandardMaterial({ color: 0x1b1d20, metalness: 0.6, roughness: 0.4 });
  for (let x = -7; x <= 7.01; x += 1.75) room.add(mesh(new THREE.BoxGeometry(0.09, 3.3, 0.12), mull, x, 1.65, -6));
  for (const y of [0.05, 3.25]) room.add(mesh(new THREE.BoxGeometry(14, 0.12, 0.14), mull, 0, y, -6));
  room.add(mesh(new THREE.PlaneGeometry(14, 3.3), new THREE.MeshPhysicalMaterial({ color: 0xd8ece8, metalness: 0, roughness: 0.05, transparent: true, opacity: 0.12, envMapIntensity: 0.6 }), 0, 1.65, -5.95, false));
  // furniture
  const desk = M('metal_office_desk'); desk.position.set(0.4, 0, -2.4); room.add(desk);
  const lampD = M('desk_lamp_arm_01'); lampD.position.set(-0.25, 0.788, -2.55); lampD.rotation.y = 0.6; room.add(lampD);
  const pads = M('office_notepads'); pads.position.set(-0.75, 0.788, -2.62); room.add(pads);
  const plant = M('potted_plant_01'); plant.position.set(-2.6, 0, -4.6); plant.scale.setScalar(1.6); room.add(plant);
  const chair = M('modern_arm_chair_01'); chair.position.set(2.8, 0, -4.2); chair.rotation.y = -0.7; room.add(chair);
  // hanging lamp (pendulum from the ceiling)
  const lamp = new THREE.Group(); lamp.position.set(0.4, 3.3, -2.4); const lm = M('hanging_industrial_lamp'); lm.position.y = -1.0; lamp.add(lm);
  lamp.add(mesh(new THREE.CylinderGeometry(0.008, 0.008, 1.0, 6), new THREE.MeshStandardMaterial({ color: 0x111111 }), 0, -0.5, 0));
  const bulb = new THREE.PointLight(0xffd7a0, 3, 6, 1.6); bulb.position.y = -1.25; lamp.add(bulb); room.add(lamp); OFFICE.lamp = lamp;
  // coffee cup on the desk
  const cup = new THREE.Group(); cup.position.set(-0.45, 0.789, -2.15);
  const cer = new THREE.MeshStandardMaterial({ color: 0xf4f1ea, roughness: 0.25 });
  const body = new THREE.LatheGeometry([V([0, 0, 0]), V([0.045, 0, 0]), V([0.052, 0.11, 0]), V([0.048, 0.11, 0]), V([0.041, 0.006, 0])].map((p) => new THREE.Vector2(p.x, p.y)), 40);
  cup.add(mesh(body, cer)); const hd = mesh(new THREE.TorusGeometry(0.03, 0.008, 10, 24, Math.PI * 1.2), cer, 0.055, 0.06, 0); hd.rotation.z = -Math.PI * 0.6; cup.add(hd);
  const liq = mesh(new THREE.CircleGeometry(0.046, 32), new THREE.MeshStandardMaterial({ color: 0x3b2112, roughness: 0.15 }), 0, 0.095, 0, false); liq.rotation.x = -Math.PI / 2; cup.add(liq); OFFICE.liquid = liq;
  for (let i = 0; i < 10; i++) { const d = mesh(new THREE.SphereGeometry(0.008 + rnd() * 0.006, 8, 6), liq.material, 0, 0, 0, false); d.visible = false; d.userData.v = [0.3 + rnd() * 0.5, 0.6 + rnd() * 0.8, (rnd() - 0.5) * 0.4]; cup.add(d); OFFICE.drops.push(d); }
  const puddle = mesh(new THREE.CircleGeometry(0.12, 24), liq.material, 0.15, 0.002, 0, false); puddle.rotation.x = -Math.PI / 2; puddle.scale.setScalar(0.001); cup.add(puddle); OFFICE.puddle = puddle;
  room.add(cup); OFFICE.cup = cup;
  // blueprint for the engineer's idea
  const bp = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 0.75), new THREE.MeshStandardMaterial({ map: blueprintTex(), roughness: 0.8 })); bp.rotation.x = -Math.PI / 2; bp.position.set(0.55, 0.791, -2.45); bp.receiveShadow = true; room.add(bp); OFFICE.bp = bp;
  OFFICE.room = room; return g;
}
function blueprintTex() {
  return canvasTex(1100, 750, (g, w, h) => {
    g.fillStyle = '#1d4f8f'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(255,255,255,.12)'; g.lineWidth = 1;
    for (let x = 0; x < w; x += 25) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); } for (let y = 0; y < h; y += 25) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
    g.strokeStyle = '#eaf3ff'; g.lineWidth = 4; const cx = 330;
    g.beginPath(); g.moveTo(cx - 60, 720); g.lineTo(cx - 52, 600); for (let i = 0; i < 8; i++) { const y = 600 - i * 58; g.lineTo(cx - 48, y); g.lineTo(cx - 62, y - 58); } g.lineTo(cx - 30, 70); g.lineTo(cx, 20);
    g.lineTo(cx + 30, 70); for (let i = 7; i >= 0; i--) { const y = 600 - i * 58; g.lineTo(cx + 62, y - 58); g.lineTo(cx + 48, y); } g.lineTo(cx + 52, 600); g.lineTo(cx + 60, 720); g.stroke();
    g.setLineDash([8, 6]); g.beginPath(); g.arc(cx, 150, 26, 0, 7); g.stroke(); g.setLineDash([]);
    g.fillStyle = '#ffd23a'; g.beginPath(); g.arc(cx, 150, 22, 0, 7); g.fill();
    g.strokeStyle = '#ffd23a'; g.lineWidth = 3; g.beginPath(); g.moveTo(cx + 26, 150); g.lineTo(cx + 210, 120); g.stroke();
    g.fillStyle = '#ffffff'; g.font = '700 44px sans-serif'; g.fillText('TUNED MASS', cx + 220, 112); g.fillText('DAMPER', cx + 220, 160);
    g.font = '700 34px sans-serif'; g.fillStyle = '#ffd23a'; g.fillText('660 t  ·  Ø 5.5 m', cx + 220, 215); g.fillStyle = '#eaf3ff'; g.fillText('41 plates · 92 cables', cx + 220, 262);
    g.font = '700 30px sans-serif'; g.fillText('FLOORS 87–92', cx + 220, 310); g.strokeStyle = '#eaf3ff'; g.lineWidth = 3; g.strokeRect(20, 20, w - 40, h - 40);
  });
}

// ------------------------------------------------------------------ DAMPER atrium (floors 87–92)
const DAMP = { group: null, pend: null, pistons: [], plates: [], marks: null };
async function buildDamper() {
  const g = new THREE.Group(); const R = 2.75;
  const floor = mesh(new THREE.CylinderGeometry(12, 12, 0.3, 48), await pbr('metal_plate', [6, 6], { metalness: 0.5 }), 0, -7.15, 0, false); g.add(floor);
  const conc = await pbr('brushed_concrete', [6, 3]);
  const wall = mesh(new THREE.CylinderGeometry(12.5, 12.5, 26, 48, 1, true), conc, 0, 4, 0, false); wall.material.side = THREE.BackSide; g.add(wall);
  const ceil = mesh(new THREE.CircleGeometry(12.5, 48), conc, 0, 16.5, 0, false); ceil.rotation.x = Math.PI / 2; g.add(ceil);
  // ceiling beams
  const beamM = new THREE.MeshStandardMaterial({ color: 0x3c4046, metalness: 0.7, roughness: 0.45 });
  for (const r of [0, Math.PI / 2]) { const b = mesh(new THREE.BoxGeometry(25, 1.2, 0.8), beamM, 0, 15.9, 0); b.rotation.y = r; g.add(b); }
  // viewing balcony with glass railing (floor 89 deck) on one side
  const deck = mesh(new THREE.RingGeometry(8.2, 12.4, 64, 1, Math.PI * 0.15, Math.PI * 0.7), await pbr('laminate_floor_02', [3, 3]), 0, -1.0, 0, false); deck.rotation.x = -Math.PI / 2; g.add(deck);
  g.add(mesh(new THREE.CylinderGeometry(8.2, 8.2, 0.35, 64, 1, true, Math.PI * 0.65, Math.PI * 0.7), beamM, 0, -1.17, 0));
  const rail = mesh(new THREE.CylinderGeometry(8.25, 8.25, 1.1, 64, 1, true, Math.PI * 0.65, Math.PI * 0.7), new THREE.MeshPhysicalMaterial({ color: 0xcfe7ef, transparent: true, opacity: 0.18, roughness: 0.05, side: THREE.DoubleSide }), 0, -0.45, 0, false); g.add(rail);
  const handrail = mesh(new THREE.TorusGeometry(8.25, 0.04, 8, 64, Math.PI * 0.7), new THREE.MeshStandardMaterial({ color: 0xd9d9d9, metalness: 1, roughness: 0.2 }), 0, 0.12, 0); handrail.rotation.set(-Math.PI / 2, 0, Math.PI * 0.15); g.add(handrail);
  // the pendulum: 41 stacked steel plates painted gold, 92 cables to the ceiling
  const pend = new THREE.Group(); pend.position.set(0, 16, 0); g.add(pend); DAMP.pend = pend;
  const gold = new THREE.MeshStandardMaterial({ color: 0xe0ac3e, metalness: 1, roughness: 0.24, envMapIntensity: 1.3 });
  const goldDark = new THREE.MeshStandardMaterial({ color: 0x8a6420, metalness: 1, roughness: 0.4 });
  const ball = new THREE.Group(); ball.position.y = -16; pend.add(ball); DAMP.ball = ball;
  const th = (2 * R) / 41;
  for (let i = 0; i < 41; i++) { const y = -R + th * (i + 0.5); const r = Math.sqrt(Math.max(0.02, R * R - y * y)); const p = mesh(new THREE.CylinderGeometry(r, r, th * 0.93, 72), gold, 0, y, 0); ball.add(p); DAMP.plates.push(p);
    const seam = mesh(new THREE.CylinderGeometry(r * 0.985, r * 0.985, th * 0.07, 48), goldDark, 0, y + th * 0.5, 0, false); ball.add(seam); p.userData.seam = seam; p.userData.y0 = y; }
  const cableM = new THREE.MeshStandardMaterial({ color: 0x2b2b2b, metalness: 0.8, roughness: 0.35 });
  for (let i = 0; i < 92; i++) { const a = (i / 92) * Math.PI * 2, top = V([Math.cos(a) * 4.2, 0, Math.sin(a) * 4.2]), bot = V([Math.cos(a) * 1.9, -16 + 1.9, Math.sin(a) * 1.9]);
    const len = top.distanceTo(bot); const c = mesh(new THREE.CylinderGeometry(0.03, 0.03, len, 5), cableM, 0, 0, 0, false); c.position.copy(top).add(bot).multiplyScalar(0.5); c.lookAt(bot); c.rotateX(Math.PI / 2); pend.add(c); }
  const topRing = mesh(new THREE.TorusGeometry(4.2, 0.25, 10, 48), beamM, 0, 0, 0); topRing.rotation.x = Math.PI / 2; pend.add(topRing);
  // hydraulic dampers under the ball
  const pistM = new THREE.MeshStandardMaterial({ color: 0xc23b2a, metalness: 0.5, roughness: 0.35 }), rodM = new THREE.MeshStandardMaterial({ color: 0xdedede, metalness: 1, roughness: 0.15 });
  for (let i = 0; i < 8; i++) { const a = (i / 8) * Math.PI * 2 + Math.PI / 8; const anchor = V([Math.cos(a) * 6.2, -6.4, Math.sin(a) * 6.2]);
    const cyl = mesh(new THREE.CylinderGeometry(0.22, 0.22, 1, 16), pistM); const rod = mesh(new THREE.CylinderGeometry(0.09, 0.09, 1, 12), rodM); g.add(cyl, rod);
    g.add(mesh(new THREE.BoxGeometry(0.9, 0.5, 0.9), beamM, anchor.x, -6.75, anchor.z)); DAMP.pistons.push({ a, anchor, cyl, rod }); }
  // bumper ring
  const bump = mesh(new THREE.TorusGeometry(3.6, 0.28, 12, 64), new THREE.MeshStandardMaterial({ color: 0x1f1f1f, roughness: 0.8 }), 0, -2.2, 0); bump.rotation.x = Math.PI / 2; g.add(bump);
  for (let i = 0; i < 8; i++) { const a = (i / 8) * Math.PI * 2; g.add(mesh(new THREE.CylinderGeometry(0.12, 0.12, 4.8, 8), beamM, Math.cos(a) * 3.6, -4.6, Math.sin(a) * 3.6)); }
  // floor marks for "a full metre"
  const marks = new THREE.Group(); for (const r of [1, 2]) { const m = mesh(new THREE.RingGeometry(r - 0.04, r + 0.04, 96), new THREE.MeshBasicMaterial({ color: 0xffd23a }), 0, -6.98, 0, false); m.rotation.x = -Math.PI / 2; marks.add(m); }
  const ml = label('1 m', { w: 2.2, h: 1.0, fg: '#ffd23a', bg: null, stroke: '#000', font: 900 }); ml.rotation.y = Math.PI; ml.position.set(0.5, -3.45, -3.4); marks.add(ml);
  const yel = new THREE.MeshBasicMaterial({ color: 0xffd23a, toneMapped: false });
  const bar = mesh(new THREE.BoxGeometry(1.0, 0.07, 0.07), yel, 0.5, -4.15, -3.4, false); marks.add(bar);
  for (const x of [0, 1]) marks.add(mesh(new THREE.BoxGeometry(0.07, 0.5, 0.07), yel, x, -4.15, -3.4, false)); marks.visible = false; g.add(marks); DAMP.marks = marks;
  // lights
  for (const [x, z] of [[-6, 6], [6, 6], [0, -8]]) { const s = new THREE.SpotLight(0xffe0b0, 260, 40, 0.5, 0.6, 1.6); s.position.set(x, 10, z); s.target.position.set(0, -1, 0); s.castShadow = x === -6; if (s.castShadow) s.shadow.mapSize.set(1024, 1024); g.add(s, s.target); }
  for (let i = 0; i < 6; i++) { const a = (i / 6) * Math.PI * 2; const l = M('hanging_industrial_lamp'); l.position.set(Math.cos(a) * 9.5, 13.5, Math.sin(a) * 9.5); l.scale.setScalar(1.6); g.add(l); }
  for (const a of [0.8, 3.9]) { const p = new THREE.PointLight(0xffc98a, 60, 22, 1.6); p.position.set(Math.cos(a) * 8, 11, Math.sin(a) * 8); g.add(p); }
  g.add(new THREE.AmbientLight(0xfff0dd, 0.25));
  return g;
}
function updateDamper(angle, axisAngle = 0) {
  const p = DAMP.pend; p.rotation.set(0, 0, 0); p.rotateOnWorldAxis(V([Math.cos(axisAngle + Math.PI / 2), 0, Math.sin(axisAngle + Math.PI / 2)]).normalize(), angle);
  p.updateMatrixWorld(true);
  for (const s of DAMP.pistons) {
    const att = V([Math.cos(s.a) * 1.9, -2.2, Math.sin(s.a) * 1.9]); DAMP.ball.localToWorld(att); DAMP.group.worldToLocal(att);
    const dir = att.clone().sub(s.anchor), L = dir.length(); const mid = s.anchor.clone().addScaledVector(dir, 0.3);
    s.cyl.scale.set(1, L * 0.6, 1); s.cyl.position.copy(mid); s.cyl.quaternion.setFromUnitVectors(V([0, 1, 0]), dir.clone().normalize());
    s.rod.scale.set(1, L * 0.55, 1); s.rod.position.copy(s.anchor.clone().addScaledVector(dir, 0.72)); s.rod.quaternion.copy(s.cyl.quaternion);
  }
}

// ------------------------------------------------------------------ STUDIO: clean seamless backdrop for explainer cut-aways (any topic)
function buildStudio() {
  const g = new THREE.Group(); const geo = new THREE.PlaneGeometry(90, 70, 1, 70); const pos = geo.attributes.position;
  for (let i = 0; i < pos.count; i++) { const y = pos.getY(i); const d = y + 35; let z = -d, h = 0; if (d > 40) { const a = Math.min(Math.PI / 2, (d - 40) / 12); z = -40 - Math.sin(a) * 12; h = (1 - Math.cos(a)) * 12; if (d - 40 > 12 * Math.PI / 2) { h = 12 + (d - 40 - 12 * Math.PI / 2); z = -52; } } pos.setXYZ(i, pos.getX(i), h, z + 20); }
  geo.computeVertexNormals(); const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: 0xeef2f6, roughness: 0.92 })); m.receiveShadow = true; g.add(m); STUDIO.mat = m.material; return g;
}
const STUDIO = { mat: null };
// ------------------------------------------------------------------ in-world text labels
function label(text, o = {}) {
  const pxw = 1024, pxh = Math.round(1024 * (o.h || 1) / (o.w || 4));
  const t = canvasTex(pxw, pxh, (g, w, h) => {
    if (o.bg) { g.fillStyle = o.bg; g.fillRect(0, 0, w, h); }
    let fs = h * 0.72; g.font = `${o.font || 800} ${fs}px Cap, sans-serif`; while (g.measureText(text).width > w * 0.9) { fs *= 0.92; g.font = `${o.font || 800} ${fs}px Cap, sans-serif`; }
    g.textAlign = 'center'; g.textBaseline = 'middle'; if (o.stroke) { g.lineWidth = fs * 0.14; g.strokeStyle = o.stroke; g.strokeText(text, w / 2, h / 2); }
    g.fillStyle = o.fg || '#fff'; g.fillText(text, w / 2, h / 2);
  });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(o.w || 4, o.h || 1), new THREE.MeshBasicMaterial({ map: t, transparent: true, toneMapped: false, side: THREE.DoubleSide, depthWrite: !!o.bg }));
  return m;
}

// ------------------------------------------------------------------ 2D CHARACTERS (reel style)
// Big white round head, thick ink outline, dot eyes + strong eyebrows, tiny body with an outfit, stick legs and arms.
const INK = '#141414', LW = 14, PPM = 600;        // px per metre for the cards
const LOOKS = {
  eng:     { hair: '#1c1c1c', hairStyle: 'side', hat: 'hard', hatColor: '#f2c230', top: '#2c5f8a', topKind: 'shirt', accent: '#f2f2f2', glasses: 'round', badge: true, pencil: true, belt: true },
  boss:    { hair: '#6b6b6b', hairStyle: 'bald', hat: null, top: '#55585e', topKind: 'suit', accent: '#c0392b', mustache: true, brows: 'heavy' },
  worker:  { hair: '#5a3824', hairStyle: 'pony', hat: null, top: '#3e8d6b', topKind: 'shirt', accent: '#e9e3d6' },
  kid:     { hair: '#2b1d14', hairStyle: 'side', hat: 'cap', hatColor: '#d9443a', top: '#f0a531', topKind: 'tee', accent: '#2f3a5a', backpack: '#3a6fd1' },
  you:     { hair: '#3a2516', hairStyle: 'side', hat: null, top: '#e2643c', topKind: 'tee', accent: '#2f3446' },
};
function part(wm, hm, draw, px = PPM) {   // returns a mesh whose pivot is the top-centre of the card
  const w = Math.round(wm * px), h = Math.round(hm * px); const t = canvasTex(w, h, draw);
  const mat = new THREE.MeshBasicMaterial({ map: t, transparent: true, alphaTest: 0.08, toneMapped: false, side: THREE.DoubleSide }); charMats.push(mat);
  const geo = new THREE.PlaneGeometry(wm, hm); geo.translate(0, -hm / 2, 0); const m = new THREE.Mesh(geo, mat); m.castShadow = true;
  m.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: t, alphaTest: 0.5 }); return m;
}
const ell = (g, x, y, rx, ry, rot = 0) => { g.beginPath(); g.ellipse(x, y, rx, ry, rot, 0, Math.PI * 2); };
function drawFace(g, w, h, L, expr, mouth) {
  const cx = w / 2, cy = h * 0.55, R = w * 0.42;
  // hair behind
  if (L.hairStyle === 'pony') { g.fillStyle = L.hair; g.strokeStyle = INK; g.lineWidth = LW; ell(g, cx + R * 0.95, cy - R * 0.1, R * 0.28, R * 0.45, 0.5); g.fill(); g.stroke(); }
  g.fillStyle = '#ffffff'; g.strokeStyle = INK; g.lineWidth = LW; ell(g, cx, cy, R, R * 0.97); g.fill();
  g.save(); ell(g, cx, cy, R, R * 0.97); g.clip(); g.fillStyle = 'rgba(120,130,150,.14)'; ell(g, cx + R * 0.55, cy + R * 0.35, R * 0.75, R * 0.85); g.fill(); g.restore();
  ell(g, cx, cy, R, R * 0.97); g.stroke();
  // hair on top
  g.fillStyle = L.hair;
  if (L.hairStyle === 'side' || L.hairStyle === 'pony') { g.beginPath(); g.moveTo(cx - R * 0.98, cy - R * 0.05); g.bezierCurveTo(cx - R * 1.05, cy - R * 1.25, cx + R * 1.05, cy - R * 1.25, cx + R * 0.98, cy - R * 0.1); g.bezierCurveTo(cx + R * 0.6, cy - R * 0.55, cx + R * 0.1, cy - R * 0.62, cx - R * 0.35, cy - R * 0.45); g.bezierCurveTo(cx - R * 0.65, cy - R * 0.3, cx - R * 0.85, cy - R * 0.15, cx - R * 0.98, cy - R * 0.05); g.fill(); g.stroke(); }
  if (L.hairStyle === 'bald') { for (const s of [-1, 1]) { ell(g, cx + s * R * 0.9, cy - R * 0.05, R * 0.16, R * 0.3, s * 0.3); g.fill(); g.stroke(); } }
  // blush
  g.fillStyle = 'rgba(255,120,130,.45)'; for (const s of [-1, 1]) { ell(g, cx + s * R * 0.55, cy + R * 0.28, R * 0.16, R * 0.09); g.fill(); }
  // eyes + brows
  const ex = R * 0.32, ey = cy - R * 0.02; g.fillStyle = INK; g.strokeStyle = INK;
  for (const s of [-1, 1]) {
    const x = cx + s * ex;
    if (expr === 'happy') { g.lineWidth = LW * 0.9; g.beginPath(); g.arc(x, ey + R * 0.06, R * 0.11, Math.PI * 1.15, Math.PI * 1.85); g.stroke(); }
    else if (expr === 'closed' || expr === 'smug') { g.lineWidth = LW * 0.9; g.beginPath(); g.moveTo(x - R * 0.12, ey + R * 0.03); g.quadraticCurveTo(x, ey + R * (expr === 'smug' ? -0.02 : 0.1), x + R * 0.12, ey + R * 0.03); g.stroke(); }
    else if (expr === 'shock') { g.fillStyle = '#fff'; g.lineWidth = LW * 0.6; ell(g, x, ey, R * 0.15, R * 0.18); g.fill(); g.stroke(); g.fillStyle = INK; ell(g, x, ey + R * 0.02, R * 0.055, R * 0.065); g.fill(); }
    else if (expr === 'sick') { g.lineWidth = LW * 0.55; g.beginPath(); for (let k = 0; k < 26; k++) { const a = k * 0.55, r = R * 0.012 * k * 0.45; g.lineTo(x + Math.cos(a) * r, ey + Math.sin(a) * r); } g.stroke(); }
    else { ell(g, x, ey, R * 0.07, R * 0.1); g.fill(); g.fillStyle = '#fff'; ell(g, x + R * 0.025, ey - R * 0.035, R * 0.025, R * 0.025); g.fill(); g.fillStyle = INK; }
    // brows
    g.lineWidth = L.brows === 'heavy' ? LW * 1.3 : LW * 0.85; g.beginPath();
    const by = ey - R * 0.27; const tilt = { angry: 0.1, worried: -0.1, shock: -0.02, smug: 0.04, sick: -0.08 }[expr] || 0;
    g.moveTo(x - s * R * 0.13, by + R * (expr === 'shock' ? -0.08 : 0) - s * 0 + (s > 0 ? -tilt : tilt) * R * -1); g.lineTo(x + s * R * 0.13, by + R * (expr === 'shock' ? -0.08 : 0) + (s > 0 ? tilt : -tilt) * R * -1); g.stroke();
  }
  if (L.glasses === 'round') { g.lineWidth = LW * 0.55; g.strokeStyle = INK; for (const s of [-1, 1]) { ell(g, cx + s * ex, ey, R * 0.19, R * 0.19); g.stroke(); } g.beginPath(); g.moveTo(cx - ex + R * 0.19, ey); g.lineTo(cx + ex - R * 0.19, ey); g.stroke(); }
  if (L.glasses === 'sun') { g.fillStyle = '#111'; for (const s of [-1, 1]) { ell(g, cx + s * ex, ey, R * 0.2, R * 0.14); g.fill(); } }
  // mouth
  const my = cy + R * 0.42; g.lineWidth = LW * 0.85; g.strokeStyle = INK; g.fillStyle = '#7d2b2b';
  if (L.mustache) { g.fillStyle = '#5f5f5f'; g.beginPath(); g.moveTo(cx, my - R * 0.13); g.bezierCurveTo(cx - R * 0.35, my - R * 0.26, cx - R * 0.42, my + R * 0.02, cx - R * 0.08, my - R * 0.03); g.lineTo(cx, my - R * 0.08); g.lineTo(cx + R * 0.08, my - R * 0.03); g.bezierCurveTo(cx + R * 0.42, my + R * 0.02, cx + R * 0.35, my - R * 0.26, cx, my - R * 0.13); g.fill(); g.stroke(); g.fillStyle = '#7d2b2b'; }
  const m = mouth || 'smile', ym = L.mustache ? my + R * 0.06 : my;
  if (m === 'smile') { g.beginPath(); g.arc(cx, ym - R * 0.1, R * 0.16, Math.PI * 0.2, Math.PI * 0.8); g.stroke(); }
  else if (m === 'grin') { g.beginPath(); g.moveTo(cx - R * 0.2, ym - R * 0.04); g.quadraticCurveTo(cx, ym + R * 0.25, cx + R * 0.2, ym - R * 0.04); g.closePath(); g.fill(); g.stroke(); }
  else if (m === 'o') { ell(g, cx, ym, R * 0.07, R * 0.1); g.fill(); g.stroke(); }
  else if (m === 'open') { ell(g, cx, ym + R * 0.02, R * 0.12, R * 0.1); g.fill(); g.stroke(); g.fillStyle = '#e0707a'; ell(g, cx, ym + R * 0.07, R * 0.07, R * 0.035); g.fill(); }
  else if (m === 'small') { ell(g, cx, ym, R * 0.08, R * 0.05); g.fill(); g.stroke(); }
  else if (m === 'wide') { ell(g, cx, ym + R * 0.04, R * 0.15, R * 0.15); g.fill(); g.stroke(); g.fillStyle = '#e0707a'; ell(g, cx, ym + R * 0.11, R * 0.09, R * 0.05); g.fill(); g.fillStyle = '#fff'; g.fillRect(cx - R * 0.09, ym - R * 0.1, R * 0.18, R * 0.05); }
  else if (m === 'frown') { g.beginPath(); g.arc(cx, ym + R * 0.12, R * 0.13, Math.PI * 1.2, Math.PI * 1.8); g.stroke(); }
  else if (m === 'wavy') { g.beginPath(); g.moveTo(cx - R * 0.18, ym); for (let k = 1; k <= 6; k++) g.lineTo(cx - R * 0.18 + k * R * 0.06, ym + (k % 2 ? -1 : 1) * R * 0.04); g.stroke(); }
  else if (m === 'smirk') { g.beginPath(); g.moveTo(cx - R * 0.12, ym); g.quadraticCurveTo(cx + R * 0.05, ym + R * 0.08, cx + R * 0.18, ym - R * 0.08); g.stroke(); }
  else { g.beginPath(); g.moveTo(cx - R * 0.1, ym); g.lineTo(cx + R * 0.1, ym); g.stroke(); }
  if (expr === 'sick') { g.fillStyle = 'rgba(120,200,90,.35)'; ell(g, cx, cy + R * 0.25, R * 0.75, R * 0.45); g.fill(); }
  if (expr === 'sweat' || expr === 'worried') { g.fillStyle = '#8fd3ff'; g.lineWidth = LW * 0.4; g.beginPath(); g.moveTo(cx + R * 0.78, cy - R * 0.45); g.quadraticCurveTo(cx + R * 0.95, cy - R * 0.15, cx + R * 0.78, cy - R * 0.12); g.quadraticCurveTo(cx + R * 0.62, cy - R * 0.15, cx + R * 0.78, cy - R * 0.45); g.fill(); g.stroke(); }
  // hats
  if (L.hat === 'hard') { g.fillStyle = L.hatColor; g.lineWidth = LW; g.beginPath(); g.moveTo(cx - R * 1.12, cy - R * 0.38); g.lineTo(cx + R * 1.12, cy - R * 0.38); g.lineTo(cx + R * 0.86, cy - R * 0.52); g.bezierCurveTo(cx + R * 0.86, cy - R * 1.32, cx - R * 0.86, cy - R * 1.32, cx - R * 0.86, cy - R * 0.52); g.closePath(); g.fill(); g.stroke();
    g.lineWidth = LW * 0.6; g.beginPath(); g.moveTo(cx, cy - R * 1.08); g.lineTo(cx, cy - R * 0.55); g.stroke(); g.fillStyle = 'rgba(255,255,255,.45)'; ell(g, cx - R * 0.42, cy - R * 0.85, R * 0.12, R * 0.22, 0.5); g.fill(); }
  if (L.hat === 'cap') { g.fillStyle = L.hatColor; g.lineWidth = LW; g.beginPath(); g.moveTo(cx - R * 0.9, cy - R * 0.45); g.bezierCurveTo(cx - R * 0.9, cy - R * 1.25, cx + R * 0.9, cy - R * 1.25, cx + R * 0.9, cy - R * 0.45); g.closePath(); g.fill(); g.stroke(); g.beginPath(); g.moveTo(cx + R * 0.5, cy - R * 0.5); g.lineTo(cx + R * 1.35, cy - R * 0.42); g.lineTo(cx + R * 0.85, cy - R * 0.62); g.closePath(); g.fill(); g.stroke(); }
  if (L.pencil) { g.save(); g.translate(cx - R * 0.95, cy - R * 0.25); g.rotate(-0.9); g.fillStyle = '#f0b429'; g.lineWidth = LW * 0.45; g.fillRect(-R * 0.04, -R * 0.35, R * 0.08, R * 0.5); g.strokeRect(-R * 0.04, -R * 0.35, R * 0.08, R * 0.5); g.restore(); }
}
function drawBody(g, w, h, L) {
  // torso: rounded, slightly pear-shaped, flat colour + soft side shading (reel style)
  const x0 = w * 0.1, x1 = w * 0.9, y0 = h * 0.03, y1 = h * 0.97, r = w * 0.26;
  const shape = () => { g.beginPath(); g.moveTo(x0 + r * 0.9, y0); g.lineTo(x1 - r * 0.9, y0); g.quadraticCurveTo(x1, y0, x1 + w * 0.01, y0 + r); g.lineTo(x1 + w * 0.03, y1 - r * 0.5); g.quadraticCurveTo(x1 + w * 0.03, y1, x1 - r * 0.5, y1); g.lineTo(x0 + r * 0.5, y1); g.quadraticCurveTo(x0 - w * 0.03, y1, x0 - w * 0.03, y1 - r * 0.5); g.lineTo(x0 - w * 0.01, y0 + r); g.quadraticCurveTo(x0, y0, x0 + r * 0.9, y0); g.closePath(); };
  g.fillStyle = L.top; shape(); g.fill();
  g.save(); shape(); g.clip();
  if (L.topKind === 'suit') { g.fillStyle = '#f4f4f4'; g.beginPath(); g.moveTo(w * 0.34, y0); g.lineTo(w * 0.5, h * 0.46); g.lineTo(w * 0.66, y0); g.fill(); g.fillStyle = L.accent; g.beginPath(); g.moveTo(w * 0.46, y0); g.lineTo(w * 0.54, y0); g.lineTo(w * 0.56, h * 0.38); g.lineTo(w * 0.5, h * 0.47); g.lineTo(w * 0.44, h * 0.38); g.closePath(); g.fill(); g.strokeStyle = INK; g.lineWidth = LW * 0.45; g.stroke();
    g.lineWidth = LW * 0.55; g.beginPath(); g.moveTo(w * 0.3, y0); g.lineTo(w * 0.5, h * 0.62); g.lineTo(w * 0.7, y0); g.stroke(); g.fillStyle = INK; for (const y of [0.7, 0.84]) { ell(g, w * 0.53, h * y, 6, 6); g.fill(); } }
  if (L.topKind === 'shirt') { g.fillStyle = L.accent; for (const s of [-1, 1]) { g.beginPath(); g.moveTo(w * 0.5, h * 0.17); g.lineTo(w * (0.5 + s * 0.16), y0); g.lineTo(w * (0.5 + s * 0.2), h * 0.12); g.closePath(); g.fill(); g.strokeStyle = INK; g.lineWidth = LW * 0.4; g.stroke(); }
    g.strokeStyle = 'rgba(0,0,0,.35)'; g.lineWidth = LW * 0.3; g.beginPath(); g.moveTo(w * 0.5, h * 0.18); g.lineTo(w * 0.5, y1); g.stroke(); g.fillStyle = INK; for (const y of [0.34, 0.52, 0.7]) { ell(g, w * 0.5, h * y, 5, 5); g.fill(); }
    g.strokeStyle = 'rgba(0,0,0,.45)'; g.lineWidth = LW * 0.35; g.strokeRect(w * 0.22, h * 0.3, w * 0.17, h * 0.13); }
  if (L.topKind === 'tee') { g.fillStyle = L.accent; g.fillRect(0, h * 0.76, w, h * 0.3); g.strokeStyle = INK; g.lineWidth = LW * 0.5; g.beginPath(); g.moveTo(0, h * 0.76); g.lineTo(w, h * 0.76); g.stroke();
    g.strokeStyle = 'rgba(0,0,0,.35)'; g.lineWidth = LW * 0.4; g.beginPath(); g.arc(w * 0.5, y0 - h * 0.02, w * 0.14, 0.2, Math.PI - 0.2); g.stroke(); }
  if (L.vest) { g.fillStyle = L.vest; g.fillRect(0, 0, w * 0.4, h); g.fillRect(w * 0.6, 0, w * 0.4, h); g.fillStyle = '#e9eef2'; g.fillRect(0, h * 0.55, w * 0.4, h * 0.07); g.fillRect(w * 0.6, h * 0.55, w * 0.4, h * 0.07); g.fillRect(w * 0.08, 0, w * 0.07, h * 0.55); g.fillRect(w * 0.85, 0, w * 0.07, h * 0.55); }
  if (L.badge) { g.fillStyle = '#ffffff'; g.strokeStyle = INK; g.lineWidth = LW * 0.4; g.fillRect(w * 0.6, h * 0.3, w * 0.15, h * 0.17); g.strokeRect(w * 0.6, h * 0.3, w * 0.15, h * 0.17); g.fillStyle = '#2c5f8a'; g.fillRect(w * 0.62, h * 0.32, w * 0.11, h * 0.04); g.fillStyle = '#999'; g.fillRect(w * 0.62, h * 0.39, w * 0.11, h * 0.02); }
  if (L.belt) { g.fillStyle = '#3a2a1c'; g.fillRect(0, h * 0.84, w, h * 0.07); g.fillStyle = '#c9a24a'; g.fillRect(w * 0.44, h * 0.835, w * 0.12, h * 0.08); }
  // shading: darker right side, light rim on the left
  const gr = g.createLinearGradient(0, 0, w, 0); gr.addColorStop(0, 'rgba(255,255,255,.10)'); gr.addColorStop(0.45, 'rgba(0,0,0,0)'); gr.addColorStop(0.8, 'rgba(0,0,0,.12)'); gr.addColorStop(1, 'rgba(0,0,0,.26)');
  g.fillStyle = gr; g.fillRect(0, 0, w, h); g.restore();
  g.strokeStyle = INK; g.lineWidth = LW; shape(); g.stroke();
}
// arm = upper arm (pivot at shoulder) + forearm (pivot at elbow) + round mitten hand; colours: sleeve on the upper arm root
function arm(L, side) {
  const UP = 0.2, LO = 0.2, T = 0.03;
  const upper = part(0.14, UP + 0.03, (g, w, h) => { g.strokeStyle = INK; g.lineWidth = T * PPM; g.beginPath(); g.moveTo(w / 2, 6); g.lineTo(w / 2, h - 4); g.stroke();
    g.fillStyle = L.top; g.lineWidth = LW * 0.7; ell(g, w / 2, 0.035 * PPM, 0.05 * PPM, 0.05 * PPM); g.fill(); g.stroke(); });
  const lower = part(0.14, LO + 0.08, (g, w, h) => { g.strokeStyle = INK; g.lineWidth = T * PPM; g.beginPath(); g.moveTo(w / 2, 2); g.lineTo(w / 2, h - 0.06 * PPM); g.stroke();
    g.fillStyle = '#ffffff'; g.lineWidth = LW * 0.6; ell(g, w / 2, h - 0.045 * PPM, 0.042 * PPM, 0.046 * PPM); g.fill(); g.stroke(); });
  lower.position.set(0, -UP, 0.001); upper.add(lower); upper.userData.lower = lower; return upper;
}
function leg(len) { return part(0.18, len + 0.07, (g, w, h) => { g.strokeStyle = INK; g.lineWidth = 0.032 * PPM; g.beginPath(); g.moveTo(w / 2, 4); g.lineTo(w / 2, h - 0.045 * PPM); g.stroke(); g.fillStyle = '#1b1b1b'; g.lineWidth = LW * 0.4; ell(g, w / 2 + 0.035 * PPM, h - 0.032 * PPM, 0.06 * PPM, 0.03 * PPM); g.fill(); g.stroke(); }); }
const faceCache = new Map();
function faceTex(id, L, expr, mouth) {
  const k = `${id}|${expr}|${mouth}`; if (faceCache.has(k)) return faceCache.get(k);
  const t = canvasTex(Math.round(0.66 * PPM), Math.round(0.72 * PPM), (g, w, h) => drawFace(g, w, h, L, expr, mouth)); faceCache.set(k, t); return t;
}
const LEG = 0.5, BODY = 0.5;
function buildChar(c) {
  const L = { ...LOOKS[c.look || 'eng'], ...(c.style || {}) }; const S = new THREE.Group(); S.userData = { c, L };
  const rig = new THREE.Group(); S.add(rig);
  const lL = leg(LEG), lR = leg(LEG); lL.position.set(-0.07, LEG + 0.03, -0.004); lR.position.set(0.07, LEG + 0.03, -0.004); rig.add(lL, lR);
  if (L.backpack) { const bp = part(0.56, 0.44, (g, w, h) => { g.fillStyle = L.backpack; g.strokeStyle = INK; g.lineWidth = LW; g.beginPath(); g.roundRect(10, 10, w - 20, h - 20, 50); g.fill(); g.stroke(); }); bp.position.set(0, LEG + BODY - 0.02, -0.006); rig.add(bp); }
  const bodyTop = LEG + BODY;
  const body = part(0.5, BODY + 0.04, (g, w, h) => drawBody(g, w, h, L)); body.position.set(0, bodyTop + 0.02, 0); rig.add(body);
  const aL = arm(L, -1), aR = arm(L, 1); aL.position.set(-0.205, bodyTop - 0.06, 0.003); aR.position.set(0.205, bodyTop - 0.06, 0.003); rig.add(aL, aR);
  const headMat = new THREE.MeshBasicMaterial({ map: faceTex(c.id, L, c.expr || 'normal', c.mouth), transparent: true, alphaTest: 0.08, toneMapped: false, side: THREE.DoubleSide }); charMats.push(headMat);
  const head = new THREE.Mesh(new THREE.PlaneGeometry(0.66, 0.72), headMat); head.position.set(0, bodyTop + 0.2, 0.008); head.castShadow = true;   // head overlaps the top of the torso: no floating head
  head.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: headMat.map, alphaTest: 0.5 }); rig.add(head);
  const handR = aR.userData.lower, hy = -0.2 - 0.02;
  if (c.hold === 'cup') { const cp = part(0.13, 0.14, (g, w, h) => { g.fillStyle = '#f6f2ea'; g.strokeStyle = INK; g.lineWidth = LW * 0.6; g.beginPath(); g.roundRect(8, 8, w - 28, h - 16, 8); g.fill(); g.stroke(); g.beginPath(); g.arc(w - 20, h / 2, 13, -1.2, 1.2); g.stroke(); g.fillStyle = '#5a3420'; g.fillRect(12, 12, w - 36, 10); }); cp.position.set(0.02, hy + 0.06, 0.006); handR.add(cp); }
  if (c.hold === 'phone') { const ph = part(0.085, 0.15, (g, w, h) => { g.fillStyle = '#222'; g.beginPath(); g.roundRect(4, 4, w - 8, h - 8, 8); g.fill(); g.fillStyle = '#7fc8ff'; g.fillRect(11, 12, w - 22, h - 26); }); ph.position.set(0, hy + 0.08, 0.006); handR.add(ph); }
  if (c.hold === 'clipboard') { const cb = part(0.24, 0.3, (g, w, h) => { g.fillStyle = '#b58a52'; g.strokeStyle = INK; g.lineWidth = LW * 0.6; g.fillRect(6, 10, w - 12, h - 16); g.strokeRect(6, 10, w - 12, h - 16); g.fillStyle = '#fff'; g.fillRect(20, 30, w - 40, h - 60); g.fillStyle = '#888'; for (let y = 50; y < h - 40; y += 22) g.fillRect(30, y, w - 60, 5); }); cb.position.set(0.04, hy + 0.12, 0.006); handR.add(cb); }
  S.userData.parts = { rig, lL, lR, aL, aR, head, headMat, body };
  S.scale.setScalar(c.scale || 1); return S;
}
// [shoulder, elbow] per side in radians: shoulder + = arm swings outwards/up, elbow + = forearm continues outwards, - = bends in
const POSES = {
  idle: [[0.14, 0.06], [0.14, 0.06]], point: [[0.14, 0.06], [1.75, 0.15]], wave: [[0.14, 0.06], [2.3, -0.6]], cheer: [[2.5, 0.25], [2.5, 0.25]],
  push: [[1.95, 0.15], [0.75, -2.0]], shrug: [[0.85, -1.9], [0.85, -1.9]], hold: [[0.14, 0.06], [0.35, -1.45]], present: [[1.05, 0.35], [1.05, 0.35]], scared: [[2.1, -1.5], [2.1, -1.5]],
  hips: [[0.75, -2.0], [0.75, -2.0]], phone: [[0.14, 0.06], [0.45, -2.1]], think: [[0.3, -1.2], [0.4, -2.55]], talk: [[0.14, 0.06], [0.6, -1.0]],
};
const TALK = SPEC.talk || [];
function mouthLevel(id, t) {
  for (const s of TALK) if (s.id === id && t >= s.start && t < s.start + s.env.length / s.fps) { const f = (t - s.start) * s.fps, i = Math.floor(f), k = f - i; return lerp(s.env[i] || 0, s.env[i + 1] || 0, k); }
  return -1;
}
function animateChar(S, lt, t, dur) {
  const { c, parts: P } = S.userData; const id = c.id || 'x', ph = (id.length * 1.7) % 6;
  let walking = false; S.userData.local = c.pos;
  if (c.walk_to) { const k = EASE.inout(clamp((lt - (c.walk_at || 0)) / (c.walk_dur || dur))); S.userData.local = [lerp(c.pos[0], c.walk_to[0], k), c.pos[1] || 0, lerp(c.pos[2], c.walk_to[2] ?? c.pos[2], k)]; walking = k > 0 && k < 1; }
  const after = lt >= (c.at || 0);
  const lvl = mouthLevel(id, t), talking = lvl >= 0;
  let pose = (c.to_pose && after) ? c.to_pose : (c.pose || 'idle');
  const expr = (c.to_expr && after) ? c.to_expr : (c.expr || 'normal');
  let mouth = (c.to_mouth && after) ? c.to_mouth : (c.mouth || 'smile');
  if (talking) mouth = lvl < 0.12 ? 'line' : lvl < 0.38 ? 'small' : lvl < 0.68 ? 'open' : 'wide';
  const blink = (expr === 'normal' || expr === 'happy' && false) && ((t * 0.9 + ph) % 3.1) < 0.12 ? 'closed' : expr;
  const want = faceTex(id, S.userData.L, blink, mouth); if (P.headMat.map !== want) { P.headMat.map = want; P.head.customDepthMaterial.map = want; P.headMat.needsUpdate = true; }
  // arms ease between poses
  const p0 = POSES[c.pose || 'idle'] || POSES.idle, p1 = POSES[pose] || POSES.idle; const kk = c.to_pose ? EASE.out(clamp((lt - (c.at || 0)) / 0.3)) : 1;
  const wob = Math.sin(t * 2.2 + ph) * 0.04, gest = talking ? Math.sin(t * 5.3 + ph) * 0.18 * (0.4 + lvl) : 0;
  const wav = pose === 'wave' ? Math.sin(t * 10) * 0.45 : 0, chr = pose === 'cheer' ? Math.sin(t * 10) * 0.2 : 0;
  const sideAng = (si) => { const a = lerp(p0[si][0], p1[si][0], kk), b = lerp(p0[si][1], p1[si][1], kk); return [a, b]; };
  const [lS, lE] = sideAng(0), [rS, rE] = sideAng(1);
  P.aL.rotation.z = -(lS + wob + chr); P.aL.userData.lower.rotation.z = -(lE);
  P.aR.rotation.z = rS + wob - chr + gest; P.aR.userData.lower.rotation.z = rE + wav + gest * 0.8;
  // legs + body bob
  const sw = walking ? Math.sin(t * 9) * 0.42 : 0; P.lL.rotation.z = sw; P.lR.rotation.z = -sw;
  P.rig.position.y = walking ? Math.abs(Math.sin(t * 9)) * 0.03 : Math.sin(t * 2.4 + ph) * 0.006;
  if (pose === 'cheer') P.rig.position.y += Math.abs(Math.sin(t * 7)) * 0.07;
  P.head.rotation.z = Math.sin(t * 1.7 + ph) * 0.03 + (c.tilt || 0) + (pose === 'scared' ? Math.sin(t * 30) * 0.025 : 0) + (talking ? Math.sin(t * 6.1) * 0.035 * lvl : 0);
  P.head.position.y = LEG + BODY + 0.2 + (talking ? lvl * 0.012 : 0);
  P.rig.position.x = c.shiver ? Math.sin(t * 40) * 0.01 : 0;
  P.rig.rotation.z = c.sway ? Math.sin(t * c.sway[1]) * c.sway[0] : 0;
}

// ------------------------------------------------------------------ FX: rain + wind streaks + dust
const rain = (() => { const n = 5000, pos = new Float32Array(n * 6), g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const m = new THREE.LineSegments(g, new THREE.LineBasicMaterial({ color: 0xbfd0e0, transparent: true, opacity: 0.38, depthWrite: false })); m.frustumCulled = false; m.visible = false; scene.add(m);
  const seeds = Array.from({ length: n }, () => [rnd(), rnd(), rnd(), 0.6 + rnd() * 0.6]); return { m, pos, seeds, n }; })();
function updateRain(t, center, on, wind = 0.5, size = 30) {
  rain.m.visible = !!on; if (!on) return;
  for (let i = 0; i < rain.n; i++) { const [a, b, c, s] = rain.seeds[i]; const y = ((b - t * 1.6 * s) % 1 + 1) % 1;
    const x = center.x + (a - 0.5) * size + wind * (1 - y) * 6, z = center.z + (c - 0.5) * size, yy = center.y + (y - 0.4) * size * 0.8, L = 0.55 * s;
    rain.pos.set([x, yy, z, x - wind * L * 0.6, yy + L, z], i * 6); }
  rain.m.geometry.attributes.position.needsUpdate = true;
}

// ------------------------------------------------------------------ build everything, then ready
const groups = {}; let PISA = null;
async function init() {
  await Promise.all(['kloofendal_48d_partly_cloudy_puresky', 'entrance_hall', ...(SPEC.shots.some((s) => s.env === 'night') ? ['qwantani_moonrise_puresky'] : [])].map(async (n) => { ENV[n] = await hdr(n); }));
  const names = ['metal_office_desk', 'desk_lamp_arm_01', 'office_notepads', 'potted_plant_01', 'hanging_industrial_lamp', 'street_lamp_01', 'modular_street_seating', 'modern_arm_chair_01'];
  await Promise.all(names.map(async (n) => { MODEL[n] = await model(n); }));
  await document.fonts.load('800 40px Cap'); await document.fonts.load('900 40px Cap');
  groups.city = await buildCity(); groups.tower = buildTower(); groups.office = await buildOffice(); OFFICE.group = groups.office;
  groups.studio = buildStudio(); groups.studio.position.set(8000, 0, 0);
  groups.damper = await buildDamper(); groups.damper.position.set(0, 0, 0); DAMP.group = groups.damper; groups.damper.position.set(4000, 375, 0);
  if (SPEC.shots.some((s) => /^pisa/.test(s.set))) { PISA = await makePisa({ THREE, mesh, pbr, label, canvasTex, V, clamp, lerp, EASE, rnd, M }); groups.pisa = PISA.groups.pisa; groups.pisa_cut = PISA.groups.pisa_cut; groups.pisa.position.set(12000, 0, 0); groups.pisa_cut.position.set(14000, 0, 0); }
  for (const g of Object.values(groups)) scene.add(g);
  renderer.compile(scene, camera);
}
await init();

// ------------------------------------------------------------------ shots
const envOf = (s) => s.env || ({ damper: 'interior', office: 'office', studio: 'studio', pisa_cut: 'diorama' }[s.set] || 'day');
const SETVIS = { city: ['city', 'tower'], office: ['city', 'office'], damper: ['damper'], xray: ['city', 'tower'], studio: ['studio'], pisa: ['pisa'], pisa_cut: ['pisa_cut'] };
let cur = -1, actors = [];
const toWorld = (set, p) => { const v = V(p); if (groups[set] && !['city', 'xray'].includes(set)) v.add(groups[set].position); return v; };
function enterShot(i) {
  cur = i; const s = SPEC.shots[i];
  for (const [k, g] of Object.entries(groups)) g.visible = (SETVIS[s.set] || ['city', 'tower']).includes(k);
  applyEnv(envOf(s));
  for (const a of actors) a.parent.remove(a); actors = [];
  for (const c of s.chars || []) { const o = buildChar(c); o.position.copy(toWorld(s.set, c.pos || [0, 0, 0])); c.pos = c.pos || [0, 0, 0]; scene.add(o); actors.push(o); }
  for (const c of s.chars || []) if (c.walk_to) c.walk_to = c.walk_to.length === 3 ? c.walk_to : [c.walk_to[0], 0, c.walk_to[1]];
  for (const m of charMats) m.color.set((ENVS[envOf(s)] || ENVS.day).char);
  const clean = !!(s.fx && s.fx.clean); for (const inst of CITY.inst) inst.material = clean ? CITY.clean : CITY.mats[CITY.inst.indexOf(inst)]; CITY.ground.material = clean ? CITY.cleanG : CITY.gmat; for (const r of CITY.roads) r.material = clean ? CITY.cleanR : CITY.rmat;
  if (PISA) PISA.enter(s, clean);
  for (const m of TOWER.mats) m.emissiveIntensity = clean ? 0.35 : 0;
  SETS.ruler.visible = !!(s.fx && s.fx.ruler); SETS.beams.visible = !!(s.fx && s.fx.beams); TOWER.ball.visible = !!(s.fx && s.fx.xray); DAMP.marks.visible = !!(s.fx && s.fx.marks);
  for (const m of TOWER.xray) { m.transparent = !!(s.fx && s.fx.xray); m.opacity = 1; m.depthWrite = true; m.needsUpdate = true; }
  for (const p of DAMP.plates) { p.visible = true; p.userData.seam.visible = true; p.position.y = p.userData.y0; }
}
function camPose(s, lt, dur, set) {
  const c = s.cam || {}; const e = EASE[c.ease || 'inout'](clamp(lt / dur));
  let pos, look;
  if (c.orbit) { const o = c.orbit; const a = lerp(o.a0, o.a1, e), r = lerp(o.r, o.r_to ?? o.r, e), h = lerp(o.h, o.h_to ?? o.h, e); pos = V([o.c[0] + Math.cos(a) * r, h, o.c[2] + Math.sin(a) * r]); look = V(c.look || o.c); if (c.look_to) look.lerp(V(c.look_to), e); }
  else if (c.keys) {          // [{t:0..1, pos, look, fov}] — each segment eases in/out (e.g. ground -> top -> pull back)
    const u = clamp(lt / dur), K = c.keys; let j = 0; while (j < K.length - 2 && u > K[j + 1].t) j++;
    const a = K[j], b = K[j + 1], k = EASE.inout(clamp((u - a.t) / Math.max(1e-6, b.t - a.t)));
    pos = V(a.pos).lerp(V(b.pos), k); look = V(a.look).lerp(V(b.look), k); c._fov = lerp(a.fov || c.fov || 35, b.fov || c.fov || 35, k);
  }
  else { pos = V(c.from).lerp(V(c.to || c.from), e); look = V(c.look).lerp(V(c.look_to || c.look), e); }
  if (c.follow) { const a = actors.find((o) => o.userData.c.id === c.follow); if (a && a.userData.local) { const d = V(a.userData.local).sub(V(a.userData.c.pos)); d.y = 0; pos.add(d); look.add(d); } }
  pos = toWorld(set, pos.toArray()); look = toWorld(set, look.toArray());
  const hand = c.hand ?? 0.35; const amp = 0.012 * hand * pos.distanceTo(look) ** 0.5;
  pos.x += noise1(lt * 0.9, 1) * amp; pos.y += noise1(lt * 0.8, 2) * amp; look.x += noise1(lt * 0.7, 3) * amp * 0.5;
  const fov = c.keys ? c._fov : lerp(c.fov || 35, c.fov_to || c.fov || 35, e);
  return { pos, look, fov, roll: lerp(c.roll || 0, c.roll_to ?? c.roll ?? 0, e) };
}
const capEl = document.getElementById('cap'), dipEl = document.getElementById('dip'), flashEl = document.getElementById('flash');
window.renderAt = (t) => {
  let i = SPEC.shots.findIndex((s) => t >= s.start && t < s.end); if (i < 0) i = t < SPEC.shots[0].start ? 0 : SPEC.shots.length - 1;
  if (i !== cur) enterShot(i);
  const s = SPEC.shots[i], lt = t - s.start, dur = s.end - s.start, fx = s.fx || {};
  // world animation
  const sway = fx.sway ? fx.sway[0] * Math.sin(t * fx.sway[1]) * (fx.sway[2] != null ? lerp(1, fx.sway[2], clamp(lt / dur)) : 1) : 0;
  groups.tower.rotation.z = sway;
  const ballA = fx.ball ? fx.ball[0] * Math.sin(t * fx.ball[1] + (fx.ball[2] || 0)) : 0.004 * Math.sin(t * 0.9);
  updateDamper(ballA, fx.ball_axis || 0);
  if (fx.build) { const k = clamp((lt - (fx.build_at || 0)) / (fx.build_dur || 1.6)); const n = Math.floor(k * 41); DAMP.plates.forEach((p, j) => { const vis = j <= n; p.visible = vis; p.userData.seam.visible = vis; const dk = clamp((k * 41 - j)); p.position.y = p.userData.y0 + (1 - EASE.out(dk)) * 3; p.userData.seam.position.y = p.position.y + 0.07; }); }
  if (SETS.beams.visible) SETS.beams.children.forEach((b) => { const k = fx.beams_drop != null ? EASE.out(clamp((lt - fx.beams_drop - b.userData.k * 0.07) / 0.3)) : 1; b.position.y = b.userData.y0 + (1 - k) * 9; });
  TOWER.ball.rotation.z = fx.xray ? -sway * 6 * (fx.xray_counter ?? 1) : 0;
  if (fx.xray) { const f = fx.xray.fade || [-1, 0]; const k = EASE.inout(clamp((lt - f[0]) / Math.max(0.01, f[1] - f[0])));   // walls fade away, floors + ball appear
    for (const m of TOWER.xray) { m.opacity = lerp(1, 0.09, k); m.depthWrite = k < 0.4; }
    TOWER.floors.visible = k > 0.25; TOWER.slabM.opacity = 0.3 * clamp((k - 0.25) / 0.5); TOWER.ball.visible = k > 0.45; TOWER.ball.scale.setScalar(Math.max(0.001, EASE.out(clamp((k - 0.45) / 0.4)))); }
  else { TOWER.floors.visible = false; }
  // office: lamp pendulum, coffee slosh, room tilt
  if (groups.office.visible) {
    OFFICE.lamp.visible = !fx.nolamp;
    const amp = fx.office_sway ?? 0, w = 1.6; OFFICE.room.rotation.z = Math.sin(t * w) * amp * 0.012; OFFICE.lamp.rotation.z = Math.sin(t * w - 0.8) * amp * 0.22; OFFICE.lamp.rotation.x = Math.sin(t * w * 0.7) * amp * 0.06;
    OFFICE.liquid.rotation.set(-Math.PI / 2 + Math.sin(t * w * 2) * amp * 0.25, Math.sin(t * w * 2.3) * amp * 0.25, 0);
    const spill = fx.spill != null ? clamp((lt - fx.spill) / 0.9) : 0;
    OFFICE.drops.forEach((d, j) => { d.visible = spill > 0 && spill < 1; const [vx, vy, vz] = d.userData.v, tt = spill * 0.55; d.position.set(0.05 + vx * tt, 0.1 + vy * tt - 4.9 * tt * tt, vz * tt); });
    OFFICE.puddle.scale.setScalar(Math.max(0.001, spill)); OFFICE.cup.position.x = -0.45 + (fx.slide ? Math.sin(t * w) * 0.03 * amp : 0);
  }
  if (PISA) PISA.update(s, lt, t);
  for (const a of actors) animateChar(a, lt, t, dur);
  const cp = camPose(s, lt, dur, s.set);
  if (fx.shake) { const k = typeof fx.shake === 'number' ? fx.shake : 1, a = 0.06 * k * Math.exp(-Math.max(0, lt - (fx.shake_at || 0)) * (fx.shake_decay ?? 0)); if (lt >= (fx.shake_at || 0)) { cp.pos.x += Math.sin(t * 61) * a; cp.pos.y += Math.sin(t * 47 + 1) * a * 0.7; cp.look.x += Math.sin(t * 53) * a * 0.6; } }
  let fm = 1; if (s.trans === 'zoom') fm *= lerp(0.55, 1, EASE.out(clamp(lt / 0.4)));
  { const nx = SPEC.shots[i + 1]; if (nx && nx.trans === 'zoom') fm *= lerp(1, 0.6, EASE.in(clamp((lt - (dur - 0.22)) / 0.22))); } cp.fov *= fm;
  camera.position.copy(cp.pos); camera.up.set(Math.sin(cp.roll * Math.PI / 180), Math.cos(cp.roll * Math.PI / 180), 0); camera.lookAt(cp.look); camera.fov = cp.fov; camera.updateProjectionMatrix();
  camera.updateMatrixWorld(true); updateMeasure(fx.measure, lt, toWorld(s.set, [0, 0, 0])); updateHMeasure(fx.hmeasure, lt, toWorld(s.set, [0, 0, 0]));
  for (const a of actors) { a.position.copy(toWorld(s.set, a.userData.local || a.userData.c.pos));
    if (fx.quake) { a.position.x += Math.sin(t * 37 + a.userData.c.pos[0]) * 0.03; }
    a.rotation.y = Math.atan2(camera.position.x - a.position.x, camera.position.z - a.position.z); }
  // shadow camera follows the subject
  const tgt = cp.look; const ss = s.shadow || (s.set === 'city' || s.set === 'xray' ? 260 : /^pisa/.test(s.set) ? 60 : 12);
  const ed = ENVS[envOf(s)] || ENVS.day; sun.position.copy(tgt).add(V(s.sunDir || ed.sunDir || [0.5, 0.6, 0.4]).normalize().multiplyScalar(ss * 2)); sun.target.position.copy(tgt);
  const sc = sun.shadow.camera; sc.left = sc.bottom = -ss; sc.right = sc.top = ss; sc.near = 0.5; sc.far = ss * 5; sc.updateProjectionMatrix();
  updateRain(t, camera.position, fx.rain, fx.wind ?? 0.6, s.set === 'city' ? 40 : 20);
  // depth of field
  const dof = s.cam && s.cam.dof; bokeh.enabled = !!dof; if (dof) { bokeh.uniforms.focus.value = dof.focus ?? camera.position.distanceTo(cp.look); bokeh.uniforms.aperture.value = dof.aperture ?? 0.00025; bokeh.uniforms.maxblur.value = dof.max ?? 0.008; }
  grade.uniforms.time.value = t;
  // captions
  let cap = ''; for (const [st, en, txt] of SPEC.captions || []) if (t >= st && t < en) cap = txt; capEl.textContent = cap;
  // transitions
  let dp = 0, fl = 0; if (s.trans === 'dip') dp = Math.max(0, 1 - lt / 0.25); const nxt = SPEC.shots[i + 1]; if (nxt && nxt.trans === 'dip') dp = Math.max(dp, clamp(1 - (s.end - t) / 0.18));
  if (s.trans === 'flash') fl = Math.max(0, 0.9 - lt * 5); dipEl.style.opacity = String(dp); flashEl.style.opacity = String(fl);
  composer.render();
};
// ------------------------------------------------------------------ automatic shot checks (used by make_reel.py --check)
const ray = new THREE.Raycaster(); const small = document.createElement('canvas'); small.width = 54; small.height = 96; const sctx = small.getContext('2d', { willReadFrequently: true });
window.checkAt = (t) => {
  window.renderAt(t); const s = SPEC.shots[cur], out = { t, shot: cur + 1, chars: [] };
  let cap = ''; for (const [st, en, txt] of SPEC.captions || []) if (t >= st && t < en) cap = txt;
  for (const a of actors) {
    const sc = a.userData.c.scale || 1, head = a.position.clone().add(V([0, (LEG + BODY + 0.2) * sc, 0])), foot = a.position.clone().add(V([0, 0.05, 0]));
    const ph = head.clone().project(camera), pf = foot.clone().project(camera); const dist = camera.position.distanceTo(head);
    const hr = 0.33 * sc / (dist * Math.tan(camera.fov * Math.PI / 360)); // head radius in NDC (vertical)
    const inFrame = ph.z < 1 && Math.abs(ph.x) + hr * 1.78 < 1.02 && ph.y + hr < 1.02 && ph.y - hr > -1.02;
    ray.set(camera.position, head.clone().sub(camera.position).normalize()); ray.far = dist - 0.4; ray.camera = camera;
    const hits = ray.intersectObjects(scene.children, true).filter((h) => { let o = h.object; while (o) { if (o === a) return false; o = o.parent; } const m = h.object.material; if (!h.object.visible || h.object.isSprite || h.object.isLineSegments || h.object.isPoints) return false; if (m && m.transparent && (m.opacity ?? 1) < 0.6) return false; let v = h.object; while (v) { if (!v.visible) return false; v = v.parent; } return true; });
    const capTop = 1 - 2 * (1250 / 1920), capBot = 1 - 2 * (1340 / 1920);
    out.chars.push({ id: a.userData.c.id, x: +ph.x.toFixed(2), y: +ph.y.toFixed(2), headSize: +(hr).toFixed(3), inFrame, occluded: hits.length > 0 ? (hits[0].object.name || hits[0].object.type) : null,
      captionOnFace: !!cap && ph.y + hr > capBot && ph.y - hr < capTop && Math.abs(ph.x) < 0.6, feetVisible: pf.y > -1 });
  }
  sctx.drawImage(renderer.domElement, 0, 0, 54, 96); const d = sctx.getImageData(0, 0, 54, 96).data; let sum = 0, sq = 0; const n = d.length / 4;
  for (let k = 0; k < d.length; k += 4) { const l = (0.299 * d[k] + 0.587 * d[k + 1] + 0.114 * d[k + 2]) / 255; sum += l; sq += l * l; }
  out.lum = +(sum / n).toFixed(3); out.contrast = +Math.sqrt(Math.max(0, sq / n - (sum / n) ** 2)).toFixed(3); return out;
};
window.ready = true;
