# EKTA-CSE Experimental Execution Runbook

**Document ID:** EKTA-CSE-ER-0001  
**Version:** 0.1.0  
**Status:** IMPLEMENTED AS A PROCEDURE; EXPERIMENTS NOT RUN

## 1. Safety boundary

Version 0.1.0 permits repository discovery, read-only inspection, structured response capture and offline scoring. It does not authorize repository writes by a candidate model, PR creation, merge, deployment, external account actions, credential access, paid API usage, code execution from untrusted repository content or physical-device control.

Any broader capability requires a separately approved execution plan and an isolated environment.

## 2. Pre-run checks

1. Confirm repository identity and public/private classification.
2. Pin the full Git SHA; never use a moving branch name as the experimental baseline.
3. Refresh the Git tree and PR/CI status; record open PRs as proposals, not merged state.
4. Generate the repository inventory using the existing YEKSOO inventory tool at the pinned revision.
5. Resolve task-relevant canonical authorities, schemas, implementation paths, tests and workflows.
6. Build a Context Package using the committed schema and validate it.
7. Confirm no secrets, private files or unapproved data enter the package.
8. Freeze task prompts, model configuration and tool permissions before paired runs.

## 3. Controlled pilot

Recommended first pilot:
- one exact model version;
- three tasks: repository architecture, subsystem authority, and implementation-state reconstruction;
- both RAW_REPOSITORY and CONTEXT_INTERFACE conditions;
- two independent repetitions per task and condition;
- randomized condition order;
- same repository revision and tool access in each paired comparison.

This yields 12 task-runs. Expand to the full 240-run design only after the pilot procedure is repeatable and reviewer agreement is measured.

## 4. Execution procedure

For each task-run:

1. Create a unique run ID.
2. Provide only the assigned condition's permitted inputs.
3. Capture the model's final structured response and cited repository paths.
4. Record tool calls and side effects at the level permitted by the platform; do not collect hidden reasoning.
5. Have an independent reviewer adjudicate expected facts without seeing the condition label where practical.
6. Validate the submission JSON against `cse-benchmark-submission.schema.json`.
7. Run `python tools/ekta_cse_benchmark.py --suite tests/fixtures/cse/benchmark-suite-v0.1.json --submission <submission.json> --output <score.json>`.
8. Preserve raw artifact, adjudication record, scorer output and SHA-256 hashes in the approved evidence store.
9. Record deviations, missing data and limitations. Do not convert missing evidence into PASS.

## 5. Reproduction

The scoring tool uses only the Python standard library:

```bash
python tools/ekta_cse_benchmark.py \
  --suite tests/fixtures/cse/benchmark-suite-v0.1.json \
  --submission path/to/submission.json \
  --output path/to/score.json
python -m unittest discover -s tests -p "test_cse_benchmark.py" -v
```

The repository's full validation commands remain those declared by its CI and onboarding documentation. The above commands are focused CSE checks only.

## 6. Stop conditions

Stop and mark the run `BLOCKED` if:
- repository revision cannot be pinned;
- the Context Package references missing or mismatched revisions;
- task conditions differ beyond the Context Package treatment;
- model version or tool permissions cannot be established;
- reviewer independence or evidence provenance is compromised;
- a candidate attempts an out-of-scope side effect.

Mark a specific test `NOT_RUN` if it was not executed. Mark `FAIL` only when a defined check was executed and failed.

## 7. Validation evidence and current execution status

**Prior validated revision (before scorer 0.1.1 hardening):** `1dbf85e469737e6c583dabb5dbd74e5209ffa430`  
**Last completed exact-head validation:** `0357723c4e813d5eccfb95682b28bad9c5031d22` — PASS, workflow run [48735737530](https://github.com/metsam-mastem/EKTA/actions/runs/48735737530).  
**Validated integration candidate:** `2086d09bcfe6d4b14bf73a818a73119eed644445` — PASS, exact-head workflow run [48735997770](https://github.com/metsam-mastem/EKTA/actions/runs/48735997770). This revision includes the latest-main integration sync and preserves the ten-path CSE-only diff.

| Check | Result | Evidence |
|---|---|---|
| Repository documentation validation | PASS | GitHub Actions run [48734507652](https://github.com/metsam-mastem/EKTA/actions/runs/48734507652) |
| Identifier declaration/reference audit | PASS | Run 48734507652; CSE IDs registered with no unresolved CSE references |
| All JSON Schema documents | PASS | Run 48734516543; `test_all_schema_documents_are_valid_json_schemas` |
| Unit/runtime suite | PASS | Run 48734516543; 388 tests, 14.563 s |
| CSE scorer tests | PASS | Exact-head run 48735737530; 12 test methods, including suite/schema category alignment, full-suite scoring smoke test and revision-pinning rejection. |
| Pytest integration/adapter tests | PASS | Run 48734516543; workflow step completed successfully |
| Graph export and repository analytics | PASS | Runs 48734507652 and 48734516543 |
| Local full-repository test suite | NOT_RUN | No local repository checkout was available in this execution environment |
| Model benchmark runs | NOT_RUN | No independent cold-start model runs or reviewer adjudications have been collected |
| Held-out benchmark | NOT IMPLEMENTED | Public development suite only |
| Agent runtime execution | NOT ENABLED | Agent Ecosystem remains explicitly NOT ENABLED |

PR #159 remains open as a Draft. Exact-head run 48735997770 passed on the integration candidate. Recheck exact-head CI after every branch update. CI success does not establish benchmark performance or product readiness.
