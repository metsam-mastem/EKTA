# QRX Cross-language Interoperability

## Shared contract
All language bindings consume and emit the same UTF-8 JSON envelope and raw byte payload. SHA-256 is over original bytes, not base64 text or compressed bytes. Canonical JSON is deterministic transport serialization, not a signature mechanism.

## Rust
Use for high-performance image pipelines, native/WASM adapters, bounded parsing and typed byte buffers. Public APIs should use byte slices and explicit result/error types. Pass the same JSON test vectors as Python. Do not make Rust the owner of canonical mathematical schemas.

## Go
Use for CLI/service workers, streaming file I/O, concurrent batch processing and MCP gateway adapters. Bound goroutines, memory and decompression. Preserve byte-for-byte hashes and stable JSON field semantics.

## Python
Reference implementation for orchestration, scientific workflows, test vectors and integration. NumPy/OpenCV/SciPy are optional scientific/CV dependencies, not mandatory core dependencies.

## MATLAB
Use for matrix inspection, image processing, camera calibration, geometry and numerical experiments. Exchange raw bytes and JSON manifests through files or a local process boundary. Do not treat MATLAB tables/plots as canonical interchange. Record MATLAB release and toolbox requirements in provenance.

## MCP surface
- qrx.inspect_image: candidate symbols and diagnostics; no execution.
- qrx.encode_bytes: bounded input bytes to selected supported carrier.
- qrx.decode_image: decode and return untrusted payload metadata.
- qrx.verify_object: digest and optional EIMS signature verification.
- qrx.matrix.export: symbol matrix as numeric data.
- qrx.benchmark: bounded local corpus.
Resources: profile registry, schemas, test vectors, dependency/license inventory and capability matrix.
Prompts: guided encode, decode triage, image-quality diagnosis and conformance review.

MCP tools MUST declare size limits, timeout, supported formats, filesystem scope and network policy. Never expose generic arbitrary-command execution.

## MATLAB / Python bridge
Start with file-based JSON + binary payload, explicit SHA-256 and a local subprocess adapter. Add MATLAB Engine for Python only when the licensed product/toolbox is installed and justified.

## Rust / Python bridge
Start with subprocess or C ABI boundary for a stable native library; PyO3 may be an optional binding. WASM is a separate deployment target with browser memory and threading constraints.
