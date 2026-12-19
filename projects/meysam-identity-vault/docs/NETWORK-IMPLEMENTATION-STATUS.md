# MIV Network implementation status

## Increment delivered in this branch

- Carried forward deterministic local public-directory search and the public profile schema.
- Added pure relationship domain rules for connection requests, acceptance, decline, cancellation and removal.
- Added follow and block record constructors and mutual block filtering.
- Added professional post validation and visibility evaluation.
- Added a small IndexedDB repository with stores for profiles, connections, follows, blocks, posts and audit events.
- Added unit tests for the relationship rules.

## Important boundaries

The IndexedDB repository is a local persistence primitive, not a secure multi-user server. It does not authenticate users, enforce server-side authorization, encrypt data, synchronize devices or guarantee handle uniqueness across installations. The unique handle index is local to one database only.

The relationship functions are domain rules, not an authorization boundary. A network server must repeat all checks using authenticated server-side identity and transactional storage. Never trust a client-supplied actorId.

## Next implementation increments

1. Integrate directory and relationship tests into the project check script.
2. Build the public profile / directory / connections UI.
3. Add profile versioning, schema migrations and backup/export.
4. Implement a small authenticated API with SQLite + FTS5 and transactional unique handles.
5. Add notifications and a moderation/report workflow.
6. Evaluate GoToSocial as an opt-in ActivityPub gateway only after MIV API and moderation are stable.
7. Test on Android browser and package the companion app after PWA validation.
