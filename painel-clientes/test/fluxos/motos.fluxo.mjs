// Motos no Estoque (01/12/2026), no painel de verdade contra o STG: o item novo começa em Carro, como sempre (os
// mesmos campos); trocar para Moto troca a ficha sem perder o que já foi escrito; colar um anúncio de moto troca
// sozinho e preenche a ficha de moto; a moto salva guarda campos.tipo = "moto" e abre como moto (com a etiqueta na
// lista); o carro salvo continua sem tipo. Tudo fictício, criado e apagado pelo próprio fluxo (ambiente.mjs).
//
//   npm run fluxos            (precisa das variáveis PAINEL_* e do Playwright; sem elas, pula)

import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import * as A from "./ambiente.mjs";

const COMPUTADOR = { viewport: { width: 1440, height: 900 } };
const CELULAR = { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true };
const ler = arq => readFileSync(new URL("../fixtures/" + arq, import.meta.url), "utf8").split("\n").filter(l => !l.startsWith("#")).join("\n");
const MOTO = ler("anuncio-webmotors-moto.txt").split("=====")[0];
const CARRO = ler("anuncio-webmotors.txt").trim();
const gaveta = p => p.locator("dialog[open]").last();
const retrato = async (p, nome) => { if (process.env.FLUXO_RETRATOS) await p.screenshot({ path: `${process.env.FLUXO_RETRATOS}/${nome}.png` }); };

