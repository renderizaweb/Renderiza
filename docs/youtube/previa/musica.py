"""Gera o áudio da abertura (voz cantada + base) a partir de musica.json.

Voz: MBROLA br4 (voz brasileira) com a melodia nota a nota (apt: espeak-ng mbrola mbrola-br4).
Base: ukulele (Karplus-Strong), baixo, glockenspiel e percussão, tudo sintetizado aqui.
Uso: python3 musica.py <musica.json> <saida.wav> [voz.wav]  (voz.wav pronta, da voz_neural.py, no lugar da MBROLA)
"""
import json
import subprocess
import sys
import tempfile

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, fftconvolve, lfilter, resample_poly

SR = 44100
VOGAIS = {'a', 'e', 'ee', 'i', 'o', 'oo', 'u', 'an', 'en', 'in', 'on', 'un'}
SONORAS = {'v', 'z', 'm', 'n', 'nh', 'lh', 'l', 'r', 'b', 'd', 'g', 'j', 'w'}
CONS_MS = {'v': 55, 'p': 55, 'r': 35, 's2': 70, 't': 50, 'k': 60, 'f': 65, 'nh': 55, 'm': 60,
           'lh': 55, 'b': 50, 'd': 45, 'w': 45, 's': 65, 'z': 55}
TRANSPOR = 0  # semitons para a voz


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def voz(d):
    spb = 60 / d['bpm']
    notas = d['notas']
    segs = []  # (fonema, ini_ms, fim_ms, pontos [(pct, hz)])
    partes = []
    for n in notas:
        fon = n[4].split()
        iv = [i for i, f in enumerate(fon) if f in VOGAIS]
        partes.append((fon[:iv[0]], fon[iv[0]:iv[-1] + 1], fon[iv[-1] + 1:]))
    ataques = []
    for i, n in enumerate(notas):
        ini = n[0] * spb * 1000
        on = partes[i][0]
        dur_on = sum(CONS_MS.get(c, 55) for c in on)
        ataques.append(ini - dur_on)
    for i, n in enumerate(notas):
        ini = n[0] * spb * 1000
        fim = (n[0] + n[1]) * spb * 1000
        if i + 1 < len(notas) and abs(notas[i + 1][0] - (n[0] + n[1])) < 1e-6:
            fim = ataques[i + 1]
        else:
            fim -= 40  # respiro no fim da frase
        f0 = hz(n[2] + TRANSPOR)
        efeito = n[5] if len(n) > 5 else ''
        on, vog, coda = partes[i]
        t = ataques[i]
        for c in on:
            dc = CONS_MS.get(c, 55)
            segs.append((c, t, t + dc, [(0, f0), (100, f0)] if c in SONORAS else []))
            t += dc
        dur_coda = sum(CONS_MS.get(c, 55) for c in coda)
        fim_vog = max(t + 60, fim - dur_coda)
        total_v = fim_vog - t
        fatias = [0.65, 0.35] if len(vog) == 2 else [1.0 / len(vog)] * len(vog)
        for v, fr in zip(vog, fatias):
            dv = total_v * fr
            pts = []
            for k in range(11):
                p = k * 10
                tt = (dv * p / 100) / 1000
                f = f0
                if p == 0:
                    f = f0 * 0.97  # pequeno "scoop" de entrada
                if efeito == 'mugido' and p >= 45:
                    f = hz(n[2] + TRANSPOR - 5 * (p - 45) / 55)
                elif efeito == 'balido':
                    f = f0 * (1 + 0.045 * np.sin(2 * np.pi * 7 * tt))
                elif dv > 380 and p >= 35:
                    f = f0 * (1 + 0.012 * np.sin(2 * np.pi * 5.5 * tt))
                pts.append((p, f))
            segs.append((v, t, t + dv, pts))
            t += dv
        for c in coda:
            dc = CONS_MS.get(c, 55)
            segs.append((c, t, t + dc, [(0, f0), (100, f0)] if c in SONORAS else []))
            t += dc
    linhas = []
    cursor = 0.0
    for f, a, b, pts in segs:
        if a > cursor + 1:
            linhas.append(f"_ {int(round(a - cursor))}")
        dur = int(round(b - max(a, cursor)))
        if dur <= 0:
            continue
        linhas.append(f + f" {dur} " + " ".join(f"{p} {int(round(v))}" for p, v in pts))
        cursor = b
    linhas.append("_ 300")
    with tempfile.TemporaryDirectory() as tmp:
        pho, wav = f"{tmp}/v.pho", f"{tmp}/v.wav"
        open(pho, 'w').write("\n".join(linhas) + "\n")
        subprocess.run(["mbrola", "-e", "/usr/share/mbrola/br4/br4", pho, wav], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        sr, x = wavfile.read(wav)
    x = x.astype(np.float64) / 32768
    x = resample_poly(x, SR, sr)
    b, a = butter(2, 120 / (SR / 2), 'high')
    x = lfilter(b, a, x)
    return x


def pluck(f, dur, brilho=0.6):
    n = int(SR / f)
    ruido = np.random.uniform(-1, 1, n)
    b, a = butter(1, min(0.99, brilho * 6000 / (SR / 2)))
    ruido = lfilter(b, a, ruido)
    x = np.zeros(int(dur * SR))
    x[:n] = ruido
    den = np.zeros(n + 2)
    den[0], den[n], den[n + 1] = 1, -0.4975, -0.4975
    y = lfilter([1], den, x)
    env = np.exp(-np.arange(len(y)) / SR * 2.2)
    return y * env


def tom(f, dur, decai, parciais=((1, 1.0),)):
    t = np.arange(int(dur * SR)) / SR
    s = sum(g * np.sin(2 * np.pi * f * r * t) * np.exp(-t * decai * (1 + (r - 1) * 1.5)) for r, g in parciais)
    ataque = np.minimum(1, t / 0.004)
    return s * ataque


def ruido(dur, decai, lo, hi):
    n = int(dur * SR)
    t = np.arange(n) / SR
    b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band')
    return lfilter(b, a, np.random.uniform(-1, 1, n)) * np.exp(-t * decai)


def reverb(x, tempo=0.9, wet=0.2):
    t = np.arange(int(tempo * SR)) / SR
    ir = np.random.uniform(-1, 1, len(t)) * np.exp(-t / (tempo / 5))
    b, a = butter(1, 5000 / (SR / 2))
    ir = lfilter(b, a, ir)
    ir /= np.sqrt(np.sum(ir ** 2))
    w = fftconvolve(x, ir)[:len(x)]
    return x + wet * w


ACORDES = {'C': ([67, 60, 64, 72], 48, 55), 'G7': ([67, 62, 65, 71], 43, 50),
           'F': ([69, 60, 65, 69], 41, 48), 'G': ([67, 62, 67, 71], 43, 50)}


def main(entrada, saida, voz_wav=None):
    np.random.seed(7)
    d = json.load(open(entrada))
    spb = 60 / d['bpm']
    total = d['batidas'] * spb + 1.2
    n = int(total * SR)
    L, R = np.zeros(n), np.zeros(n)

    def put(sig, seg, ganho, pan=0.0):
        i = int(seg * SR)
        j = min(n, i + len(sig))
        if i >= n:
            return
        L[i:j] += sig[:j - i] * ganho * (1 - pan) ** 0.5
        R[i:j] += sig[:j - i] * ganho * (1 + pan) ** 0.5

    def acorde_em(b):
        atual = 'C'
        for ini, nome in d['acordes']:
            if b >= ini:
                atual = nome
        return atual

    # ukulele: batida "D _ D U _ U D U" por compasso, até a batida 30, e um acorde final
    uke = np.zeros(n)
    for comp in range(0, 30, 4):
        for oit, (dirc, g) in {0: ('D', 1), 2: ('D', .85), 3: ('U', .55), 5: ('U', .55), 6: ('D', .85), 7: ('U', .55)}.items():
            b = comp + oit * 0.5
            notas = ACORDES[acorde_em(b)][0]
            ordem = notas if dirc == 'D' else notas[::-1]
            for k, m in enumerate(ordem):
                s = pluck(hz(m), 1.0) * g
                i = int((b * spb + k * 0.011) * SR)
                uke[i:i + len(s)] += s[:max(0, min(len(s), n - i))]
    for k, m in enumerate(ACORDES['C'][0]):
        s = pluck(hz(m), 2.0)
        i = int((31 * spb + k * 0.02) * SR)
        uke[i:i + len(s)] += s[:max(0, min(len(s), n - i))]
    uke = reverb(uke, 0.8, 0.15)
    put(uke, 0, 0.32, -0.25)

    # baixo: tônica no 1, quinta no 3
    for b in range(4, 30, 2):
        _, raiz, quinta = ACORDES[acorde_em(b)]
        m = raiz if b % 4 == 0 else quinta
        put(tom(hz(m), 0.5, 5, ((1, 1), (2, .35), (3, .1))), b * spb, 0.42)
    put(tom(hz(48), 1.2, 3, ((1, 1), (2, .35))), 31 * spb, 0.42)

    # glockenspiel: o tema na introdução e o brilho final
    glock = ((1, 1), (2.76, .25), (5.4, .08))
    for b, m in [(0, 76), (0.5, 76), (1, 79), (1.5, 76), (2, 81), (3, 79),
                 (30, 72), (30.5, 76), (31, 79), (31.5, 84)]:
        put(tom(hz(m), 1.2, 4.5, glock), b * spb, 0.22, 0.35)

    # percussão a partir do 2º compasso
    for b in np.arange(4, 30, 0.5):
        put(ruido(0.05, 60, 5000, 12000), b * spb, 0.045, 0.2)
        if b % 2 == 0:
            t = np.arange(int(0.18 * SR)) / SR
            put(np.sin(2 * np.pi * (50 + 80 * np.exp(-t * 30)) * t) * np.exp(-t * 18), b * spb, 0.5)
        if b % 2 == 1:
            for k in range(3):
                put(ruido(0.07, 45, 900, 2500), b * spb + k * 0.009, 0.18)
    put(ruido(1.2, 3, 4000, 15000), 30 * spb, 0.05)

    # voz, com uma dobra leve para encorpar
    if voz_wav:
        sr_v, v = wavfile.read(voz_wav)
        v = v.astype(np.float64) / (32768 if v.dtype == np.int16 else 1)
        if sr_v != SR:
            v = resample_poly(v, SR, sr_v)
    else:
        v = voz(d)
    v = v / (np.max(np.abs(v)) + 1e-9)
    dobra = np.concatenate([np.zeros(int(0.016 * SR)), v])[:len(v)]
    v = reverb(v + 0.3 * dobra, 1.0, 0.22)
    put(v, 0, 0.62, 0.0)

    mix = np.stack([L, R], axis=1)
    mix = np.tanh(mix * 1.1)
    mix *= 0.9 / np.max(np.abs(mix))
    fade = int(0.6 * SR)
    mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
    wavfile.write(saida, SR, (mix * 32767).astype(np.int16))
    print(f"ok: {saida} ({total:.2f} s)")


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
