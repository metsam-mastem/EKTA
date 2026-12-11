import asyncio
from pathlib import Path

import httpx
import pytest
from fastapi import FastAPI

from ekta_runtime.creative_projects import CreativeProjectStore
from ekta_runtime.creative_studio_api import router


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def app(tmp_path):
    (tmp_path / "schemas").mkdir()
    schema = ROOT / "schemas" / "creative-studio-project.schema.json"
    (tmp_path / "schemas" / schema.name).write_text(
        schema.read_text(encoding="utf-8"), encoding="utf-8"
    )
    application = FastAPI()
    application.include_router(router)
    application.state.creative_project_store = CreativeProjectStore(tmp_path)
    return application


def request(app, method, path, **kwargs):
    async def perform():
        transport = httpx.ASGITransport(app=app, client=("127.0.0.1", 50123))
        async with httpx.AsyncClient(transport=transport, base_url="http://testserver") as client:
            return await client.request(method, path, **kwargs)
    return asyncio.run(perform())


def project(project_id="studio.api"):
    return {
        "subsystem_id": "EKTA-JARYAN-CS",
        "project_id": project_id,
        "version": "0.1.0",
        "title": "API project",
        "status": "DRAFT",
        "runtime_topology": "HYBRID",
        "autonomy_mode": "PLAN_ONLY",
        "created_at": "2026-12-11T10:00:00Z",
    }


def test_api_create_read_and_revision_checked_update(app):
    created = request(app, "POST", "/api/v1/creative-studio/projects", json={"project": project()})
    assert created.status_code == 201
    assert created.json()["revision"] == 1

    loaded = request(app, "GET", "/api/v1/creative-studio/projects/studio.api")
    assert loaded.status_code == 200
    assert loaded.json()["project"]["title"] == "API project"

    updated = request(
        app, "PATCH", "/api/v1/creative-studio/projects/studio.api",
        json={"expected_revision": 1, "changes": {"title": "Updated"}},
    )
    assert updated.status_code == 200
    assert updated.json()["revision"] == 2


def test_api_maps_conflict_and_missing_record(app):
    request(app, "POST", "/api/v1/creative-studio/projects", json={"project": project()})
    stale = request(
        app, "PATCH", "/api/v1/creative-studio/projects/studio.api",
        json={"expected_revision": 7, "changes": {"title": "Stale"}},
    )
    assert stale.status_code == 409

    missing = request(app, "GET", "/api/v1/creative-studio/projects/studio.missing")
    assert missing.status_code == 404


def test_api_rejects_invalid_project_and_non_integer_revision(app):
    invalid = project()
    invalid["unexpected"] = True
    response = request(app, "POST", "/api/v1/creative-studio/projects", json={"project": invalid})
    assert response.status_code == 422

    invalid_revision = request(
        app, "PATCH", "/api/v1/creative-studio/projects/studio.api",
        json={"expected_revision": True, "changes": {"title": "Invalid"}},
    )
    assert invalid_revision.status_code == 422


def test_api_rejects_cross_origin_mutation(app):
    response = request(
        app, "POST", "/api/v1/creative-studio/projects",
        json={"project": project()},
        headers={"Origin": "https://attacker.invalid", "Sec-Fetch-Site": "cross-site"},
    )
    assert response.status_code == 403
