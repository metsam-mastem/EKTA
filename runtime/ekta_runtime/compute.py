"""EKTA Computational Execution Engine (ECEE).

Untrusted Python is never executed in the API process. Jobs run in disposable,
network-disabled Docker containers with OS-enforced resource limits.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import uuid
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any

from fastapi import APIRouter, Header, HTTPException, Request
from pydantic import BaseModel, Field

DEFAULT_ROOT = Path(os.environ.get("EKTA_ROOT", Path(__file__).resolve().parents[2]))
JOB_ROOT = Path(os.environ.get("EKTA_COMPUTE_JOB_ROOT", DEFAULT_ROOT / ".ekta" / "compute" / "jobs"))
IMAGE = os.environ.get("EKTA_COMPUTE_IMAGE", "ekta-python-runner:0.1.0")
DOCKER = os.environ.get("EKTA_DOCKER_BIN", "docker")
TIMEOUT_SECONDS = int(os.environ.get("EKTA_COMPUTE_TIMEOUT_SECONDS", "60"))
MEMORY_LIMIT = os.environ.get("EKTA_COMPUTE_MEMORY_LIMIT", "1g")
CPU_LIMIT = os.environ.get("EKTA_COMPUTE_CPU_LIMIT", "1")
MAX_CODE_BYTES = 64 * 1024
MAX_INPUT_FILE_BYTES = 2 * 1024 * 1024
MAX_TOTAL_INPUT_BYTES = 8 * 1024 * 1024
MAX_OUTPUT_BYTES = 1024 * 1024
SAFE_NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,100}$")

class ComputeRequest(BaseModel):
    code: str = Field(min_length=1, max_length=MAX_CODE_BYTES)
    files: dict[str, str] = Field(default_factory=dict)
    timeout_seconds: int = Field(default=30, ge=1, le=300)
    profile: str = Field(default="standard", pattern="^(standard|data-analysis)$")

class ComputeError(RuntimeError):
    pass

def _safe_relative_path(name: str) -> PurePosixPath:
    path = PurePosixPath(name)
    if path.is_absolute() or not path.parts or any(p in {"", ".", ".."} for p in path.parts):
        raise ValueError(f"Unsafe input path: {name}")
    if any(not SAFE_NAME.fullmatch(part) for part in path.parts):
        raise ValueError(f"Unsupported input filename: {name}")
    return path

def build_docker_command(input_dir: Path, output_dir: Path, *, timeout: int,
                         image: str = IMAGE, docker_bin: str = DOCKER) -> list[str]:
    """Build a deny-by-default Docker invocation; no shell is involved."""
    return [
        docker_bin, "run", "--rm", "--network=none", "--read-only",
        "--memory", MEMORY_LIMIT, "--cpus", CPU_LIMIT, "--pids-limit", "64",
        "--cap-drop=ALL", "--security-opt=no-new-privileges",
        "--user", f"{os.getuid()}:{os.getgid()}", "--env", "PYTHONUNBUFFERED=1",
        "--tmpfs", "/tmp:rw,noexec,nosuid,size=64m",
        "--mount", f"type=bind,src={input_dir.resolve()},dst=/workspace/input,readonly",
        "--mount", f"type=bind,src={output_dir.resolve()},dst=/workspace/output",
        "--workdir", "/workspace/output", image,
        "python", "-I", "/workspace/input/main.py",
    ]

def _write_inputs(job_dir: Path, payload: ComputeRequest) -> tuple[Path, Path]:
    code = payload.code.encode("utf-8")
    if len(code) > MAX_CODE_BYTES:
        raise ValueError("Code exceeds the configured size limit")
    input_dir, output_dir = job_dir / "input", job_dir / "output"
    input_dir.mkdir(parents=True, exist_ok=False)
    output_dir.mkdir(parents=True, exist_ok=False)
    (input_dir / "main.py").write_bytes(code)
    total = 0
    for name, content in payload.files.items():
        relative = _safe_relative_path(name)
        data = content.encode("utf-8")
        if len(data) > MAX_INPUT_FILE_BYTES:
            raise ValueError(f"Input file exceeds limit: {name}")
        total += len(data)
        if total > MAX_TOTAL_INPUT_BYTES:
            raise ValueError("Combined input files exceed the configured size limit")
        target = input_dir / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    return input_dir, output_dir

def _artifact_inventory(output_dir: Path) -> list[dict[str, Any]]:
    items = []
    for path in sorted(output_dir.rglob("*")):
        if path.is_symlink():
            continue
        if path.is_file():
            size = path.stat().st_size
            if size > MAX_OUTPUT_BYTES:
                path.unlink()
                continue
            items.append({"name": path.relative_to(output_dir).as_posix(), "size_bytes": size})
    return items

def run_compute_job(payload: ComputeRequest, *, job_root: Path = JOB_ROOT) -> dict[str, Any]:
    if hasattr(os, "getuid") and os.getuid() == 0:
        raise ComputeError("Run the EKTA API as an unprivileged host user; root execution is refused.")
    docker_path = shutil.which(DOCKER)
    if docker_path is None:
        raise ComputeError("Docker CLI is unavailable. Install Docker or select a configured remote/local worker.")
    job_id = uuid.uuid4().hex
    job_dir = job_root / job_id
    job_dir.mkdir(parents=True, exist_ok=False)
    started = datetime.now(timezone.utc).isoformat()
    try:
        input_dir, output_dir = _write_inputs(job_dir, payload)
        command = build_docker_command(input_dir, output_dir, timeout=payload.timeout_seconds,
                                       image=IMAGE, docker_bin=docker_path)
        try:
            completed = subprocess.run(command, capture_output=True, text=True,
                                       timeout=min(payload.timeout_seconds, TIMEOUT_SECONDS),
                                       check=False, env={"PATH": os.environ.get("PATH", ""),
                                                          "HOME": os.environ.get("HOME", "/tmp")})
        except subprocess.TimeoutExpired as exc:
            status, stdout, stderr, exit_code = "TIMEOUT", (exc.stdout or "")[:MAX_OUTPUT_BYTES], (exc.stderr or "")[:MAX_OUTPUT_BYTES], None
        else:
            status = "PASS" if completed.returncode == 0 else "FAIL"
            stdout, stderr, exit_code = completed.stdout[:MAX_OUTPUT_BYTES], completed.stderr[:MAX_OUTPUT_BYTES], completed.returncode
        artifacts = _artifact_inventory(output_dir)
        result = {"job_id": job_id, "status": status, "exit_code": exit_code,
                  "stdout": stdout, "stderr": stderr, "artifacts": artifacts,
                  "started_at": started, "finished_at": datetime.now(timezone.utc).isoformat(),
                  "profile": payload.profile, "runtime": "docker"}
        (job_dir / "result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        return result
    except Exception:
        # Keep a minimal failure record for diagnostics; never persist submitted secrets.
        raise

def create_compute_router(job_root: Path = JOB_ROOT) -> APIRouter:
    router = APIRouter(tags=["compute"])

    def authorize(request: Request, authorization: str | None) -> None:
        token = os.environ.get("EKTA_COMPUTE_API_TOKEN")
        host = request.client.host if request.client else ""
        if token:
            if authorization != f"Bearer {token}":
                raise HTTPException(status_code=401, detail="Invalid compute API token")
        else:
            import ipaddress
            try:
                if not ipaddress.ip_address(host).is_loopback:
                    raise HTTPException(status_code=403, detail="Compute API is loopback-only until a token is configured")
            except ValueError:
                raise HTTPException(status_code=403, detail="Compute API is loopback-only") from None

    @router.get("/api/v1/compute/capabilities")
    def capabilities():
        return {"engine": "ECEE", "version": "0.1.0",
                "runtime": "docker-isolated", "available": shutil.which(DOCKER) is not None,
                "profiles": ["standard", "data-analysis"],
                "limits": {"timeout_seconds": min(TIMEOUT_SECONDS, 300),
                           "code_bytes": MAX_CODE_BYTES, "input_file_bytes": MAX_INPUT_FILE_BYTES,
                           "total_input_bytes": MAX_TOTAL_INPUT_BYTES, "output_file_bytes": MAX_OUTPUT_BYTES},
                "features": ["python", "csv-json-text-inputs", "stdout-stderr", "artifact-inventory",
                             "network-disabled", "ephemeral-container", "resource-limits"]}

    @router.post("/api/v1/compute/jobs")
    def submit_job(payload: ComputeRequest, request: Request,
                   authorization: str | None = Header(default=None)):
        authorize(request, authorization)
        try:
            # Use configured job root for this router instance.
            return run_compute_job(payload, job_root=job_root)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        except ComputeError as exc:
            raise HTTPException(status_code=503, detail=str(exc)) from exc

    @router.get("/api/v1/compute/jobs/{job_id}")
    def get_job(job_id: str, request: Request,
                authorization: str | None = Header(default=None)):
        authorize(request, authorization)
        if not re.fullmatch(r"[a-f0-9]{32}", job_id):
            raise HTTPException(status_code=404, detail="Job not found")
        result_path = job_root / job_id / "result.json"
        if result_path.is_symlink() or not result_path.is_file():
            raise HTTPException(status_code=404, detail="Job result not found")
        return json.loads(result_path.read_text(encoding="utf-8"))

    return router
