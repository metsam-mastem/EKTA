# Delivery Plan and Acceptance Gates

**Package:** EKTA-IF-CD-001  
**Status:** PROPOSED — estimates are planning estimates, not commitments.

## Delivery strategy

The ten opportunities form a portfolio, not ten simultaneous build projects. Deliver a small shared evidence contract first, then execute vertical slices in order of low cost, reuse and learning value.

## Phase 0 — Portfolio and preservation baseline

**Deliverables**
- Ten opportunity records in the existing Invention Factory catalog.
- Canonical owner crosswalk and explicit non-goals.
- Feature-branch and PR review boundary.

**Acceptance**
- JSON parses and validates against the existing invention-record schema.
- All related EKTA paths exist on the base revision.
- Existing IDs and records are unchanged.
- No existing PR is merged, closed, retargeted or modified.

**Estimate:** 0.5–1.5 engineering days.

## Phase 1 — Evidence and failure vertical slice

**Scope:** IF-F2A-001 and IF-VME-001, reusing UPDS/UCM and existing evidence records.

**Deliverables**
- One structured failure/lesson example with no fabricated cause.
- Revision-bound references to a real test/run only when available.
- Promotion rules for OBSERVED, INFERRED, TESTED and VERIFIED states.
- Focused validation tests if a code contract is introduced.

**Exit gate**
- A lesson cannot become VERIFIED without linked retest evidence.
- Superseded records remain traceable.
- Private or cross-project data is not exposed by default.

**Estimate:** 2–4 engineering days after schema/runtime audit.

## Phase 2 — Engineering Preflight and Capability Compiler

**Scope:** IF-PFL-001 and IF-CAP-001.

**Deliverables**
- Read-only problem intake contract.
- Deterministic capability plan referencing existing EKTA IDs.
- Target profile and compatibility assessment for one concrete target.
- Explicit criterion states: PASS, FAIL, NOT RUN, BLOCKED.

**Exit gate**
- Deterministic fixture tests pass.
- Missing evidence and unknowns are visible.
- No installation, build, network write or execution side effect occurs.

**Estimate:** 4–7 engineering days after EEE/Execution Environment code audit.

## Phase 3 — Knowledge Discovery and Polyglot Decision

**Scope:** IF-KDI-001 and IF-POL-001.

**Deliverables**
- One source-backed engineering case study.
- One language-selection ADR with hard constraints and sensitivity analysis.
- Reusable report template and evidence links.

**Exit gate**
- Every factual claim is source-linked.
- Trade-offs and uncertainty are explicit.
- Recommendation changes are traceable to changed requirements or weights.

**Estimate:** 3–5 engineering days, excluding external research and review latency.

## Phase 4 — Hardware Capability Assessment

**Scope:** IF-RND-001 and IF-DTC-001.

**Deliverables**
- One known hardware asset profile.
- Capability/constraint model with measured values clearly distinguished from datasheet values and unknowns.
- One bounded compatibility assessment.

**Exit gate**
- No unsafe power-on or modification is implied.
- Measurement method and instrument are recorded.
- A digital capability model is not represented as a validated physical simulation.

**Estimate:** 3–6 engineering days plus hardware availability and safe bench time.

## Phase 5 — Experiment Planning and Commercial Validation

**Scope:** IF-AEL-001 and IF-MKT-001.

**Deliverables**
- One reproducible software-only experiment plan and result record.
- One narrowly scoped service offer, customer hypothesis and discovery script.
- Cost/time capture template for a pilot.

**Exit gate**
- Experiment inputs and environment are pinned.
- Human authorization is required for physical execution.
- No market fit, revenue or product readiness claim is made without customer evidence.

**Estimate:** 3–6 engineering days plus external customer and experiment cycles.

## Global acceptance gates

| Gate | Requirement | Evidence |
|---|---|---|
| G0 — Scope | Canonical owner and non-goals identified | Crosswalk |
| G1 — Identity | IDs and references resolve | Schema/registry checks |
| G2 — Provenance | Claims link to exact sources/revisions | Source and claim records |
| G3 — Safety/security | Risks and permissions bounded | Review record |
| G4 — Determinism | Repeatable outputs where promised | Fixture tests |
| G5 — Verification | Tests run on exact branch head | CI/test run URL and SHA |
| G6 — Preservation | No unrelated deletion or history rewrite | Diff and changed-path audit |
| G7 — Promotion | Owner review before merge/release | Approved PR review |

## Current execution status

| Work item | Status | Evidence |
|---|---|---|
| Repository access and write permission | PASS | GitHub repository metadata |
| Base branch identified | PASS | `main` at `6ec848d1377c62e1a018ee28a7345e8c9db16c76` |
| Existing owner overlap reviewed | PASS | README, AGENTS, Invention Factory and PROMETHEUS documents |
| Feature branch created | PASS | `feat/invention-factory-capability-discovery-portfolio` |
| Catalog/schema compatibility | NOT RUN | Pending branch commit and validation |
| Repository CI | NOT RUN | Pending PR |
| Runtime or hardware implementation | NOT RUN | Out of scope for this documentation/catalog slice |
| Market validation | NOT RUN | No customer evidence gathered |

## Explicit next implementation slices

1. Add conformance tests for opportunity catalog records using the existing schema and ID uniqueness checks.
2. Implement IF-F2A-001 as a minimal evidence-linked record contract under the existing UPDS/UCM ownership.
3. Implement IF-PFL-001 as a read-only deterministic report for one target.
4. Extend EEE/YEE only if code-level audit confirms the missing capability composition behavior.
5. Keep all physical hardware and commercial activities behind explicit human approval and separate evidence gates.
