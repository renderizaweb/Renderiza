# O CSV da varredura de um lote: uma linha por lugar lido, com a etapa em que parou e o motivo. Vai para
# prospeccao/automotivo/dados/<data>-varredura.csv, para a próxima leva pular quem já foi lido (pelo fid).
# Uso: python3 -I ferramentas/prospeccao/automotivo/csv-lote.py <pasta de trabalho> <saída.csv>
#   lê da pasta: candidatos.jsonl (filtrar.py), sites.json (os que já mostravam domínio no cartão, só no lote 1),
#   det*.jsonl e r1/det*.jsonl (maps-lugar.mjs), todos.json (juntar.py), quebrados.json, igcar-all.json (o
#   ig-carros.py com _dias e _motivo), fase2.json (separar.py), curta.json (as finalistas)
#   e, do repositório, as fichas (prospeccao/automotivo/leads/) e a tabela das finalistas sem motivo do investigados.md.
# Sem telefone, sem endereço e sem nome de pessoa: lugar que não é de carro (advogado, clínica...) fica fora do CSV e
# só entra na contagem. As anotações de cada loja (OUTRA_CONTA, A_MAO, MOTIVO) são do lote 1: troque na próxima leva.
import csv, glob, json, os, re, sys, unicodedata
from pathlib import Path
P, SAI = sys.argv[1], sys.argv[2]
RAIZ = Path(__file__).resolve().parents[3]
def j(n, padrao=None):
    f = os.path.join(P, n)
    return json.load(open(f)) if os.path.exists(f) else padrao
def norm(s): return unicodedata.normalize('NFKD', (s or '').lower()).encode('ascii', 'ignore').decode()
def chave(s): return re.sub(r'[^a-z0-9]', '', norm(s))[:5]
# Anotações do lote 1 (08/12/2026), pela chave do nome (5 primeiras letras, sem acento):
OUTRA_CONTA = {  # @ adivinhado que não é da loja: o @ não vai para o CSV
    'lacer': 'o @ adivinhado é de outra conta (887 mil seguidores); o Instagram da loja não foi achado',
    'indyc': 'o @ adivinhado é de uma marca, não da loja; o Instagram da loja não foi achado',
    'wilso': 'o @ adivinhado é de uma marca, não da loja; o Instagram da loja não foi achado',
    'maste': 'o @ adivinhado marca São José do Rio Preto nos posts: é de outra loja (a do Google é de Goiânia)',
    'proen': 'o @ adivinhado tem telefones de DDD 41 nas legendas: parece ser de outra loja (a do Google é de Campinas)',
    'ramal': 'o @ testado é de uma pessoa, não da loja',
    'brito': 'o @ testado é de uma pessoa, não da loja',
}
A_MAO = {'euroc', 'bavel', 'carma', 'grill', 'veicu', 'gigan', 'vitor'}  # site conferido à mão (relatório do lote, seção 6)
A_MAO_NOME = ('mult car bauru', 'prime veiculos bauru')  # idem, fora do alvo (o site do Google não abriu no curl)
MOTIVO = {  # finalistas e ativas que saíram com motivo
    'legad': 'finalista, fora: o domínio dela existe e não deu para fechar se o site está no ar',
    'maced': 'finalista, fora: o Instagram achado não é dela com certeza, e o macedoveiculos.com.br é de outra loja',
    'rocha': 'finalista, fora: contratou sistema de revenda (rochaveiculoses.com.br registrado em 04/02/2026 com a AutoCerto)',
    'ntfve': 'ativa, fora: tem site (conferido à mão; o domínio não ficou anotado)',
}
CARRO = r'carro|\bcar\b|cars|auto|ve[ií]c|motors|multimarcas|seminov|revend|garag|concession'
def cidade_uf(d):
    m = re.search(r',\s*([^,]+?) - ([A-Z]{2})(?:,|$)', d.get('endereco') or '')
    if m: return m.group(1).strip(), m.group(2)
    q = re.sub(r'^.* em ', '', d.get('q') or '')
    return q.rsplit(' ', 1)[0], (q.rsplit(' ', 1)[1] if ' ' in q else '')
def site_publico(u):  # link de WhatsApp leva o número: fica só 'WhatsApp'
    return 'WhatsApp' if re.search(r'wa\.me|whatsapp', u or '', re.I) else (u or '')[:120]
