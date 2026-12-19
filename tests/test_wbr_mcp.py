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


def test_mcp_remote_proxy_posts_task_and_inspects_download(tmp_path, monkeypatch):
    from ekta_runtime.wbr import build_artifact_bundle

    task = sample_task()
    built = build_artifact_bundle(task, tmp_path)
    archive_bytes = (tmp_path / built["artifact"]["uri"]).read_bytes()
    calls = []

    monkeypatch.setenv("WBR_REMOTE_URL", "https://wbr.example.test")
    monkeypatch.setenv("WBR_API_TOKEN", "z" * 40)

    def fake_request(path, token, payload=None):
        calls.append((path, token, payload))
        if payload is not None:
            return json.dumps({
                "task_id": task["task_id"],
                "status": "PASS",
                "artifact": {
                    "download_path": f"/api/v1/wbr/artifacts/{task['task_id']}",
                    "uri": f"{task['task_id']}.zip",
                    "sha256": built["artifact"]["sha256"],
                },
            }).encode("utf-8")
        return archive_bytes

    monkeypatch.setattr(wbr_mcp, "_remote_request", fake_request)
    generated = wbr_mcp.wbr_generate_artifact(task)
    inspected = wbr_mcp.wbr_inspect_artifact(task["task_id"])

    assert generated["artifact"]["remote_url"] == f"https://wbr.example.test/api/v1/wbr/artifacts/{task['task_id']}"
    assert inspected["verified"] is True
    assert inspected["sha256"] == built["artifact"]["sha256"]
    assert calls[0][1] == "z" * 40


def test_mcp_remote_mode_requires_token(tmp_path, monkeypatch):
    monkeypatch.setenv("WBR_REMOTE_URL", "https://wbr.example.test")
    monkeypatch.delenv("WBR_API_TOKEN", raising=False)
    with pytest.raises(RuntimeError, match="WBR_API_TOKEN"):
        wbr_mcp.wbr_generate_artifact(sample_task())
