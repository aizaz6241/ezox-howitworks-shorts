// EZOXIFY toon2d engine — 2D hand-drawn characters (flat colours, thick ink outline) living in a 3D world
// (real light + shadows, fog, depth of field, moving camera). Everything is driven by /spec.json (see ../TOON2D_RUNBOOK.md).
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';

const W = 720, H = 1280;
const SPEC = await (await fetch('spec.json')).json();
window.DURATION = SPEC.duration;

// ------------------------------------------------------------------ renderer + post
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
document.getElementById('stage').prepend(renderer.domElement);
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(34, W / H, 0.05, 400);
const composer = new EffectComposer(renderer);
composer.addPass(new RenderPass(scene, camera));
const bokeh = new BokehPass(scene, camera, { focus: 4, aperture: 0.004, maxblur: 0.012 }); composer.addPass(bokeh);
const bloom = new UnrealBloomPass(new THREE.Vector2(W, H), 0.3, 0.6, 0.86); composer.addPass(bloom);
const grade = new ShaderPass({
  uniforms: { tDiffuse: { value: null }, time: { value: 0 }, tint: { value: new THREE.Vector3(1.04, 0.99, 0.93) } },
  vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: `uniform sampler2D tDiffuse; uniform float time; uniform vec3 tint; varying vec2 vUv;
    float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898,78.233)) + time*17.0) * 43758.5453); }
    void main(){ vec4 c = texture2D(tDiffuse, vUv); vec2 d = vUv - 0.5; d.x *= 0.5625;
      c.rgb *= mix(0.74, 1.0, smoothstep(0.62, 0.18, length(d)));
      c.rgb = mix(c.rgb, c.rgb * tint, 0.6); c.rgb += (h(vUv * 900.0) - 0.5) * 0.022; gl_FragColor = c; }`,
});
composer.addPass(grade); composer.addPass(new OutputPass());

// ------------------------------------------------------------------ helpers
let seed = 7; const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ease = (x) => { x = clamp(x); return x * x * (3 - 2 * x); };
const lerp = (a, b, k) => a + (b - a) * k;
const V = (a) => new THREE.Vector3(...a);
const spring = (x) => { x = clamp(x); return 1 - Math.exp(-7 * x) * Math.cos(10 * x); };
const col = (c) => new THREE.Color(c);
function canvasTex(w, h, draw, repeat) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d'); g.lineJoin = g.lineCap = 'round'; draw(g, w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...repeat); }
  return t;
}
function speckle(base, dots, n, rep, size = [2, 5]) {
  return canvasTex(512, 512, (g, w, h) => { g.fillStyle = base; g.fillRect(0, 0, w, h);
    for (let i = 0; i < n; i++) { g.fillStyle = dots[Math.floor(rnd() * dots.length)]; g.fillRect(rnd() * w, rnd() * h, size[0] + rnd() * size[1], size[0] + rnd() * size[1] * 1.5); } }, rep);
}
const STD = (c, extra = {}) => new THREE.MeshStandardMaterial({ color: col(c), roughness: 0.95, ...extra });
function mesh(geo, mat, x, y, z, opts = {}) {
  const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = opts.cast ?? true; m.receiveShadow = true;
  if (opts.ry) m.rotation.y = opts.ry; return m;
}

// ------------------------------------------------------------------ sky + light presets
const skyMat = new THREE.ShaderMaterial({
  side: THREE.BackSide, depthWrite: false, fog: false,
  uniforms: { top: { value: col('#5d9be0') }, mid: { value: col('#a9d0f0') }, hor: { value: col('#f4e3c4') }, sunDir: { value: V([0.4, 0.3, -0.8]).normalize() }, sunGlow: { value: 0.5 }, stars: { value: 0 } },
  vertexShader: `varying vec3 vD; void main(){ vD = normalize((modelMatrix*vec4(position,1.)).xyz - cameraPosition);
    gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); gl_Position.z = gl_Position.w; }`,
  fragmentShader: `uniform vec3 top, mid, hor, sunDir; uniform float sunGlow, stars; varying vec3 vD;
    float h(vec3 p){ return fract(sin(dot(p, vec3(12.9898,78.233,45.164)))*43758.5453); }
    void main(){ float y = vD.y; vec3 c = mix(hor, mid, smoothstep(0.0, 0.18, y)); c = mix(c, top, smoothstep(0.15, 0.75, y));
      float s = max(dot(normalize(vD), normalize(sunDir)), 0.0);
      c += vec3(1.0,0.75,0.45) * pow(s, 14.0) * sunGlow + vec3(1.0,0.95,0.85) * pow(s, 700.0) * 4.0 * sunGlow;
      vec3 q = floor(vD * 420.0); float st = step(0.9975, h(q)) * smoothstep(0.05, 0.4, y);
      c += st * stars; gl_FragColor = vec4(c, 1.0); }`,
});
const sky = new THREE.Mesh(new THREE.SphereGeometry(180, 48, 24), skyMat); sky.renderOrder = -10; scene.add(sky);
const hemi = new THREE.HemisphereLight(0xffffff, 0x445533, 1.0); scene.add(hemi);
const sun = new THREE.DirectionalLight(0xffffff, 3); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
Object.assign(sun.shadow.camera, { left: -10, right: 10, top: 10, bottom: -10, near: 0.5, far: 60 });
sun.shadow.bias = -0.0005; sun.shadow.normalBias = 0.03; sun.shadow.radius = 5; scene.add(sun, sun.target);
const fill = new THREE.DirectionalLight(0x9fb6ff, 0.5); fill.position.set(6, 4, 8); scene.add(fill);
scene.fog = new THREE.Fog(0xffffff, 14, 70);
const TIMES = {
  day: { top: '#4f8fdc', mid: '#9cc8ef', hor: '#f3e6cc', sun: '#fff1d8', sunI: 3.2, sunPos: [8, 12, 6], hemiS: '#cfe3ff', hemiG: '#5b6b3c', hemiI: 1.15, fog: '#cfe0ee', exp: 1.0, glow: 0.45, stars: 0, tint: [1.02, 1.0, 0.97] },
  sunset: { top: '#33407e', mid: '#dc7a62', hor: '#ffcc84', sun: '#ffb070', sunI: 3.2, sunPos: [-11, 5.5, -9], hemiS: '#ffd2a8', hemiG: '#3f4a2c', hemiI: 1.0, fog: '#e6a27a', exp: 1.05, glow: 0.9, stars: 0, tint: [1.05, 0.98, 0.9] },
  night: { top: '#070b1f', mid: '#16224a', hor: '#2f3d6b', sun: '#a9b9ff', sunI: 1.3, sunPos: [-6, 10, -4], hemiS: '#5a6aa8', hemiG: '#141a2a', hemiI: 0.55, fog: '#1b2442', exp: 1.15, glow: 0.25, stars: 1.2, tint: [0.95, 0.98, 1.08] },
  snow: { top: '#7f97b8', mid: '#c4d2e2', hor: '#eef2f6', sun: '#f2f5ff', sunI: 2.0, sunPos: [5, 9, 4], hemiS: '#e8f0ff', hemiG: '#9aa6b8', hemiI: 1.25, fog: '#dfe7f0', exp: 1.0, glow: 0.2, stars: 0, tint: [0.98, 1.0, 1.04] },
  space: { top: '#000004', mid: '#02030a', hor: '#05060f', sun: '#ffffff', sunI: 3.4, sunPos: [10, 7, 4], hemiS: '#8090b0', hemiG: '#202020', hemiI: 0.45, fog: '#000000', exp: 1.0, glow: 0.0, stars: 1.6, tint: [1.0, 1.0, 1.04] },
  indoor: { top: '#f3d9b0', mid: '#f3d9b0', hor: '#f3d9b0', sun: '#ffe2b0', sunI: 2.4, sunPos: [-4, 6, 3], hemiS: '#ffe9cc', hemiG: '#6b4a32', hemiI: 1.1, fog: '#f0d9b8', exp: 1.0, glow: 0, stars: 0, tint: [1.04, 1.0, 0.94] },
};
function applyTime(name) {
  const p = TIMES[name] || TIMES.day;
  skyMat.uniforms.top.value.set(p.top); skyMat.uniforms.mid.value.set(p.mid); skyMat.uniforms.hor.value.set(p.hor);
  skyMat.uniforms.sunGlow.value = p.glow; skyMat.uniforms.stars.value = p.stars; skyMat.uniforms.sunDir.value.copy(V(p.sunPos).normalize());
  sun.color.set(p.sun); sun.intensity = p.sunI; sun.position.set(...p.sunPos);
  hemi.color.set(p.hemiS); hemi.groundColor.set(p.hemiG); hemi.intensity = p.hemiI;
  scene.fog.color.set(p.fog); renderer.toneMappingExposure = p.exp; grade.uniforms.tint.value.set(...p.tint);
  bloom.strength = name === 'night' ? 0.6 : 0.3;
  for (const L of glowLights) L.visible = name === 'night' || name === 'sunset' || name === 'indoor';
}
const glowLights = [];

// ------------------------------------------------------------------ SETS (each built once, shown when used)
function house(x, z, ry, w, d, h, wall, roof, night) {
  const g = new THREE.Group();
  g.add(mesh(new THREE.BoxGeometry(w, h, d), STD(wall), 0, h / 2, 0));
  const r = new THREE.Mesh(new THREE.CylinderGeometry(0.01, w * 0.78, h * 0.6, 4, 1), STD(roof)); r.rotation.y = Math.PI / 4; r.scale.z = d / w; r.position.y = h + h * 0.3; r.castShadow = true; g.add(r);
  const winMat = new THREE.MeshBasicMaterial({ color: col('#ffd889') });
  for (const wx of [-w * 0.27, w * 0.27]) { const wi = new THREE.Mesh(new THREE.PlaneGeometry(w * 0.2, h * 0.22), winMat); wi.position.set(wx, h * 0.55, d / 2 + 0.005); g.add(wi); }
  const door = new THREE.Mesh(new THREE.PlaneGeometry(w * 0.2, h * 0.42), STD('#5a3a24')); door.position.set(0, h * 0.21, d / 2 + 0.006); g.add(door);
  g.position.set(x, 0, z); g.rotation.y = ry; return g;
}
function pine(x, z, s, snow) {
  const g = new THREE.Group();
  g.add(mesh(new THREE.CylinderGeometry(0.08, 0.1, 0.8), STD('#4a3524'), 0, 0.4, 0));
  for (let k = 0; k < 3; k++) { g.add(mesh(new THREE.ConeGeometry(0.9 - k * 0.22, 1.3, 9), STD(snow ? (k === 2 ? '#f4f7fb' : '#2f4a3a') : '#2f5a32'), 0, 1.1 + k * 0.6, 0)); if (snow) g.add(mesh(new THREE.ConeGeometry(0.62 - k * 0.2, 0.5, 9), STD('#f4f7fb'), 0, 1.45 + k * 0.6, 0)); }
  g.position.set(x, 0, z); g.scale.setScalar(s); return g;
}
function roundTree(x, z, s, leaf = '#4f8a3a') {
  const g = new THREE.Group(); g.add(mesh(new THREE.CylinderGeometry(0.1, 0.14, 1.2), STD('#5a3d26'), 0, 0.6, 0));
  for (const [dx, dy, dz, r] of [[0, 1.6, 0, 0.75], [0.4, 1.35, 0.2, 0.5], [-0.4, 1.4, -0.1, 0.55]]) g.add(mesh(new THREE.SphereGeometry(r, 16, 12), STD(leaf), dx, dy, dz));
  g.position.set(x, 0, z); g.scale.setScalar(s); return g;
}
function lampPost(x, z) {
  const g = new THREE.Group(); g.add(mesh(new THREE.CylinderGeometry(0.04, 0.05, 2.6), STD('#2c2c30'), 0, 1.3, 0));
  const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.14, 12, 8), new THREE.MeshBasicMaterial({ color: col('#ffe2a0') })); bulb.position.y = 2.65; g.add(bulb);
  const L = new THREE.PointLight(0xffc977, 6, 6, 1.6); L.position.y = 2.5; g.add(L); glowLights.push(L);
  g.position.set(x, 0, z); return g;
}
function ground(tex, size = 160) { const m = new THREE.Mesh(new THREE.PlaneGeometry(size, size), new THREE.MeshStandardMaterial({ map: tex, roughness: 1 })); m.rotation.x = -Math.PI / 2; m.receiveShadow = true; return m; }
function strip(tex, w, l, x, z, rz = 0) { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, l), new THREE.MeshStandardMaterial({ map: tex, roughness: 1 })); m.rotation.x = -Math.PI / 2; m.rotation.z = rz; m.position.set(x, 0.006, z); m.receiveShadow = true; return m; }
function hills(color, list) { const g = new THREE.Group(); for (const [x, z, r, sy] of list) { const h = new THREE.Mesh(new THREE.SphereGeometry(r, 32, 16), STD(color)); h.scale.y = sy; h.position.set(x, -1, z); g.add(h); } return g; }
function mountains(list, snowCap) { const g = new THREE.Group(); for (const [x, z, r, hgt] of list) { g.add(mesh(new THREE.ConeGeometry(r, hgt, 7), STD('#6d7d93'), x, hgt / 2 - 0.5, z, { cast: false })); if (snowCap) g.add(mesh(new THREE.ConeGeometry(r * 0.42, hgt * 0.42, 7), STD('#f3f6fa'), x, hgt * 0.79 - 0.5, z, { cast: false })); } return g; }
const grass = () => speckle('#6c8a3a', ['#5d7a30', '#7c9a44', '#8aa64e'], 5000, [18, 18]);
const dirt = () => speckle('#9a7650', ['#8a6844', '#ab875e'], 2500, [2, 10], [2, 3]);

