from __future__ import annotations

import json
from pathlib import Path

import pytest

from ekta_runtime.instagram_acquisition import (
    AcquisitionConfig,
    AcquisitionError,
    acquire_instagram_media,
)
from instagram_content_intake import create_intake_record


def make_record(tmp_path: Path, url: str = "https://www.instagram.com/reel/demo123/") -> Path:
    record = create_intake_record(url, tmp_path / "archive")
    return tmp_path / "archive" / "instagram" / record["record_id"] / "record.json"


class FakeRunner:
    def __init__(self, files: dict[str, bytes] | None = None, returncode: int = 0):
        self.files = files if files is not None else {"demo.mp4": b"fake-video-content"}
        self.returncode = returncode
        self.calls = []

    def __call__(self, args, **kwargs):
        self.calls.append((args, kwargs))
        output_dir = Path(args[args.index("--paths") + 1]) if "--paths" in args else Path(args[args.index("--directory") + 1])
        output_dir.mkdir(parents=True, exist_ok=True)
        for name, payload in self.files.items():
            (output_dir / name).write_bytes(payload)
        return type("Completed", (), {"returncode": self.returncode, "stdout": "", "stderr": "extractor failed"})()


def test_download_requires_two_explicit_approvals_before_network(tmp_path: Path):
    record_path = make_record(tmp_path)
    runner = FakeRunner()
    with pytest.raises(AcquisitionError, match="RIGHTS_APPROVAL_REQUIRED"):
        acquire_instagram_media(record_path, runner=runner, executable_resolver=lambda _: "/bin/fake")
    assert runner.calls == []


def test_download_requires_unofficial_extractor_opt_in(tmp_path: Path):
    record_path = make_record(tmp_path)
    runner = FakeRunner()
    with pytest.raises(AcquisitionError, match="EXTRACTOR_OPT_IN_REQUIRED"):
        acquire_instagram_media(
            record_path,
            rights_approved=True,
            runner=runner,
            executable_resolver=lambda _: "/bin/fake",
        )
    assert runner.calls == []


