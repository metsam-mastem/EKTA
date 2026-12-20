"""Loopback-only API for local model discovery, chat and governed agent inference."""
from __future__ import annotations

import ipaddress
import uuid
from pathlib import Path
from typing import Literal
from urllib.parse import urlsplit

from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel, ConfigDict, Field

from .agent_factory import AgentFactoryError
from .agent_inference import AgentInferenceService
from .inference import InferenceError, LocalInferenceGateway
from .local_inference_adapter import LocalInferenceAdapter
from .model_gateway import ModelGateway, ModelGatewayError, ModelRequest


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


class AgentInferenceRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    provider_id: Literal["ollama", "llama_cpp"]
    model: str = Field(min_length=1, max_length=120)
    objective: str = Field(min_length=1, max_length=32000)
    preferred_agent_id: str | None = Field(default=None, max_length=80)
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


def create_inference_router(
    gateway: LocalInferenceGateway | None = None,
    *,
    root: Path | None = None,
    agent_service: AgentInferenceService | None = None,
) -> APIRouter:
    local_gateway = gateway or LocalInferenceGateway()
    project_root = Path(root) if root is not None else Path(__file__).resolve().parents[2]
    local_agent_service = agent_service or AgentInferenceService(project_root, local_gateway)
    router = APIRouter(tags=["local-inference"])

    def get_gateway(request: Request) -> LocalInferenceGateway:
        return getattr(request.app.state, "local_inference_gateway", local_gateway)

    def get_agent_service(request: Request) -> AgentInferenceService:
        return getattr(request.app.state, "agent_inference_service", local_agent_service)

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


    @router.post("/api/v1/ai/platform/chat")
    def platform_local_chat(payload: ChatRequest, request: Request) -> dict:
        """Route local inference through the provider-neutral EKTA ModelGateway."""
        _require_loopback(request)
        local_adapter = LocalInferenceAdapter(
            provider_id=payload.provider_id,
            model_id=payload.model,
            gateway=get_gateway(request),
        )
        model_gateway = ModelGateway([local_adapter], remote_access_enabled=False)
        messages = tuple(item.model_dump() for item in payload.messages)
        try:
            get_gateway(request)._validate_chat(
                payload.model, list(messages), payload.temperature, payload.max_tokens
            )
            result = model_gateway.complete(ModelRequest(
                request_id=uuid.uuid4().hex,
                messages=messages,
                capability="text_generation",
                locality="local_only",
                provider_hint=payload.provider_id,
                max_output_tokens=payload.max_tokens or 1024,
                temperature=payload.temperature,
            ))
            return {
                "request_id": result.request_id,
                "provider_id": result.provider_id,
                "model": result.model_id,
                "content": result.output,
                "finish_reason": result.finish_reason,
                "usage": result.usage,
                "locality": "local_only",
                "routing": "model_gateway",
            }
        except InferenceError as exc:
            raise HTTPException(status_code=exc.status_code, detail=str(exc)) from exc
        except ModelGatewayError as exc:
            raise HTTPException(status_code=503, detail=str(exc)) from exc

    @router.post("/api/v1/ai/agent/infer")
    def local_agent_inference(payload: AgentInferenceRequest, request: Request) -> dict:
        _require_loopback(request)
        try:
            return get_agent_service(request).infer(
                provider_id=payload.provider_id,
                model=payload.model,
                objective=payload.objective,
                preferred_agent_id=payload.preferred_agent_id,
                temperature=payload.temperature,
                max_tokens=payload.max_tokens,
            )
        except AgentFactoryError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc
        except InferenceError as exc:
            raise HTTPException(status_code=exc.status_code, detail=str(exc)) from exc

    return router
