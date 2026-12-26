# EKTA Universal Repository Platform

**Status:** MVP foundation merged into `main`; web checks and Android debug APK build passed on the merged feature revision. Browser/device acceptance and full subsystem coverage remain open.  
**Product:** Web/PWA + Android shell target, offline-first repository intake and stack discovery.

## Start here

- Web app: [apps/repository-platform](../../apps/repository-platform/)
- Architecture: [ARCHITECTURE.md](ARCHITECTURE.md)
- Acceptance plan: [ACCEPTANCE.md](ACCEPTANCE.md)
- Android packaging: [package.json](../../apps/repository-platform/package.json), [Capacitor config](../../apps/repository-platform/capacitor.config.json)
- Existing runtime: [EKTA Runtime API](../../runtime/ekta_runtime/api.py)
- Existing workbench authority: [Universal Workbench](../UNIVERSAL_WORKBENCH/README.md)
- Offline/online modes: [Runtime Modes](../RUNTIME_MODES/README.md)
- Existing Android engineering: [Android Forge](../ANDROID_FORGE/README.md)

## Run with one simple action

### Browser / desktop

From the repository root:

```bash
python -m http.server 8000
```

For a fully integrated local experience, start the existing EKTA Runtime using `sh scripts/start.sh` (Windows: `powershell -ExecutionPolicy Bypass -File scripts/start.ps1`) and open `http://127.0.0.1:8000/platform/`. The platform is mounted by the existing FastAPI runtime and can read its health and UEIL capability endpoints on the same origin. For a static-only preview, run `python -m http.server 8000` from the repository root and open `http://localhost:8000/apps/repository-platform/`; in this mode Runtime integration is unavailable. On first visit, install the PWA from the browser menu. After the application shell is cached, it opens offline.

### Android

The repository includes the shared web application and Capacitor packaging configuration. The GitHub Actions workflow builds the Android debug APK from this source. Download the `ekta-android-debug` artifact from the successful workflow run and install it on an Android device (allow installation from that source when Android asks).

For local Android builds, install Node.js 20+, Java 21 and Android SDK, then:

```bash
cd apps/repository-platform
npm install
npm run prepare:web
npx cap add android
npm run android:sync
cd android
./gradlew assembleDebug
```

The generated `android/` directory is build output in this MVP; the checked-in source of truth is the shared PWA plus Capacitor config and workflow. Release signing is intentionally not configured.

## Import a repository

1. Open **ورود مخزن**.
2. Select the root folder of a local EKTA checkout (Chrome/Edge folder selection is recommended).
3. Wait for IndexedDB intake to finish.
4. Open **پشته‌ها** to inspect detected ecosystems and their manifest paths.
5. The local index persists on the same browser profile/device.

The importer stores file blobs and metadata in browser IndexedDB. Browser quotas, available storage, and device memory constrain very large imports. The MVP accepts directory selection on desktop Chromium, ZIP import on browsers supporting `DecompressionStream('deflate-raw')`, and multi-file selection on Android/mobile. Multi-file selection does not preserve folder paths. ZIP archive extraction is supported in-browser for standard non-encrypted ZIP (stored/deflate) archives up to 512 MiB expanded size; ZIP64, multi-volume archives, encrypted entries and symlinks are rejected. Incremental re-import, selective checkout and Git object-level synchronization are not yet implemented.

## Online web deployment

To enable deployment, first configure **Settings → Pages → Build and deployment → Source: GitHub Actions**, then add the repository Actions variable `EKTA_PAGES_ENABLED=true` under **Settings → Secrets and variables → Actions → Variables**. The workflow deploys the PWA from `apps/repository-platform/` to GitHub Pages on pushes to `main` only when that variable is enabled. The deploy job is intentionally skipped by default because `GITHUB_TOKEN` cannot create the repository Pages site when Pages has not been enabled by an administrator. Until a successful deployment is visible, do not assume a public app URL exists. The app can always be run locally with the one-command HTTP server above.

## Online connection

Open **اتصال و همگام‌سازی**, enter `metsam-mastem/EKTA`, and choose **بررسی مخزن**. The online connector reads repository metadata and the recursive Git tree using GitHub's public API. It does not clone, download all blobs, write commits, authenticate private repositories, or modify GitHub.

## Architecture and invariants

- Existing EKTA code remains in its existing subsystem and keeps its own language, build system, schema and runtime.
- The platform is an additive shell and integration layer, not a rewrite or a new universal runtime.
- Git remains canonical for source, schemas, docs and reviewed changes.
- IndexedDB is a device-local cache/import database, not a replacement for Git or the canonical database.
- Each stack is discovered from evidence (manifests and known paths); detection is not proof of buildability or runtime readiness.
- Imported code is treated as untrusted data and is never executed by the browser.
- No arbitrary shell, dynamic plugin loading, automatic workflow dispatch, or write-to-main behavior is enabled.
- Online sync is read-only in this release. Future write support must use authenticated GitHub App/OAuth scopes, explicit review, changesets and conflict handling.
- The existing Runtime, UWIA, UCEF, Delivery, Atlas Explorer and Android Forge remain canonical owners of their respective capabilities.

## Current MVP limits

- No private-repository auth or GitHub write access.
- No ZIP/TAR import, clone/pull, bidirectional sync or conflict resolver.
- No execution of imported stacks.
- No claim that all 2,700+ repository entries have been exhaustively mapped to runnable app features.\n- Runtime mounting is read-only at this stage: health and UEIL capability discovery only; execution, write operations and privileged adapters remain outside the MVP.
- Android debug APK was produced by CI and uploaded as `ekta-android-debug`; this is an unsigned debug build, not a Play Store/release package.
