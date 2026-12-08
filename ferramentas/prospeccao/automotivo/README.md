# Scripts da prospecção de revendas (automotivo)

O porquê e as regras de cada passo estão em `prospeccao/automotivo/metodo.md`; aqui ficam a ordem, a entrada e a saída.
Tudo roda numa **pasta de trabalho fora do git** (a scratchpad da sessão), a partir dela: os scripts leem e gravam na
pasta atual. Python sempre com `python3 -I` (os arquivos são dados baixados). Os scripts de site, que servem para
qualquer ramo, estão em `../sites/`.

Rodados no lote 1 (08/12/2026). Onde a versão salva mudou em relação à que rodou, o cabeçalho do script diz.

## A ordem

| # | Passo | Comando (na pasta de trabalho; `F=/home/user/Renderiza/ferramentas`) | Entra | Sai |
|---|---|---|---|---|
| 1 | Buscas no Maps | `node $F/maps-lista.mjs lista$k.jsonl "busca 1" "busca 2" ...` (6 em paralelo, como no passo 1 de `../README.md`) | as buscas | `lista*.jsonl` |
| 2 | Filtro | `python3 -I $F/prospeccao/automotivo/filtrar.py 12` | `lista*.jsonl` | `candidatos.jsonl`, `cand0..11.jsonl` |
| 3 | Detalhes | `node $F/maps-lugar.mjs cand$k.jsonl det$k.jsonl` (12 em paralelo, uns 25 min para 800) | `cand$k.jsonl` | `det*.jsonl` |
| 4 | Juntar | `python3 -I $F/prospeccao/automotivo/juntar.py` | `det*.jsonl`, `r1/det*.jsonl` | `todos.json` |
| 5 | Site do Google | ver abaixo, e `python3 -I $F/prospeccao/automotivo/sites.py s2` | `s2/com-dominio.json` | `s2/sites.json`, `s2/sites/` |
| 6 | Site quebrado | `python3 -I $F/prospeccao/automotivo/quebrados.py` | `s*/sites.json` | `quebrados.json` |
| 7 | Alvo | `python3 -I $F/prospeccao/automotivo/alvo.py alvo.json` | `todos.json`, `quebrados.json` | `alvo.json` |
| 8 | Instagram | `python3 -I $F/prospeccao/automotivo/ig-carros.py alvo.json igcar.jsonl th` | `alvo.json` | `igcar.jsonl`, `th/<@>/` |
| 9 | Ativos | ver abaixo | `igcar.jsonl` | `pool.json` |
| 10 | Nomes de domínio | `python3 -I $F/prospeccao/automotivo/variantes.py pool.json dns.json` | `pool.json` | `dns.json` |
| 11 | Abrir e comparar | `python3 -I $F/prospeccao/automotivo/casar.py pool.json dns.json casar.json` | `dns.json` | `casar.json`, `pg/` |
| 12 | Separar | `python3 -I $F/prospeccao/automotivo/separar.py pool.json casar.json fase2.json` | `casar.json` | `fase2.json` |
| 13 | Lista curta | escolha à mão (abaixo) → `curta.json`; `python3 -I $F/prospeccao/automotivo/abrir-curta.py pool.json casar.json curta.json abrir.json` | `curta.json` | `abrir.json` |
| 14 | Navegador | `node $F/prospeccao/sites/abrir-lote.mjs abrir.json nav.jsonl` | `abrir.json` | `nav.jsonl` |
| 15 | Ler o navegador | `python3 -I $F/prospeccao/automotivo/ler-nav.py pool.json curta.json conf.txt nav.jsonl > leitura.txt` | `nav.jsonl` | `leitura.txt` |
| 16 | O que falhou | `python3 -I $F/prospeccao/sites/http80.py falhas.json http80.json` (e o `www.` no `abrir-lote.mjs`) | `[[fid, dom, erro]]` | `http80.json` |
| 17 | Dono do domínio | `bash $F/prospeccao/sites/rdap.sh rdap.jsonl dom1.com.br dom2.com.br ...` | domínios | `rdap.jsonl` |
| 18 | Portais | `node $F/prospeccao/sites/render-urls.mjs urls.json > portais.jsonl` | URLs da loja nos portais | texto das páginas |
| 19 | O CSV do lote | `python3 -I $F/prospeccao/automotivo/csv-lote.py . /home/user/Renderiza/prospeccao/automotivo/dados/<data>-varredura.csv` | tudo acima | o CSV |

## As ligações que não são script

- **Passo 5:** `com-dominio.json` é a lista das revendas do `todos.json` com `_site == 'dominio'`, fora da Grande SP
  (`not _gsp`) e com 15 a 800 avaliações (`_av`). No lote 1 foi feito em duas pastas, `s2/` e `s3/` (a segunda com as
  que chegaram depois); o `quebrados.py` lê todas as `s*/sites.json`.
- **Passo 9:** o `pool.json` do lote 1 é o `igcar.jsonl` inteiro (as 155 do alvo) em lista JSON, com dois campos a mais
  por revenda: `_dias` (dias desde o post mais recente, 999 se não leu) e `_n30` (posts nos últimos 30 dias). Ativa =
  `ig` e `_dias <= 45` (72 no lote 1).
- **Passo 13:** a lista curta do lote 1 (39) foram as 46 ativas sem site achado no passo 12, tirando 5 com o @ de
  outra conta (`../conferir-ig.py`, abaixo), a NTF (site conferido à mão) e 3 sem motivo anotado, e com 2 a mais: a
  Global Multimarcas (o "site" achado era de outra empresa) e a DUE (o embed não leu o Instagram, que é o do Google). Faça a folha de fotos das finalistas
  (`../politicos/folha.py`) antes de fechar a lista: no lote 1 ela foi feita só para 12.
- **Conferir o @:** `python3 -I $F/prospeccao/conferir-ig.py usuario1 usuario2 ... > conf.txt` (local marcado nos posts,
  telefones e 📍 das legendas). É o `conf.txt` do passo 15.
- **Os portais:** as URLs da loja na Mobiauto, Usadosbr, NaPista e CarroSP saem da busca na web pelo nome e pela cidade;
  o `metodo.md` (seção 5) diz o formato de cada uma.

## O que mudou do lote 1 para estes scripts

- `filtrar.py` é o filtro que rodou dentro de um comando, salvo como script. Ele manda **todos** os lugares para os
  detalhes: no lote 1, as 196 que já mostravam um domínio no cartão do Maps ficaram fora dos detalhes e da checagem de
  site quebrado (no CSV, a etapa "domínio no cartão do Maps").
- `juntar.py` aceita a categoria "Consultoria" quando o nome é de carro: no lote 1, 13 consultorias saíram por isso
  (no CSV, a etapa "categoria do Google não é de revenda", com a observação).
- `variantes.py` aceita cidade nova (pelo nome sem acento ou pelo campo `cid` da entrada) e diz como reconferir no
  Cloudflare; `ig-carros.py` importa o `ferramentas/igembed.py`; `ler-nav.py` recebe os arquivos por argumento;
  `sites.py` cria a pasta das páginas.
- `separar.py` e `abrir-curta.py` são os passos 12 e 13 que rodaram dentro de comandos; com os arquivos do lote 1, dão a
  mesma saída de então.
- `csv-lote.py` é novo: monta o CSV de `prospeccao/automotivo/dados/` (as anotações de cada loja no topo dele são do
  lote 1).
