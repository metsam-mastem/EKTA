# EKTA Audit Register

Current repository-wide audit package (2026-12-20):

1. [Repository intelligence audit](EKTA_REPOSITORY_INTELLIGENCE_AUDIT_2026-12-20.md) — evidence boundary, inventory axes, preliminary findings and acceptance gates.
2. [Execution plan](EKTA_REPOSITORY_AUDIT_EXECUTION_PLAN_2026-12-20.md) — parallel workstreams, dependencies, priority and completion rules.
3. [Integration and dependency register](EKTA_INTEGRATION_AND_DEPENDENCY_REGISTER_2026-12-20.md) — subsystem families, integration goals and weakly useful standalone fragments.
4. [Byte-level audit method](EKTA_BYTE_LEVEL_AUDIT_METHOD_2026-12-20.md) — exact tracked-blob hashing and scope limits.
5. [Byte census tool](../../tools/audit_repository_bytes.py) — reproducible SHA-256 manifest and exact duplicate detection.
6. [Byte census workflow](../../.github/workflows/ekta-byte-audit.yml) — exact-revision CI artifact generation.

## Evidence status

- Documentation package: committed on audit branch; PR #354 open.
- Byte-level census: implementation added; exact-head CI evidence pending.
- Semantic duplicate and conflict review: NOT RUN.
- Full canonical ID/reference scan: NOT RUN.
- Full PR/branch reconciliation: NOT RUN.
- Recovery/backup drill: NOT RUN.
- Merge: NOT DONE; requires review and green required checks.

Update this index only with exact commit and evidence references. Do not mark pending items complete from plans alone.
