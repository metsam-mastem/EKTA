"""FastAPI entry point for the EKTA local-first knowledge runtime."""
from __future__ import annotations

import os
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from .repository import AtlasRepository
from .eid import EIDRepository
from .workspace import Workspace, WorkspaceError
from .upds_registry import DocumentRegistry, RegistryError
from .embedded import EmbeddedWorkbench, EmbeddedDataError

DEFAULT_ROOT = Path(os.environ.get("EKTA_ROOT", Path(__file__).resolve().parents[2]))
repository = AtlasRepository(DEFAULT_ROOT)
eid_repository = EIDRepository(DEFAULT_ROOT)
workspace = Workspace(DEFAULT_ROOT)
upds_registry = DocumentRegistry(DEFAULT_ROOT)
embedded_workbench = EmbeddedWorkbench(DEFAULT_ROOT)

app = FastAPI(
    title="EKTA Knowledge Runtime",
    version="0.2.0",
    description="Local-first EKTA workbench with safe staged workspace operations.",
)


@app.get("/health", tags=["system"])
def health() -> dict:
    return {"status": "ok", "runtime": "ekta", "version": "0.2.0"}


@app.get("/api/v1/eid/taxonomy", tags=["eid"])
def eid_taxonomy() -> dict:
    return {
        "component_classes": eid_repository.component_taxonomy,
        "package_families": eid_repository.package_taxonomy,
    }


@app.get("/api/v1/eid/cases", tags=["eid"])
def eid_cases(
    q: str | None = Query(default=None, max_length=200),
    status: str | None = Query(default=None, max_length=40),
) -> dict:
    items = eid_repository.list_cases(query=q, status=status)
    return {"items": items, "count": len(items)}


@app.get("/api/v1/eid/cases/{case_id}", tags=["eid"])
def eid_case(case_id: str) -> dict:
    item = eid_repository.get_case(case_id)
    if item is None:
        raise HTTPException(status_code=404, detail="EID case not found")
    return item


@app.get("/api/v1/overview", tags=["atlas"])
def overview() -> dict:
    return repository.overview()


