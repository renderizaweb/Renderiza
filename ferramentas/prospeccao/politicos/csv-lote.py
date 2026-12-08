"""Os CSVs de um lote de políticos (vereadores e deputados), para prospeccao/politicos/dados/: uma linha por político
do corte do TSE, com a etapa em que parou e o motivo. A próxima leva pula quem já foi olhado (pelo sq).

Uso: python3 -I ferramentas/prospeccao/politicos/csv-lote.py <pasta> <pasta de saída> [--ig ig.jsonl] [--data AAAA-MM-DD]
  <pasta>: a do tse-jovens.py (curtos.json e deputados26.json); --ig: a saída do ig-lote.py (padrão: <pasta>/ig.jsonl);
  --data: o dia do lote (o nome dos arquivos e a régua de 45 dias do Instagram).
  Saída: <data>-tse-vereadores-jovens.csv e <data>-tse-deputados-jovens.csv.

Sem e-mail, sem data de nascimento, sem nome civil (regra 5 do prospeccao/README.md). As anotações de cada político
(REFS, OBS, OBS_DEP, LIDOS, OLHADOS e os dois deputados lidos à parte) são do lote 1 (08/12/2026): troque na próxima leva.
"""
import argparse, csv, json, re, sys, datetime as dt
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("pasta", type=Path)
ap.add_argument("saida", type=Path)
ap.add_argument("--ig", type=Path)
ap.add_argument("--data", default=dt.date.today().isoformat())
a = ap.parse_args()
S, OUT = a.pasta, a.saida
cur = json.load(open(S / "curtos.json", encoding="utf-8"))
dep = json.load(open(S / "deputados26.json", encoding="utf-8"))
ig = {}
for l in open(a.ig or S / "ig.jsonl", encoding="utf-8"):
    if l.strip():
        d = json.loads(l)
        ig[d["u"].lower()] = d
# os dois deputados lidos à parte no lote 1 (o embed de 08/12/2026, anotado no relatório)
ig.setdefault("joaosantosdosocial", {"u": "joaosantosdosocial", "seguidores": 59272, "posts_total": 648, "posts": [
    {"data": "2026-12-04", "legenda": ""}]})
ig.setdefault("osmarteixeiraitajai", {"u": "osmarteixeiraitajai", "seguidores": 197625, "posts_total": 2338, "posts": [
    {"data": "2026-12-08", "legenda": ""}]})

HOJE = dt.date.fromisoformat(a.data)
CORTE = HOJE - dt.timedelta(days=45)
RUA = re.compile(r"\b(ruas?|bairros?|buracos?|tapa-buraco|asfalt\w*|recape\w*|cal[çc]ament\w*|paviment\w*|ilumina\w*|"
                 r"posto de sa[úu]de|ubs|psf|escolas?|creches?|pra[çc]as?|indica[çc][ãa]o|indica[çc][õo]es|"
                 r"requeriment\w*|pedido atendido|obras?|esgoto|enchentes?|alagament\w*|drenagem|"
                 r"limpeza|poda|l[âa]mpadas?|[ôo]nibus|ponte|estrada|cal[çc]ada)\b", re.I)
REDES = re.compile(r"in?s?tagram|facebook|tiktok|youtu|twitter|x\.com|threads|kwai|linkedin|t\.me|wa\.me|whatsapp|"
                   r"linktr|spotify|deezer|twibbonize|1drv\.ms|gettr|soundcloud|bit\.ly|votepeloclima|drive\.google|^@|"
                   r"^(?!(?:site|https?)\b)[a-z]+\s*:", re.I)

REFS = {  # sq → (ref, situação)
    "250002241263": ("POL-001", "potencial"), "80002226315": ("POL-002", "potencial"),
    "240002257716": ("POL-003", "potencial"), "130002544403": ("POL-004", "potencial"),
    "160002127332": ("POL-005", "potencial"), "170001880889": ("POL-006", "potencial"),
    "170002213627": ("POL-007", "potencial"), "130002347130": ("POL-008", "potencial"),
    "250002283639": ("POL-009", "potencial"), "250002342590": ("POL-010", "potencial"),
    "200001914378": ("POL-011", "reserva"), "250002007854": ("POL-012", "reserva"),
    "190002173527": ("POL-013", "reserva"), "250002255283": ("POL-014", "reserva"),
    "250002292714": ("POL-015", "reserva"), "240002539565": ("POL-016", "reserva"),
}
OBS = {  # sq → observação (o que o lote 1 viu)
    "250002126089": "fora: investigado pelo MP de SP (6ª Promotoria de Araçatuba) por um evento religioso numa escola "
                    "(Gazeta do Povo); Instagram não procurado",
    "250001963724": "o case (Mateuzinho Silva): cliente, fora da prospecção",
    "190001992860": "Instagram declarado em maiúsculas, não lido no lote 1: olhar no lote 2",
}
OBS_DEP = {
    "130002544403": "ficha POL-004 (potencial)",
    "240002539565": "ficha POL-016 (reserva): locutor, página de notícias com equipe",
}


def ig_info(u):
    d = ig.get(u)
    if not d:
        return None
    if "seguidores" not in d:
        return {"erro": d.get("erro", "sem leitura")}
    datas = [p["data"] for p in d.get("posts", []) if p.get("data")]
    rua = sum(1 for p in d.get("posts", []) if RUA.search(p.get("legenda") or ""))
    return {"seguidores": d["seguidores"], "posts": d.get("posts_total", ""), "ultimo": max(datas) if datas else "",
            "rua": rua if any(p.get("legenda") for p in d.get("posts", [])) else ""}


