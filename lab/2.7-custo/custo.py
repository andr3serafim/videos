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
PIXVERSE_720P_S = 16 / 225  # V7: 16 créditos/s em 720p, 225 créditos = US$ 1
ELEVEN_API = [  # (plano, US$/mês, caracteres do Eleven v4 por mês pela API)
    ("Starter", 6, 75_000),
    ("Creator", 22, 275_000),
    ("Pro", 99, 1_238_000),
    ("Scale", 299, 3_738_000),
]
ELEVEN_PAYG_1K = 0.08  # US$ por 1.000 caracteres do v4, em créditos pré-pagos
CONTA_ATUAL = ("Starter (conta do usuário)", 6, 40_000)  # limite lido na API da conta; não estende

# ---------- Premissas (est) ----------
LONGO = {"min": 10, "imagens": 80, "caracteres": 9_000, "clipes": 2, "clipe_s": 5}
SHORT = {"min": 1.25, "imagens": 20, "caracteres": 1_100, "clipes": 1, "clipe_s": 5}
REFAZ = {"imagem": 1.75, "voz": 1.5, "clipe": 2.5}  # multiplicadores de refação (op, da pesquisa)
RENDER_S_POR_MIN = 538 / 7.9  # medido na 2.5 (RTX 2060): 68 s de render por minuto de vídeo
SEMANAS_MES = 52 / 12
CENARIOS = {  # vídeos por mês
    "Ritmo inicial da D12 (3,5 longos/semana + 2 Shorts/dia)": (3.5 * SEMANAS_MES, 2 * 365 / 12),
    "Escala da D12 (1 longo/dia + 2 Shorts/dia)": (365 / 12, 2 * 365 / 12),
    "Pilotos da fase 3 (5 longos)": (5, 0),
}


def custo_video(v, preco_img):
    img = v["imagens"] * REFAZ["imagem"] * preco_img
    clipe = v["clipes"] * v["clipe_s"] * REFAZ["clipe"] * PIXVERSE_720P_S
    car = v["caracteres"] * REFAZ["voz"]
    return img, clipe, car


def plano_eleven(caracteres):
    """Plano mais barato para o volume: mensalidade + créditos pré-pagos para o que passar do limite."""
    opcoes = []
    for nome, preco, limite in ELEVEN_API:
        extra = max(0, caracteres - limite) / 1000 * ELEVEN_PAYG_1K
        opcoes.append((preco + extra, nome + (f" + pré-pago US$ {extra:.0f}" if extra else ""), limite))
    total, nome, limite = min(opcoes)
    return nome, round(total), limite


def tabelas():
    linhas = []
    add = linhas.append
    add("### Por vídeo (só o que varia por vídeo; a narração entra no plano mensal)\n")
    add("| Imagem 2K | Longo: imagens | Longo: clipes | Short: imagens | Short: clipe |")
    add("|---|---|---|---|---|")
    for nome, p in IMAGEM_2K.items():
        li, lc, _ = custo_video(LONGO, p)
        si, sc, _ = custo_video(SHORT, p)
        add(f"| {nome} | {li:.2f} | {lc:.2f} | {si:.2f} | {sc:.2f} |")
    _, _, lcar = custo_video(LONGO, 0)
    _, _, scar = custo_video(SHORT, 0)
    add(f"\nNarração com refação: {lcar:,.0f} caracteres por longo e {scar:,.0f} por Short "
        f"(a {ELEVEN_PAYG_1K} US$/1.000 em pré-pago: {lcar / 1000 * ELEVEN_PAYG_1K:.2f} e {scar / 1000 * ELEVEN_PAYG_1K:.2f}).")
    add("Trilhas, efeitos, som-marca, legendas e montagem: US$ 0 (no PC do usuário).\n")

    add("### Por mês\n")
    add("| Cenário | Longos | Shorts | Caracteres | Plano ElevenLabs (API) | Imagens (lote) | Clipes | **Total/mês** | Total com imagem padrão |")
    add("|---|---|---|---|---|---|---|---|---|")
    p_lote = IMAGEM_2K["Nano Banana 3, lote (Batch)"]
    p_pad = IMAGEM_2K["Nano Banana 3, padrão"]
    for nome, (nl, ns) in CENARIOS.items():
        li, lc, lcar = custo_video(LONGO, p_lote)
        si, sc, scar = custo_video(SHORT, p_lote)
        car = nl * lcar + ns * scar
        plano, preco, limite = plano_eleven(car)
        img = nl * li + ns * si
        clip = nl * lc + ns * sc
        tot = preco + img + clip
        img_pad = nl * custo_video(LONGO, p_pad)[0] + ns * custo_video(SHORT, p_pad)[0]
        add(f"| {nome} | {nl:.0f} | {ns:.0f} | {car:,.0f} | {plano} (US$ {preco}; inclui {limite:,}) | "
            f"{img:.0f} | {clip:.0f} | **{tot:.0f}** | {preco + img_pad + clip:.0f} |")
    add(f"\nConta atual do usuário: {CONTA_ATUAL[0]}, {CONTA_ATUAL[2]:,} caracteres por mês pela API, sem extensão.\n")

    add("### Tempo de máquina por vídeo (medido ou estimado)\n")
    add("| Etapa | Longo (10 min) | Short (75 s) |")
    add("|---|---|---|")
    add(f"| Render no Remotion (medido na 2.5) | {LONGO['min'] * RENDER_S_POR_MIN / 60:.0f} min | "
        f"{SHORT['min'] * RENDER_S_POR_MIN / 60:.1f} min |")
    add("| Trilha e efeitos no Stable Audio (medido na 2.6) | ~1 min (carga do modelo) + segundos | idem |")
    add("| Som-marca por código (medido) | ~1 s | ~1 s |")
    add("| Imagens em lote (Batch) | até a fila do lote terminar (prazo do Google a confirmar) | idem |")
    add("| Narração e clipes | minutos, sem medição | minutos |")
    return "\n".join(linhas)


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
