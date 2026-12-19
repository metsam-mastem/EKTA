from __future__ import annotations

import re
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs" / "REPOSITORY_INTELLIGENCE"


class RepositoryIntelligenceDocumentationTests(unittest.TestCase):
    def test_required_documents_exist(self):
        required = [
            "README.md",
            "GITINGEST_ATLAS.md",
            "GITDIAGRAM_ATLAS.md",
            "REPOSITORY_READINESS.md",
            "WORKFLOWS.md",
            "REVERSE_ENGINEERING.md",
            "SOURCE_REGISTER.md",
            "SOURCE_KITS.md",
            "tool-profile.yml",
            "README_DIAGRAM.mmd",
        ]
        for relative in required:
            with self.subTest(path=relative):
                self.assertTrue((DOCS / relative).is_file())

    def test_local_markdown_links_resolve(self):
        pattern = re.compile(r"!??\[[^\]]*\]\(([^)]+)\)")
        markdown_files = list(DOCS.glob("*.md")) + [
            ROOT / "docs" / "REPOSITORY_INTELLIGENCE.md",
            ROOT / "docs" / "EKTA_GIT_ECOSYSTEM" / "README.md",
        ]
        for source in markdown_files:
            content = source.read_text(encoding="utf-8")
            for target in pattern.findall(content):
                target = target.strip().split()[0].strip("<>")
                if not target or target.startswith(("https://", "http://", "mailto:", "#")):
                    continue
                target = unquote(target.split("#", 1)[0].split("?", 1)[0])
                if not target:
                    continue
                resolved = (source.parent / target).resolve()
                with self.subTest(source=source.relative_to(ROOT), target=target):
                    self.assertTrue(resolved == ROOT or ROOT in resolved.parents)
                    self.assertTrue(resolved.exists(), f"Broken local link: {source.relative_to(ROOT)} -> {target}")

    def test_gitignore_and_gitingestignore_exclude_generated_output(self):
        gitignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
        ingestignore = (ROOT / ".gitingestignore").read_text(encoding="utf-8")
        self.assertIn("build/", gitignore)
        self.assertIn("build/", ingestignore)
        self.assertIn(".env", ingestignore)
        self.assertIn("*.gguf", ingestignore)


if __name__ == "__main__":
    unittest.main()
