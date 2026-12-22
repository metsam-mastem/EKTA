import json
import tempfile
import threading
import unittest
from http.client import HTTPConnection
from pathlib import Path
from jaryan_workstation.server import create_server

class WorkstationApiTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.server = create_server(data_dir=Path(self.temp.name), port=0)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.port = self.server.server_address[1]

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)
        self.temp.cleanup()

    def request(self, method, path, body=None, headers=None):
        conn = HTTPConnection("127.0.0.1", self.port, timeout=3)
        payload = None if body is None else json.dumps(body)
        request_headers = {"Host": f"127.0.0.1:{self.port}"}
        if payload is not None:
            request_headers["Content-Type"] = "application/json"
        request_headers.update(headers or {})
        conn.request(method, path, body=payload, headers=request_headers)
        response = conn.getresponse()
        result = response.status, response.read()
        conn.close()
        return result

    def test_health_returns_local_runtime_identity(self):
        status, body = self.request("GET", "/api/v1/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["product"], "JARYAN Workstation")

    def test_create_and_list_workspace(self):
        status, body = self.request("POST", "/api/v1/workspaces", {"name": "Firmware Lab"})
        self.assertEqual(status, 201)
        created = json.loads(body)
        self.assertEqual(created["slug"], "firmware-lab")
        status, body = self.request("GET", "/api/v1/workspaces")
        self.assertEqual(status, 200)
        self.assertEqual([x["slug"] for x in json.loads(body)["items"]], ["firmware-lab"])

    def test_rejects_invalid_workspace_name(self):
        status, body = self.request("POST", "/api/v1/workspaces", {"name": "../escape"})
        self.assertEqual(status, 400)
        self.assertEqual(json.loads(body)["error"]["code"], "INVALID_NAME")

    def test_rejects_oversized_body(self):
        status, body = self.request("POST", "/api/v1/workspaces", {"name": "x"}, {"Content-Length": "9000"})
        self.assertEqual(status, 413)

    def test_rejects_non_json_mutation(self):
        status, body = self.request("POST", "/api/v1/workspaces", {"name": "valid-name"}, {"Content-Type": "text/plain"})
        self.assertEqual(status, 415)

    def test_web_ui_is_served_from_same_origin(self):
        status, body = self.request("GET", "/ui")
        self.assertEqual(status, 200)
        self.assertIn(b"JARYAN Workstation", body)
        self.assertIn(b"/app.js", body)
        script_status, script_body = self.request("GET", "/app.js")
        self.assertEqual(script_status, 200)
        self.assertIn(b"/api/v1", script_body)

    def test_rejects_duplicate_workspace(self):
        first_status, _ = self.request("POST", "/api/v1/workspaces", {"name": "Firmware Lab"})
        second_status, body = self.request("POST", "/api/v1/workspaces", {"name": "Firmware Lab"})
        self.assertEqual(first_status, 201)
        self.assertEqual(second_status, 409)
        self.assertEqual(json.loads(body)["error"]["code"], "WORKSPACE_EXISTS")

    def test_rejects_untrusted_host_header(self):
        status, body = self.request("GET", "/api/v1/health", headers={"Host": "attacker.example"})
        self.assertEqual(status, 403)
        self.assertEqual(json.loads(body)["error"]["code"], "HOST_REJECTED")

    def test_server_refuses_non_loopback_bind(self):
        with self.assertRaises(ValueError):
            create_server(data_dir=Path(self.temp.name), host="0.0.0.0", port=0)

if __name__ == "__main__":
    unittest.main()
