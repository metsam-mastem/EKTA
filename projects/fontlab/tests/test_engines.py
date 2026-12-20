from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

from ekta_fontlab.engines import build_with_fontmake, run_fontbakery


def test_fontmake_build_records_artifact_hash_and_never_uses_shell(tmp_path, monkeypatch):
    source = tmp_path / "Demo.ufo"
    source.mkdir()
    output = tmp_path / "build"
    observed = {}

    def fake_run(command, **kwargs):
        observed["command"] = command
        observed.update(kwargs)
        target = Path(command[command.index("--output-dir") + 1]) / "master_ttf"
        target.mkdir(parents=True)
        (target / "Demo.ttf").write_bytes(b"font-binary")
        return subprocess.CompletedProcess(command, 0, "built", "")

    monkeypatch.setattr("ekta_fontlab.engines.subprocess.run", fake_run)
    result = build_with_fontmake(source, output)

    assert result["success"] is True
    assert result["artifacts"][0]["sha256"]
    assert "shell" not in observed
    assert "-o" in observed["command"]
    assert result["stdout"] == "built"


def test_fontmake_rejects_output_inside_ufo(tmp_path):
    source = tmp_path / "Demo.ufo"
    source.mkdir()
    with pytest.raises(ValueError, match="inside"):
        build_with_fontmake(source, source / "generated")


def test_fontmake_rejects_unsupported_source(tmp_path):
    source = tmp_path / "font.glyphs"
    source.write_text("fixture", encoding="utf-8")
    with pytest.raises(ValueError, match="Source must"):
        build_with_fontmake(source, tmp_path / "out")


def test_fontmake_timeout_is_reported(tmp_path, monkeypatch):
    source = tmp_path / "Demo.designspace"
    source.write_text("fixture", encoding="utf-8")

    def timeout(*args, **kwargs):
        raise subprocess.TimeoutExpired(args[0], kwargs["timeout"])

    monkeypatch.setattr("ekta_fontlab.engines.subprocess.run", timeout)
    result = build_with_fontmake(source, tmp_path / "out", timeout_seconds=2)
    assert result["success"] is False
    assert "timed out" in result["error"]


def test_fontbakery_missing_executable_is_a_clear_nonfatal_result(tmp_path, monkeypatch):
    font = tmp_path / "Demo.ttf"
    font.write_bytes(b"font")
    monkeypatch.setattr("ekta_fontlab.engines.shutil.which", lambda _: None)
    result = run_fontbakery(font)
    assert result["success"] is False
    assert "not found" in result["error"]


def test_fontbakery_invokes_selected_profile(tmp_path, monkeypatch):
    font = tmp_path / "Demo.ttf"
    font.write_bytes(b"font")
    monkeypatch.setattr("ekta_fontlab.engines.shutil.which", lambda _: "/usr/bin/fontbakery")
    observed = {}

    def fake_run(command, **kwargs):
        observed["command"] = command
        return subprocess.CompletedProcess(command, 0, "passed", "")

    monkeypatch.setattr("ekta_fontlab.engines.subprocess.run", fake_run)
    result = run_fontbakery(font, profile="universal")
    assert result["success"] is True
    assert observed["command"][1] == "check-universal"
    assert result["stdout"] == "passed"


def test_fontforge_conversion_uses_argument_array_and_no_shell(tmp_path, monkeypatch):
    from ekta_fontlab.engines import run_fontforge
    source=tmp_path/"source.ttf"; source.write_bytes(b"font")
    output=tmp_path/"out.otf"
    monkeypatch.setattr("ekta_fontlab.engines.shutil.which",lambda _: "/usr/bin/fontforge")
    observed={}
    def fake_run(command, **kwargs):
        observed["command"]=command
        observed.update(kwargs)
        output.write_bytes(b"converted")
        return subprocess.CompletedProcess(command,0,"ok","")
    monkeypatch.setattr("ekta_fontlab.engines.subprocess.run",fake_run)
    result=run_fontforge(source,output)
    assert result["success"] is True
    assert "shell" not in observed
    assert str(source) in observed["command"]
    assert str(output) in observed["command"]


def test_fontforge_refuses_overwrite_and_reports_missing_tool(tmp_path, monkeypatch):
    from ekta_fontlab.engines import run_fontforge
    source=tmp_path/"source.ttf"; source.write_bytes(b"font")
    with pytest.raises(ValueError,match="overwrite"):
        run_fontforge(source,source)
    monkeypatch.setattr("ekta_fontlab.engines.shutil.which",lambda _: None)
    result=run_fontforge(source,tmp_path/"out.otf")
    assert result["success"] is False
    assert "not found" in result["error"]
