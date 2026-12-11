import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "projects" / "uddf" / "runtime"))

from uddf_simulator import (  # noqa: E402
    ERROR, REQUEST, Frame, ProtocolError, decode_frame, encode_frame, transact
)


class FrameCodecTests(unittest.TestCase):
    def test_round_trip(self):
        frame = Frame(REQUEST, 7, {"command": "PING"})
        self.assertEqual(decode_frame(encode_frame(frame)), frame)

    def test_rejects_truncated_frame(self):
        with self.assertRaisesRegex(ProtocolError, "truncated"):
            decode_frame(b"UDDF")

    def test_rejects_checksum_mismatch(self):
        raw = bytearray(encode_frame(Frame(REQUEST, 1, {"command": "PING"})))
        raw[-1] ^= 0x01
        with self.assertRaisesRegex(ProtocolError, "checksum"):
            decode_frame(bytes(raw))

    def test_rejects_trailing_bytes(self):
        raw = encode_frame(Frame(REQUEST, 1, {"command": "PING"})) + b"X"
        with self.assertRaisesRegex(ProtocolError, "length"):
            decode_frame(raw)

    def test_rejects_unsupported_version(self):
        raw = bytearray(encode_frame(Frame(REQUEST, 1, {"command": "PING"})))
        raw[4] = 2
        # Recompute CRC so the version check is the first failing condition.
        import struct
        import zlib
        raw[-4:] = struct.pack(">I", zlib.crc32(raw[:-4]) & 0xFFFFFFFF)
        with self.assertRaisesRegex(ProtocolError, "version"):
            decode_frame(bytes(raw))


class VirtualDeviceTests(unittest.TestCase):
    def test_ping(self):
        result = transact("PING", 9)
        self.assertTrue(result["ok"])
        self.assertEqual(result["data"]["reply"], "PONG")

    def test_get_info(self):
        result = transact("GET_INFO")
        self.assertEqual(result["data"]["device_id"], "uddf.virtual.reference-001")

    def test_get_status(self):
        result = transact("GET_STATUS")
        self.assertEqual(result["data"]["state"], "READY")
        self.assertTrue(result["data"]["simulated"])

    def test_unknown_command_returns_error(self):
        from uddf_simulator import VirtualDevice
        response = VirtualDevice().handle(Frame(REQUEST, 4, {"command": "ERASE"}))
        self.assertEqual(response.message_type, ERROR)
        self.assertFalse(response.payload["ok"])


if __name__ == "__main__":
    unittest.main()
