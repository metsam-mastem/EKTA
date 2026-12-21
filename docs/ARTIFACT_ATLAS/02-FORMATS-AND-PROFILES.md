# Artifact Formats and Delivery Profiles

## 1. Output-form taxonomy

| Output form | Typical contents | Suitable use | Important constraints |
|---|---|---|---|
| Singleton HTML | One `.html` with inline CSS/JS and embedded small assets | Demo, interactive document, small offline tool | Browser sandbox, CSP, file:// restrictions, size growth, no private backend secrets |
| Web directory | HTML, CSS, JS, assets, fonts, data | Static web app | Relative paths, MIME types, routing and browser compatibility |
| PWA bundle | Web directory, manifest, service worker, icons | Installable browser application | HTTPS/localhost install requirements; offline cache lifecycle |
| Source bundle | Source, lockfiles, build recipe, tests, license | Developer handoff | Requires toolchain and dependency resolution |
| Portable directory | Runtime, app files, relative launcher, config | USB / removable storage | OS-specific launcher, write permissions, path relocation and bundled runtime |
| Portable archive | Portable directory compressed as ZIP / TAR / 7z | Transfer and archival | Extraction safety, integrity and platform-specific runtime |
| Setup / installer | MSI, EXE installer, PKG, DEB, RPM, APK, AAB, AppImage, etc. | Managed installation | Signing, platform policy, elevation, uninstall and rollback |
| Container image | OCI image and metadata | Server / reproducible runtime | Digest pinning, SBOM, runtime constraints and registry availability |
| Python distribution | wheel, sdist, lock / requirements bundle | Python library / CLI | Python ABI, platform wheels, dependency hashes |
| Node distribution | npm package, static build, standalone executable | Web / Node apps | Node version, native addons and package lock |
| Android package | APK / AAB plus metadata | Android deployment | ABI, min/target API, permissions, signing and device tests |
| Model package | Weights, tokenizer, config, quantization metadata | Local inference | License, model revision, hardware envelope and runtime compatibility |
| Knowledge package | Markdown, JSON, SQLite, graph export, HTML/PDF/EPUB | Offline reference atlas | Provenance, link integrity, schema version and index rebuild |
| Media project | Native editable project plus rendered assets | Audio/video/animation | Codec, plugin, font and source-asset licenses |
| Engineering dossier | CAD, PCB, BOM, drawings, firmware, test report | Fabrication / hardware handoff | Units, revision, manufacturing constraints and safety evidence |

## 2. Target delivery profiles

| Profile ID | Expected payload | Required verification |
|---|---|---|
| `single-html` | One HTML file, optionally self-contained | Open in supported browsers; no external network dependency if offline is claimed |
| `web-static` | Static web directory | Link/path checks, MIME and browser tests |
| `pwa-offline` | PWA files and offline cache policy | Install test, offline reload, cache update and recovery |
| `source-portable` | Source tree and manifest | Clean checkout / extraction and documented test |
| `developer` | Source, pinned dependencies, toolchain and test guide | Reproducible dependency install and tests |
| `portable-usb` | Relocatable app directory / archive | Run from a different path and non-admin account where supported |
| `runtime-online` | Runtime and online dependency declaration | Install / launch / health check |
| `offline-cold-install` | Runtime plus all legally redistributable dependencies | Network disabled install, launch, update and rollback |
| `windows-installer` | Signed or explicitly unsigned setup package | Install, upgrade, uninstall and signature checks |
| `linux-package` | AppImage / DEB / RPM or documented archive | Clean VM install and dependency validation |
| `mobile-android` | APK / AAB or Termux package profile | ABI/API, permission review and real-device test |
| `container` | OCI image by immutable digest | SBOM, vulnerability scan and runtime smoke test |
| `model-local` | Model payload, tokenizer, config and runtime profile | License, checksum, memory/compute and inference smoke test |
| `knowledge-offline` | Docs, structured index and optional local DB | Provenance, schema and search/index smoke test |
| `customer-handover` | Deliverables, operator guide and support data | Acceptance checklist, recovery and access transfer |

Profiles are contracts, not claims that a builder or installer currently exists. The Delivery Control Plane registry is the canonical source for currently registered profiles; this atlas adds explanatory format detail.

## 3. Singleton HTML engineering rules

A singleton HTML artifact can embed:
- CSS in `<style>`.
- JavaScript in `<script>`.
- Small raster assets as data URIs.
- SVG markup inline.
- Small JSON datasets in script/data blocks.

It should not embed:
- API keys, passwords, private tokens or privileged credentials.
- Large video/audio/model payloads where file size and browser memory become unreasonable.
- A server-side database or trusted secret-bearing business logic.
- Native executables or OS installation privileges.

Required checks:
1. Parse / lint HTML, CSS and JavaScript.
2. Detect unintended external requests.
3. Verify embedded asset MIME types and size budget.
4. Run browser smoke tests in supported engines.
5. Test file-open behavior separately from localhost/HTTPS behavior.
6. Confirm CSP and browser API compatibility.
7. If offline is claimed, block network access and repeat the workflow.

## 4. Portable package engineering rules

A portable package should use relative paths, a documented launcher, a declared runtime strategy and a writable data location. It must not silently write user data into the application directory. Validate relocation by copying the package to a different absolute path and launching it without relying on the original environment.

## 5. Setup / installer engineering rules

An installer must declare target OS and architecture, installation scope, required privileges, installed files, registry/service changes, data migration, uninstall behavior, rollback behavior, signing state and dependency acquisition. Setup generation is a build operation; it is not equivalent to packaging source files into ZIP.

## 6. Format conversion rules

Every conversion is a transformation edge with:
- Input format and version.
- Output format and version.
- Adapter and toolchain version.
- Lossless / lossy / semantic-change classification.
- Known unsupported features.
- Validation method and evidence.

Never label a conversion lossless without a round-trip or format-specific equivalence test.
