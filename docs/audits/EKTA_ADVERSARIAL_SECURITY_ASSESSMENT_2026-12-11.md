# EKTA Adversarial Security Assessment — 2026-12-11

**ID:** EKTA-SEC-AUD-2026-12-11  
**Repository:** https://github.com/metsam-mastem/EKTA  
**Assessment type:** Authorized, repository-scoped defensive adversarial review  
**Baseline:** `main` at assessment start; current observed main SHA `e60de6ac69fba5d70cd4d0752e6d2dd4e0806deb`  
**Status:** PARTIAL — repository and CI configuration reviewed; application runtime not fully exercised  
**Evidence rule:** Findings distinguish directly observed configuration from controls that could not be verified.

## 1. Scope and method

Reviewed repository metadata, branch inventory, open pull requests, GitHub Actions workflow definitions and recent run states, agent/runtime security specifications, selected Python security/runtime modules and tests, project submodule declarations, and package metadata.

No external hosts, user accounts, production services, or third-party systems were attacked. No credentials were requested, read, or tested. No destructive tests, exploit payloads against live services, dependency installation, or deployment were performed.

## 2. Executive result

The repository has useful security design work: default-deny capability language, staged/non-canonical writes, scoped single-use approvals, encrypted local secret storage, and tests for selected approval/vault/workspace behaviors. However, several repository-level controls were absent or not evidenced at the assessment baseline. Security design documents explicitly label important controls as proposed; they must not be interpreted as implemented runtime guarantees.

## 3. Findings

### F-01 — Default branch has no reported branch protection
- **Severity:** HIGH
- **Evidence:** GitHub branch inventory reported `protected: false` for `main` and all returned branches. Repository rulesets endpoint returned an empty array.
- **Impact:** A direct push or unreviewed change to the canonical branch may bypass required review/status-check gates if repository settings do not enforce equivalent controls elsewhere.
- **Correction in this change:** No API-level branch-protection mutation was attempted. The available GitHub connection denied access to the branch-protection administration endpoint. This requires owner-side repository settings.
- **Required control:** Protect `main`; require pull requests, at least one approval where feasible, dismissal of stale approvals, required CI checks, conversation resolution, and block force-push/deletion. Require linear history if compatible with the project's merge policy.
- **Verification:** NOT RUN — administrative write capability unavailable.

### F-02 — GitHub Actions jobs had no explicit token permission ceiling
- **Severity:** HIGH
- **Evidence:** Both checked-in workflows omitted a top-level `permissions` declaration.
- **Impact:** Effective token permissions depend on repository/organization defaults and may exceed the read-only needs of validation jobs.
- **Correction:** Added explicit `permissions: contents: read` to both workflows on the assessment branch.
- **Verification:** PASS — exact PR head `f91a1028c769096d29db86a20ead2c2a57375e15`; EKTA validation run `48707525227` completed successfully.

### F-03 — Checkout credentials persisted in the job workspace by default
- **Severity:** MEDIUM
- **Evidence:** Workflow checkout steps did not set `persist-credentials: false`.
- **Impact:** The checkout action may persist the workflow token in local Git configuration for subsequent steps. Validation jobs do not require authenticated Git pushes.
- **Correction:** Set `persist-credentials: false` for both workflow checkout steps.
- **Verification:** PASS — exact PR head `f91a1028c769096d29db86a20ead2c2a57375e15`; EKTA validation run `48707525227` completed successfully.

### F-04 — CI jobs had no explicit maximum execution time
- **Severity:** MEDIUM
- **Evidence:** Neither workflow declared `timeout-minutes`.
- **Impact:** Hung or unexpectedly expensive jobs can consume runner time and delay feedback.
- **Correction:** Added a 30-minute limit to the Python validation job and 15 minutes to the Rust job.
- **Verification:** Configuration change committed to the assessment branch; execution pending.

### F-05 — Python dependency vulnerability audit was not part of CI
- **Severity:** MEDIUM
- **Evidence:** The Python workflow installed editable extras and ran validators/tests but did not run a dependency vulnerability audit. No dependency lockfile was found in the repository tree reviewed.
- **Impact:** Known vulnerabilities in the resolved environment may not be surfaced by the current validation gate; unconstrained compatible ranges can resolve to different versions over time.
- **Correction:** Added a `pip-audit` step against the installed CI environment.
- **Residual:** Dependency lock/constraints and hash verification are still required for reproducible builds. The audit covers the installed CI environment, not every optional or future resolution.
- **Verification:** PASS — exact PR head `f91a1028c769096d29db86a20ead2c2a57375e15`; `pip-audit` reported `No known vulnerabilities found` in run `48707525227`.

### F-06 — Third-party GitHub Actions are referenced by mutable version tags
- **Severity:** MEDIUM
- **Evidence:** Workflow uses references such as `actions/checkout@v4`, `actions/setup-python@v5`, and `dtolnay/rust-toolchain@stable`.
- **Impact:** Tags can move; this weakens supply-chain immutability and makes exact action provenance harder to establish.
- **Correction:** NOT APPLIED. Exact upstream commit SHAs and update policy must be verified before pinning; fabricated or guessed SHAs are unacceptable.
- **Required control:** Pin actions to verified full commit SHAs, retain readable version comments, and automate reviewed updates.

### F-07 — Security specifications are not proof of implementation
- **Severity:** HIGH (assurance gap)
- **Evidence:** `docs/AGENT_ECOSYSTEM/SECURITY_MODEL.md`, `docs/ENGINEERING_ENABLEMENT/SECURITY_MODEL.md`, and `docs/UAPGE/SECURITY_MODEL.md` identify themselves as PROPOSED baselines and explicitly list controls/tests not yet implemented.
- **Impact:** Consumers may overestimate runtime isolation, approval enforcement, tenant separation, credential brokerage, archive safety, or incident-response automation if design language is treated as operational evidence.
- **Correction:** This assessment records implementation status separately from design intent. No proposed control is promoted to IMPLEMENTED or VALIDATED here.
- **Required control:** Map every control to code, test, CI gate, evidence artifact, and owner; mark missing links NOT_IMPLEMENTED.

