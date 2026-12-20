#!/usr/bin/env python3
"""EKTA RAKE: governed, resumable, content-addressed resource acquisition."""
import argparse, hashlib, json, os, shutil, sys, tarfile, tempfile, time, urllib.error, urllib.parse, urllib.request, zipfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

VERSION = "1.0.0"
CHUNK = 1024 * 1024

class ResourceError(RuntimeError):
    pass

def now():
    return datetime.now(timezone.utc).isoformat()

def digest_file(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda: f.read(CHUNK), b""):
            h.update(chunk)
    return h.hexdigest()

def load_manifest(path):
    path = Path(path)
    if path.is_symlink() or not path.is_file():
        raise ResourceError("manifest must be a regular file")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema_version") != VERSION or not isinstance(data.get("resources"), list):
        raise ResourceError("invalid resource manifest")
    seen = set()
    for item in data["resources"]:
        if not isinstance(item, dict):
            raise ResourceError("resource entries must be objects")
        rid = item.get("id")
        if not isinstance(rid, str) or not rid or any(c not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-" for c in rid):
            raise ResourceError("invalid resource id")
        if rid in seen:
            raise ResourceError("duplicate resource id: " + rid)
        seen.add(rid)
        url = item.get("url", "")
        if not isinstance(url, str) or urllib.parse.urlsplit(url).scheme not in ("http", "https"):
            raise ResourceError(rid + ": URL must use HTTP(S)")
        expected = item.get("expected_sha256")
        if expected is not None and (not isinstance(expected, str) or len(expected) != 64 or any(c not in "0123456789abcdef" for c in expected)):
            raise ResourceError(rid + ": invalid expected SHA-256")
        if not isinstance(item.get("max_bytes", 2 * 1024**3), int) or item.get("max_bytes", 2 * 1024**3) < 1:
            raise ResourceError(rid + ": max_bytes must be positive")
    return data

def blob(root, digest):
    return root / "blobs" / "sha256" / digest[:2] / digest

def read_index(root):
    p = root / "index.json"
    if not p.exists():
        return {"schema_version": VERSION, "resources": {}}
    if p.is_symlink() or not p.is_file():
        raise ResourceError("cache index must be a regular file")
    d = json.loads(p.read_text(encoding="utf-8"))
    if d.get("schema_version") != VERSION or not isinstance(d.get("resources"), dict):
        raise ResourceError("invalid cache index")
    return d

def write_index(root, index):
    root.mkdir(parents=True, exist_ok=True)
    index["updated_at"] = now()
    tmp = root / "index.json.tmp"
    tmp.write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(root / "index.json")

def is_approved(item):
    return item.get("approved_for_local_acquisition") is True and item.get("license_reviewed") is True and bool(str(item.get("license_review_note", "")).strip())

def plan(manifest, root):
    idx = read_index(root)
    rows = []
    for item in manifest["resources"]:
        d = item.get("expected_sha256")
        cached = idx["resources"].get(item["id"], {})
        exists = bool(d and blob(root, d).is_file() and digest_file(blob(root, d)) == d)
        if not exists and cached.get("sha256"):
            p = blob(root, cached["sha256"])
            exists = p.is_file() and digest_file(p) == cached["sha256"]
        rows.append({"id": item["id"], "kind": item.get("kind", "file"), "category": item.get("category"), "status": "CACHED" if exists else ("READY" if is_approved(item) else "REVIEW_REQUIRED"), "max_bytes": item.get("max_bytes", 2 * 1024**3)})
    return {"schema_version": VERSION, "generated_at": now(), "counts": {s: sum(x["status"] == s for x in rows) for s in ("CACHED", "READY", "REVIEW_REQUIRED")}, "resources": rows}

def download(item, root, retries=4, rate_limit_bps=0):
    rid, url = item["id"], item["url"]
    limit = item.get("max_bytes", 2 * 1024**3)
    stage = root / "staging"
    stage.mkdir(parents=True, exist_ok=True)
    part, state = stage / (rid + ".part"), stage / (rid + ".resume.json")
    if part.is_symlink() or state.is_symlink():
        raise ResourceError(rid + ": staging symlink rejected")
    meta = {}
    if state.exists():
        try: meta = json.loads(state.read_text(encoding="utf-8"))
        except (OSError, ValueError): meta = {}
    if meta.get("url") != url:
        part.unlink(missing_ok=True); state.unlink(missing_ok=True); meta = {}
    for attempt in range(retries + 1):
        transfer_started = time.monotonic()
        transferred = 0
        offset = part.stat().st_size if part.exists() else 0
        headers = {"User-Agent": "EKTA-RAKE/1.0", "Accept-Encoding": "identity"}
        if offset:
            headers["Range"] = "bytes=" + str(offset) + "-"
            validator = meta.get("etag") or meta.get("last_modified")
            if validator: headers["If-Range"] = validator
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=90) as response:
                status = getattr(response, "status", response.getcode())
                append = bool(offset and status == 206)
                if offset and not append: offset = 0
                declared = response.headers.get("Content-Length")
                expected_total = offset + int(declared) if declared and declared.isdigit() else None
                if expected_total is not None and expected_total > limit:
                    raise ResourceError(rid + ": Content-Length exceeds max_bytes")
                mode = "ab" if append else "wb"
                total = offset
                meta = {"url": url, "etag": response.headers.get("ETag"), "last_modified": response.headers.get("Last-Modified"), "updated_at": now()}
                state.write_text(json.dumps(meta), encoding="utf-8")
                with part.open(mode) as stream:
                    while True:
                        chunk = response.read(CHUNK)
                        if not chunk: break
                        total += len(chunk)
                        if total > limit: raise ResourceError(rid + ": stream exceeds max_bytes")
                        stream.write(chunk)
                        transferred += len(chunk)
                        if rate_limit_bps > 0:
                            expected_elapsed = transferred / rate_limit_bps
                            elapsed = time.monotonic() - transfer_started
                            time.sleep(max(0.0, expected_elapsed - elapsed))
                    stream.flush(); os.fsync(stream.fileno())
                if expected_total is not None and total != expected_total:
                    raise ResourceError(rid + ": incomplete transfer; rerun to resume")
            actual = digest_file(part)
            expected = item.get("expected_sha256")
            if expected and actual != expected:
                part.unlink(missing_ok=True); state.unlink(missing_ok=True)
                raise ResourceError(rid + ": SHA-256 mismatch")
            target = blob(root, actual)
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists():
                if digest_file(target) != actual: raise ResourceError("content-addressed cache corruption")
                part.unlink(missing_ok=True)
            else:
                part.replace(target)
            state.unlink(missing_ok=True)
            return actual, target.stat().st_size
        except urllib.error.HTTPError as exc:
            if exc.code == 416:
                part.unlink(missing_ok=True); state.unlink(missing_ok=True)
            elif exc.code not in (408, 425, 429) and exc.code < 500:
                raise ResourceError(rid + ": HTTP " + str(exc.code)) from exc
            if attempt == retries: raise ResourceError(rid + ": HTTP retry budget exhausted") from exc
            time.sleep(min(2 ** attempt * 2, 30))
        except (urllib.error.URLError, TimeoutError, ConnectionError) as exc:
            if attempt == retries: raise ResourceError(rid + ": network retry budget exhausted: " + str(exc)) from exc
            time.sleep(min(2 ** attempt * 2, 30))
    raise ResourceError(rid + ": acquisition failed")

