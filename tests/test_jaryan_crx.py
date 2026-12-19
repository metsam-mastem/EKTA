import pytest

from ekta_runtime.jaryan_crx import CRXRequestError, build_recovery_plan
from ekta_runtime.jaryan_crx_registry import RegistryCatalogError, project_plugin_registry


def candidate(adapter_id="local.python", **updates):
    value = {
        "adapter_id": adapter_id,
        "status": "available",
        "trusted": True,
        "capabilities": ["DOCUMENT_EXPORT"],
        "permissions": ["filesystem.write"],
        "platforms": ["linux", "android"],
        "offline": True,
        "execution_mode": "local_process",
        "priority": 5,
    }
    value.update(updates)
    return value


def request(candidates=None, **updates):
    value = {
        "request_id": "crx-test-001",
        "capability": "DOCUMENT_EXPORT",
        "candidates": [candidate()] if candidates is None else candidates,
        "required_permissions": ["filesystem.write"],
        "platform": "android",
        "offline_required": True,
    }
    value.update(updates)
    return value


def test_resolved_plan_is_deterministic_and_never_executes():
    first = build_recovery_plan(request())
    second = build_recovery_plan(request())
    assert first == second
    assert first["status"] == "resolved"
    assert first["selected_adapter_id"] == "local.python"
    assert first["execution_started"] is False
    assert first["plan_version"] == "0.1.0"


def test_untrusted_or_unavailable_candidate_is_blocked():
    result = build_recovery_plan(request([candidate(trusted=False)]))
    assert result["status"] == "blocked"
    assert result["selected_adapter_id"] is None
    assert "not_explicitly_trusted" in result["rejected"]["local.python"]


def test_platform_permission_and_offline_constraints_are_enforced():
    result = build_recovery_plan(request([
        candidate(permissions=[], platforms=["linux"], offline=False)
    ]))
    reasons = result["rejected"]["local.python"]
    assert any(reason.startswith("missing_permissions:") for reason in reasons)
    assert "platform_not_supported" in reasons
    assert "offline_requirement_not_met" in reasons


def test_explicit_exclusion_blocks_candidate():
    result = build_recovery_plan(request(excluded_adapter_ids=["local.python"]))
    assert result["status"] == "blocked"
    assert "explicitly_excluded" in result["rejected"]["local.python"]


@pytest.mark.parametrize("payload", [
    None,
    {},
    {"request_id": "", "capability": "X", "candidates": []},
    {"request_id": "x", "capability": "", "candidates": []},
    {"request_id": "x", "capability": "X", "candidates": "not-a-list"},
    {"request_id": "x", "capability": "X", "candidates": [], "offline_required": "yes"},
])
def test_malformed_requests_fail_closed(payload):
    with pytest.raises(CRXRequestError):
        build_recovery_plan(payload)


def test_preferred_adapter_precedes_priority():
    result = build_recovery_plan(request(
        [candidate("preferred", priority=1), candidate("high-priority", priority=100)],
        preferred_adapter_ids=["preferred"],
    ))
    assert result["selected_adapter_id"] == "preferred"


def test_registry_projection_is_sorted_and_does_not_infer_trust_or_offline():
    registry = {
        "plugins": [
            {
                "plugin_id": "z.adapter",
                "status": "available",
                "capabilities": ["INSPECT", "DISCOVER"],
                "permissions": ["filesystem.read"],
                "platforms": ["linux"],
                "execution_mode": "metadata_only",
            },
            {
                "plugin_id": "a.adapter",
                "status": "research_only",
                "capabilities": ["INSPECT"],
                "permissions": [],
                "platforms": ["windows"],
                "execution_mode": "manual_handoff",
                "trust_level": "verified",
                "offline": True,
            },
        ]
    }
    projected = project_plugin_registry(registry)
    assert [item["adapter_id"] for item in projected] == ["a.adapter", "z.adapter"]
    assert projected[0]["status"] == "research_only"
    assert projected[0]["trusted"] is True
    assert projected[0]["offline"] is True
    assert projected[1]["status"] == "available"
    assert projected[1]["trusted"] is False
    assert projected[1]["offline"] is False


