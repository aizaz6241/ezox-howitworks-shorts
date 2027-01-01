// Confere se o navegador abre e se a placa de vídeo está sendo usada.
import { abrir, acharNavegador } from './ferramentas/navegador.mjs';
console.log('navegador:', acharNavegador()); const b = await abrir(), p = await b.newPage();
const r = await p.evaluate(() => { const g = document.createElement('canvas').getContext('webgl2'); if (!g) return null; const e = g.getExtension('WEBGL_debug_renderer_info'); return { placa: g.getParameter(e.UNMASKED_RENDERER_WEBGL), float: !!g.getExtension('EXT_color_buffer_float') && !!g.getExtension('OES_texture_float_linear') }; }); await b.close();
if (!r) { console.log('ERRO: sem WebGL 2.'); process.exit(1); } console.log('placa:', r.placa);
if (!r.float) { console.log('ERRO: a placa não aceita textura de ponto flutuante; o motor não roda aqui.'); process.exit(1); }
if (/swiftshader|llvmpipe|software/i.test(r.placa)) console.log('AVISO: está desenhando pelo processador. Funciona, mas dezenas de vezes mais devagar.'); else console.log('tudo certo.');
