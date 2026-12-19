from __future__ import annotations

import hmac
import json
import os
import secrets
import shutil
import time
from threading import Lock
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP
from starlette.requests import Request
from starlette.responses import HTMLResponse, JSONResponse, PlainTextResponse, Response
from starlette.routing import Route
from uvicorn import run as uvicorn_run

APP_NAME = "JARYAN Termux Bridge"
HOST = "127.0.0.1"
PORT = int(os.environ.get("JARYAN_MCP_PORT", "8765"))
HOME = Path.home().resolve()
TOKEN_FILE = Path(os.environ.get("JARYAN_TOKEN_FILE", str(HOME / ".config/jaryan-termux-bridge/token"))).expanduser()
if not TOKEN_FILE.is_absolute():
    TOKEN_FILE = HOME / TOKEN_FILE
TOKEN_FILE = TOKEN_FILE.resolve(strict=False)

WORKSPACE = Path(os.environ.get("JARYAN_WORKSPACE_ROOT", str(HOME / "JARYAN-Bridge-Workspace"))).expanduser()
if not WORKSPACE.is_absolute():
    WORKSPACE = HOME / WORKSPACE
WORKSPACE = WORKSPACE.resolve(strict=False)
if WORKSPACE == HOME or HOME.is_relative_to(WORKSPACE):
    raise RuntimeError("Workspace root must not be HOME or an ancestor of HOME.")

ROOTS = [WORKSPACE]
SHARED_ROOT = os.environ.get("JARYAN_SHARED_ROOT", "").strip()
if SHARED_ROOT:
    shared = Path(SHARED_ROOT).expanduser()
    if not shared.is_absolute():
        shared = HOME / shared
    shared = shared.resolve(strict=False)
    if shared == HOME or HOME.is_relative_to(shared):
        raise RuntimeError("Shared root must not be HOME or an ancestor of HOME.")
    if not shared.exists() or not shared.is_dir():
        raise RuntimeError("Configured JARYAN_SHARED_ROOT must exist and be a directory.")
    ROOTS.append(shared)

if any(TOKEN_FILE.is_relative_to(root) for root in ROOTS):
    raise RuntimeError("Bearer token file must be outside every approved filesystem root.")

TOKEN = os.environ.get("JARYAN_MCP_TOKEN", "").strip()
if not TOKEN and TOKEN_FILE.exists():
    TOKEN = TOKEN_FILE.read_text(encoding="utf-8").strip()
if not TOKEN:
    raise RuntimeError("Missing bearer token. Run scripts/install-termux.sh first.")

BLOCKED_COMPONENTS = {
    ".ssh", ".gnupg", ".aws", ".azure", ".kube", ".config",
    ".local", ".pki", ".android", ".termux"
}
BLOCKED_FILENAMES = {
    ".env", "id_rsa", "id_ed25519", "authorized_keys", "known_hosts",
    "credentials", "token", "secrets"
}
BLOCKED_SUFFIXES = {".pem", ".key", ".p12", ".pfx", ".jks", ".keystore"}

MAX_TEXT_BYTES = 1_000_000
MAX_UPLOAD_BYTES = 8_000_000
MAX_RESULTS = 300
ALLOWED_ORIGINS = {
    f"http://127.0.0.1:{PORT}",
    f"http://localhost:{PORT}",
}
ALLOWED_ORIGINS.update(
    origin.strip().rstrip("/")
    for origin in os.environ.get("JARYAN_ALLOWED_ORIGINS", "").split(",")
    if origin.strip()
)

APPROVAL_TTL_SECONDS = 90
APPROVALS: dict[str, dict[str, Any]] = {}
APPROVAL_LOCK = Lock()
MUTATING_OPERATIONS = {"write", "mkdir", "delete", "upload", "copy", "move"}

mcp = FastMCP(APP_NAME, instructions="Scoped Termux file manager. Never request or expose secrets. No shell execution is available.")


def is_sensitive_path(path: Path) -> bool:
    resolved = path.resolve(strict=False)
    for root in ROOTS:
        try:
            relative = resolved.relative_to(root)
        except ValueError:
            continue
        if any(part.casefold() in BLOCKED_COMPONENTS for part in relative.parts):
            return True
        name = resolved.name.casefold()
        if name in BLOCKED_FILENAMES or name.startswith(".env."):
            return True
        if resolved.suffix.casefold() in BLOCKED_SUFFIXES:
            return True
        return False
    return False


