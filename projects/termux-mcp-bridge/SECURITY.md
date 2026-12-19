# Security Model

## Threat boundary

The bridge grants a remote MCP client controlled access to files readable or writable by the Termux process. A bearer token is therefore equivalent to filesystem authority within the configured roots.

## Mandatory controls

- Loopback-only bind (`127.0.0.1`).
- TLS supplied by the outbound tunnel.
- High-entropy bearer token, stored outside the repository with mode 0600.
- Constant-time token comparison.
- Strict path canonicalization and allowlist enforcement.
- Symlink escape prevention.
- No arbitrary command execution.
- Text read and upload size limits.
- Explicit confirmation for deletion.
- No token, file content or private path in logs.
- Do not share the tunnel URL and token together in public channels.

## Data minimization

Expose only the directories needed for the task. Avoid granting access to application-private Android directories, credentials, SSH keys, browser profiles, authenticator data or other secrets. Use a dedicated working directory where possible.

## Residual risks

A compromised MCP client or leaked token can read and modify files inside the allowlist. Termux runs with the Android permissions granted to it; this bridge is not a sandbox against compromise of the Termux process itself. Cloudflare Quick Tunnel URLs are temporary and public-facing, so authentication must remain enabled.

## Revocation

Stop the runtime and tunnel with Ctrl+C. Rotate the token by deleting `~/.config/jaryan-termux-bridge/token` and restarting the service. Remove any client-side connector configuration containing the old token.
