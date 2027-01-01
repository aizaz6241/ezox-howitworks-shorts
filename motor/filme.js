// Junta motor, cenas, legenda e marca. Normalmente não precisa mexer aqui.
// Endereço: ?w=&h= tamanho · legenda=0 sem texto · leg=nome usa nome.json · filme=efeitos|assinatura
import { Motor, THREE } from './nucleo.js';
import { legenda, rotulo } from './legenda.js';
import { CENAS, FUSOES } from './cenas.js';
const q = new URLSearchParams(location.search), W = +q.get('w') || 1080, H = +q.get('h') || 1920;
const cv = document.getElementById('c'); cv.width = W; cv.height = H; const M = new Motor({ canvas: cv, W, H });
const LEG = q.get('filme') ? [] : await (await fetch(`./${(q.get('leg') || 'legenda').replace(/[^\w-]/g, '')}.json`)).json(), saida = document.createElement('canvas'); saida.width = W; saida.height = H; const X2 = saida.getContext('2d'), comLeg = q.get('legenda') !== '0', pronto = new Map();
const cenaEm = t => { let k = 0; CENAS.forEach((c, i) => { if (t >= c[0]) k = i; }); if (!pronto.has(k)) pronto.set(k, CENAS[k][1](M)); return pronto.get(k); };
const cenaDe = (t0, s = .5) => { let t = t0; for (const [a, b] of FUSOES) if (t0 > a && t0 < b) { const m = (a + b) / 2, k = (t0 - a) / (b - a); t = s < k ? Math.max(t0, b) : Math.min(t0, m - .001); } return cenaEm(t); };
const texto = (Q, t) => { for (const R of Q?.rotulos ?? []) { if (R.fixo) { rotulo(X2, R, null, t); continue; } M.armaCamera(Q.camera, 0, 0, 0, 0); const v = new THREE.Vector3(...R.p).project(M.cam); rotulo(X2, R, [(v.x + 1) * 540, (1 - v.y) * 960], t); } legenda(X2, LEG, t, { y0: 1430, tam: 82, alt: 98, sombra: Q?.look?.sombra ?? .30 }); };
const prepara = () => { X2.setTransform(1, 0, 0, 1, 0, 0); X2.filter = 'none'; X2.clearRect(0, 0, W, H); };
window.desenha = (t, N, fps, ob, tipo = 'image/png', ql = 1) => { let ult; M.desenha({ quadro: (x, s) => ult = cenaDe(Math.max(0, x), s).quadro(Math.max(0, x)) }, t, { N, fps, obturador: ob }); prepara(); X2.drawImage(cv, 0, 0); X2.setTransform(W / 1080, 0, 0, H / 1920, 0, 0); if (comLeg) texto(ult, t); return saida.toDataURL(tipo, ql); };
// só o texto, em fundo transparente: troca voz e legenda sem renderizar a imagem de novo
window.sobre = t => { prepara(); X2.setTransform(W / 1080, 0, 0, H / 1920, 0, 0); texto(cenaDe(t).quadro(t), t); return saida.toDataURL('image/png'); };
window.info = () => ({ tri: M.r.info.render.triangles, ch: M.r.info.render.calls }); window.PRONTO = true;
