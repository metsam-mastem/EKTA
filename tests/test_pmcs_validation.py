import json
import unittest
from pathlib import Path

import yaml
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from pmcs_validation import evaluate_gates, validate_projects

ROOT = Path(__file__).resolve().parents[1]


class PMCSValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads((ROOT / "schemas" / "pmcs-project.schema.json").read_text(encoding="utf-8"))

    def valid_record(self):
        return {
            "schema_version": "0.1.0",
            "project_id": "EKTA-PRJ-TEST-001",
            "title": "Project control test fixture",
            "lifecycle_state": "PROPOSED",
            "priority": "P1",
            "owner": "maintainer",
            "approval_authority": "repository-owner",
            "objective": "Verify deterministic project control behavior.",
            "scope": {"included": ["schema validation"], "excluded": ["automatic merge"]},
            "baseline": {"revision": None, "status": "NOT_BASELINED", "approval_evidence": None},
            "work_packages": [
                {"id": "WP-001", "title": "Define contract", "status": "READY", "dependencies": [], "acceptance_criteria": ["schema validates"], "evidence": []},
                {"id": "WP-002", "title": "Implement evaluator", "status": "BACKLOG", "dependencies": ["WP-001"], "acceptance_criteria": ["tests pass"], "evidence": []}
            ],
            "milestones": [{"id": "MS-001", "title": "Foundation", "due_date": "2027-01-15", "status": "PLANNED", "evidence": []}],
            "acceptance_gates": [
                {"id": "G-IDENTITY", "dimension": "IDENTITY", "required": True, "status": "PASS", "evidence": [{"ref": "review:identity", "type": "REVIEW", "status": "PASS", "revision": "abc1234"}]},
                {"id": "G-BASELINE", "dimension": "BASELINE", "required": True, "status": "PASS", "evidence": [{"ref": "commit:baseline", "type": "CI_RUN", "status": "PASS", "revision": "abc1234"}]},
                {"id": "G-SCOPE", "dimension": "SCOPE", "required": True, "status": "PASS", "evidence": [{"ref": "review:scope", "type": "REVIEW", "status": "PASS", "revision": "abc1234"}]},
                {"id": "G-OWNERSHIP", "dimension": "OWNERSHIP", "required": True, "status": "PASS", "evidence": [{"ref": "review:owner", "type": "REVIEW", "status": "PASS", "revision": "abc1234"}]},
                {"id": "G-DEPENDENCIES", "dimension": "DEPENDENCIES", "required": True, "status": "PASS", "evidence": [{"ref": "test:dependencies", "type": "TEST_REPORT", "status": "PASS", "revision": "abc1234"}]},
                {"id": "G-DELIVERY", "dimension": "DELIVERY", "required": True, "status": "PASS", "evidence": [{"ref": "test:delivery", "type": "TEST_REPORT", "status": "PASS", "revision": "abc1234"}]},
                {"id": "G-QUALITY", "dimension": "QUALITY", "required": True, "status": "PASS", "evidence": []},
                {"id": "G-RISK", "dimension": "RISK", "required": True, "status": "PASS", "evidence": [{"ref": "review:risk", "type": "REVIEW", "status": "PASS", "revision": "abc1234"}]},
                {"id": "G-GOVERNANCE", "dimension": "GOVERNANCE", "required": True, "status": "PASS", "evidence": [{"ref": "review:governance", "type": "REVIEW", "status": "PASS", "revision": "abc1234"}]},
                {"id": "G-CONFIGURATION", "dimension": "CONFIGURATION", "required": True, "status": "PASS", "evidence": [{"ref": "test:configuration", "type": "TEST_REPORT", "status": "PASS", "revision": "abc1234"}]}
            ]
        }

    def test_schema_is_valid_and_template_record_validates(self):
        from jsonschema import Draft202012Validator
        Draft202012Validator.check_schema(self.schema)
        record = yaml.safe_load((ROOT / "templates" / "project-control" / "project-record.yml").read_text(encoding="utf-8"))
        self.assertEqual(validate_projects([record], self.schema), [])

    def test_rejects_missing_required_project_fields(self):
        self.assertTrue(validate_projects([{"project_id": "EKTA-PRJ-X"}], self.schema))

    def test_rejects_duplicate_project_ids(self):
        record = self.valid_record()
        errors = validate_projects([record, record], self.schema)
        self.assertTrue(any("duplicate project ID" in error for error in errors))

    def test_rejects_unknown_dependencies(self):
        record = self.valid_record()
        record["work_packages"][0]["dependencies"] = ["WP-MISSING"]
        self.assertTrue(any("unknown dependency" in error for error in validate_projects([record], self.schema)))

    def test_rejects_dependency_cycles(self):
        record = self.valid_record()
        record["work_packages"][0]["dependencies"] = ["WP-002"]
        errors = validate_projects([record], self.schema)
        self.assertTrue(any("dependency cycle" in error for error in errors))

    def test_rejects_duplicate_work_package_ids(self):
        record = self.valid_record()
        record["work_packages"][1]["id"] = "WP-001"
        errors = validate_projects([record], self.schema)
        self.assertTrue(any("duplicate work package ID" in error for error in errors))

    def test_malformed_work_package_collection_returns_validation_errors(self):
        record = self.valid_record()
        record["work_packages"] = None
        errors = validate_projects([record], self.schema)
        self.assertTrue(errors)

    def test_pass_requires_pass_evidence(self):
        result = evaluate_gates(self.valid_record())
        self.assertEqual(result["overall"], "NOT RUN")
        self.assertEqual(result["gates"][1]["status"], "NOT RUN")

    def test_failed_required_gate_is_not_compensated(self):
        record = self.valid_record()
        record["acceptance_gates"][0]["status"] = "FAIL"
        result = evaluate_gates(record)
        self.assertEqual(result["overall"], "FAIL")


    def test_rejects_missing_required_gate_dimension(self):
        record = self.valid_record()
        record["acceptance_gates"] = [
            gate for gate in record["acceptance_gates"]
            if gate["dimension"] != "CONFIGURATION"
        ]
        self.assertTrue(any("missing required gate dimension" in error for error in validate_projects([record], self.schema)))

    def test_rejects_duplicate_gate_dimensions(self):
        record = self.valid_record()
        duplicate = dict(record["acceptance_gates"][0])
        duplicate["id"] = "G-IDENTITY-DUPLICATE"
        record["acceptance_gates"].append(duplicate)
        self.assertTrue(any("duplicate gate dimension" in error for error in validate_projects([record], self.schema)))

    def test_mixed_pass_and_fail_evidence_cannot_produce_pass(self):
        record = self.valid_record()
        record["acceptance_gates"][0]["evidence"].append(
            {"ref": "test:counterevidence", "type": "TEST_REPORT", "status": "FAIL", "revision": "abc1234"}
        )
        result = evaluate_gates(record)
        self.assertEqual(result["gates"][0]["status"], "FAIL")
        self.assertEqual(result["overall"], "FAIL")

    def test_not_applicable_gate_requires_optional_status_and_rationale(self):
        record = self.valid_record()
        gate = record["acceptance_gates"][-1]
        gate["required"] = False
        gate["status"] = "NOT APPLICABLE"
        gate["rationale"] = "This project does not modify runtime configuration."
        self.assertEqual(validate_projects([record], self.schema), [])
        gate["required"] = True
        self.assertTrue(validate_projects([record], self.schema))

    def test_pass_evidence_requires_revision_or_artifact_identity(self):
        record = self.valid_record()
        record["acceptance_gates"][0]["evidence"][0].pop("revision")
        self.assertTrue(validate_projects([record], self.schema))

    def test_non_required_gate_does_not_block_overall(self):
        record = self.valid_record()
        record["acceptance_gates"][1]["required"] = False
        result = evaluate_gates(record)
        self.assertEqual(result["overall"], "PASS")


if __name__ == "__main__":
    unittest.main()
