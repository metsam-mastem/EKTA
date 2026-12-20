import json
import unittest

from ekta_runtime.qr_response import (
    FastResponseRuntime,
    SQLiteReplayStore,
    create_signed_envelope,
)


class QRFastResponseTests(unittest.TestCase):
    def setUp(self):
        self.key = b"test-key-material-at-least-32-bytes-long"
        self.store = SQLiteReplayStore()
        self.calls = []
        self.runtime = FastResponseRuntime(
            keyring={"test-v1": self.key},
            handlers={"inventory.lookup": lambda data: self.calls.append(data) or {"found": True}},
            replay_store=self.store,
        )

    def tearDown(self):
        self.store.close()

    def envelope(self, **overrides):
        values = {
            "action_id": "inventory.lookup",
            "payload": {"sku": "PART-001"},
            "key_id": "test-v1",
            "key": self.key,
            "issued_at": 1000,
            "expires_at": 1120,
            "nonce": "nonce-000000000001",
        }
        values.update(overrides)
        return create_signed_envelope(**values)

    def test_valid_signed_action_executes_registered_handler(self):
        result = self.runtime.process(self.envelope(), now=1050)
        self.assertEqual(result["status"], "EXECUTED")
        self.assertEqual(result["result"], {"found": True})
        self.assertEqual(self.calls, [{"sku": "PART-001"}])

    def test_replay_is_rejected(self):
        payload = self.envelope()
        self.assertEqual(self.runtime.process(payload, now=1050)["status"], "EXECUTED")
        result = self.runtime.process(payload, now=1050)
        self.assertEqual(result, {"status": "REJECTED", "reason": "REPLAY_DETECTED"})

    def test_tampered_payload_fails_signature_validation(self):
        envelope = json.loads(self.envelope())
        envelope["payload"]["sku"] = "PART-999"
        result = self.runtime.process(json.dumps(envelope), now=1050)
        self.assertEqual(result["reason"], "SIGNATURE_MISMATCH")
        self.assertEqual(self.calls, [])

    def test_expired_envelope_is_rejected(self):
        result = self.runtime.process(self.envelope(), now=1200)
        self.assertEqual(result["reason"], "EXPIRED")

    def test_future_issued_envelope_is_rejected(self):
        result = self.runtime.process(
            self.envelope(issued_at=2000, expires_at=2120), now=1050
        )
        self.assertEqual(result["reason"], "ISSUED_IN_FUTURE")

    def test_unknown_action_does_not_execute(self):
        payload = self.envelope(action_id="system.execute")
        result = self.runtime.process(payload, now=1050)
        self.assertEqual(result["reason"], "ACTION_NOT_REGISTERED")
        self.assertEqual(self.calls, [])

    def test_external_url_is_not_opened(self):
        result = self.runtime.process("https://example.invalid/path", now=1050)
        self.assertEqual(result["status"], "REQUIRES_CONFIRMATION")
        self.assertFalse(result["network_accessed"])

    def test_oversized_input_is_rejected(self):
        small = FastResponseRuntime(
            keyring={"test-v1": self.key}, handlers={}, replay_store=self.store,
            max_payload_bytes=128,
        )
        self.assertEqual(
            small.process("https://example.invalid/" + ("x" * 200))["reason"],
            "PAYLOAD_TOO_LARGE",
        )

    def test_malformed_and_wrong_shape_inputs_are_rejected(self):
        self.assertEqual(self.runtime.process("{bad-json}")["reason"], "MALFORMED_JSON")
        self.assertEqual(
            self.runtime.process('{"version":1}')["reason"],
            "INVALID_ENVELOPE_SHAPE",
        )

    def test_duplicate_json_keys_are_rejected(self):
        payload = '{"version":1,"version":1}'
        self.assertEqual(
            self.runtime.process(payload)["reason"], "MALFORMED_JSON"
        )

    def test_noncanonical_nan_payload_does_not_crash_runtime(self):
        payload = (
            '{"version":1,"action_id":"inventory.lookup","issued_at":1000,'
            '"expires_at":1120,"nonce":"nonce-000000000003","payload":{"x":NaN},'
            '"key_id":"test-v1","signature":"' + ("0" * 64) + '"}'
        )
        self.assertEqual(
            self.runtime.process(payload, now=1050)["reason"],
            "NON_CANONICAL_PAYLOAD",
        )

    def test_boolean_version_is_not_accepted_as_integer_one(self):
        envelope = json.loads(self.envelope())
        envelope["version"] = True
        result = self.runtime.process(json.dumps(envelope), now=1050)
        self.assertEqual(result["reason"], "UNSUPPORTED_VERSION")

    def test_invalid_action_id_is_rejected_at_envelope_creation(self):
        with self.assertRaises(ValueError):
            create_signed_envelope(
                "System.Execute", {}, key_id="test-v1", key=self.key,
                issued_at=1000, expires_at=1100,
            )

    def test_expired_nonce_can_be_reused_after_pruning(self):
        self.assertTrue(self.store.consume("nonce-000000000002", 100, 50))
        self.assertTrue(self.store.consume("nonce-000000000002", 300, 200))


if __name__ == "__main__":
    unittest.main()
