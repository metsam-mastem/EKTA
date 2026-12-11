from ekta_runtime.capability_continuity import resolve_fallback


def candidate(adapter_id="python.local", **overrides):
    value = {
        "adapter_id": adapter_id,
        "status": "available",
        "trusted": True,
        "capabilities": ["DATA_ANALYSIS"],
        "permissions": ["filesystem.read"],
        "platforms": ["linux", "android"],
        "offline": True,
        "execution_mode": "local_process",
        "priority": 10,
    }
    value.update(overrides)
    return value


def test_selects_available_trusted_compatible_candidate():
    decision = resolve_fallback(
        "DATA_ANALYSIS",
        [candidate("python.local"), candidate("duckdb.local", priority=5)],
        required_permissions=["filesystem.read"],
        platform="android",
    )
    assert decision.status == "resolved"
    assert decision.selected_adapter_id == "python.local"


def test_rejects_candidate_without_explicit_trust():
    decision = resolve_fallback(
        "DATA_ANALYSIS",
        [candidate(trusted=False)],
    )
    assert decision.status == "blocked"
    assert "not_explicitly_trusted" in decision.rejected["python.local"]


def test_rejects_missing_permissions_and_unsupported_platform():
    decision = resolve_fallback(
        "DATA_ANALYSIS",
        [candidate(permissions=[], platforms=["linux"])],
        required_permissions=["filesystem.read"],
        platform="android",
    )
    reasons = decision.rejected["python.local"]
    assert any(reason.startswith("missing_permissions:") for reason in reasons)
    assert "platform_not_supported" in reasons


def test_offline_requirement_is_enforced():
    decision = resolve_fallback(
        "DATA_ANALYSIS",
        [candidate(offline=False)],
        offline_required=True,
    )
    assert decision.status == "blocked"
    assert "offline_requirement_not_met" in decision.rejected["python.local"]


def test_explicit_preference_precedes_priority():
    decision = resolve_fallback(
        "DATA_ANALYSIS",
        [candidate("duckdb.local", priority=100), candidate("python.local", priority=1)],
        preferred_adapter_ids=["python.local"],
    )
    assert decision.selected_adapter_id == "python.local"


def test_excluded_candidate_is_not_selected():
    decision = resolve_fallback(
        "DATA_ANALYSIS",
        [candidate("python.local")],
        excluded_adapter_ids=["python.local"],
    )
    assert decision.status == "blocked"
    assert "explicitly_excluded" in decision.rejected["python.local"]


def test_tie_break_is_deterministic():
    candidates = [candidate("z.adapter"), candidate("a.adapter")]
    first = resolve_fallback("DATA_ANALYSIS", candidates)
    second = resolve_fallback("DATA_ANALYSIS", reversed(candidates))
    assert first.selected_adapter_id == second.selected_adapter_id == "a.adapter"


def test_resolution_never_claims_to_execute():
    decision = resolve_fallback("DATA_ANALYSIS", [candidate()])
    assert decision.status == "resolved"
    assert "no execution was started" in decision.rationale[0]


def test_rejects_malformed_priority_metadata():
    decision = resolve_fallback(
        "DATA_ANALYSIS",
        [candidate(priority="highest")],
    )
    assert decision.status == "blocked"
    assert "invalid_priority" in decision.rejected["python.local"]
