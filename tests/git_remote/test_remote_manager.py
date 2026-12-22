import importlib.util
import subprocess
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[2] / "tools" / "git-remote" / "remote_manager.py"
SPEC = importlib.util.spec_from_file_location("ekta_git_remote_manager", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class GitRemoteManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.repo = Path(self.temp.name)
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True)

    def tearDown(self):
        self.temp.cleanup()

    def test_repository_root_resolves_git_worktree(self):
        self.assertEqual(MODULE.repository_root(str(self.repo)), self.repo.resolve())

    def test_rejects_non_github_and_credential_bearing_urls(self):
        for url in (
            "https://example.com/owner/repo.git",
            "https://user:token@github.com/owner/repo.git",
            "git@github.com:owner/repo.git?token=secret",
        ):
            with self.subTest(url=url), self.assertRaises(MODULE.RemoteError):
                MODULE.validate_remote_url(url)

    def test_accepts_canonical_ssh_and_https_urls(self):
        self.assertEqual(
            MODULE.validate_remote_url("git@github.com:owner/repo.git"),
            "git@github.com:owner/repo.git",
        )
        self.assertEqual(
            MODULE.validate_remote_url("https://github.com/owner/repo"),
            "https://github.com/owner/repo",
        )

    def test_configure_remote_is_dry_run_by_default(self):
        message = MODULE.configure_remote(
            self.repo, "origin", "git@github.com:owner/repo.git", apply=False
        )
        self.assertTrue(message.startswith("DRY-RUN"))
        self.assertEqual(MODULE.list_remotes(self.repo), [])

    def test_configure_remote_adds_only_with_apply(self):
        MODULE.configure_remote(
            self.repo, "origin", "git@github.com:owner/repo.git", apply=True
        )
        self.assertEqual(
            MODULE.list_remotes(self.repo),
            [
                {"name": "origin", "url": "git@github.com:owner/repo.git", "direction": "(fetch)"},
                {"name": "origin", "url": "git@github.com:owner/repo.git", "direction": "(push)"},
            ],
        )

    def test_existing_remote_update_is_dry_run_until_apply(self):
        MODULE.configure_remote(
            self.repo, "origin", "git@github.com:owner/old.git", apply=True
        )
        message = MODULE.configure_remote(
            self.repo, "origin", "https://github.com/owner/new.git", apply=False
        )
        self.assertTrue(message.startswith("DRY-RUN"))
        self.assertIn("git@github.com:owner/old.git", [item["url"] for item in MODULE.list_remotes(self.repo)])
        MODULE.configure_remote(
            self.repo, "origin", "https://github.com/owner/new.git", apply=True
        )
        self.assertIn("https://github.com/owner/new.git", [item["url"] for item in MODULE.list_remotes(self.repo)])

    def test_rejects_invalid_remote_names(self):
        for name in ("bad/name", "-option", ""):
            with self.subTest(name=name), self.assertRaises(MODULE.RemoteError):
                MODULE.configure_remote(
                    self.repo, name, "git@github.com:owner/repo.git", apply=True
                )

    def test_fetch_and_push_require_an_existing_remote(self):
        with self.assertRaisesRegex(MODULE.RemoteError, "Remote does not exist"):
            MODULE.require_remote(self.repo, "origin")
        MODULE.configure_remote(
            self.repo, "origin", "git@github.com:owner/repo.git", apply=True
        )
        MODULE.require_remote(self.repo, "origin")


if __name__ == "__main__":
    unittest.main()
