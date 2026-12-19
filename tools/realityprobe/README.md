# RealityProbe Reference MVP

Python standard-library-only, local-first, read-only reference implementation.

## Run

```bash
python -m unittest discover -s tools/realityprobe/tests -v
python tools/realityprobe/cli.py tools/realityprobe/examples/sample-claim.json --root .
```

No install is required. Python 3.10+ is recommended. The CLI does not execute arbitrary user-supplied commands or make network requests.

## Assessment request

See `examples/sample-claim.json`. Required fields: `claim_id` (local request identifier), `subject`, `statement`, `scope`, `acceptance_criteria` and `required_checks`. Each criterion must map to an allowlisted check and exact supported assertion. Current checks are `filesystem.root_exists` and `git.repository_state`.

This request envelope is not a canonical EKTA claim. Where available, `claim_ref` may reference an existing record that conforms to `schemas/claim.schema.json`.

## Observations and canonical evidence

The CLI emits run-scoped observations under `observations`. These use `RP-OBS-` identifiers and are not canonical EKTA evidence events. Durable evidence must be promoted separately through `schemas/evidence.schema.json`, with exact revision, environment, subject IDs, governed EKTA-EVT ID allocation and traceability links.

## Safety

The filesystem probe records metadata and SHA-256 digests for files under the explicitly supplied root; it does not include arbitrary file contents in the report. Traversal is capped at 5,000 entries and hashing is skipped for files larger than 32 MiB. The Git probe reads local metadata only and disables the fsmonitor hook. The tool does not write to the target. Report output is written to stdout.

## Limitations

This is an engineering reference MVP, not a production security boundary. It does not defend against all filesystem races, malicious mount arrangements, compromised Python runtime or every hostile local Git configuration. Do not run it against untrusted repositories as a substitute for sandboxing.
