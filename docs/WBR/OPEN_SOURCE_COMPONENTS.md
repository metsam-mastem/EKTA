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

## Free hosted infrastructure (not offline dependencies)

These services can supplement WBR, but none replaces a local execution worker:

| Service | Free capability observed | Suitable WBR role | Limitation |
|---|---|---|---|
| Hugging Face Spaces | Static Spaces are free; eligible personal free accounts can host up to two Gradio ZeroGPU Spaces | Public demo UI, documentation viewer, limited GPU demo | Not a general-purpose always-on build worker; compute Space eligibility and hardware rules differ |
| GitHub Actions | Standard hosted runners are free for public repositories; GitHub Free private accounts include $12/month of compute usage | CI validation, lint, test and release packaging | Private compute/storage limits and billing apply; not a persistent runner |
| Cloudflare Workers | Free tier: 100,000 requests/day, 10 ms CPU/request, 128 MB memory | Thin API gateway, webhook intake, task routing and status proxy | Not suitable for compiling projects, running containers or long-lived jobs |
| Oracle Cloud Always Free | Up to 2 Ampere A1 OCPUs and 12 GB RAM equivalent, plus eligible block storage in the home region | Optional low-cost online control plane or small worker | Capacity is not guaranteed; idle instances may be reclaimed; architecture is ARM |

### Recommended allocation

- **Offline:** local computer/phone + local model + local WBR; no hosted service required.
- **Hybrid:** local WBR worker and artifact store; use public GitHub Actions for repository CI and Cloudflare Workers only for lightweight ingress if needed.
- **Online:** attempt Oracle Always Free only as a non-guaranteed experiment; otherwise use the least expensive VPS after network and performance tests.
- **Demo:** Hugging Face Static Space for documentation/UI, not as the production executor.

A free tier is a quota, not a service-level guarantee. Verify current eligibility, region capacity, account requirements, inactivity reclamation, outbound networking and acceptable-use terms before depending on it.

## Hosted service source register

- Hugging Face Spaces: https://huggingface.co/docs/hub/spaces-overview
- GitHub Actions billing: https://docs.github.com/en/billing/concepts/product-billing/github-actions
- GitHub Free plan: https://docs.github.com/en/get-started/learning-about-github/githubs-plans
- Cloudflare Workers limits: https://developers.cloudflare.com/workers/platform/limits/
- Oracle Always Free: https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm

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
