# Junta as listas do Google Maps (maps-lista.mjs), tira repetidos, marcas, redes e o que não é revenda, e divide para
# o maps-lugar.mjs.
# Uso (na pasta de trabalho): python3 -I ferramentas/prospeccao/automotivo/filtrar.py [partes]
#   entrada: lista*.jsonl (uma linha por cartão da lista: nome, nota, aval, link, site, txt, q)
#   saída: candidatos.jsonl (quem passou) e cand0.jsonl ... cand<partes-1>.jsonl (padrão: 12 partes), para
#          `node ferramentas/maps-lugar.mjs cand$k.jsonl det$k.jsonl` em paralelo.
# O filtro: nome sem marca, rede ou portal (marcas) e sem serviço que não é revenda (fora); nota 4,5+; de 15 a 700
# avaliações; categoria do cartão de revenda (ou consultoria com auto/car/veíc/motors no nome).
# Lote 1 (08/12/2026): 3.695 cartões de 63 buscas → 3.090 lugares → 1.237 no filtro. Naquela rodada, as 196 que já
# mostravam um domínio no cartão ficaram fora dos detalhes (e da checagem de site quebrado), e a categoria só foi
# filtrada na segunda leva de detalhes; aqui todas vão para os detalhes.
import json, glob, re, sys
partes = int(sys.argv[1]) if len(sys.argv) > 1 else 12
L = [json.loads(l) for f in sorted(glob.glob('lista*.jsonl')) for l in open(f)]
print('cartões', len(L), 'buscas', len({x['q'] for x in L}))
vist = {}
for x in L:
    m = re.search(r'(0x[0-9a-f]+:0x[0-9a-f]+)', x['link'])
    x['fid'] = m.group(1) if m else x['link']
    vist.setdefault(x['fid'], x)
U = list(vist.values())
print('lugares', len(U))
marcas = r'\b(toyota|volkswagen|vw|chevrolet|fiat|honda|hyundai|jeep|renault|nissan|peugeot|citro[eë]n|kia|ford|mitsubishi|caoa|byd|gwm|chery|audi|mercedes|porsche|volvo|land rover|jaguar|lexus|mini|ram|dodge|ducati|harley|yamaha|kawasaki|triumph|bmw|suzuki|subaru|jac|haval|omoda|leapmotor|zeekr|gac|neta|stellantis|concession[aá]ria|localiza|movida|unidas|kavak|carrera|grupo|rede |webmotors|olx|icarros|mobiauto|carupi|instacarro|sorana|barigui|saga|eurobike|autoavaliar|auto avaliar)\b'
fora = r'(oficina|mec[aâ]nica|funilaria|pintura|est[eé]tica|lava|despachante|leil[aã]o|auto ?escola|locadora|loca[çc][aã]o|aluguel|pe[çc]as|pneu|som automotivo|vidro|insulfilm|blindadora|blindagem automotiva|financ|cons[oó]rcio|seguro|guincho|vistoria|moto|caminh|[oô]nibus|tratores?|m[aá]quinas|n[aá]utica|barcos?|bike|bicicleta|chaveiro|ret[ií]fica|radiador|ar condicionado|acess[oó]rios|pel[ií]cula|polimento|envelopamento|detailing|martelinho)'
ok = r'(revendedor|concession[aá]ria|agente comercial de carros|garagem de autom|loja de carros|carros usados|ve[ií]culos)'
C = []
for x in U:
    n = x['nome'].lower()
    try: nota = float((x['nota'] or '0').replace(',', '.')); av = int(str(x['aval'] or 0).replace('.', ''))
    except Exception: continue
    if re.search(marcas, n) or re.search(fora, n): continue
    if nota < 4.5 or av < 15 or av > 700: continue
    m = re.search(r'\d,\d\s*\([\d.]+\)\s*([^·]+)', x.get('txt') or ''); cat = (m.group(1).strip() if m else '').lower()
    if not (re.search(ok, cat) or (cat.startswith('consult') and re.search(r'auto|car|ve[ií]c|motors', n))): continue
    C.append(x)
print('no filtro', len(C))
with open('candidatos.jsonl', 'w') as o:
    for x in C: o.write(json.dumps(x, ensure_ascii=False) + '\n')
for k in range(partes):
    with open(f'cand{k}.jsonl', 'w') as o:
        for x in C[k::partes]:
            o.write(json.dumps({'nome': x['nome'], 'link': x['link'], 'fid': x['fid'], 'q': x['q'], 'nota': x['nota'], 'aval': x['aval'], 'site_card': x.get('site', '')}, ensure_ascii=False) + '\n')
