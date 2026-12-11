import csv
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import render_animation as renderer


class RenderDataTests(unittest.TestCase):
    def write_csv(self, rows):
        handle = tempfile.NamedTemporaryFile(mode="w", newline="", encoding="utf-8", delete=False)
        writer = csv.DictWriter(handle, fieldnames=["year", "quarter", "language", "reported_pusher_sum"])
        writer.writeheader()
        writer.writerows(rows)
        handle.close()
        self.addCleanup(Path(handle.name).unlink, missing_ok=True)
        return Path(handle.name)

    def test_loads_exact_six_q4_snapshots(self):
        path = self.write_csv([
            {"year": year, "quarter": 4, "language": "Python", "reported_pusher_sum": 100 + year}
            for year in range(2020, 2026)
        ])
        with patch.object(renderer, "DATA", path):
            data = renderer.load_data()
        self.assertEqual(sorted(data), list(range(2020, 2026)))
        self.assertEqual(data[2025]["Python"], 2125)

    def test_rejects_non_q4_rows(self):
        path = self.write_csv([
            {"year": year, "quarter": 3 if year == 2022 else 4,
             "language": "Python", "reported_pusher_sum": 100}
            for year in range(2020, 2026)
        ])
        with patch.object(renderer, "DATA", path):
            with self.assertRaisesRegex(ValueError, "quarter 4"):
                renderer.load_data()

    def test_rejects_duplicate_year_language_keys(self):
        rows = [
            {"year": year, "quarter": 4, "language": "Python", "reported_pusher_sum": 100}
            for year in range(2020, 2026)
        ]
        rows.append(dict(rows[0]))
        path = self.write_csv(rows)
        with patch.object(renderer, "DATA", path):
            with self.assertRaisesRegex(ValueError, "Duplicate"):
                renderer.load_data()

    def test_rejects_negative_counts(self):
        rows = [
            {"year": year, "quarter": 4, "language": "Python",
             "reported_pusher_sum": -1 if year == 2020 else 100}
            for year in range(2020, 2026)
        ]
        path = self.write_csv(rows)
        with patch.object(renderer, "DATA", path):
            with self.assertRaisesRegex(ValueError, "negative"):
                renderer.load_data()


class FrameTimelineTests(unittest.TestCase):
    def setUp(self):
        self.series = {year: {"Python": year * 10} for year in range(2020, 2026)}

    def test_transition_boundaries_map_to_annual_snapshots(self):
        for frame, expected_year in [(60, 2020), (190, 2021), (320, 2022),
                                     (450, 2023), (580, 2024), (710, 2025),
                                     (839, 2025)]:
            with self.subTest(frame=frame):
                values, year = renderer.frame_values(self.series, frame)
                self.assertAlmostEqual(year, expected_year)
                self.assertAlmostEqual(values["Python"], expected_year * 10)

    def test_transition_midpoint_is_smoothstep_midpoint(self):
        values, year = renderer.frame_values(self.series, 125)
        self.assertAlmostEqual(year, 2020.5)
        self.assertAlmostEqual(values["Python"], 20205)


if __name__ == "__main__":
    unittest.main()
