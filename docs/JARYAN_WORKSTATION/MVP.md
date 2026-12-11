# JARYAN Workstation — MVP Operation

## Purpose

Run a local control-plane service that reports its health, publishes its bounded capability set and previews action policy decisions without executing them.

## Requirements

- Python 3.11 or newer.
- EKTA project dependencies installed (FastAPI and Uvicorn).
- No root access, bootloader unlock, Android SDK, Docker or device mutation required.

## Start

From repository root:

```bash
PYTHONPATH=runtime python -m ekta_runtime.jaryan_workstation
```

Default address: `http://127.0.0.1:8765`.

The CLI accepts an optional port. Host binding remains loopback-only in V0.1. Do not expose this service through a reverse proxy or LAN tunnel.

## Verify

```bash
curl -fsS http://127.0.0.1:8765/api/v1/workstation/health
curl -fsS http://127.0.0.1:8765/api/v1/workstation/capabilities
```

Plan preview:

```bash
curl -fsS -X POST http://127.0.0.1:8765/api/v1/workstation/actions/plan \
  -H 'content-type: application/json' \
  -d '{"request_id":"demo-001","action":"inspect_workspace","target":"workspace:active","reason":"read-only inventory"}'
```

Expected decision: `DENY`. This is intentional. There is no authorization broker or execution engine in V0.1.

## Test

```bash
pytest -q tests/test_jaryan_workstation.py
```

## Stop

Stop the foreground process with Ctrl+C. No background service, boot persistence or Android startup integration is installed.

## Device safety

This MVP is independent of device flashing and partition operations. Do not use it to unlock the bootloader, change recovery, write partitions, flash firmware or wipe user data. No such feature is present or authorized.
