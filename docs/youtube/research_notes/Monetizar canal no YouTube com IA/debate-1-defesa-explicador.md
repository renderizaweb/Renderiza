# Debate 1, defesa do Caminho A: explicador visual feito com código

Defensor do Caminho A, 30/11/2026. Citações pelo arquivo e pela seção: **nichos** = `nichos-e-diferencial.md`,
**dinheiro** = `realidade-financeira-e-chances.md`, **regras** = `regras-do-youtube-e-ia.md`, **ferramentas** =
`ferramentas-de-ia.md`, **infantil** = `nicho-infantil.md`, **música** = `nicho-musica.md`, **impostos** =
`brasil-pagamento-e-impostos.md`. "(inferência)" marca conta ou juízo meu. RPM = receita por mil views. Câmbio: R$ 5,5430
(PTAX de 27/11/2026; dinheiro §3).

## 1. A proposta em uma frase

Um canal em inglês, com faixas de áudio em português e espanhol, que explica como o mundo funciona com simulações, mapas e
dados gerados pelo nosso próprio código, para entrar no YPP sob a régua de 2027 no nicho que mais paga por view e que o
YouTube menos pune.

## 2. O canal concreto

**Tema e recorte.** "Como funciona por dentro": sistemas, infraestrutura, física do dia a dia e algoritmos, mostrados
rodando. O ângulo próprio é o olhar de fora do mundo anglófono: Brasil e América Latina explicados por dentro para um
público global, que concorrentes dos EUA não têm (nichos §7, inferência 2). Fora de pauta: conselho de saúde, finanças,
direito e política (regras §3, "AI Personas").

**Séries** (temporadas de 6 a 8 episódios, porque o YouTube destaca séries curtas com arco claro; nichos §4):
1. *Run the Simulation*: perguntas respondidas rodando uma simulação.
2. *The Hidden Machine*: a infraestrutura invisível (cabos, redes, pagamentos, energia).
3. *Mapped*: Brasil e América Latina em mapas e dados, para o mundo.

**Primeiros 5 títulos** (provisórios; cada premissa só vai ao ar se a pesquisa a sustentar):
1. *Why Traffic Jams Appear Out of Nowhere (I Simulated 10,000 Cars)*
2. *How the Internet Crosses the Ocean*
3. *How Pix Works: Brazil's Instant Payments, Simulated*
4. *Why Doesn't Brazil Run on Trains?*
5. *What Really Happens in the Second After You Press "Send"*

**Formato e cadência.** Vídeo longo de 12 a 18 minutos, pensado para a TV, onde o YouTube mais cresce nos EUA (nichos
§4). Um longo a cada duas semanas e dois Shorts por semana, cortados do longo como trailer (nichos §6): 26 longos e ~100
Shorts por ano, acima dos "52 ou mais envios" que o vidIQ associa a 30,8% de chance de chegar a 1.000 inscritos
(correlação, sem separar Shorts; nichos §6). Código e dados de cada episódio ficam públicos, como no Primer (nichos §7).

**Voz e rosto. Posição: voz humana, a do fundador, sem rosto na tela.**
- Inglês narrado por ele e português gravado por ele. Espanhol pela dublagem automática do YouTube quando o canal for
  elegível (a elegibilidade não está confirmada; nichos §3) ou por um clone da própria voz na ElevenLabs, que dispensa
  divulgação no YouTube (regras §4).
