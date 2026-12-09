# Automotivo: como tem que ser a demo

O modelo é a do Ricardo Motors (`demos/ricardo-motors/`; a `ficha.md` de lá conta como foi feita). Ainda **não há
gerador** de demo de revenda: a do Ricardo foi feita à mão. Este documento diz o que a demo precisa ter e o que falta
para fazer várias.

## O que a demo do Ricardo tem (e a da revenda nova também precisa ter)

- **Cara de loja de carro**, no padrão dos portais (Webmotors, Porsche Finder): topo escuro com um carro em destaque; a
  capa com um texto curto e uma vitrine de 4 carros com foto grande (no celular, a foto limpa no topo e o texto embaixo).
- **O estoque logo abaixo**: um card por carro, com as fotos deslizando com o dedo, o nome, o ano, a km e o preço; os
  filtros.
- **Uma página por carro**: a galeria (até 8 fotos), a caixa de preço e o **WhatsApp com o carro na mensagem**.
- **Quem é a loja**: a foto do dono ou da equipe (do Instagram), os serviços (no celular, numa faixa que desliza) e
  onde atende. O Ricardo é consultor e a demo só diz "Atendimento em São Paulo"; **a revenda com loja precisa do
  endereço e do mapa**, que o modelo não tem.
- **O contador de visitas** (`exemplos/visitas.js`): cada carro aberto conta como clique e a página do carro tem tempo e
  cliques. No painel, aparece no lead dono do `link_demo`.
- **Junto da demo:** o painel de exemplo do Estoque (`painel.html`, protótipo em que o dono mexe e vê o site mudar; o que
  ele muda fica só no navegador dele) e o vídeo `/gravacao/ricardo-motors-estoque.mp4`, que mostra como ele mesmo
  atualiza o estoque. O vídeo serve para todas as revendas: o carro que entra no estoque é um exemplo.

## O material de cada revenda

- **As fotos dos carros:** os originais, no maior tamanho, sem ampliar. No Ricardo vieram do servidor da Webmotors; nas
  revendas do lote 1, vêm da página da loja na Mobiauto, Usadosbr, NaPista ou CarroSP (o link está na ficha) e dos
  carrosséis do Instagram (`ferramentas/ig-post.py`).
  - PW Automóveis (AUT-005): muitos posts são arte com texto; use as fotos dos portais.
  - Dashem Auto (AUT-009): as fotos já são padronizadas (o mesmo showroom branco); é a demo mais fácil de ficar bonita.
  - Paganini (AUT-003): consultoria, quase sem portal; o estoque sai dos posts "ADQUIRIDO" e dos carros à venda.
- **De 8 a 15 carros**, com preço, ano e km tirados do anúncio ou da legenda. **Escreva a data do estoque** na ficha da
  demo ("estoque de dd/mm/aaaa"): carro vendido depois disso ainda aparece, e isso tem de ser conferido antes de mandar.
- **O WhatsApp:** o número da loja no Google (na ficha), com o carro na mensagem. O link da bio (`wa.me/message/...`)
  abre sem a mensagem pronta: no Ricardo, foi o que ficou pendente.
- **O texto:** as mesmas regras das outras demos. Cada frase é da loja ou é fato ("Desde 2005", "Cautelar aprovada", "entrega
  em Araraquara"). Nada de "o melhor", "incrível", "o carro dos seus sonhos".

## O gancho de cada uma

A demo mostra a coisa concreta que vimos nela (está no "Como abordar" de cada ficha): o domínio registrado e parado
(Priante, Paganini), o site do Google que não abre (DM Concept, BH Minas), o site das legendas que não existe (Toretto).
Para quem nunca teve site: o estoque que já está nos portais e a nota no Google.

## O que falta decidir ou fazer antes de montar em série

1. **Um gerador.** A página do Ricardo é um arquivo feito à mão. Para 10 revendas, vale um gerador no padrão dos outros
   nichos (`ferramentas/demo/gerar-vereador.py`, `gerar-portfolio.py`): um `demos/<id>/demo.json` com a loja e os carros,
   e o modelo HTML tirado da página do Ricardo. **Não existe ainda.** Fazer as 3 primeiras à mão também serve, mas cada
   uma leva horas.
2. **A faixa da oferta.** A demo do Ricardo não tem a faixa da Renderiza (ele veio por indicação e a demo foi direto pelo
   WhatsApp). Para lead frio, as demos de fotografia levam a oferta e a validade (o bloco `renderiza` do `demo.json`) e
   as de eventos levaram a faixa do `site/ofertas.mjs`. Decidir qual das duas a revenda usa, com o valor do
   `README.md` do ramo.
3. **O painel do Estoque na demo:** o `painel.html` do Ricardo é dele (os 15 carros dele). Para cada revenda, uma cópia
   com os carros dela, ou só o vídeo. O Estoque de verdade está no ar com o Ricardo desde 26/11/2026 (`README.md` do
   ramo, "A oferta"). Na demo, vale mostrar o "Trazer do anúncio": o carro entra colando o anúncio da Webmotors.
4. **A autorização do Ricardo** para mostrar o site dele no ar como case (o "Como abordar" do lote 1 já pede isso).

## Antes de mandar (conferência)

- O estoque bate com o portal no dia (preço e carros vendidos).
- O telefone, o endereço e o nome batem com o Google.
- O WhatsApp abre com o carro na mensagem.
- A demo passa no `node ferramentas/demo/validar.mjs <caminho absoluto da página> <pasta de capturas>`, como a do Ricardo.
- O link no ar abre no celular, e cada carro abre a página dele.
