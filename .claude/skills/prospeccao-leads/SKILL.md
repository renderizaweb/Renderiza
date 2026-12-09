---
name: prospeccao-leads
description: Onde estão e como continuar os leads que a Renderiza pesquisou por ramo (automotivo, no perfil do Ricardo Motors; políticos, no do vereador Mateuzinho Silva) — as fichas com ref e id, a prova de cada afirmação, o método de pesquisa com os scripts, a demo de cada ramo, quem já foi investigado e ficou de fora, e as regras para registrar uma leva nova sem repetir a pesquisa. Use sempre que a tarefa envolver procurar, conferir, priorizar, abordar ou atualizar leads de um ramo, uma leva ou lote novo de prospecção, revendas de carro, vereadores ou deputados.
---

# Prospecção por ramo

Tudo o que foi pesquisado está no repositório, não na memória de uma sessão. Antes de qualquer pesquisa:

1. Leia `prospeccao/README.md`: as regras (ref e id de cada lead, status, prova com data, dados pessoais, histórico,
   quando o lead vai para o painel) e o índice dos ramos.
2. Leia o `README.md` do ramo (`prospeccao/automotivo/` ou `prospeccao/politicos/`): o case, a régua, o estado, os
   leads e os próximos passos. Depois, conforme a tarefa:
   - `mundo.md`: o mundo do cliente. Na revenda, o dia a dia, de onde vem o dinheiro (margem, retorno, consignação), os
     sistemas, o Renave e os blindados. No gabinete, o que é indicação, requerimento e ofício, a equipe, os sistemas da
     Câmara e da Prefeitura e os concorrentes (Gabinete Online e outros, com preço). **Leia antes de abordar, de fazer
     a demo ou de mexer na oferta**, e acrescente o que aprender com fonte e data, em vez de pesquisar de novo;
   - `metodo.md`: como pesquisar e conferir, com os comandos (os scripts estão em `ferramentas/prospeccao/<ramo>/` e
     `ferramentas/prospeccao/sites/`, cada pasta com o seu README);
   - `demo.md`: como tem que ser a demo do ramo e o que falta para fazer em série;
   - `investigados.md`: quem já foi olhado e ficou de fora, com o motivo, e o que o último lote não chegou a olhar;
   - `leads/<ref>-<id>.md`: a ficha de cada lead (a prova, o que conferir, como abordar, o histórico);
   - `lotes/`: o relatório de cada leva, como foi entregue;
   - `dados/`: os CSVs da varredura (quem já foi lido; pule pelo `fid` ou pelo `sq`).

## Regras que não mudam

- **Toda afirmação tem prova e data.** O que não deu para conferir fica escrito como "não conferido". Lead com site
  funcionando não é lead (o erro que já aconteceu: a checagem olhou um domínio só; o `metodo.md` do automotivo tem os
  5 testes).
- **Dados pessoais:** só os públicos ou da empresa. Nada de CPF, e-mail, endereço ou telefone pessoal, nem nome de
  terceiros sem ligação com o lead. Os arquivos do TSE nunca entram no repositório.
- **Não contorne bloqueio** (Webmotors, OLX, Cloudflare, o perfil completo do Instagram): fica "não conferido" e se
  confere no celular.
- **Pesquisa bruta fica fora do git** (a scratchpad da sessão); no repositório entram as fichas, o relatório do lote e
  o CSV.
- **Painel:** só cadastrar o lead quando for decidido trabalhar com ele; dali em diante o andamento é no painel.

## Ao terminar uma leva ou mexer numa ficha

- Ficha nova com o próximo `ref` livre (o `prospeccao/README.md` mostra), a partir de `prospeccao/_modelos/lead.md`;
  ficha não se apaga, muda o status. Cada mudança ganha uma linha datada no histórico, e o `atualizado` acompanha.
- Quem foi olhado e não entrou vai para o `investigados.md`, com o motivo. Anote sempre: no lote 1, o motivo de 50
  políticos e de 19 revendas finalistas não foi anotado, e eles vão ter de ser relidos.
- O relatório da leva vai para `lotes/<aaaa-mm-dd>-lote-NN.md` e o CSV para `dados/`.
- Rode `python3 -I ferramentas/prospeccao/indice.py` (refaz as tabelas) e, antes do commit,
  `python3 -I ferramentas/prospeccao/indice.py --conferir` (tem de dar "Tudo certo").