const SETS = {
  town() {
    const g = new THREE.Group(); g.add(ground(grass())); g.add(strip(dirt(), 3, 60, 0, -10));
    const walls = ['#e9d8b8', '#d9a87e', '#c9d6c2', '#e5c7a0', '#cfd8e3'], roofs = ['#9b3d2e', '#5d4a3a', '#7a2f2f', '#4f5d6b'];
    for (let i = 0; i < 6; i++) { g.add(house(-3.6, -2 - i * 3.4, Math.PI / 2, 2.6, 2.4, 2.1 + rnd() * 0.6, walls[i % 5], roofs[i % 4])); g.add(house(3.6, -3.4 - i * 3.4, -Math.PI / 2, 2.6, 2.4, 2.0 + rnd() * 0.7, walls[(i + 2) % 5], roofs[(i + 1) % 4])); }
    for (const [x, z] of [[-2.1, 0.5], [2.1, -4], [-2.1, -9], [2.1, -14]]) g.add(lampPost(x, z));
    for (let i = 0; i < 10; i++) g.add(roundTree(-9 + rnd() * 18, -24 - rnd() * 12, 1.3 + rnd()));
    g.add(hills('#5a7040', [[-30, -60, 22, 0.35], [15, -70, 28, 0.3]])); return g;
  },
  road() {
    const g = new THREE.Group(); g.add(ground(speckle('#b8a45e', ['#a8954f', '#c9b36c', '#9c8a48'], 6000, [16, 16])));
    g.add(strip(speckle('#7d6a50', ['#6f5c44', '#8d7a5e'], 2000, [2, 12], [2, 3]), 3.2, 140, 0, -40));
    for (let i = 0; i < 12; i++) { const z = 2 - i * 7; g.add(mesh(new THREE.CylinderGeometry(0.06, 0.07, 3.4), STD('#5a4430'), 2.6, 1.7, z)); g.add(mesh(new THREE.BoxGeometry(0.9, 0.06, 0.06), STD('#5a4430'), 2.6, 3.2, z)); }
    for (let i = 0; i < 30; i++) g.add(mesh(new THREE.BoxGeometry(0.06, 0.5, 2.2), STD('#7a5a3c'), -2.8, 0.25, 4 - i * 2.4));
    g.add(hills('#8f9a5a', [[-35, -70, 26, 0.3], [20, -80, 30, 0.28], [55, -60, 22, 0.3]]));
    g.add(mountains([[-18, -110, 22, 26], [8, -120, 26, 30], [36, -105, 18, 22]], true));
    return g;
  },
  snow() {
    const g = new THREE.Group(); g.add(ground(speckle('#eef2f7', ['#dfe6ef', '#ffffff', '#d4dde8'], 4000, [14, 14])));
    for (let i = 0; i < 40; i++) { const x = (rnd() - 0.5) * 30, z = -3 - rnd() * 30; if (Math.abs(x) > 1.6 || z < -12) g.add(pine(x, z, 1 + rnd() * 1.4, true)); }
    g.add(pine(-2.4, 0.8, 1.3, true)); g.add(pine(2.8, -1.2, 1.5, true));
    for (let i = 0; i < 14; i++) g.add(mesh(new THREE.SphereGeometry(0.4 + rnd() * 0.6, 16, 10), STD('#f6f8fb'), (rnd() - 0.5) * 12, -0.2, -2 - rnd() * 10));
    g.add(mountains([[-20, -60, 18, 26], [4, -75, 24, 34], [28, -58, 16, 22], [-45, -80, 22, 28]], true)); return g;
  },
  desert() {
    const g = new THREE.Group(); g.add(ground(speckle('#d9a868', ['#cf9a5a', '#e3b779', '#c58e50'], 6000, [16, 16])));
    const mesa = (x, z, w, h) => { const m = mesh(new THREE.CylinderGeometry(w * 0.8, w, h, 8), STD('#b5603c'), x, h / 2, z, { cast: false }); return m; };
    for (const [x, z, w, h] of [[-22, -60, 8, 10], [14, -70, 10, 13], [40, -55, 7, 8], [-45, -75, 9, 12]]) g.add(mesa(x, z, w, h));
    const cactus = (x, z, s) => { const c = new THREE.Group(); c.add(mesh(new THREE.CapsuleGeometry(0.14, 1.2, 4, 10), STD('#4f7a3a'), 0, 0.75, 0)); const a = mesh(new THREE.CapsuleGeometry(0.09, 0.45, 4, 8), STD('#4f7a3a'), 0.25, 0.95, 0); c.add(a); const b = mesh(new THREE.CapsuleGeometry(0.09, 0.35, 4, 8), STD('#4f7a3a'), -0.24, 0.8, 0); c.add(b); c.position.set(x, 0, z); c.scale.setScalar(s); return c; };
    for (let i = 0; i < 16; i++) { const x = (rnd() - 0.5) * 24, z = -2 - rnd() * 22; if (Math.abs(x) > 1.2) g.add(cactus(x, z, 0.8 + rnd() * 0.9)); }
    for (let i = 0; i < 20; i++) g.add(mesh(new THREE.DodecahedronGeometry(0.15 + rnd() * 0.35), STD('#a4774f'), (rnd() - 0.5) * 16, 0.05, -1 - rnd() * 14));
    return g;
  },
  park() {
    const g = new THREE.Group(); g.add(ground(grass())); g.add(strip(dirt(), 1.8, 40, 0.8, -8, 0.15));
    for (let i = 0; i < 18; i++) { const x = (rnd() - 0.5) * 26, z = -2 - rnd() * 22; if (Math.abs(x) > 2.4) g.add(roundTree(x, z, 1 + rnd() * 0.8, ['#4f8a3a', '#5f9a3f', '#6e9b48'][i % 3])); }
    const pond = new THREE.Mesh(new THREE.CircleGeometry(2.4, 40), new THREE.MeshStandardMaterial({ color: col('#5d9fc4'), roughness: 0.2, metalness: 0.1 })); pond.rotation.x = -Math.PI / 2; pond.position.set(-3.6, 0.01, -5); g.add(pond);
    for (let i = 0; i < 60; i++) { const f = new THREE.Mesh(new THREE.SphereGeometry(0.05, 6, 4), new THREE.MeshBasicMaterial({ color: col(['#ff6b8a', '#ffd23a', '#ffffff', '#b98cff'][i % 4]) })); f.position.set((rnd() - 0.5) * 10, 0.05, -1 - rnd() * 8); g.add(f); }
    g.add(propMesh({ kind: 'bench', x: 2.2, z: -1.2, ry: -0.3 })); g.add(lampPost(-1.8, -2.5));
    g.add(hills('#5a7a40', [[-30, -60, 22, 0.35], [20, -70, 28, 0.3]])); return g;
  },
  home() {
    const g = new THREE.Group();
    const floor = ground(canvasTex(512, 512, (c, w, h) => { c.fillStyle = '#b07a4a'; c.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 64) { c.fillStyle = '#8f5f36'; c.fillRect(0, y, w, 4); } for (let i = 0; i < 400; i++) { c.fillStyle = 'rgba(80,50,25,.2)'; c.fillRect(rnd() * w, rnd() * h, 40 + rnd() * 80, 2); } }, [6, 6]), 30); g.add(floor);
    const wall = (w, h, x, y, z, ry, c) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), STD(c)); m.position.set(x, y, z); m.rotation.y = ry; m.receiveShadow = true; return m; };
    g.add(wall(12, 3.4, 0, 1.7, -2.6, 0, '#e8d3b0')); g.add(wall(10, 3.4, -4.2, 1.7, 0, Math.PI / 2, '#dcc39c')); g.add(wall(10, 3.4, 4.2, 1.7, 0, -Math.PI / 2, '#dcc39c'));
    const win = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 1.1), new THREE.MeshBasicMaterial({ color: col('#bfe0ff') })); win.position.set(1.6, 1.8, -2.59); g.add(win);
    g.add(mesh(new THREE.BoxGeometry(1.7, 0.08, 0.08), STD('#7a5030'), 1.6, 1.25, -2.55));
    const rug = new THREE.Mesh(new THREE.CircleGeometry(1.6, 32), STD('#a8443c')); rug.rotation.x = -Math.PI / 2; rug.position.set(0, 0.01, 0.2); rug.scale.y = 0.6; g.add(rug);
    g.add(propMesh({ kind: 'table', x: -2.2, z: -1.3 })); g.add(propMesh({ kind: 'sofa', x: 2.4, z: -1.6, ry: 0 }));
    for (const [x, c] of [[-1.2, '#3d6b8a'], [-0.3, '#8a5a3d']]) { g.add(mesh(new THREE.BoxGeometry(0.6, 0.45, 0.04), STD('#5a3a22'), x, 2.1, -2.57, { cast: false })); g.add(mesh(new THREE.PlaneGeometry(0.5, 0.36), STD(c), x, 2.1, -2.545, { cast: false })); }
    const lamp = new THREE.PointLight(0xffc98a, 8, 8, 1.5); lamp.position.set(-2.2, 1.6, -1.2); g.add(lamp); glowLights.push(lamp);
    return g;
  },
  station() {
    const g = new THREE.Group(); g.add(ground(grass()));
    g.add(mesh(new THREE.BoxGeometry(30, 0.5, 2.6), STD('#a7a29a'), 0, 0.25, -0.2));
    for (const x of [-0.6, 0.6]) g.add(mesh(new THREE.BoxGeometry(60, 0.08, 0.08), STD('#5d5d66', { metalness: 0.6, roughness: 0.4 }), 0, 0.06, -2.9 + x));
    for (let i = 0; i < 40; i++) g.add(mesh(new THREE.BoxGeometry(0.22, 0.05, 1.7), STD('#5a4230'), -30 + i * 1.5, 0.03, -2.9));
    g.add(house(-3, 2.6, Math.PI, 4.4, 2.6, 2.6, '#c9a27a', '#6b2f2a'));
    g.add(propMesh({ kind: 'bench', x: 1.4, z: 0.7, ry: Math.PI })); g.add(lampPost(-1.2, 0.8)); g.add(lampPost(4.5, 0.8));
    for (let i = 0; i < 10; i++) g.add(roundTree(-14 + rnd() * 28, -9 - rnd() * 10, 1.2 + rnd()));
    g.add(hills('#5a7040', [[-30, -60, 22, 0.35], [15, -70, 28, 0.3]])); return g;
  },
  space() {      // moon surface, Earth in the black sky, stars (use time "space")
    const g = new THREE.Group(); g.add(ground(speckle('#b9b4ad', ['#a6a19a', '#cbc6bf', '#8f8a84'], 6000, [14, 14])));
    for (let i = 0; i < 26; i++) { const r = 0.4 + rnd() * 1.4; const c = new THREE.Mesh(new THREE.TorusGeometry(r, r * 0.18, 8, 24), STD('#9c968f')); c.rotation.x = -Math.PI / 2; c.scale.z = 0.5; c.position.set((rnd() - .5) * 26, 0.02, -2 - rnd() * 26); c.receiveShadow = true; g.add(c); }
    for (let i = 0; i < 14; i++) g.add(mesh(new THREE.DodecahedronGeometry(0.1 + rnd() * 0.3), STD('#8a857f'), (rnd() - .5) * 12, 0.05, -1 - rnd() * 10));
    const earth = new THREE.Mesh(new THREE.SphereGeometry(9, 48, 32), new THREE.MeshBasicMaterial({ map: canvasTex(512, 256, (c, w, h) => { c.fillStyle = '#2f6fd0'; c.fillRect(0, 0, w, h); c.fillStyle = '#4f9a4a'; for (let i = 0; i < 22; i++) { c.beginPath(); c.ellipse(rnd() * w, h * (0.2 + rnd() * 0.6), 20 + rnd() * 50, 10 + rnd() * 30, rnd(), 0, Math.PI * 2); c.fill(); } c.fillStyle = 'rgba(255,255,255,.7)'; for (let i = 0; i < 30; i++) { c.beginPath(); c.ellipse(rnd() * w, rnd() * h, 20 + rnd() * 40, 4 + rnd() * 6, 0, 0, Math.PI * 2); c.fill(); } }), fog: false }));
    earth.position.set(-14, 22, -90); g.add(earth); return g;
  },
  deepspace() { return new THREE.Group(); },   // only stars, no ground (use props sun / planet / beam)
  beach() {
    const g = new THREE.Group(); g.add(ground(speckle('#e8cf98', ['#dcc188', '#f1dcaa', '#cfb47a'], 6000, [16, 16])));
    const sea = new THREE.Mesh(new THREE.PlaneGeometry(300, 140), new THREE.MeshStandardMaterial({ color: col('#3f9bc8'), roughness: 0.25, metalness: 0.1 })); sea.rotation.x = -Math.PI / 2; sea.position.set(0, 0.03, -76); g.add(sea);
    const foam = new THREE.Mesh(new THREE.PlaneGeometry(300, 0.6), new THREE.MeshBasicMaterial({ color: col('#f4fbff') })); foam.rotation.x = -Math.PI / 2; foam.position.set(0, 0.04, -6.2); g.add(foam);
    const palm = (x, z, sc) => { const p = new THREE.Group(); const tr = mesh(new THREE.CylinderGeometry(0.1, 0.16, 3, 8), STD('#8a6a44'), 0, 1.5, 0); tr.rotation.z = 0.15; p.add(tr); for (let k = 0; k < 6; k++) { const l = mesh(new THREE.BoxGeometry(1.6, 0.04, 0.35), STD('#3f8a3a'), 0.65, 2.95, 0); l.geometry.translate(0.8, 0, 0); l.position.set(0.22, 2.95, 0); l.rotation.y = k * Math.PI / 3; l.rotation.z = -0.35; p.add(l); } p.position.set(x, 0, z); p.scale.setScalar(sc); return p; };
    for (const [x, z, sc] of [[-3.2, -2, 1.1], [3.6, -3.5, 1.2], [-6, -4.5, 1]]) g.add(palm(x, z, sc));
    for (let i = 0; i < 10; i++) g.add(mesh(new THREE.DodecahedronGeometry(0.15 + rnd() * 0.3), STD('#9a8a72'), (rnd() - .5) * 12, 0.05, -1 - rnd() * 4));
    return g;
  },
  classroom() {
    const g = SETS.home(); g.children.slice().forEach((o) => { if (o.type === 'Group' && o.children.length > 3) g.remove(o); });
    const board = mesh(new THREE.BoxGeometry(3.2, 1.3, 0.06), STD('#2f4a3a'), 0, 1.75, -2.55, { cast: false }); g.add(board);
    g.add(mesh(new THREE.BoxGeometry(3.4, 0.1, 0.12), STD('#7a5030'), 0, 1.05, -2.5));
    for (const [x, z] of [[-1.6, 0.2], [1.6, 0.2], [-1.6, 1.6], [1.6, 1.6]]) { g.add(mesh(new THREE.BoxGeometry(1.0, 0.06, 0.6), STD('#b0804f'), x, 0.7, z)); for (const dx of [-0.42, 0.42]) g.add(mesh(new THREE.BoxGeometry(0.05, 0.7, 0.5), STD('#555'), x + dx, 0.35, z)); }
    return g;
  },
  studio() {      // clean coloured backdrop for numbers / "BUT…" / abstract moments — colour from shot.bg
    const g = new THREE.Group(); const m = new THREE.MeshStandardMaterial({ color: col('#f2b33d'), roughness: 1 });
    const floor = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), m); floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; g.add(floor);
    const back = new THREE.Mesh(new THREE.PlaneGeometry(60, 30), m); back.position.set(0, 15, -6); back.receiveShadow = true; g.add(back);
    g.userData.bgMat = m; return g;
  },
  camp() {
    const g = new THREE.Group(); g.add(ground(grass())); g.add(strip(dirt(), 2.2, 40, 0.6, -8, 0.18));
    const cloth = speckle('#6e6c3e', ['rgba(40,40,20,.18)', 'rgba(255,255,220,.06)'], 1500, [2, 2]);
    const tent = (x, z, ry, s = 1) => { const sh = new THREE.Shape(); sh.moveTo(-1.15, 0); sh.lineTo(1.15, 0); sh.lineTo(0, 1.45); sh.closePath();
      const geo = new THREE.ExtrudeGeometry(sh, { depth: 2.6, bevelEnabled: false }); geo.translate(0, 0, -1.3);
      const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: cloth, roughness: 0.95 })); m.castShadow = m.receiveShadow = true; m.position.set(x, 0, z); m.rotation.y = ry; m.scale.setScalar(s); return m; };
    for (const [x, z, r, s] of [[-3, -3.2, 0.5, 1], [3.6, -4.4, -0.4, 1], [-1.2, -8.5, 0.15, 1.1], [5.2, -10.5, -0.2, 1.1], [-6.5, -9, 0.7, 1.2]]) g.add(tent(x, z, r, s));
    for (const [x, z] of [[-1.7, 0.6], [-2.25, 0.3], [2.6, -1.6]]) g.add(propMesh({ kind: 'crate', x, z }));
    for (let i = 0; i < 26; i++) g.add(pine(-16 + rnd() * 34, -13 - rnd() * 16, 1.2 + rnd() * 1.4));
    return g;
  },
  prison() {      // 1920s stone cell block: stone floor + walls, barred cell doors, high barred window with sun beam
    const g = new THREE.Group();
    g.add(ground(speckle('#8d8a84', ['#7c7973', '#a29e97', '#6f6c67'], 5000, [10, 10]), 30));
    const stone = canvasTex(512, 512, (c, w, h) => { c.fillStyle = '#b9b2a6'; c.fillRect(0, 0, w, h); for (let y = 0, r = 0; y < h; y += 48, r++) for (let x = (r % 2) * -48; x < w; x += 96) { c.fillStyle = ['#b2aa9d', '#c2bbaf', '#a9a194'][(x + y) % 3 === 0 ? 0 : (x / 96 + r) % 2 ? 1 : 2]; c.fillRect(x + 3, y + 3, 90, 42); } }, [4, 2]);
    const wall = (w, h, x, y, z, ry) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: stone, roughness: 1 })); m.position.set(x, y, z); m.rotation.y = ry; m.receiveShadow = true; return m; };
    g.add(wall(14, 4, 0, 2, -2.6, 0)); g.add(wall(10, 4, -4.4, 2, 0, Math.PI / 2)); g.add(wall(10, 4, 4.4, 2, 0, -Math.PI / 2));
    for (const x of [-2.6, 2.6]) { g.add(mesh(new THREE.PlaneGeometry(1.3, 2.1), new THREE.MeshBasicMaterial({ color: col('#3a3631') }), x, 1.05, -2.58, { cast: false })); g.add(propMesh({ kind: 'bars', x, z: -2.5, w: 1.3, h: 2.1 })); }
    g.add(mesh(new THREE.PlaneGeometry(0.9, 0.6), new THREE.MeshBasicMaterial({ color: col('#fff1c8') }), 0, 3.05, -2.58, { cast: false }));
    g.add(propMesh({ kind: 'bars', x: 0, y: 2.75, z: -2.55, w: 0.9, h: 0.6 }));
    const beam = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 4.2), new THREE.MeshBasicMaterial({ color: col('#fff4d0'), transparent: true, opacity: 0.12, depthWrite: false })); beam.position.set(0, 2.2, -2.3); beam.rotation.x = -0.35; g.add(beam);
    const lamp = new THREE.PointLight(0xffd59a, 6, 8, 1.5); lamp.position.set(0, 2.9, -0.6); g.add(lamp); glowLights.push(lamp);
    g.add(propMesh({ kind: 'bench', x: -2.6, z: -1.6, ry: 0 }));
    return g;
  },
};