def safe_path(raw: str) -> Path:
    if not isinstance(raw, str) or not raw.strip():
        raise ValueError("A non-empty path is required.")
    candidate = Path(raw).expanduser()
    if not candidate.is_absolute():
        candidate = WORKSPACE / candidate
    resolved = candidate.resolve(strict=False)
    for root in ROOTS:
        try:
            resolved.relative_to(root)
            if is_sensitive_path(resolved):
                raise PermissionError("Sensitive paths are excluded from the bridge.")
            return resolved
        except ValueError:
            continue
    raise PermissionError("Path is outside the approved Termux workspace roots.")


def issue_approval(operation: str, target: str, ttl_seconds: int = APPROVAL_TTL_SECONDS) -> str:
    """Issue a short-lived, single-use ticket for one exact mutation target."""
    if operation not in MUTATING_OPERATIONS or not isinstance(target, str) or not target:
        raise ValueError("Invalid approval operation or target.")
    ticket = secrets.token_urlsafe(32)
    now = time.time()
    expires_at = now + max(1, min(int(ttl_seconds), APPROVAL_TTL_SECONDS))
    with APPROVAL_LOCK:
        for existing, record in list(APPROVALS.items()):
            if record["expires_at"] <= now:
                APPROVALS.pop(existing, None)
        APPROVALS[ticket] = {"operation": operation, "target": target, "expires_at": expires_at}
    return ticket


def consume_approval(ticket: str | None, operation: str, target: str) -> None:
    """Consume a matching, unexpired, one-time approval ticket."""
    if not isinstance(ticket, str) or not ticket:
        raise PermissionError("Mutation blocked: obtain an explicit dashboard approval ticket.")
    with APPROVAL_LOCK:
        record = APPROVALS.get(ticket)
        if record is None:
            raise PermissionError("Mutation blocked: approval ticket is invalid or already used.")
        if record["expires_at"] <= time.time():
            APPROVALS.pop(ticket, None)
            raise PermissionError("Mutation blocked: approval ticket expired.")
        if not hmac.compare_digest(record["operation"], operation) or not hmac.compare_digest(record["target"], target):
            raise PermissionError("Mutation blocked: approval ticket does not match this operation and path.")
        APPROVALS.pop(ticket, None)


def visible_children(folder: Path) -> list[Path]:
    visible = []
    for item in folder.iterdir():
        try:
            safe_path(str(item))
        except (ValueError, PermissionError, OSError):
            continue
        visible.append(item)
    return sorted(visible, key=lambda p: (not p.is_dir(), p.name.casefold()))


def require_directory(path: Path) -> Path:
    if not path.exists() or not path.is_dir():
        raise ValueError("Directory does not exist.")
    return path


def require_file(path: Path) -> Path:
    if not path.exists() or not path.is_file():
        raise ValueError("File does not exist.")
    return path


def entry_info(item: Path) -> dict[str, Any]:
    st = item.stat()
    return {
        "name": item.name,
        "path": str(item),
        "kind": "directory" if item.is_dir() else "file",
        "size_bytes": st.st_size,
        "modified": int(st.st_mtime),
    }


@mcp.tool()
def bridge_status() -> dict[str, Any]:
    """Return bridge health and approved filesystem roots."""
    return {"name": APP_NAME, "status": "online", "host": HOST, "port": PORT,
            "roots": [str(p) for p in ROOTS], "time_unix": int(time.time())}


@mcp.tool()
def list_directory(path: str = ".") -> list[dict[str, Any]]:
    """List immediate files and directories within an approved root."""
    folder = require_directory(safe_path(path))
    return [entry_info(p) for p in visible_children(folder)[:MAX_RESULTS]]


@mcp.tool()
def search_files(path: str, query: str, max_results: int = 100) -> list[str]:
    """Search names recursively; hidden cache and dependency folders are skipped."""
    root = require_directory(safe_path(path))
    needle = query.casefold().strip()
    if not needle:
        raise ValueError("Search query cannot be empty.")
    limit = max(1, min(int(max_results), MAX_RESULTS))
    found: list[str] = []
    for current, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = [
            d for d in dirs
            if d not in {".git", ".venv", "node_modules", "__pycache__"}
            and not is_sensitive_path(Path(current) / d)
        ]
        for name in dirs + files:
            candidate = Path(current) / name
            if is_sensitive_path(candidate):
                continue
            if needle in name.casefold():
                found.append(str(candidate))
                if len(found) >= limit:
                    return found
    return found


