#!/usr/bin/env python3
"""Loopback-only, authenticated, read-only HTTP bridge for EKTA repository queries."""
from __future__ import annotations

import argparse
import hmac
import importlib.util
import json
import os
import secrets
import sys
import time
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[2]
CONTROL_PATH = ROOT / "tools" / "git-ecosystem" / "repository_control.py"
SPEC = importlib.util.spec_from_file_location("ekta_repository_control", CONTROL_PATH)
CONTROL = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(CONTROL)


def _json_bytes(payload: dict) -> bytes:
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def _write_audit(path: Path | None, record: dict) -> None:
    if path is None:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    flags = os.O_WRONLY | os.O_CREAT | os.O_APPEND
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    descriptor = os.open(path, flags, 0o600)
    try:
        os.fchmod(descriptor, 0o600)
        payload = _json_bytes(record) + b"\n"
        os.write(descriptor, payload)
    finally:
        os.close(descriptor)


def make_handler(token: str, audit_log: Path | None = None):
    if not isinstance(token, str) or len(token) < 32:
        raise ValueError("Bridge bearer token must be at least 32 characters.")
    expected = token.encode("utf-8")

    class Handler(BaseHTTPRequestHandler):
        server_version = "EKTA-Local-Control-Bridge/0.1"
        sys_version = ""

        def log_message(self, format, *args):
            # Avoid default access logs and accidental header/query disclosure.
            return

        def _send(self, status: int, payload: dict):
            body = _json_bytes(payload)
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(body)

        def _authorized(self) -> bool:
            supplied = self.headers.get("Authorization", "")
            if not supplied.startswith("Bearer "):
                return False
            candidate = supplied[7:].encode("utf-8")
            return hmac.compare_digest(candidate, expected)

        def _audit(self, route: str, status: int, started: float):
            try:
                _write_audit(audit_log, {
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "method": "GET",
                    "route": route,
                    "status": status,
                    "duration_ms": round((time.monotonic() - started) * 1000, 2),
                })
            except OSError:
                # A failed audit write must fail the request closed.
                raise

        def do_GET(self):
            started = time.monotonic()
            route = urlsplit(self.path).path
            status = 500
            try:
                if len(self.path) > 2048:
                    status = 414
                    self._send(status, {"error": "request target too long"})
                    return
                if route == "/health":
                    status = 200
                    self._send(status, {"status": "ok", "mode": "read-only", "bind": "127.0.0.1"})
                    return
                if not self._authorized():
                    status = 401
                    self._send(status, {"error": "unauthorized"})
                    return

                parsed = urlsplit(self.path)
                query = parse_qs(parsed.query, strict_parsing=True)
                if route == "/v1/repos":
                    owner_values = query.get("owner", [])
                    org_values = query.get("organization", ["false"])
                    if len(owner_values) != 1 or len(org_values) != 1 or set(query) - {"owner", "organization"}:
                        status = 400
                        self._send(status, {"error": "expected owner and optional organization=true|false"})
                        return
                    if org_values[0] not in {"true", "false"}:
                        status = 400
                        self._send(status, {"error": "organization must be true or false"})
                        return
                    repositories = CONTROL.list_repositories(owner_values[0], org_values[0] == "true")
                    status = 200
                    self._send(status, {"repositories": repositories})
                    return

                prefix = "/v1/repos/"
                if route.startswith(prefix):
                    full_name = route[len(prefix):]
                    if not full_name or "/" not in full_name or parsed.query:
                        status = 400
                        self._send(status, {"error": "expected /v1/repos/{owner}/{repository}"})
                        return
                    repository = CONTROL.inspect_repository(full_name)
                    status = 200
                    self._send(status, {"repository": repository})
                    return

                status = 404
                self._send(status, {"error": "not found"})
            except (ValueError, CONTROL.ControlError) as exc:
                status = 400
                self._send(status, {"error": str(exc)})
            except Exception:
                status = 502
                self._send(status, {"error": "upstream or bridge failure"})
            finally:
                try:
                    self._audit(route, status, started)
                except OSError:
                    # Do not silently continue if configured audit evidence cannot be written.
                    try:
                        self._send(503, {"error": "audit log unavailable; request rejected"})
                    except OSError:
                        pass

        def _method_not_allowed(self):
            self.send_header("Allow", "GET")
            self._send(405, {"error": "method not allowed; bridge is read-only"})

        def do_POST(self):
            self.send_response(405)
            self._method_not_allowed()

        def do_PUT(self):
            self.send_response(405)
            self._method_not_allowed()

        def do_PATCH(self):
            self.send_response(405)
            self._method_not_allowed()

        def do_DELETE(self):
            self.send_response(405)
            self._method_not_allowed()

    return Handler


def serve(port: int, token: str, audit_log: Path) -> None:
    if not 1 <= port <= 65535:
        raise ValueError("Port must be between 1 and 65535.")
    server = ThreadingHTTPServer(("127.0.0.1", port), make_handler(token, audit_log))
    server.daemon_threads = True
    print(f"EKTA bridge listening on http://127.0.0.1:{port} (read-only)")
    print(f"Audit log: {audit_log}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping EKTA bridge.")
    finally:
        server.shutdown()
        server.server_close()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="EKTA loopback-only read-only repository bridge")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--audit-log", type=Path,
                        default=Path.home() / ".local" / "state" / "ekta" / "bridge-audit.jsonl")
    args = parser.parse_args(argv)
    token = os.environ.get("EKTA_BRIDGE_TOKEN", "")
    if len(token) < 32:
        print("ERROR: set EKTA_BRIDGE_TOKEN to a random value of at least 32 characters.", file=sys.stderr)
        return 2
    try:
        serve(args.port, token, args.audit_log.expanduser())
        return 0
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
