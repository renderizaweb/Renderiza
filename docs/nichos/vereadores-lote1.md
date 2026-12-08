# Vereadores e deputados jovens: lote 1 (08/12/2026)

Pedido do Kaue (08/12/2026): achar **10 políticos jovens com o perfil do Mateuzinho Silva** (PL, Itapevi, 2º mais
votado, que topou a proposta em 14/11/2026). O perfil: está na rua, mostra o que faz, **não tem site ou tem um site
ruim**, e faria sentido para ele um **portal integrado ao site** em que o morador abre um pedido e a equipe do gabinete
acompanha, com os indicadores do mandato. Vale vereador ou deputado estadual, do interior de SP ou de outro estado.

O nicho, a lei e a proposta do Mateuzinho estão em `docs/nichos/vereadores.md`. A demo e a proposta dele estão em
`demos/vereador-mateuzinho-silva/` (valores na `ficha.md`: 60 h, R$ 75/h de tabela, R$ 4.500, ou R$ 55/h por
indicação, R$ 3.300; manutenção de R$ 350, R$ 590 ou R$ 990 por mês).

## 1. A régua

| Critério | Por quê |
|---|---|
| Até 30 anos na eleição de 2024 (06/10/2024) | o perfil do Mateuzinho; jovem usa o Instagram como prestação de contas |
| Entre os 3 mais votados da cidade | tem base, tem equipe e quer crescer (reeleição ou deputado em 2028/2030) |
| Cidade com 40 mil+ votos nominais para vereador | Câmara com estrutura de gabinete; cidade grande o bastante para a demanda de bairro |
| Instagram ativo, com rua: buraco, posto, escola, enchente, "pedido atendido", requerimento | é o conteúdo que vira o portal ("pedido → indicação → resultado") |
| Sem site, ou site parado, de campanha ou fora do ar | o que vamos vender |
| Fora: influenciador ideológico, investigação, notícia policial | o primeiro já tem equipe e não vive de zeladoria; o resto é risco para a Renderiza |

## 2. Como achei (dados abertos do TSE)

1. **Candidatos e votos de 2024** (`consulta_cand_2024` e `votacao_candidato_munzona_2024`, 1º turno, vereador):
   58.153 vereadores eleitos → **4.260** com até 30 anos → **1.370** entre os 3 mais votados da cidade → **109** em
   cidades com 40 mil ou mais votos nominais para vereador.
2. **Redes declaradas ao TSE** (`rede_social_candidato_2024`): 82 dos 108 com Instagram; o embed público de cada um
   (seguidores, 6 últimos posts com data e legenda). **64 ativos**, lidos um a um.
3. **Site:** os domínios óbvios testados no DNS e abertos (o nome, `vereador<nome>`, `.com` e `.com.br`).
4. **Deputados estaduais eleitos em 2026** (`consulta_cand_2026`): 45 com até 30 anos. Quase todos são grandes
   influenciadores ou de família política com estrutura própria; um entrou (o nº 10).
5. Cada finalista conferido: as legendas, a cidade, o partido, se o site é mesmo dele e notícias (busca na web).

## 3. Os 10

Ordem: o mais parecido com o Mateuzinho primeiro. Idade na eleição de 2024. Instagram lido em 08/12/2026.

