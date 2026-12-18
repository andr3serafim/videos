"""Teste cego de voz (etapa 2.1 do roadmap) — canal "Como Assim?".

Só biblioteca padrão do Python + ffmpeg. Três comandos, nesta ordem:

    python gerar.py vozes    # escolhe 6 vozes ElevenLabs (4 da biblioteca pt-BR + 2 criadas por Voice Design) -> saida/vozes.json
    python gerar.py audios   # gera os 6 áudios, iguala o volume, embaralha A-F -> saida/
                             # e cria dois arquivos únicos (áudios embutidos, abrem com dois cliques):
                             #   saida/teste-dono.html    -> para o dono do canal (revela quem é quem depois de salvar)
                             #   saida/teste-ouvinte.html -> para mandar a quem for ouvir (sem gabarito)
    python gerar.py contar   # soma os notas-*.json da pasta notas/ e aplica a régua

Rodada 2 (só as 2 vozes de Voice Design, as do canal):
    python gerar.py longo    # narração longa (roteiro-10min.md) de cada voz, uma vez só, e confere por transcrição;
                             # gera também um trecho datado. Rode de novo no dia seguinte: gera só o trecho do dia,
                             # para comparar com o do dia anterior -> saida/longo/
    python gerar.py duelo    # teste curto masculina x feminina para ouvintes de fora -> saida/duelo-ouvinte.html
    python gerar.py contar duelo   # soma os notas-*.json da pasta notas/duelo/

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


def texto_do_roteiro(arquivo="roteiro.md"):
    md = (AQUI / arquivo).read_text(encoding="utf-8")
    # Os marcadores precisam estar sozinhos na linha (a nota do topo também os cita).
    m = re.search(r"^<!-- texto -->[ \t]*$(.*?)^<!-- fim -->[ \t]*$", md, re.S | re.M)
    if not m:
        sys.exit(f"Não achei o texto entre <!-- texto --> e <!-- fim --> no {arquivo}.")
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

def cmd_contar(qual=""):
    if qual == "duelo":
        teste = json.loads((SAIDA / "duelo-gabarito.json").read_text(encoding="utf-8"))
        pasta = NOTAS / "duelo"
    else:
        js = (SAIDA / "gabarito.js").read_text(encoding="utf-8")
        teste = json.loads(js[js.index("{"):js.rindex("}") + 1])
        pasta = NOTAS
    arquivos = sorted(pasta.glob("notas-*.json"))
    if not arquivos:
        sys.exit(f"Nenhum notas-*.json em {pasta}.")
    fichas = []
    for a in arquivos:
        f = json.loads(a.read_text(encoding="utf-8"))
        if sorted(f.get("notas", {})) != sorted(teste["rotulos"]):
            print(f"Ignorado: {a.name} é de outro teste (vozes {', '.join(sorted(f.get('notas', {})))}).")
            continue
        fichas.append(f)
    if not fichas:
        sys.exit("Nenhuma ficha deste teste.")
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
    if aprovadas and qual == "duelo":
        print("Preferida no duelo (insumo para a decisão do usuário, D22): "
              + f"{aprovadas[0][1]} ({teste['gabarito'][aprovadas[0][1]]})")
    elif aprovadas:
        print("Vão para a rodada 2 (10 min + regeração no dia seguinte): "
              + ", ".join(f"{l[1]} ({teste['gabarito'][l[1]]})" for l in aprovadas[:2]))
    else:
        print("Nenhuma voz passou. Próximo passo: novas vozes da biblioteca ou novas descrições de Voice Design.")
    for f in fichas:
        for r in teste["rotulos"]:
            if f["notas"][r].get("comentario"):
                print(f"- {f['ouvinte']} sobre {r}: {f['notas'][r]['comentario']}")


# ---------------------------------------------------------------- rodada 2

LONGO = SAIDA / "longo"
TRECHO_MAX = 1500  # caracteres do trecho regerado em outro dia


def vozes_do_canal():
    vozes = [v for v in json.loads(VOZES.read_text(encoding="utf-8")) if v["origem"] == "voice design"]
    if len(vozes) != 2:
        sys.exit("Esperava 2 vozes de Voice Design em saida/vozes.json.")
    return vozes


def transcrever(arquivo):
    corpo, tipo = multipart({"model_id": "scribe_v2", "language_code": "por"},
                            {"file": (arquivo.name, arquivo.read_bytes(), "audio/mpeg")})
    return http("POST", f"{API}/v1/speech-to-text", {**chave(), "Content-Type": tipo}, corpo).get("text", "")


def palavras(t):
    return re.findall(r"\w+", t.lower())


def conferir_longo(texto, arquivo):
    """Compara o roteiro com a transcrição, em terços: começo, meio e fim. Queda no fim indica deriva."""
    import difflib
    ref, ouv = palavras(texto), palavras(transcrever(arquivo))
    partes = []
    for i in range(3):
        r = ref[i * len(ref) // 3:(i + 1) * len(ref) // 3]
        o = ouv[i * len(ouv) // 3:(i + 1) * len(ouv) // 3]
        partes.append(difflib.SequenceMatcher(None, r, o).ratio())
    return partes


def duracao(arquivo):
    sonda = Path(ffmpeg()).with_name("ffprobe.exe" if os.name == "nt" else "ffprobe")
    out = subprocess.run([str(sonda), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                          str(arquivo)], capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def trecho(texto):
    """Os primeiros parágrafos, até ~TRECHO_MAX caracteres."""
    saida = ""
    for par in texto.split("\n\n"):
        if len(saida) + len(par) > TRECHO_MAX and saida:
            break
        saida += par + "\n\n"
    return saida.strip()


def cmd_longo():
    carregar_chaves()
    texto = texto_do_roteiro("roteiro-10min.md")
    hoje = datetime.now().strftime("%Y-%m-%d")
    LONGO.mkdir(parents=True, exist_ok=True)
    for voz in vozes_do_canal():
        g = voz["genero"]
        completo = LONGO / f"{g}-completo.mp3"
        if not completo.exists():
            print(f"Gerando a narração longa ({len(texto)} caracteres) · {g}…")
            bruto = LONGO / f"{g}-completo-bruto.mp3"
            bruto.write_bytes(tts_eleven(texto, voz)[0])
            nivelar(bruto, completo)
            bruto.unlink()
            terços = conferir_longo(texto, completo)
            print(f"  {duracao(completo) / 60:.1f} min · palavras iguais ao roteiro, pela transcrição "
                  "(começo, meio, fim): " + ", ".join(f"{p:.1%}" for p in terços))
        dia = LONGO / f"{g}-trecho-{hoje}.mp3"
        if dia.exists():
            print(f"  Trecho de hoje já existe: {dia.name}")
            continue
        bruto = LONGO / f"{g}-trecho-bruto.mp3"
        bruto.write_bytes(tts_eleven(trecho(texto), voz)[0])
        nivelar(bruto, dia)
        bruto.unlink()
        trechos = sorted(LONGO.glob(f"{g}-trecho-*.mp3"))
        print(f"  Trecho do dia salvo: {dia.name} ({len(trechos)} dia(s) até agora)")
        if len(trechos) > 1:
            import hashlib
            md5 = {t.name: hashlib.md5(t.read_bytes()).hexdigest() for t in trechos[-2:]}
            igual = len(set(md5.values())) == 1
            print("  Comparado com o dia anterior: " + ("idêntico (seed fixa = saída determinística)"
                                                        if igual else "diferente: ouvir os dois trechos"))
    print(f"Arquivos em {LONGO}.")


def cmd_duelo():
    """Masculina x feminina (as 2 vozes do canal), com os áudios da rodada 1, para ouvintes de fora."""
    js = (SAIDA / "gabarito.js").read_text(encoding="utf-8")
    teste = json.loads(js[js.index("{"):js.rindex("}") + 1])
    do_canal = [r for r, d in teste["gabarito"].items() if "voice design" in d]
    if len(do_canal) != 2:
        sys.exit("Não achei as 2 vozes de Voice Design no gabarito da rodada 1.")
    random.shuffle(do_canal)
    rotulos = ["A", "B"]
    gabarito = {novo: teste["gabarito"][antigo] for novo, antigo in zip(rotulos, do_canal)}
    audios = {novo: "data:audio/mpeg;base64," + base64.b64encode((SAIDA / f"{antigo}.mp3").read_bytes()).decode()
              for novo, antigo in zip(rotulos, do_canal)}
    dados = {"rotulos": rotulos, "gabarito": None, "audios": audios,
             "gerado_em": datetime.now().isoformat(timespec="seconds")}
    (SAIDA / "duelo-gabarito.json").write_text(
        json.dumps({**dados, "audios": None, "gabarito": gabarito}, ensure_ascii=False, indent=2), encoding="utf-8")
    modelo = (AQUI / "teste-cego.html").read_text(encoding="utf-8")
    tag = '<script src="saida/gabarito.js"></script>'
    pagina = modelo.replace(tag, "<script>window.TESTE = " + json.dumps(dados, ensure_ascii=False) + ";</script>")
    (SAIDA / "duelo-ouvinte.html").write_text(pagina, encoding="utf-8")
    print(f"Pronto: mande saida/duelo-ouvinte.html. As notas voltam para {NOTAS / 'duelo'}.")


if __name__ == "__main__":
    comandos = {"vozes": cmd_vozes, "audios": cmd_audios, "contar": cmd_contar,
                "longo": cmd_longo, "duelo": cmd_duelo}
    if len(sys.argv) not in (2, 3) or sys.argv[1] not in comandos:
        sys.exit(__doc__)
    comandos[sys.argv[1]](*sys.argv[2:])
