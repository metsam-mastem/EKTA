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

## Research boundary

These four apps are a first technical seed set selected for relevance to EKTA's local/mobile developer environment. No claim is made that every capability is offline, that all repositories have compatible licenses, or that any app was installed and tested. Claim-level evidence is stored in `catalog/evidence.jsonl`; identity records are stored in `catalog/applications.jsonl`; repository roles are stored in `catalog/repository-resources.jsonl`.