def num(x):
    try: return int(str(x or 0).replace('.', ''))
    except Exception: return 0
# fichas e as 19 finalistas sem motivo
fichas = {}
for f in sorted((RAIZ / 'prospeccao/automotivo/leads').glob('aut-*.md')):
    fm = dict(re.findall(r'^(\w+): (.*)$', f.read_text().split('---')[1], re.M))
    fichas[chave(fm['nome'])] = (fm['ref'], fm.get('instagram', '').strip('"'))
sem_motivo = {}
inv = (RAIZ / 'prospeccao/automotivo/investigados.md').read_text()
bloco = inv.split('### As 19 finalistas sem motivo registrado')[1] if '### As 19 finalistas sem motivo registrado' in inv else ''
for l in bloco.splitlines():
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    if len(c) == 6 and c[0] not in ('Loja', '---'):
        sem_motivo[chave(c[0])] = re.sub(r'\*\*', '', c[5])
cand = [json.loads(l) for l in open(os.path.join(P, 'candidatos.jsonl'))]
card = {d['fid']: d for d in j('sites.json', [])}
det = {}
for f in sorted(glob.glob(os.path.join(P, 'det*.jsonl'))) + sorted(glob.glob(os.path.join(P, 'r1/det*.jsonl'))):
    for l in open(f):
        try: d = json.loads(l)
        except Exception: continue
        if d.get('erro') and 'categoria' not in d: det.setdefault(d['fid'], None); continue
        det[d['fid']] = d
todos = {d['fid']: d for d in j('todos.json', [])}
queb = {d['fid']: d for d in j('quebrados.json', [])}
pool = {d['fid']: d for d in j('igcar-all.json', [])}
f2 = j('fase2.json', {'tem': {}, 'abrir': {}}); tem = f2['tem']
curta = set(j('curta.json', []))
COLS = ['fid', 'nome', 'cidade', 'uf', 'busca', 'nota', 'avaliacoes', 'categoria', 'site_google', 'tipo_site', 'site_teste',
        'instagram', 'ig_fonte', 'seguidores', 'posts', 'ultimo_post', 'site_achado', 'etapa', 'ref', 'observacao']
