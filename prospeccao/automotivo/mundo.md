# Automotivo: o mundo da revenda (o dia a dia do Ricardo)

> Pesquisa de 09/12/2026 (pedido do mesmo dia: "entrar na persona" do dono da revenda, entender o dia a dia, o
> sistema, a comissão e de onde vêm os clientes). Complementa o [`README.md`](README.md) do ramo (a tese, a régua e os
> leads) e não repete o que está lá. Cada número tem fonte e data na última seção; o que não deu para confirmar está
> escrito **a confirmar**. Continue daqui: acrescente o que aprender, com a data, em vez de pesquisar de novo.

## Em 1 minuto

- **O dono da revenda pequena faz tudo:** compra, avalia, prepara, anuncia, atende no WhatsApp, financia e cuida da
  papelada. O dia gira em torno do celular.
- **O dinheiro vem de quatro lugares:** a margem do carro, o **retorno** que o banco paga à loja no financiamento, a
  **comissão** da venda consignada e a consultoria. O vendedor, quando há, ganha sobre a "sobra", o lucro da loja na
  venda.
- **O cliente chega pelo portal, pelo Instagram e pelo WhatsApp:** 90% pesquisam na internet antes de ir à loja, e 68%
  esperam resposta em até 12 horas. Quem demora a responder perde o cliente.
- **Os sistemas de revenda custam de R$ 319 (só a nota fiscal) a R$ 1.297 por mês.** Eles cuidam do estoque, da
  publicação nos portais, da nota fiscal, do CRM e do Renave. Quem não assina um trabalha com o painel de cada portal,
  o WhatsApp e, ao que tudo indica, a planilha.
- **A obrigação nova:** desde 28/09/2026, o **Renave** vale para a revenda de usados. Cada entrada e saída de carro vai
  para o sistema do governo, com nota fiscal e a autorização de transferência digital, por uma integradora paga. Deixar
  de registrar dá a multa de infração gravíssima.
- **O nicho do Ricardo cresce:** foram 42.800 blindagens em 2025 (+24,6%), e São Paulo concentra a maior parte.
- **Para a Renderiza:** não somos sistema de revenda. Somos a **vitrine com a cara da loja** e o **Estoque que o dono
  atualiza do celular**, com o WhatsApp de cada carro e os carros mais vistos. Está no ar com o Ricardo desde
  26/11/2026. Nota fiscal, Renave e integração com os portais ficam fora da promessa.

## 1. Quem é

- **O Ricardo (o case):** Ricardo Neves, da Ricardo Motors (RM Consult Car). É consultor de carros premium e blindados
  em São Paulo e atende sem loja aberta: a demo diz só "Atendimento em São Paulo". Anuncia na Webmotors, de onde
  saíram os 15 carros da demo, 8 deles blindados. Usa celular e computador. Em 24/11/2026 contratou o site e o painel
  com Meu site e Estoque (`docs/entregas/ricardo-motors.md`).
- **As revendas do lote 1** (fora da Grande SP):
  - multimarcas de uma loja só, com 40 a 217 avaliações no Google e até uns 30 carros nos portais;
  - Instagram ativo e nenhum site (o [`README.md`](README.md)).
- **O tamanho do mercado:**
  - em 2025, 18.508.929 veículos usados trocaram de dono, recorde da série. O número inclui motos e trocas entre
    empresas;
  - o tíquete médio foi de R$ 90.892 (Fenauto);
  - a Fenauto diz representar cerca de 48 mil revendas (AutoData, fev/2026). É o número da entidade, não um censo.

## 2. O dia a dia

### O caminho do carro, da compra à entrega

