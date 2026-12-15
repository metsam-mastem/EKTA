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
        return subprocess.run([sys.executable, *map(str, args)], cwd=ROOT, text=True, capture_output=True)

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

    def test_hash_and_verify_bundle(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            model = root / "models" / "tiny-test-model"
            model.mkdir(parents=True)
            (model / "weights.bin").write_bytes(b"EKTA-test-fixture")
            manifest = root / "manifests" / "tiny-test-model.sha256.json"
            result = self.run_tool(TOOLS / "model_fetch.py", "hash-tree", model, "--output", manifest)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            verify = self.run_tool(TOOLS / "model_fetch.py", "verify-bundle", "--root", root)
            self.assertEqual(verify.returncode, 0, verify.stdout + verify.stderr)
            (model / "weights.bin").write_bytes(b"EKTA-test-fixturE")
            verify_bad = self.run_tool(TOOLS / "model_fetch.py", "verify-bundle", "--root", root)
            self.assertEqual(verify_bad.returncode, 1)
            self.assertIn("hash mismatch", verify_bad.stdout)

if __name__ == "__main__":
    unittest.main()