// ------------------------------------------------------------------ PROPS (3D)
const woodTex = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#a77a46'; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 64) { g.fillStyle = '#7a5530'; g.fillRect(0, y, w, 5); } g.strokeStyle = '#6b4826'; g.lineWidth = 10; g.strokeRect(5, 5, w - 10, h - 10); });
function propMesh(p) {
  const g = new THREE.Group(); const k = p.kind;
  if (k === 'crate') g.add(mesh(new THREE.BoxGeometry(0.55, 0.55, 0.55), new THREE.MeshStandardMaterial({ map: woodTex }), 0, 0.275, 0));
  else if (k === 'bench') { g.add(mesh(new THREE.BoxGeometry(1.5, 0.08, 0.45), STD('#8a5a34'), 0, 0.45, 0)); g.add(mesh(new THREE.BoxGeometry(1.5, 0.4, 0.06), STD('#8a5a34'), 0, 0.7, -0.2)); for (const x of [-0.65, 0.65]) g.add(mesh(new THREE.BoxGeometry(0.08, 0.45, 0.4), STD('#333'), x, 0.22, 0)); }
  else if (k === 'table') { g.add(mesh(new THREE.BoxGeometry(1.2, 0.08, 0.8), STD('#7a4e2c'), 0, 0.75, 0)); for (const [x, z] of [[-0.5, -0.3], [0.5, -0.3], [-0.5, 0.3], [0.5, 0.3]]) g.add(mesh(new THREE.BoxGeometry(0.07, 0.75, 0.07), STD('#5a3a20'), x, 0.375, z)); }
  else if (k === 'sofa') { g.add(mesh(new THREE.BoxGeometry(2, 0.45, 0.9), STD(p.color || '#4f6f8f'), 0, 0.3, 0)); g.add(mesh(new THREE.BoxGeometry(2, 0.6, 0.2), STD(p.color || '#4f6f8f'), 0, 0.75, -0.35)); }
  else if (k === 'suitcase') { g.add(mesh(new THREE.BoxGeometry(0.55, 0.4, 0.18), STD(p.color || '#7a3b2a'), 0, 0.2, 0)); g.add(mesh(new THREE.TorusGeometry(0.08, 0.015, 6, 12, Math.PI), STD('#222'), 0, 0.42, 0)); }
  else if (k === 'ball') g.add(mesh(new THREE.SphereGeometry(0.14, 16, 12), STD(p.color || '#e24b3b'), 0, 0.14, 0));
  else if (k === 'bowl') { g.add(mesh(new THREE.CylinderGeometry(0.2, 0.14, 0.1, 20), STD(p.color || '#d24b4b'), 0, 0.05, 0)); }
  else if (k === 'fire') { const f = new THREE.PointLight(0xff9a3c, 6, 5, 1.6); f.position.y = 0.4; g.add(f); glowLights.push(f); for (let i = 0; i < 5; i++) g.add(mesh(new THREE.CylinderGeometry(0.05, 0.05, 0.7), STD('#4a3020'), 0, 0.05, 0, { ry: i * 0.6 })); const fl = new THREE.Mesh(new THREE.ConeGeometry(0.22, 0.6, 10), new THREE.MeshBasicMaterial({ color: col('#ffb347') })); fl.position.y = 0.35; fl.userData.flame = true; g.add(fl); }
  else if (k === 'sign') { g.add(mesh(new THREE.CylinderGeometry(0.04, 0.04, 1.6), STD('#5a3a22'), 0, 0.8, 0)); const t = canvasTex(512, 256, (c, w, h) => { c.fillStyle = '#efe2c4'; c.fillRect(0, 0, w, h); c.strokeStyle = '#3a2614'; c.lineWidth = 16; c.strokeRect(8, 8, w - 16, h - 16); c.fillStyle = '#2a1a0e'; c.font = '700 70px sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(p.text || 'TOWN', w / 2, h / 2); }); const b = new THREE.Mesh(new THREE.BoxGeometry(1.1, 0.55, 0.05), [STD('#5a3a22'), STD('#5a3a22'), STD('#5a3a22'), STD('#5a3a22'), new THREE.MeshStandardMaterial({ map: t }), STD('#5a3a22')]); b.position.y = 1.5; b.castShadow = true; g.add(b); }
  else if (k === 'car') {           // old 1920s car, simple blocks
    const c = p.color || '#2f3b4a';
    g.add(mesh(new THREE.BoxGeometry(2.6, 0.5, 1.2), STD(c, { roughness: 0.5 }), 0, 0.6, 0)); g.add(mesh(new THREE.BoxGeometry(1.3, 0.6, 1.1), STD(c, { roughness: 0.5 }), -0.3, 1.15, 0));
    g.add(mesh(new THREE.BoxGeometry(1.15, 0.45, 1.12), new THREE.MeshStandardMaterial({ color: col('#9fc3d8'), roughness: 0.2 }), -0.3, 1.18, 0, { cast: false }));
    for (const [x, z] of [[-0.9, 0.62], [0.9, 0.62], [-0.9, -0.62], [0.9, -0.62]]) { const w = mesh(new THREE.CylinderGeometry(0.33, 0.33, 0.16, 20), STD('#1c1c1e'), x, 0.33, z); w.rotation.x = Math.PI / 2; g.add(w); }
    for (const z of [0.4, -0.4]) g.add(mesh(new THREE.SphereGeometry(0.1, 10, 8), new THREE.MeshBasicMaterial({ color: col('#fff3c4') }), 1.32, 0.75, z));
  }
  else if (k === 'bars') {          // iron cell bars, w x h (default 2.4 x 2.2), placeable in front of a character
    const w = p.w || 2.4, h = p.h || 2.2, n = Math.max(3, Math.round(w / 0.24)), iron = STD('#3b3d42', { metalness: 0.5, roughness: 0.5 });
    for (let i = 0; i <= n; i++) g.add(mesh(new THREE.CylinderGeometry(0.025, 0.025, h, 8), iron, -w / 2 + (i * w) / n, h / 2, 0));
    for (const y of [0.04, h * 0.55, h - 0.04]) g.add(mesh(new THREE.BoxGeometry(w + 0.06, 0.06, 0.06), iron, 0, y, 0));
  }
  else if (k === 'doorway') {       // wall with an open door to a bright next room: w = wall width (default 4.2), color = wall
    const W = p.w || 4.2, H = 2.5, ow = 0.95, oh = 2.05, side = (W - ow) / 2, wallM = STD(p.color || '#e9cfa6'), trim = STD('#7a4e2c');
    for (const s of [-1, 1]) g.add(mesh(new THREE.BoxGeometry(side, H, 0.12), wallM, s * (ow / 2 + side / 2), H / 2, 0));
    g.add(mesh(new THREE.BoxGeometry(ow, H - oh, 0.12), wallM, 0, oh + (H - oh) / 2, 0));
    for (const s of [-1, 1]) g.add(mesh(new THREE.BoxGeometry(0.09, oh, 0.18), trim, s * (ow / 2 + 0.03), oh / 2, 0));
    g.add(mesh(new THREE.BoxGeometry(ow + 0.15, 0.09, 0.18), trim, 0, oh + 0.03, 0));
    g.add(mesh(new THREE.PlaneGeometry(ow + 0.6, oh + 0.4), new THREE.MeshBasicMaterial({ color: col(p.glow || '#fff1cf') }), 0, oh / 2, -0.7, { cast: false }));
    const leaf = new THREE.Group(); leaf.position.set(-ow / 2, 0, 0.02); leaf.rotation.y = p.open == null ? 1.15 : p.open;
    leaf.add(mesh(new THREE.BoxGeometry(ow - 0.04, oh - 0.04, 0.06), STD(p.door || '#8a5a34'), (ow - 0.04) / 2, oh / 2, 0));
    leaf.add(mesh(new THREE.SphereGeometry(0.045, 10, 8), STD('#d8b44a', { metalness: 0.6 }), ow - 0.13, oh * 0.48, 0.05)); g.add(leaf);
  }
  else if (k === 'fridge') {        // kitchen fridge
    const c = STD(p.color || '#eef1f4', { roughness: 0.35 }); g.add(mesh(new THREE.BoxGeometry(0.8, 1.75, 0.7), c, 0, 0.875, 0));
    g.add(mesh(new THREE.BoxGeometry(0.81, 0.025, 0.71), STD('#9aa3ad'), 0, 1.15, 0));
    for (const y of [0.75, 1.4]) g.add(mesh(new THREE.BoxGeometry(0.04, 0.32, 0.05), STD('#8d959e', { metalness: 0.5 }), 0.3, y, 0.37));
  }
  else if (k === 'film') {          // glowing film strip of "scenes" (memories), w default 3.2; frames draw little day scenes
    const W = p.w || 3.2, n = 4, t = canvasTex(1024, 256, (c, w, h) => {
      c.fillStyle = '#1d1a1f'; c.fillRect(0, 0, w, h); c.fillStyle = '#f3ead8';
      for (let x = 10; x < w; x += 34) { c.fillRect(x, 10, 18, 22); c.fillRect(x, h - 32, 18, 22); }
      const skies = ['#8fd0f0', '#ffc98a', '#b6e3a6', '#c9b6f0'], fw = (w - 20) / n;
      for (let i = 0; i < n; i++) { const x0 = 10 + i * fw + 8, y0 = 44, ww = fw - 16, hh = h - 88;
        c.fillStyle = skies[i % 4]; c.fillRect(x0, y0, ww, hh); c.fillStyle = '#7bb35a'; c.fillRect(x0, y0 + hh * 0.7, ww, hh * 0.3);
        c.fillStyle = '#e2643c'; c.fillRect(x0 + ww * 0.42, y0 + hh * 0.42, ww * 0.16, hh * 0.3); c.fillStyle = '#f0c39b'; c.beginPath(); c.arc(x0 + ww * 0.5, y0 + hh * 0.33, hh * 0.1, 0, 7); c.fill();
        if (i === 1) { c.fillStyle = '#7a4e2c'; c.fillRect(x0 + ww * 0.72, y0 + hh * 0.2, ww * 0.16, hh * 0.5); } }
    });
    g.add(mesh(new THREE.PlaneGeometry(W, W / 4), new THREE.MeshBasicMaterial({ map: t }), 0, p.y == null ? 0 : 0, 0, { cast: false }));
  }
  else if (k === 'sun') {           // giant hand-drawn Sun with a face: w = diameter, expr, glasses, vanish_at (s) -> dashed ghost, ghost:true
    const w = p.w || 2.4, card = (px, draw, sz) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(sz, sz), new THREE.MeshBasicMaterial({ map: canvasTex(px, px, draw), transparent: true, depthWrite: false, fog: false })); m.castShadow = false; return m; };
    const rays = card(768, (c, W) => { c.translate(W / 2, W / 2); c.fillStyle = '#ff9d1c'; c.strokeStyle = INK; c.lineWidth = 11; for (let i = 0; i < 14; i++) { c.save(); c.rotate(i * Math.PI / 7); c.beginPath(); c.moveTo(-46, -262); c.lineTo(0, i % 2 ? -340 : -368); c.lineTo(46, -262); c.closePath(); c.fill(); c.stroke(); c.restore(); } }, w * 1.42);
    const face = card(768, (c, W) => { const R = 270; c.translate(W / 2, W / 2); const gr = c.createRadialGradient(-60, -90, 30, 0, 0, R); gr.addColorStop(0, '#ffe26a'); gr.addColorStop(1, '#ffb822'); c.fillStyle = gr; c.strokeStyle = INK; c.lineWidth = 13; ell(c, 0, 0, R, R); fs_(c);
      c.fillStyle = 'rgba(255,110,60,.5)'; ell(c, -150, 50, 44, 28); c.fill(); ell(c, 150, 50, 44, 28); c.fill();
      c.save(); c.scale(2, 2); c.translate(-60, -48); drawEyes(c, 120, 60, p.expr || 'happy', [.05, .95]); c.restore(); c.save(); c.scale(1.9, 1.9); drawMouth(c, 0, 22, p.expr || 'happy'); c.restore();
      if (p.glasses) { c.fillStyle = '#1b1b22'; c.strokeStyle = INK; c.lineWidth = 12; rr(c, -190, -98, 168, 104, 34); fs_(c); rr(c, 22, -98, 168, 104, 34); fs_(c); c.beginPath(); c.moveTo(-262, -72); c.lineTo(262, -72); c.stroke(); c.strokeStyle = 'rgba(255,255,255,.7)'; for (const x of [-160, 52]) { c.beginPath(); c.moveTo(x, -34); c.lineTo(x + 40, -78); c.stroke(); } } }, w * 1.42);
    const ghost = card(768, (c, W) => { c.translate(W / 2, W / 2); c.strokeStyle = p.ghost_color || '#ffffff'; c.lineWidth = 15; c.setLineDash([52, 40]); ell(c, 0, 0, 262, 262); c.stroke(); for (let i = 0; i < 14; i++) { c.save(); c.rotate(i * Math.PI / 7); c.setLineDash([]); c.beginPath(); c.moveTo(0, -300); c.lineTo(0, -345); c.stroke(); c.restore(); } }, w * 1.42);
    const puff = card(768, (c, W) => { c.translate(W / 2, W / 2); c.fillStyle = '#ffffff'; c.strokeStyle = INK; c.lineWidth = 10; for (let i = 0; i < 9; i++) { const a = i * 0.698; ell(c, Math.cos(a) * 250, Math.sin(a) * 250, 62, 62); fs_(c); } c.fillStyle = '#ffd84a'; for (let i = 0; i < 5; i++) { const a = i * 1.256 + .4; ell(c, Math.cos(a) * 120, Math.sin(a) * 120, 22, 22); fs_(c); } }, w * 1.42);
    face.position.z = 0.02; ghost.position.z = 0.03; puff.position.z = 0.05; g.add(rays, face, ghost, puff); g.userData.bb = true;
    g.userData.tick = (lt, t) => { const va = p.ghost ? -9 : (p.vanish_at ?? 1e9), d = lt - va, on = d < 0; rays.rotation.z = t * 0.25; face.rotation.z = 0.05 * Math.sin(t * 2.2);
      const k = on ? 1 + 0.025 * Math.sin(t * 5) + (d > -0.18 ? (d + 0.18) * 1.2 : 0) : Math.max(0.001, 1 - d / 0.12); rays.scale.setScalar(k); face.scale.setScalar(k); rays.visible = face.visible = on || d < 0.12;
      ghost.visible = !on; ghost.rotation.z = -t * 0.12; ghost.material.opacity = 0.6 + 0.3 * Math.sin(t * 5); puff.visible = !on && d < 0.45; puff.scale.setScalar(0.6 + clamp(d / 0.45) * 0.75); puff.material.opacity = clamp(1.3 - d / 0.4); };
  }
  else if (k === 'planet') {        // hand-drawn Earth with a face: w = diameter, expr, at + to_expr, move_to [x,y,z] (flies there during the shot), spin, dark, face:false
    const w = p.w || 1.6, draw = (expr) => (c, W) => { const R = 230; c.translate(W / 2, W / 2); c.save(); ell(c, 0, 0, R, R); c.clip(); c.fillStyle = p.dark ? '#2d5aa8' : '#3f8fe0'; c.fillRect(-R, -R, 2 * R, 2 * R); c.fillStyle = p.dark ? '#3c7d4c' : '#63b552'; c.strokeStyle = INK; c.lineWidth = 7;
        for (const [x, y, a, b, r] of [[-150, -130, 120, 70, .5], [-120, 120, 60, 100, -.3], [150, -140, 100, 60, -.4], [190, 70, 80, 110, .2], [20, 215, 120, 40, 0]]) { ell(c, x, y, a, b, r); fs_(c); }
        c.fillStyle = 'rgba(255,255,255,.75)'; for (const [x, y, a, b] of [[-60, -185, 70, 18], [175, -30, 60, 16], [-200, 20, 50, 15]]) { ell(c, x, y, a, b); c.fill(); } c.fillStyle = 'rgba(10,20,60,.28)'; ell(c, 60, 70, R * 1.25, R * 1.25); c.globalCompositeOperation = 'source-over'; c.restore();
        c.strokeStyle = INK; c.lineWidth = 14; ell(c, 0, 0, R, R); c.stroke();
        if (p.face !== false) { c.save(); c.scale(1.9, 1.9); c.translate(-60, -34); drawEyes(c, 120, 60, expr, [.1, .9]); c.restore(); c.save(); c.scale(1.7, 1.7); drawMouth(c, 0, 34, expr); c.restore(); } };
    const mk = (e) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w * 1.113, w * 1.113), new THREE.MeshBasicMaterial({ map: canvasTex(512, 512, draw(e)), transparent: true, depthWrite: false, fog: false })); return m; };
    const a = mk(p.expr || 'happy'), b = p.to_expr ? mk(p.to_expr) : null; g.add(a); if (b) g.add(b); g.userData.bb = true; const streaks = [];
    if (p.move_to) for (let i = 0; i < 6; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 0.035 * w), new THREE.MeshBasicMaterial({ color: col('#cfe2ff'), transparent: true, opacity: 0.75, depthWrite: false, fog: false })); m.position.z = -0.05; g.add(m); streaks.push(m); }
    g.userData.tick = (lt, t, dur) => { const sw = b && lt >= (p.at || 0); a.visible = !sw; if (b) b.visible = !!sw; const rz = p.spin ? 0.35 * Math.sin(t * 6) : 0.04 * Math.sin(t * 2); a.rotation.z = rz; if (b) b.rotation.z = rz;
      if (p.move_to) { const k = clamp(lt / dur), dx = p.move_to[0] - (p.x || 0), dy = p.move_to[1] - (p.y || 0), dz = p.move_to[2] - (p.z || 0), kk = k * (0.6 + 0.4 * k); g.position.set((p.x || 0) + dx * kk, (p.y || 0) + dy * kk, (p.z || 0) + dz * kk); const an = Math.atan2(dy, dx); streaks.forEach((m, i) => { const off = (i - 2.5) / 2.5 * 0.42 * w, L = w * (0.7 + 0.4 * Math.sin(t * 11 + i * 2)); m.scale.x = L; const back = w * 0.45 + L / 2 + 0.05; m.rotation.z = an; m.position.x = -Math.cos(an) * back - Math.sin(an) * off; m.position.y = -Math.sin(an) * back + Math.cos(an) * off; }); } };
  }
  else if (k === 'beam') {          // glowing light dots travelling from -> to ([x,y,z] each), n dots, reach = fraction of the shot when the first dot arrives
    const A = V(p.from), B = V(p.to), n = p.n || 9, dots = []; for (let i = 0; i < n; i++) { const m = new THREE.Mesh(new THREE.SphereGeometry(p.r || 0.07, 14, 10), new THREE.MeshBasicMaterial({ color: col(p.color || '#ffe06a'), fog: false })); g.add(m); dots.push(m); }
    g.userData.tick = (lt, t, dur) => { const T = dur * (p.reach || 0.75), gap = 1 / n; dots.forEach((m, i) => { let u = lt / T - i * gap; m.visible = u > 0; u = u > 1 ? u % 1 : u; m.position.lerpVectors(A, B, clamp(u)); m.position.x += 0.06 * Math.sin(u * 22); }); };
  }
  else if (k === 'icecube') {       // see-through ice block around a character (w, h)
    const w = p.w || 1.0, h = p.h || 1.75; const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, 0.7), new THREE.MeshStandardMaterial({ color: col('#9fdcff'), transparent: true, opacity: 0.42, roughness: 0.08, metalness: 0.1, depthWrite: false })); m.position.y = h / 2; m.renderOrder = 5; g.add(m);
    const e = new THREE.LineSegments(new THREE.EdgesGeometry(m.geometry), new THREE.LineBasicMaterial({ color: col('#f2fbff') })); e.position.y = h / 2; g.add(e);
    for (const [x, y, l] of [[-0.3, 0.75, 0.5], [-0.2, 0.66, 0.3], [0.28, 0.3, 0.35]]) { const s = new THREE.Mesh(new THREE.PlaneGeometry(0.045, l), new THREE.MeshBasicMaterial({ color: col('#ffffff'), transparent: true, opacity: 0.8, depthWrite: false })); s.position.set(x * w, y * h, 0.36); s.rotation.z = -0.6; s.renderOrder = 6; g.add(s); }
    g.add(mesh(new THREE.BoxGeometry(w * 1.08, 0.12, 0.78), STD('#f6fbff'), 0, h + 0.03, 0));
    for (const x of [-0.42, -0.2, 0.05, 0.3, 0.44]) { const c = mesh(new THREE.ConeGeometry(0.05, 0.16 + 0.12 * Math.abs(Math.sin(x * 40)), 8), STD('#dff3ff'), x * w, h - 0.1, 0.36); c.rotation.x = Math.PI; g.add(c); }
    if (p.at != null) g.userData.tick = (lt) => { g.scale.setScalar(Math.max(0.001, spring((lt - p.at) / 0.5)) * (p.scale || 1)); g.visible = lt >= p.at; };
  }
  else if (k === 'snowman') { g.add(mesh(new THREE.SphereGeometry(0.4, 16, 12), STD('#f6f8fb'), 0, 0.38, 0)); g.add(mesh(new THREE.SphereGeometry(0.28, 16, 12), STD('#f6f8fb'), 0, 0.95, 0)); }
  g.position.set(p.x || 0, p.y || 0, p.z || 0); g.rotation.y = p.ry || 0; if (p.scale) g.scale.setScalar(p.scale);
  return g;
}

