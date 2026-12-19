from __future__ import annotations
import hashlib, json, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
from tools import polyglot_acquire as acquire
from tools import polyglot_probe as probe
ROOT = Path(__file__).resolve().parents[1]

class FakeResponse:
    def __init__(self, payload: bytes, url: str = "https://doc.rust-lang.org/book/"):
        self.payload, self.offset = payload, 0
        self.headers = {"Content-Length": str(len(payload))}
        self.url = url
    def __enter__(self): return self
    def __exit__(self, *args): return False
    def geturl(self): return self.url
    def read(self, size=-1):
        if size < 0: size = len(self.payload)
        result = self.payload[self.offset:self.offset + size]
        self.offset += len(result)
        return result

class FakeOpener:
    def __init__(self, response): self.response = response
    def open(self, request, timeout=0): return self.response

class AcquisitionTests(unittest.TestCase):
    def test_catalog_has_all_five_languages_and_curated_docs(self):
        data = acquire.load_catalog(ROOT / "catalog" / "sources.json")
        self.assertEqual({x["language"].lower() for x in data["toolchains"]}, {"rust","go","r","python","php"})
        self.assertGreaterEqual(len(data["artifacts"]), 20)
    def test_rejects_non_https_unlisted_and_credential_urls(self):
        hosts = {"doc.rust-lang.org"}
        for url in ("http://doc.rust-lang.org/book/", "https://evil.invalid/", "https://u:p@doc.rust-lang.org/"):
            with self.subTest(url=url), self.assertRaises(acquire.AcquisitionError):
                acquire.validate_url(url, hosts)
    def test_download_writes_sha256_receipt(self):
        payload = b"documentation fixture"
        item = {"id":"test-doc","url":"https://doc.rust-lang.org/book/","kind":"documentation"}
        with tempfile.TemporaryDirectory() as temp:
            with patch.object(acquire.urllib.request, "build_opener", return_value=FakeOpener(FakeResponse(payload))):
                result = acquire.download(item, Path(temp), {"doc.rust-lang.org"}, 1024, 5)
            self.assertEqual(result["status"], "DOWNLOADED")
            self.assertEqual(result["sha256"], hashlib.sha256(payload).hexdigest())
    def test_hash_mismatch_does_not_promote_file(self):
        item = {"id":"bad-release","url":"https://doc.rust-lang.org/book/","kind":"release","sha256":"0"*64}
        with tempfile.TemporaryDirectory() as temp:
            with patch.object(acquire.urllib.request, "build_opener", return_value=FakeOpener(FakeResponse(b"bad"))):
                with self.assertRaises(acquire.AcquisitionError):
                    acquire.download(item, Path(temp), {"doc.rust-lang.org"}, 1024, 5)
            self.assertFalse((Path(temp)/"artifacts"/"bad-release.bin").exists())
            self.assertEqual(list((Path(temp)/"artifacts").glob("*.part")), [])
    def test_size_limit_is_enforced(self):
        item = {"id":"large-doc","url":"https://doc.rust-lang.org/book/","kind":"documentation"}
        with tempfile.TemporaryDirectory() as temp:
            with patch.object(acquire.urllib.request, "build_opener", return_value=FakeOpener(FakeResponse(b"12345"))):
                with self.assertRaises(acquire.AcquisitionError):
                    acquire.download(item, Path(temp), {"doc.rust-lang.org"}, 4, 5)

    def test_acquire_writes_parseable_manifest(self):
        catalog = acquire.load_catalog(ROOT / "catalog" / "sources.json")
        catalog["artifacts"] = catalog["artifacts"][:1]
        fake = {"id": "rust-book", "status": "DOWNLOADED", "sha256": "a" * 64, "size_bytes": 10}
        with tempfile.TemporaryDirectory() as temp:
            with patch.object(acquire, "download", return_value=fake):
                acquire.acquire(catalog, Path(temp), "docs", 1024, 1024, 5)
            parsed = json.loads((Path(temp) / "acquisition-manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(len(parsed["results"]), 1)
            self.assertEqual(parsed["results"][0]["status"], "DOWNLOADED")

class ProbeTests(unittest.TestCase):
    def test_doctor_reports_exact_five_languages(self):
        self.assertEqual([x["language"] for x in probe.doctor()["toolchains"]], list(probe.LANGUAGES))
    def test_python_smoke(self):
        self.assertEqual(probe.smoke("python")["status"], "PASS")
    def test_unknown_language_rejected(self):
        with self.assertRaises(ValueError): probe.smoke("javascript")

if __name__ == "__main__": unittest.main()
