"""Read-only Upload-Post API client for EKTA social connector workflows.

This adapter reads account media and Instagram audio metadata. It deliberately
does not download preview audio, publish content, or mutate connected accounts.
"""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Callable, Mapping


class UploadPostError(RuntimeError):
    """Base error for Upload-Post connector operations."""


class UploadPostConfigurationError(UploadPostError):
    """Raised when local connector configuration or inputs are invalid."""


class UploadPostProviderError(UploadPostError):
    """Raised when Upload-Post rejects or cannot fulfil a request."""


class UploadPostTransportError(UploadPostError):
    """Raised when the provider cannot be reached or returns invalid data."""


class UploadPostClient:
    BASE_URL = "https://api.upload-post.com/api"
    ALLOWED_AUDIO_TYPES = {"music", "original_sound"}
    MAX_RESPONSE_BYTES = 5 * 1024 * 1024

    def __init__(
        self,
        api_key: str,
        *,
        timeout_seconds: float = 20.0,
        opener: Callable[..., Any] = urllib.request.urlopen,
    ) -> None:
        if not isinstance(api_key, str) or not api_key.strip():
            raise UploadPostConfigurationError("UPLOAD_POST_API_KEY is required")
        if not 0 < timeout_seconds <= 60:
            raise UploadPostConfigurationError("timeout_seconds must be > 0 and <= 60")
        self._api_key = api_key.strip()
        self._timeout_seconds = timeout_seconds
        self._opener = opener

    @classmethod
    def from_env(cls, *, timeout_seconds: float = 20.0) -> "UploadPostClient":
        api_key = os.environ.get("UPLOAD_POST_API_KEY")
        if not api_key:
            raise UploadPostConfigurationError("UPLOAD_POST_API_KEY is not configured")
        return cls(api_key, timeout_seconds=timeout_seconds)

    def _get(self, path: str, params: Mapping[str, Any]) -> dict[str, Any]:
        if path.startswith("/") or ".." in path or "://" in path:
            raise UploadPostConfigurationError("Provider path must be relative")
        query = urllib.parse.urlencode(
            {key: value for key, value in params.items() if value is not None}
        )
        url = f"{self.BASE_URL}/{path}" + (f"?{query}" if query else "")
        request = urllib.request.Request(
            url,
            headers={
                "Authorization": f"Apikey {self._api_key}",
                "Accept": "application/json",
            },
            method="GET",
        )
        try:
            with self._opener(request, timeout=self._timeout_seconds) as response:
                raw = response.read(self.MAX_RESPONSE_BYTES + 1)
        except urllib.error.HTTPError as exc:
            raise UploadPostProviderError(
                f"Upload-Post returned HTTP {exc.code}"
            ) from None
        except (urllib.error.URLError, TimeoutError, OSError):
            raise UploadPostTransportError("Upload-Post request failed") from None
        if len(raw) > self.MAX_RESPONSE_BYTES:
            raise UploadPostTransportError(
                f"Upload-Post response exceeds {self.MAX_RESPONSE_BYTES} bytes"
            )
        try:
            payload = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            raise UploadPostTransportError(
                "Upload-Post returned invalid JSON"
            ) from None
        if not isinstance(payload, dict):
            raise UploadPostTransportError("Upload-Post response must be an object")
        if payload.get("success") is False:
            raise UploadPostProviderError(
                str(payload.get("error_code") or "provider_request_failed")
            )
        return payload

    def search_instagram_audio(
        self,
        *,
        profile: str,
        audio_type: str = "music",
        query: str | None = None,
    ) -> dict[str, Any]:
        if not profile or not profile.strip():
            raise UploadPostConfigurationError("profile is required")
        if audio_type not in self.ALLOWED_AUDIO_TYPES:
            raise UploadPostConfigurationError(
                "audio_type must be 'music' or 'original_sound'"
            )
        if query is not None and len(query) > 100:
            raise UploadPostConfigurationError("query must be at most 100 characters")
        return self._get(
            "uploadposts/instagram/audio",
            {"profile": profile.strip(), "audio_type": audio_type, "q": query},
        )

    def list_instagram_media(
        self, *, profile: str, limit: int = 25, cursor: str | None = None
    ) -> dict[str, Any]:
        if not profile or not profile.strip():
            raise UploadPostConfigurationError("profile is required")
        if not 1 <= limit <= 100:
            raise UploadPostConfigurationError("limit must be between 1 and 100")
        return self._get(
            "uploadposts/media",
            {
                "platform": "instagram",
                "user": profile.strip(),
                "limit": limit,
                "cursor": cursor,
            },
        )
