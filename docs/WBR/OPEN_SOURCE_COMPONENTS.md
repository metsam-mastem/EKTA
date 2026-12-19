# WBR Open-Source Component Evaluation

**Status:** Research shortlist; exact version, license and security review required before adoption.

| Function | Candidate | Proposed use | Cost model / caution |
|---|---|---|---|
| Workflow orchestration | Existing EKTA Plugin Orchestration | Canonical DAG, capability and approval authority | Reuse first; avoid second scheduler |
| Coding-agent delivery | Tencent LoopForge | Study repeatable agent/script/human-gate workflows | MIT stated upstream; Docker socket deployment needs trust-boundary review |
| Agent sandbox API | OpenSandbox | Isolated command/file/browser execution adapter | Self-hosted; verify platform support and license at pinned revision |
| Local coding agent | Mira | Optional local executor/model harness | Alpha status; audit license and sandbox backend per OS |
| Multi-agent runtime | Open Multi-Agent (OMA) | Optional agent DAG and auditable run records | Evaluate as alternative, not parallel mandatory dependency |
| Local inference | Ollama | Local model management and API | Model weights have separate licenses and hardware costs |
| Local inference | llama.cpp | CPU/GPU quantized inference and server mode | Build/toolchain compatibility and model license review |
| Container runtime | Podman | Rootless OCI execution | Linux kernel/security configuration still matters |
| Image build | BuildKit / Buildah | Reproducible image build and export | Pin versions and base image digests |
| Git hosting | Forgejo | Self-hosted Git and Actions runner coordination | Runner registration and secret scopes need review |
| CI | GitHub Actions / Forgejo Actions | Test, package and release workflows | Hosted minutes/runner hardware may be metered; self-hosting shifts cost to hardware |
| Monitoring | Uptime Kuma | Endpoint and worker health | Not a substitute for traces or audit evidence |
| Automation | n8n Community Edition | Optional integration triggers | Do not make it the core job scheduler |

## Free implementation strategy

1. Use Python/FastAPI and existing EKTA schemas/runtime.
2. Keep the first job ledger in SQLite and artifacts on the local filesystem.
3. Use deterministic file generation and tests before enabling command execution.
4. Reuse Plugin Orchestration for DAG and policy decisions.
5. Add Podman rootless or OpenSandbox only after the threat model and worker API are accepted.
6. Use local Ollama/llama.cpp for offline inference; use an OpenAI-compatible adapter for cloud providers in hybrid/online profiles.
7. Use Forgejo or GitHub Actions for CI; keep the local runner available for disconnected operation.

## Source register

- LoopForge: https://github.com/Tencent/LoopForge
- OpenSandbox: https://github.com/opensandbox-group/OpenSandbox
- Mira: https://github.com/runmira/mira
- Open Multi-Agent: https://github.com/open-multi-agent/open-multi-agent
- Ollama: https://github.com/ollama/ollama
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Podman: https://github.com/containers/podman
- BuildKit: https://github.com/moby/buildkit
- Buildah: https://github.com/containers/buildah
- Forgejo: https://forgejo.org/

Research notes are not a blanket approval to bundle, redistribute or commercially resell these projects. Re-check each upstream license, dependency tree, release integrity, supported platforms and trademarks at the exact version selected.
