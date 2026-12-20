"""Loopback-only local HTTP API and static FontLab workbench."""
from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse
from typing import Any, Callable



def create_handler(root: Path) -> type[BaseHTTPRequestHandler]:
    workspace = root.expanduser().resolve()
    if not workspace.is_dir():
        raise NotADirectoryError(workspace)

    class Handler(BaseHTTPRequestHandler):
        server_version = "EKTA-FontLab/0.1"

        def _json(self, status: int, payload: dict[str, Any]) -> None:
            body = json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self) -> None:
            parsed = urlparse(self.path)
            if parsed.path == "/api/health":
                self._json(200, {"ok": True, "service": "ekta-fontlab", "workspace": str(workspace)})
                return
            if parsed.path == "/api/inventory":
                query = parse_qs(parsed.query)
                relative = query.get("path", ["."])[0]
                raw = Path(relative)
                if raw.is_absolute() or any(part == ".." for part in raw.parts):
                    self._json(400, {"ok": False, "error": "absolute paths and parent traversal are refused"})
                    return
                candidate = workspace
                for part in raw.parts:
                    if part in {"", "."}:
                        continue
                    candidate = candidate / part
                    if candidate.is_symlink():
                        self._json(404, {"ok": False, "error": "symlink traversal is refused"})
                        return
                candidate = candidate.resolve()
                if candidate != workspace and workspace not in candidate.parents:
                    self._json(400, {"ok": False, "error": "path escapes configured workspace"})
                    return
                if not candidate.exists():
                    self._json(404, {"ok": False, "error": "path not found"})
                    return
                try:
                    from .cli import inventory
                    records = inventory(candidate)
                except (OSError, ValueError) as exc:
                    self._json(400, {"ok": False, "error": str(exc)})
                    return
                self._json(200, {"ok": True, "root": str(candidate), "count": len(records), "records": records})
                return
            if parsed.path in {"/", "/index.html"}:
                body = (_ASSET_DIR / "index.html").read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.send_header("Content-Security-Policy", "default-src 'self'; connect-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; img-src 'self' data:")
                self.send_header("X-Content-Type-Options", "nosniff")
                self.end_headers()
                self.wfile.write(body)
                return
            self._json(404, {"ok": False, "error": "not found"})

        def log_message(self, fmt: str, *args: Any) -> None:
            # Keep logs local and concise; no request body is ever accepted.
            super().log_message(fmt, *args)

    return Handler


_ASSET_DIR = Path(__file__).with_name("web")


def serve(root: Path, host: str = "127.0.0.1", port: int = 8765) -> None:
    if host not in {"127.0.0.1", "::1", "localhost"}:
        raise ValueError("FontLab UI is loopback-only; LAN binding is disabled")
    if not 1024 <= port <= 65535:
        raise ValueError("port must be between 1024 and 65535")
    httpd = ThreadingHTTPServer((host, port), create_handler(root))
    try:
        print(f"EKTA FontLab: http://{host}:{port}/ (workspace: {root.resolve()})")
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
