# Receber receita do YouTube (AdSense) no Brasil: pagamento, retenções, impostos e estrutura jurídica (posição em 30/11/2026)

> Notas de pesquisa. Todas as fontes foram acessadas em **30/11/2026**, salvo indicação. Fontes primárias são Google, IRS, Receita Federal, Planalto e STF. Artigos de contabilidades e de fintechs estão marcados como **[secundária]**. Onde li só o resumo de uma busca, e não a página inteira, está marcado como **[resumo de busca]**. "Não confirmei" quer dizer que não encontrei fonte confiável. "Validar com contador" marca pontos de interpretação ou de risco fiscal.
>
> Para os textos de lei, baixei a versão compilada do Planalto e li os artigos citados diretamente. Nas compilações, o texto riscado (revogado) foi descartado.

---

## 1. Como funciona o fluxo de pagamento (entidade pagadora, limite mínimo, formas de pagamento, conta de destino, câmbio/IOF e prazos)?

### Takeaway
O YouTube paga pelo **AdSense para YouTube**. Para o Brasil existem duas formas de recebimento: **transferência internacional (wire/SWIFT)** para um banco **localizado no Brasil**, já que o banco precisa estar no mesmo país do endereço de pagamento, e **PayPal Hyperwallet**. O pagamento sai quando o saldo chega a **US$ 100**: o valor do mês anterior é fechado no dia 3, o pagamento é emitido entre os dias **21 e 26** e o wire pode levar **até 15 dias úteis** para chegar. No câmbio, o IOF é **zero** se a operação for classificada como "receita de exportação de serviços". Nas demais entradas de recursos, o IOF é de **0,38%**. Não confirmei qual entidade do Google é a pagadora para criadores brasileiros.

