import hashlib, json, tarfile, tempfile, unittest, zipfile
from pathlib import Path
from unittest.mock import patch
from resource_engine import ResourceError, load_manifest, plan, acquire, verify, extract_archive, blob, download

class Response:
    def __init__(self, data, status=200, headers=None): self.data=data; self.status=status; self.headers=headers or {}
    def __enter__(self): return self
    def __exit__(self, *args): return False
    def getcode(self): return self.status
    def read(self, n): chunk=self.data[:n]; self.data=self.data[n:]; return chunk

class ResourceEngineTests(unittest.TestCase):
    def item(self, body=b"payload"):
        return {"id":"doc-1","kind":"document","url":"https://example.test/doc.bin","expected_sha256":hashlib.sha256(body).hexdigest(),"max_bytes":1000,"approved_for_local_acquisition":True,"license_reviewed":True,"license_review_note":"Reviewed for local archival."}
    def manifest(self, td, items):
        p=Path(td)/"manifest.json"; p.write_text(json.dumps({"schema_version":"1.0.0","resources":items})); return p
    def test_duplicate_ids_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(ResourceError): load_manifest(self.manifest(td,[self.item(),self.item()]))
    def test_unreviewed_entry_blocked(self):
        with tempfile.TemporaryDirectory() as td:
            item=self.item(); item["approved_for_local_acquisition"]=False
            self.assertEqual(plan(load_manifest(self.manifest(td,[item])),Path(td)/"cache")["resources"][0]["status"],"REVIEW_REQUIRED")
    def test_acquire_sha_cache_and_verify(self):
        body=b"payload"
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)/"cache"; item=self.item(body)
            with patch("resource_engine.urllib.request.urlopen",return_value=Response(body,headers={"Content-Length":str(len(body))})):
                result=acquire(load_manifest(self.manifest(td,[item])),root)
            self.assertEqual(result["counts"]["ACQUIRED"],1)
            self.assertEqual(result["payload_bytes"]["acquired"],len(body))
            self.assertEqual(result["payload_bytes"]["reused_from_cache"],0)
            self.assertEqual(blob(root,item["expected_sha256"]).read_bytes(),body)
            with patch("resource_engine.urllib.request.urlopen",side_effect=AssertionError("cache should prevent a second transfer")):
                second=acquire(load_manifest(self.manifest(td,[item])),root)
            self.assertEqual(second["counts"]["CACHED"],1)
            self.assertEqual(second["payload_bytes"]["acquired"],0)
            self.assertEqual(second["payload_bytes"]["reused_from_cache"],len(body))
            self.assertTrue(verify(root)["verified"])
    def test_resume_range(self):
        body=b"abcdef"
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)/"cache"; stage=root/"staging"; stage.mkdir(parents=True)
            item=self.item(body); (stage/"doc-1.part").write_bytes(b"abc")
            (stage/"doc-1.resume.json").write_text(json.dumps({"url":item["url"],"etag":"v1"}))
            def fake(req,timeout=0):
                self.assertEqual(req.get_header("Range"),"bytes=3-")
                return Response(b"def",206,{"Content-Length":"3","Content-Range":"bytes 3-5/6","ETag":"v1"})
            with patch("resource_engine.urllib.request.urlopen",side_effect=fake):
                result=acquire({"schema_version":"1.0.0","resources":[item]},root)
            self.assertEqual(result["counts"]["ACQUIRED"],1)
            self.assertEqual(blob(root,item["expected_sha256"]).read_bytes(),body)

    def test_rate_limit_throttles_transfer_without_changing_content(self):
        body = b"payload"
        with tempfile.TemporaryDirectory() as td:
            root = Path(td) / "cache"
            item = self.item(body)
            response = Response(body, headers={"Content-Length": str(len(body))})
            with (
                patch("resource_engine.urllib.request.urlopen", return_value=response),
                patch("resource_engine.time.monotonic", side_effect=[0.0, 0.0]),
                patch("resource_engine.time.sleep") as sleep,
            ):
                digest, size = download(item, root, rate_limit_bps=1)
            self.assertEqual(digest, hashlib.sha256(body).hexdigest())
            self.assertEqual(size, len(body))
            sleep.assert_called_once_with(float(len(body)))

    def test_zip_path_traversal_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            z=Path(td)/"bad.zip"
            with zipfile.ZipFile(z,"w") as f: f.writestr("../escape.txt","x")
            with self.assertRaises(ResourceError): extract_archive(z,Path(td)/"out")
            self.assertFalse((Path(td)/"escape.txt").exists())
    def test_safe_tar_extraction(self):
        with tempfile.TemporaryDirectory() as td:
            src=Path(td)/"src"; src.mkdir(); (src/"a.txt").write_text("hello")
            archive=Path(td)/"safe.tar.gz"
            with tarfile.open(archive,"w:gz") as f: f.add(src,arcname="pkg")
            result=extract_archive(archive,Path(td)/"out")
            self.assertEqual(result["files"],1)
            self.assertEqual((Path(td)/"out/pkg/a.txt").read_text(),"hello")

if __name__ == "__main__": unittest.main()
