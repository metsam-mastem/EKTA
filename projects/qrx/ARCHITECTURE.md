# QRX Architecture

## Layer model
    Workbench / CLI / API / MCP tools
                  |
        Workflow + policy gate
                  |
            QRX orchestration
       /         |         |       \
    Inspect    Encode    Decode   Benchmark
       \         |         |       /
              Carrier adapters
      QR / Micro QR / rMQR / Data Matrix / Aztec
                  |
       Image acquisition & computer vision
      crop / deskew / denoise / threshold / perspective
                  |
           UCODE object envelope
                  |
       EIMS identity & trust (optional)
                  |
       EKTA storage / graph / runtime / MCP

## Processing pipelines
Encode: input bytes -> type inspection -> optional compression -> UCODE-compatible manifest -> optional chunking -> carrier selection -> standards-compliant symbol encoder -> image/vector output -> independent decode -> hash verification -> provenance report.

Decode: image/frame -> bounded image parser -> candidate detection -> geometric normalization -> symbol decoder -> payload bounds -> envelope parser -> integrity check -> optional EIMS signature verification -> typed result. Execution is separate and requires explicit authorization.

## Image optimization
- Preserve a lossless master (SVG/PNG); generate print/display derivatives.
- Select module size from physical output size, printer DPI, expected camera distance and error-correction profile.
- Avoid logo overlays or styling that reduces decode margin.
- Test grayscale, blur, perspective, glare, low light, print/scan, compression and partial occlusion.
- Report measured decode success by condition; do not claim universal reliability.

## Mathematical ownership
QRX may expose symbol matrices as binary arrays for inspection. It must not redefine matrix algebra, tensor semantics, coordinate frames or graph meaning. Use MUA contracts for numeric objects and Graph Runtime for semantic graphs. A rendered plot is not itself a canonical graph.

## Workbench canvases
QR Studio; Matrix Canvas; Geometry Lab; Function Lab; Graph Studio; Signal Lab; Code Bridge; MCP Canvas; Workflow Canvas.

## Security zones
Untrusted image -> bounded decoder -> untrusted bytes -> schema/type validation -> integrity -> signature/trust policy -> explicit consent -> allowlisted runtime handler. A valid QR is not a trusted instruction.
