# ECEE Operations Guide

## Environment variables

| Variable | Default | Description |
|---|---|---|
| `EKTA_ROOT` | repository root | EKTA repository location |
| `EKTA_COMPUTE_JOB_ROOT` | `.ekta/compute/jobs` | Persisted job records and workspaces |
| `EKTA_COMPUTE_IMAGE` | `ekta-python-runner:0.1.0` | Worker image tag |
| `EKTA_DOCKER_BIN` | `docker` | Docker executable |
| `EKTA_COMPUTE_TIMEOUT_SECONDS` | `60` | Server-side hard timeout ceiling |
| `EKTA_COMPUTE_MEMORY_LIMIT` | `1g` | Docker memory limit |
| `EKTA_COMPUTE_CPU_LIMIT` | `1` | Docker CPU quota |
| `EKTA_COMPUTE_API_TOKEN` | unset | Required for non-loopback access |

## Install and run

```bash
python -m pip install -e '.[dev]'
docker build -t ekta-python-runner:0.1.0 projects/compute-engine
uvicorn ekta_runtime.api:app --host 127.0.0.1 --port 8000
pytest tests/test_compute.py
```

## Diagnostics

- `GET /health`: existing EKTA API health.
- `GET /api/v1/compute/capabilities`: whether Docker CLI is discoverable and active limits.
- HTTP 503 on submission: Docker CLI is unavailable. Check Docker installation, daemon status, image tag and API worker permissions.
- HTTP 401: bearer token missing or invalid.
- HTTP 403: request is not loopback and no token is configured.
- `FAIL`: inspect bounded stderr and exit code.
- `TIMEOUT`: lower workload complexity or increase the configured timeout within policy.

## Backup and retention

Job directories are runtime data and should not be committed to Git. Back up selected outputs through EKTA's canonical artifact pipeline or external object storage. Apply retention and size quotas before production use. Never store secrets in job inputs or outputs.
