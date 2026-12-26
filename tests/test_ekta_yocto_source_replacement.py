import io,tarfile,tempfile,unittest
from pathlib import Path
from scripts.ekta_yocto_source_replacement import inspect_archive
class YoctoReplacementTests(unittest.TestCase):
    def test_accepts_expected_regular_files_and_symlinks(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"src.tar.gz"
            with tarfile.open(p,"w:gz") as t:
                for name,data in [("root/a",b"a"),("root/b",b"bb")]:
                    info=tarfile.TarInfo(name);info.size=len(data);t.addfile(info,io.BytesIO(data))
                link=tarfile.TarInfo("root/link");link.type=tarfile.SYMTYPE;link.linkname="a";t.addfile(link)
            r=inspect_archive(p,2,1);self.assertEqual(r["file_count"],2);self.assertEqual(r["symlink_count"],1)
    def test_rejects_file_count_mismatch(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"src.tar.gz"
            with tarfile.open(p,"w:gz") as t:
                info=tarfile.TarInfo("root/a");info.size=1;t.addfile(info,io.BytesIO(b"a"))
            with self.assertRaisesRegex(ValueError,"Expected 2 regular files"):inspect_archive(p,2,0)
if __name__=="__main__":unittest.main()
