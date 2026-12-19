"""Create a self-contained wheelhouse and offline installation bundle."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def _sha256(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b""):
            h.update(chunk)
    return h.hexdigest()


def create_offline_bundle(project_dir: Path, output: Path, timeout_seconds: int = 1800) -> dict[str, Any]:
    project_dir=project_dir.expanduser().resolve()
    if not (project_dir/"pyproject.toml").is_file():
        raise FileNotFoundError(f"pyproject.toml not found in {project_dir}")
    if timeout_seconds < 1:
        raise ValueError("timeout_seconds must be positive")
    output=output.expanduser().resolve()
    if output.exists():
        raise FileExistsError(output)
    output.parent.mkdir(parents=True,exist_ok=True)
    staging=output.parent/(output.stem+".staging")
    if staging.exists():
        raise FileExistsError(f"Staging path already exists: {staging}")
    wheelhouse=staging/"wheelhouse"
    wheelhouse.mkdir(parents=True)
    requirements='.[fonts,build,qa,shaping,rendering]'
    command=[sys.executable,"-m","pip","wheel","--wheel-dir",str(wheelhouse),requirements]
    try:
        completed=subprocess.run(command,cwd=project_dir,capture_output=True,text=True,timeout=timeout_seconds,check=False)
    except subprocess.TimeoutExpired as exc:
        raise TimeoutError(f"Offline bundle dependency resolution timed out after {timeout_seconds}s") from exc
    if completed.returncode != 0:
        raise RuntimeError("pip wheel failed: "+completed.stderr[-4000:])
    wheels=sorted(p for p in wheelhouse.glob("*.whl") if p.is_file())
    if not wheels:
        raise RuntimeError("pip wheel succeeded but produced no wheel files")
    manifest={
        "schema_version":1,
        "created_at":datetime.now(timezone.utc).isoformat(),
        "project":"EKTA FontLab",
        "python_version":sys.version.split()[0],
        "install_command":"python -m pip install --no-index --find-links wheelhouse ekta-fontlab",
        "wheels":[{"filename":p.name,"size_bytes":p.stat().st_size,"sha256":_sha256(p)} for p in wheels],
    }
    (staging/"bundle-manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    (staging/"install-offline.sh").write_text(
        "#!/bin/sh\nset -eu\npython -m pip install --no-index --find-links \"$(dirname \"$0\")/wheelhouse\" ekta-fontlab\n",encoding="utf-8")
    (staging/"install-offline.ps1").write_text(
        "$ErrorActionPreference = 'Stop'\n$Wheelhouse = Join-Path $PSScriptRoot 'wheelhouse'\npython -m pip install --no-index --find-links $Wheelhouse ekta-fontlab\n",encoding="utf-8")
    (staging/"README.txt").write_text(
        "EKTA FontLab offline wheel bundle\n\n"
        "Create a Python 3.11+ virtual environment, then run install-offline.sh or install-offline.ps1.\n"
        "The bundle contains Python wheels only. Native system tools such as FontForge are not bundled.\n"
        "Verify wheel hashes against bundle-manifest.json before installation.\n",encoding="utf-8")
    with zipfile.ZipFile(output,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=6) as zf:
        for path in sorted(staging.rglob("*")):
            if path.is_file():
                zf.write(path,path.relative_to(staging).as_posix())
    archive_sha=_sha256(output)
    import shutil
    shutil.rmtree(staging)
    return {"success":True,"archive":str(output),"sha256":archive_sha,"wheel_count":len(wheels),"manifest":manifest}
