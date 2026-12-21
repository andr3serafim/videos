"""Testes de conteúdo do mapa (2.9), a partir da revisão final. Rodar junto com test_conferir.py."""
import sys
import unittest
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import conferir  # noqa: E402

D = conferir.dados_da_pagina((AQUI / "mapa.html").read_text(encoding="utf-8"))
E = {e["id"]: e for e in D["etapas"]}


def nota(etapa, trecho):
    return next(n for n in E[etapa]["notas"] if trecho in n["texto"])


class TestConteudoMapa(unittest.TestCase):
    def test_checagem_semana1_e_agente_separado(self):
        self.assertIn("agente separado", E["checagem"]["quem"]["semana1"])

    def test_registro_stability_pendente_nao_aparece_como_decidido(self):
        self.assertNotEqual(nota("som", "Stability")["estado"], "decidido")
        for v in D["semana"]["videos"]:
            self.assertEqual(D["semana"]["celulas"].get(v["id"] + ":som", {}).get("estado"), "buraco", v["id"])

    def test_tempo_das_imagens_sem_numero_inventado(self):
        self.assertNotIn("até 4", E["imagens"]["tempo"])

    def test_capa_dos_shorts_cita_a_regra_de_embalagem(self):
        self.assertIn("D20", nota("imagens", "Capa dos Shorts")["decisoes"])

    def test_criterios_dos_pilotos_valem_no_longo(self):
        self.assertTrue(nota("revisao", "critérios dos pilotos")["texto"].startswith("No longo"))

    def test_alinhador_aprovado_no_fechamento_da_2_4(self):
        self.assertIn("2.4", E["alinhamento"]["ferramenta"])

    def test_trecho_citado_fica_na_checagem(self):
        self.assertNotIn("trecho citado", E["pesquisa"]["sai"])
        self.assertIn("trecho citado", E["checagem"]["sai"])


    # Respostas do usuário aos itens em aberto (D59 a D62)
    def test_nada_mais_em_aberto(self):
        self.assertEqual(D["em_aberto"], [])
        for chave, cel in D["semana"]["celulas"].items():
            self.assertNotEqual(cel["estado"], "a definir", chave)

    def test_pauta_e_brainstorming_conjunto(self):
        self.assertIn("D59", E["pauta"]["decisoes"])

    def test_ficha_nos_shorts_decidida(self):
        self.assertEqual(nota("revisao", "7 Shorts")["estado"], "decidido")
        self.assertIn("D60", nota("revisao", "7 Shorts")["decisoes"])

    def test_thumb_decidida(self):
        for trecho in ("Thumb do longo", "palavras da thumb"):
            self.assertIn("D61", nota("imagens", trecho)["decisoes"], trecho)
        self.assertNotIn("longo:imagens", D["semana"]["celulas"])

    def test_sem_calendario(self):
        self.assertIn("D62", nota("publicacao", "assim que")["decisoes"])


if __name__ == "__main__":
    unittest.main()
