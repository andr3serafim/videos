"""Teste cego de voz (etapa 2.1 do roadmap) — canal "Como Assim?".

Só biblioteca padrão do Python + ffmpeg. Três comandos, nesta ordem:

    python gerar.py vozes    # escolhe 1 voz masculina e 1 feminina por fornecedor -> saida/vozes.json
    python gerar.py audios   # gera os 6 áudios, iguala o volume, embaralha A-F -> saida/
                             # e cria dois arquivos únicos (áudios embutidos, abrem com dois cliques):
                             #   saida/teste-dono.html    -> para o dono do canal (revela quem é quem depois de salvar)
                             #   saida/teste-ouvinte.html -> para mandar a quem for ouvir (sem gabarito)
    python gerar.py contar   # soma os notas-*.json da pasta notas/ e aplica a régua

As chaves vêm do arquivo .env desta pasta (fica fora do git) ou de variáveis de ambiente:
    ELEVENLABS_API_KEY, GEMINI_API_KEY, FISH_API_KEY
O script nunca imprime as chaves.

APIs conferidas na documentação oficial em 18/12/2026 (ver ../../docs/roadmap.md, item 2.1).
"""

import base64
import glob
import json
import os
import random
import re
import shutil
import statistics
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SAIDA = AQUI / "saida"
BRUTO = SAIDA / "bruto"
NOTAS = AQUI / "notas"
VOZES = SAIDA / "vozes.json"

ELEVEN_MODEL = "eleven_v4"
ELEVEN_SEED = 1889
GEMINI_MODEL = "gemini-3.8-flash-tts"
FISH_MODEL = "s3-pro"

# Instruções do Voice Design da Fish: voz sintética original, sem imitar ninguém.
FISH_DESIGN = {
    "masculina": "Narrador brasileiro de canal de divulgação científica, homem de uns 30 anos, "
                 "voz quente, clara e animada, sotaque brasileiro neutro, ritmo de conversa, "
                 "curioso e confiante. Voz original, sem imitar nenhuma pessoa real.",
    "feminina": "Narradora brasileira de canal de divulgação científica, mulher de uns 30 anos, "
                "voz quente, clara e animada, sotaque brasileiro neutro, ritmo de conversa, "
                "curiosa e confiante. Voz original, sem imitar nenhuma pessoa real.",
}
FISH_DESIGN_FALA = "Como assim o céu é azul? Imagine que você é um raio de luz chegando na Terra."

# Régua mínima (desenho aprovado em 18/12/2026): média >= 4 e ninguém marcou "tiraria".
REGUA_MEDIA = 4.0
CRITERIOS = ["naturalidade", "sotaque", "energia", "clareza"]


# ---------------------------------------------------------------- utilidades

def carregar_chaves():
    env = AQUI / ".env"
    if env.exists():
        for linha in env.read_text(encoding="utf-8").splitlines():
            linha = linha.strip()
            if linha and not linha.startswith("#") and "=" in linha:
                k, v = linha.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))
    faltam = [k for k in ("ELEVENLABS_API_KEY", "GEMINI_API_KEY", "FISH_API_KEY") if not os.environ.get(k)]
    if faltam:
        sys.exit("Faltam as chaves: " + ", ".join(faltam) + ". Coloque no arquivo .env desta pasta.")


def http(metodo, url, headers=None, corpo=None, binario=False):
    """Faz o pedido e devolve JSON (ou bytes). Em erro, mostra a resposta sem vazar a chave."""
    dados = None
    headers = dict(headers or {})
    if isinstance(corpo, (dict, list)):
        dados = json.dumps(corpo).encode("utf-8")
        headers.setdefault("Content-Type", "application/json")
    elif isinstance(corpo, bytes):
        dados = corpo
    req = urllib.request.Request(url, data=dados, headers=headers, method=metodo)
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            bruto = r.read()
    except urllib.error.HTTPError as e:
        detalhe = e.read().decode("utf-8", "replace")[:800]
        sys.exit(f"Erro {e.code} em {metodo} {url.split('?')[0]}:\n{detalhe}")
    return bruto if binario else json.loads(bruto.decode("utf-8"))


