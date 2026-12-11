# HES Engineering Skills

**Version:** 0.1.0  
**Status:** PROPOSED skill specifications; no autonomous execution implied.

Skills are bounded, reusable engineering procedures. Each skill declares inputs, prerequisites, steps, outputs, verification and stop conditions. A skill is not a permission grant and cannot enable a physical operation.

## Skill catalog

| Skill ID | File | Purpose | Default mode |
|---|---|---|---|
| HES-SK-001 | [System Architecture](01-system-architecture/SKILL.md) | Requirements decomposition and hardware architecture | ANALYZE |
| HES-SK-002 | [Component Intelligence](02-component-intelligence/SKILL.md) | Component identification and datasheet evidence | READ_ONLY |
| HES-SK-003 | [Circuit Analysis](03-circuit-analysis/SKILL.md) | Circuit modeling, calculations and review | ANALYZE |
| HES-SK-004 | [PCB Design Review](04-pcb-design-review/SKILL.md) | PCB constraints, DFM/DFT and layout review | READ_ONLY |
| HES-SK-005 | [Embedded Bring-up](05-embedded-bringup/SKILL.md) | Board/firmware bring-up planning and staged validation | PLAN_ONLY |
| HES-SK-006 | [Hardware Verification](06-hardware-verification/SKILL.md) | Test strategy, measurement and evidence assessment | PLAN_ONLY |
| HES-SK-007 | [Fault Diagnosis and Repair](07-fault-diagnosis-repair/SKILL.md) | Safe diagnostic reasoning and repair workflow | PLAN_ONLY |

## Skill lifecycle

`DRAFT → REVIEWED → APPROVED → VERSIONED → EVALUATED → DEPRECATED`

Approval of a skill means its procedure and boundaries are reviewed; it does not authorize a specific run. Skill versions must be pinned in task records. Changes to safety-critical steps require independent review.

## Shared output contract

Each skill returns: task ID, skill ID/version, input revision, assumptions, source references, procedure, calculations with units, findings, uncertainty, risks, acceptance results, evidence references and next action.

## Coverage policy

The seven skills are a starter curriculum and procedure set, not an exhaustive coverage claim. Missing specialty coverage must be reported as a gap rather than silently inferred.
