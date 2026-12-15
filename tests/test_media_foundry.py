"""EKTA Media Foundry tests."""
import importlib.util, tempfile, unittest
from pathlib import Path
SPEC=importlib.util.spec_from_file_location("media_foundry",Path(__file__).resolve().parents[1]/"tools/media_foundry.py")
media=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(media)
class MediaFoundryTests(unittest.TestCase):
 def test_init(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/"p"; media.init(p,"test"); self.assertEqual(media.validate(p,media.load(p)),[])
 def test_init_refuses_overwrite(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/"p"; media.init(p,"test")
   with self.assertRaises(ValueError): media.init(p,"replacement")
 def test_ingest_deduplicates_and_hashes(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/"p"; src=Path(t)/"x.png"; src.write_bytes(b"fixture"); media.init(p,"test")
   a=media.ingest(p,src,"image"); b=media.ingest(p,src,"image")
   self.assertEqual(a["sha256"],b["sha256"]); self.assertEqual(len(media.load(p)["assets"]),1)
 def test_path_traversal(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/"p"; media.init(p,"test"); (Path(t)/"secret").write_text("x")
   d=media.load(p); d["assets"]=[{"asset_id":"x","kind":"document","path":"../secret"}]
   self.assertTrue(any("escapes project root" in e for e in media.validate(p,d)))
 def test_unknown_asset_and_bad_duration(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/"p"; media.init(p,"test"); d=media.load(p); d["timeline"]["video_clips"]=[{"asset_id":"missing","duration":0}]
   e=media.validate(p,d); self.assertTrue(any("unknown asset_id" in x for x in e)); self.assertTrue(any("positive" in x for x in e))
if __name__=="__main__": unittest.main()
