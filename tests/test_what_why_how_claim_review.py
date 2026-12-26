import unittest
from tools.what_why_how.claim_review import build_claim_report, render_markdown

class ClaimReviewTests(unittest.TestCase):
    def packet(self):
        return {"packet_id":"WWH-REVIEW-123","case":{"case_id":"case-1","proof":{"claim_records":[
            {"claim_id":"CL-1","statement":"The system validates inputs."},
            {"claim_id":"CL-2","statement":"The system works offline."}]}},
            "authority_resolutions":[{"claim_id":"CL-1","reference_id":"ref-1","record_type":"evidence",
             "canonical_id":"EV-1","relation":"supports","status":"RESOLVED",
             "provenance":{"source_path":"evidence.jsonl","content_sha256":"abc"}}]}

    def test_resolution_and_human_decision_are_separate(self):
        report=build_claim_report(self.packet(),{"decisions":[{"claim_id":"CL-1","status":"ACCEPTED",
            "reviewer":"reviewer-1","reviewed_at":"2026-12-22","rationale":"Reviewed."}]})
        first,second=report["claims"]
        self.assertEqual(first["references"][0]["resolver_status"],"RESOLVED")
        self.assertEqual(first["reviewer_decision"]["status"],"ACCEPTED")
        self.assertEqual(second["reviewer_decision"]["status"],"NOT_REVIEWED")
        self.assertFalse(report["interpretation"]["claim_truth_verified"])
        self.assertFalse(report["canonical_write_performed"])

    def test_unassigned_reference_is_reported(self):
        packet=self.packet()
        packet["authority_resolutions"][0].pop("claim_id")
        self.assertEqual(build_claim_report(packet)["unassigned_reference_ids"],["ref-1"])

    def test_unknown_decision_claim_is_rejected(self):
        with self.assertRaises(ValueError):
            build_claim_report(self.packet(),{"decisions":[{"claim_id":"missing","status":"ACCEPTED"}]})

    def test_duplicate_decision_is_rejected(self):
        with self.assertRaises(ValueError):
            build_claim_report(self.packet(),{"decisions":[{"claim_id":"CL-1","status":"ACCEPTED"},
                {"claim_id":"CL-1","status":"REJECTED"}]})

    def test_markdown_explains_verification_boundary(self):
        self.assertIn("does not prove the claim",render_markdown(build_claim_report(self.packet())))

if __name__ == "__main__":
    unittest.main()
