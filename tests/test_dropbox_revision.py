import hashlib
import http.client
import json
import socket
import sys
import tempfile
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.via.dropbox_revision import (
    CONTENT_BASE,
    DropboxAPIError,
    DropboxContentHasher,
    DropboxIntegrityError,
    DropboxPaginationError,
    DropboxRevision,
    DropboxRevisionClient,
    DropboxTransportError,
    compute_dropbox_content_hash,
)


PAYLOAD = b"EKTA-VIA-revision-pinned-content"


class FakeDropboxHandler(BaseHTTPRequestHandler):
    list_requests = []
    content = PAYLOAD
    delay = 0.0
    drop_after_delay = False
    truncate = False
    mismatch_rev = False
    mismatch_hash = False
    non_downloadable = False
    statuses = []
    retry_after = "0"

    def log_message(self, *_args):
        return

    def _json(self, status, value, headers=None):
        body = json.dumps(value).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        for key, value in (headers or {}).items():
            self.send_header(key, value)
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path == "/2/files/list_revisions":
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(length) or b"{}")
            type(self).list_requests.append(payload)
            if type(self).statuses:
                status = type(self).statuses.pop(0)
                return self._json(status, {"error_summary": "simulated_rate_limit"}, {"Retry-After": type(self).retry_after})
            if payload.get("before_rev"):
                entries = [revision("a" * 10)]
                more = False
            else:
                entries = [revision("c" * 10), revision("b" * 10)]
                more = True
            if type(self).non_downloadable:
                for item in entries:
                    item["is_downloadable"] = False
                    item["content_hash"] = None
            return self._json(200, {"entries": entries, "has_more": more, "is_deleted": False}, {"X-Dropbox-Request-Id": "fake-list-id"})
        if self.path == "/2/files/download":
            arg = json.loads(self.headers.get("Dropbox-API-Arg", "{}"))
            if arg.get("path") != "rev:" + ("c" * 10):
                return self._json(409, {"error_summary": "wrong_revision"})
            if type(self).delay:
                time.sleep(type(self).delay)
                if type(self).drop_after_delay:
                    return
            content = type(self).content
            content_hash = compute_dropbox_content_hash(content)
            metadata = {
                "id": "id:fake-file-id",
                "rev": ("d" * 10) if type(self).mismatch_rev else ("c" * 10),
                "size": len(content),
                "content_hash": ("0" * 64) if type(self).mismatch_hash else content_hash,
                "name": "sample.bin",
                "path_display": "/source/sample.bin",
            }
            self.send_response(200)
            self.send_header("Dropbox-API-Result", json.dumps(metadata))
            self.send_header("Content-Length", str(len(content)))
            self.send_header("X-Dropbox-Request-Id", "fake-download-id")
            self.end_headers()
            if type(self).truncate:
                self.wfile.write(content[: max(1, len(content) // 2)])
                self.wfile.flush()
                self.connection.shutdown(socket.SHUT_RDWR)
                self.connection.close()
                return
            self.wfile.write(content)
            return
        return self._json(404, {"error_summary": "not_found"})


def revision(rev):
    return {
        "id": "id:fake-file-id",
        "rev": rev,
        "size": len(PAYLOAD),
        "content_hash": compute_dropbox_content_hash(PAYLOAD),
        "path_display": "/source/sample.bin",
        "name": "sample.bin",
        "server_modified": "2026-12-16T00:00:00Z",
        "is_downloadable": True,
    }


class DropboxRevisionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), FakeDropboxHandler)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f"http://127.0.0.1:{cls.port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=3)

    def setUp(self):
        FakeDropboxHandler.list_requests = []
        FakeDropboxHandler.content = PAYLOAD
        FakeDropboxHandler.delay = 0.0
        FakeDropboxHandler.drop_after_delay = False
        FakeDropboxHandler.truncate = False
        FakeDropboxHandler.mismatch_rev = False
        FakeDropboxHandler.mismatch_hash = False
        FakeDropboxHandler.non_downloadable = False
        FakeDropboxHandler.statuses = []
        FakeDropboxHandler.retry_after = "0"

    def client(self, **kwargs):
        from urllib.request import build_opener, ProxyHandler
        import urllib.request
        class AllowLocalHTTP(urllib.request.HTTPHandler):
            pass
        opener = build_opener(ProxyHandler({}), AllowLocalHTTP())
        client = DropboxRevisionClient("fake-token-never-logged", opener=opener, **kwargs)
        client._api_base = self.base + "/2"
        client._content_base = self.base + "/2"
        return LocalEndpointClient(client, self.base)

    def test_content_hash_uses_dropbox_4_mib_block_algorithm(self):
        self.assertEqual(compute_dropbox_content_hash(b""), hashlib.sha256(b"").hexdigest())
        self.assertEqual(compute_dropbox_content_hash(PAYLOAD), hashlib.sha256(hashlib.sha256(PAYLOAD).digest()).hexdigest())
        hasher = DropboxContentHasher()
        hasher.update(PAYLOAD[:5])
        hasher.update(PAYLOAD[5:])
        self.assertEqual(hasher.hexdigest(), compute_dropbox_content_hash(PAYLOAD))

    def test_path_mode_paginates_with_last_revision_as_before_rev(self):
        client = self.client(max_attempts=1)
        entries = list(client.iter_revisions("/source/sample.bin", limit=2))
        self.assertEqual([x.rev for x in entries], ["c" * 10, "b" * 10, "a" * 10])
        self.assertEqual(FakeDropboxHandler.list_requests[1]["before_rev"], "b" * 10)

    def test_id_mode_refuses_unavailable_before_rev_pagination(self):
        client = self.client(max_attempts=1)
        with self.assertRaises(DropboxPaginationError):
            list(client.iter_revisions("id:fake-file-id", mode="id"))
        self.assertEqual(FakeDropboxHandler.list_requests[0]["mode"], {".tag": "id"})

    def test_revision_is_staged_only_after_metadata_and_content_hash_match(self):
        client = self.client(max_attempts=1)
        selected = DropboxRevision.from_api(revision("c" * 10))
        with tempfile.TemporaryDirectory() as temp:
            result = client.stage_revision(selected, Path(temp))
            artifact = Path(result["artifact_dir"])
            self.assertEqual((artifact / "payload.bin").read_bytes(), PAYLOAD)
            manifest = json.loads((artifact / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["status"], "VERIFIED")
            self.assertEqual(manifest["source"]["revision"], "c" * 10)
            self.assertEqual(manifest["local"]["content_hash"], selected.content_hash)

    def test_download_refuses_changed_revision_metadata(self):
        FakeDropboxHandler.mismatch_rev = True
        client = self.client(max_attempts=1)
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaisesRegex(DropboxIntegrityError, "immutable revision"):
                client.stage_revision(DropboxRevision.from_api(revision("c" * 10)), Path(temp))
            self.assertEqual(list(Path(temp).iterdir()), [])

    def test_download_refuses_content_hash_mismatch(self):
        FakeDropboxHandler.mismatch_hash = True
        client = self.client(max_attempts=1)
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaisesRegex(DropboxIntegrityError, "metadata content_hash"):
                client.stage_revision(DropboxRevision.from_api(revision("c" * 10)), Path(temp))
            self.assertEqual(list(Path(temp).iterdir()), [])

    def test_interrupted_stream_never_commits_an_artifact(self):
        FakeDropboxHandler.truncate = True
        client = self.client(max_attempts=1)
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises((DropboxIntegrityError, DropboxTransportError, http.client.IncompleteRead)):
                client.stage_revision(DropboxRevision.from_api(revision("c" * 10)), Path(temp))
            self.assertEqual(list(Path(temp).iterdir()), [])

    def test_timeout_is_bounded_and_leaves_no_artifact(self):
        FakeDropboxHandler.delay = 1.2
        FakeDropboxHandler.drop_after_delay = True
        client = self.client(timeout=1.0, max_attempts=1)
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(DropboxTransportError):
                client.stage_revision(DropboxRevision.from_api(revision("c" * 10)), Path(temp))
            self.assertEqual(list(Path(temp).iterdir()), [])

    def test_size_limit_rejects_before_network_download(self):
        client = self.client(max_bytes=4, max_attempts=1)
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaisesRegex(DropboxIntegrityError, "maximum download size"):
                client.stage_revision(DropboxRevision.from_api(revision("c" * 10)), Path(temp))
            self.assertEqual(list(Path(temp).iterdir()), [])

    def test_existing_revision_staging_is_never_overwritten(self):
        client = self.client(max_attempts=1)
        selected = DropboxRevision.from_api(revision("c" * 10))
        with tempfile.TemporaryDirectory() as temp:
            client.stage_revision(selected, Path(temp))
            with self.assertRaises(FileExistsError):
                client.stage_revision(selected, Path(temp))

    def test_429_uses_retry_after_and_retries_within_bound(self):
        FakeDropboxHandler.statuses = [429]
        delays = []
        client = self.client(max_attempts=2, sleeper=delays.append)
        page = client.list_revisions("/source/sample.bin")
        self.assertEqual(len(page["entries"]), 2)
        self.assertEqual(delays, [0.0])


    def test_non_downloadable_revision_is_listed_but_never_downloaded(self):
        FakeDropboxHandler.non_downloadable = True
        client = self.client(max_attempts=1)
        page = client.list_revisions("/source/sample.bin")
        selected = page["entries"][0]
        self.assertFalse(selected.is_downloadable)
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaisesRegex(DropboxIntegrityError, "not downloadable"):
                client.stage_revision(selected, Path(temp))
            self.assertEqual(list(Path(temp).iterdir()), [])


class LocalEndpointClient(DropboxRevisionClient):
    """Test-only adapter that redirects fixed Dropbox endpoints to the fake loopback server."""
    def __init__(self, wrapped, base):
        self.__dict__.update(wrapped.__dict__)
        self._api_base = base + "/2"
        self._content_base = base + "/2"

    def _rpc(self, endpoint, payload):
        import json
        from urllib.request import Request
        request = Request(
            self._api_base + endpoint, data=json.dumps(payload).encode(),
            headers={"Authorization": f"Bearer {self._token}", "Content-Type": "application/json"},
            method="POST",
        )
        with self._open(request) as response:
            data = json.loads(response.read().decode())
            return data, response.headers.get("X-Dropbox-Request-Id")

    def stage_revision(self, revision, staging_root, *, max_bytes=None):
        # Override only the host for deterministic local HTTP tests.
        original = self._open
        def local_open(request):
            from urllib.request import Request
            url = request.full_url.replace(CONTENT_BASE, self._content_base)
            local = Request(url, data=request.data, headers=dict(request.header_items()), method=request.get_method())
            return original(local)
        self._open = local_open
        try:
            return super().stage_revision(revision, staging_root, max_bytes=max_bytes)
        finally:
            self._open = original


if __name__ == "__main__":
    unittest.main()
