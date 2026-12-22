// Usage:
//   SPEC=/path/spec.json node render.mjs stills 0.5,3,7.2 out_dir      -> PNG stills
//   SPEC=/path/spec.json node render.mjs video out.mp4 [fps] [from] [to] -> frames piped to ffmpeg (no audio)
// (based on the MIT-licensed claude-animation-skills renderer)
import { chromium } from 'playwright';
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const ROOT = path.dirname(fileURLToPath(import.meta.url)); // decodes %20 etc., so paths with spaces work
const types = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.woff2': 'font/woff2', '.json': 'application/json', '.hdr': 'application/octet-stream', '.gltf': 'model/gltf+json', '.bin': 'application/octet-stream', '.jpg': 'image/jpeg', '.png': 'image/png' };
const SPEC = process.env.SPEC ? path.resolve(process.env.SPEC) : null;
const server = http.createServer((req, res) => {
  if (SPEC && req.url.split('?')[0] === '/spec.json') { fs.readFile(SPEC, (e, d) => { if (e) { res.writeHead(404); res.end(); return; } res.writeHead(200, { 'content-type': 'application/json' }); res.end(d); }); return; }
  let p;
  try { p = path.resolve(ROOT, '.' + path.posix.normalize('/' + decodeURIComponent(req.url.split('?')[0]))); } catch { res.writeHead(400); res.end(); return; }
  // only serve files inside the engine folder
  if (p.includes('\0') || (p !== ROOT && !p.startsWith(ROOT + path.sep))) { res.writeHead(403); res.end(); return; }
  fs.readFile(p, (e, d) => { if (e) { res.writeHead(404); res.end(); return; } res.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); res.end(d); });
}).listen(0, '127.0.0.1'); // loopback only: the render server never needs to be reachable from the network
if (!server.listening) await new Promise((ok, fail) => { server.once('listening', ok); server.once('error', fail); });
const port = server.address().port;

// GL=swiftshader forces software WebGL (slow, but works on machines without a usable GPU)
const GL = (process.env.GL || 'swiftshader') === 'swiftshader' ? ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] : ['--enable-gpu'];
// On Windows use the installed Chrome, falling back to Playwright's Chromium when it isn't there.
// ANIM_BROWSER=msedge / chrome / bundled picks one (not BROWSER: many Linux shells already set that to e.g. firefox).
if (!process.env.CHROME_PATH) {                         // use a pre-installed Chromium when Playwright's own build is missing
  const base = process.env.PLAYWRIGHT_BROWSERS_PATH || '/opt/pw-browsers';
  try { for (const d of fs.readdirSync(base).filter(d => d.startsWith('chromium-')).sort().reverse()) {
    const c = path.join(base, d, 'chrome-linux64', 'chrome'); if (fs.existsSync(c)) { process.env.CHROME_PATH = c; break; } } } catch {}
}
const BR = process.env.ANIM_BROWSER || (process.platform === 'win32' ? 'chrome' : 'bundled');
const launch = br => chromium.launch({ ...(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : br === 'bundled' ? {} : { channel: br }), args: [...GL, '--ignore-gpu-blocklist'] });
const browser = await launch(BR).catch(e => {
  if (process.env.ANIM_BROWSER || BR === 'bundled') throw e;
  console.log(`[render] could not start ${BR}; using Playwright's Chromium`);
  return launch('bundled');
});
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
page.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') console.log('[page]', m.text()); });
page.on('pageerror', e => console.log('[pageerror]', e.message));
await page.goto(`http://127.0.0.1:${port}/index.html?render=1`);
await page.waitForFunction(() => window.renderAt && window.ready, null, { timeout: 300000 });
await page.evaluate(() => window.ready);
const shot = (fmt = 'png') => page.screenshot({ clip: { x: 0, y: 0, width: 1080, height: 1920 }, type: fmt, ...(fmt === 'jpeg' ? { quality: 93 } : {}) });

const [mode, a, b, c, d, e] = process.argv.slice(2);
if (mode === 'check') {          // node render.mjs check t1,t2,... out.json [stills_dir]  -> automatic shot checks (+ small jpg per time)
  const res = []; if (c) fs.mkdirSync(c, { recursive: true });
  for (const t of a.split(',').map(Number)) {
    res.push(await page.evaluate((t) => window.checkAt(t), t));
    if (c) fs.writeFileSync(path.join(c, `c_${t.toFixed(2)}.jpg`), await page.screenshot({ clip: { x: 0, y: 0, width: 1080, height: 1920 }, type: 'jpeg', quality: 70 }));
  }
  fs.writeFileSync(b, JSON.stringify(res, null, 1)); console.log('checked', res.length);
} else if (mode === 'stills') {
  fs.mkdirSync(b, { recursive: true });
  for (const t of a.split(',').map(Number)) {
    const t0 = Date.now();
    await page.evaluate(t => window.renderAt(t), t);
    fs.writeFileSync(path.join(b, `t_${t.toFixed(2)}.png`), await shot());
    console.log('still', t, Date.now() - t0, 'ms');
  }
} else {
  const fps = Number(b || 30), dur = await page.evaluate(() => window.DURATION);
  const from = Number(c || 0), to = Math.min(Number(d || dur), dur);
  const n0 = Math.round(from * fps), n1 = d != null ? Math.round(to * fps) : Math.floor(to * fps);   // scenes: exact, contiguous frame ranges
  const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', a], { stdio: ['pipe', 'inherit', 'inherit'] });
  const T0 = Date.now();
  for (let n = n0; n < n1; n++) {
    await page.evaluate(t => window.renderAt(t), n / fps);
    const buf = await shot('jpeg');
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (n % 30 === 0) console.log(`frame ${n}/${n1} ${((Date.now() - T0) / (n - n0 + 1)).toFixed(0)} ms/frame`);
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
}
await browser.close();
server.close();
