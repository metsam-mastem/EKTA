from pathlib import Path
import unittest

from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "runtime" / "web"


class KnowledgeGraphExplorerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import sys
        sys.path.insert(0, str(ROOT / "runtime"))
        from ekta_runtime.api import app
        cls.client = TestClient(app)

    def test_graph_explorer_route_is_served(self):
        response = self.client.get("/knowledge-graph")
        self.assertEqual(response.status_code, 200)
        self.assertIn("EKTA Knowledge Graph Explorer", response.text)
        self.assertIn('id="graph-stage"', response.text)

    def test_graph_explorer_assets_are_served(self):
        for name, marker in (
            ("knowledge-graph.css", "--accent"),
            ("knowledge-graph.js", "/api/v1/graph"),
        ):
            with self.subTest(name=name):
                response = self.client.get("/assets/" + name)
                self.assertEqual(response.status_code, 200)
                self.assertIn(marker, response.text)

    def test_explorer_uses_existing_read_only_graph_api(self):
        response = self.client.get("/api/v1/graph")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIsInstance(data.get("nodes"), list)
        self.assertIsInstance(data.get("edges"), list)
        self.assertIn("summary", data)

    def test_frontend_does_not_execute_record_content(self):
        script = (WEB / "knowledge-graph.js").read_text(encoding="utf-8")
        self.assertNotIn("innerHTML", script)
        self.assertNotIn("eval(", script)
        self.assertIn("textContent", script)
        self.assertIn('fetch("/api/v1/graph"', script)

    def test_page_is_linked_from_workbench(self):
        page = (WEB / "workbench.html").read_text(encoding="utf-8")
        self.assertIn('href="/knowledge-graph"', page)


if __name__ == "__main__":
    unittest.main()
