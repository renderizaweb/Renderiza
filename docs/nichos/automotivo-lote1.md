# Automotivo: lote 1, revendas no perfil do Ricardo Motors (08/12/2026, refeito)

Pedido do Kaue (08/12/2026): achar **10 revendas com o mesmo apreço por um site que o Ricardo Motors** (RM Consult
Car), que adora o site e o painel dele, para usar o Ricardo como case. Sem concorrente direto dele (o Ricardo fica em
São Paulo, capital). O perfil: anuncia muito (Webmotors), não é grande demais nem pequena demais, um site faz sentido
para ela e ela tem vontade de pagar por ele. **Revenda que já tem site funcionando não serve.**

O case: `demos/ricardo-motors/` (o site, o painel com o Estoque e o vídeo) e `propostas/ricardo-motors.html`. O termo
dele (`termos/clientes/ricardo-motors.json`): site por R$ 399, painel opcional por R$ 49/mês (Meu site e Estoque).

## 0. O que mudou nesta versão

A primeira versão (mesmo dia) punha a **Eurocar Multimarcas em 1º, e ela tem site**: `eurocarmultimarcas.com`
("Eurocar - A Melhor Seleção de Importados", com a seleção de carros e o telefone da loja). O teste tinha olhado só o
`eurocarmultimarcas.com.br` que o Google mostra, que não responde. Outros furos do teste antigo, todos corrigidos aqui:

1. **Só um domínio por loja** (o do Google ou o `.com.br` do nome). Agora são **41 a 56 nomes por loja** (o nome, o
   nome + veiculos/multimarcas/motors/autos/cidade, o @ do Instagram), em `.com.br`, `.com`, `.net`, `.net.br` e
   `.auto.br`.
2. **DNS com falha contado como "site caiu".** Agora domínio com falha no DNS é aberto mesmo assim, e todo `.com.br`
   que existe é conferido no registro.br (de quem é, desde quando).
3. **Site que só responde com `www.`** não era testado. Agora é.
4. **Redirecionamento por `http://`** que o navegador do teste não seguia. Agora é aberto de novo por `http`.
5. **Página que responde mas só mostra conteúdo com JavaScript** era dada como lida. Agora toda página é aberta num
   navegador de verdade e comparada com o telefone, a rua e o nome da loja.

As 10 abaixo passaram por tudo isso: **nenhuma tem site funcionando**. A Eurocar e as outras que saíram estão na seção 6.

## 1. O que a varredura mostrou

**Quase toda revenda média já tem site.** Das 959 revendas abertas que li no Google Maps, **823 (86%) têm domínio
próprio**. Dos 819 sites testados, uns 330 são de sistemas de gestão de revenda (Revenda Mais 165, AutoCerto 139, Altimus
23) e 80 são WordPress. Esses sistemas cobram mensalidade e, em geral, mandam o estoque para a Webmotors e a OLX.

Por isso **o lead certo não é só "quem não tem site"**: é quem tem o sinal do Ricardo:
1. **comprou o domínio e o site nunca abriu, ou abriu e caiu** (pagou e ficou sem);
2. **ou nunca teve site e vende pelo Instagram e pelos portais**, com estoque bom e loja com cara própria.

## 2. A régua

| Critério | Por quê |
|---|---|
| Fora da Grande SP | não concorre com o Ricardo; o case dele pode ser mostrado |
| Revenda ou consultoria de carros (não concessionária de marca, não rede) | o perfil do Ricardo |
| 25+ avaliações no Google, nota 4,5+ | nem pequena demais; cliente satisfeito |
| **Nenhum site próprio funcionando** (conferido pelos 5 testes da seção 0) | o que vamos vender |
| Instagram ativo (post nos últimos 45 dias), com estoque e loja de verdade | material para a demo e sinal de que investe na imagem |
| Anúncio em portal conferido na página da loja (nome, cidade e telefone batendo) | quem anuncia sabe o valor de uma vitrine |

## 3. Como achei e como conferi

1. **Google Maps:** 63 buscas em 21 cidades fora da capital → 3.090 lugares → **959 revendas abertas** uma a uma.
2. **Filtro:** fora da Grande SP, 25+ avaliações, nota 4,5+, sem site funcionando no Google → 155 → **72 com Instagram
   ativo** → **39 finalistas**.