@mcp.tool()
def read_text_file(path: str, max_chars: int = 30000) -> str:
    """Read a UTF-8 text file up to 1 MB; response is capped at 100,000 characters."""
    file = require_file(safe_path(path))
    if file.stat().st_size > MAX_TEXT_BYTES:
        raise ValueError("File exceeds the 1 MB text-read limit.")
    return file.read_text(encoding="utf-8", errors="replace")[:max(1, min(int(max_chars), 100000))]


@mcp.tool()
def write_text_file(path: str, content: str, overwrite: bool = False, approval_id: str | None = None) -> str:
    """Write UTF-8 text with a short-lived dashboard-issued approval ticket."""
    file = safe_path(path)
    consume_approval(approval_id, "write", str(file))
    encoded = content.encode("utf-8")
    if len(encoded) > MAX_TEXT_BYTES:
        raise ValueError("Text exceeds the 1 MB write limit.")
    if file.exists() and not overwrite:
        raise FileExistsError("Destination exists; set overwrite=true after approval.")
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_bytes(encoded)
    return f"Written: {file}"


@mcp.tool()
def make_directory(path: str, approval_id: str | None = None) -> str:
    """Create a directory with a short-lived dashboard-issued approval ticket."""
    folder = safe_path(path)
    consume_approval(approval_id, "mkdir", str(folder))
    folder.mkdir(parents=True, exist_ok=True)
    return f"Created: {folder}"


@mcp.tool()
def copy_path(source: str, destination: str, approval_id: str | None = None) -> str:
    """Copy a file or directory with a scoped dashboard-issued approval ticket."""
    src, dst = safe_path(source), safe_path(destination)
    consume_approval(approval_id, "copy", f"{src}\\0{dst}")
    if not src.exists():
        raise ValueError("Source does not exist.")
    if dst.exists():
        raise FileExistsError("Destination already exists.")
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(src, dst) if src.is_dir() else shutil.copy2(src, dst)
    return f"Copied {src} -> {dst}"


@mcp.tool()
def move_path(source: str, destination: str, approval_id: str | None = None) -> str:
    """Move a file or directory with a scoped dashboard-issued approval ticket."""
    src, dst = safe_path(source), safe_path(destination)
    consume_approval(approval_id, "move", f"{src}\\0{dst}")
    if not src.exists():
        raise ValueError("Source does not exist.")
    if dst.exists():
        raise FileExistsError("Destination already exists.")
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(src), str(dst))
    return f"Moved {src} -> {dst}"


@mcp.tool()
def delete_path(path: str, confirm: bool = False, approval_id: str | None = None) -> str:
    """Irreversibly delete a file or directory using a scoped approval ticket.

    The legacy confirm boolean is retained for compatibility but is not authorization.
    """
    target = safe_path(path)
    consume_approval(approval_id, "delete", str(target))
    if target in ROOTS or target == HOME or not target.exists():
        raise ValueError("Refusing to delete an approved root or a missing path.")
    shutil.rmtree(target) if target.is_dir() else target.unlink()
    return f"Deleted: {target}"


