import hashlib,json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from source_fetcher import load_registry,select,select_batch,safe_id,download_to_file,AcquisitionError,acquire
class FakeResponse:
 def __init__(self,chunks,headers=None):self.chunks=list(chunks);self.headers=headers or {}
 def __enter__(self):return self
 def __exit__(self,*args):return False
 def read(self,n):return self.chunks.pop(0) if self.chunks else b""
class Tests(unittest.TestCase):
 def test_safe_id(self):self.assertEqual(safe_id("a/b:c"),"a_b_c")
 def test_profile(self):
  d={"repositories":[{"id":"b","repo":"o/b","tier":"P1"},{"id":"a","repo":"o/a","tier":"P0"}],"profiles":{"core":["a"]}}
  self.assertEqual([x["id"] for x in select(d,"core")],["a"])
  d["profiles"]["large"]=["b"];self.assertEqual([x["id"] for x in select(d,"large")],["b"])
 def test_pinned_commit_is_used_without_resolving_branch(self):
  with tempfile.TemporaryDirectory() as td:
   pinned="a"*40
   with patch("source_fetcher.get_json",return_value={"size":1,"license":None,"default_branch":"main","html_url":"https://github.com/org/repo"}) as mocked:
    result=acquire({"id":"p","repo":"org/repo","commit":pinned},Path(td),"token",10,True)
   self.assertEqual(result["commit"],pinned)
   self.assertEqual(result["status"],"DRY_RUN_METADATA_RESOLVED")
   self.assertEqual(mocked.call_count,1)
 def test_batch_offsets_cover_disjoint_slices(self):
  d={"repositories":[{"id":str(i),"repo":f"org/r{i}","tier":"P0"} for i in range(45)],"profiles":{"core":[str(i) for i in range(45)]}}
  a=select_batch(d,"core",0,20);b=select_batch(d,"core",20,20);c=select_batch(d,"core",40,20)
  self.assertEqual(len(a),20);self.assertEqual(len(b),20);self.assertEqual(len(c),5)
  self.assertEqual(len({x["id"] for x in a+b+c}),45)
 def test_duplicate(self):
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/"r.json";p.write_text(json.dumps({"repositories":[{"id":"a","repo":"o/a"},{"id":"b","repo":"o/a"}]}))
   with self.assertRaises(AcquisitionError):load_registry(p)
 def test_streamed_hash(self):
  with tempfile.TemporaryDirectory() as td:
   dest=Path(td)/"repo.tar.gz"
   with patch("source_fetcher.urllib.request.urlopen",return_value=FakeResponse([b"abc",b"def",b""])):
    size,digest=download_to_file("https://example.invalid/archive",dest,16)
   self.assertEqual(size,6);self.assertEqual(digest,hashlib.sha256(b"abcdef").hexdigest());self.assertEqual(dest.read_bytes(),b"abcdef")
 def test_stream_cap_and_partial_cleanup(self):
  with tempfile.TemporaryDirectory() as td:
   dest=Path(td)/"repo.tar.gz"
   with patch("source_fetcher.urllib.request.urlopen",return_value=FakeResponse([b"1234",b"5678",b""])):
    with self.assertRaises(AcquisitionError):download_to_file("https://example.invalid/archive",dest,5)
   self.assertFalse(dest.exists());self.assertFalse(dest.with_suffix(".tar.gz.part").exists())
if __name__=="__main__":unittest.main()