3. **Site, à prova de erro (os 39):** 2.077 nomes de domínio consultados no DNS; 434 existem; cada um aberto no
   navegador (com e sem `www.`, por `https` e por `http`), mais de 580 aberturas; os `.com.br` no registro.br. Cada
   página comparada com o telefone, a rua e o nome da loja.
4. **Anúncios:** a página da loja na Mobiauto, Usadosbr, NaPista e CarroSP, conferindo o nome, a cidade e o telefone.
   Duas lojas com o mesmo nome em outra cidade (uma "Jhonny Car" no Rio, uma "Junior Veículos" em Maceió) foram
   descartadas.

**O que não deu para conferir por robô (conferir no celular, 2 minutos por loja):**
- **Webmotors e OLX:** bloqueiam leitura automática (desafio anti-robô). Não contornei. O iCarros está com os
  classificados desligados ("Desativamos temporariamente a busca de classificados").
- **O link da bio do Instagram:** a leitura do perfil completo foi bloqueada nesta sessão; li o embed público
  (seguidores, posts e as 6 últimas legendas). **Antes de mandar, abrir a bio de cada uma**: se tiver link de site
  próprio, ela sai.

## 4. As 10

Ordem: o sinal mais forte de que quer um site primeiro. Instagram lido em 08/12/2026. "Nomes testados" é quantos
domínios possíveis consultei; "existem" é quantos estão registrados, e de quem são.

### 1. Priante Autos · São José dos Campos (SP)
- **Google:** Av. Cassiopeia, 500, Jardim Satélite · (12) 3937-5239 · 46 avaliações, nota 5,0. O site no Google é o
  Instagram.
