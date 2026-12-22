from __future__ import annotations

import json
import unittest
import sys
from pathlib import Path
from jsonschema import Draft202012Validator
from validate_ecp import map_status, validate_skill

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
ECP_DIR = ROOT / "docs" / "HUMAN_AI_COLLABORATION" / "ECP_2.0"

class ECPContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads((ECP_DIR / "REQUEST_CONTRACT.schema.json").read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(cls.schema)

    def valid_request(self):
        return {
            "request_id": "ecp-test-001",
            "objective": "Validate ECP request integration",
            "request_type": "implementation",
            "acceptance_criteria": ["Schema validates", "Evidence status is explicit"],
            "autonomy_profile": {
                "initiative": "maximum", "planning": "maximum", "tool_selection": "maximum",
                "permitted_execution": "maximum", "authority": "approval_gated",
                "communication_detail": "concise", "delivery_priority": "commercial_first"
            },
            "status": "PLANNED"
        }

    def test_valid_request_is_accepted(self):
        self.assertEqual(list(self.validator.iter_errors(self.valid_request())), [])

    def test_request_without_acceptance_criteria_is_rejected(self):
        request = self.valid_request()
        request.pop("acceptance_criteria")
        self.assertTrue(list(self.validator.iter_errors(request)))

    def test_unknown_authority_mode_is_rejected(self):
        request = self.valid_request()
        request["autonomy_profile"]["authority"] = "unrestricted"
        self.assertTrue(list(self.validator.iter_errors(request)))

    def test_status_projection_matches_agent_task_vocabulary(self):
        self.assertEqual(map_status("NOT RUN"), "NOT_RUN")
        self.assertEqual(map_status("AWAITING_APPROVAL"), "PROPOSED")
        self.assertEqual(map_status("PASS"), "PASS")
        with self.assertRaises(ValueError):
            map_status("UNKNOWN")

    def test_agent_skill_has_valid_metadata_and_resolvable_references(self):
        errors = validate_skill(ROOT / ".agents" / "skills" / "ekta-collaboration-protocol" / "SKILL.md", ROOT)
        self.assertEqual(errors, [], "\n".join(errors))

if __name__ == "__main__":
    unittest.main()
