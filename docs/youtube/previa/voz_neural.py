"""Voz neural para a abertura: a Kokoro (pf_dora, pt-BR, licença Apache 2.0) fala e canta.

Como canta: a Kokoro fala cada frase; o tempo de cada sílaba é alinhado (DTW) à guia da MBROLA,
que já está na melodia, e o vocoder WORLD troca a entonação pelas notas de musica.json.
Precisa de Python 3.12 com: torch (CPU), kokoro, soundfile, scipy, pyworld, librosa.
Uso: python voz_neural.py <saida voz.wav>
"""
import json
import os
import sys

import librosa
import numpy as np
import pyworld as pw
import soundfile as sf
from kokoro import KPipeline
from scipy.signal import butter, lfilter, resample_poly

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import musica as M  # noqa: E402

SR, FP = 24000, 5.0
VOZ = 'pf_dora'
TEXTOS = ["Vem pro pasto cantar!", "A vaquinha faz muuu!", "O porquinho faz óinc!",
          "A patinha faz quá, quá!", "A ovelha faz bééé!", "É a Turma do Pasto!"]

pipe = KPipeline(lang_code='p', repo_id='hexgrad/Kokoro-82M')


def fala(texto, speed=0.9):
    a = np.concatenate([r.audio.numpy() for r in pipe(texto, voice=VOZ, speed=speed)]).astype(np.float64)
    a, _ = librosa.effects.trim(a, top_db=35)
    return a


def mfcc(y):
    m = librosa.feature.mfcc(y=y, sr=SR, n_mfcc=20, hop_length=int(SR * FP / 1000), n_fft=1024)[1:]
    return (m - m.mean(1, keepdims=True)) / (m.std(1, keepdims=True) + 1e-6)


def main(saida):
    d = json.load(open(os.path.join(AQUI, 'musica.json')))
    spb = 60 / d['bpm']
    guia = resample_poly(M.voz(d), SR, M.SR)
    out = np.zeros(len(guia) + SR)

    for ln, txt in zip(d['linhas'], TEXTOS):
        notas = [n for n in d['notas'] if ln['inicio'] <= n[0] < ln['fim']]
        t0 = notas[0][0] * spb - 0.18
        t1 = (notas[-1][0] + notas[-1][1]) * spb
        seg = guia[int(t0 * SR):int(t1 * SR)]
        src = fala(txt)
        f0s, tp = pw.harvest(src, SR, frame_period=FP, f0_floor=90, f0_ceil=650)
        sp = pw.cheaptrick(src, f0s, tp, SR)
        ap = pw.d4c(src, f0s, tp, SR)
        _, wp = librosa.sequence.dtw(X=mfcc(seg), Y=mfcc(src), metric='euclidean')
        n_alvo = mfcc(seg).shape[1]
        idx = np.zeros(n_alvo, int)
        for a, b in wp[::-1]:
            idx[a] = b
        idx = np.clip(idx, 0, len(f0s) - 1)
        tf = t0 + np.arange(n_alvo) * FP / 1000
        alvo = np.zeros(n_alvo)
        for n in notas:
            a, b = n[0] * spb, (n[0] + n[1]) * spb
            m = (tf >= a - 0.07) & (tf < b)
            tt, dur, f = tf[m] - a, b - a, M.hz(n[2])
            efeito = n[5] if len(n) > 5 else ''
            if efeito == 'mugido':
                v = M.hz(n[2] - 5 * np.clip((tt / dur - 0.45) / 0.55, 0, 1))
            elif efeito == 'balido':
                v = f * (1 + 0.045 * np.sin(2 * np.pi * 7 * tt))
            elif dur > 0.38:
                v = f * (1 + 0.013 * np.sin(2 * np.pi * 5.5 * tt) * (tt > dur * 0.35))
            else:
                v = f * np.ones(m.sum())
            alvo[m] = v
        ult = 0.0
        for i in range(n_alvo):  # sem buraco entre notas
            if alvo[i] > 0:
                ult = alvo[i]
            elif ult:
                alvo[i] = ult
        f0n = np.where(f0s[idx] > 0, alvo, 0.0)
        y = pw.synthesize(np.ascontiguousarray(f0n), np.ascontiguousarray(sp[idx]),
                          np.ascontiguousarray(ap[idx]), SR, FP)
        i0 = int(t0 * SR)
        out[i0:i0 + len(y)] += y[:len(out) - i0]

    oi = fala("Oi, crianças!", speed=1.0)  # a chamada falada, na introdução
    oi *= np.max(np.abs(out)) / (np.max(np.abs(oi)) + 1e-9) * 1.05
    i0 = int(0.12 * SR)
    out[i0:i0 + len(oi)] += oi

    b, a = butter(2, 2500 / (SR / 2), 'high')  # presença: voz mais firme e na frente
    out = out + 0.35 * lfilter(b, a, out)
    out = resample_poly(out, M.SR, SR)
    out /= np.max(np.abs(out)) + 1e-9
    sf.write(saida, out * 0.95, M.SR)
    print('ok:', saida)


if __name__ == '__main__':
    main(sys.argv[1])
