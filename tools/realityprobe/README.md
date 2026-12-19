# RealityProbe Reference MVP

Python standard-library-only, local-first, read-only reference implementation.

## Run

```bash
python -m unittest discover -s tools/realityprobe/tests -v
python tools/realityprobe/cli.py tools/realityprobe/examples/sample-claim.json --root .
```

No install is required. Python 3.10+ is recommended. The CLI does not execute arbitrary commands or make network requests.

## Manifest

See `examples/sample-claim.json`. Required fields: claim_id, subject, statement, scope, acceptance_criteria and required_checks. Current checks are `filesystem.root_exists` and `git.repository_state`.

## Safety

The filesystem probe records metadata and SHA-256 digests for files under the explicitly supplied root; it does not read arbitrary file contents into the report. The Git probe reads local metadata only. The tool does not write to the target. Report output is written to stdout.

## Limitations

This is an engineering reference MVP, not a production security boundary. It does not defend against all filesystem races, malicious mount arrangements, compromised Python runtime or hostile local Git configuration. Do not run it against untrusted repositories as a substitute for sandboxing.
