import unittest

from tools.h2ai_request_lint import lint_request


def valid_request():
    return {
        "schema_version": "0.1.0",
        "request_id": "h2ai_20261223abc",
        "objective": "Build a deterministic request-envelope linter.",
        "origin": {"kind": "natural_language"},
        "intent": {"primary_class": "BUILD"},
        "destination": {"level": "D3", "deliverables": ["Python CLI linter"]},
        "scope": {"must": ["Validate required request fields"], "out_of_scope": ["Execute workflows"]},
        "acceptance_criteria": ["Valid request returns PASS.", "Missing objective returns FAIL."],
        "authority": {
            "max_level": "A4",
            "requested_actions": ["BUILD"],
            "granted_actions": ["BUILD"],
            "approval_references": []
        },
        "priority": "P1"
    }


class H2AIRequestLintTests(unittest.TestCase):
    def test_valid_bounded_build_request_is_ready(self):
        result = lint_request(valid_request())
        self.assertEqual(result["lint_status"], "PASS")
        self.assertTrue(result["ready_for_planning"])
        self.assertTrue(result["ready_for_execution"])

    def test_missing_objective_fails(self):
        request = valid_request()
        request["objective"] = " "
        result = lint_request(request)
        self.assertEqual(result["lint_status"], "FAIL")
        self.assertFalse(result["ready_for_planning"])
        self.assertIn("objective must contain at least 3 non-whitespace characters", result["errors"])

    def test_publish_without_approval_is_blocked(self):
        request = valid_request()
        request["authority"]["requested_actions"] = ["BUILD", "PUBLISH"]
        result = lint_request(request)
        self.assertEqual(result["lint_status"], "BLOCKED")
        self.assertTrue(result["ready_for_planning"])
        self.assertFalse(result["ready_for_execution"])
        self.assertTrue(any("PUBLISH requires" in item for item in result["blockers"]))

    def test_broad_scope_without_phase_boundary_warns(self):
        request = valid_request()
        request["objective"] = "Build a universal system for all domains."
        result = lint_request(request)
        self.assertEqual(result["lint_status"], "PASS")
        self.assertTrue(any("broad scope detected" in item for item in result["warnings"]))

    def test_direct_answer_does_not_require_acceptance_criteria(self):
        request = valid_request()
        request["intent"]["primary_class"] = "QUESTION"
        request["destination"] = {"level": "D0", "deliverables": ["Direct explanation"]}
        request["acceptance_criteria"] = []
        request["authority"] = {"max_level": "A0", "requested_actions": [], "granted_actions": []}
        result = lint_request(request)
        self.assertEqual(result["lint_status"], "PASS")
        self.assertTrue(result["ready_for_execution"])


if __name__ == "__main__":
    unittest.main()
