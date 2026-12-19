"""Bridge the shared ModelGateway to EKTA's existing loopback inference service.

This adapter deliberately reuses LocalInferenceGateway rather than creating a
second Ollama/llama.cpp transport, endpoint policy, or model discovery client.
"""
from __future__ import annotations

from .inference import InferenceError, LocalInferenceGateway
from .model_gateway import (
    ModelGatewayError,
    ModelRequest,
    ModelResponse,
    ProviderUnavailable,
)


class LocalInferenceAdapter:
    def __init__(
        self,
        *,
        provider_id: str,
        model_id: str,
        gateway: LocalInferenceGateway,
    ) -> None:
        if provider_id not in {"ollama", "llama_cpp"}:
            raise ValueError("provider_id must be an existing local inference provider")
        if not model_id.strip():
            raise ValueError("model_id is required")
        self.provider_id = provider_id
        self.model_id = model_id
        self.locality = "local"
        self.capabilities = frozenset({"text_generation"})
        self.gateway = gateway

    def complete(self, request: ModelRequest) -> ModelResponse:
        if request.capability != "text_generation":
            raise ModelGatewayError("local inference adapter only supports text_generation")
        try:
            result = self.gateway.chat(
                self.provider_id,
                self.model_id,
                list(request.messages),
                max_tokens=request.max_output_tokens,\n                temperature=request.temperature,
            )
        except InferenceError as exc:
            if exc.status_code == 503:
                raise ProviderUnavailable(str(exc), retryable=True) from exc
            raise ModelGatewayError(str(exc)) from exc
        return ModelResponse(
            request_id=request.request_id,
            provider_id=self.provider_id,
            model_id=self.model_id,
            output=result.get("content"),
            finish_reason=str(result.get("finish_reason") or "stop"),
            usage={
                key: int(value)
                for key, value in (result.get("usage") or {}).items()
                if isinstance(value, int) and not isinstance(value, bool)
            },
        )
