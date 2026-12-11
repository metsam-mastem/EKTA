#!/usr/bin/env python3
"""Build the Q4 2020-2025 GitHub Innovation Graph Top-10 dataset.

Uses only the Python standard library. The source commit is pinned so the
output can be regenerated against the same upstream revision.
"""
from __future__ import annotations

import csv
import hashlib
import io
import urllib.request
from collections import defaultdict
from pathlib import Path

SOURCE_COMMIT = "8d31adc0dd85e8580c2e4659a3c5ddc888abdc44"
SOURCE_URL = (
    "https://raw.githubusercontent.com/github/innovationgraph/"
    f"{SOURCE_COMMIT}/data/languages.csv"
)
YEARS = range(2020, 2026)
QUARTER = 4
ROOT = Path(__file__).resolve().parents[1]
OUT_DATA = ROOT / "data"
OUT_DATA.mkdir(parents=True, exist_ok=True)

def main() -> None:
    request = urllib.request.Request(
        SOURCE_URL, headers={"User-Agent": "EKTA-language-trends-research/1.0"}
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        raw = response.read()

    source_sha256 = hashlib.sha256(raw).hexdigest()
    text = raw.decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(text))
    required = {"num_pushers", "language", "language_type", "iso2_code", "year", "quarter"}
    if not required.issubset(reader.fieldnames or []):
        raise ValueError(f"Missing columns: {sorted(required - set(reader.fieldnames or []))}")

    totals = defaultdict(int)
    economies = defaultdict(set)
    languages = defaultdict(set)
    row_counts = defaultdict(int)
    seen = set()
    duplicates = []
    parsed = 0

    for row in reader:
        parsed += 1
        try:
            year = int(row["year"])
            quarter = int(row["quarter"])
            count = int(row["num_pushers"])
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Invalid numeric value at source row {parsed + 1}") from exc
        if count < 0 or quarter not in (1, 2, 3, 4):
            raise ValueError(f"Out-of-domain value at source row {parsed + 1}")
        if year not in YEARS or quarter != QUARTER or row["language_type"] != "programming":
            continue

        economy = row["iso2_code"].strip()
        language = row["language"].strip()
        if not economy or not language:
            raise ValueError(f"Empty economy/language at source row {parsed + 1}")
        key = (year, quarter, economy, language)
        if key in seen:
            duplicates.append(key)
        seen.add(key)

        totals[(year, language)] += count
        economies[year].add(economy)
        languages[year].add(language)
        row_counts[year] += 1

    if duplicates:
        raise ValueError(f"Duplicate economy-language-quarter keys: {len(duplicates)}")

    for year in YEARS:
        if not economies[year]:
            raise ValueError(f"Missing Q4 {year} snapshot; refusing to infer or impute data")

    with (OUT_DATA / "top10-q4-2020-2025.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "year", "quarter", "rank", "language", "reported_pusher_sum",
            "economies_reported", "metric"
        ])
        for year in YEARS:
            ranking = sorted(
                ((language, value) for (y, language), value in totals.items() if y == year),
                key=lambda item: (-item[1], item[0].casefold()),
            )[:10]
            if len(ranking) != 10:
                raise ValueError(f"Expected 10 languages for {year}, found {len(ranking)}")
            for rank, (language, value) in enumerate(ranking, start=1):
                writer.writerow([
                    year, QUARTER, rank, language, value, len(economies[year]),
                    "reported_economy_unique_pushers"
                ])

    with (OUT_DATA / "coverage-q4-2020-2025.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "year", "quarter", "economies_reported",
            "programming_language_economy_rows", "distinct_programming_languages",
            "duplicate_grain_keys"
        ])
        for year in YEARS:
            writer.writerow([
                year, QUARTER, len(economies[year]), row_counts[year],
                len(languages[year]), 0
            ])

    print(f"Source commit: {SOURCE_COMMIT}")
    print(f"Source SHA-256: {source_sha256}")
    print(f"Parsed source rows: {parsed}")
    print("Q4 snapshots validated: 2020-2025")
    print("Output: data/top10-q4-2020-2025.csv")
    print("Output: data/coverage-q4-2020-2025.csv")

if __name__ == "__main__":
    main()
