# Vereadores e deputados jovens: lote 1 (08/12/2026, refeito)

Pedido do Kaue (08/12/2026): achar **10 políticos jovens com o perfil do Mateuzinho Silva** (PL, Itapevi, 2º mais
votado, que topou a proposta em 14/11/2026). O perfil: está na rua, mostra o que faz, **não tem site ou tem um site
ruim**, e faria sentido para ele um **portal integrado ao site** em que o morador abre um pedido e a equipe do gabinete
acompanha, com os indicadores do mandato. Vale vereador ou deputado estadual, do interior de SP ou de outro estado.

O nicho, a lei e a proposta do Mateuzinho estão em `docs/nichos/vereadores.md`. A demo e a proposta dele estão em
`demos/vereador-mateuzinho-silva/` (valores na `ficha.md`: 60 h, R$ 75/h de tabela, R$ 4.500, ou R$ 55/h por
indicação, R$ 3.300; manutenção de R$ 350, R$ 590 ou R$ 990 por mês).

## 0. O que mudou nesta versão

Na primeira versão (mesmo dia), o site de cada um foi procurado só nos domínios óbvios (o nome, `vereador<nome>`,
`.com` e `.com.br`), e quase todos ficaram como "não achei", sem prova. Agora, para cada um:

- **234 a 466 nomes de domínio** (o nome de urna, o nome civil, o @ do Instagram, com vereador/ver/dep/deputado na
  frente, oficial no fim e a cidade), em `.com.br` e `.com`, e os principais em mais 13 terminações (`.net`, `.org`,
  `.site`, `.online`, `.me`...);
- cada domínio que existe aberto no navegador e, se `.com.br`, conferido no registro.br (em nome de quem, desde
  quando).

O que mudou:
- **Caio Ferraz e João do Social têm domínio em nome deles**, sem site (antes: "não achei"). O do Victor Forte, que já
  aparecia, agora está confirmado em nome dele.
- **Murilinho:** `murilofilho.online` foi registrado em 02/11/2026 e não abre. Pode ser dele: perguntar.
- **Esther Moraes:** continua, mas no fim da lista e com o aviso claro: **tem site**, o da campanha de 2026, ainda no
  ar pedindo voto.
- **Rafaela de Nilda saiu** (reserva): pelo nome de urna e pelo sobrenome, tudo indica que é filha da prefeita de
  Parnamirim, que tem outra filha secretária e alvo de ação do MP por nepotismo (seção 4). **Raphael Gustavo entrou.**
- **Burcão:** a versão anterior dizia que ele é azulejista. O post de 01/12 é de um morador que recebeu o certificado
  de azulejista e agradece "ao nosso amigo e vereador #Burcao". Corrigido.

## 1. A régua

| Critério | Por quê |
|---|---|
| Até 30 anos na eleição de 2024 (06/10/2024) | o perfil do Mateuzinho; jovem usa o Instagram como prestação de contas |
| Entre os 3 mais votados da cidade | tem base, tem equipe e quer crescer (reeleição ou deputado em 2028/2030) |
| Cidade com 40 mil+ votos nominais para vereador | Câmara com estrutura de gabinete; cidade grande o bastante para a demanda de bairro |
| Instagram ativo, com rua: buraco, posto, escola, enchente, "pedido atendido", requerimento | é o conteúdo que vira o portal ("pedido → indicação → resultado") |
| Sem site, ou site parado, de campanha ou fora do ar, **conferido** | o que vamos vender |
| Fora: influenciador ideológico, investigação, notícia policial, parente de prefeito | o primeiro já tem equipe e não vive de zeladoria; o resto é risco para a Renderiza |

## 2. Como achei (dados abertos do TSE)

1. **Candidatos e votos de 2024** (`consulta_cand_2024` e `votacao_candidato_munzona_2024`, 1º turno, vereador):
   58.153 vereadores eleitos → **4.260** com até 30 anos → **1.370** entre os 3 mais votados da cidade → **109** em
   cidades com 40 mil ou mais votos nominais para vereador.
