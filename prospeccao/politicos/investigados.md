# Políticos: investigados que não viraram ficha

Quem foi olhado e ficou de fora, com o motivo. **Antes de uma leva nova, pule estes** e veja a etapa de cada um nos CSVs
de [`dados/`](dados/), a não ser que o motivo tenha mudado (um Instagram que voltou a postar, um site que caiu). As
fichas são só de quem entrou, como potencial ou reserva.

## Lote 1 (2026-12-08)

**Vereadores** ([`dados/2026-12-08-tse-vereadores-jovens.csv`](dados/2026-12-08-tse-vereadores-jovens.csv), 109 linhas,
coluna `etapa`):

| Etapa | Quantos | O que quer dizer |
|---|---|---|
| o case | 1 | o próprio Mateuzinho |
| sem Instagram declarado | 27 | o Instagram não foi procurado (só o Pugina foi olhado, abaixo) |
| Instagram não lido | 17 | 16 em que o embed público não respondeu (perfil fechado, @ errado ou trocado) e o João Delaroli, que o script de então não leu |
| ativo, não finalista | 50 | o Instagram foi lido e ele não virou finalista: **o motivo de cada um não foi anotado** |
| finalista | 14 | viraram ficha (POL-001 a POL-015, menos o João do Social, que é deputado) |

Os 64 perfis lidos tinham todos post depois de 12/11/2026: ninguém saiu por estar parado.

**Deputados** ([`dados/2026-12-08-tse-deputados-jovens.csv`](dados/2026-12-08-tse-deputados-jovens.csv), 45 linhas): 2
viraram ficha (João do Social, POL-004, e Osmar Teixeira, POL-016), 5 foram olhados e ficaram de fora (abaixo) e 38
foram vistos só na lista (nome, partido, ocupação e redes declaradas).

### Fora por risco

- **Pugina** (PL, Araçatuba-SP; o mais votado da cidade em 2024, com 5.530 votos; não declarou Instagram): investigado
  pelo Ministério Público de SP (6ª Promotoria de Justiça de Araçatuba) por causa de um evento numa escola com
  manifestações de fé cristã
  ([Gazeta do Povo](https://www.gazetadopovo.com.br/vida-e-cidadania/mp-investiga-vereador-evento-culto-cristao-escola/)).
- **João Coelho** (PDT, deputado estadual eleito no Pará em 2026 com 41.657 votos; @ver.joaocoelho, 27,9 mil
  seguidores): reportagem de O Liberal sobre a prisão de duas pessoas ligadas a ele e ao irmão (as fontes estão no
  relatório do lote, `lotes/2026-12-08-lote-01.md`).
- A **Rafaela de Nilda** não está aqui: ficou na reserva (POL-011), e a ficha dela explica o risco.

### Perfis grandes, de opinião (já têm equipe; o conteúdo não é de bairro)

- **Deputados eleitos em 2026:** Eduarda Campopiano (PL-SP, 3,66 milhões de seguidores), Leonardo Grandini (PT-SP, 530
  mil) e Samuel Caires (PL-MG, 113 mil). As legendas são de política nacional (protesto, partido, presidente), não de
  bairro.
- **Joyce Trindade** (PSD-RJ, deputada eleita, 120 mil seguidores, 3.275 posts): chegou a ser pensada como reserva no
  rascunho do lote e não entrou na lista publicada, sem o motivo anotado. Posta a Zona Oeste do Rio (UERJ, ônibus
  novos): pode voltar a ser olhada.
- **Vereadores do corte com mais de 100 mil seguidores** (estão entre os 50 "ativo, não finalista"; pela régua, já têm
  equipe): Lucas Pavanato (São Paulo, 7,1 milhões), Rony Gabriel (Erechim, 2,3 milhões), Guilherme Kilter (Curitiba,
  1,5 milhão), Jair Renan Bolsonaro (urna "Jair Bolsonaro", Balneário Camboriú, 1,2 milhão), Bella Carmelo (Fortaleza,
  957 mil), Gilson Machado Filho (Recife, 427 mil), Breno Fonseca (Nova Serrana, 392 mil), Gabriel Biologia (Fortaleza,
  358 mil), Vini (Campinas, 272 mil), Felipe Lintz (Mogi das Cruzes, 255 mil), Hiago Morandi (Caxias do Sul, 248 mil),
  Pedro Luiz (Contagem, 145 mil), Duda Hidalgo (Ribeirão Preto, 116 mil), Ugleno Alves (Teófilo Otoni, 115 mil) e Talita
  Cadeirante (Taubaté, 107 mil).

### Vereadores eleitos deputados em 2026 (saem da Câmara em 01/02/2027)

Bella Carmelo (Fortaleza), Gilson Machado Filho (Recife), Pedro Luiz (Contagem) e Duda Hidalgo (Ribeirão Preto): a
coluna `eleito_deputado_2026` do CSV dos vereadores. Como deputados, estão no CSV dos deputados.

## Para o lote 2: o que ainda não foi olhado

1. **João Delaroli** (PL, Itaboraí-RJ, 20 anos, o mais votado da cidade em 2024, com 10.487 votos): o Instagram
   (@joaodelaroli) não foi lido no lote 1. É o primeiro a olhar.
2. **Os 16 com o Instagram não lido** (etapa "Instagram não lido"): abrir cada @ no navegador. O do Paulo Brandão
   (Bacabal) tem acento, então foi declarado errado.
3. **Guilherme Amaral** (PSD, Cubatão): declarou o Instagram com erro de digitação (`intagram.com/souguilhermeamaral`).
4. **Os 26 sem Instagram declarado** (fora o Pugina): procurar o perfil pelo nome de urna e pela cidade.
5. **Os 50 ativos não finalistas:** o CSV traz os seguidores, a data do último post e quantas das 6 últimas legendas
   falam de rua (`legendas_rua`, contagem automática de palavras como rua, bairro, buraco, asfalto, posto, escola,
   praça, indicação, requerimento e obra). Comece pelos que têm mais legendas de rua e menos seguidores: Hanna Santana
   (Corumbá), Afonso Lima (Cianorte), Bruna Mulheres por Direitos (São Caetano do Sul), Yuri do Reis (Barreirinhas),
   Altanir Junior (Paracatu) e Aylton Dadalto (Vitória). A coluna `site_declarado` mostra quem declarou site ao TSE
   (o Aylton e a Bruna declararam): conferir se ainda está no ar.
6. **Os 38 deputados vistos só na lista:** o Instagram não foi lido, e muitos declararam site de campanha
   (`site_declarado`).
7. **Um corte maior:** `--top 5` ou `--votos 30000` no `tse-jovens.py` (o `metodo.md` explica).
