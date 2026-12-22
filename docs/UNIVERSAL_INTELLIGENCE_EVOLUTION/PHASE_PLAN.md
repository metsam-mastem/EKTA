# Universal Intelligence Evolution — Phase Plan

**Status:** PROPOSED — planning baseline, not a delivery commitment.  
**Estimation unit:** engineering person-days (PD), excluding waiting time for external approvals, hardware, provider access or upstream reviews.

## Phases and gates

| Phase | Scope | Deliverables | Exit gate | Planning estimate |
|---|---|---|---|---:|
| 0 — Baseline & preservation | Full code-level inventory, current PR/workstream reconciliation, CI and overlap audit | Revision-pinned inventory, owner map, risk register, preservation baseline | No unresolved destructive change; owners and gaps evidence-backed | 3–5 PD |
| 1 — Canonical capability model | Cross-domain mapping for concepts, skills, tools, engines, agents and evidence | Reuse-first schema/crosswalk, examples, validator and compatibility policy | No duplicate IDs/taxonomy/registries; conformance fixtures pass | 5–8 PD |
| 2 — Knowledge Compiler slice | One narrow source-to-reviewed-knowledge pipeline | Intake manifest, normalized record, provenance, validation, review artifact and tests | One complete reproducible source→record→review→projection flow | 8–12 PD |
| 3 — Skill & capability composition | Skill Genome MVP linked to canonical knowledge and tools | Composition records, prerequisites, assessment rubric and capability resolver integration | Example multi-domain skill resolves dependencies and assessment evidence | 6–10 PD |
| 4 — Intelligence Council slice | Role-separated planner, researcher, implementer, reviewer and auditor | Contracts, bounded routing, evidence bundle, policy gates and evaluation tests | A representative task completes with traceable evidence and no unauthorized side effects | 10–16 PD |
| 5 — Discovery & invention loop | Hypothesis, prior-art, experiment and decision trace | Invention Factory integration, experiment manifest, hypothesis status and evidence links | One research/invention case moves from question to evaluated experiment record | 8–14 PD |
| 6 — Simulation adapters | Reproducible simulation/experiment integration | At least one domain adapter, pinned environment and result/evidence record | Repeated run meets declared tolerance; failures remain visible | 8–14 PD |
| 7 — Controlled evolution | System model, drift detection, proposal queue and rollback | Read-only system inventory, impact report, isolated draft and review workflow | EKTA proposes a tested change but cannot self-approve or self-promote | 8–12 PD |

**Indicative total for the bounded first program release:** 56–91 PD.

This is not an estimate for cataloguing all human knowledge or implementing every domain simulator. The knowledge universe and adapter ecosystem are open-ended and will continue as a governed portfolio after the first release.

## Calendar interpretation

- One engineer at full-time capacity: approximately 12–19 working weeks of focused engineering, before external dependencies and review queues.
- Two engineers with clear subsystem ownership: approximately 7–12 calendar weeks is a possible planning range, not a guaranteed linear speed-up.
- Part-time or intermittent execution: calendar completion cannot be inferred from person-day estimates.

The estimate must be recalibrated after Phase 0 because several foundations already exist and may reduce scope, while uninspected implementation gaps may increase it. Do not publish a fixed completion date before the baseline inventory, current CI state and scope are verified.

## Sequencing and parallelism

- Phase 0 is a prerequisite.
- Phases 1 and 2 establish the shared semantic contract and first proof of value.
- Phase 3 can begin after the capability contract is stable.
- Phase 4 reuses existing agent/orchestration ownership and must not create parallel registries.
- Phase 5 may reuse Invention Factory and Opportunity Radar immediately.
- Phase 6 is adapter-driven and domain-specific; do not build a universal simulator.
- Phase 7 depends on Studio self-evolution governance and isolated test/review capabilities.

## Delivery policy

Each phase is divided into small PRs. Every PR records:
- exact base and head SHA;
- changed paths and addition/deletion counts;
- tests actually run and exact CI run;
- preservation and compatibility result;
- unresolved risks and follow-up issues;
- rollback or revert path.

A green CI run validates only the checks it actually executed. It does not establish scientific validity, safety certification, legal clearance, product-market fit or production readiness.
