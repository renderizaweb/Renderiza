"""Monta o roteiro de tempo da animação a partir da música gerada pelo ACE-Step.

Entra: o .wav da música e o .tempos.json (tempo de cada frase, do alinhamento do próprio ACE-Step).
O tempo de cada palavra vem do Whisper (faster-whisper, modelo small), que é mais preciso no começo das frases;
a frase que o Whisper não reconhecer fica com o tempo do ACE-Step. Corta a música 4 s depois da última frase.
Sai: abertura-tempos.json, com as frases da letra, o tempo de cada palavra e as batidas (para os bichos pularem).
Uso: python montar_tempos.py <musica.wav> <musica.tempos.json> <saida.json>
"""
import difflib
import json
import re
import sys
import unicodedata

import librosa
import numpy as np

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


def palavras_whisper(wav):
    from faster_whisper import WhisperModel
    a, _ = librosa.load(wav, sr=16000, mono=True)
    segs, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(
        a.astype(np.float32), language="pt", word_timestamps=True, beam_size=5)
    return [{"n": norm(w.word), "ini": w.start, "fim": w.end} for s in segs for w in s.words if norm(w.word)]


def casar(nossas, ws, desde):
    """Acha as palavras da frase na lista do Whisper (a partir de 'desde'); devolve tempos e o novo ponteiro."""
    janela = ws[desde:desde + len(nossas) + 6]
    sm = difflib.SequenceMatcher(None, [norm(p) for p in nossas], [w["n"] for w in janela], autojunk=False)
    tempos = [None] * len(nossas)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            tempos[a + k] = (janela[b + k]["ini"], janela[b + k]["fim"])
    reais = sum(1 for t in tempos if t)
    if reais < max(2, (len(nossas) + 1) // 2):  # menos da metade das palavras de verdade: não é esta frase
        return None, desde
    for k, p in enumerate(nossas):  # palavra mal reconhecida ("óinc" virou "sol"): pega a da mesma posição
        if tempos[k] is None and k < len(janela):
            vizinhos = [i for i in range(len(nossas)) if tempos[i]]
            if vizinhos:
                tempos[k] = (janela[k]["ini"], janela[k]["fim"]) if abs(k - min(vizinhos, key=lambda i: abs(i - k))) <= 2 else None
    ultimo = max(b + n for a, b, n in sm.get_matching_blocks() if n) if any(n for _, _, n in sm.get_matching_blocks()) else 0
    return tempos, desde + ultimo


def main(wav, tempos, saida):
    d = json.load(open(tempos))
    frases = [f for f in d.get("sentence_timestamps", []) if f["text"].strip() and not f["text"].strip().startswith("[")]
    ws = palavras_whisper(wav)
    usadas, linhas, ponteiro = set(), [], 0
    for k, verso in enumerate(LETRA):
        nossas = verso.split()
        tw, novo = casar(nossas, ws, ponteiro)
        if tw:
            ponteiro = novo
            conhecidos = [i for i, t in enumerate(tw) if t]
            for i in range(len(tw)):  # completa as que faltaram, entre as vizinhas
                if tw[i] is None:
                    a = max([j for j in conhecidos if j < i], default=None)
                    b = min([j for j in conhecidos if j > i], default=None)
                    ini = tw[a][1] if a is not None else tw[b][0] - 0.3
                    fim = tw[b][0] if b is not None else ini + 0.4
                    tw[i] = (ini, max(fim, ini + 0.15))
            pal = [{"p": p, "ini": round(a, 3), "fim": round(b, 3)} for p, (a, b) in zip(nossas, tw)]
            linhas.append({"texto": verso, "ini": pal[0]["ini"], "fim": pal[-1]["fim"], "palavras": pal})
            print(f"{pal[0]['ini']:6.2f}-{pal[-1]['fim']:6.2f}  {verso}  (Whisper)")
            continue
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
    for a, b in zip(linhas, linhas[1:]):  # a frase do ACE-Step não pode invadir a do Whisper
        if a["fim"] > b["ini"]:
            a["fim"] = b["ini"] - 0.05
    y, sr = librosa.load(wav, sr=22050, mono=True)
    bpm, batidas = librosa.beat.beat_track(y=y, sr=sr, units="time", start_bpm=110)
    bpm = float(bpm[0] if hasattr(bpm, "__len__") else bpm)
    corte = min(len(y) / sr, linhas[-1]["fim"] + 4.0) if linhas else len(y) / sr
    json.dump({"duracao": round(corte, 3), "bpm": round(bpm, 1), "batidas": [round(float(b), 3) for b in batidas],
               "linhas": linhas}, open(saida, "w"), ensure_ascii=False, indent=1)
    print(f"ok: {saida} ({len(linhas)} frases, {len(batidas)} batidas, {bpm:.0f} bpm)")


if __name__ == "__main__":
    main(*sys.argv[1:4])
