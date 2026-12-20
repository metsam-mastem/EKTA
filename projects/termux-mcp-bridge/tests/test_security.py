import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from starlette.testclient import TestClient

SERVER = Path(__file__).parents[1] / "server.py"


class SafePathTests(unittest.TestCase):
    def load_module(self, home: Path):
        token_file = home / ".config/jaryan-termux-bridge/token"
        token_file.parent.mkdir(parents=True, exist_ok=True)
        token_file.write_text("test-token")
        workspace = home / "JARYAN-Bridge-Workspace"
        workspace.mkdir(parents=True, exist_ok=True)
        with patch.dict(os.environ, {
            "HOME": str(home),
            "JARYAN_TOKEN_FILE": str(token_file),
            "JARYAN_WORKSPACE_ROOT": str(workspace),
        }):
            spec = importlib.util.spec_from_file_location("bridge_server_test", SERVER)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            return module, workspace, token_file

    def test_workspace_path_allowed(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            module, workspace, _ = self.load_module(home)
            self.assertEqual(module.safe_path("notes.txt"), workspace / "notes.txt")

    def test_home_outside_workspace_denied(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            module, _, _ = self.load_module(home)
            with self.assertRaises(PermissionError):
                module.safe_path(str(home / "ordinary.txt"))

    def test_token_file_is_outside_approved_roots(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            module, _, token_file = self.load_module(home)
            self.assertFalse(any(token_file.is_relative_to(root) for root in module.ROOTS))
            with self.assertRaises(PermissionError):
                module.safe_path(str(token_file))

    def test_sensitive_ssh_path_denied(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            module, workspace, _ = self.load_module(home)
            ssh_key = workspace / ".ssh" / "id_ed25519"
            with self.assertRaises(PermissionError):
                module.safe_path(str(ssh_key))

    def test_sensitive_env_file_denied(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            module, workspace, _ = self.load_module(home)
            env_file = workspace / ".env.production"
            with self.assertRaises(PermissionError):
                module.safe_path(str(env_file))

    def test_symlink_escape_denied(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            home = root / "home"
            workspace = home / "JARYAN-Bridge-Workspace"
            outside = root / "outside"
            workspace.mkdir(parents=True)
            outside.mkdir()
            (workspace / "escape").symlink_to(outside, target_is_directory=True)
            module, _, _ = self.load_module(home)
            with self.assertRaises(PermissionError):
                module.safe_path(str(workspace / "escape" / "secret.txt"))

    def test_listing_hides_sensitive_entries(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            module, workspace, _ = self.load_module(home)
            (workspace / "visible.txt").write_text("ok")
            (workspace / ".env").write_text("secret")
            (workspace / ".ssh").mkdir()
            names = [item.name for item in module.visible_children(workspace)]
            self.assertIn("visible.txt", names)
            self.assertNotIn(".env", names)
            self.assertNotIn(".ssh", names)

    def test_origin_allowlist_accepts_local_origin(self):
        with tempfile.TemporaryDirectory() as tmp:
            module, _, _ = self.load_module(Path(tmp))
            self.assertTrue(module.origin_is_allowed("http://127.0.0.1:8765"))

    def test_origin_allowlist_rejects_untrusted_origin(self):
        with tempfile.TemporaryDirectory() as tmp:
            module, _, _ = self.load_module(Path(tmp))
            self.assertFalse(module.origin_is_allowed("https://attacker.example"))

    def test_non_browser_mcp_client_without_origin_is_allowed(self):
        with tempfile.TemporaryDirectory() as tmp:
            module, _, _ = self.load_module(Path(tmp))
            self.assertTrue(module.origin_is_allowed(None))


    def test_approval_ticket_is_bound_to_operation_and_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            module, workspace, _ = self.load_module(Path(tmp))
            target = str(workspace / "notes.txt")
            ticket = module.issue_approval("write", target)
            with self.assertRaises(PermissionError):
                module.consume_approval(ticket, "delete", target)
            with self.assertRaises(PermissionError):
                module.consume_approval(ticket, "write", str(workspace / "other.txt"))
            module.consume_approval(ticket, "write", target)

    def test_approval_ticket_is_single_use(self):
        with tempfile.TemporaryDirectory() as tmp:
            module, workspace, _ = self.load_module(Path(tmp))
            target = str(workspace / "notes.txt")
            ticket = module.issue_approval("write", target)
            module.consume_approval(ticket, "write", target)
            with self.assertRaises(PermissionError):
                module.consume_approval(ticket, "write", target)

    def test_expired_approval_ticket_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            module, workspace, _ = self.load_module(Path(tmp))
            target = str(workspace / "notes.txt")
            ticket = module.issue_approval("write", target, ttl_seconds=1)
            with patch.object(module.time, "time", return_value=module.time.time() + 2):
                with self.assertRaises(PermissionError):
                    module.consume_approval(ticket, "write", target)

    def test_mutation_tool_rejects_missing_approval_ticket(self):
        with tempfile.TemporaryDirectory() as tmp:
            module, workspace, _ = self.load_module(Path(tmp))
            target = str(workspace / "notes.txt")
            with self.assertRaises(PermissionError):
                module.write_text_file(target, "should not be written")
            self.assertFalse(Path(target).exists())

    def test_delete_tool_rejects_forged_confirm_boolean(self):
        with tempfile.TemporaryDirectory() as tmp:
            module, workspace, _ = self.load_module(Path(tmp))
            target = workspace / "existing.txt"
            target.write_text("keep")
            with self.assertRaises(PermissionError):
                module.delete_path(str(target), confirm=True)
            self.assertTrue(target.exists())


    def test_dashboard_origin_can_issue_scoped_approval_ticket(self):
        with tempfile.TemporaryDirectory() as tmp:
            module, workspace, _ = self.load_module(Path(tmp))
            target = workspace / "notes.txt"
            response = TestClient(module.app).post(
                "/api/approvals/issue",
                headers={"Authorization": "Bearer test-token", "Origin": "http://127.0.0.1:8765"},
                json={"operation": "write", "path": str(target)},
            )
            self.assertEqual(response.status_code, 200)
            payload = response.json()
            self.assertTrue(payload["single_use"])
            self.assertEqual(payload["expires_in_seconds"], 90)

    def test_untrusted_origin_cannot_issue_approval_ticket(self):
        with tempfile.TemporaryDirectory() as tmp:
            module, workspace, _ = self.load_module(Path(tmp))
            response = TestClient(module.app).post(
                "/api/approvals/issue",
                headers={"Authorization": "Bearer test-token", "Origin": "https://attacker.example"},
                json={"operation": "delete", "path": str(workspace / "notes.txt")},
            )
            self.assertEqual(response.status_code, 403)

    def test_missing_origin_cannot_issue_approval_ticket(self):
        with tempfile.TemporaryDirectory() as tmp:
            module, workspace, _ = self.load_module(Path(tmp))
            response = TestClient(module.app).post(
                "/api/approvals/issue",
                headers={"Authorization": "Bearer test-token"},
                json={"operation": "delete", "path": str(workspace / "notes.txt")},
            )
            self.assertEqual(response.status_code, 403)

    def test_http_write_without_ticket_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            module, workspace, _ = self.load_module(Path(tmp))
            target = workspace / "notes.txt"
            response = TestClient(module.app).post(
                "/api/write",
                headers={"Authorization": "Bearer test-token"},
                json={"path": str(target), "content": "blocked"},
            )
            self.assertEqual(response.status_code, 400)
            self.assertFalse(target.exists())


    def test_http_copy_and_move_require_scoped_dashboard_tickets(self):
        with tempfile.TemporaryDirectory() as tmp:
            module, workspace, _ = self.load_module(Path(tmp))
            client = TestClient(module.app)
            headers = {
                "Authorization": "Bearer test-token",
                "Origin": "http://127.0.0.1:8765",
            }
            source = workspace / "source.txt"
            copied = workspace / "copied.txt"
            moved = workspace / "moved.txt"
            source.write_text("payload")
            blocked = client.post(
                "/api/copy",
                headers=headers,
                json={"source": str(source), "destination": str(copied)},
            )
            self.assertEqual(blocked.status_code, 400)
            self.assertFalse(copied.exists())

            issued = client.post(
                "/api/approvals/issue",
                headers=headers,
                json={"operation": "copy", "source": str(source), "destination": str(copied)},
            )
            self.assertEqual(issued.status_code, 200)
            copied_response = client.post(
                "/api/copy",
                headers=headers,
                json={"source": str(source), "destination": str(copied), "approval_id": issued.json()["approval_id"]},
            )
            self.assertEqual(copied_response.status_code, 200)
            self.assertEqual(copied.read_text(), "payload")

            issued_move = client.post(
                "/api/approvals/issue",
                headers=headers,
                json={"operation": "move", "source": str(source), "destination": str(moved)},
            )
            self.assertEqual(issued_move.status_code, 200)
            moved_response = client.post(
                "/api/move",
                headers=headers,
                json={"source": str(source), "destination": str(moved), "approval_id": issued_move.json()["approval_id"]},
            )
            self.assertEqual(moved_response.status_code, 200)
            self.assertFalse(source.exists())
            self.assertEqual(moved.read_text(), "payload")


    def test_http_write_consumes_dashboard_ticket_once(self):
        with tempfile.TemporaryDirectory() as tmp:
            module, workspace, _ = self.load_module(Path(tmp))
            client = TestClient(module.app)
            headers = {
                "Authorization": "Bearer test-token",
                "Origin": "http://127.0.0.1:8765",
            }
            target = workspace / "approved.txt"
            issued = client.post(
                "/api/approvals/issue",
                headers=headers,
                json={"operation": "write", "path": str(target)},
            )
            self.assertEqual(issued.status_code, 200)
            ticket = issued.json()["approval_id"]
            written = client.post(
                "/api/write",
                headers=headers,
                json={"path": str(target), "content": "approved", "approval_id": ticket},
            )
            self.assertEqual(written.status_code, 200)
            self.assertEqual(target.read_text(), "approved")
            replay = client.post(
                "/api/write",
                headers=headers,
                json={"path": str(target), "content": "replayed", "approval_id": ticket, "overwrite": True},
            )
            self.assertEqual(replay.status_code, 400)
            self.assertEqual(target.read_text(), "approved")


if __name__ == "__main__":
    unittest.main()
