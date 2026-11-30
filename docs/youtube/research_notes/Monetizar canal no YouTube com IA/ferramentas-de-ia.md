# Ferramentas de IA para produzir conteúdo no YouTube (fim de 2026): o que fazem, quanto custam e o que os termos permitem

> Verificação feita em 30/11/2026. Todas as fontes foram acessadas em 30/11/2026 (marcado como "acesso 30/11/2026"). Trechos de termos de uso estão no idioma original, entre aspas, com a URL. "Não confirmei" quer dizer que não consegui verificar em fonte primária ou confiável. Fonte "secundária" é blog, agregador ou rastreador, não o próprio fornecedor. Câmbio usado nas conversões: US$ 1 = R$ 5,55 (fechamento de 27/11/2026; ver seção 7). Preços e termos mudam com frequência; tudo vale "na data de acesso".

## 1. Geradores de vídeo: quais importam no fim de 2026, o que fazem, quanto custam, direitos comerciais, restrições e marcas d'água

### Takeaway
O mapa mudou muito em 2026. O Sora (app e API) foi encerrado. O topo do ranking cego da Artificial Analysis (texto para vídeo com áudio) agora tem Wan 3.0, MiniMax H3, Seedance 2.5, Gemini Omni Flash 1.2, FLUX 3 e Kling 4.0. O Veo 3.1 caiu para o 30º lugar, e Runway, Luma e Midjourney nem aparecem nesse ranking. Para um canal que quer monetizar, os candidatos práticos são:
- **Gemini Omni Flash 1.2:** barato (cerca de US$ 0,07 a 0,10 por segundo) e bem ranqueado, mas o SynthID e o C2PA são obrigatórios, o que leva a um rótulo de IA permanente no YouTube.
- **Kling 4.0:** só o plano pago permite uso comercial e a remoção da marca.
- **Runway:** os termos não restringem o uso comercial, mas a licença de treino sobre o que você envia e gera é ampla.
- **Pika e Luma:** uso comercial só nos planos pagos.

MiniMax/Hailuo e Seedance têm risco jurídico alto: há processo e notificações de estúdios de Hollywood.

### Cited Findings

