#!/usr/bin/env python3
"""Políticos jovens a partir dos dados abertos do TSE (usado no lote 1 de políticos, 08/12/2026).

Baixe e descompacte numa pasta de trabalho, fora do git (https://cdn.tse.jus.br/estatistica/sead/odsele/):
  <pasta>/csv24/  consulta_cand/consulta_cand_2024.zip
  <pasta>/vot24/  votacao_candidato_munzona/votacao_candidato_munzona_2024.zip
  <pasta>/rs24/   consulta_cand/rede_social_candidato_2024.zip
  e, para os deputados de 2026:
  <pasta>/csv26/  consulta_cand/consulta_cand_2026.zip
  <pasta>/rs26/   consulta_cand/rede_social_candidato_2026.zip

Uso:
  python3 -I ferramentas/prospeccao/politicos/tse-jovens.py <pasta> [--idade 30] [--top 3] [--votos 40000]
      vereadores eleitos em 2024 com até 30 anos, entre os 3 mais votados da cidade, em cidade com 40 mil ou mais votos
      nominais para vereador → <pasta>/curtos.json
  python3 -I ferramentas/prospeccao/politicos/tse-jovens.py <pasta> --deputados [--idade 30]
      deputados estaduais (e distritais, no DF) eleitos em 2026 com até 30 anos → <pasta>/deputados26.json

A idade é a do dia da eleição (DT_ELEICAO de cada linha). O arquivo de saída NÃO tem e-mail nem data de nascimento:
o que pode ir para o repositório é só o que a ficha usa (regra 5 do prospeccao/README.md). O Instagram é o que o
candidato declarou ao TSE (rede_social_candidato).
"""
from __future__ import annotations

import argparse
import collections
import csv
import datetime as dt
import glob
import json
import re
import sys
from pathlib import Path

csv.field_size_limit(10**8)
CARGO_VEREADOR = "13"
CARGOS_DEPUTADO = ("7", "8")  # deputado estadual e deputado distrital (DF)


def linhas(pasta: Path, sub: str):
    arqs = sorted(glob.glob(str(pasta / sub / "*.csv")))
    if not arqs:
        sys.exit(f"não achei CSV em {pasta / sub}: baixe e descompacte o arquivo do TSE (veja o topo do script)")
    for f in arqs:
        with open(f, encoding="latin1", newline="") as fh:
            yield from csv.DictReader(fh, delimiter=";")


def data(texto: str) -> dt.date | None:
    try:
        return dt.datetime.strptime(texto, "%d/%m/%Y").date()
    except (TypeError, ValueError):
        return None


def idade_em(nasc: dt.date, dia: dt.date) -> int:
    return dia.year - nasc.year - ((dia.month, dia.day) < (nasc.month, nasc.day))


def redes(pasta: Path, sub: str) -> dict[str, list[str]]:
    por = collections.defaultdict(list)
    if not glob.glob(str(pasta / sub / "*.csv")):
        print(f"aviso: sem {sub}/ (redes sociais); o Instagram fica vazio", file=sys.stderr)
        return por
    for r in linhas(pasta, sub):
        if r.get("DS_URL"):
            por[r["SQ_CANDIDATO"]].append(r["DS_URL"].strip())
    return por


def instagram(urls: list[str]) -> str:
    for u in urls:
        # O TSE guarda o que o candidato digitou: há @ em maiúsculas, sem https e até com acento (inválido; fica como veio).
        m = re.search(r"instagram\.com/([^/?#&\s]+)", u or "", re.I)
        if m and m.group(1).lower() not in ("p", "reel", "stories", "accounts"):
            return m.group(1).lower().lstrip("@").rstrip(".")
    for u in urls:
        # Sem o endereço: "INSTAGRAM: @usuario", às vezes com erro de digitação ("ISTAGRAM: @usuario").
        m = re.match(r"\s*i?n?s?tagram\s*:\s*@([a-z0-9._]+)\s*$", u or "", re.I)
        if m:
            return m.group(1).lower().rstrip(".")
    return ""


def candidatos(pasta: Path, sub: str, cargos: tuple[str, ...]) -> dict[str, dict]:
    """Uma linha por candidato (SQ_CANDIDATO); a última vence, como no arquivo do TSE."""
    por = {}
    for r in linhas(pasta, sub):
        if r["CD_CARGO"] in cargos:
            por[r["SQ_CANDIDATO"]] = r
    return por