### 1. Guilherme BKS Burcão · Marília (SP) · DC
- **Dados:** Guilherme Fernandes dos Reis, 30 anos. **2º mais votado** de 17, 3.420 votos (de 108.852).
- **Instagram:** [@guilhermebksburcao](https://www.instagram.com/guilhermebksburcao/), 19 mil seguidores, 2.510 posts.
- **O que mostra:** é o formato do Mateuzinho. "✅ PEDIDO ATENDIDO! INICIOU A REFORMA DO POSTO DE SAÚDE DA FAZENDA DO
  ESTADO" (01/12); "🚨 6 MESES DE COBRANÇA … operação tapa-buracos nos bairros Montana, Maracá e Trieste" (29/11); "três
  requerimentos importantes" na tribuna (03/12); a obra da escola estadual do Padre Nóbrega (04/12). É azulejista de
  profissão (post de 01/12).
- **Site:** não achei.
- **Por que:** o pedido, a cobrança e o resultado já estão no Instagram, com bairro e prazo ("6 meses"). O portal
  mostra isso no mapa e o painel conta os dias de cada pedido.
- **Conferir:** o telefone do gabinete na Câmara de Marília (a busca não achou).

### 2. Esther Moraes · Santa Bárbara d'Oeste (SP) · PV
- **Dados:** Esther Galina da Silva de Moraes, 25 anos. **1ª mais votada** de 19, 3.355 votos (de 90.733). Foi
  candidata a deputada estadual em 2026 e não se elegeu.
- **Instagram:** [@esthermoraes](https://www.instagram.com/esthermoraes/), 14,6 mil seguidores, 1.563 posts.
- **O que mostra:** as enchentes desta semana ("URGENTE 🚨 Moradores da região do Conceição devem levantar seus móveis
  … Acionamos Defesa Civil", 07/12) e o resultado da cobrança: "Depois de muita cobrança do nosso mandato, a Prefeitura
  publicou o Decreto nº 7.827/2026, que cria o Plano de Contingência" (02/12).
- **Site:** `esthermoraes.com` ainda é o **site da campanha de 2026** ("Candidata a Deputada Estadual · 43043",
  "VOTE 43043"). Fora da campanha ele precisa virar site de mandato (sem número e sem "vote").
- **Por que:** ela já pagou por um site e ele ficou velho; a cidade tem pauta de chuva, que pede canal de pedido com
  foto e localização.
- **Contato:** Câmara (19) 3459-8900 (o número do Diário Oficial da Câmara), pedir o gabinete.

### 3. Victor Forte · Balneário Camboriú (SC) · eleito pelo PL
- **Dados:** Victor Hugo Silva Forte, 27 anos. **2º mais votado** de 19, 2.888 votos (de 66.054). Saiu candidato em
  2026 e ficou suplente (no levantamento anterior, já pelo Republicanos: confirmar o partido hoje).
- **Instagram:** [@victorhugoforte](https://www.instagram.com/victorhugoforte/), 33,5 mil seguidores, 1.395 posts.
- **O que mostra:** fiscalização em tom de oposição ("isso a Prefa não posta no Instagram", 25/11; "Aposto: vai ser
  inaugurada em ano eleitoral", 30/11).
- **Site:** **`victorforte.com.br` está registrado e parado** (página de domínio estacionado da Hostinger). Ele já quis
  um site.
- **Por que:** o domínio comprado é o sinal mais claro da lista. O portal encaixa em "denúncia do bairro" com foto e
  acompanhamento.
- **Cuidado:** o tom dele é combativo; a página fica nos fatos (o pedido, a data, a resposta).

### 4. Caio Ferraz · Linhares (ES) · Podemos
- **Dados:** Caio Ferraz Ramos, 26 anos. **1º mais votado** de 17, 2.385 votos (de 81.902), primeiro mandato.
- **Instagram:** [@caioferrazr](https://www.instagram.com/caioferrazr/), 18 mil seguidores, 845 posts.
- **O que mostra:** "Esgoto correndo a céu aberto e sendo despejado diretamente no Rio Pequeno … Estivemos no bairro
  Vila Capixaba" (04/12); a Unidade de Saúde Nozinho Corrêa, em Bebedouro, "uma das entregas mais importantes do nosso
  mandato" (02/12).
- **Site:** não achei um que abra. `caioferraz.com.br` existe no DNS mas não abre (erro de certificado) e
  `caioferraz.com` mostra "Website congelado". **Não confirmei que algum dos dois é dele.**
- **Por que:** denúncia com bairro e entrega com nome: é o "pedido → resultado".

### 5. Lucas Novak · São José dos Pinhais (PR) · PL
- **Dados:** Lucas Leoncio da Costa Novak, 30 anos. **2º mais votado** de 21, 3.368 votos (de 144.944).
- **Instagram:** [@lucasnovaksjp](https://www.instagram.com/lucasnovaksjp/), 12,7 mil seguidores, 364 posts.
- **O que mostra:** a UBS Cachoeira, "com previsão de entrega em janeiro de 2027" (07/12); "Compromisso feito e agora
  sendo executado, hoje mesmo começou a capa asfáltica no campestre da Faxina" (27/11); a nova ponte da balsa (26/11).
- **Site:** não achei (`lucasnovak.com` é de outra pessoa).
- **Por que:** mesmo partido do Mateuzinho: o case dele vale como referência. A cidade é a maior da lista.
- **Contato:** Câmara (41) 3299-6506 (fonte antiga: confirmar), Rua Veríssimo Marques, 699.

### 6. Murilinho do Povo · Abreu e Lima (PE) · PSB
- **Dados:** Murilo Vieira dos Santos Junior, 23 anos. **2º mais votado** de 13, 2.327 votos (de 61.221).
- **Instagram:** [@vermurilofilho](https://www.instagram.com/vermurilofilho/), 8,2 mil seguidores, 643 posts.
- **O que mostra:** o mais "de rua" da lista. "Abreu e Lima inteira está sofrendo com a falta de água. Estou cobrando
  providências" (07/12); "Atendendo ao chamado dos moradores" (06/12); o projeto **Caminhos do Povo**, "sem recursos da
  Prefeitura, mas com a união e a força do povo" (05/12); a reposição do calçamento da Rua Redenção (01/12).
- **Site:** não achei (`murilofilho.com` é de outra pessoa).
- **Por que:** ele já usa a palavra "chamado". O portal é o "Caminhos do Povo" com protocolo.
- **Conferir:** a mãe aparece nas entregas ("Hoje é com Mainha", 19/11): ver se ela tem cargo.

### 7. Heldinho Moura · Camaragibe (PE) · União
- **Dados:** Helder José Moura de Oliveira Filho, 27 anos. **1º mais votado** de 13, 3.421 votos (de 93.861).
- **Instagram:** [@heldinhomoura](https://www.instagram.com/heldinhomoura/), 9 mil seguidores, 620 posts.
- **O que mostra:** "Aprovamos … um requerimento solicitando a construção de uma praça ao lado do CEMEC, em Vera Cruz"
  (17/11); a obra da estrada de Aldeia (25/11); a escolinha de futebol do Loteamento Nazaré (24/11).
- **Site:** não achei.
- **Por que:** requerimento com nome do lugar, obra acompanhada e projeto social: dá o mapa e o "mandato em números".

### 8. Rafaela de Nilda · Parnamirim (RN) · Solidariedade
- **Dados:** Raphaela da Silva Cruz, 26 anos. **2ª mais votada** de 21, 2.305 votos (de 101.113).
- **Instagram:** [@rafaeladenilda](https://www.instagram.com/rafaeladenilda/), 24,8 mil seguidores, 1.129 posts.
- **O que mostra:** a 2ª edição do **Natal Encantado da Tia Rafa**, com inscrição e retirada de pulseiras no Plenarinho
  da Câmara (04 e 07/12); a entrega do CRAS de Nova Parnamirim (04/12); o Dia da Pessoa com Deficiência (03/12).
- **Site:** não achei.
- **Por que:** além dos pedidos, ela faz eventos com inscrição de famílias. O portal faz as duas coisas (inscrição e
  pedido), e o painel mostra quantas famílias foram atendidas.
- **Cuidado:** inscrição de crianças pede aceite dos pais e cuidado com a LGPD.

### 9. João Victor Gasparini · Mogi Mirim (SP) · União
- **Dados:** João Victor Coutinho Gasparini, 23 anos. **2º mais votado** de 17, 1.686 votos (de 42.874).
- **Instagram:** [@jvgasparini_](https://www.instagram.com/jvgasparini_/), 12,4 mil seguidores, 1.984 posts.
- **O que mostra:** "Discutir o que importa: atraso nos pagamentos da Saúde" (07/12) e a agenda da cidade. As legendas
  são curtas: menos pedido de bairro que os outros.
- **Site:** não achei.
- **Por que:** jovem, ativo e no interior de SP, perto para uma visita. É o mais fraco dos 10 no conteúdo de rua.

### 10. João do Social · deputado estadual eleito (MG) · Avante
- **Dados:** João Vitor Kallel dos Santos Dias, 29 anos. **Eleito deputado estadual em 2026** com 69.333 votos, o
  mais votado em 7 cidades, entre elas Brumadinho, Mário Campos, Rio Acima, Raposos e Bonfim (Congresso em Foco).
  Toma posse em 01/02/2027.
- **Instagram:** [@joaosantosdosocial](https://www.instagram.com/joaosantosdosocial/), 59 mil seguidores, 648 posts.
- **O que mostra:** a causa dos atingidos de Brumadinho: o auxílio emergencial, o pagamento atrasado ("ATUALIZAÇÃO
  SOBRE O PAGAMENTO DO AUXÍLIO EMERGENCIAL", 04/12), "De Brasília à Alemanha, nossa luta por Brumadinho" (03/12).
- **Site:** não achei (`joaodosocial.com.br` e `deputadojoaodosocial.com.br` nem existem).
- **Por que:** **a janela da posse**: o gabinete novo se monta em dezembro e janeiro. Os atingidos precisam de um canal
  para registrar o caso e acompanhar; o painel mostra quantos casos, por cidade. É o portal com a maior demanda real.
- **Cuidado:** é deputado, não vereador: a proposta é maior (7 cidades, mais pedidos) e o preço também.

## 4. Reserva

| Nome | Cidade | Por que ficou de fora |
|---|---|---|
| Thamires Rangel (PMB, 18 anos na eleição) | Campos dos Goytacazes (RJ), 2ª de 25, 5.483 votos | foi subsecretária estadual de Ambiente até o fim de abril e posta pouco (5 posts de abril a novembro) |
| Guilherme Zafani (PP, 29) | Várzea Paulista (SP), 1º de 13, 2.117 votos | mistura muito post pessoal; acompanhou as enchentes do Jardim Promeca (26/11); `zafani.com` não confirmado |
| Raphael Gustavo (PSD, 30) | Viçosa (MG), 1º de 15, 1.718 votos | bom (iluminação da praça do Silvestre, Instituto Seja Luz), cidade menor |
| Gabriel Belém (PSB, 25) | Jacareí (SP), 2º de 13, 3.478 votos | **já tem site de mandato completo** (`gabrielbelem.com.br`): só o portal e o painel |
| Walker Bombeiro da Libras (PL, 28) | Franca (SP), 1º de 15, 5.139 votos | perfil de influenciador |
| Osmar Teixeira (Podemos, 28) | deputado estadual eleito (SC), Itajaí | locutor, 197 mil seguidores: página de notícias, com equipe |

**Fora:** João Coelho (deputado estadual eleito no Pará): reportagem de O Liberal sobre a prisão de duas pessoas
ligadas a ele e ao irmão. Um vereador com investigação do Ministério Público. Os influenciadores ideológicos (centenas de
milhares a milhões de seguidores): já têm equipe e o conteúdo não é de bairro.

## 5. Como chegar até eles

Vereador quase nunca pega o próprio WhatsApp. Quem filtra é o **assessor de comunicação** (o que posta no Instagram)
e o **chefe de gabinete**. A porta é mostrar algo pronto, como fizemos com as fotógrafas:

1. **A demo pronta, com o material dele:** a página do mandato com os "pedidos atendidos" que ele já postou (rua,
   bairro, data), o "mandato em números" tirado do sistema de proposituras da Câmara e o botão "Enviar um pedido do
   meu bairro" funcionando. É o que fizemos com o Mateuzinho. Sem número de urna e sem "vote".
2. **Primeiro contato: mensagem no Instagram.** Quem lê é o assessor de comunicação, que entende na hora o que é e é
   quem mais ganha (o portal dá conteúdo pronto para ele). A mensagem: quem somos, "montamos a página do mandato do
   vereador com os pedidos que ele já atendeu", o link (7 dias) e o vídeo curto do conceito (o do Mateuzinho serve de
   modelo).
3. **Segundo: o gabinete.** Ligar para a Câmara, pedir o gabinete dele e falar com o chefe de gabinete; mandar o mesmo
   link por e-mail ou pelo WhatsApp do gabinete (muitos publicam esse número para os pedidos). Se a página foi aberta
   (o painel mostra), é a hora de ligar.
4. **No interior de SP, a visita:** Marília, Santa Bárbara d'Oeste e Mogi Mirim ficam a poucas horas. Em dia de sessão
   o gabinete está cheio de gente; levar uma folha com o QR da demo e pedir 10 minutos com o chefe de gabinete.
5. **Indicação:** o Mateuzinho é o case. Para o Lucas Novak (PL) e o Victor Forte (eleito pelo PL), uma palavra dele
   abre a porta. Vale perguntar se ele indica, depois de entregue.
6. **Quando:** o recesso da maioria das Câmaras começa na segunda quinzena de dezembro, e é quando o gabinete planeja
   2027. Para o deputado eleito, o prazo é a posse (01/02/2027).
7. **O que dizer ao assessor (e que conta a nosso favor):** o site é pago por ele, não pela verba do gabinete; o
   cadastro do morador serve para atender o pedido, com aceite (LGPD); em 2028 a página vira a de campanha com os
   ajustes da lei (seção 4 de `vereadores.md`).

## 6. Próximo passo

Cadastrar os 10 no painel (A trabalhar) e montar as demos dos 3 primeiros (Burcão, Esther e Victor Forte) no modelo do
Mateuzinho, com os pedidos que cada um já postou.

## Fontes

- TSE, dados abertos: `consulta_cand_2024`, `votacao_candidato_munzona_2024`, `rede_social_candidato_2024`,
  `consulta_cand_2026` e `rede_social_candidato_2026` (cdn.tse.jus.br/estatistica/sead/odsele).
- Instagram: o embed público de cada perfil (seguidores, posts e as 6 últimas legendas), lido em 08/12/2026.
- Domínios: DNS (dns.google) e a página aberta, 08/12/2026.
- Congresso em Foco: [João do Social eleito deputado estadual em MG](https://www.congressoemfoco.com.br/noticia/131161/joao-do-social-avante-foi-eleito-deputado-estadual-em-mg).
- O Liberal: [patrimônio dos irmãos Coelho](https://www.oliberal.com/politica/amp/patrimonio-dos-irmaos-coelho-chega-a-r-123-8-milhoes-apos-entrada-na-politica-veja-evolucao-1.1169773)
  e a busca sobre a prisão citada; Diário do Pará: [mudanças na Câmara de Belém](https://diariodopara.com.br/belem/cmb-tera-tres-mudancas-apos-eleicao-de-vereadores-para-a-alepa/).
- Câmara de Santa Bárbara d'Oeste: [Diário Oficial](https://camarasantabarbara.sp.gov.br/Arquivos/Downloads/17996e46-1f67-406a-9266-17ba1a9daf1e.pdf) (telefone e endereço).
- Câmara de São José dos Pinhais: [Regimento Interno](https://cmsjp.pr.gov.br/wp-content/uploads/2025/04/Regimento-Interno-de-Sao-Jose-dos-Pinhais-PR.pdf) (endereço).
- Caio Ferraz: [os vereadores eleitos de Linhares](https://esbrasil.com.br/linhares-conheca-os-vereadores-eleitos-em-2024/).
