# Data and QR Specification

## Canonical source

All prototype content is held in `data/duality/duality.json`. The app treats that file as read-only canonical input.

## QR format

- Encoding: UTF-8 text.
- Error correction: M.
- Quiet zone: four modules.
- Matrix: square boolean grid serialized as fixed-width hexadecimal row strings.
- Rendering: browser canvas, nearest-neighbour scaling.
- Export: PNG generated locally by the browser.
- No remote QR service or tracking endpoint.

The QR text is intentionally a concise summary. The full message, interpretive notes and references remain in the JSON record and app. The QR does not claim to encode the entire knowledge tree.

## Data integrity

The validator checks:
- JSON parseability and required top-level keys;
- unique IDs;
- QR matrix dimensions and valid hexadecimal row strings;
- presence of a four-module quiet zone;
- required tree branch IDs and parent references;
- message text and reference metadata.

The validator does not prove that the matrix decodes to the declared payload. Independent scan testing is a release gate.

## Qur'anic references

The positive message cites:
- Qur'an 16:90 — justice and excellence;
- Qur'an 20:114 — prayer for increase in knowledge;
- Qur'an 49:13 — peoples and tribes created to know one another.

These are thematic pointers only. Exact Arabic, translation wording and interpretive context must be checked against a named authoritative edition before publication. No generated paraphrase is presented as a verse.

## Versioning

Changing any QR payload requires regenerating its matrix and incrementing the data version. A payload and matrix must be updated atomically. Preserve previous versions in Git history.


## Independent decode evidence

On 2026-12-20, OpenCV QRCodeDetector decoded both canonical matrices and returned the exact declared UTF-8 payloads. Reproduce with `python -m pip install -r tools/requirements-duality-qr-verification.txt` followed by `python tools/verify_duality_qr.py`. This is independent software-decoder evidence, not multi-device acceptance; scanning on multiple physical devices remains a release gate.
