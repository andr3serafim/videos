"""Som-marca "Como assim?!" (D51): 4 notas no ritmo de "co-mo as-sim?!", a última longa e subindo.

Só biblioteca padrão. Três timbres: marimba, piano com celesta e sintetizador.
Uso: python somarca.py   ->  saida/somarca-*.wav (48 kHz, estéreo, 24 bits)
"""
import math
import random
import struct
import wave
from pathlib import Path

SR = 48000
DUR = 1.7
SAIDA = Path(__file__).resolve().parent / "saida"


def hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


# Ritmo da fala: "co" "mo" "as" curtos, "SIM" acentuado e longo.
# Notas em Ré maior: Ré5, Ré5, Fá#5 e Si5 (1-1-3-6): o salto final para a sexta fica aberto, como pergunta.
MOTIVO = [  # (início em s, nota MIDI, intensidade, duração em s)
    (0.00, 74, 0.82, 0.16),
    (0.13, 74, 0.76, 0.16),
    (0.26, 78, 0.88, 0.20),
    (0.42, 83, 1.00, 1.20),
]


def env(t, ataque, queda):
    if t < 0:
        return 0.0
    a = min(1.0, t / ataque) if ataque > 0 else 1.0
    return a * math.exp(-t / queda)


def marimba(t, f, vel, dur, ultima):
    # Parciais da barra de marimba (1 : 3,9 : 9,2), as altas morrem rápido; batida de baqueta.
    s = (math.sin(2 * math.pi * f * t) * env(t, 0.002, 0.55 if ultima else 0.30)
         + 0.35 * math.sin(2 * math.pi * f * 3.9 * t) * env(t, 0.001, 0.06)
         + 0.12 * math.sin(2 * math.pi * f * 9.2 * t) * env(t, 0.001, 0.02))
    return vel * s


def piano_celesta(t, f, vel, dur, ultima):
    s = 0.0
    for n in range(1, 8):  # piano: harmônicos levemente desafinados (inarmonicidade)
        fn = f * n * math.sqrt(1 + 0.0004 * n * n)
        s += (0.6 / n) * math.sin(2 * math.pi * fn * t) * env(t, 0.003, (1.6 if ultima else 0.7) / n)
    c = 2 * f  # celesta uma oitava acima: senoide + parcial de sino
    s += 0.45 * (math.sin(2 * math.pi * c * t) + 0.25 * math.sin(2 * math.pi * c * 4.0 * t)
                 * env(t, 0.0, 0.08)) * env(t, 0.002, 0.9 if ultima else 0.35)
    return vel * s * 0.7


def sintetizador(t, f, vel, dur, ultima):
    if ultima:  # a última nota sobe um tom no fim, reforçando a pergunta
        sub = 2 * math.pi * f * (t + (0.0 if t < 0.2 else (t - 0.2) ** 2 / 0.9 * 0.07))
    else:
        sub = 2 * math.pi * f * t
    brilho = math.exp(-t / (0.25 if ultima else 0.08))  # filtro que fecha: harmônicos altos somem
    s = 0.0
    for n in range(1, 10):
        a = (1.0 / n) * (brilho ** (n - 1) if n > 1 else 1.0)
        s += a * (math.sin(n * sub) + 0.5 * math.sin(n * sub * 1.0015)) * 0.67  # segunda voz levemente desafinada (coro sem tremido)
    return vel * s * env(t, 0.004, 0.9 if ultima else 0.22) * 0.55


def render(timbre):
    n = int(SR * DUR)
    mono = [0.0] * n
    for i, (ini, nota, vel, dur) in enumerate(MOTIVO):
        f = hz(nota)
        ultima = i == len(MOTIVO) - 1
        a = int(ini * SR)
        b = min(n, a + int((dur + 0.6) * SR))
        corte = dur + 0.05
        for k in range(a, b):
            t = (k - a) / SR
            v = timbre(t, f, vel, dur, ultima)
            if t > corte and not ultima:  # notas curtas: abafa depois da duração
                v *= math.exp(-(t - corte) / 0.04)
            mono[k] += v
    if timbre is marimba or timbre is piano_celesta:
        rnd = random.Random(7)
        for ini, _, vel, _ in MOTIVO:  # ataque percussivo curto (baqueta / martelo)
            a = int(ini * SR)
            for k in range(a, min(n, a + int(0.006 * SR))):
                mono[k] += vel * 0.08 * rnd.uniform(-1, 1) * (1 - (k - a) / (0.006 * SR))
    # Ambiência estéreo simples: ecos curtos diferentes em cada lado.
    esq, dir_ = mono[:], mono[:]
    for atraso, ganho, lado in ((0.023, 0.22, esq), (0.031, 0.22, dir_), (0.071, 0.12, esq), (0.089, 0.12, dir_)):
        d = int(atraso * SR)
        for k in range(n - 1, d - 1, -1):
            lado[k] += ganho * mono[k - d]
    fim = int(0.15 * SR)  # cauda sem clique
    for k in range(n - fim, n):
        g = (n - k) / fim
        esq[k] *= g
        dir_[k] *= g
    pico = max(max(abs(x) for x in esq), max(abs(x) for x in dir_))
    g = 0.89 / pico  # pico em -1 dBFS
    return [(x * g, y * g) for x, y in zip(esq, dir_)]


def salvar(nome, quadros):
    with wave.open(str(SAIDA / nome), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(3)
        w.setframerate(SR)
        buf = bytearray()
        for x, y in quadros:
            for v in (x, y):
                buf += struct.pack("<i", int(max(-1.0, min(1.0, v)) * 8388607))[:3]
        w.writeframes(bytes(buf))


if __name__ == "__main__":
    SAIDA.mkdir(exist_ok=True)
    for nome, timbre in (("somarca-1-marimba.wav", marimba),
                         ("somarca-2-piano-celesta.wav", piano_celesta),
                         ("somarca-3-sintetizador.wav", sintetizador)):
        salvar(nome, render(timbre))
        print(nome)
