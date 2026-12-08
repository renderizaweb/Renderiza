# Gera os domínios possíveis de cada revenda e consulta o DNS do Google (dns.google).
# Uso: python3 -I ferramentas/prospeccao/automotivo/variantes.py pool.json dns.json
#   entrada: as revendas (no lote 1, o igcar-all.json: as 155 do alvo com o Instagram); cada uma com fid, nome, q (a
#            busca do Maps, de onde sai a cidade), site, redes, ig e ig_fonte; "cid" (opcional) = apelidos da cidade
#   saída: {fid: [[domínio, ip | servfail | sem-A | erro], ...]} só com os domínios que existem ("nao" = nxdomain sai)
# Os nomes: o nome inteiro, o núcleo (sem multimarcas, veículos...), núcleo + sufixos, núcleo + cidade e o @, em .com.br
# e .com; o nome e o núcleo também em .net, .net.br e .auto.br. SERVFAIL e erro ficam (conferir). Para reconferir um
# domínio no Cloudflare: curl -H 'accept: application/dns-json' 'https://cloudflare-dns.com/dns-query?name=<d>&type=A'
# (no lote 1 foi o que mostrou o eurocarmultimarcas.com). Lote 1 (08/12/2026): 155 revendas, 8.041 domínios, 1.679
# existem; para as 39 finalistas, 2.077 nomes e 434 existem. Cidade fora do dicionário CID entra pelo nome sem acento.
import json, re, sys, unicodedata, subprocess, concurrent.futures as cf
ent, sai = sys.argv[1:3]
def norm(s): return unicodedata.normalize('NFKD', (s or '').lower()).encode('ascii', 'ignore').decode()
GEN = r'\b(multimarcas?|multmarcas|veiculos?|automoveis|automovel|seminovos?|semi|novos?|usados?|carros?|cars?|motors?|auto|autos|premium|imports?|importados?|comercio|com|ltda|me|eireli|loja|lojas|garagem|garage|store|e|de|do|da|dos|das|the|ve[ií]culos|revenda|revendedora|automotiva|automotive|consultoria|consultora|group|grupo|venda|compra|troca|oficial)\b'
SUF = ['veiculos', 'multimarcas', 'automoveis', 'motors', 'car', 'cars', 'seminovos', 'autos', 'auto', 'imports', 'premium', 'automotiva', 'consultoria']
CID = {'Campinas': ['campinas', 'cps'], 'Sorocaba': ['sorocaba'], 'Jundiaí': ['jundiai'], 'Piracicaba': ['piracicaba', 'pira'], 'Ribeirão Preto': ['ribeiraopreto', 'rp', 'rib'],
       'São José do Rio Preto': ['riopreto', 'rp', 'sjrp'], 'Bauru': ['bauru'], 'Santos': ['santos'], 'São José dos Campos': ['sjc', 'saojosedoscampos'], 'Curitiba': ['curitiba', 'cwb'],
       'Londrina': ['londrina', 'ldn'], 'Florianópolis': ['floripa', 'florianopolis', 'fln'], 'Balneário Camboriú': ['bc', 'balneariocamboriu', 'balneario'], 'Porto Alegre': ['poa', 'portoalegre'],
       'Belo Horizonte': ['bh', 'mg'], 'Uberlândia': ['udi', 'uberlandia'], 'Rio de Janeiro': ['rj', 'rio'], 'Vitória': ['es', 'vitoria'], 'Goiânia': ['goiania', 'gyn', 'go'],
       'Campo Grande': ['cg', 'ms', 'campogrande'], 'Brasília': ['df', 'bsb', 'brasilia']}
def cidade(q): return re.sub(r'^.* em ', '', q).rsplit(' ', 1)[0]
def ig_de(d):
    for u in [d.get('site', '')] + (d.get('redes') or []):
        m = re.search(r'instagram\.com/([A-Za-z0-9_.]+)', u or '')
        if m: return m.group(1).lower()
    return d.get('ig') if d.get('ig_fonte') == 'google' else None
def doms(d):
    base = norm(re.split(r'\s[|\-–•(]\s?|\s-\s|\||•', d['nome'])[0])
    full = re.sub(r'[^a-z0-9]', '', base)
    core = re.sub(r'[^a-z0-9]', '', re.sub(GEN, ' ', base))
    nomes = [full, core] + [core + s for s in SUF] + [s + core for s in ('auto', 'grupo')]
    cid = cidade(d.get('q', ''))
    for c in list(CID.get(cid) or [re.sub(r'[^a-z]', '', norm(cid))]) + list(d.get('cid') or []):
        if c: nomes += [core + c, full + c]
    ig = ig_de(d) or (d.get('ig') if d.get('ig') else None)
    if ig:
        igs = re.sub(r'[^a-z0-9]', '', ig)
        igcore = re.sub(r'[^a-z0-9]', '', re.sub(GEN, ' ', re.sub(r'[._]', ' ', ig)))
        nomes += [igs, igcore] + [igcore + s for s in SUF[:4]]
    out = []
    for n in nomes:
        if not n or len(n) < 3: continue
        for t in ('.com.br', '.com'):
            if n + t not in out: out.append(n + t)
    for n in (full, core):
        if n and len(n) >= 3:
            for t in ('.net', '.net.br', '.auto.br'):
                out.append(n + t)
    s = (d.get('site') or '').lower()
    m = re.match(r'https?://(?:www\.)?([^/]+)', s)
    if m and 'instagram' not in m.group(1) and 'wa.me' not in m.group(1) and 'linktr' not in m.group(1): out.insert(0, m.group(1))
    return list(dict.fromkeys(out))
def dns(h):
    r = subprocess.run(['curl', '-s', '--max-time', '12', f'https://dns.google/resolve?name={h}&type=A'], capture_output=True, text=True).stdout
    try: j = json.loads(r)
    except Exception: return 'erro'
    if j.get('Status') == 3: return 'nao'
    if j.get('Status') == 2: return 'servfail'
    a = [x['data'] for x in j.get('Answer', []) if x.get('type') in (1, 5)]
    return a[0] if a else 'sem-A'
L = json.load(open(ent))
tarefas = [(d['fid'], h) for d in L for h in doms(d)]
print(len(L), 'revendas,', len(tarefas), 'domínios para testar', flush=True)
with cf.ThreadPoolExecutor(24) as ex:
    res = list(ex.map(lambda t: (t[0], t[1], dns(t[1])), tarefas))
out = {}
for fid, h, r in res:
    if r not in ('nao',): out.setdefault(fid, []).append([h, r])
json.dump(out, open(sai, 'w'), ensure_ascii=False, indent=0)
print('revendas com algum domínio que existe:', len(out), '| domínios que existem:', sum(len(v) for v in out.values()))
