# Automotivo: os dados das varreduras

Um CSV por lote, gerado pelo `ferramentas/prospeccao/automotivo/csv-lote.py` a partir dos arquivos da pasta de trabalho.
**Antes de uma leva nova, pule quem já está aqui** (pelo `fid`), a não ser que a etapa diga para olhar de novo.

## `2026-12-08-varredura.csv` (lote 1)

1.118 lugares de carro: as 959 revendas abertas e os que pararam antes delas. Outros 119 lugares que as buscas
trouxeram e não são de carro (advogados, clínicas e afins) ficaram fora do arquivo. Sem telefone e sem endereço; link
de WhatsApp aparece só como "WhatsApp".

| Coluna | O que é |
|---|---|
| `fid` | o id do lugar no Google Maps (`0x…:0x…`): é a chave para não repetir |
| `nome`, `cidade`, `uf` | como no Google (a cidade sai do endereço; sem endereço, da busca) |
| `busca` | a busca do Maps que achou o lugar |
| `nota`, `avaliacoes`, `categoria` | do Google, em 08/12/2026 |
| `site_google`, `tipo_site` | o site que o Google mostra e o tipo (nenhum, instagram, facebook, whatsapp, linkbio, portal, plataforma, dominio) |
| `site_teste` | o que o curl viu no site do Google: o status e, se quebrado, o motivo |
| `instagram`, `ig_fonte` | o @ e de onde veio: `google` (o Google mostra) ou `adivinhado` (testando o nome; só aparece para quem estava ativo ou foi finalista, e não é prova de que é da loja) |
| `seguidores`, `posts`, `ultimo_post` | do embed público do Instagram, em 08/12/2026 |
| `site_achado` | o domínio que a checagem de nomes achou e que bate com a loja (telefone, rua, ou nome e cidade) |
| `etapa` | onde parou (abaixo) |
| `ref` | a ficha, se virou lead (`AUT-001`...) |
| `observacao` | o motivo, ou o que olhar |

As etapas, na ordem do funil:

| Etapa | Quantos | O que quer dizer |
|---|---|---|
| domínio no cartão do Maps (sem detalhes) | 95 | o cartão já mostrava um domínio; o site foi baixado, mas não passou pela checagem de site quebrado |
| categoria do cartão não é de revenda (sem detalhes) | 36 | saiu antes de ler os detalhes |
| erro na leitura do Maps | 11 | os detalhes não foram lidos: ler de novo |
| categoria do Google não é de revenda | 17 | 13 são consultorias de carro que o filtro do lote 1 tirou (a observação diz): olhar |
| Grande SP (fora do recorte) | 6 | |
| menos de 25 avaliações | 71 | |
| tem site próprio (o do Google abre) | 718 | |
| site do Google não abriu no curl (o DNS responde) | 9 | tratadas como "tem site"; 2 conferidas à mão, 7 para abrir no navegador |
| Instagram não achado | 30 | do alvo (sem site ou com site quebrado) |
| Instagram não lido (o embed não respondeu) | 3 | |
| Instagram parado (último post há mais de 45 dias) | 49 | |
| Instagram ativo, mas o @ é de outra conta | 5 | o @ adivinhado não é da loja (o @ não vai para o CSV) |
| tem site (achado na checagem de nomes) | 25 | a observação diz se foi conferido à mão |
| ativa, fora / Instagram ativo, não finalista | 1 + 3 | a NTF tem site; nas outras 3, o motivo não foi anotado |
| finalista, fora / finalista, sem motivo anotado | 3 + 19 | o `investigados.md` conta cada uma |
| ficha | 17 | AUT-001 a AUT-017 |
