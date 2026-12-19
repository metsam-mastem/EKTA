# Third-party source and license notices

## JSON Resume schema

- Source repository: https://github.com/jsonresume/jsonresume.org
- Source path: `packages/schema/schema.json`
- Source revision: `master` at retrieval; source blob SHA `981670a6ddc473d8609abfcd6159fca0da2e8158`
- Package version inspected: `@jsonresume/schema 1.11.0`
- License: MIT (confirmed in source package metadata).
- Local copy: `schemas/json-resume.schema.json`
- Use: interoperability import/export format only. The MIV canonical identity/evidence model remains richer and is not constrained to resume sections.

The schema is copied as a separate, versioned interoperability artifact. Keep its source URL, version, and license notice with future updates. Do not edit the third-party schema in place; add MIV extensions through an explicit mapping layer or JSON Resume `custom` fields.

## Other researched projects (not vendored as dependencies)

| Project | License / source note | Intended use |
|---|---|---|
| Dexie.js | Apache-2.0 | Optional IndexedDB wrapper if native adapter maintenance becomes costly |
| Yjs / y-indexeddb | MIT | Optional collaborative document CRDT and offline persistence |
| Reactive Resume | MIT | Resume layout/export workflow reference; do not copy product wholesale |
| Transformers.js | Apache-2.0 | Optional browser ONNX model adapter |
| Pocket ID | BSD-2-Clause | OIDC provider reference for self-hosted identity |
| authentik | MIT | Larger self-hosted identity provider option |
| Temporal TypeScript SDK | MIT | Durable server-side workflow reference; not a mobile dependency |
| Ajv | MIT | JSON Schema validator if schemas grow beyond the zero-dependency checks |\n| JSON Resume CLI | MIT; v3.11.0 inspected | Workstation/server-side resume export reference |\n| JSON Resume Class Theme | MIT; v0.7.0 inspected | Self-contained offline HTML theme reference |\n| pdf-lib | MIT; v1.17.1 inspected | Optional browser/Node PDF generation adapter |\n| PDF.js | Apache-2.0 | Optional PDF viewing and evidence inspection |

Before importing any additional source code, pin a release/commit, verify the license file at that exact revision, preserve copyright notices, run dependency/security review, and add tests. Search result snippets alone are not sufficient for legal approval.
