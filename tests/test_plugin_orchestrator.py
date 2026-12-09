from pathlib import Path

import pytest

from ekta_runtime.plugin_orchestrator import (
    PluginRegistry,
    PluginRegistryError,
    WorkflowPlanner,
)


def test_repository_plugin_registry_loads_and_is_deny_by_default():
    root = Path(__file__).resolve().parents[1]
    registry = PluginRegistry(root)
    plugins = registry.load()
    assert "ekta.knowledge.core" in plugins
    assert plugins["altium.designer.adapter"]["status"] == "research_only"
    assert plugins["arduino.cli.adapter"]["status"] == "research_only"


def test_planner_creates_deterministic_parallel_waves():
    plugins = {
        "reader": {"status": "available", "capabilities": ["INSPECT"]},
    }
    planner = WorkflowPlanner(plugins)
    result = planner.plan([
        {"task_id": "a", "plugin_id": "reader", "capability": "INSPECT"},
        {"task_id": "b", "plugin_id": "reader", "capability": "INSPECT"},
        {"task_id": "c", "plugin_id": "reader", "capability": "INSPECT", "depends_on": ["a", "b"]},
    ], granted_capabilities={"INSPECT"})
    assert result["waves"] == [["a", "b"], ["c"]]
    assert result["summary"] == {"total": 3, "planned": 3, "blocked": 0}
    assert result["execution_enabled"] is False


def test_planner_blocks_unavailable_plugin_and_ungranted_capability():
    planner = WorkflowPlanner({
        "external": {"status": "research_only", "capabilities": ["FLASH"]},
    })
    result = planner.plan([
        {"task_id": "flash", "plugin_id": "external", "capability": "FLASH"},
    ])
    assert result["tasks"][0]["status"] == "BLOCKED"
    assert "plugin_status_research_only" in result["tasks"][0]["block_reasons"]
    assert "capability_not_granted" in result["tasks"][0]["block_reasons"]
    assert "human_approval_required" in result["tasks"][0]["block_reasons"]


def test_planner_requires_approval_for_sensitive_capabilities():
    planner = WorkflowPlanner({
        "device": {"status": "available", "capabilities": ["DEVICE_CONTROL"]},
    })
    blocked = planner.plan([
        {"task_id": "gpio", "plugin_id": "device", "capability": "DEVICE_CONTROL"},
    ], granted_capabilities={"DEVICE_CONTROL"})
    assert "human_approval_required" in blocked["tasks"][0]["block_reasons"]
    approved = planner.plan([
        {"task_id": "gpio", "plugin_id": "device", "capability": "DEVICE_CONTROL"},
    ], granted_capabilities={"DEVICE_CONTROL"}, approved_task_ids={"gpio"})
    assert approved["tasks"][0]["status"] == "PLANNED"


def test_planner_rejects_unknown_dependencies_and_cycles():
    planner = WorkflowPlanner({})
    with pytest.raises(PluginRegistryError, match="Unknown dependency"):
        planner.plan([{"task_id": "a", "depends_on": ["missing"]}])
    with pytest.raises(PluginRegistryError, match="cycle"):
        planner.plan([
            {"task_id": "a", "depends_on": ["b"]},
            {"task_id": "b", "depends_on": ["a"]},
        ])


def test_plugin_registry_manifests_validate_against_schema():
    root = Path(__file__).resolve().parents[1]
    plugins = PluginRegistry(root).load()
    assert len(plugins) >= 6
    assert plugins["ekta.hes.workflow-planner"]["status"] == "available"


def test_plugin_registry_api_is_read_only():
    from fastapi.testclient import TestClient
    from ekta_runtime.api import app

    client = TestClient(app)
    response = client.get("/api/v1/plugins")
    assert response.status_code == 200
    payload = response.json()
    assert payload["execution_enabled"] is False
    assert payload["policy"] == "deny_by_default"
    assert payload["count"] >= 6


def test_plugin_plan_api_returns_parallel_preview_without_execution():
    from fastapi.testclient import TestClient
    from ekta_runtime.api import app

    client = TestClient(app)
    response = client.post("/api/v1/plugins/plan", json={
        "tasks": [
            {"task_id": "research-a", "plugin_id": "ekta.knowledge.core", "capability": "INSPECT"},
            {"task_id": "research-b", "plugin_id": "ekta.knowledge.core", "capability": "VIEW"},
            {"task_id": "synthesis", "plugin_id": "ekta.hes.workflow-planner", "capability": "INSPECT", "depends_on": ["research-a", "research-b"]},
        ],
        "granted_capabilities": ["INSPECT", "VIEW"],
    })
    assert response.status_code == 200
    payload = response.json()
    assert payload["waves"] == [["research-a", "research-b"], ["synthesis"]]
    assert payload["execution_enabled"] is False
    assert payload["summary"]["planned"] == 0
    assert payload["summary"]["blocked"] == 3


def test_plugin_plan_api_rejects_malformed_payload():
    from fastapi.testclient import TestClient
    from ekta_runtime.api import app

    client = TestClient(app)
    response = client.post("/api/v1/plugins/plan", json={"tasks": "not-a-list"})
    assert response.status_code == 400
