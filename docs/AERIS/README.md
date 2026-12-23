# AERIS — Autonomous Engineering, Runtime & Intelligence System

**Document ID:** AERIS-CHARTER-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — baseline and audit work only  
**Repository:** `metsam-mastem/EKTA`  
**Baseline commit:** `22b763365c83bbe9bb5b3da0ac31013d8c2976d3`  
**Working branch:** `feat/aeris-assurance-baseline-2026-12-23`

## 1. Purpose

AERIS is a proposed governed system-construction and execution capability assembled from EKTA's existing engineering, knowledge, agent, workflow, runtime, workspace, policy and evidence capabilities.

AERIS is not authorized to create a second agent registry, plugin registry, workflow planner, model gateway, knowledge store, permission authority, job ledger or evidence authority. Existing EKTA components are canonical until an approved architecture decision changes their ownership.

## 2. Mission

Convert a bounded user objective and its authorized inputs into a verified, reproducible result through:

`INTAKE → REQUIREMENTS → PLAN → AUTHORIZE → EXECUTE → VERIFY → VALIDATE → PACKAGE → RECORD`

The system shall distinguish:
- plan from execution;
- execution from successful completion;
- verification from validation;
- registered capability from available capability;
- available capability from authorized capability;
- empty queue from proven completion;
- generated artifact from accepted artifact.

## 3. Quality principle

System capability is determined by correct, consistent, bounded and verifiable behavior—not by architectural complexity or the number of agents.

The design shall prefer the smallest architecture that satisfies measured requirements. Complexity requires explicit justification, an owner, an acceptance criterion and a removal/simplification review.

## 4. Initial scope

Included in the initial engineering baseline:
- repository and source discovery;
- typed task and workflow contracts;
- deterministic planning;
- bounded execution design;
- durable state and recovery requirements;
- evidence and artifact lineage;
- independent verification and operational validation;
- role-based specialist review;
- local-first and optional remote execution boundaries.

Excluded until separately reviewed:
- unrestricted autonomous shell execution;
- arbitrary plugin loading;
- self-granted permissions;
- automatic canonical writes;
- automatic PR merge or public release;
- production multi-tenant SaaS;
- firmware flashing or physical actuation;
- claims of formal NASA compliance or certification.

## 5. Existing EKTA authorities to reuse

| Concern | Existing authority |
|---|---|
| Agent profiles and lifecycle | `orchestration/agents.yml`, `docs/AGENT_ECOSYSTEM/` |
| Plugin and capability declarations | `orchestration/plugins.yml`, plugin schemas |
| Workflow planning | `runtime/ekta_runtime/plugin_orchestrator.py` |
| Agent descriptor and plan routing | `runtime/ekta_runtime/agent_factory.py` |
| Model provider routing | `docs/AI_PLATFORM_RUNTIME/` and runtime implementation |
| Workspace isolation | `runtime/ekta_runtime/workspace.py` and workspace contracts |
| Evidence and assurance | existing evidence contracts and `docs/REFERENCE_ASSURANCE/` |
| User-facing workbench | `docs/EKTA_WORKBENCH/`, `docs/EKTA_STUDIO/` |
| Execution architecture | `docs/WBR/ARCHITECTURE.md`, `docs/RUNTIME_MODES/` |

## 6. Status vocabulary

Use only repository-approved evidence states: `PASS`, `FAIL`, `NOT RUN`, `BLOCKED`. Maturity labels such as PROPOSED, IMPLEMENTED and VALIDATED describe lifecycle state and must not be substituted for test results.

## 7. Governing process

Apply TEIR: Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate.

Every material requirement must have a stable ID, source/rationale, verification method, acceptance threshold, implementation mapping and evidence reference. Every change must be additive unless a reviewed migration explicitly authorizes otherwise.

## 8. Current status

This baseline is documentation-only. No AERIS runtime implementation, deployment, independent IV&V, or product validation is claimed. See:
- [Initial audit report](INITIAL_AUDIT_REPORT.md)
- [Architecture baseline](ARCHITECTURE_BASELINE.md)
- [Assurance plan](ASSURANCE_PLAN.md)
- [Team operating model](TEAM_OPERATING_MODEL.md)
- [Risk register](RISK_REGISTER.md)
