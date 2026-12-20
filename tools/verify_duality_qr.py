#!/usr/bin/env python3
"""Optional independent QR decode verification for the Duality Observatory."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/duality/duality.json"


def verify():
    try:
        import cv2
        import numpy as np
    except ImportError as exc:
        raise SystemExit(
            "Install optional decoder dependencies: "
            "python -m pip install -r tools/requirements-duality-qr-verification.txt"
        ) from exc

    data = json.loads(DATA.read_text(encoding="utf-8"))
    detector = cv2.QRCodeDetector()
    for record in data["qr_codes"]:
        size = record["matrix_size"]
        matrix = np.zeros((size, size), dtype=np.uint8)
        for y, row in enumerate(record["rows"]):
            value = int(row, 16)
            for x in range(size):
                matrix[y, x] = (value >> (size - 1 - x)) & 1
        image = np.where(matrix == 1, 0, 255).astype(np.uint8)
        image = cv2.copyMakeBorder(image, 4, 4, 4, 4, cv2.BORDER_CONSTANT, value=255)
        image = cv2.resize(image, None, fx=12, fy=12, interpolation=cv2.INTER_NEAREST)
        decoded, points, _ = detector.detectAndDecode(image)
        if points is None or decoded != record["payload"]:
            raise SystemExit(f"FAIL: {record['id']} did not decode to its exact payload")
        print(f"PASS: {record['id']} decoded exactly")
    return len(data["qr_codes"])


if __name__ == "__main__":
    count = verify()
    print(f"OK: {count} QR payloads decoded exactly")
