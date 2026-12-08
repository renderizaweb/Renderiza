// Abre cada URL no Chromium (pelo proxy deste ambiente) e imprime o status, a URL final, o título e um trecho do texto.
// Uso: node ferramentas/prospeccao/sites/render-urls.mjs urls.json > saida.jsonl   (urls.json: ["https://...", ...])
// No lote 1 de automotivo (08/12/2026), leu as páginas de loja dos portais que abrem sem login (Mobiauto, Usadosbr,
// NaPista, CarroSP). Webmotors e OLX bloqueiam robô: não tente contornar; confira no celular.
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
import { spkiProxy } from '../../proxy.mjs';
import fs from 'node:fs';
const urls = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox', '--ignore-certificate-errors-spki-list=' + spkiProxy()], proxy: { server: process.env.HTTPS_PROXY } });
const ctx = await b.newContext({ locale: 'pt-BR', userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36' });
for (const u of urls) {
  const p = await ctx.newPage();
  try {
    const r = await p.goto(u, { waitUntil: 'domcontentloaded', timeout: 45000 });
    await p.waitForTimeout(6000);
    const t = await p.title();
    const txt = (await p.evaluate(() => document.body ? document.body.innerText : '')).replace(/\s+/g, ' ');
    console.log(JSON.stringify({ u, st: r && r.status(), final: p.url(), t, txt: txt.slice(0, 1500) }));
  } catch (e) { console.log(JSON.stringify({ u, erro: String(e).slice(0, 200) })); }
  await p.close();
}
await b.close();
