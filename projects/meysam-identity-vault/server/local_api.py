"""Read-only loopback search API for the MIV public portfolio index.

This is a local development/runtime slice, not the authenticated network API.
It binds only to loopback, serves PUBLIC-indexed documents only, has no write
routes, rejects cross-origin POSTs, and opens SQLite in read-only mode.
"""
from __future__ import annotations

import argparse
import json
import mimetypes
import re
import sqlite3
import time
from collections import defaultdict, deque
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

MAX_BODY = 4096
MAX_QUERY = 160
MAX_LIMIT = 25
ALLOWED_HOSTS = {"127.0.0.1", "localhost"}
PROJECT_ROOT = Path(__file__).resolve().parents[1]
STATIC_FILES = {
    "/app/index.html": "app/index.html",
    "/app/app.js": "app/app.js",
    "/app/style.css": "app/style.css",
    "/app/manifest.webmanifest": "app/manifest.webmanifest",
    "/app/claims.html": "app/claims.html",
    "/app/claims-ui.js": "app/claims-ui.js",
    "/app/claims-ui.css": "app/claims-ui.css",
    "/owner-sw.js": "owner-sw.js",
    "/engine/identity/claims.js": "engine/identity/claims.js",
}
ALLOWED_ORIGINS = {"http://127.0.0.1:8765", "http://localhost:8765"}


def _is_loopback(host: str) -> bool:
    import ipaddress
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return host.lower() == "localhost"