#### Panorama: ranking de qualidade
- **Ranking AA-Video-T2V v2.1** (texto para vídeo com áudio, votos cegos em pares, intervalo de 95% de ±12 a ±16 pontos). O "preço/min" é o custo de gerar 1 minuto em 1080p na API do próprio criador. — [Artificial Analysis, AA-Video-T2V v2.1](https://artificialanalysis.ai/video/leaderboard/text-to-video) (acesso 30/11/2026)

  | Posição | Modelo (lançamento) | Elo | Preço/min |
  |---|---|---|---|
  | 1º | Wan 3.0 (Alibaba, ago/2026) | 1175 | US$ 12,00 |
  | 2º | Utopai X | — | sem API |
  | 3º | MiniMax H3 768p | — | US$ 4,80 |
  | 5º | Dreamina Seedance 2.5 (ByteDance) | — | US$ 34,12 |
  | 6º | Gemini Omni Flash 1.2 (Google, nov/2026) | 1152 | US$ 6,26 |
  | 7º | FLUX 3 Max (Black Forest Labs, via Fal) | — | US$ 8,70 |
  | 8º | MAGI-2 | — | US$ 4,80 |
  | 9º | HeyGen Video 1 | — | US$ 2,40 |
  | 11º | Kling 4.0 (out/2026) | 1145 | US$ 12,60 |
  | 17º | Pika H3 Flex | — | US$ 2,10 |
  | 20º | Grok Imagine Video 1.5 | — | US$ 15,00 |
  | 26º e 27º | Kling 3.0 | — | — |
  | 30º | Veo 3.1 | 965 | US$ 24,00 |
  | 31º | Veo 3.1 Fast | — | US$ 7,20 |
  | 32º | Veo 3.1 Lite | — | US$ 4,80 |
  | 33º a 38º | LTX-2.5 e LTX-2.3 | — | — |

  Runway, Luma (Ray), Midjourney vídeo, Hailuo (como marca), Sora e HunyuanVideo não aparecem nesse ranking.

#### OpenAI Sora 2: encerrado
- A documentação oficial diz: "The Sora 2 models and Videos API were shut down on September 24, 2026 and are no longer available." e "There is no one-to-one replacement API." O último preço era US$ 0,10/s (sora-2, 720p). O sora-2-pro custava US$ 0,30, 0,50 e 0,70 conforme a resolução. — [OpenAI Developers, sora-2](https://developers.openai.com/api/docs/models/sora-2) (acesso 30/11/2026)
- **O app foi encerrado em 2026.** O fim do app social foi anunciado em 24/03/2026 ([TechCrunch](https://techcrunch.com/2026/03/24/openais-sora-was-the-creepiest-app-on-your-phone-now-its-shutting-down/), acesso 30/11/2026). App e web fecharam em 26/04/2026, segundo a [Wikipedia, Sora](https://en.wikipedia.org/wiki/Sora_(text-to-video_model)) (acesso 30/11/2026).
- **Relançamento:** a mesma Wikipedia diz que a OpenAI anunciou "relançar o Sora 2 em 1º/12/2026". Não confirmei em nenhuma outra fonte.
- **Parceria com a Disney:** a Disney tinha licenciado personagens para o Sora ([TheWrap](https://thewrap.com/industry-news/public-policy-legal/disney-bytedance-seedance-cease-and-desist/), acesso 30/11/2026). Resumos secundários dizem que essa licença acabou junto com o app. Não confirmei em fonte primária.

#### Google: Gemini Omni e Veo 3.1
- **Lançamento do Gemini Omni:** anunciado no Google I/O em 19/05/2026. É uma família multimodal que gera e edita vídeo a partir de texto, imagem, áudio e vídeo, e não é um modelo Veo. — [Dataconomy](https://dataconomy.com/2026/05/20/google-gemini-omni-video-creation-launch/) e [TechTimes](https://www.techtimes.com/articles/316859/20260519/google-launches-gemini-omni-video-model-holds-back-its-riskiest-feature.htm) (acesso 30/11/2026)
- **Recurso de avatar retido:** o Google segurou o "avatar mode", o recurso mais arriscado, no lançamento. — [TNW](https://thenextweb.com/news/google-gemini-omni-flash-video-model-io-2026) (acesso 30/11/2026)
- **Preço do Omni na API (Google AI Studio):** — [Google AI Studio, Pricing](https://aistudio.google.com/docs/pricing) (acesso 30/11/2026)
  - Omni 1.2 Flash: US$ 12,00 por 1M de tokens de saída de vídeo.
    - Equivale a cerca de US$ 0,07/s em 720p, US$ 0,104/s em 1080p com upsampling e US$ 0,209/s em 4K com upsampling.
    - A entrada custa US$ 1,50 por 1M. O áudio está incluído.
    - Não há nível gratuito.
  - Omni 1.1 Flash: US$ 17,50 por 1M (cerca de US$ 0,10/s). A partir de 03/12/2026 passa a rotear e cobrar como o 1.2.
  - O AA lista o Omni 1.2 a US$ 6,26/min, ou US$ 0,104/s, o que é consistente.
- **Preço do Veo 3.1 por segundo, com áudio** (página do Google lida por terceiro em 11/09/2026). Não há nível gratuito. Não consegui extrair a seção do Veo da página oficial; os valores por minuto do AA (US$ 24,00, 7,20 e 4,80 em 1080p) são consistentes. — [BenchLM, Veo 3.1 API pricing](https://benchlm.ai/media-pricing/veo) (acesso 30/11/2026)

  | Modelo | 720p | 1080p | 4K |
  |---|---|---|---|
  | Veo 3.1 Standard | US$ 0,40 | US$ 0,40 | US$ 0,60 |
  | Veo 3.1 Fast | US$ 0,10 | US$ 0,12 | US$ 0,30 |
  | Veo 3.1 Lite | US$ 0,05 | US$ 0,08 | — |

- **Planos de consumidor no Brasil:** o Gemini Omni Flash está no Flow nos três planos. A página não informa quantos créditos cada clipe consome. — [Google, Planos Gemini Brasil](https://gemini.google/br/subscriptions/?hl=pt-BR) (acesso 30/11/2026)

  | Plano | Preço mensal | Créditos do Flow | Vídeo citado na página |
  |---|---|---|---|
  | Google AI Plus | R$ 24,99 | 200 | — |
  | Google AI Pro | R$ 96,99 | 1.000 | Veo 3.1 Lite "para testes" |
  | Google AI Ultra | a partir de R$ 779,90 | 10.000 | Veo 3.1 |
  | Google AI Ultra (máximo) | R$ 999,90 | 25.000 | Veo 3.1 |

- **Duração dos clipes:**
  - No app YouTube Create, o Omni gera clipes "up to 10 seconds" ([YouTube Help 16631240](https://support.google.com/youtube/answer/16631240?hl=en), acesso 30/11/2026).
  - A Luma lista o Omni Flash com 3 a 10 s ([Luma Pricing](https://lumalabs.ai/pricing), acesso 30/11/2026).
  - Há relatos de clipes de 15 s no 1.2 (05/11/2026), mas vêm de cobertura secundária. Não confirmei.
- **Termos do Google para consumidores** (vigentes desde 30/07/2026, "Effective July 30, 2026"): — [Google Terms of Service](https://policies.google.com/terms?hl=en-US) (acesso 30/11/2026)
  - Sobre o conteúdo original gerado: "Google won't claim ownership over that content".
  - É proibido: "using AI-generated content from our services to develop machine learning models or related AI technology".
  - A cláusula de indenização vale só "For business users and organizations only".
- **Termos antigos de IA generativa:** os "Generative AI Additional Terms" (última modificação em 09/08/2023) deixaram de valer em 22/05/2024, exceto para parceiros com contrato que os cite. — [Google, Generative AI Additional Terms](https://policies.google.com/terms/generative-ai) (acesso 30/11/2026)

#### Kling (Kuaishou): Kling 4.0
- **Termos de Serviço** (vigentes desde 21/04/2026): — [Kling AI Terms of Service](https://kling.ai/docs/user-policy) (acesso 30/11/2026)
  - §4.4: "You own all intellectual property rights and other proprietary interests in and to the Content under applicable law".
  - §4.5: "you shall label the Output interface with the brand and logo involved", salvo permissão escrita. Se a marca não puder ser aplicada, o usuário deve "prominently indicate that the Output is generated by" Kling AI.
  - §4.6: "without our written permission, you may not use, reproduce, distribute, and create derivative works of" the Output. A restrição alcança o uso comercial.
  - §4.7.1: o usuário concede ao Kling uma "non-exclusive, royalty-free right and license during the operational period of its business" sobre o que envia e o que gera.
  - §4.7.3(f): o Kling pode usar o conteúdo para "create, test, improve, train, or otherwise develop the artificial intelligence or machine learning models".
  - §2.1(a): proíbe menores de 13 anos.
  - §3.1(p): proíbe material que "does or may infringe any copyright, trademark or other intellectual property".
  - §6.1 e §4.3: citam direitos de imagem, reputação, privacidade e personalidade.
- **Termos de Serviço Pago** (datados de 10/10/2026, citados por terceiro; a página oficial não renderizou para mim): — [CanSellThis, Kling](https://cansellthis.com/tools/kling/), citando [kling.ai/docs/payment-policy](https://kling.ai/docs/payment-policy) (acesso 30/11/2026)
  - "KLING AI members' use of the Output for commercial purposes is not restricted." A única exceção é criar produtos concorrentes.
  - "each member holds exclusive rights and interests of removing brand watermarks".
- **Conflito sobre o plano gratuito:** um site afirma que um FAQ de publicidade do Kling diz que clipes do plano gratuito "can be used for commercial purposes", o que contradiz os termos. — [AdTestBench](https://adtestbench.com/tools/kling/) (acesso 30/11/2026)
- **Preços dos planos (divergentes):** um agregador, com checagem em 12/11/2026, cita Standard US$ 10/mês (660 créditos), Pro US$ 37 (3.000), Premier a partir de US$ 92 (8.000) e Ultra+ US$ 619 (57.000). Não confirmei na página oficial. — [Zemith](https://www.zemith.com/learn/kling-pricing) (acesso 30/11/2026)
- **Créditos por clipe:** o Kling não publicou quantos créditos um vídeo do Kling 4.0 consome. — [Wireflow](https://www.wireflow.ai/blog/kling-4-0-pricing) (acesso 30/11/2026)

#### Runway
- **Planos (página oficial, cobrança anual):** — [Runway Pricing](https://runway.com/pricing) (acesso 30/11/2026)

  | Plano | Preço/mês (anual) | Promo do 1º ano | Créditos |
  |---|---|---|---|
  | Free | US$ 0 | — | 125, uma única vez |
  | Standard ("No watermarks") | US$ 12 | US$ 8,40 | 625/mês |
  | Pro | US$ 28 | US$ 19,60 | 2.250/mês |
  | Max | US$ 76 | US$ 53,20 | 9.500/mês |

  - Gen-4.5 custa 12 créditos/s e Aleph 2.0 custa 28 créditos/s.
  - A plataforma também oferece Kling 4.0 e Seedance 2.0 Pro.
- **Preços mensais e plano Unlimited (fonte secundária):** US$ 15, 35 e 95. O plano "Unlimited" teria sido encerrado em 01/06/2026. Não confirmei. — [eesel.ai](https://www.eesel.ai/blog/runway-ai-pricing) (acesso 30/11/2026)
- **Termos de Uso** ("Last updated October 23, 2026"): — [Runway Terms of Use](https://runway.com/terms-of-use) (acesso 30/11/2026)
  - §4.4: "The Company does not claim ownership of any of your Inputs or Outputs" e "the Company does not restrict your commercial use of your Outputs".
  - Mas o usuário concede "a non-exclusive, irrevocable, perpetual, worldwide, royalty-free, fully paid, transferable, sublicensable right and license", e "Inputs and Outputs may be used by the Company to train and improve its AI models."
  - §5(i): proíbe conteúdo que "infringes any patent, trademark, trade secret, copyright, right of publicity or other right of any person or entity".
  - §5(v): proíbe "impersonate any person or entity".
  - §4.2: "You may not post or submit for print services a photograph of another person without that person's permission."

#### MiniMax / Hailuo (H3)
- **Ranking:** MiniMax H3 (768p) é o 3º, a US$ 4,80/min. O H3 Max custa US$ 9,60/min. — [AA](https://artificialanalysis.ai/video/leaderboard/text-to-video) (acesso 30/11/2026)
- **Termos de assinatura do Hailuo** (última atualização em 14/07/2025; trecho obtido em resultado de busca): "We do not claim ownership over content you generate and download while on a paid subscription plan. As between you and us, you retain any and all intellectual property rights to such content, including the right to use it for commercial purposes." O Standard custa US$ 14,99/mês, com 1.000 créditos e downloads sem marca d'água. — [Hailuo AI Video Subscription Service Terms](https://hailuoai.video/doc/payment-policy.html) (acesso 30/11/2026)
- **Plano gratuito:** os termos não cobrem o que é gerado no plano gratuito. Guias secundários dizem que esse conteúdo é só para teste pessoal, sem direitos comerciais. Não confirmei. — [WaveSpeed](https://wavespeed.ai/blog/cost-and-billing/hailuo-ai-pricing-2026/) (acesso 30/11/2026)
- **Processo dos estúdios:** Disney, NBCU (Universal) e Warner Bros. Discovery processaram a MiniMax em 16/09/2025, na Califórnia ([Axios](https://www.axios.com/2025/09/16/disney-nbcu-wbd-sue-minimax), acesso 30/11/2026). Um juiz teria negado a moção da MiniMax para extinguir o caso em 22/05/2026 ([CryptoBriefing](https://cryptobriefing.com/minimax-disney-copyright-lawsuit-ai/) e [TechStory](https://techstory.in/disney-universal-and-warner-bros-defeat-minimaxs-bid-in-explosive-ai-copyright-lawsuit/), acesso 30/11/2026). O [Fiund](https://fiund.com/lawsuits/studios-v-minimax) contradiz: dizia não haver decisão até jul/2026.
- **Pesos abertos restritos:** ao abrir os pesos do H3, a MiniMax restringiu o uso livre nos EUA, na UE, no Reino Unido e na Coreia do Sul, citando o litígio. A API e a assinatura paga continuam disponíveis no mundo todo. O Brasil não está na lista de restrições. — [SCMP](https://www.scmp.com/tech/tech-trends/article/3362951/chinas-minimax-curbs-overseas-access-new-ai-video-model-over-copyright-disputes) (acesso 30/11/2026)

#### Luma (Ray3.x)
- **Planos:** Plus custa US$ 30/mês (US$ 25 no anual), com 10.000 créditos e "Commercial use". Pro custa US$ 90 (US$ 75) e Ultra US$ 300 (US$ 250). Team e Enterprise são sob consulta. A página não menciona marca d'água. — [Luma Pricing](https://lumalabs.ai/pricing) (acesso 30/11/2026)
- **Modelos:** os próprios são Ray3.2 e Ray3.14, com clipes de 5 ou 10 s. A Luma também oferece Veo 3.1, Kling 4.0 e 3.0, Seedance 2.5 e 2.0, MiniMax H3, Flux 3 e Gemini Omni Flash.

#### Pika
- **Planos e direitos:** — [Pika Pricing](https://pika.art/pricing) (acesso 30/11/2026)

  | Plano | Preço/mês (anual) | Créditos | Licença comercial |
  |---|---|---|---|
  | Free | US$ 0 | — | Não ("Not included: Commercial license") |
  | Starter | US$ 10 (US$ 8) | 600 | Sim |
  | Creator | US$ 35 (US$ 28) | 2.600 | Sim |
  | Fancy | a partir de US$ 95 (US$ 76) | 8.550 ou mais | Sim |

  - A página diz: "Starter, Creator, Fancy include a commercial license".
  - Sobre marca d'água: "No. Free plan exports have no watermark."
  - O modelo próprio Pika H3 Flex é descrito como "open weights".
- **Ranking:** no AA, o Pika H3 Flex é o 17º, a US$ 2,10/min.

#### Midjourney (vídeo)
- **Duração:** o vídeo do Midjourney parte de uma imagem. Um guia fala em clipes de 5 s extensíveis até 21 s; outro fala em clipes estilizados de 10 s a 60 fps. As fontes são secundárias e conflitantes (uma é blog de concorrente). — [PixVerse blog](https://pixverse.ai/en/blog/midjourney-ai-image-generator-review) e [tech-insider](https://tech-insider.org/how-to-use-midjourney-v8-1-2026/) (acesso 30/11/2026)
- **Preço:** não achei página oficial de preço do vídeo. Não confirmei.

#### ByteDance Seedance 2.x
- **Preço:** o Seedance 2.5 é o 5º no AA, a US$ 34,12/min, o mais caro do top 15. O 2.5 Flash em 720p custa US$ 9,00/min. — [AA](https://artificialanalysis.ai/video/leaderboard/text-to-video) (acesso 30/11/2026)
- **Notificação da Disney (fev/2026):** a Disney enviou uma notificação extrajudicial (cease and desist) acusando a ByteDance de carregar o Seedance 2.0 com personagens Disney, como Spider-Man, Darth Vader e Grogu. — [Axios](https://www.axios.com/2026/02/13/disney-bytedance-seedance) (acesso 30/11/2026)
- **Outras reações:** a Paramount Skydance também notificou. A MPA e o SAG-AFTRA condenaram a ferramenta. — [TechCrunch](https://techcrunch.com/2026/02/15/hollywood-isnt-happy-about-the-new-seedance-2-0-video-generator/) (acesso 30/11/2026)
- **Resposta da ByteDance:** disse que está reforçando as salvaguardas contra uso não autorizado de propriedade intelectual e de imagem. — [NBC News](https://www.nbcnews.com/tech/tech-news/seedance-2-bytedance-copyright-infringement-concerns-hollywood-rcna259173) (acesso 30/11/2026)
- **Antecedente:** a Disney já tinha notificado o Google em dez/2025. — [TheWrap](https://thewrap.com/industry-news/public-policy-legal/disney-bytedance-seedance-cease-and-desist/) (acesso 30/11/2026)

#### Modelos abertos ou com pesos abertos
- **Wan 3.0 não é aberto.** É fechado, só via API, em beta pública desde 06/08/2026 (Alibaba Cloud Model Studio e Qwen Cloud), com 480p a 1080p e clipes de 2 a 30 s. O último modelo principal aberto é o Wan 2.2, sob Apache 2.0. — [Morphic](https://morphic.com/resources/models/wan-3-0), [TNW](https://thenextweb.com/news/alibaba-wan3-video-model-after-share-sale) e [OpenRouter](https://openrouter.ai/alibaba/wan-3.0) (acesso 30/11/2026)
  - Um post do DEV Community afirma que o Wan 3.0 é Apache 2.0. Considero não confiável, porque contradiz as demais fontes.
- **HunyuanVideo** (Tencent Hunyuan Community License): o território licenciado é o mundo, exceto UE, Reino Unido e Coreia do Sul, então o Brasil está dentro. — [Hugging Face, commit da licença](https://huggingface.co/tencent/HunyuanVideo/commit/a4ed25a99d7eb9cf21e12f5fd8052d266f2105fc) e [DeepWiki](https://deepwiki.com/Tencent/HunyuanVideo/5-license-and-legal) (acesso 30/11/2026)
  - Uso, distribuição ou output fora do território não são licenciados.
  - Uma fonte secundária cita um limite de 100M de usuários ativos por mês. Não confirmei no arquivo atual.
- **LTX-2, 2.3 e 2.5** (Lightricks, LTX-2 Community License): — [Hugging Face, LICENSE do LTX-2.3](https://huggingface.co/Lightricks/LTX-2.3/blob/main/LICENSE) e [ScanCode LicenseDB](https://scancode-licensedb.aboutcode.org/ltx-2-cla-2026.LICENSE) (acesso 30/11/2026)
  - O uso comercial é permitido.
  - Entidades com receita anual igual ou acima de US$ 10.000.000, somando afiliadas, precisam de licença paga.
  - Não há exclusão territorial, mas há declarações sobre sanções.
  - No AA, o LTX-2.5 fica entre o 33º e o 35º lugar.
- **Outros pesos abertos:** o Pika H3 Flex (segundo a página da Pika; não verifiquei a licença) e o MiniMax H3 (com restrições em EUA, UE, Reino Unido e Coreia, segundo o [SCMP](https://www.scmp.com/tech/tech-trends/article/3362951/chinas-minimax-curbs-overseas-access-new-ai-video-model-over-copyright-disputes)).

#### Marcas d'água, proveniência e como o YouTube trata isso
- **Google: SynthID e C2PA sempre presentes.** Tudo o que é criado ou editado com o Omni no app Gemini, no Flow ou no YouTube leva o SynthID imperceptível e o C2PA Content Credentials. — [TechRepublic](https://www.techrepublic.com/article/news-google-gemini-visible-watermarks-optional/) e [TechRadar](https://techradar.com/ai-platforms-assistants/gemini/gemini-now-lets-you-turn-off-the-visible-watermark-on-your-ai-creations-heres-how-to-do-it-and-how-your-content-is-still-flagged-as-ai) (acesso 30/11/2026)
  - Desde cerca de ago/2026, a opção "Media Watermark" no Gemini e no Flow permite desligar a marca **visível** em imagens Nano Banana, vídeos Omni e músicas Lyria.
  - O SynthID e o C2PA continuam em todo arquivo, com ou sem a marca visível.
- **Google em 2025:** os vídeos do Veo 3 tinham marca visível, exceto os feitos no Flow por assinantes Ultra, e sempre tinham SynthID. — [Google Blog, 2025](https://blog.google/products/gemini/veo-3-expansion-mobile/) (acesso 30/11/2026)
- **Outras ferramentas:**
  - Kling: quem não é membro deve manter a marca e o logo (§4.5); membros podem remover.
  - Pika: não aplica marca d'água nem no plano gratuito.
  - Runway: o plano Standard lista "No watermarks".
  - Hailuo: downloads sem marca d'água nos planos pagos.
  - Fontes já citadas acima.
- **YouTube, Central de Ajuda:** — [YouTube Help 14328491](https://support.google.com/youtube/answer/14328491?hl=en) (acesso 30/11/2026)
  - **Rótulos automáticos.** O YouTube pode rotular automaticamente três tipos de conteúdo:
    - o que foi "made using YouTube's GenAI tools";
    - o que "contains C2PA metadata";
    - o que "our internal systems detect is AI generated or altered".
  - **Rótulos que não podem ser alterados.** O criador não pode mudar o rótulo de conteúdo feito com as ferramentas de IA do YouTube, de conteúdo com metadados C2PA ou de conteúdo rotulado após revisão manual.
  - **Penalidades.** Quem deixa de divulgar de forma sistemática pode sofrer "suspension from the YouTube Partner Program".
  - **O que não exige divulgação:**
    - animação claramente irreal, como "AI-generated or altered animation of a missile in a fully animated video";
    - uso de IA para criar ou melhorar "outline, script, thumbnail, title, or infographic".
- **Expansão dos rótulos em maio/2026 (cobertura secundária):** os rótulos automáticos chegaram a Shorts e vídeos longos, com leitura de C2PA e SynthID. No Shorts aparecem sobrepostos ao vídeo; nos vídeos longos, abaixo do player. Não acessei o post oficial do YouTube. — [MLQ](https://mlq.ai/news/youtube-launches-automatic-ai-labels-for-shorts-and-long-form-video/) e [StudioGlobal](https://www.studioglobal.ai/discover/answers/what-new-automatic-ai-detection-and-labeling-system-6a176b92d7e924f2190b3114) (acesso 30/11/2026)
- **Página oficial "How YouTube Works":** "Labels for photorealistic and meaningfully altered AI content may appear on the video player for Shorts." — [YouTube, How YouTube Works: AI](https://www.youtube.com/howyoutubeworks/ai/) (acesso 30/11/2026)

### Inferences
- **O Sora saiu da lista.** Fluxos de trabalho, tutoriais e orçamentos baseados nele estão obsoletos. O fato de ter sido encerrado menos de 6 meses após o lançamento mostra o risco de depender de um fornecedor: é bom manter os personagens e o storyboard independentes de uma ferramenta.
- **O Omni domina em custo-benefício.** O Gemini Omni Flash 1.2 entrega qualidade de top 6 a cerca de 1/4 do preço do Veo 3.1 Standard, que está em 30º. Para conteúdo ilustrado ou animado, o Veo 3.1 Standard não se justifica.
- **Ferramentas do Google geram rótulo permanente.** Tudo o que sai do Google carrega C2PA e SynthID. Pela regra da Central de Ajuda, o conteúdo com C2PA recebe rótulo que não pode ser alterado, mesmo animação irreal que, pelas próprias regras, não precisaria de divulgação.
  - Remover os metadados ou a marca de proveniência de propósito não é recomendável: soa como tentativa de enganar e contraria o espírito da política.
  - O efeito do rótulo na monetização ou no alcance não foi confirmado aqui (outro pesquisador cobre as políticas do YouTube).
- **Kling: só com assinatura paga.** Gerar tudo como membro pago e guardar notas fiscais e registros. Pelos termos, quem não é membro não pode usar comercialmente nem tirar a marca.
- **Runway e Kling treinam com o que você envia.** Ambos se reservam licença ampla para treinar com entradas e saídas. Enviar a "bíblia" de personagens originais a essas ferramentas significa licenciar esse material para treino.
- **Lista curta para uma agência pequena, priorizando risco jurídico baixo e custo:**
  1. Gemini Omni Flash 1.2, via API ou Flow.
  2. Kling 4.0, no plano pago.
  3. Runway, para edição e transformações com Aleph.
  4. Pika H3 Flex, o mais barato, só no plano pago.
  5. LTX-2.5 rodando em máquina própria, a opção aberta com licença comercial até US$ 10M de receita.
- **Evitar ou limitar:**
  - Seedance: risco de propriedade intelectual e preço alto.
  - MiniMax/Hailuo: litígio ativo, o que pesa no risco de reputação, sobretudo em canal infantil.
  - Veo 3.1 Standard: caro e mal ranqueado.
- **Ambiguidade no HunyuanVideo:** a cláusula que deixa sem licença o output "fora do território" cria dúvida para vídeos assistidos na UE e no Reino Unido. O risco não é quantificável aqui.

### Gaps
- Não consegui ler a seção de preços do Veo na página oficial (usei o BenchLM e o AA, que coincidem).
- Os créditos do Flow consumidos por clipe de Omni ou Veo não aparecem na página de planos do Brasil, então não dá para comparar o custo da assinatura com o da API.
- **Duração máxima por clipe:**
  - Wan 3.0: 2 a 30 s, segundo o OpenRouter.
  - Kling 4.0, MiniMax H3 e Omni 1.2 via API: não confirmei. O relato de 15 s no Omni 1.2 é secundário.
- Os preços oficiais dos planos do Kling e os créditos por clipe do Kling 4.0 não foram confirmados.
- **Termos que não li:**
  - a política de uso proibido de IA generativa do Google (o detalhe sobre pessoas reais e menores no Omni e no Veo);
  - os termos da Luma e da Pika sobre propriedade e treino;
  - os termos específicos do vídeo do Midjourney.
- Não consultei o ranking "silent" (sem áudio) do AA, onde Runway, Luma ou Midjourney podem aparecer.
- O relançamento do Sora em 01/12/2026, citado na Wikipedia, não foi confirmado.
- Não confirmei a licença do FLUX 3 (vídeo) nem a do Pika H3 Flex.

## 2. Geradores de imagem e consistência de personagens: termos comerciais, indenização e controvérsias sobre dados de treino

### Takeaway
Para um elenco original recorrente, o caminho mais sólido em 2026 é montar uma folha de personagem e gerar por referência. As opções são:
- Nano Banana 2.x ou Pro, com até 3 imagens de referência no YouTube Create.
- Midjourney V8.2, cujo "Edit Model" aceita até 4 referências e substituiu o Character e o Omni Reference.
- GPT Image 2.x.

Nenhuma ferramenta oferece indenização a um criador pequeno. A Adobe só indeniza clientes enterprise, e apenas para modelos Firefly ou modelos parceiros listados em adendo. A indenização do Google é para clientes empresariais do Cloud e do Workspace. O Midjourney segue réu no processo de Disney e Universal, em fase de produção de provas e sem decisão de mérito em nov/2026. Isso não impede usá-lo para personagens próprios, mas reforça a regra de nunca pedir personagens de terceiros.

### Cited Findings
- **Google Nano Banana (API, preço por imagem no nível padrão).** Não há nível gratuito na API. — [Google AI Studio, Pricing](https://aistudio.google.com/docs/pricing) (acesso 30/11/2026)
  - Nano Banana 2.1: US$ 0,0336 (1K), 0,0504 (2K) e 0,113 (4K). No modo batch, metade.
  - Nano Banana 2 (3.1 Flash Image): US$ 0,067 (1K).
  - Nano Banana Pro (3 Pro Image): US$ 0,134 (1K ou 2K) e 0,24 (4K).
  - O 2.5 Flash Image (US$ 0,039) está depreciado e será desligado em 15/03/2027.
- **Nano Banana no YouTube Create.** Disponível no Brasil, no celular, e experimental para um número limitado de criadores. — [YouTube Help 16631240](https://support.google.com/youtube/answer/16631240?hl=en) (acesso 30/11/2026)
  - Gera imagens a partir de texto e de até 3 imagens de referência.
  - Transforma uma imagem em vídeo de 8 s.
  - É só para maiores de 18 anos.
  - Os prompts precisam estar em inglês ou hindi.
- **Indenização do Google para IA generativa** (blog de 12/10/2023). — [Google Cloud Blog](https://cloud.google.com/blog/products/ai-machine-learning/protecting-customers-with-generative-ai-indemnification) (acesso 30/11/2026)
  - Há duas camadas. A primeira é a "training data indemnity". A segunda cobre "allegations that generated output infringes a third party's intellectual property rights".
  - A segunda só vale "if you didn't try to intentionally create or use generated output to infringe the rights of others".
  - Os serviços cobertos listados são Duet AI no Workspace e no Google Cloud, Vertex AI Search e Conversation, embeddings, captioning e Codey.
  - A página não cita Imagen, Gemini nem consumidores. Os termos que valem estão nos Service Specific Terms.
- **Termos do Google para consumidores:** não reivindicam a propriedade do que é gerado, e a indenização vale só para empresas. — [Google Terms of Service](https://policies.google.com/terms?hl=en-US) (acesso 30/11/2026)
- **Midjourney: uso comercial.**
  - Pelo artigo de ajuda, empresas com faturamento bruto acima de US$ 1.000.000 por ano precisam do plano Pro ou Mega para uso comercial. Obtive isso em resultado de busca; a página retornou HTTP 403 para mim. — [Using Images & Videos Commercially](https://docs.midjourney.com/hc/en-us/articles/27870375276557) (acesso 30/11/2026)
  - Os Termos ([docs.midjourney.com/docs/terms-of-service](https://docs.midjourney.com/docs/terms-of-service)) aparecem na busca com vigência de 27/05/2026, mas também deram 403. **Não consegui citar literalmente a cláusula de propriedade.**
  - Um rastreador de termos marcou a cláusula do limite de receita como "no longer published" e "Withheld, Unverifiable" (correção de 12/10/2026). É um possível sinal de mudança no texto. Não confirmei. — [ConductAtlas](https://conductatlas.com/platform/midjourney/midjourney-terms-of-service/revenue-based-ip-ownership-threshold/) (acesso 30/11/2026)
- **Midjourney: consistência de personagem** (fontes secundárias citando a documentação revisada em 01/09/2026). — [tech-insider](https://tech-insider.org/how-to-use-midjourney-v8-1-2026/) e [guia de Blake Crosley](https://blakecrosley.com/en/guides/midjourney) (acesso 30/11/2026)
  - O V8.2 foi aberto a todos em 27/08/2026, com um "Edit Model" que "replaces Omni Reference, Character Reference, and the Retexture".
  - Aceita até 4 imagens de referência.
  - Para usar o Omni Reference, é preciso ficar no V7.
  - Um guia afirma que não há preservação de identidade entre imagens. Isso conflita com o recurso de referência.
- **Midjourney: planos** (fontes secundárias). Os planos vão de US$ 10 a 120 por mês (Basic a US$ 10, Standard a US$ 30), sem sobretaxa para o V8.2. As imagens podem aparecer na galeria pública, salvo no Pro ou Mega com o modo Stealth (também secundário, não confirmei). — [eesel.ai](https://www.eesel.ai/en/blog/midjourney-pricing) e [DEV](https://dev.to/techsifted/midjourney-pricing-2026-basic-standard-pro-is-the-10-plan-enough-5gmo) (acesso 30/11/2026)
- **Disney e Universal contra o Midjourney** (C.D. Cal., nº 2:25-cv-05275, ajuizado em jun/2025). Todos os rastreadores abaixo são secundários; não consultei o processo diretamente. — [LawsuitSignal](https://lawsuitsignal.com/disney-midjourney-lawsuit/), [TopDisputes](https://topdisputes.com/disputes/disney-universal-v-midjourney) e [LexSummary](https://lexsummary.com/disney-v-midjourney-discovery-ai-training-data-2026/) (acesso 30/11/2026)
  - **Fase:** está na produção de provas, sem decisão de mérito, acordo ou liminar.
  - **Jun/2026:** uma juíza auxiliar acolheu em parte o pedido do Midjourney para obrigar os estúdios a apresentar dados sobre seu próprio uso de IA.
  - **Pedido do Midjourney:** julgamento parcial com base só nas alegações iniciais, citando o caso Cox v. Sony, para reduzir a acusação de infração contributiva.
  - **07/10/2026:** um acordo processual deu aos estúdios acesso aos dados de treino de vídeo do Midjourney.
  - **Cronograma conflitante:** segundo um rastreador, a produção de provas periciais terminaria em 09/11/2026 e as moções seriam apresentadas até 23/11/2026.
- **OpenAI GPT Image.** A página não dá preço por imagem. A propriedade é cedida "if any" (ver seção 5). — [OpenAI API Pricing](https://developers.openai.com/api/docs/pricing) (acesso 30/11/2026)
  - gpt-image-2.6 (sunburst e flare), 2.5 e 2: imagem a US$ 8,00 na entrada e US$ 30,00 na saída, por 1M de tokens.
  - gpt-image-1-mini: US$ 2,50 e 8,00.
- **FLUX (Black Forest Labs):**
  - A FLUX [dev] Non-Commercial License v2.0 (revisada em 25/11/2025) libera os pesos para uso não comercial e fora de produção. — [BFL](https://bfl.ai/legal/non-commercial-license-terms) (acesso 30/11/2026)
  - A central de ajuda responde "Yes" ao uso comercial via API e exige licença comercial para rodar o modelo em produção na própria infraestrutura. — [BFL Help](https://help.bfl.ai/articles/4375863104-can-i-use-the-api-for-a-commercial-application) (acesso 30/11/2026)
  - O klein-4B é Apache 2.0. O uso comercial dos outputs gerados com pesos não comerciais é disputado. — [InVideo, ago/2026](https://invideo.io/blog/flux-ai-image-generator/) (acesso 30/11/2026)
  - Uma reportagem diz que o "FLUX 3 Image Klein" tem uso comercial gratuito para quem fatura menos de US$ 5M. Não confirmei em página da BFL. — [VentureBeat](https://venturebeat.com/technology/black-forest-labs-opens-flux-3-image-klein-weights-with-free-commercial-use-limited-to-smaller-businesses) (acesso 30/11/2026)
- **Ideogram:**
  - Pelos termos, segundo um rastreador: "We do not claim any ownership rights in your User Input or User Output, and we do not restrict your ability to use User Output for your own purposes (including for commercial purposes)", desde que se cumpram as Usage Policies. — [ConductAtlas, Ideogram](https://conductatlas.com/platform/ideogram/ideogram-terms-of-service/user-ownership-of-outputs-and-commercial-use-rights/) (acesso 30/11/2026)
  - O que é gerado no plano gratuito fica público; a geração privada é recurso pago. — [Ideogram FAQ](https://docs.ideogram.ai/faq) (acesso 30/11/2026)
  - Outra fonte diz que o plano gratuito é só para uso não comercial. Há conflito. Não li o [ToS oficial](https://about.ideogram.ai/tos) diretamente.
- **Adobe Firefly:**
  - Os modelos Firefly são treinados com conteúdo licenciado (Adobe Stock) e de domínio público. A Adobe diz: "Adobe provides intellectual property indemnification for enterprise customers for content generated with Adobe Firefly" (trecho via busca). — [Adobe, Firefly approach](https://www.adobe.com/fireflyapproach) (acesso 30/11/2026)
  - A página de modelos parceiros (vigente desde 08/05/2026) diz que recursos "powered or provided by non-Adobe trained models are excluded from the" Firefly IP indemnification (trecho via busca). Um subconjunto, os modelos de imagem e vídeo do Google e da OpenAI, tem cobertura suplementar, mas só se o contrato do cliente remeter a essa página. — [Adobe Partner Models](https://helpx.adobe.com/legal/product-descriptions/partner-model.html) (acesso 30/11/2026)
  - Crítica: o discurso de "commercially safe" é inconsistente com o uso de modelos parceiros. — [Creative Bloq, via Yahoo](https://tech.yahoo.com/ai/articles/adobe-claims-ai-tools-commercially-082734390.html) (acesso 30/11/2026)

### Inferences
- **Fluxo de consistência:** criar uma bíblia de personagens com design humano (esboços, paleta, modelo de giro), gerar variações por referência e guardar prompts, arquivos e datas. Isso serve como prova de contribuição humana e de criação independente.
- **Treinar um modelo próprio exige cuidado.** Os termos do Google proíbem usar outputs "to develop machine learning models", e os termos pagos do Kling proíbem produtos concorrentes. Se a equipe quiser um LoRA para fixar personagens, deve treinar com arte desenhada por humanos ou com outputs de modelos abertos cuja licença permita.
- **Sem seguro para a agência.** Nenhuma indenização se aplica a um criador pequeno. A "segurança" do Firefly fala da origem dos dados de treino, não é um seguro para a agência.
- **Risco do processo contra o Midjourney:** para o usuário final, é indireto (o processo mira a empresa). O risco direto é gerar personagens protegidos de terceiros.
- **Estilo de artistas vivos.** A Lei 9.610/98 não protege "idéias, procedimentos ... métodos" (art. 8º, ver seção 6), mas citar o nome de um artista vivo no prompt aumenta o risco de reputação, de violar a política da ferramenta e de alegação de concorrência desleal. É melhor descrever o estilo com atributos técnicos.

### Gaps
- Não consegui o texto literal da cláusula de propriedade do Midjourney (HTTP 403), nem confirmar Stealth, galeria pública e os preços dos planos Pro e Mega.
- Não li o ToS atual do Ideogram na página primária.
- O preço por imagem do GPT Image 2.6 não foi calculado (a página só traz preço por token).
- Não encontrei nenhum benchmark objetivo de consistência de personagem entre ferramentas.
- Não sei se a indenização atual do Google Cloud cobre Imagen, Gemini e Veo no Vertex AI: a página de 2023 não os lista e não li os Service Specific Terms.
- Um blog menciona um processo da Warner Bros. contra o Midjourney ([picassoia](https://blog.picassoia.com/midjourney-lawsuit-update-disney-universal-and-warner-bros)). Não confirmei data nem situação.
- Não verifiquei os planos individuais do Firefly (preço e créditos).

## 3. Voz, TTS, clonagem e dublagem: ElevenLabs, OpenAI, Google e as regras do YouTube

### Takeaway
A ElevenLabs continua sendo o padrão para narração e clonagem de voz, com três limites:
- O plano gratuito é não comercial. O uso comercial começa no Starter, a US$ 6/mês.
- Clonar a voz de qualquer pessoa viva exige consentimento "explicit and informed".
- Gravações de menores de 18 anos são proibidas, o que é crítico para canal infantil.

Para custo mínimo, o Gemini TTS e o gpt-4o-mini-tts da OpenAI cobram por token, na casa dos centavos. A dublagem automática nativa do YouTube já faz PT→EN, PT→ES e EN→PT, com "expressive speech". No YouTube, usar a voz sintética de uma pessoa real para fazê-la dizer o que não disse exige divulgação e pode levar a remoção por pedido de privacidade.

### Cited Findings
- **ElevenLabs: preços** (página oficial, 30/11/2026, com promoções de Black Friday). — [ElevenLabs Pricing](https://elevenlabs.io/pricing) (acesso 30/11/2026)

  | Plano | Preço/mês | Créditos | Minutos aprox. | Destaques |
  |---|---|---|---|---|
  | Free | US$ 0 | 10.000 | ~10 | Sem licença comercial |
  | Starter | US$ 6 (US$ 1 no 1º mês; US$ 5 no anual) | 30.000 | ~30 | Licença comercial e clonagem instantânea de voz |
  | Creator | US$ 22 (US$ 11 no 1º mês; US$ 18,33 no anual; US$ 99 no 1º ano anual na Black Friday) | 121.000 | ~121 | Clonagem profissional de voz |
  | Pro | US$ 99 | 600.000 | ~600 | — |
  | Scale | US$ 299 | 1.800.000 | — | — |
  | Business | US$ 990 | 6.000.000 | — | — |

  - O minuto extra custa de US$ 0,17 a 0,36, conforme o plano.
  - A dublagem consome 2.000 créditos por minuto com marca d'água e 3.000 sem.
- **ElevenLabs: Termos de Uso** ("Last Updated: 09 October 2026"). — [ElevenLabs Terms of Use](https://elevenlabs.io/terms-of-use) (acesso 30/11/2026)
  - §1(c)(i), plano gratuito: "you may only use the Services for non-commercial purposes".
  - §4(c)(ii): "you retain all rights in and to your Output".
  - §4(d): "we will not commercialize your voice on a standalone basis without your permission to do so".
  - §4(g): garantia de que o conteúdo e os modelos de voz "will not violate any rights of any person or entity".
  - O uso da Voice Library é regido por um adendo separado, o "Voice Library Addendum", que não li.
- **ElevenLabs: Política de Uso** ("Last Updated: 09 October 2026"). — [ElevenLabs Use Policy](https://elevenlabs.io/use-policy) (acesso 30/11/2026)
  - §3 proíbe "Cloning, synthesizing, or impersonating the voice, identity, or likeness of any living individual" "without their explicit and informed consent or other valid authorization".
  - §4 proíbe "Impersonating political candidates or elected officials without authorization".
  - §10 exige: "You must clearly disclose when people are interacting with AI" "where required by law or where failing to do so would materially mislead them".
  - §1 diz: "You may not submit voice recordings of anyone under 18 to create or train a voice model."
- **OpenAI TTS:** — [OpenAI API Pricing](https://developers.openai.com/api/docs/pricing) (acesso 30/11/2026)
  - gpt-4o-mini-tts: US$ 0,60 por 1M de tokens de texto na entrada e US$ 12,00 por 1M de tokens de áudio na saída.
  - tts-1: US$ 15 por 1M de caracteres. tts-1-hd: US$ 30 por 1M de caracteres.
  - Transcrição com gpt-transcribe: US$ 0,0045/min.
- **Google Gemini TTS** (por 1M de tokens). Os modelos de TTS aparecem como "Free of charge" no nível gratuito. — [Google AI Studio, Pricing](https://aistudio.google.com/docs/pricing) (acesso 30/11/2026)

  | Modelo | Até 31/12/2026 | A partir de 01/01/2027 |
  |---|---|---|
  | 3.8 Flash TTS (entrada de texto) | US$ 0,50 | US$ 1,00 |
  | 3.8 Flash TTS (saída de áudio) | US$ 9,00 | US$ 18,00 |
  | 3.8 Flash-Lite TTS (saída de áudio) | US$ 6,00 | US$ 12,00 |

  No modo batch, metade do preço.
- **Dublagem automática do YouTube.** — [YouTube Help 15569972](https://support.google.com/youtube/answer/15569972?hl=en) (acesso 30/11/2026)
  - "This feature is enabled by default for eligible creators."
  - **Português como origem:** o áudio original em português pode ser dublado para inglês (com "expressive speech") e espanhol.
  - **Português como destino:** o áudio original em inglês pode ser dublado para português (com "expressive speech").
  - **Vídeos inelegíveis:** com mais de 120 min, com pouca fala ou com "copyrighted content".
  - **Sincronia labial:** é experimental, para canais selecionados.
  - **Identificação:** o vídeo dublado aparece marcado como "auto-dubbed" na descrição.
  - **Custo:** a página não informa preço.
- **YouTube Create:** o recurso "Edit with AI" faz narração em bengali, inglês, hindi e português. — [YouTube Help 16631240](https://support.google.com/youtube/answer/16631240?hl=en) (acesso 30/11/2026)
- **YouTube, regras de divulgação:** — [YouTube Help 14328491](https://support.google.com/youtube/answer/14328491?hl=en) (acesso 30/11/2026)
  - Divulgação obrigatória: conteúdo que "Makes a real person appear to say or do something they didn't do".
  - Alteração menor: "Cloning one's own voice to create voice overs or dubs".
- **YouTube, pedidos de privacidade e detecção:** — [YouTube, How YouTube Works: AI](https://www.youtube.com/howyoutubeworks/ai/) (acesso 30/11/2026)
  - Qualquer pessoa pode "request the removal of AI-generated or other synthetic or altered content that simulates an identifiable individual". A página diz que "Not all content will be removed" e que paródia e sátira são consideradas.
  - A detecção de semelhança funciona "similarly to Content ID, but for likeness".
  - O YouTube está testando com parceiros a "synthetic-singing identification technology within Content ID".
- **Detecção de semelhança:**
  - Foi lançada oficialmente em 21/10/2025. — [TechCrunch](https://techcrunch.com/2025/10/21/youtubes-likeness-detection-technology-has-officially-launched) (acesso 30/11/2026)
  - Fontes secundárias dizem que o YouTube anunciou em 23/09/2026 que passará a detectar também a voz falada "later in 2026". Não confirmei. — [nofacetube](https://nofacetube.com/rules/youtube-likeness-detection/) e [Quasa](https://quasa.io/insights/youtube-adds-voice-to-likeness-detection-but-removal-is-not-automatic) (acesso 30/11/2026)

### Inferences
- **Canal infantil não pode usar vozes de crianças reais.** Clonar ou treinar com gravações de menores é proibido na ElevenLabs. A saída é usar atores adultos com voz infantil, com contrato escrito e consentimento para clonagem, ou vozes de biblioteca, depois de ler o adendo da Voice Library.
- **Clonar vozes da equipe exige consentimento escrito e específico** (para que uso, por quanto tempo, com que direito de revogação). Imitar vozes de celebridades ou de personagens, como "a voz da Peppa", é vedado pela política e arriscado do ponto de vista de propriedade intelectual e direitos de personalidade.
- **Dublar com o YouTube primeiro.** A dublagem nativa amplia a audiência em inglês e espanhol sem custo extra (a página não fala em cobrança). A ElevenLabs fica para os títulos prioritários, onde a fidelidade da voz importa.
- **Custo de TTS.** No Gemini ou na OpenAI, o custo deve ficar na casa de centavos a poucos dólares por mês para cerca de 250 minutos. A conversão de tokens por minuto de áudio não foi confirmada; ver Gaps.

### Gaps
- Não li o Voice Library Addendum da ElevenLabs (as regras de uso comercial de vozes compartilhadas).
- Não encontrei benchmark confiável da qualidade em PT-BR (ElevenLabs, OpenAI ou Google). É preciso testar.
- Não verifiquei se as políticas de uso da OpenAI exigem informar ao público que a voz é sintética.
- Não verifiquei os preços do Google Cloud TTS (Chirp).
- Não confirmei quantos tokens de áudio por segundo o Gemini TTS e o gpt-4o-mini-tts geram, então não calculei o custo por minuto.
- Os critérios de elegibilidade (exige YPP?) e o custo da dublagem automática não estão na página lida.
- Fica para outro pesquisador ou para o jurídico: direitos de personalidade e LGPD aplicados à voz no Brasil.

## 4. Edição e automação: CapCut, Descript, Adobe, DaVinci Resolve, Canva e as ferramentas nativas do YouTube no Brasil

### Takeaway
O CapCut mantém uma licença ampla sobre o conteúdo do usuário: perpétua, sublicenciável e transferível. A versão dos EUA foi atualizada em 15/04/2026 sob a TikTok USDS Joint Venture, e a versão brasileira não foi verificada. Para uma agência que cria propriedade intelectual própria, a base mais segura é o DaVinci Resolve (gratuito, ou Studio por US$ 295 em pagamento único) mais o Descript para edição por texto. A Adobe só faz diferença se for contratada a indenização enterprise. As ferramentas nativas do YouTube estão disponíveis no Brasil, mas com ressalvas:
- O YouTube Create tem Gemini Omni, Nano Banana e "Edit with AI".
- A dublagem automática também está disponível.
- São recursos experimentais, só no celular, e geram conteúdo com rótulo de IA permanente.

### Cited Findings
- **CapCut: Termos de Serviço** ("Last updated: April 15, 2026"; contratante "TikTok USDS Joint Venture LLC"; "General Terms – All United States Users"). — [CapCut Terms of Service](https://www.capcut.com/clause/terms-of-service) (acesso 30/11/2026)
  - **Licença:** o usuário concede a "TikTok USDS Joint Venture and our affiliates, agents, services providers, partners and other connected third parties" uma "unconditional, non-exclusive, royalty-free, fully transferable, sub-licensable, perpetual and worldwide" license "to use your User Content".
  - **Propriedade:** "We don't own your User Content."
  - **Nome e imagem:** a CapCut pode usar "your username, image and likeness to identify you as the source of any of your User Content", "including for use in sponsored content", e o usuário renuncia, "to the extent permitted by applicable law", a "any and all rights of publicity".
  - **Conteúdo gerado por IA:** não há cláusula sobre a propriedade de outputs de IA. Os termos dizem "You shall be solely responsible for content uploaded to or made by using the Services". Recursos de IA de terceiros seguem "the relevant third-party terms and conditions".
- **Polêmica de 2025:** os novos termos de 2025 geraram reação negativa. Críticos apontaram que a licença já era ampla antes e que é parecida com a de TikTok e Instagram. A CapCut disse que a atualização "did not include any changes to the 'User-generated Content' section". — [Digital Camera World](https://www.digitalcameraworld.com/tech/social-media/capcuts-new-terms-of-service-are-angering-the-internet-and-so-confusing-that-video-editors-are-asking-chatgpt-to-decipher-them) e [Marketing4eCommerce](https://marketing4ecommerce.net/en/capcut-new-terms/) (acesso 30/11/2026)
- **Situação nos EUA:** a CapCut segue disponível nos EUA sob o acordo da TikTok USDS Joint Venture, assinado em jan/2026, segundo uma fonte secundária. Não confirmei. Não encontrei evidência de que a licença tenha sido reduzida depois da reação de 2025. — [AITuber](https://aituber.app/blog/is-capcut-getting-banned/) (acesso 30/11/2026)
- **Descript (fontes secundárias, divergentes):**
  - Hobbyist custa cerca de US$ 16 por usuário/mês no anual (US$ 24 no mensal).
  - Creator custa cerca de US$ 24 no anual (US$ 35 no mensal).
  - Os planos vão até cerca de US$ 50 a 65.
  - Não acessei a página oficial.
  - Fontes: [1of10](https://1of10.com/blog/descript-pricing/) e [Sonix](https://sonix.ai/resources/descript-pricing/) (acesso 30/11/2026).
- **DaVinci Resolve:** o Studio custa US$ 295 em pagamento único. A versão gratuita é um produto separado. — [Capterra, DaVinci Resolve](https://www.capterra.com/p/209733/DaVinci-Resolve/pricing/) (acesso 30/11/2026)
- **Adobe (Premiere, After Effects e Firefly):** a indenização depende de o modelo ser Firefly ou parceiro, e do contrato enterprise (seção 2). — [Adobe Partner Models](https://helpx.adobe.com/legal/product-descriptions/partner-model.html) (acesso 30/11/2026)
- **YouTube Create no Brasil** (todos os recursos abaixo estão disponíveis no Brasil, no celular): — [YouTube Help 16631240](https://support.google.com/youtube/answer/16631240?hl=en) (acesso 30/11/2026)
  - **Gemini Omni:** clipes verticais ou horizontais de até 10 s. Prompts em qualquer idioma, com até 900 caracteres e até 3 imagens de referência.
  - **Nano Banana:** gera imagens e transforma imagem em vídeo de 8 s. Só para maiores de 18 anos. Prompts em inglês ou hindi.
  - **Edit with AI:** transforma material bruto em rascunho com música e efeitos, em 15 s, 15 a 30 s ou 31 a 60 s. Narração em português.
  - **Ressalvas:**
    - Os recursos são "experimental and available to a limited number of creators".
    - "We may not accept prompts that violate our policies or touch on sensitive topics."
    - "Labels clearly indicate to viewers that the content they're watching is synthetic."
  - A página não fala em preço.
- **Gemini Omni de graça no YouTube:** o Omni estaria gratuito no Shorts Remix e no YouTube Create para maiores de 18 anos, segundo blogs que citam o anúncio do I/O 2026. Não confirmei no anúncio oficial. — [Reap](https://reap.video/blog/gemini-omni-youtube-shorts) e [ai-geminiomni](https://www.ai-geminiomni.com/blog/is-gemini-omni-free/) (acesso 30/11/2026)
- **Edição de Shorts conversando com o Gemini:** prevista para o início de 2027. Países e idiomas ainda não definidos. — [PPC Land](https://ppc.land/youtube-will-let-creators-edit-shorts-by-chatting-with-gemini-in-early-2027/) (acesso 30/11/2026)
- **Dublagem automática:** ver seção 3. — [YouTube Help 15569972](https://support.google.com/youtube/answer/15569972?hl=en) (acesso 30/11/2026)

### Inferences
- **Pipeline sugerido:**
  - DaVinci Resolve (gratuito) para montagem, cor e áudio.
  - Descript para o corte por texto, legendas e revisão de roteiro sincronizada.
  - Dublagem automática do YouTube.
  - CapCut só para Shorts e com material não sensível. Não subir a bíblia de personagens nem material inédito, por causa da licença perpétua e sublicenciável.
- **YouTube Create como laboratório gratuito.** Serve para testar formatos de Shorts, aceitando que tudo sai com rótulo de IA. Por ser experimental e limitado, não deve ser a base da produção.

### Gaps
- Não verifiquei os termos do CapCut que valem para o Brasil (o site só me serviu a versão dos EUA), o preço do CapCut Pro, nem os termos dos recursos de IA de terceiros dentro do CapCut.
- Não pesquisei o Canva (termos de IA e preço).
- Não verifiquei os preços e recursos do Premiere e do After Effects com Firefly.
- Não acessei a página oficial de preços do Descript.

## 5. LLMs para pesquisa e roteiro: propriedade dos outputs, riscos de alucinação e checagem

### Takeaway
OpenAI, Anthropic e Google cedem ou não reivindicam os outputs, sempre com a ressalva "if any" (se houver direitos). Os três deixam a responsabilidade pela exatidão com o usuário. Em documentários e explicativos, o erro factual é o principal risco operacional: credibilidade, correções e possíveis remoções por desinformação. O processo precisa de checagem humana contra fontes primárias, não de "outra IA" como fonte.

### Cited Findings
- **OpenAI, Termos de Uso** ("Effective: January 1, 2026"). — [OpenAI Terms of Use](https://openai.com/policies/row-terms-of-use/) (acesso 30/11/2026)
  - Cessão: "We hereby assign to you all our right, title, and interest, if any, in and to Output", "to the extent permitted by applicable law".
  - Exclusividade: "output may not be unique and other users may receive similar output from our Services".
  - Exatidão: "You should not rely on Output from our Services as a sole source of truth or factual information".
  - Revisão: o usuário "must evaluate Output for accuracy and appropriateness for your use case, including using human review as appropriate".
  - A página não cita o Brasil; diz apenas que EEE, Suíça e Reino Unido têm termos próprios.
- **Anthropic, termos de consumidor** ("Oct 8, 2025"). — [Anthropic Consumer Terms](https://www.anthropic.com/legal/consumer-terms) (acesso 30/11/2026)
  - Cessão: "we assign to you all of our right, title, and interest—if any—in Outputs".
  - Exatidão: "You should not rely on any Outputs or Actions without independently confirming their accuracy."
  - Não comercial só para avaliação: "Use of our Services for evaluation purposes are for your personal, non-commercial use only."
- **Google, Termos de Serviço** (vigentes desde 30/07/2026): "Google won't claim ownership over that content", e é proibido usar outputs para desenvolver modelos de ML. — [Google Terms of Service](https://policies.google.com/terms?hl=en-US) (acesso 30/11/2026)
- **Termos antigos de IA do Google (2023):** diziam "The Services may sometimes provide inaccurate or offensive content that doesn't represent Google's views". Foram substituídos em 22/05/2024. — [Google, Generative AI Additional Terms](https://policies.google.com/terms/generative-ai) (acesso 30/11/2026)
- **Modelos e preços atuais:**
  - OpenAI na API, por 1M de tokens: gpt-5.6-sol US$ 4/20, gpt-5.6-terra US$ 2/12, gpt-5.6-luna US$ 0,20/1,20, gpt-5.5 US$ 5/30. — [OpenAI API Pricing](https://developers.openai.com/api/docs/pricing) (acesso 30/11/2026)
  - A página de preços da OpenAI mostra um assento "Standard" do ChatGPT a US$ 20/mês no anual ou US$ 25 no mensal. — [OpenAI Pricing](https://openai.com/api/pricing/) (acesso 30/11/2026)
  - O Google AI Pro custa R$ 96,99 com Gemini 4 Neon e Hydrogen. — [Google, Planos Brasil](https://gemini.google/br/subscriptions/?hl=pt-BR) (acesso 30/11/2026)
- **Divulgação no YouTube:** usar IA generativa para criar ou melhorar um roteiro não exige divulgação. — [YouTube Help 14328491](https://support.google.com/youtube/answer/14328491?hl=en) (acesso 30/11/2026)

### Inferences
- **Boas práticas de checagem** (recomendação minha, sem fonte específica):
  1. Usar o LLM para estrutura, rascunho e lista de perguntas, nunca como fonte.
  2. Manter uma "ficha de fatos" por vídeo, com cada afirmação, a fonte primária e a data de acesso.
  3. Exigir que o modelo cite as fontes e abrir cada link, porque citações inventadas são comuns.
  4. Confirmar números, datas e citações em duas fontes independentes, de preferência oficiais (órgãos estatísticos, artigos revisados por pares, documentos originais).
  5. Pedir revisão de especialista para temas de saúde, finanças, eleições e crianças.
  6. Datar as afirmações no texto ("em novembro de 2026...").
  7. Fazer uma checagem final humana com checklist.
  8. Publicar as fontes na descrição e ter uma política de correção, com comentário fixado.
  9. Usar um segundo modelo só para revisar contradições, não para validar fatos.
- **A ressalva "if any" importa.** Ela indica que o roteiro gerado só por IA pode não ter proteção autoral (seção 6). A reescrita humana substancial do roteiro é o que cria a obra protegível.

### Gaps
- Não verifiquei os preços dos planos Claude e ChatGPT para consumidores no Brasil (em BRL).
- Não verifiquei se os termos de consumidor da Anthropic têm versão específica para o Brasil.
- Não detalhei as políticas de desinformação do YouTube (fica com o pesquisador de políticas do YouTube).
- Não encontrei dados confiáveis e recentes de taxa de alucinação dos modelos de 2026.

## 6. Riscos jurídicos transversais: propriedade dos outputs, proteção autoral, indenizações, usos proibidos e processos pendentes

### Takeaway
Quase todas as ferramentas cedem ao usuário ou não reivindicam os outputs. Mas output puramente gerado por IA tende a não ter proteção autoral:
- Nos EUA, a Suprema Corte negou revisão do caso Thaler em 02/03/2026, mantendo a exigência de autoria humana.
- No Brasil, a lei define autor como "pessoa física".

A proteção precisa vir da contribuição criativa humana e de marcas registradas. Não há indenização disponível para criadores pequenos.

Os usos de maior risco são:
- personagens de terceiros, como Peppa Pig, Bluey e Galinha Pintadinha, esta última de uma empresa brasileira com programa de licenciamento ativo;
- voz e imagem de pessoas reais sem consentimento;
- imitação nominal de artistas vivos.

Processos em andamento:
- NYT contra OpenAI: julgamento sumário pendente.
- Getty contra Stability: apelação ouvida no Reino Unido em nov/2026.
- Disney e Universal contra Midjourney: em fase de provas.
- Estúdios contra MiniMax: moção para extinguir o caso negada.
- Notificações contra ByteDance e Google.
- No Brasil, o PL 2338/2023 segue parado na Câmara.

### Cited Findings
- **Quem é dono do output, segundo os termos de cada ferramenta** (seções 1 a 5):

  | Ferramenta | O que dizem os termos | Fonte |
  |---|---|---|
  | Runway | "does not claim ownership"; não restringe o uso comercial; licença perpétua para treino | [ToS](https://runway.com/terms-of-use) |
  | Kling | o usuário "own[s] all intellectual property rights"; uso comercial só para membros | [ToS](https://kling.ai/docs/user-policy) |
  | Hailuo (pago) | o usuário mantém os direitos, inclusive comerciais | [termos](https://hailuoai.video/doc/payment-policy.html) |
  | ElevenLabs | "you retain all rights in and to your Output" | [ToU](https://elevenlabs.io/terms-of-use) |
  | OpenAI | cessão "if any" | [ToU](https://openai.com/policies/row-terms-of-use/) |
  | Anthropic | cessão "if any" | [termos](https://www.anthropic.com/legal/consumer-terms) |
  | Google | "won't claim ownership" | [ToS](https://policies.google.com/terms?hl=en-US) |
  | CapCut | "We don't own your User Content", mas com licença ampla | [ToS](https://www.capcut.com/clause/terms-of-service) |
  | Ideogram | não reivindica (segundo rastreador) | [ConductAtlas](https://conductatlas.com/platform/ideogram/ideogram-terms-of-service/user-ownership-of-outputs-and-commercial-use-rights/) |
  | Midjourney | não confirmei o texto | — |

  Todas as fontes da tabela: acesso 30/11/2026.
- **Proteção autoral nos EUA:** a Suprema Corte negou certiorari em Thaler v. Perlmutter (nº 25-449) em 02/03/2026. Ficou mantida a decisão do D.C. Circuit de que a lei americana exige autoria humana. — [Mayer Brown](https://www.mayerbrown.com/en/insights/publications/2026/03/supreme-court-denies-review-in-ai-authorship-case), [Supreme Court, docket 25-449](https://www.supremecourt.gov/docket/docketfiles/html/public/25-449.html) e [National Constitution Center](https://constitutioncenter.org/blog/supreme-court-denies-artificial-intelligence-authorship-claim-for-artwork-copyright) (acesso 30/11/2026)
  - Ainda não se sabe quanta contribuição humana basta. Essa questão está em Allen v. Perlmutter, no Colorado, ainda pendente e sem atualização encontrada.
- **Proteção autoral no Brasil (Lei 9.610/98):** — [Planalto, Lei 9.610/98](https://www.planalto.gov.br/ccivil_03/leis/l9610.htm) (acesso 30/11/2026)
  - Art. 7º: "São obras intelectuais protegidas as criações do espírito, expressas por qualquer meio ou fixadas em qualquer suporte".
  - Art. 8º, I: não são protegidas "as idéias, procedimentos normativos, sistemas, métodos, projetos ou conceitos matemáticos como tais".
  - Art. 11: "Autor é a pessoa física criadora de obra literária, artística ou científica."
- **PL 2338/2023 (marco legal da IA):**
  - Aprovado no Senado em 10/12/2024 e enviado à Câmara em 17/03/2025. Constava "aguardando parecer do relator" na Comissão Especial em 17/10/2026. — [LCF Monitor](https://monitor.lcfconsulting.com.br/proposicoes/pl-2338-2023/) (acesso 30/11/2026)
  - O relator adiou a votação para depois das eleições de outubro de 2026. O texto do Senado prevê remuneração e direito de proibir o uso de obras no treino de IA comercial. — [ConectaSC, 12/08/2026](https://conectasc.com.br/2026/08/12/marco-regulatorio-da-ia-preve-pagamento-de-direitos-autorais-por-conteudo-usado-por-inteligencia-artificial/) e [Demarest](https://www.demarest.com.br/en/inteligencia-artificial-reacende-debates-na-camara-dos-deputados/) (acesso 30/11/2026)
  - Não encontrei votação em nov/2026.
- **Indenizações oferecidas:**
  - Adobe: só para clientes enterprise e para modelos Firefly; parceiros só por adendo.
  - Google Cloud e Workspace: para empresas, e só se o usuário não buscou infringir de propósito.
  - Termos de consumidor do Google: indenização só para empresas.
  - Não encontrei indenização para usuários comuns em Runway, Kling, ElevenLabs, Pika, Luma ou Midjourney.
  - Fontes nas seções 1 e 2.
- **Usos proibidos nos termos:**
  - Runway, §5(i) e §5(v): infringir propriedade intelectual ou direito de imagem e se passar por alguém; §4.2: foto de pessoa sem permissão. — [Runway ToS](https://runway.com/terms-of-use) (acesso 30/11/2026)
  - Kling, §3.1(p), §4.3 e §6.1: propriedade intelectual, personalidade e imagem. — [Kling ToS](https://kling.ai/docs/user-policy) (acesso 30/11/2026)
  - ElevenLabs, §3 e §1: clonar sem consentimento e usar gravações de menores de 18. — [ElevenLabs Use Policy](https://elevenlabs.io/use-policy) (acesso 30/11/2026)
  - Google: desenvolver modelos de ML com outputs. — [Google ToS](https://policies.google.com/terms?hl=en-US) (acesso 30/11/2026)
- **Personagens de terceiros:**
  - A Galinha Pintadinha foi criada por Juliano Prado e Marcos Luporini e pertence à Bromelia Produções, que administra a marca e licencia produtos. Um filme em cinema foi anunciado em fev/2026, nos 20 anos da marca. — [Wikipedia, Galinha Pintadinha](https://en.wikipedia.org/wiki/Galinha_Pintadinha) e [Meio & Mensagem](https://www.meioemensagem.com.br/marketing/galinha-pintadinha-tem-novos-licenciamentos) (acesso 30/11/2026)
  - Não confirmei nesta pesquisa quem são os titulares de Bluey e Peppa Pig.
- **Notificações de estúdios:** a Disney notificou a ByteDance (fev/2026) e o Google (dez/2025) por gerarem personagens Disney. — [Axios](https://www.axios.com/2026/02/13/disney-bytedance-seedance) e [TheWrap](https://thewrap.com/industry-news/public-policy-legal/disney-bytedance-seedance-cease-and-desist/) (acesso 30/11/2026)
- **NYT contra OpenAI e Microsoft** (S.D.N.Y., juiz Stein, coordenado no MDL nº 3143):
  - Em 04/09/2026, as partes apresentaram pedidos opostos de julgamento sumário, com respostas em 23/10 e réplicas em 20/11/2026. Não há data de julgamento. — [AI Lawsuit Tracker](https://ailawsuittracker.com/cases/new-york-times-v-openai/) e [OpenClassActions](https://openclassactions.com/news/new-york-times-openai-microsoft-copyright-lawsuit.php) (acesso 30/11/2026)
  - Em 05/01/2026, uma ordem mandou entregar uma amostra de cerca de 20 milhões de logs do ChatGPT.
  - Uma wiki afirma que houve acordo de US$ 1,5 bi. Isso é contraditado pelas demais fontes e provavelmente é confusão com o acordo dos autores contra a Anthropic. Não confirmei. — [aiwiki](https://aiwiki.ai/wiki/new_york_times_v_openai) (acesso 30/11/2026)
- **Getty Images contra Stability AI (Reino Unido):**
  - A Court of Appeal (CA-2026-000007) ouviu em nov/2026 a apelação da Getty sobre se um modelo de IA pode ser uma "infringing copy". Na primeira instância, o High Court rejeitou a infração secundária porque os pesos não armazenam cópias.
  - A Stability contesta em recurso adesivo as conclusões de que um modelo é um "article" e de que a empresa o importou para o Reino Unido.
  - Não há decisão divulgada.
  - Fontes: [Taylor Wessing](https://www.taylorwessing.com/en/insights-and-events/insights/2026/01/next-steps-for-getty-v-stability-why-has-permission-to-appeal-been-granted), [MLex](https://www.mlex.com/mlex/artificial-intelligence/articles/2548997) e [Wiggin](https://www.wiggin.co.uk/insight/high-court-grants-permission-to-appeal-in-getty-images-v-stability-ai/) (acesso 30/11/2026).
  - Não encontrei a situação do processo nos EUA.
- **Disney e Universal contra Midjourney e Estúdios contra MiniMax:** ver seções 1 e 2.

### Inferences
- **Regras práticas para a agência:**
  1. Nada de personagens, figurinos, bordões, músicas ou cenários de terceiros. No nicho infantil, isso vale sobretudo para Galinha Pintadinha, Peppa Pig, Bluey e Mundo Bita.
  2. Nada de "no estilo de [artista vivo]" no prompt.
  3. Nada de rostos ou vozes de pessoas reais sem autorização escrita.
  4. Fazer busca reversa de imagem nos personagens gerados, para achar semelhança acidental com personagens existentes.
  5. Guardar registros de proveniência (prompts, versões, arquivos humanos).
  6. Dar contribuição humana substancial (design, roteiro, edição, atuação de voz).
  7. Registrar no INPI as marcas do canal e dos personagens.
  8. Manter mais de um fornecedor para cada etapa.
- **O risco imediato é no YouTube, não nos tribunais.** Os processos miram as empresas de IA. Para o criador, o risco imediato é remoção, reclamação de Content ID ou strike por output que infringe direitos, além de perda de reputação. Escolher ferramentas fora de litígio reduz o risco de reputação, principalmente em conteúdo infantil.
- **Personagens só de IA podem não ser protegidos.** Personagens gerados só por IA podem ser copiados por concorrentes sem infração clara nos EUA e no Brasil. O design humano e o registro de marca são a defesa.

### Gaps
- Não confirmei a situação de um eventual processo da Warner Bros. Discovery contra o Midjourney, nem a do caso Getty nos EUA.
- Não li o relatório do US Copyright Office sobre a proteção de obras feitas com IA.
- Não encontrei decisão judicial brasileira sobre autoria de obra gerada por IA.
- Não confirmei os titulares de Bluey e Peppa Pig.
- Não encontrei fonte sobre o status jurídico, no Brasil, da imitação de estilo de artista vivo.

## 7. Custo do stack: mensal (USD e BRL), por minuto finalizado, tempo por vídeo e onde ainda é preciso trabalho humano

### Takeaway
Volume de referência: 3 vídeos longos de 10 min mais 10 Shorts de 45 s por semana, o que dá cerca de 162 minutos finalizados por mês. Os custos estimados por cenário são:

| Cenário | Custo mensal | Por minuto finalizado |
|---|---|---|
| Ilustrado/explicativo (30% a 60% do tempo em vídeo IA, o resto imagens animadas no editor) | US$ 1,0 mil a 1,7 mil (R$ 5,5 mil a 9,3 mil) | US$ 6 a 10 (R$ 34 a 57) |
| Animação completa (100% vídeo IA), faixa básica | US$ 1,3 mil a 3,6 mil (R$ 7 mil a 20 mil) | US$ 8 a 22 (R$ 43 a 122) |
| Animação completa usando Kling 4.0 via API | — | cerca de US$ 41 |

A geração de vídeo responde por 60% a 85% do custo. O verdadeiro gargalo é o trabalho humano, estimado em 2 a 3 pessoas em tempo integral. Todos os valores são estimativas montadas com os preços confirmados acima e premissas explícitas.

### Cited Findings
- **Câmbio do dólar.** Houve grande volatilidade na semana. — [Dólar Hoje](https://dolarhoje.net/cotacao/2026-11-27), [Anota Manaus](https://anotamanaus.com.br/dolar-fecha-a-r-554-na-sexta-e-tem-menor-valor-em-duas-semanas/), [TVT News](https://tvtnews.com.br/dolar-hoje-27-novembro-2026-com-trabuco-fazenda/) e [Metrópoles](https://www.metropoles.com/brasil/dolar-ibovespa-bolsa-fechamento-18-novembro) (acesso 30/11/2026)

  | Data | Cotação | Fonte |
  |---|---|---|
  | 27/11/2026 | R$ 5,55 | Dólar Hoje |
  | 27/11/2026 | R$ 5,5430 | série do Banco Central, segundo Anota Manaus |
  | 27/11/2026 | R$ 5,5156 | UOL, segundo TVT News |
  | 23/11/2026 | R$ 5,9708 | Anota Manaus |
  | 18/11/2026 | R$ 5,86 | Metrópoles |

- **Preços usados** (todos citados nas seções anteriores, acesso 30/11/2026):
  - **Vídeo, por segundo:**

    | Modelo | US$/s |
    |---|---|
    | Pika H3 Flex | 0,035 |
    | Gemini Omni 1.2 Flash, 720p | 0,07 |
    | Veo 3.1 Lite 1080p | 0,08 |
    | MiniMax H3 768p | 0,08 |
    | Runway Gen-4.5 no Max anual (12 créditos/s × US$ 76/9.500 créditos) | 0,096 |
    | Gemini Omni 1.2 Flash, 1080p | 0,104 |
    | Veo 3.1 Fast 1080p | 0,12 |
    | Wan 3.0 | 0,20 |
    | Kling 4.0 1080p | 0,21 |
    | Veo 3.1 Standard | 0,40 |
    | Seedance 2.5 | 0,569 |

  - **Imagens:** Nano Banana 2.1 a US$ 0,0336 (1K), 0,0168 (1K em batch) e 0,0504 (2K); Midjourney Standard a US$ 30/mês (fonte secundária).
  - **Voz:** ElevenLabs Creator a US$ 22 (121 min, com minuto extra de cerca de US$ 0,18) ou Pro a US$ 99 (600 min). A dublagem ElevenLabs consome até 3.000 créditos/min.
  - **LLMs:** Google AI Pro a R$ 96,99 (cerca de US$ 17,48) e assento ChatGPT a US$ 25/mês.
  - **Edição:** Descript Creator a cerca de US$ 35/mês (secundário) e DaVinci Resolve gratuito, ou Studio por US$ 295 em pagamento único.
- **Créditos das assinaturas são pequenos para esse volume:**
  - O Runway Max (9.500 créditos) rende cerca de 791 s de Gen-4.5 por mês ([Runway Pricing](https://runway.com/pricing)), muito abaixo dos cerca de 10.500 s gerados por mês no cenário ilustrado abaixo.
  - O Google AI Ultra (R$ 999,90) tem 25.000 créditos do Flow, sem custo por clipe publicado ([Google, Planos Brasil](https://gemini.google/br/subscriptions/?hl=pt-BR)).

### Inferences
- **Premissas** (minhas, para o cálculo):
  - **Volume:** 3 longos de 10 min mais 10 Shorts de 45 s por semana, com 4,33 semanas por mês, dá cerca de 130 min de longos mais cerca de 32 min de Shorts, ou cerca de 162 min finalizados por mês.
  - **Cenário A, ilustrado ou explicativo:** 30% dos longos e 60% dos Shorts em clipes de vídeo IA. O resto são imagens animadas no editor (pan, zoom e parallax). Isso dá cerca de 3.507 s finais de vídeo IA por mês.
  - **Cenário B, animação completa:** 100% vídeo IA, cerca de 9.742 s finais por mês.
  - **Descarte:** 3 segundos gerados para cada segundo aproveitado, testado também com 2 e 4.
  - **Imagens:** cerca de 6.100 gerações por mês no A e cerca de 5.150 no B. Isso considera 3 tentativas por imagem, cerca de 114 imagens finais por vídeo longo e cerca de 10 por Short, além das thumbnails.
  - **Narração:** 1,5 vez o tempo final, para cobrir refações, cerca de 244 min por mês.
  - **Música:** de US$ 0 a 30, valor provisório, porque outro pesquisador cobre esse tema.
- **Custo só da geração de vídeo por mês** (USD, com BRL a 5,55):

  | Modelo | A: cerca de 10.522 s gerados | B: cerca de 29.228 s gerados |
  |---|---|---|
  | Pika H3 Flex | US$ 368 (R$ 2.044) | US$ 1.023 (R$ 5.677) |
  | Gemini Omni 1.2 Flash 720p | US$ 737 (R$ 4.088) | US$ 2.046 (R$ 11.355) |
  | Veo 3.1 Lite 1080p ou MiniMax H3 | US$ 842 (R$ 4.672) | US$ 2.338 (R$ 12.977) |
  | Runway Gen-4.5 (Max anual) | US$ 1.010 (R$ 5.606) | US$ 2.806 (R$ 15.572) |
  | Gemini Omni 1.2 Flash 1080p | US$ 1.094 (R$ 6.073) | US$ 3.040 (R$ 16.870) |
  | Veo 3.1 Fast 1080p | US$ 1.263 (R$ 7.008) | US$ 3.507 (R$ 19.466) |
  | Wan 3.0 | US$ 2.104 (R$ 11.679) | US$ 5.846 (R$ 32.443) |
  | Kling 4.0 (API) | US$ 2.210 (R$ 12.263) | US$ 6.138 (R$ 34.065) |
  | Veo 3.1 Standard | US$ 4.209 (R$ 23.359) | US$ 11.691 (R$ 64.885) |
  | Seedance 2.5 | US$ 5.983 (R$ 33.208) | US$ 16.621 (R$ 92.245) |

  **Sensibilidade ao descarte** (Omni 720p): com 2 segundos gerados por segundo aproveitado, A custa US$ 491 e B US$ 1.364; com 4, A custa US$ 982 e B US$ 2.728.
- **Stack completo por mês:**

  | Cenário | Composição | Total/mês | Por minuto finalizado |
  |---|---|---|---|
  | A baixo | Omni 720p; Nano Banana batch e Midjourney a US$ 30; ElevenLabs Creator com minutos extras (cerca de US$ 44); LLMs (cerca de US$ 42); 1 licença Descript; dublagem do YouTube | US$ 990 (R$ 5.496) | US$ 6,10 (R$ 33,85) |
  | A alto | Omni 1080p; Nano Banana 2K e Midjourney; ElevenLabs Pro com dublagem para inglês (cerca de US$ 105); 2 licenças Descript; música a US$ 30 | US$ 1.678 (R$ 9.314) | US$ 10,34 (R$ 57,36) |
  | A com Kling 4.0 | — | US$ 2.793 (R$ 15.504) | US$ 17,20 (R$ 95,48) |
  | B baixo | Pika H3 Flex | US$ 1.261 (R$ 6.999) | US$ 7,77 (R$ 43,10) |
  | B médio | Omni 720p | US$ 2.284 (R$ 12.676) | US$ 14,07 (R$ 78,07) |
  | B alto | Omni 1080p | US$ 3.576 (R$ 19.849) | US$ 22,03 (R$ 122,24) |
  | B com Kling 4.0 | — | US$ 6.675 (R$ 37.044) | US$ 41,11 (R$ 228,14) |

  Não estão incluídos: mão de obra, impostos e IOF (fica com outro pesquisador), hardware e GPU para modelos abertos, e licenças de música.
- **Leitura dos números:**
  - Os itens fixos (LLMs, edição, voz e imagens) somam cerca de US$ 250 a 600 por mês.
  - O que define o orçamento é a proporção de vídeo IA no tempo de tela e o modelo escolhido.
  - O formato ilustrado, com imagens consistentes e movimento no editor mais clipes de IA nos momentos-chave, custa de metade a um terço do formato de animação completa e reduz problemas de consistência.
- **Tempo por vídeo** (estimativa minha, sem fonte):
  - **Vídeo longo de 10 min:**

    | Etapa | Horas |
    |---|---|
    | Pesquisa, roteiro e checagem | 4 a 6 |
    | Storyboard e prompts | 2 a 3 |
    | Geração e curadoria de imagens | 3 a 5 |
    | Geração e curadoria de vídeo IA | 3 a 6 |
    | Voz | cerca de 1 |
    | Edição | 4 a 8 |
    | Thumbnail, título e SEO | 1 a 2 |
    | Revisão de conformidade | 0,5 a 1 |
    | **Total** | **cerca de 19 a 32** |

  - **Short:** de 1,5 a 3 horas.
  - **Semana:** cerca de 72 a 126 horas, ou seja, 2 a 3 pessoas em tempo integral.
- **Onde o trabalho humano continua obrigatório:**
  1. A ideia, o roteiro final e a checagem de fatos.
  2. O design e a bíblia de personagens, que garantem consistência e proteção autoral.
  3. A direção de arte e a curadoria das gerações (escolher entre 2 a 4 versões por plano).
  4. A correção de inconsistências (mãos, rostos e figurinos que mudam).
  5. A montagem, o ritmo e o tempo de cômico ou de emoção.
  6. A direção ou atuação de voz e a revisão de pronúncia em PT-BR.
  7. As thumbnails e os títulos.
  8. A conformidade:
     - a opção de divulgação de conteúdo sintético;
     - a checagem de personagens de terceiros e de semelhança;
     - as configurações de conteúdo para crianças;
     - os consentimentos de voz.
  9. A moderação da comunidade e a análise de métricas.

### Gaps
- **Taxa de descarte real:** não encontrei dados (adotei 3×). Ela varia por modelo e estilo, e é a maior fonte de incerteza no custo.
- **Planos com créditos:** não há custo publicado em créditos por clipe no Flow (Omni e Veo) nem no Kling 4.0, então não deu para comparar assinatura com API. Assinaturas "ilimitadas" ou de modo relaxado, se houver, podem baratear muito.
- **Preços não confirmados nas fontes oficiais:** Midjourney Pro e Mega, Descript, CapCut Pro, Canva e Adobe.
- **Custo de rodar modelos abertos (LTX-2.5, HunyuanVideo):** não estimei a hospedagem própria em GPU.
- **Custos fora da conta:**
  - a música, que fica com outro pesquisador;
  - os impostos e o IOF sobre compras internacionais, que ficam com o pesquisador de impostos.
- **Câmbio:** muito volátil, de R$ 5,52 a R$ 5,97 na mesma semana, o que pode mudar os valores em BRL em cerca de 8%.
- **Tempo por vídeo:** a estimativa de horas não tem fonte e precisa ser validada num piloto de 2 a 4 semanas.
