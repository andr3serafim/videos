"""Teste 2.5: lista de cenas do vídeo longo a partir dos tempos por palavra (alinhar.py).

Corta em fim de frase, mirando 5 a 7 s por cena (cerca de 80 cenas em 7,9 min).
Uso: python cortes.py <longo.json> <duracao_s> <saida.json>
"""
import json
import sys

ALVO_MIN, ALVO_MAX = 5000, 7500


def cortes(palavras, dur_ms):
    cenas, ini = [], 0
    for i, w in enumerate(palavras):
        fim_frase = w["text"].rstrip()[-1:] in ".?!"
        dentro = w["endMs"] - ini
        prox = palavras[i + 1]["startMs"] if i + 1 < len(palavras) else dur_ms
        # corta no meio da pausa depois da palavra
        if (fim_frase and dentro >= ALVO_MIN) or dentro >= ALVO_MAX + 3000:
            corte = (w["endMs"] + prox) // 2
            cenas.append([ini, corte])
            ini = corte
    if dur_ms - ini < 2500 and cenas:
        cenas[-1][1] = dur_ms
    else:
        cenas.append([ini, dur_ms])
    return cenas


if __name__ == "__main__":
    palavras = json.load(open(sys.argv[1], encoding="utf-8"))
    dur = int(float(sys.argv[2]) * 1000)
    c = cortes(palavras, dur)
    json.dump([{"startMs": a, "endMs": b} for a, b in c], open(sys.argv[3], "w", encoding="utf-8"), indent=1)
    d = [b - a for a, b in c]
    print(f"{len(c)} cenas; duração média {sum(d)/len(d)/1000:.1f} s; mín {min(d)/1000:.1f} s; máx {max(d)/1000:.1f} s")
