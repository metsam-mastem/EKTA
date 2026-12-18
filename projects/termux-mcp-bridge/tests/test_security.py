import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SERVER = Path(__file__).parents[1] / "server.py"


class SafePathTests(unittest.TestCase):
    def load_module(self, home: Path):
        token_file = home / ".config/jaryan-termux-bridge/token"
        token_file.parent.mkdir(parents=True, exist_ok=True)
        token_file.write_text("test-token")
        with patch.dict(os.environ, {"HOME": str(home), "JARYAN_TOKEN_FILE": str(token_file)}):
            spec = importlib.util.spec_from_file_location("bridge_server_test", SERVER)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            return module

    def test_home_path_allowed(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            module = self.load_module(home)
            self.assertEqual(module.safe_path("notes.txt"), home / "notes.txt")

    def test_outside_path_denied(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp) / "home"
            home.mkdir()
            module = self.load_module(home)
            with self.assertRaises(PermissionError):
                module.safe_path("/etc/passwd")

    def test_symlink_escape_denied(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            home = root / "home"
            outside = root / "outside"
            home.mkdir()
            outside.mkdir()
            (home / "escape").symlink_to(outside, target_is_directory=True)
            module = self.load_module(home)
            with self.assertRaises(PermissionError):
                module.safe_path(str(home / "escape" / "secret.txt"))


if __name__ == "__main__":
    unittest.main()
