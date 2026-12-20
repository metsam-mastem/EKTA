import json
from pathlib import Path

from ekta_runtime.capability_fabric import CapabilityFabric


def test_seed_registry_context_workspace_and_artifact(tmp_path: Path):
    root = tmp_path / "repo"
    (root / "registry").mkdir(parents=True)
    (root / "registry" / "capabilities.json").write_text(json.dumps({
        "records": [{"id": "test.engine", "name": "Test", "kind": "engine", "version": "1.0", "status": "ready"}]
    }), encoding="utf-8")
    fabric = CapabilityFabric(root)
    assert fabric.get_capability("test.engine")["name"] == "Test"
    context = fabric.save_context("test.engine", {"goal": "test"})
    workspace = fabric.create_workspace("test.engine", "test workspace")
    artifact = fabric.write_artifact("test.engine", "result.txt", "hello")
    assert context["id"].startswith("ctx-")
    assert (root / workspace["path"]).is_dir()
    assert (root / artifact["path"]).read_text(encoding="utf-8") == "hello"


def test_unbound_capability_is_blocked_not_fake_success(tmp_path: Path):
    root = tmp_path / "repo"
    (root / "registry").mkdir(parents=True)
    (root / "registry" / "capabilities.json").write_text(json.dumps({
        "records": [{"id": "test.engine", "name": "Test", "kind": "engine", "version": "1.0", "status": "ready"}]
    }), encoding="utf-8")
    fabric = CapabilityFabric(root)
    result = fabric.run("test.engine", {"x": 1})
    assert result["status"] == "blocked"

def test_temp_storage_and_context_listing(tmp_path: Path):
    root = tmp_path / "repo"
    (root / "registry").mkdir(parents=True)
    (root / "registry" / "capabilities.json").write_text('{"records":[]}', encoding="utf-8")
    fabric = CapabilityFabric(root)
    fabric.save_context("sample.engine", {"intent": "build"})
    temp = fabric.write_temp("scratch.txt", "ephemeral")
    assert (root / temp["path"]).read_text(encoding="utf-8") == "ephemeral"
    assert fabric.list_contexts("sample.engine")[0]["payload"]["intent"] == "build"
