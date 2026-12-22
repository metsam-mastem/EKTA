from __future__ import annotations

import json
import socket
import sys
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from fastapi import FastAPI
from fastapi.testclient import TestClient

from ekta_runtime.agent_inference import AgentInferenceService
from ekta_runtime.inference import InferenceError, LocalInferenceGateway
from ekta_runtime.inference_api import create_inference_router


class FakeProviderHandler(BaseHTTPRequestHandler):
    received = []
    delay_get_seconds = 0.0
    fail_get_status = None

    def log_message(self, format, *args):
        return

    def _send(self, status, payload, headers=None):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        for key, value in (headers or {}).items():
            self.send_header(key, value)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/tags":
            if type(self).delay_get_seconds:
                time.sleep(type(self).delay_get_seconds)
            failure_status = type(self).fail_get_status
            if failure_status is not None:
                type(self).fail_get_status = None
                return self._send(failure_status, {"error": "simulated provider failure"})
            return self._send(200, {"models": [{"name": "qwen3:4b", "size": 1024, "digest": "abc"}]})
        if self.path == "/v1/models":
            return self._send(200, {"data": [{"id": "local-model", "owned_by": "local"}]})
        if self.path == "/redirect":
            return self._send(302, {}, {"Location": "http://example.com/"})
        return self._send(404, {"error": "not found"})

    def do_POST(self):
        length = int(self.headers.get("content-length", "0"))
        payload = json.loads(self.rfile.read(length).decode("utf-8"))
        type(self).received.append((self.path, payload))
        if payload.get("model") == "missing-model":
            return self._send(404, {"error": "model not found"})
        if self.path == "/api/chat":
            return self._send(200, {
                "message": {"role": "assistant", "content": "سلام از مدل محلی"},
                "done": True,
                "prompt_eval_count": 12,
                "eval_count": 8,
            })
        if self.path == "/v1/chat/completions":
            return self._send(200, {
                "choices": [{"message": {"role": "assistant", "content": "hello local"}, "finish_reason": "stop"}],
                "usage": {"prompt_tokens": 4, "completion_tokens": 3},
            })
        return self._send(404, {"error": "not found"})


class LocalInferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        FakeProviderHandler.received = []
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), FakeProviderHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def test_provider_status_does_not_probe_or_download(self):
        gateway = LocalInferenceGateway({"ollama": self.base_url})
        result = gateway.provider_status()
        ollama = next(item for item in result["providers"] if item["provider_id"] == "ollama")
        self.assertTrue(ollama["configured"])
        self.assertEqual(ollama["status"], "not_probed")
        self.assertFalse(ollama["automatic_download"])
        self.assertFalse(ollama["automatic_execution"])

    def test_rejects_remote_host_and_https(self):
        for endpoint in ("http://example.com:11434", "https://127.0.0.1:11434", "http://localhost:11434"):
            gateway = LocalInferenceGateway({"ollama": endpoint})
            with self.assertRaises(InferenceError):
                gateway.list_models("ollama")

    def test_blocks_provider_redirects(self):
        gateway = LocalInferenceGateway({"ollama": self.base_url})
        with self.assertRaisesRegex(InferenceError, "redirects are blocked"):
            gateway._request("ollama", "/redirect")

    def test_formats_ipv6_loopback_endpoint(self):
        self.assertEqual(
            LocalInferenceGateway._validate_base_url("http://[::1]:11434"),
            "http://[::1]:11434",
        )

    def test_lists_ollama_models(self):
        gateway = LocalInferenceGateway({"ollama": self.base_url})
        result = gateway.list_models("ollama")
        self.assertEqual(result["models"][0]["id"], "qwen3:4b")

    def test_lists_llama_cpp_models(self):
        gateway = LocalInferenceGateway({"llama_cpp": self.base_url})
        result = gateway.list_models("llama_cpp")
        self.assertEqual(result["models"][0]["id"], "local-model")

    def test_ollama_chat_is_non_streaming_and_returns_usage(self):
        FakeProviderHandler.received = []
        gateway = LocalInferenceGateway({"ollama": self.base_url})
        result = gateway.chat("ollama", "qwen3:4b", [{"role": "user", "content": "سلام"}], max_tokens=64)
        self.assertEqual(result["content"], "سلام از مدل محلی")
        path, payload = FakeProviderHandler.received[-1]
        self.assertEqual(path, "/api/chat")
        self.assertFalse(payload["stream"])
        self.assertEqual(payload["options"]["num_predict"], 64)

    def test_llama_cpp_chat(self):
        gateway = LocalInferenceGateway({"llama_cpp": self.base_url})
        result = gateway.chat("llama_cpp", "local-model", [{"role": "user", "content": "hello"}])
        self.assertEqual(result["content"], "hello local")

    def test_rejects_invalid_chat_payload_before_request(self):
        gateway = LocalInferenceGateway({"ollama": self.base_url})
        with self.assertRaises(InferenceError):
            gateway.chat("ollama", "qwen3:4b", [{"role": "tool", "content": "run this"}])
        with self.assertRaises(InferenceError):
            gateway.chat("ollama", "qwen3:4b", [{"role": "assistant", "content": "no user message"}])

    def test_api_is_loopback_only_and_exposes_providers(self):
        app = FastAPI()
        app.include_router(create_inference_router(LocalInferenceGateway({"ollama": self.base_url})))
        local_client = TestClient(app, client=("127.0.0.1", 12345))
        self.assertEqual(local_client.get("/api/v1/ai/providers").status_code, 200)
        remote_client = TestClient(app, client=("10.0.0.5", 12345))
        self.assertEqual(remote_client.get("/api/v1/ai/providers").status_code, 403)

    def test_api_chat_route(self):
        app = FastAPI()
        app.include_router(create_inference_router(LocalInferenceGateway({"ollama": self.base_url})))
        client = TestClient(app, client=("127.0.0.1", 12345))
        response = client.post("/api/v1/ai/chat", json={
            "provider_id": "ollama",
            "model": "qwen3:4b",
            "messages": [{"role": "user", "content": "سلام"}],
        })
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(response.json()["content"], "سلام از مدل محلی")

    def test_platform_chat_route_uses_provider_neutral_gateway(self):
        app = FastAPI()
        app.include_router(create_inference_router(LocalInferenceGateway({"ollama": self.base_url})))
        client = TestClient(app, client=("127.0.0.1", 12345))
        response = client.post("/api/v1/ai/platform/chat", json={
            "provider_id": "ollama",
            "model": "qwen3:4b",
            "messages": [{"role": "user", "content": "سلام"}],
            "temperature": 0.2,
            "max_tokens": 64,
        })
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(response.json()["routing"], "model_gateway")
        self.assertEqual(response.json()["locality"], "local_only")
        self.assertEqual(response.json()["content"], "سلام از مدل محلی")

    def test_platform_chat_route_is_loopback_only(self):
        app = FastAPI()
        app.include_router(create_inference_router(LocalInferenceGateway({"ollama": self.base_url})))
        remote = TestClient(app, client=("10.0.0.5", 12345))
        response = remote.post("/api/v1/ai/platform/chat", json={
            "provider_id": "ollama",
            "model": "qwen3:4b",
            "messages": [{"role": "user", "content": "hello"}],
        })
        self.assertEqual(response.status_code, 403)

    def test_api_rejects_extra_fields_and_unknown_provider(self):
        app = FastAPI()
        app.include_router(create_inference_router(LocalInferenceGateway({"ollama": self.base_url})))
        client = TestClient(app, client=("127.0.0.1", 12345))
        response = client.post("/api/v1/ai/chat", json={
            "provider_id": "ollama",
            "model": "qwen3:4b",
            "messages": [{"role": "user", "content": "hi"}],
            "execute_tools": True,
        })
        self.assertEqual(response.status_code, 422)
        self.assertEqual(client.get("/api/v1/ai/models/unknown").status_code, 404)


    def test_agent_inference_uses_registered_agent_and_marks_output_untrusted(self):
        FakeProviderHandler.received = []
        service = AgentInferenceService(ROOT, LocalInferenceGateway({"ollama": self.base_url}))
        result = service.infer(
            provider_id="ollama",
            model="qwen3:4b",
            objective="Inspect the local runtime integration boundary.",
            preferred_agent_id="ekta.orchestrator",
            max_tokens=64,
        )
        self.assertEqual(result["status"], "INFERENCE_COMPLETED")
        self.assertEqual(result["agent_id"], "ekta.orchestrator")
        self.assertEqual(result["output_trust"], "UNTRUSTED")
        self.assertFalse(result["execution_enabled"])
        self.assertFalse(result["tools_invoked"])
        self.assertFalse(result["side_effects"])
        path, payload = FakeProviderHandler.received[-1]
        self.assertEqual(path, "/api/chat")
        self.assertEqual([item["role"] for item in payload["messages"]], ["system", "user"])
        self.assertIn("must not claim to access files", payload["messages"][0]["content"])
        self.assertEqual(payload["messages"][1]["content"], "Inspect the local runtime integration boundary.")

    def test_agent_inference_blocks_unregistered_agent_without_provider_call(self):
        FakeProviderHandler.received = []
        service = AgentInferenceService(ROOT, LocalInferenceGateway({"ollama": self.base_url}))
        result = service.infer(
            provider_id="ollama",
            model="qwen3:4b",
            objective="Inspect a task.",
            preferred_agent_id="ekta.not-registered",
        )
        self.assertEqual(result["status"], "BLOCKED")
        self.assertFalse(result["tools_invoked"])
        self.assertEqual(FakeProviderHandler.received, [])

    def test_agent_inference_api_route_is_loopback_only(self):
        app = FastAPI()
        gateway = LocalInferenceGateway({"ollama": self.base_url})
        app.include_router(create_inference_router(gateway, root=ROOT))
        client = TestClient(app, client=("127.0.0.1", 12345))
        response = client.post("/api/v1/ai/agent/infer", json={
            "provider_id": "ollama",
            "model": "qwen3:4b",
            "objective": "Inspect the inference boundary.",
            "preferred_agent_id": "ekta.orchestrator",
        })
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(response.json()["status"], "INFERENCE_COMPLETED")
        remote = TestClient(app, client=("10.0.0.5", 12345))
        denied = remote.post("/api/v1/ai/agent/infer", json={
            "provider_id": "ollama", "model": "qwen3:4b", "objective": "Inspect."
        })
        self.assertEqual(denied.status_code, 403)

    def test_agent_inference_api_rejects_extra_execution_fields(self):
        app = FastAPI()
        app.include_router(create_inference_router(LocalInferenceGateway({"ollama": self.base_url}), root=ROOT))
        client = TestClient(app, client=("127.0.0.1", 12345))
        response = client.post("/api/v1/ai/agent/infer", json={
            "provider_id": "ollama",
            "model": "qwen3:4b",
            "objective": "Inspect safely.",
            "execute_tools": True,
        })
        self.assertEqual(response.status_code, 422)


    def test_provider_http_failure_is_reported(self):
        FakeProviderHandler.fail_get_status = 503
        gateway = LocalInferenceGateway({"ollama": self.base_url})
        with self.assertRaisesRegex(InferenceError, "HTTP 503"):
            gateway.list_models("ollama")

    def test_provider_timeout_is_reported(self):
        FakeProviderHandler.delay_get_seconds = 1.2
        gateway = LocalInferenceGateway({"ollama": self.base_url}, timeout=1.0)
        try:
            with self.assertRaisesRegex(InferenceError, "unavailable"):
                gateway.list_models("ollama")
        finally:
            FakeProviderHandler.delay_get_seconds = 0.0

    def test_unavailable_local_provider_is_reported(self):
        with socket.socket() as probe:
            probe.bind(("127.0.0.1", 0))
            unused_port = probe.getsockname()[1]
        gateway = LocalInferenceGateway({"ollama": f"http://127.0.0.1:{unused_port}"}, timeout=1.0)
        with self.assertRaisesRegex(InferenceError, "unavailable"):
            gateway.list_models("ollama")

    def test_missing_local_model_is_reported(self):
        gateway = LocalInferenceGateway({"ollama": self.base_url})
        with self.assertRaisesRegex(InferenceError, "HTTP 404"):
            gateway.chat("ollama", "missing-model", [{"role": "user", "content": "hello"}])


if __name__ == "__main__":
    unittest.main()
