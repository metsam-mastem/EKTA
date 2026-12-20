# MIV local API

This is a deliberately narrow local runtime slice, not the production network backend.

## Start

Requires Python 3.10+ with SQLite compiled with FTS5 (standard CPython builds usually include it).

```bash
cd projects/meysam-identity-vault
python server/local_api.py --init-empty
```

The service binds only to `127.0.0.1:8765`. Open `http://127.0.0.1:8765/` to load the owner PWA and claims workspace from the same origin. It refuses non-loopback binds, serves only an explicit static-file allowlist, accepts only the local Host/Origin, exposes a read-only public-document search endpoint, and opens the SQLite database in read-only mode for requests.

## API

- `GET /` redirects to `/app/index.html`; only allowlisted owner PWA assets are served.\n- `GET /api/health`: local runtime status.
- `POST /api/search`: JSON `{"query":"embedded firmware","limit":10}`; returns only records indexed with `visibility=PUBLIC`.
- All other routes, including write routes, are unavailable.

The index can be provisioned from a JSON array (or `{"documents":[...]}`) containing explicitly public document records:

```bash
python server/index_public.py --db .miv/data/public-index.sqlite3 --input public-documents.json
```

The importer enforces a 10 MiB input limit. Only records marked `visibility: "PUBLIC"` are indexed; reclassifying a record as private removes it from both the table and FTS index.

## Security boundary

- Loopback only; not a remotely deployable server.
- No login, OIDC, session, write API, sync, CORS or public internet exposure is implemented.
- Cross-origin POST requests are rejected; JSON content type is mandatory; request bodies and query sizes are bounded; rate limits and no-store/security headers are applied.
- The API returns public index data only. It must not be used for owner-private claims, evidence or secrets.
- The authenticated self-hosted API is a separate milestone. Google ID tokens must be validated server-side (signature, issuer, audience, expiry and CSRF controls), then mapped to a private owner allowlist. Do not treat authentication as authorization.
- Localhost is not a security boundary against malware or other processes running as the same OS user. Use OS account isolation and disk protection.

## Tests

```bash
python -m unittest discover -s server -p 'test_*.py' -v
```