| Etapa | O que o dono faz | Com o quê |
|---|---|---|
| 1. Comprar | pega o carro do cliente na troca, compra de particular, arremata em leilão ou compra de outra loja (o "repasse") | a FIPE como referência: é o preço médio de venda ao consumidor, não o piso de compra (a própria Fipe diz isso); a consulta de débitos e restrições |
| 2. Dar entrada | emite a nota fiscal de compra, assina a autorização de transferência digital (ATPV-e) e registra a entrada no Renave | a integradora do Renave ou o sistema de revenda |
| 3. Preparar | mecânica, estética, vistoria cautelar | o laudo; os sistemas vendem a vistoria como complemento (Revenda Mais: R$ 200) |
| 4. Anunciar | fotos, ficha, preço; publica nos portais e no Instagram | o integrador do sistema, ou portal por portal |
| 5. Vender | responde, mostra o carro, deixa testar, avalia a troca, simula o financiamento em vários bancos, faz o contrato | o simulador (a Autoconf usa a Credere; a Boom tem o MultiBanco, com mais de 15 bancos) |
| 6. Dar saída | emite a nota fiscal de saída com a ATPV-e assinada e registra a saída no Renave; o comprador transfere no Detran | o Renave |
| 7. Pós-venda | o cliente tem 90 dias para reclamar de defeito, por ser bem durável (Código de Defesa do Consumidor, art. 26, II; no defeito oculto, o prazo conta de quando ele aparece), mais a garantia que a loja oferecer | — |

- **Venda consignada:** o carro de outra pessoa fica na loja para venda, sem trocar de dono. O prazo comum nos modelos
  de contrato é de 30 dias; sem venda, o carro volta sem comissão. Desde o Renave, o contrato é eletrônico e assinado
  pelos dois, e a loja responde pelas multas de trânsito do período (Res. Contran 1.026/2026, art. 20). Se a loja
  falir, o carro consignado não entra na massa falida (art. 21).
- **O giro:** o carro parado custa caro. Nas concessionárias, o seminovo fica em média de 36 a 41 dias no pátio
  (Megadealer/Auto Avaliar). Para a revenda pequena não há número.

### O caminho do cliente, do anúncio à entrega

1. Vê o carro no portal, no Instagram ou no Google. Segundo a Fenabrave, 90% pesquisam na internet antes de visitar
   uma loja.
2. Chama no WhatsApp ou no chat do portal. Num estudo da OLX, 68% esperam resposta em até 12 horas.
3. Pergunta preço, quilometragem, laudo, se a loja aceita troca e se financia.
4. Visita a loja e faz o test drive.
5. Recebe a proposta: a avaliação do carro dele e a simulação de financiamento. Só um blog de sistema lista 14 bancos e
   financeiras que trabalham com loja (Autoconf).
6. Tem a ficha aprovada, assina o contrato, recebe o carro e faz a transferência.

**Onde a revenda pequena perde venda:**

- a resposta que demora;
- o anúncio incompleto, que, nas palavras de um guia do setor, "atrai quem tem dúvida, não quem tem intenção";
- o carro parado no pátio;
- a papelada.

## 3. De onde vem o dinheiro

| Fonte | Como funciona | Números | Confiança |
|---|---|---|---|
| Margem do carro | compra abaixo, prepara e vende | concessionárias: margem bruta de 10% a 11% no seminovo e giro de 36 a 41 dias | boa para concessionária; não há número para a revenda pequena |
| Retorno do financiamento | o banco paga à loja uma comissão por financiamento fechado, embutida nas parcelas. A loja recebe a ficha como correspondente do banco (Res. CMN 4.935/2021, que trocou a 3.954/2011 em 01/02/2022) | de 1,2% a 6% do financiado | **a confirmar**: uma monografia só (UFSC), antiga |
| Consignação | comissão sobre a venda do carro de terceiro | nenhum percentual fixado em lei: é negociado. O contrato de comissão do Código Civil (arts. 693 a 709) é a base usada | boa |
| Consultoria (car hunter) | cobra para achar, avaliar ou negociar o carro do cliente | car hunter de R$ 600 a R$ 1.500; uma visita de avaliação a R$ 100 (consultor de Curitiba) | indício: duas reportagens |
| Comissão do vendedor | sobre a "sobra", o lucro da loja na venda, e não sobre o preço | vagas anunciadas de 3% (sobre a venda, com fixo) a 8% a 15% (PJ) | indício: anúncios avulsos |

