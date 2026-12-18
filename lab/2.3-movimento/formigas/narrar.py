"""Gera a narração do Short das formigas com a voz oficial (D32), numa única chamada à ElevenLabs.

Uso: python narrar.py   (a chave vem de lab/2.1-voz/.env, como no gerar.py; nunca é impressa)
Saída: saida/narracao.mp3 (fora do git).
"""
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent.parent / "2.1-voz"))
import gerar  # noqa: E402

VOZ = {"voice_id": "iqrIBHyZt2Jupe0yrJFi"}  # "ComoAssim design masculina" (D32)


def texto():
    md = (AQUI / "roteiro.md").read_text(encoding="utf-8")
    bloco = md.split("## Roteiro", 1)[1].split("Fatos por trecho:", 1)[0]
    linhas = [l[1:].strip() for l in bloco.splitlines() if l.startswith(">")]
    return re.sub(r"\s+", " ", " ".join(l for l in linhas if l)).strip()


if __name__ == "__main__":
    t = texto()
    print(f"{len(t)} caracteres")
    if "--so-texto" in sys.argv:
        print(t)
        sys.exit()
    gerar.carregar_chaves()
    dados, _ = gerar.tts_eleven(t, VOZ)
    (AQUI / "saida").mkdir(exist_ok=True)
    (AQUI / "saida" / "narracao.mp3").write_bytes(dados)
    print("ok: saida/narracao.mp3")
