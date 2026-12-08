# Os domínios a abrir no navegador para a lista curta (as finalistas): todo domínio que existe e tem o núcleo do nome
# da loja ou o @ dela.
# Uso: python3 -I ferramentas/prospeccao/automotivo/abrir-curta.py pool.json casar.json curta.json abrir.json
#   curta.json: a lista de fids das finalistas (no lote 1, escolhida à mão: as ativas no Instagram sem site achado e
#   com o @ conferido); saída: abrir.json = [[fid, domínio], ...], a entrada do sites/abrir-lote.mjs.
# Abra também com www. e por http:// (sites/http80.py) o que falhar. Lote 1 (08/12/2026): 39 finalistas, 370 domínios.
import json, re, sys, unicodedata
pool = {d['fid']: d for d in json.load(open(sys.argv[1]))}
R = json.load(open(sys.argv[2]))
curta = set(json.load(open(sys.argv[3])))
def norm(s): return unicodedata.normalize('NFKD', (s or '').lower()).encode('ascii', 'ignore').decode()
GEN = r'\b(multimarcas?|multmarcas|veiculos?|automoveis|automovel|seminovos?|semi|novos?|usados?|carros?|cars?|motors?|auto|autos|premium|imports?|importados?|comercio|com|ltda|me|eireli|loja|lojas|garagem|garage|store|e|de|do|da|dos|das|the|revenda|revendedora|automotiva|automotive|consultoria|consultora|group|grupo|venda|compra|troca|oficial)\b'
urls = []
for r in R:
    if r['fid'] not in curta: continue
    d = pool[r['fid']]
    base = norm(re.split(r'\s[|\-–•(]\s?|\s-\s|\||•', d['nome'])[0])
    core = re.sub(r'[^a-z0-9]', '', re.sub(GEN, ' ', base))
    lab = r['dom'].split('.')[0]
    if (len(core) >= 3 and core in lab) or (d.get('ig') and re.sub(r'[^a-z0-9]', '', d['ig']) in lab):
        urls.append([r['fid'], r['dom']])
json.dump(urls, open(sys.argv[4], 'w'))
print(len(curta), 'finalistas,', len(urls), 'domínios para abrir no navegador')
