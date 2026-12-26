from __future__ import annotations

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from ekta_runtime.instagram_session import login_and_save_session


ROOT = Path(__file__).resolve().parents[1]
EXTENSION = ROOT / "projects/instagram-content-intelligence/extensions/instaloader-bridge"


class InstaloaderBridgeContractTests(unittest.TestCase):
    def test_plugin_manifest_declares_safe_authentication_lanes(self):
        manifest = json.loads((EXTENSION / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["plugin_id"], "ekta.ici.instaloader-bridge")
        self.assertEqual(manifest["authentication"]["preferred"], "instaloader_local_interactive_login")
        self.assertFalse(manifest["authentication"]["password_cli_argument"])
        self.assertFalse(manifest["authentication"]["password_chat_input"])
        self.assertTrue(manifest["authentication"]["session_file_is_sensitive"])
        self.assertFalse(manifest["authentication"]["oauth_required"])
        self.assertFalse(manifest["authentication"]["password_input"])
        self.assertFalse(manifest["authentication"]["browser_cookie_import"])
        self.assertFalse(manifest["authentication"]["session_file_import"])
        self.assertFalse(manifest["authentication"]["oauth_instaloader_interchange"])

    def test_local_login_helper_saves_restricted_session_file(self):
        class FakeLoader:
            def login(self, username, password):
                self.username = username
                assert password == "local-secret"
            def test_login(self):
                return self.username
            def save_session_to_file(self, filename):
                Path(filename).write_text("synthetic-session", encoding="utf-8")

        with TemporaryDirectory() as temp:
            target = Path(temp) / "credentials" / "session-test"
            result = login_and_save_session(
                "test_account", target, loader_factory=FakeLoader,
                password_prompt=lambda prompt: "local-secret",
            )
            self.assertEqual(result, target)
            self.assertTrue(target.is_file())
            self.assertEqual(target.stat().st_mode & 0o777, 0o600)
            self.assertEqual(target.parent.stat().st_mode & 0o777, 0o700)

    def test_plugin_is_deny_by_default_and_does_not_enable_bypass(self):
        manifest = json.loads((EXTENSION / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["execution"]["default"], "deny")
        self.assertTrue(manifest["execution"]["human_approval_required"])
        self.assertFalse(manifest["network"]["proxy_rotation"])
        self.assertFalse(manifest["network"]["stealth_mode"])
        self.assertFalse(manifest["network"]["rate_limit_bypass"])
        self.assertFalse(manifest["storage"]["commit_media_to_git"])
        self.assertFalse(manifest["storage"]["commit_secrets_to_git"])

    def test_skill_documents_oauth_integration_gap_and_stop_conditions(self):
        skill = (ROOT / "projects/instagram-content-intelligence/skills/instaloader-profile-intelligence/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("local third-party Instaloader login", skill)
        self.assertIn("hidden terminal input", skill)
        self.assertIn("third-party login client", skill)
        self.assertIn("Never ask the user to paste an Instagram password", skill)
        self.assertIn("RATE_LIMITED", skill)
        self.assertIn("PRIVATE_CONTENT", skill)

    def test_architecture_dossier_distinguishes_confirmed_and_proposed_components(self):
        dossier = (EXTENSION / "ARCHITECTURE_REVERSE_ENGINEERING.md").read_text(encoding="utf-8")
        self.assertIn("CONFIRMED", dossier)
        self.assertIn("EKTA DESIGN", dossier)
        self.assertIn("NOT_IMPLEMENTED", dossier)
        self.assertIn("OAuth access is not a way to authenticate Instaloader", dossier)


if __name__ == "__main__":
    unittest.main()
