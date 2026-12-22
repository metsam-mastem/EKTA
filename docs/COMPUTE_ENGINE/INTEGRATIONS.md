# ECEE Integration Contracts

## HTTP API

Base path: `/api/v1/compute`

| Method | Path | Purpose |
|---|---|---|
| GET | `/capabilities` | Runtime availability, limits and feature list |
| POST | `/jobs` | Submit one bounded Python job |
| GET | `/jobs/{job_id}` | Retrieve persisted result metadata |

### Request

```json
{
  "code": "print('hello')",
  "files": {"input.csv": "x,y\n1,2"},
  "timeout_seconds": 30,
  "profile": "standard"
}
```

Profiles: `standard`, `data-analysis`. The selected profile is recorded as intent; available libraries are determined by the deployed image.

### Result

```json
{
  "job_id": "32-hex-character-id",
  "status": "PASS",
  "exit_code": 0,
  "stdout": "hello\n",
  "stderr": "",
  "artifacts": [{"name": "result.csv", "size_bytes": 24}],
  "runtime": "docker"
}
```

Statuses: `PASS`, `FAIL`, `TIMEOUT`. API/setup failures use HTTP errors. Persisted job results are stored under `.ekta/compute/jobs/{job_id}/result.json`.

## Authentication

When `EKTA_COMPUTE_API_TOKEN` is set, every job submission and result read requires `Authorization: Bearer <token>`. Without a token, requests are accepted only from loopback clients. Configure a random high-entropy token through the deployment secret manager; never commit it.

## Agent / MCP adapter contract

An MCP adapter should expose three tools mapped one-to-one to the HTTP API:
- `compute_capabilities()`
- `compute_submit(code, files, timeout_seconds, profile)`
- `compute_get_job(job_id)`

The adapter must not execute code itself, must not forward arbitrary environment variables, and must preserve job IDs, status, timestamps and artifact digests. It must enforce the same authentication and caller authorization as HTTP. This MCP adapter is a documented integration contract, not part of this initial implementation.

## GitHub Actions

The CI workflow runs unit tests and builds the worker image. GitHub-hosted runners are ephemeral CI workers, not a durable notebook service. Large datasets should use external artifact storage with explicit retention and licensing.
