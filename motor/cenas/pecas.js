// PEÇAS COMUNS: ambientes de luz, materiais, janela, raios, poeira, grãos e blocos. Toda cena pode importar daqui.
import { THREE } from '../nucleo.js';
import { mat, malha, sorteio } from '../materiais.js';
import { rampa } from '../trilha.js';
import { RoundedBoxGeometry } from '../node_modules/three/examples/jsm/geometries/RoundedBoxGeometry.js';
const PI = Math.PI;
// luz de estúdio quente: uma caixa grande de um lado, preenchimento frio do outro
export function ambienteEstudio(M) {
  return M.ambiente([
    [-52, 6, 19, 62, [19, 17.6, 17], 5], [-15, 8, 8, 55, [1.1, 1.0, 1.0], 4], [74, 4, 24, 58, [1.25, 1.4, 2.0], 14], [150, 20, 30, 40, [1.6, 1.1, .7], 16],
    [-150, 10, 24, 50, [1.2, .85, .55], 14], [30, 66, 60, 10, [1.6, 1.5, 1.7], 9], [-60, 60, 26, 8, [7, 6.5, 6.2], 6]],
    (az, el) => el < -8 ? [.17, .125, .085] : el < 4 ? [.045, .033, .026] : [.016, .012, .013]);
}
// alumínio é o que ele reflete: muitas caixas pequenas, com preto entre elas
export function ambienteAluminio(M, frente = 1) {
  return M.ambiente([[-48, 22, 15, 26, [15 * frente, 14.4 * frente, 14 * frente], 4], [38, 38, 13, 11, [9, 8.6, 8.2], 3], [70, -6, 12, 30, [2.6, 2.9, 3.5], 9], [-6, 66, 34, 8, [6.8, 7.1, 7.7], 4], [8, -34, 40, 12, [2.7, 2.35, 1.95], 8], [-98, 6, 14, 34, [3.6, 3.0, 2.3], 8], [122, 24, 16, 24, [4.4, 4.1, 3.8], 6], [172, 10, 24, 18, [5.5, 5.1, 4.5], 8], [16, 6, 5, 14, [2.6, 2.7, 3.0], 3]],
    (az, el) => el < -52 ? [.38, .34, .29] : el < 0 ? [.085, .078, .072] : [.022, .027, .040]);
}
// metal escovado: 'v' = risco ao longo do eixo, 'h' = em volta. O tremor por foto estica o reflexo
export const escovado = (dir, amp = .16, est = .35, f1 = 90, f2 = 240) => dir === 'v' ? `{ vec3 n=normalize(vNO); float a=atan(vO.x,vO.z); float s=(vn(vec3(a*${f1}.,vO.y*.7,1.))-.5)+.7*(vn(vec3(a*${f2}.,vO.y*1.6,4.))-.5)+.5*(vn(vec3(a*14.,vO.y*.25,9.))-.5); float j=(h21(gl_FragCoord.xy+uSem*17.3)-.5)*${est.toFixed(3)}; float d=s*${amp.toFixed(3)}; n=vec3(n.x*cos(d)+n.z*sin(d),n.y+j,n.z*cos(d)-n.x*sin(d)); normal=normalize(vNM*normalize(n)); }`
  : `{ vec3 n=normalize(vNO); float a=atan(vO.x,vO.z); float s=(vn(vec3(vO.y*${f1}.,a*3.,1.))-.5)+.7*(vn(vec3(vO.y*${f2}.,a*7.,4.))-.5); float j=(h21(gl_FragCoord.xy+uSem*17.3)-.5)*${est.toFixed(3)}; n=vec3(n.x*cos(j)+n.z*sin(j),n.y+s*${amp.toFixed(3)},n.z*cos(j)-n.x*sin(j)); normal=normalize(vNM*normalize(n)); }`;
