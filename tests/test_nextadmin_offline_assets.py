import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
APP = ROOT / "apps" / "nextadmin-offline"


class NextAdminOfflineAssetsTests(unittest.TestCase):
    def test_shell_references_local_runtime_assets(self):
        html = (APP / "index.html").read_text(encoding="utf-8")
        self.assertIn("./styles.css", html)
        self.assertIn("./app.js", html)
        self.assertIn("./manifest.webmanifest", html)

    def test_service_worker_caches_all_shell_assets(self):
        worker = (APP / "sw.js").read_text(encoding="utf-8")
        for asset in ("index.html", "styles.css", "app.js", "manifest.webmanifest"):
            self.assertIn(asset, worker)

    def test_stylesheet_has_no_required_remote_font_import(self):
        css = (APP / "styles.css").read_text(encoding="utf-8")
        self.assertNotIn("@import url('http", css)
        self.assertIn("Vazirmatn,system-ui,sans-serif", css)

    def test_blog_category_filter_is_wired(self):
        js = (APP / "app.js").read_text(encoding="utf-8")
        self.assertIn('input.addEventListener("input"', js)
        self.assertIn("item.hidden=", js)

    def test_all_primary_routes_are_declared(self):
        js = (APP / "app.js").read_text(encoding="utf-8")
        for route in ("home", "studio", "services", "products", "clients", "contact", "search", "changelog", "languages", "blog", "course", "glossary", "cheatsheets", "manuals", "paths", "interviews", "mcp", "sources", "offline"):
            self.assertIn(route + ":", js)

    def test_course_catalog_has_twenty_phases(self):
        js = (APP / "app.js").read_text(encoding="utf-8")
        match = __import__("re").search(r'phases:\\[(.*?)\\]', js)
        self.assertIsNotNone(match)
        self.assertEqual(match.group(1).count('"'), 40)

    def test_mcp_probe_is_read_only_and_schema_first(self):
        probe = (ROOT / "scripts" / "nextadmin_mcp_probe.py").read_text(encoding="utf-8")
        self.assertIn("streamable_http_client", probe)
        self.assertIn("session.list_tools", probe)
        self.assertIn("READ_ONLY_TOOLS", probe)
        self.assertIn("inventoryComplete", probe)

    def test_upstream_submodule_is_registered(self):
        modules = (ROOT / ".gitmodules").read_text(encoding="utf-8")
        self.assertIn("sources/repos/ai-engineering-from-scratch", modules)
        self.assertIn("https://github.com/rohitg00/ai-engineering-from-scratch.git", modules)


if __name__ == "__main__":
    unittest.main()
