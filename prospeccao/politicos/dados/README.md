# Políticos: os dados dos lotes

Os cortes do TSE de cada lote, gerados pelo `ferramentas/prospeccao/politicos/csv-lote.py` a partir da saída do
`tse-jovens.py` e do `ig-lote.py`. **Antes de uma leva nova, pule quem já está aqui** (pelo `sq`, o código do
candidato no TSE), a não ser que a etapa diga para olhar de novo. Sem e-mail, sem data de nascimento e sem nome civil
(regra 5 do `../../README.md`): o nome civil está só na ficha de quem virou lead.

## `2026-12-08-tse-vereadores-jovens.csv` (lote 1)

Os 109 vereadores eleitos em 2024 com até 30 anos, entre os 3 mais votados da cidade, em cidade com 40 mil ou mais votos
nominais para vereador.

| Coluna | O que é |
|---|---|
| `sq` | o código do candidato no TSE: é a chave para não repetir |
| `uf`, `municipio`, `urna`, `partido`, `idade` | do TSE (a idade no dia da eleição de 2024) |
| `pos`, `cadeiras`, `votos`, `votos_cidade` | a posição na cidade, as cadeiras da Câmara, os votos dele e os votos nominais para vereador na cidade |
| `instagram` | o que ele declarou ao TSE |
| `seguidores`, `posts`, `ultimo_post` | do embed público do Instagram, em 08/12/2026 |
| `legendas_rua` | quantas das 6 últimas legendas falam de rua (contagem automática de palavras como rua, bairro, buraco, posto, escola, indicação, obra) |
| `site_declarado` | o site que ele declarou ao TSE (redes sociais fora) |
| `eleito_deputado_2026` | "sim" se foi eleito deputado estadual em 2026 (sai da Câmara em 01/02/2027) |
| `etapa` | o case; sem Instagram declarado; Instagram não lido; ativo, não finalista; finalista |
| `ref`, `observacao` | a ficha (`POL-001`...) e o motivo ou o que olhar |

## `2026-12-08-tse-deputados-jovens.csv` (lote 1)

Os 45 deputados estaduais e distritais eleitos em 2026 com até 30 anos. Colunas: `sq`, `uf`, `urna`, `partido`,
`idade`, `ocupacao` (a declarada ao TSE), `instagram`, `seguidores` e `posts` (só de quem foi lido), `site_declarado`,
`etapa` (ficha; olhado, fora; visto só na lista), `ref` e `observacao`.

O que cada etapa quer dizer e o que olhar no lote 2 está no `../investigados.md`.
