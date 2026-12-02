"""Voz cantada dos bichinhos: fofinha, limpa e arrastada.

1. A Kokoro (pf_dora, pt-BR, licença Apache 2.0) fala cada frase, devagar.
2. O tempo de cada sílaba é alinhado (DTW) à guia da MBROLA, que já está no ritmo da música.
3. O Praat (PSOLA, que mexe pouco no timbre) põe a fala nas notas, com deslize entre as notas
   e vibrato nas longas, e encurta o trato vocal (formantes x1,22): vira voz de personagem.
Precisa de Python 3.12 com: torch (CPU), kokoro, soundfile, scipy, librosa, praat-parselmouth.
Uso: python voz_neural.py <saida voz.wav>
"""
import json
import os
import sys

import librosa
import numpy as np
import parselmouth
import soundfile as sf
from kokoro import KPipeline
from parselmouth.praat import call
from scipy.ndimage import uniform_filter1d
from scipy.signal import resample_poly

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import musica as M  # noqa: E402

SR, FP = 24000, 5.0
VOZ = 'pf_dora'
FORMANTES = 1.22  # >1 = trato vocal menor (personagem, criança)
TEXTOS = ["Vem pro pasto cantar!", "A vaquinha faz muuu!", "O porquinho faz óinc!",
          "A patinha faz quá, quá!", "A ovelha faz bééé!", "É a Turma do Pasto!"]

pipe = KPipeline(lang_code='p', repo_id='hexgrad/Kokoro-82M')


def fala(texto, speed=0.82):
    a = np.concatenate([r.audio.numpy() for r in pipe(texto, voice=VOZ, speed=speed)]).astype(np.float64)
    a, _ = librosa.effects.trim(a, top_db=35)
    return a


def mfcc(y):
    m = librosa.feature.mfcc(y=y, sr=SR, n_mfcc=20, hop_length=int(SR * FP / 1000), n_fft=1024)[1:]
    return (m - m.mean(1, keepdims=True)) / (m.std(1, keepdims=True) + 1e-6)


def melodia(notas, spb, tempos):
    """Altura (em semitons MIDI) ao longo do tempo da música, com deslize e vibrato."""
    st = np.full(len(tempos), np.nan)
    for n in notas:
        a, b = n[0] * spb, (n[0] + n[1]) * spb
        st[(tempos >= a - 0.05) & (tempos < b)] = n[2]
    st = np.where(np.isnan(st), np.nan, st)
    idx = np.where(~np.isnan(st))[0]
    st = np.interp(np.arange(len(st)), idx, st[idx])  # segura a nota nos buracos
    st = uniform_filter1d(st, size=14)  # ~70 ms de deslize entre as notas (grade de 5 ms)
    for n in notas:
        a, b = n[0] * spb, (n[0] + n[1]) * spb
        m = (tempos >= a) & (tempos < b)
        tt, dur = tempos[m] - a, b - a
        efeito = n[5] if len(n) > 5 else ''
        if efeito == 'mugido':
            st[m] -= 5 * np.clip((tt / dur - 0.45) / 0.55, 0, 1)
        elif efeito == 'balido':
            st[m] += 0.7 * np.sin(2 * np.pi * 6.5 * tt)
        elif dur > 0.4:
            st[m] += 0.28 * np.sin(2 * np.pi * 5.2 * tt) * np.clip((tt / dur - 0.3) / 0.2, 0, 1)
    return st


def main(saida):
    d = json.load(open(os.path.join(AQUI, 'musica.json')))
    spb = 60 / d['bpm']
    guia = resample_poly(M.voz(d), SR, M.SR)
    out = np.zeros(len(guia) + 2 * SR)

    for ln, txt in zip(d['linhas'], TEXTOS):
        notas = [n for n in d['notas'] if ln['inicio'] <= n[0] < ln['fim']]
        t0 = notas[0][0] * spb - 0.18
        t1 = (notas[-1][0] + notas[-1][1]) * spb
        seg = guia[int(t0 * SR):int(t1 * SR)]
        src = fala(txt)
        dur_src = len(src) / SR
        # mapa de tempo fonte -> música, pelo DTW, suavizado e sempre crescente
        _, wp = librosa.sequence.dtw(X=mfcc(seg), Y=mfcc(src), metric='euclidean')
        n_src = mfcc(src).shape[1]
        soma, cont = np.zeros(n_src), np.zeros(n_src)
        for a, b in wp:
            soma[b] += a
            cont[b] += 1
        mapa = soma / np.maximum(cont, 1) * FP / 1000
        mapa = np.maximum.accumulate(uniform_filter1d(mapa, size=9))
        s_k = np.arange(0, n_src, 8) * FP / 1000
        t_k = np.interp(s_k, np.arange(n_src) * FP / 1000, mapa)
        s_k, t_k = np.append(s_k, dur_src), np.append(t_k, mapa[-1] + 0.03)

        snd = parselmouth.Sound(src, sampling_frequency=SR)
        manip = call(snd, "To Manipulation", 0.01, 90, 600)
        dt = call("Create DurationTier", "d", 0, dur_src)
        for i in range(len(s_k) - 1):
            f = float(np.clip((t_k[i + 1] - t_k[i]) / max(s_k[i + 1] - s_k[i], 1e-3), 0.3, 9.0))
            call(dt, "Add point", s_k[i] + 1e-4, f)
            call(dt, "Add point", s_k[i + 1] - 1e-4, f)
        call([manip, dt], "Replace duration tier")
        pt = call("Create PitchTier", "p", 0, dur_src)
        s_grade = np.arange(0, dur_src, 0.01)
        t_grade = t0 + np.interp(s_grade, s_k, t_k)
        grade = np.arange(t0, t1 + 0.4, 0.005)
        alturas = np.interp(t_grade, grade, melodia(notas, spb, grade))
        for s, m in zip(s_grade, alturas):
            call(pt, "Add point", float(s), float(M.hz(m)))
        call([manip, pt], "Replace pitch tier")
        y = call(manip, "Get resynthesis (overlap-add)")
        y = call(y, "Change gender", 90, 900, FORMANTES, 0, 1, 1)
        y = y.values[0]
        i0 = int((t0 + t_k[0]) * SR)
        out[i0:i0 + len(y)] += y[:len(out) - i0]

    out = resample_poly(out, M.SR, SR)
    out /= np.max(np.abs(out)) + 1e-9
    sf.write(saida, out * 0.95, M.SR)
    print('ok:', saida)


if __name__ == '__main__':
    main(sys.argv[1])
