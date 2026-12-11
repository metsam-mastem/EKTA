from __future__ import annotations

import os
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path

MAX_OUTPUT_CHARS = 4096
PROCESS_TIMEOUT_SECONDS = 3

_COMMANDS = {
    "python.version": {
        "argv": (sys.executable, "--version"),
        "description": "Report the Python interpreter version.",
        "risk": "READ_ONLY",
    }
}


@dataclass(frozen=True)
class ProcessResult:
    command_id: str
    status: str
    return_code: int | None
    stdout: str
    stderr: str
    duration_ms: int


def list_commands() -> list[dict]:
    return [
        {"id": command_id, "description": spec["description"], "risk": spec["risk"], "approval_required": False}
        for command_id, spec in sorted(_COMMANDS.items())
    ]


def _text(value: str | bytes | None) -> str:
    if value is None:
        return ""
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    return str(value)


def _environment() -> dict[str, str]:
    allowed = ("PATH", "LANG", "LC_ALL", "SYSTEMROOT", "WINDIR")
    return {key: os.environ[key] for key in allowed if key in os.environ}


def execute(command_id: str, data_dir: Path) -> ProcessResult:
    spec = _COMMANDS.get(command_id)
    if spec is None:
        return ProcessResult(command_id, "BLOCKED", None, "", "Command is not registered.", 0)

    working_directory = Path(data_dir).expanduser().resolve()
    if not working_directory.is_dir():
        return ProcessResult(command_id, "BLOCKED", None, "", "Runtime data directory is unavailable.", 0)

    started = time.monotonic()
    try:
        completed = subprocess.run(
            list(spec["argv"]),
            cwd=str(working_directory),
            env=_environment(),
            shell=False,
            close_fds=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=PROCESS_TIMEOUT_SECONDS,
            check=False,
        )
        duration = int((time.monotonic() - started) * 1000)
        return ProcessResult(
            command_id,
            "SUCCEEDED" if completed.returncode == 0 else "FAILED",
            completed.returncode,
            _text(completed.stdout)[:MAX_OUTPUT_CHARS],
            _text(completed.stderr)[:MAX_OUTPUT_CHARS],
            duration,
        )
    except subprocess.TimeoutExpired as exc:
        duration = int((time.monotonic() - started) * 1000)
        return ProcessResult(
            command_id, "TIMED_OUT", None,
            _text(exc.stdout)[:MAX_OUTPUT_CHARS],
            _text(exc.stderr)[:MAX_OUTPUT_CHARS],
            duration,
        )
    except (FileNotFoundError, OSError) as exc:
        duration = int((time.monotonic() - started) * 1000)
        return ProcessResult(command_id, "BLOCKED", None, "", type(exc).__name__, duration)
