# Scripts da prospecção de políticos

O porquê e as regras de cada passo estão em `prospeccao/politicos/metodo.md`; aqui ficam a ordem, a entrada e a saída.
Tudo roda numa **pasta de trabalho fora do git** (a scratchpad da sessão): os arquivos do TSE têm centenas de MB e
dados pessoais (e-mail, data de nascimento), e nunca entram no repositório. Python sempre com `python3 -I`. Os scripts
de site, que servem para qualquer ramo, estão em `../sites/`.

Rodados no lote 1 (08/12/2026). Onde a versão salva mudou em relação à que rodou, o cabeçalho do script diz.

## A ordem

| # | Passo | Comando (`F=/home/user/Renderiza/ferramentas`, `P=<pasta de trabalho>`) | Entra | Sai |
|---|---|---|---|---|
| 1 | Baixar o TSE | os zips de `https://cdn.tse.jus.br/estatistica/sead/odsele/`, cada um descompactado na sua pasta (o cabeçalho do `tse-jovens.py` lista) | | `csv24/`, `vot24/`, `rs24/`, `csv26/`, `rs26/` |
| 2 | O corte | `python3 -I $F/prospeccao/politicos/tse-jovens.py $P` e, para os deputados, `... $P --deputados` | o TSE | `curtos.json`, `deputados26.json` |
| 3 | Instagram | `python3 -I $F/prospeccao/politicos/ig-lote.py $P` | `curtos.json` | `ig.jsonl`, `th/<@>/` |
| 4 | Folha de fotos | `python3 -I $F/prospeccao/politicos/folha.py f1.jpg $P/th "Nome (cidade)=usuario" ...` | `th/` | `f1.jpg` |
| 5 | Os escolhidos | `python3 -I $F/prospeccao/politicos/pol-json.py $P/curtos.json pol.json <sq> <sq> ...`, e os apelidos à mão | `curtos.json` | `pol.json` |
| 6 | Nomes de domínio | `python3 -I $F/prospeccao/politicos/variantes.py pol.json dns.json` | `pol.json` | `dns.json` |
| 7 | Abrir e comparar | `python3 -I $F/prospeccao/politicos/casar.py pol.json dns.json casar.json` | `dns.json` | `casar.json`, `pg/` |
| 8 | Navegador | `node $F/prospeccao/sites/abrir-lote.mjs abrir.json nav.jsonl` (`abrir.json` = `[[id, domínio], ...]` do que o curl não leu) | `abrir.json` | `nav.jsonl` |
| 9 | Por http | `python3 -I $F/prospeccao/sites/http80.py falhas.json http80.json` | `[[id, dom, erro]]` | `http80.json` |
| 10 | Dono do domínio | `bash $F/prospeccao/sites/rdap.sh rdap.jsonl dom1.com.br ...` (`.com`: o RDAP da Verisign, no cabeçalho) | domínios | `rdap.jsonl` |
| 11 | Notícias e risco | busca na web pelo nome de urna e a cidade, com `investigação`, `Ministério Público`, `preso`, `nepotismo` (`metodo.md`, seção 4) | | |
| 12 | Os CSVs do lote | `python3 -I $F/prospeccao/politicos/csv-lote.py $P /home/user/Renderiza/prospeccao/politicos/dados --data <AAAA-MM-DD>` | `curtos.json`, `deputados26.json`, `ig.jsonl` | os dois CSVs |

O passo 3 só lê quem declarou Instagram ao TSE. Os que declararam errado (o CSV de `dados/` marca) e os sem Instagram
declarado se procuram à mão, pelo nome de urna e a cidade; ponha o @ achado no campo `instagram` do `curtos.json` e
rode de novo (ele pula quem já leu).

## O que mudou do lote 1 para estes scripts

- `tse-jovens.py` calcula a idade no dia da eleição (o de então dividia os dias por 365: 4.260 e 1.370 no relatório,
  4.270 e 1.375 agora; o corte final, 109, é o mesmo), lê o Instagram declarado como "INSTAGRAM: @usuario" e grava a
  ocupação.
- `variantes.py` lê o nome civil e a cidade da entrada (no lote 1 estavam escritos no script); `pol-json.py` é novo e
  monta essa entrada.
- `casar.py` recebe os arquivos por argumento (no lote 1 estavam fixos); `ig-lote.py` lê o campo `instagram` do
  `tse-jovens.py` e importa o `ferramentas/igembed.py`.
- `csv-lote.py` é novo: monta os CSVs de `prospeccao/politicos/dados/` (as anotações de cada político no topo dele são
  do lote 1). Com os arquivos do lote 1, o dos vereadores sai igual ao salvo.
