// Trazer do anúncio (src/modulos/estoque/webmotors.js): o texto copiado da página de um anúncio da WebMotors vira os
// campos do carro. O anúncio daqui é fictício, na mesma ordem da página (menus, ficha, FIPE, parecidos, itens).
import { test } from "node:test";
import { readFileSync } from "node:fs";
import assert from "node:assert/strict";
import { lerAnuncio, lerLink } from "../src/modulos/estoque/webmotors.js";

const PAGINA = readFileSync(new URL("./fixtures/anuncio-webmotors.txt", import.meta.url), "utf8").split("\n").filter(l => !l.startsWith("#")).join("\n").trim();

test("o anúncio copiado vira o carro: marca, modelo, versão, ficha, preço, opcionais e descrição", () => {
  const r = lerAnuncio(PAGINA);
  assert.equal(r.tipo, "anuncio");
  assert.deepEqual(r.campos, {
    marca: "Porsche", modelo: "Cayenne", versao: "3.0 V6 E-HYBRID PLATINUM TIPTRONIC", ano_fab: 2023, ano_modelo: 2024, km: 21500, cor: "Branco",
    cambio: "Automático", combustivel: "Híbrido", carroceria: "SUV", placa: "7",
    blindado: false, troca: true, revisoes: true, ipva: true, licenciado: true, unico_dono: true,
    opcionais: ["Teto solar", "Bancos de couro", "Câmera 360", "Faróis de LED", "Chave presencial"],
  });
  assert.equal(r.preco, 689900, "o Valor anunciado, não a FIPE nem os parecidos");
  assert.equal(r.descricao, "Carro de garagem, com todas as revisões na concessionária.\nPacote Sport Chrono e escapamento esportivo.\n\nItens: Bluetooth, Sensor de ponto cego.");
  assert.deepEqual(r.semCaixa, ["Bluetooth", "Sensor de ponto cego"]);
});

test("as grafias da conta valem; rótulo e valor na mesma linha também; Windows e espaços estranhos", () => {
  const r = lerAnuncio(PAGINA, { conhecidos: ["CAYENNE"] });
  assert.equal(r.campos.modelo, "CAYENNE", "a conta já escreve assim");
  const juntos = PAGINA.replace("Ano\n2023/2024", "Ano: 2023/2024").replace("KM\n21.500", "KM\t21.500").replace(/\n/g, "\r\n").replace("Final de placa", "Final de placa ");
  const j = lerAnuncio(juntos);
  assert.equal(j.campos.ano_modelo, 2024);
  assert.equal(j.campos.km, 21500);
  assert.equal(j.campos.placa, "7");
});

test("sem o 'Valor anunciado': o primeiro preço que não é FIPE nem parcela; sem preço, null", () => {
  assert.equal(lerAnuncio(PAGINA.replace("Valor anunciado\nR$ 689.900\n", "")).preco, 689900, "o das parcelas não conta; sobra o do Ver parcelas");
  assert.equal(lerAnuncio(PAGINA.replace(/R\$ [\d.]+/g, "")).preco, null);
});

test("marca e modelo numa linha só, e outras carrocerias e câmbios", () => {
  const r = lerAnuncio(["MERCEDES-BENZ GLC 300", "2.0 CGI GASOLINA 4MATIC 9G-TRONIC", "Ano", "2021", "Câmbio", "Automatizada", "Carroceria", "Sedã", "Combustível", "Gasolina e álcool"].join("\n"));
  assert.equal(r.campos.marca, "Mercedes-Benz");
  assert.equal(r.campos.modelo, "GLC 300");
  assert.equal(r.campos.ano_fab, 2021);
  assert.equal(r.campos.ano_modelo, 2021);
  assert.equal(r.campos.cambio, "Automatizado");
  assert.equal(r.campos.combustivel, "Flex");
});

test("o link sozinho: marca, modelo, versão (com o ponto de volta) e anos; texto qualquer: nada", () => {
  const l = lerAnuncio("https://www.webmotors.com.br/comprar/land-rover/range-rover-evoque/20-p250-gasolina-r-dynamic-se-automatico/4-portas/2023-2024/55555555?pos=a");
  assert.equal(l.tipo, "link");
  assert.deepEqual(l.campos, { marca: "Land Rover", modelo: "Range Rover Evoque", versao: "2.0 P250 GASOLINA R DYNAMIC SE AUTOMATICO", ano_fab: 2023, ano_modelo: 2024 });
  assert.equal(lerLink("https://www.webmotors.com.br/comprar/bmw/x1/20-turbo/4-portas/2022/1").campos.modelo, "X1");
  assert.deepEqual(lerAnuncio("Oi, tudo bem? Quero ver o carro."), { tipo: null, campos: {}, preco: null, descricao: "", semCaixa: [], achou: { ficha: false, itens: false, descricao: false } });
  assert.equal(lerAnuncio("").tipo, null);
});

