# JARYAN Termux Bridge

**Version:** 0.1.0  
**Status:** MVP implementation — device execution pending  
**Host:** Android / Termux, no root  
**Remote transport:** Cloudflare Quick Tunnel + bearer-token authentication  
**MCP transport:** Streamable HTTP

JARYAN Termux Bridge connects an Android device's Termux filesystem to an MCP client. EKTA hosts the source, install scripts, architecture contract and CI; the phone runs the actual service and initiates the outbound tunnel.

## Quick install

In Termux:

```bash
pkg update -y
pkg install -y git python
termux-setup-storage
git clone --branch feat/jaryan-orchestration-unification-v0.1.0 --single-branch https://github.com/metsam-mastem/EKTA.git
cd EKTA/projects/termux-mcp-bridge
bash scripts/install-termux.sh
```

Then start the bridge. Browser approvals require the exact dashboard origin to be configured before startup. For a tunnel, set `JARYAN_ALLOWED_ORIGINS` to its exact HTTPS origin:

```bash
export JARYAN_ALLOWED_ORIGINS="https://YOUR-TUNNEL-HOST"
```

For local-only access, start the bridge:

```bash
bash scripts/start.sh
```

For remote browser/MCP access, start the tunnel first in one Termux session:

```bash
bash scripts/tunnel-quick.sh
```

Copy the HTTPS hostname printed by cloudflared. In a second Termux session, configure that exact origin and start the bridge:

```bash
export JARYAN_ALLOWED_ORIGINS="https://YOUR-TUNNEL-HOST"
bash scripts/start.sh
```

The tunnel may show an origin connection error until the bridge starts. MCP endpoint is the HTTPS hostname plus `/mcp`. The bearer token is stored locally in `~/.config/jaryan-termux-bridge/token`; do not paste it into public issues, commits or chat messages. Configure the MCP client to send it as an HTTP Bearer token. The dashboard is at the same HTTPS host root; enter the token in its access field. If you change the tunnel hostname, restart the bridge with the new exact origin.

## What it provides

- Directory listing and recursive filename search.
- Read and write UTF-8 text files.
- Create directories.
- Copy and move files/directories.
- All filesystem mutations require a short-lived, single-use approval ticket issued by the trusted dashboard after an explicit confirmation.
- Responsive browser file panel with browse, search, preview, edit, create-folder, copy, move, upload, download and delete actions.
- Manual MCP approval console that issues a one-time `approval_id` bound to one operation and exact path(s), valid for 90 seconds.
- MCP tools exposed at `/mcp`.

## Filesystem scope

Default allowlist:
- Dedicated workspace: `$HOME/JARYAN-Bridge-Workspace`
- No other directory is exposed by default.

Optional shared-storage access must be enabled explicitly by setting `JARYAN_SHARED_ROOT` to one exact existing directory before starting the service. Do not point it at all of Termux HOME or the Android root filesystem. The token file must remain outside every approved root.

Credential-oriented paths (including `.ssh`, `.config`, `.gnupg`, `.aws`, `.kube`, `.env*`, private-key and token filenames) are denied and hidden from listings/search. The bridge resolves paths and rejects symlink escapes. A residual local-process TOCTOU risk remains and must be considered before exposing the service to untrusted clients.

## ChatGPT connection compatibility

The Termux service is a generic MCP server and can be used by compatible MCP clients. Current ChatGPT custom MCP server/plugin creation is documented for Business and Enterprise/Edu workspaces on ChatGPT web; the Help Center currently says custom MCP connections are not supported in ChatGPT mobile. A Free-plan Android app session therefore cannot be assumed to add this server directly. Check current account/workspace eligibility before attempting the ChatGPT plugin setup. Codex/local MCP clients are a separate route and support bearer-token Streamable HTTP connections.

## Remote connection and limitations

Cloudflare Quick Tunnel creates an ephemeral HTTPS address. It is suitable for initial connection tests, not a stable production hostname. The bearer token remains mandatory at the bridge. For a stable endpoint, configure a named Cloudflare Tunnel and an Access policy; never remove bridge authentication.

The phone must remain powered, online and running both Termux processes. Android battery management can suspend background work. This bridge cannot wake a powered-off phone or bypass Android permissions.

A GitHub repository cannot itself start a process on your phone. The device-side install/start command is the execution boundary. GitHub Actions validates source changes; it is not the phone's runtime.

The browser panel is a separate responsive web interface. A GitHub repository or generic MCP connector cannot force ChatGPT to open an embedded interactive popup. Native in-chat UI requires a ChatGPT-compatible MCP Apps/Apps SDK registration and client support; it is a separate integration milestone.

## Security

- Keep the token private; the installer creates it with restrictive permissions.
- The HTTP service binds to `127.0.0.1`; cloudflared creates the outbound tunnel.
- All API and MCP requests require `Authorization: Bearer <token>`.
- Dashboard token is held in page memory, not persisted in localStorage.
- Every mutation (write, mkdir, copy, move, upload and delete) requires a 90-second, single-use approval ticket bound to the exact operation and path.
- Tickets are issued only through the authenticated dashboard origin. The legacy `confirm=true` flag is not an authorization mechanism.
- No shell-command tool is exposed.
- Use only a trusted tunnel provider and review the code before installing.

## Status

| Gate | State |
|---|---|
| Source and architecture committed to feature branch | IMPLEMENTED |
| Unit tests authored | IMPLEMENTED |
| CI execution | PENDING |
| Termux installation on target phone | NOT RUN |
| Live tunnel | NOT RUN |
| MCP client connection | NOT RUN |
| Real filesystem operation from ChatGPT | NOT RUN |
| Native in-chat popup | NOT IMPLEMENTED |

See [ARCHITECTURE.md](ARCHITECTURE.md), [SECURITY.md](SECURITY.md) and [USER_SETUP_FA.md](USER_SETUP_FA.md).