O Ricardo se apresenta como consultor (RM Consult Car). Ele deve misturar estoque próprio, consignado e consultoria, mas
isso é **a confirmar** com ele (seção 8, pergunta 1).

## 4. O sistema e a planilha

Os sistemas de revenda lidos em 09/12/2026, pelos preços das próprias páginas:

| Sistema | Preço por mês | O que faz |
|---|---|---|
| Revenda Mais | R$ 600 + adesão; complementos: nota fiscal R$ 400, CRM com WhatsApp R$ 500, assinatura eletrônica R$ 100, vistoria R$ 200 | estoque, publicação em mais de 20 portais, site, contratos, financeiro; Renave como serviço adicional, sem preço |
| Boom Sistemas | Emissor Fiscal R$ 319; Essencial R$ 689 (já com o site); Premium R$ 878 | estoque, nota fiscal, publicação em mais de 30 plataformas, CRM com leads de mais de 50 portais, Renave, simulador de vários bancos (à parte) |
| Autoconf | a partir de R$ 399 (Plus), R$ 499 (Pro), R$ 899 (Premium) e R$ 1.199 (Agente de IA); mais a implantação, sem valor publicado | site e integrador, estoque, CRM, nota fiscal e Renave (no Pro, por integradoras parceiras), simulador da Credere em todos |
| AutoSDR | Starter R$ 387; Professional R$ 777; Enterprise R$ 1.297; sem fidelidade | atendimento com IA no WhatsApp e no Instagram, publicação em até 6 portais, catálogo público; não é sistema de estoque completo |
| AutoCerto e Altimus | não abriram (403 e 503) | — |

- **Quem assina:** dos 819 sites de revendas testados no lote 1, uns 330 são desses sistemas (Revenda Mais 165,
  AutoCerto 139, Altimus 23). A loja que já assina sai da lista ([`README.md`](README.md)).
- **Quem não assina** usa o painel de lojista de cada portal, o WhatsApp Business e, ao que tudo indica, a planilha.
  Nenhuma fonte dá números sobre a planilha; **a confirmar** com o Ricardo.
- **Os portais:** Webmotors, OLX, iCarros, SóCarrão, Mobiauto, NaPista, Mercado Livre e Facebook Marketplace (os que
  os sistemas integram).
  - A Webmotors tem para pessoa física os planos Economic, Plus e Premium, com preço por região. Um relato de jul/2026
    no Reclame Aqui cita R$ 259,90 (Plus) e R$ 389,90 (Premium).
  - O preço para lojista não é público.

## 5. O Renave

Texto oficial: Resolução Contran nº 1.026, de 26/06/2026, publicada no Diário Oficial de 30/06/2026.

- **O que é:** o registro eletrônico de entrada e saída de veículos novos e usados das lojas (Código de Trânsito, art.
  330). Ele substitui o livro de registro em papel.
- **Desde quando:** a resolução deu 90 dias para as lojas se adequarem (art. 33), e o prazo acabou em 28/09/2026.
  Revendas de usados entram pela atividade da empresa no CNPJ: compra e venda de veículos (art. 7º).
- **Como:** a adesão é feita pelo sistema Credencia, do governo, e a operação passa por uma **integradora autorizada**,
  com certificado digital. A integradora cobra um preço público, entre um mínimo e um máximo que o governo fixa (arts.
  7º, 30 e 32). O valor é **a confirmar**.
- **Na compra de usado:** a nota fiscal de compra e a ATPV-e assinada (art. 14).
- **Na venda:** a nota fiscal de saída com a ATPV-e assinada eletronicamente; o comprador continua tendo de transferir
  no Detran (art. 18).
- **Na consignação:** o contrato eletrônico é assinado pela loja e pelo dono. Empresa assina com o e-CNPJ; pessoa
  física, com assinatura eletrônica avançada ou qualificada. A loja responde pelas multas do período (art. 20).
