"""Confere o mapa do fluxo (2.9): só biblioteca padrão.

Barra o que o design proíbe: decisão citada que não existe em docs/decisoes.md, item "decidido" sem
número de decisão, exemplo que não existe no disco, estado fora dos quatro, aprovação do usuário fora
de {pauta, revisao} e recurso puxado da internet. Com --completo, exige as etapas de 1 a 14.

Uso: python -I lab/2.9-fluxo/conferir.py lab/2.9-fluxo/mapa.html [--completo]
"""
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DECISOES = AQUI.parents[1] / "docs" / "decisoes.md"
ESTADOS = {"decidido", "proposta", "buraco", "a definir"}
APROVACOES = {"pauta", "revisao"}


def decisoes_existentes():
    return set(re.findall(r"^\| (D\d+) \|", DECISOES.read_text(encoding="utf-8"), flags=re.M))


def dados_da_pagina(html):
    m = re.search(r'<script type="application/json" id="dados">(.*?)</script>', html, flags=re.S)
    if not m:
        raise ValueError("bloco de dados não encontrado")
    return json.loads(m.group(1))


def erros(caminho, base=AQUI, completo=False):
    html = Path(caminho).read_text(encoding="utf-8")
    dados = dados_da_pagina(html)
    existem = decisoes_existentes()
    out = []

    def item(onde, obj):
        estado = obj.get("estado")
        if estado not in ESTADOS:
            out.append(f"{onde}: estado inválido: {estado}")
        decs = obj.get("decisoes") or []
        for d in decs:
            if d not in existem:
                out.append(f"{onde}: decisão {d} não existe")
        if estado == "decidido" and not decs:
            out.append(f"{onde}: decidido sem decisão")

    for e in dados["etapas"]:
        onde = f"etapa {e.get('n')} ({e.get('id')})"
        item(onde, e)
        for i, nota in enumerate(e.get("notas", []), start=1):
            item(f"{onde}, nota {i}", nota)
        for ex in e.get("exemplos", []):
            if not (base / ex["caminho"]).exists():
                out.append(f"{onde}: exemplo não encontrado: {ex['caminho']}")
        if e.get("aprovacao") and e.get("id") not in APROVACOES:
            out.append(f"{onde}: aprovação do usuário fora da lista: {e.get('id')}")
    for chave, cel in dados.get("semana", {}).get("celulas", {}).items():
        item(f"célula {chave}", cel)
    if re.search(r'(?:src|href)\s*=\s*["\']?https?:', html, flags=re.I):
        out.append("recurso de fora (http/https em src ou href)")
    if completo and sorted(e.get("n") for e in dados["etapas"]) != list(range(1, 15)):
        out.append("etapas devem ir de 1 a 14")
    return out


def main(argv):
    caminho = Path(argv[1])
    lista = erros(caminho, base=caminho.resolve().parent, completo="--completo" in argv)
    if lista:
        for linha in lista:
            print("ERRO:", linha)
        return 1
    dados = dados_da_pagina(caminho.read_text(encoding="utf-8"))
    decs = {d for e in dados["etapas"] for d in e.get("decisoes", []) + [x for n in e.get("notas", []) for x in n.get("decisoes", [])]}
    exs = sum(len(e.get("exemplos", [])) for e in dados["etapas"])
    print(f"OK: {len(dados['etapas'])} etapas, {len(decs)} decisões, {exs} exemplos")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
