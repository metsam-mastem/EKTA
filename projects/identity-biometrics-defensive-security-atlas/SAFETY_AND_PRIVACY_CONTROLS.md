# IBDSA Safety, Privacy & Defensive Controls

## Mandatory controls

1. Purpose limitation: each collection and processing job declares a specific authorized purpose.
2. Data minimization: collect the least data and retain it only as long as required.
3. Consent/legal basis: record the applicable basis and jurisdictional review before processing personal or biometric data.
4. Separation: keep identity attributes, biometric templates, behavioral assessments, and security telemetry in distinct data domains.
5. Access: least privilege, role separation, time-bounded access, MFA for privileged operators, and logged administrative actions.
6. Protection: encryption in transit and at rest, key separation, secure backups, secret management, and tested deletion.
7. Provenance: source, collector, timestamp, method, tool version, transformations, custody transfers, and integrity hashes.
8. Human oversight: no solely automated adverse decision; provide review, correction, and appeal.
9. Fairness and validity: measure errors across relevant operating conditions; do not assume equal performance.
10. Retention: define per-purpose retention and deletion schedules; no indefinite biometric retention by default.
11. Security testing: threat model spoofing, replay, injection, credential theft, insider misuse, data exfiltration, and model abuse.
12. Transparency: disclose system limits, uncertainty, intended use, and prohibited uses.

## Prohibited decision rules

- Face shape, facial landmarks, expression, skin appearance, fingerprint patterns, voice timbre, or gait MUST NOT be used to infer personality, honesty, guilt, hostility, ideology, allegiance, or intent.
- A match score MUST NOT be treated as conclusive identity evidence.
- A behavioral anomaly MUST NOT automatically label a person an infiltrator, enemy, criminal, or insider threat.
- No covert mass biometric identification or indiscriminate watchlist construction.
- No collection or processing without authority, purpose, and appropriate safeguards.

## Defensive threat triage

Use observable system evidence: authentication failures, impossible or unusual access sequences, privilege changes, endpoint events, integrity violations, network indicators, and policy deviations. Correlate signals with context and known benign explanations. Score confidence in the event evidence, not the moral character or identity of a person.

Recommended workflow: detect -> preserve evidence -> validate telemetry -> assess scope and impact -> contain with authorization -> recover -> review -> improve controls.

## Safety gate

Any proposed feature involving real-person biometrics, surveillance, consequential access decisions, or sensitive inference requires documented legal/privacy review, a misuse analysis, independent validation, and explicit owner approval before implementation.
