// Abre o navegador que já existe na máquina, com a placa de vídeo ligada. Para apontar outro: CHROME=/caminho/do/chrome node render.mjs ...
import { chromium } from 'playwright-core';
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path';
const SO = process.platform, E = process.env;
export function acharNavegador() {
  if (E.CHROME) { if (fs.existsSync(E.CHROME)) return E.CHROME; throw new Error('CHROME aponta para um arquivo que não existe: ' + E.CHROME); }
  const base = SO === 'darwin' ? path.join(os.homedir(), 'Library/Caches/ms-playwright') : SO === 'win32' ? path.join(E.LOCALAPPDATA ?? '', 'ms-playwright') : path.join(os.homedir(), '.cache/ms-playwright'), c = [];
  const dentro = { darwin: ['chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing', 'chrome-mac-arm64/Chromium.app/Contents/MacOS/Chromium', 'chrome-mac/Chromium.app/Contents/MacOS/Chromium'], win32: ['chrome-win64/chrome.exe', 'chrome-win/chrome.exe'] }[SO] ?? ['chrome-linux64/chrome', 'chrome-linux/chrome'];
  if (fs.existsSync(base)) for (const d of fs.readdirSync(base).filter(d => /^chromium-\d+$/.test(d)).sort().reverse()) for (const n of dentro) c.push(path.join(base, d, n));
  c.push(...({ darwin: ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge', '/Applications/Chromium.app/Contents/MacOS/Chromium'], win32: [E.PROGRAMFILES, E['PROGRAMFILES(X86)'], E.LOCALAPPDATA].filter(Boolean).flatMap(p => [path.join(p, 'Google/Chrome/Application/chrome.exe'), path.join(p, 'Microsoft/Edge/Application/msedge.exe')]) }[SO] ?? ['/usr/bin/google-chrome', '/usr/bin/google-chrome-stable', '/usr/bin/chromium', '/usr/bin/chromium-browser']));
  const ok = c.find(p => fs.existsSync(p)); if (!ok) throw new Error('Nenhum Chrome encontrado. Instale o Google Chrome ou rode: npx playwright install chromium'); return ok;
}
export const abrir = () => chromium.launch({ executablePath: acharNavegador(), headless: true, args: ['--headless=new', '--use-angle=' + ({ darwin: 'metal', win32: 'd3d11' }[SO] ?? 'vulkan'), '--enable-gpu', '--ignore-gpu-blocklist', '--disable-gpu-vsync', '--disable-frame-rate-limit'] });
