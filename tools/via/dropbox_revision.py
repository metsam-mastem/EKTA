"""Revision-pinned, bounded Dropbox intake using only the Python standard library."""
from __future__ import annotations

import hashlib
import http.client
import json
import os
import re
import shutil
import tempfile
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

API_BASE = "https://api.dropboxapi.com/2"
CONTENT_BASE = "https://content.dropboxapi.com/2"
BLOCK_SIZE = 4 * 1024 * 1024
REV_RE = re.compile(r"^[0-9a-f]{9,}$")
HASH_RE = re.compile(r"^[0-9a-f]{64}$")


class DropboxIntakeError(RuntimeError):
    pass


class DropboxTransportError(DropboxIntakeError):
    pass


class DropboxIntegrityError(DropboxIntakeError):
    pass


class DropboxPaginationError(DropboxIntakeError):
    pass


class DropboxAPIError(DropboxIntakeError):
    def __init__(self, status_code: int, request_id: str | None = None,
                 retry_after: float | None = None, error_summary: str | None = None):
        self.status_code = status_code
        self.request_id = request_id
        self.retry_after = retry_after
        self.error_summary = error_summary
        detail = f"Dropbox API returned HTTP {status_code}"
        if error_summary:
            detail += f": {error_summary[:240]}"
        if request_id:
            detail += f" (request id {request_id})"
        super().__init__(detail)


@dataclass(frozen=True)
class DropboxRevision:
    file_id: str
    rev: str
    size: int
    content_hash: str
    path_display: str = ""
    name: str = ""
    server_modified: str = ""
    is_downloadable: bool = False

    @classmethod
    def from_api(cls, item: Any) -> "DropboxRevision":
        if not isinstance(item, dict):
            raise DropboxIntegrityError("Revision entry must be an object")
        file_id, rev = item.get("id"), item.get("rev")
        size, content_hash = item.get("size"), item.get("content_hash")
        if not isinstance(file_id, str) or not file_id.startswith("id:"):
            raise DropboxIntegrityError("Revision entry has no valid file id")
        if not isinstance(rev, str) or REV_RE.fullmatch(rev) is None:
            raise DropboxIntegrityError("Revision entry has no valid immutable revision id")
        if type(size) is not int or size < 0:
            raise DropboxIntegrityError("Revision entry has invalid size")
        downloadable = item.get("is_downloadable") is True
        if downloadable and (not isinstance(content_hash, str) or HASH_RE.fullmatch(content_hash) is None):
            raise DropboxIntegrityError("Downloadable revision has no valid Dropbox content_hash")
        if not downloadable and content_hash is None:
            content_hash = ""
        elif not isinstance(content_hash, str) or (content_hash and HASH_RE.fullmatch(content_hash) is None):
            raise DropboxIntegrityError("Revision entry has invalid Dropbox content_hash")
        return cls(
            file_id=file_id,
            rev=rev,
            size=size,
            content_hash=content_hash,
            path_display=str(item.get("path_display") or ""),
            name=str(item.get("name") or ""),
            server_modified=str(item.get("server_modified") or ""),
            is_downloadable=downloadable,
        )


class DropboxContentHasher:
    """Incremental implementation of Dropbox's 4 MiB block content_hash."""

    def __init__(self) -> None:
        self._block = hashlib.sha256()
        self._block_size = 0
        self._digests = bytearray()

    def update(self, data: bytes) -> None:
        view = memoryview(data)
        while view:
            take = min(BLOCK_SIZE - self._block_size, len(view))
            self._block.update(view[:take])
            self._block_size += take
            view = view[take:]
            if self._block_size == BLOCK_SIZE:
                self._digests.extend(self._block.digest())
                self._block = hashlib.sha256()
                self._block_size = 0

    def hexdigest(self) -> str:
        digests = bytearray(self._digests)
        if self._block_size:
            digests.extend(self._block.digest())
        return hashlib.sha256(digests).hexdigest()


