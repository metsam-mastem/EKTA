from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from ekta_runtime.ecp_adapter import ECPProjectionError, project_request


class ECPAgentTaskProjectionTests(unittest.TestCase):
    def request(self):
        return {
            "request_id": "ecp-adapter-001",
            "objective": "Project an ECP request into a governed Agent Task",
            "request_type": "implementation",
            "context_refs": ["docs/HUMAN_AI_COLLABORATION/ECP_2.0/README.md"],
            "repository": {
                "full_name": "metsam-mastem/EKTA",
                "branch": "feat/ecp-2.0-collaboration-operating-system",
                "base_sha": "a" * 40,
            },
            "acceptance_criteria": ["Task validates against canonical Agent Task schema"],
            "allowed_actions": ["EDIT", "TEST"],
            "denied_actions": ["PUBLISH"],
            "approval_refs": ["approval-ecp-001"],
            "dependencies": ["task-existing-001"],
            "evidence_refs": ["evidence-source-001"],
            "risk_class": "R3",
            "status": "AWAITING_APPROVAL",
            "autonomy_profile": {
                "initiative": "maximum",
                "planning": "maximum",
                "tool_selection": "maximum",
                "permitted_execution": "maximum",
                "authority": "approval_gated",
                "communication_detail": "concise",
                "delivery_priority": "commercial_first",
            },
        }

    def test_projects_request_to_canonical_agent_task_without_granting_capabilities(self):
        task = project_request(
            self.request(),
            ecp_reference="ekta://ecp/requests/ecp-adapter-001",
            capability_map={"EDIT": "EDIT", "TEST": "TEST"},
            root=ROOT,
        )
        self.assertEqual(task["task_id"], "ecp-adapter-001")
        self.assertEqual(task["status"], "PROPOSED")
        self.assertEqual(task["requested_capabilities"], ["EDIT", "TEST"])
        self.assertEqual(task["approval_id"], "approval-ecp-001")
        self.assertIn(
            {"kind": "ecp_request", "reference": "ekta://ecp/requests/ecp-adapter-001"},
            task["inputs"],
        )
        self.assertEqual(task["evidence"][0]["status"], "NOT_RUN")

    def test_unmapped_allowed_action_fails_closed(self):
        with self.assertRaises(ECPProjectionError):
            project_request(
                self.request(),
                ecp_reference="ekta://ecp/requests/ecp-adapter-001",
                capability_map={"EDIT": "EDIT"},
                root=ROOT,
            )

    def test_multiple_approval_references_are_not_silently_collapsed(self):
        request = self.request()
        request["approval_refs"] = ["approval-1", "approval-2"]
        with self.assertRaises(ECPProjectionError):
            project_request(
                request,
                ecp_reference="ekta://ecp/requests/ecp-adapter-001",
                capability_map={"EDIT": "EDIT", "TEST": "TEST"},
                root=ROOT,
            )

    def test_missing_ecp_reference_is_rejected(self):
        with self.assertRaises(ECPProjectionError):
            project_request(
                self.request(),
                ecp_reference="",
                capability_map={"EDIT": "EDIT", "TEST": "TEST"},
                root=ROOT,
            )

    def test_denied_actions_remain_attached_through_ecp_envelope_reference(self):
        task = project_request(
            self.request(),
            ecp_reference="ekta://ecp/requests/ecp-adapter-001",
            capability_map={"EDIT": "EDIT", "TEST": "TEST"},
            root=ROOT,
        )
        self.assertTrue(any(item["kind"] == "ecp_request" for item in task["inputs"]))
        self.assertNotIn("PUBLISH", task["requested_capabilities"])

    def test_invalid_request_contract_is_rejected(self):
        request = self.request()
        request["autonomy_profile"]["authority"] = "unrestricted"
        with self.assertRaises(ECPProjectionError):
            project_request(
                request,
                ecp_reference="ekta://ecp/requests/ecp-adapter-001",
                capability_map={"EDIT": "EDIT", "TEST": "TEST"},
                root=ROOT,
            )


if __name__ == "__main__":
    unittest.main()
