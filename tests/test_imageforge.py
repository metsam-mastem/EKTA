from pathlib import Path
import tempfile
import unittest
try:
    from PIL import Image
except ImportError:
    Image=None
from ekta_runtime.imageforge import ImageForgeError, apply_effect, process_file

@unittest.skipIf(Image is None,"Pillow is an optional dependency")
class ImageForgeTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)
        self.source=self.root/"source.png"
        Image.new("RGBA",(96,80),(220,40,90,255)).save(self.source)
    def tearDown(self):
        self.temp.cleanup()
    def test_pixel_art_preserves_canvas_dimensions(self):
        result=apply_effect(Image.open(self.source).convert("RGBA"),"pixel-8bit",pixel_size=8,colors=8)
        self.assertEqual(result.size,(96,80))
    def test_gameboy_preset_runs(self):
        result=apply_effect(Image.open(self.source).convert("RGBA"),"gameboy")
        self.assertEqual(result.size,(96,80))
    def test_original_is_not_overwritten(self):
        with self.assertRaises(ImageForgeError):
            process_file(self.source,self.source)
    def test_output_and_provenance_report(self):
        output=self.root/"out.png"
        report=process_file(self.source,output)
        self.assertTrue(output.is_file())
        self.assertEqual(report["status"],"IMPLEMENTED")
        self.assertEqual(len(report["source_sha256"]),64)
    def test_existing_output_requires_overwrite(self):
        output=self.root/"out.png"; output.write_bytes(b"keep")
        with self.assertRaises(ImageForgeError):
            process_file(self.source,output)
if __name__=="__main__":
    unittest.main()
