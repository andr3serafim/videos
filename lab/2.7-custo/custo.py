"""2.7: custo e tempo por vídeo e por mês, com os preços oficiais verificados em 20/12/2026 (US$).

Só biblioteca padrão. Uso: python custo.py  ->  imprime as tabelas em Markdown e grava saida/custo.html
As premissas ficam todas aqui em cima, para mudar e rodar de novo.
"""
from pathlib import Path

# ---------- Preços oficiais (verificados em 20/12/2026; fontes em docs/pesquisa/ferramentas-video.md) ----------
IMAGEM_2K = {  # US$ por imagem no tier 2K (cobre 1920x1080 e 1080x1920)
    "Nano Banana 3, lote (Batch)": 0.0252,
    "Nano Banana 3, padrão": 0.0504,
    "FLUX 3.1 Fast": 0.04,  # preço de lista; 0,03 com 25% de desconto até 31/12/2026
    "FLUX 3.1 Quality": 0.06,
}
PIXVERSE_720P_S = 16 / 225  # V7: 16 créditos/s em 720p, 225 créditos = US$ 1 (só referência de preço:
#                             a licença da API da PixVerse ainda se contradiz, D39)
ELEVEN_PAYG_1K = 0.08  # US$ por 1.000 caracteres do v4, em créditos pré-pagos
# As páginas não dizem se a assinatura dá o limite da página de API ou os créditos da página do aplicativo,
# então a conta mostra as duas leituras. (plano, US$/mês, caracteres por mês, aceita pré-pago?)
ELEVEN = {
    "leitura API": [("Starter", 6, 75_000, True), ("Creator", 22, 275_000, True),
                    ("Pro", 99, 1_238_000, True), ("Scale", 299, 3_738_000, True)],
    "leitura aplicativo": [("Starter", 6, 30_000, False), ("Creator", 22, 121_000, True),
                           ("Pro", 99, 600_000, True), ("Scale", 299, 1_800_000, True)],
}
CONTA_ATUAL = 40_000  # limite da conta do usuário lido na API em 20/12/2026 (Starter, não estende)

# ---------- Premissas (est) ----------
LONGO = {"min": 10, "imagens": 80, "caracteres": 9_000, "clipes": 2, "clipe_s": 5}
SHORT = {"min": 1.25, "imagens": 20, "caracteres": 1_100, "clipes": 1, "clipe_s": 5}
SHORT_REAPROVEITA = {"min": 1.25, "imagens": 0, "caracteres": 1_100, "clipes": 0, "clipe_s": 5}
REFAZ = {"imagem": 1.75, "voz": 1.5, "clipe": 2.5}  # multiplicadores de refação (op, da pesquisa)
RENDER_S_POR_MIN = 538 / 7.9  # medido na 2.5 (RTX 2060): 68 s de render por minuto de vídeo
SEMANAS_MES = 52 / 12
BRL_POR_USD = 5.5  # câmbio de trabalho com IOF 3,5% e spread; dólar perto de R$ 5,0 em out/2026 (estimativa)
SO_SHORTS = [  # (nome, imagens por Short, refação das imagens, clipes por Short, refação da voz)
    ("Modelo atual (20 imagens, 1 clipe)", 20, 1.75, 1, 1.5),
    ("Sem clipe gerado", 20, 1.75, 0, 1.5),
    ("Sem clipe, refação menor", 20, 1.5, 0, 1.2),
    ("Enxuto: 15 imagens, sem clipe, refação menor", 15, 1.5, 0, 1.2),
    ("Enxuto + 1 clipe a cada 3 Shorts", 15, 1.5, 1 / 3, 1.2),
]
INI = (3.5 * SEMANAS_MES, 2 * 365 / 12)
CENARIOS = [  # (nome, longos/mês, Shorts/mês, modelo de Short)
    ("Ritmo inicial da D12 (3,5 longos/semana + 2 Shorts/dia), Shorts com imagens próprias", *INI, SHORT),
    ("Ritmo inicial da D12, Shorts reaproveitando imagens e clipes dos longos", *INI, SHORT_REAPROVEITA),
    ("Escala da D12 (1 longo/dia + 2 Shorts/dia), Shorts com imagens próprias", 365 / 12, 2 * 365 / 12, SHORT),
    ("Pilotos da fase 3 (5 longos)", 5, 0, SHORT),
]


