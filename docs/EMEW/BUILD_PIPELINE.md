# EMEW Build, Provisioning and CI/CD Pipeline

**Document ID:** EMEW-BUILD-PIPELINE-001  
**Status:** IMPLEMENTATION BASELINE — VALIDATION IN PROGRESS

## 1. Execution order

The pipeline enforces this order:

1. Source checkout and action/toolchain provisioning.
2. Gradle Wrapper and distribution integrity verification.
3. JAF project manifest and Android SDK contract validation.
4. Dependency resolution, lock generation and SHA-256 verification metadata generation.
5. Android Lint and JVM unit tests.
6. Instrumented tests on an Android Emulator.
7. Debug APK packaging only through an explicit `workflow_dispatch` input after steps 1–6 pass.

Pull-request and push validation does not publish a user-installable APK. Emulator instrumentation may create temporary test APKs for installation inside the CI runner; these are test fixtures, not release deliverables.

## 2. Toolchain integrity

- Java 17 / Temurin.
- Gradle Wrapper 9.6.0.
- Official Gradle binary distribution SHA-256 is pinned in `gradle-wrapper.properties`.
- Gradle Wrapper JAR SHA-256 is checked against the official Gradle release checksum.
- Android SDK platform 37.1 and Build Tools 37.0.0.
- Android Gradle Plugin 9.5.0.
- Kotlin Compose plugin 2.4.10.
- All GitHub Actions are pinned to full commit SHAs; comments retain upstream release tags.
- Gradle cache provider is set to `basic` to keep CI caching on the open-source GitHub Actions cache path.

## 3. Dependency controls

- Gradle dependency locking is enabled across configurations and uses strict lock mode.
- The reviewed `app/gradle.lockfile` is committed and Gradle strict lock mode is enabled across configurations.
- The committed `gradle/verification-metadata.xml` pins SHA-256 checksums for resolved artifacts and metadata.
- CI resolves the dependency graph in verification mode; lockfile drift or checksum mismatch fails the preflight gate.
- The generated lock and verification files are also included in the provisioning evidence artifact for audit.
- OSV-Scanner checks the resolved Gradle lockfile and verification metadata against OSV advisories.
- OSV-Scanner emits an SPDX 2.3 SBOM and a license inventory.
- GitHub Dependency Review Action is not used because GitHub's Dependency Graph is currently disabled for this repository; its API explicitly rejected the run. The OSV CLI scan is the active vulnerability gate; GitHub's dependency graph can be enabled later by a repository administrator.

## 4. CI jobs

| Job | Purpose | Gate |
|---|---|---|
| dependency-review | Review dependency and license changes | Pull requests |
| preflight | Provision toolchains, verify checksums, validate manifest, resolve dependencies, lint and JVM tests | Required before emulator/package |
| emulator | Run Compose instrumentation tests on API 36 x86_64 emulator | Required before package |
| package-debug | Produce debug APK and SHA-256 manifest | Manual dispatch only; opt-in boolean |

## 5. Permissions and workflow security

- Default token permission is `contents: read`.
- Dependency review receives `pull-requests: read`.
- Checkout does not persist Git credentials.
- No repository secrets are read in PR validation.
- No workflow job modifies repository contents.
- Concurrency cancels obsolete in-flight branch validations.
- Actions use immutable full-length commit references rather than movable tags.

## 6. Build performance

- Gradle configuration cache is enabled in fail-on-problem mode.
- Gradle build cache and parallel execution are enabled.
- GitHub Actions uses the Gradle basic cache provider.
- Worker count and JVM heap are bounded for predictable CI resource use.

## 7. Release boundary

Debug APK packaging is not a release. It is unsigned or debug-signed by Android tooling and is intended only for controlled testing. Production release requires:
- a separate release build type and signing configuration;
- secrets stored in GitHub Actions environment secrets, never in the repository;
- signing and artifact provenance validation;
- SBOM and license/NOTICE bundle;
- device/API compatibility matrix;
- explicit approval before publication.

## 8. Verification evidence

The initial Gradle build passed on GitHub Actions at commit `eb7a1cc9ffc97e7696a5ba87f5de165f18b1e0f0`. It compiled Kotlin, ran JVM unit tests and compiled the Android instrumentation-test APK. It did not execute instrumentation tests on an emulator. This pipeline adds that missing execution gate.
