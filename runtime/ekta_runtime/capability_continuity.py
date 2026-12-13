"""Deterministic, policy-first fallback resolution for EKTA capabilities.

This module selects a compatible registered runtime; it never launches code,
installs tools, changes permissions, or bypasses a provider's access controls.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable, Mapping


@dataclass(frozen=True)
class FallbackDecision:
    selected_adapter_id: str | None
    status: str
    considered: tuple[str, ...]
    rejected: Mapping[str, tuple[str, ...]]
    rationale: tuple[str, ...]


def _as_set(value: Any) -> set[str]:
    if value is None:
        return set()
    if isinstance(value, str):
        return {value}
    if isinstance(value, (list, tuple, set, frozenset)):
        return {str(item) for item in value}
    return set()


def resolve_fallback(
    capability: str,
    candidates: Iterable[Mapping[str, Any]],
    *,
    required_permissions: Iterable[str] = (),
    platform: str | None = None,
    offline_required: bool = False,
    excluded_adapter_ids: Iterable[str] = (),
    preferred_adapter_ids: Iterable[str] = (),
) -> FallbackDecision:
    """Choose the highest-ranked eligible adapter using deterministic rules.

    Eligibility is deny-by-default: candidates must be explicitly available,
    trusted, capability-compatible, and permission-compatible. The resolver
    reports a blocked decision when no candidate satisfies every constraint.
    """
    required = set(required_permissions)
    excluded = set(excluded_adapter_ids)
    preferred = list(preferred_adapter_ids)
    preference_rank = {adapter_id: index for index, adapter_id in enumerate(preferred)}
    eligible: list[tuple[tuple[int, int, int, str], str]] = []
    rejected: dict[str, tuple[str, ...]] = {}
    considered: list[str] = []

    for candidate in candidates:
        adapter_id = str(candidate.get("adapter_id", "")).strip()
        if not adapter_id:
            continue
        considered.append(adapter_id)
        reasons: list[str] = []
        if adapter_id in excluded:
            reasons.append("explicitly_excluded")
        if candidate.get("status") != "available":
            reasons.append("not_available")
        if candidate.get("trusted") is not True:
            reasons.append("not_explicitly_trusted")
        if capability not in _as_set(candidate.get("capabilities")):
            reasons.append("capability_not_supported")
        missing = required - _as_set(candidate.get("permissions"))
        if missing:
            reasons.append("missing_permissions:" + ",".join(sorted(missing)))
        if platform and platform not in _as_set(candidate.get("platforms")):
            reasons.append("platform_not_supported")
        if offline_required and candidate.get("offline") is not True:
            reasons.append("offline_requirement_not_met")
        priority = candidate.get("priority", 0)
        if type(priority) is not int:
            reasons.append("invalid_priority")

        if reasons:
            rejected[adapter_id] = tuple(reasons)
            continue

        # Prefer explicit user policy, then higher declared priority, then
        # offline-capable/local execution. Adapter ID is the stable tie-break.
        mode = str(candidate.get("execution_mode", ""))
        locality_rank = 0 if mode in {"local_process", "container", "wasm"} else 1
        score = (
            preference_rank.get(adapter_id, len(preference_rank) + 1),
            -priority,
            locality_rank,
            adapter_id,
        )
        eligible.append((score, adapter_id))

    eligible.sort(key=lambda item: item[0])
    if not eligible:
        return FallbackDecision(
            selected_adapter_id=None,
            status="blocked",
            considered=tuple(considered),
            rejected=rejected,
            rationale=("No candidate satisfied all capability, trust, availability, and policy constraints.",),
        )

    selected = eligible[0][1]
    return FallbackDecision(
        selected_adapter_id=selected,
        status="resolved",
        considered=tuple(considered),
        rejected=rejected,
        rationale=("Selected the highest-ranked eligible adapter; no execution was started.",),
    )
