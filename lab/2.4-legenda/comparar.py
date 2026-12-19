"""2.4 — compara o roteiro exato com as palavras de uma transcrição (JSON do `npx remotion whisper transcribe`).

Uso: python comparar.py <roteiro.md ou .txt> <transcricao.json>
O roteiro é lido como em alinhar.py: entre <!-- texto --> e <!-- fim -->, ou as citações (>) da seção "## Roteiro".
Mostra cada trecho em que o texto falado (segundo o Whisper) difere do roteiro, com o tempo no áudio.
Só biblioteca padrão.
"""
import difflib
import json
import re
import sys

from alinhar import ler_roteiro  # mesma leitura do roteiro (marcadores ou seção "## Roteiro")


def norm(p: str) -> str:
    return re.sub(r"[^\wà-ü]", "", p.lower())


def main() -> None:
    roteiro = ler_roteiro(sys.argv[1])
    ws = json.load(open(sys.argv[2], encoding="utf-8"))
    falado = [w["text"].strip() for w in ws]
    sm = difflib.SequenceMatcher(a=[norm(p) for p in roteiro], b=[norm(p) for p in falado], autojunk=False)
    ops = [o for o in sm.get_opcodes() if o[0] != "equal"]
    print(f"roteiro {len(roteiro)} palavras, transcrição {len(falado)}, trechos diferentes {len(ops)}")
    for op, i1, i2, j1, j2 in ops:
        t = ws[min(j1, len(ws) - 1)]["startMs"] / 1000
        print(f"  {op:7} {t:7.1f} s  roteiro: {' '.join(roteiro[i1:i2])!r}  transcrição: {' '.join(falado[j1:j2])!r}")


if __name__ == "__main__":
    main()
