"""2.4 — encaixa o roteiro exato nos tempos de palavra de uma transcrição (opção "a").

O texto sai sempre do roteiro (D40); da transcrição (JSON do `npx remotion whisper transcribe`) só se aproveitam os tempos.
Gera:
  - <saida>.json: palavras no formato de legenda do Remotion (text, startMs, endMs, timestampMs, confidence);
  - <saida>.srt: legenda para as plataformas (até 2 linhas de 42 caracteres, até 6 s por bloco).

Uso: python alinhar.py <roteiro.md ou .txt> <transcricao.json> <saida sem extensão>
Se o roteiro tiver as linhas <!-- texto --> e <!-- fim -->, lê só o que está entre elas.
Só biblioteca padrão.
"""
import difflib
import json
import re
import sys

LINHA = 42  # caracteres por linha no SRT
LINHAS = 2
BLOCO_MAX_MS = 6000
FIM_FRASE = ".?!…"


def ler_roteiro(caminho: str) -> list[str]:
    linhas = open(caminho, encoding="utf-8").read().splitlines()
    if "<!-- texto -->" in linhas and "<!-- fim -->" in linhas:
        linhas = linhas[linhas.index("<!-- texto -->") + 1 : linhas.index("<!-- fim -->")]
    else:  # roteiro de Short: as linhas em citação (>) da seção "## Roteiro"
        ini = next((i for i, l in enumerate(linhas) if l.startswith("## Roteiro")), None)
        if ini is not None:
            fim = next((i for i in range(ini + 1, len(linhas)) if linhas[i].startswith("## ")), len(linhas))
            linhas = [l[1:].strip() for l in linhas[ini + 1 : fim] if l.startswith(">")]
    return " ".join(linhas).split()


def norm(p: str) -> str:
    return re.sub(r"[^\wà-ü]", "", p.lower())


PALAVRA_MIN_MS = 100  # abaixo disso a palavra pisca ou nem aparece na legenda palavra por palavra
PALAVRA_MAX_MS = 1500  # o Whisper às vezes estica o fim da palavra pela pausa seguinte


def limpar(ws: list[dict]) -> tuple[list[dict], int]:
    """Tira tokens sem letra e o trecho que o Whisper repete (mesma palavra, mesmo tempo).

    Se uma palavra começa antes do fim da anterior sem ser repetição, o fim da anterior foi esticado: corta-se esse fim.
    """
    out, repetidas = [], 0
    for w in ws:
        if not norm(w["text"]):
            continue
        a, b = w["startMs"], min(w["endMs"], w["startMs"] + PALAVRA_MAX_MS)
        if out and a < out[-1]["endMs"] - 100:
            if any(abs(k["startMs"] - a) < 200 and norm(k["text"]) == norm(w["text"]) for k in out[-40:]):
                repetidas += 1
                continue
            out[-1]["endMs"] = max(out[-1]["startMs"] + 60, a)
        out.append({"text": w["text"].strip(), "startMs": a, "endMs": b})
    return out, repetidas


def repartir(palavras: list[str], ini: int, fim: int) -> list[tuple[int, int]]:
    """Divide a janela [ini, fim] entre as palavras, proporcional ao tamanho de cada uma."""
    pesos = [max(1, len(norm(p))) for p in palavras]
    total, t, out = sum(pesos), ini, []
    for i, p in enumerate(pesos):
        f = fim if i == len(pesos) - 1 else ini + round((fim - ini) * sum(pesos[: i + 1]) / total)
        out.append((t, f))
        t = f
    return out


