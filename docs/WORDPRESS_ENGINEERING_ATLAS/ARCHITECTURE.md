# WPEA Architecture and Integration Contract

## Context

EKTA already has an Atlas of Atlases, Software Intelligence Atlas, source/provenance conventions, schemas, tests and a modular-monolith knowledge environment. WPEA must reuse these authorities and avoid parallel registries.

## Logical components

| Component | Responsibility | Persistence |
|---|---|---|
| Atlas descriptor | Scope, IDs, status, navigation | Atlas registry |
| Knowledge records | Concepts, APIs, procedures, patterns, ADRs | Canonical docs/encyclopedia |
| Source catalog | Upstream repositories, docs, releases, licenses | `sources.json` initially; later shared source registry |
| Artifact acquisition | Resolve/download official release artifacts | Local cache / external artifact storage |
| Compatibility matrix | WordPress/PHP/database/plugin/theme compatibility | Versioned structured data |
| Validation adapters | Static checks, tests, security and performance checks | Evidence records |
| Runtime adapters | Playground, wp-env, Docker, WP-CLI | Separate processes/containers |

## Integration rules

1. Stable identity: atlas ID `EKTA-ATL-000013`; preserve it across versions.
2. Canonical ownership: WPEA owns WordPress-specific knowledge; AoA owns only discovery metadata and relationships.
3. Source provenance: every external fact must carry source URL, upstream project, version/tag or access date, license and verification status.
4. Replaceable adapters: do not embed Docker, WP-CLI or a hosting provider as a mandatory dependency of the knowledge core.
5. Local-first: source metadata and docs remain readable offline; binaries are acquired on demand.
6. Security boundary: downloaded code is untrusted until license, integrity, malware and runtime checks are completed.
7. No hidden deployment: the atlas does not create hosting, DNS, payment, production sites or external accounts.
8. No unsupported status promotion: use TEST → EVALUATE → IDENTIFY DEVIATION → CORRECT → RETEST → RE-EVALUATE.

## Recommended runtime profiles

- **Research:** local docs, catalog, source links; no PHP runtime required.
- **Development:** wp-env or Docker with pinned PHP/database versions; disposable database and test credentials.
- **Compatibility:** matrix builds for supported WordPress/PHP/database combinations.
- **Sandbox demo:** WordPress Playground for browser-based experiments.
- **Production:** external managed or self-hosted WordPress; outside the atlas runtime and subject to deployment-specific controls.

## Architecture decision

Use a **modular monolith for EKTA's WPEA knowledge and catalog**, plus **process/container adapters** for WordPress execution. Do not use microservices for the atlas. WordPress itself is a PHP application with a plugin/theme extension architecture; it is not itself a SaaS or a microservice framework. A commercial SaaS built on WordPress is a separate product architecture decision, commonly involving tenant isolation, billing, provisioning, backups, upgrades and support.

## Acceptance criteria for later runtime work

- Pinned WordPress, PHP and database versions.
- Reproducible environment creation and teardown.
- No production credentials in repository or fixtures.
- Automated core/plugin/theme tests and coding standards.
- Backup and restore drill with measured recovery.
- Security scan and permission review.
- Performance baseline and regression threshold.
- Explicit compatibility and license report.
