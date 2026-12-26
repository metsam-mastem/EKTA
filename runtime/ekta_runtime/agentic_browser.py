"""Deterministic, deny-by-default policy kernel for ABE browser actions.

This module does not launch a browser or execute actions. It evaluates whether a
typed action request has the required capability, target binding and approval.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class Decision(StrEnum):
    ALLOW = "ALLOW"
    DENY = "DENY"
    APPROVAL_REQUIRED = "APPROVAL_REQUIRED"


@dataclass(frozen=True)
class ActionPolicy:
    capability: str
    approval_required: bool = False
    target_required: bool = True


@dataclass(frozen=True)
class PolicyResult:
    decision: Decision
    reason: str
    capability: str | None = None


ACTION_POLICIES: dict[str, ActionPolicy] = {
    "snapshot": ActionPolicy("OBSERVE"),
    "screenshot": ActionPolicy("OBSERVE"),
    "read_text": ActionPolicy("OBSERVE"),
    "extract": ActionPolicy("OBSERVE"),
    "navigate": ActionPolicy("NAVIGATE"),
    "search": ActionPolicy("NAVIGATE"),
    "click": ActionPolicy("INTERACT"),
    "type": ActionPolicy("INTERACT"),
    "select": ActionPolicy("INTERACT"),
    "scroll": ActionPolicy("INTERACT"),
    "download": ActionPolicy("TRANSFER", approval_required=True),
    "upload": ActionPolicy("TRANSFER", approval_required=True),
    "submit": ActionPolicy("MUTATE", approval_required=True),
    "edit": ActionPolicy("MUTATE", approval_required=True),
    "delete": ActionPolicy("MUTATE", approval_required=True),
    "purchase": ActionPolicy("MUTATE", approval_required=True),
    "send_message": ActionPolicy("MUTATE", approval_required=True),
    "evaluate_javascript": ActionPolicy("EXECUTE", approval_required=True),
}


def authorize_action(
    action: str,
    *,
    granted_capabilities: set[str] | frozenset[str],
    target: str | None,
    approved: bool = False,
) -> PolicyResult:
    """Evaluate one action without performing it or mutating external state."""
    policy = ACTION_POLICIES.get(action)
    if policy is None:
        return PolicyResult(Decision.DENY, "Unknown action; no policy is registered.")

    if policy.capability not in granted_capabilities:
        return PolicyResult(
            Decision.DENY,
            f"Capability {policy.capability} has not been granted.",
            policy.capability,
        )

    if policy.target_required and not target:
        return PolicyResult(
            Decision.DENY,
            "A bounded target is required.",
            policy.capability,
        )

    if policy.approval_required and not approved:
        return PolicyResult(
            Decision.APPROVAL_REQUIRED,
            "Explicit approval is required before this side effect.",
            policy.capability,
        )

    return PolicyResult(
        Decision.ALLOW,
        "Capability, target and approval requirements are satisfied.",
        policy.capability,
    )
