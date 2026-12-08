# Baixa (curl) cada domínio que existe e procura na página o nome e a cidade do político.
# Uso (na pasta de trabalho): python3 -I ferramentas/prospeccao/politicos/casar.py pol.json dns.json casar.json
#   entrada: pol.json (o mesmo do variantes.py) e dns.json (a saída dele); as páginas ficam em pg/
#   saída: [[id, domínio, "status url_final", título, tamanho, [nomes achados], cidade_achada], ...]; na tela, as
#          páginas com o nome (NOME) e as que têm só a cidade (CID)
# Tenta https e, se não responder, http. Página montada por JavaScript parece vazia: abra no navegador
# (sites/abrir-lote.mjs). Homônimo é comum (no lote 1, outro Lucas Novak, artista plástico): só vale o que a página
# mostra dele ou o que o registro.br põe em nome dele (sites/rdap.sh).
import json, re, sys, os, hashlib, subprocess, unicodedata, concurrent.futures as cf
P = {p['id']: p for p in json.load(open(sys.argv[1]))}
D = json.load(open(sys.argv[2]))
os.makedirs('pg', exist_ok=True)
def norm(s): return unicodedata.normalize('NFKD', (s or '').lower()).encode('ascii', 'ignore').decode()
def get(h):
    f = 'pg/' + hashlib.md5(h.encode()).hexdigest() + '.html'
    r = subprocess.run(['curl', '-sL', '--max-time', '20', '-A', 'Mozilla/5.0 (X11; Linux x86_64) Chrome/124 Safari/537.36', '-o', f, '-w', '%{http_code} %{url_effective}', 'https://' + h], capture_output=True, text=True)
    st = r.stdout.strip()
    if not st or st.startswith('000'):
        r = subprocess.run(['curl', '-sL', '--max-time', '20', '-A', 'Mozilla/5.0', '-o', f, '-w', '%{http_code} %{url_effective}', 'http://' + h], capture_output=True, text=True)
        st = r.stdout.strip()
    try: html = open(f, encoding='utf-8', errors='ignore').read()
    except Exception: html = ''
    return st, html
def run(t):
    pid, h = t; st, html = get(h); p = P[pid]; n = norm(re.sub(r'<[^>]+>', ' ', html))
    tit = re.search(r'<title[^>]*>(.*?)</title>', html, re.S | re.I)
    hits = [x for x in p['nomes'] if norm(x) in n]
    cid = bool(p.get('cidade')) and norm(p['cidade']) in n
    return pid, h, st, (tit.group(1).strip()[:80] if tit else ''), len(html), hits, cid
tar = [(pid, h) for pid, v in D.items() for h, ip in v]
with cf.ThreadPoolExecutor(24) as ex: res = list(ex.map(run, tar))
json.dump(res, open(sys.argv[3], 'w'), ensure_ascii=False)
for r in res:
    if r[5]: print('NOME', r)
print('---- sem nome, mas com a cidade')
for r in res:
    if not r[5] and r[6]: print('CID ', r)
