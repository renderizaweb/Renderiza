# Acha o @ de cada revenda (do Google ou testando variações do nome no embed público) e lê seguidores, posts e os 6 últimos.
# Uso: python3 -I ferramentas/prospeccao/automotivo/ig-carros.py alvo.json igcar.jsonl th
#   entrada: alvo.json (alvo.py); saída: igcar.jsonl (cada revenda com ig, ig_fonte = google ou adivinhado, ig_nome,
#   seguidores, posts_total, ultimos = os 6 últimos posts com data e legenda) e as fotos em th/<@>/
# "adivinhado" só confere o nome do perfil: no lote 1, 5 dos @ adivinhados eram de outra conta (uma marca, uma pessoa,
# uma loja de outra cidade). Confira cidade e telefone com ferramentas/prospeccao/conferir-ig.py antes de usar.
# Lote 1 (08/12/2026): 155 → 125 com Instagram → 72 com post nos últimos 45 dias.
import json, re, sys, os, unicodedata, datetime, concurrent.futures as cf
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # ferramentas/, onde está o igembed.py
from igembed import perfil
ent, sai, th = sys.argv[1:4]
def norm(s): return unicodedata.normalize('NFKD', (s or '').lower()).encode('ascii', 'ignore').decode()
GEN = r'\b(multimarcas?|veiculos?|automoveis|automovel|seminovos?|semi novos?|usados?|carros?|cars?|motors?|auto|autos|premium|imports?|importados?|comercio|ltda|me|eireli|loja|garagem|garage|store|e|de|do|da|dos|das|the|sp|ve[ií]culos|revenda|revendedora|automotiva|automotive|consultoria|group|grupo)\b'
SUF = ['veiculos', 'multimarcas', 'motors', 'automoveis', 'car', 'cars', 'seminovos', 'premium', 'imports', 'garage', 'auto']
def nucleo(nome):
    base = norm(re.split(r'\s[|\-–(]\s?|\s-\s|\|', nome)[0])
    full = re.sub(r'[^a-z0-9]', '', base)
    n = re.sub(GEN, ' ', base)
    return re.sub(r'[^a-z0-9]', '', n), full, [w for w in re.sub(r'[^a-z0-9 ]', ' ', n).split() if len(w) > 2]
def variantes(nome, cid):
    c, full, _ = nucleo(nome)
    v = [full]
    if c:
        v += [c] + [c + s for s in SUF] + [f'{c}_{s}' for s in SUF[:3]] + [f'{c}.{s}' for s in SUF[:3]] + [c + 'oficial', (c + cid)[:30]]
    out = []
    for x in v:
        if x and x not in out and 3 <= len(x) <= 30: out.append(x)
    return out[:16]
def confere(ig, nome):
    c, full, pal = nucleo(nome)
    fn = re.sub(r'[^a-z0-9]', '', norm(ig.get('nome'))) + re.sub(r'[^a-z0-9]', '', norm(ig['u']))
    return bool(pal) and all(w in fn for w in pal[:2])
def ig_google(d):
    for u in [d.get('site', '')] + (d.get('redes') or []):
        m = re.search(r'instagram\.com/([A-Za-z0-9_.]+)', u or '')
        if m and m.group(1).lower() not in ('p', 'reel', 'explore', 'accounts', 'stories'): return m.group(1).rstrip('.')
def um(d):
    cid = re.sub(r'[^a-z]', '', norm(re.sub(r'^.* em ', '', d['q']).rsplit(' ', 1)[0]))
    u = ig_google(d); fonte = 'google'; p = None
    if u: p = perfil(u, f'{th}/{u}')
    else:
        fonte = 'adivinhado'
        for x in variantes(d['nome'], cid):
            r = perfil(x)
            if r.get('seguidores') is not None and confere(r, d['nome']):
                u = x; p = perfil(x, f'{th}/{x}'); break
    if not p: return {**d, 'ig': None}
    for q in p.get('posts', []): q.pop('img', None)
    return {**d, 'ig': u, 'ig_fonte': fonte, 'ig_nome': p.get('nome'), 'seguidores': p.get('seguidores'), 'posts_total': p.get('posts_total'), 'ultimos': p.get('posts', []), 'ig_erro': p.get('erro')}
L = json.load(open(ent))
with cf.ThreadPoolExecutor(4) as ex, open(sai, 'w') as o:
    for r in ex.map(um, L):
        o.write(json.dumps(r, ensure_ascii=False) + '\n'); o.flush()
