"""Testes do gerar_lote.py com cliente falso: nenhuma chamada real à API."""

import base64
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import gerar_lote as gl  # noqa: E402

PNG_1X1 = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8Xw8AAwMCAO+ip1sAAAAASUVORK5CYII="
)
WEBP_MIN = b"RIFF" + (16).to_bytes(4, "little") + b"WEBP" + b"\x00" * 8


class FakeClient:
    """Registra as chamadas e devolve imagens falsas no formato pedido."""

    def __init__(self, fail_with=None):
        self.calls = []
        self.fail_with = fail_with

    def post_json(self, path, payload):
        self.calls.append((path, payload))
        if self.fail_with is not None:
            raise self.fail_with
        blob = PNG_1X1 if payload["output_format"] == "png" else WEBP_MIN
        encoded = base64.b64encode(blob).decode("ascii")
        return {"data": [{"b64_json": encoded} for _ in range(payload["n"])]}


def write_manifest(directory: Path, data) -> Path:
    path = directory / "cenas.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


class ManifestTests(unittest.TestCase):
    def test_defaults_prefix_and_overrides(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write_manifest(Path(tmp), {
                "defaults": {"size": "1080x1920", "n": 2, "style_prefix": "ESTILO"},
                "scenes": [
                    {"id": "cena-01", "prompt": "gancho"},
                    {"id": "cena-02", "prompt": "longo", "size": "1920x1080", "n": 1},
                ],
            })
            scenes = gl.load_manifest(path)
            self.assertEqual([s.scene_id for s in scenes], ["cena-01", "cena-02"])
            self.assertTrue(scenes[0].prompt.startswith("ESTILO"))
            self.assertEqual((scenes[0].n, scenes[0].size), (2, "1080x1920"))
            self.assertEqual((scenes[1].n, scenes[1].size), (1, "1920x1080"))

    def test_invalid_manifests_are_rejected(self):
        bad = [
            {"scenes": [{"id": "cena 01", "prompt": "x"}]},                      # id com espaço
            {"scenes": [{"id": "a", "prompt": "x"}, {"id": "a", "prompt": "y"}]},  # id duplicado
            {"scenes": [{"id": "a", "prompt": "x", "n": 11}]},                   # n acima de 10
            {"scenes": [{"id": "a", "prompt": "x", "size": "16x9"}]},            # proporção, não pixels
            {"scenes": [{"id": "a", "prompt": "x", "size": "100x100"}]},         # pixels abaixo do mínimo
            {"scenes": [{"id": "a", "prompt": ""}]},                             # prompt vazio
            {"scenes": [{"id": "a", "prompt": "x", "references": ["r.png"] * 11}]},  # refs demais
        ]
        with tempfile.TemporaryDirectory() as tmp:
            for data in bad:
                with self.subTest(data=data):
                    with self.assertRaises(gl.ConfigError):
                        gl.load_manifest(write_manifest(Path(tmp), data))


class JobTests(unittest.TestCase):
    def make_scene(self, **overrides):
        base = dict(scene_id="cena-01", prompt="uma formiga", n=3,
                    size="1080x1920", output_format="webp")
        base.update(overrides)
        return gl.Scene(**base)

    def test_resume_only_requests_missing_slots(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "cena-01__v01.webp").write_bytes(WEBP_MIN)
            (out / "cena-01__v02.webp").write_bytes(b"")  # vazio = não conta
            jobs = gl.build_jobs([self.make_scene()], out, force=False)
            self.assertEqual(jobs[0].slots, [2, 3])
            jobs = gl.build_jobs([self.make_scene()], out, force=True)
            self.assertEqual(jobs[0].slots, [1, 2, 3])

    def test_run_job_saves_files_and_cost(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "saida"
            job = gl.Job(scene=self.make_scene(n=2), slots=[1, 2], out_dir=out)
            client = FakeClient()
            result = gl.run_job(job, client, "muse-image-2.0", Path(tmp))
            self.assertEqual(result["status"], "ok")
            self.assertEqual(result["returned"], 2)
            self.assertEqual(result["cost_usd"], 0.02)
            self.assertTrue((out / "cena-01__v01.webp").is_file())
            self.assertTrue((out / "cena-01__v02.webp").is_file())
            path, payload = client.calls[0]
            self.assertEqual(path, "/images/generations")
            self.assertEqual(payload["n"], 2)
            self.assertNotIn("images", payload)

    def test_references_switch_to_edits_with_data_url(self):
        with tempfile.TemporaryDirectory() as tmp:
            ref = Path(tmp) / "mascote.png"
            ref.write_bytes(PNG_1X1)
            scene = self.make_scene(
                prompt="o personagem de @Image1 sorrindo",
                references=["mascote.png"],
                output_format="png",
                n=1,
            )
            job = gl.Job(scene=scene, slots=[1], out_dir=Path(tmp) / "saida")
            client = FakeClient()
            result = gl.run_job(job, client, "muse-image-2.0", Path(tmp))
            self.assertEqual(result["status"], "ok")
            path, payload = client.calls[0]
            self.assertEqual(path, "/images/edits")
            self.assertTrue(payload["images"][0]["image_url"].startswith("data:image/png;base64,"))

    def test_missing_reference_fails_before_calling_api(self):
        with tempfile.TemporaryDirectory() as tmp:
            scene = self.make_scene(references=["nao-existe.png"], n=1)
            job = gl.Job(scene=scene, slots=[1], out_dir=Path(tmp) / "saida")
            client = FakeClient()
            result = gl.run_job(job, client, "muse-image-2.0", Path(tmp))
            self.assertEqual(result["status"], "error")
            self.assertEqual(client.calls, [])

    def test_api_error_is_reported_not_raised(self):
        with tempfile.TemporaryDirectory() as tmp:
            job = gl.Job(scene=self.make_scene(n=1), slots=[1], out_dir=Path(tmp) / "saida")
            client = FakeClient(fail_with=gl.ApiError(400, "content_policy_violation", "prompt barrado"))
            result = gl.run_job(job, client, "muse-image-2.0", Path(tmp))
            self.assertEqual(result["status"], "error")
            self.assertIn("content_policy_violation", result["error"])
            self.assertEqual(result["cost_usd"], 0.0)


class RetryTests(unittest.TestCase):
    def test_retries_transient_then_succeeds(self):
        client = gl.ApiClient("chave-falsa", max_attempts=3, sleep=lambda _: None)
        attempts = {"count": 0}

        def flaky(path, payload):
            attempts["count"] += 1
            if attempts["count"] < 3:
                raise gl.ApiError(429, "rate_limit", "devagar", retry_after=0)
            return {"data": []}

        client._request_once = flaky
        self.assertEqual(client.post_json("/images/generations", {}), {"data": []})
        self.assertEqual(attempts["count"], 3)

    def test_does_not_retry_policy_error(self):
        client = gl.ApiClient("chave-falsa", max_attempts=4, sleep=lambda _: None)
        attempts = {"count": 0}

        def blocked(path, payload):
            attempts["count"] += 1
            raise gl.ApiError(400, "content_policy_violation", "barrado")

        client._request_once = blocked
        with self.assertRaises(gl.ApiError):
            client.post_json("/images/generations", {})
        self.assertEqual(attempts["count"], 1)


class CliTests(unittest.TestCase):
    def test_dry_run_validates_example_manifest(self):
        example = Path(__file__).resolve().parent.parent / "cenas.exemplo.json"
        with tempfile.TemporaryDirectory() as tmp:
            code = gl.main([str(example), "--dry-run", "--out", str(Path(tmp) / "saida")])
            self.assertEqual(code, 0)
            self.assertFalse((Path(tmp) / "saida").exists())  # dry-run não cria nada


if __name__ == "__main__":
    unittest.main()
