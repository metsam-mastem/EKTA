"""OpenAI-compatible chat-completions adapter with injected transport.

No HTTP client is created implicitly. The application must inject a transport,
endpoint, and credential. This supports local OpenAI-compatible servers and
remote gateways without coupling the runtime to a vendor SDK.
"""
from __future__ import annotations

import json
from typing import Any, Protocol

from .model_gateway import (
    ModelGatewayError,
    ModelRequest,
    ModelResponse,
    ProviderUnavailable,
)


class JsonHttpTransport(Protocol):
    def post_json(
        self,
        url: str,
        payload: dict[str, Any],
        *,
        headers: dict[str, str],
        timeout_seconds: float,
    ) -> dict[str, Any]:
        """POST JSON and return a decoded JSON object."""


class OpenAICompatibleAdapter:
    def __init__(
        self,
        *,
        provider_id: str,
        model_id: str,
        base_url: str,
        locality: str,
        transport: JsonHttpTransport,
        api_key: str | None = None,
        timeout_seconds: float = 60.0,
        capabilities: frozenset[str] = frozenset({"text_generation"}),
    ) -> None:
        if not provider_id.strip() or not model_id.strip():
            raise ValueError("provider_id and model_id are required")
        if locality not in {"local", "remote"}:
            raise ValueError("locality must be local or remote")
        if not base_url.startswith(("http://", "https://")):
            raise ValueError("base_url must be an explicit HTTP(S) URL")
        if timeout_seconds <= 0 or timeout_seconds > 600:
            raise ValueError("timeout_seconds must be in (0, 600]")
        self.provider_id = provider_id
        self.model_id = model_id
        self.base_url = base_url.rstrip("/")
        self.locality = locality
        self.transport = transport
        self.api_key = api_key
        self.timeout_seconds = timeout_seconds
        self.capabilities = capabilities

    def complete(self, request: ModelRequest) -> ModelResponse:
        if request.capability != "text_generation":
            raise ModelGatewayError("adapter only supports text_generation")
        payload = {
            "model": self.model_id,
            "messages": list(request.messages),
            "max_tokens": request.max_output_tokens,\n        }\n        if request.temperature is not None:\n            payload["temperature"] = request.temperature\n        #
        }
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        try:
            data = self.transport.post_json(
                f"{self.base_url}/chat/completions",
                payload,
                headers=headers,
                timeout_seconds=self.timeout_seconds,
            )
        except ProviderUnavailable:
            raise
        except TimeoutError as exc:
            raise ProviderUnavailable("provider request timed out", retryable=True) from exc
        except OSError as exc:
            raise ProviderUnavailable("provider transport unavailable", retryable=True) from exc
        except (ValueError, json.JSONDecodeError) as exc:
            raise ModelGatewayError("provider returned invalid JSON") from exc

        try:
            choice = data["choices"][0]
            message = choice["message"]
            content = message["content"]
            if not isinstance(content, (str, list)):
                raise TypeError("unsupported message content")
            usage_raw = data.get("usage") or {}
            usage = {
                key: int(usage_raw[key])
                for key in ("prompt_tokens", "completion_tokens", "total_tokens")
                if key in usage_raw
            }
            finish_reason = str(choice.get("finish_reason") or "unknown")
        except (KeyError, IndexError, TypeError, ValueError) as exc:
            raise ModelGatewayError("provider response does not match chat-completions contract") from exc

        return ModelResponse(
            request_id=request.request_id,
            provider_id=self.provider_id,
            model_id=str(data.get("model") or self.model_id),
            output=content,
            finish_reason=finish_reason,
            usage=usage,
        )
