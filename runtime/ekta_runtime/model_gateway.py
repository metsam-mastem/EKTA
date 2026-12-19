"""Provider-neutral model gateway with explicit locality and bounded fallback.

This module defines an adapter boundary. It does not install SDKs, read secrets,
make network requests, or infer permission to send data to remote providers.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Protocol


class ModelGatewayError(RuntimeError):
    """Base error for model gateway routing and invocation."""


class NoEligibleProvider(ModelGatewayError):
    """No configured provider satisfies the request and policy."""


class ProviderUnavailable(ModelGatewayError):
    """A provider is temporarily unavailable; fallback may be considered."""

    def __init__(self, message: str, *, retryable: bool = False):
        super().__init__(message)
        self.retryable = retryable


@dataclass(frozen=True)
class ModelRequest:
    request_id: str
    messages: tuple[dict[str, Any], ...]
    capability: str = "text_generation"
    locality: str = "local_only"
    provider_hint: str | None = None
    max_output_tokens: int = 1024
    temperature: float | None = None

    def __post_init__(self) -> None:
        if not self.request_id.strip():
            raise ValueError("request_id is required")
        if not self.messages:
            raise ValueError("at least one message is required")
        if self.locality not in {"local_only", "prefer_local", "remote_allowed"}:
            raise ValueError("unsupported locality policy")
        if self.max_output_tokens < 1 or self.max_output_tokens > 131072:
            raise ValueError("max_output_tokens must be between 1 and 131072")
        if self.temperature is not None and (
            isinstance(self.temperature, bool)
            or not isinstance(self.temperature, (int, float))
            or not 0 <= self.temperature <= 2
        ):
            raise ValueError("temperature must be between 0 and 2")


@dataclass(frozen=True)
class ModelResponse:
    request_id: str
    provider_id: str
    model_id: str
    output: Any
    finish_reason: str = "stop"
    usage: dict[str, int] = field(default_factory=dict)


class ModelAdapter(Protocol):
    provider_id: str
    locality: str
    capabilities: frozenset[str]

    def complete(self, request: ModelRequest) -> ModelResponse:
        """Execute one request using an explicitly configured provider."""


class ModelGateway:
    """Selects an injected adapter; all provider I/O remains adapter-owned."""

    def __init__(
        self,
        adapters: list[ModelAdapter] | tuple[ModelAdapter, ...],
        *,
        remote_access_enabled: bool = False,
        provider_order: tuple[str, ...] = (),
    ) -> None:
        self.remote_access_enabled = remote_access_enabled
        self.provider_order = provider_order
        self._adapters: dict[str, ModelAdapter] = {}
        for adapter in adapters:
            provider_id = str(adapter.provider_id).strip()
            if not provider_id or provider_id in self._adapters:
                raise ValueError(f"missing or duplicate provider_id: {provider_id!r}")
            if adapter.locality not in {"local", "remote"}:
                raise ValueError(f"invalid locality for provider {provider_id}")
            self._adapters[provider_id] = adapter

    def eligible_providers(self, request: ModelRequest) -> list[str]:
        candidates = [
            adapter for adapter in self._adapters.values()
            if request.capability in adapter.capabilities
            and (adapter.locality == "local" or (
                request.locality != "local_only" and self.remote_access_enabled
            ))
        ]
        if request.provider_hint:
            candidates = [a for a in candidates if a.provider_id == request.provider_hint]
        order = {provider_id: index for index, provider_id in enumerate(self.provider_order)}
        if request.locality == "prefer_local":
            candidates.sort(key=lambda a: (
                0 if a.locality == "local" else 1,
                order.get(a.provider_id, len(order)),
                a.provider_id,
            ))
        else:
            candidates.sort(key=lambda a: (
                order.get(a.provider_id, len(order)), a.provider_id
            ))
        return [adapter.provider_id for adapter in candidates]

    def complete(self, request: ModelRequest) -> ModelResponse:
        candidates = self.eligible_providers(request)
        if not candidates:
            raise NoEligibleProvider("no provider satisfies capability and locality policy")
        last_error: ProviderUnavailable | None = None
        for provider_id in candidates:
            adapter = self._adapters[provider_id]
            try:
                response = adapter.complete(request)
            except ProviderUnavailable as exc:
                last_error = exc
                if not exc.retryable:
                    raise
                continue
            if response.request_id != request.request_id:
                raise ModelGatewayError("provider response request_id mismatch")
            if response.provider_id != provider_id:
                raise ModelGatewayError("provider response provider_id mismatch")
            if not response.model_id.strip():
                raise ModelGatewayError("provider response model_id is required")
            return response
        raise NoEligibleProvider("all eligible providers were unavailable") from last_error
