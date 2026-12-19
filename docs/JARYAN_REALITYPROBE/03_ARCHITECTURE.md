# Architecture and Component Contracts

**Document ID:** EKTA-JRP-ARCH-0001  
**Version:** 0.1.0  
**Status:** PROPOSED target architecture; reference MVP source added

## Architecture principles

1. Claim producers and claim verifiers are logically separated.
2. Evidence collection is separated from verdict policy.
3. Every verdict is scoped to a revision, environment and acceptance criterion.
4. Probes are typed, bounded adapters; no unrestricted execution in the core.
5. Canonical EKTA registries are reused; no parallel taxonomy or global ID system.
6. Missing evidence is represented explicitly, never converted into success.
7. Evidence and reports preserve source provenance and tool versions.

## Logical components

| Component | Input | Output | Boundary |
|---|---|---|---|
| Claim Parser | JSON claim manifest | normalized claim | schema validation only |
| Scope Resolver | subject, revision, environment | resolved target scope | no implicit target expansion |
| Probe Registry | approved probe IDs | probe adapters | allowlisted probes |
| Filesystem Probe | explicit root and paths | metadata and digests | read-only, root-confined |
| Git Probe | repository path | branch, HEAD, dirty state | local Git metadata only |
| Evidence Store | evidence records | JSON evidence ledger | append-oriented; local MVP file output |
| Evaluation Engine | criteria and check results | scoped verdict | deterministic policy |
| Report Renderer | claim, evidence, verdict | JSON report | no new factual inference |

## Runtime topology

```text
Claim Producer (human / agent / CI)
              |
              v
       Claim Manifest
              |
              v
       Claim Validator
              |
              v
       Scope Resolver
              |
       +------+------+
       |             |
       v             v
 Filesystem Probe  Git Probe
       |             |
       +------+------+
              v
       Evidence Ledger
              |
              v
       Verdict Engine
              |
              v
       JSON / Markdown Report
```

## Component interfaces

A probe returns a list of check records. Each check has:
- stable check ID;
- status: PASS, FAIL, NOT_RUN or BLOCKED;
- summary;
- optional observed value;
- evidence references;
- limitations.

Evidence records include:
- evidence ID;
- claim ID;
- source locator;
- collection method;
- collection timestamp (UTC);
- media/content type;
- SHA-256 digest when bytes or canonical JSON are available;
- tool name and version;
- target revision/environment.

A probe must not decide the global verdict. The verdict engine alone applies aggregation rules.

## Extension points

Future adapters may cover:
- source and dependency analysis;
- build and test execution in isolated sandboxes;
- API contract and runtime observation;
- CI/CD deployment evidence;
- AI agent tool-call traces and policy compliance;
- data pipeline lineage and freshness;
- hardware measurement via explicitly authorized instrument adapters;
- research reproducibility and source-quality assessment.

Each adapter requires a threat model, schema, permissions, deterministic fixtures and acceptance tests before registration.

## Integration map

- EKTA evidence/provenance conventions: source of record.
- EKTA VES / verification engineering: method and lifecycle crosswalk.
- EKTA AI Systems Engineering Atlas: agent evaluation and runtime telemetry crosswalk.
- EKTA Knowledge Intelligence: retrieval may supply context, but retrieval relevance is not verification.
- JARYAN Agent Engine: submits claims and receives verdicts; cannot self-approve its own work.
