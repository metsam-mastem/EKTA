from __future__ import annotations

import io
import json
import math
import urllib.error
from urllib.parse import urlparse, parse_qs

import pytest

from ekta_runtime.upload_post import (
    UploadPostClient, UploadPostConfigurationError,
    UploadPostProviderError, UploadPostTransportError,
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
        return FakeResponse({"success": True, "audio": [{
            "audio_id": "12345", "title": "Example track",
            "display_artist": "Example artist", "duration_in_ms": 180000,
            "audio_type": "music",
            "on_platform_audio_preview_link": "https://preview.example/audio",
        }]})

    client = UploadPostClient("test-api-key", opener=opener)
    result = client.search_instagram_audio(profile="default", query="example")
    assert result["audio"][0]["audio_id"] == "12345"
    assert result["audio"][0]["on_platform_audio_preview_link"].startswith("https://")
    request, timeout = calls[0]
    assert request.get_method() == "GET"
    assert request.get_header("Authorization") == "Apikey test-api-key"
    assert parse_qs(urlparse(request.full_url).query) == {
        "profile": ["default"], "audio_type": ["music"], "q": ["example"]
    }
    assert timeout > 0


@pytest.mark.parametrize("profile", ["", "  ", None, 123])
def test_profile_must_be_non_empty_string(profile):
    client = UploadPostClient("key", opener=lambda *_: None)
    with pytest.raises(UploadPostConfigurationError):
        client.list_instagram_media(profile=profile)


@pytest.mark.parametrize("audio_type", ["download", None, 1])
def test_audio_type_is_restricted(audio_type):
    client = UploadPostClient("key", opener=lambda *_: None)
    with pytest.raises(UploadPostConfigurationError):
        client.search_instagram_audio(profile="default", audio_type=audio_type)


@pytest.mark.parametrize("query", [123, ["track"], "x" * 101])
def test_audio_query_is_bounded_string(query):
    client = UploadPostClient("key", opener=lambda *_: None)
    with pytest.raises(UploadPostConfigurationError):
        client.search_instagram_audio(profile="default", query=query)


def test_empty_api_key_is_rejected():
    with pytest.raises(UploadPostConfigurationError):
        UploadPostClient("")


@pytest.mark.parametrize("timeout", [0, -1, 61, math.inf, math.nan, True, "20"])
def test_timeout_must_be_finite_numeric_and_bounded(timeout):
    with pytest.raises(UploadPostConfigurationError):
        UploadPostClient("key", timeout_seconds=timeout)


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
        "key", opener=lambda *_: FakeResponse(
            {"success": True, "payload": "x" * (5 * 1024 * 1024)}
        )
    )
    with pytest.raises(UploadPostTransportError, match="exceeds"):
        client.list_instagram_media(profile="default")


@pytest.mark.parametrize("limit", [0, 101, True, 1.5, "25"])
def test_media_limit_must_be_bounded_integer(limit):
    client = UploadPostClient("key", opener=lambda *_: None)
    with pytest.raises(UploadPostConfigurationError):
        client.list_instagram_media(profile="default", limit=limit)


def test_media_cursor_must_be_string():
    client = UploadPostClient("key", opener=lambda *_: None)
    with pytest.raises(UploadPostConfigurationError):
        client.list_instagram_media(profile="default", cursor=123)


def test_media_cursor_length_is_bounded():
    client = UploadPostClient("key", opener=lambda *_: None)
    with pytest.raises(UploadPostConfigurationError):
        client.list_instagram_media(
            profile="default", cursor="x" * (UploadPostClient.MAX_CURSOR_LENGTH + 1)
        )
