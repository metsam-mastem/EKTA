# OMNIMIND — Installer Execution Contract

**Document ID:** EKTA-OMNI-INSTALL-0001  
**Version:** 0.1.0  
**Status:** PROPOSED CONTRACT; NO INSTALL EXECUTION ENABLED

## 1. Product principle

The user must experience OMNIMIND as a professional installer, not as a software engineering IDE.

The visible workflow is deliberately short:

1. User asks for an outcome: "Install Office", "Set up Blender", "Prepare a Python workstation".
2. OMNIMIND checks the device and resolves the exact product/edition/platform.
3. It chooses the best available route and reports any missing prerequisite.
4. User approves the plan and any required license/activation action.
5. The installer executes, verifies and reports the result.

The user must not have to understand dependency graphs, compilers, package manifests, build systems, agents or storage tiers. Those are internal implementation details.

## 2. Route selection — prefer ready-made software

Use the first safe route that satisfies the request:

| Priority | Route | Example |
|---:|---|---|
| 1 | Verified local native installer | Cached official MSI/EXE/PKG/DEB/RPM |
| 2 | Native platform package manager | WinGet, APT, DNF, Pacman, Homebrew |
| 3 | Verified portable or container artifact | AppImage, Flatpak, OCI image |
| 4 | Reproducible source build | Pinned source + locked toolchain + tests |
| 5 | Compose existing modules | Combine already verified components |
| 6 | Generate new software | Only if no existing product meets the request |

Do not rebuild a product merely because source code is available. Do not generate a new installer if an official installer already works.

## 3. Minimal user-facing states

- READY: a verified installation route and prerequisites are available.
- NEEDS_DOWNLOAD: required payload is missing; show source, size and estimated transfer time.
- NEEDS_APPROVAL: license, administrator permission, system modification or external action requires consent.
- INSTALLING: operation is running with progress and cancellation where supported.
- VERIFYING: check installed version, launch path and required smoke tests.
- SUCCESS: verified postconditions passed.
- PARTIAL: some components succeeded but the requested outcome is incomplete.
- BLOCKED: unsupported platform, missing permission, unavailable payload or failed prerequisite.
- FAILED: execution failed; include safe recovery instructions.

Never show SUCCESS merely because a process returned exit code zero. Verify the installed product and expected postconditions.

## 4. Internal typed request contract (proposal)

A future installer task should carry:
- request_id and idempotency_key;
- product_id and exact edition/channel/language/version;
- target platform, OS build, architecture and install scope;
- source artifact ID, immutable revision and expected digest;
- license/redistribution state and user entitlement state;
- dependency closure and conflict policy;
- disk/network/time/resource budget;
- user-approved side effects;
- install route and adapter ID;
- preflight, post-install and smoke-test definitions;
- rollback or compensation plan;
- evidence references and final status.

A request without a known edition, platform or installation scope must ask for the one missing essential detail rather than silently selecting a risky option.

## 5. Adapter contract

Every platform adapter must implement the same logical operations:

1. detect(target) — inspect OS, version, architecture, privileges, available disk and existing product state.
2. resolve(request) — choose exact package and dependency closure from approved sources.
3. preflight(plan) — check permissions, compatibility, conflicts, free space and network requirements.
4. install(plan, approval) — execute through the native package manager or signed vendor installer.
5. verify(plan) — inspect installed version, package database, executable presence and smoke test.
6. recover(result) — rollback or perform documented compensation when possible.
7. report(result) — emit structured evidence and truthful status.

Adapters are platform-specific; the contract and result envelope are platform-neutral.

## 6. Trust and execution boundaries

- Acquisition and indexing must never execute a payload.
- Hash verification is mandatory; verify publisher signatures where available.
- Installation scripts and post-install hooks are untrusted until their source and behavior are reviewed.
- Use native package managers or vendor installers whenever possible.
- Run untrusted builds in disposable sandboxes with bounded CPU, RAM, disk, process count and network access.
- Do not silently elevate privileges.
- Never store credentials, activation keys or tokens in Git, manifests, logs or memory.
- Driver, kernel, firmware, bootloader and device-control operations require a separate high-risk approval and recovery workflow.
- Cancellation must not leave the package database or system in an unknown state; report any irreversible side effect.
- Repeated requests must be idempotent: if the desired version is already installed and verified, return that state instead of reinstalling.

## 7. Offline-first behavior

Each software product should have an optional deployment bundle:
- installer or package payload;
- dependency closure;
- immutable manifest and hashes;
- license and attribution records;
- platform detection rules;
- install and verification procedures;
- required redistributables;
- recovery notes.

The bundle is complete only if it can install in a clean, disconnected reference environment. A manifest plus a download URL is not an offline bundle.

## 8. Fifteen-minute target

The 15-minute target is a measured service objective for a named product and reference environment, not a universal promise.

For Office, define:
- exact Office edition, channel, language and architecture;
- supported Windows build and reference hardware;
- official deployment route and verified payload;
- local cache state and payload size;
- license/activation prerequisites;
- pre-existing Office/conflict state;
- measured time from user confirmation to a verified launchable installation.

If the payload is already cached, the target may be feasible on the reference machine. If it must be downloaded, estimate transfer time from actual bytes and measured bandwidth. Activation or sign-in may require a separate user action. Do not hide downloads, reboots or manual prompts outside the stopwatch.

Record p50, p90 and worst observed times over repeated clean-machine trials. Publish the exact test environment and package version.

## 9. Installation evidence

Every completed operation should record:
- exact request and approved plan;
- adapter and adapter version;
- source artifact and digest;
- target OS/build/architecture;
- start/end timestamps and duration;
- preflight and postflight observations;
- process exit codes and sanitized logs;
- installed package/version identifiers;
- smoke-test results;
- approval references;
- rollback/compensation state;
- final status and any user action still required.

Do not store secrets or sensitive user data in the evidence record.

## 10. Capability schema gap

The current canonical agent capability enums do not include INSTALL, CONFIGURE, REPAIR or PACKAGE. Therefore this document is a future contract only. OMNIMIND's current profile remains plan-only and cannot claim to execute installation.

A separate change must extend schemas, validators, workflow planner, permission mapping, tests and adapters together. No profile-only capability expansion is permitted.

## 11. First vertical slice

Start with two low-risk, easily reproducible cases:
- Windows: install a small open-source application using WinGet from a verified package manifest.
- Linux: install a small package through the native package manager in a disposable reference VM.

For each case, prove:
- detect → resolve → preflight → approve → install → verify → report;
- repeat invocation is idempotent;
- no privilege escalation without approval;
- failure is recorded and recovery is safe;
- offline bundle completeness is reported accurately.

Only after these pass should Office deployment be used as the 15-minute benchmark.

## 12. Acceptance

The installer contract is accepted only when:
1. All adapters implement the same typed operation/result contract.
2. Source, license, digest and target compatibility are traceable.
3. Installation is impossible without the required grant and approval.
4. A package already installed at the desired version is not needlessly reinstalled.
5. Success requires verified postconditions.
6. Failure, partial success and cancellation are explicit.
7. The two initial platform vertical slices pass in clean reference environments.
8. The Office time target is measured, not estimated from intuition.
