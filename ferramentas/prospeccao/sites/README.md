# Checagem de site (serve para qualquer ramo)

A prova de que um lead **não tem site** (ou tem um quebrado) é a parte que mais errou: no lote 1 de automotivo, o teste
olhou um domínio por loja e deixou passar o `eurocarmultimarcas.com`. A checagem que passou a valer está no
`prospeccao/automotivo/metodo.md` (seção 4) e no `prospeccao/politicos/metodo.md` (seção 3). Os nomes de domínio de
cada lead saem do `variantes.py` do ramo (`../automotivo/` ou `../politicos/`); estes quatro fazem o resto.

| Script | Uso | Entrada | Saída |
|---|---|---|---|
| `abrir-lote.mjs` | `node ferramentas/prospeccao/sites/abrir-lote.mjs abrir.json nav.jsonl` | `[[id, domínio], ...]` | uma linha por domínio: status, URL final, título e texto da página (ou o erro). Retoma de onde parou. |
| `http80.py` | `python3 -I ferramentas/prospeccao/sites/http80.py falhas.json http80.json` | `[[id, domínio, erro do navegador], ...]` | por domínio, o que o curl vê por `http://` e por `https://` (páginas em `pg80/`) |
| `rdap.sh` | `bash ferramentas/prospeccao/sites/rdap.sh rdap.jsonl dom1.com.br dom2.com.br ...` | domínios `.com.br` | quem registrou, quando, os servidores de DNS (registro.br; uma consulta a cada 12 s) |
| `render-urls.mjs` | `node ferramentas/prospeccao/sites/render-urls.mjs urls.json > saida.jsonl` | `["https://...", ...]` | status, URL final, título e texto de cada página (os portais de anúncio, por exemplo) |

Os `.mjs` usam o Chromium e o proxy deste ambiente (`../../proxy.mjs`). Rode da raiz do repositório ou de qualquer
pasta: os caminhos de entrada e saída são os que você passar.

**Não contorne bloqueio.** Página com desafio anti-robô (Cloudflare, PerimeterX da Webmotors e da OLX) fica "não
conferida" e se confere no celular. `000` no curl pode ser só o proxy: confirme o DNS
(`https://dns.google/resolve?name=<domínio>&type=A`) antes de dizer que o site caiu.
