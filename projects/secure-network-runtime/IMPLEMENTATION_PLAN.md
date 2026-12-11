# ESNR Implementation Plan

## Delivery configuration
- Runtime: hybrid; Android client + independently operated tunnel endpoints.
- Initial platform: Android 16, with compatibility testing across supported Android versions.
- Tunnel: WireGuard adapter first.
- Approval: required for provider selection, purchases, server provisioning, app installation, signing, release, and public deployment.

## Work breakdown structure

| ID | Work package | Deliverable | Acceptance evidence |
|---|---|---|---|
| ESNR-01 | Requirements and threat model | approved scope and threat model | review record |
| ESNR-02 | Android shell | Kotlin app, VPN permission and foreground service | build + device test |
| ESNR-03 | Tunnel adapter | WireGuard adapter interface and lifecycle | connect/disconnect integration tests |
| ESNR-04 | Orchestrator | deterministic state machine | unit tests for every transition |
| ESNR-05 | Endpoint selection | health/latency scoring and failover | simulated endpoint failure tests |
| ESNR-06 | Recovery | network callback, bounded retry, backoff | Wi-Fi/mobile handover test |
| ESNR-07 | Traffic policy | DNS, IPv4/IPv6, split/full tunnel, lockdown guidance | leak and route tests |
| ESNR-08 | Diagnostics | redacted status and event logs | privacy/redaction tests |
| ESNR-09 | CI and supply chain | build, tests, dependency/license scans | CI run evidence |
| ESNR-10 | Release candidate | signed APK/AAB and installation guide | user-approved device validation |

## MVP scope
1. Android app shell and VPN permission flow.
2. One WireGuard endpoint configured locally.
3. One-tap connect/disconnect with explicit state display.
4. Foreground service and process lifecycle handling.
5. Health probe, handshake freshness, and bounded reconnect.
6. Redacted diagnostics and secure local key storage.
7. No hosted control plane, subscriptions, or multi-hop in MVP.

## Acceptance tests
- AT-01: connect requires and correctly handles Android VPN consent.
- AT-02: disconnect tears down the tunnel and returns to DISCONNECTED.
- AT-03: UI never reports CONNECTED without a recent handshake and reachability check.
- AT-04: endpoint outage triggers bounded reconnect and ERROR after retry exhaustion.
- AT-05: Wi-Fi to cellular and cellular to Wi-Fi handover is detected and recovery is attempted.
- AT-06: fail-closed mode blocks non-tunnel traffic when enabled and tunnel is down.
- AT-07: IPv4 and IPv6 routing/DNS behavior is verified; no untested family is silently exposed.
- AT-08: app process recreation restores user intent without duplicating services.
- AT-09: logs and repository scans contain no secrets.
- AT-10: two-endpoint failover works when two endpoints are configured.

## Current evidence
- Repository metadata and operating contract inspected.
- Architecture and contract documents authored in this branch.
- Android build, tunnel integration, device tests, DNS leak tests, endpoint provisioning, and release are NOT RUN.
- Production readiness: NOT ESTABLISHED.

## TEIR gate
Test -> Evaluate -> Identify deviation -> Correct -> Retest -> Re-evaluate. No PASS status without recorded test output and environment details.
