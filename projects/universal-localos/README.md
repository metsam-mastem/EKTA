# Universal LocalOS

**Project ID:** ULOS  
**Version:** 0.1.0  
**Status:** MVP implemented; browser/device validation NOT RUN  
**Host:** `metsam-mastem/EKTA`

Universal LocalOS is a local-first, modular personal workbench with a hybrid evolution path toward optional AI, synchronization and hosted SaaS capabilities. The initial release is a browser-installable PWA and does not require an external service, account, API key, database server or paid infrastructure.

## Product boundary

This project is an application/workbench, not a bootable operating system, kernel or hypervisor. It remains a separate product from JARYAN OS. Any future integration must use an explicit adapter contract and a separately reviewed decision; no runtime or project ownership is implicitly shared.

## MVP capabilities

- RTL responsive dashboard.
- Local task and note management.
- Plugin manifest catalogue with enable/disable metadata.
- Versioned JSON workspace export/import with validation.
- Browser-local persistence.
- PWA app-shell caching for offline use after first localhost/HTTPS visit.

## Run

```bash
python -m http.server 8080
```

Open `http://localhost:8080`.

For offline PWA behavior, use `localhost` or HTTPS and allow the service worker to install. Opening via `file://` does not install a service worker.

## Verify

Requires Node.js 18+:

```bash
node --test tests/*.test.mjs
```

Recorded evidence at intake: 6 tests passed, 0 failed. Browser automation and physical-device validation are NOT RUN.

## Security and implementation limits

- Plugin entries are manifests only; arbitrary plugin code is not loaded or executed.
- Browser `localStorage` is not encrypted. Do not store credentials, secrets or high-sensitivity data.
- JSON imports are untrusted and must pass validation.
- The service worker caches the application shell, not user-data backups.
- No accounts, multi-tenancy, billing, cloud sync, hosted API or production SaaS control plane are included.

## Layout

- `src/` — domain core and UI application.
- `tests/` — Node.js built-in test suite.
- `plugins/` — plugin manifest schema.
- `docs/` — architecture, feasibility, work breakdown and acceptance criteria.
- `PROJECT.yml` — machine-readable project metadata and current evidence state.
- `releases/` — immutable source-package archives.
