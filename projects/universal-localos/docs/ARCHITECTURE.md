# Universal LocalOS — Architecture 0.1.0

## Product contract
A local-first universal workbench with a hybrid evolution path. MVP is a browser-installable PWA; it is not a kernel/bootable OS and does not yet provide multi-user SaaS hosting.

## Architecture decisions
- **Runtime:** standards-based browser runtime; static files, no build step and no required server-side process.
- **UI:** semantic HTML + CSS + native ES modules; RTL-first, responsive layout.
- **Domain core:** pure functions in `src/core.mjs`; UI adapter in `src/app.mjs`.
- **Persistence:** browser `localStorage`, versioned workspace envelope, explicit JSON export/import. Browser storage is origin/device scoped and may be cleared by the browser.
- **Offline:** service worker cache for app shell on HTTP(S)/localhost. First visit requires a local static server; `file://` cannot install a service worker.
- **Extension model:** manifest registry only in MVP. No dynamic code loading/eval. Future plugin runtime must use capability declarations, sandboxing, signed packages and explicit user approval.
- **Cloud evolution:** provider adapters behind interfaces; sync/API/auth/tenant services remain out of MVP scope. Local mode must remain fully functional when all providers are absent.

## Logical layers
1. Experience layer — responsive shell, navigation and views.
2. Application layer — event handlers, view routing and workspace orchestration.
3. Domain layer — task/note/plugin validation and import/export contracts.
4. Persistence adapter — localStorage today; IndexedDB/SQLite adapter later.
5. Extension boundary — plugin manifests today; sandboxed capability runtime later.
6. Provider boundary — future optional AI, sync, remote API and SaaS adapters.

## Data model
- Workspace: `{ tasks: Task[], notes: Note[], plugins: PluginManifest[] }`
- Task: `id`, `title`, `status(open|done)`, `createdAt`, optional `updatedAt`.
- Note: `id`, `title`, `body`, `updatedAt`.
- PluginManifest: `id`, `name`, `version`, `description`, `enabled`.
- Export envelope: `format=universal-localos-workspace`, `version=1`, `exportedAt`, `data`.

## Trust boundaries and risks
- Imported JSON is untrusted; the importer validates format, version, collections and core record fields before replacing state.
- Plugin manifests are metadata only. Enabling a manifest does not execute code.
- No secrets, credentials or personal data are transmitted by this MVP.
- Browser storage is not encrypted and is not a substitute for encrypted file/database storage for sensitive data.
- Static app-shell cache is not a backup of user data; export JSON separately.

## Evolution path
`localStorage -> IndexedDB/SQLite adapter -> encrypted local vault -> optional sync adapter -> auth/tenant/API control plane -> hosted SaaS deployment`.
