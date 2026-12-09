# Políticos: prospecção

> Prefixo do ref: `POL`. Fichas em [`leads/`](leads/), relatórios em [`lotes/`](lotes/), listas da varredura em
> [`dados/`](dados/). Regras da seção: [`../README.md`](../README.md).

Vereadores e deputados estaduais **jovens**, no perfil do Mateuzinho Silva. O ramo abriu em 08/12/2026 com o lote 1:
10 potenciais e 6 de reserva, **nenhum abordado ainda** e nenhum no painel.

## A tese

- **O case: Mateuzinho Silva** (vereador, PL, Itapevi-SP, 2º mais votado em 2024), que chegou por indicação e **topou a
  proposta em 14/11/2026**. O que existe dele:
  - a pesquisa do nicho: `docs/nichos/vereadores.md` (quem é, como vereadores aparecem na internet, a lei, a base da
    demo e o que propor);
  - a demo: `demos/vereador-mateuzinho-silva/` (o `demo.json`, os dados públicos em `dados/` e a `ficha.md`, que conta
    como foi feita e como gerar de novo), feita com `ferramentas/demo/gerar-vereador.py`;
  - a proposta: `propostas/vereador-mateuzinho-silva.html` e o `proposta.md` da demo; o contrato:
    `contratos/vereador-mateuzinho-silva.html`.
- **O produto:** a página do mandato com um **portal de pedidos** integrado (o morador abre um pedido do bairro, com foto
  e local, recebe um protocolo e acompanha; a equipe do gabinete cuida da fila) e o **mandato em números** (as
  proposituras da Câmara). O detalhe está nas seções 5 e 6 de `vereadores.md` e no `demo.md` deste ramo.
- **O perfil:** até 30 anos na eleição, entre os 3 mais votados da cidade, em cidade com 40 mil ou mais votos nominais
  para vereador, com Instagram de rua (buraco, posto, escola, "pedido atendido", requerimento com número) e **sem site, ou
  com site parado, de campanha ou fora do ar**, conferido.
- **A oferta (a do Mateuzinho, pela `ficha.md` da demo dele):**
  - 60 h de trabalho, a R$ 75/h de tabela (R$ 4.500), ou R$ 55/h por indicação (R$ 3.300);
  - manutenção por mês: Essencial R$ 350, Gabinete R$ 590, Mandato R$ 990;
  - para deputado (mais cidades, mais pedidos), a proposta é maior: dimensionar caso a caso.

  Preço nunca abaixo do mercado: o do Mateuzinho é o piso.
- **O que pode dar errado** (o detalhe está na seção 4 de `vereadores.md`):
  1. **A lei eleitoral:** fora da campanha, o site do mandato pode mostrar o que o vereador faz, mas sem pedido de voto,
     número de urna ou "candidato" (Lei 9.504/97, art. 36-A). Na campanha, o site precisa ser comunicado à Justiça
     Eleitoral e hospedado em provedor no Brasil (art. 57-B): ver com o advogado eleitoral antes de 2028.
  2. **LGPD:** opinião política é dado sensível. O cadastro do morador serve para atender o pedido, com aceite próprio, e
     não vira lista de campanha sem outro consentimento.
  3. **Dinheiro público:** o site é pago pelo vereador, não pela verba do gabinete (impessoalidade, Constituição, art. 37,
     § 1º).
  4. **Imagem da Renderiza:** lead com investigação, notícia policial ou ação do MP na família fica de fora (abaixo, a
     régua). O próprio Mateuzinho é irmão do vice-prefeito de Itapevi (ficha da demo dele): o que pôs a Rafaela de
     Nilda (POL-011) na reserva não foi só o parentesco provável com a prefeita, foi a ação do MP por nepotismo na
     família da prefeita (a ficha dela explica, e o parentesco não está escrito em nenhuma fonte).
  5. **O acesso:** vereador quase nunca lê a própria mensagem. Quem filtra é o assessor de comunicação e o chefe de
     gabinete (o "Como abordar" de cada ficha e a seção 5 do relatório do lote 1).

## A régua