- **Punição:** falta, atraso ou fraude no registro dá a multa de infração gravíssima (art. 25). Quem reincide pode ter
  a adesão cancelada e só volta a pedir depois de 180 dias (art. 26).
- **O que significa para nós:** o dono ganhou mais papelada, e quem já assina um sistema tem mais um motivo para
  continuar nele. O nosso Estoque é a vitrine e não registra no Renave: nunca dizer que registra.

## 6. O nicho do Ricardo: blindados premium

- **O mercado (Abrablin):**
  - 42.800 blindagens em 2025, 24,6% a mais que as 34.402 de 2024;
  - no 1º semestre de 2025 foram 22.425 no país, 18.898 delas em São Paulo (dados do Exército citados pela Abrablin);
  - a entidade estima mais de 425 mil blindados rodando no Brasil.
- **As regras:**
  - blindagem é produto controlado pelo Exército (Portaria 94-COLOG/2019, em revisão por consulta pública de 2025, que
    define a "Declaração de Blindagem");
  - segundo o AutoPapo, a Lei 14.071/2020 tirou a autorização prévia do Exército para registrar e transferir carro já
    blindado por empresa autorizada. O Exército contestou a portaria na Justiça. **A confirmar** no Detran-SP antes de
    escrever qualquer coisa sobre documento no site de um cliente.
- **O que o comprador de blindado pergunta** (guias de compra): o nível da blindagem, a blindadora e a certificação
  dela, o laudo, o documento do Exército e a garantia da blindagem.
- **No nosso Estoque, hoje:** "Blindado" é sim ou não, com selo e filtro, e o onboarding pergunta "Você trabalha com
  blindados?". Ainda não há campo para o nível, a blindadora ou o ano da blindagem (seção 7).

## 7. O que isso muda para a Renderiza

- **A posição:** o sistema de revenda é o escritório da loja (nota, Renave, CRM, portais). O nosso é a **vitrine**:
  - o site com a cara da loja;
  - o carro certo no WhatsApp, com a mensagem pronta;
  - o Estoque que o dono atualiza do celular;
  - os carros mais vistos e os cliques no WhatsApp de cada um (a aba Indicadores).

  É o que resolve a pressa do cliente (os 68% que querem resposta em 12 horas) sem competir com o sistema.
- **O preço:** o plano da Boom que já inclui o site custa R$ 689 por mês, e o mais barato da Autoconf começa em R$ 399.
  Os R$ 49 por mês do Ricardo (Meu site e Estoque) ficaram muito abaixo disso. O produto é menor (sem nota, Renave, CRM
  nem integrador), mas o dono compara pela mensalidade. O preço do Ricardo continua sendo o piso. **Fica como ponto
  para trabalhar em breve: em 09/12/2026 ficou combinado não mexer no preço agora.**
- **O que já existe e vende:**
  - "Trazer do anúncio": o dono copia a página do anúncio da Webmotors e cola, no computador, e o carro entra sem
    digitar de novo (26/11/2026);
  - as motos (no código desde 01/12/2026; a publicação na produção não foi conferida);
  - até 20 fotos por carro;
  - os campos "Aceita troca", "Revisões na concessionária", "IPVA pago", "Licenciado", "Único dono" e "Garantia de
    fábrica".

  O detalhe está em `docs/painel-clientes/12-modulo-estoque.md`.
- **Ideias que saem do dia a dia dele** (para decidir, não prometer):
  1. **"Quero financiar":** o cliente manda pelo WhatsApp a entrada e o prazo que quer. Separa o curioso do comprador,
     que é o filtro que os guias do setor pedem.
  2. **"Tenho um carro na troca":** placa, modelo, quilometragem e fotos, pelo WhatsApp. É a avaliação da troca, o
     passo 1 do caminho do carro.
  3. **Os campos de blindado:** o nível, a blindadora, o ano e o documento, opcionais.
  4. **O vendido ficar uns dias com a etiqueta**, como prova de que a loja vende. Já está em aberto no `12`.
  5. **O link de cada carro pronto para os Stories e para o status do WhatsApp.**
