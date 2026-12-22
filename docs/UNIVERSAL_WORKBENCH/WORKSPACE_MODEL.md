# UWIA — Workspace Model and Lifecycle

**Status:** PROPOSED / contract baseline

## 1. Workspace definition

A workspace is a versioned configuration and execution context. It is not a copy of every tool or a new source-of-truth repository.

A workspace binds:
- stable workspace identity and schema version;
- project or task reference;
- domain profile reference;
- selected toolbox and tool versions;
- asset roots and allowed filesystem mounts;
- layout and active panels;
- context package and source revisions;
- workflow references;
- resource budgets and capability grants;
- lifecycle state and evidence references.

## 2. Workspace classes

| Class | Purpose | Typical contents |
|---|---|---|
| Project | Long-lived product or engineering project | Source tree, requirements, decisions, tasks, tests |
| Task | Bounded unit of work | Inputs, selected tools, workflow and outputs |
| Research | Investigation and source analysis | Queries, sources, claims, notes and evidence |
| Design | Visual, mechanical, electronic or system design | Models, drawings, constraints and reviews |
| Lab | Experiment, measurement or simulation | Setup, instruments, parameters, observations and results |
| Operations | Monitoring, maintenance or service delivery | Assets, runbooks, events, tickets and audit |
| Learning | Study and skill development | Curriculum, examples, exercises and assessment |

## 3. Workspace state model

`DRAFT → CONFIGURED → VALIDATED → ACTIVE → SUSPENDED → CLOSED`

Exceptional states: `BLOCKED`, `RECOVERY_REQUIRED`, `ARCHIVED`.

State transitions must be explicit and auditable. A workspace can be ACTIVE while a specific job is FAILED; workspace and job status are separate state machines.

## 4. Layout model

A workspace may expose:
- navigation and project explorer;
- central editor, canvas, model viewer or document surface;
- terminal, notebook or instrument panel;
- inspector for properties, schema, provenance and permissions;
- workflow/task panel;
- logs, tests, metrics and evidence panel.

Layouts are serializable preferences, not executable authority. Restoring a layout must not silently restore privileged permissions or rerun prior jobs.

## 5. Context package

Minimum context fields:
- task and workspace IDs;
- exact repository and revision references;
- relevant asset paths and digests;
- domain profile and toolbox versions;
- constraints, assumptions and unresolved conflicts;
- source citations and evidence references;
- allowed capabilities and approval references;
- expected outputs and acceptance tests.

Context must be scoped to the task. Secrets are referenced through secure handles and are never copied into workspace manifests or model context.

## 6. Persistence and portability

- Keep durable source assets in Git or the owning native project store.
- Store workspace configuration as versioned data with schema validation.
- Support export/import with preview, validation and conflict detection.
- Do not overwrite an existing workspace or asset without explicit conflict resolution.
- Treat browser storage as device/origin scoped and potentially evictable.
- Keep caches rebuildable and record backup/restore evidence.

## 7. Recovery

Recovery must identify the last valid manifest revision, available asset revisions, missing dependencies and incomplete jobs. Recovery is a preview-first operation. It must not replay side effects, flash hardware, publish, spend money or deploy without a fresh authorization.
