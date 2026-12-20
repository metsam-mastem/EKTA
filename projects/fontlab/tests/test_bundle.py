from __future__ import annotations

import json
import subprocess
import zipfile
from pathlib import Path

import pytest

from ekta_fontlab.bundle import create_offline_bundle


def test_bundle_builds_wheelhouse_and_manifest(tmp_path, monkeypatch):
    project=tmp_path/"project"; project.mkdir()
    (project/"pyproject.toml").write_text("[project]\nname='fixture'\n",encoding="utf-8")
    output=tmp_path/"fontlab-offline.zip"
    def fake_run(command, **kwargs):
        wheel_dir=Path(command[command.index("--wheel-dir")+1])
        (wheel_dir/"ekta_fontlab-0.1.0-py3-none-any.whl").write_bytes(b"wheel")
        return subprocess.CompletedProcess(command,0,"built","")
    monkeypatch.setattr("ekta_fontlab.bundle.subprocess.run",fake_run)
    result=create_offline_bundle(project,output)
    assert result["success"] is True
    assert output.is_file()
    with zipfile.ZipFile(output) as archive:
        manifest=json.loads(archive.read("bundle-manifest.json"))
        assert manifest["wheels"][0]["sha256"]
        assert "install-offline.ps1" in archive.namelist()


def test_bundle_requires_project_and_nonexisting_output(tmp_path):
    with pytest.raises(FileNotFoundError):
        create_offline_bundle(tmp_path,tmp_path/"out.zip")
    project=tmp_path/"project"; project.mkdir()
    (project/"pyproject.toml").write_text("[project]\nname='fixture'\n",encoding="utf-8")
    out=tmp_path/"existing.zip"; out.write_bytes(b"x")
    with pytest.raises(FileExistsError):
        create_offline_bundle(project,out)
