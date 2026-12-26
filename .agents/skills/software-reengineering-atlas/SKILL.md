---
name: software-reengineering-atlas
description: Research, classify, plan and validate software rewrites, reimplementations, language migrations and modernization efforts within EKTA ESIA.
---

# Software Reengineering Atlas Skill

## Trigger

Use when evaluating a software rewrite, language migration, replacement implementation, compatibility layer, modernization or performance-driven reimplementation.

## Required sequence

1. Read `AGENTS.md`, ESIA documentation and this atlas.
2. Search ESIA catalog and repository before creating a new record.
3. Resolve the canonical upstream project and exact migration scope.
4. Classify the case as rewrite, reimplementation, rebuild, modernization or partial language migration.
5. Record original and target technologies, boundaries, source URLs, dates, evidence status and uncertainty.
6. Check exact upstream license and dependency obligations; never infer license from public visibility.
7. Define observable compatibility contracts before implementation.
8. Create baseline fixtures and tests before writing replacement logic.
9. Use differential tests, fuzzing and failure-mode tests as appropriate.
10. Benchmark equivalent workloads and report hardware, versions, configuration and distributions.
11. Keep execution isolated and approval-gated; never execute untrusted source during discovery.
12. Record rollout, rollback, data recovery and operational cost.
13. Run the catalog validator and relevant tests; report exact commands and evidence.
14. Keep unverified claims UNVERIFIED and tests not executed as NOT_RUN.

## Decision criteria

Evaluate correctness, compatibility, security, memory, CPU, latency, throughput, startup, binary size, build complexity, maintenance, ecosystem maturity, license, deployment constraints and total cost. A language change alone is not a business case.

## Prohibited shortcuts

- Do not call an alternative a rewrite without evidence.
- Do not claim performance gains without reproducible workloads.
- Do not claim a project has migrated all components based on a partial migration.
- Do not copy or execute upstream code without license and security review.
- Do not merge, publish, deploy or alter production traffic without explicit authorization.
