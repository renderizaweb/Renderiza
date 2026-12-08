# Abre (curl) cada domínio que existe e confere se a página é da revenda: telefone, rua, nome e cidade.
# Uso (na pasta de trabalho): python3 -I ferramentas/prospeccao/automotivo/casar.py pool.json dns.json casar.json
#   entrada: as revendas (pool.json) e a saída do variantes.py (dns.json); as páginas ficam em pg/
#   saída: casar.json, uma linha por domínio: st, final, title, tam, tel (os 8 últimos dígitos que batem), nome_ok,
#          cid_ok, rua_ok. "Bate" = telefone, ou rua, ou nome e cidade juntos.
# Página montada por JavaScript parece vazia no curl: abra no navegador (sites/abrir-lote.mjs) e leia com ler-nav.py.
# A comparação erra para os dois lados (no lote 1, marcou a Global Multimarcas pelo site de outra empresa com o mesmo
# nome): abra a página antes de tirar alguém por "já tem site".
import json, re, sys, subprocess, unicodedata, hashlib, os, concurrent.futures as cf
pool = {d['fid']: d for d in json.load(open(sys.argv[1]))}
dns = json.load(open(sys.argv[2]))
sai = sys.argv[3]
os.makedirs('pg', exist_ok=True)
def norm(s): return unicodedata.normalize('NFKD', (s or '').lower()).encode('ascii', 'ignore').decode()
GEN = r'\b(multimarcas?|multmarcas|veiculos?|automoveis|automovel|seminovos?|semi|novos?|usados?|carros?|cars?|motors?|auto|autos|premium|imports?|importados?|comercio|com|ltda|me|eireli|loja|lojas|garagem|garage|store|e|de|do|da|dos|das|the|revenda|revendedora|automotiva|automotive|consultoria|consultora|group|grupo|venda|compra|troca|oficial)\b'
def fones(d):
    t = ' '.join([d.get('telefone') or ''] + [' '.join(p.get('legenda') or '' for p in d.get('ultimos') or [])])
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
def um(t):
    fid, h, ip = t
    d = pool[fid]
    f = 'pg/' + hashlib.md5(h.encode()).hexdigest()[:12] + '.html'
    r = subprocess.run(['curl', '-sS', '-L', '--max-time', '20', '-A', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/140.0 Safari/537.36', '-o', f, '-w', '%{http_code} %{url_effective}', 'https://' + h + '/'], capture_output=True, text=True)
    st = r.stdout.strip().split(' ')
    html = open(f, encoding='utf-8', errors='ignore').read() if os.path.exists(f) else ''
    low = norm(html)
    txtdig = re.sub(r'\D', '', html)
    pal, cid, rua, fs = info(d)
    tel = [x for x in fs if x in txtdig]
    nome = bool(pal) and all(w in low for w in pal[:2])
    temcid = cid in low
    temrua = bool(rua) and len(rua) > 5 and rua in low
    ttl = re.search(r'<title[^>]*>(.*?)</title>', html, re.S | re.I)
    return dict(fid=fid, nome=d['nome'], dom=h, ip=ip, st=st[0], final=st[1] if len(st) > 1 else '', tam=len(html), title=(ttl.group(1).strip()[:90] if ttl else ''),
                tel=tel, nome_ok=nome, cid_ok=temcid, rua_ok=temrua)
T = [(fid, h, ip) for fid, v in dns.items() for h, ip in v]
with cf.ThreadPoolExecutor(32) as ex: R = list(ex.map(um, T))
json.dump(R, open(sai, 'w'), ensure_ascii=False)
from collections import Counter
print(Counter(r['st'] for r in R).most_common(8))
fortes = [r for r in R if r['tel'] or r['rua_ok'] or (r['nome_ok'] and r['cid_ok'])]
print('páginas que batem com a loja:', len(fortes), 'de', len(R), '| lojas:', len({r['fid'] for r in fortes}))
