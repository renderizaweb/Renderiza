# Monta a lista para o Instagram: sem site próprio ou com site quebrado; fora da Grande SP; 25+ avaliações; nota 4,5+.
# Uso (na pasta de trabalho): python3 -I ferramentas/prospeccao/automotivo/alvo.py alvo.json
#   entrada: todos.json (juntar.py) e quebrados.json (quebrados.py); pula quem já está em igcar.jsonl
#   saída: alvo.json, cada revenda com _motivo ("sem site (instagram)", "site quebrado: dns nxdomain"...)
# Lote 1 (08/12/2026): 155.
import json, sys, os
feitos = set()
if os.path.exists('igcar.jsonl'):
    feitos = {json.loads(l)['fid'] for l in open('igcar.jsonl')}
t = json.load(open('todos.json'))
q = {x['fid']: x['quebrado'] for x in json.load(open('quebrados.json')) if x.get('quebrado')}
L = []
for d in t:
    if d['_gsp'] or d['_av'] < 25 or d['_nota'] < 4.5: continue
    if d['_site'] != 'dominio': d['_motivo'] = 'sem site (' + d['_site'] + ')'
    elif d['fid'] in q and not q[d['fid']].startswith('não abre'): d['_motivo'] = 'site quebrado: ' + q[d['fid']]
    else: continue
    if d['fid'] in feitos: continue
    L.append(d)
json.dump(L, open(sys.argv[1], 'w'), ensure_ascii=False)
print(len(L))