### Cited Findings
- **Limite de pagamento:** o limite para pagamento em dólar é de **US$ 100**. A tabela oficial não tem linha para o real (BRL). — [Google AdSense Help, "Payment thresholds"](https://support.google.com/adsense/answer/1709871?hl=en) (acesso 30/11/2026)
- **Formas de pagamento disponíveis para o Brasil** (tabela "Americas" do AdSense para YouTube):
  - cheque: não;
  - EFT: não;
  - **wire transfer: sim**;
  - **PayPal Hyperwallet: sim**.
  - Também diz que "it's not possible to change your payment currency".
  - Fonte: [YouTube Help, "Add your payment method for AdSense for YouTube"](https://support.google.com/youtube/answer/14728152?hl=en) (acesso 30/11/2026)
- **Regra do banco no wire:** "Your bank (or branch) must be located in the same country or region as the address in your payments settings". Se o banco estiver em outro país, o código SWIFT não é aceito. — [YouTube Help 14728152](https://support.google.com/youtube/answer/14728152?hl=en) (acesso 30/11/2026)
- **Calendário mensal de pagamento:**
  - dia 3: os ganhos do mês anterior são finalizados;
  - até o dia 20: prazo para alterar dados de pagamento e remover bloqueios;
  - entre os dias 21 e 26: o pagamento é emitido, desde que o saldo tenha atingido o limite;
  - no wire, "Allow up to 15 business days for the transfer to complete".
  - A página não lista tarifas do wire.
  - Fonte: [Google AdSense Help, "Payment timelines"](https://support.google.com/adsense/answer/7164703?hl=en) (acesso 30/11/2026)
- **Hyperwallet:**
  - é preciso criar uma conta Hyperwallet nova;
  - "Talvez você precise pagar taxas ao PayPal para usar algumas opções de pagamento da Hyperwallet";
  - o aviso de depósito chega entre os dias 21 e 26, e o dinheiro aparece em 1 a 2 dias.
  - Fonte: [Google AdSense Help, "Hyperwallet by PayPal" (pt-BR)](https://support.google.com/adsense/answer/15292512?hl=pt-BR) (acesso 30/11/2026)
- **Expansão do Hyperwallet:** Google levou os pagamentos via Hyperwallet a 21 territórios da América Latina, incluindo o Brasil, como opção adicional ao wire. A matéria é de junho de 2026. — [ppc.land](https://ppc.land/google-brings-paypal-hyperwallet-payouts-to-21-latam-territories/) **[secundária, resumo de busca]**
- **Moeda:** guias de fintechs dizem que o AdSense paga criadores no Brasil em **dólar (USD)** por transferência internacional e que a conversão para real acontece no banco ou plataforma de destino. — [Nomad](https://www.nomadglobal.com/conteudos/como-receber-dinheiro-do-adsense); [Remessa Online](https://www.remessaonline.com.br/blog/receber-pagamentos-do-google-adsense/) **[secundárias, resumo de busca]**
- **Entidade contratante:** os termos do AdSense dizem apenas que "Os Termos e Condições variam de acordo com o país do endereço de faturamento". A página não identifica a entidade do Google para o Brasil. — [Termos do AdSense (pt-BR/BR)](https://adsense.google.com/adsense/terms?hl=pt_BR&gl=BR) (acesso 30/11/2026)
- **Afirmação de uma contabilidade:** um artigo diz que o AdSense é "pago pelo Google LLC", sem citar fonte. — [Contabilidade Zen, 16/04/2026](https://www.contabilidadezen.com.br/blog/contabilidade-youtuber-creator-digital-pj-2026/) **[secundária]**
- **IOF na entrada de recursos** (Decreto 6.306/2007, art. 15-B, redação do Decreto 12.499/2025, compilação do Planalto com as notas "Vide Decreto Legislativo nº 176, de 2025" e "Vide ADC nº 96"):
  - inciso I: "nas operações de câmbio relativas ao ingresso no País de receitas de exportação de bens e serviços: **zero**";
  - inciso XXV: "nas demais operações de câmbio realizadas de entrada de recursos do exterior, não isentas e não abarcadas nos incisos I a XXIV: **0,38%**".
  - Fonte: [Decreto 6.306/2007 compilado](https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2007/decreto/D6306compilado.htm) (acesso 30/11/2026)
- **Situação judicial do decreto do IOF:**
  - em 16/07/2025, na ADC 96 e nas ADIs 7827 e 7839, o Min. Alexandre de Moraes restabeleceu o decreto que elevou o IOF "desde a sua edição, em 11 de junho", mantendo suspenso só o trecho sobre "risco sacado";
  - a decisão ainda depende de referendo do Plenário;
  - não verifiquei se o Plenário já julgou.
  - Fonte: [STF Notícias, 16/07/2025](https://noticias.stf.jus.br/postsnoticias/stf-restabelece-parcialmente-decreto-que-eleva-aliquotas-do-iof/) (acesso 30/11/2026)
- **IOF segundo uma plataforma de câmbio:** a Remessa Online fala em "IOF de 0,38% no recebimento de transferências internacionais" e em spread sobre a cotação. — [Remessa Online](https://www.remessaonline.com.br/blog/receber-pagamentos-do-google-adsense/) **[secundária, resumo de busca]**
- **IOF segundo uma contabilidade:** outra fonte afirma que o IOF de câmbio é "0% desde 2023 para remessas comerciais". Isso contradiz, ao menos em parte, o art. 15-B, XXV, que prevê 0,38% para entradas que não sejam receita de exportação. — [Contabilidade Zen](https://www.contabilidadezen.com.br/blog/contabilidade-youtuber-creator-digital-pj-2026/) **[secundária]**
- **Manter os dólares no exterior:** a Lei 14.286/2021 (novo marco cambial), art. 26, deu nova redação ao art. 1º da Lei 11.371/2006: "Fica facultada a manutenção, no exterior, dos recursos em moeda estrangeira relativos aos recebimentos de exportações brasileiras de mercadorias e de serviços para o exterior, realizadas por pessoas físicas ou jurídicas residentes, domiciliadas ou com sede no País". A lei entrou em vigor 1 ano após a publicação (art. 29; DOU de 30/12/2021). — [Lei 14.286/2021](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14286.htm) (acesso 30/11/2026)

### Inferences
- **Conta de destino.** Como o banco do wire precisa estar no país do endereço de pagamento, um perfil AdSense com endereço no Brasil deve receber o wire em **banco/código SWIFT brasileiro**. Exemplos: um grande banco com mesa de câmbio ou uma instituição brasileira que recebe ordens de pagamento do exterior. "Contas globais" com dados bancários dos EUA, em princípio, **não** servem para o wire de um perfil brasileiro. O Hyperwallet é a alternativa para quem quer um intermediário. Não confirmei quais fintechs específicas aceitam o wire do AdSense.
- **Moeda.** Não existe linha para BRL na tabela de limites e a moeda não pode ser trocada. Junto com as fontes secundárias, isso indica pagamento em **USD convertido no Brasil por contrato de câmbio**. A conta corrente comum no Brasil é em reais. Não confirmei em página oficial que a moeda do Brasil é o USD.
- **Prazo total.** Do fim do mês da receita até o dinheiro na conta passam cerca de **3 a 6 semanas**: fechamento no dia 3, emissão entre 21 e 26 e até 15 dias úteis de wire.
- **IOF zero ou 0,38%.** A taxa depende de como a instituição classifica o contrato de câmbio:
  - "receita de exportação de serviços": IOF zero;
  - "demais entradas": IOF de 0,38%.
  - O inciso I não restringe o benefício a pessoas jurídicas. Mesmo assim, há relatos de que bancos aplicam 0,38% para pessoa física. Validar com o banco e com o contador.
  - Se a receita não for exportação (ver Seção 5), a classificação como exportação no câmbio fica frágil.
- **Spread.** O spread cambial é o principal custo variável e depende da instituição. Vale comparar o VET (valor efetivo total) entre o banco e o Hyperwallet antes de escolher.

### Gaps
- **Entidade pagadora:** não confirmei se é Google LLC, Google Ireland ou Google Brasil. Nem os termos do AdSense nem a ajuda do YouTube Partner Program que consultei citam a entidade para o Brasil. Isso importa para o nome do tomador na nota fiscal de exportação. Sugestão: conferir no próprio contrato YPP/AdSense aceito na conta, ou no recibo ou aviso do wire.
- **Spread e tarifas:** não encontrei fonte confiável e atual com spreads e tarifas de recebimento de bancos ou fintechs. A página da Caixa sobre "recebimentos do Google" retornou HTTP 403.
- **Regulamentação do Banco Central:** não li as Resoluções BCB 277/2022 e 278/2022, que regulamentam a Lei 14.286.
- **Plenário do STF:** não verifiquei se o Plenário já referendou a decisão da ADC 96 (IOF).

---

## 2. Como funciona a retenção de imposto dos EUA sobre os ganhos de criadores não americanos (W-8BEN, W-8BEN-E, 30%, 24%) e o Brasil permite compensar esse imposto?

### Takeaway
Desde 2021, o Google retém imposto dos EUA **apenas sobre a parte dos ganhos que vem de espectadores nos EUA**: anúncios, YouTube Premium, Super Chat, Super Stickers, Super Thanks e assinaturas de canal. O Brasil **não tem tratado** de imposto de renda com os EUA, então a alíquota é de **30%** sobre essa parte. Se o criador não enviar as informações fiscais, o Google pode reter:
- **até 24% de todos os ganhos mundiais**, em contas de pessoa física;
- **30% dos ganhos dos EUA**, em contas empresariais.

Para a **pessoa física**, a Receita reconhece reciprocidade com os EUA, e o imposto americano **pode ser compensado** no carnê-leão e na declaração anual, até o limite do imposto brasileiro sobre essa renda. Para a **pessoa jurídica no Lucro Presumido**, a posição histórica da Receita é **não permitir** a compensação. No Simples Nacional, não há mecanismo de compensação; isso é uma inferência, validar com contador.

### Cited Findings
- **Retenção apenas sobre ganhos de espectadores nos EUA:**
  - "Google will withhold taxes on YouTube earnings from viewers in the U.S. from ad views, YouTube Premium, Super Chat";
  - também cobre Super Stickers, Super Thanks e Channel Memberships;
  - com informações fiscais válidas, a alíquota vai de 0% a 30%, conforme exista ou não tratado; sem tratado, é de 30%.
  - Fonte: [YouTube Help, "Understand US tax requirements for YouTube earnings"](https://support.google.com/youtube/answer/10391362?hl=en) (acesso 30/11/2026)
- **Sem informações fiscais:**
  - "If tax info isn't provided by Dec. 10th, Google may be required to deduct up to 24% of your total earnings worldwide";
  - em contas Individual, aplica-se *backup withholding* de 24% sobre os ganhos mundiais;
  - em contas Business fora dos EUA, a retenção padrão é de 30% dos ganhos dos EUA.
  - Fonte: [YouTube Help 10391362](https://support.google.com/youtube/answer/10391362?hl=en) (acesso 30/11/2026)
- **Classificação da renda para fins de tratado:** "Other Copyright Royalties (such as YouTube Partner Program…)" e "Services (such as Google AdSense)". — [YouTube Help 10391362](https://support.google.com/youtube/answer/10391362?hl=en) (acesso 30/11/2026)
- **Onde e quando enviar:**
  - as informações fiscais vão em AdSense para YouTube > Pagamentos > Informações de pagamento > "United States tax info";
  - o status precisa aparecer como "Approved";
  - os formulários vencem no fim do 3º ano-calendário completo após a assinatura;
  - o informe **1042-S** do ano anterior é emitido até 14 de abril.
  - Fonte: [YouTube Help 10391362](https://support.google.com/youtube/answer/10391362?hl=en) (acesso 30/11/2026)
- **Formulários do IRS:**
  - **W-8BEN** é o formulário de pessoas físicas estrangeiras ("Give Form W-8 BEN to the withholding agent or payer if you are a foreign person");
  - **W-8BEN-E** é o formulário de entidades;
  - página revisada em 02/10/2026; instruções na versão 10/2021.
  - A página do Google não cita os formulários pelo nome; fala em "W-8 tax form".
  - Fonte: [IRS, About Form W-8BEN](https://www.irs.gov/forms-pubs/about-form-w-8-ben) (acesso 30/11/2026)
- **Sem tratado com o Brasil:** o Brasil **não aparece** na lista de tratados de imposto de renda dos EUA. Na letra B aparecem só Bangladesh, Barbados, Belarus, Belgium e Bulgaria. — [IRS, "United States Income Tax Treaties – A to Z"](https://www.irs.gov/businesses/international-businesses/united-states-income-tax-treaties-a-to-z) (acesso 30/11/2026)
- **Reciprocidade para pessoa física:**
  - pergunta 142 do P&R IRPF 2026: "É compensável no Brasil o imposto pago sobre rendimentos recebidos … nos Estados Unidos da América …? **Sim**. A reciprocidade de tratamento permite a compensação no Brasil do imposto pago, observado o limite de compensação". Os limites são os dos arts. 15, §1º, e 16, §§1º, 2º e 6º, da IN SRF 208/2002;
  - a reciprocidade "não se comunica aos tributos pagos aos estados-membros e municípios";
  - base: Ato Declaratório SRF nº 28/2000;
  - pergunta 136: "Não é necessária a prova de reciprocidade para a Alemanha, o Reino Unido e os Estados Unidos".
  - Fonte: [Receita Federal, Perguntas e Respostas IRPF 2026 (v1.00, 23/04/2026)](https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/perguntas-e-respostas/dirpf/p-r-irpf-2026-v1-00-2026-04-23.pdf) (acesso 30/11/2026)
- **Texto do Ato Declaratório SRF 28/2000** (26/04/2000, DOU de 27/04/2000): declara que a lei federal americana permite deduzir o tributo pago no Brasil e que "o imposto pago nos Estados Unidos da América pode ser compensado com o imposto devido no Brasil". — [Contábeis, reprodução do ADI SRF 28/2000](https://www.contabeis.com.br/legislacao/5990/ato-declaratorio-srf-28-2000/) (acesso 30/11/2026)
- **IN SRF 208/2002, art. 16:**
  - §1º: o imposto pago no exterior reduz o devido no Brasil havendo tratado ou reciprocidade, "desde que não seja compensado ou restituído no exterior";
  - §6º: a compensação pode ser feita no carnê-leão do mês do pagamento e na declaração de ajuste, até a diferença entre o imposto calculado com e sem os rendimentos do exterior;
  - §§7º e 8º: o excesso pode ser usado nos meses seguintes até dezembro e na declaração anual.
  - Fonte: [LegisWeb, IN SRF 208/2002](https://www.legisweb.com.br/legislacao/?id=75394) (acesso 30/11/2026)
- **Lucro Presumido:**
  - a Solução de Divergência Cosit nº 8/2014 concluiu que a empresa do Lucro Presumido que presta serviço diretamente ao exterior **não pode** compensar o imposto pago lá;
  - a SC Disit/SRRF08 nº 8023/2016 admite exceção só se houver acordo para evitar bitributação.
  - Fontes: [Normas Legais, SD Cosit 8/2014](https://www.normaslegais.com.br/legislacao/solucao-de-divergencia-cosit-8-2014.htm); [Normas Legais, SC Disit 8023/2016](https://www.normaslegais.com.br/legislacao/solucao-de-consulta-disit-srrf-8023-2016.htm) **[resumo de busca; não li a íntegra]**
- **Lucro Real:** a Lei 9.249/1995, art. 26, permite compensar "o imposto de renda incidente, no exterior, sobre os lucros, rendimentos e ganhos de capital computados no **lucro real**, até o limite do imposto de renda incidente, no Brasil". — [Lei 9.249/1995](https://www.planalto.gov.br/ccivil_03/leis/l9249.htm) (acesso 30/11/2026)

### Inferences
- **Peso da retenção.** Para um canal em português com público majoritariamente brasileiro, a parte dos EUA tende a ser pequena, e o mesmo vale para a retenção de 30%. Para um canal em inglês voltado aos EUA, os 30% sobre essa parte pesam muito.
- **Formulário certo.** O formulário deve corresponder ao titular da conta AdSense: **W-8BEN** para conta de pessoa física (CPF) e **W-8BEN-E** para conta de empresa (CNPJ). Enviar antes do primeiro pagamento evita a retenção de 24% sobre todos os ganhos, no caso da pessoa física.
- **Uso do crédito pela pessoa física:**
  - guardar o **1042-S** e o detalhamento mensal de retenções do AdSense como prova do imposto pago;
  - o rendimento tributável no Brasil é, em princípio, o **valor bruto** antes da retenção;
  - a retenção americana entra como compensação no carnê-leão e na declaração anual, até o limite.
  - Validar com contador a mecânica exata: data de conversão do imposto e mês de compensação.
- **Pessoa jurídica.** No Simples e no Lucro Presumido, os 30% retidos nos EUA viram **custo definitivo**. Só o Lucro Real tem previsão legal de compensação (Lei 9.249/1995, art. 26), mas é um regime inviável para um negócio pequeno. Validar com contador.

### Gaps
- **Simples Nacional:** não encontrei norma ou solução de consulta específica sobre compensar no Simples o IR retido nos EUA. A conclusão de que não há como compensar é inferência.
- **Lucro Presumido:** não li a íntegra da SD Cosit 8/2014 nem de solução posterior que tenha mudado o entendimento. A SC Cosit 150/2026, que trata de Lucro Presumido e serviços ao exterior, **não trata de compensação** (ver Seção 4).

---

## 3. Como a pessoa física (PF) é tributada (carnê-leão, tabela de 2026, redução da Lei 15.270/2025, Lei 14.754/2023 e declaração anual)?

### Takeaway
Rendimentos recebidos do exterior por residente no Brasil, transferidos ou não para o País, pagam **carnê-leão mensal**:
- tabela progressiva mensal, com alíquota de até **27,5%**;
- DARF com código **0190**;
- vencimento no **último dia útil do mês seguinte** ao recebimento.

Depois, esses valores entram no **ajuste anual**. A **redução de 2026 da Lei 15.270/2025** se aplica ao carnê-leão. Na prática, quem tem renda tributável mensal até **R$ 5.000** fica com IR zero, e a redução cai gradualmente até R$ 7.350. A **Lei 14.754/2023 não se aplica** a essa renda, porque trata de aplicações financeiras, empresas controladas e *trusts* no exterior. Ela só passa a importar se o dinheiro ficar aplicado fora do Brasil. Pela Lei 8.212/1991, a PF que explora atividade econômica por conta própria também é **contribuinte individual do INSS**, com alíquota de 20%. Validar com contador.

### Cited Findings
- **Quem paga carnê-leão:** a PF residente que receber "rendimentos ou quaisquer outros valores recebidos de fontes do exterior, tais como, trabalho assalariado ou não assalariado, uso, exploração ou ocupação de bens…, transferidos ou não para o Brasil". — [P&R IRPF 2026, pergunta 266](https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/perguntas-e-respostas/dirpf/p-r-irpf-2026-v1-00-2026-04-23.pdf) (acesso 30/11/2026)
- **Cálculo do carnê-leão (pergunta 267):**
  - aplica-se a tabela progressiva mensal vigente no mês do recebimento, "sobre o total recebido no mês";
  - o recolhimento vence "até o último dia útil do mês subsequente ao do recebimento", com o **código 0190**;
  - deduções possíveis: pensão alimentícia, dependentes, Previdência oficial, previdência complementar e **despesas escrituradas em livro-caixa**;
  - alternativa às deduções: **desconto simplificado mensal** de 25% do teto da faixa isenta.
  - Fonte: [P&R IRPF 2026, pergunta 267](https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/perguntas-e-respostas/dirpf/p-r-irpf-2026-v1-00-2026-04-23.pdf) (acesso 30/11/2026)
- **Redução de 2026 no carnê-leão:** "A partir de 1º de janeiro de 2026, será concedido redução mensal do imposto aos contribuintes com rendimento tributável de até R$ 7.350,00, conforme previsto na tabela do Anexo X da Instrução Normativa RFB nº 1.500/2014". O trecho está na resposta sobre carnê-leão. — [P&R IRPF 2026, perguntas 266 e 267](https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/perguntas-e-respostas/dirpf/p-r-irpf-2026-v1-00-2026-04-23.pdf) (acesso 30/11/2026)
- **Orientação da Receita sobre a redução** (nota de 11/12/2025, atualizada em 28/10/2026): a nota é dirigida a fontes pagadoras e "aos contribuintes que recebem rendimentos sujeitos ao recolhimento mensal obrigatório (carnê-leão)", com tabelas para calcular "o valor do imposto sujeito a retenção na fonte ou carnê-leão". — [Receita Federal, notícia de 11/12/2025](https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2025/dezembro/receita-federal-orienta-fontes-pagadoras-e-contribuintes-a-calcular-a-reducao-do-imposto-de-renda-a-partir-de-1o-de-janeiro-de-2026) (acesso 30/11/2026)
- **Tabela progressiva mensal de 2026** (Lei 15.191/2025):

  | Base de cálculo mensal | Alíquota | Parcela a deduzir |
  |---|---|---|
  | até R$ 2.428,80 | isento | — |
  | R$ 2.428,81 a R$ 2.826,65 | 7,5% | R$ 182,16 |
  | R$ 2.826,66 a R$ 3.751,05 | 15% | R$ 394,16 |
  | R$ 3.751,06 a R$ 4.664,68 | 22,5% | R$ 675,49 |
  | acima de R$ 4.664,68 | 27,5% | R$ 908,73 |

  Também: desconto simplificado mensal de **R$ 607,20** e dedução por dependente de **R$ 189,59**. — [Receita Federal, Tributação de 2026](https://www.gov.br/receitafederal/pt-br/assuntos/meu-imposto-de-renda/tabelas/2026) (acesso 30/11/2026)
- **Regra da redução** (Lei 15.270/2025, art. 2º, que incluiu o art. 3º-A na Lei 9.250/1995):
  - vale para "rendimentos tributáveis sujeitos à incidência mensal" a partir de janeiro de 2026;
  - até R$ 5.000,00: a redução zera o imposto (até R$ 312,89);
  - de R$ 5.000,01 a R$ 7.350,00: a redução é de "R$ 978,62 − (0,133145 × rendimentos tributáveis…)";
  - acima de R$ 7.350: não há redução.
  - A redução anual (art. 11-A) e o IRPF mínimo (art. 16-A, para renda acima de R$ 600 mil/ano, com alíquota de até 10% a partir de R$ 1,2 milhão) começam no exercício de 2027, ano-calendário de 2026.
  - Fonte: [Lei 15.270/2025](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15270.htm) (acesso 30/11/2026)
- **Conversão cambial:** o rendimento em moeda estrangeira é convertido em dólar pela cotação do país de origem na data do recebimento. Depois, é convertido em reais pela cotação de **compra do dólar fixada pelo BCB para o último dia útil da primeira quinzena do mês anterior ao do recebimento**. Os valores do carnê-leão "estão também sujeitos ao ajuste anual na DAA", e o imposto pago é antecipação. — [P&R IRPF 2026, perguntas 266 e 267](https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/perguntas-e-respostas/dirpf/p-r-irpf-2026-v1-00-2026-04-23.pdf); [IN SRF 208/2002, art. 16, §2º e §5º (LegisWeb)](https://www.legisweb.com.br/legislacao/?id=75394) (acesso 30/11/2026)
- **Demais rendimentos do exterior:** pela pergunta 130 do P&R, "Os demais rendimentos recebidos de fontes situadas no exterior por residente no Brasil, transferidos ou não para o País, estão sujeitos à tributação sob a forma de recolhimento mensal obrigatório (carnê-leão), no mês do recebimento, e na DAA". As aplicações financeiras e as controladas no exterior seguem a Lei 14.754/2023. — [P&R IRPF 2026, pergunta 130](https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/perguntas-e-respostas/dirpf/p-r-irpf-2026-v1-00-2026-04-23.pdf) (acesso 30/11/2026)
- **Lei 14.754/2023:**
  - art. 1º: trata da "renda auferida por pessoas físicas residentes no País em aplicações financeiras, entidades controladas e trusts no exterior";
  - art. 2º, §1º: alíquota de 15% no ajuste anual;
  - art. 2º, §3º: "A variação cambial de depósitos em conta-corrente ou em cartão de débito ou crédito no exterior não ficará sujeita à incidência do IRPF, desde que os depósitos não sejam remunerados e sejam mantidos em instituição financeira no exterior reconhecida e autorizada…".
  - Fonte: [Lei 14.754/2023](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14754.htm) (acesso 30/11/2026)
- **INSS da pessoa física:**
  - é segurado obrigatório como contribuinte individual "a pessoa física que exerce, por conta própria, atividade econômica de natureza urbana, com fins lucrativos ou não" (Lei 8.212/1991, art. 12, V, "h");
  - a alíquota é de **20%** sobre o salário de contribuição (art. 21, caput);
  - existe opção de **11%** sobre o salário mínimo, com exclusão da aposentadoria por tempo de contribuição (art. 21, §2º, I).
  - Fonte: [Lei 8.212/1991 compilada](https://www.planalto.gov.br/ccivil_03/leis/l8212cons.htm) (acesso 30/11/2026)

### Inferences
- **Simulação do IR mensal da PF.** Cálculo meu, com a tabela e a fórmula oficiais acima. Premissas: só renda do YouTube, desconto simplificado de R$ 607,20, sem crédito dos EUA e sem INSS.

  | Renda bruta mensal do YouTube | IR do carnê-leão | Alíquota efetiva |
  |---|---|---|
  | R$ 5.000 | R$ 0 (R$ 312,89 − redução de R$ 312,89) | 0% |
  | R$ 6.000 | R$ 574,29 − R$ 179,75 = **R$ 394,54** | ≈ 6,6% |
  | R$ 10.000 | **R$ 1.674,29**, sem redução | ≈ 16,7% |
  | R$ 20.000 | **R$ 4.424,29** | ≈ 22,1% |

- **Fórmula da redução.** A redução usa o rendimento tributável mensal, não a base depois das deduções. Se a pessoa também tiver salário ou outra renda, o benefício e as faixas se somam no ajuste anual. A simulação vale para quem só tem essa renda.
- **INSS.** Se for devido, o INSS da PF (20%, até o teto) é custo adicional e dedutível da base do carnê-leão (pergunta 267, III). Validar com contador se a renda do YouTube caracteriza "atividade econômica por conta própria" para fins de INSS. A leitura literal do art. 12, V, "h", indica que sim.
- **Livro-caixa.** As despesas do canal, como ferramentas de IA, equipamentos e edição, podem ser deduzidas via livro-caixa se a renda for tratada como trabalho não assalariado. O Google trata o YPP como "copyright royalties" para fins de tratado, o que deixa dúvida sobre essa qualificação. Validar com contador.
- **Dólares mantidos no exterior** (por exemplo, saldo no Hyperwallet): a variação cambial de depósito **não remunerado** não é tributada (Lei 14.754/2023, art. 2º, §3º). Se o saldo render juros, os juros pagam 15% no ajuste anual, como aplicação financeira. Também é preciso declarar o saldo em "Bens e Direitos". A obrigação de declarar é inferência; não confirmei.
- **Comparação com a PJ.** Acima de cerca de R$ 7.350 por mês, a PF paga até 27,5% de IR mais o INSS. A PJ no Simples, Anexo III, começa em 6% sobre a receita (Seção 4). Por isso, quase todas as contabilidades recomendam PJ a partir de poucos milhares de reais por mês.

### Gaps
- **Instrução Normativa do carnê-leão de 2026:** não li a IN que alterou a IN RFB 1.500/2014 (Anexo X). Usei o P&R e a nota da Receita.
- **Teto do INSS e salário mínimo de 2026:** não confirmei os valores.
- **Limites da redução anual:** não confirmei a íntegra dos limites da redução anual (art. 11-A). Uma busca indicou isenção até R$ 60 mil por ano e redução até R$ 88,2 mil, mas não conferi no texto da lei.

---

## 4. Como a pessoa jurídica (PJ) é tributada (CNAE, MEI, Simples Nacional Anexo III ou V e fator R, Lucro Presumido, dividendos)?

### Takeaway
A atividade de **produção audiovisual** está expressamente no **Anexo III** do Simples, **sem fator R**: LC 123/2006, art. 18, §5º-B, XV. O Anexo III começa em **6%** e, na parte que se qualifica como exportação, cai para cerca de **3,05%**. O CNAE mais usado pelas contabilidades é o **5911-1/99** [secundária].

Se a empresa usar um CNAE de **publicidade**, a atividade fica no §5º-I, X, que é **Anexo V** e depende do fator R: começa em 15,5%, ou cai para o Anexo III se a folha for de pelo menos 28% da receita.

O **MEI não serve**:
- produção de vídeo não está entre as ocupações permitidas [secundária];
- "influenciador digital" não é ocupação de MEI [secundária];
- o limite de 2026 é de R$ 81 mil por ano.

A **LC 238/2026** eleva o limite do MEI para **R$ 110 mil em 2027** e **R$ 140 mil a partir de 2028**.

No **Lucro Presumido**, a tributação federal é de cerca de **11,33%** (IRPJ 4,8% + CSLL 2,88% + PIS 0,65% + COFINS 3%), mais ISS de 2% a 5% sobre a receita doméstica. Na exportação, fica em cerca de **7,68%**. O regime só compensa em faturamento maior.

Os **dividendos** continuam isentos até **R$ 50 mil por mês** por sócio e por empresa. Acima disso, há retenção de **10%** desde 2026 (Lei 15.270/2025).

### Cited Findings
- **Produção audiovisual no Anexo III:** LC 123/2006, art. 18, §5º-B, XV, manda tributar no **Anexo III** as "produções cinematográficas, audiovisuais, artísticas e culturais, sua exibição ou apresentação, inclusive no caso de música, literatura, artes cênicas, artes visuais, cinematográficas e audiovisuais". — [LC 123/2006](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm) (acesso 30/11/2026)
- **Fator R não alcança o inciso XV:** o §5º-M manda para o Anexo V, quando a folha for menor que 28%, só os incisos XVI, XVIII, XIX, XX e XXI do §5º-B e o §5º-D. O inciso XV não está na lista. — [LC 123/2006, art. 18, §5º-M](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm) (acesso 30/11/2026)
- **Publicidade e o fator R:**
  - "jornalismo e publicidade" está no Anexo V (§5º-I, X);
  - essas atividades vão para o Anexo III se "a razão entre a folha de salários e a receita bruta da pessoa jurídica seja igual ou superior a 28%" (§5º-J);
  - o cálculo usa os 12 meses anteriores (§5º-K);
  - serviços sem previsão específica vão, como regra geral, para o Anexo III (§5º-F).
  - Fonte: [LC 123/2006](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm) (acesso 30/11/2026)
- **Anexo III** (redação da LC 155/2016, vigente desde 01/01/2018):

  | Faixa | Receita bruta em 12 meses | Alíquota nominal | Valor a deduzir |
  |---|---|---|---|
  | 1ª | até R$ 180 mil | 6,00% | — |
  | 2ª | até R$ 360 mil | 11,20% | R$ 9.360 |
  | 3ª | até R$ 720 mil | 13,50% | R$ 17.640 |
  | 4ª | até R$ 1,8 milhão | 16,00% | R$ 35.640 |
  | 5ª | até R$ 3,6 milhões | 21,00% | R$ 125.640 |
  | 6ª | até R$ 4,8 milhões | 33,00% | R$ 648.000 |

  Repartição dos tributos na 1ª faixa: IRPJ 4,00%, CSLL 3,50%, COFINS 12,82%, PIS 2,78%, CPP 43,40% e ISS 33,50%. Na 2ª faixa, o ISS fica em 32,00%, a COFINS em 14,05% e o PIS em 3,05%. — [LC 123/2006, Anexo III](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm) (acesso 30/11/2026)
- **Anexo V:**
  - 1ª faixa com alíquota de 15,50%; 2ª faixa com 18,00% e dedução de R$ 4.500;
  - repartição na 1ª faixa: IRPJ 25,00%, CSLL 15,00%, COFINS 14,10%, PIS 3,05%, CPP 28,85% e ISS 14,00%.
  - Fonte: [LC 123/2006, Anexo V](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm) (acesso 30/11/2026)
- **Exportação no Simples:**
  - o contribuinte deve segregar as receitas "decorrentes da exportação para o exterior" (art. 18, §4º-A, IV);
  - a redução no valor a recolher "corresponderá tão somente às alíquotas efetivas relativas à Cofins, à Contribuição para o PIS/Pasep, ao IPI, ao ICMS e ao ISS" (art. 18, §14);
  - para enquadramento, a empresa pode ter, além do limite do mercado interno, "receitas decorrentes da exportação de mercadorias ou serviços", desde que estas "também não excedam os referidos limites" (art. 3º, §14).
  - Fonte: [LC 123/2006](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm) (acesso 30/11/2026)
- **Limites do MEI:**
  - 2026: R$ 81.000,00 por ano (LC 123, art. 18-A, §1º);
  - **LC 238, de 21/10/2026**: o limite passa a **R$ 140.000,00**, com **R$ 110.000,00 para o ano-calendário de 2027** (art. 2º);
  - o limite de R$ 140 mil e o proporcional de R$ 11.666,67 por mês valem **a partir de 1º/01/2028** (art. 10, I);
  - o MEI poderá ter até **2 empregados**, com efeitos a partir de 1º/01/2027 (art. 10, II).
  - Fontes: [LC 238/2026](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp238.htm); [LC 123/2006](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm) (acesso 30/11/2026)
- **INSS do MEI:** 5% sobre o salário mínimo (Lei 8.212/1991, art. 21, §2º, II, "a"), mais R$ 5,00 de ISS no DAS (LC 123, art. 18-A, §3º, V, "c"). — [Lei 8.212/1991](https://www.planalto.gov.br/ccivil_03/leis/l8212cons.htm); [LC 123/2006](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm) (acesso 30/11/2026)
- **MEI para criadores, segundo contabilidades:**
  - "Criadores de conteúdo audiovisual não podem ser MEI": o CNAE 5911-1/99 não está na lista de ocupações (Anexo XI da Resolução CGSN 140/2018). — [Contabilidade Zen](https://www.contabilidadezen.com.br/blog/contabilidade-youtuber-creator-digital-pj-2026/) **[secundária]**
  - O influenciador não pode ser MEI. — [Tactus](https://tactus.com.br/influencer-pode-ser-mei/) **[secundária, resumo de busca]**
  - A ocupação "Editor(a) de vídeo independente" (CNAE 5912-0/99, pós-produção) é permitida ao MEI, mas não deve ser usada para faturar produção audiovisual completa (grupo 5911). — [contabilidade.com](https://contabilidade.com/blog/cnae-5912099-editor-a-de-video-independente-pode-ser-mei-quanto-paga-e-quando-desenquadrar-do-mei/) **[secundária, resumo de busca]**
- **CNAEs sugeridos por contabilidades:**
  - Contabilizei, atualizado em 27/01/2026: 5911-1/99 e 5912-0/99. — [Contabilizei](https://www.contabilizei.com.br/contabilidade-online/contabilidade-para-youtubers/) **[secundária]**
  - Contabilidade Zen, 16/04/2026: 5911-1/99 como principal; 7319-0/02, 7319-0/99 e 8599-6/04 como secundários; tipo societário SLU para quem atua sozinho. — [Contabilidade Zen](https://www.contabilidadezen.com.br/blog/contabilidade-youtuber-creator-digital-pj-2026/) **[secundária]**
  - Outra fonte sugere 7319-0/03 (marketing direto) para quem vive de AdSense. **[secundária, resumo de busca, sem link verificado]**
- **Lucro Presumido:**
  - IRPJ de 15%, com adicional de 10% sobre o lucro presumido acima de R$ 20.000 por mês (Lei 9.249/1995, art. 3º e §1º);
  - presunção de **32%** para "prestação de serviços em geral" (art. 15, §1º, III, "a");
  - base da CSLL de **32%** para essas atividades (art. 20, I).
  - Fonte: [Lei 9.249/1995](https://www.planalto.gov.br/ccivil_03/leis/l9249.htm) (acesso 30/11/2026)
- **PIS e COFINS cumulativos:** COFINS de **3%** (Lei 9.718/1998, art. 8º) e PIS de **0,65%** sobre o faturamento (Lei 9.715/1998, art. 8º, I). — [Lei 9.718/1998](https://www.planalto.gov.br/ccivil_03/leis/l9718compilada.htm); [Lei 9.715/1998](https://www.planalto.gov.br/ccivil_03/leis/l9715.htm) (acesso 30/11/2026)
- **Aumento da presunção (LC 224/2025):** o art. 4º, §4º, VII, prevê acréscimo de 20% nos percentuais de presunção, na redação da LC 239/2026; o texto original falava em 10%. Pelo §5º, no Lucro Presumido o acréscimo "somente se aplica … sobre a parcela da receita bruta total que exceda o valor de **R$ 5.000.000,00**" no ano. — [LC 224/2025 compilada](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp224.htm) (acesso 30/11/2026)
- **SC Cosit nº 150, de 14/08/2026** (DOU de 18/08/2026), sobre Lucro Presumido: as variações cambiais de receitas de prestação direta de serviços ao exterior não são receitas do exterior para fins de obrigatoriedade do Lucro Real, mas entram na receita bruta total para o limite do Lucro Presumido. — [Normas Legais, SC Cosit 150/2026](https://www.normaslegais.com.br/legislacao/solucao-de-consulta-cosit-150-2026.htm) (acesso 30/11/2026)
- **INSS patronal fora do Simples:** a empresa paga 20% sobre a remuneração paga aos contribuintes individuais que lhe prestam serviços, o que inclui o pró-labore (Lei 8.212/1991, art. 22, III). No Anexo III, a CPP já está dentro do DAS (43,40% da repartição). — [Lei 8.212/1991](https://www.planalto.gov.br/ccivil_03/leis/l8212cons.htm); [LC 123/2006, Anexo III](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm) (acesso 30/11/2026)
- **Dividendos (Lei 9.249/1995, art. 10, redação da Lei 15.270/2025):** continuam isentos, "observado o disposto nos arts. 6º-A e 16-A da Lei nº 9.250/1995". Pelo art. 6º-A:
  - retenção de **10%** quando a mesma PJ pagar à mesma PF mais de **R$ 50.000 em um mês**, a partir de janeiro de 2026;
  - lucros apurados até 2025 com distribuição aprovada até 31/12/2025 ficam fora da regra;
  - o texto lido não traz exceção para o Simples Nacional.
  - Fontes: [Lei 9.249/1995](https://www.planalto.gov.br/ccivil_03/leis/l9249.htm); [Lei 15.270/2025](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15270.htm) (acesso 30/11/2026)
- **Custos de uma contabilidade, segundo fonte secundária:**
  - "R$ 200–400/mês" com contador especializado;
  - custo total do CNPJ de "R$ 400–800/mês" para faturamento entre R$ 10 mil e R$ 30 mil por mês, incluindo o DAS.
  - Fonte: [Contabilidade Zen](https://www.contabilidadezen.com.br/blog/contabilidade-youtuber-creator-digital-pj-2026/) **[secundária]**
- **Erros na mesma fonte secundária:**
  - dá 13,20% para a 3ª faixa do Anexo III, quando a lei diz 13,50%;
  - diz que "o Google não retém imposto na fonte para pagamentos ao Brasil", o que contradiz a ajuda do YouTube sobre a retenção de 30% na parte dos EUA;
  - não menciona a SC Cosit 185/2025.
  - Conclusão: usar fontes secundárias com cautela.

### Inferences
- **Alíquota efetiva na exportação (Anexo III).** Cálculo meu, com base no §14 e na repartição do Anexo III:
  - nas faixas 1 a 4, a soma de ISS, COFINS e PIS dá sempre **49,10%** da alíquota efetiva;
  - logo, a receita de exportação paga **50,90%** da alíquota efetiva (CPP, IRPJ e CSLL);
  - na 1ª faixa: 6% × 50,90% ≈ **3,05%**;
  - no Anexo V, 1ª faixa: 15,5% × 68,85% ≈ **10,67%**.
- **Simulação da PJ no Simples, Anexo III.** Cálculo meu. A alíquota efetiva segue a fórmula (RBT12 × alíquota − dedução) ÷ RBT12.

  | Receita mensal (RBT12) | Tudo mercado interno | Tudo exportação | 80% interno + 20% exportação |
  |---|---|---|---|
  | R$ 10 mil/mês (R$ 120 mil, 1ª faixa) | 6% = **R$ 600** | ≈ **R$ 305** | ≈ **R$ 541** |
  | R$ 20 mil/mês (R$ 240 mil, 2ª faixa) | 7,30% = **R$ 1.460** | ≈ 3,72% = **R$ 743** | — |

  A esses valores somam-se a contabilidade e o INSS sobre o pró-labore do sócio. Com R$ 10 mil por mês, a PF pagaria cerca de R$ 1.674 de IR (Seção 3), sem contar o INSS. A diferença a favor da PJ é grande.
- **Lucro Presumido com R$ 10 mil por mês, tudo doméstico:**
  - IRPJ de 4,8% + CSLL de 2,88% + PIS de 0,65% + COFINS de 3% = 11,33%, mais ISS de 2% a 5% (LC 116/2003, arts. 8º, II, e 8º-A);
  - total entre **13,3% e 16,3%**, mais 20% de INSS patronal sobre o pró-labore;
  - na exportação, fica em ≈ 7,68%.
  - O Lucro Presumido perde para o Simples, Anexo III, em qualquer cenário de faturamento pequeno. A alíquota de 9% da CSLL vem da Lei 7.689/1988, art. 3º, III, que não reli nesta pesquisa.
- **MEI.** O MEI "editor de vídeo independente" não descreve a monetização do próprio canal via AdSense. A atividade real seria produção ou exibição de conteúdo audiovisual, do grupo 5911. Usar o MEI para isso traz risco de desenquadramento e cobrança retroativa. **Não recomendado; validar com contador.** Mesmo com o limite de R$ 110 mil em 2027, a dúvida sobre a ocupação continua.
- **Escolha do CNAE.** Usar o 5911-1/99 como CNAE da receita de AdSense é coerente com o §5º-B, XV. Isso mantém o Anexo III **sem depender da folha**. CNAEs de publicidade (7311/7319) arriscam o Anexo V. Validar com contador e conferir o Anexo VI da Resolução CGSN 140/2018, que associa cada CNAE a um anexo.
- **Dividendos.** Para uma empresa pequena, o teto de R$ 50 mil por mês por sócio não deve ser atingido. A distribuição de lucros continua sem IR, desde que haja escrituração que comprove o lucro.

### Gaps
- **Lista oficial de ocupações do MEI:** não consegui abrir o Anexo XI da Resolução CGSN 140/2018 nem o Portal do Empreendedor. O site de normas da Receita é uma aplicação em JavaScript. As afirmações sobre ocupações do MEI vêm de fontes secundárias.
- **Anexo VI da Resolução CGSN 140/2018:** não consultei a correspondência oficial entre CNAE e anexo.
- **Receita usada para definir a faixa:** não confirmei se a receita de exportação entra no RBT12 usado para definir a faixa do Simples ou se é segregada também para esse fim. Validar com contador.
- **Lei 15.270 e o Simples:** não confirmei se alguma regulamentação excluiu as empresas do Simples da retenção de 10% sobre dividendos.
- **INSS do sócio:** não verifiquei o dispositivo exato da contribuição de 11% do sócio sobre o pró-labore.

---

## 5. A receita do YouTube paga do exterior é exportação de serviços (ISS, PIS/COFINS e segregação no Simples)?

### Takeaway
**Só em parte.** A Receita Federal decidiu na **SC Cosit nº 185/2025**, publicada no DOU de 23/09/2025, que a remuneração por interações em vídeos e anúncios **visualizados no Brasil não é receita de exportação** no Simples Nacional, mesmo paga por plataforma no exterior e com entrada de divisas. A receita ligada a **visualizações no exterior** pode ser tratada como exportação. Se não for possível identificar o local, **tudo vai como mercado interno**.

A **LC 116/2003**, art. 2º, parágrafo único, segue a mesma lógica para o ISS: não é exportação o serviço "cujo resultado aqui se verifique".

Para um canal em **português**, com público majoritariamente brasileiro, o benefício de exportação tende a ser **pequeno**.

### Cited Findings
- **Ementa da SC Cosit nº 185/2025** (19/09/2025; DOU de 23/09/2025, Seção 1, p. 749). Assunto: Simples Nacional. "EXPORTAÇÃO DE SERVIÇO. INTERNET. VEICULAÇÃO DE ANÚNCIOS. INTERAÇÕES."
  - quando o resultado do serviço se verifica no Brasil, "não se considera exportação de serviços para pessoa física ou jurídica residente ou domiciliada no exterior" (Resolução CGSN 140/2018, art. 25, §4º);
  - a receita de interações em vídeos e de veiculação de anúncios na internet, **quando visualizados no Brasil, não é receita de exportação** no Simples, "ainda que os pagamentos sejam intermediados por plataforma sediada no exterior" e representem ingresso de divisas;
  - quando não for possível determinar onde o serviço gera resultado, a receita entra no PGDAS-D como "Receitas no mercado interno";
  - a consulta é "PARCIALMENTE VINCULADA ÀS SOLUÇÕES DE CONSULTA COSIT Nº 78, DE 20 DE MARÇO DE 2019, E Nº 31, DE 14 DE JULHO DE 2022".
  - Fonte: [IBET, reprodução da SC Cosit 185/2025](https://www.ibet.com.br/sc-185-2025-simples-nacional-exportacao-de-servico-nao-configuracao-hipotese-veiculacao-de-videos-e-anuncios-quando-visualizados-no-brasil/) (acesso 30/11/2026). A página da IBET tem um link para o DOU com outro número, o que precisa ser conferido no DOU oficial.
- **Resumos secundários da SC 185/2025:**
  - uma busca resumiu que a consulta admite dividir as receitas entre mercado interno e externo se a origem das visualizações for comprovada **pelos relatórios da própria plataforma**;
  - outra fonte diz que, sem essa separação, tudo é receita interna.
  - Fonte: [Rota da Jurisprudência](https://rotadajurisprudencia.com.br/?p=1409) **[secundária, resumo de busca]**. Não confirmei na íntegra a menção a "relatórios da plataforma".
- **ISS (LC 116/2003):**
  - art. 2º: "O imposto não incide sobre: I – as exportações de serviços para o exterior do País";
  - parágrafo único: "Não se enquadram no disposto no inciso I os serviços desenvolvidos no Brasil, cujo resultado aqui se verifique, ainda que o pagamento seja feito por residente no exterior".
  - Fonte: [LC 116/2003](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp116.htm) (acesso 30/11/2026)
- **Itens da lista da LC 116 que um município poderia usar** para enquadrar a receita doméstica:
  - **17.25**: "Inserção de textos, desenhos e outros materiais de propaganda e publicidade, em qualquer meio…";
  - **1.09**: "Disponibilização, sem cessão definitiva, de conteúdos de áudio, vídeo, imagem e texto por meio da internet…";
  - **13.03**: "Fotografia e cinematografia…".
  - O ISS varia de 2% (art. 8º-A) a 5% (art. 8º, II).
  - Fonte: [LC 116/2003](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp116.htm) (acesso 30/11/2026)
- **PIS e COFINS fora do Simples (MP 2.158-35/2001, art. 14):** são isentas da COFINS as receitas "III - dos serviços prestados a pessoa física ou jurídica residente ou domiciliada no exterior, cujo pagamento represente ingresso de divisas". O §1º estende a isenção ao PIS/Pasep. — [MP 2.158-35/2001](https://www.planalto.gov.br/ccivil_03/mpv/2158-35.htm) (acesso 30/11/2026)
- **Parecer Normativo Cosit nº 1/2018** (de 11/10/2018 ou 16/10/2018; as fontes divergem):
  - define o conceito federal de exportação de serviços, com critério ligado ao local do resultado;
  - rejeita a tese do STJ no caso GE Celma (REsp 831.124).
  - Fontes: [Felsberg](https://www.felsberg.com.br/receita-federal-interpreta-conceito-de-exportacao-de-servicos-parecer-normativo-cosit-n-01-18/); [IBET](https://www.ibet.com.br/cosit-adota-interpretacao-teleologica-para-definir-exportacao-de-servicos/); [EY](https://globaltaxnews.ey.com/news/2018-6281-brazilian-tax-authorities-provide-guidelines-for-classifying-a-transaction-as-an-export-of-services) **[secundárias, resumo de busca]**
- **Fonte secundária que trata todo o AdSense como exportação:** a Contabilidade Zen (abril de 2026) diz que o ISS é "em geral isento" e que PIS e COFINS são isentos. O artigo não cita a SC 185/2025. — [Contabilidade Zen](https://www.contabilidadezen.com.br/blog/contabilidade-youtuber-creator-digital-pj-2026/) **[secundária; contradiz a SC 185/2025]**

### Inferences
- **Como aplicar na prática no Simples.** Separar mensalmente a receita por país de visualização, usando os relatórios de receita por geografia do YouTube Studio/Analytics:
  - visualizações no Brasil: **mercado interno**, com ISS, PIS e COFINS dentro do DAS;
  - visualizações no exterior: **exportação**, sem ISS, PIS e COFINS;
  - arquivar os relatórios mensais como prova.
  - Validar com contador a metodologia de rateio, já que o relatório do YouTube estima a receita por país.
- **Lucro Presumido.** A SC 185/2025 vale formalmente para o Simples, mas o raciocínio do "resultado no Brasil" é o mesmo do Parecer Normativo Cosit 1/2018 e do parágrafo único da LC 116. Por isso, é provável que a Receita aplique o mesmo critério para PIS e COFINS, e os municípios para o ISS.
- **Prefeituras.** Para o ISS, cada prefeitura tem sua própria interpretação. A SC da Receita não vincula municípios. Ainda assim, adotar a mesma segregação reduz o risco.
- **Resultado econômico.** Um canal em PT-BR com mais de 80% das visualizações no Brasil vai tributar a maior parte da receita como **mercado interno** (6% na 1ª faixa do Anexo III). A parte estrangeira paga cerca de 3,05% no Brasil, mas sofre **30% de retenção dos EUA** na fatia americana. Um canal internacional (em inglês, por exemplo) tem mais receita de exportação, porém mais retenção americana.

### Gaps
- **Fundamentação completa:** não obtive o texto completo da SC 185/2025, só a ementa, nem das SC Cosit 78/2019 e 31/2022. A página oficial da Receita (SIJUT) não abriu fora do navegador.
- **Municípios:** não pesquisei posições municipais específicas, como pareceres de São Paulo ou de outra cidade, sobre o ISS da receita de YouTube.

---

## 6. Como fica a reforma tributária (EC 132/2023 e LC 214/2025): fase de teste em 2026 e exportação de serviços a partir de 2027?

### Takeaway
**Em 2026:**
- CBS de **0,9%** e IBS de **0,1%** em caráter de teste;
- quem cumpre as obrigações acessórias fica **dispensado de pagar**;
- as alíquotas **não se aplicam ao Simples**.

**A partir de 2027:**
- PIS e COFINS são extintos (LC 214, art. 542);
- a CBS entra com alíquota cheia, menos 0,1 ponto percentual, em 2027 e 2028;
- o IBS fica em 0,05% estadual + 0,05% municipal em 2027 e 2028;
- as exportações de serviços são **imunes** a IBS e CBS (art. 79).

Pela redação dada pela **LC 227/2026**, há "consumo no exterior" quando **o adquirente e o destinatário estão no exterior** (art. 80, §1º-A, II). Esse critério pode ser mais favorável que o do "resultado" usado hoje. Por outro lado, o §5º limita a exportação à parte consumida fora do País quando o fornecimento é concomitante. **Interpretação ainda aberta; validar com contador.**

Empresas do Simples poderão **optar por pagar IBS e CBS fora do DAS**, por semestre, com escolha em setembro (para o 1º semestre) e março (para o 2º).

### Cited Findings
- **Alíquotas de teste e dispensa em 2026:**
  - art. 343: IBS de 0,1% em 2026;
  - art. 346: CBS de 0,9% em 2026;
  - art. 348, I e II: o valor pago compensa PIS e COFINS ou é ressarcido;
  - art. 348, III, "c": as alíquotas "não serão aplicadas em relação às operações dos contribuintes optantes pelo Simples Nacional";
  - art. 348, §1º: "Fica dispensado o recolhimento do IBS e da CBS relativo aos fatos geradores ocorridos no período … em relação aos sujeitos passivos que cumprirem as obrigações acessórias";
  - art. 348, §§3º e 4º, incluídos pela LC 227/2026: em caso de autuação por descumprimento de obrigação acessória em 2026, há prazo de 60 dias para regularizar, com extinção da penalidade.
  - Fonte: [LC 214/2025 compilada](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm) (acesso 30/11/2026)
- **2027 e 2028:**
  - art. 344: IBS de 0,05% estadual + 0,05% municipal;
  - art. 347: CBS na alíquota de referência "reduzida em 0,1 ponto percentual";
  - art. 349: a alíquota de referência é fixada por resolução do Senado.
  - Fonte: [LC 214/2025](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm) (acesso 30/11/2026)
- **Fim de PIS e COFINS:** o art. 542 revoga "a partir de 1º de janeiro de 2027" dispositivos da LC 7/1970 (PIS) e da LC 70/1991 (COFINS), entre outros. — [LC 214/2025](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm) (acesso 30/11/2026)
- **Imunidade das exportações (art. 79):** "São imunes ao IBS e à CBS as exportações de bens e de serviços para o exterior…", garantida a manutenção dos créditos. — [LC 214/2025](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm) (acesso 30/11/2026)
- **Conceito de exportação de serviço (art. 80):**
  - caput: "considera-se exportação de serviço ou de bem imaterial, inclusive direitos, o fornecimento para residente ou domiciliado no exterior e consumo no exterior";
  - §1º-A, incluído pela LC 227/2026: "Considera-se consumo no exterior … o fornecimento: I - cujo local da operação não seja no País, nos termos dos incisos II a IX do caput do art. 11…; ou II - em que o **adquirente e o destinatário sejam residentes ou domiciliados no exterior**, nos demais casos";
  - os §§2º, 3º e 6º originais foram revogados pela LC 227/2026, incluindo a presunção do domicílio do adquirente;
  - §5º: "Na hipótese de haver fornecimento … concomitantemente no território nacional e no exterior, apenas a parcela cuja execução ou consumo ocorrer no exterior será considerada exportação".
  - Fonte: [LC 214/2025, art. 80](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm) (acesso 30/11/2026)
- **Opção do Simples pelo regime regular de IBS e CBS:** texto do art. 13 da LC 123 incluído pela LC 214 e alterado pela LC 227/2026:
  - "É facultado ao optante pelo Simples Nacional apurar e recolher o IBS e a CBS de acordo com o regime regular…";
  - a opção vale "para os semestres iniciados em janeiro e julho de cada ano, sendo irretratável para cada um desses períodos, devendo ser exercida nos meses de **setembro e março** imediatamente anteriores a cada semestre".
  - Fonte: [LC 214/2025, alterações à LC 123](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm) (acesso 30/11/2026)
- **Notas na LC 123 compilada:** a compilação do Planalto mostra notas "Vide Lei Complementar nº 214, de 2025" e "Vide Lei Complementar nº 227, de 2026" nos Anexos III e V e no §14 do art. 18. Isso indica que a repartição do DAS será ajustada para CBS e IBS no lugar de PIS, COFINS e ISS. — [LC 123/2006](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm) (acesso 30/11/2026)

### Inferences
- **2026.** Para uma empresa do **Simples**, nada muda na prática. Uma empresa do **Lucro Presumido** precisa destacar CBS e IBS no documento fiscal para ficar dispensada do pagamento. Validar com contador.
- **A partir de 2027, a receita de AdSense ligada a visualizações no exterior** continua desonerada: era isenção de PIS, COFINS e ISS e passa a ser imunidade de CBS e IBS.
- **A partir de 2027, a parte de visualizações no Brasil:**
  - pelo novo §1º-A, II, pode-se defender que o Google (adquirente no exterior) também é o "destinatário" e que toda a receita seria exportação;
  - a Receita pode usar o §5º (consumo concomitante) para manter o rateio por país de visualização, como na SC 185/2025;
  - não há solução de consulta sobre isso ainda. **Validar com contador.**
- **Opção pelo IBS e CBS fora do DAS.** O prazo de setembro de 2026, para o 1º semestre de 2027, **já passou**. A próxima janela é março de 2027, para o 2º semestre de 2027. Para uma receita predominantemente exportada, a opção tem pouca relevância. Para a agência com clientes PJ brasileiros, a opção pode ajudar o cliente a aproveitar créditos. Decidir com o contador.

### Gaps
- **Alíquota de referência da CBS:** não confirmei se o Senado já fixou a alíquota de 2027.
- **ISS na transição:** não reli os dispositivos da EC 132/2023 (ADCT) sobre a redução gradual do ISS de 2029 a 2032.
- **LC 227/2026:** não li a lei diretamente, só as alterações que ela fez, refletidas na LC 214 e na LC 123 compiladas.
- **Repartição do DAS a partir de 2027:** não detalhei a nova repartição dos Anexos III e V.

---

## 7. A agência de web existente pode só incluir um CNAE e receber a receita do YouTube, ou é melhor abrir outra empresa? Quais as obrigações e os custos, e o que recomendam os contadores?

### Takeaway
**Juridicamente, é possível incluir o CNAE 5911-1/99 na agência**, se ela for ME/EPP no Simples ou estiver no Lucro Presumido. Há três efeitos colaterais:
1. a receita do YouTube **soma-se ao RBT12** e pode subir a faixa de **todos** os serviços da agência;
2. se os serviços de web dependem do **fator R** para ficar no Anexo III, a receita nova **sem folha correspondente reduz a razão folha/receita** e pode jogá-los para o **Anexo V**;
3. se a agência for **MEI**, não pode incluir produção audiovisual e teria de virar ME.

Uma **empresa separada** (por exemplo, SLU no Simples, Anexo III) isola o risco e as faixas, mas custa outra contabilidade, de cerca de **R$ 200 a 400 por mês** [secundária]. A decisão depende do anexo atual da agência e da folha. **Validar com contador.**

### Cited Findings
- **Fator R:** o fator R compara "a folha de salários e a receita bruta da pessoa jurídica" (LC 123, art. 18, §5º-J). O cálculo considera "os montantes pagos e auferidos nos doze meses anteriores" (§5º-K). A razão é calculada sobre a **receita bruta total** da empresa. — [LC 123/2006](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm) (acesso 30/11/2026)
- **Sócio em mais de uma empresa do Simples:** não pode se beneficiar do Simples a empresa "de cujo capital participe pessoa física que seja inscrita como empresário ou seja sócia de outra empresa que receba tratamento jurídico diferenciado … desde que a receita bruta global ultrapasse o limite" de R$ 4,8 milhões (LC 123, art. 3º, §4º, III). — [LC 123/2006](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm) (acesso 30/11/2026)
- **Obrigação de nota fiscal no Simples:** as empresas do Simples são obrigadas a "emitir documento fiscal de venda ou prestação de serviço" (LC 123, art. 26, I). — [LC 123/2006](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm) (acesso 30/11/2026)
- **Recomendações e custos segundo contabilidades:**
  - SLU para quem atua sozinho e LTDA para quem tem sócios;
  - CNAE 5911-1/99 como principal;
  - contador de R$ 200–400/mês;
  - custo total do CNPJ de R$ 400–800/mês para faturamento entre R$ 10 mil e R$ 30 mil, incluindo o DAS.
  - Fonte: [Contabilidade Zen](https://www.contabilidadezen.com.br/blog/contabilidade-youtuber-creator-digital-pj-2026/) **[secundária]**
- **Recomendação de outra contabilidade:** declarar como PJ costuma ser "mais vantajoso". — [Contabilizei](https://www.contabilizei.com.br/contabilidade-online/contabilidade-para-youtubers/) **[secundária]**
- **Um CNAE por fonte de receita:** registrar CNAEs secundários compatíveis com o Simples para cada fonte de receita (AdSense, publis, cursos). Um CNAE incompatível pode impedir a opção pelo Simples. — resumo de busca sobre [Tactus](https://www.tactus.com.br/cnae-para-influenciador-digital/) e outras **[secundárias, resumo de busca]**

### Inferences
- **Por cenário de regime da agência:**
  - **MEI:** não pode receber a receita do YouTube como atividade própria. O caminho é desenquadrar para ME, com CNAE 5911-1/99, ou abrir outra empresa.
  - **Simples, serviços de web no Anexo III por fator R ≥ 28%:** incluir a receita do YouTube **sem aumentar a folha** pode baixar o fator R abaixo de 28% e levar **toda a receita de web ao Anexo V**, que começa em 15,5%. Nesse caso, a empresa separada tende a ser melhor. Antes de decidir, calcular com o contador.
  - **Simples, serviços de web já no Anexo III sem depender do fator R:** incluir o CNAE é simples. O custo é a progressão de faixa, pois a receita somada pode passar de R$ 180 mil e levar a alíquota nominal de 6% para 11,2%.
  - **Lucro Presumido:** a receita do YouTube seria tributada a cerca de 11,33% + ISS sobre a parte doméstica (Seção 4). Uma empresa separada no Simples, Anexo III, provavelmente sai mais barata enquanto a receita for pequena.
- **Fatores não tributários a favor de separar:**
  - isola contratos e riscos de conteúdo gerado com IA, como direitos autorais e *strikes*, da agência;
  - facilita uma eventual venda ou sociedade só do canal;
  - deixa a contabilidade da receita em USD mais limpa.
  - **A favor de juntar:** um só contador, uma só conta e menos custo fixo.
- **Empresas separadas com os mesmos sócios** são permitidas no Simples enquanto a receita global somada não passar de R$ 4,8 milhões (art. 3º, §4º, III). No porte em questão, isso não é um problema.

### Gaps
- **Anexo dos serviços da agência:** não verifiquei em qual anexo e CNAE os serviços de desenvolvimento web costumam ficar (Anexo VI da Resolução CGSN 140/2018).
- **Fontes secundárias:** não encontrei fontes independentes e recentes de grandes veículos (Valor, InfoMoney, Exame) sobre o tema.
- **Custos de contabilidade:** os valores vêm de uma única fonte secundária.

---

## 8. Que outros pontos jurídicos e administrativos importam (titularidade do AdSense e da conta de marca, contratos entre sócios, nota fiscal de exportação, regras de câmbio) e qual é o checklist operacional?

### Takeaway
A conta do AdSense para YouTube precisa ser **de quem vai receber e declarar a receita**: o CPF, se for pessoa física, ou o CNPJ, numa conta do tipo empresa, se for PJ. Os dados bancários e fiscais precisam bater com esse titular. Cada canal se liga a **uma** conta AdSense, e o YPP exige verificação em duas etapas e residência em país elegível. Se houver sócios dividindo a receita, o mais seguro é **receber pela PJ** e distribuir lucros. A PJ no Simples deve emitir **documento fiscal** também para a receita de exportação (LC 123, art. 26, I). Os detalhes da NFS-e com tomador estrangeiro devem ser validados com o contador e a prefeitura.

### Cited Findings
- **Requisitos do YPP:**
  - "Vincule uma conta ativa do AdSense para YouTube ao canal ou configure uma no YouTube Studio";
  - se for preciso criar, "crie apenas uma conta nova do AdSense para YouTube";
  - "Você precisa morar em um país ou região onde o Programa de Parcerias do YouTube está disponível";
  - a verificação em duas etapas precisa estar ativa;
  - a página não diz quem deve ser o titular da conta AdSense.
  - Fonte: [YouTube Help, Programa de Parcerias (pt-BR)](https://support.google.com/youtube/answer/72851?hl=pt-BR) (acesso 30/11/2026)
- **Tipo de conta:** a ajuda do YouTube distingue conta "Individual" de conta "Business" para fins de retenção dos EUA. — [YouTube Help 10391362](https://support.google.com/youtube/answer/10391362?hl=en) (acesso 30/11/2026)
- **Nome e documento:** os dados fiscais (nome, CPF ou CNPJ) precisam coincidir com os da conta bancária, ou a transferência pode ser recusada. — [Remessa Online](https://www.remessaonline.com.br/blog/receber-pagamentos-do-google-adsense/) **[secundária, resumo de busca]**
- **Nota fiscal:** as empresas do Simples devem "emitir documento fiscal de venda ou prestação de serviço" (LC 123, art. 26, I). Uma fonte secundária afirma o contrário: que "não é preciso emitir NFS-e" para o AdSense por ser exportação. Isso **contradiz** a obrigação geral do art. 26, I. — [LC 123/2006](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp123.htm); [Contabilidade Zen](https://www.contabilidadezen.com.br/blog/contabilidade-youtuber-creator-digital-pj-2026/) **[secundária]**
- **Câmbio:** o marco cambial da Lei 14.286/2021 facultou manter no exterior os recursos de exportação de serviços (art. 26, que alterou a Lei 11.371/2006). A instituição de câmbio "não poderá exigir do cliente documentos … disponíveis em suas bases de dados ou em bases de dados públicas" (art. 27). — [Lei 14.286/2021](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14286.htm) (acesso 30/11/2026)

### Inferences
- **Titularidade.** Se a receita for da PJ, o **canal**, de preferência como conta de marca (*Brand Account*) com a empresa ou seus sócios como proprietários, e a **conta AdSense para YouTube do tipo empresa** devem estar ambos em nome do CNPJ. A conta bancária também. Receber no CPF e "repassar" para a PJ gera descasamento entre o W-8BEN da PF e a receita da PJ, além de risco de tributação dupla. Não confirmei na ajuda do Google o procedimento para trocar a titularidade de uma conta AdSense de PF para PJ.
- **Sócios.** O AdSense paga a um único titular. Se a receita for recebida numa PF e dividida informalmente, o titular é tributado sobre 100% e o repasse vira problema. Com uma PJ e contrato social ou acordo de sócios que regule a divisão dos lucros, aportes, propriedade do canal, das marcas e dos conteúdos e saída de sócio, o problema se resolve. Validar com advogado ou contador.
- **Nota fiscal de exportação.** Emitir NFS-e mensal com:
  - tomador estrangeiro (a entidade do Google, a confirmar), sem CPF ou CNPJ;
  - indicação de exportação para a parte com visualizações no exterior;
  - nota de serviço no mercado interno para a parte brasileira, se a prefeitura exigir esse tratamento.
  - Valores em reais pela conversão do dia, conforme a regra que o contador indicar. **Validar com contador e prefeitura.** Não confirmei o leiaute da NFS-e nacional para exportação.

#### Checklist operacional (inferência a partir das seções acima; validar com contador)
1. **Escolher quem recebe.** Opções: PF (até cerca de R$ 5 mil por mês o IR é zero em 2026, mas há INSS), ME/SLU nova no Simples (Anexo III, CNAE 5911-1/99) ou a agência atual com CNAE incluído. Antes de decidir, simular o fator R e a faixa da agência. Descartar o MEI para receita de AdSense.
2. **Abrir ou alterar o CNPJ.** CNAE principal ou secundário 5911-1/99; conferir que o CNAE está no Anexo III e é compatível com o Simples.
3. **Contas Google.** Canal como conta de marca, com proprietários definidos; verificação em duas etapas ativa; **uma** conta AdSense para YouTube do tipo correto (Individual ou Business) no nome do titular fiscal.
4. **Informações fiscais dos EUA.** Enviar o **W-8BEN** (PF) ou o **W-8BEN-E** (PJ) antes do primeiro pagamento, sem pedir benefício de tratado, porque o Brasil não tem. Conferir o status "Approved" e acompanhar a renovação no fim do 3º ano-calendário.
5. **Forma de pagamento.** Wire para conta em **banco no Brasil** em nome do titular, com SWIFT brasileiro. Comparar o VET com o do Hyperwallet. Pedir que o contrato de câmbio seja classificado como **receita de exportação de serviços** (IOF zero), se cabível, ou aceitar 0,38%.
6. **Rotina mensal:**
   - baixar o extrato de pagamentos do AdSense e o relatório de receita **por país** do YouTube Analytics;
   - segregar a receita entre Brasil (mercado interno) e exterior (exportação);
   - PJ: apurar o PGDAS-D com a segregação (LC 123, art. 18, §4º-A, IV);
   - PF: pagar o carnê-leão (DARF 0190) até o último dia útil do mês seguinte, convertendo pelo dólar de compra do BCB do último dia útil da 1ª quinzena do mês anterior.
7. **Nota fiscal.** PJ: emitir NFS-e de exportação (e, se for o caso, de mercado interno) para cada pagamento.
8. **Anual:**
   - guardar o **1042-S** (até 14 de abril);
   - PF: compensar o IR dos EUA no carnê-leão e na declaração anual (pergunta 142 do P&R);
   - PJ: tratar o IR dos EUA como custo;
   - declarar saldos no exterior, se houver.
9. **Reforma.** Em 2027 não há mudança relevante para a parte exportada (imunidade). Acompanhar uma possível solução de consulta sobre o §1º-A do art. 80 da LC 214. Decidir até **março de 2027** se a PJ opta por IBS e CBS fora do DAS no 2º semestre de 2027.
10. **Pró-labore e dividendos.** Definir o pró-labore do sócio, com INSS, e distribuir lucros isentos até R$ 50 mil por mês por sócio (Lei 15.270/2025).

### Gaps
- **Titularidade no Google:** não encontrei na ajuda do Google uma regra explícita de "titular do AdSense = titular do canal", nem o procedimento para trocar uma conta AdSense de PF para PJ.
- **NFS-e de exportação:** não pesquisei o leiaute da NFS-e nacional para tomador estrangeiro, nem exigências municipais específicas.
- **Contratos:** não pesquisei modelos de acordo de sócios específicos para canais.