// ------------------------------------------------------------------ 2D CHARACTERS (canvas drawings on cards)
const PPM = 420, INK = '#2a1c14', LW = 11;
const texCache = new Map();
function part(key, wm, hm, px, py, draw) {     // px,py = pivot as a fraction of the card (y from the top)
  let tex = texCache.get(key);
  if (!tex) { const w = Math.round(wm * PPM), h = Math.round(hm * PPM); tex = canvasTex(w, h, (g) => { g.strokeStyle = INK; g.lineWidth = LW; draw(g, w, h); }); texCache.set(key, tex); }
  const geo = new THREE.PlaneGeometry(wm, hm); geo.translate((0.5 - px) * wm, (py - 0.5) * hm, 0);
  const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ map: tex, alphaTest: 0.5, side: THREE.DoubleSide, color: 0xfff2e6, fog: false }));
  m.castShadow = true; m.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: tex, alphaTest: 0.5 });
  return m;
}
const fs_ = (g) => { g.fill(); g.stroke(); };
function rr(g, x, y, w, h, r) { g.beginPath(); g.roundRect(x, y, w, h, r); }
function ell(g, x, y, rx, ry, rot = 0) { g.beginPath(); g.ellipse(x, y, rx, ry, rot, 0, Math.PI * 2); }
function shade(c, k) { const o = col(c); o.multiplyScalar(k); return '#' + o.getHexString(); }
function drawEyes(g, w, h, expr, xs = [.22, .78]) {
  g.fillStyle = INK; g.strokeStyle = INK;
  for (const x of xs) {
    const cx = w * x, cy = h * .5;
    if (expr === 'happy') { g.lineWidth = 11; g.beginPath(); g.arc(cx, cy + 10, 20, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); continue; }
    if (expr === 'shock') { g.fillStyle = '#fff'; ell(g, cx, cy, 24, 28); g.fill(); g.lineWidth = 6; g.stroke(); g.fillStyle = INK; ell(g, cx, cy, 9, 10); g.fill(); continue; }
    ell(g, cx, cy, 17, expr === 'tired' ? 12 : 23); g.fill();
    g.fillStyle = '#fff'; ell(g, cx + 4, cy - 9, 6, 6); g.fill(); g.fillStyle = INK;
    if (expr === 'sad') { g.lineWidth = 8; g.beginPath(); g.moveTo(cx - 22, cy - 26 + (x < .5 ? 8 : -2)); g.lineTo(cx + 22, cy - 26 + (x < .5 ? -2 : 8)); g.stroke(); }
    if (expr === 'tired') { g.lineWidth = 8; g.beginPath(); g.moveTo(cx - 22, cy - 6); g.lineTo(cx + 22, cy - 6); g.stroke(); }
  }
}
function drawMouth(g, cx, cy, expr, s = 1) {
  g.lineWidth = 8; g.strokeStyle = INK;
  if (expr === 'shock') { g.fillStyle = '#7a2a2a'; ell(g, cx, cy + 6, 18 * s, 24 * s); fs_(g); }
  else if (expr === 'sad' || expr === 'tired') { g.beginPath(); g.arc(cx, cy + 26 * s, 22 * s, 1.2 * Math.PI, 1.8 * Math.PI); g.stroke(); }
  else if (expr === 'happy') { g.fillStyle = '#7a2a2a'; g.beginPath(); g.arc(cx, cy, 26 * s, 0, Math.PI); g.closePath(); fs_(g); }
  else { g.beginPath(); g.arc(cx, cy, 24 * s, 0.15 * Math.PI, 0.85 * Math.PI); g.stroke(); }
}
function tears(g, x, y) { g.fillStyle = '#7ec8ff'; g.lineWidth = 5; ell(g, x, y, 9, 14); fs_(g); }