def initialize_public_index(path: str | Path, documents: list[dict] | None = None) -> None:
    """Create/update only explicitly PUBLIC documents; never ingest private rows."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    if target.is_symlink():
        raise ValueError("Refusing symlink database")
    db = sqlite3.connect(target)
    try:
        db.execute("PRAGMA journal_mode=WAL")
        db.executescript("""
            CREATE TABLE IF NOT EXISTS public_documents (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                body TEXT NOT NULL,
                visibility TEXT NOT NULL CHECK (visibility='PUBLIC'),
                source_ref TEXT NOT NULL DEFAULT '',
                updated_at TEXT NOT NULL
            );
            CREATE VIRTUAL TABLE IF NOT EXISTS public_documents_fts
                USING fts5(id UNINDEXED, title, body, tokenize='unicode61');
        """)
        for item in documents or []:
            if not isinstance(item, dict):
                continue
            if item.get("visibility") != "PUBLIC":
                private_id = item.get("id")
                if isinstance(private_id, str) and private_id:
                    db.execute("DELETE FROM public_documents_fts WHERE id=?", (private_id,))
                    db.execute("DELETE FROM public_documents WHERE id=?", (private_id,))
                continue
            values = (item.get("id"), item.get("title"), item.get("body"),
                      "PUBLIC", item.get("source_ref", ""), item.get("updated_at", ""))
            if not all(isinstance(v, str) for v in values) or not values[0] or not values[1]:
                continue
            db.execute("INSERT INTO public_documents VALUES(?,?,?,?,?,?) "
                       "ON CONFLICT(id) DO UPDATE SET title=excluded.title, body=excluded.body, "
                       "source_ref=excluded.source_ref, updated_at=excluded.updated_at", values)
            db.execute("DELETE FROM public_documents_fts WHERE id=?", (values[0],))
            db.execute("INSERT INTO public_documents_fts(id,title,body) VALUES(?,?,?)",
                       (values[0], values[1], values[2]))
        db.commit()
    finally:
        db.close()
    try:
        target.chmod(0o600)
    except OSError:
        pass


def _fts_query(raw: str) -> str:
    if not isinstance(raw, str) or not raw.strip() or len(raw) > MAX_QUERY:
        raise ValueError("query must contain 1..160 characters")
    tokens = re.findall(r"[^\W_]+", raw, flags=re.UNICODE)
    if not tokens:
        raise ValueError("query has no searchable terms")
    # Quote each token; never accept raw FTS operators from the request.
    return " AND ".join('"' + token.replace('"', '""') + '"' for token in tokens[:12])


def search_public_documents(db_path: str | Path, query: str, limit: int = 10) -> list[dict]:
    if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= MAX_LIMIT:
        raise ValueError("limit must be 1..25")
    target = Path(db_path)
    if target.is_symlink() or not target.is_file():
        raise FileNotFoundError("Public index is missing or unsafe")
    match = _fts_query(query)
    uri = target.resolve().as_uri() + "?mode=ro"
    with sqlite3.connect(uri, uri=True, timeout=2) as db:
        db.row_factory = sqlite3.Row
        rows = db.execute("""
            SELECT d.id, d.title, d.body, d.source_ref, d.updated_at
            FROM public_documents_fts f
            JOIN public_documents d ON d.id=f.id
            WHERE public_documents_fts MATCH ? AND d.visibility='PUBLIC'
            ORDER BY bm25(public_documents_fts), d.updated_at DESC
            LIMIT ?
        """, (match, limit)).fetchall()
    return [{"id": row["id"], "title": row["title"],
             "excerpt": row["body"][:360], "source_ref": row["source_ref"],
             "updated_at": row["updated_at"], "visibility": "PUBLIC"} for row in rows]


class LocalMivServer(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = False

    def __init__(self, address, handler, db_path):
        if not _is_loopback(address[0]):
            raise ValueError("MIV local API must bind to a loopback address")
        self.db_path = Path(db_path)
        super().__init__(address, handler)


class Handler(BaseHTTPRequestHandler):
    server: LocalMivServer
    _requests = defaultdict(deque)

    def log_message(self, _format, *_args):
        # Do not log search terms, paths with query strings, cookies or headers.
        return

    def _headers(self, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy", "default-src 'none'; frame-ancestors 'none'")
        self.send_header("Cross-Origin-Resource-Policy", "same-origin")
        self.end_headers()

    def _json(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode()
        self._headers(status)
        self.wfile.write(body)

    def _host_allowed(self):
        host = self.headers.get("Host", "").split(":", 1)[0].strip("[]").lower()
        return host in ALLOWED_HOSTS

    def _rate_allowed(self):
        now = time.monotonic()
        queue = self._requests[self.client_address[0]]
        while queue and queue[0] < now - 60:
            queue.popleft()
        if len(queue) >= 60:
            return False
        queue.append(now)
        return True

    def _static(self, path):
        relative = STATIC_FILES.get(path)
        if relative is None:
            return self._json(404, {"error": "NOT_FOUND"})
        target = PROJECT_ROOT / relative
        if target.is_symlink() or not target.is_file():
            return self._json(404, {"error": "NOT_FOUND"})
        body = target.read_bytes()
        content_type = mimetypes.guess_type(target.name)[0] or "application/octet-stream"
        if target.suffix == ".js":
            content_type = "text/javascript"
        if target.suffix == ".webmanifest":
            content_type = "application/manifest+json"
        self.send_response(200)
        charset = "; charset=utf-8" if content_type.startswith(("text/", "application/manifest")) else ""
        self.send_header("Content-Type", content_type + charset)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-cache")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Cross-Origin-Resource-Policy", "same-origin")
        if target.suffix == ".html":
            self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self'; img-src 'self' data:; worker-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'; form-action 'self'")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if not self._host_allowed():
            return self._json(421, {"error": "MISDIRECTED_REQUEST"})
        if not self._rate_allowed():
            return self._json(429, {"error": "RATE_LIMITED"})
        path = urlsplit(self.path).path
        if path == "/api/health":
            return self._json(200, {"ok": True, "mode": "local-read-only",
                                    "auth": "not-configured", "writes": False})
        if path in {"/", "/app", "/app/"}:
            self.send_response(302)
            self.send_header("Location", "/app/index.html")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            return
        if path in STATIC_FILES:
            return self._static(path)
        return self._json(404, {"error": "NOT_FOUND"})

    def do_POST(self):
        if urlsplit(self.path).path != "/api/search":
            return self._json(404, {"error": "NOT_FOUND"})
        if not self._host_allowed():
            return self._json(421, {"error": "MISDIRECTED_REQUEST"})
        if not self._rate_allowed():
            return self._json(429, {"error": "RATE_LIMITED"})
        origin = self.headers.get("Origin")
        allowed_origins = {
            f"http://127.0.0.1:{self.server.server_port}",
            f"http://localhost:{self.server.server_port}",
        }
        if origin and origin not in allowed_origins:
            return self._json(403, {"error": "ORIGIN_REJECTED"})
        if self.headers.get_content_type() != "application/json":
            return self._json(415, {"error": "JSON_REQUIRED"})
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            return self._json(400, {"error": "INVALID_CONTENT_LENGTH"})
        if length < 1 or length > MAX_BODY:
            return self._json(413, {"error": "BODY_LIMIT"})
        try:
            payload = json.loads(self.rfile.read(length))
        except (json.JSONDecodeError, UnicodeDecodeError):
            return self._json(400, {"error": "INVALID_JSON"})
        if not isinstance(payload, dict) or set(payload) - {"query", "limit"}:
            return self._json(400, {"error": "INVALID_REQUEST"})
        try:
            results = search_public_documents(
                self.server.db_path, payload.get("query"), payload.get("limit", 10)
            )
        except (ValueError, FileNotFoundError, sqlite3.Error) as exc:
            return self._json(400, {"error": "SEARCH_REJECTED", "detail": str(exc)})
        return self._json(200, {"results": results, "count": len(results),
                                "visibility": "PUBLIC", "mode": "local-read-only"})


def main(argv=None):
    parser = argparse.ArgumentParser(description="MIV read-only local public portfolio API")
    parser.add_argument("--db", default=".miv/data/public-index.sqlite3")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--init-empty", action="store_true",
                        help="initialize an empty public index before serving")
    args = parser.parse_args(argv)
    if not _is_loopback(args.host):
        parser.error("Only loopback hosts are supported; remote mode requires the authenticated API milestone")
    if args.init_empty:
        initialize_public_index(args.db)
    if not Path(args.db).is_file():
        parser.error("Index database missing; run with --init-empty or provision a public index")
    server = LocalMivServer((args.host, args.port), Handler, args.db)
    print(f"MIV local read-only API: http://{args.host}:{args.port} (PUBLIC index only)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
