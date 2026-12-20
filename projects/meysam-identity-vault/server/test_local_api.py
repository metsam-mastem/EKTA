from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from local_api import Handler, LocalMivServer, initialize_public_index, search_public_documents


class LocalApiTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db = Path(self.temp.name) / "public.sqlite3"
        initialize_public_index(self.db, [
            {"id": "public-1", "title": "EKTA Embedded Systems", "body": "AVR firmware and hardware testing", "visibility": "PUBLIC", "source_ref": "git:abc", "updated_at": "2026-12-19"},
            {"id": "private-1", "title": "Private Owner Note", "body": "confidential personal note", "visibility": "PRIVATE"},
        ])
        self.server = LocalMivServer(("127.0.0.1", 0), Handler, self.db)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.base = f"http://127.0.0.1:{self.server.server_port}"

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)
        self.temp.cleanup()

    def request(self, path, payload=None, origin=None):
        data = None if payload is None else json.dumps(payload).encode()
        headers = {}
        if data is not None:
            headers["Content-Type"] = "application/json"
        if origin is not None:
            headers["Origin"] = origin
        request = Request(self.base + path, data=data, headers=headers)
        try:
            with urlopen(request, timeout=3) as response:
                return response.status, json.loads(response.read())
        except HTTPError as error:
            return error.code, json.loads(error.read())

    def test_health_is_local_read_only(self):
        status, body = self.request("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(body["mode"], "local-read-only")
        self.assertFalse(body["writes"])

    def test_owner_pwa_is_served_from_same_origin(self):
        with urlopen(self.base + "/", timeout=3) as response:
            html = response.read().decode("utf-8")
            self.assertTrue(response.geturl().endswith("/app/index.html"))
            self.assertIn("./claims.html", html)
            self.assertIn("Content-Security-Policy", response.headers)
        with urlopen(self.base + "/app/", timeout=3) as response:
            self.assertTrue(response.geturl().endswith("/app/index.html"))
        with urlopen(self.base + "/owner-sw.js", timeout=3) as response:
            worker = response.read().decode("utf-8")
            self.assertIn("/api/", worker)
            self.assertIn("./engine/identity/claims.js", worker)

    def test_unlisted_source_files_are_not_served(self):
        status, body = self.request("/server/local_api.py")
        self.assertEqual(status, 404)
        self.assertEqual(body["error"], "NOT_FOUND")

    def test_search_returns_public_only(self):
        status, body = self.request("/api/search", {"query": "AVR firmware"})
        self.assertEqual(status, 200)
        self.assertEqual([item["id"] for item in body["results"]], ["public-1"])
        self.assertNotIn("Private Owner Note", json.dumps(body))

    def test_cross_origin_post_is_rejected(self):
        status, body = self.request("/api/search", {"query": "AVR"}, "https://attacker.example")
        self.assertEqual(status, 403)
        self.assertEqual(body["error"], "ORIGIN_REJECTED")

    def test_missing_json_content_type_is_rejected(self):
        request = Request(self.base + "/api/search", data=b'{"query":"AVR"}')
        try:
            urlopen(request, timeout=3)
            self.fail("request unexpectedly accepted")
        except HTTPError as error:
            self.assertEqual(error.code, 415)

    def test_write_route_does_not_exist(self):
        status, _ = self.request("/api/claims", {"claim": "not allowed"})
        self.assertEqual(status, 404)

    def test_query_is_bounded_and_parameterized(self):
        with self.assertRaises(ValueError):
            search_public_documents(self.db, "x" * 161)
        with self.assertRaises(ValueError):
            search_public_documents(self.db, "   ")

    def test_reclassified_private_document_is_removed(self):
        initialize_public_index(self.db, [
            {"id": "public-1", "title": "EKTA Embedded Systems", "body": "AVR firmware and hardware testing", "visibility": "PRIVATE"}
        ])
        self.assertEqual(search_public_documents(self.db, "AVR"), [])

    def test_public_index_cli_imports_only_public_records(self):
        source = Path(self.temp.name) / "documents.json"
        source.write_text(json.dumps({"documents": [
            {"id": "public-2", "title": "Public Portfolio", "body": "Python and SQLite", "visibility": "PUBLIC"},
            {"id": "private-2", "title": "Private Record", "body": "secret material", "visibility": "PRIVATE"},
        ]}), encoding="utf-8")
        script = Path(__file__).with_name("index_public.py")
        result = subprocess.run([sys.executable, str(script), "--db", str(self.db), "--input", str(source)],
                                capture_output=True, text=True, timeout=5)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual([item["id"] for item in search_public_documents(self.db, "Python")], ["public-2"])
        self.assertEqual(search_public_documents(self.db, "secret"), [])

    def test_remote_bind_is_rejected(self):
        with self.assertRaises(ValueError):
            LocalMivServer(("0.0.0.0", 0), Handler, self.db)


if __name__ == "__main__":
    unittest.main()
