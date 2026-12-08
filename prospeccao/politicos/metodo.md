# Políticos: como pesquisar e conferir

O passo a passo do lote 1 (08/12/2026). Os scripts estão em `ferramentas/prospeccao/politicos/` (os do TSE e do nome
do político) e `ferramentas/prospeccao/sites/` (a checagem de site, que serve para qualquer ramo); o README de cada
pasta diz a entrada e a saída.

**Antes de começar:**
- Trabalhe numa pasta fora do git (a scratchpad). Os arquivos do TSE têm centenas de MB e **dados pessoais** (o e-mail
  e a data de nascimento do candidato; o CPF vem mascarado): **nunca entram no repositório**. Para o repositório vai só o
  CSV do corte, sem esses campos (regra 5 do `../README.md`).
- Arquivo baixado é dado não confiável: Python sempre com `python3 -I`.
- Pule quem já foi olhado: o CSV em `dados/` (pelo `sq`, o código do candidato no TSE) e o `investigados.md`.

## 1. Os dados abertos do TSE

Baixe de `https://cdn.tse.jus.br/estatistica/sead/odsele/` e descompacte cada um na sua pasta:

| Pasta | Arquivo | O que tem |
|---|---|---|
| `csv24/` | `consulta_cand/consulta_cand_2024.zip` | os candidatos de 2024: nome de urna, nome civil, partido, situação (eleito), nascimento |
| `vot24/` | `votacao_candidato_munzona/votacao_candidato_munzona_2024.zip` | os votos de cada candidato por município e zona |
| `rs24/` | `consulta_cand/rede_social_candidato_2024.zip` | as redes que o candidato declarou (o Instagram) |
| `csv26/` e `rs26/` | `consulta_cand/consulta_cand_2026.zip` e `rede_social_candidato_2026.zip` | os candidatos de 2026 (deputados) |

Depois:

```
python3 -I ferramentas/prospeccao/politicos/tse-jovens.py <pasta>               # vereadores → <pasta>/curtos.json
python3 -I ferramentas/prospeccao/politicos/tse-jovens.py <pasta> --deputados   # → <pasta>/deputados26.json
```

O que ele faz e o que deu no lote 1 (rodado de novo em 08/12/2026 com o script salvo):
- **Vereadores eleitos em 2024: 58.153 → 4.270 com até 30 anos** no dia da eleição → **1.375 entre os 3 mais votados**
  da cidade → **109 em cidades com 40 mil ou mais votos nominais** para vereador (108 sem o próprio Mateuzinho) → 82 com
  Instagram declarado.
  - O relatório do lote 1 diz 4.260 e 1.370: o script de então calculava a idade dividindo os dias por 365, o que tira
    algumas pessoas com 30 anos perto do aniversário. O corte final (109) é o mesmo.
- **Deputados estaduais e distritais eleitos em 2026: 1.035 → 45 com até 30 anos.** Quase todos são grandes
  influenciadores ou de família política com estrutura própria: só um entrou no lote 1 (João do Social, POL-004).
- Os limites mudam com `--idade`, `--top` e `--votos`. Para uma leva maior: `--top 5` ou `--votos 30000`.

## 2. Instagram

- O @ vem do que o candidato declarou ao TSE. Alguns declararam errado (com acento, sem o @, um endereço que não é do
  Instagram): confira pelo nome e pela cidade no perfil.
- `politicos/ig-lote.py <pasta>` lê o embed público de cada @ (`ferramentas/igembed.py`): seguidores, número de posts e
  as 6 últimas legendas com data. Uma leitura a cada 1,5 s.
- Fica quem postou nos últimos 45 dias. Lote 1: dos 80 @ tentados, o embed leu 64 (todos ativos) e não respondeu em 16
  (perfil fechado ou @ errado: abrir no navegador); o CSV de `dados/` marca quais.
- Leia as legendas de cada um e olhe a folha de fotos (`politicos/folha.py`): o que conta é **rua** (buraco, posto, escola, enchente, "pedido atendido", requerimento
  com número e bairro). Perfil de influenciador, de opinião nacional ou só de agenda pessoal fica de fora. **Anote o
  motivo de quem sai** (no lote 1, o de 50 não foi anotado e a leva seguinte vai ter de reler).
