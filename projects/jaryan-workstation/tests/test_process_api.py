import json
import tempfile
import threading
import unittest
from http.client import HTTPConnection
from pathlib import Path
from jaryan_workstation.server import create_server

class ProcessApiTests(unittest.TestCase):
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
        conn = HTTPConnection("127.0.0.1", self.port, timeout=5)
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

    def test_lists_fixed_process_commands(self):
        status, body = self.request("GET", "/api/v1/processes/commands")
        self.assertEqual(status, 200)
        result = json.loads(body)
        self.assertEqual(result["policy_version"], "1.0")
        self.assertEqual([item["id"] for item in result["items"]], ["python.version"])

    def test_executes_registered_read_only_command_and_audits_invocation(self):
        status, body = self.request("POST", "/api/v1/processes/execute", {"command_id": "python.version"})
        self.assertEqual(status, 200)
        result = json.loads(body)
        self.assertEqual(result["status"], "SUCCEEDED")
        self.assertIn("Python", result["stdout"])
        self.assertTrue(result["invocation_id"])
        audit = Path(self.temp.name) / "audit" / "invocations.jsonl"
        self.assertTrue(audit.is_file())
        self.assertEqual(len(audit.read_text(encoding="utf-8").splitlines()), 1)

    def test_denies_unknown_command_before_execution(self):
        status, body = self.request("POST", "/api/v1/processes/execute", {"command_id": "shell.exec"})
        self.assertEqual(status, 403)
        self.assertEqual(json.loads(body)["error"]["code"], "POLICY_DENIED")

    def test_rejects_unexpected_request_fields(self):
        status, body = self.request("POST", "/api/v1/processes/execute", {"command_id": "python.version", "argv": ["whoami"]})
        self.assertEqual(status, 400)
        self.assertEqual(json.loads(body)["error"]["code"], "INVALID_REQUEST")

    def test_rejects_cross_origin_mutation(self):
        status, body = self.request("POST", "/api/v1/processes/execute", {"command_id": "python.version"}, {"Origin": "https://attacker.example"})
        self.assertEqual(status, 403)
        self.assertEqual(json.loads(body)["error"]["code"], "ORIGIN_REJECTED")

    def test_accepts_matching_same_origin_mutation(self):
        origin = f"http://127.0.0.1:{self.port}"
        status, body = self.request("POST", "/api/v1/processes/execute", {"command_id": "python.version"}, {"Origin": origin})
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["status"], "SUCCEEDED")

    def test_rejects_malformed_origin_without_handler_error(self):
        status, body = self.request("POST", "/api/v1/processes/execute", {"command_id": "python.version"}, {"Origin": "http://[::1"})
        self.assertEqual(status, 403)
        self.assertEqual(json.loads(body)["error"]["code"], "ORIGIN_REJECTED")

if __name__ == "__main__":
    unittest.main()
