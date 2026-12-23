# AERIS Initial Audit Report

**Document ID:** AERIS-AUD-0001  
**Version:** 0.1.0  
**Status:** IN PROGRESS — read-only baseline review  
**Audit date:** 2026-12-23  
**Repository baseline:** `main@22b763365c83bbe9bb5b3da0ac31013d8c2976d3`

## 1. Scope and method

Read-only review of the live EKTA repository metadata, root tree, relevant architecture documents, existing agent/workflow contracts, and open pull request #446. This is not a full source-code audit, security penetration test, independent verification campaign, or full CI run.

Repository facts observed from GitHub API:
- Default branch: `main`.
- Repository visibility: public.
- Repository permission returned for the connected account: admin, maintain, push, pull.
- Main tree response: 3,736 entries; response was not truncated.
- Repository metadata reported 48 open issues.
- The fetched open-PR page contained 32 entries; this is a page-level count, not a complete all-pages census.
- Latest observed main commit: `22b763365c83bbe9bb5b3da0ac31013d8c2976d3`.

## 2. Architecture findings

### AUD-001 — Existing control-plane duplication risk
**Severity:** HIGH  
**Evidence:** `docs/AGENT_ECOSYSTEM/README.md`, `docs/PLUGIN_ORCHESTRATION/README.md`, `docs/AI_PLATFORM_RUNTIME/README.md`, `docs/RUNTIME_MODES/ARCHITECTURE.md`, `docs/WBR/ARCHITECTURE.md`.  
**Finding:** EKTA already defines agent profiles, plugin capabilities, deterministic DAG planning, model gateway, runtime modes, workspace boundaries, evidence and a target execution broker. AERIS must not implement parallel registries or control planes.  
**Required action:** Establish an ownership/capability crosswalk and extend only a proven gap.  
**Status:** OPEN.

### AUD-002 — Agent registry is not an executable agent runtime
**Severity:** HIGH  
**Evidence:** `docs/AGENT_ECOSYSTEM/README.md` and `docs/AGENT_ECOSYSTEM/FACTORY_RUNTIME.md`.  
**Finding:** Existing agent foundation is profile registration, descriptor generation and plan-only routing. Autonomous loops, persistent queues, execution broker, sandbox, credential service and live multi-agent execution are documented as not implemented.  
**Required action:** Treat execution as a separate gated capability; do not infer availability from registration.  
**Status:** OPEN.

### AUD-003 — RINGFORGE PR #446 requires independent review
**Severity:** HIGH  
**Evidence:** https://github.com/metsam-mastem/EKTA/pull/446  
**Finding:** PR #446 introduces byte scanning, deterministic traversal, stage dispatch, dynamic task discovery, an in-memory controller and a JSONL journal. Its own design states that durable checkpoint serialization/restoration and semantic parsing are not implemented.  
**Required action:** Review the full branch diff, tests, concurrency behavior, file mutation semantics, state recovery and sensitive-data handling before accepting it as a reusable execution component.  
**Status:** OPEN.

### AUD-004 — RINGFORGE resume semantics are incomplete
**Severity:** HIGH  
**Evidence:** PR #446 `ekta_runtime/ringforge.py`.  
**Finding:** The controller selects only PENDING tasks. A task left RUNNING in a restored or reused state is counted as pending by the observer but is not selected for execution; the controller can return a non-closed result without a recovery transition. Durable checkpoint restoration is also explicitly absent.  
**Required action:** Define lease ownership, attempt identity, crash recovery, stale RUNNING handling, idempotency and atomic persistence before claiming resumability.  
**Status:** OPEN.

### AUD-005 — Byte scan does not establish immutable source snapshot
**Severity:** MEDIUM  
**Evidence:** PR #446 `scan_file_bytes`.  
**Finding:** The scanner streams a path and obtains file size after reading. A concurrent file mutation can make observed bytes, final size and digest refer to different moments. The current `complete` property compares only byte count to the later stat size.  
**Required action:** Bind scans to immutable content or detect mutation using pre/post metadata and a defined retry/block policy; test concurrent truncate, append and replace cases.  
**Status:** OPEN.

