# Estúdio Ingoma

| | |
|---|---|
| Onde | R. Antônio de Barros, 39 - Tatuapé, São Paulo - SP, 03089-000 (Google e bio do Instagram); zona leste |
| Instagram | [@estudio.ingoma](https://www.instagram.com/estudio.ingoma/) ("Fotos em geral, SP, Tatuapé") · 2.979 seguidores |
| Google | nota 5,0 · 51 avaliações (lote 5) |
| WhatsApp | (11) 96561-1559 · celular do Perfil da Empresa no Google |
| Site | não tem (o Google aponta o Facebook; a bio leva a um Linktree) |
| Entregável | **portfólio online, versão 4** (02/12/2026): `index.html` (a vitrine) e uma página por ensaio (`familia`, `infantil`, `profissional`) |
| Situação | pronta na branch, **aguardando a validação** · painel: `estudio-ingoma`, código `dsf3` · lote 5 de fotógrafos |
| Oferta na demo | R$ 399 no Pix ou parcelado no crédito, pagamento único, sem mensalidade; promoção de uma semana, até 08/12/2026 (`renderiza.valido_ate`). **Se publicar em outro dia, gerar de novo com a data do link + 7.** |

## Direção
- Dona: Fernanda, "a Fê" (assim nas avaliações: "Fe", "Fê", "Fêê"; o Linktree é "fee.bubblegum"). A saudação da
  Renderiza e a página usam "Fê".
- Personalidade: luz quente, fundo laranja liso no estúdio, cenário do caminhão (Dia dos Pais), ensaios externos no
  parque, na rua, no café e na sorveteria. Na página: fundo quase branco, terracota nos botões (o tom das fotos),
  Playfair Display nos títulos, Jost no texto (o logo dela é um sans fino em caixa alta) e Sacramento no "fotografia".
  Ícone da aba: monograma "EI".
- Título factual, da bio: "Estúdio de fotografia no Tatuapé, zona leste de São Paulo."

## O que tem
- **Vitrine**, **Família** (10 fotos), **Infantil** (10: mini ensaios, aniversário de 2 anos e o ensaio de um ano) e
  **Profissional** (10: estúdio e externo, as legendas dela dizem "Ensaio Profissional" e "Ensaio Profissional Externo").
- **Sem gestante e sem newborn**: há só um newborn recente (1 foto) e nenhuma gestante no material; o Black Friday do
  ensaio de Natal (R$ 80, "Apezinho ou Estúdio Tatuapé") é arte com texto e ficou de fora.
- **Sem casal**: o casal no parque tem 5 fotos, e duas são quase iguais.

## Fotos (30 escolhidas de 82)
- **Fontes**: (1) `drive/`: a grade salva, com posts de jul e ago/2023 (1440 px; todos com o alt "Photo by Estúdio
  Ingoma"); (2) `posts/`: os posts de novembro de 2026 (o ensaio de um ano, a menina do confete, a menina vista de
  cima; 1440 × 1920); (3) `google/`: as duas meninas no parque de diversões.
- **Legendas lidas** (embed público de 8 posts da grade): "Ensaio Profissional", "Ensaio Profissional Externo",
  "Mini ensaio - Dia dos Pais", "Mini ensaio infantil", "Irmãos". São rótulos: nenhuma frase dela para citar.
- **Ficaram de fora**: o bebê de jardineira com a fralda aparecendo de lado (ficou o outro, de frente), a família com os
  pais de cabeça cortada (Google), a placa "Feliz Dia dos Pais" (texto), os doces com nomes ("Gigi", "Te consagrei",
  "07 dez 2021 descobrimos você"), os detalhes de mãos, o livro com o título na capa, o grafite com letras e a moça
  lambendo o dedo na sorveteria.

## Textos
- **Avaliações do Google** (as 5 que aparecem sem login, de 3 a 4 anos atrás, lidas inteiras): Nathalia Brichezi
  (casamento, gestante, aniversário da filha → Família e vitrine), luciana costa ("acha cenários em lugares
  improváveis" → Profissional e vitrine), Sylvana Madeira Barros de Oliveira (ensaio gestante → vitrine; "muito
  paciente, super animada…" → a citação do "quem fotografa"). Paula e Priscila ficaram de fora (genéricas).
- **A citação não é dela**: sem frase dela nas legendas, o "quem fotografa" cita a Sylvana, com o nome.
- **Infantil sem depoimento**: nenhuma avaliação fala de ensaio infantil.
- **Não são dela** (mostrar na validação): pacotes e valores (EXEMPLOS, com o selo); o "onde" do profissional ("em um
  lugar da cidade combinado com ela").

## Valores de exemplo
- Ela não publica preço (legendas, bio e páginas salvas conferidas). Os pacotes são exemplo, com o selo, e ficam
  **na média do mercado de São Paulo ou acima, nunca abaixo** (pesquisa de 02/12/2026; as faixas e as fontes estão em
  `docs/nichos/fotografos.md`, "Valores de exemplo: a régua").

## Conferir com ela
- Não há foto dela: o "quem fotografa" mostra o logo. Pedir uma foto dela com a câmera.
- As fotos da grade são de 2023: se ela tiver ensaios mais novos (e de gestante e newborn), dá para trocar.
- Fotos de crianças e famílias: todas publicadas por ela no Instagram ou no Google.

## Gerar de novo
- `python3 ferramentas/demo/gerar-portfolio.py demos/estudio-ingoma [<pasta dos originais>]`.
- Conferir: `revisar-textos.py`, `conferir-portfolio.cjs` e `validar.mjs` (veja a skill `demo-portfolio-fotografa`).
