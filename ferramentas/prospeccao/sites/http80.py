# Tenta de novo, com curl, por http:// (porta 80) e por https://, os domínios que não abriram no navegador.
# Uso (na pasta de trabalho): python3 -I ferramentas/prospeccao/sites/http80.py entrada.json saida.json
#   entrada: [[id, dominio, erro_do_navegador], ...]   (o id é o do lead: o fid do Google ou o id do político)
#   saída: para cada domínio, o status, o tamanho, o título, um trecho do texto e os telefones de cada esquema.
#   As páginas ficam em pg80/ na pasta atual.
# Alguns sites só respondem na porta 80 (sem certificado), e o navegador desiste antes. Usado no lote 1 (08/12/2026).
import json, re, subprocess, hashlib, os, html as H, concurrent.futures as cf, sys
E = json.load(open(sys.argv[1])); os.makedirs('pg80', exist_ok=True)
def um(t):
    fid, dom, err = t; out = {'fid': fid, 'dom': dom, 'erro_nav': err}
    for esq in ('http://', 'https://'):
        f = 'pg80/' + hashlib.md5((esq + dom).encode()).hexdigest()[:12] + '.html'
        r = subprocess.run(['curl', '-sS', '-L', '--max-time', '25', '-A', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/140.0 Safari/537.36', '-o', f, '-w', '%{http_code} %{url_effective}', esq + dom + '/'], capture_output=True, text=True)
        st = r.stdout.strip(); html = open(f, encoding='utf-8', errors='ignore').read() if os.path.exists(f) else ''
        s = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', html, flags=re.S | re.I)
        txt = re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
        ttl = re.search(r'<title[^>]*>(.*?)</title>', html, re.S | re.I)
        out[esq] = {'st': st, 'tam': len(html), 't': (H.unescape(ttl.group(1)).strip()[:80] if ttl else ''), 'txt': txt[:600], 'err': r.stderr.strip()[:100],
                    'tels': list(dict.fromkeys(re.findall(r'\(?\d{2}\)?\s?9?\d{4}[-\s.]?\d{4}', txt)))[:6]}
    return out
with cf.ThreadPoolExecutor(16) as ex: R = list(ex.map(um, E))
json.dump(R, open(sys.argv[2], 'w'), ensure_ascii=False)
for o in R:
    a, b = o['http://'], o['https://']
    print(f"{o['dom']:32} http {a['st'][:3]} {a['tam']:7} {a['t'][:40]!r:44} | https {b['st'][:3]} {b['tam']:7} {b['t'][:40]!r}")
