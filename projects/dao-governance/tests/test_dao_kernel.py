import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runtime"))
from dao_kernel import DAOGovernance, GovernanceError, Member, ProposalState


class GovernanceKernelTests(unittest.TestCase):
    def setUp(self):
        self.dao = DAOGovernance([
            Member("a", 5), Member("b", 3), Member("c", 2),
            Member("inactive", 100, False),
        ])
        self.p = self.dao.create_proposal("P-1", "Test proposal", "a")
        self.dao.open_voting(self.p)

    def test_approved_when_quorum_and_threshold_met(self):
        self.dao.cast_vote(self.p, "a", "for")
        self.dao.cast_vote(self.p, "b", "against")
        result = self.dao.finalize(self.p)
        self.assertTrue(result["quorum_met"])
        self.assertTrue(result["approved"])
        self.assertEqual(self.p.state, ProposalState.APPROVED)

    def test_abstain_counts_toward_quorum_not_decisive_votes(self):
        self.dao.cast_vote(self.p, "a", "abstain")
        self.dao.cast_vote(self.p, "b", "for")
        result = self.dao.finalize(self.p)
        self.assertTrue(result["quorum_met"])
        self.assertTrue(result["approved"])

    def test_duplicate_vote_rejected(self):
        self.dao.cast_vote(self.p, "a", "for")
        with self.assertRaises(GovernanceError):
            self.dao.cast_vote(self.p, "a", "against")

    def test_inactive_member_cannot_vote(self):
        with self.assertRaises(GovernanceError):
            self.dao.cast_vote(self.p, "inactive", "for")

    def test_no_quorum_rejects_proposal(self):
        self.dao.cast_vote(self.p, "a", "for")
        self.p.quorum_bps = 9000
        result = self.dao.finalize(self.p)
        self.assertFalse(result["approved"])
        self.assertFalse(result["quorum_met"])

    def test_invalid_choice_rejected(self):
        with self.assertRaises(GovernanceError):
            self.dao.cast_vote(self.p, "b", "maybe")


if __name__ == "__main__":
    unittest.main()
