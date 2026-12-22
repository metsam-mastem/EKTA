import json

import pytest

from ekta_runtime.agent_factory import AgentFactory, AgentFactoryError, AgentRegistry, AgentRuntime


def test_registry_loads_existing_profiles():
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    profiles = AgentRegistry(root).load()
    assert "ekta.orchestrator" in profiles
    assert profiles["ekta.developer"]["status"] == "registered"


@pytest.mark.parametrize("kind", ["agent", "bot", "script", "workflow"])
def test_factory_generates_non_executable_artifact_descriptors(kind):
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    artifact = AgentFactory(root).generate(kind, "Example Worker", "Perform a bounded example task.")
    assert artifact["artifact_kind"] == kind
    assert artifact["execution_enabled"] is False
    assert artifact["status"] == "proposed"


def test_factory_rejects_unknown_kind_and_invalid_name():
    from pathlib import Path
    factory = AgentFactory(Path(__file__).resolve().parents[1])
    with pytest.raises(AgentFactoryError):
        factory.generate("daemon", "bad", "A valid purpose.")
    with pytest.raises(AgentFactoryError):
        factory.generate("agent", "../escape", "A valid purpose.")


def test_runtime_plans_matching_agent_without_execution():
    from pathlib import Path
    runtime = AgentRuntime(Path(__file__).resolve().parents[1])
    plan = runtime.plan("Inspect a schema", ["INSPECT"])
    assert plan["status"] == "PLANNED"
    assert plan["agent_id"] == "ekta.data"
    assert plan["execution_enabled"] is False


def test_runtime_blocks_unmatched_capability():
    from pathlib import Path
    runtime = AgentRuntime(Path(__file__).resolve().parents[1])
    plan = runtime.plan("Flash a device", ["FLASH"])
    assert plan["status"] == "BLOCKED"
    assert plan["agent_id"] is None


def test_runtime_rejects_unknown_capability():
    from pathlib import Path
    runtime = AgentRuntime(Path(__file__).resolve().parents[1])
    with pytest.raises(AgentFactoryError):
        runtime.plan("Do work", ["ROOT_ACCESS"])
