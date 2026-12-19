# EMEW External Artifact Intake Checklist

Use this checklist for every source repository, package, compiler, SDK, runtime, font, model, dataset or documentation bundle before import.

## Discovery
- [ ] Official upstream project identity confirmed.
- [ ] Repository and official documentation URLs recorded.
- [ ] Exact component selected; unrelated monorepo content excluded.
- [ ] Latest release and maintenance state checked.
- [ ] Android API and ARM64 support evidenced.

## Rights
- [ ] Code license inspected at the pinned revision.
- [ ] Documentation license inspected separately.
- [ ] Fonts, icons, models, datasets and media terms inspected separately.
- [ ] Nested licenses, notices, submodules and generated assets enumerated.
- [ ] Commercial use, redistribution, modification and attribution requirements recorded.
- [ ] Copyleft, source-availability and field-of-use obligations reviewed.
- [ ] Unclear terms remain BLOCKED from redistribution.

## Integrity and security
- [ ] Immutable tag or commit pinned.
- [ ] Asset filename, size and media type recorded.
- [ ] SHA-256 verified.
- [ ] Upstream signature/checksum checked where available.
- [ ] Archive path traversal, symlinks, executable payloads and secrets inspected.
- [ ] Dependency closure and known advisories recorded.
- [ ] Install scripts are not executed during intake.

## Integration
- [ ] Acquisition mode approved.
- [ ] Storage destination approved.
- [ ] Android API/ABI compatibility validated.
- [ ] Runtime resource budget measured.
- [ ] SBOM and attribution records generated.
- [ ] Tests pass on the target environment.
- [ ] Offline test performed if offline-ready is claimed.
- [ ] Rollback and update path documented.

## State
Allowed states: DISCOVERED, REVIEW_REQUIRED, BLOCKED, ACQUIRED, HASH_VERIFIED, SECURITY_REVIEWED, TESTED, INTEGRATED. Never infer a later state from an earlier one.
