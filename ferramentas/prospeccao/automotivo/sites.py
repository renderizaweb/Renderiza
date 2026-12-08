# Baixa (curl) o site que o Google mostra de cada revenda e acha o sistema por trás (Revenda Mais, AutoCerto, Altimus,
# WordPress, Wix...) e o ano do rodapé.
# Uso: python3 -I ferramentas/prospeccao/automotivo/sites.py <pasta>
#   entrada: <pasta>/com-dominio.json (lista de revendas do todos.json com _site == 'dominio'; no lote 1, as de fora da
#            Grande SP com 15 a 800 avaliações, em duas pastas, s2/ e s3/)
#   saída: <pasta>/sites.json (cada revenda com st = "status url_final", plats, ano, title, tam) e as páginas em
#          <pasta>/sites/
# Lote 1 (08/12/2026): 819 sites testados; Revenda Mais 165, AutoCerto 139, WordPress 80, Altimus 23.
import json, re, subprocess, sys, concurrent.futures as cf, hashlib, os
A = sys.argv[1]
os.makedirs(A + '/sites', exist_ok=True)
D = json.load(open(A + '/com-dominio.json'))
PLAT = {'revendamais': r'revenda ?mais', 'autocerto': r'autocerto', 'bndv': r'bndv', 'altimus': r'altimus', 'carrosnaweb': r'carros ?na ?web', 'sitemotors': r'site ?motors',
        'usadosbr': r'usadosbr', 'mobiauto': r'mobiauto', 'webmotors': r'webmotors', 'icarros': r'icarros', 'olx': r'olx', 'wordpress': r'wp-content', 'wix': r'wix\.com|wixstatic',
        'boomcar': r'boom ?car', 'nexus': r'nexus ?veiculos', 'autoforce': r'autoforce', 'syonet': r'syonet', 'dealersites': r'dealer ?sites?', 'portalveiculos': r'portal ?de ?ve[ií]culos', 'sga': r'sistema ?sga',
        'mercadolivre': r'mercadolivre', 'shopcar': r'shopcar', 'socarrao': r'socarrao', 'napista': r'napista', 'kbbusados': r'kbb'}
def get(x):
    u = x['site']
    h = hashlib.md5(u.encode()).hexdigest()[:10]
    f = f'{A}/sites/{h}.html'
    r = subprocess.run(['curl', '-sS', '-L', '--max-time', '20', '-A', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/140.0 Safari/537.36', '-o', f, '-w', '%{http_code} %{url_effective}', u], capture_output=True, text=True)
    st = r.stdout.strip()
    t = open(f, encoding='utf-8', errors='ignore').read() if os.path.exists(f) else ''
    low = t.lower()
    plats = [k for k, p in PLAT.items() if re.search(p, low)]
    anos = [int(a) for a in re.findall(r'(?:©|&copy;|copyright)\s*(?:\d{4}\s*[-–]\s*)?(20\d\d)', low)]
    ttl = re.search(r'<title[^>]*>(.*?)</title>', t, re.S | re.I)
    return dict(x, st=st, plats=plats, ano=max(anos) if anos else None, title=(ttl.group(1).strip()[:80] if ttl else ''), tam=len(t))
with cf.ThreadPoolExecutor(16) as ex:
    R = list(ex.map(get, D))
json.dump(R, open(A + '/sites.json', 'w'), ensure_ascii=False)
import collections
print(collections.Counter(r['st'].split()[0] for r in R))
print(collections.Counter(p for r in R for p in r['plats']).most_common(20))
