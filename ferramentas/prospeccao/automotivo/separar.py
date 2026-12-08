# Depois do casar.py: separa as revendas em que a leitura automática achou um site ("tem") das que ainda têm domínios
# com o nome delas para abrir no navegador ("abrir").
# Uso: python3 -I ferramentas/prospeccao/automotivo/separar.py pool.json casar.json fase2.json [falsos.txt]
#   falsos.txt (opcional): um domínio por linha que bateu por engano (nome comum, outra loja). O lote 1 usou a lista
#   FALSOS abaixo, achada lendo as páginas.
#   saída: fase2.json = {"tem": {fid: [domínios]}, "abrir": {fid: [domínios]}}
# "tem" não é prova: confira a página (no lote 1, a Global Multimarcas entrou em "tem" pelo site de outra empresa).
# Lote 1 (08/12/2026): 43 com site achado, 112 sem; 462 domínios de 77 lojas para abrir.
import json, re, sys, unicodedata
pool = {d['fid']: d for d in json.load(open(sys.argv[1]))}
R = json.load(open(sys.argv[2]))
FALSOS = {'bhminas.com', 'tim.com.br', 'rochavitoria.com.br', 'rochavitoria.com', 'unicar.net.br', 'luxogyn.com.br', 'centralbrasilia.com.br', 'vitoriaveiculos.com.br', 'vitoriamotors.com.br', 'vitoriaautos.com.br', 'vitoriaimports.com', 'autovitoria.com.br', 'grupovitoria.com.br', 'vitoria.net.br', 'autogt.com.br', 'decarveiculos.com.br', 'stilloveiculos.com', 'alfariopreto.com.br'}
if len(sys.argv) > 4: FALSOS = {l.strip() for l in open(sys.argv[4]) if l.strip()}
def norm(s): return unicodedata.normalize('NFKD', (s or '').lower()).encode('ascii', 'ignore').decode()
GEN = r'\b(multimarcas?|multmarcas|veiculos?|automoveis|automovel|seminovos?|semi|novos?|usados?|carros?|cars?|motors?|auto|autos|premium|imports?|importados?|comercio|com|ltda|me|eireli|loja|lojas|garagem|garage|store|e|de|do|da|dos|das|the|revenda|revendedora|automotiva|automotive|consultoria|consultora|group|grupo|venda|compra|troca|oficial)\b'
tem = {}
for r in R:
    if r['dom'] in FALSOS: continue
    if r['tel'] or r['rua_ok'] or (r['nome_ok'] and r['cid_ok']): tem.setdefault(r['fid'], []).append(r['dom'])
abrir = {}
for r in R:
    fid = r['fid']
    if fid in tem: continue
    if r['st'] in ('200', '404', '402') and r['tam'] > 2000: continue  # abriu e não é da loja
    d = pool[fid]
    base = norm(re.split(r'\s[|\-–•(]\s?|\s-\s|\||•', d['nome'])[0])
    core = re.sub(r'[^a-z0-9]', '', re.sub(GEN, ' ', base))
    h = r['dom'].split('.')[0]
    if len(core) >= 4 and core in h or (d.get('ig') and re.sub(r'[^a-z0-9]', '', d['ig']) == h):
        abrir.setdefault(fid, []).append(r['dom'])
json.dump({'tem': tem, 'abrir': abrir}, open(sys.argv[3], 'w'), ensure_ascii=False)
print('com site achado:', len(tem), '| sem site achado:', len(pool) - len(tem), '| domínios a abrir no navegador:', sum(len(v) for v in abrir.values()), 'de', len(abrir), 'lojas')
