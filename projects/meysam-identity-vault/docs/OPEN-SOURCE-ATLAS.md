# Open-source implementation atlas

**Purpose:** Reuse mature, relevant source code without turning MIV into a dependency-heavy clone of another product.  
**Review date:** 2026-12-19.  
**Selection rule:** inspect license, maintenance status, platform fit, data portability, offline behavior, resource use, and security boundary before adoption.

## 1. Local-first storage and synchronization

### Dexie.js — https://github.com/dexie/Dexie.js
- Role: IndexedDB wrapper, schema migrations, observable queries, optional cloud sync.
- License: Apache-2.0.
- Decision: native IndexedDB adapter first, so the baseline PWA stays dependency-free. Re-evaluate Dexie if multi-table migrations and query complexity outgrow the small adapter.
- Avoid: legacy dexie-observable and dexie-syncable addons; upstream marks them unmaintained/deprecated.

### Yjs — https://github.com/yjs/yjs
### y-indexeddb — https://github.com/yjs/y-indexeddb
- Role: CRDT shared documents and offline persistence; useful for concurrent editing and conflict-free sync.
- License: MIT.
- Decision: defer until multi-device/collaborative editing is a real requirement. Do not use CRDT for every record; evidence and identity claims need explicit review/audit semantics.
- Source concepts: Y.Doc, shared types, update persistence, provider abstraction.

### RxDB — https://github.com/pubkey/rxdb
- Role: local-first JavaScript database with replication adapters.
- Decision: evaluate as an alternative if the product needs reactive queries and a mature replication layer. Do not combine RxDB and Dexie as competing primary stores.

## 2. Resume interoperability and export

### JSON Resume — https://github.com/jsonresume/jsonresume.org
- Current schema package: `packages/schema`, version 1.11.0 at review.
- License: MIT.
- The old `jsonresume/resume-schema` repository is archived/moved; new work belongs in the monorepo.
- Local source copy: `schemas/json-resume.schema.json`.
- Decision: use as an interchange/export profile. MIV's canonical data model remains richer: claims, evidence, verification state, grants, publication snapshots and provenance cannot be flattened into a conventional resume without loss.

### Reactive Resume — https://github.com/AmruthPillai/Reactive-Resume
- Role: practical source reference for resume editing, templates, preview, export and self-hosting.
- License: MIT.
- Decision: study template/rendering and export boundaries; do not adopt its full stack into the low-resource MIV PWA.

### JSON Resume CLI and offline themes — https://github.com/jsonresume/jsonresume.org\n- Current CLI package: `packages/cli`, version 3.11.0 at review, MIT.\n- Role: validate and export JSON Resume to HTML/PDF/Markdown/text; CLI is a Node.js workstation tool.\n- Decision: use for batch/server-side exports only after integration tests; do not make Puppeteer/Node a mobile dependency.\n\n### Class Theme — https://github.com/jsonresume/jsonresume-theme-class\n- Version 0.7.0 at review, MIT.\n- Role: self-contained HTML theme designed to work offline without third-party requests.\n- Decision: strongest candidate for an offline HTML export reference; inspect typography and print CSS, then adapt only with attribution/license compliance.\n\n## 3. Validation and contracts

### Ajv — https://github.com/ajv-validator/ajv
- Role: JSON Schema Draft 2020-12 / Draft-07 validation, browser and Node support.
- License: MIT.
- Decision: current MVP keeps schema checks dependency-free where possible. Add Ajv as a pinned dependency once runtime schema validation is required across browser and server, with strict formats and test fixtures.
- Contract rule: schema version, migration, validation errors and provenance must be explicit.

## 4. Local AI

### Transformers.js — https://github.com/huggingface/transformers.js
- Role: run selected ONNX models in browsers using WASM/WebGPU where supported.
- License: Apache-2.0.
- Decision: optional adapter only. Disable remote model fetching; load only locally installed, pinned model assets. WebGPU is an optimization, never a requirement.
- Model manifest must include model revision, license, checksum, runtime, task, expected memory and uninstall path.

