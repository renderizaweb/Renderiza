# Os domínios possíveis de cada político e o DNS de cada um (dns.google; SERVFAIL conta como "existe, conferir").
# Uso: python3 -I ferramentas/prospeccao/politicos/variantes.py pol.json dns.json
#   pol.json (pol-json.py monta a partir do curtos.json): [{"id": "burcao", "nomes": ["guilherme burcao", "burcao"],
#            "civil": "o nome civil do TSE", "cid": ["marilia"], "ig": "usuario", "cidade": "marilia", "sq": "..."}]
#     nomes: o nome de urna e os apelidos; civil: o nome civil; cid: os apelidos da cidade (sem ele, a cidade sem espaço)
#   saída: {id: [[domínio, ip | servfail | sem-A | erro], ...]}, só os que existem (nxdomain sai)
# Os nomes: urna, civil (primeiro e último, primeiro e segundo, os dois últimos) e o @; cada um com vereador/ver/dep/
# deputado na frente, oficial/ofc/vereador no fim e a cidade; em .com.br e .com todos, e os principais em mais 13
# terminações. Lote 1 (08/12/2026): 15 políticos, 4.730 domínios (234 a 466 por político). Naquela rodada o nome civil
# e a cidade estavam escritos no script; aqui vêm da entrada.
import json, re, sys, unicodedata, subprocess, itertools, concurrent.futures as cf
ent, sai = sys.argv[1:3]
def norm(s): return re.sub(r'[^a-z0-9 ]', '', unicodedata.normalize('NFKD', (s or '').lower()).encode('ascii', 'ignore').decode())
PRE = ['vereador', 'vereadora', 'ver', 'dep', 'deputado', 'deputada', 'depestadual']
SUF = ['oficial', 'vereador', 'vereadora', 'ofc']
TLD_TODOS = ['.com.br', '.com']
TLD_MAIS = ['.net', '.net.br', '.org', '.org.br', '.site', '.online', '.blog.br', '.info', '.me', '.app.br', '.vc', '.adv.br', '.tv.br']
STOP = {'de', 'da', 'do', 'dos', 'das', 'e'}
def doms(p):
    nomes = [norm(n) for n in p['nomes']]
    civ = [w for w in norm(p.get('civil', '')).split() if w not in STOP]
    base = set()
    for n in nomes:
        w = [x for x in n.split() if x not in STOP]
        base.add(''.join(w))
        if len(w) >= 2:
            base.add(w[0] + w[-1]); base.add(''.join(w[1:])); base.add(w[-1])
    if len(civ) >= 2:
        base.add(civ[0] + civ[-1]); base.add(''.join(civ)); base.add(civ[0] + civ[1])
        if len(civ) >= 3: base.add(civ[0] + civ[1] + civ[-1]); base.add(civ[-2] + civ[-1])
    ig = re.sub(r'[^a-z0-9]', '', (p.get('ig') or '').lower())
    if ig: base.add(ig)
    base = {b for b in base if len(b) >= 4}
    principais = sorted(base, key=len)
    formas = set(base)
    for b in base:
        for pre in PRE: formas.add(pre + b)
        for s in SUF: formas.add(b + s)
        for c in p.get('cid') or [norm(p.get('cidade', '')).replace(' ', '')]: formas.add(b + c)
    out = []
    for f in sorted(formas):
        for t in TLD_TODOS: out.append(f + t)
    for f in principais:
        for t in TLD_MAIS: out.append(f + t)
    return list(dict.fromkeys(out))
def dns(h):
    for tentativa in range(3):
        r = subprocess.run(['curl', '-s', '--max-time', '12', f'https://dns.google/resolve?name={h}&type=A'], capture_output=True, text=True).stdout
        try: j = json.loads(r); break
        except Exception: j = None
    if j is None: return 'erro'
    if j.get('Status') == 3: return 'nao'
    if j.get('Status') == 2: return 'servfail'
    a = [x['data'] for x in j.get('Answer', []) if x.get('type') in (1, 5)]
    return a[0] if a else 'sem-A'
P = json.load(open(ent))
tarefas = [(p['id'], h) for p in P for h in doms(p)]
print(len(P), 'políticos,', len(tarefas), 'domínios para testar', flush=True)
with cf.ThreadPoolExecutor(24) as ex:
    res = list(ex.map(lambda t: (t[0], t[1], dns(t[1])), tarefas))
out = {}
for pid, h, r in res:
    if r != 'nao': out.setdefault(pid, []).append([h, r])
json.dump(out, open(sai, 'w'), ensure_ascii=False, indent=0)
print('erros:', sum(1 for x in res if x[2] == 'erro'))
for pid, v in out.items(): print(pid, v)
