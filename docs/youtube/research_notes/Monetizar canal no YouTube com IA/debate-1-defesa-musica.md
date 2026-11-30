# Debate 1, defesa do Caminho C: estúdio de música autoral funcional

Defensor do Caminho C, 30/11/2026. Citações: **música** = `nicho-musica.md`, **dinheiro** =
`realidade-financeira-e-chances.md`, **regras** = `regras-do-youtube-e-ia.md`, **nichos** = `nichos-e-diferencial.md`,
**ferramentas** = `ferramentas-de-ia.md`, **infantil** = `nicho-infantil.md`, **impostos** =
`brasil-pagamento-e-impostos.md`. "(inferência)" marca juízo meu. RPM = receita por mil views. Câmbio: R$ 5,5430 (PTAX de
27/11/2026; dinheiro §3).

## 1. A proposta em uma frase

Um selo de música instrumental para dormir e para focar, com composição humana, produção com IA licenciada (ElevenLabs),
cenas animadas por código e IA declarada, que ganha no YouTube com mixes longos e lives e no streaming desde o 1º mês.

## 2. O canal concreto

**Recorte e público.** Instrumental, sem letra, em duas séries: *Noite* (dormir) e *Foco* (estudar e trabalhar). Sem
letra, o canal é global sem voz nem dublagem: basta título em inglês e descrição em PT e ES (inferência). O público são
adultos que dormem, estudam ou trabalham com música de fundo. Ficam de fora:
- infantil, porque o "made for kids" corta o RPM de 60% a 90% (dinheiro §2);
- ruído branco e chuva, que no Spotify valem "uma fração de um stream" (música §4);
- voz cantada, pelo risco de soar como artista real, que o Spotify só aceita com autorização (música §4; inferência).

**Marca e identidade.** Um estúdio, não um "artista". Nome de trabalho: *Slow Lantern* (checar INPI e YouTube). A
identidade é um mundo gerado por código, estilizado: cada mix é um lugar (estufa, farol, trem noturno) com luz e clima que
reagem ao áudio. Não há rosto humano de IA: o selo "AI Persona" do Spotify mira identidades fotorrealistas e as tira das
recomendações (música §4). Os créditos são públicos (quem compôs, que ferramenta gerou o quê), e a cena roda também no site
do estúdio, com a rádio ao vivo (inferência; ideia 3 de nichos §7).

**Formato e cadência.**
- 1 mix novo por semana, de 60 a 120 min, com cena própria e metade de faixas inéditas.
- 1 live contínua, a "rádio", reiniciada a cada menos de 12 h para que cada trecho vire vídeo público e conte horas.
- 2 a 3 Shorts por semana, como trailer, só para descoberta (Shorts não contam hora; regras §1).
- 1 EP por mês (4 a 6 faixas) no streaming.

**Pipeline.**

| Etapa | Quem faz |
|---|---|
| Motivo, harmonia e estrutura de cada faixa, tocados ou programados em MIDI | Humano |
| Texturas, ambiência e arranjo no mesmo tom e andamento | IA (Eleven Music), com pedido escrito por humano |
| Escolha das gerações, edição, mix e master | Humano |
| Cena, render, montagem do mix, reinício da live | Código (Three.js/WebGL e ffmpeg, por script) |
| Títulos e descrições | LLM rascunha, humano revisa |
| Prova de criação: sessões, stems, versões, datas, termos vigentes | Script de arquivamento |

A camada humana é o que dá proteção: a lei protege "as composições musicais, tenham ou não letra", e autor é "pessoa
física" (música §2). **Premissa que decide o caminho: alguém precisa compor.** Se ninguém na Renderiza compõe, entra um
músico parceiro com contrato de cessão, a um custo que as notas não medem.

**Ferramenta: ElevenLabs Pro, US$ 99/mês, 600.000 créditos** (ferramentas §3). Termos de 09/10/2026 (música §1): do Creator
para cima, distribuição em streaming "Permitted" e "No Attribution Required"; §2.2, "you retain any and all rights in and
to your Input and Output"; §4.8(g), vale "directly or through a distributor, aggregator, label". Há acordos com Kobalt,
Merlin e Believe; os termos não dizem de onde vêm os dados de treino. O Eleven Music gasta 900 créditos/min (via busca):
~666 min no Pro, ou ~333 se cada geração cobrar duas variantes, como relata um teste. Preciso de ~16 faixas de 7 min por
mês, com 3 gerações por faixa aproveitada: ~336 min, que cabem no Pro; no pior caso, estouram por pouco (inferência).

