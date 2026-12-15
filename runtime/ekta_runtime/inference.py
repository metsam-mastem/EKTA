"""Loopback-only adapters for local model inference runtimes.

No provider is contacted during import or application startup. Requests are made
only after a local client explicitly calls a gateway operation.
"""
from __future__ import annotations

import ipaddress
import json
import os
import re
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import (
    HTTPHandler,
    HTTPRedirectHandler,
    ProxyHandler,
    Request,
    build_opener,
)

MAX_RESPONSE_BYTES = 4 * 1024 * 1024
MAX_REQUEST_BYTES = 128 * 1024
MODEL_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:/-]{0,119}$")
PROVIDERS = {
    "ollama": {
        "label": "Ollama",
        "default_url": "http://127.0.0.1:11434",
        "models_path": "/api/tags",
        "chat_path": "/api/chat",
    },
    "llama_cpp": {
        "label": "llama.cpp server",
        "default_url": "http://127.0.0.1:8080",
        "models_path": "/v1/models",
        "chat_path": "/v1/chat/completions",
    },
}


class InferenceError(RuntimeError):
    """A local inference provider could not safely complete a request."""

    def __init__(self, message: str, *, status_code: int = 503):
        super().__init__(message)
        self.status_code = status_code


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise HTTPError(req.full_url, code, "Provider redirects are blocked", headers, fp)


