# CI/CD and Release Engineering

## Pull request pipeline
1. Checkout exact commit with least-privilege token permissions.
2. Set up Python 3.11+.
3. Compile Python modules.
4. Run unit/integration tests with unittest.
5. Validate JSON/YAML/OpenAPI contracts and documentation.
6. Run static analysis and dependency audit when dependencies are introduced.
7. Preserve test reports/logs as workflow artifacts.

## Release pipeline (planned)
Build reproducible source archives and platform packages; generate SBOM and dependency/license inventory; verify checksums/provenance; sign artifacts with protected CI identity; publish only after owner approval and passing gates.

## Security constraints
- contents: read for validation workflows.
- No secrets required for unit tests.
- Pin third-party Actions to reviewed commit SHAs before production release.
- Never run untrusted pull-request code with write-capable secrets.
- Deploy/publish is a separate workflow requiring explicit approval.

CI green proves only the checks actually run on that commit. It does not prove Android hardware compatibility, sandbox strength, container availability, OS bootability or production security.
