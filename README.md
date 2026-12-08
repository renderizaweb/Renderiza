# Renderiza

> Sessão nova do Claude: leia primeiro o [`CONTEXTO.md`](CONTEXTO.md).
>
> Leads pesquisados por ramo (automotivo, políticos), com o método e o histórico: [`prospeccao/`](prospeccao/README.md).

Um site só, publicado na Vercel:

| Endereço | O que abre | Quem vê |
|---|---|---|
| `/` | Site público da Renderiza, na ordem de uma venda consultiva (SPIN): o teste de 5 itens, o que o site resolve, como funciona, trabalhos, serviços, quem somos e contato | todo mundo (é o único endereço que o Google pode indexar) |
| `/login` | Login do painel | só você |
| `/painel` | Painel da Renderiza (Ritmo, Pipeline, Conteúdo). Sem sessão, manda para `/login` | só você |
| `/demo/<ótica>` | Demo do site da ótica (ex.: `/demo/otica-catglass`), no ar por 7 dias | quem tiver o link, no prazo |
| `/demo/<ótica>/artes-instagram` | Kit de artes, quando o entregável é esse | quem tiver o link |
| `/flyer/<lead>.png` | Flyer de Stories (1080 × 1920) que vai de cortesia para a ótica; o painel baixa | quem tiver o link |
| `/gravacao/<lead>.mp4` | Vídeo de apresentação da demo (MP4 vertical, ~30 s) para mandar no WhatsApp; o painel baixa | quem tiver o link |
| `/exemplos` | Exemplos de sistema para mandar ao cliente (dados fictícios): painel de gestão e agenda online de um espaço de eventos, com vídeo | quem tiver o link |

- `site/`: o site público. Contatos, foto e trabalhos ficam em [`site/config.mjs`](site/config.mjs);
  como editar: [`site/README.md`](site/README.md).
- `painel/`: o painel. Como funciona e como ligar o Supabase e a Vercel: [`painel/README.md`](painel/README.md).
- `demos/`: uma pasta por ótica (regras abaixo).
- `prospeccao/`: os leads pesquisados por ramo, com a prova, o método e o histórico (não é publicado); os scripts
  da pesquisa ficam em `ferramentas/prospeccao/`.
- Só vai para o ar o que `scripts/montar-site.mjs` põe em `publico/`: a home (montada a partir de
  `site/`), os arquivos de `site/estatico/`, o painel e os `.html` das demos. Fichas, contexto,
  ferramentas, banco e scripts nunca são publicados.
- Painel, login, demos e `/api` pedem ao Google para não indexar (`vercel.json`). A home não lista as demos.
- `middleware.js` roda na Vercel antes de cada `/demo/...`: demo vencida ou desligada no painel mostra
  "Esta demonstração saiu do ar" (ver "Prazo da demo" abaixo).
- Endereço antigo do painel com aba (`/#pipeline`) leva sozinho para `/painel#pipeline`.
- Rodar no computador: `npm run dev` (site em `http://localhost:5173`, painel em `/painel`, demos em `/demo/<ótica>`).

# Demos

Uma pasta por ótica em `demos/`. Cada pasta é independente: criar ou mexer em uma não afeta as outras.

## Regras

1. **Nome da pasta = código da demo.** É o nome da ótica, em minúsculas e com hífen: `demos/franco-oticas`.
2. **Dentro da pasta, só o que está pronto para mostrar:**
   - `index.html`: a demo do site. Arquivo único, com as fotos dentro, que abre direto no navegador.
   - `artes-instagram.html`: quando o entregável é um kit de artes.
   - `ficha.md`: onde fica, links, situação e o que conferir antes de mandar.
3. **Rascunho não entra.** Pesquisa, fotos brutas e versões intermediárias ficam em `rascunhos/`, que o
   git ignora, ou fora do repositório.
4. **Situação da demo** (na ficha): `na fila`, `em produção` ou `pronta`. O andamento comercial (enviada,
   respondeu, fechou) fica no painel da Renderiza, não aqui.
5. **Demo nova:** crie a pasta e copie `modelo/ficha.md` para ela.

## Como é uma demo de site

- **Carrossel com muitas imagens reais**: donos, equipe, clientes, crianças, produto e fachada. Arte pronta e
  imagem de IA só em último caso.
- **Rostos**: escolher as fotos em que cada pessoa aparece melhor. É o que agrada o dono.
- **Vídeo vira foto**: usar a capa ou um quadro nítido e bem enquadrado. Vídeo no site só se for leve.
- **Site leve**: nada de efeito demais.
- **História**: contar quando a ótica tem uma. Quando não tem, não inventar enchimento.
- **Avaliações do Google sempre**, com depoimentos reais. A nota aparece só se for 4,8 ou mais; abaixo
  disso, só os depoimentos.

## Link da demo

A pasta vira o link: `demos/otica-sales/index.html` fica em `https://<site>/demo/otica-sales`. Toda vez
que uma demo chega na `main`, a Vercel publica sozinha. No painel, o campo **Link da demo** do lead
recebe só o caminho (`/demo/otica-sales`): aparece a etiqueta "demo ↗" na tabela e no kanban, e o
botão "Copiar link da demo para enviar" monta o link completo para mandar à ótica. Sem internet, dá para baixar o `.html` e abrir
direto no navegador.

## Prazo da demo

Toda demo fica no ar por **7 dias** e sai sozinha depois. Quem abrir o link fora do prazo vê o aviso
"Esta demonstração saiu do ar", com um botão para pedir de novo pelo WhatsApp da Renderiza. O prazo fica
na tabela `demos` do Supabase (uma linha por pasta, criada sozinha quando o lead recebe o link da demo) e
se muda no painel, na seção **Demo** do lead: ligar e desligar, escolher o último dia, reabilitar por mais
7 dias ou deixar sem prazo. Se o banco não responder, a demo abre (nunca cai por erro). Regras:
[`CONTEXTO.md`](CONTEXTO.md).

## Vídeo de apresentação

Um MP4 vertical (720 × 1280, ~30 s, ~4 MB) da demo rodando no celular: abertura com a marca da ótica, o site
rolando com legendas e toques (carrossel, botões) e fechamento ("Gostou? É só responder esta mensagem").
Roteiro automático a partir da demo (`node ferramentas/video/roteiro.mjs <pasta>`), ensaio em segundos
(`gravar.mjs … --ensaio`) e gravação em ~3 min (`node ferramentas/video/gravar.mjs gravacoes/<id>.json`).
Fica em `gravacoes/<id-do-lead>.mp4`; vai ao ar em `/gravacao/<id>.mp4` e o lead recebe
`link_gravacao = '/gravacao/<id>.mp4'`. Versão caprichada com `--show`, e o jeito com `--clima=sobrio`,
`descolado` ou `grife` (montagem, rolagem e trilha). Padrão, regras e música: [`CONTEXTO.md`](CONTEXTO.md).
No painel, a seção **Demo** mostra **Assistir** e **Baixar MP4**, e o cabeçalho ganha **Baixar vídeo**.

## Exemplos de sistema (`/exemplos`)

Para quando o cliente pergunta "o que mais vocês fazem?": o **Painel Renderiza**, o sistema da Renderiza para
espaços de eventos (o site é o que o cliente do espaço vê; o painel é o que a equipe usa), com exemplos de dados
fictícios que não saem do ar. Ficam em `exemplos/` (cada arquivo vai ao ar do jeito que está) e são de um espaço de eventos
inventado, a **Villa Alecrim**:

