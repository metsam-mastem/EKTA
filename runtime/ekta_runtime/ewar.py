"""EKTA Engineering Workbench & Automation Runtime (EWAR).

EWAR is a governed integration facade. It discovers existing EKTA capabilities
and exposes a deliberately small, read-only invocation allowlist. Build and
artifact-producing operations remain with their canonical subsystem adapters.
"""
from __future__ import annotations

import hmac
import ipaddress
import platform
import sys
from pathlib import Path
from typing import Any

from fastapi import APIRouter, Header, HTTPException, Request

from .android_forge import doctor as android_doctor
from .android_forge import list_engines as android_list_engines


class EWAInvocationError(ValueError):
    """Raised when an operation is not in the EWAR invocation allowlist."""


class EWARemoteAccessError(PermissionError):
    """Raised when a request does not originate from a loopback client."""


# Descriptors reference canonical owners; they do not create a second registry.
_CAPABILITIES: tuple[dict[str, Any], ...] = (
    {
        "operation_id": "runtime.python.doctor",
        "owner": "EKTA Python Runtime",
        "kind": "inspection",
        "implementation_status": "IMPLEMENTED",
        "invocation_surface": ["CLI", "HTTP"],
        "invocable_through_ewar": True,
        "side_effects": [],
    },
    {
        "operation_id": "android_forge.doctor",
        "owner": "JARYAN Android Forge",
        "kind": "inspection",
        "implementation_status": "IMPLEMENTED",
        "invocation_surface": ["CLI", "HTTP"],
        "invocable_through_ewar": True,
        "side_effects": [],
    },
    {
        "operation_id": "android_forge.engines.list",
        "owner": "JARYAN Android Forge",
        "kind": "catalog",
        "implementation_status": "IMPLEMENTED",
        "invocation_surface": ["CLI", "HTTP"],
        "invocable_through_ewar": True,
        "side_effects": [],
    },
    {
        "operation_id": "uapge.engines.list",
        "owner": "UAPGE",
        "kind": "catalog",
        "implementation_status": "IMPLEMENTED",
        "invocation_surface": ["CLI"],
        "invocable_through_ewar": True,
        "side_effects": [],
    },
    {
        "operation_id": "uapge.brief.validate",
        "owner": "UAPGE",
        "kind": "validation",
        "implementation_status": "IMPLEMENTED",
        "invocation_surface": ["CLI"],
        "invocable_through_ewar": False,
        "side_effects": [],
        "reason": "The current EWAR invocation API accepts in-memory read-only inspections only.",
    },
    {
        "operation_id": "uapge.web.generate",
        "owner": "UAPGE",
        "kind": "scaffold_generation",
        "implementation_status": "IMPLEMENTED",
        "invocation_surface": ["CLI"],
        "invocable_through_ewar": False,
        "side_effects": ["filesystem_write"],
        "reason": "Use the canonical UAPGE CLI; API write invocation requires a workspace-bound approval contract.",
    },
    {
        "operation_id": "android_forge.project.init",
        "owner": "JARYAN Android Forge",
        "kind": "project_scaffold",
        "implementation_status": "IMPLEMENTED",
        "invocation_surface": ["CLI"],
        "invocable_through_ewar": False,
        "side_effects": ["filesystem_write"],
        "reason": "Use the canonical JAF CLI; API write invocation requires a workspace-bound approval contract.",
    },
    {
        "operation_id": "wbr.package_text_files",
        "owner": "EKTA Workbench Runner",
        "kind": "artifact_packaging",
        "implementation_status": "IMPLEMENTED",
        "invocation_surface": ["WBR REST", "MCP stdio"],
        "invocable_through_ewar": False,
        "side_effects": ["artifact_write"],
        "reason": "Invoke through the existing authenticated WBR REST or MCP adapter.",
    },
    {
        "operation_id": "android_forge.apk.build",
        "owner": "JARYAN Android Forge",
        "kind": "native_build",
        "implementation_status": "NOT_IMPLEMENTED",
        "invocation_surface": [],
        "invocable_through_ewar": False,
        "side_effects": ["subprocess", "filesystem_write"],
        "reason": "Gradle build runner and sandboxed build adapter are not yet implemented.",
    },
    {
        "operation_id": "python.project.build",
        "owner": "EKTA Python Runtime",
        "kind": "python_build",
        "implementation_status": "PARTIAL",
        "invocation_surface": ["Python packaging"],
        "invocable_through_ewar": False,
        "side_effects": ["subprocess", "filesystem_write"],
        "reason": "Python package/runtime exists; isolated per-project build worker is not yet implemented.",
    },
    {
        "operation_id": "zip.project.package",
        "owner": "EKTA Workbench Runner / UAPGE",
        "kind": "archive_packaging",
        "implementation_status": "PARTIAL",
        "invocation_surface": ["WBR REST", "MCP stdio"],
        "invocable_through_ewar": False,
        "side_effects": ["artifact_write"],
        "reason": "WBR currently packages bounded UTF-8 text files; general project archive policy is not implemented.",
    },
)


