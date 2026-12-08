# Lê o resultado do navegador (sites/abrir-lote.mjs) e mostra, por revenda, se alguma página é dela: BATE (telefone,
# rua, ou nome e cidade), "carro?" (página de carro que não bate: ler à mão) ou nada.
# Uso: python3 -I ferramentas/prospeccao/automotivo/ler-nav.py pool.json curta.json conf.txt nav.jsonl > leitura.txt
#   pool.json: as revendas; curta.json: a lista de fids a mostrar; conf.txt: a saída do
#   ferramentas/prospeccao/conferir-ig.py (telefones das legendas; pode ser um arquivo vazio); nav.jsonl: a do abrir-lote.
import json, re, sys, unicodedata
from collections import defaultdict
def norm(s): return unicodedata.normalize('NFKD', (s or '').lower()).encode('ascii', 'ignore').decode()
if len(sys.argv) < 5: sys.exit('uso: ler-nav.py pool.json curta.json conf.txt nav.jsonl')
pool = {d['fid']: d for d in json.load(open(sys.argv[1]))}
curta = json.load(open(sys.argv[2]))
conf = {}
for l in open(sys.argv[3]):
    try: j = json.loads(l); conf[j['u']] = j
    except Exception: pass
GEN = r'\b(multimarcas?|multmarcas|veiculos?|automoveis|automovel|seminovos?|semi|novos?|usados?|carros?|cars?|motors?|auto|autos|premium|imports?|importados?|comercio|com|ltda|me|eireli|loja|lojas|garagem|garage|store|e|de|do|da|dos|das|the|revenda|revendedora|automotiva|automotive|consultoria|consultora|group|grupo|venda|compra|troca|oficial)\b'
def fones(d):
    t = ' '.join([d.get('telefone') or ''] + [str(d.get('ultimos') or '')] + conf.get(d.get('ig') or '', {}).get('fones', []))
    ds = set()
    for m in re.findall(r'\(?\d{2}\)?\s?9?\d{4}[-\s.]?\d{4}', t):
        x = re.sub(r'\D', '', m)[-8:]
        if len(x) == 8: ds.add(x)
    return ds
def info(d):
    base = norm(re.split(r'\s[|\-–•(]\s?|\s-\s|\||•', d['nome'])[0])
    pal = [w for w in re.sub(r'[^a-z0-9 ]', ' ', re.sub(GEN, ' ', base)).split() if len(w) >= 3]
    cid = norm(re.sub(r'^.* em ', '', d['q']).rsplit(' ', 1)[0])
    end = norm(d.get('endereco'))
    rua = re.sub(r'^(r\.|rua|av\.|avenida|al\.|alameda|rod\.|estr\.)\s*', '', end.split(',')[0]).strip()[:18]
    return pal, cid, rua, fones(d)
R = defaultdict(list)
for l in open(sys.argv[4]):
    try: j = json.loads(l)
    except Exception: continue
    R[j['fid']].append(j)
CARRO = ['estoque', 'seminovo', 'veiculo', 'quilometragem', ' km', 'financiamento', 'cambio', 'carro']
for fid in curta:
    d = pool[fid]; pal, cid, rua, fs = info(d)
    print(f"\n### {d['nome']} | {cid} | ig {d.get('ig')} | fones {sorted(fs)} | rua '{rua}' | pal {pal}")
    for j in sorted(R.get(fid, []), key=lambda x: x['dom']):
        if 'erro' in j:
            e = re.sub(r'\s+', ' ', j['erro'])[:70]
            if 'NAME_NOT_RESOLVED' in e: continue
            print(f"   ERRO {j['dom']}: {e}"); continue
        txt = norm(j.get('txt', '') + ' ' + j.get('t', ''))
        html = ''
        dig = re.sub(r'\D', '', (j.get('txt') or ''))
        tel = [x for x in fs if x in dig]
        nome = bool(pal) and all(w in txt or w in html for w in pal[:2])
        cidok = cid in txt or cid in html
        ruaok = bool(rua) and len(rua) > 5 and (rua in txt or rua in html)
        carro = sum(1 for w in CARRO if w in txt)
        flag = 'BATE' if (tel or ruaok or (nome and cidok)) else ('carro?' if carro >= 3 else '')
        print(f"   {flag:6} {j['st']} {j['dom']} -> {j.get('final','')[:60]} | {j.get('t','')[:60]!r} | tel{tel} nome{int(nome)} cid{int(cidok)} rua{int(ruaok)} carro{carro}")
    if fid not in R: print('   (nenhum domínio aberto)')