| Critério | Por quê |
|---|---|
| Até 30 anos na eleição de 2024 (06/10/2024); deputado estadual, até 30 na de 2026 | o perfil do Mateuzinho; jovem usa o Instagram como prestação de contas |
| Entre os 3 mais votados da cidade | tem base, tem equipe e quer crescer (reeleição ou deputado em 2028/2030) |
| Cidade com 40 mil ou mais votos nominais para vereador | Câmara com estrutura de gabinete; cidade grande o bastante para a demanda de bairro |
| Instagram ativo, com rua: buraco, posto, escola, enchente, "pedido atendido", requerimento | é o conteúdo que vira o portal ("pedido → indicação → resultado") |
| Sem site, ou site parado, de campanha ou fora do ar, **conferido** (o `metodo.md` diz como) | é o que vamos vender |
| Fora: influenciador ideológico, investigação, notícia policial, ação do MP na família | o primeiro já tem equipe e não vive de zeladoria; o resto é risco para a Renderiza |

## Como pesquisar e como é a demo

- [`mundo.md`](mundo.md): o mundo do gabinete. Explica o que é indicação, requerimento, moção e ofício, a semana do
  vereador, a equipe, os sistemas da Câmara e da Prefeitura, as verbas e as emendas. Traz também os **concorrentes,
  com preço**: o Gabinete Online cobra de R$ 299 a R$ 599 por mês para vereador. **Leia antes de abordar ou de mexer
  na oferta.** Ele corrige a seção 3 de `docs/nichos/vereadores.md`, que dizia não haver sistema de gabinete conhecido.
- [`metodo.md`](metodo.md): os dados abertos do TSE, o Instagram, a checagem de site e as notícias, passo a passo.
- [`demo.md`](demo.md): a demo no modelo do Mateuzinho e o que muda de um político para outro.
- [`investigados.md`](investigados.md): quem foi olhado e ficou de fora, com o motivo. **Olhe antes de uma leva nova.**
- [`dados/`](dados/): os 109 vereadores do corte do TSE (108 sem o Mateuzinho) e os 45 deputados jovens eleitos em
  2026, com o Instagram e a etapa em que cada um parou (lote 1). Os scripts que geram cada etapa estão em
  `ferramentas/prospeccao/politicos/`.

## Os leads

<!-- indice-leads:inicio colunas=cargo,partido -->
| Ref | Lead | Cargo | Partido | Onde | Status | Próximo passo | Atualizado |
|---|---|---|---|---|---|---|---|
| POL-001 | [Guilherme BKS Burcão](leads/pol-001-vereador-guilherme-burcao.md) | vereador | DC | Marília (SP) | potencial | achar o sistema de proposituras da Câmara de Marília e montar a demo (a 1ª do ramo) | 2026-12-08 |
| POL-002 | [Caio Ferraz](leads/pol-002-vereador-caio-ferraz.md) | vereador | Podemos | Linhares (ES) | potencial | demo no modelo do Mateuzinho (a 2ª do ramo); descobrir quem é o contato técnico do domínio | 2026-12-08 |
| POL-003 | [Victor Forte](leads/pol-003-vereador-victor-forte.md) | vereador | Republicanos | Balneário Camboriú (SC) | potencial | demo (a 3ª do ramo), com a página nos fatos; o gancho é o domínio parado | 2026-12-08 |
| POL-004 | [João do Social](leads/pol-004-deputado-joao-do-social.md) | deputado estadual eleito | Avante | Brumadinho e região (MG) | potencial | demo antes da posse (01/02/2027), com o portal de casos por cidade | 2026-12-08 |
| POL-005 | [Lucas Novak](leads/pol-005-vereador-lucas-novak.md) | vereador | PL | São José dos Pinhais (PR) | potencial | demo; pedir ao Mateuzinho a indicação depois de entregue o site dele | 2026-12-08 |
| POL-006 | [Heldinho Moura](leads/pol-006-vereador-heldinho-moura.md) | vereador | União | Camaragibe (PE) | potencial | achar o sistema de proposituras e o contato do gabinete na Câmara de Camaragibe | 2026-12-08 |
| POL-007 | [Murilinho do Povo](leads/pol-007-vereador-murilinho-do-povo.md) | vereador | PSB | Abreu e Lima (PE) | potencial | perguntar na primeira mensagem se o murilofilho.online é dele e se alguém já faz o site | 2026-12-08 |
| POL-008 | [Raphael Gustavo](leads/pol-008-vereador-raphael-gustavo.md) | vereador | PSD | Viçosa (MG) | potencial | demo enxuta (a cidade é a menor da lista), com o Silvestre | 2026-12-08 |
| POL-009 | [João Victor Gasparini](leads/pol-009-vereador-joao-victor-gasparini.md) | vereador | União | Mogi Mirim (SP) | potencial | ler o sistema de proposituras da Câmara de Mogi Mirim antes de decidir a demo | 2026-12-08 |
| POL-010 | [Esther Moraes](leads/pol-010-vereadora-esther-moraes.md) | vereadora | PV | Santa Bárbara d'Oeste (SP) | potencial | perguntar quem fez o site da campanha e se ela ainda paga por ele | 2026-12-08 |
| POL-012 | [Guilherme Zafani](leads/pol-012-vereador-guilherme-zafani.md) | vereador | PP | Várzea Paulista (SP) | reserva | descobrir de quem é o zafani.com.br e reler o Instagram (muito post pessoal) | 2026-12-08 |
| POL-011 | [Rafaela de Nilda](leads/pol-011-vereadora-rafaela-de-nilda.md) | vereadora | Solidariedade | Parnamirim (RN) | reserva | decidir se o caso de nepotismo na família da prefeita é um risco aceitável; se for, sobe para potencial | 2026-12-08 |
| POL-014 | [Gabriel Belém](leads/pol-014-vereador-gabriel-belem.md) | vereador | PSB | Jacareí (SP) | reserva | oferecer só o portal e o painel, quando o portal já existir num cliente | 2026-12-08 |
| POL-013 | [Thamires Rangel](leads/pol-013-vereadora-thamires-rangel.md) | vereadora | PMB | Campos dos Goytacazes (RJ) | reserva | ver se ela voltou a postar; só entra com pedido de bairro no Instagram | 2026-12-08 |
| POL-015 | [Walker Bombeiro da Libras](leads/pol-015-vereador-walker-bombeiro-da-libras.md) | vereador | PL | Franca (SP) | reserva | fica de fora enquanto o Instagram for de influenciador; reler numa leva nova | 2026-12-08 |
| POL-016 | [Osmar Teixeira](leads/pol-016-deputado-osmar-teixeira.md) | deputado estadual eleito | Podemos | Itajaí (SC) | reserva | conferir o site; só entra se a equipe da página de notícias não fizer o site dele | 2026-12-08 |
<!-- indice-leads:fim -->

