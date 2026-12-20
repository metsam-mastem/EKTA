# First Researched Application Records

**Snapshot date:** 2026-12-20  
**Scope:** first two EKTA-relevant developer-environment apps visible in the source register. This is a seed set, not a representative sample of the whole atlas.

## 1. Termux

**Identity:** Termux  
**Status:** researched seed; package identity still needs device/store cross-check.  
**Primary repository:** https://github.com/termux/termux-app  
**Package ecosystem:** https://github.com/termux/termux-packages  
**Official website:** https://termux.dev/

The official project README describes Termux as an Android terminal application and Linux environment. It explicitly separates the application UI/terminal-emulation repository from the package build repository. It also documents companion apps such as Termux:API, Termux:Boot, Termux:Float, Termux:Styling, Termux:Tasker and Termux:Widget.

**EKTA relevance:** strong candidate for a mobile local-execution node: scripts, shell tools, Git/SSH workflows, package installation and automation bridges. Engineering review must account for Android background process limits, filesystem permissions, app signing/source compatibility and the lifecycle behavior of long-running processes.

**Source links**
- App source: https://github.com/termux/termux-app
- Packages/build system: https://github.com/termux/termux-packages
- Project site: https://termux.dev/

## 2. UserLAnd

**Identity:** UserLAnd  
**Status:** researched seed; package ID and current runtime details remain to be verified.  
**Project repository:** https://github.com/CypherpunkArmory/UserLAnd  
**Common assets:** https://github.com/CypherpunkArmory/UserLAnd-Assets-Support  
**Official website:** https://userland.tech/

The official repository describes UserLAnd as a way to run Linux distributions or applications on Android without root. Its project documentation describes terminal and VNC sessions. The main README points to separate repositories for shared and distribution-specific assets, so the main project repository must not be mistaken for the complete runtime asset set.

**EKTA relevance:** potential alternative mobile Linux execution layer. Compare its provisioning model, PRoot/QEMU dependencies, architecture coverage, storage footprint and maintenance against Termux before choosing an EKTA default.

**Source links**
- Main project: https://github.com/CypherpunkArmory/UserLAnd
- Getting started: https://github.com/CypherpunkArmory/UserLAnd/wiki/Getting-Started-in-UserLAnd
- Common runtime assets: https://github.com/CypherpunkArmory/UserLAnd-Assets-Support
- Releases: https://github.com/CypherpunkArmory/UserLAnd/releases


## 3. Acode

**Identity:** Acode
**Status:** researched seed; exact installed package variant still pending.
**Official website:** https://acode.app/
**App source:** https://github.com/Acode-Foundation/Acode
**Website source:** https://github.com/Acode-Foundation/acode.app

The official project describes an open-source Android/iOS code editor. Its repository documents a shared editor with native Android/iOS service bridges, while the official Android guide describes a proot-based Alpine Linux terminal, Git, SSH, FTP/SFTP, plugin support and developer APIs. The source repository declares MIT; review third-party components and generated assets separately.

**EKTA relevance:** strong mobile coding workbench candidate. Evaluate the terminal runtime, plugin API, native bridge, language-server integrations and local project storage. The screenshot's exact free/pro package variant remains unresolved; do not assume the package ID from a store listing is the one installed.

**Source links**
- App source: https://github.com/Acode-Foundation/Acode
- Official docs: https://acode.app/android-ide
- F-Droid listing: https://f-droid.org/en/packages/com.foxdebug.acode/

## 4. OpenCode

**Identity:** OpenCode; core coding agent and official mobile companion are separate components.
**Status:** researched seed; screenshot listing/package ID still pending.
**Core agent:** https://github.com/anomalyco/opencode
**Official mobile app:** https://github.com/anomalyco/opencode-mobile
**Legacy Android repository:** https://github.com/anomalyco/opencode-android

The core repository is an open-source coding agent. The current official mobile repository contains Android and iOS apps, a notification relay and shared packages. The previous Android repository explicitly states that development moved to the current mobile repository.

