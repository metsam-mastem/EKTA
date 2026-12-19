import json
import tempfile
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, RefResolver

from tools.realityprobe.mcp_server import assess_claim_file


class RealityProbeMCPAdapterTests(unittest.TestCase):
    def _claim_file(self, root: Path) -> Path:
        claim = {
            "claim_id": "MCP-TEST-001",
            "subject": "temporary test directory",
            "statement": "The explicitly scoped directory exists.",
            "scope": {"environment": "unit-test"},
            "acceptance_criteria": [
                {"criterion_id": "AC-001", "check_id": "filesystem.root_exists",
                 "assertion": "directory_exists"}
            ],
            "required_checks": ["filesystem.root_exists"]
        }
        path = root / "claim.json"
        path.write_text(json.dumps(claim), encoding="utf-8")
        return path

    def test_assessment_returns_run_scoped_report_for_explicit_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            target = base / "target"
            target.mkdir()
            claim_path = self._claim_file(base)
            report = assess_claim_file(str(claim_path), str(target))
            self.assertEqual(report["verdict"], "VERIFIED")
            self.assertTrue(report["evaluation_id"].startswith("RUN-"))
            self.assertEqual(report["scope"]["target_root"], str(target.resolve()))

    def test_mcp_report_conforms_to_report_schema(self):
        repository_root = Path(__file__).resolve().parents[1]
        schemas = repository_root / "schemas"
        report_schema = json.loads((schemas / "realityprobe-report.schema.json").read_text(encoding="utf-8"))
        observation_schema = json.loads((schemas / "realityprobe-observation.schema.json").read_text(encoding="utf-8"))
        resolver = RefResolver.from_schema(
            report_schema,
            store={
                "realityprobe-observation.schema.json": observation_schema,
                observation_schema["$id"]: observation_schema,
            },
        )
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            target = base / "target"
            target.mkdir()
            (target / "sample.txt").write_text("schema contract", encoding="utf-8")
            claim_path = self._claim_file(base)
            report = assess_claim_file(str(claim_path), str(target))
            Draft202012Validator(report_schema, resolver=resolver).validate(report)

    def test_rejects_symlinked_claim_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            actual = self._claim_file(base)
            alias = base / "claim-link.json"
            alias.symlink_to(actual)
            with self.assertRaises(ValueError):
                assess_claim_file(str(alias), str(base))

    def test_rejects_symlinked_parent_of_claim_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            real = base / "real"
            real.mkdir()
            actual = self._claim_file(real)
            alias = base / "alias"
            alias.symlink_to(real, target_is_directory=True)
            with self.assertRaises(ValueError):
                assess_claim_file(str(alias / actual.name), str(real))

    def test_rejects_symlinked_parent_of_target_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            claim_path = self._claim_file(base)
            real = base / "real-target"
            real.mkdir()
            alias = base / "target-alias"
            alias.symlink_to(real, target_is_directory=True)
            with self.assertRaises(ValueError):
                assess_claim_file(str(claim_path), str(alias))

    def test_rejects_non_directory_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            claim_path = self._claim_file(base)
            target_file = base / "not-a-directory.txt"
            target_file.write_text("x", encoding="utf-8")
            with self.assertRaises(ValueError):
                assess_claim_file(str(claim_path), str(target_file))

    def test_rejects_claim_file_over_size_limit(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            claim_path = base / "large.json"
            claim_path.write_text(" " * (256 * 1024 + 1), encoding="utf-8")
            with self.assertRaises(ValueError):
                assess_claim_file(str(claim_path), str(base))


if __name__ == "__main__":
    unittest.main()
