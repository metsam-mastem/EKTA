import importlib.util, pathlib, tempfile, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("vide",ROOT/"runtime"/"vide.py")
vide=importlib.util.module_from_spec(spec); spec.loader.exec_module(vide)

class VIDECoreTests(unittest.TestCase):
    def test_features(self):
        result=vide.features("Grid grid typography color")
        self.assertEqual(result["words"],4)
        self.assertEqual(result["unique_terms"],3)
        self.assertEqual(result["top_terms"][0],"grid")
    def test_reject_non_http(self):
        with self.assertRaises(ValueError): vide.valid_public_url("file:///etc/passwd")
    def test_reject_localhost(self):
        with self.assertRaises(ValueError): vide.valid_public_url("http://localhost/admin")
    def test_source_registration_is_idempotent(self):
        with tempfile.TemporaryDirectory() as d:
            db=vide.connect(str(pathlib.Path(d)/"db.sqlite"))
            one=vide.add_url(db,"https://example.com")
            two=vide.add_url(db,"https://example.com")
            self.assertEqual(one,two)
            self.assertEqual(db.execute("select count(*) from sources").fetchone()[0],1)
    def test_asset_and_note(self):
        with tempfile.TemporaryDirectory() as d:
            db=vide.connect(str(pathlib.Path(d)/"db.sqlite"))
            aid=vide.save_scrape(db,"https://example.com",{"data":{"markdown":"A design system","metadata":{"title":"Example"}}})
            db.execute("insert into notes(asset_id,note,created_at) values(?,?,?)",(aid,"test","now"))
            self.assertEqual(db.execute("select count(*) from notes").fetchone()[0],1)

if __name__=="__main__": unittest.main()
