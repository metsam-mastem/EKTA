from __future__ import annotations

import io
import json
import urllib.error
from urllib.parse import urlparse, parse_qs

import pytest

from ekta_runtime.upload_post import (
    UploadPostClient,
    UploadPostConfigurationError,
    UploadPostProviderError,
    UploadPostTransportError,
)


class FakeResponse:
    def __init__(self, payload: dict):
        self.payload = payload

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self, size=-1):
        raw = json.dumps(self.payload).encode("utf-8")
        return raw if size < 0 else raw[:size]


def test_search_instagram_audio_returns_metadata_without_downloading_audio():
    calls = []

    def opener(request, timeout):
        calls.append((request, timeout))
        return FakeResponse({
            "success": True,
            "audio": [{
                "audio_id": "12345",
                "title": "Example track",
                "display_artist": "Example artist",
                "duration_in_ms": 180000,
                "audio_type": "music",
                "on_platform_audio_preview_link": "https://preview.example/audio",
            }],
        })

    client = UploadPostClient("test-api-key", opener=opener)
    result = client.search_instagram_audio(
        profile="default", audio_type="music", query="example"
    )

    assert result["audio"][0]["audio_id"] == "12345"
    assert result["audio"][0]["on_platform_audio_preview_link"].startswith("https://")
    assert len(calls) == 1
    request, timeout = calls[0]
    assert request.get_method() == "GET"
    assert request.get_header("Authorization") == "Apikey test-api-key"
    assert parse_qs(urlparse(request.full_url).query) == {
        "profile": ["default"],
        "audio_type": ["music"],
        "q": ["example"],
    }
    assert timeout > 0


def test_audio_type_is_restricted_to_documented_values():
    client = UploadPostClient("test-api-key", opener=lambda *_: None)

    with pytest.raises(UploadPostConfigurationError):
        client.search_instagram_audio(profile="default", audio_type="download")


def test_empty_api_key_is_rejected():
    with pytest.raises(UploadPostConfigurationError):
        UploadPostClient("")


def test_provider_http_errors_do_not_leak_request_headers():
    def opener(request, timeout):
        raise urllib.error.HTTPError(
            request.full_url, 403, "Forbidden", {}, io.BytesIO(b'{"error":"denied"}')
        )

    client = UploadPostClient("secret-value", opener=opener)

    with pytest.raises(UploadPostProviderError) as error:
        client.list_instagram_media(profile="default")

    assert "secret-value" not in str(error.value)


def test_provider_response_size_is_bounded():
    client = UploadPostClient(
        "test-api-key",
        opener=lambda *_: FakeResponse({"success": True, "payload": "x" * (5 * 1024 * 1024)}),
    )

    with pytest.raises(UploadPostTransportError, match="exceeds"):
        client.list_instagram_media(profile="default")