def list_capabilities() -> dict[str, Any]:
    """Return a stable view over existing EKTA owners and maturity boundaries."""
    operations = [dict(item, invocation_surface=list(item["invocation_surface"]),
                       side_effects=list(item["side_effects"])) for item in _CAPABILITIES]
    return {
        "schema_version": "1.0.0",
        "subsystem": "EKTA_EWAR",
        "execution_policy": "allowlist_only",
        "default_network_policy": "deny",
        "operation_count": len(operations),
        "operations": operations,
    }


def invoke_operation(operation_id: str, arguments: dict[str, Any] | None = None) -> dict[str, Any]:
    """Invoke one explicitly allowlisted, read-only inspection operation."""
    args = {} if arguments is None else arguments
    if not isinstance(args, dict) or args:
        raise EWAInvocationError("This operation accepts no arguments")
    if operation_id == "runtime.python.doctor":
        output = {
            "python": sys.version.split()[0],
            "implementation": platform.python_implementation(),
            "platform": platform.platform(),
            "executable": sys.executable,
        }
    elif operation_id == "android_forge.doctor":
        output = android_doctor()
    elif operation_id == "android_forge.engines.list":
        output = {"engines": android_list_engines()}
    elif operation_id == "uapge.engines.list":
        output = {
            "engines": [
                {"id": "web-html", "status": "IMPLEMENTED_SCAFFOLD"},
                {"id": "pwa", "status": "IMPLEMENTED_SCAFFOLD"},
                {"id": "android-apk", "status": "JAF_ADAPTER_REQUIRED"},
                {"id": "windows-exe", "status": "ADAPTER_REQUIRED"},
                {"id": "zip-portable", "status": "PARTIAL_WBR_TEXT_BUNDLE"},
            ]
        }
    else:
        raise EWAInvocationError("Operation is not enabled by the EWAR read-only invocation policy")
    return {
        "schema_version": "1.0.0",
        "operation_id": operation_id,
        "status": "INSPECTED",
        "output": output,
        "execution": {
            "mode": "local",
            "side_effects": [],
            "arbitrary_code_execution": False,
        },
    }


def _require_loopback(request: Request) -> None:
    host = request.client.host if request.client else ""
    try:
        if not ipaddress.ip_address(host).is_loopback:
            raise EWARemoteAccessError("EWAR API is restricted to loopback clients")
    except ValueError:
        raise EWARemoteAccessError("EWAR API is restricted to loopback clients") from None


def create_ewar_router(root: Path, api_token: str | None) -> APIRouter:
    """Create an authenticated loopback-only API for discovery and safe inspection."""
    router = APIRouter(prefix="/api/v1/ewar", tags=["engineering-workbench"])

    def authorize(request: Request, authorization: str | None) -> None:
        try:
            _require_loopback(request)
        except EWARemoteAccessError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc
        if not api_token or len(api_token) < 32:
            raise HTTPException(status_code=503, detail="EWAR API token is not configured")
        expected = f"Bearer {api_token}"
        if not authorization or not hmac.compare_digest(authorization, expected):
            raise HTTPException(status_code=401, detail="Invalid bearer token")

    @router.get("/capabilities")
    def capabilities(request: Request, authorization: str | None = Header(default=None)):
        authorize(request, authorization)
        return list_capabilities()

    @router.post("/invoke")
    def invoke(payload: dict[str, Any], request: Request,
               authorization: str | None = Header(default=None)):
        authorize(request, authorization)
        if set(payload) != {"operation_id", "arguments"}:
            raise HTTPException(status_code=422, detail="Expected operation_id and arguments only")
        try:
            return invoke_operation(payload["operation_id"], payload["arguments"])
        except EWAInvocationError as exc:
            raise HTTPException(status_code=403, detail=str(exc)) from exc

    return router


def main(argv: list[str] | None = None) -> int:
    """Expose the capability catalog and safe inspection calls to local scripts."""
    import argparse
    import json

    parser = argparse.ArgumentParser(prog="ekta-ewar", description="EKTA Engineering Workbench & Automation Runtime")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("capabilities", help="list canonical callable and planned capabilities")
    invoke = sub.add_parser("invoke", help="invoke an allowlisted read-only inspection operation")
    invoke.add_argument("operation_id")
    invoke.add_argument("--arguments", default="{}", help="JSON object; read-only operations currently accept {}")
    args = parser.parse_args(argv)
    if args.command == "capabilities":
        print(json.dumps(list_capabilities(), ensure_ascii=False, indent=2))
        return 0
    try:
        arguments = json.loads(args.arguments)
        result = invoke_operation(args.operation_id, arguments)
    except (json.JSONDecodeError, EWAInvocationError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
