// TRILHA: cada propriedade é um gráfico contínuo de chaves [segundo, valor, tipo]. Tipos = curvas da casa (repertorio-motion).
const TIPO = { pico: [.825, .85], suave: [.695, .71], freio: [.35, 1], arranque: [1, .25], geo: [.37, .67], larga: [.7, .7], deriva: [.5, .5], linha: [.33, .33], seco: [.6, .9] };
export function trilha(ch) {
  const K = ch.map(a => ({ f: a[0], v: a[1], k: a[2] || 'suave', o: a[3] || {} })), n = K.length;
  K.forEach((k, i) => { const x = K[i + 1], p = K[i - 1]; let s = 0; if (k.o.s != null) s = k.o.s; else if (k.k === 'deriva' && x) s = 1.12 * (x.v - k.v) / (x.f - k.f); else if (k.k === 'linha') s = ((x ?? k).v - (p ?? k).v) / (((x ?? k).f - (p ?? k).f) || 1); k.s = s; });
  return t => { if (t <= K[0].f) return K[0].v; if (t >= K[n - 1].f) return K[n - 1].v; let i = 0; while (t > K[i + 1].f) i++;
    const a = K[i], b = K[i + 1], w = b.f - a.f, oi = (TIPO[a.o.out || a.k] || TIPO.suave)[0], ii = (TIPO[b.k] || TIPO.suave)[1], x1 = a.f + oi * w, y1 = a.v + a.s * oi * w, x2 = b.f - ii * w, y2 = b.v - b.s * ii * w; let lo = 0, hi = 1;
    for (let j = 0; j < 26; j++) { const m = (lo + hi) / 2, u = 1 - m; if (u * u * u * a.f + 3 * u * u * m * x1 + 3 * u * m * m * x2 + m * m * m * b.f < t) lo = m; else hi = m; }
    const s = (lo + hi) / 2, v = 1 - s; return v * v * v * a.v + 3 * v * v * s * y1 + 3 * v * s * s * y2 + s * s * s * b.v; };
}
// câmera em órbita: chaves { t, k (tipo), az, el, d, x, y, z, roll, fov, foco (soma à distância), ab }. O que não aparece numa chave herda da anterior.
export function orbita(chs) {
  const P = ['az', 'el', 'd', 'x', 'y', 'z', 'roll', 'fov', 'foco', 'ab'], pad = { az: 0, el: 0, d: 10, x: 0, y: 0, z: 0, roll: 0, fov: 28, foco: 0, ab: .06 }, T = {}; let ant = { ...pad };
  const cheio = chs.map(c => (ant = { ...ant, ...c })); for (const p of P) T[p] = trilha(cheio.map(c => [c.t, p === 'd' ? Math.log(c.d) : c[p], c.k]));
  return t => { const v = {}; for (const p of P) v[p] = T[p](t); v.d = Math.exp(v.d); const a = v.az * Math.PI / 180, e = v.el * Math.PI / 180;
    return { p: [v.x + v.d * Math.cos(e) * Math.sin(a), v.y + v.d * Math.sin(e), v.z + v.d * Math.cos(e) * Math.cos(a)], a: [v.x, v.y, v.z], fov: v.fov, roll: -v.roll, foco: v.d + v.foco, ab: v.ab, az0: a }; };
}
export const lim = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const rampa = (a, b, x) => { x = lim((x - a) / (b - a)); return x * x * (3 - 2 * x); };
