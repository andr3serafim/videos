"""Teste 2.6: trilhas e efeitos com o Stable Audio 3.0 Small (música e SFX), local, na RTX 2060.

Uso (Git Bash, nesta pasta):  . env/vars.sh && env/venv/Scripts/python.exe gerar.py [music|sfx|tudo]
Lê HF_TOKEN de .env sem imprimir o valor. Saída em saida/ (fora do git) e saida/medidas.json.
"""
import json
import os
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent

for linha in (AQUI / ".env").read_text(encoding="utf-8").splitlines():
    linha = linha.strip()
    if linha.startswith("HF_TOKEN="):
        os.environ["HF_TOKEN"] = linha.split("=", 1)[1].strip().strip("\"'")
if not os.environ.get("HF_TOKEN"):
    sys.exit("HF_TOKEN não encontrado em .env")

import soundfile as sf  # noqa: E402
import torch  # noqa: E402
from stable_audio_3 import StableAudioModel  # noqa: E402

# Prompts em inglês (o modelo só entende inglês). Pensados para o canal: explicação curiosa,
# Mundo de nanquim, sem vocal. Semente fixa para dar para repetir.
MUSICA = [
    ("m1-explicacao-curiosa", 60,
     "Light curious instrumental underscore for an educational science video, pizzicato strings, "
     "soft marimba, warm upright bass, brushed drums, playful and inquisitive, no vocals, 96 BPM"),
    ("m2-misterio-gancho", 30,
     "Mysterious building tension cue, low felt piano ostinato, airy synth pad, subtle ticking percussion, "
     "rising slowly toward a reveal, cinematic documentary, no vocals, 80 BPM"),
    ("m3-short-energia", 30,
     "Upbeat bright instrumental for a short video, plucked synth, claps, punchy kick, catchy and modern, "
     "optimistic, seamless loop, no vocals, 118 BPM"),
    ("m4-maravilha", 45,
     "Gentle wonder and discovery theme, celesta and glockenspiel melody over soft strings and harp, "
     "orchestral, magical but calm, no vocals, 72 BPM"),
]
SFX = [
    ("s1-whoosh", 2, "Fast clean whoosh transition, air swish passing by, short"),
    ("s2-revelacao", 3, "Bright magical reveal chime with a soft sparkle shimmer tail"),
    ("s3-pincel-nanquim", 3, "Ink brush stroke on rough paper, quick swipe, close up"),
    ("s4-impacto", 2, "Deep cinematic impact hit with a short low boom"),
    ("s5-formigas", 4, "Tiny insect footsteps scurrying on dry leaves, close up, quiet"),
    ("s6-pop", 1, "Single soft cartoonish pop, bubble pop, clean"),
]


def rodar(nome_modelo, lista, saida, medidas):
    torch.cuda.reset_peak_memory_stats()
    t0 = time.time()
    modelo = StableAudioModel.from_pretrained(nome_modelo)
    carga = time.time() - t0
    print(f"{nome_modelo}: carregado em {carga:.1f} s", flush=True)
    for nome, dur, prompt in lista:
        torch.cuda.synchronize()
        torch.cuda.reset_peak_memory_stats()
        t = time.time()
        audio = modelo.generate(prompt=prompt, duration=dur, seed=20261220)
        torch.cuda.synchronize()
        gasto = time.time() - t
        pico = torch.cuda.max_memory_allocated() / 2**30
        a = audio[0].to(torch.float32).cpu()
        a = a / max(a.abs().max().item(), 1e-6) * 0.89  # pico em -1 dBFS; o volume final é no loudnorm
        sr = modelo.model.sample_rate
        sf.write(saida / f"{nome}.wav", a.T.numpy(), sr, subtype="PCM_24")
        medidas.append({"modelo": nome_modelo, "arquivo": f"{nome}.wav", "duracao_s": dur,
                        "geracao_s": round(gasto, 2), "vram_pico_gb": round(pico, 2),
                        "sample_rate": sr, "canais": int(a.shape[0]), "prompt": prompt,
                        "semente": 20261220, "carga_s": round(carga, 1)})
        print(f"  {nome}: {dur} s de áudio em {gasto:.1f} s, pico {pico:.2f} GB", flush=True)
    del modelo
    torch.cuda.empty_cache()


def main():
    qual = sys.argv[1] if len(sys.argv) > 1 else "tudo"
    saida = AQUI / "saida"
    saida.mkdir(exist_ok=True)
    print(torch.__version__, torch.cuda.get_device_name(0), flush=True)
    medidas = []
    if qual in ("music", "tudo"):
        rodar("small-music", MUSICA, saida, medidas)
    if qual in ("sfx", "tudo"):
        rodar("small-sfx", SFX, saida, medidas)
    (saida / f"medidas-{qual}.json").write_text(json.dumps(medidas, ensure_ascii=False, indent=1),
                                               encoding="utf-8")


if __name__ == "__main__":
    main()
