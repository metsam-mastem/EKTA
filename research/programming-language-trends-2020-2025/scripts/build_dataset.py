#!/usr/bin/env python3
"""Build reproducible Q4 2020-2025 datasets from pinned GitHub Innovation Graph."""
from __future__ import annotations
import csv, hashlib, io, urllib.request
from collections import defaultdict
from pathlib import Path

SOURCE_COMMIT = "8d31adc0dd85e8580c2e4659a3c5ddc888abdc44"
SOURCE_URL = f"https://raw.githubusercontent.com/github/innovationgraph/{SOURCE_COMMIT}/data/languages.csv"
YEARS = range(2020, 2026)
QUARTER = 4
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data"
OUT.mkdir(parents=True, exist_ok=True)

def main() -> None:
    req = urllib.request.Request(SOURCE_URL, headers={"User-Agent": "EKTA-language-trends/1.0"})
    with urllib.request.urlopen(req, timeout=60) as response:
        raw = response.read()
    digest = hashlib.sha256(raw).hexdigest()
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig")))
    required = {"num_pushers", "language", "language_type", "iso2_code", "year", "quarter"}
    if not required.issubset(reader.fieldnames or []):
        raise ValueError(f"Missing columns: {sorted(required - set(reader.fieldnames or []))}")

    totals = defaultdict(int)
    economies = defaultdict(set)
    languages = defaultdict(set)
    row_counts = defaultdict(int)
    seen = set()
    parsed = 0

    for row in reader:
        parsed += 1
        try:
            year, quarter, count = int(row["year"]), int(row["quarter"]), int(row["num_pushers"])
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Invalid numeric value at source row {parsed + 1}") from exc
        if count < 0 or quarter not in (1, 2, 3, 4):
            raise ValueError(f"Out-of-domain value at source row {parsed + 1}")
        if year not in YEARS or quarter != QUARTER or row["language_type"] != "programming":
            continue
        economy, language = row["iso2_code"].strip(), row["language"].strip()
        if not economy or not language:
            raise ValueError(f"Empty economy/language at source row {parsed + 1}")
        key = (year, quarter, economy, language)
        if key in seen:
            raise ValueError(f"Duplicate grain key: {key}")
        seen.add(key)
        totals[(year, language)] += count
        economies[year].add(economy)
        languages[year].add(language)
        row_counts[year] += 1

    for year in YEARS:
        if not economies[year]:
            raise ValueError(f"Missing Q4 {year} snapshot; refusing to infer data")

    with (OUT / "q4-language-series-2020-2025.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["year", "quarter", "language", "reported_pusher_sum", "economies_reported"])
        for (year, language), value in sorted(totals.items(), key=lambda x: (x[0][0], x[0][1].casefold())):
            writer.writerow([year, QUARTER, language, value, len(economies[year])])

    with (OUT / "top10-q4-2020-2025.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["year", "quarter", "rank", "language", "reported_pusher_sum", "economies_reported", "metric"])
        for year in YEARS:
            ranking = sorted(
                ((lang, value) for (y, lang), value in totals.items() if y == year),
                key=lambda item: (-item[1], item[0].casefold()),
            )[:10]
            if len(ranking) != 10:
                raise ValueError(f"Expected 10 languages for {year}, found {len(ranking)}")
            for rank, (language, value) in enumerate(ranking, 1):
                writer.writerow([year, QUARTER, rank, language, value, len(economies[year]), "reported_economy_unique_pushers"])

    with (OUT / "coverage-q4-2020-2025.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["year", "quarter", "economies_reported", "programming_language_economy_rows", "distinct_programming_languages", "duplicate_grain_keys"])
        for year in YEARS:
            writer.writerow([year, QUARTER, len(economies[year]), row_counts[year], len(languages[year]), 0])

    print(f"Source commit: {SOURCE_COMMIT}")
    print(f"Source SHA-256: {digest}")
    print(f"Parsed rows: {parsed}; aggregated language-year rows: {len(totals)}")
    print("Validated snapshots: Q4 2020–2025")

if __name__ == "__main__":
    main()
