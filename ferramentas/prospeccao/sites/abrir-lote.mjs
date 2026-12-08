// Abre uma lista de domínios no Chromium (pelo proxy deste ambiente), 4 de cada vez, e grava o status, o endereço
// final, o título e o texto da página. Serve para o que o curl não lê (página montada por JavaScript, Cloudflare).
// Uso: node ferramentas/prospeccao/sites/abrir-lote.mjs entrada.json saida.jsonl
//   entrada: [[id, dominio], ...]   (o id é o do lead: o fid do Google ou o id do político)
//   saída: uma linha por domínio {fid, dom, st, final, t, txt, html} ou {fid, dom, erro}. Retoma de onde parou.
// Usado nos lotes 1 de automotivo e de políticos (08/12/2026). Não use para contornar bloqueio de robô (Cloudflare
// com desafio, PerimeterX): o que não abre fica "não conferido".
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
import { spkiProxy } from '../../proxy.mjs';
import fs from 'fs';
const [, , ent, sai] = process.argv;
const L = JSON.parse(fs.readFileSync(ent, 'utf8'));
const feitos = new Set(fs.existsSync(sai) ? fs.readFileSync(sai, 'utf8').trim().split('\n').filter(Boolean).map(l => JSON.parse(l).dom) : []);
const fila = L.filter(([, d]) => !feitos.has(d));
const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--no-sandbox', '--ignore-certificate-errors-spki-list=' + spkiProxy()], proxy: { server: process.env.HTTPS_PROXY } });
const ctx = await browser.newContext({ locale: 'pt-BR', userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36' });
const out = fs.createWriteStream(sai, { flags: 'a' });
async function um([fid, dom]) {
  const p = await ctx.newPage();
  let r = { fid, dom };
  try {
    const resp = await p.goto('https://' + dom + '/', { waitUntil: 'domcontentloaded', timeout: 25000 });
    await p.waitForTimeout(3500);
    r.st = resp && resp.status(); r.final = p.url(); r.t = await p.title();
    r.txt = (await p.evaluate(() => document.body ? document.body.innerText : '')).replace(/\s+/g, ' ').slice(0, 3000);
    r.html = (await p.content()).length;
  } catch (e) { r.erro = String(e).split('\n')[0].slice(0, 140); }
  await p.close().catch(() => {});
  out.write(JSON.stringify(r) + '\n');
}
let i = 0;
async function worker() { while (i < fila.length) { const x = fila[i++]; await um(x); } }
await Promise.all([worker(), worker(), worker(), worker()]);
await browser.close();
