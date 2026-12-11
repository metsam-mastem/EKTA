import json
import unittest
from unittest.mock import patch

from ekta_runtime.telegram_connector import (
    TelegramAPIError,
    TelegramClient,
    TelegramTransportError,
)


class FakeResponse:
    def __init__(self, payload):
        self.payload = json.dumps(payload).encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return False

    def read(self):
        return self.payload


class TelegramClientTests(unittest.TestCase):
    def setUp(self):
        self.client = TelegramClient("test-token")

    def test_requires_token(self):
        with patch.dict("os.environ", {}, clear=True):
            with self.assertRaises(ValueError):
                TelegramClient()

    @patch("ekta_runtime.telegram_connector.urllib.request.urlopen")
    def test_get_me_returns_bot_metadata(self, urlopen):
        urlopen.return_value = FakeResponse(
            {"ok": True, "result": {"id": 123, "is_bot": True, "username": "sample_bot"}}
        )
        self.assertEqual(self.client.get_me()["username"], "sample_bot")

    @patch("ekta_runtime.telegram_connector.urllib.request.urlopen")
    def test_get_updates_passes_offset_and_timeout(self, urlopen):
        urlopen.return_value = FakeResponse({"ok": True, "result": [{"update_id": 8}]})
        self.assertEqual(self.client.get_updates(offset=8, timeout=10), [{"update_id": 8}])
        request = urlopen.call_args.args[0]
        self.assertIn("/getUpdates", request.full_url)
        self.assertEqual(json.loads(request.data), {"timeout": 10, "offset": 8})

    @patch("ekta_runtime.telegram_connector.urllib.request.urlopen")
    def test_long_poll_request_timeout_covers_server_timeout(self, urlopen):
        urlopen.return_value = FakeResponse({"ok": True, "result": []})
        self.client.get_updates(timeout=50)
        self.assertGreaterEqual(urlopen.call_args.kwargs["timeout"], 55)

    @patch("ekta_runtime.telegram_connector.urllib.request.urlopen")
    def test_send_message_is_blocked_without_explicit_approval(self, urlopen):
        with self.assertRaises(PermissionError):
            self.client.send_message(123, "hello")
        urlopen.assert_not_called()

    @patch("ekta_runtime.telegram_connector.urllib.request.urlopen")
    def test_send_message_sends_after_explicit_approval(self, urlopen):
        urlopen.return_value = FakeResponse(
            {"ok": True, "result": {"message_id": 7, "chat": {"id": 123}, "text": "hello"}}
        )
        result = self.client.send_message(123, "hello", approved=True)
        self.assertEqual(result["message_id"], 7)
        request = urlopen.call_args.args[0]
        self.assertIn("/sendMessage", request.full_url)
        self.assertEqual(json.loads(request.data), {"chat_id": 123, "text": "hello"})

    @patch("ekta_runtime.telegram_connector.urllib.request.urlopen")
    def test_api_error_is_reported_without_echoing_token(self, urlopen):
        urlopen.return_value = FakeResponse(
            {"ok": False, "error_code": 401, "description": "Unauthorized"}
        )
        with self.assertRaises(TelegramAPIError) as caught:
            self.client.get_me()
        self.assertEqual(caught.exception.error_code, 401)
        self.assertNotIn("test-token", str(caught.exception))

    def test_rejects_invalid_long_poll_timeout(self):
        with self.assertRaises(ValueError):
            self.client.get_updates(timeout=51)

    def test_rejects_empty_message(self):
        with self.assertRaises(ValueError):
            self.client.send_message(123, "  ", approved=True)

    @patch("ekta_runtime.telegram_connector.urllib.request.urlopen")
    def test_rejects_invalid_json_response(self, urlopen):
        class InvalidResponse(FakeResponse):
            def __init__(self):
                self.payload = b"not-json"

        urlopen.return_value = InvalidResponse()
        with self.assertRaises(TelegramTransportError):
            self.client.get_me()


if __name__ == "__main__":
    unittest.main()
