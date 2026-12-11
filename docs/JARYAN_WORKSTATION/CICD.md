# JARYAN Workstation — CI/CD

## Pipeline stages

1. **Checkout and environment** — supported Python version, dependency installation.
2. **Static validation** — compile Python modules and validate JSON schemas.
3. **Unit tests** — policy decisions, input rejection and API response contracts.
4. **Security checks** — verify no execution surface is exposed and loopback is the default.
5. **Integration tests** — FastAPI TestClient; no device access or network dependency.
6. **Evidence** — retain test output and commit SHA.
7. **Release (future)** — versioned packages, SBOM, checksums, signatures and provenance.

## Workflow behavior

- Trigger on pull requests and pushes affecting the JARYAN Workstation paths or its runtime/test dependencies.
- No deployment, device connection, flash, wipe, signing or release publication.
- CI is a verification gate, not a deployment authorization.
- Build artifacts must be immutable and linked to source revision.

## Release channels (target)

| Channel | Artifact | Gate |
|---|---|---|
| Linux Runtime | Python package / portable bundle | Unit, integration, security tests |
| Web Workbench | Static bundle | Contract and browser tests |
| Android | Debug APK first; signed release separately | Android build, permission audit, device matrix |
| OS Track | Reproducible image artifacts | Emulator/VM validation, provenance, explicit device-port gate |

## Rollback

Each release records source SHA, schema/API versions, dependency lock, artifact digest and migration state. Rollback must restore the prior runtime version without modifying user workspaces or canonical Git content.
