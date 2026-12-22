import json
import tempfile
import unittest
from pathlib import Path

from tools.what_why_how.prepare_review_packet import build_review_packet


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples/what-why-how/ekta-platform.case.json"


class ReviewPacketTests(unittest.TestCase):
    def test_packet_is_deterministic_and_non_canonical(self):
        first = build_review_packet(EXAMPLE, "abc123")
        second = build_review_packet(EXAMPLE, "abc123")
        self.assertEqual(first, second)
        self.assertFalse(first["canonical_write_performed"])
        self.assertFalse(first["promotion_policy"]["automatic_promotion"])
        self.assertEqual(first["disposition"], "REVIEW_PENDING")

    def test_all_review_gates_start_not_run(self):
        packet = build_review_packet(EXAMPLE)
        self.assertTrue(packet["review_gates"])
        self.assertTrue(all(gate["status"] == "NOT_RUN" for gate in packet["review_gates"]))

    def test_invalid_case_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "invalid.json"
            value = json.loads(EXAMPLE.read_text(encoding="utf-8"))
            value["status"] = "VERIFIED"
            path.write_text(json.dumps(value), encoding="utf-8")
            with self.assertRaises(ValueError):
                build_review_packet(path)

    def _authority_root(self, tmp):
        root = Path(tmp)
        (root / "SOURCE/registry").mkdir(parents=True)
        (root / "docs/APP_ATLAS/catalog").mkdir(parents=True)
        (root / "SOURCE/registry/catalog.json").write_text(
            json.dumps({"resources": [{"id": "src-1", "name": "Source One"}]}),
            encoding="utf-8",
        )
        (root / "docs/APP_ATLAS/catalog/evidence.jsonl").write_text(
            '{"evidence_id":"ev-1","claim":"Claim"}\n', encoding="utf-8"
        )
        (root / "docs/APP_ATLAS/catalog/repository-resources.jsonl").write_text(
            '{"resource_id":"repo-1","evidence_ids":["ev-1"]}\n', encoding="utf-8"
        )
        return root

    def test_resolved_reference_is_attached_with_provenance(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self._authority_root(tmp)
            packet = build_review_packet(
                EXAMPLE, "abc123", [("evidence", "ev-1")], root
            )
            self.assertEqual(packet["reference_resolution"]["status"], "PASS")
            self.assertEqual(packet["reference_resolution"]["resolved"], 1)
            resolution = packet["authority_resolutions"][0]
            self.assertEqual(resolution["status"], "RESOLVED")
            self.assertEqual(resolution["source_revision"], "abc123")
            self.assertEqual(resolution["provenance"]["locator"], {"line": 1})
            self.assertFalse(resolution["canonical_write_performed"])

    def test_not_found_reference_blocks_review_packet(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self._authority_root(tmp)
            packet = build_review_packet(
                EXAMPLE, authority_references=[("evidence", "missing")], root=root
            )
            self.assertEqual(packet["reference_resolution"]["status"], "BLOCKED")
            self.assertEqual(packet["disposition"], "REVIEW_BLOCKED")
            self.assertEqual(packet["authority_resolutions"][0]["status"], "NOT_FOUND")

    def test_ambiguous_reference_blocks_review_packet(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self._authority_root(tmp)
            path = root / "docs/APP_ATLAS/catalog/evidence.jsonl"
            path.write_text(
                '{"evidence_id":"ev-1"}\n{"evidence_id":"ev-1"}\n', encoding="utf-8"
            )
            packet = build_review_packet(
                EXAMPLE, authority_references=[("evidence", "ev-1")], root=root
            )
            self.assertEqual(packet["reference_resolution"]["status"], "BLOCKED")
            self.assertEqual(packet["authority_resolutions"][0]["status"], "AMBIGUOUS")

    def test_case_declared_reference_is_resolved_without_cli_flags(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self._authority_root(tmp)
            case_path = Path(tmp) / "case.json"
            value = json.loads(EXAMPLE.read_text(encoding="utf-8"))
            value["authority_references"] = [{
                "reference_id": "claim-evidence-1",
                "record_type": "evidence",
                "canonical_id": "ev-1",
                "purpose": "Supports the main claim",
                "relation": "supports",
            }]
            case_path.write_text(json.dumps(value), encoding="utf-8")
            packet = build_review_packet(case_path, "abc123", root=root)
            self.assertEqual(packet["reference_resolution"]["status"], "PASS")
            resolution = packet["authority_resolutions"][0]
            self.assertEqual(resolution["reference_id"], "claim-evidence-1")
            self.assertEqual(resolution["purpose"], "Supports the main claim")
            self.assertEqual(resolution["relation"], "supports")

    def test_unresolved_case_reference_blocks_review_packet(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self._authority_root(tmp)
            case_path = Path(tmp) / "case.json"
            value = json.loads(EXAMPLE.read_text(encoding="utf-8"))
            value["authority_references"] = [{
                "reference_id": "missing-evidence",
                "record_type": "evidence",
                "canonical_id": "not-there",
                "purpose": "Must be resolved before review",
                "relation": "supports",
            }]
            case_path.write_text(json.dumps(value), encoding="utf-8")
            packet = build_review_packet(case_path, root=root)
            self.assertEqual(packet["reference_resolution"]["status"], "BLOCKED")
            self.assertEqual(packet["disposition"], "REVIEW_BLOCKED")

    def test_unknown_reference_type_is_rejected(self):
        with self.assertRaises(ValueError):
            build_review_packet(
                EXAMPLE, authority_references=[("claim", "cl-1")], root=ROOT
            )

    def test_case_claim_id_is_preserved_in_resolution(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self._authority_root(tmp)
            case_path = Path(tmp) / "case.json"
            value = json.loads(EXAMPLE.read_text(encoding="utf-8"))
            value["proof"]["claim_records"] = [{"claim_id": "CL-1", "statement": "Claim."}]
            value["authority_references"] = [{
                "reference_id": "ref-1", "record_type": "evidence", "canonical_id": "ev-1",
                "purpose": "Supports claim", "relation": "supports", "claim_id": "CL-1"
            }]
            case_path.write_text(json.dumps(value), encoding="utf-8")
            packet = build_review_packet(case_path, root=root)
            self.assertEqual(packet["authority_resolutions"][0]["claim_id"], "CL-1")


if __name__ == "__main__":
    unittest.main()
