# 12 — Media, Diagrams, Motion Graphics and Learning Assets

## Asset classes
| Class | Canonical format | Function |
|---|---|---|
| Architecture diagrams | Mermaid, SVG | Editable topology and data flow |
| Technical illustration | SVG, PNG/WebP | Components and concepts |
| Data chart | CSV/JSON source + SVG/PNG | Measured comparisons |
| Motion graphic | SVG/CSS/HTML source, optional MP4/WebM | Animated explanation |
| Video lesson | External URL or licensed original media | Demonstration/lecture |
| Caption/transcript | VTT/SRT/Markdown | Accessibility and search |
| Interactive visualization | HTML/JS + local data | Graph and explorer |

## Original SVG assets
- `../../assets/ai-systems-atlas/system-layers.svg`
- `../../assets/ai-systems-atlas/control-data-plane.svg`
- `../../assets/ai-systems-atlas/request-lifecycle.svg`
- `../../assets/ai-systems-atlas/multimodal-pipeline.svg`
- `../../assets/ai-systems-atlas/agent-loop.svg`
- `../../assets/ai-systems-atlas/animated-request-flow.svg`

These are editable original explanatory assets, not measured charts or proprietary vendor topology.

## Motion explainer specification
Recommended 60–120s: input; identity/policy/context; routing; inference; tool/retrieval feedback; validation/citations/audit; local/cloud/hybrid profiles; limitations and sources. Deliver storyboard, shot list, narration, captions, source project and MP4/WebM export. Do not imply animation depicts private vendor internals.

## Video learning references
[OpenAI — Building agents](https://developers.openai.com/tracks/building-agents) · [OpenAI — Agents architecture](https://developers.openai.com/api/docs/guides/agents-api/architecture) · [Google Cloud — Multi-agent reference](https://docs.cloud.google.com/architecture/multiagent-ai-system) · [Google Cloud — RAG reference](https://docs.cloud.google.com/architecture/rag-capable-gen-ai-app-using-gke) · [MCP documentation](https://modelcontextprotocol.io/) · [Kubernetes concepts](https://kubernetes.io/docs/concepts/).

These are documentation/learning entry points, not verified video files. Video URLs, timestamps, language, transcript availability and license must be checked before playlist publication. Do not invent video IDs or rehost media without permission.

## Rights and provenance
Record source, creator, license, attribution, retrieval date, permitted transformations and redistribution status. Link-only is the default when rights are unclear. No third-party vendor diagrams, screenshots, logos, paid-course media or videos are copied into this repository.

## Accessibility
Each diagram needs a title and text alternative. Motion needs reduced-motion/static fallback. Video needs captions/transcript where available. Color must not be the only information carrier.
