import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from adapter.client import FlujoAPIError, FlujoClient


class FakeResponse:
    status = 200
    def __init__(self, value):
        self.value = value
    def read(self, *args):
        return json.dumps(self.value).encode()
    def __enter__(self):
        return self
    def __exit__(self, *args):
        return False


class FlujoClientTests(unittest.TestCase):
    def test_defaults_to_loopback_and_gets_flows(self):
        calls = []
        def opener(request, timeout):
            calls.append((request, timeout))
            return FakeResponse([{"id": "f1"}])
        client = FlujoClient(opener=opener)
        self.assertEqual(client.list_flows(), [{"id": "f1"}])
        self.assertEqual(calls[0][0].full_url, "http://127.0.0.1:4200/api/flow")
        self.assertEqual(calls[0][0].get_method(), "GET")

    def test_remote_requires_explicit_https_and_token(self):
        with self.assertRaises(ValueError):
            FlujoClient("http://example.com")
        with self.assertRaises(ValueError):
            FlujoClient("https://example.com", allow_remote=True)
        client = FlujoClient("https://example.com", allow_remote=True, bearer_token="test")
        self.assertEqual(client.base_url, "https://example.com")

    def test_remote_request_sends_bearer_token(self):
        captured = {}
        def opener(request, timeout):
            captured["authorization"] = request.get_header("Authorization")
            return FakeResponse({"runs": []})
        client = FlujoClient("https://example.com", allow_remote=True, bearer_token="secret", opener=opener)
        self.assertEqual(client.list_active_runs(), {"runs": []})
        self.assertEqual(captured["authorization"], "Bearer secret")

    def test_human_task_finished_query(self):
        captured = {}
        def opener(request, timeout):
            captured["url"] = request.full_url
            return FakeResponse({"tasks": []})
        client = FlujoClient(opener=opener)
        client.list_human_tasks(include_finished=True)
        self.assertTrue(captured["url"].endswith("/api/human-tasks?include=finished"))

    def test_flow_id_is_url_encoded(self):
        captured = {}
        def opener(request, timeout):
            captured["url"] = request.full_url
            return FakeResponse({"id": "a/b"})
        client = FlujoClient(opener=opener)
        client.get_flow("a/b")
        self.assertTrue(captured["url"].endswith("/api/flow/a%2Fb"))

    def test_invalid_base_url_rejected(self):
        for value in ("not-a-url", "http://user:pass@localhost:4200", "http://localhost:4200/prefix"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                FlujoClient(value)

    def test_invalid_json_rejected(self):
        class BadResponse(FakeResponse):
            def read(self, *args):
                return b"not-json"
        client = FlujoClient(opener=lambda request, timeout: BadResponse(None))
        with self.assertRaises(FlujoAPIError):
            client.health()


if __name__ == "__main__":
    unittest.main()