def test_reel_uses_ytdlp_and_writes_hashed_asset_manifest(tmp_path: Path):
    record_path = make_record(tmp_path)
    runner = FakeRunner({"demo.mp4": b"video-bytes"})
    result = acquire_instagram_media(
        record_path,
        rights_approved=True,
        allow_unofficial_extractor=True,
        runner=runner,
        executable_resolver=lambda _: "/usr/bin/yt-dlp",
    )
    record = json.loads(record_path.read_text(encoding="utf-8"))
    assert result["status"] == "PASS"
    assert result["adapter"] == "yt-dlp"
    assert record["acquisition_status"] == "PASS"
    assert record["media_status"] == "PRESENT"
    assert record["rights_review"] == "APPROVED_FOR_PERSONAL_ANALYSIS"
    assert len(record["assets"]) == 1
    assert len(record["assets"][0]["sha256"]) == 64
    assert (record_path.parent / record["assets"][0]["relative_path"]).is_file()
    args, kwargs = runner.calls[0]
    assert args[0] == "/usr/bin/yt-dlp"
    assert "--ignore-config" in args
    assert "--no-cache-dir" in args
    assert kwargs["shell"] is False
    assert kwargs["timeout"] > 0
    assert not any(item in {"--cookies", "--cookies-from-browser", "--proxy"} for item in args)
    from jsonschema import Draft202012Validator

    acquisition_schema = json.loads(Path("projects/instagram-content-intelligence/schemas/acquisition-result.schema.json").read_text(encoding="utf-8"))
    intake_schema = json.loads(Path("projects/instagram-content-intelligence/schemas/intake-record.schema.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(acquisition_schema)
    Draft202012Validator(acquisition_schema).validate(json.loads((record_path.parent / "acquisition.json").read_text(encoding="utf-8")))
    Draft202012Validator(intake_schema).validate(json.loads(record_path.read_text(encoding="utf-8")))


def test_post_uses_gallery_dl(tmp_path: Path):
    record_path = make_record(tmp_path, "https://www.instagram.com/p/demo123/")
    runner = FakeRunner({"001.jpg": b"image-bytes"})
    result = acquire_instagram_media(
        record_path,
        rights_approved=True,
        allow_unofficial_extractor=True,
        runner=runner,
        executable_resolver=lambda _: "/usr/bin/gallery-dl",
    )
    assert result["adapter"] == "gallery-dl"
    assert "--config-ignore" in runner.calls[0][0]


def test_profile_and_story_are_not_bulk_download_targets(tmp_path: Path):
    for index, url in enumerate((
        "https://www.instagram.com/example.user/",
        "https://www.instagram.com/stories/example.user/12345/",
    )):
        record_path = make_record(tmp_path / str(index), url)
        runner = FakeRunner()
        with pytest.raises(AcquisitionError, match="UNSUPPORTED_CONTENT_TYPE"):
            acquire_instagram_media(
                record_path,
                rights_approved=True,
                allow_unofficial_extractor=True,
                runner=runner,
                executable_resolver=lambda _: "/bin/fake",
            )
        assert runner.calls == []


def test_missing_executable_is_blocked_without_network(tmp_path: Path):
    record_path = make_record(tmp_path)
    with pytest.raises(AcquisitionError, match="ADAPTER_UNAVAILABLE"):
        acquire_instagram_media(
            record_path,
            rights_approved=True,
            allow_unofficial_extractor=True,
            runner=FakeRunner(),
            executable_resolver=lambda _: None,
        )


def test_extractor_failure_does_not_claim_media_present(tmp_path: Path):
    record_path = make_record(tmp_path)
    runner = FakeRunner(returncode=1)
    with pytest.raises(AcquisitionError, match="EXTRACTION_FAILED"):
        acquire_instagram_media(
            record_path,
            rights_approved=True,
            allow_unofficial_extractor=True,
            runner=runner,
            executable_resolver=lambda _: "/usr/bin/yt-dlp",
        )
    record = json.loads(record_path.read_text(encoding="utf-8"))
    assert record["acquisition_status"] == "FAIL"
    assert record["media_status"] == "NOT_PRESENT"
    assert not (record_path.parent / "assets").exists()


def test_file_quota_is_enforced(tmp_path: Path):
    record_path = make_record(tmp_path)
    runner = FakeRunner({"one.mp4": b"123456", "two.mp4": b"123456"})
    with pytest.raises(AcquisitionError, match="FILE_QUOTA_EXCEEDED"):
        acquire_instagram_media(
            record_path,
            rights_approved=True,
            allow_unofficial_extractor=True,
            runner=runner,
            executable_resolver=lambda _: "/usr/bin/yt-dlp",
            config=AcquisitionConfig(max_files=1, max_total_bytes=100),
        )


def test_byte_quota_is_enforced(tmp_path: Path):
    record_path = make_record(tmp_path)
    runner = FakeRunner({"demo.mp4": b"123456"})
    with pytest.raises(AcquisitionError, match="BYTE_QUOTA_EXCEEDED"):
        acquire_instagram_media(
            record_path,
            rights_approved=True,
            allow_unofficial_extractor=True,
            runner=runner,
            executable_resolver=lambda _: "/usr/bin/yt-dlp",
            config=AcquisitionConfig(max_files=5, max_total_bytes=5),
        )


def test_unexpected_files_are_rejected(tmp_path: Path):
    record_path = make_record(tmp_path)

    def runner(args, **kwargs):
        output_dir = Path(args[args.index("--paths") + 1])
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "payload.txt").write_text("not media", encoding="utf-8")
        return type("Completed", (), {"returncode": 0, "stdout": "", "stderr": ""})()

    with pytest.raises(AcquisitionError, match="UNSUPPORTED_MEDIA_FILE"):
        acquire_instagram_media(
            record_path,
            rights_approved=True,
            allow_unofficial_extractor=True,
            runner=runner,
            executable_resolver=lambda _: "/usr/bin/yt-dlp",
        )


def test_symlinks_are_rejected(tmp_path: Path):
    record_path = make_record(tmp_path)

    def runner(args, **kwargs):
        output_dir = Path(args[args.index("--paths") + 1])
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir.parent / "outside.mp4"
        target.write_bytes(b"outside")
        (output_dir / "linked.mp4").symlink_to(target)
        return type("Completed", (), {"returncode": 0, "stdout": "", "stderr": ""})()

    with pytest.raises(AcquisitionError, match="UNSAFE_ASSET_PATH"):
        acquire_instagram_media(
            record_path,
            rights_approved=True,
            allow_unofficial_extractor=True,
            runner=runner,
            executable_resolver=lambda _: "/usr/bin/yt-dlp",
        )


def test_command_is_passed_as_argument_vector_not_shell(tmp_path: Path):
    record_path = make_record(tmp_path)
    runner = FakeRunner()
    acquire_instagram_media(
        record_path,
        rights_approved=True,
        allow_unofficial_extractor=True,
        runner=runner,
        executable_resolver=lambda _: "/usr/bin/yt-dlp",
    )
    args, kwargs = runner.calls[0]
    assert isinstance(args, list)
    assert kwargs["shell"] is False
    assert not any(item in {"--cookies", "--cookies-from-browser", "--proxy"} for item in args)
