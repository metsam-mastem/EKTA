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


class VaultImportTests(unittest.TestCase):
    def test_rejects_traversal_paths(self):
        from tools.polyglot_vault_import import ImportErrorSafe, safe_payload
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(ImportErrorSafe):
                safe_payload(Path(temp), "../escape.bin")
            with self.assertRaises(ImportErrorSafe):
                safe_payload(Path(temp), r"..\\escape.bin")

    def test_import_docs_verifies_payload_hash_before_vault_write(self):
        from tools import polyglot_vault_import as importer
        payload = b"offline manual snapshot"
        digest = hashlib.sha256(payload).hexdigest()
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "artifacts").mkdir()
            (root / "artifacts" / "manual.bin").write_bytes(payload)
            manifest = {"schema_version":"1.0.0", "profile":"docs", "created_utc":"2026-12-20T00:00:00Z",
                "results":[{"id":"manual", "status":"DOWNLOADED", "sha256":digest,
                "size_bytes":len(payload), "url":"https://doc.rust-lang.org/book/", "license":"CC-BY-SA-4.0"}]}
            (root / "acquisition-manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            with patch.object(importer, "import_one", return_value={"artifact_id":"sha256:"+"a"*64,"total_bytes":len(payload)}) as mocked:
                result = importer.import_docs(Path(temp) / "vault", root, "test-provider")
            self.assertEqual(len(result), 1)
            mocked.assert_called_once()

    def test_hash_mismatch_blocks_vault_write(self):
        from tools import polyglot_vault_import as importer
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            (root/"artifacts").mkdir()
            (root/"artifacts"/"manual.bin").write_bytes(b"bad")
            manifest={"schema_version":"1.0.0","profile":"docs","results":[{"id":"manual","status":"DOWNLOADED",
                "sha256":"0"*64,"size_bytes":3,"url":"https://doc.rust-lang.org/book/","license":"CC-BY-SA-4.0"}]}
            (root/"acquisition-manifest.json").write_text(json.dumps(manifest),encoding="utf-8")
            with patch.object(importer, "import_one") as mocked:
                with self.assertRaises(importer.ImportErrorSafe):
                    importer.import_docs(Path(temp)/"vault",root,"test")
                mocked.assert_not_called()

    def test_import_sources_verifies_archive_and_preserves_license_review(self):
        from tools import polyglot_vault_import as importer
        payload = b"pinned repository tarball"
        digest = hashlib.sha256(payload).hexdigest()
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "repositories").mkdir()
            (root / "repositories" / "pyo3.tar.gz").write_bytes(payload)
            manifest = {"schema_version":"1.0.0", "results":[
                {"id":"pyo3", "status":"DOWNLOADED", "archive":"repositories/pyo3.tar.gz",
                 "bytes":len(payload), "sha256":digest, "html_url":"https://github.com/PyO3/pyo3",
                 "commit":"a"*40, "license_spdx":"MIT OR Apache-2.0", "license_review":"REQUIRED"},
                {"id":"large", "status":"SKIPPED_REPOSITORY_SIZE"}]}
            (root / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            with patch.object(importer, "import_one", return_value={"artifact_id":"sha256:"+"b"*64,"total_bytes":len(payload)}) as mocked:
                result = importer.import_sources(Path(temp) / "vault", root, "test-provider")
            self.assertEqual(len(result), 1)
            self.assertEqual(result[0]["license_review"], "REQUIRED")
            mocked.assert_called_once()


    def test_real_vault_round_trip_imports_docs_and_source_archive(self):
        from tools import polyglot_vault_import as importer
        with tempfile.TemporaryDirectory() as temp:
            base=Path(temp); vault=base/"vault"; docs=base/"docs"; sources=base/"sources"
            importer.offline_vault.init_vault(vault)
            (docs/"artifacts").mkdir(parents=True)
            doc=b"manual fixture"; doc_hash=hashlib.sha256(doc).hexdigest()
            (docs/"artifacts"/"manual.bin").write_bytes(doc)
            (docs/"acquisition-manifest.json").write_text(json.dumps({"schema_version":"1.0.0","profile":"docs","created_utc":"2026-12-20T00:00:00Z","results":[{"id":"manual","status":"DOWNLOADED","sha256":doc_hash,"size_bytes":len(doc),"url":"https://doc.rust-lang.org/book/","license":"CC-BY-SA-4.0"}]}),encoding="utf-8")
            (sources/"repositories").mkdir(parents=True)
            archive=b"source archive fixture"; archive_hash=hashlib.sha256(archive).hexdigest()
            (sources/"repositories"/"repo.tar.gz").write_bytes(archive)
            (sources/"manifest.json").write_text(json.dumps({"schema_version":"1.0.0","results":[{"id":"repo","status":"DOWNLOADED","archive":"repositories/repo.tar.gz","bytes":len(archive),"sha256":archive_hash,"html_url":"https://github.com/example/repo","commit":"a"*40,"license_spdx":"MIT","license_review":"REQUIRED"}]}),encoding="utf-8")
            importer.import_docs(vault,docs,"test")
            importer.import_sources(vault,sources,"test")
            self.assertEqual(importer.offline_vault.verify_vault(vault),[])
            records=importer.offline_vault.list_artifacts(vault)
            self.assertEqual(len(records),2)
            self.assertTrue(all(x["license"]["review_status"]=="REVIEW_REQUIRED" for x in records))
            self.assertTrue(all(x["license"]["distribution"]=="LOCAL_ONLY" for x in records))
