"""Testes do conferir.py (2.9). Rodar: python -I -m unittest discover -s lab/2.9-fluxo -p "test_*.py" -v"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import conferir  # noqa: E402

EXEMPLO_REAL = "../2.7-custo/saida/custo.html"


def etapa(**mudar):
    e = {"n": 1, "id": "pauta", "nome": "Pauta", "estado": "decidido", "decisoes": ["D20", "D22"],
         "aprovacao": True, "quem": {"semana1": "a", "depois": "b"}, "ferramenta": "", "entra": "", "sai": "",
         "custo": "", "tempo": "", "longo": None, "short": None, "notas": [],
         "exemplos": [{"rotulo": "custo", "caminho": EXEMPLO_REAL}], "paralelo_com": []}
    e.update(mudar)
    return e


def pagina(etapas, extra=""):
    dados = {"custo": {"usd": 17.85, "brl": 98, "fonte": "custo.py, 21/12/2026"}, "etapas": etapas,
             "semana": {"videos": [], "celulas": {}}, "em_aberto": []}
    return ("<!doctype html><html><body>" + extra +
            '<script type="application/json" id="dados">' + json.dumps(dados, ensure_ascii=False) +
            "</script></body></html>")


class TestConferir(unittest.TestCase):
    def rodar(self, html, completo=False):
        with tempfile.TemporaryDirectory(dir=AQUI) as d:
            p = Path(d) / "mapa.html"
            p.write_text(html, encoding="utf-8")
            return conferir.erros(p, base=AQUI, completo=completo)

    def test_pagina_valida_sem_erros(self):
        self.assertEqual(self.rodar(pagina([etapa()])), [])

    def test_decisao_inexistente(self):
        e = self.rodar(pagina([etapa(decisoes=["D99"])]))
        self.assertIn("decisão D99 não existe", "\n".join(e))

    def test_decisao_inexistente_em_nota(self):
        nota = {"texto": "x", "estado": "decidido", "decisoes": ["D98"]}
        self.assertIn("decisão D98 não existe", "\n".join(self.rodar(pagina([etapa(notas=[nota])]))))

    def test_exemplo_inexistente(self):
        e = self.rodar(pagina([etapa(exemplos=[{"rotulo": "x", "caminho": "../nao/existe.mp4"}])]))
        self.assertIn("exemplo não encontrado: ../nao/existe.mp4", "\n".join(e))

    def test_decidido_sem_decisao(self):
        e = self.rodar(pagina([etapa(decisoes=[])]))
        self.assertIn("decidido sem decisão", "\n".join(e))

    def test_estado_invalido(self):
        e = self.rodar(pagina([etapa(estado="pronto")]))
        self.assertIn("estado inválido: pronto", "\n".join(e))

    def test_aprovacao_fora_da_lista(self):
        e = self.rodar(pagina([etapa(id="roteiro")]))
        self.assertIn("aprovação do usuário fora da lista: roteiro", "\n".join(e))

    def test_recurso_de_fora(self):
        e = self.rodar(pagina([etapa()], extra='<img src="https://exemplo.com/a.png">'))
        self.assertIn("recurso de fora", "\n".join(e))

    def test_completo_exige_14_etapas(self):
        e = self.rodar(pagina([etapa()]), completo=True)
        self.assertIn("etapas devem ir de 1 a 14", "\n".join(e))

    def test_celula_com_decisao_inexistente(self):
        html = pagina([etapa()]).replace('"celulas": {}', '"celulas": {"longo:pauta": {"estado": "decidido", "texto": "x", "decisoes": ["D97"]}}')
        self.assertIn("decisão D97 não existe", "\n".join(self.rodar(html)))


if __name__ == "__main__":
    unittest.main()
