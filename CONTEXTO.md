# Contexto para continuar (leia antes de qualquer coisa)

Este arquivo existe para que qualquer sessão nova do Claude continue o trabalho das demos sem perder
nada do que já foi combinado com o Kaue. Leia inteiro, depois o `README.md` e a `ficha.md` da ótica
da vez.

**Leads pesquisados por ramo (desde 08/12/2026):** os leads que a Renderiza pesquisou e ainda não trabalhou no
painel (automotivo, com o case do Ricardo Motors; políticos, com o do vereador Mateuzinho Silva), com a prova de cada
afirmação, o método, como tem que ser a demo de cada ramo e o histórico, ficam em
[`prospeccao/`](prospeccao/README.md). Antes de pesquisar uma leva nova de um ramo, leia o README dele e o
`investigados.md` (quem já foi olhado e por que ficou de fora).

## Quem, o quê e como falar

- A Renderiza faz **demos de site** para negócios (óticas no ciclo 1, odonto com estética no ciclo 2) e
  oferece o site pronto ao dono, com um vídeo curto mostrando a demo.
- Responder sempre em **português**, direto e curto.
- **Não inventar nada.** O que não deu para confirmar vira "não confirmei". Citar a fonte.
- Dono da ótica: só pelos dados públicos da empresa (quadro de sócios da Receita). Nada de CPF,
  endereço ou telefone pessoal.
- O andamento comercial (enviada, respondeu, fechou) fica no **painel da Renderiza**, não aqui.
- **Como a Renderiza fala de si (Kaue, 09/10/2026):** o público é negócio em geral (lojas, clínicas,
  dentistas, estética), não só ótica. **Nunca "de bairro"** ("ótica de bairro", "loja de bairro"): soa
  pejorativo. No Instagram da Renderiza, nenhuma demo nem foto de lead aparece sem autorização do cliente
  (nenhum autorizou até agora).
- **Instagram da Renderiza:** posts em `instagram/` (carrossel, imagem e Reels, com o README e as legendas).
  Gerar: `node instagram/gerar.mjs`; sai em `rascunhos/instagram/saida/`.

## Ciclos de prospecção (como sprints)

Ciclos **semanais, de segunda a domingo desde 30/11/2026** (pedido do Kaue em 28/11/2026: toda segunda começa um
ciclo, como já é no dia a dia). Até o ciclo 8 eram de sexta a quinta; o ciclo 9 foi a passagem (27 a 29/11) e o 10 vai
de 30/11 a 06/12. O domingo fecha com o diagnóstico e o encerramento dos contatos parados e sem resposta (conversa
ativa não se encerra sozinha). As atas ficam em `docs/ciclos/`. Os mesmos ciclos valem para as issues da tela
**Projetos** do painel de prospecção (o trabalho depois da venda, no jeito do Linear; `painel/README.md`, "Projetos").

- **Ciclo 1 (02 a 08/10/2026)**: foco em óticas, operação organizada pela primeira vez e **nenhuma venda**.
  Ata: [`docs/ciclos/ciclo-01-ata.md`](docs/ciclos/ciclo-01-ata.md). Gargalo: muitos não respondem à 1ª
  mensagem, e quem responde é o funcionário, que "vai passar ao dono" e some (hipótese: falta chegar ao
  decisor). Conferido no painel em 09/10/2026: os "58 leads" da ata são 39 primeiros contatos com data de
  01 a 08/10 (36 óticas, 3 dentistas) mais 19 da lista de agosto registrada em 02/10. 11 perdas, quase todas
  óticas (já tem site ou alguém fazendo, sem interesse, "só no ano que vem"); o único lead perto de fechar é
  dentista (Clínica MS Odontologia). O painel não tem nenhuma resposta nem retorno registrado, só os
  primeiros contatos: não dá para ver onde a conversa morre.
- **Ciclo 2 (09 a 15/10/2026)**: nicho **odonto com estética** e teste de abordagem **direta pelo
  Instagram**, para chegar ao dono ou ao profissional. As óticas não foram abandonadas e o WhatsApp
  continua. Os dentistas que já têm demo, vídeo e flyer (em Prontas para trabalhar e Em andamento) já são
  desse nicho. A tabela `ciclos` do banco segue com "Out–dez 2026": **não cadastrar nem mudar ciclo nela** sem
  pedido.
- **Ciclo de cada conversa no painel (pedido do Kaue em 13/10/2026):** tag `ciclo N` no lead, que aparece no
  cartão como **C1, C2…** (uma cor por ciclo). Entra sozinha quando o lead sai de Prontas para trabalhar (ou de
  Leads a trabalhar), pelo dia da semana do ciclo (sexta a quinta até o ciclo 8; 16/10 já é ciclo 3; de segunda a
  domingo desde 30/11/2026). Carga de 14/10: C1 para
  quem começou a conversa até 08/10 (57, contando os 15 fora do funil), C2 para os 8 que saíram de Prontas de
  09/10 em diante (Dra. Milena e os 7 do lote 6). A Ponto Xys ficou C1: o primeiro contato foi em 08/10 (ela voltou
  de etapa e saiu de novo em 09/10).
- **Checklist do card (mesmo pedido):** no lugar da próxima ação. Padrão: enviar a demo e o vídeo, 1ª cobrança
  (flyer de cortesia), 2ª cobrança, 3ª cobrança, a última. Com tudo feito e sem resposta, o card vai para Sem
  resposta ou é encerrado. Fica só nos detalhes da ótica: o cartão do kanban mostra só o nome, o ciclo e as
  etiquetas ("menos é mais", pedido de 14/10). Detalhes em `painel/README.md` ("Checklist do card").
- **Filtros do Pipeline (14/10/2026):** botão Filtrar no estilo do Linear, para a tabela e o kanban: etapa,
  ciclo, interesse, próximo passo, nicho, cidade, tags, materiais, demo no ar, datas (início da conversa, última
  interação, retorno previsto, entrou no painel), tarefas e marcações. O ciclo de cada lead pode ser trocado à mão.
- **Ideia guardada, sem desenvolver:** plataforma compartilhada para óticas (site próprio de cada uma, com
  login para o catálogo, no mesmo backend da Renderiza). Só volta se os resultados justificarem.
- **Preço do site:** R$ 499 no Pix ou 2x de R$ 299. Promoção ativa, por ser o mês de inauguração da
  Renderiza: R$ 399 à vista ou 2x de R$ 199. (Preço é para a conversa; nunca vai na demo nem no flyer.)
  **Exceção (28/10/2026, pedido do Kaue):** as 16 demos de eventos com prazo até 31/10 mostram o valor do mês de
  inauguração (R$ 399 no Pix ou 2x de R$ 199; depois, R$ 499) numa faixa no topo e num card antes do rodapé, com
  os dias que faltam; o card some sozinho depois de 31/10. Os valores vêm do Essencial de `site/nichos/eventos.mjs`
  e a lista fica em `site/ofertas.mjs` (o build põe; o arquivo da demo, o vídeo e o flyer continuam sem preço).
  Sem botão para falar com a Renderiza no card (o Kaue achou que confunde): "é só responder a nossa mensagem".
- **Oferta (09/10/2026, doc "Oferta e nomenclatura"):** sem planos por nível. Todo cliente leva o **site**, que
  já sai **pronto para anúncio** (Pixel da Meta, Google Analytics e o clique no WhatsApp contado como contato;
  com o pixel vai o aviso de cookies) e com o **kit de divulgação** (texto para a bio e para o perfil do Google e
  mensagem para pedir avaliação; tudo digital: a Renderiza não entrega nada físico, então nada de QR para o balcão,
  pedido do Kaue em 10/10/2026). **Adicionais**, no mesmo site: **Agenda online** (página de
  agendamento do Google Agenda, para clínicas, consultórios, estética e salões) e **Catálogo** (produtos
  cadastrados com login e senha, com mensalidade, para lojas e óticas); cada um só é construído quando o
  primeiro cliente fechar. **Sob medida** para sistemas e aplicativos. A Renderiza **não roda anúncios**
  (decisão do Kaue, 09/10/2026): para quem pergunta de tráfego pago, o site sai pronto para quem roda. Os nomes
  são os mesmos no site, na conversa e na divulgação: site (não "landing page"), adicional (não "módulo"),
  pronto para anúncio, kit de divulgação, valor único, mensalidade e mês de inauguração (nunca "promoção" no
  site). Ainda esperam o ok do Kaue: os valores sugeridos dos adicionais (Agenda R$ 200; Catálogo R$ 700 +
  R$ 59/mês) e o pixel em todo site. No site: seção `#servicos`, três perguntas no FAQ (o que fazer com o site,
  tráfego pago e quem já tem gestor) e a linha do mês de inauguração, sem preço, até 31/10/2026.
- **Instagram da Renderiza no ciclo 2:** o foco é dentista e estética, mas a maior parte dos posts tem que
  ser genérica (outros nichos entram nas próximas semanas); posts pontuais de nicho são bem-vindos. A
  frequência fica a cargo da proposta do Claude.
- **Painel:** melhorias no front são recorrentes, para facilitar o dia a dia; pedidos chegam a qualquer
  momento.
- **Conversas do WhatsApp nos cards (20/10/2026):** os cards com conversa conferida ganharam, no fim das Observações,
  o bloco `[WhatsApp · …]` (situação, quem atendeu, conversa, próximo passo). A linha `Quem atendeu:` começa com dono,
  equipe, robô, ninguém ou não identificado e alimenta a tela Indicadores (detalhes em `painel/README.md`). Conversas
  e backups do WhatsApp nunca entram no repositório.
- **Indicadores (20/10/2026, pedido do Kaue):** a tela mostra onde focar (nicho e perfil: seguidores, avaliações e
  nota no Google, região, quem atendeu, WhatsApp fixo ou celular, site atual), com interesse = pediu o valor,
  perguntou como funciona, em negociação ou venda. Os números ficam no painel, não aqui.
- **Atividade (22/10/2026, pedido do Kaue):** tela de observabilidade do painel: linha do tempo ao vivo (tempo real
  + leitura a cada 30 s) de quem abriu o link do Painel Renderiza e as demos das óticas, com o lead, a demo ou a
  página, o aparelho, a cidade e o IP, e filtros de quem (cliente ou nós), onde, período e busca. As demos contam
  desde 22/10/2026 (o contador entra no build): abriu, até onde rolou, cliques (WhatsApp, Instagram, rota,
  avaliações, menu, botões), o tempo em cada parte e "vendo agora". O link da demo é o mesmo de sempre (sem
  parâmetro): cada lead tem a sua demo, então os links já enviados também contam. Cada visita aparece como uma
  frase curta e abre os detalhes no clique. As visitas ficam no banco, não aqui.
  Desde 28/10/2026: quem abre uma demo **vencida** também conta (a página de fora do ar tem o contador), e o
  painel avisa quando **outro aparelho** abre o mesmo link (sistema diferente, ou o mesmo sistema em outra cidade):
  "pode ter sido repassado".
