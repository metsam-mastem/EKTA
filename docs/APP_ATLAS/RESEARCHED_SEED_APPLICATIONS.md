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

## Research boundary

These two apps were selected because they appear in the captured app inventory and are directly relevant to EKTA's local/offline developer environment. No claim is made that every capability is offline, that all repositories have compatible licenses, or that the app was installed and tested. Claim-level evidence is stored in `catalog/evidence.jsonl`; identity records are stored in `catalog/applications.jsonl`.
