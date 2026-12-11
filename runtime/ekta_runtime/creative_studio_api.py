"""Loopback-only HTTP API for Creative Studio project metadata."""
from __future__ import annotations

import ipaddress
from typing import Any
from urllib.parse import urlsplit

from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel, ConfigDict, Field

from .creative_projects import (
    CreativeProjectConflict,
    CreativeProjectError,
    CreativeProjectNotFound,
)

router = APIRouter(
    prefix="/api/v1/creative-studio/projects",
    tags=["creative-studio"],
)


class ProjectCreateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    project: dict[str, Any]


class ProjectUpdateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    expected_revision: int = Field(strict=True, ge=1)
    changes: dict[str, Any]


def _require_loopback(request: Request) -> None:
    host = request.client.host if request.client else ""
    try:
        if not ipaddress.ip_address(host).is_loopback:
            raise HTTPException(status_code=403, detail="Creative Studio API is restricted to loopback clients")
    except ValueError:
        raise HTTPException(status_code=403, detail="Creative Studio API is restricted to loopback clients") from None

    origin = request.headers.get("origin")
    fetch_site = request.headers.get("sec-fetch-site", "").lower()
    if origin and origin != "null":
        parsed = urlsplit(origin)
        if parsed.scheme not in {"http", "https"} or parsed.netloc.lower() != request.headers.get("host", "").lower():
            raise HTTPException(status_code=403, detail="Cross-origin Creative Studio requests are blocked")
    elif origin == "null" and fetch_site not in {"none", "same-origin"}:
        raise HTTPException(status_code=403, detail="Opaque cross-site Creative Studio requests are blocked")
    if fetch_site and fetch_site not in {"same-origin", "none"}:
        raise HTTPException(status_code=403, detail="Cross-site Creative Studio requests are blocked")


def _store(request: Request):
    store = getattr(request.app.state, "creative_project_store", None)
    if store is None:
        raise HTTPException(status_code=503, detail="Creative Studio project store is not configured")
    return store


def _raise_http_error(error: CreativeProjectError) -> None:
    if isinstance(error, CreativeProjectNotFound):
        raise HTTPException(status_code=404, detail=str(error)) from error
    if isinstance(error, CreativeProjectConflict):
        raise HTTPException(status_code=409, detail=str(error)) from error
    raise HTTPException(status_code=422, detail=str(error)) from error


@router.post("", status_code=201)
def create_project(payload: ProjectCreateRequest, request: Request):
    _require_loopback(request)
    try:
        return _store(request).create(payload.project)
    except CreativeProjectError as error:
        _raise_http_error(error)


@router.get("/{project_id}")
def read_project(project_id: str, request: Request):
    _require_loopback(request)
    try:
        return _store(request).get(project_id)
    except CreativeProjectError as error:
        _raise_http_error(error)


@router.patch("/{project_id}")
def update_project(project_id: str, payload: ProjectUpdateRequest, request: Request):
    _require_loopback(request)
    try:
        return _store(request).update(
            project_id,
            payload.changes,
            expected_revision=payload.expected_revision,
        )
    except CreativeProjectError as error:
        _raise_http_error(error)
