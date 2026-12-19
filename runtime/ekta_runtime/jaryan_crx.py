"""JARYAN CRX planning facade over EKTA's canonical ECCS resolver.

This module is deliberately plan-only. It does not execute, install, authorize,
or contact external services.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Mapping

from .jaryan_crx_registry import load_plugin_registry

from .capability_continuity import resolve_fallback

PLAN_VERSION = "0.1.0"


class CRXRequestError(ValueError):
    """Raised when a CRX request is malformed or unsafe to plan."""


def build_recovery_plan(request: Mapping[str, Any]) -> dict[str, Any]:
    """Validate a request envelope and delegate selection to ECCS."""
    if not isinstance(request, Mapping):
        raise CRXRequestError("request must be a mapping")

    request_id = request.get("request_id")
    capability = request.get("capability")
    candidates = request.get("candidates")
    if not isinstance(request_id, str) or not request_id.strip():
        raise CRXRequestError("request_id must be a non-empty string")
    if not isinstance(capability, str) or not capability.strip():
        raise CRXRequestError("capability must be a non-empty string")
    if not isinstance(candidates, list):
        raise CRXRequestError("candidates must be a list")

    required_permissions = request.get("required_permissions", [])
    excluded = request.get("excluded_adapter_ids", [])
    preferred = request.get("preferred_adapter_ids", [])
    for field, value in (
        ("required_permissions", required_permissions),
        ("excluded_adapter_ids", excluded),
        ("preferred_adapter_ids", preferred),
    ):
        if not isinstance(value, list) or any(not isinstance(item, str) or not item for item in value):
            raise CRXRequestError(f"{field} must be a list of non-empty strings")

    platform = request.get("platform")
    if platform is not None and (not isinstance(platform, str) or not platform.strip()):
        raise CRXRequestError("platform must be null or a non-empty string")

    offline_required = request.get("offline_required", False)
    if not isinstance(offline_required, bool):
        raise CRXRequestError("offline_required must be boolean")

    decision = resolve_fallback(
        capability.strip(),
        candidates,
        required_permissions=required_permissions,
        platform=platform,
        offline_required=offline_required,
        excluded_adapter_ids=excluded,
        preferred_adapter_ids=preferred,
    )
    return {
        "request_id": request_id,
        "capability": capability.strip(),
        "status": decision.status,
        "selected_adapter_id": decision.selected_adapter_id,
        "considered": list(decision.considered),
        "rejected": {key: list(value) for key, value in decision.rejected.items()},
        "rationale": list(decision.rationale),
        "execution_started": False,
        "plan_version": PLAN_VERSION,
    }


def plan_from_json(data: Mapping[str, Any]) -> dict[str, Any]:
    """Stable public alias for integrations."""
    return build_recovery_plan(data)


def build_plan_from_registry(
    request: Mapping[str, Any], registry_path: str | Path
) -> dict[str, Any]:
    """Build a plan using only candidates projected from the canonical registry.

    Any caller-supplied candidates are replaced by the read-only registry
    projection so request payloads cannot inject adapter metadata.
    """
    if not isinstance(request, Mapping):
        raise CRXRequestError("request must be a mapping")
    normalized_request = dict(request)
    normalized_request["candidates"] = load_plugin_registry(registry_path)
    return build_recovery_plan(normalized_request)
