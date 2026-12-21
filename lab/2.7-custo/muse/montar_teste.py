"""Monta o manifesto do teste pago do Muse Image 2.0 (2.7, autorizado pelo usuário em 21/12/2026).

12 imagens, para comparar com o Nano Banana 3 nas mesmas cenas:
- iceberg da rodada 5 (nível 2, cena ampla) em 16:9, 4 variantes (mede a variação do estilo);
- 3 quadros do Short das formigas em 9:16 (q01 com 3 variantes, q05 com 2 e q13 com 3).
Os prompts são os mesmos usados no Nano Banana 3 (bíblia visual D37 e lab/2.3-movimento/formigas/quadros.py).
Uso: python montar_teste.py  -> grava teste.json ao lado.
"""
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1] / "2.3-movimento" / "formigas"))
import quadros as q  # noqa: E402  (prompts do Short das formigas)

# Prompt travado da bíblia visual (docs/biblia-visual.md), com o preenchimento da rodada 5.
FIG = ("A tiny simple neutral human figure (faceless, no hair, no clothing details, plain light-grey body) "
       "is in the scene for scale, with a small map-pin 'you are here' marker floating above its head.")
BIBLIA = (
    "{cena}\n" + FIG + "\n"
    "{resposta}, drawn in electric-yellow (#FFD400): it is the ONLY yellow in the image.\n"
    "STYLE 'ink over realistic light': every form keeps crisp black ink contour lines and cross-hatching, "
    "but materials and light are rendered believably underneath: real depth, volumetric light shafts, "
    "strong atmospheric perspective and shallow depth of field. Muted palette: ink black, off-white, cold blues "
    "and greys. Paper texture still faintly visible in the highlights. It must read as a premium illustrated "
    "film frame, never as a photograph.\n"
    "Sun and light in neutral white tones, no yellow or orange anywhere else. No text, no letters, no labels. "
    "Original composition, no reference to famous artworks, logos or recognizable people."
)
ICEBERG = BIBLIA.format(
    cena=("Wide scene: a vast Arctic sea on a calm overcast morning, a huge iceberg in the middle distance, "
          "camera at water level in split view showing the small top above and the much larger mass below. "
          "The tiny figure stands on a small ice floe in the foreground."),
    resposta="A single thin line tracing the waterline around the iceberg",
)
REF_ESTILO = "Match the ink line, paper texture and lighting style of {refs}."


def formiga(i):
    tem_figura, cena = q.CENAS[i - 1]
    return cena + " " + (q.FIG if tem_figura else "") + q.ANT + q.STYLE + " " + REF_ESTILO.format(refs="@Image1 and @Image2")


manifesto = {
    "defaults": {"output_format": "png", "references": ["refs/n2-ampla.jpg", "refs/eiffel-mundo.jpg"]},
    "scenes": [
        # Rodada 5 usou só a eiffel-mundo como referência; a n2-ampla é a própria resposta, então fica de fora.
        {"id": "iceberg-n2", "prompt": ICEBERG + "\n" + REF_ESTILO.format(refs="@Image1"), "size": "2048x1152", "n": 4,
         "references": ["refs/eiffel-mundo.jpg"]},
        {"id": "formigas-q01", "prompt": formiga(1), "size": "1152x2048", "n": 3},
        {"id": "formigas-q05", "prompt": formiga(5), "size": "1152x2048", "n": 2},
        {"id": "formigas-q13", "prompt": formiga(13), "size": "1152x2048", "n": 3},
    ],
}

if __name__ == "__main__":
    (AQUI / "teste.json").write_text(json.dumps(manifesto, ensure_ascii=False, indent=1), encoding="utf-8")
    print("teste.json:", sum(s["n"] for s in manifesto["scenes"]), "imagens")
