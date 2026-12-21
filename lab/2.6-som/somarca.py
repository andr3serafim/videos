"""Som-marca "Como assim?!" (D51): 4 notas no ritmo de "co-mo as-sim?!", a última longa e subindo.

Só biblioteca padrão.
Uso: python somarca.py [1|2]   ->  saida/somarca-*.wav (48 kHz, estéreo, 24 bits)
Rodada 1: marimba, piano com celesta, sintetizador. Rodada 2: vibrafone, pizzicato de cordas, kalimba.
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


# --- Rodada 2 (pedido do usuário): 3 timbres novos, com a marimba como referência ---

def vibrafone(t, f, vel, dur, ultima):
    # Barra de alumínio (parciais 1 : 4 : 9,9) com o tremolo do motor (~5,5 Hz) e sustentação longa.
    trem = 1 - 0.32 * (0.5 - 0.5 * math.cos(2 * math.pi * 5.5 * t))
    s = (math.sin(2 * math.pi * f * t) * env(t, 0.003, 1.9 if ultima else 0.6) * trem
         + 0.22 * math.sin(2 * math.pi * f * 4.0 * t) * env(t, 0.002, 0.35)
         + 0.06 * math.sin(2 * math.pi * f * 9.9 * t) * env(t, 0.001, 0.05))
    return vel * s


def kalimba(t, f, vel, dur, ultima):
    # Lâmina de metal dedilhada: a nota começa um pouco aguda e assenta; parcial inarmônico (~5,9x) curto.
    fi = f * (1 + 0.006 * math.exp(-t / 0.02))
    s = (math.sin(2 * math.pi * fi * t) * env(t, 0.002, 1.1 if ultima else 0.4)
         + 0.30 * math.sin(2 * math.pi * f * 5.9 * t) * env(t, 0.001, 0.03)
         + 0.10 * math.sin(2 * math.pi * f * 2.0 * t) * env(t, 0.002, 0.25))
    return vel * s


def pizzicato(f, vel, dur, ultima, n):
    # Naipe de cordas em pizzicato: Karplus-Strong (corda dedilhada por modelo físico), 3 vozes levemente
    # desafinadas e, na última nota, os graves uma oitava abaixo.
    rnd = random.Random(int(f))
    out = [0.0] * n
    vozes = [(f, 1.0), (f * 1.001, 0.7), (f * 0.999, 0.7)] + ([(f / 2, 0.6)] if ultima else [])
    rho = 0.9985 if ultima else 0.996
    for fv, amp in vozes:
        P = SR / fv
        N = int(P - 0.5)
        d = P - N - 0.5
        C = (1 - d) / (1 + d)
        buf = [0.0] * (N + 2)
        exc = int(P)
        ruido = [rnd.uniform(-1, 1) for _ in range(exc)]
        for _ in range(4):  # excitação bem suavizada: polpa do dedo, não palheta
            for i in range(1, exc):
                ruido[i] = 0.5 * ruido[i] + 0.5 * ruido[i - 1]
        m = sum(ruido) / exc
        rms = (sum((x - m) ** 2 for x in ruido) / exc) ** 0.5 or 1.0
        ruido = [(x - m) * 0.5 / rms for x in ruido]  # mesma força em toda nota (o acaso não decide o volume)
        y = [0.0] * n
        ap_x = ap_y = 0.0
        for k in range(n):
            u = 0.5 * ((y[k - N] if k >= N else 0.0) + (y[k - N - 1] if k >= N + 1 else 0.0))
            v = C * u + ap_x - C * ap_y
            ap_x, ap_y = u, v
            y[k] = (ruido[k] if k < exc else 0.0) + rho * v
            out[k] += amp * v * (0.8 if ultima else 0.5)  # acento na última; sai o sinal que já passou pela corda (sem o estalo cru do ruído)
    return out


pizzicato.bloco = True


def render(timbre):
    n = int(SR * DUR)
    mono = [0.0] * n
    for i, (ini, nota, vel, dur) in enumerate(MOTIVO):
        f = hz(nota)
        ultima = i == len(MOTIVO) - 1
        a = int(ini * SR)
        b = min(n, a + int((dur + 0.6) * SR))
        corte = dur + 0.05
        bloco = timbre(f, vel, dur, ultima, b - a) if getattr(timbre, "bloco", False) else None
        for k in range(a, b):
            t = (k - a) / SR
            v = bloco[k - a] * vel if bloco else timbre(t, f, vel, dur, ultima)
            if t > corte and not ultima:  # notas curtas: abafa depois da duração
                v *= math.exp(-(t - corte) / 0.04)
            mono[k] += v
    ataque = {marimba: 0.08, piano_celesta: 0.08, vibrafone: 0.04, kalimba: 0.05}.get(timbre, 0.0)
    if ataque:
        rnd = random.Random(7)
        for ini, _, vel, _ in MOTIVO:  # ataque percussivo curto (baqueta, martelo, unha)
            a = int(ini * SR)
            for k in range(a, min(n, a + int(0.006 * SR))):
                mono[k] += vel * ataque * rnd.uniform(-1, 1) * (1 - (k - a) / (0.006 * SR))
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


RODADAS = {
    "1": (("somarca-1-marimba.wav", marimba),
          ("somarca-2-piano-celesta.wav", piano_celesta),
          ("somarca-3-sintetizador.wav", sintetizador)),
    "2": (("somarca-r2-1-vibrafone.wav", vibrafone),
          ("somarca-r2-2-pizzicato.wav", pizzicato),
          ("somarca-r2-3-kalimba.wav", kalimba)),
}

if __name__ == "__main__":
    import sys
    SAIDA.mkdir(exist_ok=True)
    for nome, timbre in RODADAS[sys.argv[1] if len(sys.argv) > 1 else "2"]:
        salvar(nome, render(timbre))
        print(nome)