function buildHuman(c) {
  const L = Object.assign({ skin: '#f0c39b', hair: '#4a2e1c', hair_style: 'short', top: '#4f7fb8', bottom: '#3d3d4a', shoes: '#2b2219', hat: 'none', hat_color: '#5e6438', age: 'adult', moustache: false, beard: false, dress: false, glasses: false }, c.look || {});
  const S = new THREE.Group(), body = new THREE.Group(); S.add(body);
  const key = JSON.stringify(L);
  const kid = L.age === 'kid', old = L.age === 'old';
  const legH = kid ? 0.3 : 0.42, torH = kid ? 0.44 : 0.58, headH = kid ? 0.62 : 0.66;
  if (old && L.hair !== 'none') L.hair = L.hair_old || '#d8d8d8';
  const leg = (side) => part(key + 'leg' + side, 0.2, legH, 0.5, 0, (g, w, h) => {
    g.fillStyle = L.dress ? L.skin : L.bottom; rr(g, w * .15, 6, w * .7, h * .78, 16); fs_(g);
    g.fillStyle = L.shoes; rr(g, w * .05, h * .72, w * .9, h * .25, 18); fs_(g);
  });
  const legL = leg('L'), legR = leg('R'); legL.position.set(-0.11, legH, 0); legR.position.set(0.11, legH, 0.001); body.add(legL, legR);
  const torso = part(key + 'torso', 0.66, torH, 0.5, 1, (g, w, h) => {
    g.fillStyle = L.top;
    if (L.dress) { g.beginPath(); g.moveTo(w * .25, 14); g.lineTo(w * .75, 14); g.lineTo(w * .95, h - 10); g.lineTo(w * .05, h - 10); g.closePath(); fs_(g); }
    else { rr(g, 10, 14, w - 20, h - 24, 70); fs_(g); g.fillStyle = shade(L.top, .8); g.fillRect(14, h * .68, w - 28, h * .08); }
    g.strokeStyle = shade(L.top, .6); g.lineWidth = 6; g.beginPath(); g.moveTo(w * .5, 22); g.lineTo(w * .5, h * .6); g.stroke();
  });
  torso.position.set(0, legH - 0.04, 0.006); body.add(torso);
  const arm = (side) => part(key + 'arm' + side, 0.19, torH * 0.86, 0.5, 0.08, (g, w, h) => {
    g.fillStyle = L.top; rr(g, w * .14, 8, w * .72, h * .72, 40); fs_(g);
    g.fillStyle = L.skin; ell(g, w * .5, h * .83, w * .3, w * .3); fs_(g);
  });
  const shoulderY = legH - 0.04 + torH * 0.86;
  const armL = arm('L'), armR = arm('R'); armL.position.set(-0.3, shoulderY, 0.009); armR.position.set(0.3, shoulderY, 0.026); body.add(armL, armR);
  const head = new THREE.Group(); head.position.set(0, legH - 0.04 + torH * 0.92, 0.012); body.add(head);
  const headCard = (expr) => part(key + 'head' + expr, 0.62, headH, 0.5, 1, (g, w, h) => {
    if (L.hair_style === 'long') { g.fillStyle = L.hair; rr(g, w * .1, h * .22, w * .8, h * .74, 60); fs_(g); }
    g.fillStyle = L.skin; ell(g, w * .13, h * .63, 30, 40); fs_(g); ell(g, w * .87, h * .63, 30, 40); fs_(g);
    ell(g, w * .5, h * .6, w * .37, h * .36); fs_(g);
    g.fillStyle = 'rgba(235,110,110,.4)'; ell(g, w * .27, h * .72, 26, 16); g.fill(); ell(g, w * .73, h * .72, 26, 16); g.fill();
    if (L.hat === 'none' && L.hair !== 'none') {
      g.fillStyle = L.hair;
      if (L.hair_style === 'bun') { ell(g, w * .5, h * .14, 56, 46); fs_(g); }
      if (L.hair_style === 'curly') { for (let i = 0; i < 7; i++) { ell(g, w * (.2 + i * .1), h * (.3 - Math.sin(i / 6 * Math.PI) * .08), 44, 40); fs_(g); } }
      else { g.beginPath(); g.moveTo(w * .14, h * .52); g.quadraticCurveTo(w * .12, h * .14, w * .5, h * .18); g.quadraticCurveTo(w * .88, h * .14, w * .86, h * .52); g.quadraticCurveTo(w * .7, h * .32, w * .5, h * .36); g.quadraticCurveTo(w * .3, h * .3, w * .14, h * .52); fs_(g); }
    }
    if (L.hat !== 'none') {
      g.fillStyle = L.hat_color;
      if (L.hat === 'helmet') { g.beginPath(); g.moveTo(w * .1, h * .42); g.quadraticCurveTo(w * .5, h * -.08, w * .9, h * .42); g.closePath(); fs_(g); g.fillStyle = shade(L.hat_color, .7); rr(g, w * .06, h * .38, w * .88, h * .08, 16); fs_(g); }
      else if (L.hat === 'wide') { ell(g, w * .5, h * .36, w * .5, h * .07); fs_(g); rr(g, w * .24, h * .1, w * .52, h * .27, 24); fs_(g); }
      else if (L.hat === 'bowler') { g.beginPath(); g.arc(w * .5, h * .34, w * .27, Math.PI, 0); g.closePath(); fs_(g); ell(g, w * .5, h * .35, w * .38, h * .045); fs_(g); }
      else { g.beginPath(); g.moveTo(w * .12, h * .4); g.quadraticCurveTo(w * .5, h * -.08, w * .88, h * .4); g.closePath(); fs_(g); g.fillStyle = shade(L.hat_color, .7); rr(g, w * .1, h * .36, w * .8, h * .09, 18); fs_(g); }
    }
    g.lineWidth = 9; if (expr !== 'happy') { const lift = expr === 'sad' ? -1 : 1; g.beginPath(); g.moveTo(w * .3, h * .5); g.lineTo(w * .41, h * (.48 + .015 * (lift < 0 ? 1 : 0))); g.stroke(); g.beginPath(); g.moveTo(w * .59, h * (.48 + .015 * (lift < 0 ? 1 : 0))); g.lineTo(w * .7, h * .5); g.stroke(); }
    if (L.moustache || old) { g.fillStyle = old ? '#e8e8e8' : L.hair; g.beginPath(); g.ellipse(w * .43, h * .7, 36, 14, 0.2, 0, Math.PI * 2); g.ellipse(w * .57, h * .7, 36, 14, -0.2, 0, Math.PI * 2); fs_(g); }
    if (L.beard) { g.fillStyle = L.hair; g.beginPath(); g.moveTo(w * .2, h * .68); g.quadraticCurveTo(w * .5, h * 1.02, w * .8, h * .68); g.quadraticCurveTo(w * .5, h * .84, w * .2, h * .68); fs_(g); }
    drawMouth(g, w * .5, h * .76, expr, 1);
    if (L.glasses) { g.lineWidth = 6; g.strokeStyle = INK; ell(g, w * .37, h * .6, 34, 30); g.stroke(); ell(g, w * .63, h * .6, 34, 30); g.stroke(); }
    if (expr === 'sad') { tears(g, w * .3, h * .7); }
  });
  const eyesCard = (expr) => part(key + 'eyes' + expr, 0.3, 0.12, 0.5, 0.5, (g, w, h) => drawEyes(g, w, h, expr));
  S.userData = { kind: 'human', body, legL, legR, armL, armR, head, headCard, eyesCard, headH, legH, cur: null, shoulderY };
  setExpr(S, c.expr || 'normal');
  S.scale.setScalar((c.scale || 1) * (kid ? 0.82 : 1));
  return S;
}
function setExpr(S, expr) {
  const u = S.userData; if (u.cur === expr) return; u.cur = expr;
  if (u.kind === 'human') {
    u.head.clear(); u.head.add(u.headCard(expr));
    const e = u.eyesCard(expr); e.position.set(0, u.headH * 0.4, 0.008); e.material.color.set(0xffffff); u.head.add(e); u.eyes = e;
  } else if (u.setExpr) u.setExpr(expr);
}

