# Architecture and Component Contracts

**Document ID:** EKTA-JRP-ARCH-0001  
**Version:** 0.1.0  
**Status:** PROPOSED target architecture; reference MVP source added

## Architecture principles

1. Claim producers and claim verifiers are logically separated.
2. Observation collection is separated from verdict policy.
3. Every verdict is scoped to a revision, environment and acceptance criterion.
4. Probes are typed, bounded adapters; no unrestricted execution in the core.
5. EKTA canonical claim, evidence and traceability schemas remain authoritative.
6. Missing observations are represented explicitly, never converted into success.
7. Reports preserve source provenance and tool versions.
8. Probe observations are transient until explicitly promoted through EKTA's canonical traceability workflow.

## Logical components

| Component | Input | Output | Boundary |
|---|---|---|---|
| Request Parser | assessment request JSON | normalized request | schema validation only |
| Scope Resolver | subject, revision, environment | resolved target scope | no implicit target expansion |
| Probe Registry | approved probe IDs | probe adapters | allowlisted probes |
| Filesystem Probe | explicit root and paths | metadata and digests | read-only, root-confined |
| Git Probe | repository path | branch, HEAD, dirty state | local Git metadata only |
| Observation Collector | probe results | run-scoped observations | not canonical EKTA evidence |
| Evaluation Engine | criteria and check results | scoped verdict | deterministic policy |
| Report Renderer | request, observations, verdict | JSON report | no new factual inference |
| EKTA Traceability Adapter | validated report and canonical references | canonical evidence/link candidates | promotion and ID allocation remain governed |

## Runtime topology

```text
Claim Producer (human / agent / CI)
              |
              v
       Assessment Request
              |
              v
       Request Validator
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
       Run Observations
              |
              v
       Verdict Engine
              |
              v
       JSON Report
              |
              v
 EKTA Traceability Promotion (separate governed operation)
              |
              v
 Canonical Claim / Evidence / Traceability records
```

## Component interfaces

A probe returns check records containing stable check ID, status (`PASS`, `FAIL`, `NOT_RUN`, `BLOCKED`), summary, criterion references, observation references and limitations.

An observation records run-local ID, request ID, source locator, collection method, UTC timestamp, content digest, tool/version and target context.

The verdict engine alone applies aggregation rules. A probe cannot issue the global verdict.

## Extension points

Future adapters may cover source/dependency analysis, isolated builds and tests, API contracts, runtime behavior, CI/CD evidence, AI agent traces, data lineage, hardware instruments and research reproducibility. Each adapter requires a threat model, schema, permissions, deterministic fixtures and acceptance tests.

## Integration map

- `docs/TRACEABILITY_MODEL.md` and `schemas/claim.schema.json`, `evidence.schema.json`, `traceability-link.schema.json`: canonical traceability.
- `tools/validate_traceability.py`: canonical schema validation.
- EKTA VES / verification engineering: method and lifecycle crosswalk.
- EKTA AI Systems Engineering Atlas: agent evaluation and runtime telemetry crosswalk.
- EKTA Knowledge Intelligence: retrieval may supply context, but retrieval relevance is not verification.
- JARYAN Agent Engine: submits requests and consumes verdicts; cannot self-approve its own work.