linhas, fora_do_csv = [], 0
for c in cand:
    fid = c['fid']; d = todos.get(fid) or det.get(fid) or c
    k = chave(c['nome'])
    cat = (d.get('categoria') or '') if d is not c else ''
    if not cat:
        m = re.search(r'\d,\d\s*\([\d.]+\)\s*([^·]+)', c.get('txt') or ''); cat = m.group(1).strip() if m else ''
        cat = re.split(r'\s{2,}|\(|\d|\s(?:Aberto|Fechado|Abre|Fecha)\b', cat)[0].strip()  # o cartão às vezes emenda o horário ou o telefone
    cid, uf = cidade_uf(d)
    r = dict(fid=fid, nome=c['nome'], cidade=cid, uf=uf, busca=c['q'], nota=c['nota'], avaliacoes=num(c['aval']),
             categoria=cat, site_google=site_publico(d.get('site') or c.get('site') or ''), tipo_site=d.get('_site', ''),
             site_teste='', instagram='', ig_fonte='', seguidores='', posts='', ultimo_post='', site_achado='', etapa='',
             ref='', observacao='')
    if fid in card:
        s = card[fid]
        if not re.search(CARRO, norm(c['nome'] + ' ' + cat)): fora_do_csv += 1; continue
        r['site_teste'] = s['st'].split()[0] + (' ' + s['title'][:60] if s.get('title') else '')
        r['etapa'] = 'domínio no cartão do Maps (sem detalhes)'
        r['observacao'] = 'o site foi baixado, mas não passou pela checagem de site quebrado'
    elif fid not in det:
        if not re.search(CARRO, norm(c['nome'] + ' ' + cat)): fora_do_csv += 1; continue
        r['etapa'] = 'categoria do cartão não é de revenda (sem detalhes)'
    elif det[fid] is None:
        r['etapa'] = 'erro na leitura do Maps'
        r['observacao'] = 'os detalhes não foram lidos; ler de novo'
    elif fid not in todos:
        if det[fid].get('fechado'): r['etapa'] = 'fechado'
        else:
            r['etapa'] = 'categoria do Google não é de revenda'
            if norm(cat).startswith('consult'): r['observacao'] = 'consultoria de carro pelo nome; o filtro do lote 1 tirou a categoria "Consultoria": olhar no lote 2'
    else:
        q = queb.get(fid)
        if q: r['site_teste'] = q['st'].split()[0] + (': ' + q['quebrado'] if q.get('quebrado') else '')
        if fid in tem: r['site_achado'] = ' '.join(tem[fid][:3])
        if d['_gsp']: r['etapa'] = 'Grande SP (fora do recorte)'
        elif d['_av'] < 25: r['etapa'] = 'menos de 25 avaliações'
        elif d['_nota'] < 4.5: r['etapa'] = 'nota abaixo de 4,5'
        elif fid not in pool:
            if q and (q.get('quebrado') or '').startswith('não abre'):
                r['etapa'] = 'site do Google não abriu no curl (o DNS responde)'
                r['observacao'] = 'tem site (conferido à mão)' if norm(c['nome']).startswith(A_MAO_NOME) else 'conferir no navegador'
            elif not q: r['etapa'] = 'tem domínio no Google (não testado)'; r['observacao'] = 'mais de 800 avaliações'
            else: r['etapa'] = 'tem site próprio (o do Google abre)'
        else:
            g = pool[fid]; ativo = bool(g.get('ig')) and g['_dias'] <= 45
            if g.get('ig') and k not in OUTRA_CONTA and (g.get('ig_fonte') == 'google' or ativo or fid in curta):
                r['instagram'] = '@' + g['ig']; r['ig_fonte'] = g.get('ig_fonte') or ''
                r['seguidores'] = g.get('seguidores') if g.get('seguidores') is not None else ''
                r['posts'] = g.get('posts_total') if g.get('posts_total') is not None else ''
                ds = [p['data'] for p in g.get('ultimos') or [] if p.get('data')]
                r['ultimo_post'] = max(ds) if ds else ''
            r['observacao'] = g.get('_motivo', '')
            if fid in curta:
                if k in fichas:
                    r['etapa'] = 'ficha'; r['ref'], ig = fichas[k]
                    if ig: r['instagram'] = ig
                elif k in MOTIVO: r['etapa'] = MOTIVO[k].split(':')[0]; r['observacao'] = MOTIVO[k].split(': ', 1)[1]
                else:
                    r['etapa'] = 'finalista, sem motivo anotado'
                    r['observacao'] = (sem_motivo.get(k) or 'ver investigados.md') + ' (investigados.md)'
                if k in OUTRA_CONTA: r['observacao'] = OUTRA_CONTA[k] + '; ' + r['observacao']
            elif not g.get('ig'): r['etapa'] = 'Instagram não achado'
            elif g.get('ig_erro') and g.get('seguidores') is None: r['etapa'] = 'Instagram não lido (o embed não respondeu)'
            elif not ativo: r['etapa'] = 'Instagram parado (último post há mais de 45 dias)'
            elif k in OUTRA_CONTA: r['etapa'] = 'Instagram ativo, mas o @ é de outra conta'; r['observacao'] = OUTRA_CONTA[k]
            elif fid in tem:
                r['etapa'] = 'tem site (achado na checagem de nomes)'
                r['observacao'] = 'conferido à mão' if k in A_MAO else 'achado pela leitura automática (casar.py), não conferido um a um'
            elif k in MOTIVO: r['etapa'] = 'ativa, fora'; r['observacao'] = MOTIVO[k].split(': ', 1)[1]
            else: r['etapa'] = 'Instagram ativo, não finalista'; r['observacao'] = 'o motivo não foi anotado'
    linhas.append(r)
linhas.sort(key=lambda r: (r['ref'] == '', r['ref'], r['uf'], r['cidade'], r['nome']))
with open(SAI, 'w', newline='', encoding='utf-8') as o:
    w = csv.DictWriter(o, COLS); w.writeheader(); w.writerows(linhas)
from collections import Counter
print(len(linhas), 'linhas;', fora_do_csv, 'lugares que não são de carro ficaram fora')
for e, n in Counter(r['etapa'] for r in linhas).most_common(): print(f'{n:5}  {e}')
