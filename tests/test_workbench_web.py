from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "runtime" / "web"


class WorkbenchWebTests(unittest.TestCase):
    def test_workbench_assets_exist(self):
        for name in ("workbench.html", "workbench.css", "workbench.js"):
            with self.subTest(name=name):
                self.assertTrue((WEB / name).is_file())

    def test_workbench_has_dual_mode_navigation(self):
        page = (WEB / "workbench.html").read_text(encoding="utf-8")
        self.assertIn('href="/world"', page)
        self.assertIn('href="/workspace"', page)
        self.assertIn('id="repo-list"', page)
        self.assertIn('id="file-tree"', page)

    def test_repository_browser_is_read_only(self):
        script = (WEB / "workbench.js").read_text(encoding="utf-8")
        self.assertIn("api.github.com", script)
        self.assertIn("textContent", script)
        self.assertNotIn("eval(", script)
        self.assertNotIn("innerHTML", script)

    def test_runtime_route_is_registered(self):
        api = (ROOT / "runtime" / "ekta_runtime" / "api.py").read_text(encoding="utf-8")
        self.assertIn('WORKBENCH_PAGE = WEB_ROOT / "workbench.html"', api)
        self.assertIn('@app.get("/workbench"', api)


if __name__ == "__main__":
    unittest.main()