function buildQuad(c) {     // dog / cat / bear — front view (cute, upright) or side view (walking)
  const kind = c.kind;
  const L = Object.assign(kind === 'dog' ? { fur: '#b8773a', belly: '#f3e6cf', ears: 'floppy', collar: '#d33b3b' } : kind === 'cat' ? { fur: '#e8954a', belly: '#fbe6cf', ears: 'pointy', collar: null } : { fur: '#8b5a33', belly: '#d9a877', ears: 'round', collar: null, hat: null }, c.look || {});
  const key = kind + JSON.stringify(L);
  const S = new THREE.Group(), body = new THREE.Group(); S.add(body);
  const side = (c.view || 'front') === 'side';
  const u = { kind, body, side };
  if (side) {
    const bh = kind === 'bear' ? 0.62 : kind === 'cat' ? 0.36 : 0.46, bw = kind === 'bear' ? 1.05 : kind === 'cat' ? 0.62 : 0.84;
    const legH = kind === 'cat' ? 0.17 : kind === 'bear' ? 0.28 : 0.21;
    const leg = (n) => part(key + 'sleg' + n, 0.17, legH + 0.08, 0.5, 0.05, (g, w, h) => { g.fillStyle = n % 2 ? shade(L.fur, .85) : L.fur; rr(g, w * .1, 4, w * .8, h - 8, 34); fs_(g); });
    const legs = [0, 1, 2, 3].map(leg);
    const lx = [bw * 0.27, bw * 0.17, -bw * 0.22, -bw * 0.32];
    legs.forEach((l, i) => { l.position.set(lx[i], legH, i % 2 ? -0.004 : 0.004); body.add(l); });
    const torso = part(key + 'storso', bw, bh, 0.5, 0.5, (g, w, h) => { g.fillStyle = L.fur; ell(g, w * .5, h * .5, w * .46, h * .42); fs_(g); g.fillStyle = L.belly; ell(g, w * .62, h * .66, w * .2, h * .2); g.fill(); });
    torso.position.set(0, legH + bh * 0.3, 0.006); body.add(torso);
    const tail = part(key + 'tail', 0.36, 0.14, 0.95, 0.5, (g, w, h) => { g.fillStyle = L.fur; rr(g, 6, h * .25, w - 12, h * .5, 30); fs_(g); });
    tail.position.set(-bw * 0.42, legH + bh * 0.5, 0.004); body.add(tail);
    const headW = kind === 'bear' ? 0.62 : 0.56, headHh = kind === 'bear' ? 0.56 : 0.52;
    const headF = (expr) => part(key + 'shead' + expr, headW, headHh, 0.3, 0.6, (g, w, h) => {
      g.fillStyle = L.fur;
      if (L.ears === 'floppy') { ell(g, w * .3, h * .45, w * .12, h * .3, 0.3); fs_(g); }
      if (L.ears === 'pointy') { g.beginPath(); g.moveTo(w * .2, h * .3); g.lineTo(w * .32, h * .02); g.lineTo(w * .45, h * .28); g.closePath(); fs_(g); }
      if (L.ears === 'round') { ell(g, w * .3, h * .18, w * .1, h * .1); fs_(g); }
      ell(g, w * .42, h * .5, w * .3, h * .34); fs_(g);
      g.fillStyle = L.belly; ell(g, w * .72, h * .6, w * .22, h * .17); fs_(g);
      g.fillStyle = INK; ell(g, w * .92, h * .54, w * .06, h * .06); g.fill();
      if (L.ears === 'floppy') { g.fillStyle = shade(L.fur, .8); ell(g, w * .3, h * .5, w * .1, h * .26, 0.3); fs_(g); }
      drawMouthSide(g, w * .78, h * .72, expr);
      g.fillStyle = INK; if (expr === 'happy') { g.lineWidth = 9; g.beginPath(); g.arc(w * .55, h * .44, 14, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); }
      else { ell(g, w * .56, h * .42, 12, expr === 'tired' ? 9 : 16); g.fill(); g.fillStyle = '#fff'; ell(g, w * .58, h * .37, 4, 4); g.fill(); }
      if (expr === 'sad' || expr === 'tired') { g.lineWidth = 7; g.beginPath(); g.moveTo(w * .48, h * .3); g.lineTo(w * .64, h * .34); g.stroke(); }
      if (L.collar) { g.fillStyle = L.collar; rr(g, w * .14, h * .8, w * .3, h * .1, 8); fs_(g); }
    });
    const head = new THREE.Group(); head.position.set(bw * 0.34, legH + bh * 0.62, 0.012); body.add(head);
    u.setExpr = (e) => { head.clear(); head.add(headF(e)); };
    Object.assign(u, { legs, tail, head, legH, bw });
  } else {
    const legs = part(key + 'legs', 0.5, 0.22, 0.5, 1, (g, w, h) => { g.fillStyle = L.fur; rr(g, w * .12, 6, w * .32, h - 14, 40); fs_(g); rr(g, w * .56, 6, w * .32, h - 14, 40); fs_(g); });
    body.add(legs);
    const torso = part(key + 'torso', 0.62, 0.52, 0.5, 1, (g, w, h) => { g.fillStyle = L.fur; ell(g, w * .5, h * .55, w * .44, h * .44); fs_(g); g.fillStyle = L.belly; ell(g, w * .5, h * .62, w * .26, h * .3); fs_(g); if (L.collar) { g.fillStyle = L.collar; rr(g, w * .3, h * .08, w * .4, h * .1, 10); fs_(g); } });
    torso.position.set(0, 0.16, 0.006); body.add(torso);
    const paw = (s) => part(key + 'paw' + s, 0.17, 0.34, 0.5, 0.12, (g, w, h) => { g.fillStyle = L.fur; rr(g, w * .12, 8, w * .76, h - 16, 40); fs_(g); });
    const armL = paw('L'), armR = paw('R'); armL.position.set(-0.26, 0.56, 0.009); armL.rotation.z = -0.35; armR.position.set(0.26, 0.56, 0.026); armR.rotation.z = 0.3; body.add(armL, armR);
    const tail = part(key + 'ftail', 0.3, 0.14, 0.05, 0.5, (g, w, h) => { g.fillStyle = L.fur; rr(g, 6, h * .25, w - 12, h * .5, 30); fs_(g); });
    tail.position.set(0.22, 0.25, -0.004); if (kind !== 'bear') body.add(tail);
    const headF = (expr) => part(key + 'head' + expr, 0.66, 0.62, 0.5, 1, (g, w, h) => {
      g.fillStyle = L.fur;
      if (L.ears === 'round') { ell(g, w * .19, h * .3, 50, 50); fs_(g); ell(g, w * .81, h * .3, 50, 50); fs_(g); g.fillStyle = L.belly; ell(g, w * .19, h * .3, 25, 25); g.fill(); ell(g, w * .81, h * .3, 25, 25); g.fill(); }
      if (L.ears === 'pointy') { for (const s of [-1, 1]) { g.beginPath(); g.moveTo(w * (.5 + s * .38), h * .45); g.lineTo(w * (.5 + s * .33), h * .05); g.lineTo(w * (.5 + s * .12), h * .32); g.closePath(); g.fillStyle = L.fur; fs_(g); } }
      g.fillStyle = L.fur; ell(g, w * .5, h * .6, w * .4, h * .36); fs_(g);
      if (L.ears === 'floppy') { g.fillStyle = shade(L.fur, .78); for (const s of [-1, 1]) { ell(g, w * (.5 + s * .38), h * .58, w * .1, h * .24, s * -0.25); fs_(g); } }
      g.fillStyle = L.belly; ell(g, w * .5, h * .76, w * .18, h * .14); fs_(g);
      g.fillStyle = INK; ell(g, w * .5, h * .7, 22, 15); g.fill();
      drawMouth(g, w * .5, h * .8, expr, 0.7);
      g.fillStyle = 'rgba(240,120,120,.45)'; ell(g, w * .24, h * .72, 24, 14); g.fill(); ell(g, w * .76, h * .72, 24, 14); g.fill();
      if (kind === 'cat') { g.lineWidth = 4; for (const s of [-1, 1]) for (const k of [-1, 0, 1]) { g.beginPath(); g.moveTo(w * (.5 + s * .16), h * (.76 + k * .03)); g.lineTo(w * (.5 + s * .42), h * (.73 + k * .05)); g.stroke(); } }
      if (expr === 'sad') tears(g, w * .3, h * .66);
      if (L.hat === 'cap') { g.save(); g.translate(w * .55, h * .24); g.rotate(0.18); g.lineWidth = LW; g.fillStyle = '#5e6438'; g.beginPath(); g.moveTo(-w * .27, h * .06); g.quadraticCurveTo(0, -h * .2, w * .27, h * .06); g.closePath(); fs_(g); g.fillStyle = '#3f4325'; rr(g, -w * .3, h * .03, w * .6, h * .07, 14); fs_(g); g.restore(); }
    });
    const head = new THREE.Group(); head.position.set(0, 0.6, 0.012); body.add(head);
    u.setExpr = (e) => { head.clear(); head.add(headF(e)); const ey = part(key + 'eyes' + e, 0.3, 0.12, 0.5, 0.5, (g, w, h) => drawEyes(g, w, h, e, [.2, .8])); ey.position.set(0, 0.62 * 0.47, 0.008); ey.material.color.set(0xffffff); head.add(ey); u.eyes = ey; };
    Object.assign(u, { armL, armR, tail, head });
    if (kind === 'dog' || kind === 'cat') S.scale.setScalar(0.8);
  }
  S.userData = u; setExpr(S, c.expr || 'normal');
  S.scale.multiplyScalar(c.scale || 1);
  return S;
}
function drawMouthSide(g, x, y, expr) { g.lineWidth = 7; g.strokeStyle = INK; if (expr === 'happy') { g.fillStyle = '#c24a4a'; g.beginPath(); g.arc(x, y, 14, 0, Math.PI); g.closePath(); fs_(g); g.fillStyle = '#ff7a8a'; ell(g, x, y + 16, 8, 10); fs_(g); } else { g.beginPath(); g.moveTo(x - 18, y); g.quadraticCurveTo(x, y + (expr === 'sad' || expr === 'tired' ? -6 : 8), x + 16, y); g.stroke(); } }

