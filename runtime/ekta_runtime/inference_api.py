"""Loopback-only API for local model discovery and chat inference."""
from __future__ import annotations

import ipaddress
from typing import Literal
from urllib.parse import urlsplit

from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel, ConfigDict, Field

from .inference import InferenceError, LocalInferenceGateway


class ChatMessage(BaseModel):
    model_config = ConfigDict(extra="forbid")
    role: Literal["system", "user", "assistant"]
    content: str = Field(max_length=32000)


class ChatRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    provider_id: Literal["ollama", "llama_cpp"]
    model: str = Field(min_length=1, max_length=120)
    messages: list[ChatMessage] = Field(min_length=1, max_length=50)
    temperature: float | None = Field(default=None, ge=0, le=2)
    max_tokens: int | None = Field(default=None, ge=1, le=8192)


def _require_loopback(request: Request) -> None:
    host = request.client.host if request.client else ""
    try:
        if not ipaddress.ip_address(host).is_loopback:
            raise HTTPException(status_code=403, detail="Local inference API is restricted to loopback clients")
    except ValueError:
        raise HTTPException(status_code=403, detail="Local inference API is restricted to loopback clients") from None
    origin = request.headers.get("origin")
    fetch_site = request.headers.get("sec-fetch-site", "").lower()
    if origin and origin != "null":
        parsed = urlsplit(origin)
        if parsed.scheme not in {"http", "https"} or parsed.netloc.lower() != request.headers.get("host", "").lower():
            raise HTTPException(status_code=403, detail="Cross-origin local inference requests are blocked")
    elif origin == "null" and fetch_site not in {"none", "same-origin"}:
        raise HTTPException(status_code=403, detail="Opaque cross-site local inference requests are blocked")
    if fetch_site and fetch_site not in {"same-origin", "none"}:
        raise HTTPException(status_code=403, detail="Cross-site local inference requests are blocked")


def create_inference_router(gateway: LocalInferenceGateway | None = None) -> APIRouter:
    local_gateway = gateway or LocalInferenceGateway()
    router = APIRouter(tags=["local-inference"])

    def get_gateway(request: Request) -> LocalInferenceGateway:
        return getattr(request.app.state, "local_inference_gateway", local_gateway)

    @router.get("/api/v1/ai/providers")
    def list_local_providers(request: Request) -> dict:
        _require_loopback(request)
        return get_gateway(request).provider_status()

    @router.get("/api/v1/ai/models/{provider_id}")
    def list_local_models(provider_id: str, request: Request) -> dict:
        _require_loopback(request)
        try:
            return get_gateway(request).list_models(provider_id)
        except InferenceError as exc:
            raise HTTPException(status_code=exc.status_code, detail=str(exc)) from exc

    @router.post("/api/v1/ai/chat")
    def local_chat(payload: ChatRequest, request: Request) -> dict:
        _require_loopback(request)
        try:
            messages = [item.model_dump() for item in payload.messages]
            return get_gateway(request).chat(
                payload.provider_id,
                payload.model,
                messages,
                temperature=payload.temperature,
                max_tokens=payload.max_tokens,
            )
        except InferenceError as exc:
            raise HTTPException(status_code=exc.status_code, detail=str(exc)) from exc

    return router
