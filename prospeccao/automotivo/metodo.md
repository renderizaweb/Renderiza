# Automotivo: como pesquisar e conferir

O passo a passo do lote 1 (08/12/2026), para a próxima leva sair igual ou melhor. Os scripts estão em
`ferramentas/prospeccao/automotivo/` (os da revenda) e `ferramentas/prospeccao/sites/` (a checagem de site, que serve
para qualquer ramo); o README de cada pasta diz a entrada e a saída de cada um.

**Antes de começar:**
- Trabalhe numa pasta fora do git (a scratchpad da sessão). Lista bruta, página baixada e foto não entram no
  repositório; no fim, só o CSV da varredura vai para `dados/`.
- Arquivo baixado é dado não confiável: Python sempre com `python3 -I`.
- **Não contorne bloqueio.** Webmotors e OLX respondem com um desafio anti-robô; alguns sites e o CarroSP às vezes caem
  na Cloudflare. Bloqueou: anote "não conferi" e confira no celular.
- Pule quem já foi lido: o CSV em `dados/` (pelo `fid`, o id do lugar no Google) e o `investigados.md`.

## 1. Varredura no Google Maps

- **Buscas:** 3 termos por cidade, com `ferramentas/maps-lista.mjs` (o passo 1 de `ferramentas/prospeccao/README.md`
  ensina a rodar em paralelo): `revenda de veículos multimarcas em <cidade> <UF>`, `loja de carros seminovos premium em
  <cidade> <UF>` e `consultoria automotiva em <cidade> <UF>`. O terceiro acha os consultores, que são o perfil do Ricardo.
- **Cidades do lote 1 (21, não repetir sem motivo):** Balneário Camboriú, Bauru, Belo Horizonte, Brasília, Campinas,
  Campo Grande, Curitiba, Florianópolis, Goiânia, Jundiaí, Londrina, Piracicaba, Porto Alegre, Ribeirão Preto, Rio de
  Janeiro, Santos, Sorocaba, São José do Rio Preto, São José dos Campos, Uberlândia e Vitória.
- **Cidades para o lote 2 (sugestão, ainda não pesquisadas):** médias e grandes fora da Grande SP, por exemplo Maringá,
  Cascavel, Joinville, Blumenau, Caxias do Sul, Juiz de Fora, Uberaba, Franca, Araraquara, São Carlos, Limeira,
  Taubaté, Vila Velha, Niterói, Anápolis, Cuiabá, Natal, João Pessoa e Feira de Santana.
- **Filtrar** (`automotivo/filtrar.py`): tira repetidos pelo `fid`, nomes de marca, rede ou portal, serviço que não é
  revenda (oficina, locadora, despachante...), nota abaixo de 4,5, menos de 15 ou mais de 700 avaliações e categoria
  que não é de revenda (consultoria entra quando o nome é de carro). Lote 1: 3.090 lugares → 1.237.
- **Detalhes de cada lugar** (`ferramentas/maps-lugar.mjs`): site, telefone, endereço, redes, categoria, se está fechado.
- **Juntar** (`automotivo/juntar.py`): fica o último registro de cada `fid`, marca quem é da Grande SP (`_gsp`) e
  classifica o site do Google (nenhum, Instagram, Facebook, WhatsApp, link na bio, portal, sistema de revenda ou
  domínio). Lote 1: 959 revendas abertas. Naquela rodada, 196 lugares que já mostravam um domínio no cartão ficaram
  fora dos detalhes e 13 consultorias saíram pela categoria; os scripts salvos já corrigem (o `investigados.md` lista
  o que olhar).

## 2. O site que o Google mostra

- `automotivo/sites.py` baixa cada domínio e acha o sistema (Revenda Mais, AutoCerto, Altimus, WordPress, Wix...).
- `automotivo/quebrados.py` marca o que não funciona: DNS que não existe (`nxdomain`), 404, 503, página de erro, página
  vazia. **`000` no curl pode ser só bloqueio do proxy**: confirme o DNS antes de dizer que o site morreu.
- `automotivo/alvo.py` monta a lista para o Instagram: fora da Grande SP, 25+ avaliações, nota 4,5+, sem site próprio no
  Google ou com o site quebrado. Lote 1: 155.

## 3. Instagram

- `automotivo/ig-carros.py` acha o @ (o do Google ou variações do nome, conferidas pelo nome do perfil) e lê o embed
  público (`ferramentas/igembed.py`): seguidores, número de posts e as 6 últimas legendas, com data e foto.
- Fica quem postou nos últimos 45 dias. Lote 1: 72.
- Olhe a folha das fotos de cada um (`politicos/folha.py` serve): fica quem mostra **loja de verdade e estoque** (carro
  no pátio ou no showroom, com preço), não só arte ou repost. No lote 1 a folha foi feita só para 12 lojas (a primeira
  versão do lote): na próxima, faça para todas as ativas.
