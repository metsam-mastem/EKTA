#!/usr/bin/env python3
"""Acquire allowlisted docs and pinned release artifacts; never extract or execute."""
from __future__ import annotations
import argparse, hashlib, json, os, re, sys, tempfile, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ID_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{1,79}$")
SHA_RE = re.compile(r"^[0-9a-f]{64}$")
USER_AGENT = "EKTA-Polyglot-Acquirer/0.1.0 (+https://github.com/metsam-mastem/EKTA)"


class AcquisitionError(RuntimeError):
    pass


def validate_url(url: str, allowed_hosts: set[str]) -> urllib.parse.SplitResult:
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise AcquisitionError("URL must be HTTPS without credentials, query, or fragment")
    host = parsed.hostname.lower().rstrip(".")
    if host not in allowed_hosts:
        raise AcquisitionError(f"host is not allowlisted: {host}")
    return parsed


class SafeRedirectHandler(urllib.request.HTTPRedirectHandler):
    def __init__(self, allowed_hosts: set[str]):
        super().__init__()
        self.allowed_hosts = allowed_hosts

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        validate_url(newurl, self.allowed_hosts)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_catalog(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema_version") != "1.0.0" or not isinstance(data.get("artifacts"), list):
        raise AcquisitionError("unsupported or malformed catalog")
    hosts = data.get("allowed_hosts")
    if not isinstance(hosts, list) or not hosts or any(not isinstance(x, str) for x in hosts):
        raise AcquisitionError("catalog allowed_hosts must be a non-empty string list")
    seen: set[str] = set()
    for item in data["artifacts"]:
        artifact_id = item.get("id")
        if not isinstance(artifact_id, str) or not ID_RE.fullmatch(artifact_id) or artifact_id in seen:
            raise AcquisitionError(f"invalid or duplicate artifact id: {artifact_id!r}")
        seen.add(artifact_id)
        if item.get("kind") not in {"documentation", "release"}:
            raise AcquisitionError(f"unsupported artifact kind for {artifact_id}")
        validate_url(item.get("url", ""), set(hosts))
        if item["kind"] == "release":
            if not isinstance(item.get("sha256"), str) or not SHA_RE.fullmatch(item["sha256"]):
                raise AcquisitionError(f"release artifact {artifact_id} requires a pinned SHA-256")
            if not item.get("revision") or not item.get("license") or item["license"] == "UNKNOWN":
                raise AcquisitionError(f"release artifact {artifact_id} requires immutable revision and reviewed license identifier")
    return data


def safe_destination(root: Path, artifact_id: str) -> Path:
    if root.is_symlink():
        raise AcquisitionError("output root must not be a symlink")
    root.mkdir(parents=True, exist_ok=True)
    target_dir = root / "artifacts"
    target_dir.mkdir(exist_ok=True)
    if target_dir.is_symlink():
        raise AcquisitionError("artifact directory must not be a symlink")
    return target_dir / f"{artifact_id}.bin"


def download(item: dict[str, Any], root: Path, hosts: set[str], max_bytes: int, timeout: int) -> dict[str, Any]:
    validate_url(item["url"], hosts)
    target = safe_destination(root, item["id"])
    if target.exists():
        if target.is_symlink() or not target.is_file():
            raise AcquisitionError(f"unsafe existing target: {target}")
        digest = sha256_file(target)
        if item.get("sha256") and digest != item["sha256"]:
            raise AcquisitionError(f"existing artifact hash mismatch: {item['id']}")
        return {"id": item["id"], "status": "ALREADY_PRESENT", "sha256": digest, "size_bytes": target.stat().st_size}
    request = urllib.request.Request(item["url"], headers={"User-Agent": USER_AGENT, "Accept": "text/html,application/xhtml+xml,application/octet-stream,*/*"})
    opener = urllib.request.build_opener(SafeRedirectHandler(hosts))
    fd, temporary_name = tempfile.mkstemp(prefix=f".{item['id']}.", suffix=".part", dir=target.parent)
    temporary = Path(temporary_name)
    digest, total = hashlib.sha256(), 0
    try:
        with os.fdopen(fd, "wb") as output:
            with opener.open(request, timeout=timeout) as response:
                final = validate_url(response.geturl(), hosts)
                content_length = response.headers.get("Content-Length")
                if content_length and int(content_length) > max_bytes:
                    raise AcquisitionError(f"artifact exceeds byte limit: {item['id']}")
                while True:
                    chunk = response.read(1024 * 1024)
                    if not chunk:
                        break
                    total += len(chunk)
                    if total > max_bytes:
                        raise AcquisitionError(f"artifact exceeds byte limit: {item['id']}")
                    digest.update(chunk)
                    output.write(chunk)
            output.flush()
            os.fsync(output.fileno())
        actual, expected = digest.hexdigest(), item.get("sha256")
        if expected and actual != expected:
            raise AcquisitionError(f"SHA-256 mismatch for {item['id']}: expected {expected}, got {actual}")
        os.replace(temporary, target)
        return {"id": item["id"], "status": "DOWNLOADED", "sha256": actual, "size_bytes": total, "final_host": final.hostname}
    except Exception:
        temporary.unlink(missing_ok=True)
        raise


def acquire(catalog: dict[str, Any], output: Path, profile: str, max_total: int, max_artifact: int, timeout: int) -> dict[str, Any]:
    hosts = {host.lower().rstrip(".") for host in catalog["allowed_hosts"]}
    selected = [x for x in catalog["artifacts"] if profile == "all" or x.get("profile") == profile]
    if not selected:
        raise AcquisitionError(f"no catalog entries for profile: {profile}")
    results, total = [], 0
    for item in selected:
        remaining = max_total - total
        if remaining <= 0:
            results.append({"id": item["id"], "status": "BLOCKED", "reason": "total_budget_exhausted"})
            continue
        try:
            result = download(item, output, hosts, min(max_artifact, remaining), timeout)
            total += int(result.get("size_bytes", 0)) if result["status"] == "DOWNLOADED" else 0
            result.update({"kind": item["kind"], "url": item["url"], "license": item.get("license", "DOCUMENTATION_TERMS")})
            results.append(result)
        except (AcquisitionError, urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
            results.append({"id": item["id"], "status": "FAILED", "error": str(exc)[:500]})
    report = {
        "schema_version": "1.0.0", "project": "EKTA Polyglot Engineering", "profile": profile,
        "created_utc": datetime.now(timezone.utc).isoformat(), "downloaded_bytes": total,
        "limits": {"max_total_bytes": max_total, "max_artifact_bytes": max_artifact, "timeout_seconds": timeout},
        "results": results,
        "policy": ["Documentation snapshots are integrity-hashed locally; this is not an upstream signature.",
                   "Release artifacts require immutable revision, reviewed license and exact SHA-256.",
                   "No archive is extracted, installed, imported or executed.", "No files are committed to Git by this tool."]
    }
    output.mkdir(parents=True, exist_ok=True)
    (output / "acquisition-manifest.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8")
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=Path(__file__).resolve().parents[1] / "catalog" / "sources.json")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--profile", choices=("docs", "releases", "all"), default="docs")
    parser.add_argument("--max-total-mb", type=int, default=100)
    parser.add_argument("--max-artifact-mb", type=int, default=15)
    parser.add_argument("--timeout", type=int, default=30)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    if min(args.max_total_mb, args.max_artifact_mb, args.timeout) <= 0:
        parser.error("budgets and timeout must be positive")
    try:
        catalog = load_catalog(args.catalog)
        selected = [x for x in catalog["artifacts"] if args.profile == "all" or x.get("profile") == args.profile]
        if args.dry_run:
            print(json.dumps({"status": "PASS", "profile": args.profile, "selected": len(selected),
                              "ids": [x["id"] for x in selected], "hosts": sorted(catalog["allowed_hosts"])}, indent=2))
            return 0
        report = acquire(catalog, args.output, args.profile, args.max_total_mb * 1024 * 1024,
                         args.max_artifact_mb * 1024 * 1024, args.timeout)
        print(json.dumps({"profile": report["profile"], "downloaded_bytes": report["downloaded_bytes"],
                          "results": report["results"]}, ensure_ascii=False, indent=2))
        return 0 if all(x["status"] in {"DOWNLOADED", "ALREADY_PRESENT", "BLOCKED"} for x in report["results"]) else 1
    except (AcquisitionError, OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
