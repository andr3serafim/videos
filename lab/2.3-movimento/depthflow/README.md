# Teste 2.3 — parallax com o DepthFlow

Parallax de verdade (frente e fundo separados por um mapa de profundidade) sobre quadros do Short das formigas.

- **Ambiente isolado em `env/`** (fora do git, ~1,2 GB): `uv` standalone, Python 3.12 gerenciado pelo uv, venv com `depthflow==1.0.1` (PyTorch só de CPU) e todos os caches (modelo do Hugging Face, mapas de profundidade, logs). Apagar `env/` desfaz tudo. Motivo: no Python 3.15 do sistema faltam pacotes prontos para Windows (glcontext, numpy-quaternion).
- **Licenças:** DepthFlow é AGPL-3.0 e o projeto incentiva uso comercial dos vídeos. O modelo é travado no Depth Anything V2 **Small** (Apache-2.0); Base e Large são CC BY-NC e não podem ser usados no canal.

Recriar o ambiente (Git Bash, nesta pasta):

```bash
D=env; mkdir -p $D/bin
curl -sL -o $D/uv.zip https://github.com/astral-sh/uv/releases/latest/download/uv-x86_64-pc-windows-msvc.zip
unzip -o -q $D/uv.zip -d $D/bin && rm $D/uv.zip
export UV_PYTHON_INSTALL_DIR="$PWD/env/python" UV_CACHE_DIR="$PWD/env/cache" UV_PYTHON_PREFERENCE=only-managed
env/bin/uv.exe python install 3.12 --no-bin --no-registry   # sem isso o uv cria um atalho em ~/.local/bin e uma chave no Registro
env/bin/uv.exe venv --python 3.12 env/venv
env/bin/uv.exe pip install --python env/venv/Scripts/python.exe "depthflow==1.0.1"
```

Câmera 2D de referência (Remotion, mesma aproximação de 1/0,88): `npx remotion render TesteCamera` com `--props` (ver `comparar.sh`).

Rodar (o ffmpeg precisa estar no PATH):

```bash
env/venv/Scripts/python.exe parallax.py   # profundidade + clipes de 4 s em saida/
env/venv/Scripts/python.exe trilha.py     # trilha amarela para o teste de sobreposição
bash comparar.sh                          # comparativos lado a lado em saida/
```
