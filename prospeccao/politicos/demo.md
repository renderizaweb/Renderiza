# Políticos: como tem que ser a demo

O modelo é a demo do Mateuzinho Silva (`demos/vereador-mateuzinho-silva/`). A `ficha.md` de lá conta como foi feita,
com a fonte de cada texto, número e foto. Ela sai de um gerador (`ferramentas/demo/gerar-vereador.py`), mas **o modelo
da página ainda é só dele**: o `ferramentas/demo/modelos/vereador.html` tem o nome dele escrito 25 vezes e Itapevi 23
vezes, e nenhum texto vem do `demo.json` (o gerador aceita `{{dado:…}}`, mas o modelo não usa). Antes da segunda demo é
preciso resolver isso (a última seção).

## O que a demo do Mateuzinho tem (e a do próximo também precisa ter)

A página do mandato, no celular primeiro, com a voz dele e só o que ele já mostra (a base está na seção 5 de
`docs/nichos/vereadores.md`; o que a versão 2 tem, na `ficha.md` da demo):

1. **Capa:** três fotos reais que passam como stories (no gabinete, na rua e na sessão), o nome, a cidade, o fato
   público (os votos e a posição) e o botão **"Enviar um pedido do meu bairro"** já na primeira tela.
2. **O mandato em números:** indicações, requerimentos, projetos aprovados e moções, contados no sistema de
   proposituras da Câmara, com a fonte e a data da consulta.
3. **Rua por rua:** as indicações reunidas por pedido, com busca por rua e filtro por bairro. Cada cartão tem o número
   da indicação, a data, a situação e o protocolo da Prefeitura.
4. **Pedido do bairro:** o formulário (tipo, bairro, rua, descrição, foto, nome, WhatsApp e aceite da LGPD) gera um
   número e uma linha do tempo; o "acompanhe" mostra um pedido de verdade. Na demo nada é enviado, e a página avisa.
5. **Projetos, linha do tempo, fotos pelos bairros, quem é e o gabinete** (dia de atendimento, mapa da Câmara,
   Instagram).
6. **O contador de visitas**, como nas outras demos: os botões do pedido têm `data-rz-alvo` (`pedido-topo`,
   `pedido-capa`, `pedido-barra`, `pedido-enviado`), e o painel mostra se ele testou o formulário.
7. **Junto da demo:** o vídeo do conceito (`gravacoes/vereador-mateuzinho-silva-proposta.mp4`, o "Gabinete Aberto").
   Ele é do Mateuzinho: para outro político, um vídeo novo no mesmo formato.

**Preço: nenhum na demo.** A proposta vem depois, em página própria (`propostas/`), como no Mateuzinho.

## O que nunca entra

- **Pedido de voto, número de urna, "candidato" e material de campanha** (Lei 9.504/97, art. 36-A: fora da campanha, a
  página pode mostrar o mandato, sem pedir voto). Isso inclui foto de convenção e arte com o número.
- **"Ouvidoria":** é o nome do canal oficial da Câmara. Use "Pedido do bairro" ou "Fale com o gabinete".
- **Projeto vetado ou arquivado e pauta ideológica:** a demo é para o morador comum. Ele decide depois se entram.
- **Família e grupo político:** a demo do Mateuzinho não cita o irmão vice-prefeito nem o grupo do prefeito. Vale para
  todos (no Caio Ferraz, por exemplo, a unidade de saúde com o nome do tio entra como obra, sem o parentesco).
- **Foto de morador** que não está no Instagram dele, depoimento inventado e qualquer dado de morador.
- **Arte com texto, print e foto de outra conta** (as mesmas regras das fotos das outras demos).

## O material de cada político

- **Fotos:** do Instagram dele, pelo embed público (`ferramentas/ig-post.py` baixa o carrossel inteiro no maior
  tamanho). As melhores: ele na rua com morador, no gabinete atendendo, na tribuna. Na nuvem com lista de hosts, o
  download precisa de `www.instagram.com` e `scontent.cdninstagram.com` (e `drive.google.com` e
  `drive.usercontent.google.com`, se a pasta vier do Drive).
