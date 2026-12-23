# CDX Interfaces and Distribution Profiles

## 1. Interface map

| Interface | Responsibility | Boundary |
|---|---|---|
| CLI | Local inspect, plan, send, receive, resume, verify | No implicit overwrite or execution |
| Python API | Orchestration and automation | Typed request/response |
| Rust CLI/library | Streaming and data plane | Stable protocol contract |
| HTTP API | Remote session negotiation and data endpoints | TLS, auth, quotas, versioning |
| MCP adapter | AI-host discovery and bounded operations | Existing EKTA policy gateway |
| SSH/SFTP | Authenticated remote file movement | Host-key verification; no embedded secrets |
| Web App/PWA | Browser-based selection, send/receive and progress | Browser storage/network limits |
| Android APK | Native UI, share target, local network and storage | Delegate build/signing to JARYAN Android Forge/UAPGE |
| Bootable media | Verified offline runtime or recovery environment | Target-specific image builder and Secure Boot policy |

## 2. CLI command proposal

```text
cdx inspect <path>
cdx plan <source> --target <profile>
cdx send <source> --session <id>
cdx receive --session <id> --output <path>
cdx resume <session-id>
cdx verify <package-or-path>
cdx pack <source> --profile <profile>
cdx unpack <package> --output <path>
cdx status <session-id>
cdx receipt <session-id>
cdx doctor
```

These are proposed command contracts, not implemented commands. The first implementation should reuse existing HyperCompress and Delivery Control Plane commands rather than fork them.

## 3. API surface proposal

- `POST /v1/sessions` — negotiate session and return session ID/capabilities.
- `PUT /v1/sessions/{id}/manifest` — submit validated transfer plan.
- `PUT /v1/sessions/{id}/objects/{object_id}/chunks/{index}` — upload one idempotent chunk.
- `GET /v1/sessions/{id}/state` — receiver-confirmed progress.
- `POST /v1/sessions/{id}/reconcile` — reconcile durable receiver state.
- `POST /v1/sessions/{id}/commit` — verify and atomically finalize.
- `GET /v1/sessions/{id}/receipt` — fetch final evidence receipt.

The API must enforce payload size, concurrency, rate, disk and time limits. It must not expose arbitrary filesystem paths or arbitrary command execution.

## 4. MCP tool proposal

Read-oriented tools: `cdx.inspect_source`, `cdx.get_capabilities`, `cdx.plan_transfer`, `cdx.get_session_status`, `cdx.verify_package`, `cdx.get_receipt`.

Mutation tools: `cdx.start_transfer`, `cdx.pause_transfer`, `cdx.cancel_transfer`, `cdx.commit_transfer`. These require existing EKTA capability grants and audit records. MCP is an interoperability protocol, not the policy engine.

## 5. Transport adapters

### LAN / Wi-Fi
Use local discovery or QR rendezvous, then authenticated local transfer. Network interface selection and hotspot lifecycle are platform-specific.

### SSH / SFTP
Use host-key pinning/known-host verification, explicit account authorization, key-agent or OS credential storage and restricted destination roots. Never disable host-key checks to simplify pairing.

### USB / removable media
Produce a portable package with manifest, checksums, versioned reader metadata and recovery instructions. Verify after copy; eject only after durable writes and verification.

### Browser
A Web App/PWA can negotiate and transfer through browser-supported APIs, but cannot assume arbitrary filesystem access, background execution or unrestricted local network discovery. Browser support and permissions are target-tested.

## 6. Distribution profiles

| Profile | Output | Owner/integration |
|---|---|---|
| local-portable | Self-contained directory + SQLite | CDX + existing runtime |
| offline-usb | Package + manifest + checksums + reader | HyperCompress + Delivery Control Plane |
| lan-nearby | QR pairing + LAN stream | CDX transport adapter + QR_FAST_RESPONSE |
| ssh-remote | SFTP transfer | SSH adapter |
| web-pwa | Static/PWA bundle | UAPGE / existing web runtime |
| android-mobile | APK/AAB + permissions and ABI evidence | JARYAN Android Forge + UAPGE |
| bootable-recovery | Signed bootable image + compatibility manifest | External platform image toolchain |
| knowledge-pack | Git snapshot + docs + rebuildable indexes | Knowledge Intelligence |
| model-pack | Model/config/tokenizer + license and hardware envelope | Model-specific adapter |
| database-portable | SQLite snapshot/export + schema and integrity | Database adapter |
| database-distributed | Replication/event-log package | Explicit database-specific adapter |

## 7. Kernel and boot boundary

CDX transports kernel images, initramfs, bootloader components and disk images as opaque artifacts. It does not patch, flash or install a kernel. Bootable output requires a target-specific boot chain, partition layout, architecture, firmware mode, Secure Boot/signature policy and recovery path. Android boot images and APKs are distinct artifact classes; an APK is not a bootable image.

## 8. Zapya / SHAREit pattern analysis

The user term "Zapia" is interpreted as **Zapya**. Public product descriptions indicate useful interaction patterns: QR-assisted pairing, local/offline nearby sharing, group transfer, folder/bulk selection, cross-platform and browser-assisted transfer. SHAREit is a comparable product pattern to benchmark separately. CDX should reproduce the underlying user outcomes using open protocols and EKTA-owned components, not copy proprietary implementation or branding.

Feature extraction:
- zero-configuration nearby pairing;
- one-to-many group sessions;
- QR-assisted connection bootstrap;
- folder and multi-file batch selection;
- progress, pause/resume and per-file outcomes;
- receiver confirmation and safe destination handling;
- optional browser receiver without a native app.

No protocol compatibility with Zapya or SHAREit is implied.