- **Anotado para depois (Kaue, 28/10/2026):** aviso no celular pelo Telegram quando um cliente abre a demo ou
  clica no WhatsApp; botão discreto "falar com a Renderiza" dentro da demo (agora não: confunde com o WhatsApp da
  loja). Fora de cogitação por ora: aviso de privacidade nas demos.
- **Demos mais leves (28/10/2026, pedido do Kaue, "sem perder a qualidade"):** na publicação, as fotos saem de dentro
  da página para arquivos separados, com os mesmos bytes (`scripts/fotos-da-demo.mjs`): a página abre com uns 70 KB
  e as fotos carregam perto da tela. Conferido demo a demo, antes e depois, no tamanho de celular. Num 4G lento
  (1,6 Mbps), a Casa Rabello terminava de abrir em 11,7 s (2,5 MB) e passou a 2,4 s (0,44 MB); a Ótica Nina, de
  21,4 s para 2,7 s. Antes, os botões de WhatsApp e o contador só funcionavam depois disso (o script roda no fim da
  página): quem fechava antes nem era contado.

## Como tem que ser uma demo de site

- **Carrossel com muitas imagens reais**: donos, equipe, clientes, crianças, produto, fachada.
  Arte pronta e imagem de IA só em último caso. Muita imagem é o que vende.
- **Rostos**: escolher as fotos em que cada pessoa aparece melhor. É o que agrada o dono.
- **Vídeo vira foto**: usar a capa ou um quadro nítido e bem enquadrado. Vídeo no site só se for leve.
- **Site leve**: nada de efeito demais nem muitos vídeos.
- **História**: contar quando a ótica tem uma (anos de casa, família, trajetória). Se não tem, não
  encher linguiça.
- **Avaliações do Google sempre**, com depoimentos reais (nome + trecho). A nota aparece só se for
  **5,0** (decisão do Kaue, 03/10/2026); com 4,9 ou menos, ficam as estrelas e o número de avaliações.
- **Depoimentos do mesmo tamanho**: texto longo vira um trecho escolhido da avaliação (até ~175
  caracteres, com "…" onde cortou), para os cards não ficarem com altura diferente nem espaço em branco.
- **Nunca cortar rosto**: se o vídeo tem título por cima da cabeça, não usar o quadro (recortar abaixo
  do texto corta a testa).
- **Foto real antes de post recente**: tem ótica que passou a postar só imagem de IA ou montagem (no lote 3:
  Ranulpho, Universe e Niterói Prime em 2026). Aí a demo usa as fotos reais mais antigas do Drive e a ficha
  avisa. Selfie com o letreiro da loja ao contrário é espelhada de volta (Personnalité).
- Arquivo único `index.html` com as fotos dentro, que abre direto no navegador.
- Referência de acabamento: as demos prontas em `demos/otica-catglass`, `demos/oticas-perez` e
  `demos/franco-oticas` (as mais recentes).

## Lote 1 (aprovado pelo Kaue em 29/09/2026): demos prontas

Feitas uma por vez, nesta ordem. A direção específica de cada uma está na `ficha.md` da pasta.

| # | Pasta | Nota da triagem | Resumo do que ele disse |
|---|---|---|---|
| 1 | `otica-sales` | 9,5 | Rostos bonitos, donos como modelos, muita foto real. Muita imagem = sucesso. |
| 2 | `otica-der` | 9 | Uma das melhores: equipe, donos, produto, crianças, tudo recente e nítido. Demo feita com as fotos de 2018 do zip (ver ficha). |
| 3 | `oticas-laodiceia` | 8,5 | Muita arte misturada: garimpar só fotos reais de pessoas e donos. |
| 5 | `amitie-centro-optico` | 8 | Já tem site simples (Google): fazer um bem mais bonito, contando a história. |
| 6 | `atelie-optico-jabaquara` | "muito bom" | Fora da curva, muito estilo: o site tem que ser uma arte em si. Desde 1951. |
| 7 | `otica-lider-guarulhos` | 7 | Casal de donos, clientes, fachada, crianças. Muito vídeo: transformar em foto. |
| 8 | `mogi-otica` | 6 a 7 | Pouca foto real, muita arte de IA. Garimpar. |
| 9 | `otica-interativa` | 6 | O bom está nos vídeos: usar capas ou quadros. |

Descartadas: Embu Ótica (já negociou, não quis), Estância, Suzan, Ótica e Relojoaria Santo Amaro.
Removida: `iadala-otica` (4ª da fila): demo excluída a pedido da cliente em 29/09/2026. Não refazer nem reenviar.

As 9 da fila entraram no painel (Supabase) como **Leads a trabalhar**, com id igual ao nome da pasta
(`otica-sales`…), próxima ação "Criar demo (Nª da fila)" e as observações do Kaue.

## Quando o cliente aprova (demo vira site)

**O passo a passo completo, do pagamento ao site no ar, está em `docs/fechamento.md`** (painel, o que pedir ao
cliente, ajustes, repositório, hospedagem, domínio, entrega). Abaixo, o que é do código.

1. Na pasta da demo, criar `site.json` (domínio, nome, cor, dados da empresa para o Google). Modelo:
   `demos/lu-elegante-modas/site.json`.