class LocalInferenceGateway:
    """Small standard-library client for explicitly configured loopback runtimes."""

    def __init__(
        self,
        provider_urls: dict[str, str] | None = None,
        *,
        timeout: float = 30.0,
    ):
        self.provider_urls = dict(provider_urls or {
            "ollama": os.environ.get("EKTA_OLLAMA_URL", "http://127.0.0.1:11434"),
            "llama_cpp": os.environ.get("EKTA_LLAMA_CPP_URL", "http://127.0.0.1:8080"),
        })
        self.timeout = max(1.0, min(float(timeout), 120.0))
        self._opener = build_opener(ProxyHandler({}), HTTPHandler(), _NoRedirect())

    @staticmethod
    def _validate_base_url(raw_url: str) -> str:
        if not isinstance(raw_url, str) or not raw_url or len(raw_url) > 300:
            raise InferenceError("Provider endpoint is not configured as a valid URL")
        from urllib.parse import urlsplit

        try:
            parts = urlsplit(raw_url)
            host = parts.hostname
            port = parts.port
            is_loopback = bool(host and ipaddress.ip_address(host).is_loopback)
        except ValueError:
            is_loopback = False
            host = None
            port = None
            parts = None
        if (
            parts is None
            or parts.scheme != "http"
            or not is_loopback
            or parts.username is not None
            or parts.password is not None
            or parts.query
            or parts.fragment
            or parts.path not in ("", "/")
            or (port is not None and not 1 <= port <= 65535)
        ):
            raise InferenceError(
                "Only plain HTTP endpoints on a literal loopback IP are allowed",
                status_code=403,
            )
        authority = f"[{host}]" if ":" in host else host
        return f"http://{authority}" + (f":{port}" if port is not None else "")

    def provider_status(self) -> dict[str, Any]:
        items = []
        for provider_id, spec in PROVIDERS.items():
            raw = self.provider_urls.get(provider_id, spec["default_url"])
            try:
                base_url = self._validate_base_url(raw)
                configured = True
                reason = None
            except InferenceError as exc:
                base_url = None
                configured = False
                reason = str(exc)
            items.append({
                "provider_id": provider_id,
                "label": spec["label"],
                "configured": configured,
                "base_url": base_url,
                "status": "not_probed",
                "reason": reason,
                "automatic_download": False,
                "automatic_execution": False,
            })
        return {"providers": items, "count": len(items), "network_policy": "loopback_only"}

    def _provider(self, provider_id: str) -> tuple[dict[str, str], str]:
        spec = PROVIDERS.get(provider_id)
        if spec is None:
            raise InferenceError(f"Unknown local inference provider: {provider_id}", status_code=404)
        raw = self.provider_urls.get(provider_id, spec["default_url"])
        return spec, self._validate_base_url(raw)

    def _request(
        self,
        provider_id: str,
        path: str,
        payload: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        _, base_url = self._provider(provider_id)
        body = None if payload is None else json.dumps(payload, ensure_ascii=False).encode("utf-8")
        if body is not None and len(body) > MAX_REQUEST_BYTES:
            raise InferenceError("Inference request exceeds the configured size limit", status_code=413)
        request = Request(
            base_url + path,
            data=body,
            headers={
                "Accept": "application/json",
                "Content-Type": "application/json",
                "User-Agent": "EKTA-Local-Inference/0.1",
            },
            method="GET" if body is None else "POST",
        )
        try:
            with self._opener.open(request, timeout=self.timeout) as response:
                raw = response.read(MAX_RESPONSE_BYTES + 1)
        except HTTPError as exc:
            if 300 <= exc.code < 400:
                raise InferenceError("Provider redirects are blocked by local-only policy", status_code=502) from exc
            raise InferenceError(f"Local provider returned HTTP {exc.code}", status_code=502) from exc
        except (URLError, TimeoutError, OSError) as exc:
            raise InferenceError("Local inference provider is unavailable", status_code=503) from exc
        if len(raw) > MAX_RESPONSE_BYTES:
            raise InferenceError("Local provider response exceeds the configured size limit", status_code=502)
        try:
            data = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise InferenceError("Local provider returned invalid JSON", status_code=502) from exc
        if not isinstance(data, dict):
            raise InferenceError("Local provider response must be a JSON object", status_code=502)
        return data

    def list_models(self, provider_id: str) -> dict[str, Any]:
        spec, _ = self._provider(provider_id)
        data = self._request(provider_id, spec["models_path"])
        if provider_id == "ollama":
            raw_models = data.get("models")
            if not isinstance(raw_models, list):
                raise InferenceError("Ollama model response has no models list", status_code=502)
            models = [
                {
                    "id": item.get("name"),
                    "modified_at": item.get("modified_at"),
                    "size_bytes": item.get("size"),
                    "digest": item.get("digest"),
                }
                for item in raw_models if isinstance(item, dict) and isinstance(item.get("name"), str)
            ]
        else:
            raw_models = data.get("data")
            if not isinstance(raw_models, list):
                raise InferenceError("llama.cpp model response has no data list", status_code=502)
            models = [
                {"id": item.get("id"), "owned_by": item.get("owned_by")}
                for item in raw_models if isinstance(item, dict) and isinstance(item.get("id"), str)
            ]
        return {"provider_id": provider_id, "models": models, "count": len(models)}

    @staticmethod
    def _validate_chat(
        model: str,
        messages: list[dict[str, str]],
        temperature: float | None,
        max_tokens: int | None,
    ) -> None:
        if not isinstance(model, str) or not MODEL_ID_RE.fullmatch(model):
            raise InferenceError("Model identifier is invalid", status_code=422)
        if not isinstance(messages, list) or not 1 <= len(messages) <= 50:
            raise InferenceError("Provide between 1 and 50 chat messages", status_code=422)
        has_user = False
        for item in messages:
            if not isinstance(item, dict) or set(item) - {"role", "content"}:
                raise InferenceError("Each message must contain only role and content", status_code=422)
            if item.get("role") not in {"system", "user", "assistant"}:
                raise InferenceError("Chat message role is not allowed", status_code=422)
            if not isinstance(item.get("content"), str) or len(item["content"]) > 32000:
                raise InferenceError("Chat message content must be text of at most 32000 characters", status_code=422)
            has_user = has_user or item["role"] == "user"
        if not has_user:
            raise InferenceError("At least one user message is required", status_code=422)
        if temperature is not None and (isinstance(temperature, bool) or not isinstance(temperature, (int, float)) or not 0 <= temperature <= 2):
            raise InferenceError("temperature must be between 0 and 2", status_code=422)
        if max_tokens is not None and (isinstance(max_tokens, bool) or not isinstance(max_tokens, int) or not 1 <= max_tokens <= 8192):
            raise InferenceError("max_tokens must be an integer between 1 and 8192", status_code=422)

    def chat(
        self,
        provider_id: str,
        model: str,
        messages: list[dict[str, str]],
        *,
        temperature: float | None = None,
        max_tokens: int | None = None,
    ) -> dict[str, Any]:
        spec, _ = self._provider(provider_id)
        self._validate_chat(model, messages, temperature, max_tokens)
        if provider_id == "ollama":
            options: dict[str, Any] = {}
            if temperature is not None:
                options["temperature"] = temperature
            if max_tokens is not None:
                options["num_predict"] = max_tokens
            payload: dict[str, Any] = {"model": model, "messages": messages, "stream": False}
            if options:
                payload["options"] = options
            data = self._request(provider_id, spec["chat_path"], payload)
            message = data.get("message")
            if not isinstance(message, dict) or not isinstance(message.get("content"), str):
                raise InferenceError("Ollama chat response has no message content", status_code=502)
            return {
                "provider_id": provider_id,
                "model": model,
                "content": message["content"],
                "done": data.get("done"),
                "usage": {
                    "prompt_tokens": data.get("prompt_eval_count"),
                    "completion_tokens": data.get("eval_count"),
                },
            }

        payload = {"model": model, "messages": messages, "stream": False}
        if temperature is not None:
            payload["temperature"] = temperature
        if max_tokens is not None:
            payload["max_tokens"] = max_tokens
        data = self._request(provider_id, spec["chat_path"], payload)
        choices = data.get("choices")
        if not isinstance(choices, list) or not choices or not isinstance(choices[0], dict):
            raise InferenceError("llama.cpp chat response has no choices", status_code=502)
        message = choices[0].get("message")
        if not isinstance(message, dict) or not isinstance(message.get("content"), str):
            raise InferenceError("llama.cpp chat response has no message content", status_code=502)
        return {
            "provider_id": provider_id,
            "model": model,
            "content": message["content"],
            "finish_reason": choices[0].get("finish_reason"),
            "usage": data.get("usage", {}),
        }