DASHBOARD = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>JARYAN Termux Bridge</title>
<style>
:root{color-scheme:dark;--bg:#10151d;--panel:#192330;--line:#2c3a4b;--fg:#e8eef5;--muted:#9aabba;--accent:#69b8ff;--danger:#ff7777}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:15px system-ui,sans-serif}
main{max-width:980px;margin:auto;padding:18px}.top{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}
h1{font-size:20px;margin:0}.muted{color:var(--muted);font-size:13px}.panel{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:14px;margin-top:14px}
input,textarea,button,select{font:inherit;border-radius:9px;border:1px solid var(--line);padding:10px;background:#111a25;color:var(--fg);min-width:0}
input{width:100%}textarea{width:100%;min-height:220px;resize:vertical;font-family:ui-monospace,monospace}
button{cursor:pointer;background:#22364b}button.primary{background:#145b91;border-color:#287db7}button.danger{background:#582b32;border-color:#87414b}
.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}.row>*{flex:1}.row button{flex:0 0 auto}
.toolbar{display:grid;grid-template-columns:1fr auto auto;gap:8px}.path{overflow-wrap:anywhere;color:var(--accent)}
.item{display:flex;justify-content:space-between;gap:10px;padding:11px 2px;border-bottom:1px solid var(--line);align-items:center}
.item:last-child{border:0}.item button{padding:7px 10px}.name{overflow-wrap:anywhere}.status{font-size:13px;color:var(--muted);margin-top:8px}
@media(max-width:600px){main{padding:12px}.toolbar{grid-template-columns:1fr 1fr}.toolbar input{grid-column:1/-1}.item{align-items:flex-start}.row>*{flex-basis:100%}}
</style></head><body><main>
<div class="top"><div><h1>JARYAN Termux Bridge</h1><div class="muted">Secure mobile file workspace · MCP Streamable HTTP</div></div><div id="state" class="muted">Disconnected</div></div>
<section class="panel"><div class="row"><input id="token" type="password" placeholder="Paste local bridge token"><button class="primary" onclick="connect()">Connect</button></div><div class="status">Token is kept in this page's memory only.</div></section>
<section class="panel"><div class="toolbar"><input id="path" value="." aria-label="Path"><button onclick="browse()">Open</button><button onclick="newFolder()">New folder</button></div><div class="row" style="margin-top:10px"><input id="query" placeholder="Search file names"><button onclick="search()">Search</button></div><div id="listing" style="margin-top:12px"></div></section>
<section class="panel"><strong>Manual MCP approval</strong><div class="status">Issue a one-time ticket for a specific MCP mutation. It expires in 90 seconds and can be used once.</div><div class="row" style="margin-top:10px"><select id="approvalOperation"><option value="write">Write</option><option value="mkdir">Create directory</option><option value="delete">Delete</option><option value="upload">Upload</option><option value="copy">Copy</option><option value="move">Move</option></select><input id="approvalPath" placeholder="Exact path for write / mkdir / delete / upload"></div><div class="row"><input id="approvalSource" placeholder="Source path for copy / move"><input id="approvalDestination" placeholder="Destination path for copy / move"></div><div class="row"><button class="primary" onclick="issueManualApproval()">Issue approval ticket</button><input id="approvalTicket" readonly placeholder="Approval ticket appears here"><button onclick="copyApprovalTicket()">Copy ticket</button></div></section>
<section class="panel"><div class="top"><strong id="editorTitle">File editor</strong><div class="row" style="flex:0 1 auto"><button onclick="downloadCurrent()">Download</button><button class="primary" onclick="save()">Save</button></div></div><textarea id="editor" placeholder="Select a text file to preview or edit"></textarea><div class="status" id="message"></div></section>
<section class="panel"><div class="row"><input id="upload" type="file"><button onclick="uploadFile()">Upload file</button></div><div class="status">Upload limit: 8 MB. Binary files are stored without text preview.</div></section>
</main><script>
let token="",currentFile="";
const el=id=>document.getElementById(id);
function auth(){return {"Authorization":"Bearer "+token}}
async function api(url,opts={}){if(!token)throw Error("Connect with your token first");opts.headers={...(opts.headers||{}),...auth()};let r=await fetch(url,opts);let data=await r.json().catch(()=>({}));if(!r.ok)throw Error(data.error||("HTTP "+r.status));return data}
function msg(s){el("message").textContent=s}
async function approval(operation,payload){const target=payload.path||((payload.source||"")+" → "+(payload.destination||""));if(!confirm("Approve "+operation+" for "+target+"?"))throw Error("Approval cancelled");const d=await api("/api/approvals/issue",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({operation,...payload})});return d.approval_id}
async function issueManualApproval(){let operation=el("approvalOperation").value;let payload=(operation==="copy"||operation==="move")?{source:el("approvalSource").value.trim(),destination:el("approvalDestination").value.trim()}:{path:el("approvalPath").value.trim()};try{let ticket=await approval(operation,payload);el("approvalTicket").value=ticket;msg("Approval ticket issued. Use approval_id before it expires.")}catch(e){msg(e.message)}}
async function copyApprovalTicket(){let ticket=el("approvalTicket").value;if(!ticket)return msg("Issue a ticket first");try{await navigator.clipboard.writeText(ticket);msg("Approval ticket copied")}catch(e){el("approvalTicket").select();msg("Select and copy the ticket manually")}}
async function connect(){token=el("token").value.trim();try{await api("/api/status");el("state").textContent="Connected";await browse()}catch(e){token="";el("state").textContent="Connection failed";msg(e.message)}}
async function browse(){try{let p=el("path").value||".";let d=await api("/api/list?path="+encodeURIComponent(p));el("listing").innerHTML="";el("path").value=d.path;d.items.forEach(x=>{let row=document.createElement("div");row.className="item";let name=document.createElement("span");name.className="name";name.textContent=(x.kind==="directory"?"📁 ":"📄 ")+x.name;let actions=document.createElement("div");actions.className="row";let open=document.createElement("button");open.textContent=x.kind==="directory"?"Open":"Read";open.onclick=()=>x.kind==="directory"?(el("path").value=x.path,browse()):read(x.path);let cp=document.createElement("button");cp.textContent="Copy";cp.onclick=()=>transfer("copy",x.path);let mv=document.createElement("button");mv.textContent="Move";mv.onclick=()=>transfer("move",x.path);let del=document.createElement("button");del.className="danger";del.textContent="Delete";del.onclick=()=>remove(x.path);actions.append(open,cp,mv,del);row.append(name,actions);el("listing").append(row)})}catch(e){msg(e.message)}}
async function read(p){try{let d=await api("/api/read?path="+encodeURIComponent(p));currentFile=p;el("editorTitle").textContent=p;el("editor").value=d.content;msg("Loaded "+p)}catch(e){msg(e.message)}}
async function save(){try{if(!currentFile)throw Error("Select a text file first");let approval_id=await approval("write",{path:currentFile});let d=await api("/api/write",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({path:currentFile,content:el("editor").value,overwrite:true,approval_id})});msg(d.result)}catch(e){msg(e.message)}}
async function newFolder(){let n=prompt("New folder name");if(!n)return;try{let path=(el("path").value.replace(/\/$/,"")+"/"+n);let approval_id=await approval("mkdir",{path});await api("/api/mkdir",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({path,approval_id})});browse()}catch(e){msg(e.message)}}
async function remove(p){try{let approval_id=await approval("delete",{path:p});await api("/api/delete",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({path:p,approval_id})});msg("Deleted "+p);browse()}catch(e){msg(e.message)}}
async function transfer(operation,source){let destination=prompt("Destination path inside the approved workspace",source+".copy");if(!destination)return;try{let approval_id=await approval(operation,{source,destination});let d=await api("/api/"+operation,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({source,destination,approval_id})});msg(d.result);browse()}catch(e){msg(e.message)}}
async function search(){try{let d=await api("/api/search?path="+encodeURIComponent(el("path").value)+"&query="+encodeURIComponent(el("query").value));el("listing").innerHTML="";d.results.forEach(p=>{let b=document.createElement("button");b.textContent=p;b.style.display="block";b.style.margin="5px 0";b.onclick=()=>read(p);el("listing").append(b)})}catch(e){msg(e.message)}}
async function downloadCurrent(){if(!currentFile)return msg("Select a file first");try{let r=await fetch("/api/download?path="+encodeURIComponent(currentFile),{headers:auth()});if(!r.ok)throw Error("Download failed");let blob=await r.blob(),a=document.createElement("a");a.href=URL.createObjectURL(blob);a.download=currentFile.split("/").pop();a.click();URL.revokeObjectURL(a.href)}catch(e){msg(e.message)}}
async function uploadFile(){let f=el("upload").files[0];if(!f)return msg("Choose a file");let p=(el("path").value.replace(/\/$/,"")+"/"+f.name);try{let approval_id=await approval("upload",{path:p});let fd=new FormData();fd.append("file",f);fd.append("path",p);fd.append("approval_id",approval_id);let r=await fetch("/api/upload",{method:"POST",headers:auth(),body:fd});let d=await r.json();if(!r.ok)throw Error(d.error||"Upload failed");msg(d.result);browse()}catch(e){msg(e.message)}}
</script></body></html>"""


def origin_is_allowed(origin: str | None) -> bool:
    if origin is None:
        return True
    return origin.rstrip("/") in ALLOWED_ORIGINS


class OriginGuard:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        headers = {k.lower(): v for k, v in scope.get("headers", [])}
        raw_origin = headers.get(b"origin")
        if raw_origin is not None:
            try:
                origin = raw_origin.decode("ascii")
            except UnicodeDecodeError:
                origin = ""
            if not origin_is_allowed(origin):
                response = JSONResponse({"error": "Origin not allowed"}, status_code=403)
                return await response(scope, receive, send)
        return await self.app(scope, receive, send)


class BearerGate:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        path = scope.get("path", "/")
        if path == "/" or path == "/favicon.ico":
            return await self.app(scope, receive, send)
        headers = {k.lower(): v for k, v in scope.get("headers", [])}
        supplied = headers.get(b"authorization", b"").decode("latin1")
        expected = "Bearer " + TOKEN
        if not hmac.compare_digest(supplied, expected):
            response = JSONResponse({"error": "Unauthorized"}, status_code=401)
            return await response(scope, receive, send)
        return await self.app(scope, receive, send)


async def dashboard(request: Request) -> Response:
    return HTMLResponse(DASHBOARD)


async def api_status(request: Request) -> Response:
    return JSONResponse({"status": "online", "name": APP_NAME, "roots": [str(p) for p in ROOTS]})


async def api_issue_approval(request: Request) -> Response:
    origin = request.headers.get("origin")
    if not origin or not origin_is_allowed(origin):
        return JSONResponse({"error": "Approval tickets can only be issued by the trusted dashboard origin."}, status_code=403)
    try:
        data = await request.json()
        operation = data.get("operation")
        if operation in {"write", "mkdir", "delete", "upload"}:
            target = str(safe_path(data.get("path", "")))
        elif operation in {"copy", "move"}:
            source = safe_path(data.get("source", ""))
            destination = safe_path(data.get("destination", ""))
            target = f"{source}\\0{destination}"
        else:
            raise ValueError("Unsupported mutation operation.")
        ticket = issue_approval(operation, target)
        return JSONResponse({"approval_id": ticket, "expires_in_seconds": APPROVAL_TTL_SECONDS, "single_use": True})
    except Exception as exc:
        return JSONResponse({"error": str(exc)}, status_code=400)


async def api_list(request: Request) -> Response:
    try:
        folder = require_directory(safe_path(request.query_params.get("path", ".")))
        return JSONResponse({"path": str(folder), "items": [entry_info(p) for p in visible_children(folder)[:MAX_RESULTS]]})
    except Exception as exc:
        return JSONResponse({"error": str(exc)}, status_code=400)


async def api_read(request: Request) -> Response:
    try:
        file = require_file(safe_path(request.query_params.get("path", "")))
        if file.stat().st_size > MAX_TEXT_BYTES:
            raise ValueError("File exceeds 1 MB text-preview limit.")
        return JSONResponse({"path": str(file), "content": file.read_text(encoding="utf-8")})
    except UnicodeDecodeError:
        return JSONResponse({"error": "Binary file cannot be previewed as UTF-8 text."}, status_code=415)
    except Exception as exc:
        return JSONResponse({"error": str(exc)}, status_code=400)


async def api_write(request: Request) -> Response:
    try:
        data = await request.json()
        file = safe_path(data.get("path", ""))
        consume_approval(data.get("approval_id"), "write", str(file))
        content = data.get("content", "")
        if not isinstance(content, str) or len(content.encode("utf-8")) > MAX_TEXT_BYTES:
            raise ValueError("Invalid or oversized text content.")
        if file.exists() and data.get("overwrite") is not True:
            raise FileExistsError("File exists; overwrite confirmation required.")
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(content, encoding="utf-8")
        return JSONResponse({"result": f"Written: {file}"})
    except Exception as exc:
        return JSONResponse({"error": str(exc)}, status_code=400)


async def api_mkdir(request: Request) -> Response:
    try:
        data = await request.json()
        folder = safe_path(data.get("path", ""))
        consume_approval(data.get("approval_id"), "mkdir", str(folder))
        folder.mkdir(parents=True, exist_ok=True)
        return JSONResponse({"result": f"Created: {folder}"})
    except Exception as exc:
        return JSONResponse({"error": str(exc)}, status_code=400)


async def api_delete(request: Request) -> Response:
    try:
        data = await request.json()
        target = safe_path(data.get("path", ""))
        consume_approval(data.get("approval_id"), "delete", str(target))
        if target in ROOTS or target == HOME or not target.exists():
            raise ValueError("Refusing to delete root or missing path.")
        shutil.rmtree(target) if target.is_dir() else target.unlink()
        return JSONResponse({"result": f"Deleted: {target}"})
    except Exception as exc:
        return JSONResponse({"error": str(exc)}, status_code=400)


async def api_copy(request: Request) -> Response:
    try:
        data = await request.json()
        source = safe_path(data.get("source", ""))
        destination = safe_path(data.get("destination", ""))
        consume_approval(data.get("approval_id"), "copy", f"{source}\\0{destination}")
        if not source.exists():
            raise ValueError("Source does not exist.")
        if destination.exists():
            raise FileExistsError("Destination already exists.")
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(source, destination) if source.is_dir() else shutil.copy2(source, destination)
        return JSONResponse({"result": f"Copied {source} -> {destination}"})
    except Exception as exc:
        return JSONResponse({"error": str(exc)}, status_code=400)


async def api_move(request: Request) -> Response:
    try:
        data = await request.json()
        source = safe_path(data.get("source", ""))
        destination = safe_path(data.get("destination", ""))
        consume_approval(data.get("approval_id"), "move", f"{source}\\0{destination}")
        if not source.exists():
            raise ValueError("Source does not exist.")
        if destination.exists():
            raise FileExistsError("Destination already exists.")
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(source), str(destination))
        return JSONResponse({"result": f"Moved {source} -> {destination}"})
    except Exception as exc:
        return JSONResponse({"error": str(exc)}, status_code=400)


async def api_search(request: Request) -> Response:
    try:
        root = require_directory(safe_path(request.query_params.get("path", ".")))
        query = request.query_params.get("query", "").casefold().strip()
        if not query:
            raise ValueError("Search query cannot be empty.")
        results = []
        for current, dirs, files in os.walk(root, followlinks=False):
            dirs[:] = [
                d for d in dirs
                if d not in {".git", ".venv", "node_modules", "__pycache__"}
                and not is_sensitive_path(Path(current) / d)
            ]
            for name in dirs + files:
                candidate = Path(current) / name
                if is_sensitive_path(candidate):
                    continue
                if query in name.casefold():
                    results.append(str(candidate))
                    if len(results) >= MAX_RESULTS:
                        break
            if len(results) >= MAX_RESULTS:
                break
        return JSONResponse({"results": results})
    except Exception as exc:
        return JSONResponse({"error": str(exc)}, status_code=400)


async def api_upload(request: Request) -> Response:
    try:
        form = await request.form()
        upload = form.get("file")
        if upload is None or not hasattr(upload, "read"):
            raise ValueError("File upload is missing.")
        target = safe_path(str(form.get("path", "")))
        consume_approval(form.get("approval_id"), "upload", str(target))
        content = await upload.read(MAX_UPLOAD_BYTES + 1)
        if len(content) > MAX_UPLOAD_BYTES:
            raise ValueError("Upload exceeds 8 MB.")
        if target.exists():
            raise FileExistsError("Destination already exists.")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
        return JSONResponse({"result": f"Uploaded: {target}"})
    except Exception as exc:
        return JSONResponse({"error": str(exc)}, status_code=400)


async def api_download(request: Request) -> Response:
    try:
        file = require_file(safe_path(request.query_params.get("path", "")))
        if file.stat().st_size > MAX_UPLOAD_BYTES:
            raise ValueError("Download exceeds 8 MB limit.")
        return Response(file.read_bytes(), media_type="application/octet-stream",
                        headers={"Content-Disposition": f'attachment; filename="{file.name}"'})
    except Exception as exc:
        return JSONResponse({"error": str(exc)}, status_code=400)


app = mcp.streamable_http_app()
app.routes.insert(0, Route("/", dashboard, methods=["GET"]))
app.routes.insert(1, Route("/api/status", api_status, methods=["GET"]))
app.routes.insert(2, Route("/api/approvals/issue", api_issue_approval, methods=["POST"]))
app.routes.insert(3, Route("/api/list", api_list, methods=["GET"]))
app.routes.insert(4, Route("/api/read", api_read, methods=["GET"]))
app.routes.insert(5, Route("/api/write", api_write, methods=["POST"]))
app.routes.insert(6, Route("/api/mkdir", api_mkdir, methods=["POST"]))
app.routes.insert(7, Route("/api/delete", api_delete, methods=["POST"]))
app.routes.insert(8, Route("/api/copy", api_copy, methods=["POST"]))
app.routes.insert(9, Route("/api/move", api_move, methods=["POST"]))
app.routes.insert(10, Route("/api/search", api_search, methods=["GET"]))
app.routes.insert(11, Route("/api/upload", api_upload, methods=["POST"]))
app.routes.insert(12, Route("/api/download", api_download, methods=["GET"]))
app.add_middleware(BearerGate)
app.add_middleware(OriginGuard)

if __name__ == "__main__":
    uvicorn_run(app, host=HOST, port=PORT, log_level="warning")
