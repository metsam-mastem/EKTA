#!/usr/bin/env python3
"""Render the 30-second, 900-frame GitHub language bar-chart race."""
from __future__ import annotations
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import numpy as np
from matplotlib.animation import FFMpegWriter

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "q4-language-series-2020-2025.csv"
OUT = ROOT / "dist" / "programming-language-trends-2020-2025.mp4"
FPS, FRAMES = 30, 900
WIDTH, HEIGHT = 1920, 1080
BG, PANEL, FG, MUTED = "#0D1117", "#161B22", "#F0F6FC", "#8B949E"
ACCENT = "#58A6FF"
COLORS = {
    "Python": "#3776AB", "JavaScript": "#F1E05A", "TypeScript": "#3178C6",
    "Java": "#B07219", "C#": "#178600", "C++": "#F34B7D", "C": "#555555",
    "PHP": "#4F5D95", "Ruby": "#701516", "Go": "#00ADD8", "Rust": "#DEA584",
    "Shell": "#89E051", "Dockerfile": "#384D54", "Makefile": "#427819",
}

def load_data():
    series = {}
    seen = set()
    with DATA.open(newline="", encoding="utf-8") as f:
        for line_number, row in enumerate(csv.DictReader(f), start=2):
            try:
                year = int(row["year"])
                quarter = int(row["quarter"])
                count = int(row["reported_pusher_sum"])
            except (KeyError, TypeError, ValueError) as exc:
                raise ValueError(f"Invalid required field at CSV line {line_number}") from exc
            language = row["language"].strip()
            if quarter != 4:
                raise ValueError(f"Expected quarter 4 at CSV line {line_number}")
            if count < 0:
                raise ValueError(f"Negative reported count at CSV line {line_number}")
            if not language:
                raise ValueError(f"Empty language at CSV line {line_number}")
            key = (year, language)
            if key in seen:
                raise ValueError(f"Duplicate year/language key at CSV line {line_number}: {key}")
            seen.add(key)
            series.setdefault(year, {})[language] = count
    expected = list(range(2020, 2026))
    if sorted(series) != expected:
        raise ValueError(f"Expected Q4 snapshots {expected}, found {sorted(series)}")
    if any(not series[y] for y in expected):
        raise ValueError("A required year has no reported language observations")
    return series

def smoothstep(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3.0 - 2.0 * t)

def frame_values(series, frame):
    # Main animation occupies frames 60..839. Six annual Q4 snapshots are
    # connected by five smooth transitions; no intermediate observations
    # are represented as measured quarterly data.
    progress = (frame - 60) / 130.0
    segment = min(4, int(progress))
    t = smoothstep(progress - segment)
    left, right = 2020 + segment, 2021 + segment
    names = set(series[left]) | set(series[right])
    values = {}
    for name in names:
        a = series[left].get(name, 0)
        b = series[right].get(name, 0)
        values[name] = a + (b - a) * t
    shown_year = left + (right - left) * t
    return values, shown_year

