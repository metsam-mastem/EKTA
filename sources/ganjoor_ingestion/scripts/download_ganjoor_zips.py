#!/usr/bin/env python3
"""Download every public repository in the Ganjoor organization as verified ZIP archives."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
import os
from pathlib import Path
import time
import zipfile
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen
from datetime import datetime, timezone

ORG = "ganjoor"
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "ganjoor_direct_zips"
MANIFEST = OUT / "download_manifest.json"
EXTRA_REPOS = ("srazi/Saaghar",)
USER_AGENT = "EKTA-Ganjoor-Source-Acquisition/1.2"
CHUNK_SIZE = 1024 * 1024
DEFAULT_RETRIES = 4


def request_json(url: str, retries: int = DEFAULT_RETRIES) -> object:
    last_error = None
    for attempt in range(retries):
        request = Request(url, headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        })
        try:
            with urlopen(request, timeout=60) as response:
                return json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            last_error = exc
            if exc.code not in (403, 429, 500, 502, 503, 504):
                raise
            delay = exc.headers.get("Retry-After")
            time.sleep(min(float(delay), 120) if delay else min(2 ** attempt, 30))
        except (URLError, TimeoutError, OSError) as exc:
            last_error = exc
            time.sleep(min(2 ** attempt, 30))
    raise RuntimeError(f"GITHUB_API_RETRIES_EXHAUSTED: {url}: {last_error}")


def repository_metadata(item: dict) -> dict:
    license_info = item.get("license") or {}
    return {
        "repository_id": item.get("id"),
        "full_name": item["full_name"],
        "name": item["name"],
        "default_branch": item.get("default_branch") or "master",
        "html_url": item.get("html_url"),
        "clone_url": item.get("clone_url"),
        "description": item.get("description") or "",
        "language": item.get("language") or "",
        "license_spdx": license_info.get("spdx_id"),
        "license_name": license_info.get("name"),
        "archived": bool(item.get("archived", False)),
        "size_kb": item.get("size"),
        "pushed_at": item.get("pushed_at"),
        "updated_at": item.get("updated_at"),
    }


def list_org_repositories() -> list[dict]:
    repositories: list[dict] = []
    page = 1
    while True:
        batch = request_json(
            f"https://api.github.com/orgs/{ORG}/repos?type=public&per_page=100&page={page}"
        )
        if not isinstance(batch, list):
            raise RuntimeError(f"INVALID_GITHUB_REPOSITORY_PAGE: {page}")
        if not batch:
            break
        repositories.extend(repository_metadata(item) for item in batch)
        if len(batch) < 100:
            break
        page += 1
    unique = {item["full_name"].lower(): item for item in repositories}
    return sorted(unique.values(), key=lambda item: item["full_name"].casefold())


def get_extra_repository(full_name: str) -> dict:
    item = request_json(f"https://api.github.com/repos/{full_name}")
    if not isinstance(item, dict) or item.get("full_name", "").lower() != full_name.lower():
        raise RuntimeError(f"INVALID_EXTRA_REPOSITORY_METADATA: {full_name}")
    return repository_metadata(item)


def sha256_file(path: Path) -> tuple[str, int]:
    digest, size = hashlib.sha256(), 0
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(CHUNK_SIZE), b""):
            digest.update(chunk)
            size += len(chunk)
    return digest.hexdigest(), size


def download_archive(item: dict, retries: int) -> dict:
    full_name = item["full_name"]
    branch = item["default_branch"]
    encoded_branch = quote(branch, safe="/")
    url = f"https://codeload.github.com/{full_name}/zip/refs/heads/{encoded_branch}"
    destination = OUT / f"{full_name.replace('/', '__')}__{branch.replace('/', '__')}.zip"
    partial = destination.with_suffix(destination.suffix + ".part")

    if destination.is_file() and destination.stat().st_size > 0:
        # Never treat an arbitrary non-empty file as a verified ZIP archive.
        if zipfile.is_zipfile(destination):
            digest, size = sha256_file(destination)
            return {
                **item, "zip_url": url, "zip_file": str(destination),
                "size_bytes": size, "sha256": digest, "status": "verified_existing",
            }
        # Preserve the invalid prior file for diagnosis; successful download
        # atomically replaces it only after the new archive is fully received.

    last_error = None
    for attempt in range(retries):
        try:
            request = Request(url, headers={"User-Agent": USER_AGENT})
            digest, size = hashlib.sha256(), 0
            with urlopen(request, timeout=180) as response, partial.open("wb") as output:
                final_url = response.geturl()
                if not final_url.startswith("https://"):
                    raise RuntimeError("UNSAFE_ARCHIVE_REDIRECT")
                while True:
                    chunk = response.read(CHUNK_SIZE)
                    if not chunk:
                        break
                    output.write(chunk)
                    digest.update(chunk)
                    size += len(chunk)
                output.flush()
                os.fsync(output.fileno())
            if size == 0:
                raise RuntimeError("EMPTY_ARCHIVE")
            os.replace(partial, destination)
            return {
                **item, "zip_url": url, "zip_file": str(destination),
                "size_bytes": size, "sha256": digest.hexdigest(), "status": "downloaded",
            }
        except (HTTPError, URLError, TimeoutError, OSError, RuntimeError) as exc:
            last_error = str(exc)
            partial.unlink(missing_ok=True)
            if attempt + 1 < retries:
                time.sleep(min(2 ** attempt, 30))

    return {
        **item, "zip_url": url, "zip_file": str(destination),
        "status": "failed", "error": last_error or "UNKNOWN_DOWNLOAD_ERROR",
    }


def atomic_write_json(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--retries", type=int, default=DEFAULT_RETRIES)
    parser.add_argument("--skip-archived", action="store_true")
    args = parser.parse_args(argv)
    if not 1 <= args.workers <= 8:
        parser.error("--workers must be between 1 and 8")
    if not 1 <= args.retries <= 10:
        parser.error("--retries must be between 1 and 10")

    OUT.mkdir(parents=True, exist_ok=True)
    repositories = list_org_repositories()
    known = {item["full_name"].lower() for item in repositories}
    for full_name in EXTRA_REPOS:
        if full_name.lower() not in known:
            try:
                repositories.append(get_extra_repository(full_name))
            except Exception as exc:
                repositories.append({
                    "full_name": full_name, "name": full_name.split("/")[-1],
                    "default_branch": "", "status": "metadata_failed", "error": str(exc),
                })

    if args.skip_archived:
        repositories = [item for item in repositories if not item.get("archived")]
    repositories.sort(key=lambda item: item["full_name"].casefold())
    results: list[dict] = [
        item for item in repositories if item.get("status") == "metadata_failed"
    ]
    eligible = [item for item in repositories if item.get("default_branch")]
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = {
            executor.submit(download_archive, item, args.retries): item["full_name"]
            for item in eligible
        }
        for index, future in enumerate(as_completed(futures), 1):
            result = future.result()
            results.append(result)
            print(f"[{index}/{len(futures)}] {result['full_name']}: {result['status']}", flush=True)

    results.sort(key=lambda item: item["full_name"].casefold())
    summary = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "organization": ORG,
        "repositories_discovered": len(repositories),
        "archives_downloaded": sum(x.get("status") in ("downloaded", "verified_existing") for x in results),
        "archives_failed": sum(x.get("status") == "failed" for x in results),
        "archives": results,
    }
    atomic_write_json(MANIFEST, summary)
    print(json.dumps({key: value for key, value in summary.items() if key != "archives"},
                     ensure_ascii=False, indent=2))
    return 1 if summary["archives_failed"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
