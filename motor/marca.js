// MARCA: lê marca/marca.json e o arquivo do logo. É o único lugar com cor, fonte e logo; nada disso fica dentro das cenas.
const J = await (await fetch('./marca/marca.json')).json();
const nomes = J.fonte.split(',').map(f => `"${f.trim()}"`).join(',');
if (J.arquivo_fonte) { const f = new FontFace('FonteDaMarca', `url(./${J.arquivo_fonte})`, { weight: '100 900' }); document.fonts.add(await f.load()); }
const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)), linear = h => rgb(h).map(v => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; });
export const MARCA = { ...J, fonte: (J.arquivo_fonte ? '"FonteDaMarca",' : '') + nomes, c1: linear(J.cor1), c2: linear(J.cor2), destaque: rgb(J.cor_destaque) };
// Desenha o logo em branco, centrado, no tamanho que cabe no disco de metal. Devolve também onde uma peça (letra, símbolo) acaba e a outra começa.
// A tela tem 1024×512 pontos e cobre 3,85×1,925 unidades da cena.
export async function desenhaLogo({ larg = 2.62, alt = 1.55, raio = 1.33, maxPecas = 8 } = {}) {
  const r = await fetch('./' + J.logo); if (!r.ok) throw new Error('logo não encontrado: ' + J.logo);
  const i = new Image(); let w, h;
  if (/\.svg$/i.test(J.logo)) { let t = await r.text(); const d = new DOMParser().parseFromString(t, 'image/svg+xml').documentElement, vb = (d.getAttribute('viewBox') || '').split(/[\s,]+/).map(Number); w = vb[2] || parseFloat(d.getAttribute('width')); h = vb[3] || parseFloat(d.getAttribute('height')); if (!w || !h) throw new Error('o SVG do logo precisa de viewBox ou de width e height'); if (!vb[2]) d.setAttribute('viewBox', `0 0 ${w} ${h}`); const k = 1600 / Math.max(w, h); d.setAttribute('width', w * k); d.setAttribute('height', h * k); i.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(new XMLSerializer().serializeToString(d)); await i.decode(); }
  else { i.src = URL.createObjectURL(await r.blob()); await i.decode(); w = i.naturalWidth; h = i.naturalHeight; }
  // corta a margem vazia antes de medir, para o logo ficar centrado de verdade
  const a = document.createElement('canvas'), q = 800 / Math.max(w, h); a.width = Math.ceil(w * q); a.height = Math.ceil(h * q); const x = a.getContext('2d', { willReadFrequently: true }); x.drawImage(i, 0, 0, a.width, a.height); const D = x.getImageData(0, 0, a.width, a.height).data, col = new Uint32Array(a.width), lin = new Uint32Array(a.height); let cheio = 0;
  for (let l = 0; l < a.height; l++) for (let c = 0; c < a.width; c++) if (D[(l * a.width + c) * 4 + 3] > 100) { col[c]++; lin[l]++; cheio++; }
  if (!cheio) throw new Error('o logo está vazio'); if (cheio > a.width * a.height * .97) throw new Error('o logo tem fundo pintado: use um arquivo com fundo transparente');
  const x0 = col.findIndex(Boolean), x1 = col.findLastIndex(Boolean) + 1, y0 = lin.findIndex(Boolean), y1 = lin.findLastIndex(Boolean) + 1, pr = (x1 - x0) / (y1 - y0);
  let L = Math.min(larg, alt * pr); const meia = Math.hypot(L, L / pr) / 2; if (meia > raio) L *= raio / meia; const A = L / pr, U = 1024 / 3.85;
  // peças: trechos separados por colunas vazias; as folgas mais largas ganham quando há peças demais
  let F = [], ini = -1; for (let c = x0; c < x1; c++) { if (!col[c] && ini < 0) ini = c; if (col[c] && ini >= 0) { if (c - ini >= 2) F.push([ini, c]); ini = -1; } } F = F.sort((p, s) => (s[1] - s[0]) - (p[1] - p[0])).slice(0, maxPecas - 1).sort((p, s) => p[0] - s[0]);
  const cortes = F.map(([p, s]) => ((p + s) / 2 - x0) / (x1 - x0) * L - L / 2);
  const c = document.createElement('canvas'); c.width = 1024; c.height = 512; const z = c.getContext('2d'); z.imageSmoothingQuality = 'high'; const kx = i.naturalWidth / a.width || 1, ky = i.naturalHeight / a.height || 1; z.drawImage(i, x0 * kx, y0 * ky, (x1 - x0) * kx, (y1 - y0) * ky, 512 - L * U / 2, 256 - A * U / 2, L * U, A * U);
  z.globalCompositeOperation = 'source-in'; z.fillStyle = '#fff'; z.fillRect(0, 0, 1024, 512); z.globalCompositeOperation = 'destination-over'; z.fillStyle = '#000'; z.fillRect(0, 0, 1024, 512);
  return { tela: c, cortes, larg: L, alt: A };
}