| Endereço | O que é |
|---|---|
| `/exemplos` | A página que se vende sozinha: o vídeo e o preço logo no topo, o que é o painel (e a diferença para o site), os módulos, quanto custa (com a conta que manda o plano para o WhatsApp) e as perguntas |
| `/exemplos/painel-eventos` | O painel do espaço: visão geral, agenda da equipe, clientes, contratos, financeiro, atendimento e equipe com acessos (`#agenda`, `#financeiro`… abrem direto na parte) |
| `/exemplos/agenda-online` | O que o cliente do espaço usa: escolhe a festa, a data livre, convidados e pacote, e pede a pré-reserva |
| `/gravacao/exemplo-sistema-eventos.mp4` | O vídeo no formato Reels (`gravacoes/exemplo-sistema-eventos.json`, abertura `"estilo": "sistema"`) |

- Os dados ficam em `exemplos/dados-villa-alecrim.js` e saem da data de hoje: a agenda e o financeiro estão
  sempre no mês atual. O painel e a agenda online leem do mesmo arquivo, então as datas livres batem.
- O pedido feito na agenda online fica no navegador de quem testou e aparece no painel (Atendimento e Agenda).
- Preço do Painel Renderiza (Kaue, 21/10/2026): R$ 49 por mês com 2 módulos à escolha e até 5 acessos; cada módulo a
  mais R$ 14,99 por mês; sem fidelidade; montagem grátis para quem fecha o site. Propostos e ainda por confirmar:
  +5 acessos por R$ 9,90/mês e cada espaço a mais por R$ 29/mês. O valor fica em `PRECO` no script de
  `exemplos/index.html` e nos textos da mesma página (o teste confere que batem).
- **Fotografia (28/10/2026):** a mesma ideia para fotógrafas, com um estúdio inventado, o **Estúdio Ciranda**
  (`exemplos/dados-estudio-ciranda.js`): `/exemplos/fotografia` (a página, com o mesmo `PRECO`),
  `/exemplos/painel-fotografia` (agenda por horário, **campanha de Natal** com vagas, lista de espera e texto do
  Stories, clientes e entregas, contratos, financeiro com sinal pelo Pix, atendimento) e `/exemplos/agenda-fotografia`
  (a cliente escolhe o ensaio, o dia e o horário; o horário fica separado até o sinal; `#natal` abre direto na
  campanha). No banco, contam como as páginas de eventos (`exemplos`, `painel-eventos`, `agenda-online`), porque a
  tabela `visitas` só aceita essas. Nos leads com segmento Fotografia, o link do card é
  `renderizaweb.com.br/exemplos/fotografia?c=<código>`. As imagens `exemplos/img/f-*.jpg` são capturas das páginas.
- **Meu site de exemplo (18/11/2026):** `/exemplos/meu-site-fotografia` é o **Meu site de verdade** (a casca e o módulo do
  Painel Renderiza, cópia de `painel-clientes/src` em `exemplos/painel/src`, conferida por teste) sobre um banco de mentira
  no navegador (`exemplos/painel/banco-de-exemplo.js`, dados em `exemplos/painel/dados-ciranda.js`), editando o **site de
  exemplo do Estúdio Ciranda** (`/exemplos/site-fotografia`, feito pelo `gerar-fotografia.py` com as marcações do Meu site,
  fotos livres do Unsplash, selo de exemplo). Mudar, publicar e trocar foto funcionam e ficam só no navegador de quem
  testa (a foto, pelo `exemplos/sw-meu-site.js`). Em `/exemplos/fotografia`: o card "Meu site" (vem em todo plano), a
  linha no plano, os Detalhes e a pergunta "como eu atualizo?". Refazer: `node ferramentas/exemplos/site-fotografia.mjs`
  (o site), `node ferramentas/exemplos/painel-de-verdade.mjs` (a cópia do painel, sempre que ele mudar) e
  `node ferramentas/exemplos/capturas-meu-site.mjs` (as imagens). Teste: `test/meu-site-exemplo.test.mjs`.
- **Link por lead e quem abriu (22/10/2026):** cada lead tem um código curto (`leads.codigo`, 4 letras, nasce
  sozinho). Nos leads de eventos, o painel mostra o link `renderizaweb.com.br/exemplos?c=<código>` (botão
  **Copiar link do painel** no topo do lead e a seção **Painel Renderiza**). Quem abre esse link é contado:
  `exemplos/visitas.js` manda cada passo para `api/visita.js` (que junta IP, cidade e aparelho e chama a função
  `registrar_visita` com a chave pública), e tudo fica na tabela `visitas`. Passos: abriu, chegou nos preços,
  viu os detalhes de um módulo, foi ver o exemplo, mudou de tela no exemplo, clicou no WhatsApp (com o plano),
  testou a agenda online, rolou até o fim e o tempo na página. No lead aparece cada visita com quem foi:
  **Vocês** (navegador que já abriu o painel da Renderiza), **Provavelmente vocês** (mesmo IP de uma visita de
  vocês) ou **Cliente**; no cartão, o selo "abriu" quando o cliente abriu. Sem o código no link, nada é contado.
- **Demos e tela Atividade (22/10/2026):** o build (`scripts/montar-site.mjs`, `comContador`) põe o mesmo contador
  em cada demo (`/demo/<pasta>`, `data-pagina="demo"`): conta abriu, rolou até o fim, os cliques (WhatsApp da
  loja, Instagram, rota, mapa, avaliações, telefone, menu e botões; evento `clicou`), o tempo em cada parte da página
  (`detalhe.secoes` do `tempo`, mandado a cada 30 s e ao sair) e o banco acha o lead pelo `link_demo` (coluna
  `visitas.demo`). O link da demo não muda nem ganha parâmetro: os já enviados contam. Aberta do disco ou com
  `?video=1`, não conta. No painel, a tela **Atividade** (`/painel#atividade`) junta tudo numa linha do tempo ao vivo, com período,
  busca e o botão Filtrar (o que fez, em que clicou, parte que viu, tempo, quem, onde, aparelho, nicho e etapa) e os
  indicadores do que está filtrado (`painel/README.md`).
  **Outras páginas da demo** (ex.: `natal.html` das fotógrafas, `artes-instagram.html`) também contam, para o mesmo
  lead, com o nome da página no `abriu` (`detalhe.sub`). Os botões da **oferta da Renderiza** na demo (Garantir o meu /
  Negociar, `data-rz-garantir`/`data-rz-negociar`) são um clique à parte (`alvo: "oferta"`), separado do WhatsApp do site.
  A pílula e o "Ver a condição" das demos de fotógrafa (`.rz-pilula`, `.rz-abrir`) vão como `alvo: "valor"`, e um
  WhatsApp para o número da Renderiza vai com `para: "renderiza"`.
  **Aviso da Renderiza** (demos de fotógrafa com `renderiza.aviso` no `demo.json`, a partir do lote 3): um recado curto
  (modal) que abre uma vez por visita, e no máximo uma vez a cada 24 h no aparelho, depois de 40 s com a página na frente
  e 25% dela rolada (ou ao chegar no fim, com 20 s). Diz até quando a demo fica no ar, o valor (pagamento único, sem
  mensalidade, promoção de uma semana) e os opcionais (agenda online e painel, com o link do painel de exemplo do lead).
  Vai para o banco como `clicou` com `alvo: "aviso"`: `acao: "viu"` (`gatilho`, `s` na página, `rolagem` %) e
  `acao: "fechou"` (`como`: continuar, x, fora, esc, whatsapp ou saiu; `s` aberto), sem mudar a tabela. O link do painel
  vai como `alvo: "aviso_painel"` e o WhatsApp do aviso como `para: "renderiza"`, `parte: "Aviso"`. No painel: o passo
  na linha do tempo, "viu o aviso" na frase e no cartão, o filtro "Viu o aviso da Renderiza" e, nos números da
  Atividade, quantos leads viram e quanto tempo ficou aberto (mediana). `?aviso=1` no link abre na hora (teste).
  **Desligado em 06/11/2026:** nas primeiras visitas do lote 3, quem viu o aviso saiu da página logo depois (as demos sem
  ele seguravam 1 a 3 min). Nenhuma demo usa hoje; o código e as métricas ficam, para um formato que não cubra a página.