test("o que veio da página (para a edição saber o que trocar)", () => {
  assert.deepEqual(lerAnuncio(PAGINA).achou, { ficha: true, itens: true, descricao: true });
  const soFicha = PAGINA.split("Sobre os diferenciais do anúncio")[0];
  assert.deepEqual(lerAnuncio(soFicha).achou, { ficha: true, itens: false, descricao: false }, "copiou só o começo da página: os itens e a descrição ficam como estão");
});

test("o quadro do vendedor não vira item, mesmo sem o 'Sobre o vendedor' na colagem (27/11/2026)", () => {
  const semTitulo = PAGINA.replace("Sobre o vendedor\nLoja de Teste\nSão Paulo, SP\n", "Loja de Teste\nSão Paulo, SP\nLoja fechada - Abre quarta às 9h00\n(11)\n9478\n");
  const r = lerAnuncio(semTitulo, { loja: "Loja de Teste" });
  assert.deepEqual(r.semCaixa, ["Bluetooth", "Sensor de ponto cego"], JSON.stringify(r.semCaixa));
  assert.match(r.descricao, /Itens: Bluetooth, Sensor de ponto cego\.$/);
  assert.deepEqual(r.campos.opcionais, ["Teto solar", "Bancos de couro", "Câmera 360", "Faróis de LED", "Chave presencial"]);
});

const MOTOS = readFileSync(new URL("./fixtures/anuncio-webmotors-moto.txt", import.meta.url), "utf8").split("\n").filter(l => !l.startsWith("#")).join("\n").split("=====");

test("moto (01/12/2026): a ficha de moto vira moto, com a cilindrada, o estilo e os itens; o resto vai para a descrição", () => {
  const bmw = lerAnuncio(MOTOS[0]);
  assert.equal(bmw.tipo, "anuncio");
  assert.deepEqual(bmw.campos, {
    tipo: "moto", marca: "BMW", modelo: "S 1000 RR M", ano_fab: 2024, ano_modelo: 2025, km: 5600, cor: "Verde-Prata",
    cilindrada: 1000, marchas: "6", motor: "4 tempos", refrigeracao: "Líquida", partida: "Elétrica", freios: "Disco/disco", alimentacao: "Injeção eletrônica", estilo: "Esportiva",
    opcionais: ["ABS", "Amortecedor de direção", "Computador de bordo", "Alarme", "Escapamento esportivo", "GPS", "Contra peso no guidon"],
  });
  assert.equal(bmw.preco, 119900, "o Valor anunciado colado na mesma linha");
  assert.match(bmw.descricao, /^Muito nova, quase 0 km\./);
  assert.deepEqual(bmw.semCaixa, [], "o marcador sozinho no fim da lista não vira item");
  const frase = lerAnuncio(MOTOS[1].replace("ABS\nSobre o vendedor", "ABS\nSobre esta moto\nAceito troca em moto de até R$ 20.000\nSobre o vendedor"));
  assert.match(frase.descricao, /Aceito troca em moto de até R\$ 20\.000/, "frase com preço no fim fica inteira");
  assert.doesNotMatch(bmw.descricao, /Itens:/);
  const xmax = lerAnuncio(MOTOS[1]);
  assert.equal(xmax.campos.tipo, "moto");
  assert.equal(xmax.campos.marchas, "Automático");
  assert.equal(xmax.campos.estilo, "Scooter");
  assert.equal(xmax.campos.cilindrada, 250);
  assert.deepEqual(xmax.campos.opcionais, ["ABS"]);
  assert.equal(xmax.preco, 26900);
  const ninja = lerAnuncio(MOTOS[2]);
  assert.equal(ninja.campos.marca, "Kawasaki", "o selo no meio não atrapalha");
  assert.equal(ninja.campos.modelo, "NINJA ZX-10R ABS".replace("NINJA", "Ninja"));
  assert.equal(ninja.campos.cor, undefined, "cor vazia no anúncio: não pega o rótulo seguinte");
  assert.equal(ninja.campos.refrigeracao, "Líquida");
  assert.equal(ninja.preco, 134990);
  for (const m of [bmw, xmax, ninja]) for (const k of ["cambio", "carroceria", "blindado"]) assert.equal(m.campos[k], undefined, k + " não é de moto");
});

test("moto: o link (com a cilindrada no lugar da versão)", () => {
  assert.deepEqual(lerLink("https://www.webmotors.com.br/comprar/ducati/scrambler-icon/801cc/2016/2908491").campos,
    { tipo: "moto", marca: "Ducati", modelo: "Scrambler Icon", cilindrada: 801, ano_fab: 2016, ano_modelo: 2016 });
  assert.equal(lerLink("https://www.webmotors.com.br/comprar/kawasaki/ninja-zx-10r-abs/998cc/2026-2027/3124964").campos.ano_modelo, 2027);
  assert.equal(lerLink("https://www.webmotors.com.br/comprar/bmw/x1/20-turbo/4-portas/2022/1").campos.tipo, undefined, "o de carro segue sem tipo");
});
