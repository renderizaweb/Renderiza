# Automotivo: prospecção

> Prefixo do ref: `AUT`. Fichas em [`leads/`](leads/), relatórios em [`lotes/`](lotes/), listas da varredura em
> [`dados/`](dados/). Regras da seção: [`../README.md`](../README.md).

Revendas e consultorias de carros **fora da Grande SP**, no perfil do Ricardo Motors. O ramo abriu em 08/12/2026 com o
lote 1: 10 potenciais e 7 de reserva, **nenhum abordado ainda** e nenhum no painel.

## A tese

- **O case: Ricardo Motors (RM Consult Car).** Consultor de carros premium e blindados em São Paulo, que chegou por
  indicação da Tata's Photo Art. Segundo o pedido de 08/12/2026, ele adora o site e o painel: é o case para as outras
  revendas. O que existe dele:
  - a demo: `demos/ricardo-motors/` (o site, feito à mão em 17/11/2026, com os 15 carros da Webmotors; o
    `painel.html`, com o protótipo do Estoque; a `ficha.md`, que conta como foi feito);
  - o vídeo do Estoque: `/gravacao/ricardo-motors-estoque.mp4` (38 s);
  - a proposta: `propostas/ricardo-motors.html` (`/proposta/ricardo-motors`);
  - o termo: `termos/clientes/ricardo-motors.json` (24/11/2026).
- **O perfil:** revenda ou consultoria multimarcas de uma loja só, nem pequena nem grande (as 10 do lote 1 têm de 40 a
  217 avaliações no Google e até uns 30 carros nos portais; a DUE, com 476, ficou na reserva por ser grande), que
  anuncia em portal e cuida do Instagram, **e não tem site funcionando**.
  O sinal mais forte é o do Ricardo: **pagou por um domínio e ficou sem site** (registrou e nunca abriu, ou o site caiu).
- **A oferta (a mesma do Ricardo, pelo termo dele):**
  - site por **R$ 399**, pago na entrega, em 5 dias úteis, com 30 dias de garantia;
  - painel opcional por **R$ 49/mês**, com o Meu site e o Estoque, a partir de 30 dias depois da entrega;
  - fora do escopo: a ligação automática com a Webmotors ou com outro portal.

  Preço nunca abaixo do mercado: o do Ricardo é o piso.

  **O Estoque está no ar com o Ricardo desde 26/11/2026.** O trilho dele está em `docs/entregas/ricardo-motors.md` e o
  módulo em `docs/painel-clientes/12-modulo-estoque.md`. Ele tem:
  - o "Trazer do anúncio": colar a página do anúncio da Webmotors, no computador;
  - até 20 fotos por carro;
  - os carros mais vistos nos Indicadores.

  Pelo que foi decidido em 24/11, a Renderiza cadastra o estoque inicial. *Correção de 09/12/2026: a versão de 08/12
  dizia que o Estoque era só protótipo, e não era.*
- **O que pode dar errado:**
  1. **Quase toda revenda média já tem site:** 86% das 959 lidas no lote 1 (abaixo). Quem não tem pode estar com um a
     caminho: a Priante registrou o domínio 6 dias antes da pesquisa.
  2. **Os sistemas de revenda** (Revenda Mais, AutoCerto, Altimus) entregam site e integração com os portais por
     mensalidade. Não competimos em integração: o nosso é a vitrine com a cara da loja, o WhatsApp com o carro na
     mensagem e o painel simples. Revenda que já assinou um sistema sai da lista (a Rocha Veículos saiu por isso).
  3. **O preço do painel:** os R$ 49 por mês do Ricardo ficaram muito abaixo do que os sistemas de revenda cobram. O
     plano da Boom com site, nota e integrador custa R$ 689 por mês, e o mais barato da Autoconf começa em R$ 399 (o
     [`mundo.md`](mundo.md), seção 7). O nosso faz menos, mas o dono compara a mensalidade. Fica como ponto para
     trabalhar em breve: em 09/12/2026 ficou combinado não mexer no preço agora.
  4. **Webmotors e OLX bloqueiam a leitura automática**: o anúncio na Webmotors, que é o sinal do Ricardo, só se confere
     no celular (o `metodo.md` diz como).

## O mercado (o que a varredura do lote 1 mostrou)

- 63 buscas no Google Maps em 21 cidades → 3.090 lugares → 1.237 no primeiro filtro (nota, avaliações, sem marca ou
  rede no nome) → **959 revendas abertas**, lidas uma a uma. Ficaram antes delas 196 que já mostravam um domínio no
  cartão do Maps e 82 que não eram revenda pela categoria ou deram erro na leitura (o `investigados.md` diz o que
  olhar delas).
- **823 (86%) têm domínio próprio.** Dos 819 sites testados, uns 330 são de sistemas de revenda (Revenda Mais 165,
  AutoCerto 139, Altimus 23) e 80 são WordPress.