export function pecas(env) {      // materiais prontos
  const m = {};
  m.aco = mat({ color: '#b9b4ad', metalness: 1, roughness: .2 }, { normal: escovado('h', .10, .12, 60, 170) });
  m.acoV = mat({ color: '#c6c1ba', metalness: 1, roughness: .38, side: THREE.DoubleSide }, { normal: `{ float s=(vn(vec3(vO.x*70.,vO.y*3.,1.))-.5)+.6*(vn(vec3(vO.x*190.,vO.y*5.,3.))-.5); normal=normalize(normal+normalize(vNM*vec3(1.,0.,0.))*s*.10+normalize(vNM*vec3(0.,1.,0.))*(h21(gl_FragCoord.xy+uSem*9.1)-.5)*.10); }` });
  m.preto = mat({ color: '#3d3a36', metalness: .95, roughness: .3 }, { normal: escovado('h', .20, .12, 34, 90), cor: 'diffuseColor.rgb*=1.;' });
  m.anel = mat({ color: '#4a4744', metalness: 1, roughness: .27 }, { normal: escovado('h', .13, .12, 26, 90) });
  m.fosco = mat({ color: '#0f0d0c', metalness: .5, roughness: .42 });
  m.vidro = mat({ color: '#2a2822', metalness: 0, roughness: .04, transparent: true, side: THREE.DoubleSide, depthWrite: false }, { env: .5, fim: `{ float f=pow(1.-abs(dot(normalize(normal),normalize(vViewPosition))),2.6); float l=dot(gl_FragColor.rgb,vec3(.3,.6,.1)); gl_FragColor.rgb*=mix(.35,.8,f); gl_FragColor.a=clamp(.02+f*.62+l*.10,0.,.8); }` });
  return m;
}
export function mesaMat(o = {}) { // pedra creme com veios; serve de bancada em todas as cenas
  const u = { tEsp: { value: null }, mEsp: { value: new THREE.Matrix4() }, uEsp: { value: o.esp ?? 0 } };
  const m = mat({ color: '#cdb592', roughness: .42, metalness: 0 }, { uniforms: u, cor: `{ vec3 p=vW*.16; float w=fbm(p*1.7+3.); float v=abs(fbm(p*vec3(1.1,1.,1.6)+w*1.4)-.48); float ve=smoothstep(.022,.0,v)*smoothstep(.42,.6,fbm(p*.8+9.)); diffuseColor.rgb*=.86+.22*fbm(vW*.5); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.23,.13,.07),ve*.55); }`,
    rug: 'roughnessFactor*=.8+.4*fbm(vW*1.3);', luz: `if(uEsp>0.){ vec4 q=mEsp*vec4(vW,1.); vec3 r=texture2D(tEsp,q.xy/q.w).rgb; vec3 V=normalize(cameraPosition-vW); float f=.09+.8*pow(1.-max(V.y,0.),4.); outgoingLight+=r*f*uEsp*(.8+.3*fbm(vW*1.1)); }` });
  m.userData.esp = u; return m;
}
export function janela(cena, sol, y0, passo = 7, larg = 1.1, n = 5) { // moldura fora do quadro: só existe para riscar a luz do sol na mesa
  const d = new THREE.Vector3(...sol.dir).normalize(), G = new THREE.Group(), b = new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false });   // só faz sombra, nunca aparece
  for (let i = -n; i <= n; i++) for (const v of [0, 1]) { const x = new THREE.Mesh(new THREE.BoxGeometry(v ? 90 : larg, v ? larg : 90, .3), b); x.castShadow = true; x.position[v ? 'y' : 'x'] = (i + .5) * passo * (v ? 1.25 : 1); G.add(x); }
  G.position.copy(d).multiplyScalar(26).add(new THREE.Vector3(0, y0, 0)); G.lookAt(new THREE.Vector3(0, y0, 0)); G.rotateZ(.32); cena.add(G);
  // folhas do lado de fora: a sombra balança e a luz da mesa nunca fica parada
  const R = sorteio(17), F = new THREE.Group(), gf = new THREE.CircleGeometry(1, 7).scale(1, .42, 1), mf = new THREE.MeshBasicMaterial({ side: THREE.DoubleSide, colorWrite: false, depthWrite: false }); for (let i = 0; i < 46; i++) { const x = new THREE.Mesh(gf, mf); x.castShadow = true; x.position.set((R() - .5) * 34, (R() - .5) * 26, 1 + R() * 2); x.rotation.z = R() * 6; x.scale.setScalar(.35 + R() * .75); x.userData.f = R() * 9; F.add(x); } G.add(F);
  const base = G.position.clone(); G.userData.vento = t => { G.position.x = base.x + .22 * Math.sin(t * 1.1); F.rotation.z = .05 * Math.sin(t * 1.9); F.position.set(.7 * Math.sin(t * 1.35), .5 * Math.sin(t * 1.8 + 1), 0); F.children.forEach(x => { x.rotation.z += .012 * Math.sin(t * 5 + x.userData.f); }); }; return G; }
