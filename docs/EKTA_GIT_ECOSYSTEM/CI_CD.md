# EKTA CI/CD Baseline

## Pipeline stages

1. Validate: manifest/schema/format/links.
2. Lint: language-specific static checks.
3. Test: unit and integration tests.
4. Security: dependency and secret scanning.
5. Build: reproducible build where possible.
6. Package: versioned artifact with checksums.
7. Provenance: commit SHA, workflow run, toolchain and SBOM metadata.
8. Release: tag and release notes after approval.
9. Deploy: environment-protected, manual approval for production.

## Branch policy

- `main` protected.
- Feature branches short-lived.
- PR required for shared or production code.
- At least one successful CI run before merge.
- CODEOWNERS for high-impact paths where ownership is known.
- No forced push to protected branches except a documented recovery procedure.

## Reusable workflows

Central workflows should be version-pinned by immutable commit or release tag. Consumer repositories must explicitly select language/runtime and permissions. Use least-privilege `GITHUB_TOKEN`; set workflow permissions explicitly.

## Minimal example

```yaml
name: validate
on:
  pull_request:
  push:
    branches: [main]
permissions:
  contents: read
jobs:
  manifest:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Validate manifest
        run: |
          test -f manifest.yaml
          python scripts/validate_manifest.py manifest.yaml
```

This is a baseline illustration. The referenced validator must be implemented and pinned action versions should be reviewed before production use.

## Release rules

- Semantic Versioning where applicable.
- Changelog and release notes.
- SBOM for distributable software where feasible.
- SHA-256 checksums for artifacts.
- Signed tags/releases for sensitive components where key management is ready.
- Hardware/firmware releases include board revision, toolchain, build flags, programming instructions and test evidence.

## Security gates

Never print secrets; never grant write-all permissions to CI by default; pin third-party actions to reviewed immutable SHAs for hardened production pipelines; isolate untrusted PR workflows from privileged deployment secrets.
