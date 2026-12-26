"""FastAPI entry point for the EKTA local-first knowledge runtime."""
from __future__ import annotations

import hashlib
import ipaddress
import json
import os
import re
from pathlib import Path
from urllib.parse import urlsplit

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import FileResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles

from .repository import AtlasRepository
from .eid import EIDRepository
from .workspace import Workspace, WorkspaceError
from .upds_registry import DocumentRegistry, RegistryError
from .instagram_share import MAX_SHARE_BODY_BYTES, ShareIntakeError, parse_share_fields, register_shared_instagram_url
from .ici_media_share import router as ici_media_share_router
from .creative_projects import CreativeProjectStore
from .creative_studio_api import router as creative_studio_router
from .content_operations import ContentStore
from .content_operations_api import router as content_operations_router
from .embedded import EmbeddedWorkbench, EmbeddedDataError
from .ueil import UEILRepository
from .source_tools_api import create_source_tools_router
from .file_drafts_api import create_file_drafts_router
from .inference_api import create_inference_router
from .forge_api import create_forge_router
from .wbr import create_wbr_router
from .compute import create_compute_router
from .ewar import create_ewar_router

DEFAULT_ROOT = Path(os.environ.get("EKTA_ROOT", Path(__file__).resolve().parents[2]))
repository = AtlasRepository(DEFAULT_ROOT)
eid_repository = EIDRepository(DEFAULT_ROOT)
workspace = Workspace(DEFAULT_ROOT)
upds_registry = DocumentRegistry(DEFAULT_ROOT)
embedded_workbench = EmbeddedWorkbench(DEFAULT_ROOT)
ueil_repository = UEILRepository(DEFAULT_ROOT)

JBR_WEB_ROOT = DEFAULT_ROOT / "runtime" / "web" / "jbr"
REPOSITORY_PLATFORM_WEB_ROOT = DEFAULT_ROOT / "apps" / "repository-platform"
RETRO_GAME_WEB_ROOT = DEFAULT_ROOT / "apps" / "ekta-world-retro"
HEXA_WEB_ROOT = DEFAULT_ROOT / "apps" / "hexa-workbench"

app = FastAPI(
    title="EKTA Knowledge Runtime",
    version="0.2.0",
    description="Local-first EKTA workbench with safe staged workspace operations.",
)
if JBR_WEB_ROOT.is_dir():
    app.mount("/jbr", StaticFiles(directory=str(JBR_WEB_ROOT), html=True), name="jbr")
if REPOSITORY_PLATFORM_WEB_ROOT.is_dir():
    app.mount("/platform", StaticFiles(directory=str(REPOSITORY_PLATFORM_WEB_ROOT), html=True), name="repository-platform")
if RETRO_GAME_WEB_ROOT.is_dir():
    app.mount("/retro-game", StaticFiles(directory=str(RETRO_GAME_WEB_ROOT), html=True), name="ekta-world-retro-game")
if HEXA_WEB_ROOT.is_dir():
    app.mount("/hexa", StaticFiles(directory=str(HEXA_WEB_ROOT), html=True), name="hexa-workbench")
app.include_router(ici_media_share_router)
app.include_router(creative_studio_router)
app.include_router(content_operations_router)
app.include_router(create_source_tools_router(DEFAULT_ROOT))
app.include_router(create_file_drafts_router(DEFAULT_ROOT))
app.include_router(create_inference_router())
app.include_router(create_forge_router(DEFAULT_ROOT))
app.include_router(create_wbr_router(DEFAULT_ROOT / ".ekta" / "wbr" / "artifacts", os.environ.get("WBR_API_TOKEN")))
app.include_router(create_compute_router(DEFAULT_ROOT / ".ekta" / "compute" / "jobs"))
app.include_router(create_ewar_router(DEFAULT_ROOT, os.environ.get("EWAR_API_TOKEN")))
app.state.creative_project_store = CreativeProjectStore(DEFAULT_ROOT)
app.state.content_operations_store = ContentStore(DEFAULT_ROOT)


@app.get("/health", tags=["system"])
def health() -> dict:
    return {"status": "ok", "runtime": "ekta", "version": "0.2.0"}


@app.get("/api/v1/ueil/capabilities", tags=["ueil"])
def ueil_capabilities(
    domain: str | None = Query(default=None, max_length=80),
    risk_class: str | None = Query(default=None, max_length=40),
) -> dict:
    return ueil_repository.list_capabilities(domain=domain, risk_class=risk_class)


