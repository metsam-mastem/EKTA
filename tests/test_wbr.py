import hashlib
import json
import zipfile
from pathlib import Path

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from ekta_runtime.wbr import (
    WBRValidationError,
    build_artifact_bundle,
    create_wbr_router,
    validate_task,
)


def sample_task(**overrides):
    task = {
        "schema_version": "1.0.0",
        "task_id": "wbr-demo-001",
        "runtime_mode": "offline",
        "operation": "package_text_files",
        "objective": "Create a small reproducible artifact bundle",
        "files": {"README.md": "# WBR demo\n", "src/main.py": "print('safe')\n"},
        "acceptance_criteria": ["ZIP contains the declared files", "SHA-256 values are recorded"],
    }
    task.update(overrides)
    return task


def test_builds_zip_with_manifest_and_digest(tmp_path):
    result = build_artifact_bundle(sample_task(), tmp_path)
    artifact = tmp_path / result["artifact"]["uri"]

    assert result["status"] == "PASS"
    assert artifact.is_file()
    assert hashlib.sha256(artifact.read_bytes()).hexdigest() == result["artifact"]["sha256"]
    with zipfile.ZipFile(artifact) as bundle:
        assert bundle.read("README.md") == b"# WBR demo\n"
        manifest = json.loads(bundle.read("_wbr/manifest.json"))
    assert manifest["task_id"] == "wbr-demo-001"
    assert len(manifest["files"]) == 2


@pytest.mark.parametrize("bad_path", ["../escape.txt", "/absolute.txt", "a\\b.txt", "C:/drive.txt", ".", "a//b.txt", "a/"])
def test_rejects_unsafe_artifact_paths(tmp_path, bad_path):
    task = sample_task(files={bad_path: "no"})
    with pytest.raises(WBRValidationError):
        build_artifact_bundle(task, tmp_path)
    assert list(tmp_path.iterdir()) == []


def test_rejects_unimplemented_operations():
    with pytest.raises(WBRValidationError, match="Only package_text_files"):
        validate_task(sample_task(operation="execute_shell"))


def test_rejects_duplicate_case_insensitive_paths():
    with pytest.raises(WBRValidationError, match="Duplicate"):
        validate_task(sample_task(files={"Readme.md": "a", "README.md": "b"}))


def test_does_not_overwrite_existing_task_artifact(tmp_path):
    build_artifact_bundle(sample_task(), tmp_path)
    with pytest.raises(WBRValidationError, match="already exists"):
        build_artifact_bundle(sample_task(), tmp_path)


def test_api_requires_bearer_token_and_returns_bundle(tmp_path):
    app = FastAPI()
    app.include_router(create_wbr_router(tmp_path, "x" * 40))
    client = TestClient(app)

    denied = client.post("/api/v1/wbr/jobs", json=sample_task())
    assert denied.status_code == 401

    accepted = client.post(
        "/api/v1/wbr/jobs",
        json=sample_task(),
        headers={"Authorization": "Bearer " + "x" * 40},
    )
    assert accepted.status_code == 200
    assert accepted.json()["status"] == "PASS"
    download_path = accepted.json()["artifact"]["download_path"]
    denied_download = client.get(download_path)
    assert denied_download.status_code == 401
    downloaded = client.get(download_path, headers={"Authorization": "Bearer " + "x" * 40})
    assert downloaded.status_code == 200
    assert downloaded.content.startswith(b"PK")


def test_api_fails_closed_without_configured_token(tmp_path):
    app = FastAPI()
    app.include_router(create_wbr_router(tmp_path, None))
    response = TestClient(app).post("/api/v1/wbr/jobs", json=sample_task())
    assert response.status_code == 503