**EKTA relevance:** possible remote agent-control interface. It must not be conflated with running the OpenCode CLI locally on Android through Termux or Acode. Evaluate server pairing, authentication, remote reachability and security before integration.

**Source links**
- Core agent: https://github.com/anomalyco/opencode
- Current mobile source: https://github.com/anomalyco/opencode-mobile
- Migration notice: https://github.com/anomalyco/opencode-android

## 5. F-Droid

**Identity:** F-Droid client  
**Status:** researched seed; package identity and license are supported by the official listing.  
**Package ID:** `org.fdroid.fdroid`  
**Official listing:** https://f-droid.org/packages/org.fdroid.fdroid/  
**Client source:** https://gitlab.com/fdroid/fdroidclient  
**Repository tools:** https://gitlab.com/fdroid/fdroidserver  
**Metadata/build recipes:** https://gitlab.com/fdroid/fdroiddata

The official F-Droid listing describes the client as an installable catalog for browsing, installing and tracking updates for libre Android software. It declares GPL-3.0-or-later. F-Droid's official release documentation names the GitLab client repository and documents release signing. The client, repository server tools and app metadata/build recipes are separate project resources.

**EKTA relevance:** F-Droid is a useful reference for an auditable Android package catalog, signed repository indexes, APK hash verification, app metadata and reproducible-build workflows. It is not a blanket license for apps distributed through F-Droid; each app retains its own licensing and redistribution conditions.

**Source links**
- Client source: https://gitlab.com/fdroid/fdroidclient
- Server tools: https://gitlab.com/fdroid/fdroidserver
- Metadata/build recipes: https://gitlab.com/fdroid/fdroiddata
- Signing and release channels: https://f-droid.org/en/docs/Release_Channels_and_Signing_Keys/


## 6. Spck Editor

**Identity:** Spck Editor; standard, Lite and NodeJS editions are distinct variants.
**Status:** researched seed; verify exact screenshot edition/package. 
**Package ID:** `io.spck` for the standard Google Play listing.
**Official docs:** https://docs.spck.io/en/
**Documentation source:** https://github.com/spck-io/spck-docs

The official docs describe a mobile-first code editor with project preview, Git and AI features. Git support includes clone, commit, push, pull, branches, history and merge-conflict resolution. Enhanced Git plans add pull-request creation/review/merge. Spck CLI delegates larger or remote Git work to the connected computer. The public GitHub repository found is the documentation source, not verified mobile app source.

**EKTA relevance:** compare Spck with Acode for a phone-based Git workbench. Its native libgit2 local mode, PR token permissions, remote CLI and ACP agent control are useful architecture references. Assess local storage, repository-size limits and account/token handling.

**Source links**
- Getting started: https://docs.spck.io/en/editor
- Git support: https://docs.spck.io/en/git-support
- Documentation source: https://github.com/spck-io/spck-docs

## 7. Pydroid 3

**Identity:** Pydroid 3 — IDE for Python 3.
**Status:** researched seed; package identity and offline-interpreter claim are supported by the official listing.
**Package ID:** `ru.iiec.pydroid3`.
**Developer:** Lider Soft KZ.
**Official listing:** https://play.google.com/store/apps/details?id=ru.iiec.pydroid3

The listing describes an Android Python IDE with an offline interpreter, pip and a curated wheel repository, terminal, debugger, and optional C/C++/Fortran toolchain and scientific libraries. Some capabilities and libraries are premium-only or device-dependent. The listing also states that some bundled binaries are GPL/LGPL and instructs users to contact the developer for source; that does not make the complete app open source.

**EKTA relevance:** candidate for local Python scripts, data processing and small scientific workloads on Android. Benchmark native-wheel availability, interpreter compatibility, memory/storage consumption, premium boundaries and reproducibility. Treat the app as a tool to evaluate, not a source-code base to import.

**Source links**
- Google Play listing: https://play.google.com/store/apps/details?id=ru.iiec.pydroid3

## Research boundary
