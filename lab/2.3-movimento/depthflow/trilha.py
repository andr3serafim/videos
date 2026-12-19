"""Desenha a trilha amarela da fila (q13) em fundo branco, para o teste de sobreposição (multiply)."""
from pathlib import Path
from PIL import Image, ImageDraw

FILA = [(0.385, 0.217), (0.6, 0.243), (0.46, 0.275), (0.33, 0.307), (0.375, 0.34), (0.5, 0.358), (0.646, 0.387),
        (0.75, 0.416), (0.79, 0.463), (0.8, 0.51), (0.77, 0.574), (0.667, 0.639), (0.54, 0.715), (0.46, 0.762), (0.25, 0.85)]
W, H = 1080, 1920
img = Image.new("RGB", (W, H), "white")
ImageDraw.Draw(img).line([(x * W, y * H) for x, y in FILA], fill=(255, 212, 0), width=22, joint="curve")
Path(__file__).with_name("saida").joinpath("trilha.png").parent.mkdir(exist_ok=True)
img.save(Path(__file__).with_name("saida") / "trilha.png")
