#!/usr/bin/env python3
"""
Geração de imagens em lote com Muse Image 2.0 (Meta Model API).

Sem dependências externas: só Python 3.10+ e a biblioteca padrão.

Exemplos:
    python gerar_lote.py cenas.json --dry-run
    python gerar_lote.py cenas.json --only cena-01
    python gerar_lote.py cenas.json --out public/cenas --concurrency 3

A chave nunca vai no código nem no manifesto. Defina MODEL_API_KEY no
ambiente da sua máquina antes de rodar sem --dry-run.
"""

from __future__ import annotations

import argparse
import base64
import binascii
import concurrent.futures
import csv
import json
import mimetypes
import os
import random
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

DEFAULT_BASE_URL = "https://api.meta.ai/v1"
DEFAULT_MODEL = "muse-image-2.0"
PRICE_PER_IMAGE_USD = 0.01  # preço publicado em 2026-12-21; confira no dev.meta.ai
MIN_PIXELS = 262_144
MAX_PIXELS = 4_608_000
VALID_FORMATS = {"webp", "png", "jpeg"}
ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]*$")
SIZE_RE = re.compile(r"^(\d+)x(\d+)$")


class ConfigError(Exception):
    """Erro de manifesto/configuração: nada é enviado à API."""


class ApiError(Exception):
    def __init__(self, status: int | None, code: str, message: str, retry_after: float | None = None):
        super().__init__(message)
        self.status = status
        self.code = code
        self.message = message
        self.retry_after = retry_after

    @property
    def retryable(self) -> bool:
        return self.status is None or self.status in {408, 409, 429} or self.status >= 500


@dataclass
class Scene:
    scene_id: str
    prompt: str
    n: int
    size: str
    output_format: str
    references: list[Any] = field(default_factory=list)
    extra_body: dict[str, Any] = field(default_factory=dict)
    enabled: bool = True


@dataclass
class Job:
    scene: Scene
    slots: list[int]  # índices (1-based) das variantes que faltam gerar
    out_dir: Path

    @property
    def requested(self) -> int:
        return len(self.slots)

    def output_path(self, slot: int) -> Path:
        ext = "jpg" if self.scene.output_format == "jpeg" else self.scene.output_format
        return self.out_dir / f"{self.scene.scene_id}__v{slot:02d}.{ext}"


# --------------------------------------------------------------------------- #
# Manifesto
# --------------------------------------------------------------------------- #

def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ConfigError(message)


def validate_size(size: str, where: str) -> None:
    match = SIZE_RE.match(size or "")
    _require(match is not None, f"{where}: size deve ser 'LARGURAxALTURA' em pixels, ex. '1080x1920' (veio {size!r}).")
    width, height = int(match.group(1)), int(match.group(2))
    pixels = width * height
    _require(
        MIN_PIXELS <= pixels <= MAX_PIXELS,
        f"{where}: {size} tem {pixels:,} pixels; o limite é {MIN_PIXELS:,} a {MAX_PIXELS:,}.",
    )
    ratio = width / height
    _require(0.25 <= ratio <= 4.0, f"{where}: proporção de {size} fora do intervalo 1:4 a 4:1.")


def _join_prompt(prefix: str, prompt: str, suffix: str) -> str:
    parts = [p.strip() for p in (prefix, prompt, suffix) if p and p.strip()]
    return "\n\n".join(parts)


