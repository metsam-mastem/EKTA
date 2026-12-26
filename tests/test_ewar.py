import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from ekta_runtime.ewar import (
    EWAInvocationError,
    create_ewar_router,
    invoke_operation,
    list_capabilities,
)


def test_catalog_exposes_existing_subsystem_boundaries():
    catalog = list_capabilities()
    ids = {item["operation_id"] for item in catalog["operations"]}
    assert "android_forge.doctor" in ids
    assert "android_forge.engines.list" in ids
    assert "uapge.engines.list" in ids
    assert "wbr.package_text_files" in ids
    assert catalog["execution_policy"] == "allowlist_only"


def test_read_only_invocation_returns_android_environment_report():
    result = invoke_operation("android_forge.doctor", {})
    assert result["operation_id"] == "android_forge.doctor"
    assert result["status"] == "INSPECTED"
    assert "tools" in result["output"]


def test_unknown_operation_is_rejected():
    with pytest.raises(EWAInvocationError):
        invoke_operation("shell.exec", {"command": "echo unsafe"})


def test_write_operation_is_not_exposed_through_inspection_gateway():
    with pytest.raises(EWAInvocationError):
        invoke_operation("uapge.web.generate", {"destination": "/tmp/output"})


def test_non_object_arguments_are_rejected():
    with pytest.raises(EWAInvocationError):
        invoke_operation("uapge.engines.list", [])


def test_unexpected_api_fields_are_rejected(tmp_path):
    app = FastAPI()
    app.include_router(create_ewar_router(tmp_path, "k" * 40))
    client = TestClient(app, client=("127.0.0.1", 1234))
    response = client.post(
        "/api/v1/ewar/invoke",
        json={"operation_id": "uapge.engines.list", "arguments": {}, "approval": True},
        headers={"Authorization": "Bearer " + "k" * 40},
    )
    assert response.status_code == 422


def test_router_requires_authentication_and_loopback(tmp_path):
    app = FastAPI()
    app.include_router(create_ewar_router(tmp_path, "k" * 40))
    client = TestClient(app, client=("127.0.0.1", 1234))
    denied = client.post("/api/v1/ewar/invoke", json={"operation_id": "uapge.engines.list", "arguments": {}})
    assert denied.status_code == 401
    accepted = client.post(
        "/api/v1/ewar/invoke",
        json={"operation_id": "uapge.engines.list", "arguments": {}},
        headers={"Authorization": "Bearer " + "k" * 40},
    )
    assert accepted.status_code == 200
    assert accepted.json()["status"] == "INSPECTED"


def test_router_rejects_non_loopback_clients(tmp_path):
    app = FastAPI()
    app.include_router(create_ewar_router(tmp_path, "k" * 40))
    client = TestClient(app, client=("10.0.0.8", 1234))
    response = client.get(
        "/api/v1/ewar/capabilities",
        headers={"Authorization": "Bearer " + "k" * 40},
    )
    assert response.status_code == 403


def test_router_fails_closed_without_token(tmp_path):
    app = FastAPI()
    app.include_router(create_ewar_router(tmp_path, None))
    client = TestClient(app, client=("127.0.0.1", 1234))
    response = client.get("/api/v1/ewar/capabilities")
    assert response.status_code == 503


def test_main_runtime_mounts_ewar_routes():
    from ekta_runtime.api import app as runtime_app

    paths = {getattr(route, "path", "") for route in runtime_app.routes}
    assert "/api/v1/ewar/capabilities" in paths
    assert "/api/v1/ewar/invoke" in paths
    assert "/hexa" in paths
