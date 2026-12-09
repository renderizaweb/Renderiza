# Prospecção por ramo

Aqui fica **quem a Renderiza já pesquisou como lead**, separado por ramo (automotivo, políticos...): quem é, a prova de
cada coisa que afirmamos (o site, os anúncios, o Instagram), por que é lead e o que fazer depois. A pasta existe para
que, daqui a um mês ou numa sessão nova do Claude, o trabalho continue de onde parou, sem refazer a pesquisa e sem
depender da memória de ninguém.

**O painel continua sendo o lugar do andamento comercial** (mandou, respondeu, fechou). Esta pasta guarda a pesquisa e
o contexto. Quando um lead vai para o painel, a ficha dele registra quando e com que `id`, e dali em diante o funil é
no painel.

## Os ramos

<!-- indice-ramos:inicio -->
| Ramo | Ref | Potenciais | Reserva | No painel | Descartados | Próximo ref livre | Atualizado |
|---|---|---|---|---|---|---|---|
| [automotivo](automotivo/README.md) | AUT | 10 | 7 | 0 | 0 | AUT-018 | 2026-12-08 |
| [politicos](politicos/README.md) | POL | 10 | 6 | 0 | 0 | POL-017 | 2026-12-08 |
<!-- indice-ramos:fim -->

A tabela acima é gerada pelo `ferramentas/prospeccao/indice.py` a partir das fichas: não edite à mão.

**Ramos de antes desta seção** (continuam onde estão; todos já trabalhados no painel): óticas e odonto
(`CONTEXTO.md`), eventos (`docs/nichos/eventos.md`) e fotografia (`docs/nichos/fotografos.md` e os lotes em
`docs/nichos/fotografos-loteN.md`). Se um deles voltar a ter leva nova, a leva pode nascer aqui, num ramo novo.

## Como está organizado

```
prospeccao/
  README.md              este guia: as regras e o índice dos ramos
  _modelos/              para copiar: a ficha de lead, o relatório de lote e o README de um ramo novo
  <ramo>/
    README.md            a tese do ramo (o case, o perfil, a oferta, a régua), o estado, o índice dos leads e o histórico
    mundo.md             o mundo do cliente: o dia a dia, o dinheiro, os sistemas, os concorrentes e o que isso muda
                         para a Renderiza (leia antes de abordar, de fazer a demo ou de mexer na oferta)
    metodo.md            como pesquisar e conferir, passo a passo, com os comandos
    demo.md              como tem que ser a demo desse ramo
    investigados.md      quem já foi olhado e não virou ficha (descartados e finalistas que não entraram), com o motivo
    leads/               uma ficha por lead: <ref>-<id>.md (ex.: aut-001-priante-autos.md)
    lotes/               o relatório de cada leva, como foi entregue: <aaaa-mm-dd>-lote-NN.md
    dados/               as listas da varredura (CSV): quem já foi lido, para a próxima leva não repetir
```

Os scripts ficam em `ferramentas/prospeccao/`: `sites/` (a checagem de site, para qualquer ramo), `automotivo/` e
`politicos/` (a varredura de cada ramo) e `indice.py` (as tabelas e a conferência das fichas).

## As regras

1. **Cada lead tem duas identificações.**
   - `ref`: o número dele no ramo (`AUT-001`, `POL-001`). Nunca muda e nunca é reusado, nem quando o lead é descartado.
     É o que se usa na conversa ("o AUT-003").
   - `id`: o nome que ele terá no painel, na pasta da demo (`demos/<id>`), no vídeo e no flyer. Minúsculas e hífen
     (`priante-autos`, `vereador-guilherme-burcao`), a mesma regra do painel (`docs/como-trabalhamos.md`, 4.4).
2. **Status** (no topo da ficha):
   - `potencial`: pesquisado e na lista principal;
   - `reserva`: pesquisado, entra se abrir vaga ou se a pendência for resolvida;
   - `no_painel`: cadastrado no painel (dali em diante o andamento é lá);
   - `descartado`: saiu, com o motivo.

   Ficha não se apaga: muda o status e o histórico diz por quê.
3. **Toda afirmação tem prova e data.**
   - "Não tem site" diz quantos domínios foram testados e o que existe.
   - Anúncio tem link. Post tem data.
   - O que não deu para conferir fica escrito como "não conferi".

   A lição que originou esta regra: no lote 1 de revendas, a Eurocar foi dada como sem site, e o site existia num
   domínio que o teste não olhou (`automotivo/lotes/2026-12-08-lote-01.md`, seção 0).
4. **Datas.**
   - `criado` e `atualizado` no topo da ficha (aaaa-mm-dd).
   - O histórico no fim da ficha, uma linha por acontecimento, com a data.
   - Revisitou um lead depois de semanas? Confira de novo o que muda rápido (site, Instagram, anúncios) e escreva no
     histórico o que mudou.
5. **Dados pessoais:** só o que é público e do negócio (Google, Instagram, TSE, registro de domínio). Nada de CPF,
   endereço de casa, e-mail ou telefone pessoal, e nada de nome de terceiro que não tem a ver com o lead (ex.: o dono de
   um domínio parecido).
6. **Depois de mexer em qualquer ficha**, rode `python3 -I ferramentas/prospeccao/indice.py`. Ele refaz as tabelas
   deste README e do README do ramo. Antes do commit, rode também `python3 -I ferramentas/prospeccao/indice.py --conferir`:
   ele acusa campo faltando, status errado, ref repetido ou tabela desatualizada.

## Como continuar (sessão nova)

1. **Leia** este README e o README do ramo. Para trabalhar um lead, leia a ficha dele e o relatório do lote de onde ele
   veio.
2. **Voltar a um lead:**
   - confira de novo o site, o Instagram e os anúncios (a ficha diz como foi feito da primeira vez);
   - atualize `atualizado` e escreva no histórico o que mudou.
3. **Leva nova:**
   - siga o `metodo.md` do ramo e pule quem já está em `dados/` e em `investigados.md`;
   - a ficha de cada lead novo sai de `_modelos/lead.md`, com o próximo ref livre (a tabela acima mostra qual);
   - o relatório da leva sai de `_modelos/lote.md`, em `lotes/`;
   - quem foi olhado e não entrou vai para `investigados.md` e para o CSV da leva em `dados/`;
   - escreva a leva no histórico do README do ramo.
4. **Levar ao painel**, quando for decidido trabalhar o lead:
   - os campos do painel saem da ficha (`id`, `nome` → `empresa`, `cidade`, `instagram`, `telefone`/`whatsapp`,
     `site_atual`; o "Por que" e o "Conferir" vão em `observacoes`);
   - o cadastro é feito com `node ferramentas/demo/painel-lead.mjs inserir <arq.json>`;
   - na ficha, mude o `status` para `no_painel` e o `painel` para a data e o código, e escreva no histórico.
5. **Ramo novo:**
   - copie `_modelos/ramo.md` para `<ramo>/README.md`;
   - escolha um prefixo de 3 letras para o ref;
   - crie as pastas `leads/`, `lotes/` e `dados/`.

## Histórico

- **2026-12-08:** seção criada para guardar os leads pesquisados e o contexto fora da memória das sessões. Entraram os ramos automotivo (lote 1: 10 potenciais e 7 de reserva) e políticos (lote 1: 10 potenciais e 6 de
  reserva). Os relatórios do lote 1 saíram de `docs/nichos/` e foram para `lotes/`.