- **Os pedidos:** os posts "pedido atendido" (rua, bairro, data, número do requerimento) e as indicações no sistema da
  Câmara. Cada ficha cita os posts que já vimos.
- **Os números:** o sistema de proposituras da Câmara da cidade (SisCam, SAPL, SIAVE ou outro; em Itapevi,
  `itapevi.siscam.com.br`). **Ainda não procurei o de cada lead**: é o primeiro passo da demo. Não há leitor salvo: o
  `proposituras.json` do Mateuzinho (685 proposituras) foi lido na sessão da demo.
- **O deputado (João do Social)** só toma posse em 01/02/2027: ainda não tem propositura. A demo dele mostra a causa
  (os atingidos de Brumadinho, as 7 cidades onde foi o mais votado) e o portal de casos por cidade, e o "mandato em
  números" entra vazio, para começar na posse.

## O gancho de cada um (o detalhe está na ficha)

| Ref | Gancho |
|---|---|
| POL-001 Burcão | "PEDIDO ATENDIDO" e "6 MESES DE COBRANÇA" já no Instagram: o portal conta os dias de cada pedido |
| POL-002 Caio Ferraz | o domínio `caioferrazr.com.br`, em nome dele desde 2024, nunca teve site |
| POL-003 Victor Forte | o `victorforte.com.br`, em nome dele, estacionado desde agosto de 2026 |
| POL-004 João do Social | a posse em 01/02/2027 e o domínio `joaosantosdosocial.com.br` já comprado |
| POL-005 Lucas Novak | o mesmo partido do Mateuzinho (o case vale como referência) e obras com prazo ("entrega em janeiro de 2027") |
| POL-006 Heldinho Moura | requerimento com o nome do lugar (a praça do CEMEC, em Vera Cruz) |
| POL-007 Murilinho do Povo | ele já fala em "chamado": o portal é o "Caminhos do Povo" com protocolo |
| POL-008 Raphael Gustavo | bairro, obra e resultado no mesmo post (o Silvestre) e o instituto dele |
| POL-009 João Victor Gasparini | o mais fraco em pedido de bairro: a demo precisa do sistema da Câmara para ter conteúdo |
| POL-010 Esther Moraes | o site da campanha ainda no ar pedindo voto; as enchentes pedem canal com foto e local |

## O que falta decidir ou fazer antes de montar em série

1. **O modelo para vários:** passar para o `demo.json` (`dados`) o que hoje está escrito no HTML (nome, cidade, cargo,
   cores, textos da capa, do gabinete e do "quem é") e conferir que a demo do Mateuzinho sai igual. É uma mudança em
   `ferramentas/demo/`: fazer como tarefa própria. O atalho para um ou dois é uma cópia do modelo por político (o
   gerador lê `"modelo"` do `demo.json`: `"modelo": "vereador-<id>"` usa `modelos/vereador-<id>.html`); para dez, não.
2. **Os dados da Câmara:** um leitor para o sistema de cada Câmara (ou ler à mão), gravando no mesmo formato do
   `proposituras.json` do Mateuzinho (tipo, número, data, situação, assunto, protocolo da Prefeitura).
3. **O vídeo:** um por político, ou um vídeo do conceito sem nome, que sirva para todos.
4. **A autorização do Mateuzinho** para citar o caso dele na conversa com os outros (sobretudo com o Lucas Novak,
   POL-005, que é do PL como ele).

## Antes de mandar (conferência)

- Cada número tem fonte e data na `ficha.md` da demo (como na do Mateuzinho), e nenhum foi arredondado para cima.
- Nada de voto, urna, "candidato" ou campanha; nada de "Ouvidoria"; nenhum preço.
- `node ferramentas/demo/validar.mjs <caminho absoluto da página> <capturas>` e as capturas olhadas no celular e no
  computador.
- Abrir o link no ar marcado como equipe (`localStorage` `renderiza:equipe` = `"1"`), senão a visita conta como dele.
- Atualizar a ficha do lead (`atualizado`, uma linha no histórico) e, se for cadastrado, o campo `painel`.
