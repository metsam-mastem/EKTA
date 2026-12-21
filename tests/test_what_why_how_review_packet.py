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


if __name__ == "__main__":
    unittest.main()
