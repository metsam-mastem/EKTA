# EKTA Secure Network Runtime (ESNR)

**Version:** 0.1.0  
**Status:** PROPOSED / architecture baseline  
**Target:** Android-first, hybrid runtime  
**Repository:** EKTA

## Purpose
Provide a user-controlled secure network tunnel with a one-tap connect/disconnect interface, provider-neutral configuration, automatic recovery, endpoint health checks, and optional fail-closed traffic protection.

ESNR is a client/runtime project, not a VPN service provider. GitHub stores source code and non-secret configuration templates; it does not provide VPN egress servers, bandwidth, credentials, or network availability.

## Product behavior
- One primary Connect / Disconnect control.
- Explicit states: DISCONNECTED, PREPARING, CONNECTING, CONNECTED, DEGRADED, RECONNECTING, BLOCKED, ERROR.
- Android `VpnService` integration and OS-managed VPN permission.
- WireGuard as the preferred first tunnel adapter; adapter interface permits future providers.
- Endpoint selection based on recent handshake, reachability, latency, and configured policy.
- Network-change detection and bounded reconnect with exponential backoff and jitter.
- Optional Android Always-on VPN / lockdown guidance; fail-closed behavior must be explicitly enabled by the user.
- Local diagnostics without collecting browsing content.

## Non-goals
- Guaranteeing zero packet loss or uninterrupted sessions across carrier/IP changes.
- Supplying free VPN servers or circumventing a provider's access controls.
- Storing private keys, access tokens, or provider credentials in Git.
- Replacing Android's VPN permission or system security model.

## Architecture documents
- [System architecture](ARCHITECTURE.md)
- [API and state contract](API_CONTRACT.md)
- [Security model](SECURITY_MODEL.md)
- [Implementation plan and acceptance tests](IMPLEMENTATION_PLAN.md)
- [Configuration example](config.example.yaml)

## Current delivery boundary
This initial change establishes the architecture and implementation contracts only. It does not contain a signed Android application, a deployed VPN gateway, provider credentials, or a verified live tunnel. Those require a device build, an independently operated endpoint/provider, and user-authorized runtime testing.
