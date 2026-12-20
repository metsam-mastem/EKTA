# EKTA Live PR and Branch Inventory — 2026-12-20

**Repository:** `metsam-mastem/EKTA`  
**Default branch snapshot:** `main` at `84568331d54842e67a906a6ffeb3e88a34409265`  
**Audit branch:** `audit/ekta-full-repository-intelligence-2026-12-20`  
**PR:** [#354](https://github.com/metsam-mastem/EKTA/pull/354)  
**Method:** GitHub live PR search, per-PR metadata fetch, and paginated branch search (all pages consumed).

## Repository inventory

- Open PRs returned: **22**.
- Branches returned: **364** across 5 pages; no cursor remained.
- PRs with GitHub `mergeable=true` at snapshot: **16**.
- PRs with GitHub `mergeable=false`: **6**, and raw PR API confirms `mergeable_state=dirty` for all six.
- Draft PRs: **13**; non-draft PRs: **9**.
- Mergeable does not mean approved, CI-green or safe to merge. No PR was merged or closed by this inventory.

## Open PR snapshot

| PR | Topic (short) | Draft | Mergeable | Head branch |
|---:|---|---:|---:|---|
| #360 | WASM wire art / schematic atlas | yes | yes | `feat/wasm-wire-art-schematic-v0.1.0` |
| #359 | Transformer winding recovery | yes | yes | `docs/hes-transformer-material-recovery-2026-12-20` |
| #358 | Antenna art / electromagnetic sculpture | yes | yes | `feat/caea-antenna-art-atlas-v0.1` |
| #357 | Universal AI access / accessibility | yes | yes | `feat/ucap-universal-ai-accessibility-v0.1.0` |
| #356 | Customer/user/commerce operations | yes | yes | `feat/customer-commerce-operations-atlas-v0.1.0` |
| #355 | Game and motion runtime foundry | yes | yes | `feat/ekta-game-motion-runtime-foundry-2026-12-20` |
| #354 | Repository intelligence / byte census | no | yes* | `audit/ekta-full-repository-intelligence-2026-12-20` |
| #353 | Engineering workbench capability plane | yes | yes | `feat/ewar-capability-control-plane-v0.1` |
| #352 | Offline-first QR action response | no | yes | `feat/qr-fast-response-v0.1.0` |
| #350 | RAKE resource acquisition/cache | no | yes | `feat/source-rake-engine-2026-12-20` |
| #349 | Screenshot intake / app atlas | yes | yes | `feat/app-atlas-inventory-2026-12-20` |
| #348 | YEKSOO impact intelligence | no | yes | `feat/yeksoo-impact-intelligence-v0.2.0` |
| #347 | Asset intelligence registry | yes | yes | `feat/asset-intelligence-registry-v1` |
| #344 | UWIA / UCM integration | yes | **dirty** | `feat/universal-workbench-foundation-v0.1` |
| #340 | Hugging Face resource worker | no | yes | `feat/huggingface-resource-worker` |
| #338 | GitIngest / GitDiagram atlas | no | **dirty** | `feat/ekta-external-repository-intelligence-2026-12-19` |
| #337 | Poetic engineering atlas | yes | **dirty** | `feat/poetic-engineering-atlas-v0.1` |
| #334 | JARYAN orchestration / Termux bridge | yes | yes | `feat/jaryan-orchestration-unification-v0.1.0` |
| #333 | Invention Factory capability portfolio | yes | yes | `feat/invention-factory-capability-discovery-portfolio` |
| #331 | Applied Systems Engineering Atlas | no | **dirty** | `feat/applied-systems-engineering-atlas` |
| #326 | FontLab build / QA adapters | no | **dirty** | `feature/fontlab-engine-pipeline-2026-12-19` |
| #321 | Android engineering workstation | no | **dirty** | `integrate/emew-mainline-v2-20261219` |

* PR #354 was clean at an earlier metadata refresh; later raw metadata reported `mergeable=true` with `mergeable_state=unstable` while new CI was queued. Treat it as pending, not green.

## Confirmed dirty PRs

Raw GitHub pull-request API reports `mergeable=false` and `mergeable_state=dirty` for:

- #321 — base SHA `6ec848d1377c62e1a018ee28a7345e8c9db16c76`
- #326 — base SHA `6ec848d1377c62e1a018ee28a7345e8c9db16c76`
- #331 — base SHA `6ec848d1377c62e1a018ee28a7345e8c9db16c76`
- #337 — base SHA `2e59c7fdf861083584dd419ff28873c2ab3486f4`
- #338 — base SHA `2e59c7fdf861083584dd419ff28873c2ab3486f4`
- #344 — base SHA `2e59c7fdf861083584dd419ff28873c2ab3486f4`

These six need per-file conflict inspection and a current-main rebase/port plan. Do not resolve by blind force-push, blanket merge, or choosing one side without ownership review.

## Immediate queue

1. Wait for latest exact-head checks on #354; inspect final jobs and update this inventory if the PR head changes.
2. Review the 16 mergeable PRs for dependency order, overlapping canonical files and exact-head CI before any merge.
3. For the six dirty PRs, inspect file-level conflicts and test impact, then create controlled rebases/ports.
4. For 364 branches, classify each by open-PR linkage, merged commit ancestry, unique unmerged work, staleness and safe deletion eligibility. The count alone is not evidence that a branch is stale or deletable.

## Safety boundary

This is a live metadata snapshot, not a complete branch-content audit. No branch was deleted, force-updated, rebased, closed or merged. No claim is made that all 364 branches are obsolete or that the 16 mergeable PRs are ready for merge.