- **Instagram:** [@priante.autos](https://www.instagram.com/priante.autos/), 3,4 mil seguidores, 542 posts.
- **Site:** não tem, e **registrou o domínio `prianteautos.com.br` em 02/12/2026** (registro.br: Priante Monteiro
  Comércio de Veículos Ltda., contato técnico Tomáz Venicio Priante). O domínio ainda não aponta para nada. Dos 46 nomes
  testados, os outros 2 que existem (`priante.com.br` e `priante.com`) estão à venda.
- **Anúncios:** [Usadosbr](https://www.usadosbr.com/revenda/priante-autos-sao-jose-dos-campos-sp/carros), 31 carros,
  até R$ 379.900; [Mobiauto](https://www.mobiauto.com.br/comprar/estoque/priante-autos-43479), 16 carros.
- **Estoque:** de popular a Mercedes-Benz, com preço na legenda (Spin Activ 2016, R$ 57.900; Up! Pepper 2019).
- **Por que:** comprou o domínio há 6 dias: está decidindo o site agora. Anuncia em portal e tem carro caro, como o
  Ricardo.
- **Cuidado:** alguém pode já estar fazendo o site. É a primeira a abordar, logo.

### 2. DM Concept Cars · Piracicaba (SP)
- **Google:** R. Dr. Alvim, 1317, São Dimas · (19) 99348-3006 · 40 avaliações, nota 4,9.
- **Instagram:** [@dmconceptcars](https://www.instagram.com/dmconceptcars/), 13 mil seguidores, 468 posts.
- **Site:** não tem. **O site que o Google mostra, `dmconceptcars.com.br`, acabou**: não existe no DNS e o registro.br
  não mostra mais dono nem datas. Dos 54 nomes testados, existem 3: `dmconcept.com.br` (registrado em 2022 por Débora de
  Oliveira Martelli Menin; não achei ligação com a loja; não abre, erro 503), `dmconcept.com` e `dmconcept.net`
  (estacionados).
- **Anúncios:** [CarroSP](https://carrosp.com.br/piracicaba-sp/dm-concept-cars/), "parceiro desde 2025": BMW 320i M
  Sport 2024 (R$ 298.990), Jeep Commander 2025 (R$ 225.000), Compass 2025, Nivus 2023, Renegade 2020.
- **Estoque no Instagram:** Porsche 718 Cayman GTS 2024, RAM 2500 Laramie 2023, Fastback Abarth 2026, Jetta GLI 2023;
  legendas "For Sale" com "Cautelar Aprovada".
- **Por que:** estoque premium e marca própria; já teve site e ele acabou.
- **Conferir:** se o `dmconcept.com.br` é da família do dono (pode ser um site antigo dele).

### 3. Paganini Consultoria Automotiva · Belo Horizonte (MG)
- **Google:** R. Nelson Soares de Faria, 235, Cidade Nova · (31) 97173-0358 · 83 avaliações, nota 5,0. Categoria
  "Serviço de inspeção de veículos". O site no Google é o Instagram.
- **Instagram:** [@paganiniconsultoria](https://www.instagram.com/paganiniconsultoria/), 16,7 mil seguidores, 686 posts.
- **Site:** não tem, e **o dono tem dois domínios parados**: `paganiniconsultoria.com.br` (registrado em 02/07/2024 por
  Guilherme Paganini Silveira; abre "Não encontrado (404)"; é o domínio do e-mail dele, que aparece como chave Pix
  numa legenda) e
  `paganiniautomotiva.com.br` (registrado em 11/07/2024 por ele; não aponta para nada). Os outros 8 dos 56 nomes
  testados são de outros (Mitsubishi Paganini Motors, Paganini Corretora de Seguros, um domínio à venda).
- **O que faz:** consultoria de compra ("ADQUIRIDO · Consultoria de compra Paganini") e carros à venda (Jeep Commander
  Overland 2025, Fox Highline 2018); encontro de carros antigos (PPC Club) e campanha solidária.
- **Anúncios:** não achei em portal: vende pela consultoria e pelo Instagram.
- **Por que:** é o modelo do Ricardo (consultor, não pátio). Pagou por dois domínios em 2024 e nenhum virou site.

### 4. Toretto Multimarcas · Belo Horizonte (MG)
- **Google:** R. São Jerônimo, 345, Sagrada Família · (31) 98103-2020 · 140 avaliações, nota 4,9. O site no Google é o
  Instagram.
- **Instagram:** [@multimarcastoretto](https://www.instagram.com/multimarcastoretto/), 12,3 mil seguidores, 777 posts.
- **Site:** não tem, mas **as legendas mandam o cliente para um**: "Acesse nosso site e conheça nosso estoque:
  www.torettomultimarcas.com.br" (posts de novembro). **Esse domínio nem está registrado** (registro.br). Dos 56 nomes
  testados, existem 9, nenhum com site dele (pisos em SP, uma loja na Espanha, domínios à venda). `torettomotors.com.br`
  (2022, Natacha Elias Colombo), `torettocars.com` e `torettoautos.com` (registrados no mesmo dia, 05/02/2026) não têm
  site e não sei de quem são.
- **Anúncios:** [Usadosbr](https://www.usadosbr.com/revenda/toretto-multimarcas-belo-horizonte-mg/carros/mg/belo-horizonte),
  12 carros, com o WhatsApp da loja.
- **Estoque:** médio, com laudo (Nissan Sentra Unique 2016, R$ 64.900).
- **Por que:** ele já anuncia um site que não existe: quem clica não acha nada.

### 5. PW Automóveis · Serra (ES)
- **Google:** Av. José Moreira Martins Rato, 506, De Fátima · (27) 98116-1744 · 141 avaliações, nota 5,0. O site no
  Google é o Instagram.
- **Instagram:** [@pw_automoveis](https://www.instagram.com/pw_automoveis/), 6,4 mil seguidores, 1.321 posts
  ("Carros e Motocicletas 0km e Seminovos ES").
- **Site:** não tem. Dos 41 nomes testados, existem 14, todos de outros (PWCar Veículos no RS, Grupo PW em SP, PW
  Internet em Vila Velha, Prime Work Consultoria).
- **Anúncios:** é a que mais anuncia da lista: [NaPista](https://napista.com.br/busca/carro/vendedor-pw_automoveis_1122373),
  31 ofertas (de motos a BMW X1 M Sport, R$ 338.880); [Mobiauto](https://www.mobiauto.com.br/comprar/estoque/pw-automoveis-75227),
  25 carros. Endereço e telefone batem.
- **Loja:** carros e motos 0 km e seminovos ("Chegaram 3 seminovos hoje": Sandero Stepway 2020, R$ 56.880; HB20 2024,
  R$ 69.880; HR-V EX, R$ 89.880); posts sobre garantia do seminovo.
- **Por que:** anuncia muito e já escreve conteúdo (garantia, confiança). O site junta tudo num lugar que é dela.
- **Cuidado:** muitos posts são arte com texto: na demo, usar as fotos dos portais.

### 6. Global Multimarcas · Uberlândia (MG)
- **Google:** R. Porto Alegre, 288, Brasil · (34) 99900-2487 · 150 avaliações, nota 5,0. No Google, o Instagram e o
  WhatsApp.
- **Instagram:** [@globalmultimarcasudi](https://www.instagram.com/globalmultimarcasudi/), 8 mil seguidores, 153 posts.
- **Site:** não tem. Dos 54 nomes testados, existem 27, nenhum dela (Global Motors e Global Seminovos em Curitiba, Auto
  Shopping Global, peças, elevadores). `globaludi.com.br` é de outra empresa (Global Express Assistência Técnica).
  `globalmultimarcas.com` foi registrado em 19/02/2025 na Hostinger e está estacionado; o dono não aparece: pode ser
  dela (perguntar).
- **Anúncios:** [Mobiauto](https://www.mobiauto.com.br/comprar/estoque/global-multimarcas-96746), 24 carros, com o
  WhatsApp da loja.
- **Loja:** feirões (o Super Feirão Santander, com mais de 10 lojas e 500 carros, 27 a 29/11; outro no estacionamento
  do Parque do Sabiá), showroom com a marca na parede.
- **Por que:** investe para aparecer e não tem para onde mandar o cliente depois do feirão.
- **Cuidado:** fica na mesma cidade da DUE (reserva).

### 7. Jhonny Schiavo Multimarcas · Bauru (SP)
- **Google:** Av. Nossa Sra. de Fátima, 9-33, Jardim América · (14) 99107-2230 · 114 avaliações, nota 5,0. O site no
  Google é o Instagram.
- **Instagram:** [@jhonnyschiavo.multimarcas](https://www.instagram.com/jhonnyschiavo.multimarcas/), 2,5 mil
  seguidores, 446 posts.
- **Site:** não tem. **Nenhum dos 42 nomes testados existe** (nem `jhonnyschiavo.com.br` nem
  `jhonnyschiavomultimarcas.com.br`, conferidos no registro.br).
- **Anúncios:** CarroSP, 0 km e seminovos, com o endereço da loja: Chery Tiggo 8 Pro 2027 (R$ 196.900), VW Nivus 2026
  (R$ 119.900), Jeep Renegade 2024 (R$ 105.900), T-Cross 2021 (R$ 92.900). Exemplo:
  [Tiggo 8 Pro](https://www.carrosp.com.br/comprar/suv/chery/tiggo-8-pro/1.6-16v-4p-flex-tgdi-automatico/2027/7630915/).
- **Loja:** a marca é o nome dele; entrega para outras cidades ("diretamente para Araraquara"); 0 km (BYD Song Pro
  2027, Nivus 2027); showroom com o logo.
- **Por que:** marca pessoal, nota 5,0 e venda para fora da cidade: o site é a vitrine para quem não conhece a loja.

### 8. TS Car Veículos · Londrina (PR)
- **Google:** Av. Luigi Amorese, 5600, Jardim Leonor · (43) 3327-4293 · **204 avaliações, nota 5,0**. O site no Google é
  o Instagram.
- **Instagram:** [@tscarveiculos](https://www.instagram.com/tscarveiculos/), 23 mil seguidores, 681 posts. "Desde 2005".
- **Site:** não tem. Dos 51 nomes testados, existem 17, todos de outros (TS Multimarcas em Guarapuava, TS Auto em
  Cachoeirinha, TS Car acessórios, um portal chinês, domínios à venda). `tscarveiculos.com.br` não está registrado.
- **Anúncios:** loja cadastrada no [NaPista](https://napista.com.br/busca/carro/vendedor-ts_car_veiculos_1096184) (sem
  carro anunciado hoje) e perfil na OLX. No Instagram, todo post tem preço (Civic LXR 2014, R$ 70.900; Saveiro Extreme
  2025, R$ 103.900).
- **Por que:** 20 anos de loja, nota máxima com 204 avaliações e 23 mil seguidores, tudo dentro do Instagram.
- **Conferir:** se anuncia na Webmotors.

### 9. Dashem Auto · Rio de Janeiro (RJ)
- **Google:** R. Gonzaga Bastos, 226, Tijuca · (21) 3734-0759 · 160 avaliações, nota 5,0. O site no Google é o
  Instagram.
- **Instagram:** [@dashem_auto](https://www.instagram.com/dashem_auto/), 3,8 mil seguidores, 665 posts.
- **Site:** não tem. Dos 46 nomes testados, só existe `dashem.com`, de outro dono desde 1999. `dashemauto.com.br` não
  está registrado.
- **Anúncios:** loja cadastrada no [NaPista](https://napista.com.br/busca/carro/vendedor-dashem_auto_1096610) (sem carro
  anunciado hoje; lá o endereço é outro, R. Barão de Mesquita, 739, Andaraí) e perfil na OLX.
- **Estoque:** seminovos de único dono e km baixa (Tiggo 8 Pro 2025/2026, Renegade Trailhawk 2023, BYD Seal 2025, Onix
  RS 2023), todos fotografados no mesmo showroom branco.
- **Por que:** as fotos padronizadas já são um site pronto; nota 5,0 com 160 avaliações.
- **Conferir:** se mudou de endereço e se anuncia na Webmotors.

### 10. BH Minas Veículos · Contagem (MG)
- **Google:** Av. Tito Fulgêncio, 224, Jardim Industrial · (31) 3040-6000 · **217 avaliações**, nota 4,7.
- **Instagram:** [@bhminasveiculos](https://www.instagram.com/bhminasveiculos/), 5,4 mil seguidores, 995 posts.
- **Site:** não tem. **O site que o Google mostra, `bhminasveiculos.com`, não existe mais**, e `bhminasveiculos.com.br`
  nem está registrado. Os 2 parecidos que existem são de outros (`bhminas.com.br`, da Data Plus desde 2006; `bhminas.com`,
  uma corretora de seguros).
- **Anúncios:** loja cadastrada na [Mobiauto](https://www.mobiauto.com.br/comprar/estoque/bh-minas-veiculos-33532) (sem
  carro hoje) e perfil na OLX ("BH Minas Veículos Ltda").
- **Loja:** volume (217 avaliações, quase mil posts), equipe de vendas que aparece (a Gisele no WhatsApp), entrega com
  laço.
- **Por que:** já pagou por um site e ele caiu; a equipe precisa de um link com o estoque para mandar.

**Três das dez são da região de BH** (Paganini, Toretto, BH Minas): abordar uma de cada vez e não citar uma para a
outra. A Paganini é consultoria; as outras duas são revendas.

## 5. Reserva

| Loja | Cidade | Dados | Por que ficou na reserva |
|---|---|---|---|
| Barbosa Multimarcas | Belo Horizonte (MG) | 115 avaliações, nota 4,8; 62 mil seguidores; [NaPista](https://napista.com.br/busca/carro/vendedor-barbosa_multimarcas_ltda_51070190) com 29 ofertas | os dois `barbosamultimarcas` são de outras lojas (Curitiba e Matão), mas `barbosaconsultoria.com.br` (registrado em 2025 por Rafael Barbosa) está atrás de um bloqueio anti-robô e não deu para ver de quem é. Se não for dela, entra no lugar da BH Minas |
| Junior Veículos | Vitória (ES) | 88 avaliações, nota 4,8; 8,7 mil seguidores; dono que aparece | sem site, mas não achei anúncio em portal que seja dela com certeza (as "Junior Veículos" da Mobiauto e da Usadosbr são de Maceió e Jataí); mesma região da PW |
| Moreto Multimarcas | São José dos Campos (SP) | 69 avaliações, nota 4,9; Mobiauto e NaPista | mesma cidade da Priante; Instagram com 37 posts e estoque popular |
| DUE Consultoria de Veículos | Uberlândia (MG) | 476 avaliações, nota 4,9; consultoria, como o Ricardo | o Instagram não abriu para leitura; grande para o perfil; mesma cidade da Global |
| HRB Consultoria Automotiva | São José do Rio Preto (SP) | 59 avaliações, nota 5,0; consultoria | pequena (1,3 mil seguidores) |
| Ustulin Multimarcas | Campo Grande (MS) | 46 avaliações; 30 mil seguidores | estoque popular; o Google aponta um Linktree |
| Costa Azul Veículos | Balneário Camboriú (SC) | 158 avaliações, nota 4,8 | Instagram com 19 posts (`costaazulveiculos.com.br` é de outra loja, em Salvador) |

## 6. Saíram, e por quê

**Têm site:**
- **Eurocar Multimarcas** (Piracicaba): `eurocarmultimarcas.com` no ar. Era a nº 1 da primeira versão (seção 0).
- Bavell (Bauru), Carmax (Santos), Grillo (Piracicaba), Veículos Diniz (São José dos Campos), NTF (Campinas), Gigante
  (Uberlândia), Mult Car e Prime Veículos (Bauru): o Google não mostrava o site, mas ele existe.

**Já contrataram um sistema de revenda:**
- **Rocha Veículos** (Serra, ES): `rochaveiculoses.com.br` foi registrado em 04/02/2026 por Rocha Vendas de Veículos
  Ltda. com a AutoCerto (sistema que faz o site e manda o estoque para os portais) como contato técnico. O site ainda não
  abre, mas a troca é mais difícil. (O `rochaveiculos.com`, com estoque no ar, é de outra Rocha, de DDD 33, em MG.)

**Ficaram de fora por dúvida:**
- **Legado** (Porto Alegre): o domínio dela existe e não deu para fechar se o site está no ar.
- **Macedo** (Florianópolis): o Instagram não é dela com certeza, e o `macedoveiculos.com.br` é de outra loja, do
  interior de SP, que fechou em 2023.

## 7. Como abordar

1. **A demo pronta, no modelo do Ricardo:** o site com os carros dele (as fotos do Instagram ou dos portais), a página
   de cada carro e o WhatsApp com o carro na mensagem, mais o vídeo do Estoque (`/gravacao/ricardo-motors-estoque.mp4`)
   mostrando como ele mesmo atualiza.
2. **O gancho é o que vimos nele:** "você registrou o prianteautos.com.br semana passada" (Priante), "o site do seu
   Google não abre" (DM Concept, BH Minas), "os seus dois domínios estão sem site" (Paganini), "o link das suas
   legendas não abre" (Toretto). Para as que nunca tiveram: o estoque nos portais e a nota no Google.
3. **O case do Ricardo:** um consultor de São Paulo, com carro premium, que tem o site e atualiza o estoque pelo painel.
   Com a autorização dele, o link do site no ar.
4. **Quem atende:** o WhatsApp do Google é quase sempre do dono ou do vendedor. Nas lojas com nome de pessoa (Jhonny
   Schiavo, Paganini), deve ser o dono.
5. **O que perguntar:** quantos carros tem no estoque, em que portais anuncia e quanto paga, e se quer atualizar o site
   sozinho (o painel) ou mandar para nós.

## 8. Próximo passo

Antes de mandar: abrir no celular a bio do Instagram e a loja na Webmotors de cada uma (2 minutos). Depois, cadastrar as
10 no painel (A trabalhar) e montar as demos das 3 primeiras (Priante, DM Concept e Paganini) no modelo do Ricardo. A
Priante primeiro: o domínio é de 02/12.

## Fontes

- Google Maps: as listas e a página de cada lugar, 08/12/2026.
- Domínios: DNS (dns.google), abertos no Chromium (com e sem `www.`, `https` e `http`) e o registro.br
  (rdap.registro.br), 08/12/2026. Domínios `.com`: rdap.verisign.com.
- Instagram: o embed público de cada perfil (seguidores, posts, 6 últimas legendas e fotos), 08/12/2026.
- Portais (páginas das lojas, 08/12/2026): Mobiauto, Usadosbr, NaPista e CarroSP (os links estão em cada loja).
  CarroSP: [revendas de Piracicaba](https://carrosp.com.br/revendas/piracicaba-sp/).
