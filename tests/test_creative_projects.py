import json
from pathlib import Path

import pytest

from ekta_runtime.creative_projects import (
    CreativeProjectConflict,
    CreativeProjectError,
    CreativeProjectNotFound,
    CreativeProjectStore,
)


ROOT = Path(__file__).resolve().parents[1]


def project(project_id="studio.demo"):
    return {
        "subsystem_id": "EKTA-JARYAN-CS",
        "project_id": project_id,
        "version": "0.1.0",
        "title": "Demo project",
        "status": "DRAFT",
        "runtime_topology": "HYBRID",
        "autonomy_mode": "PLAN_ONLY",
        "created_at": "2026-12-11T10:00:00Z",
    }


@pytest.fixture
def store(tmp_path):
    (tmp_path / "schemas").mkdir()
    schema = ROOT / "schemas" / "creative-studio-project.schema.json"
    (tmp_path / "schemas" / schema.name).write_text(
        schema.read_text(encoding="utf-8"), encoding="utf-8"
    )
    return CreativeProjectStore(tmp_path)


def test_create_and_read_project(store):
    created = store.create(project())
    loaded = store.get("studio.demo")
    assert created["revision"] == 1
    assert loaded["revision"] == 1
    assert loaded["project"]["title"] == "Demo project"


def test_duplicate_project_is_conflict(store):
    store.create(project())
    with pytest.raises(CreativeProjectConflict):
        store.create(project())


def test_update_requires_current_revision_and_increments(store):
    store.create(project())
    updated = store.update(
        "studio.demo", {"title": "Revised title"}, expected_revision=1
    )
    assert updated["revision"] == 2
    assert updated["project"]["title"] == "Revised title"
    with pytest.raises(CreativeProjectConflict, match="Revision conflict"):
        store.update("studio.demo", {"title": "Stale"}, expected_revision=1)


def test_project_identity_and_creation_time_are_immutable(store):
    store.create(project())
    with pytest.raises(CreativeProjectError, match="immutable"):
        store.update("studio.demo", {"project_id": "studio.other"}, expected_revision=1)
    with pytest.raises(CreativeProjectError, match="immutable"):
        store.update("studio.demo", {"created_at": "2020-01-01T00:00:00Z"}, expected_revision=1)


def test_invalid_project_and_path_ids_are_rejected(store):
    invalid = project("../escape")
    with pytest.raises(CreativeProjectError):
        store.create(invalid)
    with pytest.raises(CreativeProjectError):
        store.get("../escape")


def test_missing_project_is_not_found(store):
    with pytest.raises(CreativeProjectNotFound):
        store.get("studio.none")


def test_symlinked_storage_directory_is_rejected(tmp_path):
    root = tmp_path / "repo"
    root.mkdir()
    (root / "schemas").mkdir()
    schema = ROOT / "schemas" / "creative-studio-project.schema.json"
    (root / "schemas" / schema.name).write_text(schema.read_text(encoding="utf-8"))
    outside = tmp_path / "outside"
    outside.mkdir()
    (root / ".ekta").symlink_to(outside, target_is_directory=True)
    store = CreativeProjectStore(root)
    with pytest.raises(CreativeProjectError, match="Symlinked"):
        store.create(project())
