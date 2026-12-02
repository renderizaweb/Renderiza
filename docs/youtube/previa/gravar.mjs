// Grava a abertura: quadro a quadro no Chromium + o áudio do musica.py, num MP4.
// Uso: node gravar.mjs <pasta de trabalho> [--quadros 2.5,9.2,...]  (só PNGs para conferir)
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');

const aqui = path.dirname(fileURLToPath(import.meta.url));
const trab = process.argv[2];
const qi = process.argv.indexOf('--quadros');
const soQuadros = qi > 0 ? process.argv[qi + 1].split(',').map(Number) : null;
const song = JSON.parse(fs.readFileSync(path.join(aqui, 'musica.json'), 'utf8'));
const FPS = 30;

const tipos = { '.html': 'text/html', '.woff2': 'font/woff2', '.json': 'application/json' };
const srv = http.createServer((req, res) => {
  const f = path.join(aqui, decodeURIComponent(req.url.split('?')[0]));
  if (!f.startsWith(aqui) || !fs.existsSync(f)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': tipos[path.extname(f)] || 'application/octet-stream' });
  fs.createReadStream(f).pipe(res);
}).listen(0);
const porta = srv.address().port;

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
await page.goto(`http://127.0.0.1:${porta}/abertura.html`);
await page.evaluate(async (s) => { await document.fonts.ready; await document.fonts.load('700 60px Fredoka'); window.iniciar(s); }, song);

if (soQuadros) {
  for (const t of soQuadros) {
    await page.evaluate((x) => window.render(x), t);
    await page.screenshot({ path: path.join(trab, `quadro-${t}.png`) });
  }
} else {
  const wav = path.join(trab, 'musica.wav');
  const voz = path.join(trab, 'voz.wav'); // se existir, é a voz neural (voz_neural.py)
  execFileSync('python3', [path.join(aqui, 'musica.py'), path.join(aqui, 'musica.json'), wav, ...(fs.existsSync(voz) ? [voz] : [])]);
  const dur = song.batidas * 60 / song.bpm + 1.2;
  const pasta = path.join(trab, 'quadros');
  fs.rmSync(pasta, { recursive: true, force: true }); fs.mkdirSync(pasta, { recursive: true });
  const n = Math.ceil(dur * FPS);
  for (let i = 0; i < n; i++) {
    await page.evaluate((x) => window.render(x), i / FPS);
    await page.screenshot({ path: path.join(pasta, `q${String(i).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 92 });
  }
  await page.evaluate((x) => window.render(x), (song.batidas - 1.5) * 60 / song.bpm);
  await page.screenshot({ path: path.join(aqui, 'turma-do-pasto.png') });
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(pasta, 'q%04d.jpg'), '-i', wav,
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '21', '-preset', 'medium', '-c:a', 'aac', '-b:a', '160k', '-shortest',
    '-movflags', '+faststart', path.join(aqui, 'abertura.mp4')]);
  console.log(`ok: ${n} quadros, abertura.mp4 e turma-do-pasto.png`);
}
await browser.close();
srv.close();