@app.get("/api/v1/ueil/capabilities/{capability_id}", tags=["ueil"])
def ueil_capability(capability_id: str) -> dict:
    item = ueil_repository.get_capability(capability_id)
    if item is None:
        raise HTTPException(status_code=404, detail="UEIL capability not found")
    return item


@app.get("/api/v1/ueil/deployment-profiles", tags=["ueil"])
def ueil_deployment_profiles() -> dict:
    return ueil_repository.list_deployment_profiles()


@app.get("/api/v1/ueil/deployment-profiles/{profile_id}", tags=["ueil"])
def ueil_deployment_profile(profile_id: str) -> dict:
    item = ueil_repository.get_deployment_profile(profile_id)
    if item is None:
        raise HTTPException(status_code=404, detail="UEIL deployment profile not found")
    return item


ICI_WEB_ROOT = DEFAULT_ROOT / "runtime" / "web" / "ici"
ICI_ARCHIVE_ROOT = DEFAULT_ROOT / ".ekta" / "archive"
app.state.ici_archive_root = ICI_ARCHIVE_ROOT
ICI_RECORD_ID_RE = re.compile(r"^ICI-[A-F0-9]{16}$")
ICI_ASSET_ID_RE = re.compile(r"^ICI-ASSET-[A-F0-9]{16}$")


def _require_loopback_share_request(request: Request) -> None:
    client_host = request.client.host if request.client else ""
    try:
        if not ipaddress.ip_address(client_host).is_loopback:
            raise HTTPException(status_code=403, detail="ICI share intake is restricted to this device")
    except ValueError:
        raise HTTPException(status_code=403, detail="ICI share intake is restricted to loopback clients") from None
    origin = request.headers.get("origin")
    fetch_site = request.headers.get("sec-fetch-site", "").lower()
    if origin and origin != "null":
        origin_parts = urlsplit(origin)
        if origin_parts.netloc.lower() != request.headers.get("host", "").lower():
            raise HTTPException(status_code=403, detail="Cross-origin share intake is blocked")
    elif origin == "null" and fetch_site not in {"none", "same-origin"}:
        raise HTTPException(status_code=403, detail="Opaque cross-site share intake is blocked")
    if fetch_site and fetch_site not in {"same-origin", "none"}:
        raise HTTPException(status_code=403, detail="Cross-site share intake is blocked")


@app.get("/ici", include_in_schema=False)
def ici_share_home_redirect():
    return RedirectResponse(url="/ici/", status_code=307)


@app.get("/ici/", include_in_schema=False)
def ici_share_home():
    return FileResponse(ICI_WEB_ROOT / "index.html")


@app.get("/ici/manifest.webmanifest", include_in_schema=False)
def ici_share_manifest():
    return FileResponse(ICI_WEB_ROOT / "manifest.webmanifest", media_type="application/manifest+json")


@app.get("/ici/sw.js", include_in_schema=False)
def ici_share_service_worker():
    return FileResponse(
        ICI_WEB_ROOT / "sw.js",
        media_type="application/javascript",
        headers={"Service-Worker-Allowed": "/ici/"},
    )


@app.get("/ici/icon.svg", include_in_schema=False)
def ici_share_icon():
    return FileResponse(ICI_WEB_ROOT / "icon.svg", media_type="image/svg+xml")


@app.get("/ici/icon-192.png", include_in_schema=False)
def ici_share_icon_192():
    return FileResponse(ICI_WEB_ROOT / "icon-192.png", media_type="image/png")


@app.get("/ici/icon-512.png", include_in_schema=False)
def ici_share_icon_512():
    return FileResponse(ICI_WEB_ROOT / "icon-512.png", media_type="image/png")


