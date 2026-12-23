"""Deterministic, offline DAO governance reference kernel (no blockchain or funds)."""
from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, Optional


class ProposalState(str, Enum):
    DRAFT = "draft"
    VOTING = "voting"
    APPROVED = "approved"
    REJECTED = "rejected"
    EXPIRED = "expired"


@dataclass(frozen=True)
class Member:
    member_id: str
    voting_power: int
    active: bool = True


@dataclass
class Proposal:
    proposal_id: str
    title: str
    proposer_id: str
    eligible_power: int
    quorum_bps: int = 2000
    approval_bps: int = 5001
    state: ProposalState = ProposalState.DRAFT
    votes: Dict[str, tuple] = field(default_factory=dict)
    result: Optional[dict] = None


class GovernanceError(ValueError):
    pass


class DAOGovernance:
    """One-member-one-record kernel; callers provide trusted membership snapshots."""

    def __init__(self, members):
        self.members = {m.member_id: m for m in members}
        if len(self.members) != len(members):
            raise GovernanceError("duplicate member_id")
        if any(m.voting_power < 0 for m in members):
            raise GovernanceError("voting_power must be non-negative")

    def create_proposal(self, proposal_id, title, proposer_id, quorum_bps=2000,
                        approval_bps=5001):
        if proposer_id not in self.members or not self.members[proposer_id].active:
            raise GovernanceError("proposer is not an active member")
        if not proposal_id or not title.strip():
            raise GovernanceError("proposal_id and title are required")
        if not (1 <= quorum_bps <= 10000 and 1 <= approval_bps <= 10000):
            raise GovernanceError("thresholds must be between 1 and 10000 bps")
        eligible = sum(m.voting_power for m in self.members.values() if m.active)
        if eligible <= 0:
            raise GovernanceError("eligible voting power must be positive")
        return Proposal(proposal_id, title, proposer_id, eligible,
                        quorum_bps, approval_bps)

    def open_voting(self, proposal):
        if proposal.state != ProposalState.DRAFT:
            raise GovernanceError("proposal is not in draft")
        proposal.state = ProposalState.VOTING
        return proposal

    def cast_vote(self, proposal, member_id, choice):
        if proposal.state != ProposalState.VOTING:
            raise GovernanceError("proposal is not accepting votes")
        if member_id not in self.members or not self.members[member_id].active:
            raise GovernanceError("member is not eligible")
        if member_id in proposal.votes:
            raise GovernanceError("duplicate vote")
        if choice not in ("for", "against", "abstain"):
            raise GovernanceError("invalid vote choice")
        power = self.members[member_id].voting_power
        proposal.votes[member_id] = (choice, power)
        return power

    def finalize(self, proposal):
        if proposal.state != ProposalState.VOTING:
            raise GovernanceError("proposal is not in voting")
        totals = {"for": 0, "against": 0, "abstain": 0}
        for choice, power in proposal.votes.values():
            totals[choice] += power
        participation = sum(totals.values())
        quorum_met = participation * 10000 >= proposal.eligible_power * proposal.quorum_bps
        decisive = totals["for"] + totals["against"]
        approval_met = decisive > 0 and totals["for"] * 10000 >= decisive * proposal.approval_bps
        approved = quorum_met and approval_met
        proposal.state = ProposalState.APPROVED if approved else ProposalState.REJECTED
        proposal.result = {
            "eligible_power": proposal.eligible_power,
            "participation_power": participation,
            "for": totals["for"], "against": totals["against"],
            "abstain": totals["abstain"], "quorum_met": quorum_met,
            "approval_met": approval_met, "approved": approved,
        }
        return proposal.result