Descartadas (música §1): a **Suno**, processada de novo por UMG e Sony em 18/09/2026, derrotada pela GEMA em 1ª instância,
com cota de 20 ou 60 downloads e a cláusula "Applicable rights holders may also have the right to collect revenue related
to distribution of Outputs"; a **Udio**, sem download desde out/2025; o **Lyria**, sem termos que permitam streaming.
Reserva: **Stable Audio 2.5**, "commercially safe", com licença comercial gratuita abaixo de US$ 1 milhão de receita
(termos do plano hospedado não confirmados).

**Distribuidora: ONErpm.** Classifica em quatro níveis e "all tracks remain eligible for monetization regardless of AI
usage" (música §4). Declaro "Human Created, AI-Assisted" ou "Partially AI-Generated", conforme a faixa. Reserva:
TuneCore/Believe (licença com a ElevenLabs, escopo não confirmado). Fora: CD Baby, que recusa IA, e DistroKid, processada
pela UMG em 15/09/2026.

**Stack mensal.**

| Item | US$/mês |
|---|---|
| ElevenLabs Pro | 99 |
| LLM (Google AI Pro, R$ 96,99; ferramentas §7) | ~17,48 |
| DaVinci Resolve (ferramentas §4) e motor visual em código aberto | 0 |
| DAW, servidor da live, taxa da ONErpm | não levantados nas notas |
| **Total conhecido** | **~116 (R$ 646)** |

**Horas por semana** (inferência, sem fonte): setup de 40 a 60 h em dezembro (motor visual, automação da live, 12
primeiras faixas). Depois, ~13 h/semana: composição 4 h, produção e mix 4 h, mix semanal e cena 2,5 h, Shorts 1 h, live e
métricas 1 h, EP 0,5 h. Teto de 15 h; se passar, corta-se o EP, não o mix.

## 3. Metas e prazos sob a régua de 01/02/2027

A régua nova pede 1.000 inscritos e 8.000 horas em 365 dias. Só contam vídeos longos públicos e lives convertidas em vídeo
(regras §1), e lives com mais de 12 h podem não ser arquivadas (via busca); daí o reinício.

**A vantagem das horas.** 8.000 h são 480 mil minutos. Um explicador, com 4 a 6 min assistidos por view, precisa de 80 a
120 mil views no ano (dinheiro §3). Um mix precisa de 60 mil com 8 min médios, 32 mil com 15 e 19,2 mil com 25. Não achei
referência de duração média para música de dormir (busca de 30/11/2026): é o primeiro número a medir.

| Marco | Data | Horas em 365 dias | Inscritos | Publicado |
|---|---|---|---|---|
| 90 dias | abr/2027 | 600 | 150 | 12 mixes, 3 EPs, live no ar |
| 6 meses | jul/2027 | 3.000 | 500 (apoio de fãs) | 26 mixes, 6 EPs |
| 12 meses | jan/2028 | 8.100 | 1.000 (candidatura; revisão de ~1 mês, regras §2) | 52 mixes, 12 EPs |
| 18 meses | jul/2028 | — | — | ~5 meses no YPP |

**Views por mês**, na rampa de 200 h/mês (meses 1–3), 800 (4–6) e 850 (7–12):

| Horas/mês | 8 min/view | 15 min/view | 25 min/view |
|---|---|---|---|
| 200 | 1.500 | 800 | 480 |
| 800 | 6.000 | 3.200 | 1.920 |
| 850 | 6.375 | 3.400 | 2.040 |

O gargalo são os inscritos, não as horas: só 1,52% dos canais pequenos chegam a 1.000 em ~1 ano; com 52 vídeos ou mais por
ano, 30,8% (nichos §6; correlação). O plano publica 52 mixes.

**Receita no mês 18** (YouTube: views × RPM ÷ 1.000; streaming: streams × pagamento por stream, antes da taxa da
distribuidora):

| Cenário | YouTube | Streaming | Total/mês |
|---|---|---|---|
| Pessimista | 10 mil × US$ 1,00 = US$ 10 | 5 mil × US$ 0,003 = US$ 15 | **US$ 25 (R$ 139)** |
| Médio | 40 mil × US$ 2,28 = US$ 91 | 30 mil × US$ 0,004 = US$ 120 | **US$ 211 (R$ 1.170)** |
| Otimista | 200 mil × US$ 4,16 = US$ 832 | 200 mil × US$ 0,005 = US$ 1.000 | **US$ 1.832 (R$ 10.155)** |

- US$ 2,28 é a mediana de Música na AIR e US$ 4,16 o percentil 75 (dinheiro §1); US$ 1,00 é meu piso para canal novo com
  audiência passiva. O pagamento por stream vem de estimativas de terceiros (música §4). Os volumes são metas minhas
  (inferência).
- Sem número: mid-rolls sobem a receita por view, mas quem ouve de fundo vê menos anúncio (música §5). Canais com 8 ou
  mais lives por mês tiraram, na mediana, 50,2% da receita de anúncios das lives (dinheiro §7; não é dado de música).