@app.post("/ici/share", include_in_schema=False)
async def ici_android_share_target(request: Request):
    _require_loopback_share_request(request)
    content_length = request.headers.get("content-length")
    if content_length and content_length.isdigit() and int(content_length) > MAX_SHARE_BODY_BYTES:
        raise HTTPException(status_code=413, detail="Share payload exceeds the configured size limit")
    body_chunks = []
    body_size = 0
    async for chunk in request.stream():
        body_size += len(chunk)
        if body_size > MAX_SHARE_BODY_BYTES:
            raise HTTPException(status_code=413, detail="Share payload exceeds the configured size limit")
        body_chunks.append(chunk)
    body = b"".join(body_chunks)
    try:
        fields = parse_share_fields(request.headers.get("content-type", ""), body)
        record = register_shared_instagram_url(fields, str(ICI_ARCHIVE_ROOT))
    except ShareIntakeError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        raise HTTPException(status_code=400, detail="Could not register the shared Instagram URL") from exc
    return RedirectResponse(url=f"/ici/?record_id={record['record_id']}", status_code=303)


@app.get("/api/v1/ici/records/{record_id}", tags=["ici"])
def ici_get_record(record_id: str, request: Request):
    _require_loopback_share_request(request)
    if not ICI_RECORD_ID_RE.fullmatch(record_id):
        raise HTTPException(status_code=404, detail="ICI record not found")
    record_path = ICI_ARCHIVE_ROOT / "instagram" / record_id / "record.json"
    if record_path.is_symlink() or not record_path.is_file():
        raise HTTPException(status_code=404, detail="ICI record not found")
    try:
        return json.loads(record_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise HTTPException(status_code=503, detail="ICI record is unreadable") from exc


@app.get("/api/v1/ici/records/{record_id}/assets/{asset_id}", tags=["ici"])
def ici_download_asset(record_id: str, asset_id: str, request: Request):
    _require_loopback_share_request(request)
    if not ICI_RECORD_ID_RE.fullmatch(record_id) or not ICI_ASSET_ID_RE.fullmatch(asset_id):
        raise HTTPException(status_code=404, detail="ICI asset not found")
    record_path = ICI_ARCHIVE_ROOT / "instagram" / record_id / "record.json"
    if record_path.is_symlink() or not record_path.is_file():
        raise HTTPException(status_code=404, detail="ICI record not found")
    try:
        record = json.loads(record_path.read_text(encoding="utf-8"))
        matches = [item for item in record.get("assets", []) if item.get("asset_id") == asset_id]
        if len(matches) != 1:
            raise HTTPException(status_code=404, detail="ICI asset not found")
        asset = matches[0]
        mime_type = asset.get("mime_type", "")
        allowed_types = {
            "image/jpeg", "image/png", "image/webp", "image/gif", "image/avif",
            "video/mp4", "video/webm", "video/quicktime", "video/mpeg",
        }
        if mime_type not in allowed_types:
            raise HTTPException(status_code=415, detail="Unsupported ICI asset type")
        record_root = record_path.parent.resolve(strict=True)
        candidate = record_path.parent / asset["relative_path"]
        if candidate.is_symlink():
            raise HTTPException(status_code=404, detail="ICI asset not found")
        resolved = candidate.resolve(strict=True)
        if not resolved.is_file():
            raise HTTPException(status_code=404, detail="ICI asset not found")
        resolved.relative_to(record_root)
        if resolved.stat().st_size != asset.get("byte_size"):
            raise HTTPException(status_code=409, detail="ICI asset size does not match its manifest")
        with resolved.open("rb") as stream:
            actual_sha256 = hashlib.file_digest(stream, "sha256").hexdigest()
        if actual_sha256.lower() != str(asset.get("sha256", "")).lower():
            raise HTTPException(status_code=409, detail="ICI asset hash verification failed")
        return FileResponse(resolved, media_type=mime_type, filename=resolved.name)
    except HTTPException:
        raise
    except (OSError, KeyError, TypeError, ValueError, json.JSONDecodeError):
        raise HTTPException(status_code=404, detail="ICI asset not found") from None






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


WORKBENCH_PAGE = WEB_ROOT / "workbench.html"
if WORKBENCH_PAGE.exists():
    @app.get("/workbench", include_in_schema=False)
    def workbench_home():
        return FileResponse(WORKBENCH_PAGE)

SOURCE_TOOLS_PAGE = WEB_ROOT / "source-tools.html"
if SOURCE_TOOLS_PAGE.exists():
    @app.get("/source-tools", include_in_schema=False)
    def source_tools_home():
        return FileResponse(SOURCE_TOOLS_PAGE)

FILE_EDITOR_PAGE = WEB_ROOT / "file-editor.html"
if FILE_EDITOR_PAGE.exists():
    @app.get("/file-editor", include_in_schema=False)
    def file_editor_home():
        return FileResponse(FILE_EDITOR_PAGE)


KNOWLEDGE_GRAPH_PAGE = WEB_ROOT / "knowledge-graph.html"
if KNOWLEDGE_GRAPH_PAGE.exists():
    @app.get("/knowledge-graph", include_in_schema=False)
    def knowledge_graph_home():
        return FileResponse(KNOWLEDGE_GRAPH_PAGE)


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

@app.get("/api/v1/world/state", tags=["world"])
def world_state() -> dict:
    """Read-only live projection of existing EKTA subsystem health and counts."""
    atlas = repository.overview()
    graph_summary = atlas.get("graph", {})
    embedded_summary = embedded_workbench.overview()
    systems = [
        {
            "id": "atlas",
            "label": "Knowledge Atlas",
            "status": "ready",
            "metrics": {
                "concepts": atlas["concept_count"],
                "documents": atlas["document_count"],
                "territories": atlas["territory_count"],
            },
            "href": "/",
        },
        {
            "id": "graph",
            "label": "Knowledge Graph",
            "status": "ready",
            "metrics": {
                "nodes": graph_summary.get("node_count", 0),
                "edges": graph_summary.get("edge_count", 0),
            },
            "href": "/api/v1/graph",
        },
        {
            "id": "electronics",
            "label": "EID Hardware Cases",
            "status": "ready",
            "metrics": {"cases": len(eid_repository.list_cases())},
            "href": "/api/v1/eid/cases",
        },
        {
            "id": "embedded",
            "label": "HES Embedded",
            "status": "ready",
            "metrics": {
                "boards": embedded_summary["board_count"],
                "experiments": embedded_summary["experiment_count"],
            },
            "href": "/embedded",
        },
    ]
    try:
        upds_items = upds_registry.list_documents()
        systems.append({
            "id": "archive",
            "label": "UPDS Document Registry",
            "status": "ready",
            "metrics": {"documents": len(upds_items)},
            "href": "/api/v1/upds/documents",
        })
    except RegistryError:
        systems.append({
            "id": "archive",
            "label": "UPDS Document Registry",
            "status": "degraded",
            "metrics": {},
            "href": "/api/v1/upds/documents",
        })
    return {
        "status": "live",
        "source": "existing_ekta_runtime",
        "world": {
            "concepts": atlas["concept_count"],
            "documents": atlas["document_count"],
            "territories": atlas["territory_count"],
            "domains": atlas["domain_count"],
            "graph_nodes": graph_summary.get("node_count", 0),
            "graph_edges": graph_summary.get("edge_count", 0),
        },
        "systems": systems,
        "execution_policy": {
            "agent_execution": "not_exposed_by_world",
            "physical_io": "disabled",
            "canonical_writes": "not_permitted",
        },
    }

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


# Invention Factory — read-only, schema-validated evidence projections.
def _load_invention_records(filename: str, schema_filename: str) -> dict:
    data_path = DEFAULT_ROOT / "data" / "inventions" / filename
    schema_path = DEFAULT_ROOT / "schemas" / schema_filename
    try:
        data = json.loads(data_path.read_text(encoding="utf-8"))
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        records = data.get("records")
        if not isinstance(records, list):
            raise ValueError("Registry records must be a list")
        for record in records:
            validate(instance=record, schema=schema)
        return data
    except (OSError, ValueError, ValidationError) as exc:
        raise HTTPException(status_code=503, detail="Invention registry or schema validation failed") from exc


@app.get("/api/v1/inventions/sources", tags=["inventions"])
def inventions_sources() -> dict:
    return _load_invention_records("source-register.json", "source-record.schema.json")


@app.get("/api/v1/inventions/claims", tags=["inventions"])
def inventions_claims() -> dict:
    claims = _load_invention_records("claim-register.json", "claim.schema.json")
    sources = _load_invention_records("source-register.json", "source-record.schema.json")
    source_ids = {item["id"] for item in sources["records"]}
    claim_ids = {item["id"] for item in claims["records"]}
    if any(not set(item.get("source_ids", [])).issubset(source_ids) for item in claims["records"]):
        raise HTTPException(status_code=503, detail="Invention claim references an unknown source")
    if any(not set(item.get("claims_supported", [])).issubset(claim_ids) for item in sources["records"]):
        raise HTTPException(status_code=503, detail="Invention source references an unknown claim")
    return claims
