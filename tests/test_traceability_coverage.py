from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

import jsonschema

from tools.audit_traceability_coverage import analyze_coverage


class TraceabilityCoverageTests(unittest.TestCase):
    def make_repository(self, root: Path) -> str:
        manifest = {
            "schema_version": "1.0.0",
            "manifest_id": "YEE-TRACE-COLLECTIONS-0001",
            "collections": [
                {
                    "collection_id": "claims",
                    "record_type": "claim",
                    "status": "REGISTERED",
                    "path": "data/claims.json",
                    "records_key": "records",
                    "schema_path": "schemas/claim.schema.json",
                    "id_field": "id"
                },
                {
                    "collection_id": "sources",
                    "record_type": "source",
                    "status": "REGISTERED",
                    "path": "data/sources.json",
                    "records_key": "records",
                    "schema_path": "schemas/source.schema.json",
                    "id_field": "id"
                },
                {
                    "collection_id": "evidence",
                    "record_type": "evidence",
                    "status": "NOT_REGISTERED",
                    "schema_path": "schemas/evidence.schema.json",
                    "legacy_reference_paths": ["docs/EVIDENCE_INDEX.md"]
                },
                {
                    "collection_id": "traceability_links",
                    "record_type": "traceability_link",
                    "status": "NOT_REGISTERED",
                    "schema_path": "schemas/traceability-link.schema.json"
                }
            ]
        }
        schemas = {
            "claim.schema.json": {
                "$schema": "https://json-schema.org/draft/2020-12/schema",
                "type": "object",
                "required": ["id", "claim", "status", "source_ids", "evidence_ids"],
                "properties": {
                    "id": {"type": "string", "pattern": "^EKTA-CLM-[0-9]{6}$"},
                    "claim": {"type": "string", "minLength": 12},
                    "status": {"enum": ["RESEARCHED", "VERIFIED", "IMPLEMENTED", "VALIDATED"]},
                    "source_ids": {"type": "array", "items": {"type": "string"}},
                    "evidence_ids": {"type": "array", "items": {"type": "string"}}
                }
            },
            "source.schema.json": {
                "$schema": "https://json-schema.org/draft/2020-12/schema",
                "type": "object",
                "required": ["id", "claims_supported"],
                "properties": {
                    "id": {"type": "string", "pattern": "^EKTA-SRC-[0-9]{6}$"},
                    "claims_supported": {"type": "array", "items": {"type": "string"}}
                }
            },
            "evidence.schema.json": {
                "$schema": "https://json-schema.org/draft/2020-12/schema",
                "type": "object"
            },
            "traceability-link.schema.json": {
                "$schema": "https://json-schema.org/draft/2020-12/schema",
                "type": "object"
            }
        }
        claim = {
            "id": "EKTA-CLM-000001",
            "claim": "A bounded research claim with explicit provenance.",
            "status": "RESEARCHED",
            "source_ids": ["EKTA-SRC-000001"],
            "evidence_ids": []
        }
        source = {
            "id": "EKTA-SRC-000001",
            "claims_supported": ["EKTA-CLM-000001"]
        }
        manifest_schema = {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "type": "object",
            "required": ["schema_version", "manifest_id", "collections"],
            "properties": {
                "schema_version": {"type": "string"},
                "manifest_id": {"const": "YEE-TRACE-COLLECTIONS-0001"},
                "collections": {"type": "array", "items": {"type": "object"}}
            }
        }
        files = {
            "config/traceability-collections.yml": "schema_version: 1.0.0\nmanifest_id: YEE-TRACE-COLLECTIONS-0001\ncollections:\n" + json.dumps(manifest["collections"], indent=2),
            "data/claims.json": json.dumps({"records": [claim]}, indent=2),
            "data/sources.json": json.dumps({"records": [source]}, indent=2),
            "docs/EVIDENCE_INDEX.md": "# Legacy evidence index\n",
        }
        import yaml
        files["config/traceability-collections.yml"] = yaml.safe_dump(manifest, sort_keys=False)
        files["schemas/traceability-collections.schema.json"] = json.dumps(manifest_schema)
        for name, schema in schemas.items():
            files[f"schemas/{name}"] = json.dumps(schema, indent=2)
        for relative, content in files.items():
            path = root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        subprocess.run(["git", "init", "-q"], cwd=root, check=True)
        subprocess.run(["git", "config", "user.email", "test@example.invalid"], cwd=root, check=True)
        subprocess.run(["git", "config", "user.name", "EKTA Tests"], cwd=root, check=True)
        subprocess.run(["git", "add", "."], cwd=root, check=True)
        subprocess.run(["git", "commit", "-qm", "traceability baseline"], cwd=root, check=True)
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()

    def commit_changes(self, root: Path, message: str) -> str:
        subprocess.run(["git", "add", "."], cwd=root, check=True)
        subprocess.run(["git", "commit", "-qm", message], cwd=root, check=True)
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()

    def test_registered_claim_and_source_collections_report_partial_without_evidence_registry(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            revision = self.make_repository(root)
            report = analyze_coverage(root, revision)
            self.assertEqual(report["status"], "PARTIAL")
            self.assertEqual(report["summary"]["claim_count"], 1)
            self.assertEqual(report["summary"]["source_count"], 1)
            self.assertEqual(report["summary"]["unregistered_collection_count"], 2)
            self.assertEqual(report["summary"]["unresolved_source_reference_count"], 0)
            self.assertEqual(report["summary"]["claims_without_evidence_count"], 1)
            collections = {item["collection_id"]: item for item in report["collections"]}
            self.assertEqual(collections["evidence"]["legacy_reference_paths"], ["docs/EVIDENCE_INDEX.md"])

    def test_unresolved_claim_source_reference_fails_coverage(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.make_repository(root)
            data = json.loads((root / "data/claims.json").read_text(encoding="utf-8"))
            data["records"][0]["source_ids"] = ["EKTA-SRC-999999"]
            (root / "data/claims.json").write_text(json.dumps(data), encoding="utf-8")
            revision = self.commit_changes(root, "break claim source reference")
            report = analyze_coverage(root, revision)
            self.assertEqual(report["status"], "FAIL")
            self.assertEqual(report["summary"]["unresolved_source_reference_count"], 1)

    def test_source_and_claim_reciprocity_is_checked(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.make_repository(root)
            data = json.loads((root / "data/sources.json").read_text(encoding="utf-8"))
            data["records"][0]["claims_supported"] = []
            (root / "data/sources.json").write_text(json.dumps(data), encoding="utf-8")
            revision = self.commit_changes(root, "break reciprocal source claim link")
            report = analyze_coverage(root, revision)
            self.assertEqual(report["status"], "FAIL")
            self.assertGreater(report["summary"]["reciprocal_mismatch_count"], 0)

    def test_duplicate_record_ids_are_reported(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.make_repository(root)
            data = json.loads((root / "data/claims.json").read_text(encoding="utf-8"))
            data["records"].append(dict(data["records"][0]))
            (root / "data/claims.json").write_text(json.dumps(data), encoding="utf-8")
            revision = self.commit_changes(root, "add duplicate claim")
            report = analyze_coverage(root, revision)
            self.assertEqual(report["status"], "FAIL")
            self.assertEqual(report["summary"]["duplicate_id_count"], 1)

    def test_mature_claim_requires_typed_evidence(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.make_repository(root)
            data = json.loads((root / "data/claims.json").read_text(encoding="utf-8"))
            data["records"][0]["status"] = "VERIFIED"
            (root / "data/claims.json").write_text(json.dumps(data), encoding="utf-8")
            revision = self.commit_changes(root, "promote claim without evidence")
            report = analyze_coverage(root, revision)
            self.assertEqual(report["status"], "FAIL")
            self.assertEqual(report["summary"]["mature_claims_without_evidence_count"], 1)

    def test_invalid_records_are_reported_without_silent_promotion(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.make_repository(root)
            data = json.loads((root / "data/claims.json").read_text(encoding="utf-8"))
            data["records"][0]["claim"] = "short"
            (root / "data/claims.json").write_text(json.dumps(data), encoding="utf-8")
            revision = self.commit_changes(root, "make claim invalid")
            report = analyze_coverage(root, revision)
            self.assertEqual(report["status"], "FAIL")
            self.assertEqual(report["summary"]["invalid_record_count"], 1)

    def test_manifest_paths_cannot_escape_repository_root(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.make_repository(root)
            import yaml
            path = root / "config/traceability-collections.yml"
            manifest = yaml.safe_load(path.read_text(encoding="utf-8"))
            manifest["collections"][0]["path"] = "../../outside.json"
            path.write_text(yaml.safe_dump(manifest, sort_keys=False), encoding="utf-8")
            revision = self.commit_changes(root, "add path traversal to manifest")
            with self.assertRaises(ValueError):
                analyze_coverage(root, revision)


    def test_malformed_reference_containers_are_reported_without_crashing(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.make_repository(root)
            data = json.loads((root / "data/claims.json").read_text(encoding="utf-8"))
            data["records"][0]["source_ids"] = None
            data["records"][0]["evidence_ids"] = None
            data["records"][0]["status"] = []
            (root / "data/claims.json").write_text(json.dumps(data), encoding="utf-8")
            sources = json.loads((root / "data/sources.json").read_text(encoding="utf-8"))
            sources["records"][0]["claims_supported"] = None
            (root / "data/sources.json").write_text(json.dumps(sources), encoding="utf-8")
            revision = self.commit_changes(root, "malform claim and source reference containers")
            report = analyze_coverage(root, revision)
            self.assertEqual(report["status"], "FAIL")
            self.assertEqual(report["summary"]["invalid_record_count"], 2)

    def test_report_is_revision_bound_and_schema_valid(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            revision = self.make_repository(root)
            report = analyze_coverage(root, revision)
            self.assertEqual(report["source_revision"], revision)
            schema_path = Path(__file__).resolve().parents[1] / "schemas" / "traceability-coverage-report.schema.json"
            schema = json.loads(schema_path.read_text(encoding="utf-8"))
            jsonschema.Draft202012Validator.check_schema(schema)
            jsonschema.validate(report, schema)


if __name__ == "__main__":
    unittest.main()
