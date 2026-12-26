import stat
import tempfile
import unittest
import zipfile
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.audit_archive import audit_archive


class ArchiveAuditTests(unittest.TestCase):
    def make_zip(self, entries, duplicate=False):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        path = Path(temp.name) / "fixture.zip"
        with zipfile.ZipFile(path, "w") as archive:
            for name, payload, mode in entries:
                info = zipfile.ZipInfo(name)
                if mode is not None:
                    info.external_attr = mode << 16
                archive.writestr(info, payload)
            if duplicate:
                archive.writestr("safe.txt", "second")
        return path

    def test_valid_archive_passes_and_hashes_members(self):
        path = self.make_zip([("safe/file.txt", b"hello", None)])
        result = audit_archive(path)
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["file_count"], 1)
        self.assertEqual(len(result["members"][0]["sha256"]), 64)

    def test_parent_traversal_fails(self):
        path = self.make_zip([("../escape.txt", b"x", None)])
        result = audit_archive(path)
        self.assertEqual(result["status"], "FAIL")
        self.assertIn("UNSAFE_PATH", {f["code"] for f in result["findings"]})

    def test_absolute_path_fails(self):
        path = self.make_zip([("/absolute.txt", b"x", None)])
        result = audit_archive(path)
        self.assertEqual(result["status"], "FAIL")
        self.assertIn("UNSAFE_PATH", {f["code"] for f in result["findings"]})

    def test_duplicate_member_fails(self):
        path = self.make_zip([("safe.txt", b"first", None)], duplicate=True)
        result = audit_archive(path)
        self.assertEqual(result["status"], "FAIL")
        self.assertEqual(result["duplicate_count"], 1)
        self.assertIn("DUPLICATE_MEMBER", {f["code"] for f in result["findings"]})

    def test_symlink_member_fails(self):
        path = self.make_zip([("link", b"target", stat.S_IFLNK | 0o777)])
        result = audit_archive(path)
        self.assertEqual(result["status"], "FAIL")
        self.assertIn("SYMLINK_MEMBER", {f["code"] for f in result["findings"]})


if __name__ == "__main__":
    unittest.main()
