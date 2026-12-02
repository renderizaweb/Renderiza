"""Monta o roteiro de tempo da animação a partir da música gerada pelo ACE-Step.

Entra: o .wav da música e o .tempos.json (tempo de cada frase e de cada pedaço de palavra, do próprio modelo).
Sai: abertura-tempos.json, com as frases da letra, o tempo de cada palavra e as batidas (para os bichos pularem).
Uso: python montar_tempos.py <musica.wav> <musica.tempos.json> <saida.json>
"""
import difflib
import json
import re
import sys
import unicodedata

import librosa

LETRA = [
    "Lá no pasto o sol nasceu",
    "Toda a turma já acordou",
    "Vem dançar, vem pular",
    "Vem com a gente cantar!",
    "A vaquinha faz muuu!",
    "O porquinho faz óinc!",
    "A patinha faz quá quá!",
    "A ovelhinha faz béé!",
    "É a Turma do Pasto!",
]


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    return re.sub(r"[^a-z ]", "", "".join(c for c in s if not unicodedata.combining(c))).strip()


def palavras_do_modelo(frase):
    """Junta os pedaços (tokens) em palavras: começa palavra nova quando o pedaço começa com espaço."""
    out = []
    for tk in frase.get("tokens", []):
        txt = tk["text"]
        if not txt.strip():
            continue
        if not out or txt.startswith(" ") or not re.search(r"\w", out[-1]["p"]):
            out.append({"p": txt.strip(), "ini": tk["start"], "fim": tk["end"]})
        else:
            out[-1]["p"] += txt
            out[-1]["fim"] = tk["end"]
    return [w for w in out if re.search(r"\w", w["p"])]


def main(wav, tempos, saida):
    d = json.load(open(tempos))
    frases = [f for f in d.get("sentence_timestamps", []) if f["text"].strip() and not f["text"].strip().startswith("[")]
    usadas, linhas = set(), []
    for k, verso in enumerate(LETRA):
        melhor, nota = None, 0.0
        for i, f in enumerate(frases):
            if i in usadas:
                continue
            r = difflib.SequenceMatcher(None, norm(verso), norm(f["text"])).ratio() - 0.02 * abs(i - k)
            if r > nota:
                melhor, nota = i, r
        if melhor is None or nota < 0.45:
            print("sem tempo para:", verso, round(nota, 2))
            continue
        usadas.add(melhor)
        f = frases[melhor]
        nossas = verso.split()
        modelo = palavras_do_modelo(f)
        if len(modelo) == len(nossas):
            pal = [{"p": p, "ini": round(m["ini"], 3), "fim": round(m["fim"], 3)} for p, m in zip(nossas, modelo)]
        else:  # reparte o tempo da frase pelo tamanho das palavras
            ini, fim = f["start"], f["end"]
            pesos = [len(norm(p)) + 1 for p in nossas]
            tot, acc, pal = sum(pesos), 0, []
            for p, w in zip(nossas, pesos):
                a = ini + (fim - ini) * acc / tot
                acc += w
                pal.append({"p": p, "ini": round(a, 3), "fim": round(ini + (fim - ini) * acc / tot, 3)})
        linhas.append({"texto": verso, "ini": round(f["start"], 3), "fim": round(f["end"], 3), "palavras": pal})
        print(f"{f['start']:6.2f}-{f['end']:6.2f}  {verso}  <- {f['text'].strip()!r} ({len(modelo)} palavras)")
    linhas.sort(key=lambda x: x["ini"])
    y, sr = librosa.load(wav, sr=22050, mono=True)
    bpm, batidas = librosa.beat.beat_track(y=y, sr=sr, units="time", start_bpm=110)
    bpm = float(bpm[0] if hasattr(bpm, "__len__") else bpm)
    json.dump({"duracao": round(len(y) / sr, 3), "bpm": round(bpm, 1), "batidas": [round(float(b), 3) for b in batidas],
               "linhas": linhas}, open(saida, "w"), ensure_ascii=False, indent=1)
    print(f"ok: {saida} ({len(linhas)} frases, {len(batidas)} batidas, {bpm:.0f} bpm)")


if __name__ == "__main__":
    main(*sys.argv[1:4])
