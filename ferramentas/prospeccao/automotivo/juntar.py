# Junta os detalhes do Google Maps (maps-lugar.mjs) de todas as rodadas e classifica o site de cada revenda.
# Uso (na pasta de trabalho): python3 -I ferramentas/prospeccao/automotivo/juntar.py
#   entrada: det*.jsonl e r1/det*.jsonl (uma rodada anterior, se houver): fica o último registro sem erro de cada fid
#   saída: todos.json, só as revendas abertas, com _av (avaliações), _nota, _site (nenhum, instagram, facebook,
#          whatsapp, linkbio, portal, webmotors, olx, plataforma ou dominio) e _gsp (endereço na Grande SP)
# Lote 1 (08/12/2026): 987 lidas → 959 revendas abertas. Naquela rodada a categoria "Consultoria" (sem "automotiva")
# não entrava, e 13 consultorias de carro saíram por isso (o CSV do lote marca); aqui ela entra quando o nome tem
# auto, car, veíc ou motors.
import json, glob, re, sys, unicodedata
def norm(s): return unicodedata.normalize('NFKD', s or '').encode('ascii','ignore').decode().lower()
recs = {}
for f in sorted(glob.glob('det*.jsonl')) + sorted(glob.glob('r1/det*.jsonl')):
    for l in open(f):
        try: d = json.loads(l)
        except Exception: continue
        if d.get('erro') and 'categoria' not in d: continue
        recs[d['fid']] = d
GRANDE_SP = ['sao paulo - sp','guarulhos','osasco','santo andre','sao bernardo','sao caetano','diadema','maua','barueri','carapicuiba','cotia','taboao','itapevi','mogi das cruzes','suzano','embu','ferraz','itaquaquecetuba','santana de parnaiba','aruja','poa - sp','jandira','franco da rocha','caieiras','mairipora','ribeirao pires']
def tipo_site(s):
    s = (s or '').lower()
    if not s: return 'nenhum'
    if 'instagram.com' in s: return 'instagram'
    if 'webmotors' in s: return 'webmotors'
    if 'olx' in s: return 'olx'
    if 'mobiauto' in s or 'icarros' in s or 'usadosbr' in s or 'carroagora' in s or 'socarrao' in s: return 'portal'
    if 'facebook' in s: return 'facebook'
    if 'wa.me' in s or 'whatsapp' in s: return 'whatsapp'
    if 'linktr' in s or 'bio.site' in s or 'beacons' in s: return 'linkbio'
    if 'revendamais' in s or 'autocerto' in s or 'altimus' in s or 'boomsistemas' in s or 'sitesdeveiculos' in s or 'carrosnaweb' in s or 'mobigestor' in s: return 'plataforma'
    return 'dominio'
out = []
for d in recs.values():
    end = norm(d.get('endereco'))
    cat = norm(d.get('categoria'))
    if d.get('fechado'): continue
    if not (re.search(r'carro|veicul|automov|concession|revend|moto', cat) or (cat.startswith('consult') and re.search(r'auto|car|veic|motors', norm(d.get('nome'))))): continue
    try: av = int(str(d.get('aval') or '0').replace('.',''))
    except: av = 0
    try: nota = float(str(d.get('nota') or '0').replace(',','.'))
    except: nota = 0
    d['_av'] = av; d['_nota'] = nota; d['_site'] = tipo_site(d.get('site'))
    d['_gsp'] = any(c in end for c in GRANDE_SP)
    out.append(d)
json.dump(out, open('todos.json','w'), ensure_ascii=False)
from collections import Counter
print(len(recs), 'registros;', len(out), 'revendas abertas')
print(Counter(d['_site'] for d in out))