function buildChar(c) { return c.kind === 'human' ? buildHuman(c) : buildQuad(c); }

// ------------------------------------------------------------------ poses (lt = seconds into the shot)
function animate(ch, c, lt, t) {
  const u = ch.userData; const pose = (c.at && lt >= c.at) ? (c.to_pose || c.pose) : (c.pose || 'idle');
  const expr = (c.at && lt >= c.at && c.to_expr) ? c.to_expr : (c.expr || 'normal'); setExpr(ch, expr);
  const ph = (c.phase || 0) + t; const walking = pose === 'walk' || pose === 'run' || pose === 'limp';
  const fr = pose === 'run' ? 11 : pose === 'limp' ? 4.5 : 6.5;
  u.body.position.y = 0; u.body.rotation.z = 0; u.body.scale.set(1, 1 + 0.012 * Math.sin(ph * 3.1), 1);
  if (u.kind === 'human') {
    let aL = -0.06, aR = 0.06, lL = 0, lR = 0, hz = 0.03 * Math.sin(ph * 1.7);
    if (walking) { const s = Math.sin(ph * fr); lL = s * 0.45; lR = -s * 0.45; aL = -s * 0.5; aR = s * 0.5; u.body.position.y = Math.abs(Math.cos(ph * fr)) * (pose === 'run' ? 0.06 : 0.03); if (pose === 'limp') u.body.rotation.z = 0.06 * Math.sin(ph * fr); }
    if (pose === 'wave') { aR = 2.6 + 0.35 * Math.sin(ph * 9); }
    if (pose === 'salute') { aR = lerp(0.06, 3.3, ease(lt / 0.35)); }
    if (pose === 'cheer' || pose === 'jump') { aL = -2.7 + 0.2 * Math.sin(ph * 10); aR = 2.7 - 0.2 * Math.sin(ph * 10); }
    if (pose === 'jump') u.body.position.y = Math.abs(Math.sin(ph * 5)) * 0.25;
    if (pose === 'point') { aR = 1.7; }
    if (pose === 'hug' || pose === 'reach') { aL = -1.3; aR = 1.3; }
    if (pose === 'sad') { aL = -0.02; aR = 0.02; hz = 0; u.head.rotation.x = 0; u.head.position.y = u.legH - 0.04 + 0.58 * 0.92 - 0.04; u.body.scale.y = 0.98; }
    if (pose === 'shock') { aL = -2.2; aR = 2.2; u.body.position.y = lt < 0.2 ? Math.sin(lt / 0.2 * Math.PI) * 0.12 : 0; }
    if (pose === 'sit') u.body.position.y = -0.22;
    u.armL.rotation.z = aL; u.armR.rotation.z = aR; u.legL.rotation.z = lL; u.legR.rotation.z = lR; u.head.rotation.z = hz;
    if (u.eyes && !['happy', 'shock'].includes(u.cur)) u.eyes.scale.y = (Math.abs(((ph + (c.phase || 0) * 1.7) % 3.7) - 1.9) < 0.06) ? 0.12 : 1;
  } else if (u.side) {
    if (walking) { const s = Math.sin(ph * fr); u.legs.forEach((l, i) => { l.rotation.z = (i % 2 ? -1 : 1) * (i < 2 ? 1 : -1) * s * (pose === 'run' ? 0.7 : 0.45); }); u.body.position.y = Math.abs(Math.cos(ph * fr)) * 0.03; if (pose === 'limp') u.body.position.y = Math.max(0, Math.sin(ph * fr)) * 0.05 - 0.02; }
    else u.legs.forEach((l) => { l.rotation.z = 0; });
    u.tail.rotation.z = (pose === 'sad' || pose === 'limp') ? -0.5 : 0.35 + 0.35 * Math.sin(ph * (pose === 'happy' || pose === 'jump' ? 22 : 9));
    u.head.rotation.z = pose === 'sad' || pose === 'limp' ? -0.18 : 0.04 * Math.sin(ph * 2);
    if (pose === 'jump') u.body.position.y = Math.abs(Math.sin(ph * 6)) * 0.22;
    if (pose === 'sit') { u.body.rotation.z = 0.35; }
  } else {
    const hop = pose === 'jump' || pose === 'happy' ? Math.abs(Math.sin(ph * 6)) * 0.12 : 0; u.body.position.y = hop;
    u.armR.rotation.z = pose === 'wave' ? 2.6 + 0.35 * Math.sin(ph * 9) : pose === 'salute' ? lerp(0.3, 3.45, ease(lt / 0.25)) : pose === 'cheer' ? 2.6 : 0.3;
    u.armL.rotation.z = pose === 'cheer' ? -2.6 : -0.35;
    u.tail.rotation.z = 0.4 * Math.sin(ph * (pose === 'happy' || pose === 'jump' ? 22 : 8));
    u.head.rotation.z = pose === 'sad' ? -0.12 : 0.03 * Math.sin(ph * 2.3);
    if (u.eyes && !['happy', 'shock'].includes(u.cur)) u.eyes.scale.y = (Math.abs(((ph + 0.8) % 4.1) - 2.0) < 0.06) ? 0.12 : 1;
  }
}

