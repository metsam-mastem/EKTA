# Atlas Integration Contract

A specialist atlas is eligible for registration when it has a defined identity and an accountable canonical home. Registration does not certify its content or runtime.

## Minimum manifest

Every atlas must provide:
1. Permanent ID: `EKTA-ATL-xxxxxx` (allocated through registry governance; never self-collide).
2. Name, aliases, version and lifecycle status.
3. Mission, scope, exclusions and intended audience.
4. Canonical repository and entry document.
5. UKA field crosswalk, including unresolved mappings.
6. Owned record types and ID namespaces.
7. Schema and controlled relation references.
8. Source/provenance and licensing policy.
9. Runtime interfaces and offline capability, or an explicit NOT_IMPLEMENTED state.
10. Tests, validation evidence, known limitations and next milestone.

## Required invariants

- One atlas owns each canonical record; other atlases reference it.
- Atlas IDs and record IDs are immutable.
- A path is a locator, not an identity.
- No implicit taxonomy conversion.
- No relation without resolvable endpoints and a declared relation type.
- No claim of implementation without a code or artifact location.
- No claim of validation without a test result and environment.
- Changes to a shared schema require versioning and migration notes.
- A specialist atlas can be independently versioned while remaining discoverable from AoA.

## Lifecycle

`REQUESTED → PROPOSED → DOCUMENTED → RESEARCHED → IMPLEMENTED → VALIDATED`

This is not a mandatory linear sequence: an atlas may remain documented, become blocked, or be deprecated. Each transition requires evidence. Reversals and status changes must be recorded in Git history.

## Review checklist

- [ ] ID unique and stable
- [ ] Name and scope unambiguous
- [ ] Canonical path exists
- [ ] UKA mappings explicit
- [ ] Relations resolve and have evidence
- [ ] Schema validates
- [ ] Sources and license notes present
- [ ] Runtime status accurately reported
- [ ] Tests and limitations documented
- [ ] No duplicate canonical content