2. **Redes declaradas ao TSE** (`rede_social_candidato_2024`): 82 dos 108 com Instagram; o embed público de cada um
   (seguidores, 6 últimos posts com data e legenda). **64 ativos**, lidos um a um.
3. **Deputados estaduais eleitos em 2026** (`consulta_cand_2026`): 45 com até 30 anos. Quase todos são grandes
   influenciadores ou de família política com estrutura própria; um entrou.
4. **Os 15 finalistas:** o site conferido como na seção 0, as legendas, a cidade, o partido e notícias (busca na web).

## 3. Os 10

Ordem: o mais parecido com o Mateuzinho primeiro. Idade na eleição de 2024. Instagram lido em 08/12/2026.

### 1. Guilherme BKS Burcão · Marília (SP) · DC
- **Dados:** Guilherme Fernandes dos Reis, 30 anos. **2º mais votado** de 17, 3.420 votos (de 108.852).
- **Instagram:** [@guilhermebksburcao](https://www.instagram.com/guilhermebksburcao/), 19 mil seguidores, 2.510 posts.
- **O que mostra:** é o formato do Mateuzinho. "PEDIDO ATENDIDO! INICIOU A REFORMA DO POSTO DE SAÚDE DA FAZENDA DO
  ESTADO" (01/12); "6 MESES DE COBRANÇA … operação tapa-buracos nos bairros Montana, Maracá e Trieste" (29/11); três
  requerimentos na tribuna, com número (Req. 2653/2026, a praça e a pista de skate do Homex, 03/12); a obra da escola
  estadual do Padre Nóbrega (04/12).
- **Site:** não tem. 390 nomes testados; os 21 que existem são de outros (um engenheiro de software, escritórios de
  advocacia, domínios "reis"). `guilhermeburcao.com.br` não está registrado.
- **Por que:** o pedido, a cobrança e o resultado já estão no Instagram, com bairro, prazo ("6 meses") e número do
  requerimento. O portal mostra isso no mapa e o painel conta os dias de cada pedido.
- **Conferir:** o telefone do gabinete na Câmara de Marília (a busca não achou).

### 2. Caio Ferraz · Linhares (ES) · Podemos
- **Dados:** Caio Ferraz Ramos, 26 anos. **1º mais votado** de 17, 2.385 votos (de 81.902), primeiro mandato.
- **Instagram:** [@caioferrazr](https://www.instagram.com/caioferrazr/), 18 mil seguidores, 845 posts.
- **O que mostra:** "Esgoto correndo a céu aberto e sendo despejado diretamente no Rio Pequeno … Estivemos no bairro
  Vila Capixaba" (04/12); a Unidade de Saúde Nozinho Corrêa, em Bebedouro, "uma das entregas mais importantes do nosso
  mandato", que leva o nome do tio dele (02/12).
- **Site:** não tem, **mas comprou o domínio**: `caioferrazr.com.br` (o mesmo nome do @) está registrado em nome dele
  desde 19/06/2024, na Wix, com Pablo Ravani Leite como contato técnico, e abre "Este domínio não está conectado a um
  site". `caioferraz.com.br` e `caioferraz.com` não são dele: o `.com.br` está em nome de terceiro, com outro Caio
  Ferraz (Caio Ferraz Gabriel) de contato técnico, na Alboom (plataforma de sites para fotógrafos), e o `.com`, no mesmo
  servidor, mostra "Website congelado". 273 nomes testados, 26 existem.
- **Por que:** pagou pelo domínio no ano da campanha e o site nunca saiu. Denúncia com bairro e entrega com nome: é o
  "pedido → resultado".
- **Conferir:** quem é o Pablo Ravani Leite (o assessor de comunicação ou quem ia fazer o site): é por ele que se
  chega.

### 3. Victor Forte · Balneário Camboriú (SC) · eleito pelo PL
- **Dados:** Victor Hugo Silva Forte, 27 anos. **2º mais votado** de 19, 2.888 votos (de 66.054). Saiu candidato a
  deputado estadual em 2026 e ficou suplente (no levantamento anterior, já pelo Republicanos: confirmar o partido hoje).
- **Instagram:** [@victorhugoforte](https://www.instagram.com/victorhugoforte/), 33,5 mil seguidores, 1.395 posts.
- **O que mostra:** fiscalização em tom de oposição ("isso a Prefa não posta no Instagram", 25/11; "Aposto: vai ser
  inaugurada em ano eleitoral", 30/11; "Eu queria poder ajudar minha escola", 01/12).
- **Site:** não tem, **mas comprou o domínio**: `victorforte.com.br` está registrado em nome dele desde 04/08/2026, na
  Hostinger, e mostra a página padrão de domínio estacionado. 287 nomes testados; os outros 22 que existem são de outros.
- **Por que:** o domínio comprado na campanha é o sinal mais claro de que ele quer um site. O portal encaixa em
  "denúncia do bairro", com foto e acompanhamento.
- **Cuidado:** o tom dele é combativo; a página fica nos fatos (o pedido, a data, a resposta).

### 4. João do Social · deputado estadual eleito (MG) · Avante
- **Dados:** João Vitor Kallel dos Santos Dias, 29 anos. **Eleito deputado estadual em 2026** com 69.333 votos, o
  mais votado em 7 cidades, entre elas Brumadinho, Mário Campos, Rio Acima, Raposos e Bonfim (Congresso em Foco).
  Toma posse em 01/02/2027.
- **Instagram:** [@joaosantosdosocial](https://www.instagram.com/joaosantosdosocial/), 59 mil seguidores, 648 posts.
- **O que mostra:** a causa dos atingidos de Brumadinho: o auxílio emergencial, o pagamento atrasado ("ATUALIZAÇÃO
  SOBRE O PAGAMENTO DO AUXÍLIO EMERGENCIAL", 04/12), "De Brasília à Alemanha, nossa luta por Brumadinho" (03/12).
- **Site:** não tem, **mas comprou o domínio**: `joaosantosdosocial.com.br` (o mesmo nome do @) está registrado em nome
  dele desde 11/08/2026, com o DNS apontado para a Cloudflare, e não abre (o DNS não responde). 287 nomes testados; os
  outros 36 que existem são de outros.
- **Por que:** **a janela da posse**: o gabinete novo se monta em dezembro e janeiro, e o domínio já está pago. Os
  atingidos precisam de um canal para registrar o caso e acompanhar; o painel mostra quantos casos, por cidade.
- **Cuidado:** é deputado, não vereador: a proposta é maior (7 cidades, mais pedidos) e o preço também.

### 5. Lucas Novak · São José dos Pinhais (PR) · PL
- **Dados:** Lucas Leoncio da Costa Novak, 30 anos. **2º mais votado** de 21, 3.368 votos (de 144.944).
- **Instagram:** [@lucasnovaksjp](https://www.instagram.com/lucasnovaksjp/), 12,7 mil seguidores, 364 posts.
- **O que mostra:** a UBS Cachoeira, "com previsão de entrega em janeiro de 2027" (07/12); "Compromisso feito e agora
  sendo executado, hoje mesmo começou a capa asfáltica no campestre da Faxina" (27/11); a nova ponte da balsa (26/11).
- **Site:** não tem. `lucasnovak.com.br` não está registrado; `lucasnovak.com` é de outro Lucas Novak (um artista
  plástico).
  271 nomes testados, 10 existem.
- **Por que:** mesmo partido do Mateuzinho: o case dele vale como referência. A cidade é a maior da lista.
- **Contato:** Câmara (41) 3299-6506 (fonte antiga: confirmar), Rua Veríssimo Marques, 699.

### 6. Heldinho Moura · Camaragibe (PE) · União
- **Dados:** Helder José Moura de Oliveira Filho, 27 anos. **1º mais votado** de 13, 3.421 votos (de 93.861).
- **Instagram:** [@heldinhomoura](https://www.instagram.com/heldinhomoura/), 9 mil seguidores, 620 posts.
- **O que mostra:** "Aprovamos … um requerimento solicitando a construção de uma praça ao lado do CEMEC, em Vera Cruz"
  (17/11); a obra da estrada de Aldeia (25/11); a escolinha de futebol do Loteamento Nazaré (24/11).
- **Site:** não tem. `heldinhomoura.com.br` não está registrado; `heldermoura.com.br` é um site de notícias da
  política da Paraíba (o "Helder Moura"), não dele. 351 nomes testados, 13 existem.
- **Por que:** requerimento com nome do lugar, obra acompanhada e projeto social: dá o mapa e o "mandato em números".

### 7. Murilinho do Povo · Abreu e Lima (PE) · PSB
- **Dados:** Murilo Vieira dos Santos Junior, 23 anos. **2º mais votado** de 13, 2.327 votos (de 61.221).
- **Instagram:** [@vermurilofilho](https://www.instagram.com/vermurilofilho/), 8,2 mil seguidores, 643 posts.
- **O que mostra:** o mais "de rua" da lista. "Abreu e Lima inteira está sofrendo com a falta de água. Estou cobrando
  providências" (07/12); "Atendendo ao chamado dos moradores" (06/12); o projeto **Caminhos do Povo**, "sem recursos da
  Prefeitura, mas com a união e a força do povo" (05/12); a reposição do calçamento da Rua Redenção (01/12).
- **Site:** não tem no ar, mas **`murilofilho.online` foi registrado em 02/11/2026**, com o DNS na HostGator, e não
  abre. O registro do `.online` não mostra o dono; pelo nome (o @ dele é `vermurilofilho`), pode ser dele. `murilinhodopovo.com.br`
  não está registrado; `murilofilho.com` é de um fotógrafo e `murilojunior.com.br`, de outro Murilo. 466 nomes testados,
  31 existem.
- **Por que:** ele já usa a palavra "chamado". O portal é o "Caminhos do Povo" com protocolo.
- **Conferir:** se alguém já está fazendo o site dele (o domínio é de um mês atrás): perguntar na primeira mensagem. A mãe
  aparece nas entregas ("Hoje é com Mainha", 19/11): ver se ela tem cargo.

### 8. Raphael Gustavo · Viçosa (MG) · PSD
- **Dados:** Raphael Gustavo dos Santos, 30 anos. **1º mais votado** de 15, 1.718 votos (de 40.879).
- **Instagram:** [@raphael.gustavo.3](https://www.instagram.com/raphael.gustavo.3/), 13,3 mil seguidores, 999 posts.
- **O que mostra:** "Mais iluminação e mais saúde para o Silvestre!": a nova iluminação da praça do bairro (programa
  Ilumina Mais Viçosa) e o início das obras do novo PSF do Silvestre (28/11); R$ 50 mil em recursos de uma deputada
  estadual, "convertido em materiais", e "a comunidade chegou junto", no Centro Comunitário Carlos Dias (20/11). Mora
  no Silvestre e é o fundador do Instituto Seja Luz (post de um evento, 28/11).
- **Site:** não tem. `raphaelgustavo.com.br` não está registrado; os 21 domínios que existem entre os 234 testados são
  de outros (os shows de um Gustavo Santos, desenvolvedores, um escritório de advocacia, domínios à venda).
- **Por que:** bairro, obra e resultado no mesmo post, e o instituto dá a parte social. A cidade é a menor da lista:
  proposta enxuta.

### 9. João Victor Gasparini · Mogi Mirim (SP) · União
- **Dados:** João Victor Coutinho Gasparini, 23 anos. **2º mais votado** de 17, 1.686 votos (de 42.874).
- **Instagram:** [@jvgasparini_](https://www.instagram.com/jvgasparini_/), 12,4 mil seguidores, 1.984 posts.
- **O que mostra:** "Discutir o que importa: atraso nos pagamentos da Saúde" (07/12) e a agenda da cidade. As legendas
  são curtas: menos pedido de bairro que os outros.
- **Site:** não tem. `jvgasparini.com.br` não está registrado; `joaovictoroficial.com.br` leva para o portal R7, nada
  dele. 312 nomes testados, 14 existem.
- **Por que:** jovem, ativo e no interior de SP, perto para uma visita. É o mais fraco dos 10 no conteúdo de rua.

### 10. Esther Moraes · Santa Bárbara d'Oeste (SP) · PV
- **Dados:** Esther Galina da Silva de Moraes, 25 anos. **1ª mais votada** de 19, 3.355 votos (de 90.733). Foi
  candidata a deputada estadual em 2026 e não se elegeu.
- **Instagram:** [@esthermoraes](https://www.instagram.com/esthermoraes/), 14,6 mil seguidores, 1.563 posts.
- **O que mostra:** as enchentes desta semana ("URGENTE: Moradores da região do Conceição devem levantar seus móveis …
  Acionamos Defesa Civil", 07/12) e o resultado da cobrança: "Depois de muita cobrança do nosso mandato, a Prefeitura
  publicou o Decreto nº 7.827/2026, que cria o Plano de Contingência" (02/12).
- **Site: TEM**, mas é o da campanha de 2026, ainda no ar: `esthermoraes.com` ("Esther Moraes · Deputada Estadual ·
  43043", "VOTE 43043", "Candidata a Deputada Estadual · SP"). A eleição passou e o site pede voto até hoje.
  `esthermoraes.com.br` não está ativo.
- **Por que:** é o "site ruim": pago, velho e fora do mandato. A cidade tem pauta de chuva, que pede canal de pedido
  com foto e localização.
- **Cuidado:** alguém fez o site da campanha e pode ainda cuidar dele: perguntar quem fez e se ela ainda paga.
- **Contato:** Câmara (19) 3459-8900 (o número do Diário Oficial da Câmara), pedir o gabinete.

## 4. Reserva

| Nome | Cidade | Por que ficou de fora |
|---|---|---|
| Rafaela de Nilda (Solidariedade, 26) | Parnamirim (RN), 2ª de 21, 2.305 votos; 24,8 mil seguidores | sem site e com bom conteúdo, mas **tudo indica que é filha da prefeita, Professora Nilda (Nilda Cruz)**: o nome de urna é "de Nilda" e o civil, Raphaela da Silva Cruz, o mesmo sobrenome de Renata da Silva Cruz, uma das duas filhas da prefeita, secretária de Serviços Urbanos, que o MP tentou afastar por nepotismo (a Justiça negou em junho de 2026). O parentesco não está escrito em nenhuma fonte que achei. Risco de imagem |
| Guilherme Zafani (PP, 29) | Várzea Paulista (SP), 1º de 13, 2.117 votos | mistura muito post pessoal; `zafani.com.br` existe e não abre (não deu para ver de quem é) |
| Thamires Rangel (PMB, 18) | Campos dos Goytacazes (RJ), 2ª de 25, 5.483 votos | foi subsecretária estadual de Ambiente até o fim de abril e posta pouco |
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
2. **Para quem já comprou o domínio (Caio, Victor, João do Social e talvez o Murilinho), o gancho é o domínio:** "o
   victorforte.com.br está parado desde agosto: a página do mandato já está pronta para ir para ele". No caso do Caio, o
   contato técnico do domínio (Pablo Ravani Leite) é quem cuida do digital.
3. **Primeiro contato: mensagem no Instagram.** Quem lê é o assessor de comunicação, que entende na hora o que é e é
   quem mais ganha (o portal dá conteúdo pronto para ele). A mensagem: quem somos, "montamos a página do mandato do
   vereador com os pedidos que ele já atendeu", o link (7 dias) e o vídeo curto do conceito (o do Mateuzinho serve de
   modelo).
4. **Segundo: o gabinete.** Ligar para a Câmara, pedir o gabinete dele e falar com o chefe de gabinete; mandar o mesmo
   link por e-mail ou pelo WhatsApp do gabinete (muitos publicam esse número para os pedidos). Se a página foi aberta
   (o painel mostra), é a hora de ligar.
5. **No interior de SP, a visita:** Marília, Santa Bárbara d'Oeste e Mogi Mirim ficam a poucas horas. Em dia de sessão
   o gabinete está cheio de gente; levar uma folha com o QR da demo e pedir 10 minutos com o chefe de gabinete.
6. **Indicação:** o Mateuzinho é o case. Para o Lucas Novak (PL) e o Victor Forte (eleito pelo PL), uma palavra dele
   abre a porta. Vale perguntar se ele indica, depois de entregue.
7. **Quando:** o recesso da maioria das Câmaras começa na segunda quinzena de dezembro, e é quando o gabinete planeja
   2027. Para o deputado eleito, o prazo é a posse (01/02/2027).
8. **O que dizer ao assessor (e que conta a nosso favor):** o site é pago por ele, não pela verba do gabinete; o
   cadastro do morador serve para atender o pedido, com aceite (LGPD); em 2028 a página vira a de campanha com os
   ajustes da lei (seção 4 de `vereadores.md`).

## 6. Próximo passo

Cadastrar os 10 no painel (A trabalhar) e montar as demos dos 3 primeiros (Burcão, Caio Ferraz e Victor Forte) no
modelo do Mateuzinho, com os pedidos que cada um já postou. O João do Social em seguida, por causa da posse.

## Fontes

- TSE, dados abertos: `consulta_cand_2024`, `votacao_candidato_munzona_2024`, `rede_social_candidato_2024`,
  `consulta_cand_2026` e `rede_social_candidato_2026` (cdn.tse.jus.br/estatistica/sead/odsele).
- Instagram: o embed público de cada perfil (seguidores, posts e as 6 últimas legendas), lido em 08/12/2026.
- Domínios: DNS (dns.google), a página aberta no Chromium e o registro.br (rdap.registro.br), 08/12/2026; `.online`:
  rdap.radix.host.
- Congresso em Foco: [João do Social eleito deputado estadual em MG](https://www.congressoemfoco.com.br/noticia/131161/joao-do-social-avante-foi-eleito-deputado-estadual-em-mg).
- Portal N10: [MP aciona Justiça para tirar filha de Professora Nilda da Semsur por suspeita de nepotismo](https://portaln10.com.br/brasil/nordeste/rn/parnamirim/mp-aciona-justica-para-tirar-filha-de-professora-nilda-da-semsur-por-suspeita-de-nepotismo-337701/)
  e [Nilda Cruz é empossada como primeira prefeita mulher de Parnamirim](https://portaln10.com.br/brasil/nilda-cruz-e-empossada-como-primeira-prefeita-mulher-de-parnamirim-238113/).
- O Liberal: [patrimônio dos irmãos Coelho](https://www.oliberal.com/politica/amp/patrimonio-dos-irmaos-coelho-chega-a-r-123-8-milhoes-apos-entrada-na-politica-veja-evolucao-1.1169773)
  e a busca sobre a prisão citada; Diário do Pará: [mudanças na Câmara de Belém](https://diariodopara.com.br/belem/cmb-tera-tres-mudancas-apos-eleicao-de-vereadores-para-a-alepa/).
- Câmara de Santa Bárbara d'Oeste: [Diário Oficial](https://camarasantabarbara.sp.gov.br/Arquivos/Downloads/17996e46-1f67-406a-9266-17ba1a9daf1e.pdf) (telefone e endereço).
- Câmara de São José dos Pinhais: [Regimento Interno](https://cmsjp.pr.gov.br/wp-content/uploads/2025/04/Regimento-Interno-de-Sao-Jose-dos-Pinhais-PR.pdf) (endereço).
- Caio Ferraz: [os vereadores eleitos de Linhares](https://esbrasil.com.br/linhares-conheca-os-vereadores-eleitos-em-2024/).
