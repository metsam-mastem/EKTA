# UEIL Deployment Topologies

## Profiles

### P0 — Single-device portable lab
One existing laptop/workstation or capable SBC; local Git, local runtime, lightweight index and installed toolchains. USB/serial access only through explicit adapters. No remote listeners by default. Offline coverage is limited to installed dependencies and cached sources/models.

### P1 — Personal LAN lab
Workstation plus edge/instrument nodes. Private LAN, local service discovery, authenticated APIs and shared artifact storage. Local inference and optional internet. Manual approval for device and machine operations.

### P2 — Distributed multi-node lab
Compute/GPU nodes, storage node, engineering workstation and edge nodes. Workload queue, node inventory, resource telemetry and signed job manifests. Private overlay, data locality and node-placement policy. Separate user, management, compute and device zones.

### P3 — Hybrid cloud lab
Local control and canonical project authority remain local. Remote workers receive only minimized, explicitly selected inputs. Egress, residency, retention, cost ceiling and provider identity are recorded. Credentials are held by a secret manager, never in Git or agent context. Billable dispatch requires approval.

### P4 — Air-gapped / restricted lab
Offline package mirror and verified software/model bundles. Signed transfer media and hash verification. No assumed external license activation or telemetry. Documented patch, vulnerability and recovery process.

## Network zones

| Zone | Examples | Trust boundary |
|---|---|---|
| User | Desktop, phone, web UI | Authenticated endpoints |
| Management | Control APIs, identity, monitoring | Restricted administrative plane |
| Compute | CPU/GPU workstations and workers | Workload-isolated |
| Device | Instruments, embedded boards, robots | Strongly restricted; no direct internet |
| Storage | NAS, artifact store, backup | Least privilege |
| External | Internet, SaaS, cloud worker | Untrusted |

A flat LAN is acceptable only for an isolated prototype without hazardous device control. More capable deployments should segment management, compute, storage and device access.

## Connectivity

Same host: Unix socket or loopback HTTP. LAN: TLS-protected APIs with device identity and user authorization. Instruments: USB, serial, documented Ethernet API, SCPI or vendor SDK as supported by exact model. Edge messaging: MQTT over authenticated TLS. Remote nodes: WireGuard or reviewed private overlay; no public port-forwarding by default. REST/gRPC for request-response, WebSocket for live UI and event messaging for telemetry. MCP is a tool interface, not a security boundary.

## Data placement and recovery

Canonical source and design decisions remain in Git. Large datasets use content-addressed or versioned artifact storage. Synchronization is explicit and conflict-aware; no last-writer-wins merge for engineering source or measurement evidence. Manifests include source revision, digests, timestamps, owner, classification and transfer policy.

Each deployment declares RPO/RTO. Recovery set includes Git remote, project artifacts, non-secret configuration, schemas, adapter inventory, calibration records, backup verification and restore instructions. Backup is not verified until an independent restore drill succeeds.

## Android and constrained endpoints

Phone-class devices support lightweight capture, status, documentation, terminal access and delegated jobs. Heavy CAD, GPU simulation and fabrication orchestration run on suitable workstation/server nodes. Mobile execution must honor OS sandbox, battery, thermal, storage and USB permission limits.