- **Valor dentro da demo (28/10/2026):** as demos da lista de `site/ofertas.mjs` (as 16 de eventos até 31/10) saem
  do build com uma faixa no topo e um card de valor no fim do conteúdo (`site/oferta-na-demo.mjs`, `comOferta`),
  com as cores da própria demo e os dias que faltam; depois do prazo, os dois somem sozinhos. O contador vê o card
  na tela (`viu_precos`) e o toque na faixa (`clicou`, alvo `faixa`).
- **Demo leve (28/10/2026):** na publicação, as fotos saem de dentro do HTML da demo e viram arquivos em
  `/demo/<pasta>/f/<hash>.<ext>` com os mesmos bytes (`scripts/fotos-da-demo.mjs`; ícones com menos de 4 KB ficam
  dentro). A página cai de 1,5–4 MB para uns 70 KB e as fotos com `loading="lazy"` só baixam perto da tela. O arquivo
  da demo não muda (vídeo, capturas e flyer seguem iguais). A trava (`middleware.js`) não consulta o banco para foto,
  e as fotos têm cache longo (`vercel.json`).
- **Demo vencida (28/10/2026):** a página de fora do ar (`middleware.js`) tem o contador (`data-fora`) e, na demo
  vencida que nunca foi reaberta, o botão "Reabrir por 1 hora, grátis" (`api/reabrir-demo.js` → `reabrir_demo`).
- Cada módulo tem **Detalhes** (o "i" na conta e o botão nos cartões): o que faz e o "bom saber", com o que não
  está incluso. Os textos ficam em `MODULOS`, no script de `exemplos/index.html`; o teste confere os avisos.
- Sem preço na agenda online (como nas demos); no painel, os valores são do espaço fictício.
- `painel-eventos.html?video=1` põe todas as partes uma embaixo da outra, para o gravador rolar.
- Imagens dos cartões e da prévia do link: `node ferramentas/exemplos/capturas.mjs` (depois de mudar os exemplos
  ou regravar o vídeo).
- **O Painel Renderiza de verdade (28/10/2026):** o produto com login para os clientes (Supabase e Vercel, módulos,
  agenda online ligada ao site e o módulo Meu site) está planejado em [`docs/painel-clientes/`](docs/painel-clientes/README.md):
  o trilho com as paradas, onde o projeto está e as perguntas em aberto. Os exemplos acima são a especificação das telas.

## Flyer de Stories

Toda demo ganha um flyer de Stories: a cortesia que retoma o contato depois do vácuo. Fica em
`flyers/<id-do-lead>.png` (feito pelo `ferramentas/flyer/gerar.mjs` a partir do `flyers/<id>.json`), vai ao
ar em `/flyer/<id>.png` e o lead recebe `link_flyer = '/flyer/<id>.png'`. No painel, a seção **Flyer para
Stories** do lead mostra a prévia e baixa o PNG. Regras e passo a passo: [`CONTEXTO.md`](CONTEXTO.md).

## Lista

