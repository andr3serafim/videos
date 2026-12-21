"""Roda o gerar_lote.py do Muse com a chave lida do .env, sem nunca mostrá-la.

A chave fica em lab/2.2-arte/.env (MODEL_API_KEY=...), fora do git. Ela vai só para a variável de ambiente
deste processo. Todos os argumentos passam direto para o gerar_lote.py.
Uso: python rodar.py teste.json --out saida/teste --concurrency 1 --max-attempts 1 --yes
"""
import os
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ENV = AQUI.parents[1] / "2.2-arte" / ".env"


def carregar_chave():
    for linha in ENV.read_text(encoding="utf-8").splitlines():
        nome, _, valor = linha.partition("=")
        if nome.strip() == "MODEL_API_KEY" and valor.strip():
            return valor.strip().strip('"').strip("'")
    raise SystemExit("MODEL_API_KEY não encontrada no .env (o valor não é mostrado).")


if __name__ == "__main__":
    os.environ["MODEL_API_KEY"] = carregar_chave()
    sys.path.insert(0, str(AQUI / "muse-image-lote"))
    import gerar_lote  # noqa: E402

    os.chdir(AQUI)
    raise SystemExit(gerar_lote.main(sys.argv[1:]))
