import json
import unittest

from runtime.ekta_qrx.core import QRXError, decode_envelope, encode_envelope


class QRXCoreTests(unittest.TestCase):
    def test_round_trip_binary(self):
        original = bytes(range(256)) * 4
        envelope = encode_envelope(original, compress=True)
        decoded, meta = decode_envelope(envelope)
        self.assertEqual(decoded, original)
        self.assertEqual(meta["size"], len(original))

    def test_tamper_detected(self):
        obj = json.loads(encode_envelope(b"hello"))
        obj["payload_b64"] = "d29ybGQ="
        with self.assertRaises(QRXError):
            decode_envelope(json.dumps(obj).encode())

    def test_reject_unknown_fields(self):
        obj = json.loads(encode_envelope(b"hello"))
        obj["command"] = "do-not-run"
        with self.assertRaises(QRXError):
            decode_envelope(json.dumps(obj).encode())

    def test_reject_excessive_declared_size(self):
        obj = json.loads(encode_envelope(b"hello"))
        obj["original_size"] = 10**9
        with self.assertRaises(QRXError):
            decode_envelope(json.dumps(obj).encode(), max_output=1024)


if __name__ == "__main__":
    unittest.main()
