# EKTA Studio — Self-Evolution Governance

**Status:** PROPOSED  
**Principle:** self-improvement is allowed; self-authorization is not.

## 1. Definition

Self-evolution means EKTA can inspect its own repository and runtime, construct a versioned system model, detect inconsistencies, propose improvements, create isolated changes, run checks and produce evidence. It does not mean unrestricted autonomous mutation.

## 2. Closed-loop lifecycle

`OBSERVE → MODEL → DIAGNOSE → PROPOSE → PLAN → SANDBOX → TEST → REVIEW → APPROVE → PROMOTE → MONITOR`

- Observe: scan repository, routes, schemas, tests, dependencies and docs.
- Model: construct a revision-bound system graph.
- Diagnose: detect broken links, uncovered interfaces, stale docs, risky dependencies and test gaps.
- Propose: produce an evidence-backed change request with expected impact.
- Plan: define files, tests, rollback and acceptance criteria.
- Sandbox: use isolated worktree/container and constrained capabilities.
- Test: execute deterministic checks and capture logs.
- Review: independent reviewer evaluates diff and evidence.
- Approve: authorized human approves high-impact changes.
- Promote: commit/PR through normal governance.
- Monitor: detect regressions and record outcomes.

## 3. Autonomy levels

| Level | Allowed behavior | Approval |
|---|---|---|
| L0 Observe | Read, index, summarize, report drift | No write |
| L1 Recommend | Propose tasks, patches and ADRs | Human selects |
| L2 Sandbox | Write isolated drafts, run allowed tests | Explicit task authorization |
| L3 Branch | Commit to feature branch and open PR | Explicit bounded authorization |
| L4 Promote | Merge, release, publish, change policy or permissions | Separate explicit approval per action |

No agent may grant itself a higher autonomy level.

## 4. Protected operations

Require explicit approval:
- merge to protected/default branch;
- deletion, bulk moves, renames or schema migrations;
- package installation that changes host environment;
- network access beyond allowlisted sources;
- access to secrets, credentials or personal data;
- production deployment, publication or paid services;
- changing agent permissions, policies or approval rules;
- irreversible hardware/device operations.

## 5. Evidence contract

Every self-change proposal includes:
- request and rationale;
- exact base commit and target branch;
- affected paths and dependency graph;
- expected behavior and acceptance criteria;
- threat/risk assessment;
- test plan and actual command results;
- diff and preservation report;
- rollback instructions;
- reviewer and approval record;
- final commit/PR reference.

Evidence states are `PASS`, `FAIL`, `NOT RUN`, `BLOCKED`. Never infer PASS from a command being configured or a workflow file existing.

## 6. Anti-recursion and stability controls

- The agent cannot modify its active policy or execution broker in the same change without independent review.
- Changes to schemas, identity systems, permission boundaries and update mechanisms require elevated review.
- Limit autonomous iteration count, execution time, resource use and network scope.
- Require a stable baseline and rollback point before each promotion.
- Detect self-referential tasks and prevent repeated proposal loops.
- Use independent tests/reviewers for changes to agent or validator behavior.

## 7. TEIR quality loop

**Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate.**

A failed test remains visible. Corrections must not erase the original failure evidence. Final reports link both the initial deviation and the retest result.