def load_manifest(path: Path) -> list[Scene]:
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ConfigError(f"Manifesto não encontrado: {path}")
    except json.JSONDecodeError as exc:
        raise ConfigError(f"JSON inválido em {path}: linha {exc.lineno}, coluna {exc.colno}: {exc.msg}")

    if isinstance(raw, list):
        defaults: dict[str, Any] = {}
        raw_scenes = raw
    elif isinstance(raw, dict):
        defaults = raw.get("defaults") or {}
        raw_scenes = raw.get("scenes")
        _require(isinstance(raw_scenes, list), "O manifesto precisa de uma lista 'scenes'.")
    else:
        raise ConfigError("O manifesto deve ser um objeto {defaults, scenes} ou uma lista de cenas.")

    _require(isinstance(defaults, dict), "'defaults' deve ser um objeto.")
    _require(len(raw_scenes) > 0, "Nenhuma cena no manifesto.")

    scenes: list[Scene] = []
    seen_ids: set[str] = set()
    for index, item in enumerate(raw_scenes, start=1):
        where = f"cena #{index}"
        _require(isinstance(item, dict), f"{where}: cada cena deve ser um objeto.")
        scene_id = str(item.get("id") or "").strip()
        _require(bool(ID_RE.match(scene_id)), f"{where}: 'id' inválido ({scene_id!r}); use letras, números, '-' e '_'.")
        _require(scene_id not in seen_ids, f"id duplicado: {scene_id!r}.")
        seen_ids.add(scene_id)
        where = f"cena {scene_id!r}"

        prompt = str(item.get("prompt") or "").strip()
        _require(bool(prompt), f"{where}: 'prompt' vazio.")
        full_prompt = _join_prompt(
            str(item.get("style_prefix", defaults.get("style_prefix", "")) or ""),
            prompt,
            str(item.get("style_suffix", defaults.get("style_suffix", "")) or ""),
        )

        n = item.get("n", defaults.get("n", 1))
        _require(isinstance(n, int) and not isinstance(n, bool) and 1 <= n <= 10,
                 f"{where}: 'n' deve ser inteiro de 1 a 10 (veio {n!r}).")

        size = str(item.get("size", defaults.get("size", "1080x1920")))
        validate_size(size, where)

        output_format = str(item.get("output_format", defaults.get("output_format", "webp"))).lower()
        _require(output_format in VALID_FORMATS,
                 f"{where}: output_format deve ser webp, png ou jpeg (veio {output_format!r}).")

        references = item.get("references", defaults.get("references", [])) or []
        _require(isinstance(references, list), f"{where}: 'references' deve ser uma lista.")
        _require(len(references) <= 10, f"{where}: no máximo 10 imagens de referência (veio {len(references)}).")

        extra_body = {**(defaults.get("extra_body") or {}), **(item.get("extra_body") or {})}
        _require(isinstance(extra_body, dict), f"{where}: 'extra_body' deve ser um objeto.")
        reserved = {"model", "prompt", "n", "size", "output_format", "response_format", "image", "images"}
        clash = reserved & set(extra_body)
        _require(not clash, f"{where}: extra_body não pode sobrescrever {sorted(clash)}.")

        scenes.append(Scene(
            scene_id=scene_id,
            prompt=full_prompt,
            n=n,
            size=size,
            output_format=output_format,
            references=list(references),
            extra_body=dict(extra_body),
            enabled=bool(item.get("enabled", True)),
        ))
    return scenes


def resolve_reference(ref: Any, manifest_dir: Path, where: str) -> dict[str, Any]:
    """Converte uma referência do manifesto no formato JSON do /images/edits."""
    if isinstance(ref, dict):
        if ref.get("file_id"):
            return {"file_id": str(ref["file_id"])}
        if ref.get("image_url"):
            return {"image_url": str(ref["image_url"])}
        raise ConfigError(f"{where}: referência-objeto precisa de 'file_id' ou 'image_url'.")
    if not isinstance(ref, str) or not ref.strip():
        raise ConfigError(f"{where}: referência inválida: {ref!r}.")
    ref = ref.strip()
    if ref.startswith("file:"):
        return {"file_id": ref.removeprefix("file:")}
    if ref.startswith(("https://", "http://", "data:")):
        return {"image_url": ref}

    local = (manifest_dir / ref).resolve()
    if not local.is_file():
        raise ConfigError(f"{where}: imagem de referência não encontrada: {local}")
    mime = mimetypes.guess_type(local.name)[0] or ""
    if not mime.startswith("image/"):
        raise ConfigError(f"{where}: {local.name} não parece imagem (mime {mime or 'desconhecido'}).")
    encoded = base64.b64encode(local.read_bytes()).decode("ascii")
    return {"image_url": f"data:{mime};base64,{encoded}"}