- Quem fica sem site e tem o perfil é pouco: 155 passaram no filtro, 72 com Instagram ativo, 39 finalistas, 10 escolhidas.
- Os portais que dá para ler por robô: Mobiauto, Usadosbr, NaPista e CarroSP. Webmotors e OLX bloqueiam; o iCarros está
  com os classificados desligados (08/12/2026).

## A régua

| Critério | Por quê |
|---|---|
| Fora da Grande SP | não concorre com o Ricardo; o case dele pode ser mostrado |
| Revenda ou consultoria de carros (não concessionária de marca, não rede) | o perfil do Ricardo |
| 25+ avaliações no Google, nota 4,5+ | nem pequena demais; cliente satisfeito |
| **Nenhum site próprio funcionando**, conferido pelos 5 testes do `metodo.md` | é o que vamos vender |
| Instagram ativo (post nos últimos 45 dias), com estoque e loja de verdade | material para a demo e sinal de que investe na imagem |
| Anúncio em portal conferido na página da loja (nome, cidade e telefone batendo) | quem anuncia sabe o valor de uma vitrine |
| Não assinou sistema de revenda | a troca é difícil e o sistema já faz o site |

## Como pesquisar e como é a demo

- [`mundo.md`](mundo.md): o mundo da revenda e o dia a dia do Ricardo. Cobre de onde vem o dinheiro (margem, retorno
  do financiamento, consignação), os sistemas e os preços, o Renave, os blindados e o que isso muda para a Renderiza.
  **Leia antes de abordar ou de mexer na oferta.**
- [`metodo.md`](metodo.md): a varredura e a checagem de site à prova de erro, passo a passo, com os scripts.
- [`demo.md`](demo.md): a demo no modelo do Ricardo, o que ela precisa ter e o que falta para fazer em série.
- [`investigados.md`](investigados.md): quem foi olhado e não virou ficha (os que têm site, as 19 finalistas não
  escolhidas, os duvidosos). **Olhe antes de uma leva nova.**
- [`dados/`](dados/): os 1.118 lugares de carro lidos no lote 1 (as 959 revendas e os que pararam antes), com a etapa
  em que cada um parou e o motivo. Os scripts que geram cada etapa estão em `ferramentas/prospeccao/automotivo/`.

## Os leads

<!-- indice-leads:inicio -->
| Ref | Lead | Onde | Status | Próximo passo | Atualizado |
|---|---|---|---|---|---|
| AUT-001 | [Priante Autos](leads/aut-001-priante-autos.md) | Jardim Satélite · São José dos Campos (SP) | potencial | conferir no celular a bio e a Webmotors; seguindo sem site, é a primeira demo do ramo | 2026-12-08 |
| AUT-002 | [DM Concept Cars](leads/aut-002-dm-concept-cars.md) | São Dimas · Piracicaba (SP) | potencial | conferir no celular a bio e a Webmotors; seguindo sem site, demo no modelo do Ricardo (2ª do ramo) | 2026-12-08 |
| AUT-003 | [Paganini Consultoria Automotiva](leads/aut-003-paganini-consultoria.md) | Cidade Nova · Belo Horizonte (MG) | potencial | conferir no celular a bio; seguindo sem site, demo de consultoria (3ª do ramo) | 2026-12-08 |
| AUT-004 | [Toretto Multimarcas](leads/aut-004-toretto-multimarcas.md) | Sagrada Família · Belo Horizonte (MG) | potencial | conferir no celular a bio e a Webmotors; depois, demo com o estoque da Usadosbr | 2026-12-08 |
| AUT-005 | [PW Automóveis](leads/aut-005-pw-automoveis.md) | De Fátima · Serra (ES) | potencial | conferir no celular a bio e a Webmotors; demo com as fotos dos portais (os posts são arte) | 2026-12-08 |
| AUT-006 | [Global Multimarcas](leads/aut-006-global-multimarcas-udi.md) | Brasil · Uberlândia (MG) | potencial | conferir no celular a bio e a Webmotors; perguntar se o globalmultimarcas.com é dela | 2026-12-08 |
| AUT-007 | [Jhonny Schiavo Multimarcas](leads/aut-007-jhonny-schiavo-multimarcas.md) | Jardim América · Bauru (SP) | potencial | conferir no celular a bio e a Webmotors; depois, demo com o estoque do CarroSP | 2026-12-08 |
| AUT-008 | [TS Car Veículos](leads/aut-008-ts-car-veiculos.md) | Jardim Leonor · Londrina (PR) | potencial | conferir no celular a bio e se anuncia na Webmotors; depois, demo com os carros do Instagram | 2026-12-08 |
| AUT-009 | [Dashem Auto](leads/aut-009-dashem-auto.md) | Tijuca · Rio de Janeiro (RJ) | potencial | conferir no celular a bio, o endereço atual e a Webmotors; demo com as fotos do showroom | 2026-12-08 |
| AUT-010 | [BH Minas Veículos](leads/aut-010-bh-minas-veiculos.md) | Jardim Industrial · Contagem (MG) | potencial | conferir no celular a bio e a Webmotors; a Barbosa (AUT-011) pode entrar no lugar desta | 2026-12-08 |
| AUT-011 | [Barbosa Multimarcas](leads/aut-011-barbosa-multimarcas.md) | Caiçaras · Belo Horizonte (MG) | reserva | abrir barbosaconsultoria.com.br no celular; se não for dela, entra no lugar da BH Minas (AUT-010) | 2026-12-08 |
| AUT-012 | [Junior Veículos](leads/aut-012-junior-veiculos-es.md) | República · Vitória (ES) | reserva | achar no celular o anúncio dela na Webmotors ou na OLX; achando, pode subir para potencial | 2026-12-08 |
| AUT-013 | [Moreto Multimarcas](leads/aut-013-moreto-multimarcas.md) | Jardim São Vicente · São José dos Campos (SP) | reserva | esperar o resultado da Priante (AUT-001), da mesma cidade | 2026-12-08 |
| AUT-014 | [DUE Consultoria de Veículos](leads/aut-014-due-consultoria.md) | Granada · Uberlândia (MG) | reserva | abrir o Instagram e a bio no celular; esperar o resultado da Global (AUT-006), da mesma cidade | 2026-12-08 |
| AUT-015 | [HRB Consultoria Automotiva](leads/aut-015-hrb-consultoria.md) | São José do Rio Preto (SP) | reserva | reserva; reavaliar se o Instagram crescer | 2026-12-08 |
| AUT-016 | [Ustulin Multimarcas](leads/aut-016-ustulin-multimarcas.md) | Cabreúva · Campo Grande (MS) | reserva | abrir o Linktree no celular (pode ter link de site); reserva por ser estoque popular | 2026-12-08 |
| AUT-017 | [Costa Azul Veículos](leads/aut-017-costa-azul-veiculos.md) | Vila Real · Balneário Camboriú (SC) | reserva | reserva; reavaliar se o Instagram passar a postar | 2026-12-08 |
<!-- indice-leads:fim -->