@app.get("/api/v1/search", tags=["search"])
def search(
    q: str = Query(default="", max_length=500),
    domain: str | None = None,
    layer: str | None = None,
    knowledge_type: str | None = None,
    status: str | None = None,
    kind: str | None = None,
    territory: str | None = None,
    limit: int = Query(default=30, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
) -> dict:
    return repository.search(
        q, domain=domain, layer=layer, knowledge_type=knowledge_type,
        status=status, kind=kind, territory=territory, limit=limit, offset=offset,
    )


@app.get("/api/v1/facets", tags=["search"])
def facets() -> dict:
    return repository.facets()


@app.get("/api/v1/documents/{document_id}", tags=["documents"])
def document(document_id: str) -> dict:
    item = repository.get_document(document_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Document not found")
    return item


@app.get("/api/v1/concepts", tags=["concepts"])
def concepts(
    q: str | None = Query(default=None, max_length=200),
    domain: str | None = None,
    layer: str | None = None,
    status: str | None = None,
) -> dict:
    items = repository.list_concepts(q, domain, layer, status)
    return {"items": items, "count": len(items)}


@app.get("/api/v1/concepts/{concept_id}", tags=["concepts"])
def concept(concept_id: str) -> dict:
    item = repository.get_concept(concept_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Concept not found")
    return item


@app.get("/api/v1/taxonomy", tags=["taxonomy"])
def taxonomy() -> dict:
    return repository.taxonomy()


@app.get("/api/v1/graph", tags=["graph"])
def graph(
    resolved_only: bool = False,
    predicate: str | None = None,
) -> dict:
    data = repository.graph_data
    edges = data["edges"]
    if resolved_only:
        edges = [edge for edge in edges if edge["status"] == "resolved"]
    if predicate:
        edges = [edge for edge in edges if edge["predicate"] == predicate]
    return {**data, "edges": edges, "returned_edge_count": len(edges)}


@app.get("/api/v1/upds/documents", tags=["upds"])
def upds_documents() -> dict:
    try:
        items = upds_registry.list_documents()
    except RegistryError as exc:
        raise HTTPException(status_code=503, detail="UPDS registry validation failed") from exc
    return {"items": items, "count": len(items)}


@app.get("/api/v1/upds/documents/{document_id}", tags=["upds"])
def upds_document(document_id: str) -> dict:
    try:
        item = upds_registry.get_document(document_id)
    except RegistryError as exc:
        raise HTTPException(status_code=503, detail="UPDS registry validation failed") from exc
    if item is None:
        raise HTTPException(status_code=404, detail="UPDS document not found")
    return item


WEB_ROOT = DEFAULT_ROOT / "runtime" / "web"
if WEB_ROOT.exists():
    app.mount("/assets", StaticFiles(directory=WEB_ROOT), name="assets")

    @app.get("/", include_in_schema=False)
    def home():
        return FileResponse(WEB_ROOT / "index.html")


@app.get("/api/v1/workspace/self-test", tags=["workspace"])
def workspace_self_test() -> dict:
    return workspace.self_test()


@app.get("/api/v1/workspace/docs", tags=["workspace"])
def workspace_docs() -> dict:
    return workspace.documentation_index()


@app.get("/api/v1/workspace/docs/{document_path:path}", tags=["workspace"])
def workspace_doc_content(document_path: str) -> dict:
    target = (DEFAULT_ROOT / document_path).resolve()
    docs_root = (DEFAULT_ROOT / "docs").resolve()
    if docs_root not in target.parents or target.suffix.lower() != ".md" or not target.is_file():
        raise HTTPException(status_code=404, detail="Documentation file not found")
    return {"path": target.relative_to(DEFAULT_ROOT).as_posix(), "content": target.read_text(encoding="utf-8")}


@app.post("/api/v1/workspace/import/preview", tags=["workspace"])
def workspace_import_preview(payload: dict) -> dict:
    try:
        return workspace.stage_import(str(payload.get("filename", "")), str(payload.get("content", "")))
    except OverflowError as exc:
        raise HTTPException(status_code=413, detail=str(exc)) from exc
    except (WorkspaceError, ValueError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/v1/workspace/drafts", status_code=201, tags=["workspace"])
def workspace_save_draft(payload: dict) -> dict:
    if str(payload.get("id", "")).strip() in repository.by_id:
        raise HTTPException(status_code=409, detail="این شناسه از قبل در دانشنامه canonical وجود دارد")
    try:
        return workspace.save_draft(payload)
    except WorkspaceError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/v1/workspace/backup", tags=["workspace"])
def workspace_backup() -> dict:
    return workspace.create_backup()


@app.post("/api/v1/workspace/restore/preview", tags=["workspace"])
def workspace_restore_preview(payload: dict) -> dict:
    try:
        return workspace.stage_restore(str(payload.get("filename", "")), str(payload.get("archive_base64", "")))
    except OverflowError as exc:
        raise HTTPException(status_code=413, detail=str(exc)) from exc
    except WorkspaceError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


EID_PAGE = WEB_ROOT / "eid.html"
if EID_PAGE.exists():
    @app.get("/eid", include_in_schema=False)
    def eid_home():
        return FileResponse(EID_PAGE)


CESA_PAGE = WEB_ROOT / "cesa.html"
if CESA_PAGE.exists():
    @app.get("/cesa", include_in_schema=False)
    def cesa_home():
        return FileResponse(CESA_PAGE)


EMBEDDED_PAGE = WEB_ROOT / "embedded.html"
if EMBEDDED_PAGE.exists():
    @app.get("/embedded", include_in_schema=False)
    def embedded_home():
        return FileResponse(EMBEDDED_PAGE)


WORKSPACE_PAGE = WEB_ROOT / "workspace.html"
if WORKSPACE_PAGE.exists():
    @app.get("/workspace", include_in_schema=False)
    def workspace_home():
        return FileResponse(WORKSPACE_PAGE)

WORLD_PAGE = WEB_ROOT / "world.html"
WORLD_MANIFEST = WEB_ROOT / "world-manifest.json"
if WORLD_PAGE.exists():
    @app.get("/world", include_in_schema=False)
    def world_home():
        return FileResponse(WORLD_PAGE)


@app.get("/api/v1/world/manifest", tags=["world"])
def world_manifest():
    if not WORLD_MANIFEST.is_file():
        raise HTTPException(status_code=503, detail="World manifest is unavailable")
    return FileResponse(WORLD_MANIFEST, media_type="application/json")

@app.get("/api/v1/workspace/backups/{filename}", tags=["workspace"])
def workspace_download_backup(filename: str):
    target = (workspace.backup_root / filename).resolve()
    if target.parent != workspace.backup_root.resolve() or target.suffix != ".zip" or not target.is_file():
        raise HTTPException(status_code=404, detail="Backup not found")
    return FileResponse(target, filename=target.name, media_type="application/zip")



# HES Embedded Workbench — catalog and bounded behavioral demonstration.
@app.get("/api/v1/hes/embedded/overview", tags=["hes-embedded"])
def hes_embedded_overview() -> dict:
    try:
        return embedded_workbench.overview()
    except EmbeddedDataError as exc:
        raise HTTPException(status_code=503, detail="HES embedded catalog is invalid") from exc


@app.get("/api/v1/hes/embedded/boards", tags=["hes-embedded"])
def hes_embedded_boards() -> dict:
    items = embedded_workbench.list_boards()
    return {"items": items, "count": len(items)}


@app.get("/api/v1/hes/embedded/boards/{board_id}", tags=["hes-embedded"])
def hes_embedded_board(board_id: str) -> dict:
    item = embedded_workbench.get_board(board_id)
    if item is None:
        raise HTTPException(status_code=404, detail="HES board profile not found")
    return item


@app.get("/api/v1/hes/embedded/experiments", tags=["hes-embedded"])
def hes_embedded_experiments(category: str | None = Query(default=None, max_length=40)) -> dict:
    items = embedded_workbench.list_experiments(category=category)
    return {"items": items, "count": len(items)}


@app.get("/api/v1/hes/embedded/experiments/{experiment_id}", tags=["hes-embedded"])
def hes_embedded_experiment(experiment_id: str) -> dict:
    item = embedded_workbench.get_experiment(experiment_id)
    if item is None:
        raise HTTPException(status_code=404, detail="HES experiment not found")
    return item


@app.post("/api/v1/hes/embedded/simulate/gpio", tags=["hes-embedded"])
def hes_embedded_simulate_gpio(payload: dict) -> dict:
    try:
        board_id = str(payload.get("board_id", ""))
        pin = str(payload.get("pin", ""))
        value = payload.get("value")
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError("GPIO output value must be integer 0 or 1")
        return embedded_workbench.simulate_gpio_output(board_id, pin, value)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc).strip("'")) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


# Plugin orchestration — read-only registry and deterministic plan preview.
from .plugin_orchestrator import PluginRegistry, PluginRegistryError, WorkflowPlanner
import json
from jsonschema import ValidationError, validate

plugin_registry = PluginRegistry(DEFAULT_ROOT)


@app.get("/api/v1/plugins", tags=["plugins"])
def list_plugins() -> dict:
    try:
        plugins = plugin_registry.load()
    except PluginRegistryError as exc:
        raise HTTPException(status_code=503, detail="Plugin registry validation failed") from exc
    return {
        "items": list(plugins.values()),
        "count": len(plugins),
        "execution_enabled": False,
        "policy": "deny_by_default",
    }


@app.post("/api/v1/plugins/plan", tags=["plugins"])
def preview_plugin_workflow(payload: dict) -> dict:
    try:
        schema_path = DEFAULT_ROOT / "schemas" / "plugin-workflow.schema.json"
        workflow_schema = json.loads(schema_path.read_text(encoding="utf-8"))
        validate(instance=payload, schema=workflow_schema)
        tasks = payload["tasks"]
        plugins = plugin_registry.load()
        # The HTTP caller cannot self-assert grants or approvals. Until an
        # authenticated authorization service exists, all requested actions
        # are previewed without grants and therefore remain blocked.
        return WorkflowPlanner(plugins).plan(
            tasks,
            granted_capabilities=set(),
            approved_task_ids=set(),
        )
    except (OSError, ValueError, ValidationError) as exc:
        raise HTTPException(status_code=400, detail="Invalid plugin workflow or workflow schema") from exc
    except PluginRegistryError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


# Invention Factory — read-only catalog projection. Git remains canonical.
INVENTIONS_PAGE = WEB_ROOT / "inventions.html"
if INVENTIONS_PAGE.exists():
    @app.get("/inventions", include_in_schema=False)
    def inventions_home():
        return FileResponse(INVENTIONS_PAGE)


@app.get("/api/v1/inventions/catalog", tags=["inventions"])
def inventions_catalog() -> dict:
    catalog_path = DEFAULT_ROOT / "data" / "inventions" / "catalog.json"
    schema_path = DEFAULT_ROOT / "schemas" / "invention-record.schema.json"
    try:
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        if not isinstance(catalog.get("records"), list):
            raise ValueError("Catalog records must be a list")
        for record in catalog["records"]:
            validate(instance=record, schema=schema)
        return catalog
    except (OSError, ValueError, ValidationError) as exc:
        raise HTTPException(status_code=503, detail="Invention catalog or schema validation failed") from exc
