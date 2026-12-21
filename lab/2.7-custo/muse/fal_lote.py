"""Gera o lote de teste do Muse Image 2 pela fal.ai (2.7, autorizado pelo usuário em 21/12/2026).

Lê o mesmo manifesto do gerar_lote.py (teste.json: cenas com id, prompt, size "LxA", n e references).
Sem referência usa meta/muse-image-2; com referência, meta/muse-image-2/edit (image_urls em data URL).
Fila da fal: envia, acompanha o status_url e baixa as imagens. Sem nova tentativa no envio, para não
cobrar duas vezes. A chave vem de lab/2.2-arte/.env (FAL_AI_API_KEY) e nunca é mostrada.
Preço publicado na página do modelo em 21/12/2026: US$ 0,01 por imagem gerada.

Uso: python fal_lote.py teste.json --out saida/fal [--dry-run] [--only id1,id2]
"""
import argparse
import base64
import json
import mimetypes
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ENV = AQUI.parents[1] / "2.2-arte" / ".env"
PRECO = 0.01
BASE = "https://queue.fal.run/"


def chave():
    for linha in ENV.read_text(encoding="utf-8").splitlines():
        linha = linha.strip()
        if linha.startswith("FAL_AI_API_KEY"):
            valor = linha[len("FAL_AI_API_KEY"):].lstrip(" =").strip().strip('"').strip("'")
            if valor:
                return valor
    raise SystemExit("FAL_AI_API_KEY não encontrada no .env (o valor não é mostrado).")


def http(url, key, dados=None):
    req = urllib.request.Request(url, data=None if dados is None else json.dumps(dados).encode(),
                                 headers={"Authorization": "Key " + key, "Content-Type": "application/json"},
                                 method="GET" if dados is None else "POST")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        corpo = e.read().decode("utf-8", "replace")[:500]
        raise RuntimeError(f"HTTP {e.code}: {corpo}") from None


def data_url(caminho):
    mime = mimetypes.guess_type(caminho.name)[0] or "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode(caminho.read_bytes()).decode()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("manifesto", type=Path)
    ap.add_argument("--out", type=Path, default=AQUI / "saida" / "fal")
    ap.add_argument("--only", default="")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    man = json.loads(a.manifesto.read_text(encoding="utf-8"))
    base_dir = a.manifesto.resolve().parent
    padrao = man.get("defaults", {})
    cenas = man["scenes"]
    if a.only:
        quero = set(a.only.split(","))
        cenas = [c for c in cenas if c["id"] in quero]

    total = sum(c.get("n", padrao.get("n", 1)) for c in cenas)
    print(f"{len(cenas)} cena(s), {total} imagem(ns) ≈ US$ {total * PRECO:.2f}")
    for c in cenas:
        refs = c.get("references", padrao.get("references", []))
        print(f"  {c['id']:<16} {c.get('size', padrao.get('size'))}  n={c.get('n', 1)}  refs={len(refs)}")
    if a.dry_run:
        print("Dry-run: nada enviado.")
        return 0

    key = chave()
    a.out.mkdir(parents=True, exist_ok=True)
    relatorio = []
    for c in cenas:
        n = c.get("n", padrao.get("n", 1))
        refs = c.get("references", padrao.get("references", []))
        w, h = (int(x) for x in c.get("size", padrao.get("size", "1080x1920")).split("x"))
        corpo = {"prompt": c["prompt"], "num_images": n, "image_size": {"width": w, "height": h},
                 "output_format": c.get("output_format", padrao.get("output_format", "png"))}
        modelo = "meta/muse-image-2"
        if refs:
            modelo += "/edit"
            corpo["image_urls"] = [data_url((base_dir / r).resolve()) for r in refs]
        t0 = time.monotonic()
        item = {"id": c["id"], "modelo": modelo, "pedidas": n, "recebidas": 0, "arquivos": [], "erro": None}
        try:
            fila = http(BASE + modelo, key, corpo)  # um envio só, sem repetir
            limite = time.monotonic() + 600  # no máximo 10 min por cena
            while True:
                st = http(fila["status_url"], key)
                if st.get("status") == "COMPLETED":
                    break
                if time.monotonic() > limite:
                    raise RuntimeError("tempo esgotado esperando a fila (10 min); request_id " + str(fila.get("request_id")))
                time.sleep(2)
            res = http(fila["response_url"], key)
            for i, img in enumerate(res.get("images", []), start=1):
                ext = (img.get("content_type") or "image/png").split("/")[-1].replace("jpeg", "jpg")
                destino = a.out / f"{c['id']}__v{i:02d}.{ext}"
                with urllib.request.urlopen(img["url"], timeout=120) as r:
                    destino.write_bytes(r.read())
                item["arquivos"].append({"arquivo": destino.name, "largura": img.get("width"), "altura": img.get("height")})
                item["recebidas"] += 1
        except Exception as e:  # registra e segue para a próxima cena
            item["erro"] = str(e)[:500]
        item["segundos"] = round(time.monotonic() - t0, 1)
        item["custo_usd"] = round(item["recebidas"] * PRECO, 2)
        relatorio.append(item)
        print(f"[{'OK' if not item['erro'] else 'ERRO'}] {c['id']}: {item['recebidas']}/{n}, "
              f"{item['segundos']} s, US$ {item['custo_usd']:.2f}" + (f" — {item['erro']}" if item["erro"] else ""))
        if item["erro"] and ("40" in item["erro"][:8]):
            print("Erro de conta ou de pedido: parando o lote para não insistir.")
            break
    (a.out / "relatorio.json").write_text(json.dumps(relatorio, ensure_ascii=False, indent=1), encoding="utf-8")
    gasto = sum(i["custo_usd"] for i in relatorio)
    print(f"Total: {sum(i['recebidas'] for i in relatorio)} imagem(ns), US$ {gasto:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