### ONNX Runtime — https://github.com/microsoft/onnxruntime
- Role: cross-platform inference runtime with mobile and web options.
- Decision: workstation/Android adapter candidate after measured device tests; not a hard dependency of the PWA core.

### Ollama — https://github.com/ollama/ollama
- Role: local model service on a self-hosted workstation.
- Decision: workstation provider adapter, not Android baseline runtime. Use structured outputs and explicit allowlisted tool calls.

## 5. Identity and access control

### Pocket ID — https://github.com/pocket-id/pocket-id
- License: BSD-2-Clause.
- Role: lightweight self-hosted OIDC provider with passkey-first sign-in.
- Decision: possible identity provider for self-hosted deployment; it does not replace MIV's application authorization and owner allowlist.

### authentik — https://github.com/goauthentik/authentik
- License: MIT.
- Role: broader self-hosted identity provider supporting OIDC, SAML, LDAP and RADIUS.
- Decision: use only if the deployment grows into multiple services/users. Too much operational weight for the smallest installation.

### Security implementation boundary
- Google OIDC authenticates an identity; MIV server must still verify issuer, audience, signature, expiry, nonce/state, verified email and owner allowlist.
- Authorization is enforced server-side for every protected operation.
- GitHub App installation is separate from Google login and must use least-privilege repository permissions.
- No client secret, bot token, provider key or private allowlist is committed to browser code or APK.

## 6. Workflow and automation

### Temporal TypeScript SDK — https://github.com/temporalio/sdk-typescript
- License: MIT.
- Role: durable long-running workflows, retries, recovery and orchestration.
- Decision: not used in mobile/PWA runtime. Adopt only for a later self-hosted server worker tier when durable distributed execution justifies operational cost.
- Current local workflow engine uses a compact IndexedDB journal for job metadata/events; raw input/output are not journaled by default.

## 7. PWA / Android packaging

### Capacitor — https://github.com/ionic-team/capacitor
- Role: package a web application as native Android/iOS with platform plugin access.
- Decision: evaluate for Android companion once the PWA data contract and offline behavior are stable. Do not ship an empty web wrapper and call it a native app.
- Android baseline: no mandatory GPU/NPU, no model bundle, no auto-download of model weights.

## Adoption decision matrix

| Capability | Current implementation | Candidate source | Decision |
|---|---|---|---|
| Local job journal | Native IndexedDB adapter | Dexie | Keep native now |
| Collaborative edit | Not implemented | Yjs | Defer |
| Resume interchange | JSON Resume schema vendored | JSON Resume | Adopt as export contract |
| Runtime schema validation | Basic smoke checks | Ajv | Next candidate |
| Resume templates | Current portfolio shell | Reactive Resume / JSON Resume Class Theme | Reuse patterns selectively |\n| HTML/PDF export | Not complete | JSON Resume CLI / pdf-lib | HTML first; PDF adapter after font tests |\n| PDF evidence viewing | Not implemented | PDF.js | Add only if in-app viewer is needed |
| Browser inference | Not connected | Transformers.js | Optional future adapter |
| Workstation inference | Not connected | Ollama | Optional server adapter |
| Identity provider | Design only | Pocket ID / authentik / Google OIDC | Choose per deployment |
| Durable server workflows | Not implemented | Temporal | Defer |
| Android packaging | Not built | Capacitor | Next platform phase |

## Source and license policy

Do not copy code based on search snippets. For every vendored implementation:
1. fetch the exact source file and its license from the upstream repository;
2. pin commit SHA or release tag;
3. preserve license/copyright notices;
4. document local modifications;
5. add tests for behavior relied upon;
6. run dependency and security review;
7. record why vendoring is better than a maintained package dependency.

Third-party schema provenance is recorded in [THIRD-PARTY-NOTICES.md](../schemas/THIRD-PARTY-NOTICES.md).