### AUD-006 — Journal payload may include sensitive task content
**Severity:** HIGH  
**Evidence:** PR #446 logs `asdict(task)` for task start/block/failure events; task includes arbitrary payload and exception text is persisted.  
**Finding:** The journal has no demonstrated field-level redaction or classification policy. Secrets or private content may enter durable logs.  
**Required action:** Define structured allowlisted event fields, secret redaction, payload reference-only logging, size limits and retention. Add negative tests.  
**Status:** OPEN.

### AUD-007 — Initial task identity and journal recovery contracts need strengthening
**Severity:** MEDIUM  
**Evidence:** PR #446 controller and journal implementation.  
**Finding:** Duplicate IDs are checked for dynamically discovered tasks but not for the initial task list. Journal append is durable at the file level but no replay/reconstruction protocol, event schema version, corruption recovery or atomic checkpoint relation is implemented.  
**Required action:** Enforce global task-ID uniqueness at intake and specify versioned event schemas plus deterministic replay/checkpoint rules.  
**Status:** OPEN.

### AUD-008 — CI evidence is mixed and commit-specific
**Severity:** HIGH  
**Evidence:** GitHub Actions runs for PR #446 at commit `66e4468bddc95ff146114d48e072aabcc4927747`.  
**Finding:** Two workflows reported success for the latest observed PR commit, while a Change Ledger `pull_request_target` run reported `startup_failure`. Earlier validation attempts include failure/cancellation. Green CI does not cover unimplemented persistence or untested threat scenarios.  
**Required action:** Resolve the workflow startup failure, inspect exact job logs, and require a complete evidence matrix at the final candidate SHA.  
**Status:** OPEN.

### AUD-009 — Main branch is not protected
**Severity:** HIGH  
**Evidence:** GitHub API branch response for `main` reported `protected=false`.  
**Finding:** The default branch lacks GitHub branch protection according to the returned metadata.  
**Required action:** Propose branch protection/rulesets and required status checks. Configuration change requires explicit governance review.  
**Status:** OPEN.

### AUD-010 — Multiple open workstreams create integration collision risk
**Severity:** HIGH  
**Evidence:** Open PR list includes #445, #437, #433, #432, #429, #427 and #446, among others. Several PRs target stale base SHAs rather than the current main SHA.  
**Finding:** AERIS changes can collide with active architecture, execution, runtime and content-distribution work.  
**Required action:** Map changed paths and dependency edges for all relevant PRs; do not overwrite or merge their work. Rebase/sync only under explicit owner and branch-specific authorization.  
**Status:** OPEN.

## 3. Immediate design constraints

1. Reuse existing EKTA registries and workflow planner.
2. Keep planning side-effect-free.
3. Enforce authorization at dispatch time.
4. Use durable state separate from append-only evidence history.
5. Retry only idempotent operations or operations with explicit compensation.
6. Treat empty queue as insufficient proof of completion.
7. Make source snapshot identity and scope part of every completion claim.
8. Keep independent assurance separate from implementation ownership.
9. Record every result against an exact commit and environment.
10. Preserve all existing branches, PRs, files and history.

## 4. Audit limitations

- No local checkout or full repository test suite was executed in this audit pass.
- No complete all-pages PR/issue census was performed.
- No secret scan, SAST, dependency scan, fuzzing, load test or penetration test was run.
- No independent NASA compliance assessment was performed.
- No Nature research claims are treated as normative standards.
- Findings are preliminary and must be retested against the exact PR head and current mainline.

## 5. Disposition

No merge, deletion, branch rewrite, deployment or production change was performed. Findings remain OPEN pending evidence-backed corrective actions.


### AUD-011 — Change Ledger concurrent-write conflict
**Severity:** HIGH  
**Evidence:** Workflow run https://github.com/metsam-mastem/EKTA/actions/runs/51216503220, job log; GitHub returned HTTP 409 because the default branch head changed between the workflow's read and create/update operation.  
**Finding:** Multiple rapid commits can trigger concurrent ledger writers. The workflow performs a read-then-write against the default branch without an atomic compare-and-swap retry/reconciliation path. In this audit, six sequential file commits also caused overlapping validation runs, several of which were cancelled as newer commits arrived.  
**Required action:** Batch related changes into one tree/commit; make ledger writes concurrency-safe using a serialized writer or bounded optimistic retry that refreshes the branch SHA and handles already-created event IDs idempotently. Add a concurrency test or controlled Actions stress test.  
**Status:** OPEN.
