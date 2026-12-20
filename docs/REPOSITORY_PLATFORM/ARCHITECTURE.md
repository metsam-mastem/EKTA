# EKTA Universal Repository Platform — Architecture

## 1. Goal

Provide a unified offline-first application surface for the whole EKTA repository while preserving the autonomy of every existing and future stack. The platform composes existing capabilities; it does not flatten languages, duplicate registries, or replace subsystem runtimes.

## 2. Logical planes

```mermaid
flowchart TB
  WEB[Web / PWA] --> SHELL[Repository Platform Shell]
  AND[Android / Capacitor] --> SHELL
  SHELL --> INTAKE[Safe Repository Intake]
  SHELL --> NAV[Repository / Stack Explorer]
  SHELL --> CONNECT[Online Git Connector]
  INTAKE --> DB[(IndexedDB local cache)]
  CONNECT --> GIT[GitHub canonical repository]
  GIT --> MAN[Manifests / Schemas / Registries]
  NAV --> ADAPT[Stack Descriptor Adapters]
  ADAPT --> PY[Python Runtime]
  ADAPT --> RS[Rust / Go / JVM / Web / Other stacks]
  ADAPT --> DOMAIN[Specialist subsystems]
  DB --> INDEX[Rebuildable local inventory]
  GIT --> INDEX
```

## 3. Source-of-truth boundaries

| Concern | Canonical owner | Platform role |
|---|---|---|
| Source code and history | Git repository | Browse, import and link |
| Atlas identity and relations | Existing atlas registries | Read and navigate |
| Capabilities and execution | Runtime / UCEF / UWIA and specialist engines | Discover and invoke only through approved adapters |
| Delivery packages | EKTA Delivery | Display and verify through its contracts |
| Android build lifecycle | Android Forge / UAPGE | Android shell packaging; no competing app factory |
| Device-local import | Browser IndexedDB | Cache and searchable file inventory |
| User preferences / ephemeral UI | Device storage | Local-only state |

## 4. Intake pipeline

`SELECT → NORMALIZE RELATIVE PATH → CLASSIFY → HASH (future) → STORE BLOB + METADATA → INDEX → REPORT`

The MVP stores selected files in IndexedDB and classifies common ecosystems using known manifests. It does not parse every language, validate all schemas, extract archives, or execute imported content.

## 5. Stack isolation

A stack descriptor is an observed view, not a new authority. It contains:
- Stable local classifier key.
- Display name and ecosystem.
- Evidence paths and manifest paths.
- File count and detected status.
- Optional canonical registry references in later releases.
- Readiness state: `DISCOVERED`, `VALIDATED`, `BUILDABLE`, `RUNNABLE`, `BLOCKED`, or `UNKNOWN`.

A discovered stack must not be labelled runnable without a host-specific environment check and successful tests. Existing owners retain build commands, dependencies, licenses, and execution policy.

## 6. Offline and online behavior

### Offline
- PWA application shell is cached by service worker.
- Imported blobs and metadata persist in IndexedDB.
- Browsing the imported inventory and stack evidence works without network.
- Remote GitHub metadata and content not previously cached are unavailable.

### Online
- Public GitHub repository metadata and recursive tree can be read.
- Remote content remains Git-authoritative.
- Network failures do not erase or block local data.
- The MVP has no remote writes, private repository credentials, or silent sync.

## 7. Android

Capacitor wraps the same PWA assets. The Android target reuses the same UI and IndexedDB storage model. The checked-in Capacitor config is the reproducible wrapper input; CI creates the native Android project, syncs web assets and builds a debug APK. Android SAF/native folder selection and large-repository streaming are future native adapter work; current browser file intake support depends on WebView implementation.

## 8. Security and trust

- Imported repository content is untrusted.
- Never evaluate imported JavaScript, scripts, notebooks, macros, workflow files or binaries.
- No dynamic import from user-controlled paths.
- No arbitrary shell or command execution in the shell.
- Browser storage is not encrypted secret storage.
- Public GitHub read API only; no tokens in source or localStorage.
- Enforce size/quota errors and preserve partial-import reporting.
- Android release signing is out of scope until protected signing and provenance gates exist.

## 9. Scaling strategy

The MVP uses IndexedDB for small and medium imports. Large repository support must move to streaming file intake and/or a local EKTA Runtime API backed by filesystem + SQLite/FTS, with bounded memory, incremental indexing and resumable jobs. The browser must not attempt to hold all source files in RAM.

## 10. Explicit non-goals

No replacement for Git, no universal build system, no universal package manager, no new canonical graph/vector store, no claim of full semantic understanding, no automatic code execution, and no autonomous writes to GitHub.
