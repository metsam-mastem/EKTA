"""JARYAN Workstation V0.1: local, read-only control-plane bootstrap.

This module deliberately does not execute commands or mutate devices.
"""
from __future__ import annotations

import argparse
from typing import Literal

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field
import uvicorn

SERVICE_VERSION = "0.1.0"
API_PREFIX = "/api/v1/workstation"

app = FastAPI(
    title="JARYAN Workstation Local Control API",
    version=SERVICE_VERSION,
    docs_url="/docs",
    redoc_url=None,
)


class ActionPlanRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    request_id: str = Field(min_length=1, max_length=80, pattern=r"^[A-Za-z0-9._:-]+$")
    action: Literal[
        "inspect_workspace",
        "inspect_runtime",
        "build_project",
        "run_tests",
        "install_dependency",
        "device_mutation",
    ]
    target: str = Field(min_length=1, max_length=160)
    reason: str = Field(min_length=1, max_length=500)


@app.exception_handler(RequestValidationError)
async def validation_error_handler(_request, exc: RequestValidationError):
    return JSONResponse(status_code=400, content={"error": "invalid_request", "details": exc.errors()})


@app.get(f"{API_PREFIX}/health")
def health():
    return {
        "service": "jaryan-workstation",
        "status": "ok",
        "version": SERVICE_VERSION,
        "execution_enabled": False,
    }


@app.get(f"{API_PREFIX}/capabilities")
def capabilities():
    return {
        "runtime_mode": "local-first",
        "policy": "deny-by-default",
        "capabilities": [
            {"id": "WORKSTATION_HEALTH_READ", "state": "available"},
            {"id": "ACTION_PLAN_PREVIEW", "state": "available"},
            {"id": "HOST_COMMAND_EXECUTION", "state": "disabled"},
            {"id": "DEVICE_MUTATION", "state": "prohibited"},
        ],
    }


@app.post(f"{API_PREFIX}/actions/plan")
def plan_action(request: ActionPlanRequest):
    # V0.1 intentionally has no trusted authorization broker or execution broker.
    # Never infer approval from caller input, model output or a successful plan response.
    return {
        "request_id": request.request_id,
        "decision": "DENY",
        "execution_started": False,
        "reasons": ["authorization_broker_unavailable", "execution_disabled"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the JARYAN Workstation local control API")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("--port must be between 1 and 65535")
    uvicorn.run(app, host="127.0.0.1", port=args.port, access_log=False)


if __name__ == "__main__":
    main()