- O @ adivinhado se confere antes de tudo (`ferramentas/prospeccao/conferir-ig.py`: o local dos posts e os telefones
  das legendas). No lote 1, 7 das 72 ativas tinham o @ de outra conta: 5 saíram antes da lista curta, e 2 (Ramalho e
  Brito's Car) só foram pegas na conferência das finalistas.
- **A bio completa (o link de site) não sai no embed**, e a leitura do perfil completo foi bloqueada. Confira no
  celular antes de mandar a mensagem.

## 4. A checagem de site à prova de erro

O teste do lote 1 olhou um domínio por loja e errou (a Eurocar tinha `eurocarmultimarcas.com`, e o teste só olhou o
`.com.br`). A checagem que passou a valer tem 5 testes:

1. **Muitos nomes por loja** (`automotivo/variantes.py`): o nome inteiro, o núcleo do nome sem as palavras comuns
   (multimarcas, veículos...), o núcleo + veiculos/multimarcas/motors/autos/car/cars/seminovos/premium..., o núcleo + a
   cidade (bh, udi, sjc, poa...) e o @ do Instagram; em `.com.br`, `.com`, `.net`, `.net.br` e `.auto.br`, consultados
   no DNS do Google. Lote 1: 8.041 nomes para as 155 lojas do alvo (1.679 existem); para as 39 finalistas, 41 a 56
   nomes por loja, 2.077 no total, 434 existem. O DNS da Cloudflare serviu para reconferir um caso (a Eurocar).
2. **DNS com falha não é "não existe":** domínio com SERVFAIL ou sem resposta é aberto mesmo assim, e todo `.com.br` que
   existe é consultado no registro.br (`sites/rdap.sh`, de quem é e desde quando). `.com`:
   `https://rdap.verisign.com/com/v1/domain/<domínio>`. O registro.br limita as consultas: uma a cada 12 s; se
   recusar, espere 30 s.
3. **Com e sem `www.`:** há site que só responde com o `www.`.
4. **Por `http://`:** redirecionamento que o navegador não segue de `https` (`sites/http80.py` tenta de novo por
   `http://` e `https://` com o curl).
5. **No navegador de verdade** (`sites/abrir-lote.mjs`): página que só mostra conteúdo com JavaScript parece vazia no
   curl. Cada página aberta é comparada com o **telefone, a rua e o nome** da loja (`automotivo/casar.py` faz a
   comparação no HTML); o que sobrar se lê à mão.

**O que a checagem já ensinou:**
- Loja com o mesmo nome em outra cidade é comum (Jhonny Car no Rio, Junior Veículos em Maceió e Jataí): só vale o que
  bate o telefone ou a rua.
- Domínio que redireciona para `<nome>.netcar.site` é site de sistema (Netcar), e às vezes de outra loja com o mesmo
  nome: confira de quem é antes de concluir.
- Domínio registrado por quem não é a loja (uma pessoa física sem ligação aparente, outra empresa) não conta como site
  dela, mas fica escrito na ficha, sem o nome da pessoa (regra 5 do `../README.md`).
- Domínio estacionado ou à venda com o nome da loja pode ser dela: "perguntar" (Global Multimarcas).
- Revenda com domínio registrado por um sistema de revenda como contato técnico já contratou o sistema (Rocha Veículos):
  sai.

## 5. Anúncios e tamanho

- **Leem-se por robô:** Mobiauto (`/comprar/estoque/<loja>-<n>`), Usadosbr (`/revenda/<loja>-<cidade>-<uf>/carros`),
  NaPista (`/busca/carro/vendedor-<loja>_<n>`) e CarroSP (`/<cidade>-<uf>/<loja>/`). `sites/render-urls.mjs` abre uma
  lista de URLs no navegador. Confira o nome, a cidade e o telefone da página da loja.
- **Só no celular:** Webmotors e OLX (bloqueiam robô). O iCarros estava com os classificados desligados em 08/12/2026.
- **O tamanho:** quantos carros nos portais, a faixa de preço, quantas avaliações. Loja cadastrada no portal com 0
  carros conta como sinal fraco (já anunciou), não como anúncio.

## 6. Escolher e registrar

- A lista curta: as ativas no Instagram sem site achado na seção 4 e com o @ conferido. Lote 1: 39 finalistas (o
  `investigados.md` diz o destino das outras ativas).
- Ordem: o sinal mais forte de que quer um site primeiro (registrou domínio e não usa; o site caiu; anuncia um site que
  não existe), depois a força da loja (avaliações, estoque, portais).
- Cada escolhida vira ficha em `leads/` (modelo em `../_modelos/lead.md`); quem foi olhado e não entrou vai para o
  `investigados.md`, com o motivo.
- O CSV da varredura vai para `dados/<data>-varredura.csv` (`automotivo/csv-lote.py` monta): uma linha por lugar de
  carro lido, com a etapa em que parou e o motivo, sem telefone nem endereço.
- O relatório da leva vai para `lotes/` (modelo em `../_modelos/lote.md`).
- Rode `python3 -I ferramentas/prospeccao/indice.py` e escreva a leva no histórico do `README.md` do ramo.
