#!/usr/bin/env python3
"""Manifest-driven, bounded and resumable HTTP(S) resource acquisition for EKTA."""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path, PurePosixPath
from typing import Any

DEFAULT_MANIFEST = Path(__file__).resolve().parents[1] / "integrations" / "internet-resource-acquisition" / "registry" / "resource-manifest.json"
ID_PATTERN = re.compile(r"[a-z0-9][a-z0-9-]{0,62}")
SHA256_PATTERN = re.compile(r"[a-f0-9]{64}")


def _safe_destination(value: Any) -> str:
    if not isinstance(value, str) or not value:
        raise ValueError("destination must be a non-empty relative path")
    if "\\" in value or "\x00" in value or ":" in value:
        raise ValueError(f"unsafe destination path: {value!r}")
    path = PurePosixPath(value)
    if path.is_absolute() or any(part in {"", ".", ".."} for part in path.parts):
        raise ValueError(f"unsafe destination path: {value!r}")
    return path.as_posix()


def load_manifest(path: Path = DEFAULT_MANIFEST) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema_version") != "1.0.0" or not isinstance(data.get("resources"), list):
        raise ValueError("unsupported or malformed resource manifest")
    seen: set[str] = set()
    for item in data["resources"]:
        if not isinstance(item, dict):
            raise ValueError("each resource must be an object")
        resource_id = item.get("id")
        if not isinstance(resource_id, str) or not ID_PATTERN.fullmatch(resource_id):
            raise ValueError(f"invalid resource id: {resource_id!r}")
        if resource_id in seen:
            raise ValueError(f"duplicate resource id: {resource_id}")
        seen.add(resource_id)
        parsed = urllib.parse.urlsplit(str(item.get("url", "")))
        if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
            raise ValueError(f"resource {resource_id} must use a credential-free HTTPS URL")
        hosts = item.get("allowed_hosts")
        if not isinstance(hosts, list) or not hosts or parsed.hostname.lower() not in {str(h).lower() for h in hosts}:
            raise ValueError(f"resource {resource_id} host is not in the explicit allowlist")
        item["destination"] = _safe_destination(item.get("destination"))
        limit = item.get("max_bytes")
        if not isinstance(limit, int) or isinstance(limit, bool) or limit < 1:
            raise ValueError(f"resource {resource_id} max_bytes must be a positive integer")
        digest = item.get("sha256")
        if digest is not None and (not isinstance(digest, str) or not SHA256_PATTERN.fullmatch(digest)):
            raise ValueError(f"resource {resource_id} has invalid sha256")
        priority = item.get("priority", 100)
        if not isinstance(priority, int) or isinstance(priority, bool):
            raise ValueError(f"resource {resource_id} priority must be an integer")
    return data


def build_plan(manifest: dict[str, Any]) -> list[dict[str, Any]]:
    return sorted(
        (
            {
                "id": item["id"],
                "name": item.get("name", item["id"]),
                "url": item["url"],
                "destination": item["destination"],
                "max_bytes": item["max_bytes"],
                "priority": item.get("priority", 100),
                "status": "PLANNED",
            }
            for item in manifest["resources"]
        ),
        key=lambda item: (item["priority"], item["id"]),
    )