def compute_dropbox_content_hash(data: bytes) -> str:
    hasher = DropboxContentHasher()
    hasher.update(data)
    return hasher.hexdigest()


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class DropboxRevisionClient:
    """Read-only Dropbox revision client; credentials are injected and never persisted."""

    def __init__(
        self,
        access_token: str,
        *,
        timeout: float = 30.0,
        max_bytes: int = 128 * 1024 * 1024,
        chunk_size: int = 64 * 1024,
        max_attempts: int = 3,
        backoff_base: float = 0.25,
        max_retry_after: float = 30.0,
        opener: Any | None = None,
        sleeper: Callable[[float], None] = time.sleep,
    ) -> None:
        if not isinstance(access_token, str) or not access_token.strip():
            raise ValueError("A Dropbox access token must be supplied at runtime")
        if timeout <= 0 or max_bytes < 0 or chunk_size < 1024:
            raise ValueError("Invalid timeout, byte limit or chunk size")
        if type(max_attempts) is not int or not 1 <= max_attempts <= 5:
            raise ValueError("max_attempts must be between 1 and 5")
        self._token = access_token.strip()
        self.timeout = timeout
        self.max_bytes = max_bytes
        self.chunk_size = chunk_size
        self.max_attempts = max_attempts
        self.backoff_base = max(0.0, backoff_base)
        self.max_retry_after = max(0.0, max_retry_after)
        self._sleep = sleeper
        self._opener = opener or urllib.request.build_opener(
            urllib.request.ProxyHandler({}), _NoRedirect()
        )

    @staticmethod
    def _retry_after(headers: Any) -> float | None:
        value = headers.get("Retry-After") if headers else None
        if value is None:
            return None
        try:
            delay = float(value)
            return delay if delay >= 0 else None
        except (TypeError, ValueError):
            return None

    def _open(self, request: urllib.request.Request):
        for attempt in range(self.max_attempts):
            try:
                return self._opener.open(request, timeout=self.timeout)
            except urllib.error.HTTPError as exc:
                request_id = exc.headers.get("X-Dropbox-Request-Id")
                retry_after = self._retry_after(exc.headers)
                summary = None
                try:
                    error_body = exc.read(65536)
                    decoded = json.loads(error_body.decode("utf-8")) if error_body else {}
                    if isinstance(decoded, dict):
                        summary = decoded.get("error_summary") or decoded.get("error")
                        if not isinstance(summary, str):
                            summary = None
                except (OSError, UnicodeDecodeError, json.JSONDecodeError):
                    pass
                retryable = exc.code == 429 or exc.code >= 500
                if retryable and attempt + 1 < self.max_attempts:
                    delay = retry_after if retry_after is not None else self.backoff_base * (2 ** attempt)
                    if delay <= self.max_retry_after:
                        self._sleep(delay)
                        continue
                raise DropboxAPIError(exc.code, request_id, retry_after, summary) from None
            except (urllib.error.URLError, TimeoutError, OSError) as exc:
                if attempt + 1 < self.max_attempts:
                    self._sleep(self.backoff_base * (2 ** attempt))
                    continue
                raise DropboxTransportError("Dropbox transport failed or timed out") from exc
        raise DropboxTransportError("Dropbox request exhausted retry attempts")

    def _rpc(self, endpoint: str, payload: dict[str, Any]) -> tuple[dict[str, Any], str | None]:
        body = json.dumps(payload, ensure_ascii=True, separators=(",", ":")).encode("utf-8")
        request = urllib.request.Request(
            API_BASE + endpoint,
            data=body,
            headers={
                "Authorization": f"Bearer {self._token}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        with self._open(request) as response:
            raw = response.read(2 * 1024 * 1024 + 1)
            if len(raw) > 2 * 1024 * 1024:
                raise DropboxIntegrityError("Dropbox metadata response exceeded the 2 MiB limit")
            try:
                data = json.loads(raw.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                raise DropboxIntegrityError("Dropbox returned malformed JSON metadata") from exc
            if not isinstance(data, dict):
                raise DropboxIntegrityError("Dropbox metadata response root must be an object")
            return data, response.headers.get("X-Dropbox-Request-Id")

    def list_revisions(
        self, path_or_id: str, *, mode: str = "path", limit: int = 100,
        before_rev: str | None = None,
    ) -> dict[str, Any]:
        if mode not in {"path", "id"}:
            raise ValueError("mode must be path or id")
        if not isinstance(path_or_id, str) or not path_or_id.strip():
            raise ValueError("path_or_id must be non-empty")
        if mode == "path" and not path_or_id.startswith("/"):
            raise ValueError("path mode requires an absolute Dropbox path")
        if mode == "id" and not path_or_id.startswith("id:"):
            raise ValueError("id mode requires a Dropbox file id")
        if type(limit) is not int or not 1 <= limit <= 100:
            raise ValueError("limit must be between 1 and 100")
        if before_rev is not None:
            if mode != "path":
                raise ValueError("before_rev pagination is supported only in path mode")
            if not isinstance(before_rev, str) or REV_RE.fullmatch(before_rev) is None:
                raise ValueError("before_rev must be a valid revision id")
        payload: dict[str, Any] = {
            "path": path_or_id,
            "limit": limit,
            "mode": {".tag": mode},
        }
        if before_rev is not None:
            payload["before_rev"] = before_rev
        data, request_id = self._rpc("/files/list_revisions", payload)
        entries = data.get("entries")
        if not isinstance(entries, list):
            raise DropboxIntegrityError("Dropbox list_revisions response has no entries array")
        revisions = [DropboxRevision.from_api(item) for item in entries]
        has_more = data.get("has_more")
        if type(has_more) is not bool:
            raise DropboxIntegrityError("Dropbox list_revisions response has invalid has_more")
        return {
            "entries": revisions,
            "has_more": has_more,
            "is_deleted": data.get("is_deleted") is True,
            "request_id": request_id,
            "mode": mode,
        }

    def iter_revisions(
        self, path_or_id: str, *, mode: str = "path", limit: int = 100,
        max_pages: int = 100,
    ):
        if type(max_pages) is not int or not 1 <= max_pages <= 1000:
            raise ValueError("max_pages must be between 1 and 1000")
        before_rev = None
        seen: set[str] = set()
        for _ in range(max_pages):
            page = self.list_revisions(path_or_id, mode=mode, limit=limit, before_rev=before_rev)
            if page["has_more"] and mode != "path":
                raise DropboxPaginationError(
                    "Dropbox reports more revisions in id mode, but before_rev pagination is path-mode only"
                )
            if page["has_more"] and not page["entries"]:
                raise DropboxPaginationError("Dropbox reports has_more with an empty revision page")
            previously_seen = set(seen)
            for revision in page["entries"]:
                if revision.rev not in seen:
                    seen.add(revision.rev)
                    yield revision
            if not page["has_more"]:
                return
            next_rev = page["entries"][-1].rev
            if next_rev == before_rev or next_rev in previously_seen or all(item.rev in previously_seen for item in page["entries"]):
                raise DropboxPaginationError("Dropbox revision pagination did not advance")
            before_rev = next_rev
        raise DropboxPaginationError("Dropbox revision history exceeded the configured page limit")

    @staticmethod
    def _parse_download_metadata(headers: Any) -> dict[str, Any]:
        raw = headers.get("Dropbox-API-Result")
        if not raw:
            raise DropboxIntegrityError("Dropbox download omitted Dropbox-API-Result metadata")
        try:
            result = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise DropboxIntegrityError("Dropbox download metadata header is malformed") from exc
        if not isinstance(result, dict):
            raise DropboxIntegrityError("Dropbox download metadata must be an object")
        return result

    def stage_revision(
        self, revision: DropboxRevision, staging_root: Path, *, max_bytes: int | None = None,
    ) -> dict[str, Any]:
        if not isinstance(revision, DropboxRevision):
            raise TypeError("revision must be a DropboxRevision")
        if not revision.is_downloadable:
            raise DropboxIntegrityError("This Dropbox file is not downloadable; use an export workflow if supported")
        byte_limit = self.max_bytes if max_bytes is None else max_bytes
        if type(byte_limit) is not int or byte_limit < 0:
            raise ValueError("max_bytes must be a non-negative integer")
        if revision.size > byte_limit:
            raise DropboxIntegrityError("Revision exceeds the configured maximum download size")

        root = Path(staging_root)
        if any(parent.exists() and parent.is_symlink() for parent in (root, *root.parents)):
            raise DropboxIntegrityError("Staging path must not contain symlink components")
        root.mkdir(parents=True, exist_ok=True)
        if not root.is_dir():
            raise DropboxIntegrityError("Staging root must be a directory")
        file_key = hashlib.sha256(revision.file_id.encode("utf-8")).hexdigest()[:16]
        artifact_dir = root / f"{file_key}-{revision.rev}"
        artifact_dir.mkdir()  # exclusive creation: never overwrite an existing revision
        part_path = artifact_dir / "payload.part"
        payload_path = artifact_dir / "payload.bin"
        manifest_path = artifact_dir / "manifest.json"
        request = urllib.request.Request(
            CONTENT_BASE + "/files/download",
            data=b"",
            headers={
                "Authorization": f"Bearer {self._token}",
                "Dropbox-API-Arg": json.dumps({"path": f"rev:{revision.rev}"}, ensure_ascii=True, separators=(",", ":")),
            },
            method="POST",
        )
        try:
            with self._open(request) as response:
                metadata = self._parse_download_metadata(response.headers)
                if metadata.get("rev") != revision.rev:
                    raise DropboxIntegrityError("Downloaded revision does not match the requested immutable revision")
                if metadata.get("id") != revision.file_id:
                    raise DropboxIntegrityError("Downloaded file id does not match the selected revision")
                if metadata.get("content_hash") != revision.content_hash:
                    raise DropboxIntegrityError("Dropbox download metadata content_hash changed")
                if type(metadata.get("size")) is not int or metadata["size"] != revision.size:
                    raise DropboxIntegrityError("Dropbox download metadata size changed")
                content_length = response.headers.get("Content-Length")
                if content_length is not None and int(content_length) != revision.size:
                    raise DropboxIntegrityError("HTTP Content-Length does not match revision metadata")

                total = 0
                local_sha = hashlib.sha256()
                dropbox_hash = DropboxContentHasher()
                with part_path.open("xb") as output:
                    while True:
                        chunk = response.read(self.chunk_size)
                        if not chunk:
                            break
                        total += len(chunk)
                        if total > byte_limit or total > revision.size:
                            raise DropboxIntegrityError("Download exceeded the expected or configured size")
                        output.write(chunk)
                        local_sha.update(chunk)
                        dropbox_hash.update(chunk)
                    if total != revision.size:
                        raise DropboxIntegrityError("Downloaded byte count does not match revision metadata")
                    actual_hash = dropbox_hash.hexdigest()
                    if actual_hash != revision.content_hash:
                        raise DropboxIntegrityError("Downloaded bytes failed Dropbox content_hash verification")
                    output.flush()
                    os.fsync(output.fileno())

                os.replace(part_path, payload_path)
                manifest = {
                    "schema_version": "1.0.0",
                    "status": "VERIFIED",
                    "source": {
                        "provider": "dropbox",
                        "file_id": revision.file_id,
                        "revision": revision.rev,
                        "path_display": revision.path_display,
                        "name": revision.name,
                        "server_modified": revision.server_modified,
                        "size": revision.size,
                        "content_hash": revision.content_hash,
                    },
                    "local": {
                        "file": "payload.bin",
                        "size": total,
                        "sha256": local_sha.hexdigest(),
                        "content_hash": actual_hash,
                    },
                    "dropbox_request_id": response.headers.get("X-Dropbox-Request-Id"),
                }
                manifest_part = artifact_dir / "manifest.json.part"
                with manifest_part.open("x", encoding="utf-8") as output:
                    json.dump(manifest, output, ensure_ascii=False, indent=2)
                    output.write("\n")
                    output.flush()
                    os.fsync(output.fileno())
                os.replace(manifest_part, manifest_path)
                return {"artifact_dir": str(artifact_dir), **manifest}
        except Exception:
            shutil.rmtree(artifact_dir, ignore_errors=True)
            raise
