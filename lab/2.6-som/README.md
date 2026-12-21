# Teste 2.6 — trilhas e efeitos com o Stable Audio 3.0 Small

Música (`small-music`) e efeitos sonoros (`small-sfx`) gerados no PC do usuário (RTX 2060 6 GB), pela regra da D49.

- **Licença:** Stability AI Community License (a `LICENSE.md` do modelo é o mesmo texto do acordo geral, de 05/07/2024). Uso comercial grátis abaixo de US$ 1 milhão de receita anual, com registro do uso comercial em https://stability.ai/community-license (o usuário registra antes da produção). O output é nosso. O codificador de texto T5Gemma vem com os Termos de Uso do Gemma.
- **Modelos fechados por aceite** no Hugging Face: o usuário aceitou os termos; o token (só leitura) fica em `.env` (`HF_TOKEN=...`, fora do git) e o script o lê sem imprimir.
- **Ambiente isolado em `env/`**, fora do git e todo na unidade D: `uv` (cópia do binário do teste do DepthFlow), Python 3.12 gerenciado pelo uv, venv com PyTorch 2.7.1 CUDA 12.6 e a biblioteca oficial [`stable-audio-3`](https://github.com/Stability-AI/stable-audio-3) clonada em `env/stable-audio-3`. Caches (uv, Hugging Face, torch) e a pasta temporária ficam dentro de `env/` (ver `env/vars.sh`). Apagar `env/` desfaz tudo.

Recriar o ambiente (Git Bash, nesta pasta):

```bash
mkdir -p env/bin && cp ../2.3-movimento/depthflow/env/bin/uv.exe env/bin/
# env/vars.sh exporta UV_PYTHON_INSTALL_DIR, UV_CACHE_DIR, HF_HOME, TORCH_HOME, TMP e TEMP apontando para env/
. env/vars.sh
env/bin/uv.exe python install 3.12 --no-bin --no-registry
env/bin/uv.exe venv --python 3.12 env/venv
git clone --depth 1 https://github.com/Stability-AI/stable-audio-3 env/stable-audio-3
env/bin/uv.exe pip install --python env/venv/Scripts/python.exe torch==2.7.1 torchaudio==2.7.1 --index-url https://download.pytorch.org/whl/cu126
env/bin/uv.exe pip install --python env/venv/Scripts/python.exe -e env/stable-audio-3
```

Rodar:

```bash
. env/vars.sh && env/venv/Scripts/python.exe gerar.py tudo   # ou music / sfx
```

Saída em `saida/` (WAV 24 bits e `medidas-*.json` com tempo, pico de VRAM, prompt e semente), fora do git.
