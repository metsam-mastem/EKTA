# Security Model

## Threat boundary

The bridge grants a remote MCP client controlled access to files readable or writable by the Termux process. A bearer token is therefore equivalent to filesystem authority within the configured roots.

## Mandatory controls

- Loopback-only bind (`127.0.0.1`).
- TLS supplied by the outbound tunnel.
- High-entropy bearer token, stored outside the repository with mode 0600.
- Constant-time token comparison.
- Dedicated default root: `$HOME/JARYAN-Bridge-Workspace`; the full Termux HOME is never exposed.
- Additional shared storage is disabled unless one explicit `JARYAN_SHARED_ROOT` is configured.
- Sensitive path components and credential-like filenames are denied and omitted from listings/search.
- The bearer token file must remain outside all approved roots.
- Strict path canonicalization and allowlist enforcement.
- Symlink escape prevention.
- Exact Origin allowlist for browser-originated requests; remote origins must be configured explicitly with `JARYAN_ALLOWED_ORIGINS`.
- No arbitrary command execution.
- Text read and upload size limits.
- All mutations require a 90-second, single-use approval ticket bound to the exact operation and canonical path(s).
- Approval tickets are issued only by an authenticated request carrying an exact allowlisted browser Origin; MCP clients cannot mint tickets directly.
- The ticket is consumed atomically under a process lock and cannot be replayed or reused for another operation/path.
- The legacy deletion `confirm` boolean is not authorization.
- No token, file content or private path in logs.
- Do not share the tunnel URL and token together in public channels.

## Data minimization

Expose only the directories needed for the task. Avoid granting access to application-private Android directories, credentials, SSH keys, browser profiles, authenticator data or other secrets. Use a dedicated working directory where possible.

## Residual risks

A compromised MCP client or leaked token can read files inside the allowlist. It cannot directly authorize mutations without a valid dashboard-issued ticket; a user-approved ticket is short-lived and scoped. Compromise of the dashboard origin, browser session, Termux process or local host remains within the threat model. Termux runs with the Android permissions granted to it; this bridge is not a sandbox against compromise of the Termux process itself. Cloudflare Quick Tunnel URLs are temporary and public-facing, so authentication must remain enabled.

## Revocation

Stop the runtime and tunnel with Ctrl+C. Rotate the token by deleting `~/.config/jaryan-termux-bridge/token` and restarting the service. Remove any client-side connector configuration containing the old token.