def multipart(campos, arquivos):
    """Monta multipart/form-data à mão. arquivos = {nome: (nome_arquivo, bytes, mime)}."""
    fronteira = uuid.uuid4().hex
    partes = []
    for k, v in campos.items():
        partes.append(f'--{fronteira}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    for k, (nome, conteudo, mime) in arquivos.items():
        partes.append(f'--{fronteira}\r\nContent-Disposition: form-data; name="{k}"; filename="{nome}"\r\n'
                      f'Content-Type: {mime}\r\n\r\n'.encode() + conteudo + b"\r\n")
    partes.append(f"--{fronteira}--\r\n".encode())
    return b"".join(partes), f"multipart/form-data; boundary={fronteira}"


def ffmpeg():
    achado = shutil.which("ffmpeg")
    if achado:
        return achado
    winget = glob.glob(os.path.expandvars(
        r"%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\*\bin\ffmpeg.exe"))
    if winget:
        return winget[0]
    sys.exit("ffmpeg não encontrado.")


def wav_de_pcm(pcm, taxa=24000):
    """Envolve PCM 16 bits mono num cabeçalho WAV."""
    import struct
    cab = b"RIFF" + struct.pack("<I", 36 + len(pcm)) + b"WAVEfmt " + struct.pack(
        "<IHHIIHH", 16, 1, 1, taxa, taxa * 2, 2, 16) + b"data" + struct.pack("<I", len(pcm))
    return cab + pcm


def texto_do_roteiro():
    md = (AQUI / "roteiro.md").read_text(encoding="utf-8")
    # Os marcadores precisam estar sozinhos na linha (a nota do topo também os cita).
    m = re.search(r"^<!-- texto -->[ \t]*$(.*?)^<!-- fim -->[ \t]*$", md, re.S | re.M)
    if not m:
        sys.exit("Não achei o texto entre <!-- texto --> e <!-- fim --> no roteiro.md.")
    texto = m.group(1).strip()
    if len(texto) < 500:
        sys.exit(f"O texto do roteiro saiu curto demais ({len(texto)} caracteres). Confira os marcadores.")
    return texto


# ---------------------------------------------------------------- 1. escolher as vozes

def vozes_eleven():
    chave = {"xi-api-key": os.environ["ELEVENLABS_API_KEY"]}
    sotaques = http("GET", "https://api.elevenlabs.io/v1/voices/accents?language=pt", chave).get("accents", [])
    br = [a["accent"] for a in sotaques if "brazil" in json.dumps(a).lower()]
    if not br:
        sys.exit(f"ElevenLabs: não achei sotaque brasileiro na lista: {sotaques}")
    escolhidas = {}
    for genero in ("male", "female"):
        q = urllib.parse.urlencode({"language": "pt", "accent": br[0], "gender": genero,
                                    "sort": "usage_character_count_1y", "page_size": 100})
        lista = http("GET", f"https://api.elevenlabs.io/v1/shared-voices?{q}", chave).get("voices", [])
        # Fora: vozes com cobrança extra e as de famosos.
        boas = [v for v in lista if not v.get("rate") and not v.get("fiat_rate")
                and v.get("category") != "famous"]
        if not boas:
            sys.exit(f"ElevenLabs: nenhuma voz {genero} pt-BR sem cobrança extra.")
        v = boas[0]
        add = http("POST", f"https://api.elevenlabs.io/v1/voices/add/{v['public_owner_id']}/{v['voice_id']}",
                   chave, {"new_name": f"ComoAssim teste {genero} {v['name']}"[:100]})
        escolhidas["masculina" if genero == "male" else "feminina"] = {
            "voice_id": add["voice_id"], "nome": v["name"], "sotaque": v.get("accent"),
            "uso_1_ano": v.get("usage_character_count_1y")}
    return escolhidas


def vozes_gemini():
    chave = {"x-goog-api-key": os.environ["GEMINI_API_KEY"]}
    escolhidas = {}
    for genero in ("male", "female"):
        lista = []
        # Filtrar por pt-BR é dedução nossa (a doc só mostra en-US). As vozes prontas são multilíngues,
        # então, se o filtro de idioma não trouxer nada, tenta sem ele.
        for filtros in ({"language_code": "pt-BR"}, {}):
            q = urllib.parse.urlencode({**filtros, "gender": genero, "type": "prebuilt", "page_size": 50})
            lista = http("GET", f"https://generativelanguage.googleapis.com/v1beta/voices?{q}", chave).get("voices", [])
            if lista:
                break
        if not lista:
            sys.exit(f"Gemini: a lista de vozes prontas ({genero}, pt-BR) veio vazia.")
        v = lista[0]
        escolhidas["masculina" if genero == "male" else "feminina"] = {"voice": v.get("id") or v.get("name"),
                                                                       "detalhes": v}
    return escolhidas


def vozes_fish():
    auth = {"Authorization": f"Bearer {os.environ['FISH_API_KEY']}"}
    escolhidas = {}
    for genero, instrucao in FISH_DESIGN.items():
        r = http("POST", "https://api.fish.audio/v1/voice-design", {**auth, "model": "voice-design-1"},
                 {"instruction": instrucao, "reference_text": FISH_DESIGN_FALA, "language": "pt-BR",
                  "n": 1, "seed": ELEVEN_SEED})
        c = r["candidates"][0]
        wav = base64.b64decode(c["audio_base64"])
        corpo, tipo = multipart(
            {"type": "tts", "title": f"ComoAssim teste {genero}", "train_mode": "fast",
             "visibility": "private", "voice_design_signatures": c["signature"]},
            {"voices": (f"{genero}.wav", wav, "audio/wav")})
        modelo = http("POST", "https://api.fish.audio/model", {**auth, "Content-Type": tipo}, corpo)
        escolhidas[genero] = {"reference_id": modelo["_id"], "instrucao": instrucao}
    return escolhidas


def cmd_vozes():
    carregar_chaves()
    SAIDA.mkdir(exist_ok=True)
    vozes = {"elevenlabs": vozes_eleven(), "gemini": vozes_gemini(), "fish": vozes_fish()}
    VOZES.write_text(json.dumps(vozes, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Vozes escolhidas e salvas em {VOZES}.")


# ---------------------------------------------------------------- 2. gerar os áudios

def tts_eleven(texto, voz):
    url = (f"https://api.elevenlabs.io/v1/text-to-speech/{voz['voice_id']}"
           f"?output_format=mp3_44100_128")
    return http("POST", url, {"xi-api-key": os.environ["ELEVENLABS_API_KEY"]},
                {"text": texto, "model_id": ELEVEN_MODEL, "language_code": "pt", "seed": ELEVEN_SEED,
                 "voice_settings": {"stability": 0.5, "similarity_boost": 0.75}}, binario=True), "mp3"


def tts_gemini(texto, voz):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent"
    r = http("POST", url, {"x-goog-api-key": os.environ["GEMINI_API_KEY"]}, {
        "contents": [{"parts": [{"text": texto}]}],
        "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {
            "languageCode": "pt-BR",
            "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voz["voice"]}}}}})
    parte = r["candidates"][0]["content"]["parts"][0]["inlineData"]
    dados, mime = base64.b64decode(parte["data"]), parte.get("mimeType", "")
    if dados[:4] == b"RIFF":
        return dados, "wav"
    taxa = int(re.search(r"rate=(\d+)", mime).group(1)) if "rate=" in mime else 24000
    return wav_de_pcm(dados, taxa), "wav"


def tts_fish(texto, voz):
    return http("POST", "https://api.fish.audio/v1/tts",
                {"Authorization": f"Bearer {os.environ['FISH_API_KEY']}", "model": FISH_MODEL},
                {"text": texto, "reference_id": voz["reference_id"], "format": "mp3", "mp3_bitrate": 128,
                 "language": "pt-BR", "normalize": True, "latency": "normal"}, binario=True), "mp3"


def nivelar(entrada, saida):
    """Mesmo volume para todos (-16 LUFS), mono 44,1 kHz, mp3 128k (arquivo leve para mandar aos ouvintes)."""
    subprocess.run([ffmpeg(), "-y", "-loglevel", "error", "-i", str(entrada),
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ac", "1", "-ar", "44100",
                    "-b:a", "128k", str(saida)], check=True)


def cmd_audios():
    carregar_chaves()
    if not VOZES.exists():
        sys.exit("Rode primeiro: python gerar.py vozes")
    vozes = json.loads(VOZES.read_text(encoding="utf-8"))
    texto = texto_do_roteiro()
    BRUTO.mkdir(parents=True, exist_ok=True)
    geradores = {"elevenlabs": tts_eleven, "gemini": tts_gemini, "fish": tts_fish}
    nomes = {"elevenlabs": "ElevenLabs v4", "gemini": "Gemini 3.8 Flash TTS", "fish": "Fish Audio S3 Pro"}
    clipes = []
    for forn, gerar in geradores.items():
        for genero, voz in vozes[forn].items():
            print(f"Gerando {forn} / {genero}…")
            dados, ext = gerar(texto, voz)
            arq = BRUTO / f"{forn}-{genero}.{ext}"
            arq.write_bytes(dados)
            rotulo_voz = voz.get("nome") or voz.get("voice") or "Voice Design"
            clipes.append((arq, f"{nomes[forn]} · voz {genero} ({rotulo_voz})"))
    random.shuffle(clipes)
    rotulos = list("ABCDEF")[:len(clipes)]
    gabarito = {}
    for r, (arq, desc) in zip(rotulos, clipes):
        nivelar(arq, SAIDA / f"{r}.mp3")
        gabarito[r] = desc
    teste = {"rotulos": rotulos, "gabarito": gabarito, "gerado_em": datetime.now().isoformat(timespec="seconds")}
    (SAIDA / "gabarito.js").write_text("window.TESTE = " + json.dumps(teste, ensure_ascii=False) + ";\n",
                                       encoding="utf-8")
    # Arquivos únicos com os áudios embutidos. O do ouvinte não tem gabarito nem nomes de fornecedor.
    audios = {r: "data:audio/mpeg;base64," + base64.b64encode((SAIDA / f"{r}.mp3").read_bytes()).decode()
              for r in rotulos}
    modelo = (AQUI / "teste-cego.html").read_text(encoding="utf-8")
    tag = '<script src="saida/gabarito.js"></script>'
    assert modelo.count(tag) == 1
    for nome, gab in (("teste-dono.html", gabarito), ("teste-ouvinte.html", None)):
        dados = {**teste, "gabarito": gab, "audios": audios}
        pagina = modelo.replace(tag, "<script>window.TESTE = " + json.dumps(dados, ensure_ascii=False) + ";</script>")
        (SAIDA / nome).write_text(pagina, encoding="utf-8")
    print(f"Pronto: {len(clipes)} áudios em {SAIDA}.")
    print("Você: abra saida/teste-dono.html. Ouvintes de fora: mande só saida/teste-ouvinte.html.")


# ---------------------------------------------------------------- 3. contar as notas

def cmd_contar():
    js = (SAIDA / "gabarito.js").read_text(encoding="utf-8")
    teste = json.loads(js[js.index("{"):js.rindex("}") + 1])
    arquivos = sorted(NOTAS.glob("notas-*.json"))
    if not arquivos:
        sys.exit(f"Nenhum notas-*.json em {NOTAS}.")
    fichas = [json.loads(a.read_text(encoding="utf-8")) for a in arquivos]
    n = len(teste["rotulos"])
    linhas = []
    for r in teste["rotulos"]:
        medias = [statistics.mean(f["notas"][r][k] for k in CRITERIOS) for f in fichas]
        por_criterio = {k: statistics.mean(f["notas"][r][k] for f in fichas) for k in CRITERIOS}
        tiraria = sum(f["notas"][r]["tiraria"] for f in fichas)
        pontos = sum(n - f["ranking"].index(r) for f in fichas)  # Borda: 1º lugar vale n pontos
        passa = statistics.mean(medias) >= REGUA_MEDIA and tiraria == 0
        linhas.append((pontos, r, statistics.mean(medias), por_criterio, tiraria, passa))
    linhas.sort(reverse=True)
    print(f"{len(fichas)} ouvinte(s): {', '.join(f['ouvinte'] for f in fichas)}\n")
    print("Voz | Fornecedor | Média | " + " | ".join(CRITERIOS) + " | Tiraria | Pontos | Passa?")
    for pontos, r, media, pc, tir, passa in linhas:
        print(f"{r} | {teste['gabarito'][r]} | {media:.2f} | " + " | ".join(f"{pc[k]:.1f}" for k in CRITERIOS)
              + f" | {tir} | {pontos} | {'SIM' if passa else 'não'}")
    aprovadas = [l for l in linhas if l[5]]
    print("\nRégua: média >= 4 e nenhum 'tiraria'.")
    if aprovadas:
        print("Vão para a rodada 2 (10 min + regeração no dia seguinte): "
              + ", ".join(f"{l[1]} ({teste['gabarito'][l[1]]})" for l in aprovadas[:2]))
    else:
        print("Nenhuma voz passou. Próximos candidatos: Qwen-Audio e Cartesia.")
    for f in fichas:
        for r in teste["rotulos"]:
            if f["notas"][r].get("comentario"):
                print(f"- {f['ouvinte']} sobre {r}: {f['notas'][r]['comentario']}")


if __name__ == "__main__":
    comandos = {"vozes": cmd_vozes, "audios": cmd_audios, "contar": cmd_contar}
    if len(sys.argv) != 2 or sys.argv[1] not in comandos:
        sys.exit(__doc__)
    comandos[sys.argv[1]]()
