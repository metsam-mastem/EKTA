# FLUJO Version Compatibility and Acquisition

**Assessment date:** 2026-12-23  
**Latest verified upstream release:** [v3.51.3](https://github.com/mario-andreschak/FLUJO/releases/tag/v3.51.3), published 2026-12-22  
**Exact tag commit:** `a6c057dd3beb56169df1c88d88d5576fa9aab1d1`  
**Package:** `flujo-ai@3.51.3`  
**Declared Node engine:** `^22.23.4 || ^24.22.1`

## Runtime compatibility

| Runtime line | Latest observed patch | Lifecycle | FLUJO engine match | Recommendation |
|---|---:|---|---|---|
| Node.js 22 | 22.24.0 | Maintenance LTS | Yes | Retain as compatibility lane |
| Node.js 24 | 24.24.0 | Maintenance LTS | Yes | Preferred primary lane |
| Node.js 26 | 26.15.1 | Active LTS | No, excluded by current package engines | Do not force; wait for upstream engine support |
| Node.js 27 | 27 alpha | Alpha | No | Never use for production acceptance |

The earlier EKTA environment observation was Node.js 22.16.0, which fails FLUJO's declared minimum 22.23.4. This is a hard compatibility failure, not a warning. Use Node 24.24.0 as the preferred test lane and Node 22.24.0 as the secondary compatibility lane. Keep runtimes side-by-side through a version manager or isolated containers; do not overwrite the host runtime.

Node.js 26.15.1 fixes CVE-2026-143945 in the 26.x line, but FLUJO's current `engines.node` excludes Node 26. Security freshness does not override the upstream compatibility contract. Node 22 and 24 are not affected by that particular V8 issue.

## FLUJO release catalogue

`RELEASE_CATALOG.json` records all 53 releases returned by the upstream GitHub Releases API on the assessment date. It is an index, not a mirror of every binary. The exact-version downloader fetches release metadata at execution time and refuses an artifact without a SHA-256 digest. The guarded `--all-versions` mode plans the total size first, then downloads each available release sequentially into a version-isolated directory; it skips releases that do not publish the selected platform artifact.

The supplied ZIP already reports package version 3.51.3, which matches the latest release version. However, the ZIP itself is not proven to have been built from the v3.51.3 tag commit. Its archive SHA-256 and ordered content digest remain the identity of that upload; do not relabel it as a tag archive.

## Artifact selection

| Platform | Default artifact | Alternative |
|---|---|---|
| Windows x64 | `flujo-desktop-setup.exe` | `flujo-setup.exe` (bootstrap installer; not the desktop bundle) |
| Linux x64 | `flujo-desktop-linux-x86_64.AppImage` | `flujo-desktop-linux-amd64.deb` |
| macOS ARM64 | `flujo-desktop-mac-arm64.dmg` | — |
| macOS x64 | `flujo-desktop-mac-x64.dmg` | — |
| Android / Termux | No official desktop installer in the release assets | Use the npm/CLI path only after validating Node engine, native dependencies and process constraints; Android support is NOT established by the desktop release matrix |

The release's desktop binaries are large (roughly 480–613 MB each). Android is not a published desktop target; do not install Windows/Linux/macOS artifacts on Android. A Termux/npm route is a separate compatibility experiment and is not accepted until tested. Downloading every historical platform binary would duplicate many gigabytes and provides no additional compatibility guarantee. The catalogue retains every release version; `scripts/acquire-release.mjs` downloads a selected version/platform into a version-isolated directory and verifies its SHA-256 before making it available. It never executes the installer.

## Exact-version acquisition

Requires a Node version supported by the FLUJO package (22.23.4+ in 22.x or 24.22.1+ in 24.x).

```bash
node projects/flujo-runtime-integration/scripts/acquire-release.mjs --version latest --platform linux --arch x64 --format appimage
node projects/flujo-runtime-integration/scripts/acquire-release.mjs --version 3.51.2 --platform linux --arch x64 --format appimage
node projects/flujo-runtime-integration/scripts/acquire-release.mjs --version 3.51.3 --platform win32 --arch x64 --format exe
node projects/flujo-runtime-integration/scripts/acquire-release.mjs --version 3.51.3 --platform darwin --arch arm64 --format dmg

# Download every published release artifact available for one selected platform.
# The explicit confirmation flag is mandatory because the total may be many gigabytes.
node projects/flujo-runtime-integration/scripts/acquire-release.mjs --all-versions --confirm-multi-gigabyte --platform linux --arch x64 --format appimage
```

For source/runtime installs, prefer the versioned npm package and lockfile rather than a desktop installer:

```bash
npm view flujo-ai@3.51.3 version dist.integrity
npx --yes flujo-ai@3.51.3
```

Do not run `npm update` against a historical FLUJO checkout to make it appear current. Upgrade by selecting a published FLUJO release, preserving its lockfile, then running the upstream release's own checks.

## Upgrade and rollback policy

1. Preserve each acquired artifact under `cache/flujo/releases/<version>/<platform>-<arch>/`.
2. Verify GitHub's published SHA-256 asset digest before atomic rename.
3. Keep the prior accepted version until the new version passes runtime, MCP, security and EKTA adapter conformance.
4. Never run two installers over the same application directory. Use a disposable VM/container or separate OS profile for historical comparisons.
5. Keep a version-to-adapter compatibility record. Unknown API schema or engine mismatch means BLOCKED.
6. Re-check the upstream Releases API before every new acquisition; this catalogue is a dated snapshot and may become stale.

## Known upstream freshness mismatch

The upstream website landing page observed during this audit displayed 3.50.3 while the GitHub release and package metadata were already at 3.51.3. Treat the signed/tagged release metadata and package manifest as the version source of truth; record the website mismatch as a documentation issue, not as evidence that the npm package is stale.
