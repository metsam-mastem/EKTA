# RealityProbe Reference MVP

Python standard-library-only, local-first, read-only reference implementation.

## Run

```bash
python -m unittest discover -s tools/realityprobe/tests -v
python tools/realityprobe/cli.py tools/realityprobe/examples/sample-claim.json --root .
```

No install is required. Python 3.10+ is recommended. The CLI does not execute arbitrary commands or make network requests.

## MCP adapter (optional)

Install the optional MCP runtime from the repository root:

```bash
python -m pip install -e ".[realityprobe-mcp]"
python -m tools.realityprobe.mcp_server
```

The server uses MCP stdio transport; it does not open a TCP listener. It exposes
one tool, `assess_local_claim(claim_file, target_root)`. Both paths must be
explicit. Claim files are limited to 256 KiB and symbolic-link claim/target
paths are rejected. The adapter calls the existing in-process validator and
read-only evaluator; it does not invoke a shell, perform network access, write
to the target, or promote observations into canonical EKTA evidence.

This adapter is a local integration boundary, not a sandbox. Only connect
trusted local MCP clients and do not expose its stdio process through an
untrusted bridge. The ChatGPT skill plugin does not automatically connect to
this local server; a separately configured MCP-capable host is required.

## Manifest

See `examples/sample-claim.json`. Required fields: claim_id, subject, statement, scope, acceptance_criteria and required_checks. Current checks are `filesystem.root_exists` and `git.repository_state`.

## Safety

The filesystem probe records metadata and SHA-256 digests for files under the explicitly supplied root; it does not read arbitrary file contents into the report. The Git probe reads local metadata only. The tool does not write to the target. Report output is written to stdout.

## Limitations

This is an engineering reference MVP, not a production security boundary. It does not defend against all filesystem races, malicious mount arrangements, compromised Python runtime or hostile local Git configuration. Do not run it against untrusted repositories as a substitute for sandboxing.
