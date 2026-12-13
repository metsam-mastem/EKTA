import asyncio
from pathlib import Path

import httpx
import pytest
from fastapi import FastAPI

from ekta_runtime.content_operations import ContentStore
from ekta_runtime.content_operations_api import router

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def app(tmp_path):
    (tmp_path / "schemas").mkdir()
    schema = ROOT / "schemas" / "content-item.schema.json"
    (tmp_path / "schemas" / schema.name).write_text(schema.read_text(encoding="utf-8"), encoding="utf-8")
    application = FastAPI()
    application.include_router(router)
    application.state.content_operations_store = ContentStore(tmp_path)
    return application


def request(app, method, path, **kwargs):
    async def perform():
        transport = httpx.ASGITransport(app=app, client=("127.0.0.1", 50123))
        async with httpx.AsyncClient(transport=transport, base_url="http://testserver") as client:
            return await client.request(method, path, **kwargs)
    return asyncio.run(perform())


def item():
    return {
        "schema_version": "0.1.0", "content_id": "CODE-CNT-TEST-001",
        "title": "First post", "content_type": "social_post",
        "lifecycle_state": "draft", "revision": 1,
        "created_at": "2026-12-12T10:00:00Z", "updated_at": "2026-12-12T10:00:00Z",
        "language": "fa", "variants": [], "source_refs": [], "tags": []
    }


def test_create_read_update_and_revision_history(app):
    created = request(app, "POST", "/api/v1/content-operations/items", json={"item": item()})
    assert created.status_code == 201
    assert created.json()["revision"] == 1
    updated = request(app, "PATCH", "/api/v1/content-operations/items/CODE-CNT-TEST-001",
                      json={"expected_revision": 1, "changes": {"title": "Updated"}})
    assert updated.status_code == 200
    assert updated.json()["revision"] == 2
    assert request(app, "GET", "/api/v1/content-operations/items/CODE-CNT-TEST-001").json()["item"]["title"] == "Updated"
    history = request(app, "GET", "/api/v1/content-operations/items/CODE-CNT-TEST-001/revisions")
    assert history.status_code == 200
    assert [entry["revision"] for entry in history.json()["revisions"]] == [1, 2]
    assert history.json()["revisions"][1]["item"]["title"] == "Updated"


def test_rejects_invalid_item_stale_revision_and_cross_origin(app):
    forged_revision = item()
    forged_revision["revision"] = 7
    normalized = request(app, "POST", "/api/v1/content-operations/items", json={"item": forged_revision})
    assert normalized.status_code == 201
    assert normalized.json()["revision"] == 1
    assert normalized.json()["item"]["revision"] == 1
    invalid = item()
    invalid["unexpected"] = True
    assert request(app, "POST", "/api/v1/content-operations/items", json={"item": invalid}).status_code == 422
    request(app, "POST", "/api/v1/content-operations/items", json={"item": item()})
    stale = request(app, "PATCH", "/api/v1/content-operations/items/CODE-CNT-TEST-001",
                    json={"expected_revision": 9, "changes": {"title": "stale"}})
    assert stale.status_code == 409
    cross = request(app, "POST", "/api/v1/content-operations/items", json={"item": item()},
                    headers={"Origin": "https://attacker.invalid", "Sec-Fetch-Site": "cross-site"})
    assert cross.status_code == 403
