# Capability Genome Validation Record

**Document ID:** EKTA-CG-VAL-0001  
**Version:** 0.1.0  
**Status:** PASS — exact feature-head and post-merge mainline CI  
**Implementation:** `tools/capability_genome.py`  
**Output:** `build/capability-genome.json`

## Tested revisions

| Stage | Revision | Workflow | Result |
|---|---|---|---|
| Feature branch exact head | `44934a2db167fd1dfeb3a23dc1fc4280c6c6ed00` | [PR CI run 49581434274](https://github.com/metsam-mastem/EKTA/actions/runs/49581434274) | PASS |
| Squash merge on main | `08dd28064aeee1a7a9dec5df717696de61166715` | [Mainline CI run 49581753259](https://github.com/metsam-mastem/EKTA/actions/runs/49581753259) | PASS |

Both runs completed the repository validation workflow successfully, including documentation validation, strict identifier audit, YEKSOO registry validation, genome generation, full unit/runtime tests, integration/adapter tests, VES tests, frontend validation, typed knowledge graph export, repository analytics and artifact upload.

## Generated genome snapshot

The CI artifact `capability-genome.json` was inspected from the exact feature-head run.

| Measure | Result |
|---|---:|
| Total nodes | 139 |
| Total edges | 125 |
| Resolved edges | 125 |
| Unresolved edges | 0 |
| Agent profiles | 13 |
| Derived role projections | 13 |
| Plugin adapters | 6 |
| Processing engines | 21 |
| Executable capability entries | 7 |
| YEKSOO enablement capabilities | 15 |
| Canonical Skill registry | NOT_REGISTERED |

The output source revision is `44934a2db167fd1dfeb3a23dc1fc4280c6c6ed00`. The output is deterministic for the same source revision and inputs.

## Interpretation

- Zero unresolved references means every explicit dependency and repository artifact reference extracted by this version resolved within the selected registries and Git tree.
- It does not establish semantic compatibility, security approval, runtime reachability, operational execution, license clearance or production readiness.
- Role nodes are derived from Agent profile role fields and are not an independent role registry.
- Skill discovery remains `NOT_REGISTERED`; the builder does not infer skills from arbitrary Markdown.
- A file reference resolving in Git proves path presence at the selected revision, not that the file is callable or verified.

## Validation boundary

The feature-head and post-merge mainline workflows both passed. The generated artifact is a derived CI output, not a canonical EKTA knowledge record and not an execution authorization.
