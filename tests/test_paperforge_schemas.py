from __future__ import annotations

import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "schemas"


def load_schema(name: str) -> dict:
    return json.loads((SCHEMA_DIR / name).read_text(encoding="utf-8"))


class PaperforgeSchemaTests(unittest.TestCase):
    def test_material_schema_is_a_valid_draft_2020_12_schema(self):
        Draft202012Validator.check_schema(load_schema("paperforge-material.schema.json"))

    def test_process_schema_is_a_valid_draft_2020_12_schema(self):
        Draft202012Validator.check_schema(load_schema("paperforge-process.schema.json"))

    def test_material_record_accepts_a_source_backed_paper_grade(self):
        schema = load_schema("paperforge-material.schema.json")
        record = {
            "record_id": "PF-MAT-000001",
            "name": "Uncoated printing paper",
            "material_family": "paper",
            "status": "RESEARCHED",
            "revision": "0.1.0",
            "classification": {"domains": ["paper-print-color-engineering"]},
            "properties": {
                "grammage": {
                    "value": 90,
                    "unit": "g/m2",
                    "method": "ISO 536",
                    "conditions": "Conditioned sample",
                    "source_ids": ["PF-SRC-0001"],
                }
            },
            "sources": [{"url": "https://example.org/paper-grade", "title": "Grade specification"}],
        }
        errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(record))
        self.assertEqual(errors, [])

    def test_material_record_rejects_missing_required_source_list(self):
        schema = load_schema("paperforge-material.schema.json")
        record = {
            "record_id": "PF-MAT-000002",
            "name": "Kraft paper",
            "material_family": "paper",
            "status": "PROPOSED",
            "revision": "0.1.0",
            "classification": {"domains": ["paper-print-color-engineering"]},
            "properties": {},
        }
        errors = list(Draft202012Validator(schema).iter_errors(record))
        self.assertTrue(any(list(error.path) == [] and "sources" in error.message for error in errors))

    def test_process_record_accepts_a_bounded_printing_workflow(self):
        schema = load_schema("paperforge-process.schema.json")
        record = {
            "process_id": "PF-PROC-000001",
            "name": "Screen printing",
            "status": "PROPOSED",
            "revision": "0.1.0",
            "inputs": [{"name": "substrate"}, {"name": "ink"}],
            "outputs": [{"name": "printed sample", "acceptance_criteria": ["visual inspection recorded"]}],
            "operations": [{"step": 1, "operation": "prepare screen", "hazards": [], "controls": []}],
            "quality_controls": [{"characteristic": "registration", "method": "visual inspection"}],
            "sources": ["PF-SRC-0005"],
        }
        errors = list(Draft202012Validator(schema).iter_errors(record))
        self.assertEqual(errors, [])

    def test_process_record_rejects_non_positive_operation_step(self):
        schema = load_schema("paperforge-process.schema.json")
        record = {
            "process_id": "PF-PROC-000002",
            "name": "Offset printing",
            "status": "PROPOSED",
            "revision": "0.1.0",
            "inputs": [],
            "outputs": [],
            "operations": [{"step": 0}],
            "quality_controls": [],
            "sources": [],
        }
        errors = list(Draft202012Validator(schema).iter_errors(record))
        self.assertTrue(any(list(error.path) == ["operations", 0, "step"] for error in errors))


if __name__ == "__main__":
    unittest.main()