def br(x, casas=0):
    """Número no formato brasileiro: 305.125 e 3,53."""
    t = f"{x:,.{casas}f}"
    return t.replace(",", "§").replace(".", ",").replace("§", ".")


def custo_video(v, preco_img):
    img = v["imagens"] * REFAZ["imagem"] * preco_img
    clipe = v["clipes"] * v["clipe_s"] * REFAZ["clipe"] * PIXVERSE_720P_S
    car = v["caracteres"] * REFAZ["voz"]
    return img, clipe, car


def plano_eleven(caracteres, leitura):
    """Plano mais barato para o volume: mensalidade + pré-pago para o que passar do limite (se o plano aceita)."""
    opcoes = []
    for nome, preco, limite, aceita in ELEVEN[leitura]:
        falta = max(0, caracteres - limite)
        if falta and not aceita:
            continue
        extra = falta / 1000 * ELEVEN_PAYG_1K
        opcoes.append((preco + extra, nome + (f" + pré-pago {br(extra)}" if extra else "")))
    return min(opcoes)


def tabelas():
    linhas = []
    add = linhas.append
    add("### Por vídeo, em US$ (a narração entra no plano mensal)\n")
    add("| Imagem 2K | Longo: imagens | Longo: clipes | Short: imagens | Short: clipe |")
    add("|---|---|---|---|---|")
    for nome, p in IMAGEM_2K.items():
        li, lc, _ = custo_video(LONGO, p)
        si, sc, _ = custo_video(SHORT, p)
        add(f"| {nome} | {br(li, 2)} | {br(lc, 2)} | {br(si, 2)} | {br(sc, 2)} |")
    _, _, lcar = custo_video(LONGO, 0)
    _, _, scar = custo_video(SHORT, 0)
    add(f"\nNarração com refação: {br(lcar)} caracteres por longo e {br(scar)} por Short "
        f"(no pré-pago a US$ 0,08 por 1.000: {br(lcar / 1000 * ELEVEN_PAYG_1K, 2)} e {br(scar / 1000 * ELEVEN_PAYG_1K, 2)}).")
    add("Clipes: preço da API da PixVerse V7 em 720p, só como referência, porque a licença da API ainda se contradiz.")
    add("Trilhas, efeitos, som-marca, legendas e montagem: US$ 0 (no PC do usuário).")
    add("Não incluído: o custo do Claude no OpenBot (pesquisa, roteiro, checagem), que depende de assinatura ou API.\n")

    add("### Por mês, em US$ (imagens do Nano Banana 3 em lote)\n")
    add("| Cenário | Longos | Shorts | Caracteres | ElevenLabs, leitura API | ElevenLabs, leitura aplicativo | Imagens | Clipes | Total/mês |")
    add("|---|---|---|---|---|---|---|---|---|")
    p_lote = IMAGEM_2K["Nano Banana 3, lote (Batch)"]
    for nome, nl, ns, short in CENARIOS:
        li, lc, lcar = custo_video(LONGO, p_lote)
        si, sc, scar = custo_video(short, p_lote)
        car = nl * lcar + ns * scar
        ea, na = plano_eleven(car, "leitura API")
        ep, np_ = plano_eleven(car, "leitura aplicativo")
        img = nl * li + ns * si
        clip = nl * lc + ns * sc
        lo, hi = img + clip + min(ea, ep), img + clip + max(ea, ep)
        add(f"| {nome} | {br(nl)} | {br(ns)} | {br(car)} | {na}: {br(ea)} | {np_}: {br(ep)} | {br(img)} | "
            f"{br(clip)} | **{br(lo)} a {br(hi)}** |")
    pil = 5 * custo_video(LONGO, 0)[2]
    add(f"\nConta atual do usuário: Starter com {br(CONTA_ATUAL)} caracteres por mês pela API, sem extensão. "
        f"Os 5 pilotos pedem cerca de {br(pil)} caracteres: **não cabem num ciclo**; ou sobe de plano, ou os pilotos "
        f"se espalham por dois ciclos.")
    lt = custo_video(LONGO, p_lote)
    add(f"Um vídeo longo sai por cerca de US$ {br(lt[0] + lt[1] + lt[2] / 1000 * ELEVEN_PAYG_1K, 2)} "
        f"(imagens em lote, clipes e narração no pré-pago), dentro dos US$ 2 a 11 da D30. "
        "Valores em US$; o cartão soma IOF e spread.\n")

    add("### Tempo de máquina por vídeo (medido ou estimado)\n")
    add("| Etapa | Longo (10 min) | Short (75 s) |")
    add("|---|---|---|")
    add(f"| Render no Remotion (medido na 2.5) | {br(LONGO['min'] * RENDER_S_POR_MIN / 60)} min | "
        f"{br(SHORT['min'] * RENDER_S_POR_MIN / 60, 1)} min |")
    add("| Trilha e efeitos no Stable Audio (medido na 2.6) | ~1 min (carga do modelo) + segundos | idem |")
    add("| Som-marca por código (medido) | ~1 s | ~1 s |")
    add("| Imagens em lote (Batch) | até 24 h (alvo do Google; em geral bem menos); expira sem resultado após 48 h | idem |")
    add("| Narração e clipes | minutos, sem medição | minutos |")

    # Início só com Shorts dentro do teto do usuário (D54), 21/12/2026
    add("\n### Início só com Shorts, 30 por mês (1 por dia), em US$ e R$\n")
    add(f"Câmbio de trabalho: R$ {br(BRL_POR_USD, 2)} por US$, já com IOF de 3,5% e spread (estimativa; a fatura mostra o real). "
        "Imagens em 2K, que é o nível que cobre o Full HD (o 1K fica abaixo). Teto do usuário: R$ 150 por mês (D54).\n")
    add("| Cenário | Imagens/Short | Refação img | Clipe | Caracteres/mês | Imagens | Clipes | Voz | Total US$ | Total R$ |")
    add("|---|---|---|---|---|---|---|---|---|---|")
    p_lote = IMAGEM_2K["Nano Banana 3, lote (Batch)"]
    clipe = 5 * REFAZ["clipe"] * PIXVERSE_720P_S
    for nome, imgs, rimg, clipes, rvoz in SO_SHORTS:
        img = 30 * imgs * rimg * p_lote
        cl = 30 * clipes * clipe
        car = 30 * SHORT["caracteres"] * rvoz
        voz = 6 if car <= CONTA_ATUAL else 22  # Starter atual, ou Creator
        tot = img + cl + voz
        add(f"| {nome} | {imgs} | {br(rimg, 2)}× | {br(clipes, 2)} | {br(car)} | {br(img, 2)} | {br(cl, 2)} | {voz} | "
            f"{br(tot, 2)} | **{br(tot * BRL_POR_USD)}** |")
    add("\nVoz: US$ 6 se couber nos 40 mil caracteres do Starter atual (preço de lista, a confirmar na conta); senão, Creator (US$ 22). "
        "Fora da conta: o custo do Claude no OpenBot.")

    # Ritmo inicial pedido pelo usuário em 21/12/2026: 1 Short por dia + 1 longo por semana, imagens no Muse (fal)
    add("\n### Ritmo inicial novo: 1 Short por dia + 1 longo por semana, imagens no Muse Image 2 (fal), em US$ e R$\n")
    add(f"Por mês: {br(SHORTS_MES, 1)} Shorts e {br(LONGOS_MES, 1)} longos. Muse a US$ {br(MUSE, 2)} por imagem (fal, 21/12/2026). "
        "Shorts enxutos (15 imagens, 1.100 caracteres, refação de voz 1,2×); longos de 80 imagens e 9 mil caracteres "
        "(refação de voz 1,5×). Teto do usuário: R$ 150 por mês (D54).\n")
    add("| Cenário | Imagens | Clipes | Caracteres/mês | Voz | Total US$ | Total R$ |")
    add("|---|---|---|---|---|---|---|")
    for nome, clipes_longo, short_imgs, rimg_longo in RITMO_NOVO:
        img = LONGOS_MES * LONGO["imagens"] * rimg_longo * MUSE + SHORTS_MES * short_imgs * 1.5 * MUSE
        cl = LONGOS_MES * clipes_longo * 5 * REFAZ["clipe"] * PIXVERSE_720P_S
        car = LONGOS_MES * LONGO["caracteres"] * REFAZ["voz"] + SHORTS_MES * SHORT["caracteres"] * 1.2
        voz = 6 if car <= CONTA_ATUAL else 22
        tot = img + cl + voz
        add(f"| {nome} | {br(img, 2)} | {br(cl, 2)} | {br(car)} | {voz} | {br(tot, 2)} | **{br(tot * BRL_POR_USD)}** |")
    add("\nVoz: um longo por semana sozinho já pede cerca de 58 mil caracteres por mês, acima dos 40 mil do Starter atual; "
        "o Creator (US$ 22) cobre nas duas leituras. Clipes: preço da PixVerse só como referência (licença da API em aberto, D39). "
        "Fora da conta: o Claude (assinatura, D55).")

    # Primeira semana (decisão do usuário, 21/12/2026): 7 Shorts + 1 longo, tudo com material completo
    li, lc, lcar = custo_video(LONGO, MUSE)
    si, sc, scar = custo_video(SHORT, MUSE)
    img, cl, car = li + 7 * si, lc + 7 * sc, lcar + 7 * scar
    voz = 6 if car <= CONTA_ATUAL else 22
    add("\n### Primeira semana: 7 Shorts + 1 longo, material completo (imagens próprias e clipes), Muse na fal\n")
    add("| Imagens | Clipes (ref. PixVerse) | Caracteres | Voz (mensalidade) | Total US$ | Total R$ |")
    add("|---|---|---|---|---|---|")
    add(f"| {br(img, 2)} | {br(cl, 2)} | {br(car)} | {voz} | {br(img + cl + voz, 2)} | **{br((img + cl + voz) * BRL_POR_USD)}** |")
    add(f"\nPremissas do modelo completo: longo com {LONGO['imagens']} imagens e {LONGO['clipes']} clipes de 5 s; Short com "
        f"{SHORT['imagens']} imagens e {SHORT['clipes']} clipe; refação de 1,75× nas imagens, 1,5× na voz e 2,5× nos clipes. "
        "A voz cabe no Starter atual. Os clipes ainda não têm fornecedor com licença confirmada (D39).")
    return "\n".join(linhas)


