# Lê o embed público do Instagram de cada político do corte: seguidores, número de posts e as 6 últimas legendas com
# data (ferramentas/igembed.py).
# Uso: python3 -I ferramentas/prospeccao/politicos/ig-lote.py <pasta>
#   entrada: <pasta>/curtos.json (tse-jovens.py; o @ no campo instagram)
#   saída: <pasta>/ig.jsonl (acrescenta e retoma de onde parou) e as fotos em <pasta>/th/<@>/
# Uma leitura a cada 1,5 s. "sem contextJSON" = o embed não respondeu (perfil fechado ou @ errado): abrir no navegador.
# Lote 1 (08/12/2026): 80 @ tentados, 64 lidos.
import json, sys, os, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # ferramentas/, onde está o igembed.py
from igembed import perfil
P = sys.argv[1]
C = json.load(open(P + '/curtos.json'))
arq = P + '/ig.jsonl'
feitos = {json.loads(l)['u'] for l in open(arq) if l.strip()} if os.path.exists(arq) else set()
out = open(arq, 'a')
for e in C:
    u = e.get('instagram') or e.get('ig')
    if not u or u in feitos: continue
    try: r = perfil(u, P + '/th/' + u)
    except Exception as x: r = {'u': u, 'erro': str(x)[:100]}
    for p in r.get('posts', []): p.pop('img', None)
    out.write(json.dumps(r, ensure_ascii=False) + '\n'); out.flush()
    feitos.add(u)
    time.sleep(1.5)