### F-08 — Open PR #7 is explicitly incomplete and non-mergeable
- **Severity:** HIGH (integrity / change-control)
- **Evidence:** PR #7 is Draft. Its body reports only 1 of 15 archive records transferred, provenance/licensing and schema review pending, a canonical ID collision for `EKTA-CON-000008`, and a branch 3 commits ahead / 47 behind main at the recorded blocker.
- **Impact:** Merging risks introducing an unresolved identifier collision and incomplete archive intake.
- **Correction:** No change to PR #7. It must remain Draft until archive transfer, hash verification, provenance/license review, schema/taxonomy validation, relationship resolution, and collision reconciliation are evidenced.
- **Verification:** Current PR metadata and changed-file list inspected; no merge attempted.

### F-09 — Large accumulation of unprotected working branches
- **Severity:** MEDIUM
- **Evidence:** More than 70 branches were returned; all returned branch records reported `protected: false`.
- **Impact:** Increases stale-branch confusion and the chance of selecting an obsolete integration head. Branch count alone does not prove malicious activity or compromise.
- **Correction:** No branch deletion or bulk cleanup performed. Branch ownership and ancestry must be reconciled before retirement.
- **Required control:** Maintain a branch inventory with purpose, linked PR/issue, last activity, base SHA, and disposition. Delete only after explicit owner approval and evidence that work is merged or archived.

### F-10 — Security-alert coverage could not be independently verified
- **Severity:** INFORMATIONAL / BLOCKED
- **Evidence:** The available GitHub fetch connection rejected Dependabot, secret-scanning, and code-scanning alert endpoints. The branch-protection administration endpoint also returned an access-denied response.
- **Impact:** No conclusion can be made about the presence or absence of findings in those alert systems.
- **Correction:** NOT POSSIBLE through the available read interface.
- **Required control:** Owner should inspect Security → Code security and analysis, Dependabot alerts, secret scanning alerts, and repository rulesets.

## 4. Positive controls observed

- Agent security model states that external content and tool output are untrusted data, not policy.
- Authorization is described as the intersection of registered profile, manifest, operator grant, task approval, target policy, and execution policy.
- Runtime architecture documents a read-only initial API and ID-scoped document access rather than arbitrary path lookup.
- `SecretVault` uses AES-GCM with scrypt-derived keys and restrictive file permissions.
- `ApprovalLedger` binds short-lived single-use grants to provider, account, operation, resource, payload digest, and requester.
- Existing tests cover vault confidentiality/locking, wrong passphrases, approval replay and payload binding, and workspace archive traversal/staging behavior.
- These are code/design observations, not a complete security certification.

## 5. Changes in this assessment branch

1. `.github/workflows/validate.yml`: explicit read-only token permissions, per-ref concurrency cancellation, job timeout, checkout credential persistence disabled, and installed-dependency vulnerability audit.
2. `.github/workflows/cesa-rust.yml`: explicit read-only token permissions, job timeout, and checkout credential persistence disabled.
3. `docs/audits/EKTA_ADVERSARIAL_SECURITY_ASSESSMENT_2026-12-11.md`: this evidence-scoped assessment.

## 6. Verification matrix

| Check | Result | Evidence |
|---|---|---|
| Repository metadata and default branch | PASS | GitHub repository metadata |
| Branch inventory | PASS | Branch API response |
| Open PR inventory | PASS | PR list and PR #7 metadata/files |
| Workflow configuration review | PASS | Both workflow source files |
| Security specification review | PASS | Three security model documents |
| Selected security code/tests review | PASS | `security.py`, API/workspace modules, focused tests |
| Branch-protection mutation | BLOCKED | GitHub connection lacks administration access |
| Secret/dependency/code scanning alert review | BLOCKED | Alert endpoints unavailable through current connection |
| Python full test suite | PASS | EKTA validation run `48707525227` completed successfully on exact PR head |
| `pip-audit` result | PASS | Run `48707525227`: no known vulnerabilities found in the installed CI environment |
| Rust test suite | PASS | CESA Rust validation run `48707525457` completed successfully on exact PR head |
| Runtime penetration testing | NOT RUN | Requires isolated test deployment and approved test plan |
| Mainline merge | NOT RUN | Pending maintainer review and owner-side branch-protection/security-alert checks |

## 7. Acceptance criteria for closure

- [ ] Protect `main` with required PR and status-check rules.
- [ ] Confirm the new CI workflow succeeds on the assessment branch.
- [ ] Resolve all `pip-audit` findings or document justified, time-bounded exceptions.
- [ ] Pin third-party Actions to verified full commit SHAs.
- [ ] Add dependency lock/constraints with integrity hashes and a reviewed update process.
- [ ] Review GitHub Dependabot, secret scanning, and code scanning status.
- [ ] Reconcile stale branches without deleting unmerged work.
- [ ] Keep PR #7 blocked until its own stated acceptance conditions are met.
- [ ] Run isolated runtime/API adversarial tests covering auth boundaries, path/symlink containment, request limits, CSRF/origin handling, secret redaction, approval replay, and archive handling.
- [ ] Re-run the complete CI suite after any correction.

**Final assessment status: PARTIAL.** Repository-level CI hardening is proposed on a dedicated branch. No claim is made that EKTA is fully secure, that all runtime vulnerabilities have been found, or that all tests pass.
