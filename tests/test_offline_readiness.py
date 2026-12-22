"""Tests for the standard-library-only offline readiness auditor."""
from __future__ import annotations

import json
import tempfile
import tomllib
import unittest
from pathlib import Path

from ekta_runtime.offline import OfflineReadinessAuditor


class OfflineReadinessAuditorTests(unittest.TestCase):
    def test_reports_python_dependencies_submodules_actions_and_urls(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "runtime" / "sample").mkdir(parents=True)
            (root / ".github" / "workflows").mkdir(parents=True)
            (root / "pyproject.toml").write_text(
                '[project]\ndependencies = ["alpha>=1"]\n'
                '[project.optional-dependencies]\ndev = ["beta>=2"]\n',
                encoding="utf-8",
            )
            (root / ".gitmodules").write_text(
                '[submodule "sample"]\npath = integrations/sample\n'
                'url = https://example.invalid/sample.git\n',
                encoding="utf-8",
            )
            (root / ".github" / "workflows" / "ci.yml").write_text(
                "steps:\n  - uses: actions/checkout@v4\n", encoding="utf-8"
            )
            (root / "runtime" / "sample" / "client.py").write_text(
                'ENDPOINT = "https://api.example.invalid/v1"\n', encoding="utf-8"
            )

            report = OfflineReadinessAuditor(root).run()

            self.assertEqual(report["declared_python_dependencies"]["required"], ["alpha>=1"])
            self.assertEqual(report["declared_python_dependencies"]["optional"]["dev"], ["beta>=2"])
            self.assertEqual(len(report["git_submodules"]), 1)
            self.assertEqual(len(report["github_actions_references"]), 1)
            self.assertEqual(len(report["runtime_url_references"]), 1)
            self.assertEqual(report["assessment"], "NEEDS_REVIEW")
            self.assertEqual(report["external_dependency_count"], 3)


    def test_dependency_policy_matches_project_declarations(self) -> None:
        repository_root = Path(__file__).resolve().parents[1]
        policy = json.loads(
            (repository_root / "config" / "offline" / "dependency-policy.json").read_text(
                encoding="utf-8"
            )
        )
        project = tomllib.loads(
            (repository_root / "pyproject.toml").read_text(encoding="utf-8")
        )
        declared = project["project"]
        policy_required = {
            f'{item["name"]}{item["constraint"]}'
            for item in policy["python"]["required"]
        }
        self.assertEqual(policy_required, set(declared["dependencies"]))

        policy_optional = {
            group: {f'{item["name"]}{item["constraint"]}' for item in items}
            for group, items in policy["python"]["optional_groups"].items()
        }
        declared_optional = {
            group: set(items)
            for group, items in declared["optional-dependencies"].items()
        }
        self.assertEqual(policy_optional, declared_optional)
        self.assertEqual(policy["status"], "inventory_only_hashes_pending")
        self.assertTrue(policy["policy"]["require_sha256_before_bundle_release"])

    def test_missing_optional_files_are_safe(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            report = OfflineReadinessAuditor(Path(temporary)).run()
            self.assertEqual(report["external_dependency_count"], 0)
            self.assertEqual(report["git_submodules"], [])
            self.assertEqual(report["github_actions_references"], [])
            self.assertEqual(report["runtime_url_references"], [])


if __name__ == "__main__":
    unittest.main()