def _digest(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


class _AllowlistedRedirect(urllib.request.HTTPRedirectHandler):
    def __init__(self, allowed_hosts: set[str]):
        self.allowed_hosts = allowed_hosts

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        parsed = urllib.parse.urlsplit(newurl)
        if parsed.scheme != "https" or not parsed.hostname or parsed.hostname.lower() not in self.allowed_hosts:
            raise urllib.error.HTTPError(newurl, code, "redirect target is outside HTTPS host allowlist", headers, fp)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def download_one(item: dict[str, Any], output_root: Path, timeout: int = 30, rate_limit_bps: int = 0) -> dict[str, Any]:
    root = output_root.resolve()
    root.mkdir(parents=True, exist_ok=True)
    destination = PurePosixPath(item["destination"])
    parent = root
    for component in destination.parts[:-1]:
        parent = parent / component
        if parent.exists() and parent.is_symlink():
            raise ValueError("destination parent must not be a symlink")
        parent.mkdir(exist_ok=True)
    target = parent / destination.parts[-1]
    if target.is_symlink():
        raise ValueError("destination must not be a symlink")
    if not target.resolve().is_relative_to(root):
        raise ValueError("destination resolves outside output directory")
    expected = item.get("sha256")
    if target.exists():
        if expected and _digest(target) == expected:
            return {"id": item["id"], "status": "CACHED", "bytes": target.stat().st_size, "sha256": expected}
        return {"id": item["id"], "status": "BLOCKED", "reason": "destination_exists_refusing_overwrite"}

    partial = target.with_name(target.name + ".part")
    metadata = target.with_name(target.name + ".part.json")
    saved = {}
    if metadata.exists():
        try:
            saved = json.loads(metadata.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            saved = {}
    if saved.get("url") != item["url"]:
        partial.unlink(missing_ok=True)
        metadata.unlink(missing_ok=True)
        saved = {}
    offset = partial.stat().st_size if partial.exists() else 0
    if offset and not (saved.get("etag") or saved.get("last_modified")):
        partial.unlink(missing_ok=True)
        metadata.unlink(missing_ok=True)
        offset = 0
        saved = {}
    headers = {"User-Agent": "EKTA-IRAOE/0.1.0", "Accept-Encoding": "identity"}
    if offset:
        headers["Range"] = f"bytes={offset}-"
        headers["If-Range"] = saved.get("etag") or saved["last_modified"]
    hosts = {str(host).lower() for host in item["allowed_hosts"]}
    opener = urllib.request.build_opener(_AllowlistedRedirect(hosts))
    request = urllib.request.Request(item["url"], headers=headers)
    started = time.monotonic()
    try:
        with opener.open(request, timeout=timeout) as response:
            final = urllib.parse.urlsplit(response.geturl())
            if final.scheme != "https" or not final.hostname or final.hostname.lower() not in hosts:
                raise ValueError("final response URL is outside HTTPS host allowlist")
            append = offset > 0 and response.status == 206
            if response.status == 206 and not append:
                raise ValueError("server returned partial content without a valid resume request")
            if append:
                content_range = response.headers.get("Content-Range", "")
                match = re.fullmatch(r"bytes (\d+)-(\d+)/(\d+|\*)", content_range)
                if not match or int(match.group(1)) != offset:
                    raise ValueError("server returned an invalid Content-Range for resume")
            if not append:
                offset = 0
            etag = response.headers.get("ETag")
            last_modified = response.headers.get("Last-Modified")
            metadata.write_text(json.dumps({"url": item["url"], "etag": etag, "last_modified": last_modified}), encoding="utf-8")
            mode = "ab" if append else "wb"
            received = offset
            with partial.open(mode) as stream:
                while True:
                    chunk = response.read(64 * 1024)
                    if not chunk:
                        break
                    received += len(chunk)
                    if received > item["max_bytes"]:
                        raise ValueError("resource exceeded max_bytes limit")
                    stream.write(chunk)
                    stream.flush()
                    if rate_limit_bps > 0:
                        expected_elapsed = max(0.0, (received - offset) / rate_limit_bps)
                        time.sleep(max(0.0, expected_elapsed - (time.monotonic() - started)))
    except (OSError, urllib.error.URLError, TimeoutError, ValueError) as exc:
        return {"id": item["id"], "status": "FAIL", "reason": str(exc)[:500], "partial_bytes": partial.stat().st_size if partial.exists() else 0}

    actual = _digest(partial)
    if expected and actual != expected:
        return {"id": item["id"], "status": "FAIL", "reason": "sha256_mismatch", "actual_sha256": actual, "partial_bytes": partial.stat().st_size}
    partial.replace(target)
    metadata.unlink(missing_ok=True)
    return {"id": item["id"], "status": "PASS", "bytes": target.stat().st_size, "sha256": actual}


def run_acquisition(manifest: dict[str, Any], output_root: Path, rate_limit_bps: int = 0) -> dict[str, Any]:
    results = [download_one(item, output_root, rate_limit_bps=rate_limit_bps) for item in build_plan(manifest)]
    summary = {status.lower(): sum(result["status"] == status for result in results) for status in ("PASS", "CACHED", "BLOCKED", "FAIL")}
    return {
        "schema_version": "1.0.0",
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "engine": "EKTA-IRAOE/0.1.0",
        "policy": "HTTPS only; explicit host allowlist; bounded bytes; no overwrite; SHA-256 verification when provided; no downloaded code execution",
        "summary": summary,
        "results": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--plan", action="store_true", help="Validate and print the plan without network access")
    parser.add_argument("--download", action="store_true", help="Acquire resources listed in the manifest")
    parser.add_argument("--output-dir", type=Path, default=Path("build/internet-resource-acquisition"))
    parser.add_argument("--rate-limit-bps", type=int, default=0, help="Maximum aggregate bytes per second; 0 means unlimited")
    args = parser.parse_args()
    if args.rate_limit_bps < 0:
        parser.error("--rate-limit-bps must be >= 0")
    try:
        manifest = load_manifest(args.manifest)
        if args.download:
            report = run_acquisition(manifest, args.output_dir, args.rate_limit_bps)
            args.output_dir.mkdir(parents=True, exist_ok=True)
            (args.output_dir / "acquisition-report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
            print(json.dumps(report["summary"], indent=2))
            return 1 if report["summary"]["fail"] else 0
        print(json.dumps(build_plan(manifest), indent=2))
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"acquisition error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