- **Fora da promessa:** nota fiscal, Renave, aprovação de financiamento e a ligação automática com a Webmotors ou outro
  portal. O termo do Ricardo já tira a ligação com os portais do escopo.
- **A abordagem:** falar a língua dele (estoque, giro, lead, repasse, consignado, cautelar, FIPE, retorno). Em vez de
  "site bonito", dizer "o cliente que chama no WhatsApp já chega no carro certo, e você sabe qual carro chama mais".

## 8. Perguntas para o Ricardo (para validar a persona)

1. Como ele ganha dinheiro: estoque próprio, consignado ou consultoria? Em que proporção?
2. Usa algum sistema ou planilha? Como faz o Renave (sistema, integradora ou despachante)? Quanto paga?
3. De onde vêm os clientes dele (Webmotors, Instagram, indicação, Google)? Quanto paga na Webmotors?
4. Quanto tempo leva para responder um cliente, e quem responde?
5. Com quais bancos financia? Recebe retorno?
6. O que o comprador de blindado mais pergunta?
7. O que o painel resolveu e o que falta? (Ele "adora" o site e o painel, segundo o pedido de 08/12/2026.)

## Fontes (lidas em 09/12/2026, salvo outra data)

- Mercado de usados em 2025 (Fenauto):
  - [AutoPapo](https://autopapo.com.br/curta/mercado-de-carros-usados-ignora-crise-e-fecha-2025-com-maior-volume-da-historia/);
  - [VRUM, jan/2026](https://www.vrum.com.br/aceleradas/2026/01/7327529-carros-usados-brasil-bate-recorde-de-vendas-em-2025-veja-top-10.html);
  - o escopo (motos e trocas entre empresas) em [AutoData nº 429, fev/2026, p. 8](https://www.autodata.com.br/revistas/flipbook/429-2026-02/8/).
- As 48 mil revendas: [AutoData nº 429, p. 10](https://www.autodata.com.br/revistas/flipbook/429-2026-02/10/), entrevista
  com o presidente da Fenauto.
- Giro e margem (estudo Megadealer/Auto Avaliar, concessionárias):
  - [Monitor Mercantil](https://monitormercantil.com.br/ticket-medio-dos-carros-usados-cresce-e-margem-de-lucro-dispara/);
  - [AutoPapo](https://autopapo.com.br/curta/carros-usados-giro-estoque-recorde/).
- Retorno de financiamento: [monografia da UFSC](https://repositorio.ufsc.br/bitstream/handle/123456789/103864/Monografia%20do%20Bruce%20Maciel%20da%20Silva%20Duarte.pdf?sequence=1&isAllowed=y).
- Correspondente bancário: [Banco Central, análise da Res. CMN 4.935/2021](https://www.bcb.gov.br/content/publicacoes/air/Res%20CMN%204935%20AIR_Correspondentes_no_Pais.pdf).
- Comissão sobre a sobra: guia do lojista da [NaPista](https://napista.com.br/radar/como-vender-seminovos-no-brasil),
  pelo resumo da busca (a página deu erro 504 na leitura). As vagas de 3% a 15% vieram do mesmo resumo e não foram
  abertas.
- Car hunter e consultor:
  - [Garagem360](https://garagem360.com.br/profissionais-ajudam-condutores-na-compra-de-automoveis);
  - [Gazeta do Povo](https://www.gazetadopovo.com.br/automoveis/mecanico-amigo-ajuda-na-compra-e-na-negociacao-do-carro-usado-69wowb4hp6ir4pkf3eipi02xi).
- Consignação:
  - [modelo de contrato (Normas Legais)](https://www.normaslegais.com.br/guia/clientes/modelo-venda-consignacao-veiculos.htm);
  - [Tribuna PR](https://www.tribunapr.com.br/noticias/automoveis/nova-regra-muda-venda-de-carro-usado-por-consignacao-e-promete-mais-protecao-ao-dono/);
  - [Código Civil](https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm), arts. 693 a 709.
- Origem do estoque e FIPE:
  - [AutoPapo, repasse](https://autopapo.com.br/noticia/carro-de-repasse/);
  - [AutoPapo, leilão](https://autopapo.com.br/noticia/carros-de-leilao-fazer-bom-negocio/);
  - [Portal N10](https://portaln10.com.br/automoveis/vender-carro-loja-ou-particular-351925/), com a nota da Fipe.
- Renave:
  - o texto oficial, na [página do DOU de 30/06/2026](https://www.gov.br/transportes/pt-br/assuntos/transito/conteudo-contran/resolucoes/Resoluo1026.pdf),
    lido nos arts. 1º, 3º, 7º, 14, 18, 20, 21, 25, 26, 32, 33 e 35;
  - a data nacional: [Portal do Trânsito, 28/09/2026](https://www.portaldotransito.com.br/noticias/fiscalizacao-e-legislacao/renave-torna-se-obrigatorio-nacionalmente/)
    e [VRUM, 23/09/2026](https://www.vrum.com.br/mercado/2026/09/7506809-renave-agora-e-obrigatorio-o-que-muda-na-compra-e-venda-de-carros.html).
- Sistemas (páginas de preço):
  - [Revenda Mais](https://revendamais.com.br/planos/);
  - [Boom](https://www.boomsistemas.com.br/);
  - [Autoconf](https://autoconf.com.br/nossos-planos/);
  - [AutoSDR](https://www.autosdr.com.br/).
- Bancos e financeiras: [blog da Autoconf, 20/07/2025](https://autoconf.com.br/blog/financeiras-para-loja-de-veiculos/).
- Webmotors:
  - [Quanto custa vender](https://www.webmotors.com.br/wm1/dicas/quanto-custa-vender-na-webmotors/);
  - relatos no Reclame Aqui, jul/2026: [1](https://www.reclameaqui.com.br/webmotors-compreauto-vmotors/ocultacao-de-planos-e-valore-pratica-abusiva-venda-casada_7XXd25RYP7z_a3ey/)
    e [2](https://www.reclameaqui.com.br/webmotors-compreauto-vmotors/cobranca-indevida-e-mau-atendimento-na-plataforma-webmotors_lQ8-QGK6h3ll2f9X/).
- Comprador:
  - OLX, 68% em 12 horas: [AutoPapo, 05/06/2026](https://autopapo.com.br/curta/historico-veicular-e-o-fator-mais-decisivo-na-compra-de-carro-online-aponta-estudo-da-olx/);
  - Fenabrave, 90%, citada pela [NaPista](https://napista.com.br/radar/vender-mais-carros-usados-online). O estudo
    original de cada uma não foi aberto.
- Blindados:
  - os números: [Band](https://www.band.com.br/nacional/brasil/numeros-de-blindagem-no-brasil-em-2025) e
    [Portal do Trânsito](https://www.portaldotransito.com.br/noticias/mobilidade-e-tecnologia/seguranca/aumento-nas-vendas-de-blindados-reflete-a-busca-por-mais-seguranca-nas-cidades/);
  - as regras: [AutoPapo](https://autopapo.com.br/noticia/registro-carro-blindado/) e a
    [consulta pública da Portaria 94-COLOG](https://www.gov.br/participamaisbrasil/consulta-publica-n-01-2025-revisao-da-portaria-n-94-colog-de-16-de-agosto-de-2019).
- Garantia legal: [Código de Defesa do Consumidor](https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm), art. 26.
- Da casa:
  - [`README.md`](README.md) do ramo (o lote 1 e os sistemas nos sites);
  - `docs/entregas/ricardo-motors.md` (o case);
  - `docs/painel-clientes/12-modulo-estoque.md` (o Estoque).
