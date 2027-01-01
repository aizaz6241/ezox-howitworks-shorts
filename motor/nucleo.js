// NÚCLEO: cada quadro final é a média de N subquadros. Em cada um mudam um pouco a lente, o pixel, o tempo e a luz.
// Disso saem, sem filtro nenhum: foco raso, borrão de movimento de tudo, sombra suave, luz de céu com oclusão, reflexo borrado e serrilhado zero.
import * as THREE from 'three';
export { THREE };
export const halton = (i, b) => { let f = 1, r = 0; while (i > 0) { f /= b; r += f * (i % b); i = Math.floor(i / b); } return r; };
// uniforms que todo material enxerga
export const COMUM = { uT: { value: 0 }, uSem: { value: 0 }, uAmb: { value: 0.35 }, uEnvG: { value: 1 }, uRes: { value: new THREE.Vector2() } };
const VQ = 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }';
const tela = (frag, u, extra = {}) => new THREE.ShaderMaterial({ vertexShader: VQ, fragmentShader: frag, uniforms: u, depthTest: false, depthWrite: false, ...extra });

export class Motor {
  constructor({ canvas, W, H }) {
    this.W = W; this.H = H;
    const r = this.r = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
    r.setPixelRatio(1); r.setSize(W, H, false); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap;
    r.toneMapping = THREE.NoToneMapping; r.outputColorSpace = THREE.LinearSRGBColorSpace; r.autoClear = false; r.info.autoReset = false;
    r.getContext().getExtension('EXT_float_blend'); COMUM.uRes.value.set(W, H);
    const rt = (w, h, type, depth) => new THREE.WebGLRenderTarget(w, h, { type, depthBuffer: depth, magFilter: THREE.LinearFilter, minFilter: THREE.LinearFilter });
    this.rtCena = rt(W, H, THREE.HalfFloatType, true); this.rtAc = rt(W, H, THREE.FloatType, false);
    this.rtEsp = rt(W >> 1, H >> 1, THREE.HalfFloatType, true);
    this.bl = [1, 2, 3, 4, 5, 6].map(k => [rt(W >> k, H >> k, THREE.HalfFloatType, false), rt(W >> k, H >> k, THREE.HalfFloatType, false)]);
    this.cam = new THREE.PerspectiveCamera(30, W / H, 0.05, 200); this.camEsp = new THREE.PerspectiveCamera(); this.texEsp = new THREE.Matrix4();
    this.qc = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); this.qs = new THREE.Scene(); this.qm = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); this.qm.frustumCulled = false; this.qs.add(this.qm);
    this.mSoma = tela(`varying vec2 vUv; uniform sampler2D t; uniform float w; void main(){ vec3 c=texture2D(t,vUv).rgb; if(!(c.r<1e5)) c=vec3(0.); c=min(max(c,0.),vec3(18.)); gl_FragColor=vec4(c*w,1.); }`,
      { t: { value: null }, w: { value: 1 } }, { blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendEquation: THREE.AddEquation, transparent: true });
    this.mDesce = tela(`varying vec2 vUv; uniform sampler2D t; uniform vec2 px; uniform float lim; void main(){ vec3 s=vec3(0.); for(int i=-1;i<=2;i++)for(int j=-1;j<=2;j++){ vec3 c=texture2D(t,vUv+(vec2(i,j)-.5)*px).rgb; float l=max(c.r,max(c.g,c.b)); s+=c*(lim>0.?smoothstep(lim,lim*2.5,l):1.);} gl_FragColor=vec4(s/16.,1.); }`, { t: { value: null }, px: { value: new THREE.Vector2() }, lim: { value: 0 } });
    this.mBorra = tela(`varying vec2 vUv; uniform sampler2D t; uniform vec2 d; void main(){ vec3 s=texture2D(t,vUv).rgb*.2; float w=.2; for(int i=1;i<6;i++){ float k=exp(-float(i*i)/9.)*.2; s+=(texture2D(t,vUv+d*float(i)).rgb+texture2D(t,vUv-d*float(i)).rgb)*k; w+=2.*k;} gl_FragColor=vec4(s/w,1.); }`, { t: { value: null }, d: { value: new THREE.Vector2() } });
    const u = { t: { value: null }, exp: { value: 1 }, brilho: { value: .06 }, vin: { value: .32 }, grao: { value: .012 }, tinta: { value: new THREE.Color(1, 1, 1) }, sat: { value: 1.04 }, contr: { value: 0 }, frio: { value: new THREE.Vector3() }, quente: { value: new THREE.Vector3() }, aber: { value: 0 }, uT: COMUM.uT };
    for (let k = 0; k < 6; k++) u['b' + k] = { value: null };
    this.mFim = tela(`varying vec2 vUv; uniform sampler2D t,b0,b1,b2,b3,b4,b5; uniform float exp_,exp,brilho,vin,grao,sat,uT,contr,aber; uniform vec3 tinta,frio,quente;
      float h(vec2 p){ p=fract(p*vec2(443.897,441.423)); p+=dot(p,p.yx+19.19); return fract((p.x+p.y)*p.x); }
      vec3 filme(vec3 x){ x*=.62; return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.); }
      void main(){ vec2 da=(vUv-.5)*dot(vUv-.5,vUv-.5)*aber; vec3 c=vec3(texture2D(t,vUv+da).r,texture2D(t,vUv).g,texture2D(t,vUv-da).b); vec3 b=texture2D(b0,vUv).rgb*.9+texture2D(b1,vUv).rgb+texture2D(b2,vUv).rgb+texture2D(b3,vUv).rgb+texture2D(b4,vUv).rgb+texture2D(b5,vUv).rgb;
        c+=b*brilho; vec2 q=vUv-.5; c*=1.-vin*smoothstep(.12,.75,dot(q,q)*1.9); c*=exp*tinta; c=filme(c); float l=dot(c,vec3(.2126,.7152,.0722)); c=max(mix(vec3(l),c,sat),0.); vec3 g=sqrt(c); g=mix(g,g*g*(3.-2.*g),contr); l=dot(g,vec3(.2126,.7152,.0722)); g+=frio*(1.-smoothstep(0.,.45,l))*smoothstep(0.,.06,l)+quente*smoothstep(.45,1.,l); c=max(g*g,0.);
        c=mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c)); c+=(h(vUv*917.+fract(uT*7.13))-.5)*grao*2.; c=c*.985+vec3(.012,.009,.008); gl_FragColor=vec4(c,1.); }`.replace('exp_,', ''), u);
    this.pm = new THREE.PMREMGenerator(r);
  }
  passe(mat, alvo, limpa = true) { this.qm.material = mat; this.r.setRenderTarget(alvo); if (limpa) this.r.clear(); this.r.render(this.qs, this.qc); }
  // pose: { p, a, fov, roll (graus), foco (distância; padrão = até o alvo), ab (raio da abertura, em unidades da cena) }
  armaCamera(k, lx, ly, jx, jy) {
    const c = this.cam; c.fov = k.fov; c.aspect = this.W / this.H; c.near = k.perto ?? .05; c.far = k.longe ?? 200; c.updateProjectionMatrix();
    const P = new THREE.Vector3(...k.p), A = new THREE.Vector3(...k.a), d = k.foco ?? P.distanceTo(A);
    c.up.set(0, 1, 0); if (k.cima) c.up.set(...k.cima); c.position.copy(P); c.lookAt(A); c.rotateZ((k.roll ?? 0) * Math.PI / 180); c.updateMatrixWorld();
    const ab = k.ab ?? 0, e = c.projectionMatrix.elements, dx = lx * ab, dy = ly * ab;
    c.position.addScaledVector(new THREE.Vector3().setFromMatrixColumn(c.matrixWorld, 0), dx).addScaledVector(new THREE.Vector3().setFromMatrixColumn(c.matrixWorld, 1), dy);
    e[8] += -e[0] * dx / d - 2 * jx / this.W; e[9] += -e[5] * dy / d - 2 * jy / this.H; c.projectionMatrixInverse.copy(c.projectionMatrix).invert(); c.updateMatrixWorld();
  }
  armaEspelho(y, tx, tz) {   // câmera refletida no plano horizontal y, com o plano inclinado de leve para borrar o reflexo
    const c = this.cam, v = this.camEsp, n = new THREE.Vector3(tx, 1, tz).normalize(), o = new THREE.Vector3(0, y, 0);
    const refl = p => p.clone().sub(o).addScaledVector(n, -2 * p.clone().sub(o).dot(n)).add(o), dir = d => d.clone().addScaledVector(n, -2 * d.dot(n));
    const m = c.matrixWorld, X = new THREE.Vector3().setFromMatrixColumn(m, 0), Y = new THREE.Vector3().setFromMatrixColumn(m, 1), Z = new THREE.Vector3().setFromMatrixColumn(m, 2), p = refl(c.getWorldPosition(new THREE.Vector3()));
    v.matrixAutoUpdate = false; v.matrixWorldAutoUpdate = false; v.matrixWorld.makeBasis(dir(X).negate(), dir(Y), dir(Z)).setPosition(p); v.matrixWorldInverse.copy(v.matrixWorld).invert();
    v.projectionMatrix.copy(c.projectionMatrix); v.projectionMatrix.elements[8] *= -1; v.projectionMatrixInverse.copy(v.projectionMatrix).invert();
    this.texEsp.set(-.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1);
    this.texEsp.identity().set(.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1).multiply(v.projectionMatrix).multiply(v.matrixWorldInverse);
  }
  // filme.quadro(t) devolve { cena, camera, sol, ceu, look, espelho } já no estado do tempo t
  desenha(filme, t, { N = 16, fps = 60, obturador = .5 } = {}) {
    const r = this.r; let q; r.info.reset(); r.setRenderTarget(this.rtAc); r.setClearColor(0, 0); r.clear();
    for (let i = 0; i < N; i++) {
      const a = halton(i + 1, 2), b = halton(i + 1, 3), g = halton(i + 1, 5), h = halton(i + 1, 7), s = ((i * 7) % N + .5) / N;
      const ts = t + (s - .5) * obturador / fps; COMUM.uT.value = ts; COMUM.uSem.value = i + 1; q = filme.quadro(ts, ((i * 5) % N + .5) / N);
      const R = Math.sqrt(a), an = b * Math.PI * 2;
      { const c = q.camera, k = c.respiro ?? 1, D = Math.hypot(c.p[0] - c.a[0], c.p[1] - c.a[1], c.p[2] - c.a[2]) * k; q = { ...q, camera: { ...c, p: [c.p[0] + D * .011 * Math.sin(ts * 1.55 + .4), c.p[1] + D * .008 * Math.sin(ts * 2.05 + 1.7), c.p[2] + D * .006 * Math.sin(ts * 1.2)] } };
        // tranco: [[segundo, força]]. A lente treme na pancada e morre em ~0,3 s
        this.abalo = 0; for (const [t0, f] of q.tranco ?? []) { const e = ts - t0; if (e <= 0 || e > .7) continue; const m = f * Math.exp(-e * 9.5), K = q.camera, dx = D * .0035 * m * Math.sin(e * 91), dy = D * .0075 * m * Math.sin(e * 74 + .4); this.abalo += m; K.p = [K.p[0] + dx, K.p[1] + dy, K.p[2]]; K.a = [K.a[0] + dx * 1.3, K.a[1] + dy * 1.3, K.a[2]]; K.roll = (K.roll ?? 0) + .35 * m * Math.sin(e * 63); } }   // a câmera nunca para: respira em volta do alvo
      this.armaCamera(q.camera, R * Math.cos(an), R * Math.sin(an), g - .5, h - .5);
      const luz = (L, c, u1, u2, hemi) => { if (!L || !c) return; const d = new THREE.Vector3();
        if (hemi) { const z = Math.sqrt(1 - u1 * .96), rr = Math.sqrt(1 - z * z), f = u2 * Math.PI * 2; d.set(rr * Math.cos(f), z, rr * Math.sin(f)); if (c.dir) d.add(new THREE.Vector3(...c.dir)).normalize(); }
        else { d.set(...c.dir).normalize(); const x = new THREE.Vector3(0, 1, .01).cross(d).normalize(), y = d.clone().cross(x), rr = Math.sqrt(u1) * (c.disco ?? .02), f = u2 * Math.PI * 2; d.addScaledVector(x, rr * Math.cos(f)).addScaledVector(y, rr * Math.sin(f)).normalize(); }
        const o = c.centro ?? [0, 0, 0]; L.target.position.set(...o); L.position.set(...o).addScaledVector(d, c.dist ?? 40); L.color.set(c.cor ?? '#fff'); L.intensity = c.forca; const S = L.shadow.camera, e = c.raio ?? 10;
        if (S.right !== e) { S.left = S.bottom = -e; S.right = S.top = e; S.near = .5; S.far = (c.dist ?? 40) * 2; S.updateProjectionMatrix(); } L.updateMatrixWorld(); L.target.updateMatrixWorld(); };
      luz(q.cena.userData.sol, q.sol, h, a, false); luz(q.cena.userData.ceu, q.ceu, b, g, true); COMUM.uAmb.value = q.amb ?? .3; COMUM.uEnvG.value = q.env ?? 1;
      if (q.espelho) { const e = q.espelho; const k = e.rug ?? .01, f = h * 6.283, z = Math.sqrt(-2 * Math.log(1 - a * .98)) * k * .6; this.armaEspelho(e.y, Math.cos(f) * z, Math.sin(f) * z);
        const alvo = e.objeto; alvo.visible = false; r.clippingPlanes = [new THREE.Plane(new THREE.Vector3(0, 1, 0), -e.y + .001)]; r.setRenderTarget(this.rtEsp); r.setClearColor(q.look?.fundo ?? 0, 1); r.clear(); r.render(q.cena, this.camEsp); r.clippingPlanes = []; alvo.visible = true;
        e.uniforms.tEsp.value = this.rtEsp.texture; e.uniforms.mEsp.value.copy(this.texEsp); }
      r.setRenderTarget(this.rtCena); r.setClearColor(q.look?.fundo ?? 0, 1); r.clear(); r.render(q.cena, this.cam);
      this.mSoma.uniforms.t.value = this.rtCena.texture; this.mSoma.uniforms.w.value = 1 / N; this.passe(this.mSoma, this.rtAc, false);
    }
    let src = this.rtAc; this.bl.forEach(([A, B], k) => { const u = this.mDesce.uniforms; u.t.value = src.texture; u.px.value.set(1 / src.width, 1 / src.height); u.lim.value = k ? 0 : (q.look?.limiar ?? 1.1); this.passe(this.mDesce, A);
      const v = this.mBorra.uniforms; v.t.value = A.texture; v.d.value.set(1 / A.width, 0); this.passe(this.mBorra, B); v.t.value = B.texture; v.d.value.set(0, 1 / A.height); this.passe(this.mBorra, A); src = A; });
    const u = this.mFim.uniforms, L = q.look ?? {}; COMUM.uT.value = t; u.t.value = this.rtAc.texture; this.bl.forEach((x, k) => u['b' + k].value = x[0].texture);
    u.exp.value = L.exp ?? 1; u.brilho.value = L.brilho ?? .05; u.vin.value = L.vin ?? .32; u.grao.value = L.grao ?? .01; u.tinta.value.set(...(L.tinta ?? [1, 1, 1])); u.sat.value = L.sat ?? 1.10; u.contr.value = L.contraste ?? .26; u.frio.value.set(...(L.frio ?? [-.003, 0, .014])); u.quente.value.set(...(L.quente ?? [.012, .003, -.012])); u.aber.value = (L.aber ?? .010) + Math.min(1.5, this.abalo ?? 0) * .012;
    this.passe(this.mFim, null);
  }
  // Ambiente de estúdio: caixas de luz [azimute, elevação, meia-largura, meia-altura (graus), cor linear, borda]. Azimute 0 = lado da câmera (+z).
  ambiente(caixas, fundo) {
    const w = 1024, h = 512, d = new Float32Array(w * h * 4), G = Math.PI / 180, ss = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const el = ((j + .5) / h - .5) * 180, az = (((i + .5) / w) * 360 - 180), c = fundo(az, el);
      for (const [a, e, mw, mh, cor, bd = 4] of caixas) { let da = ((az - a + 540) % 360) - 180; da *= Math.cos(Math.min(80, Math.abs(el)) * G) ** .5; const k = (1 - ss(mw - bd, mw + bd, Math.abs(da))) * (1 - ss(mh - bd, mh + bd, Math.abs(el - e))); c[0] += cor[0] * k; c[1] += cor[1] * k; c[2] += cor[2] * k; }
      const o = (j * w + ((Math.floor((.75 - az / 360) * w) % w + w) % w)) * 4; d[o] = c[0]; d[o + 1] = c[1]; d[o + 2] = c[2]; d[o + 3] = 1; }
    const T = new THREE.DataTexture(d, w, h, THREE.RGBAFormat, THREE.FloatType); T.mapping = THREE.EquirectangularReflectionMapping; T.magFilter = T.minFilter = THREE.LinearFilter; T.needsUpdate = true;
    const e = this.pm.fromEquirectangular(T).texture; T.dispose(); return e;
  }
}
// cena com sol + céu que projetam sombra
export function novaCena(env, sombra = 2048) {
  const s = new THREE.Scene(); s.environment = env;
  for (const n of ['sol', 'ceu']) { const L = new THREE.DirectionalLight('#fff', 1); L.castShadow = true; L.shadow.mapSize.set(n === 'sol' ? sombra : sombra / 2, n === 'sol' ? sombra : sombra / 2); L.shadow.bias = -.0006; L.shadow.normalBias = .012; s.add(L, L.target); s.userData[n] = L; }
  return s;
}
