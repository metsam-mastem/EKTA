"""Read-only, loopback-first client for a FLUJO runtime instance."""
from __future__ import annotations

import ipaddress
import json
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode, urlsplit
from urllib.request import Request, urlopen
from typing import Any, Callable


class FlujoAPIError(RuntimeError):
    """Raised when FLUJO cannot serve a valid JSON response."""


class FlujoClient:
    """Small read-only API adapter; write operations are intentionally absent."""

    def __init__(
        self,
        base_url: str = "http://127.0.0.1:4200",
        *,
        bearer_token: str | None = None,
        timeout: float = 10.0,
        allow_remote: bool = False,
        opener: Callable[..., Any] | None = None,
    ) -> None:
        parsed = urlsplit(base_url)
        if parsed.scheme not in {"http", "https"} or not parsed.hostname:
            raise ValueError("base_url must be an absolute HTTP(S) URL")
        if parsed.username or parsed.password or parsed.query or parsed.fragment:
            raise ValueError("base_url must not contain credentials, query or fragment")
        if parsed.path not in {"", "/"}:
            raise ValueError("base_url must be an origin without a path prefix")

        hostname = parsed.hostname.lower()
        loopback = hostname == "localhost"
        if not loopback:
            try:
                loopback = ipaddress.ip_address(hostname).is_loopback
            except ValueError:
                loopback = False

        if not loopback:
            if not allow_remote:
                raise ValueError("remote FLUJO access is disabled; use loopback or explicitly enable remote HTTPS")
            if parsed.scheme != "https":
                raise ValueError("remote FLUJO access requires HTTPS")
            if not bearer_token:
                raise ValueError("remote FLUJO access requires a bearer token")

        if timeout <= 0:
            raise ValueError("timeout must be positive")

        self.base_url = f"{parsed.scheme}://{parsed.netloc}"
        self.bearer_token = bearer_token
        self.timeout = timeout
        self._opener = opener or urlopen

    def _get(self, path: str, params: dict[str, str] | None = None) -> Any:
        url = self.base_url + path
        if params:
            url += "?" + urlencode(params)
        headers = {"Accept": "application/json"}
        if self.bearer_token:
            headers["Authorization"] = f"Bearer {self.bearer_token}"
        request = Request(url, headers=headers, method="GET")
        try:
            with self._opener(request, timeout=self.timeout) as response:
                status = getattr(response, "status", 200)
                payload = response.read()
        except HTTPError as exc:
            detail = exc.read(2048).decode("utf-8", "replace")
            raise FlujoAPIError(f"FLUJO returned HTTP {exc.code}: {detail}") from exc
        except (URLError, TimeoutError, OSError) as exc:
            raise FlujoAPIError(f"FLUJO request failed: {exc}") from exc

        if status < 200 or status >= 300:
            raise FlujoAPIError(f"FLUJO returned HTTP {status}")
        try:
            return json.loads(payload.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise FlujoAPIError("FLUJO returned a non-JSON or invalid UTF-8 response") from exc

    def health(self) -> Any:
        return self._get("/api/operations/status")

    def list_flows(self) -> Any:
        return self._get("/api/flow")

    def get_flow(self, flow_id: str) -> Any:
        if not flow_id:
            raise ValueError("flow_id must not be empty")
        return self._get(f"/api/flow/{quote(flow_id, safe='')}")

    def list_active_runs(self) -> Any:
        return self._get("/api/runs/active")

    def list_human_tasks(self, *, include_finished: bool = False) -> Any:
        params = {"include": "finished"} if include_finished else None
        return self._get("/api/human-tasks", params)

    def list_approvals(self) -> Any:
        return self._get("/api/approvals")

    def list_flow_models(self, flow_id: str) -> Any:
        if not flow_id:
            raise ValueError("flow_id must not be empty")
        return self._get(f"/api/flow/{quote(flow_id, safe='')}/models")