| Ótica | Onde | Entregável | Situação |
|---|---|---|---|
| [Ótica Sales](demos/otica-sales) | São Caetano do Sul | site | pronta · 29/09/2026 |
| [Ótica D&R](demos/otica-der) | São Bernardo do Campo | site | pronta · 29/09/2026 (fotos de 2018) |
| [Óticas Laodiceia](demos/oticas-laodiceia) | Diadema | site | pronta · 29/09/2026 |
| [Amitié Centro Óptico](demos/amitie-centro-optico) | Mogi das Cruzes | site | pronta · 29/09/2026 |
| [Ateliê Óptico Jabaquara](demos/atelie-optico-jabaquara) | Praça da Árvore, São Paulo | site | pronta · 29/09/2026 |
| [Ótica Líder](demos/otica-lider-guarulhos) | Guarulhos | site | pronta · 29/09/2026 |
| [Mogi Ótica](demos/mogi-otica) | Mogi das Cruzes | site | pronta · 29/09/2026 |
| [Ótica Interativa](demos/otica-interativa) | Vila Maria, São Paulo | site | pronta · 29/09/2026 |
| [Lú Elegante (moda e beleza, fora das óticas)](demos/lu-elegante-modas) | Vila São Pedro, São Bernardo do Campo | site | pronta · 01/10/2026 |
| [Clínica MS Odontologia (fora das óticas)](demos/ms-odontologia) | São Carlos, Itapevi | site | pronta · 01/10/2026 (versão 2, fotos novas) |
| [Vereador Mateuzinho Silva (fora das óticas)](demos/vereador-mateuzinho-silva) | Itapevi | site de mandato com "Pedido do bairro" | pronta · 10/11/2026 (versão 1) |
| [Ótica Nina](demos/otica-nina) | Vila Nova Mazzei, São Paulo | site | versão final · 15/10/2026 (fotos ampliadas, vídeo Reels) · 1ª versão 02/10/2026 (lote 2 · 1ª) |
| [Ótica Boutique dos Óculos](demos/boutique-dos-oculos) | Aclimação, São Paulo | site | pronta · 02/10/2026 (lote 2 · 2ª) |
| [Ótica Haramaki](demos/otica-haramaki) | Vila Perus, São Paulo | site | pronta · 02/10/2026 (lote 2 · 3ª) |
| [Nova Ótica Bonsucesso](demos/nova-otica-bonsucesso) | Cidade Nova Bonsucesso, Guarulhos | site | pronta · 02/10/2026 (lote 2 · 4ª) |
| [Ótica Vitória Mairiporã](demos/otica-vitoria-mairipora) | Centro, Mairiporã | site | pronta · 02/10/2026 (lote 2 · 5ª) |
| [Ótica Martinez Ramos](demos/otica-martinez-ramos) | Planalto Paulista, São Paulo | site | pronta · 02/10/2026 (lote 2 · 6ª) |
| [Ótica Wagner](demos/otica-wagner) | Centro, Poá | site | pronta · 02/10/2026 (lote 2 · 7ª) |
| [Ótica e Relojoaria Dutra](demos/otica-dutra) | Cidade Dutra, São Paulo | site | parada · lote 2 · 8ª (o Instagram do lote é de outra Dutra, em Manaus; a loja real só tem 1 foto no Google) |
| [Ótica Ítalo Setti](demos/otica-italo-setti) | Baeta Neves, São Bernardo do Campo | site | pronta · 02/10/2026 (lote 2 · 9ª) |
| [Cupecê Óticas](demos/cupece-oticas) | Jardim Prudência, São Paulo | site | pronta · 02/10/2026 (lote 2 · 10ª) |
| [Ótica Perfil](demos/otica-perfil) | Tingidor, Embu das Artes | site | pronta · 02/10/2026 (lote 2 · 11ª) |
| [Ótica Pocopetz](demos/otica-pocopetz) | Centro, Mairiporã | site | pronta · 02/10/2026 (lote 2 · 12ª) |
| [Óticas RVN](demos/oticas-rvn) | Perus, São Paulo | site | pronta · 03/10/2026 (lote 2 · 13ª) |
| [Ótica Studio7](demos/otica-studio7) | Centro, Mauá | site | pronta · 03/10/2026 (lote 2 · 14ª) |
| [Lez Ótica](demos/lez-otica) | Jardim Albertina, Guarulhos | site | pronta · 03/10/2026 (lote 2 · 15ª) |
| [Ótica Machado](demos/otica-machado) | Jardim Satélite, São José dos Campos | site | pronta · 05/10/2026 (lote 3 · 1ª) |
| [Óptica Cris Masson](demos/optica-cris-masson) | Centro, Ribeirão Preto | site | pronta · 06/10/2026 (lote 3 · 2ª) |
| [Óptica Universe](demos/optica-universe) | Sítio Pinheirinho, São Paulo | site | pronta · 06/10/2026 (lote 3 · 3ª) |
| [Ótica Flash](demos/otica-flash) | Centro, Nova Iguaçu (RJ) | site | pronta · 06/10/2026 (lote 3 · 4ª) |
| [Ótica Ranulpho](demos/otica-ranulpho) | Campo Grande, Rio de Janeiro | site | pronta · 06/10/2026 (lote 3 · 5ª) |
| [Ótica Six](demos/otica-six) | Centro, Peruíbe | site | pronta · 06/10/2026 (lote 3 · 6ª) |
| [Ótica Plus Optical](demos/otica-plus-optical) | Higienópolis, São Paulo | site | pronta · 06/10/2026 (lote 3 · 7ª) |
| [Ótica Niterói Prime](demos/otica-niteroi-prime) | Icaraí, Niterói (RJ) | site | pronta · 06/10/2026 (lote 3 · 8ª) |
| [Freitas Ótica](demos/freitas-otica) | Méier, Rio de Janeiro | site | pronta · 06/10/2026 (lote 3 · 9ª) |
| [Ótica Personnalité](demos/otica-personnalite) | Jardim Aeroporto, Bauru | site | pronta · 06/10/2026 (lote 3 · 10ª) |
| [Ótica Ponto Xys](demos/otica-ponto-xys) | Centro, Peruíbe | site | pronta · 06/10/2026 (lote 3 · extra, escolhida pelo Kaue) |
| [Consultório Dra. Natiele Silva (dentista)](demos/consultorio-dra-natiele-silva) | Vila Matilde, São Paulo | site | pronta · 08/10/2026 (odonto lote 1 · 3ª) |
| [Sauddá Odontologia (dentista)](demos/saudda-odontologia) | Centro, Biritiba Mirim | site | pronta · 08/10/2026 (odonto lote 1 · 14ª) |
| [Dr. Ítalo Totti · Totti Odontologia (dentista)](demos/dr-italo-totti) | Socorro, Mogi das Cruzes | site | pronta · 08/10/2026 (odonto lote 1 · 13ª) |
| [Clínica ACS Odonto Center (dentista)](demos/clinica-acs-odonto-center) | Cidade Mãe do Céu (Tatuapé), São Paulo | site | pronta · 09/10/2026 (odonto lote 1 · 2ª) |
| [Odonto Mile (dentista)](demos/odonto-mile) | Centro, Itapecerica da Serra | site | pronta · 09/10/2026 (odonto lote 1 · 6ª) |
| [Dra. Karoline Stefani (dentista)](demos/dra-karoline-stefani) | Vila Perus, São Paulo | site | pronta · 09/10/2026 (odonto lote 1 · 7ª) |
| [Dra. Fernanda Ornelas (dentista)](demos/dra-fernanda-ornelas) | Jabaquara, São Paulo | site | pronta · 09/10/2026 (odonto lote 1 · 11ª) |
| [Odontoelis (dentista)](demos/odontoelis) | Guaianases, São Paulo | site | pronta · 09/10/2026 (odonto lote 1 · 12ª) |
| [Clínica Dra. Michele Renteiro (dentista)](demos/clinica-dra-michele-renteiro) | Centro, Franco da Rocha | site | pronta · 09/10/2026 (odonto lote 1 · 16ª) |
| [Dra. Milena Ferreira (dentista, harmonização)](demos/dra-milena-ferreira) | Granja Viana, Cotia | site | pronta · 09/10/2026 (pedido do Kaue, fora do lote) |
| [Clínica Macena Odontologia (dentista)](demos/macena-odontologia) | Vila Romanópolis, Ferraz de Vasconcelos | site | pronta · 14/10/2026 (pedido do Kaue, fora do lote) |
| [Ótica L'oren](demos/otica-loren) | Jardim São Paulo, São Paulo | site | pronta · 13/10/2026 (lote 6 · 1ª, vídeo no formato do Reels) |
| [Óticas Manuella](demos/oticas-manuella) | Parque São Domingos, São Paulo | site | pronta · 13/10/2026 (lote 6 · 2ª, vídeo no formato do Reels) |
| [Ótica Dom Outlet](demos/otica-dom-outlet) | Matriz, Mauá | site | pronta · 13/10/2026 (lote 6 · 3ª, vídeo no formato do Reels) |
| [Ótica Miríades](demos/otica-miriades) | Lavras, Guarulhos | site | pronta · 13/10/2026 (lote 6 · 4ª, vídeo no formato do Reels) |
| [Óticas Gaffa](demos/oticas-gaffa) | Bangú, Santo André | site | pronta · 13/10/2026 (lote 6 · 5ª, vídeo no formato do Reels) |
| [Óticas Inovisão Lapa](demos/oticas-inovisao-lapa) | Lapa, São Paulo | site | pronta · 13/10/2026 (lote 6 · 6ª, vídeo no formato do Reels) |
| [Ótica Latinos](demos/optica-latinos) | Jardim Santa Teresinha, São Paulo | site | pronta · 13/10/2026 (lote 6 · 7ª, vídeo no formato do Reels) |
| [Óticas Lumiare](demos/oticas-lumiare) | Matriz, Mauá | site | pronta · 13/10/2026 (lote 6 · 8ª, vídeo no formato do Reels) |
| [Ótica Indira](demos/otica-indira) | Jardim Popular, São Paulo | site | pronta · 13/10/2026 (lote 6 · 9ª, vídeo no formato do Reels) |
| [Ótica Beauty Eyes](demos/otica-beauty-eyes) | Santa Paula, São Caetano do Sul | site | pronta · 13/10/2026 (lote 6 · 10ª, vídeo no formato do Reels) |
| [Óticas Atlanta](demos/oticas-atlanta) | Vila Valparaíso, Santo André | site | pronta · 13/10/2026 (lote 6 · 11ª, vídeo no formato do Reels) |
| [Óticas Bunny](demos/oticas-bunny) | Centro Empresarial (Jardim São Luís), São Paulo | site | pronta · 13/10/2026 (lote 6 · 12ª, vídeo no formato do Reels) |
| [Óticas Gaiotto](demos/oticas-gaiotto) | Jardim Munhoz Júnior, Osasco | site | pronta · 13/10/2026 (lote 6 · 13ª, vídeo no formato do Reels) |
| [Ótica CatGlass](demos/otica-catglass) | Taboão da Serra | site | pronta · 24/09/2026 |
| [Óticas Perez](demos/oticas-perez) | Mauá | site | pronta · 24/09/2026 |
| [Franco Óticas](demos/franco-oticas) | Franco da Rocha | site | pronta · 24/09/2026 |
| [Ótica Smart](demos/otica-smart) | Pompéia, São Paulo | site | pronta · 24/07/2026 |
| [Ótica Vip Lapa](demos/otica-vip-lapa) | Lapa, São Paulo | site | pronta · 24/07/2026 |
| [Óticas F. Dias](demos/oticas-f-dias) | Ferrazópolis, São Bernardo do Campo | artes para Instagram | pronta · 06/08/2026 |
| [Óticas Supreme](demos/oticas-supreme) | Capão Redondo, São Paulo | artes para Instagram | pronta · 06/08/2026 |
| [Espaço Valladares (eventos)](demos/espaco-valladares) | Freguesia do Ó, São Paulo | site | pronta · 14/10/2026 (eventos lote 1, vídeo no formato do Reels) |
| [Casa Rabello (eventos)](demos/casa-rabello) | Jardim Novo Carrão, São Paulo | site | pronta · 14/10/2026 (eventos lote 1, vídeo no formato do Reels) |
| [Chácara BM (eventos)](demos/chacara-bm) | Rio Grande da Serra | site | pronta · 14/10/2026 (eventos lote 1, vídeo no formato do Reels) |
| [Chácara da Villa (eventos)](demos/chacara-da-villa) | Vila Balneária, São Bernardo do Campo | site | pronta · 14/10/2026 (eventos lote 1, vídeo no formato do Reels) |
| [Chácara De Boa na Lagoa (eventos)](demos/chacara-de-boa-na-lagoa) | Batistini, São Bernardo do Campo | site | pronta · 14/10/2026 (eventos lote 1, vídeo no formato do Reels) |
| [Espaço Mary Carvalho (eventos)](demos/espaco-mary-carvalho) | Vila Aparecida, Suzano | site | pronta · 14/10/2026 (eventos lote 1, vídeo no formato do Reels) |
| [Espaço Thamara D'Valu (eventos)](demos/espaco-thamara-d-valu) | Olaria, Itapecerica da Serra | site | pronta · 14/10/2026 (eventos lote 1, vídeo no formato do Reels) |
| [Espaço Lira (eventos)](demos/espaco-lira) | Campo Limpo, São Paulo | site | pronta · 14/10/2026 (eventos lote 1, vídeo no formato do Reels) |
| [Estância Paraíso (eventos)](demos/estancia-paraiso) | Chácara Cuiabá, Itaquaquecetuba | site | pronta · 14/10/2026 (eventos lote 1, vídeo no formato do Reels) |
| [Jardim Danfesti (eventos)](demos/jardim-danfesti) | Jardim Itapemirim, São Paulo | site | pronta · 14/10/2026 (eventos lote 1, vídeo no formato do Reels) |
| [Mansão Mikonos (eventos)](demos/mansao-mikonos) | Parque Cruzeiro do Sul, São Paulo | site | pronta · 14/10/2026 (eventos lote 1, vídeo no formato do Reels) |
| [Recanto Pagliosa (eventos)](demos/recanto-pagliosa) | Vista Alegre, Arujá | site | pronta · 14/10/2026 (eventos lote 1, vídeo no formato do Reels) |
| [Buffet Terraço Nuevo (eventos)](demos/buffet-terraco-nuevo) | Centro, Diadema | site | pronta · 14/10/2026 (eventos lote 1, vídeo no formato do Reels) |
| [Buffet Che Belle Giardino (eventos)](demos/che-belle-giardino) | Parque Paulistano, São Paulo | site | pronta · 15/10/2026 (eventos lote 2, vídeo no formato do Reels) |
| [Spazio Maia Buffet (eventos)](demos/spazio-maia-buffet) | Tatuapé, São Paulo | site | pronta · 15/10/2026 (eventos lote 2, vídeo no formato do Reels) |
| [Ferreira K Eventos (eventos)](demos/ferreira-k-eventos) | Olaria, Itapecerica da Serra | site | pronta · 15/10/2026 (eventos lote 2, vídeo no formato do Reels) |
| [Buffet Stallieri (eventos)](demos/buffet-stallieri) | Cidade Jardim Cumbica, Guarulhos | site | pronta · 15/10/2026 (eventos lote 2, vídeo no formato do Reels) |
| [Victor's Festas e Eventos (eventos)](demos/victors-buffet) | Santa Paula, São Caetano do Sul | site | pronta · 15/10/2026 (eventos lote 2, vídeo no formato do Reels) |
| [Alto da Serra Eventos (eventos)](demos/alto-da-serra-eventos) | Riacho Grande, São Bernardo do Campo | site | pronta · 15/10/2026 (eventos lote 2, vídeo no formato do Reels) |
| [MFK Buffet de Eventos (eventos, buffet que vai até a festa)](demos/mfk-buffet-de-eventos) | Jardim Odorico, Mairiporã | site | pronta · 15/10/2026 (eventos lote 2, vídeo no formato do Reels) |
| [Espaço La Ro (eventos)](demos/espaco-la-ro) | Pirituba, São Paulo | site | pronta · 15/10/2026 (eventos lote 2, vídeo no formato do Reels) |
| [Mansão dos Lima Buffet (eventos)](demos/mansao-dos-lima-buffet) | Jardim Tranquilidade, Guarulhos | site | pronta · 15/10/2026 (eventos lote 2, vídeo no formato do Reels) |
| [Estação 840 (eventos)](demos/estacao-840) | Centro, Osasco | site | pronta · 15/10/2026 (eventos lote 2, vídeo no formato do Reels) |
| [Chácara Lasareff (eventos)](demos/chacara-lasareff) | Vila Lídia, Rio Grande da Serra | site | pronta · 15/10/2026 (eventos lote 2, vídeo no formato do Reels) |
| [Sítio Francilene (eventos)](demos/sitio-francilene) | Parque São Martinho, Mogi das Cruzes | site | pronta · 15/10/2026 (eventos lote 2, vídeo no formato do Reels) |
| [Chácara Luz da Natureza (eventos)](demos/chacara-luz-da-natureza) | Parque Mirante de Parnaíba, Santana de Parnaíba | site | pronta · 15/10/2026 (eventos lote 2, vídeo no formato do Reels) |
| [Espaço Canto da Terra (eventos)](demos/espaco-canto-da-terra) | Santana, Pindamonhangaba | site | pronta · 16/10/2026 (eventos lote 3, estilo gala, vídeo no formato do Reels) |
| [Casa Samanta Fonseca (eventos)](demos/casa-samanta-fonseca) | Parque São Martinho, Mogi das Cruzes | site | pronta · 16/10/2026 (eventos lote 3, estilo gala, vídeo no formato do Reels) |
| [Espaço Prime Eventos (eventos)](demos/espaco-prime-eventos) | Chácaras Recreio Alvorada, Hortolândia | site | pronta · 16/10/2026 (eventos lote 3, estilo gala, vídeo no formato do Reels) |
| [Villa La Feria (eventos)](demos/villa-la-feria) | Rod. Raposo Tavares, Sorocaba | site | pronta · 16/10/2026 (eventos lote 3, estilo gala, vídeo no formato do Reels) |
| [Espaço 41 (eventos)](demos/espaco-41) | Jardim Emília, Sorocaba | site | pronta · 16/10/2026 (eventos lote 3, estilo gala, vídeo no formato do Reels) |
| [Chácara Perracine (eventos)](demos/chacara-perracine) | Vila Perracini, Poá | site | pronta · 16/10/2026 (eventos lote 3, estilo gala, vídeo no formato do Reels) |
| [Casa Le Charme (eventos)](demos/casa-le-charme) | Jardim Europa, Itapecerica da Serra | site | pronta · 16/10/2026 (eventos lote 3, estilo gala, vídeo no formato do Reels) |
| [Espaço Banquett (eventos)](demos/espaco-banquett) | Ponte Grande, Mogi das Cruzes | site | pronta · 16/10/2026 (eventos lote 3, estilo gala, vídeo no formato do Reels) |
| [Espaço Mirante Biritiba (eventos)](demos/espaco-mirante-biritiba) | Jardim dos Eucaliptos, Biritiba Mirim | site | pronta · 16/10/2026 (eventos lote 3, estilo gala, vídeo no formato do Reels) |
| [O Poço Encantado (eventos)](demos/o-poco-encantado) | Jardim Santo Amaro, São Paulo | site | pronta · 16/10/2026 (eventos lote 3, vídeo no formato do Reels) |
| [Chácara Ouro Verde (eventos e hospedagem)](demos/chacara-ouro-verde) | Soares, Juquitiba | site | pronta · 16/10/2026 (eventos lote 3, vídeo no formato do Reels) |
| [Espaço Reserva da Ilha (eventos)](demos/espaco-reserva-da-ilha) | Fazenda da Ilha, Embu-Guaçu | site | pronta · 16/10/2026 (eventos lote 3, estilo gala, vídeo no formato do Reels) |
| [Espaço Império Eventos (eventos)](demos/espaco-imperio-eventos) | Vossoroca, Votorantim | site | pronta · 16/10/2026 (eventos lote 3, vídeo no formato do Reels) |
| [Mansão Jaraguá (eventos)](demos/mansao-jaragua) | Vila Clarice, São Paulo | site | pronta · 16/10/2026 (eventos lote 3, estilo gala, vídeo no formato do Reels) |
| [Ana Carolina Fotografia (fotógrafa)](demos/ana-carolina-fotografia) | Jardim São Caetano, São Caetano do Sul | site + página de Natal (`/natal`) | pronta · 28/10/2026 (fotógrafos lote 1 · 1ª, formato novo de portfólio com preço e prazo na demo, vídeo no formato do Reels) |
| [Studio Camila Linhares (fotógrafa)](demos/camila-linhares-fotografia) | Santo Amaro, São Paulo | site + página de Natal (`/natal`) | pronta · 28/10/2026 (fotógrafos lote 1 · 2ª) |
| [Susana Heller Fotografia (fotógrafa)](demos/susana-heller-fotografia) | Planalto Paulista, São Paulo | site + página de Natal (`/natal`) | pronta · 28/10/2026 (fotógrafos lote 1 · 3ª) |
| [Studio Mila Werneck (fotógrafa)](demos/mila-werneck-fotografia) | Jardim Mutinga, Barueri | site + página do Especial de Natal (`/natal`, com fotos do estúdio) | pronta · 28/10/2026 (fotógrafos lote 1 · 4ª) |
| [Fotografia Pri Diamantino (fotógrafa)](demos/pri-diamantino-fotografia) | Pirituba, São Paulo | site + página de Natal (`/natal`) | pronta · 28/10/2026 (fotógrafos lote 1 · 5ª) |
| [Estúdio Marília Rovaris Fotografia (fotógrafa)](demos/marilia-rovaris-fotografia) | Vila Carrão, São Paulo | site + página de Natal (`/natal`, com fotos do estúdio) | pronta · 28/10/2026 (fotógrafos lote 1 · 7ª da lista) |
| [Estúdio Vivian Piacenti (fotógrafa)](demos/vivian-piacenti-fotografia) | Limão, São Paulo | site + página de Natal (`/natal`) | pronta · 28/10/2026 (fotógrafos lote 1 · 8ª) |
| [Estúdio Brenda Melo Fotografia (fotógrafa)](demos/brenda-melo-fotografia) | Jardim Santa Adélia, São Paulo | site + página de Natal (`/natal`, “De Volta ao Lar”) | pronta · 28/10/2026 (fotógrafos lote 1 · 9ª) |
| [Roberta Turri Fotografia (fotógrafa)](demos/roberta-turri-fotografia) | Olímpico, São Caetano do Sul | site + página de Natal (`/natal`) | pronta · 28/10/2026 (fotógrafos lote 1 · 10ª) |
| [Valéria Duarte Fotografia (fotógrafa)](demos/valeria-duarte-fotografia) | Badra, Suzano | site + página “Laços de Natal” (`/natal`, com fotos do estúdio) | pronta · 28/10/2026 (fotógrafos lote 1 · 11ª) |
| [Estúdio Fotográfico Jessica Cunha (fotógrafa)](demos/jessica-cunha-fotografia) | Vila Galvão, Guarulhos | site + página de Natal (`/natal`, “Memórias em Veludo”) | pronta · 28/10/2026 (fotógrafos lote 1 · 12ª) |
| [Aline Fernandes Fotografia (fotógrafa)](demos/aline-fernandes-fotografia) | Vila Fátima, Guarulhos | site + página de Natal (`/natal`, “O primeiro Natal”) | pronta · 28/10/2026 (fotógrafos lote 1 · 13ª) |
| [Vitória Mazo Fotografia (fotógrafa)](demos/vitoria-mazo-fotografia) | Arujazinho IV, Arujá | site + página de Natal (`/natal`, “Um Natal encantado”) | pronta · 28/10/2026 (fotógrafos lote 1 · 14ª) |
| [Studio Aizza Cardoso Fotografia (fotógrafa)](demos/aizza-cardoso-fotografia) | Dos Casas, São Bernardo do Campo | site + página de Natal (`/natal`, “Natal entre nós”) | pronta · 28/10/2026 (fotógrafos lote 1 · 15ª) |
| [Tia Isa Fotografia (fotógrafa)](demos/tia-isa-fotografia) | Paulicéia, São Bernardo do Campo | site + página de Natal (`/natal`, “O Natal que vira porta-retrato”) | pronta · 28/10/2026 (fotógrafos lote 1 · 16ª) |
| [Daline Lopes Fotografia (fotógrafa)](demos/daline-lopes-fotografia) | Chácaras Marajuara, Embu das Artes | site + página de Natal (`/natal`, “Expresso Encantado”) | pronta · 28/10/2026 (fotógrafos lote 1 · 17ª) |
| [Fernanda Ludovik Fotografia (fotógrafa)](demos/fernanda-ludovik-fotografia) | Vila Lúcia, São Paulo | site + página de Natal (`/natal`, “Expresso Polar”) | pronta · 28/10/2026 (fotógrafos lote 1 · 18ª) |
| [Estúdio Elô e Jeff (fotógrafa)](demos/eloo-e-jeff-fotografia) | Jardim do Tiro, São Paulo | site + página de Natal (`/natal`, “Natal Polar”) | pronta · 28/10/2026 (fotógrafos lote 1 · 19ª) |
| [Rafaella Ketinny Fotografia (fotógrafa)](demos/rafaella-ketinny-fotografia) | Parque São Diogo, São Bernardo do Campo | site + página de Natal (`/natal`, “O primeiro Natal do seu bebê”) | pronta · 28/10/2026 (fotógrafos lote 1 · 20ª) |
| [Estúdio Katia Rodrigues Fotografia (fotógrafa)](demos/katia-rodrigues-fotografia) | Tatuapé, São Paulo | site + página de Natal (`/natal`, “Um Natal para Guardar”) | pronta · 28/10/2026 (fotógrafos lote 1 · 6ª, por último) |
| [Estúdio Fluup Fotografia (fotógrafa)](demos/fluup-fotografia) | Jardim, Santo André | site + página de Natal (`/natal`, “Memórias encantadas de Natal”) | pronta · 05/11/2026 (fotógrafos lote 2 · 1ª, site morto) |
| [Je Criativa Fotografia (fotógrafa)](demos/je-criativa-fotografia) | Jardim das Flores, São Paulo | site + página de Natal (`/natal`, “Natal de Afeto”) | pronta · 05/11/2026 (fotógrafos lote 2 · 2ª) |
| [Estúdio Gabi Nascimento (fotógrafa)](demos/gabi-nascimento-fotografia) | Jardim Soraia (Capão Redondo), São Paulo | site + página de Natal (`/natal`, “A magia que só existe na infância”) | pronta · 05/11/2026 (fotógrafos lote 2 · 3ª) |
| [Solange David Estúdio Fotográfico (fotógrafa)](demos/solange-david-fotografia) | Olaria, Itapecerica da Serra | site + página de Natal (`/natal`, “Vem viver a magia do Natal”) | pronta · 05/11/2026 (fotógrafos lote 2 · 4ª) |
| [Estúdio Elise Vitor Fotografia (fotógrafa)](demos/elise-vitor-fotografia) | Vila Campo Grande, São Paulo | site + página de Natal (`/natal`, “O Natal passa, as lembranças ficam”) | pronta · 05/11/2026 (fotógrafos lote 2 · 5ª) |
| [Fotógrafa Rosangela Rocha (fotógrafa)](demos/rosangela-rocha-fotografia) | Freguesia do Ó, São Paulo | site + página de Natal (`/natal`, “Tesouros para a vida inteira”) | pronta · 05/11/2026 (fotógrafos lote 2 · 6ª) |
| [Estúdio Fernanda Oliveira Fotografia (fotógrafa)](demos/fernanda-oliveira-fotografia) | Jardim Copacabana, São Paulo | site + página de Natal (`/natal`, “Natal na Vila Nevada”) | pronta · 05/11/2026 (fotógrafos lote 2 · 7ª) |
| [Thamy Lima Fotografia (fotógrafa)](demos/thamy-lima-fotografia) | São Paulo (a domicílio e em estúdio) | site + página de Natal (`/natal`, “Era uma vez... o Natal 2026”) | pronta · 05/11/2026 (fotógrafos lote 2 · 8ª, site morto) |
| [Estúdio Heloisa Barbosa (fotógrafa)](demos/heloisa-barbosa-fotografia) | Centro, Itaquaquecetuba | site + página de Natal (`/natal`, “A infância é agora”) | pronta · 05/11/2026 (fotógrafos lote 2 · 9ª) |
| [Amanda Azevedo Fotografia (fotógrafa)](demos/amanda-azevedo-fotografia) | Alto de Pinheiros, São Paulo | site + página de Natal (`/natal`, “Vem se apaixonar pelo Natal 2026”) | pronta · 05/11/2026 (fotógrafos lote 2 · 10ª) |
| [Estúdio Mariana Lima (fotógrafa)](demos/mariana-lima-fotografia) | Jardim Álamo, Guarulhos | site + página de Natal (`/natal`, “O Natal merece ser lembrado para sempre”) | pronta · 05/11/2026 (fotógrafos lote 2 · 11ª) |
| [Janaina Bertunes Fotografia (fotógrafa)](demos/janaina-bertunes-fotografia) | Parque Rodrigo Barreto, Arujá | site + página de Natal (`/natal`, “Meu Natal Favorito”) | pronta · 05/11/2026 (fotógrafos lote 2 · 12ª) |
| [Marilia Zanoni Fotografia (fotógrafa)](demos/marilia-zanoni-fotografia) | Jardim Urupês, Suzano | site + página de Natal (`/natal`, “Frost Sugar”) | pronta · 05/11/2026 (fotógrafos lote 2 · 13ª) |
| [Bia Maida Fotografia (fotógrafa)](demos/bia-maida-fotografia) | São Paulo (eventos; estúdio na Vila Paulo Silas) | site na versão 2, com foco em eventos (feito à mão, `gerar-fotografia-eventos.py`) + página de Natal (`/natal`, “Hoje, ela ainda cabe naquele abraço”) | pronta · 05/11/2026 (fotógrafos lote 2 · 14ª) · versão 2 em 12/11/2026, a pedido dela · **fechou em 17/11/2026**: versão final para validar, trilho em `docs/entregas/bia-maida.md` |
| [Talita Voros Fotógrafa (fotógrafa)](demos/talita-voros-fotografia) | Jardim São Bento Novo, São Paulo | site + página de Natal (`/natal`, “O ateliê do Papai Noel”) | pronta · 05/11/2026 (fotógrafos lote 2 · 15ª) |
| [Estúdio Thamirys Costa (fotógrafa)](demos/thamirys-costa-fotografia) | Vila Carrão, São Paulo | site + página de Natal (`/natal`, “Expresso Natalino”) | pronta · 05/11/2026 (fotógrafos lote 2 · 16ª) |
| [Sabrina Matos Fotografias (fotógrafa)](demos/sabrina-matos-fotografia) | Jardim Prudência, São Paulo | site + página de Natal (`/natal`, “Não deixe o seu Natal para a última hora”) | pronta · 05/11/2026 (fotógrafos lote 2 · 17ª) |
| [Arantes Fotografia (fotógrafa)](demos/arantes-fotografia) | Vila Santa Lúcia, Carapicuíba | site + página de Natal (`/natal`, “Transformar um cenário em magia”) | pronta · 05/11/2026 (fotógrafos lote 2 · 18ª) |
| [Estúdio Guilherme Nascimento (fotógrafo)](demos/guilherme-nascimento-fotografia) | Km 18, Osasco | site + página de Natal (`/natal`, “Onde o Natal acontece”) | pronta · 05/11/2026 (fotógrafos lote 2 · 19ª) |
| [Michele Rabetti Fotografia (fotógrafa)](demos/michele-rabetti-fotografia) | Jaguaribe, Osasco | site + página de Natal (`/natal`, “A Sala do Noel”) | pronta · 05/11/2026 (fotógrafos lote 2 · 20ª) |
| [Layane Santos Fotografia (fotógrafa)](demos/layane-santos-fotografia) | Jardim Elizabete, Taboão da Serra | site + página de Natal (`/natal`, “Neste Natal, deixe seu filho ser criança”) | pronta · 05/11/2026 (fotógrafos lote 2 · reserva 1) |
| [Estúdio Juliana Figueiredo Fotografia (fotógrafa)](demos/juliana-figueiredo-fotografia) | Centro, Francisco Morato | site + página de Natal (`/natal`, “As luzes estão acesas”) | pronta · 05/11/2026 (fotógrafos lote 2 · reserva 2) |
| [Andressa Pratez Fotografia (fotógrafa)](demos/andressa-pratez-fotografia) | Santo Amaro, São Paulo | site + página de Natal (`/natal`, “Memórias de Natal”) | pronta · 05/11/2026 (fotógrafos lote 2 · reserva 3) |
| [Leila Bomfim Fotografia (fotógrafa)](demos/leila-bomfim-fotografia) | Jardim Ouro Preto, Taboão da Serra | site + página de Natal (`/natal`, “Memórias de Natal”) | pronta · 05/11/2026 (fotógrafos lote 2 · reserva 4) |
| [Estúdio Faro Fotografia (fotógrafa)](demos/faro-fotografia) | Parque Residencial Oratório, São Paulo | site + página de Natal (`/natal`, “Natal Encantado”) | pronta · 05/11/2026 (fotógrafos lote 2 · reserva 5) |
| [Rafaela Damaceno Estúdio Fotográfico (fotógrafa, cliente)](demos/rafaela-damaceno-fotografia) | Centro, Franco da Rocha | site + página de Natal (`/natal`), com a marca dela, a agenda de verdade e sem a oferta da Renderiza | proposta final · 14/11/2026 (fechou site e painel; esperando ela validar para o site ir ao ar ligado ao Painel Renderiza) |
| [Estúdio Vivian Piacenti · planilha financeira](demos/vivian-piacenti-planilha) | Limão, São Paulo | proposta da planilha financeira sob medida: versão de teste para baixar e a dela liberada por código (`docs/produtos/planilha-financeira.md`) | pronta · 18/11/2026 (lead próprio, separado do site) |
| [Lislley Peace Fotografia (fotógrafa)](demos/lislley-peace-fotografia) | Ribeirão Pires, ABC | site + página de Natal (`/natal`, “O Natal mais encantador do ano”) | pronta · 06/11/2026 (fotógrafos lote 3 · nº 2) |
| [Aimee Longman Fotografia (fotógrafa)](demos/aimee-longman-fotografia) | Alphaville Conde II, Barueri | site + página de Natal (`/natal`, “A sensação gostosa dos Natais da infância”) | pronta · 06/11/2026 (fotógrafos lote 3 · nº 3) |
| [Estúdio Mandaluz Fotografia (fotógrafa)](demos/mandaluz-fotografia) | Portal das Alamedas, Franco da Rocha | site + página de Natal (`/natal`, “Confeitaria, diversão e tempo juntos”) | pronta · 06/11/2026 (fotógrafos lote 3 · nº 4) |
| [Tata's Photo Art (fotógrafa)](demos/tatas-photo-art) | Jardim Penha, São Paulo | site + página de Natal (`/natal`, “O melhor presente é estar presente”) | pronta · 06/11/2026 (fotógrafos lote 3 · nº 5) |
| [Amanda Soares Fotografias (fotógrafa)](demos/amanda-soares-fotografia) | Vila Nogueira, Diadema | site + página de Natal (`/natal`, “Uma época cheia de magia e encanto”) | pronta · 06/11/2026 (fotógrafos lote 3 · nº 6) |
| [Studio Flaternize (fotógrafa)](demos/studio-flaternize) | Jundiapeba, Mogi das Cruzes | site + página de Natal (`/natal`, “Eterna magia”) | pronta · 06/11/2026 (fotógrafos lote 3 · nº 7) |
| [Yasmim Carttielli Fotografia (fotógrafa)](demos/yasmim-carttielli-fotografia) | Ponte Rasa, São Paulo | site + página de Natal (`/natal`, “A época mais especial do ano está chegando”) | pronta · 06/11/2026 (fotógrafos lote 3 · nº 8) |
| [Camila Photografia (fotógrafa)](demos/camila-photografia) | Jardim Piqueroby, São Paulo | site + página de Natal (`/natal`, “A cozinha já está pronta”) | pronta · 06/11/2026 (fotógrafos lote 3 · nº 9) |
| [Estúdio Olivares Fotografia (fotógrafa)](demos/olivares-fotografia) | Cidade Edson, Suzano | site + página de Natal (`/natal`, “O Natal é feito de encontros”) | pronta · 06/11/2026 (fotógrafos lote 3 · nº 10) |
| [Lus Fotografia (fotógrafa)](demos/lus-fotografia) | Jardim Monte Kemel, São Paulo | site + página de Natal (`/natal`, “A cada Natal, vemos nossos filhos crescerem”) | pronta · 06/11/2026 (fotógrafos lote 3 · nº 11) |
| [Reviver Fotografia (fotógrafa)](demos/reviver-fotografia) | Vila Bocaina, Mauá | site + página de Natal (`/natal`, “Vem viver essa magia com a gente”) | pronta · 06/11/2026 (fotógrafos lote 3 · nº 12) |
| [Thayuane Rosa Fotografia (fotógrafa)](demos/thayuane-rosa-fotografia) | Jardim Piratininga, São Paulo | site + página de Natal (`/natal`, “Entre nós, o Natal”) | pronta · 06/11/2026 (fotógrafos lote 3 · nº 13) |
| [Thays Adrianny Fotografia (fotógrafa)](demos/thays-adrianny-fotografia) | Jardim Iguatemi, São Paulo | site + página de Natal (`/natal`, “O Natal chegou ao nosso estúdio!”) | pronta · 06/11/2026 (fotógrafos lote 3 · nº 14) |
| [Studio Erika Stojan Fotografia (fotógrafa)](demos/erika-stojan-fotografia) | Rochdale, Osasco | site + página de Natal (`/natal`, “O primeiro Natal do bebê”, sugestão) | pronta · 06/11/2026 (fotógrafos lote 3 · nº 15) |
| [Ray Barbosa Fotografia (fotógrafa)](demos/ray-barbosa-fotografia) | Macedo, Guarulhos | site + página de Natal (`/natal`, “A minha edição de Natal 2026”) | pronta · 06/11/2026 (fotógrafos lote 3 · nº 16) |
| [Estúdio JB Four Photograph (fotógrafa)](demos/jb-four-fotografia) | Centro, Francisco Morato | site + página de Natal (`/natal`, “O Natal passa, mas as memórias ficam”) | pronta · 06/11/2026 (fotógrafos lote 3 · nº 17) |
| [Vanessa Luciana Fotografia (fotógrafa)](demos/vanessa-luciana-fotografia) | Vila Moraes, São Paulo | site + página de Natal (`/natal`, “Bom mesmo é junto!”) | pronta · 06/11/2026 (fotógrafos lote 3 · nº 18) |
| [Pamela Demezio Fotografia (fotógrafa)](demos/pamela-demezio-fotografia) | Vila Barros, Guarulhos | site + página de Natal (`/natal`, “Delícias de Natal”) | pronta · 06/11/2026 (fotógrafos lote 3 · nº 19) |
| [Drika Freitas Fotógrafa (fotógrafa)](demos/drika-freitas-fotografia) | Casa Verde Alta, São Paulo | site + página de Natal (`/natal`, “O Natal mais encantador chegou ao estúdio!”) | pronta · 06/11/2026 (fotógrafos lote 3 · nº 20) |
| [Mayara Teixeira Fotografia (fotógrafa)](demos/mayara-teixeira-fotografia) | Tatuapé, São Paulo | site + página de Natal (`/natal`, “Natal no estúdio da May”, sugestão) | pronta · 06/11/2026 (fotógrafos lote 3 · reserva 1) |
| [Lenita Sevela Fotografia (fotógrafa)](demos/lenita-sevela-fotografia) | Umuarama, Osasco | site + página de Natal (`/natal`, “Todo ano, um Natal novo”, sugestão) | pronta · 06/11/2026 (fotógrafos lote 3 · reserva 2) |
| [Carlota Joaquina Fotografia (fotógrafa)](demos/carlota-joaquina-fotografia) | Fazendinha, Santana de Parnaíba | site + página de Natal (`/natal`, “A magia do Natal chegou no estúdio!”) | pronta · 06/11/2026 (fotógrafos lote 3 · reserva 3) |
| [Roberta Ale Fotografia (fotógrafa)](demos/roberta-ale-fotografia) | Zona Leste, São Paulo (a domicílio) | site + página de Natal (`/natal`, “O primeiro Natal do bebê”, sugestão) | pronta · 06/11/2026 (fotógrafos lote 3 · reserva 4) |
| [Silvia Olarindo Fotografia (fotógrafa)](demos/silvia-olarindo-fotografia) | Grande São Paulo (em casa) | site + página de Natal (`/natal`, “O primeiro Natal, no conforto de casa”, sugestão) | pronta · 06/11/2026 (fotógrafos lote 3 · reserva 5) |
| [Paulo Braga Fotógrafo (fotógrafo)](demos/paulo-braga-fotografo) | Petrolina/PE | site + página de Natal (`/natal`, “O Natal de vocês, para sempre”, sugestão) | pronta · 08/11/2026 (pedido pelo Instagram da Renderiza) |
