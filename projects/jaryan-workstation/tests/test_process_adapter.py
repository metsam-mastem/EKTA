import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import subprocess
from jaryan_workstation.process_adapter import execute, list_commands

class ProcessAdapterTests(unittest.TestCase):
    def test_registry_contains_only_fixed_read_only_python_diagnostic(self):
        commands = list_commands()
        self.assertEqual([item["id"] for item in commands], ["python.version"])
        self.assertEqual(commands[0]["risk"], "READ_ONLY")

    def test_executes_python_version_without_caller_arguments(self):
        with tempfile.TemporaryDirectory() as directory:
            result = execute("python.version", Path(directory))
        self.assertEqual(result.status, "SUCCEEDED")
        self.assertEqual(result.return_code, 0)
        self.assertIn("Python", result.stdout)

    def test_unknown_command_is_blocked_at_adapter_boundary(self):
        with tempfile.TemporaryDirectory() as directory:
            result = execute("shell.exec", Path(directory))
        self.assertEqual(result.status, "BLOCKED")
        self.assertIsNone(result.return_code)

    @patch("jaryan_workstation.process_adapter.subprocess.run", side_effect=subprocess.TimeoutExpired(cmd="python", timeout=3))
    def test_timeout_maps_to_timed_out_result(self, run):
        with tempfile.TemporaryDirectory() as directory:
            result = execute("python.version", Path(directory))
        self.assertEqual(result.status, "TIMED_OUT")
        self.assertIsNone(result.return_code)

    @patch("jaryan_workstation.process_adapter.subprocess.run")
    def test_output_is_truncated(self, run):
        run.return_value = SimpleNamespace(returncode=0, stdout="x" * 6000, stderr="y" * 6000)
        with tempfile.TemporaryDirectory() as directory:
            result = execute("python.version", Path(directory))
        self.assertEqual(len(result.stdout), 4096)
        self.assertEqual(len(result.stderr), 4096)

    @patch("jaryan_workstation.process_adapter.subprocess.run")
    def test_uses_fixed_argv_and_data_directory(self, run):
        run.return_value = SimpleNamespace(returncode=0, stdout="Python 3", stderr="")
        with tempfile.TemporaryDirectory() as directory:
            execute("python.version", Path(directory))
        args, kwargs = run.call_args
        self.assertEqual(args[0][-1], "--version")
        self.assertEqual(kwargs["cwd"], directory)
        self.assertIs(kwargs["shell"], False)
        self.assertEqual(kwargs["timeout"], 3)

if __name__ == "__main__":
    unittest.main()