// ------------------------------------------------------------------ weather / particles
function makeParticles(n, size, color, area) {
  const geo = new THREE.BufferGeometry(); const p = new Float32Array(n * 3); const base = [];
  for (let i = 0; i < n; i++) { base.push([(rnd() - .5) * area[0], rnd() * area[1], 3 - rnd() * area[2], rnd()]); }
  geo.setAttribute('position', new THREE.BufferAttribute(p, 3));
  const pts = new THREE.Points(geo, new THREE.PointsMaterial({ color: col(color), size, transparent: true, opacity: 0.9, depthWrite: false, blending: color === '#ffffff' ? THREE.NormalBlending : THREE.AdditiveBlending }));
  pts.userData.base = base; pts.frustumCulled = false; scene.add(pts); return pts;
}
const FX = {
  snow: makeParticles(1600, 0.045, '#ffffff', [16, 7, 18]),
  dust: makeParticles(260, 0.02, '#ffd9a0', [10, 3, 9]),
  fireflies: makeParticles(160, 0.05, '#fff08a', [12, 3, 12]),
  rain: makeParticles(1400, 0.03, '#b8cff0', [16, 7, 18]),
};
function updateFX(active, t, center) {
  for (const [k, pts] of Object.entries(FX)) {
    pts.visible = active.includes(k); if (!pts.visible) continue;
    const p = pts.geometry.attributes.position, b = pts.userData.base;
    for (let i = 0; i < b.length; i++) {
      const [x, y, z, r] = b[i]; let X = x, Y = y, Z = z;
      if (k === 'snow') { Y = (y - t * (0.5 + r * 0.6)) % 7; if (Y < 0) Y += 7; X = x + Math.sin(t * 0.8 + r * 9) * 0.3; }
      if (k === 'rain') { Y = (y - t * 9) % 7; if (Y < 0) Y += 7; }
      if (k === 'dust') { X = x + 0.15 * Math.sin(t * 0.6 + i); Y = y + ((t * 0.08 + r * 0.6) % 0.6); }
      if (k === 'fireflies') { X = x + 0.3 * Math.sin(t * 0.9 + i); Y = 0.3 + y * 0.6 + 0.2 * Math.sin(t * 1.3 + i * 2); }
      p.setXYZ(i, X + center.x, Y, Z + center.z);
    }
    p.needsUpdate = true;
  }
}

// ------------------------------------------------------------------ shots
const setGroups = {};
function showSet(name) { for (const [k, g] of Object.entries(setGroups)) g.visible = k === name; if (!setGroups[name]) { seed = 7 + name.length * 13; setGroups[name] = (SETS[name] || SETS.park)(); scene.add(setGroups[name]); } setGroups[name].visible = true; }
let curShot = -1, actors = [], propsGroup = null;
function enterShot(i) {
  curShot = i; const s = SPEC.shots[i];
  showSet(s.set || 'park'); applyTime(s.time || (['home', 'classroom', 'studio', 'prison'].includes(s.set) ? 'indoor' : ['space', 'deepspace'].includes(s.set) ? 'space' : 'day'));
  if (s.set === 'studio') { setGroups.studio.userData.bgMat.color.set(s.bg || '#f2b33d'); sky.visible = false; scene.fog.color.set(s.bg || '#f2b33d'); } else sky.visible = true;
  for (const a of actors) scene.remove(a.obj); actors = [];
  if (propsGroup) scene.remove(propsGroup); propsGroup = new THREE.Group(); scene.add(propsGroup);
  for (const p of s.props || []) propsGroup.add(propMesh(p));
  for (const c of s.chars || []) { const o = buildChar(c); o.position.set(c.x || 0, 0, c.z || 0); scene.add(o); actors.push({ obj: o, c }); }
}
function charPos(a, lt, dur) {
  const c = a.c; const k = c.walk_to ? ease(lt / dur * (c.walk_speed || 1)) : 0;
  const k2 = c.walk_to && (c.pose === 'walk' || c.pose === 'run' || c.pose === 'limp') ? clamp(lt / dur) : k;
  return c.walk_to ? V([lerp(c.x || 0, c.walk_to[0], k2), 0, lerp(c.z || 0, c.walk_to[1], k2)]) : V([c.x || 0, 0, c.z || 0]);
}
function targetOf(spec, lt, dur) {
  const cam = spec.cam || {};
  if (typeof cam.target === 'string') { const a = actors.find((a) => a.c.id === cam.target); if (a) { const p = charPos(a, lt, dur); p.y = cam.target_y ?? 0.75; return p; } }
  if (Array.isArray(cam.target)) return V(cam.target);
  if (actors[0]) { const p = charPos(actors[0], lt, dur); p.y = 0.75; return p; }
  return V([0, 0.8, 0]);
}
function setCamera(s, lt, dur) {
  const cam = s.cam || {}; const u = clamp(lt / dur); const k = ease(u);
  const T = targetOf(s, lt, dur); let d = cam.dist || 3.4, h = cam.height ?? 1.0, a = cam.angle || 0; const amt = cam.amount || 1;
  switch (cam.move || 'push') {
    case 'push': d *= lerp(1, 1 - 0.22 * amt, k); break;
    case 'pull': d *= lerp(1 - 0.22 * amt, 1, k); break;
    case 'orbit': a += lerp(-0.4, 0.4, k) * amt; break;
    case 'orbit_left': a += lerp(0.4, -0.4, k) * amt; break;
    case 'rise': h += lerp(-0.4, 0.8, k) * amt; break;
    case 'drop': h += lerp(0.8, -0.3, k) * amt; break;
    case 'pan_left': T.x += lerp(0.8, -0.8, k) * amt; break;
    case 'pan_right': T.x += lerp(-0.8, 0.8, k) * amt; break;
    case 'punch': d *= lerp(1.45, 1, spring(lt / 0.55)); break;
    case 'reveal': d *= lerp(0.45, 1, ease(u * 1.1)); h += lerp(-0.2, 0.5, k); break;
    case 'static': default: break;
  }
  const pos = V([T.x + Math.sin(a) * d, h, T.z + Math.cos(a) * d]);
  const look = V([T.x, cam.look_y ?? T.y, T.z]);
  pos.x += 0.02 * Math.sin(lt * 0.9); pos.y += 0.015 * Math.sin(lt * 0.7 + 1);
  if (cam.shake_at != null && lt > cam.shake_at) { const ts = lt - cam.shake_at, amp = 0.035 * (cam.shake || 1) * Math.exp(-ts * 9); const sv = V([amp * Math.sin(ts * 70), amp * 0.7 * Math.sin(ts * 53 + 1), 0]); pos.add(sv); look.add(sv); }
  camera.fov = cam.lens || 34; camera.updateProjectionMatrix(); camera.position.copy(pos); camera.lookAt(look);
  bokeh.uniforms.focus.value = pos.distanceTo(T); bokeh.uniforms.aperture.value = cam.blur ?? (d < 3 ? 0.0045 : 0.003);
  sun.target.position.copy(T); sun.position.copy(T).add(V(TIMES[s.time || 'day']?.sunPos || [8, 12, 6]).normalize().multiplyScalar(18));
  return T;
}

const capEl = document.getElementById('cap'), flashEl = document.getElementById('flash'), dipEl = document.getElementById('dip'), locEl = document.getElementById('loc'), heroEl = document.getElementById('hero');
window.renderAt = (t) => {
  let i = SPEC.shots.findIndex((s) => t >= s.start && t < s.end); if (i < 0) i = t < SPEC.shots[0].start ? 0 : SPEC.shots.length - 1;
  if (i !== curShot) enterShot(i);
  const s = SPEC.shots[i], lt = t - s.start, dur = s.end - s.start;
  const T = setCamera(s, lt, dur);
  for (const a of actors) {
    const p = charPos(a, lt, dur); a.obj.position.copy(p);
    a.obj.rotation.y = Math.atan2(camera.position.x - p.x, camera.position.z - p.z);
    if (a.obj.userData.side) { const dir = a.c.walk_to ? Math.sign((a.c.walk_to[0] - (a.c.x || 0)) || 1) : (a.c.face === 'left' ? -1 : 1); const right = V([1, 0, 0]).applyAxisAngle(V([0, 1, 0]), a.obj.rotation.y); a.obj.scale.x = Math.abs(a.obj.scale.x) * (dir * (right.x >= 0 ? 1 : -1)); }
    animate(a.obj, a.c, lt, t);
  }
  if (s.time_to) applyTime(lt >= (s.time_at || 0) ? s.time_to : s.time || 'day');      // light change inside a shot ("lights out")
  if (propsGroup) for (const o of propsGroup.children) { if (o.userData.tick) o.userData.tick(lt, t, dur); if (o.userData.bb) o.quaternion.copy(camera.quaternion); }
  if (propsGroup) propsGroup.traverse((o) => { if (o.userData.flame) o.scale.set(1 + 0.1 * Math.sin(t * 13), 1 + 0.15 * Math.sin(t * 9), 1); });
  updateFX(s.fx || (s.set === 'snow' ? ['snow'] : []), t, T);
  grade.uniforms.time.value = t;
  let html = ''; for (const [st, c] of SPEC.captions || []) if (t >= st) html = c; capEl.innerHTML = html;
  // transitions INTO this shot: flash (white pop) or black (dip through black)
  let fl = 0, dp = 0;
  if (s.trans === 'flash') fl = Math.max(0, 0.85 - lt * 6);
  if (s.trans === 'black') dp = Math.max(0, 1 - lt / 0.22);
  const nxt = SPEC.shots[i + 1]; if (nxt && nxt.trans === 'black') dp = Math.max(dp, clamp(1 - (s.end - t) / 0.16));
  flashEl.style.opacity = String(fl); dipEl.style.opacity = String(dp);
  // location title (types on) + big hero word (pops)
  const lc = SPEC.location; if (lc && t >= lc.start && t < lc.end) { const n = Math.min(lc.text.length, Math.floor((t - lc.start) * 16)); locEl.textContent = lc.text.slice(0, n); locEl.style.opacity = String(clamp((lc.end - t) / 0.25)); } else locEl.textContent = '';
  heroEl.textContent = ''; for (const hw of SPEC.hero || []) if (t >= hw.start && t < hw.end) { heroEl.textContent = hw.text; const k = clamp((t - hw.start) / 0.18); heroEl.style.transform = `scale(${lerp(1.5, 1, spring(k))})`; heroEl.style.opacity = String(clamp((hw.end - t) / 0.2)); }
  composer.render();
};
const params = new URLSearchParams(location.search);
window.ready = document.fonts.load('700 58px Cap').then(() => { window.renderAt(Number(params.get('t') || 0)); return true; });