A tabela é gerada pelo `ferramentas/prospeccao/indice.py` a partir das fichas.

## Próximos passos do ramo

1. **Antes de abordar cada uma (2 minutos no celular):** abrir a bio do Instagram e procurar a loja na Webmotors. Se a
   bio tiver link de site próprio, ela sai (status `descartado`, com o motivo na ficha).
2. **Quando der, as perguntas ao Ricardo** (`mundo.md`, seção 8): confirmam o que a pesquisa não conseguiu provar. O
   preço do painel fica para depois ("O que pode dar errado", item 3).
3. **Demos das 3 primeiras** no modelo do Ricardo: Priante (AUT-001), DM Concept (AUT-002) e Paganini (AUT-003). A Priante
   primeiro: registrou o domínio em 02/12/2026 e pode contratar outra pessoa a qualquer momento. Três das dez são da
   região de BH (AUT-003, AUT-004 e AUT-010): uma de cada vez, sem citar uma para a outra.
4. **Cadastrar no painel** só quando for decidido trabalhar o lead (o passo a passo está no `../README.md`).
5. **Lote 2:** primeiro o que o lote 1 não chegou a olhar (o fim do `investigados.md`: 9 consultorias de carro que o
   filtro tirou pela categoria, duas revendas de Balneário Camboriú com o site do Google quebrado, 7 sites que não
   foram abertos no navegador, 11 lugares com erro de leitura) e as 19 finalistas sem motivo registrado; depois,
   outras cidades (as 21 do lote 1 estão no `metodo.md`).

## Histórico do ramo

- 2026-12-08 · Lote 1 ([`lotes/2026-12-08-lote-01.md`](lotes/2026-12-08-lote-01.md)). A primeira versão, do mesmo dia,
  punha em 1º a Eurocar Multimarcas, que tem site (`eurocarmultimarcas.com`): a checagem olhava um domínio só. A lista
  foi refeita com a checagem à prova de erro (41 a 56 nomes por loja, 5 testes): 10 potenciais e 7 de reserva.
- 2026-12-08 · A seção `prospeccao/` foi criada: o relatório saiu de `docs/nichos/automotivo-lote1.md` e cada lead
  ganhou uma ficha.
- 2026-12-09 · O [`mundo.md`](mundo.md) entrou com a pesquisa do dia a dia da revenda. A tese foi corrigida: o
  Estoque já está no ar com o Ricardo. O preço do painel ficou como ponto para trabalhar em breve, sem mudança agora.