- Impostos: com público de fora, a maior parte vira exportação (Simples cai de 6% para ~3,05%, IOF zero), mas o Google
  retém 30% da parte vinda dos EUA (impostos §1, §2, §4, §5).

**Leitura honesta.** Nenhum cenário chega perto de R$ 50 mil, e o pessimista não paga o stack. O caminho entrega o YPP com
3 a 6 vezes menos views que um explicador e receita de streaming desde o mês 1, sem régua. Por isso o pessimista não é
zero, como é o do Caminho A.

## 4. Por que este caminho pode vencer

1. **Responde ao parecer.** O README rejeita "música feita só com IA", e esta não é: composição humana, nada de Suno ou
   Udio, sem depender de Content ID, streaming como extra. A própria nota chama este modelo de "o mais defensável" para a
   agência (música §7).
2. **O formato é feito de horas.** A Lofi Girl foi o 1º canal de música em horas assistidas em 2023, com 158,37 milhões
   (música §5, via busca). A régua dobrou as horas, e mix e live são o formato que mais as acumula.
3. **Um ativo, quatro vitrines.** Cada faixa entra no mix, na live, no Short e no EP. No explicador, cada vídeo é peça única
   (inferência).
4. **Código é o diferencial.** Os vencedores do nicho são marcas com identidade visual forte, como o loop da Lofi Girl, e
   não fábricas anônimas (música §5). Uma cena de código diferente a cada mix é o que a política aceita: "generate a unique
   background visual", "distinct storyline, focus, or concept" (regras §3).
5. **Pouca exposição à fiscalização.** Não há canal de música de IA punido por nome em 2025–2026 (música §3, §5). Os
   punidos usavam propriedade intelectual alheia ou eram "slop" de vídeo (regras §5). Ausência de caso não é garantia.
6. **Barato e sem checagem de fatos.** Custa ~US$ 116/mês (US$ 990 ou mais no vídeo ilustrado com IA, ferramentas §7), e
   música não tem o erro factual, principal risco do explicador (ferramentas §5).
7. **RPM quase sete vezes o do infantil.** Música US$ 2,28 contra US$ 0,33, com alta de 21% no 4º trimestre (dinheiro §1).
8. **Há precedente no Brasil.** Daniel Nodari, "música autoral para dormir", com 1,07 milhão de inscritos; Sleep Tales,
   distribuído pela ADA/Warner (música §5).

## 5. Riscos e mitigação

- **Suno e Udio.** Não uso nenhuma das duas. O risco que sobra é a ElevenLabs mudar os termos: a versão v1 era mais
  restritiva com o Creator (música §1). Mitigação: salvar os termos a cada lote, manter o Stable Audio testado e confirmar
  se a distribuição continua permitida depois de rebaixar o plano (as notas não respondem).
- **Sem proteção para faixa 100% IA.** Nenhuma faixa sai sem motivo e harmonia humanos. Guardo sessões e versões (música
  §2) e registro a marca no INPI (ferramentas §6). Aceito que as camadas de IA, sozinhas, podem ser copiadas.
- **Content ID e reivindicações falsas.** Fico sem Content ID: Amuse, LANDR e CD Baby barram IA, e a ONErpm não esclarece
  (música §1). Quem está fora da base de referência fica exposto, como Murphy Campbell (música §3). Mitigação: prova de
  criação, contestação rápida, nenhuma melodia em domínio público (o filtro confunde gravações de clássicos; música §6) e
  nada de "no estilo de". A live da Lofi Girl caiu por reivindicação falsa e foi restaurada (música §3).
