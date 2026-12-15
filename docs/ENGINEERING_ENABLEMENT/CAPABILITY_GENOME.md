# YEKSOO Capability Genome Builder

**Document ID:** EKTA-CAPABILITY-GENOME-0001  
**Version:** 0.1.0  
**Status:** PARTIAL IMPLEMENTATION — exact-head and post-merge mainline CI PASS  
**Implementation:** `tools/capability_genome.py`  
**Output contract:** `schemas/capability-genome.schema.json`

## Purpose

Generate a deterministic, revision-bound projection of the capability declarations already owned by EKTA subsystems. The builder is read-only and does not create or modify canonical registries.

## Source authorities

| Source | Extracted records | Canonical owner |
|---|---|---|
| `orchestration/agents.yml` | Agent profiles, role projections, operation declarations, plugin dependencies and task contracts | Agent Ecosystem |
| `orchestration/plugins.yml` | Plugin/tool adapters, versions, status, permissions, dependencies and license declarations | Plugin Orchestration |
| `orchestration/processing-engines.yml` | Processing engines, maturity, implementation modules, inputs/outputs and dependencies | Processing Engine Catalog |
| `execution-lab/execution-capabilities.json` | Executable capability declarations and verification status | Execution Lab |
| `enablement/registry.yml` | Cross-cutting capability records and canonical documentation references | YEKSOO Engineering Enablement |

No separate Role, Skill, Tool, Agent or Capability identity registry is created.

## Graph model

### Node types

- `agent_profile`: canonical agent profile.
- `role_projection`: role value projected from one or more agent profiles; not an independently governed role record.
- `plugin_adapter`: canonical plugin/tool declaration.
- `processing_engine`: canonical processing-engine declaration.
- `executable_capability`: Execution Lab capability entry.
- `enablement_capability`: YEKSOO cross-cutting capability record.
- `repository_artifact`: file path referenced by a canonical declaration.

### Edge types

- `assigned_role`
- `depends_on`
- `uses_contract`
- `implemented_by`
- `documented_by`

These are projection relations only. They do not add predicates to EKTA's canonical concept graph.

### Resolution behavior

Every dependency or file reference is preserved. Its resolution state is either `resolved` or `unresolved`. Missing targets are not silently discarded or guessed. File presence at a commit does not prove that the file is callable, installed, safe or verified.

## Reproducibility and safety

- Every source is read from the exact resolved Git commit using `git show`; the working tree is not used as the source of truth.
- File-reference checks use Git object existence at the same commit.
- The builder performs no network access, package installation, subprocess execution of repository artifacts, dynamic import, registry write or model call.
- Output ordering is deterministic.
- The builder reports the exact 40-character source revision.
- The output is a derived artifact and can be deleted and regenerated.
- `NOT_REGISTERED` is reported for the Skill registry because the inspected canonical source set does not establish a Skill registry. Arbitrary Markdown files are not treated as skills.
- Agent profile roles are projections; no authority or permission is inferred from a role label.

## Usage

From repository root:

```bash
python tools/capability_genome.py --format markdown
python tools/capability_genome.py --revision HEAD --format json
python tools/capability_genome.py --format json --output build/capability-genome.json
```

The default writes to stdout. File creation occurs only when an explicit `--output` path is supplied.

## Validation

```bash
python -m unittest discover -s tests -p 'test_capability_genome.py' -v
```

The test suite covers revision binding, deterministic output, missing source failure, unresolved dependencies, artifact resolution and JSON Schema conformance.

## Validation record\n\nSee [Capability Genome Validation](CAPABILITY_GENOME_VALIDATION.md) for exact revisions, CI runs and generated snapshot. The validated feature-head artifact contained 139 nodes, 125 resolved edges and zero unresolved references.\n\n## Interpretation rules

1. Registry presence is not runtime availability.
2. Implementation declaration is not successful execution.
3. A role projection is not a permission grant.
4. A plugin dependency edge is not proof of compatibility.
5. An unresolved reference is a finding, not an instruction to invent a target.
6. A zero unresolved-reference count would not establish semantic completeness or operational safety.
7. Skills remain out of scope until a canonical Skill package contract and authoritative discovery location are approved.

## Deferred work

- Typed semantic dependency extraction beyond explicit registry fields.
- Skill package standardization and owner-approved discovery.
- Compatibility resolution across platform, model, version, license and resource envelopes.
- Benchmark and runtime evidence joins.
- Diff-based capability impact analysis.
- Graph database or UI adapter; JSON projection remains the initial interface.
