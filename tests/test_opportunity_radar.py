import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from ekta_runtime.opportunity_radar import (
    OpportunityValidationError,
    rank_opportunities,
    score_opportunity,
    validate_payload,
)


class OpportunityRadarTests(unittest.TestCase):
    def setUp(self):
        self.payload = json.loads((ROOT / "data/inventions/opportunities.example.json").read_text(encoding="utf-8"))

    def test_example_payload_is_accepted(self):
        self.assertEqual(len(validate_payload(self.payload)), 2)

    def test_ranking_is_deterministic_and_descending(self):
        first = rank_opportunities(self.payload)
        second = rank_opportunities(self.payload)
        self.assertEqual(first, second)
        scores = [item["score"] for item in first["results"]]
        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_discovered_unknown_license_is_gated(self):
        result = score_opportunity(self.payload["opportunities"][1])
        self.assertEqual(result["decision_state"], "EVIDENCE_REVIEW_REQUIRED")
        self.assertGreater(result["score_components"]["license_penalty"], 0)

    def test_incompatible_license_blocks_candidate(self):
        item = dict(self.payload["opportunities"][0], license_state="INCOMPATIBLE")
        self.assertEqual(score_opportunity(item)["decision_state"], "BLOCKED")

    def test_duplicate_ids_are_rejected(self):
        duplicate = dict(self.payload["opportunities"][0])
        payload = {"schema_version": "0.1.0", "opportunities": [duplicate, duplicate]}
        with self.assertRaises(OpportunityValidationError):
            validate_payload(payload)

    def test_out_of_range_rating_is_rejected(self):
        item = dict(self.payload["opportunities"][0], impact=6)
        with self.assertRaises(OpportunityValidationError):
            validate_payload({"schema_version": "0.1.0", "opportunities": [item]})

    def test_limit_is_applied(self):
        self.assertEqual(rank_opportunities(self.payload, limit=1)["count"], 1)


if __name__ == "__main__":
    unittest.main()