def main():
    if not DATA.exists():
        raise FileNotFoundError(f"Missing validated data file: {DATA}")
    series = load_data()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    languages = sorted({name for values in series.values() for name in values})
    cmap = plt.get_cmap("tab20")
    fallback = {name: cmap(i % 20) for i, name in enumerate(languages)}

    fig = plt.figure(figsize=(WIDTH / 100, HEIGHT / 100), dpi=100, facecolor=BG)
    writer = FFMpegWriter(
        fps=FPS, codec="libx264", bitrate=12000,
        metadata={"title": "Programming Language Trends 2020-2025",
                  "artist": "EKTA", "comment": "GitHub Innovation Graph Q4 snapshots"},
        extra_args=["-pix_fmt", "yuv420p", "-movflags", "+faststart"],
    )

    with writer.saving(fig, str(OUT), dpi=100):
        for frame in range(FRAMES):
            ax = fig.add_axes([0.10, 0.13, 0.78, 0.70])
            ax.set_facecolor(PANEL)
            fig.patch.set_facecolor(BG)

            if frame < 60:
                ax.axis("off")
                fig.text(0.10, 0.78, "EKTA  /  DATA VISUALIZATION", color=ACCENT,
                         fontsize=17, family="DejaVu Sans Mono")
                fig.text(0.10, 0.54, "Programming Language Trends",
                         color=FG, fontsize=42, weight="bold")
                fig.text(0.10, 0.43, "2020–2025  ·  Q4 annual snapshots",
                         color=MUTED, fontsize=24)
                fig.text(0.10, 0.28,
                         "Metric: reported economy-level unique developers with ≥1 Git push",
                         color=FG, fontsize=17)
                fig.text(0.10, 0.22, "Source: GitHub Innovation Graph  ·  CC0-1.0",
                         color=MUTED, fontsize=15)
            elif frame >= 840:
                ax.axis("off")
                final = sorted(series[2025].items(), key=lambda x: (-x[1], x[0].casefold()))[:10]
                fig.text(0.10, 0.84, "FINAL RANKING  /  2025 Q4", color=ACCENT,
                         fontsize=20, family="DejaVu Sans Mono")
                for i, (name, value) in enumerate(final):
                    y = 0.75 - i * 0.057
                    fig.text(0.12, y, f"{i+1:02d}", color=MUTED, fontsize=19)
                    fig.text(0.20, y, name, color=FG, fontsize=20, weight="bold")
                    fig.text(0.70, y, f"{value:,.0f}", color=FG, fontsize=19,
                             family="DejaVu Sans Mono")
                fig.text(0.10, 0.12,
                         "Reported-economy sums; suppressed economy-language cells are not included.",
                         color=MUTED, fontsize=14)
                fig.text(0.10, 0.075, "Source: github/innovationgraph  ·  CC0-1.0",
                         color=MUTED, fontsize=13)
            else:
                values, year_float = frame_values(series, frame)
                ranked = sorted(values.items(), key=lambda x: (-x[1], x[0].casefold()))[:10]
                names = [x[0] for x in ranked][::-1]
                nums = [x[1] for x in ranked][::-1]
                colors = [COLORS.get(n, fallback[n]) for n in names]
                ax.barh(range(len(names)), nums, color=colors, height=0.68)
                ax.set_yticks(range(len(names)), names, color=FG, fontsize=17)
                ax.tick_params(axis="x", colors=MUTED, labelsize=12)
                ax.tick_params(axis="y", length=0, pad=12)
                ax.xaxis.grid(True, color="#30363D", linewidth=0.8, alpha=0.7)
                ax.set_axisbelow(True)
                for spine in ax.spines.values():
                    spine.set_visible(False)
                xmax = max(nums) * 1.24 if nums else 1
                ax.set_xlim(0, xmax)
                ax.xaxis.set_major_formatter(FuncFormatter(lambda value, _position: f"{value:,.0f}"))
                for y, value in enumerate(nums):
                    ax.text(value + xmax * 0.012, y, f"{value:,.0f}",
                            va="center", color=FG, fontsize=14,
                            family="DejaVu Sans Mono")
                year_label = f"{int(year_float)} Q4" if abs(year_float-round(year_float)) < 0.01 else f"{year_float:.2f} · Q4 snapshots"
                fig.text(0.10, 0.88, "PROGRAMMING LANGUAGE TRENDS",
                         color=FG, fontsize=22, weight="bold")
                fig.text(0.79, 0.87, year_label, color=ACCENT,
                         fontsize=22, weight="bold", ha="right")
                fig.text(0.10, 0.085,
                         "Reported unique pushers across published economies · Q4 snapshots · Not market share",
                         color=MUTED, fontsize=13)
                fig.text(0.10, 0.055, "Source: GitHub Innovation Graph  ·  CC0-1.0",
                         color=MUTED, fontsize=12)
            writer.grab_frame()
            fig.clear()

    plt.close(fig)
    print(f"Rendered: {OUT}")
    print(f"Frames: {FRAMES}; FPS: {FPS}; duration: {FRAMES / FPS:.2f}s; size: {WIDTH}x{HEIGHT}")

if __name__ == "__main__":
    main()
