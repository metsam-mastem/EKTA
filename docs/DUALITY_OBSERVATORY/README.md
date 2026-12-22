# EKTA Duality Observatory

**Project ID:** EKTA-PRJ-DUALITY-0001  
**Version:** 0.1.0  
**Status:** IMPLEMENTED — static local-first prototype; structural validation and exact software-decoder verification passed; multi-device scan pending  
**Parent:** EKTA Knowledge Intelligence / Atlas of Atlases  
**Canonical app:** `apps/duality-observatory/`  
**Canonical data:** `data/duality/duality.json`

## Mission

The Duality Observatory is an educational and reflective instrument for examining order, disorder, symmetry, asymmetry, constructive values and destructive patterns. It uses two QR-encoded statements, a typed knowledge-tree projection, and a comparison view to invite critical thinking.

It is **not** a metaphysical measurement device, a moral classifier for people, or a scientific claim that the universe is divided into two absolute camps. Yin–yang is used as a visual metaphor for interdependence, tension, and transformation.

## Delivered in v0.1

- Offline-capable static web application with no third-party runtime dependency.
- Two actual QR matrices rendered locally from compact, versioned data.
- Positive/order message with Qur'anic references and a separate anti-values warning message.
- Expandable knowledge-tree branches and an order/disorder comparison.
- Accessible text alternatives and downloadable QR PNGs.
- Machine-readable project data and a Python standard-library validator.

## Architecture

```text
Canonical data (JSON)
  ├── QR payload + QR matrix
  ├── full message and source references
  ├── knowledge-tree nodes
  └── comparison dimensions
          |
          v
Static local UI (HTML/CSS/JS)
  ├── QR viewer / PNG export
  ├── message reader
  ├── knowledge tree
  └── comparison observatory
          |
          v
EKTA validation tool (Python stdlib)
```

The app embeds a generated copy of the canonical JSON so it opens directly from `file://` as well as a local HTTP server. Run `python tools/build_duality_app.py` after changing the canonical JSON; the validator rejects stale embedded data. It does not write back to the repository, transmit scan data, track users or require network access.

## Religious-text handling

The positive message references Qur'an 16:90, 20:114 and 49:13. References are identifiers and short thematic descriptions, not a substitute for the Arabic text, a verified translation, or tafsir. The project must not fabricate verses or present generated wording as scripture. Before public religious publication, verify the exact Arabic and translation against an authoritative edition and record edition/translator details.

The negative QR contains a human-authored symbolic warning about anti-values. It is not Qur'anic content, a religious counterpart, or an instruction set.

## Epistemic and ethical safeguards

1. Distinguish observation, interpretation, value judgment and hypothesis.
2. Do not equate visual symmetry with moral goodness or asymmetry with evil.
3. Do not label people or communities as “order” or “chaos.”
4. Record source, version and confidence for factual claims.
5. Present negative patterns for prevention and repair, not glorification.
6. Treat order and disorder as context-dependent properties of systems.
7. Keep religious references separate from scientific evidence and philosophical interpretation.

## How to run

From the repository root:

```bash
python -m http.server 8000
```

Open `http://localhost:8000/apps/duality-observatory/`. For a fully offline portable copy, preserve the app and `data/duality/duality.json` at their relative paths.

## Validation

Run:

```bash
python tools/validate_duality_observatory.py
python -m unittest discover -s tests -p 'test_duality_observatory.py'
```

A successful structural validation does not replace scanning the rendered QR codes with independent scanner applications or review of the religious references.

## Geometry experiment runner

Run a deterministic local experiment (no network calls):

```bash
python tools/duality_experiment.py --width 32 --height 32 --seed 1 --noise 0.15 --revision "$(git rev-parse HEAD)" --output experiment.json
```

The runner reports binary-symbol Shannon entropy, vertical-reflection pair agreement and observed changed-cell fraction. Repeated runs with identical dimensions, seeds and noise produce identical measurements; timestamps differ. Run its tests with:

```bash
python -m unittest discover -s tests -p 'test_duality_experiment.py'
```

The generated artifact digest identifies the deterministic baseline grid. Preserve the output JSON alongside the exact source revision and environment when archiving a run. Metrics describe the generated grid only and are not proxies for moral, semantic or scientific value.

## Integration boundaries

- Reuses EKTA's existing taxonomy and Knowledge Intelligence; does not create a new canonical taxonomy.
- Tree nodes are a curated view, not a claim of exhaustive knowledge coverage.
- Future graph integration must use existing EKTA relation predicates and canonical IDs.
- The app is a static prototype; there is no user account, server, database, AI inference, semantic classification or telemetry.

## Project map

- [Conceptual model](MODEL.md)
- [Data and QR specification](DATA_AND_QR_SPEC.md)
- [Roadmap and acceptance](ROADMAP.md)
- [Conceptual SVG map](../../assets/duality-observatory/duality-map.svg)
- [Application](../../apps/duality-observatory/index.html)
- [Taxonomy and concept crosswalk](../../data/duality/taxonomy-crosswalk.json)
- [Canonical data](../../data/duality/duality.json)
- [Validator](../../tools/validate_duality_observatory.py)
- [Test](../../tests/test_duality_observatory.py)