- Conferi hoje que as faixas de áudio em outros idiomas exigem só os "Advanced features" (verificação por documento ou
  vídeo), não o YPP ([Ajuda do YouTube 13338784](https://support.google.com/youtube/answer/13338784?hl=en) e
  [9890437](https://support.google.com/youtube/answer/9890437?hl=en), acesso em 30/11/2026).
- Por que não voz de IA: o exemplo literal de spam do YouTube é imagem de IA repetitiva lendo "an AI-generated script"
  (regras §3); criadores relatam que canais sem rosto são os mais desmonetizados (regras §5); o YouTube fala em "prêmio
  ao esforço humano" (nichos §5). O sotaque não impede: Kurzgesagt (Alemanha), LEMMiNO (Suécia) e Sebastian Lague
  (Dinamarca) vencem em inglês (nichos §3).
- Sem rosto porque o visual é a estrela. Compensa-se com nome real e uma seção "Sobre" que explica o processo (regras §2).

**Linha de produção.**

| Etapa | Humano | IA | Código |
|---|---|---|---|
| Pergunta e tese | decide | sugere pautas | — |
| Pesquisa | lê as fontes primárias e monta a ficha de fatos | mapeia fontes | — |
| Roteiro | escreve a tese e a versão final | reestrutura, corta, traduz o rascunho PT/ES | — |
| Visual | dirige | ajuda a escrever o código | simulação, mapas, gráficos animados, 3D por script (Manim, Blender-Python, D3, Three.js; nichos §7) |
| Narração | grava EN e PT | clone da própria voz para ES e correções | — |
| Montagem | DaVinci Resolve | legendas, cortes de Shorts, títulos alternativos | — |
| Conformidade | checklist: fontes, licenças de dados, divulgação, metadados | — | — |

Vídeo gerado por IA fica perto de zero, nada fotorrealista, e a IA nunca é fonte (ferramentas §5).

**Stack mensal (preços das notas).**

| Item | US$/mês | Fonte |
|---|---|---|
| LLMs (Google AI Pro R$ 96,99 + ChatGPT US$ 25) | ~42 | ferramentas §7 |
| ElevenLabs Starter (licença comercial e clone) ou Creator | 6 a 22 | ferramentas §3 |
| Descript Creator (opcional; preço secundário) | 0 a 35 | ferramentas §4 |
| Nano Banana 2.1 para miniaturas (~100 imagens a US$ 0,0336) | ~3 a 5 | ferramentas §2 |
| DaVinci Resolve; Biblioteca de Áudio do YouTube | 0 | ferramentas §4; música §3 |
| Manim, Blender, D3 (software livre; fora das notas) | 0 | — |
| **Total** | **~US$ 50 a 105 (R$ 280 a 580)** | |

O formato "ilustrado com vídeo de IA" custa US$ 990 a 1.678 por mês, 60% a 85% disso em geração de vídeo (ferramentas
§7). Visual por código corta o custo em cerca de dez vezes (inferência). Fora da conta: microfone, contador e impostos.

**Horas por semana** (inferência; a nota de ferramentas estima 19 a 32 horas por vídeo de 10 minutos com IA, sem fonte):
os 4 primeiros episódios custam de 40 a 60 horas cada, porque constroem a biblioteca de componentes. Depois, 20 a 30
horas por longo e 1 hora por Short. Em regime: **13 a 15 horas por semana**; nos três primeiros meses, 20 a 25.

## 3. Metas e prazos sob a régua de 01/02/2027

Um canal aberto agora não chega à régua antiga a tempo (regras §1). Vale a nova: **1.000 inscritos e 8.000 horas em 365
dias**. O degrau de 500 inscritos libera apoio de fãs, não anúncios (regras §1). As 8.000 horas são 480 mil minutos: com
5 minutos assistidos por view (inferência, entre os 4 e 6 da nota de dinheiro §3), são **96 mil views longas em 12 meses,
média de 8 mil por mês**, concentradas no fim.

| Marco | Data | Publicado | Meta (cenário médio) |
|---|---|---|---|
| 90 dias | fim de fev/2027 | 6 longos (temporada 1), ~20 Shorts | ≥ 500 h, ≥ 150 inscritos, horas por vídeo medidas |
| 6 meses | fim de mai/2027 | 13 longos, ~50 Shorts | ≥ 1.750 h, ~500 inscritos (apoio de fãs se houver 3.000 h) |
| 12 meses | fim de nov/2027 | 26 longos, ~100 Shorts | 8.000 h e 1.000 inscritos; candidatura (revisão de ~1 mês; regras §2) |
| 18 meses | fim de mai/2028 | 39 longos, ~150 Shorts | no YPP desde o mês 13 ou 14; RPM real medido no Studio |

Views longas por mês no cenário médio: 1, 2 e 3 mil no 1º trimestre; 4, 5 e 6 mil no 2º; 8, 10 e 12 mil no 3º; 14, 15 e
16 mil no 4º (inferência).

**Receita no mês 18** (RPM das faixas de inglês da nota de dinheiro §1: US$ 2, 5 e 10; Educação e Ciência tem mediana de
US$ 10,22 e P25 de US$ 2,31):

| Cenário | Entrada no YPP | Views longas/mês | RPM | Bruto/mês |
|---|---|---|---|---|
| Pessimista | não entra até o mês 18 | ~10 mil | — | **US$ 0** |
| Médio | mês 13 ou 14 | 60 mil | US$ 5 | 60 × 5 = **US$ 300 (R$ 1.663)** |
| Otimista | mês 7 a 9 (um vídeo "pega") | 500 mil | US$ 8 | 500 × 8 = **US$ 4.000 (R$ 22.172)** |

- Uso US$ 8, e não 10,22, no otimista porque as faixas PT/ES trazem público de CPM baixo (Brasil US$ 1,33, México
  US$ 1,64, EUA US$ 11,95; nichos §3) e porque a amostra da AIR é de canais sobreviventes (dinheiro §1).
- **Imposto.** O Google retém 30% sobre a fatia de público dos EUA, e na PJ do Simples isso vira custo definitivo; a parte
  exportada paga cerca de 3,05% no Simples (impostos §2 e §4). Supondo metade da receita vinda dos EUA (inferência), o
  otimista líquido fica perto de US$ 3.300 (R$ 18,3 mil) e o médio perto de US$ 250.
- **R$ 50 mil por mês** pedem 1,8 milhão de views longas por mês a US$ 5 (dinheiro §3). Não está em nenhum cenário de 18
  meses. Custo até lá: cerca de US$ 1.400 em ferramentas e 1.100 horas do fundador (inferência).

O cenário médio é modesto: o primeiro mês pós-YPP de um canal pequeno rende ~US$ 88 (dinheiro §3). A aposta é que cada
view vale mais que na música e no infantil, que o acervo é perene e que a cauda otimista existe neste formato.

## 4. Por que este caminho vence

1. **Maior RPM medido.** Educação e Ciência: mediana de US$ 10,22, contra US$ 2,30 no geral, US$ 2,28 em Música e
   US$ 0,33 em Kids. US$ 1.000 pedem ~98 mil views em Educação, ~439 mil em Música e ~3,01 milhões em Kids. E 77% das
   views de Educação têm anúncio, contra 32% em Kids (dinheiro §1).
2. **Inglês primeiro é a única rota real para dólar.** O CPM dos EUA é ~9 vezes o do Brasil e mais de 85% do tempo de
   canais brasileiros fica no Brasil. Do inglês a dublagem vai para 20 idiomas; do português, só para dois. Quem envia
   faixas em outros idiomas tira em média mais de 25% do tempo de exibição delas (nichos §3).
3. **Encaixe literal na política.** O texto oficial permite IA que ajuda "a unique, well-researched, or creative
   narrative" e "a unique background visual" (regras §3). Roteiro com ajuda de IA e animação irreal não exigem divulgação
   (regras §4). Visual de código não carrega o C2PA que dá rótulo permanente às ferramentas do Google (ferramentas §1;
   inferência).
4. **Fosso difícil de copiar.** Primer: 1,94 milhão de inscritos com 24 vídeos, código público. 3Blue1Brown: 8,8 milhões
   com 250 (nichos §7). Canais de profundidade tiram 2 a 10 milhões de views por vídeo; fábricas, cerca de 1 milhão com
   milhares de vídeos (nichos §5). A IA copia um molde, não um motor de simulação.
5. **Espaço livre.** O slop se concentra em Shorts, fábulas, animais, Bíblia e brainrot; explicadores com visual próprio
   e dados têm "mais espaço relativo" (nichos §8).
6. **A régua de 2027 favorece vídeo longo com retenção.** As horas saem mais rápido com longos do que com Shorts (nichos
   §6), e abaixo de 10 milhões de views em 90 dias os Shorts não pagam nada a partir de 01/02/2027 (regras §6).

## 5. Riscos e mitigação

- **Política do YouTube.** Risco de parecer "molde" se só trocarmos os dados (nichos §1). Mitigação: cada episódio com
  pergunta, tese e narrativa próprias; registro do processo (roteiros, código, fontes) para recorrer. Contra falso
  positivo, como o do Kurzgesagt, marcado por engano como "AI slop" (nichos §1), a voz humana e o código público são a
  prova. Título que entrega o que promete (regras §7).
- **Jurídico.** Saída pura de IA tende a não ter proteção (ferramentas §6); código, roteiro e narração humanos tornam a
  obra protegível. Nada de imagem de terceiros; licença e atribuição de cada base de dados; música da Biblioteca de Áudio;
  clone só da própria voz. Receita via PJ com CNAE 5911-1/99, a validar com o contador (impostos §4 e §7).
- **Mercado.** Estúdios de topo concorrem; o que paga é a geografia do público, não o idioma (dinheiro §1); e gráfico
  genérico não basta (Abacaba: 116 mil inscritos com 61 vídeos; nichos §7). Mitigação: ângulo latino-americano e
  simulação, não só gráfico.
- **Execução.** O maior risco real: 13 a 15 horas por semana competindo com a agência e meses polindo o "motor".
  Mitigação: motor com prazo de 4 semanas e os portões da seção 7.

## 6. Ataque aos outros dois caminhos

**B, infantil com IP própria (PT-BR/ES).**
- Paga 31 vezes menos por view (US$ 0,33 contra US$ 10,22) e pede ~3 milhões de views para US$ 1.000 (dinheiro §1). Em
  PT-BR/ES soma o desconto do país (Brasil US$ 1,33, México US$ 1,64; nichos §3) ao do "made for kids", de 60% a 90%
  (dinheiro §2).
- O "made for kids" tira comentários, sino, cards, telas finais, clubes e Super Chat (infantil §1): some o degrau de 500
  inscritos e somem as ferramentas de crescimento. Depois das regras de 2020, canais infantis perderam 22% das novas views
  e 29% dos novos inscritos, e os menores perderam mais (dinheiro §2).
- É a área mais vigiada: reportagem do NYT (fev/2026), pedido de proibição de mais de 200 grupos (abr/2026), cinco canais
  suspensos do YPP e IA no YouTube Kids limitada a "a small set of high-quality channels" (infantil §2 e §3).
- Contradição interna: o diferencial ético (vídeo curto, ritmo lento, sem maratona) reduz o tempo assistido (infantil §8),
  que a régua de 8.000 horas cobra; e dinheiro rápido no nicho "depende quase só de volume massivo", o perfil que o
  YouTube derruba (infantil §7). Os vencedores levaram de 8 a 20 anos e ganham com licenciamento (infantil §6), e
  publicidade dirigida à criança é abusiva no Brasil; o filho do fundador só aparece com alvará (infantil §4).

**C, estúdio de música autoral funcional.**
- Paga cerca de 4,5 vezes menos por view (US$ 2,28) e pede ~439 mil views para US$ 1.000 (dinheiro §1).
- Seu melhor trunfo, as horas de mixes e lives, é real. Mas live só conta se for pública e virar VOD (regras §1), público
  de fundo vê menos anúncios (música §5), e mixes parecidos caem em "inautêntico"; o exemplo literal de spam é "the exact
  same background music and repetitive AI generated imagery" (regras §3; música §3).
- O chão jurídico se mexe: UMG e Sony processaram a Suno de novo em 18/09/2026, a GEMA venceu em 31/07/2026, a Udio
  desligou os downloads, a cota da Suno é de 20 ou 60 faixas por mês e a indenização é do usuário (música §1).
- Sem Content ID para faixas de IA em várias distribuidoras, o acervo não se defende contra cópia; streaming rotula e
  esconde IA (música §1 e §4). Música de IA como foco do vídeo exige divulgação, com rótulo possível no player (regras §4).
- "Composição humana" pede um compositor, habilidade que o contexto não lista na equipe (inferência). Não há RPM
  verificado para lofi ou sono, e os vencedores são selos humanos que levaram anos (música §5).

## 7. O que faria eu mudar de ideia

- **90 dias (fim de fev/2027):** se, depois do 4º episódio, cada longo ainda custar mais de 35 horas, ou se o canal tirar
  horas faturáveis da agência, cortar para um longo por mês; se nem assim couber, parar.
- **6 meses (fim de mai/2027):** abaixo de 900 horas acumuladas (metade do ritmo médio) e nenhum vídeo acima de 10 mil
  views: trocar o tema da temporada uma única vez.
- **9 meses (fim de ago/2027):** se a projeção não chegar a 8.000 horas até o mês 15, abandonar ou converter o acervo em
  conteúdo da agência.
- **Geografia:** se depois de 6 meses menos de 30% das views vierem de países que pagam mais, a premissa do dólar caiu
  (inferência sobre dinheiro §1).
- **Política:** uma rejeição no YPP por conteúdo inautêntico com esta linha de produção pede recurso; a segunda derruba a
  tese.
- **Depois do YPP:** RPM real abaixo de US$ 2 por três meses seguidos obriga a refazer a conta por hora trabalhada.
- **Trocaria de caminho** se o C mostrar um compositor na equipe e uma distribuidora que aceite a ferramenta escolhida com
  Content ID, ou se o B mostrar um canal infantil com IA que entrou no YPP sob a régua nova sem volume em massa.