def registro(r: dict, idade: int, rs: dict[str, list[str]]) -> dict:
    urls = rs.get(r["SQ_CANDIDATO"], [])
    return {"uf": r["SG_UF"], "municipio": r["NM_UE"], "urna": r["NM_URNA_CANDIDATO"], "nome": r["NM_CANDIDATO"],
            "partido": r["SG_PARTIDO"], "idade": idade, "sq": r["SQ_CANDIDATO"], "instagram": instagram(urls),
            "ocupacao": r.get("DS_OCUPACAO", ""), "redes": urls}


def vereadores(pasta: Path, a) -> list[dict]:
    votos, tot = collections.Counter(), collections.Counter()
    for r in linhas(pasta, "vot24"):
        if r["CD_CARGO"] != CARGO_VEREADOR or r["NR_TURNO"] != "1":
            continue
        v = int(r["QT_VOTOS_NOMINAIS"] or 0)
        votos[r["SQ_CANDIDATO"]] += v
        tot[(r["SG_UF"], r["SG_UE"])] += v
    cands = candidatos(pasta, "csv24", (CARGO_VEREADOR,))
    rs = redes(pasta, "rs24")
    por_mun = collections.defaultdict(list)
    for sq, r in cands.items():
        por_mun[(r["SG_UF"], r["SG_UE"])].append((votos[sq], r))
    eleitos = jovens = top = 0
    out = []
    for k, lista in por_mun.items():
        lista.sort(key=lambda x: -x[0])
        cadeiras = sum(1 for _, r in lista if r["DS_SIT_TOT_TURNO"].startswith("ELEITO"))
        for pos, (v, r) in enumerate(lista, 1):
            if not r["DS_SIT_TOT_TURNO"].startswith("ELEITO"):
                continue
            eleitos += 1
            nasc, dia = data(r["DT_NASCIMENTO"]), data(r["DT_ELEICAO"])
            if not nasc or not dia or idade_em(nasc, dia) > a.idade:
                continue
            jovens += 1
            if pos > a.top:
                continue
            top += 1
            if tot[k] < a.votos:
                continue
            e = registro(r, idade_em(nasc, dia), rs)
            e.update(pos=pos, cadeiras=cadeiras, votos=v, votos_cidade=tot[k])
            out.append(e)
    out.sort(key=lambda e: (-e["votos_cidade"], e["pos"]))
    com_ig = sum(1 for e in out if e["instagram"])
    print(f"vereadores eleitos: {eleitos} → até {a.idade} anos: {jovens} → entre os {a.top} mais votados: {top} → "
          f"em cidade com {a.votos}+ votos nominais: {len(out)} → com Instagram declarado: {com_ig}")
    return out


def deputados(pasta: Path, a) -> list[dict]:
    cands = candidatos(pasta, "csv26", CARGOS_DEPUTADO)
    rs = redes(pasta, "rs26")
    out = []
    eleitos = 0
    for r in cands.values():
        if not r["DS_SIT_TOT_TURNO"].startswith("ELEITO"):
            continue
        eleitos += 1
        nasc, dia = data(r["DT_NASCIMENTO"]), data(r["DT_ELEICAO"])
        if nasc and dia and idade_em(nasc, dia) <= a.idade:
            out.append(registro(r, idade_em(nasc, dia), rs))
    out.sort(key=lambda e: (e["uf"], e["urna"]))
    print(f"deputados estaduais e distritais eleitos em 2026: {eleitos} → até {a.idade} anos: {len(out)}")
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("pasta", type=Path)
    ap.add_argument("--deputados", action="store_true", help="deputados estaduais e distritais eleitos em 2026")
    ap.add_argument("--idade", type=int, default=30)
    ap.add_argument("--top", type=int, default=3, help="posição máxima na cidade (vereadores)")
    ap.add_argument("--votos", type=int, default=40000, help="mínimo de votos nominais para vereador na cidade")
    a = ap.parse_args()
    out = deputados(a.pasta, a) if a.deputados else vereadores(a.pasta, a)
    saida = a.pasta / ("deputados26.json" if a.deputados else "curtos.json")
    saida.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("gravado:", saida)


if __name__ == "__main__":
    main()
