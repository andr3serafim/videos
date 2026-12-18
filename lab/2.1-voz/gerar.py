"""Teste cego de voz (etapa 2.1 do roadmap) — canal "Como Assim?".

Só biblioteca padrão do Python + ffmpeg. Três comandos, nesta ordem:

    python gerar.py vozes    # escolhe 6 vozes ElevenLabs (4 da biblioteca pt-BR + 2 criadas por Voice Design) -> saida/vozes.json
    python gerar.py audios   # gera os 6 áudios, iguala o volume, embaralha A-F -> saida/
                             # e cria dois arquivos únicos (áudios embutidos, abrem com dois cliques):
                             #   saida/teste-dono.html    -> para o dono do canal (revela quem é quem depois de salvar)
                             #   saida/teste-ouvinte.html -> para mandar a quem for ouvir (sem gabarito)
    python gerar.py contar   # soma os notas-*.json da pasta notas/ e aplica a régua

A chave vem do arquivo .env desta pasta (fica fora do git) ou de variável de ambiente:
    ELEVENLABS_API_KEY   (D31: o canal usa só a ElevenLabs)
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
ELEVEN_DESIGN_MODEL = "eleven_ttv_v4"
ELEVEN_SEED = 1889
API = "https://api.elevenlabs.io"

# Voice Design: voz sintética original, do próprio canal (não pode ser retirada por terceiros).
# Formato recomendado pela doc: "Native <idioma>. <gênero>, <idade>. <qualidade>." + Persona + Emotion.
DESIGN = {
    "masculina": "Native Brazilian Portuguese speaker with a neutral Brazilian accent (not European Portuguese). "
                 "Male, around 30 years old. Studio-quality, clear and warm voice. "
                 "Persona: narrator of a popular science YouTube channel, curious, confident, talks like a friend "
                 "explaining something amazing. Emotion: enthusiastic but natural, conversational rhythm. "
                 "Original voice, not imitating any real person.",
    "feminina": "Native Brazilian Portuguese speaker with a neutral Brazilian accent (not European Portuguese). "
                "Female, around 30 years old. Studio-quality, clear and warm voice. "
                "Persona: narrator of a popular science YouTube channel, curious, confident, talks like a friend "
                "explaining something amazing. Emotion: enthusiastic but natural, conversational rhythm. "
                "Original voice, not imitating any real person.",
}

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
    if not os.environ.get("ELEVENLABS_API_KEY"):
        sys.exit("Falta a ELEVENLABS_API_KEY. Coloque no arquivo .env desta pasta.")


def chave():
    return {"xi-api-key": os.environ["ELEVENLABS_API_KEY"]}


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

def vozes_biblioteca(por_genero=2):
    """As vozes pt-BR mais usadas da biblioteca, sem cobrança extra e sem famosos."""
    sotaques = http("GET", f"{API}/v1/voices/accents?language=pt", chave()).get("accents", [])
    br = [a["accent"] for a in sotaques if "brazil" in json.dumps(a).lower()]
    if not br:
        sys.exit(f"Não achei sotaque brasileiro na lista da ElevenLabs: {sotaques}")
    # Reaproveita vozes já adicionadas numa rodada anterior, para não duplicar na conta.
    ja = {v["name"]: v["voice_id"] for v in
          http("GET", f"{API}/v2/voices?search=ComoAssim&page_size=100", chave()).get("voices", [])}
    escolhidas = []
    for genero, rotulo in (("male", "masculina"), ("female", "feminina")):
        q = urllib.parse.urlencode({"language": "pt", "accent": br[0], "gender": genero,
                                    "sort": "usage_character_count_1y", "page_size": 100})
        lista = http("GET", f"{API}/v1/shared-voices?{q}", chave()).get("voices", [])
        # rate é multiplicador de créditos (1.0 = preço normal); fiat_rate cobra à parte.
        boas = [v for v in lista if (v.get("rate") or 1) <= 1 and not v.get("fiat_rate")
                and v.get("category") != "famous" and v.get("locale") == "pt-BR"]
        if len(boas) < por_genero:
            sys.exit(f"Só achei {len(boas)} voz(es) {rotulo} pt-BR sem cobrança extra.")
        for v in boas[:por_genero]:
            nome = f"ComoAssim teste {v['name']}"[:100]
            voice_id = ja.get(nome) or http(
                "POST", f"{API}/v1/voices/add/{v['public_owner_id']}/{v['voice_id']}", chave(),
                {"new_name": nome})["voice_id"]
            escolhidas.append({"voice_id": voice_id, "origem": "biblioteca", "genero": rotulo,
                               "nome": v["name"], "sotaque": v.get("accent"),
                               "aviso_previo_dias": v.get("notice_period")})
    return escolhidas


def vozes_design(texto):
    """Cria 1 voz masculina e 1 feminina por Voice Design (v4) e salva na conta."""
    escolhidas = []
    for genero, descricao in DESIGN.items():
        r = http("POST", f"{API}/v1/text-to-voice/design", chave(),
                 {"voice_description": descricao, "model_id": ELEVEN_DESIGN_MODEL,
                  "text": texto[:1000], "seed": ELEVEN_SEED})
        preview = r["previews"][0]
        salva = http("POST", f"{API}/v1/text-to-voice", chave(),
                     {"voice_name": f"ComoAssim design {genero}", "voice_description": descricao[:500],
                      "generated_voice_id": preview["generated_voice_id"]})
        escolhidas.append({"voice_id": salva["voice_id"], "origem": "voice design", "genero": genero,
                           "nome": f"ComoAssim design {genero}"})
    return escolhidas


def cmd_vozes():
    carregar_chaves()
    plano = http("GET", f"{API}/v1/user/subscription", chave())
    if plano.get("tier") == "free":
        sys.exit("A conta da chave está no plano Free: a API não usa vozes da biblioteca nem cria vozes. "
                 "Assine o Starter (ou use a chave da conta que já assinou).")
    if VOZES.exists():
        sys.exit(f"{VOZES} já existe. Apague o arquivo para escolher de novo (as vozes já estão na sua conta).")
    SAIDA.mkdir(exist_ok=True)
    vozes = vozes_biblioteca() + vozes_design(texto_do_roteiro())
    VOZES.write_text(json.dumps(vozes, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"{len(vozes)} vozes escolhidas e salvas em {VOZES}:")
    for v in vozes:
        print(f"  - {v['origem']} · {v['genero']} · {v['nome']}")


# ---------------------------------------------------------------- 2. gerar os áudios

def tts_eleven(texto, voz):
    url = f"{API}/v1/text-to-speech/{voz['voice_id']}?output_format=mp3_44100_128"
    return http("POST", url, chave(),
                {"text": texto, "model_id": ELEVEN_MODEL, "language_code": "pt", "seed": ELEVEN_SEED,
                 "voice_settings": {"stability": 0.5, "similarity_boost": 0.75}}, binario=True), "mp3"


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
    clipes = []
    for i, voz in enumerate(vozes, 1):
        print(f"Gerando {i}/{len(vozes)}: {voz['origem']} · {voz['genero']}…")
        dados, ext = tts_eleven(texto, voz)
        arq = BRUTO / f"{i:02d}-{voz['genero']}.{ext}"
        arq.write_bytes(dados)
        clipes.append((arq, f"ElevenLabs v4 · {voz['origem']} · {voz['genero']} · {voz['nome']}"))
    random.shuffle(clipes)
    rotulos = list("ABCDEFGH")[:len(clipes)]
    gabarito = {}
    for r, (arq, desc) in zip(rotulos, clipes):
        nivelar(arq, SAIDA / f"{r}.mp3")
        gabarito[r] = desc
    teste = {"rotulos": rotulos, "gabarito": gabarito, "gerado_em": datetime.now().isoformat(timespec="seconds")}
    (SAIDA / "gabarito.js").write_text("window.TESTE = " + json.dumps(teste, ensure_ascii=False) + ";\n",
                                       encoding="utf-8")
    # Arquivos únicos com os áudios embutidos. O do ouvinte não tem gabarito nem nomes de voz.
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
    print("Voz | Origem | Média | " + " | ".join(CRITERIOS) + " | Tiraria | Pontos | Passa?")
    for pontos, r, media, pc, tir, passa in linhas:
        print(f"{r} | {teste['gabarito'][r]} | {media:.2f} | " + " | ".join(f"{pc[k]:.1f}" for k in CRITERIOS)
              + f" | {tir} | {pontos} | {'SIM' if passa else 'não'}")
    aprovadas = [l for l in linhas if l[5]]
    print("\nRégua: média >= 4 e nenhum 'tiraria'.")
    if aprovadas:
        print("Vão para a rodada 2 (10 min + regeração no dia seguinte): "
              + ", ".join(f"{l[1]} ({teste['gabarito'][l[1]]})" for l in aprovadas[:2]))
    else:
        print("Nenhuma voz passou. Próximo passo: novas vozes da biblioteca ou novas descrições de Voice Design.")
    for f in fichas:
        for r in teste["rotulos"]:
            if f["notas"][r].get("comentario"):
                print(f"- {f['ouvinte']} sobre {r}: {f['notas'][r]['comentario']}")


if __name__ == "__main__":
    comandos = {"vozes": cmd_vozes, "audios": cmd_audios, "contar": cmd_contar}
    if len(sys.argv) != 2 or sys.argv[1] not in comandos:
        sys.exit(__doc__)
    comandos[sys.argv[1]]()
