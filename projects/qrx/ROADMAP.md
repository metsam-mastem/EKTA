# QRX Roadmap, Acceptance and Evidence

## Phase 0 — Contract and inventory
Map EIMS, UCODE, MUA, Graph Runtime, QR Fast Response and existing QR projects. Freeze ownership and schema crosswalk. Build source/license/maintenance matrix.
Exit: no duplicate identity, graph, math or action registries.

## Phase 1 — Python reference core
Binary envelope encode/decode, bounds, compression, SHA-256, CLI and deterministic fixtures. Optional QR PNG adapter.
Exit: unit tests pass; independent decoder reads generated symbols; tamper and malformed-input tests pass.

## Phase 2 — Visual decoding and diagnostics
Image decode adapters, camera capture boundary, preprocessing pipeline; QR/Data Matrix/Aztec/Micro QR/rMQR capability matrix.
Exit: per-format/per-condition corpus results and measured false-positive/negative rates.

## Phase 3 — Native and scientific bridges
Rust native core or adapter, Go service/CLI, MATLAB experiment package, Python bindings. Matrix export, geometric transforms, plots and 3D/volume research.
Exit: cross-language conformance suite passes identical vectors and hashes.

## Phase 4 — Workbench
QR Studio, Matrix Canvas, Geometry Lab, Function Lab, Graph Studio, Signal Lab, Code Bridge, MCP Canvas and Workflow Canvas.
Exit: UI actions backed by tested APIs; accessibility and offline tests pass.

## Phase 5 — Temporal and multimodal carriers
Frame-sequence transport, audio/spectrogram research, robust watermarking and volumetric carriers.
Exit: explicit capacity, bitrate, latency, error model, privacy and interoperability results. These are experimental carrier families, not QR standards.

## Required metrics
Decode success by format, payload size, print size, camera distance, blur, rotation, perspective, glare, lighting and occlusion; throughput; p50/p95/p99 latency; peak memory; CPU/energy; compression ratio; false-positive rate; corruption detection/recovery; cross-language agreement; reproducible build metadata.

## Acceptance matrix
| Capability | Initial state |
|---|---|
| Binary envelope + SHA-256 | Python reference code added; CI pending |
| Optional QR PNG | Added via optional dependency; interoperability pending |
| QR image decoder | Not implemented |
| Data Matrix encoder/decoder | Not implemented |
| Rust / Go / MATLAB bindings | Specified; not implemented |
| MCP server/tools | Specified; not implemented |
| GUI workbench canvases | Architecture only |
| Audio/video/3D carriers | Research track |
| EIMS signature integration | Not implemented |
| EKTA full CI | Must run on exact branch head |

## Completion rule
Never mark a phase complete based on documentation alone. Attach exact commit, test command/output, runtime versions and remaining limitations.
