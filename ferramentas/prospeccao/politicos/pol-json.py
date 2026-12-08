# Monta o pol.json (a entrada do variantes.py e do casar.py) para os políticos escolhidos do curtos.json ou do
# deputados26.json (tse-jovens.py).
# Uso: python3 -I ferramentas/prospeccao/politicos/pol-json.py curtos.json pol.json <sq> [<sq> ...]
#   sq: o código do candidato no TSE (coluna sq do CSV de dados/). O id sai do nome de urna.
# Depois, acrescente à mão os apelidos que o político usa ("guilherme bks", "joao do social") em "nomes" e os da cidade
# ("bc" para Balneário Camboriú, "sjp" para São José dos Pinhais) em "cid": no lote 1 foi o que achou domínios.
import json, re, sys, unicodedata
def n(s): return re.sub(r'\s+', ' ', re.sub(r'[^a-z ]', ' ', unicodedata.normalize('NFKD', (s or '').lower()).encode('ascii', 'ignore').decode())).strip()
C = {e['sq']: e for e in json.load(open(sys.argv[1]))}
P = []
for sq in sys.argv[3:]:
    e = C[sq]; urna = n(e['urna']); w = urna.split()
    nomes = list(dict.fromkeys([urna] + ([w[0] + ' ' + w[-1], w[-1]] if len(w) > 2 else [])))
    cidade = n(e.get('municipio', ''))
    P.append({'id': re.sub(r'[^a-z0-9]', '', urna)[:20], 'nomes': nomes, 'civil': n(e['nome']), 'cid': [cidade.replace(' ', '')] if cidade else [],
              'ig': e.get('instagram') or '', 'cidade': cidade, 'sq': sq})
json.dump(P, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(P), 'políticos em', sys.argv[2])