2. `npm run site -- <pasta>` gera `../sites/<domínio>/`: fotos em arquivos, endereço oficial, prévia para
   WhatsApp, ícone, dados da empresa, robots.txt e sitemap.xml liberando o Google. Tira o que é só da demo (o
   noindex dos geradores, o ícone embutido duplicado) e termina com a **conferência** (`scripts/conferir-site.mjs`):
   barra rastreio da Renderiza, card de valor da oferta, link de /demo/, noindex, texto provisório ("espaço
   reservado") e foto faltando; sai com código 1 se achar algum.
   **Com o Meu site do Painel Renderiza** (só se o cliente quiser): `"painel": { "codigo": "<código do site no
   painel>" }` no `site.json` embute o script que mostra o que o cliente publica no painel, sempre com a versão do
   `index.html` de reserva. Com `"agenda": true` no mesmo `"painel"`, o site ganha a agenda online em `/agenda/` (os dias
   livres e a pré-reserva vêm do painel; sem ele, vira WhatsApp). A versão final (vendida à parte) sai com
   `node scripts/versao-final.mjs`. No painel, o site é cadastrado com o conteúdo inicial que sai de
   `node ferramentas/meu-site/extrair.mjs ../sites/<domínio>/index.html` (o mapa do que o cliente pode editar). Os geradores das
   demos já marcam o que é editável (`data-site-*`, sem mudar nada no visual): não apague essas marcações. Detalhes:
   `docs/painel-clientes/03-modulo-meu-site.md`.
3. Tudo fica nas contas do **cliente** (decisão do Kaue, 01/10/2026): Gmail, GitHub, Vercel e domínio no
   Registro.br no CPF/CNPJ dele. A Renderiza só faz o site; nada do cliente fica hospedado ou guardado na
   Renderiza. O Kaue entrega os acessos ao cliente, que pode passar a qualquer dev no futuro.
4. Acessos (ajuste da Renderiza, 29/10/2026): o cliente não mexe no GitHub. Se ele já tem as contas, passa os
   acessos à Renderiza, que cria o repositório e publica. Se não tem, a Renderiza cria um Gmail de dev só para o
   site dele e faz tudo nessa conta (GitHub, Vercel). Os acessos ficam com o cliente no fim, como no item 3.
5. Vercel: importar o repositório (preset Other, sem build), adicionar o domínio e criar no Registro.br os
   DNS que a Vercel mostrar. Atenção: a Vercel gratuita (Hobby) proíbe uso comercial, mesmo na conta do
   cliente; se der problema, o mesmo repositório publica no Cloudflare Pages sem mudar nada.

## Fora das óticas

- `lu-elegante-modas` (01/10/2026): loja de roupas com salão da Luciene Eunice, na Vila São Pedro (SBC).
  Pedido direto do Kaue, sem triagem. Mesmo padrão das demos, com história da dona e seção de salão.
  Sem lead no painel até o Kaue pedir.
- `ms-odontologia` (01/10/2026): Clínica MS Odontologia, Dr. Marcos Silva, Itapevi. Cliente de antes do
  painel; a demo já tinha sido aprovada e foi refeita com o ensaio novo e o Oscar Beauty 2026. **Fechou: R$ 500,
  pago, a primeira venda da Renderiza** (relato do Kaue, novembro/2026). Entrega em andamento: seção "Entrega" da
  `ficha.md`, seguindo `docs/fechamento.md`.
- `/exemplos` (21/10/2026, pedido do Kaue): exemplos de sistema para oferecer além do site aos espaços de
  eventos ("temos outras soluções: painel de gestão integrado com agenda online…"). Painel do espaço e agenda
  online da **Villa Alecrim**, espaço inventado, com dados fictícios e um aviso disso em toda página; vídeo
  Reels em `/gravacao/exemplo-sistema-eventos.mp4`. Não sai do ar (não passa pela trava das demos) e não
  tem preço na agenda online. Como funciona: README, "Exemplos de sistema".
  O sistema se chama **Painel Renderiza** ("Bastidor" foi recusado pelo Kaue em 21/10/2026: ninguém entende).
- **Vereadores** (10/11/2026, pedido do Kaue): nicho novo, indicação do Dr. Marcos (vereador Mateuzinho Silva, de
  Itapevi). Pesquisa, regras da lei eleitoral e da LGPD, base da landing e propostas além do site em
  `docs/nichos/vereadores.md`. Site de mandato nunca pede voto nem mostra número de urna fora da campanha.
- **Meu site nos exemplos** (18/11/2026, pedido do Kaue: "as pessoas perguntam muito como atualizar o site depois"):
  `/exemplos/meu-site-fotografia` é o Meu site **de verdade** (o código do painel, com um banco de mentira no navegador)
  editando o site de exemplo do Estúdio Ciranda (`/exemplos/site-fotografia`, fictício, fotos livres do Unsplash). Em
  `/exemplos/fotografia`, o card "Meu site" (vem em todo plano, não conta entre os 2 módulos), a linha no plano e a
  pergunta "como eu atualizo?". Como refazer e o aviso para quem mexe no painel: README, "Exemplos de sistema".
  O vídeo narrado do mesmo pedido (65 s, voz Antonio, telas capturadas do Meu site de verdade): `instagram/reels-meu-site.html`,
  no ar em `/gravacao/exemplo-meu-site.mp4` (720p, para o WhatsApp); a legenda para postar está em `instagram/legendas.md`.
- **Planilha financeira sob medida: Vivian Piacenti** (18/11/2026, pedido do Kaue): ela recusou o Painel Renderiza e pediu uma
  planilha do Excel que soma sozinha por mês (fixos pessoais, estúdio por tipo, foto extra, Uber/Shopee/Mercado Livre,
  aniversários e ensaios). Feita e conferida no LibreOffice (`ferramentas/planilha/gerar-planilha.py`, a partir do
  `demos/vivian-piacenti-planilha/planilha.json`). A proposta é uma demo como as outras, `/demo/vivian-piacenti-planilha`
  (`ferramentas/planilha/gerar-pagina.mjs`), com a versão de teste e a dela liberada por código depois do Pix, e um **lead
  próprio**, `vivian-piacenti-planilha`, separado do lead do site (gravado em 18/11/2026, a pedido da sócia: "quero saber
  que ela acessou"; o card do site ganhou uma linha apontando para ele). Valor sugerido R$ 120, valor único (conferir com o Kaue antes de mandar). A pesquisa, as decisões, o passo a passo e a mensagem para ela:
  `docs/produtos/planilha-financeira.md`. O código da planilha dela nunca vai para o git.
- **Kit de divulgação de quem fecha** (20/11/2026, pedido do Kaue): quando o cliente fecha e o site vai ao ar, a
  Renderiza prepara o material para ele divulgar o site (o vídeo do site rolando, o flyer de Stories, a arte do feed e os
  textos prontos), numa página só dele em `/kit/<pasta>`, com o contador no card do lead (abriu, viu, deu play, baixou,
  copiou). Passo 9b do `docs/fechamento.md`; gerador `ferramentas/kit/gerar.mjs`; o primeiro é o da Rafaela.
- **Vídeo "Site e painel" para fotógrafas** (09/11/2026, pedido do Kaue): 36 s para mandar no WhatsApp, em
  `/gravacao/exemplo-site-painel-fotografia.mp4` (`instagram/reels-site-painel.html`). Mostra só o que o painel tem de verdade:
  o Meu site (mudar, salvar no rascunho, publicar), a agenda do estúdio, a campanha de Natal, clientes e entregas, contratos,
  financeiro e atendimento. Ficaram de fora, porque a fotografia ainda não tem: a agenda online, os cliques do site e a cor dos
  botões. O site de fotógrafa ainda não sai com as marcações do Meu site (`data-site-*`): quem fechar com o Meu site precisa
  delas no site entregue.
- **Rafaela Damaceno: fechou o site e o painel; a demo virou a proposta final** (14/11/2026): refeita com a marca dela (logo,
  paleta e marca d'água do Drive dela), as fotos do cenário de Natal 2026, letras e cores mais leves, sem a faixa nem a oferta
  da Renderiza e com a **agenda de verdade** (ensaio ou campanha de Natal com vagas, dia, horário livre, nome e WhatsApp, pedido
  pelo WhatsApp), que só mostra o que a Agenda do painel entrega. Sai do mesmo `gerar-fotografia.py`, por opções no `demo.json`
  (sem `renderiza`, `marca_img.topo`, `fotos_saida`, `marca_dagua`, `agenda`, `horario`; o topo do gerador explica); sem essas
  opções, as outras demos de fotógrafa saem idênticas. As fotos tratadas levam `data-k`: outra sessão gera de novo sem os
  originais. Fase 2, só depois que ela validar: as marcações do Meu site nos geradores de fotografia, a agenda online de
  fotografia no painel, a conta dela e o site no ar. O que entrou, de onde veio e o que conferir com ela:
  `demos/rafaela-damaceno-fotografia/ficha.md`. **O trilho da entrega (site no repositório dela + painel), com o prompt da
  próxima sessão: `docs/entregas/rafaela-damaceno.md`** (o modelo para os próximos clientes: `docs/entregas/README.md`). Lição de ambiente: a sessão precisa abrir no ambiente com rede livre e as
  variáveis `PAINEL_*`; no Default, o Drive, o Instagram, o Google e o próprio site ficam bloqueados.
- **Bia Maida fechou (17/11/2026): site + painel completo.** A demo virou o site dela (sem nada da Renderiza, com as 86
  fotos em alta que ela mandou por categoria) para a validação; o trilho da entrega, no modelo da Rafaela, está em
  `docs/entregas/bia-maida.md`.
- **Bia Maida: versão 2 da demo, com foco em eventos** (12/11/2026, pedido do Kaue): a Bia gostou da demo e pediu o foco em
  eventos no lugar do estúdio, fotos novas (32, pelo WhatsApp) e a demo refeita. O site virou uma página feita à mão, com a
  mesma identidade e mais movimento: `ferramentas/demo/gerar-fotografia-eventos.py` + `ferramentas/demo/modelos/bia-maida-eventos.html`
  (chave `eventos` do `demo.json`); a página de Natal ficou como estava. Não rodar o `gerar-fotografia.py` naquela pasta. O que
  mudou, de onde veio cada foto e o que conferir com ela: `demos/bia-maida-fotografia/ficha.md`. Lições: (1) fotógrafa quer a
  foto inteira: em pé 2:3 e deitada 3:2 numa linha de mesma altura (cada foto cresce na proporção dela), sem corte;
  (2) animação de entrada que corta a própria moldura (`clip-path`) faz a foto nunca aparecer, porque moldura toda cortada
  não conta como "na tela": a cortina vai na imagem de dentro; (3) testar com rolagem e cliques de verdade, não só com a
  página inteira capturada (foi assim que o defeito apareceu).
- **Fotógrafas: mensagem de primeiro contato no card** (17/11/2026, pedido do Kaue): a mensagem da Milena que fechou 2
  vendas (texto do Kaue, sem mexer) fica em `leads.mensagem_whatsapp` e aparece no botão **Copiar mensagem** do card,
  com o nome (`renderiza.ola` do `demo.json`) e o link da demo; o parágrafo do Natal só vai se a demo tem `natal.html`.
  Demo nova de fotógrafa: `python3 -I ferramentas/demo/mensagem-fotografia.py <pasta>` dá o SQL (só preenche quem
  está vazio; `--texto` mostra a mensagem). Preenchidas em 17/11: as 19 de Demo pronta e a Mariana Lima.
- **Fotógrafas: portfólio online** (09/11/2026, pedido do Kaue): a proposta deixa de ser "site" e vira portfólio online (galerias por ensaio, ensaios e valores, promoção, WhatsApp). O porquê e o formato estão em `docs/nichos/fotografos.md` (seção 10); a demo sai de `ferramentas/demo/gerar-portfolio.py`. Primeira: `/demo/olivares-fotografia`.
- `/exemplos/fotografia` (28/10/2026, pedido do Kaue): o Painel Renderiza para fotógrafas, com o **Estúdio Ciranda**
  inventado: agenda por horário e campanha de Natal com vagas (o que a pesquisa do nicho pediu). O card dos leads
  de Fotografia mostra o link com o código. Galeria de fotos não entra (guarda só o link). Como funciona: README.
  O site é o que o cliente do espaço vê (pago uma vez); o painel é o que a equipe usa (mensalidade). Explicar
  sempre a diferença, sem supor que a pessoa já sabe. Preço na página: R$ 49/mês com 2 módulos e até 5 pessoas,
  R$ 14,99 por módulo a mais, sem fidelidade, montagem grátis com o site. Nunca chamar o valor inicial de "taxa
  de ativação/adesão/implantação": é a **montagem do painel**. Nada de "em breve" (nem IA): tudo ainda é
  exemplo, e falar de módulo futuro dá a entender que os outros já estão prontos.
  O que cada módulo NÃO faz (fica escrito no "Bom saber" de cada um): a agenda online só vem com o site
  (fica dentro dele); a agenda da equipe é do painel, sem Google Agenda (dá para conversar); o financeiro é
  controle (dá baixa), não recebe nem cobra (sem Pix/boleto integrado); o contrato é termo de aceite digital,
  sem certificado digital, e o texto é do espaço (a Renderiza não escreve nem revisa contrato); o atendimento
  recebe sozinho só os pedidos da agenda online (WhatsApp e Instagram a equipe anota).
  Para os leads de eventos, mandar sempre o link com o código (**Copiar link do painel**, no lead): é ele que
  conta quem abriu (tabela `visitas`; README, "Exemplos de sistema"). O IP fica guardado para separar o cliente de
  nós; a página avisa no rodapé que conta a visita.
- **Painel Renderiza de verdade (28/10/2026):** colocar no ar o painel para clientes (login, Supabase e Vercel nos
  planos gratuitos, módulos reais, agenda online ligada ao site e o módulo novo **Meu site**, em que o cliente edita o
  site e, desconectado, o site volta sozinho à versão inicial). Tudo em `docs/painel-clientes/`: comece pelo README de
  lá; o trilho diz em que parada o projeto está. Nomes (28/10/2026): **Painel de prospecção** é o de `painel/` (leads, demos, Supabase
  `gxdwluswpczlfgvzxqvg`); **Painel Renderiza** é o produto para clientes (conta nova do Supabase, com produção e STG).

## Lote 2 (aprovado pelo Kaue em 29/09/2026): demos prontas (Dutra parada)

Saiu da varredura de 29/09/2026 (ver "Busca de novas óticas"). O Kaue vai mandar as fotos de cada uma
num lote de imagens no Drive, como no lote 1. Direção e alertas na `ficha.md` de cada pasta.

| # | Pasta | O que o Kaue disse |
|---|---|---|
| 1 | `otica-nina` | Aprovada, bom potencial. Muitas fotos e modelos da própria Nina que dá para usar, e as avaliações do Google para aproveitar. Aproveitar bem as imagens do Instagram, que o Kaue vai mandar no lote de imagens (Drive). |
| 2 | `boutique-dos-oculos` | Uma das óticas mais incríveis em fotos reais: nada de propaganda de marca, só clientes reais usando os óculos, felizes, dezenas e dezenas. O Instagram é uma galeria de clientes. A demo tem que ser espetacular, fora da curva, pensada como uma galeria de imagens, sem pensar duas vezes. Somar avaliações e a história. |
| 3 | `otica-haramaki` | Bom potencial, mas complexo: muito vídeo e pouca imagem (há algumas fotos de modelos para reaproveitar). Vai exigir expertise para aproveitar os vídeos. O dono parece ser o rapaz que está sempre nos vídeos; dá para trocar uma boa ideia. Grande possibilidade de fechamento; nota boa. |
| 4 | `nova-otica-bonsucesso` | Muito boa. O casal de donos posa bastante com os óculos; a loja é bonita e bem fotografada. Dá para fazer uma boa demo. Aprovada. |
| 5 | `otica-vitoria-mairipora` | Aprovada na triagem. |
| 6 | `otica-martinez-ramos` | Aprovada na triagem. |
| 7 | `otica-wagner` | Potencial bem bom; a paleta de cores é bonita, dá para fazer um site bem bacana. Cuidado: existe outro Instagram, @oticawagner, de outra cidade. Não confundir. |
| 8 | `otica-dutra` | Aprovada na triagem. |
| 9 | `otica-italo-setti` | Aprovada na triagem. |
| 10 | `cupece-oticas` | Aprovada na triagem. |
| 11 | `otica-perfil` | Aprovada na triagem. |
| 12 | `otica-pocopetz` | Aprovada na triagem. |
| 13 | `oticas-rvn` | Aprovada na triagem. |
| 14 | `otica-studio7` | Aprovada na triagem. |
| 15 | `lez-otica` | Aprovada na triagem. |

As 15 estão no painel com id igual ao nome da pasta e as observações do Kaue: 14 em **Demo criada** e a
Dutra em **A trabalhar** (parada: o @oticadutra é de outra Dutra, em Manaus, e falta foto da loja real).
Ficaram para uma próxima leva (boas, com
ressalva): Evangélica, Yannis, Nomura, Vizzuti, Zóio, Judá, Alianza, Millennium Express, Spaziani,
Dr. Ótica, Pontes, Ojota e Majestic. Recusadas na triagem: Studio do Óculos, Gold Vision, Renova,
Ricoo, Queirooz, Imagem Ótica, MedÓtica e De Óculos.

## Lote 3 (escolhido pelo Kaue em 05/10/2026): demos prontas

Saiu da varredura de 05/10/2026 (ver "Busca de novas óticas"). O Kaue escolheu as 10 primeiras da lista e
mandou uma extra (Ponto Xys); as fotos vieram do Drive (pasta `1-1bK1Vdv56SryYloT_MRJXTI1XYsXBZu`, a página
do Instagram salva de cada uma). Ele ainda vai mandar as próximas do lote. Direção, fontes do WhatsApp e
alertas na `ficha.md` de cada pasta.

| # | Pasta | Onde | Destaque |
|---|---|---|---|
| 1 | `otica-machado` | Jardim Satélite, São José dos Campos | A Amanda, consultora de imagem óptica desde 2016; 89,7 mil seguidores. |
| 2 | `optica-cris-masson` | Centro, Ribeirão Preto | 5,0 com 1.397 avaliações; jardim, café e brinquedoteca. |
| 3 | `optica-universe` | Sítio Pinheirinho, São Paulo | Coleção própria de óculos de sol (Série Constelações). |
| 4 | `otica-flash` | Centro, Nova Iguaçu (RJ) | Casal de donos; óculos prontos em até 40 min. |
| 5 | `otica-ranulpho` | Campo Grande, Rio de Janeiro | Desde 1978, 45 mil óculos; horário com pausa do almoço. |
| 6 | `otica-six` | Centro, Peruíbe | Mais de 18 anos, consertos, crianças. |
| 7 | `otica-plus-optical` | Higienópolis, São Paulo | Adulto, teen e kids, espaço kids; tem outra loja nos Jardins. |
| 8 | `otica-niteroi-prime` | Icaraí, Niterói (RJ) | Consultoria de imagem gratuita (visagismo e coloração pessoal). |
| 9 | `freitas-otica` | Méier, Rio de Janeiro | 40 anos no Méier, loja reformada em 2025. |
| 10 | `otica-personnalite` | Jardim Aeroporto, Bauru | Grifes de luxo, envio para todo o Brasil. |
| extra | `otica-ponto-xys` | Centro, Peruíbe | Extra do Kaue. É colega da Six, mas **as duas demos não têm nenhuma relação**. |

As 11 estão no painel em **Demo criada**, com id igual ao nome da pasta e próxima ação "Enviar a demo pelo
WhatsApp".

## Lote 6 (escolhido pelo Kaue no Drive em 13/10/2026): demos prontas

O Kaue pôs no Drive (pasta "lotes-leads-6-12.10.26") a página do Instagram salva de cada ótica que faz sentido
para ele, dos lotes 4 e 5; a que não está lá não entra. Eram 15 pastas; **Cristã e Fernanda ficaram de fora**:
a bio da página salva era de outra cidade (Chapadinha-MA e Campo Grande-MS), apesar de as fotos baterem com o
Google. As 13 estão no painel em **Prontas para trabalhar** (`demo_pronta`), com demo, vídeo no formato do
Reels e flyer de Stories, e próxima ação "Enviar a demo pelo WhatsApp". O que conferir antes de mandar está na
`ficha.md` de cada pasta e nas observações do lead.

| # | Pasta | Onde | Destaque |
|---|---|---|---|
| 1 | `otica-loren` | Jardim São Paulo, São Paulo | 12,3 mil seguidores; famílias clientes desde a inauguração. |
| 2 | `oticas-manuella` | Parque São Domingos, São Paulo | O nome é da filha da dona; ZEISS e Varilux; 341 avaliações 5,0. |
| 3 | `otica-dom-outlet` | Matriz, Mauá | Mais de 500 modelos, consultoria de imagem. |
| 4 | `otica-miriades` | Lavras, Guarulhos | Básico bem feito (pouca foto própria); cafezinho e óculos em 1 hora. |
| 5 | `oticas-gaffa` | Bangú, Santo André | Nova fase com o João Paulo como dono; slogan "Precisão diante dos seus olhos". |
| 6 | `oticas-inovisao-lapa` | Lapa, São Paulo | "Sem pressão" (das avaliações); fotos cortadas acima do texto dos vídeos. |
| 7 | `optica-latinos` | Jardim Santa Teresinha, São Paulo | Exame com médico oftalmologista e ótica no mesmo endereço. |
| 8 | `oticas-lumiare` | Matriz, Mauá | Ótica de família; fica na mesma avenida da Dom Outlet. |
| 9 | `otica-indira` | Jardim Popular, São Paulo | Famílias inteiras de clientes; a Gabriela e a Maria. |
| 10 | `otica-beauty-eyes` | Santa Paula, São Caetano do Sul | Ótica e moda (Optic & Dress), grifes; vídeo no clima grife. |
| 11 | `oticas-atlanta` | Vila Valparaíso, Santo André | 1 ano, marca própria, venda online pelo Linktree (conferir). |
| 12 | `oticas-bunny` | Centro Empresarial (Jardim São Luís), São Paulo | Dentro do Centro Empresarial e a domicílio. |
| 13 | `oticas-gaiotto` | Jardim Munhoz Júnior, Osasco | Segunda loja (a primeira é em Barueri); a Ananda. |

Fotos de campanha de marca (modelos de estúdio e famosas, como Sabrina Sato) e artes com texto, preço ou cara
de IA ficaram de fora em todas; quando o Instagram é quase só vídeo com texto (Inovisão, Gaffa, Atlanta), a foto
entra cortada acima do texto (`box` no `demo.json`).

## Quando uma demo fica pronta

1. `demos/<pasta>/index.html` na `main` deste repositório: a Vercel publica em `/demo/<pasta>`.
2. No painel (Supabase), no lead da ótica: `link_demo = '/demo/<pasta>'` (caminho relativo, sem o
   domínio) e etapa `demo_pronta` (Prontas para trabalhar). A checklist padrão entra sozinha (gatilho
   `leads_ajustar_checklist`) e a próxima ação vira "Enviar a demo e o vídeo". O painel mostra a etiqueta "demo ↗" na
   tabela e no kanban, e o botão "Copiar link da demo para enviar" nos detalhes monta o link completo.
   Ao gravar o `link_demo`, o banco cria sozinho o prazo da demo: **7 dias no ar** (tabela `demos`,
   `vale_ate = hoje + 7`). Demo sem lead: `insert into public.demos (id, dono) values ('<pasta>', '<uuid do Kaue>')`.
3. Atualizar a `ficha.md` (situação `pronta · data`) e a tabela do `README.md`.
4. **Flyer de Stories junto com a demo** (pedido do Kaue em 06/10/2026, vale para toda demo nova): ver abaixo.

## Primeiro contato pelo WhatsApp

**Mensagens prontas: descontinuadas em 09/10/2026.** O painel não mostra mais as mensagens prontas (1 · Abrir
conversa, 2 · Mandar a prévia e Retomar): a equipe não usava. **Não gerar `mensagem_whatsapp` para demos novas.**
Os textos antigos continuam no banco, e o modelo em `painel/src/mensagem.js` (pode servir para a mensagem de
encerramento do fluxo de Em andamento).

Continua valendo, do pedido do Kaue de 08/10/2026: o contato **não pode ter cara de golpe nem de spam**.
Mensagem que chega de número desconhecido já com link ("acesse aqui") é o formato do golpe e é a que é ignorada.

**A prévia do link** (`scripts/montar-site.mjs`): toda demo sai com as meta `og:` (título e descrição da
demo) e a foto do topo em `/demo/<pasta>/capa.jpg`. O link chega no WhatsApp com a foto e o nome da própria
loja, o que nenhum golpe tem. Demo com fotos só em WebP fica sem a foto na prévia.

**Regras do texto** (quando a Renderiza escrever uma mensagem para alguém):
- Um link só, o da demo. Nada de "clique aqui", "acesse", urgência, preço, promoção ou encurtador de link.
- Um detalhe real da loja, tirado da ficha e do que a demo mostra. Nome de pessoa só quando a ficha confirma
  quem é (ex.: "Falo com a Nina, da Ótica Nina?").

**Para não virar spam** (o que mais pesa no bloqueio do número e em ser ignorado):
- Mandar do número da Milena, com WhatsApp Business: foto/logo, nome "Milena · Renderiza", descrição e o
  site. Quem recebe toca no nome para conferir; o perfil tem que confirmar a mensagem.
- Poucos por dia (10 a 20), espaçados, em dia útil e horário de loja aberta.
- Responder rápido quando responderem; o vídeo da própria loja convence mais que o link.
- Número fixo só recebe WhatsApp se for WhatsApp Business.

## Prazo das demos (7 dias)

Pedido do Kaue em 06/10/2026: demo não fica no ar para sempre. Cada uma vale **7 dias a partir da
criação** e depois sai do ar sozinha; para reabilitar, é no card do lead.

- **Como funciona:** `middleware.js` (Routing Middleware da Vercel) roda antes de cada `/demo/<pasta>` e
  pergunta ao Supabase `demo_liberada(pasta)` com a chave pública. No ar = `no_ar` ligado e `vale_ate`
  (último dia, horário de Brasília) de hoje em diante, ou sem prazo. Fora disso, responde 410 com a
  página "Esta demonstração saiu do ar" e um botão para a ótica pedir de novo pelo WhatsApp da Renderiza
  (é uma deixa para retomar a conversa). Na dúvida (banco fora, sem configuração, pasta sem linha), a
  demo **abre**: erro nunca derruba demo.
- **Reabrir grátis por 1 hora (28/10/2026, pedido do Kaue):** demo **vencida** (não a desligada no painel) mostra
  na página de fora do ar o botão "Reabrir por 1 hora, grátis". O lead pode usar **uma vez por demo**
  (`demos.reaberta_pelo_link_em`, `demos.liberada_ate`, funções `demo_situacao` e `reabrir_demo`); da segunda vez
  em diante, a página só oferece o WhatsApp e a demo só volta pelo painel. A página conta a volta da pessoa e os
  cliques (tela Atividade), e a seção Demo do lead mostra "Reaberta pelo lead" enquanto durar a hora.
- **No painel:** etiqueta "Demo no ar até …" no topo do card do lead (clicando, vai para os controles) e
  seção **Demo**, logo abaixo de Andamento: situação, chave **No ar**, **Vale até**, **Reabilitar por 7 dias**
  (ou **7 dias a partir de hoje**) e **No ar sem prazo**. Etiqueta "demo expirada" / "demo fora do ar" na
  tabela e no kanban. Antes de mandar um link de novo, conferir que a demo está no ar.
- **Demo nova:** nasce com 7 dias pelo gatilho do `link_demo` (passo 2 acima). Para dar mais tempo a quem
  está em conversa, reabilitar no card.
- **As que já existiam em 06/10/2026 (as 42 publicadas):** todas com `vale_ate = 13/10/2026`. Quatro não
  têm lead com link (lu-elegante-modas, otica-smart, otica-vip-lapa, oticas-f-dias): o prazo delas só muda
  pelo banco (`update public.demos set vale_ate = ... where id = '<pasta>'`) ou pondo o link num lead. A
  `otica-dutra` não tem página publicada (parada); ganha o prazo quando entrar no lead.
- **O flyer não tem prazo** (`/flyer/<id>.png` é presente para a ótica guardar).

## Vídeo de apresentação da demo (MP4 ~30 s): o padrão

Pedido do Kaue em 07/10/2026: um vídeo curto da demo para mandar à ótica no WhatsApp, como apresentação.
O primeiro foi o da **Ótica Machado** (`gravacoes/otica-machado.mp4`, 31 s; o Kaue aprovou: "ficou muito
bom"). Depois ele pediu um **modelo leve**, como a linha das demos. É este:

**Passo a passo (uns 3 minutos por ótica, demo da linha comum):**
1. `node ferramentas/video/roteiro.mjs <pasta-da-demo> [id-do-lead]` → `gravacoes/<id>.json`. Sai da própria
   demo: cores, fontes, nome, bairro, hora com a loja aberta e as cenas que ela tem.
2. Revisar o JSON: dá para pôr o nome do dono na legenda da história ("A história da loja e da Amanda") e
   trocar o texto das cartelas. O resto já vem pronto.
3. `node ferramentas/video/gravar.mjs gravacoes/<id>.json --ensaio` (~10 s): um quadro por parada, com a
   legenda, e as cartelas, em `gravacoes/<id>-ensaio/` (não commitar). Olhar se nada ficou coberto.
4. `node ferramentas/video/gravar.mjs gravacoes/<id>.json` → `gravacoes/<id>.mp4`. Conferir 8 a 10 quadros
   (`ffmpeg -ss <t> -i … -frames:v 1`).
5. Na `main`, vai ao ar em `/gravacao/<id>.mp4`; no lead, `link_gravacao = '/gravacao/<id>.mp4'`. O painel
   mostra **Assistir** / **Baixar MP4** na seção Demo e **Baixar vídeo** no cabeçalho do card.
Demo feita à mão (sem `demo.json`): escrever o roteiro copiando `gravacoes/otica-machado.json`.

**Versão "show" (~45 s, para lead com bom potencial):** `roteiro.mjs <pasta> [id] --show`. Abertura em
montagem: 4 fotos com gente em tela cheia, trocando com movimento lento, o nome em duas linhas (a última
palavra grande, em destaque) e a frase da ótica; mais paradas (os dois carrosséis, o atendimento, o
Instagram); fechamento com o site inteiro rolando dentro de um celular. A música põe uma nota em cada troca
de foto. A primeira foi a da **Pocopetz** (`gravacoes/otica-pocopetz.json`, 44,8 s, 5,9 MB, 07/10/2026):
no ensaio, trocar foto que corte rosto ou deixe mancha no canto (`abertura.fotos` e `pos_fotos`) e fugir de
foto marcada como duvidosa na ficha (ex.: possível campanha de marca).

**Clima (08/10/2026):** o Kaue pediu pegadas diferentes por ótica. `roteiro.mjs … --show --clima=<x>` grava
`"clima"` no roteiro, e ele muda a montagem, a rolagem e a trilha juntas:
- `leve` (padrão): o de sempre, ~96 bpm, nome em itálico na cor da marca.
- `sobrio`: confiança e seriedade, para ótica com poucas fotos (**Bonsucesso**). Fusões lentas, nome reto e
  pesado, frase reta, rolagem mais calma, paradas 15% mais longas; trilha ~80 bpm, piano em semínimas, pulso
  discreto, sem caixa.
- `descolado`: cortes rápidos (até 6 fotos), nome em caixa alta numa faixa na cor da marca, rolagem ágil,
  paradas 12% mais curtas; trilha ~118 bpm com bumbo em todo tempo e chocalho em semicolcheias (**Universe**).
- `grife`: fusões longas e movimento quase parado, "ÓTICA" pequeno e espaçado sobre o nome fino, frase em
  itálico clara, rolagem lenta, paradas 25% mais longas; trilha ~72 bpm, acordes de jazz (ii–V–I com nonas),
  quase sem bateria e mais reverb (**Personnalité**).
Nome comprido na montagem quebra em duas linhas equilibradas e só então encolhe ("Boutique / dos Óculos").

**Formato "reels" (pedido do Kaue em 13/10/2026, o padrão das óticas a partir do lote 6):** a abertura e o
fechamento continuam os da versão show; no meio, no jeito do Reels da Renderiza (`instagram/reels-cliente-perdido.html`),
o site real da demo roda dentro de um celular na parte de baixo, e em cima fica uma legenda grande, sem voz, que
conta a história e provoca de leve: uma pergunta ou dor que o dono nem percebeu e o site respondendo. Sem exagero,
sem preço, sem promessa e sem nada inventado. 6 paradas, ~48 s.
- **Texto claro, não charada** (revisão do Kaue, 13/10/2026): a primeira versão tinha frases curtas e enigmáticas
  ("A Gaffa entrou numa nova fase. Quem procura já sabe?", "31 avaliações. Quem procura vê isso hoje?") e pouco
  tempo para ler. Agora cada parada tem uma frase completa, que segue a mesma pessoa do começo ao fim, e uma linha
  de apoio que explica. O arco: "Hoje, quem procura uma ótica *começa pelo celular.*" / "Quer ver a loja, os
  modelos e a opinião de quem já comprou." → "Descobre que a Gaffa *está numa nova fase.*" / "A loja foi
  renovada e tem um novo dono, o João Paulo..." → "Vê as armações *antes de sair de casa.*" → o diferencial da
  loja → "E lê o que *os clientes contam.*" / "Nota 5,0 em 63 avaliações no Google, sem precisar procurar." →
  "Quando decide, *chama no WhatsApp com um toque.*" / "O endereço, o horário e o caminho para chegar estão logo ali."
- O tempo parado sai do tamanho do texto (3,4 a 5,6 s; a legenda fica na tela também durante a rolagem até a
  próxima). As legendas de cada ótica ficam no `gravacoes/<id>.json`.
- `python3 ferramentas/video/reels.py <id> <spec.json>` monta `gravacoes/<id>.json` com `"formato": "reels"` a
  partir do roteiro show e de um spec curto: uma legenda por parada (`[tipo, legenda, sub]`, tipos na ordem da
  página: topo, story, armacoes, estilo, estilos, rosto, atendimento, reviews, insta, visite), o acento clareado
  que o `gerar.py` imprimiu, as fotos da montagem, o clima e o nome da abertura. O trecho entre `*` sai na cor.
- Depois, `gravar.mjs … --ensaio` (a moldura com a legenda, o site e o celular, montados por parada) e a gravação.
- O fechamento sai "Tudo num lugar só, / com a cara da <nome>." (trocar no spec quando o nome partir mal).

**Vídeo de divulgação de um site que já está no ar (cliente, 12/10/2026):** o mesmo gravador, para o cliente
postar nos Stories, no Status e no Reels dele. Sem "venha comprar com a Renderiza": o roteiro leva `"url"` (o site
no ar) no lugar de `"demo"`, `"assinatura": "@loja"` no canto das cartelas (no lugar da marca da Renderiza; `""`
tira) e `"legenda_baixo": 170`, que sobe a legenda para fora da descrição e dos botões que o Instagram põe por cima.
Abertura "Site novo no ar / Conheça o site da", fechamento "Visite o nosso site" + o endereço. Primeiro: a
**Lú Elegante** (`gravacoes/lu-elegante.json`; o MP4 vai para `rascunhos/` e é mandado para ela, não vai ao ar).
O mapa do Google do site entra na rolagem do fechamento como foto (fora da tela ele sai em branco).

**O que faz o vídeo ficar bom (revisão do da Machado):**
- **É o site de verdade, no celular**, sem maquete: a ótica se reconhece. Gravado quadro a quadro com o
  relógio da página parado, então rola liso mesmo com a máquina lenta, e as animações de entrada da
  demo aparecem como no celular.
- **Roteiro curto e com ritmo:** abertura de 3 s, 7 paradas de 1,5 a 3 s com rolagem suave de ~1 s entre
  elas, fechamento de 3,5 s; 30 s no total.
- **Uma legenda curta por parada**, dizendo a função ("Vitrine com fotos reais", "Avaliações reais do
  Google", "WhatsApp e rota a um toque"). O gravador procura sozinho a parada em que a legenda não cobre
  título nem texto (descontando a animação de entrada, que desce os blocos 22 px).
- **O "dedo" mostra que dá para mexer:** passa o carrossel, toca no seletor de rosto (a resposta muda na
  tela) e no botão do WhatsApp.
- **Abertura com a cara da ótica** (foto do topo da demo, cores e fonte dela) e **fechamento que puxa a
  conversa**: "Seu site novo já está pronto." e "Gostou? É só responder esta mensagem."
- **"Aberto agora" certo:** a hora do roteiro é de loja aberta (sai do horário da demo).
- **Primeiro quadro bonito:** foto e nome já aparecem no quadro 0, porque ele vira a miniatura no WhatsApp.
- **Leve:** grava em 1080 e entrega em 720 × 1280 (~4 MB com música; o WhatsApp reduz para isso de todo
  jeito). `"resolucao": 1080` para Instagram (~6 MB). Áudio sempre presente (trilha ou faixa muda), senão
  o WhatsApp pode tratar como GIF.

**Música (aprovada; vai em todos desde 08/10/2026):** `"musica": "auto"` gera uma trilha original com
`ferramentas/video/musica.py` (sintetizada aqui, sem direito de terceiros; precisa do numpy: numa máquina nova,
`python3 -m pip install numpy`): piano elétrico em arpejo, pad,
baixo e bateria leve, em dó maior, ~97 bpm; o groove entra com o site e o acorde final cai no fechamento.
`"musica": "caminho/arquivo.mp3"` usa uma faixa escolhida (com entrada e saída suaves); sem o campo, faixa
muda. O roteiro gerado já vem com `"auto"`; `"clima"` muda o jeito da trilha (acima).

**No ar (08/10/2026):** a pedido do Kaue ("pode incluir direto no painel de cada um"), com `link_gravacao`:
- show: Studio 7, Boutique dos Óculos, Bonsucesso (sóbrio), Universe (descolado), Personnalité (grife) e
  Laodicéia (roteiro à mão, demo antiga);
- padrão com música: Machado (troca o antigo, sem música), Ponto Xys, Plus Optical e Six.
Depois, também a pedido dele ("para ficar registrado"), os que só tinham ido pelo chat: Pocopetz, Wagner,
Lez e Haramaki (show, como foram mandados) e Cris Masson (padrão, regravado no modelo atual). A demo da
Wagner ainda tem fotos com texto e preço no carrossel; o vídeo não mostra nenhuma.

**Ensaio x vídeo:** no ensaio a página pula direto para a parada, e às vezes um bloco ainda aparece apagado
(a animação de entrada não começou). No vídeo a rolagem é contínua e ele aparece; na dúvida, conferir o
quadro do vídeo. Botão de seção logo abaixo de um título comprido (atendimento) fica embaixo da legenda:
nessa cena, `"legenda_no_topo": true` com `"ajuste": -70`.

**Regras:** só o que a demo mostra (sem preço, sem promessa, sem dado novo); legendas de função, sem
adjetivo vazio; nada de rosto cortado na parada (conferir no ensaio).

## Flyer de Stories (cortesia para retomar o contato)

**Para que serve:** o Kaue manda a demo e quase sempre recebe vácuo. No dia seguinte, ou alguns dias
depois, ele retoma com o flyer: "Oi, esqueci de te mandar esta cortesia... E aí, conseguiu olhar a
demo?". A arte é um presente pronto para os Stories da ótica, pensado para **atrair cliente da ótica**: o
dono tem que ver e gostar. A gentileza puxa a resposta.

- **Como é:** PNG 1080 × 1920 feito pelo `ferramentas/flyer/gerar.mjs` a partir de `flyers/<id-do-lead>.json`
  (nome da ótica, bairro, fonte e cores da demo, uma foto em arco, selo do Google, título e texto da demo,
  botão do WhatsApp, endereço e Instagram). **Uma foto só:** nada de foto menor de complemento (polaroid);
  o Kaue achou que pesava, menos é mais. Nada importante nos 200 px de cima nem nos 170 de baixo (o
  Instagram cobre).
- **Regras:** os mesmos dados conferidos da demo; foto real, de gente sorrindo (cliente, família,
  criança, equipe) antes de produto; a nota só aparece se for 5,0 (abaixo disso, estrelas e total); o
  WhatsApp é o que a ótica divulga para cliente (fachada, bio, Google), não o número pessoal do dono;
  dentista leva nome e CRO do responsável. O gerador avisa quando o texto encosta no botão ou o rodapé
  estoura: encurtar.
- **Quem recebe:** os leads com demo em Em andamento que não responderam (até 09/10/2026, Contato iniciado e
  Em conversa; todos têm flyer desde 08/10/2026). Os leads antigos sem demo, cadastrados em 02/10 e parados
  em Em conversa, não entram: não seguiram o contato.
- **Passo a passo:** `python3 ferramentas/flyer/extrair.py <pasta-da-demo>` tira as fotos da demo para
  `rascunhos/flyer/fotos/<pasta>/` (com `folha.jpg` para escolher); escrever `flyers/<id>.json` (modelo:
  qualquer um da pasta); `node ferramentas/flyer/gerar.mjs flyers/<id>.json` grava `flyers/<id>.png`;
  conferir a imagem; na `main`, a Vercel publica em `/flyer/<id>.png`; no lead, `link_flyer = '/flyer/<id>.png'`.
  O caminho das fotos no JSON é o da sessão que fez o flyer: para refazer, extrair de novo e apontar.
- **No painel:** detalhes do lead → seção **Flyer para Stories** (prévia, "Baixar PNG" e "Copiar
  mensagem"), e o botão rosa "Baixar flyer" nas ações rápidas. Só o PNG vai ao ar (o JSON não).
- **Feitos em 06/10/2026 (9):** os 8 de **Em conversa** (CatGlass, MS Odontologia, Embu Ótica, Franco,
  D&R, Interativa, Líder, Perez) e o Ateliê Óptico Jabaquara (**Contato iniciado**). A Embu não tem
  demo: fotos do Google e do Instagram, e no flyer vai o WhatsApp da fachada, (11) 97544-0148 (o da
  lista do Kaue, (11) 93911-3099, é outro).

## Material de cada ótica

- O Kaue separou fotos e referências de cada ótica e sobe como zip na pasta `referencias/` do ramo
  **`referencias`** deste repositório (ramo separado, sem histórico em comum com a `main` e não
  publicado na Vercel), um zip por ótica com o nome da pasta (`otica-sales.zip`…). Para ler:
  `git fetch origin referencias` e `git show origin/referencias:referencias/<arquivo>` (ou um
  `git worktree` do ramo). Foto bruta **nunca** entra na `main`: na demo vão só as escolhidas, dentro do
  `index.html`. (Antes, o lugar era `referencias-demos/` no `garimpo-brasuca`; confira lá também.)
- Lote atual: `lotes-leads-1 - 28.09.26.zip` no Google Drive do Kaue (link compartilhado no chat, id
  `1e7NrO_LcfQpwqFBb1aHOVngsGQCkSZ65`). Baixar com
  `curl -sSL "https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t"`.
  Cada pasta é uma página do Instagram salva: pegou só a janela de posts que estava carregada, às
  vezes antiga (Sales 2024, Amitié 2026, Ateliê 2023, Interativa 2020–23, Líder 2020–21,
  Laodiceia 2021, Mogi 2019, D&R 2018). Conferir a data antes de usar uma foto.
- **Avaliações do Google: o Claude pega sozinho** na hora de fazer a demo.
- **Fotos sem o zip (desde 02/10/2026, testado na Ótica Nina):** o Instagram bloqueia o perfil e a API
  sem login, mas dá para pegar sozinho:
  1. `ferramentas/igembed.py <@>`: os 6 posts mais recentes (embed público).
  2. `ferramentas/ig-post.py <shortcode> <pasta>`: cada post em tamanho cheio, com todas as fotos do
     carrossel e o vídeo (mp4). Vídeo vira foto: tirar quadros com o ffmpeg (`imageio-ffmpeg`).
  3. `ferramentas/fb-fotos.mjs <pagina> <pasta>`: a página da ótica no Facebook costuma replicar os posts
     do Instagram; a grade abre sem login e as fotos saem em 1024 px (a Nina deu 147).
  4. Fotos da ficha do Google (fachada) quando faltar.
  O zip do Kaue continua valendo quando a ótica não tem Facebook ou tem poucos posts.

## Como pegar dados do Google Maps daqui

- `ferramentas/achar-lugar.mjs` (id do lugar) e `ferramentas/avaliacoes-google.mjs` (endereço, telefone,
  horário e depoimentos): o caminho usado a partir da Ótica Sales.
- A ficha às vezes abre com uma foto só ou só com o horário de hoje: rodar de novo `fotos-google.mjs` e
  `horario-google.mjs` (no lote 3, a segunda tentativa trouxe 16 fotos da Cris Masson e a semana inteira de
  4 óticas). Horário com pausa para o almoço sai com as duas faixas ("9h às 13h e 14h às 18h").
- `ferramentas/maps-mob.mjs`: busca no Google Maps em modo celular e devolve nome, nota e nº de
  avaliações. Uso: `node maps-mob.mjs saida.json "Nome da ótica cidade"`. No modo desktop o painel
  não carrega sem tela; no modo celular funciona.
- Depoimentos: abrir a página do lugar no Maps (URL com o id do lugar e `!9m1!1b1`, que abre a aba de
  avaliações) com Playwright, clicar em "Mais" para expandir e ler os elementos `[data-review-id]`.
  Ordenar por "Mais recentes" e "Maior nota" para ter variedade.
- Playwright: Chromium em `/opt/pw-browsers/chromium`, com o proxy do ambiente
  (`proxy: { server: process.env.HTTPS_PROXY }`).

## Busca de novas óticas (quando pedir)

Critérios (régua do Kaue, 13/10/2026, depois que o lote 4 veio fraco): **ótica estabelecida e com vida no
Instagram**, que tenha porte para pagar R$ 500 no site. Exemplo de referência: a Ótica BluLens (Capão Redondo,
5,0 com 300 avaliações, 5,5 mil seguidores).
- Grande SP; independente (uma ou duas lojas; nada de rede ou franquia); Google com nota 4,8+ e **60 ou mais
  avaliações** (sem teto).
- Instagram com **1.000+ seguidores** (de preferência 2.000+), post nos últimos 45 dias, **rosto e vida**: dono
  ou equipe aparecendo, vídeo, loja de verdade. Pouca arte pronta, pouco texto, nada com cara de IA. Olhar a
  folha de fotos de **todas** antes de escolher.
- **Sem site próprio**, conferido de verdade (domínio do Google que não existe mais é ótimo gancho).
- WhatsApp de celular e o nome de quem atende ou do dono, quando as avaliações mostram.
- A régua de loja pequena do estudo do ciclo 1 (10 a 120 avaliações, 300+ seguidores) trouxe perfis fracos,
  com arte pronta e pouca gente: não usar de novo.
Entregar lista numerada com: nome, @ com link, bairro/cidade, por que parece boa, seguidores, último
post, dono aparece, site, WhatsApp, nota/avaliações, quem atende (e o nome do dono), alerta. No fim, uma
linha com os descartes.

Como foi feita a do lote 2 (ferramentas em `ferramentas/`):
1. `maps-lista.mjs`: lista do Google Maps por bairro ("ótica em Tatuapé São Paulo"), 20 por busca.
   Foram 112 bairros e cidades da Grande SP, 1.785 óticas diferentes.
2. Filtro: fora redes, franquias e nomes com 3+ unidades; nota 4,7+; 20 a 1.200 avaliações.
3. `maps-lugar.mjs`: site, telefone, endereço e redes de cada lugar. Fora quem tem site funcionando.
4. `igembed.py`: lê o embed público do perfil (`/<usuario>/embed/`): seguidores, posts e os 6
   últimos posts com data, legenda e foto. É o único jeito de ler o Instagram daqui sem login.
   `achar-ig.py` tenta variações do nome quando o Google não aponta o @.
5. Fora sem post em 90 dias e com menos de 800 seguidores; folha com os 6 posts de cada uma para
   olhar se o dono aparece e se as fotos são reais.
6. **Confirmar a cidade de todo @ achado pelo nome** (legenda com a rua ou busca na web): no lote 2,
   vários eram de outra cidade (Soberana = Itajaí, Tradição = BH, Nostra = Argentina).

Lote 3 (05/10/2026): mesma linha, com os scripts versionados em `ferramentas/prospeccao/` (passo a passo e o que
ajustar para outro nicho no README de lá). Régua mais alta: nota 4,8+, 40+ avaliações, Instagram com post em 45 dias e
1.000+ seguidores. 22 + 7 de reserva (lista no chat de 05/10/2026): o Kaue escolheu as 10 primeiras e uma
extra (seção "Lote 3") e ainda vai mandar as próximas.

Lote 4 (12/10/2026): primeiro com o perfil do estudo. Funil: 152 buscas novas somadas às de 29/09 e 05/10 →
3.172 óticas da Grande SP → 615 no filtro → 473 sem site → 84 com Instagram ativo e celular → avaliações
lidas → 10 + 8 de reserva (lista no chat de 12/10/2026; nada cadastrado no painel). Passos e scripts novos no
README de `ferramentas/prospeccao/` (`sinais.mjs` e `pontuar.py` para as avaliações, `conferir-ig.py` e
`dominios.py` para conferir). O que aprendi:
- **O local marcado nos posts confere o @.** O embed traz o local de cada post e a legenda inteira: 9 dos 84 @
  achados pelo nome eram de outra cidade, e para 4 deles o certo apareceu testando variações (`--procurar`).
- **Sem login o Google mostra só umas 5 avaliações por lugar**, o que basta para ver quem atende: "a Priscila,
  dona dessa ótica", o dono que responde "ah sua linda, gratidão!" e o mesmo nome em várias avaliações.
- **Quatro leads do painel estão com o @ de outra cidade** (conferido pelos posts em 12/10/2026): Dutra
  (Manaus), LL Vision (DDD 84), Veneza (Feira de Santana) e Lúmina (Barreiras-BA). Nenhum tem demo (a Dutra
  está parada no lote 2), mas a demo sairia com fotos de outra loja e a DM pelo Instagram iria para a loja
  errada. Conferir antes de usar.
- O Kaue achou o lote 4 fraco (lojas pequenas demais, arte pronta, pouca gente): virou a régua acima.

Lote 5 (13/10/2026), com a régua nova: mesmas listas → 457 óticas com 60+ avaliações e nota 4,8+ → 288 sem site →
52 com 1.000+ seguidores e post recente (mais 4 achadas numa segunda busca de @, devagar, porque o Instagram
corta quem consulta rápido demais) → todas olhadas na folha → 13 + 6 de reserva (lista no chat de 13/10/2026; nada
cadastrado no painel). O que aprendi:
- **Comparar as fotos da ficha do Google com as do Instagram** confirma o @ quando a legenda não traz endereço:
  fachada, logo, cor da loja e as pessoas batem (`ferramentas/fotos-google.mjs` baixa as do Google).
- 12 dos 52 @ achados pelo nome eram de outra cidade ou país; mais 2 não bateram com a loja do Google nas fotos.
- Curtidas por post não servem de régua: ótica com 5 mil seguidores tem 5 a 15 curtidas por post.
- **A bio da página salva é a prova do @** (lote 6): a comparação de fotos validou a Cristã e a Fernanda, mas a
  bio (endereço, DDD do WhatsApp) mostrou outra cidade. Com a página salva do navegador do Kaue, ler a bio antes
  de tudo; a foto só confirma.

## Dentistas

Segundo nicho, depois das óticas. Antes da busca, o painel já tinha a Clínica MS Odontologia (Itapevi, demo
`/demo/ms-odontologia`, que é a referência) e a Clínica Macena (Ferraz de Vasconcelos).

**Critérios:**
- Clínica ou consultório independente: nada de OdontoCompany, Sorridents, Oral Sin, Odonto Excellence,
  AmorSaúde, Dr. Consulta, nome com 3+ unidades ou clínica popular/de convênio.
- Google com nota 4,8+ e 40+ avaliações.
- Sem site, ou com site quebrado, no Canva, link na bio ou página gratuita do Google (marcar qual). Site bom
  de agência fica de fora.
- Instagram com post nos últimos 45 dias e 1.000+ seguidores (vale o da clínica ou o pessoal do dentista),
  com o dentista aparecendo em fotos reais.

**Regra do Kaue para todo dentista (08/10/2026):** fotos bonitas, nada chocante nem feio (cuidado com os
exemplos de tratamento); o site tem que ficar bonito; a clínica tem que ser apresentável, senão nem entra.
Diferente das óticas: **capa de vídeo como foto não fica legal**. Perfil com muito vídeo pede escolha
cuidadosa das imagens.

**Regras do CFO na demo** (Código de Ética Odontológica, arts. 43 e 44; Resolução CFO-196/2019):
- Nome e número do CRO do dentista visíveis (clínica: também o responsável técnico).
- Nada de preço, promoção, "avaliação gratuita", "o melhor" ou outro superlativo.
- Antes e depois só de casos do próprio dentista, com autorização do paciente.
- Depoimento sem identificar o paciente para autopromoção (usar só o primeiro nome). Não confirmei como o
  CRO-SP vê avaliação do Google dentro do site.

**Como foi a busca (odonto lote 1, 05/10/2026):** 350 buscas no Google Maps, só na Grande SP ("dentista em" e
"clínica odontológica em" por bairro e cidade; nas melhores regiões também "implante dentário", "lente de
contato dental" e "harmonização orofacial em"). Mesmos passos de `ferramentas/prospeccao/`, com os scripts
adaptados ao nicho na pasta da sessão (não versionados). Funil: 3.963 lugares → 1.559 no filtro → 833 sem
site ou com site fraco → 234 com Instagram ativo e 1.000+ → 22 escolhidas + 13 de reserva. Interior e
litoral não foram buscados. O que aprendi:
- "Sem site no Google" engana: das 50 conferidas a fundo, 16 tinham site fora do Google (agência, SEO,
  feito com IA). Sempre buscar na web e testar os domínios óbvios no DNS.
- @ achado pelo nome erra muito: 32 das 234 eram de outra cidade ou país, de rede ou de fora do nicho.
  Confirmar pela cidade nas legendas ou pelo CRO.
- O proxy daqui dá erro (405/502) em sites que estão no ar: conferir antes de chamar de quebrado.

**Odonto lote 1 (aprovado pelo Kaue em 08/10/2026):** 9 leads no painel, em **A trabalhar**, segmento
"Odontologia", próxima ação "Criar demo (odonto lote 1 · Nª)", com N igual ao número na lista de 05/10.
Todas têm demo, vídeo e flyer desde 09/10/2026 (abaixo). Dados, observações do Kaue e alertas ficam nas observações de cada lead.

| # | Clínica | Onde | Observação do Kaue |
|---|---|---|---|
| 2 | Clínica ACS Odonto Center (@dentista.adrianacsiqueira) | Cidade Mãe do Céu (Tatuapé), São Paulo | Muito vídeo: cuidado com capas de vídeo e com exemplos chocantes e feios. |
| 3 | Consultório Dra. Natiele Silva (@dra.natielesilva_) | Vila Matilde, São Paulo | Aprovada. |
| 6 | Odonto Mile (@odontomile) | Centro, Itapecerica da Serra | Descolada, jovial, fotos boas. |
| 7 | Dra. Karoline Stefani (@dra.karolstefani) | Vila Perus, São Paulo | Cuidado na escolha e na preparação das imagens. |
| 11 | Dra. Fernanda Ornelas (@dra.fernandaornelas) | Jabaquara, São Paulo | Aprovada. |
| 12 | Odontoelis (@odontoelisoficial) | Guaianases, São Paulo | Aprovada. |
| 13 | Dr. Ítalo Totti (@dr.italototti) | Socorro, Mogi das Cruzes | Tem potencial, mas muito vídeo: escolher bem as imagens. |
| 14 | Sauddá Odontologia (@sauddaodontologia) | Centro, Biritiba Mirim | Aprovada. |
| 16 | Clínica Dra. Michele Renteiro (@dra.michelerenteiro) | Centro, Franco da Rocha | Aprovada. |

Recusadas pelo Kaue: Dra. Thais Nogueira, Instituto Camila Ferreira, Lumidents, Lexus, AH Odontologia, Dra. Flora
França, Dra. Gabriela Guinger, Mantelato, Bellatrix, Clínica Coutinho, Roberto Pires, Clínica Passioli e Sanches.
As 13 da reserva não foram usadas.

**Demos de dentista (08/10/2026):** o Kaue pediu as 3 com mais potencial, inspiradas na da MS, com vídeo. Fotos do
Drive dele (pasta `1U2xEPcdRcmEzzDcjIIdnDu2FEzPQ5XVF`, uma subpasta por clínica aprovada, com a página do Instagram
salva; lista em `https://drive.google.com/embeddedfolderview?id=<id>`, download por
`drive.usercontent.google.com/download?id=<id>&export=download&confirm=t`). Olhando as 9 pastas, ficaram **Dra. Natiele
Silva** (`consultorio-dra-natiele-silva`), **Sauddá** (`saudda-odontologia`) e **Dr. Ítalo Totti** (`dr-italo-totti`);
a Odonto Mile ficou como 4ª (no Drive, as fotos são do endereço antigo). As outras têm quase só boca de perto, arte
pronta ou capa de vídeo.
- **Linha comum de dentista:** `ferramentas/demo/gerar-odonto.py demos/<pasta>/demo.json`, no desenho da MS (capa
  com o dentista em arco, faixa, "Quem cuida do seu sorriso" com CRO e tira de fotos, carrossel de atendimento,
  experiência, carrossel de sorrisos ou de crianças, tratamentos, a clínica, avaliações do Google e contato com
  mapa). Cores, fontes e seções vêm do `demo.json`; usa as funções do `gerar.py` (fotos, avaliações, horário).
  Validar com `ferramentas/demo/validar.mjs` (o script importa de `/home/user/renderiza`: em sessão com a pasta
  `Renderiza`, criar o atalho `ln -s /home/user/Renderiza /home/user/renderiza`).
- **Fotos de dentista:** pessoas sorrindo (dentista, equipe, pacientes) antes de tudo; sorriso de perto só os
  bonitos (sem afastador, sangue, broca nem procedimento); nada de quadro de vídeo com a pessoa falando; artes com
  texto só recortadas. Foto do Drive sem data: usar pelas pessoas, e o consultório só das fotos recentes.
- **Vídeo:** roteiro escrito à mão (`gravacoes/<id>.json`, seletores da linha de dentista: `.hero-media`,
  `.hero-proof`, `.doutor-foto`, `#atendimento-track`, `#sorrisos-track` ou `#pequenos-track`, `#tratamentos h2`,
  `.space-photos`, `#reviews-track`, `#contato .button-light`), versão show. Climas: Natiele leve, Sauddá grife,
  Dr. Ítalo sóbrio. Na montagem, só fotos do próprio dentista ou da clínica (o nome aparece por cima). O gravador
  precisa de `numpy` e `imageio-ffmpeg` (`pip install numpy imageio-ffmpeg`).
- **Pendências:** CRO do Dr. Ítalo não confirmado (a demo e o flyer não mostram); horário dele só de quarta; na
  Sauddá, confirmar a segunda-feira (o Google mostrou horário de feriado). Detalhes na ficha de cada demo.

**Demos de dentista, 2ª leva (09/10/2026):** o Kaue pediu as 6 que restavam em A trabalhar, no mesmo padrão, com
fotos do Drive (sem confundir as clínicas), avaliações excelentes e fotos bonitas, valorizando o jeito de cada um
"sem ser emocionado demais". Ficaram **ACS Odonto Center** (`clinica-acs-odonto-center`), **Odonto Mile**
(`odonto-mile`), **Dra. Karoline Stefani** (`dra-karoline-stefani`), **Dra. Fernanda Ornelas**
(`dra-fernanda-ornelas`), **Odontoelis** (`odontoelis`) e **Dra. Michele Renteiro** (`clinica-dra-michele-renteiro`),
todas com vídeo e flyer. Climas do vídeo: ACS sóbrio, Odonto Mile descolado, Fernanda grife, as outras leve.
- **Na linha de sempre** (`gerar-odonto.py`): a seção do dentista pode virar a da equipe (`"id": "equipe"`;
  Odonto Mile, sem dentista "cara da marca", cita a RT com o CRO); `box` recorta artes e prints; logo pode ser foto
  recortada. No `c` das fotos, `[0.5, 0.0]` guarda o topo (é quanto do excesso sai, não o centro). A capa sai com a
  classe `hero-photo`, que o `montar-site.mjs` usa para a foto da prévia do link (sem ela, ia a primeira foto da
  página: na Dra. Karoline, o logo). As 3 demos de 08/10 ficaram como estavam (já enviadas).
- **Fotos:** só da clínica certa e do endereço atual (Odonto Mile e Fernanda têm fotos de endereço antigo no Drive;
  o consultório delas veio do Google). Quando há outra dentista sem nome confirmado (Odontoelis) ou dúvida se é a
  mesma pessoa (ACS), a demo não usa a foto como a doutora.
- **Flyer de dentista:** uma foto só (a do dentista ou de paciente sorrindo), nome e CRO no alto; a nota só aparece
  quando é 5,0 (a Odontoelis, com 4,9, mostra só as estrelas).
- **Pendências:** ACS (conferir se é a Dra. Adriana nas fotos), Odonto Mile (RT mudou da Dra. Ketliny para a Dra.
  Myllena; unidade de Embu sem endereço), Michele (legendas antigas com outro endereço), crianças na Odonto Mile e na
  Odontoelis (autorização dos pais). Detalhes na ficha de cada demo.

**Dra. Milena Ferreira (09/10/2026):** pedido direto do Kaue, fora do lote. No painel (lead `dra-milena-ferreira`),
em Gravação realizada. Harmonização orofacial na Granja Viana (Cotia), clínica própria inaugurada em setembro de 2026.
Mesma linha de dentista, com carrossel de resultados de rosto (só o "depois", sem agulha, seringa, marca de produto
nem rosto pintado) no lugar dos sorrisos; vídeo "grife". Não estava no Google com o nome do Instagram: achei pela
marcação de local do post da inauguração ("Granja Viana") e a busca "Dra Milena Ferreira Granja Viana". A ID do
lugar para o link "avaliar" sai do fid (`ChIJ` + base64 de `0a 12 09 <fid1 LE> 11 <fid2 LE>`).

## Repositório e site

- **Oficial: `renderizaweb/renderiza`, branch `main`.** Site público, painel e demos no mesmo
  repositório e no mesmo site da Vercel, no domínio **`https://www.renderizaweb.com.br`** (o
  `renderizaweb.com.br` redireciona para o www; `renderiza-five.vercel.app` também abre; `renderiza.com`
  **não** é da Renderiza): `/` é o site público (`site/`, dados em `site/config.mjs`), `/painel` é o
  painel com login em `/login` (só o Kaue), `/demo/<ótica>` é a demo por link. As demos novas são feitas
  e enviadas aqui. A home **não** lista demos; um trabalho só aparece nela com `publicar: true` no
  `site/config.mjs`, e demo de ótica só com aprovação da ótica (fotos de clientes; em 30/09/2026 nenhuma aprovou, então
  nenhuma demo aparece).
  Depoimentos: `site/config.mjs` → `depoimentos`, só aparecem com texto e `publicar: true`. Regra: só
  palavras reais de quem falou (ajuste leve de pontuação, nunca texto inventado). Publicados: Raphael (Move),
  Davi (Ótica Blulens: autorizou site e depoimento em 01/10/2026; na home vai um parágrafo, íntegra no
  config), Milena (Compasso) e Luciene Eunice (Lú Elegante), sem citar parentesco (decisão do Kaue, 01/10/2026).
  Trabalhos na home, nesta ordem (09/10/2026): **Ótica Blulens** (oticablulens01.com.br; escreve-se
  "Blulens", sem "e") e **Lú Elegante** (luelegantemodas.com.br), os dois com `destaque: true` (aparecem no
  celular da abertura); depois **Move** (movexfit.com.br, app do cliente Rafael, com os recursos
  feitos pela Renderiza; cada recurso tem "Ver tela" com print real do app, gerado com dados de
  exemplo por `ferramentas/prints-move/`) e **Compasso** (finanças da família, ideia da Milena; prints com família
  fictícia por `ferramentas/prints-compasso/`). Texto do "Quem faz":
  5 anos de desenvolvimento com foco em produto; Warren citada numa frase (tempo integral) e a
  Renderiza como projeto paralelo e independente. Sem data de início nem detalhes do trabalho na Warren.
- **Home na ordem do SPIN (09/10/2026):** abertura "O site do seu negócio, pronto antes de você pedir." →
  situação (o caminho do cliente novo) → teste de 5 itens com o que cada falta custa (problema e implicação;
  funciona sem JavaScript e leva o placar ao WhatsApp) → "O cliente novo encontra tudo sem precisar perguntar."
  (necessidade; até 10/10/2026 era a pergunta "E se o cliente já chegasse sabendo de tudo?" com uma coluna "hoje",
  que o Kaue achou confusa de primeira) → como funciona, trabalhos, depoimentos, serviços e quem somos → perguntas e
  convite. Preço fica fora do site; texto em "a gente". Mapa das seções em `site/README.md`. Nome e rosto dos
  fundadores **não** vão na abertura nem na imagem de compartilhamento (já tinham sido tirados antes; pedido de novo
  em 09/10/2026): ficam em "Quem está por trás".
- **Identidade visual (02/10/2026):** logo real em `site/marca/logo-original.webp`, vetorizado em
  `site/estatico/simbolo.svg` (usado no topo, rodapé, favicon, ícone do iPhone e imagem de compartilhamento).
  Paleta do logo: grafite `#1e2528`, branco e o branco quente do símbolo `#f1eee9`. Sem verde,
  sem brilhos nem sombras decorativas. **Desde 09/10/2026 (pedido no projeto), terracota como cor de destaque**
  (`--terracota` `#b25134`; `--terracota-clara` `#e8855e` sobre o grafite), o oposto do tom frio do grafite:
  nos botões principais (pedido de mais contraste no mesmo dia) e em detalhes (sobretítulos, aspas, o teste
  marcado, os ✓ do site e o aviso da abertura). Títulos continuam grafite e cinza; não espalhar a cor. Tokens em `site/estilo.css` (`:root`). O painel ainda usa o visual antigo.
  Fonte: **Geist** (OFL, auto-hospedada em `site/estatico/fontes/`), no lugar da Inter + Instrument Serif;
  títulos em duas cores (grafite + cinza) no lugar do itálico. Portfólio em cartões com print em alta
  (2x) que abrem o pop-up do projeto (02/10/2026).
- **Quem está por trás (02/10/2026):** Kaue e Milena como cofundadores, com o mesmo destaque
  (`fundadores` em `site/config.mjs`). Kaue: tecnologia e desenvolvimento. Milena: relacionamento e operações
  (carreira em RH, sem citar empregador, cargo ou resultados). Em aberto: tirar o depoimento da Milena, o
  Compasso como projeto dos fundadores e sobrenome/LinkedIn dela (o site passou para "a gente" em 09/10/2026).
- **Painel** (`painel/`, detalhes em `painel/README.md`): Pipeline, Tarefas, Clientes, Ritmo e Conteúdo,
  com Supabase. Abre no Pipeline (pedido do Kaue em 08/10/2026: é a casa do painel). Tarefa tem dia, hora, cliente e responsável (Kaue ou Milena), todos
  opcionais menos o texto. Cliente pode ficar fora do funil (só relacionamento).
  **Funil (09/10/2026):** Leads a trabalhar (`a_trabalhar`) → Prontas para trabalhar (`demo_pronta`: demo,
  vídeo e flyer prontos) → **Em andamento**, com três etapas: Em conversa (`primeiro_contato`; até 09/10 se
  chamava Primeiro contato), Em negociação (`em_negociacao`) e Sem resposta (`sem_resposta`) → Finalizado com
  Ganho, Perda ou **Encerrado** (não respondeu: nem ganho, nem perda). No kanban, as seis colunas ficam na
  mesma linha e no mesmo verde, com "Em andamento" escrito acima das três dele.
  Nomes antigos que aparecem neste arquivo: Demo criada e Gravação realizada = Prontas para trabalhar;
  Contato iniciado = Em conversa (`primeiro_contato`); o Em conversa de antes de 09/10/2026 (`follow_up`) =
  Em negociação (com interesse) ou Sem resposta.
  Situação em 29/09/2026:
  - Supabase ligado: projeto `gxdwluswpczlfgvzxqvg` (`https://gxdwluswpczlfgvzxqvg.supabase.co`),
    `schema.sql` rodado, usuário do Kaue criado, novos cadastros desligados.
  - Vercel com `SUPABASE_URL` e `SUPABASE_ANON_KEY` (chave pública `sb_publishable_…`): o login
    funciona em `/login` (até 30/09/2026 ficava no endereço principal).
  - Ambiente do Claude com `SUPABASE_URL`, `SUPABASE_ANON_KEY`, `RENDERIZA_EMAIL` e
    `RENDERIZA_SENHA`, para o Claude gravar pelo `scripts/relato.mjs` (fluxo em
    `docs/atualizacao-por-ia.md`). Nunca pedir senha ou chave pelo chat; nunca usar a chave secreta.
  - Dados do painel antigo **importados em 29/09/2026** (3 leads, 4 conteúdos, portfólio e guia no
    `arquivo_legado`). A partir daí o painel oficial é o da Vercel; o artifact do Claude ficou só como
    histórico.
  - O Kaue conectou o **conector do Supabase** (MCP) ao Claude: ele entra como administrador e pula o
    RLS. Para gravar dados, usar a função `renderiza_aplicar_relato` com a identidade do Kaue
    (`set_config('request.jwt.claims', …)`, ver `docs/atualizacao-por-ia.md`), simulando antes de
    aplicar. Nunca mudar a estrutura do banco sem pedir.
- Painel antigo (artifact do Claude, só histórico): https://claude.ai/artifact/6zFaGzyeMNADQMBVhpKu5b.
  Prévia com dados fictícios: https://claude.ai/artifact/AMkVgpUfmFf1LkCEN7KunK.
- **`kaue7almeida/garimpo-brasuca` é outro projeto, sem relação com a Renderiza: não trabalhar nele.**
  Só por histórico: as pastas `renderiza-demos/` e `painel-renderiza/` de lá foram cópias provisórias e
  pararam de ser atualizadas.
- Os zips de referência (fotos brutas) continuam em `referencias-demos/` do garimpo-brasuca, branch
  `claude/optica-demo-personalizada-ssalu4`: material bruto não entra neste repositório.
