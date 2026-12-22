# EKTA Operational Continuity & Progress Snapshot — 2026-12-16

> Evidence snapshot. GitHub PR state, commit SHA and exact-head CI are authoritative. Refresh after material changes.

## Canonical state

- Repository: https://github.com/metsam-mastem/EKTA
- Default branch: `main`
- Latest observed main commit: `5c27f90b6084b27bd22a98c2d640913007146565`
- Mainline EKTA validation on this commit: **IN PROGRESS** — [run 49669549413](https://github.com/metsam-mastem/EKTA/actions/runs/49669549413).
- Previous mainline validation on `bc090c0a1ced44acb5d7aabd1dd6dec068da935e`: **PASS** — [run 49668584351](https://github.com/metsam-mastem/EKTA/actions/runs/49668584351).
- This is not a clean-clone/offline-install, production, security, licensing, or hardware qualification.

## Active pull requests observed

| PR | Workstream | State | Disposition |
|---|---|---|---|
| [#276](https://github.com/metsam-mastem/EKTA/pull/276) | This continuity snapshot refresh | Open, non-draft | Documentation-only update; exact-head CI required. |
| [#241](https://github.com/metsam-mastem/EKTA/pull/241) | VIA Dropbox metadata intake | Open, draft | Preserve draft until permissions, scope and human review are explicit; no live Dropbox scan or binary acquisition is claimed. |

No other open PR was returned by the repository's open-PR search at snapshot time. Re-read each current head SHA, diff, review threads, mergeability, required reviews and exact-head checks before every merge. Do not approve an author's own PR or fabricate a formal review.

## Progress indicator semantics

A single repository-wide percentage is intentionally **not published**: the denominator for all EKTA capabilities is not yet a complete, SHA-bound inventory. Counting documents, commits, or PRs as delivered runtime features would inflate progress.

| Progress lane | Evidence-backed state | Indicator |
|---|---|---|
| Mainline validation | Run 49669549413 on current main is running | `[░░░░░░░░░░] IN PROGRESS` |
| AI Foundry | Catalog, hardware probe, pinned source checkout and hash-manifest verification merged; model downloads/runtime integration remain open | `[████░░░░░░] FOUNDATION — NOT MODEL-READY` |
| Offline Python packaging | Dependency inventory and local wheelhouse build/verify/install CLI merged; platform locks, hashes, license review and cold install remain | `[████░░░░░░] FOUNDATION — NOT RELEASE-READY` |
| AI Systems Engineering Atlas | 13 chapters, 6 SVGs, catalog, schema, source register, validator and CI merged; all catalog components remain proposed | `[████░░░░░░] REFERENCE BASELINE — NOT PRODUCT IMPLEMENTATION` |
| Hardware projects | HAWK-300 and PowerBox P30 engineering packages merged; no physical build or safety qualification | `[███░░░░░░░] ENGINEERING DEFINITION ONLY` |
| Open-PR reconciliation | 2 active PRs observed, including this snapshot refresh | `[░░░░░░░░░░] 0/2 closed in this snapshot` |
| Whole-project capability coverage | No complete SHA-bound denominator available | **NOT MEASURED** |

The Workspace progress bar measures Runtime self-test health only. It must not be presented as per-workstream or whole-project completion.

## Workspace progress bar — merged in PR #262

- Added to `runtime/web/workspace.html` in the onboarding panel.
- Persian-first accessible native progress element reads `/api/v1/workspace/self-test`.
- Computes `round(100 * passed / total)`, displays passed/total and failed counts, and uses **NOT RUN** before a valid self-test.
- API failure is shown as **ERROR**, not as a misleading 0% result.
- PR #262 merged as `8e242af8a2ce1a6d7d37db893ac95b4510d577f8`.
- Exact-head push [49665719224](https://github.com/metsam-mastem/EKTA/actions/runs/49665719224) and pull_request [49665729412](https://github.com/metsam-mastem/EKTA/actions/runs/49665729412) both **PASS** on `5295dca6222f782fbbe74db82cddec8c746180d9`.
- Browser/device smoke test is **NOT RUN**.

## Recently merged

- [PR #259 — ImageForge offline raster effects](https://github.com/metsam-mastem/EKTA/pull/259) merged as `99bd203cb3811dff27146e0c9d308cc2ef49e1ae`. Deterministic Pillow raster effects and tests; no generative AI, vectorization or animation claim.
- [PR #261 — AI Foundry local model catalog and acquisition foundation](https://github.com/metsam-mastem/EKTA/pull/261) merged as `2b7beba1c238ddf2b459bc2c28f2f37c78738bee`. Exact-head AI Foundry and full EKTA checks passed; no model weights or third-party binaries were committed.
- [PR #267 — Agent Skills research ID fix](https://github.com/metsam-mastem/EKTA/pull/267) merged as `06177044ff9bd8f1af30a3f21d2a488d44f6bdda`; strict identifier audit remediation.
- [PR #262 — Workspace progress and continuity snapshot](https://github.com/metsam-mastem/EKTA/pull/262) merged as `8e242af8a2ce1a6d7d37db893ac95b4510d577f8`; exact-head CI passed, browser smoke NOT RUN.
- [PR #269 — offline dependency policy and wheelhouse engine](https://github.com/metsam-mastem/EKTA/pull/269) merged as `d0901074627eb277b88489d92b5460d6fad6effc`; exact-head push [49666290965](https://github.com/metsam-mastem/EKTA/actions/runs/49666290965) and PR [49666325929](https://github.com/metsam-mastem/EKTA/actions/runs/49666325929) both **PASS**.
- [PR #270 — continuity refresh](https://github.com/metsam-mastem/EKTA/pull/270) merged as `d35ae05205d515c165c01db185cb56331541a357`.
- [PR #271 — HAWK-300 Rev 0.2](https://github.com/metsam-mastem/EKTA/pull/271) merged as `48e95ee06000ee3171f0f1141aa177a454935118`; engineering readiness records only, no mains test or thermal qualification.
- [PR #272 — PowerBox P30](https://github.com/metsam-mastem/EKTA/pull/272) merged as `8e2013125b5b102efd68491b7d9122e3f78999db`; preliminary BOM, CAD/SVG, verification plan, CI asset validator and byte-preserving media intake. No physical prototype or safety validation.
- [PR #273 — AI Systems Engineering Atlas](https://github.com/metsam-mastem/EKTA/pull/273) merged as `bc090c0a1ced44acb5d7aabd1dd6dec068da935e`; 13 chapters, 6 SVGs, source register, JSON Schema, catalog, validator, tests and CI integration.
- [PR #274 — continuity refresh after hardware/atlas merges](https://github.com/metsam-mastem/EKTA/pull/274) merged as `6afaf709b50dbdf57159efded962be5f0ffcfc17`.
- [PR #275 — AU1210 source-media provenance and verifier](https://github.com/metsam-mastem/EKTA/pull/275) merged as `5c27f90b6084b27bd22a98c2d640913007146565`; exact-head push [49669187282](https://github.com/metsam-mastem/EKTA/actions/runs/49669187282) and PR [49669233761](https://github.com/metsam-mastem/EKTA/actions/runs/49669233761) both **PASS**.

Superseded PRs were closed only after their work was carried forward: #244 → #269, #251 → #273, #254 → #272, #268 → #271, #253 → #275. No workstream content was silently discarded.

## Offline wheelhouse — merged foundation, acceptance still open

```bash
# Connected staging machine; use an empty output directory
python tools/offline_bundle.py build --profile core --output dist/ekta-wheelhouse

# Target machine; verify before installing
python tools/offline_bundle.py verify --wheelhouse dist/ekta-wheelhouse
python tools/offline_bundle.py install --profile core --wheelhouse dist/ekta-wheelhouse
```

- Installer uses pip `--no-index` and the local wheelhouse.
- Verifier checks manifest schema, project/profile, SHA-256, sizes, safe filenames, duplicates, symlinks and unlisted files.
- `config/offline/dependency-policy.json` remains `inventory_only_hashes_pending`.
- Platform-specific transitive locks, full SPDX/license review, native OS package matrix, clean-machine network-disabled install and restore test are **NOT RUN**.
- SHA-256 verifies bytes against the manifest; it does not prove publisher authenticity or grant redistribution rights.

## Hardware project boundaries

### HAWK-300
Rev 0.2 donor-inspection and system-verification records are merged. Status remains pre-build. Donor electrical ratings, motor condition, airflow, thermal behavior, insulation, earthing and independent thermal cut-out remain unverified. No mains energization or live test is authorized by the documents.

### PowerBox P30
Product record, preliminary BOM, block architecture, OpenSCAD envelope, SVG layouts and verification gates are merged. Battery is not selected; 4S LiFePO4 20–30 Ah and 100 W PD are targets only. No loose-cell pack build, physical prototype, electrical test, thermal test or safety qualification is claimed.

The PowerBox asset intake tool copies originals byte-for-byte, rejects symlinks and overwrites, confines destination to the repository and records SHA-256. It does not invent missing originals.

## AU1210 source media blocker

- PR #275 records metadata for five original board photographs and one generated poster; the binary files remain `pending_upload`.
- A Library search for the recorded source filenames and AU1210-V3 board photos did not locate the original board photographs in the accessible Library results; related generated poster material is not a substitute.
- Metadata-only CI validation passes; strict verification intentionally fails until the actual files are re-uploaded and byte-verified.
- No ingestion or binary archive claim is made. Do not use the generated poster as evidence for board identity, topology, voltage, isolation or component values.
- Re-upload the five original source photographs to complete byte-identical intake and hash verification.

## Physical Intelligence source-media policy

- Original media is immutable; derivatives remain separate and must point to parent asset IDs/hashes.
- The verifier rejects traversal, duplicate IDs/paths, symlinks, invalid SHA-256 values, incorrect sizes and inconsistent manifest totals.
- CI uses `--metadata-only` only to validate the manifest contract while pending files are absent; strict mode remains the archival gate.
- External OpenCV, PaddleOCR, Tesseract, KiCad and ngspice are research candidates, not installed or adopted dependencies.

## Work order

1. Confirm mainline validation on `5c27f90b6084b27bd22a98c2d640913007146565`.
2. Run a clean-machine, network-disabled wheelhouse install and restore test; finish platform-specific dependency locks, hashes and license review.
3. Integrate actual local model downloads and model-runtime adapters; catalog presence is not model availability.
4. Re-upload original AU1210-V3 source photographs so strict byte verification can pass.
5. Keep PR #241 draft until Dropbox scope, permissions and human review are explicit.
6. Build a machine-readable workstream acceptance ledger with evidence SHA/URLs before publishing whole-project progress percentages.

## Non-negotiable boundaries

- Preserve existing files, IDs, history, subsystem ownership and canonical registries.
- No mass deletion, force-push, silent overwrite, fabricated approvals, or merge of stale/superseded branches.
- Do not commit model weights, secrets, private Dropbox metadata, or unlicensed third-party binaries.
- A source catalog is not an installed runtime; a checksum is not a license grant; documentation is not execution evidence.
- Keep unknown facts as **UNKNOWN** and unrun tests as **NOT RUN**.
- The repository is canonical project memory. Chat summaries are secondary.


---

## Execution addendum — 2026-12-16T03:10+03:30

This addendum supersedes the earlier open-PR and mainline-state snapshots above. Historical entries are retained for audit traceability.

### Current mainline

- Current `main` is exactly `6604991d82c781185bfb293abff65bde4352ea4a` (confirmed by commit comparison).
- PR #278 — loopback-only local inference gateway — merged as `3ff033b8c102191a6e2f26c2609580a79a7e5b5a`; exact merge-commit push workflows: EKTA validation run 4785 and AI Foundry CI run 20, both **PASS**.
- PR #277 — governed immutable-revision model acquisition — merged as `6604991d82c781185bfb293abff65bde4352ea4a`; exact merge-commit push workflows: EKTA validation run 4786 and AI Foundry CI run 21, both **PASS**.
- PR #277 was based on a main revision two commits behind at review time; GitHub reported it mergeable, and the merge completed against the unchanged expected head SHA. Post-merge mainline validation passed.

### Remaining open PR

- PR #241 — VIA Dropbox metadata intake — remains **OPEN / DRAFT**. Its branch is 26 commits ahead and 33 commits behind current main at this inspection; it is not ready to merge.
- PR #241's own record states that no live Dropbox inventory, binary acquisition, content hashing, modality extraction, taxonomy/graph mapping, backup/restore test or human review has been completed. Its metadata-only scope and private-data boundary are preserved.
- Do not merge this draft merely because its earlier PR CI passed. First reconcile it with current main, review its full diff and permissions, then run exact-head CI. A live account scan requires the user's own authorized local OAuth flow; no credentials or private Dropbox metadata are to be requested in chat or committed.
- At the start of this refresh, #241 was the only open PR returned after #277 merged; PR #279 is this additive continuity update.

### AI Foundry state after PR #277

- The model-acquisition command requires a catalog-listed model, exact Hugging Face repository identity, immutable 40-character commit SHA, model-specific license review, written review note and explicit acquisition approval.
- The example lock remains deliberately unapproved. No model weights were downloaded or committed; no inference runtime or clean-machine offline installation is claimed by this PR.
- Acquisition tests use a fake local Hugging Face CLI and make no network request. Hash manifests provide byte-integrity evidence, not publisher authenticity or redistribution permission.
- Local inference gateway from PR #278 is loopback-only; do not infer network/SaaS readiness or tenant isolation from this merge.

### Resume order

1. Keep #241 draft and rebase/reconcile it onto current main without overwriting existing VIA work.
2. Run its full exact-head validation after reconciliation; preserve metadata-only and private-data boundaries.
3. Complete only with an authorized local Dropbox OAuth scan and human-reviewed evidence; do not claim those gates are done before execution.
4. Continue remaining system-wide acceptance work: clean-machine offline install/restore, branch governance, route authorization and tenant-isolation evidence, repository coverage denominator, licensing/provenance review and hardware qualification.


---

## Execution addendum — VIA metadata intake merged — 2026-12-16

This addendum supersedes earlier open-PR snapshots above. Historical entries remain for audit traceability.

### Current PR reconciliation

- PR #279 — continuity refresh — merged as `68ea87c03835388f08cae72d3377c9eaad1057c9`; exact-head EKTA validation run 4790 passed.
- PR #280 — Dropbox metadata-only intake carried onto current main — merged as `bafabfaef8f4c6323fb323c9b4a578dcad77a805`.
- PR #280 exact-head checks on `0fc8ccf3bece8ec648454ce9d8d03288e3399f73`: EKTA validation push run 4823 **PASS** and pull_request run 4824 **PASS**.
- PR #241 — original stale Draft Dropbox branch — closed as superseded after all 11 changed files and the scoped implementation were carried forward into #280. No work was discarded.
- Open PR inventory after this reconciliation: **0 open PRs** (snapshot time). This is a point-in-time state, not a claim that all EKTA capabilities are complete.

### VIA Dropbox metadata intake — merged scope

- Metadata-only Dropbox API adapter, recursive cursor pagination, resumable local SQLite inventory, stable intake-local IDs, JSONL export, manifest schema, fixture tests, operational handoff and Persian Termux runbook are merged.
- Local database/export permissions are restricted; symlink checks protect the database and temporary export path.
- Public docs and fixtures no longer disclose private Dropbox folder names or account inventory counts.
- Live Dropbox OAuth scan remains **NOT RUN**. No real user inventory or media was copied into Git.
- Binary acquisition, streaming SHA-256, revision consistency, modality extraction (OCR/VLM/ASR/video), evidence-linked knowledge promotion, backup/restore and retention qualification remain separate future gates.
- The worker is not a full VIA visual inference runtime.

### Mainline validation

- Current main at merge: `bafabfaef8f4c6323fb323c9b4a578dcad77a805`.
- Post-merge EKTA validation run 4825 was **IN PROGRESS** at this snapshot; refresh its result before claiming mainline validation PASS.
- Successful PR checks are not a substitute for live OAuth, offline install/restore, security qualification, browser/device smoke tests or physical hardware tests.

### Next execution order

1. Confirm post-merge mainline validation run 4825.
2. Implement revision-safe, bounded, streaming local acquisition as a separate TDD milestone; first verify the Dropbox API's exact revision semantics before coding.
3. Add mocked tests for changed revisions, interrupted streams, quotas, truncation, duplicate content, timeouts, path safety and atomic persistence.
4. Only after code/tests are merged, run a user-authorized local OAuth scan; credentials and private manifests stay off-chat and out of Git.
5. Add modality-specific extractors and evidence linkage as separately testable adapters.
6. Promote only reviewed candidates into existing EKTA/VIA IDs, taxonomy and graph; preserve originals by default.

No whole-project completion percentage is published without a complete SHA-bound acceptance denominator.


---

## Execution addendum — EKTA Forge v1 merged — 2026-12-16

This addendum supersedes earlier open-PR, mainline and work-order snapshots above. Historical entries remain for audit traceability.

### Current repository state

- Current main: \`675cc4ae41a503e63860bc99be488936c8b239bc\`.
- PR #277 — governed immutable-revision model acquisition — merged as \`6604991d82c781185bfb293abff65bde4352ea4a\`.
- PR #278 — loopback-only local inference gateway — merged as \`3ff033b8c102191a6e2f26c2609580a79a7e5b5a\`.
- PR #281 — VIA metadata-intake continuity reconciliation — merged as \`b4f1e4a66c978fc18ebec7b39313756f401d80b6\`.
- PR #282 — EKTA Forge planner and operating book — merged as \`675cc4ae41a503e63860bc99be488936c8b239bc\`.
- PR #282 exact-head EKTA validation on \`9f7909c804d0b0bee7c9798c07d96d6b9fd791ef\`: push run [49688195474](https://github.com/metsam-mastem/EKTA/actions/runs/49688195474) **PASS** and pull_request run [49688206522](https://github.com/metsam-mastem/EKTA/actions/runs/49688206522) **PASS**.
- Post-merge mainline validation run [49688398736](https://github.com/metsam-mastem/EKTA/actions/runs/49688398736) was **QUEUED** at this snapshot; refresh before claiming post-merge PASS.
- Open PR inventory: **0 open PRs** at snapshot time.

### Forge v1 delivered

- Persian operating book: \`docs/PROJECT_CONTROL/EKTA_FORGE_OPERATING_BOOK_FA.md\`.
- Deterministic read-only planner: \`tools/forge/forge.py\`.
- Quickstart: \`tools/forge/README.md\`.
- Seven-task seed registry: \`config/project_control/forge-workstreams.json\`.
- Task contract: \`schemas/forge-task.schema.json\`.
- Unit tests: \`tests/test_forge_runtime.py\`.
- Repository agent operating loop and Project Control navigation updated.
- Planner validates strict task envelopes, duplicate/unknown IDs, dependency cycles, evidence gates and deterministic priority order. It reports ready, blocked, active, done and NOT_RUN work.
- Version 1 is PLAN-ONLY: no shell execution, task-state mutation, API calls, downloads, Git changes, merge or deployment.
- Task FORGE-001 is marked DONE with exact-head CI and merge evidence in the canonical registry.

### Efficiency and workflow learning

The first Forge delivery exposed a concrete CI-cost optimization: separate GitHub file-content writes each trigger a branch push and validation run. Future multi-file work should be staged as one tree/commit and one branch update, then validated once on the final exact SHA. This reduces redundant CI churn without weakening the final acceptance gate.

### Current queue after FORGE-001 completion

The deterministic planner now unblocks dependent work. The highest-scoring ready item is **AI-001 — connect the local inference gateway to the governed AgentRuntime**. Other independent ready work includes **VIA-001 — revision-safe bounded binary intake**. OFF-001 and WB-001 become ready after the Forge dependency is complete. Scores are advisory; security, blockers and human gates remain authoritative.

### Remaining limitations

- Forge v1 is a planner, not an execution runner or multi-agent scheduler.
- No local model weights have been installed or hardware-qualified.
- The inference gateway exists, but AgentRuntime integration remains a separate task.
- Offline Vault Manager and network-disabled clean-install/restore qualification remain open.
- VIA metadata intake is merged; live OAuth scan and binary acquisition remain NOT RUN.
- Whole-project completion percentage remains intentionally unpublished until the full SHA-bound acceptance denominator exists.

### Next execution order

1. Confirm post-merge mainline validation run 49688398736.
2. Execute AI-001 with a narrow provider adapter and tests; preserve plan-only tool execution boundaries.
3. Execute VIA-001 only after authoritative Dropbox revision/download semantics are confirmed.
4. Design OFF-001 by reusing the existing wheelhouse and AI Foundry provenance contracts.
5. Add a read-only Forge projection to Workbench after the runtime contract stabilizes.
6. Build Forge v2 Run Ledger, then sandboxed capability execution only after a threat model and approval design.

No project-wide completion percentage is inferred from this merge.


---

## Execution addendum — governed local AgentRuntime inference — 2026-12-16

### Merged implementation

- PR #284 — \`feat(ai-runtime): connect governed agents to local inference\` — merged as \`e012ca4d11df71faab51f2610b58aab4a08a856d\`.
- PR #285 — provider failure, timeout, unavailable-provider and missing-model test gates — merged as \`edfac0776b8288a723f3e0391923dbdd3f5f42cc\`.
- PR #284 exact-head checks on \`20dd3b7d7e7834fab119e4e06e8d9b8588917743\`: EKTA validation push [49689153362](https://github.com/metsam-mastem/EKTA/actions/runs/49689153362) **PASS**, pull_request [49689197935](https://github.com/metsam-mastem/EKTA/actions/runs/49689197935) **PASS**, AI Foundry CI [49689197952](https://github.com/metsam-mastem/EKTA/actions/runs/49689197952) **PASS**.
- PR #285 exact-head checks on \`7fdf5606f265ca8786e38a98b9385cc69ba96ea6\`: EKTA validation push [49689534368](https://github.com/metsam-mastem/EKTA/actions/runs/49689534368) **PASS**, pull_request [49689557163](https://github.com/metsam-mastem/EKTA/actions/runs/49689557163) **PASS**, AI Foundry CI [49689557194](https://github.com/metsam-mastem/EKTA/actions/runs/49689557194) **PASS**.
- Post-merge mainline validation [49689931908](https://github.com/metsam-mastem/EKTA/actions/runs/49689931908) was **IN PROGRESS** at this snapshot; refresh before claiming post-merge PASS.

### What is now implemented

- New \`AgentInferenceService\` selects a registered agent through \`AgentRuntime.plan\` before sending a request to the existing \`LocalInferenceGateway\`.
- New loopback-only endpoint: \`POST /api/v1/ai/agent/infer\`.
- Provider and model are explicit inputs; no model is downloaded or selected automatically.
- The adapter sends one bounded, non-streaming text request to Ollama or llama.cpp.
- Responses are explicitly marked \`UNTRUSTED\`; execution_enabled, tools_invoked and side_effects remain false.
- Unknown/unregistered preferred agents are BLOCKED before provider contact.
- Tests cover registered-agent routing, strict API fields, loopback restrictions, HTTP provider failure, timeout, unavailable local provider and missing model.
- Task AI-001 is marked DONE with exact-head and merge evidence in the canonical Forge registry.

### Important limitation

This proves the adapter and its safety contract against fake local HTTP providers. It does **not** prove that a real model is installed, that the user's hardware can run it, or that a real Ollama/llama.cpp inference smoke test has passed. Those belong to AI-002 and require a selected, explicitly reviewed model and local runtime.

### Updated Forge queue

With FORGE-001 and AI-001 DONE, the next highest-scoring ready task is **VIA-001 — revision-safe bounded binary intake**. OFF-001 (Offline Vault Manager), AI-002 (approved model acquisition) and WB-001 (read-only Workbench task board) are also ready. AI-002 remains human-gated: no model download occurs without model-specific license review and explicit acquisition approval.

### Next execution order

1. Confirm post-merge mainline validation run 49689931908.
2. Research authoritative Dropbox API revision and download semantics before coding VIA-001.
3. Build bounded streaming acquisition with atomic persistence and interruption/revision tests.
4. Design OFF-001 by reusing existing wheelhouse and AI Foundry provenance contracts.
5. For AI-002, prepare a hardware-aware candidate shortlist but keep acquisition approval human-controlled.
6. Add the read-only Forge projection to Workbench after the task-plan API contract stabilizes.

No real-model, live Dropbox, clean-offline-install or hardware qualification claim is made by this update.


---

## Execution addendum — VIA revision-safe Dropbox staging — 2026-12-16

### Merged implementation

- PR #287 — \`feat(via): add revision-pinned Dropbox staging adapter\` — merged as \`5df09eb9f569491200dd5d9566d92680aecbdb95\`.
- Exact-head candidate \`b3c1093d466fbd006f4ae5403d25f00f96a20e0f\`: EKTA validation push [49691522684](https://github.com/metsam-mastem/EKTA/actions/runs/49691522684) **PASS** and pull_request [49691530322](https://github.com/metsam-mastem/EKTA/actions/runs/49691530322) **PASS**.
- Post-merge mainline validation [49691766253](https://github.com/metsam-mastem/EKTA/actions/runs/49691766253) was **IN PROGRESS** at this snapshot; refresh before claiming post-merge PASS.

### Delivered files and behavior

- \`tools/via/dropbox_revision.py\`: standard-library-only read-only Dropbox revision client.
- \`tests/test_dropbox_revision.py\`: fake local HTTP provider tests.
- \`schemas/dropbox-revision-manifest.schema.json\`: strict VERIFIED artifact manifest contract.
- \`docs/VIA/DROPBOX_REVISION_INTAKE.md\` and \`docs/VIA/README.md\`: API semantics, security boundaries and official references.
- Supports files/list_revisions with path/id modes; path-mode before_rev pagination; explicit failure instead of silently truncating ID-mode history.
- Downloads a specific immutable rev via files/download; checks response file ID, revision, size and Dropbox content_hash.
- Implements Dropbox's 4 MiB block content_hash and also records a local SHA-256.
- Streams under a configurable byte cap; only promotes payload and writes the VERIFIED manifest after all checks pass.
- Existing revision staging directories are never overwritten. Failed attempts clean their own staging directory.
- Bounded retry for 429/5xx/transient transport failures; respects Retry-After; no blind retry on 401/403/409.
- Rejects non-downloadable cloud-native files rather than silently exporting a different representation.
- Task VIA-001 is marked DONE with exact-head and merge evidence in the canonical Forge registry.

### Boundaries and not-yet-run work

- No live Dropbox OAuth flow, account scan or user credential was used.
- Access token is injected by a caller at runtime; it is never persisted in source or manifest.
- Tests use a fake local HTTP server; a live account smoke test remains **NOT RUN**.
- Range resume is deliberately deferred; interrupted streams are discarded and restarted from byte zero.
- Export of Dropbox Paper/Google/Microsoft cloud-native documents is a separate future workflow.
- The adapter does not move, rename, delete, share or upload anything to Dropbox.

### Updated Forge queue

With FORGE-001, AI-001 and VIA-001 DONE, **OFF-001 — Offline Vault Manager** is the next recommended task. AI-002 is also dependency-ready but remains human-gated for model-specific license review and explicit acquisition approval. WB-001 is ready for a read-only Workbench projection.

### Next execution order

1. Confirm post-merge mainline validation run 49691766253.
2. Build OFF-001 by reusing the existing offline wheelhouse manifest/verification and AI Foundry provenance patterns; do not create a second package manager.
3. Define artifact identity, immutable storage, license/provenance, safe import, verification, backup and restore.
4. Add clean-fixture tests for traversal, symlinks, duplicate IDs, hash mismatch, partial imports and restore.
5. Keep AI-002 human-gated; do not acquire model weights until a candidate and license are reviewed and explicitly approved.
6. Add a read-only Forge projection to Workbench after the task-plan API contract stabilizes.

No live Dropbox ingestion, live model download, clean offline install or hardware qualification is claimed by this update.


---

## Execution addendum — Offline Vault Manager v1 — 2026-12-16

### Merged implementation

- PR #289 — feat(offline): add immutable local artifact vault manager — merged as 57dc702930d9f60c6dff5b937326b61988a54cef.
- Exact-head candidate b1755a78fe2ae6817edbb10fee4d3f4072d16c12: EKTA validation push [49693657325](https://github.com/metsam-mastem/EKTA/actions/runs/49693657325) **PASS** and pull_request [49693664942](https://github.com/metsam-mastem/EKTA/actions/runs/49693664942) **PASS**.
- Post-merge mainline validation [49693870707](https://github.com/metsam-mastem/EKTA/actions/runs/49693870707) was **IN PROGRESS** at this snapshot; refresh before claiming post-merge PASS.

### Delivered

- tools/offline_vault.py: standard-library CLI with init, import, verify, list, backup and restore.
- Content-addressed object storage keyed by a deterministic tree SHA-256; separate artifact IDs bind kind, source locator/revision, object hash and license identifier.
- Import stages files, rejects symlinks/special files/unsafe paths, enforces byte/file limits, copies with bounded reads and re-hashes before promotion.
- Existing records and objects are not silently overwritten; duplicate identical imports are idempotent.
- Verify checks artifact identity, file list, sizes, per-file SHA-256, tree hash, immutable lifecycle and license policy; incomplete staging and orphan objects fail closed.
- Backup only runs on a verified vault and records a per-file hash inventory.
- Restore manually extracts regular files only, rejects traversal/links/special entries, verifies sizes and hashes, recreates empty vault directories, verifies the restored vault and requires a new target path.
- License state is fixed to REVIEW_REQUIRED and LOCAL_ONLY in v1. Integrity does not grant redistribution rights.
- Added artifact JSON Schema, tests and operational guide. Task OFF-001 is DONE with exact-head and merge evidence.

### Integration boundary

The vault is not a second package manager or downloader:
- Offline wheelhouse retains dependency resolution and wheel verification.
- AI Foundry retains model acquisition, revision and model-bundle validation.
- VIA retains provider-specific revision and source-byte validation.
- The vault stores already verified artifacts, common provenance and backup/restore.

Provider-specific validation remains an explicit pre-import step in v1; no live provider account, model weights, OAuth or cloud sync is included.

### Updated Forge queue

With FORGE-001, AI-001, VIA-001 and OFF-001 DONE, WB-001 is the next safe implementation: a read-only Forge board in Workbench. AI-002 is dependency-ready but still requires a model-specific license review and explicit human approval before any model download. The planner may recommend it; the runtime must not execute it automatically.

### Next execution order

1. Confirm post-merge mainline validation run 49693870707.
2. Implement WB-001 as a read-only projection of Forge plan, dependencies, evidence and progress; no write/execute controls.
3. Prepare the AI-002 hardware-aware candidate shortlist using the known workstation constraints, but stop before acquisition.
4. After an explicit model choice and approval, implement controlled acquisition and a real local inference smoke test.
5. Extend vault with provider-specific validator adapters only after wheelhouse, AI Foundry and VIA contracts stabilize.

No clean OS restore qualification, real model inference, redistribution approval or live cloud ingestion is claimed.
