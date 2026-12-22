"""Acceptance tests for the additive EKTA traceability record contracts."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

import jsonschema


ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / "schemas"


def load_validator(name: str) -> jsonschema.Draft202012Validator:
    schema = json.loads((SCHEMAS / name).read_text(encoding="utf-8"))
    jsonschema.Draft202012Validator.check_schema(schema)
    return jsonschema.Draft202012Validator(
        schema, format_checker=jsonschema.FormatChecker()
    )


class TraceabilityContractTests(unittest.TestCase):
    def test_claim_schema_accepts_provenance_backed_claim(self) -> None:
        validator = load_validator("claim.schema.json")
        record = {
            "id": "EKTA-CLM-000001",
            "claim": "A documented engineering assertion.",
            "status": "RESEARCHED",
            "confidence": "medium",
            "source_ids": ["EKTA-SRC-000001"],
            "created": "2026-12-09",
            "updated": "2026-12-09",
        }
        validator.validate(record)

    def test_claim_schema_rejects_missing_provenance(self) -> None:
        validator = load_validator("claim.schema.json")
        record = {
            "id": "EKTA-CLM-000001",
            "claim": "An unsupported assertion.",
            "status": "RESEARCHED",
            "confidence": "medium",
            "source_ids": [],
            "created": "2026-12-09",
            "updated": "2026-12-09",
        }
        with self.assertRaises(jsonschema.ValidationError):
            validator.validate(record)

    def test_evidence_schema_requires_exact_revision_and_result(self) -> None:
        validator = load_validator("evidence.schema.json")
        record = {
            "id": "EKTA-EVT-000001",
            "evidence_type": "test",
            "status": "PASS",
            "subject_ids": ["EKTA-CLM-000001"],
            "source_revision": "a" * 40,
            "environment": "GitHub Actions / ubuntu-latest / Python 3.11",
            "method": "python -m unittest discover -s tests -v",
            "observed_at": "2026-12-09T00:00:00Z",
            "summary": "Focused traceability contract tests passed.",
        }
        validator.validate(record)

    def test_evidence_schema_rejects_pass_without_revision(self) -> None:
        validator = load_validator("evidence.schema.json")
        record = {
            "id": "EKTA-EVT-000001",
            "evidence_type": "test",
            "status": "PASS",
            "subject_ids": ["EKTA-CLM-000001"],
            "environment": "CI",
            "method": "test",
            "observed_at": "2026-12-09T00:00:00Z",
            "summary": "Claimed pass without exact revision.",
        }
        with self.assertRaises(jsonschema.ValidationError):
            validator.validate(record)

    def test_traceability_link_preserves_typed_endpoints_and_provenance(self) -> None:
        validator = load_validator("traceability-link.schema.json")
        record = {
            "id": "EKTA-TRC-000001",
            "source_id": "EKTA-CLM-000001",
            "predicate": "SUPPORTED_BY",
            "target_id": "EKTA-EVT-000001",
            "status": "VERIFIED",
            "created": "2026-12-09",
        }
        validator.validate(record)

    def test_traceability_link_rejects_unknown_predicate(self) -> None:
        validator = load_validator("traceability-link.schema.json")
        record = {
            "id": "EKTA-TRC-000001",
            "source_id": "EKTA-CLM-000001",
            "predicate": "MAGICALLY_PROVES",
            "target_id": "EKTA-EVT-000001",
            "status": "VERIFIED",
            "created": "2026-12-09",
        }
        with self.assertRaises(jsonschema.ValidationError):
            validator.validate(record)


    def test_claim_evidence_references_use_the_evidence_event_namespace(self) -> None:
        claim_validator = load_validator("claim.schema.json")
        record = {
            "id": "EKTA-CLM-000002",
            "claim": "A claim linked to a typed evidence event.",
            "status": "RESEARCHED",
            "confidence": "medium",
            "source_ids": ["EKTA-SRC-000001"],
            "evidence_ids": ["EKTA-EVT-000001"],
            "created": "2026-12-09",
            "updated": "2026-12-09",
        }
        claim_validator.validate(record)
    def test_claim_evidence_references_reject_legacy_evd_namespace(self) -> None:
        validator = load_validator("claim.schema.json")
        record = {
            "id": "EKTA-CLM-000003",
            "claim": "A claim with a legacy evidence identifier.",
            "status": "RESEARCHED",
            "confidence": "medium",
            "source_ids": ["EKTA-SRC-000001"],
            "evidence_ids": ["EKTA-EVD-000001"],
            "created": "2026-12-09",
            "updated": "2026-12-09",
        }
        with self.assertRaises(jsonschema.ValidationError):
            validator.validate(record)


if __name__ == "__main__":
    unittest.main()
