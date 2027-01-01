// MATERIAIS: MeshPhysicalMaterial com textura por fórmula (nada de imagem). Cada gancho recebe GLSL:
// corte, cor (diffuseColor), rug (roughnessFactor), metal (metalnessFactor), altura (float alt(vec3 p)), normal, emissao, fim, vertice.
import { THREE, COMUM } from './nucleo.js';
export const RUIDO = /* glsl */`
float h11(float p){ p=fract(p*.1031); p*=p+33.33; p*=p+p; return fract(p); }
float h21(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
float h31(vec3 p){ p=fract(p*.1031); p+=dot(p,p.zyx+31.32); return fract((p.x+p.y)*p.z); }
vec3 h33(vec3 p){ p=fract(p*vec3(.1031,.1030,.0973)); p+=dot(p,p.yxz+33.33); return fract((p.xxy+p.yxx)*p.zyx); }
float vn(vec3 p){ vec3 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z); }
float fbm(vec3 p){ float a=.5,s=0.; for(int i=0;i<5;i++){ s+=a*vn(p); p=p*2.03+7.1; a*=.5; } return s; }
vec4 voro(vec3 p){ vec3 i=floor(p),f=fract(p); float a=9.,b=9.; vec3 id=vec3(0.); for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)for(int z=-1;z<=1;z++){ vec3 g=vec3(x,y,z),o=h33(i+g); float d=length(g+o-f); if(d<a){ b=a; a=d; id=i+g; } else if(d<b) b=d; } return vec4(a,b,h31(id),h31(id+17.3)); }
`;
// ALUMÍNIO. amasso = dobras contínuas em facetas (nunca voronoi: ele racha); laminado = linhas do rolo; repuxo = rugas de tensão; almofada = gofrado
export const ALUM = /* glsl */`
float tri(float x){ return abs(fract(x)-.5)*2.; }
// faceta curva: |seno| tem vinco vivo no zero e barriga entre os vincos, então cada face ganha degradê (onda triangular vira mosaico)
float barriga(float x){ return pow(abs(sin(3.14159*x)),.82); }
float dobra(vec2 q,float s){ vec2 w=q+vec2(fbm(vec3(q*.55+s,1.3)),fbm(vec3(q.yx*.55-s,4.7)))*1.5+.22*vec2(tri(q.y*.83+s),tri(q.x*.71+s*1.7)); return barriga(dot(w,vec2(.83,.56))+s)*.56+barriga(dot(w,vec2(-.47,.88))*1.21+s*3.1)*.44; }
float amasso(vec2 q){ float z=.35+1.1*smoothstep(.30,.68,fbm(vec3(q*.6,8.))); float g=dobra(q,.13); return (g*.60+dobra(q.yx*2.1+3.1,.57)*.25*g+dobra(q*4.6+7.7,.31)*.10)*z+.05*vn(vec3(q*7.,2.)); }
float laminado(vec2 q){ return vn(vec3(q.x*1.6,q.y*90.,1.))*.5+vn(vec3(q.x*4.,q.y*230.,5.))*.32+vn(vec3(q.x*60.,q.y*60.,9.))*.18; }
vec2 almofada(vec2 w){ vec2 c=fract(w)-.5; vec2 k=smoothstep(.5,.40,abs(c)); return c*vec2(1.9,1.5)*(.35+.65*k.yx)-sign(c)*(1.-k)*.55; }
float repuxo(vec2 dir,float s){ float a=atan(dir.y,dir.x); return pow(tri(a*2.55+.5*vn(vec3(a*3.,s*3.,1.))),5.)*.65+pow(tri(a*5.9+vn(vec3(a*5.,s*5.,4.))),6.)*.35; }
`;
let ID = 0;
export function mat(p = {}, g = {}) {
  const m = new THREE.MeshPhysicalMaterial(p), id = 'm' + (ID++); m.customProgramCacheKey = () => id; m.userData.u = g.uniforms || {};
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, COMUM, g.uniforms || {});
    const du = Object.entries(g.uniforms || {}).map(([k, v]) => `uniform ${v.tipo || (typeof v.value === 'number' ? 'float' : v.value?.isColor || v.value?.isVector3 ? 'vec3' : v.value?.isVector2 ? 'vec2' : v.value?.isMatrix4 ? 'mat4' : v.value?.isVector4 ? 'vec4' : 'sampler2D')} ${k};`).join('\n');
    const D = `varying vec3 vO,vNO,vW; varying mat3 vNM; varying float vI; uniform float uT,uSem,uAmb,uEnvG;\n${du}\n${RUIDO}\n${ALUM}\n`;
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + D + (g.vDecl || ''))
      .replace('#include <beginnormal_vertex>', `#include <beginnormal_vertex>\n vNO=objectNormal; ${g.vNormal || ''}`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>\n vO=position; vI=0.;\n#ifdef USE_INSTANCING\n vI=float(gl_InstanceID)+1.; vNM=normalMatrix*mat3(instanceMatrix);\n#else\n vNM=normalMatrix;\n#endif\n ${g.vertice || ''}`)
      .replace('#include <project_vertex>', `#include <project_vertex>\n { vec4 q=vec4(transformed,1.);\n#ifdef USE_INSTANCING\n q=instanceMatrix*q;\n#endif\n vW=(modelMatrix*q).xyz; }`);
    let f = s.fragmentShader.replace('#include <common>', '#include <common>\n' + D + (g.decl || '') + (g.altura ? `\nfloat alt(vec3 p){ ${g.altura} }\nvec3 relevo(vec3 p,vec3 n,float e){ float h=alt(p); vec3 G=vec3(alt(p+vec3(e,0,0))-h,alt(p+vec3(0,e,0))-h,alt(p+vec3(0,0,e))-h)/e; return normalize(n-(G-dot(G,n)*n)); }` : ''))
      .replace('#include <clipping_planes_fragment>', `#include <clipping_planes_fragment>\n ${g.corte || ''}`)
      .replace('#include <color_fragment>', `#include <color_fragment>\n ${g.cor || ''}`)
      .replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>\n ${g.rug || ''}`)
      .replace('#include <metalnessmap_fragment>', `#include <metalnessmap_fragment>\n ${g.metal || ''}`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>\n ${g.altura ? `{ float sg=gl_FrontFacing?1.:-1.; vec3 no=relevo(vO,normalize(vNO),${g.eps || '.004'}); normal=normalize(vNM*no)*(${p.side === THREE.DoubleSide ? 'sg' : '1.'}); }` : ''} ${g.normal || ''}`)
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>\n ${g.emissao || ''}`)
      .replace('#include <lights_fragment_maps>', `#include <lights_fragment_maps>\n#if defined( RE_IndirectDiffuse )\n iblIrradiance*=uAmb;\n#endif\n#if defined( RE_IndirectSpecular )\n radiance*=uEnvG*${(g.env ?? 1).toFixed(3)};\n#ifdef USE_CLEARCOAT\n clearcoatRadiance*=uEnvG*${(g.envV ?? g.env ?? 1).toFixed(3)};\n#endif\n#endif\n ${g.ibl || ''}`)
      .replace('#include <opaque_fragment>', `${g.luz || ''}\n#include <opaque_fragment>\n ${g.fim || ''}`);
    s.fragmentShader = f;
  };
  return m;
}
export const malha = (g, m, o = {}) => { const x = new THREE.Mesh(g, m); x.castShadow = o.sombra ?? true; x.receiveShadow = o.recebe ?? true; if (o.p) x.position.set(...o.p); if (o.r) x.rotation.set(...o.r); if (o.s) x.scale.set(...[].concat(o.s, o.s, o.s).slice(0, 3)); return x; };
// torno: pontos [raio, y] com cantos arredondados por c; é assim que nasce quase todo objeto de "como funciona"
// a face visível é a de fora; dentro:true vira para o eixo (copo, funil por dentro)
export function torno(pts, { c = .03, seg = 160, ang = Math.PI * 2, ini = 0, dentro = false } = {}) {
  { const q = [[0, pts[0][1]], ...pts, [0, pts.at(-1)[1]]]; let ar = 0; q.forEach((p, i) => { const n = q[(i + 1) % q.length]; ar += p[0] * n[1] - n[0] * p[1]; }); if ((ar < 0) !== dentro) pts = [...pts].reverse(); }
  const P = pts.map(p => new THREE.Vector2(p[0], p[1])), out = [];
  P.forEach((p, i) => { if (!i || i === P.length - 1) return out.push(p); const a = P[i - 1], b = P[i + 1], k = pts[i][2] ?? c, da = Math.min(k, a.distanceTo(p) * .48), db = Math.min(k, b.distanceTo(p) * .48);
    if (k <= 0) return out.push(p); const A = p.clone().lerp(a, da / a.distanceTo(p)), B = p.clone().lerp(b, db / b.distanceTo(p)); for (let j = 0; j <= 5; j++) { const t = j / 5; out.push(A.clone().multiplyScalar((1 - t) ** 2).addScaledVector(p, 2 * t * (1 - t)).addScaledVector(B, t * t)); } });
  return new THREE.LatheGeometry(out, seg, ini, ang);
}
export const sorteio = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
export function pedra(seed, det = 1, amassa = .35, quina = false) { let g = new THREE.IcosahedronGeometry(1, det); const R = sorteio(seed), p = g.attributes.position, K = [...Array(quina ? 11 : 7)].map(() => new THREE.Vector3(R() - .5, R() - .5, R() - .5).normalize()), L = K.map(() => .55 + R() * .4), v = new THREE.Vector3();
  for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); K.forEach((k, j) => { const d = v.dot(k) - L[j]; if (d > 0) v.addScaledVector(k, -d * (1 - amassa * .3)); }); p.setXYZ(i, v.x, v.y, v.z); } if (!quina) { g.computeVertexNormals(); return g; } g = g.index ? g.toNonIndexed() : g; g.computeVertexNormals(); return g; }
