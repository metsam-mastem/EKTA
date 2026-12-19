# Security and Trust Model

**Document ID:** EKTA-JRP-SEC-0001  
**Version:** 0.1.0  
**Status:** PROPOSED security baseline

## Assets

- source code and repository metadata;
- local files and project artifacts;
- credentials, tokens and environment variables;
- test output and logs;
- private data included in evidence;
- verdict integrity and provenance records.

## Threats

- claim producer fabricates completion;
- probe executes malicious or destructive input;
- path traversal escapes target root;
- evidence is stale, substituted or selectively omitted;
- secrets leak through logs or reports;
- compromised adapter falsifies observations;
- duplicate evidence is misrepresented as independent corroboration;
- agent treats a verdict as authorization to mutate or publish.

## Controls

1. Read-only default; no arbitrary shell command in MVP.
2. Explicit target root and path normalization.
3. No network access in MVP.
4. Do not collect file contents by default; collect metadata and digests only for explicitly selected files.
5. Redact secrets and avoid environment-variable dumps.
6. Allowlisted probe registry; no dynamic plugin loading.
7. Separate claim author, probe operator and reviewer identities where feasible.
8. Record tool version, source revision, collection time and limitations.
9. Treat manifests, retrieved content, tool descriptions and model outputs as untrusted data.
10. Require explicit authorization for write, install, deploy, publish, merge and destructive operations.

## Trust boundaries

- User/agent claim → untrusted proposition.
- Local probe → trusted only within documented method and scope.
- External source → trust depends on provenance and rights.
- LLM synthesis → advisory, never direct verification.
- Evidence digest → integrity check, not authenticity proof.
- Verdict → scoped engineering assessment, not absolute truth or execution permission.

## Safety modes

| Mode | Capability |
|---|---|
| READ_ONLY | inspect metadata and approved content; default |
| SANDBOXED_TEST | execute predefined tests in an isolated environment; future |
| CONTROLLED_MUTATION | perform explicitly authorized corrective actions; future |
| RELEASE_GATE | block release based on policy; future |

Only READ_ONLY is in the 0.1.0 reference MVP.
