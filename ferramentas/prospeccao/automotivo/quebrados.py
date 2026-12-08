# Dos sites próprios testados (s*/sites.json, saída do sites.py), marca os que não funcionam: DNS que não existe
# (nxdomain) ou sem endereço, 404, 503, 508, página de erro ou vazia.
# Uso (na pasta de trabalho): python3 -I ferramentas/prospeccao/automotivo/quebrados.py
#   saída: quebrados.json (cada revenda com quebrado = o motivo, ou null) e a lista dos quebrados na tela
# "não abre (DNS <ip>)" quer dizer que o curl não abriu e o DNS responde: pode ser só o proxy deste ambiente. O
# alvo.py não conta esses como quebrados; confirme no navegador (sites/abrir-lote.mjs).
import json, sys, re, subprocess, glob, concurrent.futures as cf
def dns(h):
    r = subprocess.run(['curl', '-s', '--max-time', '15', f'https://dns.google/resolve?name={h}&type=A'], capture_output=True, text=True).stdout
    try: j = json.loads(r)
    except Exception: return '?'
    if j.get('Status') == 3: return 'nxdomain'
    a = [x['data'] for x in j.get('Answer', []) if x.get('type') == 1]
    return a[0] if a else 'sem-A'
ERR = r'indispon[ií]vel|ops, algo|p[aá]gina n[aã]o encontrada|iis windows server|not found|doesn.t exist|website congelado|parked|suspended|account suspended|domain.*for sale'
S = [x for f in glob.glob('s*/sites.json') for x in json.load(open(f))]
def um(x):
    st = x['st'].split()[0]
    h = re.sub(r'^https?://', '', x['site']).split('/')[0]
    motivo = None
    if st == '000':
        d = dns(h)
        if d in ('nxdomain', 'sem-A'): motivo = f'dns {d}'
        else: motivo = f'não abre (DNS {d})'
    elif st in ('404', '503', '508') and 'shopcar' not in x['site']: motivo = f'http {st}'
    elif re.search(ERR, (x.get('title') or ''), re.I): motivo = 'erro: ' + x['title'][:40]
    elif st == '200' and x['tam'] < 120: motivo = f'página vazia ({x["tam"]} bytes)'
    return dict(x, quebrado=motivo)
with cf.ThreadPoolExecutor(12) as ex: R = list(ex.map(um, S))
json.dump(R, open('quebrados.json', 'w'), ensure_ascii=False)
for x in R:
    if x['quebrado']: print(x['_av'], x['_nota'], '|', x['nome'][:35], '|', x['site'][:40], '|', x['quebrado'])
