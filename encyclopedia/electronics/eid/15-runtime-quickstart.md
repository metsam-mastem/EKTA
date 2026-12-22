# EID Runtime Quickstart

**Target:** EID 0.2.0-dev.1 · **Runtime:** EKTA local-first FastAPI

## 1. Install

From the repository root, create and activate a Python 3.11+ virtual environment, then install the project dependencies:

```bash
python -m venv .venv
# Linux / macOS
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1

python -m pip install -e ".[dev]"
```

## 2. Validate before starting

```bash
python tools/validate_docs.py
python tools/validate_eid.py
python -m unittest tests.test_eid -v
python tools/validate_frontend.py
```

Do not continue if a required validation fails.

## 3. Start the local runtime

```bash
uvicorn ekta_runtime.api:app --app-dir runtime --host 127.0.0.1 --port 8000
```

Open:
- Main EKTA explorer: http://127.0.0.1:8000/
- EID workbench: http://127.0.0.1:8000/eid
- API docs: http://127.0.0.1:8000/docs

The default binding is loopback-only. Do not expose this unauthenticated runtime to a LAN, public IP or reverse proxy. Public deployment requires a separate security review, authentication, authorization, TLS, rate limits and data-access policy.

## 4. Read-only API

```bash
curl http://127.0.0.1:8000/api/v1/eid/cases
curl http://127.0.0.1:8000/api/v1/eid/cases?q=7N60C
curl http://127.0.0.1:8000/api/v1/eid/cases/EID-CASE-0001
curl http://127.0.0.1:8000/api/v1/eid/taxonomy
curl "http://127.0.0.1:8000/api/v1/search?q=7N60C"
```

## 5. Canonical data boundaries

- Structured case records: `encyclopedia/electronics/eid/cases/*.json`
- Human-readable investigation records: `encyclopedia/electronics/eid/cases/*.md`
- Record contracts: `encyclopedia/electronics/eid/schemas/`
- Component and package taxonomies: `encyclopedia/electronics/eid/taxonomy/`

The browser and API are read-only. Edit canonical records through a reviewed Git change, run the validators, and merge only after CI passes. The API never writes or promotes identity.

## 6. Troubleshooting

| Symptom | Check |
|---|---|
| Runtime exits during import | Run `python tools/validate_eid.py`; inspect schema, taxonomy and case errors |
| EID page returns 404 | Confirm `runtime/web/eid.html` exists and restart the runtime |
| Case list is empty | Confirm JSON files are under the canonical `cases/` directory and filenames match case IDs |
| API returns 404 for a case | Check exact case ID and whether the record passed startup validation |
| Browser cannot connect | Confirm the server is running on 127.0.0.1:8000 and no local firewall/browser restriction blocks it |

## 7. Known limitations

No OCR, automatic marking resolution, PDF text/table extraction, manufacturer API integration, electrical test automation, authenticity detection, user authentication or canonical write API is included in this development baseline.