def test_registry_projection_rejects_duplicate_ids():
    registry = {"plugins": [
        {"plugin_id": "duplicate", "status": "available"},
        {"plugin_id": "duplicate", "status": "research_only"},
    ]}
    with pytest.raises(RegistryCatalogError, match="duplicate plugin_id"):
        project_plugin_registry(registry)


@pytest.mark.parametrize("registry", [None, {}, {"plugins": "invalid"}, {"plugins": [None]}])
def test_registry_projection_fails_closed_on_invalid_registry(registry):
    with pytest.raises(RegistryCatalogError):
        project_plugin_registry(registry)


def test_canonical_plugin_registry_loads_without_granting_implicit_trust():
    from pathlib import Path
    from ekta_runtime.jaryan_crx_registry import load_plugin_registry

    registry_path = Path(__file__).parents[1] / "orchestration" / "plugins.yml"
    projected = load_plugin_registry(registry_path)
    assert projected
    knowledge_core = next(
        item for item in projected if item["adapter_id"] == "ekta.knowledge.core"
    )
    assert knowledge_core["status"] == "available"
    assert knowledge_core["trusted"] is False
    assert knowledge_core["offline"] is False


def test_registry_loader_rejects_missing_file(tmp_path):
    from ekta_runtime.jaryan_crx_registry import load_plugin_registry

    with pytest.raises(RegistryCatalogError, match="cannot load plugin registry"):
        load_plugin_registry(tmp_path / "missing.yml")


def test_registry_backed_planning_ignores_request_injected_candidates():
    from pathlib import Path
    from ekta_runtime.jaryan_crx import build_plan_from_registry

    registry_path = Path(__file__).parents[1] / "orchestration" / "plugins.yml"
    result = build_plan_from_registry({
        "request_id": "registry-backed-001",
        "capability": "INSPECT",
        "candidates": [candidate("caller.injected")],
        "required_permissions": [],
    }, registry_path)
    assert result["status"] == "blocked"
    assert result["selected_adapter_id"] is None
    assert "caller.injected" not in result["considered"]
    assert result["execution_started"] is False


def test_execution_capability_catalog_is_schema_validated_and_descriptive():
    from pathlib import Path
    from ekta_runtime.jaryan_crx_registry import (
        find_execution_capabilities,
        load_execution_capability_catalog,
    )

    root = Path(__file__).parents[1]
    catalog = load_execution_capability_catalog(
        root / "execution-lab" / "execution-capabilities.json"
    )
    assert catalog["catalog_id"] == "EKTA-EXEC-CATALOG-0001"
    atlas_inventory = find_execution_capabilities(catalog, "EKTA-CAP-0001")
    assert len(atlas_inventory) == 1
    assert atlas_inventory[0]["execution_mode"] == "read-only"
    assert atlas_inventory[0]["verification"]["status"] == "NOT RUN"
    assert find_execution_capabilities(catalog, "UNKNOWN-CAPABILITY") == []


def test_execution_capability_catalog_rejects_invalid_document(tmp_path):
    import json
    from ekta_runtime.jaryan_crx_registry import load_execution_capability_catalog

    catalog_path = tmp_path / "catalog.json"
    schema_path = tmp_path / "schema.json"
    catalog_path.write_text(json.dumps({"catalog_id": "bad", "entries": []}))
    schema_path.write_text(json.dumps({
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "type": "object",
        "required": ["catalog_id", "entries"],
        "properties": {
            "catalog_id": {"type": "string", "pattern": "^GOOD$"},
            "entries": {"type": "array", "minItems": 1},
        },
    }))
    with pytest.raises(RegistryCatalogError, match="validation failed"):
        load_execution_capability_catalog(catalog_path, schema_path)
