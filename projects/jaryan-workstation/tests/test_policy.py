import unittest
from jaryan_workstation.policy import evaluate_process_request

class PolicyTests(unittest.TestCase):
    def test_allows_registered_read_only_diagnostic(self):
        decision = evaluate_process_request("python.version")
        self.assertTrue(decision.allowed)
        self.assertEqual(decision.decision, "ALLOW")
        self.assertEqual(decision.policy_version, "1.0")

    def test_denies_unknown_command_by_default(self):
        decision = evaluate_process_request("shell.exec")
        self.assertFalse(decision.allowed)
        self.assertEqual(decision.decision, "BLOCK")

    def test_denies_malformed_command_identifier(self):
        for command_id in ("", "../python.version", None, 17):
            with self.subTest(command_id=command_id):
                decision = evaluate_process_request(command_id)
                self.assertFalse(decision.allowed)
                self.assertEqual(decision.decision, "BLOCK")

if __name__ == "__main__":
    unittest.main()
