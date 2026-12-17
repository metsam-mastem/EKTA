# EMEW Build, Provisioning and CI/CD Pipeline

**Document ID:** EMEW-BUILD-PIPELINE-001  
**Status:** IMPLEMENTATION BASELINE — SECURITY REMEDIATION IN PROGRESS

## 1. Execution order

1. Source checkout and toolchain provisioning.
2. Gradle Wrapper and distribution integrity verification.
3. JAF project manifest and Android SDK contract validation.
4. Regenerate dependency locks and SHA-256 verification metadata during controlled bootstrap.
5. Compile and run lint/JVM tests; repeat under strict dependency verification.
6. Scan all dependency records with OSV-Scanner, including uncalled build-time dependencies.
7. Generate SPDX 2.3 SBOM and license inventory.
8. Run the zero-finding security gate.
9. Run Android Emulator instrumentation tests.
10. Commit regenerated dependency metadata to the same-repository feature PR.
11. Package a debug APK only through explicit manual dispatch after required gates pass.

Ordinary PR validation does not publish an APK. Emulator test APKs are temporary CI fixtures, not release deliverables.

## 2. Pinned toolchain

- Java 17 / Temurin.
- Gradle Wrapper 9.9.4; distribution SHA-256: `b2e9488498a2495d12f499d55c9a16fc48b1961ef051d384e13276e333de9f9b`.
- Gradle Wrapper JAR SHA-256: `621008afc4f5d59357fcf06ffa644dd5aade5e091bdc363742710445f73cdaf8`.
- Android SDK platform 36.1 and Build Tools 36.0.0.
- Android Gradle Plugin 9.5.3.
- Kotlin Compose plugin 2.5.0.
- Compose BOM 2026.12.00.
- GitHub Actions pinned to full commit SHAs.
- Gradle basic cache provider.

## 3. Dependency and security controls

- Gradle dependency locking is strict across project configurations.
- `app/gradle.lockfile` pins resolved module versions.
- `gradle/verification-metadata.xml` pins SHA-256 for downloaded artifacts and metadata.
- Bootstrap runs lint/test tasks with `--write-locks --write-verification-metadata sha256`; a second pass runs with strict verification.
- OSV-Scanner uses `--all-vulns`; a separate Python gate fails on any unique vulnerability in the JSON report, including uncalled dependencies.
- OSV output, gate summary, SPDX SBOM and license inventory are retained as CI artifacts.
- Vulnerable transitive build-tool lines are constrained to patched Guava 33.7.2-jre, Bouncy Castle 1.87 and Kotlin 2.5.0; CI regenerates the lockfile and checksum metadata, then verifies the exact resolved graph.
- License inventory is evidence for review, not legal approval or an automatic allowlist.
- GitHub Dependency Review is not used because GitHub Dependency Graph is disabled for this repository; OSV scanning is the active vulnerability source.
- Dependency verification metadata is trust-on-first-use until upstream checksums/signatures are independently reviewed; see `DEPENDENCY_VERIFICATION_REVIEW.md`.

## 4. CI jobs

| Job | Purpose | Gate |
|---|---|---|
| preflight | Toolchain, wrapper, dependency bootstrap, lint, JVM tests, OSV, SBOM, license inventory | Required |
| emulator | Compose instrumentation on API 36 x86_64 emulator | Required before APK |
| metadata commit | Commit regenerated lock/verification files to same-repository feature PR | After preflight/emulator |
| package-debug | Debug APK, checksum, SBOM and security evidence | Manual dispatch only |
| provenance | Attest APK build provenance and SBOM | Package job only |

A weekly scheduled run rechecks the dependency graph against the current OSV database.

## 5. Workflow security

- Default token permission is `contents: read`.
- The metadata commit job is restricted to the same-repository EMEW feature PR and receives `contents: write` only for that job.
- Checkout does not persist Git credentials in validation jobs.
- No release signing secrets are read in PR validation.
- Obsolete in-flight runs are cancelled.
- Debug APK packaging is manually gated; release publication is not configured.

## 6. Release boundary

Debug APK packaging is not a production release. Production release requires a separate release build type, protected signing secrets, device/API compatibility matrix, signed provenance, SBOM/NOTICE bundle and explicit publication approval.

## 7. Evidence

The first full OSV report identified vulnerable build-tool dependencies, including Bouncy Castle, Guava and Kotlin Gradle Plugin artifacts. The initial scanner process returned success because some findings were marked uncalled; the new zero-finding report gate blocks on every finding.
