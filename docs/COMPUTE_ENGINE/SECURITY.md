# ECEE Security Model

## Threat model

Submitted code is untrusted. It may attempt filesystem access, network access, process spawning, resource exhaustion, credential discovery or output flooding. Python-level restrictions and `exec()` are not a security boundary.

## Enforced controls in the Docker adapter

- A new container per job, removed after execution.
- `--network=none`; no outbound network by default.
- Read-only container root and a bounded writable output mount.
- Non-root UID 10001, all Linux capabilities dropped, no-new-privileges.
- PID, memory, CPU and wall-clock limits.
- Isolated input mount, no host project or secret mounts.
- API code size, input path, input file and output inventory limits.
- Loopback-only API unless a bearer token is configured.

## Deployment requirements

1. Keep the Docker daemon on a dedicated worker host. Access to its socket is effectively host-administrator access.
2. Do not mount credentials, SSH agents, GitHub tokens, cloud metadata or host home directories into jobs.
3. Put the API behind TLS and a trusted authentication proxy when remote access is required.
4. Use per-user quotas, rate limiting, concurrency limits and an external durable queue before multi-user deployment.
5. For hostile multi-tenant workloads, use gVisor or microVM isolation in addition to container controls.
6. Pin and scan base images and dependencies; generate an SBOM and retain image digests.
7. Treat all stdout, stderr, artifacts and uploaded files as untrusted data.
8. Keep network disabled; if package installation is needed, build a reviewed image rather than enabling job egress.

## Known limitations

This initial adapter executes synchronously in the API request and uses Docker as the isolation boundary. It does not yet implement distributed scheduling, cancellation, multi-tenant identity, artifact download authorization, Jupyter sessions, GPU scheduling, or remote worker enrollment. Do not expose it as a public multi-tenant service until these controls are implemented and independently tested.

The Docker invocation maps the container process to the API worker's host UID/GID so that the dedicated output mount is writable without making it world-writable. The API refuses to launch jobs when running as host root.
