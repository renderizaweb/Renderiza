# Renata Darin Estúdio Fotográfico

| | |
|---|---|
| Onde | R. Jequirituba, 1763 - Parque America, São Paulo - SP, 04822-000 (Google); zona sul, perto do Grajaú (as hashtags dela: #estudioparqueamerica, #estudiograjau, #estudiozonasul) |
| Instagram | [@renatadarinfotografa](https://www.instagram.com/renatadarinfotografa/) ("Renata Darin Estúdio Fotográfico") · 1.368 seguidores |
| Google | nota 5,0 · 22 avaliações (lote 5) |
| WhatsApp | (11) 94006-4647 · celular do Perfil da Empresa no Google |
| Site | não tem |
| Entregável | **portfólio online, versão 4** (02/12/2026): `index.html` (a vitrine) e uma página por ensaio (`gestante`, `infantil`, `familia`, `festas`) |
| Situação | pronta na branch, **aguardando a validação** · painel: `renata-darin-fotografia`, código `fxw6` · lote 5 de fotógrafos |
| Oferta na demo | R$ 399 no Pix ou parcelado no crédito, pagamento único, sem mensalidade; promoção de uma semana, até 08/12/2026 (`renderiza.valido_ate`). **Se publicar em outro dia, gerar de novo com a data do link + 7.** |

## Direção
- Dona: Renata, que atende (o nome aparece em todas as avaliações); a saudação da Renderiza e a página usam "Renata".
- Personalidade: estúdio claro com cenários montados por época (Páscoa, festa junina, Natal, painel de flores do Dia das
  Mães, personagens) e fotos de festas. Na página: fundo quase branco, rosa queimado nos botões (os tons dos cenários),
  Cormorant Garamond nos títulos, Montserrat no texto e Allura no "fotografia" (o logo dela é uma cursiva fina com
  "ESTÚDIO FOTOGRÁFICO" em caixa alta espaçada). Ícone da aba: monograma "RD".
- Título factual: "Fotógrafa de crianças e famílias na zona sul de São Paulo."

## O que tem
- **Vitrine**, **Gestante** (7 fotos), **Infantil** (11: os cenários temáticos), **Família** (7: o painel de flores) e
  **Festas** (6: aniversários e um batizado, fotografados no local).
- A gestante abre porque é o material mais novo e maior (carrossel "Doce espera", 1440 × 1920) e a foto em pé.
- **Sem página de 15 anos**: o ensaio da debutante (post recente) tem 5 fotos, e a página pede 6. **Sem página de
  newborn**: 3 fotos (Alice, 22 dias). **Sem página de Natal**: o estúdio está montado para os ensaios de Natal
  (legenda do vídeo recente), mas as fotos limpas do cenário são de 2022; duas entraram no infantil.

## Fotos (31 escolhidas de 61)
- **Fontes**: (1) `posts/`: o carrossel da gestante (DfaJ984AVoC, 1440 px), pelo embed público; (2) `drive/`: a grade
  salva, com posts de dez/2022 a jun/2023 (1080 px; todos com o alt "Photo by Renata Darin Estúdio Fotográfico", então
  são dela); (3) `google/`: as fotos do Perfil da Empresa (a festa de 6 anos, 2000 px, e o bebê no cenário de Natal).
- **De quem são**: a foto de perfil da página salva é o logo dela ("Renata Darin Estúdio Fotográfico"), e cada foto da
  grade traz o nome dela no alt.
- **Recortes** (`box`): duas fotos da família tinham uma linha preta na borda de baixo; a do bolo de 1 ano foi cortada
  embaixo para tirar a plaquinha com o nome da criança.
- **Ficaram de fora**: o smash com o letreiro "CATA…" e o bebê de fralda, o Boss Baby com o nome no letreiro, a festa
  com o nome no balão, os álbuns impressos (com nomes), o lançamento de livro, a piscina (Google), as capas de vídeo
  (Turma da Gabby, bastidores do newborn, o estúdio de Natal) e as fotos de adultos com balões de idade.

## Textos
- **Dela**: "Fotografei a Vitória quando ela fez 5 anos e hoje ela voltou ao estúdio." (legenda do ensaio de 15 anos, no
  "quem fotografa"); a lista de ensaios vem da bio ("Casamento | Infantil | Ensaio / Debutante | Newborn") e dos posts.
- **Avaliações do Google** (as 5 que aparecem sem login, lidas inteiras): Jéssica Quintão (ensaio familiar → Família),
  Nayane Cristina Xavier pimenta (festas, "terceira festa comigo" → Festas), Vanessa izidorio (mostra o resultado
  durante o ensaio e pergunta se quer repetir a pose → Infantil e vitrine), Camila Lima (aniversários dos filhos) e
  Patrícia Freire (formatura da escola e aniversário) na vitrine. Duas falam em preço acessível (não entrou).
- **Gestante sem depoimento**: nenhuma das 5 fala de gestação.
- **Não são dela** (mostrar na validação): pacotes e valores (EXEMPLOS, com o selo); o "quando fazer" da gestante
  (orientação comum do mercado); "No salão de festas, na escola ou na igreja" no "onde" das festas (das avaliações e da
  foto na igreja).

## Valores de exemplo
- Ela não publica preço (legendas, bio e páginas salvas conferidas). Os pacotes são exemplo, com o selo, e ficam
  **na média do mercado de São Paulo ou acima, nunca abaixo** (pesquisa de 02/12/2026; as faixas e as fontes estão em
  `docs/nichos/fotografos.md`, "Valores de exemplo: a régua").

## Conferir com ela
- Não há foto dela: o "quem fotografa" usa o cenário de Páscoa montado no estúdio. Pedir uma foto dela com a câmera.
- O nome da debutante (Vitória) aparece na citação, como na legenda dela: trocar se ela preferir.
- Se ela quiser as páginas de 15 anos, newborn ou Natal, precisamos de mais fotos de cada um.
- As fotos de crianças e famílias: todas publicadas por ela no Instagram ou no Google.

## Gerar de novo
- `python3 ferramentas/demo/gerar-portfolio.py demos/renata-darin-fotografia [<pasta dos originais>]` (sem a pasta, o
  gerador reaproveita as fotos já tratadas: dá para mudar texto, preço e validade).
- Conferir: `revisar-textos.py`, `conferir-portfolio.cjs` e `validar.mjs` (veja a skill `demo-portfolio-fotografa`).
