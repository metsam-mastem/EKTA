import importlib.util
import json
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
MODULE_PATH = ROOT / "tools" / "git-ecosystem" / "local_control_bridge.py"
SPEC = importlib.util.spec_from_file_location("local_control_bridge", MODULE_PATH)
BRIDGE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(BRIDGE)


class LocalControlBridgeTests(unittest.TestCase):
    def setUp(self):
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), BRIDGE.make_handler("t" * 48))
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.base = f"http://127.0.0.1:{self.server.server_port}"

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)

    def request(self, path, token=None):
        headers = {}
        if token is not None:
            headers["Authorization"] = f"Bearer {token}"
        req = Request(self.base + path, headers=headers)
        return urlopen(req, timeout=3)

    def test_health_is_available_without_authentication(self):
        with self.request("/health") as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(json.loads(response.read())["status"], "ok")

    def test_api_rejects_missing_or_invalid_bearer_token(self):
        for token in (None, "wrong"):
            with self.subTest(token=token), self.assertRaises(HTTPError) as caught:
                self.request("/v1/repos?owner=metsam-mastem", token)
            self.assertEqual(caught.exception.code, 401)

    def test_api_lists_repositories_only_after_authentication(self):
        with patch.object(BRIDGE.CONTROL, "list_repositories", return_value=[{"full_name": "metsam-mastem/EKTA"}]):
            with self.request("/v1/repos?owner=metsam-mastem", "t" * 48) as response:
                payload = json.loads(response.read())
        self.assertEqual(payload["repositories"][0]["full_name"], "metsam-mastem/EKTA")

    def test_repository_path_is_validated_before_inspection(self):
        with patch.object(BRIDGE.CONTROL, "inspect_repository", return_value={"full_name": "metsam-mastem/EKTA"}) as inspect:
            with self.request("/v1/repos/metsam-mastem/EKTA", "t" * 48) as response:
                payload = json.loads(response.read())
        inspect.assert_called_once_with("metsam-mastem/EKTA")
        self.assertEqual(payload["repository"]["full_name"], "metsam-mastem/EKTA")

    def test_unknown_routes_are_not_forwarded_to_github(self):
        with patch.object(BRIDGE.CONTROL, "list_repositories") as listing:
            with self.assertRaises(HTTPError) as caught:
                self.request("/v1/admin/delete", "t" * 48)
        self.assertEqual(caught.exception.code, 404)
        listing.assert_not_called()

    def test_mutating_http_methods_are_rejected(self):
        req = Request(self.base + "/v1/repos", method="POST", headers={"Authorization": f"Bearer {'t' * 48}"})
        with self.assertRaises(HTTPError) as caught:
            urlopen(req, timeout=3)
        self.assertEqual(caught.exception.code, 405)

    def test_server_refuses_short_tokens(self):
        with self.assertRaisesRegex(ValueError, "at least 32"):
            BRIDGE.make_handler("short")


if __name__ == "__main__":
    unittest.main()