// raios de luz no ar: lâminas compridas na direção do sol, sempre viradas para a lente
export function raios(C, SOL, n, centro, esp, forca = .05, cor = [1, .80, .55]) { const R = sorteio(n + 60), Y = new THREE.Vector3(...SOL.dir).normalize(), U = { cR: { value: new THREE.Vector3(...cor).multiplyScalar(forca) } }, g = new THREE.PlaneGeometry(1, 1), m = mat({ color: '#000', transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending }, { env: 0, uniforms: U, fim: '{ float x=vO.x*2.; float k=pow(max(0.,1.-abs(x)),1.4)*smoothstep(-.5,-.15,vO.y)*smoothstep(.5,.2,vO.y); float w=.45+1.1*fbm(vW*.33+vec3(uT*.22,-uT*.15,uT*.1)); gl_FragColor=vec4(cR*k*w*w,1.); }' }), L = [...Array(n)].map((_, i) => { const x = new THREE.Mesh(g, m); x.position.set(centro[0] + (R() - .5) * esp[0], centro[1] + (R() - .5) * esp[1], centro[2] + (R() - .5) * esp[2]); x.scale.set(.7 + R() * 2.4, 34, 1); x.matrixAutoUpdate = false; x.renderOrder = 10; x.frustumCulled = false; C.add(x); return x; }), a = new THREE.Vector3(), b = new THREE.Vector3(), M = new THREE.Matrix4();
  return (t, p) => L.forEach((x, i) => { a.set(p[0], p[1], p[2]).sub(x.position); a.addScaledVector(Y, -a.dot(Y)).normalize(); b.crossVectors(Y, a); M.makeBasis(b, Y, a); x.matrix.copy(M).scale(x.scale).setPosition(x.position.x + .5 * Math.sin(t * .6 + i), x.position.y, x.position.z); x.matrixWorldNeedsUpdate = true; }); }
// poeira iluminada no ar, para qualquer cena
export function poeira(C, n, caixa, centro, tam = .03, cor = [.5, .4, .27]) { const R = sorteio(n + 5), I = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 6, 5), new THREE.MeshBasicMaterial({ color: new THREE.Color(...cor) }), n), o = new THREE.Object3D(), D = [...Array(n)].map(() => [R(), R(), R(), R() * 9, .4 + R()]); I.frustumCulled = false; C.add(I);
  return t => { D.forEach((d, i) => { o.position.set(centro[0] + (d[0] - .5) * caixa[0] + .35 * Math.sin(t * .8 * d[4] + d[3]), centro[1] + ((d[1] + t * .035 * d[4]) % 1 - .5) * caixa[1], centro[2] + (d[2] - .5) * caixa[2] + .3 * Math.cos(t * .7 + d[3])); o.scale.setScalar(tam * (.5 + d[4] * .6)); o.updateMatrix(); I.setMatrixAt(i, o.matrix); }); I.instanceMatrix.needsUpdate = true; }; }
