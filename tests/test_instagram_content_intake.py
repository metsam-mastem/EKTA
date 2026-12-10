import json
from pathlib import Path

import pytest

from instagram_content_intake import IntakeError, create_intake_record, normalize_instagram_url


@pytest.mark.parametrize(
    ("url", "expected_type", "expected_id"),
    [
        ("https://www.instagram.com/p/AbC_123/", "post", "AbC_123"),
        ("instagram.com/reel/XYZ-987?igsh=tracking", "reel", "XYZ-987"),
        ("https://www.instagram.com/tv/TV123/", "post", "TV123"),
        ("https://www.instagram.com/stories/example/12345/", "story", "example"),
        ("https://www.instagram.com/example.user/", "profile", "example.user"),
    ],
)
def test_normalizes_supported_urls(url, expected_type, expected_id):
    canonical, content_type, identifier = normalize_instagram_url(url)
    assert canonical.startswith("https://www.instagram.com/")
    assert content_type == expected_type
    assert identifier == expected_id
    assert "?" not in canonical


@pytest.mark.parametrize(
    "url",
    [
        "",
        "http://www.instagram.com/p/abc/",
        "https://instagram.com.evil.example/p/abc/",
        "https://user:pass@instagram.com/p/abc/",
        "https://instagram.com:8443/p/abc/",
        "https://example.com/p/abc/",
        "https://www.instagram.com/",
    ],
)
def test_rejects_unsafe_or_unsupported_urls(url):
    with pytest.raises(IntakeError):
        normalize_instagram_url(url)


def test_intake_creates_local_manifest_without_network(tmp_path: Path):
    record = create_intake_record("instagram.com/p/abc123/", tmp_path)
    record_path = tmp_path / "instagram" / record["record_id"] / "record.json"
    assert record_path.is_file()
    stored = json.loads(record_path.read_text(encoding="utf-8"))
    assert stored["record_id"] == record["record_id"]
    assert stored["acquisition_status"] == "NOT_RUN"
    assert stored["media_status"] == "NOT_PRESENT"
    assert stored["rights_review"] == "REQUIRED"


def test_repeated_intake_is_idempotent(tmp_path: Path):
    first = create_intake_record("instagram.com/p/abc123/?utm_source=test", tmp_path)
    second = create_intake_record("https://www.instagram.com/p/abc123/", tmp_path)
    assert first["record_id"] == second["record_id"]
    assert len(list((tmp_path / "instagram").iterdir())) == 1

def test_intake_manifest_matches_schema(tmp_path: Path):
    from jsonschema import Draft202012Validator

    schema_path = Path("projects/instagram-content-intelligence/schemas/intake-record.schema.json")
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    record = create_intake_record("instagram.com/reel/schema123/", tmp_path)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(record)
