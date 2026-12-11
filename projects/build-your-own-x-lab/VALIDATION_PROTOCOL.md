# Build Your Own X Lab — Validation Protocol

**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Validation dimensions

Each resource must be assessed independently across these dimensions:

| Dimension | Minimum evidence | Allowed result |
|---|---|---|
| Identity | Canonical URL and source owner/title | PASS / FAIL / UNKNOWN |
| Freshness | Last commit/release/update timestamp | PASS / FAIL / NOT RUN / UNKNOWN |
| Link health | HTTP response, redirect chain, final URL, content type | PASS / FAIL / BLOCKED / NOT RUN |
| License | Exact license file/terms and scope | PASS / FAIL / UNKNOWN / BLOCKED |
| Provenance | Author, upstream version/commit, retrieval date | PASS / FAIL / UNKNOWN |
| Prerequisites | Declared and independently inferred dependencies | PASS / FAIL / UNKNOWN |
| Hardware fit | Runtime, CPU architecture, RAM, storage, GPU, network | PASS / FAIL / NOT RUN / UNKNOWN |
| Reproducibility | Pinned environment and documented setup | PASS / FAIL / NOT RUN / BLOCKED |
| Test quality | Tests exist, run, and match claimed behavior | PASS / FAIL / NOT RUN |
| Commercial reuse | Rights and third-party dependency review | PASS / FAIL / BLOCKED / UNKNOWN |

## 2. Evidence record contract

Every validation run must record:

- Stable `run_id`.
- Resource `source_id` and exact upstream revision/version.
- Check identifier and version.
- Execution timestamp in UTC.
- Environment: OS, architecture, runtime/toolchain, resource limits.
- Exact command or procedure.
- Exit status and result.
- Relevant logs, artifact hashes, and output references.
- Reviewer or automation identity.
- Limitations and deviations.

## 3. Link checks

A future link checker should:
1. Resolve the canonical URL without rewriting it.
2. Record response status and redirect chain.
3. Check content type and final host.
4. Detect common access restrictions, rate limits, bot blocks, and authentication walls.
5. Avoid treating 403, 429, or network timeout as proof that a resource is deleted.
6. Store check timestamp and expire results after a defined freshness window.
7. Never follow untrusted redirect destinations into local/private network ranges.

## 4. License checks

- Inspect the repository's license file and relevant directory-level notices.
- Distinguish source code, documentation, images, datasets, model weights, and trademarks.
- Record SPDX identifier only when the exact license is confirmed.
- Record exceptions, attribution, share-alike, non-commercial, patent, and notice requirements.
- Treat absent, ambiguous, or conflicting terms as `UNKNOWN` or `BLOCKED`.
- Never infer that a link listed in a CC0-licensed index is itself CC0.

## 5. Hardware-fit profile

At minimum record:
- CPU architecture and instruction-set assumptions.
- Minimum and observed RAM.
- Storage requirement and dataset size.
- GPU/accelerator requirement and optional acceleration.
- OS and runtime versions.
- Network requirement and whether offline mode works.
- Build time, run time, and peak resource use where measured.

Do not label a tutorial "phone compatible" or "low-resource" from prose alone. Require a reproducible test on a matching device or a clearly scoped resource estimate.

## 6. Execution safety

- Ingestion is read-only.
- No arbitrary install/build/run action is automatic.
- Use a disposable, isolated environment for untrusted code.
- Apply CPU, memory, storage, process, and network limits.
- Disable access to secrets and personal files.
- Require explicit approval before network access, package installation, paid API use, or device-side execution.
- Preserve logs and exact revisions for every run.

## 7. TEIR evaluation cycle

`TEST → EVALUATE → IDENTIFY DEVIATION → CORRECT → RETEST → RE-EVALUATE`

A successful link check does not imply a successful build. A successful build does not imply correct behavior. A passing tutorial exercise does not imply production readiness.

## 8. Release gates

- **Catalog release:** schema and uniqueness checks pass; all records have stable IDs and canonical URLs.
- **Audit release:** every required dimension has a result or explicit UNKNOWN/NOT RUN/BLOCKED.
- **Learning-path release:** prerequisite graph is acyclic or cycles are explicitly modelled; objectives and acceptance criteria exist.
- **Execution release:** isolated runner, resource limits, logs, and reproducible test evidence exist.
- **Productization release:** customer problem, legal rights, security, cost, support, and validation evidence are reviewed.

## 9. Current evidence boundary

For the initial 2026-11-13 upstream snapshot:
- README extraction and static structural inspection: completed.
- Category count reconciliation: recorded in the inventory.
- Selected external repository metadata/README inspection: completed.
- Full link health sweep: NOT RUN.
- External tutorial code execution: NOT RUN.
- Device-specific hardware tests: NOT RUN.
- Legal review: NOT RUN.
