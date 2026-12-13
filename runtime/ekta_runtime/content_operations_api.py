"""Loopback-only local CODE metadata API. No publication endpoints are exposed."""
from __future__ import annotations

import ipaddress
from urllib.parse import urlsplit
from typing import Any

from fastapi import APIRouter, HTTPException, Query, Request
from pydantic import BaseModel, ConfigDict, Field

from .content_operations import ContentConflict, ContentNotFound, ContentOperationsError

router = APIRouter(prefix="/api/v1/content-operations/items", tags=["content-operations"])


class CreateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    item: dict[str, Any]


class UpdateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    expected_revision: int = Field(strict=True, ge=1)
    changes: dict[str, Any]


def _guard(request: Request):
    host = request.client.host if request.client else ""
    try:
        if not ipaddress.ip_address(host).is_loopback:
            raise HTTPException(403, "CODE local API is restricted to loopback")
    except ValueError:
        raise HTTPException(403, "CODE local API is restricted to loopback") from None
    origin = request.headers.get("origin")
    site = request.headers.get("sec-fetch-site", "").lower()
    if origin and origin != "null":
        parsed = urlsplit(origin)
        if parsed.scheme not in {"http", "https"} or parsed.netloc.lower() != request.headers.get("host", "").lower():
            raise HTTPException(403, "Cross-origin CODE mutation is blocked")
    elif origin == "null" and site not in {"none", "same-origin"}:
        raise HTTPException(403, "Opaque cross-site CODE request is blocked")
    if site and site not in {"same-origin", "none"}:
        raise HTTPException(403, "Cross-site CODE request is blocked")


def _store(request: Request):
    store = getattr(request.app.state, "content_operations_store", None)
    if store is None:
        raise HTTPException(503, "CODE content store is not configured")
    return store


def _translate(error: ContentOperationsError):
    if isinstance(error, ContentNotFound):
        raise HTTPException(404, str(error)) from error
    if isinstance(error, ContentConflict):
        raise HTTPException(409, str(error)) from error
    raise HTTPException(422, str(error)) from error


@router.post("", status_code=201)
def create_item(payload: CreateRequest, request: Request):
    _guard(request)
    try:
        return _store(request).create(payload.item)
    except ContentOperationsError as error:
        _translate(error)


@router.get("")
def list_items(request: Request, limit: int = Query(50, ge=1, le=100), offset: int = Query(0, ge=0)):
    _guard(request)
    return _store(request).list(limit, offset)


@router.get("/{content_id}/revisions")
def get_item_revisions(content_id: str, request: Request):
    _guard(request)
    try:
        return _store(request).get_revisions(content_id)
    except ContentOperationsError as error:
        _translate(error)


@router.get("/{content_id}")
def get_item(content_id: str, request: Request):
    _guard(request)
    try:
        return _store(request).get(content_id)
    except ContentOperationsError as error:
        _translate(error)


@router.patch("/{content_id}")
def update_item(content_id: str, payload: UpdateRequest, request: Request):
    _guard(request)
    try:
        return _store(request).update(content_id, payload.changes, payload.expected_revision)
    except ContentOperationsError as error:
        _translate(error)
