import hashlib
import tempfile
import unittest
from pathlib import Path
from dropbox_uploader import dropbox_content_hash, sha256_file


class DropboxHashTests(unittest.TestCase):
    def test_content_hash_matches_single_block_algorithm(self):
        data = b"EKTA Dropbox content hash test"
        expected = hashlib.sha256(hashlib.sha256(data).digest()).hexdigest()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.bin"
            path.write_bytes(data)
            self.assertEqual(dropbox_content_hash(path), expected)

    def test_empty_file_content_hash(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "empty.bin"
            path.write_bytes(b"")
            self.assertEqual(
                dropbox_content_hash(path),
                hashlib.sha256(b"").hexdigest(),
            )

    def test_sha256_is_standard_file_digest(self):
        data = b"sha256-check"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.bin"
            path.write_bytes(data)
            self.assertEqual(sha256_file(path), hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    unittest.main()