def alinhar(roteiro: list[str], ws: list[dict]) -> tuple[list[dict], dict]:
    sm = difflib.SequenceMatcher(a=[norm(p) for p in roteiro], b=[norm(w["text"]) for w in ws], autojunk=False)
    tempos: list[tuple[int, int] | None] = [None] * len(roteiro)
    cont = {"iguais": 0, "trocadas": 0, "sem_tempo": 0, "extras_do_whisper": 0}
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for k in range(i2 - i1):
                tempos[i1 + k] = (ws[j1 + k]["startMs"], ws[j1 + k]["endMs"])
            cont["iguais"] += i2 - i1
        elif op == "replace":
            for k, t in enumerate(repartir(roteiro[i1:i2], ws[j1]["startMs"], ws[j2 - 1]["endMs"])):
                tempos[i1 + k] = t
            cont["trocadas"] += i2 - i1
        elif op == "insert":
            cont["extras_do_whisper"] += j2 - j1
        else:  # delete: palavra do roteiro sem par na transcrição
            cont["sem_tempo"] += i2 - i1
    # palavras sem tempo: repartir o vão entre as vizinhas
    i = 0
    while i < len(roteiro):
        if tempos[i] is not None:
            i += 1
            continue
        j = i
        while j < len(roteiro) and tempos[j] is None:
            j += 1
        ini = tempos[i - 1][1] if i > 0 else 0
        fim = tempos[j][0] if j < len(roteiro) else ini + 300 * (j - i)
        if fim - ini < 80 * (j - i):  # vão curto demais: divide com a palavra anterior
            ini = tempos[i - 1][0] if i > 0 else ini
            if i > 0:
                tempos[i - 1] = None
                i -= 1
        for k, t in enumerate(repartir(roteiro[i:j], ini, fim)):
            tempos[i + k] = t
        i = j
    for k in range(1, len(tempos)):  # sem sobreposição entre vizinhas
        if tempos[k][0] < tempos[k - 1][1]:
            tempos[k - 1] = (tempos[k - 1][0], max(tempos[k - 1][0], tempos[k][0]))
    # palavra com menos de PALAVRA_MIN_MS some da legenda palavra por palavra:
    # primeiro ocupa a pausa ao lado; se não houver, pega tempo da vizinha mais longa
    for k in range(len(tempos)):
        a, b = tempos[k]
        falta = PALAVRA_MIN_MS - (b - a)
        if falta <= 0:
            continue
        ant = tempos[k - 1] if k > 0 else None
        prox = tempos[k + 1] if k + 1 < len(tempos) else None
        b2 = min(prox[0], b + falta) if prox else b + falta
        falta, b = falta - (b2 - b), b2
        if falta > 0 and ant:
            a2 = max(ant[1], a - falta)
            falta, a = falta - (a - a2), a2
        if falta > 0:
            dur_ant = ant[1] - ant[0] if ant else -1
            dur_prox = prox[1] - prox[0] if prox else -1
            if prox and dur_prox >= dur_ant and dur_prox - falta >= PALAVRA_MIN_MS:
                b += falta
                tempos[k + 1] = (b, prox[1])
            elif ant and dur_ant - falta >= PALAVRA_MIN_MS:
                a -= falta
                tempos[k - 1] = (ant[0], a)
        tempos[k] = (a, b)
    palavras = [
        {"text": p, "startMs": t[0], "endMs": t[1], "timestampMs": (t[0] + t[1]) // 2, "confidence": None}
        for p, t in zip(roteiro, tempos)
    ]
    return palavras, cont


def cabe(palavras: list[str]) -> bool:
    """O texto cabe em até LINHAS linhas de LINHA caracteres?"""
    linhas, atual = 1, ""
    for p in palavras:
        if not atual:
            atual = p
        elif len(atual) + 1 + len(p) <= LINHA:
            atual += " " + p
        else:
            linhas, atual = linhas + 1, p
    return linhas <= LINHAS and len(atual) <= LINHA


def blocos(palavras: list[dict]) -> list[tuple[int, int, str]]:
    out, atual = [], []

    def fecha(n: int) -> None:
        bloco = atual[:n]
        out.append((bloco[0]["startMs"], bloco[-1]["endMs"], quebrar(" ".join(w["text"] for w in bloco))))
        del atual[:n]

    for w in palavras:
        cand = atual + [w]
        if atual and (not cabe([x["text"] for x in cand]) or w["endMs"] - atual[0]["startMs"] > BLOCO_MAX_MS):
            # prefere quebrar depois de uma vírgula na segunda metade do bloco, para não deixar palavra órfã
            virg = [k for k in range(len(atual) // 2, len(atual) - 1) if atual[k]["text"][-1] in ",;:"]
            fecha(virg[-1] + 1 if virg else len(atual))
        atual.append(w)
        if w["text"][-1] in FIM_FRASE:
            fecha(len(atual))
    if atual:
        fecha(len(atual))
    # sem sobreposição e com pelo menos 0,8 s na tela quando há espaço
    res = []
    for k, (a, b, t) in enumerate(out):
        prox = out[k + 1][0] if k + 1 < len(out) else b + 800
        res.append((a, min(max(b, a + 800), prox), t))
    return res


def quebrar(texto: str) -> str:
    """Quebra em duas linhas equilibradas, de preferência depois de pontuação."""
    if len(texto) <= LINHA:
        return texto
    ps = texto.split()
    melhor, corte = None, len(ps) // 2
    for i in range(1, len(ps)):
        l1, l2 = " ".join(ps[:i]), " ".join(ps[i:])
        if len(l1) > LINHA or len(l2) > LINHA:
            continue
        nota = abs(len(l1) - len(l2)) - (15 if l1[-1] in ",;:" else 0)
        if melhor is None or nota < melhor:
            melhor, corte = nota, i
    return " ".join(ps[:corte]) + "\n" + " ".join(ps[corte:])


def srt_tempo(ms: int) -> str:
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def main() -> None:
    roteiro = ler_roteiro(sys.argv[1])
    ws, cortadas = limpar(json.load(open(sys.argv[2], encoding="utf-8")))
    palavras, cont = alinhar(roteiro, ws)
    saida = sys.argv[3]
    with open(saida + ".json", "w", encoding="utf-8") as f:
        json.dump(palavras, f, ensure_ascii=False, indent=1)
    bs = blocos(palavras)
    with open(saida + ".srt", "w", encoding="utf-8") as f:
        for k, (a, b, t) in enumerate(bs, 1):
            f.write(f"{k}\n{srt_tempo(a)} --> {srt_tempo(b)}\n{t}\n\n")
    print(f"roteiro {len(roteiro)} palavras · transcrição {len(ws)} (repetidas pelo Whisper e descartadas: {cortadas})")
    print("  " + " · ".join(f"{k}: {v}" for k, v in cont.items()))
    print(f"  {len(bs)} blocos de SRT")


if __name__ == "__main__":
    main()