- **Reutilizado e inautêntico.** Só faixas próprias, sob um único nome: a política veta "Collections of songs from
  different artists", e "artistas" inventados cairiam nisso (regras §3). Cena e conceito novos em cada mix, sem imagem
  parada, e "Sobre" que explica o processo (regras §2). O exemplo de spam que o A me atribui ("the exact same background
  music and repetitive AI generated imagery", regras §3) não se aplica: a música é nova e a imagem é código.
- **Rótulos e alcance no streaming.** No YouTube, o rótulo não reduz alcance nem receita, segundo a plataforma (regras §4).
  O YouTube Music rotula o que é "created primarily using generative AI" (música §3), e as minhas faixas são parciais. A
  Deezer tira IA detectada das recomendações (música §4). Mitigação: streaming como receita secundária, menos faixas e mais
  fortes (o Spotify só paga com 1.000 streams no ano) e nunca comprar stream (o Spotify cobra €10 por mês por faixa marcada;
  música §4).
- **"Artistas fantasmas".** Perfect Fit Content e Velvet Sundown (música §4) são o oposto do que proponho: sem artista
  fictício, créditos públicos e Shorts de bastidor com a composição e o código.
- **Execução: o maior risco.** O nicho está lotado: mais de 50% dos uploads diários da Deezer são IA (música §4), e a
  Media Nov Records diz operar 500 canais (música §3). A descoberta pode não vir, e o caminho depende de um compositor e de
  ~13 h/semana fora da prospecção. Mitigação: teto de horas, automação e os critérios da seção 7.

## 6. Ataque aos outros dois caminhos

**A, explicador visual feito com código, em inglês.**
- **Mais views para a mesma régua.** A defesa do A (`debate-1-defesa-explicador.md` §3) planeja 96 mil views para as 8.000 h; um mix com 15 min médios precisa
  de 32 mil.
- **O pessimista é zero.** No pessimista do próprio A, o canal não entra no YPP até o mês 18 e fatura US$ 0. Não há
  segunda fonte.
- **O RPM de US$ 10,22 é de sobreviventes.** Não separa país, e o percentil 25 é US$ 2,31 (dinheiro §1); a própria defesa
  usa US$ 5 no cenário médio.
- **O peso está no fundador.** São 20 a 30 h por vídeo longo (defesa do A), narração dele em inglês (as notas não avaliam)
  e checagem de fatos em cada roteiro (ferramentas §5).
- **Os exemplos são a cauda.** Primer e 3Blue1Brown são a cauda (dinheiro §4); visualização sem tese forte fica no
  Abacaba, com 116 mil inscritos (nichos §7).

**B, infantil com IP própria.**
- **O RPM é de US$ 0,33.** US$ 1.000/mês pedem ~3 milhões de views (infantil §7). Canais infantis pequenos perderam 22% das
  views e 29% dos inscritos depois das regras de 2020 (dinheiro §2).
- **O "made for kids" desliga comentários, sino, membros e Super Chat** (infantil §1). Some o degrau de 500 inscritos.
- **É a área mais vigiada.** NYT, mais de 200 grupos pedindo proibição e IA limitada a "a small set of high-quality
  channels" no YouTube Kids (infantil §2, §3): canal novo feito com IA "começa sob suspeita".
- **O dinheiro dos grandes leva anos.** Vem de licenciamento e brinquedos, com 8 a 20 anos de canal (infantil §6), e
  promover produto no vídeo esbarra na CONANDA 163 (infantil §4).
- **O diferencial ético reduz as horas.** Ritmo lento e menos maratona significam menos tempo assistido (infantil §8),
  justo o que a régua cobra.
- **A animação com vídeo de IA custa caro:** de US$ 1,3 mil a 3,6 mil por mês (ferramentas §7).

## 7. O que me faria mudar de ideia

- **Antes do lançamento:** sem compositor confirmado, não começa.
- **Abr/2027 (90 dias):** duração média dos mixes abaixo de 8 min ou menos de 600 h. A vantagem de horas não existe:
  reformular ou parar.
- **Jul/2027 (6 meses):** menos de 1.500 h ou de 250 inscritos, metade da meta. Encerrar.
- **A qualquer momento:**
  - a ElevenLabs proíbe a distribuição ou a ONErpm bloqueia, sem reserva licenciada que exporte: parar;
  - o YouTube pune por nome canais de música com IA parcial: reavaliar;
  - mais de 15 h/semana por um mês, ou prospecção atrasada: parar.
- **No YPP:** uma rejeição por conteúdo reutilizado ou inautêntico leva a uma correção; a segunda encerra.
- **Abr/2028 (15 meses):** sem 8.000 h e 1.000 inscritos, encerrar.
- **Jul/2028 (18 meses):** abaixo de US$ 300/mês somando YouTube e streaming, o caminho fecha como negócio e o catálogo
  vira portfólio da agência.

## Fontes da web (3 buscas, acesso em 30/11/2026)

- Horas de lives: só contam lives arquivadas, e as de mais de 12 h podem não ser. [YouTube Official
  Blog](https://blog.youtube/news-and-events/youtube-monetization-qualified-watch-hours-shorts-views/) e
  [Upstream](https://upstream.so/blog/is-24-7-live-streaming-allowed-on-youtube/), via busca.
- Créditos: 900 por minuto de Eleven Music, na [página de preços da ElevenLabs](https://elevenlabs.io/de/pricing). A
  cobrança das duas variantes é relato do [Magic Hour](https://magichour.ai/blog/elevenlabs-pricing), não confirmado. Via
  busca.
- Duração média em música de dormir: não encontrei referência. O [guia da Epidemic
  Sound](https://epidemicsound.com/blog/youtube-average-view-duration) só diz onde medir no Studio. Via busca.
