# HEXA Skill Source Index — Derived, Non-Authoritative

**Snapshot:** 2026-12-24  
**Discovered source files:** 12 `SKILL.md` files  
**Execution status:** DISABLED BY DEFAULT  
**Authority:** Each skill remains owned by its existing subsystem.

## 1. Architecture decision

EKTA's Agent Skills research explicitly adopts Agent Skills as a package/interchange format, not as a new canonical registry, permission authority or independent execution engine. The HES skill catalog, ICI project skills and `.agents/skills` packages retain their existing owners.

This document is a derived locator index for HEXA navigation. It does not duplicate full skill content, mint canonical skill IDs, approve execution or grant tool permissions. It must be regenerated or reconciled from the source files after changes.

## 2. Discovered skill packages

| Source | Skill ID / document ID | Owner | Mode / status | Scope |
|---|---|---|---|---|
| `.agents/skills/ekta-collaboration-protocol/SKILL.md` | `ekta-collaboration-protocol` | EKTA collaboration governance | Packaged; runtime execution not enabled | Multi-step request classification, planning, authorization, TEIR and evidence |
| `.agents/skills/telegram-theme-publisher/SKILL.md` | `telegram-theme-publisher` | EKTA-TTCPE | Packaged; local package generation only | Telegram Android theme and channel asset packaging; no publishing |
| `docs/HARDWARE_ENGINEERING/SKILLS/01-system-architecture/SKILL.md` | `HES-SK-001` | Hardware Engineering Skills | PROPOSED / ANALYZE | Hardware system architecture |
| `docs/HARDWARE_ENGINEERING/SKILLS/02-component-intelligence/SKILL.md` | `HES-SK-002` | Hardware Engineering Skills | PROPOSED / READ_ONLY | Component identification and datasheet evidence |
| `docs/HARDWARE_ENGINEERING/SKILLS/03-circuit-analysis/SKILL.md` | `HES-SK-003` | Hardware Engineering Skills | PROPOSED / ANALYZE | Circuit analysis and modeling |
| `docs/HARDWARE_ENGINEERING/SKILLS/04-pcb-design-review/SKILL.md` | `HES-SK-004` | Hardware Engineering Skills | PROPOSED / READ_ONLY | PCB design review |
| `docs/HARDWARE_ENGINEERING/SKILLS/05-embedded-bringup/SKILL.md` | `HES-SK-005` | Hardware Engineering Skills | PROPOSED / PLAN_ONLY | Embedded platform bring-up |
| `docs/HARDWARE_ENGINEERING/SKILLS/06-hardware-verification/SKILL.md` | `HES-SK-006` | Hardware Engineering Skills | PROPOSED / PLAN_ONLY | Hardware verification and measurement |
| `docs/HARDWARE_ENGINEERING/SKILLS/07-fault-diagnosis-repair/SKILL.md` | `HES-SK-007` | Hardware Engineering Skills | PROPOSED / PLAN_ONLY | Fault diagnosis and repair engineering |
| `docs/POETIC_ENGINEERING/SKILL.md` | `EKTA-PE-SKILL-0001` | Poetic Engineering | DOCUMENTED / HUMAN-AI PROCEDURE | Evidence-based cross-domain meaning analysis |
| `projects/instagram-content-intelligence/skills/dual-actor-project-execution/SKILL.md` | `ekta-dual-actor-project-execution` | Instagram Content Intelligence | Packaged / approval-gated | Human/AI work-package execution and evidence |
| `projects/instagram-content-intelligence/skills/instagram-content-ingestion/SKILL.md` | `instagram-content-ingestion` | Instagram Content Intelligence | Packaged / explicit approval | Authorized post/Reel intake and multimodal handoff |

## 3. Prompt assets

The repository tree also contains three explicit prompt-library assets:
- `docs/HUMAN_AI_COLLABORATION/ECP_2.0/PROMPT_LIBRARY_FA.md`
- `docs/CREATIVE_ARTS_ATLAS/SONIC_PRODUCTION/PROMPT_LIBRARY.md`
- `docs/REUSE_ENGINEERING/BOTTLE_CAP_ECOSYSTEM/POSTER_PROMPT.fa.md`

These are prompt assets, not automatically executable skills.

## 4. Runtime activation requirements

A skill package may be displayed and read without being executable. Before any skill is exposed as an executable workflow, HEXA must resolve:
1. canonical source path and immutable revision;
2. package/manifest validity and version;
3. input and output contracts;
4. declared tool/connector bindings and exact schemas;
5. permission scope and approval gates;
6. required resource and platform capabilities;
7. sandbox profile, CPU/RAM/time/network quotas;
8. deterministic acceptance tests and independent evaluation;
9. evidence/audit sink and recovery behavior.

Frontmatter, `allowed-tools`, registry status or a skill name never grants runtime permission.

## 5. Index limitations

- The index currently contains explicit `SKILL.md` files found in known skill roots. It does not infer skills from arbitrary Markdown documents.
- It does not certify external Agent Skills specification compatibility.
- It does not verify that all declared tools are installed or connected.
- It does not imply autonomous execution; the Agent Skills research package explicitly keeps runtime execution disabled until validator, policy gate, sandbox and audit are implemented.
- Future additions must be owned by a subsystem and added to the source-locator index without copying the canonical skill body.
