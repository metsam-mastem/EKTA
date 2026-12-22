# EKTA Computational Execution Engine (ECEE)

**ID:** EKTA-ECEE-0001  
**Version:** 0.1.0  
**Status:** IMPLEMENTATION BASELINE — Docker adapter; remote adapters are contracts, not claimed as operational.

ECEE provides an independent Python execution path for analysis jobs that exceed a conversational tool's practical file, runtime, or memory envelope. It does not bypass ChatGPT product limits or automatically gain access to ChatGPT's private execution environment. ChatGPT or another agent must submit a job through an authorized API/MCP/CLI connection and consume its result.

## Architecture

`AI / Human → Execution Gateway → Job API → Docker-isolated Python worker → Artifact inventory → caller`

Canonical implementation: `runtime/ekta_runtime/compute.py`. The API is mounted by the existing EKTA FastAPI application at `/api/v1/compute/*`. Existing EKTA runtime, workbench, execution-lab and artifact policies remain authoritative; ECEE is an adapter, not a second orchestration registry.

## Capabilities

- Python 3 execution in a disposable container.
- Standard and data-analysis profiles (profile labels are capability metadata; image contents determine installed packages).
- UTF-8 code and text-file inputs with path traversal protection.
- Network disabled, read-only container root, non-root UID mapped from the API worker, dropped Linux capabilities, no-new-privileges, PID/memory/CPU limits and bounded wall time.
- Captured stdout/stderr and bounded output artifact inventory.
- Capability discovery and job-result retrieval endpoints.
- Local-first deployment; optional remote workers can be added behind the same contract.

## Quick start (Linux host with Docker)

1. Build the worker image: `docker build -t ekta-python-runner:0.1.0 projects/compute-engine`.
2. Install EKTA: `python -m pip install -e '.[dev]'`.
3. Start the existing API: `uvicorn ekta_runtime.api:app --host 127.0.0.1 --port 8000`.
4. Discover capabilities: `curl http://127.0.0.1:8000/api/v1/compute/capabilities`.
5. Submit a job using the example below.

If the API is exposed beyond loopback, set a strong `EKTA_COMPUTE_API_TOKEN` and use HTTPS at a trusted reverse proxy. The Docker daemon socket is highly privileged; run the API worker on a dedicated host and do not mount the socket into unrelated services.

## Submit a job

```bash
curl -X POST http://127.0.0.1:8000/api/v1/compute/jobs \
  -H 'Content-Type: application/json' \
  -d '{
    "profile":"data-analysis",
    "timeout_seconds":30,
    "code":"import pandas as pd\ndf=pd.read_csv(\"/workspace/input/sales.csv\")\nprint(df.describe().to_json())",
    "files":{"sales.csv":"amount,region\n12,north\n18,south"}
  }'
```

The response contains `job_id`, `status`, `stdout`, `stderr`, `exit_code`, timestamps and an artifact inventory. Retrieve the persisted result from `GET /api/v1/compute/jobs/{job_id}`. Artifacts are currently inventoried, not publicly downloadable; a later artifact-service adapter must apply EKTA's canonical artifact authorization and retention policies before exposing download routes.

## Profiles and packages

The baseline image intentionally remains small. Add reviewed packages to `projects/compute-engine/requirements.txt`, pin versions, rebuild the image and run the test workflow. A suggested analysis profile includes NumPy, Pandas, SciPy, Matplotlib, openpyxl, pyarrow and Jupyter. Jupyter is not exposed as a public service in this baseline; notebook execution should be a separately authenticated adapter.

## Integrations

- FastAPI: implemented router in the existing EKTA API.
- CLI: use curl initially; a dedicated CLI adapter can call the same HTTP contract.
- MCP: expose the capability and submit/get endpoints through a separately authenticated MCP server; no MCP server is claimed as implemented by this commit.
- GitHub Actions: CI builds and tests the runner image. Actions is not a persistent interactive compute host.
- Termux: Termux can call a remote ECEE endpoint; running Docker locally on Android is not assumed.
- Remote workers: implement an adapter against the job contract; require worker identity, TLS, token rotation, quotas and artifact provenance.

## Status vocabulary

- `PASS`: a test or job returned success with evidence.
- `FAIL`: execution or test returned a failure.
- `NOT RUN`: not executed.
- `BLOCKED`: prerequisite unavailable (for example Docker daemon or runner image).
No production-readiness claim is made from the existence of this specification.
