# EKTA WorkBuddy Source Ecosystem

**Snapshot date:** 2026-12-23  
**Integration branch:** `integrate/workbuddy-source-ecosystem-2026-12-23`  
**Policy:** preserve upstream identity and history; pin every source to an immutable commit; do not merge unrelated products into one codebase.

## What this is

This is an independently assembled WorkBuddy-inspired source ecosystem. It is **not** Tencent WorkBuddy's source code and is not affiliated with Tencent. Tencent's desktop product appears proprietary; the public repositories below are separate projects that implement selected, complementary capabilities.

The seven eligible repositories are registered as Git submodules under `vendor/workbuddy-sources/`. A normal Git clone does not populate submodule working trees unless recursive submodule checkout is enabled.

```bash
git clone --recurse-submodules https://github.com/metsam-mastem/EKTA.git
# or, from an existing checkout:
git submodule update --init --recursive
```

## Source inventory

| Component | Upstream | Pinned commit | License observed | EKTA role |
|---|---|---|---|---|
| WorkDSH | https://github.com/techflag/workdsh | `098736e02151e19a158f18286178caafc93ce14e` | MIT | Desktop workspace, project/assets/experts/skills/connectors |
| MiniWorkBuddy | https://github.com/joezxh/mini-workbuddy | `65ba8e1c699bdc846d7de7a7ee4d27cda65f5086` | MIT | Multi-agent workbench, knowledge/ontology, research and scheduling |
| OpenBuddy | https://github.com/opensymph/OpenBuddy | `85da3db4188ced20c9a8284c2f0ae90689211c69` | MIT | Tauri/Rust + React desktop client and ACP integration |
| WorkBuddy AppBuilderSkill | https://github.com/sharptoolbox/WorkBuddy-AppBuilderSkill | `91632164394d91beba4687249b2ddc2f8005d93d` | MIT | Ontology-driven app generation and skill patterns |
| Lincyaw WorkBuddy | https://github.com/Lincyaw/workbuddy | `b9778c800f442939b879c9a556dfb8d6f4a40971` | Apache-2.0 | Issue/worktree-driven agent orchestration |
| WorkBuddy MCP | https://github.com/LinHaiJ/workbuddy-mcp | `9c8f3ef6d1b5cdb9575dbfef7f9ff51b672b3682` | MIT | MCP bridge to WorkBuddy/CodeBuddy CLI |
| Codex WorkBuddy Orchestrator | https://github.com/banana2004828/codex-workbuddy-orchestrator | `f51654d2531c95cf1c482b926620dd948bdd3fdd` | MIT | Bounded worker delegation and Codex handoff patterns |

All submodules are pinned; upstream changes do not silently flow into EKTA. Review each upstream diff and its dependency/license changes before updating a pin. Third-party dependencies and assets keep their own licenses.

## Deferred / restricted sources

| Source | Reason | Handling |
|---|---|---|
| Tencent WorkBuddy Bench — https://github.com/Tencent/workbuddy-bench | Its repository license states: “IS NOT INTENDED FOR USE WITHIN THE EUROPEAN UNION.” The user context places this deployment in France/EU. | Do not vendor, execute, redistribute, or integrate its code/datasets in this EU deployment. Keep only a bibliographic pointer; obtain qualified legal review or an applicable written permission before reconsideration. |
| WorkBuddy-AI/agent-memory — https://github.com/WorkBuddy-AI/agent-memory | No `LICENSE` file was found in the repository at the inspected revision. Public visibility alone does not grant reuse rights. | Reference-only; no submodule/vendor import until the owner supplies explicit license/permission. |

## Integration map (reuse-first)

- **Workspace shell:** evaluate WorkDSH and OpenBuddy as alternative UI/runtime shells; do not ship two competing desktop shells as one application.
- **Agent runtime and teams:** inspect MiniWorkBuddy for patterns, then adapt only stable, tested abstractions to EKTA's existing runtime and orchestration layers.
- **Orchestration:** map Lincyaw's worktree/task patterns and Codex handoff patterns onto EKTA ECP/PPE; preserve approval gates and bounded task scopes.
- **Skills and app generation:** adapt AppBuilderSkill's ontology-driven forms and skill packaging to EKTA's canonical schemas and registry.
- **MCP bridge:** use workbuddy-mcp as a connector reference; credentials remain external secrets and never enter Git.
- **Evaluation:** build an EKTA-native benchmark harness using legally cleared tasks and reproducible sandboxes. Do not copy the restricted Tencent benchmark.

## Required implementation gates

1. **Inventory gate:** inspect every submodule's tree, build instructions, dependency graph, license notices, data flows, and security posture.
2. **Architecture gate:** select one primary desktop shell and one canonical agent runtime; document rejected alternatives and reasons.
3. **Adapter gate:** integrate through explicit adapters into EKTA's existing RINGFORGE, PPE, ECP, knowledge graph, and Workbench; no duplicate engines.
4. **Security gate:** sandbox tool execution, redact secrets, require approval for destructive/external actions, and record provenance.
5. **Quality gate:** unit/integration/e2e tests, offline test mode, reproducible build, SBOM, license scan, and rollback.
6. **Delivery gate:** produce a working vertical slice before broad feature porting.

## Current status

- [x] Public repository identities and pinned upstream commits resolved.
- [x] License files inspected for the seven imported sources.
- [x] Restricted/unlicensed sources excluded from code import.
- [x] Seven Git submodule pointers prepared.
- [x] Recursive checkout verified in GitHub Actions for all seven imported submodules.
- [x] Source bundle created and uploaded as a GitHub Actions artifact.
- [x] Downloaded archive SHA-256 verified locally.
- [ ] Build/test each upstream project independently.
- [ ] Select shell/runtime and integrate first vertical slice.
- [ ] Offline packaging and reproducible release.

### Delivery evidence

- GitHub Actions run: https://github.com/metsam-mastem/EKTA/actions/runs/51263906159
- GitHub Actions artifact: `ekta-workbuddy-source-bundle-6c18f8d632e853e6fe51fbe6427e83e44fc855bc` (147,222,992 bytes; artifact retention through 2027-01-06).
- Clean source archive: `ekta-workbuddy-sources-2026-12-23.tar.gz` (141 MiB; 7 repositories; 8,682 files).
- Local validation: `sha256sum -c` passed; archive contains all seven source trees and no stale submodule `.git` pointer files.
- Codex WorkBuddy Orchestrator: 18/18 Node tests passed. Its optional external skill-creator validator could not run because that validator is not installed in the environment.
- MiniWorkBuddy Python `compileall` passed; its service-backed tests/build remain pending.
- Lincyaw/workbuddy Go tests are blocked because Go 1.26 is not installed and network access to the Go toolchain proxy is unavailable.
- workbuddy-mcp: Node syntax checks passed; dependency-backed smoke tests remain pending.
- The workflow artifact contains a SHA-256 file for its source archive; the separately delivered clean archive is accompanied by its own checksum file.

**Important:** this change registers source repositories as submodules; it does not copy their complete source blobs into EKTA's Git object database. Recursive checkout fetches their contents from upstream. This preserves provenance and avoids duplicating large repositories in EKTA history.