def acquire(manifest, root, selected=None, rate_limit_bps=0):
    idx, results = read_index(root), []
    for item in manifest["resources"]:
        rid = item["id"]
        if selected and rid not in selected: continue
        if not is_approved(item):
            results.append({"id": rid, "status": "BLOCKED_REVIEW_REQUIRED"}); continue
        expected = item.get("expected_sha256")
        cached = idx["resources"].get(rid, {})
        cached_digest = expected or (cached.get("sha256") if cached.get("url") == item["url"] and cached.get("revision") == item.get("revision") else None)
        cached_path = blob(root, cached_digest) if cached_digest else None
        if cached_path and cached_path.is_file() and digest_file(cached_path) == cached_digest:
            digest, size, status = cached_digest, cached_path.stat().st_size, "CACHED"
        else:
            try:
                digest, size = download(item, root, rate_limit_bps=rate_limit_bps)
                status = "ACQUIRED"
            except (ResourceError, OSError) as exc:
                results.append({"id": rid, "status": "FAILED", "error": str(exc)})
                continue
        idx["resources"][rid] = {"sha256": digest, "bytes": size, "url": item["url"], "revision": item.get("revision"), "kind": item.get("kind", "file"), "category": item.get("category"), "license": item.get("license"), "license_review_note": item.get("license_review_note"), "acquired_at": now()}
        results.append({"id": rid, "status": status, "bytes": size, "sha256": digest})
        write_index(root, idx)
    report = {
        "schema_version": VERSION,
        "generated_at": now(),
        "counts": {s: sum(x["status"] == s for x in results) for s in ("ACQUIRED", "CACHED", "BLOCKED_REVIEW_REQUIRED", "FAILED")},
        "payload_bytes": {
            "acquired": sum(x.get("bytes", 0) for x in results if x["status"] == "ACQUIRED"),
            "reused_from_cache": sum(x.get("bytes", 0) for x in results if x["status"] == "CACHED"),
        },
        "results": results,
    }
    (root / "reports").mkdir(parents=True, exist_ok=True)
    (root / "reports" / "last-acquisition.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report

def verify(root):
    idx, rows = read_index(root), []
    for rid, item in sorted(read_index(root)["resources"].items()):
        digest = item.get("sha256", "")
        p = blob(root, digest) if len(digest) == 64 else Path("/")
        ok = p.is_file() and digest_file(p) == digest and p.stat().st_size == item.get("bytes")
        rows.append({"id": rid, "status": "PASS" if ok else "FAIL", "sha256": digest, "bytes": item.get("bytes")})
    return {"schema_version": VERSION, "verified_at": now(), "verified": all(x["status"] == "PASS" for x in rows), "counts": {s: sum(x["status"] == s for x in rows) for s in ("PASS", "FAIL")}, "resources": rows}

def safe_path(name):
    p = PurePosixPath(name.replace("\\", "/"))
    if p.is_absolute() or not p.parts or any(x in ("", ".", "..") for x in p.parts) or ":" in p.parts[0]:
        raise ResourceError("unsafe archive path: " + name)
    return p

def extract_archive(archive_path, destination, max_files=100000, max_bytes=8 * 1024**3):
    archive_path, destination = Path(archive_path), Path(destination)
    if archive_path.is_symlink() or not archive_path.is_file(): raise ResourceError("archive must be a regular file")
    if destination.exists() or destination.is_symlink(): raise ResourceError("destination exists; overwrite refused")
    destination.parent.mkdir(parents=True, exist_ok=True)
    temp = Path(tempfile.mkdtemp(prefix="ekta-rake-", dir=str(destination.parent)))
    count = total = 0
    try:
        if zipfile.is_zipfile(archive_path):
            with zipfile.ZipFile(archive_path) as z:
                for info in z.infolist():
                    if not info.filename.rstrip("/"): continue
                    rel = safe_path(info.filename.rstrip("/"))
                    mode = (info.external_attr >> 16) & 0o170000
                    if mode == 0o120000: raise ResourceError("ZIP symlink rejected")
                    target = temp.joinpath(*rel.parts)
                    if info.is_dir(): target.mkdir(parents=True, exist_ok=True); continue
                    count += 1; total += info.file_size
                    if count > max_files or total > max_bytes: raise ResourceError("extraction limits exceeded")
                    target.parent.mkdir(parents=True, exist_ok=True)
                    with z.open(info) as src, target.open("xb") as dst: shutil.copyfileobj(src, dst, CHUNK)
        else:
            with tarfile.open(archive_path, "r:*") as t:
                for member in t.getmembers():
                    rel = safe_path(member.name)
                    if member.issym() or member.islnk() or not (member.isfile() or member.isdir()): raise ResourceError("tar links/special files rejected")
                    target = temp.joinpath(*rel.parts)
                    if member.isdir(): target.mkdir(parents=True, exist_ok=True); continue
                    count += 1; total += member.size
                    if count > max_files or total > max_bytes: raise ResourceError("extraction limits exceeded")
                    target.parent.mkdir(parents=True, exist_ok=True)
                    src = t.extractfile(member)
                    if src is None: raise ResourceError("cannot read archive member")
                    with src, target.open("xb") as dst: shutil.copyfileobj(src, dst, CHUNK)
        temp.replace(destination)
        return {"status": "EXTRACTED", "files": count, "bytes": total, "destination": str(destination)}
    except Exception:
        shutil.rmtree(temp, ignore_errors=True)
        raise

def main():
    p = argparse.ArgumentParser(description=__doc__); sub = p.add_subparsers(dest="command", required=True)
    for name in ("plan", "acquire"):
        s = sub.add_parser(name); s.add_argument("--manifest", required=True, type=Path); s.add_argument("--cache", type=Path, default=Path.home()/".cache/ekta/rake")
        if name == "acquire":
            s.add_argument("--id", action="append", dest="ids")
            s.add_argument("--rate-limit-bps", type=int, default=0, help="Maximum transfer rate per resource in bytes/second; 0 means unlimited")
    v = sub.add_parser("verify"); v.add_argument("--cache", type=Path, default=Path.home()/".cache/ekta/rake")
    e = sub.add_parser("extract"); e.add_argument("archive", type=Path); e.add_argument("--destination", required=True, type=Path); e.add_argument("--max-files", type=int, default=100000); e.add_argument("--max-bytes", type=int, default=8*1024**3)
    a = p.parse_args()
    if getattr(a, "rate_limit_bps", 0) < 0:
        p.error("--rate-limit-bps must be >= 0")
    try:
        if a.command == "plan": result = plan(load_manifest(a.manifest), a.cache)
        elif a.command == "acquire": result = acquire(load_manifest(a.manifest), a.cache, set(a.ids) if a.ids else None, a.rate_limit_bps)
        elif a.command == "verify": result = verify(a.cache)
        else: result = extract_archive(a.archive, a.destination, a.max_files, a.max_bytes)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0 if result.get("verified", True) and not result.get("counts", {}).get("FAILED", 0) else 1
    except (OSError, ValueError, ResourceError, zipfile.BadZipFile, tarfile.TarError) as exc:
        print("RAKE: " + str(exc), file=sys.stderr); return 2

if __name__ == "__main__": raise SystemExit(main())
