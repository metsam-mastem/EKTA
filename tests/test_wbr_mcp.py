import hashlib
import json

import pytest

from ekta_runtime import wbr_mcp


def sample_task():
    return {
        "schema_version": "1.0.0",
        "task_id": "wbr-mcp-001",
        "runtime_mode": "offline",
        "operation": "package_text_files",
        "objective": "Create a local MCP artifact for inspection",
        "files": {"README.md": "# MCP\n"},
        "acceptance_criteria": ["Artifact can be inspected"],
    }


def test_mcp_generate_and_inspect_artifact(tmp_path, monkeypatch):
    root = tmp_path / "artifacts"
    monkeypatch.setattr(wbr_mcp, "ARTIFACT_ROOT", root)

    created = wbr_mcp.wbr_generate_artifact(sample_task())
    inspected = wbr_mcp.wbr_inspect_artifact("wbr-mcp-001")

    assert created["status"] == "PASS"
    assert inspected["verified"] is True
    assert inspected["sha256"] == hashlib.sha256((root / "wbr-mcp-001.zip").read_bytes()).hexdigest()
    assert inspected["manifest"]["task_id"] == "wbr-mcp-001"


def test_mcp_inspection_rejects_invalid_task_id(tmp_path, monkeypatch):
    monkeypatch.setattr(wbr_mcp, "ARTIFACT_ROOT", tmp_path)
    with pytest.raises(ValueError, match="Invalid task_id"):
        wbr_mcp.wbr_inspect_artifact("../escape")