def sites(redes):
    out = []
    for r in redes or []:
        r = r.strip()
        if not r or REDES.search(r):
            continue
        r = re.sub(r"^(site|SITE)\s*:\s*", "", r)
        r = re.sub(r"^https?://", "", r, flags=re.I).rstrip("/").lower()
        if "." in r and r not in out:
            out.append(r)
    return " ".join(out)


import unicodedata


def chave(nome, uf):
    nome = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().upper().split()
    return (" ".join(nome), uf)
nomes_dep = {chave(d["nome"], d["uf"]) for d in dep}  # o mesmo nome civil no mesmo estado
OUT.mkdir(parents=True, exist_ok=True)

# ---------- vereadores ----------
cols = ["sq", "uf", "municipio", "urna", "partido", "idade", "pos", "cadeiras", "votos", "votos_cidade", "instagram",
        "seguidores", "posts", "ultimo_post", "legendas_rua", "site_declarado", "eleito_deputado_2026", "etapa", "ref",
        "observacao"]
linhas, funil = [], {}
for c in cur:
    sq = c["sq"]
    i = ig_info(c["instagram"]) if c["instagram"] else None
    ref, sit = REFS.get(sq, ("", ""))
    if sq == "250001963724":
        etapa = "o case"
    elif not c["instagram"]:
        etapa = "sem Instagram declarado"
    elif i is None:
        etapa = "Instagram não lido"
    elif "erro" in i:
        etapa = "Instagram não lido (o embed não respondeu)"
    elif not i["ultimo"] or dt.date.fromisoformat(i["ultimo"]) < CORTE:
        etapa = "parado (sem post em 45 dias)"
    elif ref:
        etapa = "finalista"
    else:
        etapa = "ativo, não finalista"
    funil[etapa] = funil.get(etapa, 0) + 1
    obs = OBS.get(sq, "")
    if c["urna"].strip() == "GUILHERME AMARAL":
        obs = "declarou o Instagram com erro de digitação (intagram.com/souguilhermeamaral): olhar no lote 2"
    if ref:
        obs = f"ficha {ref} ({sit})"
    deputado = "sim" if chave(c["nome"], c["uf"]) in nomes_dep else ""
    if deputado and not obs:
        obs = "eleito deputado estadual em 2026: sai da Câmara em 01/02/2027"
    ok = i if i and "erro" not in i else {}
    linhas.append({"sq": sq, "uf": c["uf"], "municipio": c["municipio"], "urna": c["urna"].strip(),
                   "partido": c["partido"], "idade": c["idade"], "pos": c["pos"], "cadeiras": c["cadeiras"],
                   "votos": c["votos"], "votos_cidade": c["votos_cidade"],
                   "instagram": ("@" + c["instagram"]) if c["instagram"] else "",
                   "seguidores": ok.get("seguidores", ""), "posts": ok.get("posts", ""),
                   "ultimo_post": ok.get("ultimo", ""), "legendas_rua": ok.get("rua", ""),
                   "site_declarado": sites(c.get("redes")), "eleito_deputado_2026": deputado, "etapa": etapa,
                   "ref": ref, "observacao": obs})
with open(OUT / f"{a.data}-tse-vereadores-jovens.csv", "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols)
    w.writeheader()
    w.writerows(linhas)
print("vereadores:", len(linhas), funil)

# ---------- deputados ----------
cols_d = ["sq", "uf", "urna", "partido", "idade", "ocupacao", "instagram", "seguidores", "posts", "site_declarado",
          "etapa", "ref", "observacao"]
LIDOS = {"eduarda_campopiano", "joycetrindade_", "leonardo_grandini", "samuelcairesmg", "ver.joaocoelho",
         "joaosantosdosocial", "osmarteixeiraitajai"}
OLHADOS = {  # urna → observação
    "JOÃO COELHO": "fora: reportagem de O Liberal sobre a prisão de duas pessoas ligadas a ele e ao irmão",
    "EDUARDA CAMPOPIANO": "influenciadora de opinião nacional (3,66 milhões de seguidores)",
    "LEONARDO GRANDINI": "influenciador de opinião (530 mil seguidores)",
    "SAMUEL CAIRES": "influenciador de opinião (113 mil seguidores)",
    "JOYCE TRINDADE": "perfil grande (120 mil seguidores); pensada como reserva no rascunho do lote, não entrou (motivo não anotado)",
}
linhas_d, funil_d = [], {}
for d in dep:
    sq = d["sq"]
    u = d["instagram"]
    i = ig_info(u) if u in LIDOS else None
    ref, sit = REFS.get(sq, ("", ""))
    if ref:
        etapa, obs = "ficha", OBS_DEP[sq]
    elif d["urna"] in OLHADOS:
        etapa, obs = "olhado, fora", OLHADOS[d["urna"]]
    else:
        etapa, obs = "visto só na lista", ""
    funil_d[etapa] = funil_d.get(etapa, 0) + 1
    ok = i if i and "erro" not in i else {}
    linhas_d.append({"sq": sq, "uf": d["uf"], "urna": d["urna"].strip(), "partido": d["partido"], "idade": d["idade"],
                     "ocupacao": d.get("ocupacao", ""), "instagram": ("@" + u) if u else "",
                     "seguidores": ok.get("seguidores", ""), "posts": ok.get("posts", ""),
                     "site_declarado": sites(d.get("redes")), "etapa": etapa, "ref": ref, "observacao": obs})
with open(OUT / f"{a.data}-tse-deputados-jovens.csv", "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols_d)
    w.writeheader()
    w.writerows(linhas_d)
print("deputados:", len(linhas_d), funil_d)
