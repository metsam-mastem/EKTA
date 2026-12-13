# ESNR System Architecture

## 1. Design constraints
1. The Android operating system owns VPN authorization and the TUN interface through `VpnService`.
2. Tunnel cryptography is delegated to a maintained, audited implementation (initial adapter: WireGuard); ESNR must not implement a custom VPN protocol or cryptographic primitive.
3. Control-plane state is separate from data-plane packet forwarding.
4. Secrets remain on-device or in an approved secret manager; Git contains placeholders only.
5. The client must expose degraded connectivity rather than reporting CONNECTED solely because the interface exists.

## 2. Logical components

| Component | Responsibility |
|---|---|
| Android UI | One-tap control, server choice, status and diagnostics |
| Connection Orchestrator | Lifecycle, state machine, user intent, reconnect policy |
| Android VPN Service | TUN lifecycle, foreground notification, OS integration |
| Tunnel Adapter | WireGuard backend abstraction; future adapters behind same contract |
| Endpoint Selector | Health, latency, handshake freshness, policy-based selection |
| Network Monitor | Wi-Fi/mobile transitions, validated network changes |
| Recovery Controller | Bounded retry, backoff, jitter, endpoint failover |
| Policy Engine | Split/full tunnel, DNS, IPv4/IPv6, fail-closed policy |
| Local Config Store | Encrypted configuration and non-secret preferences |
| Diagnostics | Redacted event log, counters, health snapshots |

## 3. Connection state machine

`DISCONNECTED -> PREPARING -> CONNECTING -> CONNECTED`

Failure or network change:
- CONNECTING -> RECONNECTING -> CONNECTED
- CONNECTED -> DEGRADED -> RECONNECTING -> CONNECTED
- Any state -> ERROR when retry budget is exhausted
- Any active state -> DISCONNECTED on explicit user disconnect
- Fail-closed policy may transition traffic to BLOCKED while no tunnel is healthy.

The UI must distinguish tunnel-up from verified reachability. CONNECTED requires a recent successful tunnel handshake and a bounded connectivity probe. A stale handshake moves the state to DEGRADED.

## 4. Resilience strategy
- Maintain at least two independently provisioned endpoints for failover; one endpoint cannot provide endpoint-level redundancy.
- Probe candidates before switching; do not switch on a single transient probe failure.
- Use exponential backoff with jitter and a configurable retry ceiling.
- On Android network handover, rebind/recreate transport sockets as supported by the tunnel backend, then verify handshake and reachability.
- Avoid claiming seamless migration: a change in public IP or route can invalidate transport state and cause a brief interruption.
- Preserve user intent across process recreation, but require OS permission and valid credentials before reconnecting.
- Do not silently disable lockdown or leak traffic outside the tunnel.

## 5. Android integration
- Kotlin application module with `VpnService`, foreground service notification, and explicit consent flow.
- Use Android's supported VPN service lifecycle and system VPN settings.
- Respect background execution limits and battery optimization behavior.
- Provide a diagnostic screen for permission, service, tunnel, DNS, route, and endpoint states.
- Device-specific validation is required for Android 16 / HyperOS.

## 6. Deployment topology
- Client: Android app, distributed as a signed APK/AAB only after explicit release approval.
- Endpoints: user-owned or contracted WireGuard gateways, provisioned separately.
- Optional control plane: endpoint inventory and signed configuration delivery; no private keys in API responses or repository.
- GitHub Actions: static checks, unit tests, dependency/license checks, and reproducible build metadata. CI does not deploy gateways.

## 7. Failure domains
Carrier/network outage, Android process termination, battery restrictions, endpoint failure, DNS failure, expired credentials, server overload, and provider filtering are separate failure domains. Telemetry and UI must identify the domain when possible.