export function graos(n, sem, fr, geos, m) { // instâncias: fr(i,R) devolve {p,s,r}
  const R = sorteio(sem), o = new THREE.Object3D(), I = geos.map((g, k) => new THREE.InstancedMesh(g, m, Math.floor(n / geos.length)));
  I.forEach((im, k) => { for (let i = 0; i < im.count; i++) { const q = fr(i, R); o.position.set(...q.p); o.scale.set(...q.s); o.rotation.set(...(q.r ?? [R() * 6.3, R() * 6.3, R() * 6.3])); o.updateMatrix(); im.setMatrixAt(i, o.matrix); } im.castShadow = im.receiveShadow = true; im.frustumCulled = false; }); return I;
}
// bloco que afina para cima: pino, dente, tecla
export function pino(tp, bs, h, r, seg = 5, tz = tp) { const g = new RoundedBoxGeometry(2, 2, 2, seg, r), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const y = (p.getY(i) + 1) / 2, k = bs + (tp - bs) * y; p.setXYZ(i, p.getX(i) * k, y * h, p.getZ(i) * (bs + (tz - bs) * y)); } g.computeVertexNormals(); return g; }
export const vidroClaro = env => mat({ color: '#060605', roughness: .03, transparent: true, side: THREE.DoubleSide, depthWrite: false }, { env: env ?? .3, fim: `{ float f=pow(1.-abs(dot(normalize(normal),normalize(vViewPosition))),2.4); float l=dot(gl_FragColor.rgb,vec3(.33)); gl_FragColor.rgb=vec3(.13,.13,.10)*(1.-f)+vec3(.42,.42,.34)*f+vec3(1.,.98,.94)*smoothstep(.16,1.,l); gl_FragColor.a=clamp(.04+f*.62+smoothstep(.14,.9,l)*.6,0.,.95); }` });
// bolhas âmbar que nascem e cobrem a tela: boa passagem entre dois mundos
export function fazBolhas(N, sem, ini, dura, alt = 9.4, larg = 5.4) {
  const G = new THREE.Group(), R = sorteio(sem), o = new THREE.Object3D(), m = mat({ color: '#050200', roughness: .05 }, { env: .3, fim: `{ vec3 N=normalize(normal),V=normalize(vViewPosition); float c=abs(dot(N,V)); vec3 T=refract(-V,N,.72),Rf=reflect(-V,N); float q=fbm(T*vec3(5.,5.,2.)+vI*3.1+vec3(0.,uT*.8,0.)); vec3 a=mix(vec3(.20,.050,.003),vec3(1.0,.30,.020),smoothstep(.34,.64,q)); a=mix(a,vec3(1.25,.52,.075),smoothstep(.58,.74,q)*.8); a*=mix(.16,1.,smoothstep(.10,.42,c)); float arco=exp(-pow((c-.34)*8.,2.))*smoothstep(-.1,-.8,N.y); a+=vec3(1.5,.80,.16)*arco; float ar2=exp(-pow((c-.55)*11.,2.))*smoothstep(.3,.9,N.y); a+=vec3(.6,.30,.05)*ar2; vec2 j=Rf.xy/max(Rf.z,.05)-vec2(-.10,.16); float jan=step(abs(j.x),.23)*step(abs(j.y),.23)*step(.018,abs(j.x-.03))*step(.0,Rf.z); a+=vec3(.95,.78,.42)*jan*.75; gl_FragColor=vec4(a,1.); }` });
  const I = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 28, 20), m, N), D = []; I.frustumCulled = false; I.castShadow = false; G.add(I);
  for (let i = 0; i < N; i++) { const g = R() ** 7; D.push({ x: (R() - .5) * larg, y: (R() - .5) * alt, z: -.2 - R() * 2.2 + g * .9, s: .040 + .070 * R() + .22 * g, f: R() * 9, n: ini + dura * R() ** .6 }); }
  return { G, anda(t) { const e = t - ini; D.forEach((d, i) => { const k = rampa(d.n, d.n + .09, t), s = d.s * k * (1 + .06 * Math.sin(t * 16 + d.f)); o.position.set(d.x + .05 * Math.sin(t * 5 + d.f), ((d.y + alt / 2 + e * (.6 + d.s) + 90 * alt) % alt) - alt / 2, d.z); o.scale.setScalar(Math.max(s, 1e-5)); o.updateMatrix(); I.setMatrixAt(i, o.matrix); }); I.instanceMatrix.needsUpdate = true; } };
}