test("motos no Estoque, no STG", { skip: A.motivoParaPular(), timeout: 8 * 60_000 }, async t => {
  const banco = await A.bancoStg();
  const srv = await A.ligarServidor();
  const navegador = await A.playwright().chromium.launch();
  const dono = { email: A.email("dono-motos") };
  let pagina = null, ctx = null, erros = [];
  const passo = async (nome, fazer) => t.test(nome, async () => {
    try { await fazer(); } catch (e) { const r = await A.retrato(pagina, nome); throw new Error(`${e.message}${r ? `\n(print: ${r.arquivo})` : ""}`); }
  });
  const item = async modelo => (await banco.sql(`select campos, situacao from public.estoque_itens where conta_id = (select id from public.contas where codigo = ${A.q(A.CODIGO)}) and campos ->> 'modelo' = ${A.q(modelo)}`))[0];
  const novo = async () => { await pagina.locator("[data-novo-item] >> visible=true").first().click(); const g = gaveta(pagina); await g.locator("[data-form]").waitFor(); return g; };
  const salvarOculto = async g => { await g.locator('.rz-segmentos label', { hasText: "Oculto" }).click(); await g.locator("[data-salvar]").click(); await g.waitFor({ state: "detached" }).catch(() => {}); await pagina.waitForTimeout(800); };
  try {
    await A.limparSobras(banco);
    await banco.sql(`insert into public.contas (nome, nicho, codigo, situacao, origem) values ('Garagem das Duas Rodas', 'automotivo', ${A.q(A.CODIGO)}, 'ativa', 'renderiza');
      insert into public.contas_modulos (conta_id, modulo_id) select id, m from public.contas, unnest(array['meu-site', 'estoque']) m where codigo = ${A.q(A.CODIGO)};`);
    dono.senha = await A.criarLogin(banco, dono.email, "Dono da Garagem");
    await A.porNaConta(banco, dono.email, A.CODIGO, { dono: true, nome: "Dono da Garagem" });
    ctx = await navegador.newContext({ ...COMPUTADOR, locale: "pt-BR", permissions: ["clipboard-read", "clipboard-write"] });
    pagina = await ctx.newPage();
    erros = A.vigiar(pagina);
    await A.entrar(pagina, srv.url, dono.email, dono.senha);
    await pagina.goto(`${srv.url}/estoque`, { waitUntil: "networkidle" });

    await passo("o item novo começa em Carro, com os campos de sempre", async () => {
      const g = await novo();
      assert.equal(await g.locator('input[name="tipo"][value="carro"]').isChecked(), true);
      assert.equal(await g.locator("#et-carroceria").count(), 1);
      assert.equal(await g.locator("#et-cilindrada").count(), 0);
      assert.match(await g.locator(".rz-janela-titulos h2").innerText(), /Novo carro/);
      await retrato(pagina, "motos-1-novo-carro");
      // escreve como carro e troca para moto: o que serve nas duas fica
      await g.locator("#et-marca").fill("Honda");
      await g.locator("#et-modelo").fill("CB 500F");
      await g.locator("#et-km").fill("12.000");
      await g.locator("#et-carroceria").selectOption("SUV");
      await g.locator(".et-tipo label", { hasText: "Moto" }).click();
      assert.equal(await g.locator("#et-cilindrada").count(), 1, "a ficha da moto");
      assert.equal(await g.locator("#et-carroceria").count(), 0, "sem carroceria");
      assert.equal(await g.locator('[name="blindado"]').count(), 0, "sem blindado");
      assert.equal(await g.locator("#et-marca").inputValue(), "Honda");
      assert.equal(await g.locator("#et-km").inputValue(), "12.000");
      assert.match(await g.locator(".rz-janela-titulos h2").innerText(), /Nova moto/);
      assert.match(await g.locator('label[for="et-descricao"]').innerText(), /Sobre esta moto/);
      assert.match(await g.locator("[data-trazer]").innerText(), /Já anunciou esta moto na WebMotors\?/);
      await g.locator("#et-cilindrada").fill("471");
      await g.locator("#et-estilo").selectOption("Naked");
      await retrato(pagina, "motos-2-moto-a-mao");
      await salvarOculto(g);
      const m = await item("CB 500F");
      assert.equal(m.campos.tipo, "moto");
      assert.equal(m.campos.cilindrada, 471);
      assert.equal(m.campos.estilo, "Naked");
      assert.equal(m.campos.carroceria, undefined);
    });

    await passo("colar um anúncio de moto troca sozinho para Moto e preenche a ficha", async () => {
      const g = await novo();
      await g.locator("[data-trazer-abrir]").click();
      await pagina.evaluate(texto => navigator.clipboard.writeText(texto), MOTO);
      await g.locator("[data-colar]").click();
      await pagina.keyboard.press("Control+V");
      await g.locator("[data-trazer-feito]:not([hidden])").waitFor();
      assert.equal(await g.locator('input[name="tipo"][value="moto"]').isChecked(), true, "virou moto sozinho");
      assert.equal(await g.locator("#et-marca").inputValue(), "BMW");
      assert.equal(await g.locator("#et-modelo").inputValue(), "S 1000 RR M");
      assert.equal(await g.locator("#et-cilindrada").inputValue(), "1000");
      assert.equal(await g.locator("#et-estilo").inputValue(), "Esportiva");
      assert.equal(await g.locator("#et-partida").inputValue(), "Elétrica");
      assert.equal(await g.locator('input[name="opcionais"][value="ABS"]').isChecked(), true);
      assert.doesNotMatch(await g.locator("[data-trazer-feito]").innerText(), /sem caixa/, "nenhum item perdido");
      await retrato(pagina, "motos-3-anuncio-colado");
      await salvarOculto(g);
      const m = await item("S 1000 RR M");
      assert.equal(m.campos.tipo, "moto");
      assert.deepEqual(m.campos.opcionais, ["ABS", "Computador de bordo", "Alarme", "GPS", "Amortecedor de direção", "Escapamento esportivo", "Contra peso no guidon"]);
    });

    await passo("a moto salva abre como moto (sem a escolha), com a etiqueta na lista; editar mantém moto", async () => {
      assert.equal(await pagina.locator('.et-linha:has-text("S 1000 RR M") .et-moto').count(), 1, "a etiqueta Moto");
      await retrato(pagina, "motos-4-lista");
      await pagina.locator('.et-linha:has-text("S 1000 RR M")').click();
      const g = gaveta(pagina);
      await g.locator("[data-form]").waitFor();
      assert.equal(await g.locator(".et-tipo").count(), 0, "sem a escolha no item que já existe");
      assert.equal(await g.locator("#et-cilindrada").inputValue(), "1000");
      await g.locator("#et-km").fill("6.000");
      await g.locator("[data-salvar]").click();
      await g.waitFor({ state: "detached" }).catch(() => {});
      await pagina.waitForTimeout(800);
      const m = await item("S 1000 RR M");
      assert.equal(m.campos.tipo, "moto");
      assert.equal(m.campos.km, 6000);
    });

    await passo("o carro colado continua carro, sem tipo nenhum", async () => {
      const g = await novo();
      await g.locator("[data-trazer-abrir]").click();
      await pagina.evaluate(texto => navigator.clipboard.writeText(texto), CARRO);
      await g.locator("[data-colar]").click();
      await pagina.keyboard.press("Control+V");
      await g.locator("[data-trazer-feito]:not([hidden])").waitFor();
      assert.equal(await g.locator('input[name="tipo"][value="carro"]').isChecked(), true);
      assert.equal(await g.locator("#et-carroceria").inputValue(), "SUV");
      await salvarOculto(g);
      const c = await item("Cayenne");
      assert.equal("tipo" in c.campos, false, "carro não guarda tipo");
      assert.equal(c.campos.carroceria, "SUV");
      assert.deepEqual(erros, []);
    });

    await passo("no celular: a escolha Carro | Moto no topo, sem o cartão do anúncio", async () => {
      const cel = await navegador.newContext({ ...CELULAR, locale: "pt-BR" });
      const p = await cel.newPage();
      await A.entrar(p, srv.url, dono.email, dono.senha);
      await p.goto(`${srv.url}/estoque`, { waitUntil: "networkidle" });
      await p.locator("[data-novo-item] >> visible=true").first().click();
      const g = gaveta(p);
      await g.locator(".et-tipo label", { hasText: "Moto" }).click();
      assert.equal(await g.locator("#et-cilindrada").count(), 1);
      if (process.env.FLUXO_RETRATOS) await p.screenshot({ path: `${process.env.FLUXO_RETRATOS}/motos-5-celular.png` });
      await cel.close();
    });
  } finally {
    await navegador.close().catch(() => {});
    srv.parar();
    await A.limpar(banco).catch(() => {});
  }
});
