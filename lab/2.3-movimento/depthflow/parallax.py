"""Teste 2.3 — parallax de verdade com o DepthFlow sobre quadros do Short das formigas.

Roda com o Python isolado de env/ (ver README.md desta pasta), não com o Python do sistema:
    env/venv/Scripts/python.exe parallax.py

Para cada quadro: estima a profundidade (Depth Anything V2 *Small*, Apache-2.0; nunca o Base/Large,
que são CC BY-NC) e renderiza 4 s em 1080x1920, 30 fps. Saídas em saida/ (fora do git).
Todos os caches (modelo, mapas de profundidade, logs) ficam dentro de env/, nunca no AppData.
"""
import math
import os
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ENV = AQUI / "env"
QUADROS = AQUI.parent / "remotion" / "public" / "formigas"
SAIDA = AQUI / "saida"

# --- todos os caminhos de cache dentro de env/ (antes de importar depthflow/transformers) ---
os.environ["HF_HOME"] = str(ENV / "hf")
os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"

import platformdirs  # noqa: E402


class _DirsLocais:
    """Substitui o PlatformDirs: tudo em env/appdirs/<app>/<tipo>."""

    def __init__(self, appname=None, **_):
        self._base = ENV / "appdirs" / (appname or "app")

    def __getattr__(self, nome):
        if nome.endswith("_path"):
            p = self._base / nome.removeprefix("user_").removeprefix("site_").removesuffix("_path")
            p.mkdir(parents=True, exist_ok=True)
            return p
        if nome.endswith("_dir"):
            return str(getattr(self, nome.removesuffix("_dir") + "_path"))
        raise AttributeError(nome)


platformdirs.PlatformDirs = _DirsLocais

import imageio.v3 as iio  # noqa: E402
import numpy as np  # noqa: E402
from attrs import define  # noqa: E402
from depthflow.estimators.anything import DepthAnythingV2  # noqa: E402
from depthflow.scene import DepthScene  # noqa: E402

DUR = 4.0


def suave(p: float) -> float:
    p = min(1.0, max(0.0, p))
    return 0.5 - 0.5 * math.cos(math.pi * p)


@define
class Movimento(DepthScene):
    """Empurrão lento + deslize lateral (mesma amplitude em todos os quadros)."""

    zoom_final: float = 0.88  # <1 aproxima
    lateral: float = 0.5
    vertical: float = 0.12

    def update(self) -> None:
        e = suave(self.time / DUR)
        self.state.height = 0.22
        self.state.steady = 0.30
        self.state.isometric = 0.60
        self.state.zoom = 1.0 - (1.0 - self.zoom_final) * e
        self.state.offset = (self.lateral * (e - 0.5), self.vertical * (e - 0.5))


# quadro, zoom final (1.0 = só deslize lateral, para o teste da trilha sobreposta)
TESTES = [("q01", 0.88), ("q05", 0.88), ("q13", 1.0)]


def main() -> None:
    SAIDA.mkdir(exist_ok=True)
    estimador = DepthAnythingV2(model="small")  # travado no Small (licença)
    for nome, zoom in TESTES:
        if (SAIDA / f"{nome}-depthflow.mp4").exists():
            continue
        # uma cena nova por quadro: reusar a cena duplica as texturas no shader (erro C1038)
        cena = Movimento(backend="headless")
        cena.estimator = estimador
        cena.ffmpeg.h264(preset="slow", crf=18)
        img = iio.imread(QUADROS / f"{nome}.jpg")
        prof = estimador.estimate(img)
        p = np.asarray(prof, dtype=np.float32)
        p8 = ((p - p.min()) / max(1e-6, float(p.max() - p.min())) * 255).astype(np.uint8)
        iio.imwrite(SAIDA / f"{nome}-profundidade.png", p8)
        cena.zoom_final = zoom
        cena.input(image=img, depth=prof)
        cena.main(output=SAIDA / f"{nome}-depthflow.mp4", fps=30, time=DUR, width=1080, height=1920, ssaa=1.5)
        print("ok", nome, flush=True)


if __name__ == "__main__":
    sys.exit(main())