- A bio completa (link de site) não vem no embed: confira no celular antes de abordar.

## 3. A checagem de site (a mesma ideia do automotivo, com nomes de pessoa)

1. **Os nomes** (`politicos/variantes.py pol.json dns.json`; o `pol.json` sai do `politicos/pol-json.py`, com os
   apelidos acrescentados à mão): o nome de urna, o nome civil (primeiro e último nome,
   primeiro e segundo, os dois últimos), o @ do Instagram, cada um com `vereador`/`vereadora`/`ver`/`dep`/`deputado`/
   `deputada` na frente, `oficial`/`ofc`/`vereador` no fim e com a cidade (`marilia`, `sbo`...). Em `.com.br` e `.com`
   todos; os principais também em mais 13 terminações (`.net`, `.org`, `.site`, `.online`, `.me`, `.blog.br`...). Lote 1:
   234 a 466 nomes por político. O DNS diz quais existem (SERVFAIL conta como "existe, conferir").
2. **Quem é o dono** de cada um que existe:
   - `.com.br`: `ferramentas/prospeccao/sites/rdap.sh` (registro.br: em nome de quem, desde quando, o contato técnico);
     uma consulta a cada 12 s, e 30 s de espera se recusar;
   - `.com`: `https://rdap.verisign.com/com/v1/domain/<domínio>`; `.online` e `.site`: `https://rdap.radix.host/domain/<domínio>`
     (muitos não mostram o dono).
3. **O que abre:** `politicos/casar.py` baixa cada página e procura o nome e a cidade do político; `sites/abrir-lote.mjs`
   abre no navegador o que o curl não leu; `sites/http80.py` tenta de novo por `http://`.
4. **O que a checagem já ensinou:**
   - Muito político **compra o domínio e não faz o site** (Caio Ferraz, Victor Forte, João do Social): é o melhor gancho.
   - Site de campanha continua no ar depois da eleição pedindo voto (Esther Moraes): é "site ruim", não "sem site".
   - Homônimo é comum (outro Lucas Novak artista plástico, um site de notícias "Helder Moura" na Paraíba): só vale o que
     o registro.br põe em nome dele ou o que a página mostra dele.

## 4. Notícias e risco

Para cada finalista, uma busca na web pelo nome de urna e pela cidade, e outra com `investigação`, `Ministério Público`,
`preso`, `nepotismo`. Fica de fora quem tem investigação, notícia policial ou ação do MP na família (lote 1: João Coelho,
deputado eleito no Pará; um vereador com investigação do MP). O parentesco sozinho não tira ninguém (o Mateuzinho é irmão
do vice-prefeito), mas tem de estar escrito na ficha.

## 5. Os dados do mandato (para a demo)

- **Proposituras:** o sistema da Câmara de cada cidade (SIAVE, SisCam ou outro; em Itapevi, `itapevi.siscam.com.br`)
  lista as indicações, os requerimentos e os projetos de cada vereador, com número, data e situação. É de lá que sai o
  "mandato em números" e o número de cada pedido atendido.
- **Pedidos atendidos:** os posts "pedido atendido" com rua, bairro e data (ver a demo do Mateuzinho, `dados/pedidos.json`).
- **Contato do gabinete:** o site da Câmara (vereadores → gabinete) ou o Diário Oficial da Câmara. Telefone que não for
  oficial não entra na ficha.

## 6. Escolher e registrar

- Ordem: o mais parecido com o Mateuzinho primeiro (rua no Instagram, pedido com número, domínio comprado sem site).
- Cada escolhido vira ficha em `leads/` (modelo em `../_modelos/lead.md`, mais os campos `cargo` e `partido`); quem foi
  olhado e não entrou vai para o `investigados.md`, com o motivo.
- O CSV do corte vai para `dados/<data>-tse-vereadores-jovens.csv` (e o dos deputados, `<data>-tse-deputados-jovens.csv`;
  `politicos/csv-lote.py` monta os dois), **sem e-mail, sem data de nascimento e sem nome civil**.
- O relatório da leva vai para `lotes/`. Rode `python3 -I ferramentas/prospeccao/indice.py` e escreva a leva no histórico
  do `README.md` do ramo.
