from pathlib import Path

import pytest

from ekta_runtime.compute import (
    ComputeRequest, _safe_relative_path, build_docker_command, _write_inputs,
)

def test_docker_command_enforces_isolation_and_resource_limits(tmp_path):
    command = build_docker_command(tmp_path / "input", tmp_path / "output", timeout=10)
    assert "--network=none" in command
    assert "--read-only" in command
    assert "--cap-drop=ALL" in command
    assert "--pids-limit" in command
    assert "--memory" in command
    assert "--cpus" in command
    assert "--security-opt=no-new-privileges" in command
    assert "python" in command and "-I" in command
    assert command[command.index("--user") + 1] != "0:0"

@pytest.mark.parametrize("name", ["../secret", "/etc/passwd", "a/../../b", ""])
def test_rejects_unsafe_input_paths(name):
    with pytest.raises(ValueError):
        _safe_relative_path(name)

def test_accepts_nested_relative_input_path():
    assert _safe_relative_path("data/sample.csv").as_posix() == "data/sample.csv"

def test_writes_code_and_input_files_only_inside_job_workspace(tmp_path):
    request = ComputeRequest(code="print('ok')", files={"data.csv": "a,b\n1,2"})
    input_dir, output_dir = _write_inputs(tmp_path / "job", request)
    assert (input_dir / "main.py").read_text() == "print('ok')"
    assert (input_dir / "data.csv").read_text() == "a,b\n1,2"
    assert output_dir.is_dir()

def test_rejects_input_file_over_limit(tmp_path):
    request = ComputeRequest(code="print('ok')", files={"big.txt": "x" * (2 * 1024 * 1024 + 1)})
    with pytest.raises(ValueError, match="exceeds"):
        _write_inputs(tmp_path / "job", request)


def test_refuses_to_run_jobs_as_root(tmp_path, monkeypatch):
    from ekta_runtime import compute
    monkeypatch.setattr(compute.os, "getuid", lambda: 0)
    with pytest.raises(compute.ComputeError, match="unprivileged"):
        compute.run_compute_job(ComputeRequest(code="print('no')"), job_root=tmp_path)
