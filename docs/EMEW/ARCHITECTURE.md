# EMEW System Architecture

**Document ID:** EKTA-EMEW-ARCH-0001  
**Version:** 0.1.0  
**Status:** LOCAL CORE IMPLEMENTED — BUILD AND DEVICE VALIDATION PENDING

## 1. Architecture decision

EMEW uses an Android-native control plane with isolated capability adapters. Kotlin and Jetpack Compose own the application lifecycle, UI and Android API integration. Native libraries (Rust/C/C++) are introduced only where measured requirements justify them. A language runtime is an independently versioned provider, not a UI dependency.

## 2. Implemented application slice

The Android project at projects/emew-android-workstation/ implements the Compose shell, PTP-01 theme, adaptive navigation, dashboard and bilingual resources. Local capabilities now include app-private workspace creation/listing, a read-only allowlisted command runner with timeout/output limits, SAF folder selection and child listing, and a runtime inspector. Full PTY/process brokering, file mutations, Git, MCP, RAG and package installation remain unimplemented. Build and emulator validation are pending CI evidence; device validation is not claimed.

## 3. Logical planes

| Plane | Components | Authority |
|---|---|---|
| Presentation | Dashboard, terminal UI, editor, panels, widgets | UI state only |
| Application | Navigation, workspace, package, job and session services | App domain |
| Policy | Capability evaluation, approvals, audit | EKTA policy contract |
| Execution | Process broker, PTY, runtime adapters, remote worker | Bounded execution |
| Intelligence | MCP, RAG, embedding, retrieval, graph projections, agents | Existing EKTA authorities |
| Data | SQLite, FTS, cache, vectors, job ledger | Derived local state |
| Android integration | SAF, MediaStore, notifications, foreground services, overlay, Shizuku/ADB adapters | Android permissions |
| Native foundation | JNI, NDK, Rust/C/C++ libraries | ABI-specific implementation |

## 4. Data and control flow

```text
User Interface
    |
Application Services
    |
Capability Policy + Approval
    |
Execution Broker
    +-- Native Runtime Adapters
    +-- PTY / Shell Adapter
    +-- Package Acquisition Adapter
    +-- MCP Client / Server Adapter
    +-- Remote Worker Adapter
    |
Evidence + Audit Ledger

Canonical EKTA Git records
    |
Revisioned import / sync
    |
Device-local SQLite / FTS / vector / graph projections
```

Local indexes and caches are disposable projections. Canonical knowledge remains Git-governed and revisioned.

## 5. Runtime adapter contract

Each adapter declares:
- stable adapter ID and semantic version;
- API compatibility range;
- runtime/language and version range;
- Android API levels and ABIs;
- execution mode: NATIVE, EMBEDDED, USERSPACE, WASM or REMOTE;
- required artifacts and dependency closure;
- install size and estimated storage;
- CPU/RAM/storage/network requirements;
- filesystem and network capabilities;
- start, stdin, resize, signal, cancel and terminate behavior where relevant;
- timeout, output quota, health check and evidence format;
- license and source provenance;
- install, update, rollback and uninstall semantics.

The UI renders adapter capabilities and status; it does not construct arbitrary shell commands.

## 6. Terminal architecture

Separate terminal presentation from terminal execution:
- Terminal UI: text grid, selection, scrollback, keyboard toolbar, tabs and split panes.
- Session service: session identity, lifecycle, resize, foreground/background policy.
- PTY backend: pseudoterminal allocation, shell process, stream multiplexing and signals.
- Process broker: allowlisted executable, structured argv, working directory, environment allowlist, quotas and cancellation.
- Audit: start/end time, executable identity, exit code, output digest and approval reference.

Current implementation: a one-shot, read-only command runner supports a fixed allowlist (pwd, id, uname, getprop, date, df, ls), rejects shell operators/quotes/substitutions, enforces a 4-second timeout and caps output at 16 KiB. It is not a PTY, does not support stdin/resize/signals and does not provide a general shell. The full PTY/process broker remains a separate gate. Never emulate a PTY by launching commands through a WebView or unrestricted string-concatenated shell.

## 7. Package and resource architecture

Separate:
1. Package acquisition: resolves and downloads an exact artifact.
2. Integrity verification: checks SHA-256, signatures and archive safety.
3. License/provenance review: checks code, docs, models and data separately.
4. Installer: installs into a managed, versioned location.
5. Resource classifier: maps manifest capabilities to Runtime, Compiler, SDK, Framework, Library, IDE, Tool, MCP Server, Agent, Model, Documentation or Dataset registry views.
6. Registry projection: records installed version, origin, status, dependencies, capabilities and owner.
7. Lifecycle manager: update, rollback, remove and garbage-collect.

Registry entries are metadata; they do not grant execution permission.

## 8. Git, MCP, RAG and knowledge

- Git operations reuse a Git adapter and repository identity; writes require explicit scope and audit.
- MCP follows the current protocol and official Kotlin SDK where compatible; transport and capability support are negotiated, not assumed.
- RAG uses canonical source references, parser/chunker versions, embedding model identity, access classification and source spans.
- Knowledge graph uses EKTA typed relation contracts; navigation trees are projections, not duplicate canonical records.
- Agents request capabilities through policy. Model output never authorizes tools by itself.

## 9. Android integration

Default: app-private workspace storage, user-selected Storage Access Framework trees with persisted grants, MediaStore, Android lifecycle and documented public APIs. Current SAF support lists immediate child documents only; create/read/write/rename/delete operations are not yet exposed.

Optional adapters:
- Overlay: user-granted SYSTEM_ALERT_WINDOW only for a user-visible floating control.
- Shizuku: only documented/allowed operations through the user's active Shizuku service.
- ADB: explicitly paired debug bridge; USB path supported where practical.
- Root: separate high-risk adapter, disabled by default, operation-scoped approval.
- Accessibility: only when a real accessibility use case exists; never as a generic permission bypass.

No component claims access to other apps' private data, protected system partitions or unrestricted Android/data access without a verified privilege path.

## 10. Reliability and failure behavior

- Missing permission: return BLOCKED with the exact required user action.
- Missing runtime: show NOT_INSTALLED; never imply execution is available.
- Bad checksum/signature: reject artifact and preserve evidence.
- License unclear: retain metadata only; block redistribution.
- Process timeout: terminate process group, collect logs and mark TIMEOUT.
- Runtime crash: isolate adapter failure; do not crash the application shell.
- Index corruption: rebuild from canonical sources.
- OEM background kill: preserve job state and report interruption; do not claim guaranteed background execution.