MUSE = 0.01  # Muse Image 2 na fal, US$ por imagem, preço fixo (MCP da fal, 21/12/2026)
SHORTS_MES = 365 / 12
LONGOS_MES = SEMANAS_MES
RITMO_NOVO = [  # (nome, clipes por longo, imagens próprias por Short, refação das imagens do longo)
    ("Completo: longo com 2 clipes, Shorts com imagens próprias", 2, 15, 1.75),
    ("Sem clipes, Shorts com imagens próprias", 0, 15, 1.75),
    ("Sem clipes, Shorts reaproveitando o longo (D53)", 0, 0, 1.75),
    ("Sem clipes, Shorts reaproveitando, refação 1,5× (medida no teste do Muse: 8 de 12)", 0, 0, 1.5),
    ("Sem clipes, Shorts reaproveitando, refação 1,3× (palpite, medir nos pilotos)", 0, 0, 1.3),
]


if __name__ == "__main__":
    md = tabelas()
    print(md)
    saida = Path(__file__).resolve().parent / "saida"
    saida.mkdir(exist_ok=True)
    import html
    corpo = []
    for l in md.splitlines():
        if l.startswith("### "):
            corpo.append(f"<h2>{html.escape(l[4:])}</h2>")
        elif l.startswith("|---"):
            continue
        elif l.startswith("|"):
            cel = [c.strip() for c in l.strip("|").split("|")]
            tag = "th" if not corpo or not corpo[-1].startswith("<tr") and not corpo[-1].startswith("<table") else "td"
            if not corpo[-1].startswith(("<tr", "<table")):
                corpo.append("<table>")
                tag = "th"
            corpo.append("<tr>" + "".join(f"<{tag}>{html.escape(c).replace('**', '')}</{tag}>" for c in cel) + "</tr>")
        else:
            if corpo and corpo[-1].startswith("<tr"):
                corpo.append("</table>")
            if l.strip():
                corpo.append(f"<p>{html.escape(l)}</p>")
    if corpo[-1].startswith("<tr"):
        corpo.append("</table>")
    (saida / "custo.html").write_text(
        "<!DOCTYPE html><html lang='pt-BR'><meta charset='utf-8'><title>2.7 · Custo e tempo</title>"
        "<style>body{font:15px/1.45 system-ui;background:#f2ece0;color:#1c1f26;max-width:1100px;margin:32px auto;"
        "padding:0 20px}table{border-collapse:collapse;background:#fff;margin:8px 0 16px}td,th{border:1px solid "
        "#d8cfbd;padding:6px 10px;text-align:left}th{background:#1c1f26;color:#f2ece0}</style>"
        "<h1>2.7 · Custo e tempo por vídeo (US$, preços oficiais de 20/12/2026)</h1>" + "".join(corpo) + "</html>",
        encoding="utf-8")
