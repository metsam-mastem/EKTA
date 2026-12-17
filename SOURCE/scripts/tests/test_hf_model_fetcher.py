import unittest
from types import SimpleNamespace
from hf_model_fetcher import preflight_size,safe_name
class ModelFetcherTests(unittest.TestCase):
 def test_safe_name(self): self.assertEqual(safe_name("org/model name"),"org_model_name")
 def test_size_preflight(self):
  siblings=[SimpleNamespace(rfilename="a.bin",size=100,lfs=None),SimpleNamespace(rfilename="b.bin",size=200,lfs=None)]
  self.assertEqual(preflight_size(siblings),(300,[]))
 def test_unknown_size_reported(self):
  siblings=[SimpleNamespace(rfilename="large.safetensors",size=None,lfs=None)]
  total,unknown=preflight_size(siblings)
  self.assertEqual(total,0);self.assertEqual(unknown,["large.safetensors"])
if __name__=="__main__": unittest.main()
