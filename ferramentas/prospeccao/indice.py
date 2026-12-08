#!/usr/bin/env python3
"""Índice da prospecção por ramo (pasta prospeccao/ na raiz do repositório).

Lê o topo (o bloco entre as linhas '---') de cada ficha em prospeccao/<ramo>/leads/*.md, confere os campos e refaz:
  - a tabela dos leads no README de cada ramo, entre <!-- indice-leads:inicio --> e <!-- indice-leads:fim -->
    (colunas a mais por ramo: <!-- indice-leads:inicio colunas=cargo,partido -->);
  - a tabela dos ramos no prospeccao/README.md, entre <!-- indice-ramos:inicio --> e <!-- indice-ramos:fim -->.

Uso (de qualquer pasta):
  python3 -I ferramentas/prospeccao/indice.py              refaz as tabelas (com erro, não grava nada)
  python3 -I ferramentas/prospeccao/indice.py --conferir   só confere: sai com 1 se há erro ou tabela desatualizada
  python3 -I ferramentas/prospeccao/indice.py --listar [--ramo automotivo] [--status potencial,reserva]

Só a biblioteca padrão. As regras das fichas estão no prospeccao/README.md e o modelo em prospeccao/_modelos/lead.md.
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
PASTA = RAIZ / "prospeccao"

CAMPOS = ["ref", "id", "nome", "ramo", "status", "prioridade", "cidade", "uf", "instagram", "telefone",
          "site_atual", "lote", "criado", "atualizado", "painel", "proximo_passo"]
STATUS = ["potencial", "reserva", "no_painel", "descartado"]
ROTULO = {"potencial": "potencial", "reserva": "reserva", "no_painel": "no painel", "descartado": "descartado"}
DOCS_DO_RAMO = ["metodo.md", "demo.md", "investigados.md"]

RE_REF = re.compile(r"^([A-Z]{3})-(\d{3})$")
RE_ID = re.compile(r"^[a-z0-9][a-z0-9-]{0,79}$")
RE_RAMO = re.compile(r"^[a-z0-9][a-z0-9-]*$")
RE_CHAVE = re.compile(r"^([a-z_][a-z0-9_]*):(?: (.*))?$")
RE_HIST = re.compile(r"^- (\d{4}-\d{2}-\d{2})\b")
RE_PREFIXO = re.compile(r"Prefixo do ref: `([A-Z]{3})`")
INI_LEADS = re.compile(r"<!-- indice-leads:inicio(?: colunas=([a-z_,]+))? -->")
FIM_LEADS = "<!-- indice-leads:fim -->"
INI_RAMOS = re.compile(r"<!-- indice-ramos:inicio -->")
FIM_RAMOS = "<!-- indice-ramos:fim -->"
# Um valor YAML sem aspas não pode começar com estes caracteres (o GitHub mostra o topo da ficha como tabela e
# troca a tabela por uma caixa de erro quando o YAML não fecha).
INICIO_PROIBIDO = tuple("@`!&*|>%{}[],?#")


def data_iso(texto: str) -> dt.date | None:
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", texto):
        return None
    try:
        return dt.date.fromisoformat(texto)
    except ValueError:
        return None


def yaml_inseguro(bruto: str) -> str | None:
    if len(bruto) >= 2 and bruto[0] == bruto[-1] and bruto[0] in "\"'":
        miolo = bruto[1:-1]
        if bruto[0] in miolo or "\\" in miolo:
            return "aspas ou barra invertida dentro de um valor entre aspas"
        return None
    if bruto[:1] in ("'", '"'):
        return "aspas sem fechar"
    if bruto.startswith(INICIO_PROIBIDO) or bruto.startswith("- ") or bruto == "-":
        return f"o valor começa com '{bruto[:1]}': ponha o valor entre aspas"
    if ": " in bruto or bruto.endswith(":"):
        return "tem ': ' no meio do valor: troque por ' - ' ou ponha o valor entre aspas"
    if " #" in bruto:
        return "tem ' #' no meio do valor (o YAML lê como comentário): ponha o valor entre aspas"
    return None


def tirar_aspas(bruto: str) -> str:
    if len(bruto) >= 2 and bruto[0] == bruto[-1] and bruto[0] in "\"'":
        return bruto[1:-1]
    return bruto


def ler_topo(texto: str) -> tuple[dict, list[str], str]:
    """Devolve (campos, erros, corpo) de uma ficha."""
    linhas = texto.split("\n")
    if not linhas or linhas[0].strip() != "---":
        return {}, ["não começa com o bloco '---' dos campos"], texto
    fim = next((i for i in range(1, len(linhas)) if linhas[i].strip() == "---"), None)
    if fim is None:
        return {}, ["o bloco dos campos não fecha com '---'"], texto
    campos: dict = {}
    erros: list[str] = []
    for n, linha in enumerate(linhas[1:fim], start=2):
        if not linha.strip():
            continue
        m = RE_CHAVE.match(linha)
        if not m:
            erros.append(f"linha {n}: esperava 'campo: valor', com o campo em minúsculas e sem espaço antes: {linha!r}")
            continue
        chave, bruto = m.group(1), (m.group(2) or "").strip()
        if chave in campos:
            erros.append(f"linha {n}: o campo '{chave}' aparece duas vezes")
        problema = yaml_inseguro(bruto)
        if problema:
            erros.append(f"linha {n} ({chave}): {problema}")
        campos[chave] = tirar_aspas(bruto)
    return campos, erros, "\n".join(linhas[fim + 1:])


def secao(corpo: str, titulo: str) -> list[str] | None:
    linhas = corpo.split("\n")
    try:
        ini = next(i for i, l in enumerate(linhas) if l.strip() == f"## {titulo}")
    except StopIteration:
        return None
    saida = []
    for l in linhas[ini + 1:]:
        if l.startswith("## ") or l.startswith("# "):
            break
        saida.append(l)
    return saida


def conferir_ficha(arq: Path, ramo: str, hoje: dt.date) -> tuple[dict | None, list[str], list[str]]:
    campos, erros, corpo = ler_topo(arq.read_text(encoding="utf-8"))
    avisos: list[str] = []
    if not campos:
        return None, erros, avisos
    falta = [c for c in CAMPOS if not campos.get(c)]
    if falta:
        erros.append("falta campo (ou está vazio): " + ", ".join(falta))
    ref, id_, st = campos.get("ref", ""), campos.get("id", ""), campos.get("status", "")
    if ref and not RE_REF.match(ref):
        erros.append(f"ref '{ref}' fora do formato AAA-000")
    if id_ and not RE_ID.match(id_):
        erros.append(f"id '{id_}' fora da regra do painel (minúsculas, números e hífen; até 80)")
    if ref and id_ and arq.name != f"{ref.lower()}-{id_}.md":
        erros.append(f"o arquivo devia se chamar {ref.lower()}-{id_}.md")
    if campos.get("ramo") and campos["ramo"] != ramo:
        erros.append(f"ramo '{campos['ramo']}', mas a ficha está na pasta {ramo}")
    if st and st not in STATUS:
        erros.append(f"status '{st}' (vale: {', '.join(STATUS)})")
    pr = campos.get("prioridade", "")
    if pr and not pr.isdigit():
        erros.append(f"prioridade '{pr}' não é um número")
    datas = {}
    for c in ("criado", "atualizado"):
        v = campos.get(c, "")
        if not v:
            continue
        d = data_iso(v)
        if d is None:
            erros.append(f"{c} '{v}' não é uma data aaaa-mm-dd")
        elif d > hoje:
            erros.append(f"{c} {v} está no futuro")
        else:
            datas[c] = d
    if len(datas) == 2 and datas["atualizado"] < datas["criado"]:
        erros.append("atualizado é anterior a criado")
    lote = campos.get("lote", "")
    if lote and not (PASTA / ramo / "lotes" / f"{lote}.md").is_file():
        erros.append(f"lote '{lote}': não existe {ramo}/lotes/{lote}.md")
    painel = campos.get("painel", "")
    if painel and painel != "não" and data_iso(painel[:10]) is None:
        erros.append("painel: 'não' ou a data do cadastro primeiro (aaaa-mm-dd, código ...)")
    if st == "no_painel" and painel in ("", "não"):
        erros.append("status no_painel, mas o campo painel diz 'não' (ponha a data do cadastro e o código)")
    if st in ("potencial", "reserva") and painel and painel != "não":
        erros.append(f"o campo painel diz '{painel}', mas o status é {st} (mude para no_painel)")
    titulo = next((l for l in corpo.split("\n") if l.startswith("# ")), "")
    if ref and not titulo.startswith(f"# {ref} · "):
        erros.append(f"o título da ficha (a linha '# ...') devia começar com '# {ref} · '")
    hist = secao(corpo, "Histórico")
    if hist is None:
        erros.append("falta a seção '## Histórico'")
    else:
        dias = [d for d in (data_iso(m.group(1)) for m in map(RE_HIST.match, hist) if m) if d]
        if not dias:
            erros.append("o histórico não tem nenhuma linha '- aaaa-mm-dd · ...'")
        elif "atualizado" in datas and max(dias) != datas["atualizado"]:
            erros.append(f"atualizado é {datas['atualizado']}, mas a linha mais nova do histórico é de {max(dias)}: "
                         "escreva no histórico o que mudou (ou acerte a data)")
    if "Como preencher (apague este comentário" in corpo:
        avisos.append("o comentário 'Como preencher' do modelo ficou na ficha")
    campos["_arquivo"] = arq
    return campos, erros, avisos


def celula(v: str) -> str:
    return v.replace("|", "\\|").replace("\n", " ").strip() or "—"


def ordem(f: dict):
    st = STATUS.index(f["status"]) if f.get("status") in STATUS else len(STATUS)
    pr = int(f["prioridade"]) if str(f.get("prioridade", "")).isdigit() else 999
    return (st, pr, f.get("ref", ""))


def tabela_leads(fichas: list[dict], extras: list[str]) -> str:
    cab = ["Ref", "Lead"] + [c.replace("_", " ").capitalize() for c in extras] + \
          ["Onde", "Status", "Próximo passo", "Atualizado"]
    linhas = ["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)]
    for f in sorted(fichas, key=ordem):
        nome = f.get("nome", "").replace("[", "\\[").replace("]", "\\]")
        cel = [f.get("ref", ""), f"[{nome}](leads/{f['_arquivo'].name})"]
        cel += [f.get(c, "") for c in extras]
        cel += [f"{f.get('cidade', '')} ({f.get('uf', '')})", ROTULO.get(f.get("status", ""), f.get("status", "")),
                f.get("proximo_passo", ""), f.get("atualizado", "")]
        linhas.append("| " + " | ".join(celula(c) for c in cel) + " |")
    if not fichas:
        linhas.append("| — | (nenhuma ficha ainda) |" + " — |" * (len(cab) - 2))
    return "\n".join(linhas)


def tabela_ramos(dados: list[tuple[str, str, list[dict]]]) -> str:
    cab = ["Ramo", "Ref", "Potenciais", "Reserva", "No painel", "Descartados", "Próximo ref livre", "Atualizado"]
    linhas = ["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)]
    for ramo, prefixo, fichas in dados:
        cont = Counter(f.get("status") for f in fichas)
        nums = [int(m.group(2)) for m in (RE_REF.match(f.get("ref", "")) for f in fichas) if m]
        prox = f"{prefixo}-{(max(nums) + 1 if nums else 1):03d}"
        atual = max((f.get("atualizado", "") for f in fichas), default="") or "—"
        cel = [f"[{ramo}]({ramo}/README.md)", prefixo, str(cont["potencial"]), str(cont["reserva"]),
               str(cont["no_painel"]), str(cont["descartado"]), prox, atual]
        linhas.append("| " + " | ".join(cel) + " |")
    return "\n".join(linhas)


def trocar(texto: str, ini: re.Pattern, fim: str, miolo: str) -> str | None:
    m = ini.search(texto)
    if not m:
        return None
    j = texto.find(fim, m.end())
    if j < 0:
        return None
    return texto[:m.end()] + "\n" + miolo + "\n" + texto[j:]


def main() -> int:
    ap = argparse.ArgumentParser(description="Índice e conferência das fichas de prospecção (prospeccao/).")
    ap.add_argument("--conferir", action="store_true", help="só confere; sai com 1 se há erro ou tabela desatualizada")
    ap.add_argument("--listar", action="store_true", help="lista os leads no terminal")
    ap.add_argument("--ramo", help="com --listar: só este ramo")
    ap.add_argument("--status", help="com --listar: só estes status, separados por vírgula")
    a = ap.parse_args()

    if not PASTA.is_dir():
        print(f"não achei {PASTA}", file=sys.stderr)
        return 1
    hoje = dt.datetime.now(dt.timezone.utc).date()  # a data UTC nunca fica atrás da de Brasília
    erros: list[str] = []
    avisos: list[str] = []
    dados: list[tuple[str, str, list[dict]]] = []
    novos: dict[Path, str] = {}
    refs: dict[str, Path] = {}
    ids: dict[str, Path] = {}
    prefixos: dict[str, str] = {}

    for pasta in sorted(p for p in PASTA.iterdir() if p.is_dir() and not p.name.startswith(("_", "."))):
        ramo = pasta.name
        rel = lambda p: p.relative_to(PASTA).as_posix()  # noqa: E731
        if not RE_RAMO.match(ramo):
            erros.append(f"{ramo}/: o nome da pasta do ramo vai em minúsculas e hífen")
        readme = pasta / "README.md"
        if not readme.is_file():
            erros.append(f"{ramo}/: falta o README.md (copie de _modelos/ramo.md)")
            continue
        texto = readme.read_text(encoding="utf-8")
        mp = RE_PREFIXO.search(texto)
        prefixo = mp.group(1) if mp else ""
        if not prefixo:
            erros.append(f"{ramo}/README.md: falta a linha 'Prefixo do ref: `XXX`'")
        elif prefixo in prefixos:
            erros.append(f"{ramo}/README.md: o prefixo {prefixo} já é do ramo {prefixos[prefixo]}")
        else:
            prefixos[prefixo] = ramo
        for doc in DOCS_DO_RAMO:
            if not (pasta / doc).is_file():
                avisos.append(f"{ramo}/: ainda não tem {doc}")
        fichas = []
        for arq in sorted((pasta / "leads").glob("*.md")):
            f, e, w = conferir_ficha(arq, ramo, hoje)
            erros += [f"{rel(arq)}: {x}" for x in e]
            avisos += [f"{rel(arq)}: {x}" for x in w]
            if f is None:
                continue
            ref, id_ = f.get("ref", ""), f.get("id", "")
            if prefixo and ref and not ref.startswith(prefixo + "-"):
                erros.append(f"{rel(arq)}: o ref {ref} não usa o prefixo do ramo ({prefixo})")
            if ref in refs:
                erros.append(f"{rel(arq)}: o ref {ref} já é de {rel(refs[ref])}")
            elif ref:
                refs[ref] = arq
            if id_ in ids:
                erros.append(f"{rel(arq)}: o id {id_} já é de {rel(ids[id_])} (o id é o do painel: tem de ser único)")
            elif id_:
                ids[id_] = arq
            fichas.append(f)
        dados.append((ramo, prefixo or "???", fichas))
        mi = INI_LEADS.search(texto)
        if not mi or FIM_LEADS not in texto[mi.end():]:
            erros.append(f"{ramo}/README.md: faltam as marcas <!-- indice-leads:inicio --> e <!-- indice-leads:fim -->")
            continue
        extras = [c for c in (mi.group(1) or "").split(",") if c]
        for f in fichas:
            falta = [c for c in extras if not f.get(c)]
            if falta:
                avisos.append(f"{rel(f['_arquivo'])}: sem {', '.join(falta)} (coluna do índice deste ramo)")
        novo = trocar(texto, INI_LEADS, FIM_LEADS, tabela_leads(fichas, extras))
        if novo != texto:
            novos[readme] = novo

    geral = PASTA / "README.md"
    texto = geral.read_text(encoding="utf-8") if geral.is_file() else ""
    novo = trocar(texto, INI_RAMOS, FIM_RAMOS, tabela_ramos(dados))
    if novo is None:
        erros.append("README.md: faltam as marcas <!-- indice-ramos:inicio --> e <!-- indice-ramos:fim -->")
    elif novo != texto:
        novos[geral] = novo

    for x in avisos:
        print("aviso:", x, file=sys.stderr)
    for x in erros:
        print("ERRO:", x, file=sys.stderr)

    if a.listar:
        quero = set(a.status.split(",")) if a.status else None
        for ramo, prefixo, fichas in dados:
            if a.ramo and a.ramo != ramo:
                continue
            for f in sorted(fichas, key=ordem):
                if quero and f.get("status") not in quero:
                    continue
                print(f"{f.get('ref', '?'):8} {ROTULO.get(f.get('status', ''), '?'):10} {f.get('nome', '')} "
                      f"({f.get('cidade', '')}, {f.get('uf', '')})")
                print(f"{'':8} próximo passo: {f.get('proximo_passo', '')} · atualizado {f.get('atualizado', '')}")
                print(f"{'':8} ficha: {f['_arquivo'].relative_to(RAIZ).as_posix()}")
        return 1 if erros else 0

    if a.conferir:
        for p in novos:
            print("ERRO:", p.relative_to(RAIZ).as_posix(), "está com a tabela desatualizada: rode o indice.py",
                  file=sys.stderr)
        ok = not erros and not novos
        resumo = ", ".join(f"{r}: {len(fs)} fichas" for r, _, fs in dados)
        print(("Tudo certo. " if ok else "Há o que corrigir. ") + resumo)
        return 0 if ok else 1

    if erros:
        print("Nada foi gravado: corrija os erros acima e rode de novo.", file=sys.stderr)
        return 1
    for p, t in novos.items():
        p.write_text(t, encoding="utf-8")
        print("atualizado:", p.relative_to(RAIZ).as_posix())
    for ramo, prefixo, fichas in dados:
        c = Counter(f.get("status") for f in fichas)
        print(f"{ramo}: {c['potencial']} potenciais, {c['reserva']} de reserva, {c['no_painel']} no painel, "
              f"{c['descartado']} descartados")
    if not novos:
        print("As tabelas já estavam em dia.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
