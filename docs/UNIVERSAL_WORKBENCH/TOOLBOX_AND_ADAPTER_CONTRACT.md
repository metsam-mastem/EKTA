# UWIA — Toolbox and Adapter Contract

**Status:** PROPOSED / integration contract

## 1. Definitions

A tool is one bounded capability. A toolbox is a curated set of tools with compatibility and purpose metadata. An adapter translates the workbench contract to an external engine, API, CLI, device or service.

A toolbox does not own the underlying tool's source code, license or native project format.

## 2. Reuse-first policy

Before adding a new tool, inspect EKTA's existing plugin/adapter registry and specialist workstreams. Prefer an existing maintained open-source tool where it meets the requirement. Do not fork or reimplement a mature engine without a documented gap and decision record.

## 3. Adapter manifest requirements

The adapter manifest must reuse or extend the canonical plugin manifest schema rather than create a competing registry. Required semantic fields:

| Field | Requirement |
|---|---|
| adapter_id / version | Stable identity and semantic version |
| owner / license / source | Maintainer, license and provenance |
| engine | Tool name, exact version and distribution channel |
| platforms | OS, architecture and runtime constraints |
| capabilities | Declared operations, using least privilege |
| inputs / outputs | Typed formats and schema references |
| execution_mode | Embedded, process, container, browser, device or remote |
| resources | CPU, RAM, storage, GPU, time and concurrency bounds |
| permissions | Filesystem, network, shell, device, camera, microphone, GPU |
| health / cancel | Health probe, timeout, cancellation and error behavior |
| evidence | Logs, artifact digests, test results and environment identity |
| compatibility | Workspace schema, workflow schema and dependency constraints |

## 4. Capability semantics

Use the existing EKTA capability vocabulary and policy. Capability labels are requests, not grants. The policy engine evaluates actor, target, adapter, environment, scope, duration and approval.

Examples:
- `DISCOVER`, `INSPECT`, `VIEW`: read-only access.
- `IMPORT`, `EXPORT`: controlled data movement.
- `EDIT`: modifies a bounded workspace.
- `BUILD`, `SIMULATE`, `TEST`: executes in a resource-limited environment.
- `FLASH`, `DEVICE_CONTROL`, `PUBLISH`: high-impact operations requiring separate approval and target binding.

## 5. Invocation contract

Every invocation carries:
- invocation ID and idempotency key where applicable;
- adapter ID and exact version;
- workspace and task IDs;
- expected input revision/digests;
- requested capability and policy decision;
- bounded inputs and resource limits;
- timeout and cancellation token;
- output schema and evidence contract.

Every result returns:
- terminal status: `PASS`, `FAIL`, `NOT RUN`, `BLOCKED`;
- exit/result code and concise diagnostic;
- output references and digests;
- exact tool/runtime versions;
- logs and evidence references;
- side-effect summary and changed asset list.

## 6. Toolbox composition

A toolbox descriptor groups adapter references by task purpose and compatibility. It may declare required, optional and alternative tools. It must not duplicate plugin manifests or silently install dependencies.

Resolution fails closed when a required tool is missing, incompatible, untrusted or over budget. Alternative adapters must be explicit and produce comparable output contracts.

## 7. Open-source and commercial use

Before installation, bundling or redistribution, record license identifier, source URL, version, notices, transitive dependency obligations, trademark constraints and commercial redistribution status. A tool being open source does not automatically permit every packaging or commercial distribution model.
