import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from llm_eval.adapters import GREEDY_PENALTIES
from llm_eval.artifacts import lock_artifact, verify_artifact
from llm_eval.catalog import matrix, validate_catalog
from llm_eval.common import digest, read_json, write_json
from llm_eval.report import quantile, summarize
from llm_eval.runner import grade, run, validate_config

ROOT = Path(__file__).resolve().parents[1]


class ArtifactTests(unittest.TestCase):
    def test_lock_tamper_and_vram_threshold(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "model"
            root.mkdir()
            weights = root / "model.gguf"
            weights.write_bytes(b"fixture")
            lock = lock_artifact(root, "org/quant", "a" * 40, "Q4", Path(directory) / "lock.json")
            self.assertEqual(verify_artifact(root, lock, False), 7)
            with self.assertRaisesRegex(ValueError, "does not exceed"):
                verify_artifact(root, lock)
            weights.write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError, "verification failed"):
                verify_artifact(root, lock, False)

    def test_revision_and_traversal(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                lock_artifact(d, "org/model", "main", "Q4", Path(d).parent / "x.json")
            lock = {"source_revision": "a" * 40, "weight_bytes": 1,
                    "files": [{"path": "../outside", "bytes": 1, "sha256": "x", "weight": True}]}
            with self.assertRaisesRegex(ValueError, "escapes"):
                verify_artifact(d, lock)

    def test_new_unreviewed_file_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "model"
            root.mkdir()
            (root / "model.gguf").write_bytes(b"fixture")
            lock = lock_artifact(root, "org/model", "b" * 40, "Q4", Path(directory) / "lock.json")
            (root / "modeling.py").write_text("# an unreviewed new file")
            with self.assertRaisesRegex(ValueError, "inventory changed"):
                verify_artifact(root, lock, False)


class ProjectTests(unittest.TestCase):
    def test_catalog_and_matrix(self):
        models = validate_catalog(read_json(ROOT / "catalog/models.json"))["models"]
        rows = matrix(ROOT)
        self.assertEqual(len(rows), len(models) * 11 * 3)
        self.assertTrue(all(r["status"] == "blocked" for r in rows if r["platform"] == "strata" and r["model"] != "qwen38-flash-next-strata"))
        for platform in ("ktransformers", "vllm", "sglang"):   # upstream has no native Windows CUDA path for these
            with self.subTest(platform=platform):
                windows = [r for r in rows if r["platform"] == platform and r["os"] == "windows-11-native"]
                self.assertEqual(len(windows), len(models))
                self.assertTrue(all(r["status"] == "blocked" and "os_unsupported" in r["reason"] for r in windows))
        self.assertEqual(len([m for m in models if m["provider"] == "xAI" and m["status"] != "excluded"]), 0)

    def test_control_and_invalid_config(self):
        c = read_json(ROOT / "configs/runs/llama.cpp.example.json")
        validate_config(c, ROOT, True)
        c["repeats"] = float("nan")
        with self.assertRaises(ValueError):
            validate_config(c, ROOT, True)

    def test_sampling_of_a_run_config(self):
        def config(platform, **changes):
            c = read_json(ROOT / f"configs/runs/{platform}.example.json")
            c.update(changes)
            return c
        for platform in ("llama.cpp", "ik_llama.cpp", "ollama", "lmstudio", "koboldcpp"):
            with self.subTest(platform=platform):
                validate_config(config(platform, sampling="greedy"), ROOT, True)
                validate_config(config(platform, sampling="engine", temperature=0.7), ROOT, True)
        for name, c, message in (
                ("hot", config("llama.cpp", sampling="greedy", temperature=0.2), "sampling greedy needs temperature 0"),
                ("worker", config("accelerate", sampling="greedy"), "accelerate worker does not take"),
                ("layer-streaming worker", config("airllm", sampling="greedy"), "airllm worker does not take"),
                ("penalty twice", config("ik_llama.cpp", sampling="greedy", request_options={"repeat_penalty": 1.1}),
                 "request_options may not set repeat_penalty"),
                ("alias twice", config("llama.cpp", sampling="greedy", request_options={"repetition_penalty": 1.1}),
                 "request_options may not set repetition_penalty"),
                ("undefined platform", config("vllm", sampling="greedy"), "sampling greedy is defined for the platforms"),
                ("unknown mode", config("ollama", sampling="nucleus"), "sampling must be one of: engine, greedy"),
                ("unknown mode on a worker", config("accelerate", sampling="nucleus"), "sampling must be one of")):
            with self.subTest(name), self.assertRaisesRegex(ValueError, message):
                validate_config(c, ROOT, True)
        validate_config(config("accelerate", sampling="engine"), ROOT, True)      # the default sends nothing, so a worker takes it

    def test_a_run_config_cannot_spell_speculation_off_another_way(self):
        c = read_json(ROOT / "configs/runs/ollama.example.json")
        for value in ("disabled", "draft-mtp, package default"):
            validate_config(dict(c, speculative_decoding=value), ROOT, True)
        for value in ("off", "Disabled", None, False):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "speculative_decoding must be"):
                validate_config(dict(c, speculative_decoding=value), ROOT, True)

    def test_greedy_penalties_reach_the_adapter_and_engine_keeps_the_fingerprint(self):
        response = {"text": "3973", "prompt_tokens": 4, "completion_tokens": 2, "elapsed_s": .1,
                    "first_output_s": .01, "first_visible_s": .01, "backend_decode_tps": None}
        with tempfile.TemporaryDirectory() as tmp, patch("llm_eval.telemetry.gpu_snapshot", return_value=[]), \
                patch("llm_eval.telemetry.psutil", None):      # no sensor read: the host and paging fields of the cohorts are fixed
            runs = {}
            for name, sampling in (("absent", None), ("engine", "engine"), ("greedy", "greedy")):
                c = read_json(ROOT / "configs/runs/llama.cpp.example.json")
                c.update(suite=str(ROOT / "workloads/smoke.json"), repeats=1, warmups=0)
                if sampling:
                    c["sampling"] = sampling
                path = Path(tmp) / (name + ".json")
                write_json(path, c)
                with patch("llm_eval.runner.HTTPAdapter") as adapter:
                    adapter.return_value.generate.side_effect = lambda *a, **k: dict(response)
                    out = run(path, ROOT, Path(tmp) / "results", synthetic=True)
                runs[name] = (adapter.call_args[0][0], read_json(out / "metadata.json"))
            sent = {name: adapter_config.get("sampling") for name, (adapter_config, _) in runs.items()}
            self.assertEqual(sent, {"absent": None, "engine": None, "greedy": GREEDY_PENALTIES["llama.cpp"]})
            meta = {name: metadata for name, (_, metadata) in runs.items()}
            self.assertEqual({m["status"] for m in meta.values()}, {"completed"})
            # `engine` written out is recorded as no setting at all: config and fingerprint are those of a run that never set it.
            self.assertNotIn("sampling", meta["engine"]["config"])
            self.assertEqual(meta["engine"]["config"], meta["absent"]["config"])
            self.assertEqual(meta["engine"]["config_sha256"], meta["absent"]["config_sha256"])
            self.assertEqual(meta["absent"]["config_sha256"], digest(meta["absent"]["config"]))
            # `greedy` is recorded in the run's configuration, so it changes the fingerprint and forms a cohort of its own.
            self.assertEqual(meta["greedy"]["config"], {**meta["absent"]["config"], "sampling": "greedy"})
            self.assertNotEqual(meta["greedy"]["config_sha256"], meta["absent"]["config_sha256"])
            cohorts = {}      # per task, each cohort's measured requests and mode: both engine runs in one, the greedy run apart
            for row in summarize(Path(tmp) / "results", True):
                cohorts.setdefault(row["task"], []).append((row["requests"], row["sampling"]))
            self.assertEqual(set(cohorts), {task["id"] for task in read_json(ROOT / "workloads/smoke.json")["tasks"]})
            self.assertTrue(all(sorted(rows) == [(1, "greedy"), (2, "engine")] for rows in cohorts.values()))

    def test_quality_checks_are_not_code_execution(self):
        self.assertTrue(grade('{"a":1}', {"check": {"type": "json_equal", "expected": {"a": 1}}}))
        self.assertFalse(grade('```json\n{"a":1}\n```', {"check": {"type": "json_equal", "expected": {"a": 1}}}))
        self.assertTrue(grade("3973\n", {"check": {"type": "exact", "expected": "3973"}}))

    def test_quantiles(self):
        self.assertIsNone(quantile([], .95))
        self.assertAlmostEqual(quantile([1, 2, 3], .95), 2.9)

    def test_warmups_synthetic_and_engine_cohorts(self):
        with tempfile.TemporaryDirectory() as tmp:
            for i in range(2):
                p = Path(tmp) / str(i)
                p.mkdir()
                c = dict(model_id="x", platform="llama.cpp", os_id="ubuntu", context_tokens=4096,
                         backend_version=str(i), lane="offload")
                write_json(p / "metadata.json", {"synthetic": True, "config": c, "suite_sha256": "a"})
                rows = [{"task_id": "a", "warmup": w, "status": "ok", "elapsed_s": v, "quality_pass": True}
                        for w, v in [(True, 999), (False, 2), (False, 4)]]
                (p / "requests.jsonl").write_text("\n".join(json.dumps(r) for r in rows))
            self.assertEqual(summarize(tmp), [])
            report = summarize(tmp, True)
            self.assertEqual(len(report), 2)
            self.assertTrue(all(r["elapsed_s_median"] == 3 for r in report))
            self.assertTrue(all(r["requests"] == 2 for r in report))

    def test_end_to_end_synthetic_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            c = read_json(ROOT / "configs/runs/llama.cpp.example.json")
            c.update(suite=str(ROOT / "workloads/smoke.json"), repeats=1, warmups=1)
            path = Path(tmp) / "run.json"
            write_json(path, c)
            response = {"text": "3973", "prompt_tokens": 4, "completion_tokens": 2, "elapsed_s": .1,
                        "first_output_s": .01, "first_visible_s": .01, "backend_decode_tps": None}
            with patch("llm_eval.runner.HTTPAdapter.generate", side_effect=lambda *a, **k: dict(response)):
                out = run(path, ROOT, Path(tmp) / "results", synthetic=True)
            meta = read_json(out / "metadata.json")
            self.assertEqual(meta["status"], "completed")
            self.assertEqual(meta["measured_requests"], 6)
            rows = [json.loads(s) for s in (out / "requests.jsonl").read_text().splitlines()]
            self.assertTrue(all("output" not in r for r in rows))
            self.assertEqual(summarize(Path(tmp) / "results"), [])


if __name__ == "__main__":
    unittest.main()
