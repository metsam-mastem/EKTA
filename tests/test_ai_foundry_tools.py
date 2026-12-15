from __future__ import annotations
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools" / "ai_foundry"


class AIFoundryToolTests(unittest.TestCase):
    def run_tool(self, *args):
        return subprocess.run([sys.executable, *map(str, args)], cwd=ROOT, text=True, capture_output=True, timeout=30)

    def test_catalog_validates(self):
        result = self.run_tool(TOOLS / "model_fetch.py", "validate-catalog")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertGreater(json.loads(result.stdout)["models"], 0)

    def test_hardware_probe_emits_json(self):
        with tempfile.TemporaryDirectory() as temp:
            report = Path(temp) / "hardware.json"
            result = self.run_tool(TOOLS / "hardware_probe.py", "--json", report)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            data = json.loads(report.read_text(encoding="utf-8"))
            self.assertIn("cpu", data)
            self.assertIn("memory", data)
            self.assertIn("gpu", data)
            self.assertIn("storage", data)

    def _bundle(self, root):
        model = root / "models" / "tiny-test-model"
        model.mkdir(parents=True)
        (model / "weights.bin").write_bytes(b"EKTA-test-fixture")
        manifest = root / "manifests" / "tiny-test-model.sha256.json"
        return model, manifest

    def test_hash_and_verify_bundle_detects_tampering(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            model, manifest = self._bundle(root)
            result = self.run_tool(TOOLS / "model_fetch.py", "hash-tree", model, "--output", manifest)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            verify = self.run_tool(TOOLS / "model_fetch.py", "verify-bundle", "--root", root)
            self.assertEqual(verify.returncode, 0, verify.stdout + verify.stderr)
            (model / "weights.bin").write_bytes(b"EKTA-test-fixturE")
            verify_bad = self.run_tool(TOOLS / "model_fetch.py", "verify-bundle", "--root", root)
            self.assertEqual(verify_bad.returncode, 1)
            self.assertIn("hash mismatch", verify_bad.stdout)

    def test_verify_detects_unlisted_files(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            model, manifest = self._bundle(root)
            self.assertEqual(self.run_tool(TOOLS / "model_fetch.py", "hash-tree", model, "--output", manifest).returncode, 0)
            (model / "extra.bin").write_bytes(b"untracked")
            result = self.run_tool(TOOLS / "model_fetch.py", "verify-bundle", "--root", root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("unlisted file", result.stdout)

    def test_hash_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            model, manifest = self._bundle(root)
            self.assertEqual(self.run_tool(TOOLS / "model_fetch.py", "hash-tree", model, "--output", manifest).returncode, 0)
            result = self.run_tool(TOOLS / "model_fetch.py", "hash-tree", model, "--output", manifest)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("refusing to overwrite", result.stderr)

    def test_source_fetch_rejects_unsafe_and_unpinned_entries(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            lock = root / "lock.json"
            lock.write_text(json.dumps({"repositories": [
                {"name": "../escape", "url": "https://example.com/repo.git", "commit": "a" * 40},
                {"name": "unpinned", "url": "https://example.com/repo.git", "commit": "main"},
            ]}), encoding="utf-8")
            result = self.run_tool(TOOLS / "source_fetch.py", "--lock", lock, "--dest", root / "sources")
            self.assertEqual(result.returncode, 1)
            self.assertEqual(json.loads(result.stdout)["cloned"], 0)
            self.assertFalse((root / "escape").exists())

    def test_source_fetch_rejects_duplicate_names_before_network(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            lock = root / "lock.json"
            entry = {"name": "same", "url": "https://example.com/repo.git", "commit": "a" * 40}
            lock.write_text(json.dumps({"repositories": [entry, entry]}), encoding="utf-8")
            result = self.run_tool(TOOLS / "source_fetch.py", "--lock", lock, "--dest", root / "sources")
            self.assertEqual(result.returncode, 1)
            self.assertFalse((root / "sources").exists())


    def _model_lock(self, root, **overrides):
        entry = {
            "model_id": "qwen3-4b",
            "repository_id": "Qwen/Qwen3-4B",
            "revision": "a" * 40,
            "license": "Apache-2.0",
            "license_reviewed": True,
            "license_review_note": "Reviewed pinned model card and license terms for this acquisition.",
            "local_directory": "models/qwen3-4b",
            "approved_for_acquisition": True,
        }
        entry.update(overrides)
        lock = root / "model-lock.json"
        lock.write_text(json.dumps({"schema_version": "1.0.0", "models": [entry]}), encoding="utf-8")
        return lock

    def test_acquire_model_refuses_unapproved_lock_before_cli(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            lock = self._model_lock(root, approved_for_acquisition=False)
            result = self.run_tool(
                TOOLS / "model_fetch.py", "acquire-model",
                "--lock", lock, "--model-id", "qwen3-4b",
                "--bundle-root", root / "bundle", "--hf-executable", "missing-hf-command",
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("approved_for_acquisition", result.stderr)
            self.assertFalse((root / "bundle").exists())

    def test_acquire_model_rejects_mutable_revision_and_unsafe_destination(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            lock = self._model_lock(root, revision="main")
            result = self.run_tool(
                TOOLS / "model_fetch.py", "acquire-model",
                "--lock", lock, "--model-id", "qwen3-4b", "--bundle-root", root / "bundle",
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("immutable", result.stderr)
            lock = self._model_lock(root, local_directory="models/../escape")
            result = self.run_tool(
                TOOLS / "model_fetch.py", "acquire-model",
                "--lock", lock, "--model-id", "qwen3-4b", "--bundle-root", root / "bundle",
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("models/<model_id>", result.stderr)
            lock = self._model_lock(root, repository_id="attacker/other-model")
            result = self.run_tool(
                TOOLS / "model_fetch.py", "acquire-model",
                "--lock", lock, "--model-id", "qwen3-4b", "--bundle-root", root / "bundle",
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("catalog", result.stderr)

    def test_acquire_model_with_fake_hf_cli_records_provenance_and_verifies(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            lock = self._model_lock(root)
            fake_hf = root / "hf"
            fake_hf.write_text(
                "#!/usr/bin/env python3\\n"
                "import pathlib, sys\\n"
                "dest = pathlib.Path(sys.argv[sys.argv.index('--local-dir') + 1])\\n"
                "dest.mkdir(parents=True, exist_ok=True)\\n"
                "(dest / 'config.json').write_text('{}', encoding='utf-8')\\n"
                "(dest / 'weights.safetensors').write_bytes(b'test-weights')\\n",
                encoding="utf-8",
            )
            fake_hf.chmod(0o755)
            bundle = root / "offline-bundle"
            result = self.run_tool(
                TOOLS / "model_fetch.py", "acquire-model",
                "--lock", lock, "--model-id", "qwen3-4b",
                "--bundle-root", bundle, "--hf-executable", str(fake_hf),
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            manifest_path = bundle / "manifests" / "qwen3-4b.sha256.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            self.assertEqual(manifest["provenance"]["repository_id"], "Qwen/Qwen3-4B")
            self.assertEqual(manifest["provenance"]["revision"], "a" * 40)
            self.assertTrue(manifest["provenance"]["license_reviewed"])
            verify = self.run_tool(TOOLS / "model_fetch.py", "verify-bundle", "--root", bundle)
            self.assertEqual(verify.returncode, 0, verify.stdout + verify.stderr)


    def test_hash_tree_rejects_symlinked_output_parent(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            model = root / "model"
            model.mkdir()
            (model / "weights.bin").write_bytes(b"weights")
            outside = root / "outside"
            outside.mkdir()
            link = root / "linked"
            try:
                link.symlink_to(outside, target_is_directory=True)
            except (OSError, NotImplementedError):
                self.skipTest("directory symlinks are unavailable on this platform")
            result = self.run_tool(
                TOOLS / "model_fetch.py", "hash-tree", model,
                "--output", link / "manifest.json",
            )
            self.assertEqual(result.returncode, 2)
            self.assertFalse((outside / "manifest.json").exists())

    def test_verify_bundle_rejects_path_traversal_in_manifest(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            model = root / "models" / "tiny-test-model"
            model.mkdir(parents=True)
            (model / "weights.bin").write_bytes(b"weights")
            manifest = root / "manifests" / "tiny-test-model.sha256.json"
            result = self.run_tool(
                TOOLS / "model_fetch.py", "hash-tree", model, "--output", manifest,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            data = json.loads(manifest.read_text(encoding="utf-8"))
            data["files"][0]["path"] = "../outside.bin"
            manifest.write_text(json.dumps(data), encoding="utf-8")
            verify = self.run_tool(TOOLS / "model_fetch.py", "verify-bundle", "--root", root)
            self.assertEqual(verify.returncode, 1)
            self.assertIn("invalid manifest entry", verify.stdout)


if __name__ == "__main__":
    unittest.main()