def build_jobs(scenes: list[Scene], out_dir: Path, force: bool) -> list[Job]:
    jobs: list[Job] = []
    for scene in scenes:
        probe = Job(scene=scene, slots=[], out_dir=out_dir)
        slots = [
            slot for slot in range(1, scene.n + 1)
            if force or not probe.output_path(slot).is_file() or probe.output_path(slot).stat().st_size == 0
        ]
        jobs.append(Job(scene=scene, slots=slots, out_dir=out_dir))
    return jobs


# --------------------------------------------------------------------------- #
# Cliente da API
# --------------------------------------------------------------------------- #

class ApiClient:
    def __init__(self, api_key: str, base_url: str = DEFAULT_BASE_URL, timeout: float = 240.0,
                 max_attempts: int = 4, sleep: Callable[[float], None] = time.sleep):
        parsed = urllib.parse.urlparse(base_url)
        if parsed.scheme != "https" and parsed.hostname not in {"localhost", "127.0.0.1"}:
            raise ConfigError(f"base_url deve ser https (veio {base_url!r}).")
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.max_attempts = max(1, max_attempts)
        self.sleep = sleep

    def post_json(self, path: str, payload: dict[str, Any]) -> dict[str, Any]:
        last_error: ApiError | None = None
        for attempt in range(1, self.max_attempts + 1):
            try:
                return self._request_once(path, payload)
            except ApiError as exc:
                last_error = exc
                if not exc.retryable or attempt == self.max_attempts:
                    raise
                delay = exc.retry_after if exc.retry_after is not None else min(30.0, 0.5 * (2 ** (attempt - 1)))
                delay = min(delay, 120.0) + random.uniform(0, 0.5)
                print(f"  tentativa {attempt} falhou ({exc.code or exc.status}); repetindo em {delay:.1f}s…",
                      file=sys.stderr)
                self.sleep(delay)
        assert last_error is not None
        raise last_error

    def _request_once(self, path: str, payload: dict[str, Any]) -> dict[str, Any]:
        request = urllib.request.Request(
            f"{self.base_url}{path}",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                body = response.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            code, message = _parse_error_body(body, exc.code)
            retry_after = _parse_retry_after(exc.headers.get("Retry-After") if exc.headers else None)
            raise ApiError(exc.code, code, message, retry_after) from None
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            raise ApiError(None, "network_error", f"Falha de rede: {exc}") from None

        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            raise ApiError(None, "invalid_response", "A API respondeu algo que não é JSON.") from None
        if not isinstance(data, dict):
            raise ApiError(None, "invalid_response", "Resposta da API em formato inesperado.")
        return data


def _parse_error_body(body: str, status: int) -> tuple[str, str]:
    try:
        parsed = json.loads(body)
    except json.JSONDecodeError:
        return "", (body.strip()[:300] or f"HTTP {status}")
    error = parsed.get("error") if isinstance(parsed, dict) else None
    if isinstance(error, dict):
        return str(error.get("code") or ""), str(error.get("message") or f"HTTP {status}")[:500]
    if isinstance(parsed, dict) and parsed.get("message"):
        return str(parsed.get("code") or ""), str(parsed["message"])[:500]
    return "", f"HTTP {status}: {body.strip()[:300]}"


def _parse_retry_after(value: str | None) -> float | None:
    if not value:
        return None
    try:
        return max(0.0, float(value))
    except ValueError:
        return None


# --------------------------------------------------------------------------- #
# Execução de uma cena
# --------------------------------------------------------------------------- #

MAGIC = {
    "webp": lambda b: b[:4] == b"RIFF" and b[8:12] == b"WEBP",
    "png": lambda b: b.startswith(b"\x89PNG\r\n\x1a\n"),
    "jpeg": lambda b: b.startswith(b"\xff\xd8\xff"),
}


def build_payload(job: Job, model: str, manifest_dir: Path,
                  safety_identifier: str | None = None) -> tuple[str, dict[str, Any]]:
    scene = job.scene
    payload: dict[str, Any] = {
        **scene.extra_body,
        "model": model,
        "prompt": scene.prompt,
        "n": job.requested,
        "size": scene.size,
        "output_format": scene.output_format,
        "response_format": "b64_json",
    }
    if safety_identifier:
        payload["safety_identifier"] = safety_identifier
    if scene.references:
        payload["images"] = [
            resolve_reference(ref, manifest_dir, f"cena {scene.scene_id!r} referência {i}")
            for i, ref in enumerate(scene.references, start=1)
        ]
        return "/images/edits", payload
    return "/images/generations", payload


def run_job(job: Job, client: ApiClient, model: str, manifest_dir: Path,
            safety_identifier: str | None = None) -> dict[str, Any]:
    scene = job.scene
    started = time.monotonic()
    result: dict[str, Any] = {
        "id": scene.scene_id,
        "requested": job.requested,
        "returned": 0,
        "files": [],
        "size": scene.size,
        "output_format": scene.output_format,
        "references": len(scene.references),
        "cost_usd": 0.0,
        "status": "skipped" if job.requested == 0 else "error",
        "error": None,
    }
    if job.requested == 0:
        result["duration_s"] = 0.0
        return result

    try:
        path, payload = build_payload(job, model, manifest_dir, safety_identifier)
        response = client.post_json(path, payload)
        items = response.get("data")
        if not isinstance(items, list) or not items:
            raise ApiError(None, "empty_response", "A API não retornou imagens em 'data'.")

        job.out_dir.mkdir(parents=True, exist_ok=True)
        for slot, item in zip(job.slots, items):
            encoded = item.get("b64_json") if isinstance(item, dict) else None
            if not encoded:
                raise ApiError(None, "missing_image", f"Item da resposta sem b64_json (slot {slot}).")
            try:
                blob = base64.b64decode(encoded, validate=True)
            except (binascii.Error, ValueError):
                raise ApiError(None, "invalid_base64", f"Imagem do slot {slot} veio com base64 inválido.") from None
            if not MAGIC[scene.output_format](blob):
                raise ApiError(None, "format_mismatch",
                               f"Bytes do slot {slot} não batem com o formato {scene.output_format}.")
            target = job.output_path(slot)
            tmp = target.with_suffix(target.suffix + ".part")
            tmp.write_bytes(blob)
            tmp.replace(target)  # escrita atômica: nunca deixa arquivo pela metade
            result["files"].append(str(target))
            result["returned"] += 1

        result["cost_usd"] = round(result["returned"] * PRICE_PER_IMAGE_USD, 4)
        result["status"] = "ok" if result["returned"] == job.requested else "partial"
        if result["status"] == "partial":
            result["error"] = f"Pediu {job.requested}, a API retornou {result['returned']}."
    except (ApiError, ConfigError) as exc:
        result["error"] = f"{getattr(exc, 'code', '')} {exc}".strip()
        result["cost_usd"] = round(result["returned"] * PRICE_PER_IMAGE_USD, 4)
    result["duration_s"] = round(time.monotonic() - started, 2)
    return result


# --------------------------------------------------------------------------- #
# Relatórios
# --------------------------------------------------------------------------- #

def write_reports(out_dir: Path, results: list[dict[str, Any]], meta: dict[str, Any]) -> tuple[Path, Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    report = {**meta, "results": results}
    json_path = out_dir / "relatorio.json"
    json_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    csv_path = out_dir / "resumo.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["id", "status", "requested", "returned", "size", "format",
                         "references", "cost_usd", "duration_s", "files", "error"])
        for r in results:
            writer.writerow([r["id"], r["status"], r["requested"], r["returned"], r["size"],
                             r["output_format"], r["references"], f"{r['cost_usd']:.2f}",
                             r.get("duration_s", ""), ";".join(r["files"]), r["error"] or ""])

    with (out_dir / "historico.jsonl").open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(report, ensure_ascii=False) + "\n")
    return json_path, csv_path


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #

def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Gera imagens em lote com Muse Image 2.0 a partir de um manifesto JSON de cenas.")
    parser.add_argument("manifest", type=Path, help="Arquivo JSON com {defaults, scenes} (veja cenas.exemplo.json).")
    parser.add_argument("--out", type=Path, default=None,
                        help="Pasta de saída (padrão: generated_images/<nome-do-manifesto>).")
    parser.add_argument("--model", default=DEFAULT_MODEL, help=f"Modelo (padrão: {DEFAULT_MODEL}).")
    parser.add_argument("--base-url", default=os.environ.get("META_MODEL_API_BASE_URL", DEFAULT_BASE_URL),
                        help=f"Base da API (padrão: {DEFAULT_BASE_URL}).")
    parser.add_argument("--concurrency", type=int, default=3,
                        help="Chamadas simultâneas, 1 a 10 (padrão: 3; suba com calma para não tomar 429).")
    parser.add_argument("--only", default="", help="Só estas cenas, separadas por vírgula. Ex.: --only cena-01,cena-03")
    parser.add_argument("--limit", type=int, default=0, help="Processa no máximo N cenas (0 = todas).")
    parser.add_argument("--force", action="store_true",
                        help="Regenera mesmo o que já existe (sem isso, retoma de onde parou).")
    parser.add_argument("--dry-run", action="store_true",
                        help="Valida o manifesto e mostra o plano/custo, sem chamar a API.")
    parser.add_argument("--yes", action="store_true", help="Não pede confirmação antes de gastar.")
    parser.add_argument("--timeout", type=float, default=240.0, help="Timeout por chamada, em segundos.")
    parser.add_argument("--max-attempts", type=int, default=4, help="Tentativas por chamada em erro transitório.")
    parser.add_argument("--safety-identifier", default=os.environ.get("MODEL_API_SAFETY_IDENTIFIER"),
                        help="ID estável do usuário final (só se o app gerar para terceiros).")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    manifest_path = args.manifest.resolve()
    out_dir = (args.out or Path("generated_images") / manifest_path.stem).resolve()

    try:
        if not 1 <= args.concurrency <= 10:
            raise ConfigError("--concurrency deve ficar entre 1 e 10.")
        scenes = [s for s in load_manifest(manifest_path) if s.enabled]
        if args.only:
            wanted = {part.strip() for part in args.only.split(",") if part.strip()}
            unknown = wanted - {s.scene_id for s in scenes}
            if unknown:
                raise ConfigError(f"Cenas não encontradas no manifesto: {sorted(unknown)}")
            scenes = [s for s in scenes if s.scene_id in wanted]
        if args.limit > 0:
            scenes = scenes[: args.limit]
        if not scenes:
            raise ConfigError("Nenhuma cena habilitada para processar.")

        # Valida as referências já no plano (falha antes de gastar qualquer centavo).
        for scene in scenes:
            for i, ref in enumerate(scene.references, start=1):
                resolve_reference(ref, manifest_path.parent, f"cena {scene.scene_id!r} referência {i}")
            if scene.references and "@Image" not in scene.prompt:
                print(f"AVISO: {scene.scene_id} tem referências, mas o prompt não cita @Image1, @Image2…",
                      file=sys.stderr)
    except ConfigError as exc:
        print(f"Erro de configuração: {exc}", file=sys.stderr)
        return 2

    jobs = build_jobs(scenes, out_dir, force=args.force)
    total_requested = sum(job.requested for job in jobs)
    estimated = total_requested * PRICE_PER_IMAGE_USD

    print(f"Manifesto : {manifest_path}")
    print(f"Saída     : {out_dir}")
    print(f"Modelo    : {args.model}")
    for job in jobs:
        state = "já existe, pulando" if job.requested == 0 else f"gerar {job.requested} de {job.scene.n}"
        refs = f", {len(job.scene.references)} ref(s)" if job.scene.references else ""
        print(f"  {job.scene.scene_id:<24} {job.scene.size:<12} {state}{refs}")
    print(f"Total a gerar: {total_requested} imagem(ns) ≈ US$ {estimated:.2f} "
          f"(a US$ {PRICE_PER_IMAGE_USD:.2f}/imagem retornada)")

    if args.dry_run:
        print("\nDry-run: nenhuma chamada feita, nada gasto.")
        return 0
    if total_requested == 0:
        print("\nNada a fazer: todas as variantes já existem. Use --force para regenerar.")
        return 0

    api_key = os.environ.get("MODEL_API_KEY", "").strip()
    if not api_key:
        print("\nErro: MODEL_API_KEY não definida no ambiente. Veja o README (nunca cole a chave no chat/código).",
              file=sys.stderr)
        return 2

    if not args.yes:
        if not sys.stdin.isatty():
            print("Erro: confirmação necessária. Rode no terminal ou passe --yes.", file=sys.stderr)
            return 2
        answer = input(f"\nGerar {total_requested} imagem(ns) por ≈ US$ {estimated:.2f}? [s/N] ").strip().lower()
        if answer not in {"s", "sim", "y", "yes"}:
            print("Cancelado, nada gasto.")
            return 0

    try:
        client = ApiClient(api_key, base_url=args.base_url, timeout=args.timeout,
                           max_attempts=args.max_attempts)
    except ConfigError as exc:
        print(f"Erro de configuração: {exc}", file=sys.stderr)
        return 2

    pending = [job for job in jobs if job.requested > 0]
    results_by_id: dict[str, dict[str, Any]] = {
        job.scene.scene_id: run_job(job, client, args.model, manifest_path.parent, args.safety_identifier)
        for job in jobs if job.requested == 0
    }
    print()
    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.concurrency) as pool:
            futures = {
                pool.submit(run_job, job, client, args.model, manifest_path.parent, args.safety_identifier): job
                for job in pending
            }
            for future in concurrent.futures.as_completed(futures):
                job = futures[future]
                result = future.result()
                results_by_id[job.scene.scene_id] = result
                mark = {"ok": "OK  ", "partial": "PARCIAL", "error": "ERRO"}.get(result["status"], result["status"])
                detail = f"{result['returned']}/{result['requested']} imagem(ns), US$ {result['cost_usd']:.2f}, {result['duration_s']}s"
                if result["error"]:
                    detail += f" — {result['error']}"
                print(f"[{mark}] {job.scene.scene_id}: {detail}")
    except KeyboardInterrupt:
        print("\nInterrompido. O que já foi salvo fica; rode de novo para retomar de onde parou.", file=sys.stderr)
        return 130

    results = [results_by_id[scene.scene_id] for scene in scenes]
    total_returned = sum(r["returned"] for r in results)
    total_cost = sum(r["cost_usd"] for r in results)
    failures = [r for r in results if r["status"] in {"error", "partial"}]

    meta = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "manifest": str(manifest_path),
        "model": args.model,
        "total_requested": total_requested,
        "total_returned": total_returned,
        "total_cost_usd": round(total_cost, 4),
        "price_per_image_usd": PRICE_PER_IMAGE_USD,
    }
    json_path, csv_path = write_reports(out_dir, results, meta)

    print(f"\nPronto: {total_returned} imagem(ns) gerada(s), custo ≈ US$ {total_cost:.2f}.")
    print(f"Relatórios: {json_path} | {csv_path}")
    if failures:
        print(f"{len(failures)} cena(s) com problema: {', '.join(r['id'] for r in failures)}. "
              "Corrija e rode de novo — as prontas são puladas.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