A tabela é gerada pelo `ferramentas/prospeccao/indice.py` a partir das fichas.

## Próximos passos do ramo

1. **Demos dos 3 primeiros** no modelo do Mateuzinho, com os pedidos que cada um já postou: Burcão (POL-001), Caio
   Ferraz (POL-002) e Victor Forte (POL-003). **O João do Social (POL-004) em seguida**, por causa da posse em
   01/02/2027: o gabinete novo se monta em dezembro e janeiro.
2. **O momento:** o recesso da maioria das Câmaras começa na segunda quinzena de dezembro, quando o gabinete planeja
   2027.
3. **Pedir ao Mateuzinho, depois de entregue, que indique** o Lucas Novak (POL-005, do PL como ele) e, talvez, o Victor
   Forte (POL-003: eleito vereador pelo PL, saiu a deputado em 2026 pelo Republicanos).
4. **Cadastrar no painel** só quando for decidido trabalhar o lead (o passo a passo está no `../README.md`).
5. **Lote 2:** o fim do `investigados.md` lista, em ordem, o que ainda não foi olhado: o João Delaroli (Itaboraí, o mais
   votado da cidade, com o Instagram não lido) primeiro; depois os 16 com o Instagram não lido, os 26 sem Instagram
   declarado, os 50 ativos que não foram finalistas e os 38 deputados vistos só na lista, todos nos CSVs de `dados/`.

## Histórico do ramo

- 2026-12-08 · Lote 1 ([`lotes/2026-12-08-lote-01.md`](lotes/2026-12-08-lote-01.md)). A primeira versão, do mesmo dia,
  procurou o site só nos domínios óbvios e deixou quase todos como "não achei". A lista foi refeita com 234 a 466 nomes
  de domínio por político e o registro.br: 10 potenciais e 6 de reserva. A Rafaela de Nilda saiu para a reserva e o
  Raphael Gustavo entrou.
- 2026-12-08 · A seção `prospeccao/` foi criada: o relatório saiu de `docs/nichos/vereadores-lote1.md` e cada político
  ganhou uma ficha. A pesquisa do nicho (`docs/nichos/vereadores.md`) continua onde está.
- 2026-12-09 · O [`mundo.md`](mundo.md) entrou com o dia a dia do gabinete e os concorrentes. A manutenção (R$ 350
  a R$ 990 por mês) não fica abaixo do mercado: o Gabinete Online cobra de R$ 299 a R$ 599 do vereador e de R$ 829 a
  R$ 997 do deputado, sem o site.
